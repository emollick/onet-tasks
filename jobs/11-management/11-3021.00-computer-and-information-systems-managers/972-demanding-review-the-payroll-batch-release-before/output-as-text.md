# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Batch\_chart\_Tuesday\_21\_July\_2026.pdf

[Open the file](output/Batch_chart_Tuesday_21_July_2026.pdf) · PDF, 44 KB

```
Tuesday night batch, 21 July 2026
Pay run 2629, week ending Saturday 18 July, pay date Friday 24 July. All times New York.
New or changed on 18 July
Times are planned; limits are in red
PAY310, PAY420, PAY450, PAY500, GL710: no change
Payroll closes edits
19:00
PAY420 v8
Gross pay, one stream
19:30 - 23:16
PAY450 v6
Deductions
23:16 - 23:49
PAY500 v11
Net pay
23:49 - 00:08
PAY610 v4
Direct deposit file
sent ONCE, about 00:10
Bank: KCB Connect
connect.kcbankny.com
edits no files 23:45 - 01:45
one file
answer, about 02:15
LATE_PUNCH
PUNCH
GROSS
PAYMENT
23:20 Operator
PAY420 still running?
Hold PAY310N until it ends
PAY310 v4 (PAY310N)
Nightly punch load
23:30 - 23:50
Payroll adjusts by hand, Wed
Bank answer?
ACCEPTED
No
DO NOT RERUN PAY610
02:30
No answer: operator calls the bank. Keep waiting.
Exit 12
Bank rejected it. Page Ethan King.
Exit 20
No answer or no connection. Page Ethan King.
03:40
STOP. Cancel PAY610 if still running. Start
PAY640 by hand. Hold GL710 until payments
are marked; run it after the backup.
A second file is a second payday.
Yes
PAY640 v7
Checks and issue file
02:15 - 02:41
GL710 v4
Ledger journal
02:15 - 02:55
reads GROSS and PAYMENT
Checks
courier 06:00 Wed
Not before the issue file is at the bank
DBBKUP
Full backup
04:30 - 05:40
PAY610, PAY640, GL710 off by 04:30
TRS120 v2
Balances to Treasury
06:30 Wed
balance file
issue file
Bank edits no files 23:45 - 01:45
19:00
20:00
21:00
22:00
23:00
00:00 Wed
01:00
02:00
03:00
04:00
05:00
06:00
07:00
PAY420
PAY450
PAY500
PAY310N
PAY610
waiting for the bank is normal
PAY640
GL710
DBBKUP
TRS120
02:30 call bank
03:40 STOP POINT
04:30 limit
06:00 courier
Bank File Operations, 24 hours: 212-555-0148
Client number 1132904417. Give the file name and the time sent.
File name: CFS_PPD_20260722_A.ach (20260721 if sent before midnight).
Write down who answered, when, and what they said.
If the direct deposit file is late
Friday is still safe. The bank takes the file until 23:00 Wednesday.
Nothing is sent again until the bank says it holds no file from this run.
Other fixes: run sheet, block B. Decision: Andrew Whitfield.
Call tonight
Andrew Whitfield, decisions
________________
Ethan King, programs
________________
Eric McDonald, database
________________
Josiah Chavez, bank
________________
For 21 July only. RFC-2026-0718
```

## Release\_26.07\_decision\_memo.docx

[Open the file](output/Release_26.07_decision_memo.docx) · Word document, 40 KB

**To:** Change board. **Copy:** Wanda Reed, Guadalupe Hall, Josiah Chavez, Ethan King, Eric McDonald, Anita Rahman, Bruce Taylor  
**From:** Andrew Whitfield, Manager, Application Systems  
**Date:** Friday 17 July 2026. **Request:** RFC-2026-0718

**Only the move to the new bank connection goes in on Saturday night.** The faster gross pay calculation, the two-hourly punches and the punch history trim stay out. On Tuesday 21 July gross pay is calculated by the same program as last week, and the direct deposit file goes to KCB Connect for the first time. With the conditions below met, I expect pay on Friday the 24th and Friday the 31st to be correct and on time.

| **Request**                                    | **Decision**                 | **Main reason**                                                                                                                                                       |
|------------------------------------------------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CR-2310** Direct deposit file to KCB Connect | **Approved with conditions** | The old bank service closes on Monday 27 July and this is the last window before that. As scheduled, the job could have paid everyone twice. New settings prevent it. |
| **CR-2312** Schema changes                     | **Approved with conditions** | Only the part for the bank file. Nothing that touches punches or gross pay.                                                                                           |
| **CR-2315** Schedule changes                   | **Approved with conditions** | Three job settings only. Two of them, for the check issue file and Treasury's balance file, were missing from the request.                                            |
| **CR-2307** Faster gross pay, four streams     | **Not approved**             | It underpays overtime for people who work in more than one building in a week.                                                                                        |
| **CR-2304** Punches every two hours            | **Not approved**             | It needs a change to the punch table that would shift every stored punch by four or five hours.                                                                       |
| **CR-2291** Trim punch history                 | **Not approved**             | It permanently deletes records that New York requires us to keep.                                                                                                     |
| **Charts SC-2607**, sheets 1-7                 | **Not approved**             | They show safeguards that the programs and schedule do not have. Operations will use the attached one-page chart.                                                     |

#### Why it does not have to go in as one piece

The request gives a bank deadline of 23:00 and says our midnight file would miss it without the faster calculation. The bank's notice sets the deadline at 23:00 **two banking days before payday**. For Friday the 24th that is Wednesday night, so a file sent just after midnight on Tuesday has almost 23 hours to spare. The bank part of the database script also stands on its own. I ran it separately on a test copy, and the statements today's gross pay program depends on still worked.

#### What makes the bank change safe

- **One file, never sent again automatically.** The bank answers each file in 5 to 15 minutes. The job was set to wait 2 minutes and then send again, twice. The bank treats each copy as a new instruction: about \$10.1 million paid twice, with only the third copy stopped by our credit limit. The job will now wait three hours, and nobody resends until the bank says it has no file.

- **A late answer is normal.** The bank does not process files from 23:45 to 01:45, so we expect its answer at about 02:15 on Wednesday. Checks and the ledger follow and finish at about 03:00, ahead of the 04:30 backup.

- **All three bank files move.** Josiah asked whether everything of ours was covered. It was not. Left as it was, the check issue file and the morning balances would have stopped after 27 July.

- **The statement description must be PAYROLL.** Since 20 March 2026 the Nacha rules require that word for wages, so Payroll cannot have WKLY WAGES.

- **The open QA defect (D-118) is not a defect.** The control total has ten digits by rule, and longer sums lose the leading digit. The program is right and the expected test result was wrong.

#### Why the rest stays out

- **Faster gross pay.** Work is divided by building, not by employee, so each part of a person's week is tested against 40 hours separately. In the test week gross pay came out \$66,533.59 low, and this was put down to rounding. It was lost overtime: in District 14, 26 of 521 people were short, by \$11 to \$284. Also, deductions would start when only one of the four streams had to be finished, so some people could have been paid short or not at all.

- **Two-hourly punches.** The stored times are New York times, but the script treats them as UTC. A shift that began at 22:00 would show as 18:00 and lose half its night differential, and the first new files would load recent shifts a second time.

- **Punch history.** Three years is the federal rule. New York requires six (Labor Law 195(4)). The program would delete 38.5 million rows, about half of them less than six years old, and it does not make the archive copy that the chart shows.

