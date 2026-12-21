# Cost flood and wind for owned hotels

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 19573

> **O\*NET task:** Assess the potential impact of climate change on business financial issues, such as damage repairs, insurance costs, or potential disruptions of daily activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate what flood and wind cost a hotel company each year in repairs, closures and insurance, today and in 2035 and 2050, for its long-range plan. |
|:---|:---|
| Employer (invented) | Meridian Hill Hotels Corporation, Washington, DC |
| To hand over | Excel workbook with summary, hotel-level model and plan load tab |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#lrp-climate** · Tuesday, June 9, 2026
>
> **Luis Dubois** 10:42  
> Tunde, I need the climate cost run for the long-range plan. Between meetings so quick version. What do flood and wind cost us a year at the owned hotels: repairs, lost margin while we're closed, insurance. Today, 2035 and 2050, both scenarios.
>
> **Luis Dubois** 10:43  
> One Excel workbook. Live formulas please, Joyce will want to click through a number. Summary tab up front I can screenshot for the CFO, hotel by hotel behind it.
>
> **Grace Thompson** 10:51  
> Files are in the folder. The statement of values is the one that went to market, and the insurance terms are the July 1 renewal we bound Friday. Leave Savannah out. It sells in August and the renewal was priced without it.
>
> **Grace Thompson** 10:52  
> Also can you rank the hotels by how much their cost goes up by 2050 in the high scenario (SSP5-8.5)? Engineering has budget for five site visits and I want to send them to the right five. A few words on what's driving each of those five would help me brief them.
>
> **Joyce Moore** 10:58  
> Please fill in my load template as a tab in the same workbook. Don't move the rows or columns, it uploads as is.
>
> **Luis Dubois** 11:04  
> And put today's number next to what we've actually lost. The Audit Committee asks every year whether the model is anywhere near reality. The comparison and a line or two on the summary is plenty.
>
> **Alexis Cole** 11:09  
> Method note v2.1 is in the folder and still current. Anything about how to do it, go with that. Curves are v4.
>
> **Luis Dubois** 11:15  
> Need it by noon Thursday. Thanks, running

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Damage\_and\_downtime\_curves\_v4.xlsx](inputs/Damage_and_downtime_curves_v4.xlsx) · Excel workbook, 9 KB
- [LRP\_climate\_load\_template.xlsx](inputs/LRP_climate_load_template.xlsx) · Excel workbook, 8 KB
- [Method\_note\_flood\_and\_wind\_cost\_v2.1.docx](inputs/Method_note_flood_and_wind_cost_v2.1.docx) · Word document, 38 KB
- [Property\_loss\_run\_2016\_2026.xlsx](inputs/Property_loss_run_2016_2026.xlsx) · Excel workbook, 16 KB
- [Property\_program\_bound\_terms\_2026-27.pdf](inputs/Property_program_bound_terms_2026-27.pdf) · PDF, 5 KB
- [SOV\_owned\_hotels\_2026\_renewal.xlsx](inputs/SOV_owned_hotels_2026_renewal.xlsx) · Excel workbook, 13 KB
- [Strandline\_hazard\_extract\_20260521.csv](inputs/Strandline_hazard_extract_20260521.csv) · CSV table, 205 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Flood\_and\_wind\_cost\_LRP\_2026.xlsx](output/Flood_and_wind_cost_LRP_2026.xlsx) · Excel workbook, 972 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Luis, the climate cost workbook is ready. Flood and wind cost us about **\$9.5M a year today**. By 2050 that rises to **\$15.1M** in the plan base and **\$16.8M** in the downside.
>
> | \$ thousands a year (2026 dollars) | Today | 2035 base | 2050 base | 2035 downside | 2050 downside |
> |---|---|---|---|---|---|
> | Repairs, uninsured | 1,659 | 1,806 | 2,167 | 1,844 | 2,342 |
> | Lost margin, uninsured | 236 | 268 | 355 | 275 | 389 |
> | Flood and wind premium | 7,591 | 8,856 | 12,581 | 9,167 | 14,057 |
> | **Total** | **9,486** | **10,930** | **15,103** | **11,286** | **16,787** |
>
> **For the CFO:** premium is 89% of the 2050 downside increase. That rests on the method note's assumption that insurers keep today's ratio of premium to expected loss.
>
> **For the Audit Committee:** in total the model is close to reality. It expects \$4.1M of damage a year before insurance, and we averaged \$3.7M over 2016 to 2025.
> - **Two misses offset each other:** modeled flood is 72% of actual, and modeled wind is about twice actual.
> - **Ten years is a thin test:** 2017 alone is half of the actual losses.
>
> **Grace, your five site visits**, ranked by dollar increase to 2050 in the high scenario:
> 1. **Miami Brickell, +\$1.9M.** Floodwater reaches the basement plant in a 1-in-10-year flood by 2050; today that flood stays out.
> 2. **Capitol Riverfront, +\$0.9M.** It has basement plant and a low first floor. The 1-in-25-year flood starts getting in.
> 3. **Inner Harbor, +\$0.7M.** It also has basement plant, and about 70% of the increase arrives by 2035.
> 4. **Old Town Waterfront, +\$0.5M.** It is a low masonry building, and water reaches the first floor far more often.
> 5. **Charleston Harbor, +\$0.4M.** The increase is three quarters flood and one quarter wind.
>
> None of the five has a flood barrier. Two results could change the list:
> - **Inner Harbor:** today's 1-in-25-year flood stops 3 cm below the assumed door sill. If the real sill is 12 cm instead of 15 cm, the hotel drops to eighth and New York's Financial District moves up to fifth. Have them measure it.
> - **New York Financial District:** it ranks sixth, only about \$50,000 behind Charleston. The model assumes its barrier always goes up, but it wasn't deployed for Ida in 2021. With no barrier it would rank first, so I'd confirm the deployment plan even without a visit.
>
> **Joyce:** your template is the "LRP load" tab, with rows and columns unmoved. The cells are formulas rounded to whole thousands. If the upload only takes values, paste them as values first. Account 7415 carries the full flood and wind premium, so check it isn't also budgeted elsewhere. To trace any number, start with the example on the "Notes and checks" tab.
>
> **Alexis:** the run follows method note v2.1 and curves v4 throughout, with no departures. I rebuilt the cost model separately outside Excel, and every hotel's figures matched.
>
> The hotel driver notes, and the what-if figures on the Ranking and Notes tabs, are typed text. Reread them if inputs change.
>
> Files are in output/:
> - Flood_and_wind_cost_LRP_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the costs and hotel ranking separately, and they match. The plan template is filled in without being moved. The one wrong remark, about rare storms' share of wind losses, sits on a back tab and changes no decision.
- **Nothing** (counts). I rebuilt the costs, top-five ranking and loss comparison separately and they matched. The plan template is filled in without moving anything. The one slip, "over half" instead of about 45%, sits in a background note and changes no decision.
- **Nothing**. I rebuilt the costs from the source files and every total and the top-five ranking matched. The formulas are live and the plan template is filled as asked. The one misstated share is a side remark that changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Loss check tab says storms of 1-in-100 years and rarer make up over half of the model's wind figure. By the method note's own averaging rule they make up about 45%. No cost figure changes and the conclusion still holds. *(fact or figure)*

