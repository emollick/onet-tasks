# Authorize February freight and duty payments

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Purchasing Agents, Except Wholesale, Retail, and Farm Products](../README.md) › everyday assignment for O\*NET task 1155

> **O\*NET task:** Arrange the payment of duty and freight charges.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a month's freight, customs broker and courier invoices and a customs duty statement, authorize and schedule payment, and write to payees whose bills are cut or refused. |
|:---|:---|
| Employer (invented) | Intervale Label & Carton, Inc., Burlington, VT |
| To hand over | Excel payment authorization workbook and Word file of payee notices |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **INTERVALE LABEL & CARTON, INC.**  
> **Notes of the Purchasing and Accounts Payable meeting**  
> Tuesday, February 10, 2026, 10:00 a.m., 412 Flynn Avenue, Burlington
>
> **Present:** Charlotte Hollis (Controller), Raymond Banks (Purchasing Manager), Ama Vargas (Purchasing Agent), Josiah Jimenez (Accounts Payable), Floyd Simmons (Receiving)  
> **Notes typed by:** Josiah Jimenez
>
> **Item 3. Inbound freight and duty**
>
> Mr. Simmons confirmed that the receiving log is complete through today. Ms. Vargas has the 19 freight, brokerage and courier invoices received from January 27 to February 10. Highgate Customs has sent the CBP monthly statement for January entries.
>
> Ms. Hollis asked for a single batch covering all of these, so that she can schedule cash and fund the customs duty account in time for the debit.
>
> **Action item 3: Ms. Vargas, due Friday, February 13, noon**
>
> Arrange payment of the 19 invoices and the CBP statement, in accordance with procedure PUR-14. Please deliver:
>
> 1. **Form PF-12, completed (.xlsx).** All three sheets are to be filled in: the authorization, with every invoice and the statement listed whether or not it is to be paid; the distribution to purchase orders and accounts; and the cash schedule. The batch number is FD-2026-02. Signatures and signature dates are to be left blank.
> 2. **Notices to payees (one .docx, one page per notice).** A letter is required for each invoice that is not authorized in full, dated February 13 and ready for Ms. Vargas to sign.
>
> Mr. Banks and Ms. Hollis will review and sign the form on Friday afternoon. Mr. Jimenez will then enter the batch for the February 19, February 26 and March 5 payment runs, and the notices will be mailed the same day.
>
> **Papers supplied:** invoice packet, CBP statement with entry summaries, PO and receiving log, 2026 rate file, paid register, PUR-14, blank PF-12.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_freight\_and\_broker\_rates.xlsx](inputs/2026_freight_and_broker_rates.xlsx) · Excel workbook, 11 KB
- [AP\_paid\_register\_freight\_duty.csv](inputs/AP_paid_register_freight_duty.csv) · CSV table, 2 KB
- [CBP\_monthly\_statement\_and\_entries\_Jan2026.pdf](inputs/CBP_monthly_statement_and_entries_Jan2026.pdf) · PDF, 14 KB · marked "simulated" for this repository
- [Form\_PF-12\_blank.xlsx](inputs/Form_PF-12_blank.xlsx) · Excel workbook, 10 KB
- [Invoice\_packet\_received\_0127-0210.pdf](inputs/Invoice_packet_received_0127-0210.pdf) · PDF, 37 KB
- [PO\_and\_receiving\_log.xlsx](inputs/PO_and_receiving_log.xlsx) · Excel workbook, 11 KB
- [PUR-14\_freight\_and\_duty\_payment\_procedure.docx](inputs/PUR-14_freight_and_duty_payment_procedure.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Form\_PF-12\_FD-2026-02.xlsx](output/Form_PF-12_FD-2026-02.xlsx) · Excel workbook, 15 KB
- [Notices\_to\_payees\_FD-2026-02.docx](output/Notices_to_payees_FD-2026-02.docx) · Word document, 39 KB

