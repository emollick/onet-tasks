#!/usr/bin/env python3
"""fx20_decode.py - decode Rovecam FX-20 .RVT telemetry files.

    python fx20_decode.py FILE [FILE ...] -o OUTDIR

Python 3.11, standard library only. Follows the bench tool sheet, Rev. 4.
Wildcards are expanded here, because the Windows prompt does not do it.
Source files are opened read-only, and the tool will not write into the folder
a source file is in.

For each source file, OUTDIR gets:
    STEM_gps.csv  STEM_accel.csv  STEM_events.csv  STEM_status.csv
    STEM_unknown.csv  STEM_log.txt

--range 4|8 is needed only when a file's header is destroyed. The header holds
the G-sensor range, and without it the accelerometer counts cannot be turned
into g. The option is ignored when the header is good.

File layout (full detail is in the FX-20 format sheet):
    header   64 bytes, starts "RVT2", checksum in the last two
    record   A5 | type u8 | length u8 | counter u32 ms | payload | checksum u16
             length = 4 (counter) + payload
    checksum CRC-16/CCITT-FALSE, over type through end of payload
All integers are little-endian.
"""

import argparse
import csv
import glob
import hashlib
import os
import struct
import sys
from datetime import datetime, timedelta

TOOL = "fx20_decode.py"
VERSION = "1.0"

MAGIC = b"RVT2"
HEADER_LEN = 64
SYNC = 0xA5
EPOCH = datetime(2000, 1, 1)          # both clocks count seconds from here
KNOTS_TO_MPH = 1852.0 / 1609.344
FT_PER_M = 1 / 0.3048
DEFAULT_RATE = 50                     # Hz; used only when the header is lost
TESTED_FIRMWARE = "2.14"
TESTED_RANGES = (4, 8)
MAX_HEADERLESS = 64 * 1024 * 1024     # do not search bigger files for records

GPS, ACCEL, EVENT, STATUS, CLOSE = 0x01, 0x02, 0x03, 0x04, 0x7F
NAMES = {GPS: "GPS", ACCEL: "accelerometer block", EVENT: "event",
         STATUS: "status", CLOSE: "closing record"}
FIXED_LEN = {GPS: 24, EVENT: 8, STATUS: 10, CLOSE: 8}   # value of length byte
EVENTS = {1: "save_button", 2: "impact", 3: "power_loss"}


# ---------------------------------------------------------------- checksum

def _crc_table():
    table = []
    for n in range(256):
        c = n << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) if c & 0x8000 else (c << 1)
        table.append(c & 0xFFFF)
    return table


_TABLE = _crc_table()


def crc16(data):
    """CRC-16/CCITT-FALSE: poly 1021, init FFFF, not reflected, no final XOR."""
    c = 0xFFFF
    for b in data:
        c = ((c << 8) & 0xFFFF) ^ _TABLE[(c >> 8) ^ b]
    return c


# ----------------------------------------------------------------- reading

class Record:
    __slots__ = ("offset", "type", "length", "t", "payload")

    def __init__(self, offset, rtype, length, t, payload):
        self.offset, self.type, self.length = offset, rtype, length
        self.t, self.payload = t, payload        # t in ms; None if too short

    @property
    def end(self):
        return self.offset + self.length + 5

    @property
    def known(self):
        if self.type == ACCEL:
            return self.length > 4 and (self.length - 4) % 6 == 0
        return FIXED_LEN.get(self.type) == self.length


def read_record(data, pos):
    """The record at pos, or None unless it is complete and its checksum holds."""
    if pos + 5 > len(data) or data[pos] != SYNC:
        return None
    length = data[pos + 2]
    end = pos + 3 + length
    if end + 2 > len(data):
        return None
    if crc16(data[pos + 1:end]) != int.from_bytes(data[end:end + 2], "little"):
        return None
    body = data[pos + 3:end]
    if length < 4:
        return Record(pos, data[pos + 1], length, None, body)
    return Record(pos, data[pos + 1], length,
                  int.from_bytes(body[:4], "little"), body[4:])


