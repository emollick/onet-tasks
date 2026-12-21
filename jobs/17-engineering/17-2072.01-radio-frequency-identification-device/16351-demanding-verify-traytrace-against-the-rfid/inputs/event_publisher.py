"""
TrayTrace 3.2.0 - event_publisher.py
Publishing layer: builds EPCIS 2.0 events, keeps them in the outbox until the
Gateway has them.

capture layer -> EventPublisher.<verb>() -> outbox (SQLite, WAL) -> sender thread

J. Rojas
"""
from __future__ import annotations

import http.client
import json
import logging
import smtplib
import sqlite3
import threading
import time
import uuid
from datetime import datetime, timezone

log = logging.getLogger("traytrace.publish")

APP = "TrayTrace/3.2.0"
EPCIS_CONTEXT = "https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld"
MIL_NS = "https://epcis.maumeeinstrument.com/ns/"

SCHEMA = """
CREATE TABLE IF NOT EXISTS outbox (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    created     REAL NOT NULL,
    feed        TEXT NOT NULL,
    body        TEXT NOT NULL,            -- event without eventID, JSON
    state       TEXT NOT NULL DEFAULT 'PENDING',
                                          -- PENDING SENT REJECTED PARKED WITHHELD
    attempts    INTEGER NOT NULL DEFAULT 0,
    next_try    REAL NOT NULL DEFAULT 0,
    event_id    TEXT,
    capture_id  TEXT
);
CREATE INDEX IF NOT EXISTS ix_outbox_due ON outbox(state, next_try);
"""


class BufferFull(RuntimeError):
    pass


def iso_z(t: datetime) -> str:
    t = t.astimezone(timezone.utc)
    return t.strftime("%Y-%m-%dT%H:%M:%S.") + f"{t.microsecond // 1000:03d}Z"


# ------------------------------------------------------------------ outbox
class Outbox:
    def __init__(self, cfg):
        self.cfg = cfg
        self.max_rows = cfg["max_rows"]
        self._db = sqlite3.connect(cfg["file"], check_same_thread=False,
                                   isolation_level=None)
        self._db.execute("PRAGMA journal_mode=WAL")
        self._db.execute("PRAGMA synchronous=FULL")
        self._db.executescript(SCHEMA)
        self._lock = threading.Lock()

    def unsent(self) -> int:
        return self._db.execute(
            "SELECT COUNT(*) FROM outbox WHERE state='PENDING'").fetchone()[0]

    def add(self, feed, body, state="PENDING"):
        with self._lock:
            if self.unsent() >= self.max_rows:
                raise BufferFull()
            self._db.execute(
                "INSERT INTO outbox(created, feed, body, state) VALUES (?,?,?,?)",
                (time.time(), feed, json.dumps(body), state))

    def due(self, limit=50):
        return self._db.execute(
            "SELECT id, feed, body, attempts FROM outbox "
            "WHERE state='PENDING' AND next_try<=? ORDER BY id LIMIT ?",
            (time.time(), limit)).fetchall()

    def sent(self, row_id, event_id, capture_id):
        self._db.execute(
            "UPDATE outbox SET state='SENT', event_id=?, capture_id=? WHERE id=?",
            (event_id, capture_id, row_id))

    def rejected(self, row_id, reason):
        self._db.execute("UPDATE outbox SET state='REJECTED' WHERE id=?", (row_id,))
        log.error("row %d rejected by Gateway: %s", row_id, reason)

    def retry_later(self, row_id, attempts):
        attempts += 1
        if attempts >= self.cfg["max_attempts"]:
            self._db.execute(
                "UPDATE outbox SET state='PARKED', attempts=? WHERE id=?",
                (attempts, row_id))
            log.warning("row %d parked after %d attempts", row_id, attempts)
            return
        delay = min(2 ** attempts, self.cfg["backoff_cap_s"])
        self._db.execute(
            "UPDATE outbox SET attempts=?, next_try=? WHERE id=?",
            (attempts, time.time() + delay, row_id))

    def find_sent(self, event_id):
        row = self._db.execute(
            "SELECT feed, body FROM outbox WHERE state='SENT' AND event_id=?",
            (event_id,)).fetchone()
        return (row[0], json.loads(row[1])) if row else None

    def purge(self):
        """Sent rows are kept for reference, then dropped. Unsent rows never."""
        cut = time.time() - self.cfg["keep_sent_days"] * 86400
        self._db.execute(
            "DELETE FROM outbox WHERE state='SENT' AND created<?", (cut,))

    def wait_for_room(self):
        while self.unsent() > 0.9 * self.max_rows:
            time.sleep(5)


