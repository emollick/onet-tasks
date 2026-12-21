"""
Family Coaching Study: monthly cleaning and scoring
===================================================
Reads the four files in a monthly pull and writes three files:

    FCS_clean_YYYYMMDD.csv      clean, scored file (one row per person per wave)
    FCS_queries_YYYYMMDD.xlsx   query list for the sites
    FCS_runlog_YYYYMMDD.txt     counts in, out and kept

HOW TO RUN (either form works)
    python fcs_monthly.py 20261001
    python fcs_monthly.py "C:\\path\\to\\the\\folder\\with\\the\\four\\files"

The results go in a new folder, FCS_results_YYYYMMDD, next to the pull files.
(Optional: add  --out "some folder"  to put them somewhere else.)
The files in the pull are only ever read, never changed.

Rules:  FCS_cleaning_and_scoring_rules_v1.3.docx   ("rule 4.4" below = section 4.4)
Codes:  FCS_codebook.xlsx                          ("codebook" below)
Needs:  Python 3.7 or later with openpyxl.

HOW TO CHANGE A RULE
    PART 1 holds every column name, code, limit and cut-off. Most changes are
    made there and nowhere else. PART 3 applies section 3 of the rules, PART 4
    sections 4 to 6. After any change, re-run an old pull and compare the results.
"""

import csv
import datetime as dt
import io
import os
import re
import sys
import traceback
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

try:
    import openpyxl
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("STOPPED. Python on this computer is missing openpyxl. "
             "Type:  python -m pip install openpyxl   and then run this again.")


# ============================================================================
# PART 1.  SETTINGS: names, codes, limits and cut-offs
# ============================================================================

RULES_VERSION = "v1.3, August 27, 2026"

# ---- Files in the pull (rule 2) -------------------------------------------
FILES = {
    "baseline": "FCS_baseline_export_{date}.csv",
    "followup": "FCS_followup_export_{date}.csv",
    "paper":    "FCS_paper_entry_{date}.xlsx",
    "roster":   "FCS_roster_{date}.csv",
}
PAPER_TABS = {1: "Baseline", 2: "Followup"}          # wave -> tab name
WAVE_NAME = {1: "baseline", 2: "follow-up"}

# ---- Which responses are kept (rule 3) ------------------------------------
PREVIEW_STATUS = "1"                   # Status = 1 is a platform preview
TEST_IDS = (9000, 9999)                # FCS-9000 to FCS-9999
MIN_PROGRESS = 80                      # usable if Finished = 1 or Progress >= this
ROSTER_STATUSES = {"A", "W", "R"}      # A active, W left but data may be used,
WITHDREW_CONSENT = "R"                 # R withdrew consent: data must be removed

# ---- Hours and pay (rule 4.4) ---------------------------------------------
NOT_WORKING = {4, 5}                   # emp codes whose hours and pay are blanked
HOURS_MIN, HOURS_MAX = Decimal("1"), Decimal("80")
WAGE_MIN, WAGE_MAX = Decimal("7.25"), Decimal("60.00")
WEEKS_PER_YEAR = Decimal("52")
MONTHS_PER_YEAR = Decimal("12")
MISSING_WORDS = {"n/a", "na", "none", "dk", "don't know", "dont know"}

# ---- Scoring (rule 5) -----------------------------------------------------
FS_OFTEN_OR_SOMETIMES = {1, 2}         # fs1, fs2 answers that count a point
FS3A_MIN_DAYS = 3                      # fs3a counts a point at this many days
FS_CATEGORIES = [(0, 1, 1), (2, 4, 2), (5, 6, 3)]      # (low, high, fs_cat)
PHQ_ITEMS = ["phq%d" % i for i in range(1, 9)]
PHQ_MAX_MISSING = 2                    # this many missing is allowed; more = blank
PHQ_CUTOFF = 10                        # phq_10plus = 1 at this score or more
BRS_ITEMS = ["brs%d" % i for i in range(1, 7)]
BRS_REVERSED = {"brs2", "brs4", "brs6"}
BRS_MIN_ANSWERED = 4

# ---- Follow-up window in days, counting both ends (rule 6) ----------------
WINDOW_MIN, WINDOW_MAX = 150, 240

# ---- Sites (codebook, "Sites" and "Value codes") --------------------------
SITE_NAMES = {"FE": "Far Eastside", "NW": "Near Westside",
              "MB": "Martindale-Brightwood", "LS": "Lafayette Square"}

# ---- Column names (codebook, "Column map") --------------------------------
# clean variable: (baseline export, follow-up export, paper entry workbook)
# None = not asked in that survey. On paper, gender to kids are on the Baseline
# tab only. Race is handled separately below.
COLUMNS = {
    "survey_date": ("StartDate",  "StartDate",  "SurveyDate"),
    "response_id": ("ResponseId", "ResponseId", "SheetNo"),
    "study_id":    ("STUDYID",    "Q1",         "StudyID"),
    "site":        ("SITE",       "Q2",         "Site"),
    "consent":     ("CONSENT",    "Q3",         "Consent"),
    "birth_year":  ("BYEAR",      None,         "BirthYr"),
    "gender":      ("GENDER",     None,         "Gender"),
    "hispanic":    ("HISP",       None,         "Hisp"),
    "educ":        ("EDUC",       None,         "Educ"),
    "hhsize":      ("HHSIZE",     None,         "HH"),
    "kids":        ("KIDS",       None,         "Kids"),
    "emp":         ("EMP",        "Q5",         "Emp"),
    "hours":       ("HOURS",      "Q6",         "Hrs"),
    "wage_hr":     ("WAGE",       "Q7",         "Pay"),
    "fs1":         ("FS1",        "Q9_1",       "F1"),
    "fs2":         ("FS2",        "Q9_2",       "F2"),
    "fs3":         ("FS3",        "Q10",        "F3"),
    "fs3a":        ("FS3A",       "Q10a",       "F3a"),
    "fs4":         ("FS4",        "Q11",        "F4"),
    "fs5":         ("FS5",        "Q12",        "F5"),
}
for _i in range(1, 9):
    COLUMNS["phq%d" % _i] = ("PHQ_%d" % _i, "Q14_%d" % _i, "D%d" % _i)
