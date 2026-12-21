# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## analysis/analysis.py

[Open the file](output/analysis/analysis.py) · Python code, 24 KB

```
"""
Station acquisition study: analysis for the RMQ revision.

HOW TO RERUN
    python analysis.py  <folder with the input files>  <folder for results>
    e.g.  python analysis.py ../../inputs .

Needs Python 3.10+, numpy, pandas, scipy, matplotlib, openpyxl.
Reads   stories_coded_final.csv, reliability_subsample.xlsx, station_info.xlsx
Writes  results.xlsx       every number in the paper, supplement and response
        figure1.png        Figure 1 in the paper
        (add a third argument, a path, to also save every number unrounded as JSON)

TEAM ONLY. This script and results.xlsx hold the key that links station letters
in the paper to station numbers (sheet "KEY_team_only") and the coders' initials.
Do not send either file to the journal or post it.

WHAT IT DOES
  0  integrity checks on the story file
  1  station-level outcomes: share of air time (preregistered primary) and of stories (secondary)
  2  main test: difference between groups in mean station change, t(10); plus Welch, exact
     permutation (all 792 ways to choose 5 of 12 stations), and leave-one-station-out
  3  logistic models: pooled (as submitted), random intercept (as Reviewer 2 asked),
     and random intercept + random period slope
  4  origin measure: on-air credit and transcript match separated
  5  coder assignment and coder-adjusted estimates
  6  reliability: first (independent) pass and the sheet revised after discussion
  7  topics in air time, news hole size, tables, figure
All tests are two-tailed. Random numbers are used only for the alpha bootstrap (seeded).
"""
import sys, json, itertools
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats, optimize
from scipy.special import expit
from numpy.polynomial.hermite_e import hermegauss

IN = Path(sys.argv[1] if len(sys.argv) > 1 else "../../inputs")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else ".")
OUT.mkdir(parents=True, exist_ok=True)
R, SHEETS = {}, {}

# ------------------------------------------------------------------ 0  load and check
d = pd.read_csv(IN / "stories_coded_final.csv", keep_default_na=False)
info = pd.read_excel(IN / "station_info.xlsx", sheet_name="stations")
ACQ = list(info.loc[info.sale_closed.notna(), "station"])
d["acq"] = d.station.isin(ACQ).astype(int)
d["post"] = (d.air_date.str[:4] == "2025").astype(int)
d["civ"] = (d.topic == "CIV").astype(int)
d["crm"] = (d.topic == "CRM").astype(int)
d["credit"] = (d.central_basis == "credit").astype(int)
d["match"] = (d.central_basis == "match").astype(int)
d["one"] = 1.0
d["sec"] = d.length_sec.astype(float)
d["newscast_id"] = d.station + d.air_date + d.newscast
assert d.story_id.is_unique and len(d) == 5193 and d.newscast_id.nunique() == 471 and len(ACQ) == 5
assert ((d.credit + d.match) == d.central).all()
assert d.groupby("newscast_id").coder.nunique().max() == 1
OUTCOMES = {"civ": "Local civic affairs (H1)", "central": "Centrally produced, credit or match (H2)",
            "credit": "Centrally produced, on-air credit only", "match": "Centrally produced, transcript match only",
            "drama": "Dramatized presentation (H3)", "crm": "Crime and courts (exploratory)"}
WEIGHTS = {"air time": "sec", "stories": "one"}

# ------------------------------------------------------------------ 1-2  station-level tests
def station_change(df, y, w):
    """12 stations x (2023 share, 2025 share, change), in percentage points."""
    g = df.assign(_n=df[y] * df[w]).groupby(["station", "post"])[["_n", w]].sum()
    s = (100 * g["_n"] / g[w]).unstack()
    s.columns = ["y2023", "y2025"]
    s["change"] = s.y2025 - s.y2023
    s["acq"] = s.index.isin(ACQ).astype(int)
    return s

def group_test(ch, acq, extra_var=0.0):
    a, c = ch[acq == 1], ch[acq == 0]
    n1, n0 = len(a), len(c); df = n1 + n0 - 2
    est = a.mean() - c.mean()
    sp2 = ((n1 - 1) * a.var(ddof=1) + (n0 - 1) * c.var(ddof=1)) / df
    se = np.sqrt(sp2 * (1 / n1 + 1 / n0) + extra_var)
    tc = stats.t.ppf(.975, df)
    w = stats.ttest_ind(a, c, equal_var=False); wci = w.confidence_interval()
    allch = np.asarray(ch, float); tot = allch.sum()
    perm = np.array([allch[list(k)].mean() - (tot - allch[list(k)].sum()) / n0
                     for k in itertools.combinations(range(n1 + n0), n1)])
    r = dict(mean_acq=a.mean(), mean_comp=c.mean(), est=est, se=se, lo=est - tc * se, hi=est + tc * se,
             t=est / se, df=df, p=2 * stats.t.sf(abs(est / se), df),
             g=est / np.sqrt(sp2) * (1 - 3 / (4 * df - 1)),          # Hedges g across stations
             welch_lo=wci.low, welch_hi=wci.high, welch_df=w.df, welch_p=w.pvalue,
             perm_p=float((np.abs(perm) >= abs(est) - 1e-9).mean()), n_perm=len(perm))
    # smallest true difference detectable with 80% power, two-tailed .05, at this SE
    f = lambda k: stats.nct.sf(tc, df, k) + stats.nct.cdf(-tc, df, k) - .80
    r["mde80"] = optimize.brentq(f, .1, 10) * se
    # 95% CI for each group's own mean change
    for nm, x in (("acq", a), ("comp", c)):
        h = stats.t.ppf(.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
        r[f"mean_{nm}_lo"], r[f"mean_{nm}_hi"] = x.mean() - h, x.mean() + h
    return r

stn, main = {}, []
for y, lab in OUTCOMES.items():
    for wl, w in WEIGHTS.items():
        s = station_change(d, y, w); stn[(y, wl)] = s
        r = group_test(s.change, s.acq)
        for a, g in ((1, "acq"), (0, "comp")):
            for c in ("y2023", "y2025"):
                r[f"{g}_{c}"] = s.loc[s.acq == a, c].mean()      # mean of station shares
        R[f"test|{y}|{wl}"] = r
        main.append(dict(outcome=lab, measure=wl, **r))
SHEETS["station_level_tests"] = pd.DataFrame(main)

loo = []
for y in ("civ", "central", "credit", "drama", "crm"):
    for wl in WEIGHTS:
        s = stn[(y, wl)]
        for k in s.index:
            q = s.drop(k); r = group_test(q.change, q.acq)
            loo.append(dict(outcome=OUTCOMES[y], measure=wl, dropped=k, est=r["est"], lo=r["lo"], hi=r["hi"], p=r["p"]))
loo = pd.DataFrame(loo); SHEETS["leave_one_out"] = loo
for (o, m), g in loo.groupby(["outcome", "measure"]):
    R[f"loo|{[k for k, v in OUTCOMES.items() if v == o][0]}|{m}"] = dict(min=g.est.min(), max=g.est.max(), pmin=g.p.min(), pmax=g.p.max())

# Without the 360 reliability stories, whose final codes had been through the coders' discussion
rel_ids = set(pd.read_excel(IN / "reliability_subsample.xlsx", sheet_name="first_pass").story_id)
rows = []
for y in OUTCOMES:
    for wl, w in WEIGHTS.items():
        s = station_change(d[~d.story_id.isin(rel_ids)], y, w); r = group_test(s.change, s.acq)
        R[f"norel|{y}|{wl}"] = r; rows.append(dict(outcome=OUTCOMES[y], measure=wl, **r))
SHEETS["without_reliability_set"] = pd.DataFrame(rows)

# ------------------------------------------------------------------ 3  logistic models (maximum likelihood)
# The covariates do not vary within a station, period and coder, so the stories collapse to
# binomial cells with no loss of information. Random effects are integrated out with adaptive
# Gauss-Hermite quadrature (15 nodes per dimension).
def logit_ml(y, terms, re):
    """re = 0 pooled, 1 random intercept, 2 random intercept and random period slope (correlated)."""
    by = ["station", "acq", "post"] + (["coder"] if "coder" in terms else [])
    c = d.groupby(by)[y].agg(["sum", "count"]).reset_index()
    X = [np.ones(len(c)), c.acq, c.post, c.acq * c.post]
    names = ["Constant", "Acquired", "2025", "Acquired x 2025"]
    if "coder" in terms:
        for k in ("CK", "CA"):
            X.append((c.coder == k).astype(float)); names.append(f"coder {k} (ref. BS)")
    X = np.column_stack(X).astype(float); k, n = c["sum"].values.astype(float), c["count"].values.astype(float)
    Z = np.column_stack([np.ones(len(c)), c.post]).astype(float)[:, :max(re, 1)]
    groups = [np.where(c.station == s)[0] for s in c.station.unique()]
    q = max(re, 1); x1, w1 = hermegauss(15)
    nodes = np.array(list(itertools.product(x1, repeat=q)))
    lw = np.array([np.log(np.array(v)).sum() for v in itertools.product(w1, repeat=q)])
    ll = lambda eta, i: (k[i] * eta - n[i] * np.logaddexp(0, eta)).sum(-1)
    def chol(th):
        if re == 1: return np.array([[np.exp(th[0])]])
        return np.array([[np.exp(th[0]), 0], [th[1], np.exp(th[2])]])
    def nll(par):
        b = par[:X.shape[1]]; eta0 = X @ b
        if re == 0: return -ll(eta0, np.arange(len(k)))
        L = chol(par[X.shape[1]:]); tot = 0.
        for i in groups:
            ZL = Z[i] @ L; u = np.zeros(q)
            for _ in range(60):
                p = expit(eta0[i] + ZL @ u)
                g = ZL.T @ (k[i] - n[i] * p) - u
                H = ZL.T @ (ZL * (n[i] * p * (1 - p))[:, None]) + np.eye(q)
                st = np.linalg.solve(H, g); u = u + st
                if np.abs(st).max() < 1e-10: break
            C = np.linalg.cholesky(np.linalg.inv(H)); U = u + nodes @ C.T
            f = ll(eta0[i] + U @ ZL.T, i) - .5 * (U ** 2).sum(1) + .5 * (nodes ** 2).sum(1) + lw
            m = f.max()
            tot += m + np.log(np.exp(f - m).sum()) + np.log(np.diag(C)).sum() - q / 2 * np.log(2 * np.pi)
        return -tot
    th0 = {0: [], 1: [np.log(.2)], 2: [np.log(.2), 0., np.log(.2)]}[re]
    b0 = np.zeros(X.shape[1]); b0[0] = np.log(k.sum() / (n.sum() - k.sum()))
    best = None
    for s in (1., .3):
        o = optimize.minimize(nll, np.r_[b0, np.array(th0) + (np.log(s) if re else 0)], method="BFGS", options=dict(gtol=1e-5, maxiter=500))
        if best is None or o.fun < best.fun: best = o
    par = best.x; m = len(par); H = np.zeros((m, m)); h = 1e-4      # numerical observed information
    E = np.eye(m) * h
    for i in range(m):
        for j in range(i, m):
            H[i, j] = H[j, i] = (nll(par + E[i] + E[j]) - nll(par + E[i] - E[j]) - nll(par - E[i] + E[j]) + nll(par - E[i] - E[j])) / (4 * h * h)
    if re and (par[X.shape[1]] < -5):               # variance at zero: use the fixed part only
        V = np.linalg.inv(H[:X.shape[1], :X.shape[1]])
    else: V = np.linalg.inv(H)
    se = np.sqrt(np.diag(V)[:X.shape[1]])
    res = dict(names=names, b=list(par[:X.shape[1]]), se=list(se), loglik=-best.fun, k=m, aic=2 * best.fun + 2 * m)
    bi, si = par[3], se[3]
    res.update(int_b=bi, int_se=si, OR=np.exp(bi), OR_lo=np.exp(bi - 1.959964 * si), OR_hi=np.exp(bi + 1.959964 * si), p=2 * stats.norm.sf(abs(bi / si)))
    if re:
        S = chol(par[X.shape[1]:]); S = S @ S.T
        res["sd_int"] = np.sqrt(S[0, 0]); res["icc"] = S[0, 0] / (S[0, 0] + np.pi ** 2 / 3)
        if re == 2: res["sd_slope"] = np.sqrt(S[1, 1]); res["corr"] = S[0, 1] / np.sqrt(S[0, 0] * S[1, 1])
    return res

rows = []
for y in ("civ", "central", "credit", "drama", "crm"):
    for re, nm in ((0, "pooled (as submitted)"), (1, "random intercept"), (2, "random intercept and period slope")):
        for terms in ((), ("coder",)):
            m = logit_ml(y, terms, re); R[f"logit|{y}|{re}|{'coder' if terms else ''}"] = m
            row = dict(outcome=OUTCOMES[y], model=nm, coder_terms=bool(terms), interaction_b=m["int_b"], se=m["int_se"], OR=m["OR"],
                       OR_lo=m["OR_lo"], OR_hi=m["OR_hi"], p=m["p"], sd_intercept=m.get("sd_int"), sd_slope=m.get("sd_slope"), loglik=m["loglik"])
            for nn, b, s in zip(m["names"], m["b"], m["se"]): row[nn + " b"], row[nn + " se"] = b, s
            rows.append(row)
    # random slope against intercept only: chi-bar-square (50:50 mixture of 1 and 2 df)
    lr = max(0, 2 * (R[f"logit|{y}|2|"]["loglik"] - R[f"logit|{y}|1|"]["loglik"]))
    R[f"lr_slope|{y}"] = dict(lr=lr, p=.5 * stats.chi2.sf(lr, 1) + .5 * stats.chi2.sf(lr, 2))
SHEETS["logistic_models"] = pd.DataFrame(rows)
SHEETS["slope_tests"] = pd.DataFrame([dict(outcome=OUTCOMES[k.split("|")[1]], **v) for k, v in R.items() if k.startswith("lr_slope")])

# ------------------------------------------------------------------ 5  coders
nc = d.drop_duplicates("newscast_id")
tab = nc.groupby(["acq", "post", "coder"]).size().unstack(); SHEETS["coder_newscasts"] = tab.reset_index()
R["coder_newscasts"] = {f"{a}|{p}|{c}": int(tab.loc[(a, p), c]) for a, p in tab.index for c in tab.columns}
for wl, w in WEIGHTS.items():
    rows = []
    for y in ("civ", "credit", "drama", "crm"):
        g = d.assign(_n=d[y] * d[w]).groupby(["acq", "post", "coder"])[["_n", w]].sum(); t = (100 * g["_n"] / g[w]).unstack()
        for c in t.columns:
            v = dict(a23=t.loc[(1, 0), c], a25=t.loc[(1, 1), c], c23=t.loc[(0, 0), c], c25=t.loc[(0, 1), c])
            v["diff"] = v["a25"] - v["a23"] - v["c25"] + v["c23"]; R[f"bycoder|{y}|{wl}|{c}"] = v
            rows.append(dict(outcome=OUTCOMES[y], measure=wl, coder=c, **v))
    SHEETS["by_coder_" + wl.replace(" ", "_")] = pd.DataFrame(rows)

def coder_adjusted(y, w):
    """Weighted regression on 24 station-period cells plus coder; then the same station-level test on
    the adjusted cells. The uncertainty in the coder contrasts is added to the variance of the test."""
    cells = [(s, p) for s in sorted(d.station.unique()) for p in (0, 1)]
    idx = {c: i for i, c in enumerate(cells)}
    X = np.zeros((len(d), 26)); X[np.arange(len(d)), [idx[(s, p)] for s, p in zip(d.station, d.post)]] = 1
    X[:, 24] = d.coder == "CK"; X[:, 25] = d.coder == "CA"
    W = d[w].values; Y = 100. * d[y].values; XtWi = np.linalg.inv(X.T @ (X * W[:, None])); b = XtWi @ (X.T @ (W * Y))
    e = (Y - X @ b) * W; G = pd.DataFrame(X * e[:, None]).groupby(d.newscast_id.values).sum().values   # clustered by newscast
    V = XtWi @ (G.T @ G) @ XtWi
    adj = pd.Series(b[1:24:2] - b[0:24:2], index=sorted(d.station.unique()))
    acq = adj.index.isin(ACQ).astype(int); raw = station_change(d, y, w).change
    sh = {}                                       # how far coder mix moved, acquired minus comparison
    for c in ("CK", "CA"):
        s = station_change(d.assign(_c=(d.coder == c).astype(int)), "_c", w).change / 100
        sh[c] = s[acq == 1].mean() - s[acq == 0].mean()
    v = np.array([sh["CK"], sh["CA"]]); r = group_test(adj, acq, extra_var=float(v @ V[24:, 24:] @ v))
    r.update(coef_CK=b[24], coef_CA=b[25], se_CK=np.sqrt(V[24, 24]), se_CA=np.sqrt(V[25, 25]), raw=raw[acq == 1].mean() - raw[acq == 0].mean())
    return r
rows = []
for y in ("civ", "central", "credit", "drama", "crm"):
    for wl, w in WEIGHTS.items():
        r = coder_adjusted(y, w); R[f"coderadj|{y}|{wl}"] = r; rows.append(dict(outcome=OUTCOMES[y], measure=wl, **r))
SHEETS["coder_adjusted"] = pd.DataFrame(rows)
# and leaving out every newscast coded by CA
rows = []
for y in ("civ", "credit", "drama", "crm"):
    for wl, w in WEIGHTS.items():
        s = station_change(d[d.coder != "CA"], y, w); r = group_test(s.change, s.acq); R[f"noCA|{y}|{wl}"] = r
        rows.append(dict(outcome=OUTCOMES[y], measure=wl, **r))
SHEETS["without_coder_CA"] = pd.DataFrame(rows)

# ------------------------------------------------------------------ 6  reliability
def alpha(M):
    """Krippendorff's alpha, nominal, no missing values."""
    n, m = M.shape; C = np.stack([(M == c).sum(1) for c in np.unique(M)], 1).astype(float); nc_ = C.sum(0); N = n * m
    De = (N * N - (nc_ ** 2).sum()) / (N - 1)
    return 1 - ((m * m - (C ** 2).sum(1)).sum() / (m - 1)) / De
rng = np.random.default_rng(20260217); boot = rng.integers(0, 360, (5000, 360)); rows = []
for pas in ("first_pass", "updated"):
    s = pd.read_excel(IN / "reliability_subsample.xlsx", sheet_name=pas); T = s[["topic_BS", "topic_CK", "topic_CA"]].values
    cols = lambda v: s[[f"{v}_BS", f"{v}_CK", f"{v}_CA"]].values
    V = {"topic": np.unique(T, return_inverse=True)[1].reshape(T.shape), "civ": (T == "CIV") * 1, "crm": (T == "CRM") * 1, "credit": cols("central"), "drama": cols("drama")}
    for v, M in V.items():
        bs = np.percentile([alpha(M[b]) for b in boot], [2.5, 97.5]); prs = list(itertools.combinations(range(3), 2))
        r = dict(alpha=alpha(M), lo=bs[0], hi=bs[1], agree_pair=100 * np.mean([(M[:, i] == M[:, j]).mean() for i, j in prs]),
                 agree_all=100 * ((M[:, 0] == M[:, 1]) & (M[:, 1] == M[:, 2])).mean(),
                 a_BS_CK=alpha(M[:, [0, 1]]), a_BS_CA=alpha(M[:, [0, 2]]), a_CK_CA=alpha(M[:, [1, 2]]))
        if v != "topic": r.update({f"pct_{c}": 100 * M[:, i].mean() for i, c in enumerate(("BS", "CK", "CA"))})
        R[f"rel|{pas}|{v}"] = r; rows.append(dict(sheet=pas, variable=v, **r))
        if v == "drama":
            for c, i in (("BS", 0), ("CK", 1)):
                a, b_ = int(((M[:, 2] == 1) & (M[:, i] == 0)).sum()), int(((M[:, 2] == 0) & (M[:, i] == 1)).sum())
                R[f"mcnemar|{pas}|CA_{c}"] = dict(CA_only=a, other_only=b_, p=stats.binomtest(a, a + b_).pvalue if a + b_ else 1.)
SHEETS["reliability"] = pd.DataFrame(rows)
# the same 360 stories seen by all three coders on the first pass: group x period, free of the assignment problem
s = pd.read_excel(IN / "reliability_subsample.xlsx", sheet_name="first_pass").merge(d[["story_id", "acq", "post", "station"]], on="story_id")
rows = []
for c in ("BS", "CK", "CA", "mean of three"):
    v = s[["drama_BS", "drama_CK", "drama_CA"]].mean(axis=1) if c.startswith("mean") else s["drama_" + c]
    m, sd, n = (100 * v).groupby([s.acq, s.post]).agg(["mean", "var", "count"]).T.values
    est = m[3] - m[2] - m[1] + m[0]; se = np.sqrt((sd / n).sum())
    r = dict(c23=m[0], c25=m[1], a23=m[2], a25=m[3], est=est, se=se, lo=est - 1.96 * se, hi=est + 1.96 * se); R[f"rel360|{c}"] = r; rows.append(dict(coder=c, **r))
SHEETS["drama_in_reliability_set"] = pd.DataFrame(rows)

# ------------------------------------------------------------------ 7  description
hole = nc[["station", "acq", "post", "newscast_id"]].merge(d.groupby("newscast_id").agg(sec=("sec", "sum"), n=("sec", "size")).reset_index(), on="newscast_id")
hs = hole.groupby(["station", "acq", "post"])[["sec", "n"]].mean().unstack("post"); rows = []
for v in ("sec", "n"):
    ch = hs[(v, 1)] - hs[(v, 0)]; a = ch.index.get_level_values("acq").values; r = group_test(ch.reset_index(drop=True), a)
    for g, k in ((1, "acq"), (0, "comp")):
        for p in (0, 1): r[f"{k}_{2023 + 2 * p}"] = hs.loc[a == g, (v, p)].mean()
    R[f"hole|{v}"] = r; rows.append(dict(measure={"sec": "seconds of news per newscast", "n": "stories per newscast"}[v], **r))
SHEETS["news_hole"] = pd.DataFrame(rows)
R["counts"] = {f"{a}|{p}": int(((d.acq == a) & (d.post == p)).sum()) for a in (0, 1) for p in (0, 1)}
R["hours"] = d.sec.sum() / 3600
rows = []
for t in ["CIV", "CRM", "ACC", "HLT", "ECO", "HUM", "NAT", "WXN", "OTH"]:
    d["_t"] = (d.topic == t).astype(int)
    for wl, w in WEIGHTS.items():
        s = station_change(d, "_t", w); r = group_test(s.change, s.acq)
        for g, k in ((1, "acq"), (0, "comp")):
            for c in ("y2023", "y2025"): r[f"{k}_{c}"] = s.loc[s.acq == g, c].mean()
        R[f"topic|{t}|{wl}"] = r; rows.append(dict(topic=t, measure=wl, **r))
SHEETS["topics"] = pd.DataFrame(rows)
b = d.groupby(["acq", "post", "central_basis"]).size().unstack().drop(columns="").reset_index(); SHEETS["origin_basis_counts"] = b
# figures as printed in the submitted version, for comparison (stories pooled)
for y in ("civ", "central", "drama", "crm"):
    for a in (0, 1):
        x = pd.crosstab(d[d.acq == a].post, d[d.acq == a][y]); ch2, p, _, _ = stats.chi2_contingency(x, correction=False)
        R[f"submitted|{y}|{a}"] = dict(p2023=100 * x.loc[0, 1] / x.loc[0].sum(), p2025=100 * x.loc[1, 1] / x.loc[1].sum(), chi2=ch2, p=p)
SHEETS["submitted_version_check"] = pd.DataFrame([dict(key=k, **v) for k, v in R.items() if k.startswith("submitted|")])

# letters for the paper: within group, ordered by change in civic air time (not by station number)
o = stn[("civ", "air time")].sort_values(["acq", "change"], ascending=[False, True]); key = dict(zip(o.index, "ABCDEFGHIJKL"))
t = pd.DataFrame({"letter": pd.Series(key), "acquired": o.acq})
for (y, wl), s in stn.items():
    for c in ("y2023", "y2025", "change"): t[f"{y} | {wl} | {c}"] = s[c]
SHEETS["KEY_team_only"] = t.rename_axis("station").reset_index(); R["stations"] = {key[k]: {c: float(v) for c, v in t.loc[k].drop("letter").items()} for k in t.index}

with pd.ExcelWriter(OUT / "results.xlsx", engine="openpyxl") as xw:
    guide = [("station_level_tests", "Main tests. est = change at acquired minus change at comparison stations, percentage points; lo/hi = 95% CI; g = Hedges g; mde80 = smallest difference detectable with 80% power"),
             ("leave_one_out", "Main tests with each station dropped in turn"), ("without_reliability_set", "Main tests without the 360 stories coded jointly"),
             ("logistic_models", "Pooled, random-intercept and random-slope logistic models, with and without coder terms"), ("slope_tests", "Likelihood-ratio test: does the period change vary across stations?"),
             ("coder_newscasts", "Newscasts per coder by group (acq) and period (post)"), ("by_coder_air_time / by_coder_stories", "Each coder's own figures; diff = difference in changes"),
             ("coder_adjusted", "Main tests after adjusting for who coded the newscast"), ("without_coder_CA", "Main tests without newscasts coded by CA"),
             ("reliability", "Alpha, bootstrap CI and percent agreement, independent first pass and sheet revised after discussion"), ("drama_in_reliability_set", "Dramatized presentation on the 360 stories every coder saw"),
             ("news_hole", "Length of the news hole"), ("topics", "All nine topics"), ("origin_basis_counts", "Credit and match counts"), ("submitted_version_check", "Reproduces the submitted Table 2"), ("KEY_team_only", "Letters used in the paper and the station numbers. NOT FOR THE JOURNAL")]
    guide += [("", ""), ("COLUMN NAMES", ""), ("acq, comp", "acquired stations, comparison stations"), ("post", "0 = spring 2023, 1 = spring 2025"),
              ("y2023, y2025, change", "share in percent in each period, and the difference in points. Group figures are means of station shares"),
              ("perm_p", "exact permutation p over all 792 ways to choose five stations of 12"), ("welch_*", "same comparison without assuming equal variances"),
              ("a23, a25, c23, c25", "acquired 2023, acquired 2025, comparison 2023, comparison 2025"), ("coef_CK, coef_CA", "coder's difference from coder BS on the same station and period, points"),
              ("raw", "estimate before the coder adjustment"), ("agree_pair, agree_all", "mean pairwise percent agreement; percent of stories on which all three agree"), ("Coders", "BS = Coder 1, CK = Coder 2, CA = Coder 3 in the paper")]
    pd.DataFrame(guide, columns=["sheet", "contents"]).to_excel(xw, sheet_name="README", index=False)
    for k, v in SHEETS.items(): v.to_excel(xw, sheet_name=k[:31], index=False)
    for ws in xw.book.worksheets:
        ws.freeze_panes = "A2"
        for col in ws.columns:
            L = col[0].column_letter; ws.column_dimensions[L].width = min(90, max(10, max(len(str(c.value)) if isinstance(c.value, str) else 8 for c in col) + 2))
            for c in col[1:]:
                if isinstance(c.value, float): c.number_format = "0.000"
if len(sys.argv) > 3: json.dump(R, open(sys.argv[3], "w"), indent=1, default=float)

# ------------------------------------------------------------------ Figure 1
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
fig, ax = plt.subplots(1, 3, figsize=(6.5, 3.0), sharey=True)
for a_, y, ttl in zip(ax, ("civ", "credit", "drama"), ("Local civic affairs", "Centrally produced\n(on-air credit only)", "Dramatized presentation\n(before coder adjustment)")):
    s = stn[(y, "air time")]
    for g, x, mk, col in ((1, 0, "o", "#1f1f1f"), (0, 1, "s", "#8a8a8a")):
        v = np.sort(s.loc[s.acq == g, "change"].values); off = np.zeros(len(v)); n_ = 0
        for i in range(1, len(v)):
            n_ = n_ + 1 if v[i] - v[i - 1] < 1.8 else 0; off[i] = (0, .13, -.13, .26, -.26, .39, -.39)[n_]
        a_.scatter(x + off, v, marker=mk, s=26, color=col, zorder=3, linewidths=0); a_.plot([x - .33, x + .33], [v.mean()] * 2, color="black", lw=1.8, zorder=2)
    a_.axhline(0, color="black", lw=.6, ls=":"); a_.set_xlim(-.6, 1.6); a_.set_xticks([0, 1], ["Acquired", "Comparison"]); a_.set_title(ttl, fontsize=9)
    for sp in ("top", "right"): a_.spines[sp].set_visible(False)
ax[0].set_ylabel("Change in share of air time,\n2023 to 2025 (points)"); fig.tight_layout(); fig.savefig(OUT / "figure1.png", dpi=300)
print("Done.", OUT.resolve())
```

