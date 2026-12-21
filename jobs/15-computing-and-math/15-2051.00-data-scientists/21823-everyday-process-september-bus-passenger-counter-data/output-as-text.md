# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## apc\_monthly\_processing.py

[Open the file](output/apc_monthly_processing.py) · Python code, 28 KB

```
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
```

## APC\_Ridership\_Load\_2026-09.xlsx

[Open the file](output/APC_Ridership_Load_2026-09.xlsx) · Excel workbook, 114 KB

**Sheet: Route Day**

| Average Daily Ridership by Route, September 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Average day of each service type. Every scheduled trip counted once. |   |   |   |   |   |   |   |   |
| Service type | Route | Route name | Scheduled<br>trips<br>(per day) | Average daily<br>boardings | Average daily<br>passenger<br>miles | Scheduled<br>revenue hours<br>(per day) | Boardings per<br>revenue hour | Average trip<br>length<br>(miles) |
| Weekday | 1 | Washington Bl | 150 | 4704.76 | 14623.6 | 127.27 | 36.9667 | 3.1083 |
| Weekday | 2 | Jefferson Bl | 78 | 1902.89 | 6323.98 | 64.32 | 29.5847 | 3.3234 |
| Weekday | 3 | Culver Bl Local | 52 | 597.855 | 1716.65 | 37.66 | 15.8751 | 2.8713 |
| Weekday | 4 | Sepulveda Bl | 168 | 6840.63 | 28897.1 | 193.56 | 35.3411 | 4.2243 |
| Weekday | 5 | Overland / Westwood | 78 | 1784 | 5777.46 | 70.66 | 25.2476 | 3.2385 |
| Weekday | Total | All routes | 526 | 15830.1 | 57338.8 | 493.47 | 32.0792 | 3.6221 |
| Saturday | 1 | Washington Bl | 96 | 2121.57 | 6577.93 | 77.1 | 27.5171 | 3.1005 |
| Saturday | 2 | Jefferson Bl | 42 | 744.625 | 2499.23 | 32.48 | 22.9256 | 3.3564 |
| Saturday | 3 | Culver Bl Local | 24 | 195.5 | 552.898 | 16.31 | 11.9865 | 2.8281 |
| Saturday | 4 | Sepulveda Bl | 116 | 3392.71 | 14435.8 | 125.42 | 27.0508 | 4.255 |
| Saturday | 5 | Overland / Westwood | 42 | 680.417 | 2190.8 | 35.42 | 19.21 | 3.2198 |
| Saturday | Total | All routes | 320 | 7134.82 | 26256.7 | 286.73 | 24.8834 | 3.6801 |
| Sunday | 1 | Washington Bl | 88 | 1773.17 | 5479.51 | 70.94 | 24.9953 | 3.0902 |
| Sunday | 2 | Jefferson Bl | 24 | 405.75 | 1369.04 | 18.71 | 21.6863 | 3.3741 |
| Sunday | 4 | Sepulveda Bl | 90 | 2269.43 | 9457.55 | 97.2 | 23.348 | 4.1674 |
| Sunday | 5 | Overland / Westwood | 24 | 351 | 1110.23 | 20.39 | 17.2143 | 3.1631 |
| Sunday | Total | All routes | 226 | 4799.34 | 17416.3 | 207.24 | 23.1584 | 3.6289 |
| Estimated from automatic passenger counter (APC) records expanded to the full schedule under PL-014 rev. 3. |   |   |   |   |   |   |   |   |
| Days of service: Weekday 21, Saturday 4, Sunday 5. September 7: Labor Day - Sunday schedule. |   |   |   |   |   |   |   |   |
| Revenue hours are running time plus layover. Average trip length is passenger miles per boarding. |   |   |   |   |   |   |   |   |
| Figures are rounded for display only, so rows may not add exactly to totals. |   |   |   |   |   |   |   |   |

**Sheet: Period**

