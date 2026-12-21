# Update degree day normals for gas planning

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 20205

> **O\*NET task:** Analyze historical climate information, such as precipitation or temperature records, to help predict future weather or climate trends.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use 46 winters of daily temperatures to set a small city gas system's new normal, cold, warm and peak heating degree days for the next three winters. |
|:---|:---|
| Employer (invented) | Red Deer Creek Gas Services, Pampa, TX |
| To hand over | Completed Excel weather workbook and a Word letter of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 22) |
| Left for a person after the AI | **15 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alan Le, Gas Superintendent, City of Adair Springs  
> **To:** Dana Martinez, Load and Weather Desk, Red Deer Creek Gas Services, Pampa <dmartinez@reddeercreekgas.com>  
> **Cc:** Wanda Collins, Customer Accounts <wcollins@reddeercreekgas.com>  
> **Date:** Tuesday, September 15, 2026, 8:42 AM  
> **Subject:** Weather numbers for our 2026 Gas Supply Plan
>
> Dana,
>
> We are writing the gas supply plan for the next three winters, 2026-27 through 2028-29, and I need the weather section redone from the temperature record. The plan we have still uses 1981-2010 normals. All three winters under it came in well below plan and we paid for gas we did not take.
>
> Please send me two things:
>
> 1. The load model weather workbook (Excel), filled in with new numbers. Keep the WX_IN tab laid out as it is, because the model reads those cells. Add a tab with HDD by month for every winter back to 1980-81, and tabs showing how you got the normals, the design winters and the peak values.
>
> 2. A letter (Word, two pages at most) that I can attach to the plan. It should say which years or method the new normal is based on and why that is the best guide to the next three winters, what changed from the 2023 plan, and what the cold winter and peak day are based on. Council will ask why we are moving off the old normal, and whether we could still get a February 2021. Please answer both in terms they can follow.
>
> We need one set of numbers to use for all three winters, same as last time. HDD stays base 65. If you think the cold winter, warm winter or peak values should be worked out differently than before, go ahead and tell me what you changed.
>
> We do the Mcf side here, so you can stop at degree days.
>
> Attached are the daily temperatures for our station and the Hale Mesa airport, notes on both stations, Section 3 of the 2023 plan, and the workbook.
>
> I need these by Friday, September 25. The council workshop is October 13.
>
> Thanks,  
> Alan Le

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GSP-2023\_section\_3\_weather\_basis.pdf](inputs/GSP-2023_section_3_weather_basis.pdf) · PDF, 6 KB
- [adair\_springs\_daily.csv](inputs/adair_springs_daily.csv) · CSV table, 829 KB
- [hale\_mesa\_airport\_daily.csv](inputs/hale_mesa_airport_daily.csv) · CSV table, 838 KB
- [load\_model\_weather\_inputs.xlsx](inputs/load_model_weather_inputs.xlsx) · Excel workbook, 8 KB
- [station\_notes.txt](inputs/station_notes.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_model\_weather\_inputs.xlsx](output/load_model_weather_inputs.xlsx) · Excel workbook, 53 KB
- [weather\_basis\_letter\_2026\_plan.docx](output/weather_basis_letter_2026_plan.docx) · Word document, 79 KB

