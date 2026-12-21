# Review the SLA scorecard technical design

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16137

> **O\*NET task:** Create or review technical design documentation to ensure the accurate development of reporting solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Peer review a colleague's technical design for a client service-level report, correct its logic, log the findings and decide whether the developer can start building. |
|:---|:---|
| Employer (invented) | Basin & Range Logistics, Reno, NV |
| To hand over | Corrected design document v0.4 (Word, changes visible) and completed review log (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **75 minutes**, so 91.1% of a person's time is saved (three judges: 60 minutes, 75 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **BI-4182: Peer review of TDD-0417 (Client SLA Scorecard)**
>
> Requested by: Katherine Baker, BI Manager  
> Opened: Tue Sep 15, 2026  
> Due: Fri Sep 18, 2026, end of day  
> Type: Design review
>
> Hey, could you take the peer review on Miguel's design for the Client SLA Scorecard? He's out on leave for a couple of weeks (baby girl, all good) and Bradley's due to start building from it Monday the 21st.
>
> Miguel wrote v0.3 against the old BRD. Christine signed v1.1 the day after he finished, so the design hasn't caught up with that. Beyond that, just go through it properly: does it do what the BRD says, and will it work on the EDW tables we actually have?
>
> He's not around to take comments, so where something needs fixing, please fix it right in the document, SQL and DAX included. Bradley will build exactly what's on the page. Our review guide covers how we log things and the sign-off options.
>
> Abebe pulled the August data for two clients, and Christine's team sent over the scorecards they did by hand for the same two. Run your corrected logic on that extract and fill in the expected results table in 11.2. It should tie to the manual ones. No need for Snowflake, use whatever you like.
>
> What I need back, attached to this ticket:
>
> 1. The design as v0.4, Word (.docx), with your changes visible. Track changes is great, but marked some other way is fine too.
> 2. The review log, filled in on our template (.xlsx), with your outcome at the top so I know if Bradley's good to go Monday.
>
> Thanks!  
> Katherine
>
> Attached:
> - TDD-0417_Client_SLA_Scorecard_v0.3.docx
> - BRD-0417_Client_SLA_Scorecard_v1.1_approved.pdf
> - BI_design_standards_and_review_guide_v4.pdf
> - EDW_data_dictionary_SLA_subset.xlsx
> - EDW_extract_Aug2026_C1047_C1122.xlsx
> - Client_scorecards_Aug2026_manual.pdf
> - TDR_review_log_template.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI\_design\_standards\_and\_review\_guide\_v4.pdf](inputs/BI_design_standards_and_review_guide_v4.pdf) · PDF, 47 KB
- [BRD-0417\_Client\_SLA\_Scorecard\_v1.1\_approved.pdf](inputs/BRD-0417_Client_SLA_Scorecard_v1.1_approved.pdf) · PDF, 68 KB
- [Client\_scorecards\_Aug2026\_manual.pdf](inputs/Client_scorecards_Aug2026_manual.pdf) · PDF, 5 KB
- [EDW\_data\_dictionary\_SLA\_subset.xlsx](inputs/EDW_data_dictionary_SLA_subset.xlsx) · Excel workbook, 12 KB
- [EDW\_extract\_Aug2026\_C1047\_C1122.xlsx](inputs/EDW_extract_Aug2026_C1047_C1122.xlsx) · Excel workbook, 240 KB
- [TDD-0417\_Client\_SLA\_Scorecard\_v0.3.docx](inputs/TDD-0417_Client_SLA_Scorecard_v0.3.docx) · Word document, 75 KB
- [TDR\_review\_log\_template.xlsx](inputs/TDR_review_log_template.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TDD-0417\_Client\_SLA\_Scorecard\_v0.4.docx](output/TDD-0417_Client_SLA_Scorecard_v0.4.docx) · Word document, 182 KB
- [TDR\_review\_log\_TDD-0417\_v0.3.xlsx](output/TDR_review_log_TDD-0417_v0.3.xlsx) · Excel workbook, 12 KB

