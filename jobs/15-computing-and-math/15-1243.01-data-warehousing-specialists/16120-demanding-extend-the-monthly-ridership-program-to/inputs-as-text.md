# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-041\_passenger\_counters.docx

[Open the file](inputs/CR-2026-041_passenger_counters.docx) · Word document, 39 KB

**Genesee Shore Transit Authority**

#### Change request CR-2026-041: ridership from automatic passenger counters

| **Item**     | **Detail**                                                                                                                                                                |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Program      | build_route_month.py (mart_route_month)                                                                                                                                   |
| Sponsor      | Deepa Ortiz, Chief Planning Officer                                                                                                                                       |
| Prepared by  | Lori Hanson, Manager, Data Warehouse                                                                                                                                      |
| Version      | 1.2, April 9, 2026                                                                                                                                                        |
| First month  | March 2026                                                                                                                                                                |
| Contributors | Silvia Stone (Service Planning), Winona Kelly (Scheduling), Dylan Barnes (Vehicle Systems), David Palmer (Grants and Federal Reporting), Betty Perez (Revenue Accounting) |

##### 1. Background

Monthly ridership is built from the fareboxes. Fareboxes miss riders who show a pass, transfer on paper or do not pay, and they say nothing about where people get off or how full the bus is. Most 40-foot buses now carry automatic passenger counters at both doors, and the counter records have been landing in the warehouse since February in stg_apc_event. Nothing reads them yet.

This change makes the counters the source of ridership for planning and scheduling. It extends the existing program; it is not a new system.

##### 2. Requirements

| **No.** | **Subject**         | **Requirement**                                                                                                                                                                                                                                                                                                   | **From**  |
|---------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| R1      | Boardings and loads | Boardings are used as counted and are not adjusted. Alightings may be adjusted where needed. A load may never be below zero, and a bus that has emptied must show a load of zero.                                                                                                                                 | D. Barnes |
| R2      | Screening           | Reject any trip whose boardings and alightings differ by more than 15 percent of the larger figure. The purpose is to keep faulty counters out of the results.                                                                                                                                                    | D. Barnes |
| R3      | All trips operated  | Monthly totals must stand for every trip operated, including added trips, and not only the trips that were counted. The method is left to the Data Warehouse team. The release note must describe it well enough for a reviewer to follow.                                                                        | S. Stone  |
| R4      | Passenger miles     | Load leaving each stop multiplied by the distance to the next stop, summed over the trip. Distances are in sch_pattern_stop.                                                                                                                                                                                      | D. Palmer |
| R5      | Daily averages      | Average weekday, Saturday and Sunday figures in all three tables follow the National Transit Database definitions. Monthly totals cover every day in the month, under the day type in svc_calendar.                                                                                                               | D. Palmer |
| R6      | Stop profile        | Boardings, alightings and load for every stop in the pattern. No stop figure that rests on fewer than five observed trips is to be published. Monthly boardings in the stop table must add up to monthly boardings in the route table for each route and day type.                                                | S. Stone  |
| R7      | Trip loads          | For each scheduled trip, how full the bus gets and how often it passes the load standard. The standard is 125 percent of the seats on the bus that ran for trips starting in the AM Peak or PM Peak, and 100 percent at other times. Scheduling will use this to choose trips for relief in the September signup. | W. Kelly  |
| R8      | Finance             | Finance continues on farebox boardings. fin_fare_recovery.sql and fin_board_card.sql must go on running as they are and giving the figures they would give today.                                                                                                                                                 | B. Perez  |
| R9      | Federal reporting   | The March unlinked passenger trips on the monthly National Transit Database report, due April 30, will be taken from the new route figures.                                                                                                                                                                       | D. Palmer |
| R10     | Running             | The command line and exit codes stay as they are. An open month is rebuilt nightly, because counter records can arrive up to ten days late. A closed month must not change. March closes on April 22.                                                                                                             | L. Hanson |

##### 3. Output

The monthly route figures stay at one row per month, route and day type, and gain the columns in 3.1. The two other tables are new. Column names below are the names the report writers will use. Further columns may be added where they help the reader.

##### 3.1 Monthly route figures (mart_route_month)

| **Column**     | **Meaning**                                              |
|----------------|----------------------------------------------------------|
| trips_operated | Trips operated in the month, including added trips       |
| trips_observed | Trips with an accepted counter record                    |
| upt            | Unlinked passenger trips (boardings), all trips operated |
| pmt            | Passenger miles traveled, all trips operated             |
| avg_daily_upt  | Average daily boardings for the day type                 |

##### 3.2 Stop profile (mart_stop_profile)