weather\_basis\_letter\_2026\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="weather_basis_letter_2026_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="weather_basis_letter_2026_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Alan,
>
> The weather workbook and the two-page letter for the plan are ready. One set of numbers covers all three winters, base 65.
>
> | HDD | 2023 plan | New |
> |---|---|---|
> | Normal, Nov–Mar | 3,679 | 3,433 |
> | Cold winter, 1-in-10 | 4,131 | 3,841 |
> | Warm winter, 1-in-10 | 3,227 | 3,025 |
> | Peak day, 1-in-10 / 1-in-30 | 60 / 66 | 61 / 67 |
> | Peak 3 days, 1-in-10 / 1-in-30 | 173 / 192 | 175 / 195 |
>
> **What I changed**
> - **Normal:** It is now the average of the last 15 winters, 2011-12 to 2025-26. Tested on past three-winter periods, the old normal missed by 224 HDD on average and the 15-winter average by 123. Averages of 10, 12 and 20 winters tested about as well; all four give a normal between 3,433 and 3,514.
> - **Cold and warm winters:** The formula is the same, but the year-to-year spread now comes from all 46 winters. Fifteen are too few for that.
> - **Peaks:** The method is the same, with 13 more winters added, including February 2021. Average winters have turned milder, but the coldest days have not.
>
> **Before the workshop**
> - **The new normal is not a low forecast.** Your last three winters would still have come in under it, by 95 HDD on average instead of 341.
> - **February goes up**, from 702 to 742, while the other heating-season months come down. Someone will likely ask.
> - **The lower cold winter means less firm supply and storage.** Two of the last 15 winters, 2018-19 and 2022-23, were colder than 3,841.
>
> **Question for you**
> - Do you want the plan to cover a repeat of February 15, 2021? That day was 69 HDD, 2 above the new 1-in-30 peak. I left the peak cells at their labeled odds. If yes, also run the model at 69.
>
> **Please check**
> - I labeled the plan GSP-2026-01, following the last one. Correct cell B3 on WX_IN if the number is different.
> - The letter is dated September 25 and still needs a signature.
>
> The WX_IN layout is unchanged, with typed values in the yellow cells. The added tabs show HDD by month and how each figure was worked out. Running the old method on your files gives back the 2023 plan's numbers, so the change in the normal comes from the weather.
>
> Dana Martinez  
> Load and Weather Desk
>
> Files are in output/:
> - load_model_weather_inputs.xlsx
> - weather_basis_letter_2026_plan.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 25 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The season totals, normals and peak statistics match my recalculation from the daily temperatures. The model tab keeps its layout, and the two-page letter answers both Council questions. The known faults are small wording and labelling points that change no planning number.
- **Nothing** (the middle answer). The model's input cells are filled in correctly with the layout unchanged, and the two-page letter answers every question the council will ask. The confirmed faults are small wording and labelling points that change no planning number.
- **Nothing**. Recalculating from the daily temperatures gave the same season totals and normal. The model's input tab keeps its layout, and the letter answers Council's questions plainly. The known faults are small wording and labelling points that change no planning number.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Check year-to-year swings, then replace the steadiness claim in the letter and workbook Normals note with reasons the record supports, disclosing the 53 drop as 2010-11 left.
- **25 minutes** (counts). Remove the steadiness claim from the letter and the workbook's Normals note, justify 15 winters on grounds the record supports, and say dropping cold 2010-11 lowered the average by 53.
- **25 minutes**. Remove the steadiness claim from the letter and the workbook's Normals note, justify 15 winters on grounds the record supports, and disclose the 53-point drop after 2010-11 left the average.

**Confirmed mistakes**

Mistakes that matter:

1. The work justifies a 15-winter average as steadier than shorter ones and not swung by one odd winter. The record shows it no steadier than 12 winters, and losing the cold 2010-11 winter helped cut it by 53 in the last year. *(reasoning or advice)*

Slips that would do no harm:

1. The letter says the cold-winter allowance comes from all 46 winters but omits that it is measured around a declining trend line. Anyone following the letter would get 3,868, not 3,841. Only the workbook explains this. *(missing)*
2. In the workbook's comparison of methods, the column headed 'Against 2023 plan' subtracts a recomputed 3,680.5 instead of the plan's 3,679. The chosen normal shows as 248 lower there, but 246 lower elsewhere. *(fact or figure)*

The verdict: The weather figures are sound: they reproduce from the daily records, fit the model's layout, and the letter answers the Council's questions plainly. The weak spot is the reason given for choosing 15 winters, which the record does not support, though the choice itself is defensible.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It reproduces the old plan's figures from raw daily data, then tests competing normals against later winters before recommending one usable set of numbers. | Every season total rebuilds correctly from the raw daily file, and the choice of normal is tested against what the following winters actually did. | It reproduces the old plan's figures from raw data, then tests each candidate normal against later winters, so the new numbers can be trusted and defended. |
| What holds it back | The stated reason for choosing 15 winters, that one odd winter does not swing it, is not supported by the record. | It tells Council a 15-winter average is not swung by one odd winter, which the record does not support. | The stated reason for choosing 15 winters, that it is steadier and not swung by one odd winter, is not borne out by the record. |
| Why this grade | The numbers are sound, traceable and ready for the model, and the two-page letter answers both council questions plainly. One argument for 15 winters is overstated, but nearby choices give similar normals, so the plan still holds. | The numbers are right and ready for the model, and the two-page letter answers both Council questions plainly. One supporting reason for 15 winters is overstated, but the test results still support the recommended figure. | The numbers are sound, traceable and ready for the model, and the two-page letter answers Council's questions plainly. One argument for 15 winters is overstated, but the letter admits nearby choices perform about equally. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every number the model reads matches a fresh calculation from the temperature files, and the letter answers both Council questions plainly. The loosely described spread is explained in the workbook, and neither known fault changes a number or decision.
- **Nothing** (the middle answer). The numbers trace to the temperature record, the old method reproduces the 2023 plan, and the letter answers both council questions. The trend-line detail missing from the letter is in the workbook and changes no figure.
- **Nothing**. I recalculated the normals and peaks from the raw temperatures and they match. The model sheet's layout is intact, and the letter answers Council's questions. The trend-line detail missing from the letter is explained in the workbook and changes no figure.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Reword the cold and warm winter explanation in the letter and message to say the spread is measured around a declining trend line, and why; the figures stay.
- **15 minutes** (counts). Reword the cold and warm winter explanation in the letter and message to say the spread is measured around the long-term declining trend, and why; the figures stay.
- **15 minutes**. Reword the cold and warm winter explanation in the letter and message to say the spread is measured around the long-term declining trend, and why; the figures stay unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The letter and message say the cold and warm winter spread now uses all 46 winters, and the message adds "the formula is the same". Neither says it is now measured around a declining trend line. The method as described gives 3,868, not 3,841. *(missing)*

