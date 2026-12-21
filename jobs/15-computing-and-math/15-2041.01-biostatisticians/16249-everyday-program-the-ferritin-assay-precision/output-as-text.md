# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HPD-FER-014\_ANALYSIS.py

[Open the file](output/HPD-FER-014_ANALYSIS.py) · Python code, 54 KB

```
# =============================================================================
# PROGRAM     HPD-FER-014_ANALYSIS.py
# VERSION     1.0
# STUDY       HPD-FER-014, HPD Ferritin chemiluminescent immunoassay, human serum
# PURPOSE     Within-laboratory precision and method comparison analysis for ONE
#             reagent lot, per protocol HPD-FER-014 v2.0 (August 28, 2026),
#             section 9, with input and output as in the HPD-FER-014 Data
#             Specification v1.1 (September 14, 2026).
#
# INPUT       HPD-FER-014_PREC_<lot>.csv      precision data
#             HPD-FER-014_MC_<lot>.csv        method comparison data
#             HPD-FER-014_DEVLOG_<lot>.csv    deviation log
# OUTPUT      HPD-FER-014_RESULTS_<lot>.xlsx  results workbook, six sheets
#             HPD-FER-014_LOG_<lot>.txt       run log (protocol 9.5)
#
# REQUIRES    Python 3.12 with numpy, scipy and openpyxl.
#
# HOW TO RUN  Give the lot and the folders on the command line; the program file
#             then stays unchanged from lot to lot. For example:
#
#               python HPD-FER-014_ANALYSIS.py --lot F2611A
#                      --input-dir "D:\HPD-FER-014\Lot2\data"
#                      --output-dir "D:\HPD-FER-014\Lot2\results"
#
#             (one line). Any option left out takes its value from section 1,
#             SETTINGS, below. An existing workbook and log for the same lot in
#             the output folder are replaced.
#
#             Read the log after every run. It ends with STATUS: COMPLETED or
#             STATUS: STOPPED, and lists every warning. If the program stops, no
#             workbook is written and the log gives the reason.
#
# CONTENTS     1  Settings
#              2  Study constants from the protocol
#              3  Run log and error handling
#              4  Reading and checking the input files
#              5  Deviation log matching
#              6  Precision: exclusions and replicate screen        (9.2)
#              7  Precision: variance components and intervals      (9.2)
#              8  Method comparison: exclusions and analysis values (9.3)
#              9  Method comparison: weighted Deming, jackknife     (9.3)
#             10  Results workbook                                  (Output tab)
#             11  Main program
#
# INTERPRETATIONS
#   Points the protocol and the specification leave open, and what is done here.
#   Searching for the label (e.g. "INT-3") finds the code concerned. INT-3 to
#   INT-6 write a warning to the log whenever they affect a result.
#
#   INT-1  Workbook values are stored at full precision. The decimals on the
#          Output tab are applied as cell number formats, so they affect display
#          only.
#   INT-2  "First replicate" (the 4-hour rule) is the row with REP = 1. The
#          interval is absolute: it does not matter which method was run first.
#          Exactly 4 h 00 min is acceptable.
#   INT-3  Repeat subjects. The 9.3 exclusions are applied in order, so the
#          earliest specimen is chosen among those left after deviation log
#          exclusions. A later specimen therefore stands if the subject's first
#          one was removed by the deviation log. If the earliest specimen is
#          instead lost to the 4-hour or range rule, the later one is still a
#          repeat and is not brought back. Equal collection dates are resolved
#          by earlier first test time, then by specimen number.
#   INT-4  An EXCLUDE entry for a method comparison specimen removes the whole
#          specimen, even if the entry names one replicate: 9.3 excludes
#          specimens, and the output has no place for a removed replicate.
#   INT-5  A specimen with no result at all for one method, and none of the four
#          9.3 reasons, cannot be analyzed. 9.3 has no category for it. It is
#          excluded as NORESULT (the code used for PREC), and a NORESULT row is
#          added to the MC part of DISPOSITION only when this happens.
#   INT-6  A numeric method comparison result beyond the measuring interval,
#          which should have been reported with "<" or ">", is treated as out of
#          range.
#
# REVISION HISTORY
#   1.0    First issue.
# =============================================================================

import argparse
import csv
import datetime as dt
import hashlib
import math
import platform
import sys
import traceback
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

import numpy as np
import openpyxl
import scipy
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from scipy import stats


# =============================================================================
# 1  SETTINGS
#    Used when the matching command line option is not given. These are the only
#    lines that may be changed between lots. A relative folder is taken from the
#    folder the program is started in. On Windows keep the r before the quote,
#    e.g. r"D:\HPD-FER-014\Lot2\data".
# =============================================================================

LOT = "F2608A"        # reagent lot number                      (--lot)
INPUT_DIR = r"."      # folder holding the three input files    (--input-dir)
OUTPUT_DIR = r"."     # folder for the workbook and the log     (--output-dir)

# ------------------------- END OF SETTINGS -----------------------------------


# =============================================================================
# 2  STUDY CONSTANTS (protocol v2.0; do not change between lots)
# =============================================================================

PROGRAM_NAME = "HPD-FER-014_ANALYSIS.py"
PROGRAM_VERSION = "1.0"
STUDYID = "HPD-FER-014"
UNIT = "ng/mL"

# 5.1 and Table 5-1. SDs are Decimal so that the replicate screen is exact.
PRELIM_SD = {"P1": Decimal("0.40"), "P2": Decimal("0.75"), "P3": Decimal("2.4"),
             "P4": Decimal("6.2"), "P5": Decimal("19.5")}
POOLS = list(PRELIM_SD)
N_DAYS, N_RUNS, N_REPS = 20, 2, 2
SCREEN_FACTOR = Decimal("5.5")            # 9.2 replicate screen

# 5.2 Measuring intervals, ng/mL (lower, upper)
MEASURING_INTERVAL = {"CAND": (Decimal("5.0"), Decimal("1000")),
                      "COMP": (Decimal("3.0"), Decimal("1650"))}

# 9.1 and 9.3
CONF_LEVEL = 0.95
UPPER_P = 1 - (1 - CONF_LEVEL) / 2        # 0.975
MAX_INTERVAL_MIN = 4 * 60                 # 4 hours, in minutes
MIN_EVALUABLE = 100
DECISION_LEVELS = [15, 30, 300]
DEMING_TOL = 1e-8                         # convergence limit for a and b
DEMING_MAX_ITER = 500                     # safety stop only, not in protocol
LOA_FACTOR = 1.96

# 9.4 Acceptance criteria: (quantity judged, upper limit)
CRIT_REPEATABILITY = {"P1": ("SD", 0.60), "P2": ("CV", 3.5), "P3": ("CV", 3.5),
                      "P4": ("CV", 3.5), "P5": ("CV", 3.5)}
CRIT_WITHIN_LAB = {"P1": ("SD", 0.80), "P2": ("CV", 5.0), "P3": ("CV", 5.0),
                   "P4": ("CV", 5.0), "P5": ("CV", 5.0)}
CRIT_SLOPE = (0.90, 1.10)
CRIT_BIAS = {15: ("ABS", 1.5), 30: ("PCT", 10.0), 300: ("PCT", 10.0)}

# Data Specification: variables in each input file
COLUMNS = {
    "PREC": ["STUDYID", "LOT", "POOL", "DAY", "TESTDT", "RUN", "RUNID", "RUNSTAT",
             "REP", "TESTTM", "RESULT", "UNIT", "RESFL", "OPER"],
    "MC": ["STUDYID", "LOT", "SPECID", "SUBJID", "SEX", "AGE", "COLLDT", "METHOD",
           "REP", "TESTDTM", "RESULT", "UNIT", "COMMENT"],
    "DEVLOG": ["DEVNO", "STUDYID", "LOT", "DATASET", "SPECID", "POOL", "DAY", "RUN",
               "RUNID", "REP", "DEVDT", "DESCRIPTION", "DISPOSITION", "ENTBY",
               "CLOSEDT"],
}

# Data Specification, Output tab: exclusion categories in order of priority
PREC_REASONS = ["INVRUN", "DEVLOG", "NORESULT"]
MC_REASONS = ["DEVLOG", "REPSUBJ", "INTERVAL", "RANGE"]


# =============================================================================
# 3  RUN LOG AND ERROR HANDLING
# =============================================================================

class StopRun(Exception):
    """Raised when the data cannot be analyzed as the protocol describes."""


class RunLog:
    """Collects the log text. It is written to file once, at the end of the run,
    whether the run completed or stopped."""

    def __init__(self):
        self.lines = []
        self.warnings = []

    def write(self, text=""):
        self.lines.append(text)

    def section(self, title):
        self.lines += ["", title, "-" * len(title)]

    def warn(self, text):
        """Record a warning. All warnings are listed together in the log."""
        self.warnings.append(text)

    def save(self, path):
        path.write_text("\n".join(self.lines) + "\n", encoding="utf-8")


def sha256(path):
    """SHA-256 checksum, so the log identifies the exact file that was used."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


# =============================================================================
# 4  READING AND CHECKING THE INPUT FILES
#    Stops if the file could lead to a wrong result (wrong lot, unreadable
#    number, duplicate record). Warns if the data are usable but not as the
#    design expects (e.g. missing rows).
# =============================================================================

def read_csv(path, dataset):
    """Read one input file as text and check its header, study and lot.

    Every value is kept as received (text, outer blanks removed). Each row also
    gets LINE, its line number in the file, for use in messages.
    """
    if not path.is_file():
        raise StopRun(f"Input file not found: {path}")
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        header = [(name or "").strip() for name in (reader.fieldnames or [])]
        missing = [c for c in COLUMNS[dataset] if c not in header]
        if missing:
            raise StopRun(f"{path.name}: column(s) missing: {', '.join(missing)}")
        reader.fieldnames = header
        for raw in reader:
            # DictReader puts surplus fields under None, and gives None for
            # fields that are absent. Either means a broken line.
            if None in raw or None in raw.values():
                raise StopRun(f"{path.name} line {reader.line_num}: wrong number of fields")
            row = {name: value.strip() for name, value in raw.items()}
            if not any(row.values()):
                continue                              # wholly blank line
            row["LINE"] = reader.line_num
            rows.append(row)
    return rows


def check_study_and_lot(rows, dataset, lot):
    """Every record must belong to this study and to the lot requested."""
    for row in rows:
        if row["STUDYID"] != STUDYID or row["LOT"] != lot:
            raise StopRun(f"{dataset} line {row['LINE']}: study/lot is "
                          f"{row['STUDYID']}/{row['LOT']}, expected {STUDYID}/{lot}")


def check_code(row, column, allowed, dataset):
    """Stop if a coded variable holds a value not in the specification."""
    if row[column] not in allowed:
        raise StopRun(f"{dataset} line {row['LINE']}: {column} is '{row[column]}', "
                      f"expected {' or '.join(a or 'blank' for a in allowed)}")


def to_number(text, row, column, dataset):
    """Convert text to an exact decimal number; stop if it is not a number."""
    try:
        value = Decimal(text)
    except InvalidOperation:
        value = None
    if value is None or not value.is_finite():
        raise StopRun(f"{dataset} line {row['LINE']}: {column} is '{text}', not a number")
    return value


def to_integer(text, row, column, dataset):
    """Convert a whole number such as DAY or REP; blank gives None."""
    if text == "":
        return None
    value = to_number(text, row, column, dataset)
    if value != int(value):
        raise StopRun(f"{dataset} line {row['LINE']}: {column} is '{text}', not a whole number")
    return int(value)


def to_datetime(text, form, row, column, dataset):
    """Convert a date or date-time in the format of the specification."""
    try:
        return dt.datetime.strptime(text, form)
    except ValueError:
        raise StopRun(f"{dataset} line {row['LINE']}: {column} is '{text}', "
                      f"expected the form {form}") from None


def prepare_precision(rows, log):
    """Check and convert the PREC records. VALUE is the numeric result, or None
    if no result was reported."""
    seen = {}
    for row in rows:
        check_code(row, "POOL", POOLS, "PREC")
        check_code(row, "RUNSTAT", ["VALID", "INVALID"], "PREC")
        check_code(row, "UNIT", [UNIT], "PREC")
        check_code(row, "RESFL", ["", "NR"], "PREC")
        for column, top in (("DAY", N_DAYS), ("RUN", N_RUNS), ("REP", N_REPS)):
            row[column] = to_integer(row[column], row, column, "PREC")
            if row[column] is None or not 1 <= row[column] <= top:
                raise StopRun(f"PREC line {row['LINE']}: {column} must be 1 to {top}")
        if row["RUNID"] == "":
            raise StopRun(f"PREC line {row['LINE']}: RUNID is blank")

        row["VALUE"] = None
        if row["RESULT"] != "":
            row["VALUE"] = to_number(row["RESULT"], row, "RESULT", "PREC")
            if row["VALUE"] <= 0:
                raise StopRun(f"PREC line {row['LINE']}: RESULT is not above zero")
        if (row["RESULT"] == "") != (row["RESFL"] == "NR"):
            log.warn(f"PREC line {row['LINE']}: RESULT '{row['RESULT']}' and RESFL "
                     f"'{row['RESFL']}' disagree; the RESULT field was followed.")

        # RUNID identifies a run, so pool + RUNID + replicate must be unique.
        key = (row["POOL"], row["RUNID"], row["REP"])
        if key in seen:
            raise StopRun(f"PREC lines {seen[key]} and {row['LINE']}: duplicate record "
                          f"{key[0]} {key[1]} replicate {key[2]}")
        seen[key] = row["LINE"]

    # A RUNID must stand for one day and run number, with one status.
    by_runid = defaultdict(set)
    for row in rows:
        by_runid[row["RUNID"]].add((row["DAY"], row["RUN"], row["RUNSTAT"]))
    for runid, found in by_runid.items():
        if len(found) > 1:
            raise StopRun(f"PREC: run {runid} appears with more than one DAY, RUN or RUNSTAT")

    # Each pool, day, run number and replicate should have a record from a valid
    # run. A gap does not stop the analysis but is reported.
    valid = Counter((r["POOL"], r["DAY"], r["RUN"], r["REP"])
                    for r in rows if r["RUNSTAT"] == "VALID")
    for pool in POOLS:
        for day in range(1, N_DAYS + 1):
            for run in range(1, N_RUNS + 1):
                for rep in range(1, N_REPS + 1):
                    if valid[(pool, day, run, rep)] == 0:
                        log.warn(f"PREC: no record from a valid run for {pool} day {day} "
                                 f"run {run} replicate {rep}.")


def prepare_method_comparison(rows, log):
    """Check and convert the MC records, and group them by specimen.

    Returns a list of specimens in order of specimen number. Each is a dict:
      SPECID, SUBJID, COLLDT
      RESULTS   {(method, replicate): row}
    Each row gains VALUE (numeric result or None) and OUTSIDE (True if the
    result is below or above the measuring interval).
    """
    specimens = {}
    for row in rows:
        check_code(row, "METHOD", list(MEASURING_INTERVAL), "MC")
        check_code(row, "UNIT", [UNIT], "MC")
        row["REP"] = to_integer(row["REP"], row, "REP", "MC")
        if row["REP"] not in (1, 2):
            raise StopRun(f"MC line {row['LINE']}: REP must be 1 or 2")
        if row["SPECID"] == "" or row["SUBJID"] == "":
            raise StopRun(f"MC line {row['LINE']}: SPECID or SUBJID is blank")
        row["COLLDT"] = to_datetime(row["COLLDT"], "%Y-%m-%d", row, "COLLDT", "MC")
        row["TESTDTM"] = (to_datetime(row["TESTDTM"], "%Y-%m-%dT%H:%M", row, "TESTDTM", "MC")
                          if row["TESTDTM"] else None)

        # RESULT is a number, "<limit", ">limit", or blank if not reported.
        low, high = MEASURING_INTERVAL[row["METHOD"]]
        text = row["RESULT"]
        row["VALUE"], row["OUTSIDE"] = None, False
        if text[:1] in ("<", ">"):
            row["OUTSIDE"] = True
            limit = to_number(text[1:].strip(), row, "RESULT", "MC")
            if limit != (low if text[0] == "<" else high):
                log.warn(f"MC {row['SPECID']} {row['METHOD']} replicate {row['REP']}: "
                         f"'{text}' does not match the measuring interval {low} to {high}; "
                         f"treated as outside the interval.")
        elif text != "":
            row["VALUE"] = to_number(text, row, "RESULT", "MC")
            if not low <= row["VALUE"] <= high:                             # INT-6
                row["OUTSIDE"] = True
                log.warn(f"MC {row['SPECID']} {row['METHOD']} replicate {row['REP']}: "
                         f"numeric result {text} is beyond the measuring interval "
                         f"{low} to {high}; treated as outside the interval.")

        spec = specimens.setdefault(row["SPECID"], {
            "SPECID": row["SPECID"], "SUBJID": row["SUBJID"],
            "COLLDT": row["COLLDT"], "RESULTS": {}})
        if (spec["SUBJID"], spec["COLLDT"]) != (row["SUBJID"], row["COLLDT"]):
            raise StopRun(f"MC line {row['LINE']}: {row['SPECID']} has more than one "
                          f"subject number or collection date")
        key = (row["METHOD"], row["REP"])
        if key in spec["RESULTS"]:
            raise StopRun(f"MC line {row['LINE']}: duplicate record for {row['SPECID']} "
                          f"{key[0]} replicate {key[1]}")
        spec["RESULTS"][key] = row

    for spec in specimens.values():
        if len(spec["RESULTS"]) != 4:
            log.warn(f"MC {spec['SPECID']}: {len(spec['RESULTS'])} records received, 4 expected.")
    return sorted(specimens.values(), key=lambda s: s["SPECID"])


def prepare_deviations(rows):
    """Check and convert the DEVLOG records."""
    for row in rows:
        check_code(row, "DATASET", ["PREC", "MC"], "DEVLOG")
        check_code(row, "DISPOSITION", ["EXCLUDE", "RETAIN", "NOTE"], "DEVLOG")
        for column in ("DAY", "RUN", "REP"):
            row[column] = to_integer(row[column], row, column, "DEVLOG")
        # Only POOL, DAY, RUN, RUNID and REP may be left blank to mean "all".
        if row["DATASET"] == "MC" and row["SPECID"] == "":
            raise StopRun(f"DEVLOG line {row['LINE']}: {row['DEVNO']} is an MC entry "
                          f"without a specimen number")


# =============================================================================
# 5  DEVIATION LOG MATCHING
# =============================================================================

def matching_deviations(deviations, dataset, record):
    """Deviation log entries that apply to one record.

    A PREC entry applies if every key filled in (POOL, DAY, RUN, RUNID, REP)
    equals the record's value; a blank key applies to every value. RUNID is
    essential here: an invalidated run and its repeat have the same DAY and RUN
    and differ only in RUNID. An MC entry applies by SPECID.

    A record without REP (a replicate pair) matches an entry for either
    replicate.
    """
    found = []
    for entry in deviations:
        if entry["DATASET"] != dataset:
            continue
        if dataset == "MC":
            applies = entry["SPECID"] == record["SPECID"]
        else:
            applies = all(entry[key] in ("", None) or record.get(key) is None
                          or entry[key] == record[key]
                          for key in ("POOL", "DAY", "RUN", "RUNID", "REP"))
        if applies:
            found.append(entry)
    return found


def related_devno(entries):
    """Deviation numbers for the EXCEPTIONS sheet, without repeats."""
    return "; ".join(dict.fromkeys(entry["DEVNO"] for entry in entries)) or None


def has_exclude(entries):
    """Only EXCLUDE removes data; RETAIN and NOTE never do (protocol 9.1)."""
    return any(entry["DISPOSITION"] == "EXCLUDE" for entry in entries)


def check_deviations(deviations, precision, specimens, log):
    """Warn about entries that match nothing, or that may match too much."""
    for entry in deviations:
        name = f"DEVLOG {entry['DEVNO']} (line {entry['LINE']}, {entry['DISPOSITION']})"
        if entry["DATASET"] == "MC":
            hit = [s for s in specimens if s["SPECID"] == entry["SPECID"]]
            if entry["DISPOSITION"] == "EXCLUDE" and entry["REP"] is not None:   # INT-4
                log.warn(f"{name} names replicate {entry['REP']} only; the whole "
                         f"specimen {entry['SPECID']} was excluded.")
        else:
            hit = [r for r in precision if matching_deviations([entry], "PREC", r)]
            # Without a RUNID, an EXCLUDE meant for an invalidated run would
            # also remove its valid repeat.
            if entry["DISPOSITION"] == "EXCLUDE" and entry["RUNID"] == "":
                cells = defaultdict(set)
                for r in hit:
                    cells[(r["DAY"], r["RUN"])].add(r["RUNSTAT"])
                for (day, run), status in sorted(cells.items()):
                    if len(status) == 2:
                        log.warn(f"{name} has no RUNID and excludes both the invalidated "
                                 f"run and its repeat on day {day} run {run}. Confirm "
                                 f"that this is intended.")
        if not hit:
            log.warn(f"{name} matches no record in {entry['DATASET']}, so it had no effect. "
                     f"Check its keys.")


# =============================================================================
# 6  PRECISION: EXCLUSIONS AND REPLICATE SCREEN (protocol 9.2)
# =============================================================================

def classify_precision(precision, deviations):
    """Give every PREC record its REASON (None if evaluable).

    The order of the tests is the order in 9.2, so the first reason that
    applies is the one recorded.
    """
    for row in precision:
        row["DEVIATIONS"] = matching_deviations(deviations, "PREC", row)
        if row["RUNSTAT"] == "INVALID":
            row["REASON"] = "INVRUN"
        elif has_exclude(row["DEVIATIONS"]):
            row["REASON"] = "DEVLOG"
        elif row["VALUE"] is None:
            row["REASON"] = "NORESULT"
        else:
            row["REASON"] = None

    # After exclusions, only one result may remain for a pool, day, run number
    # and replicate. Two would mean that a run and its repeat are both in use.
    remaining = Counter((r["POOL"], r["DAY"], r["RUN"], r["REP"])
                        for r in precision if r["REASON"] is None)
    for (pool, day, run, rep), count in remaining.items():
        if count > 1:
            raise StopRun(f"PREC: {count} evaluable results for {pool} day {day} run {run} "
                          f"replicate {rep}. A run and its repeat are both marked VALID, and "
                          f"neither is excluded by the deviation log.")


def screen_replicates(precision, deviations):
    """List runs whose two evaluable replicates differ by more than 5.5 times
    the preliminary repeatability SD. The results stay in the analysis.

    Decimal arithmetic is used, so a difference exactly at the limit is not
    listed through binary rounding.
    """
    runs = defaultdict(list)
    for row in precision:
        if row["REASON"] is None:
            runs[(row["POOL"], row["DAY"], row["RUN"], row["RUNID"])].append(row["VALUE"])
    listed = []
    for (pool, day, run, runid), values in sorted(runs.items()):
        if len(values) == 2:
            difference = abs(values[0] - values[1])
            if difference > SCREEN_FACTOR * PRELIM_SD[pool]:
                pair = {"POOL": pool, "DAY": day, "RUN": run, "RUNID": runid}
                pair["DIFFERENCE"] = difference
                pair["DEVIATIONS"] = matching_deviations(deviations, "PREC", pair)
                listed.append(pair)
    return listed


# =============================================================================
# 7  PRECISION: VARIANCE COMPONENTS AND INTERVALS (protocol 9.2)
# =============================================================================

def sd_interval(sd, df):
    """Two-sided 95% chi-square confidence interval for an SD with df degrees of
    freedom: SD * sqrt(df / chi-square quantile)."""
    lower = sd * math.sqrt(df / stats.chi2.ppf(UPPER_P, df))
    upper = sd * math.sqrt(df / stats.chi2.ppf(1 - UPPER_P, df))
    return lower, upper


def judge_upper(sd, cv, criterion):
    """Compare the unrounded SD or CV with its upper limit (9.4)."""
    quantity, limit = criterion
    return "MET" if (sd if quantity == "SD" else cv) <= limit else "NOT MET"


def analyze_pool(pool, rows, log):
    """Nested ANOVA for one pool: y = mu + day + run(day) + error.

    rows: the evaluable PREC records of the pool.
    """
    # Cells: {day: {run: array of results}}. Every sum below runs over the cells
    # actually present, so lost cells and single replicates need no special case.
    cells = defaultdict(lambda: defaultdict(list))
    for row in rows:
        cells[row["DAY"]][row["RUN"]].append(float(row["VALUE"]))

    y = np.array([float(row["VALUE"]) for row in rows])
    n_total = len(y)                                             # N
    n_days = len(cells)                                          # D
    n_runs = sum(len(runs) for runs in cells.values())           # R
    if n_days < 2 or n_runs <= n_days or n_total <= n_runs:
        raise StopRun(f"PREC {pool}: too few evaluable results for the nested model "
                      f"({n_total} results, {n_runs} runs, {n_days} days)")
    grand_mean = y.mean()

    # Sequential (Type I) sums of squares, and the sums of squared cell counts
    # needed for the expected mean squares.
    ss_day = ss_run = ss_err = 0.0
    sum_day_n2 = 0.0           # sum over days of n_i^2
    sum_run_n2 = 0.0           # sum over runs of n_ij^2
    sum_run_n2_by_day = 0.0    # sum over days of (sum over its runs n_ij^2) / n_i
    for runs in cells.values():
        day_values = np.concatenate([np.array(v) for v in runs.values()])
        n_day, day_mean = len(day_values), day_values.mean()
        ss_day += n_day * (day_mean - grand_mean) ** 2
        sum_day_n2 += n_day ** 2
        for values in runs.values():
            values = np.array(values)
            ss_run += len(values) * (values.mean() - day_mean) ** 2
            ss_err += ((values - values.mean()) ** 2).sum()
            sum_run_n2 += len(values) ** 2
            sum_run_n2_by_day += len(values) ** 2 / n_day

    df = np.array([n_days - 1, n_runs - n_days, n_total - n_runs], dtype=float)
    ms = np.array([ss_day, ss_run, ss_err]) / df                 # day, run, error

    # Expected mean squares for unequal cell counts:
    #   E(MS_day) = Ve + k2*Vrun + k3*Vday
    #   E(MS_run) = Ve + k1*Vrun
    #   E(MS_err) = Ve
    # With no lost cells (20 x 2 x 2), k1 = 2, k2 = 2 and k3 = 4.
    k1 = (n_total - sum_run_n2_by_day) / df[1]
    k2 = (sum_run_n2_by_day - sum_run_n2 / n_total) / df[0]
    k3 = (n_total - sum_day_n2 / n_total) / df[0]

    # Solve for the components. Each is written as a linear combination of
    # (MS_day, MS_run, MS_err); these coefficients are used again for the
    # Satterthwaite degrees of freedom.
    coef = {
        "ERR": np.array([0.0, 0.0, 1.0]),
        "RUN": np.array([0.0, 1 / k1, -1 / k1]),
        "DAY": np.array([1 / k3, -k2 / (k1 * k3), (k2 / k1 - 1) / k3]),
    }
    solved = {name: float(c @ ms) for name, c in coef.items()}

    # Negative components become zero AFTER solving; the others are unchanged.
    # A zeroed component adds nothing to the within-laboratory coefficients.
    variance = {}
    coef_wl = np.zeros(3)
    for name in ("ERR", "RUN", "DAY"):
        if solved[name] < 0:
            variance[name] = 0.0
            label = {"RUN": "between-run", "DAY": "between-day"}[name]
            log.warn(f"PREC {pool}: {label} variance component was negative "
                     f"({solved[name]:.6g}) and was set to zero per protocol 9.2.")
        else:
            variance[name] = solved[name]
            coef_wl += coef[name]
    var_wl = sum(variance.values())                              # = coef_wl @ ms

    # Satterthwaite degrees of freedom, not rounded.
    terms = coef_wl * ms
    df_wl = float(terms.sum() ** 2 / (terms ** 2 / df).sum())

    def sd_cv(v):
        return math.sqrt(v), 100 * math.sqrt(v) / grand_mean

    sd_r, cv_r = sd_cv(variance["ERR"])
    sd_run, cv_run = sd_cv(variance["RUN"])
    sd_day, cv_day = sd_cv(variance["DAY"])
    sd_wl, cv_wl = sd_cv(var_wl)
    lcl_r, ucl_r = sd_interval(sd_r, df[2])
    lcl_wl, ucl_wl = sd_interval(sd_wl, df_wl)

    log.write(f"  {pool}: N={n_total}, days={n_days}, runs={n_runs}; "
              f"df day/run/error = {df[0]:.0f}/{df[1]:.0f}/{df[2]:.0f}")
    log.write(f"      MS day/run/error = {ms[0]:.6g} / {ms[1]:.6g} / {ms[2]:.6g}; "
              f"k1={k1:.6f}, k2={k2:.6f}, k3={k3:.6f}")
    log.write(f"      Variance components as solved, day/run/error = "
              f"{solved['DAY']:.6g} / {solved['RUN']:.6g} / {solved['ERR']:.6g}")

    return {"POOL": pool, "N": n_total, "NDAYS": n_days, "NRUNS": n_runs,
            "MEAN": float(grand_mean), "SD_R": sd_r, "CV_R": cv_r,
            "SD_RUN": sd_run, "CV_RUN": cv_run, "SD_DAY": sd_day, "CV_DAY": cv_day,
            "SD_WL": sd_wl, "CV_WL": cv_wl,
            "DF_R": float(df[2]), "LCL_R": lcl_r, "UCL_R": ucl_r,
            "DF_WL": df_wl, "LCL_WL": lcl_wl, "UCL_WL": ucl_wl,
            "CRIT_R": judge_upper(sd_r, cv_r, CRIT_REPEATABILITY[pool]),
            "CRIT_WL": judge_upper(sd_wl, cv_wl, CRIT_WITHIN_LAB[pool])}


# =============================================================================
# 8  METHOD COMPARISON: EXCLUSIONS AND ANALYSIS VALUES (protocol 9.3)
# =============================================================================

def analysis_value(specimen, method):
    """Mean of the two replicates, or the single result if one is missing.

    Returns (value, outside). value is None if any replicate is outside the
    measuring interval or if no result was reported.
    """
    rows = [specimen["RESULTS"][(method, rep)] for rep in (1, 2)
            if (method, rep) in specimen["RESULTS"]]
    outside = any(row["OUTSIDE"] for row in rows)
    values = [row["VALUE"] for row in rows if row["VALUE"] is not None]
    if outside or not values:
        return None, outside
    return float(sum(values) / len(values)), outside


def first_test_time(specimen, method):
    """Date and time of replicate 1 (INT-2), or None if not recorded."""
    row = specimen["RESULTS"].get((method, 1))
    return row["TESTDTM"] if row else None


def classify_specimens(specimens, deviations, log):
    """Add analysis values and exclusion REASON (None if evaluable) to every
    specimen, taking the reasons in the order given in 9.3."""

    for spec in specimens:
        # x = comparator, y = candidate
        spec["X"], x_outside = analysis_value(spec, "COMP")
        spec["Y"], y_outside = analysis_value(spec, "CAND")
        spec["OUTSIDE"] = x_outside or y_outside
        spec["DEVIATIONS"] = matching_deviations(deviations, "MC", spec)
        # Reason 1: deviation log
        spec["REASON"] = "DEVLOG" if has_exclude(spec["DEVIATIONS"]) else None

    # Reason 2: repeat subject. Choose the earliest specimen among those not
    # removed by the deviation log (INT-3).
    by_subject = defaultdict(list)
    for spec in specimens:
        by_subject[spec["SUBJID"]].append(spec)
    for subject, group in by_subject.items():
        if len(group) == 1:
            continue
        group.sort(key=lambda s: (
            s["COLLDT"],
            min((r["TESTDTM"] for r in s["RESULTS"].values() if r["TESTDTM"]),
                default=dt.datetime.max),
            s["SPECID"]))
        remaining = [s for s in group if s["REASON"] is None]
        for spec in remaining[1:]:
            spec["REASON"] = "REPSUBJ"
        if len(remaining) > 1 and remaining[0]["COLLDT"] == remaining[1]["COLLDT"]:
            log.warn(f"MC subject {subject}: specimens with the same collection date; "
                     f"{remaining[0]['SPECID']} was kept (earlier test time, then "
                     f"specimen number).")
        if remaining and remaining[0] is not group[0]:
            log.warn(f"MC subject {subject}: the earliest specimen {group[0]['SPECID']} is "
                     f"excluded by the deviation log, so {remaining[0]['SPECID']} was kept "
                     f"as the subject's specimen. Confirm that this is intended.")

    for spec in specimens:
        # Reason 3: more than 4 hours between the first replicates
        cand, comp = first_test_time(spec, "CAND"), first_test_time(spec, "COMP")
        spec["MINUTES"] = (abs((cand - comp).total_seconds()) / 60
                           if cand and comp else None)
        if spec["REASON"] is None and spec["MINUTES"] is None:
            log.warn(f"MC {spec['SPECID']}: time of a first replicate is missing; the "
                     f"4-hour rule could not be checked.")
        if spec["REASON"] is None and (spec["MINUTES"] or 0) > MAX_INTERVAL_MIN:
            spec["REASON"] = "INTERVAL"
        # Reason 4: any replicate outside the measuring interval
        if spec["REASON"] is None and spec["OUTSIDE"]:
            spec["REASON"] = "RANGE"
        # Not covered by 9.3: no result at all for a method (INT-5)
        if spec["REASON"] is None and (spec["X"] is None or spec["Y"] is None):
            spec["REASON"] = "NORESULT"
            log.warn(f"MC {spec['SPECID']}: no result for one or both methods, a case "
                     f"protocol 9.3 does not cover. Excluded as NORESULT.")

        # Differences for MC_PAIRS: given whenever both values exist, also for
        # specimens that are excluded for another reason.
        spec["DIFF"] = spec["PCTDIFF"] = None
        if spec["X"] is not None and spec["Y"] is not None:
            spec["DIFF"] = spec["Y"] - spec["X"]
            spec["PCTDIFF"] = 100 * spec["DIFF"] / ((spec["X"] + spec["Y"]) / 2)

    # A subject can lose both specimens: the later one as a repeat and the
    # earliest one to a later rule. Report it (INT-3).
    for spec in specimens:
        if spec["REASON"] == "REPSUBJ":
            for kept in by_subject[spec["SUBJID"]]:
                if kept["REASON"] in ("INTERVAL", "RANGE", "NORESULT"):
                    log.warn(f"MC subject {spec['SUBJID']}: earliest specimen {kept['SPECID']} "
                             f"is excluded as {kept['REASON']}; repeat specimen "
                             f"{spec['SPECID']} was not brought back.")


# =============================================================================
# 9  METHOD COMPARISON: WEIGHTED DEMING, JACKKNIFE (protocol 9.3)
# =============================================================================

def deming_step(x, y, w):
    """Deming intercept and slope for given weights, error ratio lambda = 1.

    With weighted means and weighted sums of squares Sxx, Syy and products Sxy,
      b = [Syy - Sxx + sqrt((Syy - Sxx)^2 + 4 Sxy^2)] / (2 Sxy),  a = ybar - b xbar
    """
    x_bar, y_bar = np.average(x, weights=w), np.average(y, weights=w)
    sxx = (w * (x - x_bar) ** 2).sum()
    syy = (w * (y - y_bar) ** 2).sum()
    sxy = (w * (x - x_bar) * (y - y_bar)).sum()
    b = (syy - sxx + math.sqrt((syy - sxx) ** 2 + 4 * sxy ** 2)) / (2 * sxy)
    return y_bar - b * x_bar, b


def weighted_deming(x, y):
    """Iteratively weighted Deming regression of y on x (9.3).

    Returns intercept, slope and the number of iterations, i.e. the number of
    weighted fits made after the unweighted starting fit.
    """
    a, b = deming_step(x, y, np.ones(len(x)))        # unweighted starting fit
    for iteration in range(1, DEMING_MAX_ITER + 1):
        d = y - a - b * x                            # distance from the line
        x_hat = x + b * d / (1 + b ** 2)             # estimated true values
        y_hat = y - d / (1 + b ** 2)
        w = 1 / ((x_hat + y_hat) / 2) ** 2           # proportional error
        a_new, b_new = deming_step(x, y, w)
        converged = abs(a_new - a) <= DEMING_TOL and abs(b_new - b) <= DEMING_TOL
        a, b = a_new, b_new
        if converged:
            return float(a), float(b), iteration
    raise StopRun(f"Weighted Deming regression did not converge in {DEMING_MAX_ITER} iterations")


def method_comparison(specimens, log):
    """Regression, bias and supporting statistics for the evaluable specimens.

    Returns the rows of the METHCOMP and BIAS sheets.
    """
    evaluable = [s for s in specimens if s["REASON"] is None]
    n = len(evaluable)
    if n < 3:
        raise StopRun(f"MC: only {n} evaluable specimens; regression is not possible")
    if n < MIN_EVALUABLE:
        log.warn(f"MC: {n} evaluable specimens; the protocol requires at least {MIN_EVALUABLE}.")
    x = np.array([s["X"] for s in evaluable])
    y = np.array([s["Y"] for s in evaluable])
    levels = np.array(DECISION_LEVELS, dtype=float)

    def all_parameters(a, b):
        """Slope, intercept and bias B = a + (b - 1) Xc at each decision level."""
        return np.concatenate([[b, a], a + (b - 1) * levels])

    # Full-sample fit
    a, b, iterations = weighted_deming(x, y)
    estimate = all_parameters(a, b)

    # Jackknife: leave out one specimen at a time and repeat the whole iterative
    # fit, then SE = sqrt[(n-1)/n * sum((theta_i - mean of theta_i)^2)].
    left_out, jack_iterations = [], []
    for i in range(n):
        keep = np.arange(n) != i
        a_i, b_i, iter_i = weighted_deming(x[keep], y[keep])
        left_out.append(all_parameters(a_i, b_i))
        jack_iterations.append(iter_i)
    left_out = np.array(left_out)
    se = np.sqrt((n - 1) / n * ((left_out - left_out.mean(axis=0)) ** 2).sum(axis=0))
    t_fit = stats.t.ppf(UPPER_P, n - 2)
    lower, upper = estimate - t_fit * se, estimate + t_fit * se

    # Supporting statistics
    r = float(np.corrcoef(x, y)[0, 1])
    pct = 100 * (y - x) / ((x + y) / 2)
    pct_mean, pct_sd = float(pct.mean()), float(pct.std(ddof=1))
    half_width = float(stats.t.ppf(UPPER_P, n - 1)) * pct_sd / math.sqrt(n)

    # Acceptance (9.4): the unrounded interval must lie entirely within limits
    def within(low, high, limits):
        return "MET" if low >= limits[0] and high <= limits[1] else "NOT MET"

    def row(param, est, se_=None, lcl=None, ucl=None, crit=None):
        return {"PARAM": param, "ESTIMATE": est, "SE": se_, "LCL": lcl, "UCL": ucl, "CRIT": crit}

    slope, intercept = 0, 1                          # positions in the arrays
    methcomp = [
        row("N", n, crit="MET" if n >= MIN_EVALUABLE else "NOT MET"),
        row("SLOPE", b, float(se[slope]), float(lower[slope]), float(upper[slope]),
            within(lower[slope], upper[slope], CRIT_SLOPE)),
        row("INTERCEPT", a, float(se[intercept]), float(lower[intercept]),
            float(upper[intercept])),
        row("PEARSON_R", r),
        row("PCTDIFF_MEAN", pct_mean, None, pct_mean - half_width, pct_mean + half_width),
        row("PCTDIFF_SD", pct_sd),
        row("LOA_LOWER", pct_mean - LOA_FACTOR * pct_sd),
        row("LOA_UPPER", pct_mean + LOA_FACTOR * pct_sd),
    ]

    bias = []
    for position, level in enumerate(DECISION_LEVELS, start=2):
        to_pct = 100 / level
        item = {"MDL": level, "BIAS": float(estimate[position]), "SE": float(se[position]),
                "LCL": float(lower[position]), "UCL": float(upper[position])}

… (the rest is in the original file)
```

