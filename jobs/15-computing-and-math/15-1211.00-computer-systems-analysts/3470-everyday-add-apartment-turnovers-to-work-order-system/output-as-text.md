# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## monday\_report.py

[Open the file](output/monday_report.py) · Python code, 11 KB

```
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
```

## nightly.py

[Open the file](output/nightly.py) · Python code, 6 KB

```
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
```

## README.txt

[Open the file](output/README.txt) · text, 9 KB

```
WOTS - Work Order Tracking System
Convent Hill Housing Services, IT
Last edited 1/13/2026 SR
=================================================================

WHAT IT IS
  In-house work order system for Facilities. One SQLite database
  (workorders.db), a web front end (Kai has the screens), and two
  scheduled Python scripts. Facilities uses it for repairs (REP),
  preventive maintenance (PM) and apartment turnovers (TRN). Calls
  closed before 7/1/2025 are in the archive file, not here.
  Turnovers go back to 9/8/2025, from Doris's tracker.

WHERE IT RUNS
  CHHS-APP02, D:\WOTS.  Python 3.11, openpyxl 3.1, SQLite 3.40.
  Nothing else is installed on that box.
  Backup: nightly copy to \\CHHS-FS01\backup\wots, kept 30 days.

SCHEDULED JOBS
  nightly.py         every day 5:00 AM   puts out PM work orders and
                                         the next turnover steps
  monday_report.py   Mondays 6:00 AM     Excel report to J. Willis
                                         and the supers
  Both take --asof YYYY-MM-DD and --db path for testing on a copy.
  monday_report.py uses add_workdays() from nightly.py. Keep them in
  the same folder.

TABLES
  buildings       one row per building
  units           one row per apartment. apt is text ("4B", "304").
  trades          SUP super, JAN porters, GEN general maintenance,
                  PLB plumbing, ELE electrical, PNT paint, FLR floors,
                  HVC heat/boiler, EXT exterminator
  crews           who does the work. X- in front means outside vendor.
  default_crews   the regular crew for each building and trade. The
                  screens fill crew_code from here; it can be changed
                  on the work order.
  priorities      1 emergency, 2 urgent, 3 routine, 4 can wait.
                  On a repair, due_on = opened_on + target_days
                  (calendar days).
  holidays        office holidays, for add_workdays() in nightly.py.
                  HR sends the list each December.
  pm_schedules    recurring maintenance. nightly.py moves next_due
                  ahead when it puts a work order out.
  work_orders     everything. See below.
  job_log         what the scheduled jobs did
  turnovers            one row per apartment turnover. See TURNOVERS.
  turnover_types       STD Standard, LGT Light, and the target in
                       workdays from keys back to ready
  turnover_steps       the nine steps: description, trade, workdays
  turnover_step_order  which steps each type has, and what each one
                       waits for

WORK_ORDERS
  wo_no        next number is the highest one plus 1
  wo_type      REP, PM or TRN
  unit_id      blank for common areas; then location says where
  status       O open, H hold, C closed, X cancelled
  closed_on    trigger fills it with today if the screen leaves it
               blank on close. Also set on cancel.
  opened_by    network ID, or frontdesk / portal / nightly /
               tracker (loaded from Doris's tracker)
  pm_id        set on PM work orders only
  turnover_id  set on TRN work orders only, always both. New columns,
  step_no      last in the table. One work order per step per
               turnover; the database refuses a second one.
  due_on       on TRN, workdays for the step from turnover_steps,
               counted from opened_on. Not priorities.target_days.
  Dates are text, YYYY-MM-DD.

VIEW
  v_open_work_orders   status O or H, with the apartment number.
                       The report and the Open screen both read this.
                       TRN work orders show up here too. turnover_id
                       and step_no are new, last two columns.

TURNOVERS
  How it runs
    Somebody adds a row to turnovers. nightly.py puts out step 1 the
    morning after keys_back, then each next step the morning after
    the step(s) ahead of it are closed. Crew comes from default_crews,
    priority 3. Cancelled counts as done. Open or on hold does not.
    When the last step is closed the turnover closes by itself.

  Steps (trade, workdays)         goes out after
                                  Standard     Light
    1 Move-out inspection  SUP 1  keys back    keys back
    2 Clean-out, locks     JAN 2  1            1
    3 Punch list repairs   GEN 5  2            -
    4 Plumbing check       PLB 2  2            2
    5 Electric, smoke/CO   ELE 2  2            2
    6 Paint                PNT 3  3, 4 and 5   4 and 5
    7 Floors               FLR 2  6            -
    8 Final clean          JAN 1  7            6
    9 Final inspection     SUP 1  8            8
    Target, keys back to ready: Standard 20 workdays, Light 14.
    These live in the tables, not in the code. One row in
    turnover_step_order per step waited for; after_step 0 = keys back.
    The highest step_no has to stay the final inspection.

  turnovers columns
    turnover_id    assigned by the database
    unit_id        required
    turnover_type  required. STD or LGT
    keys_back      required. YYYY-MM-DD
    status         O open, C ready, X cancelled. Starts as O
    ready_on       day the final inspection was closed
    opened_by      required. Network ID. "tracker" = loaded from
                   Doris's tracker
    notes          optional
    Not stored: target date. It is add_workdays(keys_back,
    target_workdays). Late = that date has gone by.

WHAT THE TURNOVER SCREEN WRITES  (Kai)
  Run PRAGMA foreign_keys = ON on the connection, same as nightly.

  Open a turnover. One row, nothing in work_orders:
    INSERT INTO turnovers
      (unit_id, turnover_type, keys_back, opened_by, notes)
    VALUES (?, 'STD', '2026-01-20', 'drobertson', NULL);
    Check the date on the screen: real date, YYYY-MM-DD, not later
    than today. If the apartment already has one open the database
    refuses it (UNIQUE constraint failed: turnovers.unit_id). Show
    that as "already in turnover".

  Work a step. Same as any work order, on the work order screen:
    done         status 'C', with closed_on, hours, materials
    not needed   status 'X'
    hold         status 'H', back to 'O' to resume
    reopen       status 'O' and closed_on NULL, in one UPDATE.
                 Steps already out stay out.
    If the final inspection fails, leave it open until it passes.
    Cancelling it counts as done and marks the apartment ready, so
    better not to offer Cancel on step 9.

  Change type, keys back or notes while it is open:
    UPDATE turnovers SET turnover_type = 'LGT' WHERE turnover_id = ?;
    Going to Light, also cancel the punch list or floors work order
    if one is out.

  Cancel the whole turnover (opened by mistake). Both, in this
  order, in one transaction:
    UPDATE turnovers SET status = 'X'
     WHERE turnover_id = ? AND status = 'O';
    UPDATE work_orders SET status = 'X'
     WHERE turnover_id = ? AND status IN ('O','H');

  Do not write
    - status 'C' or ready_on on turnovers. Triggers do it when step 9
      is closed, and undo it if step 9 is reopened.
    - TRN work orders. nightly.py puts them out.

  To show the open ones and the steps that are out:
    SELECT t.turnover_id, u.bldg_code, u.apt, t.turnover_type,
           t.keys_back, v.step_no, s.description, v.crew_code,
           v.wo_no, v.due_on, v.status
      FROM turnovers t
      JOIN units u ON u.unit_id = t.unit_id
      LEFT JOIN v_open_work_orders v ON v.turnover_id = t.turnover_id
      LEFT JOIN turnover_steps s ON s.step_no = v.step_no
     WHERE t.status = 'O'
     ORDER BY t.keys_back, t.turnover_id, v.step_no;
    No step on a row means the next one goes out at 5:00 AM.

  Check on the screens we already have
    - anything that treats "not PM" as a repair now gets TRN too
    - the new work order form should offer REP only, not TRN
    - on a TRN, changing priority must not recalculate due_on
    - INSERTs into work_orders need column names; there are two more
      columns now

UPGRADE TO TURNOVERS  (once, upgrade_turnovers.py)
  1. Stop the web front end. Back up workorders.db, nightly.py and
     monday_report.py.
  2. Put the new nightly.py, monday_report.py, upgrade_turnovers.py
     and "Turnover Tracker.xlsx" in D:\WOTS.
  3. python upgrade_turnovers.py
     It either finishes and prints the counts, or says STOPPED and
     leaves the database as it was. If it stops and you put the old
     database to use, put the old scripts back too: the new ones
     need the new tables.
  4. Read what it printed. "NOT SWITCHED" is a TURNOVER job still
     sitting in the repairs because its apartment is not on the
     tracker. Ignore it if it is cancelled (status X). Otherwise
     open the turnover and, BEFORE the next nightly, tie
     the job to it, or a second one goes out for the same step (3
     punch list, 6 paint):
       UPDATE work_orders SET wo_type = 'TRN', turnover_id = ?,
              step_no = ? WHERE wo_no = ?;
  5. Start the web front end.
  Catching up: close steps with the day they were really finished,
  then run nightly.py by hand to put the next ones out. It can be run
  as many times as it takes the same day.
  From here on nobody keys TURNOVER jobs in as repairs.

CHANGES
  2023-08-14  WR  went live
  2024-02-05  WR  lead_days on pm_schedules
  2024-11-20  KJ  holidays table
  2025-03-17  KJ  age buckets on Monday report
  2025-11-18  KJ  2026 holidays loaded
  2026-01-13  SR  turnovers: new tables, TRN work orders, Turnovers
                  tab, apartments in turnover on Summary
```

