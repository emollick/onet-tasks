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
