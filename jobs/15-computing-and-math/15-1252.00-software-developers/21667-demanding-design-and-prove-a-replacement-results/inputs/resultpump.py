#!/usr/bin/env python3
"""
resultpump 3.4.2 - outbound results dispatcher
Balcones Reference Laboratories, Integration Engineering

Takes verified results from OUTBOUND_QUEUE (written by the LIS export job),
wraps each one in an HL7 v2 ORU^R01 and sends it to the client's endpoint over
MLLP. One process, N worker threads, one TCP connection per endpoint.

    python resultpump.py resultpump.ini

History
  2019-08  3.0    rewrite of the VB service (GD)
  2021-02  3.1    error queue, 5 attempts instead of retry-forever
  2022-11  3.2    persistent connections
  2024-06  3.4    worker count to ini, 8 -> 16
  2025-10  3.4.2  reply parsing for HCHE (multi-segment ACK)
"""
import configparser
import logging
import random
import socket
import sqlite3
import string
import sys
import threading
import time
from datetime import datetime

log = logging.getLogger("resultpump")

VT, FS, CR = b"\x0b", b"\x1c", b"\x0d"

SCHEMA = """
CREATE TABLE IF NOT EXISTS outbound_queue (
    msg_id        INTEGER PRIMARY KEY,
    endpoint      TEXT NOT NULL,      -- EP-nnn
    accession     TEXT NOT NULL,      -- OBR-3
    result_status TEXT NOT NULL,      -- OBR-25: P, F or C
    priority      TEXT NOT NULL,      -- R, S or C (critical)
    size_kb       REAL NOT NULL,
    body          TEXT NOT NULL,      -- HL7 segments after MSH, CR separated
    verified_at   TEXT NOT NULL,      -- set by the LIS when the result is released
    status        TEXT NOT NULL DEFAULT 'NEW',   -- NEW, CLAIMED, DELIVERED, PARKED
    claimed_at    TEXT
);
CREATE INDEX IF NOT EXISTS ix_queue_status ON outbound_queue (status, verified_at, msg_id);
CREATE TABLE IF NOT EXISTS outbound_log (
    msg_id INTEGER, ctl_id TEXT, endpoint TEXT, accession TEXT,
    result_status TEXT, priority TEXT, size_kb REAL,
    verified_at TEXT, claimed_at TEXT, sent_at TEXT, closed_at TEXT,
    attempt INTEGER, outcome TEXT, ack_code TEXT, queue_status TEXT
);
CREATE TABLE IF NOT EXISTS endpoints (
    endpoint TEXT PRIMARY KEY, client TEXT, host TEXT, port INTEGER,
    facility TEXT, active INTEGER DEFAULT 1
);
"""


def now():
    return datetime.now().isoformat(sep=" ", timespec="milliseconds")


def new_control_id():
    return "".join(random.choices(string.digits + string.ascii_uppercase, k=7))


class Store:
    """Queue tables. sqlite3 on a workstation, SQL Server (ODBC) in production.
    Keep statements to what both accept: '?' parameters, no LIMIT or TOP."""

    COLS = ("msg_id", "endpoint", "accession", "result_status", "priority",
            "size_kb", "body", "verified_at")

    def __init__(self, dsn):
        self.dsn = dsn
        self.local = threading.local()

    def db(self):
        if not hasattr(self.local, "conn"):
            self.local.conn = sqlite3.connect(self.dsn, timeout=30)
        return self.local.conn

    def create(self):
        self.db().executescript(SCHEMA)
        self.db().commit()

    def recover(self):
        """Anything left CLAIMED by a previous run goes back in the queue."""
        cur = self.db().execute(
            "UPDATE outbound_queue SET status='NEW', claimed_at=NULL WHERE status='CLAIMED'")
        self.db().commit()
        return cur.rowcount

    def endpoints(self):
        rows = self.db().execute(
            "SELECT endpoint, host, port, facility FROM endpoints WHERE active=1")
        return {r[0]: (r[1], r[2], r[3]) for r in rows}

    def claim_next(self):
        """Oldest verified result first. Returns a dict, or None if nothing waits."""
        db = self.db()
        while True:
            row = db.execute(
                "SELECT " + ", ".join(self.COLS) + " FROM outbound_queue "
                "WHERE status='NEW' ORDER BY verified_at, msg_id").fetchone()
            if row is None:
                return None
            stamp = now()
            cur = db.execute(
                "UPDATE outbound_queue SET status='CLAIMED', claimed_at=? "
                "WHERE msg_id=? AND status='NEW'", (stamp, row[0]))
            db.commit()
            if cur.rowcount == 1:
                msg = dict(zip(self.COLS, row))
                msg["claimed_at"] = stamp
                return msg
            # another worker got it, go round again

    def log_attempt(self, msg, ctl_id, sent_at, closed_at, attempt, outcome, ack_code, queue_status):
        self.db().execute(
            "INSERT INTO outbound_log VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (msg["msg_id"], ctl_id, msg["endpoint"], msg["accession"], msg["result_status"],
             msg["priority"], msg["size_kb"], msg["verified_at"], msg["claimed_at"],
             sent_at, closed_at, attempt, outcome, ack_code, queue_status))
        self.db().commit()

    def finish(self, msg, status):
        self.db().execute("UPDATE outbound_queue SET status=? WHERE msg_id=?",
                          (status, msg["msg_id"]))
        self.db().commit()


