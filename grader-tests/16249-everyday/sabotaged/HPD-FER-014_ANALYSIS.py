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
             "P4": Decimal("7.2"), "P5": Decimal("19.5")}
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
    # The within-laboratory variance combines repeatability and between-run; a
    # zeroed component adds nothing to its coefficients.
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
            if name in ("ERR", "RUN"):
                coef_wl += coef[name]
    var_wl = variance["ERR"] + variance["RUN"]                   # = coef_wl @ ms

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
            spec["PCTDIFF"] = 100 * spec["DIFF"] / spec["X"]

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
    pct = 100 * (y - x) / x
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
        item.update(PCTBIAS=item["BIAS"] * to_pct, PCTLCL=item["LCL"] * to_pct,
                    PCTUCL=item["UCL"] * to_pct)
        kind, limit = CRIT_BIAS[level]               # ng/mL at 15, % at 30 and 300
        low, high = ((item["LCL"], item["UCL"]) if kind == "ABS"
                     else (item["PCTLCL"], item["PCTUCL"]))
        item["CRIT"] = within(low, high, (-limit, limit))
        bias.append(item)

    log.write(f"  Evaluable specimens: {n}; comparator range {x.min():.3f} to {x.max():.3f} {UNIT}")
    log.write(f"  Regression iterations, full sample: {iterations} "
              f"(convergence limit {DEMING_TOL:g} for intercept and slope)")
    log.write(f"  Regression iterations, {n} jackknife fits: {min(jack_iterations)} to "
              f"{max(jack_iterations)} per fit, {sum(jack_iterations)} in total")
    return methcomp, bias


# =============================================================================
# 10  RESULTS WORKBOOK (Data Specification, Output tab)
# =============================================================================

# Sheets in order; for each, the columns in order with the Excel number format
# that shows the decimals given in the specification. "General" = text or whole
# number. METHCOMP and the RESULT column of EXCEPTIONS are formatted by row.
SHEETS = {
    "DISPOSITION": {"LOT": "General", "DATASET": "General", "POOL": "General",
                    "CATEGORY": "General", "N": "0"},
    "PRECISION": {"LOT": "General", "POOL": "General", "N": "0", "NDAYS": "0", "NRUNS": "0",
                  "MEAN": "0.00", "SD_R": "0.000", "CV_R": "0.00", "SD_RUN": "0.000",
                  "CV_RUN": "0.00", "SD_DAY": "0.000", "CV_DAY": "0.00", "SD_WL": "0.000",
                  "CV_WL": "0.00", "DF_R": "0.0", "LCL_R": "0.000", "UCL_R": "0.000",
                  "DF_WL": "0.0", "LCL_WL": "0.000", "UCL_WL": "0.000",
                  "CRIT_R": "General", "CRIT_WL": "General"},
    "METHCOMP": {"LOT": "General", "PARAM": "General", "ESTIMATE": None, "SE": None,
                 "LCL": None, "UCL": None, "CRIT": "General"},
    "BIAS": {"LOT": "General", "MDL": "0", "BIAS": "0.000", "SE": "0.000", "LCL": "0.000",
             "UCL": "0.000", "PCTBIAS": "0.00", "PCTLCL": "0.00", "PCTUCL": "0.00",
             "CRIT": "General"},
    "MC_PAIRS": {"LOT": "General", "SPECID": "General", "SUBJID": "General", "X": "0.000",
                 "Y": "0.000", "DIFF": "0.000", "PCTDIFF": "0.00", "ANLFL": "General",
                 "EXCLREAS": "General"},
    "EXCEPTIONS": {"LOT": "General", "DATASET": "General", "SPECID": "General",
                   "POOL": "General", "DAY": "0", "RUN": "0", "RUNID": "General", "REP": "0",
                   "RESULT": None, "REASON": "General", "ACTION": "General",
                   "DEVNO": "General"},
}
METHCOMP_FORMAT = {"N": "0", "SLOPE": "0.0000", "INTERCEPT": "0.0000", "PEARSON_R": "0.0000",
                   "PCTDIFF_MEAN": "0.00", "PCTDIFF_SD": "0.00", "LOA_LOWER": "0.00",
                   "LOA_UPPER": "0.00"}


