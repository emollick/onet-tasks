# Build a senior-living supply-chain footprint

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 19976

> **O\*NET task:** Perform environmentally extended input-output (EE I-O) analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an environmentally extended input-output model and use it to footprint a senior-living nonprofit's yearly purchases, restate last year, and explain the change. |
|:---|:---|
| Employer (invented) | Baywide Nonprofit Purchasing Cooperative, San Francisco, CA |
| To hand over | Excel workbook with live model and one-page summary |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **35 minutes**, so 97.3% of a person's time is saved (three judges: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#member-footprints**, Baywide Nonprofit Purchasing Cooperative
>
> **Virginia Medina**, Tue Oct 13, 2026, 9:08 AM  
> Good morning! Hope you had a lovely long weekend. Estuary Commons sent their FY26 ledger on Friday, so their supply-chain footprint is ready for you to pick up. 🙂
>
> **Virginia Medina**, 9:11 AM  
> It's the usual member workbook, one Excel file, same tabs as the one Christian did for FY25. Emeka's email explains what changed over there this year, and it was a lot. They took the Walnut Creek kitchen in house.
>
> **Donald Martinez**, 9:19 AM  
> Morning, both! This will be the first one on the 2022 tables. The Make, Use and satellite sheets are final, but I haven't derived the multipliers, so please build those in the workbook and leave the formulas live. I'd love to reuse your model tabs for the other members. FY25 needs to be rerun on the new tables too. The procedure has our conventions.
>
> **Virginia Medina**, 9:24 AM  
> Olga Fox, their CFO, is taking the Summary page to her finance committee on the 27th. They'll ask two things: did we go up or down, and why? A chart and a few plain sentences on that page would be perfect. They aren't technical folks, but they're sharp and they read closely.
>
> **Virginia Medina**, 9:26 AM  
> Could I have it by end of day Friday? That gives Donald Monday to look it over before I send it on. Thank you so much, I really appreciate you taking this one!
>
> **Files**
> - ECSL_AP_detail_FY2026.csv
> - 2026-10-09_Hanson_FY26_AP_detail.eml
> - ECSL_GL_crosswalk_FY2025.csv
> - ECSL_supply_chain_footprint_FY2025.xlsx
> - BNPC_EEIO_tables_2022.xlsx
> - MS-07_supply_chain_footprint_procedure.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-10-09\_Hanson\_FY26\_AP\_detail.eml](inputs/2026-10-09_Hanson_FY26_AP_detail.eml) · email, 2 KB
- [BNPC\_EEIO\_tables\_2022.xlsx](inputs/BNPC_EEIO_tables_2022.xlsx) · Excel workbook, 38 KB
- [ECSL\_AP\_detail\_FY2026.csv](inputs/ECSL_AP_detail_FY2026.csv) · CSV table, 292 KB
- [ECSL\_GL\_crosswalk\_FY2025.csv](inputs/ECSL_GL_crosswalk_FY2025.csv) · CSV table, 4 KB
- [ECSL\_supply\_chain\_footprint\_FY2025.xlsx](inputs/ECSL_supply_chain_footprint_FY2025.xlsx) · Excel workbook, 17 KB
- [MS-07\_supply\_chain\_footprint\_procedure.docx](inputs/MS-07_supply_chain_footprint_procedure.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ECSL\_supply\_chain\_footprint\_FY2026.xlsx](output/ECSL_supply_chain_footprint_FY2026.xlsx) · Excel workbook, 386 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Virginia and Donald, the Estuary Commons FY26 workbook is ready for Donald's review on Monday. The tabs follow last year's, with the updated crosswalk and live model tabs behind them. All the release checks in the procedure pass, and the ledger matches Emeka's control totals.
>
> **Did they go up or down?** Up 9%.
>
> | | FY26 | FY25 rerun on 2022 tables | FY25 as published |
> |---|---|---|---|
> | Greenhouse gases, t CO2e | 3,225 | 2,947 | 3,635 |
> | Freshwater, m³ | 414,127 | 372,442 | 434,418 |
>
> Olga's committee has already seen 3,635, and against that FY26 would wrongly look like a drop. The Summary shows both figures and explains the difference.
>
> **Why?** The total rose 278 t:
> - **Kitchen rebuild at Walnut Creek, +215 t:** this is a one-time item, counted in full this year.
> - **Walnut Creek meals, +69 t:** I read this as better measurement, not more food. Larkhaven's bill was estimated from a national food service average, and now we see the actual groceries. Resident numbers hardly moved. We don't have Larkhaven's purchase records, so this is a judgment, and the Summary words it that way.
> - **Smallwares and repairs for the new kitchen, +25 t.**
> - **Other capital projects, −50 t.**
> - **Everything else, +18 t.**
>
> **Donald, please check these:**
> 1. **New accounts:**
>
>    | Account | Commodity | Report category |
>    |---|---|---|
>    | 1535 Commercial kitchen equipment | MAC | Capital goods |
>    | 6155 Kitchen smallwares | MET | Food & beverage |
>    | 6160 Kitchen equipment repair | RPR | Building upkeep & grounds |
>    | 6340 Telehealth & eMAR subscription | INF (it is a software fee) | Office, IT & professional |
>
> 2. **By emitting sector:** I placed releases by commodity, which is what last year's numbers appear to use. The version by producing industry is in the Chain tab, and the totals are the same.
> 3. **Possible overlap with Scope 1 and 2:** Walnut Creek's gas and electric bills stayed level through the changeover, so Larkhaven was probably cooking on Estuary Commons' meters. The contract estimate also includes kitchen energy, up to about 130 t in FY25 and 31 t in FY26. MS-07 doesn't cover this, so I left it in. Taking it all out would raise the increase to about 376 t.
>
> The Setup tab explains how to reuse the model tabs for other members. The By account and By category lists, the Bridge tab, and the Summary and Notes wording are specific to Estuary Commons. The "Prepared by" and "Reviewed by" lines at the end of Notes are blank for you to fill in.
>
> I checked the file in LibreOffice, not Excel, so please glance at the Summary's print preview before it goes to Olga.
>
> Files are in output/:
> - ECSL_supply_chain_footprint_FY2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 1 |
| Without it | 40 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The footprint, the restated comparison and the explanation of the rise hold up and are clearly written. But one forecast for the finance committee points the wrong way, and the reuse steps could leave this member's figures in another's report.
  - Correct the Summary's forecast that a full year of Walnut Creek food adds about 30 tonnes, allowing for the unusually heavy first month, and update the supporting calculation and note. (20 minutes)
  - Extend the reuse instructions so all of last year's published figures are replaced for another member, and add a check that catches leftover Estuary Commons numbers. (12 minutes)
