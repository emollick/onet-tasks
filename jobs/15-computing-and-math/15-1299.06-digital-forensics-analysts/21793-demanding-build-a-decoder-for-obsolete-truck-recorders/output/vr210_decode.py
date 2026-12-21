#!/usr/bin/env python3
"""
vr210_decode.py - decode a Marrowby VR-210 memory image to LTS-07 CSV files.

    python vr210_decode.py <image file> <output folder>

Reads firmware 3.x (64 KB) and 4.x (128 KB) images and works out which from
the image. Writes <asset>_periodic.csv, <asset>_events.csv, <asset>_fixes.csv
and <asset>_exceptions.csv. Python 3.10 or later, standard library only.

The memory format, the evidence for each field and the wording of every remark
are in VR-210_format.docx. Section numbers below refer to that document.

Rules this script follows:
  - A record whose CRC does not check is never decoded. It goes to exceptions.
  - A value the vehicle did not supply is left blank. It is never written as 0.
  - Time comes only from fixes the recorder marks as valid, in the same
    power-up session. With no such fix, utc and local are blank.
"""
import bisect
import csv
import os
import struct
import sys
from datetime import datetime, timedelta, timezone

SECTOR = 4096
MI_PER_KM = 1 / 1.609344

# ---- time constants (section 5) -------------------------------------------
GPS_EPOCH = datetime(1980, 1, 6)
# The recorder stores the GPS week modulo 1024. Two rollovers have passed, so
# 2048 is added. Correct for dates from 7 April 2019 to 20 November 2038.
GPS_WEEK_ADD = 2048
# GPS time runs ahead of UTC by the leap seconds added since 1980. 18 s since
# 1 January 2017. CHANGE THIS if a new leap second is ever announced.
GPS_MINUS_UTC_S = 18

# ---- trigger codes (section 7.1) ------------------------------------------
TRIGGERS = {1: "Hard Brake", 2: "Driver Button", 4: "Over-speed"}

# ---- remarks (section 9) --------------------------------------------------
R_NODATA = "no vehicle data, network silent or not yet heard"
R_NA = "{} not available"
R_ERR = "{} in error state"
R_BSW = "brake switch in error state, position unknown"
R_BACK = "time carried back from first valid fix of session"
R_NOTIME = "no valid fix in this session, date and time unknown"
R_NOBOOT = "power-up record not decoded, boot number unknown"
R_GAP = "record before this one not decoded, see exceptions"
R_LOST = "sample not decoded, see exceptions"
R_LOSTJ = ("sample not decoded, see exceptions, "
           "periodic file has a record at this tick")
R_ABSENT = "sample not in image"
R_REBUILT = ("speed rebuilt from journal record in same capture, "
             "earlier block not decoded")
R_NOSPEED = "speed not recoverable, earlier block not decoded"
R_STALE = "no fix held, position repeats last valid fix"

KNOWN = {0x01: "power-up", 0x02: "time and position", 0x10: "journal",
         0x20: "event start", 0x21: "event samples", 0x22: "event samples"}


# ===========================================================================
# CRC
# ===========================================================================
def crc_v3(data):
    """Poly 1021, start FFFF, not reflected, no final XOR (CCITT-FALSE)."""
    c = 0xFFFF
    for b in data:
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return c


def crc_v4(data):
    """Poly 1021 reflected (8408), start FFFF, final XOR FFFF (X-25)."""
    c = 0xFFFF
    for b in data:
        c ^= b
        for _ in range(8):
            c = (c >> 1) ^ 0x8408 if c & 1 else c >> 1
    return c ^ 0xFFFF


