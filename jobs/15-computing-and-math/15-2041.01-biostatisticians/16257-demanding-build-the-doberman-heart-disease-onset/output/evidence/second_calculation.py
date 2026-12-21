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
