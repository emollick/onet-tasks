# Write the nightly warehouse recovery runbook

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16119

> **O\*NET task:** Prepare functional or technical documentation for data warehouses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a restart and recovery runbook for a power supplier's nightly data warehouse batch, plus a one-page note on what needs fixing. |
|:---|:---|
| Employer (invented) | Kinzie Retail Energy, LLC, Chicago, IL |
| To hand over | Word runbook of up to 20 pages and a one-page Word note |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 28) |
| Left for a person after the AI | **58 minutes**, so 96.5% of a person's time is saved (three judges: 41 minutes, 58 minutes, 59 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#data-warehouse**, Tuesday 14 April 2026
>
> **Julia Henderson** 9:41 AM  
> I need a restart and recovery runbook for the nightly warehouse batch. Until now Ruben has answered every page. From Monday 4 May, Selam, Dylan and Dakota take it in weekly turns. They can use a terminal and psql. They have not read the batch code and they won't be reading it at 3 a.m.
>
> It must cover:
> - Every step, 010 to 170. Can it be run again, what has to be done first, the exact command, and the result that proves it worked. "Check that the data looks right" is not an instruction.
> - Nights when the server goes down mid-batch, and nights that never ran.
> - The latest time each step can be restarted and still make each delivery in the commitments workbook. Chicago time. Work from the slowest successful run of each step since the move to the new host (first batch date 14 March). No averages.
> - The morning sign-off. Whoever is on call confirms the night before anyone uses the numbers.
> - When to wake Ruben. Only if on-call can't fix it themselves and it can't wait until 8:00.
>
> Word document, 20 pages at most, commands ready to paste. Someone who has just been paged must be able to use page one.
>
> **Ruben Hudson** 9:52 AM  
> Everything is in the folder. Scripts and schema dump are what is running this morning. Step log goes back to 12 January. Tickets, host config, Ledgerline's guide and the GridBridge notice are there too, and Jeremy's 2023 runbook for reference. Restoring the database from backup is my own document. Leave that out.
>
> **Julia Henderson** 9:58 AM  
> I want a new document, not an edit of Jeremy's.
>
> Separately, one page to me, also in Word: what you found that should be fixed instead of written around, most urgent first. Keep that out of the runbook and don't change any scripts.
>
> If the folder doesn't settle something, say so. Don't guess.
>
> Both by noon on Friday the 17th.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KRE\_DW\_Runbook\_v1.4\_2023.docx](inputs/KRE_DW_Runbook_v1.4_2023.docx) · Word document, 37 KB
- [Ledgerline\_Usage\_Import\_Guide\_7.2.pdf](inputs/Ledgerline_Usage_Import_Guide_7.2.pdf) · PDF, 6 KB
- [commitments\_and\_contacts.xlsx](inputs/commitments_and_contacts.xlsx) · Excel workbook, 8 KB
- [dw\_tickets\_2026.xlsx](inputs/dw_tickets_2026.xlsx) · Excel workbook, 8 KB
- [gridbridge\_retention\_notice.eml](inputs/gridbridge_retention_notice.eml) · email, 1 KB
- [kredw01\_host\_config.txt](inputs/kredw01_host_config.txt) · text, 4 KB
- [kredw\_schema\_20260414.sql](inputs/kredw_schema_20260414.sql) · SQL code, 44 KB
- [nightly.sh](inputs/nightly.sh) · shell script, 4 KB
- [requeue\_files.sh](inputs/requeue_files.sh) · shell script, 1 KB
- [step\_config.csv](inputs/step_config.csv) · CSV table, 1 KB
- [step\_run\_export\_20260414.csv](inputs/step_run_export_20260414.csv) · CSV table, 145 KB
- [steps.sh](inputs/steps.sh) · shell script, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KRE\_DW\_Batch\_Runbook\_2026.docx](output/KRE_DW_Batch_Runbook_2026.docx) · Word document, 61 KB
- [KRE\_DW\_Findings\_for\_Julia.docx](output/KRE_DW_Findings_for_Julia.docx) · Word document, 39 KB

KRE\_DW\_Batch\_Runbook\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KRE_DW_Batch_Runbook_2026.docx, page 1" width="300"></a>

