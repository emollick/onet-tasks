#!/usr/bin/env python3
"""
WPM - Winter Production Model, v3.0 (proposed replacement for v2.3)
Fall Creek AgriSciences, Supply Analytics

Sets contracted winter acres by hybrid, in whole 80-acre blocks, so that the expected
season contribution is as large as possible within the contracted limit.

USAGE (run it in the folder that holds the input files, or point to that folder)
    python wpm_v3_0.py                       plan, offer and Finance figures; under a minute
    python wpm_v3_0.py --tests               the same, plus every validation test; some minutes
    python wpm_v3_0.py --dir PATH --out DIR  other input and output folders
Writes wpm_v3_0_run.xlsx and wpm_v3_0_results.json. The seed is fixed: same files, same answer.

INPUTS (unchanged from v2.3)
    wpm_config_SY2027.json, sales_history_SY2017-SY2026.csv,
    winter_field_records_SY2017-SY2026.csv, SY2027_hybrid_inputs.xlsx

WHAT CHANGED FROM v2.3
    1 Demand     A hybrid-year that sold out (under 1% left) tells us demand was AT LEAST what
                 was shipped. It is fitted as a censored observation, not as demand.
    2 Launches   First- and second-season hybrids have their own mean and spread.
    3 Yield      Units per CONTRACTED acre, lost fields included, because growers are paid on
                 contracted acres. Good and bad winters hit all fields together.
    4 Last year  Unsold seed of a final-season hybrid is destroyed at a cost, not carried over.
    5 Limit      When the limit binds, each block goes to the hybrid where it earns most.
                 v2.3 cut every hybrid by the same percentage.

MODEL
    ln(D/F) = mu[g] + season + e,   season ~ N(0, tau^2) shared by all hybrids in a year,
    e ~ N(0, sd[g]^2),  g = established or launch.  Fitted by maximum likelihood.
    Yield: draw one of the ten past winters, then draw each block from that winter's fields.
    Value of b blocks of hybrid i:
      G_i(b) = E[ p min(D,S) + k max(0,S-D) - v Y ] - rate*80*b,   S = NA supply + Y(b)
    G_i is concave in b, so adding blocks one at a time, best first, gives the optimum.
"""
import argparse
import json
import os
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize
from scipy.stats import norm

warnings.filterwarnings("ignore", category=RuntimeWarning)

SOLD_OUT = 0.01             # closing stock below this share of available = sold out (data dictionary)
LAUNCH_MAX_SEASON = 2       # first and second commercial season
PARENT_SEED_BLOCKS = 25     # S. Payne, 6 Nov 2026: parent seed for up to 25 pivots per hybrid
OFFER_BLOCKS = 24           # S. Payne, 6 Nov 2026: all or nothing, due whether or not planted
OFFER_STANDBY = 600.0       # USD per contracted acre, on top of the grower rate
N_YIELD = 20000             # yield draws for expected values (equal number per past winter)
N_SEASONS = 200000          # simulated seasons for the one-in-ten figure
GH_X, GH_W = np.polynomial.hermite_e.hermegauss(40)
GH_W = GH_W / GH_W.sum()


# ------------------------------------------------------------------ data
def load(folder):
    path = lambda n: os.path.join(folder, n)
    with open(path("wpm_config_SY2027.json")) as fh:
        cfg = json.load(fh)
    sales = add_flags(pd.read_csv(path(cfg["files"]["sales_history"])))
    fields = pd.read_csv(path(cfg["files"]["field_records"]))
    fields["y_contracted"] = fields["units_received"] / fields["contracted_acres"]
    book = path(cfg["files"]["hybrid_inputs"])
    hyb = pd.read_excel(book, sheet_name="Hybrids", header=3)
    hyb = hyb.dropna(subset=["nov_forecast_units"]).reset_index(drop=True)
    hyb["launch"] = (hyb["sales_year_no"] <= LAUNCH_MAX_SEASON).astype(int)
    hyb["final"] = hyb["final_sales_year"] == "Y"
    card = pd.read_excel(book, sheet_name="Cost rates", header=2).set_index("Item")["Rate"]
    disposal = float(card["Disposal of treated seed"])
    e = cfg["economics"]
    econ = dict(rate=e["grower_rate_per_contracted_acre"], var=e["variable_cost_per_unit"],
                carry=e["carryover_fraction"], disposal=disposal)
    assert econ["var"] == float(card["Variable winter cost, total"]), "config and rate card differ"
    assert econ["rate"] == float(card["Grower rate, Argentina"]), "config and rate card differ"
    return cfg, sales, fields, hyb, econ


def add_flags(s, threshold=SOLD_OUT):
    s = s.copy()
    s["ratio"] = s["net_shipped_units"] / s["nov_forecast_units"]
    s["cover"] = s["available_units"] / s["nov_forecast_units"]
    s["sold_out"] = 1 - s["net_shipped_units"] / s["available_units"] < threshold
    s["launch"] = (s["sales_year_no"] <= LAUNCH_MAX_SEASON).astype(int)
    s["final"] = s["final_sales_year"] == "Y"
    return s


# ------------------------------------------------------------------ demand
class Demand:
    """Demand over forecast. mu, sd by group (0 established, 1 launch); tau = season effect."""

    def __init__(self, mu, sd, tau, dist="ln", ll=None, x=None, cov=None):
        self.mu, self.sd, self.tau = np.asarray(mu, float), np.asarray(sd, float), float(tau)
        self.dist, self.ll, self.x, self.cov = dist, ll, x, cov
        self.tot = np.sqrt(self.sd ** 2 + self.tau ** 2)

    def mean(self):
        return np.exp(self.mu + self.tot ** 2 / 2) if self.dist == "ln" else self.mu

    def quantile(self, q):
        v = self.mu + norm.ppf(q) * self.tot
        return np.exp(v) if self.dist == "ln" else v

    def exp_sold(self, q, g):
        """E[min(D/F, q)]"""
        m, v = self.mu[g], self.tot[g]
        if self.dist == "ln":
            z = (np.log(q) - m) / v
            return np.exp(m + v * v / 2) * norm.cdf(z - v) + q * norm.sf(z)
        z = (q - m) / v
        return m * norm.cdf(z) - v * norm.pdf(z) + q * norm.sf(z)

    def sf(self, q, g):
        y = np.log(q) if self.dist == "ln" else q
        return norm.sf((y - self.mu[g]) / self.tot[g])

    def draw(self, g, eta, eps):
        v = self.mu[g] + self.tau * eta + self.sd[g] * eps
        return np.exp(v) if self.dist == "ln" else np.maximum(0, v)


