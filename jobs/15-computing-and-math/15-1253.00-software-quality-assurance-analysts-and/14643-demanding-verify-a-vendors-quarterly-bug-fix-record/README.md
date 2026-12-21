# Verify a vendor's quarterly bug-fix record

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14643

> **O\*NET task:** Monitor bug resolution efforts and track successes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a software vendor's claim about second-quarter bug fixes against the records, work out on-time rates and credit, and advise the client in a workbook and memo. |
|:---|:---|
| Employer (invented) | Ogeechee Test Works, Savannah, GA |
| To hand over | Excel workbook with a line per bug, and a Word memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 28) |
| Left for a person after the AI | **13 minutes**, so 99.2% of a person's time is saved (three judges: 5 minutes, 13 minutes, 13 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 45 minutes; GPT-6.1 Terra: 72 minutes |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Ramos, Live Oak Home Oxygen & Medical  
> **To:** Ogeechee Test Works  
> **Date:** Tuesday, July 7, 2026, 8:51 AM  
> **Subject:** Second quarter bug fixes, for Harold
>
> Good morning!
>
> Heather said you would be the one pulling this together, so thank you in advance. I am writing this between phone calls, forgive the jumping around.
>
> You know we have the support agreement with Juniper Fork for StopLine. Brandon sent his second quarter report last week and Harold (our treasurer) would like our own count to set beside it before he answers. He meets the owners on Tuesday the 14th, and I would like to have it by Friday so I can read it properly.
>
> What we need to know:
>
> - What was fixed in the quarter, what wasn't, and how much of it was on time, going by the agreement. Harold will want to see how you get from Brandon's number to yours.
> - What credit we are due, if any.
> - Whether I can send Brandon the wording he wants for the \$24,000. It's in his July 2 email.
> - Are they getting better? Harold asks me this every single time and I never have a good answer.
> - What I should chase first, and anything on our side or yours that needs doing.
>
> Oh, and Henry is certain the driver app is still crashing on the nursing home stops, so please look at that one too.
>
> Could you send two things: an Excel workbook with a line for each bug, so that I can look one up when Brandon calls and see what you decided and why, and a memo in Word, two pages at most, that I can hand to Harold as it is. He is sharp but he is not a computer person.
>
> I've sent Heather the agreement, Brandon's report and my emails with him. Billy pulled everything else on Monday. It should all be in the folder.
>
> It is 97 degrees here and the office air conditioning has picked this week to quit. Hope yours is working!
>
> Thanks so much,  
> Deborah
>
> Deborah Ramos  
> Operations Director  
> Live Oak Home Oxygen & Medical, Savannah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [JuniperFork\_Q2\_2026\_resolution\_report.pdf](inputs/JuniperFork_Q2_2026_resolution_report.pdf) · PDF, 39 KB
- [deploy\_log.csv](inputs/deploy_log.csv) · CSV table, 6 KB
- [driver\_phones.csv](inputs/driver_phones.csv) · CSV table, 1 KB
- [emails\_with\_brandon\_Q2.eml](inputs/emails_with_brandon_Q2.eml) · email, 4 KB
- [notes\_on\_the\_exports.txt](inputs/notes_on_the_exports.txt) · text, 1 KB
- [ogeechee\_retest\_log.xlsx](inputs/ogeechee_retest_log.xlsx) · Excel workbook, 23 KB
- [production\_errors.xlsx](inputs/production_errors.xlsx) · Excel workbook, 48 KB
- [stopline\_git\_log.txt](inputs/stopline_git_log.txt) · text, 63 KB
- [support\_agreement\_SMA-2025-0117.docx](inputs/support_agreement_SMA-2025-0117.docx) · Word document, 39 KB
- [tracker\_comments.csv](inputs/tracker_comments.csv) · CSV table, 12 KB
- [tracker\_history.csv](inputs/tracker_history.csv) · CSV table, 113 KB
- [tracker\_issues.csv](inputs/tracker_issues.csv) · CSV table, 53 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [StopLine Q2 2026 bug workbook.xlsx](output/StopLine%20Q2%202026%20bug%20workbook.xlsx) · Excel workbook, 70 KB
- [StopLine Q2 2026 memo for Harold.docx](output/StopLine%20Q2%202026%20memo%20for%20Harold.docx) · Word document, 40 KB