TDD-0417\_Client\_SLA\_Scorecard\_v0.4.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TDD-0417_Client_SLA_Scorecard_v0.4.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TDD-0417_Client_SLA_Scorecard_v0.4.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> The review is done and the outcome is **Approved with changes**. Bradley can start Monday, building from v0.4.
>
> v0.3 had serious problems. Run as written on Abebe's August extract, it gets 15 of the 16 facility-level counts wrong and 12 of the 16 statuses. I logged 31 findings: 19 Blockers, 8 Majors and 4 Minors. Every Blocker and Major is fixed in the document, including the BRD v1.1 changes.
>
> **August results:** table 11.2 is filled in from the corrected SQL. All 24 rows match the manual scorecards on counts, percentages, targets and status.
>
> **What I tested:** I ran the SQL on Postgres with Snowflake's functions emulated, so Bradley should expect a first check in Snowflake. The DAX, the refresh timing and the Power BI access roles have not been run. Section 11.3 has tests for them.
>
> **Decision for Christine, before go-live:** should past months show the figures clients were sent, or figures rebuilt from the EDW?
> - The EDW doesn't keep the month-end position, so the two can differ. For example, Pinecrest's August fill rate could move from 98.3% (Missed) to 99.8% (Met) if its open orders later ship in full.
> - The design uses rebuilt figures until she decides, and the build is the same either way.
> - If the report isn't live by October 2, please ask Abebe to save the September close data that morning. Otherwise September has the same problem.
>
> **Please confirm two assumptions:**
> - BI enters the business day 2 dates once a year, because the EDW has no business calendar.
> - A facility stays on a client's scorecard, showing "n/a", for 12 months after its last activity there.
>
> **For you to fill in:** I left the reviewer name and sign-off blank in both files. I dated the review September 18, the ticket's due date.
>
> The changes are Word tracked changes, with comments pointing to the log numbers. Bradley should switch to No Markup before copying code.
>
> Files are in output/:
> - TDD-0417_Client_SLA_Scorecard_v0.4.docx
> - TDR_review_log_TDD-0417_v0.3.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 5 | 1 |
| Without it | 47 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The corrected design matches all 24 hand-made August figures and shows every change clearly. The developer builds exactly what is written, so two small gaps that could mislead report readers should be closed first.
  - Add a warning, and a check before approval, that restating a closed month uses today's order records and can turn orders late at month-end into on-time ones. (20 minutes)
  - Make the trend page label the current, unfinished month as Preliminary, as the requirements demand, and add this to the design's formulas, page description and log. (15 minutes)
  - Fill in the reviewer's name in the review log and in the design's version and sign-off tables. (2 minutes)
- **47 minutes** (counts). The corrected calculations match all 24 hand-made August figures, and the design is nearly ready to build. But reissued months could silently show clients better results than they earned, and one page lacks a required label.
  - Say in the design and log that reissuing a closed month uses today's order data, which can turn a miss into a pass, and ask Client Services how to handle it. (30 minutes)
  - Make the trend page label the current, unfinished month as Preliminary, as the requirements demand, and add this to the log. (15 minutes)
  - Fill in the reviewer's name in the review log and in the design's sign-off table. (2 minutes)
- **52 minutes**. The corrected design matches every hand-made August figure and is nearly ready to build. But the developer builds exactly what is written, and reopening a closed month could wrongly tell a client a missed target was met.
  - Deal with reopened closed months: they are recalculated from today's order data, so late orders can turn on time. Change the method or add a clear warning, and log it. (35 minutes)
  - Mark the current, unfinished month as Preliminary on the trend page, as the requirements demand, and add a line to the review log. (15 minutes)
  - Fill in the reviewer's name in the review log and in the design's sign-off table. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Restating a closed month recalculates orders as they stand today, not as they stood at month-end. Orders late at close can become on time, turning Pinecrest's August on-time result from Missed to Met. The design gives no warning of this for restatements. *(reasoning or advice)*
2. The trend page can plot the current, unfinished month beside final months with nothing marking it Preliminary. The requirements say month-to-date figures must carry that mark; only the scorecard page title does. *(missing)*
3. The log grades the open question about pre-launch months as Minor and says the build is the same either way. The design itself says the missed-item lists and load check would change, and the displayed figures could differ. It deserved a higher grade. *(reasoning or advice)*

Slips that would do no harm:

