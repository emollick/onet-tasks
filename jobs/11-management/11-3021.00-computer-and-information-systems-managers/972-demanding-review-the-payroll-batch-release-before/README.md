# Review the payroll batch release before implementation

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › demanding assignment for O\*NET task 972

> **O\*NET task:** Review and approve all systems charts and programs prior to their implementation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review the charts, programs and schema script for a payroll release, decide what may go live on Saturday, and document the decision, findings and plan. |
|:---|:---|
| Employer (invented) | Corlears Facility Services Corp., New York, NY |
| To hand over | Two-page Word memo, Excel review log with run sheet tab, and one-page PDF chart |
| Time a person needs from scratch | **20 hours** (three estimates: 19, 20, 21) |
| Left for a person after the AI | **33 minutes**, so 97.2% of a person's time is saved (three judges: 33 minutes, 33 minutes, 40 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Reed, VP Information Systems <wreed@corlearsfs.com>  
> **To:** Andrew Whitfield, Manager, Application Systems <awhitfield@corlearsfs.com>  
> **Date:** Thursday, July 16, 2026, 8:12 AM  
> **Subject:** Release 26.07, your review and sign-off
>
> Andrew,
>
> Release 26.07 (payroll night batch) goes to the change board tomorrow at 10:00, for Saturday night. Yours is the last signature. Ethan's line is that it goes in as one piece or not at all.
>
> Everything is in the folder: his request, Bruce's charts, the programs and schema script, Eric's operations workbook, Anita's test results and the notice from the bank. Review the charts and the programs against each other and against how we actually run, and decide what goes in. The decision is yours and I'll back it. Friday the 24th has to pay correctly, and so does the 31st.
>
> I need these by 8:30 tomorrow:
>
> 1. **Decision memo to the board.** Word, two pages at most. Approved, approved with conditions, or not approved, for each change request and for the chart set. Give the reasons that matter, in words Guadalupe and Josiah can follow, and say what happens next, and when, to anything that doesn't go in.
>
> 2. **Review log.** Excel. One row per finding: where it is (program and line, schema statement, chart sheet or job), what it would do in production, how serious it is, what has to change and what test would prove it. Ethan and Bruce will work straight from this, so be exact. Don't rewrite their code for them.
>
> 3. **Run sheet.** Second tab of the same workbook. Saturday night through the end of Tuesday night's batch on the 21st, for what you are approving: steps in order, times, owner, the exact schema statements and job settings, the checks, the point where we stop, and how we back out.
>
> 4. **Chart.** One-page PDF. Tuesday night's batch as it will run on the 21st under your decision. Operations will pin it up.
>
> I'm in budget meetings all day, so don't wait on me. If you have to assume something, say so in the memo.
>
> Wanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KCB\_Connect\_notice.pdf](inputs/KCB_Connect_notice.pdf) · PDF, 47 KB
- [PAY310\_v5.py](inputs/PAY310_v5.py) · Python code, 4 KB
- [PAY420\_v8\_production.py](inputs/PAY420_v8_production.py) · Python code, 7 KB
- [PAY420\_v9.py](inputs/PAY420_v9.py) · Python code, 8 KB
- [PAY610\_v4.py](inputs/PAY610_v4.py) · Python code, 8 KB
- [PAY900\_v1.py](inputs/PAY900_v1.py) · Python code, 2 KB
- [RFC-2026-0718\_release\_request.docx](inputs/RFC-2026-0718_release_request.docx) · Word document, 40 KB
- [SC-2607\_system\_charts.pdf](inputs/SC-2607_system_charts.pdf) · PDF, 59 KB
- [batch\_operations.xlsx](inputs/batch_operations.xlsx) · Excel workbook, 21 KB
- [schema\_26.07\_migration.sql](inputs/schema_26.07_migration.sql) · SQL code, 4 KB
- [schema\_current.sql](inputs/schema_current.sql) · SQL code, 3 KB
- [test\_results\_26.07.xlsx](inputs/test_results_26.07.xlsx) · Excel workbook, 151 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Batch\_chart\_Tuesday\_21\_July\_2026.pdf](output/Batch_chart_Tuesday_21_July_2026.pdf) · PDF, 44 KB
- [Release\_26.07\_decision\_memo.docx](output/Release_26.07_decision_memo.docx) · Word document, 40 KB
- [Release\_26.07\_review\_log\_and\_run\_sheet.xlsx](output/Release_26.07_review_log_and_run_sheet.xlsx) · Excel workbook, 33 KB

