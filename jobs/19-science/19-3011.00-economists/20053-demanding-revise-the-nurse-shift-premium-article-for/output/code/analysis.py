#!/usr/bin/env python3
"""
analysis.py  -  JAHLE-2026-0117, revision 1
Produces every number, table and figure in the revised paper, the online appendix
and the response to referees.

Usage (from any directory, on a Strathmoor machine):
    python analysis.py --panel  rn_unit_quarter_panel_2020Q3_2025Q3.csv \
                       --workbook SPP_program_workbook.xlsx \
                       --out results  [--reps 1999]

Needs Python 3.10+, numpy, pandas, scipy, matplotlib, openpyxl. No other packages.
Random seed is fixed; a full run takes a few minutes on one core.

The panel and workbook may not leave Strathmoor systems (terms DG-24-112, para. 4).
This program and the files it writes to --out contain aggregates only. No hospital is
named and no hospital-level estimate is written (para. 2).
"""
import argparse, json, os
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("--panel", required=True); ap.add_argument("--workbook", required=True)
ap.add_argument("--out", default="results"); ap.add_argument("--reps", type=int, default=1999)
A = ap.parse_args()
os.makedirs(A.out, exist_ok=True)
SEED = 20260521
R = {}                                   # every scalar quoted in the text goes here

# Inputs that are not in the panel or workbook (Corporate Finance memo, Oct 8, 2025)
COST_EXTERNAL, COST_INTERNAL = 56300, 8400
TAX = 1.0765
OLD_DIFF, NEW_DIFF = 3.0, 8.0

# =============================================================== 1. load and check
p = pd.read_csv(A.panel)
w = pd.read_excel(A.workbook, sheet_name="Units")
w.columns = ["unit_id", "h_", "s_", "scope", "dep22", "hc22", "rate22", "rank", "group",
             "planned", "actual", "note"]
p = p.merge(w, on="unit_id", how="left", validate="m:1")
quarters = sorted(p.quarter.unique()); T = len(quarters)
p["t"] = p.quarter.map({q: i for i, q in enumerate(quarters)})
p["g"] = p.unit_id.map(p[p.spp_live == 1].groupby("unit_id").t.min()).fillna(99).astype(int)
p["sep"] = p.vol_resign + p.invol + p.retire           # left Strathmoor
p["other"] = p.invol + p.retire
p["S"] = 100 * p.departures / p.hc_avg
p["R22"] = 100 * p.dep22 / p.hc22
p = p.sort_values(["unit_id", "t"]).reset_index(drop=True)

assert len(p) == 3887 and p.unit_id.nunique() == 186
assert (p.hc_start + p.hires + p.xfer_in - p.departures == p.hc_end).all()
assert (p.sep + p.xfer_out == p.departures).all()
assert (p.h_ == p.hospital).all() and (p.s_ == p.service_line).all()
_d22 = p[p.quarter.str.startswith("2022")].groupby("unit_id").agg(d=("departures", "sum"), h=("hc_avg", "mean"))
_chk = w.set_index("unit_id").join(_d22)
assert (_chk.d == _chk.dep22).all()                                    # workbook ranking data = panel
_o = _chk[_chk.scope == "Yes"].sort_values("rank")
assert ((100 * _o.d / _o.h).diff().dropna() <= 1e-9).all()             # rank is exactly the 2022 rate
_g = w.set_index("unit_id").actual.dropna()
assert (p.groupby("unit_id").g.first().loc[_g.index].map(lambda i: quarters[i]) ==
        pd.PeriodIndex(_g, freq="Q").astype(str)).all()                # go-live dates agree
R["rank_is_2022_rate"] = True
R["corr_rank_rate"] = float(_o["rank"].corr(_o["rate22"], method="spearman"))

# unit-level vectors and unit x quarter matrices
U = p.drop_duplicates("unit_id").set_index("unit_id").sort_index()
g, grp, hosp, R22 = U.g.values, U.group.values, U.hospital.values, U.R22.values
N = len(U); tt = np.arange(T)
OOS, NF, TR = grp == "Out of scope", grp == "Not funded", g < 99
closed = U.note.fillna("").str.contains("closed").values
late = U.note.fillna("").str.contains("late").values
SEL = (tt >= quarters.index("2022Q1")) & (tt <= quarters.index("2022Q4"))   # the selection year
NONE = np.zeros(T, bool); t23 = quarters.index("2023Q1")
piv = lambda v: p.pivot(index="unit_id", columns="t", values=v).sort_index().fillna(0).values.astype(float)
H = piv("hc_avg")
OUT = {"departures": "All departures from the unit", "xfer_out": "Transfers to another Strathmoor unit",
       "sep": "All separations from Strathmoor", "vol_resign": "Voluntary resignations",
       "other": "Dismissals and retirements"}
Y = {v: piv(v) for v in list(OUT) + ["xfer_in", "hires"]}
WAVES = ["Wave 1", "Wave 2", "Wave 3"]
pct = lambda b: 100 * (np.exp(b) - 1)

# =============================================================== 2. estimators
def path(y, wt, ctrl, tol=1e-10):
    """Poisson unit + quarter effects with headcount exposure, comparison units only.
    Returns the log quarter effects (first quarter = 0)."""
    c = ctrl & (wt > 0); yy, hh, ww = y[c], H[c], wt[c][:, None]
    l = np.zeros(T)
    for _ in range(1000):
        a = yy.sum(1) / (hh @ np.exp(l))
        n = np.log((ww * yy).sum(0) / (ww * hh * a[:, None]).sum(0)); n -= n[0]
        if np.abs(n - l).max() < tol: return n
        l = n
    return l