## upgrade\_turnovers.py

[Open the file](output/upgrade_turnovers.py) · Python code, 17 KB

```
#!/usr/bin/env python3
"""
upgrade_turnovers.py - one-time upgrade: adds apartment turnovers to WOTS

    python upgrade_turnovers.py                (workorders.db and Turnover Tracker.xlsx
                                                in this folder)
    python upgrade_turnovers.py --db copy.db --tracker "Turnover Tracker.xlsx"

1. Adds the turnover tables and lets work_orders hold turnover work (wo_type TRN)
2. Loads Doris's tracker, finished turnovers included
3. Switches the punch list and paint jobs she keyed as repairs over to their turnover
4. Puts out the step each open apartment is on now

It is one transaction. If anything looks wrong it says what, and the database is left
exactly as it was. It will not run a second time on the same database.
Back up first, and stop the web front end while it runs.

S. Reid  2026-01-13  first version
"""
import argparse
import datetime as dt
import os
import re
import sqlite3
import sys

from openpyxl import load_workbook

from nightly import add_workdays, next_wo_no

HERE = os.path.dirname(os.path.abspath(__file__))

# work_orders is rebuilt because SQLite cannot change the CHECK on wo_type in place.
# The old columns keep their names and order; turnover_id and step_no go on the end.
OLD_COLS = """wo_no, wo_type, bldg_code, unit_id, location, trade_code, crew_code, priority,
  description, opened_on, opened_by, due_on, status, closed_on, labor_hours, material_cost,
  pm_id, notes"""

SCHEMA = [
    """CREATE TABLE turnover_types (
  turnover_type TEXT PRIMARY KEY, name TEXT NOT NULL, target_workdays INTEGER NOT NULL)""",
    """CREATE TABLE turnover_steps (
  step_no INTEGER PRIMARY KEY, description TEXT NOT NULL,
  trade_code TEXT NOT NULL REFERENCES trades(trade_code), workdays INTEGER NOT NULL)""",
    """CREATE TABLE turnover_step_order (
  turnover_type TEXT NOT NULL REFERENCES turnover_types(turnover_type),
  step_no INTEGER NOT NULL REFERENCES turnover_steps(step_no),
  after_step INTEGER NOT NULL,
  PRIMARY KEY (turnover_type, step_no, after_step))""",
    """CREATE TABLE turnovers (
  turnover_id INTEGER PRIMARY KEY,
  unit_id INTEGER NOT NULL REFERENCES units(unit_id),
  turnover_type TEXT NOT NULL REFERENCES turnover_types(turnover_type),
  keys_back TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'O' CHECK (status IN ('O','C','X')),
  ready_on TEXT,
  opened_by TEXT NOT NULL,
  notes TEXT,
  CHECK ((status = 'C') = (ready_on IS NOT NULL)))""",
    "CREATE UNIQUE INDEX ux_turnover_open ON turnovers(unit_id) WHERE status = 'O'",
    "DROP VIEW v_open_work_orders",
    """CREATE TABLE work_orders_new (
  wo_no INTEGER PRIMARY KEY,
  wo_type TEXT NOT NULL CHECK (wo_type IN ('REP','PM','TRN')),
  bldg_code TEXT NOT NULL REFERENCES buildings(bldg_code),
  unit_id INTEGER REFERENCES units(unit_id),
  location TEXT,
  trade_code TEXT NOT NULL REFERENCES trades(trade_code),
  crew_code TEXT REFERENCES crews(crew_code),
  priority INTEGER NOT NULL DEFAULT 3 REFERENCES priorities(priority),
  description TEXT NOT NULL,
  opened_on TEXT NOT NULL,
  opened_by TEXT NOT NULL,
  due_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'O' CHECK (status IN ('O','H','C','X')),
  closed_on TEXT,
  labor_hours REAL,
  material_cost REAL,
  pm_id INTEGER REFERENCES pm_schedules(pm_id),
  notes TEXT,
  turnover_id INTEGER REFERENCES turnovers(turnover_id),
  step_no INTEGER REFERENCES turnover_steps(step_no),
  CHECK ((wo_type = 'TRN') = (turnover_id IS NOT NULL)),
  CHECK ((turnover_id IS NULL) = (step_no IS NULL)))""",
    "INSERT INTO work_orders_new (%s) SELECT %s FROM work_orders" % (OLD_COLS, OLD_COLS),
    "DROP TABLE work_orders",
    "ALTER TABLE work_orders_new RENAME TO work_orders",
    "CREATE INDEX ix_wo_status ON work_orders(status, bldg_code)",
    "CREATE INDEX ix_wo_unit ON work_orders(unit_id)",
    "CREATE UNIQUE INDEX ux_wo_turnover_step ON work_orders(turnover_id, step_no)",
    """CREATE TRIGGER trg_wo_close AFTER UPDATE OF status ON work_orders
WHEN NEW.status IN ('C','X') AND NEW.closed_on IS NULL
BEGIN
  UPDATE work_orders SET closed_on = date('now','localtime') WHERE wo_no = NEW.wo_no;
END""",
    # last step closed: the apartment is ready that day. Reopened: it is not.
    """CREATE TRIGGER trg_turnover_ready AFTER UPDATE OF status, closed_on ON work_orders
WHEN NEW.step_no = (SELECT MAX(step_no) FROM turnover_steps)
 AND NEW.status IN ('C','X') AND NEW.closed_on IS NOT NULL
BEGIN
  UPDATE turnovers SET status = 'C', ready_on = NEW.closed_on
  WHERE turnover_id = NEW.turnover_id AND status <> 'X';
END""",
    """CREATE TRIGGER trg_turnover_reopen AFTER UPDATE OF status ON work_orders
WHEN NEW.step_no = (SELECT MAX(step_no) FROM turnover_steps)
 AND NEW.status IN ('O','H') AND OLD.status IN ('C','X')
BEGIN
  UPDATE turnovers SET status = 'O', ready_on = NULL
  WHERE turnover_id = NEW.turnover_id AND status = 'C';
END""",
    """CREATE VIEW v_open_work_orders AS
  SELECT w.wo_no, w.wo_type, w.bldg_code, u.apt, w.location, w.trade_code, w.crew_code,
         w.priority, w.description, w.opened_on, w.opened_by, w.due_on, w.status, w.notes,
         w.turnover_id, w.step_no
  FROM work_orders w LEFT JOIN units u ON u.unit_id = w.unit_id
  WHERE w.status IN ('O','H')""",
]

# Doris's steps, 1/9/2026
TYPES = [("STD", "Standard", 20), ("LGT", "Light", 14)]
STEPS = [
    (1, "Move-out inspection", "SUP", 1),
    (2, "Clean-out and lock change", "JAN", 2),
    (3, "Punch list repairs", "GEN", 5),
    (4, "Plumbing check", "PLB", 2),
    (5, "Electric, smoke/CO check", "ELE", 2),
    (6, "Paint", "PNT", 3),
    (7, "Floors", "FLR", 2),
    (8, "Final clean", "JAN", 1),
    (9, "Final inspection", "SUP", 1)]
# step: the steps it goes out after. 0 is keys back.
ORDER = {
    "STD": {1: [0], 2: [1], 3: [2], 4: [2], 5: [2], 6: [3, 4, 5], 7: [6], 8: [7], 9: [8]},
    "LGT": {1: [0], 2: [1], 4: [2], 5: [2], 6: [4, 5], 8: [6], 9: [8]}}
LAST = 9

HEADER = ["Bldg", "Apt", "Type", "Keys back", "Inspect", "Clean-out / locks", "Punch list",
          "Punch WO #", "Plumb", "Elec", "Paint", "Paint WO #", "Floors", "Final clean",
          "Final insp = READY", "Notes"]
STEP_COL = {1: 4, 2: 5, 3: 6, 4: 8, 5: 9, 6: 10, 7: 12, 8: 13, 9: 14}    # 0 = Bldg
WO_COL = {3: 7, 6: 11}
TRACKER_TYPE = {"Std": "STD", "Light": "LGT"}


class Stop(Exception):
    """Something is not as expected. Nothing gets saved."""


def iso(v, where):
    if not isinstance(v, dt.datetime):
        raise Stop("%s: expected a date, found %r" % (where, v))
    return v.date().isoformat()


def apt_key(v):
    """5-C, 5c and 5C are the same apartment."""
    return re.sub(r"[^0-9A-Z]", "", str(v).upper())


def read_tracker(path):
    ws = load_workbook(path, data_only=True).active
    if [c.value for c in ws[4]] != HEADER:
        raise Stop("Tracker: the column headings on row 4 are not the ones this was written for")
    rows = []
    for n, v in enumerate(ws.iter_rows(min_row=5, values_only=True), 5):
        if all(x is None for x in v):
            continue
        where = "Tracker row %d (%s %s)" % (n, v[0], v[1])
        if v[2] not in TRACKER_TYPE:
            raise Stop("%s: type is %r, not Std or Light" % (where, v[2]))
        t = {"where": where, "bldg": v[0], "apt": v[1], "type": TRACKER_TYPE[v[2]],
             "keys_back": iso(v[3], where + " Keys back"), "notes": v[15],
             "steps": {}, "wo": {}}
        for step, col in STEP_COL.items():
            x, label = v[col], where + " " + HEADER[col]
            if step not in ORDER[t["type"]]:
                if x not in ("-", None):
                    raise Stop("%s: not part of a Light, but it says %r" % (label, x))
            elif x == "n/a":
                t["steps"][step] = "n/a"
            elif x is not None:
                t["steps"][step] = iso(x, label)
            no = v[WO_COL[step]] if step in WO_COL else None
            if no not in ("-", None):
                if step not in ORDER[t["type"]] or not isinstance(no, int):
                    raise Stop("%s: did not expect work order number %r" % (label, no))
                t["wo"][step] = no
        rows.append(t)
    return rows


def convert(con, t, wo_no, step):
    """Make a repair she keyed into this turnover's step. Nothing else on it changes."""
    con.execute("UPDATE work_orders SET wo_type = 'TRN', turnover_id = ?, step_no = ? "
                "WHERE wo_no = ?", (t["id"], step, wo_no))


def switch_over(con, t):
    """The work orders whose numbers are on this tracker row."""
    for step, wo_no in sorted(t["wo"].items()):
        where = "%s, WO %s" % (t["where"], wo_no)
        w = con.execute("SELECT * FROM work_orders WHERE wo_no = ?", (wo_no,)).fetchone()
        if w is None:
            raise Stop(where + ": no such work order")
        if (w["wo_type"] != "REP" or w["unit_id"] != t["unit_id"]
                or w["trade_code"] != STEPS[step - 1][2]):
            raise Stop(where + ": is not a repair for step '%s' on this apartment" % STEPS[step - 1][1])
        want = t["steps"].get(step)
        if want == "n/a" and w["status"] != "X":
            raise Stop(where + ": tracker says n/a, WOTS does not have it cancelled")
        if want not in (None, "n/a") and (w["status"], w["closed_on"]) != ("C", want):
            raise Stop("%s: tracker says finished %s, WOTS has status %s, closed %s"
                       % (where, want, w["status"], w["closed_on"]))
        # blank on the tracker is fine whatever WOTS says: it may have closed since
        convert(con, t, wo_no, step)


def switch_over_unlisted(con, turnovers):
    """TURNOVER jobs keyed as repairs after she last saved the tracker."""
    moved, left = [], []
    step_for = {"GEN": 3, "PNT": 6}
    for w in con.execute("""SELECT w.*, u.apt FROM work_orders w
                            LEFT JOIN units u ON u.unit_id = w.unit_id
                            WHERE w.wo_type = 'REP' AND w.description LIKE 'TURNOVER%'
                            ORDER BY w.wo_no""").fetchall():
        step = step_for.get(w["trade_code"])
        fits = [t for t in turnovers
                if LAST not in t["steps"] and t["unit_id"] == w["unit_id"]
                and w["opened_on"] >= t["keys_back"] and w["status"] != "X"
                and step in ORDER[t["type"]] and step not in t["steps"] and step not in t["wo"]]
        if fits:
            convert(con, fits[0], w["wo_no"], step)
            fits[0]["wo"][step] = w["wo_no"]
            moved.append(w)
        else:
            left.append(w)
    return moved, left


def add_steps(con, t):
    """Work orders for the steps she never put in WOTS: the finished ones with her date,
    and the ones the apartment is on now. Each went out the day the step before finished."""
    waits = ORDER[t["type"]]
    made = 0
    done = {0: t["keys_back"]}                          # step -> day it finished
    for step in sorted(waits):
        w = con.execute("SELECT * FROM work_orders WHERE turnover_id = ? AND step_no = ?",
                        (t["id"], step)).fetchone()
        if w is not None:
            if w["status"] in ("C", "X"):
                done[step] = w["closed_on"]
            continue
        says = t["steps"].get(step)
        if not all(a in done for a in waits[step]):
            if says is not None:
                raise Stop("%s: step %d is filled in but a step ahead of it is not"
                           % (t["where"], step))
            continue
        out_on = max(done[a] for a in waits[step])
        status, closed = "O", None
        if says == "n/a":
            status, closed = "X", out_on
        elif says is not None:
            status, closed = "C", says
            if closed < out_on:
                raise Stop("%s: step %d finished %s, before the step ahead of it (%s)"
                           % (t["where"], step, closed, out_on))
        no, what, trade, workdays = STEPS[step - 1]
        crew = con.execute("SELECT crew_code FROM default_crews WHERE bldg_code = ? "
                           "AND trade_code = ?", (t["bldg"], trade)).fetchone()
        con.execute(
            """INSERT INTO work_orders
                 (wo_no, wo_type, bldg_code, unit_id, trade_code, crew_code, priority, description,
                  opened_on, opened_by, due_on, status, closed_on, turnover_id, step_no)
               VALUES (?, 'TRN', ?, ?, ?, ?, 3, ?, ?, 'tracker', ?, ?, ?, ?, ?)""",
            (next_wo_no(con), t["bldg"], t["unit_id"], trade, crew[0] if crew else None,
             "TURNOVER - " + what, out_on,
             add_workdays(con, dt.date.fromisoformat(out_on), workdays).isoformat(),
             status, closed, t["id"], step))
        made += 1
        if closed:
            done[step] = closed
    if LAST in done:
        con.execute("UPDATE turnovers SET status = 'C', ready_on = ? WHERE turnover_id = ?",
                    (done[LAST], t["id"]))
    return made


def upgrade(con, tracker):
    if con.execute("SELECT 1 FROM sqlite_master WHERE name = 'turnovers'").fetchone():
        raise Stop("This database has already been upgraded")
    con.execute("CREATE TEMP TABLE before AS SELECT %s FROM work_orders" % OLD_COLS)

    for sql in SCHEMA:
        con.execute(sql)
    con.executemany("INSERT INTO turnover_types VALUES (?, ?, ?)", TYPES)
    con.executemany("INSERT INTO turnover_steps VALUES (?, ?, ?, ?)", STEPS)
    con.executemany("INSERT INTO turnover_step_order VALUES (?, ?, ?)",
                    [(kind, step, a) for kind in ORDER for step in ORDER[kind]
                     for a in ORDER[kind][step]])

    units = {(u["bldg_code"], apt_key(u["apt"])): u["unit_id"]
             for u in con.execute("SELECT * FROM units")}
    made = 0
    for t in tracker:
        t["unit_id"] = units.get((t["bldg"], apt_key(t["apt"])))
        if t["unit_id"] is None:
            raise Stop(t["where"] + ": no such apartment in WOTS")
        # finished ones go in as finished, so the same apartment can be on the list twice
        ready = t["steps"].get(LAST)
        if ready == "n/a":
            raise Stop(t["where"] + ": final inspection is n/a, so there is no ready date")
        try:
            t["id"] = con.execute(
                """INSERT INTO turnovers (unit_id, turnover_type, keys_back, status, ready_on,
                                          opened_by, notes)
                   VALUES (?, ?, ?, ?, ?, 'tracker', ?)""",
                (t["unit_id"], t["type"], t["keys_back"], "C" if ready else "O", ready,
                 t["notes"])).lastrowid
        except sqlite3.IntegrityError:
            raise Stop(t["where"] + ": this apartment is on the tracker twice, both still open")
        switch_over(con, t)
    moved, left = switch_over_unlisted(con, tracker)
    for t in tracker:
        made += add_steps(con, t)

    # check that nothing else moved before saving
    converted = sum(len(t["wo"]) for t in tracker)
    same = OLD_COLS.replace("wo_type, ", "")
    gone = con.execute("SELECT COUNT(*) FROM (SELECT %s FROM before EXCEPT "
                       "SELECT %s FROM work_orders)" % (same, same)).fetchone()[0]
    retyped = con.execute("SELECT COUNT(*) FROM before b JOIN work_orders w USING (wo_no) "
                          "WHERE b.wo_type <> w.wo_type").fetchone()[0]
    added = con.execute("SELECT (SELECT COUNT(*) FROM work_orders) - "
                        "(SELECT COUNT(*) FROM before)").fetchone()[0]
    if gone or retyped != converted or added != made:
        raise Stop("Work orders do not add up: %d changed, %d of %d switched over, %d of %d added"
                   % (gone, retyped, converted, added, made))
    if con.execute("PRAGMA foreign_key_check").fetchone():
        raise Stop("Foreign key check failed")
    if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        raise Stop("Integrity check failed")
    return made, converted, moved, left


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.path.join(HERE, "workorders.db"))
    ap.add_argument("--tracker", default=os.path.join(HERE, "Turnover Tracker.xlsx"))
    a = ap.parse_args()
    for path in (a.db, a.tracker):
        if not os.path.exists(path):
            sys.exit("Not found: " + path)
    con = sqlite3.connect(a.db, isolation_level=None)       # we do our own BEGIN and COMMIT
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = OFF")                # needed to rebuild work_orders
    try:
        tracker = read_tracker(a.tracker)
        con.execute("BEGIN EXCLUSIVE")
        made, converted, moved, left = upgrade(con, tracker)
        con.execute("COMMIT")
    except Exception as e:
        if con.in_transaction:
            con.execute("ROLLBACK")
        con.close()
        if isinstance(e, (Stop, sqlite3.OperationalError)):
            sys.exit("STOPPED, nothing was changed.\n" + str(e))
        print("STOPPED, nothing was changed.", file=sys.stderr)
        raise
    still_open = con.execute("SELECT COUNT(*) FROM turnovers WHERE status = 'O'").fetchone()[0]
    con.close()
    print("Upgraded " + a.db)
    print("  Turnovers loaded:         %d (%d open, %d finished)"
          % (len(tracker), still_open, len(tracker) - still_open))
    print("  Repairs switched over:    %d" % converted)
    print("  Work orders added:        %d" % made)
    for w in moved:
        print("  Not on the tracker, switched over:  WO %d  %s %s  %s"
              % (w["wo_no"], w["bldg_code"], w["apt"], w["description"]))
    for w in left:
        print("  NOT SWITCHED, still a repair:       WO %d  %s %s  %s (status %s)"
              % (w["wo_no"], w["bldg_code"], w["apt"], w["description"], w["status"]))


if __name__ == "__main__":
    main()
```

