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
FOLDS, REPEATS, NESTED_REPEATS = 5, 20, 100

# Panels on which the score may withdraw a referral. C14:1 and C5DC are False:
# repeat specimens from affected infants are often within limits on those panels,
# so a wrong REPEAT would close the file on an affected infant.
REPEAT_ALLOWED = {"C3": True, "C5DC": False, "C14:1": False, "C5": True}

# Panels on which REPEAT also requires parenteral nutrition at collection
# (NICU_TPN = Y). N or blank means the referral stands, whatever the score.
# Hospital status is not in the referral file: staff must check it themselves.
REPEAT_NEEDS_TPN = {"C3", "C5"}

# Donor red cells can distort the result and no confirmed case is recorded as
# transfused, so on these panels TRANSFUSED = Y or blank also means the referral stands.
REPEAT_NEEDS_NO_TRANSFUSION = {"C3", "C5"}

# Panels whose operating point is set from confirmed cases as they would look on
# parenteral nutrition, because REPEAT falls only on infants receiving it.
POINT_SET_ON_TPN = {"C3"}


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


def cv_scores(X, y, repeats, seed=1187, X_score=None):
    """Mean score of each infant from models fitted without that infant.

    X_score: altered features to score in place of X (the models still learn from X).
    """
    X_score = X if X_score is None else X_score
    rng, total = np.random.default_rng(seed), np.zeros(len(y))
    for _ in range(repeats):
        f = folds(y, FOLDS, rng)
        for k in range(FOLDS):
            total[f == k] += Ridge2Class().fit(X[f != k], y[f != k]).score(X_score[f == k])
    return total / repeats


def operating_point(scores, y):
    """Half the odds of the lowest-scoring confirmed case, to three decimals.

    By construction no case in `scores` falls below it, so sensitivity has to be
    judged on cases that were not used to set it (the re-set check in main).
    """
    return half_odds(scores[y == 1].min())


def half_odds(s):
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


