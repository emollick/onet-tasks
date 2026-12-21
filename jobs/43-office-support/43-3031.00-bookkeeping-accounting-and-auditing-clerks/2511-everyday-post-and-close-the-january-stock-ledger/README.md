# Post and close the January stock ledger

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › everyday assignment for O\*NET task 2511

> **O\*NET task:** Maintain inventory records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post January's paper, envelope and plate receipts, job issues, stock memos and count adjustments to a printer's inventory ledger and produce the month-end stock records. |
|:---|:---|
| Employer (invented) | Manchester Litho & Mailing, Inc., Richmond, VA |
| To hand over | Excel workbook (stock ledger, stock status, job charges, recap with month-end entry) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Lawrence, Controller <alawrence@manchesterlitho-rva.com>  
> **To:** Stephen Little <slittle@manchesterlitho-rva.com>  
> **Date:** Tuesday, February 3, 2026, 8:47 AM  
> **Subject:** January stock ledger
>
> Stephen,
>
> Between meetings so this is quick. I need the stock ledger posted for January and closed out. I book the usage entry off your Recap tomorrow afternoon, and Joan Duncan wants the stock status before she places paper orders Thursday.
>
> Everything is attached:
>
> - December ledger (final, ties to the G/L, so open January from it)
> - January receiving reports, already priced by A/P
> - Stock requisition export from the job system. I ran it this morning so it has a couple of February days on the end.
> - Ruben's stock memos, four of them
> - Ruben's count sheet from Saturday. Andrew has signed off on adjusting to it.
>
> Send me back one Excel workbook, Stock_Ledger_2026-01.xlsx, set up the same as December: Posting Notes and Item Master carried forward, then Ledger, Stock Status at January 31, Job Charges, and Recap with the month-end entry at the bottom. Every transaction on its own line with running balances, please, not one lump per item. The auditors pull from the ledger in March.
>
> Posting Notes tab has how we do it if you get stuck on anything. No changes to reorder points or anything else in Item Master this month.
>
> No need to write me a memo, just the workbook. I'm in with the bank until 2.
>
> Thanks,  
> Astrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Count\_Sheet\_2026-01-31.pdf](inputs/Count_Sheet_2026-01-31.pdf) · PDF, 3 KB
- [Receiving\_Reports\_Jan2026.pdf](inputs/Receiving_Reports_Jan2026.pdf) · PDF, 16 KB
- [Stock\_Ledger\_2025-12.xlsx](inputs/Stock_Ledger_2025-12.xlsx) · Excel workbook, 52 KB
- [Stock\_Memos\_Jan2026.docx](inputs/Stock_Memos_Jan2026.docx) · Word document, 37 KB
- [Stock\_Requisitions\_Jan2026.csv](inputs/Stock_Requisitions_Jan2026.csv) · CSV table, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stock\_Ledger\_2026-01.xlsx](output/Stock_Ledger_2026-01.xlsx) · Excel workbook, 62 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Astrid,
>
> `Stock_Ledger_2026-01.xlsx` is posted and closed, set up the same as December. It opens from December's closing balances, and the Recap ties to Stock Status with no difference.
>
> **Month-end entry, 1/31/26**
>
> | Acct | Debit | Credit |
> |---|---|---|
> | 1400 WIP – Stock | 48,418.94 | |
> | 5240 Pressroom | 962.17 | |
> | 5250 Bindery | 47.21 | |
> | 6410 Office | 118.00 | |
> | 5290 Inventory Adjustments | 328.06 | |
> | 1310 Paper | | 35,983.19 |
> | 1320 Envelopes | | 8,312.07 |
> | 1330 Plates & Ink | | 5,579.12 |
> | **Total** | **49,874.38** | **49,874.38** |
>
> Ending inventory is 62,277.20.
>
> **Check with A/P before you tie to the G/L**
> - **RR-5251 (Seaboard, PO 8869):** there was no invoice as of 1/31, so I posted it at PO prices, 4,916.46. If A/P hasn't accrued it, the G/L will be short by that amount.
> - **SM-26-03 (Piedmont return):** 296.00 came out of stock on 1/20. The G/L needs the matching vendor credit in January.
>
> **For Joan**
> - **At or below reorder point:** ST080-2335, ST100-2335, GC100-2028 and OF050-2335. OF050-2335 is the tightest, at 700 sheets against a reorder point of 7,000.
> - **February pulls not in the status:** net pulls on 2/2 and 2/3 take ST100-2335 from 8,170 to about 4,320. No other item drops to its reorder point.
> - **No movement:** BD18-2840 is newly flagged (last activity 1/14/25). EN10W-RC is still flagged.
>
> **How I handled a few items**
> - **Req 48259 line 1:** the 9,000 sheets are posted to the silk, ST100-2335, per SM-26-04. The job system still shows the gloss, so the two won't match on that line. The ledger line cites the memo.
> - **OF060-2335:** adjusted to the second count, 32,200 sheets.
> - **Not posted:** the two voided reqs and everything dated February.
> - **Freight and fuel surcharges:** 357.50 on the receiving reports is left out of stock cost, for A/P to code to 5150.
> - **Item Master:** only the month heading changed.
> - **Receipt amounts:** these are now formulas showing the invoice or PO price, where December had typed figures. The auditors can trace them that way.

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