## WOTS\_Monday\_2026-01-12\_upgraded.xlsx

[Open the file](output/WOTS_Monday_2026-01-12_upgraded.xlsx) · Excel workbook, 16 KB

**Sheet: Summary**

| WOTS Monday report - 01/12/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bldg | Name | Open repairs | 0-7 days | 8-14 days | 15-30 days | Over 30 days | Repairs past due | Avg age, open repairs | Open PM | Open total | Apts in turnover |
| AUD | Audubon House | 8 | 4 | 3 | 1 | 0 | 3 | 10.2 | 0 | 8 | 2 |
| BRD | Bradhurst Court | 7 | 3 | 1 | 0 | 3 | 3 | 24.1 | 0 | 7 | 1 |
| CON | Convent Hill House | 6 | 4 | 2 | 0 | 0 | 0 | 6.7 | 0 | 6 | 2 |
| EDG | Edgecombe Terrace | 4 | 3 | 1 | 0 | 0 | 0 | 7.5 | 2 | 6 | 1 |
| GER | Gerard Residence | 7 | 7 | 0 | 0 | 0 | 1 | 3.7 | 1 | 8 | 1 |
| HAM | Hamilton Place | 0 | 0 | 0 | 0 | 0 | 0 |   | 1 | 1 | 1 |
| JER | Jerome Avenue Homes | 3 | 2 | 1 | 0 | 0 | 0 | 8 | 0 | 3 | 2 |
| OGD | Ogden Residence | 11 | 6 | 0 | 4 | 1 | 4 | 14 | 1 | 12 | 2 |
| STN | St. Nicholas Apartments | 5 | 2 | 2 | 1 | 0 | 3 | 12.2 | 0 | 5 | 2 |
| All |   | 51 | 31 | 10 | 6 | 4 | 14 | 11.5 | 5 | 56 | 14 |