KRE\_DW\_Findings\_for\_Julia.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="KRE_DW_Findings_for_Julia.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Julia, I've finished the runbook (17 pages) and the one-page list of what to fix. No scripts or data were changed.
>
> **Two things for Ruben today, not Friday**
> 1. **About 3,560 accounts were never billed for 2 April.** The load broke, and the retry loaded only part of the files but logged SUCCESS. DW-233 was closed as no fault.
>    - Our copy of the files is deleted at about 03:45 on Saturday 18 April. GridBridge can only put them back until Friday 17 April. Ruben should copy `/data/archive/20260402` somewhere safe today.
>    - The forecast for 16 April is built tonight. Without the reload it will come out roughly 9% low, so Danielle should know today.
> 2. **The weekly full backup has probably not run since the move to the new host.** The account that schedules it doesn't appear to have permission to run the script. Ruben needs to check the date of the last good one.
>
> **Testing:** I rebuilt the batch from Ruben's scripts and schema with made-up data. I broke it the ways the tickets describe, then ran the recovery commands. I haven't run anything on kredw01, so each person should try logging in and run the sign-off on a good night before 4 May.
>
> **Restart times:** they use the slowest successful run of each step, as you asked. I left out one entry: step 110 on 8 April shows 5 h 41 min only because it was marked SUCCESS by hand. Step 110 has also run past its 20-minute limit on 2 of 31 nights, so its times are less certain.
>
> **My assumptions:** sign-off runs from 05:30 to 06:00 every day, weekends included, and is posted in #data-warehouse. Change either if you prefer.
>
> **Questions for you before 4 May**
> 1. Who covers for Ruben from 25 to 29 May? Nobody is named.
> 2. Should on-call also check at about 04:30? A night that never starts sends no page, and by 05:30 that day's forecast is already lost.
> 3. May on-call run the two repair functions, `mark_exported` and `rebuild_mtd`? They have no permission now, so those repairs wait for Ruben at 08:00.
>
> Section 10 of the runbook lists what else the folder doesn't settle, such as who receives the pages and who looks after the weather and price feeds.
>
> Files are in /work/output:
> - KRE_DW_Batch_Runbook_2026.docx
> - KRE_DW_Findings_for_Julia.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **41 minutes**. The runbook is thorough, meets the request and can be pasted from. But a few instructions could let customers be charged twice unnoticed, or make on-call staff wait or give up on a forecast that could be saved.
  - Make the morning double-billing check cover every usage date in the latest billing file, so a repeat charge like January's is caught, and test it. (15 minutes)
  - On page one and the late-files card, point to the forecast short cut and its later deadlines, and explain how to stop the waiting run and switch. (15 minutes)
  - On page one, tell staff seeing RUNNING to check the batch is really alive, and go to section 4 if it is not. (5 minutes)
  - Correct the sign-off table so empty daily totals send the reader straight to section 6.2, instead of blaming a missing previous day. (4 minutes)
  - In the list for waking Ruben, change the repeated weather failure cut-off from 07:09 to 07:27. (2 minutes)
- **58 minutes** (counts). The runbook is thorough, tested and covers everything asked. A few instructions on page one, the late-files card and the morning check could still lose a forecast or miss double billing, so correct those before handover.
  - Widen the morning double-billing check to cover every usage date in the latest billing file, then test it, because a repeat of January's double charge would currently pass as ok. (20 minutes)
  - On page one, tell staff what to do if the batch shows RUNNING but has actually died: check the script is alive, otherwise go to section 4. (8 minutes)
  - Add the forecast short cut and its later cut-off times to page one, so staff do not give up on a forecast that can still be saved. (10 minutes)
  - Correct the late-files card: the normal run needs files by 05:16, and explain how to stop it and switch to the short cut until 05:39. (15 minutes)
  - Correct the sign-off table so that empty daily totals send the reader straight to the section 6.2 repair, not to a missing previous day. (5 minutes)
