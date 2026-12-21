# Report the Slate Fork waterway head loss test

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16340

> **O\*NET task:** Analyze the efficiency of water delivery structures, such as dams, tainter gates, canals, pipes, penstocks, or cofferdams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work up field data from a hydro plant's pipeline test, then write the report and workbook showing friction growth, yearly energy cost and outage work needed. |
|:---|:---|
| Employer (invented) | High Plains Western Energy (investor-owned electric and gas utility), Denver, CO |
| To hand over | Word test report and live Excel calculation workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 19, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Stephens, Manager, Hydro Engineering <wanda.stephens@highplainswestern.com>  
> **To:** Minh Choi <minh.choi@highplainswestern.com>  
> **Cc:** Luis Hawkins <luis.hawkins@highplainswestern.com>  
> **Date:** Tuesday, September 8, 2026, 7:52 AM  
> **Subject:** Slate Fork head loss test: need the report by Friday
>
> Minh,
>
> Luis and his crew ran the Slate Fork waterway test on August 26. Please work up the data and write the test report.
>
> Hector Wagner at the plant wants to know three things: which reaches have gotten worse since 1998 and since 2019, what the added friction costs us in a year, and what needs doing about it. Alice Salazar is fixing the scope for the April 2027 outage on Monday and will take it straight from your recommendations, so be definite, reach by reach.
>
> Send me:
>
> 1. The test report, in Word, addressed to Hector with a copy to Alice. Number it HE-SF-2026-03. Follow HG-07 and keep the same order and tables as Grace's 2019 report so people can read the two side by side. Four to six pages.
> 2. The calculation workbook, in Excel, with live formulas.
>
> Use \$41.20/MWh for the energy. The historian lost the flow signal for about a day and a half in total last winter. The unit MW are good through those hours, so fill in from them and say how you did it.
>
> Attached:
>
> - Logger file from the test
> - Luis's field log
> - Waterway data sheet, Rev 6
> - Hourly station data, September 2025 through August 2026
> - 2019 report (has the 1998 numbers in it)
> - HG-07 Rev 3
>
> I'll sign as checker. Friday noon, please.
>
> Wanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HE-SF-2019-04\_Head\_Loss\_Test\_Report.pdf](inputs/HE-SF-2019-04_Head_Loss_Test_Report.pdf) · PDF, 98 KB
- [HG-07\_Waterway\_Head\_Loss\_Testing\_Rev3.pdf](inputs/HG-07_Waterway_Head_Loss_Testing_Rev3.pdf) · PDF, 6 KB
- [SF-WW-001\_Waterway\_Data\_Rev6.xlsx](inputs/SF-WW-001_Waterway_Data_Rev6.xlsx) · Excel workbook, 10 KB
- [SlateFork\_HL\_20260826\_logger.csv](inputs/SlateFork_HL_20260826_logger.csv) · CSV table, 87 KB
- [SlateFork\_HL\_Field\_Log\_20260826.docx](inputs/SlateFork_HL_Field_Log_20260826.docx) · Word document, 38 KB
- [SlateFork\_Hourly\_Sep2025-Aug2026.csv](inputs/SlateFork_Hourly_Sep2025-Aug2026.csv) · CSV table, 419 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HE-SF-2026-03\_Head\_Loss\_Calculations.xlsx](output/HE-SF-2026-03_Head_Loss_Calculations.xlsx) · Excel workbook, 1.6 MB
- [HE-SF-2026-03\_Head\_Loss\_Test\_Report.docx](output/HE-SF-2026-03_Head_Loss_Test_Report.docx) · Word document, 216 KB