**Sheet: Open Repairs**

| Open repairs, oldest first |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WO | Bldg | Apt / location | Description | Pri | Crew | Opened | Due | Age, days | Status |
| 49370 | BRD | 6E | Mice, behind stove | 3 | X-PEST | 2025-11-14 | 2025-11-24 | 59 | Open |
| 49493 | BRD | 6B | Intercom not buzzing | 3 | ELE-1 | 2025-12-02 | 2025-12-12 | 41 | Open |
| 49533 | BRD | 5A | Breaker trips w/ microwave | 2 | ELE-1 | 2025-12-04 | 2025-12-07 | 39 | Open |
| 49585 | OGD | 202 | Radiator valve leaking | 2 | PLB-2 | 2025-12-10 | 2025-12-13 | 33 | Open |
| 49641 | STN | 5F | Shower rod down | 4 | GEN-1 | 2025-12-17 | 2026-01-16 | 26 | Open |
| 49646 | OGD | 701 | Shower rod down | 4 | GEN-3 | 2025-12-17 | 2026-01-16 | 26 | Open |
| 49649 | OGD | 2nd fl hall | Hall door closer broken | 3 | GEN-3 | 2025-12-17 | 2025-12-27 | 26 | Open |
| 49650 | AUD | 202 | Screen torn | 4 | GEN-1 | 2025-12-18 | 2026-01-17 | 25 | Open |
| 49680 | OGD | 407 | Screen torn | 4 | SUP-OGD | 2025-12-22 | 2026-01-21 | 21 | Open |
| 49703 | OGD | Stair A | Graffiti, stair A | 4 | PNT-2 | 2025-12-24 | 2026-01-23 | 19 | Open |
| 49722 | JER | Stair A | Graffiti, stair A | 4 | PNT-2 | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49723 | CON | 301 | Stove hood light out | 4 | ELE-1 | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49725 | AUD | 309 | Bulk pickup from apt | 4 | JAN-N | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49728 | EDG | 2D | Shower rod down | 4 | GEN-1 | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49735 | BRD | 3B | Shower rod down | 4 | GEN-2 | 2025-12-30 | 2026-01-29 | 13 | Open |
| 49737 | STN | 4C | Heat will not shut off | 3 | HVC-1 | 2025-12-30 | 2026-01-09 | 13 | Open |
| 49741 | STN | 3C | Mailbox lock broken | 3 | GEN-1 | 2025-12-31 | 2026-01-10 | 12 | Open |
| 49747 | AUD | 310 | Kitchen faucet dripping | 3 | PLB-1 | 2025-12-31 | 2026-01-10 | 12 | Open |
| 49752 | AUD | 302 | Kitchen faucet dripping | 3 | PLB-1 | 2026-01-02 | 2026-01-12 | 10 | Open |
| 49754 | CON | 405 | Stove hood light out | 4 | ELE-1 | 2026-01-02 | 2026-02-01 | 10 | Open |
| 49764 | BRD | 1D | Screen torn | 4 | SUP-BRD | 2026-01-05 | 2026-02-04 | 7 | Open |
| 49765 | EDG | 1D | Lav sink trap leaking | 3 | PLB-1 | 2026-01-05 | 2026-01-15 | 7 | Open |
| 49769 | JER | Stair A | Graffiti, stair A | 4 | PNT-2 | 2026-01-05 | 2026-02-04 | 7 | Open |
| 49773 | AUD | 504 | Bathtub drain slow | 3 | PLB-1 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49774 | GER | 501 | Bathtub drain slow | 3 | PLB-2 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49775 | OGD | 402 | Lav sink trap leaking | 3 | PLB-2 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49779 | OGD | 201 | Breaker trips w/ microwave | 2 | ELE-1 | 2026-01-06 | 2026-01-09 | 6 | Open |
| 49780 | STN | 1D | Toilet clogged | 2 | PLB-1 | 2026-01-06 | 2026-01-09 | 6 | Open |
| 49781 | EDG | 4B | Toilet runs, replace flapper | 3 | PLB-1 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49783 | BRD | 2E | Thermostat not reading | 3 | HVC-1 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49784 | AUD | 601 | Tile loose, bath floor | 3 | GEN-1 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49785 | AUD | 507 | Fridge not cooling | 2 | GEN-1 | 2026-01-07 | 2026-01-10 | 5 | Open |
| 49787 | CON | Elevator lobby | Handrail loose | 3 | GEN-2 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49790 | OGD | 405 | No hot water in unit | 2 | PLB-2 | 2026-01-07 | 2026-01-10 | 5 | Open |
| 49791 | AUD | 206 | Bedbug inspection | 2 | X-PEST | 2026-01-07 | 2026-01-10 | 5 | Open |
| 49792 | OGD | 204 | Kitchen faucet dripping | 3 | PLB-2 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49793 | BRD | 6G | Peephole missing | 3 | GEN-2 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49795 | STN | 4C | Kit cabinet door off hinge | 3 | SUP-STN | 2026-01-08 | 2026-01-18 | 4 | Open |
| 49797 | CON | 205 | Closet door off track | 3 | SUP-CON | 2026-01-08 | 2026-01-18 | 4 | Open |
| 49798 | GER | 301 | Stove burner will not light | 2 | GEN-3 | 2026-01-08 | 2026-01-11 | 4 | Open |
| 49799 | OGD | 401 | Tile loose, bath floor | 3 | GEN-3 | 2026-01-08 | 2026-01-18 | 4 | Hold |
| 49801 | GER | 2nd fl hall | Hall door closer broken | 3 | GEN-3 | 2026-01-08 | 2026-01-18 | 4 | Open |
| 49802 | CON | 406 | Toilet runs, replace flapper | 3 | PLB-1 | 2026-01-08 | 2026-01-18 | 4 | Hold |
| 49804 | EDG | 4C | Smoke/CO detector chirping | 2 | ELE-1 | 2026-01-09 | 2026-01-12 | 3 | Open |
| 49805 | JER | 6A | Kitchen faucet dripping | 3 | PLB-2 | 2026-01-09 | 2026-01-19 | 3 | Open |
| 49806 | OGD | 605 | Shower rod down | 4 | SUP-OGD | 2026-01-09 | 2026-02-08 | 3 | Open |
| 49807 | CON | Roof | Roof door alarm sounding | 2 | GEN-2 | 2026-01-09 | 2026-01-12 | 3 | Open |
| 49808 | GER | Stair A | Graffiti, stair A | 4 | PNT-2 | 2026-01-09 | 2026-02-08 | 3 | Open |
| 49809 | GER | 705 | Shower rod down | 4 | GEN-3 | 2026-01-09 | 2026-02-08 | 3 | Open |
| 49810 | GER | 609 | Lav sink trap leaking | 3 | PLB-2 | 2026-01-09 | 2026-01-19 | 3 | Open |
| 49811 | GER | 805 | Lav sink trap leaking | 3 | PLB-2 | 2026-01-09 | 2026-01-19 | 3 | Open |

