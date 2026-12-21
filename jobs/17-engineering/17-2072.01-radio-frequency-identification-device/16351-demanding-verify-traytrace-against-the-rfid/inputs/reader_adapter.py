"""
TrayTrace 3.2.0 - reader_adapter.py
Reader layer. The rest of the application sees ReaderAdapter, TagRead and
AccessResult; LLRP stays in here.

Readers on site are Impinj Speedway R420 (dock doors) and R220 (benches).

J. Rojas
"""
from __future__ import annotations

import logging
import ssl
from dataclasses import dataclass, field
from datetime import datetime, timezone

from mil_llrp import LLRPClient, AccessSpec, ROSpec      # in-house LLRP 1.1 client

log = logging.getLogger("traytrace.reader")

LLRP_TLS_PORT = 5085
FCC_COUNTRY_CODE = 840
MAX_POWER_DBM = 32.5
MIN_POWER_DBM = 10.0
POWER_STEP_DB = 0.25

IMPINJ_VENDOR_ID = 25882
MODE_INDEX = {"dense_m4": 2, "dense_m8": 3}


class ReaderError(RuntimeError):
    pass


@dataclass(frozen=True)
class TagRead:
    epc_hex: str
    antenna: int
    rssi_dbm: float
    first_seen: datetime        # reader clock, UTC
    tid: str | None = None


@dataclass(frozen=True)
class AccessResult:
    ok: bool
    error_code: int | None = None
    data: str | None = None


@dataclass
class ReadPoint:
    id: str
    host: str
    antennas: list
    tx_power_dbm: float
    session: int
    mode: str
    sgln: str
    biz_location: str
    search: dict = field(default_factory=dict)


def power_index(dbm: float) -> int:
    """R420/R220 TransmitPowerLevelTable: index 1 = 10.00 dBm, 0.25 dB steps."""
    if not MIN_POWER_DBM <= dbm <= MAX_POWER_DBM:
        raise ReaderError(f"power {dbm} dBm outside reader table")
    return int(round((dbm - MIN_POWER_DBM) / POWER_STEP_DB)) + 1


class ReaderAdapter:
    def __init__(self, read_point: ReadPoint, tls: ssl.SSLContext):
        self.rp = read_point
        self._client = LLRPClient(read_point.host, LLRP_TLS_PORT, tls=tls)

    # ---------------------------------------------------------- connection
    def connect(self):
        self._client.connect()
        caps = self._client.get_capabilities()
        if caps.country_code != FCC_COUNTRY_CODE:
            raise ReaderError(
                f"{self.rp.id}: reader region {caps.country_code}, expected FCC")
        skew = abs((caps.utc_now - datetime.now(timezone.utc)).total_seconds())
        if skew > 1.0:
            raise ReaderError(f"{self.rp.id}: reader clock off by {skew:.2f} s")
        log.info("%s connected, fw %s, %d channel hop table",
                 self.rp.id, caps.firmware, caps.hop_channels)

    def close(self):
        self._client.close()

    # ----------------------------------------------------------- inventory
    def inventory(self, seconds: float, power_dbm: float | None = None,
                  custom: dict | None = None) -> list[TagRead]:
        """One timed inventory on every antenna of the read point."""
        dbm = self.rp.tx_power_dbm if power_dbm is None else power_dbm
        spec = ROSpec(
            antennas=self.rp.antennas,
            transmit_power_index=power_index(dbm),
            mode_index=MODE_INDEX[self.rp.mode],
            session=self.rp.session,
            duration_ms=int(seconds * 1000),
            report=("EPC", "AntennaID", "PeakRSSI", "FirstSeenTimestampUTC"),
        )
        for name, val in (custom or {}).items():
            spec.add_custom(IMPINJ_VENDOR_ID, name, val)
        reads = []
        for r in self._client.run(spec):
            reads.append(TagRead(r.epc.upper(), r.antenna_id, r.peak_rssi,
                                 r.first_seen_utc))
        log.debug("%s %.2f dBm %.1f s -> %d reports",
                  self.rp.id, dbm, seconds, len(reads))
        return reads

    # -------------------------------------------------------------- access
    def read_tid(self, epc_hex: str) -> str:
        res = self._access(AccessSpec.read(epc_hex, bank=2, word=0, count=6))
        if not res.ok:
            raise ReaderError(f"TID read failed, code {res.error_code}")
        return res.data

    def read_epc(self, tid: str) -> str:
        res = self._access(AccessSpec.read_by_tid(tid, bank=1, word=2, count=6))
        if not res.ok:
            raise ReaderError(f"EPC read-back failed, code {res.error_code}")
        return res.data.upper()

    def write_epc(self, tid: str, epc_hex: str, access_pwd: int) -> AccessResult:
        return self._access(AccessSpec.write_by_tid(
            tid, bank=1, word=2, data=epc_hex, password=access_pwd))

    def write_passwords(self, tid: str, kill_pwd: int, access_pwd: int,
                        current_pwd: int = 0) -> AccessResult:
        data = f"{kill_pwd:08X}{access_pwd:08X}"
        return self._access(AccessSpec.write_by_tid(
            tid, bank=0, word=0, data=data, password=current_pwd))

    def lock(self, tid: str, payload: int, access_pwd: int) -> AccessResult:
        """payload: 20-bit Gen2 Lock payload, sent as is."""
        return self._access(AccessSpec.lock_by_tid(
            tid, payload=payload & 0xFFFFF, password=access_pwd))

    def _access(self, spec) -> AccessResult:
        r = self._client.access(spec)
        return AccessResult(r.success, r.tag_error_code, r.data)
