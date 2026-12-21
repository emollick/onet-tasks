# Prepare the February laboratory reagent reorder

[All jobs](../../../README.md) › [Science](../../README.md) › [Chemists](../README.md) › everyday assignment for O\*NET task 20389

> **O\*NET task:** Purchase laboratory supplies, such as chemicals, when supplies are low or near their expiration date.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which lab chemicals and supplies are low or expiring, pick the right vendor offers, and prepare requisitions, a reorder worksheet and a pull list. |
|:---|:---|
| Employer (invented) | Kearns Ridge Metal Finishing, Inc., Salt Lake City, UT |
| To hand over | Excel workbook with three purchase requisitions, a reorder worksheet and an expired-stock pull list |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 15 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leilani Riley, Laboratory Manager <l.riley@kearnsridgefinishing.com>  
> **To:** Keisha Burton, Process Control Chemist <k.burton@kearnsridgefinishing.com>  
> **Cc:** Roger Hughes, Purchasing <r.hughes@kearnsridgefinishing.com>  
> **Date:** Monday, February 9, 2026, 7:52 AM  
> **Subject:** February lab reorder, due Wednesday 10:00 AM
>
> Keisha,
>
> Please do the February reorder. Roger places orders Wednesday, and I want the requisitions on my desk by 10:00 that morning, ready to sign.
>
> Tariq finished the count Friday evening. It is attached with the analysis schedule, the open POs Roger pulled this morning, the three 2026 vendor quotes, the requisition form and SOP-021. Follow the SOP to the letter: dates, dating at receipt, grades, storage limits.
>
> One correction to the schedule. Line 4 (cadmium) shut down for good on January 30 and Rev 12 is not out yet. Take every Line 4 row out of the weekly use. Buy nothing that only Line 4 used, and put what is left of it on the pull list. The other lines and the wastewater testing run as scheduled.
>
> I want one Excel workbook with:
>
> 1. A completed FRM-PUR-07 for each vendor we are buying from, one tab each. The last number used was LAB-26-006. Fill in who has to approve each one and leave the signatures blank.
> 2. The reorder worksheet, every item on the Item Master, including the ones we are not ordering. Leave the calculations live so I can trace any quantity back to the count and the schedule. Where you passed over a cheaper offer, say why in a few words on that item's row.
> 3. The pull list for Raymond Cooper in EHS, with waste streams. The next review is March 9.
>
> Name it LAB_Reorder_2026-02.xlsx. I will check the quantities against the count myself, so no rounding by eye and no "usual amounts."
>
> Leilani

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FRM-PUR-07\_Purchase\_Requisition.xlsx](inputs/FRM-PUR-07_Purchase_Requisition.xlsx) · Excel workbook, 7 KB
- [Lab\_Inventory\_Count\_2026-02.xlsx](inputs/Lab_Inventory_Count_2026-02.xlsx) · Excel workbook, 16 KB
- [Open\_POs\_Lab\_2026-02-09.csv](inputs/Open_POs_Lab_2026-02-09.csv) · CSV table, 1 KB
- [PCL-SCH-004\_Bath\_Analysis\_Schedule\_Rev11.xlsx](inputs/PCL-SCH-004_Bath_Analysis_Schedule_Rev11.xlsx) · Excel workbook, 15 KB
- [PCL-SOP-021\_Reagent\_Reordering\_Rev6.docx](inputs/PCL-SOP-021_Reagent_Reordering_Rev6.docx) · Word document, 39 KB
- [Quote\_26-00973\_Platte\_Valley.pdf](inputs/Quote_26-00973_Platte_Valley.pdf) · PDF, 8 KB
- [Quote\_HRM-2026-0288\_Halden.pdf](inputs/Quote_HRM-2026-0288_Halden.pdf) · PDF, 5 KB
- [Quote\_OSS-Q-60418\_Oquirrh.pdf](inputs/Quote_OSS-Q-60418_Oquirrh.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LAB\_Reorder\_2026-02.xlsx](output/LAB_Reorder_2026-02.xlsx) · Excel workbook, 122 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Leilani,
>
> The February reorder is done: 22 items to order on three requisitions totaling \$3,003.50. LAB-26-007 needs Janet Carter's signature, so please get it to her before Roger orders Wednesday.
>
> | Requisition | Vendor | Lines | Total | Approval |
> |---|---|---|---|---|
> | LAB-26-007 | Platte Valley | 7 | \$1,623.50 | Janet Carter, VP Operations (over \$1,500.00) |
> | LAB-26-008 | Oquirrh | 8 | \$860.00 | You |
> | LAB-26-009 | Halden | 7 | \$520.00 | You |
>
> **Act on these**
> - **LAB-26-008 has to go out Wednesday.** Usable sodium thiosulfate runs out 2/20.
> - **LAB-26-007 can wait until 2/18 at the latest.** After that, the trace metal nitric acid would arrive too late for its 3/3 run-out.
> - **Ammonium hydroxide stops at about 13 weeks, not 20.** A second bottle would put us at 7,200 mL against the 6,000 mL storage limit, so I ordered one.
>
> **Line 4**
> - Only sulfo-orange and rhodanine were used by Line 4 alone. Both are on the pull list.
> - The cadmium ICP standard stays because the wastewater calibration uses it. Only its expired bottle is pulled.
> - With Line 4 out, silver nitrate, EDTA, formaldehyde and Eriochrome Black T have enough stock, so none is ordered.
>
> **Pull list**
> - There are 14 entries: 11 to pull now, and 3 that expire before March 9 (2/20, 2/28 and 3/5).
>
> **Tracing quantities**
> - Start on any row of the Reorder Worksheet. The formulas lead back to the count, the schedule, the open POs and the quotes, each on its own tab.
> - The item lines on each requisition are fixed. If a change adds or drops an item, a check at the top of the worksheet says so.
>
> **My assumptions**
> - The requisitions are dated 2/9, the review date, with Keisha as requester.
> - I treated the starch with mold in it as unusable, and the caked ammonium chloride that breaks up as usable.
> - Sealed bottles are also held to their opened life once opened. This only shortens bromocresol purple, which is not ordered either way.
> - Delivery dates do not skip Presidents' Day. Adding a day changes no vendor choice.
>
> The file is `output/LAB_Reorder_2026-02.xlsx`.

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

