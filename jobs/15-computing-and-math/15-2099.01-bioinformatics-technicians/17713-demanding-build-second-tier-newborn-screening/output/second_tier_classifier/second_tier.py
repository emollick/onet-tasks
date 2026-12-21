#!/usr/bin/env python3
"""Second-tier classifiers for newborn screening referrals (work order SV-26-1187).

Trains one classifier per panel (C3, C5DC, C14:1, C5) from the Consortium's
release files, validates them, and writes:

    dispositions_2026.csv    the disposition file (GBNSC-P-052 section 5)
    validation_report.txt    every performance figure quoted in the memorandum
    operating_points.json    model coefficients and operating points, for change control
    development_scores.csv   cross-validated score of every development specimen

Usage:  python second_tier.py --inputs <folder with release files> --out <folder>
Needs:  Python 3.10+, numpy, pandas, openpyxl. No random numbers are left unseeded.
"""
import argparse
import json
from math import comb, exp, factorial
from pathlib import Path

import numpy as np
import pandas as pd

# ------------------------------------------------------------------ settings
PANELS = ["C3", "C5DC", "C14:1", "C5"]

# First-tier cutoffs in force for 2027 (NBS-QP-114 rev 9, NON kit).
CURRENT_CUTOFF = {"C3": 5.0, "C5DC": 0.27, "C14:1": 0.62, "C5": 0.60}
C3_C2_CUTOFF = 0.16

# Exchange site codes found to be Consortium laboratories: every X04 and X07
# record from 2018 on reproduces a Denver or Phoenix case in the referral file.
# main() checks this again on each run.
EXCHANGE_IS_OURS = {"X04": "DEN", "X07": "PHX"}

# Follow-up codes. C2, M1, U1 and U2 are never used for training.
CASE, NOT_CASE = ["C1"], ["N1", "N2"]

# Channels where the NON kit also measures a second compound of the same mass.
# These need slope + intercept when converting DER to NON, not a ratio.
SHARED_CHANNELS = ["C5DC", "C3DC"]

# Share of not-confirmed referrals in the release (release note section 2).
SAMPLING = {"C3": 1 / 2, "C5DC": 1 / 2, "C14:1": 1 / 3, "C5": 1.0}
YEARS_OF_CASES = 8                     # 2018 to 2025
DAYS_2026 = 304                        # 1 January to 31 October

RIDGE = 10 / 3                         # L2 penalty on standardised coefficients
FOLDS, REPEATS, NESTED_REPEATS = 5, 20, 5

# Panels on which the score may withdraw a referral. C14:1 and C5DC are False:
# repeat specimens from affected infants are often within limits on those panels,
# so a wrong REPEAT would close the file on an affected infant.
REPEAT_ALLOWED = {"C3": True, "C5DC": False, "C14:1": False, "C5": True}


def features(d, panel):
    """Natural-log features on the common (NON) scale, chosen in advance."""
    g = lambda c: np.log(d[c + "_h"].astype(float) + 0.002)
    if panel == "C3":
        f = {"C3": g("C3"), "C3/C2": g("C3") - g("C2"), "C3/C16": g("C3") - g("C16"),
             "C0": g("C0"), "MET": g("MET"), "C5": g("C5"), "C4": g("C4"),
             "LEU*VAL": g("LEU") + g("VAL")}
    elif panel == "C5DC":
        f = {"C5DC": g("C5DC"), "C5DC/C8": g("C5DC") - g("C8"),
             "C5DC/C16": g("C5DC") - g("C16"), "C0": g("C0"),
             "C4DC": g("C4DC"), "C12": g("C12")}
    elif panel == "C14:1":
        f = {"C14:1": g("C14:1"), "C14:1/C2": g("C14:1") - g("C2"),
             "C14:1/C12:1": g("C14:1") - g("C12:1"), "C14:1/C16": g("C14:1") - g("C16"),
             "C0": g("C0"), "C14:2": g("C14:2"), "C18:1": g("C18:1")}
    else:
        f = {"C5": g("C5"), "C5/C0": g("C5") - g("C0"), "C5/C3": g("C5") - g("C3"),
             "C5/C4": g("C5") - g("C4"), "C0": g("C0")}
    return pd.DataFrame(f)


