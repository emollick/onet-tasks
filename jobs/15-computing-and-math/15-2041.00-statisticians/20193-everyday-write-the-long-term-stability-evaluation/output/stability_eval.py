#!/usr/bin/env python3
"""
stability_eval.py - Long-term stability evaluation per WI-QA-0417 Rev 3
=======================================================================

HOW TO RUN (each quarter)

 1. Put these three files in one folder on the stats server:
       stability_eval.py                   this program
       the LIMS stability export (.csv)    do not open and re-save it in Excel
       the current product table (.xlsx)
 2. Open a command window and go to that folder:
       cd /path/to/the/folder
 3. Type the line below with your own file names: export first, product
    table second. Put quotes around a file name that contains spaces.
       python3 stability_eval.py lims_stability_export_20261116.csv product_table_rev12.xlsx
 4. Two files appear in the same folder, named after the export:
       <export name>_results.xlsx          Summary and Batch lines sheets
       <export name>_figures.pdf           one page per product and test
    Running again with the same export replaces them. Close them first.
    To put them somewhere else, add   --out /path/to/other/folder
 5. Read what is printed on the screen:
       CHECK lines   something to look at before the results are used
       STOPPED       a problem in an input file. Nothing was written. Correct
                     the source (LIMS or the product table) and run again.

Nothing in this program has to be edited for new products, batches, tests,
limits or expiry periods. They are all read from the two input files.

CHECK CASE (before first use and after any change; WI-QA-0417 Appendix A)
       python3 stability_eval.py check_case_export.csv check_case_products.xlsx
    Compare the workbook with Tables A1 and A2. The F values in Table A1 are
    not workbook columns in WI section 5.1; they are printed on the screen.

NEEDS  Python 3.8 or later with numpy, pandas, scipy, matplotlib, openpyxl.

-----------------------------------------------------------------------------
FOR THE REVIEWER

Section numbers in the comments refer to WI-QA-0417 Rev 3. Choices made where
the WI does not say what to do:

 a. 4.4, all batches >60 under model 1 or 2: no batch has a shortest estimate.
    The limiting batch shown is the one whose confidence limit is closest to
    the specification limit at month 60. (The same rule breaks exact ties.)
 b. 2.8, replicates averaged: an observation counts as below LOQ only if every
    replicate in it was logged as "<".
 c. No batch with three time points: reported as "Not evaluated (no batch with
    3 time points)" and the points are plotted.
 d. Two approved results with the same batch, time, test and replicate number
    are averaged under 2.6, and a CHECK line is printed.
 e. Figures: symbols are moved sideways by up to 0.75 month so that batches do
    not print on top of each other. Calculations use the nominal time.
"""

import argparse
import datetime
import math
import os
import re
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")                       # no display on the server
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.properties import PageSetupProperties
from scipy import optimize, stats

WI = "WI-QA-0417 Rev 3"
P_POOL = 0.25            # 3.2, 3.3  significance level for the pooling tests
CONFIDENCE = 0.95        # 4.1
MAX_MONTH = 60           # 4.3  search ends here; later is reported as >60
MIN_TIMEPOINTS = 3       # 2.7
OVER_MAX = ">%d" % MAX_MONTH

EXPORT_COLS = ["PRODUCT_CODE", "BATCH_NO", "CONDITION", "TIMEPOINT_M",
               "TEST_CODE", "REP", "RESULT", "UNIT", "STATUS"]
PRODUCT_COLS = ["PRODUCT_CODE", "DESCRIPTION", "STRENGTH", "PACK",
                "STORAGE_COND", "EXPIRY_M", "TEST_CODE", "TEST_NAME", "UNIT",
                "SPEC_LOW", "SPEC_HIGH", "CHANGE", "LOQ", "DECIMALS"]
STATUSES = ["Logged", "Pending Review", "Approved", "Superseded"]
MODEL_TEXT = {1: "separate intercept and slope for each batch",
              2: "separate intercepts, common slope",
              3: "common intercept, common slope"}


class InputProblem(Exception):
    """A problem in an input file that the user has to correct."""


# ---------------------------------------------------------------------------
# Reading and checking the input files
# ---------------------------------------------------------------------------

def require_columns(df, needed, path):
    missing = [c for c in needed if c not in df.columns]
    if missing:
        raise InputProblem("%s has no column %s" % (path, ", ".join(missing)))


def read_export(path):
    """LIMS export, every column as text. ROW is the line number in the file."""
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            df = pd.read_csv(path, dtype=str, keep_default_na=False,
                             encoding=encoding)
            break
        except UnicodeDecodeError:
            continue
        except (pd.errors.ParserError, pd.errors.EmptyDataError) as err:
            raise InputProblem("%s could not be read as a CSV file: %s"
                               % (path, err))
    else:
        raise InputProblem("%s could not be read as a CSV file." % path)
    df.columns = [c.strip().upper() for c in df.columns]
    require_columns(df, EXPORT_COLS, path)
    for c in EXPORT_COLS:
        df[c] = df[c].str.strip()
    df["ROW"] = np.arange(2, len(df) + 2)
    bad = df[~df["STATUS"].isin(STATUSES)]
    if len(bad):
        raise InputProblem("Unknown STATUS in the export: " + "; ".join(
            "row %d '%s'" % (r.ROW, r.STATUS)
            for r in bad.head(20).itertuples()))
    return df