def fit_general(d, X, Z, dist="ln", season=True, censor=True):
    """Max likelihood; X = design of the mean, Z = design of ln(sd). Returns x, ll, cov."""
    r = d["ratio"].to_numpy()
    c = d["sold_out"].to_numpy() & censor
    yr = d["sales_year"].to_numpy()
    years = np.unique(yr)
    idx = np.searchsorted(years, yr)
    y = np.log(r) if dist == "ln" else r
    jac = -np.log(r)[~c].sum() if dist == "ln" else 0.0
    kx, kz = X.shape[1], Z.shape[1]

    def nll(p):
        m, ls = X @ p[:kx], Z @ p[kx:kx + kz]
        t = np.exp(p[-1]) if season else 0.0
        nodes, w = (GH_X, GH_W) if season else (np.zeros(1), np.ones(1))
        z = (y[:, None] - m[:, None] - t * nodes[None]) / np.exp(ls)[:, None]
        l = np.where(c[:, None], norm.logsf(z), norm.logpdf(z) - ls[:, None])
        S = np.zeros((len(years), len(nodes)))
        np.add.at(S, idx, l)
        top = S.max(1)
        return -(np.log(np.exp(S - top[:, None]) @ w) + top).sum() - jac

    p0 = np.r_[np.linalg.lstsq(X, y, rcond=None)[0], [-2.0], np.zeros(kz - 1),
               [-2.7] if season else []]
    best = minimize(nll, p0, method="BFGS")
    best = minimize(nll, best.x, method="Nelder-Mead",
                    options=dict(maxiter=4000, xatol=1e-6, fatol=1e-8))
    k = len(best.x)
    h = 1e-3
    H = np.zeros((k, k))
    I = np.eye(k) * h
    for i in range(k):
        for j in range(i, k):
            H[i, j] = H[j, i] = (nll(best.x + I[i] + I[j]) - nll(best.x + I[i] - I[j])
                                 - nll(best.x - I[i] + I[j]) + nll(best.x - I[i] - I[j])) / (4 * h * h)
    return best.x, -best.fun, np.linalg.pinv(H)


def fit_demand(d, dist="ln", censor=True, season=True, pooled=False):
    L = d["launch"].to_numpy(float)
    one = np.ones(len(d))
    if pooled:
        X, Z = one[:, None], one[:, None]
    else:
        X, Z = np.c_[1 - L, L], np.c_[one, L]
    x, ll, cov = fit_general(d, X, Z, dist, season, censor)
    dem = unpack(x, dist, season, pooled)
    dem.ll, dem.x, dem.cov = ll, x, cov
    return dem


def unpack(x, dist="ln", season=True, pooled=False):
    tau = np.exp(x[-1]) if season else 0.0
    if pooled:
        return Demand([x[0]] * 2, [np.exp(x[1])] * 2, tau, dist)
    return Demand(x[:2], [np.exp(x[2]), np.exp(x[2] + x[3])], tau, dist)


# ------------------------------------------------------------------ winter yield
def yield_pools(fields):
    """Units per contracted acre, field by field, one pool per winter. Lost fields are zeros."""
    return [g["y_contracted"].to_numpy() for _, g in fields.groupby("sales_year")]


def yield_table(pools, seed, blocks, n=N_YIELD, block_acres=80, fixed=None):
    """Units from 0..blocks blocks (columns) in n draws (rows)."""
    if fixed is not None:
        return np.arange(blocks + 1)[None] * block_acres * fixed
    rng = np.random.default_rng(seed)
    per = n // len(pools)
    y = np.vstack([rng.choice(p, size=(per, blocks)) for p in pools])
    return np.c_[np.zeros(len(y)), np.cumsum(y, 1)] * block_acres


# ------------------------------------------------------------------ value and plan
def leftover_value(hyb, econ, final_aware=True):
    k = econ["carry"] * hyb["std_cost_usd"].to_numpy(float)
    return np.where(hyb["final"], -econ["disposal"], k) if final_aware else k


def value_curves(hyb, dem, Y, econ, final_aware=True, switch=0.0):
    """G[i, b]: expected contribution of hybrid i with b blocks, before the grower rate.
    switch = share of unmet demand met from the leftover stock of another hybrid (tests only)."""
    k = leftover_value(hyb, econ, final_aware)
    G = np.zeros((len(hyb), Y.shape[1]))
    for i in range(len(hyb)):
        F, N = float(hyb["nov_forecast_units"][i]), float(hyb["na_units"][i])
        S = N + Y
        sold = F * dem.exp_sold(S / F, hyb["launch"][i])
        G[i] = (hyb["net_price_usd"][i] * sold + k[i] * (S - sold) - econ["var"] * Y).mean(0)
        if switch:
            margin = hyb["net_price_usd"][i] - econ["carry"] * hyb["std_cost_usd"][i]
            G[i] += switch * margin * (F * dem.mean()[hyb["launch"][i]] - sold).mean(0)
    return G


def allocate(G, limit, block_cost, free=0):
    """Add blocks best first. The first `free` blocks carry no further cost (fee already due)."""
    b = np.zeros(len(G), int)
    M = np.diff(G, axis=1)
    order = []
    for j in range(limit):
        g = np.array([M[i, b[i]] if b[i] < M.shape[1] else -np.inf for i in range(len(G))])
        i = int(g.argmax())
        cost = 0.0 if j < free else block_cost
        if g[i] <= cost:
            break
        b[i] += 1
        order.append((i, g[i] - cost))
    return b, order


def total(G, b, block_cost):
    return G[np.arange(len(b)), b].sum() - block_cost * b.sum()


def offer_value(G, limit, block_cost, offer_cost):
    """Best plan with the offer taken, and what it adds to the best plan without it."""
    base, _ = allocate(G, limit, block_cost)
    b, order = allocate(G, limit + OFFER_BLOCKS, block_cost, free=OFFER_BLOCKS)
    paid = max(0, b.sum() - OFFER_BLOCKS)
    v = G[np.arange(len(b)), b].sum() - block_cost * paid - offer_cost
    return b, v - total(G, base, block_cost)


def simulate(hyb, plans, dem, pools, econ, seed, n=N_SEASONS, block_acres=80, fees=None):
    """Season contribution for several plans on the same simulated seasons."""
    rng = np.random.default_rng(seed + 1)
    half = n // 2
    eta = rng.standard_normal(half)
    eta = np.r_[eta, -eta]
    winter = rng.permutation(np.arange(n) % len(pools))
    k = leftover_value(hyb, econ)
    out = {name: np.zeros(n) for name in plans}
    top = max(int(max(b)) for b in plans.values())
    sizes = np.array([len(p) for p in pools])
    grid = np.full((len(pools), sizes.max()), np.nan)
    for j, p in enumerate(pools):
        grid[j, :len(p)] = p
    for i in range(len(hyb)):
        eps = rng.standard_normal(half)
        eps = np.r_[eps, -eps]
        D = float(hyb["nov_forecast_units"][i]) * dem.draw(hyb["launch"][i], eta, eps)
        m = max(int(b[i]) for b in plans.values())
        Y = np.zeros((n, m + 1))
        if m:
            pick = (rng.random((n, m)) * sizes[winter][:, None]).astype(int)
            Y[:, 1:] = np.cumsum(grid[winter[:, None], pick], 1) * block_acres
        for name, b in plans.items():
            y = Y[:, int(b[i])]
            S = float(hyb["na_units"][i]) + y
            sold = np.minimum(D, S)
            out[name] += (hyb["net_price_usd"][i] * sold + k[i] * (S - sold) - econ["var"] * y
                          - econ["rate"] * block_acres * b[i])
    for name, f in (fees or {}).items():
        out[name] -= f
    return out


