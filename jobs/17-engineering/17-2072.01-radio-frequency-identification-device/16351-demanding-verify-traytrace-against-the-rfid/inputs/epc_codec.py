"""
TrayTrace 3.2.0 - epc_codec.py
EPC encode / decode for tray (GRAI-96) and shipping label (SSCC-96) tags.

Bit layout follows GS1 Tag Data Standard. Only the two schemes we write are
encoded here; everything the Gateway accepts is decoded.

J. Rojas
"""
from __future__ import annotations

from dataclasses import dataclass

HDR_SSCC96 = 0x31
HDR_GRAI96 = 0x33
HDR_GRAI170 = 0x37

FILTER_GRAI = 0          # all others
FILTER_SSCC = 2          # full case for transport

# partition -> (company prefix bits, prefix digits, asset type bits, asset type digits)
GRAI_PARTITION = {
    0: (40, 12, 4, 0),
    1: (37, 11, 7, 1),
    2: (34, 10, 10, 2),
    3: (30, 9, 14, 3),
    4: (27, 8, 17, 4),
    5: (24, 7, 20, 5),
    6: (20, 6, 24, 6),
}

# partition -> (company prefix bits, prefix digits, serial ref bits, serial ref digits)
SSCC_PARTITION = {
    0: (40, 12, 18, 5),
    1: (37, 11, 21, 6),
    2: (34, 10, 24, 7),
    3: (30, 9, 28, 8),
    4: (27, 8, 31, 9),
    5: (24, 7, 34, 10),
    6: (20, 6, 38, 11),
}


class CodecError(ValueError):
    pass


@dataclass(frozen=True)
class DecodedEpc:
    scheme: str
    uri: str
    hex: str


def check_digit(body: str) -> int:
    """GS1 mod-10 check digit for a digit string without its check digit."""
    total = 0
    for i, ch in enumerate(reversed(body)):
        total += int(ch) * (3 if i % 2 == 0 else 1)
    return (10 - total % 10) % 10


