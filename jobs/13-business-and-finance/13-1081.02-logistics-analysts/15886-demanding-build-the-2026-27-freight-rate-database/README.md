# Build the 2026-27 freight rate database

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 15886

> **O\*NET task:** Develop or maintain freight rate databases for use by supply chain departments to determine the most economical modes of transportation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn five new carrier agreements into an Excel rate database and quote sheet, then name default carriers and a freight budget in a short memo. |
|:---|:---|
| Employer (invented) | Brunot Refractory Supply, Inc., Neville Island, Pittsburgh, PA |
| To hand over | Excel workbook (rate tables, quote sheet, last year's shipments re-priced) and a Word memo of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 34) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#freight-rates** · Tuesday, July 21, 2026
>
> **Rosa Guerrero** 8:42 AM  
> Morning. All five carriers have signed for the new year and everything starts August 1. I need our freight rate database built before then. The old rate sheet is retired, so start fresh. Agreements, tariff files, item master, diesel log and last year's shipments are in the folder.
>
> **Rosa Guerrero** 8:44 AM  
> Two files back to me please, by end of day Thursday:
> 1. An Excel workbook with all the rates in it, plus a quote sheet.
> 2. A Word memo, two pages at most, addressed to me. Priya and Adaeze will read it too.
>
> **Lucas Oliver** 8:51 AM  
> For the quote sheet, customer service needs to pick a ship-to and enter up to four SKUs with quantities. It should show what each carrier would cost, with the cheapest one marked. If a carrier can't take the shipment, say so. No macros, they get blocked on our PCs.
>
> **Rosa Guerrero** 8:55 AM  
> It has to keep working when diesel changes or a carrier sends new rates. Lucas will type in the new index on Mondays. When rates change I want the old ones still in there with their dates.
>
> **Rosa Guerrero** 8:57 AM  
> Use yesterday's diesel index, \$3.742, for all the numbers you send back.
>
> **Lucas Oliver** 9:03 AM  
> Can the memo have a cheat sheet for the phones? Cleveland, Detroit, Buffalo, Reading, Chicago, Louisville, Newark and Worcester, regular dock delivery. For each one:
> - full pallets of BC-3000: at how many pallets do we switch to a truckload
> - full pallets of FB8-1: same question
> - loose cartons of FB8-1: the most we should send by parcel
>
> **Adaeze Butler** 9:10 AM  
> I need to know which carrier is the default for each ship-to, and how much business each carrier ends up with from August through July. I'm the one who has to tell them.
>
> **Priya Richards** 9:16 AM  
> And I need one number for the budget: what we will pay for outbound freight over those 12 months if everyone follows your defaults. Last year's shipments are the best guide to volume we have. Please keep diesel flat at \$3.742 for this.
>
> **Rosa Guerrero** 9:18 AM  
> Put a tab in the workbook with last year's shipments priced at the new rates so Priya can see where her number comes from. If you had to assume something, put it in the memo.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AWF\_100-K\_rules\_tariff.pdf](inputs/AWF_100-K_rules_tariff.pdf) · PDF, 8 KB
- [AWF\_pricing\_agreement\_0388.pdf](inputs/AWF_pricing_agreement_0388.pdf) · PDF, 5 KB
- [Gateway\_truckload\_lanes.xlsx](inputs/Gateway_truckload_lanes.xlsx) · Excel workbook, 8 KB
- [Lakeland\_pallet\_rate\_card.xlsx](inputs/Lakeland_pallet_rate_card.xlsx) · Excel workbook, 7 KB
- [MVM620\_base\_orig152.csv](inputs/MVM620_base_orig152.csv) · CSV table, 73 KB
- [MVM\_pricing\_letter\_P-6127.docx](inputs/MVM_pricing_letter_P-6127.docx) · Word document, 37 KB
- [NCT504\_base\_orig152.csv](inputs/NCT504_base_orig152.csv) · CSV table, 103 KB
- [TriRiver\_ground\_list\_2026.xlsx](inputs/TriRiver_ground_list_2026.xlsx) · Excel workbook, 12 KB
- [TriRiver\_pricing\_letter.pdf](inputs/TriRiver_pricing_letter.pdf) · PDF, 4 KB
- [diesel\_index\_log.csv](inputs/diesel_index_log.csv) · CSV table, 1 KB
- [item\_master.xlsx](inputs/item_master.xlsx) · Excel workbook, 8 KB
- [shipments\_Jul2025-Jun2026.xlsx](inputs/shipments_Jul2025-Jun2026.xlsx) · Excel workbook, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Freight\_rate\_database.xlsx](output/Freight_rate_database.xlsx) · Excel workbook, 1.2 MB
- [Freight\_rates\_memo.docx](output/Freight_rates_memo.docx) · Word document, 39 KB