## analysis/figure1.png

[Open the file](output/analysis/figure1.png) · picture, 110 KB

Picture, 1950 x 900 pixels (110 KB).

## analysis/results.xlsx

[Open the file](output/analysis/results.xlsx) · Excel workbook, 67 KB

**Sheet: README**

| sheet | contents |
|---|---|
| station\_level\_tests | Main tests. est = change at acquired minus change at comparison stations, percentage points; lo/hi = 95% CI; g = Hedges g; mde80 = smallest difference detectable with 80% power |
| leave\_one\_out | Main tests with each station dropped in turn |
| without\_reliability\_set | Main tests without the 360 stories coded jointly |
| logistic\_models | Pooled, random-intercept and random-slope logistic models, with and without coder terms |
| slope\_tests | Likelihood-ratio test: does the period change vary across stations? |
| coder\_newscasts | Newscasts per coder by group (acq) and period (post) |
| by\_coder\_air\_time / by\_coder\_stories | Each coder's own figures; diff = difference in changes |
| coder\_adjusted | Main tests after adjusting for who coded the newscast |
| without\_coder\_CA | Main tests without newscasts coded by CA |
| reliability | Alpha, bootstrap CI and percent agreement, independent first pass and sheet revised after discussion |
| drama\_in\_reliability\_set | Dramatized presentation on the 360 stories every coder saw |
| news\_hole | Length of the news hole |
| topics | All nine topics |
| origin\_basis\_counts | Credit and match counts |
| submitted\_version\_check | Reproduces the submitted Table 2 |
| KEY\_team\_only | Letters used in the paper and the station numbers. NOT FOR THE JOURNAL |
| COLUMN NAMES |   |
| acq, comp | acquired stations, comparison stations |
| post | 0 = spring 2023, 1 = spring 2025 |
| y2023, y2025, change | share in percent in each period, and the difference in points. Group figures are means of station shares |
| perm\_p | exact permutation p over all 792 ways to choose five stations of 12 |
| welch\_\* | same comparison without assuming equal variances |
| a23, a25, c23, c25 | acquired 2023, acquired 2025, comparison 2023, comparison 2025 |
| coef\_CK, coef\_CA | coder's difference from coder BS on the same station and period, points |
| raw | estimate before the coder adjustment |
| agree\_pair, agree\_all | mean pairwise percent agreement; percent of stories on which all three agree |
| Coders | BS = Coder 1, CK = Coder 2, CA = Coder 3 in the paper |

**Sheet: station\_level\_tests**

| outcome | measure | mean\_acq | mean\_comp | est | se | lo | hi | t | df | p | g | welch\_lo | welch\_hi | welch\_df | welch\_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | air time | -7.0974 | 0.3003 | -7.3977 | 6.825 | -22.6048 | 7.8093 | -1.0839 | 10 | 0.3038 | -0.5859 | -24.615 | 9.8196 | 6.839 | 0.3421 |
| Local civic affairs (H1) | stories | -8.3893 | 0.4179 | -8.8072 | 5.9752 | -22.1208 | 4.5064 | -1.474 | 10 | 0.1713 | -0.7967 | -24.5702 | 6.9558 | 6.1842 | 0.2221 |
| Centrally produced, credit or match (H2) | air time | 21.8608 | 1.5604 | 20.3004 | 1.5524 | 16.8414 | 23.7595 | 13.0765 | 10 | 0 | 7.0678 | 15.7994 | 24.8014 | 5.105 | 0.0001 |
| Centrally produced, credit or match (H2) | stories | 23.7785 | 1.7858 | 21.9928 | 1.7449 | 18.105 | 25.8806 | 12.6044 | 10 | 0 | 6.8126 | 16.9316 | 27.0539 | 5.1007 | 0.0001 |
| Centrally produced, on-air credit only | air time | 12.0046 | 2.3245 | 9.6801 | 1.6121 | 6.0882 | 13.2721 | 6.0047 | 10 | 0.0001 | 3.2455 | 5.7922 | 13.5681 | 7.6055 | 0.0005 |
| Centrally produced, on-air credit only | stories | 12.8341 | 2.5072 | 10.327 | 1.4378 | 7.1233 | 13.5307 | 7.1824 | 10 | 0 | 3.8821 | 6.9918 | 13.6622 | 8.3502 | 0.0001 |
| Centrally produced, transcript match only | air time | 9.8562 | -0.7641 | 10.6203 | 1.0873 | 8.1976 | 13.043 | 9.7673 | 10 | 0 | 5.2792 | 7.7891 | 13.4515 | 6.3648 | 0.0001 |
| Centrally produced, transcript match only | stories | 10.9444 | -0.7214 | 11.6658 | 1.1628 | 9.0748 | 14.2568 | 10.0321 | 10 | 0 | 5.4223 | 8.1885 | 15.1431 | 4.8235 | 0.0004 |
| Dramatized presentation (H3) | air time | 7.0338 | -0.1791 | 7.2129 | 1.305 | 4.3052 | 10.1207 | 5.5271 | 10 | 0.0003 | 2.9874 | 3.633 | 10.7928 | 5.6927 | 0.0029 |
| Dramatized presentation (H3) | stories | 7.7292 | 0.3688 | 7.3604 | 1.6369 | 3.7131 | 11.0077 | 4.4965 | 10 | 0.0011 | 2.4303 | 4.0778 | 10.643 | 8.2499 | 0.0008 |
| Crime and courts (exploratory) | air time | 3.1047 | -2.9225 | 6.0271 | 3.0217 | -0.7057 | 12.76 | 1.9946 | 10 | 0.0741 | 1.0781 | -0.39 | 12.4442 | 9.912 | 0.0628 |
| Crime and courts (exploratory) | stories | 3.5164 | -2.3661 | 5.8825 | 2.7133 | -0.1632 | 11.9282 | 2.168 | 10 | 0.0554 | 1.1718 | -0.0713 | 11.8364 | 9.4364 | 0.0523 |

… (more columns in the original file)

**Sheet: leave\_one\_out**

