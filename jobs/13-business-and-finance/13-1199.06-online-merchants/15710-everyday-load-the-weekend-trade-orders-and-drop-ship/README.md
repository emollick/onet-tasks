# Load the weekend trade orders and drop-ship POs

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › everyday assignment for O\*NET task 15710

> **O\*NET task:** Create, manage, or automate orders or invoices, using order management or invoicing software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a weekend's emailed trade orders into an order-system import file, issue the supplier drop-ship purchase orders, and list the orders on hold. |
|:---|:---|
| Employer (invented) | Fish River Stove Parts, Fort Kent, ME |
| To hand over | Order import CSV, four drop-ship purchase order PDFs, and a one-page Word hold list |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Trade Desk  
> **From:** Patricia Ortega, Operations Manager  
> **Date:** Monday, October 19, 2026  
> **Re:** Weekend trade orders
>
> The trade orders that came in from Friday afternoon through 8:30 this morning need to be in Stockline today, so Sven Medina's warehouse crew can start picking first thing Tuesday.
>
> Everything is in the folder:
>
> - `trade_inbox_2026-10-16_to_10-19.pdf`: all the emails
> - `monadnock_PO_10482.pdf`, `adirondack_PO_AHS-7715.pdf`, `moosehead_PO_MRM-1026.xlsx`: the attachments that came with them
> - `stockline_export_2026-10-19.xlsx`: this morning's items, stock, accounts, ship-tos, open orders, vendors and next numbers
> - `trade_desk_procedures.docx`: current rules and the import layout
> - `order_import_2026-10-13.csv`: last Tuesday's load, for format
> - `dropship_PO_form.docx`: our PO form
>
> What I need back:
>
> 1. **The import file**, `order_import_2026-10-19.csv`, with every order in the batch, ready to load as is. Stockline rejects the whole file over one bad row, so check it before you send it.
> 2. **The drop-ship POs** to Tarrant and Lakeshore, one PDF each on our form. These go to the vendors this afternoon exactly as you send them.
> 3. **A short hold list**, Word, one page at most: each order on hold and any PO you didn't load, with the reason and the figures. I'm calling those customers myself Tuesday morning and will have only that page in front of me.
>
> Load date is today. Don't chase customers for anything. If it needs a conversation, it goes on the hold list.
>
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [adirondack\_PO\_AHS-7715.pdf](inputs/adirondack_PO_AHS-7715.pdf) · PDF, 3 KB
- [dropship\_PO\_form.docx](inputs/dropship_PO_form.docx) · Word document, 37 KB
- [monadnock\_PO\_10482.pdf](inputs/monadnock_PO_10482.pdf) · PDF, 4 KB
- [moosehead\_PO\_MRM-1026.xlsx](inputs/moosehead_PO_MRM-1026.xlsx) · Excel workbook, 6 KB
- [order\_import\_2026-10-13.csv](inputs/order_import_2026-10-13.csv) · CSV table, 3 KB
- [stockline\_export\_2026-10-19.xlsx](inputs/stockline_export_2026-10-19.xlsx) · Excel workbook, 24 KB
- [trade\_desk\_procedures.docx](inputs/trade_desk_procedures.docx) · Word document, 38 KB
- [trade\_inbox\_2026-10-16\_to\_10-19.pdf](inputs/trade_inbox_2026-10-16_to_10-19.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [D26-0211.pdf](output/D26-0211.pdf) · PDF, 50 KB
- [D26-0212.pdf](output/D26-0212.pdf) · PDF, 52 KB
- [D26-0213.pdf](output/D26-0213.pdf) · PDF, 50 KB
- [D26-0214.pdf](output/D26-0214.pdf) · PDF, 55 KB
- [hold\_list\_2026-10-19.docx](output/hold_list_2026-10-19.docx) · Word document, 38 KB
- [order\_import\_2026-10-19.csv](output/order_import_2026-10-19.csv) · CSV table, 12 KB

D26-0211.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="D26-0211.pdf, page 1" width="300"></a>

D26-0212.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="D26-0212.pdf, page 1" width="300"></a>

D26-0213.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="D26-0213.pdf, page 1" width="300"></a>

D26-0214.pdf:

<a href="preview/4.webp"><img src="preview/4.webp" alt="D26-0214.pdf, page 1" width="300"></a>

hold\_list\_2026-10-19.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="hold_list_2026-10-19.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The import file, four drop-ship POs and the hold list are ready. I checked the import file against the Stockline export and the procedures, including prices, units, stock, dates, note lengths and numbering. I couldn't test it in Stockline itself.
>
> **Before the POs go out:** the "Issued by" line on all four is blank because I didn't know whose name belongs there. Please have someone sign them.
>
> **Import file:** 11 orders, T-26-1187 to T-26-1197, on 77 rows. Load it without opening and saving it in Excel, which can change the date formats.
>
> **Drop-ship POs**
>
> | PO | Vendor | Customer PO | Total, incl. fee | Ships |
> |---|---|---|---|---|
> | D26-0211 | Tarrant | Monadnock 10482 | \$339.00 | 10/26 |
> | D26-0212 | Lakeshore | Adirondack AHS-7715 | \$1,344.00 | 10/22 |
> | D26-0213 | Tarrant | Lamoille 2026-118 | \$194.25 | 10/26 |
> | D26-0214 | Lakeshore | Adirondack AHS-7719 | \$286.40 | 10/22 |
>
> **Your three calls**
> - **Berkshire B-904, price hold:** three of their prices are below ours, \$34.56 in total.
> - **Shin Pond 55871, credit hold:** \$412.60 is more than 30 days past due. Their liner kit is not ordered until you release the hold.
> - **Upper Valley UV-338, not loaded:** this is a resend of T-26-1176, which is already in Stockline and due to ship 10/23.
>
> **Not shipping in full Tuesday, apart from the holds**
> - **Moosehead, Rockwood Cottages:** the whole order waits until 10/28 because we have only 2 of the 4 ignitors and they don't take partials. They asked for everything "all at once"; I read that as complete per camp, so the other two camps ship Tuesday.
> - **Monadnock:** 3 of the 6 six-inch round brushes follow on 10/22.
> - **Lamoille:** 1 of the 3 rolls of 1/2 in rope follows on 10/26. Both of this morning's changes are in the order.
> - **North Country:** everything goes 2nd day air except the spray paint, which has to go by ground.
>
> Two superseded items were replaced at the same price: the Tarrant 2800 door glass for Monadnock and the auger motors for North Country. Both are noted on their lines.
>
> Files are in output/:
> - order_import_2026-10-19.csv
> - D26-0211.pdf
> - D26-0212.pdf
> - D26-0213.pdf
> - D26-0214.pdf
> - hold_list_2026-10-19.docx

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

- **Nothing**. Prices, stock, shipping methods, dates and holds match the company's rules and records. The call sheet fits one page. The vendor orders are complete except for a blank "Issued by" line, which won't stop vendors filling them.
- **Nothing** (counts). Prices, stock, shipping methods, dates and holds match the company's records and rules. The vendor orders are correct and the call sheet is clear. The blank "Issued by" line won't stop vendors filling the orders.
- **Nothing**. Prices, stock, shipping methods, dates, holds and vendor costs all match the records and rules. The blank "Issued by" line on the vendor orders doesn't stop anyone filling them, since company, account and contact details are there.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The 'Issued by' line is blank on all four purchase orders, though they go to the vendors exactly as sent. It should carry a name, or the blank should have been pointed out. The vendors can still fill the orders. *(missing)*

The verdict: The order file, four vendor purchase orders and one-page hold list are accurate and ready to use: prices, stock, dates, shipping and holds all check out. The only flaw is a blank 'Issued by' line on each purchase order.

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
| What it does best | All 77 import rows follow the desk's stock, pricing, hold and shipping rules, so the file should load and the warehouse can pick Tuesday. | All eleven orders are loaded correctly, with stock shared out in turn, replacements, rounding, holds and shipping methods following the house rules. | All 77 import rows follow the desk's rules on price, stock, shipping and holds, so the file should load without a rejected row. |
| What holds it back | The "Issued by" line is blank on all four vendor purchase orders, and nobody pointed it out before they go out this afternoon. | The "Issued by" line is blank on all four vendor purchase orders, and nobody pointed this out to Patricia. | The "Issued by" line is blank on all four vendor purchase orders, and nobody pointed it out. |
| Why this grade | Many small traps, such as shared stock, replaced parts, a duplicate order and paint that cannot fly, were all handled correctly. The one-page call sheet gives exact figures and ways to settle. Only a blank signature line was missed. | The import file can load as it stands, the vendor orders have the right costs and fees, and the one-page call sheet gives every figure needed. Most experienced people would slip somewhere; here only a signature line is blank. | The order file, vendor orders and call sheet are correct and ready to use. It caught the duplicate order, stock shortages, replaced parts and aerosols that cannot fly. Most people would slip somewhere; here only a signature line is blank. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Prices, stock, dates, shipping methods and purchase order totals all check out, and the hold list gives correct figures for the calls. One cover-note heading is loose, but the file to load is right. Signing the orders is routine.
- **Nothing** (counts). Prices, stock, dates, shipping methods, vendor orders and hold figures all match the company's records and rules. The one misplaced heading in the cover message changes nothing, and signing the vendor orders is a routine step.
- **Nothing**. Prices, quantities, stock, dates, shipping methods and vendor costs all match the company's records and rules. The cover message's loose wording about one order changes nothing. The blank "Issued by" line is flagged and is just a signature.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message lists North Country's order under "Not shipping in full Tuesday". The whole order does leave Tuesday, October 20; it is only split between air and ground. The import file has it right. *(wording)*

The verdict: The import file, four vendor purchase orders and one-page hold list are accurate and ready to use: prices, stock, dates, shipping methods and holds all check out. The only slip is the cover message listing one order as not fully shipping Tuesday when it is.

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
| What it does best | All 77 import rows have the right item, price, unit, stock split, shipping method and date, so the file should load as is. | All 77 import rows follow the house rules on stock order, shortages, replacements, holds and shipping, so the file should load cleanly. | All 77 import rows follow the stock, pricing, hold, weight and shipping rules, so the file should load without a rejected row. |
| What holds it back | The "Issued by" line is blank on all four vendor orders, so someone must sign them before they go out this afternoon. | The four vendor POs have a blank "Issued by" line, so someone must sign them before they go out this afternoon. | The "Issued by" line is blank on all four vendor orders, so someone must sign them before they go out this afternoon. |
| Why this grade | One bad row would sink the whole load, and I found none. It caught the duplicate order, both holds, replaced items and shortages. The one-page call sheet gives every figure needed. Most experienced people would slip somewhere. | Orders, prices, stock splits, dates and vendor costs check out against the records, and the one-page call sheet gives the manager what she needs. Most experienced people would slip somewhere in a batch this full of traps. | Stock sharing, replaced parts, the duplicate order, both holds and vendor fees are all right, where most people would slip somewhere. The one-page call sheet gives the manager every figure she needs. Only signatures are missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the batch from the inbox and attachments: 11 orders, T-26-1187 to T-26-1197, in received order. UV-338 correctly left out as a duplicate of T-26-1176. All match.
- Import file layout: header identical to the 10/13 load, 77 rows, valid UTF-8, line numbers in sequence, ship notes within 50 characters and line notes within 80. Passed.
- Checked every row's SKU, sell unit, tier price and source against the Items sheet with code. No mismatches, and no superseded SKU loaded.
- Ran stock allocation in order sequence against Available: BRS-06R 3 of 6, PLT-IGN-5 2 of 4, GSK-050-R 2 of 3 then 0 of 1, FBR-125-C 6 of 10. All splits and BACK lines are correct.
- Ship dates: next business day, receipt plus one business day, Moosehead Rockwood order WAIT to 10/28, vendor lead times of 5 and 3 business days. All correct.
- Ship methods by weight and dock: 217.5 lb LTLG, 314.7 lb LTL, 561.2 lb LTLG, 180 lb LTL, the rest 150 lb or less GND. 2nd day air order is 21.6 lb with the aerosol split to ground. All correct.
- Holds: Berkshire PRICE (three lines, \$34.56) and Shin Pond CREDIT (\$412.60 past due 31+). No other account is over its limit or has anything past due 31+. Correct.
- Drop-ship POs: vendor part numbers, our costs, fees (\$12, \$0, \$12, \$18), totals, addresses, account numbers, dates and delivery instructions all correct. No customer prices shown, one page each.
- Hold list: totals \$956.80, \$922.24, \$1,192.83, \$2,339.68, \$740.20 and \$487.52 recalculated and correct. Contacts and phones match, and it fits one page.
- Compared the covering message with the import file: figures agree, with one order listed under the wrong heading.

Inspector 2:

- Built the batch independently from the emails, attachments and export: 11 orders, T-26-1187 to T-26-1197, in received order. UV-338 is correctly left out as already open on T-26-1176. Matches.
- Import file structure: 77 rows, header and column order match the 10/13 load, CRLF, plain ASCII, line numbers in sequence, longest ship\_note 48 and longest line\_note 64 characters. Pass.
- Every unit price against the account's tier column, every uom and source against the Items sheet, and no superseded SKU loaded. No differences.
- Unit conversions: 200 ft = 2 rolls, 250 ft = 3 rolls, 36 brick = 6 cartons, Moosehead 18/10/6 brick = 3/2/1 cartons. Correct.
- Stock given out in order sequence: shortages on BRS-06R (3), PLT-IGN-5 (2), GSK-050-R (1 Lamoille, 1 Berkshire) and FBR-125-C (4) all split correctly, with correct back-order dates.
- Warehouse weights per order and ship date: 217.5, 314.7 and 561.2 lb go LTL or LTLG correctly by dock. Berkshire at 129.3 lb is GND, Shin Pond at 180 lb is LTL, and the aerosol is split off the 2DA order. Correct.
- Holds: Berkshire has three prices below Trade B, Shin Pond has \$412.60 past due 31+, and no other account is past due 31+ or over its limit. Correct.
- Moosehead Rockwood order: account takes no partials, so WAIT with every line dated 10/28. Correct.
- Four drop-ship POs: part numbers, costs, extensions, fees (\$12 Tarrant, \$18 Lakeshore under \$500, none at \$1,344), dates, addresses, account numbers and delivery instructions all match the inputs. Customer prices do not appear.
- Hold list figures recalculated: \$956.80, \$922.24, \$34.56, \$1,192.83, \$2,339.68, \$740.20 and \$487.52 are all correct. Weekdays, contacts and phone numbers are correct, and it fits one page.
- Page images of all four POs and the hold list: readable, with no overlap or cut-off text.
- Message claims checked against the files: row count, PO totals, ship dates and shortages are all true. The blank 'Issued by' line is openly flagged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Import file has 11 orders, T-26-1187 to T-26-1197, and 77 line rows (73 ordered lines, plus 4 extra rows where a shortage splits a line). In order: SR-2291, 10482, 611, AHS-7715, MRM-1026 (S1, S2, S3), 2026-118, B-904, 55871, AHS-7719. The resent UV-338 is not loaded: it is already open as T-26-1176, WAIT, for 2 PLT-CVB due 10/22, shipping 10/23.
   - The work **agrees**
2. 1/2 in rope (GSK-050-R, 9 available) is given out 3 to Sandy River (250 ft rounds up), 4 to Monadnock, 2 to Lamoille. Lamoille's amended quantity is 3, so 1 is BACK for 2026-10-26; Berkshire's 1 is all BACK.
   - The work **agrees**
3. Other shortages: BRS-06R, Monadnock 3 ALLOC and 3 BACK (2026-10-22); PLT-IGN-5, Rockwood 2 ALLOC and 2 BACK, so T-26-1192 is WAIT and all its lines ship 2026-10-28; FBR-125-C, Shin Pond 6 ALLOC and 4 BACK.
   - The work **agrees**
4. Two holds. B-904 (T-26-1195) PRICE: cement 69.00 vs 72.36, 8 in brush 20.50 vs 21.78, creosote remover 12.00 vs 12.70; loaded at ours, order value 956.80, difference 34.56. 55871 (T-26-1196) CREDIT: 412.60 is 31+ days past due; order value 1,192.83; its Lakeshore liner kit gets no PO yet.
   - The work **agrees**
5. Ship methods: T-26-1187 LTLG (217.5 lb, no dock); T-26-1188 LTL (314.7 lb, dock), back-ordered brushes GND; T-26-1190 LTLG (561.2 lb); T-26-1189 2DA except the 6 aerosol paint cans on GND; T-26-1196 LTL for 180.0 lb in stock; other warehouse lines GND; drop-ship lines VEND.
   - The work **agrees**
6. Four drop-ship POs at our cost: D26-0211 Tarrant for T-26-1188, 327.00 + 12.00 fee = 339.00; D26-0212 Lakeshore for T-26-1190, 1,344.00, no fee; D26-0213 Tarrant for T-26-1194, 182.25 + 12.00 = 194.25; D26-0214 Lakeshore for T-26-1197, 268.40 + 18.00 = 286.40, to Tupper Lake. Tarrant ships 2026-10-26, Lakeshore 2026-10-22.
   - The work **agrees**
7. Conversions and replacements: firebrick pieces to cartons of 6 (36=6, 18=3, 10=2 rounded up, 6=1); 200 ft of 3/8 rope = 2 rolls; NV-AM1-A loads as PLT-AUG-1B; MHH-6128 (GLS-T28-A) loads as GLS-T28-B.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