for _i in range(1, 7):
    COLUMNS["brs%d" % _i] = ("BRS_%d" % _i, "Q15_%d" % _i, "R%d" % _i)

RACE_ONLINE_COLUMN = "RACE"            # one column, codes separated by commas
RACE = [                               # (clean variable, online code, paper column)
    ("race_white", "1", "White"), ("race_black", "2", "Black"),
    ("race_aian",  "3", "AIAN"),  ("race_asian", "4", "Asian"),
    ("race_nhpi",  "5", "NHPI"),  ("race_other", "6", "OthRace"),
]
BASELINE_ONLY = ["gender", "hispanic", "educ", "hhsize", "kids"]

ONLINE_EXTRA_COLUMNS = ["Status", "Progress", "Finished"]
PAPER_ENTRY_DATE = "EntDate"           # used for "typed in first" (rule 3, step 6)
ROSTER_COLUMNS = ["study_id", "site", "arm", "birth_year", "status"]


# ---- Answer codes (codebook, "Value codes"): code in source -> clean value -
def same(low, high):
    """Whole numbers low to high that keep their own value."""
    return {str(n): n for n in range(low, high + 1)}


YES_NO_ONLINE = {"1": 1, "2": 0}
YES_NO_PAPER = {"Y": 1, "N": 0}

CODES_ALL = {                                   # same codes in every source
    "gender": same(1, 4), "educ": same(1, 6), "hhsize": same(1, 15),
    "kids": same(0, 12), "emp": same(1, 5),
    "fs1": same(1, 3), "fs2": same(1, 3), "fs3a": same(1, 30),
}
for _v in BRS_ITEMS:
    CODES_ALL[_v] = same(1, 5)

YES_NO_VARIABLES = ["hispanic", "fs3", "fs4", "fs5"]
CONSENT_YES = {"online": "1", "paper": "Y"}
SITE_ONLINE = {"1": "FE", "2": "NW", "3": "MB", "4": "LS"}
SITE_PAPER = {s: s for s in SITE_NAMES}

# The baseline export numbers the PHQ-8 answers 1-4. The follow-up export and
# the paper sheets number them 0-3. The clean file is always 0-3.
PHQ_BASELINE_EXPORT = {"1": 0, "2": 1, "3": 2, "4": 3}
PHQ_OTHER = same(0, 3)


def codes_for(variable, wave, source):
    """The valid codes for one question in one survey."""
    if variable in YES_NO_VARIABLES:
        return YES_NO_ONLINE if source == "online" else YES_NO_PAPER
    if variable in PHQ_ITEMS:
        return PHQ_BASELINE_EXPORT if (source, wave) == ("online", 1) else PHQ_OTHER
    if variable == "site":
        return SITE_ONLINE if source == "online" else SITE_PAPER
    return CODES_ALL[variable]


def missing_codes(variable, source):
    """The codes that mean "no answer" and become blank without a query."""
    if source == "online":
        return {"", "77", "88", "-99"}
    if variable in ("hours", "wage_hr"):
        return {"", "77", "88", "999"}
    return {"", "77", "88", "99"}


# ---- Clean file columns, in order (codebook, "Clean file layout") ---------
CLEAN_COLUMNS = (
    ["study_id", "wave", "source", "response_id", "survey_date", "site", "arm",
     "birth_year", "gender", "hispanic"]
    + [r[0] for r in RACE]
    + ["educ", "hhsize", "kids", "emp", "hours", "wage_hr",
       "fs1", "fs2", "fs3", "fs3a", "fs4", "fs5", "fs_score", "fs_cat"]
    + PHQ_ITEMS + ["phq_n", "phq_score", "phq_10plus"]
    + BRS_ITEMS + ["brs_n", "brs_score", "days_since_baseline", "in_window"]
)

# ---- Query list (rule 7) --------------------------------------------------
QUERY_CODES = {
    "Q01": "ID not on the roster",
    "Q02": "Extra response for the same person and wave",
    "Q03": "Partial response only for this wave",
    "Q04": "Survey site differs from roster",
    "Q05": "Survey birth year differs from roster",
    "Q06": "Hours or pay out of range or unreadable",
    "Q07": "Follow-up with no kept baseline",
    "Q08": "Follow-up outside the window",
    "Q09": "Value not in the codebook",
}
QUERY_COLUMNS = [                      # (heading, key, column width)
    ("Query code", "code", 8), ("Site", "site", 6), ("Study ID", "study_id", 12),
    ("Wave", "wave", 7), ("Source", "source", 8),
    ("Response ID", "response_id", 22), ("Survey date", "survey_date", 12),
    ("Variable", "variable", 12), ("Value as received", "value", 20),
    ("What is needed from the site", "needed", 78),
]


# ============================================================================
# PART 2.  READING THE PULL
# ============================================================================

class StopRun(Exception):
    """A problem the person running the program can act on."""


def as_text(value):
    """Any cell as plain text: 1042.0 -> '1042', empty -> '', dates -> 2026-01-05."""
    if value is None:
        return ""
    if isinstance(value, dt.datetime):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, float) and value == int(value):
        return str(int(value))
    return str(value)


def as_code(value):
    """An answer code as text, ignoring stray spaces, case and a trailing '.0'."""
    return re.sub(r"^(-?\d+)\.0+$", r"\1", as_text(value).strip().upper())


DATE_FORMATS = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                "%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y", "%m/%d/%y %H:%M",
                "%m/%d/%y", "%m-%d-%Y", "%m-%d-%y",
                "%B %d, %Y", "%b %d, %Y", "%d-%b-%Y", "%d-%b-%y"]