| outcome | measure | dropped | est | lo | hi | p |
|---|---|---|---|---|---|---|
| Local civic affairs (H1) | air time | S01 | -6.7916 | -23.5258 | 9.9425 | 0.3825 |
| Local civic affairs (H1) | air time | S02 | -9.2335 | -26.2166 | 7.7495 | 0.2499 |
| Local civic affairs (H1) | air time | S03 | -8.6856 | -25.0784 | 7.7073 | 0.2613 |
| Local civic affairs (H1) | air time | S04 | -3.4667 | -18.7783 | 11.8449 | 0.6209 |
| Local civic affairs (H1) | air time | S05 | -6.0622 | -22.4216 | 10.2972 | 0.4236 |
| Local civic affairs (H1) | air time | S06 | -5.1685 | -20.652 | 10.3149 | 0.4695 |
| Local civic affairs (H1) | air time | S07 | -8.8386 | -25.991 | 8.3138 | 0.2737 |
| Local civic affairs (H1) | air time | S08 | -7.1584 | -23.9735 | 9.6567 | 0.3607 |
| Local civic affairs (H1) | air time | S09 | -4.0503 | -19.9696 | 11.8689 | 0.579 |
| Local civic affairs (H1) | air time | S10 | -7.8092 | -24.5951 | 8.9767 | 0.32 |
| Local civic affairs (H1) | air time | S11 | -11.3994 | -26.629 | 3.8302 | 0.1247 |
| Local civic affairs (H1) | air time | S12 | -10.1084 | -24.9039 | 4.687 | 0.1566 |
| Local civic affairs (H1) | stories | S01 | -8.0729 | -22.6462 | 6.5005 | 0.2417 |
| Local civic affairs (H1) | stories | S02 | -10.721 | -25.4264 | 3.9844 | 0.1335 |
| Local civic affairs (H1) | stories | S03 | -9.7478 | -24.217 | 4.7213 | 0.1618 |
| Local civic affairs (H1) | stories | S04 | -4.9302 | -17.7933 | 7.9329 | 0.4084 |
| Local civic affairs (H1) | stories | S05 | -7.7916 | -22.2163 | 6.6331 | 0.2528 |
| Local civic affairs (H1) | stories | S06 | -7.017 | -20.7662 | 6.7322 | 0.278 |
| Local civic affairs (H1) | stories | S07 | -10.6225 | -25.3836 | 4.1385 | 0.138 |
| Local civic affairs (H1) | stories | S08 | -8.9551 | -23.683 | 5.7728 | 0.2022 |
| Local civic affairs (H1) | stories | S09 | -5.7745 | -19.6136 | 8.0646 | 0.3699 |
| Local civic affairs (H1) | stories | S10 | -9.063 | -23.778 | 5.652 | 0.197 |
| Local civic affairs (H1) | stories | S11 | -11.9878 | -25.6778 | 1.7023 | 0.0789 |
| Local civic affairs (H1) | stories | S12 | -11.0031 | -24.2274 | 2.2213 | 0.0925 |
| Centrally produced, credit or match (H2) | air time | S01 | 20.3319 | 16.5048 | 24.159 | 0 |
| Centrally produced, credit or match (H2) | air time | S02 | 19.6004 | 15.9244 | 23.2764 | 0 |
| Centrally produced, credit or match (H2) | air time | S03 | 20.1345 | 16.3379 | 23.9311 | 0 |
| Centrally produced, credit or match (H2) | air time | S04 | 21.305 | 17.9593 | 24.6507 | 0 |
| Centrally produced, credit or match (H2) | air time | S05 | 20.1297 | 16.335 | 23.9245 | 0 |
| Centrally produced, credit or match (H2) | air time | S06 | 20.3187 | 16.4909 | 24.1465 | 0 |
| Centrally produced, credit or match (H2) | air time | S07 | 20.8829 | 17.1164 | 24.6493 | 0 |
| Centrally produced, credit or match (H2) | air time | S08 | 20.8414 | 17.3639 | 24.3188 | 0 |
| Centrally produced, credit or match (H2) | air time | S09 | 19.0883 | 16.0654 | 22.1112 | 0 |
| Centrally produced, credit or match (H2) | air time | S10 | 20.3357 | 16.5089 | 24.1624 | 0 |
| Centrally produced, credit or match (H2) | air time | S11 | 20.6255 | 16.723 | 24.528 | 0 |
| Centrally produced, credit or match (H2) | air time | S12 | 20.0111 | 16.2798 | 23.7423 | 0 |
| Centrally produced, credit or match (H2) | stories | S01 | 21.9217 | 17.6242 | 26.2193 | 0 |
| Centrally produced, credit or match (H2) | stories | S02 | 21.0592 | 17.0665 | 25.0518 | 0 |
| Centrally produced, credit or match (H2) | stories | S03 | 21.8339 | 17.5569 | 26.1108 | 0 |
| Centrally produced, credit or match (H2) | stories | S04 | 22.7122 | 18.5262 | 26.8983 | 0 |
| Centrally produced, credit or match (H2) | stories | S05 | 22.0641 | 17.7666 | 26.3616 | 0 |
| Centrally produced, credit or match (H2) | stories | S06 | 21.7386 | 17.5022 | 25.975 | 0 |
| Centrally produced, credit or match (H2) | stories | S07 | 23.0571 | 19.2132 | 26.9009 | 0 |
| Centrally produced, credit or match (H2) | stories | S08 | 22.6341 | 18.7726 | 26.4957 | 0 |
| Centrally produced, credit or match (H2) | stories | S09 | 20.7215 | 17.1697 | 24.2733 | 0 |
| Centrally produced, credit or match (H2) | stories | S10 | 21.9532 | 17.6521 | 26.2543 | 0 |
| Centrally produced, credit or match (H2) | stories | S11 | 22.414 | 18.0501 | 26.7778 | 0 |
| Centrally produced, credit or match (H2) | stories | S12 | 21.8038 | 17.5376 | 26.07 | 0 |
| Centrally produced, on-air credit only | air time | S01 | 9.319 | 5.49 | 13.1479 | 0.0004 |
| Centrally produced, on-air credit only | air time | S02 | 8.8592 | 5.1281 | 12.5903 | 0.0004 |
| Centrally produced, on-air credit only | air time | S03 | 9.5528 | 5.5954 | 13.5101 | 0.0004 |
| Centrally produced, on-air credit only | air time | S04 | 10.6655 | 7.1167 | 14.2143 | 0.0001 |
| Centrally produced, on-air credit only | air time | S05 | 9.4271 | 5.523 | 13.3313 | 0.0004 |
| Centrally produced, on-air credit only | air time | S06 | 10.0917 | 6.3076 | 13.8759 | 0.0002 |
| Centrally produced, on-air credit only | air time | S07 | 10.3076 | 6.4123 | 14.2028 | 0.0002 |
| Centrally produced, on-air credit only | air time | S08 | 10.4199 | 7.1017 | 13.7382 | 0.0001 |
| Centrally produced, on-air credit only | air time | S09 | 9.3229 | 5.278 | 13.3679 | 0.0006 |
| Centrally produced, on-air credit only | air time | S10 | 9.6293 | 5.6569 | 13.6018 | 0.0004 |
| Centrally produced, on-air credit only | air time | S11 | 9.2455 | 5.2345 | 13.2565 | 0.0006 |

… (61 more rows in the original file)

**Sheet: without\_reliability\_set**

| outcome | measure | mean\_acq | mean\_comp | est | se | lo | hi | t | df | p | g | welch\_lo | welch\_hi | welch\_df | welch\_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | air time | -6.5937 | -0.2143 | -6.3794 | 6.8892 | -21.7295 | 8.9707 | -0.926 | 10 | 0.3763 | -0.5005 | -23.7667 | 11.0079 | 6.8316 | 0.4128 |
| Local civic affairs (H1) | stories | -8.0591 | -0.2216 | -7.8375 | 5.9627 | -21.1231 | 5.4482 | -1.3144 | 10 | 0.2181 | -0.7104 | -23.6419 | 7.9669 | 6.121 | 0.2718 |
| Centrally produced, credit or match (H2) | air time | 21.2132 | 1.4453 | 19.768 | 1.773 | 15.8175 | 23.7185 | 11.1494 | 10 | 0 | 6.0262 | 14.4673 | 25.0686 | 4.8254 | 0.0002 |
| Centrally produced, credit or match (H2) | stories | 23.241 | 1.8304 | 21.4107 | 1.8773 | 17.2278 | 25.5935 | 11.4051 | 10 | 0 | 6.1644 | 15.9561 | 26.8653 | 5.0843 | 0.0002 |
| Centrally produced, on-air credit only | air time | 11.402 | 2.1511 | 9.2509 | 1.4989 | 5.9111 | 12.5906 | 6.1718 | 10 | 0.0001 | 3.3359 | 5.67 | 12.8318 | 7.7804 | 0.0004 |
| Centrally produced, on-air credit only | stories | 12.4298 | 2.468 | 9.9618 | 1.3647 | 6.921 | 13.0026 | 7.2995 | 10 | 0 | 3.9454 | 6.7456 | 13.178 | 8.0396 | 0.0001 |
| Centrally produced, transcript match only | air time | 9.8113 | -0.7058 | 10.5171 | 1.3207 | 7.5744 | 13.4597 | 7.9634 | 10 | 0 | 4.3042 | 6.8957 | 14.1385 | 5.6974 | 0.0005 |
| Centrally produced, transcript match only | stories | 10.8112 | -0.6377 | 11.4489 | 1.2439 | 8.6773 | 14.2205 | 9.2039 | 10 | 0 | 4.9747 | 7.6921 | 15.2057 | 4.7393 | 0.0006 |
| Dramatized presentation (H3) | air time | 7.069 | -0.3623 | 7.4313 | 1.6063 | 3.8523 | 11.0102 | 4.6265 | 10 | 0.0009 | 2.5006 | 2.8213 | 12.0413 | 5.2042 | 0.0086 |
| Dramatized presentation (H3) | stories | 7.976 | 0.3595 | 7.6165 | 1.7106 | 3.805 | 11.428 | 4.4525 | 10 | 0.0012 | 2.4066 | 4.0907 | 11.1423 | 9.9216 | 0.0007 |
| Crime and courts (exploratory) | air time | 2.6587 | -2.7325 | 5.3913 | 2.8761 | -1.0171 | 11.7996 | 1.8745 | 10 | 0.0903 | 1.0132 | -1.001 | 11.7835 | 9.1981 | 0.0889 |
| Crime and courts (exploratory) | stories | 3.4135 | -2.1074 | 5.521 | 2.4835 | -0.0127 | 11.0546 | 2.223 | 10 | 0.0504 | 1.2015 | -0.2241 | 11.2661 | 8.4044 | 0.0576 |

… (more columns in the original file)

**Sheet: logistic\_models**

| outcome | model | coder\_terms | interaction\_b | se | OR | OR\_lo | OR\_hi | p | sd\_intercept | sd\_slope | loglik | Constant b | Constant se | Acquired b | Acquired se |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | pooled (as submitted) | FALSE | -0.4752 | 0.1296 | 0.6217 | 0.4822 | 0.8016 | 0.0002 |   |   | -3017.5 | -0.8938 | 0.0565 | -0.0358 | 0.0875 |
| Local civic affairs (H1) | pooled (as submitted) | TRUE | -0.4518 | 0.1377 | 0.6365 | 0.4859 | 0.8337 | 0.001 |   |   | -3017.05 | -0.9163 | 0.0678 | -0.0367 | 0.0875 |
| Local civic affairs (H1) | random intercept | FALSE | -0.4786 | 0.13 | 0.6197 | 0.4803 | 0.7995 | 0.0002 | 0.1829 |   | -3008.32 | -0.9016 | 0.0895 | -0.0365 | 0.1385 |
| Local civic affairs (H1) | random intercept | TRUE | -0.4479 | 0.1381 | 0.639 | 0.4874 | 0.8376 | 0.0012 | 0.1845 |   | -3007.68 | -0.9268 | 0.0975 | -0.0376 | 0.1393 |
| Local civic affairs (H1) | random intercept and period slope | FALSE | -0.5155 | 0.3069 | 0.5972 | 0.3273 | 1.0897 | 0.0929 | 0.2075 | 0.4725 | -2992.21 | -0.9006 | 0.0969 | -0.0391 | 0.1501 |
| Local civic affairs (H1) | random intercept and period slope | TRUE | -0.4823 | 0.31 | 0.6173 | 0.3362 | 1.1335 | 0.1197 | 0.2082 | 0.4717 | -2991.64 | -0.9209 | 0.1042 | -0.0401 | 0.1504 |
| Centrally produced, credit or match (H2) | pooled (as submitted) | FALSE | 1.8529 | 0.2252 | 6.3785 | 4.1025 | 9.9171 | 0 |   |   | -1504.88 | -2.9164 | 0.1163 | -0.1985 | 0.189 |
| Centrally produced, credit or match (H2) | pooled (as submitted) | TRUE | 1.8061 | 0.2353 | 6.0869 | 3.8377 | 9.6543 | 0 |   |   | -1503.94 | -2.8531 | 0.1314 | -0.1961 | 0.1891 |
| Centrally produced, credit or match (H2) | random intercept | FALSE | 1.8544 | 0.2253 | 6.388 | 4.108 | 9.9334 | 0 | 0.0897 |   | -1504.68 | -2.9199 | 0.1213 | -0.1977 | 0.1963 |
| Centrally produced, credit or match (H2) | random intercept | TRUE | 1.8082 | 0.2355 | 6.0997 | 3.8448 | 9.6768 | 0 | 0.0901 |   | -1503.73 | -2.8561 | 0.136 | -0.1954 | 0.1964 |
| Centrally produced, credit or match (H2) | random intercept and period slope | FALSE | 1.856 | 0.2279 | 6.3978 | 4.0931 | 10 | 0 | 0.0531 | 0.0583 | -1504.58 | -2.9176 | 0.1181 | -0.198 | 0.1916 |
| Centrally produced, credit or match (H2) | random intercept and period slope | TRUE | 1.8094 | 0.2379 | 6.107 | 3.8309 | 9.7355 | 0 | 0.0536 | 0.0579 | -1503.64 | -2.854 | 0.1331 | -0.1956 | 0.1917 |
| Centrally produced, on-air credit only | pooled (as submitted) | FALSE | 1.1364 | 0.2628 | 3.1154 | 1.8612 | 5.2148 | 0 |   |   | -1169.81 | -3.4012 | 0.1452 | 0.0093 | 0.2232 |
| Centrally produced, on-air credit only | pooled (as submitted) | TRUE | 1.0367 | 0.2751 | 2.82 | 1.6448 | 4.835 | 0.0002 |   |   | -1168.47 | -3.3454 | 0.1621 | 0.0121 | 0.2232 |
| Centrally produced, on-air credit only | random intercept | FALSE | 1.1391 | 0.263 | 3.1238 | 1.8657 | 5.2304 | 0 | 0.1401 |   | -1169.23 | -3.4109 | 0.1551 | 0.0108 | 0.2379 |
| Centrally produced, on-air credit only | random intercept | TRUE | 1.0398 | 0.2753 | 2.8286 | 1.649 | 4.8519 | 0.0002 | 0.1412 |   | -1167.87 | -3.354 | 0.1712 | 0.0136 | 0.2382 |
| Centrally produced, on-air credit only | random intercept and period slope | FALSE | 1.1397 | 0.2636 | 3.1259 | 1.8648 | 5.2398 | 0 | 0.1197 | 0.0292 | -1169.22 | -3.4084 | 0.1532 | 0.0107 | 0.234 |
| Centrally produced, on-air credit only | random intercept and period slope | TRUE | 1.0404 | 0.2758 | 2.8304 | 1.6485 | 4.8598 | 0.0002 | 0.1218 | 0.0277 | -1167.86 | -3.3516 | 0.1695 | 0.0135 | 0.2345 |
| Dramatized presentation (H3) | pooled (as submitted) | FALSE | 0.5551 | 0.172 | 1.7422 | 1.2435 | 2.4408 | 0.0013 |   |   | -1897.17 | -2.2261 | 0.0865 | 0.2014 | 0.1275 |
| Dramatized presentation (H3) | pooled (as submitted) | TRUE | 0.0574 | 0.1824 | 1.0591 | 0.7408 | 1.5141 | 0.7529 |   |   | -1859.29 | -2.2849 | 0.1035 | 0.2085 | 0.1286 |
| Dramatized presentation (H3) | random intercept | FALSE | 0.5551 | 0.172 | 1.7422 | 1.2435 | 2.4408 | 0.0013 | 0.0001 |   | -1897.17 | -2.2261 | 0.0865 | 0.2014 | 0.1275 |
| Dramatized presentation (H3) | random intercept | TRUE | 0.0574 | 0.1824 | 1.0591 | 0.7408 | 1.5141 | 0.7529 | 0 |   | -1859.29 | -2.2849 | 0.1035 | 0.2085 | 0.1286 |
| Dramatized presentation (H3) | random intercept and period slope | FALSE | 0.5552 | 0.172 | 1.7423 | 1.2436 | 2.4409 | 0.0013 | 0.0004 | 0.0004 | -1897.17 | -2.2261 | 0.0865 | 0.2014 | 0.1275 |
| Dramatized presentation (H3) | random intercept and period slope | TRUE | 0.0574 | 0.1824 | 1.0591 | 0.7408 | 1.5141 | 0.7528 | 0 | 0.0002 | -1859.29 | -2.2849 | 0.1035 | 0.2085 | 0.1286 |
| Crime and courts (exploratory) | pooled (as submitted) | FALSE | 0.319 | 0.1315 | 1.3758 | 1.0633 | 1.7801 | 0.0152 |   |   | -2836.91 | -1.2097 | 0.061 | 0.099 | 0.0926 |
| Crime and courts (exploratory) | pooled (as submitted) | TRUE | 0.4046 | 0.1404 | 1.4987 | 1.1382 | 1.9733 | 0.0039 |   |   | -2833.16 | -1.2706 | 0.0734 | 0.0965 | 0.0927 |
| Crime and courts (exploratory) | random intercept | FALSE | 0.3274 | 0.1323 | 1.3874 | 1.0704 | 1.7982 | 0.0134 | 0.3093 |   | -2810.54 | -1.244 | 0.1325 | 0.1216 | 0.2039 |
| Crime and courts (exploratory) | random intercept | TRUE | 0.4044 | 0.1413 | 1.4984 | 1.1359 | 1.9766 | 0.0042 | 0.3078 |   | -2807.18 | -1.306 | 0.1383 | 0.1191 | 0.2032 |
| Crime and courts (exploratory) | random intercept and period slope | FALSE | 0.3319 | 0.1361 | 1.3937 | 1.0674 | 1.8196 | 0.0147 | 0.2965 | 0.0463 | -2810.47 | -1.2411 | 0.1286 | 0.1195 | 0.1974 |
| Crime and courts (exploratory) | random intercept and period slope | TRUE | 0.4103 | 0.1443 | 1.5073 | 1.1359 | 2.0001 | 0.0045 | 0.2921 | 0.041 | -2807.1 | -1.3027 | 0.1335 | 0.1164 | 0.1952 |

… (more columns in the original file)

**Sheet: slope\_tests**

| outcome | lr | p |
|---|---|---|
| Local civic affairs (H1) | 32.2236 | 0 |
| Centrally produced, credit or match (H2) | 0.182 | 0.7914 |
| Centrally produced, on-air credit only | 0.0284 | 0.926 |
| Dramatized presentation (H3) | 0 | 1 |
| Crime and courts (exploratory) | 0.1322 | 0.8261 |

**Sheet: coder\_newscasts**

| acq | post | BS | CA | CK |
|---|---|---|---|---|
| 0 | 0 | 58 | 24 | 54 |
| 0 | 1 | 58 | 25 | 56 |
| 1 | 0 | 42 | 18 | 39 |
| 1 | 1 | 14 | 73 | 10 |

**Sheet: by\_coder\_air\_time**