The verdict: The workbook answers every request, and an independent rebuild matches its costs, hotel ranking and plan load, with live formulas throughout. The only fault found is one explanatory line that slightly overstates how much rare storms contribute to modeled wind loss.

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
| What it does best | Every cost figure is right and traceable by live formula, and it flags which hotels could enter or leave the top five and why. | Every cost figure is right, follows the method note, and can be clicked back from the summary to the raw hazard data. | Follows the method note exactly with traceable live formulas, and flags what could change the five site visits, such as Baltimore's sill height and New York's barrier. |
| What holds it back | One supporting line overstates how much of the modeled wind cost comes from rare storms: over half stated, about 45% by the method. | The driver notes and sensitivity figures are typed text, so they will not update, and one loss-check remark overstates the rare-storm share. | One comment on the loss check tab overstates how much of the modeled wind cost comes from rare storms; some summary text is dense. |
| Why this grade | It answers every request with correct numbers, a one-page summary, a ready-to-upload plan tab and an honest check against real losses. It also warns where small measurement errors would change the site visits. The one slip is harmless. | All requests are met with correct, live numbers and an untouched upload template. It also warns which hotels could change the site-visit list and explains why the model's match to past losses is partly luck. | Every request is met with correct figures: cost summary, hotel detail, ranking with reasons, upload tab and honest comparison with real losses. Most professionals would slip on at least one rule; this has only a harmless wording error. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the costs from the source files, and the totals, hotel ranking, loss comparison and what-if cases all matched. The plan template is intact, formulas are live, and the summary is ready for the CFO.
- **Nothing** (counts). I rebuilt the calculation from the source files and the totals, hotel ranking and loss comparison all matched. The summary, upload tab and site-visit reasons are complete, follow the company's method and can be used now.
- **Nothing**. I rebuilt the costs from the source files and every hotel's total matched. The summary, ranking, plan template and loss comparison are all there, follow the company's method, and state their limits honestly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook answers every request with live formulas. An independent rebuild matched its yearly costs, hotel ranking and loss comparison. The plan template is filled in without moving anything, and the notes state clearly what could change the five site visits. No mistakes found.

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
| What it does best | Every headline cost, the hotel ranking and the what-if tests match an independent rebuild, and live formulas trace back to the source files. | Every cost figure rebuilds exactly from the source files, through live formulas that run from the summary down to each hotel's individual flood. | Follows the method note exactly in a live, traceable workbook, and flags the few assumptions that could change which hotels get site visits. |
| What holds it back | The driver notes and what-if figures are typed text, and the summary's reality-check paragraph runs longer than the line or two requested. | The hotel driver notes and what-if figures are typed text, so they will go stale if inputs change, though the message says so. | The driver notes and what-if figures are typed text, and the summary tab is fairly dense for a CFO screenshot. |
| Why this grade | I recalculated the totals from the raw files and they matched. Everything each person asked for is there. It also warns which site visits could change and why, which most professionals would not have tested. | My independent rebuild matched all the totals and the top-five ranking. It answers every person's request and warns which site visits hinge on a 3 cm door sill or an undeployed barrier, which most analysts would miss. | Every request is answered with correct, clickable figures: costs, ranking, load template and comparison with real losses. It also warns where a few centimeters or an undeployed flood barrier would change the answer, which most analysts would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole model in Python from inputs/ (hazard units, sill, barriers, v4 curves, downtime, deductibles and sublimits, trapezoid rule plus tail, premium scaling). All five portfolio totals match: 9,486 / 10,930 / 15,103 / 11,286 / 16,787 (\$ thousands). The repairs, lost margin and premium lines match too.
- Hotel-by-hotel totals and the 2050 SSP5-8.5 ranking match my rebuild for all 23 hotels. The top five and New York in sixth place are confirmed.
- Copied inputs checked cell by cell: all 1,920 hazard rows, the loss run, and the statement of values and COPE data. No differences from the source files.
- Bound terms checked against the PDF: flood and wind deductibles by zone, county and state, sublimits in excess of the deductible, and premiums with 4.10% taxes and fees. All correct.
- Loss history rebuilt: 42 claims, 2016 to 2025, Savannah and sold hotels excluded, indexed to 2026 dollars. Flood 2,684, wind 1,012, total 3,696, company share 2,127. All match, and 2017 is 50% of the total.
- Driver notes checked against return-period depths and losses for Miami, Capitol Riverfront, Inner Harbor, Old Town, Charleston and New York. All statements hold.
- What-if claims re-run: with a 0.12 m sill, Inner Harbor falls to eighth and New York moves to fifth. With no New York barrier, New York ranks first. With Norfolk 1 cm deeper, its increase is about \$0.34M and it ranks eighth. All confirmed.
- LRP load tab compared with the template: rows, columns, labels, codes, number formats and total formulas are unchanged. Straight-line interpolation for FY2027 to FY2036 is correct, in whole thousands.
- Workbook recalculated in LibreOffice: no changed values and no error cells. Formulas are live and consistent down each calculation block.
- Page images of the Summary, Hotels, Ranking, LRP load, Loss check and Notes tabs viewed: readable, with no overlaps or cut-off text.
- Figures in the message checked against the workbook and my rebuild: 89% premium share, 72% flood, about twice for wind, 70% by 2035, and the \$50,000 gap. All agree.

