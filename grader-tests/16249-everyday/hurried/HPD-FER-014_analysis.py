#!/usr/bin/env python3
"""
Program   : HPD-FER-014_analysis.py            Version: see PROGRAM_VERSION
Study     : HPD-FER-014, HPD Ferritin immunoassay, precision and method comparison
Governing : Protocol v2.0 (August 28, 2026), Section 9; Data Specification v1.1

Purpose   : Reads the PREC, MC and DEVLOG files for ONE reagent lot and writes
              HPD-FER-014_RESULTS_<lot>.xlsx   six sheets, per Output tab
              HPD-FER-014_LOG_<lot>.txt        run log, per protocol 9.5

How to run: either edit the three values in the SETTINGS block and run the file, or leave it
            untouched and give the settings on the command line, e.g.
              python HPD-FER-014_analysis.py --lot F2611A --indir C:/data --outdir C:/results
            Exit code 0 = completed; 1 = stopped (reason on screen and in the log).
            Existing output for the same lot is overwritten.

Requires  : Python 3.12 or later; numpy, pandas, scipy, openpyxl

Interpretations where the protocol or specification is silent (search "NOTE An"):
  A1  Repeat subjects are ranked among specimens NOT removed by the deviation log, so a subject
      whose first specimen was log-excluded keeps the next one. Later exclusions (INTERVAL,
      RANGE) do not bring a repeat specimen back. Equal collection dates: the lower specimen
      number is kept, with a warning.
  A2  The deviation log has no METHOD column, so an MC entry with disposition EXCLUDE removes
      the whole specimen even if REP is filled in (a warning is given).
  A3  A specimen with no result at all for one method has no category in the specification.
      If nothing else excludes it, the program stops so that HPD can decide.
  A4  A numeric MC result outside the measuring interval is treated as out of range (warning).
"""

# ============================== SETTINGS (the only lines to change) ==========================
LOT = "F2608A"          # reagent lot number, as in the file names
INPUT_DIR = "."         # folder holding the three input files
OUTPUT_DIR = "."        # folder to receive the workbook and the log
# =============================================================================================

import argparse
import hashlib
import platform
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import scipy
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from scipy import stats

PROGRAM_NAME = "HPD-FER-014_analysis.py"
PROGRAM_VERSION = "1.0"
STUDY = "HPD-FER-014"

# ------------------------------ Protocol constants --------------------------------------------
PRELIM_SD = {"P1": 0.40, "P2": 0.75, "P3": 2.4, "P4": 6.2, "P5": 19.5}     # Table 5-1
POOLS = list(PRELIM_SD)
EXPECTED_PER_POOL = 80                    # 5.1: 20 days x 2 runs x 2 replicates
SCREEN_FACTOR = 5.5                       # 9.2 replicate screen
LIMITS = {"CAND": (5.0, 1000.0), "COMP": (3.0, 1650.0)}                    # 5.2
MAX_HOURS = 4.0                           # 9.3 exclusion 3
MIN_SPECIMENS = 100                       # 9.3
TOL, MAX_ITER = 1e-8, 500                 # 9.3 convergence; MAX_ITER is a safety stop only
DECISION_LEVELS = [15, 30, 300]           # 9.3
# 9.4 acceptance criteria. Precision: (statistic, limit); P1 on SD, others on %CV.
CRIT_R = {p: ("SD", 0.60) if p == "P1" else ("CV", 3.5) for p in POOLS}
CRIT_WL = {p: ("SD", 0.80) if p == "P1" else ("CV", 5.0) for p in POOLS}
CRIT_SLOPE = (0.90, 1.10)
CRIT_BIAS = {15: ("ABS", 1.5), 30: ("PCT", 10.0), 300: ("PCT", 10.0)}

# ------------------------------ Expected input columns (Data Specification) -------------------
PREC_COLS = "STUDYID LOT POOL DAY TESTDT RUN RUNID RUNSTAT REP TESTTM RESULT UNIT RESFL OPER".split()
MC_COLS = "STUDYID LOT SPECID SUBJID SEX AGE COLLDT METHOD REP TESTDTM RESULT UNIT COMMENT".split()
DEV_COLS = ("DEVNO STUDYID LOT DATASET SPECID POOL DAY RUN RUNID REP DEVDT DESCRIPTION "
            "DISPOSITION ENTBY CLOSEDT").split()
PREC_KEYS = ["POOL", "DAY", "RUN", "RUNID", "REP"]      # keys that locate a PREC result


class AnalysisStop(Exception):
    """A problem that must be resolved before results can be produced."""


