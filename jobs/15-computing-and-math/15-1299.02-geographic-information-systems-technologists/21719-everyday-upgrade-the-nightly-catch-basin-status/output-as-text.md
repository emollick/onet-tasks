# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## basin\_status.ini

[Open the file](output/basin_status.ini) · INI file, 1 KB

```
; basin_status.ini - settings for the nightly catch basin status run
; paths are relative to the folder the job starts in (D:\jobs\basin_status on GISAPP02)

[paths]
basins     = catch_basins.csv
products   = products.csv
; one file per line, indented. .csv = handheld export, .geojson = Field Maps export
treatments =
    treatments_handheld_2026.csv
    fieldmaps_ward10_2026-09.geojson
out_dir    = out

[match]
; feet. 40 since 4/29/2024
tolerance_ft = 40
; metres. Field Maps points with a worse esrignss_h_rms are not matched by location
max_hrms_m = 5

[status]
; DUE when this many days or fewer are left
due_window_days = 7
```

## basin\_status.py

[Open the file](output/basin_status.py) · Python code, 13 KB

```
#!/usr/bin/env python
# ---------------------------------------------------------------------------
# basin_status.py
# Calumet Vector Control, Inc. - GIS & Data Systems
#
# Nightly catch basin larvicide status.
#   - reads the catch basin inventory, the product table and the
#     season-to-date treatment files (handheld .csv, Field Maps .geojson)
#   - assigns each record to an active basin: by the basin_id tapped in
#     Field Maps if there is one, otherwise by nearest location
#   - writes one row per active basin: last treatment, next due, status,
#     last visit
#   - writes every record it could not use to unmatched_YYYYMMDD.csv
#
# Runs on GISAPP02 from Task Scheduler at 02:15:
#   python basin_status.py --config basin_status.ini
# Rerun for an earlier date:
#   python basin_status.py --config basin_status.ini --asof 2026-07-14
#
# All coordinates are NAD83 State Plane Illinois East, US survey feet
# (EPSG:3435). The handhelds are set up to log in this system. Field Maps
# exports longitude/latitude, which is projected to it on reading.
#
# The Ops dashboard reads basin_status_YYYYMMDD.csv BY COLUMN POSITION.
# Do not insert, drop or reorder columns. New columns go at the end.
#
# Change log
#   1.0  2021-04-12  YR  first version, replaces the Access query
#   1.1  2021-06-02  YR  skip treatments dated after the as-of date
#   2.0  2022-04-20  YR  settings moved to basin_status.ini
#   2.1  2022-07-11  YR  ALTXR = 150 days
#   2.2  2023-05-08  YR  N_TREAT column added (end of row)
#   2.3  2024-04-29  YR  tolerance 50 -> 40 ft, too many wrong-corner hits
#   3.0  2026-12-14  AB  CR-2026-11:
#                        1. reads Field Maps GeoJSON as well as handheld CSV;
#                           treatments in the ini takes several files
#                        2. intervals come from products.csv, not the code
#                        3. matches to active basins (STATUS A) only
#                        4. NEXT_DUE is the longest cover of any treatment,
#                           not the cover of the last one
#                        5. same basin, product and date counts once in
#                           N_TREAT (tablets resend records)
#                        6. D, O and B visits are not treatments; LAST_VISIT
#                           and LAST_RESULT columns added (end of row)
#                        7. unmatched_YYYYMMDD.csv lists unused records
#                        8. KD-tree search instead of every point against
#                           every basin. 8 s for 84,000 made-up basins and
#                           250,000 records (one 2.1 GHz server core)
#                        New ini settings: products, max_hrms_m
# ---------------------------------------------------------------------------
import argparse
import configparser
import csv
import datetime
import json
import logging
import os
import sys
import time

import numpy as np
import pandas as pd
from pyproj import Transformer
from scipy.spatial import cKDTree

VERSION = "3.0"

OUT_COLS = ["BASIN_ID", "WARD", "ROUTE", "LOCATION", "LAST_TREAT", "PRODUCT",
            "DAYS_SINCE", "NEXT_DUE", "STATUS", "N_TREAT",
            "LAST_VISIT", "LAST_RESULT"]

UNMATCHED_COLS = ["SOURCE", "REC_ID", "VISIT_DATE", "ACTION", "PROD",
                  "X_FT", "Y_FT", "REASON", "NEAREST_ID", "NEAREST_FT"]

log = logging.getLogger("basin_status")


def parse_args():
    p = argparse.ArgumentParser(description="Nightly catch basin status")
    p.add_argument("--config", default="basin_status.ini")
    p.add_argument("--asof", help="YYYY-MM-DD, default is yesterday")
    return p.parse_args()


def setup_log(path):
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    for h in (logging.FileHandler(path), logging.StreamHandler()):
        h.setFormatter(fmt)
        log.addHandler(h)


def read_basins(path):
    """Catch basin inventory, exported weekly from the enterprise gdb."""
    basins = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            r["X"] = float(r["X"])
            r["Y"] = float(r["Y"])
            basins.append(r)
    return basins


def read_products(path):
    """Days of control by product code."""
    with open(path, newline="") as f:
        return {r["PROD_CODE"]: int(r["INTERVAL_DAYS"])
                for r in csv.DictReader(f)}


# Both readers below return the same kind of record, so the rest of the
# script does not care where it came from:
#   source   input file name
#   rec      REC_ID or globalid
#   time     local date and time (handheld has no time of day, so 00:00)
#   action   T, D, O or B
#   prod     product code as received
#   x, y     EPSG:3435, None if there was no GPS fix
#   basin_id basin tapped on the map, None if there was none
#   hrms     horizontal accuracy in metres, None if not known

def read_handheld(path, asof):
    """Handheld export. One row per basin treated, TREAT_DATE is m/d/yyyy."""
    out = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            m, d, y = r["TREAT_DATE"].split("/")
            when = datetime.datetime(int(y), int(m), int(d))
            if when.date() > asof:
                continue
            px, py = float(r["X"]), float(r["Y"])
            if px == 0 and py == 0:     # the handheld had no fix
                px = py = None
            out.append({"source": os.path.basename(path), "rec": r["REC_ID"],
                        "time": when, "action": "T", "prod": r["PROD"],
                        "x": px, "y": py, "basin_id": None, "hrms": None})
    return out


def read_fieldmaps(path, asof):
    """Field Maps GeoJSON export. One point feature per visit."""
    with open(path, encoding="utf-8") as f:
        features = json.load(f)["features"]

    # treat_dt is epoch milliseconds in UTC. Use pandas for the time zone:
    # plain Python has no time zone table on Windows.
    times = pd.to_datetime([ft["properties"]["treat_dt"] for ft in features],
                           unit="ms", utc=True)
    times = times.tz_convert("America/Chicago").tz_localize(None)

    out = []
    fixes = []      # the records that have a location
    for ft, when in zip(features, times.to_pydatetime()):
        if when.date() > asof:
            continue
        p = ft["properties"]
        t = {"source": os.path.basename(path), "rec": p["globalid"],
             "time": when, "action": p["action_cd"], "prod": p["prod_code"],
             "x": None, "y": None, "basin_id": p["basin_id"],
             "hrms": p["esrignss_h_rms"]}
        if ft["geometry"]:
            t["x"], t["y"] = ft["geometry"]["coordinates"][:2]
            fixes.append(t)
        out.append(t)

    # From EPSG:4269 (NAD83), not 4326: our standard treats WGS84 and NAD83
    # as the same datum, and this way pyproj cannot apply a datum shift.
    if fixes:
        to_ft = Transformer.from_crs("EPSG:4269", "EPSG:3435", always_xy=True)
        xs, ys = to_ft.transform([t["x"] for t in fixes],
                                 [t["y"] for t in fixes])
        for t, px, py in zip(fixes, xs, ys):
            t["x"], t["y"] = float(px), float(py)
    return out


def read_treatments(path, asof):
    """Read one treatment file. The extension tells the two kinds apart."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".csv":
        return read_handheld(path, asof)
    if ext in (".geojson", ".json"):
        return read_fieldmaps(path, asof)
    sys.exit("treatment file is neither .csv nor .geojson: " + path)


def find_nearest(treats, basins):
    """Add the nearest basin and its distance in feet to each record."""
    for t in treats:
        t["near_id"] = t["near_ft"] = None
    fixes = [t for t in treats if t["x"] is not None]
    if not fixes:
        return
    tree = cKDTree(np.array([(b["X"], b["Y"]) for b in basins]))
    dist, idx = tree.query(np.array([(t["x"], t["y"]) for t in fixes]))
    for t, d, i in zip(fixes, dist, idx):
        t["near_id"] = basins[i]["BASIN_ID"]
        t["near_ft"] = float(d)


def assign_basin(t, active_ids, interval, tol, max_hrms):
    """Return (BASIN_ID, None), or (None, reason) if t cannot be used.

    The order of the tests is the order of the reasons in CR-2026-11,
    Appendix B. Do not rearrange them.
    """
    if t["action"] == "T" and t["prod"] not in interval:
        return None, "BAD_PROD"
    if t["basin_id"] in active_ids:
        return t["basin_id"], None      # whatever the distance
    if t["x"] is None:
        return None, "NO_GPS"
    if t["hrms"] is not None and t["hrms"] > max_hrms:
        return None, "LOW_ACC"
    if t["near_ft"] > tol:
        return None, "NO_BASIN"
    return t["near_id"], None


def write_unmatched(path, unmatched):
    rows = []
    for t, reason in unmatched:
        row = [t["source"], t["rec"], t["time"].date().isoformat(),
               t["action"], t["prod"]]
        if t["x"] is None:
            row += ["", "", reason, "", ""]
        else:
            row += ["%.2f" % t["x"], "%.2f" % t["y"], reason,
                    t["near_id"], "%.1f" % t["near_ft"]]
        rows.append(row)
    rows.sort(key=lambda r: (r[0], r[2], r[1]))
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(UNMATCHED_COLS)
        w.writerows(rows)


def main():
    args = parse_args()
    cfg = configparser.ConfigParser()
    if not cfg.read(args.config):
        sys.exit("config not found: " + args.config)
    out_dir = cfg.get("paths", "out_dir")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    setup_log(os.path.join(out_dir, "basin_status.log"))

    if args.asof:
        asof = datetime.datetime.strptime(args.asof, "%Y-%m-%d").date()
    else:
        asof = datetime.date.today() - datetime.timedelta(days=1)
    tol = cfg.getfloat("match", "tolerance_ft")
    max_hrms = cfg.getfloat("match", "max_hrms_m")
    window = cfg.getint("status", "due_window_days")

    t0 = time.time()
    log.info("basin_status %s  as of %s", VERSION, asof)
    basins = read_basins(cfg.get("paths", "basins"))
    # retired (R) and sealed (S) basins are never matched or reported
    active = [b for b in basins if b["STATUS"] == "A"]
    active_ids = {b["BASIN_ID"] for b in active}
    interval = read_products(cfg.get("paths", "products"))
    treats = []
    for line in cfg.get("paths", "treatments").splitlines():
        path = line.strip()
        if path:
            recs = read_treatments(path, asof)
            log.info("%s: %d records", path, len(recs))
            treats += recs
    log.info("%d basins (%d active), %d records", len(basins), len(active),
             len(treats))

    find_nearest(treats, active)

    last = {}       # BASIN_ID -> latest treatment
    due_on = {}     # BASIN_ID -> latest date covered by any treatment
    counted = {}    # BASIN_ID -> set of (product, date), so resends count once
    visit = {}      # BASIN_ID -> latest visit of any kind
    unmatched = []  # (record, reason)
    reasons = {}
    for t in treats:
        bid, reason = assign_basin(t, active_ids, interval, tol, max_hrms)
        if reason:
            unmatched.append((t, reason))
            reasons[reason] = reasons.get(reason, 0) + 1
            continue
        # >= : on an exact tie the later record in the input wins
        if bid not in visit or t["time"] >= visit[bid]["time"]:
            visit[bid] = t
        if t["action"] != "T":
            continue
        day = t["time"].date()
        counted.setdefault(bid, set()).add((t["prod"], day))
        if bid not in last or t["time"] >= last[bid]["time"]:
            last[bid] = t
        due = day + datetime.timedelta(days=interval[t["prod"]])
        if bid not in due_on or due > due_on[bid]:
            due_on[bid] = due
    log.info("%d records not used  %s", len(unmatched),
             "  ".join("%s=%d" % kv for kv in sorted(reasons.items())))

    rows = []
    tally = {}
    for b in active:
        bid = b["BASIN_ID"]
        row = [bid, b["WARD"], b["ROUTE"], b["LOCATION"]]
        if bid in last:
            t = last[bid]
            day = t["time"].date()
            days = (asof - day).days
            due = due_on[bid]
            left = (due - asof).days
            if left < 0:
                status = "OVERDUE"
            elif left <= window:
                status = "DUE"
            else:
                status = "CURRENT"
            row += [day.isoformat(), t["prod"], days, due.isoformat(),
                    status, len(counted[bid])]
        else:
            status = "NEVER"
            row += ["", "", "", "", status, 0]
        if bid in visit:
            row += [visit[bid]["time"].date().isoformat(),
                    visit[bid]["action"]]
        else:
            row += ["", ""]
        tally[status] = tally.get(status, 0) + 1
        rows.append(row)
    rows.sort(key=lambda r: (r[2], r[0]))

    out = os.path.join(out_dir, "basin_status_%s.csv" % asof.strftime("%Y%m%d"))
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(OUT_COLS)
        w.writerows(rows)
    log.info("wrote %s, %d rows  %s", out, len(rows),
             "  ".join("%s=%d" % kv for kv in sorted(tally.items())))

    out = os.path.join(out_dir, "unmatched_%s.csv" % asof.strftime("%Y%m%d"))
    write_unmatched(out, unmatched)
    log.info("wrote %s, %d rows", out, len(unmatched))
    log.info("done in %.1f s", time.time() - t0)


if __name__ == "__main__":
    main()
```