# ===========================================================================
# Image, sectors, records (sections 3 and 4)
# ===========================================================================
class Image:
    """The configuration block and the record stream of one image."""

    def __init__(self, data):
        self.data = data
        self.exceptions = []      # (order, offset, seq, type, reason, raw)
        if len(data) < 2 * SECTOR or data[:15] != b"MARROWBY VR-210":
            raise ValueError("not a VR-210 memory image")
        if len(data) % SECTOR:
            raise ValueError("image length %d is not a whole number of 4 KB "
                             "sectors, the copy is incomplete" % len(data))

        def text(a, b):
            return data[a:b].split(b"\0")[0].decode("ascii", "replace").strip()
        self.firmware = text(0x10, 0x18)
        self.serial = text(0x18, 0x28)
        self.asset = text(0x28, 0x34)
        self.v = {"3": 3, "4": 4}.get(self.firmware[:1])
        if self.v is None:
            raise ValueError("firmware %r is not 3.x or 4.x" % self.firmware)
        size = {3: 65536, 4: 131072}[self.v]
        if len(data) != size:
            raise ValueError("firmware %s image should be %d bytes, this is %d"
                             % (self.firmware, size, len(data)))
        self.hz = 1000 if self.v == 3 else 1024      # ticks per second
        self.crc = crc_v3 if self.v == 3 else crc_v4
        # Payload length of each fixed-length record type.
        self.size = {0x01: 5, 0x02: 16, 0x10: 12 if self.v == 3 else 13,
                     0x20: 11}
        if self.crc(data[:0x48]) != struct.unpack_from("<H", data, 0x48)[0]:
            self.note(-1, 0, "", "config", "configuration block CRC mismatch, "
                      "asset number and firmware not verified", data[:0x4A])
        self.records = []
        self._read()

    def note(self, order, offset, seq, typ, reason, raw=b""):
        self.exceptions.append((order, offset, seq, typ, reason, bytes(raw)))

    # -- sectors -----------------------------------------------------------
    def _sectors(self):
        magic = b"VRJ3" if self.v == 3 else b"VRJ4"
        good = []
        for off in range(SECTOR, len(self.data), SECTOR):
            s = self.data[off:off + SECTOR]
            if s.count(0xFF) == SECTOR:
                continue                                        # erased
            ok = s[:4] == magic
            if ok and self.v == 4:
                ok = crc_v4(s[:14]) == struct.unpack_from("<H", s, 14)[0]
            if not ok:
                self.note(-1, off, "", "sector",
                          "sector header not valid, sector not read", s[:16])
                continue
            gen = struct.unpack_from("<I", s, 4)[0]
            first = struct.unpack_from("<H", s, 8)[0] if self.v == 4 else 8
            good.append((gen, off, first))
        return sorted(good)

    def _read(self):
        secs = self._sectors()
        if self.v == 3:                   # records never cross a sector
            runs = [[s] for s in secs]
            head = 8
        else:                             # records run on into the next sector
            runs, head = [], 16
            for s in secs:
                if runs and s[0] == runs[-1][-1][0] + 1:
                    runs[-1].append(s)
                else:
                    runs.append([s])
        last_gen = None
        for run in runs:
            if last_gen is not None and run[0][0] != last_gen + 1:
                self.note(len(self.records), run[0][1], "", "sector",
                          "%d sector(s) missing before this one"
                          % (run[0][0] - last_gen - 1))
            last_gen = run[-1][0]
            body = SECTOR - head
            stream = b"".join(self.data[o + head:o + SECTOR] for _, o, _ in run)
            offs = [o + head for _, o, _ in run]

            def where(i, offs=offs, body=body):
                return offs[i // body] + i % body
            start = run[0][2] - head
            if not 0 <= start < body:
                start = 0
            self._records(stream, where, start)

    # -- records -----------------------------------------------------------
    def _valid(self, st, p):
        """Total length of the record at p, or 0 if there is no valid one."""
        if st[p:p + 1] != b"\xA5" or p + 11 > len(st):
            return 0
        n = st[p + 8]
        end = p + 11 + n
        if end > len(st):
            return 0
        body = st[p:p + 9 + n] if self.v == 4 else st[p + 1:p + 9 + n]
        if self.crc(body) != struct.unpack_from("<H", st, p + 9 + n)[0]:
            return 0
        return 11 + n

    def _records(self, st, where, start):
        if start:
            self.note(len(self.records), where(0), "", "",
                      "end of a record whose start was overwritten when the "
                      "memory wrapped", st[:start])
        end = len(st.rstrip(b"\xFF"))
        p = start
        while p < len(st):
            size = self._valid(st, p)
            if size:
                t, seq, tick, n = struct.unpack_from("<BHIB", st, p + 1)
                self.records.append({
                    "off": where(p), "type": t, "seq": seq, "tick": tick,
                    "pay": st[p + 9:p + 9 + n]})
                p += size
                continue
            if p >= end:
                break                                   # only erased bytes left
            # Not valid here. Look for the next place that is.
            q = p + 1
            while q < len(st) and not self._valid(st, q):
                q += 1
            stop = q if q < len(st) else max(end, p + 1)
            raw = st[p:stop]
            if raw.strip(b"\xFF"):
                self._damaged(where(p), raw, at_end=q >= len(st))
            p = q

    def _damaged(self, off, raw, at_end):
        seq = typ = ""
        if raw[0] == 0xA5 and len(raw) >= 9:
            typ = "0x%02X" % raw[1]
            seq = struct.unpack_from("<H", raw, 2)[0]
            whole = len(raw) == raw[8] + 11 or (
                len(raw) == 11 + self.size.get(raw[1], -1))
            name = KNOWN.get(raw[1], "unknown type")
            if whole:
                why = "CRC mismatch, %s record not decoded" % name
            elif at_end:
                why = "incomplete %s record, rest of it not in image" % name
            else:
                why = "CRC mismatch, %s record and the bytes after it not " \
                      "decoded" % name
        else:
            why = "no valid record in these bytes"
        self.note(len(self.records), off, seq, typ, why, raw)


# ===========================================================================
# Sessions and time (section 5)
# ===========================================================================
class Session:
    def __init__(self):
        self.records, self.boot, self.boot_basis, self.fixes = [], "", "", []

    def finish(self, hz):
        self.hz = hz
        for r in self.records:
            if r["type"] == 0x02 and len(r["pay"]) == 16:
                wk, ms, held = struct.unpack_from("<HIB", r["pay"])
                if held == 1:
                    self.fixes.append((r["tick"], gps_ms(wk, ms)))
        self.fixes.sort()

    def utc(self, tick):
        """(UTC, basis) for a tick, from the latest valid fix at or before it,
        or the first valid fix of the session if there is none before it."""
        if not self.fixes:
            return None, "none"
        i = bisect.bisect_right(self.fixes, (tick, 1 << 62)) - 1
        basis = "fix" if i >= 0 else "carried back"
        t0, ms = self.fixes[max(i, 0)]
        return ms_utc(ms + round((tick - t0) * 1000 / self.hz)), basis


def gps_ms(week, ms):
    return (week % 1024 + GPS_WEEK_ADD) * 604800000 + ms


def ms_utc(ms):
    return GPS_EPOCH + timedelta(milliseconds=ms - GPS_MINUS_UTC_S * 1000)


def sessions(img):
    out = [Session()]
    last = None
    for r in img.records:
        new = r["type"] == 0x01
        if r["type"] in (0x02, 0x10):
            new = new or (last is not None and r["tick"] < last)
            last = r["tick"]
        if new and out[-1].records:
            out.append(Session())
        if r["type"] == 0x01 and len(r["pay"]) >= 2:
            last = None
            out[-1].boot = struct.unpack_from("<H", r["pay"])[0]
            out[-1].boot_basis = "record"
        out[-1].records.append(r)
    # The power-up record of the oldest session has usually been overwritten.
    # The counter goes up by one per session, so count back from the next.
    for a, b in zip(reversed(out[:-1]), reversed(out[1:])):
        if a.boot == "" and b.boot_basis == "record":
            gap = (b.records[0]["seq"] - a.records[-1]["seq"]) & 0xFFFF
            if gap == 1:
                a.boot, a.boot_basis = b.boot - 1, "counted back"
    for s in out:
        s.finish(img.hz)
    return out


def iso_utc(u):
    return u.strftime("%Y-%m-%dT%H:%M:%S.") + "%03dZ" % (u.microsecond // 1000)


def iso_local(u):
    """Orlando civil time. US rules since 2007: daylight time from 02:00 on
    the second Sunday of March to 02:00 on the first Sunday of November."""
    def sunday(month, n):
        d = datetime(u.year, month, 1)
        return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))
    dst = (sunday(3, 2) + timedelta(hours=7) <= u
           < sunday(11, 1) + timedelta(hours=6))
    h = -4 if dst else -5
    z = u.replace(tzinfo=timezone.utc).astimezone(timezone(timedelta(hours=h)))
    return z.isoformat(timespec="milliseconds")