# ------------------------------------------------------------------ the model
class Ridge2Class:
    """Logistic regression, L2 penalty, the two classes given equal total weight."""

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, float)
        self.mean, self.sd = X.mean(0), X.std(0)
        Z = np.c_[np.ones(len(X)), (X - self.mean) / self.sd]
        w = np.where(y == 1, len(y) / (2 * y.sum()), len(y) / (2 * (1 - y).sum()))
        pen = np.r_[0.0, np.full(X.shape[1], RIDGE)]
        b = np.zeros(Z.shape[1])
        for _ in range(100):
            p = 1 / (1 + np.exp(-np.clip(Z @ b, -35, 35)))
            grad = Z.T @ (w * (y - p)) - pen * b
            step = np.linalg.solve((Z * (w * p * (1 - p))[:, None]).T @ Z + np.diag(pen), grad)
            b += step * min(1, 5 / np.abs(step).max())
            if np.abs(step).max() < 1e-9:
                break
        self.b = b
        return self

    def score(self, X):
        Z = (np.asarray(X, float) - self.mean) / self.sd
        return 1 / (1 + np.exp(-np.clip(self.b[0] + Z @ self.b[1:], -35, 35)))


def folds(y, k, rng):
    f = np.empty(len(y), int)
    for c in (0, 1):
        i = rng.permutation(np.where(y == c)[0])
        f[i] = np.arange(len(i)) % k
    return f


def cv_scores(X, y, repeats, seed=1187):
    rng, total = np.random.default_rng(seed), np.zeros(len(y))
    for _ in range(repeats):
        f = folds(y, FOLDS, rng)
        for k in range(FOLDS):
            total[f == k] += Ridge2Class().fit(X[f != k], y[f != k]).score(X[f == k])
    return total / repeats


def operating_point(scores, y):
    """Half the odds of the lowest-scoring confirmed case: no case missed, plus margin."""
    s = scores[y == 1].min()
    odds = s / (1 - s) / 2
    return round(odds / (1 + odds), 3)


# ------------------------------------------------------------------ statistics
def binom_cdf(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


def solve(f, lo=0.0, hi=1.0):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) else (lo, mid)
    return (lo + hi) / 2


def lower95(k, n):
    """One-sided 95% lower confidence limit (exact binomial) for k of n."""
    return 0.0 if k == 0 else solve(lambda p: 1 - binom_cdf(k - 1, n, p) < 0.05)


def poisson_limits(k):
    """95% limits for the mean of a Poisson count (cases are few, so rates are uncertain)."""
    cdf = lambda n, m: sum(exp(-m) * m**i / factorial(i) for i in range(n + 1))
    return solve(lambda m: 1 - cdf(k - 1, m) < 0.025, 0, 200), solve(lambda m: cdf(k, m) > 0.025, 0, 200)


def auc(pos, neg):
    pos, neg = np.asarray(pos)[:, None], np.asarray(neg)[None, :]
    return float(((pos > neg) + 0.5 * (pos == neg)).mean())


# ------------------------------------------------------------------ data
def quarter(date):
    return f"{date[:4]}Q{(int(date[5:7]) - 1) // 3 + 1}"