def find_next(data, pos):
    """First good record at or after pos. Inside damage a checksum can pass by
    chance, so also ask for a known layout or another sync byte straight after."""
    while True:
        pos = data.find(SYNC, pos)
        if pos < 0:
            return None
        rec = read_record(data, pos)
        if rec and (rec.known or rec.end == len(data)
                    or data[rec.end:rec.end + 1] == bytes([SYNC])):
            return rec
        pos += 1


def read_records(data, pos, bad_from=None):
    """Return (good records, damaged stretches as (start, end))."""
    records, damage = [], []
    while pos < len(data):
        rec = read_record(data, pos) if bad_from is None else None
        if rec is None:
            start = pos if bad_from is None else bad_from
            bad_from = None
            rec = find_next(data, pos)
            damage.append((start, rec.offset if rec else len(data)))
            if rec is None:
                break
        records.append(rec)
        pos = rec.end
    if bad_from is not None:                    # header only, and it is bad
        damage.append((bad_from, len(data)))
    return records, damage


def read_header(data):
    """Header fields as a dict, or None if it is too short to hold them."""
    if data[:4] != MAGIC or len(data) < HEADER_LEN:
        return None
    hlen = int.from_bytes(data[4:6], "little")
    if not 38 <= hlen <= len(data):
        hlen = HEADER_LEN
    stored = int.from_bytes(data[hlen - 2:hlen], "little")
    return {
        "length": hlen,
        "crc_ok": crc16(data[:hlen - 2]) == stored,
        "crc": stored,
        "firmware": f"{data[7]}.{data[6]:02d}",
        "serial": data[8:24].split(b"\0")[0].decode("ascii", "replace"),
        "clock": int.from_bytes(data[24:28], "little"),
        "rate": int.from_bytes(data[28:30], "little"),
        "range": data[30],
        "byte31": data[31],
        "clip": int.from_bytes(data[32:34], "little"),
        "trigger": data[34],
        "rest": data[35:hlen - 2],
    }


# -------------------------------------------------------------- formatting

