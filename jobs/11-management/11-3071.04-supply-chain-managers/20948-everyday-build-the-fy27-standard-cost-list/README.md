# Build the FY27 standard cost list

[All jobs](../../../README.md) › [Management](../../README.md) › [Supply Chain Managers](../README.md) › everyday assignment for O\*NET task 20948

> **O\*NET task:** Forecast material costs or develop standard cost lists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set next year's standard costs for a small outdoor-lighting maker's parts, subassemblies and fixtures, and prepare the workbook and upload file its accountant needs. |
|:---|:---|
| Employer (invented) | Kendrick Peak Lighting, LLC, Flagstaff, AZ |
| To hand over | Excel workbook and CSV upload file |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana McDonald, CPA, McDonald Accounting & Advisory  
> **To:** Yolanda Lawson, Supply Chain Manager, Kendrick Peak Lighting  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** FY27 standard costs
>
> Hi Yolanda,
>
> I hope the spring rush is treating you all kindly. I drove past the new bollards downtown last week and they look wonderful.
>
> It's that time again: could you put together the FY27 standard cost list, effective July 1? I'd love to have it by Friday, May 22, so I can load it and close June without a scramble.
>
> Two files, please:
>
> 1. An Excel workbook with the new standard for every active item. For purchased parts and powder coat, show how you got from the supplier's price to the landed cost. For subassemblies and fixtures, show material, outside processing, labor and overhead. Please put FY26 beside FY27 with the percent change, and add a short reason for anything that moves more than 10%. I also need the change in value of the April 30 stock, by item and in total, so I can let Albert know what to expect.
>
> 2. The upload file as a .csv, in the same layout as last year's.
>
> Emma has been a great help and everything should be in the folder:
>
> - our cost policy, with the FY27 labor and overhead rates
> - the item master with April 30 counts
> - the bill of material and routing export
> - Albert's FY27 build plan
> - FY26 receipts through April, with freight
> - this spring's supplier quotes, with Graciela's duty letter
> - the Coconino Bolt price file
> - last year's upload
>
> Ponderosa Print & Label didn't send a quote this year, so please use the policy's rule for their four items.
>
> The 10KV surge protector, the black bollard and its powder coat are new, so they will have no FY26 figure. "New" is fine in that column.
>
> Thank you so much. You always make this part of my year easy.
>
> Warmly,  
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bom\_and\_routing\_export.xlsx](inputs/bom_and_routing_export.xlsx) · Excel workbook, 18 KB
- [coconino\_bolt\_price\_file\_2026-05.xlsx](inputs/coconino_bolt_price_file_2026-05.xlsx) · Excel workbook, 7 KB
- [fy27\_build\_plan.xlsx](inputs/fy27_build_plan.xlsx) · Excel workbook, 6 KB
- [item\_master\_2026-04-30.xlsx](inputs/item_master_2026-04-30.xlsx) · Excel workbook, 14 KB
- [po\_receipts\_fy26\_ytd.csv](inputs/po_receipts_fy26_ytd.csv) · CSV table, 18 KB
- [standard\_cost\_policy\_and\_fy27\_rates.docx](inputs/standard_cost_policy_and_fy27_rates.docx) · Word document, 37 KB
- [std\_cost\_upload\_fy26.csv](inputs/std_cost_upload_fy26.csv) · CSV table, 6 KB
- [supplier\_quotes\_spring\_2026.pdf](inputs/supplier_quotes_spring_2026.pdf) · PDF, 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FY27\_standard\_costs.xlsx](output/FY27_standard_costs.xlsx) · Excel workbook, 107 KB
- [std\_cost\_upload\_fy27.csv](output/std_cost_upload_fy27.csv) · CSV table, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Diana,
>
> The FY27 standard cost workbook and the upload file are ready. All 93 active items have a new standard.
>
> **For Albert:** the April 30 stock goes up by **\$5,868.49**, from \$89,487.61 to \$95,356.10 (6.6%).
>
> | | Change in value |
> |---|---|
> | Purchased parts | \$2,757.64 |
> | Subassemblies | \$504.74 |
> | Fixtures | \$2,606.11 |
>
> The real entry will use June 30 counts, so it will differ. About \$508 of the increase is the new 10KV surge protector's cost landing on trays and fixtures already built with the 6KV one. The policy revalues them that way.
>
> **What moved:** existing fixtures rise between 5.9% and 7.9%. Fourteen items moved more than 10%, all upward, and each has a reason in the list. The main causes are metal and wire prices, the higher duty on drivers, a new glass source at Larkspur, and the 10KV protector.
>
> **Choices to know about**
> - **28W LED module (LED-2228):** the supplier's minimum is now 200, double our usual order, so I priced it at 200 as the policy says. That is more than the 182 we need for the year.
> - **Aluminum tube:** the quote is only good for 30 days, so I held its price flat for the year, per the policy.
> - **Castings and brass:** their prices change during the year, so each has one price weighted by Albert's build plan.
> - **Items left off:** four inactive items and the 6KV protector (SPD-06) are off the list and the upload. They keep their current standards, but all five were in last year's file. Please make sure the load doesn't blank them.
>
> As a check, I ran the same method on FY26 costs and rates. It matched all 20 current subassembly and fixture standards to the cent.
>
> **One question for you:** can you load the 10KV protector's standard (\$4.1349) before July 1? We have none on hand, and at the FY26 build rate our 640 6KV units last about seven weeks from April 30. The supplier has stopped taking 6KV orders, so the first 10KV units will probably arrive in June, when the part has no standard. If we need them in trays before July 1, the bill of material would have to switch early too. Any 6KV units left after June 30 have no use on the new bills. All 640 are worth \$1,988 today.
>
> Files are in output/:
> - FY27_standard_costs.xlsx
> - std_cost_upload_fy27.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every active item is priced by the company's cost policy. Checks against supplier quotes, freight records and stock counts agree. The upload file matches the workbook and last year's layout, so both can be used as delivered.
- **Nothing** (counts). I recalculated all 93 costs from the quotes, policy and parts lists, and every one matched, as did the \$5,868 stock change. The upload file follows last year's layout, and all large moves have reasons.
- **Nothing**. Costs rebuilt from the source files match, and so does the stock value change. The upload follows last year's layout, every item over 10% has a reason, and the judgment calls are stated. It can be loaded as is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The cost list and upload file are complete, follow the company's cost policy, and match an independent recalculation of all 93 items. The stock revaluation, about \$5,868, and the reasons for large changes also hold up. No mistakes were found, and it is ready to load.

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
| What it does best | Every price break, unit conversion, duty, freight and quarterly weighting follows the policy, and the costs roll up exactly through to a ready-to-load upload file. | Every standard traces by live formula from supplier quote to landed cost to fixture, with unit conversions, price breaks and mid-year price changes handled correctly. | Every policy rule is applied correctly, from weighted prices to freight without air shipments, and every figure traces by formula to its source. |
| What holds it back | The 640 phase-out surge protectors still in stock, about \$2,000, have no FY27 use in the parts lists, and the summary never warns about that. | The total stock change is not explained by cause, such as duty, metals or labor rates, which Albert would probably ask about. | It says little about leftover stock of the 6KV protector, 640 pieces that the new bills of material no longer use. |
| Why this grade | All 93 items are costed correctly with live formulas and clear reasons. Stock impact is shown by item and in total, and the upload matches last year's layout. Most professionals would slip on at least one pricing trap. | Both files are ready to load, follow the cost policy closely and avoid the traps in the quotes. Reasons are specific, judgment calls are disclosed, and the method was proved against last year's figures. Most professionals would slip somewhere. | My recalculation of all 21 assemblies, freight rates and the \$5,868 stock change matched. The upload file follows last year's layout, reasons are specific, and judgment calls are stated up front. Most professionals would slip somewhere here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating the costs, freight rates and stock change from the source files gave the same figures. The upload matches last year's layout, every large move has a reason, and the judgment calls are clearly explained.
- **Nothing** (counts). Every active item has a new cost that follows the company's policy. Rebuilding the product costs, freight rates and stock change gave the same figures, and the upload file matches last year's layout.
- **Nothing**. Recalculating the assembled items matched every figure, the upload file agrees with the workbook and last year's layout, and all large moves have reasons. The costs can be loaded and the stock change passed on.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 93 new standard costs follow the company's cost policy and match the supplier quotes. The upload file agrees with the workbook, and the \$5,868 stock increase holds up. The reasons and warnings are accurate, and nothing was found wrong.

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
| What it does best | Every standard traces by live formula from supplier quote to landed cost to fixture, and the method reproduces last year's standards to the cent. | Every cost traces by live formula from supplier price to finished fixture, and the method was proven by reproducing last year's standards to the cent. | Every standard traces by live formula from supplier quote to landed cost to fixture, and the method reproduces last year's assembly standards to the cent. |
| What holds it back | The surge protector changeover question is dense, and the landed-cost tab is wide and tiny when printed. | The surge protector changeover question is packed into one dense paragraph, and the detail tabs print very small. | The detail tabs are dense and print very small, and the message packs in many side points for a busy accountant. |
| Why this grade | All 93 costs follow the company's policy, including the awkward cases, and my recalculation of the assembled items and stock change agreed. It is ready to load, and it warns about a real June parts problem most people would miss. | All 93 items are costed by the policy's rules, with the traps in units, freight, duty and mid-year prices handled correctly. The upload matches last year's layout, and it flags a real June changeover problem most people would miss. | It handles the awkward points correctly: unit conversions, price breaks, mid-year price changes, expedited freight and new duty rates. The upload matches last year's layout, and it warns about a surge protector timing problem most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built all 93 active standards independently from the policy, quotes, duty letter, receipts, item master, BOM, routing and build plan: every element and total in the upload matches to the last decimal.
- Freight percentages by supplier, expedited POs left out: all 12 match, as do the 'if left in' figures of 8.9% for Lumenport and 8.3% for Larkspur.
- Price breaks with unit conversions (feet, pounds, hundreds, bundles, boxes, rolls, kits), the LED-2228 minimum of 200 and the powder coat lot charges: all correct.
- Weighted casting prices and brass rod adjustment by quarterly build-plan units: match.
- Ponderosa items at last receipt price plus 3.0%: correct receipts used, and all four results match.
- BOM in effect July 1 uses SPD-10 and drops SPD-06. All 223 effective lines are present and the subassembly and fixture SUM ranges line up with their parents.
- FY26 back-test: reproduced all 20 existing subassembly and fixture standards in every element, as the work claims.
- April 30 revaluation by item: total change \$5,868.49 (\$2,757.64 parts, \$504.74 subassemblies, \$2,606.11 fixtures), matching the workbook and message. On-hand counts match the item master.
- Items moving more than 10%: 14, all upward. Each has a reason, and the prices, rates and cost splits I checked in the reasons agree with the sources.
- Message claims checked and correct: about \$508 for the 10KV effect, 182 LED-2228 needed, about seven weeks of 6KV stock, \$1,988 of 6KV stock value, and the 5.9% to 7.9% fixture range.
- Upload layout: same columns, item order, decimals, date format and line endings as FY26. Only the five inactive or phase-out items are dropped and the three new items added.
- Recalculated the workbook in LibreOffice: no differences from stored values and no error cells. The page images I viewed (1 to 6) are legible.

