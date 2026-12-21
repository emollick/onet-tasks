# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## delivery\_program/deliveries.py

[Open the file](output/delivery_program/deliveries.py) · Python code, 10 KB

```
#!/usr/bin/env python3
"""Water delivered and what to bill, from the radio file, the gate log and the orders.

    python deliveries.py --month 2026-07 --in C:\\deliveries\\2026-07 --out C:\\deliveries\\2026-07\\out

Add --post after the statements are mailed, to lock that month's billed numbers.
See README.txt. Everything that changes from time to time is in the settings folder.
"""
import argparse
import calendar
import datetime as dt
import re
import sys
import traceback
from pathlib import Path

try:
    import openpyxl  # noqa: F401
except ImportError:
    sys.exit("openpyxl is not installed on this computer. Ask IT to install it: pip install openpyxl")

from pbid import billing, levels, office, output, radio
from pbid.common import QUARTER, Exceptions, Settings, Stop, hm


def find(folder, pattern, what, needed=True):
    files = sorted(p for p in folder.glob(pattern) if p.is_file() and not p.name.startswith("~$"))
    if not files and needed:
        raise Stop(f"No {what} in {folder}. Looked for a file named like {pattern}.")
    return files


def radio_notes(info, stations, exc, first, last):
    """What the receiver itself noted, and the state of the radio file."""
    bad = [b for b in info["bad"] if b[0] is None or first <= b[0] < last + dt.timedelta(hours=3)]
    if bad:
        exc.add("all", None, None,
                f"{len(bad)} damaged lines out of {info['total']:,} in the radio file (they fail Tessel's check code). "
                f"{info['copies']} more were second copies of a message heard twice.",
                "Threw them out. Each reading is sent twice, so nothing is lost unless two lines in a row are damaged; "
                "any gap is listed under its station.", "Nobody, unless the count climbs")
    down = None
    for n in info["notes"]:
        m = re.match(r"# (\S+Z) (.*)", n)
        if not m:
            continue
        try:
            t = dt.datetime.strptime(m[1], "%Y-%m-%dT%H:%M:%SZ") - info["utc"]
        except ValueError:
            continue
        if "link DOWN" in m[2]:
            down = t
        elif "link UP" in m[2] and down:
            exc.add("all", down, t, "The radio repeater was down (receiver's own note).",
                    "The loggers held their readings and sent them when it came back. Put each one at the time it was "
                    "made, not the time it arrived.", "Bobby: for information. Stations that lost power are listed on their own")
            down = None
    if down:
        exc.add("all", down, None, "The repeater went down and had not come back by the end of the radio file.",
                "Hours with no readings are ESTIMATED.", "Bobby / Laura: run again once the held readings are in", True)
    by = {}
    for f in info["frames"]:
        by.setdefault(f.station, []).append(f)
    for st, fs in sorted(by.items()):
        fs.sort(key=lambda f: f.heard)
        for a, b in zip(fs, fs[1:]):
            if a.firmware != b.firmware:
                odd = []
                if b.metric:
                    odd.append("sends millimetres")
                if b.daylight:
                    odd.append("keeps daylight time, an hour ahead")
                if not b.keyed and b.firmware >= 400:
                    odd.append("has no sensor depth keyed in")
                exc.add(st, a.heard, b.heard,
                        f"The logger changed from version {a.firmware / 100:.2f} to {b.firmware / 100:.2f}."
                        + (" It " + (", ".join(odd[:-1]) + " and " if odd[1:] else "") + odd[-1] + "." if odd else " Sensor depths are keyed in."),
                        "Read each message by the rules for its own version and allowed for all of this. Checked against "
                        "the painted gauge.", "Karen: put it in the station register"
                        + (". Laura: factory settings are still in it; safe to leave, the program reads them" if odd else ""))
        low = [f for f in fs if f.low_battery and first <= f.heard < last]
        if len(low) >= 3:
            exc.add(st, low[0].heard, low[-1].heard,
                    f"The logger sent a low battery warning {len(low)} times on {len({f.heard.date() for f in low})} days. "
                    f"The voltage it reports is {min(f.volts for f in low)} to {max(f.volts for f in low)}, which is not low.",
                    "Nothing. The readings are good.", "Bobby: test the battery at the next visit before it quits")
        if fs[-1].heard < last:
            exc.add(st, fs[-1].heard, last, "The radio file has nothing from this station after this.",
                    "Filled in the rest as ESTIMATED.",
                    "Yolanda: export the radio file again, through 2:00 a.m. on the first of the next month", True)


def run_month(month, folder, out, post=False):
    try:
        first = dt.datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise Stop("Write the month like 2026-08.")
    if not folder.is_dir():
        raise Stop(f"There is no folder {folder}.")
    last = first + dt.timedelta(days=calendar.monthrange(first.year, first.month)[1])
    if post:
        billing.not_yet_posted(month)
    s, exc = Settings(), Exceptions()
    rates = s.rates(first.year)
    get = lambda k, what, needed=True: find(folder, s.files[k], what, needed)

    visits = office.read_gate_log(get("gate_log", "gate log"), s, exc)
    orders = office.read_orders(get("orders", "orders file"), s, exc)
    accounts, heading = office.read_accounts(get("accounts", "account list"), first.year, first.month, exc)
    if not any(first <= v.when < last for v in visits):
        raise Stop(f"The gate log has nothing in {first:%B %Y}. Is the right gate log in {folder}?")
    readings, info = radio.read_exports(get("radio", "radio file"), s, exc)
    info["utc"] = s.utc
    everything = [t for d in readings.values() for t in d if t.year > 2001]
    if not any(first < t <= last for t in everything):
        raise Stop(f"The radio file has nothing in {first:%B %Y}. Is the right radio file in {folder}?")

    runs = office.build_runs(visits, orders, readings, s, exc, first, last, min(last, max(everything)))
    # Runs that closed before this month were billed then; runs that close later are billed later.
    runs = [r for r in runs if r.off >= first and r.on < last]
    # Start early enough for runs already open on the 1st, and look back a week when last
    # month's files are in the folder, so a sensor already drifting is not seen fresh.
    start = min([first] + [r.on for r in runs])
    if min(everything) < first:
        start = min(start, max(min(everything) - QUARTER, first - dt.timedelta(days=7)))
    stations = {}
    for n in s.stations:
        sm = levels.StationMonth(n, readings[n], runs, visits, s, exc, start + dt.timedelta(seconds=1), last)
        billing.share_water(sm)
        sm.report_gaps(first, last)
        billing.report_no_run(sm, first, last)
        billing.report_dry_runs(sm, first, last)
        stations[n] = sm
    billing.report_small_water(stations, s, exc)
    runs = [r for r in runs if first <= r.off < last]
    for r in runs:
        r.change = ""
        billing.bill(r, s)
        r.name = accounts.get(r.account, (r.name,))[0]
        if r.lateral != s.lateral(r.station):
            r.lateral = s.lateral(r.station)
        if abs(r.hours - r.asked_hours) > s.hours_off / 100 * r.asked_hours:
            exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) ran {r.hours:g} hours; {r.asked_hours:g} were ordered.",
                    "Went by the gate log (Rules 7.2 and 7.3).", "Front desk: check the ON and OFF against the paper book",
                    True)
        if abs(r.percent) > s.big_diff and r.billed_on != "ESTIMATE":
            exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) got {r.avg_mi:.0f} miner's inches on average against "
                    f"{r.rate:g} ordered, {r.percent:+.0f}%.",

… (the rest is in the original file)
```

## delivery\_program/pbid/\_\_init\_\_.py

[Open the file](output/delivery_program/pbid/__init__.py) · Python code, 1 KB

```
"""Palo Brea Irrigation District delivery program."""
```

## delivery\_program/pbid/billing.py

[Open the file](output/delivery_program/pbid/billing.py) · Python code, 12 KB

```
"""Water for each run and what to charge. Follows the Water Delivery Rules, Article 7."""
import csv
import datetime as dt

from .common import (CFS_HOURS_TO_AF, CORRECTED, ESTIMATED, POSTED, QUARTER, SETTINGS, Stop, hm,
                     read_csv, rounded)

FIXES = [("clock was wrong", "the logger's clock was wrong, so the times were put right"),
         ("painted gauge", "the logger had drifted off the painted gauge, so it was moved to the gauge"),
         (" ft: ", "an adjustment in the settings was applied")]
FULL = QUARTER.total_seconds() / 3600


def share_water(sm):
    """Split each quarter hour's water between the runs open in it and 'no run open'."""
    for run in {id(r): r for _, _, r in sm.spells}.values():
        run.af = run.est_hours = run.order_af = run.fixed_hours = 0.0
        run.why, run.fixed = {}, []
    sm.no_run = {}
    stamps = sm.stamps
    for i, t in enumerate(stamps):
        r = sm.r[t]
        water = r.flow * FULL * CFS_HOURS_TO_AF
        a0 = t - QUARTER
        open_for = [(run, (min(b, t) - max(a, a0)) / QUARTER) for a, b, run in sm.spells if b > a0 and a < t]
        open_for = [(run, part) for run, part in open_for if part > 0]
        covered = sum(p for _, p in open_for)
        give = 1.0
        if open_for and covered < 0.999:
            # Gate moved inside the quarter hour. The water is the run's, unless the lateral
            # was also running on the side when no run was open (a gate left open).
            closing = any(a0 < b < t for a, b, _ in sm.spells)
            j = i + 1 if closing else i - 1
            beside = sm.r[stamps[j]].flow if 0 <= j < len(stamps) else 0
            if r.ok and beside >= 0.5 * r.flow:
                give = covered
        for run, part in open_for:
            run.af += water * give * part / covered
            if r.status == ESTIMATED:
                run.est_hours += part * FULL
                key = r.source
                run.why[key] = run.why.get(key, 0) + part * FULL
            elif r.status == CORRECTED:
                run.fixed_hours += part * FULL
                for words, short in FIXES:
                    if short not in run.fixed and any(words in x for x in r.reasons):
                        run.fixed.append(short)
            if r.from_order:
                run.order_af += water * give * part / covered
        rest = water * (1 - give if open_for else 1)
        if rest > 0:
            sm.no_run[t] = rest


def report_no_run(sm, first, last):
    from .levels import blocks
    small, pieces = 0.0, 0
    for a, b in blocks([t for t in sm.no_run if first < t <= last]):
        ts = sm.stamps[sm.stamps.index(a):sm.stamps.index(b) + 1]
        af = sum(sm.no_run[t] for t in ts)
        if af < sm.s.no_run_af:
            small, pieces = small + af, pieces + 1
            continue
        notes = [v for v in sm.visits if v.remark and v.event == "NOTE" and a - QUARTER <= v.when <= b]
        prior = [run for x, y, run in sm.spells if y <= a and a - y <= dt.timedelta(minutes=30)]
        sm.exc.add(sm.n, a - QUARTER, b,
                   f"{rounded(af):.2f} AF went down the lateral with no run open."
                   + (f" It followed {prior[-1].order} ({prior[-1].name})." if prior else "")
                   + (" Gate log: " + "; ".join(f"\"{v.remark}\"" for v in notes) + "." if notes else ""),
                   "Not charged to anybody (Rules 7.8). It is in the Daily sheet.", "Bobby")
    sm.small_water, sm.small_pieces = small, pieces


def report_small_water(stations, s, exc):
    """Short drains after gates close: one line for the lot, so the Exceptions list stays readable."""
    bits = [(n, sm.small_water) for n, sm in sorted(stations.items()) if rounded(sm.small_water) > 0]
    if bits:
        exc.add("all", None, None,
                f"{rounded(sum(b for _, b in bits)):.2f} AF in all ran past with no run open in "
                f"{sum(sm.small_pieces for sm in stations.values())} short spells of less than {s.no_run_af:g} AF, mostly "
                "ditches draining after a gate closes. By station: " + ", ".join(f"{n}: {b:.2f}" for n, b in bits) + ".",
                "Not charged to anybody (Rules 7.8). It is in the Daily sheet.", "Bobby: for information")


def report_dry_runs(sm, first, last):
    """The gate log says open, the logger says dry."""
    for a, b, run in sm.spells:
        dry = [t for t in sm.stamps if a + 2 * QUARTER < t <= b and first < t <= last and sm.r[t].ok
               and sm.r[t].ha < sm.s.min_head]
        if len(dry) >= 4:
            sm.exc.add(sm.n, dry[0] - QUARTER, dry[-1],
                       f"{run.order} ({run.name}) is open in the gate log but the logger shows the lateral dry for "
                       f"{len(dry) / 4:g} hours of it.",
                       "Went by the gate log for the hours (Rules 7.2) and the logger for the water.",
                       "Front desk: check the ON and OFF times against the paper book, then run again", True)


def bill(run, s):
    """Rules 7.3 to 7.6. Comparisons use the rounded volumes."""
    run.ordered_af = rounded(run.rate / s.mi_per_cfs * run.hours * CFS_HOURS_TO_AF)
    run.delivered_af = rounded(run.af)
    run.avg_mi = run.af / CFS_HOURS_TO_AF / run.hours * s.mi_per_cfs
    run.percent = 100 * (run.delivered_af - run.ordered_af) / run.ordered_af if run.ordered_af else 0.0
    if run.est_hours > s.estimated_run / 100 * run.hours + 1e-9:
        run.billed_on, run.billed_af = "ESTIMATE", min(run.delivered_af, run.ordered_af)
    elif abs(run.delivered_af - run.ordered_af) <= s.order_band / 100 * run.ordered_af + 1e-9:
        run.billed_on, run.billed_af = "ORDER", run.ordered_af
    else:
        run.billed_on, run.billed_af = "DELIVERED", run.delivered_af


SOURCES = {"logger": "a straight line between good readings", "gauge": "the zanjeros' painted gauge readings",
           "held": "the last good level until the gate was moved", "order": "the ordered rate, which is not a measurement",
           "current meter": "the zanjeros' current meter readings", "table end": "the last row of the flume table",
           "by hand": "a flow entered by hand in the settings", "closed": "no flow"}


def explain(run, s):
    """What Yolanda can say at the counter."""
    d, o = run.delivered_af, run.ordered_af
    text = f"Ordered {run.rate:g} miner's inches for {run.hours:.4g} hours is {o:.2f} AF. "
    way = "more" if d > o else "less"
    if run.billed_on == "ESTIMATE":
        text += (f"No valid measurement for {run.est_hours:.4g} of the hours ({100 * run.est_hours / run.hours:.0f}%), so this "
                 "is an estimated delivery. Those hours come from "
                 + " and ".join(SOURCES[k] for k in sorted(run.why, key=lambda k: -run.why[k])) +
                 f". Estimate {d:.2f} AF. Billed the smaller of the two (Rules 7.5). The statement must say estimated.")
    elif run.billed_on == "ORDER":
        text += (f"The station measured {d:.2f} AF, " + ("the same" if d == o else f"{abs(run.percent):.1f}% {way}")
                 + f". That is within {s.order_band:g}%, so the order is billed (Rules 7.4).")
    else:
        text += (f"The station measured {d:.2f} AF, {abs(run.percent):.1f}% {way}. That is outside {s.order_band:g}%, so the "
                 "water delivered is billed (Rules 7.4).")
    if run.billed_on != "ESTIMATE" and run.est_hours:
        text += (f" {run.est_hours:.3g} hours had no reading and were filled in from "
                 + " and ".join(SOURCES[k] for k in run.why) + f", under the {s.estimated_run:g}% limit.")
    if run.fixed_hours:
        text += f" {run.fixed_hours:.4g} hours were corrected: {' and '.join(run.fixed)}."
    return text


KEEP = ["work_order", "account", "hours", "ordered_af", "delivered_af", "hours_estimated", "billed_af", "billed_on"]


def posted_row(r):
    return dict(work_order=r.order, account=str(r.account), hours=f"{r.hours:.2f}", ordered_af=f"{r.ordered_af:.2f}",

… (the rest is in the original file)
```

