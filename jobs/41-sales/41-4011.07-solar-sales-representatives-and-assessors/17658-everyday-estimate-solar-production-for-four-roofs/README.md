# Estimate solar production for four roofs

[All jobs](../../../README.md) › [Sales](../../README.md) › [Solar Sales Representatives and Assessors](../README.md) › everyday assignment for O\*NET task 17658

> **O\*NET task:** Calculate potential solar resources or solar array production for a particular site considering issues such as climate, shading, and roof orientation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out first-year solar production for four roofs on one Colorado home, with and without a shade tree, and report it to the homeowner. |
|:---|:---|
| Employer (invented) | Plateau Creek Roofing & Solar, Grand Junction, CO |
| To hand over | Homeowner production report (PDF) and Excel workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Memo**
>
> **To:** Logan Perez  
> **From:** Marisol Moretti  
> **Date:** Monday, April 20, 2026  
> **Re:** Production estimate for Julia Espinoza, 388 Cedar Rim Ct (PCR-26-041)
>
> Logan,
>
> I'm sitting down with Julia Espinoza on Thursday morning, and I'd love to have your production estimate with me. She's a careful person who asks good questions, and you're just the one to answer them.
>
> Please work out what solar would make at her place in its first year, month by month, on each of the four roofs Patrick laid out. Do it twice: once with the big cottonwood standing, and once with it gone. Rate each roof the way we always do, and tell her which ones are worth using.
>
> Two things to hand over, please:
>
> 1. **A production report for Julia, as a PDF, two or three pages.** It should answer the four questions in her email, with the numbers by roof and by month and a chart she can read at the kitchen table. She'll keep it, so it has to make sense without one of us there to explain it.
> 2. **The Excel workbook behind it**, with live formulas, so Patrick can follow your numbers and change a module count later.
>
> Leave out prices, rebates and how big a system she needs. We'll get to those once she's picked her roofs.
>
> Everything from the visit is in the folder: Miguel's site sheet, the shade readings and skyline charts, Patrick's layout, our Grand Junction solar table, the house numbers and Julia's email.
>
> If I could have it by Wednesday afternoon, I'll read it over that evening. Thank you, Logan. I know she'll feel looked after.
>
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Espinoza\_roof\_layout.pdf](inputs/Espinoza_roof_layout.pdf) · PDF, 42 KB
- [Espinoza\_shade\_readings\_2026-04-14.csv](inputs/Espinoza_shade_readings_2026-04-14.csv) · CSV table, 3 KB
- [Espinoza\_site\_visit\_sheet.pdf](inputs/Espinoza_site_visit_sheet.pdf) · PDF, 35 KB
- [Espinoza\_skyline\_charts.pdf](inputs/Espinoza_skyline_charts.pdf) · PDF, 99 KB
- [Fwd\_Espinoza\_questions.eml](inputs/Fwd_Espinoza_questions.eml) · email, 1 KB
- [Grand\_Junction\_solar\_table.xlsx](inputs/Grand_Junction_solar_table.xlsx) · Excel workbook, 35 KB
- [House\_numbers\_production\_estimates.docx](inputs/House_numbers_production_estimates.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Espinoza\_production\_report.pdf](output/Espinoza_production_report.pdf) · PDF, 376 KB
- [Espinoza\_production\_workbook.xlsx](output/Espinoza_production_workbook.xlsx) · Excel workbook, 91 KB