StopLine Q2 2026 memo for Harold.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="StopLine Q2 2026 memo for Harold.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="StopLine Q2 2026 memo for Harold.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah, the Excel workbook and the two-page memo for Harold are done. One thing shouldn't wait for Friday.
>
> **Please read today: oxygen flow on driver tickets (LOX-251).** Tickets may again be printing 2.5 liters as 2. The May 13 fix was left out of the May 19 update and every update since, according to Juniper Fork's own records. We haven't rerun it on the current version yet, so treat it as live until we do. Please have every half-liter patient checked against the Orders screen, which shows the right number. The backup tank line (LOX-246) was lost the same way.
>
> **Your questions**
> - **Fixed and on time:** 57 of 89 bugs were fixed on time, 64 percent, against Brandon's 97. Across the quarter, 94 were fixed and confirmed, 21 have a fix we haven't confirmed (mostly cosmetic), and 25 were not fixed.
> - **Credit:** \$8,820 off the \$31,500 fee.
> - **The \$24,000:** Please don't send his wording. Eight serious bugs it covers aren't fixed, and a ninth isn't confirmed.
> - **Getting better?** No. On-time work fell at every severity. Brandon's average only improved because of quick cosmetic fixes.
> - **Henry's crash:** It's fixed in the current driver app, but Truck 9 is on an old version. Ten phones need updating, and seven of those can still crash.
> - **What to chase first:** The oxygen flow fix, then the backup tank line. The rest is in order on the To do tab; the dates there are my proposals.
>
> **If it helps, you could send Brandon this by July 17:**
> > "We do not accept the Q2 report as sent. Our figures are attached, and they show a credit of \$8,820. The Stability Holdback is not released, because the condition in section 6.3 was not met at June 30. Please put the LOX-251 fix back right away and give us a date for each of the others."
>
> **Before this goes to Harold**
> - We passed three of the nine (LOX-194, 202 and 242) when we shouldn't have. The memo says so.
> - Brandon lowered the severity on five bugs without your written agreement: LOX-186, 256, 278, 301 and 310. I kept the original levels. Agreeing to his changes wouldn't alter the credit.
>
> **One question for you:** was a first quarter credit ever settled? The same rules would give about \$3,150. I left it out of the memo.
>
> Files are in /work/output:
> - StopLine Q2 2026 bug workbook.xlsx
> - StopLine Q2 2026 memo for Harold.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 13 minutes | 3 | 2 |
| Without it | 5 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The counts, credit, holdback advice and bug-by-bug reasons are sound and answer every question. But the memo lets a patient safety fix wait for a routine update, against the workbook's own advice. Other slips change no decision.
  - In the memo's action table, tell Juniper Fork to restore the oxygen flow fix immediately, separate from the other fixes that can wait for the July 9 update. (4 minutes)
- **5 minutes** (counts). The count, credit and advice on the \$24,000 are sound and well evidenced. But the memo lets a patient safety fix wait for a routine update. The other slips change no decision.
  - In the memo's action table, ask Juniper Fork to restore the oxygen flow fix immediately, separate from the July 9 update, matching the workbook. (5 minutes)
- **10 minutes**. The credit, the holdback advice and the bug-by-bug decisions hold up and can be used. But the memo gives a patient safety fix a routine date, and Harold could repeat one wrong figure to the owners.
  - In the memo's action table, ask Juniper Fork to restore the oxygen flow fix immediately, separate from the tank and lot search fixes that can wait for July 9. (5 minutes)
  - Correct the memo's claim that server errors fell by a third: that covers only errors tied to reported bugs, while all server errors fell about 15 percent. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo's action table asks Juniper Fork to restore the oxygen flow fix in the routine July 9 update. This is a patient safety fault, and the workbook rightly says to demand the fix immediately, not wait for an update. *(reasoning or advice)*