def load(folder):
    folder = Path(folder)
    ref = pd.read_csv(folder / "referrals_2018_2025.csv")
    new = pd.read_csv(folder / "referrals_2026.csv")
    log = pd.read_csv(folder / "followup_status_log.csv")
    exch = pd.read_csv(folder / "case_exchange_export.csv")
    med = pd.read_csv(folder / "population_medians.csv")
    book = pd.ExcelFile(folder / "kit_bridging_denver_2023.xlsx")
    der, non = book.parse("DER"), book.parse("NON")
    if not (der.SAMPLE_ID == non.SAMPLE_ID).all():
        raise SystemExit("Bridging workbook: DER and NON sheets are not in the same order")

    # A file can be reopened, so the status that counts is the latest one.
    log["ROW"] = range(len(log))
    log = log.sort_values(["REFERRAL_ID", "STATUS_DATE", "ROW"])
    ref = ref.merge(log.groupby("REFERRAL_ID").last()[["STATUS", "DX_TEXT"]],
                    left_on="REFERRAL_ID", right_index=True, how="left")
    if ref.STATUS.isna().any():
        raise SystemExit("A referral has no follow-up status")
    history = log.groupby("REFERRAL_ID").STATUS.agg(list)
    reopened = [i for i, h in history.items() if h[-1] == "C1" and "N1" in h]

    analytes = list(med.columns[4:])
    ref["SOURCE"], ref["PERIOD"] = "own", ref.COLLECT_DATE.map(quarter)
    new["SOURCE"], new["PERIOD"], new["STATUS"] = "2026", new.COLLECT_DATE.map(quarter), ""
    exch["SOURCE"], exch["PERIOD"], exch["STATUS"] = "exchange", exch.YEAR.astype(str), "C1"
    exch = exch.rename(columns={"CASE_NO": "REFERRAL_ID", "SITE": "LAB", "DIAGNOSIS": "DX_TEXT"})
    exch["SPECIMEN_NO"] = 1

    # Exchange records that are our own cases under a site code.
    own = ref[(ref.SPECIMEN_NO == 1) & (ref.STATUS == "C1")]
    dup = {}
    for i, e in exch.iterrows():
        v = e[analytes].astype(float)
        c = own[(own.PANEL == e.PANEL) & (own.COLLECT_DATE.str[:4] == str(e.YEAR)) & (own.KIT == e.KIT)]
        for j, o in c.iterrows():
            step = np.where(v >= 20, 0.6, np.where(v > 1, 0.06, 0.0051))
            gap = np.abs(o[analytes].astype(float) - v)
            if (gap <= step)[v.notna()].mean() > 0.95:
                dup[i] = (e.LAB, o.LAB)
    return dict(ref=ref, new=new, exch=exch.drop(index=list(dup)), med=med, der=der, non=non,
                analytes=analytes, reopened=reopened, duplicates=list(dup.values()))


def bridge(der, non, analytes):
    """DER -> NON conversion from the Denver paired specimens: (slope, intercept)."""
    real = (der.TYPE == "Patient").values
    out = {}
    for c in analytes:
        x, y = der[c].values.astype(float), non[c].values.astype(float)
        if c in SHARED_CHANNELS:
            # C5DC: the enriched pools are the only pairs at disease level, so keep them.
            use = np.ones(len(x), bool) if c == "C5DC" else real
            A = np.c_[x, np.ones(len(x))][use] / y[use, None]
            out[c] = tuple(np.linalg.lstsq(A, np.ones(use.sum()), rcond=None)[0])
        else:
            out[c] = (float(np.exp(np.log(y / x)[real].mean())), 0.0)
    return out


def harmonise(d, db):
    """Put every value on one scale: NON kit, pooled Consortium median.

    1. divide by the laboratory's own median for that kit and quarter (year, for Exchange sites);
    2. DER values only: multiply back to Denver DER, convert with the bridging study, and
       divide by the Denver NON median;
    3. multiply by the pooled NON median so the numbers read as umol/L.
    """
    an, med = db["analytes"], db["med"]
    table = med.set_index(["LAB", "PERIOD", "KIT"])[an]
    missing = [k for k in set(zip(d.LAB, d.PERIOD, d.KIT)) if k not in table.index]
    if missing:
        raise SystemExit(f"No population medians for {missing}")
    v = d[an].astype(float).values / table.loc[list(zip(d.LAB, d.PERIOD, d.KIT))].values
    b = bridge(db["der"], db["non"], an)
    den_der, den_non = table.loc[("DEN", "2023Q2", "DER")], table.loc[("DEN", "2023Q3", "NON")]
    pooled = med[(med.KIT == "NON") & ~med.LAB.str.startswith("X")][an].median()
    is_der = (d.KIT == "DER").values
    for j, c in enumerate(an):
        v[is_der, j] = (v[is_der, j] * den_der[c] * b[c][0] + b[c][1]) / den_non[c]
    h = pd.DataFrame(v * pooled.values, columns=[c + "_h" for c in an], index=d.index)
    return pd.concat([d, h], axis=1), b