**Sheet: PM**

| Open preventive maintenance, by due date |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WO | Bldg | Location | Description | Crew | Opened | Due | Status |
| 49770 | GER | Boiler rm | Monthly boiler check, log readings | HVC-1 | 2026-01-06 | 2026-01-13 | Open |
| 49794 | HAM | Common areas | Monthly exterminator visit | X-PEST | 2026-01-08 | 2026-01-13 | Open |
| 49812 | EDG | Roof | Check roof drains and gutters | SUP-EDG | 2026-01-10 | 2026-01-17 | Open |
| 49803 | EDG | Whole bldg | Test hall and stair emergency lights | ELE-1 | 2026-01-09 | 2026-01-19 | Open |
| 49813 | OGD | Whole bldg | Test hall and stair emergency lights | ELE-1 | 2026-01-11 | 2026-01-21 | Open |

**Sheet: Closed Last 7 Days**

| Repairs closed in the last 7 days |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WO | Bldg | Apt / location | Description | Crew | Opened | Closed | Days to close | Hours | Materials \$ |
| 49696 | CON | 306 | Shower rod down | GEN-2 | 2025-12-23 | 2026-01-05 | 13 | 2 | 44.69 |
| 49701 | GER | 506 | Outlet dead, living rm | ELE-1 | 2025-12-24 | 2026-01-05 | 12 | 0.5 | 4.93 |
| 49710 | EDG | 4D | Roaches, kitchen | X-PEST | 2025-12-26 | 2026-01-05 | 10 | 1 |   |
| 49719 | BRD | 4D | Radiator banging | HVC-1 | 2025-12-26 | 2026-01-05 | 10 | 3 | 146.68 |
| 49729 | STN | Roof | Roof door alarm sounding | GEN-1 | 2025-12-29 | 2026-01-05 | 7 | 3 | 53.79 |
| 49731 | AUD | 407 | Thermostat not reading | HVC-1 | 2025-12-30 | 2026-01-05 | 6 | 1 | 71.75 |
| 49742 | GER | 308 | Kit cabinet door off hinge | SUP-GER | 2025-12-31 | 2026-01-05 | 5 | 0.5 |   |
| 49748 | OGD | 501 | Radiator valve leaking | PLB-2 | 2026-01-01 | 2026-01-05 | 4 | 1.5 | 20.07 |
| 49755 | HAM | 4B | Leak under kit sink | PLB-1 | 2026-01-02 | 2026-01-05 | 3 | 0.5 | 33.86 |
| 49501 | AUD | 301 | Touch-up hallway wall | PNT-1 | 2025-12-02 | 2026-01-06 | 35 | 2.5 |   |
| 49574 | AUD | 210 | Shower rod down | GEN-1 | 2025-12-09 | 2026-01-06 | 28 | 1 | 27.07 |
| 49733 | GER | 204 | Kitchen faucet dripping | PLB-2 | 2025-12-30 | 2026-01-06 | 7 | 1.5 | 64.53 |
| 49744 | BRD | 2B | Bathtub drain slow | PLB-1 | 2025-12-31 | 2026-01-06 | 6 | 0.5 | 26.93 |
| 49761 | JER | 6B | Apt door not latching | GEN-3 | 2026-01-04 | 2026-01-06 | 2 | 3 | 106.95 |
| 49762 | AUD | 508 | Smoke/CO detector chirping | ELE-1 | 2026-01-05 | 2026-01-06 | 1 | 0.5 | 22.44 |
| 49593 | JER | 4C | Screen torn | GEN-3 | 2025-12-10 | 2026-01-07 | 28 | 1 | 75.35 |
| 49624 | JER | 8B | Mailbox lock broken | SUP-JER | 2025-12-15 | 2026-01-07 | 23 | 2 |   |
| 49776 | OGD | 301 | Toilet clogged | PLB-2 | 2026-01-06 | 2026-01-07 | 1 | 1.5 |   |
| 49782 | AUD | 206 | Ceiling leak from above, bath | PLB-1 | 2026-01-07 | 2026-01-07 | 0 | 0.5 | 32.41 |
| 49343 | OGD | 608 | Mice, behind stove | X-PEST | 2025-11-12 | 2026-01-08 | 57 | 2 |   |
| 49534 | CON | Stair A | Graffiti, stair A | PNT-1 | 2025-12-04 | 2026-01-08 | 35 | 0.5 | 16.19 |
| 49691 | BRD | 4B | Stove hood light out | ELE-1 | 2025-12-23 | 2026-01-08 | 16 | 0.5 |   |
| 49695 | HAM | 1B | Touch-up hallway wall | PNT-2 | 2025-12-23 | 2026-01-08 | 16 | 3 | 22.49 |
| 49705 | STN | 3G | Window will not stay up | GEN-1 | 2025-12-24 | 2026-01-08 | 15 | 1 | 85.03 |
| 49724 | EDG | 1A | Thermostat not reading | HVC-1 | 2025-12-29 | 2026-01-08 | 10 | 2 |   |
| 49726 | GER | 806 | Shower diverter stuck | PLB-2 | 2025-12-29 | 2026-01-08 | 10 | 2 |   |
| 49739 | STN | Lobby | Lobby light out | ELE-1 | 2025-12-31 | 2026-01-08 | 8 | 1 |   |
| 49745 | GER | 807 | Mice, behind stove | X-PEST | 2025-12-31 | 2026-01-08 | 8 | 3 |   |
| 49751 | EDG | 6E | Mice, behind stove | X-PEST | 2026-01-02 | 2026-01-08 | 6 | 1.5 |   |
| 49756 | HAM | 1B | Tile loose, bath floor | GEN-2 | 2026-01-02 | 2026-01-08 | 6 | 0.5 | 87.66 |
| 49763 | GER | 508 | Outlet dead, living rm | ELE-1 | 2026-01-05 | 2026-01-08 | 3 | 0.5 | 45.75 |
| 49767 | CON | Roof | Roof door alarm sounding | GEN-2 | 2026-01-05 | 2026-01-08 | 3 | 3 |   |
| 49778 | HAM | Community rm | Community rm too cold | HVC-1 | 2026-01-06 | 2026-01-08 | 2 | 0.5 | 37.4 |
| 49786 | GER | 704 | Leak under kit sink | PLB-2 | 2026-01-07 | 2026-01-08 | 1 | 3 |   |
| 49759 | GER | 609 | Toilet clogged | PLB-2 | 2026-01-03 | 2026-01-09 | 6 | 2.5 | 63.74 |
| 49768 | HAM | Laundry rm | Washer #3 leaking | PLB-1 | 2026-01-05 | 2026-01-09 | 4 | 2 |   |
| 49788 | JER | 6A | Smoke/CO detector chirping | ELE-1 | 2026-01-07 | 2026-01-09 | 2 | 0.5 | 14.66 |
| 49789 | JER | 2G | Compactor chute blocked | JAN-BX | 2026-01-07 | 2026-01-09 | 2 | 2 |   |
| 49800 | BRD | 5C | Leak under kit sink | PLB-1 | 2026-01-08 | 2026-01-09 | 1 | 1 | 72.7 |

