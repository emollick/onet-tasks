# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README.txt

[Open the file](output/README.txt) · text, 2 KB

```
WYN-204-201 LAB TOXICITY GRADING: HOW TO RUN IT

Grades one laboratory transfer to CTCAE v5.0 under the Laboratory Toxicity
Grading Rules v1.1 and writes WYN204201_LABTOX_YYYYMMDD.xlsx (section 7).
Needs Python 3.9 or later with pandas and openpyxl.

RUN
  python wyn204201_labtox.py LAB_FILE EXPOSURE_FILE --outdir FOLDER

  Example, all on one line:
  python wyn204201_labtox.py JCL_WYN204201_LAB_20260306.csv
         WYN204201_EXPOSURE_20260306.csv --outdir results

  Laboratory file first. Put quotes around a path that contains spaces.
  Keep the original file names: the dates in them must match, and the
  laboratory date names the workbook. FOLDER must already exist; leave out
  --outdir to write to the current folder. An earlier workbook for the same
  transfer is replaced.

WHEN IT FINISHES
  It prints row counts. For the March 6 pair expect 5,429 laboratory rows,
  38 dosed subjects, and 216 SUBJECT, 6,353 RESULTS and 8 LIVER rows.
  Read any line that starts with CHECK. The workbook was written, but
  something needs a look, such as a subject missing from the exposure file.

IF IT STOPS
  The message says what is wrong and on which line. No workbook is written.

  Unknown test code or unit    Do not edit the file. Ask
                               trialsdata@jordancreeklabs.com whether the
                               transfer is right. If so, update the program.
  Dates do not match           Use the exposure export made for this transfer.
  File name, missing column    Check the order of the files and their names.
  Not a date, time or number   Usually the CSV was saved in Excel. Go back to
                               the original.
  Duplicates, or last dose     Query the laboratory, or whoever made the
  before first dose            exposure export.
  Cannot write the workbook    Close it in Excel and run again.
  No module named ...          python -m pip install pandas openpyxl

WHERE THE RULES LEAVE A CHOICE
  - Cancelled and other ungraded results stay on RESULTS, with the reason.
  - "Latest on-treatment result" is the latest one that could be graded.
  - Baseline grade is blank when there is no baseline; it counts as 0.
  - Converted calcium is rounded before and after the albumin correction.
  - If a first dose time is missing, draws that day count as pre-dose.

  Limits and conversion factors are in tables at the top of the program. If
  the rules change, change them there.
```

## wyn204201\_labtox.py

[Open the file](output/wyn204201_labtox.py) · Python code, 32 KB

