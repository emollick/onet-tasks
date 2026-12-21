# Normalize February RO data and call the cleaning

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › everyday assignment for O\*NET task 20955

> **O\*NET task:** Monitor and analyze data from processes and experiments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn four months of plant readings on two reverse-osmosis water trains into a monthly performance workbook and report, and decide which train to clean and when. |
|:---|:---|
| Employer (invented) | Tarrant-Mayfield Consumer Products, Jonesboro, AR |
| To hand over | Excel normalization workbook and two-page Word report |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-014630**  
> **Site:** Tarrant-Mayfield Consumer Products, Jonesboro Plant  
> **Queue:** Process Engineering  
> **Requested by:** Folake Valdez, Utilities Manager (folake.valdez@tarrantmayfield.com)  
> **Opened:** Mon 03/02/2026 10:52  
> **Due:** Fri 03/06/2026 noon  
> **Title:** February RO report, and which train gets cleaned
>
> **Description**
>
> Sorry, typing this between meetings. Halvern's contract ended Saturday, so the monthly RO normalization is ours now. I need February done for RO-1 and RO-2 per UT-ENG-014.
>
> Two things back, both on this ticket:
>
> 1. The workbook (.xlsx), set up so we can paste March in and keep going.
> 2. The monthly report (.docx, two pages max). It goes to Joan OBrien and to Pamela Morris in QA.
>
> What I have to decide: feed pressure has been high on both trains since January and RO-2 can't make 120 gpm. Operators say both are fouled and want both cleaned over Easter. I'm not taking both down unless the numbers say so. Tell me which train needs a CIP, if either, and when. There are two slots, Sat-Sun March 14-15 (Lines 3 and 4 are down) and the Easter shutdown, April 3-5. One train per slot. Nothing after that until Memorial Day weekend.
>
> If we are cleaning, say which cleaner goes first and on which stage, and how many pails of each to buy. Storeroom has none. Barbara Hernandez places the order Friday afternoon, and it's five working days to get here.
>
> **Attached**
>
> - PI export, 11/03 to 02/28, 08:00 readings
> - Rounds and events log (Carlos and Gregory)
> - UT-ENG-014 rev 3
> - DS-4100 data sheet and PI tag list
> - Halvern's January summary. Our January percent changes should match theirs.
> - Lab results from the 02/17 samples
>
> Thanks, Folake

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-4100\_RO\_data\_sheet.xlsx](inputs/DS-4100_RO_data_sheet.xlsx) · Excel workbook, 7 KB
- [Halvern\_RO\_summary\_Jan\_2026.pdf](inputs/Halvern_RO_summary_Jan_2026.pdf) · PDF, 113 KB
- [Lab\_COA\_DRA-26-02-1184.pdf](inputs/Lab_COA_DRA-26-02-1184.pdf) · PDF, 42 KB
- [PI\_export\_RO\_2025-11-03\_to\_2026-02-28.csv](inputs/PI_export_RO_2025-11-03_to_2026-02-28.csv) · CSV table, 14 KB
- [RO\_rounds\_and\_events.xlsx](inputs/RO_rounds_and_events.xlsx) · Excel workbook, 15 KB
- [UT-ENG-014\_RO\_Performance\_Monitoring.pdf](inputs/UT-ENG-014_RO_Performance_Monitoring.pdf) · PDF, 125 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RO\_Monthly\_Report\_2026-02.docx](output/RO_Monthly_Report_2026-02.docx) · Word document, 266 KB
- [RO\_Normalization\_Workbook.xlsx](output/RO_Normalization_Workbook.xlsx) · Excel workbook, 965 KB