Inspector 2:

- Rebuilt all 93 active standards independently from the quotes, policy, receipts, BOM, routing and build plan: every element and total matches the upload file and the Standards tab
- Price breaks and unit conversions (wire in feet, tube in pounds, cartons and fasteners in pieces, LED-2228 minimum of 200): all correct
- Freight percentages by supplier with the two expedited POs left out: all 12 match (e.g. Lumenport 7.4%, Larkspur 7.2%); the 8.9% and 8.3% with them in are also right
- Duty at 15.0%, 17.5% and 17.7% on price before freight: applied correctly
- Castings and brass weighted by build-plan quarter: match (e.g. CST-WS-BP 3.9221, BRS-PL-HD 17.6102)
- Ponderosa's four items at last receipt price plus 3.0%: correct receipts and results
- Powder coat tier price plus \$48 lot charge over the standard order quantity: all 10 correct
- BOM in effect July 1 uses SPD-10 rather than SPD-06; scrap, labor hours, overhead and rounding by level are correct
- April 30 stock revaluation: \$89,487.61 to \$95,356.10, up \$5,868.49; the splits by type foot and tie
- Claim that the method reproduces all 20 FY26 subassembly and fixture standards: rerun, matches to the cent in every element
- Items over 10%: 14, all upward, each with a reason; the figures quoted in the reasons agree with the sources
- Message figures checked: \$508 for 10KV on 494 built units, 182 LEDs needed, about 7 weeks of 6KV stock, \$1,988 value, fixtures up 5.9% to 7.9%: all hold
- CSV layout against last year's: same header, decimals, date format and line endings; inactive and phase-out items left off; effective date 07/01/2026
- Workbook recalculated in LibreOffice: no errors or changed values; ranges point to the right rows; the Receipts tab matches the source on all 193 lines
- Seven page images viewed (Summary, Standards, Purchased & powder, Subs & fixtures, Stock value): legible, nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope is 93 active items: 61 purchased, 11 outside processing, 9 subassemblies, 12 fixtures. The upload has 93 rows dated 07/01/2026. Left off: phase-out SPD-06 and inactive LED-3005, CST-PL-HD1, DRV-MAG60, KP-PL12-BZ.
   - The work **agrees**