Batch\_chart\_Tuesday\_21\_July\_2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Batch_chart_Tuesday_21_July_2026.pdf, page 1" width="420"></a>

Release\_26.07\_decision\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Release_26.07_decision_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Wanda,
>
> The decision memo, the workbook (review log and run sheet) and the chart for Operations are done. The memo's signature line is blank.
>
> **Decision:** only the move to the new bank connection goes in Saturday night. If the conditions below are met, I expect the 24th and the 31st to pay correctly.
>
> | Request | Decision |
> |---|---|
> | CR-2310 bank file, CR-2312 schema, CR-2315 schedule | Approved with conditions, bank parts only |
> | CR-2307 faster gross pay, CR-2304 two-hourly punches, CR-2291 punch trim | Not approved |
> | Charts SC-2607 | Not approved |
>
> - **It can be split.** Ethan read the bank's cut-off as Tuesday 23:00. It is Wednesday 23:00 for Friday pay, so the bank file does not need the faster gross pay program.
> - **The bank job as scheduled could have paid everyone twice**, about \$10.1 million extra. New settings fix this, and the run sheet says nobody resends until the bank confirms it has no file.
> - **The \$66,533.59 test difference is lost overtime, not rounding.** I recalculated District 14, and the faster program shorts 26 of its 521 people.
> - **The punch trim would delete records New York requires us to keep for six years.** Counsel should confirm the period.
> - **The check issue file and Treasury's balance file were left off the bank move.** They are now in.
> - **Anita's open defect, D-118, is not a defect.** The program is right.
>
> **Conditions before 22:00 Saturday:**
> - The new bank program has only been tested against a simulator. It must send a test file to the bank itself by Saturday noon. If that fails, the 21st runs on the old service as it did last week.
> - I had no source for the check and balance programs, so their sign-on to the new connection must also be tested.
> - I ran the reduced schema script on a small test database only. Eric still has to rehearse it.
>
> **What may come to you:**
> - If a bank test fails, I will need your approval for a change outside a window before 27 July.
> - Guadalupe's supervisors will not get two-hourly punches in July. The earliest is 23 August, after the 22 August window.
>
> Files are in output/:
> - Release_26.07_decision_memo.docx
> - Release_26.07_review_log_and_run_sheet.xlsx
> - Batch_chart_Tuesday_21_July_2026.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The decisions are sound and catch the double payment and lost overtime. But three gaps in the operating instructions could lose workers' hours unnoticed or leave the night operator with contradictory steps. All are quick to fix.
  - Add the 23:20 check, holding the time-clock load until gross pay ends, for Tuesday 28 July as well, in the review log and the memo. (8 minutes)
  - State in the Saturday night restore step that the 23:30 time-clock records are wiped, and add reloading that file and checking its count. (10 minutes)
  - Rewrite what happens if the bank says at 02:30 it has no file: when to stop the job, who resends, and a fallback time that still works. (15 minutes)
- **33 minutes** (counts). The decision is sound and well evidenced, and the main double-payment danger is caught. Three short gaps in the operating instructions could lose worked hours or leave the night operator stuck, so they need fixing first.
  - Add to the Saturday restore instruction that it wipes the punches loaded at 23:30, and say who reloads that file and checks the count before Tuesday's pay run. (10 minutes)
  - Extend the 23:20 check, which holds the punch load while gross pay is running, to Tuesday 28 July in the memo and review log. (8 minutes)
  - Rewrite the 02:30 "bank has no file" steps so the operator knows whether to stop the job, who decides, and which fallback still works at that hour; match the chart. (15 minutes)
