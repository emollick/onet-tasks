#!/usr/bin/env python3
"""
check_on_made_up_registries.py    evidence for PR-07 section 5

usage:  python check_on_made_up_registries.py <extract folder> <results.csv> <scenario> <first seed> <last seed>
        python check_on_made_up_registries.py <extract folder> <results.csv> summary
        python check_on_made_up_registries.py <extract folder> <results.csv> write <scenario> <seed> <folder>

Each made-up registry has known ages of onset.  It goes through the same steps as the real
extract (onset_v3.py, unchanged), and the answers are set beside the known ones.  The extract
folder supplies only the sizes of the kennels and onset_v2.py, the 2019 program, for comparison.
'write' puts one made-up extract in a folder so that onset_v3.py can be run on it directly.

Every registry imitates ours: 90 kennels of the same unequal sizes that differ in risk; 3,165
route B dogs enrolled from 2012 at any age, only if still alive, sick or not; earlier
certificates; visits about every two years that tail off; dogs that die of DCM never found;
2 percent mistaken findings reversed on review; deferred results; double entries; lost
contact; and 80 route C dogs enrolled because a clinic had just found DCM.

scenario A   resembles the rates estimated from the 2026 extract
         B   different curve shapes: few dogs live beyond three years from onset (as in Dr. Willis's
             letter), onset levelling off in old age
         C   as A, with kennels differing much more (coefficient of variation 0.8, not 0.5)
"""
import importlib.util
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import onset_v3 as v3                                                   # noqa: E402

EXTRACT = pd.Timestamp("2026-03-31")
P_MALE = 0.39
YEAR = v3.YEAR


# ------------------------------------------------------------ lives with known onset

def lives(rng, scenario, male, z):
    """Age at onset (inf if never), age at death, for dogs alive and clear at 1; z is the kennel's risk."""
    n = len(male)
    e = rng.exponential(size=n) / z
    if scenario == "B":                                                 # log-logistic onset
        s = np.where(male, 8.6, 10.2)
        A1 = np.log1p((1 / s) ** 3.6)
        onset = s * np.expm1(e + A1) ** (1 / 3.6)
    else:                                                               # Weibull onset
        s = np.where(male, 9.15, 10.6)
        onset = s * (e + (1 / s) ** 3) ** (1 / 3)
    g, b = np.where(male, 1.15, 1.0) * 0.0118, 0.42                     # Gompertz death, other causes
    other = 5 + np.log(np.exp(-4 * b) + b / g * rng.exponential(size=n)) / b
    if scenario == "B":                                                 # gamma, mean 2, 12% beyond 3 years
        after = rng.gamma(4.5, 2 / 4.5, n)
    else:
        after = 2.9 * (rng.exponential(size=n) * np.exp(-0.3 * (onset - 7) / 5)) ** (1 / 1.2)
    sick = onset < other
    onset = np.where(sick, onset, np.inf)
    return onset, np.where(sick, np.minimum(other, onset + np.where(sick, after, 0)), other)


def kennel_risk(rng, scenario, n):
    v = (0.8 if scenario == "C" else 0.5) ** 2
    return rng.gamma(1 / v, v, n)


def truth(scenario, n=4_000_000):
    """Percentages known from four million dogs per sex, each in its own kennel."""
    rng = np.random.default_rng(987654)
    F = []
    for male in (False, True):
        onset, _ = lives(rng, scenario, np.full(n, male), kennel_risk(rng, scenario, n))
        F.append([(onset <= a).mean() for a in v3.AGES])
    return np.array([F[0], F[1], (1 - P_MALE) * np.array(F[0]) + P_MALE * np.array(F[1])])


# ------------------------------------------------------------ a registry