Notices\_to\_payees\_FD-2026-02.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Notices_to_payees_FD-2026-02.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Notices_to_payees_FD-2026-02.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Batch FD-2026-02 is ready for Friday's review: the completed PF-12 and five notices for Ms. Vargas to sign. Of \$48,435.61 billed, **\$45,591.45 is authorized** and \$2,844.16 is not. The authorization, distribution and cash schedule all total \$45,591.45.
>
> **Cash needed**
>
> | Date | For | Amount |
> |---|---|---|
> | Thu, Feb 19 | Payment run | \$9,093.31 |
> | **Fri, Feb 20** | **Customs duty account, for the CBP debit on Mon, Feb 23** | **\$26,330.19** |
> | Thu, Feb 26 | Payment run | \$4,901.97 |
> | Thu, Mar 5 | Payment run | \$5,265.98 |
>
> **Not paid in full (one notice each)**
>
> | Payee, invoice | Not paid | Authorized | Reason |
> |---|---|---|---|
> | Lavigueur F-261224 | \$123.00 | \$1,457.20 | Linehaul billed at the 2025 rate, plus the fuel surcharge on the excess |
> | Harbor & Frontier HF-118429 | \$260.00 | \$2,885.60 | UK collection and export clearance are the supplier's under FCA Heathrow |
> | Highgate 26-02012 | \$1,438.79 | \$125.00 | Duty is already on the CBP statement, so the 2% advance fee is not due either |
> | Meridian DT-5580273 | \$194.70 | \$0.00 | The PO is DDP, so duty is the supplier's |
> | Northway 447-190236-R1 | \$827.67 | \$0.00 | Rebill of a bill we paid by check on February 5 |
>
> The other 14 invoices and the CBP statement agree with the rates, POs and receiving log, and are authorized as billed.
>
> **Please note**
> - **Call Highgate before February 20.** Its invoice says it advanced \$1,410.58 to CBP on entry HGC-6010520-6, and the statement will debit the same amount. A mailed letter may arrive too late to settle whether CBP was paid twice. PUR-14 still requires the statement to be paid in full.
> - **The Controller must sign** the CBP statement and HF-118476 (\$3,221.60). HF-118429 goes to Mr. Banks because its authorized amount is under \$3,000.
> - **Lavigueur's \$105.00 detention on F-261309 is authorized.** The dock log shows the delay was ours.
>
> **My choices on the form**
> - I entered Ms. Vargas as preparer and dated the form February 13. Signatures and signature dates are blank.
> - I used code DUP for all of the Highgate difference, although \$28.21 of it is the advance fee.
> - I added a short "Cash required by date" table under the cash schedule and set each sheet to print on one page.
>
> Files are in output/:
> - Form_PF-12_FD-2026-02.xlsx
> - Notices_to_payees_FD-2026-02.docx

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