- **They depend on each other.** Without the trim, the punch table changes fail on duplicate rows from 2021 and 2022, and would take about 7 hours, not 2½. And the 15-minute back-out in the request would not work, because the old gross pay program cannot run on the changed tables.

#### Conditions, to be met before 22:00 on Saturday

| **What**                                                                                                                                                         | **Who**           | **By**    |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-----------|
| The new bank program itself sends a test file to KCB Connect and reads the answer. So far it has only done this with a simulator.                                | Ethan, Josiah     | Sat 12:00 |
| The check and balance jobs sign on to KCB Connect. If one cannot, that job alone stays on the old service for now.                                               | Ethan, Josiah     | Sat 12:00 |
| The reduced database script is rehearsed, and all of Tuesday's programs run on the result.                                                                       | Eric, Anita       | Sat 12:00 |
| The bank confirms the Wednesday 23:00 deadline, the word PAYROLL and our key. Josiah and Guadalupe both sign on to the bank's portal, which is our backup route. | Josiah, Guadalupe | Fri 17:00 |
| TimeGate confirms that it keeps sending the nightly New York-time file until we say otherwise.                                                                   | Ethan, Guadalupe  | Fri 17:00 |

If the bank test is not passed, Tuesday the 21st runs on the old service exactly as last week. The new program then needs Wanda's approval to go in outside a window, before the 27th.

#### What happens next

| **When**      | **What**                                                                                                                                                                                                                                                                                          |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tue 21 July   | First live file to KCB Connect. The old service is still there as a way back.                                                                                                                                                                                                                     |
| Sun 26 July   | After the machine room shutdown, Eric loads Saturday's punch file by hand after 14:00. Those shifts are paid on the 31st.                                                                                                                                                                         |
| Tue 28 July   | Pay for Friday the 31st, with the same settings. The old service is gone. The backup is the bank's portal, until 23:00 Wednesday: Josiah uploads, Guadalupe approves.                                                                                                                             |
| Sat 1 August  | Programs only. The bank program is corrected so that it cannot send a second file while the first is unanswered.                                                                                                                                                                                  |
| Sat 8 August  | **CR-2291**, if counsel has confirmed how long we keep records and the archive copy works. At least six years.                                                                                                                                                                                    |
| Sat 22 August | **CR-2304, CR-2307** and the rest of **CR-2312 and CR-2315**, with corrected **charts** (redrafted by 31 July). QA complete by 14 August on a full-size copy. This is the first window long enough: the work needs about 9 hours and other windows are 8. First pay date on it: Friday 28 August. |

**Guadalupe:** your supervisors were promised two-hourly punches for July. They will not have them before Sunday 23 August. I would sooner you told them now. Separately, the review found that today's program pays one hour too little to people on shift on the night the clocks go back. Please check pay for the night of 1-2 November 2025.

**One existing risk on Tuesday:** gross pay now ends only 14 minutes before the 23:30 punch load. If the two overlap, late punches can be lost. The operator will check at 23:20 and hold the load if needed. From 1 August the schedule will do this.

#### What I have assumed

The check and balance programs were not in the folder, so I assume they can use the new connection; the test above settles it. Counsel has not yet confirmed the six-year rule. A file the bank holds overnight counts as received when it arrives. Tuesday's gross pay takes about as long as last week (3 h 46 min). Details are in the review log and run sheet.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Release\_26.07\_review\_log\_and\_run\_sheet.xlsx

[Open the file](output/Release_26.07_review_log_and_run_sheet.xlsx) · Excel workbook, 33 KB

**Sheet: Review log**

