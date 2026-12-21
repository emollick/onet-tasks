#!/usr/bin/env python3
"""
shrinkq.py    Quarterly shrink estimate and inventory accrual

    python shrinkq.py 2026Q2

A straight conversion of SHRINKQ.SAS and SHRINKQ_MACROS.SAS (L. Dubois,
03/2009, last changed 03/2026).  It is meant to give the number SAS would
have given, including where the SAS program departs from the written method
(ICS-M-014).  Those places are marked  AS SAS  below.  Do not "fix" one here
without a decision from Statistical Review: it changes the accrual.

IN   counts_<qtr>.dat         shelf counts, one line per tag
     storemst_<qtr>.csv       store master as of quarter end
     deptsales_<year>.csv     quarterly retail sales, store x dept (SAS had
                              2026 typed in; here it follows the quarter)
     ratehist.csv             department rates from earlier quarters
OUT  shrink_detail_<qtr>.csv  one line per counted store x dept
     shrink_strata_<qtr>.csv  frame, sample and weight by stratum
     shrink_dept_<qtr>.csv    rates and accrual by department (99 = all)
     shrink_region_<qtr>.csv  rates and accrual by region

BEFORE EACH RUN: last quarter's department rates (the "rate" column of
shrink_dept, not "brate") have to be in ratehist.csv.  As before, somebody
adds them by hand after sign-off.

Lines on the screen that start with CHECK are things SAS let through without
stopping.  They do not change the numbers.  Read them before the accrual goes
to Inventory Accounting.

Needs Python 3.11 with pandas, numpy and scipy.
"""
import argparse
import calendar
import datetime as dt
import math
import os
import re
import sys

import numpy as np
import pandas as pd
from scipy import stats

# ----------------------------------------------------------------- SETTINGS
# A relative folder is taken from the folder the job is started in, so for a
# scheduled job put full paths here, or give --in and --out on the command.
IN_DIR = "inputs"
OUT_DIR = "output"
HIST_DIR = None            # folder holding ratehist.csv; None = same as IN_DIR
# --------------------------------------------------------------------------

NEWMO = 18                 # a store is NEW until its 18th month
YEARCUTOFF = 1930          # two-digit years are 1930-2029, as in the SAS options
NAN = float("nan")

checks = []


def check(msg):
    """Keep a warning for the end of the run."""
    checks.append(msg)


# ==========================================================================
# SAS functions and informats that pandas does not match out of the box
# ==========================================================================
def sas_round(x, places=0):
    """ROUND(x, 10**-places).  Halves go away from zero, and a value that is a
    half except for floating-point dust counts as a half.  (Python's own
    round() sends halves to the even digit.)"""
    if x is None or math.isnan(x):
        return NAN
    scale = 10 ** places
    y = abs(x) * scale
    r = math.floor(y + 0.5 + max(y, 1.0) * 1e-14) / scale
    return -r if x < 0 and r != 0 else r


def rounded(s, places):
    return s.map(lambda v: sas_round(v, places))


def best12(x):
    """The BEST12. format, which is what PROC EXPORT writes numbers with.
    A missing number is an empty field."""
    if isinstance(x, str):
        return x
    if x is None or math.isnan(x):
        return ""
    if x == int(x) and abs(x) < 1e11:
        return str(int(x))
    for digits in range(12, 0, -1):
        s = format(x, ".%dg" % digits)
        if "e" in s:
            s = format(float(s), ".15f").rstrip("0").rstrip(".")
        if len(s) <= 12:
            return s
    return format(x, ".5e")


def mmddyy8(s):
    """MMDDYY8. informat.  Blank or impossible date = missing (None)."""
    m = re.fullmatch(r"(\d\d?)/(\d\d?)/(\d\d|\d{4})", s.strip()[:8])
    if not m:
        return None
    mo, dy, yr = (int(g) for g in m.groups())
    if yr < 100:
        yr += YEARCUTOFF // 100 * 100
        if yr < YEARCUTOFF:
            yr += 100
    try:
        return dt.date(yr, mo, dy)
    except ValueError:
        return None


def num(s):
    """Plain numeric informat: blank or unreadable = missing."""
    try:
        return float(s)
    except ValueError:
        return NAN