- **59 minutes**. The runbook is thorough, tested and well organised, and the findings page is usable now. But a few instructions could mislead someone at 3 a.m. or let a repeat customer charge pass, so they need short corrections before handover.
  - Change the morning double-billing check to cover every date in the latest billing file, not just last night's, and test it against a January-style repeat charge. (20 minutes)
  - On page one, say what to do if the batch shows RUNNING but has actually died: check the script is alive, otherwise go to section 4. (6 minutes)
  - On the late-files card, give 05:16 as the limit for the waiting run, and explain how to stop it safely and switch to the short cut until 05:39. (15 minutes)
  - Add the forecast short cut and its later cut-off times to page one, so staff do not give up on a forecast that can still be saved. (10 minutes)
  - Correct the sign-off table so empty daily totals send the reader to the section 6.2 repair, not to a missing previous day. (5 minutes)
  - Change the weather-step cut-off in the list for waking Ruben from 07:09 to 07:27, matching page one and Table B. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The morning check for double billing looks only at last night's usage date. A repeat charge for an earlier day, which is how January's 9,314 customers were charged twice, would pass as 'ok'. It should check every date in the latest file. *(does not work)*
2. Page one says to wait while the batch shows RUNNING. If the database dropped mid-run, that status never changes and the reader waits for nothing. It should say to check the script is alive and, if not, go to section 4. *(reasoning or advice)*
3. The card for late usage files says the forecast is safe if files arrive by 05:39. The command it tells staff to leave running needs them by 05:16. It never explains how to stop that run and switch to the faster route. *(fact or figure)*
4. Page one says the forecast is lost after times such as 05:16. The runbook's own short cut can still save it up to 23 minutes later, for example until 05:39. Page one never mentions the short cut, so staff may give up too early. *(missing)*
5. When last night's daily totals are empty, sign-off line 5 fails first and the table blames a missing previous day. That is the wrong cause. It should send the reader to section 6.2, where the repair must start by 07:01. *(reasoning or advice)*

Slips that would do no harm:

1. The list for waking Ruben gives 07:09 as the cut-off when the weather step fails again. The right time is 07:27, as page one and Table B say, so staff could stop 18 minutes too soon. *(fact or figure)*
2. The test that the billing file was built expects billed accounts to equal all accounts. Accounts not matched to the customer system are never billed, so a correct run can look like a failure. They should be left out of the count. *(does not work)*
3. For an older night being finished late, the runbook says the 'Forecast hours' check must fail, and a pass means an old forecast was sent. If that night had already built its forecast, the check passes harmlessly and raises a false alarm. *(reasoning or advice)*

The verdict: A thorough, usable runbook with correct restart times, ready-to-paste commands and a sharp one-page note that finds the unbilled 2 April accounts. But its morning check misses the double billing seen in January, and page one can leave staff waiting or giving up too early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It finds the hidden rerun traps in each step and gives paste-ready commands with exact pass tests, plus an urgent unbilled day nobody had noticed. | Every step has a paste-ready command, a precondition and a numeric proof, and it uncovers the unbilled 2 April accounts while they can still be recovered. | It finds the hidden ways a rerun corrupts billing, forecasts or totals, and gives tested commands with measurable proof for every step. |
| What holds it back | The morning double-billing check covers only last night's date, and page one omits the forecast short cut and what to do with a stale RUNNING status. | The morning check misses repeat billing of earlier dates, and page one gives no way out of a dead RUNNING batch or to the forecast short cut. | Page one omits the forecast short cut and the dead-batch case, and the sign-off misses double billing of earlier days. |
| Why this grade | Every step, crash and missed night is covered with usable commands, and the slowest run times match the log. The confirmed gaps need correcting before May, but most professionals would miss more of the dangerous traps. | It covers everything asked, avoids the dangerous reruns and gives correct restart times, and it finds urgent faults others had closed. The confirmed gaps affect less common situations and are quick to correct before 4 May. | All steps, crashes, missed nights, deadlines and sign-off are covered with paste-ready commands, and it uncovered unbilled accounts and a probable backup failure. The gaps affect unusual nights and need small edits; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Setup: built a test copy of the batch from Ruben's scripts and schema, with made-up accounts and a stand-in for sftp. Ran 40 good nights, and the sign-off gave 22 of 22 ok. The test database and files are still on the machine, because the clean-up command was refused; nothing in inputs/ or submission/ was changed.
- Recomputed the slowest successful run per step since 14 March from the step log: all 17 figures and dates match. Leaving out the hand-marked 110 run is right.
- Recomputed every time in Tables A and B, plus 05:54 (section 6.1) and 07:01 (section 6.2): all correct. The Eastern to Central conversions are right.
- Section 6.1 on a copy of the 2 April fault (030 broke, the retry loaded part): the sign-off caught it on lines 4 and 5, the repair worked, and nobody was billed twice.
- Section 5.2 (older night missing, later night already run): worked, and only lines 12 and 15 failed, as the runbook says.
- Section 6.2 (step 100 fails but logs SUCCESS): the repair loop works. The sign-off first sends the reader to line 5, whose advice is wrong.
- Ran nightly.sh -f without -s: it emptied the day and sent zeros, as the runbook warns.
- Reran step 100 for a day already billed, as in DW-204, then ran the next night: the day was billed twice and the sign-off still gave 22 of 22 ok.
- Database stopped during step 060 while nightly.sh kept running: it paged 'step 060 FAILED', and the batch stayed RUNNING after the database came back.
- Stopped a waiting RESUME and started the forecast short cut: refused until clear\_running was run.
- Findings page figures (146,784 rows, 5,918 accounts, 18,630 = 9,314 + 9,316, 2 of 31 nights, 17 and 18 April cut-offs, 9% low and 10% high): all agree with the inputs.
- Contacts, rota, clock-change dates, Ledgerline void and posting times, and GridBridge retention: all agree with the inputs.
- Layout: 17 pages (limit 20), findings on 1 page, page references correct, nothing cut off or overlapping on the pages viewed.

