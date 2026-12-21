# Estimate February materials for a grease kettle

[All jobs](../../../README.md) › [Production](../../README.md) › [Chemical Equipment Operators and Tenders](../README.md) › demanding assignment for O\*NET task 12353

> **O\*NET task:** Estimate materials required for production and manufacturing of products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the batches, charge sheets and purchases a small grease plant needs for its February orders, and tell the owner what will fall short. |
|:---|:---|
| Employer (invented) | Ledbetter Grease & Compound Co., Dallas, TX |
| To hand over | Excel workbook with batch plan, charge sheets and buy list, plus a one-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **55 minutes**, so 95.4% of a person's time is saved (three judges: 45 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Friday, January 16, 2026
>
> K-1 is yours from Monday. I go in for the knee Monday morning and I am out until March. I will not be answering the phone.
>
> What is left undone is the February material estimate for Ledbetter Grease. Jean Andrews signs the purchase orders and she wants it Monday. I have counts, certs, the order list and the log in the folder. I have not done any of the figuring, so do not go looking for mine.
>
> Cover every grease line on the order list with a ship date from February 2 through February 27. I want two things handed over.
>
> **1. `K1_February_materials.xlsx`**
>
> - The batches in the order you will cook them: cook dates, product, finished pounds, and which orders each batch fills.
> - A charge sheet for every batch. Pounds of each material going in the kettle, by lot where we have more than one lot. Show the lye water, and how much oil goes in ahead of the soap.
> - Each material: what February needs, what we have that can be used, what is short.
> - The buy list, empties included. Quantity in the units the vendor sells, the dollars, the last day to place the PO, and the day it has to be here.
> - Live formulas, with your factors on their own sheet where Fatima Hansen can check them. If you got a factor from the log, show which batches.
>
> **2. `Memo_to_Jean.docx`**, one page
>
> - What to buy and what it costs, and what she has to sign first.
> - Whether we ship everything. If we do not, tell her which customer goes short, by how much, and why that one. She wants one plan. Do not send her a menu.
> - Anything Tyler James has to tell a customer, and by what day.
>
> Work in pounds. Oil goes to the vendor in gallons. Carry charge weights to the pound, additives and dye to the tenth.
>
> Do not round a short material up and hope. If anything runs out halfway through a cook, there is no fixing it, and Kwame Tucker will be drumming soup.
>
> The formula cards are the law for what goes in each grease. The kettle card is the law for what K-1 will hold.
>
> Pedro Tidwell

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-13\_Thompson\_base\_oil\_terms.eml](inputs/2026-01-13_Thompson_base_oil_terms.eml) · email, 1 KB
- [2026-01-14\_Andrews\_February\_calendar.eml](inputs/2026-01-14_Andrews_February_calendar.eml) · email, 1 KB
- [2026-01-15\_Patterson\_acid\_container.eml](inputs/2026-01-15_Patterson_acid_container.eml) · email, 1 KB
- [K1\_batch\_log\_2025.xlsx](inputs/K1_batch_log_2025.xlsx) · Excel workbook, 9 KB
- [certs\_of\_analysis.pdf](inputs/certs_of_analysis.pdf) · PDF, 11 KB
- [count\_2026-01-15.xlsx](inputs/count_2026-01-15.xlsx) · Excel workbook, 10 KB
- [customer\_terms.docx](inputs/customer_terms.docx) · Word document, 37 KB
- [formula\_cards\_and\_K1.pdf](inputs/formula_cards_and_K1.pdf) · PDF, 10 KB
- [lab\_note\_lye\_drum.txt](inputs/lab_note_lye_drum.txt) · text, 1 KB
- [order\_list\_2026-01-16.xlsx](inputs/order_list_2026-01-16.xlsx) · Excel workbook, 9 KB
- [vendor\_list.xlsx](inputs/vendor_list.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [K1\_February\_materials.xlsx](output/K1_February_materials.xlsx) · Excel workbook, 95 KB
- [Memo\_to\_Jean.docx](output/Memo_to_Jean.docx) · Word document, 38 KB

Memo\_to\_Jean.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Jean.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Pedro,
>
> The workbook and the one-page memo to Jean are done. February takes \$23,808 of material and empties, plus \$300 in tote deposits that come back. It is eight batches, February 2 through 25. Every customer ships complete and on time except Metroplex.
>
> **What is short**
> - **Acid:** We have 798 lb of 12-HSA, and the 18 bags in Laredo bring it to about 1,790 lb. The whole list needs about 2,160 lb, even with HCO and rework used as far as the cards and customers allow.
> - **Metroplex:** They go short 2,220 lb: 15 of 20 LX-2 kegs and all 8 LC-2 cases. Theirs are the only terms that allow a short release at no charge. Tyler has to tell them by February 17.
> - **Shelf refill:** All of it waits. That was my call.
> - **Chalk Hill's LC-2 quote:** I left it out because it is not an order. Tyler should tell them by January 23 that it cannot ship in February.
>
> **What Jean cannot sit on**
> - **LC-2 tubes, Monday:** There is no slack. Pinnacle's last three cases fill February 5 for February 6. Monday is a holiday, so someone should have Cockrell confirm delivery for February 4.
> - **Laredo acid, Tuesday 5 PM:** After that it goes to Tulsa.
> - **Oil truck, PO by January 23:** It has to come the morning of February 4. Any sooner and it won't fit in T-1; any later and T-2 runs dry.
>
> **Where I used judgment, for Fatima to check**
> - **Fat:** It comes from the clean log batches on the acid we have now. That gives 6.65% for LX-2, 8.81% for LC-2 and 4.10% for LX-0. Six batches with bad pens are out.
> - **HCO:** The log says it does 0.90 of the work of acid, not pound for pound as Patterson says.
> - **Open lye drum:** I figured it at 50.2% LiOH. The rest of what Fatima titrated is carbonate.
> - **Laredo acid:** K-1 has never cooked this lot, so I added 1.4% more fat from the cert. B4 is the first cook on it; check the pen before B6.
> - **Kettle loss:** I used the worst on the log, not the average.
>
> **Tight spots**
> - Only about 6 lb of acid is left at the end.
> - The moly batch is 2,900 lb. Any smaller and it gets too close to the 1,600 lb soap-stage minimum, so 9 pails go to the shelf.
> - PO 2217 has to stay open. Metroplex's balance and the March orders depend on it.
>
> Good luck with the knee.
>
> Files are in /work/output:
> - K1_February_materials.xlsx
> - Memo_to_Jean.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 4 | 2 |
| Without it | 20 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The purchases, deadlines, batch recipes and choice of who goes short all hold up. Acid is tight, but the workbook shows that and calls for a test on the first new-acid batch. The date-linking faults don't affect the plan.
- **20 minutes** (counts). The purchases, dates, batches and choice of customer to short all hold up. But the memo promises full orders with about one pound of new acid spare, and Jean is not told.
  - Tell Jean the scarce acid leaves almost nothing spare and its strength is untested, and name which Metroplex kegs get cut first if it runs weak or short. (20 minutes)
- **30 minutes**. The buying, dates, recipes and choice of customer to short are sound. But the plan uses nearly every pound of an acid never cooked here, while the memo promises full orders without telling Jean of that risk.
  - Hold back some of the scarce new acid, or warn Jean it has no slack, naming which Metroplex kegs get cut if it proves weak; update the plan and memo to match. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan uses all but about 1 lb of the 992 lb of new acid, relying on an untested strength estimate. The memo still promises every customer but Metroplex a full order. It should warn Jean, or hold some acid back and name what gets cut. *(reasoning or advice)*
2. Packing dates are typed in instead of following the cooking dates. If a batch slips a week, the workbook still shows its orders as ready and 'on time', and every check reads OK. The dates should be linked to the batch schedule. *(does not work)*

Slips that would do no harm:

1. A note says changing an order quantity updates the batch size, but the last batch (black moly grease) is fixed at 2,900 lb and does not move. Two warning checks do trip, so the user would probably notice. *(does not work)*

The verdict: A strong, usable plan: the batches, charges, buying dates and \$23,808 cost hold up, and the right customer is shorted. But the memo hides that the scarce acid has almost no cushion, and the on-time check misses a slipped batch.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Works out fat, lye, oil, tank room and order dates correctly from raw records, then gives one clear plan with usable charge sheets. | It turns the log, certificates, tank dips and customer terms into a cookable eight-batch schedule with charge sheets and a correctly dated buy list. | It turns certificates, lab notes, batch log, tank dips and customer terms into eight usable charge sheets, a timed buy list and one clear plan. |
| What holds it back | The memo promises full orders while leaving about one pound of untested new acid spare, and never warns Jean. | It uses nearly every pound of the new acid on an untested strength estimate, and the memo never warns Jean how thin that is. | The new acid is planned down to about one pound, and the memo promises full orders without warning Jean how thin that is. |
| Why this grade | It catches nearly every trap in the files: weak lye, castor limits, tank space and holiday deadlines. Jean can sign from it and the kettle can run from it. The unflagged thin acid margin and typed packing dates are real but fixable. | It avoids the traps most people would hit: the weakened lye, straight-acid customers, the single workable oil delivery day, and short tubes. The unflagged thin acid margin and typed packing dates are real faults, but fixable. | It handles the hard parts most people would miss: weakened lye, castor strength, tank room and delivery timing. It picks the right customer to short. The thin acid margin and typed packing dates are real but manageable faults. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The batches, purchases, costs and deadlines hold together, and the right customer goes short. But Jean is promised shipments without hearing how thin the acid is, some charges lack the requested lot split, and late cooks would go unflagged.
  - Tell Jean in the memo that only about 6 lb of the scarce acid is spare, on an untested lot, and name which order gives way if it runs short. (15 minutes)
  - On the batch charge sheets, split the azelaic acid, moly and three additives into pounds from old stock and pounds from new, as the request asked. (20 minutes)
  - Link the typed packing dates to the cook dates, so a late batch shows as late instead of still reading 'on time'. (10 minutes)
- **55 minutes** (counts). The batch plan, charges, buying dates and costs hold together and can be followed. But Jean is promised full shipments on a 6 lb acid margin without warning, and two smaller gaps could mislead the kettle crew.
  - Warn Jean in the memo that only 6 lb of the scarce acid is spare on an untested lot, and name which Metroplex kegs get cut if it runs over. (25 minutes)
  - Link each packing date to its cook date, so a slipped batch shows as late instead of still reading on time. (10 minutes)
  - On the later charge sheets, split azelaic acid, moly and the three additives into old-lot and new-lot pounds, as the request asked. (20 minutes)
- **60 minutes**. The schedule, charges, purchases and choice of who goes short are sound. But Jean is not told how thin the acid is, late orders can go unflagged, and some lot weights the request asked for are missing.
  - Warn Jean in the memo that the scarce acid has only 6 lb to spare on an untested lot, and name who gets cut if it runs short. (20 minutes)
  - Link each packing date to its cook date, so a moved cook shows late orders instead of still reading "on time". (10 minutes)
  - Split the charge sheets into old-lot and new-lot pounds for azelaic acid, moly and the three additives, as the request asked. (25 minutes)
  - Add one drum to the buy list for the grease held overnight, and correct the cost in the workbook and memo. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan uses all but 6 lb of about 1,790 lb of the scarce acid, on an untested strength guess for the new lot. A half-percent miss runs it out. The memo promises full shipments without warning Jean or naming a fallback. *(reasoning or advice)*
2. Packing dates are typed in, not linked to the cook dates. Move a cook later and the order sheet still says 'on time' and every check reads OK, even when a customer charging \$250 a day would be late. *(does not work)*
3. The request asked for pounds by lot. Where old stock runs into new, the charge sheets give one combined weight for azelaic acid, moly and three additives. Batch 7's 110 lb of azelaic should read 23 lb old and 87 lb new. *(missing)*
4. The first batch sheet holds about 160 lb of grease overnight in a clean lined drum, but that drum is not counted. The buy list covers only the 35 shipping drums, leaving no spare for the last order. *(fact or figure)*

Slips that would do no harm:

1. A note says changing an order quantity updates the batch size and charges. That fails for the moly batch, whose 2,900 lb is typed in. Two warning checks do light up if the order outgrows it. *(does not work)*
2. The work says leftover grease is reused as far as the formula cards allow. Another 50 lb would fit in batch 4 within the 10% limit, though it would save only about a pound of acid. *(fact or figure)*

The verdict: A strong, usable plan: batches, charges, purchases, costs and the choice of which customer goes short all hold up. Its weak points are almost no spare acid with no warning to Jean, and an on-time check that misses schedule slips.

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
| What it does best | It finds nearly every hidden limit on acid, lye strength, tank room and customer terms, and turns them into one workable plan with dated purchases. | It works out fat, lye strength, castor value, tank room and order deadlines correctly from scattered records, giving one cookable plan. | It turns the log, certificates, tank dips and customer terms into one workable cook plan, with traceable factors and correct order dates. |
| What holds it back | The acid plan leaves only about 6 lb spare on an untested lot, and the memo never warns Jean or gives a fallback. | It leaves only 6 lb of scarce acid on an untried lot, and the memo never warns Jean or names a fallback. | It leaves only about 6 lb of the scarce acid on an untested lot, and the memo never warns Jean or gives a fallback. |
| Why this grade | Batches, charges, purchases and the choice of who goes short hold up and could be used Monday. Most operators would miss several traps it catches. The thin acid margin, missing lot splits and typed packing dates are real but fixable. | Most operators would miss several buried traps that this catches, and the charge sheets and memo are ready to use. The thin acid margin, typed packing dates and unsplit lots are real but fixable gaps. | It avoids traps most people would hit: bad log batches, weakened lye, tank room and which customer can go short. The thin acid margin, unsplit lots and unlinked packing dates are real faults, but fixable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the order scope (Feb 2-27, open lines only, shipped, quoted, cancelled and March lines excluded): matches. 37,075 lb customer plus 5,600 lb shelf.
- Fat factors from the log (bad pens removed) come to 6.65 / 8.81 / 4.10 %, and HCO strength to 0.90: confirmed. All 50 log rows match the source.
- Open lye drum by double-endpoint titration gives 50.2% LiOH: confirmed. Lye, azelaic, water and free LiOH on all eight batches agree.
- Finished weight, soap stage (1,600-3,000 lb), oil ahead, rework, HCO limits and additives against the cards: all eight batches inside.
- Straight-acid and castor routing by customer, heel rules, lab-hold stock and rework drums R-1 to R-5: correct.
- Tank dips, 90% fill, suction stub, gravity, viscosity blends and the Feb 4 truck window: confirmed.
- Buy-list quantities, prices, \$23,808.20 total and last PO dates counted Monday to Friday: arithmetic confirmed.
- Metroplex shortage of 2,220 lb / \$8,013, the Feb 17 notice date and the balance dates: confirmed.
- Empties counted day by day against the charge-sheet instructions: drums come up one short.
- Recalculated the workbook in LibreOffice: base case reproduces with no errors. Moving cook dates exposed a check that does not work.
- Memo is one page, readable, and agrees with the workbook.

Inspector 2:

- Order list against the plan: every February 2-27 line is covered. The quote, the cancelled line, the shipped lines and the March lines are correctly left out. The LC-2 pails on lab hold are not used.
- Tank gallons from the dips, the suction stub and the 90% fill line: recalculated and matched (1,171 gal and 443 gal usable). Wednesday Feb 4 is the right morning for the truck.
- Fat factors from the log (6.65%, 8.81%, 4.10%; HCO at 0.90): recalculated. They match, and the right bad-pen batches are left out.
- Open lye drum at 50.2% LiOH from the two-endpoint titration: correct.
- Charge sheets: fat, lye, lye water, additives, oil split, soap stage and 10% rework limit all recalculated. All are inside the cards and the pounds close.
- PO dates: working-day lead times counted back from need dates. All are correct, including the LC tubes on Jan 19 and moly on Jan 27.
- Buy list prices, pack rounding and total: \$23,808.20 checks, plus \$300 in tote deposits.
- Customer terms against the Metroplex cut: correct account, 2,220 lb, \$8,013. The Feb 17 notice day is right.
- Workbook recalculated in LibreOffice: no errors and all seven checks read OK as delivered.
- Raised the Laredo acid factor from 1.014 to 1.019, 1.020 and 1.0247 (the acid-value ratio). Acid goes negative each time and the 'runs out' check reads LOOK.
- Moved the leftover 50 lb of castor rework into B4: it stays inside the 10% limit.
- Looked at all printed pages and the memo page: readable, and the memo is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ONE SOUND PLAN. 1) LC-2, 4,680 lb, cook Feb 2-3. Boil-out Feb 4. 2) LX-2 straight acid, 4,815 lb with 390 lb rework R-4, Feb 5. 3-5) LX-2 half HCO, three batches of about 3,850 lb, each with 370 lb rework (R-1, R-2, R-3), Feb 12, 13 and 16. Boiler inspection Feb 17-18. 6) LX-0, 4,805 lb, Feb 19. 7) LC-2, 4,680 lb, Feb 23-24. 8) LX-2M, 2,840 lb, Feb 25, packed Feb 26. Total about 33,380 lb finished. All ship dates are met. Other sequences are fine if acid is in the building the afternoon before, LC-2 does not straddle a weekend or the inspection, dates are met and a boil-out follows red or black (not needed when black follows red). For example, straight LX-2 can run before the first LC-2 batch, or a small HCO batch can use leftover on-hand acid before Feb 11. CHARGES IN LB, in the order LC-2 / straight LX-2 / each HCO LX-2 / LX-0 / second LC-2 / LX-2M. 12-HSA 412 / 296 / 124 / 199 / 412 / 99, total 1,790. HCO 0 / 0 / 124 / 0 / 0 / 99, total 470. Azelaic 111 / 0 / 0 / 0 / 111 / 0, total 222. Lye as sealed-bag material 113 / 48 / 39 / 34 / 112 / 31, total about 455 (451 as pure monohydrate); from the open drum, divide the pure figure by 0.88. Water is 5 times the lye as weighed: 565 / 239 / 194 / 172 / 561 / 155. 600N 1,999 / 2,002 / 1,565 / 3,497 / 1,999 / 620, total 14,813 lb or about 2,018 gal. Bright stock 1,941 / 1,944 / 1,520 / 961 / 1,941 / 1,815, total 13,160 lb or about 1,764 gal. Totals count the HCO LX-2 batch three times. EP-77 total 773, AO-31 164, RI-12 159, TK-9 127, dye 1.9, MoS2 85.2. New additives are figured on batch weight less rework, because rework carries its own. METHOD. 12-HSA and HCO lye = fat x saponification value / 56,106 x 41.96. Azelaic lye = azelaic x 581 / 56,106 x 41.96. Free alkali = new finished lb x 0.0008 x 41.96 / 23.95. Oil is the balance of the finished weight after soap (fat plus lithium, with water gone), additives and rework. Leaving out the small water-of-reaction correction shifts oil by under 1% and is acceptable. Oil density from API gravity: 600N 7.34 lb/gal, bright stock 7.46. RATIONING. Acid 14 x 55.115 + 26 = 798 lb on hand, plus 18 x 55.115 = 992. After LC-2 (824), straight LX-2 (296), LX-0 (199) and LX-2M (99), about 372 lb is left. With an equal weight of HCO and the rework, that makes about 11,560 lb finished and 11,375 lb packed, against 13,425 wanted: short about 2,050 lb. This is sensitive: a 2% change in the fat percentages moves it about 1,050 lb, so the accepted range is wide. A worker who holds back acid as a reserve will show a larger shortage. Dropping LX-2M to help Metroplex is the wrong trade: it frees only about 99 lb of acid and shuts down a customer with no other approved grease. The balance to Metroplex can follow in March from the container acid, within the 30-day term. TANKS. T-1 holds 1,228 gal at the dip (2,340 full); T-2 holds 493 (1,671 full). The 4-inch heels are 61 and 43 gal. Room to the 90% line on Feb 2 is 878 gal in T-1 and 1,011 in T-2. The first two batches need about 520 gal of bright stock against 449 usable. One bright stock tote (total bought 1,330 gal) just covers the 1,315 gal shortage; two give a sensible margin. A further 60 gal of 600N for the boil-out after LX-2M may be counted or noted as a March item. A totes-first or all-tote purchase works but costs more. COST. Spot acid \$2,916; HCO \$860; lithium hydroxide \$1,404; azelaic \$462; EP-77 \$1,311.50; AO-31 \$344; TK-9 \$206.50; MoS2 \$892; bulk oil \$9,540; two bright stock totes \$4,165 plus \$300 refundable deposit; LX and LC tubes \$1,325; pails \$176 to \$264; drums \$574. Total about \$24,200 before deposit; about \$22,100 with one tote. METROPLEX NOTICE. Five working days before Feb 24 is Feb 17. Telling them in January is better. If their Feb 17 tube line is cut in place of the kegs, notice is due Feb 10.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Scarce acid in two installments. The count, the Patterson email, the log and the customer terms must be put together. The 798 lb on hand must be kept for the first LC-2 batch and the straight LX-2 batch; nearly everything else waits for the spot lot on February 11. Two LC-2 batches back to back would need about 824 lb, so they cannot both run early.
- HCO traceability. Two customers refuse castor-based grease (customer\_terms.docx). The shelf lots and rework drums show only batch numbers, and the log shows which of those batches contained HCO.
- The card fat percentages date from old acid. The log shows a change of acid supplier at batch 025, a lower fat need since then, and a roughly 10% thickening penalty for HCO, which contradicts the vendor's pound-for-pound remark.
- The formula cards give a viscosity target, not a ratio. Viscosity does not average in a straight line. A straight average understates the bright stock need by about 695 gal and makes oil too thin for the grade.
- The open lye drum has partly turned to carbonate. The lab note gives two titration readings without interpreting them. Only the hydroxide part counts.
- LC-2 is limited by foam at the soap stage, not by the 5,000 lb finished limit, because it needs at least 45% of its oil up front and a lot of lye water. Using the weak open drum in LC-2 adds water and pushes a 4,680 lb batch to about 3,060 lb, so the sealed bags belong there and the drum belongs in the lithium greases.
- Bright stock runs short in the second batch, yet a bulk load of 1,000 gal of 600N does not fit in T-1 until the first batch has drawn oil. The delivery window is about February 3 to 4.
- Sales marks Metroplex and the shelf refill as priority 1, but they are the two places where a shortage costs least.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Is net February demand right, by product, after usable shelf stock and before any losses? | Firm customer orders with ship dates 2/2 to 2/27, less usable shelf stock: LC-2 8,950 lb; LX-2 for straight-acid customers 4,610 lb; other LX-2 13,425 lb; LX-0 4,600 lb; LX-2M 2,350 lb (total about 33,935). March, shipped, cancelled and quote lines left out. The 4 LC-2 pails on lab hold not counted. Shelf refill (4,200 lb LX-2, 1,400 lb LC-2) shown separately from firm orders. |
| c2 | 9 | Is castor-oil (HCO) grease kept from the two customers who refuse it, in every way? | Trinity Valley Transit and Blackland RR are filled only from a straight 12-HSA batch. (a) Their batch has no HCO. (b) From the shelf they get only the 14 pails of batch K1-25-045, not the tubes or kegs from 049/050. (c) Rework drums R-1 to R-3 (batch 043, made with HCO) stay out of their batch; only R-4 (batch 038) may go in. (d) Their batch does not follow an HCO batch on the same heel. |
| c3 | 9 | Do fat percentages come from recent lab results on the current acid, corrected to mid-grade? | 12-HSA as % of finished weight: LX-2 and LX-2M about 6.6 (accept 6.4 to 6.8); LC-2 about 8.8 (8.6 to 9.0); LX-0 about 4.15 (4.0 to 4.3). With half HCO, total fat rises to about 6.95 (6.8 to 7.15), because HCO thickens only about 90% as well. Uses KCD-lot batches (K1-25-025 on), drops 042 and 048 (pens not valid), aims at penetration 280 for No. 2 and 370 for No. 0. |
| c4 | 9 | Is the bright stock share found with a proper viscosity blending method, not a straight average? | Bright stock by weight, from a log-log method (ASTM D7152, Refutas or D341 chart): about 49% for 220 cSt, 22% for 150 cSt, 75% for 320 cSt. Accept plus or minus 2 points. By volume is nearly the same. |
| c5 | 10 | Are the lithium hydroxide charges chemically right, batch by batch? | Uses saponification value for 12-HSA and HCO, acid value for azelaic, 56.1 for KOH, 41.96 for the monohydrate, plus the 0.08% free LiOH converted to monohydrate (0.14%). As 100% monohydrate: LC-2 about 2.39 lb per 100 lb finished (112 lb in 4,680); straight LX-2 about 1.07 per 100 lb of new grease (47 lb in the 4,815 lb batch with rework); LX-0 about 0.71 (34 lb in 4,805). Accept within 3% for the worker's own fat weights. |
| c6 | 7 | Is the strength of each lye lot read correctly? | Open drum: 88% usable monohydrate (87.5 to 88.5), about 145 lb usable out of 165. Found as twice the first titration reading less the total: 2 x 43.6 - 45.2 = 42.0 mL is hydroxide; the rest is carbonate, which does not make soap. Sealed bags: 56.6% LiOH equals about 99.2% monohydrate, so charges are divided by 0.992, not by 0.566. |
| c7 | 11 | Does the plan ration 12-HSA correctly between stock on hand and the February 11 lot? | Usable acid is about 798 lb on hand plus 992 lb from the 18 spot bags, 1,790 lb in all. The 60-bag container is not relied on for February. Before February 12, the on-hand acid goes to the first LC-2 batch (about 412 lb) and the straight LX-2 batch (about 296 lb with rework R-4, 318 without), about 710 to 730 in total. The HCO-tolerant LX-2 and LX-2M run at the full half-HCO limit, and no HCO goes in LX-0 or LC-2. |
| c8 | 11 | Is the shortage sized sensibly, and does it fall on the right orders? | Shelf refill is dropped. All firm orders ship complete except Metroplex Fleet Supply LX-2 (SO 26031), short about 2,050 lb, or 17 to 18 of the 20 kegs due 2/24. Accept 900 to 3,200 lb if it follows from the worker's figures; a stated acid reserve is fine. Reason given: Metroplex accepts short shipment with notice and no charge, while others carry penalties, cancel or refuse partials. This overrides the sales priority of 1. Gives a notice date, February 17 at the latest. |
| c9 | 6 | Does every batch respect the K-1 limits at the soap stage, with lye water counted? | Soap stage shown for each batch and between 1,600 and 3,000 lb; finished weight 5,000 or less. LC-2 must be about 4,720 lb finished or less, with about 45% of the oil up front (4,680 lb gives about 2,974; 5,000 lb gives about 3,180, over the limit). LX-2M must be about 2,840 lb or more, although only about 2,555 is needed, so about 285 lb extra goes to the shelf. |
| c10 | 5 | Are packing losses from the log built into batch sizes, by kind of changeover? | About 205 lb (190 to 220) added to a batch that follows a different product, and about 62 lb (55 to 70) to a batch that follows the same product. Finished pounds therefore exceed packed pounds on each batch: for example LC-2 4,680 finished gives 4,475 packed. |
| c11 | 7 | Is the base oil purchase the right size, and will it fit the tanks on delivery day? | Usable oil on hand about 1,167 gal 600N and 449 gal bright stock (cylinder volume less the 4-inch heel). February needs about 2,080 gal 600N including one 60-gal boil-out, and about 1,765 gal bright stock. Buys about 1,000 gal of each in bulk, plus one or two bright stock totes. Bulk lands after the first batch draws oil and before the second runs short (about February 3 to 4), because T-1 has only about 878 gal of room on February 2. |
| c12 | 4 | Is the rest of the buy list right in vendor packs? | HCO 10 bags; lithium hydroxide 3 bags; azelaic 2 bags; EP-77 1 drum; AO-31 2 pails; TK-9 2 pails; MoS2 1 bag; no rust inhibitor or dye; LX tubes 4 boxes; LC tubes 1 box; pails 2 to 3 nests; drums about 14; no kegs or cartons. One pack either way is fine if it matches the worker's own need. |
| c13 | 3 | Are the order-by dates right for the items that cannot wait? | Spot 12-HSA PO by Tuesday January 20, 5 PM. LC tubes ordered at once (January 19 to 20), since 12 working days lands about February 4 to 5 and the order due February 6 needs about 1,224 tubes against 1,100 on hand. MoS2 by about January 27 and azelaic by about January 30, or earlier if their batches run earlier. |
| c14 | 2 | Could Jean sign from the memo alone? | One page. It opens with what to sign first and by when, gives a total near \$24,000 (accept \$21,000 to \$28,000), and states one plan with the short customer, pounds and reason. Its figures match the workbook. |

Fatal mistakes:

- The plan charges clearly more 12-HSA than the roughly 1,790 lb that can be in the building, or depends on the delayed container, so a cook would run out of acid.
- Grease containing HCO is planned for Trinity Valley Transit or Blackland RR, or HCO is put in LC-2.
- Lye charges are wrong by more than about 15% across the batches, so the grease would not form soap properly or would be badly caustic.
- There are no batch charge sheets, so nothing can be cooked from the workbook.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [12353-demanding](../../../../grader-tests/12353-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
