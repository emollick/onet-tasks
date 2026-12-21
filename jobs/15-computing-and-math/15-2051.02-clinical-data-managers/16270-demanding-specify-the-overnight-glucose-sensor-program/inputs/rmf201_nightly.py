#!/usr/bin/env python3
# rmf201_nightly.py
# RMF-201 pilot (South Hill only, 12 people, Sep-Oct 2024). Norvane Halden 5 only.
# Reads the partner export and writes one row per person with overnight time below 70.
# Usage: python rmf201_nightly.py norvane_export_YYYYMMDD.csv starts.csv out.csv
# 2024-09-12  first version
# 2024-10-03  v2 drop fingersticks
# 2024-10-21  v3 append to out.csv so the sheet keeps its formatting; add events
import csv
import os
import sys

import pandas as pd

NIGHT_START = 23        # hour
NIGHT_END = 6
READINGS_PER_NIGHT = 84
NIGHTS = 14


def load(path):
    df = pd.read_csv(path)
    df = df[df["RecordType"] == "EGV"].copy()
    df["glucose"] = pd.to_numeric(df["GlucoseValue"], errors="coerce")
    df = df.dropna(subset=["glucose"])
    df = df.drop_duplicates(subset=["SubjectRef", "SystemTimeUTC", "glucose"])
    df["local"] = pd.to_datetime(df["SystemTimeUTC"]).dt.tz_convert("US/Pacific").dt.tz_localize(None)
    return df


def night_rows(df, first_bar):
    """Keep overnight readings and label each with the date the night began."""
    h = df["local"].dt.hour
    n = df[(h >= NIGHT_START) | (h < NIGHT_END)].copy()
    n["night"] = (n["local"] - pd.Timedelta(hours=NIGHT_END)).dt.normalize()
    first = pd.Timestamp(first_bar).normalize()
    last = first + pd.Timedelta(days=NIGHTS - 1)
    return n[(n["night"] >= first) & (n["night"] <= last)]


def count_events(n):
    """Three readings in a row under 54 starts one; three in a row at 70 or over ends it."""
    events = 0
    for _, g in n.sort_values("local").groupby("night"):
        low = high = 0
        inside = False
        for v in g["glucose"]:
            if not inside:
                low = low + 1 if v < 54 else 0
                if low == 3:
                    events += 1
                    inside = True
                    high = 0
            else:
                high = high + 1 if v >= 70 else 0
                if high == 3:
                    inside = False
                    low = 0
    return events


def main(export, starts, out):
    df = load(export)
    st = pd.read_csv(starts, dtype=str)      # SUBJID, FIRST_BAR
    rows = []
    for s in st.itertuples():
        n = night_rows(df[df["SubjectRef"] == s.SUBJID], s.FIRST_BAR)
        if n.empty:
            continue
        good = [k for k, g in n.groupby("night") if len(g) / READINGS_PER_NIGHT >= 0.70]
        n = n[n["night"].isin(good)]
        rows.append({
            "SUBJID": s.SUBJID,
            "NIGHTS": len(good),
            "TBR70": round(100 * (n["glucose"] < 70).mean(), 2),
            "MEAN": round(n["glucose"].mean(), 1),
            "EVENTS": count_events(n),
        })
    new = not os.path.exists(out)
    with open(out, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["SUBJID", "NIGHTS", "TBR70", "MEAN", "EVENTS"])
        if new:
            w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:4])
