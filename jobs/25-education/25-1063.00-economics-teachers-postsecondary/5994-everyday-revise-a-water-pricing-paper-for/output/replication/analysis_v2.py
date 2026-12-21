"""
analysis_v2.py
Drought surcharge paper, SAER-25-0218, revision (May 2026)
Every number and table in the revised manuscript, and Figure 2.

Run:   python analysis_v2.py hmwsc_billing_panel.csv [output folder]
Needs: numpy, pandas, scipy, matplotlib

Sample rules and Table 3 regressions follow analysis_v1.do. New here: standard
errors clustered by meter-reading route (48), wild cluster bootstrap, event
study, estimates by thirds of prior use, average-price elasticity with a
simulated-price instrument, accounts open all 24 months, Poisson and levels
with the zero months kept.
"""
import sys, json
import numpy as np, pandas as pd
from scipy import stats

CSV = sys.argv[1] if len(sys.argv) > 1 else "hmwsc_billing_panel.csv"
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
BOOT_REPS, SEED = 9999, 20260520
RES = {}                                      # everything reported, by name


# ---- tariff (Sheets R-1.3 and R-1.4) -----------------------------------------
def charge(q, surcharge):
    q, s = np.asarray(q, float), np.asarray(surcharge).astype(bool)
    return (2.60*np.minimum(q, 5) + np.where(s, 5.85, 3.90)*np.clip(q - 5, 0, 7)
            + np.where(s, 9.86, 5.80)*np.clip(q - 12, 0, None))


# ---- data --------------------------------------------------------------------
raw = pd.read_csv(CSV)
yr, mo = raw.bill_month.str[:4].astype(int), raw.bill_month.str[5:].astype(int)
raw["t"] = (yr - 2022)*12 + mo - 6            # 0 = June 2022 ... 23 = May 2024
raw["mesa"] = (raw.system == "MESA").astype(int)
raw["post"] = (raw.t >= 12).astype(int)       # June 2023 on
raw["did"] = raw.mesa*raw.post
raw["summer"] = mo.between(6, 9).astype(int)
raw["period"] = raw.t//3                      # 0 = Jun-Aug 2022 ... 7 = Mar-May 2024
raw["nbills"] = raw.groupby("acct_id").t.transform("size")
assert np.abs(charge(raw.use_kgal, raw.did) - raw.vol_chg).max() < 0.0051

actual = raw[raw.read_type == "A"].copy()     # estimated reads out, zeros kept
est = actual[actual.use_kgal > 0].copy()      # estimation sample
assert len(raw) == 15379 and len(actual) == 15088 and len(est) == 14917
est["lnuse"] = np.log(est.use_kgal)
est["did_summer"], est["mesa_summer"] = est.did*est.summer, est.mesa*est.summer
est["preuse"] = est.acct_id.map(est[est.post == 0].groupby("acct_id").use_kgal.mean())
est["lnap"] = np.log(est.vol_chg/est.use_kgal)                        # average price
est["lnsp"] = np.log(charge(est.preuse, est.did)/est.preuse)          # simulated price
EV = []
for k in range(8):
    if k != 3:                                # Mar-May 2023 is the reference
        est[f"ev{k}"] = est.mesa*(est.period == k); EV.append(f"ev{k}")


# ---- estimators --------------------------------------------------------------
def within(d, cols):
    """Partial out household and month effects."""
    M = np.column_stack([d[cols].to_numpy(float),
                         pd.get_dummies(d.t).to_numpy(float)[:, 1:]])
    a = pd.factorize(d.acct_id)[0]; n = np.bincount(a)
    M = M - np.column_stack([np.bincount(a, m)/n for m in M.T])[a]
    A, T = M[:, :len(cols)], M[:, len(cols):]
    return A - T@np.linalg.lstsq(T, A, rcond=None)[0]


def pack(b, V, G, n, d):
    se = np.sqrt(np.diag(V)); c = stats.t.ppf(.975, G - 1)
    return dict(b=b, se=se, V=V, p=2*stats.t.sf(np.abs(b/se), G - 1), lo=b - c*se,
                hi=b + c*se, G=G, n=n, hh=d.acct_id.nunique())