def counterfactual(y, wt, ctrl, drop, start=None, pre=None):
    """Expected events without the program: unit's own baseline rate x comparison path."""
    start = g if start is None else start
    e = np.exp(path(y, wt, ctrl))
    if pre is None: pre = (tt[None, :] < start[:, None])
    pre = np.broadcast_to(pre, (N, T)) & ~drop[None, :]
    den = (H * pre) @ e
    a = np.divide((y * pre).sum(1), den, out=np.zeros(N), where=den > 0)
    return H * e[None, :] * a[:, None]

def att(y, wt, ctrl, treat, drop=SEL, start=None, post=None, pre=None):
    start = g if start is None else start
    y0 = counterfactual(y, wt, ctrl, drop, start, pre)
    if post is None: post = tt[None, :] >= start[:, None]
    W = wt[:, None] * treat[:, None] * post
    return np.log((y * W).sum() / (y0 * W).sum())

one = np.ones(N)
strata = [np.where(grp == s)[0] for s in np.unique(grp)]
def draws(reps, seed=SEED):
    """Unit block bootstrap, resampling within wave / not funded / out of scope."""
    rng = np.random.default_rng(seed); W = np.zeros((reps, N))
    for b in range(reps):
        for s in strata: W[b] += np.bincount(rng.choice(s, len(s)), minlength=N)
    return W
BW = draws(A.reps)
def infer(f, reps=None):
    """Point estimate, unit-bootstrap s.e., and leave-one-hospital-out jackknife (CV3) s.e."""
    b = f(one); B = np.array([f(x) for x in BW[:reps]])
    J = []
    for h in np.unique(hosp):
        J.append(f((hosp != h).astype(float)))
    J = np.array(J); ok = np.isfinite(J); G = ok.sum(); J = J[ok]
    cv3 = np.sqrt((G - 1) / G * ((J - b) ** 2).sum())
    se = B[np.isfinite(B)].std(ddof=1); tc = stats.t.ppf(.975, G - 1)
    return dict(b=b, se=se, lo=b - 1.96 * se, hi=b + 1.96 * se, p=2 * stats.norm.sf(abs(b / se)),
                se_h=cv3, lo_h=b - tc * cv3, hi_h=b + tc * cv3, p_h=2 * stats.t.sf(abs(b / cv3), G - 1),
                G=int(G), pct=pct(b), pct_lo=pct(b - 1.96 * se), pct_hi=pct(b + 1.96 * se),
                pct_lo_h=pct(b - tc * cv3), pct_hi_h=pct(b + tc * cv3)), B

# regression versions (dummies; used for replication and for single-indicator checks)
def D(ids, dropfirst=False):
    u, ix = np.unique(ids, return_inverse=True); M = np.zeros((len(ix), len(u))); M[np.arange(len(ix)), ix] = 1
    return M[:, 1:] if dropfirst else M
def sandwich(Binv, scores, cl):
    S = pd.DataFrame(scores).groupby(np.asarray(cl)).sum().values; G = len(S)
    return Binv @ (S.T @ S) @ Binv * G / (G - 1), G
def wls(d, y, regs, fe, wt=None, cl="unit_id", dof=True):
    X = np.hstack([d[regs].values.astype(float), D(d.unit_id)] + [D(d[f], True) for f in fe])
    v = np.ones(len(d)) if wt is None else d[wt].values; yy = d[y].values
    I = np.linalg.pinv(X.T @ (X * v[:, None])); b = I @ (X.T @ (v * yy)); e = yy - X @ b
    V, G = sandwich(I, X * (v * e)[:, None], d[cl])
    nested = d.unit_id.nunique() if cl in ("unit_id", "hospital") else 0    # unit effects nested in clusters
    if dof: V = V * (len(d) - 1) / (len(d) - (np.linalg.matrix_rank(X) - nested + 1))
    k = len(regs); return b[:k], np.sqrt(np.diag(V))[:k], V[:k, :k], len(d), G
def ppml(d, y, regs, fe=("t",), cl="unit_id", full=False):
    d = d[d.groupby("unit_id")[y].transform("sum") > 0]
    X = np.hstack([d[regs].values.astype(float), D(d.unit_id)] + [D(d[f], True) for f in fe])
    yy = d[y].values.astype(float); off = np.log(d.hc_avg.values); mu = (yy + yy.mean()) / 2; eta = np.log(mu)
    for _ in range(100):
        z = eta - off + (yy - mu) / mu
        b = np.linalg.lstsq(X.T @ (X * mu[:, None]), X.T @ (mu * z), rcond=None)[0]
        n = np.clip(X @ b + off, -25, 10); dd = np.abs(n - eta).max(); eta = n; mu = np.exp(eta)
        if dd < 1e-8: break
    I = np.linalg.pinv(X.T @ (X * mu[:, None])); V, G = sandwich(I, X * (yy - mu)[:, None], d[cl]); k = len(regs)
    if full: return b, X, yy, mu, d
    return b[:k], np.sqrt(np.diag(V))[:k], len(d), G

