**#usage-mart** | Tuesday, September 15, 2026

**Paul Walker** 8:42 AM
@Ruth Rodriguez Release 4.2 of the usage mart is yours to test and correct. Samuel starts on the portal today, so you own these scripts now. It goes live Friday.

**Samuel Tran** 8:47 AM
It builds start to finish with no errors. The totals don't match Anna's register and I ran out of time to chase it. The spec is current as of rev C.

**Anna Park** 8:51 AM
Test log is in the folder, 25 cases with expected results. I checked those against billing. The register is final through August.

**Paul Walker** 8:58 AM
How I want it done:

1. Run all 25 cases on the scripts exactly as Samuel left them. Record the actual result, not just P or F. That is cycle 1.
2. Log every defect on the Defects tab. One cause, one line, with the script and the place in it.
3. Correct the scripts. The spec decides what is right. Section 6 applies.
4. Run every case again on the corrected scripts, including the ones that passed. That is cycle 2.
5. If you fix something no case checks directly, add a case for it at the bottom, with results for both cycles.

Fix the cause. I don't want a number adjusted so that it ties.

**Paul Walker** 9:01 AM
Send back by noon Thursday:
- 01_tables.sql, 02_load.sql and 03_views.sql, same file names, all three even if one didn't change
- test_log_r42.xlsx, filled in, including the Release tab

Leave build_mart.py alone. I'll run your scripts here against the same staging file and compare with your cycle 2 results, so they have to match. Anna reads the log before she signs off, so write the defects so she can follow them.