## catch\_basins.csv

[Open the file](output/catch_basins.csv) · CSV table, 219 KB

| BASIN\_ID | X | Y | WARD | ROUTE | LOCATION | STRUCT\_TYPE | STATUS | INSTALL\_YR | UPD\_DATE |
|---|---|---|---|---|---|---|---|---|---|
| CB-103203 | 1190872.71 | 1847757.93 | 8 | R801 | NW COR E 87TH ST &amp; S JEFFERY AVE | CB-T | A |   | 2025-09-22 |
| CB-103204 | 1190916.71 | 1847716.44 | 8 | R801 | SE COR E 87TH ST &amp; S JEFFERY AVE | CB | A | 1959 | 2025-04-21 |
| CB-103207 | 1190870.12 | 1847713.60 | 8 | R801 | SW COR E 87TH ST &amp; S JEFFERY AVE | CB | A | 1968 | 2024-07-03 |
| CB-103208 | 1190904.09 | 1847259.74 | 8 | R801 | S JEFFERY AVE 476 FT S OF E 87TH ST E SIDE | CB | A |   | 2025-01-27 |
| CB-103209 | 1190876.81 | 1847260.74 | 8 | R801 | S JEFFERY AVE 476 FT S OF E 87TH ST W SIDE | CB | A | 1965 | 2025-11-26 |
| CB-103210 | 1191249.88 | 1847754.50 | 8 | R801 | NE COR E 87TH ST &amp; S CHAPPEL AVE | CB | R | 2007 | 2025-04-09 |
| CB-103211 | 1191199.34 | 1847755.91 | 8 | R801 | NW COR E 87TH ST &amp; S CHAPPEL AVE | CB | A |   | 2025-11-12 |
| CB-103214 | 1191249.15 | 1847713.89 | 8 | R801 | SE COR E 87TH ST &amp; S CHAPPEL AVE | CB | A |   | 2024-07-28 |
| CB-103215 | 1191199.11 | 1847711.33 | 8 | R801 | SW COR E 87TH ST &amp; S CHAPPEL AVE | CB | A |   | 2025-06-06 |
| CB-103216 | 1191206.77 | 1847527.89 | 8 | R801 | S CHAPPEL AVE 206 FT S OF E 87TH ST W SIDE | CB | A | 1960 | 2026-01-26 |
| CB-103217 | 1191238.33 | 1847525.25 | 8 | R801 | S CHAPPEL AVE 206 FT S OF E 87TH ST E SIDE | CB | A |   | 2025-06-23 |
| CB-103220 | 1191578.41 | 1847751.98 | 8 | R801 | NE COR E 87TH ST &amp; S CLYDE AVE | CB-T | A |   | 2024-08-29 |
| CB-103223 | 1191530.89 | 1847755.79 | 8 | R801 | NW COR E 87TH ST &amp; S CLYDE AVE | INL | A |   | 2025-01-11 |
| CB-103226 | 1191579.18 | 1847710.43 | 8 | R801 | SE COR E 87TH ST &amp; S CLYDE AVE | CB | A |   | 2024-05-03 |
| CB-103227 | 1191908.40 | 1847752.78 | 8 | R801 | NE COR E 87TH ST &amp; S MERRILL AVE | CB | A |   | 2024-05-15 |
| CB-103228 | 1191860.62 | 1847751.47 | 8 | R801 | NW COR E 87TH ST &amp; S MERRILL AVE | CB | A |   | 2024-05-21 |
| CB-103229 | 1191906.00 | 1847706.39 | 8 | R801 | SE COR E 87TH ST &amp; S MERRILL AVE | CB | A |   | 2025-01-12 |
| CB-103232 | 1191857.89 | 1847707.51 | 8 | R801 | SW COR E 87TH ST &amp; S MERRILL AVE | CB | A |   | 2024-09-14 |
| CB-103233 | 1191867.44 | 1847395.86 | 8 | R801 | S MERRILL AVE 334 FT S OF E 87TH ST W SIDE | CB | A |   | 2024-03-04 |
| CB-103234 | 1191897.43 | 1847397.71 | 8 | R801 | S MERRILL AVE 334 FT S OF E 87TH ST E SIDE | CB | A |   | 2024-11-11 |
| CB-103235 | 1192234.48 | 1847751.30 | 8 | R801 | NE COR E 87TH ST &amp; S PAXTON AVE | CB | A |   | 2025-07-25 |
| CB-103238 | 1192195.92 | 1847755.14 | 8 | R801 | NW COR E 87TH ST &amp; S PAXTON AVE | CB | A |   | 2025-06-06 |
| CB-103239 | 1192233.57 | 1847700.80 | 8 | R801 | SE COR E 87TH ST &amp; S PAXTON AVE | CB | R |   | 2026-03-30 |
| CB-103240 | 1192195.51 | 1847703.68 | 8 | R801 | SW COR E 87TH ST &amp; S PAXTON AVE | INL | A | 1967 | 2025-08-24 |
| CB-103241 | 1192197.72 | 1847425.84 | 8 | R801 | S PAXTON AVE 302 FT S OF E 87TH ST W SIDE | CB | A |   | 2025-12-14 |
| CB-103242 | 1192225.88 | 1847428.96 | 8 | R801 | S PAXTON AVE 302 FT S OF E 87TH ST E SIDE | CB | A | 1960 | 2025-10-22 |
| CB-103243 | 1192569.23 | 1847748.06 | 8 | R802 | NE COR E 87TH ST &amp; S CRANDON AVE | CB | A | 1957 | 2024-11-10 |
| CB-103245 | 1192520.07 | 1847745.56 | 8 | R802 | NW COR E 87TH ST &amp; S CRANDON AVE | CB | R | 1958 | 2026-03-25 |
| CB-103247 | 1192568.11 | 1847704.31 | 8 | R802 | SE COR E 87TH ST &amp; S CRANDON AVE | CB | A |   | 2025-07-12 |
| CB-103249 | 1192520.71 | 1847702.37 | 8 | R802 | SW COR E 87TH ST &amp; S CRANDON AVE | CB | A |   | 2025-09-02 |
| CB-103250 | 1192526.59 | 1847296.83 | 8 | R802 | S CRANDON AVE 429 FT S OF E 87TH ST W SIDE | CB | A |   | 2024-09-23 |
| CB-103251 | 1192557.69 | 1847295.88 | 8 | R802 | S CRANDON AVE 429 FT S OF E 87TH ST E SIDE | CB | A | 1985 | 2026-01-07 |
| CB-103253 | 1192897.95 | 1847749.03 | 8 | R802 | NE COR E 87TH ST &amp; S LUELLA AVE | CB | A |   | 2025-11-09 |
| CB-103254 | 1192851.29 | 1847746.35 | 8 | R802 | NW COR E 87TH ST &amp; S LUELLA AVE | INL | A | 2009 | 2024-09-23 |
| CB-103257 | 1192894.28 | 1847697.79 | 8 | R802 | SE COR E 87TH ST &amp; S LUELLA AVE | CB | A | 1979 | 2025-10-20 |
| CB-103258 | 1192849.76 | 1847699.07 | 8 | R802 | SW COR E 87TH ST &amp; S LUELLA AVE | INL | A |   | 2024-04-14 |
| CB-103259 | 1193222.30 | 1847747.07 | 8 | R802 | NE COR E 87TH ST &amp; S OGLESBY AVE | CB | A |   | 2025-05-22 |
| CB-103261 | 1193181.88 | 1847748.47 | 8 | R802 | NW COR E 87TH ST &amp; S OGLESBY AVE | CB | A | 1983 | 2025-05-18 |
| CB-103262 | 1193222.27 | 1847697.28 | 8 | R802 | SE COR E 87TH ST &amp; S OGLESBY AVE | CB | A | 1960 | 2026-01-30 |
| CB-103263 | 1193182.74 | 1847696.39 | 8 | R802 | SW COR E 87TH ST &amp; S OGLESBY AVE | CB | A |   | 2024-08-31 |
| CB-103264 | 1193219.33 | 1847495.60 | 8 | R802 | S OGLESBY AVE 226 FT S OF E 87TH ST E SIDE | CB | A |   | 2024-04-20 |
| CB-103266 | 1193187.87 | 1847498.14 | 8 | R802 | S OGLESBY AVE 226 FT S OF E 87TH ST W SIDE | CB | A | 2004 | 2025-07-25 |
| CB-103267 | 1193556.28 | 1847744.75 | 8 | R802 | NE COR E 87TH ST &amp; S YATES AVE | CB | A |   | 2026-01-12 |
| CB-103268 | 1193508.70 | 1847743.75 | 8 | R802 | NW COR E 87TH ST &amp; S YATES AVE | CB | A | 1957 | 2024-09-07 |
| CB-103269 | 1193558.64 | 1847696.46 | 8 | R802 | SE COR E 87TH ST &amp; S YATES AVE | CB-T | A |   | 2025-08-08 |
| CB-103270 | 1193510.69 | 1847693.86 | 8 | R802 | SW COR E 87TH ST &amp; S YATES AVE | INL | A | 1960 | 2024-10-29 |
| CB-103273 | 1193884.33 | 1847738.45 | 8 | R802 | NE COR E 87TH ST &amp; S PHILLIPS AVE | CB | A | 2003 | 2024-09-11 |
| CB-103274 | 1193843.70 | 1847739.84 | 8 | R802 | NW COR E 87TH ST &amp; S PHILLIPS AVE | CB | A | 1982 | 2025-02-28 |
| CB-103275 | 1193883.22 | 1847697.03 | 8 | R802 | SE COR E 87TH ST &amp; S PHILLIPS AVE | CB | A |   | 2026-01-06 |
| CB-103276 | 1193844.16 | 1847694.87 | 8 | R802 | SW COR E 87TH ST &amp; S PHILLIPS AVE | CB | A | 1968 | 2024-12-10 |
| CB-103278 | 1194212.96 | 1847737.19 | 7 | R701 | NE COR E 87TH ST &amp; S ESSEX AVE | CB | A | 1960 | 2024-03-23 |
| CB-103279 | 1194173.18 | 1847736.63 | 7 | R701 | NW COR E 87TH ST &amp; S ESSEX AVE | CB | S | 1996 | 2024-07-30 |
| CB-103280 | 1194213.12 | 1847695.87 | 7 | R701 | SE COR E 87TH ST &amp; S ESSEX AVE | CB | A | 1958 | 2025-01-21 |
| CB-103281 | 1194173.82 | 1847695.33 | 7 | R701 | SW COR E 87TH ST &amp; S ESSEX AVE | CB | A |   | 2025-07-27 |
| CB-103282 | 1194178.35 | 1847436.74 | 7 | R701 | S ESSEX AVE 279 FT S OF E 87TH ST W SIDE | CB | A | 1954 | 2025-12-08 |
| CB-103283 | 1194208.44 | 1847435.29 | 7 | R701 | S ESSEX AVE 279 FT S OF E 87TH ST E SIDE | CB-T | A |   | 2025-12-31 |
| CB-103284 | 1194547.01 | 1847735.50 | 7 | R701 | NE COR E 87TH ST &amp; S KINGSTON AVE | CB | R | 1995 | 2026-01-10 |
| CB-103285 | 1194500.26 | 1847733.75 | 7 | R701 | NW COR E 87TH ST &amp; S KINGSTON AVE | CB | A | 1991 | 2025-04-29 |
| CB-103288 | 1194549.33 | 1847692.81 | 7 | R701 | SE COR E 87TH ST &amp; S KINGSTON AVE | CB | A |   | 2025-09-27 |

