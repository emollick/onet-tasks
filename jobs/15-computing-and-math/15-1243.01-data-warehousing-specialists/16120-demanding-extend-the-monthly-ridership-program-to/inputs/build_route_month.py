#!/usr/bin/env python3
"""
build_route_month.py

Builds mart_route_month (one row per month, route and day type) from the
operations trip log and the farebox trip table.

Usage:  python build_route_month.py --db gsta_dw_sandbox.db --month 2026-03

Change history
  2021-08-17  P. Kennedy   First version, replaces the Crystal report.
  2023-02-06  P. Kennedy   Trips added by dispatch no longer counted as scheduled.
  2024-09-30  P. Kennedy   Schedule joined through dim_signup (trip numbers are
                           reissued at each signup).
"""
import argparse
import datetime as dt
import sqlite3
import sys

SQL_BUILD = """
INSERT INTO mart_route_month
      (report_month, route_no, day_type, service_days, trips_scheduled,
       boardings, fare_revenue, loaded_at)
WITH days AS (
    SELECT day_type, COUNT(*) AS service_days
      FROM svc_calendar
     WHERE substr(service_date, 1, 7) = :month
     GROUP BY day_type
)
SELECT :month,
       t.route_no,
       c.day_type,
       d.service_days,
       SUM(CASE WHEN l.status <> 'ADDED' THEN 1 ELSE 0 END),
       SUM(COALESCE(f.boardings, 0)),
       ROUND(SUM(COALESCE(f.revenue_cents, 0)) / 100.0, 2),
       :loaded_at
  FROM ops_trip_log l
  JOIN svc_calendar c ON c.service_date = l.service_date
  JOIN days d         ON d.day_type = c.day_type
  JOIN dim_signup s   ON l.service_date BETWEEN s.start_date AND s.end_date
  JOIN sch_trip t     ON t.signup_id = s.signup_id AND t.trip_id = l.trip_id
  LEFT JOIN fct_farebox_trip f
                      ON f.service_date = l.service_date AND f.trip_id = l.trip_id
 WHERE substr(l.service_date, 1, 7) = :month
 GROUP BY t.route_no, c.day_type, d.service_days
 ORDER BY t.route_no, c.day_type
"""


def parse_args(argv):
    p = argparse.ArgumentParser(description="Build mart_route_month for one month.")
    p.add_argument("--db", required=True, help="path to the warehouse database")
    p.add_argument("--month", required=True, help="report month, YYYY-MM")
    a = p.parse_args(argv)
    try:
        dt.datetime.strptime(a.month, "%Y-%m")
    except ValueError:
        p.error("--month must be YYYY-MM")
    return a


def main(argv=None):
    a = parse_args(argv)
    con = sqlite3.connect(a.db)
    cur = con.cursor()

    n = cur.execute("SELECT COUNT(*) FROM ops_trip_log WHERE substr(service_date, 1, 7) = ?",
                    (a.month,)).fetchone()[0]
    if n == 0:
        print(f"No trips in ops_trip_log for {a.month}; nothing built.", file=sys.stderr)
        return 2

    cur.execute("DELETE FROM mart_route_month WHERE report_month = ?", (a.month,))
    cur.execute(SQL_BUILD, {"month": a.month,
                            "loaded_at": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
    con.commit()

    for r in cur.execute("""SELECT route_no, day_type, trips_scheduled, boardings, fare_revenue
                              FROM mart_route_month WHERE report_month = ?
                             ORDER BY route_no, day_type""", (a.month,)):
        print("%4d  %-9s %6d %8d %12.2f" % r)
    con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