- **Nothing**. Order quantities, vendor choices, totals, approvers and the disposal list agree with the stock count, schedule, quotes and lab rules. Calculations are live and traceable, and the three order forms are ready to sign.
- **Nothing** (counts). The order quantities, vendor choices, charges, approvers and disposal list all follow the lab's procedure and match the count, schedule and quotes. The calculations are live and traceable, and the forms are ready to sign.
- **Nothing**. Quantities, vendor choices, approvals and disposal list follow the lab's procedure and match the count, schedule and quotes. The closed line is removed correctly, calculations are live, and the forms are ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to sign: quantities, vendor choices, charges, approvers and the 14-entry pull list all follow the lab's procedure and match the count, schedule and quotes. The calculations are live and traceable, and no mistakes were found.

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
| What it does best | Every order quantity traces by live formula to the count and schedule, and all the expiry, grade, lead-time and storage traps are handled correctly. | Every order quantity traces by live formula to the count, schedule and quotes, and the expiry, grade, lead-time and storage traps are all handled correctly. | Every order quantity traces by live formula from the count and schedule through expiry, storage limits and quote tests to a sign-ready requisition. |
| What holds it back | The reorder worksheet is very wide, so it splits across pages when printed and takes some scrolling to follow. | The reorder worksheet is very wide, and the cheaper ACS-grade nitric acid is not mentioned on the trace-metal acid row. | The reorder worksheet is very wide, with 29 columns, so its passed-over-offer reasons and remarks sit far from the item when read or printed. |
| Why this grade | The three order forms are ready to sign, with correct quantities, vendors, totals and approvers. The disposal list is complete. Most professionals would slip on at least one of the many expiry, storage or pricing rules here. | The three order forms are ready to sign, with correct totals and approvers. Quantities follow the lab's rules, all items are covered, and the disposal list catches every expired bottle. Most professionals would miss at least one trap. | It handles the expired bottles, the closed line, the storage cap, unsuitable cheap offers and approval limits correctly. The manager can trace every figure and sign. Most experienced chemists would slip on at least one of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, vendor choices, charges, approvers and the pull list all match the count, schedule, quotes and lab procedure. The one weak built-in check only matters if inputs are later changed; this month's forms are right and ready to sign.
- **Nothing** (counts). Quantities, vendor choices, charges, approvals and pull list agree with the count, schedule, quotes and procedure. The weak built-in check only matters if inputs are later changed; this month's forms are correct and ready to sign.
- **Nothing**. Quantities, vendor choices, charges, approvals and the disposal list all match the count, schedule, quotes and procedure. The three forms are ready to sign. The weak built-in check only matters if someone later changes inputs.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If someone edits an input so an item's best offer moves to another vendor, the old vendor's form shows the new vendor's catalog number and price, yet the built-in check still says everything agrees. It should also compare vendors. This month's forms are correct. *(does not work)*

