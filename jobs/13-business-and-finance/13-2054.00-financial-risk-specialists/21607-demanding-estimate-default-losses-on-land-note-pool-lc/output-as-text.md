# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## land\_note\_pool\_risk.py

[Open the file](output/land_note_pool_risk.py) · Python code, 61 KB

```
#!/usr/bin/env python3
"""
land_note_pool_risk.py - credit loss on an offered pool of land notes, from Swiss Avenue's own history
======================================================================================================

WHAT IT DOES
  1. Reads our note tape, the Trinity ledger, the REO log, the repurchase claims and the offered tape.
  2. Re-counts every note's delinquency from its ORIGINAL schedule and the payments actually received
     (the term sheet's test), so extensions and seller re-aging do not hide a default.
  3. Fits: (a) the monthly chance of a first 90-day default by note age, down payment, seller and place;
           (b) what happens after default (extension, cure, foreclosure) and how long it takes;
           (c) months to resell and the price obtained, counting tracts still unsold.
  4. Simulates the offered pool many thousand times and runs each result through Option A, Option B and
     the alternative holdback.
  5. Writes the Excel workbook.

HOW TO RUN (about three minutes)
     pip install pandas numpy scipy openpyxl            (once)
     python land_note_pool_risk.py --inputs inputs --output output

FOR THE NEXT POOL
  Copy the CONFIG block below into a small text file, say pool5.json, with the lines that change
  (file names, seller, dates, price, terms), and add  --config pool5.json  to the command.
  The offered tape needs the same column headings as the LC-4 tape; the script stops and says which
  heading is missing if not. Same seed + same files = same numbers. A seller we have never bought from
  is treated as an average seller with a wide margin; say so in the memo.
"""
import argparse, json, os, re, sys
import numpy as np
import pandas as pd
from scipy import optimize, stats

CONFIG = {
    "pool": "LC-4",
    "seller": "Lone Cedar Ranches, LLC",       # spelled as in the note tape
    "note_tape": "SA_note_tape_2026-11-30.xlsx",
    "ledger": "servicing_ledger_2017-07_2026-11.csv",
    "reo_log": "REO_log.xlsx",
    "claims": "seller_repurchase_claims.xlsx",
    "offered_tape": "LC-4_offered_tape.xlsx",
    "offered_header_row": 4,                   # row of the tape holding the column headings
    "workbook": "LC-4_results.xlsx",
    "history_through": "2026-11-30",
    "cutoff": "2026-11-30",
    "closing": "2026-12-31",
    "price_pct": 0.82,
    "horizon_months": 36,                      # default window being measured
    "loss_limit": 400000,
    "confidence": 0.90,
    "max_removals": 15,                        # notes Buyer may drop before closing
    "holdback_pct": 0.08,                      # Option A
    "stepdown_month": 18, "stepdown_pct": 0.04, "holdback_end_month": 36,
    "repurchase_months": 12,                   # Option B
    "ask_holdback_pct": None,                  # None = smallest whole % that meets the limit + the cushion below
    "ask_cushion": 0.01,
    "ask_tail_share": 0.50,                    # share of unresolved balances kept in escrow after month 36
    "ask_outside_month": 9999,                 # last month for a draw; 9999 = until settled (tracts still unsold
                                               # at month 72 are appraised and charged at the estimated loss)
    "fallback_min_down": 0.05,                 # smaller pool: keep only notes with at least this down payment
    "n_sims": 40000,
    "seed": 20261217,
}
AGE_EDGES = [0, 12, 18, 24, 30, 36, 48, 60, 9999]      # installments scheduled since first due date
TAPE_COLS = ["Contract No.", "Subdivision", "County", "Acres", "Contract Date", "Sale Price", "Down Pmt %",
             "Amount Financed", "Rate", "Term (mo)", "P&I", "First Pmt Due", "Pmts Rec'd", "Next Due",
             "Maturity", "Principal Balance", "Status"]


# ------------------------------------------------------------------------------------------------ helpers
def mnum(x):
    """Calendar month number (year*12 + month-1) for a date or series of dates."""
    d = pd.DatetimeIndex(pd.to_datetime(x))
    return np.asarray(d.year * 12 + d.month - 1)

def m1(x):
    return int(mnum([x])[0])

def place_of(sub):
    """Later phases carry their own plat name; the place is the same road and sales office."""
    return re.sub(r"\s+(Ph|Phase)\.?\s*\d+$", "", str(sub).strip())

def age_bin(a):
    return np.clip(np.searchsorted(AGE_EDGES, a, side="left") - 1, 0, len(AGE_EDGES) - 2)

def balance(amt, rate, pmt, k):
    i = rate / 12.0
    g = (1 + i) ** k
    return amt * g - pmt * (g - 1) / i

def km_cdf(t, observed):
    """Kaplan-Meier: returns event times and probability mass; what is left over never happens."""
    t, observed = np.asarray(t, float), np.asarray(observed, bool)
    s, ts, ps = 1.0, [], []
    for u in np.unique(t[observed]):
        h = (observed & (t == u)).sum() / (t >= u).sum()
        ts.append(u); ps.append(s * h); s *= 1 - h
    return np.array(ts), np.array(ps)


# --------------------------------------------------------------------------------------------- 1. load
def load(cfg, folder):
    p = lambda k: os.path.join(folder, cfg[k])
    N = pd.read_excel(p("note_tape"), sheet_name="Notes").rename(columns={"Note ID": "id"})
    P = pd.read_excel(p("note_tape"), sheet_name="Pools", keep_default_na=False)
    L = pd.read_csv(p("ledger"))
    R = pd.read_excel(p("reo_log"), header=3).rename(columns={"Note ID": "id"})
    C = pd.read_excel(p("claims")).rename(columns={"Note ID": "id"})
    O = pd.read_excel(p("offered_tape"), header=cfg["offered_header_row"] - 1)
    miss = [c for c in TAPE_COLS if c not in O.columns]
    if miss:
        sys.exit("The offered tape is missing these headings: " + ", ".join(miss))
    total = O.loc[O["Contract No."].astype(str).str.lower().eq("total"), "Principal Balance"]
    O = O[O["First Pmt Due"].notna()].reset_index(drop=True)
    P = P[P["Pool"] != ""]
    checks = []
    def chk(name, value, ok): checks.append((name, value, "OK" if ok else "CHECK"))
    chk("Offered notes on tape", len(O), O["Contract No."].is_unique)
    if len(total): chk("Offered balance less tape total", round(O["Principal Balance"].sum() - total.iloc[0], 2),
                       abs(O["Principal Balance"].sum() - total.iloc[0]) < .05)
    r = balance(O["Amount Financed"], O["Rate"], O["P&I"], O["Pmts Rec'd"]) - O["Principal Balance"]
    chk("Offered balance v. payments received: largest difference", round(r.abs().max(), 2), r.abs().max() < 1)
    chk("Our notes: duplicate IDs", int(N.id.duplicated().sum()), N.id.is_unique)
    r = balance(N["Original Principal"], N["Note Rate"], N["P&I"], mnum(N["Next Due at Boarding"]) - mnum(N["First Pmt Due"])) - N["UPB at Purchase"]
    chk("Our notes: balance at purchase v. schedule, largest difference", round(r.abs().max(), 2), r.abs().max() < 1)
    cnt = N.groupby("Pool").size().reindex(P["Pool"]).values
    chk("Pools tab note counts v. tape", int((cnt != P["Notes"].astype(int).values).sum()), (cnt == P["Notes"].astype(int).values).all())
    chk("Ledger: duplicate note-months", int(L.duplicated(["note_id", "period"]).sum()), not L.duplicated(["note_id", "period"]).any())
    f = L[L.txn == "FCL"].set_index("note_id").upb_end
    d = (R.set_index("id")["UPB at Title"] - f).abs()
    chk("REO log v. ledger title balance, largest difference", round(float(d.max()), 2), d.notna().all() and d.max() < .01)
    return N, P, L, R, C, O, checks


# ------------------------------------------------------------------------- 2. rebuild true delinquency
def rebuild(cfg, N, L, R, C):
    N["fm"], N["pm"] = mnum(N["First Pmt Due"]), mnum(N["Purchase Date"])
    N["k0"] = mnum(N["Next Due at Boarding"]) - N.fm
    N["place"] = N.Subdivision.map(place_of)
    N["own"] = (N.Seller == cfg["seller"]).astype(int)
    L = L.rename(columns={"note_id": "id"})
    L["per"] = mnum(L.period + "-01")
    L = L.merge(N[["id", "Pool", "fm", "pm", "k0", "place", "own", "Down Pmt %"]], on="id").sort_values(["id", "per"]).reset_index(drop=True)
    L["paid"] = L.k0 + L.groupby("id").pmts_applied.cumsum()
    L["age"] = L.per - L.fm + 1                       # installments due so far on the original schedule
    L["beh"] = L.age - L.paid                         # 1 = 30 days past due, 2 = 60, 3 = 90 (MBA)
    nd = L.next_due.notna()
    L["sys_beh"] = np.nan
    L.loc[nd, "sys_beh"] = (L.per[nd] - mnum(L.next_due[nd] + "-01") + 1).clip(lower=0)
    L["mob"] = L.per - L.pm
    live = ~L.txn.isin(["PIF", "FCL"])
    g = lambda m: N.id.map(L[m].groupby("id").per.min())
    N["t90"] = g(live & (L.beh >= 3))
    N["t90_sys"] = g(live & (L.sys_beh >= 3))
    N["t_ext"], N["t_title"], N["t_pif"] = g(L.txn == "EXT"), g(L.txn == "FCL"), g(L.txn == "PIF")
    bought = set(C.loc[C.Status == "Paid", "id"])
    N["repurchased"] = N.id.isin(bought)
    L["t90"] = L.id.map(N.set_index("id").t90)
    D = L[L.per <= L.t90.fillna(1e9)].copy()          # note-months up to first 90-day default
    D["ev"] = (D.per == D.t90).astype(float)
    D["rp"] = (D.id.isin(bought) & (D.txn == "PIF") & D.t90.isna()).astype(int)   # bought back at 60 days
    D["pif"] = ((D.txn == "PIF") & (D.rp == 0) & ~D.id.isin(bought)).astype(int)
    return N, L, D


# --------------------------------------------------------------------------------------- 3a. default model
def roll_rates(N, D):
    """Share of notes first reaching 60 days that went on to 90 (notes the seller bought back excluded)."""
    f = D[D.beh >= 2].groupby("id").head(1)
    f = f[~f.id.isin(N.id[N.repurchased])]
    hit = f.id.isin(N.id[N.t90.notna()])
    return {k: (int(hit[f.own == k].sum()), int((f.own == k).sum())) for k in (0, 1)}

def fit_default(D, roll, drop_pool=None):
    """Poisson (piecewise-constant hazard) with a normal random effect for each place and each pool within
    a place. Notes bought back at 60 days count as the fraction of a default our other 60-day notes became."""
    g = D[D.mob >= 3]                                 # a note boarded current cannot be 90 days before month 3
    if drop_pool: g = g[g.Pool != drop_pool]
    g = g.assign(y=np.where(g.rp == 1, np.where(g.own == 1, roll[1], roll[0]), g.ev), dp=g["Down Pmt %"].clip(upper=.35), a=age_bin(g.age))
    c = g.groupby(["a", "dp", "own", "place", "Pool"]).agg(y=("y", "sum"), E=("y", "size")).reset_index()
    places = sorted(c.place.unique()); c["pp"] = c.place + "|" + c.Pool; pps = sorted(c.pp.unique())
    nA = len(AGE_EDGES) - 1
    X = np.column_stack([np.eye(nA)[c.a], c.dp, c.own, pd.get_dummies(c.place)[places].values.astype(float), pd.get_dummies(c.pp)[pps].values.astype(float)])
    y, E = c.y.values, c.E.values.astype(float)
    has_own = c.own.sum() > 0
    m0 = np.r_[np.full(nA, -5.), np.zeros(2 + len(places) + len(pps))]
    cells, th = [], m0.copy()
    for tu in (.1, .2, .3, .4, .5, .6, .7, .85, 1.0, 1.2):
        for tw in (.02, .1, .2, .3, .45):
            pr = np.r_[np.full(nA, 1 / 25.), 1 / 100., 1 / 4., np.full(len(places), tu ** -2), np.full(len(pps), tw ** -2)]
            for _ in range(60):
                mu = E * np.exp(X @ th); H = (X.T * mu) @ X + np.diag(pr)
                d = np.linalg.solve(H, X.T @ (y - mu) - pr * (th - m0)); th = th + d
                if abs(d).max() < 1e-8: break
            mu = E * np.exp(X @ th)
            lml = (y * (X @ th) - mu).sum() - .5 * (pr * (th - m0) ** 2).sum() + .5 * np.log(pr).sum() - .5 * np.linalg.slogdet(H)[1]
            lml += -.5 * (tu / .5) ** 2 - .5 * (tw / .25) ** 2        # half-normal priors on the two spreads
            cells.append((lml, tu, tw, th.copy(), np.linalg.cholesky(np.linalg.inv(H))))
    w = np.array([z[0] for z in cells]); w = np.exp(w - w.max()); w /= w.sum()
    mean = sum(wi * z[3] for wi, z in zip(w, cells))
    var = sum(wi * ((z[4] ** 2).sum(1) + (z[3] - mean) ** 2) for wi, z in zip(w, cells))
    return dict(cells=cells, w=w, places=places, nA=nA, mean=mean, sd=np.sqrt(var), has_own=has_own,
                tu=sum(wi * z[1] for wi, z in zip(w, cells)), tw=sum(wi * z[2] for wi, z in zip(w, cells)), events=y.sum(), months=E.sum())

def draw_default(fit, offered_subs, own, n, rng, spread=1.0):
    """Posterior draws: age effects, down payment, seller, and one effect per offered subdivision."""
    nA, pl = fit["nA"], fit["places"]
    pick = rng.choice(len(fit["w"]), n, p=fit["w"])
    z = rng.standard_normal((n, len(fit["mean"])))
    th = np.empty_like(z); tu = np.empty(n); tw = np.empty(n)
    for k in np.unique(pick):
        m = pick == k; c = fit["cells"][k]
        th[m] = c[3] + z[m] @ c[4].T; tu[m], tw[m] = c[1], c[2]
    seller = th[:, nA + 1] if fit["has_own"] else rng.normal(0, .4, n)
    if not own: seller = np.zeros(n)
    U, newplace = {}, {}
    for s in offered_subs:
        q = place_of(s)
        if q not in newplace:
            newplace[q] = th[:, nA + 2 + pl.index(q)] if q in pl else rng.standard_normal(n) * tu * spread
        U[s] = newplace[q] + rng.standard_normal(n) * tw * spread
    return th[:, :nA], th[:, nA], seller, U


# ----------------------------------------------------------------------------- 3b. what follows a default
def fit_after(cfg, N, L):
    end = m1(cfg["history_through"])
    q = N[N.t90.notna() & ~N.repurchased]
    ext = q.t_ext.notna()
    obs = end - q.t90
    a = q[~ext & (obs >= 7)]; b = q[ext & (obs >= 18)]
    out = dict(ext=(int(ext.sum()), len(q)), title_noext=(int(a.t_title.notna().sum()), len(a)), title_ext=(int(b.t_title.notna().sum()), len(b)))
    d = (q.t_title - q.t90)
    out["lag_noext"], out["lag_ext"] = d[~ext & d.notna()].values, d[ext & d.notna()].values
    # after an extension: months until the buyer is next 1 (and 2) payments short again
    f1, f2, last, ti = [], [], [], []
    for i, e in N[N.t_ext.notna()][["id", "t_ext"]].values:
        z = L[(L.id == i) & (L.per > e)]
        if not len(z): continue
        last.append(z.per.max() - e)
        for lst, k in ((f1, 4), (f2, 5)): lst.append(z[(z.beh >= k) & (z.txn != "PIF")].per.min() - e)
        ti.append((z.txn == "FCL").any())
    f1, f2, last, ti = map(np.array, (f1, f2, last, ti))
    out["next_miss1"] = km_cdf(np.where(np.isnan(f1), last, f1), ~np.isnan(f1))
    out["next_miss2"] = km_cdf(np.where(np.isnan(f2), last, f2), ~np.isnan(f2))
    known = ~np.isnan(f1) & (ti | (last - np.nan_to_num(f1) >= 8))
    out["title_miss_again"] = (int((ti & known).sum()), int(known.sum()))
    return out

def fit_30(D, roll):
    """Chance that a note one payment behind goes straight on to 90 days (this seller's notes if any)."""
    d = D.copy(); d["nb"] = d.groupby("id").beh.shift(-1)
    if d.own.sum() > 0: d = d[d.own == 1]
    k = 1 if d.own.sum() > 0 else 0
    d["npif"] = d.groupby("id").pif.shift(-1)
    a = d[(d.beh == 1) & d.nb.notna() & (d.npif != 1)]          # an ordinary payoff is not a missed payment
    return float((a.nb >= 2).mean() * roll[k]), len(a)


# ---------------------------------------------------------------------------------- 3c. resale model
def fit_resale(cfg, N, R, fit):
    t_end = pd.Timestamp(cfg["history_through"])
    R["sold"] = R["REO Status"].eq("Sold")
    R["months"] = (R["Resale Closing Date"].fillna(t_end) - R["Title Date"]).dt.days / 30.4375
    for c in ("Legal & Trustee", "Property Taxes Paid", "Cleanup / Mowing", "Commission & Closing"): R[c] = R[c].fillna(0)
    R["other"] = R["Legal & Trustee"] + R["Property Taxes Paid"] + R["Cleanup / Mowing"]
    R["net"] = R["Gross Resale Price"] - R["Commission & Closing"] - R["other"]
    R["loss"] = (R["UPB at Title"] - R.net).clip(lower=0)
    R["place"] = R.Subdivision.map(place_of)
    R["own"] = R.id.map(N.set_index("id").own)
    s = R[R.sold]
    # months from title to resale: lognormal after a 1.5-month minimum, unsold tracts counted as still running
    lag = 1.5
    def nll(p):
        tt = np.maximum(R.months - lag, .05); sc, k = np.exp(p)
        return -np.where(R.sold, stats.lognorm.logpdf(tt, k, scale=sc), stats.lognorm.logsf(tt, k, scale=sc)).sum()
    o = optimize.minimize(nll, [2.2, 0.], method="Nelder-Mead"); tscale, tsig = np.exp(o.x)
    # price / original price = exp(a + b*sqrt(months) + c*place default effect + place effect + noise)
    pe = dict(zip(fit["places"], fit["mean"][fit["nA"] + 2:fit["nA"] + 2 + len(fit["places"])]))
    y = np.log(s["Gross Resale Price"] / s["Original Sale Price"]).values
    X = np.column_stack([np.ones(len(s)), np.sqrt(s.months), s.place.map(pe)])
    pls = sorted(s.place.unique()); Z = pd.get_dummies(s.place)[pls].values.astype(float)
    def gll(p):
        V = np.exp(2 * p[0]) * np.eye(len(y)) + np.exp(2 * p[1]) * Z @ Z.T; Vi = np.linalg.inv(V)
        A = X.T @ Vi @ X; b = np.linalg.solve(A, X.T @ Vi @ y); r = y - X @ b
        return .5 * (np.linalg.slogdet(V)[1] + np.linalg.slogdet(A)[1] + r @ Vi @ r)
    o = optimize.minimize(gll, [-1.6, -2.], method="Nelder-Mead"); se, sv = np.exp(o.x)
    XZ = np.column_stack([X, Z]); A = XZ.T @ XZ / se ** 2 + np.diag(np.r_[1e-6, 1e-6, 1e-6, np.full(len(pls), sv ** -2)])
    cov = np.linalg.inv(A); beta = cov @ XZ.T @ y / se ** 2
    P0 = R["Original Sale Price"]; W = np.column_stack([np.ones(len(R)), P0, P0 * R.months])
    cb = np.linalg.lstsq(W, R.other, rcond=None)[0]; csd = np.std(R.other - W @ cb)
    comm = (s["Commission & Closing"] / s["Gross Resale Price"]).mean()
    return dict(lag=lag, tscale=tscale, tsig=tsig, tn=len(R), beta=beta, chol=np.linalg.cholesky(cov), se=se, sv=sv, places=pls, cb=cb, csd=csd, comm=comm,
                beta_sd=np.sqrt(np.diag(cov)))


# ------------------------------------------------------------------------------------ 4. offered tape
def prepare_offer(cfg, O):
    cut = m1(cfg["cutoff"])
    O["due"] = cut - mnum(O["First Pmt Due"]) + 1
    O["beh"] = (O.due - O["Pmts Rec'd"]).clip(lower=0)
    O["sys_beh"] = (cut - mnum(O["Next Due"]) + 1).clip(min=0)
    O["moved"] = mnum(O["Next Due"]) - mnum(O["First Pmt Due"]) - O["Pmts Rec'd"]     # months the seller moved the due date
    O["mat_moved"] = mnum(O["Maturity"]) - mnum(O["First Pmt Due"]) + 1 - O["Term (mo)"]
    O["grp"] = np.select([O.beh >= 3, O.beh == 2, (O.beh == 1) & (O.moved > 0), O.beh == 1], ["already90", "behind2", "reaged1", "behind1"], "current")
    return O


# -------------------------------------------------------------------------------------- 5. simulation
def simulate(cfg, O, fit, after, p30, rs, prepay, n, seed, own=1, stress=None):
    """Month 0 = the closing month-end; month 1 = the first full month after closing."""
    st = dict(haz=1.0, price=1.0, slow=1.0, spread=1.0); st.update(stress or {})
    rng = np.random.default_rng(seed); J = len(O); H = cfg["horizon_months"]
    off = m1(cfg["closing"]) - m1(cfg["cutoff"])
    A, bdp, sel, U = draw_default(fit, sorted(O.Subdivision.unique()), own, n, rng, st["spread"])
    dp = O["Down Pmt %"].clip(upper=.35).values; due = O.due.values
    subU = np.stack([U[s] for s in O.Subdivision], 1)
    lin = bdp[:, None] * dp[None, :] + sel[:, None] + subU + np.log(st["haz"])
    grp = O.grp.values
    pay = rng.exponential(1 / prepay, (n, J))                         # month paid off early (after closing)
    dflt = np.full((n, J), np.inf)
    # current notes: first possible 90-day month is three month-ends after the cut-off
    for base, start in ((grp == "current", 3 - off), (grp == "behind1", 6 - off)):
        idx = np.where(base)[0]
        if not len(idx): continue
        thr, cum = rng.exponential(1., (n, len(idx))), np.zeros((n, len(idx)))
        for m in range(max(start, 1), H + 1):
            cum += np.exp(A[:, age_bin(due[idx] + off + m)] + lin[:, idx])
            hit = (cum >= thr) & np.isinf(dflt[:, idx]) & (pay[:, idx] > m)
            t = dflt[:, idx]; t[hit] = m; dflt[:, idx] = t
    idx = np.where(grp == "behind1")[0]
    quick = rng.random((n, len(idx))) < min(p30 * st["haz"], .95)
    t = dflt[:, idx]; t[quick] = np.where(rng.random(quick.sum()) < .85, 2 - off, 3 - off); dflt[:, idx] = t
    for g, key in (("behind2", "next_miss1"), ("reaged1", "next_miss2")):
        idx = np.where(grp == g)[0]
        if not len(idx): continue
        ts, ps = after[key]; c = np.cumsum(ps); k = np.searchsorted(c, rng.random((n, len(idx))))
        t = np.append(ts, np.inf)[k] - off
        t[(t > H) | (pay[:, idx] < t)] = np.inf; dflt[:, idx] = t
    # A note that reaches 90 days by the closing date itself is not a Defaulted Note under section 4
    early = (dflt <= 0) | (grp == "already90")[None, :]
    isdef = np.isfinite(dflt) & ~early
    # after default
    B = lambda kn: rng.beta(kn[0] + .5, kn[1] - kn[0] + .5, n)[:, None]
    pe, pn, px, pa = B(after["ext"]), B(after["title_noext"]), B(after["title_ext"]), B(after["title_miss_again"])
    ext = rng.random((n, J)) < pe
    title = np.where(ext, rng.random((n, J)) < px, rng.random((n, J)) < pn)
    lag = np.where(ext, rng.choice(after["lag_ext"], (n, J)), rng.choice(after["lag_noext"], (n, J)))
    al = np.where(grp == "already90")[0]
    if len(al):                                                       # the buyer is already extended by the seller
        again = O.sys_beh.values[al] >= 1
        title[:, al] = rng.random((n, len(al))) < np.where(again[None, :], pa, px)
        lag[:, al] = np.where(again[None, :], rng.choice(after["lag_noext"], (n, len(al))) + 1, np.maximum(rng.choice(after["lag_ext"], (n, len(al))) - 5, 1))
    d0 = np.where(np.isfinite(dflt), np.maximum(dflt, 0), 0)
    title &= isdef | early
    tsell = rs["lag"] + np.exp(np.log(rs["tscale"] * st["slow"]) + rng.normal(0, rs["tsig"] / np.sqrt(rs["tn"]), n)[:, None] + rs["tsig"] * rng.standard_normal((n, J)))
    tsell = np.minimum(tsell, 120)
    sale = np.where(title, d0 + lag + tsell, np.inf)
    # price
    b = rs["beta"] + rng.standard_normal((n, len(rs["beta"]))) @ rs["chol"].T
    v, seen = {}, {}
    for s in sorted(O.Subdivision.unique()):
        q = place_of(s)
        if q not in seen: seen[q] = b[:, 3 + rs["places"].index(q)] if q in rs["places"] else rs["sv"] * rng.standard_normal(n)
        v[s] = seen[q] + b[:, 2] * U[s]
    V = np.stack([v[s] for s in O.Subdivision], 1)
    P0 = O["Sale Price"].values
    ratio = np.exp(b[:, [0]] + b[:, [1]] * np.sqrt(tsell) + V + rs["se"] * rng.standard_normal((n, J))) * st["price"]
    other = np.maximum(rs["cb"][0] + P0 * (rs["cb"][1] + rs["cb"][2] * tsell) + rs["csd"] * rng.standard_normal((n, J)), 500)
    k = np.where(isdef, np.maximum(due + off + d0 - np.maximum(O.beh.values, 3), O["Pmts Rec'd"].values), O["Pmts Rec'd"].values)
    upb = balance(O["Amount Financed"].values, O["Rate"].values, O["P&I"].values, k)
    loss = np.where(title, np.maximum(upb - (ratio * P0 * (1 - rs["comm"]) - other), 0), 0.)
    resolved = np.where(title, sale, np.where(isdef, d0 + lag, np.inf))
    return dict(dflt=dflt, isdef=isdef, early=early, title=title, sale=sale, loss=loss, upb=upb, resolved=resolved, U=U)


# ------------------------------------------------------------------------------------- 6. credit support
def option_a(S, keep, H0, step_m, step_amt, end_m):
    """Escrow draws. Section 6: at step_m the fund drops to step_amt less prior draws; nothing after end_m."""
    L = np.where(S["isdef"], S["loss"], 0.)[:, keep]; t = S["sale"][:, keep]
    e = np.where(t <= step_m, L, 0).sum(1); l = np.where((t > step_m) & (t <= end_m), L, 0).sum(1)
    d1 = np.minimum(e, H0); left = np.minimum(np.maximum(step_amt - d1, 0), H0 - d1)
    return d1 + np.minimum(l, left)

def option_b(S, keep, months, pay):
    """Loss avoided on Defaulted Notes inside the repurchase window; pay = chance the seller performs."""
    m = S["isdef"][:, keep] & (S["dflt"][:, keep] <= months)
    return np.where(m & pay[:, keep], S["loss"][:, keep], 0.).sum(1)

def option_ask(S, keep, H0, H, tail, outside):
    """No step-down. After month H keep only `tail` x balance of Defaulted Notes not yet resolved, to `outside`."""
    L = np.where(S["isdef"], S["loss"], 0.)[:, keep]; t = S["sale"][:, keep]
    d1 = np.minimum(np.where(t <= H, L, 0).sum(1), H0)
    open_ = np.where(S["isdef"][:, keep] & (S["resolved"][:, keep] > H), S["upb"][:, keep], 0).sum(1)
    fund = np.minimum(H0 - d1, tail * open_)
    return d1 + np.minimum(np.where((t > H) & (t <= outside), L, 0).sum(1), fund), fund

def seller_records(cfg, C):
    """Share of demands this seller paid, pool by pool (demands withdrawn because the buyer caught up left out)."""
    c = C[(C.Seller == cfg["seller"]) & (C.Status != "Withdrawn")]
    if not len(c): c = C[C.Status != "Withdrawn"]
    return c.sort_values("Demand Date").groupby("Pool", sort=False).Status.agg(lambda s: (s == "Paid").mean())


# ------------------------------------------------------------------------------------------------ main run
def analyse(cfg, folder, verbose=True):
    say = print if verbose else (lambda *a: None)
    N, P, L, R, C, O, checks = load(cfg, folder)
    N, L, D = rebuild(cfg, N, L, R, C)
    rr = roll_rates(N, D); roll = {k: (v[0] / v[1] if v[1] else .6) for k, v in rr.items()}
    fit = fit_default(D, roll); after = fit_after(cfg, N, L); p30, n30 = fit_30(D, roll)
    prepay = D.pif.sum() / len(D)
    rs = fit_resale(cfg, N, R, fit); O = prepare_offer(cfg, O)
    own = int((N.Seller == cfg["seller"]).any())
    n = cfg["n_sims"]; say("Simulating", n, "outcomes ...")
    S = simulate(cfg, O, fit, after, p30, rs, prepay, n, cfg["seed"], own=1)
    # notes to drop: worst first on the term-sheet count, at least 60 days behind
    worst = O.index[O.beh >= 2]; worst = O.loc[worst].sort_values("beh", ascending=False).index[:cfg["max_removals"]]
    O["remove"] = O.index.isin(worst)
    return dict(cfg=cfg, N=N, P=P, L=L, R=R, C=C, O=O, D=D, S=S, rr=rr, roll=roll, fit=fit, after=after, p30=p30, n30=n30, prepay=prepay, rs=rs, checks=checks,
                rec=seller_records(cfg, C))

def q(x, p): return float(np.quantile(x, p))

def results(M, sizing=("offered", "trimmed")):
    cfg, O, S = M["cfg"], M["O"], M["S"]; n = len(S["loss"]); J = len(O); c = cfg["confidence"]
    rng = np.random.default_rng(cfg["seed"] + 1); rec = M["rec"].values
    regime = rec[rng.integers(0, len(rec), n)]; u = rng.random((n, J))
    pays = {"full": np.ones((n, J), bool), "record": u < regime[:, None], "last": u < rec[-1]}
    out = {}
    trim = ~O["remove"].values; small = trim & (O["Down Pmt %"].values >= cfg["fallback_min_down"])
    for name, keep in (("offered", np.ones(J, bool)), ("trimmed", trim), ("small", small)):
        pp = cfg["price_pct"] * O["Principal Balance"].values[keep].sum()
        cov = np.where(S["isdef"], S["loss"], 0)[:, keep].sum(1); unc = np.where(S["early"], S["loss"], 0)[:, keep].sum(1); tot = cov + unc
        sup = {"none": np.zeros(n), "A": option_a(S, keep, cfg["holdback_pct"] * pp, cfg["stepdown_month"], cfg["stepdown_pct"] * pp, cfg["holdback_end_month"])}
        for k in pays: sup["B_" + k] = option_b(S, keep, cfg["repurchase_months"], pays[k])
        out[name] = dict(keep=keep, n=int(keep.sum()), upb=O["Principal Balance"].values[keep].sum(), price=pp, defaults=S["isdef"][:, keep].sum(1), covered=cov, uncovered=unc,
                         total=tot, support=sup)
    # size the alternative
    for name in sizing:
        z = out[name]; f = lambda pct: q(z["total"] - option_ask(S, z["keep"], pct * z["price"], cfg["horizon_months"], cfg["ask_tail_share"], cfg["ask_outside_month"])[0], c)
        grid = np.arange(.04, .351, .01); vals = [f(g) for g in grid]
        ok = [g for g, v in zip(grid, vals) if v <= cfg["loss_limit"]]
        z["ask_grid"] = (grid, vals); z["ask_min"] = round(ok[0], 2) if ok else None
        z["ask_exact"] = optimize.brentq(lambda g: f(g) - cfg["loss_limit"], .02, .45) if f(.02) > cfg["loss_limit"] > f(.45) else np.nan
    z = out["trimmed"]; pct = cfg["ask_holdback_pct"] or round((z["ask_min"] or .34) + cfg["ask_cushion"], 2)
    z["ask_pct"] = pct; z["support"]["ask"], z["tail_fund"] = option_ask(S, z["keep"], pct * z["price"], cfg["horizon_months"], cfg["ask_tail_share"], cfg["ask_outside_month"])
    z = out["small"]; z["support"]["ask"], _ = option_ask(S, small, cfg["holdback_pct"] * z["price"], cfg["horizon_months"], cfg["ask_tail_share"], cfg["ask_outside_month"])
    return out

def backtest(M, n=4000):
    """Leave each pool out, refit, and forecast its 90-day defaults over its first 36 months with us."""
    cfg, N, D = M["cfg"], M["N"], M["D"]; end = m1(cfg["history_through"]); rows = []
    for j, p in enumerate(M["P"]["Pool"]):
        f = fit_default(D, M["roll"], drop_pool=p); d = N[N.Pool == p]; rng = np.random.default_rng(900 + j)
        H = min(cfg["horizon_months"], end - int(d.pm.iloc[0])); own = int(d.own.iloc[0])
        A, b, sel, U = draw_default(f, sorted(d.Subdivision.unique()), own, n, rng)
        lin = b[:, None] * d["Down Pmt %"].clip(upper=.35).values + sel[:, None] + np.stack([U[s] for s in d.Subdivision], 1)
        thr = rng.exponential(1., lin.shape); pay = rng.exponential(1 / M["prepay"], lin.shape); cum = np.zeros(lin.shape); hit = np.zeros(lin.shape, bool)
        k0 = (d.pm - d.fm + 1).values
        for m in range(3, H + 1):
            cum += np.exp(A[:, age_bin(k0 + m)] + lin); hit |= (cum >= thr) & (pay > m)
        cnt = hit.sum(1); w = D[(D.Pool == p) & (D.mob <= H)]
        act = w.ev.sum() + w.rp.sum() * M["roll"][own]
        rows.append((p, len(d), H, cnt.mean(), q(cnt, .1), q(cnt, .9), act))
    return pd.DataFrame(rows, columns=["Pool", "Notes", "Months observed", "Forecast", "Low (10%)", "High (90%)", "Actual"])

def sensitivities(M, base, n=15000):
    cfg, O, D, N = M["cfg"], M["O"], M["D"], M["N"]; rows = []
    def run(label, fit=None, p30=None, stress=None):
        S = simulate(cfg, O, fit or M["fit"], M["after"], p30 or M["p30"], M["rs"], M["prepay"], n, cfg["seed"], stress=stress)
        M2 = dict(M, S=S, cfg=dict(cfg, ask_holdback_pct=base["trimmed"]["ask_pct"])); r = results(M2, ("trimmed",)); o, t = r["offered"], r["trimmed"]
        rows.append((label, o["defaults"].mean(), o["total"].mean(), q(o["total"], .9), q(o["total"] - o["support"]["A"], .9), q(o["total"] - o["support"]["B_full"], .9),
                     q(t["total"] - t["support"]["ask"], .9), t["ask_exact"]))
    run("Base case")
    for lab, r in (("Every note sold back at 60 days would have reached 90", {0: 1., 1: 1.}), ("Only half of them would have", {0: .5, 1: .5})):
        run(lab, fit_default(D, r), p30=M["p30"] * r[1] / M["roll"][1])
    run("Defaults 20% more frequent", stress=dict(haz=1.2)); run("Defaults 20% less frequent", stress=dict(haz=.8))
    run("Resale prices 10% lower", stress=dict(price=.9)); run("Resale prices 10% higher", stress=dict(price=1.1))
    run("Land takes 50% longer to sell", stress=dict(slow=1.5))
    D0 = D.assign(own=0); run("Treat seller as no different from our other sellers", fit_default(D0, {0: np.average([M["roll"][0], M["roll"][1]]), 1: .6}))
    run("Ignore that new subdivisions differ from one another (understates the bad case)", stress=dict(spread=0.0))
    return pd.DataFrame(rows, columns=["Case", "Expected defaults", "Expected loss", "90% loss", "90% left with us: Option A", "90% left with us: Option B if fully honored",
                                       "90% left with us: terms we would ask for", "Holdback % needed (late notes removed)"])


# -------------------------------------------------------------------------------------------- 7. workbook
GROUP = {"current": "Current", "behind1": "One payment behind", "reaged1": "One payment behind (seller moved due date)",
         "behind2": "60 days past due (seller moved due date)", "already90": "Already 90+ days past due"}

def history_table(M):
    cfg, N, R, C = M["cfg"], M["N"], M["R"], M["C"]; rows = []; W = cfg["horizon_months"]
    for p in M["P"]["Pool"]:
        d = N[N.Pool == p]; r = R[R.Pool == p]; own = int(d.own.iloc[0])
        bb = d.repurchased & d.t90.isna(); in36 = lambda t: (t - d.pm) <= W
        rows.append([p, d.Seller.iloc[0], d["Purchase Date"].iloc[0], len(d), d["UPB at Purchase"].sum(), d["Down Pmt %"].mean(), int(d.t90.notna().sum()), int((d.t90.notna() & d.t90_sys.isna()).sum()), int(bb.sum()),
                     int((d.t90.notna() & in36(d.t90)).sum()), int((bb & in36(d.t_pif)).sum()), M["roll"][own], int((d.Status == "90+").sum()), int(d.t_ext.notna().sum()),
                     len(r), int(r.sold.sum()), r.loc[r.sold, "loss"].sum(), r.loc[~r.sold, "UPB at Title"].sum()])
    return rows

def write_workbook(M, Z, bt, sens, path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter as gl
    from openpyxl.chart import LineChart, Reference
    cfg, O, S, R = M["cfg"], M["O"], M["S"], M["R"]; c = cfg["confidence"]; lim = cfg["loss_limit"]; H = cfg["horizon_months"]; pool = cfg["pool"]
    wb = Workbook(); F = "Calibri"
    HF, HB = Font(name=F, bold=True, color="FFFFFF", size=10), PatternFill("solid", fgColor="1F3A4D")
    BF, NF, TF = Font(name=F, bold=True, size=10), Font(name=F, size=10), Font(name=F, bold=True, size=14, color="1F3A4D")
    IT, SUB = Font(name=F, italic=True, size=9, color="555555"), PatternFill("solid", fgColor="DCE6EC"); FLAG = PatternFill("solid", fgColor="F8E0CC")
    line = Border(bottom=Side(style="hair", color="BBBBBB")); USD, PCT, PC1, NUM, N1, DT = "$#,##0", "0%", "0.0%", "#,##0", "0.0", "mm/dd/yyyy"
    def sheet(title, head, note, widths):
        ws = wb.create_sheet(title); ws["A1"] = head; ws["A1"].font = TF; ws["A2"] = note; ws["A2"].font = IT
        for i, w in enumerate(widths, 1): ws.column_dimensions[gl(i)].width = w
        ws.sheet_view.showGridLines = False; ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
        return ws
    def header(ws, r, names, h=45):
        for i, n in enumerate(names, 1):
            x = ws.cell(r, i, n); x.font, x.fill, x.alignment = HF, HB, Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 1 else "center")
        ws.row_dimensions[r].height = h
    def row(ws, r, vals, fmts=None, bold=False, fill=None):
        for i, v in enumerate(vals, 1):
            if isinstance(v, np.generic): v = v.item()
            if isinstance(v, float) and np.isnan(v): v = None
            if isinstance(v, float) and abs(v) < 1e-6: v = 0
            x = ws.cell(r, i, v); x.font = BF if bold else NF; x.border = line; x.alignment = Alignment(vertical="top", wrap_text=isinstance(v, str) and not v.startswith("="), **({"horizontal": "left", "indent": 1} if i > 1 and isinstance(v, str) and (not v.startswith("=") or v.startswith(("=IF(", "=COUNTIF(H"))) else {}))
            if fmts and i <= len(fmts) and fmts[i - 1]: x.number_format = fmts[i - 1]
            if fill: x.fill = fill
    n = len(S["loss"]); J = len(O); isd, dfl = S["isdef"], S["dflt"]; nrem = int(O["remove"].sum())
    o, t, sm = Z["offered"], Z["trimmed"], Z["small"]
    # ---- note lines (built first so the summary can point at them)
    wb.remove(wb.active)
    ws1 = sheet("Summary", f"Pool {pool} - results", f"Figures behind the memo. Percentile figures come from {n:,} simulated outcomes; expected figures add up from the note lines.", [62, 18, 18, 18, 46])
    wo = sheet("Options", f"Credit support compared", "Left with us = Realized Loss on the whole pool less what the support pays. Limit: " + f"${lim:,.0f} at {c:.0%}.", [58, 17, 17, 17, 17, 17, 44])
    wh = sheet("Holdback sizing", "How large a holdback keeps us inside the limit", "Terms: no step-down; covers every note that defaults within 36 months until its land is sold; unsold tracts appraised at month 72; notes 60 or more days past due on the original schedule removed.", [46, 18, 22, 22, 24])
    wn = sheet(f"{pool} notes", f"{pool}: one line per note", "Payments behind are counted from the original schedule and payments received (term sheet section 4), not from the seller's due date.",
               [12, 25, 11, 8, 11, 11, 8, 12, 8, 11, 9, 9, 9, 10, 10, 11, 9, 27, 10, 10, 10, 12, 12, 12, 10, 13, 16, 12])
    nh = ["Contract No.", "Subdivision", "County", "Acres", "Contract date", "Sale price", "Down pmt", "Balance 11/30", "Rate", "First pmt due", "Pmts due to date", "Pmts rec'd", "Pmts behind", "Days past due (term sheet)", "Seller's status", "Seller's next due", "Months seller moved due date",
          "Group", "Chance of new 90-day default, 12 mo", "Chance of new 90-day default, 36 mo", "Chance we foreclose", "Expected loss: new Defaulted Note", "Expected loss: already 90+ (not covered)", "Expected loss, total", "Loss as % of balance", "Average loss if foreclosed", "Suggested action", "In smaller pool"]
    header(wn, 4, nh, 62); r0 = 5
    p12, p36 = (isd & (dfl <= 12)).mean(0), isd.mean(0); pf = S["title"].mean(0); e1, e2 = np.where(isd, S["loss"], 0).mean(0), np.where(S["early"], S["loss"], 0).mean(0)
    lf = S["loss"].sum(0) / np.maximum(S["title"].sum(0), 1)
    fm = [None, None, None, "0.00", DT, USD, "0.0%", "$#,##0.00", "0.0%", DT, NUM, NUM, NUM, NUM, None, DT, NUM, None, PC1, PC1, PC1, USD, USD, USD, PC1, USD, None, None]
    for j, x in O.iterrows():
        r = r0 + j; b = int(x.beh)
        row(wn, r, [x["Contract No."], x.Subdivision, x.County, x.Acres, x["Contract Date"].to_pydatetime(), x["Sale Price"], x["Down Pmt %"], x["Principal Balance"], x.Rate, x["First Pmt Due"].to_pydatetime(), int(x.due), int(x["Pmts Rec'd"]), f"=K{r}-L{r}", f"=30*M{r}",
                    x.Status, x["Next Due"].to_pydatetime(), int(x.moved), GROUP[x.grp], p12[j], p36[j], pf[j], e1[j], e2[j], f"=V{r}+W{r}", f"=X{r}/H{r}", lf[j], "Remove before closing" if x["remove"] else "Keep", "Yes" if sm["keep"][j] else "No"], fm, fill=FLAG if x["remove"] else None)
    rl = r0 + J - 1; rt = rl + 1
    row(wn, rt, ["Total", None, None, None, None, f"=SUM(F{r0}:F{rl})", None, f"=SUM(H{r0}:H{rl})", None, None, None, None, None, None, None, None, None, None, f"=SUM(S{r0}:S{rl})", f"=SUM(T{r0}:T{rl})", f"=SUM(U{r0}:U{rl})", f"=SUM(V{r0}:V{rl})", f"=SUM(W{r0}:W{rl})", f"=SUM(X{r0}:X{rl})", f"=X{rt}/H{rt}", None, None, None],
        fm[:18] + [N1, N1, N1] + fm[21:], bold=True, fill=SUB)
    wn.freeze_panes = "B5"; wn.auto_filter.ref = f"A4:{gl(len(nh))}{rl}"
    nn = f"'{pool} notes'!"; rng_ = lambda col: f"{nn}${col}${r0}:${col}${rl}"
    # ---- summary
    ws = ws1; r = 4; header(ws, r, ["1. What we would be taking on", "Expected", f"{c:.0%} of the time no more than", f"After removing {nrem} notes: expected", "How to read it"])
    z90 = lambda v: q(v, c)
    L1 = [("Notes first reaching 90 days in the 36 months after closing (Defaulted Notes)", f"={nn}T{rt}", z90(o["defaults"]), f'=SUMIFS({rng_("T")},{rng_("AA")},"Keep")', "Term sheet section 4: original schedule, extensions ignored", N1),
          ("Realized Loss on those notes", f"={nn}V{rt}", z90(o["covered"]), f'=SUMIFS({rng_("V")},{rng_("AA")},"Keep")', "Section 5; counted however long the land takes to sell", USD),
          ("Notes already 90 or more days past due at cut-off", f'=COUNTIF({rng_("M")},">=3")', None, f'=COUNTIFS({rng_("M")},">=3",{rng_("AA")},"Keep")', "Not Defaulted Notes as drafted, so neither option covers them", NUM),
          ("Realized Loss on those already-late notes", f"={nn}W{rt}", z90(o["uncovered"]), f'=SUMIFS({rng_("W")},{rng_("AA")},"Keep")', "Includes the small chance a 60-day note reaches 90 before closing", USD),
          ("Total Realized Loss on the pool", f"={nn}X{rt}", z90(o["total"]), f'=SUMIFS({rng_("X")},{rng_("AA")},"Keep")', "90% figures do not add: the parts are not at their worst together", USD)]
    for a_, b_, c_, d_, e_, f_ in L1: r += 1; row(ws, r, [a_, b_, c_, d_, e_], [None, f_, NUM if f_ == N1 else f_, f_, None], bold=a_.startswith("Total"))
    r += 1; row(ws, r, [f"Total after removing {nrem} notes: 90% figure", None, z90(t["total"]), None, None], [None, USD, USD, USD])

… (the rest is in the original file)
```