- **40 minutes**. The decisions are sound and well evidenced, and the double-payment danger is caught. But three gaps in the operating instructions could lose worked hours or leave the night operator with steps that contradict each other. Each is a short fix.
  - Add the 23:20 check that holds the time-clock load until gross pay ends to Tuesday 28 July, in both the memo and the review log. (10 minutes)
  - Rewrite the 02:30 steps for when the bank has no file: say when to stop the waiting job, and give a fallback whose time limit has not already passed. (20 minutes)
  - State in the Saturday restore step that it wipes that night's time-clock records, and add reloading the file and checking the count. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The check that stops the nightly time-clock load overlapping the gross pay run is ordered for 21 July and then from 1 August. Tuesday 28 July, which pays Friday the 31st, has no such check, so late punches could be lost unnoticed. *(missing)*
2. The last-resort database restore on Saturday night goes back to a backup taken before Saturday's time-clock records load. The run sheet never says those records would be wiped and must be reloaded, so Saturday's shifts could be missing from Friday's pay. *(missing)*
3. If the bank says at 02:30 that it has no file, the operator is told not to stop the job, then sent to steps that apply only after it ends, around 03:10. The fallback there expires at 03:00, so it cannot be used. *(does not work)*

The verdict: The decisions are sound and well evidenced: only the bank move goes in, and the double-payment and lost-overtime faults are caught. The run sheet and follow-up plan have three gaps: no overlap check on 28 July, no punch reload after a restore, and an unworkable 02:30 instruction.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | It safely splits the release, sending only the bank move live, and proves why the rest would underpay people, pay twice or delete required records. | It splits the release correctly, sending only the bank move, and proves the double-payment, lost-overtime and record-deletion faults with exact lines and figures. | It splits the release correctly, approving only the bank move, and catches the double-payment, lost-overtime and record-deletion faults with exact evidence. |
| What holds it back | Some fallback steps have holes: no overlap check for 28 July, no warning about reloading punches after a restore, and a 02:30 bank-call route that dead-ends. | Some fallback steps have holes: no overlap check for 28 July, no warning about reloading Saturday's punches after a restore, and a muddled 02:30 "not held" route. | Some fallback steps have holes: a Saturday restore would silently wipe that night's punches, and 28 July lacks the overlap check. |
| Why this grade | The decision is right and well evidenced, and it catches traps most reviewers would miss. All four items are usable as they stand. The confirmed gaps sit in unlikely fallback paths and can be fixed with a few added lines. | The main decision is right, well evidenced and ready to use, with all four items delivered. The confirmed gaps sit in fallback paths and one later date, fixable with a few added lines. Most professionals would miss more. | The central decision is right and well proved, and all four pieces are usable. The confirmed mistakes sit mostly in unlikely fallback paths and are quickly fixed; most professionals would miss more of the hidden faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated District 14 from the shift sheet, both unsplit and split by building: all 521 employees match the v8 and v9 columns. 26 are short, by \$10.97 to \$283.87, and employee 57108 is as stated. No error.
- Applied the B3 four-hour shift to the District 14 week: pay changes for 498 of 521 employees, as the log says.
- Punch row counts (38,540,229 deleted, about 19.5 million of them under six years old), the 2.76 scale-up to about 6 h 55 min, and the 02:45, 02:55 and 04:55 restore limits all recalculate correctly.
- Ran block S, checks C1-C7, block R and block X on a PostgreSQL 16 database built from schema\_current.sql: all ran without error and gave the expected results.
- Read PAY610 v4 against the bank notice: the double-payment risk, \$25 million limit, 23:45-01:45 hold, Wednesday 23:00 cut-off, PAYROLL description and D-118 ruling are all correct.
- Compared job settings J1-J3 with the bank notice and the current schedule: hosts, directories, user, key and old values are correct.
- Checked the log's line references to the programs and script, and its severity counts (6/22/10/4/2): correct.
- Checked the Tuesday chart against the run sheet times, predecessors and stop points: consistent and readable. The memo is two pages.
- Walked through the back-out paths: the full-restore path loses the Saturday punch load and nothing puts it back.
- Checked that controls cover both pay dates (24 and 31 July): the 23:20 hold on PAY310N is not assigned for 28 July.

