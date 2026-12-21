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
