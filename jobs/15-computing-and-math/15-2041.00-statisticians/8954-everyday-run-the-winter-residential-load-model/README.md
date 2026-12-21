# Run the winter residential load model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8954

> **O\*NET task:** Process large amounts of data for statistical modeling and graphic analysis, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a winter of hourly electric meter reads into a load dataset, fit 24 hourly weather models, estimate design-day peaks and chart the results. |
|:---|:---|
| Employer (invented) | Oconee Southern Power, Atlanta, GA |
| To hand over | Excel results workbook and five-page PDF chart pack |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **10 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Darnell Hunter <dhunter@oconeesouthern.com>  
> **To:** Aisha Gardner <agardner@oconeesouthern.com>  
> **Cc:** Kimberly Owens <kowens@oconeesouthern.com>  
> **Date:** Monday, April 13, 2026, 9:18 AM  
> **Subject:** Winter residential run
>
> Hey Aisha,
>
> Hope the weekend was good. February reads are finally closed, so it's time for the winter residential weather response run. Steven pulled the interval data for the sample, all three months, and I've put everything else in the same folder: roster, weather, design-day temps, the LR-07 run sheet and last season's workbook.
>
> It's the usual routine. Roll the interval reads up to hourly class load, line it up with the weather, fit the hourly models and run the design days through them. The run sheet has all the particulars, and nothing has changed since last year except the data.
>
> What I need back:
>
> - The results workbook (.xlsx), same tabs as the run sheet, with the full Hourly tab in it. Call it RS_winter_response_W2526.xlsx.
> - The five-page chart pack (.pdf). Call it RS_winter_charts_W2526.pdf.
>
> Kimberly's group loads the Design day tab straight into their peak forecast, so please keep that one laid out exactly like last season's. The charts go up on the screen at the winter peak review on Thursday. Half the room will be operations folks who only see this stuff once a year, so make them easy to read from the back row.
>
> If you can get both to me by end of day Wednesday, that gives me a little time to flip through them before the meeting. Use whatever software you like.
>
> Thanks much,  
> Darnell
>
> Darnell Hunter  
> Manager, Load Research  
> Oconee Southern Power, Atlanta

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LR-07\_run\_sheet\_rev6.docx](inputs/LR-07_run_sheet_rev6.docx) · Word document, 40 KB
- [RS\_LR\_INTERVAL\_202512.csv](inputs/RS_LR_INTERVAL_202512.csv) · CSV table, 715 KB
- [RS\_LR\_INTERVAL\_202601.csv](inputs/RS_LR_INTERVAL_202601.csv) · CSV table, 713 KB
- [RS\_LR\_INTERVAL\_202602.csv](inputs/RS_LR_INTERVAL_202602.csv) · CSV table, 637 KB
- [RS\_sample\_roster\_W2526.xlsx](inputs/RS_sample_roster_W2526.xlsx) · Excel workbook, 12 KB
- [RS\_winter\_response\_W2425\_archive.xlsx](inputs/RS_winter_response_W2425_archive.xlsx) · Excel workbook, 11 KB
- [design\_day\_temps\_winter.xlsx](inputs/design_day_temps_winter.xlsx) · Excel workbook, 6 KB
- [wx\_hourly\_20251130\_20260228.csv](inputs/wx_hourly_20251130_20260228.csv) · CSV table, 273 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RS\_winter\_charts\_W2526.pdf](output/RS_winter_charts_W2526.pdf) · PDF, 107 KB
- [RS\_winter\_response\_W2526.xlsx](output/RS_winter_response_W2526.xlsx) · Excel workbook, 207 KB