Espinoza\_production\_report.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Espinoza_production_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Espinoza_production_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Marisol,
>
> Julia's report (three pages) and the workbook behind it are ready. If she does two roofs, they should be A, the south side of the house, and D, the shop. She can keep her cottonwood.
>
> | Roof | Modules | kWh, tree standing | kWh, tree gone | TSRF, standing | TSRF, gone | Advice |
> |---|---|---|---|---|---|---|
> | A, house south | 12 | 8,700 | 8,750 | 96% | 97% | Worth using |
> | B, garage west | 8 | 4,250 | 4,950 | 71% | 82% | Leave bare while the tree stands |
> | C, garage east | 6 | 3,500 | 3,500 | 77% | 78% | Worth using, modest |
> | D, shop | 14 | 9,000 | 9,550 | 86% | 91% | Worth using |
> | **A and D together** | **26** | **17,650** | **18,300** | | | **The pair** |
>
> **What she may ask about**
> - **The tree:** It costs A and D about 650 kWh a year, under 4%. Nearly all of that is on the shop, mostly October to February, which are her heating months.
> - **December and January:** A and D make about 720 kWh in December with the tree and 850 without. January is 790 and 910. The meter counts the bare tree as solid, so the real winter gap should be smaller. The report says so.
> - **Winter heating:** There were no electric bills in the folder, so the report doesn't say how much of her mini-split use solar would cover. It would help to ask her for a year of bills.
> - **The shop in midwinter:** With the tree standing, each shop panel makes slightly less in December than one on B or C. The shop still comes second because it holds 14 panels. This isn't in the report.
>
> **Choices I made**
> - **Compass bearings:** I corrected Miguel's bearings to true north, and Patrick's drawing agrees. Roof C depends on this: uncorrected it rates 74.9%, just under our 75% line, and corrected it rates 77.3%.
> - **Shade reading B2:** I left it out and used the retake, B2R, as Miguel asked.
>
> **For Patrick:** Module counts are the yellow cells on the Inputs tab, and everything follows from them. The shade readings belong to his April 17 blocks, so a block that moves or grows much needs new readings. The PDF won't update with the workbook.
>
> The report gives your email for questions and has no prices, rebates or system sizing.
>
> Logan
>
> Files are in output/:
> - Espinoza_production_report.pdf
> - Espinoza_production_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all four of Julia's questions clearly, follows the company's own rules, and the workbook recalculates. One loose sentence comparing roofs B and C holds only with the tree standing, and it changes no advice.
- **Nothing** (counts). The sun, shade and rating figures I checked match the site readings and house rules, and all four of Julia's questions are answered plainly. The one loose sentence about roof B changes no advice, and the table shows both cases.
- **Nothing**. I recalculated every roof and month from the source files and the figures match. All four of Julia's questions are answered plainly. The loose remark comparing roofs B and C follows tree-standing figures and changes no advice.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report says each panel on roof B would make less than one on roof C, without saying this holds only while the cottonwood stands. With the tree gone, B makes about 622 kWh per panel against C's 587. The roof advice is unaffected. *(wording)*

The verdict: The report answers all four of Julia's questions in plain words, with correct figures, sound roof advice and a live workbook that follows changes. The only flaw is one sentence comparing roofs B and C that holds only while the tree stands.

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
| What it does best | It answers Julia's four questions in plain words, with correct figures by roof and month that trace to a live, changeable workbook. | It answers Julia's four questions in plain words with correct numbers, and tells her clearly she can keep her father's tree. | It answers Julia's four questions in her own order, in plain words, with correct figures by roof and month that trace to a live workbook. |
| What holds it back | One line saying each roof B panel does less than roof C's omits that this holds only while the cottonwood stands. | It says roof B's panels each make less than roof C's without noting that this reverses if the cottonwood goes. | The remark that each roof B panel does less than a roof C panel omits that this is true only while the cottonwood stands. |
| Why this grade | It corrects the compass bearings, drops the spoiled shade reading and follows the house rules. The homeowner gets a clear answer on roofs, tree and winter in three readable pages. The one slip changes no advice. | It avoids the traps in the files: compass correction, the spoiled shade reading and low-slope snow. The report is one a homeowner can follow alone, and the workbook is fully live. The only slip found is harmless. | The numbers are right, including the compass correction and the discarded shade reading that are easy to miss. The homeowner gets clear advice and readable charts, and Patrick can change panel counts. The one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures follow the office's rules and site readings, and all four of Julia's questions are answered clearly. The loose sentence comparing roofs B and C holds with the tree standing, which is the recommended plan, and changes no advice.
- **Nothing** (counts). The sums match the site readings and office rules, and all four of Julia's questions get plain, correct answers. One sentence comparing roofs B and C holds only with the tree standing, but it changes no advice.
- **Nothing**. The figures follow the office's rules and site readings, all four customer questions are answered plainly, and the workbook is live. One loose sentence comparing roofs B and C is true with the tree standing and changes no advice.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Under the roof table, the report says each panel on roof B would make less than one on roof C. That holds only with the cottonwood standing; with it gone, B's panels make more (about 622 kWh against 587). The sentence should say so. *(wording)*