## HPD-FER-014\_LOG\_F2608A.txt

[Open the file](output/HPD-FER-014_LOG_F2608A.txt) · text, 5 KB

```
HPD-FER-014 ANALYSIS RUN LOG, LOT F2608A

PROGRAM AND SOFTWARE
--------------------
  Program        HPD-FER-014_ANALYSIS.py, version 1.0
  Program file   SHA-256 67d9dc4d93d4930f3a073b534b2c1db43a2a3fc0b681b295da21c8a8ff824e48
  Run started    2026-12-11 18:15:20 +0000
  Python         3.13.18 (Linux x86_64)
  Packages       numpy 2.5.3, scipy 1.18.1, openpyxl 3.1.5
  Reagent lot    F2608A
  Input folder   /work/inputs
  Output folder  /work/output

INPUT FILES
-----------
  PREC    /work/inputs/HPD-FER-014_PREC_F2608A.csv
          410 data records; SHA-256 d9266c815c85ed229c1b13cb27ef4f6486504d3a3bdbe914dd009c9bf8c119d1
  MC      /work/inputs/HPD-FER-014_MC_F2608A.csv
          512 data records; SHA-256 dd91b44b97dfd1afe7ff7623efa4ba5d6dec8553f3df6b95021e1de12237d4e6
  DEVLOG  /work/inputs/HPD-FER-014_DEVLOG_F2608A.csv
          12 data records; SHA-256 abaae5a6e41b2fdcd9554835d6104c6bd7046169f6693056ef42aceb6cec8cd7

RECORDS READ, EXCLUDED AND ANALYZED
-----------------------------------
  PREC (results)
             RECEIVED     INVRUN     DEVLOG   NORESULT  EVALUABLE
    P1             82          2          0          1         79
    P2             82          2          2          0         78
    P3             82          2          2          0         78
    P4             82          2          0          0         80
    P5             82          2          0          1         79
    All           410         10          4          2        394
  MC (specimens)
             RECEIVED     DEVLOG    REPSUBJ   INTERVAL      RANGE  EVALUABLE
    All           128          2          3          3          7        113
  Replicate pairs listed by the 5.5 SD screen (retained): 1
  Each exclusion and listed pair is itemized on the EXCEPTIONS sheet.

PRECISION MODEL
---------------
  P1: N=79, days=20, runs=40; df day/run/error = 19/20/39
      MS day/run/error = 0.759718 / 0.308483 / 0.160146; k1=1.966667, k2=1.983122, k3=3.949367
      Variance components as solved, day/run/error = 0.113941 / 0.0754257 / 0.160146
  P2: N=78, days=20, runs=39; df day/run/error = 19/19/39
      MS day/run/error = 1.44882 / 0.680884 / 0.696833; k1=2.000000, k2=2.000000, k3=3.897436
      Variance components as solved, day/run/error = 0.197036 / -0.00797456 / 0.696833
  P3: N=78, days=20, runs=39; df day/run/error = 19/19/39
      MS day/run/error = 20.2812 / 8.69539 / 5.50731; k1=2.000000, k2=2.000000, k3=3.897436
      Variance components as solved, day/run/error = 2.97269 / 1.59404 / 5.50731
  P4: N=80, days=20, runs=40; df day/run/error = 19/20/40
      MS day/run/error = 134.003 / 101.654 / 51.492; k1=2.000000, k2=2.000000, k3=4.000000
      Variance components as solved, day/run/error = 8.08741 / 25.0809 / 51.492
  P5: N=79, days=20, runs=40; df day/run/error = 19/20/39
      MS day/run/error = 2167.63 / 810.921 / 299.852; k1=1.966667, k2=1.983122, k3=3.949367
      Variance components as solved, day/run/error = 342.443 / 259.865 / 299.852

METHOD COMPARISON REGRESSION
----------------------------
  Evaluable specimens: 113; comparator range 5.800 to 903.600 ng/mL
  Regression iterations, full sample: 4 (convergence limit 1e-08 for intercept and slope)
  Regression iterations, 113 jackknife fits: 3 to 4 per fit, 450 in total

ACCEPTANCE CRITERIA (judged on unrounded values)
------------------------------------------------
  P1 repeatability      SD 0.400 ng/mL, limit 0.60         MET
  P1 within-laboratory  SD 0.591 ng/mL, limit 0.80         MET
  P2 repeatability      CV 2.85%, limit 3.5%               MET
  P2 within-laboratory  CV 3.23%, limit 5.0%               MET
  P3 repeatability      CV 2.07%, limit 3.5%               MET
  P3 within-laboratory  CV 2.80%, limit 5.0%               MET
  P4 repeatability      CV 2.33%, limit 3.5%               MET
  P4 within-laboratory  CV 2.99%, limit 5.0%               MET
  P5 repeatability      CV 2.13%, limit 3.5%               MET
  P5 within-laboratory  CV 3.70%, limit 5.0%               MET
  MC evaluable specimens    113, minimum 100                   MET
  MC slope    1.0149 (95% CI 1.0030 to 1.0268), limits 0.90 to 1.10   MET
  MC bias at  15 ng/mL   1.018 ng/mL (95% CI 0.805 to 1.231), limits +/-1.5 ng/mL   MET
  MC bias at  30 ng/mL   4.14% (95% CI 3.12 to 5.15), limits +/-10%   MET
  MC bias at 300 ng/mL   1.75% (95% CI 0.61 to 2.90), limits +/-10%   MET

WARNINGS (1)
------------
  1. PREC P2: between-run variance component was negative (-0.00797456) and was set to zero per protocol 9.2.

OUTPUT
------
  /work/output/HPD-FER-014_RESULTS_F2608A.xlsx
  /work/output/HPD-FER-014_LOG_F2608A.txt

STATUS: COMPLETED WITH 1 WARNING(S)
```

