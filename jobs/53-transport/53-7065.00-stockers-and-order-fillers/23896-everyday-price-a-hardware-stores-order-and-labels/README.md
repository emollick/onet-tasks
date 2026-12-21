# Price a hardware store's order and labels

[All jobs](../../../README.md) › [Transport](../../README.md) › [Stockers and Order Fillers](../README.md) › everyday assignment for O\*NET task 23896

> **O\*NET task:** Compute prices of items or groups of items.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out shelf prices for a hardware store's 132-item wholesale order and four kits, then produce the price sheet and the printable bin labels. |
|:---|:---|
| Employer (invented) | Nettleton Wholesale Hardware Co., Jonesboro, AR |
| To hand over | Excel price sheet and print-ready PDF of bin labels |
| Time a person needs from scratch | **9 hours** (three estimates: 8.5, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Shirley Watson, Owner, Black River Hardware & Farm, Pocahontas  
> **To:** David Gomez, Dealer Ticketing, dealer.ticketing@nettletonwholesale.com  
> **Cc:** Albert Walsh  
> **Date:** Friday, December 11, 2026  
> **Subject:** Retail pricing and bin labels, order 418827
>
> Dear Mr. Gomez,
>
> Our order 418827 is due on your Thursday truck, December 17. Please price it at retail for our store and prepare the bin labels, so that my staff can put the goods straight out on the shelf.
>
> I attach our pricing schedule, which was revised in October, our shelf price file as of this morning, and the list of four kits we will be making up for the winter. Mr. Walsh tells me that you have the priced order, your item file and your label standard on hand.
>
> Please price every line on the order, including the quantities that are back-ordered, as those goods will follow on the next truck. Please also price the four kits.
>
> I would be grateful to receive:
>
> 1. The price sheet, as an Excel workbook, set out as described in section 8 of our schedule. Mr. Herrera will key our register from it, and I will use the department totals for the purchase journal.
> 2. The bin labels, as one PDF laid out to your label standard and ready to print. We keep the 30-up sheets here and will print them ourselves.
>
> Our registers look up by item number, so no bar codes are needed. Please show all prices before sales tax.
>
> I should like to have both files by noon on Wednesday, December 16, so that Mr. Herrera can enter the prices that afternoon.
>
> Thank you for your attention to this.
>
> Yours sincerely,
>
> Shirley Watson  
> Owner, Black River Hardware & Farm  
> Pocahontas, Arkansas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BRH\_kit\_list.xlsx](inputs/BRH_kit_list.xlsx) · Excel workbook, 6 KB
- [BRH\_retail\_pricing\_schedule.docx](inputs/BRH_retail_pricing_schedule.docx) · Word document, 38 KB
- [BRH\_shelf\_prices\_2026-12-11.csv](inputs/BRH_shelf_prices_2026-12-11.csv) · CSV table, 9 KB
- [NWH\_bin\_label\_standard.pdf](inputs/NWH_bin_label_standard.pdf) · PDF, 3 KB
- [NWH\_item\_file\_extract.xlsx](inputs/NWH_item_file_extract.xlsx) · Excel workbook, 16 KB
- [NWH\_order\_418827.xlsx](inputs/NWH_order_418827.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BRH\_bin\_labels\_order\_418827.pdf](output/BRH_bin_labels_order_418827.pdf) · PDF, 49 KB
- [BRH\_price\_sheet\_order\_418827.xlsx](output/BRH_price_sheet_order_418827.xlsx) · Excel workbook, 77 KB

