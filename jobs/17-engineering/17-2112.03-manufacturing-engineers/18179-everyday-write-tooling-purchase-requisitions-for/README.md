# Write tooling purchase requisitions for valve body

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › everyday assignment for O\*NET task 18179

> **O\*NET task:** Purchase equipment, materials, or parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the tools and gages a valve body production run needs, net them against stock, choose among three quotes and write the purchase requisitions. |
|:---|:---|
| Employer (invented) | Soto Street Valve & Fitting Co., Los Angeles, CA |
| To hand over | Excel workbook with three purchase requisitions and a quantity worksheet |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TKT-26-1187 | Tooling purchase, 25DV-B-316 valve body, Release 1**  
> Opened: Mon 11/16/2026, Darnell Black, Mfg Engineering Manager  
> Assigned: Ebony Guerrero, Manufacturing Engineer  
> Due: Wed 11/18/2026, end of shift  
> Project P-2631 | AR 26-031
>
> Write the purchase requisitions for all tooling and gages needed to run Release 1 of the 25DV-B-316 body on HMC-3.
>
> - Quantity: 800 good pieces. Size the tooling on 824 starts. Do not buy for later releases.
> - Use tool list Rev C. Minh has released it and it will not change before setup.
> - Net against Willie's crib export of 11/13. He has confirmed the counts.
> - Quotes are in from all three vendors on RFQ 26-0418. Award from these. No re-quotes.
> - Follow WI-ME-014 Rev F for quantities, awards, coding and approval routing.
> - Lauren places the POs Friday 11/20. Everything must be on Dock 2 by Friday 12/11. Setup starts Monday 12/14.
> - AR 26-031 has \$12,000.00 for this buy, freight and tax included. State the total against it.
>
> Hand over one Excel workbook, `PR_TKT-26-1187.xlsx`:
>
> 1. One completed F-ME-014A per vendor, each on its own tab, dated 11/18/2026. Leave the PR number and signatures blank. Mark the approvals required.
> 2. A quantity worksheet covering every item on the tool list, including those we draw from the crib. Show gross, available, net, order quantity, vendor and extended price. Where a cheaper offer was passed over, give the reason on that line. I will check the arithmetic, so leave the formulas live.
>
> Lauren will key the POs directly from the forms. Catalog numbers and prices must match the quotes exactly. Astrid signs after me and will not chase missing fields.
>
> Attachments: TL-25DV-B-316_RevC.xlsx, crib_onhand_2026-11-13.csv, HarborGateway_Q118842.pdf, TriBasin_QT-60517.pdf, VerdugoGage_26-2209.pdf, WI-ME-014_RevF.pdf, F-ME-014A_PR_Form.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-ME-014A\_PR\_Form.xlsx](inputs/F-ME-014A_PR_Form.xlsx) · Excel workbook, 8 KB
- [HarborGateway\_Q118842.pdf](inputs/HarborGateway_Q118842.pdf) · PDF, 6 KB
- [TL-25DV-B-316\_RevC.xlsx](inputs/TL-25DV-B-316_RevC.xlsx) · Excel workbook, 12 KB
- [TriBasin\_QT-60517.pdf](inputs/TriBasin_QT-60517.pdf) · PDF, 6 KB
- [VerdugoGage\_26-2209.pdf](inputs/VerdugoGage_26-2209.pdf) · PDF, 4 KB
- [WI-ME-014\_RevF.pdf](inputs/WI-ME-014_RevF.pdf) · PDF, 5 KB
- [crib\_onhand\_2026-11-13.csv](inputs/crib_onhand_2026-11-13.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PR\_TKT-26-1187.xlsx](output/PR_TKT-26-1187.xlsx) · Excel workbook, 59 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Darnell,
>
> The three requisitions for TKT-26-1187 are ready for your check and signature. They total **\$10,826.36**, which leaves **\$1,173.64** of the \$12,000.00 on AR 26-031, freight and tax included.
>
> | Vendor | Lines | Goods | Freight | Tax | PR total | Signatures marked |
> |---|---|---|---|---|---|---|
> | Harbor Gateway | 9 | \$2,614.80 | \$0.00 | \$254.94 | \$2,869.74 | You, VP Operations |
> | Tri-Basin | 11 | \$6,103.10 | \$0.00 | \$595.05 | \$6,698.15 | You, VP Operations |
> | Verdugo | 7 | \$1,124.35 | \$24.50 | \$109.62 | \$1,258.47 | You only |
>
> No Controller signature is marked. WI-ME-014 routes by individual PR total, and none is over \$10,000.
>
> Of the 37 items on the tool list, 27 are bought and 10 come entirely from the crib.
>
> **Cheaper offers passed over**
> - **TC-5102 inserts, Harbor Gateway:** this is a CVD steel grade. The spec calls for PVD, M20-M35.
> - **TC-5103 end mill, Harbor Gateway:** it is on factory backorder and would land 12/18 at the earliest.
> - **TC-5109 drill, Tri-Basin:** it has no coolant holes.
> - **TC-6018 gage, Verdugo:** the \$96.00 version has no ISO/IEC 17025 certificate, so I used the \$134.00 one.
>
> TC-5103 is ordered at 25 against a net of 22, because the 25-piece price makes the line \$34.30 cheaper.
>
> **Before Friday and setup**
> - **Crib stock:** please have Willie allocate the "Draw from crib" column to this job. The order quantities depend on that stock still being there on 12/14.
> - **TC-4002 crib body:** it was used for prove-out, so have its pockets checked. It is one of the two T02 cutters.
> - **Tri-Basin stock:** their quote is subject to prior sale. Lauren should confirm stock when she places the PO; this is noted on the form.
>
> **Assumptions**
> - I counted 11/26 and 11/27 as non-working days. The latest quoted lead time then ends 12/4, for the TC-5114 reamer.
> - I read Harbor Gateway's "freight prepaid" at \$1,000 or more of goods as no freight charge to us.
>
> I added two supporting tabs: Gross Calc, with usage by tool, and Quote Comparison, with every quoted line and the award test. Quantities and prices on the forms are linked to the worksheet, so keep the tabs together in one file.
>
> The workbook is `output/PR_TKT-26-1187.xlsx`.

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