- **40 minutes** (counts). The footprint, restated comparison and main explanation hold up and agree with the ledger. But the finance committee would be told food emissions will rise when they should fall, and reuse could carry this member's old figures into another's report.
  - Correct the Summary's forecast that Walnut Creek food adds 30 tonnes next year, leaving out the heavy opening month, and adjust the related meals explanation, Notes and calculation. (25 minutes)
  - Extend the reuse instructions to replace all of last year's published totals, category, sector and tier figures, and add a check that catches leftovers from Estuary Commons. (15 minutes)
- **50 minutes**. The footprint totals, restated comparison, chart and main explanation hold up. But the finance committee would be told food emissions will rise next year when the evidence points to a fall, and reusing the file could carry over old figures.
  - Correct the Summary's forecast that Walnut Creek food adds 30 tonnes next year; allow for October's heavy opening order there, in the meals explanation, and in the supporting notes and calculations. (35 minutes)
  - Extend the reuse instructions to replace all of last year's published figures, and add a check that catches another member's old numbers left behind. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Summary tells the finance committee that a full year of Walnut Creek food buying will add about 30 tonnes next year. That scales up an unusually heavy opening month; at the later buying rate the effect is a fall of about 28 tonnes. *(reasoning or advice)*
2. The instructions for reusing the workbook replace only part of last year's published figures. Estuary Commons' old totals, category, sector and tier figures would stay in another member's report, and the checks would still say all pass. *(missing)*

The verdict: The footprint is correct, traceable to the ledger, and clearly explains the 9% rise and the restated prior year. Two things need fixing: an unreliable forecast on the Summary page, and reuse steps that could leave this member's old figures in another member's report.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It gets the totals right and tells the committee which part of the rise is real and which comes from measuring kitchen food differently. | It explains the 9% rise plainly, separating the one-time kitchen rebuild from a change in how Walnut Creek meals are measured. | The live model gives correct totals for both years, and the one-page Summary plainly separates the one-time kitchen rebuild from a change in measurement. |
| What holds it back | The Summary's next-year forecast for Walnut Creek food points the wrong way, and the reuse steps leave this member's old figures behind. | The Summary's forecast of 30 extra tonnes next year rests on an unusually heavy opening month and may point the wrong way. | The Summary's forecast of about 30 extra tonnes next year rests on an unusually heavy opening month and probably points the wrong way. |
| Why this grade | I rebuilt the FY2026 totals independently and they matched exactly. The one-page Summary answers both committee questions clearly and honestly. The wrong forecast and incomplete reuse steps are real, but quick to fix in Donald's review. | The totals match the ledger, last year is properly rerun, and the one-page summary answers both committee questions honestly. One forecast sentence and the reuse instructions need fixing, but both are quick repairs during Monday's review. | I rebuilt both years' totals and they matched exactly. The committee's two questions get honest, readable answers. One forecast sentence and the reuse instructions need fixing, but both are quick corrections and leave the main results untouched. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The main answer, up 9% mostly from the kitchen rebuild, is sound and clearly explained. But one forecast going to the finance committee points the wrong way, and the reuse steps would leave this member's old figures in another's report.
  - Correct or remove the Summary's forecast that a full year of Walnut Creek's own food adds 30 tonnes, and fix the full-year estimates behind it in Bridge and Notes. (20 minutes)
  - Change the reuse steps so all of last year's published figures are replaced, not just the account table, or Estuary Commons' numbers will appear in another member's report. (10 minutes)