def meat(X, u, d):
    g = pd.factorize(d.route)[0]; G = g.max() + 1
    s = np.column_stack([np.bincount(g, x*u) for x in X.T])
    return s.T@s, G


def fe(d, y, x):
    """Two-way fixed effects OLS, clustered by route."""
    W = within(d, [y] + x); Y, X = W[:, 0], W[:, 1:]; n, k = X.shape
    A = np.linalg.inv(X.T@X); b = A@X.T@Y; u = Y - X@b; B, G = meat(X, u, d)
    r = pack(b, A@B@A*G/(G - 1)*(n - 1)/(n - k - d.t.nunique()), G, n, d)
    r["r2"] = 1 - u@u/((d[y] - d[y].mean())**2).sum()
    return r


def ols(d, y, x):
    X = np.column_stack([d[x], np.ones(len(d))]).astype(float); Y = d[y].to_numpy()
    n, k = X.shape; A = np.linalg.inv(X.T@X); b = A@X.T@Y; u = Y - X@b; B, G = meat(X, u, d)
    r = pack(b, A@B@A*G/(G - 1)*(n - 1)/(n - k), G, n, d)
    r["r2"] = 1 - u@u/((Y - Y.mean())**2).sum()
    return r


def iv(d, y, x, z, w=()):
    """Just-identified 2SLS with two-way effects; w = included controls."""
    w = list(w); W = within(d, [y, x, z] + w)
    Y, X, Z = W[:, 0], np.delete(W, [0, 2], 1), W[:, 2:]; n, k = X.shape
    A = np.linalg.inv(Z.T@X); b = A@Z.T@Y; u = Y - X@b; B, G = meat(Z, u, d)
    r = pack(b, A@B@A.T*G/(G - 1)*(n - 1)/(n - k - d.t.nunique()), G, n, d)
    f = fe(d, x, [z] + w); r["F"] = (f["b"][0]/f["se"][0])**2
    return r


def poisson(d, y, x):
    """Poisson pseudo-ML with household and month effects (IRLS), clustered by route."""
    Y = d[y].to_numpy(float); a = pd.factorize(d.acct_id)[0]
    X = np.column_stack([d[x].to_numpy(float), pd.get_dummies(d.t).to_numpy(float)[:, 1:]])
    mu = (Y + Y.mean())/2; eta = np.log(mu); old = 0
    for _ in range(200):
        sw = np.bincount(a, mu); dev = lambda v: v - (np.bincount(a, mu*v)/sw)[a]
        Xt = np.column_stack([dev(c) for c in X.T]); z = eta + (Y - mu)/mu; zt = dev(z)
        H = np.linalg.inv((Xt*mu[:, None]).T@Xt); b = H@((Xt*mu[:, None]).T@zt)
        eta = z - (zt - Xt@b); mu = np.exp(eta)
        if np.abs(b - old).max() < 1e-11: break
        old = b
    B, G = meat(Xt, Y - mu, d); k = len(x)
    return pack(b[:k], (H@B@H*G/(G - 1))[:k, :k], G, len(d), d)


def wild(d, y, x):
    """Wild cluster bootstrap-t p-value: null imposed, Rademacher weights by route."""
    W = within(d, [y, x]); Y, X = W[:, 0], W[:, 1]
    g = pd.factorize(d.route)[0]; G = g.max() + 1; rng = np.random.default_rng(SEED)
    def t(Y):
        b = X@Y/(X@X); s = np.bincount(g, X*(Y - X*b)); return b*(X@X)/np.sqrt(s@s)
    mon = pd.get_dummies(d.t).to_numpy(float)[:, 1:]; a = pd.factorize(d.acct_id)[0]
    mon = mon - np.column_stack([np.bincount(a, m)/np.bincount(a) for m in mon.T])[a]
    P = np.linalg.pinv(mon); t0 = t(Y); ts = np.empty(BOOT_REPS)
    for r in range(BOOT_REPS):                # household effects are nested in routes
        Ys = Y*rng.choice([-1., 1.], G)[g]; ts[r] = t(Ys - mon@(P@Ys))
    return float((np.abs(ts) >= abs(t0)).mean())


def wald(r, L):
    L = np.atleast_2d(np.array(L, float)); m = L@r["b"]; V = L@r["V"]@L.T
    F = m@np.linalg.solve(V, m)/len(L); return F, stats.f.sf(F, len(L), r["G"] - 1)


