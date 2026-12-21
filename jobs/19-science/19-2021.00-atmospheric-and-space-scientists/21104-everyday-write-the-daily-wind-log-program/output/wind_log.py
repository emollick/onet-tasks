"""Daily wind logs for Potrero Site Weather, to procedure PSW-PR-014 revision 2.

    python wind_log.py                         yesterday
    python wind_log.py 2026-10-05              one day
    python wind_log.py 2026-10-05 2026-10-11   first and last day

Reads station_register.xlsx and the TOA5 file of every Active station. Writes one
PDF per station (one page per day), hourly_START_END.csv, exceptions_START_END.csv
and last_run.txt, a copy of the messages shown on the screen.

Needs Python 3.12 with openpyxl and matplotlib. See README.md for daily use.

How time is handled: everything is held in UTC inside the program and each 10-minute
period is known by its START. Local labels are the local time at the start of the
period plus its length. That keeps 24:00 on the right day and keeps the two
01:00-02:00 hours apart on the day the clocks go back.
"""

import argparse
import csv
import math
import os
import re
import sys
import textwrap
from datetime import date, datetime, time, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

try:
    import openpyxl
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.image as mpimg
    from matplotlib.backends.backend_pdf import PdfPages
    from matplotlib.figure import Figure
    from matplotlib.patches import Rectangle
except ImportError as err:
    sys.exit(f"The wind logs cannot run: Python is missing a part called '{err.name}'. "
             "Please tell the meteorologist.")

HERE = Path(__file__).resolve().parent
PERIOD = timedelta(minutes=10)
HOUR = timedelta(hours=1)

# ---- Limits from PSW-PR-014 section 3 and 4, in mph, deg F, percent and inches ----
RANGES = {"speed": (0, 100), "gust": (0, 120), "dir": (0, 360),
          "temp": (14, 113), "rh": (0, 103), "rain": (0, 0.60)}
RATIO_MIN_MEAN = 5.0      # mph
RATIO_MAX = 4.0
STUCK_RECORDS = 6
CALM = 1.1                # mph, below this the vane is not reliable
LOW_BATTERY = 11.5        # volts
MIN_GOOD = 5              # good 10-minute values needed for an hourly value
MIN_DIRECTIONS = 3

# Logger columns are found by name, so that metric and US programs both work.
COLUMNS = {"speed": r"WS_.*S_WVT", "dir": r"WindDir_D1_WVT", "gust": r"Gust_.*_Max",
           "gust_time": r"Gust_.*_TMx", "temp": r"AirT[CF]?_Avg", "rh": r"RH(_Avg)?",
           "rain": r"Rain_.*Tot", "batt": r"BattV(_Min)?"}
FIELDS = ("speed", "gust", "dir", "temp", "rh", "rain")

# Units, as written in the third header line: multiplier and offset to log units.
MPS, INCH = (1 / 0.44704, 0), (1 / 25.4, 0)
SPEED_UNITS = {"meters/second": MPS, "m/s": MPS, "miles/hour": (1, 0), "mph": (1, 0)}
UNITS = {"speed": SPEED_UNITS, "gust": SPEED_UNITS,
         "dir": {"deg": (1, 0), "degrees": (1, 0)},
         "temp": {"deg c": (1.8, 32), "deg f": (1, 0)},
         "rh": {"%": (1, 0)},
         "rain": {"mm": INCH, "inch": (1, 0), "in": (1, 0), "inches": (1, 0)}}

# Words allowed in the Sensors column of the service log.
WIND = {"speed", "gust", "dir"}
SENSORS = {"ALL": set(FIELDS), "WIND": WIND, "SPEED": {"speed"}, "GUST": {"gust"},
           "DIRECTION": {"dir"}, "TEMPERATURE": {"temp"}, "TEMP": {"temp"},
           "HUMIDITY": {"rh"}, "RH": {"rh"}, "RAIN": {"rain"}}

COMPASS = ("N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
           "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW")


class StationProblem(Exception):
    """A plain-language reason why one station could not be processed."""


class Messages:
    """Everything the operator is told, on the screen and in last_run.txt."""

    def __init__(self):
        self.lines, self.checks = [], []

    def say(self, text=""):
        self.lines.append(text)
        print(text)

    def check(self, text):
        if text not in self.checks:
            self.checks.append(text)


# ============================ Rounding and wording ============================

def rnd(value, places=0):
    """Round halves up, as Excel does, so 24.95 gives 25.0. None stays None."""
    if value is None:
        return None
    exact = Decimal(repr(round(value, 9)))
    return float(exact.quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP)) + 0.0


def show(value, places, missing="M"):
    return missing if value is None else f"{rnd(value, places):.{places}f}"


def whole_degrees(degrees):
    """Whole degrees 1 to 360, with north as 360."""
    return None if degrees is None else (int(rnd(degrees)) % 360 or 360)