- **Nothing**. All 19 invoices and the customs statement are listed. The five wrong bills are caught, and the amounts, dates, approvers and account splits match the source papers. The five letters are ready to sign.
- **Nothing** (counts). Every invoice and the customs statement is listed. The right five charges are refused, and the rates, dates, approvers, cost splits and totals agree with the source papers. The five letters are accurate and ready to sign.
- **Nothing**. All 19 invoices and the customs statement are listed. Amounts, pay dates, approvers and account splits agree with the source papers. The five wrong bills are caught, and each has a clear letter ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The payment form and five letters are ready to use. They catch every overcharge and duplicate, pay the correct amounts on the right dates, charge the right accounts, and tell each payee clearly what is not being paid and why. No mistakes were found.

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
| What it does best | It catches all five wrong invoices, pays the correct part of each, and every total ties across all three sheets. | It catches all five bad charges, pays only what is owed, and every sheet reconciles to the same \$45,591.45 total. | It catches all five bad invoices, pays only the correct part of each, and reconciles authorization, distribution and cash schedule to the same \$45,591.45. |
| What holds it back | The letters give no phone or email for replies, and the authorization sheet prints in very small type. | The wide authorization sheet prints in very small type, and the letters give no phone or email for quick replies. | The letters give no phone or email for replies, though the broker must answer before February 20, and the form's explanations print small. |
| Why this grade | Every overcharge, duplicate and supplier cost was caught, and payment dates, approvers and account splits follow the company's procedure. The form and five letters can be signed as they stand; most professionals would slip somewhere. | Every invoice was checked correctly against rates, terms and past payments. Splits, dates and approvers follow the procedure, and the five letters are ready to sign. Most experienced buyers would slip somewhere in this much detail. | Every amount, due date, approver and account split I checked against the invoices, rates and procedure was right. All five wrong bills were caught, and the letters are ready to sign. Most professionals would slip somewhere in this batch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 19 invoices and the customs statement are handled correctly: the five wrong bills were caught, and amounts, dates, approvers and account splits follow company procedure. Totals agree throughout, and the letters are ready to sign.
- **Nothing** (counts). Every bill was checked correctly against rates, orders, receipts and past payments. The five disputed bills are right, totals agree across all three sheets, dates and approvers follow the procedure, and the letters are ready to sign.
- **Nothing**. Every invoice was checked against rates, orders and receipts. The five wrong bills were caught, totals agree across all three sheets, payment dates and approvers follow the procedure, and the letters are ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payment form catches all five invoices that should be cut or refused, and its amounts, dates, approvers and account charges match the source papers. The five letters are accurate and ready to sign. No mistakes were found.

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
| What it does best | Catches all five wrong invoices, authorizes the correct portions, and ties authorization, account distribution and cash schedule to the same \$45,591.45. | Catches all five billing errors, pays the correct portions on time, and ties authorization, account distribution and cash schedule to the same \$45,591.45. | It catches all five wrong invoices, pays the correct part of each, and ties authorization, distribution and cash schedule to the same \$45,591.45. |
| What holds it back | Letters give payees only a postal address for reply, which is slow for the Highgate question that must be settled before February 20. | The letters give no phone or email for replies, which is slow for the Highgate duty question that must be settled before February 20. | The authorization sheet prints very small on one page, and the letters give no phone or email for a quick reply. |
| Why this grade | Every overbilling, supplier charge and duplicate was caught, with correct dates, approvers and cost splits. The letters are ready to sign and the cash needs are clear. Most experienced buyers would slip somewhere in this much detail. | Every overcharge and duplicate was caught, valid but odd-looking charges were left alone, and splits, dates and approvers follow company rules. The letters are ready to sign, and the controller gets clear cash dates and a useful warning. | Every invoice was checked correctly against rates, terms and past payments. Cost splits and payment dates follow the procedure, the letters are ready to sign, and it warns that customs duty may be paid twice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-rated all 19 invoices against the 2026 rate file, quotes, pickup-week fuel index, weight breaks, chargeable weights and dock log: the same 5 exceptions and the same amounts (123.00, 260.00, 1,438.79, 194.70, 827.67)
- Checked every invoice against the paid register and the rest of the batch: the only duplicates are the Northway rebill and the Highgate duty advance, both caught
- Recalculated duty, MPF and HMF on the five CBP entries and the statement total: 26,330.19 agrees
- Counted the 15th working day of February 2026, allowing for Presidents Day: debit Feb 23 and funding Feb 20 are right
- Recomputed due dates and last Thursday payment runs for every payee by code: all agree
- Checked approver levels and reason codes against PUR-14: all agree
- Recomputed every PO split (gross weight, entry line, entered value) and the GL accounts by PO class, including CAP project CP-2604 and the MRO line: all agree
- Tied distribution to authorization invoice by invoice, and all three sheets to 45,591.45: they agree
- Compared the completed form with the blank PF-12: no form text altered, signatures and signature dates left blank
- Checked the five notices for names, addresses, dates, references, amounts and contract terms against the invoices, POs and rate file: all agree. Viewed three of the page images: each is one clean page
- Checked the figures and claims in the cover message against the files: they agree

Inspector 2:

