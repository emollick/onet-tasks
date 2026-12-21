# Run the August-September 2026 rainfall index

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 19755

> **O\*NET task:** Analyze climate data sets, using techniques such as geophysical fluid dynamics, data assimilation, or numerical modeling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review two months of rain gauge readings, merge them with radar rainfall by optimal interpolation, and produce the final index that settles crop rainfall policies. |
|:---|:---|
| Employer (invented) | Fowl River Index Underwriters, LLC, Mobile, AL |
| To hand over | Excel index workbook and NetCDF file of daily rainfall analysis grids |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Peterson <helen.peterson@fowlriverindex.com>  
> **To:** Jack Reid <jack.reid@fowlriverindex.com>  
> **Date:** Tuesday, October 13, 2026, 8:20 AM  
> **Subject:** FW: Aug-Sep index, final
>
> Jack,
>
> Please run the final Aug-Sep 2026 rainfall index for Robert. Jorge did the last one but he is on the 2027 renewals now, so this one is yours.
>
> Follow RI-03 Rev. 4. I need two files back by end of day Thursday so Elizabeth can review before they go out:
>
> 1. RI_2026_AS_final.xlsx, in the same layout as Jorge's Jun-Jul file
> 2. RI_2026_AS_daily.nc, the daily analysis grids for our records
>
> Danielle has finished collecting the gauges. Her notes are on the Remarks tab. She records what comes in and does not correct it, so the gauge review is still to be done.
>
> Attached:
> - RI-03_Rainfall_Index_Procedure_Rev4.pdf
> - gauges_2026_AS.xlsx
> - qpe_daily_2026_AS.nc
> - program_cells_normals.csv
> - RI_2026_JJ_final.xlsx
>
> Helen
>
> ---------- Forwarded message ----------  
> **From:** Robert Hart <robert.hart@fowlriverindex.com>  
> **To:** Helen Peterson <helen.peterson@fowlriverindex.com>  
> **Date:** Monday, October 12, 2026, 4:47 PM  
> **Subject:** Aug-Sep index, final
>
> Helen,
>
> Gulf Pines Mutual wants the final Aug-Sep index by Friday the 16th so they can start paying the sod, pecan and hay policies. I need all 26 program cells, with the coverage levels marked the way they were for Jun-Jul.
>
> Please make sure the gauge log is complete. I have already had calls from growers around Robertsdale and Atmore who read their own gauges, and if we changed or dropped a station near them I need to be able to tell them which days and why.
>
> Robert
>
> Robert Hart  
> Policy Settlements  
> Fowl River Index Underwriters, LLC  
> Mobile, AL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RI-03\_Rainfall\_Index\_Procedure\_Rev4.pdf](inputs/RI-03_Rainfall_Index_Procedure_Rev4.pdf) · PDF, 84 KB
- [RI\_2026\_JJ\_final.xlsx](inputs/RI_2026_JJ_final.xlsx) · Excel workbook, 17 KB
- [gauges\_2026\_AS.xlsx](inputs/gauges_2026_AS.xlsx) · Excel workbook, 47 KB
- [program\_cells\_normals.csv](inputs/program_cells_normals.csv) · CSV table, 2 KB
- [qpe\_daily\_2026\_AS.nc](inputs/qpe_daily_2026_AS.nc) · machine code (G-code), 192 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RI\_2026\_AS\_daily.nc](output/RI_2026_AS_daily.nc) · machine code (G-code), 765 KB
- [RI\_2026\_AS\_final.xlsx](output/RI_2026_AS_final.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Helen,
>
> The final Aug-Sep 2026 index and the daily grids are done and ready for Elizabeth. All 26 cells are in, laid out like the Jun-Jul file. Twenty cells are below 90, and eight of those are below 70: FR-06, 11, 15, 16, 19, 20, 21 and 26.
>
> **Gauges changed or dropped**
>
> | Station | Days | What I did | Why |
> |---|---|---|---|
> | Atmore | 8/19–9/8 | Withheld | The funnel was blocked, confirmed at the 9/8 field visit. |
> | McIntosh | 8/8–8/16 | Withheld | Zeros were entered while the observer was away. |
> | Elberta | 8/23 | 4.20 corrected to 0.42 | Decimal slip. Radar shows 0.43 and Foley read 0.92. |
> | Silverhill | September | Readings moved one day later; 9/1 withheld | The new volunteer dated each reading a day early. |
>
> **For Robert's calls**
> - **Robertsdale:** the Robertsdale gauge itself was not changed. Silverhill, 5 km away, is the nearest one that was.
> - **Atmore:** all of its other days were kept. Leaving the false zeros in would have put its cell, FR-16, at 60.9 instead of 67.7. It is below 70 either way.
> - The Gauge QC sheet also lists every missing reading and every split weekend total, with dates.
>
> **Please have Danielle confirm two things before this goes out.** The Elberta and Silverhill fixes rest on radar and neighboring gauges, not on a written record. She should check the Elberta card for 8/23 and ask the Silverhill volunteer how the readings were dated. They matter for payment:
> - **Elberta:** without the fix, FR-03 would be 96.5 instead of 78.7.
> - **Silverhill:** without the fix, FR-07 would be 93.3 instead of 73.5, and FR-06 would be 74.5 instead of 68.9. If Silverhill's September were withheld instead of moved, FR-06 would be 70.7 and lose its below-70 mark. That cell has 27 policies.
>
> **For Elizabeth**
> - Ten station-days still differ from raw radar by more than 1.0 in. I kept them because nothing showed the gauges were wrong:
>   - Mobile Regional 8/25 and 8/31
>   - Dauphin Island 8/21
>   - Citronelle 9/20
>   - Mount Vernon 8/22
>   - Jackson 8/14
>   - Millry 9/11
>   - Lucedale 8/29
>   - Pascagoula 9/21 and 9/22
> - Fairhope, Bay Minette and Jackson ran more than 35 percent above radar for the interval. I kept them for the same reason.
> - With each station left out in turn, the analysis has a mean absolute error of 0.85 in., against 1.00 for adjusted radar alone.
>
> **Before release**
> - The Run sheet shows her review as pending.
> - I used October 13, the date of your request, as the run date. Change it if you record it differently.
> - Silverhill's October readings will need the same date check unless the volunteer has been corrected.
>
> Files are in output/:
> - RI_2026_AS_final.xlsx
> - RI_2026_AS_daily.nc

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

- **Nothing**. Rebuilding the calculation from the raw files gave the same results for all 26 areas, the daily maps and the accuracy checks. Faulty gauges were properly found, fixed and explained with dates, so it can go to the reviewer.
- **Nothing** (counts). I recalculated everything from the raw files. All 26 area results, the daily grids and the station checks match. The faulty gauges were found, handled sensibly and logged with dates and reasons, in last interval's layout.
- **Nothing**. I reran the whole calculation from the raw files. All 26 cell results, the daily grids and the accuracy checks matched. The faulty gauges were found, handled sensibly and logged with dates and reasons growers can be told.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The index is right for all 26 cells, and the daily grids match an independent rerun of the procedure. All four faulty gauges were found and handled properly, with dates and reasons a settlements manager can pass to growers. No mistakes were found.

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
| What it does best | It caught all four hidden gauge faults, handled each correctly, and its index figures match an independent rerun of the procedure exactly. | It finds all four faulty gauges, fixes only what the evidence supports, and its index figures match an independent recalculation for every cell. | It finds all four faulty gauges, treats each correctly, and produces index figures and daily grids that an independent recalculation reproduces exactly. |
| What holds it back | It does not mention stations that differed widely from radar but were checked and kept, so the reviewer cannot see those decisions. | It has no short note pointing Robert to the Robertsdale and Atmore changes or to the cells sitting close to a payout threshold. | It does not record which large gauge-radar differences were checked and kept, and no short note points out the gauge changes that matter most. |
| Why this grade | Every cell total, bias factor and daily grid reproduced when recalculated. The bad gauges were found and fixed properly, and the log gives dates and reasons Robert can repeat to growers. Most professionals would slip somewhere. | Payouts depend on these numbers, and recalculating from the raw files gave the same result for all 26 areas. Each gauge change is logged with dates and reasons that can be repeated to growers. | Payouts depend on these numbers, and they are right for all 26 cells. The subtle wrong-date gauge was caught, and the log gives Robert the days and reasons he needs for growers near Robertsdale and Atmore. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the index, daily grids and checking table from the source files, and all matched. The four faulty gauges were found, fixed sensibly and logged with dates and reasons. It is ready for Elizabeth's planned review.
- **Nothing** (counts). I reran the calculation and every cell total and daily map matched. The faulty gauges were found, handled sensibly and logged with dates and reasons. It is ready for Elizabeth's planned review; the suggested gauge confirmations are an extra safeguard.
- **Nothing**. I reran the whole calculation and every cell, daily grid and check figure matched. All four faulty rain gauges were found, handled properly and logged with dates and reasons. It can go to Elizabeth for her planned review.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The rainfall index is correct for all 26 cells: a full recalculation from the source files reproduces the index, daily grids and accuracy checks. The four faulty gauges are properly handled and logged, uncertain fixes are flagged for confirmation, and nothing is wrong.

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
| What it does best | It found all four faulty gauge records, including the subtle one-day date shift at Silverhill, and computed every cell's index exactly to procedure. | It finds all four gauge faults, including the hidden one-day date shift at Silverhill, and the index reproduces exactly for all 26 cells. | It finds all four faulty gauges, including the unflagged one-day date shift at Silverhill, and shows how each main fix changes payments. |
| What holds it back | The Elberta and Silverhill corrections still need outside confirmation, and the covering message is dense for a busy manager. | The Elberta and Silverhill fixes still await confirmation from the observers, and the questionable readings that were kept appear only in the message, not the workbook. | The Elberta and Silverhill corrections rest on inference and still need confirming, and the sheet is headed FINAL while review is pending. |
| Why this grade | I recalculated all 26 cells and the daily grids independently and they matched exactly. Every bad gauge was caught, logged with dates and reasons, and the message shows which corrections change payouts. | My independent rerun matched every cell and the daily grids. Faulty gauges were caught, fixed sensibly and logged with dates and reasons. The message shows which fixes affect payments and what to confirm before release. | My independent rerun matched all 26 index values and the daily grids. Every bad gauge was caught, logged with dates and reasons, and the message flags which fixes affect payouts and need confirming. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole RI-03 Rev. 4 analysis independently (mm conversion for G08, G10 and G33, trace and accumulation handling, monthly bias, optimal interpolation, cell averages). All 26 analysis totals match to 4 decimals and all 26 index values and coverage flags match.
- Bias factors came out at 1.1315 for August and 1.0617 for September, with 2267 of 2318 station-days accepted. All three match the Run sheet and the NetCDF attributes.
- NetCDF precip matches my daily grids to 1e-14. Time, lat and lon are identical to the QPE file, the units are inches, and the attributes give the interval, revision and bias factors.
- Cell centers, counties, policies, AUG\_SEP normals and gauges-in-cell counts all match the cell file and station list.
- Leave-one-out verification: all 38 stations' days, gauge, adjusted QPE and left-out totals match within rounding. The summary formulas are the same as in the Jun-Jul file.
- Screened every station for lag correlation, zeros on days with QPE rain, and decimal slips. The only faults found are the four that were treated: Atmore, McIntosh, Elberta and Silverhill.
- Gauge QC log: all missing periods, all 18 accumulations and their splits, the quoted QPE values and the neighbor readings agree with the inputs.
- Sensitivity figures in the message were rerun and all reproduce: FR-16 60.9, FR-03 96.5, FR-07 93.3, FR-06 74.5 and 70.7.
- The ten station-days over 1.0 in. and the three stations over 35 percent (Fairhope, Bay Minette, Jackson) are exactly the ones my screen finds.
- Message counts are right: 20 cells below 90 and 8 below 70, with the correct cells named.
- Layout compared with the Jun-Jul workbook: same sheets, columns, widths, freeze panes and formulas. I viewed the Index page and the main Gauge QC pages and they are readable.

Inspector 2:

- Rebuilt the RI-03 Rev. 4 run from inputs/ (mm conversion, trace/missing handling, QPE-weighted accumulation splits, monthly bias, optimal interpolation, 0.01 in. cut-off): all 26 cell totals match within 0.00005 in.; every index, coverage mark and gauges-in-cell count agrees.
- Bias factors: I get 1.1315 for August and 1.0617 for September. These match the Run sheet and the NetCDF attributes. Accepted station-days are 2267 of 2318, as stated.
- NetCDF daily grids: they match my analysis to rounding error. The time, lat and lon are identical to the QPE file, the units are inches and the required attributes are present. Cell totals taken from the file reproduce the Index sheet.
- Verification sheet: all 38 stations match my leave-one-out run for days, gauge, adjusted QPE and analysis. The mean absolute errors of 0.85 and 1.00 are right.
- Gauge review: I checked every station against QPE and its neighbors, with lag correlations and tests for zeros and decimal slips. The four faults (Atmore, McIntosh, Elberta, Silverhill) are the only ones with evidence, and the treatment and direction of shift are right.
- Gauge QC log: all missing readings, all 18 accumulations and their splits, and the quoted QPE and neighbor values match the source files.
- Message claims on sensitivity: FR-16 at 60.9, FR-03 at 96.5, FR-07 at 93.3, and FR-06 at 74.5 and 70.7 all reproduce.
- Message claims on outliers: the ten station-days over 1.0 in. and the three stations over 35 percent are complete and correct.
- Extra sensitivity check, not an error in what is stated: without the Elberta fix FR-07 would also move from 73.5 to 77.4 and lose its below-75 mark. The message names only FR-03.
- Normals, policies, counties and cell centers match program\_cells\_normals.csv. The sheet layout, formulas and number formats match the Jun-Jul file.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Four gauge faults need action. G21 Atmore: funnel blocked, zeros 2026-08-19 to 2026-09-08 withheld (remark plus about 4.2 in. of raw QPE fell in the period). G17 McIntosh: portal zeros 2026-08-08 to 08-16 withheld (observer away). G29 Silverhill: September readings from the new volunteer are dated one day early, so move each one day later; 2026-09-01 becomes missing (0.84 and 1.37 in. belong on 9/20 and 9/21). G26 Elberta: 4.20 in. on 2026-08-23 is a decimal slip for 0.42 (QPE 0.43).
   - The work **agrees**
2. Other large gauge-QPE differences (for example G18 on 8/14, G08 on 8/21, G01 on 8/31, G20 on 9/11, G14 on 9/20) have no evidence of error and stay in. G08, G10 and G33 report in mm and are converted. 18 flagged three-day accumulations are split by raw QPE; 11 of them are above zero.
   - The work **agrees**
3. QPE bias factors after review: August 1.131, September 1.062 (sum of accepted gauges over sum of raw QPE in station boxes). 2,267 of 2,318 station-days accepted.
   - The work **agrees**
4. Index by cell (%): FR-01 71.7, FR-02 95.6, FR-03 78.7, FR-04 72.3, FR-05 102.7, FR-06 68.9, FR-07 73.5, FR-08 80.7, FR-09 99.4, FR-10 86.9, FR-11 61.5, FR-12 84.0, FR-13 81.4, FR-14 89.1, FR-15 65.8, FR-16 67.7, FR-17 105.1, FR-18 80.8, FR-19 53.9, FR-20 61.8, FR-21 58.1, FR-22 95.1, FR-23 111.1, FR-24 85.8, FR-25 70.7, FR-26 64.0. Within 0.2 is a match. Withholding rather than correcting G26 lowers FR-03 by 0.6; withholding rather than shifting G29 raises FR-06 by 1.8 and FR-07 by 1.2.
   - The work **agrees**
5. Cells below each coverage level: 8 below 70 (FR-06, 11, 15, 16, 19, 20, 21, 26), 12 below 75, 13 below 80, 17 below 85, 20 below 90. Not triggered at any level: FR-02, 05, 09, 17, 22, 23.
   - The work **agrees**
6. Gauge review changes settlement. With no corrections FR-07 would read about 96 instead of 73.5, FR-03 about 96 instead of 78.7, FR-16 about 61 instead of 67.7 and FR-18 about 75.5 instead of 80.8.
   - The work **agrees**: Gives each fix's effect separately, not combined; those figures reproduce when recalculated.
7. Leave-one-out verification over 38 stations, interval totals: adjusted QPE mean error 0.00, MAE 1.00, RMSE 1.44 in., r 0.89; analysis mean error +0.42, MAE 0.85, RMSE 1.19 in., r 0.93.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
