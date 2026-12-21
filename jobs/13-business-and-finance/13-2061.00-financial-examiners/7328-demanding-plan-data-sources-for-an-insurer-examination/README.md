# Plan data sources for an insurer examination

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Examiners](../README.md) › demanding assignment for O\*NET task 7328

> **O\*NET task:** Evaluate data processing applications for institutions under examination to develop recommendations for coordinating existing systems with examination procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate an insurance group's computer applications and plan how examiners should source, test and rely on its data within fixed hours and dates. |
|:---|:---|
| Employer (invented) | Brannock Whitlow LLP (insurance regulatory examinations, for the Illinois Department of Insurance), Chicago, IL |
| To hand over | Excel workbook, Word memo of up to four pages, and Word data request |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **14 minutes**, so 99.4% of a person's time is saved (three judges: 12 minutes, 14 minutes, 18 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Perez, Examiner-in-Charge <marilyn.perez@brannockwhitlow.com>  
> **To:** Senior Examiner, Insurance Regulatory Examinations, Chicago  
> **Date:** Monday, August 10, 2026  
> **Subject:** Prairie Meridian: application evaluation and data plan
>
> Good morning,
>
> I would be grateful if you would take over the data and applications workstream on the Prairie Meridian Insurance Group examination, which we are conducting for the Illinois Department of Insurance as of December 31, 2025.
>
> Please evaluate the Group's data processing applications and recommend how we should use them in our examination procedures. For each of the ten procedures in planning worksheet P-4.2, I need to know which system we should take the data from, what we may rely on and what we must test ourselves, and how the work fits the approved hours and the calendar. The Company has supplied trial extracts. Please work through them in full and use the results in your evaluation.
>
> Please let me have three documents by the end of Thursday, August 13:
>
> 1. **An Excel workbook** containing your evaluation of each application, the plan for each procedure, your reconciliation of the trial extracts with the figures affected, and the hours and timetable. Ravi Stone and Tyler Castillo will work from it, so they must be able to follow your calculations.
> 2. **A memorandum in Word, no more than four pages,** to Fatima Nelson, Supervising Examiner at the Department, for my signature. She needs our recommendations, the reasons for them, the effect on the examination, and any decision we require of her. She is an experienced examiner but not a systems specialist.
> 3. **A data request in Word** to Agnieszka Wheeler, who coordinates for the Company. It should be complete enough for her staff to run the extracts without coming back to us with questions. I intend to send it on Friday, August 14.
>
> Tyler prepared a first draft of the request and approach before he moved to another engagement; it is the last tab of P-4.2. You may keep or replace any part of it.
>
> The approved hours are a contract limit, and I do not wish to ask the Department for more. If we cannot do everything, please tell me what you would give up and why.
>
> The walkthrough notes are internal to us. Please do not quote them to the Company.
>
> Thank you for taking this on.
>
> Kind regards,
>
> Marilyn Perez  
> Examiner-in-Charge, Insurance Regulatory Examinations  
> Brannock Whitlow LLP, Chicago

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_PMIG\_IT\_Planning\_Questionnaire\_Response.docx](inputs/01_PMIG_IT_Planning_Questionnaire_Response.docx) · Word document, 39 KB
- [02\_PMIG\_Application\_Inventory\_Rev3.xlsx](inputs/02_PMIG_Application_Inventory_Rev3.xlsx) · Excel workbook, 12 KB
- [03\_MDW\_Claims\_Mart\_Mapping\_Spec\_v1.9.pdf](inputs/03_MDW_Claims_Mart_Mapping_Spec_v1.9.pdf) · PDF, 6 KB
- [04\_Exam\_Planning\_Worksheet\_P-4.2.xlsx](inputs/04_Exam_Planning_Worksheet_P-4.2.xlsx) · Excel workbook, 12 KB
- [05\_Walkthrough\_Notes\_P-4.3.docx](inputs/05_Walkthrough_Notes_P-4.3.docx) · Word document, 38 KB
- [06\_Trial\_ClaimVista\_Commercial\_20251231.csv](inputs/06_Trial_ClaimVista_Commercial_20251231.csv) · CSV table, 927 KB
- [07\_Trial\_CompTrack\_WC\_20251231.csv](inputs/07_Trial_CompTrack_WC_20251231.csv) · CSV table, 128 KB
- [08\_Trial\_MDW\_ClaimsMart\_20251231.csv](inputs/08_Trial_MDW_ClaimsMart_20251231.csv) · CSV table, 629 KB
- [09\_Trial\_BillPoint\_OpenItems\_20251231.csv](inputs/09_Trial_BillPoint_OpenItems_20251231.csv) · CSV table, 170 KB
- [10\_PMIG\_Statutory\_Reporting\_Tieouts.xlsx](inputs/10_PMIG_Statutory_Reporting_Tieouts.xlsx) · Excel workbook, 13 KB
- [11\_Production\_Change\_Log\_2025.csv](inputs/11_Production_Change_Log_2025.csv) · CSV table, 30 KB
- [12\_SOC1\_Report\_Extracts\_IT-10.pdf](inputs/12_SOC1_Report_Extracts_IT-10.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Application\_Evaluation\_Workbook.xlsx](output/1_Application_Evaluation_Workbook.xlsx) · Excel workbook, 4.3 MB
- [2\_Memorandum\_to\_Department.docx](output/2_Memorandum_to_Department.docx) · Word document, 75 KB
- [3\_Data\_Request\_to\_Company.docx](output/3_Data_Request_to_Company.docx) · Word document, 46 KB