| Average Daily Boardings by Time Period, September 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Boardings per average day. Trips are placed by scheduled start time. |   |   |   |   |   |   |   |   |   |
| Service type | Route | Route name | Direction | Early | AM Peak | Midday | PM Peak | Evening | All day |
| Weekday | 1 | Washington Bl | EB | 22.95 | 535.496 | 779.353 | 739.082 | 291.451 | 2368.33 |
| Weekday | 1 | Washington Bl | WB | 27.5 | 372.842 | 735.206 | 921.544 | 279.331 | 2336.42 |
| Weekday | 2 | Jefferson Bl | EB | 8.7857 | 240.919 | 284.181 | 312.069 | 94.3468 | 940.302 |
| Weekday | 2 | Jefferson Bl | WB | 8.75 | 166.705 | 276.641 | 422.746 | 87.7428 | 962.585 |
| Weekday | 3 | Culver Bl Local | EB | 4.125 | 68.1541 | 102.399 | 100.107 | 15.9808 | 290.766 |
| Weekday | 3 | Culver Bl Local | WB | 4.4231 | 58.7601 | 95.7898 | 130.853 | 17.2637 | 307.089 |
| Weekday | 4 | Sepulveda Bl | NB | 72.3 | 836.314 | 1006.64 | 1086.05 | 365.818 | 3367.13 |
| Weekday | 4 | Sepulveda Bl | SB | 64.4583 | 588.253 | 1016.67 | 1399.61 | 404.507 | 3473.5 |
| Weekday | 5 | Overland / Westwood | NB | 8.875 | 228.834 | 265.365 | 294.317 | 80.8655 | 878.256 |
| Weekday | 5 | Overland / Westwood | SB | 6.5385 | 172.662 | 254.744 | 391.364 | 80.4347 | 905.743 |
| Saturday | 1 | Washington Bl | EB | 7.5 | 72.0833 | 484.958 | 332.364 | 175.5 | 1072.41 |
| Saturday | 1 | Washington Bl | WB | 9.1667 | 94.9167 | 495.625 | 294.375 | 155.083 | 1049.17 |
| Saturday | 2 | Jefferson Bl | EB |   | 41.3333 | 185.833 | 136.833 | 31.5 | 395.5 |
| Saturday | 2 | Jefferson Bl | WB |   | 42.5833 | 159.75 | 118 | 28.7917 | 349.125 |
| Saturday | 3 | Culver Bl Local | EB |   | 17.25 | 59.25 | 34.25 |   | 110.75 |
| Saturday | 3 | Culver Bl Local | WB |   | 10.5 | 49 | 25.25 |   | 84.75 |
| Saturday | 4 | Sepulveda Bl | NB | 14.1667 | 117.917 | 801 | 558 | 232.292 | 1723.38 |
| Saturday | 4 | Sepulveda Bl | SB | 17 | 104.75 | 770.25 | 584.125 | 193.208 | 1669.33 |
| Saturday | 5 | Overland / Westwood | NB |   | 40.0833 | 172.25 | 109.75 | 25.25 | 347.333 |
| Saturday | 5 | Overland / Westwood | SB |   | 41.0833 | 163.083 | 96.6667 | 32.25 | 333.083 |
| Sunday | 1 | Washington Bl | EB |   | 82.5 | 404.958 | 283.333 | 119.625 | 890.417 |
| Sunday | 1 | Washington Bl | WB |   | 81.875 | 393.917 | 298.125 | 108.833 | 882.75 |
| Sunday | 2 | Jefferson Bl | EB |   | 21.75 | 103.75 | 78.5833 |   | 204.083 |
| Sunday | 2 | Jefferson Bl | WB |   | 24.5833 | 109.333 | 67.75 |   | 201.667 |
| Sunday | 4 | Sepulveda Bl | NB | 13.875 | 110.167 | 562.167 | 359.925 | 128.708 | 1174.84 |
| Sunday | 4 | Sepulveda Bl | SB | 10.75 | 86.225 | 465.217 | 350.308 | 182.083 | 1094.58 |
| Sunday | 5 | Overland / Westwood | NB |   | 18.625 | 87.75 | 68.2083 |   | 174.583 |
| Sunday | 5 | Overland / Westwood | SB |   | 21.125 | 96.9583 | 58.3333 |   | 176.417 |
| Estimated from automatic passenger counter (APC) records expanded to the full schedule under PL-014 rev. 3. |   |   |   |   |   |   |   |   |   |
| Early before 6:00, AM Peak 6:00 to 8:59, Midday 9:00 to 14:59, PM Peak 15:00 to 18:59, Evening 19:00 to end of service. |   |   |   |   |   |   |   |   |   |
| Blank: no trips scheduled. Figures are rounded for display only, so rows may not add exactly to totals. |   |   |   |   |   |   |   |   |   |

**Sheet: Stops**