HE-SF-2026-03\_Head\_Loss\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HE-SF-2026-03_Head_Loss_Test_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HE-SF-2026-03_Head_Loss_Test_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Wanda,
>
> The Slate Fork test report (HE-SF-2026-03, four pages) and the calculation workbook are ready for your check. The report is dated September 11, and the checker line is blank for your signature.
>
> **Which reaches are worse, and what to do**
>
> | Reach | K vs 1998 | K vs 2019 | Action |
> |---|---|---|---|
> | R3 Upper flowline | +31% | +16% | Clean and inspect the lining in April 2027; retest within 60 days of return to service |
> | R4 Lower flowline | +12% | +7% | Internal inspection in April 2027 |
> | R6 Penstock | +6% | +3% | None |
> | R1 Trash rack | 1.08 ft at design flow (limit 0.75) | 0.43 ft in 2019 | Rake and recheck this month |
> | R2, R5 | Unchanged | Unchanged | None |
>
> **What it costs:** the friction added since 1998 took 392 MWh in the last 12 months, or \$16,139. The 2019 report had 158 MWh. R3 accounts for 257 MWh of the total, about \$10,600 a year. I had no cleaning cost to set against that.
>
> **Missing flow:** the gap was 35 hours, all with one unit running. I filled it from a straight-line fit of flow on MW, using good one-unit hours from January to March. Those hours carry less than 0.1 MWh, so the fill does not affect the answer.
>
> **Please look at these before you sign:**
>
> 1. **R4 cleaning option.** HG-07 calls only for inspecting R4. I added cleaning it as a priced option in the R3 contract, so we don't repeat 2021, when slime was found with no contractor on site. The trigger, slime 1/16 in or thicker over most of the reach, is my judgment.
> 2. **R4 is close to its limit.** Its ratio is 1.118 against 1.10. True flow 0.8% above the meter reading would drop it out of the inspection band. The meter is rated at 0.5%, so I kept the inspection in.
> 3. **P4 reads 1.2 ft high.** Luis's log says the new adapter sits higher than the old one, but that should make it read low. The offset was steady across both statics, so zeroing removes it. The report asks for a resurvey before the retest.
> 4. **Run 5 is rejected.** The flow was hunting, with a standard deviation of 2.9% against the 1.5% limit. Run 5R replaces it.
>
> I added three things to Grace's layout: the 2019 runs in Table 2, a chart of K against the action levels, and a reach-by-reach scope table for Alice.
>
> Files are in output/:
> - HE-SF-2026-03_Head_Loss_Test_Report.docx
> - HE-SF-2026-03_Head_Loss_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The losses, energy cost and action levels agree with the test data and company procedure, and each section of pipe gets a definite recommendation. The two known slips are tiny and change no decision.
- **Nothing** (counts). The losses, yearly energy cost and action bands check out against the test data and company standard. Each section of the waterway gets a definite recommendation. The two known slips are trivial and change no decision.
- **Nothing**. The measurements, energy cost and missing-data fill hold up against the source files. Each section of the waterway gets a clear, correct action for the outage. The two known slips are tiny and change no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Table 4 of the report gives the penstock's 1998 roughness as 0.00029 ft, while the attached workbook calculates a value that rounds to 0.00030 ft. The difference is tiny and changes no conclusion. *(fact or figure)*
2. A note on the workbook's Hourly sheet says columns G to O are formulas. Column P, the penstock energy, is also formulas. The calculation itself is right. *(wording)*

The verdict: The report answers the plant's three questions clearly, and its losses, energy cost and reach-by-reach outage scope hold up when recalculated from the test and station data. Only two harmless slips were found: a last-digit rounding mismatch and a mislabelled column note.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Turns correct test results into a definite, reach-by-reach scope that the outage planner can lift straight from the recommendations. | Gives a definite, correct action for every reach, with stations, areas, cleaning method and pass criteria that the outage planner can use directly. | Turns correct test results into a definite reach-by-reach outage scope, with quantities, cleaning method, inspection points, an option trigger and a retest pass mark. |
| What holds it back | Recommendations and energy paragraphs are packed tight, and one 1998 roughness figure differs trivially between report and workbook. | Section 7 packs a lot of detail into dense paragraphs, and one 1998 roughness figure differs in its last digit from the workbook. | The recommendations are dense paragraphs, and small slips remain, such as one roughness figure that differs slightly between report and workbook. |
| Why this grade | It answers all three of the plant's questions correctly, follows the company procedure and the 2019 layout, and backs it with a live workbook. It also adds useful outage quantities, confidence limits and pass criteria most engineers would omit. | It answers all three of the plant's questions correctly, follows the company standard and the 2019 layout, backs figures with a live workbook, and gives outage scope ready to use. Only trivial slips were found. | All three of the plant's questions get correct, definite answers, in the same layout as the 2019 report and backed by a live workbook. The outage planner could use the scope directly. The only known slips are trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The annual energy loss recomputes correctly, the company method is followed, and each reach gets a clear action. The slime volume is a rough allowance already marked to allow for more, and the odd gauge offset does not affect results.
- **Nothing** (counts). The results follow the company method, and my rough recalculation of the yearly energy loss agreed. Each reach has a definite action. The slime estimate already says to allow for more, and the unexplained gauge offset does not affect results.
- **Nothing**. The key results follow the company standard, and the energy cost matched my recalculation. Each pipe section gets a clear action. The slime volume already says to allow for more, and the unexplained gauge offset does not affect the results.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cleaning scope covers 7,050 ft of pipe, but its slime volume of 30 to 59 cubic yards counts only the first 6,090 ft. The report does not say so, though it does advise allowing for more. *(fact or figure)*
2. The report links the 1.2 ft high reading at gauge P4 to a new, higher adapter. A higher gauge should read low, so the cause is unexplained. Only the cover message says this; the results are unaffected. *(reasoning or advice)*