- **35 minutes** (counts). The main results, explanation and chart are sound and match the ledger. But the page going to the finance committee forecasts a rise where recent spending points to a fall, and the reuse steps could mix members' figures.
  - Correct the Summary's forecast that Walnut Creek's food adds about 30 tonnes next year; October's opening stock-up inflated it. Update the supporting calculation and matching Notes figures. (25 minutes)
  - Rewrite the reuse instructions so all of last year's published figures are replaced for another member, not just the account list, and Estuary Commons' numbers cannot carry over. (10 minutes)
- **35 minutes**. The main results, explanation and chart are sound. But the page for the finance committee forecasts a rise where recent spending points to a fall, and the reuse steps could silently carry this member's figures into another's report.
  - Correct the Summary's forecast that Walnut Creek food adds 30 tonnes next year; allow for October's unusually large opening order, there and in the supporting figures and notes. (25 minutes)
  - Extend the reuse instructions to replace all of last year's published figures, so Estuary Commons' old totals cannot appear in another member's report. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Summary tells the finance committee that a full year of Walnut Creek's own food will add about 30 tonnes. That treats October's large opening order as a normal month. At the spending rate since November, the figure would fall by about 28 tonnes. *(reasoning or advice)*
2. The instructions for reusing the workbook replace only part of last year's published figures. Estuary Commons' old totals, categories, sectors and tiers stay behind and would appear as another member's own, while the checks still say everything passes. *(does not work)*

Slips that would do no harm:

1. The reuse steps say just to list each account, but the formulas beside the list stop at 60 accounts. A member with more would have that spend left out until someone copies the formulas down. The checks do flag it. *(does not work)*

The verdict: The footprint is calculated correctly, and the one-page summary explains clearly why it rose 9%. However, its forecast for next year's meals points the wrong way, and the reuse instructions would leave this member's old figures in another member's report.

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
| What it does best | It separates the one-time kitchen rebuild from a measurement change in Walnut Creek meals, and restates last year so the comparison is fair. | It gets both years' totals right on the new tables and separates the real kitchen-rebuild increase from a change in how meals are measured. | It answers up or down, and why, correctly, separating the one-time kitchen rebuild from a meals increase caused by better measurement. |
| What holds it back | The Summary's forecast of about 30 extra tonnes next year rests on an unusually large opening food order and would mislead the finance committee. | The Summary tells the finance committee next year gains about 30 tonnes from Walnut Creek food, a figure inflated by October's opening stock order. | The Summary's forecast of about 30 more tonnes next year rests on an unusually large opening food order and should be near zero. |
| Why this grade | The main totals are sound, traceable and plainly explained, with the hard question of what really changed answered honestly. One forecast sentence and the reuse steps need fixing, but both are small repairs during the planned review. | An independent recalculation matched every headline total. The one-page summary answers both committee questions plainly and honestly. The next-year forecast and the reuse instructions need fixing, but neither changes this year's answer. | My independent rebuild matched both yearly carbon totals. The one-page summary is plain and honest, and the model is live and checked. One forecast sentence and the reuse steps need fixing, but the main answers stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the model independently in Python (D, B, A, L, AR5 factors, price index, margins): FY26 3,224.8 t and 414,127 m3, FY25 restated 2,947.0 t and 372,442 m3. All match the workbook, including every category and account total and all four tiers.
- Compared the Ledger tab with the CSV line by line: 1,949 lines, no differences. Net, tax and total match the control totals in Emeka's email.
- Compared Make, Use, Satellite, Price index and Margins with the BNPC tables file: no cell differs.
- National test with 2022 final demand: the model returns 4,938,032.9 kt CO2e and 385,821 million m3, equal to the satellite totals.
- Checked the four new accounts against their line descriptions: MAC, MET, RPR and INF are all reasonable.
- Checked the Bridge items (215, 69, 25, -50, 18), the 13%, 46%, 130 t and 376 t figures, and the level Walnut Creek utility bills. All reproduce.
- By emitting sector uses the commodity basis. The published FY25 gas-distribution water ratio supports the claim that this is last year's basis, and the choice is disclosed. No fault reported.
- Recalculated in LibreOffice: ALL CHECKS PASS and no error values. The Summary fits one page and the chart matches its data.
- Followed the Setup steps for another member by changing the shaded cells and the published By account table. Estuary Commons' published figures stayed in place and Checks still passed.
- Added a 61st GL account as Setup step 3 describes. The new Accounts row stayed empty and Checks flagged it.

