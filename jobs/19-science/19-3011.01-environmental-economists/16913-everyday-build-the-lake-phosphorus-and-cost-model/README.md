# Build the lake phosphorus and cost model

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Economists](../README.md) › everyday assignment for O\*NET task 16913

> **O\*NET task:** Perform complex, dynamic, and integrated mathematical modeling of ecological, environmental, or economic systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working spreadsheet model linking watershed phosphorus, lake algae, treatment cost and recreation, and find the lowest-cost 30-year schedule for building pollution control sites. |
|:---|:---|
| Employer (invented) | South Piedmont Regional Water Authority, Charlotte, NC |
| To hand over | Excel workbook (working model with results and documentation) |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 45) |
| Left for a person after the AI | **20 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WR-2026-1187**
>
> | | |
> |---|---|
> | Organization | South Piedmont Regional Water Authority, Charlotte, NC |
> | Requested by | Olga Moretti, Manager, Water Resources Planning (omoretti@southpiedmontwater.org) |
> | Assigned to | Resource Economics |
> | Opened | Monday, December 7, 2026 |
> | Due | Friday, December 18, 2026 |
> | Priority | Normal |
>
> **Subject: Build the Lake Tolliver phosphorus–cost model**
>
> Please build the Lake Tolliver phosphorus–cost model described in Model Specification MS-14 (attached) and run it for the five cases in Section 5 of that document.
>
> The model is to link watershed load, lake and sediment phosphorus, algae, treatment cost at the Tolliver plant and recreation value. It is then to find the construction schedule for phosphorus control sites that has the lowest present-value cost. Two lake rates, the chlorophyll relationship and the treatment cost relationship must be estimated from our own records. All of the records needed are attached.
>
> Gerald Wells's Capital Program staff will enter the first-cycle schedule in the 2028–2032 capital improvement plan. They will also rerun the model themselves at later updates, so they must be able to change the rate, the limits and the schedule and see the result.
>
> **Deliverable:** one Excel workbook (.xlsx) containing the working model, the results of the five runs and the documentation sheet. Please place the results where Mr. Wells will see them first when he opens the file. No separate report is required.
>
> **Attachments (8)**
>
> 1. MS-14_model_specification_rev1.docx
> 2. Rios_memo_lake_phosphorus_equations.pdf
> 3. Lake_Tolliver_annual_budget_2008-2025.xlsx
> 4. Lake_Tolliver_monitoring_2008-2025.csv
> 5. Tolliver_WTP_monthly_costs_2012-2025.xlsx
> 6. Tolliver_visitor_survey_2022_planning_values.pdf
> 7. Tolliver_watershed_landuse_projection.xlsx
> 8. Tolliver_TP_control_site_inventory_rev7.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Lake\_Tolliver\_annual\_budget\_2008-2025.xlsx](inputs/Lake_Tolliver_annual_budget_2008-2025.xlsx) · Excel workbook, 10 KB
- [Lake\_Tolliver\_monitoring\_2008-2025.csv](inputs/Lake_Tolliver_monitoring_2008-2025.csv) · CSV table, 33 KB
- [MS-14\_model\_specification\_rev1.docx](inputs/MS-14_model_specification_rev1.docx) · Word document, 39 KB
- [Rios\_memo\_lake\_phosphorus\_equations.pdf](inputs/Rios_memo_lake_phosphorus_equations.pdf) · PDF, 79 KB
- [Tolliver\_TP\_control\_site\_inventory\_rev7.xlsx](inputs/Tolliver_TP_control_site_inventory_rev7.xlsx) · Excel workbook, 8 KB
- [Tolliver\_WTP\_monthly\_costs\_2012-2025.xlsx](inputs/Tolliver_WTP_monthly_costs_2012-2025.xlsx) · Excel workbook, 21 KB
- [Tolliver\_visitor\_survey\_2022\_planning\_values.pdf](inputs/Tolliver_visitor_survey_2022_planning_values.pdf) · PDF, 55 KB
- [Tolliver\_watershed\_landuse\_projection.xlsx](inputs/Tolliver_watershed_landuse_projection.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lake\_Tolliver\_phosphorus\_cost\_model.xlsx](output/Lake_Tolliver_phosphorus_cost_model.xlsx) · Excel workbook, 677 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Olga,
>
> I've built the Lake Tolliver model as one Excel workbook and run all five cases. It opens on the Results sheet, where Mr. Wells will see the schedule first.
>
> **For the 2028–2032 CIP:** build 300 kg/yr of removal capacity each year, 1,500 kg/yr over the cycle, for \$2.27 million in capital. The 11 sites are listed with capital by year. All four optimized runs give this same first cycle.
>
> | Present value (\$ million) | A Reference | B Least cost | C Low rate | D High rate | E Ratepayer only |
> |---|---|---|---|---|---|
> | Total | 246.6 | 194.1 | 287.4 | 117.7 | 118.5 |
> | No construction, same basis | 246.6 | 246.6 | 387.3 | 137.3 | 122.7 |
> | Saving | – | 52.6 | 99.9 | 19.5 | 4.3 |
>
> **Points to know before using it**
> - **The 300 kg/yr limit sets the first cycle.** At 350 kg/yr, Run B would save a further \$1.9 million, if unit costs hold. Ms. Hayes may want to confirm the limit.
> - **Visitors get the gain.** In Run B, recreation loss falls \$55.0 million, while the Authority's own cost rises \$2.4 million. On the ratepayer-only basis, a 50% site cost overrun cuts the first cycle to about 164 kg/yr.
> - **The no-construction case goes beyond lake experience.** Phosphorus reaches 53.8 µg/L by 2057; the highest observed annual mean is 40.8. The size of the saving is less certain than the first-cycle schedule, which held in every Run B test at the 300 limit.
> - **Capital is in constant 2025 dollars.** It needs escalating before CIP entry.
> - **TW-121 (Barringer Tract)** fills only the last 2 kg/yr of 2032. It can reasonably start in 2033.
>
> **My judgment calls**
> - I left July 2021 out of the treatment cost regression because a carbon feeder was out of service. Keeping it changes the saving by \$0.2 million.
> - I used a linear treatment cost equation because it fits better than log-log.
> - The land-use file's 2025 load is 5% above the 2025 budget. I used it as given; an 8% lower load leaves the first cycle unchanged.
>
> **Reruns:** Mr. Wells's staff can change the rate, recreation switch, limit and schedule in the "Working case" column on the Runs sheet, and present value updates. The schedule does not re-optimize itself. The Documentation sheet gives Solver steps and a manual method.
>
> A separate program matched all five totals and my trial changes to the settings. I recalculated the workbook in LibreOffice, not Excel, and have not run the Solver steps, so please have someone try them once.
>
> The "Prepared by" and "Reviewed by" lines are blank for you to fill in.
>
> The file is `output/Lake_Tolliver_phosphorus_cost_model.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the model from the source records, and every run's cost, lake result and schedule matched. Changing the rate, limit and schedule updates the totals correctly. The two known slips change no result or decision.
- **Nothing** (counts). I rebuilt the model from the source records and got the same costs and lowest-cost schedules. The results come first, and the model updates when settings change. The two known slips affect no result or decision.
- **Nothing**. An independent rebuild matched all five costs and construction schedules. Changing rates, limits and schedules updates the model correctly. The two known faults are a blank-schedule display error and a slightly wrong remark, and neither affects any decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If someone sets Run B's first construction cycle to zero, the note above the site list on the front sheet shows #VALUE! instead of going blank. All costs still update correctly, and the delivered schedule is unaffected. *(does not work)*
2. The documentation says algae levels (chlorophyll-a) never fall below 20 µg/L in any run. In the low-rate run they dip to about 19.7 between 2050 and 2055. The point being made still holds and no result changes. *(fact or figure)*

The verdict: The workbook does what was asked: it recalculates live, finds the lowest-cost schedules and gives a clear first-cycle site list, and an independent rebuild matched its results. Only two harmless slips turned up: one misstated algae minimum and one note that can show an error.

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
| What it does best | A fully live, correct model that opens on the 2028–2032 build answer, with site-by-site yearly capital and a safe trial column for reruns. | A fully live, correct model that opens on the capital-plan answer, with a named site list and yearly capital ready to enter. | A correct, fully live model that opens on the first-cycle construction plan, with named sites and yearly capital ready for the capital improvement plan. |
| What holds it back | The Solver instructions were never tried in Excel, and the workbook is large and dense for a capital-planning user. | Some front-page sentences misbehave when Run B's own settings are changed, and the Solver steps were never tried in Excel. | The Solver instructions were never run in Excel before delivery, so staff re-optimizing later must test that step themselves. |
| Why this grade | All five runs are right, the model recalculates when settings change, and the first page tells the capital planner what to build. It handles the data traps properly and adds useful sensitivity tests; only trivial slips were found. | All five runs are correct and recalculate when settings change. The first page tells capital staff what to build and what it costs. Extensive checks, uncertainty tests and rerun instructions go beyond what most professionals would supply. | All five runs are right, the source-data traps were handled, and staff can change settings and see results. The answer comes first, limits are stated honestly, and the two known slips affect no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I rebuilt the model separately and all five totals and schedules matched. The site list is ready for the capital plan, and trial reruns work in the column provided. The known faults touch side wording, not the results.
- **Nothing** (the middle answer). The five runs, first-cycle schedule and site list are complete and can be used now. Staff reruns work correctly in the trial column they are told to use. The known faults change no delivered figure or decision.
- **Nothing**. I rebuilt the model separately; all five costs, the fitted rates and the building schedules matched. The plan can be entered now. The faults appear only in unusual reruns, outside the trial column staff are told to use.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the summary sentence's formula so the no-construction treatment and recreation costs are recalculated at Run B's own rate and settings, then test it at 4% and other rates.
- **20 minutes** (counts). Rework the Results summary sentence so the no-construction treatment and recreation costs are recalculated at Run B's own rate, then test it at 3%, 4% and another rate.
- **20 minutes**. Rewrite the Results summary sentence so the no-construction treatment and recreation costs are recalculated at Run B's own discount rate, then test it at 3%, 4% and another rate.

### Confirmed mistakes

Mistakes that matter:

1. If staff change Run B's discount rate, the summary sentence on the Results sheet compares costs at two different rates. At 4% it says the Authority's own cost falls \$28.3 million; it actually rises \$5.2 million. No warning appears. *(does not work)*

Slips that would do no harm:

1. The documentation tells users how to put the July 2021 plant record back. Doing so makes the front sheet report a failed check, because the check expects exactly 167 months. The model's results still update correctly. *(does not work)*
2. The documentation says no run's algae level (chlorophyll-a) goes below 20 µg/L. The low-rate run dips to about 19.7 between 2050 and 2055. No result changes. *(fact or figure)*

The verdict: The model is sound: all five runs, the building schedule and the 2028–2032 site list hold up when recomputed independently. Its main fault is a front-page summary sentence that gives wrong figures if staff change the main run's discount rate.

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
| What it does best | All five runs are correct and live, and the first sheet opens with the 2028–2032 schedule, site list and yearly capital Mr. Wells needs. | A fully live model that gives a clear first-cycle building schedule by site and year, backed by checks and wide sensitivity testing. | All five run totals and two optimized schedules matched my independent rebuild, in a live workbook that opens on a ready-to-use site list by year. |
| What holds it back | Changing Run B's discount rate makes the front-page sentence compare costs at two different rates and misstate the Authority's own cost, with no warning. | Changing Run B's discount rate makes the front-page sentence on the Authority's own cost wrong, with no warning to staff. | Changing Run B's discount rate makes one front-page sentence compare costs at two different rates, giving a wrong Authority cost with no warning. |
| Why this grade | I rebuilt the model separately and all five totals matched, with no better schedule nearby. It avoids the data traps, tests uncertainty and is usable. One summary sentence misleads if Run B's rate is changed, though a separate trial column exists. | All five runs follow the specification, the delivered figures hold, and the schedule is ready for the capital plan. The one real fault appears only if staff alter Run B instead of the trial column provided. | The delivered numbers are right, every requested run and table is there, and staff get a separate trial column for reruns. The one real fault appears only if they alter Run B itself, which the workbook advises against. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole model in Python from MS-14, the Rios memo and the survey memo. All five present values, the components, TP and chlorophyll-a for 2032/2042/2057 and the capital by cycle matched.
- Re-fitted s (2.7088) and r (0.03035), SSE 4.471, the standard errors, the 2025 end state and the two sediment survey checks. All matched.
- Re-ran the chlorophyll log-log and treatment linear regressions, including Newey-West errors, Durbin-Watson, Breusch-Pagan and the log-log comparison. All matched.
- Re-optimized runs B to E with several starts. My schedules matched and I found nothing cheaper.
- Re-ran the Sensitivity rows for limits, costs, loads, visit value, July 2021, m, q, r and phi. They matched, apart from one local-minimum stop in my own optimizer at the 600 limit.
- Compared the copied plant, budget, site and monitoring records with inputs/. No differences; duplicates, withdrawn sites and built sites are handled correctly.
- Checked the ranking and the 2028-2032 site list: 11 sites, \$2,267,507, split by year. Correct.
- Changed rate, limit, recreation switch and schedule on Runs and recalculated in LibreOffice. The present values matched my program to within about \$30.
- Changed only Run B's discount rate and read the Results sheet. The headline sentence on recreation loss and Authority cost came out wrong.
- Checked the daily time step, post-2057 settling and the Monte Carlo range. They agree with the Documentation and Sensitivity sheets.
- Looked at page images of the Results and Runs sheets. Readable, no overlaps.

Inspector 2:

- Rebuilt the whole model in Python from MS-14, the Rios memo, the survey note and the data files. All five run totals and every component match the workbook (A 246.615, B 194.061, C 287.430, D 117.748, E 118.476 \$M). The no-construction values match too.
- Re-fitted s and r: 2.7087 and 0.03035, sum of squares 4.471. Standard errors and both sediment survey checks agree.
- Re-estimated the chlorophyll regression (a -2.188, g 1.468) and the treatment cost regression (67.09, 3.494, 1.641, R2 0.958, n = 167). Both match.
- Re-optimized Runs B to E from several starting points under the 300 kg/yr limit and the 6,477 kg/yr inventory cap. I got the same schedules: 172.6, 265.8 and 141.9 kg/yr in 2043-47 for B, C and D, and 289.4 kg/yr in 2033-37 for E.
- Re-ran every row of the Sensitivity table. All reproduce to within about \$0.03 million. A 400-draw uncertainty run gave \$33-72 million, against the stated \$32-73 million.
- Compared the monitoring, plant, budget and site source rows with inputs/. There were no differences.
- Checked the site ranking, statuses, first-cycle list, split sites and capital by year. All are correct.
- Compared formulas across the six simulation sheets. They are consistent, with no hard-coded breaks.
- Recalculated in LibreOffice with a changed rate, recreation switch, limit and schedule, a new site, and an over-inventory schedule. Present value updated correctly each time, with no error cells.
- Set Data\_Plant P119 to 1, as the Documentation sheet instructs. Results update correctly, but one check turns to FAIL.
- Tested the Documentation claims on daily time steps, cost beyond 2057, missed stations, Durbin-Watson, Breusch-Pagan and starting load. They hold.
- Looked at the page images of the Results, Runs, Site\_Schedule, Documentation, Inputs, Sites, Drivers and Est\_Chlorophyll sheets. Tables and charts are readable and nothing overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lake calibration: settling s about 2.71 per year and maximum recycling r about 0.030 per year (SE about 0.03 and 0.003), SSE about 4.5, RMSE about 0.5 ug/L, from a free run starting 1 Jan 2008 fitted to 18 volume-weighted annual mean TP values. Modeled sediment P of about 139,000 kg (end 2015) and 149,000 kg (end 2024) lies inside both survey intervals.
   - The work **agrees**
2. Chlorophyll relation: ln(chl) = -2.19 + 1.47 ln(TP in ug/L), R2 about 0.96, from 18 annual lake-wide means with FD rows excluded (station-first averaging gives -2.16 and 1.46).
   - The work **agrees**
3. Treatment cost in 2025 dollars per million gallons = 67.1 + 3.47 chl + 1.67 turbidity, R2 about 0.95, from 168 months deflated by the treatment index. At mean turbidity of 13.9 NTU this is about 90.2 + 3.47 chl.
   - The work **differs, and the work is right**: Work gets 67.1, 3.49, 1.64 by leaving out July 2021, a disclosed equipment outage; restoring it gives 3.47.
4. Run A (no construction, 3%): present value about \$246.3 million (treatment 122.4, recreation 123.9). Annual mean TP is 43.7, 48.7 and 53.8 ug/L and chlorophyll-a 28.7, 33.7 and 39.0 ug/L in 2032, 2042 and 2057.
   - The work **agrees**
5. Run B (least cost, 3%): build 300, 300, 300, about 173, 0, 0 kg/yr each year by cycle, about 5,363 kg/yr in all (through site TW-113). Present value about \$193.9 million (treatment 97.6, recreation 68.9, capital 14.7, O&M 12.7), about \$52.4 million below run A. TP is 42.4, 38.5 and 35.9 ug/L in 2032, 2042 and 2057. The optimum is flat: totals from 5,233 to 5,605 kg/yr cost within \$0.3 million of it.
   - The work **agrees**
6. Run B first cycle 2028-2032: 1,500 kg/yr and about \$2.27 million of capital. Sites in order: TW-143, 131, 119, 142, 116, 117, 140, 134, 133 and 110 (1,498 kg/yr cumulative), plus about 2 kg/yr of TW-121.
   - The work **agrees**
7. Runs C and D: at 2% about 5,829 kg/yr in total (fourth cycle about 266 kg/yr each year), present value about \$287.2 million against \$386.8 million with no construction. At 5% about 5,190 kg/yr (fourth cycle about 138, very flat), about \$117.7 million against \$137.1 million. The limit of 300 binds in the first three cycles in both.
   - The work **agrees**
8. Run E (ratepayer only, 3%): build 300 then about 289 kg/yr each year and nothing after 2037, about 2,950 kg/yr in all. Present value about \$118.2 million against \$122.4 million with no construction. The first-cycle schedule is therefore the same in every optimized run.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
