# Forecast Sycamore Fork water demand through 2045

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16336

> **O\*NET task:** Gather and analyze water use data to forecast water demand.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the yearly 20-year average-day and maximum-day water demand forecast for one company water system, in low, base and high cases, from billing, production and growth records. |
|:---|:---|
| Employer (invented) | Highland Rim Water Company, Nashville, TN |
| To hand over | Excel workbook with a one-page printable summary |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sycamore-fork**, Monday, February 9, 2026
>
> **Crystal Ruiz** 8:42 AM  
> Good morning Minh! Hope you got some rest this weekend. Sycamore Fork is due for its yearly demand forecast and I'd love for you to take it. 2025 is closed out, so the base years are 2023-2025 and the forecast runs 2026 through 2045, low, base and high, per EP-07.
>
> **Crystal Ruiz** 8:46 AM  
> What I need back is one Excel workbook (.xlsx). Please make the front sheet a summary that prints on one landscape page, same layout as last year's from Fenner Tate, chart included. Lawrence hands that page out at capital planning on Tuesday the 17th. Put your working sheets behind it, with live formulas from the assumptions through to the summary. All we ever got last year was the PDF, and it would be so nice to just roll ours forward next winter.
>
> **Gabriel Mensah** 8:51 AM  
> Morning! Daily production export is in the folder, 2019 through 2025. Last column is what the operators wrote down that day.
>
> **Crystal Ruiz** 8:55 AM  
> Thank you Gabriel! Barbara's billing report and Mark's development tracker are in there too, plus the new household projections and the letters from Brannock Foods and Hollis Mill.
>
> **Crystal Ruiz** 8:58 AM  
> Lawrence always asks the same two things, so please answer them in a few lines under the table: what year does max day go over 80% of the plant, and why is that different from last year's forecast? He'll also want to see how 2025 came out against what we predicted.
>
> **Crystal Ruiz** 8:59 AM  
> End of day Friday is plenty of time. Thank you so much, I really appreciate you picking this one up 🙂

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-22\_Brannock\_Foods\_water\_use.eml](inputs/2026-01-22_Brannock_Foods_water_use.eml) · email, 1 KB
- [2026-01-29\_Hollis\_Mill\_UD\_nominations.eml](inputs/2026-01-29_Hollis_Mill_UD_nominations.eml) · email, 1 KB
- [EP-07\_Water\_Demand\_Forecasting\_Rev3.docx](inputs/EP-07_Water_Demand_Forecasting_Rev3.docx) · Word document, 40 KB
- [MCPC\_household\_projections\_2025\_series.pdf](inputs/MCPC_household_projections_2025_series.pdf) · PDF, 4 KB
- [SYF\_billing\_by\_class\_2019-2025.xlsx](inputs/SYF_billing_by_class_2019-2025.xlsx) · Excel workbook, 30 KB
- [SYF\_daily\_production\_2019-2025.csv](inputs/SYF_daily_production_2019-2025.csv) · CSV table, 97 KB
- [SYF\_development\_tracker\_2026-01-30.xlsx](inputs/SYF_development_tracker_2026-01-30.xlsx) · Excel workbook, 8 KB
- [SYF\_forecast\_summary\_Feb\_2025.pdf](inputs/SYF_forecast_summary_Feb_2025.pdf) · PDF, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SYF\_Demand\_Forecast\_2026-2045.xlsx](output/SYF_Demand_Forecast_2026-2045.xlsx) · Excel workbook, 465 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Crystal, the Sycamore Fork forecast workbook is ready. The front sheet is Lawrence's page, in last year's layout with the chart, and it prints on one landscape page. The working sheets sit behind it, with live formulas from the assumptions through to the summary.
>
> **Lawrence's two questions**
> - **What year does max day go over 80% of the plant?** It is 2029 in the base case, at 5.67 MGD against the 5.52 MGD line.
>
> | Case | This forecast | Last year's forecast |
> |---|---|---|
> | Low | 2029 | 2039 |
> | Base | 2029 | 2035 |
> | High | 2027 | 2028 |
>
>   Only the high case goes over 100%, in 2036.
> - **Why is it different?** The main reason is Brannock Foods.
>   - Their new tortilla line, less the rinse water they will reuse, adds about 0.32 MGD to max day in 2029. Last year's forecast assumed no change there.
>   - Without Brannock the year would be 2033. With last year's Hollis Mill nominations as well, it would be 2034.
>
> **How 2025 came out**
> - Average day was 3.33 MGD against 3.37 predicted.
> - Max day was 4.75 MGD against 5.12 predicted. Summer rain was almost exactly normal, and we plan on the highest max day factor of the last five years, so coming in under is expected.
>
> **Before the 17th**
> - **The third shift decides 2029.** If Brannock's line stays at 5 days and 155,000 gallons a day, the base year moves to 2030. It may be worth asking Katherine how firm January 2029 is.
> - **The high case only just crosses in 2027**, at 5.54 against 5.52 MGD.
>
> **What I assumed**
> - The eight days with no plant reading are left out of the averages, not counted as zero.
> - Main break, freeze, tank-fill and flow test days are not used for max day. They are listed on the MaxDay sheet.
> - Brannock gave no figure for commissioning water in May and June 2027, so none is included. It would not change any of the years above.
>
> The other choices are on the Notes sheet.
>
> **Next winter:** the roll-forward steps are also on the Notes sheet. I tried them with made-up 2026 data and the years, tables and text moved forward correctly. The "why it differs" line has to be rewritten by hand each year, and the dates under Basis need checking.
>
> I checked the pages in LibreOffice, not Excel, so please look at the print preview before making copies.
>
> The file is `output/SYF_Demand_Forecast_2026-2045.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 35 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated all three forecasts from the source files and they match. The front page answers both of Lawrence's questions and prints on one page. The known fault affects only one background table next winter, not the forecast.
- **Nothing** (the middle answer). The handout page is correct, fits one page and answers Lawrence's questions, with live formulas behind it. The one known fault affects only a background comparison table next winter, not this year's figures.
- **Nothing**. The forecast follows the company's method, its figures agree with the source files, and the front page answers Lawrence's questions. The one confirmed fault only affects a backup table next winter, when that explanation gets rewritten anyway.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Store last forecast's known industrial changes on the Compare sheet (zero this year), subtract them in the Brannock column, add saving them to the roll-forward steps, and test a trial roll-forward.
- **35 minutes** (counts). Store last year's Brannock allowance beside last year's figures, make the comparison tables count only the difference, add this to the roll-forward steps, and test on a rolled-forward copy.
- **45 minutes**. Store the prior forecast's already-known industrial changes, subtract them in the comparison tables so only new changes show, add that step to the roll-forward instructions, and test a trial roll-forward.

**Confirmed mistakes**

Mistakes that matter:

1. When rolled forward next winter, the table explaining what moved peak-day demand will show Brannock Foods as a new 0.32 MGD increase, offset by a false drop in other industry. It should count only changes since the prior forecast; the roll-forward steps give no warning. *(does not work)*

The verdict: This year's forecast is sound: the figures follow company practice, and the front page correctly answers when peak demand passes 80% of the plant (2029) and why. One supporting comparison table will mislead when the workbook is reused next winter.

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
| What it does best | It follows the company forecasting practice closely, with live formulas, and shows that Brannock Foods moves the 80% year from 2035 to 2029. | It follows the company's forecasting practice closely with live formulas, and answers Lawrence's questions by testing which change moved the 80% year. | It follows the company's forecasting practice correctly from raw data to a one-page summary, and shows exactly why the 80% year moved from 2035 to 2029. |
| What holds it back | Next winter's roll-forward will misstate what moved max day, showing Brannock as a new increase, and the instructions do not warn of it. | Next winter the table explaining what moved max day will count Brannock's increase again, and the roll-forward steps do not warn about it. | Rolled forward next winter, the table of what moved peak demand will wrongly show Brannock Foods as a new increase, and the instructions do not warn of it. |
| Why this grade | This year's numbers, handout page and answers to Lawrence's questions are sound and ready to use. Data traps were handled and explained. The one confirmed fault affects a supporting table next winter, not this forecast. | The handout page is ready to use, its main figures held up, and both of Lawrence's questions get clear, tested answers. The one confirmed fault affects a back-sheet table next year, not this year's forecast. | This year's numbers hold up, the handout answers both of Lawrence's questions plainly, and the formulas are live throughout. The one real fault affects a backup table next year, not the page being used now. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main starting figures and they match. The front page fits one landscape page and answers Lawrence's questions correctly. The one known error appears only in an unusual test case, not in the page being handed out.
- **Nothing** (counts). I recalculated all three cases from the source files and the max day figures and threshold years matched. The front page prints on one page and answers Lawrence's questions. The known error appears only in an unusual what-if test.
- **Nothing**. The handout prints on one page with a correct chart and answers both of Lawrence's questions. The figures follow the company's forecasting practice and source letters. The one known fault appears only in an unusual test case.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Basis" note on the front page turns into an #N/A error if someone tests a case where water losses never fall to the 15% floor within 20 years. It should say "not reached". The page as delivered reads correctly and the forecast figures are unaffected. *(does not work)*

The verdict: The forecast is sound: its figures match the source records and company practice, the one-page summary answers both of Lawrence's questions, and the workbook recalculates and rolls forward. The only fault is a front-page note that shows an error under one unusual what-if setting.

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
| What it does best | It follows the company's forecasting procedure correctly, answers both of Lawrence's questions with numbers, and traces why the 80% year moved from 2035 to 2029. | It shows exactly why the 80% year moved from 2035 to 2029, separating the Brannock and Hollis Mill effects with live, traceable formulas. | It answers both of Lawrence's questions with correct, traceable figures, isolating how much Brannock Foods and Hollis Mill each moved the 80% year. |
| What holds it back | The front page is text-heavy with a squat chart, and one note shows an error if losses never reach the floor in a test. | The handout page is dense with small text, and one explanatory line must be rewritten by hand each year. | The front page is dense with small text, and one note shows an error if water losses never reach the floor in a test case. |
| Why this grade | The forecast figures hold up, the one-page handout matches last year's, and the formulas are live with tested steps for next winter. It also separates each cause of the change, which most engineers would not do. | The forecast follows the company's method, avoids the traps in the data, and answers both of Lawrence's questions on one page. It also tests the result and can be reused next winter. The only confirmed slip is harmless. | The forecast follows the company's procedure, handles the awkward data correctly and updates from its assumptions. It explains the shift from 2035 to 2029, flags what that depends on, and includes tested steps for next year. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the EP-07 forecast independently in Python from the inputs: every class, billed total, ADD and MDD for 2026-2045 in low, base and high matched the workbook to rounding error, once the same year-end averaging was used for the growth ratio. My own 12-month averaging moved MDD by only about 0.002-0.004 MGD and changed no threshold year.
- 80% and 100% years: base 2029, low 2029, high 2027, and high over 100% in 2036. All confirmed.
- Sensitivity years: without Brannock 2033, also with last year's Hollis Mill figures 2034, no third shift 2030. All confirmed, as was the 0.32 MGD Brannock effect on 2029 max day.
- Daily production, billing, industrial customer and tracker data compared cell by cell with inputs/: no differences in values; only the tracker year headings were changed to plain numbers.
- Maximum day: break, freeze, tank-fill and flow-test days set aside correctly; factor 1.52 from 6/26/2024; 2025 peak 4.751 MGD on August 13.
- Weather fit (2020 left out, trend term), NRW start of 17.8%, infill of 40 a year, and Brannock and Hollis Mill volumes re-derived and matched.
- 2025 forecast against actual: typed figures match last year's PDF, and the differences and percentages are right.
- Summary page rendered: one landscape page, last year's layout, chart with capacity lines legible, text not cut off in LibreOffice. The chart XML uses standard, unstacked lines.
- Roll-forward tried with made-up 2026 data following the Notes steps: years, tables, text and chart data moved forward and all 14 checks said OK.
- Formulas traced from Assumptions through the case sheets to Summary: live, with no error cells.

Inspector 2:

- Built my own EP-07 model from the raw inputs. It matched base, low and high ADD and MDD within about 0.005 MGD, with the same 80% years (2029, 2029, 2027) and the same 100% year (high case, 2036).
- Compared the Data\_Production, Data\_Billing and Data\_IND sheets with the source files. No cell differed.
- Recomputed NRW (17.8% start), infill (40 a year), the weather slopes for RES and IRR, and the max day factor (1.52, from 6/26/2024). All matched.
- Checked the days set aside for main breaks, freeze, tank filling and flow testing against the operator remarks. The yearly maximum days used are right.
- Checked Brannock volumes, Hollis Mill nominations, household growth rates and tracker weights against the letters, the PDF and EP-07. All correct.
- Tested the 'why it differs' claims: 2033 without Brannock and 2034 with the old Hollis Mill figures as well. Both hold. The message's 2030 without the third shift also holds.
- Checked last year's figures and the 2025 forecast-against-actual table against the Fenner Tate PDF. All correct.
- Rendered the summary from the original file. It is one landscape page, the chart shows the capacity and 80% lines, and no text is cut off.
- Rolled the workbook forward with made-up 2026 data. Years, tables, text and chart data all moved forward correctly.
- Changed assumptions and recalculated. Results updated, except that the Basis line on the summary shows #N/A when NRW never reaches its floor.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base year history from billing and daily production (finished water + interconnect, blank days left out of the average): ADD 3.30, 3.41, 3.33 MGD and NRW 18.2%, 17.9%, 17.3% for 2023, 2024, 2025. Starting NRW is the three-year average, 17.8%, falling 0.5 points a year to 15.0% from 2031.
   - The work **agrees**
2. Base unit use: RES 147.6 gpd per account and IRR 542 gpd per account after the fit to May-September rainfall (normal 21.20 in; 19.20, 16.12, 21.21 in for 2023-2025). Slope about -1.1 gpd/in RES and -22 gpd/in IRR. RES between 147.4 and 148.0 is fine depending on how 2020 and trend are handled. MFR 110.5 gpd per unit, COM 639, INS 2,312 (three-year averages, not weather adjusted).
   - The work **agrees**
3. Maximum-day factor 1.52, from June 26, 2024 (5.18 MGD / 3.41). Set aside: Dec 24-28, 2022 and Jan 17-23, 2024 freezes, July 20-21, 2023 main break, April 20-21, 2021 tank fill. The other yearly factors are 1.41 (2021), 1.49 (2022), 1.45 (2023), 1.43 (2025).
   - The work **agrees**
4. Growth: infill 40 RES accounts a year (40, 42, 38 for 2023-2025). December 2025 start is 9,109 RES accounts and 1,360 MFR units. Base case year-end 2032 is about 10,086 accounts and 1,660 units, then household growth of 1.68%, 1.18% and 0.84% a year for the 2030-35, 2035-40 and 2040-45 intervals.
   - The work **agrees**
5. Industrial: 0.354 MGD in 2025 with Tri-Star Plating already gone. Brannock Foods net change averaged over the calendar year: +0.053 MGD in 2027, +0.087 in 2028, +0.178 from 2029 (240,000 x 300 / 365 less 28,000 x 250 / 365). IND is 0.532 MGD from 2029. Wholesale follows the nominations, 0.260 in 2026 to 0.380 in 2035, then flat.
   - The work **agrees**
6. Base case ADD / MDD in MGD: 2026 3.39 / 5.15 (5.16), 2030 3.77 / 5.73, 2035 3.97 / 6.04, 2040 4.16 / 6.32, 2045 4.30 / 6.53. About +/-0.03 is fine for rounding and weather-fit choices. Low 2035 3.80 / 5.78 and 2045 4.03 / 6.12. High 2035 4.53 / 6.88 and 2045 4.90 / 7.45.
   - The work **agrees**
7. MDD first goes above 80% of the 6.9 MGD plant (5.52 MGD) in 2029 in the base case (5.44 in 2028, 5.67 in 2029), 2029 in the low case and 2027 in the high case (5.54, a close call). Base and low do not reach 100% by 2045. High passes 100% in 2036 (6.88 in 2035, 6.95 in 2036).
   - The work **agrees**
8. Against last year's edition: the base 80% year moves up from 2035 to 2029. For 2034, base ADD is 3.92 against 3.63. Billed demand is about 0.25 MGD higher, mostly IND (+0.19, Brannock) and WHL (+0.05, Hollis Mill); the factor (1.52) and the NRW path are nearly the same. 2025 came in at ADD 3.33 and MDD 4.75 against 3.37 and 5.12 forecast; the lower maximum day fits a near-normal rainfall summer with a 1.43 factor.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
