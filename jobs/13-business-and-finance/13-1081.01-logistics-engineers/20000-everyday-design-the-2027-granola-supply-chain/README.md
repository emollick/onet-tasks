# Design the 2027 granola supply chain

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 20000

> **O\*NET task:** Design comprehensive supply chains that minimize environmental impacts or costs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the lowest-cost supply chain for a private-label granola program, from oat mills to ten distribution centers, that cuts emissions per case by 30%. |
|:---|:---|
| Employer (invented) | Sehome Organic Foods, Bellingham, WA |
| To hand over | Word design document with network map, and supporting Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **30 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Munoz, Director, Private Label Supply, Fernhollow Grocers Cooperative  
> **To:** Soo-ah Cruz, Logistics Engineering, Sehome Organic Foods <scruz@sehomeorganicfoods.com>  
> **Cc:** Paul Ryan <pryan@sehomeorganicfoods.com>; Crystal Bishop <cbishop@sehomeorganicfoods.com>  
> **Date:** Wednesday, July 15, 2026  
> **Subject:** Granola supply chain for 2027
>
> Hi Soo-ah,
>
> I hope you're getting some of that good Bellingham summer. Thank you again for the plant tour in May. Our team still talks about it.
>
> With the 2027 terms agreed, we're ready for the part I've been looking forward to: the supply chain itself. Could you design it for us, from the oat mills through your two plants to our ten DCs? We need the lowest-cost design that meets our commitment to cut the footprint per case by 30% from the base year.
>
> Two things would be a great help:
>
> 1. **A design document (Word, about four to six pages)** for our sourcing committee. Please show which mill supplies which plant, which plant supplies each DC, and how the freight moves and in what volume, with a network map or flow diagram. Include cost and footprint per case against the base year. The committee will ask what the 30% costs us, so please set your design beside the cheapest one with no footprint target and the lowest-footprint one we could run.
> 2. **The workbook behind it (Excel)**, with the lane-by-lane plan and the calculations, so Graciela Turner in our sustainability group can follow the numbers.
>
> Everything should be attached: the program terms, Virginia Lewis's DC requirements, Graciela's emissions guide, and from your side Crystal's plant and supply data, Paul's 2027 lane rates and the base-year shipment file. Graciela hasn't worked out the base-year footprint, so please take it from the shipments.
>
> If I could have both by Thursday, July 30, I'll have time to read them properly before the committee meets on August 4.
>
> Thank you so much, Soo-ah. It's a pleasure working with you all.
>
> Warmly,  
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2027\_program\_terms\_FGC-PL-0387.docx](inputs/2027_program_terms_FGC-PL-0387.docx) · Word document, 37 KB
- [base\_year\_shipments\_Jul25-Jun26.csv](inputs/base_year_shipments_Jul25-Jun26.csv) · CSV table, 136 KB
- [fernhollow\_dc\_requirements\_2027.xlsx](inputs/fernhollow_dc_requirements_2027.xlsx) · Excel workbook, 8 KB
- [fernhollow\_emissions\_guide\_v3.1.pdf](inputs/fernhollow_emissions_guide_v3.1.pdf) · PDF, 3 KB
- [lane\_rates\_2027\_T27-03.xlsx](inputs/lane_rates_2027_T27-03.xlsx) · Excel workbook, 11 KB
- [sehome\_plant\_and\_supply\_data\_2027.xlsx](inputs/sehome_plant_and_supply_data_2027.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Granola\_2027\_supply\_chain\_design.docx](output/Granola_2027_supply_chain_design.docx) · Word document, 394 KB
- [Granola\_2027\_workbook.xlsx](output/Granola_2027_workbook.xlsx) · Excel workbook, 195 KB