def sec(ms):
    return "" if ms is None else f"{ms / 1000:.3f}"


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%S.") + f"{dt.microsecond // 1000:03d}"


def fixed(value, places):
    text = f"{value:.{places}f}"
    return text[1:] if text.startswith("-") and not text.strip("-0.") else text


def at(offset):
    return f"{offset} (0x{offset:X})"


def degrees(raw):
    """Stored as NMEA degrees-and-minutes, dddmm.mmmmm x 100000."""
    whole, minutes = divmod(abs(raw), 10_000_000)
    value = whole + minutes / 6_000_000
    return -value if raw < 0 else value


def minutes_ok(raw):
    return abs(raw) % 10_000_000 < 6_000_000


# ---------------------------------------------------------------- decoding

class Clip:
    """One source file, decoded into table rows and log facts."""

    def __init__(self, name, data, range_option=None):
        self.name, self.data = name, data
        self.notices = []
        self.header = read_header(data)
        good = bool(self.header and self.header["crc_ok"])
        self.header_ok = good
        if good:
            self.records, self.damage = read_records(data, self.header["length"])
            self.rate = self.header["rate"]
            self.range = self.header["range"]
            self.range_source = "header"
        else:
            self.records, self.damage = read_records(data, 4, bad_from=0)
            self.rate, self.range = DEFAULT_RATE, range_option
            self.range_source = "--range option, NOT from the file"
            self.notices.append(
                "The file header is damaged. Header values are not used. Sample "
                f"rate taken as {DEFAULT_RATE} Hz, the only rate seen so far.")
        if good and not self.rate:
            self.rate = DEFAULT_RATE
            self.notices.append("Header sample rate is 0; "
                                f"{DEFAULT_RATE} Hz used instead.")
        if good and self.header["firmware"] != TESTED_FIRMWARE:
            self.notices.append(
                f"Firmware {self.header['firmware']}: the format was worked out "
                f"on {TESTED_FIRMWARE} only. Check this output before using it.")
        if self.range and self.range not in TESTED_RANGES:
            self.notices.append(
                f"G-sensor range {self.range} g has not been bench tested. "
                "Counts scaled as 32768 = range.")
        self.anchor = self._find_anchor()
        self._decode()
        self._check_order()

    # -- time

    def _find_anchor(self):
        """(counter ms, UTC) of the first valid fix, or None."""
        for rec in self.records:
            if rec.type == GPS and rec.known:
                utc, *_, fix, _sats = struct.unpack("<IiiHHhBB", rec.payload)
                if fix in (2, 3) and utc:
                    return rec.t, EPOCH + timedelta(seconds=utc)
        return None

    def utc(self, ms):
        if self.anchor is None or ms is None:
            return ""
        t0, when = self.anchor
        return iso(when + timedelta(milliseconds=ms - t0)) + "Z"

    # -- records to rows

    def _decode(self):
        self.gps, self.accel, self.events = [], [], []
        self.status, self.unknown = [], []
        self.close = None
        self.counts, self.odd, self.event_counts = {}, {}, {}
        self.clips = {"X": [], "Y": [], "Z": []}
        self.withheld = self.no_fix = self.total_samples = 0
        for rec in self.records:
            if not rec.known:
                key = (rec.type, rec.length)
                self.odd[key] = self.odd.get(key, 0) + 1
                self.unknown.append((rec.t, rec.offset, rec))
                continue
            self.counts[rec.type] = self.counts.get(rec.type, 0) + 1
            if rec.type == GPS:
                self._gps(rec)
            elif rec.type == ACCEL:
                self._accel(rec)
            elif rec.type == EVENT:
                code, value = struct.unpack("<HH", rec.payload)
                name = EVENTS.get(code, f"unknown_{code}")
                self.event_counts[(code, name)] = \
                    self.event_counts.get((code, name), 0) + 1
                if code not in EVENTS:
                    self.notices.append(
                        f"Event code {code} at offset {at(rec.offset)} is not one "
                        "we know. It is in the events file as stored.")
                self.events.append((rec.t, [name, value]))
            elif rec.type == STATUS:
                mv, temp, card = struct.unpack("<HhH", rec.payload)
                self.status.append((rec.t, [f"{mv / 1000:.3f}",
                                            fixed(temp / 10, 1), card]))
            else:
                self.close = (rec, int.from_bytes(rec.payload, "little"))
        for rows in (self.gps, self.accel, self.events, self.status):
            rows.sort(key=lambda row: row[0])
        self.unknown.sort(key=lambda u: (u[0] if u[0] is not None else -1, u[1]))

    def _gps(self, rec):
        _utc, lat, lon, knots, course, alt, fix, sats = \
            struct.unpack("<IiiHHhBB", rec.payload)
        row = [fix, sats, "", "", "", "", ""]
        if fix not in (0, 2, 3):
            self.notices.append(f"GPS fix code {fix} at offset {at(rec.offset)} "
                                "has not been seen before. Treated as no fix.")
        if fix == 2:
            self.notices.append(f"GPS fix code 2 at offset {at(rec.offset)} has "
                                "not been seen before. Taken as a valid 2D fix.")
        if fix in (2, 3):
            if (minutes_ok(lat) and minutes_ok(lon)
                    and abs(degrees(lat)) <= 90 and abs(degrees(lon)) <= 180):
                row[2:] = [fixed(degrees(lat), 7), fixed(degrees(lon), 7),
                           f"{knots / 100 * KNOTS_TO_MPH:.2f}",
                           f"{course / 100:.2f}", fixed(alt / 10 * FT_PER_M, 1)]
            else:
                self.notices.append(f"GPS position at offset {at(rec.offset)} is "
                                    "not a possible one. Row left blank.")
        else:
            self.no_fix += 1
        self.gps.append((rec.t, row))

    def _accel(self, rec):
        n = len(rec.payload) // 6
        self.total_samples += n
        if not self.range:
            self.withheld += n
            return
        scale = 32768 / self.range
        for i in range(n):
            # Sensor channels are up, forward, left. The sheet wants +X forward,
            # +Y right, +Z down, so the first and third change sign.
            up, fwd, left = struct.unpack_from("<hhh", rec.payload, 6 * i)
            t = rec.t + round(i * 1000 / self.rate)
            clipped = 0
            for axis, raw in (("X", fwd), ("Y", left), ("Z", up)):
                if raw in (-32768, 32767):
                    clipped = 1
                    self.clips[axis].append(t)
            self.accel.append((t, [fixed(fwd / scale, 4), fixed(-left / scale, 4),
                                   fixed(-up / scale, 4), clipped]))

    def _check_order(self):
        """Blocks are stamped with their first sample, so the counter in file
        order steps back by under a block. More than 1 s back is not normal."""
        last = None
        for rec in self.records:
            if rec.t is None:
                continue
            if last is not None and rec.t < last - 1000:
                self.notices.append(
                    f"Counter runs back from {sec(last)} to {sec(rec.t)} s at "
                    f"offset {at(rec.offset)}. The checksum is good, but the data "
                    "may belong to another clip.")
            last = rec.t

    # -- what is missing

    def last_sample(self, rec):
        return rec.t + round((len(rec.payload) // 6 - 1) * 1000 / self.rate)

    def neighbors(self, start, end, rtype=None):
        def wanted(r):
            return r.t is not None and (rtype is None
                                        or (r.type == rtype and r.known))
        before = [r for r in self.records if r.offset < start and wanted(r)]
        after = [r for r in self.records if r.offset >= end and wanted(r)]
        return (before[-1] if before else None), (after[0] if after else None)

    def undamaged_gaps(self):
        """Breaks in the regular series that no damaged stretch explains."""
        gaps = []
        for rtype, label in ((ACCEL, "accelerometer"), (GPS, "GPS")):
            recs = [r for r in self.records if r.type == rtype and r.known]
            for a, b in zip(recs, recs[1:]):
                if any(a.offset < s < b.offset for s, _ in self.damage):
                    continue
                if rtype == ACCEL:
                    t = self.last_sample(a)
                    step = b.t - t
                    normal = abs(step - 1000 / self.rate) <= 500 / self.rate
                else:
                    t, step = a.t, b.t - a.t
                    normal = 500 < step < 1500
                if not normal:
                    gaps.append(f"{label}: {sec(t)} s to {sec(b.t)} s, "
                                f"before offset {at(b.offset)}")
        return gaps


# --------------------------------------------------------------------- log

def describe(rec):
    if rec is None:
        return "none"
    name = NAMES.get(rec.type, f"type 0x{rec.type:02X}") if rec.known \
        else f"unidentified, type 0x{rec.type:02X}"
    return f"{sec(rec.t)} s ({name}, offset {at(rec.offset)})"


def log_damage(clip, out):
    out("DAMAGE")
    if not clip.damage:
        out("  None. Every byte is accounted for and every checksum is good.")
    for n, (start, end) in enumerate(clip.damage, 1):
        data = clip.data[start:end]
        last, nxt = clip.neighbors(start, end)
        out(f"  Stretch {n}")
        out(f"    Start offset        {at(start)}")
        out(f"    Length              {len(data)} bytes, to "
            + ("end of file" if end == len(clip.data)
               else f"offset {at(end - 1)}"))
        out(f"    Last good time      {describe(last)}")
        out(f"    Next good time      {describe(nxt)}")
        a, b = clip.neighbors(start, end, ACCEL)
        if a and b:
            t0, t1 = clip.last_sample(a), b.t
            missing = round((t1 - t0) * clip.rate / 1000) - 1
            out(f"    Accelerometer       last sample {sec(t0)} s, next {sec(t1)} s, "
                f"{missing} sample{'' if missing == 1 else 's'} missing")
        elif a:
            out(f"    Accelerometer       last sample {sec(clip.last_sample(a))} s, "
                "none after")
        elif b:
            out(f"    Accelerometer       none before, first sample {sec(b.t)} s")
        a, b = clip.neighbors(start, end, GPS)
        if a and b:
            missing = max(round((b.t - a.t) / 1000) - 1, 0)
            out(f"    GPS                 last row {sec(a.t)} s, next {sec(b.t)} s, "
                f"{missing} row{'' if missing == 1 else 's'} missing")
        elif a:
            out(f"    GPS                 last row {sec(a.t)} s, none after")
        elif b:
            out(f"    GPS                 none before, first row {sec(b.t)} s")
        zero = data.count(0)
        longest, at_run, run = 0, 0, 0
        for i, byte in enumerate(data):
            run = run + 1 if byte == 0 else 0
            if run > longest:
                longest, at_run = run, i - run + 1
        out(f"    Content             {zero} of {len(data)} bytes are zero"
            + (f"; longest run of zeros {longest} bytes from offset "
               f"{at(start + at_run)}" if longest >= 16 else ""))
        if start == 0:
            out("    Note                Includes the file header.")
        if len(data) >= 7 and data[0] == SYNC and data[1] in NAMES:
            need = data[2] + 5
            out(f"    Starts as           {NAMES[data[1]]} stamped "
                f"{sec(int.from_bytes(data[3:7], 'little'))} s, "
                + (f"cut off at {len(data)} of {need} bytes"
                   if need > len(data) else "checksum fails")
                + " (not output)")
    gaps = clip.undamaged_gaps()
    out("  Breaks in the counter with no damaged bytes: "
        + ("" if gaps else "none"))
    for gap in gaps:
        out(f"    {gap}")
    out()


def log_header(clip, out):
    out("HEADER")
    h = clip.header
    if h is None:
        out("  Not readable.")
        out()
        return
    out(f"  Checksum              {'good' if h['crc_ok'] else 'FAILS'} "
        f"(stored 0x{h['crc']:04X})")
    if not h["crc_ok"]:
        out("  The values below are as read. DO NOT RELY ON THEM.")
    out(f"  Header length         {h['length']} bytes")
    out(f"  Firmware              {h['firmware']}")
    out(f"  Serial                {h['serial']}")
    out(f"  Display clock         {EPOCH + timedelta(seconds=h['clock'])} at clip "
        "start (as shown on the camera, not UTC)")
    out(f"  Sample rate           {h['rate']} Hz")
    out(f"  G-sensor range        +/-{h['range']} g")
    out(f"  Impact trigger        {h['trigger'] / 10:.1f} g")
    out(f"  Clip counter          {h['clip']}")
    out(f"  Byte 31 (unknown)     0x{h['byte31']:02X}")
    out("  Remaining bytes       " + ("all zero" if not any(h["rest"])
                                      else h["rest"].hex() + " (not seen before)"))
    out()


def log_text(clip):
    lines = []

    def out(text=""):
        lines.append(text)

    out("FX-20 DECODE LOG")
    out(f"Tool          {TOOL} version {VERSION}")
    out()
    out("SOURCE")
    out(f"  Name        {clip.name}")
    out(f"  Size        {len(clip.data)} bytes")
    out(f"  SHA-256     {hashlib.sha256(clip.data).hexdigest()}")
    out()

    lost = len(clip.damage)
    out("SUMMARY")
    out("  Closed normally       "
        + ("YES" if clip.close else "NO, there is no closing record"))
    out(f"  Damaged stretches     {lost}"
        + (f", {sum(e - s for s, e in clip.damage)} bytes in all" if lost else ""))
    times = [clip.last_sample(r) if r.type == ACCEL and r.known else r.t
             for r in clip.records if r.t is not None]
    if times:
        out(f"  Last data at          {sec(max(times))} s")
    out()

    log_header(clip, out)

    out("RECORDS (checksum good)")
    for rtype, name in NAMES.items():
        extra = ""
        if rtype == ACCEL:
            extra = f"  ({clip.total_samples} samples)"
        elif rtype == GPS and clip.no_fix:
            extra = f"  ({clip.no_fix} with no fix, left blank)"
        out(f"  0x{rtype:02X} {name:<20} {clip.counts.get(rtype, 0):>6}{extra}")
    for (rtype, length), count in sorted(clip.odd.items()):
        out(f"  0x{rtype:02X} {'unidentified':<20} {count:>6}  "
            f"(length byte {length}; in the unknown file)")
    out(f"  Total                     {len(clip.records):>6}")
    if clip.close:
        rec, stated = clip.close
        found = sum(1 for r in clip.records if r.offset < rec.offset)
        out(f"  Closing record, {sec(rec.t)} s, says {stated} records before it; "
            f"{found} read" + ("." if stated == found
                               else f". DIFFERENCE {stated - found}."))
    for (code, name), count in sorted(clip.event_counts.items()):
        out(f"  Event code {code} = {name}: {count}")
    out()

    log_damage(clip, out)

    out("TIME")
    if clip.anchor:
        t0, when = clip.anchor
        out(f"  UTC anchor            first valid GPS fix, {sec(t0)} s = {iso(when)}Z")
        out(f"  UTC at 0.000 s        {clip.utc(0)}")
        if clip.header_ok:
            start = when - timedelta(milliseconds=t0)
            diff = (EPOCH + timedelta(seconds=clip.header["clock"])
                    - start).total_seconds()
            hours = round(diff / 3600)
            rest = diff - hours * 3600
            out(f"  Display minus UTC     {diff:+.1f} s = {hours:+d} h and {rest:+.1f} s")
            out("                        (display clock is stored in whole seconds)")
    else:
        out("  No GPS fix in this clip. The utc columns are blank, and the display "
            "clock")
        out("  cannot be compared with UTC.")
    out()

    out("ACCELEROMETER")
    if clip.range:
        out(f"  Scale                 {32768 / clip.range:g} counts per g "
            f"(range from {clip.range_source})")
        out("  Axes                  +X forward, +Y right, +Z down; level at rest "
            "reads Z = -1")
        out("  Bias                  not removed")
        hits = sorted({t for ts in clip.clips.values() for t in ts})
        out(f"  Samples at the limit  {len(hits)}")
        for axis, ts in clip.clips.items():
            if ts:
                out(f"    {axis}: {len(ts)} samples, {sec(min(ts))} to "
                    f"{sec(max(ts))} s")
    elif clip.withheld:
        out(f"  NOT OUTPUT: {clip.withheld} samples. The G-sensor range is not "
            "known, so they")
        out("  cannot be put in g. If the camera's menu setting is known, run again "
            "with")
        out("  --range 4 (menu HIGH) or --range 8 (menu LOW).")
    else:
        out("  No samples.")
    out()

    out("NOTICES")
    for notice in clip.notices or ["None."]:
        out(f"  {notice}")
    return "\r\n".join(lines) + "\r\n"


# ----------------------------------------------------------------- writing

def write_csv(path, columns, rows):
    with open(path, "w", newline="", encoding="ascii") as f:
        writer = csv.writer(f, lineterminator="\r\n")
        writer.writerow(columns)
        writer.writerows(rows)


def write_outputs(clip, outdir, stem):
    base = os.path.join(outdir, stem)

    def timed(rows):
        return ([sec(t), clip.utc(t), *values] for t, values in rows)

    write_csv(base + "_gps.csv",
              ["t_s", "utc", "fix", "sats", "lat_deg", "lon_deg", "speed_mph",
               "heading_deg", "alt_ft"], timed(clip.gps))
    write_csv(base + "_accel.csv",
              ["t_s", "utc", "ax_g", "ay_g", "az_g", "clipped"], timed(clip.accel))
    write_csv(base + "_events.csv",
              ["t_s", "utc", "event", "value"], timed(clip.events))
    write_csv(base + "_status.csv",
              ["t_s", "utc", "supply_v", "temp_c", "card_free_pct"],
              timed(clip.status))
    write_csv(base + "_unknown.csv", ["t_s", "offset", "type", "payload_hex"],
              ([sec(t), off, f"0x{r.type:02X}", r.payload.hex()]
               for t, off, r in clip.unknown))
    with open(base + "_log.txt", "w", newline="", encoding="utf-8") as f:
        f.write(log_text(clip))


# ------------------------------------------------------------ command line

def load(path):
    """(bytes, None), or (None, reason) if this is not an FX-20 file."""
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        head = f.read(4)
        if head == MAGIC:
            return head + f.read(), None
        if size == 0:
            return None, "the file is empty"
        if head[:3] == b"RVT":
            return None, (f"it starts {head!r}; this tool knows RVT2 only")
        if size > MAX_HEADERLESS:
            return None, "not an FX-20 .RVT file"
        data = head + f.read()
    # The first sector may be destroyed. Accept the file if it is full of
    # good FX-20 records.
    good, pos = 0, 0
    while good < 10:
        pos = data.find(SYNC, pos)
        if pos < 0:
            return None, "not an FX-20 .RVT file"
        ok = False
        if pos + 3 <= len(data) and Record(pos, data[pos + 1], data[pos + 2],
                                           None, b"").known:
            rec = read_record(data, pos)
            if rec:
                good, pos, ok = good + 1, rec.end, True
        if not ok:
            pos += 1
    return data, None


def expand(patterns):
    """Expand wildcards; keep order; drop repeats. Returns (paths, misses)."""
    paths, misses, seen = [], [], set()
    for pattern in patterns:
        if os.path.exists(pattern):
            found = [pattern]
        else:
            found = sorted(glob.glob(pattern))
        if not found:
            misses.append(pattern)
        for path in found:
            key = os.path.normcase(os.path.realpath(path))
            if key not in seen:
                seen.add(key)
                paths.append(path)
    return paths, misses


def same_folder(a, b):
    return (os.path.normcase(os.path.realpath(a))
            == os.path.normcase(os.path.realpath(b)))


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog=TOOL, description="Decode Rovecam FX-20 .RVT telemetry files.")
    parser.add_argument("files", nargs="+", metavar="FILE",
                        help="source file, or a wildcard such as *.RVT")
    parser.add_argument("-o", dest="outdir", required=True, metavar="OUTDIR",
                        help="folder for the output; made if it is not there")
    parser.add_argument("--range", dest="range_g", type=int, choices=TESTED_RANGES,
                        help="G-sensor range in g (menu HIGH = 4, LOW = 8); used "
                             "only for a file whose header is destroyed")
    parser.add_argument("--version", action="version",
                        version=f"{TOOL} {VERSION}")
    args = parser.parse_args(argv)
    # A file name the console cannot show must not stop the batch.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")

    print(f"{TOOL} {VERSION}")
    paths, misses = expand(args.files)
    skipped = len(misses)
    for miss in misses:
        print(f"SKIPPED {miss}: no such file")
    done, used = 0, {}
    for path in paths:
        name = os.path.basename(path)
        stem = os.path.splitext(name)[0]
        try:
            if os.path.isdir(path):
                raise ValueError("it is a folder")
            if same_folder(os.path.dirname(path) or ".", args.outdir):
                raise ValueError("OUTDIR is the folder the source file is in; "
                                 "choose another")
            if stem.lower() in used:
                raise ValueError(f"same name as {used[stem.lower()]}, already "
                                 "decoded in this run; use a separate OUTDIR")
            data, reason = load(path)
            if reason:
                raise ValueError(reason)
            clip = Clip(name, data, args.range_g)
            os.makedirs(args.outdir, exist_ok=True)
            write_outputs(clip, args.outdir, stem)
        except (ValueError, OSError) as err:
            print(f"SKIPPED {path}: {err}")
            skipped += 1
            continue
        except Exception as err:                # one bad file must not stop the rest
            print(f"SKIPPED {path}: could not be decoded "
                  f"({type(err).__name__}: {err})")
            skipped += 1
            continue
        used[stem.lower()] = path
        done += 1
        print(f"OK      {path}: {len(clip.records)} records, "
              f"{len(clip.damage)} damaged stretches, "
              + ("closed normally" if clip.close else "NOT closed normally"))
        if clip.notices or clip.withheld:
            print(f"        see the notices in {stem}_log.txt")
    print(f"{done} decoded, {skipped} skipped")
    return 1 if skipped else 0


if __name__ == "__main__":
    sys.exit(main())