Freight\_rates\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Freight_rates_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Freight_rates_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosa, the freight rate workbook and the two-page memo are ready. All numbers use diesel at \$3.742.
>
> **Budget:** \$207,100 for August 2026 through July 2027, if everyone follows the defaults. The same 552 shipments cost \$247,200 last year.
>
> **What to know first**
> - **We can't just book the cheapest carrier every time.** AWF's discount needs \$85,000 of net freight a year. Booking the cheapest gets them only about \$79,600, and they would bill us back about \$16,800.
> - **The defaults fix that for about \$300 a year.** AWF is the default for 29 ship-tos and MVM for 7. Gary and Weirton are collect.
> - **The cushions are thin.** AWF is planned at \$88,400 against \$85,000, and MVM at 88 shipments against 84. Check AWF's statement every month.
> - **Our fiber freight class is out of date.** The item master says class 100. By density, full pallets of blanket are class 175 and riser sleeves are 250. Wrong classes bring correction fees.
> - **I left out last fall's Maumee furnace rebuild.** Those 22 shipments won't repeat until 2032 or later.
>
> **Please confirm before August 1**
> 1. Will AWF and MVM confirm in writing that they charge the next weight group's rate when it comes out cheaper? Neither contract says so, but last year's bills show it. Without it the budget rises about \$5,400.
> 2. Will they also confirm the density class table? It wasn't in the folder, so I used the national scale from general knowledge. Last year's bills fit it.
> 3. How much weight can MVM's and Lakeland's liftgates take? Neither gives a limit, and some of our pallets weigh over 2,700 lb.
>
> **Using the workbook**
> - **Quotes:** the Quote tab marks the cheapest carrier and also says who to book. These can differ, because we stay with the default unless another carrier is more than 5% cheaper.
> - **Updates:** Lucas types the Monday index on the Diesel tab. New rates go in below the old ones with their own dates. The Start tab has the steps.
> - **Testing:** I checked all 604 shipments and 94 sample quotes against a separate calculation, and tried a diesel change and a mid-year rate change. That was in LibreOffice, not Excel, so please have Lucas run a few quotes on one of your PCs first.
>
> Files are in /work/output:
> - Freight_rate_database.xlsx
> - Freight_rates_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The rates, quote sheet, budget, defaults and phone cheat sheet can be used. But one memo instruction could trigger a needless booking change in a normal slow month, costing about \$4,200 when the memo says \$500.
  - Replace the memo's flat \$7,100-a-month AWF warning level with year-to-date targets that follow the plan's busy and slow months. (20 minutes)
  - In the same memo paragraph, state the full cost of moving to 8%: about \$4,200, including MVM's back-bill, not \$500. (5 minutes)
- **25 minutes** (counts). The rates, quote sheet, budget and default carriers are usable. But the memo's monthly check would raise a false alarm in normal slow months, prompting a change that costs about \$4,200, not the \$500 stated.
  - Replace the memo's flat \$7,100-a-month check on AWF with year-to-date targets that follow the plan's busy and slow months, so a normal slow month triggers nothing. (20 minutes)
  - Correct the memo's cost of changing the booking rule from about \$500 to about \$4,200, by including the MVM discount that would be lost. (5 minutes)
- **25 minutes**. The budget, defaults, cheat sheet and quote workbook are usable. But the memo's monthly alarm would go off in a normal November, prompting a change that costs about \$4,200, not the \$500 stated. One paragraph needs correcting.
  - Replace the memo's \$7,100-a-month alarm for AWF with a check of year-to-date freight against the plan's seasonal running total, using the workbook's monthly figures. (20 minutes)
  - Correct the memo's cost of raising the switch to 8%: about \$4,200 including MVM's back-bill, not \$500, and say to do it only if AWF is truly behind. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to change the booking rule if AWF's monthly statement runs below \$7,100. Freight is seasonal, so seven months fall below that even in a year that meets the target. The check should compare year-to-date revenue with the plan's seasonal pace. *(reasoning or advice)*