| Weekday Boardings, Alightings and Load by Stop, September 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Average weekday. Stops in the order served. |   |   |   |   |   |   |   |
| Route | Direction | Stop<br>sequence | Stop ID | Stop name | Average daily<br>ons<br>(passengers) | Average daily<br>offs<br>(passengers) | Average load<br>leaving stop<br>(passengers<br>per trip) |
| 1 | EB | 1 | 2101 | Pacific &amp; Windward | 348.746 | 0.9691 | 4.637 |
| 1 | EB | 2 | 2102 | Pacific &amp; Venice Way | 110.403 | 2.8878 | 6.0714 |
| 1 | EB | 3 | 2103 | Pacific &amp; Washington | 211.152 | 17.8389 | 8.6481 |
| 1 | EB | 4 | 2104 | Washington &amp; Via Marina | 100.197 | 12.9959 | 9.8107 |
| 1 | EB | 5 | 2105 | Washington &amp; Abbot Kinney | 186.157 | 36.7619 | 11.8027 |
| 1 | EB | 6 | 2106 | Washington &amp; Lincoln | 308.257 | 91.8465 | 14.6882 |
| 1 | EB | 7 | 2107 | Washington &amp; Glencoe | 125.343 | 53.3651 | 15.6479 |
| 1 | EB | 8 | 2108 | Washington &amp; Beethoven | 85.6738 | 44.1247 | 16.2019 |
| 1 | EB | 9 | 2109 | Washington &amp; Wade | 78.1392 | 50.5332 | 16.5699 |
| 1 | EB | 10 | 2110 | Washington &amp; Centinela | 182.292 | 135.776 | 17.1902 |
| 1 | EB | 11 | 2111 | Washington &amp; Inglewood | 131.797 | 120.944 | 17.3349 |
| 1 | EB | 12 | 2112 | Washington &amp; Berryman | 65.8377 | 67.2883 | 17.3155 |
| 1 | EB | 13 | 2113 | Washington &amp; Sepulveda | 163.899 | 230.801 | 16.4235 |
| 1 | EB | 14 | 2114 | Washington &amp; Elenda | 47.2585 | 83.7604 | 15.9368 |
| 1 | EB | 15 | 2115 | Washington &amp; Overland | 106.543 | 243.601 | 14.1094 |
| 1 | EB | 16 | 2116 | Washington &amp; Motor | 39.7593 | 107.569 | 13.2053 |
| 1 | EB | 17 | 2117 | Washington &amp; Madison | 32.6792 | 113.15 | 12.1323 |
| 1 | EB | 18 | 2118 | Washington &amp; Hughes | 25.2016 | 118.573 | 10.8874 |
| 1 | EB | 19 | 2119 | Washington &amp; Ince | 18.2519 | 134.459 | 9.3379 |
| 1 | EB | 20 | 3001 | Culver City Station | 0.743 | 701.088 | 0 |
| 1 | EB |   |   | Total | 2368.33 | 2368.33 |   |
| 1 | WB | 1 | 3002 | Culver City Station | 548.455 | 1.0072 | 7.3005 |
| 1 | WB | 2 | 2120 | Washington &amp; Ince | 107.1 | 5.4065 | 8.6564 |
| 1 | WB | 3 | 2121 | Washington &amp; Hughes | 103.779 | 9.522 | 9.912 |
| 1 | WB | 4 | 2122 | Washington &amp; Madison | 100.745 | 15.2855 | 11.0514 |
| 1 | WB | 5 | 2123 | Washington &amp; Motor | 89.3559 | 22.2709 | 11.9459 |
| 1 | WB | 6 | 2124 | Washington &amp; Overland | 209.891 | 68.3203 | 13.8335 |
| 1 | WB | 7 | 2125 | Washington &amp; Elenda | 82.144 | 31.9045 | 14.5034 |
| 1 | WB | 8 | 2126 | Washington &amp; Sepulveda | 232.093 | 116.693 | 16.042 |
| 1 | WB | 9 | 2127 | Washington &amp; Berryman | 70.185 | 48.4461 | 16.3319 |
| 1 | WB | 10 | 2128 | Washington &amp; Inglewood | 134.332 | 103.407 | 16.7442 |
| 1 | WB | 11 | 2129 | Washington &amp; Centinela | 155.048 | 152.967 | 16.772 |
| 1 | WB | 12 | 2130 | Washington &amp; Wade | 59.9929 | 67.9781 | 16.6655 |
| 1 | WB | 13 | 2131 | Washington &amp; Beethoven | 52.5987 | 74.1655 | 16.378 |
| 1 | WB | 14 | 2132 | Washington &amp; Glencoe | 72.8822 | 121.469 | 15.7301 |
| 1 | WB | 15 | 2133 | Washington &amp; Lincoln | 150.429 | 301.531 | 13.7154 |
| 1 | WB | 16 | 2134 | Washington &amp; Abbot Kinney | 70.7126 | 202.752 | 11.9549 |
| 1 | WB | 17 | 2135 | Washington &amp; Via Marina | 31.0114 | 112.676 | 10.866 |
| 1 | WB | 18 | 2136 | Pacific &amp; Washington | 45.9712 | 253.457 | 8.0996 |
| 1 | WB | 19 | 2137 | Pacific &amp; Venice Way | 18.3986 | 148.394 | 6.3663 |
| 1 | WB | 20 | 2138 | Pacific &amp; Windward | 1.2991 | 478.771 | 0 |
| 1 | WB |   |   | Total | 2336.42 | 2336.42 |   |
| 2 | EB | 1 | 2201 | Playa Vista &amp; Jefferson | 127.03 | 0.4416 | 3.2459 |
| 2 | EB | 2 | 2202 | Jefferson &amp; Lincoln | 122.246 | 3.3404 | 6.2947 |
| 2 | EB | 3 | 2203 | Jefferson &amp; McConnell | 47.1295 | 3.8109 | 7.4055 |
| 2 | EB | 4 | 2204 | Jefferson &amp; Alla | 41.7823 | 6.8324 | 8.3016 |
| 2 | EB | 5 | 2205 | Jefferson &amp; Centinela | 100.036 | 22.1834 | 10.2978 |
| 2 | EB | 6 | 2206 | Jefferson &amp; Grosvenor | 38.0597 | 9.3878 | 11.033 |
| 2 | EB | 7 | 2207 | Jefferson &amp; Inglewood | 55.4564 | 21.903 | 11.8934 |
| 2 | EB | 8 | 2208 | Jefferson &amp; Mesmer | 31.7107 | 15.6064 | 12.3063 |
| 2 | EB | 9 | 2209 | Jefferson &amp; Slauson | 59.1091 | 37.6567 | 12.8564 |
| 2 | EB | 10 | 2210 | Jefferson &amp; Sepulveda | 103.654 | 71.4392 | 13.6824 |
| 2 | EB | 11 | 2211 | Jefferson &amp; Machado | 25.7061 | 25.2394 | 13.6943 |
| 2 | EB | 12 | 2212 | Jefferson &amp; Overland | 57.8329 | 73.1768 | 13.3009 |
| 2 | EB | 13 | 2213 | Jefferson &amp; Duquesne | 21.9307 | 38.6557 | 12.8721 |
| 2 | EB | 14 | 2214 | Jefferson &amp; Higuera | 18.5258 | 37.8675 | 12.3761 |
| 2 | EB | 15 | 2215 | Jefferson &amp; National | 31.4137 | 78.5364 | 11.1678 |