def read_date(value):
    """A date, or a date typed as text (month first), as a datetime. None if unreadable."""
    if isinstance(value, dt.datetime):
        return value
    for pattern in DATE_FORMATS:
        try:
            return dt.datetime.strptime(as_text(value).strip(), pattern)
        except ValueError:
            pass
    return None


def read_csv(path):
    """(column names, list of rows) from a CSV, whichever way it was saved."""
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252", errors="replace")
    rows = [r for r in csv.reader(io.StringIO(text, newline="")) if any(c.strip() for c in r)]
    if not rows:
        raise StopRun("%s is empty." % path.name)
    header = [h.strip() for h in rows[0]]
    return header, [dict(zip(header, r + [""] * (len(header) - len(r)))) for r in rows[1:]]


def need_columns(where, header, wanted, problems):
    missing = [c for c in wanted if c not in header]
    if missing:
        problems.append("%s has no column named: %s" % (where, ", ".join(missing)))


def column(variable, wave, source):
    """The name of a clean variable's column in one survey (None if not asked)."""
    if source == "paper":
        asked = COLUMNS[variable][wave - 1] is not None
        return COLUMNS[variable][2] if asked else None
    return COLUMNS[variable][wave - 1]


def load_pull(folder, date):
    """Read all four files. Stops, naming everything missing, if it cannot."""
    paths = {k: folder / name.format(date=date) for k, name in FILES.items()}
    missing = [p.name for p in paths.values() if not p.is_file()]
    if missing:
        raise StopRun("Missing from %s:\n   %s" % (folder, "\n   ".join(missing)))

    problems, responses = [], []

    # --- the two online exports: three header rows, then one row per response
    for wave, key in ((1, "baseline"), (2, "followup")):
        path = paths[key]
        header, rows = read_csv(path)
        wanted = [column(v, wave, "online") for v in COLUMNS if column(v, wave, "online")]
        if wave == 1:
            wanted.append(RACE_ONLINE_COLUMN)
        before = len(problems)
        need_columns(path.name, header, wanted + ONLINE_EXTRA_COLUMNS, problems)
        if len(problems) > before:
            continue
        if len(rows) < 2 or "ImportId" not in rows[1]["ResponseId"]:
            problems.append("%s does not have its three header rows (column name, question "
                            "text, import ID). Download it again." % path.name)
            continue
        for n, row in enumerate(rows[2:]):
            responses.append({"wave": wave, "source": "online", "row": n, "raw": row})

    # --- the paper workbook: one header row on each tab
    try:
        book = openpyxl.load_workbook(str(paths["paper"]), data_only=True)
    except PermissionError:
        raise
    except Exception:
        raise StopRun("%s could not be opened as an Excel workbook." % paths["paper"].name)
    for wave, tab in PAPER_TABS.items():
        where = "%s, tab %s" % (paths["paper"].name, tab)
        if tab not in book.sheetnames:
            problems.append("%s has no tab named: %s" % (paths["paper"].name, tab))
            continue
        rows = list(book[tab].iter_rows(values_only=True))
        header = [as_text(h).strip() for h in rows[0]] if rows else []
        wanted = [column(v, wave, "paper") for v in COLUMNS if column(v, wave, "paper")]
        if wave == 1:
            wanted += [r[2] for r in RACE]
        before = len(problems)
        need_columns(where, header, wanted + [PAPER_ENTRY_DATE], problems)
        if len(problems) > before:
            continue
        for n, cells in enumerate(rows[1:]):
            if any(as_text(c).strip() for c in cells):       # skip empty rows
                responses.append({"wave": wave, "source": "paper", "row": n,
                                  "raw": dict(zip(header, cells))})

    # --- the roster
    name = paths["roster"].name
    header, rows = read_csv(paths["roster"])
    before = len(problems)
    need_columns(name, header, ROSTER_COLUMNS, problems)
    roster = {}
    if len(problems) == before:
        for row in rows:
            row = {k: v.strip() for k, v in row.items() if k in ROSTER_COLUMNS}
            sid = clean_study_id(row["study_id"])
            row["status"], row["site"] = row["status"].upper(), row["site"].upper()
            # A bad roster row could let in data from someone who withdrew
            # consent, so these stop the run instead of being worked around.
            if sid is None:
                problems.append("%s: study ID '%s' is not FCS- and four digits."
                                % (name, row["study_id"]))
            elif sid in roster:
                problems.append("%s: %s is on the roster more than once." % (name, sid))
            elif row["status"] not in ROSTER_STATUSES:
                problems.append("%s: %s has status '%s'; it should be A, W or R."
                                % (name, sid, row["status"]))
            elif (row["site"] not in SITE_NAMES or row["arm"] not in ("1", "2")
                  or not re.match(r"^\d{4}$", row["birth_year"])):
                problems.append("%s: %s has a site, arm or birth year that is missing or "
                                "not in the codebook." % (name, sid))
            roster[sid] = row

    if problems:
        raise StopRun("\n".join(problems))
    return responses, roster


# ============================================================================
# PART 3.  WHICH RESPONSES ARE KEPT (rule 3)
# ============================================================================

def clean_study_id(value):
    """Rule 4.1. 'fcs 1042', 'FCS1O42', '1042' -> 'FCS-1042'. Anything else -> None."""
    text = re.sub(r"[^A-Z0-9]", "", as_code(value))      # drop case, spaces, punctuation
    if text.startswith("FCS"):
        text = text[3:]
    text = text.replace("O", "0")                        # letter O read as zero
    return "FCS-" + text if re.match(r"^[0-9]{4}$", text) else None


def date_text(when):
    return when.strftime("%Y-%m-%d") if when else "date unreadable"


def id_is_blank(resp):
    return as_code(resp["id_typed"]) in missing_codes("study_id", resp["source"])


