# Plan holiday stock after forecast changes

[All jobs](../../../README.md) › [Management](../../README.md) › [Supply Chain Managers](../README.md) › everyday assignment for O\*NET task 20946

> **O\*NET task:** Monitor forecasts and quotas to identify changes and predict effects on supply chain activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare two forecasts for 32 wine and spirits items, then work out the effect on stock, orders, supplier goals and warehouse space through January. |
|:---|:---|
| Employer (invented) | Eastern Branch Wine & Spirits, Washington, DC |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: 20 minutes, 20 minutes, 32 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **EASTERN BRANCH WINE & SPIRITS**  
> **MEMORANDUM**
>
> **TO:** Kevin Little, Supply Chain Manager, District House  
> **FROM:** Angela Fields, Vice President, Supply Chain  
> **DATE:** September 21, 2026  
> **RE:** September forecast and supply review, District House priority items
>
> Sales Planning released forecast version 09 on Friday. Several of the changes are large, and since then two suppliers have revised their fourth-quarter allocations and a Verdane container has been delayed. These will affect our stock and orders through the holidays.
>
> Please prepare the District House review workbook for the September cycle, in accordance with SC-204. It should cover all 32 priority items through the end of January and show:
>
> - what has changed between versions 08 and 09;
> - the effect on stock, month by month;
> - the order changes and new orders you recommend for release on Friday, September 25;
> - where we will be short, and by how much;
> - the effect on the supplier depletion goals, warehouse space and inventory value.
>
> Dennis Friedman will chair the supply review on Thursday, September 24. He will work from the Summary sheet, so it should set out the decisions he is being asked to approve. Jamal Vega will release orders directly from the Order actions sheet. Please include the reply each of the two suppliers is waiting for among the actions.
>
> Submit one Excel workbook (.xlsx) to me by 3:00 p.m. on Wednesday, September 23.
>
> The following are attached:
>
> - Forecast versions 08 and 09, with Sales Planning's notes
> - Item parameters, supplier lead times and limits
> - Stock status and open orders as of September 18
> - 2026 supplier depletion goals
> - Allocation letters from Calloway Ridge and Agave Norte
> - Verdane's shipment notice, received this morning
> - Procedure SC-204
>
> Angela Fields

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Agave\_Norte\_allocation\_letter\_2026-09-16.pdf](inputs/Agave_Norte_allocation_letter_2026-09-16.pdf) · PDF, 3 KB
- [Calloway\_Ridge\_allocation\_letter\_2026-09-17.pdf](inputs/Calloway_Ridge_allocation_letter_2026-09-17.pdf) · PDF, 3 KB
- [District\_forecast\_v09\_with\_v08.xlsx](inputs/District_forecast_v09_with_v08.xlsx) · Excel workbook, 16 KB
- [District\_item\_parameters.xlsx](inputs/District_item_parameters.xlsx) · Excel workbook, 10 KB
- [District\_stock\_and\_open\_orders\_2026-09-18.xlsx](inputs/District_stock_and_open_orders_2026-09-18.xlsx) · Excel workbook, 14 KB
- [SC-204\_Monthly\_Forecast\_and\_Supply\_Review.docx](inputs/SC-204_Monthly_Forecast_and_Supply_Review.docx) · Word document, 39 KB
- [Supplier\_depletion\_goals\_CY2026.xlsx](inputs/Supplier_depletion_goals_CY2026.xlsx) · Excel workbook, 7 KB
- [Verdane\_shipment\_delay\_2026-09-21.eml](inputs/Verdane_shipment_delay_2026-09-21.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [District\_House\_Supply\_Review\_2026-09.xlsx](output/District_House_Supply_Review_2026-09.xlsx) · Excel workbook, 136 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Angela,
>
> The District House review workbook for September is ready. It covers all 32 priority items through January, in the SC-204 layout. I added one sheet of assumptions and checks and three data sheets behind the required six.
>
> **Shortages:** we meet forecast demand except for 510 cases.
>
> | Item | Month | Cases short | Cause |
> |---|---|---|---|
> | Calloway Small Batch 750 ml | December | 385 | Allocation cut |
> | Calloway Single Barrel | December | 84 | Allocation cut |
> | Calloway Single Barrel | January | 13 | January allocation |
> | Verdane Cognac | October | 28 | Late container |
>
> **Decisions for Dennis on Thursday**
> 1. **Open orders:** change eight lines, which takes \$165,740 off open orders.
> 2. **New orders:** place 10 order lines worth \$430,537. None can wait for the October release.
> 3. **Agave Norte (reply due September 28):** take 650 of the 750 extra cases of Blanco 1 L. This commits us to a further 350-case order in October, worth \$96,600.
> 4. **Calloway Ridge (reply due September 30):** send revised orders that fit the new allocation. Both supplier replies are drafted on the Order actions sheet.
> 5. **Space and value:** allow us to exceed the November 30 limits by 25 pallets and \$126,077. The alternative is to move 25 pallets to December, which would leave our main vodka sizes at 15 to 16 days' cover.
> 6. **Sales:** ask Sales to place the short cases with accounts and say whether it will push for the supplier goals just out of reach.
>
> **What you should know beforehand**
> - **Incentives:** the expected total falls from \$157,000 to \$90,000. Northlight, Colina Alta and Verdane Champagne drop below goal, and Belloro Sparkling moves above.
> - **Calloway goal:** the forecast would have met it, but the allocation cut leaves us 64 nine-liter cases short of a \$34,000 incentive. Selling 55 more cases of the 1.75 L from stock would close the gap.
> - **October value:** the Verdane container arrives October 30, but SC-204 counts it in November. Stock physically in the building will be about \$277,000 over the October value limit, so Finance should be told now.
> - **Early January:** both reduced Calloway items will be out from late December until about January 8. SC-204 works by month, so about 95 cases of early-January Small Batch demand are not in the 510.
>
> I had no overflow storage cost, so the space recommendation does not include one.
>
> To test a change on Thursday, set any order action to N and the figures recalculate. The written explanations do not.
>
> The workbook is `output/District_House_Supply_Review_2026-09.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Orders, supplier replies and decisions are ready to use. The 510-case shortage follows the company's monthly method. The Summary shows bourbon out until January 8, and the extra early-January loss is noted for November's review.
- **Nothing** (the middle answer). Orders, dates, supplier limits and decisions hold together and can be released. The 510-case shortage follows the company's monthly method; the Summary shows bourbon out until January 8, and the order date can still be moved in November.
- **15 minutes**. The orders, stock figures and limits are sound and ready to act on. But the page the chair decides from understates the bourbon shortage, and a supplier letter names an order date that would cause avoidable lost sales.
  - Tell the chair on the Summary that about 95 more bourbon cases will probably be lost in early January, beyond the 510 shown, unless January's order goes in earlier. (10 minutes)
  - Take the fixed December 18 order date out of the Calloway letter, so the January bourbon can be ordered in November and arrive in the first days of January. (5 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. State on the Summary that about 95 more bourbon cases will be lost in early January, beyond the 510, and reword the Calloway letter so it doesn't commit to ordering December 18.
- **20 minutes** (counts). Add the roughly 95 bourbon cases lost in early January to the Summary's shortage statements and Sales request, and reword the Calloway letter to leave the January order date open.
- **25 minutes**. Add the roughly 95 bourbon cases lost in early January to the Summary's headline and shortage table, and have the Calloway letter request first-days-of-January delivery, ordered November 20, not December 18.

**Confirmed mistakes**

Mistakes that matter:

1. The Summary says only 510 cases of demand go unmet. A note deep in the plan admits about 95 more bourbon cases will be lost in early January. The Summary should say so, and the Calloway letter should not fix the later December 18 order date. *(missing)*

The verdict: A thorough, accurate review: the order changes, new orders, supplier replies, goals, space and value figures all check out, and the workbook recalculates. Its one real fault is that the Summary leaves out about 95 bourbon cases expected to be lost in early January.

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
| What it does best | It turns the whole review into a live plan with release-ready order lines, two ready-to-send supplier letters and a one-page list of decisions. | Every order change and new order is dated, pallet-checked and ready to release, with supplier replies drafted and a one-page list of decisions. | Order changes, new orders and both supplier replies are ready to release, follow the procedure, and tie back to a live month-by-month plan. |
| What holds it back | The Summary leaves out about 95 bourbon cases likely lost in early January, and the Calloway letter commits to the later December 18 order date. | The Summary leaves out about 95 bourbon cases likely lost in early January, and the Calloway letter commits to the late December 18 order. | The Summary gives 510 unmet cases but omits about 95 more bourbon cases likely lost in early January before the next delivery. |
| Why this grade | It follows the company procedure closely, covers every item, and gives the chair and the order clerk what they need. The understated January shortage is disclosed deeper in the file and can still be fixed in November. | It follows the company procedure closely, gets the difficult allocation, delay and lead-time calculations right, and can be acted on directly. The understated January bourbon loss needs one added line and a small letter edit. | The chair can decide from one page and purchasing can release orders directly. Allocations, delays, goals and space limits are handled correctly. The understated January bourbon loss is a real but small gap, disclosed deeper in the workbook. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The orders, shortages, supplier replies and goals are sound and ready to act on. But the chair decides from the Summary page, which understates how far November stock will exceed the limits and oversells the fallback.
  - Correct the November space request on the Summary: the building will be 33 pallets and \$234,293 over, and the fallback still exceeds both limits, by 8 pallets and about \$38,000. (20 minutes)
- **20 minutes** (counts). The orders, shortages and supplier replies are sound and ready to release. But the chairman decides from the Summary, which understates November's overrun and offers a fallback that would not actually fit the warehouse or value limits.
  - Correct the November request on the Summary, options table and cover message: really 33 pallets and \$234,293 over once the November 24 delivery arrives, and the fallback still breaks both limits. (20 minutes)
- **32 minutes**. The orders, shortages, supplier replies and goals are sound and ready to use. But the chairman would approve too small an overrun for November, and the fallback he is offered does not do what it says.
  - Correct the Summary's November request, and the covering message, to the true overrun once the November 24 delivery arrives: 33 pallets and \$234,293, not 25 and \$126,077. (12 minutes)
  - Rework the fallback option, which would still leave 298 pallets and about \$38,000 too much stock, or say plainly on both sheets that it does not meet the limits. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Summary asks approval to exceed November limits by 25 pallets and \$126,077, and says the fallback meets both limits. With a November 24 delivery, the building will really be 33 pallets and \$234,293 over, and the fallback still breaks both limits. *(missing)*

The verdict: The forecast changes, shortages, order actions, supplier replies and goal results are all correct and ready to use. The one real fault is that the chair's page understates how far over its space and value limits the warehouse will actually be at the end of November.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Applies the company procedure correctly across all 32 items and turns it into dated, releasable orders, supplier replies and clear decisions for the chair. | Every order change and new order is dated, pallet-checked, justified and ready to release, with both supplier replies drafted and live formulas behind them. | Order changes, new orders and both supplier replies are ready to release, with dates, pallets, allocations and reasons worked out line by line. |
| What holds it back | The Summary understates how far November stock will physically exceed the limits; the larger figures appear only on the Space and value sheet. | The Summary understates the real November overage, giving 25 pallets instead of 33, and wrongly presents the fallback as meeting both limits. | The Summary asks approval for a November overage of 25 pallets and \$126,077, when the building will really be 33 pallets and \$234,293 over. |
| Why this grade | The orders, shortages, supplier goals and replies are sound and ready to use. The November overage follows the company's counting rule but understates the physical total on the front page, which one added sentence would fix. | It follows the company procedure closely, and its orders, shortages and supplier replies can be used as they stand. The November space figure is understated on the Summary, but the true pallet figures appear on a later sheet. | It follows the company procedure closely, catches the supplier cuts and deadlines, and gives usable orders and decisions. The understated November overage matters, but the procedure's figure is right and the true one appears on a later sheet. |

<details>
<summary>1 report that did not hold when checked</summary>

- The note says two more days without Verdane Cognac would put its \$6,000 incentive at risk. Two more days would still leave the goal met; it takes about two and a half days, so a third day, to lose it.
  - Dropped: Two more days leaves about 1,502 against 1,500. The note says "at risk", not lost, which is a fair description of so thin a margin.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the plan for all 32 items from inputs/ in code: month-end stock, days on hand, shortages (510 cases), pallets and inventory value match the workbook in every month, both as orders stand and with actions.
- Recomputed the v08 to v09 comparison: the same 9 reportable items, totals 53,057 to 54,204 (+1,147). All correct.
- Checked actions C1 to C9 and N1 to N10 against SC-204: pallet multiples, last change dates, earliest due dates, lead times, 20th-of-month rule and next-release test. All pass.
- Checked the planned later receipts and their release months against target cover and allocations. My independent sizing gave the same quantities.
- Checked the Calloway cut (2,100 and 525 cases, latest delivery first) and the Agave Norte claim (1,600 less 950 = 650). Both correct, and the two reply letters agree with them.
- Checked the supplier goals in 9-liter cases: incentives of \$157,000, \$124,000 and \$90,000, and the 64-case Calloway gap closed by 55 cases of 1.75 L. Correct.
- Recalculated the workbook in LibreOffice with no edits: no differences. Set each of the 19 Include cells to N in turn: figures and checks recalculate as claimed.
- Viewed the Summary, part of the Forecast changes and Supply plan sheets, and the Order actions, Supplier goals and Space and value sheets as page images: readable, and the Summary prints on one page.
- Compared the Summary and message statements on space and value with the Space and value sheet: the end-November physical position is left out (reported below).

Inspector 2:

- Rebuilt the SC-204 projection for all 32 items from inputs/ in code: month-end stock, days on hand, unmet demand and the 510-case shortage (385, 84, 13, 28) all match
- Forecast changes v08 to v09: all totals and percentages, the nine reportable items and the reasons given match the inputs
- Order actions C1 to C9 and N1 to N10: full pallets, last-change dates, earliest dates, lead times, 20th-of-month cut-off, quantities to target and values (-\$165,740 and \$430,537) all hold
- Planned later orders: release dates, arrival months and quantities hold; Calloway and Agave Norte allocations are not exceeded, and the 650-case Blanco 1 L claim is correct
- Supplier goals on v08, v09 and with the plan, and the incentive totals (\$157,000, \$124,000, \$90,000), all match
- Space and value on the SC-204 basis (315 pallets and \$2,726,077 in November) match; fallback option B was recomputed line by line
- Physical in-the-building figures: October matches; November is over both limits and is missing from the Summary and the message
- Set Include cells to N and recalculated in LibreOffice: stock, shortages, goals, space and checks update with no formula errors
- Supplier replies checked against both letters and the open orders: PO lines, quantities, dates, names and deadlines are correct
- Looked at the rendered Summary, Forecast changes, Order actions, supply-gap and Space pages: the Summary fits one page and nothing checked is cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nine items meet the reporting rule (10% and 100 cases, October-January total, v08 to v09): Northlight Vodka 1.75L 3,235 to 2,390 (-26.1%); Calloway Small Batch 750ml 2,990 to 3,365 (+12.5%); Tresviento Blanco 1L 1,422 to 1,952 (+37.3%); Strand Gin 1L 1,503 to 1,298 (-13.6%); Glen Averin 12yr 1,120 to 1,280 (+14.3%); Verdane Brut NV 2,575 to 2,135 (-17.1%); Belloro Prosecco 750ml 4,835 to 5,910 (+22.2%); Colina Alta Cabernet 3,080 to 2,630 (-14.6%); Belloro Zero, new, 630 cases.
   - The work **agrees**
2. Cases lost under the plan: Small Batch 750ml 385 in December; Single Barrel 84 in December and 13 in January (both from the Calloway Ridge allocation cut); Verdane Cognac 28 in October (delayed container). The other four items on PO EB-26-41655 fall below minimum days in October but do not run out: Brut NV 210 cases, Brut Rose 46, Provence Rose 51, Sancerre 80. The October 30 due date makes the goods available in November.
   - The work **agrees**
3. Changes to open orders on September 25: cut PO EB-26-41722 by 315 Small Batch 750ml and 210 Single Barrel, and EB-26-41721 by 105 Single Barrel, to fit allocations of 2,100 and 525; bring forward 250 Blanco 1L from EB-26-41889 to October and all 720 Prosecco on EB-26-41892 to November 17; defer 600 Vodka 1.75L from EB-26-41938 (480 to December, 120 to January) and 560 Cabernet from EB-26-41940 to December; cancel 336 Brut NV on EB-26-41876.
   - The work **agrees**
4. New orders that cannot wait for the October 23 release (cases): Blanco 1L 350 for November; for December, Strand Gin 750ml 168, Glen Averin 288, Highmoor Scotch 1.75L 120, Prosecco 750ml 780, Belloro Zero 300; for January, Brut Rose 168, Cognac 270, Provence Rose 112, Sancerre 112. Each follows from lead time, target days and full pallets. All other new orders are planned receipts for later release.
   - The work **agrees**
5. Supplier replies: Calloway Ridge by September 30 with orders cut to 2,100 Small Batch 750ml and 525 Single Barrel. Agave Norte by September 28, claiming 650 of the 750 extra cases of Blanco 1L, because planned October-December receipts are 1,600 (650 + 600 + 350) against the current allocation of 950.
   - The work **agrees**
6. Supplier goals: three fall below 100% on v09: Northlight Vodka 101.4% to 99.2% (233 9L cases short, \$41,500), Verdane Champagne 101.5% to 95.8% (151 short, \$14,500), Colina Alta 100.7% to 99.4% (145 short, \$29,000), \$85,000 in all. Belloro Sparkling rises from 95.8% to 106.6% (\$18,000). Calloway Ridge shows 102.0% on forecast but 99.2% on available supply, about 64 short (\$34,000). Highmoor Scotch stays below at 98.7%.
   - The work **agrees**
7. Month-end pallets with the recommended actions, September to January: 201, 236, 315, 160, 179. November exceeds the 290 limit by 25 positions; on open orders as they stand it is 317. Other months are within limits.
   - The work **agrees**
8. Month-end inventory value with the recommended actions, September to January: about \$1.62M, \$1.85M, \$2.73M, \$1.27M, \$1.39M. November exceeds the \$2.60M limit by about \$126,000. Verdane Brut NV also stays above maximum days at the end of December (677 cases, about 80 days against 65) because the November line can no longer be changed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
