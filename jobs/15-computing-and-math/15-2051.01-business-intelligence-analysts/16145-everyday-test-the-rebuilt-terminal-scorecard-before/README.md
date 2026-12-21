# Test the rebuilt terminal scorecard before release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16145

> **O\*NET task:** Conduct or coordinate tests to ensure that intelligence is consistent with defined needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run acceptance tests on a freight carrier's rebuilt monthly terminal scorecard, recalculating every figure from source data, logging defects and recommending whether to release it. |
|:---|:---|
| Employer (invented) | Reedy Fork Motor Freight, Greenville, SC |
| To hand over | Excel workbook of UAT test results (summary, traceability, test cases, defect log, evidence tabs) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket BI-4817: UAT, Terminal Service Scorecard, build 1.0 RC2**
>
> Opened: Tue 03/10/2026  
> Requested by: Beverly Cole, BI Manager  
> Assigned to: Kayla Esposito, BI Analyst  
> Priority: High  
> Due: Fri 03/13/2026, 12:00 noon
>
> Kayla,
>
> Bradley's build of the Terminal Service Scorecard is in UAT. Test it against BRD-0263 v1.2 and tell me whether it can be promoted. Donna Bryant and I decide at the release review on Monday 03/16. If it passes, it replaces the hand-built workbook starting with the March scorecard.
>
> Test the February 2026 output attached. Mason pulled the shipment and claims extracts from the same warehouse load the report reads, so timing will not explain a difference.
>
> Follow BI-STD-07. In particular:
>
> 1. Every numbered requirement in the BRD gets at least one test case.
> 2. Every figure is recalculated from the extracts and compared on all 16 rows. No sampling.
> 3. One defect per root cause. List every affected row with expected and actual values, and be specific enough about the cause that Bradley can fix it without calling you.
> 4. The Summary tab carries a recommendation and the retest scope.
>
> Do not correct the report, and do not change the requirements. If the build and the BRD disagree, the BRD is right. Access and e-mail delivery are Hiroshi's, under IT-22960; leave them out.
>
> Hand over one file: the completed BI-F-12 form with your evidence tabs added, saved as `BI-4817_UAT_Test_Results.xlsx`. Leave my sign-off line and Donna's blank. Bradley will work straight from the Defect Log, and Donna will read only the Summary, so write each for its reader.
>
> Beverly Cole  
> bcole@reedyforkfreight.com
>
> Attachments:
> - BRD-0263_Terminal_Service_Scorecard_v1.2.docx
> - BI-STD-07_Report_Testing_Standard.pdf
> - UAT_Test_Results_form_BI-F-12.xlsx
> - Terminal_Service_Scorecard_2026-02_UAT.xlsx
> - Terminal_Service_Scorecard_2026-01_published.pdf
> - tms_shipments_20260304.csv
> - cargo_claims_20260304.csv
> - scorecard_reference_data.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI-STD-07\_Report\_Testing\_Standard.pdf](inputs/BI-STD-07_Report_Testing_Standard.pdf) · PDF, 4 KB
- [BRD-0263\_Terminal\_Service\_Scorecard\_v1.2.docx](inputs/BRD-0263_Terminal_Service_Scorecard_v1.2.docx) · Word document, 40 KB
- [Terminal\_Service\_Scorecard\_2026-01\_published.pdf](inputs/Terminal_Service_Scorecard_2026-01_published.pdf) · PDF, 5 KB
- [Terminal\_Service\_Scorecard\_2026-02\_UAT.xlsx](inputs/Terminal_Service_Scorecard_2026-02_UAT.xlsx) · Excel workbook, 8 KB
- [UAT\_Test\_Results\_form\_BI-F-12.xlsx](inputs/UAT_Test_Results_form_BI-F-12.xlsx) · Excel workbook, 10 KB
- [cargo\_claims\_20260304.csv](inputs/cargo_claims_20260304.csv) · CSV table, 22 KB
- [scorecard\_reference\_data.xlsx](inputs/scorecard_reference_data.xlsx) · Excel workbook, 12 KB
- [tms\_shipments\_20260304.csv](inputs/tms_shipments_20260304.csv) · CSV table, 1.9 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BI-4817\_UAT\_Test\_Results.xlsx](output/BI-4817_UAT_Test_Results.xlsx) · Excel workbook, 63 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **BI-4817: Terminal Service Scorecard, build 1.0 RC2. Recommendation: do not promote.**
>
> Beverly,
>
> I've completed the BI-F-12 form and added the evidence tabs. All 21 requirements were tested: 10 passed and 11 failed. Five Severity 2 defects and one Severity 3 are open, and BI-STD-07 allows no open Severity 2.
>
> | Defect | Severity | What is wrong | Rows affected |
> |---|---|---|---|
> | D-0263-01 | 2 | Shipments with delay code CR (held at customer request) still count in on-time %. System shows 94.6, down 0.7 from January; it should be 95.7, up 0.4. | 15 |
> | D-0263-02 | 2 | Presidents' Day is counted as an operating day in transit days. System shows 1.75; it should be 1.67. | 16 |
> | D-0263-03 | 2 | Region and System revenue per cwt is a simple average of the terminal values. System shows 24.96; it should be 22.73. | 4 |
> | D-0263-04 | 2 | Six claims (\$1,181) under the old Spartanburg code SPA are dropped. | 3 |
> | D-0263-05 | 2 | On-time of exactly 97.0 shows Yellow instead of Green (Asheville). | 1 |
> | D-0263-06 | 3 | GSP is labelled "Greenville" instead of "Greenville-Spartanburg". | 1 |
>
> **Status and incentives:** Six statuses are wrong, all too low. Five are terminals whose managers' incentive uses the status: Asheville, Greenville-Spartanburg, Knoxville, Charlotte and Charleston. The sixth is the Georgia-Tennessee total.
>
> **What is right:** Shipments, weight, revenue and prior-month on-time % agree on all 16 rows. The extracts match their control totals. For the five Severity 2 defects, applying the suspected wrong rule to the extracts gives the reported figure on every row.
>
> **Retest**
> - **Use February data again.** March has no company holiday, so a March run would look right even if the transit-day defect were not fixed.
> - **Add test values.** No February row sits at exactly 94.0 on-time, and no February record carries the old codes GVL or MCN. The Defect Log lists the values to add.
> - **March scorecard.** If the retest has not passed by the time it is prepared, it should come from the hand-built workbook again.
>
> **Before you file it**
> - The test dates are the ticket's open and due dates; please correct them if testing ran on other days.
> - The tester sign-off is marked as awaiting Kayla Esposito's signature. Your line and Donna's are blank.
>
> The file is `output/BI-4817_UAT_Test_Results.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recalculated figures match the source data, all six faults are correctly found and explained for the developer, every requirement is tested, and the "do not promote" recommendation follows the company's testing standard.
- **Nothing** (counts). Recalculating from the raw data gave the same figures. All six faults are real, clearly explained and listed row by row. The "do not promote" advice follows the testing standard, and the sign-off lines are properly left open.
- **Nothing**. Recalculating the figures from the source files gave the same expected values. All 21 requirements are tested, the six faults are clearly explained for the developer, and the "Do not promote" recommendation follows the company's testing standard.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work rightly advises against releasing the report. It finds all six underlying faults, with correct figures on every row and causes clear enough for the developer to fix. Recalculating from the source data turned up no mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds all six root causes and reproduces each wrong calculated figure from the source data, so the developer knows exactly what to change. | Finds all six root causes and proves each by reproducing the report's wrong figures from the extracts on every row. | It finds all six root causes and reproduces each wrong figure from the raw data, so the developer can fix them without calling. |
| What holds it back | Defect Log cells are dense, with row-by-row values packed into single cells, and the Summary is somewhat long for an executive reader. | Defect Log and Test Cases cells are dense with small text, so some entries take effort to read. | Test Case and Defect Log cells are densely packed with small text, which makes those tabs slow to read. |
| Why this grade | Every requirement was tested on every row, and the figures I rechecked agreed. Causes are proven rather than guessed, the recommendation follows the standard, and it warns that March data would hide the holiday error. Few professionals are this thorough. | My own recalculation matched its expected figures on all 16 rows. It separates the overlapping status faults, gives the developer exact causes, correctly says do not promote, and warns that March data would hide the holiday error. | Every requirement is tested on every row and the figures hold up. It separates overlapping faults, gives the right "do not promote" call, and warns that March data would hide the holiday error. Most testers would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main figures from the source files and they matched on all 16 rows. The six faults are real, clearly explained and fixable from the log, and the "do not promote" recommendation follows the testing standard.
- **Nothing** (counts). I recalculated the report's figures from the source files and they matched the tester's expected values. The six faults are real, separately explained and listed row by row, and the "do not promote" advice follows the testing standard.
- **Nothing**. I recalculated the expected figures from the source files and they matched on all 16 rows. The six faults are real, clearly explained and fixable from the log, and the "do not promote" recommendation follows the testing standard.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The test report correctly advises against releasing the scorecard and traces every wrong figure to six clearly explained causes. Recalculating all 16 rows from the source data matched its expected values, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds all six root causes and proves each by reproducing the report's wrong figures from the raw data on every row. | It finds all six root causes and proves the five serious ones by reproducing the report's wrong figures on every row from the raw extracts. | It finds all six root causes and reproduces each wrong figure from the raw data, so the developer can fix them without calling. |
| What holds it back | The Defect Log and Test Cases tabs pack long text into narrow cells, which makes them dense to read. | Defect Log cells are dense blocks of text, and the Summary is a little number-heavy for an executive reader. | The Defect Log and Test Cases tabs pack long text into narrow cells, which makes them dense to read. |
| Why this grade | Every requirement was tested, every figure recalculated, and the causes proven well enough for the developer to fix them unaided. It also warns that retesting on March data would hide the holiday error, which many testers would miss. | The recommendation is right, every requirement and row was tested, and the figures I recalculated matched. The developer can fix each fault from the log alone, and the retest advice spots traps most testers would miss. | It tests every requirement on every row, separates overlapping faults correctly, and gives a clear "do not promote". It also warns that March data would hide the holiday error, which many testers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Extract control totals recomputed (24,916 shipments, 420 claims, weights, revenue, claimed amounts): all match Ev1 and Extract\_Control
- All numeric columns and status recalculated independently from the CSVs on all 16 rows: expected values in Ev2 and Ev3 agree on every row
- Ev4 reported values compared with the UAT scorecard on all 16 rows: copied correctly
- D-0263-01: leaving CR shipments in reproduces reported on-time % on all 16 rows; 213 CR shipments, all late, and the Ev8 list is complete with correct dates
- D-0263-02: counting 02/16 as an operating day reproduces reported transit days on all 16 rows; 1,639 extra days confirmed, also by row
- D-0263-03: simple average of terminal values reproduces 24.36, 24.63, 25.90 and 24.96; correct values 22.36, 23.23, 22.79 and 22.73 confirmed
- D-0263-04: dropping six SPA claims (\$1,180.51) reproduces reported counts, dollars and ratios; claim numbers and details match the extract
- D-0263-05: AVL is 980/1,010 = 97.03%, shown as 97.0 and Yellow; a 'greater than 97.0' rule reproduces all 16 statuses
- D-0263-06: GSP name checked against the Terminals table; the other 11 names agree
- Six wrong statuses and 15 wrong change values confirmed; prior-month values match the January published PDF
- Header, load date (third operating day), row and column order, number formats and footnotes checked against LAY-1 to LAY-4: Pass results are right
- Population bridge figures (19,156 / 55 / 148; 9 WD / 10 DU; 87 SPA shipments at 116,933 lb; \$303,328 accessorials) confirmed
- Traceability, test case results, defect citations and evidence ranges cross-checked: consistent; 10 requirements pass and 11 fail, 15 cases pass and 13 fail
- Severities, exit criteria and 'Do not promote' checked against BI-STD-07: correct
- Summary, Test Cases and Defect Log pages rendered and read: no clipped or overlapping text; manager and owner sign-off lines are blank
- Message figures and claims checked against the workbook and the extracts: they agree

Inspector 2:

- Extract control totals recomputed (24,916 rows, pounds, linehaul, fuel, accessorial, 420 claims, \$123,034.54): all match Ev1
- All 16 rows recalculated independently from the CSVs for every measure: Ev2 and Ev3 match, including status and change
- Ev4 Reported compared cell by cell with the UAT workbook: no differences
- Prior-month on-time % compared with the January published PDF: 16 of 16 agree, as stated
- D-0263-01 reproduced: leaving CR in gives the reported on-time % on all 16 rows; 213 CR shipments, all late, and the Ev8 list is complete and correct
- D-0263-02 reproduced: counting 02/16 gives the reported transit days on all 16 rows; 1,639 shipments, 33,254 vs 31,615 days; worked examples correct
- D-0263-03 reproduced: the simple average of terminals gives 24.36, 24.63, 25.90 and 24.96; correct values are 22.36, 23.23, 22.79 and 22.73
- D-0263-04 reproduced: six SPA claims, \$1,180.51, with claim numbers, dates and amounts correct; no GVL or MCN records in the extracts
- D-0263-05 and -06 confirmed: AVL shows 97.0 and Yellow, GSP is labelled Greenville; no other status-rule or name errors found
- Population bridge (1,767 / 1,991 / 2,002 / 55 / 148) and claims bridge (211 / 31 / 9 / 10) recomputed: correct
- Summary counts, traceability (10 pass, 11 fail), severities, exit criteria and recommendation checked against BI-STD-07: consistent
- Header, third operating day, row and column order, number formats and footnotes checked against the BRD: pass results are right
- Original form cells and dropdowns compared with the blank BI-F-12: unchanged; manager and owner sign-off lines left blank
- Rendered the workbook and viewed the form tabs and Ev1 to Ev7: text readable, nothing cut off
- Figures and claims in message.md checked against the workbook and inputs: all hold

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook gives a supported promotion recommendation, traces the requirements, documents the defects and provides the requested evidence and retest scope.
- **Muse Ember (Meta): nothing**. The workbook fully supports the do-not-promote recommendation: all requirements tested on all rows, figures recalculated with formula evidence, and each defect is specific enough for the developer to fix and retest.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: Do not promote. Six root causes: five Severity 2 (wrong figures or statuses) and one Severity 3 (wrong label), so the BI-STD-07 exit criteria are not met.
   - The work **agrees**
2. Average transit days (MET-5) is wrong on all 16 rows because the build counts weekdays and ignores the 02/16/2026 company holiday. System should be 1.67, reported 1.75; terminals are 0.08 to 0.11 too high. Counting Monday to Friday reproduces every reported value.
   - The work **agrees**
3. On-time % (MET-6) is wrong on 15 of 16 rows (all but AVL, which has no CR freight) because code CR, added in BRD v1.2, is not excluded. 213 CR shipments stay in the denominator. Correct / reported: System 95.7/94.6; CAE 96.5/95.1; CLT 94.9/93.9; GSP 97.8/96.2; CHS 94.5/93.8; FLO 98.3/97.5; GSO 96.5/95.6; RDU 93.6/92.5; AGS 96.8/95.5; ATL 92.5/91.1; CHA 96.7/95.9; TYS 97.6/96.4; Carolinas West 96.5/95.3; Carolinas East 95.5/94.5; Georgia-Tennessee 94.8/93.6. Change (pts) is wrong on the same 15 rows as a consequence; System should be +0.4, not -0.7.
   - The work **agrees**
4. Status (STA-1) is wrong on six rows. AVL at exactly 97.0 shows Yellow and should be Green: the Green threshold behaves as greater than 97.0 instead of 97.0 or higher, a separate defect. CLT, CHS and Georgia-Tennessee show Red and should be Yellow; GSP and TYS show Yellow and should be Green; these five follow from the CR defect.
   - The work **agrees**
5. Region and System revenue per cwt (ROL-1 / MET-4) is a simple average of terminal values. Correct / reported: Carolinas West 22.36/24.36, Carolinas East 23.23/24.63, Georgia-Tennessee 22.79/25.90, System 22.73/24.96. All 12 terminal values pass.
   - The work **agrees**
6. Claims on legacy code SPA are dropped instead of mapped to GSP (SCP-3): six February claims, \$1,180.51. Correct / reported: GSP 18/12 claims, \$4,272/\$3,092, ratio 0.55/0.40; Carolinas West 51/45, \$13,565/\$12,384, 0.60/0.54; System 159/153, \$45,454/\$44,274, 0.82/0.80. The 87 SPA shipments are mapped correctly.
   - The work **agrees**
7. GSP is labelled 'Greenville'; the terminal reference table says 'Greenville-Spartanburg' (SCP-4, Severity 3).
   - The work **agrees**
8. These pass on all 16 rows: shipments (System 18,953), billed weight (24,451,896 lb), revenue (\$5,558,249) and prior month on-time % (matches the January PDF). Header, order, formats and footnotes also pass. Extract control totals agree: 24,916 shipment rows and 420 claim rows.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
