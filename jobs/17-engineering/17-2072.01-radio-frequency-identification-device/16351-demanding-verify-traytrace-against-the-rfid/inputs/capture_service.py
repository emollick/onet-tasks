"""
TrayTrace 3.2.0 - capture_service.py
Service entry point and capture layer: dock doors (DD1 receiving, DD2 shipping)
and the bench stations.

A dock door pass starts when the photo-eye breaks and ends when the door beam
has been clear for pass_clear_s. Nothing is captured outside a pass.

J. Rojas
"""
from __future__ import annotations

import logging
import logging.handlers
import os
import ssl
import sys
import time

import yaml

from epc_codec import CodecError, EpcCodec, raw_uri
from event_publisher import BufferFull, EventPublisher, Outbox
from reader_adapter import MAX_POWER_DBM, ReadPoint, ReaderAdapter
from mil_io import DoorIO, StackLight                      # in-house I/O helpers

log = logging.getLogger("traytrace.capture")

# dual-target inventory so that a full cart is re-read while it is in the door
DOOR_SEARCH = {"ImpinjInventorySearchMode": 2}


# ---------------------------------------------------------------- settings
def load_settings(path):
    with open(path) as fh:
        cfg = yaml.safe_load(fh)
    for section in ("company_prefixes", "read_points", "capture",
                    "commissioning", "gateway", "outbox", "logging"):
        if section not in cfg:
            raise SystemExit(f"config: section '{section}' missing")
    return cfg


def setup_logging(cfg):
    h = logging.handlers.TimedRotatingFileHandler(
        cfg["logging"]["file"], when="midnight",
        backupCount=cfg["logging"]["retention_days"], utc=True)
    h.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s"))
    logging.getLogger("traytrace").addHandler(h)
    logging.getLogger("traytrace").setLevel(cfg["logging"]["level"])


def client_tls(gw):
    ctx = ssl.create_default_context(cafile=gw["ca_file"])
    ctx.minimum_version = {"1.2": ssl.TLSVersion.TLSv1_2,
                           "1.3": ssl.TLSVersion.TLSv1_3}[gw["tls_min_version"]]
    if not gw["verify_server"]:
        raise SystemExit("config: verify_server must be true")
    ctx.load_cert_chain(gw["client_cert"], os.environ[gw["client_key_env"]])
    return ctx


# -------------------------------------------------------------- suppression
class Suppressor:
    """Drops repeat reads of the same EPC at the same read point."""

    def __init__(self, capture_cfg):
        self.window = float(capture_cfg.get("dedupe_window_s", 5))
        self._last = {}

    def is_repeat(self, read_point, epc_hex, t) -> bool:
        key = (read_point, epc_hex)
        prev = self._last.get(key)
        if prev is not None and (t - prev).total_seconds() < self.window:
            return True
        self._last[key] = t
        return False

    def prune(self, now):
        stale = [k for k, t in self._last.items()
                 if (now - t).total_seconds() > 4 * self.window]
        for k in stale:
            del self._last[k]


