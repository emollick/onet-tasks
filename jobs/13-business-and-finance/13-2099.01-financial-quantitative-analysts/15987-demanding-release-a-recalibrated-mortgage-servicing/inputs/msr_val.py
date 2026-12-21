#!/usr/bin/env python3
"""
msr_val.py  --  Kinzie Home Mortgage Corporation, MSR Valuation
Monte Carlo OAS valuation of the owned servicing portfolio (C30 and G30).

Release 5.2   2023-08-14   O. Tran

Usage
    python msr_val.py value --params params_v5.2.json --dir . --out out/
    python msr_val.py risk  --params params_v5.2.json --dir . --out out/
    python msr_val.py track --params params_v5.2.json --dir . --out out/ --months 12

value   fair value by cohort, written to cohort_value.csv
risk    parallel shock table at constant OAS, written to risk.csv
track   model against actual speeds, written to tracking.csv

Change history
    4.0   2019-02   R. Osei     rewrite from the SAS model
    4.3   2020-06   R. Osei     burnout state (cum_itm) added, read from the warehouse tape
    5.0   2021-11   O. Tran     Monte Carlo rates replace the single forward path
    5.1   2022-09   O. Tran     delinquency cost split out from performing cost
    5.2   2023-08   O. Tran     turnover and S-curve refit, trailing 18 months to June 2023
    5.2   2025-04   J. Mitchell dials added to params file (no code release, config only)
"""
import argparse
import json
import os

import numpy as np
import pandas as pd

N_MONTHS = 360


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------
def cpr_to_smm(cpr):
    return 1.0 - (1.0 - np.asarray(cpr, dtype=float)) ** (1.0 / 12.0)


def smm_to_cpr(smm):
    return 1.0 - (1.0 - np.asarray(smm, dtype=float)) ** 12.0


def month_index(s):
    """'2026-11' or '2026-11-30' -> integer month count."""
    y, m = str(s)[:7].split("-")
    return int(y) * 12 + int(m) - 1


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------
def load_inputs(folder, asof):
    tape = pd.read_csv(os.path.join(folder, f"portfolio_{asof}.csv"))
    curve = pd.read_csv(os.path.join(folder, f"curve_{asof}.csv"))
    rates = pd.read_csv(os.path.join(folder, "mortgage_rate_history.csv"))
    rates["m"] = rates["month"].map(month_index)
    return tape, curve, rates


