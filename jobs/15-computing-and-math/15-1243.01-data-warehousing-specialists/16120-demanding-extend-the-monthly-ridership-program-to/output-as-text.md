# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_route\_month.py

[Open the file](output/build_route_month.py) · Python code, 33 KB

```
#!/usr/bin/env python3
"""
build_route_month.py

Builds the monthly ridership tables for one month:

  mart_route_month         farebox boardings and revenue by route and day type.
                           Finance reads this table. Its columns and its figures
                           are exactly what they were before CR-2026-041.
  mart_route_month_apc     counter-based ridership by route and day type.
  rpt_route_month          view: the two tables above side by side, one row per
                           month, route and day type. Report writers use this.
  mart_stop_profile        boardings, alightings and load by stop.
  mart_trip_load           how full each scheduled trip gets.

Usage:  python build_route_month.py --db gsta_dw_sandbox.db --month 2026-03

Exit codes:  0 built
             2 nothing built (no trips for the month, or the month is closed)
             other: failed, and the database is left as it was

Change history
  2021-08-17  P. Kennedy   First version, replaces the Crystal report.
  2023-02-06  P. Kennedy   Trips added by dispatch no longer counted as scheduled.
  2024-09-30  P. Kennedy   Schedule joined through dim_signup (trip numbers are
                           reissued at each signup).
  2026-04-17  Minh         CR-2026-041. Ridership, passenger miles and loads from the
                           automatic passenger counters. Closed months are left alone.

How the counter figures are made (CR-2026-041)
  1  Upload.   A bus-day uploaded twice keeps its latest batch only. Event times
               are UTC; they are turned into local time and then into the service
               day, which runs 4:00 a.m. to 3:59 a.m.
  2  Trip.     The on-board computer holds the old trip until the bus pulls away
               from the end of the line. Riders who board there are therefore
               recorded at the last stop of the old trip. They are moved to the
               first stop of the next trip the bus ran.
  3  Run.      A run is the trips a bus makes between two layovers: it starts and
               ends empty. Where a trip is through-routed (end_ctl T) riders stay
               aboard, so on and off counts only balance over the whole run.
  4  Screen.   A run is accepted when it is complete, its ons and offs are within
               15 percent, and the bus passed two checks for the whole day: ons
               and offs within 15 percent, and no fewer ons than the farebox took.
  5  Load.     Ons are never changed. Offs are scaled over the run so that they
               add up to the ons, and can never exceed the riders aboard.
  6  Expand.   A trip without an accepted count is given its own farebox
               boardings times the counter-to-farebox ratio of accepted trips on
               the same route, day type and time band. Stops and loads follow the
               pattern of the accepted trips.
"""
import argparse
import datetime as dt
import sqlite3
import sys
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

LOCAL_TZ = ZoneInfo("America/New_York")
SERVICE_DAY_START_H = 4        # service day runs 4:00 a.m. to 3:59 a.m.
MAX_IMBALANCE = 0.15           # R2
MIN_STOP_TRIPS = 5             # R6
MIN_RATIO_TRIPS = 20           # accepted trips wanted behind a farebox ratio
FEET_PER_MILE = 5280.0
PEAK_BANDS = ("AM Peak", "PM Peak")
PEAK_STANDARD, OFFPEAK_STANDARD = 1.25, 1.00          # R7
NORMAL_SCHEDULE = {"Weekday": "WKD", "Saturday": "SAT", "Sunday": "SUN"}
SCHED_DAY_TYPE = {v: k for k, v in NORMAL_SCHEDULE.items()}

# Farebox build, unchanged from the 2024-09-30 version.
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

# fin_board_card.sql copies mart_route_month with SELECT *. A column added to that
# table stops the Finance script, so the new columns have a table of their own.
SQL_DDL = [
    """
CREATE TABLE IF NOT EXISTS mart_route_month_apc (
    report_month     TEXT    NOT NULL,
    route_no         INTEGER NOT NULL,
    day_type         TEXT    NOT NULL,
    typical_days     INTEGER,   -- days behind avg_daily_upt (NTD: atypical days left out)
    trips_operated   INTEGER,   -- added trips included, cancelled trips left out
    trips_observed   INTEGER,   -- trips with an accepted counter record
    upt_counted      INTEGER,   -- part of upt counted directly; the rest is estimated
    upt              INTEGER,   -- unlinked passenger trips, all trips operated
    pmt              REAL,      -- passenger miles, all trips operated
    avg_daily_upt    REAL,      -- average over typical days
    loaded_at        TEXT,
    PRIMARY KEY (report_month, route_no, day_type)
)""",
    """
CREATE TABLE IF NOT EXISTS mart_stop_profile (
    report_month     TEXT    NOT NULL,
    signup_id        TEXT    NOT NULL,
    route_no         INTEGER NOT NULL,
    direction        TEXT    NOT NULL,
    day_type         TEXT    NOT NULL,
    time_band        TEXT    NOT NULL,
    stop_seq         INTEGER NOT NULL,  -- 0: boardings of the band not published by stop
    stop_id          INTEGER,
    stop_name        TEXT,
    trips_operated   INTEGER,
    trips_observed   INTEGER,
    trips_observed_typical INTEGER,     -- accepted trips behind the averages
    month_ons        INTEGER,
    avg_daily_ons    REAL,
    avg_daily_offs   REAL,
    avg_load         REAL,
    publish_status   TEXT,  -- PUBLISHED, MONTH ONLY, WITHHELD or NOT BY STOP
    loaded_at        TEXT,
    PRIMARY KEY (report_month, signup_id, route_no, direction, day_type, time_band, stop_seq)
)""",
    """
CREATE TABLE IF NOT EXISTS mart_trip_load (
    report_month     TEXT    NOT NULL,
    signup_id        TEXT    NOT NULL,
    trip_id          INTEGER NOT NULL,
    route_no         INTEGER,
    direction        TEXT,
    day_type         TEXT,
    block_id         INTEGER,
    start_time       TEXT,
    time_band        TEXT,
    days_operated    INTEGER,
    days_observed    INTEGER,
    days_operated_60ft INTEGER, -- days run by an articulated bus
    avg_peak_load    REAL,      -- average over typical observed days
    max_peak_load    INTEGER,
    days_over_standard INTEGER,
    pct_over_standard  REAL,    -- share of days_observed, 0 to 100
    est_avg_peak_load  REAL,    -- typical days operated; uncounted days estimated (farebox)
    est_avg_pct_of_standard REAL,       -- the same loads against the standard of each day's bus
    est_days_over_standard INTEGER,     -- typical days, counted and estimated
    evidence         TEXT,      -- COUNTED (5 days or more), FEW DAYS (1 to 4), NOT COUNTED
    loaded_at        TEXT,
    PRIMARY KEY (report_month, signup_id, trip_id)
)""",
    """
CREATE VIEW IF NOT EXISTS rpt_route_month AS
SELECT m.report_month, m.route_no, m.day_type, m.service_days, m.trips_scheduled,
       m.boardings, m.fare_revenue,
       a.trips_operated, a.trips_observed, a.upt, a.pmt, a.avg_daily_upt,
       a.typical_days, a.upt_counted, m.loaded_at
  FROM mart_route_month m
  LEFT JOIN mart_route_month_apc a
         ON a.report_month = m.report_month
        AND a.route_no = m.route_no AND a.day_type = m.day_type""",
]


# --------------------------------------------------------------------------- input

def parse_args(argv):
    p = argparse.ArgumentParser(description="Build the monthly ridership tables for one month.")
    p.add_argument("--db", required=True, help="path to the warehouse database")
    p.add_argument("--month", required=True, help="report month, YYYY-MM")
    a = p.parse_args(argv)
    try:
        dt.datetime.strptime(a.month, "%Y-%m")
    except ValueError:
        p.error("--month must be YYYY-MM")
    return a


def time_band(minutes):
    """Band of a scheduled start, in minutes from the start of the service date."""
    for limit, name in ((360, "Early"), (540, "AM Peak"), (900, "Midday"),
                        (1110, "PM Peak"), (1320, "Evening")):
        if minutes < limit:
            return name
    return "Night"


def read_trips(con, month):
    """Every trip operated in the month, in the order each bus ran them."""
    t = pd.read_sql_query("""
        SELECT l.service_date, l.trip_id, l.vehicle_no, l.status, s.signup_id, c.day_type,
               t.sched_type, t.block_id, t.route_no, t.direction,
               t.pattern_id, t.start_time, t.end_ctl, v.seats, v.length_ft,
               f.boardings AS farebox
          FROM ops_trip_log l
          JOIN svc_calendar c ON c.service_date = l.service_date
          JOIN dim_signup s   ON l.service_date BETWEEN s.start_date AND s.end_date
          JOIN sch_trip t     ON t.signup_id = s.signup_id AND t.trip_id = l.trip_id
          LEFT JOIN dim_vehicle v ON v.vehicle_no = l.vehicle_no
          LEFT JOIN fct_farebox_trip f
                              ON f.service_date = l.service_date AND f.trip_id = l.trip_id
         WHERE substr(l.service_date, 1, 7) = ? AND l.status IN ('OPERATED', 'ADDED')
        """, con, params=(month,))
    t["farebox"] = t["farebox"].astype(float)
    hhmm = t["start_time"].str.split(":", expand=True).astype(int)
    t["start_min"] = hhmm[0] * 60 + hhmm[1]
    t["time_band"] = t["start_min"].map(time_band)
    t = t.sort_values(["service_date", "vehicle_no", "start_min", "trip_id"]).reset_index(drop=True)
    t["row"] = t.index
    bus_day = t.groupby(["service_date", "vehicle_no"])
    t["next_row"] = bus_day["row"].shift(-1)
    same_block = bus_day["block_id"].shift(1).eq(t["block_id"])
    through = bus_day["end_ctl"].shift(1).eq("T") & same_block
    t["run"] = (~through).cumsum()             # trips run without emptying the bus
    return t


def typical_days(con, month):
    """Service dates that count toward daily averages.

    The National Transit Database leaves atypical days out of the averages: days on
    which the regular schedule was not run, and days with extra service for an
    event. The second kind is a day with added trips and a calendar note; trips
    dispatch adds on an ordinary day do not make the day atypical.
    """
    c = pd.read_sql_query("""
        SELECT c.service_date, c.day_type, c.sched_operated, c.note, s.signup_id,
               EXISTS (SELECT 1 FROM ops_trip_log l
                        WHERE l.service_date = c.service_date AND l.status = 'ADDED') AS added
          FROM svc_calendar c
          JOIN dim_signup s ON c.service_date BETWEEN s.start_date AND s.end_date
         WHERE substr(c.service_date, 1, 7) = ?
           AND EXISTS (SELECT 1 FROM ops_trip_log l WHERE l.service_date = c.service_date)
        """, con, params=(month,))
    noted = c["note"].fillna("").str.strip().ne("")
    c["typical"] = (c["sched_operated"].eq(c["day_type"].map(NORMAL_SCHEDULE))
                    & ~(c["added"].eq(1) & noted))
    return c


def read_events(con, month):
    """Door openings of the month: latest upload of each bus-day, service date added."""
    first = dt.date.fromisoformat(month + "-01")
    following = (first + dt.timedelta(days=32)).replace(day=1)
    e = pd.read_sql_query("""
        SELECT batch_id, vehicle_no, event_utc, trip_id, stop_seq, ons, offs
          FROM stg_apc_event
         WHERE event_utc >= ? AND event_utc < ?
        """, con, params=(str(first), str(following + dt.timedelta(days=2))))
    local = (pd.to_datetime(e["event_utc"], utc=True).dt.tz_convert(LOCAL_TZ)
             .dt.tz_localize(None))
    e["service_date"] = ((local - pd.Timedelta(hours=SERVICE_DAY_START_H))
                         .dt.strftime("%Y-%m-%d"))
    e = e[e["service_date"].str[:7] == month]
    latest = e.groupby(["vehicle_no", "service_date"])["batch_id"].transform("max")
    return e[e["batch_id"] == latest]


# ------------------------------------------------------------------------ counters

def imbalance(ons, offs):
    """Difference of ons and offs as a share of the larger figure."""
    larger = np.maximum(ons, offs)
    return (np.abs(ons - offs) / larger.where(larger > 0)).fillna(0.0)


def count_stops(trips, events, pattern):
    """Ons and offs at every stop of every trip that has counter records.

    Returns one row per trip and stop, stops the bus passed included, and the
    number of records that match no trip in the log.
    """
    e = events.merge(trips[["service_date", "trip_id", "vehicle_no", "row", "next_row",
                            "signup_id", "pattern_id"]],
                     on=["service_date", "trip_id", "vehicle_no"], how="inner")
    unmatched = len(events) - len(e)
    e = e.merge(pattern.groupby(["signup_id", "pattern_id"], as_index=False)
                .agg(last_seq=("stop_seq", "max")), on=["signup_id", "pattern_id"])
    at_end = e["stop_seq"] == e["last_seq"]

    offs = e[["row", "stop_seq", "offs"]]
    moved = at_end & e["next_row"].notna()      # boarded at the end of the line: next trip
    ons = pd.DataFrame({"row": np.where(moved, e["next_row"], e["row"]).astype("int64"),
                        "stop_seq": np.where(moved, 1, e["stop_seq"]),
                        "ons": e["ons"]})
    seen = e.loc[at_end, "row"].unique()        # the bus always opens at the end of the line

    s = (trips.loc[trips["row"].isin(e["row"].unique()), ["row", "run", "signup_id", "pattern_id"]]
         .merge(pattern, on=["signup_id", "pattern_id"]))
    s = (s.merge(ons.groupby(["row", "stop_seq"], as_index=False).sum(), how="left",
                 on=["row", "stop_seq"])
          .merge(offs.groupby(["row", "stop_seq"], as_index=False).sum(), how="left",
                 on=["row", "stop_seq"]))
    s[["ons", "offs"]] = s[["ons", "offs"]].fillna(0).astype("int64")
    return s.sort_values(["row", "stop_seq"]).reset_index(drop=True), set(seen), unmatched


def screen(trips, stops, seen):
    """Mark the trips whose counter record is accepted. Returns the bus-day findings."""
    per_trip = stops.groupby("row")[["ons", "offs"]].sum()
    t = trips.join(per_trip, on="row")
    t["complete"] = t["row"].isin(seen)

    bd = t[t["ons"].notna()].copy()
    bd["ons_f"] = bd["ons"].where(bd["farebox"].notna())
    bd = bd.groupby(["service_date", "vehicle_no"], as_index=False).agg(
        trips=("row", "size"), ons=("ons", "sum"), offs=("offs", "sum"),
        ons_f=("ons_f", "sum"), farebox=("farebox", "sum"))
    bd["reason"] = ""
    bd.loc[bd["ons_f"] < bd["farebox"], "reason"] = "fewer ons than the farebox"
    bd.loc[imbalance(bd["ons"], bd["offs"]) > MAX_IMBALANCE, "reason"] = "ons and offs do not balance"
    t = t.merge(bd[["service_date", "vehicle_no", "reason"]], how="left",
                on=["service_date", "vehicle_no"])

    run = t.groupby("run").agg(ons=("ons", "sum"), offs=("offs", "sum"), whole=("complete", "all"))
    run["balanced"] = imbalance(run["ons"], run["offs"]) <= MAX_IMBALANCE
    t = t.join(run[["whole", "balanced"]], on="run")
    t["accepted"] = t["whole"] & t["balanced"] & t["reason"].eq("")
    return t, bd


def loads(stops, trips):
    """Adjust the offs and work out the load leaving each stop, accepted runs only."""
    s = stops[stops["row"].isin(trips.loc[trips["accepted"], "row"])].copy()
    run = s.groupby("run")
    cum_ons, cum_offs = run["ons"].cumsum(), run["offs"].cumsum()
    total_ons, total_offs = run["ons"].transform("sum"), run["offs"].transform("sum")
    aboard_or_left = cum_ons - s["ons"]          # everyone who boarded before this stop
    scaled = np.floor(cum_offs * total_ons / total_offs.where(total_offs > 0) + 0.5).fillna(0)
    left = np.minimum(scaled, aboard_or_left)    # nobody can leave who has not boarded
    last = ~s["run"].duplicated(keep="last")
    left = left.where(~last, total_ons).astype("int64")   # the bus empties at the layover
    s["offs_adj"] = left - left.groupby(s["run"]).shift(1, fill_value=0)
    s["load"] = cum_ons - left
    return s


# ----------------------------------------------------------------------- expansion

def fill_by_level(t, numerator, denominator, levels, min_trips):
    """Ratio of two sums over accepted trips, from the narrowest level with enough trips."""
    use = t[t["accepted"] & t[numerator].notna() & t[denominator].notna()]
    out = pd.Series(np.nan, index=t.index)
    for i, keys in enumerate(levels):
        if not keys:
            total = use[denominator].sum()
            r = pd.Series(use[numerator].sum() / total if total > 0 else np.nan, index=t.index)
        else:
            g = use.groupby(keys).agg(a=(numerator, "sum"), b=(denominator, "sum"),
                                      n=(numerator, "size"))
            enough = min_trips if i < len(levels) - 1 else 1
            g = g[(g["n"] >= enough) & (g["b"] > 0)]
            r = t[keys].merge((g["a"] / g["b"]).rename("r").reset_index(),
                              on=keys, how="left")["r"].set_axis(t.index)
        out = out.fillna(r)
    return out


def estimate_boardings(t):
    """Boardings of every trip operated: the count where accepted, an estimate elsewhere."""
    t["ratio"] = fill_by_level(t, "ons", "farebox",
                               [["route_no", "day_type", "time_band"],
                                ["route_no", "day_type"], ["route_no"], []], MIN_RATIO_TRIPS)
    est = t["ons"].where(t["accepted"]).astype(float)
    est = est.fillna(t["farebox"] * t["ratio"])
    # Farebox did not probe: the same trip on its other days, then similar trips.
    for keys in (["signup_id", "trip_id", "day_type"],
                 ["service_date", "route_no", "direction", "time_band"],
                 ["service_date", "route_no", "direction"],
                 ["route_no", "direction", "day_type", "time_band"],
                 ["route_no", "day_type"], ["route_no"]):
        est = est.fillna(est.groupby([t[k] for k in keys]).transform("mean"))
    t["upt"] = est
    return t


CELL = ["signup_id", "route_no", "direction", "day_type", "time_band"]


def stop_rates(s, cells):
    """Ons, offs and load per boarding at each stop, with fallbacks for thin cells.

    For each cell: the accepted trips of the cell itself when there are at least
    MIN_STOP_TRIPS of them; otherwise those of the same signup, route and direction
    on the same day type, and then on any day.
    """
    parts, todo = [], cells[CELL].drop_duplicates()
    for keys in (CELL, CELL[:4], CELL[:3]):
        g = s.groupby(keys)
        n = g["row"].nunique().rename("n")
        base = g["ons"].sum().rename("base")
        r = s.groupby(keys + ["stop_seq"])[["ons", "offs_adj", "load"]].sum().reset_index()
        r = r.join(n, on=keys).join(base, on=keys)
        need = MIN_STOP_TRIPS if len(keys) > 3 else 1
        r = r[(r["n"] >= need) & (r["base"] > 0)]
        for c in ("ons", "offs_adj", "load"):
            r[c] = r[c] / r["base"]
        hit = todo.merge(r.drop(columns=["n", "base"]), on=keys)
        parts.append(hit)
        done = pd.MultiIndex.from_frame(hit[CELL])
        todo = todo[~pd.MultiIndex.from_frame(todo[CELL]).isin(done)]
    return pd.concat(parts, ignore_index=True)


def expand_stops(t, s, cells, pattern):
    """Ons, offs and load at each stop summed over every trip operated.

    Accepted trips count as they are; the boardings of the other trips are spread
    over the stops in the way of the accepted ones.
    """
    out = (cells[CELL + ["pattern_id"]]
           .merge(pattern, on=["signup_id", "pattern_id"]))
    counted = s.groupby(CELL + ["stop_seq"], as_index=False)[["ons", "offs_adj", "load"]].sum()
    out = out.merge(counted, on=CELL + ["stop_seq"], how="left")
    rest = (t[~t["accepted"]].groupby(CELL, as_index=False)["upt"].sum()
            .rename(columns={"upt": "rest"}))
    out = out.merge(rest, on=CELL, how="left")
    out = out.merge(stop_rates(s, cells), on=CELL + ["stop_seq"], how="left", suffixes=("", "_r"))
    out["rest"] = out["rest"].fillna(0.0)
    for c in ("ons", "offs_adj", "load"):
        add = (out["rest"] * out[c + "_r"]).where(out["rest"] > 0, 0.0)
        out[c] = out[c].fillna(0.0) + add
    return out


def round_to_total(values, total):
    """Whole numbers that add up to total, each within one of its own value."""
    low = np.floor(values.to_numpy(dtype=float))
    short = int(total - low.sum())
    order = np.argsort(-(values.to_numpy(dtype=float) - low), kind="stable")
    low[order[:max(short, 0)]] += 1
    return low.astype("int64")


# ------------------------------------------------------------------------- results

def miles(t, stop_sums):
    """Passenger miles by route and day type: load times distance to the next stop.

    Trips for which no stop pattern exists yet (the first days of a month) are taken
    at the miles per boarding of the rest of the route.
    """
    d = stop_sums.sort_values(CELL + ["stop_seq"])
    to_next = d.groupby(CELL)["cum_dist_ft"].shift(-1) - d["cum_dist_ft"]
    pm = d["load"] * to_next.fillna(0.0) / FEET_PER_MILE
    c = t.groupby(CELL)["upt"].sum(min_count=1).rename("upt").reset_index()
    c = c.join(pm.groupby([d[k] for k in CELL]).agg(lambda x: x.sum(skipna=False)).rename("pmt"),
               on=CELL)
    known = c["pmt"].notna() & c["upt"].notna()
    k = c[known].groupby("route_no")[["pmt", "upt"]].sum()
    rate = c["route_no"].map(k["pmt"] / k["upt"].where(k["upt"] > 0))
    if k["upt"].sum() > 0:
        rate = rate.fillna(k["pmt"].sum() / k["upt"].sum())
    c["pmt"] = c["pmt"].where(known, c["upt"] * rate)
    return c.groupby(["route_no", "day_type"])["pmt"].sum(min_count=1)


def route_rows(t, cal, stop_sums):
    keys = ["route_no", "day_type"]
    t = t.assign(counted=t["ons"].where(t["accepted"]), typ=t["upt"].where(t["typical"]))
    r = t.groupby(keys).agg(trips_operated=("row", "size"), trips_observed=("accepted", "sum"),
                            upt_counted=("counted", "sum"), upt=("upt", "sum"),
                            typ=("typ", "sum"), known=("upt", "count")).reset_index()
    r.loc[r["known"] == 0, ["upt", "typ"]] = np.nan     # no counter record to build on
    r["upt"] = np.floor(r["upt"] + 0.5)
    days = cal[cal["typical"]].groupby("day_type").size()
    r["typical_days"] = r["day_type"].map(days).fillna(0).astype("int64")
    r["avg_daily_upt"] = (r["typ"] / r["typical_days"].where(r["typical_days"] > 0)).round(1)
    r = r.join(miles(t, stop_sums), on=keys)
    r["pmt"] = r["pmt"].round(1)
    return r


def stop_rows(t, s, cells, cal, pattern, stop_sums, routes):
    """The stop profile, with the figures of thin cells held back (R6)."""
    n = t.groupby(CELL).agg(trips_operated=("row", "size"), trips_observed=("accepted", "sum"),
                            cell_ons=("upt", lambda x: x.sum(min_count=1)))
    typ = t[t["typical"]]
    n_typ = typ.groupby(CELL).agg(typ_operated=("row", "size"),
                                  trips_observed_typical=("accepted", "sum"))
    avg = expand_stops(typ, s[s["row"].isin(typ["row"])], cells, pattern)
    days = (cal[cal["typical"]].groupby(["signup_id", "day_type"]).size().rename("days"))

    p = (stop_sums[CELL + ["stop_seq", "stop_id", "ons"]]
         .merge(avg[CELL + ["stop_seq", "ons", "offs_adj", "load"]], on=CELL + ["stop_seq"],
                suffixes=("", "_typ"))
         .join(n, on=CELL).join(n_typ, on=CELL).join(days, on=["signup_id", "day_type"]))
    p["trips_observed_typical"] = p["trips_observed_typical"].fillna(0).astype("int64")
    p["avg_daily_ons"] = (p["ons_typ"] / p["days"]).round(2)
    p["avg_daily_offs"] = (p["offs_adj"] / p["days"]).round(2)
    p["avg_load"] = (p["load"] / p["typ_operated"]).round(2)

    month_ok = p["trips_observed"] >= MIN_STOP_TRIPS
    avg_ok = p["trips_observed_typical"] >= MIN_STOP_TRIPS
    p["publish_status"] = np.select([month_ok & avg_ok, month_ok], ["PUBLISHED", "MONTH ONLY"],
                                    "WITHHELD")
    p.loc[~avg_ok, ["avg_daily_ons", "avg_daily_offs", "avg_load"]] = np.nan

    # Boardings of a withheld band go on one line for the whole band, so that the
    # stop table still adds up to the route table.
    held = (p.loc[~month_ok, CELL + ["trips_operated", "trips_observed",
                                     "trips_observed_typical", "cell_ons"]]
            .drop_duplicates(subset=CELL).assign(stop_seq=0, publish_status="NOT BY STOP"))
    p["month_ons"] = p["ons"].where(month_ok)
    held["month_ons"] = held["cell_ons"]
    p = pd.concat([p, held], ignore_index=True)

    total = routes.set_index(["route_no", "day_type"])["upt"]
    for key, part in p[p["month_ons"].notna()].groupby(["route_no", "day_type"]):
        p.loc[part.index, "month_ons"] = round_to_total(part["month_ons"], total[key])
    return p


def trip_rows(con, month, t, s):
    """How full each scheduled trip gets."""
    t = t.join(s.groupby("row")["load"].max().rename("peak"), on="row")
    t["standard"] = t["seats"] * np.where(t["time_band"].isin(PEAK_BANDS),
                                          PEAK_STANDARD, OFFPEAK_STANDARD)
    t["over"] = t["peak"] > t["standard"]
    share = fill_by_level(t, "peak", "ons", [["route_no", "direction", "day_type", "time_band"],
                                             ["route_no", "direction"], ["route_no"], []],
                          MIN_RATIO_TRIPS)
    est = t["peak"].fillna(t["upt"] * share)
    t["est_peak"] = est.where(t["typical"])
    t["est_pct"] = 100.0 * t["est_peak"] / t["standard"]
    t["est_over"] = t["est_peak"] > t["standard"]
    t["peak_typ"] = t["peak"].where(t["typical"])
    t["long"] = t["length_ft"] == 60

    r = t[t["status"] != "ADDED"].groupby(["signup_id", "trip_id"]).agg(
        days_operated=("row", "size"), days_observed=("accepted", "sum"),
        days_operated_60ft=("long", "sum"), avg_peak_load=("peak_typ", "mean"),
        max_peak_load=("peak", "max"), days_over_standard=("over", "sum"),
        est_avg_peak_load=("est_peak", "mean"), est_avg_pct_of_standard=("est_pct", "mean"),
        est_days_over_standard=("est_over", "sum"))
    trips = pd.read_sql_query("""
        SELECT DISTINCT s.signup_id, t.trip_id, t.route_no, t.direction, t.sched_type,
               t.block_id, t.start_time
          FROM ops_trip_log l
          JOIN dim_signup s ON l.service_date BETWEEN s.start_date AND s.end_date
          JOIN sch_trip t   ON t.signup_id = s.signup_id AND t.trip_id = l.trip_id
         WHERE substr(l.service_date, 1, 7) = ? AND l.status <> 'ADDED'
         ORDER BY s.signup_id, t.trip_id""", con, params=(month,))
    r = trips.join(r, on=["signup_id", "trip_id"])
    counts = ["days_operated", "days_observed", "days_operated_60ft"]
    r[counts] = r[counts].fillna(0).astype("int64")      # cancelled every day
    r["day_type"] = r["sched_type"].map(SCHED_DAY_TYPE)
    r["time_band"] = r["start_time"].map(lambda x: time_band(int(x[:-3]) * 60 + int(x[-2:])))
    seen = r["days_observed"] > 0
    r["days_over_standard"] = r["days_over_standard"].where(seen)    # unknown, not zero
    r["pct_over_standard"] = (100.0 * r["days_over_standard"]
                              / r["days_observed"].where(seen)).round(1)
    r["est_days_over_standard"] = r["est_days_over_standard"].where(r["est_avg_peak_load"].notna())
    r["evidence"] = np.select([r["days_observed"] >= 5, seen], ["COUNTED", "FEW DAYS"],
                              "NOT COUNTED")
    for c in ("avg_peak_load", "est_avg_peak_load", "est_avg_pct_of_standard"):
        r[c] = r[c].round(1)
    return r


def store(con, table, rows, month, loaded_at):
    """Replace the month's rows of one table."""
    cols = [c[1] for c in con.execute(f"PRAGMA table_info({table})")]
    rows = rows.assign(report_month=month, loaded_at=loaded_at)[cols]
    whole = {c[1] for c in con.execute(f"PRAGMA table_info({table})") if c[2] == "INTEGER"}
    values = [[None if pd.isna(v) else int(v) if c in whole else
               float(v) if isinstance(v, (float, np.floating)) else v
               for c, v in zip(cols, line)]
              for line in rows.itertuples(index=False, name=None)]
    con.execute(f"DELETE FROM {table} WHERE report_month = ?", (month,))
    con.executemany(f"INSERT INTO {table} ({', '.join(cols)}) "
                    f"VALUES ({', '.join('?' * len(cols))})", values)


def build_counter_tables(con, month, loaded_at):
    """Everything CR-2026-041 adds. Returns lines for the run log."""
    trips = read_trips(con, month)
    cal = typical_days(con, month)
    pattern = pd.read_sql_query("""
        SELECT p.signup_id, p.pattern_id, p.stop_seq, p.stop_id, p.cum_dist_ft
          FROM sch_pattern_stop p ORDER BY 1, 2, 3""", con)
    stops, seen, unmatched = count_stops(trips, read_events(con, month), pattern)
    t, bus_days = screen(trips, stops, seen)
    t = t.merge(cal[["service_date", "typical"]], on="service_date", how="left")
    t = estimate_boardings(t)
    s = loads(stops, t).merge(t[["row"] + CELL[1:]], on="row")

    cells = t[CELL + ["pattern_id"]].drop_duplicates()
    stop_sums = expand_stops(t, s, cells, pattern)
    routes = route_rows(t, cal, stop_sums)
    profile = stop_rows(t, s, cells, cal, pattern, stop_sums, routes)
    names = pd.read_sql_query("SELECT stop_id, stop_name FROM dim_stop", con)
    profile = (profile.merge(names, on="stop_id", how="left")
               .sort_values(CELL + ["stop_seq"]))

    store(con, "mart_route_month_apc", routes, month, loaded_at)
    store(con, "mart_stop_profile", profile, month, loaded_at)
    store(con, "mart_trip_load", trip_rows(con, month, t, s), month, loaded_at)

    log = [f"Trips operated {len(t)}, with a counter record {int(t['complete'].sum())}, "
           f"accepted {int(t['accepted'].sum())}"]
    if unmatched:
        log.append(f"Counter records that match no trip in the log, left out: {unmatched}")
    odd = cal[~cal["typical"]]
    log += [f"Left out of daily averages: {d} {n or ''}".rstrip()
            for d, n in zip(odd["service_date"], odd["note"].fillna(""))]
    for (bus, reason), g in bus_days[bus_days["reason"] != ""].groupby(["vehicle_no", "reason"]):
        log.append(f"Counter rejected: bus {int(bus)}, {len(g)} days from "
                   f"{g['service_date'].min()} to {g['service_date'].max()}, {reason}")
    return log


def main(argv=None):
    a = parse_args(argv)
    con = sqlite3.connect(a.db, isolation_level=None)    # one transaction, opened below
    cur = con.cursor()

    n = cur.execute("SELECT COUNT(*) FROM ops_trip_log WHERE substr(service_date, 1, 7) = ?",
                    (a.month,)).fetchone()[0]
    if n == 0:
        con.close()
        print(f"No trips in ops_trip_log for {a.month}; nothing built.", file=sys.stderr)
        return 2

    loaded_at = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cur.execute("BEGIN IMMEDIATE")           # takes the lock before the close is checked
    try:
        closed = cur.execute("SELECT closed_on FROM ctl_month_close WHERE report_month = ?",
                             (a.month,)).fetchone()
        if closed:
            cur.execute("ROLLBACK")
            con.close()
            print(f"{a.month} was closed on {closed[0]}; nothing built.", file=sys.stderr)
            return 2
        for ddl in SQL_DDL:
            cur.execute(ddl)
        cur.execute("DELETE FROM mart_route_month WHERE report_month = ?", (a.month,))
        cur.execute(SQL_BUILD, {"month": a.month, "loaded_at": loaded_at})
        log = build_counter_tables(con, a.month, loaded_at)
        cur.execute("COMMIT")
    except BaseException:
        if con.in_transaction:
            cur.execute("ROLLBACK")
        raise

    for r in cur.execute("""SELECT route_no, day_type, trips_scheduled, boardings, fare_revenue
                              FROM mart_route_month WHERE report_month = ?
                             ORDER BY route_no, day_type""", (a.month,)):
        print("%4d  %-9s %6d %8d %12.2f" % r)
    print()
    print("Counter figures: route, day type, trips operated, observed, upt, pmt, avg daily upt")
    for r in cur.execute("""SELECT route_no, day_type, trips_operated, trips_observed,
                                   upt, pmt, avg_daily_upt
                              FROM mart_route_month_apc WHERE report_month = ?
                             ORDER BY route_no, day_type""", (a.month,)):
        print("%4d  %-9s %6d %6d %8s %10s %8s" % tuple("-" if v is None else v for v in r))
    for line in log:
        print(line)
    con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## gsta\_dw\_sandbox.db

[Open the file](output/gsta_dw_sandbox.db) · SQLite database, 4.1 MB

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

**Table: mart\_route\_month** (45 rows)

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

… (30 more rows in the original file)

**Table: mart\_route\_month\_apc** (15 rows)

| report\_month | route\_no | day\_type | typical\_days | trips\_operated | trips\_observed | upt\_counted | upt | pmt | avg\_daily\_upt | loaded\_at |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03 | 7 | Saturday | 3 | 208 | 162 | 2418 | 3135 | 14207.1 | 664.5 | 2026-12-12 23:14:08 |
| 2026-03 | 7 | Sunday | 5 | 219 | 160 | 1818 | 2404 | 10676.8 | 480.9 | 2026-12-12 23:14:08 |
| 2026-03 | 7 | Weekday | 21 | 2022 | 895 | 17635 | 46643 | 209264 | 2198.5 | 2026-12-12 23:14:08 |
| 2026-03 | 12 | Saturday | 3 | 208 | 162 | 1837 | 2377 | 8374.6 | 506.8 | 2026-12-12 23:14:08 |
| 2026-03 | 12 | Sunday | 5 | 219 | 160 | 1315 | 1731 | 6354.9 | 346.2 | 2026-12-12 23:14:08 |
| 2026-03 | 12 | Weekday | 21 | 2022 | 895 | 13035 | 34138 | 125028 | 1607.4 | 2026-12-12 23:14:08 |
| 2026-03 | 18 | Saturday | 3 | 138 | 77 | 780 | 1262 | 3862.1 | 311.5 | 2026-12-12 23:14:08 |
| 2026-03 | 18 | Sunday | 5 | 151 | 103 | 761 | 1102 | 3193.3 | 220.4 | 2026-12-12 23:14:08 |
| 2026-03 | 18 | Weekday | 21 | 1216 | 861 | 10474 | 14381 | 43488.4 | 672.8 | 2026-12-12 23:14:08 |
| 2026-03 | 25 | Saturday | 3 | 130 | 105 | 859 | 1031 | 2515.4 | 266.7 | 2026-12-12 23:14:08 |
| 2026-03 | 25 | Sunday | 5 | 142 | 87 | 496 | 819 | 2120.2 | 163.9 | 2026-12-12 23:14:08 |
| 2026-03 | 25 | Weekday | 21 | 1069 | 584 | 5419 | 9683 | 23892.3 | 454.5 | 2026-12-12 23:14:08 |
| 2026-03 | 31 | Saturday | 3 | 58 | 11 | 110 | 573 | 1835.2 | 139.9 | 2026-12-12 23:14:08 |
| 2026-03 | 31 | Sunday | 5 | 63 | 33 | 329 | 637 | 2044.8 | 127.3 | 2026-12-12 23:14:08 |
| 2026-03 | 31 | Weekday | 21 | 701 | 457 | 6634 | 10216 | 32347.5 | 480.3 | 2026-12-12 23:14:08 |

**Table: mart\_stop\_profile** (5,152 rows)

| report\_month | signup\_id | route\_no | direction | day\_type | time\_band | stop\_seq | stop\_id | stop\_name | trips\_operated | trips\_observed | trips\_observed\_typical | month\_ons | avg\_daily\_ons | avg\_daily\_offs | avg\_load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 0 |   |   | 3 | 2 | 2 | 54 |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 1 | 2155 | Pittsford Loop | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 2 | 2152 | Monroe &amp; French | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 3 | 2149 | Monroe &amp; Clover | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 4 | 2146 | Monroe &amp; Westfall | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 5 | 2143 | Monroe &amp; Edgewood | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 6 | 2140 | Monroe &amp; Elmwood | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 7 | 2137 | Monroe &amp; Twelve Corners | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 8 | 2131 | Monroe &amp; Highland | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 9 | 2128 | Monroe &amp; Cobbs Hill | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 10 | 2125 | Monroe &amp; Culver | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 11 | 2122 | Monroe &amp; Field | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 12 | 2119 | Monroe &amp; Canterbury | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 13 | 2116 | Monroe &amp; Goodman | 3 | 2 | 2 |   |   |   |   |
| 2026-03 | S26 | 7 | IB | Saturday | AM Peak | 14 | 2113 | Monroe &amp; Oxford | 3 | 2 | 2 |   |   |   |   |

… (5,137 more rows and more columns in the original file)

**Table: mart\_trip\_load** (1,342 rows)

| report\_month | signup\_id | trip\_id | route\_no | direction | day\_type | block\_id | start\_time | time\_band | days\_operated | days\_observed | days\_operated\_60ft | avg\_peak\_load | max\_peak\_load | days\_over\_standard | pct\_over\_standard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03 | S26 | 4001 | 12 | IB | Weekday | 1201 | 04:54 | Early | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4002 | 7 | OB | Weekday | 1201 | 05:35 | Early | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4003 | 7 | IB | Weekday | 1201 | 06:24 | AM Peak | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4004 | 12 | OB | Weekday | 1201 | 07:03 | AM Peak | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4005 | 12 | IB | Weekday | 1201 | 07:54 | AM Peak | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4006 | 7 | OB | Weekday | 1201 | 08:35 | AM Peak | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4007 | 7 | IB | Weekday | 1201 | 09:24 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4008 | 12 | OB | Weekday | 1201 | 10:03 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4009 | 12 | IB | Weekday | 1201 | 10:54 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4010 | 7 | OB | Weekday | 1201 | 11:35 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4011 | 7 | IB | Weekday | 1201 | 12:24 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4012 | 12 | OB | Weekday | 1201 | 13:03 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4013 | 12 | IB | Weekday | 1201 | 13:54 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4014 | 7 | OB | Weekday | 1201 | 14:35 | Midday | 7 | 0 | 7 |   |   |   |   |
| 2026-03 | S26 | 4015 | 7 | IB | Weekday | 1201 | 15:24 | PM Peak | 7 | 0 | 7 |   |   |   |   |

… (1,327 more rows and more columns in the original file)

## release\_note\_CR-2026-041.docx

[Open the file](output/release_note_CR-2026-041.docx) · Word document, 40 KB

**To:** Deepa Ortiz, Chief Planning Officer **From:** Minh, Data Warehouse **Date:** April 17, 2026  
**Copies:** Lori Hanson, Silvia Stone, Winona Kelly, David Palmer, Betty Perez, Dylan Barnes

The change is ready. I recommend that you approve it for service planning and scheduling. **The new figures must not be used for the March federal report**, because the Federal Transit Administration (FTA) has not approved our counters for that purpose; as of February 3, Mr. Barnes had not started the request. Finance’s scripts and figures are unchanged. The figures here cover the five routes in the sandbox.

#### Decisions for you

1.  **Approve the release for planning and scheduling,** including the changes to the requirements listed at the end.

2.  **Keep the farebox as the source of the federal report due April 30,** and decide whether Mr. Barnes should begin the FTA approval package now and not in the summer. The new figures cannot be reported until the FTA approves it.

3.  **Send checkers to count the articulated-bus trips on Routes 7 and 12 before the September signup is settled.** These buses have no counters, and they run some of the fullest trips (blocks 1201, 1203, 1252 and 1254). Without a hand count, Scheduling has only farebox estimates for them.

#### March 2026 results

| **Route**               | **Trips operated** | **Trips counted** | **Boardings (new)** | **Boardings (farebox)** | **Passenger miles** | **Average weekday** | **Average Saturday** | **Average Sunday** |
|-------------------------|--------------------|-------------------|---------------------|-------------------------|---------------------|---------------------|----------------------|--------------------|
| 7 Monroe Avenue         | 2,449              | 1,217             | 52,182              | 42,898                  | 234,148             | 2,199               | 665                  | 481                |
| 12 Dewey Avenue         | 2,449              | 1,217             | 38,246              | 29,793                  | 139,758             | 1,607               | 507                  | 346                |
| 18 University-Culver    | 1,505              | 1,041             | 16,745              | 14,670                  | 50,544              | 673                 | 312                  | 220                |
| 25 Thurston Road        | 1,341              | 776               | 11,533              | 8,994                   | 28,528              | 455                 | 267                  | 164                |
| 31 East Ridge Crosstown | 822                | 501               | 11,426              | 10,041                  | 36,228              | 480                 | 140                  | 127                |
| **Five routes**         | **8,566**          | **4,752**         | **130,132**         | **106,396**             | **489,205**         | **5,414**           | **1,889**            | **1,339**          |

New boardings are 22 percent above the farebox because the counters see riders the farebox misses. This is a change of method, not growth, so please do not compare March with earlier months. Daily averages leave out March 12 (storm, Sunday schedule) and March 14 (parade, added trips), as the federal definitions require. The monthly totals include both days.

#### What each team needs to know

**Scheduling (Ms. Kelly).** No trip passes the load standard regularly. Of 4,748 trip-days counted, five passed it, each on a different trip. These spring weekday trips need attention first. September will bring new trip numbers, so please go by block and time.

| **Trip**                                     | **Standard (riders)** | **Highest load, days counted**            | **Highest load, all 7 weekdays (estimate)** | **Action**                                   |
|----------------------------------------------|-----------------------|-------------------------------------------|---------------------------------------------|----------------------------------------------|
| **4119**, Route 7 inbound 14:24, block 1205  | 38                    | Average 33.5, top 40; over on 1 of 2 days | Average 32; over on 3 days                  | First candidate for relief                   |
| **4093**, Route 7 inbound 13:54, block 1204  | 38                    | Average 26, top 34; over on 0 of 4 days   | Average 29; over on 0 days                  | Watch; the winter 13:50 trip reached 41 once |
| **4014**, Route 7 outbound 14:35, block 1201 | 57 (articulated)      | Never counted                             | Average 42; over on 0 days                  | Count by hand; too full for a 40-foot bus    |
| **4003**, Route 7 inbound 06:24, block 1201  | 71 (articulated)      | Never counted                             | Average 49; over on 0 days                  | Count by hand; too full for a 40-foot bus    |

A blank load means “not counted”, not “empty”: 69 of the 329 spring weekday trips were never counted. The percentage over standard is a share of the days counted, often fewer than five. The April and May tables will give a firmer list before September.

**Service Planning (Ms. Stone).** The weekday stop profile for Routes 7 and 12 is ready to use, except Route 7 outbound before 06:00, which only articulated buses ran. Spring weekends are mostly withheld (31 of 41 time-band groups) because the spring signup had only one Saturday and two Sundays in March; use the winter weekends, or wait for April. Please compare signups by stop number: Route 7 lost Monroe & Glen Ellyn in spring, so the later stops moved up one place. City schools were closed on two of the seven spring weekdays. About 42 percent of boardings on these two routes were counted directly; the rest are estimates.

**Federal reporting (Mr. Palmer).** The new figures are not ready for your report. Please use farebox boardings from the production database, as before; the sandbox holds only five routes. In March 138 of the 8,566 trips have no farebox record and count as zero in that total, so please make your usual allowance for missing trips.

**Finance (Ms. Perez).** Both scripts ran unaltered and gave exactly what they give with today’s program: March farebox boardings 106,396 and revenue \$107,339.80. Once you close March on April 22, the program will not rebuild it.

**Vehicle Systems (Mr. Barnes).** Two counters are faulty, and I rejected their records. **Bus 1409** has missed riders at both doors since it returned from body repair (March 16 on); its count is a third below its own farebox. **Bus 1417** has missed about half its alightings since March 12, well before the April 6 work order. Separately, working buses sent no records at all on 14 bus-days.

#### How the monthly totals are made

- **Counted trips** (4,752 of 8,566, or 55 percent) enter the totals as counted. Boardings are never changed. Alightings, which the counters undercount slightly, are raised by 2.6 percent overall so that every bus ends its run empty.

- **Other trips** are given their own farebox boardings, multiplied by the ratio of counter to farebox on counted trips of the same route, day type and time band. A trip with no farebox record takes the average of the same trip on other days, or of similar trips.

- **Stops, loads and miles** of the other trips follow the pattern of counted trips in the same signup, direction, day type and time band, or a wider group where fewer than five were counted.

I did not simply average the counted trips. The busiest trips run on buses without counters, and the total would have come out 9 percent low (about 118,000, not 130,132). As a check, I hid the counts of a fifth of the counted trips at a time and estimated them this way; the estimates came within 0.1 percent of the counts overall. The method assumes that riders on articulated buses use the farebox as riders on other buses do. Those buses carry an estimated 27 percent of boardings, and the hand count in decision 3 would test this.

#### Requirements met differently

| **Requirement**                                                            | **What was done instead**                                                                                                                                                                                                       | **What it changes**                                                                                                                                                                                                                                                                |
|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R2 Screening: reject a trip if ons and offs differ by over 15 percent      | The test is applied to the whole run between layovers, after boardings at the end of the line are moved to the trip the riders took. Each bus must also pass two daily checks: ons against offs, and ons not below the farebox. | As written, the rule would have rejected 85 percent of March records, most of them sound, because end-of-line boardings are recorded on the trip before and riders stay aboard between Routes 7 and 12. It would also have passed much of bus 1409, taking 5 percent off Route 25. |
| R5 Daily averages: federal definitions                                     | March 14 is left out for all five routes, although trips were added only on Routes 7 and 12. I read the federal rule as applying to the whole day.                                                                              | Saturday averages rest on three days. Weekday averages rest on 21 and Sunday averages on five.                                                                                                                                                                                     |
| R6 Stops: hide figures from fewer than five trips, yet add up to the route | Figures are held by direction, day type and time band within each signup. A group with fewer than five counted trips shows blanks by stop. Its boardings are on one line, numbered stop 0.                                      | 104 of 290 groups are withheld, with 3.4 percent of boardings. The tables add up exactly. Averages are blank in 8 more groups.                                                                                                                                                     |
| Section 3.1: new columns in mart_route_month                               | The new columns are in a separate table. The view rpt_route_month shows old and new together.                                                                                                                                   | Added to the old table, they would stop fin_board_card.sql (R8). Report writers should read rpt_route_month.                                                                                                                                                                       |
| R9 Federal report                                                          | Not met; see decision 2.                                                                                                                                                                                                        | The March report stays on the farebox.                                                                                                                                                                                                                                             |

## route\_month\_2026-03.csv

[Open the file](output/route_month_2026-03.csv) · CSV table, 2 KB

| report\_month | route\_no | day\_type | service\_days | trips\_scheduled | boardings | fare\_revenue | trips\_operated | trips\_observed | upt | pmt | avg\_daily\_upt | typical\_days | upt\_counted | loaded\_at |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03 | 7 | Saturday | 4 | 200 | 2658 | 2673.3 | 208 | 162 | 3135 | 14207.1 | 664.5 | 3 | 2418 | 2026-12-12 23:14:08 |
| 2026-03 | 7 | Sunday | 5 | 220 | 2031 | 2041.4 | 219 | 160 | 2404 | 10676.8 | 480.9 | 5 | 1818 | 2026-12-12 23:14:08 |
| 2026-03 | 7 | Weekday | 22 | 2039 | 38209 | 38537.6 | 2022 | 895 | 46643 | 209264.0 | 2198.5 | 21 | 17635 | 2026-12-12 23:14:08 |
| 2026-03 | 12 | Saturday | 4 | 200 | 1925 | 1947.2 | 208 | 162 | 2377 | 8374.6 | 506.8 | 3 | 1837 | 2026-12-12 23:14:08 |
| 2026-03 | 12 | Sunday | 5 | 220 | 1371 | 1377.15 | 219 | 160 | 1731 | 6354.9 | 346.2 | 5 | 1315 | 2026-12-12 23:14:08 |
| 2026-03 | 12 | Weekday | 22 | 2039 | 26497 | 26799.1 | 2022 | 895 | 34138 | 125028.1 | 1607.4 | 21 | 13035 | 2026-12-12 23:14:08 |
| 2026-03 | 18 | Saturday | 4 | 138 | 1149 | 1158.6 | 138 | 77 | 1262 | 3862.1 | 311.5 | 3 | 780 | 2026-12-12 23:14:08 |
| 2026-03 | 18 | Sunday | 5 | 151 | 923 | 929.9 | 151 | 103 | 1102 | 3193.3 | 220.4 | 5 | 761 | 2026-12-12 23:14:08 |
| 2026-03 | 18 | Weekday | 22 | 1228 | 12598 | 12698.3 | 1216 | 861 | 14381 | 43488.4 | 672.8 | 21 | 10474 | 2026-12-12 23:14:08 |
| 2026-03 | 25 | Saturday | 4 | 132 | 820 | 825.4 | 130 | 105 | 1031 | 2515.4 | 266.7 | 3 | 859 | 2026-12-12 23:14:08 |
| 2026-03 | 25 | Sunday | 5 | 145 | 590 | 593.65 | 142 | 87 | 819 | 2120.2 | 163.9 | 5 | 496 | 2026-12-12 23:14:08 |
| 2026-03 | 25 | Weekday | 22 | 1086 | 7584 | 7631.7 | 1069 | 584 | 9683 | 23892.3 | 454.5 | 21 | 5419 | 2026-12-12 23:14:08 |
| 2026-03 | 31 | Saturday | 4 | 59 | 499 | 504.95 | 58 | 11 | 573 | 1835.2 | 139.9 | 3 | 110 | 2026-12-12 23:14:08 |
| 2026-03 | 31 | Sunday | 5 | 63 | 563 | 566.3 | 63 | 33 | 637 | 2044.8 | 127.3 | 5 | 329 | 2026-12-12 23:14:08 |
| 2026-03 | 31 | Weekday | 22 | 706 | 8979 | 9055.25 | 701 | 457 | 10216 | 32347.5 | 480.3 | 21 | 6634 | 2026-12-12 23:14:08 |

## stop\_profile\_2026-03.csv

[Open the file](output/stop_profile_2026-03.csv) · CSV table, 539 KB

| report\_month | signup\_id | route\_no | direction | day\_type | time\_band | stop\_seq | stop\_id | stop\_name | trips\_operated | trips\_observed | trips\_observed\_typical | month\_ons | avg\_daily\_ons | avg\_daily\_offs | avg\_load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 1 | 2155 | Pittsford Loop | 9 | 8 | 6 | 18 | 6.5 | 0.0 | 2.17 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 2 | 2152 | Monroe &amp; French | 9 | 8 | 6 | 36 | 13.5 | 1.0 | 6.33 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 3 | 2149 | Monroe &amp; Clover | 9 | 8 | 6 | 2 | 1.0 | 0.0 | 6.67 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 4 | 2146 | Monroe &amp; Westfall | 9 | 8 | 6 | 26 | 10.0 | 1.5 | 9.5 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 5 | 2143 | Monroe &amp; Edgewood | 9 | 8 | 6 | 1 | 0.0 | 0.0 | 9.5 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 6 | 2140 | Monroe &amp; Elmwood | 9 | 8 | 6 | 9 | 2.5 | 0.5 | 10.17 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 7 | 2137 | Monroe &amp; Twelve Corners | 9 | 8 | 6 | 12 | 4.0 | 0.5 | 11.33 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 8 | 2134 | Monroe &amp; Glen Ellyn | 9 | 8 | 6 | 9 | 3.0 | 0.0 | 12.33 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 9 | 2131 | Monroe &amp; Highland | 9 | 8 | 6 | 21 | 6.0 | 0.5 | 14.17 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 10 | 2128 | Monroe &amp; Cobbs Hill | 9 | 8 | 6 | 7 | 1.5 | 0.5 | 14.5 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 11 | 2125 | Monroe &amp; Culver | 9 | 8 | 6 | 0 | 0.0 | 0.5 | 14.33 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 12 | 2122 | Monroe &amp; Field | 9 | 8 | 6 | 1 | 0.5 | 1.5 | 14.0 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 13 | 2119 | Monroe &amp; Canterbury | 9 | 8 | 6 | 7 | 2.0 | 1.0 | 14.33 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 14 | 2116 | Monroe &amp; Goodman | 9 | 8 | 6 | 0 | 0.0 | 2.0 | 13.67 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 15 | 2113 | Monroe &amp; Oxford | 9 | 8 | 6 | 1 | 0.0 | 0.5 | 13.5 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 16 | 2110 | Monroe &amp; Meigs | 9 | 8 | 6 | 2 | 1.0 | 0.5 | 13.67 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 17 | 2107 | Monroe &amp; Alexander | 9 | 8 | 6 | 7 | 2.5 | 0.0 | 14.5 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 18 | 2104 | Monroe &amp; Chestnut | 9 | 8 | 6 | 0 | 0.0 | 0.5 | 14.33 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 19 | 2101 | Main &amp; Clinton | 9 | 8 | 6 | 12 | 5.0 | 1.5 | 15.5 |
| 2026-03 | W26 | 7 | IB | Saturday | AM Peak | 20 | 1000 | Transit Center | 9 | 8 | 6 | 0 | 0.0 | 31.0 | 5.17 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 1 | 2155 | Pittsford Loop | 12 | 11 | 8 | 13 | 4.5 | 0.0 | 1.12 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 2 | 2152 | Monroe &amp; French | 12 | 11 | 8 | 21 | 7.5 | 0.0 | 3.0 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 3 | 2149 | Monroe &amp; Clover | 12 | 11 | 8 | 4 | 1.5 | 0.0 | 3.38 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 4 | 2146 | Monroe &amp; Westfall | 12 | 11 | 8 | 16 | 6.5 | 1.0 | 4.75 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 5 | 2143 | Monroe &amp; Edgewood | 12 | 11 | 8 | 3 | 1.5 | 0.0 | 5.12 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 6 | 2140 | Monroe &amp; Elmwood | 12 | 11 | 8 | 9 | 3.5 | 0.5 | 5.88 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 7 | 2137 | Monroe &amp; Twelve Corners | 12 | 11 | 8 | 7 | 1.5 | 1.5 | 5.88 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 8 | 2134 | Monroe &amp; Glen Ellyn | 12 | 11 | 8 | 5 | 2.0 | 0.0 | 6.38 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 9 | 2131 | Monroe &amp; Highland | 12 | 11 | 8 | 10 | 3.0 | 1.5 | 6.75 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 10 | 2128 | Monroe &amp; Cobbs Hill | 12 | 11 | 8 | 3 | 1.0 | 0.0 | 7.0 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 11 | 2125 | Monroe &amp; Culver | 12 | 11 | 8 | 2 | 1.0 | 0.0 | 7.25 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 12 | 2122 | Monroe &amp; Field | 12 | 11 | 8 | 4 | 1.0 | 1.0 | 7.25 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 13 | 2119 | Monroe &amp; Canterbury | 12 | 11 | 8 | 3 | 1.5 | 0.5 | 7.5 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 14 | 2116 | Monroe &amp; Goodman | 12 | 11 | 8 | 2 | 1.0 | 0.5 | 7.62 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 15 | 2113 | Monroe &amp; Oxford | 12 | 11 | 8 | 3 | 1.0 | 0.0 | 7.88 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 16 | 2110 | Monroe &amp; Meigs | 12 | 11 | 8 | 2 | 1.0 | 0.5 | 8.0 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 17 | 2107 | Monroe &amp; Alexander | 12 | 11 | 8 | 10 | 2.0 | 1.0 | 8.25 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 18 | 2104 | Monroe &amp; Chestnut | 12 | 11 | 8 | 0 | 0.0 | 0.5 | 8.12 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 19 | 2101 | Main &amp; Clinton | 12 | 11 | 8 | 7 | 1.5 | 2.5 | 7.88 |
| 2026-03 | W26 | 7 | IB | Saturday | Evening | 20 | 1000 | Transit Center | 12 | 11 | 8 | 0 | 0.0 | 15.0 | 4.12 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 1 | 2155 | Pittsford Loop | 28 | 23 | 16 | 85 | 18.5 | 0.0 | 2.31 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 2 | 2152 | Monroe &amp; French | 28 | 23 | 16 | 118 | 28.0 | 1.0 | 5.69 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 3 | 2149 | Monroe &amp; Clover | 28 | 23 | 16 | 14 | 3.5 | 0.0 | 6.12 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 4 | 2146 | Monroe &amp; Westfall | 28 | 23 | 16 | 62 | 12.5 | 1.5 | 7.5 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 5 | 2143 | Monroe &amp; Edgewood | 28 | 23 | 16 | 1 | 0.5 | 0.0 | 7.56 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 6 | 2140 | Monroe &amp; Elmwood | 28 | 23 | 16 | 36 | 11.0 | 1.5 | 8.75 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 7 | 2137 | Monroe &amp; Twelve Corners | 28 | 23 | 16 | 70 | 20.5 | 0.5 | 11.25 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 8 | 2134 | Monroe &amp; Glen Ellyn | 28 | 23 | 16 | 16 | 3.5 | 1.5 | 11.5 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 9 | 2131 | Monroe &amp; Highland | 28 | 23 | 16 | 36 | 8.5 | 3.0 | 12.19 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 10 | 2128 | Monroe &amp; Cobbs Hill | 28 | 23 | 16 | 14 | 3.5 | 1.5 | 12.44 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 11 | 2125 | Monroe &amp; Culver | 28 | 23 | 16 | 16 | 2.5 | 0.5 | 12.69 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 12 | 2122 | Monroe &amp; Field | 28 | 23 | 16 | 17 | 3.0 | 1.5 | 12.88 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 13 | 2119 | Monroe &amp; Canterbury | 28 | 23 | 16 | 32 | 5.5 | 6.5 | 12.75 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 14 | 2116 | Monroe &amp; Goodman | 28 | 23 | 16 | 7 | 1.5 | 2.0 | 12.69 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 15 | 2113 | Monroe &amp; Oxford | 28 | 23 | 16 | 14 | 1.5 | 1.0 | 12.75 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 16 | 2110 | Monroe &amp; Meigs | 28 | 23 | 16 | 12 | 1.0 | 2.5 | 12.56 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 17 | 2107 | Monroe &amp; Alexander | 28 | 23 | 16 | 30 | 7.0 | 6.0 | 12.69 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 18 | 2104 | Monroe &amp; Chestnut | 28 | 23 | 16 | 5 | 0.0 | 0.5 | 12.62 |
| 2026-03 | W26 | 7 | IB | Saturday | Midday | 19 | 2101 | Main &amp; Clinton | 28 | 23 | 16 | 32 | 6.5 | 7.5 | 12.5 |

… (5,093 more rows and more columns in the original file)

## trip\_loads\_2026-03.csv

[Open the file](output/trip_loads_2026-03.csv) · CSV table, 142 KB

| report\_month | signup\_id | trip\_id | route\_no | direction | day\_type | block\_id | start\_time | time\_band | days\_operated | days\_observed | days\_operated\_60ft | avg\_peak\_load | max\_peak\_load | days\_over\_standard | pct\_over\_standard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03 | W26 | 4001 | 7 | IB | Weekday | 1201 | 06:20 | AM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4002 | 7 | IB | Weekday | 1202 | 06:50 | AM Peak | 13 | 8 | 0 | 25.1 | 32 | 0 | 0.0 |
| 2026-03 | W26 | 4003 | 7 | IB | Weekday | 1203 | 07:20 | AM Peak | 14 | 2 | 11 | 40.5 | 45 | 0 | 0.0 |
| 2026-03 | W26 | 4004 | 7 | IB | Weekday | 1251 | 07:45 | AM Peak | 14 | 11 | 0 | 24.5 | 37 | 0 | 0.0 |
| 2026-03 | W26 | 4005 | 7 | IB | Weekday | 1204 | 07:50 | AM Peak | 14 | 6 | 0 | 21.5 | 26 | 0 | 0.0 |
| 2026-03 | W26 | 4006 | 7 | IB | Weekday | 1252 | 08:15 | AM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4007 | 7 | IB | Weekday | 1205 | 08:20 | AM Peak | 14 | 8 | 0 | 18.2 | 29 | 0 | 0.0 |
| 2026-03 | W26 | 4008 | 7 | IB | Weekday | 1253 | 08:45 | AM Peak | 14 | 12 | 0 | 26.7 | 34 | 0 | 0.0 |
| 2026-03 | W26 | 4009 | 7 | IB | Weekday | 1206 | 08:50 | AM Peak | 14 | 11 | 0 | 24.5 | 32 | 0 | 0.0 |
| 2026-03 | W26 | 4010 | 7 | IB | Weekday | 1254 | 09:15 | Midday | 13 | 3 | 10 | 29.0 | 39 | 1 | 33.3 |
| 2026-03 | W26 | 4011 | 7 | IB | Weekday | 1201 | 09:20 | Midday | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4012 | 7 | IB | Weekday | 1202 | 09:50 | Midday | 14 | 8 | 0 | 21.4 | 29 | 0 | 0.0 |
| 2026-03 | W26 | 4013 | 7 | IB | Weekday | 1203 | 10:20 | Midday | 14 | 2 | 11 | 24.0 | 29 | 0 | 0.0 |
| 2026-03 | W26 | 4014 | 7 | IB | Weekday | 1204 | 10:50 | Midday | 13 | 5 | 0 | 19.4 | 25 | 0 | 0.0 |
| 2026-03 | W26 | 4015 | 7 | IB | Weekday | 1205 | 11:20 | Midday | 14 | 8 | 0 | 15.2 | 29 | 0 | 0.0 |
| 2026-03 | W26 | 4016 | 7 | IB | Weekday | 1206 | 11:50 | Midday | 13 | 10 | 0 | 19.4 | 27 | 0 | 0.0 |
| 2026-03 | W26 | 4017 | 7 | IB | Weekday | 1201 | 12:20 | Midday | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4018 | 7 | IB | Weekday | 1202 | 12:50 | Midday | 14 | 8 | 0 | 29.2 | 34 | 0 | 0.0 |
| 2026-03 | W26 | 4019 | 7 | IB | Weekday | 1203 | 13:20 | Midday | 14 | 3 | 10 | 28.7 | 31 | 0 | 0.0 |
| 2026-03 | W26 | 4020 | 7 | IB | Weekday | 1204 | 13:50 | Midday | 14 | 6 | 0 | 28.3 | 41 | 1 | 16.7 |
| 2026-03 | W26 | 4021 | 7 | IB | Weekday | 1205 | 14:20 | Midday | 14 | 8 | 0 | 14.6 | 19 | 0 | 0.0 |
| 2026-03 | W26 | 4022 | 7 | IB | Weekday | 1206 | 14:50 | Midday | 13 | 10 | 0 | 14.4 | 23 | 0 | 0.0 |
| 2026-03 | W26 | 4023 | 7 | IB | Weekday | 1201 | 15:20 | PM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4024 | 7 | IB | Weekday | 1202 | 15:50 | PM Peak | 14 | 8 | 0 | 19.8 | 29 | 0 | 0.0 |
| 2026-03 | W26 | 4025 | 7 | IB | Weekday | 1251 | 16:15 | PM Peak | 14 | 11 | 0 | 15.5 | 23 | 0 | 0.0 |
| 2026-03 | W26 | 4026 | 7 | IB | Weekday | 1203 | 16:20 | PM Peak | 14 | 3 | 10 | 37.7 | 42 | 0 | 0.0 |
| 2026-03 | W26 | 4027 | 7 | IB | Weekday | 1252 | 16:45 | PM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4028 | 7 | IB | Weekday | 1204 | 16:50 | PM Peak | 14 | 6 | 0 | 20.7 | 25 | 0 | 0.0 |
| 2026-03 | W26 | 4029 | 7 | IB | Weekday | 1253 | 17:15 | PM Peak | 13 | 11 | 0 | 13.2 | 20 | 0 | 0.0 |
| 2026-03 | W26 | 4030 | 7 | IB | Weekday | 1205 | 17:20 | PM Peak | 14 | 8 | 0 | 14.1 | 21 | 0 | 0.0 |
| 2026-03 | W26 | 4031 | 7 | IB | Weekday | 1254 | 17:45 | PM Peak | 14 | 3 | 11 | 33.7 | 37 | 0 | 0.0 |
| 2026-03 | W26 | 4032 | 7 | IB | Weekday | 1206 | 17:50 | PM Peak | 14 | 11 | 0 | 16.5 | 24 | 0 | 0.0 |
| 2026-03 | W26 | 4033 | 7 | IB | Weekday | 1201 | 18:20 | PM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4034 | 7 | IB | Weekday | 1202 | 18:50 | Evening | 14 | 8 | 0 | 8.5 | 13 | 0 | 0.0 |
| 2026-03 | W26 | 4035 | 7 | IB | Weekday | 1203 | 19:20 | Evening | 14 | 4 | 9 | 13.5 | 24 | 0 | 0.0 |
| 2026-03 | W26 | 4036 | 7 | IB | Weekday | 1204 | 19:50 | Evening | 14 | 6 | 0 | 9.7 | 14 | 0 | 0.0 |
| 2026-03 | W26 | 4037 | 7 | IB | Weekday | 1205 | 20:20 | Evening | 14 | 8 | 0 | 8.5 | 11 | 0 | 0.0 |
| 2026-03 | W26 | 4038 | 7 | IB | Weekday | 1206 | 20:50 | Evening | 14 | 11 | 0 | 10.1 | 15 | 0 | 0.0 |
| 2026-03 | W26 | 4039 | 7 | IB | Weekday | 1201 | 21:20 | Evening | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4040 | 7 | IB | Weekday | 1202 | 21:50 | Evening | 14 | 7 | 0 | 9.1 | 14 | 0 | 0.0 |
| 2026-03 | W26 | 4041 | 7 | IB | Weekday | 1203 | 22:20 | Night | 14 | 4 | 9 | 9.0 | 14 | 0 | 0.0 |
| 2026-03 | W26 | 4042 | 7 | IB | Weekday | 1204 | 22:50 | Night | 14 | 6 | 0 | 5.5 | 9 | 0 | 0.0 |
| 2026-03 | W26 | 4043 | 7 | IB | Weekday | 1205 | 23:20 | Night | 14 | 6 | 0 | 4.8 | 8 | 0 | 0.0 |
| 2026-03 | W26 | 4044 | 7 | IB | Weekday | 1206 | 23:50 | Night | 14 | 11 | 0 | 6.5 | 10 | 0 | 0.0 |
| 2026-03 | W26 | 4045 | 7 | IB | Weekday | 1201 | 24:20 | Night | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4046 | 7 | IB | Weekday | 1202 | 24:50 | Night | 14 | 8 | 0 | 7.1 | 13 | 0 | 0.0 |
| 2026-03 | W26 | 4047 | 7 | OB | Weekday | 1201 | 05:31 | Early | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4048 | 7 | OB | Weekday | 1202 | 06:01 | AM Peak | 14 | 8 | 0 | 11.6 | 13 | 0 | 0.0 |
| 2026-03 | W26 | 4049 | 7 | OB | Weekday | 1203 | 06:31 | AM Peak | 13 | 2 | 10 | 16.5 | 19 | 0 | 0.0 |
| 2026-03 | W26 | 4050 | 7 | OB | Weekday | 1251 | 06:56 | AM Peak | 14 | 11 | 0 | 19.2 | 25 | 0 | 0.0 |
| 2026-03 | W26 | 4051 | 7 | OB | Weekday | 1204 | 07:01 | AM Peak | 14 | 6 | 0 | 16.3 | 19 | 0 | 0.0 |
| 2026-03 | W26 | 4052 | 7 | OB | Weekday | 1252 | 07:26 | AM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4053 | 7 | OB | Weekday | 1205 | 07:31 | AM Peak | 14 | 8 | 0 | 20.2 | 25 | 0 | 0.0 |
| 2026-03 | W26 | 4054 | 7 | OB | Weekday | 1253 | 07:56 | AM Peak | 14 | 12 | 0 | 13.5 | 25 | 0 | 0.0 |
| 2026-03 | W26 | 4055 | 7 | OB | Weekday | 1206 | 08:01 | AM Peak | 14 | 11 | 0 | 18.2 | 26 | 0 | 0.0 |
| 2026-03 | W26 | 4056 | 7 | OB | Weekday | 1254 | 08:26 | AM Peak | 14 | 3 | 11 | 24.3 | 31 | 0 | 0.0 |
| 2026-03 | W26 | 4057 | 7 | OB | Weekday | 1201 | 08:31 | AM Peak | 14 | 0 | 14 |   |   |   |   |
| 2026-03 | W26 | 4058 | 7 | OB | Weekday | 1202 | 09:01 | Midday | 13 | 8 | 0 | 18.4 | 22 | 0 | 0.0 |
| 2026-03 | W26 | 4059 | 7 | OB | Weekday | 1203 | 09:31 | Midday | 14 | 2 | 11 | 39.0 | 42 | 1 | 50.0 |

… (1,283 more rows and more columns in the original file)