| Release 26.07 review log (RFC-2026-0718) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Review of 16 July 2026. 44 rows: 6 critical, 22 high, 10 medium, 4 low, 2 not a defect. Programs and schedule first, charts after. Line numbers are those of the files submitted with the request. |   |   |   |   |   |   |   |   |   |   |
| Critical: wrong pay, double payment or records lost.   High: a pay run, a bank file or the back-out fails.   Medium: can fail or mislead in some cases.   Low: small error.   None: reported or claimed, but not a defect. |   |   |   |   |   |   |   |   |   |   |
| "Checked on a test copy" means the statement was run on 16 July on a small PostgreSQL 16 database built from schema\_current.sql with made-up rows. Production is 15.12, so E. McDonald still rehearses (run sheet, gate G1). District 14 pay was recalculated from the shift sheet with the PAY420 v9 … |   |   |   |   |   |   |   |   |   |   |
| No. | Change | Severity | Where | Line, statement, sheet or job | What is wrong | What it would do in production | What has to change | Test that proves it | Owner | Needed by |
| 1 | CR-2310<br>CR-2315 | Critical | batch\_operations.xlsx, sheet Schedule - 26.07, row 12 (PAY610)<br>PAY610\_v4.py | Parameter --ack-wait 120; Auto rerun 2 / 5 min<br>PAY610 lines 114-124, 145, 153-154, 179-184 | The job waits 2 minutes for an answer the bank posts in 5 to 15 minutes (notice, section 4). It then exits 20, and the scheduler runs it again twice. Payments are still R, so each rerun builds the same payments under the next File ID Modifier. | Three files go to the bank, about 7 minutes apart. The bank compares only origin, date and modifier (section 6), so it accepts A and B as separate instructions. At the parallel-week figure that is \$10,077,475.15 paid twice. The third copy would take us to \$30.2 million and is held by the \$25 … | For 18 July, settings only: --ack-wait 10800 and Auto rerun 0 (run sheet J1). No rerun by hand until the bank has said it does not hold the file. | Simulator set to answer after 11 minutes, then again after 2 h 05 min. Run PAY610 from the scheduler with the J1 settings. Expect one file in /inbound/ach, one ACH\_FILE row with status ACKED, every DD payment S. Then set no answer at all: expect exit 20, one file, no rerun. | E. King, A. Rahman | Before Sat 18 Jul 22:00 |
| 2 | CR-2312 | Critical | schema\_26.07\_migration.sql | B3, line 48: USING punch\_ts AT TIME ZONE 'UTC' | PUNCH\_TS holds New York wall-clock time (schema\_current.sql line 41). The statement reads it as UTC, so every stored punch moves 4 hours earlier in summer and 5 in winter. | A 22:00-06:00 shift becomes 18:00-02:00 and loses half its night differential. Run on the District 14 test week, pay changes for 498 of 521 employees. The first PAY310 v5 file repeats 48 hours in true UTC; those punches no longer match, are stored again, and the pairing breaks, so an 8-hour shift … | Convert from America/New\_York. Decide and write down how punches between 01:00 and 02:00 on the November clock-change nights are treated. | Load one week with PAY310 v4 (New York times), run B3, then load a v5 file covering the same 48 hours: 0 added. Parallel for that week: night hours and gross equal to v8 for every employee. | E. King | QA done by Fri 14 Aug (window 22 Aug) |
| 3 | CR-2307<br>CR-2312 | Critical | schema\_26.07\_migration.sql | C2, line 73: MOD(p.site\_id, 4) + 1<br>PAY420\_v9.py lines 150-172 | Work is split by building, not by employee. Each stream tests its own part of the week against 40 hours. PAY450 adds the parts up but cannot put the overtime back. | Anyone who works more than 40 hours across two streams loses overtime: 682 employees were split in the test week and gross was \$66,533.59 short. In District 14, all 26 split employees are short, by \$10.97 to \$283.87. Employee 57108 worked 53.75 hours and gets 0 overtime hours instead of 13.75. This … | One employee's punches must all fall in one stream, as chart sheet 4 says. | Parallel for week ending 27 June: 14,183 GROSS rows, and gross equal to v8 to the cent for every employee. Employee 57108: 13.75 overtime hours, \$2,503.25. Add a test case with two buildings in two streams. | E. King | QA done by Fri 14 Aug (window 22 Aug) |
| 4 | CR-2307<br>CR-2315 | Critical | Schedule - 26.07, row 10 (PAY450) | Predecessors: PAY420D | PAY450 waits for stream 4 only. In QA stream 4 ended at 41 minutes, stream 3 at 42 and stream 2 at 44. QA started PAY450 by hand when all were done, so the test could not show this. | Deductions start while other streams are still working. A stream writes nothing until its end, so its employees are missing: short pay or no pay, with every job ending 0. | Predecessors PAY420A, PAY420B, PAY420C, PAY420D. Add a check that stops PAY450 if any stream for the run has not finished. | Run the night from the QA scheduler, not by hand, with stream 2 delayed 20 minutes. PAY450 starts after the last stream; 14,183 employees paid. Repeat with stream 1 failing: PAY450 must not start. | E. King | QA done by Fri 14 Aug (window 22 Aug) |
| 5 | CR-2291 | Critical | PAY900\_v1.py<br>Schedule - 26.07, row 15<br>RFC section 2, CR-2291 | Line 34 (default 36), line 41; --keep-months 36 | Three years is the federal period. New York Labor Law section 195(4) requires payroll records, including hours worked, to be kept for six years, and wage claims can go back six years. PUNCH is the record of hours worked. | On 18 July it would permanently delete every row before 1 July 2023: 38,540,229 rows. About 19.5 million of them are less than six years old. | Company counsel to confirm the period in writing, including any litigation hold. Not less than 72 months; sheets 2 and 6 already say 7 years (84). | Written confirmation attached to the request. --report-only with the agreed value: the first date kept is at least six years back. | E. King, G. Hall | Window Sat 8 Aug |
| 6 | CR-2291 | Critical | PAY900\_v1.py<br>SC-2607 sheets 2 and 6 | Lines 50-61 | Charts show old rows copied to archive, kept 7 years, and counts agreed before anything is deleted. The program has none of this. It counts, then deletes and commits 500,000 rows at a time. | No copy exists except the backup taken that night. Once that backup is recycled the records are gone. | Add the archive copy, the count check and a stop if counts differ, or take them off the chart and explain why. Nothing is deleted until the archive has been read back. | Archive row count and hash total equal the rows to be deleted. Restore one week from the archive and compare. Force a count difference: exit not 0, nothing deleted. | E. King | Window Sat 8 Aug |
| 7 | CR-2310 | High | PAY610\_v4.py | Lines 22-24 (RESTART note), 141-156, 179-184 | The program does not look in ACH\_FILE for a file already sent for the run and not answered. NOACK is written both when nothing was uploaded and when a file was uploaded and not answered. There is no way to record an answer that comes late. The RESTART note tells the operator to rerun from the top. | Any rerun after an upload can pay everyone twice. With Auto rerun 0 the only protection is the operator. | A run with a file in BUILT or NOACK status must not build another until that file is answered or written off by hand. Show "never uploaded" and "uploaded, no answer" as different statuses. Allow a restart that only looks for the answer to the existing file. Correct the RESTART note. Until then, run … | (1) Kill the job after upload, rerun: no second file, answer picked up, payments marked once. (2) Connection refused before upload, rerun: one file sent. (3) Rejected, rerun: new file allowed. | E. King | Window Sat 1 Aug |
| 8 | CR-2310<br>CR-2315 | High | Schedule - 26.07, row 12 (PAY610)<br>RFC section 2, CR-2310 | --entry-desc "WKLY WAGES"<br>PAY610 lines 71, 134 | From 20 March 2026 the Nacha rules require the Company Entry Description PAYROLL on PPD credits that pay wages. The bank holds us to the rules in force (notice, section 7). | Every file would break the rule. The bank could refuse the file and Nacha can fine. The content is our responsibility as originator. | Use --entry-desc PAYROLL (run sheet J1). Tell Payroll the wording on statements cannot be WKLY WAGES. | Batch header record (type 5), positions 54-63, reads "PAYROLL   ". Replaces expected result of T32. | E. King, J. Chavez | Before Sat 18 Jul 22:00 |
| 9 | CR-2315 | High | Schedule - 26.07, row 13 (PAY640)<br>RFC section 2 and comment of 14 July 10:52 | --issue-host ftps1.kcbfiles.com --issue-dir /in/chkissue; Changed? = N | The check issue file moves to KCB Connect too (notice, section 2). The release leaves it on the old service. "Yes, that is CR-2310" is not correct. | From 17:00 on Monday 27 July the connection is refused. On the night of 28 July the issue file for about 1,200 checks does not reach the bank, and checks dated 31 July may be refused under Positive Pay. | Run sheet J2: host connect.kcbankny.com, directory /inbound/issue, user CFSPAY, the new key. If PAY640 v7 cannot sign on over SFTP, keep the old settings for the 21st and bring a break-fix to W. Reed by Thu 23 July. | From QA, PAY640 v7 signs on with the new key and places an issue file in /inbound/issue that the bank reads as a test. On the 21st, the bank shows the file before 06:00 Wed with the same count and total as the checks printed. | E. King, J. Chavez | Before Sat 18 Jul 22:00 |
| 10 | CR-2315 | High | Schedule - 26.07, row 17 (TRS120) | --host ftps1.kcbfiles.com --dir /out/bai2; Changed? = N | The prior-day balance file also moves (notice, section 2). Not in the release. | From Tuesday 28 July, 06:30, Treasury has no balances. The job only sends an e-mail when it fails. | Run sheet J3: host connect.kcbankny.com, directory /outbound/bai2, user CFSPAY, the new key. Same fallback as PAY640, but needed by Mon 27 July 17:00. | Monday 20 July, 06:30: exit 0, and J. Chavez agrees the balances to the KCB Business portal by 07:30. | E. King, J. Chavez | Before Sat 18 Jul 22:00 |
| 11 | CR-2310 | High | test\_results\_26.07.xlsx, sheet Cases | T28, T30, T33 | T28 and T30 used the QA simulator, which answers at once. For T33 the file was uploaded by hand (14:02) and the answer read by hand (14:13). PAY610 itself has never signed on to the bank, uploaded, renamed the .tmp file or read an answer there. The 11 minutes in T33 already showed that 120 seconds … | The first real use of the connection would be a live \$10 million file. | Run the connection end to end before Saturday, with the program doing the work. J. Chavez to clear the test file with File Operations first so that it is not processed as live, and to ask whether a .tmp name in /inbound/ach is left alone until it is renamed. | PAY610 v4 from QA, --ack-wait 3600, test file to connect.kcbankny.com. Expect upload, rename, ACCEPTED read by the program, exit 0. | E. King, J. Chavez | Before Sat 18 Jul 22:00 |
| 12 | CR-2312 | High | schema\_26.07\_migration.sql<br>batch\_operations.xlsx, sheet PUNCH statistics | B5, line 54 (ux\_punch\_key) | PUNCH holds 14,190 repeated keys: 11,284 from March 2021 and 2,906 from December 2022. QA built the index clean only because PAY900 had already deleted those years. | Without PAY900 the index fails and the whole script rolls back, after at least five hours of work. Checked on a test copy: "could not create unique index ux\_punch\_key". | Add a step that moves the repeated rows to an archive table and keeps one of each. State which row is kept, since LATE\_PUNCH may point to either PUNCH\_ID. Do not rely on PAY900 to clear them. | On an untrimmed copy of production: 14,190 rows moved, B5 builds, row count before = after + 14,190, no LATE\_PUNCH row left without its punch. | E. King, E. McDonald | QA done by Fri 14 Aug (window 22 Aug) |
| 13 | CR-2312 | High | schema\_26.07\_migration.sql<br>test\_results, sheet Rehearsal | B2 (54 min), B3 (58), B5 (31), B6 (7) | The rehearsal times are for 21.8 million rows. Production has 60.3 million, 2.76 times as many. | Section B takes about 6 h 55 min instead of 2 h 30 min. With backup, deploy and smoke test that is about 9 hours. The 18 July and 8 August windows are 8 hours. | Plan for the 12-hour window on Sat 22 August, or rework Section B so the table is rewritten once. Rehearse on the full-size table. | Timed rehearsal on an untrimmed copy. Script finished, checked and decided by 04:55, so that a 185-minute restore still ends by 08:00. | E. King, E. McDonald | QA done by Fri 14 Aug (window 22 Aug) |
| 14 | CR-2312 | High | RFC section 5<br>schema\_26.07\_migration.sql | B3, B4 (line 51), C1 (lines 63-67) | The request says the changes "only add" and the old programs can go back in 15 minutes at any time. B4 drops CALC\_FLAG, which PAY420 v8 reads and sets (lines 129, 140, 169). C1 makes STREAM\_NO mandatory, and v8 does not supply it (line 161). | PAY420 v8 cannot run after the script. Checked on a test copy: both statements fail. Back-out then means a 185-minute restore and the loss of everything since the backup. After a pay run it is not a real option. | Keep CALC\_FLAG in step until the new programs have run two pay weeks, or supply a tested reverse script. Rewrite section 5 to say what can be undone, how and until when. | In QA: apply the script, run one pay week on the new programs, back out, run the next week on v8. Gross agrees. | E. King, E. McDonald | QA done by Fri 14 Aug (window 22 Aug) |
| 15 | CR-2307<br>CR-2312 | High | schema\_26.07\_migration.sql<br>test\_results, Defects D-104 | C1, lines 63-67 | D-104 (duplicate key, 682 employees) was the warning that employees were being split. Adding STREAM\_NO to the key removed the warning and left the fault. | GROSS accepts two or more part-weeks for one employee and nothing complains. | Keep the key (run\_id, emp\_id). If STREAM\_NO is wanted for information, make it a plain column. Reopen D-104. | Four streams together on the original key: all end 0, one row per employee. | E. King, A. Rahman | QA done by Fri 14 Aug (window 22 Aug) |
| 16 | CR-2312 | High | RFC section 4 | Steps 23:10 to 05:11, "49 minutes in hand" | A restore takes 185 minutes, so it must start by 02:55 to finish by 06:00. The plan is still inside the script at that time and starts the smoke test at 04:36. | If the smoke test failed, systems would not be back until after 08:00 Sunday. | Every plan needs a stated last time to decide, set from the restore time. The plan for 18 July is replaced by the run sheet. | Plan for 22 August shows the decision at or before 04:55. | E. King, E. McDonald | QA done by Fri 14 Aug (window 22 Aug) |
| 17 | CR-2307 | High | test\_results, sheets Parallel and Summary | Gross pay row; tolerance 0.50%; note "put down to rounding"; T22 | Rounding can move an employee by a cent or two. The District 14 sheet has no difference that small: 495 employees agree exactly and 26 are short by \$10.97 or more. All 26 show fewer overtime hours in v9. The company total for overtime hours was not compared. | A \$66,533.59 weekly underpayment was passed at 0.43%. | Tolerance 0.00 for hours and overtime hours, and 2 cents per employee for gross. List every difference. T22 changes to Fail. | Parallel sheet has paid, overtime and night hours and gross per employee, with no unexplained line. | A. Rahman | QA done by Fri 14 Aug (window 22 Aug) |
| 18 | CR-2307<br>CR-2304 | High | PAY420\_v9.py<br>Schedule - 26.07, rows 5-9 | v9 lines 150-155 (read) and 183-188 (mark)<br>PAY310I every 2 hours; PAY420A-D at 19:30 | PAY420 reads open punches at the start and, at the end, marks every open punch up to the week-ending date as used. The 20:00 punch load falls inside the 19:30-20:14 run. | A late punch loaded at 20:00 is marked used, but it is neither paid nor sent to LATE\_PUNCH. With about 400 late punches spread over Monday to Wednesday, that is roughly a dozen a week, and nobody is told. | Mark only the punches that were read. Also hold PAY310I while PAY420 runs, by predecessor or job lock, and make the "All punches loaded?" test on chart sheet 2 real. | Start PAY420, load a late punch for the paid week while it runs, let it finish. The punch must still be open, or be in LATE\_PUNCH. | E. King | QA done by Fri 14 Aug (window 22 Aug) |
| 19 | None (production) | High | PAY420\_v8\_production.py<br>Schedule - current, row 5 (PAY310N) | v8 lines 127-141 (read) and 168-170 (mark)<br>PAY310N not before 23:30 | The same fault is in production today. It has been safe because PAY420 ends before the nightly load. On 14 July PAY420 ended at 23:16, 14 minutes before PAY310N, and the run is getting about a minute longer each week. | If PAY420 runs past 23:30 on a Tuesday, late punches in that night's file are lost without notice. | For 21 July: at 23:20, if PAY420 has not ended, the operator holds PAY310N until it has (run sheet step 18). From 1 August: on Tuesdays PAY310N waits for PAY420 on the schedule. | Run history: no Tuesday PAY310N start earlier than PAY420 end. QA: same test as the row above, with v8 and PAY310 v4. | E. McDonald, E. King | Tue 21 Jul by hand; schedule in window Sat 1 Aug |
| 20 | CR-2304 | High | PAY310\_v5.py | Line 76: ON CONFLICT (clock\_id, emp\_id, punch\_ts) | v5 needs the unique key from B5 and the zone-aware column from B3. Neither goes in on 18 July. | Deployed without them, every load fails with exit 16 and no punches are stored. | Keep v5 out of the production library and PAY310I out of the schedule until Section B is in. PAY310 v4 and PAY310N stay. | Sunday 19 July: production library shows PAY310 v4; schedule has PAY310N and no PAY310I. | E. King | Before Sat 18 Jul 22:00 |
| 21 | CR-2304 | High | RFC section 2, CR-2304<br>PAY310\_v5.py lines 12-16 | TimeGate feed change "from July" | The papers do not say who switches TimeGate to UTC files, or when. | If TimeGate changes the live feed while PAY310 v4 is running, the nightly load either rejects the file or stores times 4 hours late. Both hit the next pay run. | Written confirmation from TimeGate that the nightly New York-time file continues until we give notice, and that UTC files go only to the test feed. | E-mail from TimeGate on file before Saturday. PAY310N log for 19 and 20 July shows the usual file and count. | E. King, G. Hall | Fri 17 Jul 17:00 |
| 22 | CR-2315 | High | Schedule - 26.07, line 2; test T42 | "Loads to the scheduler from this sheet on implementation night" | The sheet is loaded whole. T42 checked the syntax only; the jobs have never run from it. | Loading it brings in PAY310I, PAY420A-D and PAY900, and removes PAY310N and PAY420. None of these match what is approved. | Do not load the sheet. Change three rows by hand on the schedule now in production (run sheet J1-J3). For the next release, run a full night from the QA scheduler. | Export after the change and compare it with the export of 13 July: only PAY610, PAY640 and TRS120 differ. | E. King, E. McDonald | Before Sat 18 Jul 22:00 |
| 23 | None (operations) | High | batch\_operations.xlsx, sheet Change windows, row 7 | Sat 25 Jul 16:00 to Sun 26 Jul 14:00, all servers down | PAY310N at 23:30 Saturday and DBBKUP at 04:30 Sunday cannot run. Saturday is the last day of the week paid on 31 July. | If Saturday's punch file is missed, shifts for 25 July are not paid on the 31st. | TimeGate to keep or resend Saturday's file. Load it by hand after 14:00 on Sunday 26 July, then take a full backup. | PAY310N log shows the 25 July file loaded, with a count in line with other Saturdays, before Tuesday 28 July. | E. McDonald | Sun 26 Jul |
| 24 | CR-2310 | Medium | Schedule - 26.07, row 12 (PAY610)<br>SC-2607 sheet 2 | Est. minutes 5 | With today's PAY420 the file leaves at about 00:10. The bank does not edit files from 23:45 to 01:45, Monday to Friday nights, and normally answers held files by 02:15 (notice, section 5). | PAY640 and GL710 wait for PAY610, so they start at about 02:15, not 00:10. GL710 takes up to 44 minutes and must be off before the 04:30 backup. There is room, but an operator who is not told will treat a normal wait as a hang. | Estimate 125 minutes on the job row. Operator calls the bank at 02:30 and works to the stop point at 03:40 (run sheet steps 22-25). The 11 pm cut-off is Wednesday night, so the hold does not put Friday at risk. | Tuesday 21 July log: PAY610 ends by about 02:15; PAY640 and GL710 off before 04:30. | E. McDonald | Before Sat 18 Jul 22:00 |
| 25 | CR-2310 | Medium | PAY610\_v4.py | Lines 98-101 (connect) | The program does not check the bank's host key when it signs on. | If the address were ever redirected, we would send names, account numbers and pay to the wrong machine without a warning. | Check the server's host key against the bank's published fingerprint, and stop if it differs. For 18 July: compare it by hand once, in the sign-on test. | Point the job at a test server with a different key: expect exit 20 and no upload. | E. King | Window Sat 1 Aug |
| 26 | CR-2312 | Medium | schema\_26.07\_migration.sql | D2, line 94 | One GRANT names both V\_PUNCH\_STREAM and V\_ACH\_READY. With C2 left out, the first view does not exist. | The bank part of the script fails on its last statement and rolls back. Checked on a test copy. | For 18 July use the statement in run sheet S7, which names V\_ACH\_READY only. Grant V\_PUNCH\_STREAM with C2 later. | Run sheet S1-S7 on a copy of the production schema: no errors, checks C1-C4 as stated. PAY420 v8, PAY450, PAY500, PAY610 v3 and v4, PAY640 and GL710 all run on the result. | E. McDonald, A. Rahman | Before Sat 18 Jul 22:00 |
| 27 | CR-2307 | Medium | PAY420\_v9.py<br>PAY420\_v8\_production.py | v9 lines 13-15 "Pay rules unchanged"; RFC section 2<br>v8 lines 41-45, 98 | v9 pays elapsed hours on clock-change nights and v8 does not. v9 is right, but it is a change in pay and the request says there is none. v8 underpaid the hour on the night of 1-2 November 2025. | On the next change, night of 31 October to 1 November 2026, v8 underpays one hour to everyone on shift. Last November's hour may still be owed. | State it as a pay change and have Payroll approve it. Payroll to review pay for last November's night. The corrected v9 must be in before 31 October. | T15, plus a spring case: 22:00-06:00 on 7 March 2026 pays 7 elapsed hours less meal. Payroll signature on both. | E. King, G. Hall | QA done by Fri 14 Aug (window 22 Aug) |
| 28 | CR-2304 | Medium | PAY310\_v5.py | Lines 96-99 | No file waiting ends with exit 0. Files are also picked up at the even hour, when TimeGate may still be writing one, and nothing checks that a file is complete. | If the feed stops, nobody is told, and Tuesday's pay can run without the last punches. A file cut short goes to "done" and is put right only by the next load. | Alert when no file has come for a set time. Before PAY420 starts, check that the last file expected was loaded. Agree an end-of-file mark or a rename with TimeGate. | (1) Withhold two files: alert raised, PAY420 does not start. (2) Present half a file: not loaded until complete. | E. King | QA done by Fri 14 Aug (window 22 Aug) |
| 29 | CR-2304 | Medium | PAY310\_v5.py<br>RFC section 2, CR-2304 | Lines 14-16 (48-hour repeat) | Two things are not stated. (a) Does "previous 48 hours" mean time punched or time received? (b) What happens to a punch that Payroll has corrected or deleted when the next file repeats the original? | (a) Punches from a clock off line for more than 48 hours might never be sent. (b) The original could come back beside the corrected one and spoil the pairing. | Get (a) in writing from TimeGate. For (b), describe how edits are kept and make the load respect them. | (a) Clock off line 60 hours, then on: punches arrive. (b) Correct one punch time and delete another, load the repeat: both stay as Payroll left them. | E. King, G. Hall | QA done by Fri 14 Aug (window 22 Aug) |
| 30 | CR-2291<br>CR-2315 | Medium | Schedule - 26.07, row 15 (PAY900) | First Sunday 02:00; Auto rerun 1 / 30 min | The next first Sunday is 2 August, inside a window marked "No database changes (storage firmware)". A first run of 158 minutes from 02:00 would also run into the 04:30 backup. | A large delete during firmware work, or a backup that cannot start. | Do not load the row. When resubmitted: first run by hand in a window, then monthly, off before 04:30, with no automatic rerun. | Schedule export of 19 July has no PAY900. | E. King | Before Sat 18 Jul 22:00 |
| 31 | CR-2310 | Low | PAY610\_v4.py | Lines 119-121, 187 | The answer is read as soon as the .ack file exists. If it is still empty, the program treats that as a rejection. | Exit 12 and status REJECTED for a file that the bank may have accepted. | Treat an empty or unknown first word as "not answered yet". Until then: on exit 12, read the .ack file itself and confirm with the bank before anything is sent again. | Simulator creates an empty .ack, fills it after 20 seconds: expect ACKED. | E. King | Window Sat 1 Aug |
| 32 | CR-2304 | Low | test\_results, Defects D-113 | PAY310 reject file overwritten | Agreed as severity 4. Each two-hourly file has its own name, so it matters only on a reload of the same file. | Minor loss of a reject list. | Leave for the next release, as logged. | Reload one file with rejects: both lists kept. | E. King | Next release |
| 33 | CR-2310 | None | test\_results\_26.07.xlsx, Defects D-118 and Cases T26<br>PAY610\_v4.py | PAY610 line 83 | Not a defect. The Nacha entry hash has ten positions. When the sum is longer, the high-order digits are dropped and the last ten are used. 32183107898 becomes 2183107898, which is what the program prints. | None. "Fixing" it would make the program fail, because eleven digits do not fit in the field. | Close D-118 as "works as designed". Correct the expected result of T26. D-118 no longer holds PAY610 back. | T26 with expected 2183107898: pass, in both the batch control and the file control record. | A. Rahman | Before Sat 18 Jul 22:00 |
| 34 | CR-2310 | None | RFC section 3, third reason | "The KCB cut-off is 23:00 ... PAY610 v4 therefore depends on PAY420 v9" | Cut-off misread. It is 23:00 two banking days before the pay date (notice, section 5). For Friday 24 July that is Wednesday 22 July; for the 31st it is Wednesday 29 July. | None. A file sent at 00:10 on Wednesday has nearly 23 hours in hand. PAY610 v4 does not depend on PAY420 v9. | Take the dependency out of the request. J. Chavez to confirm the cut-off with the bank in the same call as the test. | Bank confirms by e-mail: received by 23:00 Wed 22 July = paid Fri 24 July, including a file held overnight. | E. King, J. Chavez | Before Sat 18 Jul 22:00 |
| 35 | Charts | High | SC-2607 sheet 4 | Box "Split open punches by employee number"; note "An employee's punches are all in one stream"; "one row each" | The view splits by building (C2, line 73). 14,865 rows were written for 14,183 employees. | Anyone who checks the chart concludes that overtime is safe. It is not. | The chart shows what the program should do. Keep it, and redraw only if the corrected split differs. LATE\_PUNCH is fed by all four streams, not only stream 4. | Sheet 4 checked line by line against the corrected C2 and v9 by someone other than the author. | B. Taylor | Fri 31 Jul (redraft) |
| 36 | Charts | High | SC-2607 sheet 2 | Diamond "All punches loaded?" and bar "all four complete" | Neither exists. PAY420A-D wait only for PAYEDIT-CLOSE, and PAY450 waits only for PAY420D. | Operations would rely on two controls that are not there. | Redraw from the corrected schedule. Every wait on the chart names the job or check that enforces it. | Each arrow into a job matches its Predecessors entry on the schedule. | B. Taylor | Fri 31 Jul (redraft) |
| 37 | Charts | High | SC-2607 sheet 2 | Note "All bank traffic by KCB Connect"; lines PAY640 to bank and bank to TRS120 | In the schedule as submitted, PAY640 and TRS120 still use ftps1.kcbfiles.com. | Hides the 27 July failure from Treasury. | Right once J2 and J3 are in. Show host and directory for each of the three files. | Chart agrees with the schedule export of 19 July. | B. Taylor | Fri 31 Jul (redraft) |
| 38 | Charts | High | SC-2607 sheet 5 | "Stop. Operator calls bank, no resend until bank answers" | The rule on the chart is right. The schedule (2 reruns) and the RESTART note in PAY610 do the opposite. | See No. 1. | Keep the rule. Add the waiting time, the 23:45-01:45 hold, the 02:30 call and the route for a late answer. Add the entry description PAYROLL. | Walk-through with Operations: no answer, late answer, rejected. | B. Taylor | Fri 31 Jul (redraft) |
| 39 | Charts | High | SC-2607 sheet 6, and Archive on sheet 2 | "Copy old rows to archive tape", "Counts agree?", "keep 7 years" | The program has none of these steps, and it keeps 36 months. Sheet 7 shows PAY900 with a delete only, so the set contradicts itself. | Payroll and Operations would believe a copy exists. | Hold until CR-2291 is resubmitted, then redraw sheets 2, 6 and 7 from the program. | Sheets 2, 6 and 7 and the program name the same archive, period and check. | B. Taylor | Window Sat 8 Aug |
| 40 | Charts | Medium | SC-2607 sheet 2 | "Expected finish 21:30 Tuesday" | Streams end 20:14, PAY450 20:47, PAY500 21:06, PAY610 21:11 plus the bank's 5 to 15 minutes, then GL710 40 minutes: about 22:00. | Wrong expectation for operators. | Recalculate from the schedule and show the 04:30 limit. | Arithmetic on the chart agrees with Est. minutes on the schedule. | B. Taylor | Fri 31 Jul (redraft) |
| 41 | Charts | Medium | SC-2607 sheet 2 | PAY640, GL710, LATE\_PUNCH | PAY640 and GL710 have no line showing that they wait for PAY610. GL710 also reads GROSS (sheet 7). "Payroll adjusts by hand" is on sheet 1 and missing here, as is the 04:30 backup. The LATE\_PUNCH line leaves the bar, not the streams. | An operator cannot tell from the chart what may start after a PAY610 failure. | Add the missing lines and boxes. | Same check against Predecessors and sheet 7. | B. Taylor | Fri 31 Jul (redraft) |
| 42 | Charts | Medium | SC-2607, all sheets<br>RFC comment of 14 July 16:10 | "Charts match the design notes of 6 July" | The charts were checked against the design notes, not against the programs, script and schedule. That is how the faults above passed. | The set cannot be used as a control. | Check each sheet against the program listing and schedule export, and name the version of each on the sheet. Sheet 7 is accurate on what the old programs rely on and was useful here. | Second-person check signed for every sheet. | B. Taylor | Fri 31 Jul (redraft) |
| 43 | Charts | Low | SC-2607 sheet 1 | GL710; PAYMENT arrows; "Checks 1,233"; footnote | Agrees with the current schedule, with small errors: GL710 reads GROSS and only reads PAYMENT; 1,233 is one week's count; PAY420 starts at 19:30, not when edits close at 19:00. | None now. After 18 July, PAY610 v3 and the old bank service are out of date. | Correct, and reissue as "as it runs from 21 July 2026". | Compare with the chart for 21 July and the schedule export of 19 July. | B. Taylor | Fri 31 Jul (redraft) |
| 44 | Charts | Low | SC-2607 sheet 3 | "Header correct? No: Exit 12 at end"; "Reject file" | Agrees with the program on the main path. After a bad header the program goes on to the next file (line 107); the chart ends. After a reject it reads the next row (line 71); the chart has no line out. | None. v5 is not going in. | Draw both return lines. Add the no-file alert when it exists. | Trace both cases on the chart against T04 and T05. | B. Taylor | Fri 31 Jul (redraft) |

