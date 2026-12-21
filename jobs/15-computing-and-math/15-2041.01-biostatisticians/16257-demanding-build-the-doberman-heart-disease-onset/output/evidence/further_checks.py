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
