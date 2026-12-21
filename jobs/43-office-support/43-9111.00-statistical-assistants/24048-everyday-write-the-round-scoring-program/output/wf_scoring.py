#!/usr/bin/env python3
"""
wf_scoring.py - scores one round of the WF scheme according to SP-07 rev. 4

HOW TO RUN IT
=============
1. Put these files together in one folder (the round number is part of the name):

       wf_scoring.py                   this program
       WF_scheme_table.csv             the scheme table
       WF-26-1_results.csv             the portal export for the round
       WF-26-1_homogeneity.csv         the homogeneity measurements for the round

2. Open a command prompt in that folder and type

       python wf_scoring.py WF-26-1 --issued 2026-02-20

   --issued is the issue date printed at the top of each sheet. If you leave it
   out, today's date is used.

3. The program writes two files into the same folder:

       WF-26-1_results.xlsx            Summary, Scores, Homogeneity, Exceptions
       WF-26-1_merge.csv               mail merge file for the report letters

   Files of the same name from an earlier run are replaced.

If the input files are somewhere else, add --folder "path". To write the output
somewhere else, add --out "path".

IF IT STOPS
===========
If an entry, a unit, a time or a table row cannot be read, the program lists
every one it found (file, line, lab, measurand, what was reported) and writes
NOTHING, so that no letter can go out with a result missing. Settle each line,
correct the .csv file in a text editor and run it again. (Excel may change the
dates and lab codes when it saves a .csv.)

Messages marked "Note" do not stop the run. Read them before you issue.

WHAT CAN CHANGE WITHOUT TOUCHING THIS PROGRAM
=============================================
Measurands are added, dropped or changed in WF_scheme_table.csv only. Nothing
below depends on a particular round, measurand or lab. A new unit conversion
is a change to SP-07 section 4; add it to CONVERSIONS below at the same time.

Needs Python 3.7 or later with numpy and openpyxl.

HOW THE PROGRAM IS LAID OUT
===========================
The functions follow the order of SP-07, and each names its section:

    Constants from SP-07              sections 4, 5, 7, 8
    Reading the files                 sections 2, 3, 4
    Which entries count               section 3
    From entry to lab result          section 4
    Assigned value                    section 5 (and 6)
    Homogeneity                       section 7
    Scores                            section 8
    Rounding for output               section 10
    Results workbook, merge file      section 9, merge_fields.txt
"""

import argparse
import csv
import datetime
import os
import re
import statistics
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


# ===========================================================================
# Constants from SP-07
# ===========================================================================

# Section 4, unit table: (reported unit, scheme unit) -> multiply by.
# These conversions get code U. Factors are text so that they stay exact.
CONVERSIONS = {
    ("MJ/kg", "J/g"): "1000",
    ("Btu/lb", "J/g"): "2.326",
    ("cal/g", "J/g"): "4.1868",
    ("%", "mg/kg"): "10000",
    ("lb/ft3", "kg/m3"): "16.01846",
}
# Section 4: the same unit under another name. No conversion and no code.
SAME_UNIT = {("ppm", "mg/kg")}

BLUNDER_FRACTION = Decimal("0.5")   # 5.1: more than 50 % of the median away
MIN_RESULTS = 8                     # 5.2: fewer than this gives no scores
MAD_FACTOR = 1.483                  # eq. (2)
DELTA_FACTOR = 1.5                  # eq. (3)
S_STAR_FACTOR = 1.134               # eq. (4)
CONVERGENCE = 1e-6                  # 5.3: one part in a million
U_FACTOR = 1.25                     # eq. (5)
NEGLIGIBLE = 0.3                    # 7 and 8: the "0.3 sigma_pt" criterion

# Section 7: number of bags g -> (F1, F2)
HOMOGENEITY_FACTORS = {
    7: (2.10, 1.43), 8: (2.01, 1.25), 9: (1.94, 1.11), 10: (1.88, 1.01),
    11: (1.83, 0.93), 12: (1.79, 0.86), 13: (1.75, 0.80), 14: (1.72, 0.75),
    15: (1.69, 0.71), 16: (1.67, 0.68), 17: (1.64, 0.64), 18: (1.62, 0.62),
    19: (1.60, 0.59), 20: (1.59, 0.57),
}

WARNING_ABOVE = Decimal("2.00")     # 8: W if |score| is above this
ACTION_FROM = Decimal("3.00")       # 8: A if |score| is this or more

# Section 9, in the order of the code table. Used to sort codes on output.
CODE_ORDER = ["L", "P", "B", "U", "1", "R", "X"]

BELOW_TEXT = "below limit"          # shown as the result of a code B entry
TIME_FORMAT = "%Y-%m-%d %H:%M"

SCHEME_COLUMNS = ["code", "name", "unit", "decimals", "sigma_a", "sigma_b",
                  "r_a", "r_b", "homogeneity"]