The verdict: The order quantities, vendor choices, totals, approvers and disposal list are all correct, and the three requisitions are ready to sign. The one flaw is a built-in check that misses an item switching vendors if someone later edits the figures.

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
| What it does best | Every order quantity traces by live formula back to the count, schedule and quotes, and the procedure's traps on dating, grade and storage are all caught. | Every order quantity, vendor choice and expiry follows the lab's procedure and traces by live formula back to the count and schedule. | Every order quantity is correct and traces by live formula back to the count, schedule, open orders and quotes, with the procedure's many traps handled. |
| What holds it back | Requisition item lines are fixed, and the built-in check would miss a vendor change if someone later edits an input. | The requisition check compares items and totals but not vendors, so a later edit could put the wrong vendor's item on a form. | The built-in check would not notice if a later edit moved an item to a different vendor, leaving that requisition wrong. |
| Why this grade | All three requisitions are correct and ready to sign, the worksheet is fully traceable, and the pull list is complete. Most professionals would slip on at least one expiry, storage or vendor rule here. | The three forms are ready to sign, and the traps in expiry, storage limits, grades and the closed line were all caught. Most professionals would miss at least one. The only flaw does not affect this month. | All three requisitions are ready to sign, with correct quantities, vendors, charges and approvers. Expired stock, storage limits and the closed line are handled properly. Most professionals would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt weekly use for all 55 items from the schedule, methods, prepared solutions and issue log, without Line 4: every figure matches.
- Recomputed expirations, usable stock (earliest expiration first), weeks of supply and run-out dates from the count: all order decisions and need-by dates match.
- Checked all 100 offer rows against the three quote PDFs (price, dating, lead time, grade, pack, DOT class): no errors.
- Applied the SOP 6 tests by hand for all 22 ordered items: the vendor, pack and quantity are right each time, including the one-bottle limit on ammonium hydroxide.
- Requisition totals \$1,623.50, \$860.00 and \$520.00, with freight, hazmat, vendor minimums, numbering and approvers: all correct.
- Pull list: the 14 entries, dates, reasons and waste streams match my own list, and nothing is missing.
- Compared the copied count rows and Item Master fields with the inputs: identical.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no formula errors.
- Changed inputs to test the live links: the check catches added items but misses an item that moves to another vendor.
- Checked the message's figures and claims (22 items, \$3,003.50, 13 weeks, 2/18 release date, Presidents' Day, Line 4 effects): they hold.
- Looked at the page images of the forms, worksheet and pull list: readable, with signatures left blank.

Inspector 2:

- Rebuilt weekly use from the schedule with every Line 4 row out and prepared solutions carried back: all 55 items match the worksheet
- Rebuilt expirations and earliest-first usable stock from the count: same 22 items fall under 8 weeks, with the same run-out dates. Only RG-136 differs (52 against 85 mL), through a disclosed assumption, and it is not ordered either way
- Compared count, schedule, method reagents and Item Master copies cell by cell with inputs: no differences
- Checked all 100 offer lines against the three quote PDFs for price, dating, lead time and DOT class: no differences
- Chose offers independently under SOP 6.1 and 6.2: same vendor, pack and quantity on all 22 items, including the ammonium hydroxide storage cap
- Requisition totals \$1,623.50, \$860.00 and \$520.00, with freight, hazmat, vendor minimums and approvers: all correct
- Pull list: the same 14 container groups, pull dates and waste streams as my own list
- Recalculated the workbook in LibreOffice: no changed values and no errors
- Raised the Oquirrh mannitol price to \$80 to force a vendor change: the requisition went wrong and the check did not flag it
- Viewed the page images of the three requisitions, the pull list and two worksheet pages: legible and complete

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The vendor-comparison gap in the check is latent only; this month's requisitions, vendors, catalog numbers, prices and totals all agree. It would not change signing or ordering, and a good professional version could readily have the same check.
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. February's forms, quantities, vendor choices, approvals and pull list are correct. Only the workbook's built-in agreement check is incomplete: a live edit can leave an old vendor's form showing another vendor's item while the check still passes.
  - Extend the built-in check at the top of the Reorder Worksheet to compare each requisition line's vendor with the worksheet vendor, and re-test an edited offer. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 22 of the 55 Item Master items fall below 8 weeks (usable stock plus open POs divided by weekly use, Line 4 rows removed): RG-101, 104, 105, 112, 113, 115, 117, 122, 124, 133, 137, 143, 152, 153, 156, 157, 161, 163, 167, 169, 182, 184. Example weekly uses: NaOH 1.0 N 1,180 mL; HCl 1.0 N 550 mL; thiosulfate 500 mL; EDTA 26.43 g; conc. NH4OH 354.1 mL (including pH 10 buffer); pH buffers 400 mL each.
   - The work **agrees**