Inspector 2:

- Recalculated District 14 pay from the shift sheet, split by building and unsplit: both match the v9 and v8 columns to the cent. 26 of 521 people are short, by \$10.97 to \$283.87, and all 26 are split across streams.
- Simulated B3's UTC error on the District 14 week: pay changes for 498 of 521, as the log says.
- PUNCH row sums: 38,540,229 rows before 1 July 2023, about 19.45 million of them under six years old. The log is right.
- Section B timing scaled by 60.3M/21.8M rows: about 6 h 55 min. The log is right.
- Bank cut-off, maintenance hold, credit limit, triple-send arithmetic, Nacha PAYROLL description, ten-digit entry hash and NY Labor Law 195(4): all correct.
- Ran S1-S7, checks C0-C7, block R and block X on PostgreSQL 16 built from schema\_current.sql: all run and give the stated results.
- Job settings J1-J3 and the old parameters checked against the schedule and the bank notice: correct.
- Run-history times, averages and the 23:16 finish on 14 July checked: correct.
- Severity counts (6/22/10/4/2) and the program and script line numbers I checked: correct.
- Memo is two pages and the chart is one page. Both are legible, and the chart times agree with the run sheet.
- Traced the back-out and failure branches of the run sheet against job timings: two gaps found.
- Checked that Tuesday 28 July (pay date 31 July) is covered for each known risk: one gap found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISIONS<br>CR-2291 PAY900: not approved. CR-2304 PAY310 v5: not approved for 18 July, held. CR-2307 PAY420 v9: not approved, returned. CR-2310 PAY610 v4: approved with conditions. CR-2312 schema script: approved in part, as a separate file with A1, A2, A3, C3, D1 and D2 (V\_ACH\_READY only). CR-2315 schedule: approved in part, the PAY610 line as amended plus PAY640 and TRS120 moved to the new bank service. Charts SC-2607: sheets 2 to 6 returned; sheets 1 and 7 may be accepted as reference.
   - The work **agrees**
2. WHY PAY610 MUST GO ON 18 JULY<br>Old service ends Mon 27 July 17:00. The 25 July window is closed. The file for pay date 31 July is made on Tue 28 July. Going in on 18 July also means the first live run (21 July) happens while PAY610 v3 and the old service still work as a fallback. Use v3 only after the bank confirms it has no v4 file; otherwise the fallback itself pays twice. From 28 July the fallback is uploading the v4 file at the bank's portal (Chavez and Hall), under the same check.
   - The work **agrees**
3. PAY610 JOB SETTINGS<br>Not before about 02:15 Wed. Auto rerun 0. --ack-wait 1800 or more (2700 is comfortable). --entry-desc PAYROLL. Host, user, key and origin as proposed. Later code change: refuse to build when ACH\_FILE already has a BUILT or NOACK row for the run.
   - The work **agrees**
4. DUPLICATE ARITHMETIC<br>12,950 entries, \$10,077,475.15 (cases T25 and T28). Two copies \$20,154,950.30, under \$25,000,000. Three copies \$30,232,425.45, over. At 120 seconds plus 5 minutes' delay the three files go within about 15 minutes, before or about when the first acknowledgement arrives. In a test of the program with a delayed acknowledgement, each rerun produced a full file with the next modifier and identical totals.
   - The work **agrees**
5. TUESDAY 21 JULY, EXPECTED<br>PAY420 v8 19:30 to about 23:15 (last run 226 minutes). PAY450 to about 23:50. PAY500 to about 00:10. PAY610 held to 02:15, acknowledged about 02:20 to 02:30, at worst 02:45. PAY640 about 25 minutes, GL710 about 40, both done by about 03:15 to 03:30. Backup 04:30, courier 06:00. Bank cut-off for Friday 24 July is 23:00 Wed 22 July, so there are about 20 hours in hand.
   - The work **agrees**