# =============================================================== 3. submitted paper: replication and step-by-step bridge
p["l1"] = np.log1p(p.S); p["ls"] = np.where(p.departures > 0, np.log(p.S.where(p.departures > 0)), np.nan)
p["sq"] = p.service_line + p.quarter; p["hq"] = p.hospital + p.quarter
p["live"] = p.spp_live
rep = {}
rep["col1"] = wls(p, "l1", ["live"], ["t"])
rep["col2"] = wls(p, "l1", ["live"], ["t"], "hc_avg")
rep["col3"] = wls(p, "l1", ["live"], ["sq"], "hc_avg")
rep["col4"] = wls(p[p.departures > 0], "ls", ["live"], ["t"], "hc_avg")
R["replication"] = {k: dict(b=float(v[0][0]), se=float(v[1][0]), n=v[3]) for k, v in rep.items()}
v = wls(p, "l1", ["live"], ["t"], "hc_avg", cl="hospital"); R["submitted_se_hospital"] = float(v[1][0])
# ln(1+rate) depends on the unit of measurement
p["l1n"] = np.log1p(p.S / 100); v = wls(p, "l1n", ["live"], ["t"], "hc_avg"); R["ln1p_per_nurse"] = float(v[0][0])
p["l1k"] = np.log1p(p.S * 10); v = wls(p, "l1k", ["live"], ["t"], "hc_avg"); R["ln1p_per_1000"] = float(v[0][0])
R["zeros"] = int((p.departures == 0).sum())
# event-study leads as submitted (earlier quarters pooled)
p["e"] = np.where(p.g < 99, p.t - p.g, -99)
ev = []
for k in [4, 3, 2]: p[f"L{k}"] = (p.e == -k).astype(int); ev.append(f"L{k}")
p["L5"] = ((p.e <= -5) & (p.e > -99)).astype(int); ev.append("L5")
for k in range(8): p[f"F{k}"] = (p.e == k).astype(int); ev.append(f"F{k}")
p["F8"] = (p.e >= 8).astype(int); ev.append("F8")
v = wls(p, "l1", ev, ["t"], "hc_avg"); R["submitted_event"] = {n: [float(a), float(b)] for n, a, b in zip(ev, v[0], v[1])}
# implicit weights of the two-way fixed effects estimate
Dm = p.live.values.astype(float); wt = p.hc_avg.values
X = np.hstack([D(p.unit_id), D(p.t, True)]); bb = np.linalg.lstsq(X.T @ (X * wt[:, None]), X.T @ (wt * Dm), rcond=None)[0]
rs = (Dm - X @ bb) * wt; tr = Dm == 1; ww = rs[tr] / rs[tr].sum()
R["twfe_neg_weight_share"] = float((ww < 0).mean()); R["twfe_neg_weight_sum"] = float(ww[ww < 0].sum())

# =============================================================== 4. the pseudo-program (placebo) at the three out-of-scope hospitals
# Rank the 56 out-of-scope units on the same 2022 rate and "fund" the same shares on the same dates.
n_in = int((~OOS).sum()); cut = [28, 56, 80]
idx = np.where(OOS)[0]; order = idx[np.argsort(-R22[idx])]
cuts = [int(round(c / n_in * OOS.sum())) for c in cut]
gp = np.full(N, 99); gp[order[:cuts[0]]] = t23; gp[order[cuts[0]:cuts[1]]] = t23 + 2; gp[order[cuts[1]:cuts[2]]] = quarters.index("2024Q2")
p["gp"] = p.unit_id.map(dict(zip(U.index, gp))); p["plive"] = (p.t >= p.gp).astype(int)
o = p[p.scope == "No"]
R["placebo_units"] = cuts
v = wls(o, "l1", ["plive"], ["t"], "hc_avg"); R["placebo_submitted_spec"] = [float(v[0][0]), float(v[1][0])]
R["placebo"] = {}
for y in OUT:
    a = ppml(o, y, ["plive"]); b = ppml(o[~o.t.isin(tt[SEL])], y, ["plive"])
    R["placebo"][y] = dict(with2022=[float(a[0][0]), float(a[1][0])], without2022=[float(b[0][0]), float(b[1][0])])

# =============================================================== 5. main results
def spec(y, name):
    yy = Y[y]
    return {"headline": lambda x: att(yy, x, OOS, TR),
            "oos_with2022": lambda x: att(yy, x, OOS, TR, NONE),
            "nf_with2022": lambda x: att(yy, x, NF, TR, NONE),
            "nf_no2022": lambda x: att(yy, x, NF, TR),
            "all_with2022": lambda x: att(yy, x, NF | OOS, TR, NONE),
            "all_no2022": lambda x: att(yy, x, NF | OOS, TR)}[name]
M, boots = {}, {}
for y in OUT:
    M[y] = {}
    for s in ["all_with2022", "nf_with2022", "oos_with2022", "headline", "nf_no2022", "all_no2022"]:
        M[y][s], boots[y, s] = infer(spec(y, s))
    for c in WAVES: M[y][c], _ = infer(lambda x: att(Y[y], x, OOS, TR & (grp == c)), 999)
    q = tt[None, :] - g[:, None]
    M[y]["first4"], _ = infer(lambda x: att(Y[y], x, OOS, TR, post=(q >= 0) & (q < 4)), 999)
    M[y]["after4"], _ = infer(lambda x: att(Y[y], x, OOS, TR, post=(q >= 4)), 999)
    # checks on the design: 2022 itself, and the quarters after selection but before go-live (Waves 2 and 3)
    base21 = np.broadcast_to(tt < tt[SEL][0], (N, T))
    M[y]["year2022"], _ = infer(lambda x: att(Y[y], x, OOS, TR, pre=base21, post=np.broadcast_to(SEL, (N, T))), 999)
    wait = (tt[None, :] >= t23) & (tt[None, :] < g[:, None]) & TR[:, None]
    M[y]["waiting2023"], _ = infer(lambda x: att(Y[y], x, OOS, TR, pre=base21, post=wait), 999)
    # spillover: units in participating hospitals that were not funded, from 2023Q1
    sN = np.where(NF, t23, 99)
    M[y]["notfunded"], boots[y, "notfunded"] = infer(lambda x: att(Y[y], x, OOS, NF, start=sN))
    M[y]["inscope"], _ = infer(lambda x: att(Y[y], x, OOS, ~OOS, start=np.where(OOS, 99, t23)), 999)
for y in ["xfer_in", "hires"]:
    M[y] = {"headline": infer(lambda x: att(Y[y], x, OOS, TR), 999)[0],
            "notfunded": infer(lambda x: att(Y[y], x, OOS, NF, start=np.where(NF, t23, 99)), 999)[0]}