def stamp(s, tick):
    """utc text, local text, basis, remarks for a tick."""
    u, basis = s.utc(tick)
    rem = [R_NOBOOT] if s.boot == "" else []
    if u is None:
        return "", "", basis, rem + [R_NOTIME]
    if basis == "carried back":
        rem.append(R_BACK)
    return iso_utc(u), iso_local(u), basis, rem


# ===========================================================================
# Signals (section 6). Each returns (text, remark or None).
# ===========================================================================
def number(raw, size, name, scale, places, offset=0.0):
    """A J1939 number as broadcast. Top byte FF = not available, FE = error,
    FB to FD = reserved. Anything else is a value."""
    top = raw >> (8 * (size - 1))
    if top == 0xFF:
        return "", R_NA.format(name)
    if top > 0xFA:
        return "", R_ERR.format(name)
    return "%.*f" % (places, raw * scale + offset), None


def switch(byte, shift, name):
    state = byte >> shift & 3
    if state == 2:
        return "Error", R_BSW if name == "brake switch" else R_ERR.format(name)
    if state == 3:
        return "", R_NA.format(name)
    return ("Off", "On")[state], None


def v3_signals(speed, flags):
    out = {"speed_mph": ("", R_NA.format("speed")) if speed == 0xFFFF
           else ("%.1f" % (speed / 10), None)}
    for bit, col, name in ((0, "brake_switch", "brake switch"),
                           (1, "abs", "ABS state"),
                           (2, "park_brake", "parking brake switch")):
        out[col] = (("", R_NA.format(name)) if flags == 0xFF
                    else ("On" if flags >> bit & 1 else "Off", None))
    out["brake_pct"] = ("", None)                   # not recorded by 3.x
    return out