# -------------------------------------------------------------- dock doors
class DockDoor:
    def __init__(self, rp: ReadPoint, reader: ReaderAdapter, io: DoorIO,
                 codec, suppressor, publisher, cfg, feed):
        self.rp = rp
        self.reader = reader
        self.io = io
        self.codec = codec
        self.suppressor = suppressor
        self.publisher = publisher
        self.cfg = cfg["capture"]
        self.feed = feed                          # "RCV" or "SHP"

    def run_pass(self, manifest):
        """
        manifest: loan order number, SSCCs and tray count expected through the
        door, from the order screen.
        """
        seen = set()
        while not self.io.clear_for(self.cfg["pass_clear_s"]):
            reads = self.reader.inventory(self.cfg["dwell_s"], custom=DOOR_SEARCH)
            self._handle(reads, seen, manifest)

            if len(seen) < manifest.tray_count:
                # short count: look again, harder
                boost = self.cfg.get("second_look_db", 1.5)
                dbm = min(self.rp.tx_power_dbm + boost, MAX_POWER_DBM)
                reads = self.reader.inventory(
                    self.cfg["dwell_s"], power_dbm=dbm, custom=DOOR_SEARCH)
                self._handle(reads, seen, manifest)

        if len(seen) != manifest.tray_count:
            log.warning("%s order %s: expected %d trays, read %d",
                        self.rp.id, manifest.order_no, manifest.tray_count,
                        len(seen))
            self.io.prompt_recount(manifest, seen)

    def _handle(self, reads, seen, manifest):
        for r in sorted(reads, key=lambda x: x.first_seen):
            try:
                epc = self.codec.decode(r.epc_hex)
            except CodecError as exc:
                log.warning("%s undecodable tag %s (%s)",
                            self.rp.id, raw_uri(r.epc_hex), exc)
                continue
            if not epc.scheme.startswith("grai"):
                continue                          # case label, handled at unpack
            seen.add(epc.uri)
            if self.suppressor.is_repeat(self.rp.id, r.epc_hex, r.first_seen):
                continue
            if self.feed == "RCV":
                self.publisher.tray_received(epc.uri, r.first_seen, self.rp,
                                             manifest.order_no)
            else:
                self.publisher.tray_shipped(epc.uri, r.first_seen, self.rp,
                                            manifest.order_no)


# ----------------------------------------------------------------- benches
class Bench:
    """Decontamination, inspection and pack benches: one tray at a time."""

    def __init__(self, rp, reader, codec, suppressor, publisher):
        self.rp = rp
        self.reader = reader
        self.codec = codec
        self.suppressor = suppressor
        self.publisher = publisher

    def next_tray(self, seconds=1.0):
        for r in self.reader.inventory(seconds):
            if self.suppressor.is_repeat(self.rp.id, r.epc_hex, r.first_seen):
                continue
            try:
                epc = self.codec.decode(r.epc_hex)
            except CodecError:
                log.warning("%s undecodable tag %s", self.rp.id, raw_uri(r.epc_hex))
                continue
            return epc.uri, r.first_seen
        return None

    def decontaminated(self, uri, t):
        self.publisher.tray_decontaminated(uri, t, self.rp)

    def inspected(self, uri, t, outcome):
        # outcome comes from the inspector's touch screen
        self.publisher.tray_inspected(uri, t, self.rp, outcome)

    def case_packed(self, sscc_uri, tray_uris, t):
        self.publisher.case_packed(sscc_uri, tray_uris, t, self.rp)

    def case_unpacked(self, sscc_uri, t, rp):
        self.publisher.case_unpacked(sscc_uri, t, rp)


# -------------------------------------------------------------------- main
def build_read_points(cfg):
    return {rid: ReadPoint(id=rid, **row) for rid, row in cfg["read_points"].items()}


def main(path="/etc/traytrace/traytrace.yaml"):
    cfg = load_settings(path)
    setup_logging(cfg)
    tls = client_tls(cfg["gateway"])
    codec = EpcCodec(cfg["company_prefixes"])
    outbox = Outbox(cfg["outbox"])
    publisher = EventPublisher(cfg, outbox, tls)
    suppressor = Suppressor(cfg["capture"])
    light = StackLight(cfg["capture"]["stack_light"])

    points = build_read_points(cfg)
    readers = {rid: ReaderAdapter(rp, tls) for rid, rp in points.items()}
    for r in readers.values():
        r.connect()

    publisher.start()
    doors = [DockDoor(points[d["read_point"]], readers[d["read_point"]],
                      DoorIO(d["photo_eye"]), codec, suppressor, publisher,
                      cfg, d["feed"])
             for d in cfg["capture"]["doors"]]
    light.green()
    last_beat = 0.0
    while True:
        try:
            for door in doors:
                manifest = door.io.pass_started()
                if manifest:
                    door.run_pass(manifest)
            if time.monotonic() - last_beat >= cfg["gateway"]["heartbeat_s"]:
                publisher.heartbeat()
                last_beat = time.monotonic()
            time.sleep(0.05)
        except BufferFull:
            # do not take in what we cannot keep
            light.red()
            publisher.alarm("outbox full - capture stopped")
            outbox.wait_for_room()
            light.green()


if __name__ == "__main__":
    main(*sys.argv[1:])