def read_products(path):
    """Product table: the sheet named Products, or else the first sheet."""
    try:
        book = pd.ExcelFile(path, engine="openpyxl")
    except Exception as err:
        raise InputProblem("%s could not be opened as an Excel workbook: %s"
                           % (path, err))
    sheet = "Products" if "Products" in book.sheet_names else book.sheet_names[0]
    df = pd.read_excel(book, sheet_name=sheet, dtype=object)
    book.close()
    df.columns = [str(c).strip().upper() for c in df.columns]
    require_columns(df, PRODUCT_COLS, path)
    df["ROW"] = np.arange(2, len(df) + 2)
    df = df.dropna(how="all", subset=PRODUCT_COLS).reset_index(drop=True)
    if df.empty:
        raise InputProblem("%s has no products in it." % path)

    problems = []
    for c in ["PRODUCT_CODE", "DESCRIPTION", "STRENGTH", "PACK",
              "STORAGE_COND", "TEST_CODE", "TEST_NAME", "UNIT", "CHANGE"]:
        df[c] = ["" if pd.isna(v) else str(v).strip() for v in df[c]]
    df["CHANGE"] = df["CHANGE"].str.upper()
    for c in ["EXPIRY_M", "SPEC_LOW", "SPEC_HIGH", "LOQ", "DECIMALS"]:
        number = pd.to_numeric(df[c], errors="coerce")
        for r, v, n in zip(df["ROW"], df[c], number):
            if pd.isna(n) and not pd.isna(v) and str(v).strip() != "":
                problems.append("row %d: %s '%s' is not a number" % (r, c, v))
        df[c] = number.astype(float)

    for r in df.itertuples():
        where = "row %d (%s %s): " % (r.ROW, r.PRODUCT_CODE, r.TEST_CODE)
        for c in ["PRODUCT_CODE", "TEST_CODE", "STORAGE_COND"]:
            if getattr(r, c) == "":
                problems.append(where + c + " is blank")
        if not r.EXPIRY_M > 0:
            problems.append(where + "EXPIRY_M is missing or not positive")
        if r.CHANGE not in ("DOWN", "UP", "EITHER"):
            problems.append(where + "CHANGE must be DOWN, UP or EITHER")
        if r.CHANGE in ("DOWN", "EITHER") and math.isnan(r.SPEC_LOW):
            problems.append(where + "CHANGE is %s but SPEC_LOW is blank" % r.CHANGE)
        if r.CHANGE in ("UP", "EITHER") and math.isnan(r.SPEC_HIGH):
            problems.append(where + "CHANGE is %s but SPEC_HIGH is blank" % r.CHANGE)
        if r.SPEC_LOW >= r.SPEC_HIGH:
            problems.append(where + "SPEC_LOW is not below SPEC_HIGH")
    for r in df[df.duplicated(["PRODUCT_CODE", "TEST_CODE"])].itertuples():
        problems.append("row %d: %s %s is listed twice"
                        % (r.ROW, r.PRODUCT_CODE, r.TEST_CODE))
    for code, g in df.groupby("PRODUCT_CODE", sort=False):
        for c in ["EXPIRY_M", "STORAGE_COND"]:
            if g[c].nunique() > 1:
                problems.append("%s has more than one %s" % (code, c))
    if problems:
        raise InputProblem("Product table %s:\n  " % path + "\n  ".join(problems))
    return df


def parse_result(text):
    """Return (value, below_loq, limit). '<0.05' gives (0.025, True, 0.05); 2.5."""
    m = re.match(r"^(<?)\s*([-+]?\d*\.?\d+(?:[eE][-+]?\d+)?)$", text)
    if not m:
        raise ValueError(text)
    number = float(m.group(2))
    return (number / 2.0, True, number) if m.group(1) else (number, False, None)


