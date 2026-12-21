# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## icp\_da07.py

[Open the file](output/icp_da07.py) · Python code, 28 KB

```
#!/usr/bin/env python3
r"""
DCICP 1.0 - IC25 / IC50 by linear interpolation, SOP DA-07 Rev. 5
Duck Creek Aquatic Toxicology. Replaces LININT 2.1.

HOW TO RUN
----------
Needs Python 3.6 or later and nothing else (no packages to install).
Open a command prompt in the folder that holds this file. If Windows does not
know the word python, type py instead.

  Monthly results:
      python icp_da07.py C:\exports\2026-08

      The folder must hold tests.csv, cdubia_repro.csv and fathead_growth.csv.
      Two files are written to the same folder:
        AUG26_LIMS_import.csv   layout PE-2, ready to import
        AUG26_ICp_detail.txt    one printout per test, for the file
      The name comes from BATCH in tests.csv. CHECK tests are never reported.
      If the export holds more than one month, the program stops and asks:
      add  --batch AUG26  to say which one you want.

  Section 7 comparison against old printouts:
      python icp_da07.py C:\exports\2026-07 --check old_program_printouts.txt

      Runs the CHECK tests and writes CHECK_section7_comparison.csv.

  Options:
      --batch NAME   batch to run
      --out FOLDER   write the files somewhere else
      --seed N       random seed (default 26418). It is recorded in the output.

Put quotes around any folder name with a space in it. Read the last lines on
the screen before importing: a test that cannot be calculated is named there
and is left out of the import file.

READINGS OF THE SOP BUILT INTO THE PROGRAM
------------------------------------------
- Every test starts its own random sequence from the seed, so its limits do not
  depend on the other tests in the run or on the order of rows in the export.
- An estimate exactly at the lowest or highest concentration is reported "=".
- Acceptability limits are tested on unrounded values. Exactly 80% passes.
- A male found dead (STATUS M with a DEATH_DAY) counts as a control death.
- A control chamber whose pan was lost still counts toward control survival if
  its N_SURV was recorded. It has no weight, so it is not in the weight check.
- A concentration with no usable replicate is left out, with a warning.
"""

import argparse
import csv
import datetime
import os
import random
import re
import statistics
import sys
from fractions import Fraction

PROG_NAME = "DCICP"
PROG_VERSION = "1.0"
PROG_VER = PROG_NAME + " " + PROG_VERSION
SOP = "SOP DA-07 Rev. 5"

N_BOOT = 1000               # section 4
RANK_LOW, RANK_HIGH = 25, 975
DEFAULT_SEED = 26418
CHECK_BATCH = "CHECK"

TESTS_FILE = "tests.csv"
DATA_FILES = {"CD": "cdubia_repro.csv", "PP": "fathead_growth.csv"}
ENDPOINTS = {"CD": "REPRO", "PP": "BIOMASS"}
DAYS = ["D%d" % i for i in range(1, 9)]

NEEDED = {
    TESTS_FILE: ["TEST_ID", "BATCH", "SPECIES", "MATERIAL", "UNITS", "DIL_WATER"],
    "cdubia_repro.csv": ["TEST_ID", "CONC", "CTRL_WATER", "REP"] + DAYS
                        + ["BROODS", "STATUS", "DEATH_DAY"],
    "fathead_growth.csv": ["TEST_ID", "CONC", "CTRL_WATER", "REP", "N_START",
                           "N_SURV", "PAN_TARE_MG", "PAN_GROSS_MG", "STATUS"],
}

LIMS_COLUMNS = [
    "TEST_ID", "SPECIES", "ENDPOINT", "UNITS", "CTRL_MEAN", "SMOOTHED",
    "IC25_Q", "IC25", "IC25_LCL_Q", "IC25_LCL", "IC25_UCL_Q", "IC25_UCL",
    "IC50_Q", "IC50", "IC50_LCL_Q", "IC50_LCL", "IC50_UCL_Q", "IC50_UCL",
    "TUC_Q", "TUC", "TAC", "TAC_REASON", "N_BOOT", "SEED", "PROG_VER"]


class CannotRun(Exception):
    """The whole run has to stop."""


class BadTest(Exception):
    """One test cannot be calculated. The others go on."""


# ---------------------------------------------------------------- numbers
# Responses, means and estimates are exact fractions, so a tie (a mean exactly
# on the 25% line, a control survival of exactly 80%) is never decided by
# floating point error.

def fixed(x, places):
    """Text of x >= 0 with that many decimals, halves rounded up."""
    units = int(Fraction(x) * 10 ** places + Fraction(1, 2))
    if places == 0:
        return str(units)
    whole, part = divmod(units, 10 ** places)
    return "%d.%0*d" % (whole, places, part)


def three_figures(x):
    """Text of x to 3 significant figures, without exponent."""
    x = Fraction(x)
    if x == 0:
        return "0"
    e = 0
    while x >= Fraction(10) ** (e + 1):
        e += 1
    while x < Fraction(10) ** e:
        e -= 1
    n = int(x / Fraction(10) ** (e - 2) + Fraction(1, 2))
    if n == 1000:
        n, e = 100, e + 1
    return fixed(n * Fraction(10) ** (e - 2), max(0, 2 - e))


def plain(x):
    """A tested concentration, as short as it can be written: 6.25, 100."""
    return "%.10g" % float(x)


# ---------------------------------------------------------------- reading

def read_csv(folder, name):
    path = os.path.join(folder, name)
    if not os.path.isfile(path):
        raise CannotRun("%s not found in %s" % (name, folder))
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.reader(f)
        header = [h.strip().upper() for h in next(reader, [])]
        missing = [c for c in NEEDED[name] if c not in header]
        if missing:
            raise CannotRun("%s has no column %s" % (name, ", ".join(missing)))
        rows = []
        for cells in reader:
            if not any(c.strip() for c in cells):
                continue
            row = dict.fromkeys(header, "")
            row.update(zip(header, (c.strip() for c in cells)))
            row["_WHERE"] = "%s line %d" % (name, reader.line_num)
            rows.append(row)
    return rows


def number(row, col, whole=False):
    text = row[col]
    try:
        value = Fraction(text)
    except (ValueError, ZeroDivisionError):
        raise BadTest("%s: %s is '%s', expected a number" % (row["_WHERE"], col, text))
    if value < 0 or (whole and value.denominator != 1):
        raise BadTest("%s: %s is '%s', not possible" % (row["_WHERE"], col, text))
    return value


def rep_order(row):
    rep = row["REP"].upper()
    return (0, int(rep), "") if rep.isdigit() else (1, 0, rep)


# ------------------------------------------------- section 2: responses

def cd_response(row, warn):
    """Total live young, or None for a male or a lost cup."""
    if row["STATUS"] not in ("A", "D", "M", "L"):
        raise BadTest("%s: STATUS '%s' is not A, D, M or L" % (row["_WHERE"], row["STATUS"]))
    young = sum(number(row, d, whole=True) for d in DAYS if row[d] != "")
    if row["STATUS"] == "M" and young > 0:
        warn("%s: marked male but has young counted. Left out as a male." % row["_WHERE"])
    if row["STATUS"] == "A" and row["DEATH_DAY"] != "":
        warn("%s: STATUS A but DEATH_DAY is filled in. Used as alive." % row["_WHERE"])
    if row["STATUS"] == "A" and all(row[d] == "" for d in DAYS):
        raise BadTest("%s: adult alive but no counts entered" % row["_WHERE"])
    return None if row["STATUS"] in ("M", "L") else Fraction(young)


def pp_response(row, warn):
    """Dry weight per fish loaded (mg), or None for a lost chamber."""
    if row["STATUS"] not in ("A", "L"):
        raise BadTest("%s: STATUS '%s' is not A or L" % (row["_WHERE"], row["STATUS"]))
    if row["STATUS"] == "L":
        return None
    start = number(row, "N_START", whole=True)
    alive = number(row, "N_SURV", whole=True)
    if start == 0:
        raise BadTest("%s: N_START is 0" % row["_WHERE"])
    if alive > start:
        raise BadTest("%s: more survivors than fish loaded" % row["_WHERE"])
    if alive == 0:
        return Fraction(0)
    if row["PAN_TARE_MG"] == "" or row["PAN_GROSS_MG"] == "":
        raise BadTest("%s: survivors but a pan weight is blank, and the chamber "
                      "is not marked L" % row["_WHERE"])
    net = number(row, "PAN_GROSS_MG") - number(row, "PAN_TARE_MG")
    if net < 0:
        raise BadTest("%s: pan + fish weighs less than the pan" % row["_WHERE"])
    return net / start


# --------------------------------------- section 3: smoothing and estimate

def smooth(sums, counts):
    """Pool adjacent means that increase. Gives a (sum, count) pair for each
    concentration; sum/count is the smoothed mean, weighted by replicates."""
    blocks = []
    for s, n in zip(sums, counts):
        blocks.append([s, n, 1])
        while len(blocks) > 1 and \
                blocks[-1][0] * blocks[-2][1] > blocks[-2][0] * blocks[-1][1]:
            s2, n2, k2 = blocks.pop()
            blocks[-1][0] += s2
            blocks[-1][1] += n2
            blocks[-1][2] += k2
    return [(s, n) for s, n, k in blocks for _ in range(k)]


def estimate(concs, smoothed, p):
    """ICp, or None if a p percent reduction is never reached."""
    s0, n0 = smoothed[0]
    if s0 == 0:
        return None
    for j in range(1, len(concs)):
        s, n = smoothed[j]
        if s * n0 * 100 <= s0 * (100 - p) * n:          # at or below the target
            target = Fraction(s0 * (100 - p), n0 * 100)
            above = Fraction(*smoothed[j - 1])
            here = Fraction(s, n)
            return concs[j - 1] + (above - target) / (above - here) \
                * (concs[j] - concs[j - 1])
    return None


# ------------------------------------------------- section 4: bootstrap

def bootstrap(concs, groups, seed):
    """{p: the N_BOOT estimates in order, 'not reached' ranked last}"""
    rng = random.Random(seed)
    draw = rng.random       # same sequence for a seed in every Python version
    counts = [len(g) for g in groups]
    found = {25: [], 50: []}
    for _ in range(N_BOOT):
        sums = [sum([g[int(draw() * n)] for _ in range(n)])
                for g, n in zip(groups, counts)]
        smoothed = smooth(sums, counts)
        for p in found:
            found[p].append(estimate(concs, smoothed, p))
    for p in found:
        found[p].sort(key=lambda e: (e is None, e if e is not None else 0))
    return found


# ------------------------------------------------- section 5: qualifiers

def qualify(est, concs):
    """(qualifier, value). Value is the tested concentration for < and >."""
    if est is None:
        return ">", concs[-1]
    if est < concs[1]:
        return "<", concs[1]
    return "=", est


# ------------------------------------------------- section 6: acceptability

def acceptability(species, control):
    """List of (criterion, value text, limit text, passed)."""
    out = []

    def add(name, value, limit, places, unit):
        if value is None:
            out.append((name, "none to measure", "%s%s or more" % (plain(limit), unit), False))
        else:
            out.append((name, fixed(value, places) + unit,
                        "%s%s or more" % (plain(limit), unit), value >= limit))

    if species == "CD":
        cups = [r for r in control if r["STATUS"] != "L"]
        dead = [r for r in cups if r["STATUS"] == "D"
                or (r["STATUS"] == "M" and r["DEATH_DAY"] != "")]
        females = [r for r in cups if r["STATUS"] == "A"]
        n = len(females)
        add("Control adult survival",
            Fraction(100 * (len(cups) - len(dead)), len(cups)) if cups else None,
            Fraction(80), 1, "%")
        add("Mean young per surviving control female",
            sum(r["_RESP"] for r in females) / n if n else None, Fraction(15), 2, "")
        add("Surviving control females with 3 or more broods",
            Fraction(100 * sum(number(r, "BROODS", True) >= 3 for r in females), n)
            if n else None, Fraction(60), 1, "%")
    else:
        counted = [r for r in control if r["STATUS"] != "L" or r["N_SURV"] != ""]
        start = sum(number(r, "N_START", True) for r in counted)
        alive = sum(number(r, "N_SURV", True) for r in counted)
        per_fish = [r["_RESP"] * number(r, "N_START") / number(r, "N_SURV")
                    for r in control if r["_RESP"] is not None and number(r, "N_SURV") > 0]
        add("Control survival", Fraction(100 * alive, start) if start else None,
            Fraction(80), 1, "%")
        add("Control dry weight per surviving fish",
            sum(per_fish) / len(per_fish) if per_fish else None,
            Fraction(1, 4), 3, " mg")
    return out


# ------------------------------------------------- one test, start to finish

def calculate(test, data_rows, seed):
    """Everything there is to report about one test, as a dict."""
    warnings, left_out = [], []
    species = test["SPECIES"].upper()
    if species not in DATA_FILES:
        raise BadTest("SPECIES '%s' is not CD or PP" % test["SPECIES"])
    if test["MATERIAL"].upper() not in ("EFF", "REF"):
        raise BadTest("MATERIAL '%s' is not EFF or REF" % test["MATERIAL"])
    if not data_rows:
        raise BadTest("no rows in %s" % DATA_FILES[species])
    water = test["DIL_WATER"].upper()

    by_conc, control, other, seen = {}, [], {}, set()
    for row in data_rows:
        row = dict(row)
        row["STATUS"] = row["STATUS"].upper()
        conc = number(row, "CONC")
        ctrl_water = row["CTRL_WATER"].upper() if conc == 0 else ""
        key = (conc, ctrl_water, row["REP"].upper())
        if key in seen:
            raise BadTest("%s: CONC %s rep %s is in the file twice"
                          % (row["_WHERE"], plain(conc), row["REP"]))
        seen.add(key)
        if conc == 0 and ctrl_water == "":
            raise BadTest("%s: control row with no CTRL_WATER" % row["_WHERE"])
        if conc == 0 and ctrl_water != water:           # second control, not used
            other[ctrl_water] = other.get(ctrl_water, 0) + 1
            continue
        row["_RESP"] = (cd_response if species == "CD" else pp_response)(row, warnings.append)
        if conc == 0:
            control.append(row)
        by_conc.setdefault(conc, []).append(row)
        if row["_RESP"] is None:
            left_out.append("%s rep %s (%s)" % (
                plain(conc), row["REP"], "male" if row["STATUS"] == "M" else "lost"))

    if not control:
        raise BadTest("no %s control in the data, and DIL_WATER is %s" % (water, water))

    concs, groups = [], []
    for conc in sorted(by_conc):
        values = [r["_RESP"] for r in sorted(by_conc[conc], key=rep_order)
                  if r["_RESP"] is not None]
        if values:
            concs.append(conc)
            groups.append(values)
        elif conc == 0:
            raise BadTest("no usable control replicate")
        else:
            warnings.append("CONC %s has no usable replicate and is not in the "
                            "calculation" % plain(conc))
    if len(concs) < 2:
        raise BadTest("no concentration other than the control")
    if sum(groups[0]) == 0:
        raise BadTest("control response is zero, so there is no reduction to estimate")

    # Put every response on one common denominator and work in whole numbers.
    scale = 1
    for v in (v for g in groups for v in g):
        scale *= (v * scale).denominator
    whole = [[int(v * scale) for v in g] for g in groups]
    counts = [len(g) for g in whole]
    smoothed = smooth([sum(g) for g in whole], counts)
    boot = bootstrap(concs, whole, seed)

    res = {
        "test": test, "id": test["TEST_ID"], "species": species,
        "ref": test["MATERIAL"].upper() == "REF", "water": water, "other": other,
        "concs": concs, "counts": counts,
        "means": [sum(g) / len(g) for g in groups],
        "sds": [statistics.stdev([float(v) for v in g]) if len(g) > 1 else None
                for g in groups],
        "smoothed": [Fraction(s, n) / scale for s, n in smoothed],
        "seed": seed, "warnings": warnings, "left_out": left_out,
        "tac": acceptability(species, control), "raw": {}, "ic": {}, "beyond": {}}
    for p in (25, 50):
        raw = (estimate(concs, smoothed, p), boot[p][RANK_LOW - 1], boot[p][RANK_HIGH - 1])
        res["raw"][p] = raw
        res["ic"][p] = [qualify(e, concs) for e in raw]
        res["beyond"][p] = sum(e is None for e in boot[p])
    return res


# ---------------------------------------------------------------- output

def lims_row(res):
    places = 1 if res["species"] == "CD" else 3
    row = [res["id"], res["species"], ENDPOINTS[res["species"]], res["test"]["UNITS"],
           fixed(res["means"][0], places),
           "Y" if res["smoothed"] != res["means"] else "N"]
    for p in (25, 50):
        for q, value in res["ic"][p]:
            row += [q, three_figures(value) if q == "=" else plain(value)]
    if res["ref"]:
        row += ["", ""]
    else:
        q, value = res["ic"][25][0]
        row += [{"=": "=", "<": ">", ">": "<"}[q], fixed(100 / value, 1)]
    missed = ["%s %s (limit %s)" % (name, value, limit)
              for name, value, limit, ok in res["tac"] if not ok]
    row += ["FAIL" if missed else "PASS", "; ".join(missed), N_BOOT, res["seed"], PROG_VER]
    return row


def detail_text(res):
    t, line = res["test"], "-" * 74
    where = " ".join(x for x in (t.get("CLIENT", ""), t.get("OUTFALL", "")) if x)
    out = ["=" * 74,
           "%s   LINEAR INTERPOLATION ESTIMATE (ICp)   %s" % (PROG_VER, SOP),
           "=" * 74,
           "Run date   : %s" % datetime.date.today().isoformat(),
           "Test ID    : %s" % res["id"],
           "Material   : %s (%s)" % (where, t["MATERIAL"]),
           "Test dates : %s to %s" % (t.get("START_DATE", ""), t.get("END_DATE", "")),
           "Endpoint   : %s" % ("Reproduction, young per female" if res["species"] == "CD"
                                else "Growth, dry biomass per original fish (mg)"),
           "Control    : %s, same as the dilution water%s" % (
               res["water"], "".join(". %s control (%d reps) not used" % o
                                     for o in sorted(res["other"].items()))),
           "Left out   : %s" % (", ".join(res["left_out"]) or "none"),
           "", "%12s %6s %12s %12s %12s" % (
               "Conc, " + t["UNITS"], "Reps", "Mean", "Std. dev.", "Smoothed"), line]
    for c, n, m, sd, s in zip(res["concs"], res["counts"], res["means"],
                              res["sds"], res["smoothed"]):
        out.append("%12s %6d %12s %12s %12s" % (
            plain(c), n, fixed(m, 4), "" if sd is None else "%.4f" % sd, fixed(s, 4)))
    out += [line, "Resamples: %d   Seed: %d" % (N_BOOT, res["seed"]), "",
            "%4s %12s %12s %12s   %s" % ("p", "ICp", "Lower 95%", "Upper 95%",
                                         "Resamples not reaching p")]
    notes = []
    for p in (25, 50):
        cells = []
        for name, (q, v), raw in zip(("IC%d" % p, "IC%d lower limit" % p, "IC%d upper limit" % p),
                                     res["ic"][p], res["raw"][p]):
            cells.append(fixed(v, 4) if q == "=" else q + " " + plain(v))
            if q == "<":
                notes.append("%s interpolates to %s, below the lowest concentration"
                             % (name, fixed(raw, 4)))
        out.append("%4d %12s %12s %12s   %d" % ((p,) + tuple(cells) + (res["beyond"][p],)))
    out += [""] + ["Note: " + n for n in notes] + ["Warning: " + w for w in res["warnings"]]
    out.append("Test acceptability: %s" % ("PASS" if all(x[3] for x in res["tac"]) else "FAIL"))
    for name, value, limit, ok in res["tac"]:
        out.append("  %-48s %-16s %-16s %s" % (name, value, limit, "pass" if ok else "FAIL"))
    return "\n".join(out) + "\n"


def write_file(path, write):
    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            write(f)
    except OSError as e:
        raise CannotRun("cannot write %s (%s). Is it open in Excel?" % (path, e.strerror))
    print("Wrote " + path)


# ------------------------------------------------- section 7: comparison

COMPARE_COLUMNS = ["TEST_ID", "RESULT", "CONC", "UNITS", "OLD_VALUE", "NEW_VALUE",
                   "DIFFERENCE", "ALLOWED", "PASS_FAIL", "OLD_PROGRAM", "NEW_PROGRAM",
                   "NEW_SEED", "RUN_DATE"]


def read_printouts(path):
    """{test ID: {"smoothed": {conc: text}, 25: [est, low, high], 50: [...]}}"""
    try:
        with open(path, encoding="utf-8-sig", errors="replace") as f:
            text = f.read()
    except OSError as e:
        raise CannotRun("cannot read %s (%s)" % (path, e.strerror))
    found, current = {}, None
    value = r"(>?\s*\d+\.?\d*)"
    for line in text.splitlines():
        m = re.match(r"\s*Test ID\s*:\s*(\S+)", line)
        if m:
            current = found.setdefault(m.group(1), {"smoothed": {}})
            continue
        if current is None:
            continue
        m = re.match(r"\s*\d+\s+\d+\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$", line)
        if m:
            current["smoothed"][Fraction(m.group(1))] = m.group(4)
            continue
        m = re.match(r"\s*(25|50)\s+" + r"\s+".join([value] * 3) + r"\s+\d+\s*$", line)
        if m:
            current[int(m.group(1))] = [" ".join(m.group(i).replace(">", "> ").split())
                                        for i in (2, 3, 4)]
    if not found:
        raise CannotRun("no printouts recognised in " + path)
    return found


def compare(res, old):
    rows, concs, units = [], res["concs"], res["test"]["UNITS"]

    def add(result, conc, old_text, new_text, diff, allowed, ok):
        rows.append([res["id"], result, conc, units, old_text, new_text, diff, allowed,
                     "PASS" if ok else "FAIL", "LININT 2.1", PROG_VER, res["seed"],
                     datetime.date.today().isoformat()])

    for conc in sorted(set(concs) | set(old["smoothed"])):
        o = old["smoothed"].get(conc)
        n = fixed(res["smoothed"][concs.index(conc)], 4) if conc in concs else None
        diff = None if None in (o, n) else Fraction(n) - Fraction(o)
        add("Smoothed mean", plain(conc), o or "not on file", n or "not calculated",
            "" if diff is None else "%.4f" % float(diff), "0.0001",
            diff is not None and abs(diff) <= Fraction(1, 10000))

    for p in (25, 50):
        names = ("IC%d" % p, "IC%d lower limit" % p, "IC%d upper limit" % p)
        for i, name in enumerate(names):
            q, v = res["ic"][p][i]
            new_text = fixed(v, 4) if q == "=" else q + " " + plain(v)
            allowed = "0.0001" if i == 0 else "10%"
            if p not in old:
                add(name, "", "not on file", new_text, "", allowed, False)
                continue
            o = old[p][i]
            if o.startswith(">"):
                oq, ov = ">", Fraction(o[1:].strip())
            else:                       # LININT did not flag "<": apply section 5
                oq, ov = qualify(Fraction(o), concs)
            old_text = o if oq == "=" else oq + " " + plain(ov)
            if oq == "<":
                old_text += " (printed %s)" % o
            if q != "=" or oq != "=":
                add(name, "", old_text, new_text, "", "same < or >", (q, v) == (oq, ov))
            elif i == 0:
                diff = Fraction(new_text) - ov
                add(name, "", old_text, new_text, "%.4f" % float(diff), allowed,
                    abs(diff) <= Fraction(1, 10000))
            else:
                diff = (v - ov) / ov
                add(name, "", old_text, new_text, "%.1f%%" % float(100 * diff), allowed,
                    abs(diff) <= Fraction(1, 10))
    return rows


# ---------------------------------------------------------------- running it

def choose_batch(tests, wanted):
    batches = []
    for t in tests:
        if t["BATCH"].upper() not in batches:
            batches.append(t["BATCH"].upper())
    if wanted:
        if wanted.upper() not in batches:
            raise CannotRun("no batch %s in %s. It has: %s"
                            % (wanted, TESTS_FILE, ", ".join(batches)))
        return wanted.upper()
    months = [b for b in batches if b != CHECK_BATCH]
    if len(months) == 1 and months[0]:
        return months[0]
    raise CannotRun("%s has %s to report (%s). Add --batch NAME to say which."
                    % (TESTS_FILE, "more than one batch" if months else "no batch",
                       ", ".join(b or "blank" for b in batches)))


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="icp_da07.py", formatter_class=argparse.RawDescriptionHelpFormatter,
        description=__doc__)
    ap.add_argument("folder", help="folder with the export files")
    ap.add_argument("--batch", help="batch to run, for example AUG26")
    ap.add_argument("--check", metavar="PRINTOUTS",
                    help="old printouts (.txt): do the section 7 comparison instead")
    ap.add_argument("--out", metavar="FOLDER", help="where to write (default: export folder)")
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED,
                    help="random seed, recorded in the output (default %(default)s)")
    ap.add_argument("--version", action="version", version=PROG_VER)
    args = ap.parse_args(argv)
    args.folder = args.folder.rstrip('"')      # Windows turns "C:\my folder\" into this
    if args.seed < 0:
        raise CannotRun("the seed must be 0 or a positive whole number")

    out = args.out or args.folder
    tests = read_csv(args.folder, TESTS_FILE)
    batch = choose_batch(tests, args.batch or (CHECK_BATCH if args.check else None))
    if not args.check and batch == CHECK_BATCH:
        raise CannotRun("CHECK tests are only run with --check, so old test numbers "
                        "never reach the import file")
    chosen = [t for t in tests if t["BATCH"].upper() == batch]
    ids = [t["TEST_ID"] for t in tests]
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        raise CannotRun("in %s more than once: %s" % (TESTS_FILE, ", ".join(repeated)))

    data, strays = {}, set()
    for species, name in DATA_FILES.items():
        if any(t["SPECIES"].upper() == species for t in chosen):
            for row in read_csv(args.folder, name):
                data.setdefault((species, row["TEST_ID"]), []).append(row)
                if row["TEST_ID"] not in ids:
                    strays.add(row["TEST_ID"])

    if args.check:
        path = args.check
        if not os.path.isfile(path):
            path = os.path.join(args.folder, args.check)
        old = read_printouts(path)

    print("%s   %s   batch %s, %d tests, seed %d" % (PROG_VER, SOP, batch, len(chosen), args.seed))
    if not os.path.isdir(out):
        os.makedirs(out)
    results, failed = [], []
    for t in chosen:
        try:
            res = calculate(t, data.get((t["SPECIES"].upper(), t["TEST_ID"]), []), args.seed)
        except BadTest as e:
            failed.append((t["TEST_ID"], str(e)))
            continue
        results.append(res)
        if not args.check:
            show = [q + " " + (three_figures(v) if q == "=" else plain(v))
                    for q, v in (res["ic"][25][0], res["ic"][50][0])]
            print("  %-12s IC25 %-8s IC50 %-8s %-4s TAC %s" % (
                (res["id"],) + tuple(show) + (t["UNITS"],
                 "PASS" if all(x[3] for x in res["tac"]) else "FAIL")))
        for w in res["warnings"]:
            print("  %-12s WARNING %s" % (res["id"], w))

    status = 0
    if args.check:
        rows = []
        for res in results:
            rows += compare(res, old.get(res["id"], {"smoothed": {}}))
        write_file(os.path.join(out, batch + "_section7_comparison.csv"),
                   lambda f: csv.writer(f).writerows([COMPARE_COLUMNS] + rows))
        bad = [r for r in rows if r[8] != "PASS"]
        for r in bad:
            print("  FAIL %s %s %s: old %s, new %s" % tuple(r[:3] + r[4:6]))
        not_run = sorted(set(old) - {r["id"] for r in results})
        for i in not_run:
            print("  NOT COMPARED %s: printout on file, no result calculated" % i)
        ok = not (bad or failed or not_run) and len(results) >= 5
        if len(results) < 5:
            print("  Section 7 needs at least five tests")
        print("%d of %d comparisons pass on %d tests. Section 7 criteria %s."
              % (len(rows) - len(bad), len(rows), len(results), "MET" if ok else "NOT MET"))
        status = 0 if ok else 1
    elif results:
        write_file(os.path.join(out, batch + "_LIMS_import.csv"),
                   lambda f: csv.writer(f).writerows([LIMS_COLUMNS] + [lims_row(r) for r in results]))
        write_file(os.path.join(out, batch + "_ICp_detail.txt"),
                   lambda f: f.write("\n\n".join(map(detail_text, results)).replace("\n", "\r\n")))
        print("%d of %d tests are in the import file." % (len(results), len(chosen)))

    if strays:
        print("WARNING data for tests that are not in %s: %s"
              % (TESTS_FILE, ", ".join(sorted(strays))))
    for test_id, why in failed:
        print("NOT CALCULATED %s: %s" % (test_id, why))
    return 1 if failed else status


if __name__ == "__main__":
    try:
        sys.exit(main())
    except CannotRun as e:
        print("STOPPED: %s" % e)
        sys.exit(2)
```