def lin(r, c):
    c = np.array(c, float); e = c@r["b"]; s = np.sqrt(c@r["V"]@c)
    return e, s, 2*stats.t.sf(abs(e/s), r["G"] - 1)


def show(name, r, labels):
    RES[name] = {k: (v.tolist() if isinstance(v, np.ndarray) else float(v))
                 for k, v in r.items() if k != "V"}
    print(f"\n{name}   N={r['n']:,}  households={r['hh']}  routes={r['G']}"
          + (f"  R2={r['r2']:.3f}" if "r2" in r else "") + (f"  F={r['F']:.1f}" if "F" in r else ""))
    for i, l in enumerate(labels):
        print(f"   {l:26s}{r['b'][i]:9.4f} ({r['se'][i]:.4f})  p={r['p'][i]:.3f}"
              f"  [{r['lo'][i]:.3f}, {r['hi'][i]:.3f}]")


def note(name, *v):
    RES[name] = [float(x) for x in v]; print(f"   {name}: " + ", ".join(f"{x:.4f}" for x in v))


# ---- Table 3 -----------------------------------------------------------------
show("T3 col 1", ols(est, "lnuse", ["did", "mesa", "post"]), ["Mesa x Post", "Mesa", "Post"])
main = fe(est, "lnuse", ["did"]); show("T3 col 2", main, ["Mesa x Post"])
note("wild cluster bootstrap p", wild(est, "lnuse", "did"))
r = fe(est, "lnuse", ["did", "did_summer", "mesa_summer"])
show("T3 col 3", r, ["Mesa x Post", "Mesa x Post x Summer", "Mesa x Summer"])
note("summer total (est, se, p)", *lin(r, [1, 1, 0]))

# ---- gallons (Section 5.1) ---------------------------------------------------
m = est[(est.mesa == 1) & (est.post == 0)].use_kgal.mean()
note("Mesa pre mean, estimation sample", m)
note("main effect x mean, gallons (est, se, lo, hi)",
     *[1000*m*main[k][0] for k in ("b", "se", "lo", "hi")])
note("Mesa pre mean incl. zeros", actual[(actual.mesa == 1) & (actual.post == 0)].use_kgal.mean())

# ---- Figure 2 and event-study tests ------------------------------------------
ev = fe(est, "lnuse", EV)
PER = ["Jun-Aug 22", "Sep-Nov 22", "Dec-Feb 23", "Mar-May 23",
       "Jun-Aug 23", "Sep-Nov 23", "Dec-Feb 24", "Mar-May 24"]
show("Event study", ev, [p for i, p in enumerate(PER) if i != 3])
I = np.eye(7)
note("pre joint F, p", *wald(ev, I[:3])); note("post joint F, p", *wald(ev, I[3:]))
note("post equal F, p", *wald(ev, [I[3]-I[4], I[4]-I[5], I[5]-I[6]]))
note("mean of last three post (est, se, p)", *lin(ev, (I[4]+I[5]+I[6])/3))
note("first post minus mean of last three", *lin(ev, I[3]-(I[4]+I[5]+I[6])/3))

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif"],
                     "font.size": 12})
x = np.array([0, 1, 2, 4, 5, 6, 7]); f, ax = plt.subplots(figsize=(6.2, 3.3), dpi=300)
ax.axhline(0, color="0.5", lw=.8); ax.axvline(3.5, color="k", ls=":", lw=1.1)
ax.errorbar(x, ev["b"], yerr=ev["hi"] - ev["b"], fmt="o", color="k", ms=5, capsize=3.5, lw=1.3)
ax.plot(3, 0, "o", mfc="white", mec="k", ms=5.5, zorder=5)
ax.set_xticks(range(8), [p.split(" ")[0].replace("-", "–") + "\n" + y for p, y in
              zip(PER, ["2022", "2022", "2022–23", "2023", "2023", "2023", "2023–24", "2024"])], fontsize=10.5)