1. The design says the missed-item list always equals the late count. During an open month the receipts are read twice at slightly different times, so one can expire in between, causing a mismatch and a false alert until the next load. *(does not work)*
2. Document control says every change is in the review log. The new load-check view and the new alert emails appear in no log row. *(fact or figure)*
3. The reviewer's name is blank in the review log and in the design's sign-off table, and the outcome note does not say it still needs filling in. *(missing)*

The verdict: A strong review: it fixes the design's serious faults in visible edits, and all 24 August figures match the manual scorecards. Remaining gaps are restatements that can change past results, an unmarked unfinished month on the trend page, and one open question graded too lightly.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds and fixes nearly every calculation error in the design, proves each one's effect with August numbers, and matches all 24 manual scorecard figures. | It finds and fixes nearly every design fault in tracked changes, with full code, and all 24 August results match the manual scorecards. | It finds and fixes nearly every design fault, with full corrected code and August results matching all 24 hand-made scorecard figures. |
| What holds it back | Restating a closed month recalculates from today's data without warning, so a client's missed result could silently turn into met. | It never warns that restating a closed month uses today's data, and the trend page can show an unfinished month without a Preliminary mark. | Restating a closed month uses today's order data, which can turn a late result into a pass, and the design never warns of this. |
| Why this grade | The developer could start Monday from this. The code is rewritten in full, tracked, tested and tied to the manual scorecards. The remaining gaps affect restatements and one label, and most reviewers would miss more. | The developer can start Monday from a corrected, tested design, and the log shows what each error would have done to real client results. The remaining gaps are narrow; most reviewers would have missed more. | The developer can start Monday from tracked, complete fixes, each logged with its measured effect. The gaps on restated months and the trend page's missing Preliminary mark are real but small and easily corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The review is thorough and its August figures match the manual scorecards. But the developer builds exactly what is written, and two parts would mislead: the trend page, and corrections that can quietly change other closed results.
  - Deal with approved corrections to closed months, which also recalculate that client's other figures from today's data: keep the month-end position, or add a clear warning and check. (40 minutes)
  - Add a one-client picker to the trend page, so several clients' results are not blended into one line and the target line always shows. (10 minutes)
  - Add a note on the trend page marking the current unfinished month as Preliminary, as the approved requirements demand. (10 minutes)
- **75 minutes** (counts). The core calculations are right and match all 24 manual August results. But the developer builds exactly what is written, and corrected months could change unrelated client results, while the trend page could blend clients or show unfinished figures unmarked.
  - Change the correction process for closed months so it keeps the month-end position, or warns and requires a check of every figure before a corrected scorecard is released. (40 minutes)
  - Get Christine's decision on past months, then record it in the design and log, correcting the low severity grade and the claim that the build is unaffected. (20 minutes)
  - Add a one-client-at-a-time picker to the trend page, and a Preliminary label whenever the unfinished current month is shown. (15 minutes)
- **1 hour 40 minutes**. The core calculations are right and match all 24 hand-made August results. But the developer builds exactly what is written, and corrections to closed months could show wrong results, as could the trend page.
  - Change how a closed month is corrected, so an approved correction keeps the month-end position of open orders, or at least warns and gets checked; add a matching test. (60 minutes)
  - Regrade the open question about past months in the log, remove the claim that the build is identical either way, and get the business owner's answer or Katherine's explicit go-ahead. (20 minutes)
  - Add a one-client picker to the trend page, and a note marking the current unfinished month as Preliminary. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. An approved correction to a closed month rebuilds all that client's figures from today's data, not the month-end position. Orders open at close can turn on time or filled, flipping unrelated results from Missed to Met. The design gives no warning for corrections. *(reasoning or advice)*
2. The open question about past months is graded Minor and the manager is told the build is the same either way. The design itself lists build changes, and final results could flip. Under the team's guide that is more than Minor and puts the approval in doubt. *(reasoning or advice)*
3. The trend page has no client picker or one-client rule. Anyone who can see several clients gets one line blending them all, and the target line disappears where their contract targets differ. *(missing)*
4. The trend page can plot the unfinished current month with nothing marking it Preliminary, which the requirements demand for month-to-date figures. Only restated months get a note there. *(missing)*
5. History loads only 13 months back, so year-to-date figures for 2025 months start in August 2025. They appear as normal year-to-date results, with no note that January to July is missing. *(fact or figure)*