- **Nothing**. Every January withdrawal, delivery, memo and count is posted correctly. February and cancelled items are left out, the wrong paper code is fixed, and opening balances match December. The month-end entry balances, so it can be booked.
- **Nothing** (counts). Every January receipt, requisition, memo and count was re-traced and recalculated, and all agree. Quantities, values, reorder flags and job charges are right, and the month-end entry balances, so it can be booked and ordered from.
- **Nothing**. I rebuilt the month from the source papers and every ledger line and balance matched to the cent. The month-end entry balances, the reorder flags are right, and the layout follows December's.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The January stock ledger is complete and correct. Every posting matches the source papers, the month-end entry balances at \$49,874.38, ending stock of \$62,277.20 ties out, and the reorder flags are right. It can be booked and ordered from as it stands.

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
| What it does best | All 229 January postings match an independent rebuild to the cent, including the recut, vendor return, miscoded requisition and second count. | Every January transaction is posted correctly on its own line, and the recap, stock status and month-end entry all tie to the penny. | Every January transaction is posted correctly with live running balances, and the recap ties to stock status with a balanced month-end entry. |
| What holds it back | Reorder flags and last-activity dates are typed in rather than calculated, and nothing points out the unusual items, though December worked the same way. | It gives no brief heads-up on judgment items, such as the receipt priced at PO or paper nearly run out. | It leaves small matters unflagged, such as the receipt still at purchase-order price, beyond a brief note on the ledger line. |
| Why this grade | Every trap in the source papers was handled by the house rules, the inventory ties out with no difference, and the entry balances. Most experienced clerks would slip at least once across this many postings. | All 179 valid stock requisition lines are posted, and voids, February items, the miscoded ticket, second count and freight are handled by the rules. The controller can book the entry as is; most clerks would slip somewhere. | It avoided every trap in the source papers: voided and February requisitions, a wrong stock code, freight, a second count and a vendor return. The controller can book the entry as it stands; most clerks would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every January stock movement is posted to the right item, month and job. Opening balances match December, counts are applied, totals agree, and the month-end entry balances. The controller can book it and purchasing can order from it.
- **Nothing** (counts). I recalculated every January posting from the source papers and all matched. The balances, reorder flags and month-end entry agree, the layout follows December, and the message flags the open supplier items clearly.
- **Nothing**. Recalculating January from the source papers matched every ledger line and closing balance. The summary agrees with the stock list, the month-end entry balances, and the layout follows December, so both the entry and paper orders can proceed.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The January stock ledger is complete and correct: every posting, running balance, reorder flag, job charge and the month-end entry matches the source papers. It follows December's layout, and nothing was found wrong with it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every January transaction is posted correctly on its own line, with live formulas carrying through to a balanced month-end entry. | Every January transaction is posted correctly under the house rules, with live formulas, and the ledger, stock status, job charges and month-end entry all tie. | Every January transaction is posted correctly with live running balances, and the recap, stock status and month-end entry all tie to the cent. |
| What holds it back | The cover message runs long for a controller who said she did not need a memo. | The covering message is longer than a controller who said she wanted no memo needed, and repeats the entry already in the workbook. | The covering message runs longer than a controller who asked for no memo wanted, and some of it repeats routine handling. |
| Why this grade | I re-checked all 179 stock requests, plus the deliveries, memos and counts, and found no errors. It avoids every trap in the files, matches December's layout, and warns about a missing invoice and low stock. | The traps in the source files (miscoded stock, voided slips, February items, recount, freight, vendor return) were all handled correctly. The books balance, the entry is ready to record, and the cautions for accounts payable and the buyer are useful. | I rechecked every posting and found no errors, including the miscoded paper, voided slips, second count and uninvoiced delivery. Most clerks would slip on at least one. It also warns the buyer about February usage. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole January ledger in code from the December closing balances, 16 receiving reports, requisition CSV, 4 memos and count sheet: all 229 transaction lines match on quantity, amount, running balance, date, type and posting order
- Opening balances for all 38 stock codes agree with the December closing balances (49,454.32 total)
- Receipts: pack conversions, CWT extensions on M weight, per-M, per-LB and per-box prices all agree; freight and fuel of 357.50 correctly left out; RR-5251 at PO prices = 4,916.46
- Memos: recut moved 894.48 with no gain or loss, scrap at average cost, vendor return at 29.60/M = 296.00, req 48259-1 posted to the silk
- Voided reqs 48231 and 48237 and all February lines are excluded
- Counts: all 14 items have a CT line, including zero lines; OF060-2335 uses the second count of 32,200
- Stock Status: quantities, values, ORDER and NO MVMT flags, and last activity dates all agree with my rebuild
- Job Charges: all 64 jobs and 3 departments agree by account, in job number order, with correct customer names
- Recap and month-end entry agree: 49,874.38 each side, ending inventory 62,277.20, difference zero
- Recalculated the workbook in LibreOffice: no errors and no changes from the saved values; the SUMIFS ranges I inspected reach the last ledger row
- Posting Notes and Item Master compared with December: only the month heading differs
- Message claims checked, including the February effect on ST100-2335 (about 4,320) and no other item dropping to its reorder point: all true
- Looked at the count sheet and receiving report images and a sample of the workbook page images: source figures read correctly and the pages viewed are legible

