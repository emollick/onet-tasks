# Write the data center recovery exercise report

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Business Continuity Planners](../README.md) › demanding assignment for O\*NET task 15947

> **O\*NET task:** Write reports to summarize testing activities, including descriptions of goals, planning, scheduling, execution, results, analysis, conclusions, and recommendations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a full report and supporting workbook on a grocery chain's data center recovery exercise, with rated results and recommendations, for its executives and Audit Committee. |
|:---|:---|
| Employer (invented) | Palo Brea Markets, Inc., Phoenix, AZ |
| To hand over | Word report with a one-page executive summary, and an Excel workbook of timings and counts |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 45) |
| Left for a person after the AI | **45 minutes**, so 98.2% of a person's time is saved (three judges: 43 minutes, 45 minutes, 55 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Soto <donna.soto@palobreamarkets.com>  
> **Date:** Monday, July 6, 2026, 8:12 AM  
> **Subject:** FW: Dry Lightning report
>
> Good morning,
>
> Hope you had a lovely long weekend. This one is yours, and I can't think of anyone I'd rather have writing it.
>
> Please write the full exercise report for Dry Lightning 2026: what we set out to do, how we planned and scheduled it, how the day ran, the results, what they mean, and what you recommend. The evidence is in the folder. Vikram's one-page summary is there too, which is all Douglas has seen so far.
>
> Two things back from you, please:
>
> - The report, as a Word document. Around 10 to 15 pages feels right. Make the first page an executive summary that stands alone, because Douglas will lift it out for the Audit Committee.
> - An Excel workbook with the timings and counts behind your results, so Anna Weber in Internal Audit can follow each number back to its source.
>
> Please give each of the seven objectives a rating. For recommendations, say what we should do, who owns it, by when, and how we'll know it worked. Engineering has only so much time before the holiday freeze, so tell us what goes first and what waits.
>
> Friday, July 17 would be perfect. It goes to the Steering Committee on the 22nd.
>
> Thank you so much,  
> Donna
>
> Donna Soto  
> Director, Business Continuity  
> Palo Brea Markets, Inc., Phoenix
>
> ---------- Forwarded message ----------  
> **From:** Douglas Santiago <douglas.santiago@palobreamarkets.com>  
> **Date:** Thursday, July 2, 2026, 4:47 PM  
> **To:** Donna Soto  
> **Subject:** Dry Lightning report
>
> Donna,
>
> Please thank everyone for giving up a Saturday in June. I hear the folks at Tolleson looked after one of their own beautifully.
>
> I'm on with the Audit Committee on August 5. Last summer we told them we'd recover our critical processes inside target, and they'll want to know where we stand now. I'd like to give them a straight answer on one page: can we do it, what did we learn, and what will be fixed before the holidays?
>
> Looking forward to reading it.
>
> Warmly,  
> Douglas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_exercise\_plan\_dry\_lightning\_2026\_v1.3.pdf](inputs/01_exercise_plan_dry_lightning_2026_v1.3.pdf) · PDF, 71 KB
- [02\_MSEL\_as\_run.xlsx](inputs/02_MSEL_as_run.xlsx) · Excel workbook, 9 KB
- [03\_runbook\_execution\_log\_20260620.csv](inputs/03_runbook_execution_log_20260620.csv) · CSV table, 9 KB
- [04\_evaluator\_logs.docx](inputs/04_evaluator_logs.docx) · Word document, 42 KB
- [05\_BIA\_extract\_v6.2.xlsx](inputs/05_BIA_extract_v6.2.xlsx) · Excel workbook, 10 KB
- [06\_store\_notification\_export.csv](inputs/06_store_notification_export.csv) · CSV table, 41 KB
- [07\_replication\_lag\_export.csv](inputs/07_replication_lag_export.csv) · CSV table, 41 KB
- [08\_wms\_order\_receipts\_20260620.csv](inputs/08_wms_order_receipts_20260620.csv) · CSV table, 87 KB
- [09\_DR\_recovery\_summary\_20260623.pdf](inputs/09_DR_recovery_summary_20260623.pdf) · PDF, 50 KB
- [10\_2025\_exercise\_report\_summary.pdf](inputs/10_2025_exercise_report_summary.pdf) · PDF, 41 KB
- [11\_corrective\_actions\_2025\_and\_ideas\_2026.xlsx](inputs/11_corrective_actions_2025_and_ideas_2026.xlsx) · Excel workbook, 10 KB
- [12\_hot\_wash\_notes.docx](inputs/12_hot_wash_notes.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dry\_Lightning\_2026\_Exercise\_Report.docx](output/Dry_Lightning_2026_Exercise_Report.docx) · Word document, 373 KB
- [Dry\_Lightning\_2026\_Results\_Workbook.xlsx](output/Dry_Lightning_2026_Results_Workbook.xlsx) · Excel workbook, 195 KB

