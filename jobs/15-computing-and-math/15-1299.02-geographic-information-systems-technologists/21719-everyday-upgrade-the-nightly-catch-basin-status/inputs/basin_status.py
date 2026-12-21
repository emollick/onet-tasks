#!/usr/bin/env python
# ---------------------------------------------------------------------------
# basin_status.py
# Calumet Vector Control, Inc. - GIS & Data Systems
#
# Nightly catch basin larvicide status.
#   - reads the catch basin inventory and the season-to-date treatment file
#   - snaps each treatment point to the nearest catch basin
#   - writes one row per active basin: last treatment, next due, status
#
# Runs on GISAPP02 from Task Scheduler at 02:15:
#   python basin_status.py --config basin_status.ini
# Rerun for an earlier date:
#   python basin_status.py --config basin_status.ini --asof 2026-07-14
#
# All coordinates are NAD83 State Plane Illinois East, US survey feet
# (EPSG:3435). The handhelds are set up to log in this system.
#
# The Ops dashboard reads basin_status_YYYYMMDD.csv BY COLUMN POSITION.
# Do not insert, drop or reorder columns.
#
# Change log
#   1.0  2021-04-12  YR  first version, replaces the Access query
#   1.1  2021-06-02  YR  skip treatments dated after the as-of date
#   2.0  2022-04-20  YR  settings moved to basin_status.ini
#   2.1  2022-07-11  YR  ALTXR = 150 days
#   2.2  2023-05-08  YR  N_TREAT column added (end of row)
#   2.3  2024-04-29  YR  tolerance 50 -> 40 ft, too many wrong-corner hits
# ---------------------------------------------------------------------------
import argparse
import configparser
import csv
import datetime
import logging
import math
import os
import sys
import time

VERSION = "2.3"

OUT_COLS = ["BASIN_ID", "WARD", "ROUTE", "LOCATION", "LAST_TREAT", "PRODUCT",
            "DAYS_SINCE", "NEXT_DUE", "STATUS", "N_TREAT"]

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


def read_treatments(path, asof):
    """Handheld export. One row per basin treated, TREAT_DATE is m/d/yyyy."""
    out = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            m, d, y = r["TREAT_DATE"].split("/")
            dt = datetime.date(int(y), int(m), int(d))
            if dt > asof:
                continue
            out.append({"rec": r["REC_ID"], "date": dt, "prod": r["PROD"],
                        "x": float(r["X"]), "y": float(r["Y"])})
    return out


def nearest(x, y, basins):
    best = None
    best_d = 1e12
    for b in basins:
        d = math.sqrt((b["X"] - x) ** 2 + (b["Y"] - y) ** 2)
        if d < best_d:
            best_d = d
            best = b
    return best, best_d


def residual(prod):
    # days of control, by product
    if prod == "ALTXR":
        return 150
    return 30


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
    window = cfg.getint("status", "due_window_days")

    t0 = time.time()
    log.info("basin_status %s  as of %s", VERSION, asof)
    basins = read_basins(cfg.get("paths", "basins"))
    treats = read_treatments(cfg.get("paths", "treatments"), asof)
    log.info("%d basins, %d treatments", len(basins), len(treats))

    last = {}       # BASIN_ID -> latest treatment
    count = {}      # BASIN_ID -> number of treatments
    missed = 0
    for t in treats:
        b, d = nearest(t["x"], t["y"], basins)
        if d > tol:
            missed += 1
            continue
        bid = b["BASIN_ID"]
        count[bid] = count.get(bid, 0) + 1
        if bid not in last or t["date"] >= last[bid]["date"]:
            last[bid] = t
    log.info("%d treatments not matched within %s ft", missed, tol)

    rows = []
    tally = {}
    for b in basins:
        if b["STATUS"] != "A":
            continue
        bid = b["BASIN_ID"]
        row = [bid, b["WARD"], b["ROUTE"], b["LOCATION"]]
        if bid in last:
            t = last[bid]
            days = (asof - t["date"]).days
            due = t["date"] + datetime.timedelta(days=residual(t["prod"]))
            left = (due - asof).days
            if left < 0:
                status = "OVERDUE"
            elif left <= window:
                status = "DUE"
            else:
                status = "CURRENT"
            row += [t["date"].isoformat(), t["prod"], days, due.isoformat(),
                    status, count[bid]]
        else:
            status = "NEVER"
            row += ["", "", "", "", status, 0]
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
    log.info("done in %.1f s", time.time() - t0)


if __name__ == "__main__":
    main()