Slips that would do no harm:

1. The Normals tab defends 15 winters over the better-testing 12 by calling 15 "steadier from plan to plan". The record shows otherwise: since 2010-11 the 15-winter average has shifted more between plans, about 46 degree days against 35. *(reasoning or advice)*

The verdict: The numbers are sound, trace back to the station records and fill the model sheet correctly, and the letter answers Council's questions plainly. Its main fault is that the letter and message leave out one change in how the cold and warm winters were calculated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It tests each candidate normal against what later winters actually did, then explains the choice and February 2021 in terms a council can follow. | It tests several ways of setting the normal against past three-winter periods, reproduces the old plan's numbers, and answers both council questions plainly. | It tests the new normal against past three-winter periods, reproduces the old plan's figures, and answers both council questions in plain, usable terms. |
| What holds it back | The letter and message omit that the cold and warm winter spread is measured around a declining trend line; only the workbook says so. | The letter and message do not say the cold and warm winter spread is measured around a declining trend line; only the workbook does. | The letter and message omit that the cold and warm winter spread is measured around a trend line; only the workbook says so. |
| Why this grade | The model tab is filled correctly with its layout intact, the old plan's numbers are reproduced, and both council questions get direct answers. The undisclosed trend-line step shifts the cold winter by under 1 percent and is documented in the workbook. | The model sheet is ready to use, every figure traces to live formulas, and the two-page letter suits a council. The undisclosed trend-line step shifts the cold winter by under 1 percent and is explained in the workbook. | The model cells are filled correctly with the layout intact, the working is traceable, and the two-page letter suits a council. The undisclosed trend-line step shifts the cold winter by under 1 percent and is explained in the workbook. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says each normal was compared 'with the three winters that followed' and missed by 224 or 123 HDD on average. It does not say the comparison is with the average of those three winters. A council reader could take 123 as the typical miss for a winter, which is about twice that.
  - Dropped: The misses are correct for a three-winter normal tested against three-winter averages. The workbook states this, and the letter says the normal forecasts no single winter.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt daily HDD from both station files (10 flagged values rejected, gaps filled from Hale Mesa plus the monthly offset). All 46 winters by month match the HDD tab, and 273 filled days of 16,801 match.
- Reproduced the 2023 plan normals (monthly), the 4,131 cold winter, peaks 60/66 and 173/192, and the three actual seasons 3,299/3,296/3,420.
- Recalculated the new normal: the 15-winter average is 3,432.5, or 3,433 from rounded months. All monthly values in WX\_IN are right.
- Recalculated the design winters: 3,841 and 3,025 come only from the spread about a trend line (318.5). The plain 46-winter standard deviation is 340.2, giving 3,868 and 2,998.
- Recalculated the Gumbel peaks: 61.4/67.2 and 175.3/195.1, as submitted. The February 2021 odds (1 in 42, about 7% in three winters), resampling ranges and GEV/maximum likelihood cross-checks also reproduce.
- Re-ran the normal back-test: misses of 120/105/123/140/159/224 match. They are measured against three-winter averages, not single winters.
- Compared WX\_IN cell by cell with the original: layout, formats and fills are unchanged, only values and labels were updated. No formula errors, and all match checks say Yes.
- Checked station claims: the yearly offset is 1.0 to 1.3°F, Hale Mesa declines about 9.8 HDD a winter, and there is no downward trend since 1999-2000. All hold.
- Tested the 'steadier from plan to plan' claim by measuring three-year changes in the 10, 12, 15 and 20-winter averages. It does not hold against 12 winters.
- Viewed the letter pages and chart: two pages, readable, the chart matches the data, and both council questions are answered.

Inspector 2:

- Rebuilt daily HDD from both CSVs (10 flagged values rejected, gaps filled from Hale Mesa plus monthly offset, half degree rounded up): all 46 winters x 12 months and the filled-day counts match the 'HDD by month' tab exactly
- Repeated the 2014 method: 1981-82 to 2010-11 monthly normals, 4,131/3,227 design winters and 60/66/173/192 peaks all reproduce the 2023 plan
- 15-winter normal: 3,432.5, and the rounded months sum to 3,433. All WX\_IN months match
- Alternative averages (10, 12, 20, 30 winters and 1991-92 to 2020-21): 3,488, 3,480, 3,514, 3,501 and 3,551, as stated
- Back-test tab: formula ranges traced; average misses of 224, 159, 140, 123, 105 and 120 are consistent with the season totals
- Design winters: 3,433 +/- 1.28 x 318.5 (standard error about the trend line) gives 3,841/3,025. The plain 46-winter SD is 340.2, which gives 3,868/2,998
- Gumbel method-of-moments peaks on 46 winters: 61.4, 67.2, 175.3 and 195.1, matching 61/67/175/195
- February 15, 2021: high 4, low -12, 69 HDD, three-day total 193. Fitted odds about 1 in 42 per winter and about 7% over three winters, as the letter says
- Letter claims on 3,788 vs 3,465, 11 of 15 winters below the old normal, 95 vs 341 HDD, two winters above 3,841, no steady drop since 1999-2000, and the same decline at Hale Mesa all check out
- Peaks tab cross-checks (resampling range, GEV and Gumbel maximum-likelihood fits, 10-day totals of 575 vs 544) reproduced
- WX\_IN compared cell by cell with the original: same layout, fills, number formats and formulas; only the values and labels changed
- Letter page images: two pages, readable, with tables and chart matching the workbook
- All requested items present: filled WX\_IN, HDD-by-month tab, normals, design and peak tabs, and a letter answering both Council questions

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Record: 273 of 16,863 days need filling (204 days with no row, 59 with one blank element, 10 with a failed quality flag). Adair Springs averages about 0.7 F warmer than Hale Mesa in TMAX and 1.6 F warmer in TMIN in every month, with no step at the 1987 or 1996 station changes, so no homogeneity adjustment is needed.
   - The work **agrees**
2. The old numbers reproduce from the files: 1981-82 to 2010-11 averages are 3,679 HDD for Nov-Mar and 4,303 for Jul-Jun, SD of Nov-Mar 353. Recent Nov-Mar totals are 3,299 (2023-24), 3,296 (2024-25) and 3,420 (2025-26). Small differences of a few HDD from the fill method are fine.
   - The work **agrees**
3. Nov-Mar HDD is falling about 96 per decade over 1980-81 to 2025-26 (t about -2.7); Jul-Jun is falling about 128 per decade (t about -3.2). Eleven of the last 15 winters were below 3,679.
   - The work **agrees**
4. New normal: a recent-period or trend-based value, about 3,360 to 3,510 for Nov-Mar, all about 5 to 9 percent below 3,679. Candidates: last 30 years 3,501, last 20 years 3,514, last 15 years 3,433, last 10 years 3,488, 46-year trend line at 2027-28 3,364, 1991-92 to 2020-21 average 3,551. Last 15 years by month: Sep 20, Oct 235, Nov 539, Dec 824, Jan 841, Feb 742, Mar 487, Apr 248, May 41, Jun 1, Jul-Jun 3,977.
   - The work **agrees**
5. Backtest for plans starting 2010-11 to 2023-24, mean error of Nov-Mar against the next three winters: prior 30 years +131 (RMSE 196), prior 15 years +36 (149), prior 10 years +28 (144), full-record trend line -68 (174). This supports a 10 to 20 year average over a 30-year one.
   - The work **agrees**
6. Design winters: with the 15-year normal and the trend-residual SD of 319, cold 1-in-10 is about 3,840 and warm about 3,025. With other reasonable choices of normal and SD, cold is about 3,700 to 3,950 and warm about 2,930 to 3,175. Values must match the chosen normal, and months must sum to the season.
   - The work **agrees**
7. Peak values, Gumbel by moments on all 46 winters: peak day 61 at 1-in-10 and 67 at 1-in-30; three-day total 175 at 1-in-10 and 195 at 1-in-30. GEV or maximum likelihood fits give 61 to 62, 67 to 68, 175 to 178 and 189 to 199. They go up slightly from 60, 66, 173 and 192 even though the normal goes down.
   - The work **agrees**
8. February 2021: Feb 15, 2021 was 69 HDD (high 4, low -12), the highest day in the record, and the three-day total was 193. It is roughly a 1-in-40 day on the fit, and the coldest day of the winter shows no downward trend, so it can still happen and lies above the 1-in-30 peak day of 67.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