def v4_signals(speed, status, pedal):
    return {"speed_mph": number(speed, 2, "speed", MI_PER_KM / 256, 1),
            "brake_pct": number(pedal, 1, "brake pedal", 0.4, 1),
            "brake_switch": switch(status, 0, "brake switch"),
            "abs": switch(status, 2, "ABS state"),
            "park_brake": switch(status, 4, "parking brake switch")}


def v3_byte(raw, name):
    return ("", R_NA.format(name)) if raw == 0xFF else ("%d" % raw, None)


def journal_signals(v, pay):
    if v == 3:
        sp, rpm, th, fl, ct, odo, last = struct.unpack("<HHBBBIB", pay)
        out = v3_signals(sp, fl)
        out["rpm"] = (("", R_NA.format("rpm")) if rpm == 0xFFFF
                      else ("%.0f" % (rpm / 4), None))
        out["accel_pct"] = v3_byte(th, "accelerator")
        if out["accel_pct"][0]:
            out["accel_pct"] = ("%.1f" % th, None)
        out["coolant_f"] = v3_byte(ct, "coolant")
        out["odometer_mi"] = (("", R_NA.format("odometer"))
                              if odo == 0xFFFFFFFF
                              else ("%.1f" % (odo / 10), None))
    else:
        sp, rpm, th, bp, st, ct, odo, last = struct.unpack("<HHBBBBIB", pay)
        out = v4_signals(sp, st, bp)
        out["rpm"] = number(rpm, 2, "rpm", 0.125, 0)
        out["accel_pct"] = number(th, 1, "accelerator", 0.4, 1)
        out["coolant_f"] = number(ct, 1, "coolant", 1.8, 0, -40.0)
        out["odometer_mi"] = number(odo, 4, "odometer", 5 / 1609.344, 1)
    return out, last