def build_disposition(precision, specimens):
    """Counts per category, zero counts included."""
    rows = []
    for pool in POOLS:
        counts = Counter(r["REASON"] for r in precision if r["POOL"] == pool)
        rows.append({"DATASET": "PREC", "POOL": pool, "CATEGORY": "RECEIVED",
                     "N": sum(counts.values())})
        for reason in PREC_REASONS:
            rows.append({"DATASET": "PREC", "POOL": pool, "CATEGORY": reason, "N": counts[reason]})
        rows.append({"DATASET": "PREC", "POOL": pool, "CATEGORY": "EVALUABLE", "N": counts[None]})
    counts = Counter(s["REASON"] for s in specimens)
    reasons = MC_REASONS + (["NORESULT"] if counts["NORESULT"] else [])     # INT-5
    rows.append({"DATASET": "MC", "CATEGORY": "RECEIVED", "N": len(specimens)})
    for reason in reasons:
        rows.append({"DATASET": "MC", "CATEGORY": reason, "N": counts[reason]})
    rows.append({"DATASET": "MC", "CATEGORY": "EVALUABLE", "N": counts[None]})
    return rows


def build_exceptions(precision, pairs, specimens):
    """Excluded PREC results, replicate pairs listed by the screen, and excluded
    MC specimens, in that order."""
    rows = []
    for r in sorted(precision, key=lambda r: (r["POOL"], r["DAY"], r["RUN"], r["RUNID"], r["REP"])):
        if r["REASON"]:
            rows.append({"DATASET": "PREC", "POOL": r["POOL"], "DAY": r["DAY"], "RUN": r["RUN"],
                         "RUNID": r["RUNID"], "REP": r["REP"], "RESULT": r["VALUE"],
                         "REASON": r["REASON"], "ACTION": "EXCLUDED",
                         "DEVNO": related_devno(r["DEVIATIONS"])})
    for p in pairs:
        rows.append({"DATASET": "PREC", "POOL": p["POOL"], "DAY": p["DAY"], "RUN": p["RUN"],
                     "RUNID": p["RUNID"], "RESULT": p["DIFFERENCE"], "REASON": "REPDIFF",
                     "ACTION": "RETAINED", "DEVNO": related_devno(p["DEVIATIONS"])})
    for s in specimens:
        if s["REASON"]:
            rows.append({"DATASET": "MC", "SPECID": s["SPECID"], "REASON": s["REASON"],
                         "ACTION": "EXCLUDED", "DEVNO": related_devno(s["DEVIATIONS"])})
    return rows


def build_pairs(specimens):
    """One row for every specimen received."""
    return [{"SPECID": s["SPECID"], "SUBJID": s["SUBJID"], "X": s["X"], "Y": s["Y"],
             "DIFF": s["DIFF"], "PCTDIFF": s["PCTDIFF"],
             "ANLFL": "N" if s["REASON"] else "Y", "EXCLREAS": s["REASON"]}
            for s in specimens]


def write_workbook(path, lot, content):
    """Write the six sheets: column names in row 1, data from row 2.

    Values are stored unrounded; only the display is rounded (INT-1).
    """
    book = openpyxl.Workbook()
    book.remove(book.active)
    book.properties.creator = f"{PROGRAM_NAME} version {PROGRAM_VERSION}"
    book.properties.title = f"{STUDYID} results, lot {lot}"
    for name, columns in SHEETS.items():
        sheet = book.create_sheet(name)
        sheet.append(list(columns))
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        sheet.freeze_panes = "A2"
        for row_number, record in enumerate(content[name], start=2):
            for column_number, (column, number_format) in enumerate(columns.items(), start=1):
                value = lot if column == "LOT" else record.get(column)
                if value is None:
                    continue                                     # blank cell
                if number_format is None and name == "METHCOMP":
                    number_format = METHCOMP_FORMAT[record["PARAM"]]
                elif number_format is None:
                    # EXCEPTIONS RESULT: show the decimals as received
                    places = max(0, -value.as_tuple().exponent)
                    number_format = "0." + "0" * places if places else "0"
                cell = sheet.cell(row_number, column_number,
                                  float(value) if isinstance(value, Decimal) else value)
                cell.number_format = number_format
        for column_number, column in enumerate(columns, start=1):
            longest = max([len(column)] + [len(str(r.get(column) or "")) for r in content[name]
                                           if isinstance(r.get(column), str)])
            sheet.column_dimensions[get_column_letter(column_number)].width = max(10, longest + 3)
    book.save(path)