## JUL26\_ICp\_detail.txt

[Open the file](output/JUL26_ICp_detail.txt) · text, 21 KB

```
==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0699C
Material   : In-house reference toxicant NaCl (REF)
Test dates : 2026-07-07 to 2026-07-13
Endpoint   : Reproduction, young per female
Control    : LAB, same as the dilution water
Left out   : none

   Conc, g/L   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0     10      28.0000       3.4641      28.0000
        0.25     10      27.0000       7.4981      27.5000
         0.5     10      28.0000       3.8006      27.5000
           1     10      17.3000       7.1188      17.3000
         1.5     10      12.1000       2.3310      12.1000
           2     10       2.1000       1.9120       2.1000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25       0.8186       0.6825       1.0293   0
  50       1.3173       0.9625       1.4506   0

Test acceptability: PASS
  Control adult survival                           100.0%           80% or more      pass
  Mean young per surviving control female          28.00            15 or more       pass
  Surviving control females with 3 or more broods  100.0%           60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0699F
Material   : In-house reference toxicant NaCl (REF)
Test dates : 2026-07-07 to 2026-07-14
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : LAB, same as the dilution water
Left out   : none

   Conc, g/L   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.5210       0.0639       0.5287
         0.5      4       0.5323       0.0286       0.5287
           1      4       0.5328       0.0337       0.5287
           2      4       0.4615       0.0377       0.4615
           4      4       0.2495       0.0334       0.2495
           8      4       0.0000       0.0000       0.0000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25       2.6132       2.2261       2.8711   0
  50       3.8601       3.5834       4.2438   0

Test acceptability: PASS
  Control survival                                 97.5%            80% or more      pass
  Control dry weight per surviving fish            0.533 mg         0.25 mg or more  pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0702C
Material   : Village of Harlow Run WWTP 001 (EFF)
Test dates : 2026-07-07 to 2026-07-14
Endpoint   : Reproduction, young per female
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0     10      22.6000       6.3456      24.0000
        6.25     10      25.4000       7.4863      24.0000
        12.5     10      22.4000       7.3817      22.5000
          25     10      22.6000       5.4610      22.5000
          50     10      16.3000       5.3965      16.3000
         100     10       8.3000       3.9735       8.3000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      43.1452      25.8333      57.2917   0
  50      76.8750      54.4643      90.1890   1

Test acceptability: PASS
  Control adult survival                           90.0%            80% or more      pass
  Mean young per surviving control female          23.67            15 or more       pass
  Surviving control females with 3 or more broods  88.9%            60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0702F
Material   : Village of Harlow Run WWTP 001 (EFF)
Test dates : 2026-07-07 to 2026-07-14
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.5425       0.0404       0.5425
        6.25      4       0.5415       0.0064       0.5415
        12.5      4       0.5375       0.0406       0.5388
          25      4       0.5400       0.0088       0.5388
          50      4       0.5260       0.0295       0.5260
         100      4       0.4358       0.0400       0.4358
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25        > 100      93.4717        > 100   886
  50        > 100        > 100        > 100   1000

Test acceptability: PASS
  Control survival                                 97.5%            80% or more      pass
  Control dry weight per surviving fish            0.556 mg         0.25 mg or more  pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0705C
Material   : City of Millgrove WPCF 001 (EFF)
Test dates : 2026-07-07 to 2026-07-14
Endpoint   : Reproduction, young per female
Control    : RW, same as the dilution water. LAB control (10 reps) not used
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0     10      21.2000       7.9274      23.2000
          20     10      23.7000       6.3430      23.2000
          40     10      24.7000       6.5668      23.2000
          60     10      20.4000       8.0581      20.4000
          80     10      15.6000       5.8727      15.6000
         100     10      11.7000       3.5292      11.7000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      72.5000      54.2442      85.7246   0
  50        > 100      85.9375        > 100   525

Test acceptability: PASS
  Control adult survival                           90.0%            80% or more      pass
  Mean young per surviving control female          22.56            15 or more       pass
  Surviving control females with 3 or more broods  66.7%            60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0705F
Material   : City of Millgrove WPCF 001 (EFF)
Test dates : 2026-07-07 to 2026-07-14
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : RW, same as the dilution water. LAB control (4 reps) not used
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.5018       0.0356       0.5114
          20      4       0.5085       0.0201       0.5114
          40      4       0.4923       0.0539       0.5114
          60      4       0.5430       0.0452       0.5114
          80      4       0.4938       0.0545       0.5078
         100      4       0.5218       0.0355       0.5078
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25        > 100        > 100        > 100   1000
  50        > 100        > 100        > 100   1000

Test acceptability: PASS
  Control survival                                 95.0%            80% or more      pass
  Control dry weight per surviving fish            0.528 mg         0.25 mg or more  pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0711C
Material   : Dunmore Plating Co. 003 (EFF)
Test dates : 2026-07-14 to 2026-07-21
Endpoint   : Reproduction, young per female
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0     10      24.6000       6.8670      24.6000
        6.25     10      12.2000       2.6162      12.2000
        12.5     10       6.5000       3.2059       6.5000
          25     10       5.4000       4.5753       5.4000
          50     10       2.0000       2.6667       2.0000
         100     10       0.0000       0.0000       0.0000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25       < 6.25       < 6.25       < 6.25   0
  50       < 6.25       < 6.25       9.0625   0

Note: IC25 interpolates to 3.0998, below the lowest concentration
Note: IC25 lower limit interpolates to 2.6478, below the lowest concentration
Note: IC25 upper limit interpolates to 4.1667, below the lowest concentration
Note: IC50 interpolates to 6.1996, below the lowest concentration
Note: IC50 lower limit interpolates to 5.2957, below the lowest concentration
Test acceptability: PASS
  Control adult survival                           90.0%            80% or more      pass
  Mean young per surviving control female          26.11            15 or more       pass
  Surviving control females with 3 or more broods  88.9%            60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0711F
Material   : Dunmore Plating Co. 003 (EFF)
Test dates : 2026-07-14 to 2026-07-21
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.4658       0.0581       0.4658
        6.25      4       0.4433       0.0414       0.4433
        12.5      4       0.4233       0.0230       0.4233
          25      4       0.2435       0.0507       0.2435
          50      4       0.0675       0.0453       0.0675
         100      4       0.0000       0.0000       0.0000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      17.6417      14.9856      20.1538   0
  50      26.5092      22.6805      31.5607   0

Test acceptability: PASS
  Control survival                                 95.0%            80% or more      pass
  Control dry weight per surviving fish            0.489 mg         0.25 mg or more  pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0714C
Material   : Tri-Creek Regional Sewer District 002 (EFF)
Test dates : 2026-07-14 to 2026-07-21
Endpoint   : Reproduction, young per female
Control    : LAB, same as the dilution water
Left out   : 0 rep 2 (male), 6.25 rep 9 (male), 50 rep 6 (lost)

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      9      25.1111       3.6553      28.0000
        6.25      9      28.1111       4.9103      28.0000
        12.5     10      30.5000       3.5355      28.0000
          25     10      26.2000       7.7717      26.2000
          50      9      20.4444       5.2705      20.4444
         100     10      18.1000       3.5418      18.1000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      47.5869      36.0595      80.1232   2
  50        > 100        > 100        > 100   999

Test acceptability: PASS
  Control adult survival                           100.0%           80% or more      pass
  Mean young per surviving control female          25.11            15 or more       pass
  Surviving control females with 3 or more broods  100.0%           60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0714F
Material   : Tri-Creek Regional Sewer District 002 (EFF)
Test dates : 2026-07-14 to 2026-07-21
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.4599       0.0541       0.5114
        6.25      4       0.5518       0.0291       0.5114
        12.5      4       0.4818       0.0517       0.5114
          25      4       0.5520       0.0158       0.5114
          50      4       0.4276       0.0440       0.4276
         100      4       0.2683       0.0295       0.2683
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      63.8253      53.2775      72.6472   0
  50        > 100      95.3336        > 100   793

Test acceptability: PASS
  Control survival                                 94.9%            80% or more      pass
  Control dry weight per surviving fish            0.485 mg         0.25 mg or more  pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0720C
Material   : Ballard Street Foods 001 (EFF)
Test dates : 2026-07-21 to 2026-07-27
Endpoint   : Reproduction, young per female
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0     10      12.4000       5.7774      12.4000
        6.25     10      10.9000       2.7669      11.5000
        12.5     10      12.1000       4.6056      11.5000
          25     10      11.3000       3.3015      11.3000
          50     10       9.3000       1.7029       9.3000
         100     10       5.1000       2.5144       5.1000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      50.0000       < 6.25      68.2692   0
  50      86.9048      62.5000        > 100   104

Note: IC25 lower limit interpolates to 5.3472, below the lowest concentration
Test acceptability: FAIL
  Control adult survival                           80.0%            80% or more      pass
  Mean young per surviving control female          13.75            15 or more       FAIL
  Surviving control females with 3 or more broods  75.0%            60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0720F
Material   : Ballard Street Foods 001 (EFF)
Test dates : 2026-07-21 to 2026-07-28
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.5725       0.0390       0.5725
        6.25      4       0.5133       0.0332       0.5308
        12.5      4       0.5483       0.0386       0.5308
          25      4       0.4698       0.0408       0.4698
          50      4       0.2965       0.0301       0.2965
         100      4       0.1313       0.0357       0.1313
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25      30.8261      24.7615      35.8627   0
  50      53.1014      47.7831      62.1454   0

Test acceptability: PASS
  Control survival                                 100.0%           80% or more      pass
  Control dry weight per surviving fish            0.573 mg         0.25 mg or more  pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0723C
Material   : Orchard Fork Utilities 001 (EFF)
Test dates : 2026-07-21 to 2026-07-27
Endpoint   : Reproduction, young per female
Control    : LAB, same as the dilution water
Left out   : none

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0     10      30.3000       5.1651      30.3000
        6.25     10      26.5000       4.6248      28.2333
        12.5     10      27.4000       5.6999      28.2333
          25     10      30.8000       6.5286      28.2333
          50     10      27.1000       6.7569      27.1000
         100     10      25.2000       7.9134      25.2000
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25        > 100      66.5000        > 100   821
  50        > 100        > 100        > 100   1000

Test acceptability: PASS
  Control adult survival                           100.0%           80% or more      pass
  Mean young per surviving control female          30.30            15 or more       pass
  Surviving control females with 3 or more broods  90.0%            60% or more      pass


==========================================================================
DCICP 1.0   LINEAR INTERPOLATION ESTIMATE (ICp)   SOP DA-07 Rev. 5
==========================================================================
Run date   : 2026-12-11
Test ID    : DC26-0723F
Material   : Orchard Fork Utilities 001 (EFF)
Test dates : 2026-07-21 to 2026-07-28
Endpoint   : Growth, dry biomass per original fish (mg)
Control    : LAB, same as the dilution water
Left out   : 12.5 rep D (lost)

     Conc, %   Reps         Mean    Std. dev.     Smoothed
--------------------------------------------------------------------------
           0      4       0.6403       0.0323       0.6403
        6.25      4       0.6310       0.0467       0.6310
        12.5      3       0.5710       0.0766       0.6010
          25      4       0.6235       0.0710       0.6010
          50      4       0.5700       0.0295       0.5700
         100      4       0.5223       0.0592       0.5223
--------------------------------------------------------------------------
Resamples: 1000   Seed: 26418

   p          ICp    Lower 95%    Upper 95%   Resamples not reaching p
  25        > 100      91.3283        > 100   922
  50        > 100        > 100        > 100   1000

Test acceptability: PASS
  Control survival                                 100.0%           80% or more      pass
  Control dry weight per surviving fish            0.640 mg         0.25 mg or more  pass
```

