#!/usr/bin/env python3
"""
Monthly APC processing, Ballona Valley Transit
Standard: PL-014 revision 3, effective June 14, 2026

Reads the month's source files exactly as sent (the stop events stay in their
zip) and writes the seven-sheet ridership and load workbook. Section numbers in
the comments refer to PL-014.

Usage
    python apc_monthly_processing.py [INPUT_FOLDER] [OUTPUT_FILE]

    INPUT_FOLDER  folder holding the files below (default: current folder)
    OUTPUT_FILE   default: APC_Ridership_Load_<yyyy-mm>.xlsx in the current folder

    apc_stop_events_*.zip       service_calendar_*.csv
    schedule_trips_*.csv        missed_trips_*.xlsx
    stops_by_pattern.csv

Needs Python 3.9 or later with pandas and openpyxl.
The run stops with a message if an input is not what PL-014 describes or if
boardings do not agree between sheets.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.pagebreak import Break

# ---------------------------------------------------------------- PL-014 values
ROUTES = {  # Section 1: name, seats per bus
    1: ("Washington Bl", 38),
    2: ("Jefferson Bl", 38),
    3: ("Culver Bl Local", 26),
    4: ("Sepulveda Bl", 38),
    5: ("Overland / Westwood", 38),
}
SEATS = {r: seats for r, (_, seats) in ROUTES.items()}
SERVICE = {"WKD": "Weekday", "SAT": "Saturday", "SUN": "Sunday"}
PERIODS = ["Early", "AM Peak", "Midday", "PM Peak", "Evening"]
PERIOD_STARTS = [6 * 60, 9 * 60, 15 * 60, 19 * 60]  # minutes; Section 1
PERIOD_HOURS = ("Early before 6:00, AM Peak 6:00 to 8:59, Midday 9:00 to 14:59, "
                "PM Peak 15:00 to 18:59, Evening 19:00 to end of service")
TESTS = ["duplicate", "incomplete", "no count", "out of balance"]  # Section 2
NOISE = 1e-9  # passengers; anything smaller is floating-point residue, not a load


def stop_if(condition, message):
    if condition:
        sys.exit(f"STOPPED: {message}")


# ---------------------------------------------------------------- source files
def read_sources(folder):
    def find(pattern):
        hits = sorted(folder.glob(pattern))
        stop_if(len(hits) != 1, f"expected one {pattern} in {folder}, found {len(hits)}")
        return hits[0]

    events = pd.read_csv(find("apc_stop_events_*.zip"))
    sched = pd.read_csv(find("schedule_trips_*.csv"), dtype={"block": str})
    stops = pd.read_csv(find("stops_by_pattern.csv"))
    cal = pd.read_csv(find("service_calendar_*.csv"))
    missed = pd.read_excel(find("missed_trips_*.xlsx"))
    missed = missed.rename(columns={"Service Date": "service_date", "Trip ID": "trip_id"})
    missed["service_date"] = pd.to_datetime(missed["service_date"]).dt.strftime("%Y-%m-%d")

    # Inputs must be what Section 1 says they are.
    stop_if(sched.trip_id.duplicated().any(), "trip_id repeats in the schedule")
    stop_if(not set(sched.service_type) <= set(SERVICE), "unknown service type in the schedule")
    stop_if(not set(sched.route) <= set(ROUTES), "route in the schedule is not in PL-014 Section 1")
    stop_if(cal.service_date.duplicated().any(), "service_date repeats in the calendar")
    stop_if(events[["ons", "offs"]].isna().any().any(), "blank ons or offs in the stop events")
    stop_if(events.duplicated(["rec_id", "stop_seq"]).any(), "a record has two rows for one stop")
    stop_if(missed.duplicated(["service_date", "trip_id"]).any(), "a missed trip is logged twice")
    day_type = cal.set_index("service_date").service_type
    trip_type = sched.set_index("trip_id").service_type
    for name, table in (("stop events", events), ("missed trips log", missed)):
        keys = table[["service_date", "trip_id"]].drop_duplicates()
        stop_if((keys.trip_id.map(trip_type).isna()
                 | (keys.trip_id.map(trip_type) != keys.service_date.map(day_type))).any(),
                f"{name}: a trip is not scheduled on its service date")
    matched = events.merge(stops, on=["route", "dir", "stop_seq", "stop_id"])
    stop_if(len(matched) != len(events), "stop events: a stop is not in stops_by_pattern")
    matched = events[["trip_id", "route", "dir"]].drop_duplicates().merge(
        sched, on=["trip_id", "route", "dir"])
    stop_if(len(matched) != events.trip_id.nunique(),
            "stop events: route or direction differs from the schedule")
    return events, sched, stops, cal, missed


def add_period(sched):
    """Time period by scheduled start (Section 1). Hours may run past 24."""
    hm = sched.sched_start.str.split(":", expand=True).astype(int)
    which = np.searchsorted(PERIOD_STARTS, hm[0] * 60 + hm[1], side="right")
    return sched.assign(period=[PERIODS[i] for i in which])


# ---------------------------------------------------------------- Section 2
def screen(events, stops):
    """One row per trip record, with the first test it fails ('usable' if none)."""
    rec = events.groupby("rec_id").agg(
        service_date=("service_date", "first"), trip_id=("trip_id", "first"),
        route=("route", "first"), dir=("dir", "first"), veh_id=("veh_id", "first"),
        rows=("stop_seq", "size"), ons=("ons", "sum"), offs=("offs", "sum"),
    ).sort_index().reset_index()  # rec_id is the upload number, so this is upload order
    n_stops = stops.groupby(["route", "dir"]).size().rename("n_stops").reset_index()
    rec = rec.merge(n_stops, on=["route", "dir"], how="left")

    duplicate = rec.duplicated(["service_date", "trip_id"], keep="first")
    incomplete = rec.rows != rec.n_stops
    no_count = (rec.ons == 0) | (rec.offs == 0)
    # Allowed difference: the greater of 3 passengers and 10% of the larger total.
    # Multiplied by 10 so the comparison is between whole numbers.
    larger = rec[["ons", "offs"]].max(axis=1)
    out_of_balance = 10 * (rec.ons - rec.offs).abs() > np.maximum(30, larger)
    rec["result"] = np.select([duplicate, incomplete, no_count, out_of_balance], TESTS, "usable")
    return rec


# ---------------------------------------------------------------- Section 3
def balance(events, rec, stops):
    """Balanced ons, offs, load and passenger miles at each stop of each usable record."""
    usable = rec.loc[rec.result == "usable", ["rec_id", "ons", "offs"]].rename(
        columns={"ons": "tot_on", "offs": "tot_off"})
    b = events.merge(usable, on="rec_id").sort_values(["rec_id", "stop_seq"])
    boardings = (b.tot_on + b.tot_off) / 2
    b["ons"] = b.ons * boardings / b.tot_on
    b["offs"] = b.offs * boardings / b.tot_off
    running = (b.ons - b.offs).groupby(b.rec_id).cumsum()
    b["load"] = running.where(running > NOISE, 0.0)  # reported as zero; running total not reset
    return b[["rec_id", "trip_id", "route", "dir", "stop_seq", "ons", "offs", "load"]]


# ---------------------------------------------------------------- Section 4
def expand(sched, bal, stops):
    """Trip averages, stop by stop, for every scheduled trip; unsampled trips filled."""
    cell = ["route", "dir", "service_type", "period"]
    values = ["ons", "offs", "load"]
    sampled = bal.groupby(["trip_id", "stop_seq"])[values].mean().reset_index()  # 4a
    sampled = sampled.merge(sched[["trip_id"] + cell], on="trip_id")

    usable = bal.groupby("trip_id").rec_id.nunique()
    trips = sched.assign(usable=sched.trip_id.map(usable).fillna(0).astype(int))
    trips["filled"] = np.where(trips.usable == 0, "Y", "N")

    cell_mean = sampled.groupby(cell + ["stop_seq"])[values].mean().reset_index()  # 4b
    filled = trips.loc[trips.filled == "Y", ["trip_id"] + cell].merge(cell_mean, on=cell)
    by_stop = pd.concat([sampled, filled], ignore_index=True)
    stop_if(by_stop.trip_id.nunique() != len(sched),
            "a trip has no usable record and no sampled trip in its period to fill it from")

    miles = stops.sort_values(["route", "dir", "stop_seq"]).copy()
    miles["to_next"] = (miles.groupby(["route", "dir"]).cum_miles.shift(-1)
                        - miles.cum_miles).fillna(0.0)
    by_stop = by_stop.merge(
        miles[["route", "dir", "stop_seq", "stop_id", "stop_name", "to_next"]],
        on=["route", "dir", "stop_seq"])
    by_stop["pass_miles"] = by_stop.load * by_stop.to_next
    by_stop = by_stop.sort_values(["trip_id", "stop_seq"], ignore_index=True)

    per_trip = by_stop.groupby("trip_id").agg(
        boardings=("ons", "sum"), pass_miles=("pass_miles", "sum"), max_load=("load", "max"))
    return trips.merge(per_trip, on="trip_id"), by_stop


# ---------------------------------------------------------------- Section 5 tables
def with_totals(by_route, sum_cols, system=None):
    """Route rows followed by a total row for each service type, then the system."""
    parts = []
    for st in SERVICE:
        rows = by_route[by_route.service_type == st].sort_values("route").assign(kind="route")
        total = rows[sum_cols].sum().to_frame().T.assign(service_type=st, route=None, kind="total")
        if "days" in rows:
            total["days"] = rows.days.iloc[0]
        parts += [rows, total]
    out = pd.concat([p.astype(object) for p in parts], ignore_index=True)
    if system:
        total = by_route[sum_cols].sum().to_frame().T.assign(
            service_type=system, route=None, kind="system")
        if "days" in by_route:
            total["days"] = by_route.drop_duplicates("service_type").days.sum()
        out = pd.concat([out, total.astype(object)], ignore_index=True)
    return out


def build_tables(trips, by_stop, rec, bal, cal, missed):
    key = ["service_type", "route"]

    # 1 Route Day (4c, 4e)
    t = trips.groupby(key).agg(trips=("trip_id", "size"), boardings=("boardings", "sum"),
                               pass_miles=("pass_miles", "sum"),
                               rev_hours=("rev_hours", "sum")).reset_index()
    route_day = with_totals(t, ["trips", "boardings", "pass_miles", "rev_hours"])
    route_day["per_hour"] = route_day.boardings / route_day.rev_hours
    route_day["trip_length"] = route_day.pass_miles / route_day.boardings

    # 2 Period; a period with no scheduled trips stays blank
    period = trips.pivot_table(index=key + ["dir"], columns="period", values="boardings",
                               aggfunc="sum").reindex(columns=PERIODS)
    period["All day"] = trips.groupby(key + ["dir"]).boardings.sum()
    period = period.reset_index()
    period["order"] = period.service_type.map(list(SERVICE).index)
    period = period.sort_values(["order", "route", "dir"]).drop(columns="order")

    # 3 Stops, weekday
    wkd = by_stop[by_stop.service_type == "WKD"]
    stops = wkd.groupby(["route", "dir", "stop_seq", "stop_id", "stop_name"]).agg(
        ons=("ons", "sum"), offs=("offs", "sum"), load=("load", "mean")).reset_index()

    # 4 Max Load, weekday
    own = bal.merge(trips[["trip_id", "service_type", "period"]], on="trip_id")
    own = own[own.service_type == "WKD"]
    rows = []
    for (route, d), grp in wkd.groupby(["route", "dir"]):
        for p in PERIODS:
            in_period = grp[grp.period == p]
            if in_period.empty:
                continue
            avg = in_period.groupby(["stop_seq", "stop_name"]).load.mean().reset_index()
            peak = avg.loc[avg.load.round(9).idxmax()]  # first stop in sequence if tied
            at_peak = own[(own.route == route) & (own.dir == d) & (own.period == p)
                          & (own.stop_seq == peak.stop_seq)].load
            over = (at_peak.round(2) > SEATS[route]).sum()  # Section 6: two decimals first
            rows.append(dict(route=route, dir=d, period=p, stop=peak.stop_name, load=peak.load,
                             seats=SEATS[route], factor=peak.load / SEATS[route],
                             usable=len(at_peak),
                             over=over / len(at_peak) if len(at_peak) else None))
    max_load = pd.DataFrame(rows)

    # 5 Month (4d)
    days = cal.service_type.value_counts()
    m = trips.assign(days=trips.service_type.map(days),
                     missed=trips.trip_id.map(missed.trip_id.value_counts()).fillna(0).astype(int))
    m["scheduled"] = m.days
    m["operated"] = m.days - m.missed
    for col in ("boardings", "pass_miles", "rev_hours"):
        m[col] = m[col] * m.operated
    cols = ["scheduled", "missed", "operated", "boardings", "pass_miles", "rev_hours"]
    m = m.groupby(key).agg(days=("days", "first"), **{c: (c, "sum") for c in cols}).reset_index()
    month = with_totals(m, cols, system="System")

    # 6 Coverage
    r = rec.merge(trips[["trip_id", "service_type"]], on="trip_id")
    c = r.groupby(key).size().rename("received").to_frame()
    for result in TESTS + ["usable"]:
        c[result] = (r.result == result).groupby([r.service_type, r.route]).sum()
    c["filled"] = (trips.filled == "Y").groupby([trips.service_type, trips.route]).sum()
    c["operated"] = m.set_index(key).operated
    c = c.fillna(0).astype(int).reset_index()
    coverage = with_totals(c, ["received"] + TESTS + ["usable", "filled", "operated"],
                           system="System")
    coverage["share"] = coverage.usable / coverage.operated

    return dict(route_day=route_day, period=period, stops=stops, max_load=max_load,
                month=month, coverage=coverage, trips=trips)


# ---------------------------------------------------------------- workbook
WHOLE, ONE, TWO, PCT = "#,##0", "#,##0.0", "0.00", "0.0%"
FONT = "Arial"
HEAD_FILL = PatternFill("solid", fgColor="1F3A5F")
TOTAL_FILL = PatternFill("solid", fgColor="DCE4EE")
HAIR, LINE = Side(style="hair", color="999999"), Side(style="thin", color="1F3A5F")


class Sheet:
    """A printable table: title, subtitle, one header row, body, notes; letter landscape."""

    def __init__(self, wb, name, title, subtitle, columns, scale=100, row_height=15):
        # columns: (heading, width, number format, alignment)
        self.ws, self.columns, self.row_height = wb.create_sheet(name), columns, row_height
        ws = self.ws
        ws["A1"], ws["A2"] = title, subtitle
        ws["A1"].font = Font(name=FONT, size=14, bold=True, color="1F3A5F")
        ws["A2"].font = Font(name=FONT, size=9, color="444444")
        ws.row_dimensions[1].height = 21
        self.head = 4
        lines = 1
        for i, (heading, width, _, align) in enumerate(columns, 1):
            c = ws.cell(self.head, i, heading)
            c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
            c.fill = HEAD_FILL
            c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=True)
            ws.column_dimensions[get_column_letter(i)].width = width
            lines = max(lines, heading.count("\n") + 1)
        ws.row_dimensions[self.head].height = 13.5 * lines + 6
        self.row = self.head + 1
        ws.freeze_panes = ws.cell(self.row, 1)
        ws.sheet_view.showGridLines = False
        ws.print_title_rows = f"1:{self.head}"
        page_setup(ws, scale)

    def add(self, values, total=False, rule=False):
        """Write one row. total: shaded total row. rule: line above, to separate groups."""
        for i, (v, (_, _, fmt, align)) in enumerate(zip(values, self.columns), 1):
            c = self.ws.cell(self.row, i, clean(v))
            c.font = Font(name=FONT, size=10, bold=total)
            c.alignment = Alignment(horizontal=align, vertical="center")
            c.border = Border(top=LINE if total or rule else None, bottom=LINE if total else HAIR)
            if fmt:
                c.number_format = fmt
            if total:
                c.fill = TOTAL_FILL
        self.ws.row_dimensions[self.row].height = self.row_height
        self.row += 1

    def page_break(self):
        self.ws.row_breaks.append(Break(id=self.row - 1))

    def finish(self, *notes):
        for n in notes:
            c = self.ws.cell(self.row, 1, n)
            c.font = Font(name=FONT, size=8.5, color="444444")
            self.ws.row_dimensions[self.row].height = 12.5
            self.row += 1
        last = get_column_letter(len(self.columns))
        self.ws.print_area = f"A1:{last}{self.row - 1}"


def page_setup(ws, scale):
    ws.page_setup.orientation, ws.page_setup.paperSize = "landscape", ws.PAPERSIZE_LETTER
    ws.page_setup.scale = scale
    ws.page_margins.left = ws.page_margins.right = 0.5
    ws.page_margins.top, ws.page_margins.bottom = 0.5, 0.6
    ws.page_margins.header = ws.page_margins.footer = 0.3
    ws.print_options.horizontalCentered = True
    ws.oddFooter.left.text = "Ballona Valley Transit"
    ws.oddFooter.center.text = "&A"
    ws.oddFooter.right.text = "Page &P of &N"
    for part in (ws.oddFooter.left, ws.oddFooter.center, ws.oddFooter.right):
        part.size = 8


def clean(v):
    """Plain Python values for the cells, at full precision; missing values blank."""
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return None
    return v.item() if isinstance(v, np.generic) else v


def write_workbook(tables, cal, path):
    month = pd.to_datetime(cal.service_date.iloc[0]).strftime("%B %Y")
    days = cal.service_type.value_counts()
    holidays = cal[cal.note.notna()]
    day_note = ", ".join(f"{SERVICE[s]} {days[s]}" for s in SERVICE if s in days)
    day_note = f"Days of service: {day_note}."
    if len(holidays):
        day_note += " " + "; ".join(
            f"{pd.to_datetime(d):%B} {pd.to_datetime(d).day}: {n}"
            for d, n in zip(holidays.service_date, holidays.note)) + "."
    estimate = ("Estimated from automatic passenger counter (APC) records expanded to the full "
                "schedule under PL-014 rev. 3.")
    rounding = "Figures are rounded for display only, so rows may not add exactly to totals."
    L, C, R = "left", "center", "right"
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = ""

    def label(r):
        """Service type, route, route name for a route or total row."""
        name = SERVICE.get(r.service_type, r.service_type)
        if r.kind == "route":
            return [name, r.route, ROUTES[r.route][0]]
        return [name, "Total", "All routes"]

    base = [("Service type", 13, None, L), ("Route", 8, "0", C), ("Route name", 22, None, L)]

    # 1
    s = Sheet(wb, "Route Day", f"Average Daily Ridership by Route, {month}",
              "Average day of each service type. Every scheduled trip counted once.",
              base + [("Scheduled\ntrips\n(per day)", 12, WHOLE, R),
                      ("Average daily\nboardings", 14, WHOLE, R),
                      ("Average daily\npassenger\nmiles", 14, WHOLE, R),
                      ("Scheduled\nrevenue hours\n(per day)", 14, ONE, R),
                      ("Boardings per\nrevenue hour", 14, ONE, R),
                      ("Average trip\nlength\n(miles)", 13, TWO, R)], row_height=19)
    for r in tables["route_day"].itertuples():
        s.add(label(r) + [r.trips, r.boardings, r.pass_miles, r.rev_hours, r.per_hour,
                          r.trip_length], r.kind != "route")
    s.finish("", estimate, day_note,
             "Revenue hours are running time plus layover. Average trip length is passenger miles "
             "per boarding.", rounding)

    # 2
    s = Sheet(wb, "Period", f"Average Daily Boardings by Time Period, {month}",
              "Boardings per average day. Trips are placed by scheduled start time.",
              base + [("Direction", 11, None, C)]
              + [(p, 12, WHOLE, R) for p in PERIODS + ["All day"]],
              scale=90, row_height=15)
    last = None
    for r in tables["period"].to_dict("records"):
        s.add([SERVICE[r["service_type"]], r["route"], ROUTES[r["route"]][0], r["dir"]]
              + [r[p] for p in PERIODS + ["All day"]],
              rule=last not in (None, r["service_type"]))
        last = r["service_type"]
    s.finish("", estimate, PERIOD_HOURS + ".", "Blank: no trips scheduled. " + rounding)

    # 3
    s = Sheet(wb, "Stops", f"Weekday Boardings, Alightings and Load by Stop, {month}",
              "Average weekday. Stops in the order served.",
              [("Route", 8, "0", C), ("Direction", 11, None, C), ("Stop\nsequence", 11, "0", C),
               ("Stop ID", 11, "0", C), ("Stop name", 34, None, L),
               ("Average daily\nons\n(passengers)", 15, WHOLE, R),
               ("Average daily\noffs\n(passengers)", 15, WHOLE, R),
               ("Average load\nleaving stop\n(passengers\nper trip)", 15, ONE, R)],
              row_height=15.5)
    groups = list(tables["stops"].groupby(["route", "dir"]))
    for i, ((route, d), grp) in enumerate(groups):
        for r in grp.itertuples():
            s.add([route, d, r.stop_seq, r.stop_id, r.stop_name, r.ons, r.offs, r.load])
        s.add([route, d, None, None, "Total", grp.ons.sum(), grp.offs.sum(), None], True)
        if i < len(groups) - 1:
            s.page_break()
    s.finish("", "Average load is the mean over all scheduled weekday trips. " + rounding)

    # 4
    s = Sheet(wb, "Max Load", f"Weekday Maximum Loads by Route and Time Period, {month}",
              "Maximum load point: the stop where the average load leaving the stop is highest, "
              "over the scheduled trips in the period.",
              [("Route", 7, "0", C), ("Route name", 21, None, L), ("Direction", 10, None, C),
               ("Time period", 12, None, L), ("Maximum load point", 27, None, L),
               ("Average\nload\n(passengers)", 12, ONE, R), ("Seats\nper bus", 8, WHOLE, R),
               ("Load factor\n(load ÷ seats)", 13, TWO, R), ("Usable\nrecords", 9, WHOLE, R),
               ("Usable records\nwith load above\nseats (%)", 15.5, PCT, R)],
              scale=93, row_height=14.5)
    last = None
    for r in tables["max_load"].itertuples():
        group = (r.route, r.dir)
        if last and last[0] == 3 and r.route == 4:
            s.page_break()  # Routes 1 to 3 on the first page, 4 and 5 on the second
        s.add([r.route, ROUTES[r.route][0], r.dir, r.period, r.stop, r.load, r.seats, r.factor,
               r.usable, r.over], rule=last not in (None, group))
        last = group
    s.finish("", estimate, PERIOD_HOURS + ", by scheduled start.",
             "Usable records are counted trips that passed all four screening tests. The last "
             "column tests each record's own load leaving the maximum load point.")

    # 5
    s = Sheet(wb, "Month", f"Monthly Ridership and Service, {month}",
              "Trip averages times the days each trip operated.",
              base + [("Days", 8, WHOLE, R), ("Trips\nscheduled", 12, WHOLE, R),
                      ("Trips\nmissed", 10, WHOLE, R), ("Trips\noperated", 12, WHOLE, R),
                      ("Boardings", 13, WHOLE, R), ("Passenger\nmiles", 14, WHOLE, R),
                      ("Revenue\nhours", 13, ONE, R)], row_height=19)
    for r in tables["month"].itertuples():
        s.add(label(r) + [r.days, r.scheduled, r.missed, r.operated, r.boardings, r.pass_miles,
                          r.rev_hours], r.kind != "route")
    s.finish("", estimate, day_note,
             "Boardings, passenger miles and revenue hours are for trips operated. " + rounding)

    # 6
    s = Sheet(wb, "Coverage", f"Passenger Counter Coverage, {month}",
              "Trip records. Each rejected record is counted once, under the first test it fails.",
              base + [("Records\nreceived", 11, WHOLE, R), ("Rejected:\nduplicate", 11, WHOLE, R),
                      ("Rejected:\nincomplete", 12, WHOLE, R), ("Rejected:\nno count", 11, WHOLE, R),
                      ("Rejected:\nout of\nbalance", 11, WHOLE, R),
                      ("Usable\nrecords", 10, WHOLE, R),
                      ("Usable share\nof trips\noperated (%)", 14, PCT, R),
                      ("Scheduled\ntrips filled", 12, WHOLE, R)], scale=92, row_height=19)
    for r in tables["coverage"].to_dict("records"):
        row = pd.Series(r)
        s.add(label(row) + [r["received"]] + [r[t] for t in TESTS]
              + [r["usable"], r["share"], r["filled"]], r["kind"] != "route")
    s.finish("", "Screening tests and fill rule: PL-014 rev. 3, Sections 2 and 4. A filled trip had "
             "no usable record in the month.")

    # 7: one header row, one row per trip, nothing else, so it can be loaded directly
    ws = wb.create_sheet("Trips")
    cols = [("Trip ID", "trip_id", 10, "0"), ("Service type", "service_type", 13, None),
            ("Route", "route", 8, "0"), ("Direction", "dir", 11, None),
            ("Time period", "period", 13, None), ("Scheduled start", "sched_start", 16, "@"),
            ("Usable records", "usable", 15, "0"), ("Filled (Y/N)", "filled", 12, None),
            ("Average boardings", "boardings", 19, WHOLE),
            ("Average passenger miles", "pass_miles", 25, WHOLE),
            ("Average highest load (passengers)", "max_load", 33, ONE)]
    for i, (heading, _, width, _) in enumerate(cols, 1):
        ws.cell(1, i, heading).font = Font(name=FONT, size=10, bold=True)
        ws.column_dimensions[get_column_letter(i)].width = width
    for n, r in enumerate(tables["trips"].to_dict("records"), 2):
        for i, (_, field, _, fmt) in enumerate(cols, 1):
            c = ws.cell(n, i, clean(r[field]))
            c.font = Font(name=FONT, size=10)
            if fmt:
                c.number_format = fmt
    ws.freeze_panes, ws.print_title_rows = "A2", "1:1"
    page_setup(ws, 72)
    wb.save(path)


# ---------------------------------------------------------------- Section 6 checks
def check_workbook(path):
    """Read the saved workbook back and compare boardings between sheets."""
    wb = load_workbook(path, data_only=True)

    def body(name, first):
        return [r for r in wb[name].iter_rows(min_row=first, values_only=True)]

    day = {(r[0], r[1]): r[4] for r in body("Route Day", 5) if r[1] is not None}
    sums = {"Period": {}, "Stops": {}, "Trips": {}}

    def add(sheet, k, v):
        sums[sheet][k] = sums[sheet].get(k, 0) + v

    for r in body("Period", 5):
        if isinstance(r[1], int):
            add("Period", (r[0], r[1]), r[9])
            stop_if(abs(sum(v or 0 for v in r[4:9]) - r[9]) > 1e-6, "Period: row does not add")
    offs = 0
    for r in body("Stops", 5):
        if isinstance(r[2], int):
            add("Stops", ("Weekday", r[0]), r[5])
            offs += r[6]
    for r in body("Trips", 2):
        add("Trips", (SERVICE[r[1]], r[2]), r[8])
    for sheet, s in sums.items():
        for k in list(s):
            add(sheet, (k[0], "Total"), s[k])
        for k, v in s.items():
            stop_if(abs(v - day[k]) > 1e-6, f"boardings on {sheet} differ from Route Day for {k}")
    stop_if(abs(offs - day[("Weekday", "Total")]) > 1e-6, "Stops: offs do not equal boardings")

    print("\nAverage daily boardings by sheet")
    print(f"{'':10}{'Route Day':>14}{'Period':>14}{'Stops':>14}{'Trips':>14}")
    for name in SERVICE.values():
        k = (name, "Total")
        print(f"{name:10}" + "".join(
            f"{v:14,.3f}" if v is not None else f"{'-':>14}"
            for v in (day[k], *(sums[s].get(k) for s in ("Period", "Stops", "Trips")))))
    print("Boardings agree for every service type and route.")


def run_log(rec, trips, missed):
    print(f"Trip records received: {len(rec):,}")
    for result in TESTS + ["usable"]:
        print(f"  {result:15}{(rec.result == result).sum():6,}")
    counted = set(zip(rec.service_date, rec.trip_id))
    print(f"Missed trips logged: {len(missed)}; also present in the counter data: "
          f"{sum(k in counted for k in zip(missed.service_date, missed.trip_id))}")
    filled = trips[trips.filled == "Y"]
    print(f"Scheduled trips: {len(trips):,}; filled: {len(filled)}")
    for (st, route, block), g in filled.groupby(["service_type", "route", "block"]):
        n = ((trips.service_type == st) & (trips.block == block)).sum()
        print(f"  {SERVICE[st]} route {route} block {block}: {len(g)} of the block's {n} trips")
    veh = rec[rec.result != "duplicate"].groupby("veh_id").result.agg(
        share=lambda v: (v == "out of balance").mean(), n="size")
    for v, r in veh[veh.share > 0.2].iterrows():
        print(f"Check counters on bus {v}: {r.share:.0%} of {r.n:.0f} records out of balance")


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    events, sched, stops, cal, missed = read_sources(folder)
    sched = add_period(sched)
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(
        f"APC_Ridership_Load_{cal.service_date.iloc[0][:7]}.xlsx")

    rec = screen(events, stops)
    bal = balance(events, rec, stops)
    trips, by_stop = expand(sched, bal, stops)
    tables = build_tables(trips, by_stop, rec, bal, cal, missed)
    write_workbook(tables, cal, out)
    run_log(rec, trips, missed)
    check_workbook(out)
    print(f"\nWritten: {out}")


if __name__ == "__main__":
    main()