RO\_Monthly\_Report\_2026-02.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RO_Monthly_Report_2026-02.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RO_Monthly_Report_2026-02.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Folake, I've finished the February workbook and the two-page report for Joan and Pamela.
>
> **Clean RO-2 on March 14-15. Don't clean RO-1.**
>
> | | Permeate flow change | Salt passage change | Reaches Plan | Reaches Limit |
> |---|---|---|---|---|
> | RO-1 | −4.3% | +1.1% | July 18 | Feb 2027 |
> | RO-2 | −11.0% | +16.1% | Already past | **March 20** |
>
> Easter is too late for RO-2. By April 3 it projects past Limit on both flow and salt passage.
>
> **Why pressure is high on both:** mostly cold water, which accounts for about 30 of the 38 psi rise on RO-1. RO-1 has been back at 120 gpm since mid-February. RO-2 is fouled.
>
> **Cleaner:** the low-pH cleaner (LP-3) goes first, on stage 2, which is the reverse of November. RO-2's loss is in stage 2 and looks like calcium carbonate scale. The evidence is strong but not proof; the first acid batch will confirm it.
>
> **Order for Barbara: 3 pails of LP-3 and 2 pails of HP-11.** The third LP-3 pail covers a repeat batch on stage 2. Ordered Friday, it arrives Friday March 13, the day before the cleaning, so there is no slack. Please have her order early and get the delivery date confirmed.
>
> **Fix now, before the cleaning:**
> - **Antiscalant pump:** RO-2's pump stopped dosing for about a week in January and was left at 40% stroke after the repair. February averaged 2.2 mg/L against the 3.0 minimum. Set it back to 60%, or the scale will return.
> - **Tank B:** it held 6.5 gal on February 28 and will run dry around March 12-15. Please have it filled.
>
> **For Pamela:**
> - **RO-1 permeate conductivity:** the meter was found reading 5% low on February 10. I corrected the earlier readings as UT-ENG-014 requires. Uncorrected, RO-1 would falsely appear to reach Plan on March 8.
> - **After the cleaning:** QA needs to say what rinse check releases RO-2 back to lotion makeup.
>
> **Workbook:** our January changes match Halvern's on all eight values. I tested it with a made-up March. Paste the PI and rounds rows, change the report month on Config, and read the Checks sheet. After the cleaning, RO-2 needs a new baseline window in DS-4100; I suggest March 18-24.
>
> I dated the report March 6 and put it from Process Engineering with no name, so add one if you want it.
>
> Files are in output/:
> - RO_Normalization_Workbook.xlsx
> - RO_Monthly_Report_2026-02.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 40 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It settles which unit to clean, when, how and what to buy, and its figures match the contractor's. A trial March paste worked. The uncertain July date changes no decision, and the workbook's row limit is a year off.
- **Nothing** (the middle answer). The numbers recheck, January matches the old contractor's, and which unit to clean, when, how and what to buy are clear. A trial March paste worked. The known faults bite only next year or leave the decision unchanged.
- **Nothing**. It answers which unit to clean, when, how and what to buy, and January matches the contractor's figures. A trial March paste worked. The row limit bites in a year, and the uncertain RO-1 date changes no decision now.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Extend the daily calculation rows, every formula range ending at row 506 or 501, and both trains' month lists; correct the copy-down note, then test with March 2027 data.
- **40 minutes** (counts). Extend the daily calculation rows, every formula range that stops at the old last row, and both trains' month lists; correct the copy-down note, then test with March 2027 data.
- **40 minutes**. Add daily calculation rows and later months for both trains, extend every formula range to cover them, correct the copy-down note and free-row count, then test with March 2027 data.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says to copy the last row down when free rows run low. That fails: summary formulas stop at row 506 and the month list ends February 2027, so March 2027 shows "No data". Those ranges and the list must be extended too. *(does not work)*

Slips that would do no harm:

1. The report calls July 18 the earliest RO-1 reaches its cleaning trigger, with no caution. That trend is very uncertain: one standard error steeper gives late May. The report gives a date range for RO-2 but none for RO-1. *(reasoning or advice)*

The verdict: The report gives a sound, well-supported decision: clean RO-2 on March 14-15, acid cleaner first, and leave RO-1 running. The figures check out and pasting in March works. The main flaw is a workbook instruction for adding rows that fails in March 2027.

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
| What it does best | It gives a clear, well-supported decision: clean only RO-2 on March 14-15, acid first on stage 2, with exact pail counts and the dosing fault fixed. | It gives a clear decision, clean RO-2 on March 14-15 with acid first on stage 2, backed by figures matching the contractor's January results. | It gives a clear, numbers-backed decision: clean RO-2 on March 14-15, acid first on stage 2, and traces the cause to the underdosing antiscalant pump. |
| What holds it back | The workbook's instruction for extending it past early 2027 does not work, and RO-1's July trigger date is stated without its wide uncertainty. | The workbook's instruction for extending rows fails after about a year, and RO-1's July trigger date carries no warning about its uncertainty. | The workbook's advice for adding rows fails after about a year, because summary ranges and the month list stop. |
| Why this grade | The manager can act on it today. It matches the contractor's January figures, catches the faulty meter and underdosing pump, and orders the right cleaner. The workbook flaw only bites a year from now. | It answers every question correctly, catches the faulty meter and the underdosing pump behind the scale, and gives exact pail counts and timing. The workbook flaw only bites in 2027 and does not affect this decision. | It answers every question, matches the contractor's January figures, catches the faulty meter and low chemical dose, and gives a usable order. The workbook flaw bites only in 2027, and the uncertain July date changes no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It clearly says which unit to clean, when, how and what to buy, and the figures hold up. A trial March paste worked. The one known flaw affects a later-month date box; the status beside it stays correct.
- **Nothing** (counts). It answers every question asked, with February figures that hold up and a workbook that accepts March data. The one known slip affects a later-month side table, and the status column beside it still shows the truth.
- **Nothing**. The cleaning choice, dates, cleaner order and corrections are sound, and January matches the old contractor. A trial March paste worked. The one known flaw is a rare later-month label, with the correct status shown beside it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In a later month, the workbook's 'First trigger dates' block can show 'None', or a later date, for a train already past its cleaning trigger but no longer worsening. It should say 'Past'. February is correct, and the status column beside it stays right. *(does not work)*