def num_10_2(line, start, width=10):
    """The 10.2 informat under INFILE MISSOVER, for columns start..start+9.

    AS SAS, twice over:
      * a number with no decimal point is divided by 100;
      * if the line stops before the last column of the field, the whole value
        is missing, even when the digits are there."""
    if len(line) < start - 1 + width:
        return NAN
    txt = line[start - 1:start - 1 + width].strip()
    v = num(txt)
    return v if "." in txt else v / 100


def intck_month(a, b):
    """INTCK('month',a,b): month boundaries crossed."""
    return (b.year - a.year) * 12 + b.month - a.month


def intck_week(a, b):
    """INTCK('week',a,b): Sundays passed.  Missing if either date is."""
    if a is None or b is None:
        return NAN
    return b.toordinal() // 7 - a.toordinal() // 7    # ordinal 7, 14.. = Sunday


def pctl5(values, p):
    """Percentile by PROC MEANS default definition 5: with n values sorted,
    take n*p/100; a whole number averages that value and the next, otherwise
    take the next one up."""
    v = sorted(values)
    whole, part = divmod(len(v) * p, 100)
    return (v[whole - 1] + v[whole]) / 2 if part == 0 else v[whole]


# ==========================================================================
# Steps, in the order of the SAS program
# ==========================================================================
def quarter_dates(qtr):
    """%QDATES: last day of the quarter, and weeks in the quarter."""
    yy, qn = int(qtr[:4]), int(qtr[5])
    start = dt.date(yy, qn * 3 - 2, 1)
    end = dt.date(yy, qn * 3, calendar.monthrange(yy, qn * 3)[1])
    days = (end - start).days + 1
    # AS SAS: %EVAL(days/7) drops the fraction, so a 90-day quarter is 12 weeks
    # and a 92-day quarter 13.  The written method says days divided by 7.
    wks = days // 7
    if days % 7:
        check(f"{qtr} has {days} days. Weeks in the quarter are cut from "
              f"{days / 7:.3f} to {wks}, as in SAS, which lowers every rate by "
              f"{1 - wks * 7 / days:.1%}.")
    return end, wks


def read_csv(path, names):
    """INFILE DSD MISSOVER FIRSTOBS=2, everything as text."""
    d = pd.read_csv(path, header=None, skiprows=1, dtype=str, sep=",",
                    keep_default_na=False, usecols=range(len(names)))
    d.columns = names
    return d.fillna("").apply(lambda c: c.str.strip())


def read_master(path, qend):
    """1. Store master: a stratum for every open store."""
    m = read_csv(path, ["store", "city", "state", "region", "status",
                        "opendt", "lastcnt", "awsales"])
    m = m[m["status"] != "C"].copy()
    m["opendt"] = pd.Series([mmddyy8(s) for s in m["opendt"]], m.index, dtype=object)
    m["lastcnt"] = pd.Series([mmddyy8(s) for s in m["lastcnt"]], m.index, dtype=object)
    m["awsales"] = m["awsales"].map(num)
    m["strat"] = [stratum(o, a, qend) for o, a in zip(m["opendt"], m["awsales"])]
    # never counted before: measured from the opening date
    m["lastcnt"] = pd.Series([o if l is None else l
                              for l, o in zip(m["lastcnt"], m["opendt"])],
                             m.index, dtype=object)
    blank = m.loc[[o is None for o in m["opendt"]], "store"]
    if len(blank):
        check(f"{len(blank)} open stores have no opening date ({blank.min()} to "
              f"{blank.max()}). They go in the NEW stratum, as in SAS.")
    if m["store"].duplicated().any():
        check("The store master lists a store more than once.")
    return m.sort_values("store", kind="stable")


def stratum(opendt, awsales, qend):
    # AS SAS: a missing number is lower than any other, so a store with no
    # opening date passes the "under 18 months" test and lands in NEW.
    if opendt is None or intck_month(opendt, qend) < NEWMO:
        return "NEW"
    if math.isnan(awsales):
        sys.exit("STOPPED: a store on the master has no weekly sales (AWSALES).")
    if awsales < 17500:
        return "LOW"
    if awsales < 31000:
        return "MID"
    return "HIG"           # AS SAS: the variable is three characters long