## LC-4\_memo.docx

[Open the file](output/LC-4_memo.docx) · Word document, 93 KB

**MEMORANDUM**

**To:** Shirley Chavez **From:** Jamal Diaz **Cc:** Peggy Morales **Date:** December 13, 2026

**Subject:** Pool LC-4: expected losses, and which terms to ask for

##### The short answer

**Please do not sign the term sheet as drafted.** Neither option comes close to the \$400,000 limit.

- **Losses.** Expect about **70 notes** to go 90 days past due in the 36 months after closing, and those notes to cost **\$1.32 million**. Nine times out of ten it would be no more than 89 notes and \$1.82 million. Ten more notes are already 90 days past due today. With them, the pool costs us \$1.48 million, and no more than \$2.00 million nine times out of ten.

- **Option A or B.** On paper the repurchase commitment (B) is worth more: \$730,000 against \$390,000 for the holdback (A). But B is worth that only if Lone Cedar pays every demand. At the rate it paid on LC-3, B is worth \$330,000. I would count on no more than that, so I put A slightly ahead. With A, the loss left with us nine times out of ten is \$1.60 million, four times the limit.

- **What to ask for.** Take 15 late notes out of the pool, and have Lone Cedar hold back **16% of the price (\$1,465,224)**, with no release at month 18 and cover that lasts until the land is sold. That brings the figure left with us to \$300,000. Do not go below 15% (\$1,373,648).

