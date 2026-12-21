TANKREC - TANK RECONCILIATION (TR-114)
Notes for the server operator

WHAT IT NEEDS
  Python 3.11 or later, and openpyxl:   python -m pip install openpyxl
  Keep the files in this folder together. tankrec.db is the history. Back it up.

SETTING UP THE NIGHTLY RUN
  1. Open run_nightly.cmd in Notepad and set the two folders at the top:
     where the interface files arrive, and where the workbooks should go.
  2. In Task Scheduler run run_nightly.cmd once a day, after the files arrive.
     Use an account that can write to this folder and the workbook folder.
  Each run loads whatever is new and rewrites the workbook of every month that
  is still open. Files may be late, repeated, or out of order. Leave old files
  where they are. Files already loaded are skipped.

DID IT WORK?
  Exit code 0   The run was good.
  Exit code 1   Something needs attention. Open tankrec.log in this folder and
                look for ERROR. Usual causes: a damaged or half-copied file (send
                it again), or a workbook open in Excel (close it, run again).
  A missed poll or pump reading is not a failed run. It is listed on the
  Exceptions sheet, and as a rule its gallons are carried to the next reading.
  WARNING lines in the log are for Fuel Compliance, not for the operator.

RUNNING IT BY HAND (from a command window in this folder)
  python tankrec.py load FOLDER                     load the files in a folder
  python tankrec.py report 2026-07 --out FOLDER     write one month's workbook
  python tankrec.py close 2026-07                   close a month (Mr. Gonzales)
  python tankrec.py show 04 1 2026-06-01 2026-06-30 list one tank day by day
  python tankrec.py nightly FOLDER --out FOLDER     what run_nightly.cmd runs
  Add --db PATH to any command to use another database file.

CLOSING
  Closing cannot be undone. Close months in order. Afterwards the figures stay as
  they were; if later records would have changed them, every later report says so
  at the top of Exceptions, tank by tank. The next month opens with the last
  reading of the closed month, as that reading stands now.
  Do not write notes in the workbook of an open month. The next run replaces it.

CORRECTIONS
  Never edit a source file. Copy corrections_2026Q2.csv as a pattern, delete its
  rows, enter the new ones with new numbers, and run:
  python tankrec.py correct FILE.csv                enter them
  python tankrec.py corrections                     list all on file
  python tankrec.py withdraw C-020 --by NAME --reason "why"
  A correction that does not match the source record is refused, with the reason.
  Kinds, and what goes in the columns (dates are YYYY-MM-DD):
    bol_value         record (bill/rev), product, field (site, product, gross_gal,
                      net_gal_60, load_dt), original, corrected
    bol_drop          record, product, corrected = date dropped; site and tank if
                      it went into another tank there
    meter_change      site, disp, grade, date, original = old head final,
                      corrected = new head start
    totalizer         site, disp, grade, date, original, corrected
    reading           site, tank, date, original TC VOLUME, corrected
    console_capacity  site, tank, date it began, original = size in the console,
                      corrected = true size
    meter_test        site, tank, date, corrected = gallons put back
    transfer          site, tank, to_site, to_tank, date, corrected = gallons

HOW IT DECIDES (for the next programmer)
  - A bill's day is the day the console shows the drop; its quantity is always the
    bill's. Bills and drops are paired by gallons and time, within 24 hours of
    loading. A bill with no drop is listed, not counted.
  - 87 at blending sites is charged two thirds to 85 and one third to 91, from
    the octane numbers. Rifle has its own 87 tank.
  - Pumped gallons are brought to 60 F at that night's tank temperature, with the
    factors the consoles themselves use.
  - A totalizer that goes down is a turnover only if the sale is believable.
    Otherwise nothing is charged and it is listed.
  - Console VOLUME matches the tank chart at full HEIGHT even where there is
    water, so it seems to include the water (at most about 14 gal in a tank).
    It is used as printed.
  - "Loss while idle" on Exceptions is an added check: a tank with no sales or
    receipts for 5 days or more that drops over 4.8 gal a day (0.2 gal an hour).
  - Tests: python -m unittest discover tests
