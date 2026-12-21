WOTS - Work Order Tracking System
Convent Hill Housing Services, IT
Last edited 11/18/2025 KJ
=================================================================

WHAT IT IS
  In-house work order system for Facilities. One SQLite database
  (workorders.db), a web front end (Kai has the screens), and two
  scheduled Python scripts. Facilities uses it for repairs (REP) and
  preventive maintenance (PM). Calls closed before 7/1/2025 are in
  the archive file, not here.

WHERE IT RUNS
  CHHS-APP02, D:\WOTS.  Python 3.11, openpyxl 3.1, SQLite 3.40.
  Nothing else is installed on that box.
  Backup: nightly copy to \\CHHS-FS01\backup\wots, kept 30 days.

SCHEDULED JOBS
  nightly.py         every day 5:00 AM   puts out PM work orders
  monday_report.py   Mondays 6:00 AM     Excel report to J. Willis
                                         and the supers
  Both take --asof YYYY-MM-DD and --db path for testing on a copy.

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

WORK_ORDERS
  wo_no        next number is the highest one plus 1
  wo_type      REP or PM
  unit_id      blank for common areas; then location says where
  status       O open, H hold, C closed, X cancelled
  closed_on    trigger fills it with today if the screen leaves it
               blank on close. Also set on cancel.
  opened_by    network ID, or frontdesk / portal / nightly
  pm_id        set on PM work orders only
  Dates are text, YYYY-MM-DD.

VIEW
  v_open_work_orders   status O or H, with the apartment number.
                       The report and the Open screen both read this.

CHANGES
  2023-08-14  WR  went live
  2024-02-05  WR  lead_days on pm_schedules
  2024-11-20  KJ  holidays table
  2025-03-17  KJ  age buckets on Monday report
  2025-11-18  KJ  2026 holidays loaded