class QueryList:
    def __init__(self):
        self.rows = []

    def add(self, code, resp, variable, value, needed):
        self.rows.append({
            "code": code, "site": resp["site"],
            "study_id": resp["study_id"] or ("(blank)" if id_is_blank(resp)
                                             else as_text(resp["id_typed"]).strip()),
            "wave": resp["wave"], "source": resp["source"],
            "response_id": resp["response_id"],
            "survey_date": resp["when"].date() if resp["when"] else None,
            "variable": variable, "value": as_text(value), "needed": needed})

    def sorted_rows(self):
        """By site, then study ID (rule 7)."""
        return sorted(self.rows, key=lambda q: (
            q["site"] or "~", q["study_id"], q["wave"], q["code"],
            str(q["survey_date"]), q["response_id"]))


def choose_responses(responses, roster, queries):
    """Apply steps 1 to 6 in order. Returns the kept responses and the counts."""
    counts = {(w, s): Counter() for w in (1, 2) for s in ("online", "paper")}
    going_on = []

    for r in responses:
        wave, source, raw = r["wave"], r["source"], r["raw"]
        tally = counts[wave, source]
        tally["read"] += 1
        r["response_id"] = as_text(raw[column("response_id", wave, source)]).strip()
        r["date_typed"] = raw[column("survey_date", wave, source)]
        r["when"] = read_date(r["date_typed"])

        # Step 1. Standardize the study ID
        r["id_typed"] = raw[column("study_id", wave, source)]
        r["study_id"] = clean_study_id(r["id_typed"])

        # Step 2. Previews and tests
        if source == "online" and as_code(raw["Status"]) == PREVIEW_STATUS:
            tally["preview"] += 1
            continue
        if r["study_id"] and TEST_IDS[0] <= int(r["study_id"][4:]) <= TEST_IDS[1]:
            tally["test"] += 1
            continue

        # Step 3. Consent
        if as_code(raw[column("consent", wave, source)]) != CONSENT_YES[source]:
            tally["consent"] += 1
            continue

        # Step 4. Roster
        site_code = as_code(raw[column("site", wave, source)])
        r["survey_site"] = codes_for("site", wave, source).get(site_code)
        person = roster.get(r["study_id"])
        if person is None:
            tally["not_on_roster"] += 1
            r["site"] = r["survey_site"] or ""
            typed = as_text(r["id_typed"]).strip()
            problem = ("The study ID was left blank." if id_is_blank(r)
                       else "The study ID '%s' is not on the roster." % typed)
            queries.add("Q01", r, "study_id", r["id_typed"], problem +
                        " Find out who took this survey and send the correct study ID, or tell "
                        "us the person is not enrolled. The response is held out until then.")
            continue
        if person["status"] == WITHDREW_CONSENT:
            tally["withdrew"] += 1                       # removed, and never listed
            continue
        r["person"], r["site"] = person, person["site"]
        going_on.append(r)

    # Step 5. Partials (online only; paper always counts as usable)
    usable, partial = {}, {}
    for r in going_on:
        key = (r["study_id"], r["wave"])
        if r["source"] == "online":
            try:
                r["progress"] = float(as_text(r["raw"]["Progress"]).strip())
            except ValueError:
                r["progress"] = 0.0
            finished = as_code(r["raw"]["Finished"]) == "1"
            if not finished and r["progress"] < MIN_PROGRESS:
                counts[r["wave"], "online"]["partial"] += 1
                partial.setdefault(key, []).append(r)
                continue
        usable.setdefault(key, []).append(r)

    for key, group in partial.items():
        if key not in usable:
            latest = max(group, key=lambda r: (r["when"] or dt.datetime.min, r["row"]))
            queries.add("Q03", latest, "Progress", latest["raw"]["Progress"],
                        "Only an unfinished %s survey (%g%% complete) is on file, so it is not "
                        "in the clean file. If a completed survey exists, send it. If not, ask "
                        "the participant to complete one, or tell us it will not be done."
                        % (WAVE_NAME[latest["wave"]], latest["progress"]))

    # Step 6. Duplicates: earliest survey date, then online over paper, then the
    # one that started first (online) or was typed in first (paper).
    def keep_first(r):
        when = r["when"] or dt.datetime.max
        if r["source"] == "online":
            return (when.date(), 0, when, r["row"])
        typed_in = read_date(r["raw"][PAPER_ENTRY_DATE]) or dt.datetime.max
        return (when.date(), 1, typed_in, r["row"])

    kept = []
    for group in usable.values():
        group.sort(key=keep_first)
        best = group[0]
        kept.append(best)
        counts[best["wave"], best["source"]]["kept"] += 1
        for extra in group[1:]:
            counts[extra["wave"], extra["source"]]["duplicate"] += 1
            queries.add("Q02", extra, "study_id", extra["id_typed"],
                        "This person has more than one %s survey. We kept %s (%s, %s) and left "
                        "this one out. Confirm both are from this person. If this one is from "
                        "someone else, send the correct study ID."
                        % (WAVE_NAME[best["wave"]], best["response_id"], best["source"],
                           date_text(best["when"])))

    kept.sort(key=lambda r: (r["study_id"], r["wave"]))
    return kept, counts


# ============================================================================
# PART 4.  CLEANING AND SCORING (rules 4 to 6)
# ============================================================================

def round_half_up(number, places):
    """Ordinary rounding (a 5 rounds up) to a Decimal with this many places."""
    return Decimal(number).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def check_with(resp):
    return "Check the paper sheet" if resp["source"] == "paper" else "Check with the participant"


def valid_answers(codes):
    """'1-5' or 'Y, N': the valid codes in words, for the query list."""
    keys = list(codes)
    if len(keys) > 2 and all(k.isdigit() for k in keys):
        return "%s-%s" % (keys[0], keys[-1])
    return ", ".join(keys)


