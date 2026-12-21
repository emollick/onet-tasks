"""Read the receiver's export file and turn it into quarter-hour levels.

Sources: Tessel manual T210-OM rev 7 (firmware 3.xx) and bulletin TB-31 rev B (4.0x).
All times that leave this module are Phoenix standard time at the END of the quarter hour.
"""
import datetime as dt
import re
from statistics import median

from .common import QUARTER

GOOD, OUT_OF_RANGE, REPEAT, NO_READING = 0, 1, 2, 3
QUALITY = {GOOD: "good", OUT_OF_RANGE: "outside sensor range", REPEAT: "sensor did not answer, old value repeated",
           NO_READING: "no reading", None: "not received"}
FRAME = re.compile(r"^:(.*)\*([0-9A-F]{4})$")
BODY = re.compile(r"^(\d\d)(\d{3})([LB])(\d{3})(\d{10})([12])([@-~?])([@-~?])([/@-~?]+)$")


def check_code(text):
    """CRC-16/CCITT-FALSE, manual section 10."""
    crc = 0xFFFF
    for byte in text.encode("latin-1"):
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def six_bits(ch):
    return 63 if ch == "?" else ord(ch) - 64


def number18(chars):
    a, b, c = (six_bits(x) for x in chars)
    return a * 4096 + b * 64 + c


def level3(chars):
    """Firmware 3.xx: (quality, count in 0.001 ft)."""
    if chars == "///":
        return NO_READING, None
    if "/" in chars:
        return NO_READING, None
    v = number18(chars)
    return GOOD, v - 262144 if v >= 131072 else v


def level4(chars):
    """Firmware 4.0x: (quality, count in 0.001 ft or mm)."""
    v = number18(chars)
    quality, v = v >> 16, v & 0xFFFF
    if quality == NO_READING:
        return quality, None
    return quality, v - 65536 if v >= 32768 else v


class Frame:
    pass


def decode(text):
    """Decode one frame. Returns (Frame, None) or (None, what is wrong)."""
    m = FRAME.match(text)
    if not m or check_code(m[1]) != int(m[2], 16):
        return None, "check code"
    b = BODY.match(m[1])
    if not b:
        return None, "layout"
    f = Frame()
    f.body = m[1]
    f.station, f.firmware, f.held, f.seq = int(b[1]), int(b[2]), b[3] == "B", int(b[4])
    channels = int(b[6])
    f.status = six_bits(b[7])
    f.volts = round(9.0 + 0.1 * six_bits(b[8]), 1)
    levels = [b[9][i:i + 3] for i in range(0, len(b[9]), 3)]
    if len(b[9]) != 24 * channels:
        return None, "layout"
    try:
        f.clock = dt.datetime.strptime("20" + b[5], "%Y%m%d%H%M")
    except ValueError:
        return None, "layout"
    if 300 <= f.firmware < 400:
        f.keyed = f.daylight = f.metric = f.unset = False
        f.low_battery = bool(f.status & 2)
        rows = [levels[i * channels:(i + 1) * channels] for i in range(8)][::-1]
        read = level3
    elif 400 <= f.firmware <= 402:
        f.keyed, f.daylight, f.metric, f.unset = (bool(f.status & x) for x in (1, 2, 4, 8))
        f.low_battery = False
        rows = [[levels[i + 8 * k] for k in range(channels)] for i in range(8)]
        read = level4
        if "/" in b[9]:
            return None, "layout"
    else:
        return None, f"firmware {f.firmware // 100}.{f.firmware % 100:02d}"
    # rows[0] is the newest quarter hour whichever firmware sent it
    f.levels = [[read(c) for c in r] + ([(None, None)] if channels == 1 else []) for r in rows]
    f.channels = channels
    return f, None


class Reading:
    """One quarter hour at one station: what was sent and, later, what was used."""
    __slots__ = ("stamp", "qa", "qb", "na", "nb", "unit", "raw_a", "raw_b", "keyed", "line", "file",
                 "logger_time", "retimed", "ha", "hb", "ok", "okb", "status", "reasons", "flow",
                 "source", "from_order", "part")

    def __init__(self, stamp):
        for s in self.__slots__:
            setattr(self, s, None)
        self.stamp, self.reasons, self.retimed = stamp, [], 0
        self.ok = self.okb = self.from_order = False
        self.part = 1.0