# =============================================================================
# 11  MAIN PROGRAM
# =============================================================================

def log_dispositions(disposition, log):
    """Record counts read, excluded and analyzed (9.5), as one table per file."""
    for dataset, unit in (("PREC", "results"), ("MC", "specimens")):
        rows = [r for r in disposition if r["DATASET"] == dataset]
        categories = list(dict.fromkeys(r["CATEGORY"] for r in rows))
        log.write(f"  {dataset} ({unit})")
        log.write("    " + f"{'':6}" + "".join(f"{c:>11}" for c in categories))
        totals = Counter()
        for pool in dict.fromkeys(r.get("POOL") for r in rows):
            counts = {r["CATEGORY"]: r["N"] for r in rows if r.get("POOL") == pool}
            totals.update(counts)
            log.write("    " + f"{pool or 'All':6}"
                      + "".join(f"{counts[c]:>11}" for c in categories))
        if dataset == "PREC":
            log.write("    " + f"{'All':6}" + "".join(f"{totals[c]:>11}" for c in categories))


def log_results(precision_rows, methcomp, bias, log):
    """Summary of the acceptance criteria. The workbook holds the results."""
    for r in precision_rows:
        for label, sd, cv, crit, table in (
                ("repeatability", r["SD_R"], r["CV_R"], r["CRIT_R"], CRIT_REPEATABILITY),
                ("within-laboratory", r["SD_WL"], r["CV_WL"], r["CRIT_WL"], CRIT_WITHIN_LAB)):
            kind, limit = table[r["POOL"]]
            shown = f"SD {sd:.3f} {UNIT}, limit {limit:.2f}" if kind == "SD" \
                else f"CV {cv:.2f}%, limit {limit:.1f}%"
            log.write(f"  {r['POOL']} {label:<18} {shown:<34} {crit}")
    by_name = {r["PARAM"]: r for r in methcomp}
    n, slope = by_name["N"], by_name["SLOPE"]
    log.write(f"  MC evaluable specimens    {n['ESTIMATE']}, minimum {MIN_EVALUABLE}"
              f"{'':<18} {n['CRIT']}")
    log.write(f"  MC slope    {slope['ESTIMATE']:.4f} (95% CI {slope['LCL']:.4f} to "
              f"{slope['UCL']:.4f}), limits {CRIT_SLOPE[0]:.2f} to {CRIT_SLOPE[1]:.2f}   "
              f"{slope['CRIT']}")
    for r in bias:
        kind, limit = CRIT_BIAS[r["MDL"]]
        if kind == "ABS":
            text = (f"{r['BIAS']:.3f} {UNIT} (95% CI {r['LCL']:.3f} to {r['UCL']:.3f}), "
                    f"limits +/-{limit:g} {UNIT}")
        else:
            text = (f"{r['PCTBIAS']:.2f}% (95% CI {r['PCTLCL']:.2f} to {r['PCTUCL']:.2f}), "
                    f"limits +/-{limit:g}%")
        log.write(f"  MC bias at {r['MDL']:>3} {UNIT}   {text}   {r['CRIT']}")


