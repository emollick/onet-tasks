#!/usr/bin/env python3
"""
nightly.py - WOTS overnight job

Runs from Task Scheduler on the WOTS server at 5:00 every morning, weekends too.
    python nightly.py                          (today, workorders.db in this folder)
    python nightly.py --asof 2026-01-12 --db copy.db

1. pm_generate    - puts out work orders for preventive maintenance coming due
2. turnover_steps - puts out the next step(s) on apartments in turnover
3. trim_log       - drops job_log rows older than 180 days

Safe to run twice for the same day.

W. Ross  2023-08-14  first version
W. Ross  2024-02-05  lead_days per schedule
K. Jacobs 2024-11-20 holidays table, add_workdays
S. Reid  2026-01-13  turnovers
"""
import argparse
import datetime as dt
import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def connect(path):
    if not os.path.exists(path):
        sys.exit("No database at " + path)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def add_workdays(con, start, n):
    """Date n workdays after start. The start day itself is not counted.
    Skips Saturdays, Sundays and anything in the holidays table."""
    off = {r[0] for r in con.execute("SELECT holiday_on FROM holidays")}
    d = start
    while n > 0:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in off:
            n -= 1
    return d


def next_wo_no(con):
    return con.execute("SELECT COALESCE(MAX(wo_no), 0) + 1 FROM work_orders").fetchone()[0]


def log(con, asof, job, detail):
    con.execute("INSERT INTO job_log (run_for, job, detail) VALUES (?, ?, ?)",
                (asof.isoformat(), job, detail))


def pm_generate(con, asof):
    """One work order per schedule once we are inside its lead time."""
    made = 0
    rows = con.execute("SELECT * FROM pm_schedules WHERE active = 1 ORDER BY pm_id").fetchall()
    for pm in rows:
        next_due = dt.date.fromisoformat(pm["next_due"])
        if next_due - dt.timedelta(days=pm["lead_days"]) > asof:
            continue
        con.execute(
            """INSERT INTO work_orders
                 (wo_no, wo_type, bldg_code, location, trade_code, crew_code, priority,
                  description, opened_on, opened_by, due_on, status, pm_id)
               VALUES (?, 'PM', ?, ?, ?, ?, 3, ?, ?, 'nightly', ?, 'O', ?)""",
            (next_wo_no(con), pm["bldg_code"], pm["location"], pm["trade_code"],
             pm["crew_code"], pm["description"], asof.isoformat(),
             next_due.isoformat(), pm["pm_id"]))
        con.execute("UPDATE pm_schedules SET next_due = ? WHERE pm_id = ?",
                    ((next_due + dt.timedelta(days=pm["every_days"])).isoformat(), pm["pm_id"]))
        made += 1
    log(con, asof, "pm_generate", "%d work order(s)" % made)
    return made


def turnover_steps(con, asof):
    """Put out each turnover step once everything it waits for is done.

    Done = the step's work order was closed or cancelled before today, so the
    next one goes out the morning after. Open or on hold = not done.
    Step 0 is keys back. Each step goes out once per turnover."""
    made = 0
    today = asof.isoformat()
    rows = con.execute("""SELECT t.*, u.bldg_code FROM turnovers t
                          JOIN units u ON u.unit_id = t.unit_id
                          WHERE t.status = 'O' ORDER BY t.turnover_id""").fetchall()
    for t in rows:
        out = {0}
        done = {0} if t["keys_back"] < today else set()
        for w in con.execute("SELECT * FROM work_orders WHERE turnover_id = ?",
                             (t["turnover_id"],)):
            out.add(w["step_no"])
            if w["status"] in ("C", "X") and (w["closed_on"] or today) < today:
                done.add(w["step_no"])
        waits = {}                  # step number -> the steps it goes out after
        for r in con.execute("SELECT * FROM turnover_step_order WHERE turnover_type = ?",
                             (t["turnover_type"],)):
            waits.setdefault(r["step_no"], set()).add(r["after_step"])
        for step_no in sorted(waits):
            if step_no in out or not waits[step_no] <= done:
                continue
            s = con.execute("""SELECT s.*, c.crew_code FROM turnover_steps s
                               LEFT JOIN default_crews c
                                 ON c.trade_code = s.trade_code AND c.bldg_code = ?
                               WHERE s.step_no = ?""", (t["bldg_code"], step_no)).fetchone()
            con.execute(
                """INSERT INTO work_orders
                     (wo_no, wo_type, bldg_code, unit_id, trade_code, crew_code, priority,
                      description, opened_on, opened_by, due_on, status, turnover_id, step_no)
                   VALUES (?, 'TRN', ?, ?, ?, ?, 3, ?, ?, 'nightly', ?, 'O', ?, ?)""",
                (next_wo_no(con), t["bldg_code"], t["unit_id"], s["trade_code"], s["crew_code"],
                 "TURNOVER - " + s["description"], today,
                 add_workdays(con, asof, s["workdays"]).isoformat(),
                 t["turnover_id"], step_no))
            made += 1
    log(con, asof, "turnover_steps", "%d work order(s)" % made)
    return made


def trim_log(con, asof):
    cutoff = (asof - dt.timedelta(days=180)).isoformat()
    con.execute("DELETE FROM job_log WHERE run_for < ?", (cutoff,))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--db", default=os.path.join(HERE, "workorders.db"))
    a = ap.parse_args()
    asof = dt.date.fromisoformat(a.asof)
    con = connect(a.db)
    with con:                       # all or nothing
        made = pm_generate(con, asof)
        steps = turnover_steps(con, asof)
        trim_log(con, asof)
    con.close()
    print("%s  PM work orders: %d  Turnover work orders: %d" % (asof, made, steps))


if __name__ == "__main__":
    main()