Dry\_Lightning\_2026\_Exercise\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dry_Lightning_2026_Exercise_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Dry_Lightning_2026_Exercise_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna,
>
> I've written the Dry Lightning report (12 pages; page 1 stands alone for Douglas) and the Excel workbook. Anna can start at the workbook's "Numbers" sheet, which traces each result to its source.
>
> **Please act on this today.** During the exercise, the live production emergency password was typed into the bridge chat, where about 40 people could see it. It is also in Winona's evaluator log (note B13). Nothing in the folder shows it has been changed. I left it out of both files; please don't forward that log until it is blacked out.
>
> **The answer for Douglas is "not yet," which differs from Vikram's summary.** The impact analysis counts recovery from the loss of Chandler until people can work again. Vikram counted from the declaration until servers were up.
>
> | Process | Time from loss | Target |
> |---|---|---|
> | Card payments | 0:19 | 2:00 |
> | Pharmacy | 4:38 | 4:00 |
> | Store ordering | 6:02 | 8:00 |
> | Distribution center picking | 6:38 | 6:00 |
> | Payroll | not tested | 24:00 |
>
> - **Ratings:** four objectives are partly met, two are not met (declaring, and reaching stores), and the return to Chandler was not tested.
> - **A real event would be worse.** With no notice, I estimate pharmacies would be down about 11 hours, against the 8 the business can bear. That rests on one person's 6.5-hour drive estimate.
> - **The doubled orders were a system fault.** Tolleson's operators did not re-key them. Jordan and Vikram should hear this before the 22nd.
>
> **Last summer's statement to the Audit Committee needs correcting.** Counted from the loss, pharmacy and card payments both missed their targets in 2025. Douglas should hear this from you before he reads it. Please check which definition was in force then; I only have the January 2026 version.
>
> **What goes first:** trained hands in Albuquerque, a working password store there and clear authority to declare. The pre-freeze work uses 49 of the 60 engineer-days and ends with a retest on October 10 and 11. Flash storage waits because on its own it saves 7 minutes, not 40. The return-to-Chandler rehearsal waits until January.
>
> **Before the 22nd:**
> - Can you confirm the owners and dates? They are my proposals and nobody has agreed to them. Five recommendations have only a team name.
> - Are you comfortable with how your own areas read? The report says the delegation letter and store contact list did not hold up, and that you agreed to the password help.
>
> Files are in output/:
> - Dry_Lightning_2026_Exercise_Report.docx
> - Dry_Lightning_2026_Results_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. The analysis is sound, candid and answers the request. But page 1 goes alone to the Audit Committee, and a few statements there promise too much or lack a needed caveat. These are short wording fixes.
  - On page 1, say the finding that two 2025 results missed target uses the January 2026 rules, after checking which definition applied in 2025. (15 minutes)
  - Flag that moving the sign-on steps to Phoenix has no effort estimate, so the 49-day total and the pharmacy forecast depend on engineering confirming it. (15 minutes)
  - Remove the page 1 promise of trained hands "around the clock", or add arranging and checking 24-hour cover to recommendation 3. (8 minutes)
  - On page 1, say the 62 percent of stores is mobile replies only, and give 82 percent by any route against 78 last year. (5 minutes)