# ------------------------------------------------------------------ v2.3, kept for comparison
def v23_parameters(sales, fields, sales_year, window=4):
    r = sales["ratio"]
    adj = r[sales["sales_year"] > sales_year - 1 - window].mean()
    ok = fields[fields["harvested_acres"] > 0]
    y = (ok["units_received"] / ok["harvested_acres"]).mean()
    return adj, r.std(ddof=1), y


def v23_plan(hyb, m, c, y, econ, limit, block_acres=80, k=None, dist="n"):
    """v2.3 rule. m and c may be one number or one per hybrid; k is the leftover value."""
    cost = econ["rate"] / y + econ["var"]
    k = leftover_value(hyb, econ, False) if k is None else k
    p = hyb["net_price_usd"].to_numpy(float)
    F = hyb["nov_forecast_units"].to_numpy(float)
    z = norm.ppf((p - cost) / (p - k))
    S = F * np.exp(m + z * c) if dist == "ln" else F * (m + z * c)
    acres = np.maximum(0, S - hyb["na_units"].to_numpy(float)) / y
    factor = min(1.0, limit * block_acres / acres.sum())
    return np.round(acres * factor / block_acres).astype(int), acres


# ------------------------------------------------------------------ the SY2027 run
def run(folder):
    cfg, sales, fields, hyb, econ = load(folder)
    A = cfg["acreage"]["block_acres"]
    limit = cfg["acreage"]["contracted_limit_acres"] // A
    seed = cfg["simulation"]["seed"]
    cost = econ["rate"] * A
    offer_cost = OFFER_BLOCKS * A * (econ["rate"] + OFFER_STANDBY)
    dem = fit_demand(sales)
    pools = yield_pools(fields)
    Y = yield_table(pools, seed, PARENT_SEED_BLOCKS)
    G = value_curves(hyb, dem, Y, econ)
    b, order = allocate(G, limit, cost)
    free, free_order = allocate(G, 10 ** 6, cost)
    bo, dv = offer_value(G, limit, cost, offer_cost)
    adj, cv, y23 = v23_parameters(sales, fields, cfg["sales_year"], cfg["adj_window_years"])
    b23, req23 = v23_plan(hyb, adj, cv, y23, econ, limit)
    paid = max(0, bo.sum() - OFFER_BLOCKS)
    plans = {"none": 0 * b, "v2.3": b23, "v3.0": b, "offer": bo}
    fees = {"offer": offer_cost + cost * paid - cost * bo.sum()}
    sims = simulate(hyb, plans, dem, pools, econ, seed, fees=fees)
    ev = {n: total(G, x, cost) for n, x in plans.items()}
    ev["offer"] = ev["v3.0"] + dv
    return dict(cfg=cfg, sales=sales, fields=fields, hyb=hyb, econ=econ, A=A, limit=limit, seed=seed,
                cost=cost, offer_cost=offer_cost, dem=dem, pools=pools, Y=Y, G=G, b=b, order=order,
                free=free, free_order=free_order, bo=bo, dv=dv, adj=adj, cv=cv, y23=y23, b23=b23,
                req23=req23, plans=plans, sims=sims, ev=ev)


# ------------------------------------------------------------------ validation tests (--tests)
def lr_row(question, base_ll, ll, df, note=""):
    p = stats.chi2.sf(max(0, 2 * (ll - base_ll)), df)
    return dict(question=question, gain_in_loglik=ll - base_ll, extra_parameters=df, p_value=p, reading=note)


def test_demand(s):
    """Which features belong in the demand model? Likelihood-ratio tests on the base v3.0 form."""
    L = s["launch"].to_numpy(float)
    one = np.ones(len(s))
    X, Z = np.c_[1 - L, L], np.c_[one, L]
    f = lambda X, Z, **k: fit_general(s, X, Z, **k)[1]
    base = f(X, Z)
    panel = (s["sales_year"] >= 2025).to_numpy(float)
    recent = (s["sales_year"] >= 2023).to_numpy(float)
    n = s["sales_year_no"].to_numpy()
    ages = np.c_[[(n == a).astype(float) for a in (1, 2, 3, 4, 5, 6)] + [(n >= 7).astype(float)]].T
    lf = np.log(s["nov_forecast_units"]).to_numpy()
    lf = lf - lf.mean()
    share = np.zeros(len(s))
    for _, g in s.groupby("sales_year"):
        F, so, rm = (g[c].to_numpy(float) for c in ("nov_forecast_units", "sold_out", "rel_maturity"))
        for i, j in enumerate(g.index):
            near = (np.abs(rm - rm[i]) <= 2) & (np.arange(len(g)) != i)
            share[j] = (F * so)[near].sum() / F[near].sum() if near.any() else 0
    prev = s.assign(sales_year=s["sales_year"] + 1).set_index(["sales_year", "hybrid"])["ratio"]
    pr = prev.reindex(pd.MultiIndex.from_frame(s[["sales_year", "hybrid"]])).to_numpy()
    has = (~np.isnan(pr)).astype(float)
    pl = np.where(np.isnan(pr), 0, np.log(np.where(np.isnan(pr), 1, pr)))
    col = lambda *c: np.column_stack(c)
    rows = [
        lr_row("Launches have a different spread from the rest", f(X, one[:, None]), base, 1, "IN v3.0"),
        lr_row("Launches have a different mean from the rest", f(one[:, None], Z), base, 1,
               "Not proven; kept, moves the mean by under 2%"),
        lr_row("Good and bad years move all hybrids together", f(X, Z, season=False), base, 1, "IN v3.0"),
        lr_row("Dealer panel changed launch mean or spread (SY2025-26)", base,
               f(col(X, L * panel), col(Z, L * panel)), 2, "No evidence; left out"),
        lr_row("Dealer panel changed launch spread only", base, f(X, col(Z, L * panel)), 1, "No evidence; left out"),
        lr_row("Forecast bias differs in the last four seasons", base, f(col(X, recent), Z), 1, "No evidence; left out"),
        lr_row("Forecast bias drifts year by year", base, f(col(X, s["sales_year"].to_numpy(float) - 2021.5), Z), 1,
               "No evidence; left out"),
        lr_row("Final-season hybrids sell differently from forecast", base, f(col(X, s["final"].to_numpy(float)), Z), 1,
               "No evidence; left out"),
        lr_row("Trait platform matters", base, f(col(X, (s["trait_platform"] == "TX5").to_numpy(float),
               (s["trait_platform"] == "CNV").to_numpy(float)), Z), 2, "No evidence; left out"),
        lr_row("Size of forecast matters (mean and spread)", base, f(col(X, lf), col(Z, lf)), 2, "No evidence; left out"),
        lr_row("A separate mean and spread for each season of life", base, f(ages, ages), 10, "No evidence beyond launch/rest; left out"),
        lr_row("Last year's shipped/forecast of the same hybrid matters", base, f(col(X, has, pl), Z), 2, "No evidence; left out"),
        lr_row("Sell-outs of neighbours (within 2 days maturity) lift demand", base, f(col(X, share), Z), 1, "No sign of it, but a weak test"),
    ]
    extra = dict(sub=fit_general(s, col(X, share), Z)[0][2], prev=fit_general(s, col(X, has, pl), Z)[0][3])
    x, ll, cov = fit_general(s, X, col(Z, L * panel))
    extra["panel_sd_ratio"] = [np.exp(x[4] + q * np.sqrt(cov[4, 4])) for q in (-1.96, 0, 1.96)]
    nl = fit_demand(s, "n")
    extra["normal_ll"], extra["ln_ll"] = nl.ll, base
    extra["pooled_ll"] = fit_demand(s, pooled=True).ll
    return pd.DataFrame(rows), extra