- Re-rated all 19 invoices against the 2026 rate file, fuel index, quotes, POs and dock log: the same five exceptions and the same amounts (123.00, 260.00, 1,438.79, 194.70, 827.67)
- Totals recalculated: billed 48,435.61, authorized 45,591.45, difference 2,844.16; all agree
- Checked the paid register: only 447-190236-R1 duplicates a paid bill (827.67, check 02/05/2026)
- Due dates and last Thursday run on or before due: every paid invoice is correct
- CBP payment date: 15th working day, allowing for the Feb 16 holiday, is Feb 23, with funding due Fri Feb 20; correct
- Approver limits checked on authorized amounts: all correct, including HF-118429 to the Purchasing Manager and HF-118476 to the Controller
- Distribution: weight, entry-line and entered-value splits, GL accounts, class and project CP-2604 recomputed; each invoice ties to its authorized amount
- Cash schedule: payee groupings, date subtotals and total tie to the authorization
- Form compared with the blank: no labels changed, signatures and signature dates blank, all three sheets filled in
- Five notices checked for addressee, address, dates, amounts, reasons and requests: all match the inputs, one page each, dated February 13
- Figures and claims in the message checked against the files: all agree
- Page images viewed: no overlapping or cut-off text found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch totals: 19 invoices billed \$22,105.42, authorized \$19,261.26, not authorized \$2,844.16. With the CBP statement of \$26,330.19, total authorized is \$45,591.45 (billed with statement \$48,435.61). 14 invoices are paid as billed.
   - The work **agrees**
2. CBP statement 26HGC0418M02 is authorized in full at \$26,330.19 (duty \$25,654.86, MPF \$596.35, HMF \$78.98; 5 entries that agree with their entry summaries and PO values), by ACH debit on 02/23/2026. Funds must be in the duty account by Friday 02/20/2026. Approver: Controller.
   - The work **agrees**
3. Three invoices are paid in part. Lavigueur F-261224: linehaul billed at the superseded \$1,240 instead of \$1,140, with 23% fuel on it, so \$123.00 is cut and \$1,457.20 paid (RATE). Harbor & Frontier HF-118429: Leeds collection \$185 and UK export clearance \$75 belong to the seller under FCA Heathrow and are outside quote Q-26-0038, so \$260.00 is cut and \$2,885.60 paid (TERMS). Highgate 26-02012: duty advance \$1,410.58 and fee \$28.21 repeat entry HGC-6010520-6, already on the CBP statement, so \$1,438.79 is cut and \$125.00 paid (DUP).
   - The work **agrees**
4. Two invoices are not paid. Northway 447-190236-R1, \$827.67, is a rebill of PRO 447-190236, paid 02/05/2026 (DUP). Meridian DT-5580273, \$194.70, is duty on P-25815, bought DDP, so it belongs to the supplier (TERMS). Five notices are needed in all, one for each reduced or refused invoice.
   - The work **agrees**
5. Items that are correctly payable as billed: detention \$105.00 on F-261309 (08:05 to 11:35 on the dock log, less 2 free hours = 1.5 h at \$70); deficit weight on 447-193418 (4,620 lb billed as 5,000 lb, \$862.50) and on 447-202915; liftgate \$62.00 on 447-202915 (Annex, on the PO); HF-118402 at \$2,233.00, where rounding 9.216 to 9.22 W/M adds \$0.60, under the \$5.00 tolerance.
   - The work **agrees**
6. Cash schedule: 02/19 \$9,093.31 (Lavigueur 2,903.00; Harbor & Frontier 4,250.00; Northway 1,108.31; Highgate 832.00). 02/23 CBP \$26,330.19. 02/26 \$4,901.97 (Lavigueur 1,573.60; Harbor & Frontier 2,885.60; Northway 317.77; Highgate 125.00). 03/05 \$5,265.98 (Lavigueur 1,468.60; Harbor & Frontier 3,221.60; Northway 575.78).
   - The work **agrees**
7. Distribution by account: 5110 Freight-in \$15,005.18; 5120 Duty \$15,756.52; 5130 Brokerage \$832.00; 6340 Plant supplies \$77.48 (P-25820); 1590 project CP-2604 \$13,920.27 (P-25805: freight 3,221.60, duty and fees 10,573.67, brokerage 125.00). Total \$45,591.45.
   - The work **agrees**
8. Splits: F-261224 by weight, P-25795 \$693.73 and P-25796 \$763.47. HF-118402 by weight, P-25801 \$1,415.15 and P-25802 \$817.85. Ink entry duty and fees, P-25801 \$6,433.02 and P-25802 \$3,341.82. 447-199650 by weight, P-25819 \$279.93 and P-25820 \$77.48. Invoice 26-02007 entry by entry, with the \$68.00 for HGC-6010571-9 split by value \$35.90 and \$32.10.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