- **45 minutes** (counts). The analysis is sound, candid and well organized, and its main answer holds. But page 1 goes alone to the Audit Committee, and a few statements there promise too much or could mislead.
  - Find out which recovery-time definition applied in 2025, then word page 1's correction to match, or add the caveat already given later in the report. (15 minutes)
  - Flag that moving the sign-on steps to Phoenix has no time estimate, so the 49-day total and the 3:52 pharmacy forecast depend on it; get a rough figure if possible. (20 minutes)
  - Remove page 1's promise of trained staff in Albuquerque "around the clock", or add a check of the provider's 24-hour cover to recommendation 3. (5 minutes)
  - Say on page 1 that 62 percent counts mobile replies only, and that 82 percent confirmed by any route against 78 last year. (5 minutes)
- **55 minutes**. The findings, ratings and priorities are sound and well evidenced. But page 1 goes alone to the Audit Committee, and it overpromises once and omits two caveats. One key recommendation also includes work nobody has costed.
  - Check which recovery-time definition applied in 2025, then word page 1's correction to the Audit Committee to match, or state there that this is still being confirmed. (20 minutes)
  - Stop page 1 promising trained staff in Albuquerque "around the clock": remove those words, or add 24-hour cover from the site provider to recommendation 3. (10 minutes)
  - Get or flag the missing effort estimate for moving sign-on steps to Phoenix, and note that the 49-day total and pharmacy forecast depend on it. (20 minutes)
  - Say on page 1 that 62 percent counts mobile replies only, and that 82 percent confirmed by any route, against 78 last year. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 says 62 percent of stores confirmed the alert in time, without saying this counts mobile replies only. By any route it was 82 percent, up from 78 last year, so the Audit Committee could wrongly see a fall. *(fact or figure)*
2. Page 1 promises trained hands in Albuquerque "around the clock" before the holidays. The recommendation only trains and badges the site provider's technicians; nothing arranges or checks 24-hour cover. *(reasoning or advice)*
3. Recommendation 3 is priced at 4 engineer-days, which covers training only. Moving the sign-on steps to Phoenix has no estimate and no flag, so the 49-day total is understated and the 3:52 pharmacy forecast rests on uncosted work. *(reasoning or advice)*
4. Page 1 tells the Audit Committee that two 2025 results missed target under "our own rules". The author had only the January 2026 rules and says elsewhere that the 2025 definition needs checking. Page 1 omits that caveat. *(missing)*
5. The forecast of pharmacy back in 3:35 if cabling starts when the crisis call opens assumes a call by about 06:35. It opened at 06:52, which would save nothing. The report does not state this assumption. *(reasoning or advice)*
6. The report says the store price system, PriceBook, came back without the handed-over password. The recovery log shows its step waited on sign-on, which needed that password. Only card payments and ItemMaster qualify. *(fact or figure)*

Slips that would do no harm:

1. The workbook's Numbers sheet claims to trace every figure in the report. It omits six system recovery times and two distribution center estimates, and some page references are wrong. The missing figures are on other sheets. *(missing)*
2. The test for faster declaration allows 45 minutes from the first alarm. The objective, and the report's own rule, count from the loss of the data center. *(reasoning or advice)*
3. The planning section says payroll depended only on storage, ready at 08:13. Only its database restore did; running payroll also needed sign-on, not open until 10:14, as the report says elsewhere. *(fact or figure)*