… (141 more rows in the original file)

**Sheet: Max Load**

| Weekday Maximum Loads by Route and Time Period, September 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Maximum load point: the stop where the average load leaving the stop is highest, over the scheduled trips in the period. |   |   |   |   |   |   |   |   |   |
| Route | Route name | Direction | Time period | Maximum load point | Average<br>load<br>(passengers) | Seats<br>per bus | Load factor<br>(load ÷ seats) | Usable<br>records | Usable records<br>with load above<br>seats (%) |
| 1 | Washington Bl | EB | Early | Washington &amp; Centinela | 6.3364 | 38 | 0.1667 | 20 | 0 |
| 1 | Washington Bl | EB | AM Peak | Washington &amp; Berryman | 19.696 | 38 | 0.5183 | 179 | 0.0447 |
| 1 | Washington Bl | EB | Midday | Washington &amp; Berryman | 17.7896 | 38 | 0.4681 | 263 | 0.0152 |
| 1 | Washington Bl | EB | PM Peak | Washington &amp; Inglewood | 20.3472 | 38 | 0.5355 | 226 | 0.0265 |
| 1 | Washington Bl | EB | Evening | Washington &amp; Inglewood | 11.4484 | 38 | 0.3013 | 149 | 0 |
| 1 | Washington Bl | WB | Early | Washington &amp; Inglewood | 7.3549 | 38 | 0.1936 | 24 | 0 |
| 1 | Washington Bl | WB | AM Peak | Washington &amp; Inglewood | 13.1204 | 38 | 0.3453 | 168 | 0 |
| 1 | Washington Bl | WB | Midday | Washington &amp; Inglewood | 16.5653 | 38 | 0.4359 | 275 | 0 |
| 1 | Washington Bl | WB | PM Peak | Washington &amp; Centinela | 25.0271 | 38 | 0.6586 | 229 | 0.0655 |
| 1 | Washington Bl | WB | Evening | Washington &amp; Wade | 10.7948 | 38 | 0.2841 | 149 | 0 |
| 2 | Jefferson Bl | EB | Early | Jefferson &amp; Machado | 5.1808 | 38 | 0.1363 | 14 | 0 |
| 2 | Jefferson Bl | EB | AM Peak | Jefferson &amp; Sepulveda | 15.2792 | 38 | 0.4021 | 108 | 0.0185 |
| 2 | Jefferson Bl | EB | Midday | Jefferson &amp; Machado | 13.3296 | 38 | 0.3508 | 154 | 0 |
| 2 | Jefferson Bl | EB | PM Peak | Jefferson &amp; Sepulveda | 14.8242 | 38 | 0.3901 | 147 | 0 |
| 2 | Jefferson Bl | EB | Evening | Jefferson &amp; Sepulveda | 11.0493 | 38 | 0.2908 | 54 | 0 |
| 2 | Jefferson Bl | WB | Early | Jefferson &amp; Sepulveda | 4.8507 | 38 | 0.1277 | 12 | 0 |
| 2 | Jefferson Bl | WB | AM Peak | Jefferson &amp; Sepulveda | 9.9158 | 38 | 0.2609 | 115 | 0 |
| 2 | Jefferson Bl | WB | Midday | Jefferson &amp; Machado | 12.1185 | 38 | 0.3189 | 153 | 0 |
| 2 | Jefferson Bl | WB | PM Peak | Jefferson &amp; Sepulveda | 18.6689 | 38 | 0.4913 | 149 | 0.0268 |
| 2 | Jefferson Bl | WB | Evening | Jefferson &amp; Machado | 9.2603 | 38 | 0.2437 | 62 | 0 |
| 3 | Culver Bl Local | EB | Early | Culver &amp; Elenda | 2.7493 | 26 | 0.1057 | 12 | 0 |
| 3 | Culver Bl Local | EB | AM Peak | Culver &amp; Sepulveda | 6.5017 | 26 | 0.2501 | 79 | 0 |
| 3 | Culver Bl Local | EB | Midday | Culver &amp; Sepulveda | 6.6981 | 26 | 0.2576 | 118 | 0 |
| 3 | Culver Bl Local | EB | PM Peak | Culver &amp; Sepulveda | 7.165 | 26 | 0.2756 | 111 | 0 |
| 3 | Culver Bl Local | EB | Evening | Culver &amp; Sepulveda | 4.4568 | 26 | 0.1714 | 27 | 0 |
| 3 | Culver Bl Local | WB | Early | Culver &amp; Sawtelle | 2.5361 | 26 | 0.0975 | 13 | 0 |
| 3 | Culver Bl Local | WB | AM Peak | Culver &amp; Elenda | 5.4701 | 26 | 0.2104 | 78 | 0 |
| 3 | Culver Bl Local | WB | Midday | Culver &amp; Sepulveda | 5.8113 | 26 | 0.2235 | 119 | 0 |
| 3 | Culver Bl Local | WB | PM Peak | Culver &amp; Elenda | 8.9065 | 26 | 0.3426 | 109 | 0 |
| 3 | Culver Bl Local | WB | Evening | Culver &amp; Sepulveda | 4.9254 | 26 | 0.1894 | 27 | 0 |
| 4 | Sepulveda Bl | NB | Early | Sepulveda &amp; Palms | 9.9114 | 38 | 0.2608 | 62 | 0 |
| 4 | Sepulveda Bl | NB | AM Peak | Sepulveda &amp; Venice | 25.2288 | 38 | 0.6639 | 242 | 0.1405 |
| 4 | Sepulveda Bl | NB | Midday | Sepulveda &amp; Venice | 22.958 | 38 | 0.6042 | 311 | 0.045 |
| 4 | Sepulveda Bl | NB | PM Peak | Sepulveda &amp; Palms | 24.2495 | 38 | 0.6381 | 328 | 0.0549 |
| 4 | Sepulveda Bl | NB | Evening | Sepulveda &amp; Palms | 13.8234 | 38 | 0.3638 | 183 | 0.0055 |
| 4 | Sepulveda Bl | SB | Early | Sepulveda &amp; Washington | 8.8435 | 38 | 0.2327 | 55 | 0 |
| 4 | Sepulveda Bl | SB | AM Peak | Sepulveda &amp; Venice | 18.0916 | 38 | 0.4761 | 224 | 0.0089 |
| 4 | Sepulveda Bl | SB | Midday | Sepulveda &amp; Venice | 21.6206 | 38 | 0.569 | 339 | 0.0354 |
| 4 | Sepulveda Bl | SB | PM Peak | Sepulveda &amp; Washington | 31.9815 | 38 | 0.8416 | 299 | 0.2876 |
| 4 | Sepulveda Bl | SB | Evening | Sepulveda &amp; Venice | 14.2573 | 38 | 0.3752 | 197 | 0.0051 |
| 5 | Overland / Westwood | NB | Early | Overland &amp; National | 5.2607 | 38 | 0.1384 | 12 | 0 |
| 5 | Overland / Westwood | NB | AM Peak | Overland &amp; Palms | 14.0596 | 38 | 0.37 | 114 | 0 |
| 5 | Overland / Westwood | NB | Midday | Overland &amp; Venice | 12.1221 | 38 | 0.319 | 143 | 0 |
| 5 | Overland / Westwood | NB | PM Peak | Overland &amp; Palms | 13.3595 | 38 | 0.3516 | 144 | 0 |
| 5 | Overland / Westwood | NB | Evening | Overland &amp; Palms | 9.4787 | 38 | 0.2494 | 51 | 0 |
| 5 | Overland / Westwood | SB | Early | Overland &amp; Washington | 3.9004 | 38 | 0.1026 | 13 | 0 |
| 5 | Overland / Westwood | SB | AM Peak | Overland &amp; Venice | 10.4704 | 38 | 0.2755 | 114 | 0 |
| 5 | Overland / Westwood | SB | Midday | Overland &amp; Venice | 11.6267 | 38 | 0.306 | 137 | 0 |
| 5 | Overland / Westwood | SB | PM Peak | Overland &amp; Venice | 17.563 | 38 | 0.4622 | 138 | 0 |
| 5 | Overland / Westwood | SB | Evening | Overland &amp; Venice | 8.8129 | 38 | 0.2319 | 57 | 0 |
| Estimated from automatic passenger counter (APC) records expanded to the full schedule under PL-014 rev. 3. |   |   |   |   |   |   |   |   |   |
| Early before 6:00, AM Peak 6:00 to 8:59, Midday 9:00 to 14:59, PM Peak 15:00 to 18:59, Evening 19:00 to end of service, by scheduled start. |   |   |   |   |   |   |   |   |   |
| Usable records are counted trips that passed all four screening tests. The last column tests each record's own load leaving the maximum load point. |   |   |   |   |   |   |   |   |   |

