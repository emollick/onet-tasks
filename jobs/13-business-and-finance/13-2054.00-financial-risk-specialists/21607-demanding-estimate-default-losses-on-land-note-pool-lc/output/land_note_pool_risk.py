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
    r += 2; header(ws, r, ["2. The two options, pool as offered", "Expected worth to us", f"Left with us, {c:.0%} figure", "Chance we stay within $%s" % f"{lim:,.0f}", "Note"])
    for k, lab, nt in (("none", "No support", ""), ("A", "Option A: holdback as drafted", "Half the fund is gone at month 18, the rest at month 36"), ("B_full", "Option B: if every demand is paid", "Only defaults in months 1-12"),
                       ("B_record", "Option B: at the average of the seller's earlier pools", "One simulated pool in three behaves like each of LC-1, LC-2, LC-3" if pool == "LC-4" else ""), ("B_last", "Option B: at the record on the latest pool", f"{M['rec'].iloc[-1]:.0%} of demands paid")):
        s = o["support"][k]; r += 1; row(ws, r, [lab, s.mean(), z90(o["total"] - s), (o["total"] - s <= lim).mean(), nt], [None, USD, USD, PC1])
    r += 1; row(ws, r, ["Share of demands the seller must pay for B to equal A", o["support"]["A"].mean() / o["support"]["B_full"].mean(), None, None, None], [None, PCT])
    r += 2; header(ws, r, ["3. What to ask for", "Amount", f"Left with us, {c:.0%} figure", "Chance we stay within $%s" % f"{lim:,.0f}", "Terms"])
    s = t["support"]["ask"]; r += 1; row(ws, r, [f"Holdback of {t['ask_pct']:.0%} of the purchase price on the remaining {t['n']} notes", f"={t['ask_pct']}*{cfg['price_pct']}*SUMIFS({rng_('H')},{rng_('AA')},\"Keep\")", z90(t["total"] - s), (t["total"] - s <= lim).mean(), "No step-down; covers defaults within 36 months until the land is sold"], [None, USD, USD, PC1], bold=True)
    r += 1; row(ws, r, ["Smallest holdback that meets the limit", t["ask_exact"], lim, c, "Same terms"], [None, PC1, USD, PC1])
    r += 1; row(ws, r, ["Expected draws on that holdback", s.mean(), None, None, "The rest goes back to the seller"], [None, USD])
    s = sm["support"]["ask"]; r += 1; row(ws, r, [f"Fallback: {cfg['holdback_pct']:.0%} holdback on only the {sm['n']} notes with at least {cfg['fallback_min_down']:.0%} down", cfg["holdback_pct"] * sm["price"], z90(sm["total"] - s), (sm["total"] - s <= lim).mean(), f"Balance ${sm['upb']:,.0f}; same terms, no step-down"], [None, USD, USD, PC1])
    # ---- options
    Alt = dict(S, isdef=isd | S["early"], dflt=np.where(S["early"], 1, dfl)); allk = o["keep"]; fp = o["price"]
    altA = option_a(Alt, allk, cfg["holdback_pct"] * fp, cfg["stepdown_month"], cfg["stepdown_pct"] * fp, cfg["holdback_end_month"]); altB = option_b(Alt, allk, cfg["repurchase_months"], np.ones((n, J), bool))
    r = 4
    for nm, z in (("Pool as offered", o), (f"After removing {nrem} notes", t), (f"Only notes with {cfg['fallback_min_down']:.0%} or more down (and the {nrem} removed)", sm)):
        row(wo, r, [f"{nm}: {z['n']} notes, balance ${z['upb']:,.0f}, price ${z['price']:,.0f}"], bold=True, fill=SUB); r += 1
        header(wo, r, ["Support", "Expected loss before support", "Expected worth of support", "Expected left with us", "Left with us, 90% figure", "Chance within limit", "What it assumes"])
        for k, lab, nt in (("none", "None", ""), ("A", f"A: {cfg['holdback_pct']:.0%} holdback, {cfg['stepdown_pct']:.0%} after month {cfg['stepdown_month']}", "Draws when the resale closes; already-90 notes not covered"),
                           ("B_full", "B: repurchase, every demand paid", f"Defaults in months 1-{cfg['repurchase_months']}"), ("B_record", "B: repurchase, average of earlier pools", "Each earlier pool's payment record equally likely"),
                           ("B_last", "B: repurchase, latest pool's record", f"{M['rec'].iloc[-1]:.0%} of demands paid"), ("ask", "Proposed: holdback to the end, no step-down", f"{(t['ask_pct'] if z is t else cfg['holdback_pct']):.0%} of price")):
            if k not in z["support"]: continue
            s = z["support"][k]; r += 1; row(wo, r, [lab, z["total"].mean(), s.mean(), f"=B{r}-C{r}", z90(z["total"] - s), (z["total"] - s <= lim).mean(), nt], [None, USD, USD, USD, USD, PC1], bold=k == "ask")
        if z is o:
            for lab, s in (("A, if section 4 is read to cover notes already 90 days late", altA), ("B, every demand paid, read the same way", altB)):
                r += 1; row(wo, r, [lab, z["total"].mean(), s.mean(), f"=B{r}-C{r}", z90(z["total"] - s), (z["total"] - s <= lim).mean(), "Alternative reading; counsel should settle the wording"], [None, USD, USD, USD, USD, PC1])
        r += 2
    row(wo, r, ["Distribution of the total, pool as offered"], bold=True, fill=SUB); r += 1
    header(wo, r, ["Percentile", "New defaults", "Loss before support", "Left: Option A", "Left: B fully paid", "Left: B latest record", f"Left: proposed terms ({t['n']} notes)"])
    for pc in (.05, .1, .25, .5, .75, .8, .9, .95, .99): r += 1; row(wo, r, [f"{pc:.0%} of outcomes at or below", q(o["defaults"], pc), q(o["total"], pc)] + [q(o["total"] - o["support"][k], pc) for k in ("A", "B_full", "B_last")] + [q(t["total"] - t["support"]["ask"], pc)], [None, NUM] + [USD] * 5)
    # ---- sizing
    header(wh, 4, ["Holdback % of price", "Amount", "Left with us, 90% figure", "Over / (under) the limit", "Inside the limit?"]); r = 4
    for g, v in zip(*t["ask_grid"]):
        if g > .255: break
        r += 1; row(wh, r, [round(float(g), 2), f"=A{r}*{t['price']:.2f}", v, f"=C{r}-{lim}", f'=IF(C{r}<={lim},"Yes","No")'], [PCT, USD, USD, "$#,##0;($#,##0)"], bold=abs(g - t["ask_pct"]) < .001, fill=SUB if abs(g - t["ask_pct"]) < .001 else None)
    r += 2; S_ = S; k_ = t["keep"]; tot = t["total"]; row(wh, r, ["Why each term matters", None, "90% figure left", None, None], bold=True, fill=SUB); pp = t["price"]; a_ = t["ask_pct"]
    for lab, v in ((f"{a_:.0%}, proposed terms", z90(tot - t["support"]["ask"])), (f"{a_:.0%}, but fund closes at month {H}", z90(tot - option_ask(S_, k_, a_ * pp, H, 0, 9999)[0])),
                   (f"{a_:.0%}, but half released at month {cfg['stepdown_month']} and closed at {H}", z90(tot - option_a(S_, k_, a_ * pp, cfg["stepdown_month"], a_ * pp / 2, H))),
                   (f"25%, but fund closes at month {H}", z90(tot - option_ask(S_, k_, .25 * pp, H, 0, 9999)[0])), (f"{cfg['holdback_pct']:.0%}, proposed terms", z90(tot - option_ask(S_, k_, cfg["holdback_pct"] * pp, H, cfg["ask_tail_share"], 9999)[0]))):
        r += 1; row(wh, r, [None, None, v, None, None], [None, None, USD]); wh.cell(r, 1, lab).font = NF; wh.cell(r, 1).alignment = Alignment(wrap_text=False)
    # ---- timing
    wt = sheet("Timing", "When defaults happen and when losses land", "Pool as offered, expected figures by month after closing. Losses on the already-90-day notes are left out because no fund covers them.", [14, 18, 20, 24, 24])
    header(wt, 4, ["Month after closing", "New defaults, to date", "Realized Loss, to date", "Most Option A could hold in escrow", "Share of final loss realized"]); cl = np.where(isd, S["loss"], 0); fin = cl.sum() / n
    for m in range(1, 97):
        r = 4 + m; fund = cfg["holdback_pct"] if m <= cfg["stepdown_month"] else cfg["stepdown_pct"] if m <= cfg["holdback_end_month"] else 0
        row(wt, r, [m, (isd & (dfl <= m)).sum() / n, cl[S["sale"] <= m].sum() / n, fund * o["price"], f"=C{r}/{fin:.2f}"], [NUM, N1, USD, USD, PCT])
    wt.freeze_panes = "A5"; ch = LineChart(); ch.title = "Realized Loss to date v. Option A escrow"; ch.height, ch.width = 9, 18
    ch.add_data(Reference(wt, min_col=3, max_col=4, min_row=4, max_row=100), titles_from_data=True); ch.set_categories(Reference(wt, min_col=1, min_row=5, max_row=100)); ch.x_axis.title, ch.y_axis.title = "Months after closing", "Dollars"; ch.x_axis.delete = ch.y_axis.delete = False; ch.x_axis.tickLblSkip = 12
    for s_ in ch.series: s_.smooth = False
    wt.add_chart(ch, "G4")
    # ---- history
    wy = sheet("Our history", "What our own pools did", "90 days counted from the original schedule. Notes a seller bought back at 60 days left before they could reach 90; they count at the rate our other 60-day notes went on.", [9, 32, 12, 8, 14, 9, 11, 13, 13, 12, 12, 12, 14, 12, 11, 11, 9, 14, 14])
    header(wy, 4, ["Pool", "Seller", "Bought", "Notes", "Balance bought", "Avg down", "Ever reached 90 days", "...of which Trinity's due date never showed it", "Bought back at 60 days, before 90", f"Reached 90 within {H} mo", f"Bought back within {H} mo", "Share of buy-backs counted", f"Share of notes defaulting within {H} mo", "90+ on Trinity's system today", "Extensions", "Tracts taken back", "Sold", "Realized Loss to date", "Balance of unsold tracts"], 75)
    hist = history_table(M); r = 4
    for h in hist:
        r += 1; h = list(h); h[2] = h[2].to_pydatetime(); row(wy, r, h[:12] + [f"=(J{r}+K{r}*L{r})/D{r}"] + h[12:], [None, None, DT, NUM, USD, PC1, NUM, NUM, NUM, NUM, NUM, PCT, PC1, NUM, NUM, NUM, NUM, USD, USD])
    a0, a1 = 5, r; own = cfg["seller"]
    for lab, cond in ((f"{own}: all pools", f'"{own}"'), ("All other sellers", f'"<>{own}"')):
        r += 1; sf = lambda col: f"=SUMIFS({col}{a0}:{col}{a1},$B{a0}:$B{a1},{cond})"
        row(wy, r, ["Total", lab, None, sf("D"), sf("E"), None, sf("G"), sf("H"), sf("I"), sf("J"), sf("K"), None, f"=SUMPRODUCT(($B{a0}:$B{a1}{'=' if cond[1] != '<' else '<>'}\"{own}\")*(J{a0}:J{a1}+K{a0}:K{a1}*L{a0}:L{a1}))/D{r}", sf("N"), sf("O"), sf("P"), sf("Q"), sf("R"), sf("S")], [None, None, None, NUM, USD, None, NUM, NUM, NUM, NUM, NUM, PCT, PC1, NUM, NUM, NUM, NUM, USD, USD], bold=True, fill=SUB)
    D = M["D"]; w = D[(D.own == 1) & (D.mob <= H)].assign(v=lambda x: x.ev + x.rp * M["roll"][1]); early12 = w.v[w.mob <= 12].sum(); nown = int((M["N"].own == 1).sum())
    r += 2; wy.cell(r, 1, f"The seller's yardstick tried on the {nown} {cfg['seller']} notes we own or have owned").font = BF
    for lab, v, fm_ in (("90+ on the servicer's system today, as a share of notes bought (the seller's measure)", f"=N{a1+1}/D{a1+1}", PC1), (f"Reached 90 days or were bought back at 60 within {H} months", f"=(J{a1+1}+K{a1+1})/D{a1+1}", PC1),
                        ("...counting buy-backs only at the rate 60-day notes went on to 90", f"=M{a1+1}", PC1), (f"Share of those {H}-month defaults that came after month 12", float(1 - early12 / w.v.sum()) if len(w) else None, PC1),
                        ("Average down payment on the offered pool", float(O["Down Pmt %"].mean()), PC1), ("Offered notes with less than 5% down", int((O["Down Pmt %"] < .05).sum()), NUM), ("Offered notes whose due date the seller has moved", int((O.moved > 0).sum()), NUM)):
        r += 1; wy.cell(r, 1, lab).font = NF; x = wy.cell(r, 8, v); x.font = BF; x.number_format = fm_
    r += 2; wy.cell(r, 1, f"BF-3 and HP-2 have been with us less than {H} months, so their shares will still rise." if pool == "LC-4" else f"Pools bought less than {H} months ago will still rise.").font = IT
    # ---- REO
    wr = sheet("REO results", "Every tract taken back: net proceeds and Realized Loss", "Net Proceeds and Realized Loss follow term sheet section 5. Unsold tracts show no loss yet; they are counted in the model as still waiting, not left out.", [11, 8, 26, 12, 13, 13, 12, 12, 11, 13, 13, 13, 13, 12, 12, 10])
    header(wr, 4, ["Note ID", "Pool", "Subdivision", "Title date", "Balance at title", "Original sale price", "Status", "Resale closed", "Months held", "Gross price", "Commission & closing", "Legal & trustee", "Property taxes", "Cleanup", "Net Proceeds", "Realized Loss"])
    for i, x in R.reset_index(drop=True).iterrows():
        r = 5 + i; sd = bool(x.sold)
        row(wr, r, [x.id, x.Pool, x.Subdivision, x["Title Date"].to_pydatetime(), x["UPB at Title"], x["Original Sale Price"], x["REO Status"], x["Resale Closing Date"].to_pydatetime() if sd else None, round(x.months, 1), x["Gross Resale Price"] if sd else None, x["Commission & Closing"] if sd else None, x["Legal & Trustee"], x["Property Taxes Paid"], x["Cleanup / Mowing"],
                    f"=J{r}-SUM(K{r}:N{r})" if sd else None, f"=MAX(0,E{r}-O{r})" if sd else None], [None, None, None, DT, USD, USD, None, DT, N1] + [USD] * 7)
    r1 = r; wr.freeze_panes = "B5"; wr.auto_filter.ref = f"A4:P{r1}"; wr.column_dimensions["R"].width = 26
    for i, w in enumerate((26, 10, 14, 14, 12)): wr.column_dimensions[gl(18 + i)].width = w
    for i, h in enumerate(["Months from title to resale", "Tracts sold", "Balance at title", "Realized Loss", "Loss as % of balance"]): x = wr.cell(4, 18 + i, h); x.font, x.fill, x.alignment = HF, HB, Alignment(wrap_text=True, vertical="center")
    for i, (lo, hi) in enumerate(((0, 6), (6, 12), (12, 18), (18, 999))):
        r = 5 + i; cond = f'$G$5:$G${r1},"Sold",$I$5:$I${r1},">{lo}",$I$5:$I${r1},"<={hi}"'
        for j, v in enumerate([f"Up to {hi}" if lo == 0 else f"{lo} to {hi}" if hi < 999 else f"More than {lo}", f"=COUNTIFS({cond})", f"=SUMIFS($E$5:$E${r1},{cond})", f"=SUMIFS($P$5:$P${r1},{cond})", f"=U{r}/T{r}"]):
            x = wr.cell(r, 18 + j, v); x.font = NF; x.number_format = [None, NUM, USD, USD, PCT][j] or "General"
    for j, v in enumerate(["All sold", "=SUM(S5:S8)", "=SUM(T5:T8)", "=SUM(U5:U8)", "=U9/T9"]): x = wr.cell(9, 18 + j, v); x.font = BF; x.fill = SUB; x.number_format = [None, NUM, USD, USD, PCT][j] or "General"
    for j, v in enumerate(["Not sold yet", f'=COUNTIF($G$5:$G${r1},"<>Sold")', f'=SUMIFS($E$5:$E${r1},$G$5:$G${r1},"<>Sold")', "to come", None]): x = wr.cell(10, 18 + j, v); x.font = NF; x.number_format = [None, NUM, USD, None, None][j] or "General"
    # ---- claims
    wc = sheet("Repurchase record", "What sellers paid when we asked", "Demands went out at 60 days past due. 'Withdrawn' means the buyer caught up first; those are left out of the share paid.", [10, 32, 12, 12, 12, 16, 16, 14, 14])
    header(wc, 4, ["Pool", "Seller", "Paid", "Unpaid", "Withdrawn", "Dollars demanded and paid", "Dollars demanded, not paid", "Share paid, by number", "Share paid, by dollars"]); r = 4
    for p_, g in M["C"].groupby("Pool", sort=False):
        r += 1; cnt = g.Status.value_counts(); am = g.groupby("Status")["Demand Amount"].sum()
        row(wc, r, [p_, g.Seller.iloc[0]] + [int(cnt.get(k, 0)) for k in ("Paid", "Unpaid", "Withdrawn")] + [am.get("Paid", 0.), am.get("Unpaid", 0.), f"=C{r}/(C{r}+D{r})", f"=F{r}/(F{r}+G{r})"], [None, None, NUM, NUM, NUM, USD, USD, PCT, PCT])
    dm = isd & (dfl <= cfg["repurchase_months"]); am = np.where(dm, S["upb"], 0).sum(1); r += 2
    row(wc, r, [f"Option B on {pool}: demands we would expect to make", None, dm.sum(1).mean(), None, None, am.mean()], [None, None, N1, None, None, USD], bold=True); wc.cell(r, 1).alignment = Alignment(wrap_text=False)
    # ---- sensitivity, back-test
    wv = sheet("Sensitivity", "How far the answers move if an assumption is wrong", f"Pool as offered unless stated. 'Terms we would ask for' = {t['ask_pct']:.0%} holdback on {t['n']} notes. 15,000 outcomes per case, so the base case differs slightly from the Summary.", [64] + [16] * 7)
    header(wv, 4, list(sens.columns), 62)
    for i, x in enumerate(sens.values.tolist()): row(wv, 5 + i, x, [None, N1, USD, USD, USD, USD, USD, PC1], bold=i == 0)
    wk = sheet("Back-test", "Would the method have predicted our earlier pools?", "Each pool is left out, the model is refitted on the other eleven, and its defaults in the first 36 months (or to date) are forecast." if pool == "LC-4" else "Each pool left out in turn and forecast from the rest.", [12, 10, 12, 12, 12, 12, 12, 14])
    header(wk, 4, list(bt.columns) + ["Inside the range?"])
    for i, x in enumerate(bt.values.tolist()): r = 5 + i; row(wk, r, x + [f'=IF(AND(G{r}>=E{r},G{r}<=F{r}),"Yes","No")'], [None, NUM, NUM, N1, N1, N1, N1])
    r += 1; row(wk, r, ["All", f"=SUM(B5:B{r-1})", None, f"=SUM(D5:D{r-1})", None, None, f"=SUM(G5:G{r-1})", f'=COUNTIF(H5:H{r-1},"Yes")&" of "&ROWS(H5:H{r-1})'], [None, NUM, None, N1, None, None, N1], bold=True, fill=SUB)
    r += 2; wk.cell(r, 1, "The range is meant to hold 8 pools in 10. 'Actual' counts bought-back notes at the rate in 'Our history'.").font = IT
    # ---- method
    wm = sheet("Method and checks", "Method, assumptions and data checks", "Everything here is recalculated by the script.", [60, 22, 80]); r = 4; f = M["fit"]; nA = f["nA"]; af = M["after"]; rs = M["rs"]
    def block(title, items, fm_=None):
        nonlocal r
        header(wm, r, [title, "Value", "Where it comes from / what it means"], 20)
        for a_, b_, c_ in items: r += 1; row(wm, r, [a_, b_, c_], [None, fm_ or (PC1 if isinstance(b_, float) and 0 < b_ < 1 else None)])
        r += 2
    rr = M["rr"]; pr = lambda k: f"{af[k][0]} of {af[k][1]}"
    block("Assumptions", [
        ("90 days past due", "3 payments short", "MBA count at month-end, original schedule, payments actually received. Extensions and re-aging ignored."),
        ("Default window", "36 months", "January 2027 through December 2029" if pool == "LC-4" else f"{H} months after closing"),
        ("Notes already 90 days late at closing", "Not Defaulted Notes", "Section 4 says 'first becomes' after Closing. Their losses are counted as ours and no option pays them. Counsel should settle the wording."),
        ("Realized Loss", "Balance less Net Proceeds", "Section 5; no interest, no discounting, never below zero. Measured against the note balance, not against what we pay for it."),
        ("A note that defaults and then catches up or pays off", "No loss", "As on our own book"),
        ("Holdback draws", "When the resale closes", "Before month 18 from the full fund; to month 36 from 4% of price less earlier draws; nothing later" if pool == "LC-4" else "Per config"),
        ("Repurchase", "Whole loss avoided", "When the demand is paid. Value is the loss avoided; accrued interest is ignored."),
        ("Proposed holdback after month 36", f"{cfg['ask_tail_share']:.0%} of unresolved balances", "Never more than what is left in the fund; the rest is released to Seller"),
        ("Later phases of a subdivision", "Same place", "Ph 1, Ph 2 and Ph 3 share one place effect, as it is the same road and sales office"),
        ("Not covered by our history", "-", "A general fall in rural land prices, and any effect of roads not yet built in a new phase. See Sensitivity for lower prices and slower sales.")])
    block("Default model (monthly chance of a first 90-day default)", [(f"Payments due so far: {AGE_EDGES[i]+1} to {AGE_EDGES[i+1]}" if i < nA - 1 else f"Payments due so far: over {AGE_EDGES[i]}", float(np.exp(f["mean"][i] + f["mean"][nA] * .10)), "Other sellers, average place, 10% down") for i in range(nA)], "0.00%")
    r -= 1
    block("Other effects", [("This seller compared with the others (multiple)", f"{np.exp(f['mean'][nA + 1]):.2f}", f"Log effect {f['mean'][nA+1]:.2f}, standard error {f['sd'][nA+1]:.2f}"),
        ("Each extra 5 points of down payment (multiple)", f"{np.exp(.05 * f['mean'][nA]):.2f}", f"Log effect {f['mean'][nA]:.2f} per 100 points, standard error {f['sd'][nA]:.2f}"),
        ("Spread between places (log scale)", f"{f['tu']:.2f}", "About two places in three fall between %.1f and %.1f times the average" % (np.exp(-f["tu"]), np.exp(f["tu"]))),
        ("60-day notes that went on to 90: this seller", f"{rr[1][0]} of {rr[1][1]}", "Applied to notes the seller bought back at 60 days"), ("60-day notes that went on to 90: other sellers", f"{rr[0][0]} of {rr[0][1]}", "Same, for the other sellers"),
        ("One payment behind now: goes straight to 90", float(M["p30"]), f"{M['n30']} note-months, this seller"), ("Paid off early, per year", float(M["prepay"] * 12), "All pools; buy-backs left out")], None)
    block("After a default", [("Extended on reaching 90 days", pr("ext"), "Trinity allows one per buyer"), ("Foreclosed, if not extended", pr("title_noext"), f"{int(af['lag_noext'].min())} to {int(af['lag_noext'].max())} months after default"), ("Foreclosed, if extended", pr("title_ext"), f"{int(af['lag_ext'].min())} to {int(af['lag_ext'].max())} months after default"),
        ("Extended, then missed again: foreclosed", pr("title_miss_again"), "Used for already-90-day notes the seller shows late again"),
        ("Months from title to resale, middle case", round(float(rs["lag"] + rs["tscale"]), 1), f"{int(R.sold.sum())} sold and {int((~R.sold).sum())} still unsold")] +
        [(f"Resale price as share of original price, sold after {k} months", float(np.exp(rs["beta"][0] + rs["beta"][1] * np.sqrt(k))), "Middle case, average place") for k in (3, 6, 12, 24, 36)] + [("Commission and closing", float(rs["comm"]), "Share of gross price; taxes, legal and cleanup are added on top")])
    header(wm, r, ["Data check", "Result", "Status"], 20)
    for a_, b_, c_ in M["checks"]: r += 1; row(wm, r, [a_, b_, c_])
    for ws in wb: ws.freeze_panes = ws.freeze_panes or "A5"
    for ws in (wn, wr, wt): ws.print_title_rows = "4:4"
    wb.save(path)
    # store calculated values so previews show numbers (Excel recalculates anyway)
    import shutil, subprocess, tempfile
    so = shutil.which("soffice") or shutil.which("libreoffice")
    if so:
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([so, "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", d, path], capture_output=True)
            g = os.path.join(d, os.path.basename(path))
            if os.path.exists(g): shutil.copy(g, path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Credit loss on an offered land-note pool")
    ap.add_argument("--inputs", default="inputs"); ap.add_argument("--output", default="output"); ap.add_argument("--config"); ap.add_argument("--sims", type=int)
    a = ap.parse_args(); cfg = dict(CONFIG)
    if a.config: cfg.update(json.load(open(a.config)))
    if a.sims: cfg["n_sims"] = a.sims
    M = analyse(cfg, a.inputs); Z = results(M)
    for k, z in Z.items():
        print(f"\n[{k}] notes {z['n']}  balance {z['upb']:,.0f}  price {z['price']:,.0f}")
        print(f"  new 90-day defaults  mean {z['defaults'].mean():.1f}  90% {q(z['defaults'],.9):.0f}")
        for nm in ("covered", "uncovered", "total"): print(f"  loss {nm:10s} mean {z[nm].mean():,.0f}  90% {q(z[nm],.9):,.0f}")
        for nm, s in z["support"].items(): print(f"  {nm:9s} worth {s.mean():,.0f}   left: mean {(z['total']-s).mean():,.0f}  90% {q(z['total']-s,.9):,.0f}  P(within limit) {(z['total']-s<=cfg['loss_limit']).mean():.1%}")
    z = Z["trimmed"]; print(f"\nSmallest holdback that meets the limit on the trimmed pool: {z['ask_exact']:.2%}; asking {z['ask_pct']:.0%} = ${z['ask_pct']*z['price']:,.0f}")
    print("\nBack-test and sensitivities ..."); bt = backtest(M); sens = sensitivities(M, Z)
    os.makedirs(a.output, exist_ok=True); path = os.path.join(a.output, cfg["workbook"])
    write_workbook(M, Z, bt, sens, path); print("Saved", path)