RESULTS_COLUMNS = ["round", "lab", "measurand", "rep1", "rep2", "unit",
                   "submitted"]
HOMOGENEITY_COLUMNS = ["round", "bag", "measurand", "rep_a", "rep_b", "unit"]


# ===========================================================================
# Problems (stop the run) and notes (do not)
# ===========================================================================

class StopRun(Exception):
    """Raised when the round cannot be evaluated. The text is for the user."""


PROBLEMS = []       # everything that could not be read
NOTES = []          # things the user should know before issuing


def stop_if_problems():
    """Stop and list everything that could not be read, all at once."""
    if PROBLEMS:
        raise StopRun("%d item(s) could not be read or used:\n\n  - %s\n\n"
                      "Nothing was written. Output files from an earlier run, if "
                      "any, are unchanged."
                      % (len(PROBLEMS), "\n  - ".join(PROBLEMS)))


# ===========================================================================
# Reading the files
# ===========================================================================

def read_csv_file(path, needed_columns):
    """Read a .csv file. Returns (header lines, rows).

    The header lines are those starting with # at the top of the file. Each
    row is a dictionary of text values, plus "line" (line number in the file)
    and "file". Everything is kept as text here, so that nothing a lab wrote is
    changed or lost before it has been looked at.
    """
    name = os.path.basename(path)
    if not os.path.isfile(path):
        raise StopRun("File not found: %s" % os.path.abspath(path))
    with open(path, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252", errors="replace")
    lines = text.splitlines()

    start = 0
    while start < len(lines) and (lines[start].startswith("#")
                                  or not lines[start].strip()):
        start += 1
    header = lines[:start]

    reader = csv.reader(lines[start:])
    columns = [c.strip() for c in next(reader, [])]
    missing = [c for c in needed_columns if c not in columns]
    if missing:
        raise StopRun("%s: column(s) missing: %s" % (name, ", ".join(missing)))

    rows = []
    for cells in reader:
        line = start + reader.line_num
        if not any(c.strip() for c in cells) or cells[0].startswith("#"):
            continue
        if len(cells) != len(columns):
            PROBLEMS.append(
                "%s line %d: %d fields where %d are expected (a comma inside a "
                "value without quotes?): %s"
                % (name, line, len(cells), len(columns), ",".join(cells)))
            continue
        row = {c: v.strip() for c, v in zip(columns, cells)}
        row["line"] = line
        row["file"] = name
        rows.append(row)
    return header, rows


def header_value(header, label):
    """Return the text after "# <label>:" in the file header, or ""."""
    for text in header:
        match = re.match(r"#\s*%s\s*:\s*(.*)" % re.escape(label), text, re.I)
        if match:
            return match.group(1).strip().rstrip(",").strip()
    return ""


def check_round(header, rows, round_name, file_name):
    """Make sure the file really belongs to the round that was asked for."""
    stated = header_value(header, "Round")
    if stated and stated.upper() != round_name:
        raise StopRun("%s: the file header says round %s, not %s."
                      % (file_name, stated, round_name))
    for row in rows:
        if row["round"].upper() != round_name:
            PROBLEMS.append("%s line %d: round is '%s', not %s"
                            % (file_name, row["line"], row["round"], round_name))


def parse_number(text):
    """Turn a reported number into an exact Decimal, or None if unreadable.

    Section 4: thousands commas are removed. Only commas that really separate
    thousands are accepted: "19,842" is 19842, but "6,3" is not a number.
    """
    if re.match(r"^[+-]?[1-9]\d{0,2}(,\d{3})+(\.\d*)?$", text):
        text = text.replace(",", "")
    if re.match(r"^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$", text):
        return Decimal(text)
    return None


def is_below_detection(text):
    """Section 4: "<" a value, ND or BDL (upper or lower case)."""
    if text.upper() in ("ND", "BDL"):
        return True
    return text.startswith("<") and parse_number(text[1:].strip()) is not None


def unit_factor(reported, scheme_unit):
    """Section 4, unit table. Returns (factor, converted?).

    Factor is None if the table does not cover the unit. Upper and lower case
    are not distinguished, so BTU/lb is read as Btu/lb.
    """
    pair = (reported.lower(), scheme_unit.lower())
    if pair[0] == pair[1]:
        return Decimal(1), False
    if pair in {(a.lower(), b.lower()) for a, b in SAME_UNIT}:
        return Decimal(1), False
    for (a, b), factor in CONVERSIONS.items():
        if pair == (a.lower(), b.lower()):
            return Decimal(factor), True
    return None, False


def read_scheme(path):
    """Section 2: the scheme table, one row per measurand, in table order."""
    _, rows = read_csv_file(path, SCHEME_COLUMNS)
    scheme = []
    for row in rows:
        where = "%s line %d (%s)" % (row["file"], row["line"],
                                     row["code"] or "no code")
        m = {"code": row["code"], "name": row["name"], "unit": row["unit"]}
        if not m["code"] or not m["unit"]:
            PROBLEMS.append("%s: code or unit is missing" % where)
        if m["code"] in [other["code"] for other in scheme]:
            PROBLEMS.append("%s: measurand is in the table twice" % where)
        if re.match(r"^\d$", row["decimals"]):
            m["D"] = int(row["decimals"])
        else:
            PROBLEMS.append("%s: decimals is '%s'" % (where, row["decimals"]))
        for key in ("sigma_a", "sigma_b", "r_a", "r_b"):
            m[key] = parse_number(row[key])
            if m[key] is None or m[key] < 0:
                PROBLEMS.append("%s: %s is '%s'" % (where, key, row[key]))
        if m["sigma_a"] == 0 and m["sigma_b"] == 0:
            PROBLEMS.append("%s: sigma_a and sigma_b are both zero" % where)
        if row["homogeneity"].upper() in ("Y", "N"):
            m["homogeneity"] = row["homogeneity"].upper() == "Y"
        else:
            PROBLEMS.append("%s: homogeneity is '%s', must be Y or N"
                            % (where, row["homogeneity"]))
        scheme.append(m)
    if not scheme:
        PROBLEMS.append("%s: no measurands in the table" % os.path.basename(path))
    stop_if_problems()      # nothing below makes sense without the table
    return scheme


# ===========================================================================
# Section 3 - Which entries count
# ===========================================================================

def as_reported(entry):
    """The entry as the lab sent it, e.g. "5.91 / 5.89 %"."""
    reps = [t for t in (entry["rep1"], entry["rep2"]) if t]
    return "%s %s" % (" / ".join(reps), entry["unit"])


def describe(entry):
    """Where to find an entry, for messages."""
    return "%s line %d, lab %s, %s, reported '%s'" % (
        entry["file"], entry["line"], entry["lab"], entry["measurand"],
        as_reported(entry).strip())


def add_exception(exceptions, entry, code, action):
    """Section 9: one line for the Exceptions sheet."""
    exceptions.append({"lab": int(entry["lab"]),
                       "measurand": entry["measurand"],
                       "submitted": entry["time"], "line": entry["line"],
                       "reported": as_reported(entry),
                       "code": code, "action": action})


def select_entries(rows, scheme, closing, exceptions):
    """Apply section 3. Returns (accepted entries, counts for the screen)."""
    codes = [m["code"] for m in scheme]
    counts = {"entries": len(rows), "blank": 0, "late": 0, "replaced": 0}
    on_time = {}        # (measurand, lab) -> entries received on time

    for entry in rows:
        # Both replicates blank: not reported, ignored, not an exception.
        if not entry["rep1"] and not entry["rep2"]:
            counts["blank"] += 1
            continue
        readable = True
        if entry["measurand"] not in codes:
            PROBLEMS.append("%s: measurand is not in the scheme table"
                            % describe(entry))
            readable = False
        if not re.match(r"^\d+$", entry["lab"]):
            PROBLEMS.append("%s: lab code is not a number" % describe(entry))
            readable = False
        try:
            # Seconds, if the portal ever sends them, are kept.
            stamp = entry["submitted"]
            entry["time"] = datetime.datetime.strptime(
                stamp, TIME_FORMAT + (":%S" if stamp.count(":") == 2 else ""))
        except ValueError:
            PROBLEMS.append("%s: cannot read submitted time '%s'"
                            % (describe(entry), entry["submitted"]))
            readable = False
        if not readable:
            continue

        # Submitted after the closing time: code L.
        if entry["time"] > closing:
            counts["late"] += 1
            add_exception(exceptions, entry, "L",
                          "Received %s, after the round closed %s; not used"
                          % (entry["submitted"], closing.strftime(TIME_FORMAT)))
            continue
        key = (entry["measurand"], int(entry["lab"]))
        on_time.setdefault(key, []).append(entry)

    # More than one on-time entry: the last one submitted is used, the others
    # get code P.
    accepted = {}
    for key, entries in on_time.items():
        entries.sort(key=lambda e: (e["time"], e["line"]))
        last = entries[-1]
        for earlier in entries[:-1]:
            counts["replaced"] += 1
            add_exception(exceptions, earlier, "P",
                          "Replaced by later entry %s" % last["submitted"])
            if earlier["time"] == last["time"]:
                NOTES.append("%s: submitted in the same minute as line %d. The "
                             "entry further down the file was taken as the last."
                             % (describe(earlier), last["line"]))
        accepted[key] = last
    counts["accepted"] = len(accepted)

    with_entry = {lab for _, lab in accepted}
    for lab in sorted({e["lab"] for e in exceptions} - with_entry):
        NOTES.append("Lab %03d: nothing received on time, so it has no scores and "
                     "no row in the merge file" % lab)
    return accepted, counts


# ===========================================================================
# Section 4 - From entry to lab result
# ===========================================================================

def evaluate_entry(entry, m, exceptions):
    """Turn one accepted entry into a lab result.

    Returns a dictionary with x (exact Decimal, None if below detection) and
    the list of codes, or None if the entry cannot be read.
    """
    reps = [t for t in (entry["rep1"], entry["rep2"]) if t]
    below = [is_below_detection(t) for t in reps]
    values = [None if b else parse_number(t) for t, b in zip(reps, below)]

    readable = True
    for text, value, b in zip(reps, values, below):
        if value is None and not b:
            PROBLEMS.append("%s: cannot read '%s' as a number"
                            % (describe(entry), text))
            readable = False
    factor, converted = unit_factor(entry["unit"], m["unit"])
    if factor is None:
        PROBLEMS.append("%s: no conversion from unit '%s' to %s in SP-07 "
                        "section 4" % (describe(entry), entry["unit"], m["unit"]))
        readable = False
    if not readable:
        return None

    result = {"entry": entry, "lab": int(entry["lab"]), "x": None, "codes": []}

    # Either replicate below detection makes the whole entry code B. There is
    # then no number to convert, so it does not get code U as well.
    if any(below):
        result["codes"].append("B")
        add_exception(exceptions, entry, "B",
                      "Below detection; not used, not scored")
        return result

    if converted:
        result["codes"].append("U")
        add_exception(exceptions, entry, "U", "Converted to %s (x %s)"
                      % (m["unit"], factor))
    values = [v * factor for v in values]

    if len(values) == 1:
        result["x"] = values[0]
        result["codes"].append("1")
        add_exception(exceptions, entry, "1",
                      "Single determination used as result")
        return result

    result["x"] = (values[0] + values[1]) / 2

    # Equation (1). Decimals are exact, so a difference that is exactly equal
    # to the limit is correctly accepted.
    difference = abs(values[0] - values[1])
    limit = m["r_a"] + m["r_b"] * result["x"]
    if difference > limit:
        result["codes"].append("R")
        add_exception(exceptions, entry, "R",
                      "Duplicate difference exceeds repeatability limit "
                      "(%s > %s)" % (fixed(difference, m["D"] + 1),
                                     fixed(limit, m["D"] + 1)))
    return result


# ===========================================================================
# Section 5 - Assigned value, and section 6 - sigma_pt
# ===========================================================================

def algorithm_a(values):
    """Section 5.3, Algorithm A. Returns (x*, s*)."""
    x = np.array([float(v) for v in values])
    p = len(x)
    x_star = np.median(x)                                           # eq. (2)
    s_star = MAD_FACTOR * np.median(np.abs(x - x_star))
    if s_star == 0:
        s_star = np.std(x, ddof=1)
    for _ in range(10000):
        delta = DELTA_FACTOR * s_star                               # eq. (3)
        limited = np.clip(x, x_star - delta, x_star + delta)  # from original x
        new_x = np.sum(limited) / p                                 # eq. (4)
        new_s = S_STAR_FACTOR * np.sqrt(
            np.sum((limited - new_x) ** 2) / (p - 1))
        done = (abs(new_x - x_star) <= CONVERGENCE * abs(x_star)
                and abs(new_s - s_star) <= CONVERGENCE * s_star)
        x_star, s_star = new_x, new_s
        if done:
            return float(x_star), float(s_star)
    raise StopRun("Algorithm A did not converge.")


def assigned_value(m, results, exceptions):
    """Sections 5 and 6 for one measurand. Adds code X where it applies."""
    stats = {"N": len(results), "p": 0, "xpt": None, "s_star": None,
             "u": None, "sigma": None, "scored": False}
    usable = [r for r in results if r["x"] is not None]
    if not usable:
        NOTES.append("%s: no usable results, so there is no assigned value"
                     % m["code"])
        return stats

    # 5.1 Blunders, done once against the median of all lab results.
    median = statistics.median([r["x"] for r in usable])
    kept = []
    for r in usable:
        if abs(r["x"] - median) > BLUNDER_FRACTION * abs(median):
            r["codes"].append("X")
            add_exception(exceptions, r["entry"], "X",
                          "More than 50 % from median; left out of assigned "
                          "value, still scored")
        else:
            kept.append(r["x"])
    stats["p"] = len(kept)

    # 5.2 Fewer than 8 results: median only, indicative, nobody is scored.
    if stats["p"] < MIN_RESULTS:
        stats["xpt"] = statistics.median(kept) if kept else None
        NOTES.append("%s: only %d results for the assigned value (SP-07 needs "
                     "%d). Assigned value is indicative; all labs are NS"
                     % (m["code"], stats["p"], MIN_RESULTS))
        for e in exceptions:        # the X line must not promise a score
            if e["measurand"] == m["code"] and e["code"] == "X":
                e["action"] = ("More than 50 % from median; left out of "
                               "assigned value, not scored (p < 8)")
        return stats

    stats["scored"] = True
    stats["xpt"], stats["s_star"] = algorithm_a(kept)                  # 5.3
    stats["u"] = U_FACTOR * stats["s_star"] / np.sqrt(stats["p"])      # eq. (5)
    stats["sigma"] = float(m["sigma_a"]) + float(m["sigma_b"]) * stats["xpt"]
    if stats["sigma"] <= 0:                                            # eq. (6)
        raise StopRun("%s: sigma_pt is not positive. Check the scheme table."
                      % m["code"])
    return stats


# ===========================================================================
# Section 7 - Homogeneity
# ===========================================================================

def read_homogeneity(rows, scheme):
    """Returns measurand -> list of (a, b) in the scheme unit, one per bag."""
    by_code = {m["code"]: m for m in scheme}
    bags, seen, unused = {}, set(), set()
    for row in rows:
        m = by_code.get(row["measurand"])
        if m is None or not m["homogeneity"]:
            unused.add(row["measurand"])
            continue
        where = "%s line %d, bag %s, %s" % (row["file"], row["line"],
                                            row["bag"], row["measurand"])
        a, b = parse_number(row["rep_a"]), parse_number(row["rep_b"])
        factor, _ = unit_factor(row["unit"], m["unit"])
        if a is None or b is None:
            PROBLEMS.append("%s: cannot read '%s' / '%s' as a pair of numbers"
                            % (where, row["rep_a"], row["rep_b"]))
        elif factor is None:
            PROBLEMS.append("%s: no conversion from unit '%s' to %s in SP-07 "
                            "section 4" % (where, row["unit"], m["unit"]))
        elif (row["measurand"], row["bag"]) in seen:
            PROBLEMS.append("%s: this bag is in the file twice" % where)
        else:
            seen.add((row["measurand"], row["bag"]))
            bags.setdefault(row["measurand"], []).append((a * factor, b * factor))
    for code in sorted(unused):
        NOTES.append("Homogeneity data for '%s' not used: the measurand is not "
                     "marked Y in the scheme table" % code)
    for m in scheme:
        if m["homogeneity"]:
            g = len(bags.get(m["code"], []))
            if g not in HOMOGENEITY_FACTORS:
                PROBLEMS.append("%s: marked Y in the scheme table, but the "
                                "homogeneity file has %d readable bag(s). "
                                "SP-07 section 7 covers 7 to 20" % (m["code"], g))
    return bags


def homogeneity_check(pairs, sigma):
    """Section 7 for one measurand. sigma is None if p < 8 (section 5.2)."""
    g = len(pairs)
    a = np.array([float(v[0]) for v in pairs])
    b = np.array([float(v[1]) for v in pairs])
    sw = np.sqrt(np.sum((a - b) ** 2) / (2 * g))                    # eq. (7)
    sx = np.std((a + b) / 2, ddof=1)
    ss = np.sqrt(max(0.0, sx ** 2 - sw ** 2 / 2))                   # eq. (8)
    check = {"g": g, "mean": sum(x + y for x, y in pairs) / (2 * g),
             "sw": sw, "ss": ss, "limit": None, "expanded": None,
             "outcome": "Not evaluated"}
    if sigma is None:
        return check
    f1, f2 = HOMOGENEITY_FACTORS[g]
    check["limit"] = NEGLIGIBLE * sigma
    check["expanded"] = np.sqrt(f1 * check["limit"] ** 2 + f2 * sw ** 2)
    if ss <= check["limit"]:
        check["outcome"] = "Pass"
    elif ss <= check["expanded"]:
        check["outcome"] = "Pass (expanded)"
    else:
        check["outcome"] = "Fail"
    return check


# ===========================================================================
# Section 8 - Scores
# ===========================================================================

def score_results(stats, check, results):
    """Score every lab result of one measurand, equation (9).

    Adds score (Decimal with two decimals, None if not scored) and evaluation
    to each result. Returns the score type for the Summary sheet.
    """
    score_type, denominator = "None (indicative)", None
    if stats["scored"]:
        use_u = stats["u"] > NEGLIGIBLE * stats["sigma"]
        use_ss = check is not None and check["outcome"] == "Fail"
        variance = stats["sigma"] ** 2
        if use_u:
            variance += stats["u"] ** 2
        if use_ss:
            variance += check["ss"] ** 2
        denominator = np.sqrt(variance)
        score_type = "z'" if use_u or use_ss else "z"

    for r in results:
        if denominator is None or r["x"] is None:
            r["score"], r["evaluation"] = None, "NS"
            continue
        # The rounded score is the one that is evaluated.
        r["score"] = rounded((float(r["x"]) - stats["xpt"]) / denominator, 2)
        if abs(r["score"]) >= ACTION_FROM:
            r["evaluation"] = "A"
        elif abs(r["score"]) > WARNING_ABOVE:
            r["evaluation"] = "W"
        else:
            r["evaluation"] = "S"
    return score_type


# ===========================================================================
# Section 10 - Rounding for output
# ===========================================================================

def rounded(value, decimals):
    """Round to a Decimal. A 5 is rounded away from zero, as Excel does.

    Computed values are first cut to 12 significant digits. That removes the
    noise of binary arithmetic (0.0634999999999999 is 0.0635).
    """
    if value is None:
        return None
    if not isinstance(value, Decimal):
        value = Decimal("%.12g" % float(value))
    result = value.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)
    return abs(result) if result == 0 else result       # never "-0.00"


