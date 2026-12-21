# Prepare the weekly storeroom parts reorder

[All jobs](../../../README.md) › [Repair](../../README.md) › [Helpers--Installation, Maintenance, and Repair Workers](../README.md) › everyday assignment for O\*NET task 20151

> **O\*NET task:** Order new parts to maintain inventory.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of 122 maintenance storeroom parts need reordering at a hospital laundry plant, then complete the reorder worksheet and six vendor purchase requisitions. |
|:---|:---|
| Employer (invented) | Crescent Bayou Healthcare Linen, Plant 2, Houston, TX |
| To hand over | Completed Excel reorder worksheet and an Excel workbook of six purchase requisitions |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Plant 2 Maintenance Storeroom**  
> Monday, August 24, 2026
>
> **Carolyn Taylor**, 7:42 AM  
> Good morning, Mr. Ruiz. Please prepare this week's storeroom reorder for Plant 2. Ms. Vega's shelf count from Saturday is in the folder, together with this morning's open PO report, the parts reservations for the next four weeks, the current vendor price sheets and procedure MS-07.
>
> **Carolyn Taylor**, 7:44 AM  
> I will need two Excel files from you by 3:00 PM today:
>
> 1. The Reorder Worksheet, with the yellow columns completed for every item.
> 2. The purchase requisitions on Form MS-20, in one workbook, with one tab per vendor. Please number them from MR-26-0347 in alphabetical order by vendor.
>
> I will review them and obtain the approvals this afternoon. Ms. Stevens in Purchasing will place the orders tomorrow, Tuesday.
>
> **Keith Kowalski**, 7:51 AM  
> Good morning. Ms. Taylor has agreed to raise the ironer guide tape, item 30-003, to a minimum of 8 and a maximum of 16, beginning with this order. We have been using it faster since IR-4 went to two shifts.
>
> **Carolyn Taylor**, 7:53 AM  
> That is correct. Mr. Ruiz, please change those figures on the worksheet as well.
>
> **Zachary Kim**, 8:05 AM  
> Good morning. For your count, I drew two of the 3/4 inch inverted bucket steam traps, item 40-001, on Sunday night for a failure on DR-05. They were not for a scheduled work order.
>
> **Carolyn Taylor**, 8:07 AM  
> Thank you, Mr. Kim. Mr. Ruiz, everything else is in the folder. Thank you for your help.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-07\_Storeroom\_Reorder.docx](inputs/MS-07_Storeroom_Reorder.docx) · Word document, 38 KB
- [MS-20\_Purchase\_Requisition.xlsx](inputs/MS-20_Purchase_Requisition.xlsx) · Excel workbook, 7 KB
- [Open\_PO\_Report\_2026-08-24.csv](inputs/Open_PO_Report_2026-08-24.csv) · CSV table, 3 KB
- [Reorder\_Worksheet\_Plant2.xlsx](inputs/Reorder_Worksheet_Plant2.xlsx) · Excel workbook, 22 KB
- [Shelf\_Count\_2026-08-22.pdf](inputs/Shelf_Count_2026-08-22.pdf) · PDF, 12 KB
- [Vendor\_Price\_Sheets\_Aug2026.pdf](inputs/Vendor_Price_Sheets_Aug2026.pdf) · PDF, 22 KB
- [WO\_Parts\_Reservations\_Aug31-Sep27.xlsx](inputs/WO_Parts_Reservations_Aug31-Sep27.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS-20\_Requisitions\_MR-26-0347\_to\_0352.xlsx](output/MS-20_Requisitions_MR-26-0347_to_0352.xlsx) · Excel workbook, 24 KB
- [Reorder\_Worksheet\_Plant2\_2026-08-24.xlsx](output/Reorder_Worksheet_Plant2_2026-08-24.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Good afternoon, Ms. Taylor. The Reorder Worksheet and the purchase requisitions are ready for your review. Of the 122 items, 55 need to be ordered, for a total of \$15,829.55 before sales tax.
>
> | Requisition | Vendor | Lines | Total | Approver |
> |---|---|---|---|---|
> | MR-26-0347 | Alden Bearing & Drive Supply | 16 | \$2,419.95 | Gerald Riley |
> | MR-26-0348 | Channelview Steam & Valve | 10 | \$2,527.45 | Gerald Riley |
> | MR-26-0349 | Gulf Laundry Machinery Parts | 9 | \$5,793.25 | Theresa Tidwell |
> | MR-26-0350 | Magnolia Electric Supply | 6 | \$1,814.25 | Gerald Riley |
> | MR-26-0351 | Pasadena Fluid Power | 6 | \$1,438.25 | Carolyn Taylor |
> | MR-26-0352 | Westpark Industrial Supply | 8 | \$1,836.40 | Gerald Riley |
>
> **Please get the Gulf requisition approved first.** It includes a rush order for the ironer roll pads (30-001). WO 88180 on IR-3 starts 09/02 and needs three pads, but we have two. Normal delivery would be 09/09. If the order is placed Tuesday, rush delivery is 08/27 for an \$85.00 charge. The latest it could be ordered by rush and still arrive in time is Friday, 08/28.
>
> **For Ms. Stevens**
> - **Prices up more than 10%:**
>   - 10-017 coupling spider: 16.6%
>   - 30-012 flame sensor rod: 15.0%
>   - 70-002 high-temperature grease: 14.3%
>   - 40-016 steam joint seal kit: 12.5%
> - **New part numbers, direct fit:** 30-009 is now GL-7714-2, and 60-011 is now AF40P-090S.
> - **Change of vendor:** Magnolia has discontinued the 50-013 cordset, so it is on the Westpark requisition.
> - **Cancelled PO line:** Magnolia cancelled the E-stop operators (50-015) on PO 26-4788, so I reordered them.
>
> **Changes from this morning's messages**
> - **30-003 guide tape:** the minimum and maximum are now 8 and 16, and 9 rolls are on order.
> - **40-001 steam traps:** Mr. Kim's two are deducted, which brings the item to its minimum. Six are on order.
>
> **Not ordered, but please note:** the press membrane (30-016) is a critical spare and its bin is empty. One is due 09/11 on PO 26-4702.
>
> **Before you sign:** I entered "Mr. Ruiz" as preparer and requester because the messages give only the surname. Please add the first name if the form needs it. Signatures, approval dates and PO numbers are blank.
>
> Files are in output/:
> - Reorder_Worksheet_Plant2_2026-08-24.xlsx
> - MS-20_Requisitions_MR-26-0347_to_0352.xlsx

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

- **Nothing**. I recalculated all 122 items and every requisition line from the source files. Quantities, prices, dates, freight, the one rush order and the approvers all match the procedure, so it can go for signature.
- **Nothing** (counts). Every order quantity, price, delivery date, freight charge and approver I checked against the count, open orders, reservations and price sheets was right. The one rush order was caught, and the forms are ready to sign.
- **Nothing**. I recalculated every item's stock and order quantity, and checked prices, delivery dates, freight, the one rush order and approvers against the procedure. All are right, so the six requisitions can go for approval.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The worksheet and all six purchase requisitions are correct and ready for approval. Stock figures, order quantities, prices, delivery dates, freight, the one rush order and the approvers all match the count, reservations, price sheets and procedure. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 122 items and 55 order lines are right, including the rush order, pack conversions, replaced part numbers, freight and approvers. | Every stock figure, order quantity, price, delivery date, freight charge and approver checks out, including the one rush order and all the planted exceptions. | Quantities, prices, dates, freight and approvers all follow the procedure, including the one rush line, the cancelled order and the discontinued part. |
| What holds it back | No short cover note points the supervisor to the rush order, price increases and vendor switch before she seeks approvals. | No short cover note points the supervisor to the rush pads, the price increases or the large order needing the director's approval. | It has no short summary pointing the supervisor to the rush order, the price increases and the totals awaiting approval. |
| Why this grade | Quantities, prices, dates and totals match the count, open orders, reservations and price sheets. It avoids the many traps that usually catch people, so the requisitions can go straight to approval and purchasing. | Over a hundred items and six order forms had many chances to slip: pack sizes, matched sets, cancelled orders, replaced parts. This got them all right, so the supervisor can approve without rework. Most experienced people would miss one or two. | All 122 items are worked out correctly and six order forms are ready to sign. It handles the traps in the files, where most people would slip at least once on a job this detailed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked every item against the shelf count, open orders, reservations and price sheets. Quantities, prices, dates, delivery charges and approvers are all right, and the one rush order was caught. The forms are ready for signature.
- **Nothing** (counts). I recalculated all 122 items and checked every order line. Quantities, prices, delivery dates, freight, the rush order and approvers all follow the storeroom procedure. The forms are ready to review and sign.
- **Nothing**. I recalculated all 122 items and checked the prices, order quantities, dates, freight, rush charge and approvers against the source files. Everything matched, so the forms are ready to review and sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The worksheet and six requisitions are ready to use: all 122 stock figures and all 55 order quantities, prices, delivery dates, totals and approvers match the source files. The one rush order is caught and clearly flagged, and nothing was found wrong.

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
| What it does best | Every count, due-in quantity, reservation and order quantity checks out, including the tricky cases such as cancelled lines, tagged parts, pack sizes and matched belt sets. | Every count, reservation, price, freight charge and approver follows the procedure, including the one rush order and the cancelled purchase order line. | It gets every order quantity, price, date, freight charge and approver right, including the awkward items hidden across seven files. |
| What holds it back | A few small conveniences are missing, such as the preparer's first name and an explanation beside some due-in or price entries. | The worksheet's remark on the replaced lint screen and filter omits the new part number, and the preparer's first name is left to add. | The requester is entered only as "Mr. Ruiz", and some worksheet remarks run longer than a storeroom form needs. |
| Why this grade | All 122 items and six requisitions check out against the source files. It caught the one rush order and named the right approvers. The cover note says what to sign first; most people would slip somewhere. | All 122 items are worked correctly and the six order forms can be signed as they stand. The message puts the urgent order first. Most people would slip on at least one of the many exceptions. | Most people would slip on at least one of the many traps, such as tagged parts, cancelled orders, pack sizes or the rush. This catches them all and tells the supervisor what to approve first. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated good on shelf, due in, reserved, available, Y/N and order quantity for all 122 items from the count, PO report, reservations and messages: every row matches the worksheet.
- Damaged pieces (20-008, 50-010), Mr. Kim's 2 steam traps, the cancelled E-stop PO line, buy-unit conversions and matched belt sets: all handled correctly.
- 30-003 min/max changed to 8/16 and 9 ordered: correct. No other original worksheet data was changed.
- All 55 requisition lines checked against the vendor price sheets for catalogue number, part number, buy UOM, unit price, 10+ price breaks and account code: all match.
- Prices more than 10% above last price: only 10-017, 30-012, 40-016 and 70-002 among ordered items, and the percentages are correct.
- Expected dates worked out from an order date of Tue 08/25: all correct, including rush 08/27 for 30-001.
- Compared shelf stock and POs due with each work order: only WO 88180 (30-001) needs rush. The 09/09 normal date and 08/28 latest rush date are correct.
- Freight, rush charge, requisition totals, approver limits, vendor order and numbering: all correct. The grand total of \$15,829.55 is correct.
- Replaced part numbers (30-009, 60-011), the discontinued cordset moved to Westpark, and the do-not-reorder item 30-021: all handled correctly.
- Claims in the message checked against the files: all hold. Signatures, approval dates and PO numbers are blank as stated.
- Viewed page images of the worksheet (page 1) and the Gulf requisition: no overlapping or cut-off content seen.

Inspector 2:

- Rebuilt good on shelf, due in, reserved, available, Y/N and order quantity for all 122 items from the count, PO report, reservations and messages: all match the worksheet
- Compared worksheet columns A to O with the original: only the 30-003 min/max changed (4/8 to 8/16), as instructed
- Checked adjustments: cracked 20-008, bad 50-010, two 40-001 traps drawn, cancelled 50-015 line, box/case PO conversions, matched belt sets, 30-021 do not reorder: all correct
- Matched all 55 requisition lines to the worksheet and price sheets (cat. no., mfr part no., UOM, price, 10+ breaks, acct): no differences
- Recalculated expected dates from a Tuesday 08/25 order, with Labor Day excluded: all correct
- Tested shelf plus POs due in time against every work order: only 30-001 for WO 88180 falls short, so one rush line at \$85.00 is right; 08/27, 09/09 and the 08/28 latest rush date are correct
- Checked price increases over 10%: four ordered items flagged with correct percentages; 20-008 (12.7%) is not ordered and is noted on the worksheet
- Checked freight, subtotals, totals, approver limits, numbering and vendor order: all correct; grand total \$15,829.55 agrees
- Checked message claims on line counts, totals, part replacements, change of vendor and press membrane PO: all agree with the files
- Looked at the page images for the worksheet's first page and the Alden and Gulf requisitions: nothing cut off or overlapping

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The worksheet and all six requisitions agree line for line; quantities, current prices, part-number changes, price-up and rush remarks, freight, dates and approvers follow MS-07. I would use both files as they stand.
- **Muse Ember (Meta): nothing**. Worksheet and six requisitions cross-check exactly: 55 ordered items, quantities, vendors, totals \$15,829.55 and approvers all agree, with required rush, price-up and part-number notes. It can be approved and ordered as it stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 55 of 122 items are at or below Min once Available = good on shelf + due in (stock UOM) - still to issue: Alden 16 lines, Channelview 10, Gulf Laundry 9, Magnolia 6, Pasadena 6, Westpark 8. All requisitions together total \$15,829.55.
   - The work **agrees**
2. Requisition totals: MR-26-0347 Alden \$2,419.95; 0348 Channelview \$2,527.45; 0349 Gulf Laundry \$5,793.25 (\$5,708.25 + \$85.00 rush, freight prepaid); 0350 Magnolia \$1,814.25; 0351 Pasadena \$1,438.25 (\$1,414.25 + \$24.00 freight, under the \$1,500 allowance); 0352 Westpark \$1,836.40.
   - The work **agrees**
3. Approvers by total: Pasadena goes to Carolyn Taylor; Alden, Channelview, Magnolia and Westpark to Gerald Riley; Gulf Laundry to Theresa Tidwell.
   - The work **agrees**
4. Item 30-001 ironer roll pads: 2 on shelf, 3 reserved for WO 88180 on 09/02, Available -1, order 7 at \$424.00. The 10-day lead time lands 09/09, so the line is RUSH, expected 08/27, \$85.00 charge. It is the only rush line.
   - The work **agrees**
5. Items changed in the chat: 30-003 guide tape at new 8/16 has Available 7, order 9 rolls; 40-001 steam trap is 8 counted - 2 drawn - 2 reserved = 4, at Min, order 6.
   - The work **agrees**
6. Pack and set rounding: 10-001 B75 belts 12 (sets of 3, at the 10+ price \$13.95); 10-007 B112 belts 9; 40-011 handhole gaskets 5 PK; 50-005 fuses 5 PK; 60-006 fittings 5 PK; 60-009 tubing 5 RL; 70-002 grease 3 CS; 70-013 cleaner 2 CS.
   - The work **agrees**
7. Vendor and part changes: cordset 50-013 is discontinued at Magnolia, so order 8 from Westpark at \$20.40; lint screen 30-009 becomes GL-7714-2 (order 9); filter element 60-011 becomes AF40P-090S (order 18). IR-2 seal 30-021 is not reordered. Tagged photo-eye leaves 3 good of 50-010, so order 5.
   - The work **agrees**
8. PRICE UP remarks (over 10%): 10-017 coupling spider +16.6%, 30-012 flame rod +15.0%, 40-016 steam joint kit +12.5%, 70-002 high temperature grease +14.3%. None of the others ordered exceeds 10%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
