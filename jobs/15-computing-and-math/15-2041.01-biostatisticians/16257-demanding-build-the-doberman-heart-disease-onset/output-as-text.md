# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## evidence/check\_on\_made\_up\_registries.py

[Open the file](output/evidence/check_on_made_up_registries.py) · Python code, 13 KB

```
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
```

## evidence/comparison\_with\_circular\_13.py

[Open the file](output/evidence/comparison_with_circular_13.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""
comparison_with_circular_13.py    evidence for PR-07 section 6

usage:  python comparison_with_circular_13.py <extract folder>

1. Rebuilds the extract of 31 March 2025 (dogs enrolled and results lodged by that date), runs
   onset_v2.py on it and shows that Circular 13 is reproduced.
2. Goes from Circular 13 to the new table one change at a time.
3. Repeats the new calculation with other reasonable choices, to show how much they matter.
4. Sets the examinations that followed a clear one beside what the model expected of them.
5. Runs the new program's calculation on the extract as it stood each 31 March since 2021.

Males at 11 are shown as -- in everything but the onset_v2 figures: that row is WITHHELD (PR-07 2.6).
"""
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import onset_v3 as v3                                                   # noqa: E402
from check_on_made_up_registries import by_interval_weibull, by_v2, load_v2   # noqa: E402
from onset_v3 import AGES, START, Model, OneSex                         # noqa: E402

CUTOFF = "2025-03-31"


class Variant(Model):
    """The new model with parts switched off.

    entry: 'alive' as in onset_v3; 'none' no allowance for enrollment; 'clear' uses only dogs clear at
    enrollment and what happened to them afterwards (no assumption about sick dogs' enrollment).
    """
    entry = "alive"

    def loglik(self, th, grad=True):
        l, U = np.empty(self.n), np.zeros((self.n, self.n_par)) if grad else None
        for s, (i, (rec, ent)) in enumerate(zip(self.sx, self.q)):
            par = self.split(th, s)
            r = OneSex.rates(*par[:2])
            a, ga, _ = OneSex.prob(rec, r, *par, grad)
            l[i] = np.log(a)
            if grad:
                U[np.ix_(i, self.col[s])] = ga / a[:, None]
            if self.entry == "none":
                continue
            if self.entry == "clear":
                l[i] += OneSex.read(r["A1"] + r["A2"], ent["end"])
                if grad:
                    U[np.ix_(i, self.col[s][:-3])] += np.hstack([OneSex.read(r["D1"], ent["end"]),
                                                                OneSex.read(r["D2"], ent["end"])])
            else:
                b, gb, _ = OneSex.prob(ent, r, *par, grad)
                l[i] -= np.log(b)
                if grad:
                    U[np.ix_(i, self.col[s])] -= gb / b[:, None]
        return l, U

    def percentages(self, th, drop=None):
        if self.entry != "none":
            return super().percentages(th, drop)
        F = [np.interp(AGES, OneSex.GRID, OneSex.cum(r["h1"] * np.exp(-r["A1"] - r["A2"])))
             for r in (OneSex.rates(*self.split(th, s)[:2]) for s in (0, 1))]
        m = sum((self.kennel[self.sx[1]] != drop)) / sum(self.kennel != drop)
        return np.stack([F[0], F[1], (1 - m) * F[0] + m * F[1]])


def variant(d, entry):
    m = Variant(d)
    m.entry = entry
    return m.fit()


def climb(f, p):
    from scipy.optimize import minimize
    return minimize(f, p, method="BFGS", options=dict(gtol=1e-4)).x


def onset_only(d):
    """Onset between last clear and first affected examination; censored at the last clear one; no deaths."""
    out = []
    for q in (d[d.sx == "F"], d[d.sx == "M"]):
        lo, hi = (OneSex.at(np.maximum(x, START)) for x in (q.clear_age.fillna(START).values, q.aff_age.fillna(START).values))
        a = q.affected.values

        def f(b):
            with np.errstate(all="ignore"):
                A = OneSex.cum(np.exp(OneSex.B1 @ b))
                v = -np.log(np.exp(-OneSex.read(A, lo)) - np.where(a, np.exp(-OneSex.read(A, hi)), 0)).mean()
            return v if np.isfinite(v) else 1e6
        out.append(climb(f, np.r_[-6, 2, np.zeros(OneSex.P1 - 2)]))
    return out


def with_deaths_at_face_value(d, b1):
    """Deaths without a finding taken as deaths without DCM: the rate from enrollment to end of follow-up."""
    F = []
    for q, b in zip((d[d.sx == "F"], d[d.sx == "M"]), b1):
        q = q[~q.affected]
        v, e, dead = OneSex.at(np.maximum(q.enroll_age.values, START)), OneSex.at(np.maximum(q.end_age.values, START)), q.dead.values
        B = v3.death_basis(q.end_age.values)

        def f(g):
            with np.errstate(all="ignore"):
                A = OneSex.cum(np.exp(OneSex.B2 @ g))
                x = -(np.where(dead, B @ g, 0) - OneSex.read(A, e) + OneSex.read(A, v)).mean()
            return x if np.isfinite(x) else 1e6
        g = climb(f, np.r_[-3, 1, np.zeros(OneSex.P2 - 2)])
        r = OneSex.rates(b, g)
        F.append(np.interp(AGES, OneSex.GRID, OneSex.cum(r["h1"] * np.exp(-r["A1"] - r["A2"]))))
    return F


def mix(F, d):
    m = (d.sx == "M").mean()
    return np.stack([F[0], F[1], (1 - m) * F[0] + m * F[1]])


def turnbull(d):
    """Non-parametric interval-censored estimate (self-consistency on a monthly grid)."""
    out = []
    grid = np.arange(START, 17, 1 / 12)
    for q in (d[d.sx == "F"], d[d.sx == "M"], d):
        lo, hi = q.clear_age.fillna(START).values, q.aff_age.fillna(99).values
        lo = np.minimum(lo, np.where(q.affected, grid[np.maximum(np.searchsorted(grid, hi) - 1, 0)], lo))
        E = (grid[None, :] >= lo[:, None]) & (grid[None, :] < hi[:, None])
        E = np.c_[E, ~q.affected.values]
        p = np.full(E.shape[1], 1 / E.shape[1])
        for _ in range(3000):
            p = (E * p / (E @ p)[:, None]).mean(0)
        out.append(np.interp(AGES, grid + 1 / 12, np.cumsum(p[:-1])))
    return np.array(out)


def show(name, x, old=False):
    print(f"{name:<58}" + " | ".join(" ".join(
        "   --" if (g, a) == (1, 4) and not old else f"{100 * v:5.1f}" for a, v in enumerate(x[g])) for g in (2, 1, 0)))


def as_it_stood(folder, when):
    """The extract of an earlier 31 March: what had been enrolled, lodged and reported by then."""
    dogs, exams, status = v3.read_extract(folder)
    when = pd.Timestamp(when)
    lodged = pd.to_datetime(pd.read_csv(pathlib.Path(folder) / "exams.csv").date_lodged)
    dogs = dogs[dogs.enroll_date <= when]
    status = status[status.dog_id.isin(dogs.dog_id)].copy()
    later = status.status_date > when
    status.loc[later, "status"], status.loc[later, "status_date"] = "A", when
    return v3.one_row_per_dog(dogs, exams[(lodged <= when).values], status)[0]


def found_and_expected(folder, d, model):
    """Every examination after enrollment that followed a clear one: DCM found, and the model's expectation."""
    ex = v3.settle_reviews(v3.read_extract(folder)[1])
    ex = ex[ex.result != "D"].merge(d[["sx", "enroll_date", "date_of_birth"]], left_on="dog_id", right_index=True)
    ex["age"] = (ex.exam_date - ex.date_of_birth).dt.days / v3.YEAR
    ex = ex.sort_values(["dog_id", "age", "result"]).drop_duplicates(["dog_id", "age"])
    ex["before"], ex["was"] = ex.groupby("dog_id").age.shift(), ex.groupby("dog_id").result.shift()
    ex = ex[(ex.was == "C") & (ex.exam_date > ex.enroll_date)].copy()
    ex["expected"] = model.prob_dcm_now(ex.sx.values, ex.before.values, ex.age.values)
    ex["found"] = ex.result == "A"
    bands = pd.cut(ex.expected, [0, .05, .1, .2, .3, 1], labels=["under 5%", "5-10%", "10-20%", "20-30%", "over 30%"])
    print(ex.groupby(bands, observed=True).agg(examinations=("found", "size"), found=("found", "sum"),
                                               expected=("expected", "sum")).round(1).to_string())
    print(f"all: {len(ex)} examinations, {ex.found.sum()} found, {ex.expected.sum():.1f} expected")
    p = model.prob_dcm_now(d.sx.values, np.full(len(d), START), d.enroll_age.values)
    print(f"at enrollment: {(d.aff_age <= d.enroll_age).sum()} of {len(d)} found, {p.sum():.1f} expected")


def main(folder):
    v2 = load_v2(folder)
    dogs, exams = v2.read(folder)
    print("Percentages by ages 3, 5, 7, 9, 11:   all dogs | males | females\n")
    d25, e25 = dogs[dogs.enroll_date <= CUTOFF], exams[exams.date_lodged <= CUTOFF]
    s25 = v2.settle_reviews(e25.copy())
    print(f"rebuilt 2025 extract: {len(d25)} dogs, {s25.dog_id[s25.result == 'A'].nunique()} affected "
          "(Circular 13: 3,004 and 711)")
    steps = [("Circular 13 (onset_v2 on 2025 extract)", by_v2(v2, d25, e25)[0])]
    steps.append(("1 another year of records", by_v2(v2, dogs, exams)[0]))
    b_only = dogs[dogs.route == "B"]
    steps.append(("2 route C left out", by_v2(v2, b_only, exams[exams.dog_id.isin(b_only.dog_id)])[0]))
    d, _ = v3.one_row_per_dog(*v3.read_extract(folder))
    u = v3.for_estimation(d)
    b1 = onset_only(u)
    net = [1 - np.exp(-np.interp(AGES, OneSex.GRID, OneSex.cum(np.exp(OneSex.B1 @ b)))) for b in b1]
    steps.append(("3 onset anywhere between visits, not half way", mix(net, u)))
    steps.append(("4 dogs that die first count as not developing DCM", mix(with_deaths_at_face_value(u, b1), u)))
    none = variant(u, "none")
    steps.append(("5 DCM that was never found allowed for", none.percentages(none.th)))
    full = Model(u).fit()
    est, lo, hi = full.limits()
    steps.append(("6 dogs that died before enrollment allowed for = new table", est))
    for j, (n, x) in enumerate(steps):
        show(n, x, old=j < 3)
    print("\nchange at each step, percentage points")
    for j, ((_, x), (n, y)) in enumerate(zip(steps, steps[1:])):
        show(n, y - x, old=j < 2)
    show("total", est - steps[0][1])
    print("\nwidth of the 95% limits")
    w = by_v2(v2, dogs, exams)
    show("onset_v2 on 2026 extract", w[2] - w[1], old=True)
    show("onset_v3", hi - lo)
    print("\nother choices")
    show("onset_v3", est)
    clear = variant(u[~(u.aff_age <= u.enroll_age)], "clear")
    show("only dogs clear at enrollment, followed from there", clear.percentages(clear.th))
    early, late = u[u.enroll_date < "2018-10-01"], u[u.enroll_date >= "2018-10-01"]
    for n, q in (("dogs enrolled before route C began", early), ("dogs enrolled since", late)):
        m = Model(q).fit()
        show(n, m.percentages(m.th))
    half = (est[0] + est[1]) / 2
    show("all dogs, if males and females were equal in number", np.stack([est[0], est[1], half]))
    show("Dr. Willis's suggestion: Turnbull", turnbull(u))
    show("Dr. Willis's suggestion: Weibull", by_interval_weibull(u))
    top = u.breeder_no.value_counts().index[0]
    m = Model(u[u.breeder_no != top]).fit()
    show(f"without the largest kennel ({top})", m.percentages(m.th))
    print("\nexaminations after enrollment that followed a clear one, by the model's probability of DCM")
    found_and_expected(folder, u, full)
    print("\nthe new calculation on the extract as it stood on 31 March of")
    for y in range(2021, 2026):
        m = Model(v3.for_estimation(as_it_stood(folder, f"{y}-03-31"))).fit()
        show(str(y), m.percentages(m.th))
    show("2026", est)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
```

## evidence/comparison\_with\_circular\_13.txt

[Open the file](output/evidence/comparison_with_circular_13.txt) · text, 5 KB

```
Percentages by ages 3, 5, 7, 9, 11:   all dogs | males | females

rebuilt 2025 extract: 3004 dogs, 711 affected (Circular 13: 3,004 and 711)
Circular 13 (onset_v2 on 2025 extract)                      2.2   9.5  23.9  41.5  61.0 |   2.8  12.4  32.5  51.7  71.1 |   1.9   7.8  18.9  35.7  55.4
1 another year of records                                   2.3   9.3  23.3  41.2  61.2 |   3.2  12.8  31.8  51.5  71.0 |   1.7   7.2  18.4  35.3  55.8
2 route C left out                                          2.0   8.4  21.1  38.5  58.9 |   2.8  11.4  29.4  47.4  68.3 |   1.5   6.7  16.4  33.5  53.9
3 onset anywhere between visits, not half way               2.5   9.0  22.2  39.6  56.7 |   3.6  12.6  29.5  49.5    -- |   1.8   6.8  17.8  33.7  50.5
4 dogs that die first count as not developing DCM           2.4   8.7  20.6  34.0  43.7 |   3.6  12.2  27.1  41.8    -- |   1.8   6.6  16.7  29.4  39.5
5 DCM that was never found allowed for                      2.4   9.6  25.4  44.8  60.1 |   3.5  13.5  33.1  54.3    -- |   1.8   7.3  20.7  39.1  55.1
6 dogs that died before enrollment allowed for = new table  3.4  11.8  28.8  48.2  62.6 |   4.8  16.2  36.8  57.5    -- |   2.5   9.1  23.9  42.6  57.7

change at each step, percentage points
1 another year of records                                   0.0  -0.2  -0.6  -0.3   0.3 |   0.4   0.4  -0.7  -0.2  -0.0 |  -0.2  -0.6  -0.5  -0.4   0.4
2 route C left out                                         -0.3  -0.9  -2.2  -2.7  -2.3 |  -0.4  -1.4  -2.4  -4.0  -2.7 |  -0.2  -0.5  -2.0  -1.8  -1.9
3 onset anywhere between visits, not half way               0.5   0.5   1.1   1.1  -2.2 |   0.8   1.2   0.1   2.1    -- |   0.3   0.1   1.4   0.2  -3.4
4 dogs that die first count as not developing DCM          -0.0  -0.3  -1.6  -5.6 -13.0 |  -0.0  -0.4  -2.4  -7.8    -- |  -0.0  -0.2  -1.1  -4.3 -11.0
5 DCM that was never found allowed for                     -0.0   0.9   4.8  10.8  16.5 |  -0.1   1.3   6.1  12.5    -- |   0.0   0.7   4.1   9.7  15.5
6 dogs that died before enrollment allowed for = new table  0.9   2.1   3.4   3.5   2.5 |   1.2   2.6   3.7   3.2    -- |   0.7   1.8   3.2   3.5   2.6
total                                                       1.1   2.3   4.9   6.7   1.6 |   2.0   3.7   4.3   5.8    -- |   0.6   1.3   5.0   6.9   2.3

width of the 95% limits
onset_v2 on 2026 extract                                    1.1   2.3   3.8   5.5   7.6 |   2.1   4.4   7.1   9.2  11.9 |   1.2   2.6   4.4   6.8   9.8
onset_v3                                                    2.4   5.3  10.1  14.1  16.2 |   4.2   7.8  12.0  14.4    -- |   3.0   5.6  10.5  15.6  18.0

other choices
onset_v3                                                    3.4  11.8  28.8  48.2  62.6 |   4.8  16.2  36.8  57.5    -- |   2.5   9.1  23.9  42.6  57.7
only dogs clear at enrollment, followed from there          2.1  11.6  29.9  50.0  65.1 |   3.0  15.8  37.5  58.8    -- |   1.6   9.1  25.5  44.8  60.3
dogs enrolled before route C began                          3.2  12.9  31.6  52.1  66.9 |   4.3  16.3  38.1  59.8    -- |   2.5  10.7  27.5  47.1  62.5
dogs enrolled since                                         3.4  10.5  25.5  42.9  56.1 |   5.1  15.8  36.0  54.8    -- |   2.5   7.5  19.4  36.1  50.6
all dogs, if males and females were equal in number         3.6  12.6  30.4  50.0  64.2 |   4.8  16.2  36.8  57.5    -- |   2.5   9.1  23.9  42.6  57.7
Dr. Willis's suggestion: Turnbull                           1.9   9.1  23.8  38.0  56.3 |   2.6  12.3  30.1  45.1    -- |   1.4   6.3  19.5  34.0  55.4
Dr. Willis's suggestion: Weibull                            2.4   9.4  21.8  38.4  56.6 |   3.6  13.2  29.0  48.6    -- |   1.7   7.2  17.7  32.8  50.6
without the largest kennel (K313)                           3.3  11.8  28.2  47.1  61.3 |   4.6  16.1  36.2  56.5    -- |   2.6   9.3  23.5  41.5  56.3

examinations after enrollment that followed a clear one, by the model's probability of DCM
          examinations  found  expected
expected                               
under 5%           910     24      26.0
5-10%              764     58      55.3
10-20%            1022    162     149.8
20-30%             627    143     152.2
over 30%           226     82      80.1
all: 3549 examinations, 469 found, 463.3 expected
at enrollment: 229 of 3165 found, 247.9 expected

the new calculation on the extract as it stood on 31 March of
2021                                                        3.5  12.7  30.8  51.4  66.7 |   4.7  16.3  37.7  59.2    -- |   2.7  10.4  26.6  46.6  62.6
2022                                                        3.5  12.4  30.3  50.1  64.1 |   4.4  16.3  37.6  58.6    -- |   2.9  10.1  25.8  44.8  59.3
2023                                                        3.5  12.3  29.9  49.7  63.8 |   4.6  16.5  36.7  57.0    -- |   2.8   9.7  25.7  45.2  59.8
2024                                                        3.3  12.0  28.8  47.5  61.2 |   4.1  15.6  35.0  54.3    -- |   2.8   9.8  25.0  43.3  57.5
2025                                                        3.4  12.1  28.8  47.5  61.3 |   4.4  15.9  36.7  56.6    -- |   2.8   9.8  24.0  41.9  56.6
2026                                                        3.4  11.8  28.8  48.2  62.6 |   4.8  16.2  36.8  57.5    -- |   2.5   9.1  23.9  42.6  57.7
```

## evidence/further\_checks.py

[Open the file](output/evidence/further_checks.py) · Python code, 10 KB

```
#!/usr/bin/env python3
"""
further_checks.py    other forms of survival after onset, year of birth, and kennel

usage:  python further_checks.py <extract folder>

1. Other forms for the extra rate of death after onset, including one forced to leave a given
   share of dogs alive three years after onset at age 7.
2. Dogs born before 2014 and since, fitted separately and jointly.
3. How far the recall list would change if each kennel's own record were used (rough allowance).
4. Findings at enrollment before and since route C began; findings at follow-up and the recall list by
   year of birth.
"""
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.stats import chi2

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import onset_v3 as v3                                                   # noqa: E402
from onset_v3 import OneSex, Model, START                               # noqa: E402


class AnySurvival(OneSex):
    """OneSex with the extra rate of death after onset given by any function(parameters, time since, age at onset)."""
    form = None

    @classmethod
    def prob(cls, q, r, b1, b2, phi, grad=True):
        read = cls.read
        A1e, A2e, h2e = read(r["A1"], q["end"]), read(r["A2"], q["end"]), np.exp(q["B2"] @ b2)
        dead, age = q["dead"][:, None], 5 * q["x"] + 7
        none = q["clear"] * np.exp(-A1e - A2e) * np.where(q["dead"], h2e, 1)
        first = q["w"] * np.exp(q["B1"] @ b1 - read(r["A1"], q["u"]) - A2e[:, None])

        def histories(p):
            log_rate, total = cls.form(p, q["since"], age)
            base = first * np.exp(-total)
            return base, base * np.where(dead, h2e[:, None] + np.exp(log_rate), 1)

        base, Q = histories(phi)
        total = none + Q.sum(1)
        if not grad:
            return total, None, none
        g1 = -none[:, None] * read(r["D1"], q["end"]) + np.einsum("ik,ikj->ij", Q, q["B1"] - read(r["D1"], q["u"]))
        g2 = -total[:, None] * read(r["D2"], q["end"]) + np.where(
            q["dead"], none + (base * h2e[:, None]).sum(1), 0)[:, None] * q["B2"]
        g3 = []
        for e in np.eye(len(phi)) * 1e-5:
            g3.append((histories(phi + e)[1].sum(1) - histories(phi - e)[1].sum(1)) / 2e-5)
        return total, np.hstack([g1, g2, np.stack(g3, -1)]), none


class Other(Model):
    def __init__(self, d, form, phi):
        super().__init__(d)
        p = OneSex.P1 + OneSex.P2
        self.form, self.phi, self.n_par = form, np.array(phi, float), 2 * p + len(phi)
        self.col = [np.r_[np.arange(s * p, (s + 1) * p), 2 * p + np.arange(len(phi))] for s in (0, 1)]

    def split(self, th, s):
        p1, p = OneSex.P1, OneSex.P1 + OneSex.P2
        return th[s * p:s * p + p1], th[s * p + p1:(s + 1) * p], th[2 * p:]

    def start(self, shift=0.0):
        return np.r_[super().start(shift)[:-3], self.phi]

    def go(self):
        AnySurvival.form = staticmethod(self.form)
        v3.OneSex = AnySurvival
        try:
            self.fit(starts=(0.0,))
            return self.loglik(self.th, False)[0].sum(), self.percentages(self.th)
        finally:
            v3.OneSex = OneSex


def weibull(p, since, age):
    k = np.exp(p[1])
    z = np.log(since) - p[0]
    return p[1] - p[0] + (k - 1) * z, np.exp(k * z)


def steps(cuts):
    edge = np.r_[0, cuts, 99]

    def form(p, since, age):
        rate = total = 0
        for j in range(len(p)):
            total = total + np.clip(since - edge[j], 0, edge[j + 1] - edge[j]) * np.exp(p[j])
            rate = rate + ((since > edge[j]) & (since <= edge[j + 1])) * p[j]
        return rate, total
    return form


def forced(alive3, background):
    """Weibull with a set share alive three years after onset at age 7, both causes of death together."""
    c = -np.log(alive3 / background)

    def form(p, since, age):
        k, a = np.exp(p[0]), p[1] * (age - 7) / 5
        return np.log(c * k / 3) + (k - 1) * np.log(since / 3) + a, c * (since / 3) ** k * np.exp(a)
    return form


class ByBirth(Model):
    """Separate rates for the two sexes in each of two birth groups; survival after onset shared."""
    SEXES = "FMfm"

    def __init__(self, d):
        super().__init__(d)
        p = OneSex.P1 + OneSex.P2
        self.n_par = 4 * p + 3
        self.col = [np.r_[np.arange(s * p, (s + 1) * p), 4 * p + np.arange(3)] for s in range(4)]

    def start(self, shift=0.0):
        th = super().start(shift)
        return np.r_[th[:-3], th[:-3], th[-3:]]


def logit(p):
    return np.log(p / (1 - p))


def show(name, x):
    print(f"{name:<52}" + " | ".join(" ".join(
        "   --" if (g, a) == (1, 4) else f"{100 * v:5.1f}" for a, v in enumerate(x[g])) for g in (2, 1, 0)))


def main(folder):
    d, _ = v3.one_row_per_dog(*v3.read_extract(folder))
    u = v3.for_estimation(d)
    m = Model(u).fit()
    l0, est = m.loglik(m.th, False)[0].sum(), m.percentages(m.th)
    print("Percentages by ages 3, 5, 7, 9, 11:   all dogs | males | females\n")
    show("onset_v3", est)
    bg = []
    for s in (0, 1):
        r = OneSex.rates(*m.split(m.th, s)[:2])
        bg.append(np.exp(np.interp(7, OneSex.GRID, r["A2"]) - np.interp(10, OneSex.GRID, r["A2"])))
    bg, p = np.mean(bg), m.th[-3:]
    print(f"alive three years after onset at age 7 in the fitted model: {bg * np.exp(-np.exp(np.exp(p[1]) * (np.log(3) - p[0]))):.2f}")
    f = u[u.affected & (u.aff_age >= u.enroll_age)]
    t, dead, S = (f.end_age - f.aff_age).values, f.dead.values, 1.0
    for x in np.unique(t[dead & (t <= 3)]):
        S *= 1 - ((t == x) & dead).sum() / (t >= x).sum()
    print(f"alive three years after the finding, as observed (Kaplan-Meier, {len(f)} dogs): {S:.2f}\n")
    print("1 other forms for survival after onset (change in log-likelihood)")
    for name, form, phi in (("Weibull, same at every age", weibull, [1, .2]),
                            ("constant in 4 spans of time (cuts 1, 2, 3 years)", steps([1, 2, 3]), [-1] * 4),
                            ("constant in 6 spans (0.5, 1, 2, 3, 4.5 years)", steps([.5, 1, 2, 3, 4.5]), [-1] * 6),
                            ("forced: 30% alive three years after onset", forced(.3, bg), [.2, 0]),
                            ("forced: 20% alive three years after onset", forced(.2, bg), [.2, 0])):
        l, x = Other(u, form, phi).go()
        show(f"{name} ({l - l0:+.1f})", x)
    print("\n2 year of birth")
    old = u.date_of_birth < "2014-01-01"
    kennels, parts = np.unique(u.breeder_no), []
    for name, q in (("born before 2014", u[old]), ("born since", u[~old])):
        b = Model(q).fit()
        x = b.percentages(b.th)
        show(f"{name} ({len(q)} dogs)", x)
        at = {k: i for i, k in enumerate(b.kennels)}
        parts.append((logit(x), np.array([logit(b.percentages(b.without(at[k]), at[k])) if k in at else logit(x)
                                          for k in kennels])))
    diff, left = parts[0][0] - parts[1][0], parts[0][1] - parts[1][1]
    se = np.sqrt((len(kennels) - 1) / len(kennels) * ((left - diff) ** 2).sum(0))
    print("difference in standard errors (kennel jackknife), all dogs:", (diff / se)[2].round(1))
    z = u.copy()
    z.loc[~old, "sx"] = z.sx[~old].str.lower()
    b = ByBirth(z).fit(starts=(0.0,))
    lr = 2 * (b.loglik(b.th, False)[0].sum() - l0)
    df = b.n_par - m.n_par
    print(f"joint fit, likelihood ratio {lr:.1f} on {df} degrees of freedom, p = {chi2.sf(lr, df):.2f} (kennels not allowed for)")
    print("\n3 kennel and the recall list")
    ex = v3.settle_reviews(v3.read_extract(folder)[1])
    ex = ex[ex.result != "D"].merge(u[["sx", "enroll_date", "date_of_birth", "breeder_no"]], left_on="dog_id", right_index=True)
    ex["age"] = (ex.exam_date - ex.date_of_birth).dt.days / v3.YEAR
    ex = ex.sort_values(["dog_id", "age", "result"]).drop_duplicates(["dog_id", "age"])
    ex["before"], ex["was"] = ex.groupby("dog_id").age.shift(), ex.groupby("dog_id").result.shift()
    ex = ex[(ex.was == "C") & (ex.exam_date > ex.enroll_date)].copy()
    ex["expected"], ex["found"] = m.prob_dcm_now(ex.sx.values, ex.before.values, ex.age.values), (ex.result == "A") * 1
    g = ex.groupby("breeder_no")[["found", "expected"]].sum()
    top = g.sort_values("expected", ascending=False).head(10)
    print("findings at follow-up in the ten kennels with most expected:\n" + top.round(1).to_string())
    e0 = pd.Series(m.prob_dcm_now(u.sx.values, np.full(len(u), START), u.enroll_age.values), u.index)
    k = pd.DataFrame(dict(found=(u.aff_age <= u.enroll_age) * 1, expected=e0)).groupby(u.breeder_no).sum().add(g, fill_value=0)
    w = k.expected * 0.25 / (1 + k.expected * 0.25)                     # shrinkage, kennel variance 0.25
    factor = 1 + w * (k.found / k.expected - 1)
    el = d[(d.status == "A") & (d.extract_age < v3.RECALL_UNDER) & ~d.affected].copy()
    now, th = set(v3.recall_list(d, m).dog_id), m.th.copy()
    for kennel, i in el.groupby("breeder_no").groups.items():
        m.th = th.copy()
        m.th[[0, OneSex.P1 + OneSex.P2]] += np.log(factor.get(kennel, 1.0))
        q = el.loc[i]
        el.loc[i, "p"] = m.prob_dcm_now(q.sx.values, q.clear_age.fillna(START).values, q.extract_age.values)
    new = set(el.sort_values("p", ascending=False).head(v3.APPOINTMENTS).index)
    print(f"names on the list that would change: {len(new - now)} of {v3.APPOINTMENTS}")
    m.th = th
    print("\n4 route C, year of birth and the recall list")
    since = u.enroll_date >= "2018-10-01"
    gap = (u.aff_age <= u.enroll_age) * 1 - e0
    for name, w in (("before October 2018", ~since), ("since October 2018", since)):
        se = np.sqrt((gap[w].groupby(u.breeder_no[w]).sum() ** 2).sum())
        print(f"affected at enrollment, {name}: {(u.aff_age <= u.enroll_age)[w].sum()} found, {e0[w].sum():.1f} expected "
              f"(standard error by kennel {se:.1f})")
    for name, w in (("born before 2014", ex.date_of_birth < "2014-01-01"), ("born since", ex.date_of_birth >= "2014-01-01")):
        print(f"follow-up examinations, {name}: {ex.found[w].sum()} found, {ex.expected[w].sum():.1f} expected")
    young = Model(u[~old]).fit()
    other, chosen = v3.recall_list(d, young), d.loc[sorted(now)]
    p = young.prob_dcm_now(chosen.sx.values, chosen.clear_age.fillna(START).values, chosen.extract_age.values)
    print(f"rates fitted to dogs born since 2014 only: {len(now & set(other.dog_id))} of {v3.APPOINTMENTS} names the same; "
          f"the 40 listed dogs then hold {p.sum():.1f} expected affected, not {v3.recall_list(d, m).prob.astype(float).sum():.1f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
```

## evidence/further\_checks.txt

[Open the file](output/evidence/further_checks.txt) · text, 3 KB

```
Percentages by ages 3, 5, 7, 9, 11:   all dogs | males | females

onset_v3                                              3.4  11.8  28.8  48.2  62.6 |   4.8  16.2  36.8  57.5    -- |   2.5   9.1  23.9  42.6  57.7
alive three years after onset at age 7 in the fitted model: 0.30
alive three years after the finding, as observed (Kaplan-Meier, 629 dogs): 0.26

1 other forms for survival after onset (change in log-likelihood)
Weibull, same at every age (-3.5)                     3.5  12.2  29.1  47.8  61.3 |   5.0  16.7  37.2  57.2    -- |   2.6   9.4  24.1  42.0  56.1
constant in 4 spans of time (cuts 1, 2, 3 years) (-3.3)  3.6  12.4  29.6  48.7  62.5 |   5.2  17.0  37.9  58.2    -- |   2.7   9.6  24.6  43.0  57.4
constant in 6 spans (0.5, 1, 2, 3, 4.5 years) (-3.2)  3.7  12.5  29.8  49.1  63.0 |   5.2  17.2  38.1  58.6    -- |   2.8   9.7  24.8  43.3  57.9
forced: 30% alive three years after onset (-0.0)      3.4  11.8  28.9  48.3  62.8 |   4.8  16.2  36.9  57.6    -- |   2.5   9.1  24.0  42.7  57.8
forced: 20% alive three years after onset (-9.2)      3.6  12.7  31.8  54.6  72.3 |   5.1  17.3  39.8  63.4    -- |   2.7   9.9  27.0  49.3  67.9

2 year of birth
born before 2014 (1260 dogs)                          3.3  14.1  34.5  55.9  71.1 |   4.3  18.5  41.3  63.0    -- |   2.7  11.4  30.2  51.5  67.1
born since (1905 dogs)                                3.2  10.0  23.5  39.6  53.3 |   4.7  14.0  33.3  51.9    -- |   2.4   7.7  17.7  32.3  47.8
difference in standard errors (kennel jackknife), all dogs: [0.1 2.7 3.8 3.3 2.6]
joint fit, likelihood ratio 21.9 on 14 degrees of freedom, p = 0.08 (kennels not allowed for)

3 kennel and the recall list
findings at follow-up in the ten kennels with most expected:
            found  expected
breeder_no                 
K313           36      31.4
K106           33      27.5
K375           23      25.6
K223           15      23.4
K641           26      23.2
K371           12      19.9
K578           31      19.3
K673           33      14.8
K116            8      12.7
K493            5      11.2
names on the list that would change: 15 of 40

4 route C, year of birth and the recall list
affected at enrollment, before October 2018: 116 found, 115.6 expected (standard error by kennel 9.6)
affected at enrollment, since October 2018: 113 found, 132.3 expected (standard error by kennel 13.8)
follow-up examinations, born before 2014: 286 found, 267.3 expected
follow-up examinations, born since: 183 found, 196.0 expected
rates fitted to dogs born since 2014 only: 35 of 40 names the same; the 40 listed dogs then hold 13.8 expected affected, not 14.6
```

## evidence/made\_up\_registries\_results.csv

[Open the file](output/evidence/made_up_registries_results.csv) · CSV table, 649 KB

| scenario | seed | affected | settled | recall\_expected | recall\_true | eligible\_expected | eligible\_true | group | age | true | est | lower | upper | v2 | v2\_lower |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | F | 3 | 0.02151 | 0.02079 | 0.01266 | 0.03395 | 0.01094 | 0.00617 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | F | 5 | 0.09643 | 0.09553 | 0.07603 | 0.1194 | 0.05925 | 0.04776 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | F | 7 | 0.23544 | 0.21972 | 0.18226 | 0.26241 | 0.15928 | 0.13958 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | F | 9 | 0.40906 | 0.37394 | 0.31675 | 0.43487 | 0.31135 | 0.28212 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | F | 11 | 0.56234 | 0.52172 | 0.44997 | 0.59259 | 0.49945 | 0.45758 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | M | 3 | 0.03299 | 0.04057 | 0.02815 | 0.05814 | 0.02125 | 0.01265 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | M | 5 | 0.14482 | 0.15417 | 0.11983 | 0.19616 | 0.10546 | 0.08589 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | M | 7 | 0.33426 | 0.37288 | 0.3121 | 0.43797 | 0.26299 | 0.23183 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | M | 9 | 0.53885 | 0.594 | 0.52307 | 0.66121 | 0.49275 | 0.44973 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | M | 11 | 0.6857 | 0.73467 | 0.66156 | 0.79685 | 0.7104 | 0.65859 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | ALL | 3 | 0.02599 | 0.02834 | 0.02087 | 0.03838 | 0.01477 | 0.01039 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | ALL | 5 | 0.1153 | 0.11791 | 0.09569 | 0.14446 | 0.07629 | 0.06603 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | ALL | 7 | 0.27398 | 0.27816 | 0.23536 | 0.32543 | 0.19738 | 0.18035 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | ALL | 9 | 0.45968 | 0.45791 | 0.39935 | 0.51765 | 0.37643 | 0.35186 |
| A | 1 | 865 | 1 | 14.737 | 14 | 80.18857 | 79 | ALL | 11 | 0.61045 | 0.60298 | 0.53597 | 0.66634 | 0.57554 | 0.5423 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | F | 3 | 0.02151 | 0.02652 | 0.01646 | 0.04245 | 0.01369 | 0.00824 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | F | 5 | 0.09643 | 0.09188 | 0.07104 | 0.11805 | 0.05887 | 0.04714 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | F | 7 | 0.23544 | 0.22222 | 0.18456 | 0.26509 | 0.15579 | 0.13577 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | F | 9 | 0.40906 | 0.38956 | 0.3287 | 0.45405 | 0.30904 | 0.27919 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | F | 11 | 0.56234 | 0.53679 | 0.45895 | 0.61287 | 0.46729 | 0.42538 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | M | 3 | 0.03299 | 0.02997 | 0.01864 | 0.04786 | 0.01572 | 0.00851 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | M | 5 | 0.14482 | 0.11225 | 0.0837 | 0.14896 | 0.07524 | 0.05864 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | M | 7 | 0.33426 | 0.2859 | 0.23084 | 0.34816 | 0.22307 | 0.19362 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | M | 9 | 0.53885 | 0.48567 | 0.40939 | 0.56262 | 0.41134 | 0.3696 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | M | 11 | 0.6857 | 0.62752 | 0.54119 | 0.70642 | 0.62145 | 0.56662 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | ALL | 3 | 0.02599 | 0.02792 | 0.01942 | 0.03997 | 0.0145 | 0.01014 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | ALL | 5 | 0.1153 | 0.10012 | 0.07993 | 0.12472 | 0.0652 | 0.05556 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | ALL | 7 | 0.27398 | 0.24799 | 0.20737 | 0.29361 | 0.1816 | 0.16481 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | ALL | 9 | 0.45968 | 0.42844 | 0.36691 | 0.49226 | 0.34738 | 0.32296 |
| A | 2 | 779 | 1 | 12.623 | 13 | 75.09254 | 80 | ALL | 11 | 0.61045 | 0.57349 | 0.50012 | 0.64377 | 0.52436 | 0.4908 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | F | 3 | 0.02151 | 0.01529 | 0.00588 | 0.03919 | 0.0088 | 0.0045 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | F | 5 | 0.09643 | 0.07998 | 0.05695 | 0.11126 | 0.05166 | 0.04072 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | F | 7 | 0.23544 | 0.2036 | 0.15737 | 0.25923 | 0.15 | 0.13052 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | F | 9 | 0.40906 | 0.36738 | 0.29516 | 0.44611 | 0.2975 | 0.26813 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | F | 11 | 0.56234 | 0.52531 | 0.44393 | 0.60538 | 0.50648 | 0.46254 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | M | 3 | 0.03299 | 0.02661 | 0.01548 | 0.0454 | 0.01524 | 0.00804 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | M | 5 | 0.14482 | 0.11463 | 0.08502 | 0.15283 | 0.07731 | 0.06039 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | M | 7 | 0.33426 | 0.29073 | 0.23877 | 0.3488 | 0.21728 | 0.18811 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | M | 9 | 0.53885 | 0.49914 | 0.42349 | 0.57483 | 0.45721 | 0.41437 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | M | 11 | 0.6857 | 0.65331 | 0.56344 | 0.73342 | 0.68218 | 0.62415 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | ALL | 3 | 0.02599 | 0.01969 | 0.01234 | 0.03129 | 0.01124 | 0.00743 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | ALL | 5 | 0.1153 | 0.09344 | 0.07051 | 0.12283 | 0.06136 | 0.05201 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | ALL | 7 | 0.27398 | 0.23743 | 0.19355 | 0.28769 | 0.17516 | 0.15875 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | ALL | 9 | 0.45968 | 0.41854 | 0.35259 | 0.48753 | 0.35703 | 0.33235 |
| A | 3 | 809 | 1 | 11.904 | 10 | 66.60263 | 61 | ALL | 11 | 0.61045 | 0.57501 | 0.49799 | 0.64854 | 0.56942 | 0.53434 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | F | 3 | 0.02151 | 0.00809 | 0.00331 | 0.01963 | 0.00508 | 0.00177 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | F | 5 | 0.09643 | 0.07211 | 0.05478 | 0.09438 | 0.04671 | 0.03622 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | F | 7 | 0.23544 | 0.2046 | 0.17316 | 0.24009 | 0.16057 | 0.1403 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | F | 9 | 0.40906 | 0.38136 | 0.33148 | 0.43386 | 0.32333 | 0.29285 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | F | 11 | 0.56234 | 0.55595 | 0.48971 | 0.62025 | 0.52642 | 0.48172 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | M | 3 | 0.03299 | 0.02485 | 0.01489 | 0.04119 | 0.0163 | 0.00883 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | M | 5 | 0.14482 | 0.12838 | 0.1037 | 0.15791 | 0.09356 | 0.07501 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | M | 7 | 0.33426 | 0.317 | 0.27157 | 0.36621 | 0.24363 | 0.21272 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | M | 9 | 0.53885 | 0.52838 | 0.46076 | 0.59497 | 0.48433 | 0.44095 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | M | 11 | 0.6857 | 0.68914 | 0.61287 | 0.75636 | 0.71626 | 0.66284 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | ALL | 3 | 0.02599 | 0.01465 | 0.00939 | 0.0228 | 0.00937 | 0.00585 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | ALL | 5 | 0.1153 | 0.09414 | 0.07791 | 0.11334 | 0.06441 | 0.0548 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | ALL | 7 | 0.27398 | 0.2486 | 0.21753 | 0.28251 | 0.19132 | 0.17412 |
| A | 4 | 833 | 1 | 13.279 | 11 | 77.98008 | 81 | ALL | 9 | 0.45968 | 0.43891 | 0.38921 | 0.48986 | 0.38215 | 0.35688 |

… (6,541 more rows and more columns in the original file)

## evidence/made\_up\_registries\_summary.txt

[Open the file](output/evidence/made_up_registries_summary.txt) · text, 6 KB

```
         settled      affected        
            size mean     size    mean
scenario                              
A            200  1.0      200  853.30
B            120  1.0      120  745.88
C            120  1.0      120  790.18
                    true    v3  v3_sd  v3_covers  v3_width    v2  v2_covers  v2_width  interval_weibull
scenario group age                                                                                     
A        ALL   3     2.6   2.6    0.5       93.5       1.9   1.4        1.0       0.9               2.3
               5    11.5  11.4    1.3       91.5       5.1   7.3        0.0       2.0               9.4
               7    27.4  27.4    2.4       94.0       9.3  19.6        0.0       3.4              22.3
               9    46.0  45.8    3.2       94.0      12.8  38.4        3.0       5.0              39.8
               11   61.0  60.9    3.4       94.0      14.2  59.5       66.0       6.9              58.9
         F     3     2.2   2.1    0.5       96.5       2.2   1.2       10.5       1.0               1.9
               5     9.6   9.6    1.3       94.5       5.2   6.1        0.0       2.4               7.8
               7    23.5  23.5    2.2       93.5       9.2  16.7        0.0       4.1              19.1
               9    40.9  40.8    3.2       93.5      12.9  33.6        5.5       6.2              35.2
               11   56.2  56.2    3.6       94.5      15.0  54.1       69.5       8.8              53.7
         M     3     3.3   3.3    0.7       97.0       3.4   1.9       10.5       1.6               3.0
               5    14.5  14.3    1.9       95.0       7.6   9.4        1.0       3.7              11.9
               7    33.4  33.3    3.1       95.0      12.2  24.5        1.0       6.0              27.6
               9    53.9  53.7    3.9       93.5      15.5  46.2       17.0       8.4              47.7
               11   68.6  68.4    4.0       95.0      16.6  68.7       80.0      11.0              67.8
B        ALL   3     1.6   1.6    0.3       96.7       1.5   0.9        7.5       0.7               1.9
               5     8.9   9.1    1.0       95.0       4.3   5.6        0.0       1.8               7.6
               7    23.5  24.5    2.0       94.2       8.3  16.9        0.0       3.3              18.3
               9    40.0  41.2    2.8       95.8      11.5  33.8        8.3       4.8              33.6
               11   52.3  53.8    3.2       94.2      13.0  51.4       61.7       6.7              51.1
         F     3     1.2   1.2    0.3       98.3       1.7   0.7       31.7       0.8               1.4
               5     7.0   7.1    0.9       98.3       4.3   4.4        0.8       2.0               6.0
               7    19.4  20.3    1.9       94.2       8.0  13.8        0.8       3.8              15.3
               9    35.0  36.2    2.9       94.2      11.5  29.4       17.5       5.9              29.4
               11   47.8  49.2    3.4       94.2      13.6  46.9       70.8       8.5              46.5
         M     3     2.1   2.1    0.7       96.7       3.0   1.2       22.5       1.3               2.7
               5    12.0  12.3    1.7       95.8       7.0   7.7        1.7       3.4              10.1
               7    30.0  31.0    2.8       92.5      11.6  22.0        0.8       5.9              23.3
               9    47.8  49.0    3.5       93.3      14.4  41.1       21.7       8.2              40.6
               11   59.3  61.0    3.9       95.8      15.4  59.0       83.3      10.9              59.1
C        ALL   3     2.6   2.5    0.4       98.3       2.3   1.4        0.8       0.9               2.5
               5    11.2  11.2    1.4       98.3       6.8   7.2        0.8       2.0               9.3
               7    26.0  26.2    2.7       97.5      12.8  18.8        1.7       3.4              20.9
               9    42.5  42.5    3.5       96.7      17.1  35.3        6.7       4.9              36.2
               11   55.5  55.5    3.8       96.7      18.9  53.8       60.8       6.8              53.1
         F     3     2.1   2.1    0.5       99.2       2.4   1.2       10.8       1.0               2.1
               5     9.4   9.5    1.4       96.7       6.5   6.0        2.5       2.3               7.8
               7    22.5  22.8    2.6       97.5      12.2  16.1        3.3       4.0              18.1
               9    38.1  38.1    3.5       96.7      17.0  31.2        9.2       6.0              32.3
               11   51.3  51.3    4.0       95.0      19.6  49.2       65.0       8.6              48.6
         M     3     3.3   3.2    0.7      100.0       3.6   1.9       15.8       1.6               3.3
               5    14.1  13.9    1.8       98.3       9.3   9.1        0.8       3.6              11.6
               7    31.5  31.7    3.3       97.5      15.7  23.2        4.2       5.9              25.5
               9    49.3  49.4    4.2       97.5      19.5  42.2       21.7       8.2              42.9
               11   62.1  62.1    4.4       98.3      20.6  61.3       82.5      11.0              60.9
          covered  v2_covered
scenario                     
A            94.3        17.7
B            95.3        21.9
C            97.6        19.1
          recall_expected  recall_true  eligible_expected  eligible_true
scenario                                                                
A                    13.1         13.0               78.7           78.6
B                    10.3          9.9               71.3           69.8
C                    11.5         11.2               72.9           72.2
```

## evidence/second\_calculation.py

[Open the file](output/evidence/second_calculation.py) · Python code, 5 KB

```
#!/usr/bin/env python3
"""
second_calculation.py    the arithmetic of onset_v3.py repeated by separate code

usage:  python second_calculation.py <extract folder> <folder holding recall_list.csv>

Takes only the fitted rates from onset_v3.py.  Builds the dogs' records again with plain loops, works
out the likelihood of 400 dogs and the 40 recall probabilities by a fine sum over days of onset, and
finds the percentages by simulating two million dogs of each sex.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd, onset_v3 as v3

if len(sys.argv) != 3:
    sys.exit(__doc__)
P = sys.argv[1].rstrip("/") + "/"
D = pd.read_csv(P + "dogs.csv", parse_dates=["date_of_birth", "enroll_date"])
E = pd.read_csv(P + "exams.csv", parse_dates=["exam_date"])
S = pd.read_csv(P + "status.csv", parse_dates=["status_date"])
# independent record building with plain loops
rec = {}
for g, e in E.sort_values("exam_date").groupby("dog_id"):
    cl = []
    af = []
    for r in e.itertuples():
        if r.result == "D":
            continue
        res = r.result
        if (
            res == "A"
            and r.examiner == "VET"
            and any(
                (q.examiner == "CARD" and q.result == "C" and 0 <= (q.exam_date - r.exam_date).days <= 120)
                for q in e.itertuples()
            )
        ):
            res = "C"
        (cl if res == "C" else af).append(r.exam_date)
    rec[g] = (max(cl) if cl else None, min(af) if af else None)
X = D.merge(S, on="dog_id")
X["lc"] = [rec[i][0] for i in X.dog_id]
X["fa"] = [rec[i][1] for i in X.dog_id]
for c, n in (("lc", "cage"), ("fa", "aage"), ("enroll_date", "eage"), ("status_date", "tage")):
    X[n] = (pd.to_datetime(X[c]) - X.date_of_birth).dt.days / 365.25
d, _ = v3.one_row_per_dog(*v3.read_extract(P))
dd = d.loc[X.dog_id]
print(
    "records agree (last clear, first affected, enrollment, end); number affected:",
    np.allclose(dd.clear_age, X.cage, equal_nan=True),
    np.allclose(dd.aff_age, X.aage, equal_nan=True),
    np.allclose(dd.enroll_age, X.eage),
    np.allclose(dd.end_age, X.tage),
    X.fa.notna().sum(),
)
print("known clear: age, all, males, females")
for a in v3.AGES:
    k = (X.eage <= a) & (X.cage >= a)
    print(a, k.sum(), (k & X.sex.str[0].eq("M")).sum(), (k & X.sex.str[0].eq("F")).sum())
u = v3.for_estimation(d)
m = v3.Model(u).fit()
ll = pd.Series(m.loglik(m.th, False)[0], u.index)
# brute force
h = 0.005
g = np.arange(1, 26, h) + h / 2


def parts(s):
    b1, b2, phi = m.split(m.th, s)
    l1 = np.exp(v3.onset_basis(g) @ b1)
    l2 = np.exp(v3.death_basis(g) @ b2)
    C = lambda l: (lambda x: np.interp(x, np.r_[1, g + h / 2], np.r_[0, np.cumsum(l) * h]))
    return l1, l2, C(l1), C(l2), b2, phi


Q = {"F": parts(0), "M": parts(1)}


def dens(sx, lo, hi, end, dead, clear):
    l1, l2, A1, A2, b2, phi = Q[sx]
    k = np.exp(phi[1])
    sc = np.exp(phi[0])
    n = 4000
    uu = lo + (np.arange(n) + 0.5) * (hi - lo) / n
    t = end - uu
    f = np.exp(phi[2] * (uu - 7) / 5)
    l2e = float(np.exp(v3.death_basis(np.array([end])) @ b2)[0])
    q = (
        np.interp(uu, g, l1)
        * np.exp(-A1(uu) - A2(end) - f * (t / sc) ** k)
        * ((l2e + f * k / sc * (t / sc) ** (k - 1)) if dead else 1)
    )
    none = (np.exp(-A1(end) - A2(end)) * (l2e if dead else 1)) if clear else 0
    return none, q.mean() * (hi - lo)


diff = []
for i in u.sample(400, random_state=1).index:
    r = u.loc[i]
    lo = max(r.clear_age, 1) if r.clear_age == r.clear_age else 1
    a = sum(dens(r.sx, lo, r.aff_age if r.affected else r.end_age, r.end_age, r.dead, not r.affected))
    b = sum(dens(r.sx, 1, r.enroll_age, r.enroll_age, False, True))
    diff.append(np.log(a) - np.log(b) - ll[i])
diff = np.array(diff)
print("max |loglik diff|", np.abs(diff).max())
L = pd.read_csv(pathlib.Path(sys.argv[2]) / "recall_list.csv").set_index("dog_id")
e = []
for i, r in L.iterrows():
    z = d.loc[i]
    n, q = dens(z.sx, z.clear_age, z.extract_age, z.extract_age, False, True)
    e.append(q / (n + q) - r.prob)
print("recall max diff", np.abs(e).max())
# Monte Carlo from fitted hazards
rng = np.random.default_rng(1)
for sx in "FM":
    l1, l2, A1, A2, b2, phi = Q[sx]
    n = 2_000_000
    x = np.r_[1, g + h / 2]
    T1 = np.interp(rng.exponential(size=n), A1(x), x, right=99)
    T2 = np.interp(rng.exponential(size=n), A2(x), x, right=98)
    print("simulated percentages", sx, [round(float(100 * ((T1 < T2) & (T1 <= a)).mean()), 2) for a in v3.AGES])
print("program: F, M, all dogs")
print((100 * m.percentages(m.th)).round(2))
# gradient
f = lambda t: m.loglik(t, False)[0].sum()
G = m.loglik(m.th)[1].sum(0)
print("grad at max", np.abs(G).max())
# eligible set & next dogs
el = X[
    (X.status == "A")
    & (X.fa.isna())
    & ((X.status_date[X.status == "A"].iloc[0] - X.date_of_birth).dt.days / 365.25 < 10)
]
print("eligible", len(el), "recall all eligible", set(L.index) <= set(el.dog_id))
```

## evidence/second\_calculation.txt

[Open the file](output/evidence/second_calculation.txt) · text, 1 KB

```
records agree (last clear, first affected, enrollment, end); number affected: True True True True 778
known clear: age, all, males, females
3 951 352 599
5 875 301 574
7 577 187 390
9 294 86 208
11 96 23 73
max |loglik diff| 5.983088089189792e-05
recall max diff 0.0004977755815257501
simulated percentages F [2.5, 9.17, 23.95, 42.61, 57.71]
simulated percentages M [4.77, 16.18, 36.81, 57.51, 70.74]
program: F, M, all dogs
[[ 2.49  9.13 23.93 42.59 57.68]
 [ 4.77 16.17 36.82 57.5  70.74]
 [ 3.35 11.79 28.8  48.22 62.62]]
grad at max 5.0390587587149926e-08
eligible 979 recall all eligible True
```

## Note\_on\_onset\_program\_v3.docx

[Open the file](output/Note_on_onset_program_v3.docx) · Word document, 92 KB

**To:** Christine Murphy, Executive Director, and Dr. Stephen Willis, Scientific Adviser  
**From:** Dakota Friedman  
**Subject:** Version 3 of the onset program (PR-07, issue 2), run on the extract of 31 March 2026

Sections 1 and 2 are for both readers and need no statistics. Sections 3 to 5 hold the technical detail.

#### 1 The result

The table is ready to print and the list of 40 dogs is ready to use, subject to the three points under “Before anything is sent”. **The new figures are higher than last year’s: by age 9, 48 in 100 Dobermans develop DCM, where Circular 13 said 42.** This does not mean the disease has become more common. The new method applied to last year’s records gives 47.5 percent, almost the same as this year. The change comes from how the figures are worked out.

**Table 1.** Percentage developing DCM by each age, with 95 percent limits, and the Circular 13 figure

| **Age** | **All dogs** | **95% limits** | **2025** | **Males** | **95% limits** | **2025** | **Females** | **95% limits** | **2025** |
|---------|--------------|----------------|----------|-----------|----------------|----------|-------------|----------------|----------|
| By 3    | 3.4%         | 2.3 to 4.8     | 2.2%     | 4.8%      | 3.1 to 7.3     | 2.8%     | 2.5%        | 1.4 to 4.4     | 1.9%     |
| By 5    | 11.8%        | 9.4 to 14.7    | 9.5%     | 16.2%     | 12.6 to 20.4   | 12.4%    | 9.1%        | 6.7 to 12.3    | 7.8%     |
| By 7    | 28.8%        | 24.0 to 34.1   | 23.9%    | 36.8%     | 31.0 to 43.0   | 32.5%    | 23.9%       | 19.1 to 29.6   | 18.9%    |
| By 9    | 48.2%        | 41.2 to 55.3   | 41.5%    | 57.5%     | 50.1 to 64.5   | 51.7%    | 42.6%       | 35.0 to 50.6   | 35.7%    |
| By 11   | 62.6%        | 54.2 to 70.3   | 61.0%    | withheld  |                | 71.1%    | 57.7%       | 48.5 to 66.4   | 55.4%    |

**Males at 11 are withheld.** Only 23 males are known to have been clear at that age, and PR-07 requires 50. **The limits are more than twice as wide as before at most ages** for all dogs together. The old ones treated every dog as a separate piece of evidence, but DCM runs in kennels, and ten kennels bred 43 percent of our dogs. The old ones also ignored the uncertainty about DCM that was never found.

**The 40 dogs.** Their chances of having DCM now run from 30 to 44 percent, against an average of 10 percent among the 979 dogs that qualify. About 15 of the 40 can be expected to have it. Thirty-four are males. Most are eight or nine years old, and on average it is nearly five years since their last clear examination.

##### Before anything is sent

- **The circular’s wording must change with its numbers.** I suggest: “Of 100 Dobermans alive and free of DCM on their first birthday, about 48 develop it by the age of 9. Dogs that die first of something else are counted as not developing it.” The paragraph “How they were worked out” no longer applies. I suggest: “The figures allow for disease that began between examinations, for disease that was never found before a dog died, and for dogs that died before they could be enrolled. The limits allow for differences between kennels. The figures are higher than last year’s because the method has changed.” Last year’s sentence that the figures are much the same as before should go, and the blank row for males at 11 should read “too few dogs”.

- **The letters should not suggest that DCM has been found.** More than half of the 40 dogs probably do not have it. The letter can say that the dog was chosen for its age, its sex and the time since its last clear examination. I would not quote the probability.

- **The list is as of 31 March.** Please ask Mr. Gonzales whether any of the 40 has died or been examined since. If a place falls free, the next dogs in order are DP-06169, DP-05158, DP-05582, DP-05754 and DP-05507.

##### If a breeder asks

**Has DCM become more common?** The records do not show it. Run on the records as they stood each March since 2021, the new method gives between 47.5 and 51.4 percent by age 9, with no rise. Please do not say that it is falling either; section 5 explains why.

**Was last year’s circular wrong?** It was too low at most ages, because it missed disease that nobody had found. It also answered a slightly different question. At 11 its errors largely canceled out, which is why that figure barely moves.

**What does “41.2 to 55.3” mean?** With the dogs and kennels we happen to have, the true figure for the breed could reasonably lie anywhere in that range. A difference of two or three points between one year’s circular and the next should not be read as a change in the disease.

#### 2 Why the figures differ from Circular 13

I rebuilt the extract of 31 March 2025 from the dates on which dogs were enrolled and results lodged. The old program run on it gives every figure in Circular 13. I then changed one thing at a time. Some steps raise the figures and some lower them.

(picture)

**Figure 1.** From Circular 13 to the new table: all dogs, percentage by age 9, one change at a time (axis starts at 25)

**Table 2.** The same steps at every age, in percentage points

| **Change**                                        | **All, 3** | **All, 5** | **All, 7** | **All, 9** | **All, 11** | **Males, 9** | **Females, 9** |
|---------------------------------------------------|------------|------------|------------|------------|-------------|--------------|----------------|
| **Circular 13**                                   | **2.2**    | **9.5**    | **23.9**   | **41.5**   | **61.0**    | **51.7**     | **35.7**       |
| 1 Another year of records                         | 0.0        | −0.2       | −0.6       | −0.3       | +0.3        | −0.2         | −0.4           |
| 2 Dogs reported by clinics left out               | −0.3       | −0.9       | −2.2       | −2.7       | −2.3        | −4.0         | −1.8           |
| 3 Onset not assumed to be half way                | +0.5       | +0.5       | +1.1       | +1.1       | −2.2        | +2.1         | +0.2           |
| 4 Dogs that die first count as not developing DCM | 0.0        | −0.3       | −1.6       | −5.6       | −13.0       | −7.8         | −4.3           |
| 5 DCM that was never found allowed for            | 0.0        | +0.9       | +4.8       | +10.8      | +16.5       | +12.5        | +9.7           |
| 6 Deaths before enrollment allowed for            | +0.9       | +2.1       | +3.4       | +3.5       | +2.5        | +3.2         | +3.5           |
| **New table**                                     | **3.4**    | **11.8**   | **28.8**   | **48.2**   | **62.6**    | **57.5**     | **42.6**       |

Rounding can leave the last digit one out. At age 9, for all dogs, the changes of method together are worth +7.0 points and another year of records −0.3. Taken the other way round, with the new method used on both extracts, the extra year is worth +0.7. How the total is shared among steps 2 to 6 depends on the order in which they are taken.

- **Clinic cases (2).** Since 2018 clinics have told us of dogs in which they have just found DCM. These 80 dogs joined because they were ill. Counting them makes the breed look worse than it is.

- **Half way (3).** Between a clear visit and an affected one the disease may have begun at any time. The new method gives each possible date its due weight.

- **Dogs that die first (4).** The old figures described a world in which no dog dies of anything else. Breeders ask what happens to real dogs, and PR-07 says so.

- **DCM never found (5).** The old program stopped counting a dog at its last examination. Yet 877 dogs died without a finding, often years after their last visit. The method estimates that about 520 of them had developed DCM.

- **Deaths before enrollment (6).** A dog enrolled at six must have lived to six. Dogs that developed DCM and died at four never reached us. The old program counted the survivors as if we had watched them from their first birthday.

#### 3 Method

The program fits an illness-death model: clear → DCM → dead, and clear → dead. The log onset rate is a natural cubic spline in log age (knots at 2, 4, 7 and 10 years). The log rate of other death is a natural cubic spline in age (knots at 2, 8 and 14). Both are fitted by sex. After onset an extra death rate is added: Weibull in time since onset, multiplied by a term in age at onset, and common to both sexes. The fit is by maximum likelihood.

A dog found affected contributes the integral over onset between its last clear and first affected examinations, times its later survival. A dog never found contributes two terms: still clear at the end of follow-up, or onset at any time after its last clear examination. Follow-up runs to death, to loss of contact or to the extract, as status.csv gives it. Each contribution is divided by the probability of being alive at enrollment, **whether sick or well**, because route B takes both. Earlier certificates therefore count without granting the dog a risk-free past. The percentage is the cumulative incidence of onset before death, starting from age 1.

The “all dogs” figure mixes the two sexes, 38 percent male. That is the Registry’s mix carried back to the first birthday. An equal mix would give 50.0 at age 9 in place of 48.2. The limits come from leaving out each of the 90 kennels in turn and refitting (jackknife on the logit scale). The t multiplier has 12 degrees of freedom, by Satterthwaite’s formula with kennels weighted by size, because a few large kennels carry most of the weight. The recall probability is the model’s chance of DCM on 31 March, given clear at the last clear examination and alive now.

**Dr. Willis’s suggestion.** You proposed Turnbull’s estimator or a Weibull model, with dogs never found affected censored at their last clear examination. That cures the half-way rule, and step 3 is in effect that change. It leaves steps 4 to 6 undone. Censoring at the last clear examination assumes that the dog’s later fate says nothing about its heart, but a death soon after often means DCM. On our file Turnbull gives 38.0 and the Weibull 38.4 percent by age 9. On made-up registries where the truth is 46.0, the Weibull gives 39.8. You also wrote that few dogs live much beyond three years from onset. In our file 26 percent are alive three years after the disease is found, with a median of 1.6 years, so I let the data set the survival. The fitted model has about 30 percent of dogs alive three years after onset at age 7. Forcing that down to 20 percent fits clearly worse (log-likelihood lower by 9.2) and would raise the figure by age 9 to 54.6. This is the assumption that matters most, and your view of it would be welcome on your return.

#### 4 What I decided where the papers were open

- **Kennel is not used to rank the 40 dogs.** PR-07 3.2 names sex, age and the dog’s own record. Kennels do differ: in K673, 33 dogs were found affected at follow-up where 15 were expected. A rough allowance for kennel would replace about 15 of the 40. The Board may wish to consider this for next year.

- **An unreviewed finding stands,** even if it was made within 120 days of the extract (Manual 5.3 and 5.4). The dog is not offered an appointment.

- **Deferred results are ignored,** and the Holter counts are not used (Manual 5.1 and 5.2).

- **If the extract contradicts the Manual,** the program names the dogs and stops. Examples are an unknown code, a visit after death, or a clear result after a standing affected one. Dogs whose enrollment result is not yet lodged are left out of the table and counted on the screen.

#### 5 Evidence that the answers are right

**Made-up registries with known answers.** I generated 440 registries in which every dog’s true onset is known and put them through the program’s calculation. They copy our kennel sizes, enrollment at any age, certificates, irregular visits, undiscovered deaths, mistaken findings, lost contact and clinic cases. The rates were generated with formulas different from those the program fits. Scenario A resembles our file. In B the curves have another shape and few dogs live three years after onset. In C kennels differ much more. The calculation settled in all 440.

**Table 3.** Made-up registries: true percentage, average answer, and how often the 95 percent limits held the truth (Held). Old is the 2019 program; Weibull is the method suggested on 2 April

| **Scenario**          | **Age** | **All dogs** |         |          | **Males** |         |          | **Females** |         |          | **All dogs, other methods** |          |             |
|-----------------------|---------|--------------|---------|----------|-----------|---------|----------|-------------|---------|----------|-----------------------------|----------|-------------|
|                       |         | **Truth**    | **New** | **Held** | **Truth** | **New** | **Held** | **Truth**   | **New** | **Held** | **Old**                     | **Held** | **Weibull** |
| A like ours           | 3       | 2.6          | 2.6     | 94%      | 3.3       | 3.3     | 97%      | 2.2         | 2.1     | 96%      | 1.4                         | 1%       | 2.3         |
| (200 registries)      | 5       | 11.5         | 11.4    | 92%      | 14.5      | 14.3    | 95%      | 9.6         | 9.6     | 94%      | 7.3                         | 0%       | 9.4         |
|                       | 7       | 27.4         | 27.4    | 94%      | 33.4      | 33.3    | 95%      | 23.5        | 23.5    | 94%      | 19.6                        | 0%       | 22.3        |
|                       | 9       | 46.0         | 45.8    | 94%      | 53.9      | 53.7    | 94%      | 40.9        | 40.8    | 94%      | 38.4                        | 3%       | 39.8        |
|                       | 11      | 61.0         | 60.9    | 94%      | 68.6      | 68.4    | 95%      | 56.2        | 56.2    | 94%      | 59.5                        | 66%      | 58.9        |
| B other shapes        | 3       | 1.6          | 1.6     | 97%      | 2.1       | 2.1     | 97%      | 1.2         | 1.2     | 98%      | 0.9                         | 8%       | 1.9         |
| (120 registries)      | 5       | 8.9          | 9.1     | 95%      | 12.0      | 12.3    | 96%      | 7.0         | 7.1     | 98%      | 5.6                         | 0%       | 7.6         |
|                       | 7       | 23.5         | 24.5    | 94%      | 30.0      | 31.0    | 92%      | 19.4        | 20.3    | 94%      | 16.9                        | 0%       | 18.3        |
|                       | 9       | 40.0         | 41.2    | 96%      | 47.8      | 49.0    | 93%      | 35.0        | 36.2    | 94%      | 33.8                        | 8%       | 33.6        |
|                       | 11      | 52.3         | 53.8    | 94%      | 59.3      | 61.0    | 96%      | 47.8        | 49.2    | 94%      | 51.4                        | 62%      | 51.1        |
| C kennels differ more | 3       | 2.6          | 2.5     | 98%      | 3.3       | 3.2     | 100%     | 2.1         | 2.1     | 99%      | 1.4                         | 1%       | 2.5         |
| (120 registries)      | 5       | 11.2         | 11.2    | 98%      | 14.1      | 13.9    | 98%      | 9.4         | 9.5     | 97%      | 7.2                         | 1%       | 9.3         |
|                       | 7       | 26.0         | 26.2    | 98%      | 31.5      | 31.7    | 98%      | 22.5        | 22.8    | 98%      | 18.8                        | 2%       | 20.9        |
|                       | 9       | 42.5         | 42.5    | 97%      | 49.3      | 49.4    | 98%      | 38.1        | 38.1    | 97%      | 35.3                        | 7%       | 36.2        |
|                       | 11      | 55.5         | 55.5    | 97%      | 62.1      | 62.1    | 98%      | 51.3        | 51.3    | 95%      | 53.8                        | 61%      | 53.1        |

Over all 45 combinations of scenario, group and age, the average error of the new percentages was at most 1.7 points, and the limits held the truth between 92 and 100 percent of the time. The average was 95. I set the degrees of freedom (section 3) after the first 219 registries, where a larger value had held the truth 93 percent of the time; those 219 are shown with the final setting. The fair test is therefore the 221 registries made afterwards: 96 percent. The recall lists promised 13.1, 10.3 and 11.5 affected dogs in 40 on average in A, B and C, and held 13.0, 9.9 and 11.2.

**A second calculation.** Separate code, written from the description in section 3, gives the same likelihood for 400 dogs, the same 40 probabilities and, by simulating two million dogs of each sex, the same percentages.

**Our own records.** For the 3,549 examinations that followed a clear one, the model expected 463 findings and there were 469. Where it gave a chance above 30 percent, as for the 40 dogs, it expected 80 and there were 82. At enrollment it expected 248 affected dogs and there were 229. That is within chance once kennels are allowed for, but the whole shortfall falls after October 2018. Some sick dogs may have come in by route C since then in place of route B. Using only dogs clear at enrollment avoids the question and gives 50.0 percent by age 9, so any error from this source is small, and if anything it makes the table slightly low.

**Other reasonable choices** give, for all dogs by age 9: 47.1 without the largest kennel; 47.8 to 49.1 with other forms for survival after onset. These are well within the limits. The forced case in section 3 lies near the upper limit.

**Cautions.** Fitted separately, dogs born before 2014 give 56 percent by age 9 and those born since give 40. The evidence that this is real is mixed. The two separate fits differ by 3.3 standard errors by the kennel jackknife, but a joint fit gives p = 0.08. The younger dogs have been followed for less time, and their follow-up examinations have found 183 cases where the single table expects 196. The list of 40 hardly depends on it: the younger dogs fitted alone give 35 of the same names and expect 14 affected in place of 15. The table averages over both groups, and the question should be looked at again next year. The figures also describe the dogs that breeders and owners bring to us. If those differ from other Dobermans, no calculation can correct it.

**Running it.** python onset_v3.py \<extract folder\> \<output folder\>. It takes under a minute, uses no random numbers and needs no yearly editing. It writes both files or neither. If it stops, files already in the output folder are from an earlier run. The evidence folder holds the programs and results behind sections 2 to 5.

## onset\_table.csv

[Open the file](output/onset_table.csv) · CSV table, 1 KB

| group | age | pct | lower | upper | known\_clear | flag |
|---|---|---|---|---|---|---|
| ALL | 3 | 3.4 | 2.3 | 4.8 | 951 | OK |
| ALL | 5 | 11.8 | 9.4 | 14.7 | 875 | OK |
| ALL | 7 | 28.8 | 24.0 | 34.1 | 577 | OK |
| ALL | 9 | 48.2 | 41.2 | 55.3 | 294 | OK |
| ALL | 11 | 62.6 | 54.2 | 70.3 | 96 | OK |
| M | 3 | 4.8 | 3.1 | 7.3 | 352 | OK |
| M | 5 | 16.2 | 12.6 | 20.4 | 301 | OK |
| M | 7 | 36.8 | 31.0 | 43.0 | 187 | OK |
| M | 9 | 57.5 | 50.1 | 64.5 | 86 | OK |
| M | 11 |   |   |   | 23 | WITHHELD |
| F | 3 | 2.5 | 1.4 | 4.4 | 599 | OK |
| F | 5 | 9.1 | 6.7 | 12.3 | 574 | OK |
| F | 7 | 23.9 | 19.1 | 29.6 | 390 | OK |
| F | 9 | 42.6 | 35.0 | 50.6 | 208 | OK |
| F | 11 | 57.7 | 48.5 | 66.4 | 73 | OK |

## onset\_v3.py

[Open the file](output/onset_v3.py) · Python code, 23 KB

```
#!/usr/bin/env python3
"""
onset_v3.py    DCM onset table and recall list (Program Requirement PR-07, issue 2)
Brush Creek Doberman Heart Registry

usage:    python onset_v3.py <extract folder> <output folder>

The extract folder holds dogs.csv, exams.csv and status.csv as described in the
Registry Data Manual, edition 9.  The program writes onset_table.csv and
recall_list.csv to the output folder.  If the extract is not as expected, or the
calculation does not settle, it says so, writes nothing and ends with exit code 1.
Nothing here needs editing from year to year: the extract date is read from status.csv.

Needs Python 3.9 or later with numpy, scipy and pandas.

THE MODEL
Each dog starts clear at its first birthday and may move

        clear  --a1(age)-->  DCM  --a2(age) + b(time since onset, age at onset)-->  dead
        clear  --a2(age)-->  dead

a1   rate of onset: log rate is a natural cubic spline in log age, by sex
a2   rate of death from other causes: log rate is a natural cubic spline in age, by sex
b    extra rate of death once the disease has begun: Weibull in time since onset,
     multiplied by a factor that depends on the age at onset; the same for both sexes

Neither the day of onset nor the state of the heart at death is ever seen.  A dog's
likelihood therefore adds up every history that fits its record:
  found affected      onset lies between its last clear and first affected examinations
  never found         still clear at the end, or onset at any time after the last clear one
and is divided by the chance of being alive at its age of enrollment, because dogs that
died earlier could never have been enrolled.  Route C dogs were enrolled because they had
DCM; they are left out of the calculation.

The percentage by age x is the chance that onset comes before both x and death.
The limits come from leaving out each kennel in turn (grouped jackknife, logit scale, t with
degrees of freedom that allow for a few kennels being much larger than the rest).
The program uses no random numbers, so the same extract gives the same output.
"""
import os
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.stats import t as student_t

AGES = [3, 5, 7, 9, 11]          # PR-07 2.1
MIN_CLEAR = 50                   # PR-07 2.6
APPOINTMENTS = 40                # PR-07 3.1
RECALL_UNDER = 10                # PR-07 3.1
REVIEW_DAYS = 120                # Manual 5.3
YEAR = 365.25                    # Manual 6
START = 1.0                      # first birthday, PR-07 2.1
ONSET_KNOTS = (2, 4, 7, 10)      # ages
DEATH_KNOTS = (2, 8, 14)         # ages


class Stop(Exception):
    """Anything that must prevent a table from being written (PR-07 4.4)."""


# ---------------------------------------------------------------- the extract

COLUMNS = {
    "dogs.csv": ["dog_id", "date_of_birth", "sex", "breeder_no", "enroll_date", "route"],
    "exams.csv": ["exam_id", "dog_id", "exam_date", "examiner", "result"],
    "status.csv": ["dog_id", "status", "status_date"],
}
DATES = {"dogs.csv": ["date_of_birth", "enroll_date"], "exams.csv": ["exam_date"],
         "status.csv": ["status_date"]}
CODES = {"dogs.csv": {"sex": {"M", "F", "MN", "FS"}, "route": {"B", "C"}},
         "exams.csv": {"examiner": {"VET", "CARD"}, "result": {"C", "A", "D"}},
         "status.csv": {"status": {"A", "D", "L"}}}


def some(ids):
    ids = list(dict.fromkeys(str(i) for i in ids))
    return ", ".join(ids[:5]) + (f" and {len(ids) - 5} more" if len(ids) > 5 else "")


def read_extract(folder):
    """Read the three files, stopping if columns, dates, codes or keys are not as the Manual says."""
    folder = pathlib.Path(folder)
    out = []
    for name, cols in COLUMNS.items():
        path = folder / name
        if not path.is_file():
            raise Stop(f"{path} was not found.")
        try:
            f = pd.read_csv(path, dtype=str, encoding="utf-8-sig", keep_default_na=False)
        except Exception as err:
            raise Stop(f"{name} could not be read: {err}")
        missing = [c for c in cols if c not in f.columns]
        if missing:
            raise Stop(f"{name} has no column {', '.join(missing)}.")
        if f.empty:
            raise Stop(f"{name} has no rows.")
        f = f.apply(lambda c: c.str.strip())
        for c in cols:
            if (f[c] == "").any():
                raise Stop(f"{name}: {c} is blank in {(f[c] == '').sum()} row(s), "
                           f"first at line {int(np.argmax(f[c] == '')) + 2}.")
        for c in DATES[name]:
            v = pd.to_datetime(f[c], format="%Y-%m-%d", errors="coerce")
            if v.isna().any():
                i = int(np.argmax(v.isna()))
                raise Stop(f"{name}: {c} is not a date written YYYY-MM-DD at line {i + 2} ('{f[c][i]}').")
            f[c] = v
        for c, allowed in CODES[name].items():
            bad = ~f[c].isin(allowed)
            if bad.any():
                raise Stop(f"{name}: {c} holds codes not in the Manual: {some(f[c][bad])}.")
        key = "exam_id" if name == "exams.csv" else "dog_id"
        if f[key].duplicated().any():
            raise Stop(f"{name}: {key} is repeated: {some(f[key][f[key].duplicated()])}.")
        out.append(f)
    dogs, exams, status = out
    a, b = set(dogs.dog_id), set(status.dog_id)
    if a != b:
        raise Stop(f"dogs.csv and status.csv do not hold the same dogs: {some(sorted(a ^ b))}.")
    if not set(exams.dog_id) <= a:
        raise Stop(f"exams.csv has dogs that are not in dogs.csv: {some(sorted(set(exams.dog_id) - a))}.")
    return dogs, exams, status


def settle_reviews(exams):
    """Manual 5.3: a VET finding followed by a clear cardiology review within 120 days is read as clear."""
    exams = exams.copy()
    review = exams.loc[(exams.examiner == "CARD") & (exams.result == "C"), ["dog_id", "exam_date"]]
    m = exams[(exams.examiner == "VET") & (exams.result == "A")].merge(
        review.rename(columns={"exam_date": "review"}), on="dog_id")
    gap = (m.review - m.exam_date).dt.days
    exams.loc[exams.exam_id.isin(m.exam_id[gap.between(0, REVIEW_DAYS)]), "result"] = "C"
    return exams


def one_row_per_dog(dogs, exams, status):
    """Last clear examination, first standing affected one, enrollment and end of follow-up, as ages."""
    alive = status.status_date[status.status == "A"]
    if alive.empty or alive.nunique() != 1:
        raise Stop("status.csv: the dogs marked A (confirmed alive) should all carry one date, "
                   "the date of the extract.")
    extract = alive.iloc[0]
    exams = settle_reviews(exams)
    d = dogs.merge(status, on="dog_id").set_index("dog_id").sort_index()

    def age(when):
        return (when - d.date_of_birth).dt.days / YEAR

    d["last_clear"] = exams[exams.result == "C"].groupby("dog_id").exam_date.max()
    d["first_aff"] = exams[exams.result == "A"].groupby("dog_id").exam_date.min()
    last_exam = exams.groupby("dog_id").exam_date.max().reindex(d.index)
    first = exams.merge(dogs[["dog_id", "enroll_date"]], on="dog_id")
    d["form_lodged"] = d.index.isin(first.dog_id[first.exam_date == first.enroll_date])
    for what, bad in [
        ("dogs with a date after the date of the extract", (d.status_date > extract) | (last_exam > extract)),
        ("dogs enrolled before twelve months of age", (d.enroll_date - d.date_of_birth).dt.days < 365),
        ("dogs whose status date is before enrollment", d.status_date < d.enroll_date),
        ("dogs examined after death or after contact was lost", last_exam > d.status_date),
        ("dogs examined before birth", exams.groupby("dog_id").exam_date.min().reindex(d.index) < d.date_of_birth),
        ("dogs found clear on or after a standing affected result (Manual 5.4)", d.last_clear >= d.first_aff),
    ]:
        if np.any(bad):
            raise Stop(f"{int(np.sum(bad))} {what}: {some(d.index[np.asarray(bad)])}. "
                       "Ask the Registrar to correct the extract.")
    d["sx"] = d.sex.str[0]
    d["enroll_age"], d["end_age"] = age(d.enroll_date), age(d.status_date)
    d["clear_age"], d["aff_age"] = age(d.last_clear), age(d.first_aff)
    d["affected"], d["dead"] = d.first_aff.notna(), d.status == "D"
    d["extract_age"] = (extract - d.date_of_birth).dt.days / YEAR
    return d, extract


def for_estimation(d):
    """Route B dogs whose enrollment result has been lodged.

    A dog already affected by its first birthday is outside the question (PR-07 2.1).
    """
    return d[(d.route == "B") & d.form_lodged & ~(d.aff_age <= START)]


# ---------------------------------------------------------------- the model

def spline(x, knots):
    """Natural cubic spline basis: 1, x and len(knots) - 2 curved terms; straight beyond the end knots."""
    k = np.asarray(knots, float)
    cols = [np.ones_like(x), x]

    def piece(j):
        return (np.maximum(x - k[j], 0) ** 3 - np.maximum(x - k[-1], 0) ** 3) / (k[-1] - k[j])

    for j in range(len(k) - 2):
        cols.append((piece(j) - piece(len(k) - 2)) / (k[-1] - k[0]) ** 2)
    return np.stack(cols, -1)


def onset_basis(age):
    return spline(np.log(age), np.log(ONSET_KNOTS))


def death_basis(age):
    return spline((age - 7) / 5, (np.array(DEATH_KNOTS) - 7) / 5)


class OneSex:
    """Rates for one sex on a fine grid of ages, and the probabilities built from them."""
    STEP = 0.02
    GRID = np.arange(START, 30 + STEP, STEP)
    X, W = np.polynomial.legendre.leggauss(32)
    P1, P2 = len(ONSET_KNOTS), len(DEATH_KNOTS)
    B1, B2 = onset_basis(GRID), death_basis(GRID)

    @classmethod
    def at(cls, a):
        z = (np.asarray(a) - START) / cls.STEP
        i = np.minimum(z.astype(int), len(cls.GRID) - 2)
        return i, z - i

    @staticmethod
    def read(table, pos):
        i, w = pos
        if table.ndim == 2:
            w = w[..., None]
        return table[i] * (1 - w) + table[i + 1] * w

    @classmethod
    def cum(cls, y):
        c = np.zeros_like(y)
        c[1:] = np.cumsum((y[1:] + y[:-1]) / 2 * cls.STEP, 0)
        return c

    @classmethod
    def rates(cls, b1, b2):
        h1, h2 = np.exp(cls.B1 @ b1), np.exp(cls.B2 @ b2)
        return dict(h1=h1, h2=h2, A1=cls.cum(h1), A2=cls.cum(h2),
                    D1=cls.cum(h1[:, None] * cls.B1), D2=cls.cum(h2[:, None] * cls.B2))

    @classmethod
    def design(cls, lo, hi, end, dead, may_be_clear):
        """Histories: onset between lo and hi (or none, where may_be_clear) and state at age 'end'."""
        u = (lo + hi)[:, None] / 2 + (hi - lo)[:, None] / 2 * cls.X
        return dict(w=(hi - lo)[:, None] / 2 * cls.W, since=np.maximum(end[:, None] - u, 1e-9),
                    u=cls.at(u), end=cls.at(end), x=(u - 7) / 5, B1=onset_basis(u), B2=death_basis(end),
                    dead=dead, clear=may_be_clear.astype(float))

    @classmethod
    def prob(cls, q, r, b1, b2, phi, grad=True):
        """Probability (density, for a death) of each record; its gradient; the part with no onset."""
        read = cls.read
        A1e, A2e, h2e = read(r["A1"], q["end"]), read(r["A2"], q["end"]), np.exp(q["B2"] @ b2)
        dead = q["dead"][:, None]
        none = q["clear"] * np.exp(-A1e - A2e) * np.where(q["dead"], h2e, 1)
        k = np.exp(phi[1])
        z = np.log(q["since"]) - phi[0]
        L = np.exp(k * z + phi[2] * q["x"])                                # cumulative extra rate
        lam = np.exp(phi[1] - phi[0] + (k - 1) * z + phi[2] * q["x"])      # extra rate
        base = q["w"] * np.exp(q["B1"] @ b1 - read(r["A1"], q["u"]) - A2e[:, None] - L)
        Q = base * np.where(dead, h2e[:, None] + lam, 1)
        total = none + Q.sum(1)
        if not grad:
            return total, None, none
        g1 = -none[:, None] * read(r["D1"], q["end"]) + np.einsum("ik,ikj->ij", Q, q["B1"] - read(r["D1"], q["u"]))
        g2 = -total[:, None] * read(r["D2"], q["end"]) + np.where(
            q["dead"], none + (base * h2e[:, None]).sum(1), 0)[:, None] * q["B2"]
        g3 = np.stack([(Q * k * L).sum(1) + np.where(dead, -k * base * lam, 0).sum(1),
                       (-Q * L * k * z).sum(1) + np.where(dead, base * lam * (1 + k * z), 0).sum(1),
                       (-Q * L * q["x"]).sum(1) + np.where(dead, base * lam * q["x"], 0).sum(1)], -1)
        return total, np.hstack([g1, g2, g3]), none


class Model:
    """Both sexes together.  Parameters: for F then M, onset and death splines; then the shared extra
    rate of death after onset (log scale, log shape, effect of age at onset)."""
    SEXES = "FM"

    def __init__(self, d):
        p = OneSex.P1 + OneSex.P2
        self.n_par, self.n = 2 * p + 3, len(d)
        self.kennels, self.kennel = np.unique(d.breeder_no.values, return_inverse=True)
        self.sx, self.q, self.col = [], [], []
        for s, sex in enumerate(self.SEXES):
            i = np.flatnonzero(d.sx.values == sex)
            if len(i) == 0:
                raise Stop("there are no dogs of one sex.")
            q = d.iloc[i]
            end, aff = np.maximum(q.end_age.values, START), q.affected.values
            lo = np.maximum(q.clear_age.fillna(START).values, START)
            hi = np.where(aff, q.aff_age.values, end)
            v = np.maximum(q.enroll_age.values, START)
            self.sx.append(i)
            self.q.append((OneSex.design(lo, hi, end, q.dead.values, ~aff),
                           OneSex.design(np.full(len(i), START), v, v, np.zeros(len(i), bool), np.ones(len(i), bool))))
            self.col.append(np.r_[np.arange(s * p, (s + 1) * p), 2 * p + np.arange(3)])

    @staticmethod
    def split(th, s):
        p1, p = OneSex.P1, OneSex.P1 + OneSex.P2
        return th[s * p:s * p + p1], th[s * p + p1:(s + 1) * p], th[-3:]

    def loglik(self, th, grad=True):
        """Log-likelihood of each dog and its gradient."""
        l, U = np.empty(self.n), np.zeros((self.n, self.n_par)) if grad else None
        for s, (i, (rec, ent)) in enumerate(zip(self.sx, self.q)):
            par = self.split(th, s)
            r = OneSex.rates(*par[:2])
            a, ga, _ = OneSex.prob(rec, r, *par, grad)
            b, gb, _ = OneSex.prob(ent, r, *par, grad)
            l[i] = np.log(a) - np.log(b)
            if grad:
                U[np.ix_(i, self.col[s])] = ga / a[:, None] - gb / b[:, None]
        return l, U

    def information(self, th):
        """Minus the second derivatives of the log-likelihood, kennel by kennel."""
        K, n = len(self.kennels), self.n_par
        H = np.zeros((K, n, n))
        for j in range(n):
            e = np.zeros(n)
            e[j] = 1e-4
            D = -(self.loglik(th + e)[1] - self.loglik(th - e)[1]) / 2e-4
            for m in range(n):
                H[:, j, m] = np.bincount(self.kennel, D[:, m], K)
        return (H + H.transpose(0, 2, 1)) / 2

    def start(self, shift=0.0):
        one = np.r_[-7 + shift, 2.2, np.zeros(OneSex.P1 - 2), -3 - shift, 1, np.zeros(OneSex.P2 - 2)]
        return np.r_[one, one, 1.0 + shift / 2, 0.2, 0.0]

    def maximise(self, th, keep=slice(None)):
        """Climb with the scores' outer product (damped), then finish with Newton's method."""
        def value(x):
            l, U = self.loglik(x)
            return l[keep].sum(), U[keep]

        with np.errstate(all="ignore"):
            l, U = value(th)
            damp = 0.01
            for _ in range(300):
                G = U.T @ U
                step = np.linalg.solve(G + damp * np.diag(np.diag(G) + 1e-9), U.sum(0))
                l2, U2 = value(th + step)
                if np.isfinite(U2).all() and l2 > l:
                    gain = l2 - l
                    th, l, U, damp = th + step, l2, U2, max(damp / 5, 1e-6)
                    if gain < 1e-4:
                        break
                else:
                    damp *= 5
                    if damp > 1e12:
                        break
            for _ in range(10):
                Hk, g = self.information(th), value(th)[1].sum(0)
                H = Hk[np.unique(self.kennel[keep])].sum(0)
                if not (np.isfinite(H).all() and np.isfinite(g).all()) or np.linalg.eigvalsh(H)[0] <= 0:
                    raise Stop("the calculation did not settle: no clear maximum of the likelihood.")
                step = np.linalg.solve(H, g)
                if g @ step < 1e-8:
                    return th, Hk
                th = th + step
        raise Stop("the calculation did not settle: the last steps were still moving.")

    def without(self, k):
        """The estimates with kennel k left out."""
        inv, keep, th = np.linalg.inv(self.Hk.sum(0) - self.Hk[k]), self.kennel != k, self.th
        with np.errstate(all="ignore"):
            for _ in range(15):                              # short cut: usually settles in three or four steps
                g = self.loglik(th)[1][keep].sum(0)
                step = inv @ g
                if not np.isfinite(step).all():
                    break
                if abs(g @ step) < 1e-5:
                    return th
                th = th + step
        return self.maximise(self.th, keep)[0]               # otherwise the full calculation

    def fit(self, starts=(0.0, 0.7)):
        """Maximise from two starting points, which must agree."""
        fits = [self.maximise(self.start(s)) for s in starts]
        lls = [self.loglik(th, False)[0].sum() for th, _ in fits]
        if max(lls) - min(lls) > 1e-3:
            raise Stop("the calculation did not settle: two starting points gave different answers.")
        self.th, self.Hk = fits[0]
        return self

    def percentages(self, th, drop=None):
        """Chance of onset by each age in AGES for F, M and all dogs, as a 3 x 5 array."""
        F, weight = [], []
        for s, (i, (_, ent)) in enumerate(zip(self.sx, self.q)):
            par = self.split(th, s)
            r = OneSex.rates(*par[:2])
            F.append(np.interp(AGES, OneSex.GRID, OneSex.cum(r["h1"] * np.exp(-r["A1"] - r["A2"]))))
            # each enrolled dog stands for 1 / (chance of living to its enrollment) first birthdays
            w = 1 / OneSex.prob(ent, r, *par, False)[0]
            weight.append(w[self.kennel[i] != drop].sum())
        share = weight[1] / sum(weight)
        return np.stack([F[0], F[1], (1 - share) * F[0] + share * F[1]])

    def limits(self):
        """Percentages with 95 percent limits from leaving out one kennel at a time."""
        def logit(p):
            return np.log(p / (1 - p))

        K = len(self.kennels)
        if K < 10:
            raise Stop(f"there are only {K} kennels, too few for the limits.")
        left = np.array([logit(self.percentages(self.without(k), k)) for k in range(K)])
        est = self.percentages(self.th)
        d2 = (left - logit(est)) ** 2
        se = np.sqrt((K - 1) / K * d2.sum(0))
        # A few large kennels carry most of the weight, so t has fewer degrees of freedom than
        # K - 1: Satterthwaite's formula with each kennel weighted by its size, about 12 for our sizes.
        size = np.bincount(self.kennel).astype(float)
        df = (size ** 2).sum() ** 2 / (size ** 4).sum()
        half = student_t.ppf(0.975, df) * se
        lo, hi = (1 / (1 + np.exp(-(logit(est) + s * half))) for s in (-1, 1))
        if not np.isfinite([lo, hi]).all():
            raise Stop("the calculation did not settle: the limits could not be worked out.")
        self.se, self.left = se, left
        return est, lo, hi

    def prob_dcm_now(self, sex, clear_age, now_age):
        """Chance that a dog clear at clear_age and alive at now_age has DCM at now_age."""
        out = np.empty(len(sex))
        for s, sx in enumerate(self.SEXES):
            i = np.flatnonzero(np.asarray(sex) == sx)
            lo, now = np.maximum(np.asarray(clear_age, float)[i], START), np.asarray(now_age, float)[i]
            q = OneSex.design(lo, np.maximum(now, lo), np.maximum(now, lo), np.zeros(len(i), bool), np.ones(len(i), bool))
            par = self.split(self.th, s)

… (the rest is in the original file)
```

## recall\_list.csv

[Open the file](output/recall_list.csv) · CSV table, 2 KB

| rank | dog\_id | breeder\_no | sex | age\_years | last\_clear\_exam | prob |
|---|---|---|---|---|---|---|
| 1 | DP-06817 | K344 | MN | 9.9 | 2021-12-06 | 0.441 |
| 2 | DP-06304 | K116 | M | 9.5 | 2021-01-30 | 0.438 |
| 3 | DP-04527 | K313 | M | 9.3 | 2019-09-19 | 0.438 |
| 4 | DP-04961 | K176 | M | 9.9 | 2022-03-28 | 0.433 |
| 5 | DP-04760 | K375 | M | 9.2 | 2021-04-03 | 0.420 |
| 6 | DP-04817 | K516 | M | 8.8 | 2018-11-03 | 0.413 |
| 7 | DP-04405 | K375 | MN | 9.2 | 2021-12-16 | 0.411 |
| 8 | DP-05578 | K232 | M | 8.8 | 2020-01-19 | 0.405 |
| 9 | DP-05356 | K116 | MN | 8.7 | 2019-09-15 | 0.404 |
| 10 | DP-05921 | K232 | M | 8.8 | 2020-07-05 | 0.402 |
| 11 | DP-05298 | K107 | MN | 8.6 | 2019-08-09 | 0.396 |
| 12 | DP-06548 | K578 | MN | 8.8 | 2021-06-15 | 0.394 |
| 13 | DP-06149 | K227 | M | 9.1 | 2022-10-21 | 0.382 |
| 14 | DP-06257 | K493 | MN | 8.5 | 2021-01-12 | 0.379 |
| 15 | DP-04980 | K313 | M | 8.3 | 2019-02-21 | 0.378 |
| 16 | DP-04932 | K375 | MN | 8.9 | 2022-08-26 | 0.377 |
| 17 | DP-05197 | K160 | MN | 8.3 | 2019-05-30 | 0.376 |
| 18 | DP-05477 | K232 | M | 8.8 | 2022-08-01 | 0.374 |
| 19 | DP-05074 | K345 | M | 8.2 | 2019-03-18 | 0.372 |
| 20 | DP-06283 | K673 | M | 8.8 | 2022-10-24 | 0.367 |
| 21 | DP-07324 | K371 | MN | 8.5 | 2022-10-31 | 0.355 |
| 22 | DP-05816 | K673 | M | 8.1 | 2021-05-26 | 0.351 |
| 23 | DP-04423 | K260 | M | 9.2 | 2023-08-15 | 0.349 |
| 24 | DP-05711 | K597 | MN | 8.1 | 2021-11-25 | 0.349 |
| 25 | DP-04986 | K493 | MN | 8.8 | 2023-06-26 | 0.342 |
| 26 | DP-05848 | K516 | M | 8.3 | 2022-12-05 | 0.342 |
| 27 | DP-04192 | K275 | FS | 9.9 | 2019-07-01 | 0.341 |
| 28 | DP-07832 | K375 | MN | 9.2 | 2023-10-10 | 0.341 |
| 29 | DP-06704 | K106 | MN | 8.6 | 2023-05-01 | 0.340 |
| 30 | DP-05212 | K223 | MN | 8.3 | 2022-12-15 | 0.337 |
| 31 | DP-04282 | K427 | F | 9.7 | 2017-12-06 | 0.331 |
| 32 | DP-05406 | K673 | FS | 9.7 | 2019-10-14 | 0.331 |
| 33 | DP-04437 | K140 | FS | 9.6 | 2018-03-20 | 0.327 |
| 34 | DP-05606 | K263 | MN | 7.6 | 2020-02-12 | 0.321 |
| 35 | DP-05273 | K578 | M | 8.5 | 2023-09-18 | 0.318 |
| 36 | DP-06613 | K402 | M | 7.5 | 2021-07-21 | 0.309 |
| 37 | DP-04830 | K375 | M | 8.8 | 2024-02-01 | 0.309 |
| 38 | DP-04881 | K375 | F | 9.2 | 2020-04-14 | 0.305 |
| 39 | DP-07081 | K375 | MN | 8.2 | 2023-09-21 | 0.304 |
| 40 | DP-06994 | K140 | F | 9.6 | 2022-04-05 | 0.303 |