def get_observations(export, prod, notes):
    """Apply 2.2 to 2.6 for one product and test.

    Returns one row per batch and time point: BATCH, TIME, Y, BLOQ.
    """
    name = "%s %s" % (prod.PRODUCT_CODE, prod.TEST_CODE)
    rows = export[(export["PRODUCT_CODE"] == prod.PRODUCT_CODE)
                  & (export["TEST_CODE"] == prod.TEST_CODE)
                  & export["CONDITION"].isin(["INITIAL", prod.STORAGE_COND])]   # 2.3
    use = rows[rows["STATUS"] == "Approved"].copy()                             # 2.2

    # Tell the user which non-final results were left out.
    for status in ("Pending Review", "Logged"):
        left = rows[rows["STATUS"] == status]
        if len(left):
            notes.append("%s: %s result(s) not used, %s" % (
                name, status, ", ".join(sorted(set(
                    left["BATCH_NO"] + " month " + left["TIMEPOINT_M"])))))
    key = ["BATCH_NO", "TIMEPOINT_M"]
    have = set(map(tuple, use[key].values))
    for k in sorted(set(map(tuple, rows.loc[rows["STATUS"] == "Superseded",
                                            key].values)) - have):
        notes.append("CHECK %s: %s month %s is Superseded but has no Approved "
                     "result to replace it" % ((name,) + k))
    if not (use["CONDITION"] == prod.STORAGE_COND).any():
        notes.append("CHECK %s: no Approved results at %s in the export"
                     % (name, prod.STORAGE_COND))

    # Convert text to numbers. Anything that cannot be read stops the run.
    problems, values = [], []
    for r in use.itertuples():
        where = "row %d (%s %s month %s)" % (r.ROW, name, r.BATCH_NO, r.TIMEPOINT_M)
        y, bloq = float("nan"), False
        try:
            y, bloq, limit = parse_result(r.RESULT)                             # 2.5
            if bloq and limit != prod.LOQ:
                notes.append("CHECK %s: '%s' does not match the LOQ in the "
                             "product table" % (where, r.RESULT))
        except ValueError:
            problems.append("%s: Approved RESULT '%s' is not a number"
                            % (where, r.RESULT))
        time = pd.to_numeric(r.TIMEPOINT_M, errors="coerce")                    # 2.4
        if not time >= 0:
            problems.append("%s: TIMEPOINT_M is not a number" % where)
        elif r.CONDITION == "INITIAL" and time != 0:
            problems.append("%s: INITIAL result is not at month 0" % where)
        if r.UNIT != prod.UNIT:
            problems.append("%s: unit '%s' differs from '%s' in the product table"
                            % (where, r.UNIT, prod.UNIT))
        values.append((r.BATCH_NO, float(time), y, bloq))
    if problems:
        raise InputProblem("LIMS export:\n  " + "\n  ".join(problems))

    for k in sorted(set(map(tuple, use.loc[use.duplicated(key + ["REP"]),
                                           key].values))):
        notes.append("CHECK %s: %s month %s has two Approved results with the "
                     "same replicate number; their mean was used" % ((name,) + k))

    obs = pd.DataFrame(values, columns=["BATCH", "TIME", "Y", "BLOQ"])
    # 2.6 unrounded mean of the replicates is one observation
    return (obs.groupby(["BATCH", "TIME"], as_index=False)
            .agg(Y=("Y", "mean"), BLOQ=("BLOQ", "all")))


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------

def design(model, batch, time, batches):
    """Design matrix for the three models in 3.1."""
    time = np.asarray(time, dtype=float)
    own = np.column_stack([np.asarray(batch) == b for b in batches]).astype(float)
    if model == 1:                                    # a1..ak, b1..bk
        return np.hstack([own, own * time[:, None]])
    if model == 2:                                    # a1..ak, b
        return np.hstack([own, time[:, None]])
    return np.column_stack([np.ones(len(time)), time])   # a, b


class Fit(object):
    """Least squares fit of one of the three models."""

    def __init__(self, model, obs, batches):
        self.model, self.batches = model, batches
        x = design(model, obs["BATCH"].values, obs["TIME"].values, batches)
        y = obs["Y"].values
        self.beta = np.linalg.lstsq(x, y, rcond=None)[0]
        self.xtx_inv = np.linalg.inv(x.T @ x)
        self.sse = float(np.sum((y - x @ self.beta) ** 2))
        self.df = len(y) - x.shape[1]
        self.mse = self.sse / self.df

    def _x(self, batch, time):
        time = np.atleast_1d(np.asarray(time, dtype=float))
        return design(self.model, [batch] * len(time), time, self.batches)

    def mean(self, batch, time):
        return self._x(batch, time) @ self.beta

    def limit(self, batch, time, side, quantile):
        """Confidence limit for the mean (4.1): side -1 is lower, +1 is upper."""
        x = self._x(batch, time)
        se = np.sqrt(self.mse * np.sum((x @ self.xtx_inv) * x, axis=1))
        return x @ self.beta + side * stats.t.ppf(quantile, self.df) * se

    def intercept_slope(self, batch):
        at0, at1 = self.mean(batch, [0.0, 1.0])
        return float(at0), float(at1 - at0)


def f_test(reduced, full, model1, y):
    """F test of a reduced against a fuller model; error term is model 1 (3.4)."""
    dfn = reduced.df - full.df
    num = max(reduced.sse - full.sse, 0.0) / dfn
    tiny = 1e-24 * float(np.mean(y ** 2))      # data that lie exactly on a line
    if model1.mse <= tiny:
        return (0.0, 1.0) if num <= tiny else (float("inf"), 0.0)
    f = num / model1.mse
    return f, float(stats.f.sf(f, dfn, model1.df))


