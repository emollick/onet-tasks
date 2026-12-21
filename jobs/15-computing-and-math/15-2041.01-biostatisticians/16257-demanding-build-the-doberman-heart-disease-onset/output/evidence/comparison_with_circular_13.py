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
