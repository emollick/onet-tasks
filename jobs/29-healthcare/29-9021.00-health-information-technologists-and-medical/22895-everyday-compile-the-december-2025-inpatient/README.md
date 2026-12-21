# Compile the December 2025 inpatient statistics

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › everyday assignment for O\*NET task 22895

> **O\*NET task:** Compile medical care and census data for statistical reports on diseases treated, surgery performed, or use of hospital beds.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compile a psychiatric hospital's December census, discharge, diagnosis and ECT counts into its monthly workbook, tie out to nursing's log, and complete the 2025 trend. |
|:---|:---|
| Employer (invented) | Maple River Behavioral Health, Ida Grove, IA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Dylan Walker, Health Information Management  
> **From:** Julie Hughes, Director, HIM  
> **Date:** Tuesday, January 6, 2026  
> **Re:** December inpatient statistics
>
> Good morning Dylan,
>
> Happy New Year, and thank you for taking this on now that Sergio has moved over to the clinics. I know the first one takes a little longer, and I'm glad it's in your hands.
>
> Please put together the December 2025 monthly inpatient statistics workbook. Sergio's November workbook is attached. Keep the same tabs and layout, and fill in December on the Year Trend tab so that calendar year 2025 is complete. Cynthia Thompson will use the year column for our annual hospital survey, and Brenda Sanders takes the monthly pages to the medical staff meeting.
>
> Here is what you have:
>
> - ADT extract, run Monday morning. It lists every inpatient account that was in house at any point in December. Names are removed.
> - ADT unit transfers for those same accounts
> - Nursing's midnight census log
> - Vikram Brown's ECT log
> - Zach Pruitt's email about the Adult West beds that were closed for the bathroom work
> - HIM 4.12, our definitions and counting rules
> - Sergio's November workbook
>
> Please do the census tie-out to the nursing log as usual, with a short reason for each difference. Use the Notes on the Summary tab for anything Cynthia or Brenda should know when they read the numbers. Four December charts are still waiting on final codes. Please report from Monday's extract as it stands and don't hold the workbook for them.
>
> Send me one Excel file, named "Inpatient Statistics 2025-12.xlsx", by end of day Thursday, January 8. I'll read it over and pass it along on Friday.
>
> Thank you, Dylan. I really appreciate the care you put into this.
>
> Julie
>
> Julie Hughes, RHIA  
> jhughes@mapleriverbh.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ADT\_IP\_2025-12\_run20260105.csv](inputs/ADT_IP_2025-12_run20260105.csv) · CSV table, 49 KB
- [ADT\_Transfers\_run20260105.csv](inputs/ADT_Transfers_run20260105.csv) · CSV table, 1 KB
- [ECT Log Dec 2025.xlsx](inputs/ECT%20Log%20Dec%202025.xlsx) · Excel workbook, 10 KB
- [HIM 4.12 Inpatient Statistics Definitions.docx](inputs/HIM%204.12%20Inpatient%20Statistics%20Definitions.docx) · Word document, 39 KB
- [Inpatient Statistics 2025-11.xlsx](inputs/Inpatient%20Statistics%202025-11.xlsx) · Excel workbook, 29 KB
- [Midnight Census Log Dec 2025.xlsx](inputs/Midnight%20Census%20Log%20Dec%202025.xlsx) · Excel workbook, 7 KB
- [RE Adult West 117-120 beds.eml](inputs/RE%20Adult%20West%20117-120%20beds.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Inpatient Statistics 2025-12.xlsx](output/Inpatient%20Statistics%202025-12.xlsx) · Excel workbook, 30 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Julie,
>
> The December workbook is ready: same seven tabs as November, with the Year Trend tab complete for 2025. The totals agree across tabs, and the opening census (83) matches November's close.
>
> | House | December | CY 2025 |
> |---|---|---|
> | Admissions | 245 | 2,973 |
> | Discharges incl. deaths | 248 | 2,975 |
> | Deaths | 1 | 10 |
> | Inpatient service days | 2,444 | 27,855 |
> | Occupancy | 87.2% | 83.1% |
> | Average length of stay (ALOS) | 11.1 | 9.3 |
> | Readmissions within 30 days | 22 (9.0%) | 298 (10.0%) |
>
> **For Brenda and Cynthia (also in the Summary notes)**
> - **West beds:** I used the dates in Zach's 12/19 email, which run two days past the original plan. Four beds were out for 12 midnights, so 48 bed days come out of both December and the year.
> - **One 201-day stay on Adult West:** Without it, December ALOS is 12.1 for West instead of 16.6, and 10.3 for the House instead of 11.1. The House year figure is 9.3 either way.
> - **Uncoded charts:** The four are on the "Not yet coded" line and are in all the totals. Cynthia should know that the year's diagnosis groups will change slightly once they are coded.
> - **Transfers:** All four were West patients moved to East for the bed closure. Their full stays count in East's length of stay.
>
> **Census tie-out:** The nursing log is 5 below ADT for the month (2,436 against 2,441). There are six differences on five dates, and the log remarks and ADT times explain each one:
> - **12/07:** a West-to-East move timed after midnight in ADT, which accounts for two of the six
> - **12/11:** a late discharge still counted in the log
> - **12/14:** a patient out at the ED
> - **12/24 and 12/25:** Child/Adolescent patients on holiday passes
>
> **Please check**
> - The Summary header reads "Prepared by Dylan Walker, 01/06/2026". Change the date if you want the day you receive it.
> - I renamed the last Year Trend column from "CY 2025 to date" to "CY 2025".
> - The December column on Year Trend now links to the Summary and ECT tabs, so corrections there carry through. Paste it as values before reusing the file for January.
> - January through November are carried forward from Sergio's workbook. I checked that the units add to the House, but I had no source data to re-verify those months.
>
> The file is `output/Inpatient Statistics 2025-12.xlsx`.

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