## delivery\_program/pbid/common.py

[Open the file](output/delivery_program/pbid/common.py) · Python code, 7 KB

```
"""Settings, small helpers and the exceptions list."""
import configparser
import csv
import datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HOME = Path(__file__).resolve().parent.parent
SETTINGS = HOME / "settings"
POSTED = HOME / "posted"
QUARTER = dt.timedelta(minutes=15)
CFS_HOURS_TO_AF = 3600 / 43560
MEASURED, CORRECTED, ESTIMATED = "MEASURED", "CORRECTED", "ESTIMATED"


class Stop(Exception):
    """Something the person running the program has to put right. Plain English."""


def rounded(x, places=2):
    """Round half up, the way people do it (Python on its own rounds half to even)."""
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(round(x, 9))).quantize(q, rounding=ROUND_HALF_UP))


def parse_when(text, what):
    text = str(text).strip()
    for f in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%m/%d/%Y %H:%M", "%m/%d/%Y",
              "%m/%d/%y %H:%M", "%m/%d/%y"):
        try:
            return dt.datetime.strptime(text, f)
        except ValueError:
            pass
    raise Stop(f"{what}: cannot read the date '{text}'. Write it like 2026-08-14 06:00.")


def read_csv(path):
    if not path.exists():
        raise Stop(f"The settings file {path} is missing. Restore it from the copy IT keeps.")
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{(k or "").strip(): (v or "").strip() for k, v in r.items() if k is not None}
                for r in csv.DictReader(f)
                if any((v or "").strip() for v in r.values() if isinstance(v, str))]


class Station:
    """One station's description, from a given date on."""

    def __init__(self, row):
        what = f"settings/stations.csv, station {row['station']}"
        self.number = int(row["station"])
        self.lateral = row["lateral"]
        self.start = parse_when(row["from_date"], what)
        self.width = float(row["throat_ft"])
        self.depth_a = float(row["ha_sensor_below_crest_ft"])
        self.has_hb = row["has_hb"].lower().startswith("y")
        self.depth_b = float(row["hb_sensor_below_crest_ft"]) if self.has_hb else 0.0


class Settings:
    def __init__(self):
        c = configparser.ConfigParser(interpolation=None)
        if not c.read(SETTINGS / "settings.ini", encoding="utf-8-sig"):
            raise Stop(f"The settings file {SETTINGS / 'settings.ini'} is missing.")
        self.c = c
        n = lambda s, k: float(c[s][k])
        try:
            self.order_band = n("billing rules", "order_band_percent")
            self.estimated_run = n("billing rules", "estimated_run_percent")
            self.mi_per_cfs = n("units", "miners_inches_per_cfs")
            self.utc = dt.timedelta(hours=n("units", "hours_behind_utc"))
            self.min_head = n("flume", "minimum_head_ft")
            k = "checks"
            self.gauge_tol = n(k, "gauge_tolerance_ft")
            self.gauge_ok = n(k, "gauge_agrees_ft")
            self.gauge_visits = int(n(k, "gauge_visits_needed"))
            self.steady = n(k, "steady_water_ft")
            self.after_on = dt.timedelta(minutes=n(k, "minutes_after_on"))
            self.clock_tol = n(k, "clock_tolerance_minutes")
            self.stuck = int(n(k, "stuck_quarter_hours"))
            self.no_run_af = n(k, "no_run_water_af")
            self.hours_off = n(k, "hours_off_percent")
            self.big_diff = n(k, "big_difference_percent")
            words = lambda k: [w.strip().lower() for w in c["gate log words"][k].split(",") if w.strip()]
            self.moved_words = words("gate_moved")
            self.meter_words = words("current_meter")
            self.files = dict(c["input files"])
        except (KeyError, ValueError) as e:
            raise Stop(f"settings.ini has a line missing or a number that cannot be read: {e}")
        self.stations = {}
        for r in read_csv(SETTINGS / "stations.csv"):
            s = Station(r)
            self.stations.setdefault(s.number, []).append(s)
        for v in self.stations.values():
            v.sort(key=lambda s: s.start)
        self.submergence = sorted((float(r["hb_over_ha"]), float(r["share_of_free_flow"]))
                                  for r in read_csv(SETTINGS / "submergence.csv"))
        self.adjustments = []
        for r in read_csv(SETTINGS / "adjustments.csv"):
            what = r["what"].upper()
            if what not in ("HA_OFFSET", "HB_OFFSET", "FLOW_CFS", "NO_GAUGE_CHECK"):
                raise Stop(f"settings/adjustments.csv: '{r['what']}' is not one of HA_OFFSET, HB_OFFSET, "
                           "FLOW_CFS, NO_GAUGE_CHECK. See README.txt.")
            try:
                self.adjustments.append(dict(
                    station=int(r["station"]), start=parse_when(r["from"], "adjustments.csv"),
                    end=parse_when(r["to"], "adjustments.csv"), what=what,
                    value=float(r["value"] or 0), reason=r["reason"], by=r["asked_by"]))
            except ValueError:
                raise Stop(f"settings/adjustments.csv: cannot read a number in the line for station {r['station']}.")

    def station(self, number, when):
        best = self.stations[number][0]
        for s in self.stations[number]:
            if s.start <= when:
                best = s
        return best

    def lateral(self, number):
        return self.stations[number][-1].lateral

    def rates(self, year):
        c = self.c["charges"]
        try:
            return float(c[f"base_rate_{year}"]), float(c[f"excess_rate_{year}"])
        except KeyError:
            raise Stop(f"There are no {year} water charges in settings.ini. Add base_rate_{year} and "
                       f"excess_rate_{year} under [charges], then run again.")

    def adjust(self, station, when, what):
        return [a for a in self.adjustments if a["station"] == station and a["what"] == what
                and a["start"] < when <= a["end"]]


class Exceptions:
    """The list Bobby works through. urgent=True goes to the top."""

    def __init__(self):
        self.rows = []

    def add(self, station, start, end, found, did, who, urgent=False):
        self.rows.append(dict(station=station, start=start, end=end, found=found, did=did,
                              who=who, urgent=urgent))

    def in_month(self, first, last):
        far = dt.datetime(1900, 1, 1)
        keep = [r for r in self.rows
                if (r["start"] is None or r["start"] < last) and (r["end"] is None or r["end"] > first)]
        return sorted(keep, key=lambda r: (not r["urgent"], str(r["station"]) if r["station"] else "~",
                                           r["start"] or far))


def hm(t):
    return f"{t:%b} {t.day} {t:%H:%M}"
```

## delivery\_program/pbid/levels.py

[Open the file](output/delivery_program/pbid/levels.py) · Python code, 25 KB