def ask_about_code(resp, variable, col, value, codes, queries):
    """List a value that is not in the codebook (Q09)."""
    blank = " (99 = left blank)" if resp["source"] == "paper" else ""
    queries.add("Q09", resp, variable, value,
                "'%s' is not a valid answer in column %s. Valid answers: %s%s. %s and send the "
                "correct answer." % (as_text(value).strip(), col, valid_answers(codes), blank,
                                     check_with(resp)))


def clean_code(resp, variable, queries):
    """Rule 4.3. One coded answer -> clean value, or None (blank)."""
    col = column(variable, resp["wave"], resp["source"])
    value = resp["raw"][col]
    code = as_code(value)
    if code in missing_codes(variable, resp["source"]):
        return None
    codes = codes_for(variable, resp["wave"], resp["source"])
    if code in codes:
        return codes[code]
    ask_about_code(resp, variable, col, value, codes, queries)
    return None


def clean_race(resp, queries):
    """Rule 4.3 and codebook: six 1/0 columns, all blank if not answered."""
    raw, blank = resp["raw"], {r[0]: None for r in RACE}
    if resp["source"] == "online":
        value = raw[RACE_ONLINE_COLUMN]
        given = [as_code(c) for c in as_text(value).split(",")]
        given = [c for c in given if c not in missing_codes("race", "online")]
        known = {r[1] for r in RACE}
        if any(c not in known for c in given):
            ask_about_code(resp, "race", RACE_ONLINE_COLUMN, value, same(1, len(RACE)), queries)
            return blank
        return {r[0]: int(r[1] in given) for r in RACE} if given else blank
    marked, bad = set(), False
    for variable, _, col in RACE:
        mark = as_code(raw[col])
        if mark == "X":
            marked.add(variable)
        elif mark not in missing_codes(variable, "paper"):
            ask_about_code(resp, variable, col, raw[col], {"X": 1}, queries)
            bad = True
    return blank if bad or not marked else {r[0]: int(r[0] in marked) for r in RACE}


# ---- Hours and pay (rule 4.4) ----------------------------------------------
# A typed answer must be a number (or a range) followed by nothing but words
# listed here. Anything else ("varies", "$900 every 2 weeks") is unreadable and is
# listed, not guessed. To accept another wording, add it to the right list.
HOUR_WORDS = {"", "h", "hr", "hrs", "hour", "hours"}
PAY_PERIODS = {
    "hour":  {"", "h", "hr", "hrs", "hour", "hours", "hourly"},   # no period = hourly
    "week":  {"wk", "week", "weekly"},
    "month": {"mo", "month", "monthly"},
    "year":  {"yr", "year", "yearly", "annual", "annually"},
}


def split_amount(text):
    """'$2,600 a month' -> (2600, 'month').  '15-16' -> (15.5, '').  Unreadable -> None."""
    text = text.lower().replace("\u2013", "-").replace("\u2014", "-")
    text = re.sub(r"[$,]|\bdollars?\b", "", text)
    number = r"(\d+(?:\.\d+)?|\.\d+)"
    words = r"([a-z/ .]*?)"
    match = re.match(r"^\s*%s\s*%s\s*(?:(?:-|\bto\b)\s*%s\s*%s)?\s*$"
                     % (number, words, number, words), text)
    if not match:
        return None

    def tidy(unit):                      # "/hr", "per hour", "an hour", "hr." -> "hr", "hour"
        unit = re.sub(r"[/.]", " ", unit or "")
        return " ".join(w for w in unit.split() if w not in ("a", "an", "per", "each"))

    low, unit, high, unit2 = match.groups()
    unit, unit2 = tidy(unit), tidy(unit2)
    if high is None:
        return Decimal(low), unit
    if unit and unit2 and unit != unit2:
        return None
    return (Decimal(low) + Decimal(high)) / 2, unit or unit2      # range -> midpoint


def open_answer(resp, variable):
    """(value as received, cleaned-up text); the text is '' when missing."""
    value = resp["raw"][column(variable, resp["wave"], resp["source"])]
    text = as_text(value).strip().replace("\u2019", "'")
    if as_code(value) in missing_codes(variable, resp["source"]) or text.lower() in MISSING_WORDS:
        text = ""
    return value, text


def clean_hours(resp, queries):
    value, text = open_answer(resp, "hours")
    if not text:
        return None
    amount = split_amount(text)
    if amount:
        unit = re.sub(r"\s*\b(wk|week|weekly)$", "", amount[1])     # "40 hrs a week" is fine
        if unit not in HOUR_WORDS:
            amount = None
    if amount is None:
        why = "Hours '%s' cannot be read as a number." % text
    elif not HOURS_MIN <= amount[0] <= HOURS_MAX:
        why = "Hours '%s' is outside the limits of %s to %s a week." % (text, HOURS_MIN, HOURS_MAX)
    else:
        return amount[0]
    queries.add("Q06", resp, "hours", value,
                "%s %s and send the usual hours worked in a week." % (why, check_with(resp)))
    return None


def clean_wage(resp, hours, queries):
    """Hourly pay to the cent. `hours` is this person's cleaned hours (or None)."""
    value, text = open_answer(resp, "wage_hr")
    if not text:
        return None
    amount, period = split_amount(text), None
    if amount:
        period = next((p for p, words in PAY_PERIODS.items() if amount[1] in words), None)
    if period is None:
        why = "Pay '%s' cannot be read as a number." % text
    elif period != "hour" and hours is None:
        why = ("Pay '%s' is by the %s and cannot be turned into hourly pay because usable "
               "weekly hours are missing." % (text, period))
    else:
        pay = amount[0]
        if period == "week":
            pay = pay / hours
        elif period == "month":
            pay = pay * MONTHS_PER_YEAR / WEEKS_PER_YEAR / hours
        elif period == "year":
            pay = pay / WEEKS_PER_YEAR / hours
        pay = round_half_up(pay, 2)
        if WAGE_MIN <= pay <= WAGE_MAX:
            return pay
        why = ("Pay '%s' comes to $%s an hour, outside the limits of $%s to $%s."
               % (text, pay, WAGE_MIN, WAGE_MAX))
    needed = "the hourly pay before taxes"
    if period not in (None, "hour") and hours is None:
        needed += ", or the usual hours worked in a week"
    queries.add("Q06", resp, "wage_hr", value,
                "%s %s and send %s." % (why, check_with(resp), needed))
    return None


