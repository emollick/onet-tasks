# Project regional degree days under warming

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 19758

> **O\*NET task:** Estimate or predict the effects of global warming over time for specific geographic regions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate how warming through 2045 changes heating and cooling degree days and peak-day temperatures in four Oregon power-planning regions, with a workbook and a short summary. |
|:---|:---|
| Employer (invented) | Tamarack Power Cooperative, Portland, OR |
| To hand over | Excel workbook of climate-adjusted normals and a two-page Word summary |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **12 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Resource Plan working group, Thursday 9 April 2026**  
> Tamarack Power Cooperative, Portland office  
> Present: Tammy Hawkins (notes), Logan Daniels, Selam Brooks, Matthew Jordan, Gabriel Garrett
>
> Thanks, everyone. That was a really good hour, and thank you Gabriel for getting the model data in so quickly.
>
> **What we agreed**
>
> - The 2022 plan used plain 1991–2020 normals. This plan runs to 2045, so the load forecast needs normals that include the warming we expect in each of our four regions.
> - SSP2-4.5 is the planning case. SSP3-7.0 is the high-warming case.
> - Planning years are 2030, 2035, 2040 and 2045.
>
> **Action item: Logan, by Friday 24 April**
>
> Logan, could you please work out how warming changes heating and cooling degree days and peak-day temperatures in each region, and for the system, and send round two things:
>
> 1. **An Excel workbook** that replaces the 2022 normals file, with the same Monthly, Annual, Peak day and Notes tabs. Selam's model reads the Monthly tab, so please keep those columns as they are and add Scenario and Year at the right. Include the 1991–2020 base as well. Annual should show the model spread and the change from the base.
> 2. **A two-page Word summary** for the Resource Plan Committee, with one chart. Debra Williams and the other member managers will read it before they meet on 30 April. They know their own systems well but they aren't climate people. They'll want to know what changes in their region, by how much and how soon, how sure we are, and what it means for winter and summer planning.
>
> Everything is in the folder: the station record, Gabriel's model file and readme, the 2022 normals, Matthew's meter counts and your PP-04 note.
>
> Selam starts her load runs on the 27th. I'm so glad we have you on this one, Logan. Thank you!
>
> Tammy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PP-04\_weather\_normals\_method.docx](inputs/PP-04_weather_normals_method.docx) · Word document, 38 KB
- [loca2\_monthly\_temp\_degC\_1991-2060.csv](inputs/loca2_monthly_temp_degC_1991-2060.csv) · CSV table, 1.0 MB
- [loca2\_readme.txt](inputs/loca2_readme.txt) · text, 1 KB
- [member\_meters\_2025.xlsx](inputs/member_meters_2025.xlsx) · Excel workbook, 7 KB
- [station\_daily\_1991-2020.csv](inputs/station_daily_1991-2020.csv) · CSV table, 374 KB
- [weather\_normals\_2022plan.xlsx](inputs/weather_normals_2022plan.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [warming\_summary\_resource\_plan\_committee.docx](output/warming_summary_resource_plan_committee.docx) · Word document, 132 KB
- [weather\_normals\_2026plan.xlsx](output/weather_normals_2026plan.xlsx) · Excel workbook, 28 KB

warming\_summary\_resource\_plan\_committee.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="warming_summary_resource_plan_committee.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="warming_summary_resource_plan_committee.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tammy, the normals workbook and the two-page committee summary are ready. I followed PP-04 throughout. My 1991–2020 base matches the 2022 file exactly for all four regions, and a second, separately written calculation gave the same results.
>
> **System results, planning case (SSP2-4.5)**
>
> | | 1991–2020 | 2030 | 2045 | 2045 high case (SSP3-7.0) |
> |---|---|---|---|---|
> | Heating degree days | 5,558 | 5,119 | 4,875 | 4,761 |
> | Cooling degree days | 348 | 471 | 554 | 600 |
>
> - **Timing:** About three-fifths of the 2045 change arrives by 2030.
> - **Cold days:** The 1-in-10 coldest day warms only 1.5 to 2.4°F by 2045. The summary therefore tells the committee not to plan for a smaller winter peak.
> - **Hot days:** Away from the Coast, the 1-in-10 hottest day is 3.2 to 3.6°F hotter by 2045.
>
> **Selam, before your runs on the 27th**
> - **Filter the Monthly tab on both Scenario and Year.** It now holds nine sets of 60 rows, with the base first in the old row order. A read of the old range picks up the base only, and an unfiltered read adds all nine sets together.
> - **Year is a number for the planning years, but the text "1991-2020" for the base.**
> - **The base System rows differ slightly from 2022.** Heating goes from 5,528 to 5,558 because PP-04 calls for the latest meter counts, so I used year-end 2025. That reflects where customers are, not the climate.
>
> **Please look at these before it goes to the committee**
> - **Peak days are the least certain part.** The model data are monthly, so every day in a month is warmed by the same amount. The station record also ends before the June 2021 heat wave.
> - **Some advice in the summary is my judgment, not a model result.** It suggests stress tests beyond the 1-in-10 day, and that inland members check summer equipment ratings and maintenance timing. Please cut anything you would rather not put to the committee.
> - **The workbook still needs a checker.** Its Notes tab names L. Daniels as preparer and says "not yet checked". Selam checked the 2022 file.
>
> Files are in output/:
> - weather_normals_2026plan.xlsx
> - warming_summary_resource_plan_committee.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every workbook figure from the source data and all matched. The summary is clear and answers the committee's questions. One loosely labelled June and September average understates some regions, but the advice stays the same.
- **Nothing** (the middle answer). Recalculating from the source data matched the workbook throughout, and the summary answers the committee's questions. The June and September growth figure is a system average without a label, but the maintenance advice holds for every inland region.
- **Nothing**. Every workbook figure matched when recalculated from the source data, and the layout suits Selam's model. The June and September cooling growth is a system-wide average not labelled as one, but the advice to members stays the same.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In the summer planning bullet, replace "about three-quarters" with each inland region's own June and September growth, taken from the workbook's monthly figures, and check it still fits two pages.
- **10 minutes** (counts). In the Summer bullet, replace the single "three-quarters" claim with each inland region's own June and September growth, worked out from the workbook's monthly figures.
- **10 minutes**. In the summary's summer bullet, replace "about three-quarters" with each inland region's own June and September increases, worked out from the workbook's Monthly tab, labelling any system average.

**Confirmed mistakes**

Mistakes that matter:

1. The summary tells inland members that June and September cooling each grow by about three-quarters by 2045. That is roughly the system average, unlabelled. Central Oregon about doubles in both months, Valley June more than doubles, and the Plateau grows under three-fifths. *(fact or figure)*

The verdict: The workbook's figures all hold up when recalculated from the source data, and the summary is clear and honest about uncertainty. Its one fault is an unlabelled system-average figure for June and September cooling growth, which misstates what inland regions should expect.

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
| What it does best | Every planning-year figure in the workbook matches an independent recalculation from the raw data, in exactly the layout the load model needs. | The degree-day and peak-day figures I recalculated from the raw data all matched, and the workbook keeps the layout the load model reads. | The workbook figures I recalculated from the raw data all matched, and the model-ready tab keeps its columns exactly as asked. |
| What holds it back | The summary gives inland members one unlabelled system-average figure for June and September cooling growth, understating it for the Valley and Central Oregon. | One sentence gives inland members a system-average growth for June and September cooling, understating Central Oregon and Valley and overstating the Plateau. | One summary sentence gives inland members a system-average June and September cooling increase, understating the Valley and Central Oregon and overstating the Plateau. |
| Why this grade | The calculations are right throughout and ready for the load runs. The two-page summary answers the managers' questions plainly, with sound planning advice. One loosely labelled seasonal figure needs a quick fix but changes no decision. | The numbers feeding the load forecast are right and traceable, and the two-page summary answers every committee question in plain words. The one misleading seasonal sentence is quickly fixed and leaves the tables and main advice intact. | The numbers are right and ready for the load model. The two-page summary answers the committee's questions plainly and warns against shrinking winter capacity. One unlabelled average misleads slightly, but the main tables are correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The workbook's future figures match an independent recalculation, and the summary answers the committee's questions clearly. One sentence gives a system-wide average for June and September cooling without saying so, but the advice holds in every inland region.
- **Nothing** (the middle answer). I recalculated every workbook figure from the source data and all matched. The summary answers the committee's questions. One June and September growth figure is an unlabelled system average, but the advice to members stays the same.
- **Nothing**. Every future figure in the workbook matched my own recalculation, and the summary answers the committee's questions. One sentence gives a system-wide average for June and September without saying so, but the advice to members stays the same.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Replace the "three-quarters" sentence with each inland region's 2045 June and September cooling growth from the workbook: Valley 110% and 81%, Central Oregon 108% and 104%, Plateau 58% and 57%.
- **12 minutes** (counts). Rewrite the sentence in the summary's summer advice to give each inland region's own June and September cooling growth by 2045, using figures already in the workbook's Monthly tab.
- **12 minutes**. Rewrite the sentence in the summary's summer advice to give each inland region's own June and September cooling growth by 2045, taken from the workbook's monthly figures.

### Confirmed mistakes

Mistakes that matter:

1. The summary's advice to inland members says June and September cooling each grow by about three-quarters. That is roughly the unlabelled system average. June more than doubles in the Valley and Central Oregon, and both months grow under three-fifths on the Plateau. *(fact or figure)*

The verdict: The workbook is accurate throughout and ready for the load model, and the summary is clear and honest about uncertainty. One sentence gives inland members a system-wide figure for early and late summer cooling growth that does not fit their own regions.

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
| What it does best | The workbook reproduces exactly from the raw data under the house method, keeps the model's columns, and warns Selam how to filter it. | The workbook follows the house method exactly; my independent recalculation of 2030 and 2045 matched every regional, system, spread and peak-day figure. | Every annual and peak-day figure I recalculated from the raw station and model data matched the workbook, which follows the cooperative's own method note. |
| What holds it back | The summary tells inland members June and September cooling grow about three-quarters, an unlabelled system average that misstates growth in individual regions. | The summary tells inland members June and September cooling grow about three-quarters, a system average that misstates June growth and the Plateau. | The summary tells inland members June and September cooling each grow about three-quarters, a system average that misstates growth in individual regions. |
| Why this grade | I recalculated the workbook from the raw data and every figure checked matched. The two-page summary answers the committee's questions plainly, with sound winter-peak advice. One misleading seasonal sentence needs correcting, but the planning advice still holds. | The numbers feeding the load model are right, and the two-page summary answers the managers' questions plainly with sound winter and summer advice. One sentence on June and September uses a system average and needs a quick fix. | The workbook's numbers are right and ready for the load model. The two-page summary answers each question the managers would ask, in plain words. One sentence on early and late summer cooling needs correcting by region. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the base from the daily station file by PP-04 (missing-day rule, 29 winters, 30 summers). All Monthly, Annual and Peak day base values match. Region rows equal the 2022 file exactly.
- Rebuilt all eight scenario-years from the LOCA2 file, carrying each of the ten models through separately (monthly tasmax/tasmin change, °C to °F, added to the station days). All 540 Monthly rows, 45 Annual rows with P10/P90 and changes, and 36 Peak day rows match within rounding.
- Checked the system weights against the 2025 meter file (18,610 / 41,730 / 37,960 / 21,880, total 120,180, Lobster Valley in Coast). They are correct, and the base shift from 5,528 to 5,558 is reproduced.
- Checked the workbook layout: Monthly columns A-D are unchanged, Scenario and Year are at the right, the base comes first, all four tabs are present, and the Notes statements are true (windows, three dropped months, model list).
- Checked the summary's two tables, percentages and text claims: direction in all ten models, the 501-867 and 153-257 ranges, high case within 1°F, 112/72°F on 23 July 2017, and −18°F in January 2010. All hold.
- Checked the chart's bars, labels and whiskers against the Annual tab. They agree and are legible. The document is two pages with one chart.
- Checked the June and September cooling growth statement by region. It holds for the system only, not for the inland regions the bullet addresses.

Inspector 2:

- Rebuilt the whole PP-04 calculation independently (delta per model, variable and month applied to the daily station record, then averaged across the 10 models). All 540 Monthly rows match to rounding.
- Annual tab: HDD, CDD, P10 and P90 match my rebuild for all 45 rows. The change columns equal the differences of the figures shown, as the Notes say.
- Peak day tab: all 36 rows match to 0.1°F, using 29 complete winters and 30 summers.
- Base region rows match the 2022 file exactly. The System base move from 5,528 to 5,558 HDD and 347 to 348 CDD is reproduced by changing only the meter weights from 2021 to 2025.
- Meter weights (18,610 / 41,730 / 37,960 / 21,880, total 120,180) are right, with Lobster Valley counted in Coast.
- Months left out under the five-missing-days rule are confirmed: Coast Dec 2007, Central Oregon Oct 1992, Columbia Plateau Jun 2003.
- The claim that all ten models show less heating and more cooling holds in every region, year and scenario.
- Both tables in the Word summary agree with the workbook, and the percentages follow from the figures shown.
- Chart bars, labels and model-spread lines agree with the Annual tab, and the chart is readable.
- Station facts hold: Plateau 23 July 2017 was 112/72°F, and Central Oregon 3 January 2010 averaged −18°F.
- Summary statements on three-fifths by 2030, 1.5 to 2.4°F cold-day warming, 3.2 to 3.6°F inland hot-day warming, and the high case within 1°F all hold.
- The statement on June and September cooling growth was checked against the Monthly tab by region. It does not hold for the inland regions it is written about.
- Deliverables: the four tabs are present, Monthly columns A-D are unchanged with Scenario and Year at the right, and the summary is two pages with one chart.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 1991-2020 base annual degree days from the station file, which reproduce the 2022 regional values. HDD65: Coast 5,292; Valley 4,804; Central Oregon 6,668; Columbia Plateau 5,296; System 5,558. CDD65: Coast 14; Valley 318; Central Oregon 285; Columbia Plateau 795; System 348. System uses YE 2025 residential meters (18,610 / 41,730 / 37,960 / 21,880), so it differs slightly from the 2022 file (5,528 / 347, YE 2021 meters). Three months drop out under the more-than-5-missing-days rule: Coast Dec 2007, Central Oregon Oct 1992, Columbia Plateau Jun 2003.
   - The work **agrees**
2. SSP2-4.5 annual HDD65 in 2045, mean of ten models (10th-90th percentile; change from base): Coast 4,643 (4,445-4,812; -649, -12%); Valley 4,147 (3,975-4,347; -657, -14%); Central Oregon 5,900 (5,697-6,099; -768, -12%); Columbia Plateau 4,683 (4,520-4,814; -613, -12%); System 4,875 (4,691-5,057; -683, -12%). Monthly mean change per model (2031-2060 minus 1991-2020, degC x 1.8) is added to each station day and degree days are recalculated.
   - The work **agrees**
3. SSP2-4.5 annual CDD65 in 2045, same basis: Coast 30 (25-38; +16, +116%); Valley 542 (477-595; +223, +70%); Central Oregon 489 (441-544; +203, +71%); Columbia Plateau 1,137 (1,053-1,216; +342, +43%); System 554 (501-605; +206, +59%).
   - The work **agrees**
4. SSP3-7.0 in 2045. HDD65: Coast 4,533 (4,342-4,682; -759, -14%); Valley 4,033 (3,837-4,207; -771, -16%); Central Oregon 5,779 (5,538-6,020; -889, -13%); Columbia Plateau 4,576 (4,385-4,739; -720, -14%); System 4,761 (4,546-4,963; -797, -14%). CDD65: Coast 34 (28-43; +21, +149%); Valley 588 (535-647; +270, +85%); Central Oregon 540 (487-607; +255, +89%); Columbia Plateau 1,206 (1,136-1,310; +411, +52%); System 600 (555-658; +252, +73%).
   - The work **agrees**
5. System path by planning year. HDD65: ssp245 2030: 5,119, 2035: 5,043, 2040: 4,959, 2045: 4,875; ssp370 2030: 5,091, 2035: 4,999, 2040: 4,885, 2045: 4,761. CDD65: ssp245 2030: 471, 2035: 498, 2040: 525, 2045: 554; ssp370 2030: 481, 2035: 517, 2040: 558, 2045: 600. Most of the change is already present by 2030, and the two scenarios stay close until about 2040.
   - The work **agrees**
6. Peak-day daily mean temperature, degF, as cold 1-in-2 / cold 1-in-10 / hot 1-in-2 / hot 1-in-10. Base: Coast 30.0 / 25.4 / 69.5 / 74.1; Valley 21.5 / 15.3 / 80.3 / 83.0; Central Oregon 6.0 / -6.1 / 81.3 / 85.1; Columbia Plateau 6.5 / -1.6 / 88.3 / 92.0. SSP2-4.5 2045: Coast 31.7 / 26.9 / 71.5 / 75.9; Valley 23.3 / 17.4 / 83.4 / 86.2; Central Oregon 7.8 / -3.7 / 84.9 / 88.7; Columbia Plateau 8.5 / 0.4 / 91.5 / 95.6. SSP3-7.0 2045: Coast 31.8 / 27.1 / 71.8 / 76.3; Valley 23.7 / 17.9 / 83.9 / 86.8; Central Oregon 8.0 / -3.2 / 85.7 / 89.5; Columbia Plateau 8.8 / 0.8 / 92.3 / 96.2. Small differences of 0.1 from rounding are fine.
   - The work **agrees**
7. Regional reading: Valley has the largest percentage fall in HDD; Columbia Plateau has the most CDD and Central Oregon and the Valley grow faster in percentage terms; the Coast's CDD percentage is large only because its base is about 14. Hot peaks rise more than cold peaks, severe cold days still occur, so winter peak planning stays necessary. Monthly mean shifts do not capture changes in day-to-day variability or in the extremes, and the model spread should be stated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