Key: report_month, signup_id, route_no, direction, day_type, time_band, stop_seq.

| **Column**                     | **Meaning**                                                |
|--------------------------------|------------------------------------------------------------|
| stop_id                        | Stop                                                       |
| trips_operated, trips_observed | As above, for the route, direction, day type and time band |
| month_ons                      | Boardings in the month, all trips operated                 |
| avg_daily_ons, avg_daily_offs  | Average daily boardings and alightings, all trips operated |
| avg_load                       | Average load leaving the stop, per trip                    |

##### 3.3 Trip loads (mart_trip_load)

Key: report_month, signup_id, trip_id. Scheduled trips only; trips added by dispatch are left out.

| **Column**                                          | **Meaning**                                                             |
|-----------------------------------------------------|-------------------------------------------------------------------------|
| route_no, direction, day_type, block_id, start_time | From the schedule                                                       |
| days_operated, days_observed                        | Days the trip ran, and days with an accepted counter record             |
| avg_peak_load, max_peak_load                        | Highest load on the trip: average over days, and the largest single day |
| days_over_standard                                  | Days on which the highest load passed the standard                      |
| pct_over_standard                                   | days_over_standard as a share of days                                   |

##### 3.4 Time bands

A trip belongs to the band in which it is scheduled to start.

| **Band** | **Start time**                            |
|----------|-------------------------------------------|
| Early    | before 06:00                              |
| AM Peak  | 06:00 to 08:59                            |
| Midday   | 09:00 to 14:59                            |
| PM Peak  | 15:00 to 18:29                            |
| Evening  | 18:30 to 21:59                            |
| Night    | 22:00 and later, including after midnight |

##### 4. Acceptance

Ms. Ortiz accepts the change on the March figures and the release note. Where a requirement could not be met as written, the release note should say what was done instead and what it changes.

## build\_route\_month.py

[Open the file](inputs/build_route_month.py) · Python code, 3 KB

```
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
```

## bus\_counter\_status.xlsx

[Open the file](inputs/bus_counter_status.xlsx) · Excel workbook, 8 KB

**Sheet: Counters**

| Bus | Length (ft) | Counter fitted | Installed | Last bench test | Result | Firmware | Remarks |
|---|---|---|---|---|---|---|---|
| 1401 | 40 | Yes | 2025-08-25 | 2026-01-08 | Pass | 4.2.1 |   |
| 1402 | 40 | Yes | 2025-06-16 | 2026-01-07 | Pass | 4.2.1 |   |
| 1403 | 40 | No |   |   |   |   | Scheduled for fitting, summer 2026 |
| 1404 | 40 | Yes | 2025-06-07 | 2026-01-06 | Pass | 4.2.1 |   |
| 1405 | 40 | Yes | 2025-08-17 | 2026-01-07 | Pass | 4.2.0 |   |
| 1406 | 40 | Yes | 2025-09-19 | 2026-01-06 | Pass | 4.2.1 |   |
| 1407 | 40 | Yes | 2025-07-02 | 2026-01-15 | Pass | 4.2.1 |   |
| 1408 | 40 | No |   |   |   |   | Scheduled for fitting, summer 2026 |
| 1409 | 40 | Yes | 2025-07-15 | 2026-01-08 | Pass | 4.2.1 |   |
| 1410 | 40 | Yes | 2025-07-26 | 2026-01-13 | Pass | 4.2.0 |   |
| 1411 | 40 | No |   |   |   |   | Removed for parts, Dec 2025 |
| 1412 | 40 | Yes | 2025-07-26 | 2026-01-06 | Pass | 4.2.1 |   |
| 1413 | 40 | Yes | 2025-07-21 | 2026-01-14 | Pass | 4.2.1 |   |
| 1414 | 40 | Yes | 2025-09-06 | 2026-01-07 | Pass | 4.2.1 |   |
| 1415 | 40 | Yes | 2025-06-02 | 2026-01-07 | Pass | 4.2.0 |   |
| 1416 | 40 | Yes | 2025-07-07 | 2026-01-07 | Pass | 4.2.1 |   |
| 1417 | 40 | Yes | 2025-08-12 | 2026-01-07 | Pass | 4.2.1 |   |
| 1418 | 40 | Yes | 2025-07-07 | 2026-01-15 | Pass | 4.2.1 |   |
| 1419 | 40 | No |   |   |   |   | Scheduled for fitting, summer 2026 |
| 1420 | 40 | Yes | 2025-07-14 | 2026-01-08 | Pass | 4.2.0 |   |
| 1421 | 40 | Yes | 2025-06-13 | 2026-01-13 | Pass | 4.2.1 |   |
| 1422 | 40 | Yes | 2025-07-06 | 2026-01-08 | Pass | 4.2.1 |   |
| 1423 | 40 | Yes | 2025-06-12 | 2026-01-08 | Pass | 4.2.1 |   |
| 1424 | 40 | No |   |   |   |   | Scheduled for fitting, summer 2026 |
| 1601 | 60 | No |   |   |   |   | Three-door harness not yet purchased. FY2027 capital request. |
| 1602 | 60 | No |   |   |   |   | Three-door harness not yet purchased. FY2027 capital request. |
| 1603 | 60 | No |   |   |   |   | Three-door harness not yet purchased. FY2027 capital request. |
| 1604 | 60 | No |   |   |   |   | Three-door harness not yet purchased. FY2027 capital request. |
| 1605 | 60 | No |   |   |   |   | Three-door harness not yet purchased. FY2027 capital request. |

