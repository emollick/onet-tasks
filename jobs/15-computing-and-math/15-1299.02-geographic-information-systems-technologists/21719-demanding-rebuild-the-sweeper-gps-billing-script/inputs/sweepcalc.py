#!/usr/bin/env python
# sweepcalc.py  -  curb miles swept from AVL, for the CRGID invoice
# J. Mills 9/2021
#
# usage:  python sweepcalc.py 2026-11 --avl avl_export_2026-11.csv --out sweeplog_2026-11.csv
#
# 10/2021  first cut, replaces the paper tally
#  2/2022  median curb added (contract amendment)
#  3/2022  BUF 60 -> 125. kept losing the E-W streets, everything lands off to
#          the north and I can't find why. GPS drift? N-S streets were mostly ok.
#  8/2022  MINPTS so we don't pick up side streets on a turn
#  1/2023  unit 07 has no separate gutter switches, just use DI1 for everybody
#  6/2024  moved to the dispatch PC (no Arc license there), took arcpy out, own projection
#
import argparse
import csv
import json
import math
from datetime import datetime

CENTERLINES = "centerlines_crgid.json"
INVENTORY = "curb_inventory_exB.csv"

BUF = 125.0        # ft
MINPTS = 3

# NAD83 State Plane Nevada East
A = 6378137.0
F = 1 / 298.257222101
K0 = 0.9999
LAT0 = math.radians(34.75)
LON0 = math.radians(-115.0 - 35.0 / 60.0)
FE = 200000.0
FN = 8000000.0
M_PER_FT = 0.3048


def mdist(p):
    e2 = F * (2 - F)
    return A * ((1 - e2 / 4 - 3 * e2 ** 2 / 64 - 5 * e2 ** 3 / 256) * p
                - (3 * e2 / 8 + 3 * e2 ** 2 / 32 + 45 * e2 ** 3 / 1024) * math.sin(2 * p)
                + (15 * e2 ** 2 / 256 + 45 * e2 ** 3 / 1024) * math.sin(4 * p)
                - (35 * e2 ** 3 / 3072) * math.sin(6 * p))


def to_stateplane(lat, lon):
    e2 = F * (2 - F)
    ep2 = e2 / (1 - e2)
    phi = math.radians(lat)
    lam = math.radians(lon)
    n = A / math.sqrt(1 - e2 * math.sin(phi) ** 2)
    t = math.tan(phi) ** 2
    c = ep2 * math.cos(phi) ** 2
    a = (lam - LON0) * math.cos(phi)
    x = K0 * n * (a + (1 - t + c) * a ** 3 / 6
                  + (5 - 18 * t + t * t + 72 * c - 58 * ep2) * a ** 5 / 120)
    y = K0 * (mdist(phi) - mdist(LAT0)
              + n * math.tan(phi) * (a * a / 2 + (5 - t + 9 * c + 4 * c * c) * a ** 4 / 24
                                     + (61 - 58 * t + t * t + 600 * c - 330 * ep2) * a ** 6 / 720))
    return (x + FE) / M_PER_FT, (y + FN) / M_PER_FT


def seg_dist(px, py, pts):
    best = 1e12
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        dx, dy = x2 - x1, y2 - y1
        t = ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)
        t = max(0.0, min(1.0, t))
        d = math.hypot(px - x1 - t * dx, py - y1 - t * dy)
        if d < best:
            best = d
    return best


def routes_for(d):
    # days as they show up in the file: Mon night comes in as Tue, Wed night as Thu
    wk = (d.day - 1) // 7 + 1
    r = []
    if d.weekday() == 1:
        r.append("A1")
        if wk in (2, 4):
            r.append("B2")
    if d.weekday() == 3:
        r.append("A2")
        if wk in (1, 3):
            r.append("B1")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("period", help="YYYY-MM")
    ap.add_argument("--avl", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    segs = {}
    for f in json.load(open(CENTERLINES))["features"]:
        segs[str(f["attributes"]["SEG_ID"])] = f["geometry"]["paths"][0]

    inv = list(csv.DictReader(open(INVENTORY)))
    byseg = {}
    for r in inv:
        byseg.setdefault(r["SEG_ID"], []).append(r)

    days = {}
    for p in csv.DictReader(open(args.avl)):
        if not p["fix_utc"].startswith(args.period):
            continue
        if p["di1"] != "1":
            continue
        days.setdefault(p["fix_utc"][:10], []).append(
            (p["unit"],) + to_stateplane(float(p["lat"]), float(p["lon"])))

    out = []
    for day in sorted(days):
        d = datetime.strptime(day, "%Y-%m-%d")
        rts = routes_for(d)
        if not rts:
            continue
        for sid, rows in byseg.items():
            if rows[0]["ROUTE"] not in rts:
                continue
            pts = segs[sid]
            x0 = min(p[0] for p in pts) - BUF
            x1 = max(p[0] for p in pts) + BUF
            y0 = min(p[1] for p in pts) - BUF
            y1 = max(p[1] for p in pts) + BUF
            n = 0
            unit = ""
            for u, x, y in days[day]:
                if x0 <= x <= x1 and y0 <= y <= y1 and seg_dist(x, y, pts) <= BUF:
                    n += 1
                    unit = u
            if n < MINPTS:
                continue
            length = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
            for r in rows:
                out.append([args.period, r["ROUTE"], sid, r["SIDE"], r["STREET"],
                            d.strftime("%m/%d/%Y"), unit, n, "%.3f" % (length / 5280.0)])

    out.sort(key=lambda r: (r[1], r[5], int(r[2]), r[3]))
    with open(args.out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["PERIOD", "ROUTE", "SEG_ID", "SIDE", "STREET", "SWEEP_DATE", "UNIT", "PINGS", "CURB_MI"])
        w.writerows(out)
    print("%d lines, %.3f curb miles" % (len(out), sum(float(r[8]) for r in out)))


if __name__ == "__main__":
    main()