- **Nothing**. I recalculated every quantity and checked prices, catalog numbers, vendor choices, freight, tax and approvals against the source files. All agree. The total of \$10,826.36 is within the \$12,000 limit, and the three forms are ready to sign.
- **Nothing** (counts). Quantities, stock deductions, vendor choices, prices, tax and approvals all agree with the source papers. The forms are complete, formulas are live, and the \$10,826.36 total is within the \$12,000 budget.
- **Nothing**. Quantities, stock deductions, vendor choices, prices, catalog numbers, tax, freight and approvals all agree with the source files. The total of \$10,826.36 is within the \$12,000, and the forms are ready to sign and order from.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The three purchase forms are ready to order from: quantities, stock deductions, catalog numbers, prices and approvals all match the source files. The total is \$10,826.36 against the \$12,000 budget, the formulas are live, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every quantity, award, price and approval follows the work instruction correctly, with live formulas tracing each order line back to the tool list, crib and quotes. | Every quantity, award, catalog number and price traces correctly to the tool list, crib count and quotes, with live formulas and built-in cross-checks. | Every quantity, award, price and approval follows the work instruction correctly, with live formulas tracing from tool life to purchase form. |
| What holds it back | The quantity and quote comparison sheets are very wide and dense, so they print small and take effort to follow. | The worksheet and quote comparison are very wide and dense, so checking them on paper or a small screen is slow. | The quantity worksheet and quote comparison are very wide and print small, and lookup-heavy formulas make hand checking slower. |
| Why this grade | All three requisitions can be ordered from as they stand. The wrong-grade insert, late end mill, drill without coolant holes and uncertified gage were all rejected with reasons, and the \$10,826.36 total is right and within budget. | The three order forms can be keyed as they stand. The traps (wrong insert grade, late delivery, drill without coolant holes, uncertified gage, held stock) were all caught, and the \$10,826.36 total is right and within budget. | It avoids every trap in the files: wrong-grade inserts, a drill without coolant holes, a late vendor, box counts and reserved stock. The forms can be keyed directly, and the total of \$10,826.36 is shown within budget. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, stock deductions, vendor choices, prices, catalog numbers and approvals all agree with the source files. The total of \$10,826.36 fits the budget, the forms are complete, and the few assumptions are stated openly.
- **Nothing** (counts). Quantities, stock deductions, vendor choices, catalog numbers, prices and approvals agree with the quotes and company rules. The forms are complete, formulas are live, and the total is within budget, so it can be signed and ordered from.
- **Nothing**. Quantities, stock deductions, vendor choices, prices, catalog numbers, tax, freight and signature levels all agree with the source files and company rules. Forms are complete, under budget, and can be signed and ordered from.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The three purchase forms are ready to use: quantities, catalog numbers, prices, vendor choices, tax, freight and approvals all match the source files. The total of \$10,826.36 is within the \$12,000 budget, and no mistakes were found.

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
| What it does best | Every quantity, award, price, tax and approval checks out against the source files, with live formulas and a clear reason for each cheaper offer rejected. | Every quantity, crib deduction, vendor choice and price follows the work instruction and quotes, with live formulas from tool life through to each requisition total. | Every quantity, award, price and approval follows the work instruction, with live formulas that trace each line from usage to purchase form. |
| What holds it back | The quantity and quote comparison tabs are very wide and print small, so checking them on paper is hard work. | The quantity worksheet and quote comparison are very wide and print small, so checking them on paper is hard. | The quantity worksheet and quote comparison are very wide and print tiny, with lookup formulas that take effort to check by hand. |
| Why this grade | I recalculated the order and found no errors. It avoids the traps in the stock counts, box sizes, late deliveries and wrong-spec offers, where most experienced people would slip at least once. The forms are ready to sign. | The three order forms can be signed and keyed as they stand. The quantities and awards avoid the traps in the files, rejected cheaper offers are explained, and the total is correctly within budget. Most professionals would slip somewhere. | The three purchase forms can be keyed as they stand. Stock, pack sizes, price breaks and unsuitable cheap offers were all handled correctly, where most professionals would slip somewhere, and the total is within budget. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt gross requirement for all 16 tools from Rev C (824 starts, +10%, one round-up, edge sets to inserts): all match, e.g. 5101=30, 5102=125, 5103=32, 5115=8
- Counted durables with sister tools: holders, collets and 18 retention knobs all match
- Netted every item against the 11/13 crib export (alloc, hold, min, box-to-each conversion): all 37 lines match; 10 drawn from crib, 27 bought
- Applied pack sizes and price breaks: 5103 at 25 EA (\$1,437.50) beats 22 EA (\$1,471.80); 5101 stays at 30; all order quantities match
- Re-ran the award on spec, lead time, validity and price, including the cutter/insert pairs for T01 and T15: all 27 awards match
- Checked the passed-over cheaper offers (5102, 5103, 5109, 6018): the list is complete and the reasons agree with the quotes
- Compared catalog numbers, prices, lead times, quote numbers and dates, vendor numbers, terms and GL codes on the three forms with the quotes and WI-ME-014: all agree
- Recomputed freight, 9.75% tax and totals: \$2,869.74, \$6,698.15 and \$1,258.47; total \$10,826.36; \$1,173.64 left on the AR
- Approval marks: Manager and VP on Harbor Gateway and Tri-Basin, Manager only on Verdugo; correct by PR total
- Lead-time dates: 8 business days from 11/20, skipping 11/26 and 11/27, gives 12/4; the 5103 backorder lands 12/18 at the earliest; both as stated
- Recalculated the workbook in LibreOffice with 500, 824 and 1,200 starts and with a changed crib count: formulas stay live, no errors, check cells stay at 0
- Viewed all seven page images: forms are complete and readable, with PR number and signatures blank as asked