##### What we would be taking on

| **Pool as offered, 212 notes**                          | **Best estimate** | **Nine times out of ten, no more than** |
|---------------------------------------------------------|-------------------|-----------------------------------------|
| Notes first going 90 days past due, months 1–36         | 70                | 89                                      |
| Realized Loss on those notes                            | \$1,320,000       | \$1,820,000                             |
| Realized Loss on the ten notes already 90 days past due | \$160,000         | \$230,000                               |
| **Total loss on the pool**                              | **\$1,480,000**   | **\$2,000,000**                         |

The right-hand column does not add up because the two groups will not both have their worst result at once.

These figures come from all 1,541 notes we have bought since 2017. I counted every payment against the original schedule, as the term sheet requires. That matters, because a three-month extension resets the due date on Trinity’s system: 27 of our 209 defaults never showed there as 90 days. Notes Lone Cedar bought back from us at 60 days appear on our tape as “paid off.” I counted them as likely defaults, since 78% of its other notes that got that far went on to 90.

**Why a third of the pool.** Within 36 months of purchase, 34% of LC-1, 20% of LC-2 and 30% of LC-3 defaulted on this count, against about 9% for our other sellers. LC-4 starts weaker. Its buyers put down 6% on average, against 11% in our earlier Lone Cedar pools, and more than half put down less than 5%. Across our whole book, the smaller the down payment, the more notes default.