RS\_winter\_charts\_W2526.pdf (the first 4 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="RS_winter_charts_W2526.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RS_winter_charts_W2526.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="RS_winter_charts_W2526.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="RS_winter_charts_W2526.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Darnell,
>
> The winter residential results workbook and the five-page chart pack are done. The Design day tab has exactly the same layout as last season's, so Kimberly's load should work unchanged. The run follows LR-07 as written. As a check, I ran last season's coefficients through my design-day step and got last season's numbers back.
>
> | | This season | Last season |
> |---|---|---|
> | Season peak | 4,588 MW, Jan 22, HE8, 13°F | 4,273 MW, Jan 21, HE7, 13°F |
> | 1-in-2 design peak | 3,931 MW, HE8 | 3,745 MW, HE8 |
> | 1-in-10 design peak | 4,934 MW, HE8 | 4,692 MW, HE8 |
> | Base temperature | 60°F | 59°F |
> | Pooled RMSE (kW per customer) | 0.083 | 0.080 |
>
> **Before Thursday**
>
> - **The 5% rise in design peaks is not firm growth.** Customer count explains about 1.5 points of it. The rest is higher use per customer. I estimate sampling error at roughly ±200 MW on the 1-in-2 peak and ±280 MW on the 1-in-10 (one standard error), about the size of the increase.
> - **The 1-in-10 peak leans on two mornings, January 21 and 22.** The coldest hour this season was about 13°F, and the 1-in-10 day goes down to 8°F. Without those two days, the 1-in-10 peak would be about 4,750 MW.
>
> **For Kimberly: use care with the off-peak hours**
>
> The HE8 peaks are not affected by either of these. Both come from the strip-heat (AUX) rule, which needs 5 days below 32°F in an hour.
>
> - **Late evening is probably low.** HE12, HE13, HE23 and HE24 had the AUX term last season but fell short of 5 days this time. On the night of January 20, actual load ran up to 423 MW above the model. Keeping the term would raise the 1-in-10 by about 360 MW in HE23 and 480 MW in HE24. It also explains part of the sharp drop after HE11 on chart 5.
> - **HE1 may be high.** It has exactly 5 days, so the term stays in. The 1-in-10 value is 3,104 MW, up 26% from last season. With one fewer cold day it would be about 2,610 MW.
>
> **Question for you and Kimberly**
>
> - Should the AUX rule stand for this forecast? I applied it as written. If you change it, only the off-peak hours move.
>
> **Data notes**
>
> - All 140 sample points are in, with 135 to 140 reporting in any hour.
> - I joined the two meter exchanges (RS1023 and RS1098) into continuous points. Two points closed during the season (RS1059 and RS1122).
> - Macon had one 9-hour weather gap on January 6–7, so I reweighted Atlanta and Athens for those hours.
> - The charts are in MW at the meter, before losses.
>
> Files are in output/:
> - RS_winter_response_W2526.xlsx
> - RS_winter_charts_W2526.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the hourly loads, temperatures, models and design-day results from the source files and they match. The Design day tab keeps last season's layout, and the five charts are correct and easy to read.
- **Nothing** (counts). I rebuilt the figures from the raw meter and weather files and they match. The forecast tab follows last season's layout exactly, and the five charts are correct, clearly labelled and easy to read on a screen.
- **Nothing**. I reran the whole calculation from the raw files and every figure matched. The Design day tab is laid out exactly like last season's, and the five charts are accurate, clear and readable from a distance.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the run sheet, and its loads, temperatures, regressions and design-day peaks all match a full recalculation from the raw files. The Design day tab keeps last season's layout, and the five charts are clear and correctly labelled. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every load, temperature, model and design-day figure reproduces from the raw files, and the planning tab matches last season's layout exactly. | The hourly loads, weather and fitted model match an independent rerun of the run sheet, and the Design day tab copies last season's layout. | The hourly loads and model fit reproduce from the source files, and the Design day tab matches last season's layout for direct loading. |
| What holds it back | The artificial drop in the 1-in-10 load after hour 11 is mentioned only in a small chart footnote, not raised with planners. | The missing strip-heat term after hour 11, which affects the planners' 1-in-10 figures, appears only in small print on the last chart. | The effect of dropping the strip-heat term after hour 11, and the large overnight design-load jump, get only a small chart footnote or no mention. |
| Why this grade | I rebuilt the results from the source data and they matched. The forecast tab can be loaded as is, and the charts use plain headlines, large labels and clear callouts that a once-a-year audience can follow. | The numbers hold up when recalculated, and the planners can load their tab as it is. The charts use plain headlines, large labels and marked peaks that occasional viewers can follow. Most professionals' chart packs would be rougher. | The numbers check out against the raw data, every requested tab and chart is there, and the charts use plain headlines that occasional viewers can follow. Only a fuller warning about one modelling quirk is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the results from the raw files and they match. Kimberly's tab keeps last season's layout, and the charts read clearly. The message's doubt about one overnight hour is overcautious, but the delivered figure is right.
- **Nothing** (the middle answer). Rebuilding the run from the raw files gave the same loads, model and design-day figures. The layout matches last season's and the charts read clearly. One overcautious note about a midnight-hour figure leaves the correct workbook number unchanged.
- **Nothing**. I reran the calculation from the raw files and the workbook's results matched. The layout matches last season's and the charts read clearly. One cautious remark about a single overnight hour is mistaken, but the delivered figure is right.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the message's midnight-to-1 a.m. warning to say 3,104 MW is supported by actual load on January 21 and 22, and drop the 2,610 MW alternative.
- **10 minutes** (counts). Rewrite the message's midnight-to-1 a.m. warning to say 3,104 MW is supported by metered load on the coldest nights, drop the 2,610 alternative, and adjust the surrounding wording.
- **15 minutes**. Rewrite the message's midnight-to-1 a.m. warning: keep 3,104 MW, drop the 2,610 alternative, and cite the 2,827 MW actually recorded at about 20°F; the workbook and charts stay unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The message warns that the midnight-to-1 a.m. 1-in-10 load (3,104 MW) may be too high and suggests about 2,610 MW. The data support 3,104: actual load reached 2,827 MW on a warmer night, so 2,610 is clearly too low. *(reasoning or advice)*

The verdict: The workbook's loads, models and design peaks all match a full rebuild from the raw data, and the five charts are accurate and readable. The one fault is a note in the message wrongly suggesting the midnight-to-1 a.m. forecast is too high.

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
| What it does best | Every load, coefficient and design-day figure I recomputed from the raw reads matched, and the forecast tab keeps last season's exact layout. | Every workbook figure I re-ran matched the run sheet's method, and it flags that the strip-heat rule leaves late-evening design loads too low. | Every design-day load matches an independent rebuild from the raw meter and weather files, in exactly the layout the forecast group loads. |
| What holds it back | The message wrongly suggests the midnight-to-1 a.m. extreme-day load may be too high, when actual readings support the figure delivered. | The message wrongly suggests the midnight-to-1 a.m. 1-in-10 load may be too high, when actual cold-night load supports the reported figure. | The message wrongly suggests the midnight-to-1 a.m. extreme-day load may be too high, when actual readings on a milder night support it. |
| Why this grade | The numbers are right, the charts read from the back row, and it flags a rule that understates late-evening load. One mistaken caution about a single overnight hour sits only in the message, not the files. | My independent rerun reproduced the loads, base temperature and design peaks. Charts are plain and readable from a distance, and the message raises the real forecasting risk. One misguided caution about a single off-peak hour changes no delivered number. | The numbers are right, the charts read easily from a distance, and the message flags real forecast risks most analysts would miss. One caution about a single overnight hour is mistaken, but it changes no delivered figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 2,160 hourly rows from the raw interval, roster and weather files. Stratum means, points reporting, class kW, MW, HD, LAG, AUX, WKHOL, fitted and residual all match to rounding. Three temperatures differ by 0.01 from rounding ties.
- Checked meter exchanges (RS1023, RS1098), closed accounts (RS1059, RS1122), M hours, FM-16 exclusion, short weather gaps and the 9-hour Macon gap. All were handled as LR-07 says.
- Refitted the 24 regressions at bases 50 to 65. The best base is 60, SSE matches within 0.0002, pooled RMSE is 0.0830, and all coefficients, SEs, R2 and RMSE match.
- Reran both design days. Every HE matches, with peaks of 3,931.2 and 4,933.7 MW at HE8.
- Ran last season's coefficients through the design-day step. They reproduce the archive values, as the message says.
- Compared the Summary, Base search, Coefficients and Design day layouts with the archive. Tabs, headers, order and number formats are the same.
- Bootstrapped the sample points by stratum. SE is about 192 MW for 1-in-2 and 272 MW for 1-in-10, which supports the message's ±200 and ±280.
- Refitted without January 21 and 22. The 1-in-10 peak is 4,750 MW, as stated.
- Kept AUX in the dropped hours. The 1-in-10 rises 358 MW in HE23 and 478 MW in HE24, as stated. Base and HE8 peaks do not change.
- Looked at all five chart pages. Letter landscape, right order, labels agree with the data, nothing unreadable or overlapping.
- Tested the HE1 caution by dropping each cold day in turn and comparing with actual HE1 loads. The caution is not supported.

Inspector 2:

- Rebuilt class load from the raw interval files by sample point, with A and E reads used, M hours left out and the meter exchanges joined. All 2,160 hours of stratum means, points reporting, kW per customer and MW match the Hourly tab to rounding.
- Rebuilt the weighted temperature from FM-15 reads only, with gaps of 6 hours or less filled by straight line and Macon left out for its 9-hour gap. It matches everywhere, apart from 0.01°F half-rounding in 3 hours.
- Refitted the 24 regressions at bases 50 to 65°F. Base 60, pooled SSE 14.146, RMSE 0.0830, all coefficients, standard errors, R2 and the AUX exclusions match.
- Recomputed the design days. All 48 MW values match to within 0.1 MW, and the peaks are 3,931 and 4,934 MW at HE8.
- Ran last season's coefficients through the design-day step. It reproduces the archive to rounding, as the message claims.
- Compared tab order, headers, number formats and layout with the archive. The Design day tab is laid out identically.
- Checked the message's sensitivity figures: 4,750 MW without Jan 21-22, +358 and +478 MW in HE23 and HE24 with AUX kept, 2,608 MW for HE1 without AUX, and a 423 MW miss on Jan 20. All reproduce.
- Bootstrapped the sample points. Standard errors are about 192 and 272 MW, consistent with the stated ±200 and ±280.
- Checked the message's data notes (135 to 140 points reporting, two exchanges, two closures, the Macon gap). All are true.
- Viewed all five chart pages. Order, page size, labels, peak values and headline claims match the data, and nothing is unreadable.
- Tested the HE1 'may be high' warning against actual loads on the cold nights. The data do not support it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Season average class load 1.510 kW per customer over 2,160 hours: stratum means by hour, weighted by customer shares (296,814 / 412,377 / 308,562 / 168,667 of 1,186,420). An unweighted mean of points gives about 1.679 and is wrong.
   - The work **agrees**
2. Season peak 3.867 kW per customer, 4,588 MW, on Thursday 01/22/2026 HE08 EST, at weighted temperature 13.07 F.
   - The work **agrees**
3. Points reporting per hour run from 135 to 140; 142 meters map to 140 sample points (two exchanges, RS1023 and RS1098; two closed accounts, RS1059 and RS1122).
   - The work **agrees**
4. Base temperature 60 F, lowest pooled SSE 14.146 (59 F: 14.209; 61 F: 14.206). Pooled RMSE 0.0830 on 2053 degrees of freedom (107 coefficients).
   - The work **agrees**
5. AUX is kept for HE01 to HE11 only (5 to 30 days below 32 F) and left out of HE12 to HE24 (1 to 4 days).
   - The work **agrees**
6. HE08 equation: intercept 0.9962, HD 0.0295, LAG 0.0182, WKHOL -0.1277, AUX 0.0380, R-squared 0.950, RMSE 0.1078.
   - The work **agrees**
7. 1-in-2 design peak 3.314 kW per customer, 3,931 MW, at HE08 (last season 3.204 kW, 3,745 MW).
   - The work **agrees**
8. 1-in-10 design peak 4.158 kW per customer, 4,934 MW, at HE08 (last season 4.014 kW, 4,692 MW). Its 8 F low is below the season's coldest hour of 12.92 F, so it extrapolates.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
