# Charge March consolidated invoices to hotels

[All jobs](../../../README.md) › [Office support](../../README.md) › [Procurement Clerks](../README.md) › everyday assignment for O\*NET task 2540

> **O\*NET task:** Calculate costs of orders, and charge or forward invoices to appropriate accounts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the delivered cost of six consolidated supplier invoices and one credit memo, and charge each hotel's share to the correct accounts in an upload-ready workbook. |
|:---|:---|
| Employer (invented) | Larkhaven Hospitality Management, Inc., Charlotte, NC |
| To hand over | Excel workbook (cost detail, distribution upload, hotel summary, tie-out) |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#procurement-charges** | Monday, March 23, 2026
>
> **Evelyn Wells** 8:41 AM  
> The March consolidated buy is ready to charge out to the hotels. Six invoices and one credit memo, all in Invoice_Packet_March_2026.pdf. I matched them to POs and receipts on Friday, so quantities and prices are good. Don't re-audit them.
>
> **Evelyn Wells** 8:44 AM  
> I need the full delivered cost of every line worked out by hotel and charged to the right account: goods net of discount, freight, tax. Use the receiving log for who got what. Follow the January charge guide exactly.
>
> One Excel workbook, built on Charge_Workbook_Template.xlsx, all four tabs filled in: Cost Detail, Distribution, Hotel Summary, Tie-Out. Keep the math as live formulas so I can trace any number back to its invoice.
>
> **Russell Ortiz** 8:52 AM  
> From my side: Distribution gets uploaded as is. Batch PCB-2603-01, period 2026-03. Every invoice has to foot to its invoice total to the penny or the import throws out the whole batch. Last month it was two cents on one invoice and we lost a day.
>
> Also, Green Mountain didn't charge tax. Put the use tax in this batch. I am not booking it by journal entry again.
>
> **Evelyn Wells** 8:55 AM  
> Hotel Summary goes straight to the controllers (Linda, Steven, Brenda, Christian), and they will check it. It needs to print cleanly and read without anyone calling me.
>
> Save it as Charge_Workbook_PCB-2603-01.xlsx. I need it by noon Wednesday, the 25th. Just the workbook, no write-up.
>
> *Files: Invoice_Packet_March_2026.pdf, Receiving_Log_March_2026.xlsx, Property_List.xlsx, Charge_Guide_Rev_2026-01.pdf, Charge_Workbook_Template.xlsx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Charge\_Guide\_Rev\_2026-01.pdf](inputs/Charge_Guide_Rev_2026-01.pdf) · PDF, 65 KB
- [Charge\_Workbook\_Template.xlsx](inputs/Charge_Workbook_Template.xlsx) · Excel workbook, 9 KB
- [Invoice\_Packet\_March\_2026.pdf](inputs/Invoice_Packet_March_2026.pdf) · PDF, 170 KB
- [Property\_List.xlsx](inputs/Property_List.xlsx) · Excel workbook, 7 KB
- [Receiving\_Log\_March\_2026.xlsx](inputs/Receiving_Log_March_2026.xlsx) · Excel workbook, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Charge\_Workbook\_PCB-2603-01.xlsx](output/Charge_Workbook_PCB-2603-01.xlsx) · Excel workbook, 134 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The charge workbook for PCB-2603-01 is done, with all four tabs filled in. All six invoices and the credit memo foot to their totals to the penny.
>
> | | Amount |
> |---|---|
> | Invoices less credit memo | \$227,461.77 |
> | Use tax on Green Mountain | \$1,547.66 |
> | **Charged to hotels (Hotel Summary total)** | **\$229,009.43** |
>
> **Russell**
> - **Use tax:** It is in this batch, charged to the same accounts as the goods, with one 2235 credit row for each of the 12 hotels. Green Mountain still foots to \$22,062.80.
> - **Penny adjustments:** Four invoices were off by 1 to 3 cents after rounding. I adjusted each one's largest row, as the guide says, and the adjustments are listed on Tie-Out.
> - **Upload:** The amounts on Distribution are live formulas. If your import only takes plain values, paste that tab as values first.
>
> **Evelyn**
> - **Twin City Arts (128):** It opens April 21, so everything it received goes to pre-opening costs. The exception is its two luggage carts, which go to FF&E.
> - **Luggage carts:** All five are FF&E at \$1,385.00 each. They went to hotels 101, 128 and 204.
> - **Harris Boulevard Inn:** Ferncliff's shipments under the old code are charged to University Place (107).
> - **Reems Creek (122):** The \$1,146.36 sheet credit goes back to Rooms linen. Towels and robes requested by the spa are charged to Spa.
> - **My account choices:** The guide doesn't name two items. I put laundry bags and vanity kits in guest supplies, and bar mops in linen as kitchen towels.
>
> **Hotel Summary** prints on five landscape pages, and no hotel splits across a page. Each subtotal names the controller, and short notes at the end cover the likely questions.
>
> I added three supporting tabs after the template's own: Invoice Data, Freight and Lookups. The Cost Detail formulas point to them, so you can trace any amount back to its invoice line. Cost Detail carries fractions of a cent, so its total is \$0.05 below the Hotel Summary; Tie-Out shows that difference.
>
> The workbook is `output/Charge_Workbook_PCB-2603-01.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven documents match their totals to the penny, every delivery line is charged to the right hotel and account, the missing tax is included, and the controllers' summary prints cleanly.
- **Nothing** (counts). I recalculated every charge from the receiving log and invoices and it matched. Each invoice adds up to the penny, the use tax is included, accounts follow the guide, and the hotel summary prints clearly with helpful notes.
- **Nothing**. Every invoice matches its total to the penny, each hotel is charged for what it received, the missing tax is included, the charge rules are followed, and the controllers' summary prints cleanly with clear notes.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook charges every received item to the right hotel and account, and each invoice matches its total to the penny. Use tax is included, the formulas are live, and the hotel summary prints cleanly with clear notes. No mistakes were found.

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
| What it does best | Every invoice foots to the penny, with live formulas running from the invoice lines through each receiving line to the hotel charges. | Every invoice foots to the penny through live formulas, with special hotels, use tax and the return credit all charged by the guide. | All 501 receiving lines are costed and coded with live formulas, and every invoice ties to the penny, use tax included. |
| What holds it back | Three added support tabs and long lookup formulas make the workbook a little heavier to follow than the template alone. | Three extra support tabs and a block of dense notes under the Hotel Summary give readers slightly more to wade through. | Extra support tabs and dense notes under the Hotel Summary give controllers a little more to wade through than they need. |
| Why this grade | All 501 receiving lines are charged to the right hotel and account, use tax is booked, special cases are handled, and the batch balances exactly. The controllers' summary prints cleanly and explains itself. Most professionals would slip somewhere. | All 501 receiving lines are charged to the right hotel and account, and all seven documents match their totals exactly. The upload and controller summary are ready to use. Most clerks would slip on at least one rule. | Every invoice matches its total exactly, and tricky cases (renamed hotel, unopened hotel, returned sheets, untaxed vendor) are charged by the guide. The upload and controller summary look ready to use, where most clerks would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every receiving line is charged to the right hotel, tax matches the invoices, and each invoice foots to the penny. The hotel summary is clear. The loose safety check and a miscount in the message change no figures.
- **Nothing** (counts). Every receipt is charged to the right hotel and account, every invoice matches to the penny, and the use tax is included. The weak check and the miscount in the message change no figures.
- **Nothing**. Every receipt is charged to the right hotel and account, all seven documents match to the penny, and use tax is included. The self-balancing check and the miscount in the message change no figure anyone will use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Tie-Out check forces every invoice to match by pushing any gap, however large, into a 'penny' adjustment. A later typing error would still show a 0.00 difference. It should be capped at a few cents or flagged. The delivered figures are correct. *(does not work)*
2. The cover message says the charge guide doesn't name two items, then lists three: laundry bags, vanity kits and bar mops. The count should be three; the account choices are reasonable. *(wording)*

The verdict: The workbook charges every received item to the right hotel and account, matches all seven documents to the penny, includes the use tax and prints cleanly. Its one weakness is a tie-out check that would hide errors if someone edits the figures later.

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
| What it does best | Every receiving line is costed and charged to the right hotel and account, and all seven documents match their totals to the penny with live formulas. | Every invoice foots to the penny, with all the charge guide's special cases handled correctly and live formulas tracing back to invoice lines. | Every received line is charged to the right hotel and account, and all seven documents match their totals to the penny with traceable formulas. |
| What holds it back | The penny adjustment absorbs a gap of any size, so a later typing error would still show a zero difference on the check tab. | The penny adjustment absorbs any size of gap, so a later typing error would still show a zero difference on Tie-Out. | The tie-out check absorbs any gap as a penny adjustment, so a later typing error would not show up. |
| Why this grade | It handles every trap in the files: the renamed hotel, the unopened hotel, use tax, the returned sheets and rounding. The batch can be uploaded and the summary sent out as it stands. The slips are harmless. | The charges are right, the upload should go through, and hotel controllers get a clean summary with helpful notes. Most experienced clerks would miss at least one special rule or leave a penny out. Its flaws are minor. | It handles the traps correctly: renamed hotel, unopened hotel, split deliveries, returned sheets and missing tax. The upload balances and the controllers' summary prints cleanly. Most professionals would slip somewhere; the flaws here are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 501 receiving-log lines independently (quantity, pack conversion, 4% discount on P items only, freight, tax, account): every Cost Detail row matched, none missing or extra
- Regrouped by invoice, PO and account: all 142 cost rows on Distribution matched; the only differences were the five freight or tax cells that carry the listed penny adjustments
- Footed each invoice: 119,180.98; 23,763.37; 20,494.09; 34,392.93; 8,713.96; 22,062.80; credit (1,146.36). All agree with the packet
- Use tax: 12 hotel 2235 rows total 1,547.66, and each equals the sum of that hotel's rounded tax rows
- Special cases checked and correct: 128 pre-opening and FF&E, CLTHB charged to 107, 900 samples to 60-5340, Reems Creek return and spa lines, lock batteries to 5640
- Penny adjustments sit on the largest row of each invoice, as the guide requires
- Upload layout: headers match the template, entity codes match the Property List, dates are mm/dd/yyyy, and Line Desc is 30 characters or fewer
- Hotel Summary subtotals and grand total of 229,009.43 agree with Distribution; it prints on five clean landscape pages with no hotel split
- Changed one Cost Detail quantity (I2 from 9 to 12) and recalculated: Tie-Out Difference still showed 0.00

Inspector 2:

- Rebuilt all 501 receiving-log lines from the invoices, log, Property List and Charge Guide (pack conversion, 4% discount on P items only, freight method, county tax): all 501 Cost Detail rows match on account, quantity, net, freight and tax.
- Compared my 142 invoice/PO/account totals with Distribution: no missing or extra rows; the only differences are the four penny adjustments disclosed on Tie-Out, each on that invoice's largest row.
- Summed Distribution by invoice: all six invoices and CM-30952 foot to the printed totals to the penny, \$227,461.77 for the batch.
- Green Mountain use tax: \$1,547.66 on goods plus freight at county rates, 12 credit rows to 2235, each equal to that hotel's rounded tax rows; the invoice still foots to \$22,062.80.
- Special cases: CLTHB charged to 107, 128 to 1870 with carts in 1560, corporate to 900-60-5340, spa requests to dept 35, and the RTV credited to 122-10-5310 with discount and tax. All correct.
- Second-pallet and back-order lines: charged on quantity received, and cartons tie to every invoice (538, 313, 425, 220, 144, 86).
- Distribution layout: template headers unchanged, entity and vendor codes correct, period and date formats correct, Line Desc no longer than 30 characters, no stray total row.
- Hotel Summary: every row agrees with Distribution, the grand total is \$229,009.43, and no 2235 rows appear.
- Recalculated the whole workbook in LibreOffice: no errors and no value changed from the saved figures.
- Printed Hotel Summary to PDF: five landscape pages, headers repeat, no hotel splits across pages, nothing cut off, controllers correct.
- Checked the message's figures and claims against the workbook: all hold except one miscount of items.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch net total is \$227,461.77: 884213 \$119,180.98; FGA-0617733 \$23,763.37; 2603-40418 \$20,494.09; SI-117906 \$34,392.93; QC 55082 \$8,713.96; 26-1194 \$22,062.80; CM-30952 -\$1,146.36. Each invoice's distribution rows must sum exactly to these.
   - The work **agrees**
2. Use tax on Green Mountain 26-1194 is \$1,547.66 when rounded by distribution row (\$1,547.65 by county; a cent or two either way is rounding): goods \$21,650.00 plus freight \$412.80, at each hotel's county rate, debited with the goods and credited to HHH-00-2235, one credit row for each of 12 hotels.
   - The work **agrees**
3. Total cost charged to hotels and corporate, excluding the 2235 credits, is \$229,009.43 (\$227,461.77 plus \$1,547.66 use tax).
   - The work **agrees**
4. Cost by location (within a few cents for rounding): 101 \$29,234.08; 104 \$10,083.09; 107 \$12,353.28; 110 \$19,929.14; 113 \$17,735.38; 116 \$10,117.77; 119 \$9,942.22; 122 \$28,621.68; 125 \$22,982.99; 128 \$37,813.39; 201 \$9,187.86; 204 \$20,409.51; 900 \$599.04. Ferncliff receipts under old code CLTHB belong to 107.
   - The work **agrees**
5. Twin City Arts (128) is not open until 04/21/2026, so all its receipts go to 128-00-1870, \$34,842.83, except two luggage carts at \$1,385.00 each, which go to 128-00-1560, \$2,970.56 with freight and tax.
   - The work **agrees**
6. FF&E (1560) totals \$7,419.46 for five luggage carts: 101 two at \$2,977.50, 128 two at \$2,970.56, 204 one at \$1,471.40.
   - The work **agrees**
7. Spa items at Reems Creek go to department 35: 122-35-5310 \$2,793.42 (robes and six cases of bath towels) and 122-35-5320 \$981.30 (slippers and massage lotion, PO CP-260218). Rooms linen 122-10-5310 is \$10,039.65 after the \$1,146.36 credit memo.
   - The work **agrees**
8. Costing follows the guide: the 4% Piedmont discount (\$4,214.75) applies only to P lines, not shower curtains or robes; Piedmont, Sandhills and Green Mountain freight is spread by cartons (538, 220, 86); Ferncliff freight uses billed location amounts; Metrolina delivery is \$22.50 per stop; Queen City has none. The result is 142 cost rows plus 12 use tax credit rows when there is one row per invoice, PO and account.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
