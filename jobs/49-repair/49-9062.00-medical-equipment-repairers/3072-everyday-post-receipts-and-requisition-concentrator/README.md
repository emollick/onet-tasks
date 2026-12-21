# Post receipts and requisition concentrator parts

[All jobs](../../../README.md) › [Repair](../../README.md) › [Medical Equipment Repairers](../README.md) › everyday assignment for O\*NET task 3072

> **O\*NET task:** Research catalogs or repair part lists to locate sources for repair parts, requisitioning parts and recording their receipt.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post a week's packing slips to the parts log, identify parts for 14 oxygen concentrator repairs, and fill out vendor requisitions for tickets and restock. |
|:---|:---|
| Employer (invented) | Leon Creek Concentrator Service, San Antonio, TX |
| To hand over | Updated parts log workbook and requisition workbook with one form per vendor |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; Gemini 4 Neon: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Melissa Smith <melissa@leoncreekservice.com>  
> **To:** Kai Scott <kai@leoncreekservice.com>  
> **Date:** Thursday, January 22, 2026, 11:20 AM  
> **Subject:** Weekly parts order and receiving
>
> Kai,
>
> This week's parts run is yours. I sign orders Friday at 2:00, so I need it by noon Friday.
>
> Do it in this order.
>
> 1. Post the four packing slips to the parts log. Opal counted every box and wrote what she found on the slips. Go by her count, not the printed quantity. Update Receiving, PO Lines, Stock, and any ticket that was waiting on those parts.
> 2. Work the 14 bench sheets, tickets 26-0031 through 26-0044. Keith and Sophia wrote what each unit needs in plain words. You find the part numbers. Enter every part on Ticket Parts and show whether it comes off the shelf, off an open PO, or has to be bought.
> 3. Requisition what we have to buy, for the tickets and for restock, on our form.
>
> My rules are on the first tab of the parts log. Follow them as written. Use today's date on everything you enter except receipts, which take the date stamped on the slip.
>
> Send me back two Excel files:
>
> - **parts_log.xlsx**, updated on the same tabs. Keep the old entries.
> - **requisitions_2026-01-22.xlsx**, one tab per vendor on the requisition form, filled in and ready for my signature.
>
> I will be calling the vendors about anything short, wrong or damaged, so your remarks on Receiving have to tell me the line, the quantity and the problem without my opening a box. I check the prices and part numbers against the lists before I sign. One wrong serial break and we pay return freight on it.
>
> Attached: the parts log, the blank requisition form, the bench sheets, the packing slips, the Halvorsen and Corvane parts lists, Halvorsen's price list and the Gulf Plains catalog. Corvane's prices are on the last page of its parts list.
>
> Melissa  
> Leon Creek Concentrator Service

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bench\_sheets\_jan16-21.pdf](inputs/bench_sheets_jan16-21.pdf) · PDF, 31 KB
- [corvane\_cv525\_parts\_list\_and\_prices.pdf](inputs/corvane_cv525_parts_list_and_prices.pdf) · PDF, 23 KB
- [gulf\_plains\_concentrator\_catalog\_2026.pdf](inputs/gulf_plains_concentrator_catalog_2026.pdf) · PDF, 38 KB
- [halvorsen\_dealer\_prices\_2026.xlsx](inputs/halvorsen_dealer_prices_2026.xlsx) · Excel workbook, 10 KB
- [halvorsen\_meridian\_parts\_list.pdf](inputs/halvorsen_meridian_parts_list.pdf) · PDF, 28 KB
- [packing\_slips\_jan20-22.pdf](inputs/packing_slips_jan20-22.pdf) · PDF, 25 KB
- [parts\_log.xlsx](inputs/parts_log.xlsx) · Excel workbook, 32 KB
- [requisition\_form.xlsx](inputs/requisition_form.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [parts\_log.xlsx](output/parts_log.xlsx) · Excel workbook, 35 KB
- [requisitions\_2026-01-22.xlsx](output/requisitions_2026-01-22.xlsx) · Excel workbook, 12 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Melissa,
>
> The parts log is updated and the three requisitions are ready for you to sign. Ticket 26-0039 is over its limit and needs your call to the customer, preferably before you sign Halvorsen.
>
> | Req. | Vendor | Lines | Subtotal | Freight | Total |
> |---|---|---|---|---|---|
> | LC-1190 | Corvane | 3 | \$176.90 | \$16.00 | \$192.90 |
> | LC-1191 | Gulf Plains | 11 | \$308.45 | Free | \$308.45 |
> | LC-1192 | Halvorsen | 10 | \$560.30 | \$18.50 | \$578.80 |
>
> **Vendor calls**
> - **Gulf Plains, LC-1188 line 1 (GP-2210):** short 2 Meridian 5 intake filters. One pack was open with 8 in it. Their slip gives 10 days to report, so call by January 31.
> - **Gulf Plains, LC-1188 line 3 (GP-3502):** both flowmeters are wrong. The boxes say 0-10, but the meters inside are 0-5. Tickets 26-0025 and 26-0037 are waiting on the right ones. LC-1191 orders one more for stock, so ask them to check the meter and not just the box.
> - **Corvane, LC-1189 line 1 (525-401):** one sieve bed set has a fitting broken off. Opal took photos. No ticket is waiting on it.
> - **Halvorsen, LC-1187 line 2 (710412):** one valve is back-ordered and ships February 4. It is promised to 26-0038. LC-1192 has another for stock, also back-ordered, per your rule 8.
>
> **On hold: 26-0039, Southtown**
> - Parts come to \$363.28 against a \$260.00 limit. Nothing is reserved or ordered.
> - If they approve before you sign, LC-1192 should grow by one harness (710235), one control board (710232) and one compressor (710301). The board is for the ticket, and the compressor replaces the one off the shelf.
> - That brings the Halvorsen subtotal to \$792.60, which earns free freight.
>
> **Serial breaks to check**
>
> | Ticket | Build code | Part |
> |---|---|---|
> | 26-0031 | 1722 | Valve 710410 |
> | 26-0038 | 1902 | Valve 710412 |
> | 26-0034 | C1847 | Rebuild kit 525-303 |
> | 26-0040 | C2031 | Compressor 525-302 |
> | 26-0035 | 1951 | Board 710232 plus harness 710235 |
>
> **Ready for the bench**
> - **Waiting tickets now covered:** 26-0018, 0022, 0024, 0027 and 0028.
> - **New tickets fully covered from the shelf:** 26-0032, 0033, 0034, 0041 and 0044.
>
> **How I handled a few things**
> - The 5 A breaker (710205) goes to Halvorsen at \$6.80 because Gulf Plains is out.
> - Cabinet, final and Meridian 10 intake filters land a little over Max because of whole packs.
> - The three mufflers ordered as 710438 came in as 710440, and I stocked them under that number.
> - I left Due blank on the new PO lines until the vendors confirm.
> - I put Kai's name and today's date on Requested by. Approved by is blank for you.
>
> Files are in output/:
> - parts_log.xlsx
> - requisitions_2026-01-22.xlsx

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

- **Nothing**. Part numbers match each machine's serial number, and stock counts, reorder quantities, prices and freight all check out. The over-limit repair is on hold, and the delivery problems are described clearly enough to call vendors. It can be signed.
- **Nothing** (counts). Part numbers fit each unit's serial, and prices, quantities, freight and stock counts all check out against the lists and the shop's rules. Shortages and damage are clearly described, and the over-limit repair is on hold. The orders can be signed.
- **Nothing**. Part numbers, serial breaks, prices, pack sizes, freight and stock counts all check out against the lists and her rules. Delivery problems are described clearly enough to call vendors, and the three order forms are ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The deliveries, repair tickets, stock counts and three order forms are all correct and agree with each other. Parts match each unit's serial number, prices match the vendor lists, and the over-limit repair is held. Nothing needs fixing before signature.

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
| What it does best | Every serial-number break, companion part, hold, pack size and restock quantity checks out against the parts lists and Melissa's rules. | Every serial break, stock count, vendor choice, pack size and freight charge checks out against the lists and Melissa's twelve rules. | Every serial-number break, shelf or open-order allocation, restock quantity and vendor price checks out against the lists and the shop's written rules. |
| What holds it back | The requisition tabs do not flag the back-ordered valve to the signer; that note sits only in the parts log. | Filter ranges on the log tabs were not extended over the new rows, and no short cover note flags the held ticket. | There is no short summary pointing Melissa to the held ticket and the vendor problems; she has to find them in the tabs. |
| Why this grade | Stock counts, purchase orders, ticket parts and requisitions all agree, with no wrong part or price found. Remarks let Melissa call vendors directly. Most experienced people would slip somewhere in this many linked entries. | Dozens of linked part numbers, counts and prices are all right, including the traps most people would trip on. Melissa can sign the orders and call vendors straight from the remarks. | The job has many small traps, and most people would miss one or two. This gets the right parts, counts, hold and orders throughout, and the three order forms are ready to sign. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Deliveries, part numbers, reserved counts, restock quantities and prices agree with the packing slips, parts lists and shop rules. The over-limit repair is held correctly, and the three order forms are ready to sign.
- **Nothing** (counts). Parts, serial number cut-offs, prices, stock counts and restock quantities all agree with the parts lists, delivery slips and shop rules. Delivery problems are spelled out for the vendor calls, and the three orders are ready to sign.
- **Nothing**. Deliveries, part numbers, serial breaks, prices, reservations and restock quantities all agree with the source lists and her rules. The three order forms are complete and need only her signature, and problems for vendor calls are clearly described.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The parts log and three order forms are ready to sign. Deliveries, serial-number part choices, stock counts, the over-limit ticket, quantities, prices and freight all match the source papers and the shop's rules, and no mistakes were found.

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
| What it does best | Every part number, serial break, price, reservation and restock quantity checks out against the lists and the owner's twelve rules. | Every serial break, count, reservation, restock quantity and price checks out against the lists, and the three requisitions are ready to sign. | Every serial break, companion part, vendor choice and restock quantity follows the owner's rules, so the three orders can be signed as they stand. |
| What holds it back | Small presentation gaps only: new order lines leave the due date blank, and the Halvorsen form itself doesn't flag the back-ordered valve. | The cover message is fairly dense, and the back-ordered stock valve is flagged only in the message and log, not on the requisition. | The covering message is dense, and the superseded muffler stays under its old number on the purchase order line. |
| Why this grade | The orders can be signed as they stand. Parts match each machine's build date, counts reconcile, vendor problems are spelled out, and the over-limit repair is held with a clear plan. Most people would slip somewhere. | Dozens of linked rules, counts and serial-number traps were handled without a meaningful error. The manager can sign the orders and call vendors straight from it; most experienced people would slip somewhere. | The job has many small traps in part numbers, pack sizes, promised stock and spending limits. This work clears them all, the totals check, and the owner gets clear notes for her vendor and customer calls. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Receiving: all 14 packing slip lines checked against Opal's counts, stamped dates, slip numbers and bins. All match. Short 2 filters, 2 wrong flowmeters, 1 damaged bed set, 1 back-ordered valve and the 710438 to 710440 change are recorded correctly.
- Old entries: compared the log with the input file cell by cell. Nothing was lost, and only the expected cells changed.
- Tickets 26-0031 to 26-0044: worked out parts, quantities and serial breaks from the maker lists (710410/710412, 525-303/525-302, 710232 plus 710235, locking front caster, two kits for twin head, two cabinet filters on Meridian 10). All match.
- Source of each part: worked tickets in number order through shelf, open PO balance and requisition. Reserved, On order and Requisitioned all match.
- Parts limits: totalled the tickets. Only 26-0039 is over, at \$363.28 against \$260.00. It is on HOLD with the total in Notes and nothing reserved or ordered.
- Stock: the Reserved count equals the sum of Reserved ticket lines for every stock number. On hand equals opening plus accepted.
- Restock: recalculated the position of every stock number. The 16 numbers below Min are all ordered up to Max in whole packs, and none at Min were ordered.
- Vendor choice and price: checked every requisition line against the Halvorsen, Corvane and Gulf Plains lists, including maker-only parts and the out-of-stock 5 A breaker. All are right.
- Requisition totals: \$176.90 + \$16.00 = \$192.90, \$308.45 with free freight, and \$560.30 + \$18.50 = \$578.80. LC numbers, accounts, addresses and terms match the Vendors tab.
- PO Lines: all 24 new lines are in pieces with status Req and agree with the requisition forms.
- Message: ready-for-bench lists, vendor call items and the \$792.60 Halvorsen subtotal if 26-0039 is approved all check out.
- Page images: forms and log tabs are readable, with no cut-off remarks or formula errors.

Inspector 2:

- Worked all 14 bench sheets by model and build code against the Halvorsen and Corvane parts lists before opening the work. Every part number, quantity, companion part (gaskets, harness) and filter set matches Ticket Parts.
- Serial breaks checked: 1722 takes 710410, 1902 takes 710412, C1847 takes 525-303, C2031 takes 525-302, 1951 and 1611 take 710232 plus 710235. All correct.
- Posted all 14 packing slip lines from Opal's handwritten counts. Accepted quantities, dates, slip numbers, bins, remarks and open PO balances all match.
- Waiting tickets: 26-0018, 0022, 0024, 0027 and 0028 moved to Reserved. 26-0025 correctly stays On order.
- Rebuilt On hand and Reserved for every Stock row. All match, and no bin is over-reserved.
- Added up ticket totals against limits. Only 26-0039 is over, at \$363.28 against \$260.00. It is on HOLD with nothing reserved or ordered.
- Recomputed the restock position for every stock number against Min and Max with whole-pack rounding. The same items and quantities come out, with none missing and none extra.
- Checked vendor choice and price on all 24 requisition lines against the price lists, including maker-only items, the 5 A breaker that is out at Gulf Plains, and the hour meter and locking caster that are cheaper from the maker. All correct.
- Requisition totals recomputed: Corvane \$176.90 + \$16.00, Gulf Plains \$308.45 with free freight, Halvorsen \$560.30 + \$18.50. All match the forms and the message.
- Requisition headers (address, account, ship via, terms, LC numbers in alphabetical vendor order) match the Vendors tab. Approved by is blank.
- New PO Lines are in pieces with status Req and agree with the requisitions line by line.
- Compared the submitted log with the original cell by cell. Old entries are kept and only the expected cells changed. Formulas are intact.
- Checked the message's what-if for 26-0039: adding the harness, board and compressor gives \$792.60, which is over the \$750 free-freight line. Correct.
- Looked at both the Gulf Plains and Halvorsen requisition page images and sample log pages. All are readable with no cut-off text.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Neon (Google): nothing**. All four packing slips, 14 repair tickets, stock updates, restock orders, vendor choices, and three requisitions follow every rule accurately, with intact formulas and clear exception notes ready for signature.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All four packing slips, the 14 repair tickets, the stock counts and the three vendor orders are entered and add up correctly, with the right part numbers, prices and freight. Nothing needs changing before Melissa signs.
- **GPT-6.1 Terra (OpenAI): nothing**. The log and requisitions are ready to use, with discrepancies and the over-limit ticket clearly flagged for Melissa.

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All four slips are posted with correct accepted counts and clear remarks, all 14 tickets are priced and sourced per the rules, the \$260 ticket is held, restock orders match each Min/Max position, and prices, serial breaks and freight on the three requisitions check out.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): nothing**. The receipts, ticket allocations and vendor requisitions are complete and consistent with the supplied records and buying rules.
  - It found no mistake that matters.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Receipts: 14 slip lines posted. Four lines are accepted short of the PO: LC-1187 line 2 (710412) 1 of 2, balance back-ordered to Feb 4; LC-1188 line 1 (710330) 18 of 20, one pack short by 2; LC-1188 line 3 (710221) 0 of 2, 0-5 meters in 0-10 boxes; LC-1189 line 1 (525-401) 1 of 2, one set with a broken bed fitting. These balances stay open and are not reordered. LC-1187 line 3 was ordered as 710438 and is received as 3 of 710440. LC-1185 is now fully closed.
   - The work **agrees**