**Sheet: Run sheet**

| Run sheet: Release 26.07, bank connection only |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Saturday 18 July 2026, 21:45, to the end of Tuesday night's batch, Wednesday 22 July, 06:30. All times New York. Pay run 2629, week ending Saturday 18 July, pay date Friday 24 July. |   |   |   |   |   |   |   |   |   |
| What goes in: PAY610 v4, seven schema statements (S1-S7) and three job settings (J1-J3). What stays as it is: PAY310 v4, PAY420 v8, PAY450 v6, PAY500 v11, PAY640 v7, GL710 v4, DBBKUP and TRS120 v2. PAY900, PAY310 v5 and PAY420 v9 are not deployed. Do not load the sheet "Schedule - 26.07". |   |   |   |   |   |   |   |   |   |
| ONE RULE FOR PAY610: once a file may have reached the bank, nobody sends another until File Operations (212-555-0148, 24 hours) says it does not hold the first. A second file is a second payday. |   |   |   |   |   |   |   |   |   |
| GATES: all closed before 22:00 Saturday |   |   |   |   |   |   |   |   |   |
| Gate |   | Close by |   | What must be true | Owner | Evidence |   | If it is not closed | Done / time |
| G1 |   | Sat 12:00 |   | S1-S7 rehearsed on a copy of the production schema. PAY420 v8, PAY450, PAY500, PAY610 v3 and v4, PAY640 and GL710 all run on it. | E. McDonald, A. Rahman | Script output with no errors; checks C1-C4; job logs. Late-answer statement (block R) tried once. Reverse script (block X) tried once. |   | Nothing goes in. Plan N, first case. |   |
| G2 |   | Sat 12:00 |   | PAY610 v4 itself has signed on to KCB Connect, uploaded a test file, renamed it and read the answer. Bank told first that it is a test. Settings as J1. Host key compared with the bank's. | E. King, J. Chavez | PAY610 log with "acknowledgement: ACCEPTED" and exit 0; ACH\_FILE row ACKED in QA. |   | Plan N, second case. |   |
| G3 |   | Sat 12:00 |   | PAY640 v7 and TRS120 v2 can sign on to KCB Connect with the new key, and write to /inbound/issue and read from /outbound/bai2. | E. King, J. Chavez | Job logs from QA. |   | Leave J2 or J3 out for the job that failed. It stays on the old service, which works until Mon 27 July 17:00. E. King brings a break-fix to W. Reed by Thu 23 July. Correct the wall chart by hand for that job. |   |
| G4 |   | Fri 17:00 |   | TimeGate confirms in writing that the nightly New York-time file continues until we give notice. | E. King, G. Hall | E-mail. |   | A. Whitfield calls TimeGate. Pay cannot run safely on a changed feed. |   |
| G5 |   | Fri 17:00 |   | Bank confirms: key registered; a file received by 23:00 Wed 22 July pays Fri 24 July, even if held overnight; entry description PAYROLL; .tmp names left alone. Ask also how late on Wed 22 July the old service would take a file. | J. Chavez | E-mail from the Implementation Desk. |   | A. Whitfield decides with J. Chavez. Without the key or the cut-off: plan N, second case. |   |
| G6 |   | Fri 17:00 |   | J. Chavez and G. Hall have both signed on to the KCB Business portal, and can be reached on Wed 22 July. | J. Chavez, G. Hall | Both confirm by e-mail. |   | Name another authorized user with the bank before Tuesday. |   |
| PLAN N, first case (G1 open): nothing goes in. Tuesday 21 July runs exactly as 14 July did, with PAY610 v3 on the old service. S1-S7, PAY610 v4 and J1-J3 then need a break-fix approved by W. Reed before Monday 27 July, 17:00.<br>PLAN N, second case (G1 closed, G2 or G5 open): run S1-S7 on Saturday, … |   |   |   |   |   |   |   |   |   |
| STEPS |   |   |   |   |   |   |   |   |   |
| Saturday 18 July, night |   |   |   |   |   |   |   |   |   |
| Step | Day | Start | End | What to do | Owner | Exact statement, setting or command | Check | If it fails | Done / time |
| 1 | Sat 18 Jul | 21:45 | 22:00 | Roll call. Read the gates aloud. Go or no-go. | A. Whitfield |   | G1, G2, G4, G5 and G6 closed. G3 closed, or J2/J3 left out and marked so here. | Plan N, first or second case. |   |
| 2 | Sat 18 Jul | 22:00 | 23:10 | Full backup of PAYPROD. | E. McDonald | Standard full backup (70 min) | Backup ended without error and is listed in the catalog. Note its time. | Repeat once, and hold PAY310N until it ends. No good backup by 00:20: stop. Nothing has changed. |   |
| 3 | Sat 18 Jul | 23:10 | 23:20 | Keep what is there now: copy PAY610 v3 aside, export the schedule, take the before-counts. | E. King, E. McDonald | Copy /apps/pay/prod/PAY610.py to the library as v3<br>Export the schedule<br>Run C0 | Copy opens and reads "v3". Export matches the one of 13 July. C0 written down. | Do not go on until all three exist. |   |
| 4 | Sat 18 Jul | 23:20 | 23:30 | Run the bank schema statements. | E. McDonald | As PAY\_DDL:<br>psql -v ON\_ERROR\_STOP=1 -f schema\_26.07\_bank.sql<br>The file holds block S exactly, BEGIN to COMMIT. | Last line is COMMIT. About 1 minute. | Any error rolls the whole script back by itself. Correct a typing error and run once more. Otherwise stop; nothing has changed. |   |
| 5 | Sat 18 Jul | 23:30 | 23:50 | Check the schema. PAY310N runs at 23:30 as usual; it does not touch these tables, so do not hold it. | E. McDonald | Run C1, C2, C3, C4 | As stated in block C. PAY310N ends 0 at about 23:50. | C1-C4 wrong: go to block X, then stop. |   |
| 6 | Sat 18 Jul | 23:50 | 00:05 | Deploy PAY610 v4 only. Type J1, J2 and J3 into the production schedule by hand. | E. King | Copy /apps/pay/stage/26.07/PAY610.py to /apps/pay/prod/PAY610.py<br>Block J | Prod copy is identical to stage. Other programs have their old dates. | Put v3 back. |   |
| 7 | Sun 19 Jul | 00:05 | 00:15 | Second person reads J1-J3 from the scheduler screen, letter by letter. Export and compare. | A. Rahman | Compare the new export with step 3 | Only PAY610, PAY640 and TRS120 differ. PAY610 shows Auto rerun 0, --ack-wait 10800, --entry-desc PAYROLL. | Correct and read again. |   |
| 8 | Sun 19 Jul | 00:15 | 00:50 | Smoke test: payroll menu, one dummy run, then PAY610 v4 against last week's run. Last, sign on to the bank from the production server. | E. King, A. Rahman | PAY610 with the J1 settings, but --run-id 2628 --no-send<br>sftp -i /secure/kcb\_connect.key CFSPAY@connect.kcbankny.com<br>ls /inbound/ach<br>ls /inbound/issue<br>ls /outbound/ack<br>ls /outbound/bai2 | Menu and dummy run as usual; the dummy run must not send. PAY610 ends with exit 8, "no direct deposits ready" (run 2628 is already sent). All four directories list, as the batch user. | Look for the cause until 02:15, not later. |   |
| STOP | Sun 19 Jul | 02:15 |   | LAST TIME TO DECIDE (planned for 00:50). Go, or back out. | A. Whitfield | Go: step 9<br>No-go: block B, part 1 (30 min) | All of steps 2-8 initialed. | If the database itself is damaged: full restore, 185 min. It must start by 02:45 to end by 06:00. Hold DBBKUP. |   |
| 9 | Sun 19 Jul | 00:50 | 02:15 | Close the window. Tell W. Reed, J. Chavez, G. Hall and the operators. | A. Whitfield |   | Message sent. |   |   |
| 10 | Sun 19 Jul | 04:30 | 05:40 | Normal daily backup. | Operator | DBBKUP, no change | Ends 0. | Page DBA. |   |
| Sunday night to Tuesday afternoon |   |   |   |   |   |   |   |   |   |
| Step | Day | Start | End | What to do | Owner | Exact statement, setting or command | Check | If it fails | Done / time |
| 11 | Sun 19 Jul | 23:30 | 23:50 | Nightly punch load, unchanged. Same on Monday night. | Operator | PAY310N, PAY310 v4, no change | Ends 0. Count in line with the same night last week. | Page on-call programmer. |   |
| 12 | Mon 20 Jul | 06:30 | 07:30 | First balance file from KCB Connect. | J. Chavez | TRS120 with J3 | Exit 0. Balances agree with the portal by 07:30. | After the last automatic rerun (about 07:15): put the old TRS120 setting back (block B, part 2) and run it. Then look again at step 14. |   |
| 13 | Tue 21 Jul | 06:30 | 06:35 | Second balance file. | J. Chavez | TRS120 with J3 | As step 12. | As step 12. |   |
| 14 | Tue 21 Jul | 16:00 | 16:30 | Readiness for tonight. Go or no-go for KCB Connect. | A. Whitfield | Export the schedule and compare with step 7<br>sftp sign-on as in step 8 | J1 and J2 unchanged. Sign-on works. E. King on site or on line 23:00 to 04:00. J. Chavez reachable overnight. Portal users ready for Wednesday. | No-go: block B, part 1, done by 19:00. Tonight runs on PAY610 v3 and the old service. |   |
| Tuesday 21 July, batch night (times from 19:30 on are last week's and the recent averages; only the limits are fixed) |   |   |   |   |   |   |   |   |   |
| Step | Day | Start | End | What to do | Owner | Exact statement, setting or command | Check | If it fails | Done / time |
| 15 | Tue 21 Jul | 19:00 | 19:30 | Payroll closes edits. | G. Hall | PAYEDIT-CLOSE | &amp;RUN = 2629, &amp;WE = 2026-07-18, &amp;PD = 2026-07-24. | Do not release PAY420 until all three are right. |   |
| 16 | Tue 21 Jul | 19:30 | 23:16 | Gross pay, one stream, as today. | Operator | PAY420 v8, no change: --week-ending &amp;WE --run-id &amp;RUN | Exit 0. "employees to calculate" near 14,180. | Page E. King. Rerun from the top is safe. |   |
| 17 | Tue 21 Jul | 23:16 | 00:08 | Deductions, then net pay. | Operator | PAY450 (33 min), PAY500 (19 min), no change | Both exit 0. | As today: one automatic rerun, then page. |   |
| 18 | Tue 21 Jul | 23:20 |   | Has PAY420 ended? If not, hold PAY310N. Release it when PAY420 ends 0. | Operator | Hold or release PAY310N | PAY310N does not start while PAY420 is running. | If PAY310N did start first: tell G. Hall. Late punches in that file need a check by hand. |   |
| 19 | Wed 22 Jul | 00:08 | 00:15 | Direct deposit file is built and sent, once. | Operator | PAY610 v4 with J1 | Log shows "built CFS\_PPD\_20260722\_A.ach" and "uploaded". The job then waits, up to 3 hours. That is normal. | Exit 20 or 12, now or later: DO NOT RERUN. Page E. King, call the bank. Block B, part 3 or 4. |   |
| 20 | Wed 22 Jul | 00:15 | 00:30 | Check the file while the bank is holding it. | E. King | Run C5 and C6 | One file for run 2629. Count and total equal the DD payments. Total near last week's. | Wrong file: J. Chavez calls File Operations before 01:45 and has it deleted before it is edited. |   |
| 21 | Wed 22 Jul | 01:45 | 02:15 | Bank edits the held file and answers. | Bank | Looks for CFS\_PPD\_20260722\_A.ach.ack every 15 seconds | PAY610 log: "acknowledgement: ACCEPTED ...", "payments marked sent", exit 0. Run C7. | See the next steps. |   |
| 22 | Wed 22 Jul | 02:15 | 02:41 | Checks and issue file. | Operator | PAY640 v7 with J2 | Exit 0. File is in /inbound/issue: look, because exit 8 after a rerun does not prove it went. Count of checks = CK payments (C7). | Issue file not sent: do not let the courier take the checks. J. Chavez uploads it at the portal and G. Hall approves it, before 06:00. |   |
| 23 | Wed 22 Jul | 02:15 | 02:55 | Ledger journal. | Operator | GL710 v4, no change | Exit 0, journal balanced. | One automatic rerun, then page. Must be off by 04:30. |   |
| 24 | Wed 22 Jul | 02:30 |   | No answer yet? Call the bank. Do not stop or rerun PAY610. | Operator, then J. Chavez | 212-555-0148. Client 1132904417. Give the file name and the time sent. | Write down who answered, the time, and "received", "accepted", "rejected" or "not held". | Received or still editing: keep waiting. Not held: block B, part 3. Rejected: block B, part 4. |   |
| STOP | Wed 22 Jul | 03:40 |   | STOP POINT. If PAY610 has not ended 0: stop waiting. Cancel it if it is still running. Start PAY640 by hand; checks do not depend on the direct deposit file. Hold GL710 until payments are marked; run it after the backup. | Operator, on A. Whitfield's word | Force-start PAY640. Hold GL710. Nothing sent to the bank again tonight. | PAY640 off by about 04:10. | Friday is still safe: the cut-off for the file is 23:00 Wednesday. Block B, parts 3 to 5. |   |
| 25 | Wed 22 Jul | 04:30 | 05:40 | Backup. GL710, PAY640 and PAY610 must be off. | Operator | DBBKUP, no change | Ends 0. | Page DBA. |   |
| 26 | Wed 22 Jul | 06:00 | 06:30 | Courier collects checks. Balance file at 06:30. | Operator, J. Chavez | TRS120 with J3 | Bank has the issue file before the checks leave. | Hold the courier until it has. |   |
| 27 | Wed 22 Jul | 09:00 | 09:30 | Close. Agree the bank's total with ours. Report to W. Reed. Payroll works LATE\_PUNCH as usual. | A. Whitfield, J. Chavez, G. Hall | C5 against the portal | One file, one amount. Old settings kept ready until Mon 27 July 17:00; after that there is no way back to the old service. | Any doubt: settle it before 17:00, with the 23:00 cut-off in mind. |   |
| BLOCK S. Schema statements. These and no others, in this order. Left out: B1, B2, B3, B4, B5, B6, C1, C2. |   |   |   |   |   |   |   |   |   |
| No. | In the script |   |   | Statement |   |   |   | Note |   |
|   |   |   |   | BEGIN; |   |   |   | Start of the transaction |   |
| S1 | A1 |   |   | CREATE TABLE ach\_file (<br>ach\_file\_id  bigserial PRIMARY KEY,<br>run\_id       integer NOT NULL,<br>file\_date    date NOT NULL,<br>modifier     char(1) NOT NULL,<br>file\_name    varchar(60) NOT NULL,<br>entry\_count  integer NOT NULL,<br>entry\_hash   char(10) NOT NULL,<br>credit\_total numeric(14,2) … |   |   |   | New table. Nothing reads it but PAY610 v4. |   |
| S2 | A2 |   |   | ALTER TABLE payment<br>ADD COLUMN ach\_file\_id bigint REFERENCES ach\_file,<br>ADD COLUMN trace\_no    char(15); |   |   |   | Adds two empty columns. PAY500, PAY610 v3, PAY640 and GL710 name their columns, so they are not affected (SC-2607 sheet 7). |   |
| S3 | A3 |   |   | CREATE INDEX ix\_payment\_ready ON payment (run\_id, method) WHERE status = 'R'; |   |   |   | Small index |   |
| S4 | C3 |   |   | CREATE VIEW v\_ach\_ready AS<br>SELECT p.pay\_id, p.run\_id, p.emp\_id,<br>e.last\_name \|\| ' ' \|\| e.first\_name AS emp\_name,<br>b.rtn, b.acct, b.acct\_type, p.net\_amt, p.pay\_date<br>FROM payment  p<br>JOIN employee e ON e.emp\_id = p.emp\_id<br>JOIN emp\_bank b ON b.emp\_id = p.emp\_id<br>WHERE p.method = … |   |   |   | View read by PAY610 v4 |   |
| S5 | D1, first line |   |   | GRANT SELECT, INSERT, UPDATE ON ach\_file TO paybatch; |   |   |   |   |   |
| S6 | D1, second line |   |   | GRANT USAGE ON SEQUENCE ach\_file\_ach\_file\_id\_seq TO paybatch; |   |   |   |   |   |
| S7 | D2, shortened |   |   | GRANT SELECT ON v\_ach\_ready TO paybatch; |   |   |   | NOT as submitted. The original also names v\_punch\_stream, which is not being created, and would fail. |   |
|   |   |   |   | COMMIT; |   |   |   | End |   |

… (27 more rows in the original file)