R["main"] = M
# outcome means for program units (per 100 nurses per quarter), baseline = untreated quarters outside 2022
pre = (tt[None, :] < g[:, None]) & ~SEL[None, :] & TR[:, None]; post = (tt[None, :] >= g[:, None]) & TR[:, None]
R["mean_base"] = {y: 100 * Y[y][pre].sum() / H[pre].sum() for y in Y}
R["mean_post"] = {y: 100 * Y[y][post].sum() / H[post].sum() for y in Y}
R["n_est"] = int((H[TR | OOS][:, ~SEL] > 0).sum()); R["n_est_full"] = int((H[TR | OOS] > 0).sum())
R["xfer_share_base"] = R["mean_base"]["xfer_out"] / R["mean_base"]["departures"]

# =============================================================== 6. event study (interaction-weighted, all leads)
def event(y, x):
    """log ratio of actual to expected events by quarter relative to go-live.
    clean = quarters outside 2022; sel = leads that fall in the selection year."""
    y0 = counterfactual(Y[y], x, OOS, SEL); q = tt[None, :] - g[:, None]; res = {}
    for nm, mask in [("clean", ~SEL), ("sel", SEL)]:
        for k in range(-15, 11):
            m = (q == k) & TR[:, None] & mask[None, :]
            if m.any():
                W = x[:, None] * m; a, b = (Y[y] * W).sum(), (y0 * W).sum()
                res[nm, k] = np.log(a / b) if a > 0 and b > 0 else np.nan
    return pd.Series(res)
EV = {}
for y in ["vol_resign", "xfer_out", "departures", "sep"]:
    b = event(y, one); B = pd.DataFrame([event(y, x) for x in BW[:999]])
    EV[y] = pd.DataFrame({"b": b, "se": B.std()}); EV[y]["n_units"] = [int(((tt[None, :] - g[:, None] == k) & TR[:, None] & (SEL if s == "sel" else ~SEL)[None, :] & (H > 0)).any(1).sum()) for s, k in b.index]
    assert all(Y[y][((tt[None, :] - g[:, None]) == k) & TR[:, None] & (SEL if s == "sel" else ~SEL)[None, :]].sum() >= 10 for s, k in b.index)   # data terms, para. 3
    t_ = EV[y].copy(); t_.index = [f"{s}{k:+d}" for s, k in t_.index]; t_.to_csv(f"{A.out}/event_study_{y}.csv")
# joint test that all 15 clean leads are zero. With 80 treated units a chi-square reference rejects far too
# often, so the reference distribution is simulated: Poisson counts drawn from the fitted no-effect model.
qm = tt[None, :] - g[:, None]; LM = [(qm == k) & TR[:, None] & ~SEL[None, :] for k in range(-15, 0)]
def leads(yy, x):
    y0 = counterfactual(yy, x, OOS, SEL); return np.array([np.log((yy * x[:, None] * m).sum() / (y0 * x[:, None] * m).sum()) for m in LM])
def lead_stat(yy):
    b = leads(yy, one); ev, V_ = np.linalg.eigh(np.cov(np.array([leads(yy, x) for x in BW[:200]]).T)); k = ev > 1e-3 * ev.max()
    return float((((V_.T @ b)[k]) ** 2 / ev[k]).sum())
R["lead_test"], rng = {}, np.random.default_rng(SEED)
for y in ["vol_resign", "xfer_out"]:
    yy = Y[y]; e = np.exp(path(yy, one, OOS)); mu = H * e * (yy.sum(1) / (H @ e))[:, None]; mu[TR] = counterfactual(yy, one, OOS, SEL)[TR]
    s0 = lead_stat(yy); sims = np.array([lead_stat(rng.poisson(mu).astype(float)) for _ in range(199)]); sl = lambda x: np.polyfit(np.arange(-15, 0), leads(yy, x), 1)[0]
    R["lead_test"][y] = dict(stat=s0, p=float((1 + (sims >= s0).sum()) / 200), chi2_size=float((sims > stats.chi2.ppf(.95, 14)).mean()), slope=float(sl(one)), slope_se=float(np.std([sl(x) for x in BW[:999]], ddof=1)))
R["n_leads_sig"] = {y: int((EV[y].loc["clean"].loc[-15:-1].eval("abs(b/se)") > 1.96).sum()) for y in ["vol_resign", "xfer_out"]}
# do chance shocks persist? within-unit autocorrelation of quarterly rates at the out-of-scope hospitals
R["autocorr"] = {}
for y in ["departures", "vol_resign"]:
    k = OOS & (H > 0).all(1); z = Y[y][k] / H[k]; z = z - z.mean(0); z = z - z.mean(1, keepdims=True); R["autocorr"][y] = [float((z[:, l:] * z[:, :T - l]).mean() / (z ** 2).mean()) for l in range(1, 9)]
# wave by wave in calendar time (resignations only: some quarterly transfer counts by wave are below 10)
CAL = {}
for y in ["vol_resign"]:
    assert all(Y[y][grp == c][:, t].sum() >= 10 for c in WAVES for t in tt)
    def cal(x):
        y0 = counterfactual(Y[y], x, OOS, SEL); res = {}
        for c in WAVES:
            m = (grp == c) * x
            for t in tt: res[c, t] = np.log((Y[y][:, t] * m).sum() / (y0[:, t] * m).sum())
        return pd.Series(res)
    CAL[y] = pd.DataFrame({"b": cal(one), "se": pd.DataFrame([cal(x) for x in BW[:999]]).replace([np.inf, -np.inf], np.nan).std()})

# =============================================================== 7. inference with nine hospitals: wild score bootstrap (all 512 sign patterns)
def wild(d, y):
    d = d.copy(); d["zero"] = 0.0
    b0, X, yy, mu, dd = ppml(d, y, ["zero"], full=True)          # impose no effect
    x = dd.live.values.astype(float); Z = X[:, 1:]
    xr = x - Z @ np.linalg.lstsq(Z.T @ (Z * mu[:, None]), Z.T @ (mu * x), rcond=None)[0]
    s = pd.Series(xr * (yy - mu)).groupby(dd.hospital.values).sum().values; G = len(s)
    signs = np.array(np.meshgrid(*[[-1, 1]] * G)).reshape(G, -1).T
    stat = lambda z: abs(z.sum(-1)) / np.sqrt(((z - z.mean(-1, keepdims=True)) ** 2).sum(-1))
    return float((stat(signs * s) >= stat(s) - 1e-12).mean())