2. Inbound freight rates from FY26 receipts, expedited POs excluded: Sierra Ancha 6.3%, Lumenport 7.4%, Everpeak 6.1%, Agua Fria 2.6%, Larkspur 7.2%, Superstition 4.7%, Tanque Verde 8.4%, Painted Mesa 9.3%, Salt River 5.2%; Rim Country, Coconino, Ponderosa and Oak Creek 0%. (With expedites left in, Lumenport would be 8.9% and Larkspur 8.3%.)
   - The work **agrees**
3. Parts with scheduled price changes, weighted by quarterly build-plan need: CST-WS06 12.2108, CST-WS09 18.5252, CST-WS-BP 4.1692, CST-PL-HD 4.7654, CST-BL-HD 22.4790, CST-BL-BS 10.2580, CST-AR-HS 44.1600; BRS-PL-HD 17.6102 and BRS-STEM18 13.0861 (weighted rod cost \$4.4964/lb against the \$3.60 base).
   - The work **agrees**
4. Other landed costs: LED-2209 5.5202, DRV-UN09 8.7509, SPD-10 4.1349 (duty and freight both on FOB price); LED-2228 15.8508 at the supplier's 200-piece minimum; ALT-6063-40 7.0783/ft and ALT-6063-05 0.8906/ft (\$/lb times lb/ft, break by order pounds); CBL-LV16 0.2709/ft; POT-2K 0.0360/g; LBL-RTG 0.1761 (last receipt plus 3%); OP-BL-BK 13.00 and OP-WS06-BZ 3.44 with the \$48 lot charge spread.
   - The work **agrees**