def test_joan(s, n=20000, seed=11):
    """Joan's figures, and what the pre-panel launch demand would have shown through SY2025-26 supply."""
    L = s[s["launch"] == 1]
    pre, pan = L[L["sales_year"] < 2025], L[L["sales_year"] >= 2025]
    last4 = s[s["sales_year"] >= 2023]
    old = fit_demand(s[s["sales_year"] < 2025])
    rng = np.random.default_rng(seed)
    yrs = (pan["sales_year"] == 2026).to_numpy(int)
    eta = rng.standard_normal((n, 2))[:, yrs]
    D = old.draw(1, eta, rng.standard_normal((n, len(pan))))
    seen = np.minimum(D, pan["cover"].to_numpy() * 0.995)
    m, sdv = seen.mean(1), seen.std(1, ddof=1)
    four = fit_demand(last4)
    nl4 = (last4["launch"] == 1).mean()
    return dict(all4_mean=last4["ratio"].mean(), n_panel=len(pan), panel_mean=pan["ratio"].mean(),
                panel_sd=pan["ratio"].std(ddof=1), pre_sd=pre["ratio"].std(ddof=1), pre_n=len(pre),
                all4_sold_out=int(last4["sold_out"].sum()), all4_n=len(last4),
                panel_sold_out=int(pan["sold_out"].sum()), panel_cover=pan["cover"].mean(),
                pre_cover=pre["cover"].mean(), pre_sold_out=int(pre["sold_out"].sum()),
                panel_total_cover=pan["available_units"].sum() / pan["nov_forecast_units"].sum(),
                old_true_mean=old.mean()[1], old_true_sd=float(D.std()),
                sim_mean=m.mean(), sim_mean_lo=np.quantile(m, .05), sim_mean_hi=np.quantile(m, .95),
                sim_sd=sdv.mean(), sim_sd_lo=np.quantile(sdv, .05), sim_sd_hi=np.quantile(sdv, .95),
                share_sd_below=(sdv <= pan["ratio"].std(ddof=1)).mean(),
                four_est=four.mean()[0], four_launch=four.mean()[1], four_all=(1 - nl4) * four.mean()[0] + nl4 * four.mean()[1],
                share_mean_below=(m <= pan["ratio"].mean()).mean())


def test_yield(f, s):
    f = f.merge(s[["sales_year", "hybrid", "trait_platform", "launch"]], on=["sales_year", "hybrid"])
    f["lost"] = f["units_received"] == 0
    f["day"] = (pd.to_datetime(f["planted"]) - pd.to_datetime((f["sales_year"] - 1).astype(str) + "-11-01")).dt.days
    f["rel"] = f["y_contracted"] / f.groupby("sales_year")["y_contracted"].transform("mean")
    h = f[~f["lost"]].copy()
    h["y"] = h["units_received"] / h["harvested_acres"]
    h["rel"] = h["y"] / h.groupby("sales_year")["y"].transform("mean")
    an = lambda col, v: stats.f_oneway(*[g[v] for _, g in h.groupby(col) if len(g) > 1]).pvalue
    by = f.groupby("sales_year").agg(blocks=("lost", "size"), lost=("lost", "sum"), per_contracted=("y_contracted", "mean"))
    by["per_harvested"] = h.groupby("sales_year")["y"].mean()
    g = f[f["grower_id"].isin(["G-203", "G-208"])]
    rows = [("Season", an("sales_year", "y"), "IN v3.0: whole winters are good or bad"),
            ("Hybrid (female parent), season removed", an("hybrid", "rel"), "No effect; one yield is right"),
            ("Trait platform, season removed", an("trait_platform", "rel"), "No effect; left out"),
            ("Launch against the rest, season removed", an("launch", "rel"), "No effect; left out"),
            ("Grower, season removed", an("grower_id", "rel"), "No effect; left out"),
            ("Town, season removed", an("location", "rel"), "No effect; left out"),
            ("Planting date, season removed", stats.linregress(h["day"], h["rel"]).pvalue, "No effect; left out")]
    info = dict(harvested=h["y"].mean(), contracted=f["y_contracted"].mean(), lost=int(f["lost"].sum()), blocks=len(f),
                season_cv=by["per_contracted"].std() / by["per_contracted"].mean(), v23_cv=0.20 / np.sqrt(10),
                los_ceibos_rel=g["rel"].mean(), los_ceibos_n=len(g),
                los_ceibos_p=stats.ttest_ind(g["rel"], f.loc[~f["grower_id"].isin(["G-203", "G-208"]), "rel"]).pvalue)
    return by.reset_index(), pd.DataFrame(rows, columns=["factor", "p_value", "reading"]), info