… (2,263 more rows in the original file)

## compare\_20260714.csv

[Open the file](output/compare_20260714.csv) · CSV table, 3 KB

| BASIN\_ID | COLUMN | OLD | NEW | ITEM |
|---|---|---|---|---|
| CB-103250 | NEXT\_DUE | 2026-07-30 | 2026-10-08 | 4 |
| CB-103262 | NEXT\_DUE | 2026-07-22 | 2026-10-08 | 4 |
| CB-103263 | NEXT\_DUE | 2026-08-09 | 2026-10-08 | 4 |
| CB-103264 | NEXT\_DUE | 2026-07-26 | 2026-10-08 | 4 |
| CB-103274 | NEXT\_DUE | 2026-07-22 | 2026-10-08 | 4 |
| CB-103440 | NEXT\_DUE | 2026-08-07 | 2026-10-08 | 4 |
| CB-103635 | NEXT\_DUE | 2026-08-09 | 2026-10-09 | 4 |
| CB-103789 | NEXT\_DUE | 2026-07-16 | 2026-10-09 | 4 |
| CB-103789 | STATUS | DUE | CURRENT | 4 |
| CB-103791 | NEXT\_DUE | 2026-07-12 | 2026-10-09 | 4 |
| CB-103791 | STATUS | OVERDUE | CURRENT | 4 |
| CB-103806 | NEXT\_DUE | 2026-07-22 | 2026-10-09 | 4 |
| CB-103997 | NEXT\_DUE | 2026-07-30 | 2026-10-11 | 4 |
| CB-104022 | NEXT\_DUE | 2026-07-22 | 2026-10-11 | 4 |
| CB-104028 | NEXT\_DUE | 2026-07-15 | 2026-10-11 | 4 |
| CB-104028 | STATUS | DUE | CURRENT | 4 |
| CB-104314 | NEXT\_DUE | 2026-07-23 | 2026-10-11 | 4 |
| CB-104332 | NEXT\_DUE | 2026-07-15 | 2026-10-12 | 4 |
| CB-104332 | STATUS | DUE | CURRENT | 4 |
| CB-104485 | NEXT\_DUE | 2026-07-22 | 2026-10-12 | 4 |
| CB-104510 | NEXT\_DUE | 2026-07-25 | 2026-10-12 | 4 |
| CB-104511 | NEXT\_DUE | 2026-08-12 | 2026-10-12 | 4 |
| CB-105293 | NEXT\_DUE | 2026-07-25 | 2026-10-08 | 4 |
| CB-105467 | NEXT\_DUE | 2026-07-30 | 2026-10-09 | 4 |
| CB-105506 | NEXT\_DUE | 2026-07-24 | 2026-10-08 | 4 |
| CB-105548 | NEXT\_DUE | 2026-08-05 | 2026-10-11 | 4 |
| CB-105570 | NEXT\_DUE | 2026-07-29 | 2026-10-11 | 4 |
| CB-105618 | NEXT\_DUE | 2026-08-08 | 2026-10-09 | 4 |
| CB-105623 | NEXT\_DUE | 2026-08-12 | 2026-10-09 | 4 |
| CB-105637 | NEXT\_DUE | 2026-07-23 | 2026-10-09 | 4 |
| CB-105680 | NEXT\_DUE | 2026-08-12 | 2026-10-10 | 4 |
| CB-105715 | NEXT\_DUE | 2026-07-29 | 2026-10-12 | 4 |
| CB-105746 | NEXT\_DUE | 2026-08-08 | 2026-10-12 | 4 |
| CB-105776 | NEXT\_DUE | 2026-07-25 | 2026-10-11 | 4 |
| CB-105826 | NEXT\_DUE | 2026-08-09 | 2026-10-10 | 4 |
| CB-105888 | NEXT\_DUE | 2026-07-26 | 2026-10-15 | 4 |
| CB-198427 | LAST\_TREAT |   | 2026-05-13 | 3 |
| CB-198427 | PRODUCT |   | ALTXR | 3 |
| CB-198427 | DAYS\_SINCE |   | 62 | 3 |
| CB-198427 | NEXT\_DUE |   | 2026-10-10 | 3 |
| CB-198427 | STATUS | NEVER | CURRENT | 3 |
| CB-198427 | N\_TREAT | 0 | 1 | 3 |
| CB-198430 | N\_TREAT | 2 | 3 | 3 |
| CB-198433 | N\_TREAT | 1 | 2 | 3 |
| CB-198440 | LAST\_TREAT | 2026-05-07 | 2026-07-09 | 3 |
| CB-198440 | DAYS\_SINCE | 68 | 5 | 3 |
| CB-198440 | NEXT\_DUE | 2026-06-06 | 2026-08-08 | 3 |
| CB-198440 | STATUS | OVERDUE | CURRENT | 3 |
| CB-198440 | N\_TREAT | 1 | 2 | 3 |
| CB-198453 | LAST\_TREAT | 2026-06-04 | 2026-07-06 | 3 |
| CB-198453 | DAYS\_SINCE | 40 | 8 | 3 |
| CB-198453 | NEXT\_DUE | 2026-07-04 | 2026-08-05 | 3 |
| CB-198453 | STATUS | OVERDUE | CURRENT | 3 |
| CB-198453 | N\_TREAT | 1 | 3 | 3 |
| CB-198455 | LAST\_TREAT | 2026-06-08 | 2026-07-08 | 3 |
| CB-198455 | DAYS\_SINCE | 36 | 6 | 3 |
| CB-198455 | NEXT\_DUE | 2026-07-08 | 2026-08-07 | 3 |
| CB-198455 | STATUS | OVERDUE | CURRENT | 3 |
| CB-198455 | N\_TREAT | 2 | 3 | 3 |