## JUL26\_LIMS\_import.csv

[Open the file](output/JUL26_LIMS_import.csv) · CSV table, 2 KB

| TEST\_ID | SPECIES | ENDPOINT | UNITS | CTRL\_MEAN | SMOOTHED | IC25\_Q | IC25 | IC25\_LCL\_Q | IC25\_LCL | IC25\_UCL\_Q | IC25\_UCL | IC50\_Q | IC50 | IC50\_LCL\_Q | IC50\_LCL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DC26-0699C | CD | REPRO | g/L | 28.0 | Y | = | 0.819 | = | 0.683 | = | 1.03 | = | 1.32 | = | 0.962 |
| DC26-0699F | PP | BIOMASS | g/L | 0.521 | Y | = | 2.61 | = | 2.23 | = | 2.87 | = | 3.86 | = | 3.58 |
| DC26-0702C | CD | REPRO | % | 22.6 | Y | = | 43.1 | = | 25.8 | = | 57.3 | = | 76.9 | = | 54.5 |
| DC26-0702F | PP | BIOMASS | % | 0.543 | Y | &gt; | 100 | = | 93.5 | &gt; | 100 | &gt; | 100 | &gt; | 100 |
| DC26-0705C | CD | REPRO | % | 21.2 | Y | = | 72.5 | = | 54.2 | = | 85.7 | &gt; | 100 | = | 85.9 |
| DC26-0705F | PP | BIOMASS | % | 0.502 | Y | &gt; | 100 | &gt; | 100 | &gt; | 100 | &gt; | 100 | &gt; | 100 |
| DC26-0711C | CD | REPRO | % | 24.6 | N | &lt; | 6.25 | &lt; | 6.25 | &lt; | 6.25 | &lt; | 6.25 | &lt; | 6.25 |
| DC26-0711F | PP | BIOMASS | % | 0.466 | N | = | 17.6 | = | 15.0 | = | 20.2 | = | 26.5 | = | 22.7 |
| DC26-0714C | CD | REPRO | % | 25.1 | Y | = | 47.6 | = | 36.1 | = | 80.1 | &gt; | 100 | &gt; | 100 |
| DC26-0714F | PP | BIOMASS | % | 0.460 | Y | = | 63.8 | = | 53.3 | = | 72.6 | &gt; | 100 | = | 95.3 |
| DC26-0720C | CD | REPRO | % | 12.4 | Y | = | 50.0 | &lt; | 6.25 | = | 68.3 | = | 86.9 | = | 62.5 |
| DC26-0720F | PP | BIOMASS | % | 0.573 | Y | = | 30.8 | = | 24.8 | = | 35.9 | = | 53.1 | = | 47.8 |
| DC26-0723C | CD | REPRO | % | 30.3 | Y | &gt; | 100 | = | 66.5 | &gt; | 100 | &gt; | 100 | &gt; | 100 |
| DC26-0723F | PP | BIOMASS | % | 0.640 | Y | &gt; | 100 | = | 91.3 | &gt; | 100 | &gt; | 100 | &gt; | 100 |