**Sheet: Work orders**

| Work order | Bus | Opened | Closed | Shop | Work done |
|---|---|---|---|---|---|
| 26-0288 | 1415 | 2026-02-26 | 2026-02-27 | Mechanical | Coolant leak, hose replaced |
| 26-0301 | 1404 | 2026-03-03 | 2026-03-03 | Electrical | Farebox would not probe. Data port cleaned. |
| 26-0317 | 1422 | 2026-03-05 | 2026-03-06 | Body | Mirror arm replaced, curb side |
| 26-0339 | 1407 | 2026-03-11 | 2026-03-11 | Electrical | Destination sign reset |
| 26-0341 | 1602 | 2026-03-11 | 2026-03-13 | Mechanical | Articulation joint inspection |
| 26-0344 | 1409 | 2026-03-13 | 2026-03-15 | Body | Minor collision. Front door header panel and rear door trim replaced, both doors adjusted. |
| 26-0352 | 1412 | 2026-03-17 | 2026-03-17 | Mechanical | Brake reline, rear axle |
| 26-0361 | 1420 | 2026-03-19 | 2026-03-19 | Electrical | HVAC blower relay |
| 26-0370 | 1406 | 2026-03-21 | 2026-03-23 | Body | Seat insert and grab rail, two places |
| 26-0383 | 1418 | 2026-03-23 | 2026-03-24 | Electrical | Farebox lid switch |
| 26-0397 | 1401 | 2026-03-31 | 2026-03-31 | Mechanical | Tire, curb side rear |
| 26-0417 | 1417 | 2026-04-06 |   | Electrical | Rear door counter lens found cracked during wash inspection. Part on order. |

## counter\_accuracy\_test\_2026-01.pdf

[Open the file](inputs/counter_accuracy_test_2026-01.pdf) · PDF, 3 KB

```
Genesee Shore Transit Authority - Vehicle Systems
Passenger counter accuracy test, January 2026
To: Deepa Ortiz, Chief Planning Officer
From: Dylan Barnes, Vehicle Systems
Date: February 3, 2026
Copies: Lori Hanson, David Palmer
What was done
Between January 12 and January 23, two checkers rode 118 weekday trips on seven 40-foot buses and
counted riders by hand at each door. Their counts were set against the counter records for the same trips
and against the farebox. The buses were chosen for convenience from those on the Monroe, Dewey and
Culver lines.
Results
Bus
Trips
Ons, by hand
Ons, counter
Offs, by hand
Offs, counter
Farebox
1402
18
311
312
311
298
262
1405
16
242
240
242
236
192
1407
17
245
244
245
236
203
1413
18
361
359
361
350
304
1416
15
336
334
336
327
284
1420
18
325
326
325
311
271
1423
16
321
320
321
309
270
All
118
2,141
2,135
2,141
2,067
1,786
Counter boardings were within 0.3 percent of the hand count. Alightings were 3.5 percent low, which is
usual where riders leave in a group. Counter boardings ran 18 to 25 percent above the farebox on every bus
tested.
Limits of the test
No articulated bus was tested, because none has counters. Routes 25 and 31 were not sampled. Hand
counts were made by one checker per door.
Next steps
I regard the counters as fit for planning use. These results are also meant to go into the benchmarking
package for the Federal Transit Administration. I have not started that package and expect to turn to it in the
summer, once the remaining 40-foot buses are fitted.
```

## dw\_data\_dictionary.xlsx

[Open the file](inputs/dw_data_dictionary.xlsx) · Excel workbook, 9 KB

**Sheet: Tables**