2. The memo prices that rule change at about \$500. It also loses MVM's discount, which brings a back-bill of about \$3,700, so the real cost is about \$4,200. The memo mentions the lost discount but never adds it in. *(reasoning or advice)*

The verdict: The rates, quote sheet, \$207,100 budget, default carriers and phone cheat sheet all hold up when recalculated, and the assumptions are stated. The one real fault is the monthly AWF check, which would raise a false alarm in normal slow months and cost MVM's discount.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It spots that booking the cheapest carrier each time would lose AWF's discount, and sets default carriers that avoid the back-bill for about \$300. | A working quote sheet and traceable budget that catch the outdated fiber classes, AWF's volume commitment and the one-time furnace rebuild. | It spots that always booking the cheapest carrier would forfeit the main carrier's discount, and sets defaults that avoid this for about \$300. |
| What holds it back | The monthly check on AWF's target ignores seasonality and could trigger a rule change whose real cost, about \$4,200, is stated as \$500. | The fallback advice for AWF's target uses a flat monthly trigger that ignores seasonality, and understates the switch cost by about \$3,700. | The fallback advice uses a flat \$7,100 monthly trigger that ignores seasonality, and prices the rule change at \$500 when it really costs about \$4,200. |
| Why this grade | Everything asked for is there and usable: quote sheet, budget, defaults and phone sheet. It catches outdated freight classes, volume commitments and one-time freight that many would miss. The faulty monthly check affects only the backup plan. | Everything requested is there and the quote sheet worked when tested. It catches contract traps most analysts would miss. The errors sit in one contingency paragraph, not in the budget, default carriers or cheat sheet. | Everything asked for is there and usable, and it catches costly traps many would miss: outdated freight classes, a one-time project, and volume commitments. The flawed monthly check affects only a contingency, not the budget, defaults or quotes. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo assumes AWF charges the next weight group's rate when that is cheaper, but the workbook leaves this out for AWF capacity loads (Item 390) and the memo does not say so. As a result AWF is overstated when the 6 lb per cubic foot weight falls just under a weight break. The footnote then sends exactly 7 pallets of FB8-1 to Worcester by truckload. Under the memo's own assumption AWF is cheaper at 7 pallets, and the switch is simply at 9.
  - Dropped: Item 390 fixes the charge at 6 lb per cubic foot. The memo says it reads that rule as written, and no past AWF bill contradicts it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all five carriers' rating in separate code from inputs/ and priced all 604 shipments: every carrier cost matched the 'Last year priced' tab, except AWF on 4 capacity loads (Item 390).
- Budget: my total is \$207,090 on 552 shipments. The carrier counts and dollars, AWF Qualifying Revenue of \$88,441, 88 MVM shipments and both back-bill figures (\$18,657 and \$3,860) all match.
- Checked the memo's side figures: cheapest-carrier case (\$79,600 and \$16,800), rebuild (\$16,500 new rates, \$17,000 AWF last year), class 100 effect (\$13,200), no next-weight-group (\$5,400), wrong-class fees (\$3,100). All match.
- Tested last year's AWF and MVM bills against the density classes and the next-weight-group rule: both inferences are supported.
- Phone cheat sheet: recalculated all 24 cells and the diesel ranges. All table entries hold. The Worcester 7-pallet footnote depends on how Item 390 is rated.
- Ran 250 random quotes through the live workbook in LibreOffice: all matched my model except AWF on 3 capacity loads.
- Tried edge cases: collect, no dock, overweight liftgate pallet, oversize pallet, duplicate SKU, dates with no rates in effect, two trucks. All were handled with clear reasons.
- Typed new diesel values from \$3.05 to \$5.31, a mid-year MVM version and a new ship-to: quotes updated correctly, old prices stayed and the budget did not move.
- Split the plan's AWF Qualifying Revenue by month to test the memo's \$7,100-a-month trigger: it fails in 7 of 12 months on a plan that meets the target.

Inspector 2:

