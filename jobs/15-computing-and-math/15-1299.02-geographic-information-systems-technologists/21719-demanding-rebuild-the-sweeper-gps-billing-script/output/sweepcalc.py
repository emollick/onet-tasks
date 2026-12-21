#!/usr/bin/env python
# sweepcalc.py  -  curb miles swept, measured the way CRGID 24-07 Exhibit A pays for them
#
# RUN IT (same as always, on the 1st, in C:\sweepcalc):
#    python sweepcalc.py 2026-11 --avl avl_export_2026-11.csv --out sweeplog_2026-11.csv
#
# READS   the tracker export, centerlines_crgid.json, curb_inventory_exB.csv
# WRITES  the --out file            one row per curb face billed, for the billing import
#         sweep_detail_YYYY-MM.csv  one row per curb face per scheduled sweep, paid or not, and why
# The last line printed is still the line count and total to check against the import.
#
# Plain Python 3.11, nothing to install.
#
# HOW A CURB FACE GETS PAID (numbers are Exhibit A sections)
#   1. Tracker reports are sorted by satellite time, exact repeats dropped, HDOP over 4.0 dropped (4.2).
#   2. Each report's state holds until the next one if that is 60 seconds or less away; else
#      nothing is measured between them (4.3).
#   3. The truck must be in the gutter of THAT curb, moving with traffic (3.1, 3.2), in the work
#      hours of the route (2.1 to 2.3), at 8 mph or less, the broom on that side down, water on (3.3).
#   4. The stretches that pass are laid end to end along the curb. 90 percent or more: paid once, at
#      the full Exhibit B length. Under 90: nothing (5.2, 5.3).
#   5. A night belongs to the date it opens (2.2). Work up to 3 days later counts toward the
#      sweep it makes up (2.4).
#
# 12/2026  Replaces the 2021 script by J. Mills.

import argparse
import csv
import json
import math
import os
import sys
from datetime import datetime, timedelta

# =====================================================================================
#  THINGS THAT CHANGE.  Edit here, save, run again.  Lines starting with # are ignored.
# =====================================================================================

# Work hours the District agreed to change IN WRITING BEFORE the work (2.3).
#   route   work date    open   close   who agreed, when
AGREED_HOURS = """
    A2      2026-11-25   20:00  03:00   C. Burke email, 11/24/2026 11:05 AM
"""

# Tracker inputs known to be bad, from the shop log. Inputs: LH, RH, MAIN, WATER or ALL.
# What a bad input says is ignored, so work that depends on it is not measured (4.4).
#   unit    first date   last date    input   what happened
TRACKER_FAULTS = """
    14      2026-11-16   2026-11-24   LH      LH broom switch stuck closed, W.O. 4491
    12      2026-11-19   2026-11-19   ALL     Inputs dead after battery change, W.O. 4487
"""

# How each truck is wired (unit_records, Tracker inputs): which column, and the value that means ON.
# Unit 07 has one broom switch for both sides. Its water switch is backwards: 1 = NO pressure.
TRUCKS = {
    "12": {"MAIN": ("di1", "1"), "RH": ("di2", "1"), "LH": ("di3", "1"), "WATER": ("di4", "1")},
    "14": {"MAIN": ("di1", "1"), "RH": ("di2", "1"), "LH": ("di3", "1"), "WATER": ("di4", "1")},
    "07": {"MAIN": ("di1", "1"), "RH": ("di1", "1"), "LH": ("di1", "1"), "WATER": ("di2", "0")},
}

# Contract schedule (2.1). weekday: Monday = 0. weeks: which ones in the month, None = every.
ROUTES = {
    "A1": {"weekday": 0, "weeks": None, "open": "22:00", "close": "05:00"},
    "A2": {"weekday": 2, "weeks": None, "open": "22:00", "close": "05:00"},
    "B1": {"weekday": 3, "weeks": (1, 3), "open": "08:00", "close": "15:00"},
    "B2": {"weekday": 1, "weeks": (2, 4), "open": "08:00", "close": "15:00"},
}

# Contract limits
MAX_HDOP = 4.0        # 4.2
MAX_GAP_S = 60.0      # 4.3
MAX_MPH = 8.0         # 3.1
MIN_COVER = 0.90      # 5.2
DRIVING_MPH = 16.0    # not a contract limit: brooms up and faster than this is just driving
MAKEUP_DAYS = 3       # 2.4
FT_PER_MILE = 5280.0  # 5.1

# "In the gutter": the antenna rides 5.5 ft off the curb when the gutter broom is in the pan.
# GPS wanders, so a report counts if it is within 12.5 ft of that line. 12.5 is half the
# distance to the next curb line a sweeper could be working (the far side of a 36 ft local street).
ANTENNA_FT = 5.5
GPS_TOL_FT = 12.5