| Table | Grain | Source | Notes |
|---|---|---|---|
| dim\_route | Route | Scheduling system | Sandbox holds five routes |
| dim\_stop | Stop | Scheduling system | Stop 1000 is the Transit Center, all bays |
| dim\_signup | Signup | Scheduling system | A signup is one edition of the schedule |
| dim\_vehicle | Bus | Vehicle Systems |   |
| svc\_calendar | Service date | Service Planning | The service day runs from 4:00 a.m. to 3:59 a.m. local time |
| sch\_trip | Signup and trip | Scheduling system | Trip numbers are issued afresh at every signup. Includes trips added by dispatch (sched\_type ADD). |
| sch\_pattern\_stop | Signup, pattern and stop sequence | Scheduling system | Every stop on the pattern, in order |
| ops\_trip\_log | Service date and trip | Dispatch | One row per trip scheduled or added, with the bus that ran it |
| fct\_farebox\_trip | Service date and trip | Farebox vault | No row when the farebox did not probe. Boardings are put to the trip the rider boarded. |
| stg\_apc\_event | Door opening | On-board counters | One row each time the doors open at a stop. No record is written at a stop the bus passes. |
| ctl\_month\_close | Month | Revenue Accounting | Row present when the month is closed |
| mart\_route\_month | Month, route and day type | build\_route\_month.py | Read by two Finance scripts |

**Sheet: Columns**

| Table | Column | Type | Description |
|---|---|---|---|
| dim\_route | route\_no | INTEGER | Route number |
| dim\_route | route\_name | TEXT |   |
| dim\_route | garage | TEXT |   |
| dim\_stop | stop\_id | INTEGER | Stop number |
| dim\_stop | stop\_name | TEXT |   |
| dim\_signup | signup\_id | TEXT | W26, S26 |
| dim\_signup | start\_date | TEXT | First service date |
| dim\_signup | end\_date | TEXT | Last service date |
| dim\_signup | description | TEXT |   |
| dim\_vehicle | vehicle\_no | INTEGER | Bus number |
| dim\_vehicle | length\_ft | INTEGER | 40 or 60 (articulated) |
| dim\_vehicle | seats | INTEGER | Seats |
| dim\_vehicle | model\_year | INTEGER |   |
| svc\_calendar | service\_date | TEXT | YYYY-MM-DD |
| svc\_calendar | day\_type | TEXT | Weekday, Saturday or Sunday, from the calendar |
| svc\_calendar | sched\_operated | TEXT | Schedule run that day: WKD, SAT or SUN |
| svc\_calendar | note | TEXT | Entered by Service Planning |
| sch\_trip | signup\_id | TEXT |   |
| sch\_trip | trip\_id | INTEGER | Unique within the signup |
| sch\_trip | sched\_type | TEXT | WKD, SAT, SUN or ADD |
| sch\_trip | block\_id | INTEGER | All the trips one bus works in a day, in start-time order |
| sch\_trip | route\_no | INTEGER |   |
| sch\_trip | direction | TEXT | IB or OB |
| sch\_trip | pattern\_id | TEXT | Key to sch\_pattern\_stop with signup\_id |
| sch\_trip | start\_time | TEXT | HH:MM from the start of the service date. Hours pass 24 after midnight. |
| sch\_trip | end\_time | TEXT | As start\_time |
| sch\_trip | end\_ctl | TEXT | How the trip ends. L: layover; riders leave and the bus waits for its next departure. T: through-routed; the bus carries on as the next trip in the block and riders may stay aboard. |
| sch\_pattern\_stop | signup\_id | TEXT |   |
| sch\_pattern\_stop | pattern\_id | TEXT |   |
| sch\_pattern\_stop | stop\_seq | INTEGER | 1 at the first stop |
| sch\_pattern\_stop | stop\_id | INTEGER |   |
| sch\_pattern\_stop | cum\_dist\_ft | INTEGER | Distance from the first stop, feet |
| ops\_trip\_log | service\_date | TEXT |   |
| ops\_trip\_log | trip\_id | INTEGER |   |
| ops\_trip\_log | block\_id | INTEGER |   |
| ops\_trip\_log | vehicle\_no | INTEGER | Bus that ran the trip. A bus can be changed during the day. Empty when cancelled. |
| ops\_trip\_log | status | TEXT | OPERATED, CANCELLED or ADDED |
| ops\_trip\_log | reason | TEXT | For cancellations |
| fct\_farebox\_trip | service\_date | TEXT |   |
| fct\_farebox\_trip | trip\_id | INTEGER |   |
| fct\_farebox\_trip | boardings | INTEGER | Riders registered at the farebox |
| fct\_farebox\_trip | revenue\_cents | INTEGER |   |
| stg\_apc\_event | batch\_id | INTEGER | Upload batch. When a bus-day is uploaded again, the later batch replaces the earlier one. |
| stg\_apc\_event | vehicle\_no | INTEGER |   |
| stg\_apc\_event | event\_utc | TEXT | Time the doors opened, UTC |
| stg\_apc\_event | block\_id | INTEGER |   |
| stg\_apc\_event | trip\_id | INTEGER | Trip held by the on-board computer when the doors opened. The computer takes its first trip at pull-out, and moves on to the next trip when the bus pulls away from the end of the line. |
| stg\_apc\_event | stop\_seq | INTEGER | Stop sequence on the trip held |
| stg\_apc\_event | stop\_id | INTEGER |   |
| stg\_apc\_event | ons | INTEGER | Boardings counted |
| stg\_apc\_event | offs | INTEGER | Alightings counted |
| ctl\_month\_close | report\_month | TEXT | YYYY-MM |
| ctl\_month\_close | closed\_on | TEXT |   |
| ctl\_month\_close | closed\_by | TEXT |   |
| mart\_route\_month | report\_month | TEXT | YYYY-MM |
| mart\_route\_month | route\_no | INTEGER |   |
| mart\_route\_month | day\_type | TEXT |   |
| mart\_route\_month | service\_days | INTEGER | Days of that type in the month |
| mart\_route\_month | trips\_scheduled | INTEGER | Trips on the schedule operated, cancelled trips included, added trips left out |