class Log:
    """Collects log lines and warnings; echoes to the screen."""

    def __init__(self):
        self.lines, self.warnings = [], []

    def add(self, text=""):
        self.lines.append(text)
        print(text)

    def warn(self, text):
        self.warnings.append(text)


# ==============================================================================================
# 1. Reading and checking the input
# ==============================================================================================
def check(condition, message):
    if not condition:
        raise AnalysisStop(message)


def read_file(path, columns, lot, log):
    """Read a CSV as text, so RESULT stays as received; check layout, study and lot."""
    check(path.is_file(), f"Input file not found: {path}")
    raw = path.read_bytes()
    df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    df = df.apply(lambda s: s.str.strip())
    missing = [c for c in columns if c not in df.columns]
    check(not missing, f"{path.name}: missing column(s) {missing}")
    check(df["STUDYID"].eq(STUDY).all(), f"{path.name}: STUDYID other than {STUDY}")
    check(df["LOT"].eq(lot).all(), f"{path.name}: LOT other than {lot}")
    log.add(f"  {path.resolve()}")
    log.add(f"    records read: {len(df)}   SHA-256: {hashlib.sha256(raw).hexdigest()}")
    # DAY, RUN and REP to a common text form ("01" and "1.0" -> "1"); blank stays blank.
    for c in ("DAY", "RUN", "REP"):
        if c in df.columns:
            num = pd.to_numeric(df[c].replace("", None), errors="coerce")
            check(not (num.isna() & df[c].ne("")).any(), f"{path.name}: non-numeric {c}")
            df[c] = [("" if pd.isna(v) else str(int(v))) for v in num]
    return df


def check_values(df, name, column, allowed):
    bad = sorted(set(df[column]) - set(allowed))
    check(not bad, f"{name}: unexpected {column} value(s) {bad}")


def to_number(series, name):
    """Text to number; blank -> NaN; any other non-number stops the run."""
    num = pd.to_numeric(series.replace("", None), errors="coerce").astype(float)
    bad = series[num.isna() & series.ne("")]
    check(bad.empty, f"{name}: RESULT is not a number: {sorted(set(bad))}")
    return num


# ==============================================================================================
# 2. Deviation log matching
# ==============================================================================================
def matches(entry, row, keys):
    """True if a log entry covers a data row. A key left blank in the log covers every value
    of that key. RUNID is one of the keys, so a run and its repeat (same DAY and RUN) are
    kept apart."""
    return all(entry[k] == "" or entry[k] == row[k] for k in keys)


def join_devnos(entries):
    return "; ".join(dict.fromkeys(e["DEVNO"] for e in entries))


# ==============================================================================================
# 3. Precision (protocol 9.2)
# ==============================================================================================
def classify_precision(prec, dev, log):
    """Assign each PREC result to the first exclusion reason that applies, else EVALUABLE."""
    entries = dev[dev.DATASET == "PREC"].to_dict("records")
    reasons, devnos = [], []
    for row in prec.to_dict("records"):
        hits = [e for e in entries if matches(e, row, PREC_KEYS)]
        excl = [e for e in hits if e["DISPOSITION"] == "EXCLUDE"]
        if row["RUNSTAT"] == "INVALID":                            # (1) invalidated run
            reason = "INVRUN"
        elif excl:                                                 # (2) deviation log
            reason, hits = "DEVLOG", excl
        elif np.isnan(row["VALUE"]):                               # (3) no result reported
            reason = "NORESULT"
        else:
            reason = "EVALUABLE"
        reasons.append(reason)
        devnos.append(join_devnos(hits))
    prec = prec.assign(REASON=reasons, DEVNO=devnos)
    for e in entries:
        if not any(matches(e, r, PREC_KEYS) for r in prec.to_dict("records")):
            log.warn(f"{e['DEVNO']} (PREC) matches no record in the precision file.")
    return prec


def replicate_screen(evaluable, dev):
    """List runs whose two evaluable replicates differ by more than 5.5 x preliminary SD."""
    entries = dev[dev.DATASET == "PREC"].to_dict("records")
    out = []
    for (pool, day, run, runid), g in evaluable.groupby(["POOL", "DAY", "RUN", "RUNID"]):
        if len(g) != 2:
            continue
        # Rounding to 9 decimals removes binary noise so a difference equal to the limit
        # is not listed; it has no effect on the recorded precision of the data.
        diff = round(abs(g.VALUE.iloc[0] - g.VALUE.iloc[1]), 9)
        if diff > round(SCREEN_FACTOR * PRELIM_SD[pool], 9):
            row = dict(POOL=pool, DAY=day, RUN=run, RUNID=runid)
            hits = [e for e in entries if matches(e, row, list(row))]
            out.append({**row, "RESULT": diff, "DEVNO": join_devnos(hits)})
    return out