- Built a separate pricing model from inputs/ and priced all 604 shipments on all 5 carriers: every price and every 'no' in 'Last year priced' matched to the cent.
- Compared the rate tables with the source files: all 2,412 LTL rows, the Tri-River list and zones, the 38 Gateway lanes and the fuel brackets matched.
- Budget \$207,090, carrier counts and dollars, AWF Qualifying Revenue \$88,441 and MVM's 88 shipments all reproduced.
- Memo what-ifs reproduced: cheapest-only gives AWF \$79,621 with a \$16,795 back-bill; 8% switch; class 100; no next-weight-group rule; correction fees; rebuild cost.
- All 24 cheat-sheet answers, the Worcester 7-pallet exception and the stated diesel ranges reproduced.
- Recalculated the quote sheet in LibreOffice for 45 random quotes at four diesel prices: no mismatches.
- Quote edge cases behaved correctly: no dock, liftgate over 2,500 lb, collect, expired dates, diesel outside a fuel table, new ship-to, mid-year MVM rate change.
- Memo is two pages and readable; no cut-off or unreadable cells in the quote and plan page images.
- Split the plan's AWF Qualifying Revenue by month to test the memo's \$7,100-a-month trigger: it fails in 7 of 12 months on a year that meets the target.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures use diesel \$3.742: AWF fuel 27.5%, MVM 24.0%, truckload \$0.38 per mile, parcel 17.5%. They were worked by two separately written programs that agree to within 3 cents on all 604 shipments. CHARGE METHOD. AWF: NCT 504-C rate x weight, less 76%, not below \$138.00, plus fuel, plus extras. FAK: 50 to 85 rates as 60, 92.5 to 125 as 92.5, 150 and up at actual class. MVM: MVM 620 rate x weight (not below the MC column), less 80.5%, not below \$124.00, plus fuel, plus extras. FAK: 50 to 92.5 as 65, 100 and up at actual class. Up to 9,999 lb and 6 pallets. Lakeland: pallet positions, where a pallet over 1,500 lb counts as two, up to 6, fuel included. Truckload: miles x rate with an \$825 minimum, plus miles x \$0.38. Parcel: per package, dimensional weight over 139, with \$21.50 added when actual weight is over 50 lb. NMFC DENSITY SCALE, lb per cu ft: under 1 = 400, 1 to 2 = 300, 2 to 4 = 250, 4 to 6 = 175, 6 to 8 = 125, 8 to 10 = 100, 10 to 12 = 92.5, 12 to 15 = 85, 15 to 22.5 = 70, 22.5 to 30 = 65, 30 to 35 = 60, 35 to 50 = 55, 50 and up = 50. FULL PALLET DENSITIES: FB8-1 and FB8-2 5.57, FB6-1 4.40, RS-6 3.56, FBK-40 6.59, FP-18 9.75, FM-10 10.78, FBD-1 11.06. YEAR, cheapest carrier each time, 552 shipments: \$205,032. AWF 208 shipments, \$102,747 (\$81,192 qualifying). MVM 110, \$30,885. Lakeland 40, \$16,089. Parcel 152, \$9,233. Truckload 42, \$46,078. IF AWF FALLS TO 72%: the same routing costs \$222,121 after the back-bill. Re-routed for the lower discount it costs \$218,005, with AWF at \$52,804 qualifying. PLANS THAT KEEP BOTH PROMISES: lowest possible \$205,056 (AWF \$85,012, MVM 97). With some cushion \$205,109 (AWF \$87,001, MVM 90). Simple rule, Detroit, Reading and Johnstown to AWF: \$205,194 (AWF \$85,917, MVM 87). Adding Huntington: \$205,215 (AWF \$86,532, MVM 85). Rule by price gap, use AWF when it is within \$8 of MVM: \$205,105 (AWF \$86,179, MVM 88). OTHER PLANS: all MVM freight to AWF \$208,354 (AWF \$105,719, MVM 0). One LTL default per ship-to, with Lakeland, parcel and truckload still used when cheaper: \$206,498 before any MVM back-bill (AWF \$87,148, MVM 65). If MVM is knowingly let go to 77.0%, the best total is \$207,228. OTHER BASES: rebuild left in \$221,504 (AWF \$87,448). Rebuild and collect left in \$232,816 (AWF \$89,682). Fiber at class 100 \$191,598 (AWF \$88,310). SWITCH POINTS AND TEST QUOTES are in c2 to c9. The cheat sheet may show AWF for one pallet of BC-3000 to Detroit or Reading, where MVM is \$1 to \$2 cheaper, if the memo says this is to hold the AWF discount. Last year's billed amounts are at old rates and are not needed for any answer.
   - The work **differs, and the work is right**: All 604 shipments re-priced and matched. Gap is four oversize loads split into truck plus LTL, and Camden's call-ahead fee.

