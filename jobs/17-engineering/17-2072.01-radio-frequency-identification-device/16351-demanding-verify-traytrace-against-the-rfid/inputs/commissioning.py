"""
TrayTrace 3.2.0 - commissioning.py
Commissioning bench: scan the DataMatrix on the tray, write the tag, verify,
lock, log, and publish the commissioning event. Also writes the SSCC-96
shipping labels for the pack bench.

Change notes
  3.1.0  shipping labels now written and locked here (were pre-encoded rolls)
  3.1.4  retry once on failed EPC write
  3.2.0  publish to Gateway

J. Rojas
"""
from __future__ import annotations

import csv
import hashlib
import hmac
import logging
import os
from datetime import datetime, timezone

from epc_codec import CodecError, EpcCodec
from reader_adapter import ReaderAdapter

log = logging.getLogger("traytrace.commission")

BUILD = "3.2.0"

# Gen2 Lock: kill password, access password and EPC bank -> secured state only.
# TID and user memory left alone.
LOCK_PAYLOAD = 0xFC2B0

KILL_PASSWORD = 0x00000000     # zero = tag cannot be killed


class CommissionError(RuntimeError):
    pass


def access_password(tid: str) -> int:
    """Per-tag access password, derived so that we never have to store it."""
    secret = os.environ["TRAYTRACE_TAG_SECRET"].encode()
    n = 0
    while True:
        digest = hmac.new(secret, f"{tid}:{n}".encode(), hashlib.sha256).digest()
        pwd = int.from_bytes(digest[:4], "big")
        if pwd:
            return pwd
        n += 1


class CommissioningStation:
    def __init__(self, reader: ReaderAdapter, codec: EpcCodec, publisher, cfg):
        self.reader = reader
        self.codec = codec
        self.publisher = publisher
        self.log_path = cfg["commissioning"]["log_file"]
        self.station = cfg["commissioning"]["station"]

    # --------------------------------------------------------------- trays
    def commission_tray(self, marked_grai, marked_serial, set_no, operator):
        epc = self.codec.encode_tray(marked_grai, marked_serial)
        tid = self._single_tag_in_field()
        result = self._write_verify_lock(tid, epc)
        self._log(operator, set_no, marked_grai, marked_serial, epc, tid, result)
        if result != "OK":
            raise CommissionError(f"{marked_grai}/{marked_serial}: {result}")
        uri = self.codec.decode(epc).uri
        self.publisher.tray_commissioned(uri, datetime.now(timezone.utc))
        return uri

    # ----------------------------------------------------- shipping labels
    def write_shipping_label(self, sscc18, operator):
        epc = self.codec.encode_sscc(sscc18)
        tid = self._single_tag_in_field()
        result = self._write_verify_lock(tid, epc)
        if result != "OK":
            raise CommissionError(f"SSCC {sscc18}: {result}")
        return self.codec.decode(epc).uri

    # -------------------------------------------------------------- common
    def _single_tag_in_field(self) -> str:
        reads = self.reader.inventory(seconds=0.5)
        epcs = {r.epc_hex for r in reads}
        if len(epcs) != 1:
            raise CommissionError(f"{len(epcs)} tags on the plate, need exactly 1")
        return self.reader.read_tid(epcs.pop())

    def _write_verify_lock(self, tid, epc) -> str:
        pwd = access_password(tid)

        # a tag that has been through here before already carries its password
        for current in (0, pwd):
            res = self.reader.write_epc(tid, epc, current)
            if res.ok:
                break
        else:
            return f"WRITE_FAIL 0x{res.error_code or 0:02X}"

        if self.reader.read_epc(tid) != epc:
            return "VERIFY_FAIL"

        if not self.reader.write_passwords(tid, KILL_PASSWORD, pwd, current).ok:
            return "PWD_FAIL"
        if not self.reader.lock(tid, LOCK_PAYLOAD, pwd).ok:
            return "LOCK_FAIL"
        return "OK"

    def _log(self, operator, set_no, grai, serial, epc, tid, result):
        with open(self.log_path, "a", newline="") as fh:
            csv.writer(fh).writerow([
                datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                BUILD, self.station, operator, set_no, grai, serial, epc, tid,
                f"{LOCK_PAYLOAD:05X}", result])