The verdict: The head losses, energy cost and reach-by-reach actions are correct, follow the company procedure and are ready to use. Two small gaps remain: the slime volume leaves out part of the pipe, and one gauge's odd reading is not flagged as unexplained.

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
| What it does best | It turns correct test results into a definite, reach-by-reach outage scope with quantities, timing, pass criteria and a sensible cleaning option for the lower flowline. | Correct, traceable results turned into a definite reach-by-reach outage scope, with stations, areas, retest targets and an honest note on how firm each call is. | Gives a definite, correctly calculated action for every reach, with stations, quantities and pass limits the outage planner can lift straight into the scope. |
| What holds it back | The report leaves the odd P4 gauge reading unexplained and does not say its slime volume covers only part of the pipe being cleaned. | The slime volume covers only part of the pipe being cleaned, and the report leaves the odd P4 gauge reading unexplained. | The slime volume covers only part of the pipe to be cleaned without saying so, and the odd P4 gauge offset is not properly explained in the report. |
| Why this grade | All three of the plant's questions are answered correctly, in the required format, with a live workbook. It also tests how firm the conclusions are and gives the outage planner usable scope. The remaining slips are harmless. | The energy figures matched my recalculation, the company method was followed, and the outage planner can lift the scope directly. It adds useful margin checks and a priced cleaning option. The known slips change no decision. | The loss and energy figures hold up, the company procedure is followed, and the workbook is live. It answers all three of the plant's questions, tests how firm the results are, and has only harmless slips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-reduced the logger file independently (windows, zeros, velocity heads, unit weight): all Table 1 flows and losses match to within 0.01 ft
- Refitted K through the origin for 2026 and reviewed the workbook refits for 1998 and 2019: ratios 1.31, 1.12 and 1.06 for R3, R4 and R6, and the rack loss of 1.08 ft, match Table 3
- Checked Table 2 and the 2019 figures against HE-SF-2019-04: no transcription errors found
- Reviewed the f, ks, velocity and efficiency formulas in the workbook: correct, and they agree with Table 4 apart from a disclosed last-digit rounding on the 1998 R6 ks
- Run stability: Run 5 standard deviation is 2.9% (rejected correctly); the accepted runs are 0.3% to 0.5%
- Reran the hourly energy: 392 MWh and about \$16,130 using rounded K values, against \$16,139 in the report; split about 256/100/35, with about 225 MWh since 2019; agrees with Table 5
- Missing flow: 35 'Bad Input' hours, all with one unit on; the refit gives 9.46 + 20.99 x MW from 1,718 hours, and the filled hours carry 0.07 MWh; matches
- Looked for frozen, zero or mismatched flow readings elsewhere in the hourly file: none found
- HG-07 action bands applied correctly to R1, R3, R4 and R6; required sections, rejected run and loss plot are present
- Recommendation figures (areas, slime volume, rack limits by flow, retest K and loss, outage and full-flow dates, margins of 2.5% and 0.8%) all check
- Workbook: raw logger and hourly data match the inputs exactly, formulas are live, no error cells, all checks read OK
- Viewed all four report pages and both figures: legible and consistent with the tables; length is four pages as asked
- P4 offset: the message is right that a higher adapter should read low, and the zero removes the offset either way