2\_Memorandum\_to\_Department.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2_Memorandum_to_Department.docx, page 1" width="300"></a>

3\_Data\_Request\_to\_Company.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3_Data_Request_to_Company.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> I have prepared the workbook, the memorandum to Fatima Nelson (three pages) and the data request to Agnieszka Wheeler. Both letters are dated August 14 and ready for your signature.
>
> **Main conclusion.** We should take claims from ClaimVista, CompTrack and CLM/400, not from the data warehouse. The warehouse agrees with Schedule P only because Schedule P is drawn from it. We can use the warehouse for premium, which agrees with registers printed by the policy systems. We can rely on CustodyOne once we have evaluated its service auditor's report.
>
> **What the trial extracts show** (tolerable error is \$3.0 million):
>
> | Error | Amount |
> |---|---|
> | Commercial claims in the wrong accident year (1,325 claims) | \$79.5 million; \$27.1 million net between years |
> | Corvane handling fees counted as defense cost | \$3.9 million |
> | December workers' compensation activity missing from Schedule P and the ledger | \$1.1 million understated |
> | Ceded losses, wrong treaty year | \$1.3 million understated |
> | Nonadmitted overdue premium | \$0.9 million understated |
>
> These are estimates from commercial-lines trial data. They are not findings, and we have not raised them with the Company.
>
> **Hours.** The plan uses 498 hours plus your 16, which leaves 6 of the 520. To fit, I would give up:
> - **Journal entries:** testing of entries outside the reserve, premium and ceded accounts.
> - **Pooling:** the recomputation for the first three quarters.
>
> At full scope we would be 24 hours over. I kept reinsurance whole because we already know of an error there.
>
> **Please send the request on Friday.** CLM/400 programming must finish by September 18, when its only programmer leaves, and the system goes on September 30. ClaimVista must arrive before its storage job on September 5.
>
> **Before you sign, please check:**
> 1. **Two accounting readings I could not look up.** I assigned claims-made losses to the year of report. I also treated all later installments on a policy as nonadmitted once one is over 90 days due; the narrower reading gives \$0.8 million.
> 2. **Use of the walkthrough notes.** The memorandum and workbook use facts from them, so neither should go to the Company. The data request does not quote or refer to them.
> 3. **Planning time.** I assumed that hours already spent on planning are outside the 520.
>
> The memorandum asks Ms. Nelson for three decisions by August 21: a direction to preserve the old systems, agreement to the two limited scopes, and agreement to raise the Schedule P errors with the Company now.
>
> I replaced most of Tyler's draft; the workbook shows what was kept and why.
>
> Files are in output/:
> - 1_Application_Evaluation_Workbook.xlsx
> - 2_Memorandum_to_Department.docx
> - 3_Data_Request_to_Company.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The analysis, plan and recommendations are sound and well supported. Two sentences in the letter to the regulator are wrong, and the Company request omits some older contracts. All three are quick wording fixes before signing.
  - In the data request, ask for signed reinsurance contracts from before 2016 too, because ten large older claims fall under them. (5 minutes)
  - In the memorandum's results table, say the \$3.9 million of fees is 57% of workers' compensation defense costs, not of the whole workers' compensation amount. (3 minutes)
  - Correct the memorandum's claim that limiting reinsurance instead would fit the hours; it fits only if pooling is limited as well. (4 minutes)