**Sheet: Turnovers**

| Apartments in turnover, longest empty first |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bldg | Apt | Type | Keys back | Days empty | Step | Crew | WO | Step due | Step flag | Target ready | Late? |
| STN | 5E | Standard | 2025-11-10 | 63 | Punch list repairs | GEN-1 | 49378 | 2025-11-24 | Hold, past due | 2025-12-11 | Late |
| HAM | 3B | Standard | 2025-12-01 | 42 | Floors | X-FLOOR | 49966 | 2025-12-23 | Past due | 2025-12-30 | Late |
| CON | 407 | Standard | 2025-12-08 | 35 | Final clean | JAN-N | 49984 | 2026-01-09 | Past due | 2026-01-07 | Late |
| JER | 6D | Standard | 2025-12-10 | 33 | Final clean | JAN-BX | 49990 | 2026-01-02 | Past due | 2026-01-09 | Late |
| BRD | 2C | Standard | 2025-12-15 | 28 | Paint | PNT-2 | 49730 | 2026-01-09 | Past due | 2026-01-14 | No |
| OGD | 603 | Light | 2025-12-17 | 26 | Final inspection | SUP-OGD | 50001 | 2026-01-07 | Past due | 2026-01-08 | Late |
| EDG | 4F | Standard | 2025-12-19 | 24 | Punch list repairs | GEN-1 | 49714 | 2026-01-05 | Past due | 2026-01-21 | No |
| EDG | 4F |   |   |   | Plumbing check | PLB-1 | 50004 | 2025-12-30 | Past due |   |   |
| AUD | 308 | Light | 2025-12-22 | 21 | Paint | PNT-1 | 49777 | 2026-01-16 |   | 2026-01-13 | No |
| GER | 605 | Standard | 2025-12-29 | 14 | Punch list repairs | GEN-3 | 49766 | 2026-01-15 |   | 2026-01-28 | No |
| CON | 512 | Light | 2025-12-30 | 13 | Plumbing check | PLB-1 | 50016 | 2026-01-07 | Past due | 2026-01-21 | No |
| JER | 1G | Standard | 2026-01-02 | 10 | Punch list repairs | GEN-3 | 50020 | 2026-01-15 |   | 2026-02-02 | No |
| JER | 1G |   |   |   | Plumbing check | PLB-2 | 50021 | 2026-01-12 |   |   |   |
| JER | 1G |   |   |   | Electric, smoke/CO check | ELE-1 | 50022 | 2026-01-12 |   |   |   |
| STN | 6C | Standard | 2026-01-05 | 7 | Clean-out and lock change | JAN-N | 50024 | 2026-01-09 | Past due | 2026-02-03 | No |
| AUD | 210 | Light | 2026-01-07 | 5 | Clean-out and lock change | JAN-N | 50026 | 2026-01-12 |   | 2026-01-28 | No |
| OGD | 502 | Light | 2026-01-09 | 3 | Move-out inspection | SUP-OGD | 50027 | 2026-01-12 |   | 2026-01-30 | No |
| Finished in the last 90 days |   |   |   |   |   |   |   |   |   |   |   |
| Type | Finished | Avg days to ready | Made target |   |   |   |   |   |   |   |   |
| Standard | 12 | 28.7 | 10 |   |   |   |   |   |   |   |   |
| Light | 9 | 17.9 | 8 |   |   |   |   |   |   |   |   |
| Both | 21 | 24 | 18 |   |   |   |   |   |   |   |   |
