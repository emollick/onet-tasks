#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   PAY310   Time clock punch load
# LIBRARY   /apps/pay/stage/26.07/PAY310.py            ** RELEASE 26.07 **
# OWNER     Application Systems - Payroll
#
# Loads punch files delivered by TimeGate (clock vendor) to PUNCH.
#
# CHANGE HISTORY
#   v3   2020-08-03  R.Okafor   reject file for unknown badge numbers
#   v4   2022-12-05  E.King     load batch number on every row
#   v5   2026-06-08  E.King     CR-2304  many small files a day in place of one
#                               nightly file. Vendor now sends UTC times.
#                               Every file repeats the last 48 hours so a lost
#                               file heals itself; repeats drop out on the
#                               unique key (clock, employee, punch time).
#
# INPUT     /data/inbound/timegate/punch_YYYYMMDDHHMM.csv
#           clock_id,site_id,badge,punch_utc,io,work_date
#           work_date is the New York date the shift started (set by TimeGate)
# EXIT      0 ok (also when no file is waiting)    12 bad file    16 db error
# RESTART   commits file by file; rerun any time
# ---------------------------------------------------------------------------
import csv
import logging
import os
import shutil
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import psycopg2

log = logging.getLogger("PAY310")
INBOUND = Path(os.environ.get("CLOCK_IN", "/data/inbound/timegate"))
DONE = INBOUND / "done"
REJECT = INBOUND / "reject"
COLUMNS = ["clock_id", "site_id", "badge", "punch_utc", "io", "work_date"]


def parse(row):
    ts = datetime.strptime(row["punch_utc"], "%Y-%m-%dT%H:%M:%SZ")
    ts = ts.replace(tzinfo=timezone.utc)
    io = row["io"].strip().upper()
    if io not in ("I", "O"):
        raise ValueError(f"bad in/out code {io!r}")
    return (int(row["clock_id"]), int(row["site_id"]), int(row["badge"]), ts, io,
            date.fromisoformat(row["work_date"]))


def load_file(conn, path, known):
    cur = conn.cursor()
    cur.execute("SELECT nextval('load_batch_seq')")
    batch = cur.fetchone()[0]
    read = added = 0
    rejects = []
    with path.open(newline="") as f:
        rdr = csv.DictReader(f)
        if rdr.fieldnames != COLUMNS:
            log.error("%s: unexpected header %s", path.name, rdr.fieldnames)
            return False
        for row in rdr:
            read += 1
            try:
                clock_id, site_id, emp_id, ts, io, wd = parse(row)
            except ValueError as e:
                rejects.append({**row, "why": str(e)})
                continue
            if emp_id not in known:
                rejects.append({**row, "why": "unknown badge"})
                continue
            cur.execute(
                """INSERT INTO punch (clock_id, site_id, emp_id, punch_ts, io,
                                      work_date, load_batch)
                   VALUES (%s,%s,%s,%s,%s,%s,%s)
                   ON CONFLICT (clock_id, emp_id, punch_ts) DO NOTHING""",
                (clock_id, site_id, emp_id, ts, io, wd, batch))
            added += cur.rowcount
    conn.commit()
    if rejects:
        REJECT.mkdir(exist_ok=True)
        with (REJECT / (path.stem + "_rej.csv")).open("w", newline="") as f:
            w = csv.DictWriter(f, COLUMNS + ["why"])
            w.writeheader()
            w.writerows(rejects)
    DONE.mkdir(exist_ok=True)
    shutil.move(str(path), str(DONE / path.name))
    log.info("%s batch %d: read %d, added %d, already held %d, rejected %d",
             path.name, batch, read, added, read - added - len(rejects), len(rejects))
    return True


def main():
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")
    files = sorted(INBOUND.glob("punch_*.csv"))
    if not files:
        log.info("no files waiting")
        return 0
    conn = psycopg2.connect(os.environ["PAY_DSN"])
    cur = conn.cursor()
    cur.execute("SELECT emp_id FROM employee")
    known = {r[0] for r in cur.fetchall()}
    conn.commit()
    ok = True
    for path in files:
        ok = load_file(conn, path, known) and ok
    return 0 if ok else 12


if __name__ == "__main__":
    try:
        sys.exit(main())
    except psycopg2.Error as e:
        log.error("database error: %s", e)
        sys.exit(16)