def remarks_of(sig, cols):
    """Remarks for a set of signals. One remark if none of them is available."""
    rem = [sig[c][1] for c in cols if sig[c][1]]
    if rem and all(not sig[c][0] for c in cols):
        return [R_NODATA]
    return rem


# ===========================================================================
# Periodic and fixes
# ===========================================================================
PERIODIC = ("boot seq tick offset utc local speed_mph rpm accel_pct brake_pct "
            "brake_switch abs park_brake coolant_f odometer_mi remarks "
            "boot_basis time_basis last_byte_raw").split()
FIXES = ("boot seq tick offset utc local lat lon sats remarks "
         "fix_held stored_utc boot_basis time_basis").split()
EVENTS = ("boot event_id trigger_code trigger_name sample t_rel_s utc local "
          "speed_mph brake_pct brake_switch abs remarks "
          "tick offset boot_basis time_basis").split()
EXCEPTIONS = "offset seq type reason length_bytes raw_hex".split()


def hexoff(o):
    return "0x%06X" % o


def periodic_rows(img, sess):
    cols = ("speed_mph rpm accel_pct brake_pct brake_switch abs park_brake "
            "coolant_f odometer_mi").split()
    for s in sess:
        for r in s.records:
            if r["type"] != 0x10 or len(r["pay"]) != img.size[0x10]:
                continue
            sig, last = journal_signals(img.v, r["pay"])
            utc, loc, basis, rem = stamp(s, r["tick"])
            if r.get("after_gap"):
                rem.insert(0, R_GAP)
            rem += remarks_of(sig, cols)
            yield dict({c: sig[c][0] for c in cols},
                       boot=s.boot, seq=r["seq"], tick=r["tick"],
                       offset=hexoff(r["off"]), utc=utc, local=loc,
                       remarks="; ".join(rem), boot_basis=s.boot_basis,
                       time_basis=basis, last_byte_raw=last)


def fix_rows(img, sess):
    for s in sess:
        for r in s.records:
            if r["type"] != 0x02 or len(r["pay"]) != 16:
                continue
            wk, ms, held, sats, lat, lon = struct.unpack("<HIBBii", r["pay"])
            utc, loc, basis, rem = stamp(s, r["tick"])
            if held != 1:
                rem.append(R_STALE)
            if r.get("after_gap"):
                rem.insert(0, R_GAP)
            yield dict(boot=s.boot, seq=r["seq"], tick=r["tick"],
                       offset=hexoff(r["off"]), utc=utc, local=loc,
                       lat="%.7f" % (lat / 1e7), lon="%.7f" % (lon / 1e7),
                       sats=sats, remarks="; ".join(rem), fix_held=held,
                       stored_utc=iso_utc(ms_utc(gps_ms(wk, ms))),
                       boot_basis=s.boot_basis, time_basis=basis)


# ===========================================================================
# Events (section 7)
# ===========================================================================
def varint(b, i):
    """Unsigned LEB128: 7 bits per byte, low bits first, top bit = more."""
    v = shift = 0
    while True:
        x = b[i]
        i += 1
        v |= (x & 0x7F) << shift
        shift += 7
        if not x & 0x80:
            return v, i
        if shift > 21:
            raise ValueError("number too long")


def read_block(v, typ, pay):
    """List of (speed or None, change or None, status, pedal) for one block.
    Raises if the bytes do not come out exactly even."""
    count, i, out = pay[3], 4, []
    if v == 3:
        if typ != 0x21 or len(pay) != 4 + 3 * count:
            raise ValueError("length does not fit")
        for k in range(count):
            sp, fl = struct.unpack_from("<HB", pay, 4 + 3 * k)
            out.append((sp, None, fl, None))
        return out
    for k in range(count):
        if typ == 0x21 and k == 0:
            speed, change = struct.unpack_from("<H", pay, i)[0], None
            i += 2
        else:
            u, i = varint(pay, i)
            speed, change = None, (u >> 1) ^ -(u & 1)        # zigzag
        out.append((speed, change, pay[i], pay[i + 1]))
        i += 2
    if i != len(pay):
        raise ValueError("length does not fit")
    return out


