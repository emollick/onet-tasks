#!/usr/bin/env python3
"""
Analysis code for manuscript JWIL-2026-0417 (revision)
"Who Picks First: Self-Scheduling, Seniority, and Control over Time in Hospital Work"

Reproduces every estimate in the article (Tables 1-3, Figure 1, text) and every
estimate in the response memo. Each block of output is labelled with the place
where its numbers appear.

HOW TO RUN
    python 4_analysis_code.py --data DIR --out DIR
    Python 3.10+, numpy, pandas, scipy, matplotlib, openpyxl. About one minute.

INPUT (person-level; held by the health system, not deposited, see the data
availability statement)
    panel_survey*.csv   one row per wave 1 respondent
    hr_extract*.xlsx    sheets Roster and Actions
    unit_file*.xlsx     sheet Units, header on row 3, 24 units

OUTPUT
    results.txt         all estimates
    figure1.png         Figure 1

CONFIDENTIALITY
    The data agreement bars release of any count of employees from 1 to 10, and
    of any percentage from which one could be worked out. pct() and n_ok()
    suppress such cells. Output never lists units. Descriptive percentages for
    separation are reported for two service groups, not three, for this reason.
"""
import argparse
import glob
import os
import numpy as np
import pandas as pd
from scipy import optimize, stats

SEED = 20260417
REPS = 9999
ADOPTED = pd.Timestamp("2024-06-02")          # first self-scheduled period begins
FIRST_GRID = ADOPTED - pd.Timedelta(days=35)  # first grid opens

# ------------------------------------------------------------------ utilities
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s)