**Sheet: Month**

| Monthly Ridership and Service, September 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trip averages times the days each trip operated. |   |   |   |   |   |   |   |   |   |
| Service type | Route | Route name | Days | Trips<br>scheduled | Trips<br>missed | Trips<br>operated | Boardings | Passenger<br>miles | Revenue<br>hours |
| Weekday | 1 | Washington Bl | 21 | 3150 | 19 | 3131 | 98192.1 | 305225 | 2656.61 |
| Weekday | 2 | Jefferson Bl | 21 | 1638 | 3 | 1635 | 39879.6 | 132528 | 1348.24 |
| Weekday | 3 | Culver Bl Local | 21 | 1092 | 1 | 1091 | 12545.6 | 36022.1 | 790.16 |
| Weekday | 4 | Sepulveda Bl | 21 | 3528 | 14 | 3514 | 143053 | 604288 | 4048.02 |
| Weekday | 5 | Overland / Westwood | 21 | 1638 | 15 | 1623 | 37128 | 120223 | 1470.02 |
| Weekday | Total | All routes | 21 | 11046 | 52 | 10994 | 330799 | 1,198,286.53 | 10313 |
| Saturday | 1 | Washington Bl | 4 | 384 | 4 | 380 | 8376.84 | 25980.4 | 305.14 |
| Saturday | 2 | Jefferson Bl | 4 | 168 | 2 | 166 | 2944.67 | 9891.18 | 128.39 |
| Saturday | 3 | Culver Bl Local | 4 | 96 | 0 | 96 | 782 | 2211.59 | 65.24 |
| Saturday | 4 | Sepulveda Bl | 4 | 464 | 2 | 462 | 13513.8 | 57517.4 | 499.44 |
| Saturday | 5 | Overland / Westwood | 4 | 168 | 1 | 167 | 2702.92 | 8706.28 | 140.88 |
| Saturday | Total | All routes | 4 | 1280 | 9 | 1271 | 28320.3 | 104307 | 1139.09 |
| Sunday | 1 | Washington Bl | 5 | 440 | 5 | 435 | 8748.58 | 27055.4 | 350.61 |
| Sunday | 2 | Jefferson Bl | 5 | 120 | 0 | 120 | 2028.75 | 6845.18 | 93.55 |
| Sunday | 4 | Sepulveda Bl | 5 | 450 | 4 | 446 | 11228.1 | 46773.9 | 481.62 |
| Sunday | 5 | Overland / Westwood | 5 | 120 | 3 | 117 | 1705.5 | 5383.86 | 99.34 |
| Sunday | Total | All routes | 5 | 1130 | 12 | 1118 | 23711 | 86058.2 | 1025.12 |
| System | Total | All routes | 30 | 13456 | 73 | 13383 | 382830 | 1,388,651.59 | 12477.3 |
| Estimated from automatic passenger counter (APC) records expanded to the full schedule under PL-014 rev. 3. |   |   |   |   |   |   |   |   |   |
| Days of service: Weekday 21, Saturday 4, Sunday 5. September 7: Labor Day - Sunday schedule. |   |   |   |   |   |   |   |   |   |
| Boardings, passenger miles and revenue hours are for trips operated. Figures are rounded for display only, so rows may not add exactly to totals. |   |   |   |   |   |   |   |   |   |