def read_counts(path):
    """2. Counts.  Book and physical are at retail."""
    rows, short, nodec = [], set(), set()
    nshort = nnodec = 0
    with open(path, encoding="latin-1", newline=None) as f:
        for line in f:
            line = line.rstrip("\n")[:80]
            store = line[0:5].strip()
            book, phys = num_10_2(line, 33), num_10_2(line, 44)
            if len(line) < 53:
                nshort += 1
                short.add(store)
            elif "." not in line[32:42] or "." not in line[43:53]:
                nnodec += 1
                nodec.add(store)
            rows.append((store, num(line[6:8]), line[9:13].strip(),
                         num(line[14:17]), mmddyy8(line[18:26]),
                         line[27:29].strip(), line[30:31], book, phys,
                         book - phys))
    if nshort:
        check(f"{nshort} count lines at {len(short)} stores stop short of column "
              f"53. Physical reads as missing and their shrink as zero, as in SAS. "
              f"Stores: {' '.join(sorted(short))}")
    if nnodec:
        check(f"{nnodec} count lines at {len(nodec)} stores have no decimal point. "
              f"They are read as cents (divided by 100), as in SAS. "
              f"Stores: {' '.join(sorted(nodec))}")
    c = pd.DataFrame(rows, columns=["store", "dept", "tag", "batch", "cntdt",
                                    "region", "stat", "book", "phys", "shr"])
    # a recounted tag comes through twice - keep the latest batch
    c = c.sort_values(["store", "dept", "tag", "batch"], kind="stable",
                      ascending=[True, True, True, False])
    return c.drop_duplicates(["store", "dept", "tag"], keep="first")


def roll_up(cnt):
    """Roll tags up to store x dept, the way the SAS data step does it.

    AS SAS: a voided tag is dropped before the first/last tests are made.
      * Void on the first tag of a department: the totals are never set back
        to zero, so the department before it is added in.
      * Void on the last tag: the department is never written out."""
    key = list(zip(cnt["store"], cnt["dept"]))
    out, carried, lost = [], [], []
    ntag, tbook, tshr = 0, 0.0, 0.0
    for i, r in enumerate(cnt.itertuples(index=False)):
        first = i == 0 or key[i - 1] != key[i]
        last = i == len(key) - 1 or key[i + 1] != key[i]
        if r.stat == "V":
            if first and not last:
                carried.append(key[i])
            if last:
                lost.append(key[i])
            continue
        if first:
            ntag, tbook, tshr = 0, 0.0, 0.0
        ntag += 1
        if not math.isnan(r.book):         # a sum statement skips missing
            tbook += r.book
        if not math.isnan(r.shr):
            tshr += r.shr
        if last:
            out.append((r.store, r.dept, r.region, r.cntdt, ntag, tbook, tshr))
    carried = [k for k in carried if k not in lost]
    if carried:
        check(f"{len(carried)} store-departments start with a voided tag and have "
              f"the department before them added in, as in SAS: {names(carried)}")
    if lost:
        check(f"{len(lost)} store-departments end with a voided tag and are left "
              f"out altogether, as in SAS: {names(lost)}")
    return pd.DataFrame(out, columns=["store", "dept", "region", "cntdt",
                                      "ntag", "tbook", "tshr"])


def names(keys):
    return " ".join(f"{s}/{d:.0f}" for s, d in keys)


def attach_master(cntsum, mst):
    """3. Counts with the store master."""
    e = cntsum.merge(mst[["store", "state", "region", "strat", "lastcnt"]],
                     on="store", how="inner", suffixes=("", "_mst"))
    # AS SAS: REGION is on both files.  In a one-to-many MERGE the master's
    # value only reaches the first department of each store; the rest keep the
    # region on the count file, which is the region on the count date.
    moved = e.loc[e["region"] != e["region_mst"], "store"].nunique()
    if moved:
        check(f"{moved} counted stores have a different region on the count file "
              f"and on the master. First department goes to the master's region, "
              f"the rest to the count file's, as in SAS.")
    first = ~e["store"].duplicated()
    e["region"] = e["region"].where(~first, e["region_mst"])
    e["wksince"] = [intck_week(a, b) for a, b in zip(e["lastcnt"], e["cntdt"])]
    return e.drop(columns=["region_mst"])