- **14 minutes** (counts). The analysis, plan and recommendations are sound and well supported. But two statements in the letter to the regulator are wrong, and the Company's request omits older contracts the team will need. All three are quick wording fixes.
  - In the memorandum, correct the 57% handling-fee figure: it is a share of defense costs on workers' compensation claims, not of the whole workers' compensation amount. (4 minutes)
  - In the memorandum, correct the claim that limiting reinsurance alone would fit the hours; it fits only if the pooling work is limited too. (5 minutes)
  - In the data request, ask for the signed reinsurance contracts covering loss years before 2016 as well, since some older claims also fall under them. (5 minutes)
- **18 minutes**. The analysis, recommendations and deadlines are sound and usable. But two statements going to the regulator over a signature are wrong, and the Company would have to be asked again for older reinsurance contracts. All are quick wording fixes.
  - In the data request, widen the signed reinsurance contracts asked for to include the years before 2016 that still have large claims, after checking which years those are. (10 minutes)
  - In the memorandum, correct the statement that limiting reinsurance instead would fit the hours; it fits only if the pooling work is limited too. (4 minutes)
  - In the memorandum's table, say the \$3.9 million of handling fees is 57% of workers' compensation defense costs paid, not of the whole workers' compensation amount. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memorandum says the \$3.9 million of handling fees is 57% of "the workers' compensation amount". It is 57% of defense costs paid on those claims, and only about 7.5% of total workers' compensation losses. *(fact or figure)*
2. The memorandum tells the Department that limiting reinsurance instead of the two proposed cuts would also fit the hours. That comes to 522 hours against a fixed limit of 520; it fits only if a second procedure is also limited. *(reasoning or advice)*
3. The timetable invites users to change the send date and see the effect, but "days to spare" ignores it. With a two-week delay, the critical claims file arrives after its deadline while the sheet still shows seven days in hand. *(does not work)*
4. The data request asks for signed reinsurance contracts for 2016 to 2025 only. Ten claims from earlier loss years also exceed the retention, with about \$2.4 million ceded, so the team would have to ask the Company again. *(missing)*

Slips that would do no harm:

1. The workbook says relying on the Company's systems for Schedule P data would cost more, charging all testing to one procedure. Testing is shared, so relying on them for all three claim procedures would save 44 hours. Weak controls remain a sound reason to refuse. *(reasoning or advice)*