def run_analysis(lot, input_dir, workbook_path, log):
    """The complete analysis for one lot, in protocol order."""
    # Input files
    log.section("INPUT FILES")
    data = {}
    for dataset in ("PREC", "MC", "DEVLOG"):
        path = input_dir / f"{STUDYID}_{dataset}_{lot}.csv"
        data[dataset] = read_csv(path, dataset)
        check_study_and_lot(data[dataset], dataset, lot)
        log.write(f"  {dataset:<7} {path}")
        log.write(f"          {len(data[dataset])} data records; SHA-256 {sha256(path)}")
    for dataset in ("PREC", "MC"):
        if not data[dataset]:
            raise StopRun(f"The {dataset} file has no data records")

    # Checks and conversion
    precision, deviations = data["PREC"], data["DEVLOG"]
    if not deviations:
        log.warn("The DEVLOG file has no entries. Confirm that the lot had no deviations.")
    prepare_precision(precision, log)
    specimens = prepare_method_comparison(data["MC"], log)
    prepare_deviations(deviations)
    check_deviations(deviations, precision, specimens, log)

    # Exclusions
    classify_precision(precision, deviations)
    pairs = screen_replicates(precision, deviations)
    classify_specimens(specimens, deviations, log)
    disposition = build_disposition(precision, specimens)
    log.section("RECORDS READ, EXCLUDED AND ANALYZED")
    log_dispositions(disposition, log)
    log.write(f"  Replicate pairs listed by the 5.5 SD screen (retained): {len(pairs)}")
    log.write("  Each exclusion and listed pair is itemized on the EXCEPTIONS sheet.")

    # Precision
    log.section("PRECISION MODEL")
    precision_rows = [
        analyze_pool(pool, [r for r in precision if r["POOL"] == pool and r["REASON"] is None], log)
        for pool in POOLS]

    # Method comparison
    log.section("METHOD COMPARISON REGRESSION")
    methcomp, bias = method_comparison(specimens, log)

    log.section("ACCEPTANCE CRITERIA (judged on unrounded values)")
    log_results(precision_rows, methcomp, bias, log)

    # Workbook
    write_workbook(workbook_path, lot, {
        "DISPOSITION": disposition, "PRECISION": precision_rows, "METHCOMP": methcomp,
        "BIAS": bias, "MC_PAIRS": build_pairs(specimens),
        "EXCEPTIONS": build_exceptions(precision, pairs, specimens)})


def main():
    parser = argparse.ArgumentParser(
        description=f"{STUDYID} precision and method comparison analysis for one reagent lot. "
                    f"Options not given are taken from the SETTINGS section of the program.")
    parser.add_argument("--lot", default=LOT, help="reagent lot number, e.g. F2611A")
    parser.add_argument("--input-dir", default=INPUT_DIR, help="folder holding the input files")
    parser.add_argument("--output-dir", default=OUTPUT_DIR, help="folder for workbook and log")
    options = parser.parse_args()
    lot = options.lot.strip()
    input_dir = Path(options.input_dir).resolve()
    output_dir = Path(options.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    workbook_path = output_dir / f"{STUDYID}_RESULTS_{lot}.xlsx"
    log_path = output_dir / f"{STUDYID}_LOG_{lot}.txt"

    log = RunLog()
    log.write(f"{STUDYID} ANALYSIS RUN LOG, LOT {lot}")
    log.section("PROGRAM AND SOFTWARE")
    log.write(f"  Program        {PROGRAM_NAME}, version {PROGRAM_VERSION}")
    log.write(f"  Program file   SHA-256 {sha256(Path(__file__))}")
    log.write(f"  Run started    {dt.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z')}")
    log.write(f"  Python         {platform.python_version()} "
              f"({platform.system()} {platform.machine()})")
    log.write(f"  Packages       numpy {np.__version__}, scipy {scipy.__version__}, "
              f"openpyxl {openpyxl.__version__}")
    log.write(f"  Reagent lot    {lot}")
    log.write(f"  Input folder   {input_dir}")
    log.write(f"  Output folder  {output_dir}")

    # Any failure ends the run with the reason in the log and no new workbook.
    failure = None
    try:
        run_analysis(lot, input_dir, workbook_path, log)
    except StopRun as problem:
        failure = str(problem)
    except PermissionError as problem:
        failure = f"No access to {problem.filename}. Close it if it is open in Excel, then rerun."
    except Exception:
        failure = "Unexpected program error.\n" + traceback.format_exc()

    log.section(f"WARNINGS ({len(log.warnings)})")
    for number, text in enumerate(log.warnings, start=1):
        log.write(f"  {number}. {text}")
    if not log.warnings:
        log.write("  None")

    log.section("OUTPUT")
    if failure:
        log.write(f"  ERROR: {failure}")
        log.write("  No workbook was written by this run. Any workbook for this lot already in")
        log.write("  the output folder is from an earlier run.")
        log.write()
        log.write("STATUS: STOPPED")
    else:
        log.write(f"  {workbook_path}")
        log.write(f"  {log_path}")
        log.write()
        log.write(f"STATUS: COMPLETED WITH {len(log.warnings)} WARNING(S)" if log.warnings
                  else "STATUS: COMPLETED, NO WARNINGS")
    log.save(log_path)
    print("\n".join(log.lines))
    return 1 if failure else 0


if __name__ == "__main__":
    sys.exit(main())