def fixed(value, decimals):
    """Rounded value as text with all its decimals; "" if there is none."""
    return "" if value is None else "{:f}".format(rounded(value, decimals))


# ===========================================================================
# Results workbook
# ===========================================================================

COMPANY = "Paint River Interlaboratory Services, LLC"
FIRST_ROW = 6                               # first row below the headings
CENTRED = Alignment(horizontal="center")


def add_sheet(book, title, heading, info, columns):
    """New sheet with the title lines, headings and page setup.

    columns is a list of (heading, width).
    """
    ws = book.create_sheet(title)
    ws["A1"], ws["A2"], ws["A3"] = COMPANY, heading, info
    ws["A1"].font = Font(name="Calibri", bold=True, size=12)
    for i, (text, width) in enumerate(columns, start=1):
        cell = ws.cell(row=FIRST_ROW - 1, column=i, value=text)
        cell.font = Font(name="Calibri", bold=True, size=11)
        cell.fill = PatternFill("solid", fgColor="DDE5EC")
        cell.border = Border(bottom=Side(style="thin", color="999999"))
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[cell.column_letter].width = width
    ws.freeze_panes = ws.cell(row=FIRST_ROW, column=1)
    ws.print_title_rows = "%d:%d" % (FIRST_ROW - 1, FIRST_ROW - 1)
    ws.page_setup.orientation = "landscape"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    return ws


