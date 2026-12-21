"""
CVT on-board survey processing program.

Turns the raw on-board survey export into expanded records and the weekday
route table, following SP-014 revision 3.

To run it, type:   python cvt_onboard_survey.py settings_fall2025.ini

Needs Python 3.11 or later and openpyxl. Everything that changes from one
survey to the next is in the settings file; nothing in here needs editing.

Order of work
  1. read_settings, read_export, read_run_log, read_boardings
  2. match_to_trips      tie each interview to a trip, by tablet and time
  3. set_aside           tests, duplicates, off-schedule days, unusable records
  4. clean_answers       decode the answers and build the four measures
  5. expand              SP-014 sections 4 to 7
  6. route_table         SP-014 section 8, margins, low-income comparison
  7. write_*             the two .csv files and the workbook
"""

import configparser
import csv
import math
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# ---------------------------------------------------------------------------
# Fixed by SP-014 and the codebook
# ---------------------------------------------------------------------------
PERIODS = ["Early AM", "AM Peak", "Midday", "PM Peak", "Evening"]
PERIOD_STARTS = [(0, 0), (6, 0), (9, 0), (14, 30), (18, 0)]   # SP-014 section 3
DIRECTIONS = ["IB", "OB"]
LAST_QUESTION_NEEDED = 6                                      # SP-014 section 2

# Midpoint of each income band, by form version. None = open top band.
INCOME_MIDPOINT = {
    "1.0": {"1": 7500, "2": 20000, "3": 30000, "4": 42500, "5": 62500, "6": None},
    "1.1": {"1": 5000, "2": 12500, "3": 20000, "4": 30000, "5": 42500,
            "6": 62500, "7": None},
}
INCOME_BAND = {
    "1.0": {"1": "Under $15,000", "2": "$15,000 to $24,999",
            "3": "$25,000 to $34,999", "4": "$35,000 to $49,999",
            "5": "$50,000 to $74,999", "6": "$75,000 or more"},
    "1.1": {"1": "Under $10,000", "2": "$10,000 to $14,999",
            "3": "$15,000 to $24,999", "4": "$25,000 to $34,999",
            "5": "$35,000 to $49,999", "6": "$50,000 to $74,999",
            "7": "$75,000 or more"},
}
FORMS_WITH_BLANK_FOR_NONE = {"1.0"}    # "None" on questions 5 and 6 left blank

EXPORT_COLUMNS = [
    "INTERVIEW_ID", "FORM_VER", "DEVICE", "SURVEYOR", "START_TS", "END_TS",
    "SYNC_TS", "STATUS", "LAST_Q", "ROUTE_SEL", "DIR_SEL", "Q1_ORIG", "Q2_DEST",
    "Q3_FARE", "Q4_DAYS", "Q5_BEF", "Q5A_RT", "Q6_AFT", "Q6A_RT", "Q7_VEH",
    "Q8_HHSIZE", "Q9_INC", "Q10_HISP", "Q11_RACE", "Q12_AGE", "Q13_LANG",
    "RAFFLE_KEY"]
TRIP_COLUMNS = [
    "Assign", "Trip", "Date", "Surveyor", "Tablet", "Route", "Dir",
    "Sched start", "Actual start", "Actual end", "Interviews"]

MEASURES = [("MINORITY", "Minority %"),
            ("LOW_INCOME", "Low-income %"),
            ("NO_VEHICLE", "No vehicle %"),
            ("TWO_PLUS_CVT", "Two or more CVT buses %")]

YES, NO, CANT = "Yes, above", "No, below", "Survey can't settle it"
NOT_SURVEYED = "Not surveyed"


class Stop(Exception):
    """A problem the person running the program has to fix."""


class Report:
    """Collects what is shown on the screen and on the Run checks sheet."""

    def __init__(self):
        self.lines = []

    def add(self, kind, text):
        self.lines.append((kind, text))
        print(("  " if kind == "OK" else "  CHECK: " if kind == "CHECK" else "")
              + text)

    def ok(self, text):
        self.add("OK", text)

    def check(self, text):
        self.add("CHECK", text)

    def heading(self, text):
        print()
        self.add("", text)


# ---------------------------------------------------------------------------
# 1. Reading
# ---------------------------------------------------------------------------
def read_settings(path):
    if not os.path.exists(path):
        raise Stop("I can't find the settings file '%s'. Check the name, and that "
                   "you are in the folder that holds it." % path)
    cp = configparser.ConfigParser(interpolation=None, delimiters=("=",),
                                   comment_prefixes=("#",))
    try:
        with open(path, encoding="utf-8-sig") as f:
            cp.read_file(f)
    except (configparser.Error, UnicodeDecodeError) as err:
        raise Stop("The settings file could not be read: %s" % err)

    def get(section, key, blank_ok=False):
        if not cp.has_option(section, key):
            raise Stop("The settings file has no line '%s =' under [%s]."
                       % (key, section))
        value = cp.get(section, key).strip()
        if not value and not blank_ok:
            raise Stop("The setting '%s' is blank." % key)
        return value

    def number(section, key):
        value = get(section, key)
        try:
            return float(value)
        except ValueError:
            raise Stop("The setting '%s' should be a number, not '%s'."
                       % (key, value))

    def items(section, key, blank_ok=True):
        return [x.strip() for x in get(section, key, blank_ok).split(",")
                if x.strip()]

    a, b, c = "THIS SURVEY", "TABLETS AND CODEBOOK", "SP-014"
    s = {"folder": os.path.dirname(os.path.abspath(path)),
         "name": get(a, "survey_name"),
         "export": get(a, "export_file"), "run_log": get(a, "run_log_file"),
         "boardings": get(a, "boardings_file"),
         "office": set(items(b, "office_tablets")),
         "test": set(x.upper() for x in items(b, "test_surveyors")),
         "ahead_dst": number(b, "minutes_ahead_in_daylight_time"),
         "ahead_std": number(b, "minutes_ahead_in_standard_time"),
         "lead": number(b, "minutes_before_first_trip"),
         "not_cvt": set(x.upper() for x in items(b, "not_cvt_routes")),
         "max_hh": number(b, "largest_household_size"),
         "min_cell": number(c, "smallest_cell"),
         "max_times": number(c, "largest_factor_times"),
         "confidence": number(c, "margin_confidence") / 100.0,
         "extra": number(c, "low_income_each_extra")}
    s["tag"] = re.sub(r"[^A-Za-z0-9_-]", "", s["name"].replace(" ", ""))
    s["off_days"] = set()
    for text in items(a, "not_regular_weekday"):
        try:
            s["off_days"].add(datetime.strptime(text, "%Y-%m-%d").date())
        except ValueError:
            raise Stop("In the setting not_regular_weekday, '%s' is not a date "
                       "like 2025-11-11." % text)
    s["branches"] = {}
    for text in items(b, "branches"):
        left, _, right = text.partition("=")
        if not right.strip():
            raise Stop("In the setting branches, write each one like 11A=11.")
        s["branches"][left.strip().upper()] = right.strip()
    try:
        s["limits"] = [float(x) for x in items(c, "low_income_limits")]
    except ValueError:
        raise Stop("The setting low_income_limits should be eight numbers with "
                   "commas between them and no commas inside them.")
    if len(s["limits"]) != 8:
        raise Stop("The setting low_income_limits should have eight numbers; it "
                   "has %d." % len(s["limits"]))
    if not 0.5 < s["confidence"] < 1:
        raise Stop("The setting margin_confidence should be a percent such as 90.")
    for key in ("export", "run_log", "boardings"):
        s[key + "_path"] = os.path.join(s["folder"], s[key])
        if not os.path.exists(s[key + "_path"]):
            raise Stop("I can't find the file '%s'. It should be in the same folder "
                       "as the settings file: %s" % (s[key], s["folder"]))
    return s