def read_exports(paths, settings, exc):
    """All readings as {station: {stamp: Reading}}, plus what the receiver noted."""
    frames, seen, bad, total, copies = [], set(), [], 0, 0
    notes, unknown, odd_station = [], {}, {}
    for path in paths:
        with open(path, encoding="latin-1", newline="") as fh:
            for number, line in enumerate(fh, 1):
                line = line.rstrip("\r\n")
                if not line.strip():
                    continue
                if line.startswith("#"):
                    if line not in seen:
                        seen.add(line)
                        notes.append(line)
                    continue
                total += 1
                parts = line.split(" ", 3)
                try:
                    heard = dt.datetime.strptime(parts[0], "%Y-%m-%dT%H:%M:%SZ") - settings.utc
                    f, problem = decode(parts[3].strip())
                except (ValueError, IndexError):
                    bad.append((None, path.name, number))
                    continue
                if problem and problem.startswith("firmware"):
                    key = (int(parts[3][1:3]), problem)
                    a = unknown.setdefault(key, [heard, heard, 0])
                    a[1], a[2] = heard, a[2] + 1
                    continue
                if problem:
                    bad.append((heard, path.name, number))
                    continue
                if f.station not in settings.stations:
                    a = odd_station.setdefault(f.station, [heard, heard])
                    a[1] = heard
                    continue
                # the same frame heard on both antennas, or the same month exported twice
                if (f.station, f.body) in seen:
                    copies += 1
                    continue
                seen.add((f.station, f.body))
                f.heard, f.line, f.file = heard, number, path.name
                frames.append(f)
    for (st, fw), (a, b, n) in unknown.items():
        exc.add(st, a, b, f"The logger is sending with {fw}, which this program was not written for ({n} lines).",
                "Did not use those lines. The hours are filled in as ESTIMATED.",
                "Laura: ask Tessel for the bulletin on this firmware", True)
    for st, (a, b) in odd_station.items():
        exc.add(st, a, b, "Radio lines from a station number that is not in settings/stations.csv.",
                "Ignored them.", "Laura / Karen: new station, or a logger with the wrong number keyed in", True)
    place_in_time(frames, settings, exc)
    return collect(frames, settings), dict(total=total, bad=bad, copies=copies, notes=notes, frames=frames)


def place_in_time(frames, settings, exc):
    """Work out true time for each frame.

    A logger makes one frame an hour, so (clock - sequence number) stays constant as
    long as nobody touches the clock. Frames that share it belong to one 'sitting'. Live
    frames give the sitting's clock error against the receiver; held frames take the
    same error, because their receive time says nothing about when they were made.
    """
    sittings = {}
    for f in frames:
        f.standard = f.clock - dt.timedelta(hours=1 if f.daylight else 0)
        minutes = int((f.standard - dt.datetime(2000, 1, 1)).total_seconds() // 60)
        f.key = (minutes - f.seq * 60) % 60000
        if not f.held:
            sittings.setdefault((f.station, f.key), []).append(
                (f.heard - f.standard).total_seconds() / 60)
    error = {k: median(v) for k, v in sittings.items()}
    fixed, lost = {}, {}
    for f in frames:
        e = error.get((f.station, f.key))
        if e is None:
            near = [(abs(k[1] - f.key), v) for k, v in error.items() if k[0] == f.station and abs(k[1] - f.key) <= 10]
            e = min(near)[1] if near else (None if f.unset else 0.0)
        f.newest = None
        if e is None:
            lost.setdefault(f.station, []).append(f)
            continue
        base = f.standard.replace(minute=f.standard.minute // 15 * 15)
        f.retimed = 0
        if abs(e) > settings.clock_tol:
            base += QUARTER * round(e / 15)
            f.retimed = e
            fixed.setdefault((f.station, round(e)), []).append(f)
        f.newest = base
    for (st, e), fs in sorted(fixed.items()):
        a, b = min(f.newest for f in fs), max(f.newest for f in fs)
        live = [f for f in fs if not f.held]
        how = ("had restarted at January 1, 2000 after losing power" if any(f.unset for f in fs)
               else f"was {abs(e)} minutes {'slow' if e > 0 else 'fast'}")
        exc.add(st, a - QUARTER * 7, b, f"The logger's clock {how}.",
                f"Worked out the true time from when the receiver heard its {len(live)} live messages and moved every "
                "reading to it, good to about 2 minutes when the clock is out of step with the quarter hour. "
                "Marked CORRECTED.",
                "Bobby: have the clock set at the next visit if nobody has. Use Phoenix time")
    for st, fs in lost.items():
        exc.add(st, min(f.heard for f in fs), max(f.heard for f in fs),
                f"{len(fs)} held messages came from a logger whose clock was not set, and no live message to time them by.",
                "Did not use them. The hours are filled in as ESTIMATED.", "Laura", True)


def collect(frames, settings):
    out = {n: {} for n in settings.stations}
    rank = {GOOD: 0, REPEAT: 1, OUT_OF_RANGE: 1, NO_READING: 2, None: 3}
    for f in frames:
        if f.newest is None:
            continue
        for i, (a, b) in enumerate(f.levels):
            stamp = f.newest - QUARTER * i
            old = out[f.station].get(stamp)
            new_rank = rank[a[0]] + (rank[b[0]] if f.channels == 2 else 0)
            if old is not None and (old[0], old[1]) <= (new_rank, 1 if f.retimed else 0):
                continue
            r = Reading(stamp)
            r.qa, r.na = a
            r.qb, r.nb = b
            size = 1 / 304.8 if f.metric else 0.001
            r.unit = "mm" if f.metric else "0.001 ft"
            r.raw_a = None if r.na is None else r.na * size
            r.raw_b = None if r.nb is None else r.nb * size
            r.keyed, r.line, r.file, r.retimed = f.keyed, f.line, f.file, f.retimed
            local_newest = f.clock.replace(minute=f.clock.minute // 15 * 15)
            r.logger_time = local_newest - QUARTER * i
            out[f.station][stamp] = (new_rank, 1 if f.retimed else 0, r)
    return {n: {t: v[2] for t, v in d.items()} for n, d in out.items()}