Inspector 2:

- Rebuilt the whole model in Python from inputs/ (sill, barriers, curves, downtime, deductibles and sublimits, trapezoid plus tail, premium scaling). All 115 hotel and climate-point rows match the Annual cost tab to the cent.
- Totals match: \$9,486k today, \$10,930k and \$15,103k plan base, \$11,286k and \$16,787k downside.
- Ranking for all 23 hotels, dollar increases, and flood/wind splits match. The top five are Miami, Capitol Riverfront, Inner Harbor, Old Town and Charleston.
- Driver notes for the five hotels checked against hazard depths, first-floor heights and loss by return period. All hold, including 0.12 to 0.41 m at Inner Harbor and \$2.6M to \$8.6M at Old Town.
- What-if claims re-run: 0.12 m sill, no New York barrier, and Norfolk one centimeter deeper. Ranks and dollar figures come out as stated.
- Loss history rebuilt: 42 claims, 2016 to 2025, Savannah and sold hotels excluded, indexed to 2026. Flood \$2,684k, wind \$1,012k and company share \$2,127k match. The 2017 share (50%) and the two-claim share (37%) also match.
- Load template compared cell by cell with the original: no moved rows or columns and no changed labels or number formats. Interpolated years and whole-thousand rounding are right, including FY2036 on the 2035 to 2050 line.
- Statement of values, COPE data and loss run in the workbook compared with inputs: no differences. Bound terms and premiums with 4.10% taxes and fees agree with the PDF.
- Full recalculation in LibreOffice: results unchanged, no error cells, all 12 checks show OK. Changing the sill or barrier input flows through to the Summary and Ranking tabs.
- Page images of the Summary, Hotels, Ranking, LRP load, Loss check and Notes tabs viewed: no cut-off or overlapping text. The chart matches the table.
- Message figures and statements compared with the workbook and my rebuild: consistent. All requested items are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cost to the company (company share of repairs and lost margin plus flood and wind premium), 23 hotels without Savannah (MH-022), constant 2026 dollars: about \$9.49M a year today; SSP2-4.5 \$10.93M in 2035 and \$15.10M in 2050; SSP5-8.5 \$11.29M in 2035 and \$16.79M in 2050. The 2050 SSP5-8.5 uplift is about \$7.30M, or 77%. Deductibles and sublimits are applied at each return period before trapezoid averaging with a 1/500 tail.
   - The work **agrees**