… (3 more rows in the original file)

## fin\_board\_card.sql

[Open the file](inputs/fin_board_card.sql) · SQL code, 1 KB

```
-- fin_board_card.sql
-- Owner: Finance, Revenue Accounting (B. Perez)
-- Runs 05:35 daily. Stages the latest month for the Board scorecard.

CREATE TABLE IF NOT EXISTS fin_board_card (
    report_month     TEXT,
    route_no         INTEGER,
    day_type         TEXT,
    service_days     INTEGER,
    trips_scheduled  INTEGER,
    boardings        INTEGER,
    fare_revenue     REAL,
    loaded_at        TEXT
);

DELETE FROM fin_board_card;

INSERT INTO fin_board_card
SELECT *
  FROM mart_route_month
 WHERE report_month = (SELECT MAX(report_month) FROM mart_route_month);
```

## fin\_fare\_recovery.sql

[Open the file](inputs/fin_fare_recovery.sql) · SQL code, 1 KB

```
-- fin_fare_recovery.sql
-- Owner: Finance, Revenue Accounting (B. Perez)
-- Runs 05:30 daily after the warehouse load. Feeds the fare recovery page of
-- the monthly financial statements.

DROP TABLE IF EXISTS fin_fare_recovery;

CREATE TABLE fin_fare_recovery AS
SELECT report_month,
       SUM(boardings)                                   AS boardings,
       ROUND(SUM(fare_revenue), 2)                      AS fare_revenue,
       ROUND(SUM(fare_revenue) / SUM(boardings), 4)     AS revenue_per_boarding
  FROM mart_route_month
 GROUP BY report_month
 ORDER BY report_month;
```

## gsta\_dw\_sandbox.db

[Open the file](inputs/gsta_dw_sandbox.db) · SQLite database, 3.1 MB

**Table: dim\_route** (5 rows)

| route\_no | route\_name | garage |
|---|---|---|
| 7 | Monroe Avenue | East Main |
| 12 | Dewey Avenue | East Main |
| 18 | University-Culver | East Main |
| 25 | Thurston Road | East Main |
| 31 | East Ridge Crosstown | East Main |

**Table: dim\_stop** (86 rows)

| stop\_id | stop\_name |
|---|---|
| 1000 | Transit Center |
| 2101 | Main &amp; Clinton |
| 2104 | Monroe &amp; Chestnut |
| 2107 | Monroe &amp; Alexander |
| 2110 | Monroe &amp; Meigs |
| 2113 | Monroe &amp; Oxford |
| 2116 | Monroe &amp; Goodman |
| 2119 | Monroe &amp; Canterbury |
| 2122 | Monroe &amp; Field |
| 2125 | Monroe &amp; Culver |
| 2128 | Monroe &amp; Cobbs Hill |
| 2131 | Monroe &amp; Highland |
| 2134 | Monroe &amp; Glen Ellyn |
| 2137 | Monroe &amp; Twelve Corners |
| 2140 | Monroe &amp; Elmwood |

… (71 more rows in the original file)

**Table: dim\_signup** (2 rows)