Granola\_2027\_supply\_chain\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Granola_2027_supply_chain_design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Granola_2027_supply_chain_design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Latoya,
>
> The design document (Word, five pages) and the workbook behind it are ready. The lowest-cost design that meets the 30% commitment costs \$10.019 a case, 5.6 cents below the base year even at 2027's higher prices.
>
> | | Base year | Cheapest, no target | 30% design | Lowest footprint |
> |---|---|---|---|---|
> | Cost per case | \$10.075 | \$9.995 | \$10.019 | \$10.081 |
> | Footprint per case (kg CO2e) | 1.436 | 1.106 | 1.005 | 0.913 |
> | Cut from base year | – | 23.0% | 30.0% | 36.5% |
>
> **What the 30% costs:** \$36,206 a year, or 2.4 cents a case, over the cheapest design. It pays for moving Tracy, McDonough and most of Lancaster from truckload to intermodal.
>
> **The network:**
> - **Bellingham** takes Great Falls oats, mostly by rail. It supplies Auburn, Tracy, Rialto, Salt Lake City and part of Aurora.
> - **La Crosse** takes Grand Forks oats by truck. It supplies the rest of Aurora, plus Albuquerque, Lancaster, Joliet, Carlisle and McDonough.
>
> **For the committee to decide:** do you want some headroom? The design lands exactly on 30% and depends on full 26-pallet loads.
> - Base-year trailers averaged 24.2 pallets. At that fill, the design would cut only 27.7%.
> - Moving all of Lancaster and Carlisle to intermodal costs \$16,760 a year more and cuts 32.6%, or 30.5% at base-year fill.
> - I recommend it. The terms call for the lowest cost that meets 30%, so we would both need to agree.
>
> **Please confirm with Virginia:**
> 1. Can DC orders be held to full 26-pallet loads from January?
> 2. Can Salt Lake City take a truck of about 17 pallets every two weeks? Its base-year deliveries were 8 pallets or fewer. If not, it goes back to LTL for \$19,725 a year more, and the 30% still holds.
>
> On our side, Crystal still needs to confirm three things: La Crosse's full 720,000 cases, the 20 hopper cars at Bellingham, and a backup for Grand Forks oats.
>
> For Graciela, the workbook calculates the base-year footprint load by load from the shipment file, leaving out seven voided loads. Freight and cases agree with Exhibit A. The plan sheets recalculate if she changes an input, but they don't choose new lanes. The "Trade-off" sheet's cost curve and input-change results are fixed values from the model.
>
> Files are in output/:
> - Granola_2027_supply_chain_design.docx
> - Granola_2027_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the plan from the source files and got the same costs, footprints and routes. The one slip, a rail-load count covering only deliveries, changes no cost, footprint or decision, and the supply tables show the rest.
- **Nothing** (counts). I rebuilt the calculation from the source files, and all three plans' costs and footprints matched. Every contract term is met. The one slip, an intermodal count covering only deliveries to warehouses, changes no decision.
- **Nothing**. I recalculated the base year and all three plans independently, and costs, footprints and terms all match. The intermodal count covers only deliveries to the distribution centers; the supplier tables show the rest, and no decision depends on it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The list of changes says intermodal (truck-and-rail) carries about 364 loads, up from 47. That counts only deliveries to the DCs. With La Crosse's syrup and blend, which also switch from truck, the total is about 420. *(fact or figure)*

The verdict: The design is the lowest-cost one that meets the 30% cut, and its costs, footprints and what-if figures hold up when recalculated. It is open about having no margin. The only fault is a count of truck-and-rail loads that leaves out inbound ingredients.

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
| What it does best | It finds the lowest-cost plan that meets the 30% cut, prices that cut at \$36,206 a year, and proves each lane choice in live formulas. | It finds the true lowest-cost plan that meets the 30% cut, and prices that cut clearly at \$36,206 a year. | It finds the true lowest-cost plan meeting the 30% cut, prices that cut clearly, and warns there is no margin for part-full trucks. |
| What holds it back | The recommended plan lands exactly on 30% with no margin, so the committee must weigh a separate headroom option; one intermodal count also omits inbound loads. | The intermodal count of 364 loads leaves out inbound syrup and blend, and the layout leaves some half-empty pages. | The intermodal load count in the list of changes leaves out inbound syrup and blend, so it understates the shift from trucks. |
| Why this grade | The plan is correct, meets every contract term and answers the committee's cost question on page one. It warns that half-empty trucks would miss the target and prices a fix. The one slip is harmless. | It answers every question the committee will ask, with correct figures, a clear map and a traceable workbook. It also warns that the plan has no margin and prices a safer option, which most professionals would miss. | The committee gets a correct, lowest-cost plan, a clear price for the 30% cut, a readable map and a traceable workbook. It also flags the real risk of underfilled trucks and offers a costed fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I re-solved the plan from the source files; all three designs and the fallback costs matched. The confirmed faults are missing explanations and one inactive input cell. None changes the recommended network, its cost or the committee's decision.
- **Nothing** (the middle answer). I rebuilt the plan from the source files and got the same lowest-cost design, costs and footprints. The fallback costs are correct, and the workbook says they assume re-planning. The remaining gaps are wording and would not change the committee's decision.
- **Nothing**. An independent recalculation gave the same base-year footprint, recommended plan and two comparison plans. The fallback costs are correct for a re-planned network, as the workbook says. The remaining gaps in wording would not change the committee's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Rerun the plan with ten rail cars, then state in the risk table that the cut falls to about 28.6% unless more Lancaster and Carlisle freight moves to intermodal, which \$52,351 includes. (15 minutes)
  - Replace the ten typed pallet numbers on the Inputs sheet with cases divided by cases per pallet, then change one center's cases to test that plans and checks respond. (10 minutes)
