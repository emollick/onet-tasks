# Write the Building 62 load study report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › everyday assignment for O\*NET task 21969

> **O\*NET task:** Write technical reports and draw charts that display statistics and data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a month of power readings from a studio workshop's switchboard into a permit report with charts showing whether new machinery will fit. |
|:---|:---|
| Employer (invented) | Ridgemoor Studios, Los Angeles, CA |
| To hand over | PDF load study report with charts, and Excel workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#bldg62-mill-upgrade**  
> Thursday, April 16, 2026
>
> **Evelyn Tesfaye** 8:41 AM  
> @Jean Rojas logger's off MSB-62. I need the load study report for the mill equipment permit, project FE-26-031. Report number is LS-26-04.
>
> **Evelyn Tesfaye** 8:42 AM  
> Question it has to answer: does the new equipment fit on the existing 1200 A board, and how much is left after. Do it per FE-STD-14.
>
> **Evelyn Tesfaye** 8:44 AM  
> Rooftop cooling was locked out the whole time we recorded, so the measured peak has no compressors in it. Add them. Olga's runtime report and the RTU schedule are in the folder, along with Randy's export and field sheet, E-601, and my new load list (Rev B, use that one).
>
> **Logan Flores** 8:49 AM  
> This goes in the LADBS package, and I'm also walking Samantha Stephens through it at the mill on Monday. She won't read a calc table. Can you put in one chart that shows the 1200 A and what's using it up?
>
> **Evelyn Tesfaye** 8:51 AM  
> Yes, add that to the standard charts.
>
> **Evelyn Tesfaye** 8:52 AM  
> Send me two files:
> - the report as a PDF, complete with appendices
> - the Excel workbook behind it, so Jonathan can check your numbers
>
> I'm engineer of record, Jonathan Khoury is checker. Leave the seal and signatures blank. Need both by end of day tomorrow.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_RTU\_runtime\_Bldg62.csv](inputs/BAS_RTU_runtime_Bldg62.csv) · CSV table, 1 KB
- [E-601\_single\_line\_Bldg62.pdf](inputs/E-601_single_line_Bldg62.pdf) · PDF, 6 KB
- [FE-26-031\_new\_load\_list\_RevB.xlsx](inputs/FE-26-031_new_load_list_RevB.xlsx) · Excel workbook, 6 KB
- [FE-STD-14\_load\_study\_reports.pdf](inputs/FE-STD-14_load_study_reports.pdf) · PDF, 4 KB
- [M-501\_RTU\_schedule.pdf](inputs/M-501_RTU_schedule.pdf) · PDF, 3 KB
- [MSB-62\_field\_data\_sheet.pdf](inputs/MSB-62_field_data_sheet.pdf) · PDF, 4 KB
- [MSB-62\_logger\_export.csv](inputs/MSB-62_logger_export.csv) · CSV table, 262 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LS-26-04.pdf](output/LS-26-04.pdf) · PDF, 655 KB
- [LS-26-04.xlsx](output/LS-26-04.xlsx) · Excel workbook, 584 KB