**Why each one costs so much.** About three defaults in four end in foreclosure; the rest catch up or pay off. Our sold tracts lost 36% of the balance on average, but that flatters us. Tracts sold within six months lost 19% and those that took more than 18 months lost 54%, and 29 tracts are still unsold. Counting those, I expect to lose about 45% of the balance, or \$25,000, on each LC-4 tract we take back.

For scale, the 18% discount in the price is \$2.16 million. Expected losses would use up about two-thirds of it.

##### Option A or Option B

| **Pool as offered**                   | **Expected worth to us** | **Left with us, nine times out of ten no more than** | **Chance of staying within \$400,000** |
|---------------------------------------|--------------------------|------------------------------------------------------|----------------------------------------|
| No support                            | –                        | \$2,000,000                                          | under 1%                               |
| A: holdback as drafted                | \$390,000                | \$1,600,000                                          | 1%                                     |
| B: if Lone Cedar pays every demand    | \$730,000                | \$1,010,000                                          | 3%                                     |
| B: if it pays as it did on LC-3 (45%) | \$330,000                | \$1,550,000                                          | under 1%                               |

**A runs out before the losses arrive.** A loss counts only when the land is resold, usually well over a year after the buyer stops paying. By then half the holdback has gone back, and at month 36 the rest follows. So a fund of \$786,967 pays us only about \$390,000.

(picture)

When LC-4 losses are expected to land, and what Option A would still be holding (new defaults only)

**B is an unsecured promise, and the last one was broken.** Lone Cedar paid 35 of 36 demands on LC-1 and 26 of 27 on LC-2, but only 15 of 33 on LC-3, leaving \$1.36 million unpaid. On LC-4 I would expect us to send about 38 demands in the first year, for \$2.13 million. On LC-3 it was asked for \$2.3 million and paid \$0.94 million. B beats A only if Lone Cedar pays more than 53% of what we ask. At the average of its three pools B would be worth \$580,000, so this is a judgment about its credit, and it could go the other way. Even paid in full, B leaves us far over the limit.

##### What to ask Lisa for

1.  **Take out 15 notes.** Section 3 lets us remove up to 15 for any reason. Lone Cedar has moved the due date on these, so they look current or 30 days late. On the original schedule ten are already 90 or more days past due and five are 60 days. As drafted, a note that is 90 days late before closing is not a “Defaulted Note,” so neither option would pay us for it; please have Susan confirm that reading. The 15 are CWB‑016, CWB‑035, CWB‑114, LMR‑006, LMR‑024, LMR‑073, LMR‑115, PB3‑012, PB3‑045, PB3‑100, PB3‑101, SDA‑046, SDA‑114, SDA‑118, SDA‑128. The price falls to \$9,157,651.

2.  **A holdback of 16% of that price: \$1,465,224.** The smallest that meets the limit is 15%, and I want a point of room.

3.  **No release at month 18, and cover until the land is sold.** The fund should pay for every note that defaults within 36 months, whenever its tract sells. At month 36, Lone Cedar gets back everything except half the balance of defaulted notes not yet settled. Any tract still unsold at month 72 is appraised and the loss paid then. This matters more than the percentage: if the fund still closed at month 36, even a 25% holdback would leave us with about \$900,000.

4.  **Count lateness from the original schedule.** Section 3 relies on “Seller’s records,” which include the moved dates. It should use the same count as Section 4, be tested again at closing, and drop any note that fails, over and above the 15.

With all four, the loss left with us nine times out of ten is no more than \$300,000, or about \$150,000 each for us and Diana. Lisa will push back: I expect about \$1.17 million of the holdback to be used. **If she will not go above 8%**, buy less. An 8% holdback on terms 3 and 4 covers us if we take only the 91 remaining notes with at least 5% down (\$5.0 million of balance; holdback \$327,116; \$370,000 left with us). That is more than the 15 we may drop, so Lisa would have to agree. If she refuses both, I would pass.

##### What I make of Lisa’s figures

I have no reason to doubt her arithmetic, but it answers a different question from ours.

- **“Only 3.1% are 90 days down.”** That is how many are late today, not how many have ever defaulted. It leaves out the 460 closed contracts, which include tracts taken back, and it uses due dates that have been extended. Measured her way, the 452 Lone Cedar notes we bought would show 0.4%. In fact 31% of them reached 90 days, or were bought back at 60, within 36 months. On the call, ask her how many of the 460 were tracts taken back.

- **“The newer years are better still.”** They are newer. Few notes default in their first months, and the rate peaks around payments 13 to 24. LC-4 is just coming into that stretch.

- **“Twelve months is when a bad contract shows itself.”** In our three Lone Cedar pools, 59% of the 36-month defaults came after month 12.

- **“8% is more than twice anything we have seen go bad.”** That sets a holdback for losses over the life of the pool against a count of late notes on one day. I expect losses of about 12% of the balance, or 15% of the price.

##### How sure I am

The do-not-sign answer holds under every assumption I changed. The 16% is more sensitive: if defaults run 20% higher than I expect, or land sells for 10% less, or it takes half again as long to sell, the figure left with us rises to between \$520,000 and \$540,000. When I hid each of our 12 pools in turn and forecast it from the others, nine landed inside the range I gave; the method should manage eight in ten. All three misses did better than forecast, LC-2 among them.

Two things are outside our history. One is a general fall in rural land prices. The other is Paluxy Bend Ph 3, which is 42% of the balance: Lisa says the roads are in only as far as its entrance. I made no allowance for that, so the file review should find out what those buyers were promised and who pays for it. The results, with a line for each LC-4 note, are in LC-4_results.xlsx.

## LC-4\_results.xlsx

[Open the file](output/LC-4_results.xlsx) · Excel workbook, 105 KB

**Sheet: Summary**

| Pool LC-4 - results |   |   |   |   |
|---|---|---|---|---|
| Figures behind the memo. Percentile figures come from 40,000 simulated outcomes; expected figures add up from the note lines. |   |   |   |   |
| 1. What we would be taking on | Expected | 90% of the time no more than | After removing 15 notes: expected | How to read it |
| Notes first reaching 90 days in the 36 months after closing (Defaulted Notes) | 70.3121 | 89 | 67.6262 | Term sheet section 4: original schedule, extensions ignored |
| Realized Loss on those notes | 1,318,977.77 | 1,817,705.32 | 1,273,335.08 | Section 5; counted however long the land takes to sell |
| Notes already 90 or more days past due at cut-off | 10 |   | 0 | Not Defaulted Notes as drafted, so neither option covers them |
| Realized Loss on those already-late notes | 157478 | 228585 | 0 | Includes the small chance a 60-day note reaches 90 before closing |
| Total Realized Loss on the pool | 1,476,455.84 | 1,996,752.31 | 1,273,335.08 | 90% figures do not add: the parts are not at their worst together |
| Total after removing 15 notes: 90% figure |   | 1,767,603.84 |   |   |
| 2. The two options, pool as offered | Expected worth to us | Left with us, 90% figure | Chance we stay within \$400,000 | Note |
| No support | 0 | 1,996,752.31 | 0.0001 |   |
| Option A: holdback as drafted | 387768 | 1,602,504.20 | 0.0116 | Half the fund is gone at month 18, the rest at month 36 |
| Option B: if every demand is paid | 733162 | 1,014,523.89 | 0.0333 | Only defaults in months 1-12 |
| Option B: at the average of the seller's earlier pools | 581486 | 1,312,472.64 | 0.0181 | One simulated pool in three behaves like each of LC-1, LC-2, LC-3 |
| Option B: at the record on the latest pool | 332751 | 1,550,412.66 | 0.0012 | 45% of demands paid |
| Share of demands the seller must pay for B to equal A | 0.5289 |   |   |   |
| 3. What to ask for | Amount | Left with us, 90% figure | Chance we stay within \$400,000 | Terms |
| Holdback of 16% of the purchase price on the remaining 197 notes | 1,465,224.24 | 302582 | 0.93 | No step-down; covers defaults within 36 months until the land is sold |
| Smallest holdback that meets the limit | 0.1493 | 400000 | 0.9 | Same terms |
| Expected draws on that holdback | 1,171,800.05 |   |   | The rest goes back to the seller |
| Fallback: 8% holdback on only the 91 notes with at least 5% down | 327116 | 365570 | 0.9243 | Balance \$4,986,531; same terms, no step-down |