## HPD-FER-014\_RESULTS\_F2608A.xlsx

[Open the file](output/HPD-FER-014_RESULTS_F2608A.xlsx) · Excel workbook, 20 KB

**Sheet: DISPOSITION**

| LOT | DATASET | POOL | CATEGORY | N |
|---|---|---|---|---|
| F2608A | PREC | P1 | RECEIVED | 82 |
| F2608A | PREC | P1 | INVRUN | 2 |
| F2608A | PREC | P1 | DEVLOG | 0 |
| F2608A | PREC | P1 | NORESULT | 1 |
| F2608A | PREC | P1 | EVALUABLE | 79 |
| F2608A | PREC | P2 | RECEIVED | 82 |
| F2608A | PREC | P2 | INVRUN | 2 |
| F2608A | PREC | P2 | DEVLOG | 2 |
| F2608A | PREC | P2 | NORESULT | 0 |
| F2608A | PREC | P2 | EVALUABLE | 78 |
| F2608A | PREC | P3 | RECEIVED | 82 |
| F2608A | PREC | P3 | INVRUN | 2 |
| F2608A | PREC | P3 | DEVLOG | 2 |
| F2608A | PREC | P3 | NORESULT | 0 |
| F2608A | PREC | P3 | EVALUABLE | 78 |
| F2608A | PREC | P4 | RECEIVED | 82 |
| F2608A | PREC | P4 | INVRUN | 2 |
| F2608A | PREC | P4 | DEVLOG | 0 |
| F2608A | PREC | P4 | NORESULT | 0 |
| F2608A | PREC | P4 | EVALUABLE | 80 |
| F2608A | PREC | P5 | RECEIVED | 82 |
| F2608A | PREC | P5 | INVRUN | 2 |
| F2608A | PREC | P5 | DEVLOG | 0 |
| F2608A | PREC | P5 | NORESULT | 1 |
| F2608A | PREC | P5 | EVALUABLE | 79 |
| F2608A | MC |   | RECEIVED | 128 |
| F2608A | MC |   | DEVLOG | 2 |
| F2608A | MC |   | REPSUBJ | 3 |
| F2608A | MC |   | INTERVAL | 3 |
| F2608A | MC |   | RANGE | 7 |
| F2608A | MC |   | EVALUABLE | 113 |