class Endpoint:
    """One client connection. The lock keeps the link single file, so results
    go out in the order they were claimed."""

    def __init__(self, code, host, port, facility, ack_timeout):
        self.code = code
        self.addr = (host, port)
        self.facility = facility
        self.ack_timeout = ack_timeout
        self.lock = threading.Lock()
        self.sock = None

    def connect(self):
        self.sock = socket.create_connection(self.addr, timeout=self.ack_timeout)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)

    def close(self):
        if self.sock is not None:
            try:
                self.sock.close()
            finally:
                self.sock = None

    def exchange(self, payload):
        """Send one framed message, return the reply text. Raises OSError
        (socket.timeout included) if no reply arrives in ack_timeout seconds."""
        if self.sock is None:
            self.connect()
        self.sock.settimeout(self.ack_timeout)
        self.sock.sendall(VT + payload + FS + CR)
        buf = b""
        while not buf.endswith(FS + CR):
            chunk = self.sock.recv(65536)
            if not chunk:
                raise ConnectionError("closed by peer")
            buf += chunk
        return buf.strip(VT + FS + CR).decode("utf-8", "replace")


def build_message(msg, ctl_id, facility):
    msh = "|".join(["MSH", "^~\\&", "BRLLIS", "BALCONES", facility, msg["endpoint"],
                    datetime.now().strftime("%Y%m%d%H%M%S"), "", "ORU^R01^ORU_R01",
                    ctl_id, "P", "2.5.1"])
    return (msh + "\r" + msg["body"]).encode("utf-8")


def ack_code(reply):
    for seg in reply.split("\r"):
        if seg.startswith("MSA|"):
            return seg.split("|")[1]
    return None


class Metrics:
    """Feeds the NOC dashboard tile 'Result send time (p95)'."""

    def __init__(self):
        self.lock = threading.Lock()
        self.samples = []

    def add(self, claimed_at, closed_at):
        d = datetime.fromisoformat(closed_at) - datetime.fromisoformat(claimed_at)
        with self.lock:
            self.samples.append(d.total_seconds())

    def p95(self):
        with self.lock:
            s = sorted(self.samples)
            self.samples = []
        return s[int(0.95 * (len(s) - 1))] if s else None


class Worker(threading.Thread):

    def __init__(self, n, store, endpoints, cfg, metrics, stopping):
        super().__init__(name="pump-%02d" % n, daemon=True)
        self.store = store
        self.endpoints = endpoints
        self.max_attempts = cfg.getint("pump", "max_attempts")
        self.backoff = cfg.getfloat("pump", "retry_backoff_s")
        self.poll = cfg.getfloat("pump", "poll_interval_s")
        self.metrics = metrics
        self.stopping = stopping

    def run(self):
        while not self.stopping.is_set():
            msg = self.store.claim_next()
            if msg is None:
                self.stopping.wait(self.poll)
                continue
            try:
                self.deliver(msg)
            except Exception:
                log.exception("msg %s", msg["msg_id"])
                self.store.finish(msg, "PARKED")

    def deliver(self, msg):
        ep = self.endpoints[msg["endpoint"]]
        with ep.lock:
            for attempt in range(1, self.max_attempts + 1):
                ctl_id = new_control_id()
                payload = build_message(msg, ctl_id, ep.facility)
                sent_at = now()
                try:
                    code = ack_code(ep.exchange(payload))
                except OSError as exc:
                    ep.close()
                    last = attempt == self.max_attempts
                    self.store.log_attempt(msg, ctl_id, sent_at, now(), attempt, "TIMEOUT", "",
                                           "PARKED" if last else "RETRY")
                    log.warning("%s msg %s attempt %d: %s", ep.code, msg["msg_id"], attempt, exc)
                    if not last:
                        time.sleep(self.backoff)
                    continue
                if code is None:
                    log.warning("%s msg %s: reply without MSA", ep.code, msg["msg_id"])
                closed_at = now()
                self.store.log_attempt(msg, ctl_id, sent_at, closed_at, attempt, "ACK",
                                       code or "", "DELIVERED")
                self.store.finish(msg, "DELIVERED")
                self.metrics.add(msg["claimed_at"], closed_at)
                return
            self.store.finish(msg, "PARKED")
            log.error("%s msg %s parked after %d attempts", ep.code, msg["msg_id"], self.max_attempts)


def main(path):
    cfg = configparser.ConfigParser()
    cfg.read(path)
    logging.basicConfig(level=cfg.get("log", "level"),
                        format="%(asctime)s %(threadName)s %(levelname)s %(message)s")
    store = Store(cfg.get("db", "dsn"))
    store.create()
    log.info("recovered %d claimed rows", store.recover())
    timeout = cfg.getfloat("pump", "ack_timeout_s")
    endpoints = {code: Endpoint(code, host, port, fac, timeout)
                 for code, (host, port, fac) in store.endpoints().items()}
    metrics, stopping = Metrics(), threading.Event()
    workers = [Worker(i, store, endpoints, cfg, metrics, stopping)
               for i in range(cfg.getint("pump", "workers"))]
    for w in workers:
        w.start()
    log.info("%d workers, %d endpoints", len(workers), len(endpoints))
    try:
        while True:
            time.sleep(cfg.getfloat("log", "dashboard_interval_s"))
            p95 = metrics.p95()
            if p95 is not None:
                log.info("send time p95 %.1f s", p95)
    except KeyboardInterrupt:
        stopping.set()
        for w in workers:
            w.join(timeout=timeout)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "resultpump.ini")
