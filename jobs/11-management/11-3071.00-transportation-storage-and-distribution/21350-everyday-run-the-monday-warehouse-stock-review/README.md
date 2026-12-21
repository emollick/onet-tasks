# Run the Monday warehouse stock review

[All jobs](../../../README.md) › [Management](../../README.md) › [Transportation, Storage, and Distribution Managers](../README.md) › everyday assignment for O\*NET task 21350

> **O\*NET task:** Monitor inventory levels of products or materials in warehouses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review stock on 70 brewing-supply items from the morning's exports, then build the position sheet, vendor buy list and watch list in one workbook. |
|:---|:---|
| Employer (invented) | Alum Creek Malt & Supply, Columbus, OH |
| To hand over | Excel workbook with stock position, buy list and watch list |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Owens <christine@alumcreekmalt.com>  
> **To:** Abebe Daniels <abebe@alumcreekmalt.com>  
> **Date:** Monday, January 12, 2026, 8:14 AM  
> **Subject:** Fwd: Monday stock review
>
> Good morning Abebe,
>
> Happy Monday! With Raul away from tomorrow, could you do this week's stock review? His note and the files are below. I'll be sending the POs myself Tuesday afternoon, straight off your buy list, so I'd love to have it by noon tomorrow. Thank you so much for taking this on. It's a big help.
>
> Warmly,  
> Christine
>
> ---------- Forwarded message ----------  
> **From:** Raul Bryant <raul@alumcreekmalt.com>  
> **To:** Christine Owens <christine@alumcreekmalt.com>  
> **Date:** Monday, January 12, 2026, 7:52 AM  
> **Subject:** Monday stock review
>
> Morning Christine,
>
> This morning's exports are attached, along with the house rules and vendor terms. Whoever picks it up, we need one Excel workbook with three tabs:
>
> 1. **Stock position.** Every item in the item master: sellable stock, on order, open sales orders, position, weekly usage, weeks of cover, reorder point and status.
> 2. **Buy list.** Grouped by vendor and ready to key: item, quantity, pallets or boxes where the vendor wants them, cost, expected date, and anything that has to be written on the PO. Total each vendor and show it against their minimum.
> 3. **Watch list.** Shorts, lots at risk and lots off sale. Reggie calls customers from the shorts and Scott's crew works the lots, so please put a next step on each line.
>
> POs will be dated Tuesday the 13th. The PO file has the latest dates I've had from vendors in the notes.
>
> Thanks, all. See you on the 26th!
>
> Raul
>
> **Attachments:** onhand_by_lot_20260112.csv, open_sales_orders_20260112.csv, open_POs_20260112.xlsx, usage_13wk.xlsx, item_master.xlsx, vendor_terms_2026.pdf, stock_review_rules.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [item\_master.xlsx](inputs/item_master.xlsx) · Excel workbook, 55 KB
- [onhand\_by\_lot\_20260112.csv](inputs/onhand_by_lot_20260112.csv) · CSV table, 14 KB
- [open\_POs\_20260112.xlsx](inputs/open_POs_20260112.xlsx) · Excel workbook, 29 KB
- [open\_sales\_orders\_20260112.csv](inputs/open_sales_orders_20260112.csv) · CSV table, 9 KB
- [stock\_review\_rules.docx](inputs/stock_review_rules.docx) · Word document, 37 KB
- [usage\_13wk.xlsx](inputs/usage_13wk.xlsx) · Excel workbook, 62 KB
- [vendor\_terms\_2026.pdf](inputs/vendor_terms_2026.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [stock\_review\_20260112.xlsx](output/stock_review_20260112.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Christine,
>
> This week's stock review is ready, in one workbook with Raul's three tabs. The buy list has five POs totaling \$76,741.40 at standard cost, and every vendor is over its minimum. Nothing is due from Miami Valley, so there's no PO for them.
>
> | Vendor | Order | Total | Expected |
> |---|---|---|---|
> | Red Cedar | 18.5 pallets | \$23,718.00 | 1/27 |
> | Hochfeld | 3 pallets | \$5,340.00 | 2/3 |
> | Yakima Crest | 50 boxes | \$32,278.40 | 1/27 |
> | Northfork | 4 items | \$11,373.00 | 1/20 |
> | Tri-River | 36 pails | \$4,032.00 | 1/20 |
>
> **Before you send the POs**
> 1. **Red Cedar, flaked oats:** Can they ship the 220 bags? We're out, four customers are waiting on 31 bags, and Red Cedar closed the last oats PO short. Also ask whether 200 bags can ride the 1/20 truck, which should have about five pallets of room.
> 2. **Northfork, American Ale yeast:** Are the 40 units that arrived warm still on QA hold? If they've been released, leave that line off. The PO drops to \$4,308.00, still over their minimum.
>
> **Today, Monday**
> - **Reggie:** Olde Towne's 5 bags of oats are due to ship today, and we have none. They should get the first call.
> - **Scott:** Three lots are past their sell cutoff but still show OK in pick locations: Red Wheat, Magnum and Peracetic Acid. Zane Trace's 3 bags of Red Wheat ship today and need to come from a newer lot.
>
> **Other shorts**
> - **Citra:** runs out about 1/20. The late PO is now due 1/23.
> - **German Pilsner:** runs out about 1/24. The next receipt is 2/2, and a new order wouldn't arrive any sooner.
>
> **Your decisions:** Four slow lots won't sell through before their cutoffs, leaving about \$3,460 at cost, so Reggie may ask you about price cuts. The three past-cutoff lots come to about \$1,930 in possible write-offs.
>
> **My assumptions**
> - German Pale Wheat and Acidulated Malt were pulled ahead to reach Hochfeld's minimum.
> - The 16 oz can export lists the same 6,224 cans in F-07 twice. I counted both, and the item is OK either way, but Scott should check it.
>
> The workbook is `output/stock_review_20260112.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 70 items from the source files: stock, usage, order quantities and at-risk lots all match. Orders are ready to key, vendor minimums are met, and each watch item has a clear next step.
- **Nothing** (counts). I recalculated every stock figure, order quantity and at-risk lot from the source files, and they all matched the house rules. The buy list is ready to key, and every watch-list line has a clear next step.
- **Nothing**. I recalculated stock, usage, reorder points and order quantities from the source files, and they match. Vendor minimums, special wording, shortages and expiring lots are handled correctly, so Christine can place orders straight from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The stock figures, order quantities, costs and dates all match the source files and house rules, and the five orders are ready to send. Shortages and ageing or held stock are all caught, each with a practical next step. No mistakes found.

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
| What it does best | Every order quantity follows the house rules correctly, and the buyer is told exactly what to check before sending each purchase order. | The buy list follows every house rule correctly and can be keyed as is, with pre-send checks on the oats and the held yeast. | The buy list is correct and ready to key, with every house rule applied and the two calls to make before sending placed at the top. |
| What holds it back | The possible double-counted pallet of cans sits only in a stock-tab note, with no owner or recount step on the watch list. | Some watch list next steps pack several instructions into one dense cell, so Reggie and Scott must dig for their own action. | Some watch-list next steps are dense paragraphs, and stock and usage inputs are typed in, so nobody can trace them to the exports inside the workbook. |
| Why this grade | I recalculated stock, usage, reorder points and order quantities from the source files and they matched. It catches expired lots, the cancelled oats order and late deliveries, and gives staff specific, workable next steps. | Order quantities I checked, vendor minimums and expired stock are handled correctly, traps included. It also names waiting customers, replacement lots and calls to make before ordering, which most experienced people would only partly do. | Order quantities, vendor minimums and run-out dates I rechecked against the source files all held. It catches the easily missed traps, and each watch-list line gives staff a specific action with named customers, lots and dates. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every stock figure, order quantity and at-risk lot from the source files, and all matched. The orders meet vendor rules and can be sent. The message's slip about Hochfeld's minimum changes nothing.
- **Nothing** (counts). I recalculated stock, usage, reorder points, order quantities, costs and at-risk lots from the source files, and all matched. The buy list is ready to key. The message's "over minimum" wording for Hochfeld changes nothing.
- **Nothing**. I recalculated stock, usage, order quantities, run-out dates and at-risk lots from the source files, and everything matched. Orders can be keyed as listed. The message's "over its minimum" wording changes nothing, because the order meets the minimum.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says every vendor is over its minimum order. The Hochfeld order is exactly at its minimum, 3 pallets against 3, so it should say every minimum is met. The workbook has this right. *(wording)*

The verdict: The stock figures, five purchase orders and watch list all match the source files and house rules, with clear next steps and useful checks before sending. The only fault is a loose phrase in the message: one order exactly meets its minimum rather than exceeding it.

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
| What it does best | Every order quantity follows the house rules, and the shorts and lots carry specific next steps naming customers, orders, replacement lots and owners. | The buy list follows every house rule and vendor term correctly, so the purchase orders can be keyed straight from it. | The buy list follows every house rule correctly, so Christine can key five purchase orders straight from it, with the right handling notes on each line. |
| What holds it back | Some watch list next steps are dense paragraphs, and the message says Hochfeld is over its minimum when it only meets it. | The watch list packs long next-step paragraphs into small cells, and the message says one order exceeds a minimum it only meets. | The message says every vendor is over its minimum when Hochfeld only just meets it, and some watch list steps are long. |
| Why this grade | I recalculated every item and the stock, usage and order quantities all held up. It avoids the traps in the files, is ready to key, and flags two calls to make before sending. Most professionals would slip somewhere. | Order quantities, dates and stock counts are right despite many traps in the files. It also flags what to confirm before sending orders and gives specific next steps, which most experienced people would do less completely. | The order quantities and totals can be used as they stand. It catches expired lots still marked sellable, late deliveries and the yeast on hold, and gives each person a specific next step. Most professionals would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 70 stock position lines from the raw exports (sellable, on order, open orders, position, usage, reorder point, status, buy quantity): all match.
- Usage adjustments (OOS weeks dropped, 1TIME quantities removed, Kveik 7-week average, PK-5021 history added to PK-5022): correct.
- Sell cutoffs by item prefix for every dated lot: the three past-cutoff lots are correctly identified and excluded.
- Order quantities, multiples, pallets, boxes, line costs, vendor totals and the \$76,741.40 grand total: all correct.
- Hochfeld pull-ahead order (Pale Wheat 0.48 weeks, Acidulated 1.22 weeks, then Pilsner 1.51): correct choice and correct stopping point at 3.0 pallets.
- Expected dates against vendor lead times, and PO wording (freeze protection, cold pack, boxes): correct.
- Shorts: run-out dates and shortfalls for oats (72), Citra (1/20) and German Pilsner (1/24, 42) recalculated and agree. No other regular item runs out before its next receipt.
- At-risk lots: first-expiry sell-through gives the same four lots and the same leftovers (6, 7, 9, 32), about \$3,461 at cost.
- Off-sale list: all QA, DMG and past-cutoff lots are present, and lot costs and replacement pick lots check out.
- Red Cedar 1/20 truck load: 12 pallets of base malt, 2 of rice hulls and 1 of MB-1014 make 15 of 20, as stated.
- Buy list and Watch list formulas traced, and those two tabs rendered at high resolution: totals cover the right rows and no text is cut off.

Inspector 2:

- Rebuilt all 70 item lines from the inputs (sellable after cutoffs, on order, open orders, position, usage, reorder point, status). All match except the two intended PULL lines, which are also right.
- Usage adjustments: the OOS weeks for oats and Citra, the three 1TIME quantities, the Kveik 7-week average and the PK-5021 history moved to PK-5022 are all handled per the house rules.
- Order quantities: every ORDER line recomputed to reorder point plus 4 weeks, rounded to the multiple. All match.
- Hochfeld minimum: two pallets due, so pull-aheads are needed. Pale Wheat (0.48 weeks above reorder point) and Acidulated (1.22) are the correct next two, and the order reaches 3 pallets.
- Costs and totals: line costs, vendor totals, the \$76,741.40 grand total and the \$4,308.00 Northfork figure without American Ale all tie to the item master.
- Vendor terms: lead times and expected dates, pallets and boxes, minimums, truck maximum, freeze and cold-pack wording all agree with the vendor sheet.
- Shorts: run-out dates and shortfalls for oats (72), Citra (7, 1/20) and German Pilsner (42, 1/24) recompute. No other item runs out before its next receipt.
- Red Cedar 1/20 truck: 14 pallets on PO 20424 plus 1 for the MB-1014 balance makes 15 of 20, so the room for 200 bags of oats is right.
- At-risk lots: tested every dated lot. Only the four listed fail to sell through, and the quantities left (6, 7, 9, 32) and the cost of about \$3,460 are right.
- Off-sale lots: all seven QA, DMG and past-cutoff lots are listed with correct cutoff dates and costs. Past-cutoff lots total \$1,931.50.
- Customer names, SO numbers, ship dates and lot numbers in the next steps checked against the exports. All agree.
- Workbook has the three tabs asked for, live formulas, no errors, no hidden rows or columns, and text readable in the page images.
- Message figures checked against the workbook and inputs. All agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Red Cedar order: MB-1002 200, MB-1003 160, MB-1006 60, MB-1013 40, MB-1021 40, MB-1023 20, MF-1101 220 bags = 740 bags, 18.5 pallets, \$23,718.00. Over the 10-pallet minimum and inside the 20-pallet truck. Each is at or below reorder point (usage x (lead + 1 + safety)) and is ordered to reorder point + 4 weeks, rounded up to its multiple. Due January 27.
   - The work **agrees**
2. Hochfeld order: Munich I and Vienna are due (40 + 40 = 2 pallets), under the 3-pallet minimum, so Pale Wheat (0.48 weeks above reorder point) and Acidulated (1.22) are pulled ahead at 20 each. Total 120 bags, 3 pallets, \$5,340.00, due February 3.
   - The work **agrees**
3. Yakima Crest order: HP-2001 48, HP-2003 84, HP-2005 32, HP-2009 28, HP-2015 8 foils = 200 foils, 50 boxes, \$32,278.40, due January 27. Nelson Sauvin covers only the 6-foil customer order, rounded up to 2 boxes.
   - The work **agrees**
4. Northfork order: YN-3001 90, YN-3006 20, YN-3110 20, YN-3120 20; \$11,373.00, over the \$1,500 minimum, lactic acid marked PROTECT FROM FREEZE. Tri-River order: CH-6003 36 pails, \$4,032.00, marked PROTECT FROM FREEZE. Both due January 20. Nothing is due from Miami Valley, so no order there. All vendors together: \$76,741.40.
   - The work **agrees**
5. Shorts: Flaked Oats MF-1101 is out now, 31 bags owed, and the closed-short PO brings nothing, so the next stock is the new order on January 27. Citra HP-2003 has 20 foils net at 16.8 a week, out about January 20, and 48 land on the revised January 23 date. German Pilsner MI-1201 has 64 bags net at 35.2 a week, out about January 24, and 200 land February 2, although its position is above reorder point.
   - The work **agrees**
6. Lots at risk (quantity left at cutoff): Caramel 120L 52-bag lot, about 32 bags at March 30; Saaz 26-foil lot, about 9 foils at March 21; Belgian Saison yeast 17-brick lot, about 7 bricks at March 7; Flaked Barley 15-bag lot, about 6 bags at February 2.
   - The work **agrees**
7. Off sale, seven lots: QA hold YN-3001 40 and MI-1204 12; damaged MB-1003 14 and HP-2001 3; past cutoff though still status OK: MB-1005 18 (best-by 2/27/26), HP-2009 8 (3/31/26) and CH-6003 5 (2/20/26).
   - The work **agrees**
8. Status counts across 70 items: 19 ORDER, 2 PULL (MI-1205, MI-1207), 3 OVER (MB-1016, HP-2011, YN-3005), 2 RUN OUT (PK-5021, PK-5040), 44 OK. Adjusted usage examples: 2-Row 93.8 bags a week after removing the 240-bag opening fill; Flaked Oats 19.1 after dropping two out-of-stock weeks; PK-5022 6.2 with PK-5021 history added.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