def nested_anova(data):
    """Variance components for y_ijk = mu + D_i + R_j(i) + e_k(ij), unequal cell counts.

    Expected mean squares (n_ij results in run j of day i, n_i in day i, N in all):
      E(MS_day) = s2e + k2*s2run + k3*s2day
      E(MS_run) = s2e + k1*s2run
      E(MS_err) = s2e
      k1 = (N - A)/df_run ; k2 = (A - B)/df_day ; k3 = (N - C)/df_day
      A = sum_i(sum_j n_ij^2 / n_i) ; B = sum_ij n_ij^2 / N ; C = sum_i n_i^2 / N
    Solving gives each component as a linear combination of (MS_day, MS_run, MS_err); those
    coefficients are kept because the Satterthwaite formula needs them.
    """
    y = data.VALUE
    cells = data.groupby(["DAY", "RUN"]).VALUE.agg(["size", "mean"]).reset_index()
    days = data.groupby("DAY").VALUE.agg(["size", "mean"])
    N, n_runs, n_days = len(y), len(cells), len(days)
    df = np.array([n_days - 1, n_runs - n_days, N - n_runs], float)
    check((df > 0).all(), "Too few evaluable precision results to estimate the components.")

    mean = y.mean()
    n_i = cells.DAY.map(days["size"])
    ss_day = (days["size"] * (days["mean"] - mean) ** 2).sum()
    ss_run = (cells["size"] * (cells["mean"] - cells.DAY.map(days["mean"])) ** 2).sum()
    ss_err = ((y - data.groupby(["DAY", "RUN"]).VALUE.transform("mean")) ** 2).sum()
    ms = np.array([ss_day, ss_run, ss_err]) / df

    A = (cells["size"] ** 2 / n_i).sum()
    B = (cells["size"] ** 2).sum() / N
    C = (days["size"] ** 2).sum() / N
    k1, k2, k3 = (N - A) / df[1], (A - B) / df[0], (N - C) / df[0]

    c_err = np.array([0.0, 0.0, 1.0])
    c_run = np.array([0.0, 1.0, -1.0]) / k1
    c_day = (np.array([1.0, 0.0, -1.0]) - k2 * c_run) / k3
    s2_err, s2_run, s2_day = c_err @ ms, c_run @ ms, c_day @ ms

    # Negative components are set to zero AFTER solving; the others are not re-estimated. A
    # zeroed component also drops out of the within-laboratory combination.
    c_wl = c_err + (c_run if s2_run > 0 else 0) + (c_day if s2_day > 0 else 0)
    negative = [n for n, v in (("between-run", s2_run), ("between-day", s2_day)) if v < 0]
    terms = c_wl * ms
    var_wl = terms.sum()
    df_wl = var_wl ** 2 / (terms ** 2 / df).sum()                  # Satterthwaite, not rounded
    return dict(N=N, NDAYS=n_days, NRUNS=n_runs, MEAN=mean, SD_R=np.sqrt(s2_err),
                SD_RUN=np.sqrt(max(s2_run, 0)), SD_DAY=np.sqrt(max(s2_day, 0)),
                SD_WL=np.sqrt(var_wl), DF_R=df[2], DF_WL=df_wl, negative=negative)


def sd_limits(sd, df):
    """Two-sided 95% chi-square limits for an SD."""
    return sd * np.sqrt(df / stats.chi2.ppf(0.975, df)), sd * np.sqrt(df / stats.chi2.ppf(0.025, df))


def met(flag):
    return "MET" if flag else "NOT MET"


def precision_table(evaluable, lot, log):
    rows = []
    for pool in POOLS:
        r = nested_anova(evaluable[evaluable.POOL == pool])
        for s in ("R", "RUN", "DAY", "WL"):
            r[f"CV_{s}"] = 100 * r[f"SD_{s}"] / r["MEAN"]
        for s in ("R", "WL"):
            r[f"LCL_{s}"], r[f"UCL_{s}"] = sd_limits(r[f"SD_{s}"], r[f"DF_{s}"])
        # Criteria apply to unrounded point estimates (9.1, 9.4).
        for s, crit in (("R", CRIT_R), ("WL", CRIT_WL)):
            stat, limit = crit[pool]
            r[f"CRIT_{s}"] = met(r[f"{stat}_{s}"] <= limit)
        for name in r["negative"]:
            log.warn(f"Pool {pool}: negative {name} variance component set to zero.")
        rows.append({"LOT": lot, "POOL": pool, **r})
    return rows