| outcome | measure | coder | a23 | a25 | c23 | c25 | diff |
|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | air time | BS | 30.2192 | 26.8701 | 33.6431 | 31.1308 | -0.8369 |
| Local civic affairs (H1) | air time | CA | 28.8438 | 23.6216 | 31.3696 | 35.1023 | -8.9548 |
| Local civic affairs (H1) | air time | CK | 34.2607 | 30.8517 | 31.3264 | 32.8638 | -4.9463 |
| Centrally produced, on-air credit only | air time | BS | 3.5543 | 18.298 | 2.7686 | 6.6364 | 10.8759 |
| Centrally produced, on-air credit only | air time | CA | 2.4272 | 16.2301 | 2.7731 | 4.8723 | 11.7037 |
| Centrally produced, on-air credit only | air time | CK | 3.6338 | 6.1703 | 3.274 | 4.0378 | 1.7727 |
| Dramatized presentation (H3) | air time | BS | 9.0065 | 11.5494 | 9.9736 | 9.1214 | 3.3951 |
| Dramatized presentation (H3) | air time | CA | 19.9382 | 19.9925 | 17.3081 | 13.1867 | 4.1756 |
| Dramatized presentation (H3) | air time | CK | 7.1522 | 4.2742 | 6.4844 | 9.0165 | -5.4102 |
| Crime and courts (exploratory) | air time | BS | 21.6013 | 24.1533 | 19.304 | 15.2747 | 6.5813 |
| Crime and courts (exploratory) | air time | CA | 20.0971 | 25.3063 | 18.1265 | 19.1686 | 4.1671 |
| Crime and courts (exploratory) | air time | CK | 23.7612 | 26.4221 | 22.9399 | 19.3704 | 6.2304 |

**Sheet: by\_coder\_stories**

| outcome | measure | coder | a23 | a25 | c23 | c25 | diff |
|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | stories | BS | 27.7186 | 21.4765 | 28.9355 | 28.16 | -5.4665 |
| Local civic affairs (H1) | stories | CA | 26.2376 | 19.3955 | 27.7978 | 31.7343 | -10.7786 |
| Local civic affairs (H1) | stories | CK | 29.8851 | 21.9048 | 29.7391 | 29.4872 | -7.7283 |
| Centrally produced, on-air credit only | stories | BS | 2.7719 | 16.1074 | 3.2984 | 6.56 | 10.0739 |
| Centrally produced, on-air credit only | stories | CA | 2.9703 | 16.8766 | 4.3321 | 5.1661 | 13.0724 |
| Centrally produced, on-air credit only | stories | CK | 3.908 | 9.5238 | 2.6087 | 5.1282 | 3.0963 |
| Dramatized presentation (H3) | stories | BS | 10.4478 | 13.4228 | 9.5952 | 9.6 | 2.9703 |
| Dramatized presentation (H3) | stories | CA | 21.7822 | 22.4181 | 16.6065 | 15.8672 | 1.3753 |
| Dramatized presentation (H3) | stories | CK | 8.2759 | 4.7619 | 6.6087 | 8.1731 | -5.0783 |
| Crime and courts (exploratory) | stories | BS | 24.7335 | 30.2013 | 21.8891 | 18.4 | 8.9569 |
| Crime and courts (exploratory) | stories | CA | 21.7822 | 27.7078 | 19.8556 | 21.0332 | 4.748 |
| Crime and courts (exploratory) | stories | CK | 26.2069 | 30.4762 | 25.7391 | 22.7564 | 7.252 |

**Sheet: coder\_adjusted**

| outcome | measure | mean\_acq | mean\_comp | est | se | lo | hi | t | df | p | g | welch\_lo | welch\_hi | welch\_df | welch\_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | air time | -5.9708 | 0.2611 | -6.2319 | 6.9359 | -21.686 | 9.2223 | -0.8985 | 10 | 0.39 | -0.4932 | -23.4196 | 10.9558 | 6.8764 | 0.4185 |
| Local civic affairs (H1) | stories | -7.7337 | 0.3745 | -8.1082 | 6.0442 | -21.5755 | 5.3592 | -1.3415 | 10 | 0.2094 | -0.7344 | -23.8208 | 7.6045 | 6.2098 | 0.2555 |
| Centrally produced, credit or match (H2) | air time | 22.0956 | 1.6338 | 20.4618 | 1.6987 | 16.6768 | 24.2467 | 12.0455 | 10 | 0 | 7.1041 | 15.9113 | 25.0122 | 5.028 | 0.0001 |
| Centrally produced, credit or match (H2) | stories | 23.4306 | 1.8182 | 21.6123 | 1.8492 | 17.4921 | 25.7326 | 11.6875 | 10 | 0 | 6.7014 | 16.544 | 26.6807 | 5.0777 | 0.0001 |
| Centrally produced, on-air credit only | air time | 11.7935 | 2.3802 | 9.4133 | 1.7162 | 5.5895 | 13.2371 | 5.4851 | 10 | 0.0003 | 3.1188 | 5.4721 | 13.3546 | 7.5737 | 0.0006 |
| Centrally produced, on-air credit only | stories | 12.2596 | 2.5371 | 9.7226 | 1.5192 | 6.3376 | 13.1076 | 6.3998 | 10 | 0.0001 | 3.6504 | 6.3842 | 13.0609 | 8.3557 | 0.0001 |
| Dramatized presentation (H3) | air time | 1.8549 | -0.0999 | 1.9548 | 1.5153 | -1.4216 | 5.3311 | 1.29 | 10 | 0.2261 | 0.8145 | -1.583 | 5.4925 | 5.7611 | 0.2229 |
| Dramatized presentation (H3) | stories | 2.0131 | 0.4902 | 1.523 | 1.8465 | -2.5914 | 5.6373 | 0.8248 | 10 | 0.4287 | 0.4818 | -1.9152 | 4.9611 | 8.9022 | 0.342 |
| Crime and courts (exploratory) | air time | 3.4316 | -3.0276 | 6.4592 | 3.1447 | -0.5476 | 13.4661 | 2.054 | 10 | 0.0671 | 1.1584 | 0.0209 | 12.8976 | 9.8483 | 0.0494 |
| Crime and courts (exploratory) | stories | 4.7475 | -2.464 | 7.2115 | 2.837 | 0.8903 | 13.5327 | 2.5419 | 10 | 0.0293 | 1.4445 | 1.2665 | 13.1565 | 9.3624 | 0.0225 |

… (more columns in the original file)

**Sheet: without\_coder\_CA**

| outcome | measure | mean\_acq | mean\_comp | est | se | lo | hi | t | df | p | g | welch\_lo | welch\_hi | welch\_df | welch\_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local civic affairs (H1) | air time | -3.4487 | -0.3573 | -3.0914 | 5.6979 | -15.7871 | 9.6044 | -0.5425 | 10 | 0.5993 | -0.2932 | -16.4346 | 10.2518 | 8.1628 | 0.6086 |
| Local civic affairs (H1) | stories | -6.8741 | -0.3765 | -6.4976 | 4.1466 | -15.7367 | 2.7415 | -1.567 | 10 | 0.1482 | -0.847 | -16.2296 | 3.2344 | 8.1193 | 0.1626 |
| Centrally produced, on-air credit only | air time | 9.4837 | 2.3612 | 7.1225 | 2.8072 | 0.8677 | 13.3773 | 2.5372 | 10 | 0.0295 | 1.3714 | -0.9597 | 15.2046 | 5.1731 | 0.0732 |
| Centrally produced, on-air credit only | stories | 9.9071 | 2.87 | 7.0371 | 2.1244 | 2.3037 | 11.7705 | 3.3126 | 10 | 0.0078 | 1.7904 | 1.2488 | 12.8254 | 5.7727 | 0.0251 |
| Dramatized presentation (H3) | air time | 0.0803 | 0.6327 | -0.5524 | 1.8869 | -4.7567 | 3.6519 | -0.2928 | 10 | 0.7757 | -0.1582 | -6.4577 | 5.3529 | 4.459 | 0.814 |
| Dramatized presentation (H3) | stories | 0.4106 | 0.6219 | -0.2113 | 1.854 | -4.3422 | 3.9196 | -0.114 | 10 | 0.9115 | -0.0616 | -4.7389 | 4.3163 | 7.3813 | 0.9159 |
| Crime and courts (exploratory) | air time | 2.6281 | -3.8419 | 6.47 | 3.9403 | -2.3096 | 15.2495 | 1.642 | 10 | 0.1316 | 0.8875 | -2.0923 | 15.0323 | 9.6039 | 0.1226 |
| Crime and courts (exploratory) | stories | 5.4587 | -3.1275 | 8.5862 | 4.6474 | -1.7688 | 18.9412 | 1.8475 | 10 | 0.0944 | 0.9986 | -4.0806 | 21.2529 | 5.769 | 0.147 |

… (more columns in the original file)

**Sheet: reliability**

| sheet | variable | alpha | lo | hi | agree\_pair | agree\_all | a\_BS\_CK | a\_BS\_CA | a\_CK\_CA | pct\_BS | pct\_CK | pct\_CA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| first\_pass | topic | 0.8297 | 0.7936 | 0.8616 | 85.463 | 78.3333 | 0.8178 | 0.8311 | 0.8405 |   |   |   |
| first\_pass | civ | 0.8754 | 0.8232 | 0.921 | 95.7407 | 93.6111 | 0.8543 | 0.8768 | 0.8952 | 21.3889 | 22.5 | 21.6667 |
| first\_pass | crm | 0.8054 | 0.7423 | 0.8632 | 93.7037 | 90.5556 | 0.8037 | 0.7769 | 0.8361 | 20.5556 | 20.2778 | 20 |
| first\_pass | credit | 0.9348 | 0.871 | 0.9855 | 99.0741 | 98.6111 | 0.9429 | 0.941 | 0.92 | 8.0556 | 7.7778 | 7.2222 |
| first\_pass | drama | 0.5156 | 0.4011 | 0.617 | 89.2593 | 83.8889 | 0.7047 | 0.4456 | 0.4561 | 8.0556 | 9.4444 | 20.5556 |
| updated | topic | 0.9956 | 0.989 | 1 | 99.6296 | 99.4444 | 0.9967 | 0.9934 | 0.9967 |   |   |   |
| updated | civ | 0.9946 | 0.9825 | 1 | 99.8148 | 99.7222 | 1 | 0.9919 | 0.9919 | 21.9444 | 21.9444 | 22.2222 |
| updated | crm | 0.9947 | 0.9823 | 1 | 99.8148 | 99.7222 | 0.992 | 0.992 | 1 | 22.5 | 22.2222 | 22.2222 |
| updated | credit | 0.9742 | 0.9318 | 1 | 99.6296 | 99.4444 | 0.9613 | 1 | 0.9613 | 7.7778 | 7.7778 | 7.7778 |
| updated | drama | 0.8302 | 0.7414 | 0.9013 | 96.6667 | 95 | 0.9684 | 0.7688 | 0.7735 | 9.4444 | 10 | 13.6111 |

… (6 more sheets in the original file: drama\_in\_reliability\_set, news\_hole, topics, origin\_basis\_counts, submitted\_version\_check, KEY\_team\_only)

## Note\_to\_coauthors.docx

[Open the file](output/Note_to_coauthors.docx) · Word document, 38 KB

**To:** Michelle Ryan, Jamal Mejia, Grace Bowman **From:** Fourth author **Date:** February 17, 2026

**Re:** RMQ-2025-0417 revision, and what we should agree on before it goes in. *For the four of us only; not for the journal.*

**The result has changed.** Stations were bought, not stories, so the evidence is 12 stations. At that level:

- **H1, civic coverage: not supported.** −7.4 points of air time \[−22.6, 7.8\]. S04 and S09 fell more than 20 points; S02, S07, and S11 did not. Reviewer 2’s suggested model would have hidden this (*p* \< .001), so I told the editor plainly.

- **H2, central content: supported.** 20.3 points \[16.8, 23.8\], or 9.7 \[6.1, 13.3\] on credits alone. The transcript match favors our result, since only the sold stations have sister stations in the study.

- **H3, drama: cannot be tested.** The .83 alpha came from the sheets corrected after the June 17 session. The independent pass gives .52. CA marks drama about twice as often as BS and CK, and coded 73 of the 97 newscasts from the sold stations in 2025. Adjusted for coder, 7.2 points becomes 2.0 \[−1.4, 5.3\]. None of this is a fault in CA’s work.

**Other changes.** New title. Air time is now the primary outcome, as we preregistered; the first version used stories and did not say so. Crime stays exploratory; Reviewer 1 wanted it as a fourth hypothesis, and our registration rules that out. The interviews stay, at about the same length, but the first version called our interviewees “uniform,” and they were not. The people who disagreed are now in it. The policy advice is nearly gone. 5,940 words, four tables, one figure.

**Please settle these before we submit**

1.  **Confidentiality. Most urgent (Grace, Michelle).** The version already with the journal gives station numbers and job titles with quotations, plus details such as a father who ran the station. Our consent form promised otherwise. I have taken all of it out and, in the response, asked the editor to stop circulating the first version. I think Grace should tell Sara Robertson at the IRB now, and that Michelle or Grace should write to Dr. Contreras without waiting for the resubmission. If the IRB wants different wording, the response should change.

2.  **What I left out on purpose.** The people who say they lost the desk work at the two stations where civic coverage fell. It is the most interesting thing in the folder, and we cannot print it, or hint at it, without tying people to stations. Please keep it out of talks and replies to reviewers too.

3.  **Jamal, please check my reading of your log:** that the first pass was fully independent, that CA’s 2025 share came only from the lost archive seats, and that no reliability test followed June 18. Please also rerun the script.

4.  **Data statement.** It commits us to archiving the coded stories (no station numbers or air dates) and code on publication. Do we all agree, and does the archive vendor’s contract allow it? I also wrote that recordings are under copyright. Please confirm.

5.  **Title and claims.** Are all of you content to put your names to a paper that now says this? The response tells the reviewers about the reliability, coder, and air time problems. I would not submit without that.

**Handling.** The analysis folder holds the key from station letters to station numbers and the coders’ initials. Please do not send it to the journal or post it. I cited two sources from outside the library (Bertrand et al., 2004; Donald & Lang, 2007) and dropped three no longer needed. The library has no DOIs, which APA asks for; someone with internet access should add them. Each counts as a word, and we have about 60 words to spare.

Could I have your answers by Monday, February 23? The revision is due Friday, February 27. Michelle, please rest; Grace and Jamal can start on the first and third items.

## RMQ-2025-0417\_online\_supplement.docx

[Open the file](output/RMQ-2025-0417_online_supplement.docx) · Word document, 54 KB

Manuscript RMQ-2025-0417, revised (masked for review)

**Online Supplement: After the Sale: Station Acquisition, Shared Content, and Local Civic News at 12 Stations**

This supplement supports the article but is not needed to judge its main claims. It contains:

- S1. The registered plan

- S2. Departures from the plan

- S3. Coding rules and reliability

- S4. Results by station, and alternative tests

- S5. Logistic models in full

- S6. Origin of stories: credits and matches

- S7. Who coded what, and what difference it made

- S8. All nine topics, and the size of the news hole

- S9. Interviews

Throughout, changes and differences are in percentage points, group figures are means of station percentages, and “difference” means the mean change at the five acquired stations minus the mean change at the seven comparison stations. Brackets hold 95% confidence intervals.

#### S1. The Registered Plan

The plan was registered on May 12, 2025, before any story was coded. It has not been updated. It is reproduced here in full. Nothing but the link to the registry has been withheld.

> **Study title.** Station acquisition and the content of local evening newscasts
>
> **1. What is known at registration.** Newscasts for the 2023 period were recorded in spring 2023. Recording for the 2025 period ends Friday, May 16. No story in either period has been coded. The authors have seen some of the newscasts in the ordinary way, as viewers.
>
> **2. Hypotheses.** H1. Coverage of local civic affairs will decline more at acquired stations than at comparison stations. H2. The use of centrally produced content will increase more at acquired stations than at comparison stations. H3. The share of news with dramatized presentation will increase more at acquired stations than at comparison stations. We will also describe the distribution of the other topic categories. We make no predictions about them.
>
> **3. Design.** Twelve stations, each in a different market. Five were bought by one group between September 2023 and May 2024. Seven had no change of owner. Two constructed weeks of weekday newscasts (early evening and late) per station in each of two periods, February 6 to May 19, 2023, and February 3 to May 16, 2025. Planned sample: 480 newscasts, about 5,000 stories.
>
> **4. Measures.** Topic, origin, and presentation are coded for each story according to Codebook version 3. Length in seconds is recorded for each story. Primary outcomes. For each hypothesis, the primary outcome is the characteristic’s share of the news hole, measured as seconds of news air time. The share of stories will be reported as a secondary outcome.
>
> **5. Coding and reliability.** Three student coders. Newscasts will be assigned to coders at random. All three coders will code a common random subsample of at least 5% of stories, and reliability will be assessed with Krippendorff’s alpha.
>
> **6. Analysis.** Each hypothesis will be tested as the interaction of station group (acquired, comparison) and period (2023, 2025). Two-tailed tests, alpha = .05. No adjustment is planned for the three hypotheses, each of which concerns a separate outcome.
>
> **7. Interviews.** We plan 10 to 14 interviews with newsroom employees at acquired and comparison stations. They are meant to help us understand how story selection works and are not a test of the hypotheses.

#### S2. Departures From the Plan

**Table S1**

*Registered Plan and What Was Done*

| Element              | Registered                                                                  | Done                                                                                                                                                                                   | Consequence                                                                                      |
|----------------------|-----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Primary outcome      | Share of air time; share of stories secondary                               | As registered. The version first submitted to the journal reported only the share of stories                                                                                           | Both are reported here. Conclusions are the same on either                                       |
| Assignment of coders | Random                                                                      | Random until the archive holding the 2025 acquired-station recordings cut access to one user; Coder 3 then took over that set, apart from recordings the others had already downloaded | Affects H3. See Section S7                                                                       |
| Reliability          | Common random subsample of at least 5%, Krippendorff’s alpha                | 360 stories (6.9%), coded independently before main coding. The sheets were then revised after discussion. The first submission reported alpha from the revised sheets                 | The article reports the independent pass. See Section S3                                         |
| Level of the test    | Group-by-period interaction; no provision for stories clustered in stations | The interaction, tested across 12 stations                                                                                                                                             | Chosen during review; H1 is not supported at this level                                          |
| Origin measure       | Codebook version 3: credit or match                                         | As registered, with credit alone added                                                                                                                                                 | Added because matching is more likely to detect sharing at the acquired stations. See Section S6 |
| Sample               | 480 newscasts                                                               | 471\. Eight recordings failed and one newscast did not air. Seven stories could not be coded because the recording cut out                                                             | Small. At most two newscasts were lost per station                                               |
| Crime and courts     | Description only, no prediction                                             | Tested and labeled exploratory                                                                                                                                                         | No hypothesis is claimed                                                                         |
| Interviews           | 10 to 14, not a test                                                        | 11, not used as a test                                                                                                                                                                 | None                                                                                             |

#### S3. Coding Rules and Reliability

**Unit.** A story is a continuous treatment of one subject, from the first word of the anchor introduction to the last word before the next subject. An introduction and its field report are one story. Teases, headlines, weather forecasts, sports segments, commercials, promotional announcements, and anchor talk under 10 seconds were not coded. Length runs from first word to last, to the nearest second; a spot check of 25 stories found all within 2 seconds.