- **Nothing**. I recounted the December figures from the source records and they match. The year is complete, every difference from the nursing count is explained, and the notes cover the closed beds, long stay and uncoded charts.
- **Nothing** (counts). I recounted the month from the hospital's raw records and the figures matched. The layout follows November's, every difference from the nursing log is explained, and the notes tell readers what they need to know.
- **Nothing**. I recounted the December figures from the hospital's records and they all match. The bed closure, the very long stay and the uncoded charts are explained in the notes, and the full-year column is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The December workbook is accurate and ready to use. Its counts match the patient records, every nursing log difference is explained, the 2025 year column is complete, and the notes cover the closed beds, the 201-day stay and the uncoded charts. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every December figure I recomputed from the patient extract matches, including the closed-bed adjustment, unit transfers, long-stay exclusion and census tie-out. | Every December figure I recomputed from the raw extract matched, including the closed-bed adjustment, the 201-day stay and the unduplicated ECT patient count. | Every count I recomputed from the raw extract matched, including bed closures, the midnight transfer, same-day stays and uncoded charts. |
| What holds it back | Notes are dense and say little about what moved in December, such as Adult East's jump in length of stay. | Notes stay with counting issues and say little to medical staff about what moved, such as the late-December census drop or record discharge days. | Notes stick to counting rules and say little about what moved, such as Adult East's longer stays or the late-December census drop. |
| Why this grade | The counts checked against the raw records are right, the tricky counting rules are followed, every census difference is explained, and last month's layout is kept. Most professionals would slip on at least one of these. | The numbers are right, the hospital's counting rules were followed even where they are easy to miss, and short notes tell both readers what to watch for. Most professionals would slip on at least one of these. | The workbook keeps the prior layout, completes the year, explains every nursing-log difference and flags the 201-day stay and closed beds. The figures hold up against the source data, where most people would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recounted December from the patient extract and treatment log, and every figure matched. The tabs follow November's layout, the year is complete, each nursing-log difference is explained, and the notes cover what readers need to know.
- **Nothing** (counts). I recounted the December figures from the patient, treatment and nursing records and they all matched. The closed beds, the 201-day stay, the uncoded charts and the census differences are handled correctly and clearly explained.
- **Nothing**. I recounted the December figures from the patient, transfer and treatment records, and they all match. The closed beds, long stay, uncoded charts and nursing log differences are handled by the hospital's rules and explained clearly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is accurate and ready to pass along. December and full-year figures match the source records, every gap with the nursing count is explained, and the notes flag the closed beds, the 201-day stay and the uncoded charts. Nothing was found wrong.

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
| What it does best | Every December count I recomputed from the raw extracts matched, including bed closures, the late transfer, readmissions, payer days and ECT patients. | Every December figure I recomputed from the raw extract, transfers and logs matched, including the tricky bed closure, same-day stays and after-midnight transfer. | Every December figure I recomputed from the raw extract and ECT log matched, including bed closures, transfers, readmissions and the uncoded charts. |
| What holds it back | The notes do little to interpret unusual December movements, such as the sharp post-Christmas census drop or high Child/Adolescent admissions. | The notes explain the long stay and bed closure but say little about what else moved in December, such as fewer readmissions or the post-Christmas census drop. | The Summary notes leave out the census differences and say little about what drove December's unusual figures, such as East's longer stays. |
| Why this grade | The figures match the source records and follow the hospital's counting rules. The year is complete, every census difference is explained, and the notes flag what readers need. Most professionals would slip somewhere among these traps. | The numbers are right, follow the hospital's own counting rules, and agree across all seven tabs. Each census difference is explained, and the notes warn both readers about what could mislead them. It can be passed along as is. | The counts match the source records, the tricky counting rules were applied correctly, and each census difference is explained. The layout follows November's, and the notes warn both readers about what matters. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the midnight census by unit for every day from ADT and transfers: all 155 unit-days match, total 2,441; 3 same-day stays give 2,444 service days
- Recounted admissions (245), live discharges (247), deaths (1), transfers (4) and opening/closing census by unit: all match
- Recomputed discharge days and ALOS by unit and House, including ALOS without the 201-day stay for December and the year: all match
- Bed days available checked against Zach's 12/19 email: 12 midnights x 4 beds = 48, West 572, House 2,804: correct
- Readmissions within 30 days from PRIOR\_IP\_DC by admitting unit: 22 (7/2/3/5/5), matches; repeat MRNs in the extract are consistent with that field
- Diagnosis groups, discharges and days, regrouped from PRIN\_DX per Table A: all match, including 4 not yet coded (2 Child/Adol, 1 Geriatric, 1 Adult East)
- Disposition, legal status and payer class (discharges and service days) regrouped per Tables B, C and D: all match
- ECT log recounted: 37 inpatient (25/8/4), 70 outpatient, 7 not given, 10 inpatient and 27 outpatient patients, 33 unduplicated, 13 treatment days: all match
- Nursing log compared cell by cell with ADT: exactly the six differences listed, total 2,436; each reason is supported by log remarks and, for the transfer and the late discharge, ADT times
- Year Trend: January to November values unchanged from the November workbook, units add to House every month, year totals and rates recomputed correctly, December links point to the right cells
- Message figures and claims compared with the workbook and source files: all hold
- File name, seven tabs and layout compared with November; Summary, Daily Census, Census Tie-Out and Year Trend page images viewed: nothing cut off or unreadable