def meets_current_cutoff(d):
    """Would this infant be referred in 2027?

    Our own NON results are read as reported. DER results, and all Exchange
    results (whose raw scale is not ours), are read after conversion.
    """
    as_reported = ((d.KIT == "NON") & (d.SOURCE != "exchange")).values
    val = {c: np.where(as_reported, d[c], d[c + "_h"]) for c in PANELS + ["C2"]}
    out = np.zeros(len(d), bool)
    for p in PANELS:
        ok = val[p] >= CURRENT_CUTOFF[p]
        if p == "C3":
            ok = ok & (val["C3"] / val["C2"] >= C3_C2_CUTOFF)
        out |= (d.PANEL == p).values & ok
    return out


def first_tier_limits(d):
    """Within or outside the limits in force on the date of collection."""
    der, old = d.KIT == "DER", d.COLLECT_DATE < "2024-07-01"
    c3 = np.where(der, (d.C3 >= 5.9) & (d.C3 / d.C2 >= 0.18),
                  np.where(old, (d.C3 >= 4.6) & (d.C3 / d.C2 >= 0.15), (d.C3 >= 5.0) & (d.C3 / d.C2 >= 0.16)))
    c5dc = d.C5DC >= np.where(der, 0.18, np.where(d.COLLECT_DATE < "2025-01-01", 0.25, 0.27))
    c141 = d["C14:1"] >= np.where(der, 0.52, np.where(old, 0.56, 0.62))
    c5 = d.C5 >= np.where(der, 0.65, 0.60)
    return np.select([d.PANEL == "C3", d.PANEL == "C5DC", d.PANEL == "C14:1"], [c3, c5dc, c141], c5).astype(bool)


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    lines = []
    say = lambda *s: (lines.append(" ".join(map(str, s))), print(*s))

    db = load(a.inputs)
    say("SECOND-TIER CLASSIFIERS: VALIDATION REPORT (SV-26-1187)\n")
    found = pd.Series(db["duplicates"]).value_counts()
    say("Exchange records identical to one of our own cases, removed:", sum(found))
    for (site, lab), n in found.items():
        if EXCHANGE_IS_OURS.get(site) != lab:
            raise SystemExit(f"Unexpected site match {site} = {lab}: review before use")
        say(f"  {site} = {lab}: {n}")
    say("Referrals closed N1, later reopened and confirmed:", ", ".join(db["reopened"]))

    everything = pd.concat([db["ref"], db["exch"], db["new"]], ignore_index=True)
    everything, b = harmonise(everything, db)
    say("DER to NON for C5DC: NON = %.3f x DER + %.3f" % b["C5DC"])
    everything["CURRENT"] = meets_current_cutoff(everything)
    everything["PROGRAM"] = everything.LAB.replace(EXCHANGE_IS_OURS)

    # ---- is a repeat specimen a safe fallback?
    two = everything[(everything.SOURCE == "own") & (everything.SPECIMEN_NO == 2) & (everything.STATUS.isin(["C1", "M1", "C2"]))]
    two = two.assign(OUT=first_tier_limits(two))
    say("\nRepeat specimens from infants with a confirmed condition: still outside first-tier limits")
    for (p, st, dx), g in two.groupby(["PANEL", "STATUS", "DX_TEXT"]):
        say(f"  {p:6s}{st}  {dx:46s}{g.OUT.sum():3d} of {len(g)}")

    model, op, dev, results = {}, {}, [], {}
    for p in PANELS:
        s = everything[(everything.PANEL == p) & (everything.SPECIMEN_NO == 1)]
        # Cases that would not be referred under the 2027 cutoffs never reach the second tier.
        case = s.STATUS.isin(CASE) & s.CURRENT
        neg = s.STATUS.isin(NOT_CASE)
        tr = s[(case | neg)].copy()
        X, y = features(tr, p).values, tr.STATUS.isin(CASE).astype(int).values
        tr["CV_SCORE"] = cv_scores(X, y, REPEATS)
        op[p] = operating_point(tr.CV_SCORE.values, y)
        model[p] = Ridge2Class().fit(X, y)

        # Nested check: operating point set without sight of the infants it is tried on.
        rng, kept, yld = np.random.default_rng(52), [], []
        for _ in range(NESTED_REPEATS):
            f, k1, r0 = folds(y, FOLDS, rng), 0, 0
            for k in range(FOLDS):
                i, o = f != k, f == k
                cut = operating_point(cv_scores(X[i], y[i], 3), y[i])
                sc = Ridge2Class().fit(X[i], y[i]).score(X[o])
                k1 += (sc[y[o] == 1] >= cut).sum()
                r0 += (sc[y[o] == 0] < cut).sum()
            kept.append(int(k1)); yld.append(r0 / (y == 0).sum())
        # Leave one screening program out at a time.
        lo_kept = lo_n = 0
        for g in sorted(set(tr.PROGRAM[y == 1])):
            o = (tr.PROGRAM == g).values
            cut = operating_point(cv_scores(X[~o], y[~o], 3), y[~o])
            sc = Ridge2Class().fit(X[~o], y[~o]).score(X[o])
            lo_kept += int((sc[y[o] == 1] >= cut).sum()); lo_n += int(y[o].sum())

        n_case, own = int(y.sum()), (tr.SOURCE == "own").values
        live = own & tr.CURRENT.values & (tr.KIT == "NON").values
        hist = tr[live & (y == 0)]
        m1 = s[(s.STATUS == "M1") & s.CURRENT & (s.KIT == "NON")]
        m1s = model[p].score(features(m1, p)) if len(m1) else np.array([])
        n26 = everything[everything.SOURCE.eq("2026") & everything.PANEL.eq(p)]
        s26 = np.round(model[p].score(features(n26, p)), 4)
        rep26 = int((s26 < op[p]).sum())
        own_cases = s[(s.SOURCE == "own") & (s.STATUS == "C1")]
        rate = int(own_cases.CURRENT.sum()) / YEARS_OF_CASES
        yr = 365 / DAYS_2026
        ref_yr, av_yr = len(n26) * yr, rep26 * yr
        low = lower95(n_case, n_case)

        say(f"\n{'=' * 78}\nPANEL {p}    operating point {op[p]}")
        say(f"Confirmed cases used: {n_case} ({int(own[y == 1].sum())} own, {int((~own)[y == 1].sum())} Exchange); "
            f"set aside because below the 2027 cutoff: {int((s.STATUS.isin(CASE) & ~s.CURRENT).sum())} "
            f"({int((~own_cases.CURRENT).sum())} own)")
        say(f"Unaffected referrals used: {int((y == 0).sum())}")
        say(f"AUC, cross-validated: all {auc(tr.CV_SCORE[y == 1], tr.CV_SCORE[y == 0]):.3f}; "
            f"own infants on NON kit {auc(tr.CV_SCORE[live & (y == 1)], tr.CV_SCORE[live & (y == 0)]):.3f} "
            f"({int((live & (y == 1)).sum())} cases)")
        say("Lowest-scoring cases:", "; ".join(f"{q.REFERRAL_ID} {q.DX_TEXT} {q.CV_SCORE:.3f}"
            for q in tr[y == 1].nsmallest(4, "CV_SCORE").itertuples()))
        say(f"Cases retained at operating point: {int((tr.CV_SCORE[y == 1] >= op[p]).sum())} of {n_case}. "
            f"95% lower limit {low:.1%} (4.1 needs 99%; 299 of 299 would be the minimum)")
        say(f"  operating point re-set in each fold: {min(kept)} to {max(kept)} of {n_case}; yield {np.mean(yld):.0%}")
        say(f"  each screening program left out in turn: {lo_kept} of {lo_n}")
        say(f"Yield, historical N1+N2, NON kit, 2027 cutoffs: {int((hist.CV_SCORE < op[p]).sum())} of {len(hist)} = {(hist.CV_SCORE < op[p]).mean():.0%}")
        if len(m1):
            t = (hist.CV_SCORE < op[p]).sum() + (m1s < op[p]).sum()
            say(f"  maternal conditions (M1) given REPEAT: {int((m1s < op[p]).sum())} of {len(m1)}; yield counting M1 as false positive {t / (len(hist) + len(m1)):.0%}")
        for st in ("C2", "U1", "U2"):
            q = s[s.STATUS == st]
            if len(q):
                say(f"  {st}: {int((model[p].score(features(q, p)) < op[p]).sum())} of {len(q)} below operating point")
        fp26 = len(n26) - rate / yr
        say(f"2026 file: {rep26} of {len(n26)} score below operating point ({rep26 / fp26:.0%} of expected false positives)")
        say(f"  per year: {ref_yr:.0f} referrals, {av_yr:.0f} avoided, {ref_yr - av_yr:.0f} retained")
        say(f"  own cases meeting 2027 cutoffs: {rate:.1f} a year; predictive value today {rate / ref_yr:.1%}, with second tier {rate / (ref_yr - av_yr):.1%}")
        plo, phi = (v / YEARS_OF_CASES / (ref_yr - av_yr) for v in poisson_limits(int(own_cases.CURRENT.sum())))
        say(f"  95% range for that predictive value, from the number of own cases: {plo:.0%} to {phi:.0%}")
        c40 = np.quantile(hist.CV_SCORE, 0.40)
        say(f"  to reach 40% historical yield the operating point would be {c40:.3f}, missing {int((tr.CV_SCORE[y == 1] < c40).sum())} of {n_case} cases")
        for y0 in (2023, 2024, 2025):
            q = s[(s.SOURCE == "own") & s.COLLECT_DATE.astype(str).str.startswith(str(y0))]
            conf = q.STATUS.eq("C1").sum()
            say(f"  referrals {y0}, scaled for sampling: {conf + (len(q) - conf) / SAMPLING[p]:.0f}")
        if p == "C3":
            # REPEAT falls only on infants receiving parenteral nutrition, where few cases are
            # known. Give every other case the shift seen between M1 infants with and without it.
            an = [c + "_h" for c in db["analytes"]]
            allm1 = s[s.STATUS == "M1"]
            t, u = allm1[allm1.NICU_TPN == "Y"], allm1[allm1.NICU_TPN == "N"]
            say(f"  own C3 cases receiving parenteral nutrition: {int((tr[y == 1].NICU_TPN == 'Y').sum())}, "
                f"retained {int((tr[(y == 1)].query('NICU_TPN == \"Y\"').CV_SCORE >= op[p]).sum())}")
            c = tr[(y == 1) & (tr.NICU_TPN != "Y")].copy()
            c[an] = c[an].astype(float) * np.exp(np.log(t[an].astype(float)).mean() - np.log(u[an].astype(float)).mean())
            z = model[p].score(features(c, p))
            say(f"  other cases after adding the shift seen with parenteral nutrition ({len(t)} v {len(u)} M1 infants): "
                f"{int((z >= op[p]).sum())} of {len(z)} retained, lowest score {z.min():.3f}")
        dev.append(tr[["REFERRAL_ID", "PANEL", "SOURCE", "LAB", "KIT", "STATUS", "DX_TEXT", "CURRENT", "CV_SCORE"]])

    # ---- C5: what changed in 2026
    say(f"\n{'=' * 78}\nC5 REFERRALS BY PARENTERAL NUTRITION AT COLLECTION")
    c5 = everything[(everything.PANEL == "C5") & (everything.SPECIMEN_NO == 1) & everything.SOURCE.isin(["own", "2026"])]
    c5 = c5[c5.COLLECT_DATE >= "2023"]
    say(pd.crosstab([c5.COLLECT_DATE.str[:4], c5.STATUS.replace("", "withheld")], c5.NICU_TPN).to_string())
    m5 = db["med"][(db["med"].KIT == "NON") & db["med"].PERIOD.str.match(r"202[56]Q")]
    say("Routine C5 medians, NON kit:\n" + m5.pivot(index="PERIOD", columns="LAB", values="C5").round(4).to_string())

    # ---- C14:1: effect of the July 2024 cutoff change
    v = everything[(everything.PANEL == "C14:1") & (everything.SPECIMEN_NO == 1) & (everything.STATUS == "C1") & (everything.SOURCE == "own")]
    w = v[(v.KIT == "NON") & (v.COLLECT_DATE < "2024-07-01")]
    say(f"\nVLCAD cases found on the NON kit before 1 July 2024: {len(w)}; below today's 0.62 cutoff: {(w['C14:1'] < 0.62).sum()}")
    say("VLCAD cases by year:", v.COLLECT_DATE.str[:4].value_counts().sort_index().to_dict())

    # ---- dispositions
    new = everything[everything.SOURCE == "2026"].copy()
    new["SCORE"] = np.nan
    for p in PANELS:
        q = new[new.PANEL == p]
        X = features(q, p)
        ok = np.isfinite(X).all(axis=1).values & (q.KIT == "NON").values
        new.loc[q.index[ok], "SCORE"] = np.round(model[p].score(X[ok]), 4)

    def decide(r):
        if np.isnan(r.SCORE):
            return "RETAIN", "Cannot be scored; referral stands"
        below = r.SCORE < op[r.PANEL]
        if below and REPEAT_ALLOWED[r.PANEL]:
            return "REPEAT", f"{r.PANEL} score below operating point {op[r.PANEL]}; unaffected pattern"
        if r.PANEL == "C14:1":
            return "RETAIN", "Score not relied on; repeat is often normal in VLCAD deficiency"
        if r.PANEL == "C5DC" and below:
            return "RETAIN", "Low score, but repeat can be normal in low-excretor GA-I"
        if r.PANEL == "C5":
            return "RETAIN", "Isolated high C5; IVA cannot be excluded from this specimen"
        return "RETAIN", "Score at or above operating point"

    new[["DISPOSITION", "REASON"]] = [decide(r) for r in new.itertuples()]
    final = new[["REFERRAL_ID", "PANEL", "SCORE", "DISPOSITION", "REASON"]]
    src = db["new"]
    assert list(final.REFERRAL_ID) == list(src.REFERRAL_ID) and list(final.PANEL) == list(src.PANEL)
    assert final.REASON.str.len().max() <= 80 and final.DISPOSITION.isin(["RETAIN", "REPEAT"]).all()
    final.to_csv(out / "dispositions_2026.csv", index=False, encoding="utf-8", lineterminator="\n")
    say("\nDISPOSITIONS\n" + pd.crosstab(final.PANEL, final.DISPOSITION, margins=True).to_string())
    say("C3 and C5 by parenteral nutrition:\n" + pd.crosstab([new.PANEL, new.NICU_TPN], new.DISPOSITION).loc[["C3", "C5"]].to_string())

    (out / "validation_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    pd.concat(dev).round(4).to_csv(out / "development_scores.csv", index=False)
    (out / "operating_points.json").write_text(json.dumps({p: {
        "operating_point": op[p], "repeat_allowed": REPEAT_ALLOWED[p], "intercept": round(model[p].b[0], 6),
        "features": {f: {"coef": round(c, 6), "mean": round(m, 6), "sd": round(q, 6)} for f, c, m, q in
                     zip(features(new[:1], p).columns, model[p].b[1:], model[p].mean, model[p].sd)}}
        for p in PANELS}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