def put(ws, row, column, value, decimals=None, centre=False):
    """Write one cell. With decimals, the value is rounded and formatted."""
    cell = ws.cell(row=row, column=column)
    if decimals is not None and value is not None:
        cell.value = float(rounded(value, decimals))
        cell.number_format = "0." + "0" * decimals if decimals else "0"
    else:
        cell.value = value
        if isinstance(value, str):
            cell.data_type = "s"            # never read a text as a formula
    if centre:
        cell.alignment = CENTRED


def write_workbook(path, round_name, material, issued, evaluated, exceptions):
    """Write <round>_results.xlsx, laid out like the issued WF-25-4 workbook."""
    info = "Material: %s     Issued %s" % (material, issued)
    book = Workbook()
    book.remove(book.active)
    book.properties.creator = COMPANY
    book.properties.title = "%s results" % round_name

    # --- Summary: one row per measurand ---
    ws = add_sheet(book, "Summary", "Summary of results - Round " + round_name,
                   info, [("Measurand", 11), ("Description", 34), ("Unit", 8),
                          ("N", 6), ("p", 6), ("Assigned value", 12),
                          ("s*", 10), ("u(xpt)", 10), ("σpt", 10),
                          ("Score type", 17), ("Homogeneity", 16),
                          ("S", 6), ("W", 6), ("A", 6)])
    for i, ev in enumerate(evaluated, start=FIRST_ROW):
        m, st, d = ev["m"], ev["stats"], ev["m"]["D"]
        put(ws, i, 1, m["code"])
        put(ws, i, 2, m["name"])
        put(ws, i, 3, m["unit"])
        put(ws, i, 4, st["N"], centre=True)
        put(ws, i, 5, st["p"], centre=True)
        put(ws, i, 6, st["xpt"], d + 1)
        put(ws, i, 7, st["s_star"], d + 2)
        put(ws, i, 8, st["u"], d + 2)
        put(ws, i, 9, st["sigma"], d + 2)
        put(ws, i, 10, ev["score_type"], centre=True)
        put(ws, i, 11, ev["check"]["outcome"] if ev["check"] else "Not tested")
        for column, letter in ((12, "S"), (13, "W"), (14, "A")):
            put(ws, i, column, sum(r["evaluation"] == letter
                                   for r in ev["results"]), centre=True)

    # --- Scores: one row per accepted entry ---
    ws = add_sheet(book, "Scores", "Participant scores - Round " + round_name,
                   info, [("Lab", 8), ("Measurand", 11), ("Unit", 9),
                          ("Result", 12), ("Assigned value", 12),
                          ("Score", 10), ("Evaluation", 11), ("Notes", 10)])
    i = FIRST_ROW
    for ev in evaluated:
        m, d = ev["m"], ev["m"]["D"]
        for r in ev["results"]:
            put(ws, i, 1, r["lab"], centre=True)
            put(ws, i, 2, m["code"])
            put(ws, i, 3, m["unit"])
            if r["x"] is None:
                put(ws, i, 4, BELOW_TEXT, centre=True)
            else:
                put(ws, i, 4, r["x"], d + 1)
            put(ws, i, 5, ev["stats"]["xpt"], d + 1)
            if r["score"] is None:
                put(ws, i, 6, "NS", centre=True)
            else:
                put(ws, i, 6, r["score"], 2)
            put(ws, i, 7, r["evaluation"], centre=True)
            put(ws, i, 8, " ".join(r["codes"]) or None, centre=True)
            i += 1

    # --- Homogeneity: one row per measurand marked Y ---
    ws = add_sheet(book, "Homogeneity", "Homogeneity check - Round " + round_name,
                   info, [("Measurand", 11), ("Unit", 9), ("Bags", 7),
                          ("Mean", 12), ("sw", 10), ("ss", 10),
                          ("0.3 σpt", 10), ("Expanded limit", 12),
                          ("Outcome", 16)])
    i = FIRST_ROW
    for ev in evaluated:
        m, c = ev["m"], ev["check"]
        if c is None:
            continue
        put(ws, i, 1, m["code"])
        put(ws, i, 2, m["unit"])
        put(ws, i, 3, c["g"], centre=True)
        for column, key in ((4, "mean"), (5, "sw"), (6, "ss"), (7, "limit"),
                            (8, "expanded")):
            put(ws, i, column, c[key], m["D"] + 2)
        put(ws, i, 9, c["outcome"], centre=True)
        i += 1

    # --- Exceptions: one row per entry and code (section 9) ---
    ws = add_sheet(book, "Exceptions",
                   "Entries handled as exceptions - Round " + round_name,
                   info, [("Lab", 8), ("Measurand", 11), ("As reported", 26),
                          ("Code", 7), ("Action", 70)])
    order = [ev["m"]["code"] for ev in evaluated]
    exceptions = sorted(exceptions, key=lambda e: (
        order.index(e["measurand"]), e["lab"], e["submitted"], e["line"],
        CODE_ORDER.index(e["code"])))
    for i, e in enumerate(exceptions, start=FIRST_ROW):
        put(ws, i, 1, e["lab"], centre=True)
        put(ws, i, 2, e["measurand"])
        put(ws, i, 3, e["reported"])
        put(ws, i, 4, e["code"], centre=True)
        put(ws, i, 5, e["action"])
    save(path, lambda: book.save(path))