dm = p[(p.group != "Not funded") & ~p.t.isin(tt[SEL])]
R["pooled"] = {}
for y in OUT:
    a = ppml(dm, y, ["live"]); h = ppml(dm, y, ["live"], cl="hospital")
    R["pooled"][y] = dict(b=float(a[0][0]), se=float(a[1][0]), se_h=float(h[1][0]), wild_p=wild(dm, y), n=a[2])

# =============================================================== 8. robustness (appendix)
def ebal(target_mean, target_var, x, it=200):
    """Entropy weights so comparison units match mean and variance of the 2022 rate."""
    m = x.mean(); s = x.std(); z = (x - m) / s
    C = np.c_[z, z ** 2]; tg = np.array([(target_mean - m) / s, (target_var + (target_mean - m) ** 2) / s ** 2]); lam = np.zeros(2)
    for _ in range(it):
        q = np.exp(C @ lam - (C @ lam).max()); q /= q.sum(); gr = C.T @ q - tg
        Hs = (C * q[:, None]).T @ C - np.outer(C.T @ q, C.T @ q); lam -= .5 * np.linalg.solve(Hs + 1e-9 * np.eye(2), gr)
    return q
def matched(y, x):
    """Comparison units reweighted, wave by wave, to the wave's 2022 departure rate. 2022 is kept."""
    num = den = 0
    for c in WAVES:
        tr = (grp == c) & (x > 0); k = OOS & (x > 0)
        mt = np.average(R22[tr], weights=x[tr]); vt = np.average((R22[tr] - mt) ** 2, weights=x[tr])
        rp = np.repeat(R22[k], x[k].astype(int)); q = ebal(mt, vt, rp)
        ids = np.repeat(np.where(k)[0], x[k].astype(int)); wt = np.zeros(N); np.add.at(wt, ids, q)
        wt2 = np.where(OOS, wt, x); y0 = counterfactual(Y[y], wt2, OOS & (wt > 1e-12), NONE)
        W = x[:, None] * tr[:, None] * (tt[None, :] >= g[:, None]); num += (Y[y] * W).sum(); den += (y0 * W).sum()
        if x is one: R.setdefault("matched_ess", {})[c] = float(1 / (wt ** 2).sum() * wt.sum() ** 2); R.setdefault("matched_mean", {})[c] = [float(mt), float((wt * R22).sum() / wt.sum())]
    return np.log(num / den)
ROB = {}
no4 = SEL | (tt < 4)
q = tt[None, :] - g[:, None]
for y in ["vol_resign", "sep", "xfer_out", "departures"]:
    yy = Y[y]; r = {}
    r["Headline"] = M[y]["headline"]
    r["Baseline 2020Q3-2021Q4 only"] = infer(lambda x: att(yy, x, OOS, TR, pre=base21), 999)[0]
    r["Baseline 2020Q3-2021Q2 only"] = infer(lambda x: att(yy, x, OOS, TR, pre=np.broadcast_to(tt < 4, (N, T))), 999)[0]
    r["Waves 2 and 3 only, baseline from 2023Q1"] = infer(lambda x: att(yy, x, OOS, TR & (grp != "Wave 1"), drop=tt < t23), 999)[0]
    r["Matched on 2022 rate, 2022 kept"] = infer(lambda x: matched(y, x), 499)[0]
    r["Not-funded units as comparison"] = M[y]["nf_no2022"]
    r["All non-program units as comparison"] = M[y]["all_no2022"]
    r["Omit first four quarters"] = infer(lambda x: att(yy, x, OOS, TR, drop=no4), 999)[0]
    r["Omit units that closed"] = infer(lambda x: att(yy, x, OOS & ~closed, TR & ~closed), 999)[0]
    r["Omit three late-start units"] = infer(lambda x: att(yy, x, OOS, TR & ~late), 999)[0]
    r["Omit quarter of go-live"] = infer(lambda x: att(yy, x, OOS, TR, post=q >= 1), 999)[0]
    ROB[y] = r
def reg(d, y, regs, fe=("t",)):
    a = ppml(d, y, regs, fe); h = ppml(d, y, regs, fe, cl="hospital"); return dict(b=float(a[0][0]), se=float(a[1][0]), n=a[2])
ins = p[p.scope == "Yes"]; insn = ins[~ins.t.isin(tt[SEL])]
p["lag"] = np.log1p(p.agency_hours); dm = p[(p.group != "Not funded") & ~p.t.isin(tt[SEL])].copy()
for c in ["vacancy_rate", "ot_share", "lag"]: dm[c] = dm[c] - dm[c].mean()
REG = {}
for y in ["vol_resign", "sep", "xfer_out", "departures"]:
    REG[y] = {"Single program indicator": reg(dm, y, ["live"]),
              "Service line by quarter effects": reg(dm, y, ["live"], ("sq",)),
              "Adds vacancy, overtime, agency hours": reg(dm, y, ["live", "vacancy_rate", "ot_share", "lag"]),
              "Hospital by quarter effects, 2022 included": reg(ins, y, ["live"], ("hq",)),
              "Hospital by quarter effects, 2022 excluded": reg(insn, y, ["live"], ("hq",)),
              "Six hospitals, 2022 included": reg(ins, y, ["live"]),
              "Six hospitals, 2022 excluded": reg(insn, y, ["live"])}
    dm["rate"] = 100 * dm[y] / dm.hc_avg
    v = wls(dm, "rate", ["live"], ["t"], "hc_avg"); REG[y]["Linear model, per 100 nurses"] = dict(b=float(v[0][0]), se=float(v[1][0]), n=v[3])