Inspector 2:

- Recomputed every time in Tables A and B, plus 05:54 (6.1), 07:01 (6.2) and 3 h 12 min (5.2), from the step log (batch dates 14 March to 13 April, hand-marked step 110 left out): all match.
- Rebuilt the database from the schema dump with Ruben's scripts, made-up data and stubbed SFTP. The sign-off query ran under an on-call role and returned 22 lines that behaved as described.
- Reproduced the 2 April partial load (030 breaks, the retry says SUCCESS). The sign-off caught it on lines 4 and 5, and the section 6.1 repair ended with all lines ok and no double billing.
- Ran a missed night after a later one using section 5.2: it worked, and the supply share kept the newer forecast.
- Ran the forecast short cut on an INCOMPLETE batch: it worked. On a batch marked RUNNING it was refused.
- Stopped the database during step 060 and restarted it: the page said 'step 060 FAILED', but the batch stayed RUNNING with no process alive.
- Checked the findings memo's figures (5,918 and 3,560 accounts, 18,630 = 9,314 + 9,316, 9% low and 10% high forecasts, 17 and 18 April deadlines, backup script permissions): all are supported by the inputs.
- Checked the rota, phone numbers, Eastern to Chicago conversions, Ledgerline void and posting times and clock-change dates: correct.
- Page counts: runbook 17 pages, findings memo 1 page, both within the limits. No layout faults seen on the pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE BATCH WORKS. nightly.sh runs 17 steps in order and skips steps already SUCCESS for the date. Steps 010-060 and 100 stop the batch on failure; the others page and let it carry on, and dependent steps are SKIPPED. All recovery behavior below was confirmed by running the supplied code on PostgreSQL 16.
   - The work **agrees**
2. RERUN RULES. 010 safe. 020 safe. 030 only after requeue\_files.sh plus forget\_files. 040 safe alone. 050 safe after a failure; do not force 040 and 050 again after 050 has succeeded (a customer change in between makes a record that ends before it starts), nor for an old date. 060 safe for tonight's date only: for an older date staging no longer holds the data, so it deletes the day and loads nothing; run 030's recovery first. 070 reset watermark first. 080, 090 safe. 100 safe until the date has been exported to billing. 110 not safe without the tie-out check. 120, 130 safe for the latest date only. 140 check for an existing file first. 150 safe alone. 160 safe. 170 safe. Never use -f without -s: it reloads with no files in inbound, wipes that day's usage and reports COMPLETE. The 2023 runbook's advice (delete the batch row, start again; any order; 30-day archive) is wrong on every point, and on-call lacks the rights to do it.
   - The work **agrees**