… (29 more rows in the original file)

## fieldmaps\_ward10\_2026-09.geojson

[Open the file](output/fieldmaps_ward10_2026-09.geojson) · map data, 380 KB

```
{"type":"FeatureCollection","features":[
{"type":"Feature","id":1,"geometry":{"type":"Point","coordinates":[-87.5764015,41.7227554]},"properties":{"objectid":1,"globalid":"{E6FF8097-14B5-4820-876C-ED14450644CF}","treat_dt":1788178529982,"basin_id":"CB-104563","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.91,"notes":null}},
{"type":"Feature","id":2,"geometry":{"type":"Point","coordinates":[-87.5765612,41.7227622]},"properties":{"objectid":2,"globalid":"{B7FA2D7E-E712-4B50-9443-DAF257C39348}","treat_dt":1788178779891,"basin_id":null,"action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.51,"notes":null}},
{"type":"Feature","id":3,"geometry":{"type":"Point","coordinates":[-87.5764087,41.7226461]},"properties":{"objectid":3,"globalid":"{02814D9E-A9B4-444E-9C25-838C87FEF472}","treat_dt":1788179103998,"basin_id":"CB-104569","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.96,"notes":null}},
{"type":"Feature","id":4,"geometry":{"type":"Point","coordinates":[-87.5765504,41.7226452]},"properties":{"objectid":4,"globalid":"{F958347E-743D-4028-893F-AC870F438454}","treat_dt":1788179464933,"basin_id":"CB-104572","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.66,"notes":null}},
{"type":"Feature","id":5,"geometry":{"type":"Point","coordinates":[-87.5765575,41.7220944]},"properties":{"objectid":5,"globalid":"{9292FC01-F635-4664-9ADA-CCAED36F4DFE}","treat_dt":1788179699227,"basin_id":"CB-104573","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.88,"notes":null}},
{"type":"Feature","id":6,"geometry":{"type":"Point","coordinates":[-87.5764627,41.7221165]},"properties":{"objectid":6,"globalid":"{1141DDC7-F161-4FCD-8A7A-1D93A36B4F15}","treat_dt":1788180142874,"basin_id":"CB-104574","action_cd":"O","prod_code":null,"qty":null,"tech_id":"T26","esrignss_h_rms":2.31,"notes":null}},
{"type":"Feature","id":7,"geometry":{"type":"Point","coordinates":[-87.5751732,41.7227602]},"properties":{"objectid":7,"globalid":"{A26F4F9E-10DB-49BB-864D-FD2BB260FAE5}","treat_dt":1788180482168,"basin_id":"CB-104575","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.3,"notes":null}},
{"type":"Feature","id":8,"geometry":{"type":"Point","coordinates":[-87.5753541,41.7226448]},"properties":{"objectid":8,"globalid":"{BF2897D3-C08D-48F5-B00A-C4C6F83F1EA3}","treat_dt":1788180615539,"basin_id":"CB-104579","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.49,"notes":null}},
{"type":"Feature","id":9,"geometry":{"type":"Point","coordinates":[-87.5752486,41.721754]},"properties":{"objectid":9,"globalid":"{D84B0B5E-5720-4402-9465-766A549B7F74}","treat_dt":1788180956647,"basin_id":"CB-104580","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.75,"notes":null}},
{"type":"Feature","id":10,"geometry":{"type":"Point","coordinates":[-87.5753499,41.7217546]},"properties":{"objectid":10,"globalid":"{BF939E69-1B34-4A32-9A96-6FED0AB32D82}","treat_dt":1788181306125,"basin_id":"CB-104583","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":3.98,"notes":null}},
{"type":"Feature","id":11,"geometry":{"type":"Point","coordinates":[-87.5751755,41.7226344]},"properties":{"objectid":11,"globalid":"{E78C4AB1-B892-4200-A3F6-3D2A7303D98F}","treat_dt":1788181785108,"basin_id":null,"action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.95,"notes":null}},
{"type":"Feature","id":12,"geometry":{"type":"Point","coordinates":[-87.5754012,41.7227337]},"properties":{"objectid":12,"globalid":"{D184E2E3-5BFE-4B75-9F08-760EB57C5F48}","treat_dt":1788181965972,"basin_id":"CB-198453","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":4.74,"notes":null}},
{"type":"Feature","id":13,"geometry":{"type":"Point","coordinates":[-87.5739943,41.7227488]},"properties":{"objectid":13,"globalid":"{9768ADAD-6D4A-4EA9-9053-362439A87CDC}","treat_dt":1788182339749,"basin_id":"CB-104586","action_cd":"D","prod_code":null,"qty":null,"tech_id":"T26","esrignss_h_rms":3.92,"notes":null}},
{"type":"Feature","id":14,"geometry":{"type":"Point","coordinates":[-87.5741394,41.7227425]},"properties":{"objectid":14,"globalid":"{10479ABE-51E0-4F75-A212-990A23588FA8}","treat_dt":1788182665165,"basin_id":"CB-104587","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.4,"notes":null}},
{"type":"Feature","id":15,"geometry":{"type":"Point","coordinates":[-87.5741457,41.7226141]},"properties":{"objectid":15,"globalid":"{20A7AA97-6B6E-4C30-A66A-B0216F089C46}","treat_dt":1788182876401,"basin_id":"CB-104588","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.89,"notes":null}},
{"type":"Feature","id":16,"geometry":{"type":"Point","coordinates":[-87.5741442,41.7215987]},"properties":{"objectid":16,"globalid":"{704141C9-6417-4902-AB12-7C637F1D3F45}","treat_dt":1788183218455,"basin_id":null,"action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":4.03,"notes":null}},
{"type":"Feature","id":17,"geometry":{"type":"Point","coordinates":[-87.574034,41.7215848]},"properties":{"objectid":17,"globalid":"{5F6C5D8C-D26F-4C88-935C-FF1AFDA58B72}","treat_dt":1788183707869,"basin_id":"CB-104590","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.54,"notes":null}},
{"type":"Feature","id":18,"geometry":{"type":"Point","coordinates":[-87.5727521,41.7227263]},"properties":{"objectid":18,"globalid":"{EBAC1A89-5D66-4B4D-AA5E-1ECDEFA7E57F}","treat_dt":1788183963723,"basin_id":"CB-104591","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.16,"notes":null}},
{"type":"Feature","id":19,"geometry":{"type":"Point","coordinates":[-87.5729814,41.7227372]},"properties":{"objectid":19,"globalid":"{0671C022-9080-40BE-BB2B-FE353D137122}","treat_dt":1788184320025,"basin_id":null,"action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.45,"notes":null}},
{"type":"Feature","id":20,"geometry":{"type":"Point","coordinates":[-87.572748,41.7226015]},"properties":{"objectid":20,"globalid":"{C6DA99FE-C43D-46DD-A9D8-298046D80B31}","treat_dt":1788184642832,"basin_id":"CB-104593","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":3.18,"notes":null}},
{"type":"Feature","id":21,"geometry":{"type":"Point","coordinates":[-87.5729472,41.7225909]},"properties":{"objectid":21,"globalid":"{1BD3C506-8DC3-4B12-957D-F70DEA491532}","treat_dt":1788184915823,"basin_id":"CB-104594","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.96,"notes":null}},
{"type":"Feature","id":22,"geometry":{"type":"Point","coordinates":[-87.5715428,41.7227437]},"properties":{"objectid":22,"globalid":"{2BB80C19-1031-4BBA-9F3D-79A043D94814}","treat_dt":1788185285884,"basin_id":"CB-104595","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":4.17,"notes":null}},
{"type":"Feature","id":23,"geometry":{"type":"Point","coordinates":[-87.5717559,41.7227128]},"properties":{"objectid":23,"globalid":"{A526D714-3ECD-4D7C-BBB5-02A5EA610BAB}","treat_dt":1788185621072,"basin_id":"CB-104596","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":4.21,"notes":null}},
{"type":"Feature","id":24,"geometry":{"type":"Point","coordinates":[-87.5715898,41.7226064]},"properties":{"objectid":24,"globalid":"{44BED426-03A9-4134-9CBE-5A5161BABB1C}","treat_dt":1788185899049,"basin_id":"CB-104597","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":3.38,"notes":null}},
{"type":"Feature","id":25,"geometry":{"type":"Point","coordinates":[-87.5717316,41.7225879]},"properties":{"objectid":25,"globalid":"{2F2D72A4-F3FD-4A2E-B247-0B7B7C37A6EA}","treat_dt":1788186128225,"basin_id":"CB-104598","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":0.85,"notes":null}},
{"type":"Feature","id":26,"geometry":{"type":"Point","coordinates":[-87.5703616,41.7227052]},"properties":{"objectid":26,"globalid":"{3B50360E-CADC-4F67-95A9-186F9630E75B}","treat_dt":1788186571410,"basin_id":"CB-104599","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.74,"notes":null}},
{"type":"Feature","id":27,"geometry":{"type":"Point","coordinates":[-87.5705481,41.7227022]},"properties":{"objectid":27,"globalid":"{9F6CF641-6FE5-4978-9B95-2D7279A14AEA}","treat_dt":1788186859556,"basin_id":null,"action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.53,"notes":null}},
{"type":"Feature","id":28,"geometry":{"type":"Point","coordinates":[-87.5705324,41.7225733]},"properties":{"objectid":28,"globalid":"{621F2C1F-6A7A-459F-B5E1-513E38B2F992}","treat_dt":1788187230177,"basin_id":"CB-104603","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.56,"notes":null}},
{"type":"Feature","id":29,"geometry":{"type":"Point","coordinates":[-87.5704145,41.7214501]},"properties":{"objectid":29,"globalid":"{2BA15626-0F0B-484D-A0C4-C77A61EA664D}","treat_dt":1788187465479,"basin_id":"CB-104605","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.03,"notes":null}},
{"type":"Feature","id":30,"geometry":{"type":"Point","coordinates":[-87.5705261,41.7214518]},"properties":{"objectid":30,"globalid":"{ACC8F91C-EE71-46C8-A193-59E655F9D0F6}","treat_dt":1788187839851,"basin_id":"CB-104606","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":1.62,"notes":null}},
{"type":"Feature","id":31,"geometry":{"type":"Point","coordinates":[-87.5691544,41.7226995]},"properties":{"objectid":31,"globalid":"{24CD2D5D-35C3-40D1-B2AD-C15397039D50}","treat_dt":1788188111803,"basin_id":"CB-104607","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.91,"notes":null}},
{"type":"Feature","id":32,"geometry":{"type":"Point","coordinates":[-87.5693132,41.7226976]},"properties":{"objectid":32,"globalid":"{37AB4883-EF6F-4E04-8CB1-537AA29948F6}","treat_dt":1788188424995,"basin_id":"CB-104608","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.28,"notes":null}},
{"type":"Feature","id":33,"geometry":{"type":"Point","coordinates":[-87.5691508,41.7225738]},"properties":{"objectid":33,"globalid":"{20C3E07D-6405-47E7-B07F-94B4E214B604}","treat_dt":1788188866460,"basin_id":"CB-104609","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.08,"notes":null}},
{"type":"Feature","id":34,"geometry":{"type":"Point","coordinates":[-87.5693299,41.7225647]},"properties":{"objectid":34,"globalid":"{0231CCEC-D98F-4BC5-AAE9-8CDFD5B62316}","treat_dt":1788189180999,"basin_id":"CB-104610","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.11,"notes":null}},
{"type":"Feature","id":35,"geometry":{"type":"Point","coordinates":[-87.5693207,41.7218508]},"properties":{"objectid":35,"globalid":"{1920AA66-6FE8-4722-92A9-F9793ECF881D}","treat_dt":1788189465710,"basin_id":"CB-104613","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.79,"notes":null}},
{"type":"Feature","id":36,"geometry":{"type":"Point","coordinates":[-87.5693207,41.7218508]},"properties":{"objectid":36,"globalid":"{3C9D12B2-F438-4FF9-9B6A-EBBD2DDE942E}","treat_dt":1788189560710,"basin_id":"CB-104613","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.79,"notes":null}},
{"type":"Feature","id":37,"geometry":{"type":"Point","coordinates":[-87.5679492,41.7226808]},"properties":{"objectid":37,"globalid":"{7C2D1A97-5ED3-45B6-AC4E-D518FDBD3016}","treat_dt":1788189727548,"basin_id":"CB-104616","action_cd":"T","prod_code":"NAT30","qty":1,"tech_id":"T26","esrignss_h_rms":2.28,"notes":null}},

… (the rest is in the original file)
```