def event_rows(img, sess):
    per = 20 if img.v == 3 else 16                           # samples per block
    for s in sess:
        starts, blocks = [], {}
        journal = {r["tick"]: r["pay"] for r in s.records
                   if r["type"] == 0x10 and len(r["pay"]) == img.size[0x10]}
        for r in s.records:
            if r["type"] == 0x20 and len(r["pay"]) == 11:
                starts.append(r)
                blocks[struct.unpack_from("<H", r["pay"])[0]] = {}
            elif r["type"] in (0x21, 0x22):
                try:
                    ev, idx = struct.unpack_from("<HB", r["pay"])
                    smp = read_block(img.v, r["type"], r["pay"])
                except (IndexError, ValueError, struct.error):
                    img.note(r["n"], r["off"], r["seq"], "0x%02X" % r["type"],
                             "event sample layout not recognised, not decoded",
                             r["pay"])
                    continue
                if ev not in blocks:
                    img.note(r["n"], r["off"], r["seq"], "0x%02X" % r["type"],
                             "event %d samples with no event start record, "
                             "not decoded" % ev, r["pay"])
                    continue
                blocks[ev][idx] = (r, smp)
        for st in starts:
            yield from one_event(img, s, st, blocks, per, journal)


def one_event(img, s, st, blocks, per, journal):
    ev, code, trig, pre, total = struct.unpack("<HBIHH", st["pay"])
    got = blocks[ev]
    # Sample spacing in ticks, from the block ticks and the trigger tick.
    steps = {(trig - r["tick"]) / (pre - idx * per)
             for idx, (r, _) in got.items() if idx * per != pre}
    if len(steps) != 1 or next(iter(steps)) % 1 or next(iter(steps)) <= 0:
        img.note(st["n"], st["off"], st["seq"], "0x20",
                 "event %d sample spacing cannot be established, "
                 "event not decoded" % ev, st["pay"])
        return
    step = int(next(iter(steps)))
    tick = [trig + (i - pre) * step for i in range(total)]
    sample = [None] * total                  # [speed, change, status, pedal]
    for idx, (r, smp) in got.items():
        for k, x in enumerate(smp):
            if idx * per + k < total:
                sample[idx * per + k] = list(x) + [r["off"]]
    rebuilt = set()
    if img.v == 4:
        run_forward(sample)
        rebuilt = rebuild(sample, tick, journal)
    for i, x in enumerate(sample):
        utc, loc, basis, rem = stamp(s, tick[i])
        row = dict(boot=s.boot, event_id=ev, trigger_code=code,
                   trigger_name=TRIGGERS.get(code, "Not identified"),
                   sample=i, t_rel_s="%.4f" % ((i - pre) * step / img.hz),
                   utc=utc, local=loc, tick=tick[i], offset="",
                   boot_basis=s.boot_basis, time_basis=basis)
        if x is None:
            if st.get("gap_blocks"):
                rem.append(R_LOSTJ if tick[i] in journal else R_LOST)
            else:
                rem.append(R_ABSENT)
        else:
            speed, _, status, pedal, off = x
            if img.v == 3:
                sig = v3_signals(speed, status)
            else:
                sig = v4_signals(0xFFFF if speed is None else speed,
                                 status, pedal)
                if speed is None:
                    sig["speed_mph"] = ("", R_NOSPEED)
                elif i in rebuilt and sig["speed_mph"][0]:
                    rem.append(R_REBUILT)
            cols = ["speed_mph", "brake_pct", "brake_switch", "abs"]
            rem += remarks_of(sig, cols)
            row.update({c: sig[c][0] for c in cols}, offset=hexoff(off))
        row["remarks"] = "; ".join(rem)
        yield row


