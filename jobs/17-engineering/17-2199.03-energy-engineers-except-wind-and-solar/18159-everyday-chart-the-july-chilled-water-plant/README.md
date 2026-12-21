# Chart the July chilled water plant performance

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Energy Engineers, Except Wind and Solar](../README.md) › everyday assignment for O\*NET task 18159

> **O\*NET task:** Analyze, interpret, or create graphical representations of energy data, using engineering software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a month of chiller plant trend data into five print-ready performance charts, including one chiller before and after its condenser tubes were brushed. |
|:---|:---|
| Employer (invented) | Lamberts Point Mechanical & Energy Services, Norfolk, VA |
| To hand over | Five-sheet 11 x 17 chart set (PDF) and Excel workbook of the plotted data |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Johnston, Director of Utilities & Energy, Tidewater Polytechnic University, Norfolk, VA  
> **To:** Daniel Murray, Energy Engineer, Lamberts Point Mechanical & Energy Services <dmurray@lambertspointmes.com>  
> **Date:** Monday, August 10, 2026, 7:42 AM  
> **Subject:** July chart set, Central Utility Plant, needed Friday
>
> Daniel,
>
> I need the July performance chart set for the Central Utility Plant by end of day Friday, August 14.
>
> Do the four standard sheets per our UTL-STD-14. Add a Sheet 5 in the same format: Chiller 2 before and after the July 14–16 condenser tube brushing. Put both periods on the same axes and compare them with the chiller's rated performance. July got hotter as it went on, so take the difference in condenser water temperature out of the comparison. Show the condenser approach before and after on the same sheet.
>
> The set goes to the Capital Projects Committee on August 20. They are deciding whether a Chiller 2 condenser retube goes in next year's budget. Most of them are not engineers, so write the reading line on each sheet in plain words and put the key number in it. Just show what the data says. I don't need a recommendation.
>
> Send me:
>
> - One PDF, five sheets, 11 × 17 landscape, ready to print
> - One Excel workbook with the plotted data behind each sheet. Noah Riley will use it to check the charts and reuse them.
>
> Attached:
>
> - CUP_Trend_2026-07.csv: 15-minute trends for July
> - CUP_Plant_Log_2026-07.xlsx: operators' log
> - CUP_Equipment_and_Points.xlsx: equipment list and point names
> - Chiller_Rated_Performance.pdf: manufacturers' tables for all three chillers
> - UTL-STD-14_Plant_Performance_Charts.pdf: our chart standard
>
> Cheryl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CUP\_Equipment\_and\_Points.xlsx](inputs/CUP_Equipment_and_Points.xlsx) · Excel workbook, 8 KB
- [CUP\_Plant\_Log\_2026-07.xlsx](inputs/CUP_Plant_Log_2026-07.xlsx) · Excel workbook, 7 KB
- [CUP\_Trend\_2026-07.csv](inputs/CUP_Trend_2026-07.csv) · CSV table, 655 KB
- [Chiller\_Rated\_Performance.pdf](inputs/Chiller_Rated_Performance.pdf) · PDF, 7 KB
- [UTL-STD-14\_Plant\_Performance\_Charts.pdf](inputs/UTL-STD-14_Plant_Performance_Charts.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CUP\_Chart\_Data\_2026-07.xlsx](output/CUP_Chart_Data_2026-07.xlsx) · Excel workbook, 2.4 MB
- [CUP\_Performance\_Charts\_2026-07.pdf](output/CUP_Performance_Charts_2026-07.pdf) · PDF, 283 KB