| signup\_id | start\_date | end\_date | description |
|---|---|---|---|
| W26 | 2026-01-04 | 2026-03-21 | Winter 2026 signup |
| S26 | 2026-03-22 | 2026-06-20 | Spring 2026 signup |

**Table: dim\_vehicle** (29 rows)

| vehicle\_no | length\_ft | seats | model\_year |
|---|---|---|---|
| 1401 | 40 | 38 | 2017 |
| 1402 | 40 | 38 | 2017 |
| 1403 | 40 | 38 | 2017 |
| 1404 | 40 | 38 | 2017 |
| 1405 | 40 | 38 | 2017 |
| 1406 | 40 | 38 | 2017 |
| 1407 | 40 | 38 | 2017 |
| 1408 | 40 | 38 | 2017 |
| 1409 | 40 | 38 | 2017 |
| 1410 | 40 | 38 | 2017 |
| 1411 | 40 | 38 | 2017 |
| 1412 | 40 | 38 | 2017 |
| 1413 | 40 | 38 | 2020 |
| 1414 | 40 | 38 | 2020 |
| 1415 | 40 | 38 | 2020 |

… (14 more rows in the original file)

**Table: svc\_calendar** (31 rows)

| service\_date | day\_type | sched\_operated | note |
|---|---|---|---|
| 2026-03-01 | Sunday | SUN |   |
| 2026-03-02 | Weekday | WKD |   |
| 2026-03-03 | Weekday | WKD |   |
| 2026-03-04 | Weekday | WKD |   |
| 2026-03-05 | Weekday | WKD |   |
| 2026-03-06 | Weekday | WKD |   |
| 2026-03-07 | Saturday | SAT |   |
| 2026-03-08 | Sunday | SUN | Clocks forward 2:00 a.m. |
| 2026-03-09 | Weekday | WKD |   |
| 2026-03-10 | Weekday | WKD |   |
| 2026-03-11 | Weekday | WKD |   |
| 2026-03-12 | Weekday | SUN | Winter storm - Sunday schedule operated systemwide |
| 2026-03-13 | Weekday | WKD |   |
| 2026-03-14 | Saturday | SAT | St. Patrick's Day parade - 16 trips added, Routes 7 and 12 |
| 2026-03-15 | Sunday | SUN |   |

… (16 more rows in the original file)

**Table: sch\_trip** (1,358 rows)

| signup\_id | trip\_id | sched\_type | block\_id | route\_no | direction | pattern\_id | start\_time | end\_time | end\_ctl |
|---|---|---|---|---|---|---|---|---|---|
| S26 | 4001 | WKD | 1201 | 12 | IB | 12-IB | 04:54 | 05:32 | T |
| S26 | 4002 | WKD | 1201 | 7 | OB | 07-OB | 05:35 | 06:11 | L |
| S26 | 4003 | WKD | 1201 | 7 | IB | 07-IB | 06:24 | 07:00 | T |
| S26 | 4004 | WKD | 1201 | 12 | OB | 12-OB | 07:03 | 07:41 | L |
| S26 | 4005 | WKD | 1201 | 12 | IB | 12-IB | 07:54 | 08:32 | T |
| S26 | 4006 | WKD | 1201 | 7 | OB | 07-OB | 08:35 | 09:11 | L |
| S26 | 4007 | WKD | 1201 | 7 | IB | 07-IB | 09:24 | 10:00 | T |
| S26 | 4008 | WKD | 1201 | 12 | OB | 12-OB | 10:03 | 10:41 | L |
| S26 | 4009 | WKD | 1201 | 12 | IB | 12-IB | 10:54 | 11:32 | T |
| S26 | 4010 | WKD | 1201 | 7 | OB | 07-OB | 11:35 | 12:11 | L |
| S26 | 4011 | WKD | 1201 | 7 | IB | 07-IB | 12:24 | 13:00 | T |
| S26 | 4012 | WKD | 1201 | 12 | OB | 12-OB | 13:03 | 13:41 | L |
| S26 | 4013 | WKD | 1201 | 12 | IB | 12-IB | 13:54 | 14:32 | T |
| S26 | 4014 | WKD | 1201 | 7 | OB | 07-OB | 14:35 | 15:11 | L |
| S26 | 4015 | WKD | 1201 | 7 | IB | 07-IB | 15:24 | 16:00 | T |

… (1,343 more rows in the original file)

**Table: sch\_pattern\_stop** (348 rows)

