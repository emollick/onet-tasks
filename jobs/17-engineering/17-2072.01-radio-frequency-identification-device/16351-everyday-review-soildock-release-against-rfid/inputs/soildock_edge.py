"""SoilDock edge service - soil-side cart receiving.

Portal readers at the dock doors pick up the cart tag as it comes off the
truck. The tunnel reader then counts what is in the cart. Both raise events,
which soildock_publish puts on the broker for LinenTrak.

Run:  python soildock_edge.py /etc/soildock/soildock.prod.yaml

Alapaha Linen Service - Auto-ID Applications        A. Wheeler
"""
from __future__ import annotations

import signal
import sys
import threading
from collections import Counter

import pyodbc
import requests

from alu_common import config, health, jsonlog, metrics, vault
from alu_device import ReaderAdapter

from soildock_publish import Publisher, cart_arrival, cart_count, legacy_tags

__version__ = "2.4.0-rc2"

GRAI_96 = 0x33
GIAI_96 = 0x34

ITEM, CART, LEGACY, FOREIGN = "item", "cart", "legacy", "foreign"

# Reads weaker than this are stray tags from the next door or the sort deck.
# Set during the Tifton walk test 3/5 (Valdosta was -67).
RSSI_FLOOR_DBM = -62

log = jsonlog.get("soildock.edge")


def decode_epc(epc_hex: str, company_prefix: str) -> tuple[str, str]:
    """EPC memory contents to (kind, URI).

    96 bits: header 8 | filter 3 | partition 3 | company prefix 24 | rest 58
    Partition 5 = 7-digit prefix. GRAI rest = asset type 20 + serial 38.
    GIAI rest = individual asset reference 58.
    """
    epc_hex = epc_hex.upper()
    if len(epc_hex) == 24:
        bits = int(epc_hex, 16)
        header = bits >> 88
        partition = (bits >> 82) & 0x7
        prefix = f"{(bits >> 58) & 0xFFFFFF:07d}"
        if partition == 5 and prefix == company_prefix:
            if header == GRAI_96:
                asset_type = (bits >> 38) & 0xFFFFF
                serial = bits & ((1 << 38) - 1)
                return ITEM, f"urn:epc:id:grai:{prefix}.{asset_type:05d}.{serial}"
            if header == GIAI_96:
                return CART, f"urn:epc:id:giai:{prefix}.{bits & ((1 << 58) - 1)}"
        if epc_hex.startswith("E280"):
            return LEGACY, f"urn:epc:raw:96.x{epc_hex}"
    return FOREIGN, ""


class CartLookup:
    """Customer number for a cart, from LinenTrak (EX-2025-019)."""

    def __init__(self, cfg: dict):
        self._conn_str = (
            f"DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={cfg['server']};"
            f"DATABASE={cfg['database']};UID={cfg['user']};"
            f"PWD={vault.get_secret(cfg['secret'])};"
            "Encrypt=yes;TrustServerCertificate=no"
        )
        self._timeout = cfg["timeout_s"]

    def customer_no(self, cart_uri: str) -> str | None:
        try:
            with pyodbc.connect(self._conn_str, timeout=self._timeout, readonly=True) as conn:
                row = conn.execute(
                    "SELECT customer_no FROM dbo.v_cart_customer WHERE cart_epc = ?",
                    cart_uri,
                ).fetchone()
            return row[0] if row else None
        except pyodbc.Error as exc:
            # Dock keeps moving without it. LinenTrak fills the gap on its side.
            log.warning("cart lookup failed", extra={"cart": cart_uri, "error": str(exc)})
            return None


class TunnelPass:
    """What was seen between photo-eye blocked and photo-eye clear."""

    def __init__(self):
        self.carts: Counter[str] = Counter()
        self.items: set[str] = set()
        self.legacy: set[str] = set()
        self.foreign: set[str] = set()
        self.last_read = None