Inspector 2:

- Worked out gross quantities for all 16 tools, 19 durables and 2 gages from tool list Rev C at 824 starts plus 10%, independently: all 37 items match the worksheet
- Compared every crib line (on hand, alloc, hold, min, EA per UOM) with the 11/13 export by script: no differences; box-to-each conversion and available quantities are correct
- Re-ran the award for every item against the three quotes (spec, lead time, quote validity, pack and price breaks, matched cutter and insert pairs): all 27 bought lines go to the correct vendor at the correct quantity
- Checked the TC-5103 price break: 25 at 57.50 = 1,437.50 against 22 at 66.90 = 1,471.80; correct
- Checked catalog numbers, unit prices, lead times, quote numbers, dates and vendor numbers on the three forms against the quote PDFs and the WI: all match
- Recalculated goods, freight, 9.75% tax and PR totals: 2,869.74 + 6,698.15 + 1,258.47 = 10,826.36, leaving 1,173.64 of 12,000.00; correct
- Checked approval routing by individual PR total and GL codes 6410/6420/6430 against the WI: correct
- Checked delivery dates from the 11/20 PO, with 11/26 and 11/27 as non-working days: latest awarded line is 12/4, inside the 12/11 need-by; the rejected TC-5103 offer lands 12/18 at the earliest
- Checked that each form's quantity and price cells link to the right worksheet row, then recalculated the whole workbook in LibreOffice: no values changed and no errors
- Checked that all four passed-over cheaper offers have a correct reason on their line, and that the PR number and signatures are blank
- Viewed the form, worksheet and quote comparison page images: nothing cut off or overlapping on the forms
- Checked the figures and claims in the message against the workbook: they agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Harbor Gateway PR (V-1042, Q118842): 9 lines, goods \$2,614.80, freight \$0 (over \$1,000), tax \$254.94, total \$2,869.74. TC-4001 x1 @298.00; TC-5101 x30 @14.60; TC-5105 x14 @23.90; TC-5109 x9 @88.50; TC-3021 x2 @78.50; TC-3044 x2 @214.00; TC-3090 x6 @14.25; TC-3221 x1 @38.60; TC-3222 x1 @38.60.
   - The work **agrees**