def registry(scenario, seed, sizes):
    rng = np.random.default_rng([seed, ord(scenario)])
    K, n = len(sizes), 16000
    risk = kennel_risk(rng, scenario, K)
    kennel = rng.choice(K, n, p=sizes / sizes.sum())
    male = rng.random(n) < P_MALE
    onset, death = lives(rng, scenario, male, risk[kennel])
    birth = pd.Timestamp("2004-01-01") + pd.to_timedelta(rng.integers(0, 7700, n), "D")
    young = rng.random(n) < 0.3
    v = np.where(young, rng.uniform(1.02, 2.6, n), rng.uniform(1.5, 10.5, n))
    day = lambda a: np.round(a * YEAR).astype(int)                      # noqa: E731
    extract_day = (EXTRACT - birth).days.values
    vd = day(v)
    entered = (birth + pd.to_timedelta(vd, "D") >= "2012-02-07") & (vd < extract_day) & (death * YEAR > vd)
    entered = np.flatnonzero(entered)[:3165]
    od = np.where(np.isfinite(onset), np.ceil(np.where(np.isfinite(onset), onset, 1) * YEAR), 10 ** 7)
    dd = np.floor(death * YEAR).astype(int)
    dogs, exams, status = [], [], []

    def result(i, a):
        return "A" if a >= od[i] else "C"

    def add_dog(i, route, enroll, prior, visits):
        lost = enroll + rng.exponential(1 / 0.036) * YEAR
        end = min(dd[i], lost, extract_day[i])
        code = "D" if end == dd[i] else "A" if end == extract_day[i] else "L"
        end = max(int(end), enroll)
        name = f"DP-{len(dogs):05d}"
        dogs.append((name, birth[i], "M" if male[i] else "F", f"K{kennel[i]:03d}",
                     birth[i] + pd.Timedelta(days=enroll), route))
        status.append((name, code, birth[i] + pd.Timedelta(days=end)))
        found = False
        for a in sorted(prior) + [enroll] + visits:
            if a > end or (found and a > enroll and rng.random() < 0.6):
                break
            r, who = result(i, a), "CARD" if rng.random() < 0.18 else "VET"
            if a not in (enroll,) and rng.random() < 0.012:
                r = "D"
            review = a + int(rng.integers(20, 115))
            if r == "C" and who == "VET" and rng.random() < 0.022 and review < (end if a >= enroll else enroll):
                exams.append((name, birth[i] + pd.Timedelta(days=int(a)), who, "A"))
                exams.append((name, birth[i] + pd.Timedelta(days=review), "CARD", result(i, review)))
                found |= result(i, review) == "A"
                continue
            exams.append((name, birth[i] + pd.Timedelta(days=int(a)), who, r))
            if rng.random() < 0.003:
                exams.append(exams[-1])
            found |= r == "A"

    for i in entered:
        prior, a = [], vd[i]
        if rng.random() < 0.55:
            while True:
                a = a - int(rng.lognormal(np.log(1.35), 0.4) * YEAR)
                if a < 366:
                    break
                prior.append(a)
        visits, a = [], vd[i]
        while rng.random() > 0.08 + 0.02 * max(a / YEAR - 3, 0):
            a = a + int(rng.lognormal(np.log(1.75), 0.42) * YEAR)
            visits.append(a)
        add_dog(i, "B", int(vd[i]), prior, visits)
    latent = [(onset[i], birth[i]) for i in entered]
    rest = np.setdiff1d(np.arange(n), entered)
    rest = rest[np.isfinite(onset[rest])]
    found_on = day(onset[rest] + rng.random(len(rest)) * (death[rest] - onset[rest])) + 1
    when = birth[rest] + pd.to_timedelta(found_on, "D")
    ok = (when >= "2018-10-01") & (when < EXTRACT) & (found_on < dd[rest]) & (found_on > 366)
    for i, a in list(zip(rest[ok], found_on[ok]))[:80]:
        add_dog(i, "C", int(a), [], [])
        latent.append((onset[i], birth[i]))
    dogs = pd.DataFrame(dogs, columns=["dog_id", "date_of_birth", "sex", "breeder_no", "enroll_date", "route"])
    exams = pd.DataFrame(exams, columns=["dog_id", "exam_date", "examiner", "result"])
    exams.insert(0, "exam_id", [f"X{j:06d}" for j in range(len(exams))])
    status = pd.DataFrame(status, columns=["dog_id", "status", "status_date"])
    has_dcm = pd.Series([b + pd.Timedelta(days=o * YEAR) <= EXTRACT if np.isfinite(o) else False
                         for o, b in latent], index=dogs.dog_id)
    return dogs, exams, status, has_dcm


# ------------------------------------------------------------ other methods, for comparison

def load_v2(folder):
    spec = importlib.util.spec_from_file_location("onset_v2", pathlib.Path(folder) / "onset_v2.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def by_v2(v2, dogs, exams):
    d = v2.one_row_per_dog(dogs.copy(), v2.settle_reviews(exams.copy()))
    return np.array([v2.product_limit(q.age.values, q.event.values)
                     for q in (d[d.sex.str[0] == "F"], d[d.sex.str[0] == "M"], d)]).transpose(2, 0, 1)


def by_interval_weibull(d):
    """Weibull for interval-censored onset; dogs never found affected censored at their last clear examination."""
    out = []
    for q in (d[d.sx == "F"], d[d.sx == "M"], d):
        lo, hi, a = q.clear_age.fillna(0).values, q.aff_age.fillna(99).values, q.affected.values

        def f(p):
            S = lambda t: np.exp(-(t / np.exp(p[0])) ** np.exp(p[1]))   # noqa: E731
            return -np.log(np.maximum(S(lo) - np.where(a, S(hi), 0), 1e-300)).sum()

        p = minimize(f, [2.4, 1.0], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-5)).x
        out.append(1 - np.exp(-(np.array(v3.AGES) / np.exp(p[0])) ** np.exp(p[1])))
    return np.array(out)