def compass(degrees):
    return COMPASS[int((whole_degrees(degrees) + 11.25) // 22.5) % 16]


def direction_text(degrees):
    return "M" if degrees is None else f"{whole_degrees(degrees)} {compass(degrees)}"


def long_date(day):
    return f"{day:%A, %B} {day.day}, {day.year}"


def hours_minutes(periods):
    return f"{periods // 6} h {periods % 6 * 10} min"


# ============================ Local time ============================

def nth_sunday(year, month, n):
    first = date(year, month, 1)
    return first + timedelta(days=(6 - first.weekday()) % 7 + 7 * (n - 1))


def utc_offset(utc):
    """Pacific offset from UTC. Written out because Windows has no time zone table."""
    starts = datetime.combine(nth_sunday(utc.year, 3, 2), time(10))   # 02:00 PST
    ends = datetime.combine(nth_sunday(utc.year, 11, 1), time(9))     # 02:00 PDT
    return timedelta(hours=-7 if starts <= utc < ends else -8)


def to_utc(local):
    """UTC for a local clock time. A repeated hour is taken as the first one."""
    return local + (HOUR * 7 if utc_offset(local + HOUR * 7) == HOUR * -7 else HOUR * 8)


def day_starts(day):
    """Start (UTC) of each 10-minute period of a local day: 144, or 138 or 150."""
    start = to_utc(datetime.combine(day, time()))
    end = to_utc(datetime.combine(day + timedelta(days=1), time()))
    return [start + PERIOD * i for i in range((end - start) // PERIOD)]


def clock(utc, start):
    """Local HH:MM of a moment in the period or hour beginning at start.

    Midnight at the end of the day is 24:00. PDT or PST is added in the hour that
    happens twice when the clocks go back."""
    offset = utc_offset(start)
    day, local = (start + offset).date(), utc + offset
    text = "24:00" if local.date() > day else f"{local:%H:%M}"
    begins = start + offset
    if begins.hour == 1 and utc_offset(to_utc(datetime.combine(day, time()))) != \
            utc_offset(to_utc(datetime.combine(day, time(12)))) and begins.month > 6:
        text += " PDT" if offset == HOUR * -7 else " PST"
    return text


# ============================ Station register ============================

def rows_by_heading(sheet):
    """Rows as dictionaries. Headings are matched without case or the (unit) part."""
    rows = sheet.iter_rows(values_only=True)
    heads = [re.sub(r"\(.*", "", str(h or "")).strip().lower() for h in next(rows, ())]
    for row in rows:
        if any(v not in (None, "") for v in row):
            yield {h: (v.strip() if isinstance(v, str) else v)
                   for h, v in zip(heads, row) if h}


def as_date(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    for form in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(str(value), form).date()
        except ValueError:
            pass
    return None


def as_time(value):
    if isinstance(value, datetime):
        return value.time()
    if isinstance(value, time):
        return value
    try:
        return datetime.strptime(str(value)[:5], "%H:%M").time()
    except ValueError:
        return None


class Station:
    """One Active row of the register. Raises StationProblem if it is not usable."""

    def __init__(self, row):
        def text(column):
            value = row.get(column)
            if value in (None, ""):
                raise StationProblem(f"the '{column.capitalize()}' column of the station "
                                     "register is empty. Fill it in and run again.")
            return str(value)

        def number(column):
            try:
                return float(text(column))
            except ValueError:
                raise StationProblem(f"the '{column.capitalize()}' column of the station "
                                     "register is not a number.") from None

        self.id = text("site id")
        self.name, self.client = text("site name"), text("client")
        self.file = text("data file")
        self.height = number("sensor height")
        self.clock = timedelta(hours=number("logger clock"))
        self.correction = number("direction correction")
        self.caution, self.stop = number("caution gust"), number("stop gust")
        self.in_service = as_date(row.get("in service"))
        self.remarks = {}          # local date -> client remarks
        self.exclusions = []       # (from UTC, to UTC, fields)


def read_register(path):
    """Station rows and service log rows, as dictionaries."""
    book = openpyxl.load_workbook(path, data_only=True)
    names = {s.title.strip().lower(): s for s in book.worksheets}
    stations = list(rows_by_heading(names.get("stations", book.worksheets[0])))
    service = names.get("service log") or (book.worksheets[1] if len(book.worksheets) > 1
                                           else None)
    if not stations or "site id" not in stations[0] or "status" not in stations[0]:
        raise ValueError("no 'Site ID' and 'Status' columns")
    if service is None:
        raise ValueError("no service log sheet")
    return stations, list(rows_by_heading(service))


def add_service_log(station, service, days, messages):
    """Attach the client remarks and excluded times for this station."""
    for row in service:
        if str(row.get("site id", "")).upper() != station.id.upper():
            continue
        label = f"{station.id}: service log entry {row.get('entry') or '(no number)'}"
        day = as_date(row.get("date"))
        if day is None:
            messages.check(f"{label} has a date that cannot be read. It was not used.")
            continue
        if row.get("client remark"):
            station.remarks.setdefault(day, []).append(str(row["client remark"]))
        given = [row.get("exclude from"), row.get("exclude to")]
        if given == [None, None] or not days[0] - timedelta(1) <= day <= days[-1]:
            continue
        begin, finish = map(as_time, given)
        words = re.split(r"[^A-Z]+", str(row.get("sensors") or "").upper())
        words = [w for w in words if w and w != "AND"]
        if begin is None or finish is None or not words or \
                any(w not in SENSORS for w in words):
            messages.check(f"{label} ({day}) has excluded times or sensors that are not "
                           "clear, so NO readings were excluded for it. Correct the entry "
                           "and run again before sending.")
            continue
        last = day
        if finish <= begin:
            last = day + timedelta(days=1)
            messages.check(f"{label} ({day}) ends before it begins. It was taken to run "
                           "past midnight. Check the times before sending.")
        station.exclusions.append((to_utc(datetime.combine(day, begin)),
                                   to_utc(datetime.combine(last, finish)),
                                   set().union(*(SENSORS[w] for w in words))))


# ============================ Logger file and checks ============================

def to_number(text):
    """Number from the logger file, or None for NAN, blank or unreadable text."""
    try:
        value = float(text)
    except ValueError:
        return None
    return None if math.isnan(value) else value


class Record:
    """One 10-minute record: logged text, values in log units, and failures."""

    def __init__(self, start, stamp, raw):
        self.start, self.stamp, self.raw = start, stamp, raw
        self.value = {}        # field -> value in log units, before the checks
        self.failed = {}       # field -> first code that applies
        self.gust_at = None    # UTC

    def good(self, field):
        return None if field in self.failed else self.value.get(field)

    def fail(self, field, code):
        if self.value.get(field) is not None:
            self.failed.setdefault(field, code)


class LoggerFile:
    """A TOA5 file: one checked Record per period, and the repeats dropped."""

    def __init__(self, path, station, messages):
        self.records, self.repeats = {}, []
        try:
            with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
                rows = list(csv.reader(line.replace("\0", "") for line in f))
        except FileNotFoundError:
            raise StationProblem(f"the data file {path} was not found. Check that "
                                 "LoggerNet has collected it, and that the file name in "
                                 "the station register is right.") from None
        except OSError:
            raise StationProblem(f"the data file {path} could not be opened. It may be "
                                 "in use. Wait a few minutes and run again.") from None
        if len(rows) < 4 or not rows[0] or rows[0][0] != "TOA5" or "TIMESTAMP" not in rows[1]:
            raise StationProblem(f"the data file {path} is empty or is not a LoggerNet "
                                 "TOA5 file.")
        self.header, units = rows[1], rows[2]
        self.find_columns(units, path)

        plain = lambda text: re.sub(r"[^A-Z0-9]", "", text.upper())
        if len(rows[0]) < 2 or plain(rows[0][1]) != plain(station.id):
            messages.check(f"{station.id}: the data file says it comes from station "
                           f"'{rows[0][1] if len(rows[0]) > 1 else ''}'. Do not send this "
                           "log until the 'Data file' column of the register is confirmed.")
        self.read_records(rows, station, messages)
        self.ordered = [self.records[s] for s in sorted(self.records)]
        self.run_checks(station)

    def find_columns(self, units, path):
        self.column, self.convert = {}, {}
        for field, pattern in COLUMNS.items():
            found = [i for i, h in enumerate(self.header) if re.fullmatch(pattern, h, re.I)]
            if len(found) != 1:
                raise StationProblem(f"the {field.replace('_', ' ')} column was not found in "
                                     f"{path}. The logger program may have been changed.")
            self.column[field] = found[0]
            if field in UNITS:
                unit = units[found[0]].strip() if found[0] < len(units) else ""
                if unit.lower() not in UNITS[field]:
                    raise StationProblem(f"the unit '{unit}' for {self.header[found[0]]} in "
                                         f"{path} is not one this program knows.")
                self.convert[field] = UNITS[field][unit.lower()]

    def read_records(self, rows, station, messages):
        unreadable = odd_times = different = 0
        when = self.header.index("TIMESTAMP")
        for row in rows[4:]:
            if not row or row in rows[:4]:
                continue
            try:
                stamp = datetime.fromisoformat(row[when])
                if len(row) != len(self.header):
                    raise ValueError
            except (ValueError, IndexError):
                unreadable += 1
                continue
            if stamp.minute % 10 or stamp.second or stamp.microsecond:
                odd_times += 1
                continue
            start = stamp - station.clock - PERIOD
            record = Record(start, stamp, row)
            if start in self.records:
                self.repeats.append(record)
                different += row != self.records[start].raw
                continue
            for field, (factor, offset) in self.convert.items():
                logged = to_number(row[self.column[field]])
                record.value[field] = None if logged is None else logged * factor + offset
            try:
                at = datetime.fromisoformat(row[self.column["gust_time"]]) - station.clock
                if start <= at <= start + PERIOD:
                    record.gust_at = at
            except ValueError:
                pass
            self.records[start] = record
        if not self.records:
            raise StationProblem("the data file has no readable records in it.")
        for count, what in ((unreadable, "could not be read and were left out"),
                            (odd_times, "were not on a 10-minute time and were left out"),
                            (different, "were repeats with different values; the first "
                                        "copy was used")):
            if count:
                messages.check(f"{station.id}: {count} line(s) in the data file {what}. "
                               "Please tell the meteorologist.")

    def run_checks(self, station):
        """Section 3, in order, so that the first code that applies is the one kept."""
        for r in self.ordered:                                              # SERVICE
            for begin, finish, fields in station.exclusions:
                if r.start < finish and r.start + PERIOD > begin:
                    for field in fields:
                        r.fail(field, "SERVICE")
        for r in self.ordered:                                              # RANGE
            for field, (low, high) in RANGES.items():
                value = r.value[field]
                if value is not None and not low - 1e-9 <= value <= high + 1e-9:
                    r.fail(field, "RANGE")
            if r.good("rh") is not None:
                r.value["rh"] = min(r.value["rh"], 100.0)
        for r in self.ordered:                                              # RATIO
            mean, gust = r.good("speed"), r.value["gust"]
            if mean is not None and gust is not None and (
                    gust < mean - 1e-9 or
                    (mean >= RATIO_MIN_MEAN and gust > RATIO_MAX * mean + 1e-9)):
                r.fail("gust", "RATIO")
        moving = lambda r: (r.value["speed"] or 0) >= CALM                  # STUCK
        for run in self.identical_runs("dir", moving):
            for r in run:
                r.fail("dir", "STUCK")
        for run in self.identical_runs("speed", lambda r: True):
            for r in run:
                r.fail("speed", "STUCK")
                r.fail("gust", "STUCK")

    def identical_runs(self, field, counts):
        """Runs of six or more records in a row with the same logged value."""
        run, previous = [], None
        for r in self.ordered + [None]:
            value = r.value[field] if r and counts(r) else None
            if value is None or value != previous:
                if len(run) >= STUCK_RECORDS:
                    yield run
                run = []
            if value is not None:
                run.append(r)
            previous = value


# ============================ Hourly values and day summary ============================

def corrected_direction(record, station):
    logged = record.good("dir") if record else None
    return None if logged is None else (logged + station.correction) % 360


class Hour:
    def __init__(self, start, records, station):
        self.start = start
        good = lambda field: [r.good(field) for r in records
                              if r and r.good(field) is not None]
        average = lambda v: sum(v) / len(v) if len(v) >= MIN_GOOD else None
        self.mean, self.temp, self.rh = (average(good(f)) for f in ("speed", "temp", "rh"))
        rain = good("rain")
        self.rain = sum(rain) if len(rain) >= MIN_GOOD else None

        with_gust = [r for r in records if r and r.good("gust") is not None]
        self.good_gusts = len(with_gust)
        self.peak = max(with_gust, key=lambda r: r.good("gust"), default=None)

        self.calm = self.mean is not None and self.mean < CALM
        self.dir = None
        usable = [r for r in records if r and r.good("dir") is not None
                  and (r.good("speed") or 0) >= CALM]
        if self.mean is not None and not self.calm and len(usable) >= MIN_DIRECTIONS:
            angles = [(r.good("speed"), math.radians(corrected_direction(r, station)))
                      for r in usable]
            east = sum(w * math.sin(a) for w, a in angles)
            north = sum(w * math.cos(a) for w, a in angles)
            if math.hypot(east, north) > 1e-6:
                self.dir = math.degrees(math.atan2(east, north)) % 360

    def label(self):
        return clock(self.start + HOUR, self.start)

    def gust_time(self):
        return gust_time(self.peak)


def gust_time(record):
    if record is None or record.gust_at is None:
        return "M"
    return clock(record.gust_at, record.start)


class Day:
    """All the figures for one page."""

    def __init__(self, day, logger, station):
        self.day, self.station = day, station
        self.starts = day_starts(day)
        self.records = [logger.records.get(s) for s in self.starts]
        self.hours = [Hour(self.starts[i], self.records[i:i + 6], station)
                      for i in range(0, len(self.starts), 6)]
        got = [r for r in self.records if r]
        series = lambda field: [r for r in got if r.good(field) is not None]
        gusts, speeds = series("gust"), series("speed")
        temps = [r.good("temp") for r in series("temp")]
        rain = [r.good("rain") for r in series("rain")]
        self.peak = max(gusts, key=lambda r: r.good("gust"), default=None)
        self.top_mean = max(speeds, key=lambda r: r.good("speed"), default=None)
        self.over_caution, self.over_stop = (
            [r for r in gusts if rnd(r.good("gust"), 1) >= limit]
            for limit in (station.caution, station.stop))
        self.high, self.low = max(temps, default=None), min(temps, default=None)
        self.rain = sum(rain) if rain else None
        self.recovery = 100 * len(gusts) / len(self.starts)

    def summary(self):
        ends = lambda r: clock(r.start + PERIOD, r.start)
        count = lambda records: f"{len(records)} ({hours_minutes(len(records))})"
        peak, top, stops = self.peak, self.top_mean, self.over_stop
        bearing = direction_text(corrected_direction(peak, self.station))
        temps = "M" if self.high is None else \
            f"{show(self.high, 1)} / {show(self.low, 1)} °F"
        return [
            ("Peak gust", "M" if not peak else
             f"{show(peak.good('gust'), 1)} mph at {gust_time(peak)}, " +
             ("direction M" if bearing == "M" else f"from {bearing}")),
            ("Highest 10-minute mean", "M" if not top else
             f"{show(top.good('speed'), 1)} mph, period ending {ends(top)}"),
            ("10-minute periods at or above caution", count(self.over_caution)
             if peak else "M"),
            ("10-minute periods at or above stop", count(stops) if peak else "M"),
            ("First and last stop period", "M" if not peak else "None" if not stops
             else f"{ends(stops[0])}, one period only" if len(stops) == 1
             else f"{ends(stops[0])} and {ends(stops[-1])}"),
            ("Temperature, high and low", temps),
            ("Rain", "M" if self.rain is None else f"{show(self.rain, 2)} in"),
            ("Data recovery", f"{show(self.recovery, 1)}%")]

    def remarks(self):
        gaps = []
        for start, record in zip(self.starts, self.records):
            if record is None or record.good("gust") is None:
                if gaps and gaps[-1][1] == start:
                    gaps[-1][1] = start + PERIOD
                else:
                    gaps.append([start, start + PERIOD])
        parts = []
        if gaps:
            times = [f"{clock(a, a)} to {clock(b, b - PERIOD)}" for a, b in gaps]
            parts.append("No good gust reading " + ", ".join(times) + ".")
        parts += self.station.remarks.get(self.day, [])
        return " ".join(p if p[-1] in ".!?" else p + "." for p in parts) or "None."


# ============================ The page ============================

NAVY, GREY, PALE = "#16345a", "#8a8a8a", "#e6e9ee"
LEFT, RIGHT = 0.075, 0.925
LINE = {"family": "DejaVu Sans"}      # comes with matplotlib, so always present


def plot_line(ax, hours, values, wraps=False, **style):
    """A line that breaks at missing values. Single points between gaps get a dot.

    With wraps, a swing through north leaves at 360 and comes back at 0."""
    xs, ys, dots = [], [], []
    last = len(values) - 1
    for i, (x, y) in enumerate(zip(hours, values)):
        before = values[i - 1] if i else None
        if y is None:
            xs.append(x), ys.append(math.nan)
            continue
        if before is None and (i == last or values[i + 1] is None):
            dots.append((x, y))
        if wraps and before is not None and abs(y - before) > 180:
            up = before > y
            to_edge, from_edge = (360 - before, y) if up else (before, 360 - y)
            share = to_edge / (to_edge + from_edge) if to_edge + from_edge else 0.5
            cross = hours[i - 1] + (x - hours[i - 1]) * share
            xs += [cross, cross, cross]
            ys += [360, math.nan, 0] if up else [0, math.nan, 360]
        xs.append(x), ys.append(y)
    ax.plot(xs, ys, solid_joinstyle="round", **style)
    if dots:
        ax.plot(*zip(*dots), ls="none", marker="o", ms=2.4, mew=0, color=style["color"])


def draw_charts(fig, d):
    hours = [(i + 1) / 6 for i in range(len(d.starts))]
    values = lambda field: [r.good(field) if r else None for r in d.records]
    length = len(d.starts) / 6
    width = RIGHT - LEFT - 0.085
    wind = fig.add_axes([LEFT + 0.04, 0.557, width, 0.133])
    vane = fig.add_axes([LEFT + 0.04, 0.472, width, 0.070])

    gusts, means = values("gust"), values("speed")
    plot_line(wind, hours, means, color=GREY, lw=2.0, label="10-minute mean")
    plot_line(wind, hours, gusts, color="black", lw=0.9, label="Peak gust")
    top = max([d.station.stop * 1.15] + [v * 1.08 for v in gusts + means if v is not None])
    wind.set_ylim(0, top)
    wind.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(6, steps=[1, 2, 5, 10]))
    wind.set_ylabel("mph", fontsize=7)
    for limit, name, style in ((d.station.caution, "Caution", (0, (5, 3))),
                               (d.station.stop, "Stop", (0, (7, 2, 1.2, 2)))):
        wind.axhline(limit, color="black", lw=1.0, ls=style)
        wind.text(1.006, limit / top, f"{name}\n{limit:g} mph", fontsize=6.2, va="center",
                  transform=wind.transAxes, linespacing=1.0)
    wind.legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, fontsize=7,
                frameon=False, borderaxespad=0.1, handlelength=2.6)
    fig.text(LEFT, 0.697, "10-minute mean and peak gust", fontsize=8.5, weight="bold",
             color=NAVY)

    bearings = [corrected_direction(r, d.station) for r in d.records]
    plot_line(vane, hours, bearings, wraps=True, color="black", lw=0.9)
    vane.set_ylim(0, 360)
    vane.set_yticks([0, 90, 180, 270, 360], ["N", "E", "S", "W", "N"])
    vane.set_ylabel("Direction", fontsize=7)

    clocks = [d.starts[i] + utc_offset(d.starts[i]) for i in range(0, len(d.starts), 6)]
    even = [(i, f"{c:%H:%M}") for i, c in enumerate(clocks) if c.hour % 2 == 0]
    even.append((length, "24:00"))
    for ax in (wind, vane):
        ax.set_xlim(0, length)
        ax.set_xticks([x for x, _ in even], [t for _, t in even] if ax is vane else [])
        ax.set_xticks(range(int(length) + 1), minor=True)
        ax.tick_params(labelsize=6.5, length=2.5, pad=2)
        ax.tick_params(which="minor", length=1.5)
        ax.grid(color="#d0d0d0", lw=0.4)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_linewidth(0.6)


def draw_table(fig, d, top, bottom):
    heads = ["Hour\nending", "Mean\n(mph)", "Direction\n(deg)", "Direction",
             "Peak gust\n(mph)", "Gust\ntime", "Temp\n(°F)", "RH\n(%)", "Rain\n(in)"]
    widths = [1.15, 1, 1, 1, 1.1, 1.15, 1, 0.8, 0.9]
    edges = [LEFT]
    for w in widths:
        edges.append(edges[-1] + w * (RIGHT - LEFT) / sum(widths))
    middle = [(a + b) / 2 for a, b in zip(edges, edges[1:])]
    head = 0.026
    step = (top - head - bottom) / len(d.hours)

    fig.add_artist(Rectangle((LEFT, top - head), RIGHT - LEFT, head, fc=PALE, ec="none"))
    for x, text in zip(middle, heads):
        lines = text.split("\n")
        for i, word in enumerate(lines):
            y = top - head / 2 - 0.0032 + (0.0055 - 0.011 * i if len(lines) == 2 else 0)
            fig.text(x, y, word, ha="center", fontsize=7, weight="bold", color=NAVY)
    rule = lambda y, w, c: fig.add_artist(
        matplotlib.lines.Line2D([LEFT, RIGHT], [y, y], lw=w, color=c))
    rule(top, 0.8, NAVY), rule(top - head, 0.8, NAVY)
    for i, h in enumerate(d.hours):
        y = top - head - step * (i + 1)
        if h.dir is None:
            # One word across both direction columns
            bearing = [(middle[2] + middle[3]) / 2, "Calm" if h.calm else "M"]
        else:
            bearing = None
        few = "*" if 0 < h.good_gusts < MIN_GOOD else ""
        cells = [h.label(), show(h.mean, 1),
                 "" if bearing else str(whole_degrees(h.dir)),
                 "" if bearing else compass(h.dir),
                 show(h.peak.good("gust"), 1) + few if h.peak else "M", h.gust_time(),
                 show(h.temp, 1), show(h.rh, 0), show(h.rain, 2)]
        for x, text in list(zip(middle, cells)) + ([bearing] if bearing else []):
            fig.text(x, y + step * 0.5 - 0.0034, text, ha="center", fontsize=7.4)
        last = i == len(d.hours) - 1
        rule(y, 0.8 if last else 0.35, NAVY if last else "#b5b5b5")


def wrap_to_fit(text, lines):
    """Wrap the remarks, with smaller type if there are many of them."""
    for size in (8, 7.5, 7, 6.5, 6, 5.5, 5, 4.5, 4):
        wrapped = textwrap.wrap(text, int(830 / size))
        if len(wrapped) * size <= lines * 8:
            break
    return wrapped, size


def draw_page(d, logo):
    s = d.station
    fig = Figure(figsize=(8.5, 11))
    if logo is not None:
        ratio = logo.shape[0] / logo.shape[1]
        ax = fig.add_axes([LEFT, 0.918, 0.36, 0.36 * 8.5 * ratio / 11])
        ax.imshow(logo, interpolation="none"), ax.axis("off")
    else:
        fig.text(LEFT, 0.94, "POTRERO SITE WEATHER", fontsize=14, weight="bold", color=NAVY)
    fig.text(RIGHT, 0.957, "DAILY WIND LOG", fontsize=13, weight="bold", color=NAVY,
             ha="right")
    fig.text(RIGHT, 0.935, long_date(d.day), fontsize=10, weight="bold", ha="right")

    rows = [(("Site", f"{s.id}  {s.name}"), ("Sensor height", f"{s.height:g} ft above street")),
            (("Client", s.client), ("Caution gust", f"{s.caution:g} mph")),
            (None, ("Stop gust", f"{s.stop:g} mph"))]
    for i, (a, b) in enumerate(rows):
        y = 0.894 - i * 0.0155
        if a:
            fig.text(LEFT, y, a[0], fontsize=8, weight="bold")
            fig.text(LEFT + 0.065, y, a[1], fontsize=min(8, 8 * 72 / len(a[1])))
        fig.text(0.665, y, b[0], fontsize=8, weight="bold")
        fig.text(0.79, y, b[1], fontsize=8)

    fig.text(LEFT, 0.842, "Day summary", fontsize=8.5, weight="bold", color=NAVY)
    for i, (name, value) in enumerate(d.summary()):
        y = 0.8255 - i * 0.0152
        fig.text(LEFT, y, name, fontsize=8)
        fig.text(0.40, y, value, fontsize=8, weight="bold")

    draw_charts(fig, d)
    draw_table(fig, d, top=0.440, bottom=0.092)
    remarks, size = wrap_to_fit(d.remarks(), 3)
    fig.text(LEFT, 0.073, "Remarks", fontsize=8, weight="bold")
    for i, line in enumerate(remarks):
        fig.text(LEFT + 0.085, 0.073 - i * size * 1.2 / 792, line, fontsize=size)
    fig.text(LEFT, 0.030, "Times are local clock time. Winds are as measured at sensor "
             "height. Charts are plotted at the end of each 10-minute period.\n"
             "M = not enough good data. * = fewer than five good 10-minute gusts in "
             "the hour; the true peak may have been higher.",
             fontsize=6.5, style="italic", va="center", linespacing=1.3)
    return fig


# ============================ Output files ============================

def write_safely(path, write):
    """Write to a temporary name first, so a half-written file is never sent."""
    part = path.with_name(path.name + ".part")
    try:
        write(part)
        os.replace(part, path)
    except PermissionError:
        raise StationProblem(f"{path.name} could not be saved. It is probably open in "
                             "another window. Close it and run again.") from None
    except OSError as err:
        raise StationProblem(f"{path.name} could not be saved ({err.strerror}).") from None
    finally:
        if part.exists():
            try:
                part.unlink()
            except OSError:
                pass


def write_csv(path, heads, rows):
    def write(part):
        with open(part, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([heads] + rows)
    write_safely(path, write)


def write_pdf(path, pages, logo):
    def write(part):
        title = f"Daily wind log, {pages[0].station.id}"
        with PdfPages(part, metadata={"Title": title}) as pdf:
            for page in pages:
                pdf.savefig(draw_page(page, logo))
    with matplotlib.rc_context({"font.family": LINE["family"], "pdf.fonttype": 42}):
        write_safely(path, write)


HOURLY_HEADS = ["site_id", "date", "hour_ending_local", "hour_ending_utc", "mean_mph",
                "dir_deg", "gust_mph", "gust_time_local", "temp_f", "rh_pct", "rain_in",
                "good_gusts"]
EXCEPTION_HEADS = ["site_id", "period_end_local", "period_end_logger", "field",
                   "logged_value", "code"]


def hourly_rows(d):
    for h in d.hours:
        yield [d.station.id, d.day.isoformat(), h.label()[:5],
               f"{h.start + HOUR:%Y-%m-%d %H:%M}", show(h.mean, 1, ""),
               "" if h.dir is None else whole_degrees(h.dir),
               show(h.peak.good("gust"), 1, "") if h.peak else "",
               h.gust_time()[:5].replace("M", ""), show(h.temp, 1, ""),
               show(h.rh, 0, ""), show(h.rain, 2, ""), h.good_gusts]


def exception_rows(d, logger):
    """One row per value or record, in time order and then in logger column order."""
    repeats = {}
    for r in logger.repeats:
        repeats[r.start] = repeats.get(r.start, 0) + 1
    field_at = {logger.column[f]: f for f in FIELDS}
    for start, r in zip(d.starts, d.records):
        key = [d.station.id, str(start + utc_offset(start) + PERIOD),
               str(start + PERIOD + d.station.clock)]
        if r is None:
            yield key + ["", "", "MISSING"]
            continue
        for i, (head, text) in enumerate(zip(logger.header, r.raw)):
            code = r.failed.get(field_at.get(i))
            if i in field_at and r.value[field_at[i]] is None or \
                    text.strip().upper() in ("NAN", ""):
                code = "NAN"
            elif i == logger.column["batt"]:
                volts = to_number(text)
                code = "NAN" if volts is None else "LOWBATT" if volts < LOW_BATTERY else None
            if code:
                yield key + [head, text, code]
        for _ in range(repeats.get(start, 0)):
            yield key + ["", "", "REPEAT"]


# ============================ The run ============================

def process(row, service, days, args, logo, messages):
    """One station. Returns its hourly and exception rows."""
    station = Station(row)
    if station.in_service and station.in_service > days[-1]:
        messages.say(f"{station.id}  Not in service until {station.in_service}. No log made.")
        return [], []
    if station.in_service:
        days = [d for d in days if d >= station.in_service]
    if station.caution > station.stop:
        messages.check(f"{station.id}: the caution gust in the register is higher than the "
                       "stop gust. Correct it and run again before sending.")
    add_service_log(station, service, days, messages)
    logger = LoggerFile(args.data / station.file, station, messages)
    pages = [Day(day, logger, station) for day in days]

    last = logger.ordered[-1].start
    if last < pages[-1].starts[-1]:
        at = last + utc_offset(last)
        messages.check(f"{station.id}: the data file stops at {clock(last + PERIOD, last)} on "
                       f"{long_date(at.date())}. The log is blank after that. Collect the "
                       "station in LoggerNet and run again before sending.")
    hourly = [x for d in pages for x in hourly_rows(d)]
    exceptions = [x for d in pages for x in exception_rows(d, logger)]
    name = args.out / f"{station.id}_{args.start}_{args.end}.pdf"
    good = sum(1 for d in pages for r in d.records if r and r.good("gust") is not None)
    total = sum(len(d.starts) for d in pages)
    try:
        write_pdf(name, pages, logo)
        flagged = any(text.startswith(station.id + ":") for text in messages.checks)
        messages.say(f"{station.id}  {'MADE, BUT SEE BELOW' if flagged else 'OK'}. "
                     f"Pages: {len(pages)}. Good gusts: {show(100 * good / total, 1)}%. "
                     f"Exceptions: {len(exceptions)}. {name.name}")
    except StationProblem as problem:
        failed(station.id, problem, args, messages)
    return hourly, exceptions


def failed(site, problem, args, messages):
    messages.say(f"{site}  NO NEW LOG. See below.")
    text = f"{site}: no log was made, because {problem}"
    old = args.out / f"{site}_{args.start}_{args.end}.pdf"
    if old.exists():
        text += f" The {old.name} in the folder is from an earlier run. Do not send it."
    messages.check(text)


def read_dates(words):
    """First and last day from the command line. Yesterday if none are given."""
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    today = (now + utc_offset(now)).date()
    if not words:
        return today - timedelta(days=1), today - timedelta(days=1)
    try:
        days = [datetime.strptime(w, "%Y-%m-%d").date() for w in words]
    except ValueError:
        sys.exit("The date was not understood. Type dates as year-month-day, for example: "
                 "python wind_log.py 2026-10-05 2026-10-11")
    if len(days) > 2 or days[0] > days[-1]:
        sys.exit("Give one date, or the first date and then the last date.")
    if days[-1] > today:
        sys.exit(f"{days[-1]} is in the future. Check the dates and run again.")
    return days[0], days[-1]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")    # the Windows console is not UTF-8
    folder = lambda text: Path(text.strip('"'))     # a folder typed as "C:\\Data\\"
    parser = argparse.ArgumentParser(description="Make the daily wind logs.")
    parser.add_argument("dates", nargs="*", help="first and last day, like 2026-10-05")
    parser.add_argument("--register", type=folder, default=HERE / "station_register.xlsx",
                        help="the station register (default: beside this program)")
    parser.add_argument("--data", type=folder,
                        help="folder with the .dat files (default: beside the register)")
    parser.add_argument("--out", type=folder, default=HERE / "logs",
                        help="folder for the finished logs (default: logs)")
    args = parser.parse_args()
    args.start, args.end = read_dates(args.dates)
    args.data = args.data or args.register.resolve().parent
    days = [args.start + timedelta(days=i) for i in range((args.end - args.start).days + 1)]

    messages = Messages()
    try:
        args.out.mkdir(parents=True, exist_ok=True)
    except OSError:
        sys.exit(f"The folder {args.out} could not be made. No logs were made.")
    messages.say("Daily wind logs for " + long_date(args.start) +
                 ("" if args.start == args.end else " through " + long_date(args.end)))
    messages.say(f"Run on {datetime.now():%Y-%m-%d at %H:%M}. Files are in {args.out}")
    messages.say()

    hourly, exceptions = [], []
    try:
        stations, service = read_register(args.register)
    except FileNotFoundError:
        stations = []
        messages.check(f"No logs were made. The station register {args.register} was not found.")
    except Exception as err:
        stations = []
        messages.check(f"No logs were made. The station register {args.register} could not be "
                       f"read ({err}). If it is open in Excel, close it and run again.")

    logo = None
    if stations:
        places = [HERE / "PSW_logo.png", args.register.resolve().parent / "PSW_logo.png"]
        found = next((p for p in places if p.exists()), None)
        try:
            logo = mpimg.imread(str(found)) if found else None
        except Exception:
            found = None
        if not found:
            messages.check("The logo PSW_logo.png was not found beside the program, so the "
                           "pages show the company name in type instead.")
        known = {str(r.get("site id")).upper() for r in stations}
        for r in service:
            if str(r.get("site id")).upper() not in known:
                messages.check(f"Service log entry {r.get('entry')} is for "
                               f"'{r.get('site id')}', which is not in the register.")

    done = set()
    for row in stations:
        site, status = str(row.get("site id")), str(row.get("status") or "").lower()
        if status == "removed":
            continue
        if status != "active":
            messages.check(f"{site}: the Status in the register must be Active or Removed. "
                           "No log was made.")
            continue
        if site in done:
            messages.check(f"{site} is in the register twice. Only the first row was used.")
            continue
        done.add(site)
        try:
            h, e = process(row, service, days, args, logo, messages)
            hourly += h
            exceptions += e
        except StationProblem as problem:
            failed(site, problem, args, messages)
        except Exception as err:             # one station must never stop the others
            failed(site, "of a fault the program did not expect. Please tell the "
                   f"meteorologist. ({type(err).__name__}: {err})", args, messages)

    if stations:
        for name, heads, rows in (("hourly", HOURLY_HEADS, hourly),
                                  ("exceptions", EXCEPTION_HEADS, exceptions)):
            try:
                write_csv(args.out / f"{name}_{args.start}_{args.end}.csv", heads, rows)
            except StationProblem as problem:
                messages.check(str(problem))

    messages.say()
    if messages.checks:
        messages.say("CHECK THESE BEFORE SENDING:")
        for text in messages.checks:
            messages.say(textwrap.fill("- " + text, 88, subsequent_indent="  ",
                                       break_long_words=False, break_on_hyphens=False))
    else:
        messages.say("Finished. Nothing needs attention.")
    try:
        (args.out / "last_run.txt").write_text("\n".join(messages.lines) + "\n",
                                               encoding="utf-8")
    except OSError:
        print("(last_run.txt could not be saved.)")
    return 1 if messages.checks else 0


if __name__ == "__main__":
    sys.exit(main())