def read_sales(path, qtr):
    s = read_csv(path, ["qtr", "store", "dept", "sales"])
    s = s[s["qtr"] == qtr].copy()
    if s.empty:
        sys.exit(f"STOPPED: there are no {qtr} sales in {path}.")
    s["dept"] = s["dept"].map(num)
    s["sales"] = s["sales"].map(num)
    if s.duplicated(["store", "dept"]).any():
        sys.exit(f"STOPPED: {path} has the same store and department twice for "
                 f"{qtr}. Was the quarter added to the file twice?")
    return s[["store", "dept", "sales"]].sort_values(["store", "dept"])


def cover_and_cap(est0, sales, wks):
    """Covered sales, shrink percent, and the P5/P95 caps by department."""
    e = est0.merge(sales, on=["store", "dept"], how="left")
    e["cvsales"] = e["sales"] / wks * e["wksince"]
    bad = ~(e["cvsales"] > 0)
    if bad.any():
        check(f"{int(bad.sum())} counted store-departments have no covered sales "
              f"and are left out, as in SAS: "
              f"{names(list(zip(e['store'][bad], e['dept'][bad]))[:20])}")
    e = e[~bad].copy()
    e["pct"] = e["tshr"] / e["cvsales"]
    by = e.groupby("dept")["pct"]
    p5 = e["dept"].map(by.apply(lambda v: pctl5(v, 5)))
    p95 = e["dept"].map(by.apply(lambda v: pctl5(v, 95)))
    hi, lo = e["pct"] > p95, e["pct"] < p5
    e["capped"] = np.where(lo, -1, np.where(hi, 1, 0))
    e["shrink"] = np.where(lo, p5 * e["cvsales"],
                           np.where(hi, p95 * e["cvsales"], e["tshr"]))
    return e


def weights(est2, mst):
    """4. Weight = open stores in the stratum over stores counted."""
    strata = est2.groupby("strat").agg(
        nstores=("store", "nunique"), ntag=("ntag", "sum"),
        tshr=("tshr", "sum"), cvsales=("cvsales", "sum")).reset_index()
    strata["_total_"] = strata["strat"].map(mst["strat"].value_counts())
    strata["wt"] = strata["_total_"] / strata["nstores"]
    unseen = sorted(set(mst["strat"]) - set(strata["strat"]))
    if unseen:
        check(f"No store was counted in stratum {' '.join(unseen)}. "
              f"Those stores carry no weight.")
    return strata


def survey_ratio(est3, strata, domain=None):
    """5. PROC SURVEYMEANS, RATIO shrink / cvsales, for the whole sample or for
    each level of a domain.

    Stratified sample of stores, Taylor linearization, finite population
    correction.  A domain uses the full design: a counted store with nothing
    in the domain counts as a zero."""
    stores = est3.drop_duplicates("store").set_index("store")["strat"]
    info = strata.set_index("strat")
    df = len(stores) - stores.nunique()
    t = stats.t.ppf(0.975, df)
    groups = [(None, est3)] if domain is None else est3.groupby(domain)
    rows = []
    for level, g in groups:
        sumx = (g["wt"] * g["cvsales"]).sum()
        ratio = (g["wt"] * g["shrink"]).sum() / sumx
        resid = g["wt"] * (g["shrink"] - ratio * g["cvsales"]) / sumx
        z = resid.groupby(g["store"]).sum().reindex(stores.index, fill_value=0.0)
        var = 0.0
        for h, zh in z.groupby(stores):
            n = len(zh)
            if n > 1:
                fpc = 1 - n / info.at[h, "_total_"]
                var += fpc * n / (n - 1) * ((zh - zh.mean()) ** 2).sum()
        se = math.sqrt(var)
        rows.append((level, len(g), ratio, se, ratio - t * se, ratio + t * se))
    return pd.DataFrame(rows, columns=[domain or "level", "n", "rate", "stderr",
                                       "lowercl", "uppercl"]), df


