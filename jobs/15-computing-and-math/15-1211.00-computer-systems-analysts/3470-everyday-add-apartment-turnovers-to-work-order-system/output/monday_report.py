#!/usr/bin/env python3
"""
monday_report.py - WOTS Monday report for Facilities

    python monday_report.py                    (today, workorders.db in this folder)
    python monday_report.py --asof 2026-01-12 --db copy.db --out some.xlsx

Runs Mondays at 6:00, after nightly.py. Goes to J. Willis and the supers.
Tabs: Summary, Open Repairs, PM, Closed Last 7 Days, Turnovers
Uses add_workdays from nightly.py, so keep the two in the same folder.

W. Ross   2023-09-06  first version
K. Jacobs 2025-03-17  age buckets on Summary, Jack's request
S. Reid   2026-01-13  Turnovers tab, apartments in turnover on Summary
"""
import argparse
import datetime as dt
import os
import sqlite3

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from nightly import add_workdays

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = PatternFill("solid", fgColor="1F3A4D")
LATE = PatternFill("solid", fgColor="F6D5CF")
STATUS = {"O": "Open", "H": "Hold", "C": "Closed", "X": "Cancelled"}


def d(text):
    return dt.date.fromisoformat(text) if text else None


def start_sheet(wb, title, heading, columns):
    """columns: list of (header, width). Returns the sheet, data starts on row 4."""
    ws = wb.create_sheet(title)
    ws["A1"] = heading
    ws["A1"].font = Font(bold=True, size=13)
    head_row(ws, 3, [name for name, width in columns])
    for i, (name, width) in enumerate(columns, 1):
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "A4"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "3:3"
    return ws


def head_row(ws, r, names):
    for i, name in enumerate(names, 1):
        c = ws.cell(row=r, column=i, value=name)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, vertical="center")


def add_row(ws, values, late=False, bold=False):
    r = ws.max_row + 1
    for i, v in enumerate(values, 1):
        c = ws.cell(row=r, column=i, value=v)
        if isinstance(v, dt.date):
            c.number_format = "mm/dd/yy"
            c.alignment = Alignment(horizontal="left")
        if late:
            c.fill = LATE
        if bold:
            c.font = Font(bold=True)


def summary(wb, con, asof):
    ws = start_sheet(wb, "Summary", "WOTS Monday report - %s" % asof.strftime("%m/%d/%Y"), [
        ("Bldg", 8), ("Name", 26), ("Open repairs", 10), ("0-7 days", 9), ("8-14 days", 9),
        ("15-30 days", 9), ("Over 30 days", 9), ("Repairs past due", 10),
        ("Avg age, open repairs", 12), ("Open PM", 9), ("Open total", 9),
        ("Apts in turnover", 10)])
    tot = [0] * 9
    age_sum = 0
    for b in con.execute("SELECT * FROM buildings ORDER BY bldg_code").fetchall():
        # turnover work orders stay out of every count here, Open total included
        wos = con.execute("""SELECT * FROM v_open_work_orders
                             WHERE bldg_code = ? AND wo_type <> 'TRN'""",
                          (b["bldg_code"],)).fetchall()
        reps = [w for w in wos if w["wo_type"] == "REP"]
        ages = [(asof - d(w["opened_on"])).days for w in reps]
        counts = [
            len(reps),
            sum(a <= 7 for a in ages),
            sum(8 <= a <= 14 for a in ages),
            sum(15 <= a <= 30 for a in ages),
            sum(a > 30 for a in ages),
            sum(d(w["due_on"]) < asof for w in reps),
            sum(w["wo_type"] == "PM" for w in wos),
            len(wos),
            con.execute("""SELECT COUNT(*) FROM turnovers t JOIN units u ON u.unit_id = t.unit_id
                           WHERE t.status = 'O' AND u.bldg_code = ?""",
                        (b["bldg_code"],)).fetchone()[0]]
        avg = round(sum(ages) / len(ages), 1) if ages else None
        add_row(ws, [b["bldg_code"], b["name"]] + counts[:6] + [avg] + counts[6:])
        tot = [x + y for x, y in zip(tot, counts)]
        age_sum += sum(ages)
    avg = round(age_sum / tot[0], 1) if tot[0] else None
    add_row(ws, ["All", None] + tot[:6] + [avg] + tot[6:], bold=True)


def open_repairs(wb, con, asof):
    ws = start_sheet(wb, "Open Repairs", "Open repairs, oldest first", [
        ("WO", 9), ("Bldg", 7), ("Apt / location", 18), ("Description", 48), ("Pri", 5),
        ("Crew", 11), ("Opened", 11), ("Due", 11), ("Age, days", 8), ("Status", 9)])
    for w in con.execute("""SELECT * FROM v_open_work_orders WHERE wo_type = 'REP'
                            ORDER BY opened_on, wo_no"""):
        add_row(ws, [w["wo_no"], w["bldg_code"], w["apt"] or w["location"], w["description"],
                     w["priority"], w["crew_code"], d(w["opened_on"]), d(w["due_on"]),
                     (asof - d(w["opened_on"])).days, STATUS[w["status"]]],
                late=d(w["due_on"]) < asof)


def pm(wb, con, asof):
    ws = start_sheet(wb, "PM", "Open preventive maintenance, by due date", [
        ("WO", 9), ("Bldg", 7), ("Location", 18), ("Description", 48), ("Crew", 11),
        ("Opened", 11), ("Due", 11), ("Status", 9)])
    for w in con.execute("""SELECT * FROM v_open_work_orders WHERE wo_type = 'PM'
                            ORDER BY due_on, wo_no"""):
        add_row(ws, [w["wo_no"], w["bldg_code"], w["location"], w["description"],
                     w["crew_code"], d(w["opened_on"]), d(w["due_on"]), STATUS[w["status"]]],
                late=d(w["due_on"]) < asof)