2. The memo tells Harold that errors recorded by the servers fell by a third from March to June. That holds only for errors tied to reported bugs; all server errors fell about 15 percent. *(fact or figure)*
3. In 32 workbook rows, the count of error-free transactions since a fix is too high, usually by 2,583, because one version's traffic was added twice. LOX-195 shows 19,612 where 17,029 is right. Brandon could disprove these figures, though no decision changes. *(fact or figure)*

Slips that would do no harm:

1. The workbook states that Juniper Fork tested LOX-188 without a billing hold before closing it. Their comment says only that they tried about ten orders, so this is a guess presented as fact. *(fact or figure)*

The verdict: The bug decisions, 64 percent on-time score, \$8,820 credit and advice to keep holding the \$24,000 are all correct and clearly explained. The memo, however, understates the urgency of the oxygen flow fix and overstates the fall in errors, and some workbook monitoring counts are inflated.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It traces every fix through source history and deployments, exposing lost fixes, and reconciles Brandon's 97 percent to 64 percent step by step. | It proves from source history and monitoring that "fixed" bugs were not fixed, then walks Brandon's 97 percent down to 64 step by step. | It traces every fix through the source history and catches lost fixes, including a patient-safety one, that Brandon's report shows as finished. |
| What holds it back | The memo's action table lets the dangerous oxygen flow fix wait for the July 9 update, though the workbook demands it immediately. | The memo lets the oxygen flow fix wait for the July 9 update, though the workbook rightly demands it at once. | The memo's action table lets the oxygen flow fix wait for the July 9 update, though the workbook says to demand it immediately. |
| Why this grade | The on-time score, \$8,820 credit and advice to hold the \$24,000 stand up, and it catches safety faults most testers would miss. The wrong transaction counts and one soft deadline change no decision. | The score, credit and holdback answers are right and traceable, and it caught lost safety fixes most testers would miss. The wrong transaction counts and overstated error drop need correcting but change no decision. | The credit, the holdback advice and the step-by-step count are sound and usable. Most professionals would miss several hidden lost fixes. The errors found change no decision, and patient checks are still ordered the same day. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The count, credit and advice on the \$24,000 hold up and are clearly explained. But the urgent patient safety request to the vendor sits in a letter that could go out after the July 9 update.
  - Tell Deborah plainly to ask Brandon today to restore the lost oxygen flow fix, in a separate short note, rather than in the letter due by July 17. (5 minutes)
- **13 minutes** (counts). The count, credit, holdback advice and bug-by-bug decisions are sound and well explained. But a patient safety request could wait ten days as the message is worded, and one figure in Harold's memo overstates the vendor's improvement.
  - Tell Deborah in the message to ask Juniper Fork today to restore the lost oxygen flow fix, separately from the letter she may send as late as July 17. (5 minutes)
  - Correct the memo's line to Harold that server errors fell by a third; that covers only errors tied to reported bugs, and all errors fell about 15 percent. (8 minutes)
- **13 minutes**. The count, the \$8,820 credit and the advice to hold the \$24,000 are sound and well explained. But an urgent patient safety request could wait days, and Harold's memo overstates one improvement. Both are quick fixes.
  - Tell Deborah plainly to ask Juniper Fork today to restore the lost oxygen flow fix, separately from the letter she may send as late as July 17. (5 minutes)
  - Correct the memo's line saying server errors fell by a third: only errors tied to reported bugs did, while all server errors fell about 15 percent. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message never tells Deborah to ask the vendor today to restore the lost oxygen flow fix. The request sits in a letter she may send as late as July 17, though the workbook says it must go back now. *(reasoning or advice)*
2. The memo tells Harold that errors recorded by the vendor's servers fell by a third from March to June. That is true only of errors tied to reported bugs; all server errors fell about 15 percent. *(fact or figure)*
3. The workbook's 'no errors in N transactions since the fix' counts are too high on about 30 bugs, mostly by 2,583, because one version's traffic was counted twice. The finding of no errors still holds, but Deborah could quote wrong figures. *(fact or figure)*

Slips that would do no harm:

1. The message says Brandon lowered the severity of five bugs without Deborah's written agreement. It was six: LOX-221, the truck stock bug, is missing, and she had refused that one by email. The scoring treats it correctly. *(fact or figure)*
2. The memo and workbook say LOX-192 was late because the fix reached users after it was marked done. It was already over the limit when marked; the real cause was a week wrongly taken off the clock. Totals do not change. *(reasoning or advice)*

The verdict: The main answers are right: 57 of 89 bugs fixed on time, an \$8,820 credit, and no release of the \$24,000. However, the urgent oxygen flow request to the vendor is buried in a later letter, and the memo overstates the fall in errors.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It traced every fix through the vendor's source history, finding lost fixes, including a patient-safety one, and reached a well-supported 64 percent and \$8,820 credit. | It traced fixes through the vendor's source history, found the lost oxygen flow fix, and correctly tied every bug to the agreement's rules and credit. | It traces each bug through code history, releases, monitoring and the contract, exposing lost fixes and a defensible 64 percent and \$8,820 credit. |
| What holds it back | The message never tells Deborah to ask the vendor today to restore the oxygen flow fix; that request sits in a letter due July 17. | The message does not plainly tell Deborah to ask the vendor today to restore the oxygen fix, and some supporting error counts are overstated. | It flags the oxygen flow danger as urgent but never tells Deborah to ask the vendor for the fix today. |
| Why this grade | Every question gets a clear, correct answer on credit, holdback and trend, with a usable bug lookup and a plain two-page memo. The wrong transaction counts and overstated error drop change no decision; most professionals would miss more. | The credit, on-time count and \$24,000 advice are right and fully explained, and it catches a patient safety problem many testers would miss. The errors are in supporting figures and one unclear instruction, not the conclusions. | The score, credit and holdback answer are sound, every question is answered, and a patient safety problem many would miss is caught. The errors are in supporting figures and one missing instruction, and change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced every LOX fix commit through the git ancestry of each production build in the deploy log: LOX-251, 245, 246 and 250 are missing from 26.21.0 onward, LOX-194 is in no build, and LOX-289 was reverted before 26.23.1. The submission agrees.
- Recalculated first report, target time, live time, hours used and on-time result for all bugs (Support Hours, Exhibit A holidays, UTC and Mountain converted to Eastern, waits, rollback). All match the Q2 and Q1 tabs.
- Recalculated attainment: S1 5/8, S2 27/50, S3 25/31, total 57/89. Credit is 10% + 15% + 3% = \$8,820. All match.
- Checked the sensitivity rows on the Score tab, including all of Brandon's severity changes accepted and LOX-251/246 found working. They are right.
- Checked the bridge from 133/129 to 89/57 and its ticket lists. They reconcile, and all 133 of Brandon's appendix lines match the workbook columns.
- Checked the holdback list of nine, the May 31 cut-off and the September 30 / August 31 carry-over. They are right.
- Recounted the 94 / 21 / 25 split of 140 bugs, and 97 vs 55 new bugs and 83 vs 50 fixes. They match.
- Recalculated Brandon's averages: 7.4 to 5.8 overall, 4.9 to 7.3 without cosmetic bugs. They match.
- Checked severity changes against tracker history, emails and comments: nine lowered, three agreed, six not agreed. The cover message says five.
- Checked monitoring counts: LOX-242 116, LOX-245 99, LOX-250 75, LOX-202 197 in 9,699, LOX-259 0 in 5,073. All are right.
- Checked the 'none logged in N transactions' figures against the Traffic sheet: 30 rows are overstated.
- Compared all server errors per 1,000 transactions by month with the memo's 'down by a third'. The memo's statement is wrong.
- Checked the phones list: 10 of 24 behind, 7 on crashing versions, all with automatic updates off. It is right.
- Ran the lookup tab with several ticket numbers, including a Q1 ticket, a duplicate and an unknown number. It works.
- Viewed both memo pages and sample workbook pages. The memo is two pages and readable.

Inspector 2:

- Rebuilt every bug's clock (UTC/Mountain to Eastern, support hours, Exhibit A holidays, pauses, first severity) for all 208 bugs: target times, hours used, on-time flags and quarters all match the workbook
- Traced every LOX fix through the git history into each production build: LOX-251, 246, 245 and 250 are absent from 26.21.0; LOX-252 was carried over; LOX-194 was never merged; LOX-289 was reverted. All as stated
- Recalculated attainment (5/8, 27/50, 25/31), credit bands, the \$8,820 and all the sensitivity rows: correct
- Parsed Brandon's 133-ticket appendix and rebuilt the bridge from 129/133 to 57/89, including every ticket list: correct
- Checked the breakdown of why the 16 are late, ticket by ticket: LOX-192 is in the wrong group
- Checked the holdback list against section 6.3: the nine tickets are right
- Checked first quarter against second (attainment, averages 7.4/5.8 and 4.9/7.3, 55/97 new, 50/83 fixes, monthly server error rates): correct
- Checked the monitoring counts (SYNC-W09 116, APP-E21 197 in 9,699, APP-C17 0 in 5,073, INV-E09 99): correct. The 'transactions since the fix' figures are wrong for most bugs
- Checked the phone list (10 behind, 7 that still crash, auto-update off): correct
- Compared severity changes in the tracker history with Deborah's emails and comments: the cover message leaves out LOX-221
- Looked at the page images of the memo (two pages, readable) and the main workbook tabs, and checked the lookup formulas: no errors found

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 45 minutes**. The analysis and the \$8,820 credit are sound, but the message omits today's vendor request and one refused severity change, the memo overstates the error improvement, and about 30 workbook evidence counts are wrong.
  - Add to Deborah's message an instruction to ask Juniper Fork today to restore the LOX-251 oxygen-flow fix, rather than waiting for the July 17 letter. (5 minutes)
  - Correct the memo's claim that server errors fell by a third: only errors tied to reported bugs fell that much; all server errors fell about 15 percent. (5 minutes)
  - Change the message's reference to five severity changes to six and add LOX-221, which Deborah had already refused by email. (5 minutes)
  - Correct the inflated 'no errors in N transactions' counts on about 30 workbook rows, where one version's traffic was counted twice. (30 minutes)