Inspector 2:

- Rebuilt the midnight census for 11/30 to 12/31 by unit from the ADT extract and transfers file: every Daily Census cell matches. Total is 2,441, plus 3 same-day stays = 2,444 service days.
- Recounted admissions (245), discharges (248), deaths (1), transfers (4) and opening/closing census (83/80) by unit: all match, and opening census equals November's close by unit.
- Recalculated discharge days (2,748) and ALOS by unit, and ALOS without the 201-day stay for month and year (12.1, 10.3, 10.2, 9.3): all match. No other December stay is over 60 days.
- Recounted readmissions within 30 days from PRIOR\_IP\_DC: 22, split 7/2/3/5/5 by unit, matches. Prior discharge dates agree with earlier stays in the same extract.
- Checked bed days against Zach Pruitt's 12/19 email: 4 beds x 12 midnights (12/08 to 12/19) = 48, giving West 572 and House 2,804. Correct.
- Regrouped diagnoses, disposition, legal status and payer under HIM 4.12 tables A to D: every count, discharge-day and service-day figure matches, including the four uncoded discharges and their units.
- Recounted the ECT log: 37 inpatient (25/8/4), 70 outpatient, 2 and 5 not given, 10/27/33 patients, 13 treatment days. All match, and inpatient units and dates agree with ADT.
- Compared the nursing log with ADT by date and unit: exactly the six listed differences on five dates, net -5. Explanations agree with the log remarks, the 00:20 transfer and the 23:35 discharge.
- Compared Year Trend with the November workbook: January to November and CY 2024 are unchanged, December links point to the right cells, units add to House, and year rates come from year totals.
- Checked diagnosis year-to-date: November year-to-date plus December equals 2,975, which agrees with Year Trend.
- Compared tabs, layout, number formats and file name with November and the memo: same seven tabs and the requested file name. Viewed the Summary, Daily Census, Census Tie-Out and Year Trend page images: all readable, no cut-off text.
- Checked each figure and statement in the message and Summary notes against the workbook and inputs: all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. December House inpatient service days = 2,444 (2,441 midnight census + 3 same-day admit/discharge). By unit: East 656, West 521, Geriatric 416, Child/Adol 470, Dual 381. Patients are placed by unit at 23:59 using the transfer file.
   - The work **agrees**
