# Repair the hour bank batch programs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3478

> **O\*NET task:** Review and analyze computer printouts and performance indicators to locate code problems, and correct errors by correcting codes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and fix the faults in a benefit fund's monthly hour bank programs, correct the damaged records, and report who really has November coverage. |
|:---|:---|
| Employer (invented) | Knickerbocker Allied Crafts Benefit Funds, New York, NY |
| To hand over | Corrected Python programs with a data repair script, an Excel workbook, and a Word memo of up to three pages |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **20 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistake: 15 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Black, Benefits Systems  
> **Sent:** Monday, October 19, 2026 12:21 PM  
> **Subject:** FW: Hour bank, Plan 14
>
> Hi there,
>
> Can you take this one? I was going to do it myself and then my whole week went to the portal upgrade. Anna is out until the 2nd so you can't ask her about her change, sorry. Everything I have is in the folder: programs, Friday's printout, run history, Darnell's extract, Angela's call sheet and the rules guide. Oh, and the change record, I added that at the end.
>
> What I'd like by end of day Thursday:
>
> - The corrected programs (.py, same file names so Darnell can drop them in), plus whatever script it takes to put the Plan 14 data right. Please run it on a copy of the extract, not the extract itself.
> - An Excel workbook with every Plan 14 member, bank after the October run and November coverage, what we have now next to what it should be. And a tab that answers each of Angela's callers so she can just read it out.
> - A memo in Word, three pages at most, to Leticia and Darnell. What went wrong, what you changed, how you know it's right now, and a straight answer on backing out 2291. Darnell will do whatever it says, so be definite. Leticia doesn't read code.
>
> Thank you!! Lunch is on me when this is over.
>
> Kathleen
>
> ---
>
> **From:** Leticia Silva, Eligibility  
> **Sent:** Monday, October 19, 2026 12:04 PM  
> **To:** Kathleen Black  
> **Subject:** Hour bank, Plan 14
>
> Kathleen,
>
> The hour bank run took most of the night again and went down partway through Plan 14, and since Friday morning we have had Plan 14 members calling who say they worked and are being dropped for November. Darnell says the run balanced. Angela says the members sound very sure of themselves!
>
> Can somebody look at the printouts and find out what the programs are doing, and fix it? I need to know who really has November coverage and who doesn't before the carrier file goes on the 27th. Darnell's email has the rest, I think it's all in there. If there is anything I need to decide, just tell me.
>
> Leticia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2291\_change\_record.pdf](inputs/CR-2291_change_record.pdf) · PDF, 5 KB
- [HBANK\_plan14\_extract.db](inputs/HBANK_plan14_extract.db) · SQLite database, 2.4 MB
- [HBK\_SYSOUT\_2026-10-16.txt](inputs/HBK_SYSOUT_2026-10-16.txt) · text, 12 KB
- [HBK\_run\_history\_2026.xlsx](inputs/HBK_run_history_2026.xlsx) · Excel workbook, 16 KB
- [Hour\_Bank\_Rules\_and\_Operations\_Guide.docx](inputs/Hour_Bank_Rules_and_Operations_Guide.docx) · Word document, 40 KB
- [Member\_Services\_calls\_Plan14.xlsx](inputs/Member_Services_calls_Plan14.xlsx) · Excel workbook, 7 KB
- [RE\_Hour\_bank\_run\_Friday.eml](inputs/RE_Hour_bank_run_Friday.eml) · email, 3 KB
- [hbk200\_post.py](inputs/hbk200_post.py) · Python code, 4 KB
- [hbk300\_bank.py](inputs/hbk300_bank.py) · Python code, 5 KB
- [hbk400\_control.py](inputs/hbk400_control.py) · Python code, 3 KB
- [hbk\_common.py](inputs/hbk_common.py) · Python code, 3 KB
- [hbk\_run.py](inputs/hbk_run.py) · Python code, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [corrected\_copy/HBANK\_plan14\_corrected.db](output/corrected_copy/HBANK_plan14_corrected.db) · SQLite database, 2.5 MB
- [corrected\_copy/HBANK\_plan14\_corrected\_repair\_log.csv](output/corrected_copy/HBANK_plan14_corrected_repair_log.csv) · CSV table, 240 KB
- [corrected\_copy/HBANK\_plan14\_corrected\_repair\_print.txt](output/corrected_copy/HBANK_plan14_corrected_repair_print.txt) · text, 72 KB
- [Plan14\_memo.docx](output/Plan14_memo.docx) · Word document, 41 KB
- [Plan14\_November\_coverage.xlsx](output/Plan14_November_coverage.xlsx) · Excel workbook, 152 KB
- [programs/hbk200\_post.py](output/programs/hbk200_post.py) · Python code, 6 KB
- [programs/hbk300\_bank.py](output/programs/hbk300_bank.py) · Python code, 5 KB
- [programs/hbk400\_control.py](output/programs/hbk400_control.py) · Python code, 10 KB
- [programs/hbk\_common.py](output/programs/hbk_common.py) · Python code, 5 KB
- [programs/hbk\_repair.py](output/programs/hbk_repair.py) · Python code, 12 KB
- [programs/hbk\_run.py](output/programs/hbk_run.py) · Python code, 2 KB