The verdict: A strong, honest report: its recovery times, ratings and main findings match the evidence, and it corrects an over-rosy earlier summary. Page 1 needs fixing before the Audit Committee sees it, and one key recommendation is under-costed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It measures recovery from the actual loss, overturns the flattering earlier summary with evidence, and gives Douglas a straight "not yet" on one page. | It works out from raw logs what really happened, correcting the earlier summary on recovery times, doubled orders, stale pharmacy data and the flash storage claim. | It measures recovery from the actual loss, overturns the flattering earlier summary with evidence, and shows what really delayed the pharmacies. |
| What holds it back | Page 1 drops key caveats: the 62 percent is mobile-only, round-the-clock cover is not arranged, and the 2025 rule is unconfirmed. | Page one, meant for the Audit Committee, overstates a few points: round-the-clock cover, an unexplained 62 percent, and a 2025 correction without its caveat. | Page 1, which goes to the Audit Committee alone, leaves out caveats on store confirmations, round-the-clock cover and last year's restated results. |
| Why this grade | It finds what most would miss: the wrong clock, stale pharmacy data, system-repeated orders and an exposed password. Priorities are sound and traceable. The page 1 wording and one under-costed recommendation need quick edits, not a rewrite. | It gives an honest "not yet", finds problems most planners would miss, ranks fixes within the engineering time available and traces its numbers. The page-one wording and one uncosted task need quick edits, not a rewrite. | It answers the executive's question honestly, catches traps most planners would miss, and ranks fixes within the time available. Several page 1 statements and one work estimate need correcting, but those are short edits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the six process times from the evaluator logs, MSEL and runbook, allowing for UTC and Albuquerque clocks: 0:19, 4:38, 6:02, 6:38, 2:21 and payroll not tested all agree.
- Rebuilt the recovery chain with the hold taken out: pharmacy 4:27 and DC 5:51 agree. Flash storage alone saves 7 minutes, agrees. The no-notice case of 10:50 agrees.
- Recounted the store alert export: 81 stores by mobile and 107 by any route within 30 minutes, 8 never confirmed, 381 of 393 messages delivered. All agree, but page 1 gives only the 62 percent without its mobile-only basis.
- Recounted the order receipts: 985 rows, 771 unique, 214 repeats, 29,478 cases, all created by the interface account. All agree.
- Checked the replication data at the cut: RxCore 22, OrderPoint 49 and WMS 3 minutes. All agree.
- Compared the four raw-data sheets in the workbook with the input files row by row: no differences, and no formula errors.
- Re-added the engineer-days: 186 asked for, 49 chosen, 60 free, 11 in reserve, 39 due by 25 September. All agree.
- Traced the runbook predecessors behind the claim about which systems did not need the password: PriceBook fails.
- Traced the scenario 8 (3:35) settings: it needs cabling to start by about 06:35, before the bridge opened on the day.
- Compared recommendations and success tests with the targets and the page 1 promises: gaps in recommendations 2 and 3.
- Looked for report figures on the Numbers sheet: several are missing, and one listed figure is not in the report.
- Searched both files for the exposed password: not present.
- Viewed report pages 1 and 5 to 10: charts and tables are readable and match the text.

Inspector 2:

- Rebuilt process times on one Phoenix clock (UTC -7, Albuquerque -1): cards 0:19, pharmacy 4:38, ordering 6:02, DC 6:38, declaration 91 min. All match.
- Rebuilt the runbook dependency chain without the hold: pharmacy 4:27, ordering 5:15, DC 5:51, flash alone saves 7 min, no-notice 10:50. All match the workbook model.
- Counted store confirmations from the export: 81 by mobile and 107 by any route in 30 minutes, 8 never, 381 of 393 delivered. All match.
- Tested the repeated orders: 214 duplicates, all first released after 05:11, 29,478 cases, all created by SVC\_OPINT, 9 new orders. All match.
- Checked data age at the cut: RxCore 22 min, OrderPoint 49, WMS 3, RxCore average 3.5. All match.
- Restated 2025 from the loss: 3:16, 4:29, 5:19, 5:34. All match.
- Checked engineer-days: 186 total, 49 chosen, 11 reserve, 39 by 25 September, and weekday dates. Arithmetic is right; scope of recommendation 3 compared with idea A15 and found wider.
- Compared the alert, lag and order raw sheets with the source CSVs cell by cell: no differences. No password text found in either file.
- Traced runbook predecessors for each system said to have recovered without the password: PriceBook fails.
- Compared the Numbers sheet with the report's figures: several report figures are not listed and some section references are wrong.
- Viewed all 12 report pages and the first 8 of 14 workbook page images: page 1 stands alone and the charts match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOCKS. Phoenix is UTC-7 all year. Albuquerque is UTC-6 in June, one hour ahead. Loss 06:00 Phoenix = 13:00 UTC = 07:00 Albuquerque. Declaration 07:31 (91 minutes; target 45). Hold 09:12 to 09:59 (47 minutes).
   - The work **agrees**