2. Tri-Basin PR (V-1317, QT-60517): 11 lines, goods \$6,103.10, freight \$0 (over \$2,500), tax \$595.05, total \$6,698.15. TC-4002 x1 @224.00; TC-5102 x120 @9.20; TC-5103 x25 @57.50; TC-5104 x8 @69.80; TC-5106 x20 @10.95; TC-5107 x20 @16.80; TC-5111 x3 @76.40; TC-5113 x2 @139.50; TC-3035 x2 @268.00; TC-3040 x4 @84.50; TC-3051 x1 @842.00.
   - The work **agrees**
3. Verdugo PR (V-1206, 26-2209): 7 lines, goods \$1,124.35, freight \$24.50, tax \$109.62, total \$1,258.47. TC-4003 x1 @242.00; TC-5110 x5 @36.75; TC-5112 x4 @39.90; TC-5114 x2 @82.50; TC-5115 x10 @19.60; TC-3232 x1 @44.00; TC-6018 x1 @134.00 (L1-18-L, with ISO/IEC 17025 certificate).
   - The work **agrees**
4. All three PRs total \$10,826.36, which is \$1,173.64 under the \$12,000.00 on AR 26-031. GL split of goods: 6410 \$6,436.55, 6420 \$3,271.70, 6430 \$134.00.
   - The work **agrees**
5. Approvals by PR total: Harbor Gateway and Tri-Basin need the Mfg Engineering Manager and VP Operations; Verdugo needs the Mfg Engineering Manager only; none needs the Controller.
   - The work **agrees**
6. Cheaper offers passed over, with reasons: Harbor TC-5102 at 7.35 (CVD ISO P steel grade, not PVD ISO M); Harbor TC-5103 at 54.80 (4-5 weeks from 11/20 is 12/18 or later, misses 12/11); Tri-Basin TC-5109 at 61.25 (no coolant holes); Verdugo TC-6018 at 96.00 (no accredited long-form certificate).
   - The work **agrees**
7. Key quantities: TC-5102 gross 83 edge sets x 3 / 2 = 125, less 10 available (1 free box of 10), net 115, order 120. TC-5103 gross 32, available 10, net 22, order 25 because 25 x 57.50 = 1,437.50 beats 22 x 66.90 = 1,471.80. TC-5101 48 sets x 5 / 8 = 30. TC-3090 knobs: 18 CAT40 assemblies (16 stations + 2 sisters), 12 available, buy 6. TC-3040: need 7, available 9-4-2 = 3, buy 4.
   - The work **agrees**
8. Ten items are covered by crib stock and go on no PR: TC-3012, TC-3052, TC-3201, TC-3203, TC-3206, TC-3223, TC-3231, TC-5108, TC-5116, TC-6011.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