**Topic.** The one topic that takes the most time; if two are equal, the one that comes first. *Local civic affairs:* city and county government, schools and school boards, local elections and candidates, public services and utilities, planning, zoning, and taxes, all within the coverage area. A debate over the police budget is civic affairs, and so is a vote on a county clinic. State government is coded as politics unless the story is about its effect on a local body. *Crime and courts:* crimes, arrests, investigations, trials, sentencing.

**Origin.** Coded 1 if the story was made outside the station by its owner, a network or news service, or another station. *Credit:* a sign-off from another station or a group news desk, a network or news service credit, or a group graphic or microphone flag. *Match:* no credit, but at least 80% of the words match a story on one of the other 11 stations within seven days either side. Stories with both are recorded as credit. Stories rewritten by station staff from a news service script, with no credit and no match, cannot be detected and are coded 0.

**Dramatized presentation.** Coded 1 if at least two of six features are present: (1) music under any part of the story; (2) slow motion, or the same shot repeated three or more times; (3) a “breaking” or “alert” banner on a story more than six hours old; (4) sound effects added in editing; (5) markedly urgent vocal delivery; (6) emotive description by the anchor or reporter, quoted sources excepted. Only the final 0 or 1 was recorded, so agreement on single features cannot be checked.

**Table S2**

*Krippendorff’s Alpha and Percent Agreement Before and After Discussion*

| Variable                                                           | α, three coders \[95% CI\] | α, 1 & 2 | α, 1 & 3 | α, 2 & 3 | Pairs agree (%) | All agree (%) |
|--------------------------------------------------------------------|----------------------------|----------|----------|----------|-----------------|---------------|
| *Independent coding, June 9 to 13, 2025 (reported in the article)* |                            |          |          |          |                 |               |
| Local civic affairs                                                | .875 \[.823, .921\]        | .854     | .877     | .895     | 95.7            | 93.6          |
| Central, on-air credit                                             | .935 \[.871, .986\]        | .943     | .941     | .920     | 99.1            | 98.6          |
| Dramatized presentation                                            | .516 \[.401, .617\]        | .705     | .446     | .456     | 89.3            | 83.9          |
| Crime and courts                                                   | .805 \[.742, .863\]        | .804     | .777     | .836     | 93.7            | 90.6          |
| Topic, nine categories                                             | .830 \[.794, .862\]        | .818     | .831     | .841     | 85.5            | 78.3          |
| *Same stories after discussion and revision, June 17 and 18, 2025* |                            |          |          |          |                 |               |
| Local civic affairs                                                | .995 \[.982, 1.00\]        | 1.00     | .992     | .992     | 99.8            | 99.7          |
| Central, on-air credit                                             | .974 \[.932, 1.00\]        | .961     | 1.00     | .961     | 99.6            | 99.4          |
| Dramatized presentation                                            | .830 \[.741, .901\]        | .968     | .769     | .774     | 96.7            | 95.0          |
| Crime and courts                                                   | .995 \[.982, 1.00\]        | .992     | .992     | 1.00     | 99.8            | 99.7          |
| Topic, nine categories                                             | .996 \[.989, 1.00\]        | .997     | .993     | .997     | 99.6            | 99.4          |

*Note.* Nominal alpha, 360 stories, 5,000 bootstrap samples of stories. The second panel does not measure independent agreement.

On dramatized presentation the disagreement was one-sided. In the independent pass Coder 3 marked 47 stories that Coder 1 did not, against 2 the other way round, and 45 that Coder 2 did not, against 5 (exact McNemar tests, both *p* \< .001). Coders 1 and 2 agreed better with each other, α = .70. After the discussion Coder 3 still marked more. The final file uses, for these 360 stories, the revised code of the coder to whom the newscast was assigned; Table S4 shows that leaving them out changes nothing of substance.

#### S4. Results by Station, and Alternative Tests

Table S3 gives every station’s change. The letters were assigned for this table, in order of change in civic air time within each group. They are not the station numbers used in the study’s records, and nothing from the interviews is connected to them.

**Table S3**

*Percentage of Air Time at Each Station*

|              | Civic 2023 | 2025 | Change | Central 2023 | 2025 | Change | Credit only 2023 | 2025 | Change | Drama. 2023 | 2025 | Change |
|--------------|------------|------|--------|--------------|------|--------|------------------|------|--------|-------------|------|--------|
| *Acquired*   |            |      |        |              |      |        |                  |      |        |             |      |        |
| A            | 38.0       | 15.2 | −22.8  | 4.0          | 21.9 | +17.8  | 2.9              | 11.0 | +8.1   | 10.2        | 16.8 | +6.6   |
| B            | 35.1       | 14.7 | −20.5  | 3.8          | 30.5 | +26.7  | 3.8              | 17.2 | +13.4  | 8.2         | 20.1 | +11.9  |
| C            | 36.8       | 35.5 | −1.3   | 3.7          | 23.2 | +19.5  | 2.4              | 11.9 | +9.5   | 11.7        | 16.6 | +4.9   |
| D            | 27.9       | 28.1 | +0.2   | 4.7          | 29.3 | +24.7  | 3.6              | 18.9 | +15.3  | 9.5         | 14.1 | +4.6   |
| E            | 20.6       | 29.6 | +8.9   | 5.1          | 25.7 | +20.6  | 4.2              | 17.9 | +13.7  | 11.4        | 18.7 | +7.3   |
| *Comparison* |            |      |        |              |      |        |                  |      |        |             |      |        |
| F            | 41.8       | 25.8 | −16.0  | 5.5          | 5.4  | −0.2   | 4.6              | 4.7  | +0.2   | 11.5        | 10.4 | −1.1   |
| G            | 26.1       | 18.7 | −7.4   | 4.5          | 5.1  | +0.6   | 2.9              | 4.5  | +1.6   | 7.3         | 9.3  | +2.0   |
| H            | 35.6       | 33.5 | −2.2   | 5.8          | 7.5  | +1.8   | 4.5              | 6.5  | +2.0   | 8.9         | 9.8  | +0.9   |
| I            | 27.6       | 29.3 | +1.7   | 5.1          | 9.9  | +4.8   | 1.6              | 8.4  | +6.8   | 12.6        | 10.3 | −2.4   |
| J            | 34.4       | 38.3 | +3.9   | 4.1          | 5.8  | +1.7   | 2.4              | 2.6  | +0.2   | 9.6         | 8.2  | −1.3   |
| K            | 26.5       | 34.9 | +8.3   | 3.7          | 4.2  | +0.5   | 3.1              | 3.9  | +0.8   | 9.8         | 9.2  | −0.5   |
| L            | 34.4       | 48.1 | +13.7  | 4.8          | 6.5  | +1.7   | 1.4              | 6.2  | +4.8   | 10.1        | 11.4 | +1.3   |

*Note.* Central = credit or match. Drama. = dramatized presentation, not adjusted for coder.

**Table S4**

*Difference in Changes Under Alternative Tests*

| Outcome                       | Main test           | *p*     | Welch CI, *p*           | Permutation *p* | Range leaving out one station | Without the 360 reliability stories |
|-------------------------------|---------------------|---------|-------------------------|-----------------|-------------------------------|-------------------------------------|
| *Percentage of air time*      |                     |         |                         |                 |                               |                                     |
| Local civic affairs (H1)      | −7.4 \[−22.6, 7.8\] | .304    | \[−24.6, 9.8\], .342    | .297            | −11.4 to −3.5                 | −6.4 \[−21.7, 9.0\]                 |
| Central, credit or match (H2) | 20.3 \[16.8, 23.8\] | \< .001 | \[15.8, 24.8\], \< .001 | .001            | 19.1 to 21.3                  | 19.8 \[15.8, 23.7\]                 |
| Central, credit only          | 9.7 \[6.1, 13.3\]   | \< .001 | \[5.8, 13.6\], \< .001  | .001            | 8.9 to 10.7                   | 9.3 \[5.9, 12.6\]                   |
| Dramatized presentation (H3)  | 7.2 \[4.3, 10.1\]   | \< .001 | \[3.6, 10.8\], .003     | .001            | 6.0 to 7.8                    | 7.4 \[3.9, 11.0\]                   |
| Crime and courts              | 6.0 \[−0.7, 12.8\]  | .074    | \[−0.4, 12.4\], .063    | .076            | 4.6 to 7.5                    | 5.4 \[−1.0, 11.8\]                  |
| *Percentage of stories*       |                     |         |                         |                 |                               |                                     |
| Local civic affairs (H1)      | −8.8 \[−22.1, 4.5\] | .171    | \[−24.6, 7.0\], .222    | .159            | −12.0 to −4.9                 | −7.8 \[−21.1, 5.4\]                 |
| Central, credit or match (H2) | 22.0 \[18.1, 25.9\] | \< .001 | \[16.9, 27.1\], \< .001 | .001            | 20.7 to 23.1                  | 21.4 \[17.2, 25.6\]                 |
| Central, credit only          | 10.3 \[7.1, 13.5\]  | \< .001 | \[7.0, 13.7\], \< .001  | .001            | 9.7 to 11.2                   | 10.0 \[6.9, 13.0\]                  |
| Dramatized presentation (H3)  | 7.4 \[3.7, 11.0\]   | .001    | \[4.1, 10.6\], \< .001  | .004            | 6.8 to 8.2                    | 7.6 \[3.8, 11.4\]                   |
| Crime and courts              | 5.9 \[−0.2, 11.9\]  | .055    | \[−0.1, 11.8\], .052    | .056            | 4.7 to 7.7                    | 5.5 \[0.0, 11.1\]                   |

*Note.* Permutation tests are exact (792 arrangements); the smallest possible *p* is .001. H3 rows are not adjusted for coder; see Table S7.

No single station decides the H1 result: whichever is left out, the difference in civic coverage is not significant (smallest *p* = .125 for air time and .079 for stories). The smallest true difference the design would detect with 80% power, given the variation observed, is 21 points for civic air time and 5 points for credited central content.

#### S5. Logistic Models in Full

Models were estimated by maximum likelihood. Random effects were integrated out by adaptive Gauss–Hermite quadrature with 15 nodes per dimension.

**Table S5a**

*Local civic affairs (H1)*

| Term                       | Pooled              | Random intercept    | Random intercept and slope | Random intercept and slope, with coder |
|----------------------------|---------------------|---------------------|----------------------------|----------------------------------------|
| Constant                   | −0.89 (0.06)        | −0.90 (0.09)        | −0.90 (0.10)               | −0.92 (0.10)                           |
| Acquired                   | −0.04 (0.09)        | −0.04 (0.14)        | −0.04 (0.15)               | −0.04 (0.15)                           |
| 2025                       | 0.01 (0.08)         | 0.02 (0.08)         | 0.01 (0.20)                | 0.00 (0.20)                            |
| Acquired × 2025            | −0.48 (0.13)        | −0.48 (0.13)        | −0.52 (0.31)               | −0.48 (0.31)                           |
| Coder 2                    | –                   | –                   | –                          | 0.06 (0.07)                            |
| Coder 3                    | –                   | –                   | –                          | −0.02 (0.09)                           |
| Odds ratio, interaction    | 0.62 \[0.48, 0.80\] | 0.62 \[0.48, 0.80\] | 0.60 \[0.33, 1.09\]        | 0.62 \[0.34, 1.13\]                    |
| *p*, interaction           | \< .001             | \< .001             | .093                       | .120                                   |
| *SD* of station intercepts | –                   | 0.18                | 0.21                       | 0.21                                   |
| *SD* of station slopes     | –                   | –                   | 0.47                       | 0.47                                   |
| Log likelihood             | −3017.5             | −3008.3             | −2992.2                    | −2991.6                                |

*Note.* Coefficients with standard errors. Coder 1 is the reference.

**Table S5b**

*Central, credit or match (H2)*

| Term                       | Pooled              | Random intercept    | Random intercept and slope | Random intercept and slope, with coder |
|----------------------------|---------------------|---------------------|----------------------------|----------------------------------------|
| Constant                   | −2.92 (0.12)        | −2.92 (0.12)        | −2.92 (0.12)               | −2.85 (0.13)                           |
| Acquired                   | −0.20 (0.19)        | −0.20 (0.20)        | −0.20 (0.19)               | −0.20 (0.19)                           |
| 2025                       | 0.32 (0.15)         | 0.32 (0.15)         | 0.31 (0.16)                | 0.32 (0.16)                            |
| Acquired × 2025            | 1.85 (0.23)         | 1.85 (0.23)         | 1.86 (0.23)                | 1.81 (0.24)                            |
| Coder 2                    | –                   | –                   | –                          | −0.17 (0.13)                           |
| Coder 3                    | –                   | –                   | –                          | −0.01 (0.13)                           |
| Odds ratio, interaction    | 6.38 \[4.10, 9.92\] | 6.39 \[4.11, 9.93\] | 6.40 \[4.09, 10.00\]       | 6.11 \[3.83, 9.74\]                    |
| *p*, interaction           | \< .001             | \< .001             | \< .001                    | \< .001                                |
| *SD* of station intercepts | –                   | 0.09                | 0.05                       | 0.05                                   |
| *SD* of station slopes     | –                   | –                   | 0.06                       | 0.06                                   |
| Log likelihood             | −1504.9             | −1504.7             | −1504.6                    | −1503.6                                |

**Table S5c**

*Central, credit only*

| Term                       | Pooled              | Random intercept    | Random intercept and slope | Random intercept and slope, with coder |
|----------------------------|---------------------|---------------------|----------------------------|----------------------------------------|
| Constant                   | −3.40 (0.15)        | −3.41 (0.16)        | −3.41 (0.15)               | −3.35 (0.17)                           |
| Acquired                   | 0.01 (0.22)         | 0.01 (0.24)         | 0.01 (0.23)                | 0.01 (0.23)                            |
| 2025                       | 0.60 (0.18)         | 0.60 (0.18)         | 0.60 (0.18)                | 0.60 (0.18)                            |
| Acquired × 2025            | 1.14 (0.26)         | 1.14 (0.26)         | 1.14 (0.26)                | 1.04 (0.28)                            |
| Coder 2                    | –                   | –                   | –                          | −0.20 (0.16)                           |
| Coder 3                    | –                   | –                   | –                          | 0.07 (0.15)                            |
| Odds ratio, interaction    | 3.12 \[1.86, 5.21\] | 3.12 \[1.87, 5.23\] | 3.13 \[1.86, 5.24\]        | 2.83 \[1.65, 4.86\]                    |
| *p*, interaction           | \< .001             | \< .001             | \< .001                    | \< .001                                |
| *SD* of station intercepts | –                   | 0.14                | 0.12                       | 0.12                                   |
| *SD* of station slopes     | –                   | –                   | 0.03                       | 0.03                                   |
| Log likelihood             | −1169.8             | −1169.2             | −1169.2                    | −1167.9                                |

**Table S5d**

*Dramatized presentation (H3)*

| Term                       | Pooled              | Random intercept    | Random intercept and slope | Random intercept and slope, with coder |
|----------------------------|---------------------|---------------------|----------------------------|----------------------------------------|
| Constant                   | −2.23 (0.09)        | −2.23 (0.09)        | −2.23 (0.09)               | −2.28 (0.10)                           |
| Acquired                   | 0.20 (0.13)         | 0.20 (0.13)         | 0.20 (0.13)                | 0.21 (0.13)                            |
| 2025                       | 0.04 (0.12)         | 0.04 (0.12)         | 0.04 (0.12)                | 0.06 (0.12)                            |
| Acquired × 2025            | 0.56 (0.17)         | 0.56 (0.17)         | 0.56 (0.17)                | 0.06 (0.18)                            |
| Coder 2                    | –                   | –                   | –                          | −0.33 (0.12)                           |
| Coder 3                    | –                   | –                   | –                          | 0.70 (0.11)                            |
| Odds ratio, interaction    | 1.74 \[1.24, 2.44\] | 1.74 \[1.24, 2.44\] | 1.74 \[1.24, 2.44\]        | 1.06 \[0.74, 1.51\]                    |
| *p*, interaction           | .001                | .001                | .001                       | .753                                   |
| *SD* of station intercepts | –                   | 0.00                | 0.00                       | 0.00                                   |
| *SD* of station slopes     | –                   | –                   | 0.00                       | 0.00                                   |
| Log likelihood             | −1897.2             | −1897.2             | −1897.2                    | −1859.3                                |

**Table S5e**

*Crime and courts*

| Term                       | Pooled              | Random intercept    | Random intercept and slope | Random intercept and slope, with coder |
|----------------------------|---------------------|---------------------|----------------------------|----------------------------------------|
| Constant                   | −1.21 (0.06)        | −1.24 (0.13)        | −1.24 (0.13)               | −1.30 (0.13)                           |
| Acquired                   | 0.10 (0.09)         | 0.12 (0.20)         | 0.12 (0.20)                | 0.12 (0.20)                            |
| 2025                       | −0.14 (0.09)        | −0.14 (0.09)        | −0.15 (0.09)               | −0.15 (0.09)                           |
| Acquired × 2025            | 0.32 (0.13)         | 0.33 (0.13)         | 0.33 (0.14)                | 0.41 (0.14)                            |
| Coder 2                    | –                   | –                   | –                          | 0.17 (0.08)                            |
| Coder 3                    | –                   | –                   | –                          | −0.03 (0.09)                           |
| Odds ratio, interaction    | 1.38 \[1.06, 1.78\] | 1.39 \[1.07, 1.80\] | 1.39 \[1.07, 1.82\]        | 1.51 \[1.14, 2.00\]                    |
| *p*, interaction           | .015                | .013                | .015                       | .004                                   |
| *SD* of station intercepts | –                   | 0.31                | 0.30                       | 0.29                                   |
| *SD* of station slopes     | –                   | –                   | 0.05                       | 0.04                                   |
| Log likelihood             | −2836.9             | −2810.5             | −2810.5                    | −2807.1                                |

For civic affairs the random slope improves the model greatly (likelihood-ratio statistic = 32.2, *p* \< .001, mixture of chi-square distributions with 1 and 2 degrees of freedom). For the other outcomes it does not (all *p* \> .75), and the estimated slope variation is near zero. Wald tests in models with 12 clusters tend to be too generous, so we rest our conclusions on the station-level tests.

#### S6. Origin of Stories: Credits and Matches

The match route compares each uncredited story with the other 11 stations in the study. Before the sales no two stations shared an owner. Afterward the five acquired stations did, and no comparison station shared an owner with any other. Scripts passed among stations with one owner could therefore be detected only at the acquired stations and only in 2025. A match also does not show direction: a story made by one acquired station and reused by another is coded 1 at both.