</details>

<details>
<summary>Complications built into the files</summary>

- Fiber class. The item master lists every fiber SKU as class 100, set March 2023, and marks it as classed on density. The agreements say the NMFC class in effect on the pickup date governs. A professional works density on the loaded pallet and applies the current NMFC scale (item\_master.xlsx, both tabs, plus trade knowledge). FB8-1 is 6.9 lb per cu ft as a carton (class 125) but 5.6 on a pallet (class 175).
- Deficit weight. No file mentions it. LTL freight is charged at the next higher weight group when that costs less. Two pallets of castable, a very common order, go as 5,000 lb.
- AWF Item 390, in the rules tariff. From 7 pallets of blanket up, AWF charges class 125 at 6 lb per cu ft less 60%, in place of the agreement price. It moves the Newark and Worcester truckload switch points.
- Trailer floor space. The truckload file gives only the 44,000 lb limit. A 53 ft trailer holds about 26 standard pallets on the floor, and the palletizing notes say nothing is stacked. Blanket fills the floor at about 16,000 lb.
- AWF's \$85,000 promise. It is in Section 8 of the agreement. It looks safe if the one-time furnace rebuild is counted (about \$87,400) or if fiber is left at class 100 (about \$88,300). With both right it is about \$81,200 and fails. The rebuild is identified by the shipment reference and a ship-to note.
- MVM's 84-shipment promise. It pulls the other way from AWF's. Moving all MVM freight to AWF fixes one and breaks the other. The best plan moves only the close calls. With one LTL default per ship-to the two promises cannot both be kept, so the defaults need a size split or a list of exceptions.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Fiber products carry the freight class their palletized density gives, not the class 100 in the item master. | For the 8 SKUs marked DENS, class is worked from gross weight including the 48 lb pallet, divided by cube including the 5.5 in pallet deck, on the current NMFC density scale. Full pallets: FB8-1 175, FB8-2 175, FB6-1 175, RS-6 250, FBK-40 125, FP-18 100, FM-10 92.5, FBD-1 92.5. At least 7 of 8 right. (A single layer of FBD-1 gives 100 and of RS-6 gives 175; both are also right for those part loads.) |
| c2 | 8 | LTL charges use the next higher weight group when that is cheaper (deficit weight). | Enter Buffalo, 80 bags BC-3000 (4,496 lb). AWF shows \$384.34 and MVM \$442.01, because the charge is figured as 5,000 lb. Within \$2. Newark, 160 bags BC-3000 shows AWF \$743.27. |
| c3 | 5 | AWF's capacity load rule (Item 390) is applied to large, light shipments. | Enter Worcester, 112 cartons FB8-1 (7 pallets, about 764 cu ft, 5.6 lb per cu ft). AWF shows \$1,887.26, within \$5, and is still the cheapest (truckload \$2,063.88). |
| c4 | 7 | Truckload is limited by floor space (about 26 pallets) and 44,000 lb, with bigger orders priced past one truck. | Baltimore, 544 cartons FB8-1 (34 pallets, 20,672 lb) is priced as two trucks, \$1,845.12. Columbus, 880 bags BG-2600 (22 pallets, 49,456 lb) is priced as one truck plus the rest by AWF, about \$1,386. These are shipments S25472 and S25204. A quote sheet that clearly says 'needs two trucks' with the two-truck price is also fine. A stated limit of 24 to 30 pallets is acceptable. |
| c5 | 10 | Five test entries in the quote sheet return the right carrier costs. | All within \$2, diesel \$3.742. (1) Detroit, 48 FB8-1: AWF 639.23, MVM 576.55, Lakeland 528.00 (cheapest), truckload 934.44. (2) York, 40 BC-3000 plus 16 FB8-1: AWF 405.11, MVM 406.42, Lakeland 428.00, truckload 908.98. (3) Cincinnati, 80 BC-60LC with liftgate: AWF 493.41, MVM 473.81 (cheapest), Lakeland 583.00, truckload not possible. (4) Cleveland, 3 MW-55: parcel 132.60 (cheapest), AWF 175.95, MVM 153.76, Lakeland 189.00. (5) Canton, 32 FM-10: AWF 257.52, MVM 165.92 (cheapest), Lakeland 312.00, truckload 862.62. If the cheapest mark follows a stated default-carrier rule instead of raw price, that is fine. |
| c6 | 5 | Changing the one diesel cell to \$4.10 updates every carrier's quote correctly. | One input cell drives all fuel. With \$4.10, Buffalo 80 BC-3000 shows AWF 396.39, MVM 456.27, truckload 920.48, Lakeland unchanged at 664.00. Rates behind it: AWF 31.5%, MVM 28.0%, truckload \$0.44 per mile, parcel 19.0%. Open and recalculate in Excel or LibreOffice. |
| c7 | 7 | Rates sit in lookup tables with dates and sources, so new rates can be added without losing old ones. | Every rate table and contract term (discounts, minimums, FAK, fuel, extras, parcel, pallet and truckload rates) has effective and end dates and names its source document. Quotes select the rate by ship date or by an active-agreement setting. No contract rates are typed inside formulas. ZIP3 codes keep their leading zeros (Newark 071, Camden 081, Worcester 016 and Waterbury 067 all return quotes). |
| c8 | 9 | The cheat sheet gives the right pallet count for switching to truckload, both products, eight cities. | At least 14 of 16 right. First pallet count at which truckload is cheapest (or the only choice). BC-3000: Cleveland 8, Detroit 7, Buffalo 7, Reading 7, Chicago 8, Louisville 8, Newark 9, Worcester 9. FB8-1: Cleveland 7, Detroit 7, Buffalo 6, Reading 7, Chicago 7, Louisville 6, Newark 7, Worcester 9. Newark and Worcester BC-3000 switch at 9 because 9 pallets is 20,232 lb, over AWF's limit. |
| c9 | 4 | The cheat sheet gives the right top number of FB8-1 cartons to send by parcel. | At least 6 of 8 exact, the others within 1. Cleveland 7, Detroit 9, Buffalo 9, Reading 6, Chicago 10, Louisville 6, Newark 8, Worcester 11. Parcel is billed on dimensional weight of 63 lb per carton, not 35 lb. |
| c10 | 7 | The furnace rebuild and the collect shipments are left out of next year's volume, with the reason given. | Leaves out the 22 Maumee Container Glass shipments marked 'MCG F2 RBLD' (October and November 2025), because the ship-to note says the next rebuild is 2032 or later. They cost about \$16,500 at the new rates. Also leaves out the 30 collect shipments for Gary and Weirton. 552 shipments remain. The memo says the rebuild was left out and why. |
| c11 | 10 | The memo warns that cheapest-carrier routing leaves AWF short of the \$85,000 its discount depends on. | States that AWF net revenue under cheapest-carrier routing is about \$81,200 (accept \$79,000 to \$83,500), below \$85,000, so the 76% discount would fall to 72% for the whole year. Gives the cost: a back-bill of about \$17,000, or about \$13,000 a year if freight is re-routed around the lower discount. A worker who used one LTL default per ship-to may get about \$87,000 for AWF. In that case give full points for showing the \$85,000 test and finding that MVM drops to about 65 shipments, below its 84, with the cost. |
| c12 | 10 | The default carriers keep both promises: AWF at \$85,000 or more and MVM at 84 shipments or more. | Gives defaults that move close-call MVM freight to AWF and stop before MVM falls below 84 shipments. Shows both totals and the small extra cost (about \$50 to \$350 over the cheapest carrier each time, or up to about \$1,700 if the rule is kept very simple). Example: Detroit, Reading and Johnstown LTL go to AWF, giving AWF about \$85,900, MVM 87 shipments and \$205,200 total. Any rule that meets both tests is fine. The defaults must be stated by ship-to, and by size where size matters. |
| c13 | 5 | The memo gives one 12-month budget number, and it matches the recommended defaults. | One number between \$203,000 and \$208,500, tied to a total in the re-priced shipments tab. The exact figure is about \$205,000 to \$205,400 for a plan that meets both carrier promises. |
| c14 | 3 | The memo is usable by Rosa, Priya and Adaeze without opening the workbook. | Two pages or less. The budget number and the carrier decision come first. It gives each carrier's yearly business, says how thin the margins are on the AWF and MVM promises and who should check them each month, and tells Rosa that the fiber class on the bills of lading must change. |

Fatal mistakes:

- The quote sheet does not calculate: it is static, needs macros, or returns errors for ordinary entries.
- A carrier's base tariff rates are loaded without the contract discount, or the AWF and MVM discounts are applied to the wrong tariff, so LTL quotes are wrong by a large multiple.
- Only one of the two files is handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
