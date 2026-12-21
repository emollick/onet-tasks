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

C. Nelson   2023-08-14   v2
"""
import argparse
import csv
import json
from datetime import date

BASE_F = 65.0


def hdd(temp_f):
    return max(0.0, BASE_F - temp_f)


def forecast(row, c):
    gas_day = date.fromisoformat(row["gas_day"])
    h = hdd(float(row["fcst_avg_temp_f"]))
    h_prior = hdd(float(row["fcst_prior_temp_f"]))
    wind = float(row["fcst_wind_mph"]) if h > 0 else 0.0   # wind only counts on heating days
    weekend = 1 if gas_day.weekday() >= 5 else 0           # Sat, Sun

    dth = (c["intercept"]
           + c["hdd65"] * h
           + c["hdd65_prior"] * h_prior
           + c["wind"] * wind
           + c["weekend"] * weekend)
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
            w.writerow([r["gas_day"], forecast(r, params["coefficients"]), params["version"]])


if __name__ == "__main__":
    main()