# ===========================================================================
# Mail merge file (merge_fields.txt)
# ===========================================================================

def write_merge(path, round_name, evaluated):
    """Write <round>_merge.csv: one row per lab, five fields per measurand."""
    labs = sorted({r["lab"] for ev in evaluated for r in ev["results"]})
    columns = ["LAB", "ROUND"]
    for ev in evaluated:
        columns += [ev["m"]["code"] + suffix
                    for suffix in ("_X", "_XPT", "_Z", "_EV", "_NOTE")]
    columns += ["SCORED", "WARN", "ACTION"]

    rows = []
    for lab in labs:
        row = ["%03d" % lab, round_name]
        evaluations = []
        for ev in evaluated:
            d = ev["m"]["D"]
            xpt = fixed(ev["stats"]["xpt"], d + 1)
            mine = [r for r in ev["results"] if r["lab"] == lab]
            if not mine:                    # not reported: only _XPT is filled
                row += ["", xpt, "", "", ""]
                continue
            r = mine[0]
            row += [BELOW_TEXT if r["x"] is None else fixed(r["x"], d + 1), xpt,
                    "NS" if r["score"] is None else fixed(r["score"], 2),
                    r["evaluation"], " ".join(r["codes"])]
            evaluations.append(r["evaluation"])
        row += [sum(e != "NS" for e in evaluations), evaluations.count("W"),
                evaluations.count("A")]
        rows.append(row)

    def write():
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([columns] + rows)
    save(path, write)
    return len(rows)