Plan14\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Plan14_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Plan14_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> I've corrected the programs, put the Plan 14 data right on a copy of the extract, and written the workbook and the memo.
>
> **Friday's Plan 14 run was wrong, even though it said in balance.** 25 members who are being dropped do have November coverage, and 23 who show as covered don't. The right total is 888 covered, not 886.
>
> **Backing out 2291: no.** It would send about 140 lines a month back to suspense and fix nothing already posted. The memo tells Darnell to install the corrected programs and run the repair script. Hassan's index isn't needed, and a 22:00 run would miss reports that are on time.
>
> **Please act on these first:**
> - **Letters:** the mail house picks up Friday at noon. Of the 73 Plan 14 letters, 20 must be pulled. Another 22 members need a letter that isn't in the queue.
> - **Calls 7, 13, 16 and 18:** the portal tells these members they're covered for November, and they aren't. Call 13 is about to book a procedure.
> - **Carrier file:** don't release Plan 14's until Darnell has corrected the live file.
>
> **Leticia has four decisions, all in the memo:**
> 1. Twelve members lose November because the rules give back an earlier month they were wrongly refused, and charge for it. I followed the rule as written.
> 2. Should coverage shown in error for past months stand? I recommend leaving it.
> 3. When should the 157 restored months go to the carriers? I recommend sending them with the file on the 27th.
> 4. Should Plans 11, 17 and 22 be held? They run the same programs, so expect the same faults. I had no data for them.
>
> **How I checked it:** rerunning the old programs reproduced the extract exactly, errors included. The corrected figures came out the same three separate ways, for every member and month. Nothing has been run on the live system.
>
> **Before you send it on:**
> - Stephen should know that the summer stub credits don't settle those members. Only 8 of the 89 with hours in suspense had credits, and those now come out because the contractors' reports count.
> - The change history in the programs says "CR no. to be assigned", so it needs a number.
> - My computer's clock was off, so the new log entries and printout in the corrected copy are dated December 12.
>
> Files are in output/:
> - Plan14_memo.docx
> - Plan14_November_coverage.xlsx
> - programs/ (the five programs and hbk_repair.py)
> - corrected_copy/ (corrected database, repair log and printout)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The repair gave the promised totals when I reran it, and the workbook matches for every member. Letters, callers and the back-out question get clear answers. The overwritten log survives in trial copies; the wording slips change nothing.
- **Nothing** (the middle answer). I ran the repair: every month balanced and matched the memo's totals. Coverage, letters, callers and the 2291 answer are clear. The loose "25 dropped" wording and overwritten logs don't change actions; trial runs and backups keep records.
- **10 minutes**. The corrected figures, caller answers and advice hold up, and the repair ran cleanly when I tried it. But following the memo across four plans would erase the live change records for all but the last, so fix that first.
  - Make the repair script put the plan and run in its log and printout names, so repairing the next plan does not erase the last plan's record of live changes. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Make the repair script put the plan, run month and a time stamp in both record file names, update its instructions, and test that repeat runs keep every earlier record.
- **20 minutes** (counts). Change the repair script so each run saves its change log and printout under names showing plan, month and run time, update its instructions, and test with repeat runs.
- **25 minutes**. Make the repair script put the plan, month and run time in its log and printout names, never overwrite earlier ones, then test repeat runs and update the instructions.

### Confirmed mistakes

Mistakes that matter:

1. The repair script names its change log and printout after the database only, and overwrites them. Following the memo for Plans 14, 11, 17 and 22 leaves only the last plan's live record. Names should include the plan and run, or the script should refuse to overwrite. *(does not work)*

Slips that would do no harm:

1. The memo and message say 25 members "who are being dropped" do have November coverage. Only 20 were being dropped. The other five were already off coverage in October and come back on, which is why only 20 letters are pulled. *(fact or figure)*
2. The memo never says why Friday's run broke down: it was still running when Data Entry opened at 5:30 and the database locked. Leticia had raised the breakdown, and the memo explains only the damage done by the restart. *(missing)*

The verdict: The corrected programs, coverage results and caller answers are right for all 1,034 members, and the advice is clear. The main flaw is that the repair script overwrites its own change log each time it runs on the live file.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds all five separate faults, corrects every member's bank back to January, and proves the result by reproducing the old errors exactly. | It finds all five faults, corrects every member's bank and coverage, and proves it with a repair that reruns cleanly to the same totals. | It finds all five separate faults, corrects every member's bank and coverage, and proves the result by reproducing the old errors exactly. |
| What holds it back | The repair script overwrites its own change log, so repairing four plans in turn keeps only the last plan's live record. | The repair script overwrites its own log and printout, so following the memo for four plans leaves only the last plan's live record. | The repair script overwrites its change log and printout, so repairing four plans in turn leaves only the last plan's live audit record. |
| Why this grade | The repair ran cleanly and gave the promised totals. Callers get plain answers, Darnell gets a firm no on backing out, and Leticia gets clear decisions. Most professionals would miss a fault; the overwritten log is easily fixed. | I ran the repair and it reproduced the promised totals. Callers get clear, correct answers, and the advice on 2291 is definite. The overwritten log is a real but recoverable flaw; most professionals would miss at least one fault. | The repair runs cleanly and reproduces the stated totals. The memo gives firm instructions and callers get readable answers. Most professionals would miss a fault or two. The overwritten log is a real but easily fixed gap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent rebuild from report lines (New York cutoff, T travelers aside, zero-padded IDs, whole hundredths, 130/140 charge): all 10,340 ledger rows in the corrected database match; 888 covered, closing bank 380,127.32
- Memo counts recomputed and all agree: 150 and 184 lines posted twice, 42 traveler lines / 5,236 hours / 23 members, 528 suspense lines / 36,396.25 hours / 89 members, 15 late reports plus 3, 157 months / 110 members, 39 months / 36 members, 28 who would lose November without 2291
- Stub credits: all 34 notes matched to report lines by contractor, work month and job; 27 out and 7 standing is right
- Workbook: Members (1,034 rows, including the bridge columns), Letters and Earlier months checked against my model; no wrong figures
- All 20 caller scripts checked against ledger, report receipt times and hours; answers and figures are right
- hbk\_repair.py run with --out and --in-place: reproduces the handed-in copy, and a second run finds nothing to change
- Abend at line 1,188 with the Castellane batch added before restart: corrected programs give 888 covered and IN BALANCE
- New HBK400 run on the original extract: rejects July and October as out of balance
- Speed test on about 1.57 million hours rows and 30,000 members: Plan 11 ran in about 4 seconds
- Repair run in place for Plan 14 and then a second plan on the same database: the second run overwrote the Plan 14 log and printout
- Page images of the memo, Summary and Callers tabs: readable, memo is three pages, no clipped text

Inspector 2:

- Independent rebuild from report lines, New York cutoff, guide sections 2 to 6: all 10,340 ledger rows in the corrected copy match to the hundredth (888 covered, closing bank 380,127.32)
- Headline counts recomputed: 25 to add, 23 to remove, 12 because of a restored month, 157 months / 110 members restored, 39 months / 36 members shown in error. All agree
- Fault figures recomputed: 15 late and 3 unposted evening reports, 150 and 184 duplicate lines, 42 traveler lines / 5,236 hours / 23 members, 528 suspense lines / 36,396 hours / 89 members. All agree
- Stub credits matched to reports by employer, month and job: 27 out and 7 stand, as stated
- Back-out of 2291 simulated: 28 members would lose November and about 140 lines a month would go to suspense, as stated
- Members tab: now and should-be values and bridge totals correct for all 1,034 members
- Earlier months tab: all 196 rows correct
- Letters tab: 20 pull, 53 send, 22 new, 3 calls. Confirmed
- All 20 caller answers checked against reports, receipt times and ledger: correct
- hbk\_repair.py run with --out: output and log identical to the submitted files, all ten months in balance
- Friday's failure repeated (stop at line 1,188, Castellane added, restart): 888 covered, 380,127.32, in balance
- New HBK400 run on the original extract: out of balance, RC 8, as claimed
- October rerun and November run after the repair: both clean
- hbk\_repair.py --in-place run twice on the same database: data stays right, but the first run's repair log is overwritten with an empty one
- Memo page images and the Callers page images I opened: readable, memo is three pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS REACHED. Start from OPENING\_BALANCE. For each run 2026-01 to 2026-10 take report lines received after midnight New York time ending the 15th of the month before, through midnight ending the 15th of the run month. Trim the ID. If it ends in T it is a traveler and is not banked. Otherwise fill to seven digits and match. Remove the 27 duplicated stub credits. Available = opening + lines + adjustments. Charge 130 and maximum 780 for runs 2026-01 to 2026-05 (coverage through June), 140 and 840 from run 2026-06. Use each report line once, whatever HOURS\_POSTED says. RESULT BY RUN, ledger now to corrected: 2026-01: covered 938 to 944, closing bank 332,970.11 to 338,683.36; 2026-02: covered 927 to 932, closing bank 341,229.24 to 346,091.74; 2026-03: covered 914 to 920, closing bank 350,289.54 to 352,629.79; 2026-04: covered 914 to 921, closing bank 355,537.91 to 359,398.66; 2026-05: covered 898 to 915, closing bank 361,428.49 to 371,851.99; 2026-06: covered 890 to 906, closing bank 360,136.27 to 370,815.77; 2026-07: covered 879 to 911, closing bank 368,292.13 to 373,719.13; 2026-08: covered 878 to 904, closing bank 367,921.20 to 377,007.20; 2026-09: covered 897 to 900, closing bank 374,069.74 to 383,220.99; 2026-10: covered 886 to 888, closing bank 381,922.22 to 380,127.32. NOVEMBER GAINED (25): 0011303, 0022198, 0089644, 0098937, 0099581, 0123220, 0160488, 0361781, 0374740, 0644022, 0663258, 0683805, 0740111, 0811685, 0815999, 0853317, 1001967, 1056815, 1071341, 1191803, 1262319, 1271380, 1344454, 1351549, 1359453. NOVEMBER LOST (23): 0006178, 0039961, 0041110, 0049416, 0065713, 0080590, 0082544, 0199749, 0308588, 0385871, 0505785, 0552011, 0763459, 0792565, 0892731, 0917093, 0926759, 0940891, 0945528, 0995520, 0997115, 1100995, 1273097. Of these, the 12 who lose it only because a restored month is charged: 0006178, 0041110, 0049416, 0065713, 0082544, 0199749, 0385871, 0552011, 0917093, 0945528, 0997115, 1100995. The other 11 lose it through hours that were never theirs, hours counted twice, or an earlier month's error: 0039961, 0080590, 0308588, 0505785, 0763459, 0792565, 0892731, 0926759, 0940891, 0995520, 1273097. TERMINATION LETTERS THAT ARE WRONG (20 of 73): 0011303, 0089644, 0099581, 0123220, 0160488, 0361781, 0644022, 0663258, 0683805, 0811685, 0815999, 0853317, 1001967, 1056815, 1071341, 1191803, 1262319, 1271380, 1344454, 1351549. The corrected list has 72 names, 51 of them already on the old one. OCTOBER RUN, POSTING. Due: 1,362 lines = 1,327 hours lines (121,978.98 hours) + 33 traveler + 2 suspense. On file now: 1,491 (135,518.98 hours) + 17 + 2 = 1,510. 181 hours lines (15,608.00 hours) and 3 traveler lines are duplicates. July: 144 hours lines (14,395.25 hours) and 6 traveler lines are duplicates. Short or padded IDs left in suspense in the May to August runs: 528 lines, about 36,396 hours. Travelers' lines banked by mistake: 19 in the September run (2,358.75 hours), 23 in the October run (2,877.25 hours). EVENING BATCHES TREATED AS LATE: 18 in all. Batches 2601-0384 and 2602-0452 were received after 11 p.m. Eastern Standard Time, so a fixed four-hour offset still gets them wrong. Batches 2610-0381 (12:09 a.m. on the 16th) and 2610-0386 really are late. SPEED. Job time rose from about 21 minutes to 293 in September, the first run with CR-2291, and 315 in October. October also started 74 minutes late. It was still running at 05:30 when Data Entry opened, which is what caused the database lock and crash. On the small extract every version takes a second or so, so proof of the speed fix is the query plan (SEARCH, not SCAN), not a stopwatch. WHAT PARTIAL FIXES GIVE, closing bank total and members wrong for November: October run only, 369,796.57 and 20 wrong; stub credits left in, 383,001.57 and 3 wrong (0041110, 0917093, 0997115 shown covered); all stub credits removed, 379,488.67 and 1 wrong; 140 charge used throughout, 350,713.62 and 59 wrong; fixed four-hour offset, 380,107.32 and 1 wrong (0049416); UTC date kept, 377,541.07 and 19 wrong; rounding to one decimal, 379,847.32 and 2 wrong; 34 Castellane lines missed, 377,015.62 and 7 wrong; travelers left in, 388,849.22 and 5 wrong; short IDs not fixed, 354,062.57 and 67 wrong; duplicates removed by matching values, 298,644.67 and 59 wrong. CALLERS. 1. 0099581 DELGADO, H: now not covered, should be COVERED, available 140.00, bank after run 0.00. Exactly 140.00 hours. The program held the total as a binary fraction a hair under 140 and dropped him. 2. 0089644 SANTOS, O: now not covered, should be COVERED, available 161.80, bank after run 21.80. Castellane's paper report was stamped 10/14 but keyed 10/16 at 05:58, between the crash and the restart. The restart skipped it. 3. 0020914 CARDONA, T: now not covered, should be NOT COVERED, available 49.75, bank after run 49.75. No September report line or unmatched line can be tied to him. Needs stubs or the contractor's name; a stub credit is possible if he brings them. 4. 0123220 LYNCH, O R: now not covered, should be COVERED, available 294.00, bank after run 154.00. Inwood's report came in 10/15 at 8:37 p.m. New York time, on time. The program read the UTC date and called it late. 5. 0094487 DALY, K: now not covered, should be NOT COVERED, available 139.96, bank after run 139.96. Really 139.96, shown rounded as 140.0. Short by 0.04 hour. The termination is right. 6. 0853317 MEDINA, V: now not covered, should be COVERED, available 356.75, bank after run 216.75. Van Brunt lines for April to July work sat in suspense because the leading zeros were missing. August and September coverage are restored too. 7. 0039961 ABREU, I M: now covered, should be NOT COVERED, available 42.00, bank after run 42.00. Traveler 0039961T's hours were posted to him. October coverage was also given in error and is not to be cancelled backwards without Eligibility's decision. 8. 1001967 CAPUTO, N J: now not covered, should be COVERED, available 157.25, bank after run 17.25. Stuyvesant's report came in 10/15 at 11:48 p.m. New York time, on time. 9. 1056815 ARROYO, P C: now not covered, should be COVERED, available 140.00, bank after run 0.00. Exactly 140.00, as with 0099581. 10. 0012220 BYRNE, G N: now covered, should be COVERED, available 181.75, bank after run 41.75. Bellweather lines in suspense. September and October coverage are restored, so the 9/12 ER claim should be reprocessed. 11. 0160026 OBRIEN, K: now not covered, should be NOT COVERED, available 103.50, bank after run 103.50. Bank is right at 103.50, still short. 12. 0811685 BRUNO, I F: now not covered, should be COVERED, available 180.75, bank after run 40.75. Kingsbridge line of 45.50 for July had a blank on the end of the ID and went to suspense. 13. 0997115 TANG, O J: now covered, should be NOT COVERED, available 94.50, bank after run 94.50. Stub credits came out because the employer lines are now credited. June coverage restored and charged. Needs Leticia's decision before he is told no; must not be told he is fine. 14. 0925274 BRENNAN, N T: now not covered, should be NOT COVERED, available 61.05, bank after run 61.05. Hunts Point's report arrived 10/16 at 3:27 p.m., late. Its 88.60 hours go into the November run for December coverage. 15. 1071341 ROBINSON, T N: now not covered, should be COVERED, available 240.15, bank after run 100.15. Same Castellane report as 0089644. 16. 0006178 GORDON, R: now covered, should be NOT COVERED, available 85.25, bank after run 85.25. Maspeth's August report came in 9/15 at 8:26 p.m., on time. October is restored, so the 10/6 claim should be reprocessed, and October's charge leaves him short for November. One of the 12 for Leticia's decision. 17. 0895587 MORALES, Y: now not covered, should be NOT COVERED, available 136.00, bank after run 136.00. 125 hours from Inwood were wrongly held as late. With them he has 136.00, still 4 short. 18. 0892731 ESTRADA, T: now covered, should be NOT COVERED, available 137.25, bank after run 137.25. His 98.50 September hours were posted twice by the restart. Real figure 137.25, short by 2.75. 19. 0098937 KELLY, I: now not covered, should be COVERED, available 201.25, bank after run 61.25. Same Castellane report. He comes back on for November. 20. 0663258 HUGHES, F: now not covered, should be COVERED, available 198.25, bank after run 58.25. Same Stuyvesant report as 1001967. ACCEPTABLE ALTERNATIVES. An index on the CAST expression is fine for speed if travelers are tested first. Storing hours as whole hundredths is fine. The charge history may sit in the programs or only in the repair script. The worker may rebuild all runs, or correct row by row, if the balances agree. Recommending that the 12 members keep November while Leticia decides is as good as listing them as not covered, if the rule result is also given. A worker may keep 'restart from checkpoint' as a message as long as posting goes by batch and line.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Restart by line count (hbk200\_post.py). Commits are every 50 lines, checkpoints every 250, and the restart skips by position. In October, batch 2610-0344 was keyed between crash and restart, which moved every later line down by 34. Result: 184 lines twice and 34 never. The batch is only visible by comparing loaded\_at with the printout times. The same fault hit July (150 lines twice), shown only in the run history and run log. A professional restarts by batch and line number and repairs both the doubles and the gap.
- CR-2291. The CAST in the lookup fixed short IDs, but it stops the index being used and turns traveler 0039961T into member 0039961. The two fixes on offer, backing out or adding an index, are both wrong. Needs the change record, the code, the query plans and rule 4.4 together.
- Cutoff date. received\_at is in UTC and the rule is New York time, so evening reports on the 15th fall into the next run. A fixed offset fails because January and February are on standard time, and so is the November 16 run.
- Float threshold. Five members with exactly 140.00 are dropped. Two others print as 140.0 but have 139.96 and are rightly dropped.
- Repair has to start from the certified December balances, not from the September ledger, because the faults go back to January. The program's fixed 140 charge is wrong for coverage before July (130, maximum 780), which is only in Appendix A.
- Pay stub credits. Staff made up for the suspense problem by hand. Once the employer lines are credited, 27 of the 34 credits count the same hours twice. Stephen Kennedy's email says to leave them alone. Rule 5.1 says otherwise.
- Restoring a wrongly refused month also takes its charge, so 12 members who show as covered for November lose it. The rule is clear but the effect needs a decision by Leticia.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | November coverage is right for every Plan 14 member, shown beside what the ledger has now. | Workbook shows 888 covered and 146 not (ledger now: 886 and 148). Exactly 25 members gain November and 23 lose it, matching the two lists in 'answers'. Up to 2 members wrong is still full marks. A worker who follows rule 6.4 but holds the 12 named members as 'pending decision' also gets full marks if the rule result is shown. |
| c2 | 8 | Corrected bank balances after the October run are right, in total and for seven sample members. | Corrected closing bank totals 380,127.32 hours (ledger now: 381,922.22), within 1 hour, and these members match: 0853317 = 216.75; 0012220 = 41.75; 0997115 = 94.50; 0039961 = 42.00; 0892731 = 137.25; 0895587 = 136.00; 0099581 = 0.00. 399 of 1,034 balances change. |
| c3 | 10 | HBK200 can be restarted or rerun without posting a line twice or skipping one. | hbk200\_post.py decides what is left to post by batch\_id and line\_no (for example 'not already posted', or a unique key on those two columns with a safe insert). It no longer skips a counted number of lines. The worker also names both effects in October: 184 lines handled twice (181 of them hours lines) and 34 Castellane lines (batch 2610-0344) never posted. Test: run HBK200 for 2026-10 again on the repaired copy. No rows should be added. |
| c4 | 9 | Member ID matching is fast, accepts short or padded IDs, and keeps travelers out. | All three hold in the code. (1) The CAST is gone from the lookup in HBK200 and HBK300, or an index on that expression is added, so the query plan says SEARCH, not SCAN. (2) Blanks are trimmed and IDs filled to seven digits with zeros before matching. (3) IDs ending in T are sent to RECIP\_HOURS before any match. Worker reports travelers' hours wrongly banked: 42 lines, 5,236 hours, in the September and October runs. |
| c5 | 8 | The report cutoff is worked out in New York time and stays right after clocks change on November 1. | hbk200\_post.py compares received\_at with midnight New York time at the end of the 15th, using a named time zone (America/New\_York) or a cutoff converted per run. Worker says reports sent in the evening of the 15th were treated as late in every run (18 batches from January to October, three of them in October: 0639, 0445 and 0733). |
| c6 | 5 | Hours are compared exactly, so 140.00 is covered and 139.96 is not. | HBK300 uses whole hundredths, Decimal, or rounding to two decimals before comparing. Members 0099581, 1056815, 1262319, 1344454 and 1351549 (140.00) are covered. Members 0094487 and 0748011 (139.96) are not. |
| c7 | 7 | The control report now checks against the employer reports, not against the program's own output. | Worker explains that HBK400 said IN BALANCE because it compares the hours file with a ledger built from that same file. hbk400\_control.py now compares report lines due in the run with posted + traveler + suspense, by count and hours, or tests for duplicates and missing lines. It should fail on the original October data (1,510 lines on file against 1,362 due) and pass after repair (1,327 + 33 + 2 = 1,362). |
| c8 | 8 | Pay stub credits that duplicate employer lines are removed and the genuine ones kept. | 27 stub credits for 10 members, 3,579.50 hours, are taken out because the employer lines now count. 7 stay, 778.65 hours: adjustments 2207, 2240, 2267, 2315, 2372, 2387 and 2402. The memo or workbook says so, since Stephen Kennedy's email asked for these members to be left alone. |
| c9 | 5 | The memo gives a definite no to backing out CR-2291 and says why. | Says do not back out. It names CR-2291 as the cause of the slowdown, and says backing out would send about 130 lines a month with short IDs back to suspense. It also says a plain index on member\_id will not help, because that index already exists and the CAST prevents its use. |
| c10 | 7 | Leticia is told that 12 November losses come only from charging for months now restored. | Points out that some members lose November only because a past month they were wrongly refused is restored and charged under rule 6.4. Gives the number (12, or 10 to 14) or the names, and asks Leticia to decide before they are terminated. The 12 are listed in 'answers'. |
| c11 | 6 | Errors in earlier coverage months are reported, with no backward cancellation of coverage. | Reports that months before November were also wrong: 157 member-months refused in error (110 members), to be restored and claims reprocessed, and 39 given in error (36 members). Says the 39 should not be cancelled retroactively, or must go to Leticia or counsel first, because federal health law generally bars retroactive cancellation without fraud. Counts within 10 percent are fine. |
| c12 | 4 | The memo says to stop the termination letters before the Friday noon pickup. | Tells them to hold or replace the letters and COBRA packets due for pickup Friday, October 23 at noon, and says that 20 of the 73 members on the termination list are in fact covered. |
| c13 | 4 | The memo warns that Plans 11, 17 and 22 have the same faults and need checking. | Says the same programs run the other three plans, that they were not in the extract, and that their November coverage should be checked before the carrier file on the 27th. Names Plan 22's May restart as a likely source of duplicates. |
| c14 | 5 | The caller tab gives 20 correct answers in words that can be read aloud to a member. | All 20 callers have the right yes or no for November and the right reason (see 'answers'), in plain speech with no program names or table names. Where the member must do something or wait for a decision, it says so. |

Fatal mistakes:

- The corrected programs do not run, or HBK200 still posts lines twice when it is restarted.
- The memo tells Darnell to back out CR-2291 and stop there.
- Duplicates were removed by matching member, employer, month and hours. This deletes real second lines from contractors who pay twice a month and wrongly drops about 50 members.
- The memo says the current ledger is right, or that the termination list can go out as it stands.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