# ------------------------------------------------------------ running and summing up

def run(folder, results, scenario, first, last):
    sizes = pd.read_csv(pathlib.Path(folder) / "dogs.csv").breeder_no.value_counts().sort_index().values
    v2, true = load_v2(folder), truth(scenario)
    for seed in range(first, last + 1):
        dogs, exams, status, has_dcm = registry(scenario, seed, sizes)
        d, _ = v3.one_row_per_dog(dogs, exams, status)
        base = dict(scenario=scenario, seed=seed, affected=int(d.affected.sum()))
        rows = []
        try:
            m = v3.Model(v3.for_estimation(d)).fit()
            est, lo, hi = m.limits()
            rec = v3.recall_list(d, m)
            el = d[(d.status == "A") & (d.extract_age < 10) & ~d.affected]
            p = m.prob_dcm_now(el.sx.values, el.clear_age.fillna(1).values, el.extract_age.values)
            base |= dict(settled=1, recall_expected=rec.prob.astype(float).sum(), recall_true=has_dcm[rec.dog_id].sum(),
                         eligible_expected=p.sum(), eligible_true=has_dcm[el.index].sum())
        except v3.Stop as err:
            print(seed, err)
            est = lo = hi = np.full((3, 5), np.nan)
            base |= dict(settled=0)
        old, weib = by_v2(v2, dogs, exams), by_interval_weibull(d)
        for g, name in enumerate(("F", "M", "ALL")):
            for a, age in enumerate(v3.AGES):
                rows.append(base | dict(group=name, age=age, true=true[g, a], est=est[g, a], lower=lo[g, a],
                                        upper=hi[g, a], v2=old[0, g, a], v2_lower=old[1, g, a],
                                        v2_upper=old[2, g, a], interval_weibull=weib[g, a]))
        path = pathlib.Path(results)
        pd.DataFrame(rows).to_csv(path, mode="a", header=not path.exists(), index=False, float_format="%.5f")


def summary(results):
    r = pd.read_csv(results)
    one = r.drop_duplicates(["scenario", "seed"])
    print(one.groupby("scenario")[["settled", "affected"]].agg(["size", "mean"]).round(2).to_string())
    r = r[r.settled == 1].copy()
    r["covered"] = (r.lower <= r.true) & (r.true <= r.upper)
    r["v2_covered"] = (r.v2_lower <= r.true) & (r.true <= r.v2_upper)
    r["width"], r["v2_width"] = r.upper - r.lower, r.v2_upper - r.v2_lower
    t = r.groupby(["scenario", "group", "age"]).agg(
        true=("true", "mean"), v3=("est", "mean"), v3_sd=("est", "std"), v3_covers=("covered", "mean"),
        v3_width=("width", "mean"), v2=("v2", "mean"), v2_covers=("v2_covered", "mean"),
        v2_width=("v2_width", "mean"), interval_weibull=("interval_weibull", "mean"))
    print((100 * t).round(1).to_string())
    print((100 * r.groupby("scenario")[["covered", "v2_covered"]].mean()).round(1).to_string())
    print(one[one.settled == 1].groupby("scenario")[["recall_expected", "recall_true", "eligible_expected",
                                                     "eligible_true"]].mean().round(1).to_string())
    return t


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[2] == "summary":
        summary(a[1])
    elif len(a) == 6 and a[2] == "write":
        s = pd.read_csv(pathlib.Path(a[0]) / "dogs.csv").breeder_no.value_counts().sort_index().values
        out = pathlib.Path(a[5])
        out.mkdir(parents=True, exist_ok=True)
        for f, n in zip(registry(a[3], int(a[4]), s), ("dogs.csv", "exams.csv", "status.csv")):
            f.to_csv(out / n, index=False, date_format="%Y-%m-%d")
        print((100 * truth(a[3])).round(1), "known percentages: F, M, ALL by age 3, 5, 7, 9, 11")
    elif len(a) == 5:
        run(a[0], a[1], a[2], int(a[3]), int(a[4]))
    else:
        sys.exit(__doc__)