**Table S6**

*Centrally Produced Content by Route of Detection (Percent)*

| Route                        | Share of | Acquired 2023 | Acquired 2025 | Comp. 2023 | Comp. 2025 | Difference \[95% CI\] | *p*     |
|------------------------------|----------|---------------|---------------|------------|------------|-----------------------|---------|
| Credit or match (registered) | air time | 4.3           | 26.1          | 4.8        | 6.3        | 20.3 \[16.8, 23.8\]   | \< .001 |
|                              | stories  | 4.2           | 28.0          | 5.1        | 6.9        | 22.0 \[18.1, 25.9\]   | \< .001 |
| Credit only                  | air time | 3.4           | 15.4          | 2.9        | 5.3        | 9.7 \[6.1, 13.3\]     | \< .001 |
|                              | stories  | 3.3           | 16.1          | 3.2        | 5.7        | 10.3 \[7.1, 13.5\]    | \< .001 |
| Match only                   | air time | 0.9           | 10.7          | 1.8        | 1.1        | 10.6 \[8.2, 13.0\]    | \< .001 |
|                              | stories  | 1.0           | 11.9          | 1.9        | 1.2        | 11.7 \[9.1, 14.3\]    | \< .001 |

Credits are not a perfect yardstick either. An interviewee at an acquired station said that some items now carrying the group’s name would once have come from the network, and one at a comparison station said that its owner’s material ran without a label. If owners differ in how faithfully they label shared material, the credit-only estimate is also affected, probably upward.

#### S7. Who Coded What, and What Difference It Made

Table 1 in the article shows the assignment of newscasts. We took three approaches. First, we adjusted for coder: a weighted regression of each outcome on 24 station-by-period indicators and two coder indicators gave coder-adjusted shares for each station, to which we applied the main test, adding the uncertainty in the coder terms to its variance. Second, we left out all of Coder 3’s newscasts. Third, we looked at the 360 stories that every coder had coded independently, where assignment cannot matter.

**Table S7**

*Difference in Changes Before and After Allowing for Coder*

| Outcome                       | As coded            | Adjusted for coder  | *p*     | Without Coder 3     | *p*  | Coder 3 vs. Coder 1 |
|-------------------------------|---------------------|---------------------|---------|---------------------|------|---------------------|
| *Percentage of air time*      |                     |                     |         |                     |      |                     |
| Local civic affairs (H1)      | −7.4 \[−22.6, 7.8\] | −6.2 \[−21.7, 9.2\] | .390    | −3.1 \[−15.8, 9.6\] | .599 | −1.4                |
| Central, credit or match (H2) | 20.3 \[16.8, 23.8\] | 20.5 \[16.7, 24.2\] | \< .001 | –                   | –    | −1.5                |
| Central, credit only          | 9.7 \[6.1, 13.3\]   | 9.4 \[5.6, 13.2\]   | \< .001 | 7.1 \[0.9, 13.4\]   | .030 | −0.5                |
| Dramatized presentation (H3)  | 7.2 \[4.3, 10.1\]   | 2.0 \[−1.4, 5.3\]   | .226    | −0.6 \[−4.8, 3.7\]  | .776 | +7.9                |
| Crime and courts              | 6.0 \[−0.7, 12.8\]  | 6.5 \[−0.5, 13.5\]  | .067    | 6.5 \[−2.3, 15.2\]  | .132 | +1.0                |
| *Percentage of stories*       |                     |                     |         |                     |      |                     |
| Local civic affairs (H1)      | −8.8 \[−22.1, 4.5\] | −8.1 \[−21.6, 5.4\] | .209    | −6.5 \[−15.7, 2.7\] | .148 | −0.5                |
| Central, credit or match (H2) | 22.0 \[18.1, 25.9\] | 21.6 \[17.5, 25.7\] | \< .001 | –                   | –    | +0.1                |
| Central, credit only          | 10.3 \[7.1, 13.5\]  | 9.7 \[6.3, 13.1\]   | \< .001 | 7.0 \[2.3, 11.8\]   | .008 | +0.6                |
| Dramatized presentation (H3)  | 7.4 \[3.7, 11.0\]   | 1.5 \[−2.6, 5.6\]   | .429    | −0.2 \[−4.3, 3.9\]  | .912 | +8.6                |
| Crime and courts              | 5.9 \[−0.2, 11.9\]  | 7.2 \[0.9, 13.5\]   | .029    | 8.6 \[−1.8, 18.9\]  | .094 | −0.6                |

*Note.* The last column is the adjusted difference, in points, between Coders 3 and 1 on newscasts from the same station and period.

**Table S8**

*Percentage of Stories Coded as Dramatized, by Coder*

|                                              | Acquired 2023 | Acquired 2025 | Comp. 2023 | Comp. 2025 | Difference in changes |
|----------------------------------------------|---------------|---------------|------------|------------|-----------------------|
| *All newscasts, final codes*                 |               |               |            |            |                       |
| Coder 1                                      | 10.4          | 13.4          | 9.6        | 9.6        | 3.0                   |
| Coder 2                                      | 8.3           | 4.8           | 6.6        | 8.2        | −5.1                  |
| Coder 3                                      | 21.8          | 22.4          | 16.6       | 15.9       | 1.4                   |
| *360 reliability stories, independent codes* |               |               |            |            |                       |
| Coder 1                                      | 10.8          | 10.3          | 7.6        | 5.6        | 1.5 \[−10.8, 13.9\]   |
| Coder 2                                      | 10.8          | 14.7          | 7.6        | 7.4        | 4.1 \[−9.2, 17.4\]    |
| Coder 3                                      | 20.0          | 32.4          | 12.6       | 22.2       | 2.7 \[−15.1, 20.6\]   |
| Mean of three                                | 13.8          | 19.1          | 9.2        | 11.7       | 2.8 \[−9.6, 15.2\]    |

*Note.* Pooled percentages of stories. Intervals treat the 360 stories as independent and are therefore, if anything, too narrow.

Within each coder’s own work the rise is small, absent, or reversed. The overall rise comes mainly from the larger part of acquired-station newscasts that Coder 3 coded in 2025. On the 360 common stories all estimates are compatible with no effect and with a substantial one. The adjustment assumes that each coder’s habits were the same across stations and years, which cannot be checked fully. For credited central content the effect remains in all three approaches; the estimate without Coder 3 is less precise because only 24 acquired-station newscasts from 2025 remain.

#### S8. All Nine Topics, and the Size of the News Hole

**Table S9**

*Distribution of Topics*

| Topic                                   | Acquired 2023 | Acquired 2025 | Comp. 2023 | Comp. 2025 | Difference in changes \[95% CI\] | *p*  |
|-----------------------------------------|---------------|---------------|------------|------------|----------------------------------|------|
| *Percentage of air time*                |               |               |            |            |                                  |      |
| Local civic affairs (H1)                | 31.7          | 24.6          | 32.4       | 32.7       | −7.4 \[−22.6, 7.8\]              | .304 |
| Crime and courts                        | 22.3          | 25.4          | 20.6       | 17.7       | 6.0 \[−0.7, 12.8\]               | .074 |
| Accidents, fires, disasters             | 11.2          | 11.3          | 11.6       | 10.1       | 1.6 \[−3.7, 7.0\]                | .516 |
| Health and science                      | 4.9           | 6.3           | 5.7        | 6.6        | 0.5 \[−2.5, 3.5\]                | .732 |
| Business and consumer                   | 6.9           | 7.0           | 6.5        | 6.7        | −0.2 \[−3.1, 2.6\]               | .876 |
| Human interest                          | 12.7          | 11.8          | 11.0       | 12.4       | −2.3 \[−7.2, 2.7\]               | .333 |
| State, national, international politics | 5.5           | 8.2           | 6.6        | 7.4        | 1.9 \[−3.0, 6.8\]                | .405 |
| Weather as news                         | 2.8           | 3.1           | 4.0        | 4.1        | 0.2 \[−2.6, 3.1\]                | .853 |
| Other                                   | 2.0           | 2.3           | 1.7        | 2.3        | −0.4 \[−2.6, 1.8\]               | .683 |
| *Percentage of stories*                 |               |               |            |            |                                  |      |
| Local civic affairs (H1)                | 28.3          | 19.9          | 29.1       | 29.5       | −8.8 \[−22.1, 4.5\]              | .171 |
| Crime and courts                        | 24.8          | 28.3          | 23.0       | 20.6       | 5.9 \[−0.2, 11.9\]               | .055 |
| Accidents, fires, disasters             | 11.7          | 11.9          | 12.4       | 11.4       | 1.2 \[−3.1, 5.5\]                | .545 |
| Health and science                      | 5.0           | 7.1           | 6.2        | 6.7        | 1.7 \[−1.4, 4.8\]                | .248 |
| Business and consumer                   | 7.3           | 8.3           | 6.6        | 7.3        | 0.2 \[−2.7, 3.1\]                | .864 |
| Human interest                          | 11.3          | 10.9          | 9.6        | 10.0       | −0.8 \[−5.2, 3.5\]               | .681 |
| State, national, international politics | 6.1           | 8.5           | 7.3        | 7.9        | 1.8 \[−3.2, 6.7\]                | .444 |
| Weather as news                         | 3.3           | 2.8           | 3.9        | 4.2        | −0.9 \[−3.7, 2.0\]               | .505 |
| Other                                   | 2.2           | 2.3           | 1.9        | 2.3        | −0.3 \[−2.4, 1.9\]               | .795 |

*Note.* Eight of the nine topics were not the subject of a hypothesis. Their *p* values are descriptive and are not adjusted for the number of tests.

The amount of news changed little. News time per newscast went from 636 to 615 seconds at acquired stations and from 610 to 609 at comparison stations, a difference in changes of −20 seconds \[−65, 25\]. Stories per newscast went from 11.2 to 10.8 and from 11.2 to 10.9, a difference of −0.1 \[−0.7, 0.5\].

Crime and courts is the topic that comes nearest to a difference beyond the hypotheses. Across our specifications its *p* value falls on both sides of .05: .074 for air time, .055 for stories, and, after adjustment for coder, .067 and .029 (Table S7). Given that it was not predicted, and was noticed only after the results were known, we treat it as a lead and not a finding.

#### S9. Interviews


… (the rest is in the original file)

## RMQ-2025-0417\_response\_to\_reviewers.docx

[Open the file](output/RMQ-2025-0417_response_to_reviewers.docx) · Word document, 44 KB

**Response to the Editor and Reviewers**

Manuscript RMQ-2025-0417 (masked for review). Submitted as “Bought Out, Tuned Out: Station Acquisition and the Loss of Local Civic News”; now titled “After the Sale: Station Acquisition, Shared Content, and Local Civic News at 12 Stations.”

Dear Dr. Contreras,

Thank you for your letter and for two careful reports. You asked us to say directly whether each hypothesis still stands once the unit of analysis has been dealt with. One does. One does not. One cannot be tested with our data.

| Hypothesis                                                         | Does it stand?        | Difference in changes, share of air time, 12 stations \[95% CI\]                                                                                     |
|--------------------------------------------------------------------|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| H1. Civic coverage declined more at acquired stations              | **No.**               | −7.4 points \[−22.6, 7.8\], *p* = .304. Coverage fell by more than 20 points at two acquired stations and did not fall materially at the other three |
| H2. Centrally produced content increased more at acquired stations | **Yes.**              | 20.3 points \[16.8, 23.8\], *p* \< .001 on the registered measure; 9.7 points \[6.1, 13.3\], *p* \< .001 on a stricter one                           |
| H3. Dramatized presentation increased more at acquired stations    | **Cannot be tested.** | 7.2 points \[4.3, 10.1\] as coded, but 2.0 \[−1.4, 5.3\] once we allow for who coded which newscasts. The measure’s reliability is also low          |

The random-intercept model that Reviewer 2 proposed would have let us report that all three hypotheses survived: for H1 it gives OR = 0.62, *p* \< .001, as before. We do not think that model settles the matter, for reasons given under 2.1, and we have not relied on it.

**The interviews.** We kept them, at about their former length, and changed what they do. They no longer “confirm” anything. They now show disagreement among people who work for the same buyer, and they exposed a weakness in one of our measures. Our reasons are under 1.4 and 2.5.

**Length.** The manuscript is 5,940 words with everything included, with four tables and one figure. Supporting material is in an online supplement.

##### What we corrected on our own account

In preparing the revision we went back to our registered plan and our records, and found problems that the reviewers could not have seen. We would rather you heard of them from us.

- **The registered primary outcome.** Our plan named share of air time as the primary outcome and share of stories as secondary. The first version reported only stories and did not say so. H3 was also reworded from “share of news” to “share of stories.” Both are restored (p. 8, Table 3; Supplement S1 and S2).

- **Reliability.** The coefficients in the first version came from coding sheets that the coders had revised after discussing their disagreements. We now report the independent pass. For dramatized presentation alpha falls from .83 to .52 (p. 8, Table 2; Supplement S3).

- **Who coded what.** Coders were to be assigned at random. Because archive access was cut during the work, one coder handled 75% of the 2025 newscasts from acquired stations and 18% of the rest. That coder marked dramatized presentation more than twice as often as the others on identical stories (p. 9, Table 1; Supplement S7).

- **The origin measure.** One of our two ways of detecting central content, transcript matching, could find sharing among the acquired stations more easily than among the comparison stations. We now also report on-air credits alone (p. 7; Supplement S6).

- **Confidentiality.** The first version labeled quotations with station numbers and job titles and included some personal details. Participants had been promised that this would not happen. All of it has been removed (p. 10). **We ask that the first version not be circulated further, and that the reviewers delete their copies.**

- **Two smaller points.** Of the nine missing newscasts, eight were recording failures and one did not air. And the comparison stations are themselves owned by groups, which we now say, because it bears on what the comparison means (p. 6).

The conclusions have changed accordingly, and so has the title.

#### Reviewer 1

Thank you for a generous reading. We have followed several of these suggestions. On others we came out in a different place, partly because the results have changed.

> **1.1** *The theory section moves too fast. Political economy is represented by two or three sentences on the cost of stories, and localism, which is really the heart of the paper, deserves more. The distinction between localism as a place and localism as content is a good one, and it disappears until the conclusion. I would like to see it carried through. I could imagine another 800 to 1,000 words here.*

**Response.** Done, in fewer words than you suggest because of the limit. The distinction now organizes the paper. It opens the theory section, where we separate three things that a sale might move: where a station is, where its news is made, and what the news is about (p. 3). We extended the political economy argument to ask what shared stories displace (p. 4), and the sociology of news section now explains why stations with one owner might differ. The distinction returns in the discussion (p. 15) and the conclusion. It also turned out to describe the results: more of the news was made elsewhere at all five stations, while civic coverage fell steeply at only two.

> **1.2** *The finding on dramatized presentation is the most original thing in the manuscript. We have many studies showing that ownership changes topics and very few showing that it changes form. At present it is the third of three hypotheses and gets one paragraph. I urge the authors to move it forward, develop it in the discussion, and give it a place in the title or abstract. It would also help general readers to see simple percent agreement reported for this measure next to Krippendorff’s alpha, which many of our readers do not know.*

**Response.** We wish we could. We agree that form is understudied, but this finding did not survive our checks. Before adjustment the difference was 7.2 points; allowing for coder it is 2.0 \[−1.4, 5.3\], and without the coder in question it is −0.6 \[−4.8, 3.7\] (p. 13). It would be wrong to give it more prominence. It stays third, as registered. The abstract reports it as unresolved, and the discussion draws the lesson for future studies of form (p. 16).

Percent agreement is now in Table 2 for every variable, next to alpha. For this measure it is 89% while alpha is .52. We explain the gap for general readers: most stories are not dramatized, so coders agree often without agreeing on which ones are (p. 8).

> **1.3** *The crime result should not be presented as a surprise. It follows directly from the political economy argument (crime is cheap, pictures are easy, and it travels) and belongs in the theory section as a fourth hypothesis. Readers do not need to know the order in which the authors’ ideas arrived, and the paper will read as a more coherent whole.*

**Response.** We have not done this. Our registered plan lists three hypotheses and says of the other topics, “We make no predictions about them.” To present crime as a fourth hypothesis now would tell readers that we predicted something we noticed afterward. We have dropped the language of surprise, shortened the passage, and labeled it exploratory (p. 13). At the station level the difference is 6.0 points \[−0.7, 12.8\], *p* = .074. Your account of why crime might rise is a good one, and we hope someone tests it with fresh data.

> **1.4** *The interviews are wonderful and underused. I would double the space given to them. I would also like a table that lists each participant with station number, job title, and years in the business, so that readers can connect what people say about a newsroom to the content results for the same station. That would make the integration of the two halves of the study much more convincing.*

**Response.** We cannot provide the table. Participants agreed to take part on the promise that they would be described only in general terms, and that nothing they said would be published in a way that would let a reader connect it to a particular station, including by its number. The table would do precisely that, and RMQ’s guidelines ask authors to keep to such terms. We now state the promise in the article (p. 10).

We kept the section’s length within the limit but used it differently, drawing on a wider range of people and on views that the first version left out (p. 14). The two halves are now connected at the level of the study, through what the interviews suggest about mechanism (p. 16) and about measurement (p. 14). Table S10 in the supplement gives the range of accounts on each topic.

> **1.5** *The authors are too modest about policy. With ownership limits under discussion again, a paper showing that acquisition causes the loss of civic coverage should say clearly that the rules ought to be tightened. I would end there.*

**Response.** We have gone the other way, as Reviewer 2 advises in 2.6. The paper no longer shows a general loss of civic coverage, and one company’s purchase of five stations could not support a recommendation on ownership limits in any case. We say so, and make one modest suggestion that does follow from our evidence, on disclosing where stories are made (p. 16).

#### Reviewer 2

Thank you for these comments. The first of them changed the paper.

> **2.1** *The unit of analysis. There are 5,193 stories, but they come from 12 stations, and it is stations that were bought. Stories from the same station resemble each other. Treating them as independent overstates the evidence. The models should be re-estimated as multilevel logistic regressions, with stories nested in stations and a random intercept for station. I expect that the main findings will hold, and if they do I will consider this point settled.*

**Response.** You are right about the problem, and we estimated the model you describe. The findings do hold in it (Table 4). For H1 the odds ratio is 0.62 \[0.48, 0.80\], against 0.62 \[0.48, 0.80\] in the pooled model. But we do not think that settles the point, and we would be taking advantage of your offer if we left it there.