Inspector 2:

- Rebuilt the January ledger independently from the December balances, receiving reports, requisition export, memos and count sheet: all 229 transaction lines match on date, type, reference, order, quantity, amount and running balance
- Opening balances for all 38 items agree with December's Stock Status
- Receipt pricing checked (CWT on M weight, per M, per LB, per box), including RR-5251 at PO price; freight and fuel surcharges of 357.50 correctly left out
- Four memos checked: recut dollar-neutral at 894.48, scrap 106.29, vendor return 296.00 at receipt price, 9,000 sheets moved to the silk
- All 14 counted items have a CT line, including zero lines; OF060-2335 uses the second count of 32,200
- Voided reqs and February transactions are excluded; customer-owned stock carries no dollars
- Stock Status reorder points, ORDER and NO MVMT flags and last activity dates recomputed for every item: all match
- Job Charges: every job and department matches by account, with correct customer names and job order
- Recap differences are zero; the month-end entry balances at 49,874.38 and goes to the right accounts
- Recalculated the workbook in LibreOffice: values identical to those stored, no formula errors
- Posting Notes unchanged; Item Master differs only in the month heading; tab order, freeze panes, print titles and column widths match December
- Claims in the message checked (RR-5251 4,916.46, ST100-2335 to 4,320 after February pulls, no other item dropping to its reorder point, flags): all true
- Looked at page images of the notes, ledger, status, job charges and recap: readable, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ending inventory at 1/31/26 is \$62,277.20: 1310 Paper \$45,889.38, 1320 Envelopes \$9,535.02, 1330 Plates & Ink \$6,852.80. Opening was \$49,454.32; moving average by item, extensions rounded to the cent (differences of a few cents from rounding are fine).
   - The work **agrees**
2. January receipts total \$62,993.26 (paper \$45,183.36, envelopes \$10,188.10, plates & ink \$7,621.80) from 16 receiving reports, 32 lines. CWT prices are extended on M weight; freight and fuel surcharges are left out; RR-5251 is at PO price; RR-5241 (customer-owned) carries quantity only.
   - The work **agrees**
3. 229 January postings besides balance-forward lines: 32 receipts, 179 requisition lines, 4 stock memo lines, 14 count lines. Excluded are 14 February requisition lines and two VOID reqs (48231, 48237).
   - The work **agrees**
4. Req 48259 line 1 (9,000 sheets, job 26-0055) is posted to ST100-2335, not GT100-2335, per SM-26-04. Ending ST100-2335 is 8,170 sheets, \$1,352.58; GT100-2335 is 36,450 sheets, \$5,955.71.
   - The work **agrees**
5. Stock memos: recut moves 4,000 sheets off GT100-2840 and 8,000 onto GT100-2028 at the same dollars (nets to zero in 1310); scrap of 1,150 sheets OF060-2335 is \$106.29; vendor return of 10,000 EN10W comes out at the RR-5243 price of \$29.60/M, \$296.00.
   - The work **agrees**
6. Count adjustments net to -\$221.77: GT100-2335 -275, ST100-2335 +120, GC100-2840 -45, BD14-2840 -85, OF060-2335 -400 (second count, 32,200), EN10W -500, EN10S +250, PL40 -9; the other six counted items agree with the book.
   - The work **agrees**
7. Month-end entry: Dr 1400 WIP \$48,418.94, Dr 5240 \$962.17, Dr 5250 \$47.21, Dr 6410 \$118.00, Dr 5290 \$328.06; Cr 1310 \$35,983.19, Cr 1320 \$8,312.07, Cr 1330 \$5,579.12; totals \$49,874.38. Job Charges lists 64 jobs totaling the 1400 debit.
   - The work **agrees**
8. Stock Status flags: ORDER on ST080-2335 (7,950), ST100-2335 (8,170), GC100-2028 (2,475) and OF050-2335 (700). NO MVMT on EN10W-RC (last 9/17/24) and, new this month, BD18-2840 (last 1/14/25).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