# ---- Scores (rule 5) --------------------------------------------------------

def score_food_security(row):
    """Rule 5.1. Returns (fs_score, fs_cat)."""
    needed = ["fs1", "fs2", "fs3", "fs4", "fs5"]
    if row["fs3"] == 1:
        needed.append("fs3a")
    if any(row[v] is None for v in needed):
        return None, None
    score = (int(row["fs1"] in FS_OFTEN_OR_SOMETIMES) + int(row["fs2"] in FS_OFTEN_OR_SOMETIMES)
             + row["fs3"] + row["fs4"] + row["fs5"]
             + int(row["fs3"] == 1 and row["fs3a"] >= FS3A_MIN_DAYS))
    return score, next(cat for low, high, cat in FS_CATEGORIES if low <= score <= high)


def score_phq(row):
    """Rule 5.2. Returns (phq_n, phq_score, phq_10plus)."""
    answers = [row[v] for v in PHQ_ITEMS if row[v] is not None]
    n = len(answers)
    if len(PHQ_ITEMS) - n > PHQ_MAX_MISSING:
        return n, None, None
    score = int(round_half_up(Decimal(sum(answers)) * len(PHQ_ITEMS) / n, 0))
    return n, score, int(score >= PHQ_CUTOFF)


def score_brs(row):
    """Rule 5.3. Returns (brs_n, brs_score). The item columns are not changed."""
    answers = [6 - row[v] if v in BRS_REVERSED else row[v]
               for v in BRS_ITEMS if row[v] is not None]
    if len(answers) < BRS_MIN_ANSWERED:
        return len(answers), None
    return len(answers), round_half_up(Decimal(sum(answers)) / len(answers), 2)


def clean_response(resp, baseline_dates, queries):
    """One kept response -> one row of the clean file."""
    wave, source, person = resp["wave"], resp["source"], resp["person"]
    row = dict.fromkeys(CLEAN_COLUMNS)
    row.update(study_id=resp["study_id"], wave=wave, source=source,
               response_id=resp["response_id"], survey_date=date_text(resp["when"]),
               site=person["site"], arm=person["arm"], birth_year=person["birth_year"])

    # A survey date nobody can read: blank, and listed as Q09
    if resp["when"] is None:
        row["survey_date"] = None
        queries.add("Q09", resp, "survey_date", resp["date_typed"],
                    "The survey date is missing or cannot be read. %s and send the date."
                    % check_with(resp))

    # Rule 4.2. Site and birth year are checked against the roster
    site = clean_code(resp, "site", queries)
    if site and site != person["site"]:
        queries.add("Q04", resp, "site", resp["raw"][column("site", wave, source)],
                    "The survey says %s (%s). The roster says %s (%s). Tell us which is right, "
                    "and check that the study ID belongs to this person."
                    % (SITE_NAMES[site], site, SITE_NAMES[person["site"]], person["site"]))
    if wave == 1:
        value = resp["raw"][column("birth_year", wave, source)]
        year = as_code(value)
        if year not in missing_codes("birth_year", source) and year != person["birth_year"]:
            queries.add("Q05", resp, "birth_year", value,
                        "The survey says born in %s. The roster says %s. Tell us which is right, "
                        "and check that the study ID belongs to this person."
                        % (year, person["birth_year"]))

    # Rule 4.3. Coded answers
    if wave == 1:
        for variable in BASELINE_ONLY:
            row[variable] = clean_code(resp, variable, queries)
        row.update(clean_race(resp, queries))
    for variable in ["emp", "fs1", "fs2", "fs3"]:
        row[variable] = clean_code(resp, variable, queries)
    if row["fs3"] != 0:               # when fs3 is no, fs3a does not apply (rule 5.1)
        row["fs3a"] = clean_code(resp, "fs3a", queries)
    for variable in ["fs4", "fs5"] + PHQ_ITEMS + BRS_ITEMS:
        row[variable] = clean_code(resp, variable, queries)

    # Rule 4.4. Hours and pay: blank, with no query, when not working
    if row["emp"] not in NOT_WORKING:
        row["hours"] = clean_hours(resp, queries)
        row["wage_hr"] = clean_wage(resp, row["hours"], queries)

    # Rule 5. Scores
    row["fs_score"], row["fs_cat"] = score_food_security(row)
    row["phq_n"], row["phq_score"], row["phq_10plus"] = score_phq(row)
    row["brs_n"], row["brs_score"] = score_brs(row)

    # Rule 6. Follow-up timing
    if wave == 2:
        if resp["study_id"] not in baseline_dates:
            queries.add("Q07", resp, "survey_date", resp["date_typed"],
                        "We have this follow-up but no usable baseline for this person. Check "
                        "the study ID. If a baseline was done on paper or under another ID, "
                        "send it or tell us the ID used.")
        elif resp["when"] and baseline_dates[resp["study_id"]]:
            start = baseline_dates[resp["study_id"]]
            days = (resp["when"].date() - start.date()).days
            row["days_since_baseline"] = days
            row["in_window"] = int(WINDOW_MIN <= days <= WINDOW_MAX)
            if not row["in_window"]:
                queries.add("Q08", resp, "survey_date", resp["date_typed"],
                            "This follow-up is %d days after the baseline on %s. The window is "
                            "%d to %d days. Confirm both survey dates, or send the correction."
                            % (days, date_text(start), WINDOW_MIN, WINDOW_MAX))
    return row