R["robust"], R["regress"] = ROB, REG
# program effect on the proposed controls, and on the share of hours that qualify
dm["elig_share"] = dm.elig_hours / dm.paid_hours; R["controls_as_outcomes"] = {}
raw = p[(p.group != "Not funded") & ~p.t.isin(tt[SEL])].copy(); raw["elig_share"] = raw.elig_hours / raw.paid_hours
for c in ["vacancy_rate", "ot_share", "agency_hours", "elig_share", "base_rate"]:
    v = wls(raw, c, ["live"], ["t"], "hc_avg")
    R["controls_as_outcomes"][c] = dict(b=float(v[0][0]), se=float(v[1][0]), mean=float(np.average(raw[raw.live == 0][c], weights=raw[raw.live == 0].hc_avg)))
# service lines, small ones combined
line = U.service_line.values; three = ["Medical-surgical", "Step-down / telemetry", "Intensive care"]
lab = np.where(np.isin(line, three), line, "Emergency, labor & delivery, behavioral health"); R["lines"] = {}
for c in three + ["Emergency, labor & delivery, behavioral health"]:
    R["lines"][c] = infer(lambda x: att(Y["vol_resign"], x, OOS, TR & (lab == c)), 999)[0]; R["lines"][c]["units"] = int((TR & (lab == c)).sum())
cs = [R["lines"][c] for c in three + ["Emergency, labor & delivery, behavioral health"]]
iv = np.array([1 / c["se"] ** 2 for c in cs]); bs = np.array([c["b"] for c in cs]); Q = (iv * (bs - (iv * bs).sum() / iv.sum()) ** 2).sum()
R["lines_p_equal"] = float(stats.chi2.sf(Q, len(cs) - 1))
# regression discontinuity at the funding line (ranks 80/81), outcomes 2024Q2 on
rd = p[(p.scope == "Yes") & (p.t >= quarters.index("2024Q2"))].groupby("unit_id").agg(
    y1=("vol_resign", "sum"), y2=("departures", "sum"), y3=("xfer_out", "sum"), h=("hc_avg", "sum"), r=("R22", "first"), f=("spp_live", "max"))
c0 = (rd[rd.f == 1].r.min() + rd[rd.f == 0].r.max()) / 2; R["rd"] = {"cutoff": float(c0)}
for bw in (7.5, 10, 15):
    k = rd[(rd.r - c0).abs() <= bw]; X = np.c_[np.ones(len(k)), k.f, k.r - c0, (k.r - c0) * k.f]
    for nm in ["y1", "y2", "y3"]:
        yy = k[nm].values.astype(float); off = np.log(k.h.values); b = np.array([np.log(yy.sum() / k.h.sum()), 0, 0, 0])
        for _ in range(100): mu = np.exp(X @ b + off); b = b + np.linalg.solve(X.T @ (X * mu[:, None]), X.T @ (yy - mu))
        I = np.linalg.inv(X.T @ (X * mu[:, None])); V = I @ (X.T @ (X * ((yy - mu) ** 2)[:, None])) @ I * len(k) / (len(k) - 4)
        R["rd"][f"{nm}_{bw}"] = [float(b[1]), float(np.sqrt(V[1, 1])), int(k.f.sum()), int((1 - k.f).sum())]

# =============================================================== 9. pay change, elasticity, employer power
tp = p[p.live == 1]; share = tp.elig_hours.sum() / tp.paid_hours.sum(); base = (tp.base_rate * tp.paid_hours).sum() / tp.paid_hours.sum()
w0, w1 = base + OLD_DIFF * share, base + NEW_DIFF * share; dlw = np.log(w1 / w0)
pp = p[(p.g < 99) & (p.live == 0)]
R["pay"] = dict(share=share, share_pre=pp.elig_hours.sum() / pp.paid_hours.sum(), base=base, w0=w0, w1=w1, dlw=dlw, raise_pct=100 * (w1 / w0 - 1), night_only=np.log((base + 8) / (base + 3)))
def power(b):
    es = b / dlw; en = -2 * es; return dict(eps_sep=es, eps_N=en, markdown=100 / (1 + en) if en > 0 else 100.0, wage_share=100 * en / (1 + en) if en > 0 else 0.0)
R["power"] = {y: {k: power(M[y]["headline"][k]) for k in ["b", "lo", "hi", "lo_h", "hi_h"]} for y in ["vol_resign", "sep"]}
R["power_submitted"] = R["replication"]["col2"]["b"] / np.log(8 / 3)
# =============================================================== 10. cost and savings
led = pd.read_excel(A.workbook, sheet_name="Ledger"); led = led[led.Quarter.astype(str).str.match(r"\d{4}Q\d")]
cost = float(led[WAVES].astype(float).values.sum()); chk = (5 * tp.elig_hours * TAX).sum(); assert abs(cost - chk) < 50
R["cost"] = dict(premium=cost)
def money(x, sepvar):
    y0 = counterfactual(Y[sepvar], x, OOS, SEL); W = x[:, None] * post; av = ((y0 - Y[sepvar]) * W).sum()
    z0 = counterfactual(Y["xfer_out"], x, OOS, SEL); tv = ((z0 - Y["xfer_out"]) * W).sum()
    sN = np.where(NF, t23, 99); n0 = counterfactual(Y["xfer_out"], x, OOS, SEL, start=sN); Wn = x[:, None] * NF[:, None] * (tt[None, :] >= t23)
    ex = ((Y["xfer_out"] - n0) * Wn).sum(); return np.array([av, tv, ex, av * COST_EXTERNAL, tv * COST_INTERNAL, -ex * COST_INTERNAL, av * COST_EXTERNAL + (tv - ex) * COST_INTERNAL])
