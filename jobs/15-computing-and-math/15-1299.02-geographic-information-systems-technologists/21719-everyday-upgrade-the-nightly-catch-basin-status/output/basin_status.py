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