A random intercept lets stations differ in their usual level of civic coverage. It does not let them differ in how much they changed, and the effect of a sale is a matter of change. Such a model still treats each story as separate evidence about the sale. When we add a random slope for period, the fit for civic coverage improves sharply (*p* \< .001) and the interval widens to include no effect: 0.60 \[0.33, 1.09\], *p* = .093. The most direct test uses one observation per station, the change from 2023 to 2025, and compares five with seven. That is now our main analysis, confirmed by exact permutation tests (p. 9; Table 3). By it H1 is not supported and H2 is. H3 passes this test as coded but fails for another reason, the coder problem described above.

Figure 1 shows all 12 stations, so that readers can see why H1 fails: the decline comes from two stations, and one comparison station also fell by 16 points. We are careful not to claim the opposite. The interval for H1 is wide, and the design would reliably detect only a difference of about 21 points (p. 12).

> **2.2** *The text argues in places that an effect is present because a change is significant at the acquired stations and not significant at the comparison stations. That is not a test of the difference. Please rest the argument on the comparison of changes, with confidence intervals.*

**Response.** Agreed. The separate chi-square tests are gone. Every result rests on the difference in changes, with a 95% confidence interval (p. 11 onward; Tables 3 and 4).

> **2.3** *The share of stories is an odd measure of how much attention a newscast gives to something. A 20-second reader and a two-minute package count the same. Do the results hold for air time?*

**Response.** The answers are the same for air time and for stories on all three hypotheses (Table 3). Air time should have been there from the start, since it was our registered primary outcome. It now leads, and stories are secondary. One interviewee pointed to something that neither measure catches, more meetings covered but less follow-up, and we report that too (p. 14).

> **2.4** *The paragraph on reliability is thin. Please report a coefficient with a confidence interval for each variable used in a hypothesis test, and say how and when the test was carried out.*

**Response.** Done (p. 8, Table 2). Three coders independently coded a random 360 stories (6.9%) from June 9 to 13, 2025, before the main coding. Alpha was .88 \[.82, .92\] for civic affairs, .93 \[.87, .99\] for credited central content, and .52 \[.40, .62\] for dramatized presentation. Transcript matching was done by software and has no coefficient. Writing this paragraph properly is how we found that the coefficients in the first version were computed after discussion. Both sets are in Supplement S3. There was no second independent test, which we list as a limitation.

> **2.5** *I would cut the interviews. Eleven conversations, recruited partly through personal contacts, cannot “confirm” a statistical result, and every quotation in the paper points the same way, which in my experience is not how interviews go. The space would be better spent on method.*

**Response.** You were right about the quotations. The ones we had printed all agreed with one another, and the fuller material does not. Reading all of the material again, we found people at acquired stations who said that nothing had changed, that they still ran their own desk, or that they covered more meetings than before, and people at comparison stations who described cuts without any sale. They are now in the paper (p. 14 and following), along with how people were recruited: seven by email and four through people the team knew or was introduced to (p. 10).

We removed “confirm” and the claim that the interviews supply the mechanism. We kept the section because it now earns its place. It offers a possible reason why stations with one owner diverged, which we put forward only as a hypothesis, and it showed us that our measure of central content depends on how faithfully owners label it (p. 14). The method section has grown as well.

> **2.6** *The causal language is too strong throughout. One company bought these five stations. The study can speak to what happened after that company bought them. It cannot speak to “consolidation.” The policy paragraph in particular goes well beyond the evidence.*

**Response.** Agreed. The old title, with its “loss of local civic news,” is gone, and so are the claims about consolidation. We describe what followed these sales. The limitations now say that the stations were not sold at random and that one spring before and after cannot show whether the groups were already diverging (p. 17). Since the comparison stations also belong to groups, the study does not compare group ownership with its absence, and we say that too (p. 6). The policy paragraph has been rewritten (p. 16).

> **2.7** *Martin and McCrain (2019) had several hundred stations. The authors should say what 12 stations can show that theirs could not, and what it cannot.*

**Response.** Added in the literature review (p. 5) and taken up again in the discussion (p. 16). In brief, close coding of 12 stations can show who made a story, how it was presented, civic matters beyond politics, and how far stations with one buyer differ. It cannot estimate an average effect with any precision or speak for other owners and regions. We no longer say that we extend their findings.

We are grateful to you and to both reviewers. The paper claims less than it did, and we think that what it claims is sound.

Sincerely,

The authors

## RMQ-2025-0417\_revised\_manuscript.docx

[Open the file](output/RMQ-2025-0417_revised_manuscript.docx) · Word document, 148 KB

Manuscript RMQ-2025-0417, revised (masked for review)

Word count: 5,940 (abstract, text, references, tables, and figure)

**After the Sale: Station Acquisition, Shared Content, and Local Civic News at 12 Stations**

**Abstract**

When a local television station changes hands, what happens to the news? We compared 5,193 stories from 471 evening newscasts on 12 southeastern stations before and after one group bought five of them. Treating the station as the unit of analysis, we tested three preregistered hypotheses. Centrally produced content grew more at acquired stations, by 20.3 percentage points of air time, 95% CI \[16.8, 23.8\], or 9.7 \[6.1, 13.3\] counting only on-air credits. Local civic coverage fell steeply at two acquired stations but not at the other three; the average difference, −7.4 points \[−22.6, 7.8\], was too uncertain to support the hypothesis. An apparent rise in dramatized presentation could not be separated from coder differences. Eleven interviewees gave differing accounts of who now chooses stories. The sales were followed by a clear change in where news was made, but not by a general loss of civic news.

*Keywords:* local television news, media ownership, localism, content analysis, dramatized presentation, newsroom sociology

**After the Sale: Station Acquisition, Shared Content, and Local Civic News at 12 Stations**

A local newscast is a promise about attention. It tells the people of a place that someone has spent the day watching what happens there: the county commission, the school board, the rezoning hearing that was moved to Tuesday. When the station that makes the newscast is sold, the studio usually stays where it was, and so does the transmitter. Whether the attention stays is another matter.

This article asks what happened to the news after one set of sales. Local television remains one of the most widely used sources of news in the United States, and in many smaller communities it has outlasted the newspaper (Abernathy, 2020). Critics have argued for decades that group ownership thins out local reporting (Bagdikian, 2004; Klinenberg, 2007; McChesney, 2004). Owners have answered, for about as long, that scale pays for journalism a stand-alone station could never afford. The argument has tended to run ahead of the evidence, in part because good evidence requires seeing a station before and after it is sold, alongside stations that were not.

In the spring of 2023, for an unrelated teaching project, we began recording evening newscasts at 12 stations in small and mid-sized southeastern markets. Over the following months five of the 12 were bought, from five different sellers, by the same group. We returned to all 12 in the spring of 2025, coded what had aired in both periods, and interviewed people who worked in the newsrooms. The design follows the same stations through a sale. But what was sold was five stations, not five thousand stories, and the evidence can be no larger than that.

#### Localism as Place and Localism as Content

Localism has been a stated aim of American broadcast regulation from its beginning. Licenses are granted to serve particular communities, and the expectation that a licensee will attend to those communities has survived several generations of rule changes, if not always in robust form (Napoli, 2001). The term has carried at least two meanings. In one, localism is a matter of *place*: where a station is and who holds the license. In the other, it is a matter of *content*: what the station puts on the air. Policy has generally regulated the first in the hope of securing the second.

That hope rests on a chain of assumptions. A station located in a community will make its news there. News made there will be about the place, and some of it will concern the community’s public business. A sale to a distant group leaves the first link alone, since the address and the license do not move. It puts the others in question, and they need not give way together. A station might take finished stories from elsewhere and still send someone to the commission meeting, using one to pay for the other. It might make all its own news and ignore the commission. We therefore treat where news is made and what it is about as separate questions.

The second question matters because the content of local news has consequences. Where local political coverage is thin, citizens know less about their representatives and take less part in choosing them (Hayes & Lawless, 2015, 2021). The loss of local newspapers has been linked to lower civic engagement (Shaker, 2014), less competitive mayoral races (Rubado & Jennings, 2020), and more polarized voting (Darr et al., 2018). Most of this work concerns newspapers. But local television draws on the same civic raw material, the meetings and budgets and hearings of local government, and where the newspaper has closed or shrunk, it may be the last newsroom of any size that sends someone to the meeting.

It does not always do so. Civic affairs have long competed, often unsuccessfully, with crime, accidents, and human interest (Kaniss, 1991; McManus, 1994; Rosenstiel et al., 2007). Assignment editors weigh the likely audience, the availability of pictures, and the number of crews on hand, and stories about institutions do poorly on all three (Berkowitz, 1990). Belt and Just (2008) argued that this is a choice and not a fate: stations that invest in substantive local reporting are not punished for it in the ratings. If it is a choice, it matters who is making it.

#### Ownership and Content

Two bodies of theory lead us to expect that a change of owner will change the news. The first is the political economy of communication, which treats news as the product of firms and asks how the structure of ownership shapes what those firms find it worthwhile to make (Mosco, 2009). From this standpoint the purchase of a station by a group is a reorganization of production. The group has an interest in spreading the fixed cost of a story over as many stations as it can. A health segment can be spread easily. A story about one county’s commission cannot be spread at all. Hamilton (2004) made the related point that the supply of news depends on who values it, what they will pay, and what it costs to reach them. Local civic reporting is expensive per viewer, and its benefits fall largely on people who did not pay for it.

The logic is firmer about shared content than about civic coverage. It predicts that a group will distribute what can be distributed. What happens next depends on what the shared story displaces and on where the savings go. If it takes the place of a local story, or if the reporter’s position is cut, civic coverage should fall. If it takes the place of a car crash from another state, it may not.

The second body of theory, the sociology of news, looks inside the organization. Story selection follows from routines, from the division of labor, and from the location of authority within the newsroom (Gans, 1979; Tuchman, 1978). Shoemaker and Reese (2014) described these as nested levels of influence, with the organization and its owners setting the bounds within which routines operate. If an acquisition moves the authority to assign stories out of the building, the routines that once brought a reporter to the school board may not survive the move. The same reasoning implies that stations bought by one owner could fare differently if authority moves at some and stays at others.

The empirical record is mixed. Dunaway (2008) found that corporate ownership and market context were associated with less substantive campaign coverage. Yanich (2014) documented extensive duplication in markets where stations shared services. The strongest causal evidence comes from Martin and McCrain (2019), who found that stations bought by a large national group increased their coverage of national politics at the expense of local politics relative to other stations in the same markets. With transcripts from several hundred stations, they could estimate an average effect with a precision we cannot approach. Twelve stations watched closely can show other things: who made a story, how it looked and sounded, civic matters well beyond politics, and how far stations with the same buyer differ from one another. They cannot show what acquisitions do on average across owners and regions.

#### Dramatized Presentation

Ownership may also affect form. Concern about sensationalism in television news was long pursued through topic: crime was sensational and government was not (Slattery & Hakanen, 1994). Slattery et al. (2001) showed that sensational treatment could migrate into public affairs reporting. Grabe et al. (2001) separated the content of sensational news from the “bells and whistles” that package it, such as music, slow motion, sound effects, and an urgent vocal delivery. Experimental work suggests that such packaging affects how viewers process and evaluate a story (Grabe et al., 2000). Groups commonly standardize graphics, promotion, and presentation across their properties, and a style that holds viewers in one market can be shipped to the next at little cost. If market pressure favors dramatic treatment (McManus, 1994), an owner with more capacity to act on that pressure should produce more of it.

#### Hypotheses

We preregistered three hypotheses and no others.

> H1: Coverage of local civic affairs will decline more at acquired stations than at comparison stations.
>
> H2: The use of centrally produced content will increase more at acquired stations than at comparison stations.
>
> H3: The share of news with dramatized presentation will increase more at acquired stations than at comparison stations.

The plan also said that we would describe the other topics and made no predictions about them.

#### Method

##### Design and Sample

The study combines a content analysis of newscasts recorded before and after the acquisitions with interviews of newsroom employees (Creswell & Plano Clark, 2018). Hypotheses, measures, and tests were registered in May 2025, before any story was coded (Nosek et al., 2018). The plan, with identifying details removed, and every departure from it are in the supplement (Sections S1 and S2).

The 12 stations are in 12 different markets, ranked between 51 and 210 by size, in four southeastern states. The five acquired stations were purchased by one group in separate transactions that closed between September 2023 and May 2024. The seven comparison stations kept the same owner throughout. They are not independents: their owners held from 2 to 64 other stations by 2025. The comparison is thus between stations that changed hands and stations that did not, and not between group ownership and its absence.

For each station we drew two constructed weeks of weekday newscasts from February 6 to May 19, 2023, and two from February 3 to May 16, 2025 (Riffe et al., 1993, 1996). On each sampled day we took the early-evening and the late newscast, for a design of 480. Eight were lost to recording failures and one did not air, leaving 471. The unit of coding was the news story. Weather forecasts, sports segments, teases, and commercials were excluded. Seven stories were dropped because the recording cut out before the topic could be judged. The final sample contains 5,193 stories and about 81 hours of news (Table 1).

**Table 1**

*Sample and Assignment of Newscasts to Coders*

| Station group and period      | Newscasts | Stories | Coder 1 | Coder 2 | Coder 3 |
|-------------------------------|-----------|---------|---------|---------|---------|
| Acquired (5 stations), 2023   | 99        | 1,106   | 42      | 39      | 18      |
| Acquired, 2025                | 97        | 1,048   | 14      | 10      | 73      |
| Comparison (7 stations), 2023 | 136       | 1,519   | 58      | 54      | 24      |
| Comparison, 2025              | 139       | 1,520   | 58      | 56      | 25      |
| Total                         | 471       | 5,193   | 172     | 159     | 140     |

*Note.* Coder columns show newscasts.

##### Measures

*Local civic affairs* (H1) comprises stories about the institutions and public decisions of the station’s own coverage area: city and county government, schools and school boards, local elections, public services, and local planning and taxation. It is one of nine topics.

*Centrally produced* stories (H2) were made outside the station by its owner, a network or news service, or another station. A story qualified in either of two ways. Coders recorded an on-air *credit*, such as a sign-off, graphic, or microphone flag. For stories without one, software compared the script with transcripts from the other 11 stations for seven days on either side and counted a *match* if at least 80% of the words agreed. The second route is not even-handed. After the sales each acquired station had four sister stations among the 11, whereas no comparison station shared an owner with any other. A script passed between sister stations could be caught at the first group and not at the second. A match also cannot show which station made the story. We therefore report the registered measure (credit or match) and, as a stricter test, credit alone.

*Dramatized presentation* (H3) required at least two of six features: music under the story; slow motion or repeated footage; a breaking or alert banner on a story that was not breaking; sound effects; markedly urgent vocal delivery; and emotive description by the reporter or anchor (adapted from Grabe et al., 2001).

For each characteristic the registered primary outcome is its share of news *air time*, in seconds. Its share of *stories* is secondary.

##### Coding and Reliability

Three trained student coders worked from a written codebook. Before the main coding, from June 9 to 13, 2025, each independently coded the same 360 stories (6.9%), a simple random draw from all newscasts in both periods. Table 2 reports Krippendorff’s alpha for that pass (Hayes & Krippendorff, 2007), with 95% confidence intervals from 5,000 bootstrap samples of stories. Agreement was good for civic affairs and crime and very good for credits. For dramatized presentation it was poor, α = .52 \[.40, .62\], below even the .667 that Krippendorff (2019) sets as the floor for tentative conclusions. Percent agreement on that measure, 89%, looks better than it is: because most stories are not dramatized, coders who agreed on nothing but that would still agree most of the time. The disagreement had a direction. On the same 360 stories Coders 1 and 2 marked 8% and 9% as dramatized, and Coder 3 marked 21%.

**Table 2**

*Intercoder Reliability, Independent Coding of 360 Stories by Three Coders*

| Variable                     | Krippendorff’s α \[95% CI\] | Agreement (%) | Coder 1 (%) | Coder 2 (%) | Coder 3 (%) |
|------------------------------|-----------------------------|---------------|-------------|-------------|-------------|
| Local civic affairs (H1)     | .88 \[.82, .92\]            | 95.7          | 21.4        | 22.5        | 21.7        |
| Central, on-air credit (H2)  | .93 \[.87, .99\]            | 99.1          | 8.1         | 7.8         | 7.2         |
| Dramatized presentation (H3) | .52 \[.40, .62\]            | 89.3          | 8.1         | 9.4         | 20.6        |
| Crime and courts             | .81 \[.74, .86\]            | 93.7          | 20.6        | 20.3        | 20.0        |
| Topic, nine categories       | .83 \[.79, .86\]            | 85.5          | –           | –           | –           |

*Note.* Agreement is the mean of the three coder pairs. Coder columns show the percentage of the 360 stories each coder assigned to the category. Transcript matching was done by software and was not part of the test.

The coders then met, discussed their disagreements, and revised their sheets. Alpha on the revised sheets is higher (.83 for dramatized presentation), but it measures agreement after discussion and is not evidence of reliability (Krippendorff, 2019; Lacy et al., 2015). No second independent test was run.

The plan called for newscasts to be assigned to coders at random. Midway through, access to the archive that held the 2025 recordings of the acquired stations was cut to one user, and Coder 3 took over that set. Coder 3 therefore coded 73 of the 97 acquired-station newscasts from 2025 (75%) but only 18% of the newscasts in each of the other three cells (Table 1). Any habit peculiar to Coder 3 would look like an effect of the sales. We test for this below.

##### Analysis

Stories from one station resemble each other, and it was stations that were bought. Our main test therefore uses 12 observations: each station’s change, in percentage points, from 2023 to 2025. We compare the mean change of the five acquired stations with that of the seven comparison stations by a two-sample *t* test with 10 degrees of freedom, which is the group-by-period interaction we registered, tested at the level at which the sales occurred (Bertrand et al., 2004; Donald & Lang, 2007). Because the numbers are small, we confirmed each result with an exact permutation test across all 792 ways of choosing five stations from 12.

We also estimated logistic regressions on stories: pooled, with a random intercept for station, and with a random intercept and a random slope for period. The distinction between the last two matters. A random intercept allows stations to differ in their usual level of civic news. It does not allow them to differ in how much they *changed*, and so it still treats each story as separate evidence about the effect of a sale. The random slope removes that assumption. All tests are two-tailed at α = .05, without adjustment across the three hypotheses, as registered.

##### Interviews