def head(s):
    say("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


def n_ok(k):
    """Print a count unless it is between 1 and 10."""
    return "[suppressed]" if 0 < k <= 10 else f"{int(k):,}"


def pct(x):
    """Percentage of a 0/1 series; suppressed if either cell is 1 to 10."""
    k, n = x.sum(), x.count()
    if 0 < k <= 10 or 0 < n - k <= 10:
        return "[suppressed]"
    return f"{100 * k / n:.1f}%"


def msd(x):
    return f"{x.mean():.2f} ({x.std():.2f})"


def ptxt(p):
    return "<.001" if p < .001 else f"{p:.3f}".replace("0.", ".", 1)


# ------------------------------------------------------------------- the data
def load(data):
    one = lambda pat: sorted(glob.glob(os.path.join(data, pat)))[0]
    s = pd.read_csv(one("panel_survey*.csv"))
    hr = one("hr_extract*.xlsx")
    roster = pd.read_excel(hr, sheet_name="Roster")
    actions = pd.read_excel(hr, sheet_name="Actions")
    u = pd.read_excel(one("unit_file*.xlsx"), sheet_name="Units", header=2, nrows=24)
    u["selfsched"] = (u["self_scheduling"] == "Y").astype(int)
    assert s.study_id.is_unique and roster.study_id.is_unique and u.unit_id.is_unique

    d = s.merge(roster, on="study_id", validate="1:1", how="left")
    d = d.merge(u, on="unit_id", validate="m:1", how="left")
    assert len(d) == len(s) and d.hire_date.notna().all() and d.selfsched.notna().all()
    assert (d.unit_id == d.unit_id_apr2024).all()

    # Voluntary separation: codes V01-V04. Retirement (V05) is not counted.
    sep = actions[actions.action_code.str[0].isin(["V", "I"])]
    assert sep.study_id.is_unique
    sep = sep.set_index("study_id")
    d["sepcode"] = d.study_id.map(sep.action_code)
    d["sepdate"] = d.study_id.map(sep.effective_date)
    assert ((d.status_2025_05_02 == "Separated") == d.sepcode.notna()).all()
    assert not ((d.w2_complete == 1) & d.sepcode.notna()).any()
    d["volsep"] = d.sepcode.isin(["V01", "V02", "V03", "V04"]).astype(float)
    d["volsep_ret"] = d.sepcode.isin(["V01", "V02", "V03", "V04", "V05"]).astype(float)
    d["anysep"] = d.sepcode.notna().astype(float)

    # Intention to leave: 4 or 5 on a five-point item
    d["leave1"] = (d.intent_w1 >= 4).astype(float)
    d["leave2"] = np.where(d.intent_w2.isna(), np.nan, (d.intent_w2 >= 4) * 1.0)
    # Left, or still here and intends to leave (missing: other exits, nonresponse)
    d["leftorintends"] = np.where(d.volsep == 1, 1.0, d.leave2)

    d["nonwhite"] = (d.race_eth != "White").astype(float)
    for nm, lab in [("rn", "RN"), ("aide", "CNA/LPN"), ("support", "Support"),
                    ("tech", "Tech/Therapist")]:
        d[nm] = (d.job_class == lab).astype(float)
    d["night"] = (d["shift"] == "Night").astype(float)
    d["years"] = (ADOPTED - d.hire_date).dt.days / 365.25
    d["junior"] = (d.years < 3).astype(float)
    d["svc"] = np.select([d.years < 3, d.years < 10], [1, 2], 3)  # the grid's groups
    d["mid"], d["long"] = (d.svc == 2) * 1.0, (d.svc == 3) * 1.0
    d["junior_grid"] = ((FIRST_GRID - d.hire_date).dt.days / 365.25 < 3).astype(float)
    d["insample"] = d.leave2.notna().astype(float)
    d["selfsched"] = d.selfsched.astype(float)
    return d, u


X = ["leave1", "age", "female", "nonwhite", "child_u18", "rn", "support", "tech",
     "night", "years"]
LABEL = {"selfsched": "Self-scheduling", "leave1": "Intends to leave, wave 1",
         "age": "Age (years)", "female": "Woman", "nonwhite": "Not White",
         "child_u18": "Child under 18 at home", "rn": "Registered nurse",
         "support": "Support staff", "tech": "Technician or therapist",
         "night": "Night shift", "years": "Years of service"}

# ------------------------------------------------------------------ estimators
expit = lambda z: 1 / (1 + np.exp(-z))


def design(df, terms):
    """Constant plus terms; 'a:b' is a product."""
    cols = [np.ones(len(df))]
    for t in terms:
        v = np.ones(len(df))
        for part in t.split(":"):
            v = v * df[part].to_numpy(float)
        cols.append(v)
    return np.column_stack(cols)


class Logit:
    """Maximum-likelihood logit. Cluster-robust (by unit) covariance with the
    usual small-sample factor; inference uses t with G - 1 df."""

    def __init__(self, df, y, terms, w=None):
        self.df, self.terms = df, terms
        M, yy = design(df, terms), df[y].to_numpy(float)
        w = np.ones(len(df)) if w is None else np.asarray(w, float)
        b = np.zeros(M.shape[1])
        for _ in range(100):
            p = expit(M @ b)
            H = (M * (w * p * (1 - p))[:, None]).T @ M
            step = np.linalg.solve(H, M.T @ (w * (yy - p)))
            b += step
            if np.abs(step).max() < 1e-11:
                break
        else:
            raise RuntimeError("no convergence")
        p = expit(M @ b)
        Hi = np.linalg.inv((M * (w * p * (1 - p))[:, None]).T @ M)
        g = df.unit_id.astype("category").cat.codes.to_numpy()
        G, N, K = g.max() + 1, len(df), M.shape[1]
        S = np.zeros((G, K))
        np.add.at(S, g, M * (w * (yy - p))[:, None])
        self.b, self.N, self.G = b, N, G
        self.V = Hi @ (S.T @ S) @ Hi * G / (G - 1) * (N - 1) / (N - K)
        self.Vconv = Hi
        self.q = stats.t.ppf(.975, G - 1)

    def odds(self, t, clustered=True):
        j = 1 + self.terms.index(t)
        if clustered:
            se, q = np.sqrt(self.V[j, j]), self.q
            p = 2 * stats.t.sf(abs(self.b[j] / se), self.G - 1)
        else:
            se, q = np.sqrt(self.Vconv[j, j]), stats.norm.ppf(.975)
            p = 2 * stats.norm.sf(abs(self.b[j] / se))
        b = self.b[j]
        return dict(b=b, or_=np.exp(b), lo=np.exp(b - q * se), hi=np.exp(b + q * se), p=p)

    def _pr(self, df, **setto):
        M = design(df.assign(**setto), self.terms)
        p = expit(M @ self.b)
        return p.mean(), (M * (p * (1 - p))[:, None]).mean(0)

    def _test(self, est, grad):
        se = np.sqrt(grad @ self.V @ grad)
        return dict(est=100 * est, lo=100 * (est - self.q * se), hi=100 * (est + self.q * se),
                    p=2 * stats.t.sf(abs(est / se), self.G - 1), grad=grad, raw=est)

    def diff(self, v="selfsched", among=None):
        """Average difference in predicted probability, v = 1 against v = 0,
        standardised over the observed covariates of the rows in `among`."""
        df = self.df if among is None else self.df[among]
        p1, g1 = self._pr(df, **{v: 1.0})
        p0, g0 = self._pr(df, **{v: 0.0})
        return dict(p1=100 * p1, p0=100 * p0, n=len(df), **self._test(p1 - p0, g1 - g0))

    def jobdiff(self, v):
        """Job class: class v against the reference class."""
        zero = dict(rn=0.0, support=0.0, tech=0.0)
        p1, g1 = self._pr(self.df, **{**zero, v: 1.0})
        p0, g0 = self._pr(self.df, **zero)
        return self._test(p1 - p0, g1 - g0)

    def slope(self, v):
        """Average marginal effect of one unit of a continuous covariate."""
        M = design(self.df, self.terms)
        p = expit(M @ self.b)
        j = 1 + self.terms.index(v)
        dens = p * (1 - p)
        g = self.b[j] * (M * (dens * (1 - 2 * p))[:, None]).mean(0)
        g[j] += dens.mean()
        return self._test(self.b[j] * dens.mean(), g)

    def gap(self, a, b):
        """Difference between two diff() results from this model."""
        return self._test(a["raw"] - b["raw"], a["grad"] - b["grad"])


def fit_split(df, y, by, w=None):
    """Interact self-scheduling with the 0/1 variable `by`."""
    extra = [] if by in X else [by]
    m = Logit(df, y, ["selfsched", f"selfsched:{by}"] + extra + X, w)
    one, zero = m.diff(among=df[by] == 1), m.diff(among=df[by] == 0)
    return m, one, zero, m.gap(one, zero)


def wild(df, y, terms, test, reps=REPS):
    """Wild cluster restricted bootstrap p value (Rademacher weights) for one
    coefficient of the linear probability model."""
    rng = np.random.default_rng(SEED)
    M, yy = design(df, terms), df[y].to_numpy(float)
    j = 1 + terms.index(test)
    g = df.unit_id.astype("category").cat.codes.to_numpy()
    G = g.max() + 1
    MMi = np.linalg.inv(M.T @ M)
    D = np.eye(G)[g]                                   # N x G cluster dummies
    a = M @ MMi[:, j]                                  # influence of each row on b_j

    def tstat(Y):                                      # Y: N x R
        B = MMi @ (M.T @ Y)
        E = Y - M @ B
        s = D.T @ (a[:, None] * E)
        return B[j] / np.sqrt((s ** 2).sum(0))
    t0 = tstat(yy[:, None])[0]
    R = np.delete(M, j, 1)
    fitted = R @ np.linalg.lstsq(R, yy, rcond=None)[0]
    e = yy - fitted
    W = rng.choice([-1.0, 1.0], size=(G, reps))
    hits, done = 0, 0
    for k in range(0, reps, 500):
        T = tstat(fitted[:, None] + e[:, None] * W[:, k:k + 500][g])
        hits += (np.abs(T) >= abs(t0)).sum()
        done += T.size
    return (hits + 1) / (done + 1)


def random_intercept(df, y, terms, nodes=40):
    """Logit with a normal random intercept for unit (Gauss-Hermite quadrature)."""
    M, yy = design(df, terms), df[y].to_numpy(float)
    sc = np.r_[1.0, [max(df_c.std(), 1e-9) for df_c in M[:, 1:].T]]
    Z = M / sc
    g = df.unit_id.astype("category").cat.codes.to_numpy()
    G = g.max() + 1
    z, wt = np.polynomial.hermite_e.hermegauss(nodes)
    lw = np.log(wt / np.sqrt(2 * np.pi))

    def nll(th):
        eta = (Z @ th[:-1])[:, None] + np.exp(th[-1]) * z
        ll = yy[:, None] * eta - np.logaddexp(0, eta)
        S = np.zeros((G, nodes))
        np.add.at(S, g, ll)
        S = S + lw
        m = S.max(1)
        return -(m + np.log(np.exp(S - m[:, None]).sum(1))).sum()
    b0 = Logit(df, y, terms).b * sc
    r = optimize.minimize(nll, np.r_[b0, -1.5], method="BFGS", options=dict(gtol=1e-4))
    th, k, h = r.x, len(r.x), 1e-4                     # numerical Hessian
    H, I = np.zeros((k, k)), np.eye(k) * h
    for i in range(k):
        for q in range(i, k):
            H[i, q] = H[q, i] = (nll(th + I[i] + I[q]) - nll(th + I[i] - I[q])
                                 - nll(th - I[i] + I[q]) + nll(th - I[i] - I[q])) / (4 * h * h)
    V = np.linalg.inv(H)
    j = 1 + terms.index("selfsched")
    b, se = th[j] / sc[j], np.sqrt(V[j, j]) / sc[j]
    return dict(or_=np.exp(b), lo=np.exp(b - 1.96 * se), hi=np.exp(b + 1.96 * se),
                p=2 * stats.norm.sf(abs(b / se)), sd=np.exp(th[-1]))


def ols(df, y, terms):
    """Linear model, cluster-robust by unit. Returns estimate for each term."""
    M, yy = design(df, terms), df[y].to_numpy(float)
    MMi = np.linalg.inv(M.T @ M)
    b = MMi @ M.T @ yy
    g = df.unit_id.astype("category").cat.codes.to_numpy()
    G, N, K = g.max() + 1, len(df), M.shape[1]
    S = np.zeros((G, K))
    np.add.at(S, g, M * (yy - M @ b)[:, None])
    V = MMi @ (S.T @ S) @ MMi * G / (G - 1) * (N - 1) / (N - K)
    q, out = stats.t.ppf(.975, G - 1), {}
    for j, t in enumerate(terms, 1):
        se = np.sqrt(V[j, j])
        out[t] = dict(est=b[j], lo=b[j] - q * se, hi=b[j] + q * se,
                      p=2 * stats.t.sf(abs(b[j] / se), G - 1))
    return out


def f_diff(r, levels=True):
    """levels=False prints the difference only. It is used where a level, set
    beside the main estimate, would let a small count be worked out."""
    s = f"{r['est']:+.1f} points [{r['lo']:.1f}, {r['hi']:.1f}], p {ptxt(r['p'])}"
    return (f"{r['p1']:.1f} vs {r['p0']:.1f}; " if levels and "p1" in r else "") + s


def f_or(r):
    return f"OR {r['or_']:.2f} [{r['lo']:.2f}, {r['hi']:.2f}], p {ptxt(r['p'])}"


# ------------------------------------------------------------------- analysis
def main(data, out):
    d, u = load(data)
    A = d[d.insample == 1].copy()                     # wave 2 analytic sample
    C = d[d.leftorintends.notna()].copy()             # left, or answered wave 2
    ss, rot = d.selfsched == 1, d.selfsched == 0
    base = ["selfsched"] + X
    R = {}                                            # every estimate, by name

    head("SAMPLE FLOW (Data and Methods; memo 1.3)")
    say("Invited at wave 1:", n_ok(u.headcount_apr2024.sum()))
    say("Wave 1 respondents:", n_ok(len(d)), f"({100 * len(d) / u.headcount_apr2024.sum():.1f}%)")
    say("  in self-scheduling units", n_ok(ss.sum()), " rotating", n_ok(rot.sum()))
    say("Left voluntarily by the close of wave 2:", n_ok(d.volsep.sum()))
    say("Discharged, abandoned job, or retired:", n_ok((d.anysep - d.volsep).sum()))
    say("Employed or on leave, no wave 2 survey:", n_ok(((d.anysep == 0) & (d.w2_complete == 0)).sum()))
    say("Returned wave 2:", n_ok(d.w2_complete.sum()), " of whom skipped the intention item:",
        n_ok(((d.w2_complete == 1) & d.leave2.isna()).sum()))
    say("Wave 2 analytic sample:", n_ok(len(A)), " self-scheduling", n_ok((A.selfsched == 1).sum()),
        " rotating", n_ok((A.selfsched == 0).sum()))
    say("Not in analytic sample:", n_ok(len(d) - len(A)), f"({100 * (1 - len(A) / len(d)):.1f}%)")
    for lab, m in [("under 3 years", d.junior == 1), ("3 or more years", d.junior == 0)]:
        say(f"In analytic sample, {lab}: self-scheduling {pct(d.insample[m & ss])}, rotating {pct(d.insample[m & rot])}")
    say("Left or answered at wave 2 (combined outcome):", n_ok(len(C)))
    say("Left before self-scheduling began:", n_ok(((d.volsep == 1) & (d.sepdate < ADOPTED)).sum()))

    head("UNITS (Setting)")
    for lab, g in u.groupby("selfsched"):
        say(f"selfsched={lab}: units {len(g)}; mean vacancy {100 * g.vacancy_rate_apr2024.mean():.1f}%; "
            f"prior-year voluntary turnover {100 * g.vol_resignations_prior_12mo.sum() / g.headcount_apr2024.sum():.1f}%")
    a, b = u[u.selfsched == 1].vacancy_rate_apr2024, u[u.selfsched == 0].vacancy_rate_apr2024
    say("Every adopting unit had lower vacancy than every comparison unit:", a.max() < b.min())

    head("TABLE 1. Wave 1 characteristics")
    groups = {"Self-scheduling": ss, "Rotating": rot, "In wave 2 sample": d.insample == 1,
              "Not in sample": d.insample == 0}
    rows = [("Intends to leave", "leave1", "p"), ("Schedule control", "schedctl_w1", "m"),
            ("Age", "age", "m"), ("Women", "female", "p"), ("Not White", "nonwhite", "p"),
            ("Child under 18 at home", "child_u18", "p"), ("Years of service", "years", "m"),
            ("Under 3 years of service", "junior", "p"), ("Registered nurse", "rn", "p"),
            ("Nursing assistant or practical nurse", "aide", "p"),
            ("Technician or therapist", "tech", "p"), ("Support staff", "support", "p"),
            ("Night shift", "night", "p")]
    T1 = []
    for lab, v, kind in rows:
        cells = [pct(d[v][m]) if kind == "p" else msd(d[v][m]) for m in groups.values()]
        p = stats.ttest_ind(d[v][d.insample == 1], d[v][d.insample == 0], equal_var=False).pvalue
        T1.append([lab] + cells + [ptxt(p)])
        say(f"{lab:38s}" + "".join(f"{c:>16s}" for c in cells) + f"   p(in vs out) {ptxt(p)}")
    T1.append(["N"] + [n_ok(m.sum()) for m in groups.values()] + [""])
    say(f"{'N':38s}" + "".join(f"{c:>16s}" for c in T1[-1][1:5]))
    R["T1"] = T1

    head("OBSERVED OUTCOMES (Results)")
    for lab, v, D in [("Left voluntarily", "volsep", d), ("Intends to leave, wave 2", "leave2", A),
                      ("Left or intends to", "leftorintends", C)]:
        for sub, m in [("all", D.junior >= 0), ("under 3 years", D.junior == 1), ("3 or more years", D.junior == 0)]:
            say(f"{lab:26s}{sub:18s} self-scheduling {pct(D[v][m & (D.selfsched == 1)])}  "
                f"rotating {pct(D[v][m & (D.selfsched == 0)])}")

    head("TABLE 2. Average differences in predicted probability, percentage points")
    models = {"left": Logit(d, "volsep", base), "intends": Logit(A, "leave2", base),
              "combined": Logit(C, "leftorintends", base)}
    R["T2"] = {}
    for nm, m in models.items():
        say(f"\n  {nm}  N = {m.N:,}")
        for v in base:
            r = m.slope(v) if v in ("age", "years") else m.jobdiff(v) if v in ("rn", "support", "tech") else m.diff(v)
            R["T2"][nm, v] = r
            say(f"  {LABEL[v]:28s}", f_diff(r))
        R["OR", nm] = m.odds("selfsched")
        say("  Self-scheduling,", f_or(R["OR", nm]))

    head("TABLE 3. By length of service")
    R["T3"] = {}
    for nm, D, y in [("left", d, "volsep"), ("intends", A, "leave2"), ("combined", C, "leftorintends")]:
        m, jr, sr, gap = fit_split(D, y, "junior")
        R["T3"][nm] = (jr, sr, gap)
        say(f"{nm:10s} under 3 years  ", f_diff(jr), f" n {jr['n']:,}")
        say(f"{'':10s} 3 or more      ", f_diff(sr), f" n {sr['n']:,}")
        say(f"{'':10s} difference     ", f_diff(gap), "; logit interaction p", ptxt(m.odds("selfsched:junior")["p"]))

    head("FIGURE 1 and text. Schedule control by the grid's three service groups (N = 931)")
    names = {1: "Under 3 years", 2: "3 to 9 years", 3: "10 or more years"}
    fig = {}
    for k in names:
        for s in (1, 0):
            q = A[(A.svc == k) & (A.selfsched == s)]
            for wv in (1, 2):
                x = q[f"schedctl_w{wv}"]
                fig[k, s, wv] = (x.mean(), 1.96 * x.std() / np.sqrt(len(x)))
            say(f"{names[k]:18s} selfsched={s}  n {n_ok(len(q))}  wave 1 {q.schedctl_w1.mean():.2f}  wave 2 {q.schedctl_w2.mean():.2f}")
    ctl = ols(A, "schedctl_w2", ["selfsched", "schedctl_w1"] + X)
    R["ctl"] = ctl["selfsched"]
    Z = ["schedctl_w1", "mid", "long"] + X
    dummies = A.assign(s1=A.selfsched * A.junior, s2=A.selfsched * A.mid, s3=A.selfsched * A.long)
    byg = ols(dummies, "schedctl_w2", ["s1", "s2", "s3"] + Z)
    R["ctlg"] = [byg[k] for k in ("s1", "s2", "s3")]
    fmt = lambda r: f"{r['est']:+.2f} [{r['lo']:.2f}, {r['hi']:.2f}], p {ptxt(r['p'])}"
    say("Adjusted difference at wave 2, all:", fmt(R["ctl"]))
    for nm, r in zip(names.values(), R["ctlg"]):
        say(f"  {nm}:", fmt(r))
    trend = ols(dummies, "schedctl_w2", ["selfsched", "s2", "s3"] + Z)
    R["ctl23"] = trend["s2"], trend["s3"]
    say("  3 to 9 minus under 3:", fmt(trend["s2"]), "; 10 or more minus under 3:", fmt(trend["s3"]))
    draw(fig, names, os.path.join(out, "figure1.png"))

    head("GENDER AND RACE (Results; memo 2.2, 2.6)")
    for by, l1, l0 in [("female", "women", "men"), ("nonwhite", "not White", "White")]:
        for nm, D, y in [("left", d, "volsep"), ("intends", A, "leave2")]:
            m, one, zero, gap = fit_split(D, y, by)
            R[by, nm] = (one, zero, gap)
            say(f"{nm:8s} {l1:10s}", f_diff(one), f" n {one['n']:,}")
            say(f"{'':8s} {l0:10s}", f_diff(zero), f" n {zero['n']:,}")
            say(f"{'':8s} difference", f_diff(gap))

    head("ROBUSTNESS (Results; memo Tables M1 and M2)")
    say("Wild cluster bootstrap p values, linear probability models,", REPS, "draws")
    R["wild"] = {}
    for nm, D, y in [("left", d, "volsep"), ("intends", A, "leave2"), ("combined", C, "leftorintends")]:
        R["wild"][nm] = wild(D, y, base, "selfsched"), wild(D, y, ["selfsched", "selfsched:junior", "junior"] + X, "selfsched:junior")
        say(f"  {nm:10s} self-scheduling p {ptxt(R['wild'][nm][0])};  by service p {ptxt(R['wild'][nm][1])}")
    say("Random intercept for unit:")
    for nm, D, y in [("left", d, "volsep"), ("intends", A, "leave2")]:
        R["ri", nm] = random_intercept(D, y, base)
        say(f"  {nm:10s}", f_or(R["ri", nm]), f" SD of unit intercepts {R['ri', nm]['sd']:.2f}")

    say("\nVoluntary separation, other specifications:")
    after = d[~(d.sepdate < ADOPTED)].copy()          # still employed on June 2, 2024
    R["after"] = Logit(after, "volsep", base).diff()
    R["afterT3"] = fit_split(after, "volsep", "junior")[1:]
    R["ret"] = Logit(d, "volsep_ret", base).diff()
    R["any"] = Logit(d, "anysep", base).diff()
    R["prior"] = Logit(d, "volsep", base + ["vol_turnover_prior_12mo"]).diff()
    R["vac"] = Logit(d, "volsep", base + ["vacancy_rate_apr2024"]).diff()
    R["grid"] = fit_split(d, "volsep", "junior_grid")[1:]
    for k, lab in [("after", f"employed when self-scheduling began (N = {len(after):,})"),
                   ("ret", "retirements counted"), ("any", "every separation counted"),
                   ("prior", "unit prior-year turnover added"), ("vac", "unit vacancy rate added")]:
        say(f"  {lab}:", f_diff(R[k], False))
    say("  employed when it began, under 3 years:", f_diff(R["afterT3"][0], False), " 3 or more:", f_diff(R["afterT3"][1], False))
    say("  service figured to first grid, under 3 years:", f_diff(R["grid"][0], False), " 3 or more:", f_diff(R["grid"][1], False))

    say("\nIntention to leave among those still present, other specifications:")
    m0 = models["intends"]
    R["conv"] = m0.odds("selfsched", clustered=False)
    say("  as submitted, conventional standard errors:", f_or(R["conv"]))
    say("  clustered by unit:", f_or(m0.odds("selfsched")))
    # Inverse probability of being in the wave 2 sample, stabilised by group
    part = Logit(d, "insample", base + ["schedctl_w1", "junior", "selfsched:leave1", "selfsched:junior", "selfsched:years"])
    ph = expit(design(d, part.terms) @ part.b)
    w = (d.groupby("selfsched").insample.transform("mean") / ph)[d.insample == 1]
    R["ipw"] = Logit(A, "leave2", base, w).diff()
    R["ipwOR"] = Logit(A, "leave2", base, w).odds("selfsched")
    say("  inverse probability weights:", f_diff(R["ipw"]), f_or(R["ipwOR"]), f" weights {w.min():.2f} to {w.max():.2f}")
    for c in (3, 5):
        A[f"cut{c}"] = (A.intent_w2 >= c) * 1.0
        R["cut", c] = Logit(A, f"cut{c}", base).diff()
        say(f"  cut at {c}:", f_diff(R["cut", c]))
    R["lin"] = ols(A, "intent_w2", ["selfsched", "intent_w1"] + X[1:])["selfsched"]
    say("  five-point score, linear model:", fmt(R["lin"]))
    R["ctladd"] = Logit(A, "leave2", base + ["schedctl_w2"]).diff()
    R["post"] = Logit(A, "leave2", base + ["schedctl_w2", "jobsat_w2", "burnout_w2"]).diff()
    say("  wave 2 schedule control added:", f_diff(R["ctladd"]))
    say("  wave 2 control, satisfaction, burnout added:", f_diff(R["post"]))

    with open(os.path.join(out, "results.txt"), "w") as fh:
        fh.write("\n".join(LOG) + "\n")
    return R


def draw(fig, names, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 10,
                         "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"]})
    f, ax = plt.subplots(1, 3, figsize=(6.4, 2.9), sharey=True)
    for a, k in zip(ax, names):
        for s, c, mk, ls, lab in [(1, "black", "o", "-", "Self-scheduling"), (0, "0.5", "s", "--", "Rotating")]:
            y = [fig[k, s, wv][0] for wv in (1, 2)]
            e = [fig[k, s, wv][1] for wv in (1, 2)]
            off = .03 if s else -.03
            a.errorbar([1 + off, 2 + off], y, yerr=e, color=c, marker=mk, ls=ls, capsize=3, lw=1.5, ms=5, label=lab)
        a.set_title(names[k], fontsize=10)
        a.set_xticks([1, 2], ["Wave 1", "Wave 2"])
        a.set_xlim(.7, 2.3)
        a.set_ylim(2.4, 4.1)
        a.spines[["top", "right"]].set_visible(False)
    ax[0].set_ylabel("Schedule control (1 to 5)")
    ax[0].legend(frameon=False, fontsize=9, loc="upper left")
    f.tight_layout()
    f.savefig(path, dpi=300)
    plt.close(f)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Analysis for JWIL-2026-0417, revised")
    ap.add_argument("--data", default=".")
    ap.add_argument("--out", default=".")
    z = ap.parse_args()
    os.makedirs(z.out, exist_ok=True)
    main(z.data, z.out)
