# Calculate 28-day drug usage for Cycle 13

[All jobs](../../../README.md) › [Health support](../../README.md) › [Pharmacy Aides](../README.md) › everyday assignment for O\*NET task 2061

> **O\*NET task:** Calculate anticipated drug usage for a prescribed period.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how much of each of 115 drugs a residential-care pharmacy will use over 28 days, and how many whole packages to buy. |
|:---|:---|
| Employer (invented) | Gills Creek Residential Services, Columbia, SC |
| To hand over | Excel workbook with usage, controls and order detail tabs |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#pharmacy-cycle** · Thursday, November 19, 2026
>
> **Lorraine Wagner** 8:06 AM  
> Kyle, I need the Cycle 13 usage worksheet. Cycle 13 is Mon 12/7 through Sun 1/3. Anticipated usage for every item on the shelf count, usable on hand, and whole packages to order. Follow P-14 as written, including where it rounds.
>
> **Lorraine Wagner** 8:09 AM  
> One Excel file, C13_usage_worksheet.xlsx:
> 1. Usage and Controls tabs, same columns in the same order as Cycle 12, with the cycle columns moved up one (C12 scheduled, C13 scheduled).
> 2. A new Detail tab, one line per scheduled order: order number, resident, item, sig, days or doses counted, units for the cycle. It has to total to the other two tabs. Last cycle I could not trace the levetiracetam back to residents and it cost me an hour.
>
> **Lorraine Wagner** 8:11 AM  
> Where usage moved 20% or more from Cycle 12, the note names the resident and the order. "Increased use" is not a reason.
>
> **Dwight Brown** 8:20 AM  
> Maria's email from this morning has changes that are not in the export. I have verified all of them, so count them. They have no order numbers yet. Put "email 11/19" in that column.
>
> **Ann King** 8:24 AM  
> I key straight from PKGS TO ORDER, so whole numbers only, and leave the item numbers exactly as they are on the count. I'm ordering first thing Monday because there's no truck Thursday or Friday next week.
>
> **Lorraine Wagner** 8:27 AM  
> Then it's due to me by 10:00 tomorrow so I can check it before it goes to Ann. Live formulas, please, not pasted values, and it should print landscape.
>
> *Files: RxOrders_export_2026-11-18.csv, ShelfCount_2026-11-18.xlsx, OffCycle_log_C09-C11.csv, Order_changes_2026-11-19.eml, C12_usage_worksheet.xlsx, P-14_Cycle_Usage_Worksheet.pdf*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C12\_usage\_worksheet.xlsx](inputs/C12_usage_worksheet.xlsx) · Excel workbook, 24 KB
- [OffCycle\_log\_C09-C11.csv](inputs/OffCycle_log_C09-C11.csv) · CSV table, 32 KB
- [Order\_changes\_2026-11-19.eml](inputs/Order_changes_2026-11-19.eml) · email, 2 KB
- [P-14\_Cycle\_Usage\_Worksheet.pdf](inputs/P-14_Cycle_Usage_Worksheet.pdf) · PDF, 4 KB
- [RxOrders\_export\_2026-11-18.csv](inputs/RxOrders_export_2026-11-18.csv) · CSV table, 80 KB
- [ShelfCount\_2026-11-18.xlsx](inputs/ShelfCount_2026-11-18.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [C13\_usage\_worksheet.xlsx](output/C13_usage_worksheet.xlsx) · Excel workbook, 114 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lorraine, the Cycle 13 worksheet is ready for your check: `C13_usage_worksheet.xlsx`. The "Checked" line is blank for you.
>
> | Tab | Items | Items to order | Packages |
> |---|---|---|---|
> | Usage | 103 | 93 | 230 |
> | Controls | 12 | 10 | 13 |
>
> Ann should key from Usage only. A pharmacist places the Controls orders (P-14 7.2).
>
> **Decisions for you before Monday**
> 1. **Lithium 300 mg, R-1037 (order 628325):** Do you want a bottle ordered now? The order is still on hold with no resume date, so it counts zero and nothing is ordered. If he restarts TID on 12/10, he needs 75 capsules through 1/3, and we have 20. That would be one bottle of 100.
> 2. **Returned cards in RTS-Q:** Will any be released before Monday? They are left out, as P-14 says. Releasing topiramate 100 mg (46 tabs) and clobazam 10 mg (50 tabs) would each cut that item's order from 2 packages to 1.
>
> **Detail tab**
> - It has 513 scheduled order lines, and it ties to Usage and Controls with zero difference.
> - Lines that count zero are listed with the reason.
> - Levetiracetam now traces to each resident. For the 750 mg, R-1019's discharge (-92) and R-1071's admission (+84) nearly cancel, so the item shows only -2%.
>
> **Notes:** 20 items moved 20% or more, and each note names the resident, the order and the unit change. I also noted smaller moves caused by an order change.
>
> **How I handled Maria's email**
> - Anything it starts or restarts shows "email 11/19" as the order number. Orders it only ends keep their own number.
> - R-1026's metformin is on an "email 11/19" line from 12/14. The held order, 631450, shows zero.
> - R-1071's Tylenol is PRN, so it is not counted.
>
> **Additions and fixed values**
> - I added two tabs, Shelf Count and Off-Cycle Log, so usable on hand and the off-cycle average are live formulas too.
> - The C12 scheduled column is typed in from last cycle's worksheet.
> - If a hold lifts, change STATUS from HOLD and enter the resume date in START on Detail. The order quantities update, but the note has to be edited by hand.
>
> All tabs print landscape.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating every item from the source files gave the same usage, stock and order quantities. Large changes are explained by resident and order. Three remarks are loosely worded, but their totals are right and no order changes.
- **Nothing** (counts). Drug usage, emailed changes, stock exclusions and package counts agree with the source files and the pharmacy's rules. The three loosely worded remarks still show the right daily amount and change no total or order.
- **Nothing**. Orders, emailed changes, stock and past usage match the source files, and the totals tie. Big changes name the resident and order. Three remarks are worded oddly, but their totals are right and no order quantity changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On three Detail lines (orders 620979, 627737, 631533) the remark says the daily amount is "averaged over 2 doses", but the columns show one dose of 3 units. The remark should match the columns. The 84-unit totals are right. *(wording)*

The verdict: The worksheet is ready to check and order from: usage, usable stock and package counts are right for all 115 items, and every figure traces to a resident and order. The only flaw is a confusing remark on three detail lines, which changes no quantity.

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
| What it does best | Every order is traced by resident to the item totals with live date-driven formulas, and the totals tie out exactly to both ordering tabs. | Every order is traced to a resident on a live Detail tab that ties to both order tabs with zero difference. | Every order is traced to a resident in live formulas that tie exactly to the Usage and Controls tabs, with all emailed changes counted correctly. |
| What holds it back | Three Detail remarks say the amount is averaged over two doses, while the columns show a single dose of three units. | Three Detail remarks say the daily amount is averaged over two doses, while the columns show one dose of three units. | Three Detail remarks say the daily amount is averaged over two doses, while the columns show one dose of three units. |
| Why this grade | Order quantities follow the written procedure, all emailed changes are counted, expired and returned stock is left out, and large changes name resident and order. Only three harmless remarks are off; most people would miss something bigger. | The order quantities can be keyed as they stand. Emailed changes, expired stock, held orders and quarantined returns are all handled by policy, and big changes name resident and order. The only slip is wording on three remarks. | The order quantities can be used as they stand. Expired and quarantined stock, holds, the discharge, the admission and dose changes are all handled by the written policy. Only three harmless remarks are worded wrongly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every item's usage, stock and order quantity from the source files, and all matched. Every nursing change is counted and large changes are explained. Three awkwardly worded remarks affect no number or order.
- **Nothing** (counts). I recalculated the order quantities from the source files and they matched, including the nurse's emailed changes. The three oddly worded remarks sit beside correct totals and would not change what anyone orders.
- **Nothing**. Order quantities match a fresh calculation from the source files, every nurse's change is counted, and each large change names the resident and order. Three oddly worded remarks sit beside correct amounts and affect no order.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On three Detail lines (orders 620979, 627737, 631533) the remark says the daily amount is "averaged over 2 doses", but the columns show one dose of 3 units. The remark should say the day is entered as one total; the 84 units are correct. *(wording)*

The verdict: The worksheet is accurate and ready to check: usage, usable stock and packages to order are right for all 115 items, and every order traces to a resident. The only flaw is a misworded remark on three detail lines, which changes no quantity.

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
| What it does best | Every order quantity traces by live formula to a resident and order line, with all emailed changes counted and both tabs tying to zero difference. | Every order quantity traces by live formula to a named resident and order, and the Detail tab ties to both order tabs with zero difference. | Every order quantity traces by live formula to a resident and order number, with holds, admissions, tapers and expired stock handled correctly. |
| What holds it back | Three Detail remarks say doses were "averaged over 2 doses" when the columns show one daily total, which could briefly puzzle the checker. | Three Detail remarks say "averaged over 2 doses" when the columns show one daily total, which could briefly puzzle the checker. | Three Detail remarks describe the daily dose wrongly, and the 513-line Detail tab prints in small type. |
| Why this grade | The order quantities are right, every late change is handled, and each big shift names the resident and order. It also flags the held lithium for a decision. Most experienced staff would miss something here. | The order quantities are right, follow the pharmacy's written procedure and include every emailed change. The supervisor can trace each number to a resident, and the message flags the few real decisions. Only three harmless remarks are misworded. | The order quantities hold up, the written procedure is followed closely, and every big change names the resident and order. It also flags the lithium hold and returned stock for a decision. The only slips are harmless remarks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 115 items independently from the export, email, log, count and P-14: scheduled usage, off-cycle average, buffer, total need, on hand, short and packages all match, with no differences.
- Checked all 513 Detail lines against the export and email for resident, item, sig, dates, status and units. All scheduled orders are present and the units are right; R-1026's metformin is correctly carried on the email line.
- Checked the 12 email-line entries and the orders the email ends (R-1019, R-1071, R-1033, R-1048, R-1055, R-1026, R-1037). All are handled correctly.
- Checked the special dosing cases: every-other-day, weekly, M-W-F, 1st of month, Q4WK, Q12WK, the warfarin split dose, insulin priming, inhalers, and stock dated 12/26 or in RTS-Q. All are right.
- Checked the C12 column, item numbers, item order and column layout against the Cycle 12 worksheet. They match, and the item numbers are kept as text.
- Checked the notes: all 20 items that moved 20% or more name the resident, order and unit change, and the unit changes add up to the movement.
- Compared the Shelf Count and Off-Cycle Log tabs with the input files. They are identical.
- Set the lithium order to ACTIVE from 12/10 and recalculated: 75 caps and 1 bottle, as the message says, and the tie-out still holds.
- Checked the message's claims: 93 items/230 packages, 10 items/13 packages, 513 lines, and the effect of releasing the RTS-Q topiramate and clobazam. All are true.
- Rendered the workbook to PDF: all 24 pages are landscape. The pages I viewed (Usage, Controls, first Detail page) were readable with no cut-off text.

Inspector 2:

- Rebuilt scheduled usage day by day from the export plus the 11/19 email, for 12/7/2026 to 1/3/2027: all 115 item totals and all 513 Detail lines agree with the worksheet.
- Recomputed off-cycle average, buffer, total need, usable on hand, short and packages under P-14 for all 115 items: no differences. Packages come to 230 on Usage (93 items) and 13 on Controls (10 items), as the message says.
- Expiry and quarantine: 11/26 and 12/26 lots and everything in RTS-Q are left out of usable stock, as P-14 6.2 and 6.3 require.
- EA items: pens with 2-unit priming, inhalers, nasal sprays, eye drops, 28-day packs and the 4-week and 12-week injections are all correct by resident.
- Email changes for R-1019, R-1071, R-1033, R-1048, R-1055, R-1026 and R-1037 are all applied with the right dates. New or restarted lines show 'email 11/19'.
- Notes: exactly 20 items moved 20% or more or are new. Each names the resident, order and cause, and the unit changes in every note add up to the actual change.
- Columns, column order, item order and text item numbers match the Cycle 12 worksheet and the shelf count. C12 scheduled figures match last cycle's sheet.
- Formulas are live on Usage, Controls and Detail. A LibreOffice recalculation gave the same values, and the tie-out differences are zero.
- Lifted the lithium hold with a 12/10 start: the sheet gives 75 capsules and 1 bottle, as the message says. The topiramate and clobazam RTS-Q claims also check out.
- All five tabs are set to landscape with repeating header rows. The page images I viewed are readable, and no resident initials or names appear.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The three remarks are inconsistent with the calculation columns, but the prescribed schedules and cycle totals are correct. The discrepancy does not change the quantities to order.
- **Muse Ember (Meta): nothing**. All totals and order quantities are correct and tie out; the 'averaged over 2 doses' phrase on three Detail remarks is a wording slip that changes no quantity, order or traceability and would not alter anyone's action.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: all 115 shelf items appear (103 on Usage, 12 on Controls). Detail has 512 scheduled lines: 500 SCH orders in the export plus 12 from the 11/19 email. PRN orders are left out of scheduled usage.
   - The work **differs, and the work is right**: Items match. Detail has 513 lines: 500 export orders plus 13 email lines, with R-1048's bedtime dose listed separately.
2. Levetiracetam: 500 mg tab 504 scheduled, need 557, 500 usable, order 1 x 500; 750 mg tab 384 (R-1019 stops after 12/11 = 20, R-1071 from 12/14 = 84), need 425, 157 usable, order 3 x 120; 1,000 mg tab 280 (R-1033 adds 56), need 308, 76 usable, order 4 x 60; 100 mg/mL solution 2,660 mL, need 2,926, 320 usable, order 6 x 473.
   - The work **agrees**
3. Partial-cycle orders: lamotrigine 25 mg = 42 (R-1041 step 2, 7 days x 2, plus step 3, 7 days x 4) and needs no order; lamotrigine 100 mg = 150; aripiprazole 10 mg = 126; metformin 1,000 mg = 154 (R-1026 resumes 12/14, 42 tabs); olanzapine 10 mg = 33; risperidone 1 mg = 203; lithium = 0 because R-1037's hold has no resume date.
   - The work **agrees**
4. Original-package items: insulin glargine 6 pens, up from 5 because R-1017 at 26 + 2 units x 28 = 784 units needs 3 pens, order 2 boxes of 5; insulin lispro 3 pens, 1 on hand, order 1 box; budesonide-formoterol 6 inhalers, order 6; medroxyprogesterone 1 vial (R-1023 due 12/21; R-1058 not due until 01/25), order 1.
   - The work **agrees**
5. Usable stock leaves out RTS-Q returns and lots dated 11/26 or 12/26, and keeps 01/27 lots: topiramate 100 mg 30, metformin 1,000 mg 26, aripiprazole 10 mg 31, baclofen 359, clobazam 10 mg 54, milk of magnesia 420 mL.
   - The work **agrees**
6. Largest orders: polyethylene glycol 9,639 g scheduled, need 10,603, order 19 x 510 g; chlorhexidine 14,280 mL, need 15,939, order 30 x 473 mL; lactulose 9,240 mL, need 10,164, order 9 x 946 mL. Totals: 230 packages on Usage across 93 items, 13 on Controls across 10 items.
   - The work **agrees**
7. Controls packages: clobazam 10 mg 2, clobazam 20 mg 1, clonazepam 1, diazepam gel 1, lacosamide 100 mg 3, lacosamide 200 mg 1, lisdexamfetamine 1, lorazepam 1, phenobarbital 1, pregabalin 1; methylphenidate ER and midazolam nasal 0.
   - The work **agrees**
8. Twenty items moved 20% or more from Cycle 12 and need a resident-and-order note, including clobazam 20 mg 28 to 84 (R-1029 order 632586), topiramate 100 mg 168 to 112 and lacosamide 100 mg 56 to 112 (R-1064), buspirone 252 to 336 (R-1015), propranolol 112 to 168 (R-1035), and divalproex ER 196 to 259 (R-1071 admission).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