```
#!/usr/bin/env python3
"""
WYN-204-201 laboratory toxicity grading

Reads one central laboratory transfer and the exposure export of the same date,
grades the results to CTCAE v5.0 under "Laboratory Toxicity Grading Rules"
version 1.1 (2 March 2026), and writes WYN204201_LABTOX_YYYYMMDD.xlsx.

    python wyn204201_labtox.py LAB_FILE EXPOSURE_FILE [--outdir FOLDER]

Needs Python 3.9 or later, pandas and openpyxl. Section numbers in the comments
refer to the grading rules. All limits are in the tables directly below.
"""

import argparse
import re
import sys
from collections import defaultdict
from datetime import datetime, time, timedelta
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

D = Decimal
STUDY = "WYN-204-201"
LAB_NAME = re.compile(r"JCL_WYN204201_LAB_(\d{8})\.csv", re.I)
EXP_NAME = re.compile(r"WYN204201_EXPOSURE_(\d{8})\.csv", re.I)

# ----------------------------------------------------------------------------
# Section 4: tests, accepted units, and the factor to the unit of the limits.
# None = no conversion needed. Bilirubin, creatinine and the enzymes are graded
# as multiples of ULN or baseline, so they stay in the reported unit.
# ----------------------------------------------------------------------------
UNITS = {
    "HGB":    {"g/dL": None, "g/L": D("0.1")},
    "WBC":    {"10E3/uL": None, "10E9/L": None},
    "NEUT":   {"10E3/uL": None, "10E9/L": None},
    "LYM":    {"10E3/uL": None, "10E9/L": None},
    "PLAT":   {"10E3/uL": None, "10E9/L": None},
    "ALT":    {"U/L": None},
    "AST":    {"U/L": None},
    "ALP":    {"U/L": None},
    "BILI":   {"mg/dL": None, "umol/L": None},
    "CREAT":  {"mg/dL": None, "umol/L": None},
    "K":      {"mmol/L": None},
    "SODIUM": {"mmol/L": None},
    "ALB":    {"g/dL": None, "g/L": D("0.1")},
    "CA":     {"mg/dL": None, "mmol/L": D("4.008")},
    "MG":     {"mg/dL": None, "mmol/L": D("2.431")},
}

# Section 4 grading table, in its order. Four entries = grades 1 to 4.
#   low : grade applies when value <  limit ("LLN" = the result's own limit)
#   high: grade applies when value >  limit ("ULN" = the result's own limit)
#   rel : multiples of ULN, or of baseline when baseline was abnormal
#   creat: both readings, higher grade wins
# None = grade not used, or not graded from the laboratory value.
TERMS = [
    ("Anemia",                     "HGB",    "low",  ["LLN", D("10.0"), D("8.0"), None]),
    ("White blood cell decreased", "WBC",    "low",  ["LLN", D("3.0"), D("2.0"), D("1.0")]),
    ("Neutrophil count decreased", "NEUT",   "low",  ["LLN", D("1.5"), D("1.0"), D("0.5")]),
    ("Lymphocyte count decreased", "LYM",    "low",  ["LLN", D("0.8"), D("0.5"), D("0.2")]),
    ("Platelet count decreased",   "PLAT",   "low",  ["LLN", D("75"), D("50"), D("25")]),
    ("Hypokalemia",                "K",      "low",  ["LLN", None, D("3.0"), D("2.5")]),
    ("Hyperkalemia",               "K",      "high", ["ULN", D("5.5"), D("6.0"), D("7.0")]),
    ("Hyponatremia",               "SODIUM", "low",  ["LLN", D("130"), D("125"), D("120")]),
    ("Hypernatremia",              "SODIUM", "high", ["ULN", D("150"), D("155"), D("160")]),
    ("Hypoalbuminemia",            "ALB",    "low",  ["LLN", D("3.0"), D("2.0"), None]),
    ("Hypocalcemia",               "CA",     "low",  ["LLN", D("8.0"), D("7.0"), D("6.0")]),
    ("Hypercalcemia",              "CA",     "high", ["ULN", D("11.5"), D("12.5"), D("13.5")]),
    ("Hypomagnesemia",             "MG",     "low",  ["LLN", D("1.2"), D("0.9"), D("0.7")]),
    ("ALT increased",              "ALT",    "rel",  None),
    ("AST increased",              "AST",    "rel",  None),
    ("ALP increased",              "ALP",    "rel",  None),
    ("Blood bilirubin increased",  "BILI",   "rel",  None),
    ("Creatinine increased",       "CREAT",  "creat", None),
]

# Upper part of the multiples table: grade 2, 3, 4 when multiple > limit.
MULTIPLES = {
    "ALT":  [D("3.0"), D("5.0"), D("20.0")],
    "AST":  [D("3.0"), D("5.0"), D("20.0")],
    "ALP":  [D("2.5"), D("5.0"), D("20.0")],
    "BILI": [D("1.5"), D("3.0"), D("10.0")],
}
# Grade 1 with an abnormal baseline (note c): (multiple of baseline, limit included?)
GRADE1_ABNORMAL = {
    "ALT": (D("1.5"), True), "AST": (D("1.5"), True),
    "ALP": (D("2.0"), True), "BILI": (D("1.0"), False),
}
CREAT_ULN = [D("1.5"), D("3.0"), D("6.0")]      # grade 2, 3, 4
CREAT_BASELINE = [D("1.5"), D("3.0")]           # grade 2, 3

FOLLOW_UP_AFTER_DAYS = 30                       # section 3
LIVER_ENZYME_X, LIVER_BILI_X, LIVER_DAYS = D("3"), D("2"), 14   # section 6

COMMENTS = {
    "CL": "specimen clotted", "HG": "gross hemolysis", "QN": "quantity not sufficient",
    "HM": "moderate hemolysis", "PC": "platelet clumps",
    "SI": "sample identification discrepancy",
}

LAB_COLS = ["STUDYID", "SUBJID", "SEX", "BRTHYR", "VISIT", "VISITNUM", "ACCSNUM", "COLLDT",
            "COLLTM", "TESTCD", "RESULT", "UNIT", "LLN", "ULN", "RSTAT", "REVNO", "COMCD", "RPTDT"]
EXP_COLS = ["STUDYID", "SUBJID", "SEX", "BRTHYR", "SUBJSTAT", "FDOSEDT", "FDOSETM", "LDOSEDT"]

PRE, ON, FU = "Pre-dose", "On treatment", "Follow-up"
TEST_ORDER = {t: i for i, t in enumerate(UNITS)}


class Stop(Exception):
    """A problem the user has to resolve before grading can go ahead."""


def stop_listing(message, items, advice=""):
    items = list(items)
    lines = [message] + [f"    {i}" for i in items[:10]]
    if len(items) > 10:
        lines.append(f"    ... and {len(items) - 10} more")
    raise Stop("\n".join(lines + ([advice] if advice else [])))


def round2(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


# ----------------------------------------------------------------------------
# Reading and checking the two files
# ----------------------------------------------------------------------------
def read_csv(path, columns, label):
    try:
        df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    except FileNotFoundError:
        raise Stop(f"{label} file not found: {path}")
    except (UnicodeDecodeError, pd.errors.ParserError, pd.errors.EmptyDataError, OSError) as e:
        raise Stop(f"{label} file could not be read as comma-separated text: {path}\n    {e}")
    df.columns = [c.strip() for c in df.columns]
    missing = [c for c in columns if c not in df.columns]
    if missing:
        raise Stop(f"{label} file {path.name} has no column {', '.join(missing)}.\n"
                   "Check that the laboratory file was given first and the exposure file second.")
    if df.empty:
        raise Stop(f"{label} file {path.name} has no data rows.")
    df = df.apply(lambda s: s.str.strip())
    df["LINE"] = range(2, len(df) + 2)
    other = df[df.STUDYID != STUDY]
    if len(other):
        stop_listing(f"{label} file {path.name} has rows that are not for {STUDY}:",
                     (f"line {r.LINE}: STUDYID '{r.STUDYID}'" for r in other.itertuples()))
    return df


def parse_column(df, column, parser, label, what, rows=None):
    """Parse a text column, or stop and list the lines that cannot be read."""
    out, bad = [], []
    for line, text, wanted in zip(df.LINE, df[column], rows if rows is not None else [True] * len(df)):
        value = None
        if wanted:
            try:
                value = parser(text)
            except (ValueError, InvalidOperation):
                bad.append(f"line {line}: {column} '{text}'")
        out.append(value)
    if bad:
        stop_listing(f"{label} file: {column} is not {what}:", bad,
                     "If the file was opened and saved in Excel, go back to the original.")
    return pd.Series(out, index=df.index, dtype=object)


def to_date(text):
    return datetime.strptime(text, "%Y-%m-%d").date()


def to_date_or_blank(text):
    return to_date(text) if text else None


def to_time_or_blank(text):
    return datetime.strptime(text, "%H:%M").time() if text else None


def to_number(text):
    if not re.fullmatch(r"\d+(\.\d+)?|\.\d+", text):
        raise ValueError(text)
    return D(text)


def to_result(text):                            # section 2: "<x" is treated as x
    return to_number(text[1:].strip() if text.startswith("<") else text)


def to_limit(text):
    value = to_number(text)
    if value <= 0:
        raise ValueError(text)
    return value


def load_lab(path, notes):
    lab = read_csv(path, LAB_COLS, "Laboratory")
    known = "Nothing was graded. The program needs updating before this transfer can be used."

    bad = lab[~lab.TESTCD.isin(UNITS)]
    if len(bad):
        stop_listing("Laboratory file has a test code this program does not know:",
                     (f"'{t}': {len(g)} row(s), first on line {g.LINE.min()}"
                      for t, g in bad.groupby("TESTCD")), known)
    bad = lab[[u not in UNITS[t] for t, u in zip(lab.TESTCD, lab.UNIT)]]
    if len(bad):
        stop_listing("Laboratory file has a unit this program does not know for the test:",
                     (f"{t} in '{u}': {len(g)} row(s), first on line {g.LINE.min()}"
                      for (t, u), g in bad.groupby(["TESTCD", "UNIT"])), known)
    bad = lab[~lab.RSTAT.isin(["F", "C", "X"])]
    if len(bad):
        stop_listing("Laboratory file has a result status other than F, C or X:",
                     (f"line {r.LINE}: RSTAT '{r.RSTAT}'" for r in bad.itertuples()))

    reported = (lab.RSTAT != "X").tolist()
    lab["DATE"] = parse_column(lab, "COLLDT", to_date, "Laboratory", "a YYYY-MM-DD date")
    lab["TIME"] = parse_column(lab, "COLLTM", to_time_or_blank, "Laboratory", "an HH:MM time or blank")
    lab["RPT"] = parse_column(lab, "RPTDT", to_date, "Laboratory", "a YYYY-MM-DD date")
    lab["REV"] = parse_column(lab, "REVNO", int, "Laboratory", "a whole number").astype(int)
    lab["VNUM"] = parse_column(lab, "VISITNUM", to_number, "Laboratory", "a number")
    lab["NUM"] = parse_column(lab, "RESULT", to_result, "Laboratory", "a number or '<' and a number", reported)
    lab["LLN_N"] = parse_column(lab, "LLN", to_number, "Laboratory", "a number", reported)
    lab["ULN_N"] = parse_column(lab, "ULN", to_limit, "Laboratory", "a number above 0", reported)

    dup = lab[lab.duplicated(["ACCSNUM", "TESTCD", "REV"], keep=False)]
    if len(dup):
        stop_listing("Laboratory file has the same accession, test and revision more than once:",
                     (f"line {r.LINE}: {r.ACCSNUM} {r.TESTCD} revision {r.REVNO}" for r in dup.itertuples()))

    # Section 2: the highest revision number is the only one that counts.
    current = lab.loc[lab.groupby(["ACCSNUM", "TESTCD"]).REV.idxmax()]
    draws = current[["ACCSNUM", "SUBJID", "VISIT", "COLLDT", "COLLTM"]].drop_duplicates()
    dup = draws[draws.duplicated("ACCSNUM", keep=False)]
    if len(dup):
        stop_listing("Laboratory file has an accession with more than one subject, visit or collection time:",
                     (" ".join(r[1:]) for r in dup.itertuples()))

    codes = sorted(set(current.COMCD) - set(COMMENTS) - {""})
    if codes:
        notes.append(f"Comment code not in the transfer specification v2.0: {', '.join(codes)}. "
                     "Results that carry it were graded as reported.")
    return lab, current


def load_exposure(path, notes):
    exp = read_csv(path, EXP_COLS, "Exposure")
    dup = exp[exp.duplicated("SUBJID", keep=False)]
    if len(dup):
        stop_listing("Exposure file has a subject more than once:",
                     (f"line {r.LINE}: {r.SUBJID}" for r in dup.itertuples()))
    exp["FIRST"] = parse_column(exp, "FDOSEDT", to_date_or_blank, "Exposure", "a YYYY-MM-DD date or blank")
    exp["FTIME"] = parse_column(exp, "FDOSETM", to_time_or_blank, "Exposure", "an HH:MM time or blank")
    exp["LAST"] = parse_column(exp, "LDOSEDT", to_date_or_blank, "Exposure", "a YYYY-MM-DD date or blank")
    bad = [f"line {r.LINE}: {r.SUBJID} first dose '{r.FDOSEDT}', last dose '{r.LDOSEDT}'"
           for r in exp.itertuples() if r.LAST and (not r.FIRST or r.LAST < r.FIRST)]
    if bad:
        stop_listing("Exposure file has a last dose without, or before, a first dose:", bad)

    for r in exp.itertuples():
        if not r.FIRST and r.SUBJSTAT.lower() in ("on treatment", "discontinued"):
            notes.append(f"{r.SUBJID} is '{r.SUBJSTAT}' but has no first dose date, so is left out.")
        if r.FIRST and not r.FTIME:
            notes.append(f"{r.SUBJID} has no first dose time. Draws on the day of first dose were taken as pre-dose.")
        if r.FIRST and not r.LAST and r.SUBJSTAT.lower() == "discontinued":
            notes.append(f"{r.SUBJID} is discontinued with no last dose date. "
                         "Everything after first dose was taken as on treatment.")
    return exp


# ----------------------------------------------------------------------------
# Grading
# ----------------------------------------------------------------------------
def grade_limits(value, kind, limits, lln, uln):
    grade = 0
    for g, limit in enumerate(limits, start=1):
        if limit is None:
            continue
        limit = {"LLN": lln, "ULN": uln}.get(limit, limit)
        if (value < limit) if kind == "low" else (value > limit):
            grade = g
    return grade


def count_above(multiple, limits):
    """Grade 2 upward: 0 if the multiple is not above the first limit."""
    above = sum(multiple > x for x in limits)
    return above + 1 if above else 0


def grade_result(r, kind, limits, baseline):
    """Grade one gradable result. baseline is None for results up to first dose."""
    if kind in ("low", "high"):
        return grade_limits(r.value, kind, limits, r.lln, r.uln)

    above_uln = 1 if r.num > r.uln_rep else 0
    if kind == "creat":                         # note d
        grade = max(above_uln, count_above(r.x_uln, CREAT_ULN))
        if baseline is not None and baseline.num > 0:
            grade = max(grade, count_above(round2(r.num / baseline.num), CREAT_BASELINE))
        return grade

    if baseline is not None and baseline.abnormal:          # note c
        multiple = round2(r.num / baseline.num)
        limit, included = GRADE1_ABNORMAL[r.test]
        first = 1 if multiple > limit or (included and multiple == limit) else 0
    else:
        multiple, first = r.x_uln, above_uln
    return max(first, count_above(multiple, MULTIPLES[r.test]))


class Result:
    """One current result, with everything derived from it."""

    def __init__(self, row, dose):
        self.subject, self.visit, self.accession = row.SUBJID, row.VISIT, row.ACCSNUM
        self.date, self.time, self.test = row.DATE, row.TIME, row.TESTCD
        self.text, self.unit, self.lln_text, self.uln_text = row.RESULT, row.UNIT, row.LLN, row.ULN
        self.code = row.COMCD
        self.order = (row.DATE, row.TIME or time.min, row.VNUM, row.ACCSNUM)
        self.value = self.lln = self.uln = self.num = self.uln_rep = self.x_uln = None
        self.reason, self.is_baseline = "", False

        # Section 3: study day and period
        days = (row.DATE - dose.FIRST).days
        self.day = days + 1 if days >= 0 else days
        no_time = row.TIME is None or dose.FTIME is None
        if days < 0 or (days == 0 and (no_time or row.TIME <= dose.FTIME)):
            self.period = PRE
        elif dose.LAST and row.DATE > dose.LAST + timedelta(days=FOLLOW_UP_AFTER_DAYS):
            self.period = FU
        else:
            self.period = ON

        if row.RSTAT == "X":
            why = COMMENTS.get(row.COMCD, row.COMCD)
            self.reason = "Cancelled" + (f": {why} ({row.COMCD})" if why else "")
            self.text = ""
            return
        self.num, self.uln_rep = row.NUM, row.ULN_N
        self.x_uln = round2(row.NUM / row.ULN_N)
        factor = UNITS[self.test][self.unit]
        self.value, self.lln, self.uln = (
            (row.NUM, row.LLN_N, row.ULN_N) if factor is None
            else (round2(v * factor) for v in (row.NUM, row.LLN_N, row.ULN_N)))
        if self.test == "K" and row.COMCD == "HM":
            self.value, self.reason = None, "Potassium with moderate hemolysis (HM)"

    @property
    def gradable(self):
        return self.value is not None

    @property
    def abnormal(self):                         # note c: as baseline, above its own ULN
        return self.num > self.uln_rep


def grade_all(current, exp, notes):
    dosed = {r.SUBJID: r for r in exp.itertuples() if r.FIRST}
    results = [Result(r, dosed[r.SUBJID]) for r in current.itertuples() if r.SUBJID in dosed]

    # Note b: corrected calcium, albumin from the same accession
    albumin = {r.accession: r.value for r in results if r.test == "ALB" and r.gradable}
    for r in results:
        if r.test == "CA" and r.gradable:
            alb = albumin.get(r.accession)
            if alb is None:
                r.value, r.reason = None, "No albumin result on the accession"
            elif alb < 4:
                r.value = round2(r.value + D("0.8") * (4 - alb))

    results.sort(key=lambda r: (r.subject, r.order, TEST_ORDER[r.test]))

    # Section 3: baseline is the last gradable pre-dose result for the test
    baseline = {}
    for r in results:
        if r.period == PRE and r.gradable:
            baseline[r.subject, r.test] = r
    for r in baseline.values():
        r.is_baseline = True
    for r in results:
        b = baseline.get((r.subject, r.test))
        if r.test in ("BILI", "CREAT") and b and r.gradable and r.unit != b.unit:
            raise Stop(f"{r.subject} {r.test} changes unit from {b.unit} at baseline to {r.unit} "
                       f"on {r.accession}, so a multiple of baseline cannot be formed.")

    # One record per result and term
    records = []
    base_grade = {}
    for key, b in baseline.items():
        for term, test, kind, limits in TERMS:
            if test == b.test:
                base_grade[b.subject, term] = grade_result(b, kind, limits, None)
    for r in results:
        b = baseline.get((r.subject, r.test))
        for term, test, kind, limits in TERMS:
            if test != r.test:
                continue
            grade = emergent = None
            if r.gradable:
                grade = grade_result(r, kind, limits, None if r.period == PRE else b)
                if r.period == ON:              # section 5
                    relative = kind == "rel" and b is not None and b.abnormal
                    emergent = grade > (0 if relative else base_grade.get((r.subject, term), 0))
            records.append((r, term, grade, emergent))

    in_lab = {r.subject for r in results}
    for s in sorted(set(dosed) - in_lab):
        notes.append(f"{s} is dosed but has no laboratory results in the transfer.")
    return dosed, results, records, baseline, base_grade


def worst_grades(records, baseline, base_grade):
    """Sections 5 and 7: SUBJECT rows, and the counts behind SUMMARY."""
    evaluated, history = defaultdict(set), defaultdict(list)
    for r, term, grade, emergent in records:
        if r.period == ON and grade is not None:
            evaluated[term].add(r.subject)
            history[r.subject, term].append((r, grade, emergent))
    rank = {t[0]: i for i, t in enumerate(TERMS)}
    subject_rows, worst = [], {}
    for (subject, term), rows in sorted(history.items(), key=lambda x: (x[0][0], rank[x[0][1]])):
        hits = [(r, g) for r, g, te in rows if te]
        if not hits:
            continue
        top = max(g for _, g in hits)
        first = next(r for r, g in hits if g == top)        # rows are in date order
        last, last_grade, _ = rows[-1]
        worst[subject, term] = top
        b = baseline.get((subject, first.test))
        subject_rows.append([
            subject, term, shown(b.text) if b else None, first.unit, b.date if b else None,
            base_grade.get((subject, term)), top, first.date, first.day, first.visit,
            shown(first.text), last.date, last_grade])
    return evaluated, worst, subject_rows


def summary_rows(evaluated, worst):
    rows = []
    for term, *_ in TERMS:
        n = len(evaluated[term])
        grades = [g for (_, t), g in worst.items() if t == term]
        counts = [grades.count(g) for g in (1, 2, 3, 4)] + [len(grades), sum(g >= 3 for g in grades)]
        row = [term, n]
        for c in counts:
            pct = (D(100) * c / n).quantize(D("0.1"), rounding=ROUND_HALF_UP) if n else None
            row += [c, (pct, "0.0")]
        rows.append(row)
    return rows


def liver_rows(results, baseline):
    """Section 6: multiples of ULN for every subject, on-treatment draws only."""
    draws = defaultdict(dict)
    for r in results:
        if r.period == ON and r.x_uln is not None and r.test in ("ALT", "AST", "ALP", "BILI"):
            draws[r.subject, r.order][r.test] = r
    rows = []
    for (subject, order), tests in sorted(draws.items()):
        if not any(t in tests and tests[t].x_uln >= LIVER_ENZYME_X for t in ("ALT", "AST")):
            continue
        until = order[0] + timedelta(days=LIVER_DAYS)
        bili = next((d["BILI"] for (s, o), d in sorted(draws.items())
                     if s == subject and o >= order and o[0] <= until
                     and "BILI" in d and d["BILI"].x_uln >= LIVER_BILI_X), None)
        if bili is None:
            continue
        draw = next(iter(tests.values()))
        x = lambda r: (r.x_uln, "0.00") if r else None
        rows.append([subject, draw.date, draw.day, *(x(tests.get(t)) for t in ("ALT", "AST", "ALP")),
                     bili.date, x(bili), *(x(baseline.get((subject, t))) for t in ("ALT", "AST", "BILI"))])
    return rows


# ----------------------------------------------------------------------------
# Workbook (section 7)
# ----------------------------------------------------------------------------
HEADER = PatternFill("solid", fgColor="1F3A5F")
NOT_GRADED = PatternFill("solid", fgColor="D9D9D9")
GRADE_FILL = {3: PatternFill("solid", fgColor="FCE4D6"), 4: PatternFill("solid", fgColor="F4B183")}
LINE = Border(bottom=Side(style="thin", color="D9D9D9"))


def shown(text):
    """A reported number as a real number that still displays its reported decimals."""
    if not re.fullmatch(r"\d+(\.\d+)?", text):
        return text or None                     # "<0.10" stays as text
    decimals = len(text.partition(".")[2])
    return D(text), "0." + "0" * decimals if decimals else "0"


def write_sheet(book, name, header, rows, widths, notes=None, grade_cols=(), left=(), footer=""):
    ws = book.create_sheet(name)
    ws.append(header)
    for row in rows:
        ws.append([c[0] if isinstance(c, tuple) else c for c in row])
    for cell in ws[1]:
        cell.font, cell.fill = Font(name="Calibri", size=11, bold=True, color="FFFFFF"), HEADER
        cell.alignment = Alignment(wrap_text=True, vertical="center",
                                   horizontal="left" if cell.value in left else "center")
        if notes and cell.value in notes:
            cell.comment = Comment(notes[cell.value], "Note", width=330, height=110)
    for out, row in zip(ws.iter_rows(min_row=2), rows):
        for cell, value, title in zip(out, row, header):
            cell.border = LINE
            cell.alignment = Alignment(horizontal="left" if title in left else "center")
            if isinstance(value, tuple):
                cell.number_format = value[1]
            elif hasattr(value, "year"):
                cell.number_format = "yyyy-mm-dd"
            elif isinstance(value, time):
                cell.number_format = "hh:mm"
            if title in grade_cols and value in GRADE_FILL:
                cell.fill = GRADE_FILL[value]
    for i, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[1].height = 50
    if name in ("SUBJECT", "RESULTS"):
        ws.auto_filter.ref = f"A1:{get_column_letter(len(header))}{len(rows) + 1}"
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "1:1"
    ws.oddHeader.left.text = f"{STUDY} laboratory toxicity: {name}"
    ws.oddHeader.right.text = footer
    ws.oddFooter.right.text = "Page &P of &N"
    return ws


def write_workbook(path, transfer, summary, subject, records, liver):
    book = Workbook()
    book.remove(book.active)
    book.properties.creator = ""
    book.properties.title = f"{STUDY} laboratory toxicity grades, transfer {transfer}"
    stamp = f"Laboratory transfer {transfer}"
    reported = "As reported, in the reporting unit."
    calcium = (" Calcium is graded on the albumin-corrected value, so the reported value can look normal; "
               "see 'Value used for grading' on RESULTS.")

    header = ["CTCAE term", "N with graded on-treatment result"]
    for g in ("Grade 1", "Grade 2", "Grade 3", "Grade 4", "Any grade", "Grade 3 or higher"):
        header += [f"{g} n", f"{g} %"]
    ws = write_sheet(book, "SUMMARY", header, summary, [30, 17] + [10.5] * 12, left=("CTCAE term",),
                     footer=stamp, notes={
        "CTCAE term": "Subjects by worst treatment-emergent grade. Percentages use the N of the same row. "
                      "Grey cells are grades the rules do not assign from the laboratory value."})
    for i, (_, _, _, limits) in enumerate(TERMS, start=2):
        for g, limit in enumerate(limits or [], start=1):
            if limit is None:
                for c in (2 * g + 1, 2 * g + 2):
                    ws.cell(i, c).fill = NOT_GRADED
    ws.freeze_panes = "B2"

    ws = write_sheet(
        book, "SUBJECT",
        ["Subject", "CTCAE term", "Baseline result", "Unit", "Baseline date", "Baseline grade", "Worst grade",
         "Worst grade date", "Worst grade study day", "Worst grade visit", "Worst grade result",
         "Latest on-treatment date", "Latest on-treatment grade"],
        subject, [11, 29, 12, 11, 12.5, 11, 10, 13, 13, 12, 12, 15, 15],
        grade_cols=("Baseline grade", "Worst grade", "Latest on-treatment grade"),
        left=("Subject", "CTCAE term"), footer=stamp, notes={
            "Baseline result": reported + calcium + " Blank where there is no gradable baseline.",
            "Baseline grade": "Graded against ULN or LLN. Blank means no baseline; it is taken as grade 0.",
            "Worst grade": "Highest treatment-emergent grade. For ALT, AST, ALP and bilirubin with an abnormal "
                           "baseline it is a multiple of baseline, so it can be lower than the baseline grade.",
            "Worst grade result": reported + calcium,
            "Latest on-treatment date": "Latest on-treatment result that could be graded."})
    ws.freeze_panes = "C2"

    rows = []
    for r, term, grade, emergent in records:
        value = None
        if r.gradable:
            converted = UNITS[r.test][r.unit] is not None or r.test == "CA"
            value = (r.value, "0.00") if converted else shown(r.text.lstrip("< "))
        rows.append([
            r.subject, r.visit, r.accession, r.date, r.time, r.day, r.test, shown(r.text), r.unit,
            shown(r.lln_text), shown(r.uln_text), value, r.period, "Y" if r.is_baseline else None,
            term, grade, None if emergent is None else "Y" if emergent else "N", r.reason or None])
    ws = write_sheet(
        book, "RESULTS",
        ["Subject", "Visit", "Accession", "Collection date", "Collection time", "Study day", "Test", "Result",
         "Unit", "LLN", "ULN", "Value used for grading", "Period", "Baseline flag", "CTCAE term", "Grade",
         "Treatment-emergent", "Reason not graded"],
        rows, [11, 8.5, 13, 12.5, 12.5, 9, 10, 10, 10, 8.5, 8.5, 14, 13.5, 11, 28, 9, 13, 48],
        grade_cols=("Grade",), left=("Subject", "CTCAE term", "Reason not graded"), footer=stamp, notes={
            "Value used for grading": "In g/dL for hemoglobin and albumin and mg/dL for calcium and magnesium, "
                                      "after conversion and albumin correction. Other tests: in the reported unit.",
            "Treatment-emergent": "Y or N for graded on-treatment results. Blank for all others."})
    ws.freeze_panes = "B2"

    ws = write_sheet(
        book, "LIVER",
        ["Subject", "Draw date", "Study day", "ALT × ULN", "AST × ULN", "ALP × ULN", "Qualifying bilirubin date",
         "Qualifying bilirubin × ULN", "Baseline ALT × ULN", "Baseline AST × ULN", "Baseline bilirubin × ULN"],
        liver, [11, 12.5, 11, 11, 11, 11, 15, 15, 14, 14, 14], left=("Subject",), footer=stamp, notes={
            "Subject": "Screen for medical review, not a Hy's Law determination. On-treatment draws with ALT or AST "
                       "at or above 3 x ULN and bilirubin at or above 2 x ULN on the same draw or up to 14 days later."})
    ws.freeze_panes = "B2"

    try:
        book.save(path)
    except PermissionError:
        raise Stop(f"Cannot write {path}. If it is open in Excel, close it and run again.")


# ----------------------------------------------------------------------------
def run(lab_path, exp_path, outdir):
    notes = []
    m_lab, m_exp = LAB_NAME.fullmatch(lab_path.name), EXP_NAME.fullmatch(exp_path.name)
    if not m_lab or not m_exp:
        raise Stop("File names should be JCL_WYN204201_LAB_YYYYMMDD.csv and WYN204201_EXPOSURE_YYYYMMDD.csv, "
                   f"laboratory file first.\n    Given: {lab_path.name} and {exp_path.name}")
    transfer = m_lab.group(1)
    if transfer != m_exp.group(1):
        raise Stop(f"The two files are from different dates: laboratory {transfer}, exposure {m_exp.group(1)}.\n"
                   "An older exposure file would leave out newly dosed subjects and miss last dose dates.")
    if not outdir.is_dir():
        raise Stop(f"Output folder does not exist: {outdir}")

    lab, current = load_lab(lab_path, notes)
    exp = load_exposure(exp_path, notes)

    last_report = lab.RPT.max().strftime("%Y%m%d")
    if last_report >= transfer:
        notes.append(f"Latest report date in the laboratory file is {last_report}, not before the date in its name.")
    unknown = sorted(set(lab.SUBJID) - set(exp.SUBJID))
    if unknown:
        notes.append(f"In the laboratory file but not the exposure file, so left out: {', '.join(unknown)}.")
    who = {r.SUBJID: (r.SEX, r.BRTHYR) for r in exp.itertuples()}
    differs = sorted({r.SUBJID for r in lab.itertuples() if who.get(r.SUBJID, (r.SEX, r.BRTHYR)) != (r.SEX, r.BRTHYR)})
    if differs:
        notes.append(f"Sex or birth year differs between the two files: {', '.join(differs)}.")

    dosed, results, records, baseline, base_grade = grade_all(current, exp, notes)
    if not results:
        raise Stop("No laboratory results belong to a dosed subject.")
    evaluated, worst, subject = worst_grades(records, baseline, base_grade)
    liver = liver_rows(results, baseline)
    clumps = [f"{r.subject} {r.date}" for r in results if r.test == "PLAT" and r.code == "PC" and r.gradable]
    if clumps:
        notes.append(f"Platelet count graded with clumps reported, may be falsely low: {', '.join(clumps)}.")

    path = outdir / f"WYN204201_LABTOX_{transfer}.xlsx"
    write_workbook(path, transfer, summary_rows(evaluated, worst), subject, records, liver)

    graded = sum(r.gradable for r in results)
    print(f"Laboratory rows read           {len(lab):>6}")
    print(f"  superseded revisions         {len(lab) - len(current):>6}")
    print(f"  subjects not dosed           {len(current) - len(results):>6}")
    print(f"  current results, dosed       {len(results):>6}")
    print(f"    graded                     {graded:>6}")
    print(f"    not graded                 {len(results) - graded:>6}")
    print(f"Dosed subjects                 {len(dosed):>6}")
    print(f"Rows on SUBJECT                {len(subject):>6}")
    print(f"Rows on RESULTS                {len(records):>6}")
    print(f"Rows on LIVER                  {len(liver):>6}  ({len({r[0] for r in liver})} subjects)")
    for n in notes:
        print(f"CHECK: {n}")
    print(f"Written: {path}")


def main():
    p = argparse.ArgumentParser(description="Grade a WYN-204-201 laboratory transfer to CTCAE v5.0.")
    p.add_argument("lab_file", type=Path, help="JCL_WYN204201_LAB_YYYYMMDD.csv")
    p.add_argument("exposure_file", type=Path, help="WYN204201_EXPOSURE_YYYYMMDD.csv, same date")
    p.add_argument("--outdir", type=Path, default=Path("."), help="folder for the workbook (default: current folder)")
    a = p.parse_args()
    try:
        run(a.lab_file, a.exposure_file, a.outdir)
    except Stop as e:
        print(f"STOPPED, no workbook written.\n{e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## WYN204201\_LABTOX\_20260306.xlsx

[Open the file](output/WYN204201_LABTOX_20260306.xlsx) · Excel workbook, 507 KB

**Sheet: SUMMARY**

| CTCAE term | N with graded on-treatment result | Grade 1 n | Grade 1 % | Grade 2 n | Grade 2 % | Grade 3 n | Grade 3 % | Grade 4 n | Grade 4 % | Any grade n | Any grade % | Grade 3 or higher n | Grade 3 or higher % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anemia | 36 | 14 | 38.9 | 7 | 19.4 | 1 | 2.8 | 0 | 0 | 22 | 61.1 | 1 | 2.8 |
| White blood cell decreased | 36 | 9 | 25 | 13 | 36.1 | 3 | 8.3 | 0 | 0 | 25 | 69.4 | 3 | 8.3 |
| Neutrophil count decreased | 36 | 4 | 11.1 | 9 | 25 | 6 | 16.7 | 4 | 11.1 | 23 | 63.9 | 10 | 27.8 |
| Lymphocyte count decreased | 36 | 12 | 33.3 | 8 | 22.2 | 0 | 0 | 0 | 0 | 20 | 55.6 | 0 | 0 |
| Platelet count decreased | 36 | 17 | 47.2 | 6 | 16.7 | 2 | 5.6 | 1 | 2.8 | 26 | 72.2 | 3 | 8.3 |
| Hypokalemia | 36 | 3 | 8.3 | 0 | 0 | 1 | 2.8 | 0 | 0 | 4 | 11.1 | 1 | 2.8 |
| Hyperkalemia | 36 | 0 | 0 | 1 | 2.8 | 0 | 0 | 0 | 0 | 1 | 2.8 | 0 | 0 |
| Hyponatremia | 36 | 4 | 11.1 | 0 | 0 | 1 | 2.8 | 0 | 0 | 5 | 13.9 | 1 | 2.8 |
| Hypernatremia | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hypoalbuminemia | 36 | 15 | 41.7 | 3 | 8.3 | 0 | 0 | 0 | 0 | 18 | 50 | 0 | 0 |
| Hypocalcemia | 36 | 2 | 5.6 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 5.6 | 0 | 0 |
| Hypercalcemia | 36 | 1 | 2.8 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2.8 | 0 | 0 |
| Hypomagnesemia | 36 | 7 | 19.4 | 1 | 2.8 | 0 | 0 | 0 | 0 | 8 | 22.2 | 0 | 0 |
| ALT increased | 36 | 13 | 36.1 | 3 | 8.3 | 2 | 5.6 | 0 | 0 | 18 | 50 | 2 | 5.6 |
| AST increased | 36 | 16 | 44.4 | 1 | 2.8 | 2 | 5.6 | 0 | 0 | 19 | 52.8 | 2 | 5.6 |
| ALP increased | 36 | 6 | 16.7 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 16.7 | 0 | 0 |
| Blood bilirubin increased | 36 | 12 | 33.3 | 4 | 11.1 | 0 | 0 | 0 | 0 | 16 | 44.4 | 0 | 0 |
| Creatinine increased | 36 | 1 | 2.8 | 1 | 2.8 | 0 | 0 | 0 | 0 | 2 | 5.6 | 0 | 0 |

**Sheet: SUBJECT**

| Subject | CTCAE term | Baseline result | Unit | Baseline date | Baseline grade | Worst grade | Worst grade date | Worst grade study day | Worst grade visit | Worst grade result | Latest on-treatment date | Latest on-treatment grade |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-001 | Anemia | 10.1 | g/dL | 2025-09-26 | 1 | 2 | 2025-10-03 | 8 | C1D8 | 9.5 | 2025-10-29 | 2 |
| 101-001 | White blood cell decreased | 7.3 | 10E3/uL | 2025-09-26 | 0 | 1 | 2025-10-09 | 14 | C1D15 | 3.5 | 2025-10-29 | 1 |
| 101-001 | Lymphocyte count decreased | 0.91 | 10E3/uL | 2025-09-26 | 1 | 2 | 2025-10-29 | 34 | EOT | 0.66 | 2025-10-29 | 2 |
| 101-001 | Platelet count decreased | 189 | 10E3/uL | 2025-09-26 | 0 | 1 | 2025-10-09 | 14 | C1D15 | 100 | 2025-10-29 | 1 |
| 101-001 | Blood bilirubin increased | 1.4 | mg/dL | 2025-09-26 | 1 | 2 | 2025-10-29 | 34 | EOT | 2.2 | 2025-10-29 | 2 |
| 101-002 | Anemia | 13.4 | g/dL | 2025-10-17 | 0 | 1 | 2025-10-23 | 7 | C1D8 | 13 | 2026-02-20 | 1 |
| 101-002 | White blood cell decreased | 7.1 | 10E3/uL | 2025-10-17 | 0 | 2 | 2025-11-21 | 36 | C2D15 | 2.3 | 2026-02-20 | 0 |
| 101-002 | Neutrophil count decreased | 4.52 | 10E3/uL | 2025-10-17 | 0 | 4 | 2025-11-21 | 36 | C2D15 | &lt;0.10 | 2026-02-20 | 0 |
| 101-002 | Hypoalbuminemia | 3.8 | g/dL | 2025-10-17 | 0 | 1 | 2025-11-10 | 25 | C2D1 | 3.5 | 2026-02-20 | 1 |
| 101-003 | Anemia | 15 | g/dL | 2025-10-27 | 0 | 1 | 2025-12-22 | 57 | EOT | 12.7 | 2026-01-12 | 1 |
| 101-003 | White blood cell decreased | 6.5 | 10E3/uL | 2025-10-27 | 0 | 1 | 2025-11-10 | 15 | C1D15 | 3.3 | 2026-01-12 | 0 |
| 101-003 | Neutrophil count decreased | 4.06 | 10E3/uL | 2025-10-27 | 0 | 1 | 2025-11-10 | 15 | C1D15 | 1.55 | 2026-01-12 | 0 |
| 101-003 | Lymphocyte count decreased | 1.84 | 10E3/uL | 2025-10-27 | 0 | 1 | 2025-12-01 | 36 | C2D15 | 0.99 | 2026-01-12 | 0 |
| 101-003 | Platelet count decreased | 216 | 10E3/uL | 2025-10-27 | 0 | 1 | 2025-11-10 | 15 | C1D15 | 124 | 2026-01-12 | 0 |
| 101-003 | Hypoalbuminemia | 3.8 | g/dL | 2025-10-27 | 0 | 1 | 2025-12-22 | 57 | EOT | 3.4 | 2026-01-12 | 1 |
| 101-003 | AST increased | 33 | U/L | 2025-10-27 | 0 | 1 | 2025-12-22 | 57 | EOT | 42 | 2026-01-12 | 0 |
| 101-005 | Anemia | 12.4 | g/dL | 2025-11-10 | 0 | 1 | 2025-11-24 | 15 | C1D15 | 11.6 | 2025-12-16 | 1 |
| 101-005 | White blood cell decreased | 10.5 | 10E3/uL | 2025-11-10 | 0 | 2 | 2025-11-24 | 15 | C1D15 | 2.5 | 2025-12-16 | 2 |
| 101-005 | Neutrophil count decreased | 8.47 | 10E3/uL | 2025-11-10 | 0 | 2 | 2025-11-24 | 15 | C1D15 | 1.11 | 2025-12-16 | 2 |
| 101-005 | Lymphocyte count decreased | 1.32 | 10E3/uL | 2025-11-10 | 0 | 2 | 2025-11-24 | 15 | C1D15 | 0.74 | 2025-12-16 | 2 |
| 101-005 | Platelet count decreased | 332 | 10E3/uL | 2025-11-10 | 0 | 1 | 2025-11-24 | 15 | C1D15 | 99 | 2025-12-16 | 1 |
| 101-005 | Blood bilirubin increased | 0.8 | mg/dL | 2025-11-10 | 0 | 1 | 2025-11-19 | 10 | C1D8 | 1.3 | 2025-12-16 | 0 |
| 101-006 | Lymphocyte count decreased | 1.62 | 10E3/uL | 2025-12-17 | 0 | 1 | 2025-12-29 | 13 | C1D8 | 0.96 | 2026-01-14 | 0 |
| 101-006 | ALT increased | 68 | U/L | 2025-12-17 | 1 | 1 | 2026-01-07 | 22 | C2D1 | 188 | 2026-01-14 | 0 |
| 101-006 | AST increased | 89 | U/L | 2025-12-17 | 1 | 1 | 2026-01-07 | 22 | C2D1 | 164 | 2026-01-14 | 0 |
| 101-006 | Blood bilirubin increased | 1.8 | mg/dL | 2025-12-17 | 1 | 2 | 2026-01-07 | 22 | C2D1 | 3.4 | 2026-01-14 | 0 |
| 101-007 | Anemia | 11.9 | g/dL | 2025-12-29 | 0 | 3 | 2026-02-10 | 44 | C3D1 | 7.6 | 2026-03-02 | 0 |
| 101-007 | Lymphocyte count decreased | 1.19 | 10E3/uL | 2025-12-29 | 0 | 1 | 2026-01-27 | 30 | C2D8 | 0.92 | 2026-03-02 | 0 |
| 101-007 | ALT increased | 31 | U/L | 2025-12-29 | 0 | 1 | 2026-01-12 | 15 | C1D15 | 43 | 2026-03-02 | 1 |
| 101-007 | AST increased | 34 | U/L | 2025-12-29 | 0 | 1 | 2026-02-10 | 44 | C3D1 | 54 | 2026-03-02 | 1 |
| 101-008 | Anemia | 10.9 | g/dL | 2025-12-29 | 1 | 2 | 2026-01-15 | 18 | UNS | 9.6 | 2026-03-04 | 2 |
| 101-008 | White blood cell decreased | 5.9 | 10E3/uL | 2025-12-29 | 0 | 3 | 2026-01-12 | 15 | C1D15 | 1.9 | 2026-03-04 | 0 |
| 101-008 | Neutrophil count decreased | 3.58 | 10E3/uL | 2025-12-29 | 0 | 4 | 2026-01-12 | 15 | C1D15 | 0.41 | 2026-03-04 | 0 |
| 101-008 | Lymphocyte count decreased | 1.82 | 10E3/uL | 2025-12-29 | 0 | 1 | 2026-02-03 | 37 | C2D15 | 0.95 | 2026-03-04 | 0 |
| 101-008 | Platelet count decreased | 163 | 10E3/uL | 2025-12-29 | 0 | 2 | 2026-01-12 | 15 | C1D15 | 57 | 2026-03-04 | 1 |
| 101-008 | Blood bilirubin increased | 0.8 | mg/dL | 2025-12-29 | 0 | 1 | 2026-02-03 | 37 | C2D15 | 1.4 | 2026-02-09 | 0 |
| 102-001 | Anemia | 14.8 | g/dL | 2025-10-23 | 0 | 1 | 2025-11-06 | 15 | C1D15 | 13.1 | 2026-02-02 | 1 |
| 102-001 | White blood cell decreased | 8 | 10E3/uL | 2025-10-23 | 0 | 1 | 2025-11-03 | 12 | C1D8 | 3.3 | 2026-02-02 | 0 |
| 102-001 | Neutrophil count decreased | 5.56 | 10E3/uL | 2025-10-23 | 0 | 1 | 2025-11-03 | 12 | C1D8 | 1.51 | 2026-02-02 | 0 |
| 102-001 | Platelet count decreased | 345 | 10E3/uL | 2025-10-23 | 0 | 1 | 2025-11-03 | 12 | C1D8 | 125 | 2026-02-02 | 0 |
| 102-001 | Hypoalbuminemia | 4.2 | g/dL | 2025-10-23 | 0 | 1 | 2026-01-15 | 85 | C5D1 | 3.5 | 2026-02-02 | 0 |
| 102-001 | ALT increased | 23 | U/L | 2025-10-23 | 0 | 1 | 2026-02-02 | 103 | EOT | 56 | 2026-02-02 | 1 |
| 102-001 | AST increased | 31 | U/L | 2025-10-23 | 0 | 1 | 2025-11-13 | 22 | C2D1 | 68 | 2026-02-02 | 1 |
| 102-001 | ALP increased | 104 | U/L | 2025-10-23 | 0 | 1 | 2025-11-06 | 15 | C1D15 | 134 | 2026-02-02 | 1 |
| 102-002 | Platelet count decreased | 170 | 10E3/uL | 2025-11-03 | 0 | 1 | 2025-11-19 | 17 | C1D15 | 129 | 2026-01-26 | 0 |
| 102-002 | Hypoalbuminemia | 3.9 | g/dL | 2025-11-03 | 0 | 1 | 2026-01-05 | 64 | EOT | 3.4 | 2026-01-26 | 1 |
| 102-004 | Lymphocyte count decreased | 1.29 | 10E3/uL | 2025-11-10 | 0 | 1 | 2025-11-24 | 15 | C1D15 | 0.82 | 2026-02-23 | 0 |
| 102-004 | Hyponatremia | 137 | mmol/L | 2025-11-10 | 0 | 1 | 2026-02-02 | 85 | C5D1 | 132 | 2026-02-23 | 0 |
| 102-004 | ALT increased | 57 | U/L | 2025-11-10 | 1 | 1 | 2025-12-15 | 36 | C2D15 | 150 | 2026-02-23 | 1 |
| 102-004 | AST increased | 91 | U/L | 2025-11-10 | 1 | 1 | 2025-12-15 | 36 | C2D15 | 167 | 2026-02-23 | 1 |
| 102-004 | Blood bilirubin increased | 2 | mg/dL | 2025-11-10 | 2 | 1 | 2025-12-15 | 36 | C2D15 | 2.8 | 2026-02-23 | 0 |
| 102-005 | White blood cell decreased | 6.8 | 10E3/uL | 2025-11-14 | 0 | 2 | 2025-12-01 | 18 | C1D15 | 2.4 | 2026-01-05 | 0 |
| 102-005 | Neutrophil count decreased | 4.86 | 10E3/uL | 2025-11-14 | 0 | 3 | 2025-12-19 | 36 | C2D15 | 0.89 | 2026-01-05 | 0 |
| 102-005 | Lymphocyte count decreased | 1.29 | 10E3/uL | 2025-11-14 | 0 | 2 | 2025-12-19 | 36 | C2D15 | 0.76 | 2026-01-05 | 0 |
| 102-005 | Platelet count decreased | 289 | 10E3/uL | 2025-11-14 | 0 | 1 | 2025-12-01 | 18 | C1D15 | 100 | 2026-01-05 | 0 |
| 102-005 | Hypomagnesemia | 2 | mg/dL | 2025-11-14 | 0 | 1 | 2025-12-29 | 46 | C3D1 | 1.5 | 2026-01-05 | 0 |
| 102-005 | ALT increased | 28 | U/L | 2025-11-14 | 0 | 3 | 2025-12-24 | 41 | UNS | 311 | 2026-01-05 | 0 |
| 102-005 | AST increased | 25 | U/L | 2025-11-14 | 0 | 3 | 2025-12-19 | 36 | C2D15 | 231 | 2026-01-05 | 0 |
| 102-005 | ALP increased | 81 | U/L | 2025-11-14 | 0 | 1 | 2025-12-19 | 36 | C2D15 | 142 | 2026-01-05 | 0 |

… (157 more rows in the original file)

**Sheet: RESULTS**

| Subject | Visit | Accession | Collection date | Collection time | Study day | Test | Result | Unit | LLN | ULN | Value used for grading | Period | Baseline flag | CTCAE term | Grade |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | HGB | 10.3 | g/dL | 11.7 | 15.5 | 10.3 | Pre-dose |   | Anemia | 1 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | WBC | 7 | 10E3/uL | 3.8 | 10.8 | 7 | Pre-dose |   | White blood cell decreased | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | NEUT | 5.16 | 10E3/uL | 1.8 | 7.7 | 5.16 | Pre-dose |   | Neutrophil count decreased | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | LYM | 1.35 | 10E3/uL | 1 | 3.9 | 1.35 | Pre-dose |   | Lymphocyte count decreased | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | PLAT | 237 | 10E3/uL | 140 | 400 | 237 | Pre-dose |   | Platelet count decreased | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | ALT | 72 | U/L | 6 | 40 | 72 | Pre-dose |   | ALT increased | 1 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | AST | 85 | U/L | 10 | 40 | 85 | Pre-dose |   | AST increased | 1 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | ALP | 362 | U/L | 36 | 130 | 362 | Pre-dose |   | ALP increased | 2 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | BILI | 1.9 | mg/dL | 0.2 | 1.2 | 1.9 | Pre-dose |   | Blood bilirubin increased | 2 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | CREAT | 0.76 | mg/dL | 0.5 | 1.05 | 0.76 | Pre-dose |   | Creatinine increased | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | K | 4.9 | mmol/L | 3.5 | 5.3 | 4.9 | Pre-dose |   | Hypokalemia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | K | 4.9 | mmol/L | 3.5 | 5.3 | 4.9 | Pre-dose |   | Hyperkalemia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | SODIUM | 140 | mmol/L | 135 | 146 | 140 | Pre-dose |   | Hyponatremia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | SODIUM | 140 | mmol/L | 135 | 146 | 140 | Pre-dose |   | Hypernatremia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | ALB | 4.2 | g/dL | 3.6 | 5.1 | 4.2 | Pre-dose |   | Hypoalbuminemia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | CA | 9.3 | mg/dL | 8.6 | 10.3 | 9.3 | Pre-dose |   | Hypocalcemia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | CA | 9.3 | mg/dL | 8.6 | 10.3 | 9.3 | Pre-dose |   | Hypercalcemia | 0 |
| 101-001 | SCR | JC26014020 | 2025-09-12 | 09:35 | -14 | MG | 1.8 | mg/dL | 1.6 | 2.5 | 1.8 | Pre-dose |   | Hypomagnesemia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | HGB | 10.1 | g/dL | 11.7 | 15.5 | 10.1 | Pre-dose | Y | Anemia | 1 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | WBC | 7.3 | 10E3/uL | 3.8 | 10.8 | 7.3 | Pre-dose | Y | White blood cell decreased | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | NEUT | 5.93 | 10E3/uL | 1.8 | 7.7 | 5.93 | Pre-dose | Y | Neutrophil count decreased | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | LYM | 0.91 | 10E3/uL | 1 | 3.9 | 0.91 | Pre-dose | Y | Lymphocyte count decreased | 1 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | PLAT | 189 | 10E3/uL | 140 | 400 | 189 | Pre-dose | Y | Platelet count decreased | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | ALT | 70 | U/L | 6 | 40 | 70 | Pre-dose | Y | ALT increased | 1 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | AST | 70 | U/L | 10 | 40 | 70 | Pre-dose | Y | AST increased | 1 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | ALP | 404 | U/L | 36 | 130 | 404 | Pre-dose | Y | ALP increased | 2 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | BILI | 1.4 | mg/dL | 0.2 | 1.2 | 1.4 | Pre-dose | Y | Blood bilirubin increased | 1 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | CREAT | 0.76 | mg/dL | 0.5 | 1.05 | 0.76 | Pre-dose | Y | Creatinine increased | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | K | 4.7 | mmol/L | 3.5 | 5.3 | 4.7 | Pre-dose | Y | Hypokalemia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | K | 4.7 | mmol/L | 3.5 | 5.3 | 4.7 | Pre-dose | Y | Hyperkalemia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | SODIUM | 141 | mmol/L | 135 | 146 | 141 | Pre-dose | Y | Hyponatremia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | SODIUM | 141 | mmol/L | 135 | 146 | 141 | Pre-dose | Y | Hypernatremia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | ALB | 4 | g/dL | 3.6 | 5.1 | 4 | Pre-dose | Y | Hypoalbuminemia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | CA | 9.3 | mg/dL | 8.6 | 10.3 | 9.3 | Pre-dose | Y | Hypocalcemia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | CA | 9.3 | mg/dL | 8.6 | 10.3 | 9.3 | Pre-dose | Y | Hypercalcemia | 0 |
| 101-001 | C1D1 | JC26014136 | 2025-09-26 | 07:52 | 1 | MG | 1.9 | mg/dL | 1.6 | 2.5 | 1.9 | Pre-dose | Y | Hypomagnesemia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | HGB | 9.5 | g/dL | 11.7 | 15.5 | 9.5 | On treatment |   | Anemia | 2 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | WBC | 7 | 10E3/uL | 3.8 | 10.8 | 7 | On treatment |   | White blood cell decreased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | NEUT | 5.12 | 10E3/uL | 1.8 | 7.7 | 5.12 | On treatment |   | Neutrophil count decreased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | LYM | 1.13 | 10E3/uL | 1 | 3.9 | 1.13 | On treatment |   | Lymphocyte count decreased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | PLAT | 159 | 10E3/uL | 140 | 400 | 159 | On treatment |   | Platelet count decreased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | ALT | 98 | U/L | 6 | 40 | 98 | On treatment |   | ALT increased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | AST | 84 | U/L | 10 | 40 | 84 | On treatment |   | AST increased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | ALP | 358 | U/L | 36 | 130 | 358 | On treatment |   | ALP increased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | BILI | 1.7 | mg/dL | 0.2 | 1.2 | 1.7 | On treatment |   | Blood bilirubin increased | 1 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | CREAT | 0.92 | mg/dL | 0.5 | 1.05 | 0.92 | On treatment |   | Creatinine increased | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | K | 4.2 | mmol/L | 3.5 | 5.3 | 4.2 | On treatment |   | Hypokalemia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | K | 4.2 | mmol/L | 3.5 | 5.3 | 4.2 | On treatment |   | Hyperkalemia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | SODIUM | 144 | mmol/L | 135 | 146 | 144 | On treatment |   | Hyponatremia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | SODIUM | 144 | mmol/L | 135 | 146 | 144 | On treatment |   | Hypernatremia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | ALB | 4.1 | g/dL | 3.6 | 5.1 | 4.1 | On treatment |   | Hypoalbuminemia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | CA | 9.5 | mg/dL | 8.6 | 10.3 | 9.5 | On treatment |   | Hypocalcemia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | CA | 9.5 | mg/dL | 8.6 | 10.3 | 9.5 | On treatment |   | Hypercalcemia | 0 |
| 101-001 | C1D8 | JC26014268 | 2025-10-03 | 12:30 | 8 | MG | 1.8 | mg/dL | 1.6 | 2.5 | 1.8 | On treatment |   | Hypomagnesemia | 0 |
| 101-001 | C1D15 | JC26014369 | 2025-10-09 | 14:25 | 14 | HGB | 10 | g/dL | 11.7 | 15.5 | 10 | On treatment |   | Anemia | 1 |
| 101-001 | C1D15 | JC26014369 | 2025-10-09 | 14:25 | 14 | WBC | 3.5 | 10E3/uL | 3.8 | 10.8 | 3.5 | On treatment |   | White blood cell decreased | 1 |
| 101-001 | C1D15 | JC26014369 | 2025-10-09 | 14:25 | 14 | NEUT | 2.03 | 10E3/uL | 1.8 | 7.7 | 2.03 | On treatment |   | Neutrophil count decreased | 0 |
| 101-001 | C1D15 | JC26014369 | 2025-10-09 | 14:25 | 14 | LYM | 1.04 | 10E3/uL | 1 | 3.9 | 1.04 | On treatment |   | Lymphocyte count decreased | 0 |
| 101-001 | C1D15 | JC26014369 | 2025-10-09 | 14:25 | 14 | PLAT | 100 | 10E3/uL | 140 | 400 | 100 | On treatment |   | Platelet count decreased | 1 |

… (6,294 more rows and more columns in the original file)

**Sheet: LIVER**

| Subject | Draw date | Study day | ALT × ULN | AST × ULN | ALP × ULN | Qualifying bilirubin date | Qualifying bilirubin × ULN | Baseline ALT × ULN | Baseline AST × ULN | Baseline bilirubin × ULN |
|---|---|---|---|---|---|---|---|---|---|---|
| 101-006 | 2026-01-07 | 22 | 3.42 | 4.1 | 3.75 | 2026-01-07 | 2.83 | 1.24 | 2.23 | 1.5 |
| 102-004 | 2025-12-15 | 36 | 3.75 | 4.18 | 1.72 | 2025-12-15 | 2.33 | 1.43 | 2.28 | 1.67 |
| 102-004 | 2026-01-12 | 64 | 3.26 | 3.43 | 1.71 | 2026-01-12 | 2 | 1.43 | 2.28 | 1.67 |
| 102-005 | 2025-12-19 | 36 | 4.87 | 5.78 | 1.09 | 2025-12-24 | 2.58 | 0.51 | 0.63 | 0.58 |
| 102-005 | 2025-12-24 | 41 | 5.65 | 6.85 | 1.16 | 2025-12-24 | 2.58 | 0.51 | 0.63 | 0.58 |
| 105-001 | 2026-01-15 | 106 | 5.32 | 4.85 | 2.91 | 2026-01-15 | 2 | 1.91 | 2.08 | 1.67 |
| 105-001 | 2026-02-25 | 147 | 9.88 | 5.58 | 3.37 | 2026-02-25 | 2 | 1.91 | 2.08 | 1.67 |
| 201-004 | 2026-01-09 | 43 | 7.31 | 8.9 | 0.91 | 2026-01-09 | 2.24 | 0.24 | 0.7 | 0.67 |