def run_forward(sample):
    """Turn speed changes into speeds, from each absolute speed onward."""
    speed = None
    for x in sample:
        if x is None:
            speed = None                     # chain broken by a missing block
            continue
        if x[0] is None and speed is not None:
            x[0] = speed + x[1]
        speed = x[0]


def rebuild(sample, tick, journal):
    """Where a missing block has broken the chain, pick it up again from a
    journal record taken at the same tick as a sample. At equal ticks the two
    hold the same number (section 7.4). If a stretch has more than one
    such record, or runs into the 'not available' code, all must agree."""
    done, i = set(), 0
    while i < len(sample):
        if sample[i] is None or sample[i][0] is not None:
            i += 1
            continue
        j = i
        while j < len(sample) and sample[j] and sample[j][0] is None:
            j += 1
        run = [0]                            # speed relative to sample i
        for k in range(i + 1, j):
            run.append(run[-1] + sample[k][1])
        base = {struct.unpack_from("<H", journal[tick[k]])[0] - run[k - i]
                for k in range(i, j) if tick[k] in journal}
        gone = [k for k in range(i, j) if sample[k][2:4] == [0xFF, 0xFF]]
        if gone and base:
            base.add(0xFFFF - run[gone[0] - i])
        if len(base) == 1:
            b = base.pop()
            if all(0 <= b + r <= 0xFFFF for r in run):
                for k in range(i, j):
                    sample[k][0] = b + run[k - i]
                    done.add(k)
        i = j
    return done


# ===========================================================================
# Main
# ===========================================================================
def mark_gaps(img):
    """Number the records, mark those that follow a gap in the sequence, and
    list any gap that no damaged record accounts for."""
    noted = {e[0] for e in img.exceptions}
    prev, start = None, None
    for n, r in enumerate(img.records):
        r["n"] = n
        if prev is not None:
            miss = (r["seq"] - prev["seq"] - 1) & 0xFFFF
            if miss:
                r["after_gap"] = True
                if start is not None:
                    start["gap_blocks"] = True
                if n not in noted:
                    img.note(n, r["off"], "", "", "%d record(s) missing before "
                             "this one by sequence number" % miss)
        if r["type"] == 0x20:
            start = r
        elif r["type"] == 0x01:
            start = None
        if r["type"] not in KNOWN or \
                len(r["pay"]) != img.size.get(r["type"], len(r["pay"])):
            img.note(n, r["off"], r["seq"], "0x%02X" % r["type"],
                     "record type or length not recognised, not decoded",
                     r["pay"])
        prev = r


def write(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        n = 0
        for row in rows:
            w.writerow(row)
            n += 1
    return n


def main(argv):
    if len(argv) != 3:
        print("usage: python vr210_decode.py <image file> <output folder>",
              file=sys.stderr)
        return 2
    try:
        with open(argv[1], "rb") as f:
            img = Image(f.read())
    except (OSError, ValueError) as e:
        print("cannot decode %s: %s" % (argv[1], e), file=sys.stderr)
        return 1
    mark_gaps(img)
    sess = sessions(img)
    os.makedirs(argv[2], exist_ok=True)
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in img.asset)
    base = os.path.join(argv[2], safe or "unknown")
    print("%s  serial %s  firmware %s" % (img.asset, img.serial, img.firmware))
    for name, cols, rows in (("periodic", PERIODIC, periodic_rows(img, sess)),
                             ("events", EVENTS, event_rows(img, sess)),
                             ("fixes", FIXES, fix_rows(img, sess))):
        print("%6d rows  %s_%s.csv" % (write("%s_%s.csv" % (base, name), cols,
                                             rows), base, name))
    rows = [dict(offset=hexoff(o), seq=q, type=t, reason=why,
                 length_bytes=len(raw) or "", raw_hex=raw.hex())
            for _, o, q, t, why, raw in
            sorted(img.exceptions, key=lambda e: (e[0], e[1]))]
    print("%6d rows  %s_exceptions.csv"
          % (write(base + "_exceptions.csv", EXCEPTIONS, rows), base))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