def test_changes(R):
    """Each change put into v2.3 alone, and each change taken out of v3.0 alone."""
    s, f, hyb, econ, G, lim, cost = (R[k] for k in ("sales", "fields", "hyb", "econ", "G", "limit", "cost"))
    g = hyb["launch"].to_numpy()
    adj, cv, y23 = R["adj"], R["cv"], R["y23"]
    v = lambda b: total(G, b, cost)
    v0, v1 = v(R["b23"]), v(R["b"])
    pool_n = fit_demand(s, "n", pooled=True)
    sdg = s.groupby("launch")["ratio"].std().to_numpy()
    yc = f["y_contracted"].mean()
    harv = f[f["harvested_acres"] > 0]
    hp = [(x["units_received"] / x["harvested_acres"]).to_numpy() for _, x in harv.groupby("sales_year")]
    old = Demand([adj] * 2, [cv] * 2, 0, "n")
    c23 = lambda Y: allocate(value_curves(hyb, old, Y, econ, False), lim, cost)[0]
    Yrand, Yfix = yield_table(hp, R["seed"], 25), yield_table(hp, R["seed"], 25, fixed=y23)
    one = [("1 Sold-out seasons treated as censored", v23_plan(hyb, pool_n.mu[0], pool_n.tot[0], y23, econ, lim)),
           ("2 Launches given their own spread", v23_plan(hyb, adj, sdg[g], y23, econ, lim)),
           ("3 Yield per contracted acre, lost fields in", v23_plan(hyb, adj, cv, yc, econ, lim)),
           ("4 Final-season leftovers destroyed at USD 9", v23_plan(hyb, adj, cv, y23, econ, lim, k=leftover_value(hyb, econ))),
           ("5 Limit shared by value, not by equal cut", (R["b23"], R["req23"]))]
    rows = [dict(change=n, blocks=int(b.sum()), acres_required=q.sum(), acres=int(b.sum()) * R["A"], acres_change=int(b.sum() - R["b23"].sum()) * R["A"],
                 gain_usd=v(b) - v0) for n, (b, q) in one]
    br, bf = c23(Yrand), c23(Yfix)
    rows.append(dict(change="6 Common good and bad winters in the yield", blocks=int(br.sum()), acres_required=np.nan,
                     acres=int(br.sum()) * R["A"], acres_change=int(br.sum() - bf.sum()) * R["A"], gain_usd=v(br) - v(bf)))
    Y = R["Y"]
    cen, unc = R["dem"], fit_demand(s, censor=False)
    poolln = fit_demand(s, pooled=True)
    cur = lambda d, Y=Y, fa=True: value_curves(hyb, d, Y, econ, fa)
    drop = [("1 Sold-out seasons treated as censored", cur(unc)),
            ("2 Launches given their own spread", cur(poolln)),
            ("3 Yield per contracted acre, lost fields in", cur(cen, Yrand)),
            ("4 Final-season leftovers destroyed at USD 9", cur(cen, Y, False)),
            ("6 Common good and bad winters in the yield", cur(cen, yield_table(R["pools"], 0, 25, fixed=yc))),
            ("7 Lognormal in place of Normal demand", cur(fit_demand(s, "n")))]
    back = []
    for n, g2 in drop:
        b, want = allocate(g2, lim, cost)[0], allocate(g2, 10 ** 6, cost)[0]
        back.append(dict(change=n, blocks=int(b.sum()), want_blocks=int(want.sum()), blocks_moved=int(np.abs(b - R["b"]).sum()),
                         loss_usd=v1 - v(b), offer_without_it=offer_value(g2, lim, cost, R["offer_cost"])[1]))
    # change 5: v3.0 unconstrained plan cut by the same percentage, then rounded as in v2.3
    q = R["free"] * lim / R["free"].sum()
    b = np.round(q).astype(int)
    raw = int(b.sum())
    while b.sum() > lim:
        i = np.argmax(np.where(b > 0, b - q, -9))
        b[i] -= 1
    while b.sum() < lim:
        i = np.argmin(b - q)
        b[i] += 1
    back.insert(4, dict(change="5 Limit shared by value, not by equal cut", blocks=int(b.sum()), want_blocks=int(R["free"].sum()),
                        blocks_moved=int(np.abs(b - R["b"]).sum()), loss_usd=v1 - v(b), offer_without_it=np.nan))
    joan = {}
    for n, d in [("Both of Joan's settings: 0.77 and 0.89, launch spread 0.16", Demand([0.89, 0.77], [sdg[0], 0.16], 0, "n")),
                 ("Joan's haircut only: our spreads", Demand(np.log([0.89, 0.77]) - cen.tot ** 2 / 2, cen.sd, cen.tau)),
                 ("Joan's panel spread only: our means", Demand(np.log(cen.mean()) - np.array([cen.tot[0], 0.16 / cen.mean()[1]]) ** 2 / 2,
                                                          [cen.sd[0], np.sqrt((0.16 / cen.mean()[1]) ** 2 - cen.tau ** 2)], cen.tau))]:
        b = allocate(cur(d), lim, cost)[0]
        want = allocate(cur(d), 10 ** 6, cost)[0]
        joan[n] = dict(rest_spread=d.tot[0], launch_spread=d.tot[1], launch_mean=d.mean()[1], moved=int(np.abs(b - R["b"]).sum()), blocks=int(b.sum()), want=int(want.sum()), launch_blocks=int(b[g == 1].sum()), loss_usd=v1 - v(b))
    return pd.DataFrame(rows), pd.DataFrame(back), joan, raw


def v23_exp_sold(F, A, m, c):
    z = (A / F - m) / c
    return F * (m * norm.cdf(z) - c * norm.pdf(z) + A / F * norm.sf(z))


def test_adam(R):
    """Adam's three acceptance tests, repeated, for v2.3, v3.0 and two models that use no skill at all."""
    s = R["sales"]
    F, A, y = (s[c].to_numpy(float) for c in ("nov_forecast_units", "available_units", "net_shipped_units"))
    g, live = s["launch"].to_numpy(), (s["sales_year"] >= 2023).to_numpy()
    r2 = lambda p: 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    tot = lambda p: p[live].sum() / y[live].sum() - 1
    d = R["dem"]
    p3 = np.array([F[i] * d.exp_sold(A[i] / F[i], g[i]) for i in range(len(s))])
    p23 = v23_exp_sold(F, A, R["adj"], R["cv"])
    r, so = s["ratio"].to_numpy(), s["sold_out"].to_numpy()
    inside23 = np.abs(r - R["adj"]) <= 1.2816 * R["cv"]
    cor = lambda p: np.corrcoef(y, p)[0, 1] ** 2

    def covered(low, high, sf):
        """Share inside the 80% interval; a sold-out year counts with the chance that demand was inside."""
        c = np.where(so, np.clip((sf(np.maximum(r, low)) - sf(high)) / sf(r), 0, 1), (r >= low) & (r <= high))
        return c.mean(), c[g == 0].mean(), c[g == 1].mean()
    c23 = covered(np.full(len(r), R["adj"] - 1.2816 * R["cv"]), np.full(len(r), R["adj"] + 1.2816 * R["cv"]),
                  lambda q: norm.sf((q - R["adj"]) / R["cv"]))
    c30 = covered(d.quantile(.1)[g], d.quantile(.9)[g], lambda q: norm.sf((np.log(q) - d.mu[g]) / d.tot[g]))
    sf30 = np.array([d.sf(A[i] / F[i], g[i]) for i in range(len(s))])
    sf23 = norm.sf((A / F - R["adj"]) / R["cv"])
    rows = [("v2.3 (Adam's figures)", r2(p23), tot(p23), inside23.mean()),
            ("v3.0", r2(p3), tot(p3), c30[0]),
            ("Supply alone: ship everything we have", r2(A), tot(A), np.nan),
            ("Forecast cut to supply: smaller of forecast and supply", r2(np.minimum(F, A)), tot(np.minimum(F, A)), np.nan)]
    adam = pd.DataFrame(rows, columns=["model", "r2", "total_live_error", "inside_80"])
    adam.insert(1, "r2_as_squared_correlation", [cor(p23), cor(p3), cor(A), cor(np.minimum(F, A))])
    info = dict(inside_est=inside23[g == 0].mean(), inside_launch=inside23[g == 1].mean(),
                v30_inside_est=c30[1], v30_inside_launch=c30[2], v23_fair_est=c23[1], v23_fair_launch=c23[2],
                sold_out_seen=int(so.sum()), sold_out_v23=sf23.sum(), sold_out_v30=sf30.sum())
    return adam, info