# =====================================================================================
#  Nothing below here should need changing month to month.
# =====================================================================================

CENTERLINES = "centerlines_crgid.json"
INVENTORY = "curb_inventory_exB.csv"
BULB_R = 45.0              # cul-de-sac radius at curb, Notes to Exhibit B
RETURN_LOCAL = 25.0        # curb return radius where either street is local
RETURN_MAJOR = 35.0        # curb return radius where neither is
MEDIAN_SETBACK = 12.0      # median nose back from the cross street's curb line
CORNER_FT = 40.0           # reach of a corner, for a truck turning on or off a curb
EXTEND = 150.0             # how far past each end of a curb to keep following the truck


def stop(msg, wrote=""):
    print("STOPPED. " + msg)
    print(wrote or "No files were written.")
    sys.exit(1)


def miles(lf):
    """Billing import takes miles to three decimals, and the invoice is the sum of those."""
    return round(lf / FT_PER_MILE, 3)


# ---------- time ----------

def nth_sunday(year, month, n):
    d = datetime(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def to_local(utc):
    """UTC to Las Vegas time. Windows Python has no time zone file, so the rule is written out:
    daylight time from the 2nd Sunday of March to the 1st Sunday of November, 2 AM local."""
    start = nth_sunday(utc.year, 3, 2) + timedelta(hours=10)   # 2 AM PST = 10:00 UTC
    end = nth_sunday(utc.year, 11, 1) + timedelta(hours=9)     # 2 AM PDT = 09:00 UTC
    return utc - timedelta(hours=7 if start <= utc < end else 8)


def hhmm(s):
    h, m = s.split(":")
    return timedelta(hours=int(h), minutes=int(m))


# ---------- map projection ----------
# The District's file is NAD83 State Plane Nevada East in US SURVEY feet (wkid 102707 / 3421).
# The old script used the international foot. At northings near 26.7 million feet that tiny
# difference is 53 feet, which is the "everything lands off to the north" in the old notes.

A = 6378137.0
F = 1 / 298.257222101
K0 = 0.9999
LAT0 = math.radians(34.75)
LON0 = math.radians(-115.0 - 35.0 / 60.0)
FE = 200000.0
FN = 8000000.0
M_PER_FT = 1200.0 / 3937.0
E2 = F * (2 - F)
EP2 = E2 / (1 - E2)


def mdist(p):
    return A * ((1 - E2 / 4 - 3 * E2 ** 2 / 64 - 5 * E2 ** 3 / 256) * p
                - (3 * E2 / 8 + 3 * E2 ** 2 / 32 + 45 * E2 ** 3 / 1024) * math.sin(2 * p)
                + (15 * E2 ** 2 / 256 + 45 * E2 ** 3 / 1024) * math.sin(4 * p)
                - (35 * E2 ** 3 / 3072) * math.sin(6 * p))


def to_stateplane(lat, lon):
    phi = math.radians(lat)
    n = A / math.sqrt(1 - E2 * math.sin(phi) ** 2)
    t = math.tan(phi) ** 2
    c = EP2 * math.cos(phi) ** 2
    a = (math.radians(lon) - LON0) * math.cos(phi)
    x = K0 * n * (a + (1 - t + c) * a ** 3 / 6
                  + (5 - 18 * t + t * t + 72 * c - 58 * EP2) * a ** 5 / 120)
    y = K0 * (mdist(phi) - mdist(LAT0)
              + n * math.tan(phi) * (a * a / 2 + (5 - t + 9 * c + 4 * c * c) * a ** 4 / 24
                                     + (61 - 58 * t + t * t + 600 * c - 330 * EP2) * a ** 6 / 720))
    return (x + FE) / M_PER_FT, (y + FN) / M_PER_FT


# ---------- curb lines ----------

def unit_vec(p, q):
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    return (q[0] - p[0]) / d, (q[1] - p[1]) / d


def path_len(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def offset_right(pts, dist):
    """Parallel line, dist feet to the right of the direction of travel."""
    dirs = [unit_vec(a, b) for a, b in zip(pts, pts[1:])]
    out = []
    for i, p in enumerate(pts):
        a = dirs[max(i - 1, 0)]
        b = dirs[min(i, len(dirs) - 1)]
        nx, ny = a[1] + b[1], -a[0] - b[0]
        m = math.hypot(nx, ny)
        nx, ny = nx / m, ny / m
        k = dist / (nx * a[1] - ny * a[0])
        out.append((p[0] + nx * k, p[1] + ny * k))
    return out


def trim_start(pts, dist):
    if dist <= 0:
        return list(pts)
    pts = list(pts)
    while len(pts) > 2:
        d = math.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1])
        if d > dist:
            break
        dist -= d
        pts.pop(0)
    u = unit_vec(pts[0], pts[1])
    pts[0] = (pts[0][0] + u[0] * dist, pts[0][1] + u[1] * dist)
    return pts