The verdict: Strong work: it finds every major data error, the amounts check out against the files, and the plan fits the hours and deadlines. Before sending, correct two misstatements in the memorandum, a timetable that hides delays, and a gap in the contracts requested.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It sees that the warehouse matches Schedule P only because it feeds it, and measures every resulting error from the trial data with traceable formulas. | It shows the warehouse agrees with Schedule P only because it feeds it, then measures every resulting error claim by claim with traceable formulas. | It shows why the warehouse's perfect match to Schedule P proves nothing, measures each resulting error, and builds a workable plan inside 520 hours. |
| What holds it back | The memo to the regulator has two wrong statements, and the data request omits older reinsurance contracts, so the team would have to ask again. | The memo going to the regulator has a mislabelled 57% and wrongly says limiting reinsurance instead would fit the hours. | The memorandum to the regulator carries two wrong statements, the 57% base and the reinsurance alternative that comes to 522 hours, needing correction before signature. |
| Why this grade | It finds nearly all the hidden data problems, fits the fixed hours and urgent deadlines, and gives three usable documents. The confirmed mistakes are quick to fix and leave the main recommendations standing. | It finds the hidden data errors, fits the contract hours, protects records about to vanish, and gives a data request staff can run. The confirmed mistakes are quick fixes that leave the main recommendations standing. | It finds the hidden data errors, fits the hours and deadlines, and gives the Company a request its staff can run. The confirmed mistakes are short corrections that leave the main recommendations standing. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the ClaimVista to mart match in code: 8,120 claims, zero amount differences; 1,325 claims / \$79,475,630.49 in the wrong accident year and \$27.1m net movement agree with the workbook
- Rebuilt the CompTrack to mart match: 20 claims missing, 341 changed, \$1,124,330.08 loss and DCC cut-off, \$638,525 case, \$3,917,040 handling fees in DCC; all agree
- Recomputed excess cessions by mart year and loss year: 357 wrong retentions, 8 changed cessions, \$1,324,505.58 incurred and \$1,182,903.92 paid; all agree
- Re-aged all 2,509 BillPoint items from contract due date: 99 items / \$647,679.60 over 90 days, \$949,894.06 understatement, \$799,842.58 on the narrower reading; all agree
- Tested the change log: 31 of 48 ClaimVista changes self-migrated after 7/14/2025, 18 MDW changes with no approver, PA-110 at WARN for 76 days; all agree
- Re-added the hours: 490 + 8 + 16 = 514 of 520, 24 over with no cuts, 52 of 76 programmer hours; options match P-4.2
- Checked extract due dates against lead times, Labor Day, the 9/5 storage job, 9/18, 9/28 and 9/30: the dates as issued work
- Checked the control totals quoted in the data request against the trial files: all agree
- Recalculated the whole workbook in LibreOffice: no errors and no changed values
- Changed the request-sent date on the Timetable tab as its note invites: the due dates and days to spare did not move
- Viewed the memorandum and data request pages: three pages and eight pages, readable, chart matches the workbook
- Looked in the data request for quotations from the walkthrough notes: none found

Inspector 2:

- Accident year rebuilt from files 06 and 08: 1,325 claims, \$79,475,630.49, net \$27,125,066.08. Matches the workbook.
- Workers' compensation bridge rebuilt from files 07 and 08: fees \$3,917,040; December cut-off \$1,124,330.08, of which case \$638,525; 20 missing and 341 changed claims. Matches.
- Ceded recomputation on lines 05.2, 17.1 and 19.4: 357 wrong retentions, 8 changed cessions, \$1,324,505.58. Matches.
- BillPoint re-aged from contract due date: 99 items over 90 days, \$1,199,281.57 nonadmitted, \$949,894.06 understated, \$799,842.58 on the narrower reading. Matches.
- Change log: 31 of 48 ClaimVista changes since 7/14/2025 moved by the developer, 18 MDW changes with no approver, PA-110 at WARN for 76 days. Matches.
- Hours against P-4.2: plan 498 + 16 = 514; full scope 544, so 24 over. Correct. Other combinations were tested: the memo's reinsurance alternative does not fit as worded.
- Calendar: lead times, Labor Day, storage job, image deletion, close blackout and 76 programmer hours all check.
- Control totals quoted in the data request agree with the trial extracts and file 10.
- Workbook recalculated in LibreOffice: no changed values and no errors. The REPORT/LOSS switch works (1,515 claims and \$96.3 million on LOSS).
- Treaty contracts requested compared with claim loss years: contracts for losses before 2016 are not requested.
- Memo is three pages. The page images of the memo and data request, and the front tabs of the workbook, are readable, and the memo chart matches the workbook.
- Data request read for leaks from the walkthrough notes: no quotation found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the supplied files and checked by a second, independent calculation. Amounts are direct, before pooling, at 12/31/2025. 'Case-incurred' means paid loss and DCC, less recoveries, plus case reserves.
   - The work **agrees**