for sv in ["vol_resign", "sep"]:
    m = money(one, sv); B = np.array([money(x, sv) for x in BW]); s = B.std(0, ddof=1); prem = np.array([(5 * TAX * piv("elig_hours") * post * x[:, None]).sum() for x in BW])
    # program cost is known, not estimated; it is held at the ledger total
    R["cost"][sv] = dict(observed=float(Y[sv][post].sum()), avoided=m[0], xfer_avoided=m[1], xfer_extra=m[2], sav_ext=m[3], sav_x=m[4], cost_x=m[5], total=m[6], net=m[6] - cost,
        se=dict(zip(["avoided", "xfer_avoided", "xfer_extra", "sav_ext", "sav_x", "cost_x", "total"], s.tolist())), ratio=m[6] / cost, ratio_lo=(m[6] - 1.96 * s[6]) / cost, ratio_hi=(m[6] + 1.96 * s[6]) / cost,
        ratio_ext=m[3] / cost, per_retained=cost / m[0], breakeven_n=cost / COST_EXTERNAL,
        breakeven_b=float(-np.log(1 + cost / COST_EXTERNAL / Y[sv][post].sum())), p_breakeven=float((B[:, 6] >= cost).mean()))
    R["cost"][sv]["se_net"] = float((B[:, 4] + B[:, 5]).std(ddof=1))            # net transfers, program less not funded
    R["cost"][sv]["breakeven_pct"] = pct(R["cost"][sv]["breakeven_b"])
b2 = R["replication"]["col2"]["b"]; obs = float(Y["departures"][post].sum())
R["cost"]["submitted"] = dict(observed=obs, avoided=obs * (np.exp(-b2) - 1), saving=obs * (np.exp(-b2) - 1) * COST_EXTERNAL)
R["cost"]["submitted"]["net"] = R["cost"]["submitted"]["saving"] - cost
# extension to the other units, illustrative, last four quarters, same proportional effect (response letter only)
l4 = p[(p.g == 99) & (p.t >= T - 4)]; b = M["vol_resign"]["headline"]["b"]
R["extension"] = dict(premium=float((5 * TAX * l4.elig_hours).sum()), saving=float(l4.vol_resign.sum() * (1 - np.exp(b)) * COST_EXTERNAL))

# =============================================================== 11. tables as CSV
gl = {"Program": TR, "Not funded": NF, "Out of scope": OOS}; rows = []
per = {"2020Q3-2021Q4": tt < tt[SEL][0], "2022": SEL, "2023Q1-2025Q3": tt >= t23}
def unitmean(v, m, cols):    # headcount-weighted mean and s.d. across units of the unit's own average
    n = np.array([H[i][cols].sum() for i in np.where(m)[0]]); x = np.array([(v[i][cols]).sum() / d for i, d in zip(np.where(m)[0], n)]); mu = np.average(x, weights=n); return mu, np.sqrt(np.average((x - mu) ** 2, weights=n))
PH = piv("paid_hours"); prew = tt < t23
T1 = {}
for n, m in gl.items():
    c = {"Units": (int(m.sum()), None), "Unit-quarters, 2020Q3-2025Q3": (int((H[m] > 0).sum()), None)}
    x = H[m][:, prew].mean(1); c["Average nurse headcount"] = (x.mean(), x.std(ddof=1))
    for lab_, nume, den in [("Base hourly rate ($)", piv("base_rate") * PH, PH), ("Night and weekend share of hours", piv("elig_hours"), PH)]:
        q_ = nume[m][:, prew].sum(1) / den[m][:, prew].sum(1); c[lab_] = (q_.mean(), q_.std(ddof=1))
    for y in ["departures", "vol_resign", "xfer_out"]:
        for k, cols in per.items(): a = unitmean(100 * Y[y], m, cols); c[f"{y} {k}"] = a
    for s in ["Medical-surgical", "Intensive care"]: c[f"{s} (share of units)"] = ((U.service_line.values[m] == s).mean(), None)
    T1[n] = c
R["table1"] = T1
pd.DataFrame({k: {a: (f"{b[0]:.3f}" + (f" ({b[1]:.3f})" if b[1] is not None else "")) for a, b in v.items()} for k, v in T1.items()}).to_csv(f"{A.out}/table1_characteristics.csv")
ro = [(s, y) + tuple(M[y][s][k] for k in ["b", "se", "lo", "hi", "se_h", "lo_h", "hi_h", "pct", "pct_lo", "pct_hi", "p", "p_h"]) for y in OUT for s in M[y]]
pd.DataFrame(ro, columns="spec outcome b se lo hi se_hospital lo_hospital hi_hospital pct pct_lo pct_hi p p_hospital".split()).to_csv(f"{A.out}/table2_effects_all_designs.csv", index=False)
pd.DataFrame([(y, k, v["b"], v["se"], v.get("se_h")) for y in ROB for k, v in {**ROB[y], **REG[y]}.items()], columns="outcome check b se se_hospital".split()).to_csv(f"{A.out}/appendix_robustness.csv", index=False)
pd.DataFrame([(y, k, *v.values()) for y, d in R["power"].items() for k, v in d.items()], columns="outcome point sep_elasticity supply_elasticity markdown_pct wage_share_pct".split()).to_csv(f"{A.out}/table3_elasticity.csv", index=False)
pd.DataFrame({k: {a: b for a, b in R["cost"][k].items() if not isinstance(b, dict)} for k in ["vol_resign", "sep", "submitted"]}).to_csv(f"{A.out}/table4_cost.csv")