**Sheet: PRECISION**

| LOT | POOL | N | NDAYS | NRUNS | MEAN | SD\_R | CV\_R | SD\_RUN | CV\_RUN | SD\_DAY | CV\_DAY | SD\_WL | CV\_WL | DF\_R | LCL\_R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F2608A | P1 | 79 | 20 | 40 | 12.4035 | 0.4002 | 3.2264 | 0.2746 | 2.2142 | 0.3376 | 2.7214 | 0.5912 | 4.7663 | 39 | 0.3278 |
| F2608A | P2 | 78 | 20 | 39 | 29.3069 | 0.8348 | 2.8484 | 0 | 0 | 0.4439 | 1.5146 | 0.9454 | 3.226 | 39 | 0.6838 |
| F2608A | P3 | 78 | 20 | 39 | 113.219 | 2.3468 | 2.0728 | 1.2626 | 1.1151 | 1.7241 | 1.5228 | 3.174 | 2.8034 | 39 | 1.9224 |
| F2608A | P4 | 80 | 20 | 40 | 308.027 | 7.1758 | 2.3296 | 5.0081 | 1.6259 | 2.8438 | 0.9232 | 9.2011 | 2.9871 | 40 | 5.8914 |
| F2608A | P5 | 79 | 20 | 40 | 812.681 | 17.3162 | 2.1308 | 16.1203 | 1.9836 | 18.5052 | 2.2771 | 30.036 | 3.6959 | 39 | 14.1848 |