```
"""From levels as sent to levels used and flow. Decides MEASURED, CORRECTED or ESTIMATED."""
import bisect
import datetime as dt

from .common import CORRECTED, ESTIMATED, MEASURED, QUARTER, hm, rounded
from .radio import GOOD, NO_READING, OUT_OF_RANGE, QUALITY, REPEAT, Reading

HALF = QUARTER / 2


def free_flow(width, ha):
    """Parshall rating, report CBH-26-014 section 3."""
    return 4 * width * ha ** (1.522 * width ** 0.026)


def share(settings, ratio):
    """Share of free flow at a submergence, Table 3, straight line between rows."""
    t = settings.submergence
    if ratio <= t[0][0]:
        return t[0][1]
    for (r1, s1), (r2, s2) in zip(t, t[1:]):
        if ratio <= r2:
            return s1 + (s2 - s1) * (ratio - r1) / (r2 - r1)
    return t[-1][1]


def line(points, t):
    """Straight line through [(time, value)], level beyond either end."""
    if t <= points[0][0]:
        return points[0][1]
    if t >= points[-1][0]:
        return points[-1][1]
    i = bisect.bisect_right([p[0] for p in points], t)
    (t1, v1), (t2, v2) = points[i - 1], points[i]
    return v1 if t2 == t1 else v1 + (v2 - v1) * ((t - t1) / (t2 - t1))


def ceil_quarter(t):
    base = t.replace(minute=t.minute // 15 * 15, second=0, microsecond=0)
    return base if base == t else base + QUARTER


def blocks(stamps):
    """Group quarter hours that follow one another: [(first, last), ...]."""
    out = []
    for t in sorted(stamps):
        if out and t - out[-1][1] == QUARTER:
            out[-1][1] = t
        else:
            out.append([t, t])
    return [tuple(b) for b in out]


def span(a, b):
    return f"{(b - a + QUARTER).total_seconds() / 3600:g} hours"


class StationMonth:
    """All the work for one station."""

    def __init__(self, number, readings, runs, visits, settings, exc, start, end):
        self.n, self.s, self.exc = number, settings, exc
        self.spells = sorted((a, b, r) for r in runs if r.station == number for a, b in r.spells)
        self.visits = sorted((v for v in visits if v.station == number), key=lambda v: v.when)
        self.r = {}
        t = ceil_quarter(start)
        while t <= end:
            self.r[t] = readings.get(t) or Reading(t)
            t += QUARTER
        self.stamps = list(self.r)
        self.first_levels()
        self.find_stuck()
        self.gauge_times()
        self.follow_gauge()
        self.fill_gaps()
        self.work_out_flow()

    # ---- step 1: level over the crest ------------------------------------------------
    def first_levels(self):
        for t, r in self.r.items():
            st = self.s.station(self.n, t)
            r.source = "logger"
            r.ok = r.qa == GOOD
            r.okb = r.qb == GOOD
            r.status = MEASURED
            if r.ok:
                r.ha = r.raw_a - (0 if r.keyed else st.depth_a)
            if r.okb and st.has_hb:
                r.hb = r.raw_b - (0 if r.keyed else st.depth_b)
            if r.retimed and (r.ok or r.okb):
                r.status = CORRECTED
                r.reasons.append("Logger clock was wrong; time taken from the receiver's clock")
            for what, attr in (("HA_OFFSET", "ha"), ("HB_OFFSET", "hb")):
                for a in self.s.adjust(self.n, t, what):
                    if getattr(r, attr) is not None:
                        setattr(r, attr, getattr(r, attr) + a["value"])
                        r.status = CORRECTED
                        r.reasons.append(f"{attr.title()} moved {a['value']:+.3f} ft: {a['reason']} ({a['by']})")
        for a in self.s.adjustments:
            if a["station"] == self.n:
                self.exc.add(self.n, a["start"], a["end"],
                             f"An adjustment is in settings/adjustments.csv: {a['what']} {a['value']:g}. {a['reason']}",
                             "Applied it.", f"For information (asked for by {a['by']})")

    # ---- step 2: a sensor that never moves -------------------------------------------
    def find_stuck(self):
        same = []
        for t in self.stamps + [None]:
            r = self.r[t] if t else None
            if r and r.ok and r.ha >= self.s.min_head and (not same or self.r[same[-1]].na == r.na) and \
                    (not same or t - same[-1] == QUARTER):
                same.append(t)
                continue
            if len(same) >= self.s.stuck:
                for q in same[1:]:
                    self.r[q].ok = False
                    self.r[q].reasons = ["Logger sent the same level without any change; sensor taken as stuck"]
                self.exc.add(self.n, same[0] - QUARTER, same[-1],
                             f"The level did not move by a thousandth of a foot for {span(same[0], same[-1])}.",
                             "Took the sensor as stuck and estimated those hours.", "Bobby: check the sensor", True)
            same = [t] if r and r.ok and r.ha >= self.s.min_head else []

    # ---- step 3: painted gauge against logger ----------------------------------------
    def gauge_times(self):
        """Which quarter hour each gauge reading belongs to."""
        for v in self.visits:
            if v.gauge is None or v.event == "NOTE":
                v.at = None
                continue
            when = v.when + (self.s.after_on if v.event == "ON" else dt.timedelta())
            v.read_at = when
            v.at = ceil_quarter(when)
            if v.event == "OFF" and v.at != when:
                v.at -= QUARTER

    def compare(self):
        """[(visit, difference)] for visits where a fair comparison can be made."""
        out, bouncing = [], []
        for v in self.visits:
            if v.at is None or v.at not in self.r or not self.r[v.at].ok or \
                    self.s.adjust(self.n, v.at, "NO_GAUGE_CHECK"):
                continue
            near = [v.at - QUARTER, v.at, v.at + QUARTER]
            near = near[1:] if v.event == "ON" else near[:2] if v.event == "OFF" else near
            level = [self.r[t].ha for t in near if t in self.r and self.r[t].ok]
            if max(level) - min(level) > self.s.steady:
                bouncing.append(v)
            else:
                out.append((v, self.r[v.at].ha - v.gauge))
        return out, bouncing

    def follow_gauge(self):
        seen, bouncing = self.compare()
        if bouncing:
            for group in self.by_spell(bouncing):
                a, b, run, _ = group[0]
                self.exc.add(self.n, a, b,
                             f"The level was jumping about during {run.order}; the painted gauge "
                             f"({', '.join(f'{v.gauge:.2f}' for _, _, _, v in group)}) and the logger catch it at different "
                             "moments." + "".join(f" Gate log: \"{v.remark}\"." for v in self.visits if v.order == run.order
                                                  and v.event == "ON" and v.remark),
                             "Worked the flow out every quarter hour and added it up. Did not move the logger to those "
                             "gauge readings.", "Bobby: for information. An average gauge reading cannot be used for this run")
        tol, n = self.s.gauge_tol, len(seen)
        i, used = 0, set()
        while i < n:
            if abs(seen[i][1]) <= tol:
                i += 1
                continue
            sign = 1 if seen[i][1] > 0 else -1
            j = i
            while j + 1 < n and seen[j + 1][1] * sign > self.s.gauge_ok:
                j += 1
            bad = [k for k in range(i, j + 1) if seen[k][1] * sign > tol]
            if len(bad) >= self.s.gauge_visits:
                k = i
                while k > 0 and k - 1 not in used and seen[k - 1][1] * sign > self.s.gauge_ok:
                    k -= 1
                used.update(range(k, j + 1))
                self.correct(seen, k, j)
            else:
                v, d = seen[i]
                self.exc.add(self.n, v.when, v.when,

… (the rest is in the original file)
```

## delivery\_program/pbid/office.py

[Open the file](output/delivery_program/pbid/office.py) · Python code, 17 KB

```
"""Read the gate log, the orders and the account list, and build the runs."""
import csv
import datetime as dt
import re

import openpyxl

from .common import SETTINGS, Stop, hm, parse_when, read_csv

DAY = dt.timedelta(days=1)


class Visit:
    """One line of the gate log."""
    def __init__(self, **k):
        self.__dict__.update(k)


class Run:
    """One delivery. spells = [(opened, closed), ...]; nearly always just one."""
    def __init__(self, order, spells):
        self.__dict__.update(order)
        self.spells = spells
        self.notes = []

    on = property(lambda s: s.spells[0][0])
    off = property(lambda s: s.spells[-1][1])
    hours = property(lambda s: sum((b - a).total_seconds() for a, b in s.spells) / 3600)


def open_book(path):
    try:
        return openpyxl.load_workbook(path, data_only=True)
    except PermissionError:
        raise Stop(f"{path.name} is open in Excel. Close it and run again.")
    except Exception as e:
        raise Stop(f"Cannot open {path.name} as an Excel file ({e}).")


def table(ws, must_have):
    """Rows under the heading row that holds all of must_have, as dicts with lower-case keys."""
    rows = list(ws.iter_rows(values_only=True))
    for i, r in enumerate(rows):
        heads = [str(c).strip().lower() if c is not None else "" for c in r]
        if all(any(h.startswith(m) for h in heads) for m in must_have):
            return [(i + 2 + k, dict(zip(heads, row))) for k, row in enumerate(rows[i + 1:])
                    if any(c not in (None, "") for c in row)]
    return None


def pick(row, start):
    for k, v in row.items():
        if k.startswith(start):
            return v
    return None


def read_time(value, where):
    """0600, 600, 6:00, 06:00, an Excel time, or a number. Returns hours and minutes as a timedelta."""
    if isinstance(value, dt.datetime):
        value = value.time()
    if isinstance(value, dt.time):
        return dt.timedelta(hours=value.hour, minutes=value.minute)
    if isinstance(value, float):
        if 0 < value < 1:
            return dt.timedelta(minutes=round(value * 1440))
        value = int(value)
    text = re.sub(r"[^\d]", "", ":".join(str(value).split(":")[:2]))
    if text and len(text) <= 4:
        h, m = int(text.zfill(4)[:2]), int(text.zfill(4)[2:])
        if h <= 24 and m < 60:
            return dt.timedelta(hours=h, minutes=m)
    raise Stop(f"{where}: cannot read the time '{value}'. Fix it in the gate log and run again.")


def read_gate_log(paths, settings, exc):
    visits, seen = [], set()
    for path in paths:
        found = False
        for ws in open_book(path):
            t = table(ws, ("date", "time", "sta", "event"))
            if t is None:
                continue
            found = True
            for n, r in t:
                where = f"{path.name}, row {n}"
                day, sta = pick(r, "date"), pick(r, "sta")
                if day in (None, "") or sta in (None, ""):
                    continue
                day = day if isinstance(day, dt.datetime) else (
                    dt.datetime.combine(day, dt.time()) if isinstance(day, dt.date) else parse_when(day, where))
                digits = re.search(r"\d+", str(sta))
                number = int(digits[0]) if digits else None
                if number not in settings.stations:
                    raise Stop(f"{where}: station '{sta}' is not one of ours. Fix it and run again.")
                gauge = pick(r, "staff")
                try:
                    gauge = None if gauge in (None, "") else float(gauge)
                except ValueError:
                    raise Stop(f"{where}: cannot read the gauge reading '{gauge}'.")
                v = Visit(when=day.replace(hour=0, minute=0, second=0) + read_time(pick(r, "time"), where),
                          station=number, event=str(pick(r, "event") or "").strip().upper(),
                          order=str(pick(r, "wo") or "").strip(), gauge=gauge, by=pick(r, "by") or "",
                          remark=str(pick(r, "remarks") or "").strip(), row=n, file=path.name, at=None)
                key = (v.when, v.station, v.event, v.order, v.gauge, v.remark)
                if key not in seen:
                    seen.add(key)
                    visits.append(v)
        if not found:
            raise Stop(f"{path.name} has no sheet with the headings Date, Time, Sta, Event. Is it the gate log?")
    for v in visits:
        low = v.remark.lower()
        v.moved = any(w in low for w in settings.moved_words)
        v.meter = None
        if any(w in low for w in settings.meter_words):
            m = re.search(r"(\d+(?:\.\d+)?)\s*cfs", low)
            v.meter = float(m[1]) if m else None
    fixes = {}
    for r in read_csv(SETTINGS / "gate_log_fixes.csv"):
        fixes[(r["work_order"], r["event"].upper())] = (parse_when(r["correct_time"], "gate_log_fixes.csv"), r)
    for v in visits:
        fix = fixes.get((v.order, v.event))
        if fix and fix[0] != v.when:
            exc.add(v.station, min(v.when, fix[0]), max(v.when, fix[0]),
                    f"{v.order} {v.event} is {hm(v.when)} in the gate log.",
                    f"Used {hm(fix[0])} from settings/gate_log_fixes.csv: {fix[1]['reason']} ({fix[1]['asked_by']}).",
                    "Yolanda: for information")
            v.when = fix[0]
    return visits


def read_orders(paths, settings, exc):
    """The last revision of every work order."""
    best = {}
    numbers = {s[-1].lateral.lower(): n for n, s in settings.stations.items()}
    for path in paths:
        with open(path, newline="", encoding="utf-8-sig") as f:
            for n, r in enumerate(csv.DictReader(f), 2):
                r = {(k or "").strip(): (v or "").strip() for k, v in r.items() if isinstance(v, str)}
                where = f"{path.name}, row {n}"
                try:
                    o = dict(order=r["wo_no"], rev=int(r["rev"] or 0), account=int(float(r["acct_no"])),
                             name=r["acct_name"], lateral=r["lateral"], planned=parse_when(r["start"], where),
                             asked_hours=float(r["req_hours"]), rate=float(r["rate_mi"]),
                             state=r["status"].upper(), note=r.get("note", ""))
                except KeyError as e:
                    raise Stop(f"{path.name} has no column {e}. Export the orders again with the usual columns.")
                except ValueError:
                    raise Stop(f"{where}: a number is missing or cannot be read.")
                o["station"] = numbers.get(o["lateral"].lower())
                if o["station"] is None:
                    raise Stop(f"{where}: '{o['lateral']}' is not one of our laterals.")
                if o["order"] not in best or o["rev"] >= best[o["order"]]["rev"]:
                    best[o["order"]] = o
    return best


def read_accounts(paths, year, month, exc):
    """{account: (name, base allotment)}. The allotment column has to be the month's own."""
    name = dt.date(year, month, 1).strftime("%B").lower()
    mine = [p for p in paths if str(year) in p.name] or paths
    accounts, used = {}, None
    for path in mine:
        for ws in open_book(path):
            t = table(ws, ("acct", "name"))
            if not t:
                continue
            heads = [h for h in t[0][1] if "base allotment" in h]
            right = [h for h in heads if name in h]
            plain = [h for h in heads if not any(
                dt.date(2000, k, 1).strftime("%B").lower() in h for k in range(1, 13))]
            column = (right or plain or heads or [None])[0]
            if column is None:
                raise Stop(f"{path.name} has no base allotment column.")
            used = column
            if not right and not plain:
                exc.add("office", None, None,
                        f"The account list has no base allotment for {name.title()}. Its column is headed '{column}'.",

… (the rest is in the original file)
```

