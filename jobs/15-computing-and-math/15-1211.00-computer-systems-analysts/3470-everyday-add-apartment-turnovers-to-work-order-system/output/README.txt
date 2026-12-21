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