2. Split of today's cost: uninsured repairs \$1.660M, uninsured lost margin \$0.236M, flood and wind premium \$7.591M (flood \$4,195,230 plus wind \$3,395,742, with taxes and fees, from the bound terms). In 2050 under SSP5-8.5: \$2.342M, \$0.389M and \$14.057M.
   - The work **agrees**
3. Ground-up expected annual loss: \$4.05M today (flood \$1.93M, wind \$2.13M); 2035 \$4.64M (SSP2-4.5) and \$4.78M (SSP5-8.5); 2050 \$6.34M and \$7.02M. The insurer's share today is \$2.16M. Ground-up loss is shown for information and is not added to premium.
   - The work **agrees**
4. Top five hotels by cost uplift from today to 2050 under SSP5-8.5: Miami Brickell \$1.89M, Capitol Riverfront (Washington) \$0.88M, Inner Harbor (Baltimore) \$0.72M, Old Town Waterfront (Alexandria) \$0.45M, Charleston Harbor \$0.44M. Financial District (New York) is sixth at \$0.39M.
   - The work **agrees**
5. Drivers: flood explains most of the uplift at all five. At Miami, Washington and Baltimore, water reaches basement plant at a shorter return period (25 to 10 years in Miami, 50 to 25 years in the other two). Alexandria and Charleston are low rise masonry hotels where deeper water raises damage at most return periods.
   - The work **agrees**
6. Plan load totals in \$000, straight-line interpolation from 2025: PLAN\_BASE FY2027 9,775, FY2031 10,353, FY2035 10,930, FY2036 11,208. PLAN\_DOWN FY2027 9,846, FY2031 10,566, FY2035 11,286, FY2036 11,653. FY2027 PLAN\_BASE by account: 6620 1,689; 4990 242; 7415 7,844. Totals may differ by 1 from rounding.
   - The work **agrees**
7. Loss history check, 2016 to 2025, causes FL and WD, 23 hotels in the run, indexed to 2026: 42 claims averaging \$3.70M a year ground-up against \$4.05M modeled, and \$2.13M company share against \$1.90M modeled. The model is about 10% above history ground-up and about 11% below on company share, partly because many past losses were small and fell under the deductible. Ten years is a short record for rare events.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
