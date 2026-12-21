# Match held supplier invoices to quotes and POs

[All jobs](../../../README.md) › [Office support](../../README.md) › [Procurement Clerks](../README.md) › everyday assignment for O\*NET task 2542

> **O\*NET task:** Compare suppliers' bills with bids and purchase orders to verify accuracy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check fifteen held electrical supply bills line by line against quotes, purchase orders and receipts, and list the exact correction each one needs. |
|:---|:---|
| Employer (invented) | Kessler-Dunn Electric, Ltd. (electrical contractor, about 1,100 employees), Dallas, TX |
| To hand over | Excel workbook with line match and corrections list |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Walsh, Credit Manager, Mockingbird Electric Supply <twalsh@mockingbirdsupply.com>  
> **To:** Ashley Torres, Purchasing, Kessler-Dunn Electric <atorres@kesslerdunn.com>  
> **Cc:** Clyde Fox; Henry Willis  
> **Date:** Tuesday, March 24, 2026, 8:12 AM  
> **Subject:** Acct 40718: 15 documents on hold, need your match by Friday
>
> Ashley,
>
> Christine Brown in your AP tells me 14 of our invoices and one credit memo are stuck because they didn't clear your match. That's \$237,202.62 net, the oldest from February 24. We close March 31 and I want this account clean before then.
>
> Please check every line against our quotes, your POs and change notices, and what your people actually received. Send me back one Excel workbook with two sheets:
>
> 1. **Line match.** Every line on all 15 documents: what we billed, what it should be (quantity, price, amount), the difference, and the reason where it's off. Include the lines that are right so I know they're settled. Same for freight and tax.
> 2. **Corrections.** One row per document: total billed, correct total with tax, the credit or additional charge, and what I need to fix. If a document is good as billed, say so. The billed column has to tie to our statement.
>
> I'll cut credits and rebills straight from the Corrections sheet, so I need amounts to the penny, with our document and item numbers.
>
> Our statement, the held invoices and our quotes are attached. Henry has put your POs with change notices and your receiving and voucher export in with them, so you have the full set.
>
> I'd like to do this once. Noon Friday, March 27, please.
>
> Tammy Walsh  
> Credit Manager  
> Mockingbird Electric Supply, Inc.  
> 214-555-0140

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KD\_Purchase\_Orders\_and\_Changes.pdf](inputs/KD_Purchase_Orders_and_Changes.pdf) · PDF, 24 KB
- [KD\_Receipts\_and\_Vouchers\_10442.xlsx](inputs/KD_Receipts_and_Vouchers_10442.xlsx) · Excel workbook, 13 KB
- [MES\_Invoices\_Held\_Acct40718.pdf](inputs/MES_Invoices_Held_Acct40718.pdf) · PDF, 41 KB
- [MES\_Quotes\_Awarded.pdf](inputs/MES_Quotes_Awarded.pdf) · PDF, 17 KB
- [MES\_Statement\_2026-03-23.pdf](inputs/MES_Statement_2026-03-23.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KD\_Invoice\_Match\_Acct40718.xlsx](output/KD_Invoice_Match_Acct40718.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tammy,
>
> The match is done. All 15 documents are in the attached workbook, with the two sheets you asked for. The billed column ties to your statement at \$237,202.62. The correct net is **\$217,606.91**, so you owe us credits of **\$19,595.71**.
>
> **Good as billed (5):** S1048213.003, S1049102.002, S1049655.002, S1049820.002, S1050120.002
>
> **To correct (10):**
>
> | Document | Credit | Why |
> |---|---|---|
> | S1049731.001 | 8,290.22 | Duplicate of S1049488.001, which we paid 02/25. Cancel it and don't rebill. |
> | S1049655.001 | 6,401.47 | 48 quarts of PVC cement billed as 48 cases; we received 4 cases. |
> | S1048213.004 | 2,400.00 | 3/0 and 500 kcmil wire billed above the firm quote. |
> | S1050120.001 | 643.00 | 4 LTG-A1 fixtures refused as damaged. |
> | S1049820.001 | 362.00 | Group B multiplier billed at 0.62; the quote is 0.58. |
> | S1050120.003 | 337.74 | Substitute wallpack was approved at \$112.00, not \$124.00. |
> | S1048590.001 | 333.23 | 200 connectors over our order, 100 short on another item, and tax charged on an exempt job. |
> | S1049377.001 | 308.52 | Panelboard freight was included in your quote. The PO number should also read 25131-022. |
> | CM1048213.01 | 300.00 | Your driver signed for 5 reels; only 3 were credited. |
> | S1049102.003 | 219.53 | 12 GFCIs short, less \$126.00 plus tax that you underbilled us on SW120W switches. |
>
> - **Our error:** Our PO STK-2603 shows item CHB075 at \$44.00. Your quote of \$47.00 governs, so S1049820.002 stands as billed.
> - **Shortages and refusals:** These rest on our receiving records, which run through March 17. If you have signed delivery tickets showing otherwise, send them before you cut those credits.
> - **Still open:**
>   - We haven't received 12 HGGF20W, 4 LTG-A1 or 100 ESSC100. Please bill them when they're delivered.
>   - 200 extra ESSC075 are at Pecan Hollow for your pickup.
>   - Two reels are still out, with a \$300.00 deposit to credit when they come back.
> - **Not covered:** The totals are before any cash discount. Payment timing is for Christine in AP.
>
> Ashley Torres  
> Purchasing, Kessler-Dunn Electric
>
> Attachment: `output/KD_Invoice_Match_Acct40718.xlsx`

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

- **Nothing**. Every billed line was checked against quotes, orders and receipts, and the corrections are right to the penny. The billed total matches the supplier's statement, and each fix is clear enough to issue credits from.
- **Nothing** (counts). Every billing error in the records is caught, priced to the penny and explained. The billed total matches the supplier's statement exactly, and the corrections sheet tells the credit manager what to fix on each document.
- **Nothing**. Every invoice line was checked correctly against quotes, orders and receipts. The billed total matches the supplier's statement to the penny, and each credit is clearly explained, so the supplier can issue corrections directly from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook checks every line on all 15 documents, ties to the supplier's \$237,202.62 statement and correctly finds \$19,595.71 in credits due. Each correction is explained clearly enough to act on, and nothing in it was found to be wrong.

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
| What it does best | It catches every billing error, including the duplicate invoice, quarts billed as cases and an underbilled switch, and ties to the statement to the penny. | Every billing error across 15 documents is caught, priced to the penny and tied to the statement, with the source cited on each line. | Every billing error is found, priced to the penny with tax, and tied exactly to the supplier's \$237,202.62 statement. |
| What holds it back | The line match sheet is wide and dense, with very small print and some tightly packed notes when printed. | The line sheet is wide and dense, with small print when printed, and many "none billed" freight rows. | The line sheet is wide and prints very small, so it is harder to read on paper than on screen. |
| Why this grade | All 15 documents are checked line by line with correct quantities, prices, freight and tax. The credit manager can issue credits straight from the Corrections sheet. Most clerks would miss at least one trap or the open-items notes. | I checked it against the invoices, quotes, orders and receipts, and found no errors. It catches the duplicate, overcharges, shortages, wrong tax and even an undercharge. The credit manager can issue credits straight from it. | It catches every trap, including the duplicate invoice, quarts billed as cases, an underbilled switch and uncredited reels. It leaves correct lines alone, so the credit manager can issue credits straight from it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every billed line agrees with the invoices, and the corrections follow the quotes, orders and receiving records. The total ties to the supplier's statement, so credits can be issued straight from the Corrections sheet.
- **Nothing** (counts). Every line agrees with the quotes, orders and delivery records I checked. The billed total matches the supplier's statement to the penny, and each correction states the item, amount and fix, so credits can be issued directly.
- **Nothing**. I checked all 15 documents against the quotes, orders, change notices and receipts. Every correction and tax figure holds, the billed total matches the statement, and the credits can be issued straight from the sheet.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook checks all 64 item lines plus freight and tax, ties to the \$237,202.62 statement, and correctly finds \$19,595.71 in credits due. Each correction is explained clearly enough to act on, and nothing in it was found to be wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every billing error across 15 documents is caught and priced to the penny, with source references and a billed total that ties to the statement. | It catches every billing error across the 15 documents, gives credits to the penny with item numbers, and ties exactly to the supplier's statement. | It catches every billing error across all 15 documents, including one in the supplier's favor, and ties to the statement to the penny. |
| What holds it back | The line sheet is wide and dense, with small print and repeated "none billed" freight rows that slow reading. | The line sheet is wide and dense, with small print and many columns, so it takes effort to read on paper. | The line sheet is wide and dense, with small print and many empty freight rows to read past. |
| Why this grade | I checked it against the quotes, orders and receipts and found no errors. It catches the subtle traps, including an undercharge against itself, and the supplier can issue credits straight from it. Most clerks would miss something. | Every quantity, price, freight and tax trap was resolved correctly, including an undercharge against the buyer's own side. The supplier can issue credits directly from it. Most experienced clerks would miss or muddle at least one item. | Every document I checked against the orders, receipts and invoices came out right. The supplier can issue credits straight from the second sheet, and open items are flagged. Most clerks would miss at least one of these traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Extracted all 64 billed lines from the invoice PDF and compared document, line number, item, UOM, per, quantity, price and amount with the Line match sheet: no differences
- Checked should-be prices against the five quotes, POs and change notices, including coil conversions, the Group B multiplier, firm copper, CHB075 quote over PO, and the CN 2 substitute price: all correct
- Checked should-be quantities against the receipts and earlier paid vouchers, including cumulative ESSC075 over the PO, short HGGF20W and ESSC100, refused LTG-A1, the strut on two receipts, and reel footage within 5%: all correct
- Confirmed S1049731.001 duplicates S1049488.001 (packing slip 77214, voucher V88521, paid 02/25/2026)
- Checked freight: panelboard \$285.00 disallowed under the quote note, A2 expedite \$485.00 allowed by CN 1: correct
- Recomputed tax at 8.25% or exempt for each document, to the penny: correct
- Checked reel deposits: 7 billed, 5 returned on RR-0418, 3 credited, so \$300.00 more credit is due and 2 reels are still out: correct
- Checked totals: billed 237,202.62 ties to the statement, correct net is 217,606.91, net credit is 19,595.71
- Traced the formulas and SUMIFS links between the sheets: ranges are complete, cached values are present, and nothing is hidden
- Compared the message's figures, document list and open items with the workbook and inputs: they agree
- Viewed all four page images: readable, with nothing cut off that affects use

Inspector 2:

- Parsed all 64 item lines from the invoice PDF and compared document, line, item, UOM, per, quantity, price and amount with the Line match sheet: no differences
- Reworked the correct quantity, price and amount for every line from the quotes, POs, change notices and receipts: all agree with the workbook
- Recomputed tax and totals: credits of 8,290.22, 6,401.47, 2,400.00, 643.00, 362.00, 337.74, 333.23, 308.52, 300.00 and 219.53 sum to 19,595.71; correct net is 217,606.91
- Billed column compared with the statement, by document and in total (237,202.62): ties
- Applied the PO terms: quote governs price (CHB075 at 47.00), 5% reel allowance (2,034 ft of bare copper), over-order quantity (200 ESSC075), refused goods (4 LTG-A1), freight allowed against approved expedite (CN 1), substitute price (CN 2), tax-exempt and resale jobs: all handled correctly
- Duplicate check: S1049731.001 repeats packing slip 77214, paid on S1049488.001 under voucher V88521: confirmed
- Reel deposits: 7 billed, 5 returned on RR-0418, 3 credited, 2 still out: confirmed
- Split strut receipt (1,000 + 500 ft) and MC cable coil price conversions: confirmed
- Traced the formulas in both sheets, including the Corrections SUMIFS links to Line match: ranges and results are correct
- Checked the wrong PO number on S1049377.001, the open items list and the cover message against the files: all accurate
- Looked at all four page images: readable, with both requested sheets present and freight and tax rows for every document

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall: billed \$237,202.62 net (ties to statement), correct \$217,606.91, net credit due \$19,595.71. Ten of 15 documents need a dollar correction; 64 item lines in all.
   - The work **agrees**
2. Good as billed, no correction: S1048213.003 (\$22,243.10; 2" EMT quantity raised and fittings added by CN 1), S1049102.002 (\$14,767.68; coil prices equal the per-M quote), S1049655.002 (\$29,444.89; 2,034 ft bare copper is within the 5% tagged-footage allowance, strut came in two receipts), S1049820.002 (\$5,497.80), S1050120.002 (\$11,117.06; \$485.00 expedited freight approved by CN 1). On S1049820.002 the PO shows CHB075 at \$44.00/C but the quote is \$47.00/C and the quote governs, so the bill is right and Kessler-Dunn's PO needs fixing.
   - The work **agrees**
3. S1049731.001: duplicate of S1049488.001 (same packing slip 77214, paid 02/25/2026). Credit in full, \$8,290.22. S1049655.001: PVC cement billed as 48 cases at \$134.40 instead of 48 quarts at \$11.20 (4 cases); line falls from \$6,451.20 to \$537.60. Credit \$6,401.47 with tax; correct total \$16,315.44.
   - The work **agrees**
4. S1048213.004: 3/0 billed \$4,210.00/M against \$3,985.00 quoted firm (-\$900.00) and 500 kcmil \$11,565.00/M against \$10,940.00 (-\$1,500.00). Credit \$2,400.00; correct total \$49,236.00. The seven \$150.00 reel deposits are allowed by the quote. CM1048213.01: credited 3 reels, 5 returned; a further \$300.00 credit is due, correct credit \$750.00.
   - The work **agrees**
5. S1049820.001: Group B connectors and tape billed at a 0.62 multiplier instead of 0.58 (WN-RED -\$96.00, WN-TAN -\$86.00, TAPE-BLK -\$128.00, TAPE-PH -\$52.00). Credit \$362.00; correct total \$6,321.80. S1048590.001: \$153.28 tax charged on an exempt school job, 1" connectors short 100 (-\$82.75), and 3/4" connectors 200 over the PO after the 1,200 already vouchered (-\$97.20, held for pickup). Credit \$333.23; correct total \$1,677.95.
   - The work **agrees**
6. S1049102.003: GFCI receptacles short 12 (-\$328.80), and switches underbilled at \$3.45 against \$4.35 quoted (+\$126.00). Net credit \$219.53 with tax; correct total \$6,837.07. S1050120.001: 4 Type A1 fixtures refused as damaged (-\$594.00). Credit \$643.00 with tax (\$643.01 if tax is figured on the difference alone); correct total \$34,368.73.
   - The work **agrees**
7. S1049377.001: \$285.00 freight charged although the quote allows freight on panelboards, plus its tax. Credit \$308.52 (tax recalculated on \$7,825.00 is \$645.56); correct total \$8,470.56. The PO number shown, 25131-002, should be 25131-022. S1050120.003: substitute wallpack LTG-W1B billed at \$124.00 against \$112.00 held by CN 2 (-\$312.00). Credit \$337.74 with tax; correct total \$12,058.83.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