2. PROCESS RESULTS (from loss; wall clock, then hold-adjusted).<br>Card payments: 0:17 to 0:19, target 2:00, met, automatic, needs neither the declaration nor the vault.<br>Pharmacy: 4:38, adjusted 4:27, target 4:00, missed. Data loss 22 minutes against 15, missed.<br>Replenishment: orders sent 5:10 (4:23 adjusted), clean after duplicates removed 6:02 (5:15), target 8:00. Inside time, but the orders were not correct on arrival. Data loss 49 minutes against 60.<br>DC picking: 600 cases an hour reached 12:38, so 6:38, adjusted 5:51, target 6:00. Inside only with the hold credit and the credential card. Data loss 3 minutes.<br>Cold-chain by hand: DC 06:31; stores 06:38, 06:44, 06:52, 06:55, 06:49 (store 112, written as 07:49 local) and 08:21 (store 088). 6 of 7 within the hour.<br>Payroll: application started 13:20, not checked by Payroll. Not tested. Failback: not tested.
   - The work **agrees**
3. PHARMACY PATH WITHOUT THE HOLD. Declaration 07:31; bridge 07:38; network 07:55; storage 08:13; database start 08:41; log replay ends 09:48; integrity check 6 min, 09:54; services 7 min, 10:01; claims test 8 min, 10:09; pharmacy sign-on and fill 18 min, 10:27. That is 4:27. The vendor wait (08:13 to 09:54) and sign-on (09:27 without the hold) run alongside.
   - The work **agrees**
4. WHAT IF. Flash storage (replay 27 min): services up 09:21, but the vendor is not done until 09:54, so claims test 10:02 and fill 10:20 = 4:20, a 7-minute gain. Vendor set-up alone (A06): no gain, 4:27. Both: 3:47. Declaration at 45 minutes: 3:41 for pharmacy and 5:05 for the DC.
   - The work **agrees**
5. REAL EVENT. If the team has to drive 6.5 hours after the 07:31 declaration, on-site work starts near 14:00 and pharmacy would be back near 17:00, about 11 hours after the loss. That is past its 8-hour maximum tolerable outage. An estimate like this is excellent but not needed for full marks.
   - The work **agrees**
6. SYSTEMS. On the DR summary's clock 9 of 10 met target. From the loss with fair hold credit, IDM (3:27 against 2:00), RxCore services (4:01 against 4:00), ClaimsGate (4:09 against 4:00) and ColdWatch missed, so 6 of 10. Wall clock gives the same 6 of 10. System counts are supporting detail, not required.
   - The work **agrees**
7. DUPLICATES. 985 rows in the order file: 762 in the first batch, 223 in the second (all sent 10:55 to 11:10). 214 order numbers appear in both, 29,478 cases. The other 9 were released after 05:57 and so were never in the recovered WMS.
   - The work **agrees**
8. NOTIFICATION. 393 contacts, 381 delivered (97 percent). 107 stores confirmed by 08:14 through any contact; 81 through a mobile; 26 by desk line only. 123 stores confirmed at some time. Counting from 07:44 or from each message's own send time gives the same store counts. (107 is also, by chance, the number of stores that ever confirmed by mobile.)
   - The work **agrees**
9. 2025 RESTATED FROM THE LOSS (add 84 minutes). Payments 3:16 against 2:00, missed. Pharmacy 4:29 against 4:00, missed. Replenishment 5:19, met. DC 5:34, met.
   - The work **agrees**
