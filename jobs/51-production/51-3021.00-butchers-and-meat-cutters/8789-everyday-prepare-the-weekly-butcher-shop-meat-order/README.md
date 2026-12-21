# Prepare the weekly butcher shop meat order

[All jobs](../../../README.md) › [Production](../../README.md) › [Butchers and Meat Cutters](../README.md) › everyday assignment for O\*NET task 8789

> **O\*NET task:** Estimate requirements and order or requisition meat supplies to maintain inventories.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out a restaurant group's meat needs from requisitions, catering, counter sales and stock, then complete purchase orders to three vendors for two delivery days. |
|:---|:---|
| Employer (invented) | Millrace Hospitality, Eugene, OR |
| To hand over | Excel workbook with order worksheet and three purchase orders |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **10 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Millrace Hospitality chat: Butcher Shop Ordering**  
> Thursday, July 16, 2026
>
> **Jose Chapman, Butcher Shop Manager** (2:41 p.m.)  
> Good afternoon. Would you please prepare the meat order for the week of July 20? The cooler count was finished at 2:15 p.m., and the outlet requisitions, the catering event order, the counter sales file, the vendor prices and our ordering guide are in the folder with it.
>
> **Jose Chapman** (2:43 p.m.)  
> The order must carry us from tomorrow's issues through Sunday, July 26, and leave the Sunday-close stock shown in the guide. Please also read Jerry's message about today's shorts before you settle the pork, the brisket and the thighs.
>
> **Bernice Yang, Retail Counter Manager** (2:50 p.m.)  
> Good afternoon. For your counter estimate, tri-tip and St. Louis ribs will be on feature from Tuesday, July 21, through Sunday, July 26. Nothing is on feature this weekend.
>
> **Jerry Crabtree, Purchasing** (2:56 p.m.)  
> Please use the attached purchase order form, one for each vendor, with the first delivery on Monday, July 20, and the second on Thursday, July 23. The PO numbers are on the price sheets. I will send the orders to the vendors at noon tomorrow, once Jose has approved them.
>
> **Jose Chapman** (3:02 p.m.)  
> Thank you both. Kindly return one Excel workbook (.xlsx) with these sheets:
>
> 1. The order worksheet, with one line for each raw item: the requirement, usable stock on hand, open shipments, Sunday-close stock, vendor, and cases for each delivery. Please show how the requirement for each item was built up from the cuts, so that I can check it.
> 2. The completed purchase orders, one sheet per vendor, ready for my approval.
>
> I would appreciate having it by 10:00 a.m. on Friday, July 17.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [butcher\_shop\_ordering\_guide.docx](inputs/butcher_shop_ordering_guide.docx) · Word document, 39 KB
- [catering\_event\_order\_C-2607-18.pdf](inputs/catering_event_order_C-2607-18.pdf) · PDF, 3 KB
- [cooler\_count\_2026-07-16.xlsx](inputs/cooler_count_2026-07-16.xlsx) · Excel workbook, 10 KB
- [counter\_sales\_0512-0715.csv](inputs/counter_sales_0512-0715.csv) · CSV table, 38 KB
- [meat\_po\_form.xlsx](inputs/meat_po_form.xlsx) · Excel workbook, 8 KB
- [outlet\_requisitions\_wk0720.xlsx](inputs/outlet_requisitions_wk0720.xlsx) · Excel workbook, 16 KB
- [vendor\_prices\_wk0720.xlsx](inputs/vendor_prices_wk0720.xlsx) · Excel workbook, 9 KB
- [vendor\_shorts\_2026-07-16.eml](inputs/vendor_shorts_2026-07-16.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Meat\_Order\_Week\_of\_2026-07-20.xlsx](output/Meat_Order_Week_of_2026-07-20.xlsx) · Excel workbook, 57 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Good morning Jose. The meat order for the week of July 20 is ready: one workbook with the order worksheet, the cut-by-cut build-up and three purchase orders. It comes to 154 cases, about 7,258 lb and \$42,160.61, and every delivery meets its vendor's minimum.
>
> | PO | Vendor | Mon 7/20 cases | Thu 7/23 cases | Est. amount |
> |---|---|---|---|---|
> | 26-0741 | Tualatin | 40 | 16 | \$24,839.71 |
> | 26-0742 | Norwest | 37 | 23 | \$11,493.15 |
> | 26-0743 | Long Tom | 14 | 24 | \$5,827.75 |
>
> **Please check before Jerry sends at noon**
> 1. **Strip loin:** I left out the 66.8 lb HOLD case. The 66.2 lb sealed case I did count is from the same lot, TP 0615-12, so please check its bags. If it is bad, raise strip loin from 4 cases to 5. You would also be about 57 lb raw short this weekend.
> 2. **Friday's back-orders:** I counted 2 cases of pork butt and 3 cases of thighs as arriving today. If either does not come, the weekend is short on that item. Add 2 cases of butts or 3 of thighs to Monday.
>
> **Jerry's shorts**
> - **Brisket:** The 2 cancelled cases are not counted as coming, so the 12 cases on the new order cover them.
>
> **This weekend**
> - **Ground beef:** Chuck roll lasts until Monday only if the 41.8 lb of frozen lean trim goes into this weekend's grind.
> - **Tenderloin:** It is very close, with about 4 lb left on Sunday night.
>
> **How I read the guide**
> - **Counter averages:** Where an item had a feature week, I went back one more ordinary week to keep four in the average. Using only the remaining three gives the same cases.
> - **Vendors:** I passed over some cheaper Norwest quotes that miss your specification: Select strip loin and brisket, breast with added solution, and frozen thighs.
>
> **Using the workbook**
> - **Changing cases:** Overtype the yellow case figures on the order worksheet and the purchase orders will follow. Please have Jerry send the orders as PDFs, because the sheets are linked.
> - **Left for you:** "Prepared by" and "Approved by" are blank. I added the HOLD case pick-up to Tualatin's instructions.
> - **Turkey breasts:** The two in the freezer are not on the guide. The count sheet says to ask Bernice whether the counter wants them.
>
> The workbook is `output/Meat_Order_Week_of_2026-07-20.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, vendor choices, prices and delivery splits follow the shop's guide, and the purchase orders are ready to approve. The note about use-by dates is slightly off, but the chicken is still used in date and no order changes.
- **Nothing** (counts). I recalculated the quantities, vendor choices, cases and purchase orders from the source files and they agree. The use-by note is slightly loose, but the chicken is still used by its date, so no order changes.
- **Nothing**. Quantities, vendors, prices and purchase orders match the source files and ordering guide. The one wrong note is harmless: the chicken and wings are used on their use-by date, still in time, so no order changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Notes on the order worksheet say the whole chickens and wings on hand are used up before their July 21 use-by date. The worksheet's own daily figures show the last 17.6 lb of chicken and 4.6 lb of wings are used on July 21 itself. *(fact or figure)*

The verdict: The order is right throughout: quantities, vendors, prices, delivery split and totals all match the source files, and the purchase orders are ready to approve. The only slip is a note saying some poultry is used before its use-by date, when it is used on that day.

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
| What it does best | Every case count traces back through yields, stock, trim and daily demand, and the purchase orders tie exactly to the worksheet. | Every case count traces back through live formulas to cuts, yields, stock and counter sales, and the purchase orders match the worksheet. | Every case count traces back through yields, counter averages and stock to the source files, and the purchase orders match the worksheet exactly. |
| What holds it back | Notes say chicken and wings are used up before their July 21 use-by date, though the last pounds go out that day. | The worksheet is wide and dense, and its note on chicken and wing use-by dates is slightly loose. | Notes say chicken and wings are used up before the July 21 use-by date, when the last pounds are used that day. |
| Why this grade | The order is right and ready to approve. It avoids the traps in holiday weeks, cancelled brisket, off-spec cheap meat and spoiled stock, and flags weekend risks most butchers would miss. The only slip is a harmless note. | The order quantities, vendors and delivery splits are right, including the tricky shorts, spoiled case, feature sales and ground beef trim. It also checks weekend stock and flags a suspect lot. The manager could approve it as is. | The order follows the shop's guide: right vendors, right delivery splits, spoiled and cancelled stock left out. It also checks that stock lasts the weekend and flags a suspect strip loin case. The manager could approve it as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Quantities, suppliers, prices and order forms match the source files and the shop's rules. The one fault affects only a fallback if Friday's confirmed deliveries fail, and the worksheet visibly shows Thursday's cases dropping.
- **Nothing** (the middle answer). I recalculated every item's requirement and checked cases, vendors and prices; all are right, and the purchase orders are ready to approve. The one faulty tip matters only if deliveries the vendors already confirmed fail to arrive.
- **Nothing**. I recalculated the requirements for every item and they match; vendors, prices and purchase orders are right. The one flaw affects only a fallback step, if deliveries already confirmed for Friday fail to arrive.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the message and add a sheet note: if Friday's pork or thighs fail, set that open shipment to zero; check Monday rises and Thursday stays at 13 and 10.
- **10 minutes** (counts). Rewrite the back-order instruction in the message and sheet notes: zero the missing open shipment, then check Monday rises to 6 cases while Thursday stays at 13 butts or 10 thighs.
- **10 minutes**. Reword the message and worksheet notes: if Friday's delivery fails, set that item's open shipment to zero; check this gives 6 Monday cases with Thursday unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The message says to add 2 cases of pork butt or 3 of thighs to Monday if Friday's back-orders fail. Typing that in cuts Thursday by the same number, so nothing extra is ordered. The open shipment must be set to zero, or Thursday held. *(does not work)*

The verdict: The order is right as delivered: quantities, vendors, prices and all three purchase orders check out. But the backup step for a missed Friday pork or thigh delivery adds nothing to the order when followed, and the sheet gives no warning.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | The case counts, vendors and delivery split are right for all 17 items, and each traces back cut by cut to the requisitions and counter sales. | Every case count, vendor choice and delivery split matches an independent rebuild from the source files, with each requirement traceable cut by cut. | Every case count is right and traces back through daily demand, yields, trim and vendor specification, with purchase orders ready to approve. |
| What holds it back | The backup advice for a failed Friday back-order does not work as written, because adding Monday cases quietly cuts Thursday by the same number. | The fallback for failed back-orders doesn't work as typed: raising Monday's cases automatically cuts Thursday's, so nothing extra gets ordered. | The backup advice for failed Friday deliveries does not work in the sheet: raising Monday's cases silently cuts Thursday's by the same number. |
| Why this grade | The order is correct and ready to approve, with sound warnings about spoiled strip loin and tight weekend stock. The one real fault is a backup instruction, needed only if confirmed shipments fail to arrive. | The order is correct on all 17 items and the purchase orders are ready to approve. It also flags the suspect strip loin case. The one real fault affects only a backup plan for confirmed shipments. | The order is correct and can be sent as it stands, avoiding traps on holiday weeks, spoiled stock and off-specification bargains. The one real fault matters only if a confirmed Friday delivery fails. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 17 items from inputs/ in code (requisitions, catering, counter averages, finished cuts, yields, stock, open shipments, close stock): every requirement and every Monday/Thursday case count matches.
- Counter estimate: holiday and feature weeks excluded correctly, feature-week figures used for tri-tip and ribs. Using three weeks instead of four gives the same cases, as the message claims.
- Catering: 252 portions gives 100.96 lb tri-tip and 87.5 lb thighs trimmed, plus 12 lb bacon, all issued on Friday. Correct.
- Ground beef: 781.2 lb grind, 246.6 lb trim (31.6%), 562.7 lb chuck roll. Correct.
- Vendor choice, specs, prices, item numbers, PO numbers, terms and minimums checked against the price sheets: all correct.
- PO totals \$24,839.71, \$11,493.15 and \$5,827.75, total \$42,160.61, 154 cases: correct and tied to the worksheet.
- HOLD strip loin excluded. Cancelled brisket not counted as open. Friday butts (132 lb) and thighs (120 lb) counted as open. All correct.
- Weekend cover figures and the strip loin advice (5 cases, about 57 lb short) recalculated: correct.
- Overtyped the yellow Monday cells as the message instructs for a missed back-order and recalculated in LibreOffice: the Thursday cases drop by the same number, so the total order does not rise.
- Viewed page images of the order worksheet, build-up, POs and vendor sheet: readable, nothing cut off.

Inspector 2:

- Rebuilt the whole order in code from the requisitions, sales file, event order, count, guide and price sheets: all 17 requirements, the 91 Monday and 63 Thursday cases, 7,258 lb and \$42,160.61 match.
- Counter estimate: the weeks used, the holiday, part-week and feature-week exclusions, and the feature weeks for tri-tip (Jun 1-7) and ribs (Jun 8-14) are right. A three-week average does give the same cases, as claimed.
- Catering: 252 portions, cooked yields of 78% and 72%, giving 100.96 lb tri-tip and 87.5 lb thighs trimmed, plus 12 lb bacon. Right.
- Ground beef: 781.2 lb grind, 246.6 lb trim (31.6%, under the 40% limit), 562.7 lb raw chuck roll. Right.
- Stock: the HOLD strip loin is excluded, Friday's 2 cases of butts and 3 of thighs are counted, and the cancelled brisket is not. Right.
- Vendor choice, item numbers, prices, case weights, PO numbers, terms, dates and delivery minimums match the price sheets.
- Weekend cover and use-by claims hold: tenderloin 4.35 lb left, chuck short without the frozen trim, strip loin about 57 lb short if the second case is bad.
- Followed the message's back-order instructions in the workbook and recalculated: the Thursday cases for butts and thighs dropped by the number added to Monday (see mistake).
- Viewed page images of the order worksheet, the build-up and the Tualatin PO: readable, with no clipped figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tualatin Packing, PO 26-0741. Monday 7/20 cases: ribeye roll 112A Choice 4, strip loin 180 4, tenderloin 189A 4, top butt 184 3, flap 185A 8, brisket 120 12, pork loin 412 1, pork butt 406 4. Thursday 7/23: pork loin 3, pork butt 13. Estimated total \$24,839.71 (Monday \$22,743.97, Thursday \$2,095.74) at average case weights.
   - The work **agrees**
2. Norwest Table Foodservice, PO 26-0742. Monday cases: tri-tip 185C 8, chuck roll 116A 8, St. Louis ribs 416A 4, bacon 15, wings 2. Thursday: ribs 17, wings 6. Estimated total \$11,493.15 (Monday \$9,109.95, Thursday \$2,383.20).
   - The work **agrees**
3. Long Tom Poultry & Lamb, PO 26-0743. Monday cases: whole chickens 3, breast 2, thighs 3, lamb rack 204C 6. Thursday: whole chickens 10, breast 4, thighs 10. Estimated total \$5,827.75 (Monday \$3,160.25, Thursday \$2,667.50). All three orders together: \$42,160.61, and every delivery is above its vendor minimum.
   - The work **agrees**
4. Raw requirement July 17 to 26, after finished cuts on hand and before Sunday-close stock, in lb: 112A 343.4, 180 268.0, 189A 306.7, 184 233.3, 185C 492.1, 185A 497.7, 120 1,115.5, 116A 562.7, 412 205.0, 416A 978.4, 406 1,611.0, bacon 298.9, whole chicken 830.0, breast 266.0, thighs 642.6, wings 455.0, lamb 135.6. Finished weight divided by the cutting yield in guide Table 1.
   - The work **agrees**
5. Ground beef: 781.2 lb of grind is needed after patties on hand. Lean trim from the period's cutting gives about 204.8 lb and frozen trim 41.8 lb (31.6 percent of the grind, under the 40 percent limit). The remaining 534.6 lb at 95 percent yield needs 562.7 lb of chuck roll.
   - The work **agrees**
6. Usable stock: the 66.8 lb strip loin case on HOLD is left out, so strip on hand is 93.0 lb. Open shipments counted are 132 lb pork butt and 120 lb thighs due Friday 7/17. The cancelled brisket is not counted.
   - The work **agrees**
7. Catering C-2607-18, 240 guests plus 5 percent is 252 portions. Tri-tip: 78.75 lb cooked, 101.0 lb trimmed, 132.8 lb raw. Thighs: 63.0 lb cooked, 87.5 lb trimmed, 93.1 lb raw. Bacon 12 lb.
   - The work **agrees**
8. Counter estimate: featured tri-tip 101.1 lb (week of June 1) and featured ribs 103.8 lb (week of June 8) for July 20 to 26. Other items, and July 17 to 19, use the average of the last four ordinary weeks without a feature. Bulk ground beef, for example, is 66.7 lb for July 17 to 19 and 106.0 lb for July 20 to 26, averaged over the weeks of June 1, June 8, June 22 and July 6.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