… (more columns in the original file)

**Sheet: METHCOMP**

| LOT | PARAM | ESTIMATE | SE | LCL | UCL | CRIT |
|---|---|---|---|---|---|---|
| F2608A | N | 113 |   |   |   | MET |
| F2608A | SLOPE | 1.0149 | 0.006 | 1.003 | 1.0268 | MET |
| F2608A | INTERCEPT | 0.7946 | 0.1255 | 0.546 | 1.0432 |   |
| F2608A | PEARSON\_R | 0.9986 |   |   |   |   |
| F2608A | PCTDIFF\_MEAN | 4.0416 |   | 2.8974 | 5.1857 |   |
| F2608A | PCTDIFF\_SD | 6.1386 |   |   |   |   |
| F2608A | LOA\_LOWER | -7.9902 |   |   |   |   |
| F2608A | LOA\_UPPER | 16.0733 |   |   |   |   |

**Sheet: BIAS**

| LOT | MDL | BIAS | SE | LCL | UCL | PCTBIAS | PCTLCL | PCTUCL | CRIT |
|---|---|---|---|---|---|---|---|---|---|
| F2608A | 15 | 1.018 | 0.1076 | 0.8047 | 1.2313 | 6.7864 | 5.3644 | 8.2085 | MET |
| F2608A | 30 | 1.2413 | 0.1536 | 0.9369 | 1.5458 | 4.1378 | 3.123 | 5.1526 | MET |
| F2608A | 300 | 5.2619 | 1.7334 | 1.827 | 8.6968 | 1.754 | 0.609 | 2.8989 | MET |