def backtest(R, first=2021, last=2026):
    """Rolling origin: for each season, both models are fitted only on the seasons before it."""
    s, f, hyb, econ, lim = R["sales"], R["fields"], R["hyb"], R["econ"], R["limit"]
    idx0 = hyb["std_cost_usd"].mean()
    rows, per, det = [], [], []
    for T in range(first, last + 1):
        tr, te = s[s["sales_year"] < T], s[s["sales_year"] == T].reset_index(drop=True)
        ft = f[f["sales_year"] < T]
        scale = te["std_cost_usd"].mean() / idx0
        ec = dict(rate=econ["rate"] * scale, var=econ["var"] * scale, carry=econ["carry"], disposal=econ["disposal"] * scale)
        cost = ec["rate"] * R["A"]
        d = fit_demand(tr)
        m, c, y = v23_parameters(tr, ft, T, R["cfg"]["adj_window_years"])
        q, g, so = te["cover"].to_numpy(), te["launch"].to_numpy(), te["sold_out"].to_numpy()
        r = te["ratio"].to_numpy()
        p23 = norm.sf((q - m) / c)
        p3 = np.array([d.sf(q[i], g[i]) for i in range(len(te))])
        ls23 = np.where(so, norm.logsf((r - m) / c), norm.logpdf((r - m) / c) - np.log(c))
        z = (np.log(r) - d.mu[g]) / d.tot[g]
        ls3 = np.where(so, norm.logsf(z), norm.logpdf(z) - np.log(d.tot[g]) - np.log(r))
        Y = yield_table(yield_pools(ft), R["seed"], PARENT_SEED_BLOCKS)
        b3 = allocate(value_curves(te, d, Y, ec), lim, cost)[0]
        b23, _ = v23_plan(te, m, c, y, ec, lim)
        ybar = f.loc[f["sales_year"] == T, "y_contracted"].mean()
        F, N, A = (te[x].to_numpy(float) for x in ("nov_forecast_units", "na_units", "available_units"))
        ship, price, k = te["net_shipped_units"].to_numpy(float), te["net_price_usd"].to_numpy(float), leftover_value(te, ec)

        def con(b, D):
            S = N + b * R["A"] * ybar
            sold = np.minimum(D, S)
            return price * sold + k * (S - sold) - ec["var"] * (S - N) - cost * b
        lo = con(b3, ship) - con(b23, ship)                       # demand no more than shipped
        hi = con(b3, np.full(len(te), 1e9)) - con(b23, np.full(len(te), 1e9))
        S3, S23 = N + b3 * R["A"] * ybar, N + b23 * R["A"] * ybar
        exact = ~so | ((S3 <= A) & (S23 <= A)) | (b3 == b23)
        worst = np.where(exact, lo, np.minimum(lo, hi))
        rng = np.random.default_rng(T)
        u = rng.random((4000, len(te)))
        full = R["dem"]
        ycut = (np.log(r) - full.mu[g]) / full.tot[g]
        Dc = F * np.exp(full.mu[g] + full.tot[g] * norm.isf(u * norm.sf(ycut)))
        Dm = np.where(so, Dc, ship)
        mid = np.mean([con(b3, x) - con(b23, x) for x in Dm], axis=0)
        mid = np.where(exact, lo, mid)
        per.append(dict(season=T, hybrids=len(te), sold_out=int(so.sum()), v23_expected=p23.sum(), v30_expected=p3.sum(),
                        sold_out_launch=int(so[g == 1].sum()), v23_launch=p23[g == 1].sum(), v30_launch=p3[g == 1].sum(),
                        score_v23=ls23.sum(), score_v30=ls3.sum(), adj_v23=m, mean_est_v30=d.mean()[0], mean_launch_v30=d.mean()[1],
                        sd_est=d.tot[0], sd_launch=d.tot[1], blocks_v23=int(b23.sum()), blocks_v30=int(b3.sum()), yield_actual=ybar,
                        n_exact=int((exact & (b3 != b23)).sum()), gain_exact=lo[exact].sum(),
                        n_exact_more=int((exact & (b3 > b23)).sum()), gain_exact_more=lo[exact & (b3 > b23)].sum(),
                        n_exact_less=int((exact & (b3 < b23)).sum()), gain_exact_less=lo[exact & (b3 < b23)].sum(),
                        n_bounded=int((~exact).sum()), gain_worst=worst.sum(), gain_central=mid.sum()))
        for i in range(len(te)):
            det.append(dict(season=T, hybrid=te["hybrid"][i], launch=int(g[i]), sold_out=bool(so[i]), blocks_v23=int(b23[i]),
                            blocks_v30=int(b3[i]), exact=bool(exact[i]), gain_if_demand_equals_shipped=lo[i],
                            gain_worst=worst[i], gain_central=mid[i], p_sold_out_v23=p23[i], p_sold_out_v30=p3[i]))
    return pd.DataFrame(per), pd.DataFrame(det)


def test_loop(R, n=4000):
    """What v2.3 would do to its own adjustment if its SY2027 plan went ahead."""
    hyb, d, g = R["hyb"], R["dem"], R["hyb"]["launch"].to_numpy()
    F, N = hyb["nov_forecast_units"].to_numpy(float), hyb["na_units"].to_numpy(float)
    out = {}
    for name, b in (("v2.3", R["b23"]), ("v3.0", R["b"])):
        S = N + np.stack([R["Y"][:, int(b[i])] for i in range(len(b))], 1)
        ratio = np.array([np.mean(d.exp_sold(S[:, i] / F[i], g[i])) for i in range(len(b))])
        so = np.array([np.mean(d.sf(S[:, i] / F[i], g[i])) for i in range(len(b))])
        l3 = R["sales"]
        l3 = l3[l3["sales_year"] >= 2024]["ratio"]
        out[name] = dict(ratio_2027=ratio.mean(), sold_out=so.sum(), adj_2028=(l3.sum() + ratio.sum()) / (len(l3) + len(ratio)))
    return out


