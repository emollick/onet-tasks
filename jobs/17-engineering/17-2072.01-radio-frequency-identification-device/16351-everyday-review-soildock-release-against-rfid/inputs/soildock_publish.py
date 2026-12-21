"""SoilDock events and publishing.

Builds the EPCIS 2.0 events, keeps them in a local SQLite outbox and sends
them to the broker oldest first.

Alapaha Linen Service - Auto-ID Applications        A. Wheeler
"""
from __future__ import annotations

import json
import sqlite3
import threading
import time
import uuid
from datetime import datetime, timezone

from alu_broker import BrokerClient, BrokerError
from alu_common import epcis_schema, jsonlog, metrics

CONTEXT = [
    "https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld",
    {"alu": "https://ns.alapahalinen.com/epcis/"},
]

# Eastern time
UTC_OFFSET = "-05:00"

log = jsonlog.get("soildock.publish")


# ---- events ----------------------------------------------------------------

def _event(event_type: str, when: datetime, biz_step: str, disposition: str,
           read_point: str, biz_location: str, version: str) -> dict:
    utc = when.astimezone(timezone.utc)
    return {
        "@context": CONTEXT,
        "type": event_type,
        "eventTime": utc.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
        "eventTimeZoneOffset": UTC_OFFSET,
        "action": "OBSERVE",
        "bizStep": biz_step,
        "disposition": disposition,
        "readPoint": {"id": read_point},
        "bizLocation": {"id": biz_location},
        "alu:appVersion": version,
    }


def cart_arrival(cart: str, when: datetime, read_point: str, biz_location: str,
                 customer_no: str | None, version: str) -> dict:
    event = _event("ObjectEvent", when, "arriving", "in_progress",
                   read_point, biz_location, version)
    event["epcList"] = [cart]
    if customer_no:
        event["alu:customerNo"] = customer_no
    return event


def cart_count(cart: str | None, items: list[str], when: datetime, read_point: str,
               biz_location: str, foreign: int, version: str) -> dict:
    event = _event("AggregationEvent", when, "receiving", "in_progress",
                   read_point, biz_location, version)
    if cart:
        event["parentID"] = cart
    event["childEPCs"] = items
    event["alu:itemCount"] = len(items)
    event["alu:foreignCount"] = foreign
    return event


def legacy_tags(tags: list[str], when: datetime, read_point: str, biz_location: str,
                version: str) -> dict:
    event = _event("ObjectEvent", when, "inspecting", "needs_replacement",
                   read_point, biz_location, version)
    event["epcList"] = tags
    return event


# ---- outbox and sending ----------------------------------------------------

class Publisher:
    def __init__(self, cfg: dict, version: str):
        b = cfg["broker"]
        self.topics = b["topics"]
        self.ack_timeout_s = b["ack_timeout_s"]
        self.retry_start_s = b["retry_start_s"]
        self.retry_max_s = b["retry_max_s"]
        self.hold_s = cfg["outbox"]["hold_hours"] * 3600
        self.max_events = cfg["outbox"]["max_events"]
        self.client = BrokerClient(
            b["host"], b["port"],
            client_id=b["client_id"],
            username=b["username"],
            password=b["password"],
            tls_min=cfg["tls"]["min_version"],
            ca_file=cfg["tls"]["ca_file"],
            verify=True,
            clean_session=False,
        )
        self._db = sqlite3.connect(cfg["outbox"]["path"], check_same_thread=False)
        self._db.execute("PRAGMA synchronous=FULL")
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS outbox ("
            " seq INTEGER PRIMARY KEY AUTOINCREMENT,"
            " queued REAL NOT NULL, kind TEXT NOT NULL, body TEXT NOT NULL)")
        self._db.commit()
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, name="publisher", daemon=True)

    @property
    def connected(self) -> bool:
        return self.client.connected

    def start(self) -> None:
        self.client.connect()
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        self._wake.set()
        self._thread.join(timeout=self.ack_timeout_s + 1)
        self.client.close()

    def queue_depth(self) -> int:
        with self._lock:
            return self._db.execute("SELECT COUNT(*) FROM outbox").fetchone()[0]

    def submit(self, kind: str, event: dict) -> bool:
        """Check an event and queue it. Survives a restart once this returns."""
        problems = epcis_schema.check(event)
        if problems:
            log.error("event failed schema check, skipped",
                      extra={"kind": kind, "problems": problems})
            return False
        with self._lock:
            self._db.execute("INSERT INTO outbox (queued, kind, body) VALUES (?, ?, ?)",
                             (time.time(), kind, json.dumps(event)))
            self._trim()
            self._db.commit()
        self._wake.set()
        return True

    def _trim(self) -> None:
        """Drop what is past the hold time or over the row limit."""
        self._db.execute("DELETE FROM outbox WHERE queued < ?", (time.time() - self.hold_s,))
        self._db.execute(
            "DELETE FROM outbox WHERE seq <= "
            "(SELECT COALESCE(MAX(seq), 0) FROM outbox) - ?", (self.max_events,))

    def _run(self) -> None:
        delay = self.retry_start_s
        while not self._stop.is_set():
            self._wake.clear()
            if self._drain():
                delay = self.retry_start_s
                self._wake.wait()
            else:
                self._stop.wait(delay)
                delay = min(delay * 2, self.retry_max_s)

    def _drain(self) -> bool:
        """Send queued events in order. False if the broker did not take one."""
        while not self._stop.is_set():
            with self._lock:
                row = self._db.execute(
                    "SELECT seq, kind, body FROM outbox ORDER BY seq LIMIT 1").fetchone()
            metrics.gauge("queue_depth", self.queue_depth())
            if row is None:
                return True
            seq, kind, body = row
            if not self._send(kind, json.loads(body)):
                return False
            with self._lock:
                self._db.execute("DELETE FROM outbox WHERE seq = ?", (seq,))
                self._db.commit()
        return True

    def _send(self, kind: str, event: dict) -> bool:
        event["eventID"] = f"urn:uuid:{uuid.uuid4()}"
        try:
            self.client.publish(self.topics[kind], json.dumps(event), qos=1,
                                ack_timeout_s=self.ack_timeout_s)
            return True
        except BrokerError as exc:
            log.warning("publish failed, will retry",
                        extra={"kind": kind, "error": str(exc)})
            return False