Inspector 2:

- Re-reduced the logger file from scratch (windows, density, zeros, velocity head): all Table 1 losses and 2026 K values match to rounding
- Refitted the 1998 and 2019 K values and checked ratios, HG-07 action bands, efficiency, f and ks: all correct
- Run 5 flow SD is 2.9% (rejected) and the other runs are 0.3 to 0.5%: correct; statics agree within 0.05 ft
- Hourly energy recomputed over 8,760 hours: 392 MWh, about \$16,130 to \$16,140; R3 257, R4 100, R6 35; since 2019 about 225: correct
- Missing flow: 35 'Bad Input' hours, all with one unit on; fit 9.46 + 20.99 x MW on 1,718 hours; filled hours carry 0.07 MWh: correct
- Rack kW, rack limit scaling, sign of the gate well correction, meter error margins, retest target and wetted areas: correct
- April 24 return to service, full flow from May 5, and flows below 280 cfs in October all confirmed in the hourly file
- Workbook: formulas are live, a LibreOffice recalculation gave no differences, there are no error cells, and logger and hourly data match the inputs exactly
- Report layout, section order, tables, figures, addressees, report number and four-page length checked against the brief, HG-07 and the 2019 report: all present and legible
- Slime volume recomputed: 30 to 59 cubic yards covers only Sta 1+10 to 62+00, not the full R3 length quoted beside it

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run averages over the field log's 16-minute windows: 141.1, 203.4, 262.1, 320.9, 369.1 (5R) and 416.4 cfs. Run 5 is rejected: flow standard deviation is about 3.0% of mean against the 1.5% limit in HG-07. Pre- and post-test statics agree within 0.05 ft on every channel; mean zero offsets are about P3 +0.15, P4 +1.25, P5 -0.19, P6 +0.34, P7 -0.58 ft, gate well +0.03 ft.
   - The work **agrees**
2. Fitted K (x10^-5 ft/cfs^2, least squares through origin, velocity head carried at the 96-to-78 in change): R1 0.612, R2 0.104, R3 8.27, R4 7.26, R5 0.175, R6 5.19, total 21.61. Losses at 420 cfs: 1.08, 0.18, 14.6, 12.8, 0.31, 9.15 and 38.1 ft total, against 32.0 ft in 1998 and 34.4 ft in 2019.
   - The work **agrees**
3. K ratios to 1998 / to 2019: R3 upper flowline 1.31 / 1.16; R4 lower flowline 1.12 / 1.07; R6 penstock 1.06 / 1.03. Under HG-07 section 5 that means: R3 clean, inspect lining and retest within 60 days; R4 internal inspection; R6 no action.
   - The work **agrees**
4. At 420 cfs with fittings removed: R3 f about 0.0148, ks about 0.0022 ft; R4 f about 0.0125, ks about 0.0008 ft; R6 f about 0.0116, ks about 0.00045 ft.
   - The work **agrees**
5. Waterway efficiency at design flow is (612.0 - 38.1)/612.0 = 93.8%, down from 94.8% in 1998 and 94.4% in 2019.
   - The work **agrees**
6. Energy lost to added friction since 1998, summing (change in K) x Q^3 x 0.87/11,810 over the hourly record (sum of Q^3 about 1.768 x 10^11): R3 about 257 MWh, R4 about 100, R6 about 35, total about 392 MWh a year, worth about \$16,150 at \$41.20/MWh. That is about 0.5% of the 74,146 MWh generated.
   - The work **agrees**
7. The flow signal is missing for 35 hours (29 h on January 20-21, 2026 and 6 h on March 9, 2026). Flow filled from unit MW using the station's own MW-flow relation changes the annual energy by under 0.1%.
   - The work **agrees**
8. Trash rack loss is 1.08 ft at 420 cfs, over the 0.75 ft limit, so rake now and recheck, without waiting for April. The excess over 1998 is about 24 kW at design flow and is kept out of the annual figure.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