CUP\_Performance\_Charts\_2026-07.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="CUP_Performance_Charts_2026-07.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CUP_Performance_Charts_2026-07.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Cheryl,
>
> The July chart set is ready: one five-sheet PDF, 11 × 17 landscape, and one Excel workbook with the data behind each sheet.
>
> **What each sheet shows**
>
> | Sheet | Key number |
> |---|---|
> | 1. Plant load and weather | 0.74 kW per ton for the month. Load peaked at 1,780 tons on Thursday, July 23, about 4:15 p.m. |
> | 2. Average-day profile | The average weekday peaks at 1,507 tons between 3 and 4 p.m. Weekends and the holiday peak 21% lower. |
> | 3. Chiller efficiency | Electricity use above rated: Chiller 1, 2.0%; Chiller 2, 8.1%; Chiller 3, 0.7%. |
> | 4. Plant efficiency | The plant averaged 0.74 kW per ton against the 0.75 reference. The busiest hours averaged 0.79. |
> | 5. Chiller 2 brushing | Electricity use above rated fell from 13.7% to 5.0%. Condenser approach fell from 5.1 to 2.1 °F. |
>
> **Questions the committee may ask**
> - **Why does Chiller 2 show 8% on Sheet 3 and 5% on Sheet 5?** The 8% covers all of July, before and after brushing. Both sheets say so.
> - **Why correct for water temperature?** Condenser water averaged 77.5 °F before brushing and 83.1 °F after. Uncorrected, kW per ton drops only from 0.602 to 0.592, which hides most of the change.
> - **Is the remaining 5% what a retube would recover?** The data can't say. The rating is the 2004 factory selection, with no field retest on file. Nine tubes are still plugged, and the log says some hard scale would not come off. Sheet 5 carries a note on this.
>
> **Data left out**
> - **Trend outage:** The trend server was down July 22, 2:00 to 6:45 a.m. The 4.75 hours are shown as a gap, so the monthly totals leave them out.
> - **Chiller 3:** Its flow meter was stuck July 8–9, so those records are left out of Sheet 3. Plant totals are not affected.
>
> **My choices**
> - I corrected Sheet 5 to 81.0 °F, Chiller 2's July average. The percentages above rated do not depend on that choice.
> - The title blocks are dated August 14.
>
> **For Noah:** The "Read me" tab lists each key number, where it is calculated, and the method. The workbook also has Excel versions of the charts, styled a little differently from the PDF. I checked it in LibreOffice, not Excel, so he should look over those charts before reusing them.
>
> Files are in output/:
> - CUP_Performance_Charts_2026-07.pdf
> - CUP_Chart_Data_2026-07.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five sheets are there, print-ready and in plain words. I recalculated the main plant totals and chiller comparisons from the raw data and they matched. The workbook backs up the charts, and no recommendation slipped in.
- **Nothing** (counts). All five sheets follow the university's chart standard, exclude faulty readings correctly, and state the key numbers plainly. The Chiller 2 comparison removes the weather effect as asked, and the workbook matches the printed figures.
- **Nothing**. All five sheets follow the university's chart standard, the key numbers I checked against the raw data hold up, and the wording is plain. The workbook backs up each chart, and no recommendation slipped in.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The five sheets and workbook are accurate, follow the university's chart standard and are ready to print. They show plainly that brushing cut Chiller 2's excess electricity use from 14% to 5% above its rating. Recalculating from the raw data turned up no errors.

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
| What it does best | Sheet 5 fairly separates the brushing effect from hotter weather, showing Chiller 2 at 14% above rating before and 5% after. | Sheet 5 cleanly removes the water temperature effect and shows Chiller 2 going from 14% to 5% above rating, with correct, traceable numbers. | Sheet 5 fairly compares Chiller 2 before and after brushing, with water temperature removed, against its rating, and states the result plainly. |
| What holds it back | Small footnotes are dense and technical for a committee made up mostly of non-engineers. | Small technical footnotes and dense scatter panels, especially on Sheet 3, are harder going for committee members who are not engineers. | Small, dense footnotes and some unexplained technical terms, such as kW per ton against a rated curve, ask a lot of non-engineers. |
| Why this grade | All five sheets follow the university's chart standard, handle the bad sensor and data outage correctly, and state key numbers plainly. The workbook recalculates every printed figure, so Noah can check it. Few professionals would be this careful. | The plant totals and Chiller 2 figures matched my recalculation from the raw data. It follows the university's chart standard, handles the bad sensor and data outage properly, explains results plainly, and includes a live, checkable workbook. | All five sheets follow the university's standard, bad sensor data and the outage are handled correctly, and the key comparison is fair and plainly worded. The workbook has live formulas and lists every excluded record, so checking is easy. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five sheets follow the university's standard, and the main totals and Chiller 2 figures match my recalculation from the raw data. The only slip is a cover-message remark about where one explanation appears; it changes nothing the committee sees.
- **Nothing** (counts). The five sheets are print-ready and follow the university's chart standard, and the main figures I recalculated from the raw data match. The one slip is a cover note remark about where an explanation appears, which misleads nobody.
- **Nothing**. All five sheets follow the standard and read plainly. My recalculation of the Chiller 2 before-and-after figures from the raw data matched. The only slip is one sentence in the cover message, which affects no chart or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says both Sheet 3 and Sheet 5 explain that Chiller 2's 8% covers all of July, before and after brushing. Only Sheet 3 does; Sheet 5 never mentions the 8%. The figures themselves are correct. *(fact or figure)*