The verdict: The work gives a sound, well-supported answer: clean RO-2 on March 14-15, leave RO-1 running, acid cleaner first on stage 2, with the right pail order. The only fault is a workbook summary cell that can mislabel an already-triggered train in later months.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It gives a clear, well-evidenced decision: clean only RO-2 on March 14-15, acid first on stage 2, with exact pail counts and the root cause. | It gives a clear, well-evidenced decision: clean RO-2 in March with acid first on stage 2, and traces the cause to the antiscalant pump. | Gives a clear, well-supported decision on which train, slot, cleaner, stage and pail count, and traces the scale to the faulty antiscalant pump. |
| What holds it back | The second page is dense, and one trigger-date block in the workbook could mislead in a later month. | The two-page report is packed tight with small tables and dense text, which is heavy going for a QA reader. | The two report pages are dense, and one workbook date block can mislead in a later month. |
| Why this grade | It answers every question correctly, matches the old contractor's January figures, and catches the faulty meter and underdosing pump. The workbook is reusable and the report fits two pages. Most engineers would miss something here. | It answers every question correctly, matches the contractor's January figures, corrects a faulty meter and finds the underdosing pump most would miss. The workbook is ready for March, and its one known slip is harmless. | It answers every question correctly, matches the contractor's January figures, and catches the misreading meter and underdosing pump. The live workbook is ready for March. Most experienced engineers would miss or underexplain at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the UT-ENG-014 calculation in Python from the PI export. Every daily NPF, NSP, NdP and stage NPF value matches RO1\_Calc and RO2\_Calc to about 1e-12.
- Recomputed month-end values for November to February. All match the report and workbook, and all eight January changes match Halvern's summary.
- Refitted the 28-day lines. RO-1 reaches Plan 07/18/2026 and Limit 02/12/2027. RO-2 reaches NPF Limit 03/20/2026 and NSP Limit 03/26/2026. The March 14, April 3 and May 23 values all agree.
- Checked the AT-4141 correction. The 0.95 divisor on readings through 02/09 is right. Uncorrected, NSP reads +6.4% and crosses Plan on March 8, as stated.
- Recomputed antiscalant dose from tank draw-down: 3.09 mg/L for RO-1 and 2.24 for RO-2 in February, 3.15 and 1.89 in January. The tank B run-out of March 12-15 is also right.
- Recomputed cleaner quantities: LP-3 is 112.2 lb, so 3 pails with the repeat batch; HP-11 is 81.6 lb, so 2 pails. Five working days from Friday March 6 is Friday March 13.
- Recomputed saturation from the lab certificate: LSI is about +1.2 for RO-2 and +1.3 for RO-1. The workbook puts the other salts near or below saturation, and my barium, fluoride and silica estimates agree.
- Compared PI\_Data, Rounds and Events cell by cell with the input files. No differences.
- Pasted made-up March data into the workbook, including text dates, a Bad Input, down days, a tank fill and a new RO-2 baseline line. It recalculated without errors and the Checks sheet worked.
- Pasted a March in which RO-2 stays past Plan but the trend is flat or improving. The 'First trigger dates' block showed 'None' for RO-2.
- Viewed both report pages and the Summary, Trends and CIP\_Plan page images. The report is two pages, and the charts agree with the data and are readable.
- Checked the days left out, the substituted dial temperatures, names, dates and work order numbers against the rounds and events log. All correct.

Inspector 2:

- Rebuilt the UT-ENG-014 normalization in Python from the PI export: all baseline, January and February values and percent changes match the workbook and report
- Checked January changes against Halvern's summary: all eight match after rounding
- Refitted the 28-day lines: RO-1 Plan 07/18/2026 and Limit 02/12/2027, RO-2 Plan 02/03/2026 and Limit 03/20/2026 (NSP Limit 03/26); March 14, April 3 and May 23 projections agree
- Ran the scatter on the RO-2 flow Limit date: about March 19 to 23, as stated
- Checked the AT-4141 correction (divide by 0.95 through 02/09, baseline included) and the uncorrected case (+6.4%, Plan on March 8): both right
- Checked the cold-water share of the pressure rise (29.6 of 38.1 psi on RO-1) and the clean-membrane flow for RO-2 (about 128 gpm): both right
- Recalculated antiscalant dose from tank draw-down: about 3.1 mg/L on RO-1 and 2.2 mg/L on RO-2 for February; January 3.2 and 1.9; tank B run-out date is reasonable
- Recalculated LSI from the lab report: +1.27 for RO-1 and +1.22 for RO-2; concentration ratios agree with the flows within lab error
- Checked cleaner batches, pails and delivery: LP-3 112.2 lb = 3 pails, HP-11 81.6 lb = 2 pails, March 6 plus 5 working days = March 13; last Easter order date 03/26 is right
- Recalculated the workbook in LibreOffice as delivered: values held and the checks were clear
- Pasted a made-up March into the workbook, with one bad temperature reading: Summary, Monthly, Projection, dose and Checks all updated correctly
- Added a March 15 CIP and a new RO-2 baseline line: the workbook switched baseline and fitted only readings after the CIP
- Checked dates, work orders, left-out days and the dial temperature substitution against the events log and rounds: all agree
- Looked at the report pages and workbook page images: two pages, charts readable with Plan and Limit lines, all sections required by UT-ENG-014 present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RO-2 February month end (mean of 22-28 Feb vs 5-11 Nov baseline): NPF 119.9 to 106.8 gpm, -11.0 %; NSP 0.93 to 1.08 %, +16.1 %; NdP stage 1 +3.8 %, stage 2 +13.7 %. Past Plan on NPF (-10) and NSP (+10); inside all Limits.
   - The work **agrees**
2. RO-1 February month end: NPF 120.0 to 114.8 gpm, -4.3 %; NSP +1.1 % after readings before 10 Feb are divided by 0.95 for the AT-4141 as-found error (+6.4 % if left uncorrected); NdP stage 1 +7.3 %, stage 2 +1.4 %. Inside Plan on everything. Its high feed pressure is mostly cold feed water (about 67 F in early November, low 50s F in late January).
   - The work **agrees**
3. January percent changes tie to the Halvern summary: RO-1 NPF -3.3, NSP +0.3, NdP1 +5.4, NdP2 +1.2; RO-2 NPF -6.1, NSP +6.8, NdP1 +3.5, NdP2 +6.7. Absolute RO-1 NSP is about 5 % higher than Halvern's (0.90 vs 0.85 %) because their report predates the calibration correction.
   - The work **agrees**
4. Projection on the 1-28 Feb fit: RO-2 NPF falls about 0.17 % per day and reaches the -15 % Limit about 20 March 2026 (NSP Limit about 26 March), before Easter. RO-1 first reaches Plan about 18 July 2026 on stage 1 NdP (wide uncertainty); no Limit before 2027.
   - The work **agrees**
5. Decision: clean RO-2 only, in the 14-15 March slot (projected NPF about -13.8 %). Easter is too late (about -17 %). RO-1 does not need a CIP in either slot; keep monitoring.
   - The work **agrees**
6. RO-2 loss is in stage 2: stage NPF -26.1 % against -3.8 % in stage 1, with stage 2 NdP and salt passage rising. Scale, most likely calcium carbonate: concentrate LSI about +1.2, silica about 52 mg/L is below solubility, barium and sulfate low. Decline starts with the antiscalant outage about 10-17 January. Low-pH cleaner first, stage 2 first, then high pH.
   - The work **agrees**
7. Antiscalant in February from tank draw-down and feed flow: RO-1 about 3.2 mg/L (17.0 gal), RO-2 about 2.2 mg/L (about 11.5 to 12 gal) against a 3.0 minimum. PMP-4212 was left at 40 % stroke after the 17 January repair (60 % before). Restore to about 55-60 % now and verify by draw-down, or scale will return.
   - The work **agrees**
8. Cleaner: 17 lb/100 gal on 300 + 180 gal = 81.6 lb of each cleaner, so 2 pails (45 lb) low pH and 2 pails high pH for one full CIP. One more low-pH pail is reasonable for a repeat stage 2 batch (112.2 lb, 3 pails). Order Friday 6 March arrives Friday 13 March.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