## delivery\_program/pbid/output.py

[Open the file](output/delivery_program/pbid/output.py) · Python code, 9 KB

```
"""Write the workbook and the readings file."""
import csv
import datetime as dt

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from .common import CFS_HOURS_TO_AF, CORRECTED, ESTIMATED, MEASURED, QUARTER, Stop, rounded
from .radio import QUALITY

HEAD = PatternFill("solid", fgColor="1F4E5F")
AMBER = PatternFill("solid", fgColor="FFF2CC")
GREY = PatternFill("solid", fgColor="EDEDED")
THIN = Side(style="thin", color="BFBFBF")
WHEN, DAY = "mm/dd/yyyy hh:mm", "mm/dd/yyyy"


def sheet(wb, title, heads, widths, formats, landscape=True):
    ws = wb.create_sheet(title)
    ws.append(heads)
    for i, (w, _) in enumerate(zip(widths, heads), 1):
        ws.column_dimensions[get_column_letter(i)].width = w
        c = ws.cell(1, i)
        c.fill, c.font = HEAD, Font(name="Calibri", bold=True, color="FFFFFF")
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    ws.row_dimensions[1].height = 62 if title == "Runs" else 34
    ws.freeze_panes = "A2"
    ws.formats = formats
    p = ws.page_setup
    p.orientation, p.paperSize, p.fitToWidth, p.fitToHeight = "landscape", 1, 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.print_title_rows = "1:1"
    ws.oddFooter.center.text = title + "  page &P of &N"
    return ws


def dress(ws, row, wrap=(), fill=None, bold=False, lines=1):
    for i, f in enumerate(ws.formats, 1):
        c = ws.cell(row, i)
        if f:
            c.number_format = f
        c.alignment = Alignment(wrap_text=i in wrap, vertical="top",
                                horizontal="center" if f in (WHEN, DAY) else "left" if i in wrap or f == "@" else None,
                                indent=1 if (i in wrap or f == "@") and i > 1 else 0)
        c.border = Border(bottom=THIN)
        if fill:
            c.fill = fill
        if bold:
            c.font = Font(name="Calibri", bold=True)
    if lines > 1:
        ws.row_dimensions[row].height = 15 * lines


def lines_needed(pairs):
    """Rows of text each wrapped cell needs: [(text, column width)]."""
    return max(1, *(sum(-(-len(p) // max(1, int(w * 0.95))) or 1 for p in str(t or "").split("\n")) for t, w in pairs))


def workbook(path, runs, accounts, stations, exc_rows, settings, first, last, allotment_heading):
    wb = Workbook()
    wb.remove(wb.active)

    ws = sheet(wb, "Runs",
               ["Work order", "Account", "Name", "Lateral", "On", "Off", "Hours", "Ordered rate (miner's inches)",
                "Average delivered rate (miner's inches)", "Ordered AF", "Delivered AF", "Percent difference",
                "Hours estimated", "Billed AF", "Billed on", "How the number was reached"],
               [10, 9, 36, 11, 17, 17, 7.5, 12, 13, 9.5, 10, 11, 10.5, 9, 13, 84],
               ["@", "0", "@", "@", WHEN, WHEN, "0.00", "0", "0", "0.00", "0.00", '+0.0"%";-0.0"%";0.0"%"', "0.00", "0.00", "@", "@"])
    for r in runs:
        text = r.explanation
        ws.append([r.order, r.account, r.name, r.lateral, r.on, r.off, round(r.hours, 4), r.rate, rounded(r.avg_mi, 1),
                   r.ordered_af, r.delivered_af, rounded(r.percent, 1), rounded(r.est_hours), r.billed_af, r.billed_on, text])
        dress(ws, ws.max_row, (16,), AMBER if r.billed_on == "ESTIMATE" else None, lines=lines_needed([(text, 84)]))
    if runs:
        ws.auto_filter.ref = f"A1:P{ws.max_row}"
    ws.freeze_panes = "B2"

    ws = sheet(wb, "Accounts", ["Account", "Name", "Runs", "Billed AF", "Base AF", "Excess AF", "Charge",
                                "The statement must say"],
               [10, 38, 8, 12, 12, 12, 14, 52], ["0", "@", "0", "0.00", "0.00", "0.00", '"$"#,##0.00', "@"])
    for a in accounts:
        note = ("Run " + ", ".join(a["estimated"]) + (" was an estimated delivery" if len(a["estimated"]) == 1 else
                " were estimated deliveries") + " (Rules 7.5)") if a["estimated"] else ""
        ws.append([a["account"], a["name"], a["runs"], a["af"], a["base"], a["excess"], a["charge"], note])
        dress(ws, ws.max_row, (8,), AMBER if note else None, lines=lines_needed([(note, 52)]))
    ws.append(["TOTAL", None, sum(a["runs"] for a in accounts), rounded(sum(a["af"] for a in accounts)), None,
               rounded(sum(a["excess"] for a in accounts)), rounded(sum(a["charge"] for a in accounts))])
    dress(ws, ws.max_row, (), GREY, True)
    ws["E1"] = f"Base AF ({allotment_heading})" if first.strftime("%B").lower() not in allotment_heading.lower() else "Base AF"

    numbers = sorted(stations)
    ws = sheet(wb, "Daily", ["Day"] + [settings.lateral(n) + " AF" for n in numbers] + ["All laterals AF", "Of that, estimated AF"],
               [44] + [12] * len(numbers) + [12, 13], [DAY] + ["0.00"] * (len(numbers) + 2))
    daily, kinds = {}, {k: {n: 0.0 for n in numbers} for k in
                        (MEASURED, CORRECTED, ESTIMATED, "order", "none", "all")}
    for n in numbers:
        sm = stations[n]
        for t in sm.stamps:
            if not first < t <= last:
                continue
            r = sm.r[t]
            af = r.flow * 0.25 * CFS_HOURS_TO_AF
            d = daily.setdefault((t - QUARTER).date(), {})
            d[n] = d.get(n, 0.0) + af
            if r.status == ESTIMATED:
                d["est"] = d.get("est", 0.0) + af
            kinds[r.status][n] += af
            kinds["all"][n] += af
            if r.from_order:
                kinds["order"][n] += af
            kinds["none"][n] += sm.no_run.get(t, 0.0)
    for day in sorted(daily):
        d = daily[day]
        ws.append([dt.datetime.combine(day, dt.time())] + [rounded(d[n]) for n in numbers]
                  + [rounded(sum(d[n] for n in numbers)), rounded(d.get("est", 0.0))])
        dress(ws, ws.max_row)
        ws.cell(ws.max_row, 1).alignment = Alignment(horizontal="left")
    def total(label, k, bold=False):
        v = kinds[k]
        ws.append([label] + [rounded(v[n]) for n in numbers] + [rounded(sum(v.values())), None])
        dress(ws, ws.max_row, (1,), GREY, bold)
    total("Month total", "all", True)
    ws.cell(ws.max_row, len(numbers) + 3, rounded(sum(kinds[ESTIMATED].values())))
    total("  of which MEASURED", MEASURED)
    total("  of which CORRECTED", CORRECTED)
    total("  of which ESTIMATED", ESTIMATED)
    total("  of the estimated, taken from an order", "order")
    total("Passed with no run open (in the total above)", "none")

    ws = sheet(wb, "Exceptions", ["Station", "From", "To", "What was found", "What the program did about it",
                                  "Who should look at it"],
               [9, 17, 17, 74, 62, 42], ["@", WHEN, WHEN, "@", "@", "@"])
    for e in exc_rows:
        a, b = e["start"] or first, e["end"] or last
        ws.append([str(e["station"]) if str(e["station"]).isdigit() is False else int(e["station"]), a, b, e["found"],
                   e["did"], e["who"]])
        dress(ws, ws.max_row, (4, 5, 6), AMBER if e["urgent"] else None,
              lines=lines_needed([(e["found"], 72), (e["did"], 60), (e["who"], 40)]))
        ws.cell(ws.max_row, 1).alignment = Alignment(horizontal="center", vertical="top")
    if exc_rows:
        ws.auto_filter.ref = f"A1:F{ws.max_row}"
    save(wb.save, path)
    return kinds


def save(write, path):
    try:
        write(path)
    except PermissionError:
        raise Stop(f"Cannot write {path}. If it is open in Excel, close it and run again.")


def readings_file(path, stations, first, last):
    def f3(x):
        return "" if x is None else f"{x:.3f}"

    def write(p):
        with open(p, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["station", "quarter_hour_end", "raw_ha_ft", "raw_hb_ft", "ha_used_ft", "hb_used_ft", "flow_cfs",

… (the rest is in the original file)
```

## delivery\_program/pbid/radio.py

[Open the file](output/delivery_program/pbid/radio.py) · Python code, 10 KB

```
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

… (the rest is in the original file)
```

## delivery\_program/posted/about\_this\_folder.txt

[Open the file](output/delivery_program/posted/about_this_folder.txt) · text, 1 KB

```
The program keeps one file here for each month that has been posted (run with --post).
Those files are what hold a billed number still. Do not edit or delete them.
To change a posted number, add a line to settings/posted_changes.csv and say why.
```

## delivery\_program/README.txt

[Open the file](output/delivery_program/README.txt) · text, 6 KB