The verdict: The five charts and the workbook are accurate, follow the university's chart standard, and show the Chiller 2 brushing result fairly in plain words. The only slip is a line in the cover message that wrongly says Sheet 5 also explains the 8% figure.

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
| What it does best | Sheet 5 shows the brushing result fairly, with water temperature corrected, both periods against the rating, and honest limits on what the data proves. | Sheet 5 removes the water temperature effect and shows plainly that Chiller 2's excess electricity use fell from 14% to 5% after brushing. | Sheet 5 removes the water temperature effect correctly and shows brushing cut Chiller 2's excess electricity from 13.7% to 5.0%, in plain words. |
| What holds it back | The cover message wrongly says Sheet 5 explains Chiller 2's 8% monthly figure, and the small footnotes are dense for non-engineers. | The small footnotes are dense for a lay committee, and the cover message wrongly says Sheet 5 explains the 8% figure. | The cover message wrongly says Sheet 5 explains the 8% July figure, and some reading lines and footnotes run long for lay readers. |
| Why this grade | All five print-ready sheets follow the university's chart standard, handle the bad sensor and data outage correctly, and state key numbers plainly. The workbook recalculates for checking. The only confirmed slip is one harmless sentence in the message. | All five sheets follow the university's standard, bad data is correctly excluded, and the key comparison is fair and easy to read. The workbook lets the checker trace every number. The only confirmed slip is harmless. | All five sheets follow the university's standard, bad data is correctly left out, and the key comparison is fair and easy to read. The workbook can be traced and checked. The only confirmed slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the Sheet 1 totals from the CSV: 828,508 ton-hours, 610,213 kWh, 0.737 kW/ton, peak 1,780 tons at 4:15 p.m. on July 23, 4.75 hours missing. All match.
- Recomputed the Sheet 2 hourly averages with July 3 grouped with weekends: 1,507 and 1,187 tons, 1,142 and 892 kW, 21% lower. All match.
- Applied the standard's start, stop, heat balance and FT-3 exclusions independently: 1,485, 1,818 and 1,736 records. All match.
- Interpolated the rated tables record by record: deviations +2.0%, +8.1% and +0.7%; average condenser water 80.0, 81.0 and 80.4 °F. All match, as do the bin averages and the 12-record rule.
- Recomputed Sheet 4: 739 complete hours, 347 of them above 0.75, and all six bin averages. All match.
- Recomputed Sheet 5: +13.7% before and +5.0% after, corrected 0.626 and 0.576 kW/ton, raw 0.602 and 0.592, approach 5.1 and 2.1 °F. All match.
- Compared the Sheet 1 tab trend columns with the CSV, with no differences. The workbook recalculated in LibreOffice gives the printed key numbers, and no error values were found.
- Checked the chart series ranges in the workbook. They point to the right rows and leave out bins with fewer than 12 records.
- Checked the PDF: five pages at 11 × 17 landscape, smallest type 8 point, fonts embedded, title blocks and reading lines present, nothing overlapping or unreadable.
- Checked the message's claims against the sheets. One does not hold (see mistakes).

Inspector 2:

- Sheet 1 recalculated from the CSV: 828,508 ton-hours, 610,213 kWh, 0.737 kW/ton, peak 1,780 tons in the interval ending July 23 16:15, 4.75 h missing. All match.
- Sheet 2 recalculated with end-of-interval stamps and July 3 grouped with weekends: peaks of 1,507 and 1,187 tons, 1,142 and 892 kW, 21.2% lower. All match.
- Sheet 3 exclusions rebuilt from UTL-STD-14 3.2 and 3.3 and the plant log: 1,485, 1,818 and 1,736 records. Average water temperatures 80.0, 81.0 and 80.4 °F, deviations +2.0%, +8.1% and +0.7%. All match.
- Load bins and the 12-record rule checked: the plotted and omitted bins are right on Sheets 3 and 5.
- FT-3 stuck-meter window checked against the trend: 684 gpm from 09:45 July 8 to 13:45 July 9, the same records that were excluded.
- Sheet 4 recalculated: 739 full hours, 347 above 0.75, bin averages 0.67, 0.71, 0.74, 0.74, 0.77 and 0.79. All match. The busiest hours were also the hottest and most humid.
- Sheet 5 recalculated: 668 and 1,150 records, measured 0.602 and 0.592, corrected 0.626 and 0.576, +13.7% and +5.0%, approach 5.1 and 2.1 °F. All match.
- Workbook checked: Sheet 1 loads, powers, wet bulb and day types match the CSV on every row. Rated tables match the PDF. There are no error cells, and the formulas and chart ranges point to the right data.
- PDF checked: five pages at 11 × 17 landscape, smallest type 8 pt, fonts embedded. Title blocks and reading lines are present, and nothing is cut off or unreadable.
- Message statements checked against the files and the log: the figures, data left out, plugged tubes, remaining hard scale and 2004 rating are all supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sheet 1 totals from recorded intervals: about 828,500 ton-hours and 610,200 plant kWh (sum of all 13 kW points x 0.25 h), so 0.737 kW/ton. Chillers alone are about 450,000 kWh, 0.543 kW/ton. 19 records are missing (4.75 h, July 22 02:00 to 06:45), shown as a gap.
   - The work **agrees**
2. Peak plant load is about 1,780 tons in the interval ending July 23 16:15, from loop flow x (CHWR - CHWS) / 24. Plant power then is about 1,439 kW, also the month's peak.
   - The work **agrees**
3. Sheet 2: weekday average peaks near 1,507 tons and 1,142 kW in the hour ending 16:00, with a low near 838 tons in the hour ending 05:00. Weekends and holidays, with Friday July 3 included, peak near 1,187 tons and 892 kW. Time stamps mark the end of each interval.
   - The work **agrees**
4. Sheet 3 deviation from rated, after the steady-running, heat balance and log exclusions: CH-1 about +2.0% (mean entering condenser water 80.0 F, 0.508 kW/ton), CH-2 about +8.1% for the whole month (81.0 F, 0.596 kW/ton), CH-3 about +0.7% (80.4 F, 0.495 kW/ton). CH-3 records from July 8 09:30 to July 9 13:45 are left out because flow meter FT-3 was stuck at 684 gpm.
   - The work **agrees**
5. Sheet 4: 739 complete clock hours. About 53% (392) are at or below the 0.75 kW/ton reference line. The 200-ton bin averages rise from about 0.67 at 600-800 tons to about 0.79 at 1,600-1,800 tons.
   - The work **agrees**
6. Sheet 5: CH-2 used about 13.7% more power than rated before the brushing (668 records, mean entering condenser water 77.5 F) and about 5.0% more after it (1,147 records, 83.1 F), each record compared with the rated table at its own load and condenser water temperature. That is roughly 8% less power for the same duty. About 5% above rated remains.
   - The work **agrees**
7. Sheet 5: unadjusted CH-2 kW/ton barely moves, about 0.602 before and 0.592 after (under 2%), because condenser water was about 5.7 F warmer after the brushing. The raw comparison hides most of the gain.
   - The work **agrees**
8. Sheet 5: CH-2 mean condenser approach fell from about 5.1 F to 2.1 F at nearly the same average load (742 and 751 tons). In the 80-90% load bin it fell from about 5.6 F to 2.3 F. It rises with load, so it should be compared at like load.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