## out/basin\_status.log

[Open the file](output/out/basin_status.log) · log, 1 KB

```
2026-12-11 16:03:33,594 INFO basin_status 3.0  as of 2026-09-30
2026-12-11 16:03:33,625 INFO treatments_handheld_2026.csv: 7437 records
2026-12-11 16:03:33,637 INFO fieldmaps_ward10_2026-09.geojson: 1217 records
2026-12-11 16:03:33,637 INFO 2322 basins (2227 active), 8654 records
2026-12-11 16:03:33,662 INFO 88 records not used  BAD_PROD=3  LOW_ACC=12  NO_BASIN=57  NO_GPS=16
2026-12-11 16:03:33,672 INFO wrote out/basin_status_20260930.csv, 2227 rows  CURRENT=1734  DUE=384  NEVER=30  OVERDUE=79
2026-12-11 16:03:33,672 INFO wrote out/unmatched_20260930.csv, 88 rows
2026-12-11 16:03:33,673 INFO done in 0.1 s
```

## out/basin\_status\_20260930.csv

[Open the file](output/out/basin_status_20260930.csv) · CSV table, 234 KB

| BASIN\_ID | WARD | ROUTE | LOCATION | LAST\_TREAT | PRODUCT | DAYS\_SINCE | NEXT\_DUE | STATUS | N\_TREAT | LAST\_VISIT | LAST\_RESULT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CB-104563 | 10 | R1001 | NE COR E 95TH ST &amp; S JEFFERY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104566 | 10 | R1001 | NW COR E 95TH ST &amp; S JEFFERY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104569 | 10 | R1001 | SE COR E 95TH ST &amp; S JEFFERY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104572 | 10 | R1001 | SW COR E 95TH ST &amp; S JEFFERY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104573 | 10 | R1001 | S JEFFERY AVE 223 FT S OF E 95TH ST W SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104574 | 10 | R1001 | S JEFFERY AVE 223 FT S OF E 95TH ST E SIDE | 2026-08-05 | ALT30 | 56 | 2026-09-04 | OVERDUE | 4 | 2026-08-31 | O |
| CB-104575 | 10 | R1001 | NE COR E 95TH ST &amp; S CHAPPEL AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104579 | 10 | R1001 | SW COR E 95TH ST &amp; S CHAPPEL AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104580 | 10 | R1001 | S CHAPPEL AVE 342 FT S OF E 95TH ST E SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104583 | 10 | R1001 | S CHAPPEL AVE 342 FT S OF E 95TH ST W SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104586 | 10 | R1001 | NE COR E 95TH ST &amp; S CLYDE AVE | 2026-09-01 | NAT30 | 29 | 2026-10-01 | DUE | 5 | 2026-09-01 | T |
| CB-104587 | 10 | R1001 | NW COR E 95TH ST &amp; S CLYDE AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104588 | 10 | R1001 | SW COR E 95TH ST &amp; S CLYDE AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104589 | 10 | R1001 | S CLYDE AVE 397 FT S OF E 95TH ST W SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104590 | 10 | R1001 | S CLYDE AVE 397 FT S OF E 95TH ST E SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104591 | 10 | R1001 | NE COR E 95TH ST &amp; S MERRILL AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104592 | 10 | R1001 | NW COR E 95TH ST &amp; S MERRILL AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104593 | 10 | R1001 | SE COR E 95TH ST &amp; S MERRILL AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104594 | 10 | R1001 | SW COR E 95TH ST &amp; S MERRILL AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104595 | 10 | R1001 | NE COR E 95TH ST &amp; S PAXTON AVE | 2026-09-16 | NAT30 | 14 | 2026-10-16 | CURRENT | 6 | 2026-09-16 | T |
| CB-104596 | 10 | R1001 | NW COR E 95TH ST &amp; S PAXTON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104597 | 10 | R1001 | SE COR E 95TH ST &amp; S PAXTON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 3 | 2026-08-31 | T |
| CB-104598 | 10 | R1001 | SW COR E 95TH ST &amp; S PAXTON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104599 | 10 | R1001 | NE COR E 95TH ST &amp; S CRANDON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104600 | 10 | R1001 | NW COR E 95TH ST &amp; S CRANDON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104603 | 10 | R1001 | SW COR E 95TH ST &amp; S CRANDON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104605 | 10 | R1001 | S CRANDON AVE 437 FT S OF E 95TH ST E SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104606 | 10 | R1001 | S CRANDON AVE 437 FT S OF E 95TH ST W SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104607 | 10 | R1001 | NE COR E 95TH ST &amp; S LUELLA AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104608 | 10 | R1001 | NW COR E 95TH ST &amp; S LUELLA AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 3 | 2026-08-31 | T |
| CB-104609 | 10 | R1001 | SE COR E 95TH ST &amp; S LUELLA AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104610 | 10 | R1001 | SW COR E 95TH ST &amp; S LUELLA AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104613 | 10 | R1001 | S LUELLA AVE 284 FT S OF E 95TH ST W SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104616 | 10 | R1001 | NE COR E 95TH ST &amp; S OGLESBY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104617 | 10 | R1001 | NW COR E 95TH ST &amp; S OGLESBY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104620 | 10 | R1001 | SE COR E 95TH ST &amp; S OGLESBY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104623 | 10 | R1001 | SW COR E 95TH ST &amp; S OGLESBY AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104625 | 10 | R1001 | NE COR E 95TH ST &amp; S YATES AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104626 | 10 | R1001 | NW COR E 95TH ST &amp; S YATES AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104627 | 10 | R1001 | SE COR E 95TH ST &amp; S YATES AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104629 | 10 | R1001 | SW COR E 95TH ST &amp; S YATES AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104632 | 10 | R1001 | NE COR E 95TH ST &amp; S PHILLIPS AVE | 2026-08-05 | ALT30 | 56 | 2026-09-04 | OVERDUE | 4 | 2026-08-31 | O |
| CB-104633 | 10 | R1001 | NW COR E 95TH ST &amp; S PHILLIPS AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104634 | 10 | R1001 | SE COR E 95TH ST &amp; S PHILLIPS AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104635 | 10 | R1001 | SW COR E 95TH ST &amp; S PHILLIPS AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104638 | 10 | R1001 | S PHILLIPS AVE 164 FT S OF E 95TH ST W SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104639 | 10 | R1001 | S PHILLIPS AVE 164 FT S OF E 95TH ST E SIDE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104640 | 10 | R1001 | NE COR E 95TH ST &amp; S ESSEX AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104643 | 10 | R1001 | NW COR E 95TH ST &amp; S ESSEX AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104644 | 10 | R1001 | SE COR E 95TH ST &amp; S ESSEX AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104647 | 10 | R1001 | NE COR E 95TH ST &amp; S KINGSTON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104648 | 10 | R1001 | NW COR E 95TH ST &amp; S KINGSTON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 5 | 2026-08-31 | T |
| CB-104649 | 10 | R1001 | SE COR E 95TH ST &amp; S KINGSTON AVE |   |   |   |   | NEVER | 0 | 2026-08-31 | B |
| CB-104650 | 10 | R1001 | SW COR E 95TH ST &amp; S KINGSTON AVE | 2026-08-31 | NAT30 | 30 | 2026-09-30 | DUE | 4 | 2026-08-31 | T |
| CB-104737 | 10 | R1001 | NE COR E 96TH ST &amp; S JEFFERY AVE | 2026-09-01 | NAT30 | 29 | 2026-10-01 | DUE | 5 | 2026-09-01 | T |
| CB-104740 | 10 | R1001 | NW COR E 96TH ST &amp; S JEFFERY AVE | 2026-09-01 | NAT30 | 29 | 2026-10-01 | DUE | 5 | 2026-09-01 | T |
| CB-104741 | 10 | R1001 | SE COR E 96TH ST &amp; S JEFFERY AVE | 2026-08-06 | ALT30 | 55 | 2026-09-05 | OVERDUE | 4 | 2026-09-01 | O |
| CB-104742 | 10 | R1001 | SW COR E 96TH ST &amp; S JEFFERY AVE | 2026-09-01 | NAT30 | 29 | 2026-10-01 | DUE | 5 | 2026-09-01 | T |
| CB-104745 | 10 | R1001 | S JEFFERY AVE 479 FT S OF E 96TH ST E SIDE | 2026-09-01 | NAT30 | 29 | 2026-10-01 | DUE | 5 | 2026-09-01 | T |