Inspector 2:

- Rebuilt the 2022 model independently in Python (industry technology, AR5, price index, margins): FY26 3,224.8 t and 414,127 m3, FY25 restated 2,947.0 t and 372,442 m3. All match the workbook.
- Ledger tab against the AP CSV: all 1,949 lines match, and the net, tax and total control figures agree. In-scope spend of \$13,262,462.61 is confirmed.
- Make, Use, Satellite, Price index and Margins tabs against the supplied tables: no differences.
- Category, account, emitting-sector and tier totals agree with each other, and the national closure test returns the satellite totals.
- Recalculated the workbook in LibreOffice: no figure changed. The only differences were blank-result cells stored as 0. Formulas are live.
- Bridge items (+215, +69, +25, -50, +18), the 80% water share, 'about half was higher prices' and the 130 t / 376 t overlap figures all reproduce.
- Emitting-sector basis: last year's published pattern (GOV 1.1, GAS 48.6) fits the by-commodity placement used, and the choice is disclosed.
- Summary page image and chart: one page, readable, and labels match the Bridge data.
- Tested the next-year forecast against Walnut Creek's monthly food spend: it does not hold once October is separated out.
- Traced every reference to the 'FY2025 published' tab against the Setup reuse steps: the steps leave out columns that feed the Summary.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FY2026 in-scope spend is \$13,262,463 net of sales tax. The ledger's 1,949 lines net to \$18,484,560.48, matching the control total in the email, and \$5,222,097.87 is out of scope (6450, 6455, 6515, 7010 to 7050).
   - The work **agrees**
2. FY2026 supply-chain greenhouse gases are about 3,225 t CO2e and freshwater withdrawals about 414,100 m3, or 0.243 kg CO2e per dollar. Route: D = V/q, A = (U/g)D, L = inverse of (I - A), B by industry from the satellite with CH4 28 and N2O 265, then spend deflated to 2022 by commodity and split by margins. New accounts mapped 1535 to MAC, 6155 to MET, 6160 to RPR, 6340 to INF. Other defensible mappings of these four move the total by only a little.
   - The work **agrees**
3. FY2025 restated on the 2022 tables is about 2,947 t CO2e and 372,400 m3 (0.234 kg per dollar), against 3,635 t and 434,400 m3 as published on the 2017 tables. Like for like the footprint rose about 278 t, or 9.4%. Comparing with the published figure would wrongly show a fall of about 11%.
   - The work **agrees**
4. FY2026 by category, t CO2e (restated FY2025 in brackets): Food & beverage 1,414 (1,041); Capital goods 360 (194); Water & waste 342 (321); Care supplies & pharmacy 271 (275); Building upkeep & grounds 240 (236); Office, IT & professional 184 (178); Housekeeping & laundry 149 (142); Contract food service 91 (376); Vehicles & transport 88 (84); Contract care & staffing 87 (100).
   - The work **differs, and the work is right**: Only 3.8 t of kitchen repair moves from Food to Building upkeep, matching existing account 6415; other categories agree.
5. FY2026 by emitting sector, t CO2e: livestock 539, electric power 433, freight and transport 317, grain and field crops 299, waste 241, oil, gas and mining 217. Tiers: tier 1 894 (28%), tier 2 1,175 (36%), tier 3 651 (20%), tier 4 and beyond 506 (16%).
   - The work **agrees**
6. Why it rose: capital goods added about 166 t, with the Walnut Creek kitchen project (1510 WC lines about 149 t plus 1535 about 66 t) a one-time item of about 215 t. All dining together, Food & beverage plus Contract food service, rose about 87 t: food accounts up 372 t and the Larkhaven contract down 285 t. Alameda and Fremont food was flat (about 1,034 t against 1,041 t).
   - The work **agrees**
7. Part of the dining rise probably reflects measurement. The contract was estimated with one average factor for food service, lodging and recreation, while the same kitchen's food is now counted from actual purchases, and the resident count was almost unchanged (168 against 167). A careful summary says this rather than claiming that in-house dining is more polluting.
   - The work **agrees**
8. Model check: with 2022 national final demand as input the model returns 4,938,033 kt CO2e and 385,821 million m3, equal to the satellite totals. Sample multipliers per 2022 producer dollar, kg CO2e: MEA 1.083, DAI 0.951, ELE 2.723, WAS 1.148, FSV 0.230, CON 0.215.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