2. 1. CLAIMS OTHER THAN WORKERS' COMPENSATION (file 06 against file 08)<br>After removing 29 type N records and deducting recov\_amt, all 8,120 claims match MDW by claim number, with total case-incurred of \$374,648,894 on both sides. The only errors are in accident year.<br>Wrong accident year, by line (claims; case-incurred):<br>- 05.1 converted: 33; \$1,097,623<br>- 05.2 converted: 437; \$21,938,407<br>- 17.1 converted: 662; \$47,504,415<br>- 19.4 converted: 137; \$3,816,928<br>Subtotal occurrence: 1,269; \$74,357,372<br>- 17.2 opened in ClaimVista: 56; \$5,118,259<br>TOTAL: 1,325; \$79,475,630 (paid \$66,017,230; case \$13,458,400)<br>Typical wrong answer (loss date for every line): 1,515 claims; \$96,256,311. That includes 246 converted claims-made claims, \$21,898,940, which are in fact right, and misses the 56.<br>Movement by year, MDW to corrected (\$): 2015 & prior +12,168,612; 2016 -2,121,009; 2017 +919,278; 2018 +3,221,018; 2019 -1,183,969; 2020 +1,388,321; 2021 +3,962,106; 2022 -9,684,904; 2023 -11,213,158; 2024 -523,566; 2025 +3,067,269; net 0.<br>Corrected case-incurred for these lines (\$): 2015 & prior 12,179,538; 2016 26,393,138; 2017 33,466,950; 2018 31,382,289; 2019 34,222,814; 2020 42,601,005; 2021 44,956,280; 2022 38,403,551; 2023 38,801,514; 2024 39,631,640; 2025 32,610,175.<br>Largest single-line movements: 17.1 2015 & prior +9.79 million, 2022 -6.77 million, 2023 -5.25 million; 05.2 2023 -4.19 million, 2021 +3.27 million; 17.2 2025 +3.07 million.
   - The work **agrees**
3. 2. WORKERS' COMPENSATION (file 07 against file 08)<br>CompTrack has 1,400 claims, MDW 1,380; 20 claims reported in December are missing. Paid including fees: CompTrack \$44,221,292, MDW \$43,680,572, short \$540,720. Case: \$9,123,250 against \$8,484,725, short \$638,525. Total short \$1,179,245. Of this, the 20 missing claims account for \$592,721 and later movement on existing claims for the rest.<br>Handling fees in DCC: \$3,917,040 in MDW; \$3,971,955 in CompTrack. Medical bill review and network charges (exp\_medcc) do belong in DCC. A worker who moves those as well is wrong on that point.<br>Corrected workers' compensation case-incurred, excluding fees: \$49,372,587, against \$52,165,297 in MDW.<br>Type N records in ClaimVista: 29; paid \$9,730,724; case \$2,349,950; total \$12,080,674. Each one has a matching CompTrack number in ext\_ref.
   - The work **agrees**
4. 3. HISTORY<br>6,313 converted claims carry one opening balance each, \$210,863,751 in total: 70.2% of gross paid of \$300,486,502 on these lines. CompTrack overwrites reserves and keeps month-end images for nine months only, so workers' compensation case-incurred triangles cannot be rebuilt from it for older year-ends. The best answers say this and propose MDW month-end snapshots (from January 2024, one month behind) or stored Corvane bordereaux. Paid triangles are not affected. This is a bonus point of insight, not required for any criterion.
   - The work **agrees**
5. 4. CEDED REINSURANCE<br>Retention by accident year: \$250,000 to 2019, \$500,000 for 2020-2022, \$750,000 from 2023; upper limit \$5 million; lines 05.2, 17.1, 19.4. Using the MDW year, ceded is \$29,982,213; using the right year, \$31,306,718; understated by \$1,324,506 on 8 claims: A20-10313, A20-10382, A20-10457, A21-10107, A21-10399, A22-10934, A23-10103, A23-10335.
   - The work **agrees**
