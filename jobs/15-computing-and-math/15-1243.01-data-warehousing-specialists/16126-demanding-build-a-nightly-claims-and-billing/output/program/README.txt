NIGHTLY EXTRACTION: CLAIMWRIGHT AND BILLING

What is here
  nightly_extract.py   the program (Python 3.11, standard library; pyodbc only for the live system)
  settings.ini         folders, the Claimwright connection, the window, the link timings

Set up
  In settings.ini, set the two input folders ([claimwright] copies_folder and [billing] folder) and
  the three [landing] paths. As supplied they expect a folder named "inputs" beside this one.

Run one night
  python nightly_extract.py --date 2026-04-08
  Leave --date off to run today.
  The very first night needs --first-load:
      python nightly_extract.py --date 2026-04-07 --first-load
  To repeat the April run: April 7 with --first-load, then April 8, then April 9.

What it writes
  One file per table (clm_payment_20260408.csv), manifest_20260408.csv, and a log
  (nightly_20260408.log). Every file has the source's columns in order, then chg_cd and run_dt.
  The billing record-type digit is not landed. landing.db holds the landing as it now stands.
  The files are only the changes, so keep landing.db.

Read the log each morning
  Lines marked ATTENTION need someone: a source that did not land, a check run that had not gone
  through by 1:00 am, a missing billing run.
  Exit code: 0 both sources landed, 1 a source did not land, 2 the night was not run.

Run a night again
  Give the same command. It starts again from the night before, so nothing doubles up. Only the
  latest night can be repeated. A source that fails the second time keeps its first good result.
  After a missed night, just run the next one. It looks back far enough to catch up.

A missing billing run
  Have CT40 option 7 write it out, and save it in the billing folder as CTBEXP_run02213.txt (with
  its own run number). The next night adds its receipts and adjustments. Invoices from it are
  ignored because the newer file is already in.

Go live
  1. On the warehouse box: pip install pyodbc, and install the Microsoft ODBC Driver for SQL Server.
  2. In settings.ini set source = live and fill in connection_string. Put the password in the
     environment variable CLAIMWRIGHT_PASSWORD for the account Task Scheduler uses.
  3. Between 1:00 and 1:30 am run: python nightly_extract.py --test-link
     It signs on, reads the adjuster table and signs off.
  4. Point [landing] database and files at new, empty places. Do not go on from the April copies:
     they hold only part of Claimwright.
  5. Do the first load on a Sunday at 1:00 am with --first-load. It needs about 2 hours 10 minutes,
     and the program refuses it on a weeknight. Then schedule the plain command for 1:00 am Eastern
     every day. Sundays re-read everything without being told to.
  The login allows one session. Nothing else may use it while this runs.

Social Security numbers
  Claimant SSNs are never read. Tax numbers are read only for payee types C, P and G. In names,
  claim descriptions and notes, an SSN or its last four becomes [SSN]. Any other nine digits in a
  row are treated as an SSN too, unless the word just before is policy, parcel, "their file" or EIN.
  To land a sole proprietor's number once the W-9 shows it is an EIN, make confirmed_eins.csv in this
  folder with the heading line payee_id,ein and one line per payee. The number lands only while
  Claimwright still holds that same number.