# ============================================================================
# PART 5.  WRITING THE THREE FILES (rule 8)
# ============================================================================

def cell_text(value):
    """Clean-file cell: blank for missing, 37.5 for hours, 2 decimals where rounded."""
    if value is None:
        return ""
    if isinstance(value, Decimal):
        return format(value, "f")
    return str(value)


def write_clean(path, rows):
    with open(str(path), "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(CLEAN_COLUMNS)
        for row in rows:
            row = dict(row)
            if row["hours"] is not None:                       # 40.0 -> 40, 37.50 -> 37.5
                hours = format(row["hours"], "f")
                row["hours"] = hours.rstrip("0").rstrip(".") if "." in hours else hours
            out.writerow([cell_text(row[c]) for c in CLEAN_COLUMNS])


def write_queries(path, rows, date):
    book = openpyxl.Workbook()
    sheet = book.active
    sheet.title = "Queries"
    top = Alignment(vertical="top", horizontal="left", wrap_text=True)
    line = Border(bottom=Side(style="thin", color="D0D0D0"))
    for c, (heading, key, width) in enumerate(QUERY_COLUMNS, start=1):
        cell = sheet.cell(row=1, column=c, value=heading)
        cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E79")
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        sheet.column_dimensions[get_column_letter(c)].width = width
        for r, query in enumerate(rows, start=2):
            value = query[key]
            if isinstance(value, str):                          # drop characters Excel refuses
                value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", value)
            cell = sheet.cell(row=r, column=c, value=value)
            cell.alignment, cell.border = top, line
            if isinstance(value, str) and value:
                cell.data_type = "s"                            # typed text is never a formula
            if key == "survey_date":
                cell.number_format = "yyyy-mm-dd"
    for r, query in enumerate(rows, start=2):                   # room for wrapped text
        sheet.row_dimensions[r].height = 15.5 * (1 + len(query["needed"]) // 76)
    sheet.row_dimensions[1].height = 32
    sheet.freeze_panes = "D2"
    sheet.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(QUERY_COLUMNS)), len(rows) + 1)
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth, sheet.page_setup.fitToHeight = 1, 0
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.print_title_rows = "1:1"
    sheet.oddFooter.center.text = "FCS queries, pull of %s, page &P of &N" % date
    book.save(str(path))


LOG_LINES = [                                           # (label, count, taken out?)
    ("Responses read",                           "read",          False),
    ("  2. Previews (Status = 1)",               "preview",       True),
    ("  2. Test IDs (FCS-9000 to FCS-9999)",     "test",          True),
    ("  3. Consent not yes",                     "consent",       True),
    ("  4. Not on the roster, held out (Q01)",   "not_on_roster", True),
    ("  4. Withdrew consent (status R), removed", "withdrew",     True),
    ("  5. Partial, not usable",                 "partial",       True),
    ("  6. Duplicate, not kept (Q02)",           "duplicate",     True),
    ("Responses kept",                           "kept",          False),
]


def build_log(date, counts, clean, queries, roster, notes):
    """The run log as text. Stops the run if any column does not add up."""
    groups = [(1, "online"), (1, "paper"), (2, "online"), (2, "paper")]
    for g in groups:
        out = sum(counts[g][k] for _, k, taken in LOG_LINES if taken)
        if counts[g]["read"] - out != counts[g]["kept"]:
            raise RuntimeError("Counts do not add up for wave %d %s" % g)
    if sum(c["kept"] for c in counts.values()) != len(clean):
        raise RuntimeError("The clean file does not match the number of responses kept")

    lines = ["FAMILY COACHING STUDY: RUN LOG",
             "Pull date:  %s-%s-%s" % (date[:4], date[4:6], date[6:]),
             "Rules:      " + RULES_VERSION,
             "Files read: " + FILES["baseline"].format(date=date)]
    lines += ["            " + FILES[k].format(date=date) for k in ("followup", "paper", "roster")]
    lines += ["Roster:     %d people" % len(roster), "",
              "RESPONSES (the number in front of each line is the step in section 3)", "",
              "%-43s%10s%10s%11s%11s%8s" % ("", "Baseline", "Baseline", "Follow-up", "Follow-up", ""),
              "%-43s%10s%10s%11s%11s%8s" % ("", "online", "paper", "online", "paper", "Total"),
              "-" * 93]
    for label, key, taken in LOG_LINES:
        values = [counts[g][key] for g in groups]
        values.append(sum(values))
        if key == "kept":
            lines.append("-" * 93)
        shown = ["-%d" % v if taken and v else str(v) for v in values]
        lines.append("%-43s%10s%10s%11s%11s%8s" % tuple([label] + shown))
    waves = Counter(r["wave"] for r in clean)
    lines += ["", "Check: read minus taken out equals kept in every column. OK",
              "Check: clean file has %d rows (%d baseline, %d follow-up), the same as kept. OK"
              % (len(clean), waves[1], waves[2]), "",
              "QUERIES BY CODE", ""]
    by_code = Counter(q["code"] for q in queries)
    for code, meaning in QUERY_CODES.items():
        lines.append("%s  %-46s%5d" % (code, meaning, by_code[code]))
    lines += ["%-51s%5d" % ("Total", len(queries)), "", "QUERIES BY SITE", ""]
    by_site = Counter(q["site"] for q in queries)
    for site, name in SITE_NAMES.items():
        lines.append("%s   %-46s%5d" % (site, name, by_site[site]))
    if by_site[""]:
        lines.append("%-51s%5d" % ("No site on the roster or the survey", by_site[""]))
    lines += ["", "NOTES (not covered by the rules; nothing was changed because of these)", ""]
    lines += ["- " + n for n in notes] or ["None"]
    return "\n".join(lines) + "\n"