def robustness(R):
    """Does the answer survive other reasonable readings of the data? Judge = the stated alternative."""
    s, f, hyb, econ, lim, cost = (R[k] for k in ("sales", "fields", "hyb", "econ", "limit", "cost"))
    raw = pd.read_csv(os.path.join(R["folder"], R["cfg"]["files"]["sales_history"]))
    P, Y, sd = R["pools"], R["Y"], R["seed"]
    d = R["dem"]
    launch = lambda mean, spread: Demand([d.mu[0], np.log(mean) - spread ** 2 / 2], [d.sd[0], np.sqrt(spread ** 2 - d.tau ** 2)], d.tau)
    harv = f[f["harvested_acres"] > 0]
    hp = [(x["units_received"] / x["harvested_acres"]).to_numpy() for _, x in harv.groupby("sales_year")]
    no2 = [p for (y, _), p in zip(f.groupby("sales_year"), P) if y not in (2021, 2025)]
    econ2 = lambda c: dict(econ, carry=c)
    cases = [("v3.0 as proposed", d, Y, econ, True),
             ("Normal demand in place of lognormal", fit_demand(s, "n"), Y, econ, True),
             ("Sold out = under 0.5% left", fit_demand(add_flags(raw, 0.005)), Y, econ, True),
             ("Sold out = under 2% left", fit_demand(add_flags(raw, 0.02)), Y, econ, True),
             ("Last four seasons only", fit_demand(s[s["sales_year"] >= 2023]), Y, econ, True),
             ("Launch spread half of ours (a much better panel)", launch(d.mean()[1], d.tot[1] / 2), Y, econ, True),
             ("Launch mean 10% lower", launch(d.mean()[1] * .9, d.tot[1]), Y, econ, True),
             ("Launch mean 10% higher", launch(d.mean()[1] * 1.1, d.tot[1]), Y, econ, True),
             ("All demand 5% lower", Demand(d.mu + np.log(.95), d.sd, d.tau), Y, econ, True),
             ("All demand 5% higher", Demand(d.mu + np.log(1.05), d.sd, d.tau), Y, econ, True),
             ("Carryover worth 75% of standard cost, not 88%", d, Y, econ2(.75), True),
             ("Carryover worth 60% of standard cost, not 88%", d, Y, econ2(.60), True),
             ("No winter like SY2021 or SY2025", d, yield_table(no2, sd, 25), econ, True),
             ("Yield per harvested acre, no lost fields (v2.3 basis)", d, yield_table(hp, sd, 25), econ, True),
             ("Harvested-acre yield and 88% carryover for final-season seed", d, yield_table(hp, sd, 25), econ, False)]
    rows = []
    cases = [c + (0.0,) for c in cases] + [
        (f"{int(100 * w)}% of unmet demand moves to another of our hybrids", d, Y, econ, True, w) for w in (.1, .2, .3, .4, .5)]
    for n, dm, y, e, fa, w in cases:
        G = value_curves(hyb, dm, y, e, fa, w)
        b = allocate(G, lim, cost)[0]
        want = allocate(G, 10 ** 6, cost)[0]
        _, dv = offer_value(G, lim, cost, R["offer_cost"])
        rows.append(dict(case=n, launch_mean=dm.mean()[1], launch_spread=dm.tot[1], acres_wanted=int(want.sum()) * R["A"], acres_planned=int(b.sum()) * R["A"],
                         blocks_moved=int(np.abs(b - R["b"]).sum()) , v30_over_v23=total(G, R["b"], cost) - total(G, R["b23"], cost),
                         cost_of_our_plan_against_best=total(G, b, cost) - total(G, R["b"], cost), offer=dv))
    # the fitted numbers are themselves uncertain
    rng = np.random.default_rng(5)
    y = yield_table(P, 3, 25, n=2000)
    gain, off = [], []
    Gm = 0
    for x in rng.multivariate_normal(d.x, d.cov, 500):
        G = value_curves(hyb, unpack(x), y, econ)
        gain.append(total(G, R["b"], cost) - total(G, R["b23"], cost))
        off.append(offer_value(G, lim, cost, R["offer_cost"])[1])
        Gm = Gm + G / 500
    gain, off = np.array(gain), np.array(off)
    unc = dict(gain_mean=gain.mean(), gain_p5=np.quantile(gain, .05), gain_p95=np.quantile(gain, .95), gain_pos=(gain > 0).mean(),
               offer_mean=offer_value(Gm, lim, cost, R["offer_cost"])[1], offer_p5=np.quantile(off, .05), offer_p95=np.quantile(off, .95), offer_neg=(off < 0).mean(),
               blocks_moved=int(np.abs(allocate(Gm, lim, cost)[0] - R["b"]).sum()))
    return pd.DataFrame(rows), unc


def p10_parts(R):
    """How much of the one-in-ten figure comes from hybrids and fields moving together."""
    d, plans = R["dem"], {k: R["plans"][k] for k in ("v2.3", "v3.0")}
    ind = Demand(d.mu, d.tot, 1e-9)
    flat = [np.concatenate(R["pools"])]
    q = lambda v: {k: dict(mean=x.mean(), p10=np.quantile(x, .1)) for k, x in v.items()}
    return dict(full=q({k: R["sims"][k] for k in plans}),
                hybrids_independent=q(simulate(R["hyb"], plans, ind, R["pools"], R["econ"], R["seed"])),
                hybrids_and_fields_independent=q(simulate(R["hyb"], plans, ind, flat, R["econ"], R["seed"])))


def test_timing(s):
    t = s[s["sold_out"] & (s["winter_units"] > 0)]
    return dict(winter_years=int((s["winter_units"] > 0).sum()), sold_out_with_winter=len(t), winter_units=int(t["winter_units"].sum()),
                share_shipped=t["net_shipped_units"].sum() / t["available_units"].sum())


def test_correlation(R):
    """Do good demand years and good winters go together? Season means, ten points."""
    s, f = R["sales"], R["fields"]
    e = s[(s["launch"] == 0)]
    r = [fit_one(g) for _, g in e.groupby("sales_year")]
    y = f.groupby("sales_year")["y_contracted"].mean()
    c = stats.pearsonr(r, y)
    return dict(r=c.statistic, p=c.pvalue, demand=dict(zip(y.index, r)))


def fit_one(g):
    """Mean of ln(D/F) in one season for established hybrids, censored, spread held at 0.124."""
    r, so = np.log(g["ratio"].to_numpy()), g["sold_out"].to_numpy()
    f = lambda m: -np.where(so, norm.logsf((r - m) / .124), norm.logpdf((r - m) / .124)).sum()
    return float(minimize(lambda x: f(x[0]), [0.0], method="Nelder-Mead").x[0])


def regret(R):
    """Both plans valued on both models' assumptions."""
    old = Demand([R["adj"]] * 2, [R["cv"]] * 2, 0, "n")
    G = value_curves(R["hyb"], old, yield_table(R["pools"], 0, 25, fixed=R["y23"]), R["econ"], False)
    return {n: total(G, b, R["cost"]) for n, b in R["plans"].items() if n != "offer"}


# ------------------------------------------------------------------ output
def plan_table(R):
    h = R["hyb"]
    g = h["launch"].to_numpy()
    d = R["dem"]
    n = len(h)
    F = h["nov_forecast_units"].to_numpy(float)
    i = np.arange(n)
    M = np.diff(R["G"], axis=1) - R["cost"]
    b = R["b"]
    S = [h["na_units"][j] + R["Y"][:, b[j]] for j in i]
    S23 = [h["na_units"][j] + R["Y"][:, R["b23"][j]] for j in i]
    return pd.DataFrame(dict(
        hybrid=h["hybrid"], sales_year_no=h["sales_year_no"].astype(int), trait=h["trait_platform"], final=np.where(h["final"], "Y", ""),
        forecast=F, na_units=h["na_units"], demand_mean=F * d.mean()[g], demand_p10=F * d.quantile(.1)[g], demand_p90=F * d.quantile(.9)[g],
        blocks_v23=R["b23"], blocks_v30=b, blocks_unlimited=R["free"], blocks_offer=R["bo"],
        winter_units_v30=[R["Y"][:, b[j]].mean() for j in i],
        p_short_none=[float(d.sf(h["na_units"][j] / F[j], g[j])) for j in i],
        p_short_v23=[float(np.mean(d.sf(S23[j] / F[j], g[j]))) for j in i],
        p_short_v30=[float(np.mean(d.sf(S[j] / F[j], g[j]))) for j in i],
        winter_value_v23=R["G"][i, R["b23"]] - R["cost"] * R["b23"] - R["G"][:, 0],
        winter_value_v30=R["G"][i, b] - R["cost"] * b - R["G"][:, 0],
        last_block_value=[M[j, b[j] - 1] if b[j] else np.nan for j in i],
        next_block_value=[M[j, b[j]] if b[j] < M.shape[1] else np.nan for j in i]))