**Sheet: Coverage**

| Passenger Counter Coverage, September 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Trip records. Each rejected record is counted once, under the first test it fails. |   |   |   |   |   |   |   |   |   |   |
| Service type | Route | Route name | Records<br>received | Rejected:<br>duplicate | Rejected:<br>incomplete | Rejected:<br>no count | Rejected:<br>out of<br>balance | Usable<br>records | Usable share<br>of trips<br>operated (%) | Scheduled<br>trips filled |
| Weekday | 1 | Washington Bl | 1814 | 12 | 37 | 41 | 42 | 1682 | 0.5372 | 16 |
| Weekday | 2 | Jefferson Bl | 1071 | 8 | 29 | 11 | 55 | 968 | 0.592 | 0 |
| Weekday | 3 | Culver Bl Local | 743 | 5 | 26 | 8 | 11 | 693 | 0.6352 | 0 |
| Weekday | 4 | Sepulveda Bl | 2428 | 15 | 66 | 38 | 69 | 2240 | 0.6375 | 0 |
| Weekday | 5 | Overland / Westwood | 998 | 6 | 21 | 19 | 29 | 923 | 0.5687 | 0 |
| Weekday | Total | All routes | 7054 | 46 | 179 | 117 | 206 | 6506 | 0.5918 | 16 |
| Saturday | 1 | Washington Bl | 286 | 1 | 9 | 6 | 6 | 264 | 0.6947 | 1 |
| Saturday | 2 | Jefferson Bl | 126 | 0 | 5 | 1 | 1 | 119 | 0.7169 | 0 |
| Saturday | 3 | Culver Bl Local | 46 | 0 | 3 | 1 | 0 | 42 | 0.4375 | 0 |
| Saturday | 4 | Sepulveda Bl | 348 | 3 | 10 | 2 | 25 | 308 | 0.6667 | 1 |
| Saturday | 5 | Overland / Westwood | 118 | 0 | 6 | 1 | 2 | 109 | 0.6527 | 0 |
| Saturday | Total | All routes | 924 | 4 | 33 | 11 | 34 | 842 | 0.6625 | 2 |
| Sunday | 1 | Washington Bl | 260 | 3 | 7 | 1 | 19 | 230 | 0.5287 | 0 |
| Sunday | 2 | Jefferson Bl | 66 | 0 | 0 | 2 | 1 | 63 | 0.525 | 0 |
| Sunday | 4 | Sepulveda Bl | 343 | 6 | 14 | 6 | 7 | 310 | 0.6951 | 0 |
| Sunday | 5 | Overland / Westwood | 82 | 0 | 2 | 0 | 0 | 80 | 0.6838 | 0 |
| Sunday | Total | All routes | 751 | 9 | 23 | 9 | 27 | 683 | 0.6109 | 0 |
| System | Total | All routes | 8729 | 59 | 235 | 137 | 267 | 8031 | 0.6001 | 18 |
| Screening tests and fill rule: PL-014 rev. 3, Sections 2 and 4. A filled trip had no usable record in the month. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trips**