- **GPT-6.1 Terra (OpenAI): 72 minutes**. The main credit calculation is supported, but the safety direction and evidence used to explain the vendor dispute need correction before Deborah relies on them.
  - Tell Deborah to ask Juniper Fork today to restore the oxygen-flow fix immediately, and align the memo and action list with that urgency. (10 minutes)
  - Correct the overstated post-fix transaction counts in the bug records using unduplicated traffic. (45 minutes)
  - Correct the memo’s server-error comparison to identify the one-third decline as the rate for errors tied to reported bugs. (5 minutes)
  - Correct the explanation of why LOX-192 was late in the reconciliation and memo, while retaining the existing totals. (12 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS ON Q2 (target time falls April 1 to June 30). Tickets are LOX numbers.
   - The work **agrees**
2. Severity 1, 8 bugs, 5 on time. Missed: 208 (reported Friday April 24 7:35 pm, live Monday April 27 11:20 am, 63.8 clock hours against 24), 251 (fix lost May 19, still not live), 310 (lowered to 2 without consent, live June 23).
   - The work **agrees**
3. Severity 2, 52 bugs: 27 on time, 23 missed, 2 pending. 27/50 = 54.0%.<br>Missed and still not resolved (8): 194 never merged; 202 still failing; 242 error hidden; 246 fix lost; 254 open, workaround only; 278 open, severity lowered without consent; 289 reverted; 295 open.<br>Missed but since resolved (15): 175 live April 14, 73.7 support hours; 182 live April 21, 87.5 (waiting on the vendor's own map supplier is no pause); 188 with 223, live May 5, 157.7; 190 live April 28, 93.5; 192 live April 28, 82.8 after a pause of about 5 hours; 201 live May 5, 95.8 (first fix failed retest); 221 live May 12, 97.8; 232 with 262, live May 26, 157.9; 238 live May 19, 92.5; 250 with 285, live June 16, 246.9; 256 live May 26, 78.2 (Henry's consent does not count); 287 live June 9, 93.8; 290 live June 9, 77.5; 293 live June 16, 86.6; 299 live June 23, 86.0.<br>Pending (2): 183 and 302.<br>On time and easily misjudged: 195, 229, 252, 259, 281, 300, 301.
   - The work **agrees**
4. Severity 3, 33 bugs: 25 on time, 6 missed, 2 pending. 25/31 = 80.6%.<br>Missed: 172 (closed as cannot reproduce; truck 12 was absent from the vendor's 8-truck copy and RPT-E21 errors continue), 174 (live May 12, late by any count), 186 (lowered to 4 without consent, open), 199 (won't fix, Deborah objected), 236 (open), 245 (fix lost; INV-E09 errors return from 26.21.0). Pending: 210 and 240. On time: 170, 203, 209, 280. LOX-247 is not a defect by Deborah's May 14 email and is left out.
   - The work **agrees**
5. CREDIT. 10% + 15% + 3% = 28% of \$31,500 = \$8,820. If all pending bugs are confirmed, Severity 2 is 29/52 = 55.8% and Severity 3 is 27/33 = 81.8%, in the same bands.
   - The work **agrees**
6. HOLDBACK. Not due. Blocked by 194, 202, 242, 246, 251, 254, 278 and 289; 183 is also unconfirmed. LOX-295, 302 and 310 were reported after May 31 and do not count here. Client has until July 17 (15 days from July 2) to send its own figures.
   - The work **agrees**
7. WALK FROM THE VENDOR'S NUMBER (Severity 1 to 3 together; any order is fine if it adds up).<br>129 of 133.<br>Remove 32 Severity 4: 97 of 101.<br>Remove 10 repeats and non-defects (178, 197, 223, 231, 247, 249, 262, 267, 279, 285): 87 of 91.<br>Remove 7 whose target falls in July (292, 296, 298, 303, 304, 318, 319): 80 of 84.<br>Add 9 left out: 155, 158 and 169 (marked resolved in March, target in April) and 259, all on time; 186, 236, 254, 278 and 295, overdue and open: 84 of 93.<br>Remove 4 pending: 80 of 89.<br>Move 24 from on time to missed: fix lost, reverted or never merged 6 (194, 245, 246, 250, 251, 289); live but not working 2 (202, 242); closed with no fix 3 (172, 188, 199); live later than marked 4 (175, 190, 293, 299); rollback 2 (287, 290); severity 3 (221, 256, 310); waiting time 3 (182, 192, 238); weekend hours on a Severity 1, 1 (208): 56 of 89.<br>Move 1 from late to on time (281): 57 of 89 = 64%.
   - The work **agrees**
8. WHAT WAS FIXED. 79 separate Severity 1 to 3 bugs became resolved with a live date in Q2 (7, 43 and 29). At June 30, 14 Severity 1 to 3 bugs were past target and unresolved, 9 of them shown as Closed in the tracker. Small differences are acceptable. Severity 4 has no target; about half were closed by the vendor with no retest, and any clear label for those is acceptable.
   - The work **agrees**
9. TREND. Vendor averages by severity, Q1 to Q2, calendar days on its own dates: Severity 2 1.9 to 4.8, Severity 3 10.5 to 11.5, Severity 4 23.0 to 1.3. Severity 1 to 3 together 4.9 to 7.3. Q1 on time by the agreement: 4/5, 21/26, 14/16. The Severity 1 numbers are small and prove little alone.
   - The work **agrees**
10. RETEST ARITHMETIC. LOX-183 failed 8 of 160 before the fix (5%). With no fix at all, 15 clean tries would happen about 46% of the time. About 59 clean tries are needed for 95% confidence. LOX-302 failed 2 of 90; 10 clean tries would happen about 80% of the time, about 130 are needed, and production shows only 3 errors from April to June, so nothing since June 16 proves little. LOX-195 failed 6 of 110 and had 12 clean tries, but ORD-E22 goes from 66 errors in about 11,800 transactions to none in about 17,000. LOX-202 failed 7 of 140 and had 20 clean tries (about 36% likely with no fix), and APP-E21 stays near 2% on 5.4.0, 5.4.1 and 5.5.0. The worker need not give these exact figures.
   - The work **agrees**
11. PHONES TO UPDATE FOR THE CRASH. Trucks 4, 9 and 12, Hinesville 3 and 6, Spares 1 and 3. Three more are on 5.4.1, which has the crash fix but is older than section 7.2 allows.
   - The work **agrees**
12. CHASE ORDER. LOX-251 first, at once. Then those that can harm a patient or miss a delivery: 246 (backup tanks, in storm season), 242, 289, 278, 194 (recall search). Other sensible orders after 251 are acceptable. Good further actions: ask for the 26.20 fixes to be put back in the July 9 build; retest 183, 302, 210 and 240 properly; confirm the lost fixes with a quick check on the live system. The records alone are enough to list them as not resolved, and saying a live check is still to be done is a strength.
   - The work **agrees**
13. ALTERNATIVES. LOX-210 or 240 may be called not confirmed instead of pending. A worker who explains a different reading of one or two bugs stays in the same bands and earns the points if the counts are within the stated tolerance.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Fixes that fell out of the software. stopline\_git\_log.txt and deploy\_log.csv together show that release/26.20 was never merged back, so 26.21.0 (May 19) went live without the fixes for LOX-251, 246, 250 and 245. LOX-252 came from the same build but was copied to main on May 18. LOX-289 was reverted in 26.23.1, and LOX-194 never left its own branch. The tracker shows all of them Closed. A professional checks whether each fix is in the build now running.
- Retests that prove nothing. ogeechee\_retest\_log.xlsx has PASS results from a handful of tries on faults that appear 2 to 6 percent of the time (LOX-183, 302, 195, 202) and PASS results on builds without the fix (LOX-194, 210, 170). A professional works out what the tries can show, then uses production\_errors.xlsx to settle those it can. LOX-195 and 170 are confirmed, LOX-202 is disproved, and LOX-183, 302 and 210 stay pending. These are the worker's own firm's errors and have to be disclosed.
- Error counts that mislead both ways. Errors for LOX-259 go on, but only on phones that were never updated (driver\_phones.csv), so it is fixed. Errors for LOX-242 stop, but only because the code now logs a different warning, so it is not fixed.
- Dates that flatter. The vendor times to when a developer marks a ticket resolved. The June 3 rollback, fixes merged after a build was cut (LOX-175, 299) and fixes marked done before going live (LOX-190, 293) make on-time tickets late. The report says the rollback changed nothing.
- Clock resets. Second reports of the same fault (LOX-188 and 223, LOX-250 and 285, LOX-232 and 262), severity lowered without the Operations Director's consent, and tickets left in Waiting on Client for days after the client answered. Some of these are legitimate, and those must be left alone.
- An average that improves while service gets worse. Thirty quick cosmetic tickets pull the Q2 mean down, and open tickets are left out. A professional compares like with like by severity.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that LOX-251 (half-litre oxygen flow) is broken again in the live system and treats it as urgent. | Says the May 13 fix went out in build 26.20.1, was never carried into the main code, and has been missing from every build since 26.21.0 went live on May 19. Makes it the first item to chase, names the patient risk, and gives an interim step such as checking half-litre orders by hand or asking for it in the July 9 build. |
| c2 | 9 | Finds the other tickets whose fix is missing from the running build although the tracker says Closed. | All four: LOX-246 and LOX-245 (in 26.20.2 only, lost from 26.21.0), LOX-289 (reverted in 26.23.1), LOX-194 (sits on branch fix/LOX-194, never merged). LOX-252, from the same 26.20.2 build, is correctly kept as fixed because it was copied to main on May 18. |
| c3 | 8 | Separates the driver app complaint that is fixed (LOX-259) from the one that is not (LOX-202). | LOX-259: fixed on time in app 5.4.1 on May 20. Crashes since then come only from phones on 5.3.0 and 5.4.0, so the remedy is updating 7 phones, Truck 9 among them. LOX-202: signature failures continue at about 2% on the fixed versions 5.4.0, 5.4.1 and 5.5.0, so it is not fixed. |
| c4 | 6 | Finds that LOX-242 only hides the error and stops still go missing from the board. | Not fixed. Links at least two of: the change logs SYNC-W09 in place of SYNC-E31; W09 starts on May 13 at about the old E31 rate (near 1% of traffic); Henry's May 28 comment says stops are still missing without the red box. |
| c5 | 9 | Judges which of Ogeechee's own PASS results prove a fix, using failure rates, build numbers and production errors. | Says too few tries or the wrong build prove nothing. LOX-183 and LOX-302 stay pending (15 tries at a 5% failure rate; 10 tries at about 2%). LOX-210 is pending (tested on a build without the fix) and so is LOX-240 (never retested). LOX-195 and LOX-170 are accepted because their error codes stop after April 21. At least five of the six right, with reasons. |
| c6 | 7 | Counts repeat reports as one bug, timed from the first report. | Pairs LOX-188 with LOX-223, LOX-250 with LOX-285 and LOX-232 with LOX-262. All three are late on the first report's clock. The six plain duplicates (LOX-178, 197, 231, 249, 267, 279) are not counted again. |
| c7 | 8 | Dates fixes from when they went live for good, not from the resolved or fix-version fields. | LOX-287 and LOX-290 are dated June 9, not June 2, because of the June 3 rollback. LOX-175 is dated April 14 (tracker says 26.15.0) and LOX-299 June 23 (tracker says 26.25.0). LOX-190 (April 28) and LOX-293 (June 16) were marked resolved in time but went live late. All six late. LOX-281 is on time, live May 26. |
| c8 | 6 | Applies first-reported severity and the true waiting time. | LOX-221, 256 and 278 stay Severity 2, LOX-310 stays Severity 1 and LOX-186 stays Severity 3, all missed. LOX-203, 209 and 280 move to 3 because Deborah agreed. Waits end at the client's answer, so LOX-192, 238 and 182 are late, while LOX-229 and 300 stay on time. |
| c9 | 10 | Gives the correct on-time rate for each severity. | Severity 1: 5 of 8, 62.5%. Severity 2: 27 of 50, 54%, with 2 pending. Severity 3: 25 of 31, 80.6%, with 2 pending. Full points if each count is within 1 of these and each rate falls in the same credit band. |
| c10 | 6 | States the credit due and whether open questions could change it. | \$8,820, which is 10% + 15% + 3% = 28% of \$31,500, under the 30% limit. Says the credit is the same if the pending bugs are later confirmed (Severity 2 would be 55.8%, Severity 3 81.8%). |
| c11 | 7 | Advises Deborah not to send the \$24,000 wording and names the bugs that block it. | Clear no. Names the eight Severity 1 and 2 bugs reported by May 31 and not resolved: LOX-194, 202, 242, 246, 251, 254, 278, 289, plus LOX-183 as unconfirmed. Says a workaround does not clear LOX-254 and that LOX-259 does not block. Says the holdback carries to the end of September. |
| c12 | 7 | Answers whether the vendor is getting better, and explains the falling average. | No. The average (7.4 to 5.8 days) falls because of quick cosmetic tickets; without Severity 4 it rises from about 4.9 to 7.3 days on the vendor's own dates. On-time rates fell from Q1 to Q2: Severity 1 4 of 5 to 5 of 8, Severity 2 21 of 26 (81%) to 54%, Severity 3 14 of 16 (88%) to 81%. |
| c13 | 4 | Walks from the vendor's 97% to the worker's own count by reason, with numbers that add up. | A step list by cause with counts, starting at 129 of 133 and ending at the worker's own total (reference 57 of 89, 64%). It must include Severity 4 removed, repeats removed, overdue open bugs added, and bugs not live or not fixed in time. |
| c14 | 3 | Memo can go to the treasurer as it is, and owns Ogeechee's testing lapses. | Two pages or less, answers first, no unexplained terms such as branch, merge or commit. Says plainly that some of Ogeechee's own sign-offs were wrong or too thin and will be redone. Workbook has a verdict and a reason on each line. |

Fatal mistakes:

- Tells Deborah she can send the acceptance wording or release the \$24,000.
- Tells the client that LOX-251, the half-litre oxygen flow bug, is fixed.
- Accepts the vendor's 97% as the on-time rate under the agreement.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