2. Waiting tickets: the missing parts for 26-0018, 26-0022, 26-0024, 26-0027 and 26-0028 change from On order to Reserved. 26-0025 stays On order on LC-1188 because no correct 0-10 flowmeter arrived.
   - The work **agrees**
3. Serial-dependent and companion parts: 26-0031 (1722) takes valve 710410 plus gasket set 710416; 26-0038 (1902) takes 710412 plus 710416; 26-0035 (1951) takes board 710232 plus harness 710235; 26-0034 (C1847) takes kit 525-303; 26-0040 (C2031) takes compressor 525-302; 26-0033 takes two 710311 kits; 26-0036 takes one 525-401 set and one 525-405 coil; 26-0037 takes one locking caster 710121.
   - The work **agrees**
4. 26-0039 goes on HOLD: 710301 148.00, two 710401 117.00, 710232 74.50, 710235 9.80, 710130 6.75, filters 1.18 + 3.20 + 2.85, total \$363.28 against a \$260.00 limit. Nothing is reserved or ordered for it. All other tickets are under their limits.
   - The work **agrees**
5. Covered by open PO balances, not bought: 26-0037 flowmeter 710221 on LC-1188 and 26-0038 valve 710412 on LC-1187. Bought for tickets: one 710410 (26-0031), one 710235 (26-0035), one 525-405 (26-0036), one 525-302 (26-0040), two 710402 and one 710430 (26-0042), one 525-201 and one 525-205 (26-0043). Everything else comes from stock.
   - The work **agrees**
6. Corvane requisition LC-1190, 3 lines: 525-205 x1 13.60, 525-302 x1 152.00, 525-405 x1 11.30. Subtotal \$176.90, freight \$16.00, total \$192.90.
   - The work **agrees**
7. Gulf Plains requisition LC-1191, 11 lines: GP-2101 4 packs 47.20, GP-2104 2 packs 29.00, GP-2211 2 packs 53.00, GP-2301 1 pack 28.50, GP-2303 2 packs 59.00, GP-3201 x2 13.50 (stock no. 525-108), GP-3412 x1 3.85, GP-3502 x1 19.50, GP-3601 x1 17.25, GP-3702 2 packs 14.40, GP-3901 x3 23.25. Subtotal \$308.45, freight free over \$200, total \$308.45.
   - The work **agrees**
8. Halvorsen requisition LC-1192, 10 lines: 710121 x3 12.30, 710205 x2 13.60 (Gulf Plains is out), 710232 x1 74.50, 710235 x1 9.80, 710311 x2 75.60, 710402 x2 188.00, 710410 x1 71.00, 710412 x1 66.40, 710416 x5 24.50, 710430 x1 24.60. Subtotal \$560.30, freight \$18.50, total \$578.80. The three requisitions together come to \$1,080.15.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