5. Subassembly standards: SA-LE05 18.28, SA-LE09 12.87, SA-LE14 16.47, SA-LE28 32.38, SA-DR09 20.85, SA-DR14 22.89, SA-DR28 32.21, SA-HKW 3.34, SA-HKP 9.79. Driver trays use SPD-10, the BOM line in effect July 1, not SPD-06.
   - The work **agrees**
6. Fixture standards (FY26 to FY27; a cent or two of rounding is fine): PL18-BR 60.95 to 65.79, PL18-BZ 42.38 to 45.12, PL24-BZ 43.06 to 45.88, WS06 both colors 72.02 to 77.10, WS09 both colors 89.14 to 95.57, BL36-BZ 161.86 to 173.56, BL36-BK new at 174.36, GN12-BK 94.08 to 100.41, GN12-GY 94.68 to 100.89, AR28-BZ 168.85 to 178.89. Example split, WS06-BZ: material 48.27, outside 3.44, labor 14.84, overhead 10.55.
   - The work **agrees**
7. Fourteen items move more than 10%, all upward: LNS-GN12 19.6%, ALT-6063-05 19.2%, POT-2K 18.4%, CBL-LV16 16.5%, WIR-18GN 13.4%, BLT-AB38 12.3%, SA-DR14 11.4%, BRS-STEM18 11.4%, SA-DR09 11.1%, OP-STM-BZ 10.9%, WIR-18BK and WIR-18WH 10.9%, BRS-PL-HD 10.8%, DRV-12L5 10.3%. No fixture does. Reasons follow from the quotes, e.g. new glass source, brass rod cost, copper, driver price plus higher duty, 10KV surge part in the driver trays.
   - The work **agrees**
8. April 30 stock of active items rises from \$86,071.01 to \$91,939.51, up \$5,868.50 (6.8%): purchased \$2,757.65, subassemblies \$504.74, fixtures \$2,606.11. Outside processing is not stocked; phase-out and inactive stock does not change.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