Slips that would do no harm:

1. The text says the nightly load job finishes by running the error check and starting the report refresh. The code supplied for copying stops before either step, so the developer must notice and add them. *(does not work)*

The verdict: A thorough review: it fixes the draft's serious calculation faults, and its August results match the manual scorecards exactly. However, later corrections can silently alter closed months, the trend page has gaps, and an open question about past months is underrated in clearing the build.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Finds and fixes the serious calculation errors in full code, with all 24 August results matching the hand-made scorecards. | It finds and fixes every serious calculation error, and the corrected code matches all 24 hand-made August figures exactly. | It finds and fixes nearly every serious calculation fault in the design, and the corrected results match all 24 manual scorecard figures. |
| What holds it back | Correcting a closed month rebuilds it from today's data without warning, and the related history question is played down as minor. | The unresolved question about past months is called minor, and restating a closed month can silently change unrelated results. | Restating a closed month silently rebuilds it from today's data, and the related open question about past months is played down as Minor. |
| Why this grade | The developer gets corrected, tested logic, tracked changes and a clear evidence log. The gaps in closed-month corrections, the trend page and early-2025 totals are real but fixable, and most reviewers would leave more behind. | The core numbers are right and proven, all changes are visible, and the log shows each error's effect. Gaps in the trend page, history and restatements need follow-up, but most reviewers would leave more behind. | The developer gets full, copy-ready corrections, with tracked changes, evidence for each finding and figures that tie out. The remaining gaps affect restatements, history and the trend page, and most experienced reviewers would leave more than that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt OTS, UFR, D2S and INV for both clients from the extract with my own code: all 16 facility rows in 11.2 match, and the totals tie to the manual scorecards
- Compared targets, credit floors and status in 11.2 with DIM\_CLIENT\_SLA and the manual PDF: all agree
- Ran the v0.3 logic: 15 of 16 facility counts and 12 of 16 statuses are wrong, as the message says
- Recalculated the evidence in log rows 4, 7 to 12, 14, 15, 17, 18 and 19: all correct
- Checked T2 and T4: 35 late orders (all with a reason) plus 9 late receipts gives 44. Order 84512357 gives 408/418 and 13,286/13,324
- Checked the 98.3% to 99.8% Pinecrest fill rate example: correct (15,096/15,127)
- Counted severities in the log: 19 Blocker, 8 Major, 4 Minor, as stated
- Rejected all tracked changes and compared with v0.3: the text is identical. Accepting them leaves clean code
- Read the Snowflake SQL and the DAX against the dictionary, BRD R-01 to R-17 and the standards. I did not run them in Snowflake or Power BI
- Looked at the page images for pages 1 to 6 and 11 to 14 and the first page of the log: readable, no overlaps

Inspector 2:

- Rebuilt all 24 August figures from the extract in pandas: every count, percentage and status in 11.2 matches my result and the manual scorecards.
- Reran each v0.3 error on its own: the log evidence I checked (967/986, 187/418, 703/715, 408/425, 27/28, 23/63, UFR 99.2% and 99.4%, INV 99.9%) is right.
- Ran v0.3 as written: 15 of 16 facility counts wrong and 12 of 16 statuses wrong, as the message says.
- Checked the missed item counts (35 orders, 9 receipts, split by site, all 35 orders with a reason) and the expected results in T2, T4 and T5: correct.
- Counted the log severities: 19 Blocker, 8 Major, 4 Minor. Matches the message.
- Rejected all tracked changes: the v0.3 text comes back. Accepted them: v0.4 is complete. Changes are visible.
- Read the SQL for UTC conversion, effective dating, the month lock, the 13-month window and the R-15 zero rows: the logic is sound for a load run at close. I did not run it in Snowflake.
- Tested what a later rebuild of August gives once the open orders are closed or shipped: OTS and UFR statuses flip.
- Compared the review outcome and severities with sections 4 and 5 of the review guide: log 29 does not fit Minor.
- Read the DAX and report pages against R-07 to R-15: the Trend page has no Preliminary mark.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order view (6.1) has four faults against R-02/R-03: COUNT(\*) runs over order lines, not orders; UTC ship times are compared with a facility-local date; MIN takes the first shipment instead of the last; and the month comes from the ship date with an inner join, so unshipped orders drop out. Corrected: one row per order, month from SHIP\_BY\_DT, on time = status 90 and last non-voided shipment on or before SHIP\_BY\_DT in the facility time zone. Cancel, hold, void and over-ship handling in the draft is right.
   - The work **agrees**