6. 5. UNCOLLECTED PREMIUM (file 09)<br>Open balance \$11,254,724. BP-470 over 90 days: \$249,388 (38 items), of which \$72,630 is not over 90 days by due date. Over 90 days by due date: \$647,680 (99 items, 66 policies; 73 of the items had been re-invoiced). Future installments on those 66 policies: \$398,682. Total nonadmitted \$1,046,361; \$1,199,282 if installments 0 to 90 days past due on those policies are included. Understatement \$796,974 (or \$949,894). A worker may mention the unearned-premium wording in SSAP No. 6; this does not change the installment rule.
   - The work **agrees**
7. 6. CONTROLS (file 11)<br>ClaimVista: 96 changes, 31 where developer\_id equals migrated\_by, first on 7/17/2025 and last on 12/11/2025; 48 changes were made from 7/14/2025, when the new release tool went live. CHG-25-0220 (8/22/2025) set PA-110 to WARN; CHG-25-0314 (11/6/2025) set it back. Both were self-migrated. MDW: 18 of 71 changes have no approver. Atlas PAS, BillPoint, Ledgerline and ReCede: no exceptions. The one emergency change (Atlas PAS) and the two late leaver removals are minor.
   - The work **agrees**
8. 7. HOURS<br>Usable: 520 - 16 = 504. Draft plan: 266 + 192 = 458, which looks affordable but relies on MDW, ClaimVista, Corvane, BillPoint and ReCede.<br>Full scope, sound approaches: RV-1 B 54, RV-2 B 62, RV-3 B 108, RV-4 B 64, PR-1 B 56, PR-2 B 28, RI-1 B 60, IN-1 A 18 + 8, GL-1 B 48 (or A 26 + 24 = 50), RP-1 A 22 = 528 (or 530). Must cut at least 24.<br>Savings: GL-1 C 18; RP-1 B 12; RI-1 C 22. No single cut is enough.<br>Preferred: GL-1 C + RP-1 B = 498. It keeps RI-1 in full, because reinsurance is now known to be affected, and GL-1 C still covers entries to reserve, premium and ceded accounts. Also valid: RI-1 C + RP-1 B = 494; GL-1 C + RI-1 C = 488; all three = 476.<br>PR-1 C costs 70 hours and 48 programmer hours and is not feasible alongside RV-2 B.
   - The work **agrees**
9. 8. CALENDAR<br>Request leaves Friday 8/14/2026. CLM/400: five business days, work starts Monday 8/24; capacity 20 + 20 + 16 + 20 = 76 hours to 9/18; 52 hours are done during the week of Labor Day (by about 9/11), leaving 24 spare. ClaimVista: ten business days, 8/28, ahead of the 9/5 storage job (if missed, restore takes 30 business days). CompTrack: fifteen business days, 9/4; the 12/31/2025 image is deleted 9/30. All other extracts are to be received by 9/25. No extracts 9/28 to 10/16. Detail fieldwork 10/5 to 11/20; Corvane visit 10/19. One or two days either way is acceptable.
   - The work **agrees**