… (2,168 more rows in the original file)

## out/unmatched\_20260930.csv

[Open the file](output/out/unmatched_20260930.csv) · CSV table, 9 KB

| SOURCE | REC\_ID | VISIT\_DATE | ACTION | PROD | X\_FT | Y\_FT | REASON | NEAREST\_ID | NEAREST\_FT |
|---|---|---|---|---|---|---|---|---|---|
| fieldmaps\_ward10\_2026-09.geojson | {72E4CDBC-2FE3-4E80-8AB7-2098FDCC2A14} | 2026-09-01 | T | NAT30 | 1195475.31 | 1842408.91 | LOW\_ACC | CB-104671 | 14.7 |
| fieldmaps\_ward10\_2026-09.geojson | {9353FE6D-7CCF-4129-8691-E1BC3FD9DD25} | 2026-09-01 | T | NAT30 | 1192296.09 | 1841559.12 | NO\_BASIN | CB-104773 | 227.3 |
| fieldmaps\_ward10\_2026-09.geojson | {C30C97F5-5617-4B08-AA98-88344FB24575} | 2026-09-01 | T | OTHER | 1190818.65 | 1840456.33 | BAD\_PROD | CB-105101 | 4.6 |
| fieldmaps\_ward10\_2026-09.geojson | {F56188D0-5655-4FEE-8DA9-6BAAD225785D} | 2026-09-01 | T | NAT30 | 1195482.35 | 1839151.94 | LOW\_ACC | CB-105530 | 3.1 |
| fieldmaps\_ward10\_2026-09.geojson | {F4F7036F-6C0F-45CC-B7BE-EB46C88F4C43} | 2026-09-02 | T | NAT30 | 1197798.88 | 1839792.46 | LOW\_ACC | CB-105424 | 6.2 |
| fieldmaps\_ward10\_2026-09.geojson | {0061F317-B47C-40BC-B222-3AC059DF9EBB} | 2026-09-03 | T | NAT30 | 1198112.44 | 1841441.32 | LOW\_ACC | CB-104910 | 15.5 |
| fieldmaps\_ward10\_2026-09.geojson | {3FF2B432-AA58-4B28-86DF-602FB42CC1EF} | 2026-09-03 | T | NAT30 | 1196281.05 | 1838268.71 | NO\_BASIN | CB-105732 | 223.0 |
| fieldmaps\_ward10\_2026-09.geojson | {B3E71074-BE68-4308-97EA-D8530F8A653E} | 2026-09-03 | T | NAT30 | 1193840.75 | 1837847.28 | LOW\_ACC | CB-105838 | 16.4 |
| fieldmaps\_ward10\_2026-09.geojson | {706B86CD-8093-4CFA-A901-EF7A23F521BB} | 2026-09-08 | T | NAT30 |   |   | NO\_GPS |   |   |
| fieldmaps\_ward10\_2026-09.geojson | {84889AA8-EC5B-4481-BB61-0E9EC90F2EFE} | 2026-09-08 | T | NAT30 | 1193608.29 | 1840279.09 | NO\_BASIN | CB-105154 | 186.4 |
| fieldmaps\_ward10\_2026-09.geojson | {AA4993EF-07ED-4D5F-82BE-8DCFD0D46B3A} | 2026-09-08 | T | NAT30 | 1195625.47 | 1838995.73 | NO\_BASIN | CB-105544 | 175.4 |
| fieldmaps\_ward10\_2026-09.geojson | {24C782DE-F050-4591-A2F1-D964701A3B9E} | 2026-09-09 | T | NAT30 | 1194814.21 | 1836463.43 | LOW\_ACC | CB-106185 | 6.8 |
| fieldmaps\_ward10\_2026-09.geojson | {428593F7-3CA1-4E76-AC6A-D7FA655401E5} | 2026-09-09 | T | NAT30 | 1195488.00 | 1840479.83 | LOW\_ACC | CB-105207 | 12.8 |
| fieldmaps\_ward10\_2026-09.geojson | {F74BE382-F39D-4B05-B368-B59AFEE799C4} | 2026-09-09 | T | NAT30 | 1192372.09 | 1840906.64 | NO\_BASIN | CB-104957 | 123.7 |
| fieldmaps\_ward10\_2026-09.geojson | {6EC5A498-4BE6-48D5-BE0A-3491E9CA7502} | 2026-09-14 | T | NAT30 | 1195450.95 | 1841436.71 | LOW\_ACC | CB-104850 | 16.0 |
| fieldmaps\_ward10\_2026-09.geojson | {348AEACF-9E28-447D-940C-9D29EE9F6621} | 2026-09-18 | T | NAT30 | 1195796.16 | 1835805.32 | LOW\_ACC | CB-106372 | 2.6 |
| fieldmaps\_ward10\_2026-09.geojson | {9F03D053-B577-4EB3-B0C3-21ABBB5FB0CA} | 2026-09-18 | T | NAT30 | 1194457.41 | 1840462.28 | LOW\_ACC | CB-105186 | 12.5 |
| fieldmaps\_ward10\_2026-09.geojson | {3C6A5310-7718-4BBC-BA5B-5BBFE62449C3} | 2026-09-21 | T | NAT30 | 1195908.78 | 1838715.01 | NO\_BASIN | CB-105717 | 248.2 |
| fieldmaps\_ward10\_2026-09.geojson | {FD74AA1A-1421-46B1-89C7-1BD603C5CC98} | 2026-09-21 | T | NAT30 | 1194673.70 | 1839524.56 | NO\_BASIN | CB-105357 | 116.2 |
| fieldmaps\_ward10\_2026-09.geojson | {BAC5D875-41B4-4291-99CB-C2190550E230} | 2026-09-22 | T | NAT30 | 1193599.87 | 1838903.12 | NO\_BASIN | CB-105489 | 135.2 |
| fieldmaps\_ward10\_2026-09.geojson | {44D6B62B-D5D7-4E1E-A3D8-90AF3F9BA113} | 2026-09-23 | T | NAT30 | 1196393.39 | 1836452.92 | LOW\_ACC | CB-106214 | 21.3 |
| fieldmaps\_ward10\_2026-09.geojson | {71F02FCF-44CB-434C-B32B-98D7C0B98112} | 2026-09-23 | T | OTHER | 1197425.42 | 1840411.35 | BAD\_PROD | CB-105250 | 0.8 |
| fieldmaps\_ward10\_2026-09.geojson | {122858F5-2EE0-43F0-AFDD-9EE9559841B4} | 2026-09-24 | T | NAT30 | 1191944.71 | 1838063.21 | NO\_BASIN | CB-105624 | 136.2 |
| fieldmaps\_ward10\_2026-09.geojson | {75694BFA-1C09-4C19-9725-A879084A3CAF} | 2026-09-24 | T | OTHER | 1195454.69 | 1840810.75 | BAD\_PROD | CB-105027 | 1.9 |
| fieldmaps\_ward10\_2026-09.geojson | {07A37DEA-FC45-4C73-86E6-23E1341AE573} | 2026-09-25 | T | NAT30 | 1192485.78 | 1836516.82 | LOW\_ACC | CB-198475 | 15.8 |
| fieldmaps\_ward10\_2026-09.geojson | {652B404C-3B23-40CB-907C-285B348B9C8B} | 2026-09-25 | T | NAT30 |   |   | NO\_GPS |   |   |
| fieldmaps\_ward10\_2026-09.geojson | {2270A167-7487-4460-BB5A-5E0663513BEA} | 2026-09-28 | T | NAT30 | 1195294.84 | 1838893.74 | NO\_BASIN | CB-105535 | 168.3 |
| fieldmaps\_ward10\_2026-09.geojson | {2A65219F-2084-400A-BABE-8BEFB0855B33} | 2026-09-28 | T | NAT30 |   |   | NO\_GPS |   |   |
| fieldmaps\_ward10\_2026-09.geojson | {EA91450B-B92B-4292-AF43-96937A1E345F} | 2026-09-28 | T | NAT30 | 1195628.54 | 1839495.74 | NO\_BASIN | CB-105386 | 148.7 |
| treatments\_handheld\_2026.csv | 260387 | 2026-05-07 | T | ALT30 |   |   | NO\_GPS |   |   |
| treatments\_handheld\_2026.csv | 260553 | 2026-05-08 | T | ALT30 | 1195948.45 | 1845210.89 | NO\_BASIN | CB-104038 | 156.2 |
| treatments\_handheld\_2026.csv | 260810 | 2026-05-11 | T | ALT30 | 1196271.45 | 1844063.89 | NO\_BASIN | CB-104187 | 121.4 |
| treatments\_handheld\_2026.csv | 260926 | 2026-05-11 | T | ALT30 | 1192352.83 | 1843482.82 | NO\_BASIN | CB-104273 | 298.2 |
| treatments\_handheld\_2026.csv | 260927 | 2026-05-11 | T | ALT30 |   |   | NO\_GPS |   |   |
| treatments\_handheld\_2026.csv | 261138 | 2026-05-12 | T | ALT30 | 1194930.29 | 1840604.02 | NO\_BASIN | CB-105193 | 164.3 |
| treatments\_handheld\_2026.csv | 261285 | 2026-05-13 | T | ALT30 | 1193946.79 | 1846582.14 | NO\_BASIN | CB-198434 | 170.6 |
| treatments\_handheld\_2026.csv | 261541 | 2026-05-14 | T | ALT30 | 1193326.95 | 1840880.82 | NO\_BASIN | CB-104972 | 176.9 |
| treatments\_handheld\_2026.csv | 261814 | 2026-05-18 | T | ALT30 | 1195022.11 | 1842538.49 | NO\_BASIN | CB-104662 | 136.8 |
| treatments\_handheld\_2026.csv | 261815 | 2026-05-18 | T | ALT30 |   |   | NO\_GPS |   |   |
| treatments\_handheld\_2026.csv | 261842 | 2026-05-18 | T | ALT30 | 1195623.44 | 1838660.75 | NO\_BASIN | CB-105534 | 212.3 |
| treatments\_handheld\_2026.csv | 262087 | 2026-05-21 | T | ALT30 | 1193337.36 | 1842583.79 | NO\_BASIN | CB-104626 | 181.3 |
| treatments\_handheld\_2026.csv | 262132 | 2026-05-26 | T | ALT30 | 1193223.62 | 1836243.36 | NO\_BASIN | CB-106158 | 75.8 |
| treatments\_handheld\_2026.csv | 262134 | 2026-06-01 | T | ALT30 | 1198318.02 | 1847588.46 | NO\_BASIN | CB-103379 | 161.9 |
| treatments\_handheld\_2026.csv | 262136 | 2026-06-01 | T | ALT30 | 1198618.43 | 1837013.42 | NO\_BASIN | CB-198407 | 195.6 |
| treatments\_handheld\_2026.csv | 262196 | 2026-06-05 | T | ALT30 | 1198240.50 | 1847175.92 | NO\_BASIN | CB-103555 | 140.8 |
| treatments\_handheld\_2026.csv | 262317 | 2026-06-05 | T | ALT30 | 1193260.39 | 1842261.25 | NO\_BASIN | CB-104620 | 172.2 |
| treatments\_handheld\_2026.csv | 263248 | 2026-06-15 | T | ALT30 |   |   | NO\_GPS |   |   |
| treatments\_handheld\_2026.csv | 263283 | 2026-06-15 | T | ALT30 | 1191337.07 | 1846636.08 | NO\_BASIN | CB-103577 | 225.9 |
| treatments\_handheld\_2026.csv | 263440 | 2026-06-22 | T | ALT30 | 1194303.16 | 1845985.95 | NO\_BASIN | CB-103654 | 200.8 |
| treatments\_handheld\_2026.csv | 263560 | 2026-06-22 | T | ALT30 | 1192033.70 | 1839533.69 | NO\_BASIN | CB-105291 | 272.4 |
| treatments\_handheld\_2026.csv | 263561 | 2026-06-22 | T | ALT30 | 1196665.89 | 1841515.43 | NO\_BASIN | CB-104877 | 157.6 |
| treatments\_handheld\_2026.csv | 263672 | 2026-06-29 | T | ALT30 | 1194390.49 | 1847186.44 | NO\_BASIN | CB-103462 | 152.0 |
| treatments\_handheld\_2026.csv | 263673 | 2026-06-29 | T | ALT30 | 1192898.28 | 1837006.37 | NO\_BASIN | CB-105988 | 146.5 |
| treatments\_handheld\_2026.csv | 263676 | 2026-06-29 | T | ALT30 | 1197595.27 | 1837317.68 | NO\_BASIN | CB-106080 | 211.8 |
| treatments\_handheld\_2026.csv | 263678 | 2026-06-30 | T | ALT30 |   |   | NO\_GPS |   |   |
| treatments\_handheld\_2026.csv | 263681 | 2026-07-01 | T | ALT30 | 1195671.60 | 1840816.50 | NO\_BASIN | CB-105028 | 185.8 |
| treatments\_handheld\_2026.csv | 263743 | 2026-07-06 | T | ALT30 | 1195214.38 | 1837998.24 | NO\_BASIN | CB-105874 | 178.9 |
| treatments\_handheld\_2026.csv | 263801 | 2026-07-07 | T | ALT30 | 1194716.39 | 1846513.44 | NO\_BASIN | CB-103659 | 146.2 |
| treatments\_handheld\_2026.csv | 264005 | 2026-07-08 | T | ALT30 | 1198601.09 | 1847271.72 | NO\_BASIN | CB-103380 | 110.7 |