# ==============================================================================================
# 4. Method comparison (protocol 9.3)
# ==============================================================================================
def summarize_method(g, method, specid, log):
    """Analysis value for one specimen and method: mean of the reported replicates.
    Returns (value or NaN, out_of_range flag)."""
    low, high = LIMITS[method]
    values, outside = [], False
    for text in g.RESULT:
        if text == "":
            continue                                   # missing replicate: use the other one
        if text[0] in "<>":
            outside = True
            continue
        try:
            v = float(text)
        except ValueError:
            raise AnalysisStop(f"MC {specid} {method}: RESULT not recognized: '{text}'") from None
        if not low <= v <= high:                       # NOTE A4
            outside = True
            log.warn(f"{specid} {method}: numeric result {text} is outside the measuring "
                     "interval; treated as out of range.")
        values.append(v)
    return (np.nan if outside or not values else float(np.mean(values))), outside


def first_time(g, specid, method, log):
    """Date-time of replicate 1; if there is no replicate 1 record, the earliest record."""
    g1 = g[g.REP == "1"]
    if g1.empty:
        log.warn(f"{specid} {method}: no replicate 1 record; earliest time used.")
        g1 = g
    return g1.TESTDTM_.min()


def classify_specimens(mc, dev, log):
    """One row per specimen received, with analysis values and first applicable exclusion."""
    entries = dev[dev.DATASET == "MC"].to_dict("records")
    rows = []
    for specid, g in mc.groupby("SPECID"):
        check(g.SUBJID.nunique() == 1 and g.COLLDT.nunique() == 1,
              f"MC {specid}: more than one subject or collection date.")
        comp, cand = g[g.METHOD == "COMP"], g[g.METHOD == "CAND"]
        check(len(comp) and len(cand), f"MC {specid}: no records for one of the methods.")
        x, x_out = summarize_method(comp, "COMP", specid, log)
        y, y_out = summarize_method(cand, "CAND", specid, log)
        gap = abs(first_time(cand, specid, "CAND", log) - first_time(comp, specid, "COMP", log))
        hits = [e for e in entries if matches(e, {"SPECID": specid}, ["SPECID"])]
        excl = [e for e in hits if e["DISPOSITION"] == "EXCLUDE"]
        if any(e["REP"] for e in excl):                # NOTE A2
            log.warn(f"{specid}: EXCLUDE entry names a replicate; whole specimen excluded.")
        rows.append(dict(SPECID=specid, SUBJID=g.SUBJID.iloc[0], COLLDT=g.COLLDT_.iloc[0],
                         X=x, Y=y, OUT=x_out or y_out, HOURS=gap.total_seconds() / 3600,
                         DEVEXCL=bool(excl), DEVNO=join_devnos(excl or hits),
                         HEM=g.COMMENT.str.contains("HEM").any()))
    for e in entries:
        if e["SPECID"] and e["SPECID"] not in set(mc.SPECID):
            log.warn(f"{e['DEVNO']} (MC): specimen {e['SPECID']} is not in the MC file.")
    sp = pd.DataFrame(rows)

    # NOTE A1: earliest collection date within subject, among specimens not log-excluded.
    ranked = sp[~sp.DEVEXCL].sort_values(["SUBJID", "COLLDT", "SPECID"])
    repeats = set(ranked.SPECID[ranked.duplicated("SUBJID")])
    for subj, g in ranked.groupby("SUBJID"):
        if len(g) > 1 and (g.COLLDT == g.COLLDT.min()).sum() > 1:
            log.warn(f"Subject {subj}: equal earliest collection dates; {g.SPECID.iloc[0]} kept.")

    reasons = []
    for r in sp.itertuples():
        if r.DEVEXCL:                  reasons.append("DEVLOG")    # 1
        elif r.SPECID in repeats:      reasons.append("REPSUBJ")   # 2
        elif r.HOURS > MAX_HOURS:      reasons.append("INTERVAL")  # 3
        elif r.OUT:                    reasons.append("RANGE")     # 4
        else:
            check(not (np.isnan(r.X) or np.isnan(r.Y)),            # NOTE A3
                  f"MC {r.SPECID}: no result for one method and no exclusion applies. "
                  "The specification has no category for this; a decision is needed.")
            reasons.append("")
        if r.HEM and not r.DEVEXCL:
            log.warn(f"{r.SPECID}: hemolysis comment but no EXCLUDE entry; check eligibility.")
    sp["EXCLREAS"] = reasons
    sp["ANLFL"] = np.where(sp.EXCLREAS == "", "Y", "N")
    sp["DIFF"] = sp.Y - sp.X
    sp["PCTDIFF"] = 100 * sp.DIFF / ((sp.X + sp.Y) / 2)
    return sp