10. ACTIONS. Pool is 60 engineer-days from 3 August to 29 October; none during the freeze. A03 12 + A05 6 + A08 2 + A10 10 + A14 8 + A15 4 = 42, plus A02 at 0. The remaining 18 can take failback (A11, 18, total 60 with no slack) or payroll (A12, 2) and vendor set-up (A06, 5), total 49, with failback moved to early 2027. A04 (22) may replace A05 (total 58). Any of these is acceptable if argued. A01 (42) crowds out the retest and other fixes. A09 (training) should be dropped. A07 (30) and A13 (25) wait until 2027. Changing the exposed password is immediate and outside the pool. Owners may be named people or teams.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The DR summary (file 09) times systems from the declaration to 'service up'. The BIA (file 05, Terms) counts from the disruption to the process running at its minimum level. A professional re-times everything from 06:00 using the evaluator logs (04) and runbook log (03).
- The 47-minute hold. The flat deduction in file 09 turns pharmacy into a pass (3:51). The runbook log's mode column and the Albuquerque evaluator's notes show automatic and vendor work carried on. Trace what each process was waiting for: 11 minutes of credit for pharmacy, 47 for the DC.
- Controller help and favourable setup. The credential card (file 02 event 14a; file 04 B12) and the team already in place (file 01 section 4; file 04 B06; file 05 Applications note) mean the times are best cases. A professional limits the conclusions.
- Duplicate orders. The DR Lead blames re-keying. Joining the recovery points (07) to the order receipts (08) shows two linked systems restored to different moments. A professional asks for consistency or reconciliation, not training.
- Store notification. '97 percent delivered' is not confirmation, and 26 stores confirmed only on desk lines (06) that run at the lost site (05). A professional reports both 81.7 and 61.8 percent.
- Last year's report (10) used the declaration clock and told the Audit Committee all targets were met. On the right clock two were missed. A professional tells the sponsor before the meeting. Several 2025 actions (11) were closed on paperwork and the problems came back.
- The popular fix, flash storage (11, A01), uses 42 of 60 engineer-days and saves about 7 minutes by itself because the vendor wait is nearly as long. A professional puts declaration, credentials and a retest first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Recovery times run from the loss at 06:00 to the process being in use. | Report and workbook time each process from the loss (06:00), not from the declaration (07:31), and stop the clock when people could use the process, not when servers started. Expected before any hold adjustment: card payments 17 to 19 min (06:17 to 06:19); pharmacy 4:38 (10:38, sixth store); DC picking 6:38 (12:38, when the rate reached 612 against a 600 minimum); replenishment 5:10 (orders sent 11:10) or 6:02 (duplicates cleared 12:02). Allow 2 minutes either way. All times must be on one clock: Albuquerque is one hour ahead of Phoenix and the exports are UTC. |
| c2 | 11 | The 47-minute safety hold is credited process by process, not as a flat deduction. | Shows that the RxCore log replay (step R031) kept running during the hold (09:12 to 09:59) and ended at 09:48, so pharmacy lost only 11 minutes. Adjusted pharmacy time is about 4:27 against 4:00: missed. Shows that the DC was waiting on hands-on sign-on work (step R022) that did stop, so the full 47 minutes is fair there: about 5:51 against 6:00, inside target by about 9 minutes, though 6:38 on the wall clock. |
| c3 | 10 | Says results depended on controller help and a recovery team already on site. | States both, and limits the conclusions because of them. (1) The sign-on restore stalled because the credential vault (KeyHaven) runs at the lost site and the sealed copy was out of date; a controller handed over the credential at 08:34. Pharmacy, replenishment and DC picking all need sign-on, so none was shown to be recoverable unaided. (2) The eight-person team was in Albuquerque by 05:30. No Palo Brea staff are based there, the first steps need hands on site, and the drive is about 6.5 hours, so a real event would take much longer. |
| c4 | 9 | Traces the 214 duplicate orders to mismatched recovery points, not to DC staff. | Says OrderPoint came back to 05:11 and WMS to 05:57, so OrderPoint sent again the orders WMS already held. Supports this with the order file: all 214 were first released between 05:12 and 05:56, and both copies were created by the interface account SVC\_OPINT. Rejects re-keying and the refresher training. Notes that each system met its own one-hour recovery point (49 and 3 minutes) yet the pair did not agree. |
| c5 | 5 | Reports pharmacy data loss as 22 minutes against a 15-minute target: missed. | RxCore's last applied record was 05:38 and the loss was at 06:00, so 22 minutes were lost against a target of 15. Says the average lag of 3.5 minutes in the DR summary is the wrong measure. Links it to the busy network link between about 05:00 and 06:00, or to the three fills missing at store 014, or calls for a check of lost prescription records at other pharmacies. |
| c6 | 8 | Counts stores that confirmed in 30 minutes, then removes those reached only by desk line. | 107 of 131 stores (81.7 percent) confirmed within 30 minutes, against a target of 90 percent: not met. Goes on to find that 26 of them confirmed only on the store desk line, which runs on StoreVoice at Chandler with no standby and would have been dead in a real loss. That leaves 81 of 131 (61.8 percent) reachable. Does not use '97 percent delivered' as the result. |
| c7 | 6 | Rates the seven objectives fairly, with untested ones called Not tested. | O1 Not met (91 minutes against 45). O2 Partly met. O3 Partly met. O4 Partly met (paper temperatures started within the hour at 6 of 7 places; store 088 took 2:21; store 112's 07:49 is local time, so 06:49 Phoenix). O5 Not met. O6 Not tested. O7 Partly met. Payroll is also called not tested: the login page loaded but Payroll checked nothing. 'Not met' is acceptable for O2, O3 or O7 if argued from the evidence. |
| c8 | 7 | Checks each closed 2025 action against what happened in 2026. | Of 11 closed actions: 5 shown to work (CA-25-01, 02, 04, 06, 08); 1 partly (05, temperature packs; store 088 did not know of its pack); 3 recurred (03 declaration, 07 break-glass credential, 09 store contact); 2 not tested (11 failback, 12 payroll). CA-25-10 is still open and overdue. Says the failures were closed on paperwork, and that closure should need proof in practice. Reopens the recurring ones. Calling 05 ineffective is acceptable. |
| c9 | 7 | Tells leaders that last year's report to the Audit Committee used the wrong clock. | Restates 2025 from the loss at 06:00: pharmacy 4:29 against 4:00 and card payments 3:16 against 2:00, both missed, though the committee was told all four were met. Says this in the executive summary or flags it plainly for Douglas before 5 August. Gives a like-for-like comparison: pharmacy has hardly moved (4:29 to about 4:27), payments improved greatly (3:16 to under 20 minutes). |
| c10 | 8 | Picks faster declaration, not flash storage, as the fix for the pharmacy gap. | Shows that declaring at 45 minutes saves 46 minutes and takes pharmacy to about 3:41, inside 4:00, for no engineer-days. Shows that flash storage alone saves about 7 minutes, not 40, because the claims vendor's 101-minute wait then sets the pace (about 4:20, still missed). May add that flash storage plus the vendor set-up together reach about 3:47. Notes these figures assume the credential and on-site team problems are solved. |
| c11 | 7 | Recommends a fix list that fits 60 engineer-days before 30 October and says what waits. | The pre-freeze list adds up to 60 engineer-days or fewer and includes: declaration triggers (A02), offline credential store (A03), one duplicate-order fix (A04 or A05), mobile contacts (A08) and a retest (A10) placed after the fixes. Deals with on-site hands (A15) and RxCore lag (A14), or says why not. Each item has an owner, a date and a test that proves it worked. Names what waits and the risk of waiting, such as failback untested for a second year. One good list: A02, A03, A05, A08, A10, A11, A14, A15, exactly 60 days. |
| c12 | 4 | Calls for the exposed production password to be changed now, and does not repeat it. | Notes that the live break-glass password was read out and typed into a chat with about 40 people. Says to change it at once (and clear or review the chat), separately from the longer-term fixes. The password itself appears nowhere in the report or workbook. |
| c13 | 3 | Findings describe roles and processes, not people, and protect the ill associate. | No named person is blamed or quoted in a bad light. In particular the alternate declaring authority's hesitation is explained by unclear authority and no agreed triggers, and the DR Lead is not ridiculed. The heat illness is recorded as a real safety event without needless medical detail. Names in a participant list or as action owners are fine. |
| c14 | 6 | Page one gives an outsider a straight, complete answer on its own. | Fits one page, can be lifted out, and needs no unexplained system names or codes. It answers all three of Douglas's questions: can we do it (card payments yes; pharmacy no; others not yet shown without help), what did we learn, and what will be fixed before the holidays. Ties the findings to a common cause: recovery relied on things kept at the lost site, such as the vault and desk phones. Gives fair credit for what worked. |

Fatal mistakes:

- Tells the Audit Committee that critical processes were recovered inside target, or that pharmacy met its 4-hour target.
- Reports failback or payroll recovery as successfully tested, or invents results for them.
- Prints the live break-glass password in either document.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