BRH\_bin\_labels\_order\_418827.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BRH_bin_labels_order_418827.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BRH_bin_labels_order_418827.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Mrs. Watson,
>
> The price sheet and bin labels for order 418827 are ready. Every line on the order is priced, including the back-orders, and so are the four kits.
>
> **Two held prices need your review.** Both now earn under 20%. I left the prices as they are, as your schedule says.
>
> | Item | Held price | Landed cost | Earns | Price if the hold came off |
> |---|---|---|---|---|
> | 810-0100 Barbed wire, 1320 ft | \$99.99 | \$85.59 | 14.4% | \$127.99 |
> | 910-0502 Propane cylinder, 16.4 oz | \$5.49 | \$4.66 | 15.1% | \$8.09 |
>
> If you lift either hold, let me know and I will send the label.
>
> **For Mr. Herrera**
> - The Price sheet tab has 155 price lines. He needs to key the 125 marked New, Up or Down; the 30 marked Same match this morning's shelf file.
> - Bolts, nuts and washers have two lines each, one loose and one full box.
> - The kits are KIT-01 at \$60.49, KIT-02 at \$30.99, KIT-03 at \$55.49 and KIT-04 at \$128.99.
>
> **For your purchase journal**
> - The Dept totals tab shows goods shipped of \$14,802.97 at landed cost, which agrees with the order total, and \$24,563.40 at retail.
>
> **Labels**
> - There are 111 labels on four sheets, in department order with the kits last. Please print at 100%, not "fit to page", and try one plain sheet against your stock first.
> - Items whose price did not change have no label.
>
> **How I read three points**
> - The faucet covers (910-0201) and the 3/8 x 2 hex bolts (410-1432) are on the order twice, because of your December 9 phone call. I took both lines as intended, which makes 5 cases of covers and 6 boxes of bolts. If either was a repeat, please tell Mr. Walsh before the truck loads.
> - Your schedule gives no cost code to loose goods costing under 10 cents. I applied that to the 1/4 in. yellow rope (512-0025) as well as to the loose bolts, nuts and washers.
> - Two kit parts are not on this order: the tank bolt kit (218-1041) and the tie wire (810-0212). I used your present shelf prices for them, as your schedule directs.
>
> Yours sincerely,
>
> David Gomez  
> Dealer Ticketing, Nettleton Wholesale Hardware Co.
>
> Files are in /work/output:
> - BRH_price_sheet_order_418827.xlsx
> - BRH_bin_labels_order_418827.pdf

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