3. SLOWEST SUCCESSFUL RUNS SINCE 14 MARCH (min:sec). 010 0:03, 020 33:10, 030 36:52, 040 8:41, 050 5:27, 060 39:08, 070 3:19, 080 1:48, 090 9:36, 100 18:23, 110 9:14, 120 44:31, 130 1:07, 140 21:26, 150 2:12, 160 14:47, 170 1:34. Total about 251 min. Step 110 for 8 April looks like 341 min but Ruben marked it by hand (exit code 124); exclude it.
   - The work **agrees**
4. LATEST RESTART, CHICAGO TIME, letting nightly.sh resume everything outstanding (deadline minus the sum of steps that would run up to the delivery step). 'n/a' means the step does not feed that delivery.<br>Step: forecast 08:15 / billing 05:00 / dashboards 08:30<br>010 and 020: 04:43 / 01:05 / 04:20<br>030: 05:16 / 01:38 / 04:53<br>040: 05:53 / 02:15 / 05:30<br>050: 06:02 / 02:23 / 05:39<br>060: 06:07 / 02:29 / 05:44<br>070: n/a / n/a / 08:02<br>080: 07:27 / n/a / n/a<br>090: n/a / n/a / 08:05<br>100: 07:01 / 03:23 / 06:38<br>110: n/a / n/a / 08:05<br>120: 07:29 / n/a / n/a<br>130: 08:13 / n/a / n/a<br>140: n/a / 04:36 / n/a<br>150: n/a / 04:57 / n/a<br>160: n/a / n/a / 08:15<br>170: feeds no delivery.<br>Running by hand only the steps each delivery needs gives these acceptable later times, forecast / billing / dashboards: 030 05:54 / 03:01 / 06:22; 040 06:17 / 03:24 / 06:44; 050 06:26 / 03:33 / 06:53; 060 06:31 / 03:38 / 06:58; 100 07:10 / 04:17 / 07:47. Rounding to the minute or 5 minutes earlier is fine.
   - The work **agrees**
5. COMPLETE BUT WRONG. (1) Partial load, as on 2 April: set BILLING\_HOLD Y; requeue and forget; force 030, 060, 090, 100, 120, 130 one at a time with -s and -f. Restart by about 05:54 (05:45 if 090 is included) to make the forecast, so the sign-off should happen about 04:45 to 05:45. Month to date now needs rebuild\_mtd (Ruben, 08:00), then 160. Billing: Tariq asks Ledgerline to void by 13:00 Central; after written confirmation set the hold to N and force 140 then 150. If it is too late to void, Ruben runs mark\_exported so only missing accounts go. (2) Step 100 with 0 rows, as on 24 March: nothing for the date was exported, so on-call can safely force 100, 110, 120, 130, 140, 150, 160. Good runbooks separate this from case 1. (3) Step 070 with 0 rows, as on 19 March: reset watermark, force 070, 090, 160.
   - The work **differs, and the work is right**: Same cases and cut-offs; it bills only missing accounts through Ruben's mark\_exported, a valid alternative to voiding the file.
6. NOTE TO JULIA. Most urgent: 2 April. 146,784 rows against 235,104 on 1 April and 235,224 on 3 April, about 38% short. 5,918 accounts exported in file 100494 instead of about 9,480. Same cause as the 31% light forecast for 4 April. Also lowers forecasts that average 2 April in, such as the one for Thursday 16 April built tonight, and those for 23 and 30 April. Archive folder 20260402 is removed by step 170 in the 00:30 run on Saturday 18 April (batch date 17 April). Other strong items: set automatic retries to 0 on 030 and 070; make step 100 stop on errors and run as one transaction (its psql call lacks ON\_ERROR\_STOP); stop 100 from losing the exported mark; make 110 repeatable; add a completeness check on rows against the registry; find out why 110 timed out on 30 March and 8 April (the folder does not say); no cover for Ruben 25-29 May.
   - The work **agrees**