def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, pd.DataFrame):
        return clean(o.to_dict("records"))
    if isinstance(o, (list, tuple, np.ndarray)):
        return [clean(v) for v in o]
    if isinstance(o, np.generic):
        return o.item()
    return o


def main():
    ap = argparse.ArgumentParser(description="Winter Production Model v3.0")
    ap.add_argument("--dir", default=".")
    ap.add_argument("--out", default=".")
    ap.add_argument("--tests", action="store_true")
    a = ap.parse_args()
    R = run(a.dir)
    R["folder"] = a.dir
    d, q = R["dem"], lambda v: float(np.quantile(v, 0.10))
    se = np.sqrt(np.diag(d.cov))
    dif = R["sims"]["v3.0"] - R["sims"]["v2.3"]
    plan = plan_table(R)
    res = dict(
        demand=dict(mu=d.mu, sd=d.sd, tau=d.tau, total_sd=d.tot, mean=d.mean(), median=d.quantile(.5), loglik=d.ll, x=d.x, se=se),
        v23=dict(adj=R["adj"], cv=R["cv"], y=R["y23"], acres_required=R["req23"].sum(), blocks=R["b23"].sum(),
                 own_basis=regret(R)),
        mean=R["ev"], p10={k: q(v) for k, v in R["sims"].items()}, sim_mean={k: v.mean() for k, v in R["sims"].items()},
        diff=dict(share_better=(dif > 0).mean(), p10=q(dif), p5=np.quantile(dif, .05), p50=np.median(dif), p90=np.quantile(dif, .9)),
        offer=dict(value=R["dv"], cost=R["offer_cost"], blocks=R["bo"].sum(), breakeven_fee=OFFER_STANDBY + R["dv"] / (OFFER_BLOCKS * R["A"]),
                   p10_change=q(R["sims"]["offer"]) - q(R["sims"]["v3.0"]),
                   share_better=(R["sims"]["offer"] > R["sims"]["v3.0"]).mean()),
        wanted_blocks=R["free"].sum(), plan=plan,
        block_order=[dict(pivot=j + 1, hybrid=R["hyb"]["hybrid"][i], net_at_grower_rate=v) for j, (i, v) in enumerate(R["free_order"])],
        winter_cost={n: dict(grower=R["cost"] * int(b.sum()), units=float(sum(R["Y"][:, int(x)].mean() for x in b)),
                             variable=R["econ"]["var"] * float(sum(R["Y"][:, int(x)].mean() for x in b))) for n, b in R["plans"].items()},
        checks=dict(concave_where_blocks_pay=bool((np.diff(R["G"], n=2, axis=1)[np.diff(R["G"], axis=1)[:, 1:] > R["cost"]] < 0).all()), sim_less_exact={k: R["sims"][k].mean() - R["ev"][k] for k in R["sims"]},
                    p10_half_gap=q(R["sims"]["v3.0"][::2]) - q(R["sims"]["v3.0"][1::2])),
        last_in=[(R["hyb"]["hybrid"][i], v) for i, v in R["free_order"][R["limit"] - 3:R["limit"]]],
        first_out=[(R["hyb"]["hybrid"][i], v) for i, v in R["free_order"][R["limit"]:R["limit"] + 3]])
    if a.tests:
        s = R["sales"]
        res["season"] = s.groupby("sales_year").agg(hybrids=("ratio", "size"), cover=("cover", "mean"), ratio=("ratio", "mean"),
                                                    sold_out=("sold_out", "sum"), sold_out_launch=("sold_out", lambda v: int((v & (s.loc[v.index, "launch"] == 1)).sum()))).reset_index()
        res["demand_tests"], res["demand_extra"] = test_demand(s)
        res["joan"] = test_joan(s)
        res["yield_by_season"], res["yield_tests"], res["yield_info"] = test_yield(R["fields"], s)
        res["into_v23"], res["out_of_v30"], res["joan_plans"], res["raw_equal_cut_blocks"] = test_changes(R)
        res["adam"], res["adam_info"] = test_adam(R)
        res["backtest"], res["backtest_detail"] = backtest(R)
        res["loop"] = test_loop(R)
        res["p10_parts"], res["timing"], res["demand_yield"] = p10_parts(R), test_timing(s), test_correlation(R)
        res["robust"], res["uncertainty"] = robustness(R)
    res = clean(res)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "wpm_v3_0_results.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    summ = pd.DataFrame([
        ("Contracted limit, acres", R["limit"] * R["A"]), ("Acres planned, v3.0", int(R["b"].sum()) * R["A"]),
        ("Acres planned, v2.3", int(R["b23"].sum()) * R["A"]), ("Acres worth planting if there were no limit", int(R["free"].sum()) * R["A"]),
        ("Demand/forecast, mean, established", round(d.mean()[0], 3)), ("Demand/forecast, mean, launch", round(d.mean()[1], 3)),
        ("Demand/forecast, spread, established", round(d.tot[0], 3)), ("Demand/forecast, spread, launch", round(d.tot[1], 3)),
        ("Season contribution, mean, v3.0 plan, USD", round(R["ev"]["v3.0"])), ("Season contribution, mean, v2.3 plan, USD", round(R["ev"]["v2.3"])),
        ("Season contribution, one-in-ten bad season, v3.0 plan, USD", round(res["p10"]["v3.0"])),
        ("Season contribution, one-in-ten bad season, v2.3 plan, USD", round(res["p10"]["v2.3"])),
        ("24 extra pivots: change in mean, USD", round(R["dv"])), ("24 extra pivots: answer", "YES" if R["dv"] > 0 else "NO")],
        columns=["Item", "Value"])
    with pd.ExcelWriter(os.path.join(a.out, "wpm_v3_0_run.xlsx")) as xw:
        summ.to_excel(xw, sheet_name="Summary", index=False)
        plan.assign(acres_v30=plan["blocks_v30"] * R["A"]).round(4).to_excel(xw, sheet_name="Plan", index=False)
    print(summ.to_string(index=False))
    print(plan.loc[plan["blocks_v30"] > 0, ["hybrid", "blocks_v23", "blocks_v30"]].assign(acres=plan["blocks_v30"] * R["A"]).to_string(index=False))


if __name__ == "__main__":
    main()