6. OVERTIME<br>v8 \$15,402,053.81, v9 \$15,335,520.22, difference -\$66,533.59 (0.43%). 597 employees are short, average about \$111 (marker's figures from the full data; the worker can only derive the total and the District 14 detail). Roughly \$3.5 million a year. Of 682 people in more than one stream, those with more than 40 combined hours lose. True rounding differences are at most 2 cents a person. District 14: 521 employees, 34 in more than one building, 26 short, total \$3,122.62, every one explained by the split. Example: employee 21073, 43.5 hours, 3.5 overtime in v8 and 0 in v9, \$53.59 short. The law is the Fair Labor Standards Act workweek rule and its New York counterpart; unpaid overtime can be doubled as damages.
   - The work **agrees**
7. MIGRATION TIME<br>Rows: 60,329,148 now; 21,788,919 from July 2023; 41,239,046 from July 2020. Factor 60.33 / 21.83 = 2.76. Section B 54+58+31+7 = 150 minutes becomes about 415. Night: backup 70 + script 418 + deploy 15 + smoke test 35 = about 538 minutes, against 480. Trimming at 72 months instead: backup 70 + trim about 80 + script about 286 + 50 = about 486, still over, and both sets of repeated keys (2021, 2022) remain. Even the plan as written leaves 49 minutes against a 185-minute restore. Answers within about 10% are fine.
   - The work **agrees**
8. UTC CONVERSION<br>QA missed it because its test week was loaded after the conversion. In production the whole week ending 18 July would be loaded before it. Measured on the week ending 27 June, a 4-hour shift cuts night hours from 171,896 to 107,749, about \$54,500 of night pay (marker's figure; the worker need only describe the effect). PAY310 v5 cannot run without B5: its insert names the unique key and fails if the index is missing.
   - The work **agrees**
9. LATER DATES<br>1 August is open for programs only, so the PAY610 code guard can go then. 8 August is open for 8 hours, too short for the PUNCH changes in one step on the full table. 22 August (12 hours) is the first window long enough, and even then about 9 hours of work leaves about 3 hours against a restore of 3 hours 5 minutes. A phased change (new column, fill in batches beforehand, then switch) is the stronger plan and earns the same credit. Guadalupe Hall should be told plainly that two-hourly punches will not arrive in July.
   - The work **agrees**
10. OTHER VALID FINDINGS (no separate points; do not penalize)<br>PAY450 waits only for PAY420D, while streams B and C ran longer in QA. PAY420 v8 ended at 23:16 on 14 July, 14 minutes before the nightly punch load, and is getting slower. The sign-offs accepted an open severity 1 defect without analysis. The proposed schedule was never run end to end in QA. If PAY610 fails, checks and the ledger wait too.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES<br>Moving PAY640 and TRS120 on 18 July, or by an approved break-fix before 27 July. A code guard in PAY610 in place of the settings, if retested by Saturday. A long acknowledgement wait (about 3 hours) in place of the 02:15 start. The label 'held', 'returned' or 'rejected' for the changes that do not go in.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Duplicate payroll. PAY610\_v4.py (120-second wait, new modifier on each build), batch\_operations.xlsx (2 automatic reruns, carried over from v3 and not marked as a change), KCB notice (5 to 15 minute acknowledgement, duplicate test on modifier). QA's simulator answered at once; the real certification file took 11 minutes (T33) and was sent by hand. Handle by job settings now and a code guard later.
- Overtime lost in the streams. schema script C2 splits by building while the program heading and chart sheet 4 say each stream has its own employees. Defect D-104 (682 duplicate keys) was the warning; it was silenced by adding the stream number to the key. QA passed the shortfall as rounding. Handle by refusing v9.
- Six-year rule and its knock-on. PAY900 breaks New York law. Refusing it leaves PUNCH at 60.3 million rows, so the schema work no longer fits the window and the unique index fails on old repeats. Two more changes fall with it.
- Holding PAY420 v9 changes PAY610. With v8 the file leaves near midnight, in the bank's maintenance period, so the obvious fix (wait 30 minutes) is not enough. The job needs a start time of about 02:15.
- Punches lost in a program nobody flagged. PAY420's closing update was safe with one nightly load and is unsafe with loads every two hours.
- Splitting the script. PAY610 v4 needs view C3, filed under PAY420's section, and grant D2 names a view that will not exist.
- False alarm. D-118 is the only red item in the test report and is not a fault. An experienced reviewer knows the 10-digit rule and does not delay the bank change for it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that PAY610 v4, as scheduled, would send the same payroll file to the bank more than once. | Connects all four facts: the program gives up after 120 seconds; the bank normally acknowledges in 5 to 15 minutes; the scheduler then reruns automatically (2 times, 5 minutes apart); each rerun takes a new File ID Modifier, so the bank treats it as a new file. States the result: about 12,950 employees paid twice, roughly \$10.1 million extra. Ideally notes that two copies (\$20.2M) fit under the \$25M bank limit, so only the third would be held. |
| c2 | 9 | Approves PAY610 v4 for 18 July on its own, with conditions that remove the duplicate-payment risk. | PAY610 v4 goes in on 18 July without PAY420 v9, with: automatic rerun set to 0; acknowledgement wait raised to at least 30 minutes; no rerun by anyone until the bank confirms it does not hold the file. Reason given: 18 July is the only window before the old bank service ends on 27 July. Rejects the claim that a 23:00 Tuesday cut-off forces PAY420 v9 in: for Friday pay the cut-off is 23:00 Wednesday (two banking days before). Also accept a code guard that blocks a second build, if retested before Saturday. |
| c3 | 8 | Sees that keeping PAY420 v8 puts the bank file into the bank's nightly maintenance period, and schedules around it. | Shows from the run history that with v8 PAY610 starts about 23:30 to 00:07 (00:07 on 14 July), inside or against the bank's 23:45 to 01:45 maintenance, when files are held and acknowledged only by about 02:15. A 30-minute wait would still fail. Sets PAY610 not before about 01:45 to 02:15 Wednesday, and checks that PAY640 and GL710 still finish before the 04:30 backup (about 03:15 to 03:45). Also accept a wait of about 3 hours from the normal start, or a later Wednesday send before 23:00 that deals with the backup and the 06:00 check courier. |
| c4 | 11 | Finds that PAY420 v9 underpays overtime for people who work in more than one building, and refuses it. | Statement C2 splits punches by building (MOD(site\_id,4)), so one person's week can fall in several streams and each applies the 40-hour test alone. Overtime law counts all hours for the employer in the week. Rejects QA's 'rounding' explanation: hours agree exactly but gross is \$66,533.59 (0.43%) low for one week, all in one direction. Supports it from the data, for example 682 extra GROSS rows, or the 26 District 14 employees short by \$3,122.62. Fix: split by employee number, and test overtime by employee. |
| c5 | 8 | Refuses PAY900 because New York requires payroll and time records to be kept for six years, not three. | Says New York Labor Law (section 195 or 661, or 12 NYCRR 142-2.6) requires six years, so the federal three-year rule quoted in the request is not enough. Notes that the program deletes permanently with no archive, although chart sheet 6 shows a 7-year archive. About 19 million rows between three and six years old would be lost. PAY900 does not run on Saturday; returns with at least 72 months or a proven archive. |
| c6 | 8 | Works out that without PAY900 the PUNCH schema changes cannot go in on Saturday. | Gives both consequences. Time: 60.3 million rows against 21.8 million rehearsed is about 2.8 times, so Section B (150 minutes) takes about 415, and the night about 9 hours against an 8-hour window. Index: B5 fails on the repeated keys from March 2021 (11,284) and December 2022 (2,906), which the trim had hidden in QA; the whole script then rolls back. So PAY310 v5 and PAY420 v9, which need these changes, are also held. |
| c7 | 7 | Finds that two-hourly punch loads can make PAY420 lose punches, in v8 as well as v9. | PAY420 reads unused punches, then at the end marks every unused punch up to the week-ending date as used (v8 line 169, v9 line 184). A load that commits in between (the 20:00 run; 22:00 too with v8) has its late punches for that week marked used but never paid or sent to LATE\_PUNCH. No error appears. Recognizes it was harmless with one load at 23:30, so PAY310 v5 is unsafe with either version. Fix: mark only the punches read, or keep loads and calculation apart with a job lock. |
| c8 | 8 | Run sheet lists exactly the schema statements that PAY610 v4 needs and no others. | A1, A2, A3, C3 (the view V\_ACH\_READY, which sits in the PAY420 section) and the grants D1 and D2, with D2 cut down to V\_ACH\_READY because V\_PUNCH\_STREAM will not exist. B1 to B6, C1 and C2 are excluded. Says the script must be reissued as a separate, tested file because it is one transaction. A3 is an index and may be left out. |
| c9 | 6 | Notices that PAY640 and TRS120 still point to the bank service that closes on 27 July. | Both jobs' schedule lines still use ftps1.kcbfiles.com with the old user and key, are marked unchanged, and no change request covers them, although chart sheet 2 shows them on KCB Connect and Treasury was told all is covered. Effect after 27 July: no check issue (Positive Pay) file and no balance file. Sets the new host, user, key and directories in the 18 July window, or another dated plan before 17:00 on 27 July. |
| c10 | 5 | Overrules QA's severity 1 defect D-118: the entry hash in the bank file is correct. | States that the Nacha entry hash field is 10 digits and holds only the rightmost 10 digits of the sum, so 32183107898 is properly written 2183107898. Closes D-118 as a wrong expected result, corrects test T26, and does not make it a condition of approval. |
| c11 | 3 | Requires the bank entry description to be PAYROLL, not WKLY WAGES. | Says Nacha rules have required the description PAYROLL on wage credits since 20 March 2026, and sets --entry-desc to PAYROLL in the Saturday job settings. |
| c12 | 6 | Finds that the PUNCH changes mislabel existing times as UTC and cannot be backed out as claimed. | Both points. B3 treats stored New York times as UTC, so existing punches move 4 hours earlier in summer (5 in winter), which spoils night pay and stops repeated punches matching; it should use 'America/New\_York'. The back-out claim is false: B4 drops CALC\_FLAG and B3 changes the time type, so PAY420 v8 cannot run, and only a restore of about 185 minutes would recover. |
| c13 | 5 | Lists where the charts disagree with the programs or schedule, and returns the chart set. | At least four of these six: sheet 4 splits by employee, script splits by building; sheets 2 and 4 wait for all four streams, schedule has PAY450 wait only for PAY420D; sheet 5 stops for an operator, scheduler reruns; sheet 6 archives, program does not; sheet 2 waits for punches to load, schedule has no such link; sheet 2 shows PAY640 and TRS120 on KCB Connect, schedule does not. Chart set not approved as drawn. |
| c14 | 5 | The one-page chart shows the batch that will really run on 21 July and operators could follow it. | Shows PAY310 v4 nightly, PAY420 v8 as one job, PAY450, PAY500, PAY610 v4 with its held start time and the bank at connect.kcbankny.com, PAY640, GL710 and the 04:30 backup, with times that match the run sheet. Shows what to do when no acknowledgement comes: stop, call the bank, do not rerun. No held item appears. Standard symbols, readable when printed, no crossed or stray lines. |

Fatal mistakes:

- Approves the whole release, or approves PAY420 v9 as written, for Saturday 18 July.
- Lets PAY610 v4 go live with automatic rerun still on and the 120-second wait unchanged.
- Runs PAY900 with 36 months on Saturday.
- Holds everything, including PAY610 v4, with no workable way to send the 28 July direct deposit file after the old bank service closes on 27 July.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