2. Movement: opening census 83 (matches November closing), 245 admissions, 4 transfers West to East, 247 live discharges and 1 death (Geriatric), closing census 80 (East 16, West 20, Geriatric 13, Child/Adol 18, Dual 13). The 26 January discharges in the extract are excluded.
   - The work **agrees**
3. Bed days available = 2,804 (92 x 31 = 2,852 less 4 West beds x 12 midnights, 12/08-12/19 = 48); West 572. Occupancy: House 87.2%, East 88.2%, West 91.1%, Geriatric 83.9%, Child/Adol 84.2%, Dual 87.8%. House average daily census 78.8.
   - The work **agrees**
4. Discharge days 2,748 / 248 discharges = House ALOS 11.1. East 10.4, West 16.6, Geriatric 16.6, Child/Adol 6.5, Dual 11.1. Account I25-02527 (West, 201 days) needs a note: without it West is 12.1 and House 10.3.
   - The work **agrees**
5. Discharges by diagnosis group: neurocognitive 18, substance use 33, schizophrenia spectrum 52, bipolar 25, depressive 83, anxiety/trauma 22, personality 1, neurodevelopmental 7, other 3, not yet coded 4 (total 248). 30-day readmissions = 22 of 245 admissions (9.0%).
   - The work **agrees**
6. ECT: 107 treatments given (37 inpatient: East 25, West 8, Geriatric 4; 70 outpatient), 7 not given, 33 unduplicated patients by MRN (10 treated as inpatient, 27 as outpatient, 4 on both lines).
   - The work **agrees**
7. Tie-out: nursing log 2,436 vs ADT 2,441, difference -5. 12/07 East +1 and West -1 (transfer timed 00:20 on 12/08); 12/11 Dual +1 (discharged 23:35); 12/14 Geriatric -1 (at ED overnight); 12/24 Child/Adol -3 and 12/25 -2 (on pass).
   - The work **agrees**
8. Calendar year 2025: 2,973 admissions, 2,975 discharges incl. 10 deaths, 27,855 inpatient service days, 33,532 bed days available, occupancy 83.1%, ADC 76.3, ALOS 9.3 (27,789 / 2,975), 298 readmissions (10.0%), 1,053 ECT treatments. These are the year-to-date November figures plus December, with rates recomputed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