class EpcCodec:
    def __init__(self, company_prefixes):
        # longest first so that a short prefix never shadows a longer one
        self._prefixes = sorted((str(p) for p in company_prefixes),
                                key=len, reverse=True)

    # ------------------------------------------------------------- helpers
    def _split(self, digits: str):
        for p in self._prefixes:
            if digits.startswith(p):
                return p, digits[len(p):]
        raise CodecError(f"no configured company prefix matches {digits}")

    @staticmethod
    def _partition_for(table, prefix: str) -> int:
        for part, row in table.items():
            if row[1] == len(prefix):
                return part
        raise CodecError(f"company prefix {prefix} has no partition")

    # -------------------------------------------------------------- encode
    def encode_tray(self, marked_grai: str, marked_serial: str) -> str:
        """
        marked_grai   14 digits as scanned from the DataMatrix (AI 8003):
                      leading 0 + company prefix + asset type + check digit
        marked_serial serial as scanned
        """
        if len(marked_grai) != 14 or not marked_grai.isdigit():
            raise CodecError(f"bad GRAI {marked_grai!r}")
        body = marked_grai[1:13]
        if check_digit(body) != int(marked_grai[13]):
            raise CodecError(f"GRAI check digit {marked_grai}")
        if not marked_serial.isdigit():
            raise CodecError(f"serial {marked_serial!r} is not numeric")

        prefix, asset_type = self._split(body)
        part = self._partition_for(GRAI_PARTITION, prefix)
        cp_bits, _, at_bits, _ = GRAI_PARTITION[part]

        serial = int(marked_serial)
        if serial >= 1 << 38:
            raise CodecError("serial does not fit 38 bits")

        value = HDR_GRAI96
        value = (value << 3) | FILTER_GRAI
        value = (value << 3) | part
        value = (value << cp_bits) | int(prefix)
        value = (value << at_bits) | int(asset_type or 0)
        value = (value << 38) | serial
        return f"{value:024X}"

    def encode_sscc(self, sscc18: str) -> str:
        if len(sscc18) != 18 or not sscc18.isdigit():
            raise CodecError(f"bad SSCC {sscc18!r}")
        if check_digit(sscc18[:17]) != int(sscc18[17]):
            raise CodecError(f"SSCC check digit {sscc18}")
        ext, rest = sscc18[0], sscc18[1:17]
        prefix, serial_ref = self._split(rest)
        part = self._partition_for(SSCC_PARTITION, prefix)
        cp_bits, _, sr_bits, _ = SSCC_PARTITION[part]

        value = HDR_SSCC96
        value = (value << 3) | FILTER_SSCC
        value = (value << 3) | part
        value = (value << cp_bits) | int(prefix)
        value = (value << sr_bits) | int(ext + serial_ref)
        value <<= 24
        return f"{value:024X}"

    # -------------------------------------------------------------- decode
    def decode(self, epc_hex: str) -> DecodedEpc:
        bits = len(epc_hex) * 4
        value = int(epc_hex, 16)
        header = value >> (bits - 8)
        if header == HDR_GRAI96 and bits == 96:
            return self._decode_grai96(value, epc_hex)
        if header == HDR_SSCC96 and bits == 96:
            return self._decode_sscc96(value, epc_hex)
        if header == HDR_GRAI170 and bits >= 176:
            return self._decode_grai170(value, bits, epc_hex)
        raise CodecError(f"header 0x{header:02X} not handled")

    @staticmethod
    def _field(value: int, total: int, offset: int, width: int) -> int:
        return (value >> (total - offset - width)) & ((1 << width) - 1)

    def _decode_grai96(self, value, epc_hex):
        part = self._field(value, 96, 11, 3)
        if part not in GRAI_PARTITION:
            raise CodecError("partition 7")
        cp_bits, cp_dig, at_bits, at_dig = GRAI_PARTITION[part]
        prefix = self._field(value, 96, 14, cp_bits)
        asset = self._field(value, 96, 14 + cp_bits, at_bits)
        serial = self._field(value, 96, 58, 38)
        asset_s = f"{asset:0{at_dig}d}" if at_dig else ""
        return DecodedEpc(
            "grai-96",
            f"urn:epc:id:grai:{prefix:0{cp_dig}d}.{asset_s}.{serial}",
            epc_hex)

    def _decode_sscc96(self, value, epc_hex):
        part = self._field(value, 96, 11, 3)
        if part not in SSCC_PARTITION:
            raise CodecError("partition 7")
        cp_bits, cp_dig, sr_bits, sr_dig = SSCC_PARTITION[part]
        prefix = self._field(value, 96, 14, cp_bits)
        ref = self._field(value, 96, 14 + cp_bits, sr_bits)
        return DecodedEpc(
            "sscc-96",
            f"urn:epc:id:sscc:{prefix:0{cp_dig}d}.{ref:0{sr_dig}d}",
            epc_hex)

    def _decode_grai170(self, value, bits, epc_hex):
        part = self._field(value, bits, 11, 3)
        if part not in GRAI_PARTITION:
            raise CodecError("partition 7")
        cp_bits, cp_dig, at_bits, at_dig = GRAI_PARTITION[part]
        prefix = self._field(value, bits, 14, cp_bits)
        asset = self._field(value, bits, 14 + cp_bits, at_bits)
        chars = []
        for i in range(16):
            c = self._field(value, bits, 58 + 7 * i, 7)
            if c == 0:
                break
            chars.append(chr(c))
        asset_s = f"{asset:0{at_dig}d}" if at_dig else ""
        return DecodedEpc(
            "grai-170",
            f"urn:epc:id:grai:{prefix:0{cp_dig}d}.{asset_s}.{''.join(chars)}",
            epc_hex)


def raw_uri(epc_hex: str) -> str:
    """URI for tag content we cannot decode."""
    return f"urn:epc:raw:{len(epc_hex) * 4}.x{epc_hex.upper()}"