| signup\_id | pattern\_id | stop\_seq | stop\_id | cum\_dist\_ft |
|---|---|---|---|---|
| S26 | 07-IB | 1 | 2155 | 0 |
| S26 | 07-IB | 2 | 2152 | 830 |
| S26 | 07-IB | 3 | 2149 | 1715 |
| S26 | 07-IB | 4 | 2146 | 3390 |
| S26 | 07-IB | 5 | 2143 | 5540 |
| S26 | 07-IB | 6 | 2140 | 6730 |
| S26 | 07-IB | 7 | 2137 | 8695 |
| S26 | 07-IB | 8 | 2131 | 13005 |
| S26 | 07-IB | 9 | 2128 | 14080 |
| S26 | 07-IB | 10 | 2125 | 15695 |
| S26 | 07-IB | 11 | 2122 | 18340 |
| S26 | 07-IB | 12 | 2119 | 19860 |
| S26 | 07-IB | 13 | 2116 | 22320 |
| S26 | 07-IB | 14 | 2113 | 24755 |
| S26 | 07-IB | 15 | 2110 | 29020 |

… (333 more rows in the original file)

**Table: ops\_trip\_log** (8,642 rows)

| service\_date | trip\_id | block\_id | vehicle\_no | status | reason |
|---|---|---|---|---|---|
| 2026-03-01 | 4515 | 5201 | 1405 | OPERATED |   |
| 2026-03-01 | 4516 | 5202 | 1402 | OPERATED |   |
| 2026-03-01 | 4517 | 5203 | 1417 | OPERATED |   |
| 2026-03-01 | 4518 | 5204 | 1416 | OPERATED |   |
| 2026-03-01 | 4519 | 5201 | 1405 | OPERATED |   |
| 2026-03-01 | 4520 | 5202 | 1402 | OPERATED |   |
| 2026-03-01 | 4521 | 5203 | 1417 | OPERATED |   |
| 2026-03-01 | 4522 | 5204 | 1416 | OPERATED |   |
| 2026-03-01 | 4523 | 5201 | 1405 | OPERATED |   |
| 2026-03-01 | 4524 | 5202 | 1402 | OPERATED |   |
| 2026-03-01 | 4525 | 5203 | 1417 | OPERATED |   |
| 2026-03-01 | 4526 | 5204 | 1416 | OPERATED |   |
| 2026-03-01 | 4527 | 5201 | 1405 | OPERATED |   |
| 2026-03-01 | 4528 | 5202 | 1402 | OPERATED |   |
| 2026-03-01 | 4529 | 5203 | 1417 | OPERATED |   |

… (8,627 more rows in the original file)

**Table: fct\_farebox\_trip** (8,428 rows)

| service\_date | trip\_id | boardings | revenue\_cents |
|---|---|---|---|
| 2026-03-01 | 4515 | 14 | 1400 |
| 2026-03-01 | 4516 | 12 | 1255 |
| 2026-03-01 | 4517 | 13 | 1310 |
| 2026-03-01 | 4518 | 12 | 1210 |
| 2026-03-01 | 4519 | 9 | 920 |
| 2026-03-01 | 4520 | 9 | 940 |
| 2026-03-01 | 4521 | 17 | 1635 |
| 2026-03-01 | 4522 | 10 | 1000 |
| 2026-03-01 | 4523 | 12 | 1165 |
| 2026-03-01 | 4524 | 6 | 620 |
| 2026-03-01 | 4525 | 13 | 1265 |
| 2026-03-01 | 4526 | 14 | 1385 |
| 2026-03-01 | 4527 | 12 | 1210 |
| 2026-03-01 | 4528 | 10 | 1050 |
| 2026-03-01 | 4529 | 2 | 190 |

… (8,413 more rows in the original file)

**Table: stg\_apc\_event** (54,341 rows)

| batch\_id | vehicle\_no | event\_utc | block\_id | trip\_id | stop\_seq | stop\_id | ons | offs |
|---|---|---|---|---|---|---|---|---|
| 88101 | 1401 | 2026-03-01 12:22:24 | 6501 | 4634 | 6 | 2722 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 12:27:02 | 6501 | 4634 | 8 | 2716 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 12:36:24 | 6501 | 4634 | 12 | 2704 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 12:41:51 | 6501 | 4634 | 13 | 2701 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 12:44:05 | 6501 | 4634 | 14 | 1000 | 0 | 4 |
| 88101 | 1401 | 2026-03-01 13:09:30 | 6501 | 4634 | 14 | 1000 | 2 | 0 |
| 88101 | 1401 | 2026-03-01 13:29:09 | 6501 | 4649 | 7 | 2716 | 0 | 1 |
| 88101 | 1401 | 2026-03-01 13:41:10 | 6501 | 4649 | 12 | 2731 | 0 | 1 |
| 88101 | 1401 | 2026-03-01 13:46:25 | 6501 | 4649 | 14 | 2737 | 0 | 0 |
| 88101 | 1401 | 2026-03-01 14:16:14 | 6501 | 4635 | 3 | 2731 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 14:17:08 | 6501 | 4635 | 4 | 2728 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 14:26:09 | 6501 | 4635 | 7 | 2719 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 14:28:00 | 6501 | 4635 | 8 | 2716 | 0 | 1 |
| 88101 | 1401 | 2026-03-01 14:31:53 | 6501 | 4635 | 10 | 2710 | 1 | 0 |
| 88101 | 1401 | 2026-03-01 14:37:55 | 6501 | 4635 | 12 | 2704 | 0 | 1 |

