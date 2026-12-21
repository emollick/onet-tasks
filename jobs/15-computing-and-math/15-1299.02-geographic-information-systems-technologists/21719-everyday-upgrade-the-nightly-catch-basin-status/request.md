**From:** Elizabeth Wallace <ewallace@calumetvector.com>
**To:** Austin Bryant <abryant@calumetvector.com>
**Cc:** Keith Lewis <klewis@calumetvector.com>
**Date:** Monday, December 14, 2026, 8:12 AM
**Subject:** basin_status.py 3.0, due Friday

Austin,

CR-2026-11 is approved. Please bring basin_status.py from 2.3 to 3.0. The change request is attached and it is the specification. Build all eight items and nothing else.

Edit the existing script; do not start a new one. Yuki's replacement will be maintaining it, so keep it one readable file and add a proper change log entry at the top.

By noon Friday, December 18, send me one folder with:

1. basin_status.py, version 3.0.
2. basin_status.ini, set up for the September 30 run below.
3. The output of a run as of 2026-09-30 using both the handheld file and the Ward 10 Field Maps file: the status CSV, the unmatched CSV and the log.
4. compare_20260714.csv, the July 14 check described in the change request. Every changed value has to trace to item 3 or item 4. If one doesn't, the script is wrong, so fix it before you send it.

Two things I will check first. Columns 1 to 10 of the status file must stay exactly where they are, because the Ops dashboard reads by position. And I will run your script from a clean copy of the folder with the same command line we use now, so no paths from your own machine.

Keith's crews will work from the September 30 list when they plan the spring start, so the numbers have to be right. Leave the inventory and the treatment files as they are.

In your reply, give me the September 30 count for each status and the run time at 2027 volume. I don't need a separate write-up.

Elizabeth

Elizabeth Wallace
GIS & Data Systems Manager
Calumet Vector Control, Inc., Chicago