```
DELIVERY PROGRAM - HOW TO RUN IT AND WHAT TO CHANGE
===================================================

EVERY MONTH
-----------
1. Make a folder for the month and put these in it. The names only have to
   start and end the way they do now.

     baselink_export_2026-08.log     radio file. Export it AFTER 2:00 a.m. on
                                     the 1st, from midnight on the 1st through
                                     2:00 a.m. on the 1st of the next month
     Zanjero_Gate_Log_August_2026.xlsx
     water_orders_2026-08.csv
     Accounts_2026.xlsx              needs a column headed
                                     "August base allotment (AF)"
     Station_Register.xlsx           only to check it against the settings

   If a run was still open at midnight on the last day of the month before, put
   that month's radio file, gate log and orders in the folder too. It does no
   harm to put them in every time. Nothing is billed twice: a run is billed in
   the month it ends.

2. Close any old copy of the workbook, then type, from this folder:

     python deliveries.py --month 2026-08 --in C:\water\2026-08 --out C:\water\2026-08\out

3. Read what it prints. Anything under LOOK AT THESE BEFORE MAILING is also
   yellow at the top of the Exceptions sheet. Fix the gate log or the list it
   names and run again, as many times as needed.

4. When the statements have been mailed, run the same line again with --post on
   the end. That locks the billed numbers for the month. After that the program
   keeps the posted number whatever else changes, and says so in Exceptions if
   the files would now give a different one.

It needs Python 3.11 or later with openpyxl. It does not use the internet.


WHAT TO CHANGE, AND WHERE (the settings folder; nobody needs to touch the program)
----------------------------------------------------------------------------------
settings.ini         Water charges, the 5 and 10 percent rules, limits for the
                     checks. Each January add that year's two charges.

stations.csv         Flume widths and sensor depths, with the date each took
                     effect. When something changes, ADD a line with the new
                     date. Do not change the old line, or old months will change.

adjustments.csv      When Bobby phones about a station. One line each:
                       station,from,to,what,value,reason,asked_by,entered_on
                       2,2026-08-10 06:00,2026-08-12 18:00,HA_OFFSET,-0.05,moved in well,B. Chapman,2026-08-12
                     "what" is one of
                       HA_OFFSET, HB_OFFSET  feet to add to the logger level
                       FLOW_CFS              use this flow for those hours
                                             (marked ESTIMATED)
                       NO_GAUGE_CHECK        ignore the painted gauge for those
                                             hours (value 0)
                     The painted gauge is still checked after an offset. If it
                     disagrees with your offset, the gauge wins.

gate_log_fixes.csv   A gate time that is wrong and cannot be fixed in the log:
                       work_order,event,correct_time,reason,asked_by,entered_on
                       26-4300,OFF,2026-08-14 06:00,book says the 14th,G. Kennedy,2026-09-02

posted_changes.csv   To let a posted number change:
                       month,work_order,reason,approved_by,approved_on

submergence.csv      The flume company's Table 3.


HOW IT DECIDES
--------------
Reading the radio file
  Lines that fail the check code are thrown out, then second copies. Each logger
  message is read by the rules for the version number inside it (owner's manual
  for 3.xx, bulletin TB-31 for 4.0x): order of readings, feet or millimetres,
  sensor depth keyed in or not, daylight time or not.
  Time comes from the logger's own clock, checked against the receiver. If the
  clock is more than 3 minutes off, every reading is moved by the difference.
  Arrival time is never used on its own, because messages held while the
  repeater is down arrive hours late.

MEASURED    The logger's own reading, turned into depth over the crest by
            Tessel's rules and our sensor depths.
CORRECTED   The logger was working but its clock, or its level, was shown to be
            wrong. A level is corrected when two steady painted gauge readings
            in a row differ from it by more than 0.02 ft. The difference is
            taken off, sliding from one visit to the next. Counts as a valid
            measurement.
ESTIMATED   No valid measurement. Filled from the first of these there is:
              1. a current meter reading in the gate log (flume under water)
              2. painted gauge readings in the gate log
              3. a straight line between good readings on either side
              4. the ordered rate, as the last resort, labelled as an order
            With no run open and nothing to go by: no flow.

Flow      4 x W x Ha^n, n = 1.522 x W^0.026, none below 0.10 ft, worked out
          every quarter hour. Cut by Table 3 where Hb is over 70% of Ha. Above
          95% the flume is not measuring, so the quarter hour is ESTIMATED.
Runs      From ON to OFF in the gate log. Last revision of the order. Rounded to
          0.01 AF, then Rules 7.4 (within 5%) and 7.5 (over 10% of the hours
          without a valid measurement) are applied to the rounded figures.
Miner's inches   40 to the cubic foot a second (Arizona).

A run that closes at exactly midnight on the 1st belongs to the new month, by
the date in the gate log. A quarter hour that ends at midnight belongs to the
day before.


THE READINGS FILE
-----------------
raw_ha_ft, raw_hb_ft    the level as sent, put in feet, nothing taken off
ha_used_ft, hb_used_ft  depth over the crest that the flow was worked out from
sent_a, sent_b, sent_unit   the number exactly as sent, and its unit
radio_file, radio_line      the line of the radio file it came from


IF IT STOPS
-----------
It says why in one line. If it says something is in a shape it has not met, it
leaves program_error.txt in the output folder; send that to IT with the input
files. "python -m unittest discover tests", run from this folder, checks the
program against Tessel's printed examples and the flume company's table.
```

## delivery\_program/settings/adjustments.csv

[Open the file](output/delivery_program/settings/adjustments.csv) · CSV table, 1 KB

| station | from | to | what | value | reason | asked\_by | entered\_on |
|---|---|---|---|---|---|---|---|

## delivery\_program/settings/gate\_log\_fixes.csv

[Open the file](output/delivery_program/settings/gate_log_fixes.csv) · CSV table, 1 KB

| work\_order | event | correct\_time | reason | asked\_by | entered\_on |
|---|---|---|---|---|---|

## delivery\_program/settings/posted\_changes.csv

[Open the file](output/delivery_program/settings/posted_changes.csv) · CSV table, 1 KB

| month | work\_order | reason | approved\_by | approved\_on |
|---|---|---|---|---|

## delivery\_program/settings/settings.ini

[Open the file](output/delivery_program/settings/settings.ini) · INI file, 3 KB

```
; ---------------------------------------------------------------------------
; Delivery program settings. Open with Notepad. Lines that start with ; are notes.
; Change a number here and the next run uses it. Nothing in the program itself
; needs to be touched. Tell Yolanda before changing anything after bills are posted.
; ---------------------------------------------------------------------------

[charges]
; Rules 7.7. One pair of lines for each year, dollars an acre-foot.
; ADD A PAIR EACH JANUARY when the Board sets the rates.
base_rate_2026   = 34.50
excess_rate_2026 = 58.00

[billing rules]
; Rules 7.4: bill the order when delivered is within this many percent of it.
order_band_percent = 5
; Rules 7.5: more than this percent of the hours without a valid measurement
; makes the run an estimated delivery.
estimated_run_percent = 10

[units]
; Arizona miner's inch: 40 to the cubic foot a second. (California uses 50.)
; Checked against the July 2026 gate log: orders and gauges agree at 40, not 50.
miners_inches_per_cfs = 40
; Phoenix is 7 hours behind the receiver's clock all year. No daylight time.
hours_behind_utc = 7

[flume]
; Flume report CBH-26-014, section 3: below this depth (ft) the flow is taken as zero.
minimum_head_ft = 0.10

[checks]
; Painted gauge against logger. A difference bigger than this (ft) counts as a
; disagreement; this many steady visits in a row make the program follow the gauge.
gauge_tolerance_ft = 0.02
gauge_agrees_ft = 0.01
gauge_visits_needed = 2
; If the level moved more than this (ft) within half an hour of the visit, the
; gauge and the quarter-hour average cannot be compared fairly.
steady_water_ft = 0.05
; An ON gauge reading is taken about this long after opening (gate log heading).
minutes_after_on = 30
; Logger clock further off than this is re-timed from the receiver's clock.
clock_tolerance_minutes = 3
; The same level, to the thousandth, this many quarter hours running while water
; is flowing means the sensor is stuck.
stuck_quarter_hours = 16
; Water with no run open: amounts this big (AF) get their own line in Exceptions.
no_run_water_af = 0.10
; Run hours further than this from the hours ordered are listed.
hours_off_percent = 25
; Delivered further than this from ordered is listed for Bobby.
big_difference_percent = 10

[gate log words]
; A gauge reading whose remark has one of these words means the gate was moved
; at that visit. Separate with commas.
gate_moved = cut back, cut down, turned down, turned up, opened up, raised gate, lowered gate, throttled
; A remark with these words and a number followed by "cfs" is a measured flow.
current_meter = current meter

[input files]
; Names the program looks for in the input folder. * stands for anything.
radio    = baselink_export_*.log
gate_log = *Gate_Log*.xlsx
orders   = water_orders_*.csv
accounts = Accounts_*.xlsx
register = Station_Register*.xlsx
```

## delivery\_program/settings/stations.csv

[Open the file](output/delivery_program/settings/stations.csv) · CSV table, 1 KB

| station | lateral | from\_date | throat\_ft | ha\_sensor\_below\_crest\_ft | hb\_sensor\_below\_crest\_ft | has\_hb | source |
|---|---|---|---|---|---|---|---|
| 1 | Lateral 1 | 2022-01-01 | 2 | 0.15 |   | no | Register 10/14/2025; width checked CBH-26-014 |
| 2 | Lateral 2 | 2022-01-01 | 3 | 0.22 | 0.18 | yes | Register 10/14/2025; width checked CBH-26-014 |
| 3 | Lateral 3 | 2022-01-01 | 2 | 0.12 |   | no | Register 10/14/2025; width checked CBH-26-014 |
| 4 | Lateral 4 | 2022-01-01 | 4 | 0.20 | 0.17 | yes | Register 10/14/2025 (old concrete throat) |
| 4 | Lateral 4 | 2025-11-01 | 3 | 0.26 | 0.23 | yes | CBH-26-014 section 5: insert put in November 2025 (day not known), 3.00 ft throat, crest 0.06 ft higher. Sensors were not moved so each is 0.06 ft further below the crest |
| 5 | Lateral 5 | 2022-01-01 | 4 | 0.17 | 0.21 | yes | Register 10/14/2025; width checked CBH-26-014 |
| 6 | Lateral 6 | 2022-01-01 | 3 | 0.18 |   | no | Register 10/14/2025; width checked CBH-26-014 |
| 7 | Lateral 7 | 2022-01-01 | 2 | 0.14 |   | no | Register 10/14/2025; width checked CBH-26-014 |
| 8 | Lateral 8 | 2022-01-01 | 4 | 0.24 | 0.19 | yes | Register 10/14/2025; width checked CBH-26-014 |

## delivery\_program/settings/submergence.csv

[Open the file](output/delivery_program/settings/submergence.csv) · CSV table, 1 KB

| hb\_over\_ha | share\_of\_free\_flow |
|---|---|
| 0.70 | 1.000 |
| 0.75 | 0.985 |
| 0.80 | 0.960 |
| 0.85 | 0.920 |
| 0.90 | 0.855 |
| 0.93 | 0.800 |
| 0.95 | 0.745 |

## delivery\_program/tests/test\_known\_answers.py

[Open the file](output/delivery_program/tests/test_known_answers.py) · Python code, 3 KB

```
"""Checks against answers printed in the manuals, the flume report and the Rules.

Run from the program folder:  python -m unittest discover tests
"""
import datetime as dt
import sys
import types
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pbid import billing, levels, radio                       # noqa: E402
from pbid.common import Settings, rounded                     # noqa: E402

S = Settings()
OLD = ":12318L40722060808091De??}@@B///@Mg@O?@O}@Oz@O|*503E"
NEW = ":12402L01825042214242Ah@PQ@PP`PP`PP@PT@PVp@@W??O?|@@@@IZ@I]@I[@I^p@@@IV*22B2"


class Tessel(unittest.TestCase):
    def test_check_code(self):
        self.assertEqual(radio.check_code("123456789"), 0x29B1)
        self.assertEqual(radio.decode(OLD.replace("@Mg", "@Mh"))[1], "check code")

    def test_manual_example(self):
        f, bad = radio.decode(OLD)
        self.assertIsNone(bad)
        self.assertEqual((f.station, f.firmware, f.seq, f.volts), (12, 318, 407, 12.7))
        self.assertEqual([a[1] for a, _ in f.levels], [1020, 1018, 1021, 1023, 871, None, 2, -3])

    def test_bulletin_example(self):
        f, bad = radio.decode(NEW)
        self.assertIsNone(bad)
        self.assertTrue(f.keyed and not f.daylight and not f.metric and not f.unset)
        self.assertEqual([a for a, _ in f.levels],
                         [(0, 1041), (0, 1040), (2, 1040), (2, 1040), (0, 1044), (0, 1046), (3, None), (1, 32767)])
        self.assertEqual([b[1] for _, b in f.levels], [-4, 0, 602, 605, 603, 606, None, 598])


class Flume(unittest.TestCase):
    def test_table_2(self):
        for w, row in {2: (2.73, 8.00, 15.00), 3: (4.05, 12.00, 22.64), 4: (5.36, 16.00, 30.34)}.items():
            for ha, q in zip((0.5, 1.0, 1.5), row):
                self.assertAlmostEqual(levels.free_flow(w, ha), q, delta=0.006)

    def test_table_4_from_table_column(self):
        for w, ha, hb, q in [(2, .62, .21, 3.81), (3, 1.15, .66, 14.94), (3, 1.12, .63, 14.33), (4, 1.06, .62, 17.54),
                             (4, 1.04, .79, 16.68), (4, 1.00, .86, 14.51)]:
            self.assertAlmostEqual(levels.free_flow(w, ha) * levels.share(S, hb / ha), q, delta=0.011)


class Rules(unittest.TestCase):
    def run_of(self, af, rate=320, hours=30, est=0.0):
        r = types.SimpleNamespace(rate=rate, hours=hours, af=af, est_hours=est)
        billing.bill(r, S)
        return r

    def test_rule_7(self):
        self.assertEqual(self.run_of(20.22).ordered_af, 19.83)
        self.assertEqual((self.run_of(20.82).billed_on, self.run_of(20.82).billed_af), ("ORDER", 19.83))
        self.assertEqual((self.run_of(20.83).billed_on, self.run_of(20.83).billed_af), ("DELIVERED", 20.83))
        self.assertEqual(self.run_of(19.0, est=3.0).billed_on, "ORDER")          # exactly 10% is not more than 10%
        self.assertEqual((self.run_of(19.0, est=3.25).billed_on, self.run_of(19.0, est=3.25).billed_af), ("ESTIMATE", 19.0))
        self.assertEqual(self.run_of(25.0, est=5).billed_af, 19.83)

    def test_charge(self):
        runs = [types.SimpleNamespace(order="x", account=1, name="a", billed_af=80.0, billed_on="ORDER")]
        a = billing.charge_accounts(runs, {1: ("a", 70.8)}, (34.5, 58.0), None)[0]
        self.assertEqual((a["excess"], a["charge"]), (9.2, rounded(70.8 * 34.5 + 9.2 * 58)))

    def test_half_up(self):
        self.assertEqual((rounded(0.125), rounded(2.675), rounded(1.005)), (0.13, 2.68, 1.01))


if __name__ == "__main__":
    unittest.main()
```

