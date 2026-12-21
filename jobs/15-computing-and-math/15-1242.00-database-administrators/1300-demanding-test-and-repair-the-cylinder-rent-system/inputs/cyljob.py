#!/usr/bin/env python3
"""CylTrack batch jobs.

    python3 cyljob.py nightly --db cyltrack.db
    python3 cyljob.py rent    --db cyltrack.db --period 2026-03
    python3 cyljob.py close   --db cyltrack.db --period 2026-03

nightly  runs from cron at 01:30 Central, every day
rent     builds the draft for the month; repeat as needed
close    marks the draft invoiced and closes the month
"""
import argparse
import datetime
import pathlib
import socket
import sqlite3
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE / "cyljob.log"
HOST = socket.gethostname().split(".")[0]


def now():
    return datetime.datetime.now()


def log(level, text):
    with LOG.open("a") as f:
        f.write(f"{now():%Y-%m-%d %H:%M:%S} {HOST} {level:<5} {text}\n")


def connect(path):
    conn = sqlite3.connect(path, timeout=20)
    conn.row_factory = sqlite3.Row
    return conn


def set_param(conn, **kw):
    kw["run_at"] = f"{now():%Y-%m-%d %H:%M:%S}"
    with conn:
        for k, v in kw.items():
            conn.execute(f"UPDATE job_param SET {k} = ?", (v,))


def run_script(conn, name):
    """Run a SQL file as one transaction."""
    sql = (HERE / name).read_text()
    with conn:
        conn.executescript(sql)


def nightly(conn):
    log("INFO", f"nightly start tz={time.tzname[time.localtime().tm_isdst]} sqlite={sqlite3.sqlite_version}")
    with conn:
        cur = conn.execute("INSERT INTO batch_run (started_at, status) VALUES (?, 'RUNNING')",
                           (f"{now():%Y-%m-%d %H:%M:%S}",))
    batch = cur.lastrowid
    set_param(conn, batch_id=batch)
    read = conn.execute("SELECT COUNT(*) FROM scan_raw WHERE posted_batch IS NULL").fetchone()[0]
    try:
        run_script(conn, "nightly_post.sql")
    except sqlite3.Error as e:
        conn.rollback()
        with conn:
            conn.execute("UPDATE batch_run SET status='FAILED', finished_at=?, rows_read=?, rows_posted=0 "
                         "WHERE batch_id=?", (f"{now():%Y-%m-%d %H:%M:%S}", read, batch))
        log("ERROR", f"batch {batch} {type(e).__name__}: {e}")
        log("ERROR", f"batch {batch} rolled back, nothing posted")
        return 1
    posted = conn.execute("SELECT COUNT(*) FROM ledger WHERE batch_id=?", (batch,)).fetchone()[0]
    with conn:
        conn.execute("UPDATE batch_run SET status='OK', finished_at=?, rows_read=?, rows_posted=? "
                     "WHERE batch_id=?", (f"{now():%Y-%m-%d %H:%M:%S}", read, posted, batch))
    log("INFO", f"batch {batch} ok read={read} posted={posted}")
    return 0


def rent(conn, period):
    row = conn.execute("SELECT status FROM period WHERE period=?", (period,)).fetchone()
    if row is None or row["status"] != "OPEN":
        log("ERROR", f"rent {period}: month is not open")
        return 1
    set_param(conn, period=period)
    run_script(conn, "rent_run.sql")
    n, total = conn.execute("SELECT COUNT(*), ROUND(SUM(amount),2) FROM rent_line "
                            "WHERE period=? AND status='DRAFT'", (period,)).fetchone()
    log("INFO", f"rent {period} draft lines={n} total={total or 0:.2f}")
    return 0


def close(conn, period):
    with conn:
        conn.execute("UPDATE rent_line SET status='INVOICED' WHERE period=? AND status='DRAFT'", (period,))
        conn.execute("UPDATE period SET status='CLOSED', closed_at=? WHERE period=?",
                     (f"{now():%Y-%m-%d %H:%M:%S}", period))
    log("INFO", f"close {period} done")
    return 0


def main():
    ap = argparse.ArgumentParser(description="CylTrack batch jobs")
    ap.add_argument("job", choices=["nightly", "rent", "close"])
    ap.add_argument("--db", default=str(HERE / "cyltrack.db"))
    ap.add_argument("--period")
    a = ap.parse_args()
    if a.job != "nightly" and not a.period:
        ap.error("--period is required")
    conn = connect(a.db)
    try:
        if a.job == "nightly":
            return nightly(conn)
        return rent(conn, a.period) if a.job == "rent" else close(conn, a.period)
    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(main())