def closed_last_week(wb, con, asof):
    ws = start_sheet(wb, "Closed Last 7 Days", "Repairs closed in the last 7 days", [
        ("WO", 9), ("Bldg", 7), ("Apt / location", 18), ("Description", 48), ("Crew", 11),
        ("Opened", 11), ("Closed", 11), ("Days to close", 9), ("Hours", 8), ("Materials $", 11)])
    since = (asof - dt.timedelta(days=7)).isoformat()
    for w in con.execute("""SELECT w.*, u.apt FROM work_orders w
                            LEFT JOIN units u ON u.unit_id = w.unit_id
                            WHERE w.wo_type = 'REP' AND w.status = 'C'
                              AND w.closed_on >= ? AND w.closed_on < ?
                            ORDER BY w.closed_on, w.wo_no""", (since, asof.isoformat())):
        add_row(ws, [w["wo_no"], w["bldg_code"], w["apt"] or w["location"], w["description"],
                     w["crew_code"], d(w["opened_on"]), d(w["closed_on"]),
                     (d(w["closed_on"]) - d(w["opened_on"])).days,
                     w["labor_hours"], w["material_cost"]])


def turnovers(wb, con, asof):
    ws = start_sheet(wb, "Turnovers", "Apartments in turnover, longest empty first", [
        ("Bldg", 10), ("Apt", 9), ("Type", 10), ("Keys back", 11), ("Days empty", 8),
        ("Step", 28), ("Crew", 11), ("WO", 9), ("Step due", 11), ("Step flag", 15),
        ("Target ready", 11), ("Late?", 8)])
    # one line per step that is out; the apartment's own columns on its first line only
    for t in con.execute("""SELECT t.*, u.bldg_code, u.apt, y.name AS type_name, y.target_workdays
                            FROM turnovers t
                            JOIN units u ON u.unit_id = t.unit_id
                            JOIN turnover_types y ON y.turnover_type = t.turnover_type
                            WHERE t.status = 'O'
                            ORDER BY t.keys_back, u.bldg_code, u.apt""").fetchall():
        target = add_workdays(con, d(t["keys_back"]), t["target_workdays"])
        late = target < asof
        left = [t["type_name"], d(t["keys_back"]), (asof - d(t["keys_back"])).days]
        right = [target, "Late" if late else "No"]
        steps = con.execute("""SELECT v.*, s.description AS step FROM v_open_work_orders v
                               JOIN turnover_steps s ON s.step_no = v.step_no
                               WHERE v.turnover_id = ? ORDER BY v.step_no""",
                            (t["turnover_id"],)).fetchall()
        for w in steps or [None]:
            flags = []
            if w is None:           # only between a close and the next nightly
                mid = ["No step out", None, None, None, None]
            else:
                if w["status"] == "H":
                    flags.append("Hold")
                if d(w["due_on"]) < asof:
                    flags.append("Past due" if not flags else "past due")
                mid = [w["step"], w["crew_code"], w["wo_no"], d(w["due_on"]),
                       ", ".join(flags) or None]
            add_row(ws, [t["bldg_code"], t["apt"]] + left + mid + right)
            for col in (5, 8):      # numbers sitting right up against text
                ws.cell(row=ws.max_row, column=col).alignment = Alignment(horizontal="left")
            if flags:
                for col in (9, 10):
                    ws.cell(row=ws.max_row, column=col).fill = LATE
            if late and right[0]:
                for col in (11, 12):
                    ws.cell(row=ws.max_row, column=col).fill = LATE
            left, right = [None] * 3, [None] * 2

    r = ws.max_row + 3
    ws.cell(row=r, column=1, value="Finished in the last 90 days").font = Font(bold=True, size=13)
    head_row(ws, r + 2, ["Type", "Finished", "Avg days to ready", "Made target"])
    since = (asof - dt.timedelta(days=90)).isoformat()
    total = []
    for y in con.execute("SELECT * FROM turnover_types ORDER BY target_workdays DESC").fetchall():
        done = [((d(t["ready_on"]) - d(t["keys_back"])).days,
                 d(t["ready_on"]) <= add_workdays(con, d(t["keys_back"]), y["target_workdays"]))
                for t in con.execute("""SELECT * FROM turnovers
                                        WHERE status = 'C' AND turnover_type = ?
                                          AND ready_on >= ? AND ready_on <= ?""",
                                     (y["turnover_type"], since, asof.isoformat()))]
        finished_row(ws, y["name"], done)
        total += done
    finished_row(ws, "Both", total, bold=True)


def finished_row(ws, name, done, bold=False):
    """done: list of (days from keys back to ready, made target or not)"""
    avg = round(sum(days for days, made in done) / len(done), 1) if done else None
    add_row(ws, [name, len(done), avg, sum(made for days, made in done)], bold=bold)
    ws.cell(row=ws.max_row, column=3).number_format = "0.0"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--db", default=os.path.join(HERE, "workorders.db"))
    ap.add_argument("--out")
    a = ap.parse_args()
    asof = dt.date.fromisoformat(a.asof)
    out = a.out or os.path.join(HERE, "WOTS_Monday_%s.xlsx" % asof.isoformat())
    con = sqlite3.connect(a.db)
    con.row_factory = sqlite3.Row
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = "WOTS"
    summary(wb, con, asof)
    open_repairs(wb, con, asof)
    pm(wb, con, asof)
    closed_last_week(wb, con, asof)
    turnovers(wb, con, asof)
    wb.save(out)
    print("Wrote", out)


if __name__ == "__main__":
    main()