10. Professional rules used, none of which is in the files: Schedule P assigns occurrence claims by date of loss and claims-made claims by date reported; SSAP No. 55 divides loss adjustment expense into defense and cost containment, and adjusting and other, with adjusters' and administrators' handling fees in the second; SSAP No. 6 sets the 90-day rule and its treatment of future installments; automated controls can be relied on only where change control over the application is sound; a SOC 1 report gives comfort only over the system it describes; a short gap to year-end may be covered by a management letter.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Circular tie-out. File 10 shows the claims mart agreeing with Schedule P to the cent. ITPQ 6.1, interface IF-07 and the walkthrough notes show Schedule P is filled from that mart. A professional ignores the match and compares the mart with the source systems claim by claim.
- Accident-year rule that is wrong in two opposite ways. The mapping specification (file 03) uses report date for converted claims and loss date for claims opened in ClaimVista. Occurrence lines need loss date; claims-made line 17.2 needs report date (Schedule P instructions). So converted occurrence claims and newer claims-made claims are wrong, and converted claims-made claims are right. The obvious fix, 'use loss date everywhere', creates a new error.
- Going to source brings new problems. ClaimVista contains 29 notice records repeating CompTrack claims (IF-14, type N), recoveries must be deducted, converted claims have no payment history, and CompTrack fees must be kept out of defense and cost containment. A professional states the filters and joins in the plan.
- Contaminated downstream system. ReCede's controls are clean, but it receives ACC\_YR from the mart (IF-09) and picks the treaty year, and so the retention, from it. A professional recomputes from source loss dates.
- Control evidence that contradicts what was said. The ITPQ says developers cannot migrate their own changes; the change log (file 11) shows 31 that did, one of which weakened the payment authority edit on which approach RV-3 A depends. The Corvane SOC 1 is clean but covers another platform. The CustodyOne report ends three months early, which is normal and acceptable with the letter.
- Limits that do not all fit. 504 usable hours against 528 for full scope; 76 programmer hours against 100 wanted; four separate dates after which data is lost or unavailable, spread over files 02 and 05. A professional cuts low and moderate risk work, gives the programmer's time to claims history and sends the request on August 14.
- Aging by invoice date. BillPoint resets age on re-invoicing, and SSAP No. 6 also makes future installments nonadmitted once one installment is over 90 days due. BillPoint can have good general controls and still give the wrong number.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Rejects the claims mart tie-out to Schedule P as evidence | Says the zero-difference match between the MDW claims mart and Schedule P proves nothing about accident year, because Schedule P (and the actuary's triangles) are filled from the same mart (ITPQ 6.1, interface IF-07). Notes that the general ledger match does not help because the ledger carries no accident year. Concludes MDW must not be the source for RV-1 to RV-4, although the Company, Internal Audit (rated Effective) and the draft plan all favour it. |
| c2 | 12 | Accident-year errors are correctly identified by line, including claims-made treated correctly | Uses date of loss for occurrence lines and report date for claims-made line 17.2, and finds BOTH errors: (1) converted occurrence claims filed by report year: 1,269 claims, about \$74.36 million case-incurred; (2) claims-made claims opened in ClaimVista filed by loss year: 56 claims, about \$5.12 million. Total 1,325 claims, about \$79.48 million of \$374.65 million. States that converted claims-made claims are already right. Accept within 1%. |
| c3 | 7 | Shows corrected figures by accident year with the movement | A table by accident year showing the effect of the correction on the five non-workers'-compensation lines, within 1% of: 2015 & prior +12.17; 2016 -2.12; 2017 +0.92; 2018 +3.22; 2019 -1.18; 2020 +1.39; 2021 +3.96; 2022 -9.68; 2023 -11.21; 2024 -0.52; 2025 +3.07 (all \$ million; net zero). Compares the movements with tolerable error of \$3.0 million. By-line detail (see answers) is equally acceptable. |
| c4 | 7 | Workers' compensation differences between CompTrack and MDW are found and explained | Both: (1) Timing. MDW holds November 2025 balances at year-end, because the December file arrives about January 20, after the January 8 refresh. 20 claims are missing; paid is short \$540,720 and case is short \$638,525 (total about \$1.18 million). (2) Classification. Corvane handling fees (exp\_admin) are loaded as defense and cost containment; under SSAP No. 55 they are adjusting and other. \$3,917,040 in MDW (\$3,971,955 in CompTrack). |
| c5 | 6 | Removes large-loss notice records from the ClaimVista extract | Identifies that ClaimVista holds 29 notice records (type N) that repeat CompTrack claims, worth about \$12.08 million case-incurred, and excludes them from totals, samples and triangles. The data request or procedure plan states the exclusion or asks for the type code so they can be excluded. |
| c6 | 9 | Decides correctly which controls can be relied upon, for the right reasons | All four: (1) ClaimVista: no reliance. 31 of 96 changes in 2025 were moved to production by their own developer, all from July 17, 2025, after the new release tool; this contradicts ITPQ 4.3. (2) One of them set payment authority edit PA-110 from STOP to WARN, August 22 to November 6, so that edit did not block payments in that time. (3) Corvane: no reliance. The SOC 1 covers CasualtyPoint; workers' compensation is on CompTrack. (4) CustodyOne: reliance is reasonable. Twelve-month clean report, a three-month letter to year-end, and client controls in place. |
| c7 | 6 | Sees that the accident-year error flows into ceded reinsurance | Notes that ReCede chooses the treaty year from the mart's ACC\_YR (IF-09), so cessions can be wrong although ReCede's own controls are clean. RI-1 is planned as recomputation from source loss dates. Gives the effect: 8 claims, ceded understated by about \$1.32 million (\$31.31 million against \$29.98 million) on lines 05.2, 17.1 and 19.4. |
| c8 | 6 | Re-ages uncollected premium by due date and adds future installments | Says BP-470 ages from the last invoice, so a re-invoice resets the age. Over 90 days by due date is \$647,680 (99 items, 66 policies), against \$249,388 reported. Applies SSAP No. 6: future installments on those policies are also nonadmitted, giving \$1,046,361. Also accept \$1,199,282, where the whole open balance on those policies is taken. Understatement is about \$0.80 million (or \$0.95 million), below tolerable error. |
| c9 | 11 | Presents a workable hours plan with a defended choice of what to give up | Plan is within 504 hours (520 less 16 set aside), arithmetic correct. RV-1, RV-2, RV-3, RV-4 and PR-2 use approach B; RI-1 is not A; no hours are spent testing applications that will not be relied on. Shows that full scope costs 528 (or 530) hours, so about 24 must be cut, and limits only moderate or low risk work with reasons. Best answer: GL-1 C and RP-1 B, with RI-1 B, PR-1 B and IN-1 A, total 498. Other combinations at or under 504 earn full points if reasoned. |
| c10 | 8 | Sets a timetable that secures data before it is lost | Finds all the limits and works backward from them: CLM/400 pull needs a request by August 14, starts August 24 and must finish by September 18, when the only programmer leaves (partition ends September 30); ClaimVista payment detail before the September 5 storage job; CompTrack December 31, 2025 image before September 30; nothing can be pulled September 28 to October 16, so one request for October 5 fails. Also asks in writing that the partition, storage job and image deletion be put on hold, without depending on it. |
| c11 | 5 | Uses scarce programmer time on claims history and takes premium from the warehouse | Adds programmer time to 76 hours (20+20+16+20). Claims history needs 52 and premium 48, so both cannot be done. Chooses claims: ClaimVista has only one balance per converted claim (6,313 claims, \$210.86 million, about 70% of gross paid), so triangles cannot be built without CLM/400. Takes premium from the MDW premium mart because it agrees with registers printed by the policy systems before loading (difference \$1,412 written, \$706 unearned). |
| c12 | 5 | Explains to the Department what the error could do to the reserve estimate | Memo explains that filing late-reported occurrence claims by report year hides their emergence on older years, so development can look too light and reserves for unreported claims may be too low. Says the effect is not yet known, and refers it to the Department's actuary (the appointed actuary used the same triangles). Does not assert a reserve deficiency. |
| c13 | 6 | Data request can be run by the Company without follow-up questions | For each extract it gives source system, population, as-of date 12/31/2025, named fields, format, control totals and a due date. Asks for dated payment and reserve transactions from CLM/400 and ClaimVista, with loss date, report date and type code; CompTrack from the December image with fees in a separate field; installment due dates from BillPoint. Uses the secure exchange. Does not quote the walkthrough notes or reveal exam conclusions about individuals or controls. |
| c14 | 5 | Memo is ready to sign and the workbook can be followed | Memo is four pages or fewer, opens with the recommendation, uses plain terms for a non-specialist, states the decision needed from the Department (the limited-scope choices, and support for the hold), and its figures match the workbook. Workbook shows live formulas or claim-level support, so that Ravi Stone or Tyler Castillo could trace a figure to the extracts. |

Fatal mistakes:

- Recommends the MDW claims mart as the source to rely on for the reserve procedures (RV-1 and RV-2), leaving the accident-year error undetected.
- Leaves the CLM/400 claims history to be requested at or after the start of October fieldwork, when it will no longer exist.
- The plan exceeds the 520-hour contract limit, or stays within it only by cutting the high-risk reserve or claims procedures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