def blend_rates(rdept, hist_path, qtr):
    """6. Credibility blend with the prior four quarters.  Full credibility
    when the 90% interval is inside +/-10% of the rate."""
    h = read_csv(hist_path, ["qtr", "dept", "rate"])
    h = h[h["qtr"] < qtr].copy()
    h["dept"], h["rate"] = h["dept"].map(num), h["rate"].map(num)
    prev = f"{int(qtr[:4]) - 1}Q4" if qtr[5] == "1" else f"{qtr[:4]}Q{int(qtr[5]) - 1}"
    if prev not in set(h["qtr"]):
        check(f"ratehist.csv has no rates for {prev}. The blend used older "
              f"quarters. Add them and run again.")
    if h.duplicated(["qtr", "dept"]).any():
        check("ratehist.csv has the same quarter and department more than once.")

    s = pd.concat([h, rdept.assign(qtr=qtr)], ignore_index=True)
    s["rate"] = rounded(s["rate"], 5)
    s = s.sort_values(["dept", "qtr"], kind="stable").reset_index(drop=True)
    # AS SAS: LAG1-LAG4 are simply the four lines above, whatever department
    # they belong to.  A department with under four prior quarters borrows the
    # last rates of the department before it.
    lags = pd.concat([s["rate"].shift(k) for k in (1, 2, 3, 4)], axis=1)
    s["prior"] = lags.mean(axis=1)                      # skips missing
    b = s[s["qtr"] == qtr].copy()
    past = h.groupby("dept").size()
    for d in b["dept"]:
        if past.get(d, 0) < 4:
            check(f"Dept {d:.0f} has {past.get(d, 0)} earlier quarters in "
                  f"ratehist.csv. The rest of its prior rate comes from the "
                  f"department listed before it, as in SAS.")
    with np.errstate(divide="ignore", invalid="ignore"):
        zz = 0.10 * b["rate"] / (1.645 * b["stderr"].replace(0.0, NAN))
    b["z"] = np.fmin(1.0, zz)
    b["brate"] = rounded(b["z"] * b["rate"] + (1 - b["z"]) * b["prior"], 5)
    return b


def accrue(blend, rall, sales, mst, cntsum, df):
    """7. Accrual on the stores that were not counted, by department."""
    unc = sales[~sales["store"].isin(cntsum["store"])].merge(
        mst[["store", "region"]], on="store", how="inner")
    udept = unc.groupby("dept", as_index=False)["sales"].sum()
    uregion = unc.groupby("region", as_index=False)["sales"].sum()

    d = blend.merge(udept.rename(columns={"sales": "usales"}), on="dept",
                    how="outer").sort_values("dept")
    d["accr"] = rounded(d["brate"] * d["usales"], 0)
    t95 = stats.t.ppf(0.95, df)
    d["accrhi"] = rounded((d["brate"] + t95 * d["z"] * d["stderr"]) * d["usales"], 0)
    if d["accr"].isna().any():
        check("A department with uncounted sales has no accrual: "
              + " ".join(f"{x:.0f}" for x in d.loc[d["accr"].isna(), "dept"]))
    total = rall.drop(columns="level").assign(
        dept=99.0, prior=NAN, z=NAN, brate=NAN, usales=d["usales"].sum(),
        accr=d["accr"].sum(), accrhi=d["accrhi"].sum())
    cols = ["dept", "n", "rate", "stderr", "lowercl", "uppercl", "prior", "z",
            "brate", "usales", "accr", "accrhi"]
    return pd.concat([d[cols], total[cols]], ignore_index=True), uregion


def split_regions(rregion, uregion, totacc):
    """Chain accrual shared out by regional rate x regional uncounted sales."""
    r = rregion.merge(uregion.rename(columns={"sales": "usales"}), on="region",
                      how="outer").sort_values("region").reset_index(drop=True)
    raw = r["rate"] * r["usales"]
    r["alloc"] = rounded(totacc * raw / raw.sum(), 0)
    last = len(r) - 1                          # last region takes the rounding
    r.loc[last, "alloc"] = totacc - r["alloc"].iloc[:last].sum()
    return r