def criteria(prod):
    """4.2: list of (side, specification limit), and the t quantile."""
    low, high = (-1, prod.SPEC_LOW), (1, prod.SPEC_HIGH)
    if prod.CHANGE == "DOWN":
        return [low], CONFIDENCE
    if prod.CHANGE == "UP":
        return [high], CONFIDENCE
    return [low, high], 1 - (1 - CONFIDENCE) / 2


def shelf_life(fit, batch, prod):
    """4.3 for one line. Returns (estimate, margin at MAX_MONTH).

    The estimate is infinity if the limit is not reached by MAX_MONTH.
    The margin is the distance between the confidence limit and the
    specification limit inside the specification. A lower limit is concave in
    time and an upper limit convex, so a margin that is positive at month 0
    crosses zero at most once and the root search cannot miss a crossing.
    """
    sides, quantile = criteria(prod)
    estimates, margins = [], []
    for side, spec in sides:
        def margin(t):
            return side * (spec - float(fit.limit(batch, t, side, quantile)[0]))
        at_end = margin(MAX_MONTH)
        margins.append(at_end)
        if margin(0.0) <= 0:
            estimates.append(0.0)
        elif at_end > 0:
            estimates.append(float("inf"))
        else:
            estimates.append(optimize.brentq(margin, 0.0, MAX_MONTH, xtol=1e-10))
    return min(estimates), min(margins)


def whole_months(estimate):
    """4.5: round the unrounded estimate down (1e-9 absorbs root-search error)."""
    return estimate if math.isinf(estimate) else int(math.floor(estimate + 1e-9))


def evaluate(prod, obs):
    """Sections 2.7 to 4.5 for one product and test."""
    res = {"prod": prod, "obs": obs, "reason": None, "fit": None, "lines": [],
           "f_slopes": None, "p_slopes": None, "f_int": None, "p_int": None}

    # 2.7 batches with fewer than three time points are left out
    counts = obs.groupby("BATCH")["TIME"].nunique()
    res["used"] = [b for b in counts.index if counts[b] >= MIN_TIMEPOINTS]
    res["unused"] = [b for b in counts.index if counts[b] < MIN_TIMEPOINTS]
    data = obs[obs["BATCH"].isin(res["used"])]
    res["n"] = len(data)
    if not res["used"]:
        res["reason"] = "Not evaluated (no batch with %d time points)" % MIN_TIMEPOINTS
        return res
    if 2 * int(data["BLOQ"].sum()) > len(data):                                 # 2.8
        res["reason"] = "Not evaluated (>50% below LOQ)"
        return res

    batches = res["used"]
    if len(batches) == 1:                                                       # 3.5
        fit = Fit(3, data, batches)
    else:
        m1, m2, m3 = [Fit(m, data, batches) for m in (1, 2, 3)]                 # 3.1
        y = data["Y"].values
        res["f_slopes"], res["p_slopes"] = f_test(m2, m1, m1, y)                # 3.2
        res["f_int"], res["p_int"] = f_test(m3, m2, m1, y)                      # 3.3
        res["f_df"] = (len(batches) - 1, m1.df)
        if res["p_slopes"] < P_POOL:
            fit = m1
        elif res["p_int"] < P_POOL:
            fit = m2
        else:
            fit = m3
    res["fit"] = fit

    # Section 4: one line per batch under models 1 and 2, one line under model 3
    for b in (batches if fit.model < 3 else ["All"]):
        mine = data if b == "All" else data[data["BATCH"] == b]
        estimate, margin = shelf_life(fit, b, prod)
        a, slope = fit.intercept_slope(b)
        res["lines"].append({"batch": b, "n": len(mine), "last": mine["TIME"].max(),
                             "intercept": a, "slope": slope,
                             "estimate": estimate, "margin": margin})
    res["limiting"] = min(res["lines"],
                          key=lambda x: (x["estimate"], x["margin"]))           # 4.4
    res["estimate"] = res["limiting"]["estimate"]
    res["supported"] = whole_months(res["estimate"])                            # 4.5
    res["ok"] = "Y" if res["supported"] >= prod.EXPIRY_M else "N"
    return res


# ---------------------------------------------------------------------------
# Text formatting shared by the figures and the screen
# ---------------------------------------------------------------------------

def p_text(p):
    return "n/a" if p is None else "<0.0001" if p < 0.0001 else "%.4f" % p


def estimate_text(x):
    return OVER_MAX if math.isinf(x) else "%.1f" % x


def supported_text(x):
    return OVER_MAX if math.isinf(x) else "%d" % x


# ---------------------------------------------------------------------------
# Results workbook (5.1)
# ---------------------------------------------------------------------------