2. LAB-26 requisition to Oquirrh, quote OSS-Q-60418: OQ-2110-20 x1 \$152; OQ-2140-04 x3 \$168; OQ-3130-500 x6 \$255; OQ-3150-500 x1 \$48; OQ-3170-100 x1 \$39; OQ-4140-25 x1 \$59; OQ-5130-1L x1 \$33; OQ-6520-04 x2 \$86. Lines \$840.00, delivery \$0 (over \$500), hazmat \$20.00, total \$860.00. Approver: Laboratory Manager.
   - The work **agrees**
3. Requisition to Platte Valley, quote 26-00973: PV-1050-4L x2 \$344; PV-2120-500 x1 \$157; PV-3120-25 x2 \$492; PV-4170-250 x1 \$26; PV-6560-10L x1 \$134; PV-9020-C10 x3 \$264; PV-9040-1K x1 \$86. Lines \$1,503.00, freight \$71.00, hazmat \$49.50, total \$1,623.50. Over \$1,500, so the approver is the VP Operations, Janet Carter.
   - The work **agrees**
4. Requisition to Halden, quote HRM-2026-0288: HP-143-100 x1 \$82; HB-1001-4L x2 \$92; HF-1000-100 x1 \$49; HI-AL1-125, HI-CU1-125, HI-ZN1-125 x1 each \$48; HQ-26M-125 x1 \$124. Lines \$491.00, freight \$29.00, hazmat \$0, total \$520.00. Approver: Laboratory Manager. The three requisitions are numbered LAB-26-007 to -009 and total \$3,003.50.
   - The work **agrees**
5. Not ordered because Line 4 use is gone: silver nitrate 0.1 N (18.9 weeks), EDTA (9.1), formaldehyde (13.6), Eriochrome Black T (13.8), and the Line 4-only indicators RG-138 and RG-139. Not ordered because open POs cover them: RG-103 (22.5 weeks), RG-141 (45.5), RG-165 (46.3), RG-181 (21.8).
   - The work **agrees**
6. Low-priced offers passed over: PV-1040-4L thiosulfate (18 business days, stock runs out about 02/20) and OQ-2140-10 (20 weeks to empty against a 3-month opened life); PV-2130T-25K KF (technical); PV-2150U-500 mannitol (USP); PV-4130-1L starch (3 months dating); PV-5143-100 iodate (ACS, not primary standard); PV-6520-10L pH 7 (25 weeks against a 3-month opened life). Ammonium hydroxide is held to one 2.5 L bottle by the 6,000 mL Max on site (2,200 mL on hand), against 4,882 mL needed for 20 weeks.
   - The work **agrees**
7. Reordered because of dates and not only volume: RG-117 (usable to 03/16), RG-143 (label 02/28), RG-153 (open 02/20, sealed 03/31; usable about 2,857 mL), RG-157 (03/31), RG-163 (03/20), RG-169 (opened life ends 03/05).
   - The work **agrees**
8. Pull list, 14 entries. Now: RG-102 OS-50877 550 mL (B); RG-104 P5G2096 4 L (N); RG-115 0020336 500 g (N); RG-117 0019824 160 g (M); RG-132 OS-49610 90 mL (N); RG-133 OS-52655 360 mL, mold (N); RG-136 OS-48955 60 mL (N); RG-151 OS-50412 300 mL (N); RG-166 HRM-40980 52 mL (M); Line 4 leftovers RG-138 OS-52019 14 mL (N) and RG-139 OS-52022 20 mL (F). Before 03/09: RG-153 HRM-43377 open container, 02/20 (N); RG-143 HRM-37208 71 g, 02/28 (O); RG-169 HRM-42901 38 mL, 03/05 (M).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