The verdict: The report answers all four of Julia's questions clearly, its figures match the site data and house rules, and the workbook updates properly when module counts change. The only slip is one sentence comparing roofs B and C that holds only while the tree stands.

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
| What it does best | It answers Julia's four questions plainly, with correct roof-by-roof and monthly figures, readable charts and a fully live workbook behind them. | It answers Julia's four questions in plain words, backed by correct figures from a live workbook that handles compass correction, shade retake and snow properly. | It answers Julia's four questions in plain words with correct numbers, including the true-north correction that decides whether roof C passes. |
| What holds it back | One sentence comparing panels on roofs B and C is true only with the tree standing, and doesn't say so. | One sentence comparing panels on roofs B and C is true only while the cottonwood stands, and the report does not say so. | One sentence says each roof B panel makes less than roof C's without adding that this holds only while the tree stands. |
| Why this grade | It avoids the traps in the files, such as uncorrected compass bearings and a spoiled shade reading. The homeowner gets clear advice she can keep, and the workbook recalculates. The only slip is one loosely worded sentence. | The numbers are right, traps in the site notes were caught, and the homeowner gets clear answers with readable charts. The only flaw is one loosely worded sentence that changes no advice. Most professionals would deliver something rougher. | The numbers are right, the traps in the site notes were caught, and the homeowner gets clear answers, readable charts and honest limits. The workbook recalculates live. The only slip is one loosely worded sentence. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 96 roof-months and 8 yearly totals in separate code (interpolated sun table, true-north bearings, B2 dropped for B2R, snow by pitch, temperature, multiplied losses, 97% inverter): every printed figure matches after rounding
- TSRF recomputed against the table's best unshaded plane (35° tilt, 170°, 2,126 kWh/m²): A 95.8/96.9, B 70.6/82.5, C 77.3/77.9, D 85.8/91.2%, which match the report and the advice given
- Claim that raw compass bearings put roof C at 74.9%: confirmed; the added 8.5° east correction is the right direction
- Claim that A and D are the best pair in every month, tree standing or gone: confirmed for all 24 cases
- Cottonwood claims (about 650 kWh on A and D, 1,400 on all four, half of it on B, 88% of the shop's loss from October to February): confirmed
- Solar table copied into the workbook: all 360 rows match the input file
- Changed module counts, a pitch and the chosen pair, then recalculated the workbook: all results followed, no errors, and the built-in checks flagged the changes correctly
- House rules: rounding to 10 and 50, the 6% year-to-year swing, TSRF explained, winter shade caveat given, no prices, rebates or sizing: all met
- Viewed the three report pages, map and charts: bars match the table, the map matches Patrick's layout, everything is readable
- Names, date, job number, contact email, equipment and message figures checked against the inputs: correct

Inspector 2:

- Rebuilt the whole estimate in separate code (true bearings, tilt and bearing interpolation, B2 dropped, snow, heat, losses, inverter): every roof, month and year in both tree cases matches the workbook and the report.
- TSRF recomputed against the best table row (35° tilt, 180°): A 96/97, B 71/82, C 77/78, D 86/91. All match. Roof C on the uncorrected bearing is 74.9%, as stated.
- Solar table, weather and shade readings in the workbook compared with inputs/: no differences in the 360 table rows, and B2 is marked unused.
- Changed module counts (including zero) and one bearing, then recalculated in LibreOffice: totals, ratings, pair, printed tables and check flags all follow, with no errors.
- Report claims checked: 650 kWh and under 4%, 1,400 kWh and 5%, half on B, nearly nine-tenths of the shop loss in October to February, a little over a third of June, A and D best pair in every month. All hold.
- House rules checked: rounding to 10 and 50, the 6% weather swing, TSRF explained, winter tree caveat given, no prices, rebates or sizing, three pages. All met.
- Looked at all report pages and the main workbook pages: map matches Patrick's layout, charts match the tables, nothing unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Roof directions after adding 8.5 degrees east declination to the compass bearings: A 168.5, B 258.5, C 78.5, D 195.5 true. Tilts: 5/12 = 22.6 degrees, 2/12 = 9.5 degrees.
   - The work **agrees**
2. Loss factors multiply to 0.886, or 0.859 with the 97% inverter; snow, cell heat and measured shade are then applied by month. The table's best plane is tilt 35, azimuth 180, at about 2,126 kWh/m2 a year.
   - The work **agrees**
3. TSRF with the cottonwood standing: A 95.8%, B 70.6%, C 77.3%, D 85.8%. B is under the 75% house line and should be left bare. With the tree gone: A 96.9%, B 82.5%, C 77.9%, D 91.2%, all pass. B2 is excluded and B2R used.
   - The work **agrees**
4. Year-one AC kWh with the tree standing, interpolating in the solar table: A 8,678, B 4,256, C 3,492, D 8,977, total 25,402 (customer rounding 8,700 / 4,250 / 3,500 / 9,000). Reading the nearest table rows instead moves these by about 1 to 2%.
   - The work **agrees**
5. Year-one AC kWh with the tree gone: A 8,774, B 4,974, C 3,521, D 9,535, total 26,805. The tree costs about 1,400 kWh a year (5%) over all four roofs: B 718, D 558, A 96, C 29.
   - The work **agrees**
6. Best two roofs are A and D either way: about 17,650 kWh with the tree and 18,310 without. On those two the tree costs about 650 kWh, under 4%, so it can stay. Per kW of modules with the tree standing: A 1,643, D 1,457, C 1,323, B 1,209.
   - The work **agrees**
7. Winter, A and D together with the tree: December about 720 kWh and January about 790, against about 2,080 in June. Without the tree, December is about 845 and January about 905. The gain is nearly all on D, where December goes from 277 to 399 and January from 311 to 430. Winter figures with the tree run low because the meter counts the bare tree as solid.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