def route_code(value, s):
    """Route as text, with branches folded together (11A and 11B become 11)."""
    text = str(value).strip().upper()
    if text.endswith(".0"):
        text = text[:-2]
    return s["branches"].get(text, text)


def read_export(s, rep):
    try:
        with open(s["export_path"], encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            names = [n.strip() for n in (reader.fieldnames or [])]
            reader.fieldnames = names
            rows = list(reader)
    except UnicodeDecodeError:
        raise Stop("The export is not a plain .csv file. Use the file as it came "
                   "from the survey contractor.")
    missing = [n for n in EXPORT_COLUMNS if n not in names]
    if missing:
        raise Stop("The export has no column called " + ", ".join(missing)
                   + ". The layout has changed or this is the wrong file.")
    if not rows:
        raise Stop("The export has no records in it.")
    for i, r in enumerate(rows):
        for n in EXPORT_COLUMNS:
            r[n] = (r[n] or "").strip()
        r["row"] = i + 2
        for n in ("START_TS", "END_TS", "SYNC_TS"):
            try:
                r[n + "_dt"] = datetime.strptime(r[n], "%Y-%m-%d %H:%M:%S")
            except ValueError:
                raise Stop("Row %d of the export has %s = '%s'. It should look like "
                           "2025-10-20 11:26:55. If the file was opened and saved in "
                           "Excel, go back to the original." % (r["row"], n, r[n]))
        try:
            r["last_q"] = int(r["LAST_Q"])
        except ValueError:
            raise Stop("Row %d of the export has LAST_Q = '%s', which is not a "
                       "number." % (r["row"], r["LAST_Q"]))
        if r["FORM_VER"] not in INCOME_MIDPOINT:
            raise Stop("Row %d of the export has form version '%s'. I know only %s. "
                       "The codes may have changed, so the program needs updating."
                       % (r["row"], r["FORM_VER"], " and ".join(INCOME_MIDPOINT)))
    rep.ok("Export: %s records." % format(len(rows), ","))
    return rows


def open_book(path):
    try:
        return openpyxl.load_workbook(path, data_only=True)
    except Exception as err:
        raise Stop("I could not open %s as an Excel workbook (%s)."
                   % (os.path.basename(path), err))


def to_time(value, where):
    """A time of day, whether Excel holds it as a time, a date or typed text."""
    if isinstance(value, datetime):
        return value.time()
    if isinstance(value, time):
        return value
    if isinstance(value, (int, float)) and 0 <= value < 1:
        minutes = int(round(value * 1440))
        return time(minutes // 60 % 24, minutes % 60)
    m = re.match(r"^\s*(\d{1,2}):(\d{2})(?::\d{2})?\s*([AaPp][Mm])?\s*$",
                 str(value))
    if m:
        hour, minute = int(m.group(1)), int(m.group(2))
        if m.group(3):
            hour = hour % 12 + (12 if m.group(3).lower() == "pm" else 0)
        if hour < 24 and minute < 60:
            return time(hour, minute)
    raise Stop("%s should be a time of day, but it is '%s'." % (where, value))


def to_date(value, where):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    for pattern in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
        try:
            return datetime.strptime(str(value).strip(), pattern).date()
        except ValueError:
            pass
    raise Stop("%s should be a date, but it is '%s'." % (where, value))


def period_of(t):
    return sum(1 for start in PERIOD_STARTS if (t.hour, t.minute) >= start) - 1


def read_run_log(s, rep):
    book = open_book(s["run_log_path"])
    if "Trips" not in book.sheetnames:
        raise Stop("The run log has no sheet called Trips.")
    rows = list(book["Trips"].iter_rows(values_only=True))
    head = [str(x).strip() if x is not None else "" for x in rows[0]]
    missing = [n for n in TRIP_COLUMNS if n not in head]
    if missing:
        raise Stop("The Trips sheet of the run log has no column called "
                   + ", ".join(missing) + ".")
    trips = []
    remark_dates = {}
    for i, values in enumerate(rows[1:], start=2):
        r = dict(zip(head, values))
        if r["Assign"] in (None, ""):
            continue
        where = "Run log, Trips sheet, row %d, %%s" % i
        day = to_date(r["Date"], where % "Date")
        sched = to_time(r["Sched start"], where % "Sched start")
        begin = datetime.combine(day, to_time(r["Actual start"],
                                              where % "Actual start"))
        end = datetime.combine(day, to_time(r["Actual end"], where % "Actual end"))
        if end < begin:
            end += timedelta(days=1)           # trip that runs past midnight
        direction = str(r["Dir"]).strip().upper()
        if direction not in DIRECTIONS:
            raise Stop((where % "Dir") + " should be IB or OB, not '%s'." % r["Dir"])
        try:
            order = int(r["Trip"])
            logged = int(r["Interviews"] or 0)
        except (TypeError, ValueError):
            raise Stop((where % "Trip and Interviews") + " should be whole numbers.")
        trips.append({
            "assign": str(r["Assign"]).strip(), "trip": order, "date": day,
            "surveyor": str(r["Surveyor"]).strip(),
            "tablet": str(r["Tablet"]).strip(),
            "route_logged": str(r["Route"]).strip().upper(),
            "route": route_code(r["Route"], s), "dir": direction, "sched": sched,
            "period": period_of(sched), "begin": begin, "end": end,
            "logged": logged})
        remark = str(r.get("Remarks") or "")
        if re.search(r"schedule|holiday|saturday|sunday", remark, re.I):
            remark_dates[day] = remark
    if not trips:
        raise Stop("The Trips sheet of the run log has no trips in it.")

    # Riders are also interviewed while the bus waits at the terminal, so a
    # trip's window opens when the trip before it ends.
    trips.sort(key=lambda t: (t["assign"], t["date"], t["trip"]))
    previous = None
    for t in trips:
        if previous and (previous["assign"], previous["date"]) == (t["assign"],
                                                                   t["date"]):
            if t["begin"] < previous["end"]:
                rep.check("Run log: %s trip %d starts before trip %d ends. Check the "
                          "times." % (t["assign"], t["trip"], previous["trip"]))
            t["opens"] = previous["end"] + timedelta(minutes=1)
        else:
            t["opens"] = t["begin"] - timedelta(minutes=s["lead"])
        # The log is to the minute, so the last minute counts in full.
        t["closes"] = t["end"] + timedelta(minutes=1)
        previous = t
    # A tablet's first trip of an assignment can't reach back into its last one.
    by_tablet = defaultdict(list)
    for t in trips:
        by_tablet[t["tablet"], t["date"]].append(t)
    for group in by_tablet.values():
        group.sort(key=lambda t: t["begin"])
        for one, two in zip(group, group[1:]):
            if two["opens"] < one["closes"] <= two["begin"]:
                two["opens"] = one["closes"]
    rep.ok("Run log: %d trips on %d assignments." %
           (len(trips), len(set(t["assign"] for t in trips))))

    if "Assignments" in book.sheetnames:
        rows = list(book["Assignments"].iter_rows(values_only=True))
        head = [str(x).strip() if x is not None else "" for x in rows[0]]
        if "Assign" in head and "Trips" in head:
            have = Counter(t["assign"] for t in trips)
            for values in rows[1:]:
                r = dict(zip(head, values))
                if r["Assign"] in (None, ""):
                    continue
                n = int(r["Trips"] or 0)
                got = have.get(str(r["Assign"]).strip(), 0)
                if n == 0 and got == 0:
                    rep.check("Assignment %s was not worked. Log says: %s" %
                              (r["Assign"], r.get("Status") or "no reason given"))
                elif n != got:
                    rep.check("Assignment %s should have %d trips; the Trips sheet "
                              "has %d." % (r["Assign"], n, got))

    for day in sorted(set(t["date"] for t in trips)):
        if day in s["off_days"]:
            continue
        if day.weekday() >= 5:
            rep.check("%s is a weekend day but is not in not_regular_weekday in the "
                      "settings file." % day)
        elif day in remark_dates:
            rep.check("The run log remark for %s says '%s'. If that was not regular "
                      "weekday service, add the date to not_regular_weekday in the "
                      "settings file and run again." % (day, remark_dates[day]))
    for day in sorted(s["off_days"]):
        if day not in set(t["date"] for t in trips):
            rep.check("not_regular_weekday lists %s, but the run log has no trips on "
                      "that date." % day)
    return trips


def read_boardings(s, rep):
    """Boardings by (route, direction, period). 'Both' and System are skipped."""
    book = open_book(s["boardings_path"])
    wanted = ["Route", "Name", "Dir"] + PERIODS
    sheet, at = None, None
    for ws in book:
        for i, values in enumerate(ws.iter_rows(values_only=True, max_row=30)):
            labels = [str(v).strip() if v is not None else "" for v in values]
            if all(w in labels for w in wanted):
                sheet, at, head = ws, i, labels
                break
        if sheet is not None:
            break
    if sheet is None:
        raise Stop("I can't find the heading row in the boardings file. It should "
                   "have the columns " + ", ".join(wanted) + ".")
    boardings, names, both, system = {}, {}, {}, None
    for values in list(sheet.iter_rows(values_only=True))[at + 1:]:
        r = dict(zip(head, values))
        if str(r["Route"]).strip() == "System":
            system = [r[p] for p in PERIODS]
        direction = str(r["Dir"] or "").strip()
        if direction not in DIRECTIONS + ["Both"]:
            continue
        route = route_code(r["Route"], s)
        names[route] = str(r["Name"]).strip()
        try:
            counts = [float(r[p] or 0) for p in PERIODS]
        except (TypeError, ValueError):
            raise Stop("Boardings file, route %s %s: a count is not a number."
                       % (route, direction))
        if direction == "Both":
            both[route] = counts
        else:
            for k, n in enumerate(counts):
                if (route, direction, k) in boardings:
                    raise Stop("Boardings file: route %s %s is there twice."
                               % (route, direction))
                boardings[route, direction, k] = n
    if not boardings:
        raise Stop("I found no IB or OB lines in the boardings file.")
    bad = [r for r in both if any(
        abs(both[r][k] - sum(boardings.get((r, d, k), 0) for d in DIRECTIONS)) > 2
        for k in range(5))]
    if bad:
        rep.check("Boardings file: the Both line does not equal IB plus OB for "
                  "route %s. IB and OB were used." % ", ".join(bad))
    if system and any(abs(float(system[k] or 0) - sum(
            v for (r, d, p), v in boardings.items() if p == k)) > 5
            for k in range(5)):
        rep.check("Boardings file: the System line does not equal the routes.")
    rep.ok("Boardings file: %d routes, %s average weekday boardings." %
           (len(names), format(round(sum(boardings.values())), ",")))
    return boardings, names


# ---------------------------------------------------------------------------
# 2. Tie each interview to a trip
# ---------------------------------------------------------------------------
def in_daylight_time(d):
    """US daylight saving time: second Sunday in March to first in November."""
    march = date(d.year, 3, 8)
    november = date(d.year, 11, 1)
    march += timedelta(days=(6 - march.weekday()) % 7)
    november += timedelta(days=(6 - november.weekday()) % 7)
    return march <= d < november


def match_to_trips(records, trips, s):
    for r in records:
        start = r["START_TS_dt"]
        ahead = s["ahead_dst"] if in_daylight_time(start.date()) else s["ahead_std"]
        r["bus_time"] = start - timedelta(minutes=ahead)
        r["trip"], r["matched_by"] = None, ""
        open_now = [t for t in trips if t["opens"] <= r["bus_time"] < t["closes"]]
        found = [t for t in open_now if t["tablet"] == r["DEVICE"]]
        if found:
            r["trip"], r["matched_by"] = found[-1], "tablet"
        elif r["DEVICE"] not in s["office"]:
            # Tablet swapped without a note in the log: try the surveyor's name.
            found = [t for t in open_now if t["surveyor"] == r["SURVEYOR"]]
            if found:
                r["trip"], r["matched_by"] = found[-1], "surveyor"


def check_match(records, trips, s, rep):
    field = [r for r in records if r["DEVICE"] not in s["office"]
             and r["SURVEYOR"].upper() not in s["test"]]
    tied = [r for r in field if r["trip"]]
    if not tied:
        raise Stop("No interview falls inside a trip in the run log. Check that the "
                   "export and the run log are from the same survey, and the tablet "
                   "clock settings.")
    share = len(tied) / len(field)
    text = ("%d of %d field records fall inside a trip in the run log, by tablet and "
            "time." % (len(tied), len(field)))
    (rep.ok if share >= 0.97 else rep.check)(
        text + ("" if share >= 0.97 else
                " That is low. The tablet clock settings may be wrong."))
    agree = sum(1 for r in tied if route_code(r["ROUTE_SEL"], s) == r["trip"]["route"]
                and r["DIR_SEL"] == r["trip"]["dir"]) / len(tied)
    if agree < 0.6:
        raise Stop("The route and direction picked on the tablets agree with the run log "
                   "for only %.0f%% of the records, so interviews are landing on the "
                   "wrong trips. Check the two minutes_ahead settings, and that the "
                   "export and the run log are from the same survey." % (100 * agree))
    text = ("The route and direction picked on the tablet agree with the trip for "
            "%.0f%% of them." % (100 * agree))
    (rep.ok if agree >= 0.85 else rep.check)(
        text + ("" if agree >= 0.85 else
                " That is low. The tablet clock settings may be wrong."))
    by_surveyor = sum(1 for r in tied if r["matched_by"] == "surveyor")
    if by_surveyor:
        rep.check("%d records came from a tablet the log does not show on that trip; "
                  "they were tied by surveyor and time." % by_surveyor)
    names = sum(1 for r in tied if r["SURVEYOR"] != r["trip"]["surveyor"])
    if names:
        rep.check("%d records have a different surveyor from the log." % names)


# ---------------------------------------------------------------------------
# 3. Set records aside
# ---------------------------------------------------------------------------
def mark_duplicates(records, rep):
    """A re-sent interview has the same tablet and the same start second.
    The copy that got furthest is kept; if they tie, the first to arrive."""
    groups = defaultdict(list)
    for r in records:
        groups[r["DEVICE"], r["START_TS"]].append(r)
    differ = 0
    for group in groups.values():
        group.sort(key=lambda r: (-r["last_q"], r["SYNC_TS_dt"], r["INTERVIEW_ID"]))
        keep = group[0]
        for r in group[1:]:
            r["copy_of"] = keep["INTERVIEW_ID"]
            if any(r[q] and r[q] != keep[q] for q in EXPORT_COLUMNS
                   if re.match(r"Q\d", q)):
                differ += 1
    if differ:
        rep.check("%d duplicates have an answer that differs from the copy that was "
                  "kept. Look at them in the list." % differ)


def set_aside(records, trips, s, rep):
    """Gives each record that can't be used one reason, the first that applies."""
    mark_duplicates(records, rep)
    usable, aside = [], []
    for r in records:
        day = r["bus_time"].date()
        if r["SURVEYOR"].upper() in s["test"]:
            group, why = "Test record", "Bench check, surveyor name " + r["SURVEYOR"]
        elif r["DEVICE"] in s["office"]:
            group = "Office tablet"
            why = ("Made on %s, the demo and training tablet that stays in the office"
                   % r["DEVICE"])
        elif r.get("copy_of"):
            group = "Duplicate upload"
            why = "Same tablet and start time as %s, which was kept" % r["copy_of"]
        elif day in s["off_days"]:
            group = "Not regular weekday service"
            why = "%s did not have regular weekday service" % day
        elif r["last_q"] < LAST_QUESTION_NEEDED:
            group = "Stopped before question 6"
            why = "Last question finished was %d" % r["last_q"]
        elif not r["trip"]:
            group = "No trip in the run log"
            why = ("No trip for tablet %s or surveyor %s at %s bus time"
                   % (r["DEVICE"], r["SURVEYOR"],
                      r["bus_time"].strftime("%Y-%m-%d %H:%M")))
        else:
            usable.append(r)
            continue
        r["aside"], r["why"] = group, why
        aside.append(r)
    counts = Counter(r["aside"] for r in aside)
    for name in ("Test record", "Office tablet", "Duplicate upload",
                 "Not regular weekday service", "Stopped before question 6",
                 "No trip in the run log"):
        rep.ok("Set aside, %s: %d" % (name[0].lower() + name[1:], counts[name]))
    rep.ok("Usable records: %s" % format(len(usable), ","))
    if not usable:
        raise Stop("No usable records are left.")

    seen = Counter(id(r["trip"]) for r in records if r["trip"]
                   and not r.get("copy_of") and r["DEVICE"] not in s["office"]
                   and r["SURVEYOR"].upper() not in s["test"])
    off = [(t, seen[id(t)]) for t in trips if seen[id(t)] != t["logged"]]
    text = ("Interviews per trip agree with the log's own count on %d of %d trips "
            "(log %s, export %s without duplicates)."
            % (len(trips) - len(off), len(trips),
               format(sum(t["logged"] for t in trips), ","),
               format(sum(seen.values()), ",")))
    (rep.ok if len(off) <= 0.05 * len(trips) else rep.check)(text)
    if off:
        rep.ok("Trips that differ: " + "; ".join(
            "%s trip %d, log %d, export %d" % (t["assign"], t["trip"], t["logged"], n)
            for t, n in off[:15]) + ("; and more" if len(off) > 15 else ""))
    return usable, aside


# ---------------------------------------------------------------------------
# 4. Clean the answers and build the measures (True, False, or None = no answer)
# ---------------------------------------------------------------------------
def clean_answers(usable, names, s, rep):
    changes = []
    allowed = {"Q7_VEH": set("01239"), "Q10_HISP": set("129")}
    unknown_routes = Counter()

    def change(r, action, field, was, now, why):
        changes.append((r, action, field, was, now, why))

    for r in usable:
        t = r["trip"]
        # Route and direction come from the trip, not from what the tablet showed.
        if (route_code(r["ROUTE_SEL"], s), r["DIR_SEL"]) != (t["route"], t["dir"]):
            change(r, "Corrected", "ROUTE, DIR", r["ROUTE_SEL"] + " " + r["DIR_SEL"],
                   t["route_logged"] + " " + t["dir"],
                   "Tablet still showed another trip. By its time this is %s trip %d "
                   "in the run log" % (t["assign"], t["trip"]))
        if r["matched_by"] == "surveyor":
            change(r, "Corrected", "DEVICE", r["DEVICE"], t["tablet"],
                   "Tablet not in the log for this trip. Tied by surveyor and time")

        # Codes that are not in the codebook count as no answer.
        for field, codes in allowed.items():
            if r[field] and r[field] not in codes:
                change(r, "Corrected", field, r[field], "", "Not a code in the codebook")
                r[field] = ""
        races = [x.strip() for x in r["Q11_RACE"].split(";") if x.strip()]
        if any(x not in set("123459") for x in races):
            change(r, "Corrected", "Q11_RACE", r["Q11_RACE"], "",
                   "Not a code in the codebook")
            r["Q11_RACE"], races = "", []
        if r["Q9_INC"] and r["Q9_INC"] != "99" and (
                r["Q9_INC"] not in INCOME_MIDPOINT[r["FORM_VER"]]):
            change(r, "Corrected", "Q9_INC", r["Q9_INC"], "",
                   "Not an income code on form " + r["FORM_VER"])
            r["Q9_INC"] = ""

        # Questions 5 and 6. On form 1.0 "None" was stored as a blank.
        blanks = [f for f in ("Q5_BEF", "Q6_AFT") if r[f] == ""]
        if blanks and r["FORM_VER"] in FORMS_WITH_BLANK_FOR_NONE:
            for f in blanks:
                r[f] = "0"
            change(r, "Recoded", ", ".join(blanks), "blank", "0",
                   "Form 1.0 stored \"None\" as a blank")
        others, not_surveyed, known = 0, 0, True
        for count, listed in (("Q5_BEF", "Q5A_RT"), ("Q6_AFT", "Q6A_RT")):
            if r[count] in ("", "99"):
                known = False
                continue
            try:
                n = int(r[count])
            except ValueError:
                change(r, "Corrected", count, r[count], "", "Not a number")
                r[count], known = "", False
                continue
            codes = [route_code(x, s) for x in r[listed].split(";") if x.strip()]
            foreign = sum(1 for x in codes if x in s["not_cvt"])
            others += max(n - foreign, 0)
            not_surveyed += sum(1 for x in codes if x in names
                                and x not in s["surveyed"])
            for x in codes:
                if x not in names and x not in s["not_cvt"]:
                    unknown_routes[x] += 1
        # CVT_BUSES is None when the rider did not know. cvt_at_least is what
        # the rider did tell us.
        r["cvt_at_least"] = 1 + others
        r["CVT_BUSES"] = 1 + others if known else None
        r["surveyed_at_least"] = max(1, 1 + others - not_surveyed)
        r["TWO_PLUS_CVT"] = (1 + others >= 2) if known else None

        # No vehicle
        r["NO_VEHICLE"] = None if r["Q7_VEH"] in ("", "9") else r["Q7_VEH"] == "0"

        # Minority (FTA C 4702.1B): everyone except White alone, not Hispanic.
        # "Yes" to question 10 settles it even if the rider skipped race.
        groups = set(races) - {"9"}
        if r["Q10_HISP"] == "1" or groups & set("2345"):
            r["MINORITY"] = True
        elif r["Q10_HISP"] == "2" and groups == {"1"}:
            r["MINORITY"] = False
        else:
            r["MINORITY"] = None

        # Low-income. Needs both household size and income.
        size = None
        if r["Q8_HHSIZE"] not in ("", "99"):
            try:
                size = int(r["Q8_HHSIZE"])
            except ValueError:
                size = 0
            if not 1 <= size <= s["max_hh"]:
                change(r, "Corrected", "Q8_HHSIZE", r["Q8_HHSIZE"], "",
                       "Not a believable household size. Treated as no answer")
                r["Q8_HHSIZE"], size = "", None
        r["INCOME_BAND"], r["INCOME_MIDPOINT"], r["LOW_INCOME_LIMIT"] = "", "", ""
        has_income = r["Q9_INC"] not in ("", "99")
        if size:
            r["LOW_INCOME_LIMIT"] = (s["limits"][min(size, 8) - 1]
                                     + s["extra"] * max(size - 8, 0))
        if has_income:
            r["INCOME_BAND"] = INCOME_BAND[r["FORM_VER"]][r["Q9_INC"]]
            middle = INCOME_MIDPOINT[r["FORM_VER"]][r["Q9_INC"]]
            r["INCOME_MIDPOINT"] = "" if middle is None else middle
        if size and has_income:
            r["LOW_INCOME"] = middle is not None and middle <= r["LOW_INCOME_LIMIT"]
        else:
            r["LOW_INCOME"] = None

    for code, n in sorted(unknown_routes.items()):
        rep.check("Route code '%s' in questions 5A/6A (%d times) is not in the "
                  "boardings file or in not_cvt_routes. It was counted as a CVT bus."
                  % (code, n))
    kinds = Counter(c[2] if c[1] == "Corrected" else "form 1.0 blanks" for c in changes)
    rep.ok("Usable records corrected: " + (", ".join(
        "%s %d" % (k, n) for k, n in sorted(kinds.items()) if k != "form 1.0 blanks")
        or "none"))
    if kinds["form 1.0 blanks"]:
        rep.ok("Form 1.0 records where a blank on question 5 or 6 was read as "
               "\"None\": %d" % kinds["form 1.0 blanks"])
    return changes


# ---------------------------------------------------------------------------
# 5. Expansion (SP-014 sections 4 to 7)
# ---------------------------------------------------------------------------
class Cell:
    def __init__(self, route, parts, boardings, records):
        self.route, self.parts = route, set(parts)    # parts: (direction, period)
        self.boardings, self.n = boardings, records
        self.total = boardings                        # boardings it stands for

    def join(self, other):
        self.parts |= other.parts
        self.boardings += other.boardings
        self.n += other.n
        self.total = self.boardings

    def periods(self):
        return sorted(set(p for _, p in self.parts))

    def label(self):
        ps = self.periods()
        text = PERIODS[ps[0]] + (" to " + PERIODS[ps[-1]] if len(ps) > 1 else "")
        ds = sorted(set(d for d, _ in self.parts))
        return "%s %s %s" % (self.route, "+".join(ds), text)


def build_cells(route, boardings, counts, min_cell):
    """SP-014 section 5: combine small cells within one route."""
    groups = []                        # one list of cells per period, in time order
    for k in range(len(PERIODS)):
        cells = [Cell(route, [(d, k)], boardings.get((route, d, k), 0),
                      counts.get((route, d, k), 0)) for d in DIRECTIONS]
        cells = [c for c in cells if c.boardings or c.n]
        if len(cells) == 2 and (min(c.n for c in cells) < min_cell
                                or min(c.boardings for c in cells) == 0):
            cells[0].join(cells[1])
            cells = cells[:1]
        if cells:
            groups.append(cells)

    def size(group):
        return sum(c.n for c in group)

    while len(groups) > 1 and any(size(g) < min_cell for g in groups):
        i = min(range(len(groups)), key=lambda j: size(groups[j]))
        near = [j for j in (i - 1, i + 1) if 0 <= j < len(groups)]
        j = min(near, key=lambda q: size(groups[q]))
        merged = None
        for c in groups[min(i, j)] + groups[max(i, j)]:
            if merged is None:
                merged = c
            else:
                merged.join(c)
        groups[min(i, j)] = [merged]
        del groups[max(i, j)]
    return [c for g in groups for c in g]


def limit_factors(cells, cap, rep):
    """SP-014 section 6, keeping the route's total (section 7).
    A cell over the limit is held at the limit. The boardings it can't carry go
    to the nearest records of the same route: the opposite direction in the same
    period first, then the next period."""
    route = cells[0].route
    n = sum(c.n for c in cells)
    total = sum(c.boardings for c in cells)
    if total > cap * n:
        for c in cells:
            c.total = total * c.n / n
        rep.check("Route %s has too few usable records (%d) for its %s boardings. Its "
                  "factor is %.2f, over the limit of %.2f, because the route's total "
                  "can't be met any other way." %
                  (route, n, format(round(total), ","), total / n, cap))
        return
    for c in sorted(cells, key=lambda c: -c.boardings / c.n):
        left = c.total - cap * c.n
        if left <= 1e-9:
            continue
        c.total = cap * c.n
        rep.check("Route cell %s: factor would be %.2f (%s boardings, %d records). "
                  "Held at the limit of %.2f; the other %.0f boardings are carried by "
                  "the route's nearest records." %
                  (c.label(), c.boardings / c.n, format(round(c.boardings), ","), c.n,
                   cap, left))

        def distance(other):
            return min(abs(p - q) for p in c.periods() for q in other.periods())
        for step in range(len(PERIODS)):
            near = [o for o in cells if o is not c and distance(o) == step
                    and o.total < cap * o.n]
            room = sum(cap * o.n - o.total for o in near)
            if room <= 0:
                continue
            give = min(left, room)
            for o in near:
                o.total += give * (cap * o.n - o.total) / room
            left -= give
            if left <= 1e-9:
                break


def expand(usable, boardings, s, rep):
    counts = Counter((r["trip"]["route"], r["trip"]["dir"], r["trip"]["period"])
                     for r in usable)
    routes = sorted(set(k[0] for k in counts), key=route_order)
    total = sum(v for (r, d, p), v in boardings.items() if r in routes)
    average = total / len(usable)
    cap = s["max_times"] * average
    rep.ok("Average factor %.3f (%s boardings on surveyed routes / %s records). "
           "Largest factor allowed %.3f." % (average, format(round(total), ","),
                                             format(len(usable), ","), cap))
    cells = []
    for route in routes:
        mine = build_cells(route, boardings, counts, s["min_cell"])
        limit_factors(mine, cap, rep)
        cells += mine
    where = {(c.route, d, p): c for c in cells for d, p in c.parts}
    for r in usable:
        t = r["trip"]
        c = where[t["route"], t["dir"], t["period"]]
        r["cell"], r["WEIGHT"] = c, c.total / c.n
    for route in routes:
        want = sum(v for k, v in boardings.items() if k[0] == route)
        got = sum(r["WEIGHT"] for r in usable if r["trip"]["route"] == route)
        if abs(want - got) > 0.01:
            raise Stop("Internal check failed: route %s expands to %.1f, not %.1f."
                       % (route, got, want))
    rep.ok("Every route's expanded records add up to its boardings.")

    # One-way trips. A trip with three surveyed buses could have been picked up
    # on any of the three, so each of its records stands for a third of a trip.
    # Riders who did not know get the average of riders with as many or more.
    known = [r for r in usable if r["CVT_BUSES"] is not None]
    for r in usable:
        if r["CVT_BUSES"] is not None:
            share = 1.0 / r["surveyed_at_least"]
        else:
            like = [q for q in known if q["surveyed_at_least"]
                    >= r["surveyed_at_least"]]
            weight = sum(q["WEIGHT"] for q in like)
            share = (sum(q["WEIGHT"] / q["surveyed_at_least"] for q in like) / weight
                     if weight else 1.0 / r["surveyed_at_least"])
        r["TRIP_WEIGHT"] = r["WEIGHT"] * share
    return cells, routes, counts, average, cap


def route_order(route):
    m = re.match(r"\d+", route)
    return (int(m.group()) if m else 10 ** 6, route)


# ---------------------------------------------------------------------------
# 6. Percentages, margins and the low-income comparison
# ---------------------------------------------------------------------------
def t_value(confidence, df):
    """Student's t for a two-sided interval, by integrating the density."""
    c = math.exp(math.lgamma((df + 1) / 2.0) - math.lgamma(df / 2.0)) / math.sqrt(
        math.pi)

    def inside(t):
        top, steps = math.atan(t / math.sqrt(df)), 400
        h = top / steps
        total = 1 + math.cos(top) ** (df - 1)
        for i in range(1, steps):
            total += (4 if i % 2 else 2) * math.cos(i * h) ** (df - 1)
        return 2 * c * total * h / 3
    low, high = 0.0, 700.0
    for _ in range(80):
        mid = (low + high) / 2
        low, high = (mid, high) if inside(mid) < confidence else (low, mid)
    return (low + high) / 2


def estimate(records, field, weight):
    """Weighted share, and each record's pull on it (for the margin)."""
    answered = [r for r in records if r[field] is not None]
    total = sum(r[weight] for r in answered)
    if not total:
        return None
    share = sum(r[weight] for r in answered if r[field]) / total
    pull = {id(r): r[weight] * ((1.0 if r[field] else 0.0) - share) / total
            for r in answered}
    buses = set(r["trip"]["assign"] for r in answered)
    return {"share": share, "pull": pull, "n": len(answered), "buses": buses}


def margin(pull, records, buses, confidence):
    """Margin that treats the assignment as the unit that was drawn, because
    riders on one bus are alike. None if only one assignment was worked.
    Never smaller than if every rider had been drawn separately."""
    m = len(buses)
    if m < 2:
        return None
    by_bus = defaultdict(float)
    alone = 0.0
    for r in records:
        x = pull.get(id(r), 0.0)
        by_bus[r["trip"]["assign"]] += x
        alone += x * x
    together = sum(x * x for x in by_bus.values()) * m / (m - 1.0)
    return t_value(confidence, m - 1) * math.sqrt(max(together, alone))


def route_table(usable, routes, boardings, s):
    table = {"routes": {}, "system": {}}
    for field, _ in MEASURES:
        whole = estimate(usable, field, "TRIP_WEIGHT")
        if whole is None:
            raise Stop("No rider answered the questions behind " + field + ".")
        whole["margin"] = margin(whole["pull"], usable, whole["buses"],
                                 s["confidence"])
        table["system"][field] = whole
    table["trips"] = sum(r["TRIP_WEIGHT"] for r in usable)
    low = table["system"]["LOW_INCOME"]
    by_boarding = estimate(usable, "LOW_INCOME", "WEIGHT")     # for information
    for route in routes:
        mine = [r for r in usable if r["trip"]["route"] == route]
        line = {"n": len(mine), "assignments": len(set(r["trip"]["assign"]
                                                       for r in mine)),
                "boardings": sum(v for k, v in boardings.items() if k[0] == route)}
        for field, _ in MEASURES:
            e = estimate(mine, field, "WEIGHT")
            if e:
                e["margin"] = margin(e["pull"], mine, e["buses"], s["confidence"])
            line[field] = e
        # The route is part of the system, so the margin is worked out on the
        # difference itself rather than by comparing two separate margins.
        e = line["LOW_INCOME"]
        line["gap"], line["gap_margin"], line["answer"] = compare(
            e, low, usable, s["confidence"])
        line["answer_boardings"] = compare(e, by_boarding, usable,
                                           s["confidence"])[2]
        table["routes"][route] = line
    table["by_boarding"] = by_boarding["share"]
    return table


def compare(e, system, usable, confidence):
    """Difference between a route and the system, its margin, and the answer."""
    if not e:
        return None, None, CANT
    gap = e["share"] - system["share"]
    if len(e["buses"]) < 2:
        return gap, None, CANT
    pull = {id(r): e["pull"].get(id(r), 0.0) - system["pull"].get(id(r), 0.0)
            for r in usable}
    give = gap_margin(pull, usable, e["buses"], confidence)
    return gap, give, YES if gap > give else NO if gap < -give else CANT


def gap_margin(pull, usable, buses, confidence):
    m = len(buses)
    by_bus = defaultdict(float)
    alone = 0.0
    for r in usable:
        x = pull[id(r)]
        by_bus[r["trip"]["assign"]] += x
        alone += x * x
    everyone = len(by_bus)
    together = sum(x * x * (m / (m - 1.0) if bus in buses
                            else everyone / (everyone - 1.0))
                   for bus, x in by_bus.items())
    return t_value(confidence, m - 1) * math.sqrt(max(together, alone))


# ---------------------------------------------------------------------------
# 7. Writing
# ---------------------------------------------------------------------------
def save(path, how):
    try:
        how(path)
    except PermissionError:
        raise Stop("I can't write %s. If it is open in Excel, close it and run "
                   "again." % os.path.basename(path))


def write_csv(path, head, rows):
    def how(p):
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            out = csv.writer(f)
            out.writerow(head)
            out.writerows(rows)
    save(path, how)


def write_clean(path, usable):
    def yes_no(x):
        return "" if x is None else int(x)
    head = ["INTERVIEW_ID", "ASSIGN", "LOG_TRIP", "SERVICE_DATE", "ROUTE", "BRANCH", "DIR",
            "SCHED_START", "PERIOD", "BUS_TIME", "WEIGHT_CELL", "WEIGHT",
            "TRIP_WEIGHT", "MINORITY", "LOW_INCOME", "NO_VEHICLE", "TWO_PLUS_CVT",
            "CVT_BUSES", "INCOME_BAND", "INCOME_MIDPOINT", "LOW_INCOME_LIMIT"]
    keep = [c for c in EXPORT_COLUMNS if c not in ("INTERVIEW_ID", "RAFFLE_KEY")]
    rows = []
    for r in sorted(usable, key=lambda r: r["INTERVIEW_ID"]):
        t = r["trip"]
        limit = r["LOW_INCOME_LIMIT"]
        rows.append(
            [r["INTERVIEW_ID"], t["assign"], t["trip"], t["date"].isoformat(),
             t["route"], t["route_logged"], t["dir"], t["sched"].strftime("%H:%M"),
             PERIODS[t["period"]], r["bus_time"].strftime("%Y-%m-%d %H:%M:%S"),
             r["cell"].label(), "%.6f" % r["WEIGHT"], "%.6f" % r["TRIP_WEIGHT"]]
            + [yes_no(r[f]) for f, _ in MEASURES]
            + ["" if r["CVT_BUSES"] is None else r["CVT_BUSES"], r["INCOME_BAND"],
               r["INCOME_MIDPOINT"], "" if limit == "" else int(limit)]
            + [r[c] for c in keep])
    write_csv(path, head + keep, rows)


def write_list(path, aside, changes):
    head = ["INTERVIEW_ID", "ACTION", "CATEGORY_OR_FIELD", "WAS", "NOW", "REASON",
            "TABLET", "SURVEYOR", "TABLET_START", "TABLET_ROUTE", "TABLET_DIR"]

    def tail(r):
        return [r["DEVICE"], r["SURVEYOR"], r["START_TS"], r["ROUTE_SEL"],
                r["DIR_SEL"]]
    rows = [[r["INTERVIEW_ID"], "Set aside", r["aside"], "", "", r["why"]] + tail(r)
            for r in sorted(aside, key=lambda r: r["INTERVIEW_ID"])]
    for action in ("Corrected", "Recoded"):
        rows += [[r["INTERVIEW_ID"], a, field, was, now, why] + tail(r)
                 for r, a, field, was, now, why in
                 sorted(changes, key=lambda c: c[0]["INTERVIEW_ID"]) if a == action]
    write_csv(path, head, rows)


def write_table(path, table, usable, routes, names, boardings, counts, cells, average,
                cap, s, rep):
    book = openpyxl.Workbook()
    bold = Font(name="Calibri", size=11, bold=True)
    fill = PatternFill("solid", fgColor="DCE3EF")
    line_above = Border(top=Side(style="thin"))
    wrap = Alignment(wrap_text=True, vertical="center", horizontal="left",
                     indent=1)
    beside = Alignment(horizontal="left", indent=1)

    def header(ws, row, labels, height=46):
        for k, text in enumerate(labels, start=1):
            c = ws.cell(row, k, text)
            c.font, c.fill, c.alignment = bold, fill, Alignment(
                wrap_text=True, vertical="center",
                horizontal="left" if k <= 2 else "right")
        ws.row_dimensions[row].height = height

    def page(ws, widths):
        for k, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(k)].width = w
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    # --- Route table, in the 2022 layout plus one column
    ws = book.active
    ws.title = "Route table"
    percent = "%g" % (100 * s["confidence"])
    ws["A1"] = "Cienega Valley Transit - On-board survey, %s - Route table" % s["name"]
    ws["A1"].font = Font(name="Calibri", size=12, bold=True)
    ws["A2"] = "Weekday. Percent, with %s%% margin of error (+/- points)." % percent
    labels = ["Route", "Name", "Usable records", "Average weekday boardings"]
    for _, text in MEASURES:
        labels += [text, "+/-"]
    labels.append("Low-income share above system's?")
    header(ws, 4, labels)
    ws.cell(4, 13).alignment = wrap
    row = 5

    def numbers(row, first, second, n, total, stats, answer):
        ws.cell(row, 1, first).alignment = Alignment(horizontal="left")
        ws.cell(row, 2, second)
        ws.cell(row, 3, n).number_format = "#,##0"
        ws.cell(row, 4, round(total)).number_format = "#,##0"
        col = 5
        for e in stats:
            values = (("n/a", "n/a") if not e else
                      (round(100 * e["share"], 1), "n/a" if e["margin"] is None
                       else round(100 * e["margin"], 1)))
            for v in values:
                c = ws.cell(row, col, v)
                c.number_format = "0.0"
                c.alignment = Alignment(horizontal="right")
                col += 1
        ws.cell(row, 13, answer).alignment = beside

    unsurveyed = [r for r in names if r not in routes]
    one_bus = []
    for route in sorted(names, key=route_order):
        shown = int(route) if route.isdigit() else route
        if route in unsurveyed:
            total = sum(v for k, v in boardings.items() if k[0] == route)
            numbers(row, shown, names[route], 0, total, [None] * 4, NOT_SURVEYED)
        else:
            x = table["routes"][route]
            numbers(row, shown, names[route], x["n"], x["boardings"],
                    [x[f] for f, _ in MEASURES], x["answer"])
            if x["assignments"] < 2:
                one_bus.append(route)
        row += 1
    total = sum(v for k, v in boardings.items() if k[0] in routes)
    numbers(row, "System", "One-way trips: " + format(int(round(table["trips"], -1)),
                                                      ","),
            len(usable), total, [table["system"][f] for f, _ in MEASURES], None)
    for k in range(1, 14):
        ws.cell(row, k).font, ws.cell(row, k).border = bold, line_above
    notes = ["Route lines are percent of boardings. System line is percent of one-way "
             "trips."]
    for route in sorted(unsurveyed, key=route_order):
        n = sum(v for k, v in boardings.items() if k[0] == route)
        notes.append("Route %s was not surveyed. Its %s boardings are not in the "
                     "System line." % (route, format(round(n), ",")))
    for route in one_bus:
        notes.append("Route %s: every record comes from one bus on one day, so no margin "
                     "can be worked out." % route)
    notes.append("\"%s\" means the difference from the system is smaller than its %s%% "
                 "margin, or has no margin. It does not mean the share is low."
                 % (CANT, percent))
    notes.append("Margins allow for riders on one bus being alike, so they are wider "
                 "than the simple margins in the fall 2022 table.")
    for k, text in enumerate(notes):
        ws.cell(row + 2 + k, 1, text)
    page(ws, [9, 24, 10, 13, 11, 7, 13.5, 7, 13.5, 7, 13.5, 7, 25])
    ws.freeze_panes = "C5"

    # --- Low-income comparison
    ws = book.create_sheet("Low-income test")
    ws["A1"] = "How the last column of the route table was decided"
    ws["A1"].font = Font(name="Calibri", size=12, bold=True)
    ws["A2"] = ("A route is above (or below) the system when the difference is larger "
                "than its %s%% margin." % percent)
    header(ws, 4, ["Route", "Name", "Assignments worked", "Records with an answer",
                   "Route low-income %", "System low-income %", "Difference, points",
                   "Margin of the difference", "Above the system's?",
                   "Answer if the system share is per boarding"])
    ws.cell(4, 9).alignment = ws.cell(4, 10).alignment = wrap
    row = 5
    for route in routes:
        x = table["routes"][route]
        e = x["LOW_INCOME"]
        values = [int(route) if route.isdigit() else route, names[route],
                  x["assignments"], e["n"] if e else 0,
                  round(100 * e["share"], 1) if e else "n/a",
                  round(100 * table["system"]["LOW_INCOME"]["share"], 1),
                  round(100 * x["gap"], 1) if e else "n/a",
                  "n/a" if x["gap_margin"] is None else round(100 * x["gap_margin"], 1),
                  x["answer"], x["answer_boardings"]]
        for k, v in enumerate(values, start=1):
            c = ws.cell(row, k, v)
            if k == 1:
                c.alignment = Alignment(horizontal="left")
            elif 5 <= k <= 8:
                c.number_format = "0.0"
                c.alignment = Alignment(horizontal="right")
            elif k >= 9:
                c.alignment = beside
        row += 1
    ws.cell(row + 1, 1, "The system line is percent of one-way trips, so a rider who "
            "changes buses counts once. Counted on every bus they board, the system's")
    ws.cell(row + 2, 1, "low-income share is %.1f%%. The last column shows the answer on "
            "that basis. The route table uses the system line." %
            (100 * table["by_boarding"]))
    page(ws, [9, 24, 13, 13, 12, 12, 12, 14, 25, 25])
    ws.freeze_panes = "C5"

    # --- Expansion cells
    ws = book.create_sheet("Expansion")
    ws["A1"] = "Expansion factors and control totals"
    ws["A1"].font = Font(name="Calibri", size=12, bold=True)
    ws["A2"] = ("Average factor %.3f, largest allowed %.3f. Lines that share a cell are "
                "weighted together: they add up as a group, not line by line."
                % (average, cap))
    header(ws, 4, ["Route", "Direction", "Period", "Cell", "Usable records",
                   "Boardings file", "Factor", "Expanded records", "Difference"], 32)
    for k in (3, 4):
        ws.cell(4, k).alignment = wrap
    row = 5
    where = {(c.route, d, p): c for c in cells for d, p in c.parts}
    for route in routes:
        for k in range(len(PERIODS)):
            for d in DIRECTIONS:
                b, n = boardings.get((route, d, k), 0), counts.get((route, d, k), 0)
                c = where.get((route, d, k))
                if c is None:
                    continue
                f = c.total / c.n
                for col, v in enumerate(
                        [int(route) if route.isdigit() else route, d, PERIODS[k],
                         c.label(), n, b, round(f, 3), round(n * f, 1),
                         round(n * f - b, 1)], start=1):
                    x = ws.cell(row, col, v)
                    if col == 1:
                        x.alignment = Alignment(horizontal="left")
                    x.number_format = {5: "#,##0", 6: "#,##0", 7: "0.000",
                                       8: "#,##0.0", 9: "#,##0.0"}.get(col, "General")
                row += 1
        want = sum(v for k, v in boardings.items() if k[0] == route)
        n = table["routes"][route]["n"]
        for col, v in enumerate(["Route %s total" % route, None, None, None, n, want,
                                 round(want / n, 3), want, 0], start=1):
            x = ws.cell(row, col, v)
            x.font = bold
            x.number_format = {7: "0.000", 8: "#,##0.0", 9: "#,##0.0"}.get(
                col, "#,##0")
        row += 1
    page(ws, [15, 10, 11, 32, 10, 11, 9, 11, 11])
    ws.freeze_panes = "A5"

    # --- Run checks
    ws = book.create_sheet("Run checks")
    ws["A1"] = "What the program found on this run. Read every line marked CHECK."
    ws["A1"].font = Font(name="Calibri", size=12, bold=True)
    row = 3
    for kind, text in rep.lines:
        ws.cell(row, 1, "CHECK" if kind == "CHECK" else None).font = bold
        ws.cell(row, 1).alignment = Alignment(vertical="top")
        c = ws.cell(row, 2, text)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if kind == "":
            c.font = bold
        ws.row_dimensions[row].height = 15 * (1 + len(text) // 112)
        row += 1
    page(ws, [9, 115])
    save(path, book.save)


# ---------------------------------------------------------------------------
def run(settings_path):
    rep = Report()
    s = read_settings(settings_path)
    print("On-board survey, %s" % s["name"])
    rep.heading("Reading the files")
    records = read_export(s, rep)
    trips = read_run_log(s, rep)
    boardings, names = read_boardings(s, rep)
    strange = sorted(set(t["route_logged"] for t in trips if t["route"] not in names))
    if strange:
        raise Stop("The run log has route %s, which is not in the boardings file. If "
                   "it is a branch, add it to 'branches' in the settings file."
                   % ", ".join(strange))

    rep.heading("Tying interviews to trips")
    match_to_trips(records, trips, s)
    check_match(records, trips, s, rep)

    rep.heading("Setting records aside")
    usable, aside = set_aside(records, trips, s, rep)
    s["surveyed"] = set(r["trip"]["route"] for r in usable)
    for route in sorted(set(names) - s["surveyed"], key=route_order):
        rep.check("Route %s has no usable records. It is shown as not surveyed and is "
                  "left out of the system line." % route)

    rep.heading("Cleaning answers")
    changes = clean_answers(usable, names, s, rep)

    rep.heading("Expanding to average weekday boardings")
    cells, routes, counts, average, cap = expand(usable, boardings, s, rep)

    rep.heading("Results")
    table = route_table(usable, routes, boardings, s)
    rep.ok("One-way trips on an average weekday: %s" %
           format(int(round(table["trips"], -1)), ","))
    for route in routes:
        x = table["routes"][route]
        if x["assignments"] < 3:
            rep.check("Route %s rests on %d assignment%s. Treat its line with care." %
                      (route, x["assignments"], "" if x["assignments"] == 1 else "s"))
    for field, label in MEASURES:
        rep.ok("%s: answered by %d of %d usable records." %
               (label.replace(" %", ""), table["system"][field]["n"], len(usable)))
    for answer in (YES, NO, CANT):
        rep.ok("Low-income, %s: %s" % (answer[0].lower() + answer[1:], ", ".join(
            r for r in routes if table["routes"][r]["answer"] == answer) or "none"))

    out = {"clean": "clean_records_%s.csv" % s["tag"],
           "list": "set_aside_or_changed_%s.csv" % s["tag"],
           "table": "route_table_%s.xlsx" % s["tag"]}
    paths = {k: os.path.join(s["folder"], v) for k, v in out.items()}
    write_clean(paths["clean"], usable)
    write_list(paths["list"], aside, changes)
    write_table(paths["table"], table, usable, routes, names, boardings, counts, cells,
                average, cap, s, rep)
    print("\nDone. Wrote to %s:" % s["folder"])
    for v in out.values():
        print("  " + v)
    return {"s": s, "table": table, "usable": usable, "cells": cells, "records": records,
            "aside": aside, "changes": changes, "boardings": boardings,
            "counts": counts, "routes": routes, "trips": trips, "cap": cap}


def main():
    if len(sys.argv) != 2:
        print("Type the name of the settings file after the program name, for example:")
        print("  python cvt_onboard_survey.py settings_fall2025.ini")
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    try:
        run(sys.argv[1])
    except Stop as problem:
        print("\nSTOPPED, and no new table was made. " + str(problem))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