**Sheet: MC\_PAIRS**

| LOT | SPECID | SUBJID | X | Y | DIFF | PCTDIFF | ANLFL | EXCLREAS |
|---|---|---|---|---|---|---|---|---|
| F2608A | FC001 | 014-1001 | 398 | 410.95 | 12.95 | 3.2017 | Y |   |
| F2608A | FC002 | 014-1088 | 23.65 | 25.7 | 2.05 | 8.308 | Y |   |
| F2608A | FC003 | 014-1177 | 148.1 | 153.65 | 5.55 | 3.6785 | Y |   |
| F2608A | FC004 | 014-1011 | 304.9 | 299.2 | -5.7 | -1.8871 | Y |   |
| F2608A | FC005 | 014-1106 | 15 | 17.355 | 2.355 | 14.5573 | Y |   |
| F2608A | FC006 | 014-1075 | 32.1 | 33.835 | 1.735 | 5.2628 | N | DEVLOG |
| F2608A | FC007 | 014-1100 | 19.8 | 20.44 | 0.64 | 3.1809 | Y |   |
| F2608A | FC008 | 014-1099 | 72.1 | 79.705 | 7.605 | 10.0194 | Y |   |
| F2608A | FC009 | 014-1059 | 5.8 | 7.005 | 1.205 | 18.8208 | Y |   |
| F2608A | FC010 | 014-1079 | 770.7 | 747.65 | -23.05 | -3.0362 | Y |   |
| F2608A | FC011 | 014-1149 | 39 | 37.89 | -1.11 | -2.8872 | Y |   |
| F2608A | FC012 | 014-1034 | 288.9 | 327.3 | 38.4 | 12.4635 | Y |   |
| F2608A | FC013 | 014-1017 | 715.4 | 745.55 | 30.15 | 4.1275 | Y |   |
| F2608A | FC014 | 014-1136 | 28.65 | 28.475 | -0.175 | -0.6127 | Y |   |
| F2608A | FC015 | 014-1157 | 58.85 | 56.52 | -2.33 | -4.0392 | Y |   |
| F2608A | FC016 | 014-1108 | 63.65 | 62.015 | -1.635 | -2.6022 | Y |   |
| F2608A | FC017 | 014-1185 | 67.6 | 71.42 | 3.82 | 5.4956 | Y |   |
| F2608A | FC018 | 014-1122 | 10.8 | 11.715 | 0.915 | 8.1279 | Y |   |
| F2608A | FC019 | 014-1159 | 39.15 | 43.265 | 4.115 | 9.986 | Y |   |
| F2608A | FC020 | 014-1146 | 36.8 | 39.28 | 2.48 | 6.5195 | Y |   |
| F2608A | FC021 | 014-1089 | 22.75 | 21.32 | -1.43 | -6.4897 | Y |   |
| F2608A | FC022 | 014-1153 | 16.3 | 16.89 | 0.59 | 3.5553 | Y |   |
| F2608A | FC023 | 014-1189 | 297.15 | 289.25 | -7.9 | -2.6944 | Y |   |
| F2608A | FC024 | 014-1053 | 691.25 | 670.45 | -20.8 | -3.055 | Y |   |
| F2608A | FC025 | 014-1074 | 76.3 | 79.695 | 3.395 | 4.3527 | Y |   |
| F2608A | FC026 | 014-1142 | 220.95 | 219.95 | -1 | -0.4536 | Y |   |
| F2608A | FC027 | 014-1139 | 167.75 | 168.8 | 1.05 | 0.624 | Y |   |
| F2608A | FC028 | 014-1033 | 44.7 | 48.1 | 3.4 | 7.3276 | Y |   |
| F2608A | FC029 | 014-1180 | 47.6 | 47.53 | -0.07 | -0.1472 | Y |   |
| F2608A | FC030 | 014-1092 | 302.4 | 297.45 | -4.95 | -1.6504 | Y |   |
| F2608A | FC031 | 014-1171 | 9.3 | 9.375 | 0.075 | 0.8032 | Y |   |
| F2608A | FC032 | 014-1019 | 31.85 | 36.565 | 4.715 | 13.7835 | Y |   |
| F2608A | FC033 | 014-1012 | 793 | 844.85 | 51.85 | 6.3315 | Y |   |
| F2608A | FC034 | 014-1109 | 834.3 | 834.4 | 0.1 | 0.012 | Y |   |
| F2608A | FC035 | 014-1187 | 6.7 | 7.445 | 0.745 | 10.5338 | Y |   |
| F2608A | FC036 | 014-1041 | 94.9 | 92.755 | -2.145 | -2.2861 | Y |   |
| F2608A | FC037 | 014-1143 | 514.4 | 573.45 | 59.05 | 10.8563 | Y |   |
| F2608A | FC038 | 014-1024 | 903.6 | 912.55 | 8.95 | 0.9856 | Y |   |
| F2608A | FC039 | 014-1170 | 59.8 | 56.655 | -3.145 | -5.4012 | Y |   |
| F2608A | FC040 | 014-1006 | 17.35 | 17.635 | 0.285 | 1.6293 | Y |   |
| F2608A | FC041 | 014-1057 | 12.15 | 14.445 | 2.295 | 17.2589 | Y |   |
| F2608A | FC042 | 014-1135 | 1109.55 |   |   |   | N | RANGE |
| F2608A | FC043 | 014-1165 | 9.75 | 10.55 | 0.8 | 7.8818 | Y |   |
| F2608A | FC044 | 014-1036 | 310.4 | 299.55 | -10.85 | -3.5577 | Y |   |
| F2608A | FC045 | 014-1119 | 14.8 | 15.915 | 1.115 | 7.2603 | Y |   |
| F2608A | FC046 | 014-1029 | 1083.35 |   |   |   | N | RANGE |
| F2608A | FC047 | 014-1069 | 3.4 |   |   |   | N | RANGE |
| F2608A | FC048 | 014-1054 | 633.35 | 639.35 | 6 | 0.9429 | Y |   |
| F2608A | FC049 | 014-1022 | 233 | 257.15 | 24.15 | 9.8541 | N | INTERVAL |
| F2608A | FC050 | 014-1155 | 127.55 | 140.9 | 13.35 | 9.946 | N | INTERVAL |
| F2608A | FC051 | 014-1013 | 128.8 | 128.15 | -0.65 | -0.5059 | N | INTERVAL |
| F2608A | FC052 | 014-1179 | 21.55 | 22.005 | 0.455 | 2.0893 | Y |   |
| F2608A | FC053 | 014-1052 | 409.55 | 412.15 | 2.6 | 0.6328 | Y |   |
| F2608A | FC054 | 014-1080 | 14.75 | 17.255 | 2.505 | 15.6538 | Y |   |
| F2608A | FC055 | 014-1181 | 6.4 | 7.675 | 1.275 | 18.1172 | Y |   |
| F2608A | FC056 | 014-1083 | 27.55 | 28.94 | 1.39 | 4.9212 | Y |   |
| F2608A | FC057 | 014-1037 | 74.5 | 78.145 | 3.645 | 4.7758 | Y |   |
| F2608A | FC058 | 014-1172 | 104.75 | 105.1 | 0.35 | 0.3336 | Y |   |
| F2608A | FC059 | 014-1121 | 240.5 | 235.65 | -4.85 | -2.0372 | Y |   |