class SoilDock:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.prefix = cfg["tags"]["company_prefix"]
        self.cart_repeat_s = cfg["filter"]["cart_repeat_s"]
        self.publisher = Publisher(cfg, __version__)
        self.lookup = CartLookup(cfg["linentrak"])
        self.readers: dict[str, ReaderAdapter] = {}
        self._link_up: dict[str, bool] = {}
        self._link_timers: dict[str, threading.Timer] = {}
        self._seen: dict[str, object] = {}
        self._seen_lock = threading.Lock()
        self._pass: TunnelPass | None = None

    # ---- start / stop ------------------------------------------------------

    def start(self) -> None:
        self.publisher.start()
        for rc in self.cfg["readers"]:
            # Inventory settings live on the reader; we only start and stop it.
            reader = ReaderAdapter(
                rc["host"],
                port=rc["port"],
                tls=rc["tls"],
                ca_file=self.cfg["tls"]["ca_file"],
                keepalive_s=self.cfg["link"]["keepalive_s"],
            )
            name = rc["name"]
            reader.on_link(lambda up, n=name: self.on_link(n, up))
            if rc["role"] == "portal":
                reader.on_read(lambda read, r=rc: self.on_portal_read(r, read))
            else:
                reader.on_read(lambda read, r=rc: self.on_tunnel_read(r, read))
                reader.on_gpi(
                    rc["photo_eye_gpi"],
                    lambda blocked, r=rc: self.on_photo_eye(r, blocked),
                    debounce_ms=rc["photo_eye_debounce_ms"],
                )
            reader.connect()
            reader.start_inventory()
            self.readers[name] = reader
        health.serve(self.cfg["health"]["port"], self.health)
        metrics.start(interval_s=self.cfg["metrics"]["interval_s"])
        log.info("started", extra={"readers": list(self.readers)})

    def stop(self) -> None:
        for reader in self.readers.values():
            reader.stop_inventory()
            reader.close()
        self.publisher.stop()
        log.info("stopped")

    def health(self) -> dict:
        """GET /health"""
        depth = self.publisher.queue_depth()
        return {
            "version": __version__,
            "readers": dict(self._link_up),
            "broker": self.publisher.connected,
            "queue_depth": depth,
            "ok": all(self._link_up.values()) and self.publisher.connected,
        }

    # ---- reader link -------------------------------------------------------

    def on_link(self, name: str, up: bool) -> None:
        self._link_up[name] = up
        metrics.gauge("reader_link", int(up), reader=name)
        timer = self._link_timers.pop(name, None)
        if timer:
            timer.cancel()
        if up:
            log.info("reader link up", extra={"reader": name})
            return
        log.warning("reader link lost", extra={"reader": name})
        timer = threading.Timer(self.cfg["link"]["alarm_s"], self._link_alarm, [name])
        timer.daemon = True
        self._link_timers[name] = timer
        timer.start()

    def _link_alarm(self, name: str) -> None:
        log.error("reader down", extra={"reader": name})
        metrics.alarm("reader_down", reader=name)

    # ---- dock doors --------------------------------------------------------

    def on_portal_read(self, rc: dict, read) -> None:
        self._count_read(rc, read)
        if read.rssi < RSSI_FLOOR_DBM:
            return
        kind, uri = decode_epc(read.epc, self.prefix)
        if kind != CART:
            return
        with self._seen_lock:
            last = self._seen.get(uri)
            self._seen[uri] = read.time
            if last and (read.time - last).total_seconds() < self.cart_repeat_s:
                return
        self.publisher.submit(
            "cart_arrival",
            cart_arrival(uri, read.time, rc["read_point"], self.cfg["site"]["biz_location"],
                         self.lookup.customer_no(uri), __version__),
        )
        log.info("cart arrived", extra={"reader": rc["name"], "cart": uri})
        self.stack_light(rc, on=True)
        off = threading.Timer(rc["stack_light_s"], self.stack_light, [rc, False])
        off.daemon = True
        off.start()

    def stack_light(self, rc: dict, on: bool) -> None:
        """Green light at the door so the driver knows the cart was seen."""
        try:
            requests.put(
                f"https://{rc['host']}/api/v1/device/gpos",
                json={"gpoConfigurations": [
                    {"gpo": rc["stack_light_gpo"], "state": "high" if on else "low"}]},
                auth=("svc_soildock", vault.get_secret(rc["api_secret"])),
                verify=self.cfg["tls"]["ca_file"],
                timeout=2,
            ).raise_for_status()
        except requests.RequestException as exc:
            log.warning("stack light failed", extra={"reader": rc["name"], "error": str(exc)})

    # ---- tunnel ------------------------------------------------------------

    def on_photo_eye(self, rc: dict, blocked: bool) -> None:
        if blocked:
            self._pass = TunnelPass()
            return
        done, self._pass = self._pass, None
        if done is None or done.last_read is None:
            return
        cart = done.carts.most_common(1)[0][0] if done.carts else None
        place = (rc["read_point"], self.cfg["site"]["biz_location"])
        self.publisher.submit(
            "cart_count",
            cart_count(cart, sorted(done.items), done.last_read, *place,
                       len(done.foreign), __version__),
        )
        if done.legacy:
            self.publisher.submit(
                "legacy_tag",
                legacy_tags(sorted(done.legacy), done.last_read, *place, __version__),
            )
        log.info("cart counted", extra={
            "reader": rc["name"], "cart": cart, "items": len(done.items),
            "legacy": len(done.legacy), "foreign": len(done.foreign)})

    def on_tunnel_read(self, rc: dict, read) -> None:
        self._count_read(rc, read)
        current = self._pass
        if current is None or read.rssi < RSSI_FLOOR_DBM:
            return
        kind, uri = decode_epc(read.epc, self.prefix)
        if kind == ITEM:
            current.items.add(uri)
        elif kind == CART:
            current.carts[uri] += 1
        elif kind == LEGACY:
            current.legacy.add(uri)
        else:
            current.foreign.add(read.epc)
        current.last_read = read.time

    # ---- shared ------------------------------------------------------------

    def _count_read(self, rc: dict, read) -> None:
        metrics.count("reads", reader=rc["name"], antenna=read.antenna)
        log.debug("read", extra={
            "reader": rc["name"], "antenna": read.antenna,
            "epc": read.epc, "rssi": read.rssi})


def main() -> None:
    cfg = config.load(sys.argv[1])
    jsonlog.setup(app="soildock", version=__version__, site=cfg["site"]["code"],
                  level=cfg["logging"]["level"], collector=cfg["logging"]["collector"])
    app = SoilDock(cfg)
    done = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: done.set())
    signal.signal(signal.SIGINT, lambda *_: done.set())
    app.start()
    done.wait()
    app.stop()


if __name__ == "__main__":
    main()