## July\_2026/Deliveries\_2026-07.xlsx

[Open the file](output/July_2026/Deliveries_2026-07.xlsx) · Excel workbook, 28 KB

**Sheet: Runs**

| Work order | Account | Name | Lateral | On | Off | Hours | Ordered rate (miner's inches) | Average delivered rate (miner's inches) | Ordered AF | Delivered AF | Percent difference | Hours estimated | Billed AF | Billed on | How the number was reached |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-4110 | 1012 | Dobbins Road Farms LLC | Lateral 1 | 2026-07-01 06:00 | 2026-07-02 12:00 | 30 | 320 | 326.3 | 19.83 | 20.22 | 2 | 0 | 19.83 | ORDER | Ordered 320 miner's inches for 30 hours is 19.83 AF. The station measured 20.22 AF, 2.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4111 | 1208 | Vista del Laveen HOA | Lateral 3 | 2026-07-01 06:00 | 2026-07-02 | 18 | 240 | 244.7 | 8.93 | 9.1 | 1.9 | 0 | 8.93 | ORDER | Ordered 240 miner's inches for 18 hours is 8.93 AF. The station measured 9.10 AF, 1.9% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4113 | 1402 | Gila Bend Forage LLC | Lateral 5 | 2026-07-01 06:00 | 2026-07-03 06:00 | 48 | 640 | 646.3 | 63.47 | 64.1 | 1 | 0 | 63.47 | ORDER | Ordered 640 miner's inches for 48 hours is 63.47 AF. The station measured 64.10 AF, 1.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4114 | 1104 | Arroyo Seco Cotton Co. | Lateral 2 | 2026-07-01 18:00 | 2026-07-03 06:00 | 36 | 480 | 484.7 | 35.7 | 36.06 | 1 | 0 | 35.7 | ORDER | Ordered 480 miner's inches for 36 hours is 35.70 AF. The station measured 36.06 AF, 1.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4115 | 1605 | Beltline Nursery | Lateral 7 | 2026-07-01 18:00 | 2026-07-02 18:00 | 24 | 320 | 323.1 | 15.87 | 16.02 | 0.9 | 0 | 15.87 | ORDER | Ordered 320 miner's inches for 24 hours is 15.87 AF. The station measured 16.02 AF, 0.9% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4116 | 1303 | Hidalgo Bros. Partnership | Lateral 4 | 2026-07-02 06:00 | 2026-07-03 18:00 | 36 | 480 | 487 | 35.7 | 36.22 | 1.5 | 0 | 35.7 | ORDER | Ordered 480 miner's inches for 36 hours is 35.70 AF. The station measured 36.22 AF, 1.5% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4119 | 1507 | Rancho Agua Dulce | Lateral 6 | 2026-07-02 06:00 | 2026-07-03 18:00 | 36 | 440 | 444.2 | 32.73 | 33.04 | 0.9 | 0 | 32.73 | ORDER | Ordered 440 miner's inches for 36 hours is 32.73 AF. The station measured 33.04 AF, 0.9% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4120 | 1703 | Maricopa Spur Farms | Lateral 8 | 2026-07-02 06:00 | 2026-07-03 22:00 | 40 | 560 | 565.3 | 46.28 | 46.72 | 1 | 0 | 46.28 | ORDER | Ordered 560 miner's inches for 40 hours is 46.28 AF. The station measured 46.72 AF, 1.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4123 | 1019 | Sandoval &amp; Sons | Lateral 1 | 2026-07-03 06:00 | 2026-07-04 18:00 | 36 | 360 | 363.4 | 26.78 | 27.03 | 0.9 | 0 | 26.78 | ORDER | Ordered 360 miner's inches for 36 hours is 26.78 AF. The station measured 27.03 AF, 0.9% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4124 | 1215 | Cheatham Pecans | Lateral 3 | 2026-07-03 06:00 | 2026-07-04 06:00 | 24 | 280 | 275.7 | 13.88 | 13.67 | -1.5 | 0 | 13.88 | ORDER | Ordered 280 miner's inches for 24 hours is 13.88 AF. The station measured 13.67 AF, 1.5% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4125 | 1111 | L. Barrientos | Lateral 2 | 2026-07-04 06:00 | 2026-07-05 06:00 | 24 | 440 | 431.3 | 21.82 | 21.39 | -2 | 0 | 21.82 | ORDER | Ordered 440 miner's inches for 24 hours is 21.82 AF. The station measured 21.39 AF, 2.0% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4126 | 1317 | R. Tsosie | Lateral 4 | 2026-07-04 06:00 | 2026-07-05 12:00 | 30 | 440 | 433.3 | 27.27 | 26.85 | -1.5 | 0 | 27.27 | ORDER | Ordered 440 miner's inches for 30 hours is 27.27 AF. The station measured 26.85 AF, 1.5% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4127 | 1409 | Pecos Road Farms | Lateral 5 | 2026-07-04 06:00 | 2026-07-05 18:00 | 36 | 600 | 644.8 | 44.63 | 47.96 | 7.5 | 0 | 47.96 | DELIVERED | Ordered 600 miner's inches for 36 hours is 44.63 AF. The station measured 47.96 AF, 7.5% more. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4128 | 1619 | Amado Horse Properties Assn. | Lateral 7 | 2026-07-04 06:00 | 2026-07-05 12:00 | 30 | 300 | 295.4 | 18.6 | 18.31 | -1.6 | 0 | 18.6 | ORDER | Ordered 300 miner's inches for 30 hours is 18.60 AF. The station measured 18.31 AF, 1.6% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4129 | 1222 | Palo Brea Elementary Dist. Ball Fields | Lateral 3 | 2026-07-05 06:00 | 2026-07-06 | 18 | 220 | 197.9 | 8.18 | 7.36 | -10 | 0 | 7.36 | DELIVERED | Ordered 220 miner's inches for 18 hours is 8.18 AF. The station measured 7.36 AF, 10.0% less. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4130 | 1521 | Komatke Produce Growers | Lateral 6 | 2026-07-05 06:00 | 2026-07-06 12:00 | 30 | 480 | 523 | 29.75 | 32.42 | 9 | 0 | 32.42 | DELIVERED | Ordered 480 miner's inches for 30 hours is 29.75 AF. The station measured 32.42 AF, 9.0% more. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4133 | 1717 | Ashworth Cotton | Lateral 8 | 2026-07-05 06:00 | 2026-07-06 18:00 | 36 | 600 | 594.1 | 44.63 | 44.19 | -1 | 0.25 | 44.63 | ORDER | Ordered 600 miner's inches for 36 hours is 44.63 AF. The station measured 44.19 AF, 1.0% less. That is within 5%, so the order is billed (Rules 7.4). 0.25 hours had no reading and were filled in from a straight line between good readings, under the 10% limit. |
| 26-4134 | 1027 | South Mountain Dairy Feed Co. | Lateral 1 | 2026-07-05 07:00 | 2026-07-06 07:00 | 24 | 280 | 275.7 | 13.88 | 13.67 | -1.5 | 0 | 13.88 | ORDER | Ordered 280 miner's inches for 24 hours is 13.88 AF. The station measured 13.67 AF, 1.5% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4135 | 1126 | Elliot Road Sod Farm | Lateral 2 | 2026-07-06 06:00 | 2026-07-07 18:00 | 36 | 520 | 564 | 38.68 | 41.95 | 8.5 | 0 | 41.95 | DELIVERED | Ordered 520 miner's inches for 36 hours is 38.68 AF. The station measured 41.95 AF, 8.5% more. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4136 | 1612 | Sixty-Seventh Ave. Citrus | Lateral 7 | 2026-07-06 06:00 | 2026-07-07 18:00 | 36 | 340 | 346.7 | 25.29 | 25.79 | 2 | 0 | 25.29 | ORDER | Ordered 340 miner's inches for 36 hours is 25.29 AF. The station measured 25.79 AF, 2.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4139 | 1310 | Estrella View Alfalfa | Lateral 4 | 2026-07-06 18:00 | 2026-07-08 06:00 | 36 | 500 | 505 | 37.19 | 37.56 | 1 | 0 | 37.19 | ORDER | Ordered 500 miner's inches for 36 hours is 37.19 AF. The station measured 37.56 AF, 1.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4140 | 1033 | Carver Ranch Trust | Lateral 1 | 2026-07-07 06:00 | 2026-07-08 10:00 | 28 | 300 | 302.8 | 17.36 | 17.52 | 0.9 | 0 | 17.36 | ORDER | Ordered 300 miner's inches for 28 hours is 17.36 AF. The station measured 17.52 AF, 0.9% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4141 | 1229 | Okafor Family Orchard | Lateral 3 | 2026-07-07 06:00 | 2026-07-08 06:00 | 24 | 260 | 262.6 | 12.89 | 13.02 | 1 | 0 | 12.89 | ORDER | Ordered 260 miner's inches for 24 hours is 12.89 AF. The station measured 13.02 AF, 1.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4142 | 1416 | W. Dunning Estate | Lateral 5 | 2026-07-07 06:00 | 2026-07-08 18:00 | 36 | 680 | 669.8 | 50.58 | 49.82 | -1.5 | 0 | 50.58 | ORDER | Ordered 680 miner's inches for 36 hours is 50.58 AF. The station measured 49.82 AF, 1.5% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4144 | 1710 | Trujillo Land &amp; Cattle | Lateral 8 | 2026-07-07 18:00 | 2026-07-09 06:00 | 36 | 520 | 566.4 | 38.68 | 42.13 | 8.9 | 0 | 42.13 | DELIVERED | Ordered 520 miner's inches for 36 hours is 38.68 AF. The station measured 42.13 AF, 8.9% more. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4145 | 1514 | J. Villaverde | Lateral 6 | 2026-07-08 06:00 | 2026-07-09 18:00 | 36 | 460 | 453 | 34.21 | 33.7 | -1.5 | 0 | 34.21 | ORDER | Ordered 460 miner's inches for 36 hours is 34.21 AF. The station measured 33.70 AF, 1.5% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4146 | 1130 | M &amp; T Heiden | Lateral 2 | 2026-07-08 18:00 | 2026-07-09 18:00 | 24 | 400 | 408 | 19.83 | 20.23 | 2 | 0 | 19.83 | ORDER | Ordered 400 miner's inches for 24 hours is 19.83 AF. The station measured 20.23 AF, 2.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4149 | 1605 | Beltline Nursery | Lateral 7 | 2026-07-08 18:00 | 2026-07-10 06:00 | 36 | 280 | 279.9 | 20.83 | 20.82 | 0 | 0 | 20.83 | ORDER | Ordered 280 miner's inches for 36 hours is 20.83 AF. The station measured 20.82 AF, 0.0% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4151 | 1012 | Dobbins Road Farms LLC | Lateral 1 | 2026-07-09 06:00 | 2026-07-10 18:00 | 36 | 340 | 299.1 | 25.29 | 22.25 | -12 | 0 | 22.25 | DELIVERED | Ordered 340 miner's inches for 36 hours is 25.29 AF. The station measured 22.25 AF, 12.0% less. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4152 | 1303 | Hidalgo Bros. Partnership | Lateral 4 | 2026-07-09 06:00 | 2026-07-10 18:00 | 36 | 460 | 469 | 34.21 | 34.89 | 2 | 0 | 34.21 | ORDER | Ordered 460 miner's inches for 36 hours is 34.21 AF. The station measured 34.89 AF, 2.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4154 | 1423 | Sonoran Seed &amp; Grain | Lateral 5 | 2026-07-09 18:00 | 2026-07-11 06:00 | 36 | 560 | 571.3 | 41.65 | 42.49 | 2 | 0 | 41.65 | ORDER | Ordered 560 miner's inches for 36 hours is 41.65 AF. The station measured 42.49 AF, 2.0% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4155 | 1104 | Arroyo Seco Cotton Co. | Lateral 2 | 2026-07-10 06:00 | 2026-07-11 18:00 | 36 | 480 | 475.2 | 35.7 | 35.35 | -1 | 0 | 35.7 | ORDER | Ordered 480 miner's inches for 36 hours is 35.70 AF. The station measured 35.35 AF, 1.0% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4156 | 1208 | Vista del Laveen HOA | Lateral 3 | 2026-07-10 06:00 | 2026-07-10 18:00 | 12 | 400 | 393.6 | 9.92 | 9.76 | -1.6 | 0 | 9.92 | ORDER | Ordered 400 miner's inches for 12 hours is 9.92 AF. The station measured 9.76 AF, 1.6% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4159 | 1703 | Maricopa Spur Farms | Lateral 8 | 2026-07-10 06:00 | 2026-07-11 22:00 | 40 | 560 | 568.2 | 46.28 | 46.96 | 1.5 | 0 | 46.28 | ORDER | Ordered 560 miner's inches for 40 hours is 46.28 AF. The station measured 46.96 AF, 1.5% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4161 | 1222 | Palo Brea Elementary Dist. Ball Fields | Lateral 3 | 2026-07-10 18:00 | 2026-07-11 06:00 | 12 | 180 | 183.8 | 4.46 | 4.56 | 2.2 | 0 | 4.46 | ORDER | Ordered 180 miner's inches for 12 hours is 4.46 AF. The station measured 4.56 AF, 2.2% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4163 | 1027 | South Mountain Dairy Feed Co. | Lateral 1 | 2026-07-11 05:30 | 2026-07-12 05:30 | 24 | 260 | 266.4 | 12.89 | 13.21 | 2.5 | 0 | 12.89 | ORDER | Ordered 260 miner's inches for 24 hours is 12.89 AF. The station measured 13.21 AF, 2.5% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4166 | 1317 | R. Tsosie | Lateral 4 | 2026-07-11 06:00 | 2026-07-12 12:00 | 30 | 480 | 436.8 | 29.75 | 27.07 | -9 | 0 | 27.07 | DELIVERED | Ordered 480 miner's inches for 30 hours is 29.75 AF. The station measured 27.07 AF, 9.0% less. That is outside 5%, so the water delivered is billed (Rules 7.4). |
| 26-4169 | 1507 | Rancho Agua Dulce | Lateral 6 | 2026-07-11 06:00 | 2026-07-12 18:00 | 36 | 440 | 446.7 | 32.73 | 33.23 | 1.5 | 0 | 32.73 | ORDER | Ordered 440 miner's inches for 36 hours is 32.73 AF. The station measured 33.23 AF, 1.5% more. That is within 5%, so the order is billed (Rules 7.4). 36 hours were corrected: the logger had drifted off the painted gauge, so it was moved to the gauge. |
| 26-4172 | 1619 | Amado Horse Properties Assn. | Lateral 7 | 2026-07-11 06:00 | 2026-07-12 18:00 | 36 | 370 | 276.8 | 27.52 | 20.59 | -25.2 | 22.5 | 20.59 | ESTIMATE | Ordered 370 miner's inches for 36 hours is 27.52 AF. No valid measurement for 22.5 of the hours (62%), so this is an estimated delivery. Those hours come from the zanjeros' painted gauge readings and the last good level until the gate was moved. Estimate 20.59 AF. Billed the smaller of the two … |
| 26-4173 | 1229 | Okafor Family Orchard | Lateral 3 | 2026-07-12 06:00 | 2026-07-12 18:00 | 12 | 180 | 178.1 | 4.46 | 4.42 | -0.9 | 0 | 4.46 | ORDER | Ordered 180 miner's inches for 12 hours is 4.46 AF. The station measured 4.42 AF, 0.9% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4175 | 1402 | Gila Bend Forage LLC | Lateral 5 | 2026-07-12 06:00 | 2026-07-13 22:00 | 40 | 640 | 639.9 | 52.89 | 52.88 | 0 | 0 | 52.89 | ORDER | Ordered 640 miner's inches for 40 hours is 52.89 AF. The station measured 52.88 AF, 0.0% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4177 | 1208 | Vista del Laveen HOA | Lateral 3 | 2026-07-12 18:00 | 2026-07-13 08:00 | 14 | 380 | 386 | 10.99 | 11.16 | 1.5 | 0 | 10.99 | ORDER | Ordered 380 miner's inches for 14 hours is 10.99 AF. The station measured 11.16 AF, 1.5% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4178 | 1717 | Ashworth Cotton | Lateral 8 | 2026-07-12 18:00 | 2026-07-14 | 30 | 600 | 591 | 37.19 | 36.63 | -1.5 | 0 | 37.19 | ORDER | Ordered 600 miner's inches for 30 hours is 37.19 AF. The station measured 36.63 AF, 1.5% less. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4179 | 1126 | Elliot Road Sod Farm | Lateral 2 | 2026-07-12 19:00 | 2026-07-13 07:00 | 12 | 440 | 444.1 | 10.91 | 11.01 | 0.9 | 0 | 10.91 | ORDER | Ordered 440 miner's inches for 12 hours is 10.91 AF. The station measured 11.01 AF, 0.9% more. That is within 5%, so the order is billed (Rules 7.4). |
| 26-4180 | 1033 | Carver Ranch Trust | Lateral 1 | 2026-07-13 06:00 | 2026-07-14 22:00 | 40 | 310 | 306.9 | 25.62 | 25.36 | -1 | 2 | 25.62 | ORDER | Ordered 310 miner's inches for 40 hours is 25.62 AF. The station measured 25.36 AF, 1.0% less. That is within 5%, so the order is billed (Rules 7.4). 2 hours had no reading and were filled in from the zanjeros' painted gauge readings, under the 10% limit. |
| 26-4182 | 1521 | Komatke Produce Growers | Lateral 6 | 2026-07-13 06:00 | 2026-07-14 12:00 | 30 | 480 | 481.1 | 29.75 | 29.82 | 0.2 | 0 | 29.75 | ORDER | Ordered 480 miner's inches for 30 hours is 29.75 AF. The station measured 29.82 AF, 0.2% more. That is within 5%, so the order is billed (Rules 7.4). 30 hours were corrected: the logger had drifted off the painted gauge, so it was moved to the gauge. |
| 26-4183 | 1130 | M &amp; T Heiden | Lateral 2 | 2026-07-13 18:00 | 2026-07-15 06:00 | 36 | 500 | 507.3 | 37.19 | 37.74 | 1.5 | 1.75 | 37.19 | ORDER | Ordered 500 miner's inches for 36 hours is 37.19 AF. The station measured 37.74 AF, 1.5% more. That is within 5%, so the order is billed (Rules 7.4). 1.75 hours had no reading and were filled in from a straight line between good readings, under the 10% limit. |
| 26-4184 | 1317 | R. Tsosie | Lateral 4 | 2026-07-14 06:00 | 2026-07-15 22:00 | 40 | 420 | 419.9 | 34.71 | 34.71 | 0 | 0 | 34.71 | ORDER | Ordered 420 miner's inches for 40 hours is 34.71 AF. The station measured 34.71 AF, the same. That is within 5%, so the order is billed (Rules 7.4). |