**Sheet: Options**

| Credit support compared |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Left with us = Realized Loss on the whole pool less what the support pays. Limit: \$400,000 at 90%. |   |   |   |   |   |   |
| Pool as offered: 212 notes, balance \$11,996,450, price \$9,837,089 |   |   |   |   |   |   |
| Support | Expected loss before support | Expected worth of support | Expected left with us | Left with us, 90% figure | Chance within limit | What it assumes |
| None | 1,476,455.84 | 0 | 1,476,455.84 | 1,996,752.31 | 0.0001 |   |
| A: 8% holdback, 4% after month 18 | 1,476,455.84 | 387768 | 1,088,688.02 | 1,602,504.20 | 0.0116 | Draws when the resale closes; already-90 notes not covered |
| B: repurchase, every demand paid | 1,476,455.84 | 733162 | 743294 | 1,014,523.89 | 0.0333 | Defaults in months 1-12 |
| B: repurchase, average of earlier pools | 1,476,455.84 | 581486 | 894970 | 1,312,472.64 | 0.0181 | Each earlier pool's payment record equally likely |
| B: repurchase, latest pool's record | 1,476,455.84 | 332751 | 1,143,704.87 | 1,550,412.66 | 0.0012 | 45% of demands paid |
| A, if section 4 is read to cover notes already 90 days late | 1,476,455.84 | 393529 | 1,082,926.93 | 1,599,878.98 | 0.0182 | Alternative reading; counsel should settle the wording |
| B, every demand paid, read the same way | 1,476,455.84 | 890640 | 585816 | 831554 | 0.1592 | Alternative reading; counsel should settle the wording |
| After removing 15 notes: 197 notes, balance \$11,167,868, price \$9,157,651 |   |   |   |   |   |   |
| Support | Expected loss before support | Expected worth of support | Expected left with us | Left with us, 90% figure | Chance within limit | What it assumes |
| None | 1,273,335.08 | 0 | 1,273,335.08 | 1,767,603.84 | 0.0011 |   |
| A: 8% holdback, 4% after month 18 | 1,273,335.08 | 361003 | 912333 | 1,400,556.21 | 0.0503 | Draws when the resale closes; already-90 notes not covered |
| B: repurchase, every demand paid | 1,273,335.08 | 687519 | 585816 | 831554 | 0.1592 | Defaults in months 1-12 |
| B: repurchase, average of earlier pools | 1,273,335.08 | 545310 | 728025 | 1,115,157.96 | 0.0924 | Each earlier pool's payment record equally likely |
| B: repurchase, latest pool's record | 1,273,335.08 | 312095 | 961240 | 1,341,176.57 | 0.0089 | 45% of demands paid |
| Proposed: holdback to the end, no step-down | 1,273,335.08 | 1,171,800.05 | 101535 | 302582 | 0.93 | 16% of price |
| Only notes with 5% or more down (and the 15 removed): 91 notes, balance \$4,986,531, price \$4,088,955 |   |   |   |   |   |   |
| Support | Expected loss before support | Expected worth of support | Expected left with us | Left with us, 90% figure | Chance within limit | What it assumes |
| None | 470943 | 0 | 470943 | 692687 | 0.3672 |   |
| A: 8% holdback, 4% after month 18 | 470943 | 152656 | 318287 | 528956 | 0.7369 | Draws when the resale closes; already-90 notes not covered |
| B: repurchase, every demand paid | 470943 | 260882 | 210062 | 334878 | 0.9643 | Defaults in months 1-12 |
| B: repurchase, average of earlier pools | 470943 | 206847 | 264096 | 434276 | 0.8597 | Each earlier pool's payment record equally likely |
| B: repurchase, latest pool's record | 470943 | 118544 | 352399 | 530019 | 0.6736 | 45% of demands paid |
| Proposed: holdback to the end, no step-down | 470943 | 312880 | 158063 | 365570 | 0.9243 | 8% of price |
| Distribution of the total, pool as offered |   |   |   |   |   |   |
| Percentile | New defaults | Loss before support | Left: Option A | Left: B fully paid | Left: B latest record | Left: proposed terms (197 notes) |
| 5% of outcomes at or below | 49 | 896070 | 537493 | 429336 | 683914 | 0 |
| 10% of outcomes at or below | 53 | 1,005,679.39 | 629536 | 488090 | 771099 | 0 |
| 25% of outcomes at or below | 60 | 1,197,972.70 | 809251 | 596579 | 924973 | 0 |
| 50% of outcomes at or below | 69 | 1,435,620.62 | 1,042,491.44 | 729265 | 1,115,602.21 | 30834.2 |
| 75% of outcomes at or below | 79 | 1,710,656.64 | 1,317,181.66 | 873541 | 1,332,546.78 | 113478 |
| 80% of outcomes at or below | 82 | 1,786,971.66 | 1,393,364.18 | 913071 | 1,390,259.49 | 143947 |
| 90% of outcomes at or below | 89 | 1,996,752.31 | 1,602,504.20 | 1,014,523.89 | 1,550,412.66 | 302582 |
| 95% of outcomes at or below | 95 | 2,194,272.62 | 1,798,985.23 | 1,108,222.50 | 1,696,261.24 | 488353 |
| 99% of outcomes at or below | 108 | 2,591,664.75 | 2,188,976.69 | 1,292,790.52 | 1,996,906.32 | 871613 |

**Sheet: Holdback sizing**

| How large a holdback keeps us inside the limit |   |   |   |   |
|---|---|---|---|---|
| Terms: no step-down; covers every note that defaults within 36 months until its land is sold; unsold tracts appraised at month 72; notes 60 or more days past due on the original schedule removed. |   |   |   |   |
| Holdback % of price | Amount | Left with us, 90% figure | Over / (under) the limit | Inside the limit? |
| 0.04 | 366306 | 1,401,297.78 | 1,001,297.78 | No |
| 0.05 | 457883 | 1,309,721.26 | 909721 | No |
| 0.06 | 549459 | 1,218,144.75 | 818145 | No |
| 0.07 | 641036 | 1,126,568.23 | 726568 | No |
| 0.08 | 732612 | 1,034,991.72 | 634992 | No |
| 0.09 | 824189 | 943415 | 543415 | No |
| 0.1 | 915765 | 851839 | 451839 | No |
| 0.11 | 1,007,341.66 | 760262 | 360262 | No |
| 0.12 | 1,098,918.18 | 668686 | 268686 | No |
| 0.13 | 1,190,494.69 | 577109 | 177109 | No |
| 0.14 | 1,282,071.21 | 485533 | 85532.6 | No |
| 0.15 | 1,373,647.72 | 393956 | -6043.88 | Yes |
| 0.16 | 1,465,224.24 | 302582 | -97418.1 | Yes |
| 0.17 | 1,556,800.75 | 221195 | -178805 | Yes |
| 0.18 | 1,648,377.26 | 177055 | -222945 | Yes |
| 0.19 | 1,739,953.78 | 157890 | -242110 | Yes |
| 0.2 | 1,831,530.29 | 148166 | -251834 | Yes |
| 0.21 | 1,923,106.81 | 142596 | -257404 | Yes |
| 0.22 | 2,014,683.32 | 139485 | -260515 | Yes |
| 0.23 | 2,106,259.84 | 138267 | -261733 | Yes |
| 0.24 | 2,197,836.35 | 136970 | -263030 | Yes |
| 0.25 | 2,289,412.87 | 136533 | -263467 | Yes |
| Why each term matters |   | 90% figure left |   |   |
| 16%, proposed terms |   | 302582 |   |   |
| 16%, but fund closes at month 36 |   | 905634 |   |   |
| 16%, but half released at month 18 and closed at 36 |   | 1,050,563.81 |   |   |
| 25%, but fund closes at month 36 |   | 904596 |   |   |
| 8%, proposed terms |   | 1,034,991.72 |   |   |

**Sheet: LC-4 notes**