- **Nothing**. I recalculated every price, cost code, kit and department total from the store's own rules, and all matched. The 111 labels cover the right items, fit the label sheet and are ready to print.
- **Nothing** (counts). I recalculated every price, cost code, kit and department total, and all matched. The totals agree with the order to the cent. The right 111 labels are there, correctly laid out and ready to print.
- **Nothing**. I recalculated every price, cost code, kit and department total from the store's own rules, and all matched. The costs agree with the order to the cent. All 111 labels are the right ones and fit the sheets.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 151 item prices and four kit prices follow the store's pricing schedule, and the department totals tie to the order. The 111 bin labels match the price sheet and fit the label standard. Nothing was found wrong; both files are ready to use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every price follows the store's layered rules correctly, and the shipped goods tie to the order total to the penny. | Every price follows the store's layered rules correctly, and the shipped goods at cost match the order total to the cent. | All 151 item prices, the cost codes and the four kit prices match an independent recalculation, and landed cost ties to the order total exactly. |
| What holds it back | The register keyer must work from a wide 13-column sheet, with unchanged lines mixed among those to key. | Landed costs and prices are typed values rather than live formulas, so a cost change would mean reworking lines by hand. | The workbook runs to five tabs and 13 printed pages, and two-price labels are tightly stacked, though both remain usable. |
| Why this grade | I recomputed all 151 item prices and found no errors. Labels follow the standard and cover only new or changed items. Totals match the order exactly. Most people doing this by hand would slip somewhere. | I recalculated all 151 item prices and found no errors. The labels follow the standard and are ready to print, and low-margin held goods are flagged. Most experienced ticketing clerks would slip somewhere on a job this fiddly. | Most people pricing 134 order lines by hand under these layered rules would slip somewhere. This has no pricing errors, prints the right 111 labels, balances to the order and flags two low-margin items for review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reworked every price, kit, cost code and department total from the store's own rules, and all matched. All 111 labels agree with the price sheet and are in the right order. Both files can be used now.
- **Nothing** (counts). I recalculated the prices, cost codes and department totals from the store's own rules, and they match. All 111 labels agree with the price sheet and fit the label standard. The store can key and print straight away.
- **Nothing**. I recalculated all 155 prices and they match the store's pricing rules. The totals agree with the order to the cent. All 111 labels are correct and laid out to standard, and the doubtful points are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 155 prices, the department totals and the 111 shelf labels follow the store's pricing rules and the label standard. The message flags the two low-margin held prices and explains its judgement calls. Nothing was found wrong, so it can be used as it stands.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every price follows the store's layered rules, and shipped goods at cost agree with the order total to the penny. | All 155 prices follow the owner's schedule through awkward unit conversions, list limits, held prices and kits, and shipped cost matches the order total to the cent. | All 151 item prices and four kit prices match my independent recalculation from the store's schedule, and shipped cost ties to the order total. |
| What holds it back | The price sheet's working tabs and 13 printed pages are more than the store needs for keying prices. | The workbook carries extra tabs and long unrounded landed costs that the store manager must look past when keying prices. | Prices and landed costs are typed in as values, so the store cannot trace the working or update a price within the workbook. |
| Why this grade | All 155 prices and 111 labels are ready to use with no error found. The message flags two low-earning held prices and the doubled order lines. Most people would slip somewhere in this many unit conversions and rules. | Prices, cost codes, totals and labels hold up when checked against the store's rules. It flags two low-earning held prices and the repeated order lines. Most people doing this by hand would slip somewhere across 155 prices. | Every price, cost code and kit checked out despite tricky units and rules. The labels follow the standard and are ready to print, and the message flags the two low-margin items. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 151 item prices from the order, item file, shelf file and pricing schedule in exact arithmetic. Landed cost, retail, margin, cost code, present price and change flag all match the Price sheet.
- Repriced the four kits from settled part prices less 10%. \$60.49, \$30.99, \$55.49 and \$128.99, with their costs and codes, all match.
- Checked the settling order (pre-priced, held, margin, list, MAP, 3% test). Every line follows the schedule, and only 810-0100 and 910-0502 are held under 20%.
- Recomputed shipped goods by department, leaving out back-orders and kits and valuing box goods by the full box. Totals of \$14,802.97 cost and \$24,563.40 retail match, and cost ties to the order total.
- Compared Workings tab results with the Price sheet on all 151 lines. No differences.
- Checked the counts stated in the message: 155 lines, 125 to key, 30 the same, 111 labels. All are right.
- Compared all 111 labels with my own list of new and changed items. The right items are there in the right sequence, with correct description, price, unit, box count, item number, 1226 date code and cost code.
- Measured the label PDF: letter size, 30-up positions correct, all print more than 1/16 in. inside the label edge, no outlines, 27 pt single prices and 16 pt double prices.
- Viewed all four label pages and three of the 13 workbook page images (1, 4 and 5). Nothing cut off, overlapping or unreadable.
- Checked the message's statements on duplicate phone lines, kit parts not on the order, held items and their prices if the hold came off. All are true to the files.

Inspector 2:

- Repriced all 151 order price lines from the order, item file, schedule and shelf file (unit conversion, 2.5% surcharge, class margin, ending, list/MAP, holds, pre-priced packs, 3% rule): every landed cost, price and margin matches
- Recomputed every BLACKHORSE cost code, including half-cent rounding and no code for loose goods under 10 cents: all match
- Compared order net prices, units and descriptions with the item file: no discrepancies, and the sheet's descriptions match
- Checked present shelf price and the New/Up/Down/Same flag on every line: all match the shelf file (95 Up, 28 New, 2 Down, 30 Same)
- Repriced the four kits by hand, with 218-1041 and 810-0212 at present shelf price: \$60.49, \$30.99, \$55.49 and \$128.99, and the kit costs and codes, are right
- Rebuilt shipped quantities with the phone-added lines included and back-orders left out: all eight department totals match; \$14,802.97 at cost agrees with the order and \$24,563.40 at retail is right
- Recalculated the Workings tab against my own figures at each main step: no differences and no error cells
- Held goods: only 810-0100 (14.4%) and 910-0502 (15.1%) earn under 20%, and both are flagged; the if-released prices of \$127.99 and \$8.09 are right
- Labels: the 111 labels match the set of items that are new or changed, plus the kits, in the right order with no gaps; text, prices, units, box counts, codes and date code 1226 all match the sheet
- Label layout measured in the PDF: letter page, 3 x 10 grid, all print at least 1/16 in. inside the edges, single prices 27 pt, double prices 16 pt, no outlines, no overlaps
- Message claims checked (155 lines, 125 to key, 30 same, 111 labels on four sheets, 5 cases of covers, 6 boxes of bolts): all true
- Viewed all four label pages and three of the 13 workbook page images (1, 2 and 4): legible, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 134 order lines cover 132 different items (910-0201 and 410-1432 each appear twice). With loose and full-box prices for the 19 FA-10 items that gives 151 item prices, plus 4 kit prices.
   - The work **agrees**
2. Landed cost is dealer net x 1.025 brought to the selling unit, and price is cost / (1 - margin). Checks: PVC 1/2x10 (28.40 per 100 ft, 10 ft length) costs 2.911 and sells at 4.49; 16D nails (98.00 per 100 lb) sell at 1.69/lb; NM-B 12/2 (478.00 per 1,000 ft) at 0.90/ft; 3/8x2 hex bolts at 0.64 loose and 20.49 per box of 50; 3/8 hex nuts (52.00 per 1,000) at 0.16 loose and 9.79 per box of 100.
   - The work **agrees**
3. List price caps eight items: 214-6050 9.99, 214-6075 14.99, 314-0220 27.99, 610-0510 29.99, 614-0140 9.79, 710-0440 39.99, 714-0029 49.99, 910-0030 59.99. MAP raises four: 710-0125 27.99, 810-0550 149.99, 910-0715 64.99, 914-0030 159.99. Three are pre-priced: 318-2008 8.99, 318-2009 5.49, 814-0040 7.99.
   - The work **agrees**
4. Five held items keep their shelf price: 614-0505 4.99, 810-0060 5.99, 810-0100 99.99, 910-0401 4.49, 910-0502 5.49. Two earn under 20% and are marked for review: barbed wire 810-0100 (14.4%) and propane cylinder 910-0502 (15.1%).
   - The work **agrees**
5. Kits (parts total less 10%, up to the next ending): KIT-01 67.01 gives 60.49; KIT-02 34.05 gives 30.99; KIT-03 61.60 gives 55.49; KIT-04 142.98 gives 128.99. Parts not on the order, 218-1041 at 5.29 and 810-0212 at 10.19, come from the shelf file.
   - The work **agrees**
6. Twenty-five prices stay at the present shelf price under the 3% rule, for example 210-0100 at 8.59, 218-0120 at 15.59 and the 410-1896 box at 49.49.
   - The work **agrees**
7. Labels: 107 items are new or changed, plus 4 kits, for 111 labels on 4 sheets of 30, date code 1226. Cost codes use BLACKHORSE, for example 210-0050 at 2.91 is LSB.
   - The work **agrees**
8. Goods shipped total 14,802.96 landed (14,802.97 on the order, from line rounding) and 24,563.40 at retail, a 39.7% margin. Retail by department: PL 2,742.49; EL 2,614.79; FA 1,879.71; CR 3,118.44; PT 1,948.72; HT 1,541.09; LF 5,203.74; WN 5,514.42.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