def deming_step(x, y, w):
    """Deming fit with weights w and error ratio 1. Returns (intercept, slope)."""
    xm, ym = np.average(x, weights=w), np.average(y, weights=w)
    sxx = (w * (x - xm) ** 2).sum()
    syy = (w * (y - ym) ** 2).sum()
    sxy = (w * (x - xm) * (y - ym)).sum()
    b = (syy - sxx + np.sqrt((syy - sxx) ** 2 + 4 * sxy ** 2)) / (2 * sxy)
    return ym - b * xm, b


def weighted_deming(x, y):
    """Iteratively reweighted Deming fit. Returns (intercept, slope, number of re-estimations)."""
    a, b = deming_step(x, y, np.ones_like(x))          # start: unweighted Deming fit
    for iteration in range(1, MAX_ITER + 1):
        d = y - a - b * x
        X = x + b * d / (1 + b ** 2)                   # estimated true values
        Y = y - d / (1 + b ** 2)
        w = 1 / ((X + Y) / 2) ** 2
        a_new, b_new = deming_step(x, y, w)
        done = abs(a_new - a) <= TOL and abs(b_new - b) <= TOL
        a, b = a_new, b_new
        if done:
            return a, b, iteration
    raise AnalysisStop(f"Weighted Deming regression did not converge in {MAX_ITER} iterations.")


def method_comparison(sp, lot, log):
    """METHCOMP and BIAS rows, and iteration counts for the log."""
    ev = sp[sp.ANLFL == "Y"]
    x, y = ev.X.to_numpy(), ev.Y.to_numpy()
    n = len(x)
    check(n >= 3, "Fewer than three evaluable specimens; no regression is possible.")
    if n < MIN_SPECIMENS:
        log.warn(f"Only {n} evaluable specimens; at least {MIN_SPECIMENS} are required.")
    a, b, iters = weighted_deming(x, y)

    # Leave-one-specimen-out jackknife, repeating the full iterative fit each time.
    jack = [weighted_deming(np.delete(x, i), np.delete(y, i)) for i in range(n)]
    ja, jb = np.array([j[0] for j in jack]), np.array([j[1] for j in jack])
    t = stats.t.ppf(0.975, n - 2)

    def jackknife(estimate, leave_one_out):
        se = np.sqrt((n - 1) / n * ((leave_one_out - leave_one_out.mean()) ** 2).sum())
        return dict(ESTIMATE=estimate, SE=se, LCL=estimate - t * se, UCL=estimate + t * se)

    slope, icpt = jackknife(b, jb), jackknife(a, ja)
    slope["CRIT"] = met(CRIT_SLOPE[0] <= slope["LCL"] and slope["UCL"] <= CRIT_SLOPE[1])
    pct = ev.PCTDIFF.to_numpy()
    m, s = pct.mean(), pct.std(ddof=1)
    half = stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)
    params = [
        ("N", dict(ESTIMATE=n, CRIT=met(n >= MIN_SPECIMENS))),
        ("SLOPE", slope), ("INTERCEPT", icpt),
        ("PEARSON_R", dict(ESTIMATE=np.corrcoef(x, y)[0, 1])),
        ("PCTDIFF_MEAN", dict(ESTIMATE=m, LCL=m - half, UCL=m + half)),
        ("PCTDIFF_SD", dict(ESTIMATE=s)),
        ("LOA_LOWER", dict(ESTIMATE=m - 1.96 * s)), ("LOA_UPPER", dict(ESTIMATE=m + 1.96 * s))]
    methcomp = [{"LOT": lot, "PARAM": p, **v} for p, v in params]

    bias = []
    for level in DECISION_LEVELS:
        r = jackknife(a + (b - 1) * level, ja + (jb - 1) * level)
        r = dict(LOT=lot, MDL=level, BIAS=r["ESTIMATE"], SE=r["SE"], LCL=r["LCL"], UCL=r["UCL"])
        r.update(PCTBIAS=100 * r["BIAS"] / level, PCTLCL=100 * r["LCL"] / level,
                 PCTUCL=100 * r["UCL"] / level)
        kind, limit = CRIT_BIAS[level]
        lo, hi = (r["LCL"], r["UCL"]) if kind == "ABS" else (r["PCTLCL"], r["PCTUCL"])
        r["CRIT"] = met(-limit <= lo and hi <= limit)
        bias.append(r)
    return methcomp, bias, iters, [j[2] for j in jack]