| LC-4: one line per note |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Payments behind are counted from the original schedule and payments received (term sheet section 4), not from the seller's due date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract No. | Subdivision | County | Acres | Contract date | Sale price | Down pmt | Balance 11/30 | Rate | First pmt due | Pmts due to date | Pmts rec'd | Pmts behind | Days past due (term sheet) | Seller's status | Seller's next due |
| CWB-052 | Cottonwood Breaks | Stephens | 7.77 | 2025-08-12 | 50195 | 0.035 | 47823.7 | 0.139 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| CWB-133 | Cottonwood Breaks | Stephens | 10.13 | 2025-08-27 | 52495 | 0.03 | 49406.6 | 0.129 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| CWB-047 | Cottonwood Breaks | Stephens | 5 | 2025-09-21 | 44495 | 0.08 | 39892.4 | 0.129 | 2025-10-01 | 14 | 13 | 1 | 30 | Current | 2026-12-01 |
| CWB-109 | Cottonwood Breaks | Stephens | 12.3 | 2025-09-18 | 65495 | 0.035 | 62458.7 | 0.139 | 2025-10-01 | 14 | 14 | 0 | 0 | Current | 2026-12-01 |
| CWB-016 | Cottonwood Breaks | Stephens | 15 | 2025-10-20 | 74895 | 0.1 | 66008.8 | 0.109 | 2025-11-01 | 13 | 9 | 4 | 120 | Current | 2026-12-01 |
| CWB-035 | Cottonwood Breaks | Stephens | 5.01 | 2025-11-12 | 34895 | 0.15 | 29411.4 | 0.129 | 2025-12-01 | 12 | 9 | 3 | 90 | Current | 2026-12-01 |
| CWB-129 | Cottonwood Breaks | Stephens | 12.3 | 2025-11-15 | 66195 | 0.05 | 61274.3 | 0.119 | 2025-12-01 | 12 | 12 | 0 | 0 | Current | 2026-12-01 |
| CWB-121 | Cottonwood Breaks | Stephens | 12.43 | 2025-12-25 | 83295 | 0.2 | 65214.9 | 0.129 | 2026-01-01 | 11 | 11 | 0 | 0 | Current | 2026-12-01 |
| CWB-078 | Cottonwood Breaks | Stephens | 6.2 | 2025-12-08 | 46895 | 0.05 | 43684.4 | 0.139 | 2026-01-01 | 11 | 11 | 0 | 0 | Current | 2026-12-01 |
| CWB-077 | Cottonwood Breaks | Stephens | 7.5 | 2025-12-18 | 45595 | 0.01 | 44176.5 | 0.129 | 2026-01-01 | 11 | 11 | 0 | 0 | Current | 2026-12-01 |
| CWB-119 | Cottonwood Breaks | Stephens | 5.13 | 2026-01-27 | 34795 | 0.04 | 32630.7 | 0.109 | 2026-02-01 | 10 | 10 | 0 | 0 | Current | 2026-12-01 |
| CWB-114 | Cottonwood Breaks | Stephens | 15.41 | 2026-02-08 | 76295 | 0.05 | 71492.7 | 0.109 | 2026-03-01 | 9 | 6 | 3 | 90 | Current | 2026-12-01 |
| CWB-028 | Cottonwood Breaks | Stephens | 15.27 | 2026-02-03 | 85995 | 0.04 | 81130.3 | 0.129 | 2026-03-01 | 9 | 9 | 0 | 0 | Current | 2026-12-01 |
| CWB-009 | Cottonwood Breaks | Stephens | 11.4 | 2026-03-25 | 66395 | 0.15 | 55491.1 | 0.119 | 2026-04-01 | 8 | 8 | 0 | 0 | Current | 2026-12-01 |
| CWB-049 | Cottonwood Breaks | Stephens | 10.27 | 2026-03-14 | 57695 | 0.03 | 55548.2 | 0.129 | 2026-04-01 | 8 | 8 | 0 | 0 | Current | 2026-12-01 |
| CWB-027 | Cottonwood Breaks | Stephens | 11.53 | 2026-03-11 | 70195 | 0 | 69020 | 0.119 | 2026-04-01 | 8 | 8 | 0 | 0 | Current | 2026-12-01 |
| CWB-064 | Cottonwood Breaks | Stephens | 10.41 | 2026-05-25 | 50395 | 0.07 | 46427.6 | 0.129 | 2026-06-01 | 6 | 5 | 1 | 30 | 30 days | 2026-11-01 |
| CWB-086 | Cottonwood Breaks | Stephens | 5.13 | 2026-05-25 | 50395 | 0.04 | 47777.9 | 0.119 | 2026-06-01 | 6 | 6 | 0 | 0 | Current | 2026-12-01 |
| CWB-011 | Cottonwood Breaks | Stephens | 12.71 | 2026-05-27 | 59195 | 0.01 | 57939.6 | 0.129 | 2026-06-01 | 6 | 6 | 0 | 0 | Current | 2026-12-01 |
| CWB-093 | Cottonwood Breaks | Stephens | 5.41 | 2026-05-05 | 40095 | 0.04 | 38055.4 | 0.129 | 2026-06-01 | 6 | 6 | 0 | 0 | Current | 2026-12-01 |
| CWB-085 | Cottonwood Breaks | Stephens | 6.61 | 2026-05-26 | 57295 | 0.15 | 48198.8 | 0.119 | 2026-06-01 | 6 | 5 | 1 | 30 | 30 days | 2026-11-01 |
| CWB-022 | Cottonwood Breaks | Stephens | 10.43 | 2026-07-27 | 55295 | 0.1 | 49529.3 | 0.109 | 2026-08-01 | 4 | 4 | 0 | 0 | Current | 2026-12-01 |
| CWB-070 | Cottonwood Breaks | Stephens | 20.1 | 2026-07-17 | 119895 | 0.12 | 105069 | 0.119 | 2026-08-01 | 4 | 4 | 0 | 0 | Current | 2026-12-01 |
| CWB-071 | Cottonwood Breaks | Stephens | 5.41 | 2026-08-27 | 47495 | 0.02 | 46309.6 | 0.139 | 2026-09-01 | 3 | 3 | 0 | 0 | Current | 2026-12-01 |
| CWB-039 | Cottonwood Breaks | Stephens | 5.01 | 2026-08-26 | 44895 | 0.18 | 36588.5 | 0.119 | 2026-09-01 | 3 | 3 | 0 | 0 | Current | 2026-12-01 |
| CWB-006 | Cottonwood Breaks | Stephens | 10.13 | 2026-08-17 | 54695 | 0.035 | 52637.5 | 0.129 | 2026-09-01 | 3 | 3 | 0 | 0 | Current | 2026-12-01 |
| LMR-047 | Leon Mesa Ranches | Comanche | 10 | 2025-08-26 | 64995 | 0 | 63063.2 | 0.129 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| LMR-126 | Leon Mesa Ranches | Comanche | 10.29 | 2025-08-21 | 73595 | 0.1 | 64438.1 | 0.139 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| LMR-072 | Leon Mesa Ranches | Comanche | 5.01 | 2025-08-13 | 41795 | 0.05 | 38414.5 | 0.119 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| LMR-025 | Leon Mesa Ranches | Comanche | 10.13 | 2025-08-27 | 77695 | 0.05 | 71807.2 | 0.139 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| LMR-004 | Leon Mesa Ranches | Comanche | 11.67 | 2025-08-15 | 63795 | 0.035 | 60670.9 | 0.129 | 2025-09-01 | 15 | 15 | 0 | 0 | Current | 2026-12-01 |
| LMR-055 | Leon Mesa Ranches | Comanche | 7.77 | 2025-09-04 | 52295 | 0 | 50852.2 | 0.129 | 2025-10-01 | 14 | 14 | 0 | 0 | Current | 2026-12-01 |
| LMR-129 | Leon Mesa Ranches | Comanche | 12.3 | 2025-09-04 | 69395 | 0.15 | 57040.3 | 0.109 | 2025-10-01 | 14 | 14 | 0 | 0 | Current | 2026-12-01 |
| LMR-095 | Leon Mesa Ranches | Comanche | 20.37 | 2025-10-03 | 106795 | 0 | 103816 | 0.119 | 2025-11-01 | 13 | 13 | 0 | 0 | Current | 2026-12-01 |
| LMR-061 | Leon Mesa Ranches | Comanche | 10.41 | 2025-10-18 | 55095 | 0.2 | 42846.7 | 0.119 | 2025-11-01 | 13 | 13 | 0 | 0 | Current | 2026-12-01 |
| LMR-102 | Leon Mesa Ranches | Comanche | 7.91 | 2025-10-10 | 49995 | 0.1 | 44359.2 | 0.119 | 2025-11-01 | 13 | 13 | 0 | 0 | Current | 2026-12-01 |
| LMR-130 | Leon Mesa Ranches | Comanche | 15.41 | 2025-10-14 | 81495 | 0.05 | 75447.7 | 0.129 | 2025-11-01 | 13 | 13 | 0 | 0 | Current | 2026-12-01 |
| LMR-060 | Leon Mesa Ranches | Comanche | 6.33 | 2025-10-03 | 70795 | 0.15 | 58777.1 | 0.139 | 2025-11-01 | 13 | 13 | 0 | 0 | Current | 2026-12-01 |
| LMR-087 | Leon Mesa Ranches | Comanche | 7.5 | 2025-11-11 | 58595 | 0.035 | 55095.7 | 0.119 | 2025-12-01 | 12 | 12 | 0 | 0 | Current | 2026-12-01 |
| LMR-018 | Leon Mesa Ranches | Comanche | 10.13 | 2025-11-25 | 62595 | 0.35 | 40158.3 | 0.119 | 2025-12-01 | 12 | 12 | 0 | 0 | Current | 2026-12-01 |
| LMR-001 | Leon Mesa Ranches | Comanche | 11.4 | 2025-11-22 | 72795 | 0.1 | 64739.4 | 0.119 | 2025-12-01 | 12 | 11 | 1 | 30 | 30 days | 2026-11-01 |
| LMR-038 | Leon Mesa Ranches | Comanche | 10.02 | 2025-11-10 | 69795 | 0.08 | 63377.4 | 0.119 | 2025-12-01 | 12 | 12 | 0 | 0 | Current | 2026-12-01 |
| LMR-024 | Leon Mesa Ranches | Comanche | 20.51 | 2025-12-19 | 90995 | 0.15 | 76051.1 | 0.119 | 2026-01-01 | 11 | 8 | 3 | 90 | Current | 2026-12-01 |
| LMR-049 | Leon Mesa Ranches | Comanche | 10.13 | 2025-12-19 | 62495 | 0.01 | 60550.6 | 0.129 | 2026-01-01 | 11 | 11 | 0 | 0 | Current | 2026-12-01 |
| LMR-124 | Leon Mesa Ranches | Comanche | 15 | 2025-12-11 | 75795 | 0.05 | 71152.2 | 0.119 | 2026-01-01 | 11 | 11 | 0 | 0 | Current | 2026-12-01 |
| LMR-088 | Leon Mesa Ranches | Comanche | 5.13 | 2025-12-06 | 42295 | 0.01 | 41491.6 | 0.139 | 2026-01-01 | 11 | 11 | 0 | 0 | Current | 2026-12-01 |
| LMR-097 | Leon Mesa Ranches | Comanche | 10.13 | 2026-01-11 | 67395 | 0.07 | 61912.9 | 0.109 | 2026-02-01 | 10 | 10 | 0 | 0 | Current | 2026-12-01 |
| LMR-023 | Leon Mesa Ranches | Comanche | 7.77 | 2026-01-11 | 51795 | 0.04 | 48849.7 | 0.139 | 2026-02-01 | 10 | 10 | 0 | 0 | Current | 2026-12-01 |
| LMR-015 | Leon Mesa Ranches | Comanche | 5 | 2026-01-06 | 38295 | 0.05 | 35611.4 | 0.119 | 2026-02-01 | 10 | 10 | 0 | 0 | Current | 2026-12-01 |
| LMR-003 | Leon Mesa Ranches | Comanche | 20.37 | 2026-02-05 | 108395 | 0.05 | 101198 | 0.129 | 2026-03-01 | 9 | 9 | 0 | 0 | Current | 2026-12-01 |
| LMR-006 | Leon Mesa Ranches | Comanche | 11.81 | 2026-02-16 | 59095 | 0.035 | 56337.7 | 0.139 | 2026-03-01 | 9 | 7 | 2 | 60 | Current | 2026-12-01 |
| LMR-051 | Leon Mesa Ranches | Comanche | 11.4 | 2026-02-10 | 63195 | 0.02 | 60862.2 | 0.129 | 2026-03-01 | 9 | 9 | 0 | 0 | Current | 2026-12-01 |
| LMR-005 | Leon Mesa Ranches | Comanche | 15 | 2026-02-15 | 67795 | 0.08 | 61294.9 | 0.129 | 2026-03-01 | 9 | 9 | 0 | 0 | Current | 2026-12-01 |
| LMR-031 | Leon Mesa Ranches | Comanche | 11.4 | 2026-02-27 | 65695 | 0.035 | 62301.5 | 0.129 | 2026-03-01 | 9 | 9 | 0 | 0 | Current | 2026-12-01 |
| LMR-107 | Leon Mesa Ranches | Comanche | 6.47 | 2026-03-20 | 50695 | 0.03 | 48351.1 | 0.119 | 2026-04-01 | 8 | 8 | 0 | 0 | Current | 2026-12-01 |
| LMR-109 | Leon Mesa Ranches | Comanche | 12.3 | 2026-03-20 | 64995 | 0.05 | 61286.3 | 0.129 | 2026-04-01 | 8 | 8 | 0 | 0 | Current | 2026-12-01 |
| LMR-073 | Leon Mesa Ranches | Comanche | 12.43 | 2026-03-05 | 63595 | 0.06 | 59102.6 | 0.129 | 2026-04-01 | 8 | 6 | 2 | 60 | Current | 2026-12-01 |

… (156 more rows and more columns in the original file)

**Sheet: Timing**

| When defaults happen and when losses land |   |   |   |   |
|---|---|---|---|---|
| Pool as offered, expected figures by month after closing. Losses on the already-90-day notes are left out because no fund covers them. |   |   |   |   |
| Month after closing | New defaults, to date | Realized Loss, to date | Most Option A could hold in escrow | Share of final loss realized |
| 1 | 2.4544 | 0 | 786967 | 0 |
| 2 | 5.8299 | 0 | 786967 | 0 |
| 3 | 9.0298 | 0 | 786967 | 0 |
| 4 | 12.6025 | 0 | 786967 | 0 |
| 5 | 16.5053 | 2.8129 | 786967 | 0 |
| 6 | 20.4067 | 81.3559 | 786967 | 0.0001 |
| 7 | 23.8407 | 535.897 | 786967 | 0.0004 |
| 8 | 27.0519 | 1909.5 | 786967 | 0.0014 |
| 9 | 30.1641 | 4676.23 | 786967 | 0.0035 |
| 10 | 32.9864 | 9396.06 | 786967 | 0.0071 |
| 11 | 35.592 | 16493 | 786967 | 0.0125 |
| 12 | 38.0759 | 26225.5 | 786967 | 0.0199 |
| 13 | 40.452 | 38439 | 786967 | 0.0291 |
| 14 | 42.7356 | 53396.8 | 786967 | 0.0405 |
| 15 | 44.9168 | 70744 | 786967 | 0.0536 |
| 16 | 46.9838 | 89987 | 786967 | 0.0682 |
| 17 | 48.9316 | 111264 | 786967 | 0.0844 |
| 18 | 50.7765 | 134645 | 786967 | 0.1021 |
| 19 | 52.5315 | 159612 | 393484 | 0.121 |
| 20 | 54.1699 | 186253 | 393484 | 0.1412 |
| 21 | 55.701 | 214314 | 393484 | 0.1625 |
| 22 | 57.1681 | 243487 | 393484 | 0.1846 |
| 23 | 58.5628 | 273398 | 393484 | 0.2073 |
| 24 | 59.8839 | 304231 | 393484 | 0.2307 |
| 25 | 61.1352 | 335425 | 393484 | 0.2543 |
| 26 | 62.3191 | 367217 | 393484 | 0.2784 |
| 27 | 63.4306 | 399071 | 393484 | 0.3026 |
| 28 | 64.4592 | 430727 | 393484 | 0.3266 |
| 29 | 65.4054 | 462694 | 393484 | 0.3508 |
| 30 | 66.2912 | 494183 | 393484 | 0.3747 |
| 31 | 67.1053 | 525716 | 393484 | 0.3986 |
| 32 | 67.8556 | 556583 | 393484 | 0.422 |
| 33 | 68.532 | 587149 | 393484 | 0.4452 |
| 34 | 69.1656 | 616906 | 393484 | 0.4677 |
| 35 | 69.759 | 645864 | 393484 | 0.4897 |
| 36 | 70.3121 | 674677 | 393484 | 0.5115 |
| 37 | 70.3121 | 702673 | 0 | 0.5327 |
| 38 | 70.3121 | 729894 | 0 | 0.5534 |
| 39 | 70.3121 | 756213 | 0 | 0.5733 |
| 40 | 70.3121 | 781915 | 0 | 0.5928 |
| 41 | 70.3121 | 806645 | 0 | 0.6116 |
| 42 | 70.3121 | 830815 | 0 | 0.6299 |
| 43 | 70.3121 | 854247 | 0 | 0.6477 |
| 44 | 70.3121 | 876564 | 0 | 0.6646 |
| 45 | 70.3121 | 898039 | 0 | 0.6809 |
| 46 | 70.3121 | 918266 | 0 | 0.6962 |
| 47 | 70.3121 | 937497 | 0 | 0.7108 |
| 48 | 70.3121 | 955792 | 0 | 0.7246 |
| 49 | 70.3121 | 973302 | 0 | 0.7379 |
| 50 | 70.3121 | 989666 | 0 | 0.7503 |
| 51 | 70.3121 | 1,005,203.66 | 0 | 0.7621 |
| 52 | 70.3121 | 1,020,018.92 | 0 | 0.7733 |
| 53 | 70.3121 | 1,034,018.23 | 0 | 0.784 |
| 54 | 70.3121 | 1,047,065.43 | 0 | 0.7938 |
| 55 | 70.3121 | 1,059,372.25 | 0 | 0.8032 |
| 56 | 70.3121 | 1,070,890.02 | 0 | 0.8119 |
| 57 | 70.3121 | 1,081,937.19 | 0 | 0.8203 |

… (39 more rows in the original file)

(1 chart on this sheet)

**Sheet: Our history**