| Trip ID | Service type | Route | Direction | Time period | Scheduled start | Usable records | Filled (Y/N) | Average boardings | Average passenger miles | Average highest load (passengers) |
|---|---|---|---|---|---|---|---|---|---|---|
| 110001 | WKD | 1 | EB | Early | 05:00 | 10 | N | 12.7 | 39.2912 | 7.2662 |
| 110002 | WKD | 1 | EB | Early | 05:30 | 10 | N | 10.25 | 30.856 | 5.4592 |
| 110003 | WKD | 1 | EB | AM Peak | 06:00 | 12 | N | 15.5417 | 51.7764 | 9.5527 |
| 110004 | WKD | 1 | EB | AM Peak | 06:12 | 12 | N | 16.625 | 54.2036 | 9.4459 |
| 110005 | WKD | 1 | EB | AM Peak | 06:24 | 11 | N | 24.8182 | 78.4782 | 13.9381 |
| 110006 | WKD | 1 | EB | AM Peak | 06:36 | 17 | N | 25.2941 | 77.4647 | 14.0541 |
| 110007 | WKD | 1 | EB | AM Peak | 06:48 | 11 | N | 28.5 | 90.2357 | 16.625 |
| 110008 | WKD | 1 | EB | AM Peak | 07:00 | 13 | N | 25.5 | 77.8992 | 14.5537 |
| 110009 | WKD | 1 | EB | AM Peak | 07:12 | 13 | N | 29.1923 | 86.7001 | 15.603 |
| 110010 | WKD | 1 | EB | AM Peak | 07:24 | 16 | N | 38.9375 | 123.011 | 22.2787 |
| 110011 | WKD | 1 | EB | AM Peak | 07:36 | 0 | Y | 35.6997 | 111.125 | 19.696 |
| 110012 | WKD | 1 | EB | AM Peak | 07:48 | 10 | N | 56.55 | 170.395 | 30.375 |
| 110013 | WKD | 1 | EB | AM Peak | 08:00 | 11 | N | 45.3636 | 143.175 | 25.0338 |
| 110014 | WKD | 1 | EB | AM Peak | 08:12 | 12 | N | 46.9583 | 147.406 | 26.3836 |
| 110015 | WKD | 1 | EB | AM Peak | 08:24 | 11 | N | 46.1818 | 143.735 | 26.0047 |
| 110016 | WKD | 1 | EB | AM Peak | 08:36 | 18 | N | 47.75 | 150.211 | 26.4116 |
| 110017 | WKD | 1 | EB | AM Peak | 08:48 | 12 | N | 52.5833 | 161.059 | 29.3172 |
| 110018 | WKD | 1 | EB | Midday | 09:00 | 14 | N | 50.1071 | 160.469 | 29.0957 |
| 110019 | WKD | 1 | EB | Midday | 09:15 | 9 | N | 42.6667 | 133.463 | 23.7728 |
| 110020 | WKD | 1 | EB | Midday | 09:30 | 15 | N | 32.6667 | 106.812 | 18.6219 |
| 110021 | WKD | 1 | EB | Midday | 09:45 | 0 | Y | 32.473 | 101.437 | 17.7896 |
| 110022 | WKD | 1 | EB | Midday | 10:00 | 12 | N | 30.375 | 94.8001 | 17.0338 |
| 110023 | WKD | 1 | EB | Midday | 10:15 | 12 | N | 38.5417 | 120.028 | 21.4308 |
| 110024 | WKD | 1 | EB | Midday | 10:30 | 11 | N | 34.9091 | 112.057 | 19.9214 |
| 110025 | WKD | 1 | EB | Midday | 10:45 | 12 | N | 34.375 | 106.219 | 19.5155 |
| 110026 | WKD | 1 | EB | Midday | 11:00 | 17 | N | 22.2059 | 64.3869 | 10.9999 |
| 110027 | WKD | 1 | EB | Midday | 11:15 | 11 | N | 24.9545 | 78.4806 | 14.1108 |
| 110028 | WKD | 1 | EB | Midday | 11:30 | 12 | N | 25.5417 | 79.2993 | 14.3901 |
| 110029 | WKD | 1 | EB | Midday | 11:45 | 12 | N | 34.6667 | 108.001 | 19.3278 |
| 110030 | WKD | 1 | EB | Midday | 12:00 | 14 | N | 34.9643 | 112.725 | 20.7295 |
| 110031 | WKD | 1 | EB | Midday | 12:15 | 0 | Y | 32.473 | 101.437 | 17.7896 |
| 110032 | WKD | 1 | EB | Midday | 12:30 | 12 | N | 28.375 | 89.8692 | 16.6829 |
| 110033 | WKD | 1 | EB | Midday | 12:45 | 10 | N | 22.9 | 71.5894 | 12.526 |
| 110034 | WKD | 1 | EB | Midday | 13:00 | 12 | N | 26.7917 | 79.7284 | 14.0338 |
| 110035 | WKD | 1 | EB | Midday | 13:15 | 11 | N | 31.7727 | 100.61 | 18.4859 |
| 110036 | WKD | 1 | EB | Midday | 13:30 | 17 | N | 39.2059 | 125.497 | 21.5672 |
| 110037 | WKD | 1 | EB | Midday | 13:45 | 10 | N | 30.45 | 95.9207 | 17.647 |
| 110038 | WKD | 1 | EB | Midday | 14:00 | 13 | N | 33.4615 | 99.4535 | 16.8416 |
| 110039 | WKD | 1 | EB | Midday | 14:15 | 11 | N | 31.4091 | 94.3892 | 16.695 |
| 110040 | WKD | 1 | EB | Midday | 14:30 | 16 | N | 31.5938 | 96.3726 | 16.9739 |
| 110041 | WKD | 1 | EB | Midday | 14:45 | 0 | Y | 32.473 | 101.437 | 17.7896 |
| 110042 | WKD | 1 | EB | PM Peak | 15:00 | 12 | N | 35.0417 | 108.686 | 20.107 |
| 110043 | WKD | 1 | EB | PM Peak | 15:12 | 12 | N | 42.4583 | 130.607 | 23.712 |
| 110044 | WKD | 1 | EB | PM Peak | 15:24 | 12 | N | 37.75 | 123.577 | 21.8598 |
| 110045 | WKD | 1 | EB | PM Peak | 15:36 | 13 | N | 28.5385 | 90.7942 | 16.2908 |
| 110046 | WKD | 1 | EB | PM Peak | 15:48 | 16 | N | 36.1875 | 117.298 | 21.5573 |
| 110047 | WKD | 1 | EB | PM Peak | 16:00 | 9 | N | 41 | 127.673 | 22.5242 |
| 110048 | WKD | 1 | EB | PM Peak | 16:12 | 13 | N | 48.5769 | 147.76 | 27.2997 |
| 110049 | WKD | 1 | EB | PM Peak | 16:24 | 10 | N | 45.25 | 140.618 | 25.046 |
| 110050 | WKD | 1 | EB | PM Peak | 16:36 | 16 | N | 36.7188 | 115.815 | 20.7594 |
| 110051 | WKD | 1 | EB | PM Peak | 16:48 | 0 | Y | 36.9541 | 114.708 | 20.3472 |
| 110052 | WKD | 1 | EB | PM Peak | 17:00 | 12 | N | 33.3333 | 101.553 | 17.8518 |
| 110053 | WKD | 1 | EB | PM Peak | 17:12 | 10 | N | 35.7 | 110.346 | 19.3787 |
| 110054 | WKD | 1 | EB | PM Peak | 17:24 | 12 | N | 45 | 135.545 | 24.4584 |
| 110055 | WKD | 1 | EB | PM Peak | 17:36 | 12 | N | 45.25 | 145.535 | 25.6822 |
| 110056 | WKD | 1 | EB | PM Peak | 17:48 | 19 | N | 33.6316 | 107.085 | 18.878 |
| 110057 | WKD | 1 | EB | PM Peak | 18:00 | 10 | N | 29.45 | 88.6331 | 15.6634 |
| 110058 | WKD | 1 | EB | PM Peak | 18:12 | 10 | N | 28.1 | 82.9138 | 14.957 |
| 110059 | WKD | 1 | EB | PM Peak | 18:24 | 12 | N | 31.75 | 92.0176 | 16.9182 |

… (1,013 more rows in the original file)