- **30 minutes** (counts)
  - Reword the hopper-car row: ten fewer cars alone cuts only about 28.6%; the \$52,351 includes moving the rest of Lancaster and about half of Carlisle to intermodal. (20 minutes)
  - On the Inputs sheet, replace the ten typed 2027 pallet figures with cases divided by cases per pallet, then change one center's cases to test that plans and checks respond. (10 minutes)
- **35 minutes**
  - Reword the hopper-car risk row: the cut falls to about 28.6% unless remaining Lancaster and about half of Carlisle freight moves to intermodal, and \$52,351 includes that move. (20 minutes)
  - On the Inputs sheet, replace the ten typed pallet figures with cases divided by cases per pallet, then change a case figure to confirm plans and checks respond. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The risk table says ten fewer rail hopper cars would add \$52,351 a year. It omits that the plan would then cut only about 28.6%, missing the 30% commitment, unless more Lancaster and Carlisle freight also moves to intermodal. *(missing)*
2. The workbook and message say changing an input updates the plans. Changing a distribution center's 2027 cases does nothing: the plans read a separately typed pallets column, and the checks still show a pass. Pallets should be calculated from cases. *(does not work)*

Slips that would do no harm:

1. The fallback costs for Salt Lake City (\$19,725) and for moving 40,000 cases to Bellingham (\$7,516) assume other lanes are also re-planned, which is not stated. Made alone, those changes cost about \$21,962 and \$11,791. *(missing)*
2. The list of changes says intermodal carries about 364 loads, up from 47. That counts only outbound freight. Syrup and blend into La Crosse also switch from truck to intermodal, making about 420 loads, and the list never mentions it. *(missing)*

The verdict: The design is sound: it is the lowest-cost network that meets the 30% cut, and its costs, footprints and comparisons hold up. The weak spots are a risk table that hides a missed target and demand inputs in the workbook that change nothing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | All three plans are the true optimum under the terms, and it prices the 30% plainly: \$36,206 a year, 2.4 cents a case. | It finds the true lowest-cost network meeting the 30% cut and prices that cut clearly against the cheapest and lowest-footprint alternatives. | It finds the true lowest-cost network meeting the 30% cut and shows plainly what that cut costs against both alternatives. |
| What holds it back | The fallback for fewer hopper cars hides that the plan would miss 30% without further lane changes, and changing DC cases does not update the plans. | Changing a distribution center's cases in the workbook does nothing, and the rail-car risk line hides that the 30% target would be missed without further changes. | Some fallback costs omit that other lanes must change too, and changing a center's cases in the workbook does not update the plans. |
| Why this grade | My own solve matched all three plans to the dollar. The committee gets a clear map, a costed choice and a sensible warning about zero headroom. The faults sit in side scenarios and one input column. | My own re-calculation gave the same three designs and costs. The committee gets a clear answer, map, trade-off and honest warning about zero headroom. The faults sit in fallback notes and one workbook input, not the plan. | An independent rebuild matched all three designs' cost and footprint. The committee gets a clear answer, map, trade-off and honest warning about thin margin. The faults sit in side notes and one spreadsheet input, not the recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the base-year footprint from the 1,096 delivered loads: 1.4363 kg a case and a 30% limit of 1.0054. Matches. File freight and cases agree with Exhibit A.
- Built my own linear program over every 2027 lane, mode, mill, capacity, transit and hopper limit. Cheapest \$15,112,535 at 1.106 kg, 30% design \$15,148,740 at 1.005 kg, lowest footprint \$15,242,471 at 0.913 kg. All three match the submission.
- Checked the 30% design's lanes, pallets, loads and tons against my optimum. They match, and the Albuquerque tie is real and disclosed in the workbook.
- Re-solved the trade-off curve at eight cut levels, plus 10 and 25 hopper cars, 680,000 La Crosse cases and no direct Salt Lake City truck. All the workbook's dollar figures reproduce.
- Recalculated the fill test at 24.19 pallets: design cuts 27.7%, headroom option 30.5%, extra freight \$114,281. All match.
- Compared the Rates out, Rates in and Inputs sheets with the source files by eye. No differences seen.
- Recalculated the workbook in LibreOffice. No errors, same totals and all checks OK. Changing an emission factor, a lane rate, pallets or fill flows through. Changing 2027 cases does not.
- Viewed all five document pages, the map, the chart and the workbook page images. Labels are readable and agree with the tables.