def trim_end(pts, dist):
    return trim_start(pts[::-1], dist)[::-1]


def arc(cx, cy, r, a0, a1):
    n = max(2, int(abs(a1 - a0) / math.radians(5)) + 1)
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n))
            for i in range(n + 1)]


def near_node(p, q):
    return abs(p[0] - q[0]) < 2.0 and abs(p[1] - q[1]) < 2.0


class Face:
    """One curb face: its line on the map, in the direction a sweeper must travel it."""

    def __init__(self, row, segs):
        self.row = row
        self.route = row["ROUTE"]
        self.seg = row["SEG_ID"]
        self.side = row["SIDE"]
        self.lf = float(row["CURB_LF"])
        self.median = self.side.startswith("M")
        att, pts = segs[self.seg]
        half = float(att["RD_WIDTH"]) / 2.0
        # Turn the centerline so this curb's roadway runs with traffic (keep right): the
        # compass side named must lie to the right. Judged end to end (Notes to Exhibit B).
        dx, dy = pts[-1][0] - pts[0][0], pts[-1][1] - pts[0][1]
        rx, ry = dy, -dx
        want = self.side[-1]
        right = {"N": ry, "S": -ry, "E": rx, "W": -rx}[want]
        if right < 0:
            pts = pts[::-1]
        off = float(att["MED_WIDTH"] or 0) / 2.0 if self.median else half
        line = offset_right(pts, off)

        bulb_end = bulb_start = False
        trims = []
        for which, node, inner in (("start", pts[0], pts[1]), ("end", pts[-1], pts[-2])):
            legs = []
            for sid, (a2, p2) in segs.items():
                if sid == self.seg:
                    continue
                for e, nx in ((p2[0], p2[1]), (p2[-1], p2[-2])):
                    if near_node(e, node):
                        legs.append((a2, unit_vec(e, nx)))
            if not legs:
                if "bulb" in (row.get("REMARKS") or "").lower() or "CUL-DE-SAC" in (row["FROM"] + row["TO"]):
                    if which == "start":
                        bulb_start = True
                    else:
                        bulb_end = True
                trims.append(0.0)
                continue
            u = unit_vec(inner, node) if which == "end" else unit_vec(node, inner)
            cut = 0.0
            for a2, v in legs:
                cross = u[0] * v[1] - u[1] * v[0]        # negative = leaves to the right
                if abs(cross) < 0.5:
                    continue                             # the same street carrying on
                if not self.median and cross > 0:
                    continue                             # joins from the other side, curb unbroken
                if self.median:
                    r = MEDIAN_SETBACK
                elif "LOCAL" in (att["FCLASS"], a2["FCLASS"]) or "PRIVATE" in (att["FCLASS"], a2["FCLASS"]):
                    r = RETURN_LOCAL
                else:
                    r = RETURN_MAJOR
                cut = max(cut, float(a2["RD_WIDTH"]) / 2.0 + r)
            trims.append(cut)
        neck = math.sqrt(max(BULB_R ** 2 - off ** 2, 0.0))
        line = trim_start(line, trims[0] if not bulb_start else neck)
        line = trim_end(line, trims[1] if not bulb_end else neck)

        # the curb between returns, then carried on past both ends so a truck can be followed in and out
        half_arc = math.pi - math.asin(min(off / BULB_R, 1.0))
        pre, post = None, None
        if bulb_end:
            cx, cy = pts[-1]
            u = unit_vec(pts[-2], pts[-1])
            far = math.atan2(u[1], u[0])
            line = line[:-1] + arc(cx, cy, BULB_R, far - half_arc, far)
            post = arc(cx, cy, BULB_R, far, far + math.radians(100))
        if bulb_start:
            cx, cy = pts[0]
            u = unit_vec(pts[1], pts[0])
            far = math.atan2(u[1], u[0])
            line = arc(cx, cy, BULB_R, far, far + half_arc) + line[1:]
            pre = arc(cx, cy, BULB_R, far - math.radians(100), far)
        self.geom_len = path_len(line)
        if pre is None:
            u = unit_vec(line[0], line[1])
            pre = [(line[0][0] - u[0] * EXTEND, line[0][1] - u[1] * EXTEND), line[0]]
        if post is None:
            u = unit_vec(line[-2], line[-1])
            post = [line[-1], (line[-1][0] + u[0] * EXTEND, line[-1][1] + u[1] * EXTEND)]
        self.s0 = -path_len(pre)
        self.line = pre[:-1] + line + post[1:]
        # pieces: start point, direction, length, station at start
        self.parts = []
        s = self.s0
        for p, q in zip(self.line, self.line[1:]):
            L = math.hypot(q[0] - p[0], q[1] - p[1])
            if L < 1e-6:
                continue
            self.parts.append((p[0], p[1], (q[0] - p[0]) / L, (q[1] - p[1]) / L, L, s))
            s += L
        pad = 60.0
        xs, ys = [p[0] for p in self.line], [p[1] for p in self.line]
        self.box = (min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad)

    def locate(self, x, y):
        """(feet along the curb, feet off the curb into this roadway, how far off the gutter line)"""
        best = None
        for px, py, ux, uy, L, s in self.parts:
            t = (x - px) * ux + (y - py) * uy
            t = 0.0 if t < 0 else L if t > L else t
            ex, ey = x - px - t * ux, y - py - t * uy
            d = math.hypot(ex, ey)
            if best is None or d < best[0]:
                left = ux * ey - uy * ex                 # positive = left of travel
                best = (d, s + t, left)
        d, s, left = best
        into = left if not self.median else -left        # curb on the right, median on the left
        off = math.copysign(d, into)
        return s, off