# --------------------------------------------------------------- publisher
class EventPublisher:
    def __init__(self, cfg, outbox: Outbox, tls):
        self.gw = cfg["gateway"]
        self.offset = cfg["site"]["utc_offset"]
        self.commission_rp = cfg["read_points"][cfg["commissioning"]["station"]]
        self.outbox = outbox
        self.tls = tls
        self.alarm_cfg = cfg["alarm"]
        self.withheld = self._load_withheld(cfg["outbox"].get("withheld_file"))

    @staticmethod
    def _load_withheld(path):
        """One EPC URI per line. Events naming one of these are kept back."""
        if not path:
            return frozenset()
        with open(path) as fh:
            return frozenset(x.strip() for x in fh if x.strip())

    # ------------------------------------------------------- event builders
    def _base(self, kind, action, t, biz_step, disposition, read_point,
              biz_location=None):
        ev = {
            "type": kind,
            "action": action,
            "eventTime": iso_z(t),
            "eventTimeZoneOffset": self.offset,
            "bizStep": biz_step,
            "disposition": disposition,
            "readPoint": {"id": read_point},
        }
        if biz_location:
            ev["bizLocation"] = {"id": biz_location}
        ev["mil:app"] = APP
        return ev

    def tray_commissioned(self, uri, t):
        rp = self.commission_rp
        ev = self._base("ObjectEvent", "ADD", t, "commissioning", "active",
                        rp["sgln"], rp["biz_location"])
        ev["epcList"] = [uri]
        self._enqueue("COM", ev)

    def tray_received(self, uri, t, rp, order_no):
        ev = self._base("ObjectEvent", "OBSERVE", t, "receiving", "in_progress",
                        rp.sgln, rp.biz_location)
        ev["epcList"] = [uri]
        ev["bizTransactionList"] = [self._loan_order(order_no)]
        self._enqueue("RCV", ev)

    def case_unpacked(self, sscc_uri, t, rp):
        ev = self._base("AggregationEvent", "DELETE", t, "unpacking",
                        "in_progress", rp.sgln, rp.biz_location)
        ev["parentID"] = sscc_uri
        ev["childEPCs"] = []
        self._enqueue("RCV", ev)

    def tray_decontaminated(self, uri, t, rp):
        ev = self._base("ObjectEvent", "OBSERVE", t, "decontaminating",
                        "in_progress", rp.sgln, rp.biz_location)
        ev["epcList"] = [uri]
        self._enqueue("PRC", ev)

    INSPECTION = {
        "complete": "completeness_verified",
        "damaged": "damaged",
        "short": "awaiting_parts",
    }

    def tray_inspected(self, uri, t, rp, outcome):
        ev = self._base("ObjectEvent", "OBSERVE", t, "inspecting",
                        self.INSPECTION[outcome], rp.sgln, rp.biz_location)
        ev["epcList"] = [uri]
        self._enqueue("PRC", ev)

    def case_packed(self, sscc_uri, tray_uris, t, rp):
        ev = self._base("AggregationEvent", "ADD", t, "packing", "in_progress",
                        rp.sgln, rp.biz_location)
        ev["parentID"] = sscc_uri
        ev["childEPCs"] = sorted(tray_uris)
        self._enqueue("PCK", ev)

    def tray_shipped(self, uri, t, rp, order_no):
        # gone from the building: no bizLocation
        ev = self._base("ObjectEvent", "OBSERVE", t, "shipping", "in_transit",
                        rp.sgln)
        ev["epcList"] = [uri]
        ev["bizTransactionList"] = [self._loan_order(order_no)]
        self._enqueue("SHP", ev)

    @staticmethod
    def _loan_order(order_no):
        return {"type": "po", "bizTransaction":
                f"urn:epcglobal:cbv:bt:0871943000019:{order_no}"}

    def declare_error(self, event_id, reason, corrective_ids=()):
        """Retract an event already accepted: same event again, with errorDeclaration."""
        found = self.outbox.find_sent(event_id)
        if not found:
            raise KeyError(event_id)
        feed, body = found
        body["eventID"] = event_id
        body["errorDeclaration"] = {
            "declarationTime": iso_z(datetime.now(timezone.utc)),
            "reason": reason,
        }
        if corrective_ids:
            body["errorDeclaration"]["correctiveEventIDs"] = list(corrective_ids)
        self._enqueue(feed, body)

    # -------------------------------------------------------------- sending
    def _enqueue(self, feed, ev):
        named = set(ev.get("epcList", [])) | set(ev.get("childEPCs", []))
        state = "WITHHELD" if named & self.withheld else "PENDING"
        self.outbox.add(feed, ev, state)

    def _document(self, ev):
        return {
            "@context": [EPCIS_CONTEXT, {"mil": MIL_NS}],
            "type": "EPCISDocument",
            "schemaVersion": "2.0",
            "creationDate": iso_z(datetime.now(timezone.utc)),
            "epcisBody": {"eventList": [ev]},
        }

    def _send_row(self, row):
        row_id, feed, body, attempts = row
        ev = json.loads(body)
        if "eventID" not in ev:
            ev["eventID"] = f"urn:uuid:{uuid.uuid4()}"
        doc = json.dumps(self._document(ev))
        try:
            conn = http.client.HTTPSConnection(
                self.gw["host"], self.gw["port"],
                timeout=self.gw["timeout_s"], context=self.tls)
            conn.request("POST", self.gw["path"], body=doc, headers={
                "Content-Type": "application/ld+json",
                "GS1-EPCIS-Version": "2.0.0",
                "X-Feed": feed})
            resp = conn.getresponse()
            answer = resp.read()
            conn.close()
        except OSError as exc:
            log.info("row %d: %s", row_id, exc)
            self.outbox.retry_later(row_id, attempts)
            return
        if 200 <= resp.status < 300:
            self.outbox.sent(row_id, ev["eventID"], resp.getheader("GS1-Capture-ID"))
        elif 400 <= resp.status < 500 and resp.status not in (408, 429):
            self.outbox.rejected(row_id, answer[:300])
        else:
            self.outbox.retry_later(row_id, attempts)

    def _loop(self):
        while True:
            rows = self.outbox.due()
            for row in rows:
                self._send_row(row)
            if not rows:
                time.sleep(1)
                self.outbox.purge()

    def start(self):
        threading.Thread(target=self._loop, name="sender", daemon=True).start()

    # ---------------------------------------------------- health and alarms
    def heartbeat(self):
        conn = http.client.HTTPSConnection(
            self.gw["host"], self.gw["port"],
            timeout=self.gw["timeout_s"], context=self.tls)
        try:
            conn.request("POST", self.gw["heartbeat_path"], body=json.dumps(
                {"app": APP, "site": "FW1", "unsent": self.outbox.unsent()}),
                headers={"Content-Type": "application/json"})
            conn.getresponse().read()
        except OSError as exc:
            log.warning("heartbeat failed: %s", exc)
        finally:
            conn.close()

    def alarm(self, text):
        log.critical(text)
        with smtplib.SMTP(self.alarm_cfg["smtp_host"]) as s:
            s.sendmail(self.alarm_cfg["from"], self.alarm_cfg["to"],
                       f"Subject: TrayTrace alarm\n\n{text}\n")