BOLD = Font(name="Calibri", size=11, bold=True)
CENTERED = ("Model", "Limiting batch", "Expiry supported (Y/N)")
P_FORMAT = '[<0.0001]"<0.0001";0.0000'
SUMMARY = [   # heading, column width, number format
    ("Product code", 15, None), ("Test code", 10, None),
    ("Batches used", 26, None), ("Batches not used", 12, None),
    ("Number of observations", 13, "0"), ("p (slopes)", 10, P_FORMAT),
    ("p (intercepts)", 14, P_FORMAT), ("Model", 16, "0"),
    ("Limiting batch", 11, None), ("Intercept, limiting line", 12, "0.000"),
    ("Slope per month, limiting line", 13, "0.0000"),
    ("Residual SD", 11, "0.0000"), ("Residual df", 9, "0"),
    ("Estimated shelf life (months)", 12, "0.0"),
    ("Supported shelf life (months)", 12, "0"),
    ("Labeled expiry (months)", 10, "0"), ("Expiry supported (Y/N)", 11, None)]
LINES = [
    ("Product code", 15, None), ("Test code", 10, None), ("Batch", 12, None),
    ("Number of observations", 13, "0"), ("Last time point (months)", 12, "0.##"),
    ("Intercept", 12, "0.000"), ("Slope per month", 12, "0.0000"),
    ("Estimated shelf life (months)", 12, "0.0")]


def cell_months(x):
    """Numbers are stored unrounded and displayed as 4.5 requires."""
    return OVER_MAX if math.isinf(x) else x


def summary_row(r):
    prod = r["prod"]
    row = [prod.PRODUCT_CODE, prod.TEST_CODE, ", ".join(r["used"]) or "None",
           ", ".join(r["unused"]) or "None", r["n"]]
    if r["reason"]:
        return row + ["n/a", "n/a", r["reason"]] + ["n/a"] * 7 + [
            prod.EXPIRY_M, "Not evaluated"]
    lim = r["limiting"]
    return row + ["n/a" if r["p_slopes"] is None else r["p_slopes"],
                  "n/a" if r["p_int"] is None else r["p_int"],
                  r["fit"].model, lim["batch"], lim["intercept"], lim["slope"],
                  math.sqrt(r["fit"].mse), r["fit"].df,
                  cell_months(r["estimate"]), cell_months(r["supported"]),
                  prod.EXPIRY_M, r["ok"]]


def fill_sheet(ws, columns, rows, footer):
    thin = Side(style="thin", color="BFBFBF")
    ws.append([c[0] for c in columns])
    for row in rows:
        ws.append(row)
    for j, (heading, width, fmt) in enumerate(columns, start=1):
        ws.column_dimensions[get_column_letter(j)].width = width
        for i in range(1, ws.max_row + 1):
            cell = ws.cell(i, j)
            cell.border = Border(bottom=thin)
            cell.alignment = Alignment(wrap_text=True, vertical="top",
                                       horizontal="center" if heading in CENTERED
                                       else "left" if fmt is None else "right")
            if i == 1:
                cell.font = BOLD
                cell.fill = PatternFill("solid", fgColor="D9D9D9")
            elif isinstance(cell.value, str):
                cell.data_type = "s"          # text stays text, never a formula
            elif fmt:
                cell.number_format = fmt
    ws.freeze_panes = "C2"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.print_title_rows = "1:1"
    ws.oddHeader.left.text = "Long-term stability evaluation, %s - &A" % WI
    ws.oddFooter.left.text = footer.replace("&", "&&")
    ws.oddFooter.right.text = "Page &P of &N"


def write_workbook(results, path, footer):
    wb = Workbook()
    ws = wb.active
    ws.title = "Summary"
    fill_sheet(ws, SUMMARY, [summary_row(r) for r in results], footer)
    for row in ws.iter_rows(min_row=2):
        if row[-1].value == "N":
            for cell in row:
                cell.font = BOLD
    fill_sheet(wb.create_sheet("Batch lines"), LINES, [
        [r["prod"].PRODUCT_CODE, r["prod"].TEST_CODE, x["batch"], x["n"],
         x["last"], x["intercept"], x["slope"], cell_months(x["estimate"])]
        for r in results for x in r["lines"]], footer)
    wb.properties.title = "Long-term stability evaluation, " + WI
    wb.properties.creator = ""
    wb.save(path)


# ---------------------------------------------------------------------------
# Figures (5.2, 5.3). Black, white and grey only.
# ---------------------------------------------------------------------------

# Symbol and fill together identify a batch: 10 shapes x 3 fills = 30 batches.
SHAPES = ["o", "s", "^", "D", "v", "p", "<", "h", ">", "P"]
SYMBOLS = [(s, f) for f in ("white", "black", "0.65") for s in SHAPES]
UNUSED_SHAPES = ["x", "+", "1", "2", "3", "4"]
DASHES = [(0, (6, 2)), (0, (1, 1.5)), (0, (6, 2, 1, 2)), (0, (3, 1.5)),
          (0, (11, 4)), (0, (6, 2, 1, 2, 1, 2)), (0, (2, 4)), (0, (12, 2, 2, 2))]


def number_text(x, decimals):
    d = 0 if math.isnan(decimals) else int(decimals)
    return "{:,.{d}f}".format(x, d=d)