Between June 17 and July 18, 2025, we interviewed 11 people from the sampled newsrooms, eight at acquired stations and three at comparison stations. Seven were recruited by email to the newsroom and four through people the research team knew or was introduced to. Interviews covered who decides on stories, civic coverage, shared content, staffing, and style, and lasted 34 to 71 minutes (*Mdn* = 49). They were recorded and transcribed. We analyzed them thematically (Braun & Clarke, 2006), sorting passages by topic and looking in each for accounts that contradicted the common one. Some participants worked together, so their accounts are not independent. The interviews were planned to show how story selection works and not to test the hypotheses.

Participants were promised that nothing they said would be connected to a particular station, even by number. We therefore describe them only as managers or journalists at acquired or comparison stations, and we do not say how any account compares with the content results for that person’s station. An institutional review board approved the study.

#### Results

Table 3 gives the main tests, Figure 1 the change at each station, and Table 4 the logistic models.

**Table 3**

*Share of News With Each Characteristic and Difference in Changes Between Station Groups*

| Outcome                             | Acquired 2023 | Acquired 2025 | Comp. 2023 | Comp. 2025 | Difference in changes \[95% CI\] | *p*     |
|-------------------------------------|---------------|---------------|------------|------------|----------------------------------|---------|
| *Percentage of air time (primary)*  |               |               |            |            |                                  |         |
| Local civic affairs (H1)            | 31.7          | 24.6          | 32.4       | 32.7       | −7.4 \[−22.6, 7.8\]              | .304    |
| Central, credit or match (H2)       | 4.3           | 26.1          | 4.8        | 6.3        | 20.3 \[16.8, 23.8\]              | \< .001 |
| Central, credit only                | 3.4           | 15.4          | 2.9        | 5.3        | 9.7 \[6.1, 13.3\]                | \< .001 |
| Dramatized presentation (H3)        | 10.2          | 17.3          | 10.0       | 9.8        | 7.2 \[4.3, 10.1\]                | \< .001 |
| adjusted for coder                  |               |               |            |            | 2.0 \[−1.4, 5.3\]                | .226    |
| Crime and courts (exploratory)      | 22.3          | 25.4          | 20.6       | 17.7       | 6.0 \[−0.7, 12.8\]               | .074    |
| *Percentage of stories (secondary)* |               |               |            |            |                                  |         |
| Local civic affairs (H1)            | 28.3          | 19.9          | 29.1       | 29.5       | −8.8 \[−22.1, 4.5\]              | .171    |
| Central, credit or match (H2)       | 4.2           | 28.0          | 5.1        | 6.9        | 22.0 \[18.1, 25.9\]              | \< .001 |
| Central, credit only                | 3.3           | 16.1          | 3.2        | 5.7        | 10.3 \[7.1, 13.5\]               | \< .001 |
| Dramatized presentation (H3)        | 11.7          | 19.4          | 9.8        | 10.1       | 7.4 \[3.7, 11.0\]                | .001    |
| adjusted for coder                  |               |               |            |            | 1.5 \[−2.6, 5.6\]                | .429    |
| Crime and courts (exploratory)      | 24.8          | 28.3          | 23.0       | 20.6       | 5.9 \[−0.2, 11.9\]               | .055    |

*Note.* *N* = 12 stations. Group figures are means of station percentages. Differences are in percentage points, acquired minus comparison; *t*(10) tests.

##### Local Civic Affairs (H1)

H1 was not supported. Civic affairs fell from 31.7% to 24.6% of air time at acquired stations and stood at 32.4% and 32.7% at comparison stations. The difference in changes, −7.4 percentage points, is in the predicted direction, but its confidence interval runs from a large loss to a moderate gain, 95% CI \[−22.6, 7.8\], *t*(10) = −1.08, *p* = .304. The share of stories gives the same answer, −8.8 points \[−22.1, 4.5\], *t*(10) = −1.47, *p* = .171.

Figure 1 shows why. At two acquired stations civic coverage collapsed, by 22.8 and 20.5 points. At two others it barely moved (−1.3 and +0.2), and at the fifth it rose by 8.9. Comparison stations also moved in both directions, from −16.0 to +13.7. The losses at two stations were large. They do not establish that acquisition was the reason, because one station that was not sold lost 16 points, and they were not the general experience of the stations this group bought.

The models in Table 4 agree. Adding a random intercept changes almost nothing, OR = 0.62, 95% CI \[0.48, 0.80\], *p* \< .001. But the changes varied widely from station to station (likelihood-ratio test of the random slope, *p* \< .001), and once the model allows for that the interval includes no effect, OR = 0.60 \[0.33, 1.09\], *p* = .093. The result is not evidence of no effect. With this much variation, 12 stations would reliably detect only a difference of about 21 points (80% power).

**Figure 1**

*Change in Share of Air Time at Each Station, 2023 to 2025*

(picture: Dot plot in three panels showing the change in each station’s share of air time. Civic affairs: two acquired stations fell more than 20 points, the other three range from −1.3 to 8.9; comparison stations range from −16.0 to 13.7. Central content, credit only: all five acquired stations rose by more than any comparison station. Dramatized presentation: all acquired stations rose before adjustment for coder.)

*Note.* Each symbol is one station; bars are group means.

##### Centrally Produced Content (H2)

H2 was supported. On the registered measure, centrally produced news rose from 4.3% to 26.1% of air time at acquired stations and from 4.8% to 6.3% at comparison stations, a difference in changes of 20.3 points, 95% CI \[16.8, 23.8\], *t*(10) = 13.08, *p* \< .001. As explained above, transcript matching favors this result. Counting on-air credits alone halves the estimate and leaves the conclusion intact: 3.4% to 15.4% against 2.9% to 5.3%, a difference of 9.7 points \[6.1, 13.3\], *t*(10) = 6.00, *p* \< .001. On either measure every acquired station increased by more than any comparison station. Results were similar for stories, in all three models, and after adjustment for coder (Section S7).

**Table 4**

*Odds Ratios for the Group-by-Period Interaction in Three Logistic Models*

| Outcome                       | Pooled stories      | Random intercept    | Random intercept and period slope |
|-------------------------------|---------------------|---------------------|-----------------------------------|
| Local civic affairs (H1)      | 0.62 \[0.48, 0.80\] | 0.62 \[0.48, 0.80\] | 0.60 \[0.33, 1.09\]               |
| Central, credit or match (H2) | 6.38 \[4.10, 9.92\] | 6.39 \[4.11, 9.93\] | 6.40 \[4.09, 10.00\]              |
| Central, credit only          | 3.12 \[1.86, 5.21\] | 3.12 \[1.87, 5.23\] | 3.13 \[1.86, 5.24\]               |
| Dramatized presentation (H3)  | 1.74 \[1.24, 2.44\] | 1.74 \[1.24, 2.44\] | 1.74 \[1.24, 2.44\]               |
| with terms for coder          | 1.06 \[0.74, 1.51\] | 1.06 \[0.74, 1.51\] | 1.06 \[0.74, 1.51\]               |

*Note.* *N* = 5,193 stories in 12 stations. 95% CIs in brackets. For H3 the estimated station variances were zero, so the three models coincide. Full results are in Section S5.

##### Dramatized Presentation (H3)

H3 could not be properly tested, and we do not claim support for it. As coded, dramatized presentation rose from 10.2% to 17.3% of air time at acquired stations and was flat at comparison stations, a difference of 7.2 points, 95% CI \[4.3, 10.1\], *t*(10) = 5.53, *p* \< .001. On its face this is a strong result. But the coder who marked dramatized presentation more than twice as often as the others on identical stories also coded three-quarters of the 2025 newscasts from acquired stations. When we adjusted for coder, the difference shrank to 2.0 points \[−1.4, 5.3\], *t*(10) = 1.29, *p* = .226. Without Coder 3’s newscasts it was −0.6 points \[−4.8, 3.7\], *p* = .776. In the logistic model the odds ratio fell from 1.74 to 1.06 (Table 4). A modest increase remains possible, but our data cannot tell it from a difference between coders. The same adjustment did not change the conclusion for H1 or H2 (Section S7).

##### Other Topics (Exploratory)

We made no predictions about other topics. In the pooled story-level analysis crime and courts appeared to rise at acquired stations relative to the others, OR = 1.38 \[1.06, 1.78\], *p* = .015. At the station level the difference was 6.0 points of air time, 95% CI \[−0.7, 12.8\], *p* = .074. It is one of eight topics we examined without a hypothesis, and we offer it for others to test (Section S8).

##### Inside the Newsroom

The interviews show how differently the same buyer’s arrival was experienced and what the measures miss.

**Who decides.** Some people at acquired stations said that control over assignments had left the building. “My assignments come in a shared document from people I have met once,” said one. “They’re nice” (journalist, acquired station). Others at acquired stations said that nothing of the kind had happened: “My desk is my desk. They’ve been clear about that and so have I” (manager, acquired station).

**Going to the meeting.** Accounts of civic coverage divided as well. Some described ideas about local government that were turned down for want of pictures or sent up the line without an answer. Another said of civic coverage, “Honestly? No difference” (manager, acquired station). Others reported going to more meetings than before, though going was not the whole of it: “I’d say we do the meetings more and the follow-up less” (journalist, acquired station). A share of air time cannot register that distinction. People at comparison stations, too, variously described coverage of local government that had grown, held steady, or shrunk.

**What fills the slot.** People at acquired stations described shared stories as routine, and few called them bad. “They’re better shot than what we’d do. They’re just not about here” (manager, acquired station). Another saw a trade: “If it buys me one reporter for one day, I’ll take it” (manager, acquired station). Two managers also cast light on our measure. At an acquired station, some shared material “isn’t as new as it looks, it just has our group’s name on it now.” At a comparison station, the owner’s content ran too: “It just doesn’t come with a sticker on it.” If the buyer labels its stories more faithfully than other owners do, even our stricter estimate of H2 is too high.

**Other explanations.** Not everyone blamed or credited the owner. “You want to know why there’s less from the courthouse,” said one, pointing to lost positions, “start there, honestly, before you start with who owns us” (journalist, acquired station). A manager at a comparison station explained a cutback in similar terms: “Nobody bought us. We just ran out of people.” And on style, no one described a marked change. “I don’t think we got louder,” one said. “I’ve gone back and watched old shows. We were plenty loud before” (journalist, acquired station).

#### Discussion

Five stations were sold to the same company, and a year or so later more of their news was made somewhere else. That much is clear: it held at every one of the five, by either measure of origin, by air time or by stories. Two of the five also lost much of their coverage of local civic affairs. The other three did not, and the average difference from the comparison stations is too uncertain to support a general claim. Whether the news became more dramatic, we cannot say.

These results bear on the two meanings of localism. Localism as place survived the sales by definition. Localism as content did not respond as a single thing. The production of news moved outward at all five stations. Its civic subject matter held at three. That news made elsewhere will crowd out news about here describes some of these stations and not others. Researchers should measure the origin of a story and its subject separately, because the first can change a good deal without the second.

The pattern also suggests how the two theories fit together. Political economy explains why a group would spread the cost of a story over many stations (Hamilton, 2004; Mosco, 2009), and the part of its argument that concerns sharing fared well here. What sharing does to civic coverage depends on something the theory leaves open: whether the shared story replaces the council meeting or the distant car crash, and whether anyone remains with the authority and the staff to send a reporter. That is the territory of the sociology of news (Gans, 1979; Shoemaker & Reese, 2014). Our interviewees differed on this point. Some had lost the desk and some had kept it, under one owner. It is a reasonable hypothesis that the fate of the assignment desk decides the fate of civic coverage after a sale. We have not tested it. A study that recorded, with consent, where assignment authority sat at each station could.

The findings complement those of Martin and McCrain (2019). Their large sample showed an average shift from local to national politics under a different buyer. Our small one shows a wide spread and an uncertain average, in a broader category of civic news, under another. The two are compatible: effects may differ by owner, and an average can be real while many stations depart from it.

The dramatization result carries a lesson about method. Form deserves study. But judgments such as “markedly urgent” are hard to make consistently, and in our study that difficulty met an uneven assignment of coders and produced what looked like a finding. Future work should code each production feature separately, retest reliability after training, and keep coders balanced across groups and periods to the end.

What follows for policy is limited. One company’s purchase of five stations cannot show what consolidation does, and it does not tell regulators whether ownership limits should be tighter or looser. It does suggest a question. Policy has tended to regulate where a station is and to hope for the rest. Here the address stayed the same while the origin of the news changed, and neither viewers nor researchers could always tell, because some of it carried no credit. Plain disclosure of where a story was made would be useful evidence whichever side of the ownership debate it favored.

#### Limitations and Future Research

The study has one buyer, one region, and 12 stations. Stations were not sold at random, and whatever attracted the buyer may also have shaped their news. With one spring before the sales and one after, we cannot check whether the groups were already on different paths or whether the changes will last. The comparison stations have group owners of their own. Civic coverage may have moved online or to the morning news. Central stories rewritten by station staff without credit escaped both our measures. Coder assignment was unbalanced in the cell that mattered most, and reliability was not retested after training. The interviews were few, and some participants were recruited through acquaintance. Future work should follow more stations, sold to several owners, over more years.

#### Conclusion

Debates about media ownership often turn on what might happen. This study describes what did, at five stations after one company bought them. The studios and transmitters stayed where they were. More of the news came from somewhere else. At two stations much of the attention to local public business went as well; at three it did not. A sale can change where the news is made without settling what it will be about. What does settle it is the question we would most like to see studied next.

#### Data Availability

The coded stories, with station numbers and air dates removed, and the analysis code will be deposited in a public archive on publication. Recordings are under copyright. Interview transcripts will not be shared, because participants were promised that they would be seen only by the research team.

#### References

Abernathy, P. M. (2020). *News deserts and ghost newspapers: Will local news survive?* University of North Carolina Press.

Bagdikian, B. H. (2004). *The new media monopoly*. Beacon Press.

Belt, T. L., & Just, M. R. (2008). The local news story: Is quality a choice? *Political Communication, 25*(2), 194–215.

Berkowitz, D. (1990). Refining the gatekeeping metaphor for local television news. *Journal of Broadcasting & Electronic Media, 34*(1), 55–68.

Bertrand, M., Duflo, E., & Mullainathan, S. (2004). How much should we trust differences-in-differences estimates? *The Quarterly Journal of Economics*, *119*(1), 249–275.

Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology, 3*(2), 77–101.

Creswell, J. W., & Plano Clark, V. L. (2018). *Designing and conducting mixed methods research* (3rd ed.). Sage.

Darr, J. P., Hitt, M. P., & Dunaway, J. L. (2018). Newspaper closures polarize voting behavior. *Journal of Communication, 68*(6), 1007–1028.

Donald, S. G., & Lang, K. (2007). Inference with difference-in-differences and other panel data. *The Review of Economics and Statistics*, *89*(2), 221–233.

Dunaway, J. (2008). Markets, ownership, and the quality of campaign news coverage. *The Journal of Politics, 70*(4), 1193–1202.

Gans, H. J. (1979). *Deciding what’s news: A study of CBS Evening News, NBC Nightly News, Newsweek, and Time*. Pantheon Books.

Grabe, M. E., Zhou, S., & Barnett, B. (2001). Explicating sensationalism in television news: Content and the bells and whistles of form. *Journal of Broadcasting & Electronic Media, 45*(4), 635–655.

Grabe, M. E., Zhou, S., Lang, A., & Bolls, P. D. (2000). Packaging television news: The effects of tabloid on information processing and evaluative responses. *Journal of Broadcasting & Electronic Media, 44*(4), 581–598.

Hamilton, J. T. (2004). *All the news that’s fit to sell: How the market transforms information into news*. Princeton University Press.

Hayes, A. F., & Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures, 1*(1), 77–89.

Hayes, D., & Lawless, J. L. (2015). As local news goes, so goes citizen engagement: Media, knowledge, and participation in US House elections. *The Journal of Politics, 77*(2), 447–462.

Hayes, D., & Lawless, J. L. (2021). *News hole: The demise of local journalism and political engagement*. Cambridge University Press.

Kaniss, P. (1991). *Making local news*. University of Chicago Press.

Klinenberg, E. (2007). *Fighting for air: The battle to control America’s media*. Metropolitan Books.

Krippendorff, K. (2019). *Content analysis: An introduction to its methodology* (4th ed.). Sage.

Lacy, S., Watson, B. R., Riffe, D., & Lovejoy, J. (2015). Issues and best practices in content analysis. *Journalism & Mass Communication Quarterly*, *92*(4), 791–811.

Martin, G. J., & McCrain, J. (2019). Local news and national politics. *American Political Science Review, 113*(2), 372–384.

McChesney, R. W. (2004). *The problem of the media: U.S. communication politics in the twenty-first century*. Monthly Review Press.

McManus, J. H. (1994). *Market-driven journalism: Let the citizen beware?* Sage.

Mosco, V. (2009). *The political economy of communication* (2nd ed.). Sage.

Napoli, P. M. (2001). *Foundations of communications policy: Principles and process in the regulation of electronic media*. Hampton Press.

Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences, 115*(11), 2600–2606.

Riffe, D., Aust, C. F., & Lacy, S. R. (1993). The effectiveness of random, consecutive day and constructed week sampling in newspaper content analysis. *Journalism Quarterly, 70*(1), 133–139.

Riffe, D., Lacy, S., Nagovan, J., & Burkum, L. (1996). The effectiveness of simple and stratified random sampling in broadcast news content analysis. *Journalism & Mass Communication Quarterly, 73*(1), 159–168.

Rosenstiel, T., Just, M., Belt, T., Pertilla, A., Dean, W., & Chinni, D. (2007). *We interrupt this newscast: How to improve local news and win ratings, too*. Cambridge University Press.

Rubado, M. E., & Jennings, J. T. (2020). Political consequences of the endangered local watchdog: Newspaper decline and mayoral elections in the United States. *Urban Affairs Review, 56*(5), 1327–1356.

Shaker, L. (2014). Dead newspapers and citizens’ civic engagement. *Political Communication, 31*(1), 131–148.

Shoemaker, P. J., & Reese, S. D. (2014). *Mediating the message in the 21st century: A media sociology perspective* (3rd ed.). Routledge.

Slattery, K. L., & Hakanen, E. A. (1994). Sensationalism versus public affairs content of local TV news: Pennsylvania revisited. *Journal of Broadcasting & Electronic Media, 38*(2), 205–216.

Slattery, K., Doremus, M., & Marcus, L. (2001). Shifts in public affairs reporting on the network evening news: A move toward the sensational. *Journal of Broadcasting & Electronic Media, 45*(2), 290–302.

Tuchman, G. (1978). *Making news: A study in the construction of reality*. Free Press.

Yanich, D. (2014). Duopoly light? Service agreements and local TV. *Journalism & Mass Communication Quarterly, 91*(1), 159–176.