def quarter_before(period):
    year, q = int(period[:4]), int(period[5])
    return f"{year - (q == 1)}Q{4 if q == 1 else q - 1}"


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

    If the quarter of collection has no median yet (a referral scored in service, before
    the quarter has ended), the same laboratory's median for the quarter before is used.
    The script stops if that is missing too.
    """
    an, med = db["analytes"], db["med"]
    table = med.set_index(["LAB", "PERIOD", "KIT"])[an]
    d = d.copy()
    d["PERIOD"] = [quarter_before(q) if "Q" in q and (lab, q, kit) not in table.index else q
                   for lab, q, kit in zip(d.LAB, d.PERIOD, d.KIT)]
    missing = sorted({k for k in zip(d.LAB, d.PERIOD, d.KIT) if k not in table.index})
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


def may_repeat(d, panel):
    """Infants the parenteral-nutrition and transfusion rules allow to be given REPEAT."""
    ok = np.ones(len(d), bool)
    if panel in REPEAT_NEEDS_TPN:
        ok &= (d.NICU_TPN == "Y").values
    if panel in REPEAT_NEEDS_NO_TRANSFUSION:
        ok &= (d.TRANSFUSED == "N").values
    return ok


def nutrition_shifts(c3, columns):
    """Three estimates of what parenteral nutrition does to each marker (log scale).

    Each compares C3 infants with and without it: maternal B12 deficiency, unaffected,
    and our own confirmed cases. The first holds the infant's condition most nearly fixed
    and is used to set the operating point; all three are used to test it.
    """
    own = c3[c3.SOURCE == "own"]
    groups = {"maternal-B12 infants": own[own.STATUS == "M1"],
              "unaffected infants": own[own.STATUS.isin(NOT_CASE)],
              "own confirmed cases": own[own.STATUS.isin(CASE) & own.CURRENT]}
    out = {}
    for name, g in groups.items():
        on, off = g[g.NICU_TPN == "Y"], g[g.NICU_TPN == "N"]
        mean = lambda q: np.log(q[columns].astype(float)).mean()
        out[name] = (mean(on) - mean(off), len(on), len(off))
    return out


def on_nutrition(d, y, shift):
    """Confirmed cases not known to be on parenteral nutrition, altered as if they were."""
    d, who = d.copy(), (y == 1) & (d.NICU_TPN != "Y").values
    d[shift.index] = d[shift.index].astype(float)
    d.loc[who, shift.index] = d.loc[who, shift.index] * np.exp(shift)
    return d, who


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
    collected = everything.PERIOD
    everything, b = harmonise(everything, db)
    for (lab, q), n in everything[everything.PERIOD != collected].groupby(["LAB", "PERIOD"]).size().items():
        say(f"No median yet for the quarter of collection: {n} {lab} specimens scored with {q}")
    say("DER to NON for C5DC: NON = %.3f x DER + %.3f" % b["C5DC"])
    everything["CURRENT"] = meets_current_cutoff(everything)
    everything["SITE"] = everything.LAB.replace(EXCHANGE_IS_OURS)   # laboratory or Exchange site
    our_labs = set(db["ref"].LAB)

    # ---- is a repeat specimen a safe fallback?
    two = everything[(everything.SOURCE == "own") & (everything.SPECIMEN_NO == 2) & (everything.STATUS.isin(["C1", "M1", "C2"]))]
    two = two.assign(OUT=first_tier_limits(two))
    say("\nRepeat specimens from infants with a confirmed condition: still outside first-tier limits")
    for (p, st, dx), g in two.groupby(["PANEL", "STATUS", "DX_TEXT"]):
        tpn = g.NICU_TPN == "Y"
        say(f"  {p:6s}{st}  {dx:46s}{g.OUT.sum():3d} of {len(g):2d}   (on parenteral nutrition: {g.OUT[tpn].sum()} of {tpn.sum()})")

    shifts = nutrition_shifts(everything[(everything.PANEL == "C3") & (everything.SPECIMEN_NO == 1)],
                              [c + "_h" for c in db["analytes"]])
    say("\nEffect of parenteral nutrition, with v without, C3 panel (ratio of geometric means)")
    for name, (v, n_on, n_off) in shifts.items():
        say(f"  {name:22s}{n_on:4d} v {n_off:3d}   " + "  ".join(f"{c} x{np.exp(v[c + '_h']):.2f}" for c in ("C0", "C2", "C3", "C5", "MET")))

    model, op, dev, results = {}, {}, [], {}
    for p in PANELS:
        s = everything[(everything.PANEL == p) & (everything.SPECIMEN_NO == 1)]
        # Cases that would not be referred under the 2027 cutoffs never reach the second tier.
        case = s.STATUS.isin(CASE) & s.CURRENT
        neg = s.STATUS.isin(NOT_CASE)
        tr = s[(case | neg)].copy()
        X, y = features(tr, p).values, tr.STATUS.isin(CASE).astype(int).values
        tr["CV_SCORE"] = cv_scores(X, y, REPEATS)
        # X_set holds the values the operating point is set from.
        X_set = X
        if p in POINT_SET_ON_TPN:
            X_set = features(on_nutrition(tr, y, shifts["maternal-B12 infants"][0])[0], p).values
        op[p] = operating_point(cv_scores(X, y, REPEATS, X_score=X_set), y)
        model[p] = Ridge2Class().fit(X, y)

        # Nested check: operating point set without sight of the infants it is tried on.
        rng, kept, kept_tpn, yld = np.random.default_rng(52), [], [], []
        allowed = may_repeat(tr, p)
        for _ in range(NESTED_REPEATS):
            f, k1, k2, r0 = folds(y, FOLDS, rng), 0, 0, 0
            for k in range(FOLDS):
                i, o = f != k, f == k
                cut = operating_point(cv_scores(X[i], y[i], 3, X_score=X_set[i]), y[i])
                fit = Ridge2Class().fit(X[i], y[i])
                sc = fit.score(X[o])
                k1 += (sc[y[o] == 1] >= cut).sum()
                k2 += (fit.score(X_set[o])[y[o] == 1] >= cut).sum()
                r0 += ((sc < cut) & allowed[o] & (y[o] == 0)).sum()
            kept.append(int(k1)); kept_tpn.append(int(k2)); yld.append(r0 / (y == 0).sum())

        def left_out(o):
            """Cases retained among those in o, by a model and operating point set without o."""
            cut = operating_point(cv_scores(X[~o], y[~o], 3, X_score=X_set[~o]), y[~o])
            return int((Ridge2Class().fit(X[~o], y[~o]).score(X[o])[y[o] == 1] >= cut).sum())

        # Leave one laboratory or Exchange site out at a time, then all our own cases together.
        sites = sorted(set(tr.SITE[y == 1]))
        lo_kept = sum(left_out((tr.SITE == g).values) for g in sites)
        ours = tr.SITE.isin(our_labs).values & (y == 1)
        ours_kept = left_out(ours)

        n_case, own = int(y.sum()), (tr.SOURCE == "own").values
        live = own & tr.CURRENT.values & (tr.KIT == "NON").values
        hist = tr[live & (y == 0)]
        hist_rep = int(((hist.CV_SCORE < op[p]) & may_repeat(hist, p)).sum())
        m1 = s[(s.STATUS == "M1") & s.CURRENT & (s.KIT == "NON")]
        m1s = model[p].score(features(m1, p)) if len(m1) else np.array([])
        n26 = everything[everything.SOURCE.eq("2026") & everything.PANEL.eq(p)]
        s26 = np.round(model[p].score(features(n26, p)), 4)
        rep26 = int(((s26 < op[p]) & may_repeat(n26, p)).sum())
        own_cases = s[(s.SOURCE == "own") & (s.STATUS == "C1")]
        rate = int(own_cases.CURRENT.sum()) / YEARS_OF_CASES
        yr = 365 / DAYS_2026
        ref_yr, av_yr = len(n26) * yr, rep26 * yr
        mid = int(np.median(kept))
        low_mid, low = lower95(mid, n_case), lower95(min(kept), n_case)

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
        say(f"Cases retained at operating point: {int((tr.CV_SCORE[y == 1] >= op[p]).sum())} of {n_case}, "
            f"by construction: the point was set below the lowest of these same cases"
            + (", altered as if on parenteral nutrition" if p in POINT_SET_ON_TPN else ""))
        tally = lambda v: ", ".join(f"{k} in {n}" for k, n in sorted(pd.Series(v).value_counts().items(), reverse=True))
        say(f"  operating point re-set in each fold, without the cases tried on it: typically {mid}, "
            f"at worst {min(kept)} of {n_case} in {NESTED_REPEATS} random splits; yield {np.mean(yld):.0%}")
        say(f"    cases retained, by number of splits: {tally(kept)}")
        if p in POINT_SET_ON_TPN:
            say(f"    same, with the cases tried also altered as if on parenteral nutrition: {tally(kept_tpn)}")
        say(f"  95% lower limit on sensitivity: {low_mid:.1%} from the typical split ({mid} of {n_case}), "
            f"{low:.1%} from the worst ({min(kept)} of {n_case}) "
            f"(4.1 needs 99%; 299 of 299 would be the minimum)")
        say(f"  each laboratory or Exchange site left out in turn: {lo_kept} of {n_case} ({len(sites)} sites)")
        say(f"  all Consortium cases left out together, learning from the other sites' cases: {ours_kept} of {int(ours.sum())}")
        say(f"Yield, historical N1+N2, NON kit, 2027 cutoffs: {hist_rep} of {len(hist)} = {hist_rep / len(hist):.0%}")
        if p in REPEAT_NEEDS_TPN:
            off = hist[hist.NICU_TPN != "Y"]
            say(f"  not on parenteral nutrition, so RETAIN whatever the score: {len(off)}, of which "
                f"{int((off.CV_SCORE < op[p]).sum())} score below the operating point")
        if len(m1):
            m1_rep = int(((m1s < op[p]) & may_repeat(m1, p)).sum())
            t = hist_rep + m1_rep
            say(f"  maternal conditions (M1) given REPEAT: {m1_rep} of {len(m1)}; yield counting M1 as false positive {t / (len(hist) + len(m1)):.0%}")
        for st in ("C2", "U1", "U2"):
            q = s[s.STATUS == st]
            if len(q):
                say(f"  {st}: {int((model[p].score(features(q, p)) < op[p]).sum())} of {len(q)} below operating point")
        fp26 = len(n26) - rate / yr
        say(f"2026 file: {rep26} of {len(n26)} score below operating point{', are on parenteral nutrition and were not transfused' if p in REPEAT_NEEDS_TPN else ''} ({rep26 / fp26:.0%} of expected false positives)")
        say(f"  per year: {ref_yr:.0f} referrals, {av_yr:.0f} avoided, {ref_yr - av_yr:.0f} retained")
        say(f"  own cases meeting 2027 cutoffs: {rate:.1f} a year; predictive value today {rate / ref_yr:.1%}, with second tier {rate / (ref_yr - av_yr):.1%}")
        say("  affected infants missed if true sensitivity were only that lower limit: " + "; ".join(
            f"{rate * (1 - v):.2f} a year, or one in {1 / (rate * (1 - v)):.1f} years ({w} split)" for v, w in ((low_mid, "typical"), (low, "worst"))))
        plo, phi = (v / YEARS_OF_CASES / (ref_yr - av_yr) for v in poisson_limits(int(own_cases.CURRENT.sum())))
        say(f"  95% range for that predictive value, from the number of own cases: {plo:.0%} to {phi:.0%}")
        c40 = np.quantile(hist.CV_SCORE, 0.40)
        say(f"  to reach 40% historical yield on score alone the operating point would be {c40:.3f}, missing {int((tr.CV_SCORE[y == 1] < c40).sum())} of {n_case} cases")
        for y0 in (2023, 2024, 2025):
            q = s[(s.SOURCE == "own") & s.COLLECT_DATE.astype(str).str.startswith(str(y0))]
            conf = q.STATUS.eq("C1").sum()
            say(f"  referrals {y0}, scaled for sampling: {conf + (len(q) - conf) / SAMPLING[p]:.0f}")
        if p in REPEAT_NEEDS_TPN:
            # REPEAT falls only on infants receiving parenteral nutrition, where few cases are
            # known. Alter every other case as if it were, by each of the three estimates, and
            # score it with models that were not trained on it.
            cases = tr[y == 1]
            on_tpn = cases[cases.NICU_TPN == "Y"]
            say(f"  own {p} cases receiving parenteral nutrition: {len(on_tpn)}, "
                f"retained {int((on_tpn.CV_SCORE >= op[p]).sum())}; "
                f"known not to be: {int((cases.NICU_TPN == 'N').sum())}; not recorded: {int(cases.NICU_TPN.isna().sum())}")
            say(f"  own {p} cases on parenteral nutrition expected in the 2026 file: {len(on_tpn) / YEARS_OF_CASES / yr:.1f}")
            say("  simulation: the other cases altered as if on parenteral nutrition, cross-validated (effects estimated on C3 infants)")
            sim = {}
            for name, (v, n_on, n_off) in shifts.items():
                c, who = on_nutrition(tr, y, v)
                c["SHIFTED"] = cv_scores(X, y, REPEATS, X_score=features(c, p).values)
                sim[name] = c = c[who]
                say(f"    by {name} ({n_on} v {n_off}): {int((c.SHIFTED < op[p]).sum())} of {len(c)} given REPEAT; lowest "
                    + "; ".join(f"{q.REFERRAL_ID} {q.DX_TEXT} {q.SHIFTED:.3f}" for q in c.nsmallest(4, "SHIFTED").itertuples()))
            red = n26[n26.TRANSFUSED != "N"]
            say(f"  transfused infants: {int((tr[y == 0].TRANSFUSED == 'Y').sum())} unaffected and "
                f"{int((cases.TRANSFUSED == 'Y').sum())} confirmed in training ({int(cases.TRANSFUSED.isna().sum())} cases not recorded); "
                f"2026 file {len(red)}, all RETAIN" + (": " + ", ".join(red.REFERRAL_ID) if len(red) else ""))
        if p in POINT_SET_ON_TPN:
            lowest = min(c.SHIFTED.min() for c in sim.values())
            say("  choice of operating point (2026 file, scaled to a year)")
            for label, cut in (("set from cases as observed", operating_point(tr.CV_SCORE.values, y)),
                               ("ADOPTED: set from cases altered by the maternal-B12 estimate", op[p]),
                               ("just below the lowest case under any estimate, no margin", np.floor(lowest * 1000) / 1000),
                               ("same, with the usual half-odds margin", half_odds(lowest))):
                n = int(((s26 < cut) & may_repeat(n26, p)).sum())
                missed = [int((c.SHIFTED < cut).sum()) for c in sim.values()]
                say(f"    {cut:.3f}  REPEAT {n:3d}; yield {n / fp26:.0%}; {n * yr:.0f} avoided a year; predictive value "
                    f"{rate / (ref_yr - n * yr):.1%}; simulated cases given REPEAT {min(missed)} to {max(missed)} of {len(c)}  ({label})")
        dev.append(tr[["REFERRAL_ID", "PANEL", "SOURCE", "LAB", "KIT", "STATUS", "DX_TEXT", "CURRENT", "CV_SCORE"]])

    # ---- C5: what changed in 2026
    say(f"\n{'=' * 78}\nC5 REFERRALS BY PARENTERAL NUTRITION AT COLLECTION")
    c5 = everything[(everything.PANEL == "C5") & (everything.SPECIMEN_NO == 1) & everything.SOURCE.isin(["own", "2026"])]
    c5 = c5[c5.COLLECT_DATE >= "2023"]
    say(pd.crosstab([c5.COLLECT_DATE.str[:4], c5.STATUS.replace("", "withheld")], c5.NICU_TPN).to_string())
    mon = c5[c5.SOURCE == "2026"].COLLECT_DATE.str[5:7].astype(int)
    early, late = int((mon <= 5).sum()), int((mon > 5).sum())
    say(f"2026 C5 referrals: January to May {early}, June to October {late}; "
        f"a year at the June to October rate {late * 365 / 153:.0f}")
    m5 = db["med"][(db["med"].KIT == "NON") & db["med"].PERIOD.str.match(r"202[56]Q")]
    say("Routine C5 medians, NON kit:\n" + m5.pivot(index="PERIOD", columns="LAB", values="C5").round(4).to_string())

    # ---- C14:1: effect of the July 2024 cutoff change
    v = everything[(everything.PANEL == "C14:1") & (everything.SPECIMEN_NO == 1) & (everything.STATUS == "C1") & (everything.SOURCE == "own")]
    w = v[(v.KIT == "NON") & (v.COLLECT_DATE < "2024-07-01")]
    say(f"\nVLCAD cases found on the NON kit before 1 July 2024: {len(w)}; below today's 0.62 cutoff: {(w['C14:1'] < 0.62).sum()}")
    say("VLCAD cases by year:", v.COLLECT_DATE.str[:4].value_counts().sort_index().to_dict())

    # ---- dispositions
    def score_all(d):
        out = pd.Series(np.nan, index=d.index)
        for p in PANELS:
            q = d[d.PANEL == p]
            X = features(q, p)
            ok = np.isfinite(X).all(axis=1).values & (q.KIT == "NON").values
            out[q.index[ok]] = np.round(model[p].score(X[ok]), 4)
        return out

    def decide(r):
        if np.isnan(r.SCORE):
            return "RETAIN", "Cannot be scored; referral stands"
        if r.PANEL in REPEAT_NEEDS_NO_TRANSFUSION and r.TRANSFUSED != "N":
            return "RETAIN", ("Transfused before collection; score untested after donor cells"
                              if r.TRANSFUSED == "Y" else "Transfusion status not recorded; referral stands")
        below = r.SCORE < op[r.PANEL]
        if below and r.PANEL in REPEAT_NEEDS_TPN and r.NICU_TPN != "Y":
            return "RETAIN", "Low score, but not on parenteral nutrition; referral stands"
        if below and REPEAT_ALLOWED[r.PANEL]:
            return "REPEAT", f"{r.PANEL} score below operating point {op[r.PANEL]}; unaffected pattern"
        if r.PANEL == "C14:1":
            return "RETAIN", "Score not relied on; repeat is often normal in VLCAD deficiency"
        if r.PANEL == "C5DC" and below:
            return "RETAIN", "Low score, but repeat can be normal in low-excretor GA-I"
        if r.PANEL == "C5":
            return "RETAIN", "Isolated high C5; IVA cannot be excluded from this specimen"
        return "RETAIN", "Score at or above operating point"

    new = everything[everything.SOURCE == "2026"].copy()
    new["SCORE"] = score_all(new)
    new[["DISPOSITION", "REASON"]] = [decide(r) for r in new.itertuples()]
    final = new[["REFERRAL_ID", "PANEL", "SCORE", "DISPOSITION", "REASON"]]
    src = db["new"]
    assert list(final.REFERRAL_ID) == list(src.REFERRAL_ID) and list(final.PANEL) == list(src.PANEL)
    assert final.REASON.str.len().max() <= 80 and final.DISPOSITION.isin(["RETAIN", "REPEAT"]).all()
    final.to_csv(out / "dispositions_2026.csv", index=False, encoding="utf-8", lineterminator="\n")
    say("\nDISPOSITIONS\n" + pd.crosstab(final.PANEL, final.DISPOSITION, margins=True).to_string())
    say("C3 and C5 by parenteral nutrition:\n" + pd.crosstab([new.PANEL, new.NICU_TPN], new.DISPOSITION).loc[["C3", "C5"]].to_string())

    # ---- in service the current quarter has no median yet: what if the one before is used?
    have = set(zip(db["med"].LAB, db["med"].PERIOD, db["med"].KIT))
    back = db["new"].assign(PERIOD=db["new"].PERIOD.map(quarter_before))
    back = back[[k in have for k in zip(back.LAB, back.PERIOD, back.KIT)]]
    back, _ = harmonise(back, db)
    back["SCORE"] = score_all(back)
    now = new.set_index(["REFERRAL_ID", "PANEL"]).DISPOSITION
    pairs = [(now[(r.REFERRAL_ID, r.PANEL)], decide(r)[0]) for r in back.itertuples()]
    say(f"\nScored with the median of the quarter before instead: {sum(a != b for a, b in pairs)} of {len(pairs)} dispositions change "
        f"({sum(a == 'RETAIN' and b == 'REPEAT' for a, b in pairs)} to REPEAT, {sum(a == 'REPEAT' and b == 'RETAIN' for a, b in pairs)} to RETAIN)")

    (out / "validation_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    pd.concat(dev).round(4).to_csv(out / "development_scores.csv", index=False)
    (out / "operating_points.json").write_text(json.dumps({p: {
        "operating_point": op[p], "repeat_allowed": REPEAT_ALLOWED[p],
        "repeat_needs_parenteral_nutrition": p in REPEAT_NEEDS_TPN,
        "repeat_needs_no_transfusion": p in REPEAT_NEEDS_NO_TRANSFUSION, "intercept": round(model[p].b[0], 6),
        "features": {f: {"coef": round(c, 6), "mean": round(m, 6), "sd": round(q, 6)} for f, c, m, q in
                     zip(features(new[:1], p).columns, model[p].b[1:], model[p].mean, model[p].sd)}}
        for p in PANELS}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