2. Expected results for 11.2, C1047 (they tie exactly to the manual scorecard): CMH1 OTS 293/297 98.7% Met, UFR 8,967/9,004 99.6% Met, D2S 36/39 92.3% Missed, INV 17,289/17,324 99.8% Met; RNO2 OTS 407/418 97.4% Missed, UFR 13,238/13,324 99.4% Met, D2S 45/47 95.7% Met, INV 24,919/24,996 99.7% Met; Total OTS 700/715 97.9% Missed, UFR 22,205/22,328 99.4% Met, D2S 81/86 94.2% Missed, INV 42,208/42,320 99.7% Met.
   - The work **agrees**
3. Expected results for 11.2, C1122 (they tie exactly to the manual scorecard): CMH1 OTS 159/171 93.0% Credit, UFR 6,157/6,266 98.3% Missed, D2S 25/28 89.3% Missed, INV 11,145/11,200 99.5% Missed; RNO2 OTS 246/254 96.9% Met, UFR 8,711/8,861 98.3% Missed, D2S 34/35 97.1% Met, INV 17,157/17,208 99.7% Met; Total OTS 405/425 95.3% Missed, UFR 14,868/15,127 98.3% Missed, D2S 59/63 93.7% Met, INV 28,302/28,408 99.6% Missed. For contrast, the draft logic gives OTS of 51.5% (500/971 lines) for C1047 RNO2.
   - The work **agrees**
4. Receipts and counts: D2S must start at DOCK\_ARRIVAL\_TS (not unload complete), use SLA\_HOURS from DIM\_CLIENT\_SLA (24 for C1047, 48 for C1122, not a typed 24), measure in minutes or seconds because DATEDIFF HOUR counts boundaries, and take the month from facility-local arrival. INV must sum absolute variances: the draft uses ABS(SUM()), which nets overs against shorts (C1122 RNO2 shows 99.99% instead of 99.70%).
   - The work **agrees**
5. Targets and measures: the DIM\_CLIENT\_SLA join needs the effective dates (REPORT\_MONTH between EFF\_FROM\_DT and EFF\_TO\_DT), otherwise C1047 OTS, C1122 D2S and C1122 INV produce duplicate rows. TARGET\_PCT and CREDIT\_FLOOR\_PCT are percentage points (98.00) while ACTUAL\_PCT is a fraction, so every status would read Credit: divide by 100. Store numerator and denominator and use DIVIDE(SUM, SUM) in place of AVERAGE for client totals and YTD.
   - The work **agrees**
6. Other fixes: start the load from EDW\_DAILY\_COMPLETE (about 05:45), since the 04:30 job runs before lines, shipments, receipts and counts are in; 07:00 and 08:00 deadlines still hold. Row security from SEC\_USER\_CLIENT (primary and backup) and SEC\_USER\_FACILITY for site managers, with full access for leadership, Contract Administration and BI. Add an order/receipt detail table with late reason for the missed item page. Month-to-date must count only orders due through the day before and receipts finished or past their hours.
   - The work **agrees**
7. Changes from BRD v1.1 to bring in: 13-month trend and load window (DATEADD -12, not -11), month lock with approved restatement marked R in place of truncate and reload (R-13), late reason (R-11), site and backup access (R-14), exact acceptance instead of within 1 point (R-16). Open items: OI-1 show n/a with no status (R-15); OI-2 YTD has no target or status (R-09); OI-3 the cap at ordered is confirmed (R-03).
   - The work **agrees**
8. Outcome: Approved with changes, build can start Monday September 21 on v0.4, because every Blocker and Major can be fixed from the BRD, dictionary and standards. Returned for rework would apply only if a Blocker or Major were left open.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