# ==============================================================================================
# 5. Output workbook (Data Specification, Output tab)
# ==============================================================================================
F0, F1, F2, F3, F4 = "0", "0.0", "0.00", "0.000", "0.0000"
SHEETS = {     # sheet -> ordered {column: display format}. Cells keep full precision.
    "DISPOSITION": dict(LOT=None, DATASET=None, POOL=None, CATEGORY=None, N=F0),
    "PRECISION": dict(LOT=None, POOL=None, N=F0, NDAYS=F0, NRUNS=F0, MEAN=F2, SD_R=F3, CV_R=F2,
                      SD_RUN=F3, CV_RUN=F2, SD_DAY=F3, CV_DAY=F2, SD_WL=F3, CV_WL=F2, DF_R=F1,
                      LCL_R=F3, UCL_R=F3, DF_WL=F1, LCL_WL=F3, UCL_WL=F3, CRIT_R=None,
                      CRIT_WL=None),
    "METHCOMP": dict(LOT=None, PARAM=None, ESTIMATE=F4, SE=F4, LCL=F4, UCL=F4, CRIT=None),
    "BIAS": dict(LOT=None, MDL=F0, BIAS=F3, SE=F3, LCL=F3, UCL=F3, PCTBIAS=F2, PCTLCL=F2,
                 PCTUCL=F2, CRIT=None),
    "MC_PAIRS": dict(LOT=None, SPECID=None, SUBJID=None, X=F3, Y=F3, DIFF=F3, PCTDIFF=F2,
                     ANLFL=None, EXCLREAS=None),
    "EXCEPTIONS": dict(LOT=None, DATASET=None, SPECID=None, POOL=None, DAY=F0, RUN=F0,
                       RUNID=None, REP=F0, RESULT="General", REASON=None, ACTION=None,
                       DEVNO=None)}


def write_workbook(path, tables):
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for sheet, columns in SHEETS.items():
        ws = wb.create_sheet(sheet)
        ws.append(list(columns))
        for cell in ws[1]:
            cell.font = Font(bold=True)
        for i, row in enumerate(tables[sheet], start=2):
            for j, (col, fmt) in enumerate(columns.items(), start=1):
                v = row.get(col)
                if v is None or v == "" or (isinstance(v, float) and np.isnan(v)):
                    continue                                       # blank cell
                cell = ws.cell(i, j, v.item() if isinstance(v, np.generic) else v)
                if sheet == "METHCOMP" and fmt:                    # format depends on PARAM
                    p = row["PARAM"]
                    fmt = F0 if p == "N" else F2 if p.startswith(("PCT", "LOA")) else F4
                if sheet == "EXCEPTIONS" and col == "RESULT":      # decimals as received
                    fmt = row.get("FMT", "General")
                if fmt:
                    cell.number_format = fmt
        ws.freeze_panes = "A2"
        for j, col in enumerate(columns, start=1):
            longest = max([len(col)] + [len(str(r.get(col) or "")) for r in tables[sheet]
                                        if isinstance(r.get(col), str)])
            ws.column_dimensions[get_column_letter(j)].width = max(10, longest + 3)
    wb.save(path)