def find_notes(kept, date):
    """Things the rules do not cover that a person should look at."""
    notes, pull = [], dt.datetime.strptime(date, "%Y%m%d").date()
    for r in kept:
        if r["when"] and r["when"].date() > pull:
            notes.append("%s %s: survey date %s is after the pull date."
                         % (r["study_id"], r["response_id"], date_text(r["when"])))
        if r["source"] == "paper" and r["when"]:
            typed_in = read_date(r["raw"][PAPER_ENTRY_DATE])
            if typed_in and typed_in.date() < r["when"].date():
                notes.append("%s %s: survey date %s is after the date it was typed in (%s)."
                             % (r["study_id"], r["response_id"], date_text(r["when"]),
                                date_text(typed_in)))
    ids = Counter(r["response_id"] for r in kept)
    notes += ["Response ID %s is used by %d kept responses." % (i, n)
              for i, n in ids.items() if n > 1]
    return notes


# ============================================================================
# PART 6.  RUNNING IT
# ============================================================================

def find_pull(argument):
    """Turn what was typed (a date or a folder) into (folder, date)."""
    argument = argument.strip().strip('"')
    if re.match(r"^\d{4}-?\d{2}-?\d{2}$", argument) and not Path(argument).is_dir():
        date = argument.replace("-", "")
        try:
            dt.datetime.strptime(date, "%Y%m%d")
        except ValueError:
            raise StopRun("%s is not a real date. Type it as YYYYMMDD, such as 20261001." % argument)
        # Look beside this program and in the current folder, and one folder down
        places = []
        for base in (Path(__file__).resolve().parent, Path.cwd().resolve()):
            for p in [base] + sorted(x for x in base.iterdir() if x.is_dir()):
                try:
                    if p not in places and any((p / n.format(date=date)).is_file()
                                               for n in FILES.values()):
                        places.append(p)
                except OSError:
                    pass                                 # a folder we may not open
        if not places:
            raise StopRun("No files for %s were found next to this program. These four are "
                          "needed:\n   %s" % (date, "\n   ".join(n.format(date=date)
                                                                for n in FILES.values())))
        if len(places) > 1:
            raise StopRun("Files for %s are in more than one folder. Run this again with the "
                          "folder you want:\n   %s" % (date, "\n   ".join(map(str, places))))
        return places[0], date

    folder = Path(argument).expanduser()
    if not folder.is_dir():
        raise StopRun("'%s' is not a pull date (YYYYMMDD) or a folder on this computer." % argument)
    patterns = ["^" + re.escape(n).replace(re.escape("{date}"), r"(\d{8})") + "$"
                for n in FILES.values()]
    matches = [re.match(p, f.name) for f in folder.iterdir() for p in patterns]
    dates = sorted({m.group(1) for m in matches if m})
    if not dates:
        raise StopRun("No pull files were found in %s. These four are needed:\n   %s"
                      % (folder, "\n   ".join(n.format(date="YYYYMMDD") for n in FILES.values())))
    if len(dates) > 1:
        raise StopRun("%s holds files from more than one pull: %s. Run this again with the "
                      "date you want." % (folder, ", ".join(dates)))
    return folder.resolve(), dates[0]


def run(argument, out=None):
    folder, date = find_pull(argument)
    print("Reading the %s pull in %s" % (date, folder))
    responses, roster = load_pull(folder, date)

    queries = QueryList()
    kept, counts = choose_responses(responses, roster, queries)
    baseline_dates = {r["study_id"]: r["when"] for r in kept if r["wave"] == 1}
    clean = [clean_response(r, baseline_dates, queries) for r in kept]
    query_rows = queries.sorted_rows()
    log = build_log(date, counts, clean, query_rows, roster, find_notes(kept, date))

    # Write to temporary names first, so a failure never leaves half a set
    out = Path(out) if out else folder / ("FCS_results_" + date)
    out.mkdir(parents=True, exist_ok=True)
    final = [out / (n % date) for n in
             ("FCS_clean_%s.csv", "FCS_queries_%s.xlsx", "FCS_runlog_%s.txt")]
    temp = [p.with_name("~writing_" + p.name) for p in final]
    try:
        write_clean(temp[0], clean)
        write_queries(temp[1], query_rows, date)
        temp[2].write_text(log, encoding="utf-8")
        for t, f in zip(temp, final):
            if f.exists():                               # is an old copy open in Excel?
                with open(str(f), "r+b"):
                    pass
        for t, f in zip(temp, final):
            os.replace(str(t), str(f))
    finally:
        for t in temp:
            if t.exists():
                t.unlink()

    print("\n" + log)
    print("FINISHED. Three files are in %s" % out.resolve())


def main():
    args = sys.argv[1:]
    out = None
    if "--out" in args:
        i = args.index("--out")
        if i + 1 >= len(args):
            sys.exit("STOPPED. Put a folder after --out.")
        out = args[i + 1]
        del args[i:i + 2]
    argument = " ".join(args)                            # a folder typed without quotes
    if not argument and sys.stdin and sys.stdin.isatty():
        argument = input("Pull date (YYYYMMDD) or folder: ")
    if not argument.strip():
        sys.exit("STOPPED. Type the pull date after the program name, like this:\n"
                 "   python fcs_monthly.py 20261001")
    try:
        run(argument, out)
    except StopRun as problem:
        sys.exit("\nSTOPPED. No files were written.\n%s" % problem)
    except PermissionError as problem:
        sys.exit("\nSTOPPED. No files were written.\nThis file or folder is open or locked: %s\n"
                 "Close it in Excel and run this again." % problem.filename)
    except Exception:
        traceback.print_exc()
        sys.exit("\nSTOPPED. No files were written.\nThis is a problem the program did not "
                 "expect. Send everything on this screen to the Research Manager.")


if __name__ == "__main__":
    main()
