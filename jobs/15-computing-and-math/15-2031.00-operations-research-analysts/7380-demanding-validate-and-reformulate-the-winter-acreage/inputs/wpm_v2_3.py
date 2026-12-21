#!/usr/bin/env python3
"""
WPM - Winter Production Model, v2.3
Fall Creek AgriSciences, Supply Analytics

Sets contracted acres by hybrid for the South American counter-season
multiplication. Run once a year in November, after the North American harvest
count and the November field forecast are in.

usage:  python wpm_v2_3.py [config.json] [output.xlsx]

Change log
  v2.0  2022-10-18  A. Gilbert   rewrite of the old spreadsheet; newsvendor target by hybrid
  v2.1  2023-10-30  A. Gilbert   forecast adjustment re-estimated each year from shipments
  v2.2  2024-11-04  A. Gilbert   acreage limit moved to config; round to whole 80-ac blocks
  v2.3  2025-11-03  A. Gilbert   season simulation for Finance (mean and P10)
"""
import json
import sys

import numpy as np
import pandas as pd
from scipy.stats import norm


def load(cfg):
    sales = pd.read_csv(cfg["files"]["sales_history"])
    fields = pd.read_csv(cfg["files"]["field_records"])
    hyb = pd.read_excel(cfg["files"]["hybrid_inputs"], sheet_name="Hybrids", header=3)
    hyb = hyb.dropna(subset=["nov_forecast_units"]).reset_index(drop=True)
    return sales, fields, hyb


def demand_parameters(sales, cfg):
    """Forecast adjustment and demand CV (spec 4.2, 4.3)."""
    ratio = sales["net_shipped_units"] / sales["nov_forecast_units"]
    recent = sales["sales_year"] > cfg["sales_year"] - 1 - cfg["adj_window_years"]
    adj = ratio[recent].mean()
    cv = ratio.std(ddof=1)
    return adj, cv


def winter_yield(fields):
    """Units per acre (spec 4.4)."""
    ok = fields[fields["harvested_acres"] > 0]
    y = ok["units_received"] / ok["harvested_acres"]
    return y.mean(), y.std(ddof=1) / y.mean()


def plan(hyb, adj, cv, ybar, cfg):
    e = cfg["economics"]
    out = hyb[["hybrid", "nov_forecast_units", "na_units"]].copy()
    unit_cost = e["grower_rate_per_contracted_acre"] / ybar + e["variable_cost_per_unit"]
    carry = e["carryover_fraction"] * hyb["std_cost_usd"]
    price = hyb["net_price_usd"]

    cu = price - unit_cost                    # margin lost when short
    co = unit_cost - carry                    # cost of a unit left over
    crit = cu / (cu + co)

    mu = adj * hyb["nov_forecast_units"]
    sigma = cv * hyb["nov_forecast_units"]
    target = mu + norm.ppf(crit) * sigma
    acres = ((target - hyb["na_units"]).clip(lower=0)) / ybar

    out["critical_ratio"] = crit
    out["target_supply_units"] = target
    out["acres_required"] = acres

    cap = cfg["acreage"]["contracted_limit_acres"]
    blk = cfg["acreage"]["block_acres"]
    factor = min(1.0, cap / acres.sum())      # share the limit out evenly
    out["blocks"] = (acres * factor / blk).round().astype(int)
    out["acres_planned"] = out["blocks"] * blk
    return out, factor


def simulate(hyb, acres, adj, cv, ybar, cfg):
    """Season contribution, spec eq. (6)."""
    e = cfg["economics"]
    rng = np.random.default_rng(cfg["simulation"]["seed"])
    n = cfg["simulation"]["draws"]
    f = hyb["nov_forecast_units"].to_numpy(float)
    demand = np.maximum(0, f * (adj + cv * rng.standard_normal((n, len(f)))))
    units = ybar * np.asarray(acres, float)
    avail = hyb["na_units"].to_numpy(float) + units
    sold = np.minimum(demand, avail)
    carry = e["carryover_fraction"] * hyb["std_cost_usd"].to_numpy(float)
    contrib = (hyb["net_price_usd"].to_numpy(float) * sold
               + carry * (avail - sold)
               - e["variable_cost_per_unit"] * units
               - e["grower_rate_per_contracted_acre"] * np.asarray(acres, float)).sum(axis=1)
    return contrib.mean(), np.quantile(contrib, 0.10)


def main():
    cfg_file = sys.argv[1] if len(sys.argv) > 1 else "wpm_config_SY2027.json"
    out_file = sys.argv[2] if len(sys.argv) > 2 else "wpm_run.xlsx"
    with open(cfg_file) as fh:
        cfg = json.load(fh)
    sales, fields, hyb = load(cfg)
    adj, cv = demand_parameters(sales, cfg)
    ybar, cvy = winter_yield(fields)
    out, factor = plan(hyb, adj, cv, ybar, cfg)
    mean, p10 = simulate(hyb, out["acres_planned"], adj, cv, ybar, cfg)
    base, _ = simulate(hyb, np.zeros(len(hyb)), adj, cv, ybar, cfg)

    summary = pd.DataFrame([
        ("Sales year", cfg["sales_year"]),
        ("Forecast adjustment", round(adj, 4)),
        ("Demand CV", round(cv, 4)),
        ("Winter yield, units/ac", round(ybar, 2)),
        ("Field yield CV", round(cvy, 4)),
        ("Acres required", round(out["acres_required"].sum(), 1)),
        ("Contracted limit, ac", cfg["acreage"]["contracted_limit_acres"]),
        ("Limit factor", round(factor, 4)),
        ("Acres planned", int(out["acres_planned"].sum())),
        ("Season contribution, mean, USD", round(mean)),
        ("Season contribution, P10, USD", round(p10)),
        ("Season contribution with no winter acres, mean, USD", round(base)),
    ], columns=["Item", "Value"])
    with pd.ExcelWriter(out_file) as xw:
        summary.to_excel(xw, sheet_name="Summary", index=False)
        out.round(4).to_excel(xw, sheet_name="Plan", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