def save(path, write):
    """Run write(); explain what to do if the file cannot be written."""
    try:
        write()
    except OSError as error:
        raise StopRun("Cannot write %s (%s). Run again, so that both output "
                      "files are from the same run." % (path, error.strerror))


def check_not_open(paths):
    """Excel and Word lock a file while it is open. Find out before writing."""
    for path in paths:
        if os.path.exists(path):
            try:
                with open(path, "r+b"):
                    pass
            except OSError:
                raise StopRun("Cannot replace %s. Close it in Excel or Word and "
                              "run again.\nNothing was written." % path)


# ===========================================================================
# Running a round
# ===========================================================================

def evaluate_round(scheme, accepted, bags, exceptions):
    """Sections 4 to 8. One dictionary per measurand, in scheme table order."""
    # Section 4 for every entry first, so that all problems are found in one go.
    results = {m["code"]: [] for m in scheme}
    for m in scheme:
        for (code, _), entry in sorted(accepted.items()):      # ascending labs
            if code == m["code"]:
                result = evaluate_entry(entry, m, exceptions)
                if result is not None:
                    results[code].append(result)
    stop_if_problems()

    evaluated = []
    for m in scheme:
        mine = results[m["code"]]
        stats = assigned_value(m, mine, exceptions)
        check = None
        if m["homogeneity"]:
            check = homogeneity_check(bags[m["code"]], stats["sigma"])
            if check["outcome"] == "Fail":
                NOTES.append("%s: homogeneity check failed; ss is included in "
                             "the score" % m["code"])
        score_type = score_results(stats, check, mine)
        evaluated.append({"m": m, "stats": stats, "check": check,
                          "results": mine, "score_type": score_type})
    return evaluated