def draw_header(fig, r):
    prod = r["prod"]
    fig.text(0.075, 0.935, "%s, %s" % (prod.DESCRIPTION, prod.STRENGTH),
             fontsize=14, fontweight="bold", va="center")
    fig.text(0.925, 0.935, prod.PRODUCT_CODE, fontsize=11, ha="right", va="center")
    fig.text(0.075, 0.905, "%s, stored at %s" % (prod.PACK, prod.STORAGE_COND),
             fontsize=11, va="center")
    fig.text(0.075, 0.875, "Test: %s" % prod.TEST_NAME, fontsize=11,
             fontweight="bold", va="center")

    if r["reason"]:
        obs = r["obs"]
        counts = obs.loc[obs["BATCH"].isin(r["used"]), "BLOQ"]
        detail = (": %d of %d observations" % (counts.sum(), len(counts))
                  if len(counts) else "")
        fig.text(0.075, 0.825, r["reason"] + detail, fontsize=12, fontweight="bold",
                 va="center")
        fig.text(0.075, 0.795, "Model: n/a     p (slopes): n/a     p (intercepts): n/a"
                 "     Estimated and supported shelf life: n/a     Labeled expiry: "
                 "%g months     Expiry supported: not evaluated" % prod.EXPIRY_M,
                 fontsize=8.5, va="center")
        return
    cells = [("Model", "%d" % r["fit"].model), ("p (slopes)", p_text(r["p_slopes"])),
             ("p (intercepts)", p_text(r["p_int"])),
             ("Limiting batch", r["limiting"]["batch"]),
             ("Estimated\nshelf life", estimate_text(r["estimate"]) + " months"),
             ("Supported\nshelf life", supported_text(r["supported"]) + " months"),
             ("Labeled\nexpiry", "%g months" % prod.EXPIRY_M),
             ("Expiry\nsupported", r["ok"])]
    ax = fig.add_axes([0.075, 0.775, 0.85, 0.075])
    ax.axis("off")
    table = ax.table(cellText=[[c[1] for c in cells]], colLabels=[c[0] for c in cells],
                     cellLoc="center", bbox=[0, 0, 1, 1])
    table.auto_set_font_size(False)
    for (i, j), cell in table.get_celld().items():
        cell.set_linewidth(0.6)
        cell.set_height(0.6 if i == 0 else 0.4)
        cell.set_text_props(fontsize=8.5 if i == 0 else 10,
                            fontweight="normal" if i == 0 else "bold")
        cell.set_facecolor("0.92" if i == 0 else "white")