… (29 more rows in the original file)

## products.csv

[Open the file](output/products.csv) · CSV table, 1 KB

| PROD\_CODE | PRODUCT\_NAME | ACTIVE\_INGREDIENT | FORM | INTERVAL\_DAYS |
|---|---|---|---|---|
| ALT30 | Altosid 30-day | methoprene | briquet | 30 |
| ALTXR | Altosid XR | methoprene | briquet | 150 |
| NAT30 | Natular T30 | spinosad | tablet | 30 |
| NATXRT | Natular XRT | spinosad | tablet | 180 |
| VLX | VectoLex WSP | Bacillus sphaericus | water soluble pouch | 21 |

## treatments\_handheld\_2026.csv

[Open the file](output/treatments_handheld_2026.csv) · CSV table, 375 KB

| REC\_ID | TREAT\_DATE | X | Y | PROD | TECH | QTY |
|---|---|---|---|---|---|---|
| 260001 | 5/4/2026 | 1190879.22 | 1842473.43 | ALT30 | T40 | 1 |
| 260002 | 5/4/2026 | 1190839.02 | 1842474.24 | ALT30 | T40 | 1 |
| 260003 | 5/4/2026 | 1190875.79 | 1842433.40 | ALT30 | T40 | 1 |
| 260004 | 5/4/2026 | 1190847.94 | 1842440.33 | ALT30 | T40 | 1 |
| 260005 | 5/4/2026 | 1190842.61 | 1842236.30 | ALT30 | T40 | 1 |
| 260006 | 5/4/2026 | 1190866.84 | 1842231.66 | ALT30 | T40 | 1 |
| 260007 | 5/4/2026 | 1191169.69 | 1842433.16 | ALT30 | T40 | 1 |
| 260008 | 5/4/2026 | 1191212.12 | 1842113.62 | ALT30 | T40 | 1 |
| 260009 | 5/4/2026 | 1191183.12 | 1842106.63 | ALT30 | T40 | 1 |
| 260010 | 5/4/2026 | 1191165.68 | 1842479.80 | ALT30 | T40 | 1 |
| 260011 | 5/4/2026 | 1191547.10 | 1842464.25 | ALT30 | T40 | 1 |
| 260012 | 5/4/2026 | 1191499.60 | 1842481.72 | ALT30 | T40 | 1 |
| 260013 | 5/4/2026 | 1191499.84 | 1842436.48 | ALT30 | T40 | 1 |
| 260014 | 5/4/2026 | 1191500.40 | 1842058.59 | ALT30 | T40 | 1 |
| 260015 | 5/4/2026 | 1191528.69 | 1842049.79 | ALT30 | T40 | 1 |
| 260016 | 5/4/2026 | 1191884.07 | 1842471.90 | ALT30 | T40 | 1 |
| 260017 | 5/4/2026 | 1191819.10 | 1842478.49 | ALT30 | T40 | 1 |
| 260018 | 5/4/2026 | 1191876.34 | 1842422.25 | ALT30 | T40 | 1 |
| 260019 | 5/4/2026 | 1191828.30 | 1842421.28 | ALT30 | T40 | 1 |
| 260020 | 5/4/2026 | 1192209.36 | 1842468.74 | ALT30 | T40 | 1 |
| 260021 | 5/4/2026 | 1192156.80 | 1842477.39 | ALT30 | T40 | 1 |
| 260022 | 5/4/2026 | 1192161.01 | 1842414.62 | ALT30 | T40 | 1 |
| 260023 | 5/4/2026 | 1192535.35 | 1842463.07 | ALT30 | T40 | 1 |
| 260024 | 5/4/2026 | 1192489.22 | 1842459.89 | ALT30 | T40 | 1 |
| 260025 | 5/4/2026 | 1192517.68 | 1842010.84 | ALT30 | T40 | 1 |
| 260026 | 5/4/2026 | 1192495.97 | 1842013.12 | ALT30 | T40 | 1 |
| 260027 | 5/4/2026 | 1192872.96 | 1842467.32 | ALT30 | T40 | 1 |
| 260028 | 5/4/2026 | 1192873.49 | 1842416.53 | ALT30 | T40 | 1 |
| 260029 | 5/4/2026 | 1192814.05 | 1842421.24 | ALT30 | T40 | 1 |
| 260030 | 5/4/2026 | 1192823.90 | 1842161.50 | ALT30 | T40 | 1 |
| 260031 | 5/4/2026 | 1193201.83 | 1842459.39 | ALT30 | T40 | 1 |
| 260032 | 5/4/2026 | 1193144.05 | 1842458.37 | ALT30 | T40 | 1 |
| 260033 | 5/4/2026 | 1193195.26 | 1842419.28 | ALT30 | T40 | 1 |
| 260034 | 5/4/2026 | 1193474.75 | 1842465.74 | ALT30 | T40 | 1 |
| 260035 | 5/4/2026 | 1193526.39 | 1842410.51 | ALT30 | T40 | 1 |
| 260036 | 5/4/2026 | 1193484.03 | 1842422.08 | ALT30 | T40 | 1 |
| 260037 | 5/4/2026 | 1193854.86 | 1842456.25 | ALT30 | T40 | 1 |
| 260038 | 5/4/2026 | 1193811.25 | 1842458.63 | ALT30 | T40 | 1 |
| 260039 | 5/4/2026 | 1193852.63 | 1842416.65 | ALT30 | T40 | 1 |
| 260040 | 5/4/2026 | 1193817.02 | 1842415.48 | ALT30 | T40 | 1 |
| 260041 | 5/4/2026 | 1193817.70 | 1842268.78 | ALT30 | T40 | 1 |
| 260042 | 5/4/2026 | 1193847.78 | 1842272.78 | ALT30 | T40 | 1 |
| 260043 | 5/4/2026 | 1194186.42 | 1842452.44 | ALT30 | T40 | 1 |
| 260044 | 5/4/2026 | 1194129.03 | 1842460.67 | ALT30 | T40 | 1 |
| 260045 | 5/4/2026 | 1194180.97 | 1842415.92 | ALT30 | T40 | 1 |
| 260046 | 5/4/2026 | 1194516.70 | 1842459.29 | ALT30 | T40 | 1 |
| 260047 | 5/4/2026 | 1194468.98 | 1842457.09 | ALT30 | T40 | 1 |
| 260048 | 5/4/2026 | 1194466.51 | 1842406.35 | ALT30 | T40 | 1 |
| 260049 | 5/4/2026 | 1194514.38 | 1841794.60 | ALT30 | T40 | 1 |
| 260050 | 5/4/2026 | 1194467.04 | 1841800.27 | ALT30 | T40 | 1 |
| 260051 | 5/4/2026 | 1194515.26 | 1841747.59 | ALT30 | T40 | 1 |
| 260052 | 5/4/2026 | 1194454.74 | 1841744.94 | ALT30 | T40 | 1 |
| 260053 | 5/4/2026 | 1194465.59 | 1841422.73 | ALT30 | T40 | 1 |
| 260054 | 5/4/2026 | 1194501.26 | 1841420.08 | ALT30 | T40 | 1 |
| 260055 | 5/5/2026 | 1194145.52 | 1841791.55 | ALT30 | T17 | 1 |
| 260056 | 5/5/2026 | 1194171.83 | 1841755.09 | ALT30 | T17 | 1 |
| 260057 | 5/5/2026 | 1194140.38 | 1841758.69 | ALT30 | T17 | 1 |
| 260058 | 5/5/2026 | 1193807.21 | 1841805.86 | ALT30 | T17 | 1 |
| 260059 | 5/5/2026 | 1193852.46 | 1841748.71 | ALT30 | T17 | 1 |

… (7,378 more rows in the original file)