… (69 more rows in the original file)

**Sheet: EXCEPTIONS**

| LOT | DATASET | SPECID | POOL | DAY | RUN | RUNID | REP | RESULT | REASON | ACTION | DEVNO |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2608A | PREC |   | P1 | 7 | 2 | UT2224 | 1 | 13.58 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P1 | 7 | 2 | UT2224 | 2 | 13.86 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P1 | 18 | 1 | UT2275 | 1 |   | NORESULT | EXCLUDED | DV-08 |
| F2608A | PREC |   | P2 | 7 | 2 | UT2224 | 1 | 32.19 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P2 | 7 | 2 | UT2224 | 2 | 32.18 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P2 | 12 | 1 | UT2247 | 1 | 104.1 | DEVLOG | EXCLUDED | DV-03 |
| F2608A | PREC |   | P2 | 12 | 1 | UT2247 | 2 | 111.3 | DEVLOG | EXCLUDED | DV-03 |
| F2608A | PREC |   | P3 | 7 | 2 | UT2224 | 1 | 122.8 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P3 | 7 | 2 | UT2224 | 2 | 126.8 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P3 | 12 | 1 | UT2247 | 1 | 29.43 | DEVLOG | EXCLUDED | DV-03 |
| F2608A | PREC |   | P3 | 12 | 1 | UT2247 | 2 | 29.3 | DEVLOG | EXCLUDED | DV-03 |
| F2608A | PREC |   | P4 | 7 | 2 | UT2224 | 1 | 339.9 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P4 | 7 | 2 | UT2224 | 2 | 326 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P5 | 3 | 1 | UT2207 | 2 |   | NORESULT | EXCLUDED | DV-01 |
| F2608A | PREC |   | P5 | 7 | 2 | UT2224 | 1 | 902.1 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P5 | 7 | 2 | UT2224 | 2 | 933.2 | INVRUN | EXCLUDED | DV-02 |
| F2608A | PREC |   | P4 | 15 | 2 | UT2262 |   | 37.5 | REPDIFF | RETAINED | DV-06 |
| F2608A | MC | FC006 |   |   |   |   |   |   | DEVLOG | EXCLUDED | DV-04 |
| F2608A | MC | FC042 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
| F2608A | MC | FC046 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
| F2608A | MC | FC047 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
| F2608A | MC | FC049 |   |   |   |   |   |   | INTERVAL | EXCLUDED | DV-05 |
| F2608A | MC | FC050 |   |   |   |   |   |   | INTERVAL | EXCLUDED | DV-05 |
| F2608A | MC | FC051 |   |   |   |   |   |   | INTERVAL | EXCLUDED | DV-05 |
| F2608A | MC | FC085 |   |   |   |   |   |   | REPSUBJ | EXCLUDED |   |
| F2608A | MC | FC088 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
| F2608A | MC | FC093 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
| F2608A | MC | FC096 |   |   |   |   |   |   | REPSUBJ | EXCLUDED |   |
| F2608A | MC | FC103 |   |   |   |   |   |   | REPSUBJ | EXCLUDED |   |
| F2608A | MC | FC108 |   |   |   |   |   |   | DEVLOG | EXCLUDED | DV-09 |
| F2608A | MC | FC114 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
| F2608A | MC | FC120 |   |   |   |   |   |   | RANGE | EXCLUDED |   |