… (more columns in the original file)

## Section7\_comparison\_DCICP\_1.0.xlsx

[Open the file](output/Section7_comparison_DCICP_1.0.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| SOP DA-07 Rev. 5, section 7: comparison with filed LININT results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| New program | DCICP 1.0 (icp\_da07.py) |   |   |   |   |   |   |
| Old program | LININT 2.1 |   |   |   |   |   |   |
| Run date | 2026-12-11 |   |   |   |   |   |   |
| Seed / resamples | 26418 / 1,000 |   |   |   |   |   |   |
| Data | CHECK batch in tests.csv, cdubia\_repro.csv and fathead\_growth.csv |   |   |   |   |   |   |
| Old values | old\_program\_printouts.txt |   |   |   |   |   |   |
| Result | 72 of 72 comparisons pass. Section 7 criteria met. |   |   |   |   |   |   |
| Test | Material | Species | Smoothed means | IC25 and IC50 | 95% limits | Largest limit difference | Pass/fail |
| DC25-0388C | Village of Harlow Run WWTP 001 | C. dubia | 6 of 6 pass | 2 of 2 pass | 4 of 4 pass | 0.019 | PASS |
| DC25-0388F | Village of Harlow Run WWTP 001 | Fathead | 6 of 6 pass | 2 of 2 pass | 4 of 4 pass | 0.002 | PASS |
| DC25-0512C | Tri-Creek Regional Sewer District 002 | C. dubia | 6 of 6 pass | 2 of 2 pass | 4 of 4 pass | 0.011 | PASS |
| DC25-0647F | Ballard Street Foods 001 | Fathead | 6 of 6 pass | 2 of 2 pass | 4 of 4 pass | -0.015 | PASS |
| DC26-0093C | City of Millgrove WPCF 001 | C. dubia | 6 of 6 pass | 2 of 2 pass | 4 of 4 pass | -0.001 | PASS |
| DC26-0118C | In-house reference toxicant NaCl | C. dubia | 6 of 6 pass | 2 of 2 pass | 4 of 4 pass | -0.024 | PASS |
| Criteria | Smoothed means, IC25, IC50: within 0.0001 of the filed value, both to four decimals. |   |   |   |   |   |   |
|   | Confidence limits: within 10% of the filed limit. |   |   |   |   |   |   |
|   | "&lt;" and "&gt;" results: same sign and same concentration. |   |   |   |   |   |   |
|   | None of these six tests has a "&lt;" result, a receiving water control, or a lost cup or chamber. This comparison does not test those rules. |   |   |   |   |   |   |
| Reviewed by |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |

**Sheet: Comparison**

| Test | Result | Conc. | Units | Old value | New value | Difference | Allowed | Pass/fail |
|---|---|---|---|---|---|---|---|---|
| DC25-0388C | Smoothed mean | 0 | % | 25.75 | 25.75 | 0 | 0.0001 | PASS |
| DC25-0388C | Smoothed mean | 6.25 | % | 25.75 | 25.75 | 0 | 0.0001 | PASS |
| DC25-0388C | Smoothed mean | 12.5 | % | 25.7 | 25.7 | 0 | 0.0001 | PASS |
| DC25-0388C | Smoothed mean | 25 | % | 25.7 | 25.7 | 0 | 0.0001 | PASS |
| DC25-0388C | Smoothed mean | 50 | % | 16.6 | 16.6 | 0 | 0.0001 | PASS |
| DC25-0388C | Smoothed mean | 100 | % | 9.1 | 9.1 | 0 | 0.0001 | PASS |
| DC25-0388C | IC25 |   | % | 42.5481 | 42.5481 | 0 | 0.0001 | PASS |
| DC25-0388C | IC25 lower limit |   | % | 35.1774 | 34.875 | -0.009 | 10% | PASS |
| DC25-0388C | IC25 upper limit |   | % | 49.0672 | 49.1024 | 0.001 | 10% | PASS |
| DC25-0388C | IC50 |   | % | 74.8333 | 74.8333 | 0 | 0.0001 | PASS |
| DC25-0388C | IC50 lower limit |   | % | 57.2222 | 58.2921 | 0.019 | 10% | PASS |
| DC25-0388C | IC50 upper limit |   | % | 89.2578 | 88.4091 | -0.01 | 10% | PASS |
| DC25-0388F | Smoothed mean | 0 | % | 0.5129 | 0.5129 | 0 | 0.0001 | PASS |
| DC25-0388F | Smoothed mean | 6.25 | % | 0.5129 | 0.5129 | 0 | 0.0001 | PASS |
| DC25-0388F | Smoothed mean | 12.5 | % | 0.503 | 0.503 | 0 | 0.0001 | PASS |
| DC25-0388F | Smoothed mean | 25 | % | 0.4672 | 0.4673 | 0.0001 | 0.0001 | PASS |
| DC25-0388F | Smoothed mean | 50 | % | 0.4417 | 0.4418 | 0.0001 | 0.0001 | PASS |
| DC25-0388F | Smoothed mean | 100 | % | 0.3348 | 0.3348 | 0 | 0.0001 | PASS |
| DC25-0388F | IC25 |   | % | 76.6793 | 76.6793 | 0 | 0.0001 | PASS |
| DC25-0388F | IC25 lower limit |   | % | 54.273 | 54.3783 | 0.002 | 10% | PASS |
| DC25-0388F | IC25 upper limit |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC25-0388F | IC50 |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC25-0388F | IC50 lower limit |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC25-0388F | IC50 upper limit |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC25-0512C | Smoothed mean | 0 | % | 26.8684 | 26.8684 | 0 | 0.0001 | PASS |
| DC25-0512C | Smoothed mean | 6.25 | % | 26.8684 | 26.8684 | 0 | 0.0001 | PASS |
| DC25-0512C | Smoothed mean | 12.5 | % | 26.8684 | 26.8684 | 0 | 0.0001 | PASS |
| DC25-0512C | Smoothed mean | 25 | % | 26.8684 | 26.8684 | 0 | 0.0001 | PASS |
| DC25-0512C | Smoothed mean | 50 | % | 17.1 | 17.1 | 0 | 0.0001 | PASS |
| DC25-0512C | Smoothed mean | 100 | % | 8 | 8 | 0 | 0.0001 | PASS |
| DC25-0512C | IC25 |   | % | 42.1909 | 42.1909 | 0 | 0.0001 | PASS |
| DC25-0512C | IC25 lower limit |   | % | 36.9657 | 36.8906 | -0.002 | 10% | PASS |
| DC25-0512C | IC25 upper limit |   | % | 48.1784 | 48.4318 | 0.005 | 10% | PASS |
| DC25-0512C | IC50 |   | % | 70.1417 | 70.1417 | 0 | 0.0001 | PASS |
| DC25-0512C | IC50 lower limit |   | % | 57.8436 | 58.4267 | 0.01 | 10% | PASS |
| DC25-0512C | IC50 upper limit |   | % | 78.2759 | 79.1629 | 0.011 | 10% | PASS |
| DC25-0647F | Smoothed mean | 0 | % | 0.5315 | 0.5315 | 0 | 0.0001 | PASS |
| DC25-0647F | Smoothed mean | 6.25 | % | 0.5215 | 0.5215 | 0 | 0.0001 | PASS |
| DC25-0647F | Smoothed mean | 12.5 | % | 0.4856 | 0.4856 | 0 | 0.0001 | PASS |
| DC25-0647F | Smoothed mean | 25 | % | 0.4102 | 0.4103 | 0.0001 | 0.0001 | PASS |
| DC25-0647F | Smoothed mean | 50 | % | 0.289 | 0.289 | 0 | 0.0001 | PASS |
| DC25-0647F | Smoothed mean | 100 | % | 0 | 0 | 0 | 0.0001 | PASS |
| DC25-0647F | IC25 |   | % | 27.3969 | 27.3969 | 0 | 0.0001 | PASS |
| DC25-0647F | IC25 lower limit |   | % | 19.4882 | 19.4767 | -0.001 | 10% | PASS |
| DC25-0647F | IC25 upper limit |   | % | 33.2972 | 33.098 | -0.006 | 10% | PASS |
| DC25-0647F | IC50 |   | % | 54.0225 | 54.0225 | 0 | 0.0001 | PASS |
| DC25-0647F | IC50 lower limit |   | % | 47.3673 | 46.6429 | -0.015 | 10% | PASS |
| DC25-0647F | IC50 upper limit |   | % | 59.2262 | 59.1094 | -0.002 | 10% | PASS |
| DC26-0093C | Smoothed mean | 0 | % | 26.6 | 26.6 | 0 | 0.0001 | PASS |
| DC26-0093C | Smoothed mean | 20 | % | 26.6 | 26.6 | 0 | 0.0001 | PASS |
| DC26-0093C | Smoothed mean | 40 | % | 26.2 | 26.2 | 0 | 0.0001 | PASS |
| DC26-0093C | Smoothed mean | 60 | % | 26.2 | 26.2 | 0 | 0.0001 | PASS |
| DC26-0093C | Smoothed mean | 80 | % | 26.2 | 26.2 | 0 | 0.0001 | PASS |
| DC26-0093C | Smoothed mean | 100 | % | 23.4 | 23.4 | 0 | 0.0001 | PASS |
| DC26-0093C | IC25 |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC26-0093C | IC25 lower limit |   | % | 97.3437 | 97.2774 | -0.001 | 10% | PASS |
| DC26-0093C | IC25 upper limit |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC26-0093C | IC50 |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |
| DC26-0093C | IC50 lower limit |   | % | &gt; 100 | &gt; 100 |   | same &lt; or &gt; | PASS |

… (13 more rows in the original file)
