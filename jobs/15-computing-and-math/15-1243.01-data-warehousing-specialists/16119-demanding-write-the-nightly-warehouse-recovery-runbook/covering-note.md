Julia, I've finished the runbook (17 pages) and the one-page list of what to fix. No scripts or data were changed.

**Two things for Ruben today, not Friday**
1. **About 3,560 accounts were never billed for 2 April.** The load broke, and the retry loaded only part of the files but logged SUCCESS. DW-233 was closed as no fault.
   - Our copy of the files is deleted at about 03:45 on Saturday 18 April. GridBridge can only put them back until Friday 17 April. Ruben should copy `/data/archive/20260402` somewhere safe today.
   - The forecast for 16 April is built tonight. Without the reload it will come out roughly 9% low, so Danielle should know today.
2. **The weekly full backup has probably not run since the move to the new host.** The account that schedules it doesn't appear to have permission to run the script. Ruben needs to check the date of the last good one.

**Testing:** I rebuilt the batch from Ruben's scripts and schema with made-up data. I broke it the ways the tickets describe, then ran the recovery commands. I haven't run anything on kredw01, so each person should try logging in and run the sign-off on a good night before 4 May.

**Restart times:** they use the slowest successful run of each step, as you asked. I left out one entry: step 110 on 8 April shows 5 h 41 min only because it was marked SUCCESS by hand. Step 110 has also run past its 20-minute limit on 2 of 31 nights, so its times are less certain.

**My assumptions:** sign-off runs from 05:30 to 06:00 every day, weekends included, and is posted in #data-warehouse. Change either if you prefer.

**Questions for you before 4 May**
1. Who covers for Ruben from 25 to 29 May? Nobody is named.
2. Should on-call also check at about 04:30? A night that never starts sends no page, and by 05:30 that day's forecast is already lost.
3. May on-call run the two repair functions, `mark_exported` and `rebuild_mtd`? They have no permission now, so those repairs wait for Ruben at 08:00.

Section 10 of the runbook lists what else the folder doesn't settle, such as who receives the pages and who looks after the weather and price feeds.

Files are in /work/output:
- KRE_DW_Batch_Runbook_2026.docx
- KRE_DW_Findings_for_Julia.docx