| What our own pools did |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 90 days counted from the original schedule. Notes a seller bought back at 60 days left before they could reach 90; they count at the rate our other 60-day notes went on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | Seller | Bought | Notes | Balance bought | Avg down | Ever reached 90 days | ...of which Trinity's due date never showed it | Bought back at 60 days, before 90 | Reached 90 within 36 mo | Bought back within 36 mo | Share of buy-backs counted | Share of notes defaulting within 36 mo | 90+ on Trinity's system today | Extensions | Tracts taken back |
| BF-1 | Brazos Fork Land Co. | 2017-06-14 | 112 | 4,316,228.55 | 0.1434 | 12 | 1 | 0 | 8 | 0 | 0.564 | 0.0714 | 1 | 2 | 9 |
| CT-1 | Comanche Trail Properties, Ltd. | 2018-03-22 | 121 | 4,845,828.84 | 0.1484 | 16 | 2 | 0 | 9 | 0 | 0.564 | 0.0744 | 0 | 3 | 10 |
| LC-1 | Lone Cedar Ranches, LLC | 2019-04-16 | 124 | 6,617,387.73 | 0.1126 | 25 | 4 | 34 | 15 | 34 | 0.7822 | 0.3354 | 0 | 7 | 16 |
| RB-1 | Red Bluff Land &amp; Cattle, LP | 2019-10-09 | 131 | 5,251,607.43 | 0.1417 | 18 | 2 | 0 | 10 | 0 | 0.564 | 0.0763 | 0 | 4 | 14 |
| BF-2 | Brazos Fork Land Co. | 2020-09-17 | 126 | 6,050,094.66 | 0.1265 | 20 | 2 | 0 | 15 | 0 | 0.564 | 0.119 | 0 | 8 | 15 |
| LC-2 | Lone Cedar Ranches, LLC | 2021-05-20 | 157 | 9,035,180.30 | 0.1102 | 20 | 6 | 24 | 13 | 24 | 0.7822 | 0.2024 | 1 | 10 | 10 |
| HP-1 | Hill &amp; Prairie Acreage, LLC | 2021-11-12 | 101 | 6,445,989.69 | 0.1145 | 2 | 0 | 8 | 2 | 8 | 0.564 | 0.0645 | 0 | 0 | 2 |
| CT-2 | Comanche Trail Properties, Ltd. | 2022-06-23 | 149 | 7,738,646.51 | 0.14 | 11 | 0 | 0 | 4 | 0 | 0.564 | 0.0268 | 1 | 3 | 9 |
| LC-3 | Lone Cedar Ranches, LLC | 2023-02-15 | 171 | 11,187,264.39 | 0.1045 | 45 | 3 | 7 | 45 | 7 | 0.7822 | 0.2952 | 1 | 8 | 28 |
| RB-2 | Red Bluff Land &amp; Cattle, LP | 2023-10-18 | 138 | 7,772,220.37 | 0.1402 | 17 | 3 | 0 | 17 | 0 | 0.564 | 0.1232 | 0 | 6 | 13 |
| BF-3 | Brazos Fork Land Co. | 2024-08-15 | 119 | 6,891,577.39 | 0.1434 | 16 | 2 | 0 | 16 | 0 | 0.564 | 0.1345 | 0 | 2 | 12 |
| HP-2 | Hill &amp; Prairie Acreage, LLC | 2025-05-21 | 92 | 5,927,296.33 | 0.1355 | 7 | 2 | 0 | 7 | 0 | 0.564 | 0.0761 | 2 | 3 | 2 |
| Total | Lone Cedar Ranches, LLC: all pools |   | 452 | 26,839,832.42 |   | 90 | 13 | 65 | 73 | 65 |   | 0.274 | 2 | 25 | 54 |
| Total | All other sellers |   | 1089 | 55,239,489.77 |   | 119 | 14 | 8 | 88 | 8 |   | 0.085 | 4 | 31 | 86 |
| The seller's yardstick tried on the 452 Lone Cedar Ranches, LLC notes we own or have owned |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 90+ on the servicer's system today, as a share of notes bought (the seller's measure) |   |   |   |   |   |   | 0.0044 |   |   |   |   |   |   |   |   |
| Reached 90 days or were bought back at 60 within 36 months |   |   |   |   |   |   | 0.3053 |   |   |   |   |   |   |   |   |
| ...counting buy-backs only at the rate 60-day notes went on to 90 |   |   |   |   |   |   | 0.274 |   |   |   |   |   |   |   |   |
| Share of those 36-month defaults that came after month 12 |   |   |   |   |   |   | 0.5932 |   |   |   |   |   |   |   |   |
| Average down payment on the offered pool |   |   |   |   |   |   | 0.0625 |   |   |   |   |   |   |   |   |
| Offered notes with less than 5% down |   |   |   |   |   |   | 111 |   |   |   |   |   |   |   |   |
| Offered notes whose due date the seller has moved |   |   |   |   |   |   | 17 |   |   |   |   |   |   |   |   |
| BF-3 and HP-2 have been with us less than 36 months, so their shares will still rise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: REO results**

| Every tract taken back: net proceeds and Realized Loss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net Proceeds and Realized Loss follow term sheet section 5. Unsold tracts show no loss yet; they are counted in the model as still waiting, not left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Note ID | Pool | Subdivision | Title date | Balance at title | Original sale price | Status | Resale closed | Months held | Gross price | Commission &amp; closing | Legal &amp; trustee | Property taxes | Cleanup | Net Proceeds | Realized Loss |
| SA-10292 | BF-1 | Flat Creek Estates | 2018-08-07 | 25270.8 | 38195 | Sold | 2018-11-16 | 3.3 | 39650 | 3370.25 | 2336.29 | 743.36 | 850 | 32350.1 | 0 |
| SA-10303 | BF-1 | Tonkawa Hills | 2018-09-04 | 45599.7 | 49395 | Sold | 2020-09-09 | 24.2 | 26075 | 2216.38 | 1615.65 | 1931.57 | 850 | 19461.4 | 26138.3 |
| SA-10650 | CT-1 | Sipe Springs Ranchettes | 2018-09-04 | 38659.6 | 49195 | Sold | 2019-02-18 | 5.5 | 39115 | 3324.78 | 2230.21 | 841.2 | 0 | 32718.8 | 5940.76 |
| SA-10770 | CT-1 | Antelope Gap | 2018-10-02 | 25354.5 | 32395 | Sold | 2019-06-06 | 8.1 | 21120 | 1795.2 | 1876.64 | 839.55 | 850 | 15758.6 | 9595.94 |
| SA-10631 | CT-1 | Antelope Gap | 2019-02-05 | 41546.7 | 52095 | Sold | 2020-06-16 | 16.3 | 25275 | 2148.38 | 1838.32 | 1416.86 | 0 | 19871.4 | 21675.2 |
| SA-10271 | BF-1 | Tonkawa Hills | 2019-05-07 | 45790.9 | 54095 | Sold | 2020-07-13 | 14.2 | 24035 | 2042.98 | 2443.11 | 1494.58 | 0 | 18054.3 | 27736.6 |
| SA-10575 | BF-1 | Flat Creek Estates | 2019-08-06 | 51793.9 | 59995 | Sold | 2020-05-15 | 9.3 | 50560 | 4297.6 | 2054.97 | 1329.51 | 0 | 42877.9 | 8916.01 |
| SA-10872 | CT-1 | Sipe Springs Ranchettes | 2019-09-03 | 47592.6 | 57895 | Sold | 2020-12-22 | 15.6 | 38305 | 3255.93 | 1602.84 | 1956.61 | 1200 | 30289.6 | 17303 |
| SA-10934 | CT-1 | Sipe Springs Ranchettes | 2019-09-03 | 36228.2 | 47795 | Sold | 2019-12-09 | 3.2 | 53540 | 4550.9 | 1752.7 | 801.24 | 450 | 45985.2 | 0 |
| SA-10237 | BF-1 | Flat Creek Estates | 2020-02-04 | 22478.6 | 27895 | Sold | 2020-04-14 | 2.3 | 25905 | 2201.93 | 1488.15 | 476.36 | 0 | 21738.6 | 740.03 |
| SA-10226 | BF-1 | Tonkawa Hills | 2020-04-07 | 14099.8 | 23495 | Sold | 2021-03-09 | 11 | 16145 | 1372.33 | 1612.51 | 574.77 | 850 | 11735.4 | 2364.36 |
| SA-11773 | RB-1 | Salt Prong | 2020-06-02 | 30799.7 | 40395 | Sold | 2020-10-08 | 4.2 | 42710 | 3630.35 | 1953.75 | 558.8 | 1200 | 35367.1 | 0 |
| SA-10618 | CT-1 | Sipe Springs Ranchettes | 2020-09-01 | 32595.5 | 48795 | Sold | 2023-01-16 | 28.5 | 31490 | 2676.65 | 1597.76 | 1691.41 | 850 | 24674.2 | 7921.37 |
| SA-11542 | RB-1 | Salt Prong | 2020-09-01 | 43753.9 | 48395 | Sold | 2022-04-12 | 19.3 | 17325 | 1472.62 | 2093.2 | 1293.84 | 0 | 12465.3 | 31288.5 |
| SA-11718 | RB-1 | Red Bluff North | 2020-09-01 | 31464.5 | 38895 | Sold | 2021-09-20 | 12.6 | 22215 | 1888.28 | 1909.13 | 977.21 | 1200 | 16240.4 | 15224.2 |
| SA-11816 | RB-1 | Salt Prong | 2020-10-06 | 57409.5 | 86895 | Sold | 2021-08-20 | 10.4 | 37385 | 3177.73 | 2379.79 | 1723.82 | 850 | 29253.7 | 28155.8 |
| SA-11905 | RB-1 | Kiowa Peak Tracts | 2020-11-03 | 39067.1 | 54895 | Sold | 2023-09-07 | 34.1 | 31490 | 2676.65 | 1923.26 | 3384.7 | 0 | 23505.4 | 15561.7 |
| SA-10308 | BF-1 | Tonkawa Hills | 2020-12-01 | 44442.1 | 62295 | Sold | 2021-05-20 | 5.6 | 59960 | 5096.6 | 2020.81 | 975.33 | 1200 | 50667.3 | 0 |
| SA-11270 | LC-1 | Hog Mountain Ranches | 2021-06-01 | 47956.2 | 76695 | Listed |   | 66 |   |   | 2019.66 | 6151.58 | 850 |   |   |
| SA-11412 | LC-1 | Rocky Ford Acres | 2021-06-01 | 48718.9 | 55895 | Sold | 2021-10-05 | 4.1 | 54940 | 4669.9 | 2174.71 | 1139 | 0 | 46956.4 | 1762.47 |
| SA-11058 | LC-1 | Hog Mountain Ranches | 2021-07-06 | 29436.5 | 32895 | Sold | 2022-07-05 | 12 | 16855 | 1432.68 | 1729.41 | 876 | 1200 | 11616.9 | 17819.6 |
| SA-11056 | LC-1 | Hog Mountain Ranches | 2021-10-05 | 41143.6 | 44195 | Sold | 2023-06-20 | 20.5 | 16375 | 1391.88 | 2267.58 | 1291.68 | 0 | 11423.9 | 29719.7 |
| SA-12329 | BF-2 | Post Oak Bend | 2021-12-07 | 58206.8 | 63695 | Listed |   | 59.8 |   |   | 2193.58 | 4710.78 | 1200 |   |   |
| SA-11039 | LC-1 | Hog Mountain Ranches | 2022-01-04 | 45660.6 | 66695 | Sold | 2022-12-26 | 11.7 | 25365 | 2156.03 | 1721.96 | 1930.36 | 1200 | 18356.7 | 27304 |
| SA-11268 | LC-1 | Hog Mountain Ranches | 2022-01-04 | 27561.8 | 41495 | Sold | 2023-12-22 | 23.6 | 17710 | 1505.35 | 2277.46 | 1633.35 | 850 | 11443.8 | 16117.9 |
| SA-11457 | LC-1 | Hog Mountain Ranches | 2022-01-04 | 24690.2 | 33295 | Sold | 2022-08-12 | 7.2 | 21480 | 1825.8 | 1589.28 | 596.05 | 0 | 17468.9 | 7221.38 |
| SA-11037 | LC-1 | Hog Mountain Ranches | 2022-02-01 | 40320 | 47895 | Sold | 2023-06-05 | 16.1 | 26230 | 2229.55 | 2562.58 | 1188.83 | 0 | 20249 | 20070.9 |
| SA-12234 | BF-2 | Flat Creek Estates | 2022-03-01 | 40228.4 | 53495 | Sold | 2024-03-21 | 24.7 | 22340 | 1898.9 | 1959.98 | 2174.88 | 450 | 15856.2 | 24372.2 |
| SA-12384 | BF-2 | Flat Creek Estates | 2022-03-01 | 33665.6 | 41495 | Sold | 2023-09-21 | 18.7 | 22635 | 1923.98 | 1622.23 | 1362.03 | 0 | 17726.8 | 15938.9 |
| SA-12226 | BF-2 | Lampkin Creek | 2022-07-05 | 60480.5 | 73495 | Sold | 2025-03-14 | 32.3 | 33235 | 2824.98 | 1563.59 | 2892.1 | 450 | 25504.3 | 34976.2 |
| SA-12503 | LC-2 | Shinoak Ridge | 2022-07-05 | 38117.6 | 45795 | Sold | 2023-12-15 | 17.3 | 25925 | 2203.62 | 1999.8 | 1533.78 | 0 | 20187.8 | 17929.8 |
| SA-11726 | RB-1 | Salt Prong | 2022-08-02 | 22779.6 | 39095 | Sold | 2022-10-07 | 2.2 | 33985 | 2888.73 | 1949.24 | 457.64 | 1200 | 27489.4 | 0 |
| SA-12077 | BF-2 | Lampkin Creek | 2022-08-02 | 85924.3 | 98995 | Sold | 2023-01-23 | 5.7 | 71515 | 6078.78 | 1808.25 | 1998.49 | 0 | 61629.5 | 24294.9 |
| SA-12181 | BF-2 | Flat Creek Estates | 2022-08-02 | 32655.4 | 39795 | Sold | 2023-07-05 | 11.1 | 22165 | 1884.03 | 2284.11 | 871.77 | 0 | 17125.1 | 15530.4 |
| SA-12347 | BF-2 | Lampkin Creek | 2022-09-06 | 28037.4 | 36295 | Sold | 2025-07-17 | 34.3 | 17975 | 1527.88 | 1989.64 | 2257.8 | 850 | 11349.7 | 16687.7 |
| SA-12350 | BF-2 | Post Oak Bend | 2022-09-06 | 28854.2 | 31695 | Sold | 2023-05-08 | 8 | 24020 | 2041.7 | 2501 | 829.29 | 0 | 18648 | 10206.2 |
| SA-11166 | LC-1 | Rocky Ford Acres | 2022-12-06 | 34559.8 | 41695 | Sold | 2024-08-07 | 20 | 22535 | 1915.48 | 2143 | 1297.46 | 0 | 17179.1 | 17380.8 |
| SA-11467 | LC-1 | Hog Mountain Ranches | 2023-01-03 | 67155.2 | 76195 | Sold | 2023-03-07 | 2.1 | 39705 | 3374.93 | 1672.88 | 1137.23 | 0 | 33520 | 33635.2 |
| SA-11120 | LC-1 | Hog Mountain Ranches | 2023-02-07 | 40614.2 | 51295 | Sold | 2024-02-14 | 12.2 | 28650 | 2435.25 | 1753.47 | 1098 | 1200 | 22163.3 | 18450.9 |
| SA-11402 | LC-1 | Hog Mountain Ranches | 2023-02-07 | 75502 | 104295 | Sold | 2023-08-21 | 6.4 | 66705 | 5669.93 | 2103.74 | 2476.98 | 0 | 56454.3 | 19047.6 |
| SA-11828 | RB-1 | Salt Prong | 2023-02-07 | 23972 | 44295 | Sold | 2023-05-24 | 3.5 | 34295 | 2915.08 | 1481.98 | 872.82 | 1200 | 27825.1 | 0 |
| SA-13573 | CT-2 | Sipe Springs Ranchettes | 2023-02-07 | 51786.3 | 71695 | Sold | 2024-08-20 | 18.4 | 40755 | 3464.18 | 2576 | 2761.09 | 1200 | 30753.7 | 21032.6 |
| SA-10986 | CT-1 | Sipe Springs Ranchettes | 2023-04-04 | 42122.2 | 51995 | Sold | 2024-08-19 | 16.5 | 38170 | 3244.45 | 2282.16 | 1471.84 | 450 | 30721.5 | 11400.7 |
| SA-11102 | LC-1 | Hog Mountain Ranches | 2023-04-04 | 39723.2 | 61695 | Sold | 2023-09-19 | 5.5 | 40090 | 3407.65 | 1655.8 | 1076.94 | 0 | 33949.6 | 5773.57 |
| SA-11727 | RB-1 | Red Bluff North | 2023-04-04 | 27441.5 | 42195 | Sold | 2024-04-10 | 12.2 | 27385 | 2327.73 | 2079.41 | 1244.4 | 0 | 21733.5 | 5708.06 |
| SA-12591 | LC-2 | Paluxy Bend Ranches Ph 1 | 2023-04-04 | 35353.8 | 40995 | Sold | 2025-11-10 | 31.2 | 20055 | 1704.68 | 2212.98 | 2077.55 | 450 | 13609.8 | 21744 |
| SA-12825 | LC-2 | Paluxy Bend Ranches Ph 1 | 2023-04-04 | 57434 | 61095 | Sold | 2023-11-23 | 7.7 | 48805 | 4148.43 | 2596.56 | 1423.51 | 450 | 40186.5 | 17247.5 |
| SA-12668 | LC-2 | Shinoak Ridge | 2023-05-02 | 47042.5 | 53395 | Sold | 2023-09-06 | 4.2 | 43940 | 3734.9 | 1757.55 | 909.98 | 850 | 36687.6 | 10354.9 |
| SA-11423 | LC-1 | Hog Mountain Ranches | 2023-06-06 | 63213.9 | 71595 | Sold | 2025-04-07 | 22 | 35195 | 2991.58 | 2572.17 | 3085.48 | 0 | 26545.8 | 36668.2 |
| SA-13965 | LC-3 | Paluxy Bend Ranches Ph 2 | 2023-09-05 | 67500.9 | 75395 | Sold | 2024-05-13 | 8.2 | 43075 | 3661.38 | 2401.17 | 1834.19 | 850 | 34328.3 | 33172.7 |
| SA-10782 | CT-1 | Antelope Gap | 2023-10-03 | 34818.3 | 49495 | Sold | 2024-07-15 | 9.4 | 34580 | 2939.3 | 2251 | 1380.16 | 450 | 27559.5 | 7258.78 |
| SA-12147 | BF-2 | Lampkin Creek | 2023-10-03 | 62088.2 | 82195 | Sold | 2026-08-06 | 34.1 | 30750 | 2613.75 | 2306.07 | 4825.2 | 850 | 20155 | 41933.2 |
| SA-12250 | BF-2 | Post Oak Bend | 2023-10-03 | 29271.5 | 36195 | Sold | 2024-01-19 | 3.5 | 31805 | 2703.43 | 1899.62 | 461.4 | 0 | 26740.5 | 2530.95 |
| SA-13708 | CT-2 | Sipe Springs Ranchettes | 2023-11-07 | 33023.5 | 37295 | Sold | 2024-04-10 | 5.1 | 38620 | 3282.7 | 1572.04 | 766.88 | 850 | 32148.4 | 875.16 |
| SA-14271 | LC-3 | Paluxy Bend Ranches Ph 2 | 2023-11-07 | 101553 | 102795 | Sold | 2025-07-10 | 20.1 | 52530 | 4465.05 | 1605.91 | 3271.33 | 0 | 43187.7 | 58365.3 |
| SA-12327 | BF-2 | Lampkin Creek | 2023-12-05 | 29949.5 | 38695 | Sold | 2025-08-18 | 20.4 | 18325 | 1557.62 | 1852.97 | 1031.89 | 450 | 13432.5 | 16516.9 |
| SA-12689 | LC-2 | Shinoak Ridge | 2023-12-05 | 91053.1 | 104995 | Sold | 2025-05-22 | 17.5 | 60880 | 5174.8 | 2320.04 | 2636.24 | 1200 | 49548.9 | 41504.2 |

… (83 more rows and more columns in the original file)

**Sheet: Repurchase record**

| What sellers paid when we asked |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Demands went out at 60 days past due. 'Withdrawn' means the buyer caught up first; those are left out of the share paid. |   |   |   |   |   |   |   |   |
| Pool | Seller | Paid | Unpaid | Withdrawn | Dollars demanded and paid | Dollars demanded, not paid | Share paid, by number | Share paid, by dollars |
| LC-1 | Lone Cedar Ranches, LLC | 35 | 1 | 1 | 1,910,836.29 | 55750.9 | 0.9722 | 0.9717 |
| LC-2 | Lone Cedar Ranches, LLC | 26 | 1 | 2 | 1,425,155.04 | 39000.6 | 0.963 | 0.9734 |
| HP-1 | Hill &amp; Prairie Acreage, LLC | 8 | 0 | 0 | 502995 | 0 | 1 | 1 |
| LC-3 | Lone Cedar Ranches, LLC | 15 | 18 | 3 | 942226 | 1,361,914.19 | 0.4545 | 0.4089 |
| Option B on LC-4: demands we would expect to make |   | 38.0759 |   |   | 2,129,561.35 |   |   |   |

**Sheet: Sensitivity**

| How far the answers move if an assumption is wrong |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pool as offered unless stated. 'Terms we would ask for' = 16% holdback on 197 notes. 15,000 outcomes per case, so the base case differs slightly from the Summary. |   |   |   |   |   |   |   |
| Case | Expected defaults | Expected loss | 90% loss | 90% left with us: Option A | 90% left with us: Option B if fully honored | 90% left with us: terms we would ask for | Holdback % needed (late notes removed) |
| Base case | 70.3457 | 1,480,157.18 | 2,003,530.05 | 1,609,931.89 | 1,017,165.70 | 308858 | 0.15 |
| Every note sold back at 60 days would have reached 90 | 74.2514 | 1,540,414.61 | 2,049,458.59 | 1,655,806.97 | 990144 | 354928 | 0.1551 |
| Only half of them would have | 64.7675 | 1,385,805.35 | 1,895,044.52 | 1,501,560.97 | 1,032,379.80 | 212630 | 0.1385 |
| Defaults 20% more frequent | 79.7159 | 1,653,322.31 | 2,216,442.35 | 1,821,187.39 | 1,079,814.89 | 515061 | 0.1726 |
| Defaults 20% less frequent | 59.9229 | 1,284,084.63 | 1,757,110.27 | 1,363,626.72 | 929228 | 145106 | 0.123 |
| Resale prices 10% lower | 70.3457 | 1,680,732.00 | 2,241,008.63 | 1,845,100.01 | 1,142,708.55 | 516538 | 0.1727 |
| Resale prices 10% higher | 70.3457 | 1,288,825.89 | 1,777,861.76 | 1,384,300.12 | 897598 | 135846 | 0.128 |
| Land takes 50% longer to sell | 70.3457 | 1,701,328.89 | 2,271,757.33 | 1,878,273.79 | 1,160,504.74 | 541030 | 0.1761 |
| Treat seller as no different from our other sellers | 59.6723 | 1,375,635.73 | 2,048,999.04 | 1,654,732.54 | 1,016,710.26 | 356242 | 0.1552 |
| Ignore that new subdivisions differ from one another (understates the bad case) | 68.2087 | 1,388,223.04 | 1,717,454.69 | 1,323,971.15 | 931050 | 118503 | 0.1198 |

**Sheet: Back-test**

| Would the method have predicted our earlier pools? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each pool is left out, the model is refitted on the other eleven, and its defaults in the first 36 months (or to date) are forecast. |   |   |   |   |   |   |   |
| Pool | Notes | Months observed | Forecast | Low (10%) | High (90%) | Actual | Inside the range? |
| BF-1 | 112 | 36 | 9.5932 | 5 | 15 | 8 | Yes |
| CT-1 | 121 | 36 | 11.8815 | 6 | 18 | 9 | Yes |
| LC-1 | 124 | 36 | 27.9367 | 16 | 42 | 41.5941 | Yes |
| RB-1 | 131 | 36 | 11.0295 | 5 | 17 | 10 | Yes |
| BF-2 | 126 | 36 | 14.204 | 8 | 21 | 15 | Yes |
| LC-2 | 157 | 36 | 53.1135 | 36 | 71 | 31.7723 | No |
| HP-1 | 101 | 36 | 18.2782 | 10 | 27 | 6.5118 | No |
| CT-2 | 149 | 36 | 13.149 | 7 | 20 | 4 | No |
| LC-3 | 171 | 36 | 44.4042 | 31 | 59 | 50.4752 | Yes |
| RB-2 | 138 | 36 | 10.838 | 6 | 17 | 17 | Yes |
| BF-3 | 119 | 27 | 12.868 | 7 | 20 | 16 | Yes |
| HP-2 | 92 | 18 | 5.4322 | 2 | 9 | 7 | Yes |
| All | 1541 |   | 232.728 |   |   | 216.353 | 9 of 12 |
| The range is meant to hold 8 pools in 10. 'Actual' counts bought-back notes at the rate in 'Our history'. |   |   |   |   |   |   |   |

**Sheet: Method and checks**

| Method, assumptions and data checks |   |   |
|---|---|---|
| Everything here is recalculated by the script. |   |   |
| Assumptions | Value | Where it comes from / what it means |
| 90 days past due | 3 payments short | MBA count at month-end, original schedule, payments actually received. Extensions and re-aging ignored. |
| Default window | 36 months | January 2027 through December 2029 |
| Notes already 90 days late at closing | Not Defaulted Notes | Section 4 says 'first becomes' after Closing. Their losses are counted as ours and no option pays them. Counsel should settle the wording. |
| Realized Loss | Balance less Net Proceeds | Section 5; no interest, no discounting, never below zero. Measured against the note balance, not against what we pay for it. |
| A note that defaults and then catches up or pays off | No loss | As on our own book |
| Holdback draws | When the resale closes | Before month 18 from the full fund; to month 36 from 4% of price less earlier draws; nothing later |
| Repurchase | Whole loss avoided | When the demand is paid. Value is the loss avoided; accrued interest is ignored. |
| Proposed holdback after month 36 | 50% of unresolved balances | Never more than what is left in the fund; the rest is released to Seller |
| Later phases of a subdivision | Same place | Ph 1, Ph 2 and Ph 3 share one place effect, as it is the same road and sales office |
| Not covered by our history | - | A general fall in rural land prices, and any effect of roads not yet built in a new phase. See Sensitivity for lower prices and slower sales. |
| Default model (monthly chance of a first 90-day default) | Value | Where it comes from / what it means |
| Payments due so far: 1 to 12 | 0.0052 | Other sellers, average place, 10% down |
| Payments due so far: 13 to 18 | 0.0062 | Other sellers, average place, 10% down |
| Payments due so far: 19 to 24 | 0.0072 | Other sellers, average place, 10% down |
| Payments due so far: 25 to 30 | 0.0048 | Other sellers, average place, 10% down |
| Payments due so far: 31 to 36 | 0.0054 | Other sellers, average place, 10% down |
| Payments due so far: 37 to 48 | 0.003 | Other sellers, average place, 10% down |
| Payments due so far: 49 to 60 | 0.0013 | Other sellers, average place, 10% down |
| Payments due so far: over 60 | 0.0018 | Other sellers, average place, 10% down |
| Other effects | Value | Where it comes from / what it means |
| This seller compared with the others (multiple) | 1.92 | Log effect 0.65, standard error 0.31 |
| Each extra 5 points of down payment (multiple) | 0.80 | Log effect -4.56 per 100 points, standard error 0.94 |
| Spread between places (log scale) | 0.50 | About two places in three fall between 0.6 and 1.7 times the average |
| 60-day notes that went on to 90: this seller | 79 of 101 | Applied to notes the seller bought back at 60 days |
| 60-day notes that went on to 90: other sellers | 119 of 211 | Same, for the other sellers |
| One payment behind now: goes straight to 90 | 0.2064 | 686 note-months, this seller |
| Paid off early, per year | 0.0971 | All pools; buy-backs left out |
| After a default | Value | Where it comes from / what it means |
| Extended on reaching 90 days | 55 of 198 | Trinity allows one per buyer |
| Foreclosed, if not extended | 112 of 138 | 2 to 6 months after default |
| Foreclosed, if extended | 24 of 40 | 10 to 18 months after default |
| Extended, then missed again: foreclosed | 25 of 25 | Used for already-90-day notes the seller shows late again |
| Months from title to resale, middle case | 10.6 | 111 sold and 29 still unsold |
| Resale price as share of original price, sold after 3 months | 0.8651 | Middle case, average place |
| Resale price as share of original price, sold after 6 months | 0.7708 | Middle case, average place |
| Resale price as share of original price, sold after 12 months | 0.6548 | Middle case, average place |
| Resale price as share of original price, sold after 24 months | 0.5198 | Middle case, average place |
| Resale price as share of original price, sold after 36 months | 0.4355 | Middle case, average place |
| Commission and closing | 0.085 | Share of gross price; taxes, legal and cleanup are added on top |
| Data check | Result | Status |
| Offered notes on tape | 212 | OK |
| Offered balance less tape total | 0 | OK |
| Offered balance v. payments received: largest difference | 0 | OK |
| Our notes: duplicate IDs | 0 | OK |
| Our notes: balance at purchase v. schedule, largest difference | 0 | OK |
| Pools tab note counts v. tape | 0 | OK |
| Ledger: duplicate note-months | 0 | OK |
| REO log v. ledger title balance, largest difference | 0 | OK |