# =============================================================== 12. figures
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300})
sh = dict(color="0.88", zorder=0); xt = list(range(0, T, 4)); xl = [quarters[i] for i in xt]
C = {"Wave 1": ("#7f1d1d", "-", "o"), "Wave 2": ("#c2410c", "-", "s"), "Wave 3": ("#d4a017", "-", "^"), "Not funded": ("#1d4e89", "--", None), "Out of scope": ("black", "-", None)}
def yr(m, y="departures"):      # four-quarter groups, ending 2022Q4 and starting 2023Q1 so that 2022 stands alone
    G_ = [(0, 2), (2, 6), (6, 10), (10, 14), (14, 18), (18, 21)]; return [np.mean([a, b - 1]) for a, b in G_], [100 * Y[y][m][:, a:b].sum() / H[m][:, a:b].sum() for a, b in G_]
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.1), sharey=True)
for a, gs, ttl in [(ax[0], {**{c: grp == c for c in WAVES}, "Not funded": NF, "Out of scope": OOS}, "(a) Participating hospitals, by funding group"),
                   (ax[1], {"Wave 1": gp == t23, "Wave 2": gp == t23 + 2, "Wave 3": gp == quarters.index("2024Q2"), "Not funded": OOS & (gp == 99)}, "(b) Same ranking where no unit was funded")]:
    a.axvspan(5.5, 9.5, **sh)
    for k, m in gs.items():
        x_, y_ = yr(m); c, ls, mk = C[k]
        a.plot(x_, y_, color=c, ls=":" if k == "Out of scope" else ls, marker=mk or ".", ms=4, lw=1.4, label={"Out of scope": "Out-of-scope hospitals"}.get(k, k) if a is ax[0] else {"Not funded": "Pseudo not funded"}.get(k, "Pseudo " + k.lower()))
    a.set_title(ttl, fontsize=9, loc="left"); a.set_xticks([.5, 3.5, 7.5, 11.5, 15.5, 19]); a.set_xticklabels(["2020\nH2", "2021", "2022", "2023", "2024", "2025\nQ1–Q3"]); a.legend(fontsize=7, frameon=False, loc="upper right")
ax[0].set_ylabel("Departures per 100 nurses per quarter"); ax[0].set_ylim(0, 17)
fig.tight_layout(); fig.savefig(f"{A.out}/figure1_selection.png"); plt.close(fig)
R["fig1"] = {k: yr(m)[1] for k, m in {**{c: grp == c for c in WAVES}, "Not funded": NF, "Out of scope": OOS, "p1": gp == t23, "p2": gp == t23 + 2, "p3": gp == quarters.index("2024Q2"), "pn": OOS & (gp == 99)}.items()}

fig, ax = plt.subplots(2, 1, figsize=(6.6, 5.6), sharex=True)
for a, y, ttl in [(ax[0], "vol_resign", "(a) Voluntary resignations"), (ax[1], "xfer_out", "(b) Transfers to another Strathmoor unit")]:
    E_ = EV[y]; a.axhline(0, color="0.5", lw=.7); a.axvline(-.5, color="0.3", lw=.8, ls="--")
    for s, off, kw in [("clean", 0, dict(fmt="o", color="black", ms=4)), ("sel", .28, dict(fmt="o", color="#b91c1c", mfc="white", ms=4))]:
        z = E_.loc[s]; a.errorbar(z.index + off, z.b, yerr=1.96 * z.se, elinewidth=.9, capsize=1.5, **kw, label="Quarters outside 2022" if s == "clean" else "Quarters in 2022, the selection year (not in baseline)")
    a.set_title(ttl, fontsize=9, loc="left"); a.set_ylabel("Log ratio, actual to expected"); a.set_ylim(-1.6, 1.2)
ax[0].legend(fontsize=7.5, frameon=False, loc="lower left"); ax[1].set_xlabel("Quarters since go-live"); ax[1].set_xticks(range(-14, 11, 2))
fig.tight_layout(); fig.savefig(f"{A.out}/figure2_event_study.png"); plt.close(fig)

fig, ax = plt.subplots(3, 1, figsize=(6.2, 6.6), sharex=True, sharey=True)
for a, c in zip(ax, WAVES):
    z = CAL["vol_resign"].loc[c]; a.axvspan(5.5, 9.5, **sh); a.axhline(0, color="0.5", lw=.7); a.axvline({"Wave 1": 9.5, "Wave 2": 11.5, "Wave 3": 14.5}[c], color="0.3", ls="--", lw=.8)
    a.errorbar(z.index, z.b, yerr=1.96 * z.se, fmt="o", color="black", ms=3.5, elinewidth=.8); a.set_title(c, fontsize=9, loc="left"); a.set_xticks(xt); a.set_xticklabels(xl, fontsize=8); a.set_ylim(-1.2, 1); a.set_ylabel("Log ratio")
fig.tight_layout(); fig.savefig(f"{A.out}/figureA1_by_wave.png"); plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(7.2, 3), sharey=False)
for a, y, ttl in [(ax[0], "xfer_out", "(a) Transfers out of the unit"), (ax[1], "xfer_in", "(b) Transfers into the unit")]:
    a.axvline(9.5, color="0.3", ls="--", lw=.8)
    for k, m, c, ls in [("Program units", TR, "#7f1d1d", "-"), ("Not funded, same hospitals", NF, "#1d4e89", "--"), ("Out-of-scope hospitals", OOS, "black", ":")]: x_, y_ = yr(m, y); a.plot(x_, y_, color=c, ls=ls, marker=".", label=k)
    a.set_title(ttl, fontsize=9, loc="left"); a.set_xticks([.5, 3.5, 7.5, 11.5, 15.5, 19]); a.set_xticklabels(["2020\nH2", "2021", "2022", "2023", "2024", "2025\nQ1–Q3"]); a.set_ylim(0, 4.5)
ax[0].legend(fontsize=7, frameon=False, loc="lower left"); ax[0].set_ylabel("Per 100 nurses per quarter")
fig.tight_layout(); fig.savefig(f"{A.out}/figureA2_transfers.png"); plt.close(fig)

def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple, np.ndarray)): return [clean(v) for v in o]
    if isinstance(o, (np.floating,)): return float(o)
    if isinstance(o, (np.integer,)): return int(o)
    return o
json.dump(clean(R), open(f"{A.out}/results.json", "w"), indent=1)
print("done; results in", A.out)
