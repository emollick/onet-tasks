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