def draw_figure(r, pdf, footer, page, pages):
    prod, obs, fit = r["prod"], r["obs"], r["fit"]
    fig = plt.figure(figsize=(11, 8.5))
    draw_header(fig, r)
    ax = fig.add_axes([0.125, 0.15, 0.585, 0.58])
    sides, quantile = criteria(prod)

    # Time axis: past the last point, the expiry and the estimate. When the
    # estimate is >60 the axis runs to 60 to show that the limit is not reached.
    last = max([prod.EXPIRY_M] + list(obs["TIME"]))
    if fit is not None:
        last = max(last, min(r["estimate"], MAX_MONTH))
    xmax = last if last >= MAX_MONTH else min(6 * math.ceil((last + 1) / 6), MAX_MONTH)
    grid = np.linspace(0, xmax, 241)
    heights = list(obs["Y"]) + [spec for _, spec in sides]

    # Observations, moved sideways a little so that batches can be told apart
    batches = r["used"] + r["unused"]
    half = min(0.75, 0.13 * (len(batches) - 1)) * xmax / 60.0
    shift = np.linspace(-half, half, len(batches)) if len(batches) > 1 else [0.0]
    for i, b in enumerate(batches):
        mine = obs[obs["BATCH"] == b]
        used = b in r["used"]
        line = [x for x in r["lines"] if x["batch"] == b]
        limiting = bool(line) and r["limiting"]["batch"] == b
        style = dict(linestyle="none")
        if line:
            style = (dict(linestyle="-", linewidth=2.0, color="black") if limiting
                     else dict(linestyle=DASHES[i % len(DASHES)], linewidth=0.9,
                               color="0.25"))
            y = fit.mean(b, grid)
            heights += list(y)
            ax.plot(grid, y, zorder=3, **style)
        if used:
            shape, fill = SYMBOLS[i % len(SYMBOLS)]
            mark = dict(marker=shape, markersize=7, markerfacecolor=fill,
                        markeredgecolor="black", markeredgewidth=1.0)
            label = b + (" (limiting)" if limiting else "")
        else:
            mark = dict(marker=UNUSED_SHAPES[(i - len(r["used"])) % len(UNUSED_SHAPES)],
                        markersize=8, markeredgecolor="black", markeredgewidth=1.6)
            label = "%s NOT USED\n(fewer than %d time points)" % (b, MIN_TIMEPOINTS)
        ax.plot(mine["TIME"] + shift[i], mine["Y"], linestyle="none",
                zorder=5, clip_on=False, **mark)
        style.update(mark)
        ax.plot([], [], label=label, **style)                 # legend entry

    if fit is not None:
        lim = r["limiting"]
        if fit.model == 3:
            y = fit.mean("All", grid)
            heights += list(y)
            ax.plot(grid, y, "-", color="black", linewidth=2.0, zorder=3,
                    label="Fitted line" + (", all batches" if len(r["used"]) > 1 else ""))
        for k, (side, spec) in enumerate(sides):
            y = fit.limit(lim["batch"], grid, side, quantile)
            heights += list(y)
            if len(sides) == 2:
                text = "95% confidence limits\n(two-sided)"
            else:
                text = "95%% %s confidence\nlimit (one-sided)" % (
                    "lower" if side < 0 else "upper")
            if fit.model < 3:
                text += ", " + lim["batch"]
            ax.plot(grid, y, color="black", linewidth=1.7, linestyle=(0, (4, 1.5)),
                    zorder=4, label=text if k == 0 else None)
            if 0 < r["estimate"] <= MAX_MONTH and abs(
                    fit.limit(lim["batch"], r["estimate"], side, quantile)[0]
                    - spec) <= 1e-6 * max(abs(spec), 1):
                ax.plot([r["estimate"]], [spec], "*", color="black", markersize=13,
                        linestyle="none", zorder=6, clip_on=False,
                        label="Confidence limit reaches\nspecification, %s months"
                        % estimate_text(r["estimate"]))

    # Specification limits that apply, and the labeled expiry
    unit = "" if prod.UNIT.lower() == prod.TEST_NAME.lower() else " " + prod.UNIT
    low, high = min(heights), max(heights)
    pad = 0.07 * ((high - low) or 1.0)
    ax.set_ylim(low - pad, high + pad)
    ax.set_xlim(-0.015 * xmax, xmax)
    for k, (side, spec) in enumerate(sides):
        ax.axhline(spec, color="black", linewidth=2.2, linestyle=(0, (8, 2, 1.5, 2)),
                   zorder=2, label="Specification limit" if k == 0 else None)
        ax.annotate("%s specification limit %s%s" % (
            "Lower" if side < 0 else "Upper", number_text(spec, prod.DECIMALS), unit),
            xy=(0.012, spec), xycoords=("axes fraction", "data"),
            xytext=(0, 5 * side), textcoords="offset points", fontsize=9,
            va="bottom" if side > 0 else "top")
    ax.axvline(prod.EXPIRY_M, color="black", linewidth=2.0, linestyle=(0, (1, 1.6)),
               zorder=2, label="Labeled expiry")
    ax.annotate("Labeled expiry %g months" % prod.EXPIRY_M, xy=(prod.EXPIRY_M, 1),
                xycoords=("data", "axes fraction"), xytext=(0, 4),
                textcoords="offset points", ha="center", va="bottom", fontsize=9)

    ax.set_xticks(np.arange(0, xmax + 0.1, 6 if xmax > 30 else 3))
    if not math.isnan(prod.DECIMALS) and prod.DECIMALS == 0:
        ax.yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
    else:
        ax.ticklabel_format(axis="y", style="plain", useOffset=False)
    ax.set_xlabel("Time on stability (months)", fontsize=11)
    ax.set_ylabel(prod.TEST_NAME + (" (%s)" % prod.UNIT if unit else ""), fontsize=11)
    ax.tick_params(labelsize=10)
    ax.grid(True, color="0.88", linewidth=0.5)
    ax.set_axisbelow(True)
    columns = 2 if len(batches) > 16 else 1
    ax.legend(loc="upper left", bbox_to_anchor=(1.015, 1.015), frameon=False,
              fontsize=9 if columns == 1 else 6.5, handlelength=3.4, ncol=columns,
              labelspacing=0.65, columnspacing=1.0, borderaxespad=0)

    # Notes under the plot, then the footer
    text = []
    if fit is not None:
        text.append("Model %d: %s.%s" % (
            fit.model, MODEL_TEXT[fit.model],
            " Single batch, nothing to pool." if len(r["used"]) == 1 else ""))
        if fit.model < 3 and math.isinf(r["estimate"]):
            text.append("All batches >%d; the batch closest to the limit at month %d "
                        "is shown as limiting." % (MAX_MONTH, MAX_MONTH))
    if obs["BLOQ"].any():
        text.append("Results below the LOQ are plotted at half the limit.")
    if len(batches) > 1:
        text.append("Symbols are moved slightly sideways for legibility.")
    if obs.empty:
        text.append("There are no approved results for this test in the export.")
    fig.text(0.075, 0.053, textwrap.fill(" ".join(text), 150), fontsize=7.5,
             va="bottom")
    fig.add_artist(plt.Line2D([0.075, 0.925], [0.048, 0.048], color="black",
                              linewidth=0.6))
    fig.text(0.075, 0.034, footer, fontsize=8 if len(footer) < 125 else 6, va="center")
    fig.text(0.925, 0.034, "%s     Page %d of %d" % (WI, page, pages), fontsize=8,
             ha="right", va="center")
    pdf.savefig(fig)
    plt.close(fig)