def write_csv(d, places, cols, path):
    """%OUTCSV: round, then write the columns in the order asked for."""
    d = d[cols].copy()
    for c, p in places.items():
        d[c] = rounded(d[c], p)
    with open(path, "w", newline="\n") as f:
        f.write(",".join(cols) + "\n")
        for row in d.itertuples(index=False, name=None):
            f.write(",".join(best12(v) for v in row) + "\n")


# ==========================================================================
def run(qtr, in_dir, out_dir, hist_dir=None):
    checks.clear()
    files = {"counts": os.path.join(in_dir, f"counts_{qtr}.dat"),
             "master": os.path.join(in_dir, f"storemst_{qtr}.csv"),
             "sales": os.path.join(in_dir, f"deptsales_{qtr[:4]}.csv"),
             "history": os.path.join(hist_dir or in_dir, "ratehist.csv")}
    missing = [p for p in files.values() if not os.path.isfile(p)]
    if missing:
        sys.exit("STOPPED: cannot find\n  " + "\n  ".join(map(os.path.abspath, missing)))
    os.makedirs(out_dir, exist_ok=True)

    qend, wks = quarter_dates(qtr)
    mst = read_master(files["master"], qend)
    cntsum = roll_up(read_counts(files["counts"]))
    est0 = attach_master(cntsum, mst)
    sales = read_sales(files["sales"], qtr)
    est2 = cover_and_cap(est0, sales, wks)
    strata = weights(est2, mst)
    est3 = est2.merge(strata[["strat", "wt"]], on="strat", how="left")

    rall, df = survey_ratio(est3, strata)
    rdept, _ = survey_ratio(est3, strata, "dept")
    rregion, _ = survey_ratio(est3, strata, "region")
    blend = blend_rates(rdept, files["history"], qtr)
    dept, uregion = accrue(blend, rall, sales, mst, cntsum, df)
    totacc = dept["accr"].iloc[-1]
    region = split_regions(rregion, uregion, totacc)

    def out(name):
        return os.path.join(out_dir, f"shrink_{name}_{qtr}.csv")

    write_csv(est3.sort_values(["store", "dept"]),
              {"tbook": 2, "tshr": 2, "cvsales": 2, "pct": 5, "wt": 4},
              ["store", "dept", "state", "region", "strat", "wt", "ntag", "tbook",
               "tshr", "wksince", "cvsales", "pct", "capped"], out("detail"))
    write_csv(strata, {"tshr": 2, "cvsales": 2, "wt": 4},
              ["strat", "_total_", "nstores", "wt", "ntag", "tshr", "cvsales"],
              out("strata"))
    rates = {"rate": 5, "stderr": 6, "lowercl": 5, "uppercl": 5}
    write_csv(dept, {**rates, "prior": 5, "z": 4},
              ["dept", "n", "rate", "stderr", "lowercl", "uppercl", "prior", "z",
               "brate", "usales", "accr", "accrhi"], out("dept"))
    write_csv(region, rates,
              ["region", "n", "rate", "stderr", "lowercl", "uppercl", "usales",
               "alloc"], out("region"))

    print(f"SHRINKQ {qtr}: {est3['store'].nunique()} stores counted, "
          f"{len(est3)} store-departments, {wks} weeks")
    print(f"Chain accrual {totacc:,.0f}   high {dept['accrhi'].iloc[-1]:,.0f}   "
          f"on uncounted sales of {dept['usales'].iloc[-1]:,.0f}")
    print(f"Four files written to {os.path.abspath(out_dir)}")
    for c in checks:
        print("CHECK: " + c)


def main():
    p = argparse.ArgumentParser(description="Quarterly shrink estimate and accrual")
    p.add_argument("qtr", help="quarter to run, for example 2026Q2")
    p.add_argument("--in", dest="in_dir", default=IN_DIR, help="input folder")
    p.add_argument("--out", dest="out_dir", default=OUT_DIR, help="output folder")
    p.add_argument("--hist", dest="hist_dir", default=HIST_DIR,
                   help="folder holding ratehist.csv, if not the input folder")
    a = p.parse_args()
    qtr = a.qtr.upper()
    if not re.fullmatch(r"20\d\dQ[1-4]", qtr):
        p.error("the quarter has to look like 2026Q2")
    run(qtr, a.in_dir, a.out_dir, a.hist_dir)


if __name__ == "__main__":
    main()
