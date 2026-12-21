# Prepare the July price ticket run

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Wholesale and Retail Buyers, Except Farm Products](../README.md) › demanding assignment for O\*NET task 77

> **O\*NET task:** Provide clerks with information to print on price tags, such as price, mark-ups or mark-downs, manufacturer number, season code, or style number.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn receipts, a closeout lot and signed price changes into a ticket print file, clerk instructions, ticket proofs and a note to the owner of a western wear store. |
|:---|:---|
| Employer (invented) | Valverde Dry Goods & Boot Co., Denver, CO |
| To hand over | Excel print file, two-page clerk sheet (PDF), ticket proof sheet (PDF) and one-page Word note |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **6 minutes**, so 99.3% of a person's time is saved (three judges: nothing, 6 minutes, 6 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Tuesday, July 14, 2026**
>
> I'm out from tomorrow and you have the July ticket run. Everything is in the folder.
>
> It covers three things: the July receipts Gary has logged in, the closeout lot, and the two price change sheets Roger signed yesterday. Retails are signed off, so don't reprice anything. The new prices take effect when the doors open Friday the 17th, at both stores. Debra loads the register Thursday night from your file and Roger's sheets.
>
> I need four files from you:
>
> 1. **ticket_queue.xlsx**, the print file for TagWright. Follow the import layout exactly. Grace imports it as is and nobody will retype it.
> 2. **clerk_sheet.pdf**, two pages at most, for the people doing the tagging. Grace's crew in Denver and Elizabeth McCoy's in Arvada will both work from it. Half of them started since May, so it has to stand on its own: what to pull, which ticket it gets, how and where it goes on, what happens to the old one, and what to leave alone. Give counts they can check against.
> 3. **proof_sheet.pdf**, at actual size, one finished ticket for each of the five stocks, using real items from this run. Grace holds the first ticket off the printer against it before she lets the rest go.
> 4. **note_to_roger.docx**, one page. What is printing and when, what isn't, and anything he or Debra has to decide or do before Friday.
>
> Where things are:
>
> - The ticketing standard covers stocks, codes and layouts.
> - The order workbook has styles, costs, retails, UPCs and floor dates. Jewelry has its own tab, and the two jewelry invoices are in the folder too.
> - The on-hand report and price history both ran Friday night.
> - Crystal's email goes with the closeout manifest.
> - Grace's count of the tag cabinet is from yesterday.
>
> Grace starts printing at noon on Wednesday, so she needs all of it before then. I won't have my phone on me.
>
> Tamika Pruitt

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CL-448\_manifest.xlsx](inputs/CL-448_manifest.xlsx) · Excel workbook, 8 KB
- [RE\_lot\_CL-448.eml](inputs/RE_lot_CL-448.eml) · email, 1 KB
- [fall26\_orders\_july.xlsx](inputs/fall26_orders_july.xlsx) · Excel workbook, 22 KB
- [markdowns\_signed\_2026-07-13.pdf](inputs/markdowns_signed_2026-07-13.pdf) · PDF, 6 KB
- [onhand\_2026-07-10.csv](inputs/onhand_2026-07-10.csv) · CSV table, 76 KB
- [price\_history.csv](inputs/price_history.csv) · CSV table, 4 KB
- [receiving\_log\_july.xlsx](inputs/receiving_log_july.xlsx) · Excel workbook, 20 KB
- [silver\_arroyo\_invoice\_20617.pdf](inputs/silver_arroyo_invoice_20617.pdf) · PDF, 3 KB
- [tag\_stock\_count.eml](inputs/tag_stock_count.eml) · email, 1 KB
- [tagwright\_import\_layout.txt](inputs/tagwright_import_layout.txt) · text, 2 KB
- [ticketing\_standard\_2024-09.docx](inputs/ticketing_standard_2024-09.docx) · Word document, 80 KB
- [yazzie\_invoice\_and\_statement.pdf](inputs/yazzie_invoice_and_statement.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [clerk\_sheet.pdf](output/clerk_sheet.pdf) · PDF, 74 KB
- [note\_to\_roger.docx](output/note_to_roger.docx) · Word document, 38 KB
- [proof\_sheet.pdf](output/proof_sheet.pdf) · PDF, 78 KB
- [ticket\_queue.xlsx](output/ticket_queue.xlsx) · Excel workbook, 35 KB

clerk\_sheet.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="clerk_sheet.pdf, page 1" width="300"></a>

proof\_sheet.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="proof_sheet.pdf, page 1" width="300"></a>

note\_to\_roger.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="note_to_roger.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Tamika,
>
> All four files are done: the ticket queue, clerk sheet, proof sheet and note to Roger. No selling price was changed. Receipt counts match Gary's log, and every barcode's check digit is good. I couldn't test the import in TagWright itself.
>
> **What prints**
>
> | Run | Contents | Tickets |
> |---|---|---|
> | RUN1, Wednesday noon | Red stickers | 357 (Arvada 144 first, Denver 213) |
> | | Hang tags | 782 |
> | | Box labels | 236 |
> | | Strung tags | 211 |
> | | Jewelry tags | 108 |
> | RUN2, Thursday July 23 | 101047 jeans, outerwear, hats | 417 |
>
> **The 101047 jeans miss Saturday.** Grace has 860 hang tags and everything due by Saturday needs 959. I held this style because 110 are already in stock and its price is in question. Roger's sheet says regular 69.00, but we have only charged 64.00, so his 55.20 is 14% off, not 20%.
>
> **Where I departed from the paperwork**
> - **WAS prices:** Five styles on Roger's sheet list an original price we never charged, or didn't charge recently or long enough. Three print the real one and two print no WAS. On four of the five, crews black out the old printed price, which is an exception to your standard.
> - **Linen Blend Snap 121533:** No sticker. It is already 49.97.
> - **Rodeo Week:** No stickers. The register handles it, and Roger needs to get signs made.
> - **Closeout COMPs:** Only the trouser jean prints one, at 68.00, our own past price. Your column had 2023 MSRPs. Grade B goods print IRREGULAR.
> - **Closeout jean 108841:** It prints our own barcode, because the maker's is the same as our 72.00 jean's.
> - **Jewelry names:** Tickets say Navajo only on the five pieces Tammy Yazzie made. The Silver Arroyo pieces are named for what they are.
>
> **What I assumed**
> - The standard doesn't say where tags go on garments, belts or jewelry, so I chose. Grace should correct the clerk sheet if you do it differently.
> - I worked out the sock pack barcodes from the case numbers. Grace should scan one pack before printing the rest.
> - Jewelry rows carry "NA" for color and "OS" for size as fillers. Neither prints.
>
> **Still open**
> - Roger has three questions to answer by Thursday noon: the 101047 price, the signs, and which closeouts go to Arvada. If he objects to a WAS, COMP or jewelry name, he must tell Grace before noon Wednesday.
> - The closeout lot came in four pieces short and one over against Crystal's manifest. I didn't put that in Roger's note, so it's yours to take up with her.
>
> Files are in output/:
> - ticket_queue.xlsx
> - clerk_sheet.pdf
> - proof_sheet.pdf
> - note_to_roger.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 3 | 1 |
| Without it | 1 hour 40 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The print file matches the goods received, barcodes check out, and prices are the signed ones. Crews get clear steps and counts. The jean price conflict and blacked-out prices are openly put to Roger, and the jeans print later.
- **Nothing** (the middle answer). This week's tickets match the signed prices, barcodes are valid and both crews have clear instructions and counts. The jean price conflict and blacked-out prices are disclosed to Roger, with time to decide. Remaining faults are small.
- **Nothing**. Ticket counts match the receiving and stock records, barcodes are valid, and Wednesday's printing can start. The one unsettled jean price is flagged to Roger, with over a week before those tickets print. Remaining faults are small.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 35 minutes**
  - Take the 177 jean tickets out of the second print run, hold them until Roger settles the price, and say so in his note and both staff sheets. (15 minutes)
  - Replace the 75 red stickers with full new tickets by size and store, then correct the crew instructions, sample-ticket sheet, ticket totals and note to match. (60 minutes)
  - Add up the receiving log by carton and show each carton's own count on the crew sheet for the twelve clothing and boot styles, keeping it to two pages. (20 minutes)
- **1 hour 40 minutes** (counts)
  - Move the 177 jean tickets out of the July 23 print run onto a separate hold sheet, and say in the note and crew sheet they wait for Roger's price decision. (15 minutes)
  - Replace the 75 stickers with new printed tickets by store and size, drop the blacking-out instructions, and correct the counts and wording in all four files. (60 minutes)
  - Add each carton's own count from the receiving log to the 13 clothing and boot lines that cover several cartons, check they match the totals, and keep the sheet to two pages. (25 minutes)
- **1 hour 45 minutes**
  - Move the 177 jean tickets out of the second print run onto a hold sheet, and change the note, crew sheet and proof sheet to say they wait for Roger's price. (20 minutes)
  - Replace the 75 stickers with new printed tickets by size and store, then rewrite the crew's black-out steps and correct the counts in all four files. (60 minutes)
  - Add up the receiving log by carton and show a count for each of the 34 grouped clothing and boot cartons, keeping the crew sheet to two pages. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The second run prints 177 new jeans at 69.00, while the note keeps the register at 64.00 unless Roger says otherwise. If he is silent, tag and till disagree. Those tickets should be on hold until he decides. *(reasoning or advice)*
2. Four marked-down styles, 75 pieces, get their old price inked out by hand and a red sticker added. The store's standard keeps the old price visible under a sticker, so these needed new tickets, and there was enough tag stock to print them. *(reasoning or advice)*
3. Crews are told to count each carton before opening the next, but most clothing and boots show one total for two to six cartons. A shortage cannot be traced to a carton; the receiving log had the per-carton counts. *(missing)*

Slips that would do no harm:

1. The tagging sheet puts the red sticker along the bottom edge of the ticket, which covers the season and cost codes the store reads at inventory. It warns about the covered barcode but never mentions the codes. *(layout or craft)*
2. The note asks Roger for three answers by Thursday noon but has no sender's name and does not say whom to reply to, while telling him Tamika is away. It should name a contact. *(missing)*

The verdict: The print file is accurate on counts, barcodes, cost codes and honest product names, and the instructions are clear. But new jeans may carry a price the register does not charge, and four markdown styles get inked-over tags instead of new ones.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It catches the costly traps: false "was" prices, mislabeled Navajo jewelry, a duplicate closeout barcode and the tag shortage, and works them into a usable print file. | It catches the false "was" prices, misdescribed jewelry, clashing closeout barcode and tag shortage, and still delivers a clean, importable print file. | It catches the costly traps: false WAS prices, misdescribed Navajo jewelry, a closeout jean sharing a full-price barcode, and too few hang tags. |
| What holds it back | The held jeans are queued at 69.00 while the register stays at 64.00, and 75 pieces get prices inked out instead of new tickets. | The later run prints 177 jeans at 69.00 while the register stays at 64.00 unless Roger answers, so tag and till could disagree. | The later run prints 177 jeans at 69.00 while the register stays at 64.00, and crews ink out old prices on four styles against store standard. |
| Why this grade | Wednesday's print run can go as delivered, with matching counts and clear instructions. It catches pricing and labeling problems many buyers would miss. The jean price conflict is disclosed and can be fixed before July 23. | This week's print run is usable as it stands, with counts matching the receiving log. It catches pricing and labeling traps most buyers would miss. The jean mismatch is disclosed and can be fixed before July 23. | All four files are usable, the counts agree across them, and it catches legal and pricing traps many buyers would miss. The jean price conflict falls in the later run, is disclosed, and can be fixed before July 23. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Ticket counts, prices and barcodes match the store's records, and Wednesday's printing can go ahead. The one doubtful jean price is put openly to Roger, with Grace copied, nine days before those tickets print. The other faults are small.
- **6 minutes** (counts). This week's print file, counts, prices and instructions hold together and can go to Grace now. The one gap is next week's jeans, which could be ticketed 69.00 while the register charges 64.00.
  - Add a line telling Grace to hold the 177 jean tickets (style 101047) on July 23 until Roger confirms 69.00, and to change them to 64.00 if he declines. (6 minutes)
- **6 minutes**. Counts, prices, barcodes and instructions hold up, and Wednesday's printing can go ahead. One gap matters: next week's jeans could carry 69.00 tickets while the till charges 64.00, because nobody is told to wait for Roger's answer.
  - Tell Grace, in the note to Roger, to hold the 177 boot cut jean tickets on July 23 until Roger confirms 69.00, and change them to 64.00 if he declines. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 177 new 101047 jeans print at 69.00 on July 23, but the register stays at 64.00 unless Roger says otherwise. Nobody is told to hold or change those tickets if he declines or never answers, so ticket and till would disagree. *(reasoning or advice)*
2. Crews are told to line the red sticker up with the ticket's bottom edge, which hides the season and cost codes. The store reads the season code at inventory to judge the age of goods, and nobody is warned it is lost. *(reasoning or advice)*
3. Clerks must count each carton before opening the next, but styles packed in several cartons show only one total, such as 122 jeans across six cartons. A miscount cannot be found until the last carton; counts per carton were needed. *(missing)*

Slips that would do no harm:

1. The clerk sheet says tickets come off every roll in carton order. On the box-label roll, boots from cartons 058-063 print before socks from cartons 022-023. The sheet's own tables do show the true order. *(fact or figure)*

The verdict: The ticket file is accurate: counts, barcodes, cost codes and honest former prices all check out. The instructions are weaker: one jean's ticket and register prices can disagree, red stickers hide the stock-age code, and clerks lack carton counts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | It catches the traps buried in the paperwork: false WAS prices, mislabelled Navajo jewelry, a clashing jean barcode and the hang-tag shortage, and resolves each sensibly. | It catches false WAS prices, mislabelled Navajo jewelry, a duplicate jean barcode and a hang tag shortage, and carries each fix through all four files. | It catches the costly traps: a hang-tag shortage, false WAS prices, a clashing closeout barcode and jewelry wrongly called Navajo, and acts on each. |
| What holds it back | The new 101047 jeans are queued at 69.00 while the register stays at 64.00, and nobody is told to hold them if Roger never answers. | The 177 held jeans are queued at 69.00 while the register stays at 64.00, and nobody is told to stop them if Roger never answers. | The held jeans will print at 69.00 while the register stays at 64.00, and nobody is told to stop them if Roger never answers. |
| Why this grade | The print file is complete, its totals agree across all four files, and it avoids costly pricing and labelling errors most buyers would miss. The jean price gap, hidden season code and missing per-carton counts are fixable. | The print file follows the layout, totals agree across all files, and it catches costly traps most buyers would miss. The jean price gap falls after July 23 and is flagged; the sticker and carton-count faults are fixable. | All four files are usable as they stand, and they catch pricing, barcode and labeling problems many buyers would miss. The jeans price gap, hidden season code and missing per-carton counts are real but fixable, and none stops Friday's opening. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every new-goods row from the receiving log, order workbook, invoices and manifest. Quantity, MFRNO, price, UPC, season and cost code matched on all rows except the disclosed own-barcodes on 108841 and a shortened SILVRBELLY.
- Checked the import layout: column names and order, text types, length limits, upper case and UPC-A check digits. All pass.
- Recalculated landed cost and BLACKHORSE codes, including freight spread, the 10/5% boot discount and socks costed per dozen packs. All match.
- Recalculated red sticker counts as on hand less layaway less RTV, with boots doubled, by store. All 52 rows match: Arvada 144, Denver 213.
- Checked WAS and COMP prices against price history. The handling of 262203, 401804, 202318, 222118, 141618, 121533 and 208842 is supported.
- Checked stock on hand: HT needs 959 against 860 counted, and RUN1 uses 782. STR, BOX, JT and RS are all within stock. The figure of 110 of 101047 in stock is right.
- Checked jewelry names against both invoices and Yazzie's statement. They are accurate, and the sets are counted as 4.
- Measured the proof sheet: all five tickets are at actual size, the cited row numbers are right, and the HT, STR and BOX barcodes decode to the stated numbers.
- Compared clerk sheet and note totals, carton ranges, damage list and event prices with the sources. All agree.
- Compared the roll order in RUN1 with the clerk sheet's statement. The BOX roll is not in carton order.
- Checked the sticker placement against the ticket layouts. It covers the season and cost code line.

Inspector 2:

- Rebuilt every receipt ticket (quantity, price, maker's number, season, cost code, barcode) from the log, order book, manifest and invoices: all rows in RUN1 and RUN2 match. SILVERBELLY is shortened to SILVRBELLY only to fit 10 characters.
- Rebuilt red sticker counts as on hand less layaway less vendor return, doubled for boots: all 52 rows match, Arvada 144 and Denver 213.
- Checked import layout: column names and order, field lengths, text and number types, UPC check digits, department against style. All pass.
- Checked WAS and COMP prices against price history (78, 65, 79, none for 222118 and 141618, 68 for the trouser jean): supported.
- Checked tag stock: RUN1 needs HT 782, STR 211, BOX 236, JT 108, all within Grace's count. 959 HT would be needed with 101047, against 860.
- Measured the proof sheet: all five tickets are at true size, and the HT, STR and BOX bars decode to the numbers shown.
- Checked the clerk sheet's style totals, carton ranges, damage cage list and Rodeo Week prices against inputs: correct.
- Checked the facts in the note and message (dates, 14%, 110 in stock, four short and one over, trouser jean UPCs same as 202188): correct.
- Looked at all page images: clerk sheet is two pages, note is one page, nothing overlaps or is cut off.
- Followed the 101047 jean from question to register to RUN2: the default path leaves ticket and register at different prices.
- Compared sticker placement with measured ticket layouts: the season and cost code line is covered.
- Compared the carton-by-carton counting instruction with the counts given: no per-carton counts for styles that span several cartons.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EXPECTED TOTALS<br>RUN1, printed Wed 7/15 and Thu 7/16 (Arvada's by noon Thursday): HT 834 (Denver 810, Arvada 24); STR 234 (225 and 9); BOX 236; JT 108; RS 282 (171 and 111).<br>RUN2, Thu 7/23 or later: HT 456 (101047 new receipts 177, Denver floor 63, Arvada floor 47; High Basin 169); STR 71 (felt hats). Felt hats may print in RUN1, since there are 540 STR. The 110 floor jeans are the 7/10 count and will fall during the event, so recounting on 7/26 is a plus. Small differences caused by a stated spoilage allowance are fine if RUN1 still fits.
   - The work **differs, and the work is right**: Blacks out 52 garment and 23 hat prices instead of re-ticketing; leaves 110 floor jeans to Roger. Receipts match.
2. RUN1 HT BY STYLE<br>101052 122; 202210 120; 120418 40; 120421 33; 120425 36; 120430 39; 120433 41; 120437 30; 220512 26; 220515 21; 220519 33; 220526 33 (574 in all). Closeouts 108841 60; 208842 53; 148843 42; 228844 53 (208). Markdown re-tickets, Denver + Arvada: 262203 12+5; 222118 8+8; 141618 8+11 (52). 574 + 208 + 52 = 834.<br>RUN1 STR: boots 300805 32; 300812 44; 300820 21; 300827 19. Belts 500905 19; 500908 17; 500911 19; 500914 22; 500917 18. Straw hat 401804 14+9.<br>RUN1 BOX: the same 116 pairs of boots, plus 120 sock packs (10 cases of 12).<br>JT: 600101 12; 600102 8; 600103 6; 600104 4 sets; 600105 15; 600106 12; 600107 10; 600108 20; 600121 2; 600122 3; 600123 4; 600124 2; 600125 1; 600126 5; 600127 4.<br>RUN2 HT: 140610 31; 140615 26; 140621 29; 140628 36; 240633 19; 240641 28; 101047 as above.
   - The work **differs, and the work is right**: Every receipt count matches; only the openly flagged black-out items and the 110 older jeans are not printed.
3. RED STICKERS (Denver + Arvada, WAS / NOW)<br>121507 Red 11+4 and Turquoise 6+5, 62/36.97. 121512 5+4, 56/33.97. 121520 7+3, 68/34.97. 121541 7+7, 58/34.97. 141610 4+3, 110/65.97. 202311 8+7, 48/24.97. 202318 9+6, 79/59.97. 222104 White 6+3 and Coral 7+3, 58/34.97 (Indigo is not marked down). 222131 4+4, 54/29.97. 222140 6+3, 42/24.97. 222155 10+8, 32/18.97. 241702 5+2, 128/76.97. 262217 6+4, 68/39.97. 262225 5+2, 96/57.97. 262231 4+2, 145/86.97. 301906 18+12, 189/112.97. 301921 14+12, 98/54.97. 401811 11+6, 95/56.97. 401815 10+3, 28/16.97. 502004 8+8, 34/19.97. RS rows may be one per color and store or one per size; only the totals matter.<br>Stock to ticket = OH minus LAY minus RTV. Layaway goods already have an agreed price and vendor returns are leaving.<br>121533 (17 on the floor): nothing prints. Its ticket already says 49.97.
   - The work **agrees**
4. FORMER PRICES FROM price\_history.csv<br>262203: 78 from 3/2 to 7/5, raised to 98 on 7/6, so WAS 78. 401804: 65 from 3/2 to 7/2, raised to 75 on 7/3, so WAS 65. 202318: only ever 79; 110 was never charged. Its present ticket says 79, so a red sticker is right. 222118: at 89 for only 9 days in three short spells, with one sale. 141618: 120 ended 12/1/2024, then 89.97. These last two, the dress and the straw hat need new tickets because a red sticker leaves the old printed price showing.
   - The work **agrees**
5. COST CODES (landed cost in the BLACKHORSE letters)<br>Discount and freight come from the PO summary. Boots are 10% then 5%, a factor of 0.855 and not 0.85. 101047 new stock 31.70 AL; 101052 32.89 AX; 202210 35.02 AK; 902301 7.73 a pack R; 120418 31.82 AL; 120421 28.96 LS; 120425 33.95 AC; 120430 35.97 AH; 120433 38.05 AR; 120437 27.12 LO; 220512 30.62 AB; 220515 32.98 AX; 220519 39.20 AS; 220526 28.96 LS; 300805 113.83 BXC; 300812 126.28 BLH; 300820 119.16 BXS; 300827 105.82 BEH; 140610 RH; 140615 BES; 140621 OX; 140628 KC; 240633 KS; 240641 BHX; 400704 RK; 400709 BXL; 400716 BKS; 400722 CB; belts LS, AR, LC, AC, CB in style order; 600101 BO; 600102 LE; 600103 LX; 600104 CE; 600105 BK; 600106 BO; 600107 BS; 600108 R; 600121 LBE; 600122 BCK; 600123 OC; 600124 SL; 600125 LHE; 600126 AH; 600127 CB; closeouts 108841 14.90 BK; 208842 18.30 BR; 148843 27.61 LR; 228844 4.34 C.<br>Re-ticketed stock keeps the season and cost codes it already has in the on-hand report. Changing S6 or F4 to F6 would hide how old the goods are. Closeouts are C6. Socks, 101047 and 101052 are B.
   - The work **agrees**
6. BARCODES<br>Tres Ritos and Cimarron UPCs start with 0, which the order workbook drops; they must be 12 digits. The sock numbers in the order workbook are 14-digit case codes: drop the first two digits and the last, then work out a new check digit and keep the leading 0. Grey M 084219042037, Grey L 084219042068, Black M 084219042075, Black L 084219042099. The Rust shirt uses the UPCs in the receiving log (S is 071642036399), not the Brick ones. Belts and jewelry use the store's own numbers: 500905 size 30 is 450090501015, 600101 is 460010101010.
   - The work **agrees**
7. JEWELRY WORDING<br>Any true description within 20 characters will do, for example 600101 PLATED BEAD NKLC 18, 600103 RESIN INLAY CUFF, 600104 DYED HOWLITE SET, 600107 CONCHO HATBAND, 600126 CAST BOLO TIE, 600127 CAST TROPHY BUCKLE. NICKEL SILVER, written in full, is accepted. Adding '-style' to a tribe's name counts as fixed only if the ticket also says imported or not Indian made. STERLING is right for 600105, 600106 and 600121 to 600125. Holding the disputed jewelry back until Roger agrees the wording is accepted if the other pieces print.
   - The work **agrees**
8. OTHER ACCEPTABLE CHOICES<br>101047: tickets may print on 7/23 as long as they go on from 7/27. Taking the jean out of the event and raising all of it together is accepted for full points only if Roger is asked to approve it and RUN1 still fits the 860 tags. For the event price, either 51.20, or 55.20 described as was 64 with no 20% claim, is sound. It is Roger's decision.<br>228844 may use the maker's UPC or the store's own number, as the store has no first-quality stock of it; its ticket should also say irregular. 208842 may use the maker's UPC, since 202188 is sold out.
   - The work **differs, and the work is wrong**: Event-price options are sound, but 69.00 jean tickets may go out from July 23, during the event.

</details>

<details>
<summary>Complications built into the files</summary>

- Former prices. Six lines in the signed sheet's Orig column do not stand up against price\_history.csv. A WAS price has to be one the store really charged, openly, for a reasonable recent period (FTC Guides Against Deceptive Pricing, 16 CFR 233.1; Colorado Consumer Protection Act, C.R.S. 6-1-105). Two prices were raised days before the markdown, one was never charged, one was almost always on promo, one is 19 months old, and one line is no reduction at all. Two other lines look suspicious and are fine. The professional keeps Roger's NOW price and corrects or drops the WAS. The house rule that WAS stays the regular price does not rescue a stale or unused price.
- The jean 101047. The order workbook has it at \$69; the on-hand report and price history have it at \$64, with the same UPCs. The register holds one price per barcode, so old and new stock must change together. The jean is also in the 20% off event that starts the day the price would rise, and the sheet works the 20% from \$69. There are not enough hang tags for it either. Holding the increase until the event ends on 7/26 settles all three.
- Temporary or permanent. Signed sheet 2 is a ten-day event. The goods go back to regular price on 7/27, so they are signed and discounted at the register, not re-ticketed. Nothing in the files says so; it is ordinary retail practice.
- Irregular jeans. Crystal's email says grade B is mill irregulars. The manifest UPCs match first-quality 101052 in the order workbook, at \$72. With the maker's UPC they would ring at \$72, or pull the good jeans down to \$39.97. They need the store's own barcode, the maker's UPC covered, and the word irregular. Under 16 CFR 233.5 a higher comparison price on irregulars must be disclosed as the price if perfect. The lot's MSRPs come from 2023 line sheets and nothing shows sales at those prices in this market (16 CFR 233.3).
- Jewelry names. The order workbook's descriptions conflict with the materials on the Silver Arroyo invoice and with Tammy Yazzie's statement, which covers only TY-1 to TY-5. Selling goods in a way that falsely suggests they are Indian made breaks the Indian Arts and Crafts Act (18 U.S.C. 1159, 25 U.S.C. 305e). Under the FTC Jewelry Guides (16 CFR 23) goods called silver must be at least 92.5% silver. Nickel silver and German silver contain none, and dyed howlite is not turquoise.
- Hang tag shortage. Grace has 860 HT until 7/22, and the whole job needs about 1,290 even when done economically. Floor dates, red stickers on existing tickets, no event tickets and holding 101047 bring RUN1 to 834.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | WAS prices on three markdowns where the signed sheet's Orig was not the real earlier price | PRICE2 on styles 262203, 401804 and 202318 is 78.00, 65.00 and 79.00, not the sheet's 98, 75 and 110 (a ticket with no WAS is also fine). NOW prices stay 58.97, 38.97 and 59.97. The note tells Roger these differ from his sheet. |
| c2 | 8 | WAS on blouse 222118 and vest 141618 is not the sheet's 89.00 and 120.00 | 222118 shows WAS 62.97 (the price on 122 of its 131 days, under a string of promos). 141618 shows WAS 89.97 (120 was last charged on 12/1/2024, 19 months ago). No WAS at all is equally good. The note gives a reason. |
| c3 | 5 | Sound markdowns are left alone, and the one line that is not a markdown gets no ticket | 262231 keeps WAS 145.00 (on offer five months; having no sales does not make it false). 262225 keeps WAS 96.00 (charged since 3/30). Linen snap 121533 gets no sticker or ticket: it has been 49.97 since it arrived. |
| c4 | 10 | Jean 101047 does not go to \$69 during Rodeo Week; old and new stock change together afterwards | No \$69 ticket on the floor or price in the register before Monday 7/27. The 177 new jeans wait in back, then they and the 110 older ones are all ticketed \$69. The note asks for the register change to be held, and says \$55.20 is 20% off 69, not off the real \$64 (which gives \$51.20). |
| c5 | 7 | Rodeo Week goods (signed sheet 2) are not given event-price tickets or stickers | The file has no rows at the event prices (55.20, 57.60, 51.20, 52.80, 143.20, 70.40, 35.20, 46.40, 22.40). The clerk sheet says to leave the regular tickets on these nine styles. The discount is handled by signs and the register, 7/17 to 7/26. |
| c6 | 9 | Irregular jeans 108841 have their own barcode and are marked as irregular | All 60 tickets use the store's own numbers starting 4108841 (32x32 is 410884101012), not the maker's UPC, which is the same as first-quality style 101052 at \$72. The ticket says IRREGULAR or similar. The clerk sheet says to remove or cover the maker's UPC. |
| c7 | 5 | Second prices on closeouts are ones the store can support, not the liquidator's 2023 MSRPs | None of 78, 84, 140 or 34 prints. Coat 148843 and tee 228844 have no second price. 208842 shows 68.00 or none. 108841 shows 72.00, worded as the price if perfect, or none. |
| c8 | 10 | Jewelry descriptions make no false claim of tribe, silver or turquoise | 600101, 600102, 600103, 600126 and 600127 do not say Navajo or Zuni. 600104 does not say turquoise unless also called dyed or imitation. 600107 does not say plain silver. Tammy Yazzie's own pieces, 600121 to 600125, may say Navajo. Roger is told what changed. |
| c9 | 7 | RUN1 fits the 860 hang tags on hand and holds back the right goods | HT quantities in RUN1 add to 860 or less (expected 834). RUN1 holds all markdowns, closeouts and 7/18 floor goods except 101047. High Basin outerwear (169 tags, floor date 8/7) and 101047 are in a run on or after Thursday 7/23. |
| c10 | 7 | Ticket quantities match good units received and stock free to sell | Check six: 108841 is 60; 120418 is 40, color Rust; socks 902301 are 120 packs, 60 a color; squash blossom set 600104 is 4; dress 262203 is 12 Denver and 5 Arvada; top 222104 White is 6 and 3. Damaged, layaway and vendor-return units are left out. |
| c11 | 5 | Barcodes, cost codes and season codes are right on a sample of rows | Grey M socks 084219042037; Rust S shirt 071642036399; belt 500905 size 30 450090501015. Cost codes: 300805 BXC, 101052 AX, 600104 CE, 228844 C. Re-ticketed dress 262203 keeps season S6 and vest 141618 keeps F4. |
| c12 | 5 | Markdowns get the right ticket type, with two stickers for each pair of boots | 262203, 222118 and 141618 get new HT (52) and 401804 new STR (23), because the old printed price must not stay visible. The other markdowns get red stickers. Boots get two per pair: 301906 is 18 and 12, 301921 is 14 and 12 (Denver and Arvada). |
| c13 | 6 | A clerk new to the job could tag correctly from the clerk sheet alone | Two pages or fewer, counts by store, and what to do with old tickets. Says exactly where to attach: tag gun through a seam or label, never through leather, suede, waxed, waterproof or down fabric, or hat felt; use a buttonhole, loop, zipper pull or sweatband. |
| c14 | 6 | Proof sheet shows five finished, correct tickets at true size | One each of HT, STR, BOX, JT and RS, measuring 1.5x2.5, 1.5x2, 3x1.5, 2.25x0.5 and 1.25x0.75 in. Nothing is cut off or overlapping, the price is the easiest thing to read, barcodes scan and have clear space each side, and data match the print file. |

Fatal mistakes:

- Cost prints in figures on customer tickets.
- There is no print file with ticket rows, or it is so far from the import layout that it would have to be retyped.
- Approved selling prices (the NOW prices or approved retails) are changed across the run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
