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
            total, _, none = OneSex.prob(q, OneSex.rates(*par[:2]), *par, False)
            out[i] = 1 - none / total
        return out


# ---------------------------------------------------------------- the two files

def onset_table(d, model):
    est, lo, hi = model.limits()
    rows = []
    for name, j in (("ALL", 2), ("M", 1), ("F", 0)):
        q = d if name == "ALL" else d[d.sx == name]
        for a, age in enumerate(AGES):
            n = int(((q.enroll_age <= age) & (q.clear_age >= age)).sum())
            ok = n >= MIN_CLEAR
            rows.append([name, age, *(f"{100 * x[j, a]:.1f}" if ok else "" for x in (est, lo, hi)),
                         n, "OK" if ok else "WITHHELD"])
    return pd.DataFrame(rows, columns=["group", "age", "pct", "lower", "upper", "known_clear", "flag"])


def recall_list(d, model):
    q = d[(d.status == "A") & (d.extract_age < RECALL_UNDER) & ~d.affected].copy()
    if len(q) < APPOINTMENTS:
        raise Stop(f"only {len(q)} dogs may be offered an appointment; {APPOINTMENTS} are needed.")
    q["p"] = model.prob_dcm_now(q.sx.values, q.clear_age.fillna(START).values, q.extract_age.values)
    q["id"] = q.index
    q = q.sort_values(["p", "id"], ascending=[False, True]).head(APPOINTMENTS)
    return pd.DataFrame(dict(rank=range(1, APPOINTMENTS + 1), dog_id=q.id.values, breeder_no=q.breeder_no.values,
                             sex=q.sex.values, age_years=[f"{a:.1f}" for a in q.extract_age],
                             last_clear_exam=q.last_clear.dt.strftime("%Y-%m-%d").fillna("").values,
                             prob=[f"{p:.3f}" for p in q.p]))


def main(argv):
    if len(argv) != 3:
        print(__doc__.split("The extract folder")[0].strip())
        return 2
    try:
        d, extract = one_row_per_dog(*read_extract(argv[1]))
        use = for_estimation(d)
        print(f"Extract of {extract:%d %B %Y}: {len(d)} dogs on file, {int(d.affected.sum())} found affected.")
        by_b = d.route == "B"
        left_out = [(int((~by_b).sum()), "of route C"),
                    (int((by_b & ~d.form_lodged).sum()), "whose enrollment result is not yet lodged"),
                    (int((by_b & d.form_lodged & (d.aff_age <= START)).sum()), "affected by the first birthday")]
        print(f"Calculation uses {len(use)} dogs ({int(use.affected.sum())} affected); left out: "
              + (", ".join(f"{n} {why}" for n, why in left_out if n) or "none") + ".")
        print("Calculating; this takes less than a minute ...", flush=True)
        model = Model(use).fit()
        table, recall = onset_table(d, model), recall_list(d, model)
        out = pathlib.Path(argv[2])
        out.mkdir(parents=True, exist_ok=True)
        done = []
        for name, f in (("onset_table.csv", table), ("recall_list.csv", recall)):
            f.to_csv(out / (name + ".part"), index=False, lineterminator="\n")
            done.append(name)
        for name in done:                                    # both or neither
            os.replace(out / (name + ".part"), out / name)
    except Stop as err:
        print(f"\nSTOPPED: {err}\nNo table or list has been written.", file=sys.stderr)
        return 1
    except Exception as err:
        print(f"\nSTOPPED: unexpected fault ({type(err).__name__}: {err}).\nNo table or list has been written.",
              file=sys.stderr)
        return 1
    print(table.to_string(index=False))
    print(f"Written: {out / 'onset_table.csv'} and {out / 'recall_list.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
