SWEEPCALC - notes for whoever has this next
J. Mills, last touched 6/14/2024

WHERE IT RUNS
  Dispatch PC, Windows 10, Python 3.11 from python.org. The IT company has it locked
  down: no pip, no admin rights, no internet from Python. Plain Python only.
  Folder C:\sweepcalc. Everything sits in the one folder, no subfolders.

HOW IT RUNS
  Sara runs it on the 1st for the month just ended:
     python sweepcalc.py 2026-11 --avl avl_export_2026-11.csv --out sweeplog_2026-11.csv
  It also reads centerlines_crgid.json and curb_inventory_exB.csv from the same folder.
  The last line it prints is what she checks against the import total.

THE AVL EXPORT
  From the tracker site, report "CRGID fence, raw". Pull it from the evening before the
  month starts through the morning of the 1st. Rows are in the order the server
  received them.

CENTERLINES
  District's file, query export from their map service. Coordinates are whatever the
  spatialReference at the top says.

THE BILLING IMPORT
  The accounting package takes sweeplog as is. Nine columns, this order, header row:
     PERIOD, ROUTE, SEG_ID, SIDE, STREET, SWEEP_DATE, UNIT, PINGS, CURB_MI
  One row per curb face billed. Do not add columns or a total row, it rejects the file.
  SWEEP_DATE is MM/DD/YYYY and should be the scheduled sweep date (the contract date).
  PINGS is a whole number, the import ignores it but it has to be there.
  CURB_MI is miles to three decimals. The invoice quantity is the sum of that column.
