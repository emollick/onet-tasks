#!/usr/bin/env python3
"""
Day-ahead firm sendout forecast - Town Creek Gas Company, Gas Supply

Called by the gas control nightly job at 10:30 am for the next gas days:

    python3 sendout_model.py --params model_params.json --in nightly_input.csv --out nightly_forecast.csv

Input columns (fixed by the nightly job):
    gas_day            YYYY-MM-DD, gas day starts 9:00 am Central
    fcst_avg_temp_f    forecast average temperature for the gas day, deg F
    fcst_wind_mph      forecast average wind for the gas day, mph
    fcst_prior_temp_f  average temperature for the gas day before, as known at run time

Output columns (the nomination sheet reads these by name):
    gas_day, forecast_dth, model_version

The gas control machine has plain Python 3.9, nothing extra installed, no network.

Everything else v3 needs is in the params file, and Gas Supply can edit it there:
    firm_meters      firm meters by month, "YYYY-MM"; replace budget with actual as billing posts it
    holidays         dates treated like a weekend day
    large_customers  steady loads outside the weather part: start date, Dth per day, shutdown dates

If a gas day is past the last month in firm_meters, the last month's count is used, a note goes
to stderr, and the forecast is still written.

C. Nelson   2023-08-14   v2
            2026-05      v3   meters, HDD squared, wind x HDD, holidays, large customers
"""
import argparse
import csv
import json
import sys
from datetime import date

BASE_F = 65.0


def hdd(temp_f):
    return max(0.0, BASE_F - temp_f)


def firm_meters(gas_day, table):
    """Firm meters for the month of the gas day; nearest month if outside the table."""
    month = gas_day.strftime("%Y-%m")
    if month in table:
        return table[month]
    first, last = min(table), max(table)
    use = last if month > last else first
    print("sendout_model: no firm_meters for %s, using %s" % (month, use), file=sys.stderr)
    return table[use]


def large_customer_dth(gas_day, cust):
    """Steady load of one large customer: zero before start and in a shutdown."""
    if gas_day < date.fromisoformat(cust["start"]):
        return 0.0
    for first, last in cust.get("shutdowns", []):
        if date.fromisoformat(first) <= gas_day <= date.fromisoformat(last):
            return 0.0
    dth = cust["weekend_dth"] if gas_day.weekday() >= 5 else cust["weekday_dth"]
    if cust.get("ramp_end") and gas_day <= date.fromisoformat(cust["ramp_end"]):
        dth *= cust["ramp_factor"]
    return dth


def forecast(row, params):
    c = params["coefficients"]
    gas_day = date.fromisoformat(row["gas_day"])
    h = hdd(float(row["fcst_avg_temp_f"]))
    h_prior = hdd(float(row["fcst_prior_temp_f"]))
    wind = float(row["fcst_wind_mph"]) if h > 0 else 0.0   # wind only counts on heating days
    day_off = 1 if gas_day.weekday() >= 5 or row["gas_day"] in params["holidays"] else 0

    per_1000_meters = (c["base"]
                       + c["hdd65"] * h
                       + c["hdd65_sq"] * h * h
                       + c["hdd65_prior"] * h_prior
                       + c["wind_hdd"] * wind * h
                       + c["day_off"] * day_off)
    dth = per_1000_meters * firm_meters(gas_day, params["firm_meters"]) / 1000.0
    for cust in params["large_customers"]:
        dth += large_customer_dth(gas_day, cust)
    return max(0, round(dth))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", required=True)
    ap.add_argument("--in", dest="infile", required=True)
    ap.add_argument("--out", dest="outfile", required=True)
    a = ap.parse_args()

    with open(a.params) as f:
        params = json.load(f)

    with open(a.infile, newline="") as f:
        rows = list(csv.DictReader(f))

    with open(a.outfile, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["gas_day", "forecast_dth", "model_version"])
        for r in rows:
            w.writerow([r["gas_day"], forecast(r, params), params["version"]])


if __name__ == "__main__":
    main()