LS-26-04.pdf (the first 2 of 11 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LS-26-04.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LS-26-04.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> The load study report (PDF, 11 pages, both appendices) and the Excel workbook behind it are ready.
>
> **The new equipment fits. The total is 1115 A on the 1200 A board, with 85 A left.** Transformer T-62 also passes, at 927.1 of 1000 kVA.
>
> | | Amps |
> |---|---|
> | Measured peak, phase B, Thu 03/19, 15 min ending 10:00 | 549.4 |
> | Rooftop cooling, all four units | 105.0 |
> | 25% on existing load | 163.6 |
> | New equipment, Rev B, with 25% of the largest motor | 297.1 |
> | **Total** | **1115.1** |
>
> **Evelyn**
> - **Logger clock:** It stayed on standard time, so its export shows the peak at 09:00. The report uses local time throughout, which makes it 10:00. The 03/15 shutdown in Randy's log lines up once the hour is corrected.
> - **Shutdown:** The 3.5 hours of zeros on 03/15 stay in the record. Without them, the board was energized for 30.98 days, still over the 30-day minimum.
> - **DC-1:** No credit is taken for removing it, per your load list note.
> - **Conductors:** I used 310 A each from E-601, with no adjustment for ambient temperature or conductor count. Please confirm you agree.
> - **Not covered:** Fault current, breaker coordination and the DP-HM4 feeder design are outside this report, and it says so.
> - **Cover:** It is dated 04/16/2026 and lists Jean as preparer, since the request went to Jean. Change either if needed. The seal, signatures and signature dates are blank.
>
> **Logan**
> - Your chart for Samantha is Figure 1 on page 2, in plain words. It prints fine in black and white.
>
> **Jonathan**
> - Start at the Calculation tab. Its line numbers match Table 5 in the report. The Checks tab covers record count, gaps, clock and install readings, and all of them pass.
> - I checked the workbook in LibreOffice, not Excel, so give the charts a quick look when you open it.
>
> E-601 is an 11x17 sheet, reduced to letter size in Appendix B, so its small text is tight. Figure 2 repeats the key ratings at a readable size. If LADBS objects, attach the full-size sheet.
>
> Files are in output/:
> - LS-26-04.pdf
> - LS-26-04.xlsx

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

- **Nothing**. The report answers the question clearly: the equipment fits, with 85 amps left. Its figures match the recordings and source documents, the cooling is added correctly, and the plain chart, appendices and live workbook are all there.
- **Nothing** (counts). The report answers the question clearly: the equipment fits, with 85 amps left. The figures match the source files, cooling is added correctly, the plain chart is there, and the workbook calculates live. Signatures are blank as asked.
- **Nothing**. The report answers the question clearly: the equipment fits, with 85 amps left. The figures match the source files, the company standard is followed, the plain chart is there, and the workbook has live formulas for checking.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report correctly shows that the new equipment fits: 1,115 A on a 1,200 A board, leaving 85 A. Its figures match the recorded data, the plain-language chart is clear, and the workbook calculates live. No mistakes were found.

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
| What it does best | Gets the right answer, 1115 A used and 85 A left, and shows it in one plain chart a non-engineer can read. | The answer is correct and fully traceable, with a plain stacked chart the mill manager can read at a glance. | It gets the right answer, 1115 A used and 85 A left, and shows it in one stacked chart a mill manager can follow. |
| What holds it back | The workbook's own charts are plainer than the report's, with cramped peak labels and stray legend entries. | The margin is fairly tight at 93% used, and the summary reports this without commenting on what it means for future additions. | It gives little plain warning that 85 A is a thin margin, with the board and transformer both about 93% used. |
| Why this grade | Every number traces to its source, the clock shift and locked-out cooling are handled correctly, the company standard is followed throughout, and the checker gets a live workbook. It could go into the permit package after signing. | It gives the right answer, 1115 A used and 85 A left, corrects the logger's clock error, follows the company standard throughout, and backs every number with a live, checkable workbook. Most professionals would leave more gaps. | The figures I recalculated match the source files, including the logger's one-hour clock offset and the missing cooling load. The report follows the company standard, the workbook is live and checkable, and the plain-language chart works. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The answer is right and matches the recorded data, equipment lists and company standard. The report is complete, the plain-language chart is clear, and the workbook calculates live. Only the normal checking, signing and sealing remain.
- **Nothing** (counts). The answer is right and traces to the source files: 1115 of 1200 amps, 85 left. The report follows the house standard, the plain-language chart is clear, and the workbook calculates live. Only the normal check, signatures and seal remain.
- **Nothing**. The measured peak, clock correction, added cooling and new equipment all match the source files. The answer is clear, the required charts and appendices are there, and the workbook calculates live. It is ready for checking and signing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report correctly shows the new equipment fits: 1115 A on a 1200 A board, with 85 A left. The figures match the recorded data, the logger's clock is corrected, and the plain chart is easy to follow. No mistakes were found.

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
| What it does best | It answers the question up front with a correct, fully sourced calculation and a plain chart a mill manager can follow. | Gets the load calculation right, including the logger clock shift and cooling add-on, and shows it in one chart a non-engineer can read. | It gets the right answer, 1115 A with 85 A left, corrects the logger's clock, and traces every number to its source. |
| What holds it back | The single-line diagram is shrunk sideways onto a letter page, so its small text is hard to read. | The single-line diagram is shrunk to letter size, so its small text is hard to read in the permit package. | The single-line diagram is shrunk to letter size, so its small text is hard to read, and several pages are half empty. |
| Why this grade | The answer, 1115 A used and 85 A left, is right and traceable. It handles the logger clock, the missing cooling and the shutdown correctly, follows the company standard closely, and comes with a live, checkable workbook. | The answer, 1115 of 1200 amps used, is correct and traceable line by line. It avoids the traps in the files, follows the company standard closely, and comes with a live workbook and a plain chart. | The calculation is correct and follows the company standard, including the easily missed clock shift and cooling load. The plain chart suits the mill manager, and the live workbook lets the checker verify everything. Little needs fixing before signature. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the peak from the logger CSV: 549.4 A on phase B, 15 min ending 10:00 local on 03/19/2026 after the DST correction. Matches.
- Recomputed rooftop cooling from M-501 (compressor RLA plus condenser fan FLA, all units): 105.0 A. Matches.
- Recomputed the new load from load list Rev B, including CNC-3 at 71 A and 25% of DC-2: 297.1 A. Matches.
- Recomputed the totals: 1115.1 A, 84.9 A remaining, 927.1 kVA. All match the report, workbook and message.
- Checked the governing rating: 1200 A breaker and bus against 4 x 310 = 1240 A conductors. Correct per FE-STD-14 2.5.
- Compared all 2,988 workbook data rows and the local-time formulas with the CSV: no differences.
- Compared all 32 rows of Appendix A (phase maximums, kW, weekday and peak time) with the CSV: no differences.
- Checked Table 4 peaks, times and averages, and the shutdown, duration and 888.5 A claims: all correct.
- Traced the workbook formulas and chart ranges. They are live and correct. The #N/A cells on the Peak day tab are a labelled chart helper.
- Converted the workbook in LibreOffice: the charts plot the right data and are readable in black and white.
- Looked at PDF pages 1 to 7, 10 and 11, and checked page 9 from its text: the figures match the data, with no overlaps or unreadable parts beyond the disclosed E-601 reduction.
- Checked the contents against FE-STD-14 sections 3 to 5 and the brief: everything asked for is there, and the seal and signatures are blank.

Inspector 2:

- Reworked the logger CSV independently: 2,988 records, no gaps, phase B peak 549.4 A at logger time 09:00, which is 10:00 local on 03/19/2026. Matches.
- Checked the daylight saving shift against the 03/15 shutdown: 14 zero records fall at 07:00-10:30 local, and the stop time becomes 14:30. Matches the field sheet.
- Rooftop cooling from M-501 (RLA plus condenser fans, no supply fans): 34.6 + 34.6 + 22.2 + 13.6 = 105.0 A. Matches. The BAS report shows 0.0 h on all compressors and condenser fans.
- New load from Rev B: 96 + 71 + 52 + 21 + 33.1 + 24 = 297.1 A, using the Rev B 71 A for CNC-3. Motor currents agree with Table 430.250.
- Total: (549.4 + 105.0) x 1.25 + 297.1 = 1115.1 A, leaving 84.9 A, reported as 1115 and 85. T-62 is at 927.1 kVA. All match.
- Governing rating: breaker 1200 A, bus 1200 A, conductors 4 x 310 = 1240 A per E-601. The lowest is 1200 A, as reported.
- Table 4 peaks, times and averages for each phase, neutral, kW and kVA: those I recomputed from the CSV all match.
- Appendix A: all 32 days of A, B, C and kW maximums and phase B peak times recomputed. All match, and the building-use notes agree with the field sheet.
- Workbook Data tab compared with the CSV row by row: all values are identical and the local-time formulas are correct.
- Workbook formulas traced and recalculated in LibreOffice: live links, no unintended errors, same results as the report, and no checks flagged.
- All 11 PDF pages and the workbook chart pages viewed: labels, peaks, rating lines and black-and-white line types are readable and match the data.
- FE-STD-14 sections 3, 4 and 5 checked item by item: cover data, summary position, required charts, line-by-line calculation, conditions, both appendices and workbook are all present.
- Figure 2 and Appendix B compared with E-601 and the field data sheet: breaker trips, loads, ckt 9 placement and field readings agree.
- Statements in message.md checked against the files: all hold, including the blank seal and signatures and the disclosed reduction of E-601.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Measured demand is 549.4 A on phase B, the highest 15-minute average, in the interval ending 10:00 AM PDT Thursday 03/19/2026 (09:00 in the export, because the logger stayed on standard time). Same interval: A 508.5, C 484.6, 375.4 kW. The 'max' columns (up to 888.5 A on B) are 200 ms values and are not the demand.
   - The work **agrees**
2. Peak / average by phase over all 2,988 intervals: A 511.7 / 171.6 A, B 549.4 / 183.9 A, C 487.1 / 168.2 A. Average 126.1 kW. With the 14 zero intervals of the 03/15 shutdown left out, averages are 172.4 / 184.8 / 169.0 A. Recording is 31 days 3 hours, over the 30-day minimum.
   - The work **agrees**
3. Seasonal cooling to add is 105.0 A: compressors plus condenser fans, RTU-1 34.6, RTU-2 34.6, RTU-3 22.2, RTU-4 13.6. Supply fans ran and were measured, so they are not added. Heat is gas.
   - The work **agrees**
4. Existing load = (549.4 + 105.0) x 1.25 = 818.0 A.
   - The work **agrees**
5. New load = 96 + 71 + 52 + 21 + 33.1 (27.5 kVA at 480 V) = 273.1 A, plus 25% of the 75 HP motor (24.0 A) = 297.1 A. No credit for DC-1.
   - The work **agrees**
6. Total = 1,115 A against 1,200 A (main trip and bus; conductors are 4 x 310 = 1,240 A). The new equipment fits, with 85 A left; the board is at 92.9%.
   - The work **agrees**
7. Transformer T-62: 1,115 A at 480 V is about 927 kVA of 1,000 kVA (92.7%), so it also passes.
   - The work **agrees**
8. Times after 2 AM on 03/08 must be moved one hour later for local-time charts. Average weekday phase B peaks near 487 A around 9:30 AM local; average weekend day peaks near 154 A, from the three Saturday crews.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