# --------------------------------------------------------------------------
# rates
# --------------------------------------------------------------------------
def simulate_rates(curve, p, shock_bp=0.0):
    """
    One-factor Hull-White around the 1-month SOFR forward curve.
    Returns short (paths x months) and ten-year swap rate (paths x months),
    both decimal. Antithetic, fixed seed. Paths are scaled month by month so
    that the simulated discount factors reprice the input curve.
    """
    r = p["rates"]
    a, sig, n = r["hw_mean_reversion"], r["hw_vol"], r["paths"]
    dt = 1.0 / 12.0
    f = curve["fwd_1m_sofr_pct"].to_numpy()[:N_MONTHS] / 100.0 + shock_bp / 1e4
    f10 = curve["fwd_10y_swap_pct"].to_numpy()[:N_MONTHS] / 100.0 + shock_bp / 1e4
    rng = np.random.default_rng(r["seed"])
    z = rng.standard_normal((n // 2, N_MONTHS))
    z = np.vstack([z, -z])
    decay = np.exp(-a * dt)
    step = sig * np.sqrt((1.0 - np.exp(-2.0 * a * dt)) / (2.0 * a))
    x = np.zeros((n, N_MONTHS))
    for t in range(1, N_MONTHS):
        x[:, t] = x[:, t - 1] * decay + step * z[:, t]
    short = f[None, :] + x
    target = np.cumprod(1.0 / (1.0 + f * dt))
    df = np.ones(n)
    for t in range(N_MONTHS):
        want = target[t]
        got = np.mean(df / (1.0 + short[:, t] * dt))
        short[:, t] += (got / want - 1.0) / dt      # small convexity term
        df = df / (1.0 + short[:, t] * dt)
    load10 = (1.0 - np.exp(-10.0 * a)) / (10.0 * a)
    ten = f10[None, :] + load10 * x
    return short, ten


def mortgage_rate_paths(ten, rates_hist, curve):
    """Offered 30-year rate = 10-year swap rate + today's basis, in percent."""
    basis = rates_hist["par_rate_pct"].iloc[-1] - curve["spot_10y_swap_pct"].iloc[0]
    return ten * 100.0 + basis


# --------------------------------------------------------------------------
# prepayments
# --------------------------------------------------------------------------
def turnover_smm(age, cal_month, pp):
    base = cpr_to_smm(pp["turnover_cpr"])
    ramp = np.minimum(age / pp["turnover_ramp_months"], 1.0)
    seas = np.asarray(pp["seasonality"])[cal_month]
    return base * ramp * seas


def refi_smm(incentive, age, cum_itm, pp):
    """incentive and cum_itm in percentage points."""
    s = 1.0 / (1.0 + np.exp(-(incentive - pp["refi_mid"]) / pp["refi_width"]))
    burn = pp["burn_floor"] + (1.0 - pp["burn_floor"]) * np.exp(-pp["burn_rate"] * cum_itm)
    ramp = np.minimum(age / pp["refi_ramp_months"], 1.0)
    return cpr_to_smm(pp["refi_max_cpr"] * s * burn * ramp)


def core_smm(note, mtg_rate, age, cal_month, cum_itm, pp):
    """Single-month mortality for one product. Arrays broadcast."""
    incentive = note - mtg_rate
    t = turnover_smm(age, cal_month, pp)
    r = refi_smm(incentive, age, cum_itm, pp)
    return 1.0 - (1.0 - t) * (1.0 - r)


def dial(note, product, p):
    """Note-rate band multiplier on total SMM."""
    for b in p.get("dials", []):
        if b["product"] == product and b["note_from"] <= note < b["note_to"]:
            return b["mult"]
    return 1.0


# --------------------------------------------------------------------------
# cash flows and value
# --------------------------------------------------------------------------
def cohort_cashflows(row, asof_m, short, mtg, p):
    """Net servicing cash flow per $1 of current UPB, paths x months."""
    pp = p["prepay"][row["product"]]
    cf = p["cashflow"][row["product"]]
    note, age0 = row["note_rate"], int(row["age"])
    n = short.shape[0]
    rem = int(min(N_MONTHS, 360 - age0))
    c = note / 1200.0
    mult = dial(note, row["product"], p)

    bal = np.ones(n)
    loans = np.ones(n)                       # fraction of loans still here
    cum = np.full(n, float(row["cum_itm"]))
    per_loan = 1.0 / row["avg_balance"]      # loans per $1 of UPB today
    flows = np.zeros((n, N_MONTHS))
    surv = np.zeros((n, N_MONTHS))
    for t in range(rem):
        surv[:, t] = bal
        infl = (1.0 + cf["cost_inflation"]) ** (t / 12.0)
        cost = (cf["cost_performing"] + cf["dq_rate"] * cf["cost_delinquent"]) / 12.0 * infl
        fee = bal * cf["service_fee"] / 12.0
        anc = loans * per_loan * cf["ancillary_per_loan"] / 12.0
        flt = bal * cf["escrow_pct"] * np.maximum(short[:, t], 0.0) / 12.0
        flows[:, t] = fee + anc + flt - loans * per_loan * cost

        cal = (asof_m + 1 + t) % 12
        smm = core_smm(note, mtg[:, t], age0 + t + 1, cal, cum, pp) * mult
        smm = np.minimum(smm, 1.0)
        cum = cum + np.maximum(note - mtg[:, t], 0.0)
        sched = c / ((1.0 + c) ** (rem - t) - 1.0)
        bal = bal * (1.0 - sched) * (1.0 - smm)
        loans = loans * (1.0 - smm)
    return flows, surv


def present_value(flows, short, oas_bp):
    df = np.cumprod(1.0 / (1.0 + (short + oas_bp / 1e4) / 12.0), axis=1)
    return (flows * df).sum(axis=1).mean()


def value_portfolio(tape, curve, rates, p, asof, shock_bp=0.0):
    short, ten = simulate_rates(curve, p, shock_bp)
    mtg = mortgage_rate_paths(ten, rates, curve)
    asof_m = month_index(asof)
    out = []
    for _, row in tape.iterrows():
        flows, surv = cohort_cashflows(row, asof_m, short, mtg, p)
        px = present_value(flows, short, p["oas_bp"][row["product"]])
        mean_bal = surv.mean(axis=0)
        wal = mean_bal.sum() / 12.0
        out.append({
            "cohort_id": row["cohort_id"], "product": row["product"],
            "note_rate": row["note_rate"], "upb": row["upb"],
            "price_pct": 100.0 * px,
            "multiple": px / p["cashflow"][row["product"]]["service_fee"],
            "avg_life_yrs": wal,
            "cpr_12m": 100.0 * (1.0 - mean_bal[12] / _sched_factor(row, 12)),
            "fair_value": px * row["upb"],
        })
    return pd.DataFrame(out)


def _sched_factor(row, k):
    c, rem = row["note_rate"] / 1200.0, 360 - int(row["age"])
    return ((1 + c) ** rem - (1 + c) ** k) / ((1 + c) ** rem - 1)


def run_risk(tape, curve, rates, p, asof):
    """Parallel shocks to the 1-month and 10-year forwards, OAS held."""
    shocks = p["risk"]["shocks_bp"]
    res = {}
    for s in sorted(set(shocks) | {0}):
        v = value_portfolio(tape, curve, rates, p, asof, s)
        res[s] = v.groupby("product")["fair_value"].sum()
    df = pd.DataFrame(res).T
    df.index.name = "shock_bp"
    df["total"] = df.sum(axis=1)
    df["change"] = df["total"] - df.loc[0, "total"]
    df["pct_change"] = 100.0 * df["change"] / df.loc[0, "total"]
    b = p["risk"]["dv01_bump_bp"]
    dv01 = (df.loc[b, "total"] - df.loc[-b, "total"]) / (2.0 * b)
    return df, dv01


# --------------------------------------------------------------------------
# tracking
# --------------------------------------------------------------------------
def actual_smm(h):
    """Voluntary payoffs and curtailments over balance after scheduled principal."""
    base = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    return (h["paid_in_full"] + h["curtailment"]) / base


def run_tracking(folder, rates, p, months):
    h = pd.read_csv(os.path.join(folder, "speed_history.csv"))
    h["m"] = h["month"].map(month_index)
    rate = dict(zip(rates["m"], rates["par_rate_pct"]))
    h["actual_smm"] = actual_smm(h)
    model = np.zeros(len(h))
    for i, r in enumerate(h.itertuples()):
        orig = month_index(r.orig_month)
        cum = sum(max(r.note_rate - rate[k], 0.0) for k in range(orig + 1, r.m))
        model[i] = core_smm(r.note_rate, rate[r.m], r.m - orig, r.m % 12, cum,
                            p["prepay"][r.product])
    h["model_smm"] = model
    last = h["m"].max()
    h = h[h["m"] > last - months].copy()
    h["band"] = pd.cut(h["note_rate"], p["track_bands"], right=False).astype(str)
    h["w"] = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    h["a"], h["b"] = h["actual_smm"] * h["w"], h["model_smm"] * h["w"]
    g = h.groupby(["product", "band"])[["w", "a", "b"]].sum()
    g["actual_cpr"] = 100 * smm_to_cpr(g["a"] / g["w"])
    g["model_cpr"] = 100 * smm_to_cpr(g["b"] / g["w"])
    g["actual_over_model"] = g["a"] / g["b"]
    return g[["actual_cpr", "model_cpr", "actual_over_model"]].reset_index(), h


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["value", "risk", "track"])
    ap.add_argument("--params", required=True)
    ap.add_argument("--dir", default=".")
    ap.add_argument("--asof", default="2026-11-30")
    ap.add_argument("--out", default="out")
    ap.add_argument("--months", type=int, default=12)
    a = ap.parse_args()
    with open(a.params) as fh:
        p = json.load(fh)
    os.makedirs(a.out, exist_ok=True)
    tape, curve, rates = load_inputs(a.dir, a.asof)
    if a.mode == "value":
        v = value_portfolio(tape, curve, rates, p, a.asof)
        v.to_csv(os.path.join(a.out, "cohort_value.csv"), index=False)
        print(v.groupby("product")[["upb", "fair_value"]].sum())
        print(f"Fair value {v['fair_value'].sum():,.0f}")
    elif a.mode == "risk":
        df, dv01 = run_risk(tape, curve, rates, p, a.asof)
        df.to_csv(os.path.join(a.out, "risk.csv"))
        print(df.round(2).to_string())
        print(f"DV01 {dv01:,.0f}")
    else:
        g, _ = run_tracking(a.dir, rates, p, a.months)
        g.to_csv(os.path.join(a.out, "tracking.csv"), index=False)
        print(g.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