def write_figures(results, path, footer):
    matplotlib.rcdefaults()                             # same look on every machine
    plt.rcParams["font.family"] = "DejaVu Sans"         # installed with matplotlib
    plt.rcParams["pdf.fonttype"] = 42                   # embed as TrueType
    if "text.parse_math" in plt.rcParams:               # matplotlib 3.6 or later
        plt.rcParams["text.parse_math"] = False         # a "$" in a name is a "$"
    with PdfPages(path, metadata={"Title": "Long-term stability figures, " + WI}) as pdf:
        for i, r in enumerate(results, start=1):
            draw_figure(r, pdf, footer, i, len(results))


# ---------------------------------------------------------------------------
# Screen report and main program
# ---------------------------------------------------------------------------

def print_report(results, notes):
    layout = "%-13s %-9s %4s %9s %9s %9s %9s %6s %-10s %6s %6s %7s  %s"
    print(layout % ("Product", "Test", "Obs", "F slopes", "p slopes", "F interc",
                    "p interc", "Model", "Limiting", "Est.", "Supp.", "Expiry", "OK"))
    for r in results:
        prod = r["prod"]
        if r["reason"]:
            print("%-13s %-9s %4d  %s" % (prod.PRODUCT_CODE, prod.TEST_CODE, r["n"],
                                          r["reason"]))
            continue
        f1, f2 = [("n/a" if f is None else "%.3f" % f)
                  for f in (r["f_slopes"], r["f_int"])]
        print(layout % (prod.PRODUCT_CODE, prod.TEST_CODE, r["n"], f1,
                        p_text(r["p_slopes"]), f2, p_text(r["p_int"]), r["fit"].model,
                        r["limiting"]["batch"], estimate_text(r["estimate"]),
                        supported_text(r["supported"]), "%g" % prod.EXPIRY_M, r["ok"]))
    print()
    for n in sorted(notes, key=lambda s: not s.startswith("CHECK")):
        print(n)
    failed = [r for r in results if r.get("ok") == "N"]
    print("\nLabeled expiry NOT supported: " + (
        "none" if not failed else "; ".join("%s %s (supported %s, labeled %g months)" % (
            r["prod"].PRODUCT_CODE, r["prod"].TEST_CODE, supported_text(r["supported"]),
            r["prod"].EXPIRY_M) for r in failed)))


def run(args):
    for path in (args.export, args.products):
        if not os.path.isfile(path):
            raise InputProblem("File not found: %s\nCheck the spelling and that you "
                               "are in the right folder." % path)
    if not args.export.lower().endswith(".csv"):
        raise InputProblem("The first file must be the LIMS export (.csv) and the "
                           "second the product table (.xlsx).")
    export, products = read_export(args.export), read_products(args.products)

    notes, results = [], []
    for code in sorted(set(export["PRODUCT_CODE"]) - set(products["PRODUCT_CODE"])):
        notes.append("CHECK product %s is in the export but not in the product table; "
                     "not evaluated" % code)
    listed = set(zip(products["PRODUCT_CODE"], products["TEST_CODE"]))
    other = sorted(set(t for p, t in zip(export["PRODUCT_CODE"], export["TEST_CODE"])
                       if p in set(products["PRODUCT_CODE"]) and (p, t) not in listed))
    if other:
        notes.append("Tests in the export that the product table does not list for "
                     "that product, not evaluated: " + ", ".join(other))
    for prod in products.itertuples(index=False):
        results.append(evaluate(prod, get_observations(export, prod, notes)))

    out = args.out or "."
    os.makedirs(out, exist_ok=True)
    stem = os.path.join(out, os.path.splitext(os.path.basename(args.export))[0])
    today = datetime.date.today().strftime("%d-%b-%Y").upper()
    footer = "Export file: %s     Product table: %s     Run date: %s" % (
        os.path.basename(args.export), os.path.basename(args.products), today)
    write_workbook(results, stem + "_results.xlsx", footer)
    write_figures(results, stem + "_figures.pdf", footer)
    print_report(results, notes)
    print("\nWritten: %s_results.xlsx\n         %s_figures.pdf" % (stem, stem))


def main():
    parser = argparse.ArgumentParser(
        description="Long-term stability evaluation per " + WI)
    parser.add_argument("export", help="LIMS stability export (.csv)")
    parser.add_argument("products", help="product table (.xlsx)")
    parser.add_argument("--out", help="folder for the results (default: this folder)")
    try:
        run(parser.parse_args())
    except InputProblem as err:
        sys.exit("STOPPED. Nothing was written.\n%s" % err)
    except PermissionError as err:
        sys.exit("STOPPED. Cannot write %s\nClose the file if it is open, then run "
                 "again." % err.filename)


if __name__ == "__main__":
    main()