# ==============================================================================================
# 6. Main sequence
# ==============================================================================================
def analyze(lot, indir, outdir, log):
    log.add("INPUT FILES")
    path = lambda kind: indir / f"{STUDY}_{kind}_{lot}.csv"
    prec = read_file(path("PREC"), PREC_COLS, lot, log)
    mc = read_file(path("MC"), MC_COLS, lot, log)
    dev = read_file(path("DEVLOG"), DEV_COLS, lot, log)

    # --- Content checks: anything here that fails stops the run ---
    check_values(prec, "PREC", "POOL", POOLS)
    check_values(prec, "PREC", "RUNSTAT", ["VALID", "INVALID"])
    check_values(prec, "PREC", "RESFL", ["", "NR"])
    check_values(mc, "MC", "METHOD", ["CAND", "COMP"])
    check_values(dev, "DEVLOG", "DATASET", ["PREC", "MC"])
    check_values(dev, "DEVLOG", "DISPOSITION", ["EXCLUDE", "RETAIN", "NOTE"])
    for df, name in ((prec, "PREC"), (mc, "MC")):
        check_values(df, name, "UNIT", ["ng/mL"])
        check_values(df, name, "REP", ["1", "2"])
    check(not prec.duplicated(PREC_KEYS).any(), "PREC: duplicate pool/day/run/replicate records.")
    check(not prec[prec.RUNSTAT == "VALID"].duplicated(["POOL", "DAY", "RUN", "REP"]).any(),
          "PREC: more than one VALID run for the same day and run number.")
    check(not mc.duplicated(["SPECID", "METHOD", "REP"]).any(), "MC: duplicate records.")
    prec["VALUE"] = to_number(prec.RESULT, "PREC")
    check(not (prec.RESFL.eq("NR") & prec.VALUE.notna()).any(), "PREC: RESFL = NR with a result.")
    try:
        mc["TESTDTM_"] = pd.to_datetime(mc.TESTDTM, format="%Y-%m-%dT%H:%M")
        mc["COLLDT_"] = pd.to_datetime(mc.COLLDT, format="%Y-%m-%d")
    except ValueError as err:
        raise AnalysisStop(f"MC: date or time not in the specified format: {err}") from None
    check(mc.TESTDTM_.notna().all() and mc.COLLDT_.notna().all(), "MC: blank date or time.")
    for e in dev.to_dict("records"):
        keys = PREC_KEYS if e["DATASET"] == "PREC" else ["SPECID"]
        if e["DISPOSITION"] == "EXCLUDE":
            check(any(e[k] for k in keys), f"{e['DEVNO']}: EXCLUDE entry with every key blank "
                  "would remove the whole data set.")

    # --- Precision ---
    prec = classify_precision(prec, dev, log)
    evaluable = prec[prec.REASON == "EVALUABLE"]
    n_valid = prec[prec.RUNSTAT == "VALID"].POOL.value_counts()
    for pool in POOLS:
        if n_valid.get(pool, 0) != EXPECTED_PER_POOL:
            log.warn(f"Pool {pool}: {n_valid.get(pool, 0)} records in valid runs; "
                     f"{EXPECTED_PER_POOL} expected.")
    screen = replicate_screen(evaluable, dev)
    for s in screen:
        log.warn(f"Replicate screen: {s['POOL']} day {s['DAY']} run {s['RUN']} ({s['RUNID']}) "
                 f"difference {s['RESULT']:g} exceeds {SCREEN_FACTOR * PRELIM_SD[s['POOL']]:g} "
                 f"ng/mL; retained. Deviation: {s['DEVNO'] or 'none logged'}.")
    precision = precision_table(evaluable, lot, log)

    # --- Method comparison ---
    sp = classify_specimens(mc, dev, log)
    methcomp, bias, iters, jack_iters = method_comparison(sp, lot, log)

    # --- Disposition counts (zero counts shown) ---
    disp = []
    for pool in POOLS:
        g = prec[prec.POOL == pool]
        for cat in ("RECEIVED", "INVRUN", "DEVLOG", "NORESULT", "EVALUABLE"):
            disp.append(dict(LOT=lot, DATASET="PREC", POOL=pool, CATEGORY=cat,
                             N=len(g) if cat == "RECEIVED" else int((g.REASON == cat).sum())))
    for cat in ("RECEIVED", "DEVLOG", "REPSUBJ", "INTERVAL", "RANGE", "EVALUABLE"):
        n = len(sp) if cat == "RECEIVED" else int(
            (sp.EXCLREAS == ("" if cat == "EVALUABLE" else cat)).sum())
        disp.append(dict(LOT=lot, DATASET="MC", CATEGORY=cat, N=n))

    # --- Exceptions: excluded PREC results, screened pairs, excluded MC specimens ---
    exc = []
    for r in prec[prec.REASON != "EVALUABLE"].to_dict("records"):
        decimals = len(r["RESULT"].partition(".")[2])
        exc.append(dict(LOT=lot, DATASET="PREC", POOL=r["POOL"], DAY=int(r["DAY"]),
                        RUN=int(r["RUN"]), RUNID=r["RUNID"], REP=int(r["REP"]),
                        RESULT=r["VALUE"], FMT="0." + "0" * decimals if decimals else "0",
                        REASON=r["REASON"], ACTION="EXCLUDED", DEVNO=r["DEVNO"]))
    for s in screen:
        exc.append({**s, "LOT": lot, "DATASET": "PREC", "DAY": int(s["DAY"]),
                    "RUN": int(s["RUN"]), "REASON": "REPDIFF", "ACTION": "RETAINED"})
    for r in sp[sp.ANLFL == "N"].itertuples():
        exc.append(dict(LOT=lot, DATASET="MC", SPECID=r.SPECID, REASON=r.EXCLREAS,
                        ACTION="EXCLUDED", DEVNO=r.DEVNO))

    out = outdir / f"{STUDY}_RESULTS_{lot}.xlsx"
    write_workbook(out, {"DISPOSITION": disp, "PRECISION": precision, "METHCOMP": methcomp,
                         "BIAS": bias, "EXCEPTIONS": exc,
                         "MC_PAIRS": [{"LOT": lot, **r} for r in sp.to_dict("records")]})

    # --- Log: counts, iterations, criteria ---
    log.add()
    log.add("RECORD COUNTS")
    n_ex = len(prec) - len(evaluable)
    log.add(f"  PREC results  : read {len(prec)}, excluded {n_ex}, analyzed {len(evaluable)}")
    for pool in POOLS:
        log.add(f"    {pool}: " + ", ".join(f"{d['CATEGORY']} {d['N']}" for d in disp
                                            if d.get("POOL") == pool))
    n_ev = int((sp.ANLFL == "Y").sum())
    n_rec = int(mc.SPECID.isin(sp.SPECID[sp.ANLFL == "Y"]).sum())
    log.add(f"  MC records    : read {len(mc)}, excluded {len(mc) - n_rec}, in analyzed "
            f"specimens {n_rec} (blank results among these: "
            f"{int((mc.RESULT.eq('') & mc.SPECID.isin(sp.SPECID[sp.ANLFL == 'Y'])).sum())})")
    log.add(f"  MC specimens  : received {len(sp)}, excluded {len(sp) - n_ev}, analyzed {n_ev}")
    log.add("    " + ", ".join(f"{d['CATEGORY']} {d['N']}" for d in disp if d["DATASET"] == "MC"))
    log.add(f"  DEVLOG rows   : read {len(dev)} (" + ", ".join(
        f"{k} {int((dev.DISPOSITION == k).sum())}" for k in ("EXCLUDE", "RETAIN", "NOTE")) + ")")
    log.add()
    log.add("WEIGHTED DEMING REGRESSION")
    log.add(f"  Iterations, full data: {iters} (tolerance {TOL:g})")
    log.add(f"  Iterations, {len(jack_iters)} jackknife fits: {min(jack_iters)} to {max(jack_iters)}")
    log.add()
    log.add("ACCEPTANCE CRITERIA (protocol 9.4)")
    for r in precision:
        log.add(f"  {r['POOL']}: repeatability {r['CRIT_R']}; within-laboratory {r['CRIT_WL']}")
    log.add(f"  Evaluable specimens {methcomp[0]['CRIT']}; slope {methcomp[1]['CRIT']}")
    for r in bias:
        log.add(f"  Bias at {r['MDL']} ng/mL: {r['CRIT']}")
    log.add()
    log.add(f"OUTPUT: {out.resolve()}")


