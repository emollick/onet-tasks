#!/usr/bin/env python3
"""
msr_val.py  --  Kinzie Home Mortgage Corporation, MSR Valuation
Monte Carlo OAS valuation of the owned servicing portfolio (C30 and G30).

Release 5.3   2026-12-11   Change request MCR-2026-014

Usage
    python msr_val_v5.3.py value --params params_v5.3.json --dir . --out out/
    python msr_val_v5.3.py risk  --params params_v5.3.json --dir . --out out/
    python msr_val_v5.3.py track --params params_v5.3.json --dir . --out out/ --months 12

value   fair value by cohort, written to cohort_value.csv
risk    parallel shock table at constant OAS, written to risk.csv;
        shocks and DV01 by product and note-rate band, written to risk_band.csv
track   model against actual speeds, written to tracking.csv

Two further modes reproduce the settings in the parameter file. They print and
write their results and never change the parameter file. They need scipy, and
calibrate needs openpyxl; value, risk and track need neither.

    python msr_val_v5.3.py fit       --params params_v5.3.json --dir . --out out/
    python msr_val_v5.3.py calibrate --params params_v5.3.json --dir . --out out/ \
                                     --marks Tallgrass_benchmark_marks_2026-11-30.xlsx

fit        prepayment parameters from speed_history.csv, written to fit.json
calibrate  OAS by product against the benchmark marks, written to
           calibration.csv and oas.json

A 5.2 parameter file runs unchanged and returns the 5.2 values: every 5.3
feature is off when its parameter is absent.

Change history
    4.0   2019-02   R. Osei     rewrite from the SAS model
    4.3   2020-06   R. Osei     burnout state (cum_itm) added, read from the warehouse tape
    5.0   2021-11   O. Tran     Monte Carlo rates replace the single forward path
    5.1   2022-09   O. Tran     delinquency cost split out from performing cost
    5.2   2023-08   O. Tran     turnover and S-curve refit, trailing 18 months to June 2023
    5.2   2025-04   J. Mitchell dials added to params file (no code release, config only)
    5.3   2026-12   MCR-2026-014
                    - lock-in term on turnover (lockin_max, lockin_scale)
                    - offered rate enters speeds with a lag (rate_lag_months)
                    - DV01 and shocks by product and note-rate band
                    - fit and calibrate modes added
                    - dials still supported for the 5.2 file, not used in the 5.3 file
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


def lagged_rate_paths(mtg, rates_hist, asof_m, lag):
    """
    Rate that drives prepayments in each projection month: the offered rate
    `lag` months earlier. Projection month 1 is asof_m + 1, so with a lag of two
    the first two months use offered rates already observed on the valuation
    date. A rate shock does not change those months.
    """
    if lag == 0:
        return mtg
    hist = dict(zip(rates_hist["m"], rates_hist["par_rate_pct"]))
    out = np.empty_like(mtg)
    out[:, lag:] = mtg[:, :-lag]
    for t in range(lag):
        out[:, t] = hist[asof_m + 1 + t - lag]
    return out


# --------------------------------------------------------------------------
# prepayments
# --------------------------------------------------------------------------
def turnover_smm(age, cal_month, pp):
    base = cpr_to_smm(pp["turnover_cpr"])
    ramp = np.minimum(age / pp["turnover_ramp_months"], 1.0)
    seas = np.asarray(pp["seasonality"])[cal_month]
    return base * ramp * seas


def lockin_factor(incentive, pp):
    """
    Share of turnover that remains when the note rate is below the market rate.
    1 at or above the market, falling towards 1 - lockin_max as the gap widens.
    """
    k = pp.get("lockin_max", 0.0)
    if k == 0.0:
        return 1.0
    gap = np.maximum(-incentive, 0.0)
    return 1.0 - k * (1.0 - np.exp(-gap / pp["lockin_scale"]))


def refi_smm(incentive, age, cum_itm, pp):
    """incentive and cum_itm in percentage points."""
    s = 1.0 / (1.0 + np.exp(-(incentive - pp["refi_mid"]) / pp["refi_width"]))
    burn = pp["burn_floor"] + (1.0 - pp["burn_floor"]) * np.exp(-pp["burn_rate"] * cum_itm)
    ramp = np.minimum(age / pp["refi_ramp_months"], 1.0)
    return cpr_to_smm(pp["refi_max_cpr"] * s * burn * ramp)


def core_smm(note, mtg_rate, age, cal_month, cum_itm, pp):
    """
    Single-month mortality for one product. Arrays broadcast.
    mtg_rate is the rate after any lag.
    """
    incentive = note - mtg_rate
    t = turnover_smm(age, cal_month, pp) * lockin_factor(incentive, pp)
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
def cohort_cashflows(row, asof_m, short, mtg, drive, p):
    """
    Net servicing cash flow per $1 of current UPB, paths x months.
    mtg is the offered rate each month and builds cum_itm; drive is the lagged
    rate that sets the month's speed.
    """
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
        smm = core_smm(note, drive[:, t], age0 + t + 1, cal, cum, pp) * mult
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
    drive = lagged_rate_paths(mtg, rates, asof_m, p.get("rate_lag_months", 0))
    out = []
    for _, row in tape.iterrows():
        flows, surv = cohort_cashflows(row, asof_m, short, mtg, drive, p)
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


def note_band(note, p):
    """Note-rate band of the tracking report."""
    return pd.cut(note, p["track_bands"], right=False).astype(str)


def run_risk(tape, curve, rates, p, asof):
    """
    Parallel shocks to the 1-month and 10-year forwards, OAS held.
    Returns the shock table, total DV01, and the same by product and band.
    """
    shocks = p["risk"]["shocks_bp"]
    b = p["risk"]["dv01_bump_bp"]
    res, band = {}, {}
    for s in sorted(set(shocks) | {0, b, -b}):
        v = value_portfolio(tape, curve, rates, p, asof, s)
        res[s] = v.groupby("product")["fair_value"].sum()
        v["band"] = note_band(v["note_rate"], p)
        band[s] = v.groupby(["product", "band"])["fair_value"].sum()
    df = pd.DataFrame(res).T
    df.index.name = "shock_bp"
    df["total"] = df.sum(axis=1)
    df["change"] = df["total"] - df.loc[0, "total"]
    df["pct_change"] = 100.0 * df["change"] / df.loc[0, "total"]
    dv01 = (df.loc[b, "total"] - df.loc[-b, "total"]) / (2.0 * b)
    bd = pd.DataFrame(band)
    bd.insert(0, "dv01", (bd[b] - bd[-b]) / (2.0 * b))
    bd.columns = ["dv01"] + [f"fv_{s:+d}" if s else "fv_0" for s in band]
    return df, dv01, bd.reset_index()


# --------------------------------------------------------------------------
# tracking
# --------------------------------------------------------------------------
def actual_smm(h):
    """Voluntary payoffs and curtailments over balance after scheduled principal."""
    base = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    return (h["paid_in_full"] + h["curtailment"]) / base


def load_history(folder, rates, lag):
    """Speed history with the state the prepayment function needs."""
    h = pd.read_csv(os.path.join(folder, "speed_history.csv"))
    h["m"] = h["month"].map(month_index)
    h["orig"] = h["orig_month"].map(month_index)
    h["age"] = h["m"] - h["orig"]
    rate = dict(zip(rates["m"], rates["par_rate_pct"]))
    h["drive_rate"] = [rate[m - lag] for m in h["m"]]
    h["cum_itm"] = [sum(max(n - rate[k], 0.0) for k in range(o + 1, m))
                    for n, o, m in zip(h["note_rate"], h["orig"], h["m"])]
    h["actual_smm"] = actual_smm(h)
    h["w"] = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    return h


def history_smm(h, pp):
    """Fitted SMM for history rows of one product."""
    return core_smm(h["note_rate"].to_numpy(), h["drive_rate"].to_numpy(),
                    h["age"].to_numpy(), h["m"].to_numpy() % 12,
                    h["cum_itm"].to_numpy(), pp)


def run_tracking(folder, rates, p, months):
    h = load_history(folder, rates, p.get("rate_lag_months", 0))
    h["model_smm"] = 0.0
    for product, g in h.groupby("product"):
        h.loc[g.index, "model_smm"] = history_smm(g, p["prepay"][product])
    last = h["m"].max()
    h = h[h["m"] > last - months].copy()
    h["band"] = note_band(h["note_rate"], p)
    h["a"], h["b"] = h["actual_smm"] * h["w"], h["model_smm"] * h["w"]
    g = h.groupby(["product", "band"])[["w", "a", "b"]].sum()
    g["actual_cpr"] = 100 * smm_to_cpr(g["a"] / g["w"])
    g["model_cpr"] = 100 * smm_to_cpr(g["b"] / g["w"])
    g["actual_over_model"] = g["a"] / g["b"]
    return g[["actual_cpr", "model_cpr", "actual_over_model"]].reset_index(), h


# --------------------------------------------------------------------------
# estimation and calibration (developer modes)
# --------------------------------------------------------------------------
FIT_NAMES = ["turnover_cpr", "lockin_max", "lockin_scale", "refi_max_cpr",
             "refi_mid", "refi_width", "burn_floor", "burn_rate"]
FIT_START = [0.08, 0.5, 1.0, 0.4, 0.6, 0.3, 0.4, 0.02]
FIT_LOW = [0.01, 0.0, 0.05, 0.02, -1.0, 0.02, 0.0, 0.0]
FIT_HIGH = [0.30, 1.0, 10.0, 0.95, 3.0, 1.5, 1.0, 0.5]
FIT_SCALE = [0.01, 0.1, 0.3, 0.05, 0.1, 0.05, 0.1, 0.005]


def fit_prepay(h, pp):
    """
    Balance-weighted least squares of actual on fitted SMM for one product.
    Seasonality and both ramps are held at the values in pp.
    Returns the fitted parameters and the weighted root mean square error of SMM.
    """
    from scipy.optimize import least_squares
    w = np.sqrt(h["w"].to_numpy() / h["w"].mean())
    act = h["actual_smm"].to_numpy()

    def resid(x):
        return 1e3 * w * (act - history_smm(h, {**pp, **dict(zip(FIT_NAMES, x))}))

    sol = least_squares(resid, FIT_START, bounds=(FIT_LOW, FIT_HIGH), x_scale=FIT_SCALE)
    return dict(zip(FIT_NAMES, map(float, sol.x))), float(np.sqrt(np.mean(sol.fun ** 2)) / 1e3)


def run_fit(folder, rates, p):
    f = p["fit"]
    h = load_history(folder, rates, p.get("rate_lag_months", 0))
    h = h[(h["m"] >= month_index(f["window_start"])) & (h["m"] <= month_index(f["window_end"]))]
    out = {}
    for product, g in h.groupby("product"):
        x, rmse = fit_prepay(g, p["prepay"][product])
        deep = int((g["note_rate"] - g["drive_rate"] > 0.5).sum())
        out[product] = {**x, "rmse_smm": rmse, "cohort_months": len(g),
                        "cohort_months_incentive_over_0.50": deep}
    return out


def run_calibrate(tape, curve, rates, p, asof, marks_file):
    """
    OAS by product, whole basis points, at which the UPB-weighted modeled value
    of the benchmark cohorts equals the UPB-weighted mid (documentation, 6).
    """
    from scipy.optimize import brentq
    marks = pd.read_excel(marks_file, sheet_name="Marks", header=4).dropna(subset=["Mid"])
    marks = marks.set_index("Cohort")
    b = tape[tape["cohort_id"].isin(marks.index)]
    if len(b) != len(marks):
        raise ValueError("benchmark cohort missing from the tape")
    short, ten = simulate_rates(curve, p)
    mtg = mortgage_rate_paths(ten, rates, curve)
    asof_m = month_index(asof)
    drive = lagged_rate_paths(mtg, rates, asof_m, p.get("rate_lag_months", 0))
    oas, rows = {}, []
    for product, g in b.groupby("product"):
        flows = [cohort_cashflows(r, asof_m, short, mtg, drive, p)[0] for _, r in g.iterrows()]
        upb = g["upb"].to_numpy()
        mid = marks.loc[g["cohort_id"], "Mid"].to_numpy()

        def price(o):
            return 100.0 * np.array([present_value(x, short, o) for x in flows])

        exact = brentq(lambda o: ((price(o) - mid) * upb).sum(), -500.0, 5000.0)
        oas[product] = {"exact_bp": float(exact), "set_bp": int(round(exact))}
        for cid, u, m, v in zip(g["cohort_id"], upb, mid, price(oas[product]["set_bp"])):
            k = marks.loc[cid]
            rows.append({"cohort_id": cid, "product": product, "note_rate": k["Note rate %"],
                         "upb": u, "low": k["Low"], "mid": m, "high": k["High"],
                         "model": v, "model_less_mid": v - m,
                         "in_range": bool(k["Low"] <= v <= k["High"])})
    return oas, pd.DataFrame(rows)


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["value", "risk", "track", "fit", "calibrate"])
    ap.add_argument("--params", required=True)
    ap.add_argument("--dir", default=".")
    ap.add_argument("--asof", default="2026-11-30")
    ap.add_argument("--out", default="out")
    ap.add_argument("--months", type=int, default=12)
    ap.add_argument("--marks", help="benchmark marks workbook, for calibrate")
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
        df, dv01, bd = run_risk(tape, curve, rates, p, a.asof)
        df.to_csv(os.path.join(a.out, "risk.csv"))
        bd.to_csv(os.path.join(a.out, "risk_band.csv"), index=False)
        print(df.round(2).to_string())
        print(f"DV01 {dv01:,.0f}")
        print(bd[["product", "band", "fv_0", "dv01"]].round(0).to_string(index=False))
    elif a.mode == "fit":
        out = run_fit(a.dir, rates, p)
        with open(os.path.join(a.out, "fit.json"), "w") as fh:
            json.dump(out, fh, indent=2)
        print(json.dumps(out, indent=2))
    elif a.mode == "calibrate":
        if not a.marks:
            ap.error("calibrate needs --marks")
        oas, t = run_calibrate(tape, curve, rates, p, a.asof, a.marks)
        t.to_csv(os.path.join(a.out, "calibration.csv"), index=False)
        with open(os.path.join(a.out, "oas.json"), "w") as fh:
            json.dump(oas, fh, indent=2)
        print(t.round(4).to_string(index=False))
        print(json.dumps(oas, indent=2))
    else:
        g, _ = run_tracking(a.dir, rates, p, a.months)
        g.to_csv(os.path.join(a.out, "tracking.csv"), index=False)
        print(g.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