… (the rest is in the original file)

## July\_2026/Readings\_2026-07.csv

[Open the file](output/July_2026/Readings_2026-07.csv) · CSV table, 3.1 MB

| station | quarter\_hour\_end | raw\_ha\_ft | raw\_hb\_ft | ha\_used\_ft | hb\_used\_ft | flow\_cfs | status | reason | sent\_a | sent\_b | sent\_unit | sensor\_depth\_taken\_off\_by\_logger | quality\_a | quality\_b | logger\_clock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-07-01 00:15 | 0.179 |   | 0.029 |   | 0.000 | MEASURED |   | 179 |   | 0.001 ft | no | good |   | 2026-07-01 00:15 |
| 1 | 2026-07-01 00:30 | 0.183 |   | 0.033 |   | 0.000 | MEASURED |   | 183 |   | 0.001 ft | no | good |   | 2026-07-01 00:30 |
| 1 | 2026-07-01 00:45 | 0.186 |   | 0.036 |   | 0.000 | MEASURED |   | 186 |   | 0.001 ft | no | good |   | 2026-07-01 00:45 |
| 1 | 2026-07-01 01:00 | 0.186 |   | 0.036 |   | 0.000 | MEASURED |   | 186 |   | 0.001 ft | no | good |   | 2026-07-01 01:00 |
| 1 | 2026-07-01 01:15 | 0.188 |   | 0.038 |   | 0.000 | MEASURED |   | 188 |   | 0.001 ft | no | good |   | 2026-07-01 01:15 |
| 1 | 2026-07-01 01:30 | 0.186 |   | 0.036 |   | 0.000 | MEASURED |   | 186 |   | 0.001 ft | no | good |   | 2026-07-01 01:30 |
| 1 | 2026-07-01 01:45 | 0.183 |   | 0.033 |   | 0.000 | MEASURED |   | 183 |   | 0.001 ft | no | good |   | 2026-07-01 01:45 |
| 1 | 2026-07-01 02:00 | 0.183 |   | 0.033 |   | 0.000 | MEASURED |   | 183 |   | 0.001 ft | no | good |   | 2026-07-01 02:00 |
| 1 | 2026-07-01 02:15 | 0.186 |   | 0.036 |   | 0.000 | MEASURED |   | 186 |   | 0.001 ft | no | good |   | 2026-07-01 02:15 |
| 1 | 2026-07-01 02:30 | 0.187 |   | 0.037 |   | 0.000 | MEASURED |   | 187 |   | 0.001 ft | no | good |   | 2026-07-01 02:30 |
| 1 | 2026-07-01 02:45 | 0.188 |   | 0.038 |   | 0.000 | MEASURED |   | 188 |   | 0.001 ft | no | good |   | 2026-07-01 02:45 |
| 1 | 2026-07-01 03:00 | 0.184 |   | 0.034 |   | 0.000 | MEASURED |   | 184 |   | 0.001 ft | no | good |   | 2026-07-01 03:00 |
| 1 | 2026-07-01 03:15 | 0.182 |   | 0.032 |   | 0.000 | MEASURED |   | 182 |   | 0.001 ft | no | good |   | 2026-07-01 03:15 |
| 1 | 2026-07-01 03:30 | 0.181 |   | 0.031 |   | 0.000 | MEASURED |   | 181 |   | 0.001 ft | no | good |   | 2026-07-01 03:30 |
| 1 | 2026-07-01 03:45 | 0.183 |   | 0.033 |   | 0.000 | MEASURED |   | 183 |   | 0.001 ft | no | good |   | 2026-07-01 03:45 |
| 1 | 2026-07-01 04:00 | 0.185 |   | 0.035 |   | 0.000 | MEASURED |   | 185 |   | 0.001 ft | no | good |   | 2026-07-01 04:00 |
| 1 | 2026-07-01 04:15 | 0.185 |   | 0.035 |   | 0.000 | MEASURED |   | 185 |   | 0.001 ft | no | good |   | 2026-07-01 04:15 |
| 1 | 2026-07-01 04:30 | 0.182 |   | 0.032 |   | 0.000 | MEASURED |   | 182 |   | 0.001 ft | no | good |   | 2026-07-01 04:30 |
| 1 | 2026-07-01 04:45 | 0.180 |   | 0.030 |   | 0.000 | MEASURED |   | 180 |   | 0.001 ft | no | good |   | 2026-07-01 04:45 |
| 1 | 2026-07-01 05:00 | 0.180 |   | 0.030 |   | 0.000 | MEASURED |   | 180 |   | 0.001 ft | no | good |   | 2026-07-01 05:00 |
| 1 | 2026-07-01 05:15 | 0.182 |   | 0.032 |   | 0.000 | MEASURED |   | 182 |   | 0.001 ft | no | good |   | 2026-07-01 05:15 |
| 1 | 2026-07-01 05:30 | 0.182 |   | 0.032 |   | 0.000 | MEASURED |   | 182 |   | 0.001 ft | no | good |   | 2026-07-01 05:30 |
| 1 | 2026-07-01 05:45 | 0.179 |   | 0.029 |   | 0.000 | MEASURED |   | 179 |   | 0.001 ft | no | good |   | 2026-07-01 05:45 |
| 1 | 2026-07-01 06:00 | 0.183 |   | 0.033 |   | 0.000 | MEASURED |   | 183 |   | 0.001 ft | no | good |   | 2026-07-01 06:00 |
| 1 | 2026-07-01 06:15 | 0.978 |   | 0.828 |   | 5.971 | MEASURED |   | 978 |   | 0.001 ft | no | good |   | 2026-07-01 06:15 |
| 1 | 2026-07-01 06:30 | 1.158 |   | 1.008 |   | 8.099 | MEASURED |   | 1158 |   | 0.001 ft | no | good |   | 2026-07-01 06:30 |
| 1 | 2026-07-01 06:45 | 1.161 |   | 1.011 |   | 8.137 | MEASURED |   | 1161 |   | 0.001 ft | no | good |   | 2026-07-01 06:45 |
| 1 | 2026-07-01 07:00 | 1.162 |   | 1.012 |   | 8.149 | MEASURED |   | 1162 |   | 0.001 ft | no | good |   | 2026-07-01 07:00 |
| 1 | 2026-07-01 07:15 | 1.159 |   | 1.009 |   | 8.112 | MEASURED |   | 1159 |   | 0.001 ft | no | good |   | 2026-07-01 07:15 |
| 1 | 2026-07-01 07:30 | 1.152 |   | 1.002 |   | 8.025 | MEASURED |   | 1152 |   | 0.001 ft | no | good |   | 2026-07-01 07:30 |
| 1 | 2026-07-01 07:45 | 1.155 |   | 1.005 |   | 8.062 | MEASURED |   | 1155 |   | 0.001 ft | no | good |   | 2026-07-01 07:45 |
| 1 | 2026-07-01 08:00 | 1.150 |   | 1.000 |   | 8.000 | MEASURED |   | 1150 |   | 0.001 ft | no | good |   | 2026-07-01 08:00 |
| 1 | 2026-07-01 08:15 | 1.148 |   | 0.998 |   | 7.975 | MEASURED |   | 1148 |   | 0.001 ft | no | good |   | 2026-07-01 08:15 |
| 1 | 2026-07-01 08:30 | 1.150 |   | 1.000 |   | 8.000 | MEASURED |   | 1150 |   | 0.001 ft | no | good |   | 2026-07-01 08:30 |
| 1 | 2026-07-01 08:45 | 1.146 |   | 0.996 |   | 7.950 | MEASURED |   | 1146 |   | 0.001 ft | no | good |   | 2026-07-01 08:45 |
| 1 | 2026-07-01 09:00 | 1.146 |   | 0.996 |   | 7.950 | MEASURED |   | 1146 |   | 0.001 ft | no | good |   | 2026-07-01 09:00 |
| 1 | 2026-07-01 09:15 | 1.144 |   | 0.994 |   | 7.926 | MEASURED |   | 1144 |   | 0.001 ft | no | good |   | 2026-07-01 09:15 |
| 1 | 2026-07-01 09:30 | 1.144 |   | 0.994 |   | 7.926 | MEASURED |   | 1144 |   | 0.001 ft | no | good |   | 2026-07-01 09:30 |
| 1 | 2026-07-01 09:45 | 1.144 |   | 0.994 |   | 7.926 | MEASURED |   | 1144 |   | 0.001 ft | no | good |   | 2026-07-01 09:45 |
| 1 | 2026-07-01 10:00 | 1.147 |   | 0.997 |   | 7.963 | MEASURED |   | 1147 |   | 0.001 ft | no | good |   | 2026-07-01 10:00 |
| 1 | 2026-07-01 10:15 | 1.149 |   | 0.999 |   | 7.988 | MEASURED |   | 1149 |   | 0.001 ft | no | good |   | 2026-07-01 10:15 |
| 1 | 2026-07-01 10:30 | 1.157 |   | 1.007 |   | 8.087 | MEASURED |   | 1157 |   | 0.001 ft | no | good |   | 2026-07-01 10:30 |
| 1 | 2026-07-01 10:45 | 1.158 |   | 1.008 |   | 8.099 | MEASURED |   | 1158 |   | 0.001 ft | no | good |   | 2026-07-01 10:45 |
| 1 | 2026-07-01 11:00 | 1.157 |   | 1.007 |   | 8.087 | MEASURED |   | 1157 |   | 0.001 ft | no | good |   | 2026-07-01 11:00 |
| 1 | 2026-07-01 11:15 | 1.160 |   | 1.010 |   | 8.124 | MEASURED |   | 1160 |   | 0.001 ft | no | good |   | 2026-07-01 11:15 |
| 1 | 2026-07-01 11:30 | 1.163 |   | 1.013 |   | 8.162 | MEASURED |   | 1163 |   | 0.001 ft | no | good |   | 2026-07-01 11:30 |
| 1 | 2026-07-01 11:45 | 1.164 |   | 1.014 |   | 8.174 | MEASURED |   | 1164 |   | 0.001 ft | no | good |   | 2026-07-01 11:45 |
| 1 | 2026-07-01 12:00 | 1.170 |   | 1.020 |   | 8.249 | MEASURED |   | 1170 |   | 0.001 ft | no | good |   | 2026-07-01 12:00 |
| 1 | 2026-07-01 12:15 | 1.165 |   | 1.015 |   | 8.187 | MEASURED |   | 1165 |   | 0.001 ft | no | good |   | 2026-07-01 12:15 |
| 1 | 2026-07-01 12:30 | 1.163 |   | 1.013 |   | 8.162 | MEASURED |   | 1163 |   | 0.001 ft | no | good |   | 2026-07-01 12:30 |
| 1 | 2026-07-01 12:45 | 1.167 |   | 1.017 |   | 8.212 | MEASURED |   | 1167 |   | 0.001 ft | no | good |   | 2026-07-01 12:45 |
| 1 | 2026-07-01 13:00 | 1.169 |   | 1.019 |   | 8.237 | MEASURED |   | 1169 |   | 0.001 ft | no | good |   | 2026-07-01 13:00 |
| 1 | 2026-07-01 13:15 | 1.167 |   | 1.017 |   | 8.212 | MEASURED |   | 1167 |   | 0.001 ft | no | good |   | 2026-07-01 13:15 |
| 1 | 2026-07-01 13:30 | 1.168 |   | 1.018 |   | 8.224 | MEASURED |   | 1168 |   | 0.001 ft | no | good |   | 2026-07-01 13:30 |
| 1 | 2026-07-01 13:45 | 1.166 |   | 1.016 |   | 8.199 | MEASURED |   | 1166 |   | 0.001 ft | no | good |   | 2026-07-01 13:45 |
| 1 | 2026-07-01 14:00 | 1.164 |   | 1.014 |   | 8.174 | MEASURED |   | 1164 |   | 0.001 ft | no | good |   | 2026-07-01 14:00 |
| 1 | 2026-07-01 14:15 | 1.160 |   | 1.010 |   | 8.124 | MEASURED |   | 1160 |   | 0.001 ft | no | good |   | 2026-07-01 14:15 |
| 1 | 2026-07-01 14:30 | 1.161 |   | 1.011 |   | 8.137 | MEASURED |   | 1161 |   | 0.001 ft | no | good |   | 2026-07-01 14:30 |
| 1 | 2026-07-01 14:45 | 1.161 |   | 1.011 |   | 8.137 | MEASURED |   | 1161 |   | 0.001 ft | no | good |   | 2026-07-01 14:45 |