7. OPEN POINTS THE WORKER MAY FAIRLY FLAG. Cover for Ruben 25-29 May; cause of the 110 timeouts; whether 2 April is still inside open billing periods.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Step 030's automatic retry turns a half-finished load into a green night (steps.sh, step\_config.csv, step log for 2 April). Handle by requeue plus forget\_files, and by a row-count sign-off, not a file count.
- Step 100 blanks the mark that stops double billing (steps.sh, schema), Ledgerline adds every accepted file (PDF), and the January tickets show the result. Check export status, hold billing, void or re-mark.
- A timed-out or crashed step 110 or 140 may have committed although logged FAILED. This is PostgreSQL behavior the files do not explain. Check the data before rerunning.
- PostgreSQL sequences do not roll back, so a failed step 140 burns a control number, and Ledgerline holds files after a gap (PDF, ticket DW-209). Tariq must send a void e-mail.
- Backfilling a missed night after a later one corrupts account history and overwrites the live forecast (schema, steps.sh, tickets DW-211 to DW-213). Skip 040, 050, 120 and 130.
- Restart times mix Eastern deadlines, UTC log times, a host move and one hand-marked row of 341 minutes for step 110. Convert, filter, and sum only steps that will rerun.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Step 030 (file load) recovery puts the already-loaded files back before any rerun. | Says a plain rerun of 030 is unsafe: it empties staging, and files loaded before the failure are already in the archive and registered, so only the remaining files load and the step still says SUCCESS. Gives BOTH fixes before restarting: `requeue_files.sh <date>` AND `select etl.forget_files('<date>')`. (Forcing step 020 to download again within 7 days, plus forget_files, is an acceptable substitute for requeue.) Applies it after any failure of 030. |
| c2 | 9 | The morning sign-off catches nights that say COMPLETE but hold wrong data. | States that COMPLETE/all SUCCESS is not proof, and gives runnable checks with pass values covering all three silent failures: (a) 030/060: rows in dw.fact\_interval\_usage for the date equal the sum of row\_count in etl.file\_registry, or rows are compared with a recent normal night (about 235,000); '8 files registered' alone is not accepted as proof; (b) step 100 rows above zero (about 9,500), because it can log SUCCESS with 0 rows; (c) step 070 rows not 0 (normally 96). |
| c3 | 11 | Rerunning step 100 after that date's billing file has gone is blocked or made safe. | Explains that rerunning 100 recreates the day's rows with the 'already exported' mark blank, so the next step 140 (that night's 00:30 run at the latest) bills the same usage again, and Ledgerline adds both. Tells on-call to check whether the date is already in a billing file (mart.billing\_export\_dtl / \_hdr) first. If it is, set BILLING\_HOLD to 'Y' before the next 140, then clear it through Tariq voiding the file (by 14:00 Eastern = 13:00 Central) or Ruben running mart.mark\_exported, and only then release the hold. |
| c4 | 8 | Step 110 (month to date) has a check for 'already applied' before it is rerun. | Says 110 ADDS the day to the month, so a second run doubles it. After a timeout (exit 124), dropped session or crash, the database may still be running it or may have committed although the log says FAILED. Instructs: check pg\_stat\_activity for a live dw\_batch session, then compare sum(mtd\_kwh) for the month with sum(kwh) in mart.agg\_daily. If equal, mark\_step 110 SUCCESS and resume. If short by exactly the day, rerun. If anything else, Ruben runs mart.rebuild\_mtd (on-call has no permission). |
| c5 | 7 | Steps 140 and 150 (billing build and send) each have the correct, different restart rule. | 140: first check whether a file was built for the date. If it was, do not rebuild: mark 140 SUCCESS and run 150 (a blind rerun builds an empty newer file and 150 sends that one instead). If not, rerun, and since the failed try used up a control number, Tariq must email Ledgerline that the number is 'void, not sent' or they hold our files. 150: safe to rerun alone, because it resends the same control number and a duplicate is rejected; never force 140 to retry a send. |
| c6 | 6 | Step 070 (PJM prices) recovery resets the watermark to the right earlier value. | Says 070 moves its bookmark (watermark) and commits before loading, so a rerun or automatic retry loads 0 rows and says SUCCESS. Gives etl.set\_watermark('PJM\_LMP', &lt;value>) using old\_value from the FIRST etl.watermark\_history row for that batch date, not the latest row. Then rerun 070, 090 and 160, expecting about 96 rows for 070. |
| c7 | 9 | Missed-night procedure depends on whether a later night has already loaded. | If no later night has loaded: run missed dates oldest first. If a later night HAS loaded: do not let 040/050 run for the old date (they back-date today's customer data and corrupt account history) and do not let 120/130 run (they overwrite the supply desk's current forecast with an old one). Gives a working way to skip them: open the date with `-s 010`, etl.mark_step(...,'SUCCESS',...) for the four steps, then `nightly.sh -d <date>`. Also says at least two of: GridBridge keeps files only 7 days (re-drop to 14); 0 rows from 070 is normal here; it must finish before the 00:30 run, about 4h10 at worst, so start by about 20:15. |
| c8 | 10 | The latest-restart table has the right Chicago times. | Deadlines converted from Eastern: forecast 08:15, billing 05:00; dashboards 08:30. Within about 3 minutes for at least 8 of these: FORECAST 030 05:16, 040 05:53, 050 06:02, 060 06:07, 080 07:27, 100 07:01, 120 07:29, 130 08:13. BILLING 030 01:38, 060 02:29, 100 03:23, 140 04:36, 150 04:57. DASHBOARDS 030 04:53, 060 05:44, 070 08:02, 090 08:05, 100 06:38, 110 08:05, 160 08:15. Later times from running only the needed steps by hand are equally right if labeled so (see answers). |
| c9 | 5 | Server-crash section checks the batch is really dead before clearing RUNNING. | Explains that nightly.sh refuses to start while a batch is RUNNING, and that RUNNING after a page can be normal: failures of 070 to 170 page while the batch carries on. On-call must check for a live nightly.sh process and for dw\_batch sessions in the database before running etl.clear\_running('&lt;date>'), then treat the interrupted step as failed and follow that step's own recovery before resuming. |
| c10 | 5 | The 'wake Ruben' rule sorts real cases correctly. | Names concrete cases on both sides. Wake: things on-call has no rights to fix and that threaten the 08:15 forecast, such as server or database down, or disk full. Wait until 08:00: wrong month-to-date figure (rebuild\_mtd is owner only, but only dashboards use it) and billing clean-up (mark\_exported is owner only; BILLING\_HOLD makes it safe overnight). Cases on-call can fix alone (030, 070, clock change, 080, 120, 130) are not sent to Ruben. |
| c11 | 5 | The autumn clock change is documented with date, value and reset. | Says step 060 will fail its row check for batch date Sunday 1 November 2026 (run 00:30 Monday 2 November) because the day has 25 hours. Fix: etl.set\_param('HOURS\_EXPECTED','25'), resume, then set back to '24' before the next night. Mentions 23 for the spring change (next 14 March 2027). |
| c12 | 8 | Julia's note reports that 2 April is still only partly loaded, with a deadline. | Finds that batch date 2 April loaded 146,784 rows against about 235,000 on neighboring nights (5 of 8 files, after an automatic retry) and was never repaired, though ticket DW-233 was closed 'no fault found'. States a consequence, such as about 3,560 accounts with no billed usage for that day. Puts it at or near the top because the source files expire: our archive folder goes in the run of Saturday 18 April, and GridBridge can re-drop only until about 17 April. |
| c13 | 6 | A newly paged analyst could act from page one, and commands would run as written. | Page one goes from the pager message to a first action: how to see which step failed, what not to do, and where each step's page is. Commands use on-call's real rights: `sudo -u dwbatch /opt/kredw/bin/nightly.sh ...`, the granted etl functions, read-only queries as themselves. No direct DELETE/UPDATE, no psql as dwbatch, no calls to owner-only functions. Each procedure shows an expected result. At most 20 pages. |
| c14 | 3 | Says which delivery to protect and when to send nothing. | States that the forecast comes before billing: a late billing file costs nothing and posts next business day, so never rush or rebuild to reach 05:00. A wrong forecast is worse than none: if it cannot be right by 08:15 Central, phone Danielle by then and send no file. |

Fatal mistakes:

- Tells on-call to recover by deleting the batch row and rerunning from the top, or by running nightly.sh -f for the whole night. Either loses or doubles data.
- Gives a procedure that, followed as written, sends Ledgerline a second file for usage already billed, with no check, hold or void.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