# ---------- adding up stretches of curb ----------

def merge(spans):
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1] + 0.01:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def total(spans):
    return sum(b - a for a, b in merge(spans))


def subtract(spans, cut):
    """Length of spans that is not in cut."""
    return total(list(spans) + list(cut)) - total(cut)


# ---------- reading ----------

def table(text, n, name):
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split(None, n - 1)
        if len(p) < n - 1:
            stop("Can't read this line in %s near the top of sweepcalc.py: %s" % (name, line))
        rows.append(p + [""] * (n - len(p)))
    return rows


def open_csv(path, need):
    if not os.path.exists(path):
        stop("Can't find %s. It has to be in the same folder." % path)
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        stop("%s is empty." % path)
    missing = [c for c in need if c not in rows[0]]
    if missing:
        stop("%s is missing column(s): %s" % (path, ", ".join(missing)))
    return rows


def read_segments():
    if not os.path.exists(CENTERLINES):
        stop("Can't find %s. It has to be in the same folder." % CENTERLINES)
    with open(CENTERLINES, encoding="utf-8") as fh:
        data = json.load(fh)
    sr = data.get("spatialReference", {})
    if not {sr.get("wkid"), sr.get("latestWkid")} & {102707, 3421}:
        stop("%s is in coordinate system %s. This script only knows Nevada East, US survey feet "
             "(102707 / 3421). Ask the District for the file in that system." % (CENTERLINES, sr))
    segs = {}
    for f in data["features"]:
        pts = [tuple(p[:2]) for p in f["geometry"]["paths"][0]]
        pts = [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]
        segs[str(f["attributes"]["SEG_ID"])] = (f["attributes"], pts)
    return segs


def read_avl(path, notes):
    rows = open_csv(path, ["unit", "fix_utc", "lat", "lon", "spd_mph", "hdop", "di1", "di2", "di3", "di4"])
    seen, by_unit = set(), {}
    repeats = weak = 0
    for n, p in enumerate(rows, 2):
        unit = p["unit"].strip().zfill(2)
        key = (unit, p["fix_utc"], p["lat"], p["lon"], p["di1"], p["di2"], p["di3"], p["di4"])
        if key in seen:
            repeats += 1
            continue
        seen.add(key)
        if unit not in TRUCKS:
            stop("Unit %s is in the export but not in TRUCKS near the top of sweepcalc.py. Add how it "
                 "is wired, from the unit records." % unit)
        try:
            utc = datetime.strptime(p["fix_utc"][:19], "%Y-%m-%dT%H:%M:%S")
            r = {"t": to_local(utc), "utc": utc, "mph": float(p["spd_mph"]), "unit": unit,
                 "usable": float(p["hdop"]) <= MAX_HDOP, "lat": float(p["lat"]), "lon": float(p["lon"])}
        except ValueError:
            stop("Line %d of %s doesn't read right. If the export was opened and saved in Excel, pull a fresh "
                 "copy from the tracker site." % (n, path))
        for name, (col, on) in TRUCKS[unit].items():
            r[name] = p[col].strip() == on
        if r["usable"]:
            r["x"], r["y"] = to_stateplane(r["lat"], r["lon"])
        else:
            weak += 1
        by_unit.setdefault(unit, []).append(r)
    for u in by_unit:
        by_unit[u].sort(key=lambda r: r["utc"])
    notes.append("%d tracker reports read; %d repeats and %d with poor GPS (HDOP over %.1f) left out."
                 % (len(rows), repeats, weak, MAX_HDOP))
    return by_unit


def shift_date(t):
    """A night's work belongs to the date it opened: before noon after a night start counts back."""
    return (t - timedelta(hours=6)).date()