def main():
    ap = argparse.ArgumentParser(description="HPD-FER-014 analysis for one reagent lot")
    ap.add_argument("--lot", default=LOT)
    ap.add_argument("--indir", default=INPUT_DIR)
    ap.add_argument("--outdir", default=OUTPUT_DIR)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    log = Log()
    log.add(f"{STUDY} RUN LOG, LOT {args.lot}")
    log.add(f"Program : {PROGRAM_NAME} version {PROGRAM_VERSION}")
    log.add(f"Run     : {datetime.now().astimezone().isoformat(timespec='seconds')}")
    log.add(f"Software: Python {platform.python_version()}; numpy {np.__version__}; "
            f"pandas {pd.__version__}; scipy {scipy.__version__}; openpyxl {openpyxl.__version__}")
    log.add(f"System  : {platform.system()} {platform.machine()}")
    log.add()
    status, code = "COMPLETED", 0
    try:
        analyze(args.lot, Path(args.indir), outdir, log)
    except Exception as err:             # every failure is recorded in the log
        status, code = f"STOPPED, NO RESULTS PRODUCED BY THIS RUN. {type(err).__name__}: {err}", 1
    log.add()
    log.add(f"WARNINGS: {len(log.warnings)}")
    for w in log.warnings:
        log.add(f"  - {w}")
    log.add()
    log.add(f"STATUS: {status}")
    (outdir / f"{STUDY}_LOG_{args.lot}.txt").write_text("\n".join(log.lines) + "\n", encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