… (54,326 more rows in the original file)

**Table: ctl\_month\_close** (2 rows)

| report\_month | closed\_on | closed\_by |
|---|---|---|
| 2026-01 | 2026-02-11 | B. Perez |
| 2026-02 | 2026-03-11 | B. Perez |

**Table: mart\_route\_month** (30 rows)

| report\_month | route\_no | day\_type | service\_days | trips\_scheduled | boardings | fare\_revenue | loaded\_at |
|---|---|---|---|---|---|---|---|
| 2026-01 | 7 | Weekday | 21 | 1995 | 38841 | 39017.9 | 2026-02-06 05:10:22 |
| 2026-01 | 7 | Saturday | 5 | 250 | 2731 | 2705.55 | 2026-02-06 05:10:22 |
| 2026-01 | 7 | Sunday | 5 | 220 | 1882 | 1886.26 | 2026-02-06 05:10:22 |
| 2026-01 | 12 | Weekday | 21 | 1995 | 25454 | 25472.2 | 2026-02-06 05:10:22 |
| 2026-01 | 12 | Saturday | 5 | 250 | 2018 | 2021.06 | 2026-02-06 05:10:22 |
| 2026-01 | 12 | Sunday | 5 | 220 | 1324 | 1331.07 | 2026-02-06 05:10:22 |
| 2026-01 | 18 | Weekday | 21 | 1197 | 12157 | 12203.1 | 2026-02-06 05:10:22 |
| 2026-01 | 18 | Saturday | 5 | 175 | 1554 | 1572.45 | 2026-02-06 05:10:22 |
| 2026-01 | 18 | Sunday | 5 | 155 | 909 | 932.98 | 2026-02-06 05:10:22 |
| 2026-01 | 25 | Weekday | 21 | 1071 | 7737 | 7856.88 | 2026-02-06 05:10:22 |
| 2026-01 | 25 | Saturday | 5 | 165 | 1188 | 1186.22 | 2026-02-06 05:10:22 |
| 2026-01 | 25 | Sunday | 5 | 145 | 648 | 646.67 | 2026-02-06 05:10:22 |
| 2026-01 | 31 | Weekday | 21 | 693 | 9269 | 9308.33 | 2026-02-06 05:10:22 |
| 2026-01 | 31 | Saturday | 5 | 75 | 557 | 555.92 | 2026-02-06 05:10:22 |
| 2026-01 | 31 | Sunday | 5 | 65 | 573 | 564.74 | 2026-02-06 05:10:22 |

… (15 more rows in the original file)

## runbook\_route\_month.txt

[Open the file](inputs/runbook_route_month.txt) · text, 1 KB

```
RUNBOOK - build_route_month.py
Data Warehouse, Genesee Shore Transit Authority          Last revised 2025-11-04

Purpose      Monthly ridership and fare revenue by route and day type.
Schedule     Nightly at 05:10 for the current month and, until it is closed,
             the month before. Started by the scheduler, not by hand.
Platform     Production and sandbox hold the same tables. The sandbox is a
             SQLite file; Python 3.11 or later. pandas and numpy are installed
             on the scheduler host. Nothing else may be assumed.

Command      python build_route_month.py --db <database> --month YYYY-MM

Exit codes   0  built
             2  nothing built (no trips for the month)
             other  failed; the on-call analyst is paged

After it     05:30  fin_fare_recovery.sql   (Finance)
             05:35  fin_board_card.sql      (Finance)
             Finance owns both scripts. Changes go through Betty Perez.

Month close  Finance enters a row in ctl_month_close when a month is closed.
             Closed months have been reported to the Board.

Sandbox      gsta_dw_sandbox.db was cut from production on 2026-04-13.
             It holds Routes 7, 12, 18, 25 and 31 only. Trip log, farebox and
             counter data are for March 2026. mart_route_month holds January
             and February as production built them.

Contact      Data Warehouse on-call, dw-oncall@gsta-transit.org
```