def mark_bad_inputs(by_unit, notes):
    """Switch off inputs listed in TRACKER_FAULTS, and look for ones nobody listed."""
    faults = []
    for unit, d0, d1, inp, why in table(TRACKER_FAULTS, 5, "TRACKER_FAULTS"):
        if inp.upper() not in ("LH", "RH", "MAIN", "WATER", "ALL"):
            stop("TRACKER_FAULTS: input must be LH, RH, MAIN, WATER or ALL, not '%s'." % inp)
        faults.append((unit.zfill(2), d0, d1, inp.upper(), why))
    for unit, recs in by_unit.items():
        shifts = {}
        for r in recs:
            r["bad"] = set()
            shifts.setdefault(shift_date(r["t"]), []).append(r)
        for day, rs in shifts.items():
            bad = set()
            for u, d0, d1, inp, why in faults:
                if u == unit and d0 <= day.isoformat() <= d1:
                    bad |= {"LH", "RH", "MAIN", "WATER"} if inp == "ALL" else {inp}
            # driving between curbs: main head up, over 12 mph. Nothing should read on.
            road = [r for r in rs if not r["MAIN"] and r["mph"] > 12]
            for inp in ("LH", "RH", "WATER"):
                if inp not in bad and len(road) >= 20 and sum(r[inp] for r in road) > 0.5 * len(road):
                    bad.add(inp)
                    notes.append("CHECK: unit %s on %s, %s input reads ON while the truck drives between "
                                 "curbs. Looks stuck. Not counted. Check with the shop, and give the District "
                                 "written notice within two working days (4.4)." % (unit, day.strftime("%m/%d"), inp))
            slow = [r for r in rs if 2 < r["mph"] <= MAX_MPH]
            if not bad and len(slow) >= 120 and not any(r["MAIN"] or r["RH"] or r["LH"] for r in rs):
                bad |= {"LH", "RH", "MAIN", "WATER"}
                notes.append("CHECK: unit %s on %s ran at sweeping speed all shift with no broom signal. The "
                             "tracker may be dead. Not counted. Written notice to the District is due within "
                             "two working days (4.4)." % (unit, day.strftime("%m/%d")))
            for r in rs:
                r["bad"] = bad