Inspector 2:

- Base-year footprint rebuilt from the 1,096 delivered loads: 1.4363 kg a case, and freight and cases match Exhibit A. Agrees with the work.
- Own optimisation over all 2027 lanes and terms: cheapest \$15,112,535, 30% design \$15,148,740, lowest footprint \$15,242,471. All three match to the dollar, with the same lanes apart from the disclosed Aurora/Albuquerque tie.
- Trade-off curve re-solved at ten of the cut levels from 24% to 36%: every point matches.
- Input-change cases re-solved (La Crosse 680,000 and 760,000 cases, 10 and 25 hopper cars, no Salt Lake City truck): the workbook figures match when lanes are re-chosen.
- Rates, miles, transit limits, recipe, oat prices and emission factors compared with inputs: no differences found.
- Workbook recalculated in LibreOffice with eight inputs changed one at a time: no formula errors, results update, and checks turn to FAIL when a term is broken.
- Low-fill test (24.19 pallets a load): 27.7% for the design and 30.5% for the headroom option. Both confirmed.
- Document tables, map, chart and message compared with the workbook: figures agree and the page images are readable.
- Single changes in 'What has to hold' entered in the Design sheet with no other lane changed: costs differ from those quoted in the document.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base-year footprint is about 1.436 kg CO2e per case: 1,947.6 t over 1,356,000 delivered cases (16,950 pallets x 80). This is 1,604.7 t freight from the shipment file (7 void loads excluded) plus 342.9 t plant energy (968,240 Bellingham cases x 0.19 and 387,760 La Crosse cases x 0.41). The 30% target is therefore at most 1.005 kg per case.
   - The work **agrees**
2. Cheapest 2027 design with no footprint target costs about \$15.11 million (\$9.995 per case) at about 1.106 kg per case, 23% below the base year, so it misses the 30% commitment.
   - The work **agrees**
3. Lowest-cost design that meets 30% costs about \$15.149 million (\$10.019 per case) at 1.005 kg per case. With one mode per lane (all Lancaster freight by intermodal) it is about \$15.150 million (\$10.020 per case) at 1.002 kg, 30.2% below base. Either is a sound answer; base-year billed cost was \$10.075 per case.
   - The work **agrees**
4. Plant-to-DC assignment in the recommended design: Bellingham serves Auburn, Tracy, Rialto and Salt Lake City, plus 650 pallets a year through Aurora. La Crosse serves Lancaster, Joliet, Carlisle, McDonough and most of Aurora. La Crosse is full at 720,000 cases; Bellingham makes 792,000. Albuquerque's 350 pallets go by the Aurora cross-dock. They can come from either plant, as any split of the 650 Bellingham pallets between Aurora and Albuquerque gives the same cost and footprint.
   - The work **agrees**
5. Modes in the recommended design: intermodal Bellingham to Tracy, Rialto and Aurora, and La Crosse to McDonough and Lancaster (about 1,900 to 2,100 of 2,100 pallets). Truckload to Auburn, Joliet, Carlisle, La Crosse to Aurora, and Salt Lake City (26 part loads a year of about 17 pallets). The changes from the cheapest design are McDonough, Tracy and Lancaster moving from truckload to intermodal.
   - The work **agrees**
6. Inbound in the recommended design: Great Falls supplies Bellingham with about 2,416 tons of oats, 1,920 by hopper car (20-car siding limit) and about 496 by bulk truck. Grand Forks supplies La Crosse with 2,196 tons by bulk truck. Syrup and fruit/nut/seed blend go by truckload to Bellingham and intermodal to La Crosse.
   - The work **agrees**
7. Meeting the 30% costs about \$36,000 to \$38,000 a year, or 2.4 to 2.5 cents a case, over the cheapest design. It saves about 152 to 157 t CO2e, roughly \$240 per tonne.
   - The work **agrees**
8. Lowest-footprint design that can be run is about 0.912 kg per case, 36.5% below base, at about \$15.242 million (\$10.081 per case), about \$130,000 more than the cheapest. It moves all Aurora volume to Bellingham intermodal, Carlisle to intermodal, Salt Lake City to LTL and Grand Forks oats to hopper car.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
