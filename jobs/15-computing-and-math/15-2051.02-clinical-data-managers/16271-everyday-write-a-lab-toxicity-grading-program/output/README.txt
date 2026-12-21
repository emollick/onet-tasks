WYN-204-201 LAB TOXICITY GRADING: HOW TO RUN IT

Grades one laboratory transfer to CTCAE v5.0 under the Laboratory Toxicity
Grading Rules v1.1 and writes WYN204201_LABTOX_YYYYMMDD.xlsx (section 7).
Needs Python 3.9 or later with pandas and openpyxl.

RUN
  python wyn204201_labtox.py LAB_FILE EXPOSURE_FILE --outdir FOLDER

  Example, all on one line:
  python wyn204201_labtox.py JCL_WYN204201_LAB_20260306.csv
         WYN204201_EXPOSURE_20260306.csv --outdir results

  Laboratory file first. Put quotes around a path that contains spaces.
  Keep the original file names: the dates in them must match, and the
  laboratory date names the workbook. FOLDER must already exist; leave out
  --outdir to write to the current folder. An earlier workbook for the same
  transfer is replaced.

WHEN IT FINISHES
  It prints row counts. For the March 6 pair expect 5,429 laboratory rows,
  38 dosed subjects, and 216 SUBJECT, 6,353 RESULTS and 8 LIVER rows.
  Read any line that starts with CHECK. The workbook was written, but
  something needs a look, such as a subject missing from the exposure file.

IF IT STOPS
  The message says what is wrong and on which line. No workbook is written.

  Unknown test code or unit    Do not edit the file. Ask
                               trialsdata@jordancreeklabs.com whether the
                               transfer is right. If so, update the program.
  Dates do not match           Use the exposure export made for this transfer.
  File name, missing column    Check the order of the files and their names.
  Not a date, time or number   Usually the CSV was saved in Excel. Go back to
                               the original.
  Duplicates, or last dose     Query the laboratory, or whoever made the
  before first dose            exposure export.
  Cannot write the workbook    Close it in Excel and run again.
  No module named ...          python -m pip install pandas openpyxl

WHERE THE RULES LEAVE A CHOICE
  - Cancelled and other ungraded results stay on RESULTS, with the reason.
  - "Latest on-treatment result" is the latest one that could be graded.
  - Baseline grade is blank when there is no baseline; it counts as 0.
  - Converted calcium is rounded before and after the albumin correction.
  - If a first dose time is missing, draws that day count as pre-dose.

  Limits and conversion factors are in tables at the top of the program. If
  the rules change, change them there.