def scheduled(period):
    first = datetime.strptime(period + "-01", "%Y-%m-%d")
    out = []
    for i in range(31):
        d = first + timedelta(days=i)
        if d.month != first.month:
            break
        for rt, spec in ROUTES.items():
            if d.weekday() == spec["weekday"] and (spec["weeks"] is None or (d.day - 1) // 7 + 1 in spec["weeks"]):
                out.append((rt, d))
    return out


def hours(route, day, agreed):
    o, c = agreed.get((route, day.strftime("%Y-%m-%d")), (ROUTES[route]["open"], ROUTES[route]["close"]))
    a, b = day + hhmm(o), day + hhmm(c)
    return a, b if b > a else b + timedelta(days=1)


# ---------- measuring one curb face ----------

def runs_on(face, legs):
    """Every stretch of this curb a truck ran along, in the right direction.
    Yields (report, station from, station to, on_curb, feet off curb)."""
    x0, x1, y0, y1 = face.box
    G = face.geom_len
    for a, b in legs:
        if not (x0 <= a["x"] <= x1 and y0 <= a["y"] <= y1 and x0 <= b["x"] <= x1 and y0 <= b["y"] <= y1):
            continue
        sa, da = face.locate(a["x"], a["y"])
        sb, db = face.locate(b["x"], b["y"])
        oka = abs(da - ANTENNA_FT) <= GPS_TOL_FT
        okb = abs(db - ANTENNA_FT) <= GPS_TOL_FT
        dist = math.hypot(b["x"] - a["x"], b["y"] - a["y"])
        if sb <= sa or dist < 0.5:
            continue                                      # stopped, or going against traffic
        if oka and okb:
            if sb - sa > 2.0 * dist + 30:
                continue                                  # jumped across, did not follow the curb
            lo, hi = max(sa, 0.0), min(sb, G)
            if hi > lo:
                yield a, b, lo, hi, True, (da + db) / 2
            continue
        # one end out of the gutter: walk the straight line between and keep what is in it
        n = max(1, int(dist / 5.0))
        prev = None
        for i in range(n + 1):
            s, d = face.locate(a["x"] + (b["x"] - a["x"]) * i / n, a["y"] + (b["y"] - a["y"]) * i / n)
            on = abs(d - ANTENNA_FT) <= GPS_TOL_FT
            # Turning onto or off this curb at a corner, the straight line between two reports cuts
            # across the sidewalk. The truck went around the curb return, so it was on the curb.
            if not on and (oka or okb) and -CORNER_FT < d < 0 and (s < CORNER_FT or s > G - CORNER_FT):
                on = True
            if prev is not None and 0 < s - prev[0] < 12:
                lo, hi = max(prev[0], 0.0), min(s, G)
                if hi > lo and (on and prev[1]):
                    yield a, b, lo, hi, True, d
                elif hi > lo and ANTENNA_FT + GPS_TOL_FT < d < 28:
                    yield a, b, lo, hi, False, d
            prev = (s, on)


def why_not(face, a, b, on, opened, closed):
    """First contract test this stretch fails. None = it counts. SKIP = truck only driving by."""
    broom = "LH" if face.median else "RH"
    other = "RH" if face.median else "LH"
    split = TRUCKS[a["unit"]]["LH"] != TRUCKS[a["unit"]]["RH"]      # does each side have its own switch
    inside = opened <= a["t"] and b["t"] <= closed
    bad = a["bad"]
    if "MAIN" in bad or {"RH", "LH"} <= bad:
        if not inside or not on or a["mph"] > DRIVING_MPH:
            return "SKIP"
        if a["mph"] > MAX_MPH:
            return "OVER 8 MPH"
        return "TRACKER GAP" if (b["utc"] - a["utc"]).total_seconds() > MAX_GAP_S else "HELD 4.4"
    if not a["MAIN"]:
        return "BROOM UP" if on and inside and a["mph"] <= DRIVING_MPH else "SKIP"
    if broom in bad:
        return "SWITCH" if on and inside and not (split and a[other]) else "SKIP"
    if not a[broom]:
        return "SKIP"                                   # working the other side of the roadway
    if not on:
        return "OFF CURB" if inside else "SKIP"
    if (b["utc"] - a["utc"]).total_seconds() > MAX_GAP_S:
        return "TRACKER GAP"
    if a["mph"] > MAX_MPH:
        return "OVER 8 MPH"
    if "WATER" in bad or not a["WATER"]:
        return "NO WATER"
    return None if inside else "OUT OF HOURS"


def legs_for(legs_by_day, day, opened, closed):
    """Report pairs for one shift. Filed 6 AM to 6 AM; agreed hours can run past either end of that."""
    out = list(legs_by_day.get(day.date(), ()))
    if closed > day + timedelta(hours=30):
        out += [p for p in legs_by_day.get((day + timedelta(days=1)).date(), ()) if p[1]["t"] <= closed]
    if opened < day + timedelta(hours=6):
        out += [p for p in legs_by_day.get((day - timedelta(days=1)).date(), ()) if p[0]["t"] >= opened]
    return out


def clock(t):
    return "%s %s" % (t.strftime("%m/%d"), t.strftime("%I:%M %p").lstrip("0"))


def measure(face, sched, legs_by_day, agreed, data_end):
    good, fail, trail = [], {}, {}
    units, works = {}, set()
    first = last = None
    used = set()
    for k in range(MAKEUP_DAYS + 1):
        day = sched + timedelta(days=k)
        opened, closed = hours(face.route, day, agreed)
        for a, b, lo, hi, on, d in runs_on(face, legs_for(legs_by_day, day, opened, closed)):
            why = why_not(face, a, b, on, opened, closed)
            if why is None:
                good.append((lo, hi))
                units[a["unit"]] = units.get(a["unit"], 0.0) + hi - lo
                works.add(day.date())
                used.add((a["unit"], a["utc"]))
                first = a["t"] if first is None or a["t"] < first else first
                last = b["t"] if last is None or b["t"] > last else last
            elif why != "SKIP":
                fail.setdefault(why, []).append((lo, hi))
                trail.setdefault(why, []).append((a["t"], a["unit"], a["mph"], d))
    G = face.geom_len
    frac = min(1.0, total(good) / G)
    res = {"face": face, "sched": sched, "frac": frac, "paid": frac >= MIN_COVER,
           "units": sorted(units, key=lambda u: -units[u]), "works": sorted(works), "first": first,
           "last": last, "pings": len(used), "code": "", "why": "", "held": 0.0}
    if res["paid"]:
        made_up = [w for w in res["works"] if w != sched.date()]
        if made_up:
            res["why"] = "%s %s, inside the %d-day make-up window (2.4)" % (
                "Swept" if sched.date() not in res["works"] else "Finished",
                ", ".join(w.strftime("%m/%d") for w in made_up), MAKEUP_DAYS)
        return res

    # Not paid. Say what cost it, biggest first.
    lost = sorted(((subtract(v, good), k) for k, v in fail.items()), reverse=True)
    lost = [(L, k) for L, k in lost if L > 0.05 * G]
    broom = "left" if face.median else "right"
    words = []
    for L, k in lost:
        tr = trail[k]
        at, un = clock(min(tr)[0]), "/".join(sorted({x[1] for x in tr}))
        pct = "%.0f%%" % (100 * min(1.0, L / G))
        words.append({
            "OUT OF HOURS": "Unit %s swept %s of it starting %s, outside the route's work hours (2.3)" % (un, pct, at),
            "TRACKER GAP": "Unit %s, %s: tracker reports more than 60 seconds apart across %s of it (4.3)" % (un, at, pct),
            "OVER 8 MPH": "Unit %s, %s: over 8 mph on %s of it, up to %.1f (3.1)" % (un, at, pct, max(x[2] for x in tr)),
            "HELD 4.4": "Unit %s ran %s of it in the gutter starting %s, but the tracker did not record brooms or "
                        "water" % (un, pct, at),
            "SWITCH": "Unit %s ran alongside %s of it starting %s, but its %s broom switch was faulty, so there is no "
                      "record the broom was down (3.2)" % (un, pct, at, broom),
            "BROOM UP": "Unit %s, %s: brooms lifted on %s of it (3.2)" % (un, at, pct),
            "NO WATER": "Unit %s, %s: no water on %s of it (3.3)" % (un, at, pct),
            "OFF CURB": "Unit %s, %s: about %.0f ft off the curb along %s of it (3.2)"
                        % (un, at, sum(x[3] for x in tr) / len(tr), pct),
        }[k])
    if lost:
        res["code"] = lost[0][1]
        if "HELD 4.4" in fail and res["code"] in ("HELD 4.4", "OVER 8 MPH"):
            res["held"] = min(1.0, total(fail["HELD 4.4"]) / G)
            if res["held"] >= MIN_COVER:
                words.append("Held for the District's determination (4.4)")
            else:
                res["code"] = "HELD 4.4, SHORT"
                words.append("Under 90 percent even if the District accepts the run")
    elif good:
        res["code"] = "PARTIAL"
        words.append("No sweeper on the rest of it")
    else:
        res["code"] = "NO PASS"
        words.append("No sweeper worked this curb in the sweep or its make-up window")

    # Was it done, but too late?
    late = []
    for k in range(MAKEUP_DAYS + 1, 7):
        day = sched + timedelta(days=k)
        opened, closed = hours(face.route, day, agreed)
        spans = [(lo, hi) for a, b, lo, hi, on, d in runs_on(face, legs_for(legs_by_day, day, opened, closed))
                 if why_not(face, a, b, on, opened, closed) is None]
        if total(spans) > 0.5 * G:
            late.append("swept %s, %d days after the schedule; the make-up limit is %d (2.4)" % (day.strftime("%m/%d"), k, MAKEUP_DAYS))
    words += late
    if late:
        res["code"] += ", LATE MAKE-UP"
    if data_end < hours(face.route, sched + timedelta(days=MAKEUP_DAYS), agreed)[1]:
        res["open"] = True
    res["why"] = ". ".join(w[0].upper() + w[1:] for w in words)
    return res


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser(description="Curb miles swept for the CRGID invoice")
    ap.add_argument("period", help="month to bill, YYYY-MM")
    ap.add_argument("--avl", required=True, help="tracker export")
    ap.add_argument("--out", required=True, help="file for the billing import")
    args = ap.parse_args()
    try:
        datetime.strptime(args.period, "%Y-%m")
    except ValueError:
        stop("The month has to look like 2026-12.")
    args.period = args.period[:4] + "-" + args.period[5:].zfill(2)
    notes = []

    agreed = {}
    for rt, d, o, c, who in table(AGREED_HOURS, 5, "AGREED_HOURS"):
        try:
            datetime.strptime(d, "%Y-%m-%d"), hhmm(o), hhmm(c)
            ROUTES[rt]
        except (ValueError, KeyError):
            stop("Can't read this line in AGREED_HOURS near the top of sweepcalc.py: %s %s %s %s" % (rt, d, o, c))
        agreed[(rt, d)] = (o, c)

    segs = read_segments()
    faces = []
    for r in open_csv(INVENTORY, ["ITEM", "ROUTE", "SEG_ID", "SIDE", "STREET", "FROM", "TO", "CURB_LF"]):
        if r["SEG_ID"] not in segs:
            stop("Curb inventory item %s is on segment %s, which is not in the centerline file." % (r["ITEM"], r["SEG_ID"]))
        if r["ROUTE"] not in ROUTES:
            stop("Curb inventory item %s has route %s, which is not in the schedule." % (r["ITEM"], r["ROUTE"]))
        f = Face(r, segs)
        faces.append(f)
        if abs(f.geom_len - f.lf) > max(50.0, 0.06 * f.lf):
            notes.append("CHECK: item %s %s %s draws at %.0f ft on the map, Exhibit B says %.0f. Exhibit B is what "
                         "is paid, but one of the two files may be out of date."
                         % (r["ITEM"], r["STREET"], r["SIDE"], f.geom_len, f.lf))

    by_unit = read_avl(args.avl, notes)
    mark_bad_inputs(by_unit, notes)

    # pairs of consecutive usable reports, filed under the date the shift opened
    legs_by_day = {}
    for recs in by_unit.values():
        use = [r for r in recs if r["usable"]]
        for a, b in zip(use, use[1:]):
            if (b["utc"] - a["utc"]).total_seconds() <= 600:
                legs_by_day.setdefault(shift_date(a["t"]), []).append((a, b))
    data_start = min(r[0]["t"] for r in by_unit.values())
    data_end = max(r[-1]["t"] for r in by_unit.values())

    results = []
    sweeps = scheduled(args.period)
    for route, d in sweeps:
        for f in faces:
            if f.route == route:
                results.append(measure(f, d, legs_by_day, agreed, data_end))
    if not any(r["paid"] for r in results):
        stop("Nothing in %s was swept in %s. Wrong month or wrong export?" % (args.avl, args.period))

    detail = os.path.join(os.path.dirname(args.out), "sweep_detail_%s.csv" % args.period)
    results.sort(key=lambda r: (r["sched"], r["face"].route, int(r["face"].row["ITEM"])))
    try:
        with open(detail, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["SCHED_DATE", "ROUTE", "ITEM", "SEG_ID", "SIDE", "STREET", "FROM", "TO", "CURB_LF",
                        "COVERED_LF", "COVERED_PCT", "PAYABLE", "PAY_MI", "UNITS", "FIRST_PASS", "LAST_PASS",
                        "REASON_CODE", "REASON"])
            for r in results:
                f, row = r["face"], r["face"].row
                pct = math.floor(r["frac"] * 1000) / 10.0         # rounded down, so 89.96 never shows as 90
                w.writerow([r["sched"].strftime("%m/%d/%Y"), f.route, row["ITEM"], f.seg, f.side, row["STREET"],
                            row["FROM"], row["TO"], "%.0f" % f.lf, "%.0f" % (r["frac"] * f.lf), "%.1f" % pct,
                            "Y" if r["paid"] else "N", "%.3f" % (miles(f.lf) if r["paid"] else 0.0),
                            "/".join(r["units"]),
                            r["first"].strftime("%m/%d/%Y %H:%M") if r["first"] else "",
                            r["last"].strftime("%m/%d/%Y %H:%M") if r["last"] else "", r["code"], r["why"]])
        paid = sorted((r for r in results if r["paid"]),
                      key=lambda r: (r["face"].route, r["sched"], int(r["face"].seg), r["face"].side))
        tot = 0.0
        with open(args.out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["PERIOD", "ROUTE", "SEG_ID", "SIDE", "STREET", "SWEEP_DATE", "UNIT", "PINGS", "CURB_MI"])
            for r in paid:
                f = r["face"]
                mi = "%.3f" % miles(f.lf)
                tot += miles(f.lf)
                w.writerow([args.period, f.route, f.seg, f.side, f.row["STREET"], r["sched"].strftime("%m/%d/%Y"),
                            r["units"][0], r["pings"], mi])
    except PermissionError as e:
        stop("Can't write %s. Close it in Excel and run again." % e.filename,
             "The two output files may not match each other until you do.")

    # ---------- what to look at ----------
    for n in notes:
        print(n)
    print()
    print("%-11s %-5s %6s %6s %10s %10s" % ("SCHEDULED", "ROUTE", "FACES", "PAID", "SCHED MI", "PAID MI"))
    for route, d in sweeps:
        rs = [r for r in results if r["face"].route == route and r["sched"] == d]
        pd = [r for r in rs if r["paid"]]
        print("%-11s %-5s %6d %6d %10.3f %10.3f" % (
            d.strftime("%m/%d/%Y"), route, len(rs), len(pd), sum(miles(r["face"].lf) for r in rs),
            sum(miles(r["face"].lf) for r in pd)))
        if not pd and any(r["held"] for r in rs):
            print("            Held, 4.4: %.3f mi run with the tracker inputs dead. Do not invoice as measured."
                  % sum(miles(r["face"].lf) for r in rs if r["held"] >= MIN_COVER))
        elif not pd:
            print("            CHECK: nothing paid. Displaced sweep not made up, or a gap in the export?")
        if any(r["code"].startswith("OUT OF HOURS") for r in rs):
            print("            CHECK: some curb was swept outside work hours. If the District agreed in writing "
                  "beforehand, add it to AGREED_HOURS and run again.")
        if any(r.get("open") for r in rs):
            print("            NOTE: make-up for this sweep is open through %s and the export ends %s. If any was "
                  "made up after that, pull a longer export and run again."
                  % ((d + timedelta(days=MAKEUP_DAYS)).strftime("%m/%d"), clock(data_end)))
    if data_start > datetime.strptime(args.period + "-01", "%Y-%m-%d") + timedelta(days=4):
        print("CHECK: the export starts %s. Is the front of the month missing?" % clock(data_start))
    print()
    print("Wrote %s and %s" % (args.out, detail))
    print("%d lines, %.3f curb miles" % (len(paid), tot))


if __name__ == "__main__":
    main()