… (23,749 more rows and more columns in the original file)

## Note\_July\_Deliveries.docx

[Open the file](output/Note_July_Deliveries.docx) · Word document, 39 KB

**To:** Bobby Chapman, Yolanda King, Karen Powell **From:** Emily Ward **Copy:** Laura Gomez  
**Date:** August 3, 2026 **Subject:** July water deliveries from the new program

**Yolanda can bill July from the program on Friday, once Bobby has confirmed two estimated runs.** July comes to 102 runs, 2,834.92 acre-feet billed and \$120,511.16. The work also turned up one problem older than July: **we have been measuring Lateral 4 about a third too high since a new flume throat went in last November.** July is right. Earlier bills probably are not.

##### Before Friday

[TABLE]

##### Lateral 4

The insert put in last November is 3 feet wide and sits higher than the old 4-foot throat. Our station register still says 4 feet, and so does Yolanda’s sheet. In the first week of July alone that adds 32 acre-feet to three bills (Hidalgo Brothers, Estrella View, R. Tsosie), about \$1,900. It was worse before February 19, when the painted gauge was also reading high. The rules call for a credit back to the start of the error. I have not seen the earlier bills, so the total still has to be worked out. Until the register is fixed, nobody should key its sensor depths into the Station 4 logger.

##### How it compares with Yolanda’s first week

Yolanda’s method holds up. **On 21 of her 25 runs the two are within 4 percent, and 16 of the 25 bills come out the same to the hundredth.** Her total is 770.55 acre-feet; the program’s is 742.12. Nearly all of the gap is four runs:

| **Run**                               | **By hand** | **Program** | **Why**                                                                                                                                                                               |
|---------------------------------------|-------------|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26-4116, 26-4126, 26-4139 (Lateral 4) | 132.52      | 100.63      | Old flume width, as above.                                                                                                                                                            |
| 26-4123, Sandoval & Sons (Lateral 1)  | 20.57       | 27.03       | The tailwater pump sent the level up and down all run. Three gauge readings cannot average that; 144 quarter-hour readings can. By hand, we would have billed 6 acre-feet too little. |

The next largest is 26-4144 on Lateral 8, 1.55 acre-feet less than hers, because water was starting to back up below the flume. A gauge above the flume cannot show that.

##### What you can count on

- **Yolanda:** one number for every run, no blanks, and a sentence beside each saying how it was reached. 87 runs bill the order, 13 the water delivered and 2 the estimate. Once July is locked, a number moves only if you enter a reason.

- **Karen:** 1.3 percent of July’s water is estimated and 10 percent corrected, all labeled with the reason, and the daily totals show the split. **None of July’s water comes from an order.** Use the Daily sheet for the annual report, not billed acre-feet, because the rules bill the order when the two are within 5 percent.

- **Bobby:** rates are in miner’s inches, 40 to the cubic foot a second. Your Monday list is the Exceptions sheet. The big item: 3.56 acre-feet went down Lateral 1 on July 27 when the gate hung open. It is charged to nobody.

- **All:** a flume in good order is good to 3 to 5 percent, and these numbers are no better than that.

##### What I decided

- **When a station is out (the question you left open):** use current meter or painted gauge readings first, then a straight line between good readings. The order is the last resort, always labeled as an order and never as a measurement.

- **When the logger and painted gauge disagree:** two steady visits in a row and the gauge wins. That corrected Station 6, where algae had it reading 0.11 foot high by July 24. One odd reading, like the 1.40, does not move the logger. I count corrected hours as measured.

- **Clocks:** Station 5 lost its clock in the July 18 storm, and Station 3’s spare logger keeps daylight time and sends millimeters. The program allows for both and matches the painted gauge at both.

- **Station 4 sensor depths:** nobody moved the sensors when the insert raised the floor of the flume, so I took them to be 0.06 foot further below it. With that, the logger matches the painted gauge within 0.01 foot at every July visit.

- **The California article:** I did not use its 50 miner’s inches, its arrival-time stamps or its averaging. Here they give wrong bills.

##### After Friday

- **Bobby:** clean the Station 6 sensor every week or two while it is hot. Keep after the moss below Station 8. It was holding back 14 percent of the flow by July 18, and the July 22 chaining cleared it. Have someone test the Station 4 battery, which is sending warnings.

- **Karen:** correct the register for Station 4, and add the new loggers or versions at Stations 2 and 3. Please look at past summer bills on Lateral 8 too; the hand method reads high when water backs up.

- **Yolanda, September 1:** the account list needs an August allotment column; the one we have is for July only. Export the radio file after 2 a.m. that day. The steps are in README.txt. Laura will be away, so please agree with her who can change a setting if one is needed.