def run(args):
    round_name = args.round.strip().upper()
    if re.match(r"^\d+-\d+$", round_name):          # "26-1" is enough
        round_name = "WF-" + round_name
    if not re.match(r"^WF-\d+-\d+$", round_name):
        raise StopRun("'%s' is not a round number like WF-26-1." % args.round)
    issued = args.issued or datetime.date.today().isoformat()
    try:
        datetime.datetime.strptime(issued, "%Y-%m-%d")
    except ValueError:
        raise StopRun("--issued must look like 2026-02-20, not '%s'." % issued)
    out = args.out or args.folder
    if not os.path.isdir(out):
        raise StopRun("Output folder not found: %s" % os.path.abspath(out))

    def in_folder(name):
        return os.path.join(args.folder, name)

    # Read the three files
    scheme = read_scheme(in_folder("WF_scheme_table.csv"))
    results_name = round_name + "_results.csv"
    header, rows = read_csv_file(in_folder(results_name), RESULTS_COLUMNS)
    check_round(header, rows, round_name, results_name)
    closes = re.search(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}",
                       header_value(header, "Closes"))
    if not closes:
        raise StopRun("%s: no closing time in the header (a line like "
                      "'# Closes: 2026-02-13 17:00 CT')." % results_name)
    closing = datetime.datetime.strptime(closes.group(), TIME_FORMAT)
    material = header_value(header, "Material")
    if not material:
        NOTES.append("%s: no '# Material:' line in the header" % results_name)
    bags = {}
    if any(m["homogeneity"] for m in scheme):
        homogeneity_name = round_name + "_homogeneity.csv"
        h_header, h_rows = read_csv_file(in_folder(homogeneity_name),
                                         HOMOGENEITY_COLUMNS)
        check_round(h_header, h_rows, round_name, homogeneity_name)
        bags = read_homogeneity(h_rows, scheme)

    # Evaluate. The list of problems is complete before anything is written.
    exceptions = []
    accepted, counts = select_entries(rows, scheme, closing, exceptions)
    evaluated = evaluate_round(scheme, accepted, bags, exceptions)

    # Write the two files
    workbook_path = os.path.join(out, round_name + "_results.xlsx")
    merge_path = os.path.join(out, round_name + "_merge.csv")
    check_not_open([workbook_path, merge_path])
    write_workbook(workbook_path, round_name, material, issued, evaluated,
                   exceptions)
    labs = write_merge(merge_path, round_name, evaluated)

    # Report on the screen
    print("Round %s, closed %s, issue date %s" % (round_name, closes.group(),
                                                  issued))
    print("%(entries)d entries in the export: %(accepted)d accepted, %(late)d "
          "late, %(replaced)d replaced, %(blank)d blank (not reported)" % counts)
    print("%d labs, %d lines on the Exceptions sheet" % (labs, len(exceptions)))
    for note in NOTES:
        print("Note: " + note)
    print("Written: %s" % workbook_path)
    print("Written: %s" % merge_path)


def main():
    parser = argparse.ArgumentParser(
        description="Score one round of the WF scheme according to SP-07.")
    parser.add_argument("round", help="round number, e.g. WF-26-1")
    parser.add_argument("--issued", metavar="YYYY-MM-DD",
                        help="issue date on the sheets (default: today)")
    parser.add_argument("--folder", default=".",
                        help="folder with the input files (default: this one)")
    parser.add_argument("--out", help="folder for the output files "
                                      "(default: same as the input files)")
    if hasattr(sys.stdout, "reconfigure"):  # odd characters in a lab's entry
        sys.stdout.reconfigure(errors="replace")    # must not stop the messages
    try:
        run(parser.parse_args())
    except StopRun as reason:
        print("STOPPED. %s" % reason)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
