# Process the weekly non-merchandise invoice batch

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Accountants and Auditors](../README.md) › everyday assignment for O\*NET task 21533

> **O\*NET task:** Process invoices for payment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Match, code and voucher a 26-document packet of supplier invoices for a grocery chain, log the exceptions, and propose which vouchers to pay in Thursday's run. |
|:---|:---|
| Employer (invented) | Tinker Creek Food Stores, Inc., Roanoke, VA |
| To hand over | Excel workbook with voucher upload, exceptions log, payment proposal and batch control |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Jack Lucas, Staff Accountant, Non-Merchandise AP  
> **From:** Kathleen Torres, Manager, Accounts Payable  
> **Date:** Monday, April 20, 2026  
> **Re:** Batch NM-042026-01, for the Thursday 4/23 pay run
>
> Jack,
>
> Last week's non-merchandise packet for Districts 1 and 2 and HQ is scanned and ready: 26 pages, one document per page. Please process it through to payment under AP-14.
>
> Match, code and voucher what's payable. Log what gets short-paid, held or rejected. Then pick what goes in this week's run and figure the discounts.
>
> Hand back one Excel workbook, built on the batch template, with all four tabs complete: Voucher Upload, Exceptions, Payment Proposal and Batch Control. Save it as NM_batch_042026.xlsx. I load the upload tab as is, so leave the column layout alone.
>
> Doris Vargas in Treasury funds the run from the Payment Proposal, and she needs it by noon Tuesday. Keep the proposal to this batch. She already has the open vouchers from earlier batches.
>
> The next run after this one is Thursday 4/30.
>
> Files:
>
> - invoice_packet_042026.pdf: the scans
> - open_PO_and_receipts_041726.xlsx: PO lines and receipts through Friday
> - nonPO_approval_log.csv: workflow approvals
> - vendor_master_extract.csv: terms, pay method, remit address, 1099 type
> - voucher_history_90day.csv: everything vouchered since January 20
> - chart_and_cost_centers.xlsx: accounts and cost centers
> - AP-14_nonmerch_invoice_processing.docx: our procedure, current revision
> - NM_batch_template.xlsx: the blank workbook
>
> Write the exception explanations so Purchasing and the stores can act on them without calling us.
>
> Kathleen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP-14\_nonmerch\_invoice\_processing.docx](inputs/AP-14_nonmerch_invoice_processing.docx) · Word document, 40 KB
- [NM\_batch\_template.xlsx](inputs/NM_batch_template.xlsx) · Excel workbook, 15 KB
- [chart\_and\_cost\_centers.xlsx](inputs/chart_and_cost_centers.xlsx) · Excel workbook, 8 KB
- [invoice\_packet\_042026.pdf](inputs/invoice_packet_042026.pdf) · PDF, 1.5 MB
- [nonPO\_approval\_log.csv](inputs/nonPO_approval_log.csv) · CSV table, 6 KB
- [open\_PO\_and\_receipts\_041726.xlsx](inputs/open_PO_and_receipts_041726.xlsx) · Excel workbook, 19 KB
- [vendor\_master\_extract.csv](inputs/vendor_master_extract.csv) · CSV table, 4 KB
- [voucher\_history\_90day.csv](inputs/voucher_history_90day.csv) · CSV table, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NM\_batch\_042026.xlsx](output/NM_batch_042026.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathleen,
>
> Batch NM-042026-01 is finished in `NM_batch_042026.xlsx`, with all four tabs complete. Batch Control proves to zero, and the upload tab has the template's layout.
>
> **For Doris:** Thursday 4/23 needs **\$82,434.95**, in 13 payments after \$234.52 of discounts.
> - **ACH:** \$58,013.31, 8 payments
> - **Check:** \$24,421.64, 5 payments
>
> | | Count | Amount |
> |---|---|---|
> | Documents as billed | 26 | \$124,393.51 |
> | Statement, duplicate and two held invoices | 4 | (14,862.70) |
> | Short-pays, on 4 invoices | – | (1,128.83) |
> | **Vouchered** | **22** | **\$108,401.98** |
> | In this run, gross | 16 | 82,669.47 |
> | On pay hold | 1 | 2,310.00 |
> | Waiting for later runs | 5 | 23,422.51 |
>
> **Needs someone this week**
> - **Shenandoah SP-417655:** Purchasing should claim the 4 missing cases by Thursday 4/23. The invoice allows 10 days.
> - **New River 1048, \$2,310.00:** The invoice shows a new remit address, so it is on pay hold. It was due 4/21, and Vendor Maintenance needs to confirm the address before the 4/30 run.
> - **Highland HJ-55402, \$1,388.59:** It is held because Store 134 has posted no receipt. It is due 5/3, so it also needs the 4/30 run.
> - **Mountain View 2291, \$7,850.00:** It is held because it exceeds the District Manager's \$5,000 limit. I referred it to William Padilla, the only Director in the approval log.
>
> **Not on the Exceptions tab**
> - **Southwest Virginia Gas:** The bill carries forward \$3,118.42 that history shows we paid 4/2 on check CK611450. I vouchered current charges only. Please have someone confirm the check cleared.
> - **Shelfline, \$11,400.00:** I coded it to 1410 instead of the PO's 6520, because it prepays 5/1/26 to 4/30/27. General Accounting needs to set up the amortization.
> - **Mid-Atlantic MA-771045:** The 2% discount (\$39.32) expired 4/18, before this run. The invoice waits for its 5/8 due date.
> - **Already past due on Thursday:** Star City (4/10), Roanoke Lock (4/20), Sentinel (4/21) and Dominion (4/22) are all in this run.
>
> **My choices where AP-14 is silent**
> - The pay-hold row shows a zero difference because the invoice is fully vouchered.
> - The credit memo carries a due date but no discount date.
> - I added total, ACH and check lines under the proposal for Doris, and three short notes under Batch Control.
>
> Jack

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 26 documents are handled correctly, payment amounts, discounts and timing match the procedure, and the control sheet balances to zero. The only slip is one cent swapped between two lines of one invoice, affecting no total.
- **Nothing** (counts). Every invoice, hold, short payment, discount and payment choice agrees with the source papers and procedure, and the totals prove to zero. The only slip moves one cent between two lines in the same account.
- **Nothing**. All 26 documents are handled correctly. Payments, discounts, holds and short-pays follow the procedure, and the batch proves to zero. The only flaw is one cent swapped between two lines on the same account, which changes nothing paid or recorded.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Appalachian Refrigeration invoice AR-26-1187, the compressor line is one cent low (4,066.68, should be 4,066.69) and the refrigerant line one cent high (1,086.70, should be 1,086.69). Procedure puts rounding on the last line. The invoice total and account are unaffected. *(fact or figure)*

The verdict: The workbook is ready to load and fund: invoices are matched, coded, held or short-paid correctly, the batch proves to zero, and the 82,434.95 payment run is right. The only flaw is a harmless one-cent rounding split between two lines of one invoice.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It handles every exception in the packet correctly, pays only what is due or discountable, and proves the batch to zero with live formulas. | Every invoice is matched, taxed, coded and selected under the procedure, and the batch proves to zero with the correct \$82,434.95 to fund. | It catches every trap in the packet, pays the right amounts, and the batch control proves to zero with live formulas. |
| What holds it back | One refrigeration invoice has a penny of rounding on the wrong line, which changes no total, account or payment. | It never tells the manager whether the gas bill's \$3,118.42 unpaid prior balance was checked to voucher history, and one invoice has a one-cent rounding slip. | It does not say whether the gas bill's \$3,118.42 balance forward was checked to payment history, and one invoice has a one-cent rounding misplacement. |
| Why this grade | The packet hides many traps: duplicates, overcharges, wrongly charged tax, a changed payment address and missing approvals. This catches them all, funds the right \$82,434.95, and tells each party what to do. Most experienced clerks would miss something. | The packet holds many traps: duplicates, short deliveries, wrong tax, weak approvals and a changed address. This work catches them all and tells each party what to do. Most experienced clerks would miss at least one. | All 26 documents are handled correctly, including the duplicate, short-pays, use tax and address change. Treasury can fund from it, and stores and buyers are told exactly what to do. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 26 documents are handled as the company's procedure requires. The amounts, holds, discounts and payment choices agree with the source files, the control totals prove to zero, and the upload layout is unchanged.
- **Nothing** (counts). I checked the invoices against orders, receipts, approvals, payment history and company procedure. Amounts, coding, holds, discounts and payment selection hold up, totals agree, the upload layout is unchanged, and the explanations tell each party what to do.
- **Nothing**. The invoices I checked against orders, receipts, approvals and payment history were handled by the company's rules. Totals agree, the right bills are paid, held or cut, and the notes tell each party what to do.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is accurate and ready to use: every invoice is matched, coded, held or cut as the procedure requires, the batch proves to zero, and the \$82,434.95 payment run is right. Nothing wrong was found.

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
| What it does best | Every invoice trap in the packet is handled correctly, and the vouchers, exceptions and payments tie to the penny. | Every invoice is matched, coded, short-paid or held correctly under the company's procedure, and the batch proves to zero with live formulas. | Every trap in the packet is caught and handled by the procedure, and the payment total and batch control tie out exactly. |
| What holds it back | The gas balance and the prepaid subscription recoding appear only in the cover message, not in the workbook. | Some follow-ups, such as the gas bill's unposted earlier payment, appear only in the cover message and not in the workbook. | Some exception explanations are dense, and the gas balance already paid and the prepaid recoding appear only in the message, not the workbook. |
| Why this grade | All 26 documents are treated correctly under the company's rules, the payment total can be funded as is, and each exception says who must do what by when. Most experienced staff would slip somewhere. | It catches the traps most clerks would miss at least one of: wrong tax, a disguised duplicate, a changed address and an under-authorised approval. The payment total is right, and each exception says who must do what. | All 26 documents are treated correctly, including the duplicate, short shipment, wrong tax, address change and weak approval. Treasury can fund the run as shown. Most experienced clerks would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 26 packet pages, including the five with no text layer (8, 14, 16, 18, 23). As-billed total is \$124,393.51, with the gas bill at current charges of \$2,764.91. Agrees.
- Reworked the three-way match on every PO invoice. SQ \$272.94, ST \$137.59, SP \$631.80 and SF \$86.50 all agree. The floor finish price (1.5%, \$7.80 over) is within tolerance, and 180 sanitizer bottles equal 15 cases.
- Recomputed tax, freight, surcharge and use-tax spreads line by line, including \$464.81 of use tax on the slicers and \$412 of cart freight. All 22 vouchers foot, total \$108,401.98.
- Checked non-PO approvals against authority limits. Only Mountain View 2291 (\$7,850 against a \$5,000 limit) fails, and it is held HA and referred to the Director.
- Checked duplicates with hyphens, spaces and leading zeros ignored. Only CPM-88214 repeats, and the voucher and ACH reference quoted are correct.
- Checked coding: 1410 for Shelfline, 1580 with project for the RTU and slicers, 4950 for OCC rebates, 6210 for the compressor, NEC on New River and Roanoke Lock. All follow AP-14, the POs and the chart.
- Recomputed due and discount dates and run selection against 4/23 and 4/30. 16 vouchers are selected, 5 wait and 1 is on pay hold. Agrees.
- Recomputed discounts on goods before tax and freight: 26.71 + 32.41 + 175.40 = \$234.52. Agrees.
- Compared vendor names, terms, pay method, remit address and 1099 type to the vendor master by script. No differences.
- Recomputed payments: 13 totaling \$82,434.95, made up of ACH \$58,013.31 (8) and checks \$24,421.64 (5). Agrees.
- Batch Control formulas reference the right ranges and the difference is zero in both count and amount.
- Compared the workbook to the template: upload headers, formats and column widths are unchanged, and all four tabs are complete.
- Checked the message's figures, dates and references (gas check CK611450, lost \$39.32 discount, past-due list) against the files. All agree.

Inspector 2:

- Read all 26 packet pages, including the 5 with no text layer. Every vendor, invoice number, date, amount and page reference on the upload tab agrees.
- Matched each PO invoice to PO lines and receipts. Short-pays of 272.94 SQ, 137.59 ST, 631.80 SP and 86.50 SF are right, and the floor finish price is within tolerance.
- Compared sanitizer units: 180 EA billed equals 15 cases received, so full payment is right.
- Recomputed the tax, freight and surcharge spreads on every line. All agree to the cent, including Valley Waste hauling and OCC rebate lines.
- Recomputed the Piedmont slicer use tax: 464.81 accrued to 2230, account 1580 with the CAP project, voucher total still 9,010.00.
- Checked non-PO approvals against authority limits. Only Mountain View 2291 (7,850.00 against a 5,000 limit) fails, and it is held HA and referred to the Director.
- Checked voucher history. CPM-88214 is a true duplicate of CPM88214 (NM2601681, paid 4/9), no other repeats were found, and the gas balance forward was paid 4/2 on CK611450.
- Compared remit addresses, terms, pay methods and 1099 types with the vendor master. Only New River differs on remit address, and it is on pay hold HV.
- Recomputed all due and discount dates and the run selection for 4/23 against 4/30. The 16 selected, 5 waiting and 1 on hold are right.
- Recomputed discounts: 26.71 + 32.41 + 175.40 = 234.52, figured on goods before tax and freight.
- Recalculated the proposal: net 82,434.95 in 13 payments, ACH 58,013.31 and check 24,421.64.
- Recalculated Batch Control: 124,393.51 billed less deductions gives 108,401.98, equal to the upload tab, difference zero.
- Compared the workbook with the template. Upload headers, column order, widths and number formats are unchanged.
- Checked the figures, dates and references in the message and in the exception explanations against the files. All agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch control: 26 documents billed at 119,265.40 (gas bill counted at current charges of 2,764.91, not 5,883.33). Less duplicate 496.00, held 9,238.59 and short-pays 1,128.83 = 22 vouchers (21 invoices, 1 credit memo) totaling 108,401.98. The statement carries no amount.
   - The work **differs, and the work is right**: Lists the statement at 5,128.11, then deducts it on the template's statements line; reaches the same 22 vouchers, 108,401.98.
2. Not vouchered: Commonwealth Pest CPM-88214, 496.00, RD (history shows CPM88214 paid 4/9/26). Mountain View Paving 2291, 7,850.00, HA (Montgomery's authority is 5,000; refer to Padilla, Director). Highland HJ-55402, 1,388.59, HR (no receipts on the PO). Highland statement 4/10/26, RS.
   - The work **agrees**
3. Short-pays: SP-417655 272.94 SQ (4 cases not received at 64.80 plus tax, pay 2,705.34). Blue Ridge Cart 60418 631.80 SP (75 carts at 8.00 over PO plus tax, pay 12,424.10). AR-26-1187 137.59 ST (tax billed on 2,596.00 of labor, pay 7,749.38). Dominion DL-30962 86.50 SF (PPA order, pay 1,752.19).
   - The work **agrees**
4. New River Lawn & Snow 1048, 2,310.00, is vouchered with Pay Hold Y, code HV, because the invoice remit address differs from the vendor master. It is left out of the run.
   - The work **agrees**
5. Piedmont Scale PS-90577: 9,010.00 payable, coded to 1580 / CAP-26-0119 at about 4,737.41 and 4,737.40 for stores 126 and 133 (slicer 4,385.00 + freight 120.00 + use tax), with 464.81 use tax (5.3% of 8,770.00) credited to 2230. Discount 2% of 8,770.00 = 175.40.
   - The work **agrees**
6. Other key coding: Shelfline 11,400.00 to 1410, cost center 920 (annual term billed in advance, overrides PO account 6520). Valley Waste OCC rebates, 2,649.60 in total, credited to 4950 by store and 10,355.21 of hauling, disposal and surcharge to 6310. Franklin County Mechanical 16,480.00 to 1580 / CAP-26-0104 with no use tax.
   - The work **agrees**
7. 4/23 run: 16 vouchers, gross 82,669.47, discounts 234.52 (26.71 on SP-417655, 32.41 on SP-417732, 175.40 on PS-90577), net 82,434.95. 13 payments: 8 ACH for 58,013.31 and 5 checks for 24,421.64. Shenandoah is one payment of 5,825.91 after credit memo CM-20918 of 136.47.
   - The work **agrees**
8. Left for later runs: 5 vouchers, 23,422.51. Valley Waste 7,705.61 (due 5/1), Mid-Atlantic 1,965.90 (discount lapsed 4/18, due 5/8), Shelfline 11,400.00 (due 5/1), Commonwealth Pest CPM-89027 641.00 (due 5/13), Piedmont PS-90641 1,710.00 (discount open to 5/1).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