ax.set_ylabel("Effect on log use"); ax.set_ylim(-.18, .12); ax.set_xlim(-.5, 7.5)
ax.set_yticks([-.15, -.10, -.05, 0, .05, .10], ["−0.15", "−0.10", "−0.05", "0", "0.05", "0.10"])
ax.text(3.58, .104, "Surcharge begins", fontsize=10.5, va="center")
ax.text(3, .012, "reference", fontsize=9.5, ha="center")
ax.spines[["top", "right"]].set_visible(False); f.tight_layout(); f.savefig(f"{OUT}/fig2.png"); plt.close(f)

# ---- Table 4: thirds of prior use --------------------------------------------
one = est.drop_duplicates("acct_id"); cuts = np.quantile(one.preuse, [1/3, 2/3])
note("cut points (kgal)", *cuts); est["third"] = np.digitize(est.preuse, cuts)
for k, l in enumerate(("lowest", "middle", "highest")):
    d = est[est.third == k]; o = d.drop_duplicates("acct_id"); mm = d[d.mesa == 1]
    show(f"T4 {l}", fe(d, "lnuse", ["did"]), ["Mesa x Post"])
    hh = mm.drop_duplicates("acct_id")
    note(f"T4 {l}: Mesa households, all households, mean prior use, change in log simulated price",
         o.mesa.sum(), len(o), o.preuse.mean(),
         np.log(charge(hh.preuse, np.ones(len(hh)))/charge(hh.preuse, np.zeros(len(hh)))).mean())
for k in range(3):                            # pooled, to test across thirds
    est[f"did{k}"] = est.did*(est.third == k)
TM = []
for k in (1, 2):
    for t in range(1, 24):
        est[f"tm{k}_{t}"] = ((est.third == k) & (est.t == t)).astype(float); TM.append(f"tm{k}_{t}")
r = fe(est, "lnuse", ["did0", "did1", "did2"] + TM); e = np.eye(len(r["b"]))
note("equal across thirds F, p", *wald(r, [e[0]-e[1], e[1]-e[2]]))
note("highest minus lowest", *lin(r, e[2]-e[0]))

# ---- Table 5: elasticity with respect to average price -----------------------
show("T5 col 1 first stage", fe(est, "lnap", ["lnsp"]), ["log simulated price"])
show("T5 col 2 2SLS", iv(est, "lnuse", "lnap", "lnsp"), ["log average price"])
show("T5 col 3 2SLS + Mesa x Post", iv(est, "lnuse", "lnap", "lnsp", ["did"]), ["log average price", "Mesa x Post"])
show("T5 col 4 2SLS + third x month", iv(est, "lnuse", "lnap", "lnsp", TM), ["log average price"])
show("Effect of surcharge on log average price", fe(est, "lnap", ["did"]), ["Mesa x Post"])

note("routes with households in each third", *est.groupby("third").route.nunique())

# ---- closed accounts and Table 6 ---------------------------------------------
acc = raw.groupby("acct_id").agg(mesa=("mesa", "first"), route=("route", "first"), last=("t", "max"))
acc["closed"] = (acc["last"] < 23).astype(int)
for s, l in ((1, "Mesa"), (0, "Valley")):
    a = acc[acc.mesa == s]; o = a[a["last"] >= 12]
    note(f"closed {l}: n, share, before June 2023, open in June 2023, closed after, share",
         a.closed.sum(), a.closed.mean(), (a["last"] < 12).sum(), len(o), o.closed.sum(), o.closed.mean())
show("closed on Mesa", ols(acc.reset_index(), "closed", ["mesa"]), ["Mesa"])
full = est[est.nbills == 24]
show("T6 col 1 open all 24 months", fe(full, "lnuse", ["did"]), ["Mesa x Post"])
show("   same accounts, 2SLS", iv(full, "lnuse", "lnap", "lnsp"), ["log average price"])
show("T6 col 2 Poisson, zeros kept", poisson(actual, "use_kgal", ["did"]), ["Mesa x Post"])
show("T6 col 3 levels (kgal), zeros kept", fe(actual, "use_kgal", ["did"]), ["Mesa x Post"])
show("   Poisson on estimation sample (no zeros)", poisson(est, "use_kgal", ["did"]), ["Mesa x Post"])
actual["zero"] = (actual.use_kgal == 0).astype(float)
show("   P(zero month)", fe(actual, "zero", ["did"]), ["Mesa x Post"])
json.dump(RES, open(f"{OUT}/results_v2.json", "w"), indent=1)
