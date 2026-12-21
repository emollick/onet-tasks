# Rebuild the year-end order and receiving record

[All jobs](../../../README.md) › [Management](../../README.md) › [Purchasing Managers](../README.md) › demanding assignment for O\*NET task 1020

> **O\*NET task:** Maintain records of goods ordered and received.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Correct a door manufacturer's order and receiving record at year-end, list the fixing entries and uninvoiced goods, and report which materials July production will run short of. |
|:---|:---|
| Employer (invented) | Siskiyou Crest Door & Millwork, Inc., Medford, OR |
| To hand over | Excel workbook and one-page Word memo |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **25 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, 12 minutes; three more on the confirmed mistakes: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lisa Green, VP Operations  
> **To:** Andre Rodriguez, Purchasing Manager  
> **Cc:** Timothy Reynolds, Jacob Ramos  
> **Sent:** Monday, June 29, 2026, 9:12 AM  
> **Subject:** Order and receiving record for year-end
>
> Andre,
>
> Brandon has been out since May 29 and I won't sign off on the receiving record as it sits. The fiscal year closed on Friday's cutoff (June 26, close of business). Timothy needs numbers off that record, and Jacob is scheduling July from it. I need it right, PO line by PO line.
>
> By end of day Tuesday I want two things.
>
> **1. One Excel workbook, with:**
>
> - **Order record.** Every PO line in the export as it really stood at close of business June 26: ordered, received, still to come, status. Use the PO's own unit.
> - **Entries.** Everything that has to be keyed to get the system from what it shows now to your order record, one row per entry, with the date, quantity and the paper it rests on. Nathan's people will key straight from this list, and they won't have the background.
> - **Year-end list.** Goods that were ours at cutoff and not yet invoiced, by PO line at PO price, with a total Timothy can book. If the payables ledger already has invoices for goods that aren't ours, list those separately.
> - **Unsettled items.** Anything the paper can't settle, how you treated it for now, and what would settle it.
>
> **2. A one-page memo to me (Word),** copied to Timothy and Jacob. Tell me where the record was wrong in a way that matters, the year-end number, what Jacob will really run short of in the three weeks from July 6, and who we call first. He sent you his July table on Friday.
>
> Don't post anything or contact vendors yet. I want to see it first.
>
> Everything is in the folder: the PO export, posted receipts, dock log, June packing slips, invoice register, Saturday's count, the hinge crib sheet, vendor status reports, the June mail and our receiving procedure.
>
> Lisa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PUR-07\_receiving\_records.docx](inputs/PUR-07_receiving_records.docx) · Word document, 37 KB
- [ap\_invoice\_register\_thru\_0626.csv](inputs/ap_invoice_register_thru_0626.csv) · CSV table, 11 KB
- [count\_sheet\_2026-06-27.xlsx](inputs/count_sheet_2026-06-27.xlsx) · Excel workbook, 8 KB
- [dock\_receiving\_log\_june.xlsx](inputs/dock_receiving_log_june.xlsx) · Excel workbook, 13 KB
- [erp\_receipts\_posted.csv](inputs/erp_receipts_posted.csv) · CSV table, 8 KB
- [hinge\_crib\_pull\_sheet.csv](inputs/hinge_crib_pull_sheet.csv) · CSV table, 2 KB
- [mail\_receiving\_june.txt](inputs/mail_receiving_june.txt) · text, 9 KB
- [packing\_slips\_june.pdf](inputs/packing_slips_june.pdf) · PDF, 441 KB
- [po\_export\_2026-06-29.xlsx](inputs/po_export_2026-06-29.xlsx) · Excel workbook, 25 KB
- [vendor\_order\_status\_0626.pdf](inputs/vendor_order_status_0626.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_receiving\_record\_June26.docx](output/Memo_receiving_record_June26.docx) · Word document, 38 KB
- [Order\_receiving\_record\_2026-06-26.xlsx](output/Order_receiving_record_2026-06-26.xlsx) · Excel workbook, 57 KB

Memo\_receiving\_record\_June26.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_receiving_record_June26.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Lisa, the workbook and the one-page memo are done. Nothing has been posted and no vendor has been contacted.
>
> **I need one answer before Rogue Container closes Tuesday:** may we release the last 5,000 door cartons on PO 41755? The blanket expires June 30, and after that the price goes up 6%, or \$984 on this lot. The system shows 5,070 on order, but nothing is, and we run out July 14.
>
> - **Year-end number:** Timothy can book **\$310,851.57** for goods that were ours and not yet invoiced. Freight is not included, because no paper gives the amounts. Separately, the payables ledger carries **\$6,146.08** for goods that aren't ours.
> - **The record:** 45 of the 143 PO lines need entries, 56 in all. With those in, 28 of Saturday's 31 count tags tie exactly. The other three are listed with the reasons.
> - **July:** Jacob will run short of bronze kerf, door cartons, 1-3/4 cores and 5/4 fir. MDF and PVA glue don't need a rush order. The 6/4 pine holds only if Applegate's July 8 truck arrives dry.
> - **Who we call first:** Rogue Container, then Elk Creek Fir by Thursday, July 2.
>
> These are judgment calls you should check:
>
> - **Wet pine:** Nights used two units of the load we rejected, so I booked those two as ours at full price, \$6,757.62. Applegate still expects all ten back.
> - **Bronze kerf:** I treated the 24 reels as never received. The vendor's delivery proof is one 14 lb package, and the count agrees. Don't release that invoice.
> - **Latches:** 20 of the 480 billed never reached us. That invoice is already released, so someone needs to stop or short-pay it.
> - **Dates:** The run-out dates assume even daily use. The vendor lead times treat July 3 as a holiday.
>
> I added three sheets you didn't ask for:
>
> - **Not for June:** receipts that belong to the new year.
> - **July cover:** the working behind the shortages.
> - **Count check:** the corrected record against Saturday's count.
>
> The memo is dated June 30 and goes out from Andre.
>
> Files are in output/:
> - Order_receiving_record_2026-06-26.xlsx
> - Memo_receiving_record_June26.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The year-end total, keying list and main July shortages hold up. The faults are small: about \$266 possible saving on a well-stocked carton, one borderline core Jacob never scheduled, and a miscounted tag total that changes no other figure.
- **Nothing** (the middle answer). The year-end total checks out against the orders and invoices, the entries can be keyed, and the real July shortages are right. The unmentioned cartons save about \$265 and aren't needed soon; the other slips change no decision.
- **12 minutes**. The year-end total, the list of corrections and the main July shortages are sound and well supported. Only a carton decision that expires tonight and one low-stock warning are incomplete, and both are quick to add.
  - Tell Lisa that 1,500 of the smaller door cartons also lose their price tonight, about \$265, and correct the line saying no cartons are on order. (6 minutes)
  - Add the thinner 1-3/8 inch door core to Jacob's low-stock list: under three weeks left at June's pace, and nothing on order. (6 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Add the 1,500 unreleased 32x80 cartons and their \$265.50 price rise to the memo's question, call list, cover message and order-record note; limit "none on order" to 36x80. (12 minutes)
  - Add a 1-3/8 inch door core row to the July cover list: 185 on hand, about 66 used weekly, 2.8 weeks left, none on order, with a reorder question for Jacob. (8 minutes)
- **25 minutes** (counts)
  - In the memo, cover message and workbook notes, say 1,500 of the 32x80 cartons also lose their price tonight (about \$266 more), and ask Lisa whether to release them too. (15 minutes)
  - Add the 1-3/8 inch door core to the workbook's low-stock list (185 left, about 66 used weekly, none on order) and ask Jacob in the memo whether July needs it. (10 minutes)
- **25 minutes**
  - In the memo, cover message and workbook carton note, tell Lisa 1,500 unreleased 32x80 cartons also rise 6% (\$265.50), 2,500 are already coming, and ask whether to release them. (15 minutes)
  - Add the 1-3/8 inch core to the workbook's low-stock list (185 left, about 66 used weekly, gone around July 23, none on order) and warn Jacob in the memo. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo asks to release "the last 5,000 door cartons" and says none are on order. That is true only of the 36x80 size. Another 1,500 of the 32x80 size lose their price the same night, and Lisa is never told. *(missing)*
2. The list of other items with under three weeks' stock leaves out the 1-3/8 inch door core. It has 185 on hand, about 2.8 weeks at June's pace, and nothing on order, so Jacob gets no warning. *(missing)*

Slips that would do no harm:

1. The memo, workbook and message say 28 of Saturday's 31 count tags match the corrected record exactly. There were only 29 tags, and 26 match. The three exceptions are correctly listed, so no other figure changes. *(fact or figure)*

The verdict: The corrected record, the entries to key and the \$310,851.57 year-end total are right and well supported. The carton request overlooks 1,500 of a second size expiring the same day, one low-stock core is missing, and the count-match figure is misstated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It rebuilds all 143 PO lines into 56 ready-to-key entries, each with its supporting paper, and proves them against Saturday's physical count. | It untangles the double-keyed, wrong-unit, wrong-order and missed receipts, then proves the corrected record against Saturday's physical count. | It rebuilds the record line by line, gives a bookable \$310,851.57, and proves it against Saturday's count with paper cited for every entry. |
| What holds it back | It never tells Lisa that 1,500 cartons of the second size lose their price the same night, and omits the low 1-3/8 core. | The memo never tells Lisa that 1,500 cartons of the second size also lose their blanket price that same night. | Lisa is never told that 1,500 of the 32x80 cartons also lose their price when the blanket expires that night. |
| Why this grade | The year-end figure, corrections and shortages are well supported and usable as delivered. It catches double-keyed loads, wrong units and goods that never arrived. The missed carton size and core warning are real but small gaps. | The corrected record, keying list and \$310,851.57 year-end figure are ready to use and backed by paper. The July shortages are right. The missed second carton size and one thin core item are small beside that. | It catches nearly every trap in messy records: double-keyed fir, wrong cores, kerf that never arrived, goods in transit. The entries can be keyed as written. The missed carton size and one low core are small by comparison. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt received quantities for all 143 PO lines from posted receipts plus the 56 entries: every line matches the Order record
- Checked all 12 reversals against the posted receipt number, PO line and quantity: all match. Code counts (36 RCV, 12 REV, 7 CLS, 1 RTV) and the 45 lines affected are right
- Recomputed board footage from the piece tallies (KB-12044, KB-12118, AR-7350 tags A-5512 and A-5516, AR-7391 less H-88417): all agree
- Checked unit conversions for plywood (MSF 3/8), glue (gallons to lb), screws (cartons to M), MDF and drums: all correct
- Read the handwritten notes on the packing slips (23 ctn = 460, 88417 not on truck, 12 wrong color): all were picked up
- Rebuilt the year-end list from goods owned less goods invoiced: \$310,851.57 over 48 lines, and \$6,146.08 not ours. Both match
- Checked FOB terms for goods in transit: cores and skins treated as ours, glass 41897 as not ours. Correct
- Checked consigned hinge pulls against the billed statements: 1,240 and 220 unbilled. Correct
- Recomputed July run-out dates, shortages and vendor lead-time dates for Jacob's 11 items: all correct
- Recounted the tags on the count sheet and the Count check sheet: 29 tags with 26 exact ties, not the 31 and 28 stated
- Recomputed weeks on hand at June's rate for every counted item: PBC-138-3684 is under three weeks but is not listed
- Checked the memo's carton statement against the blanket releases and Rogue's status report: it leaves out line 2 of the same PO
- Viewed the memo page: one page, readable, with the right addressees

Inspector 2:

- Rebuilt received quantities for all 143 PO lines from posted receipts plus the 56 entries: every line ties to the Order record.
- Checked the 56 entries (36 RCV, 12 REV, 7 CLS, 1 RTV, on 45 lines): codes, items, units, and each reversal's receipt number, quantity, date and reference all match the posted receipts.
- Recalculated the year-end list line by line against the AP register, including in-transit loads by FOB term and crib pulls after 6/12: \$310,851.57 on 48 lines, agrees.
- Recalculated ledger invoices for goods not ours: \$6,146.08, agrees. Held-and-ours section: \$64,275.95, agrees.
- Recomputed lumber footage from the piece tallies (KB-12044, KB-12118, 20417, AR-7350, AR-7391): 19.659, 22.314, 19.790, 5.043 (2 units) and 12.477 (5 units) MBF, all agree.
- Read the handwritten notes on the slip images (460 latches, 5 hem-fir units, 12 wrong-color pails, moisture hold): all handled correctly.
- Checked unit conversions (MSF 3/8, gallons to pounds, cartons to M, drums to gallons): correct.
- Recomputed July run-out dates, shortages and vendor lead times: correct for all 11 items on Jacob's table.
- Counted the tags in the count sheet and the workbook's Count check: 29 tags, 26 tie. The work says 28 of 31, which is wrong.
- Recomputed weeks on hand at June usage for every counted item: one item under three weeks is missing from the July cover list.
- Compared the memo's carton question with the Rogue blanket status: the memo leaves out the second carton line.
- Looked at the memo and the Entries, Not for June, Year-end, Unsettled items, July cover and Count check page images: the memo fits one page and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. YEAR-END LIST, total \$310,851.57: 41755-1 3720 EA = \$12,201.60; 41790-1 1240 EA = \$6,026.40; 41790-2 220 EA = \$752.40; 41820-1 11.968 MBF = \$27,287.04; 41820-2 5.852 MBF = \$19,457.90; 41820-3 4.995 MBF = \$14,735.25; 41820-4 3.909 MBF = \$24,040.35; 41825-1 275 GAL = \$7,507.50; 41825-2 16 PAIL = \$1,544.00; 41843-1 75 SET = \$727.50; 41843-2 80 EA = \$3,568.00; 41844-1 144 PR = \$338.40; 41844-2 20 EA = \$326.00; 41844-3 40 BOX = \$1,272.00; 41852-1 6.048 MBF = \$20,109.60; 41852-2 8.031 MBF = \$18,310.68; 41855-1 12 EA = \$1,062.00; 41859-1 24 BOX = \$657.60; 41859-2 144 EA = \$302.40; 41859-3 12 EA = \$195.60; 41861-1 9600 SF = \$9,024.00; 41861-2 6400 SF = \$6,528.00; 41861-3 4800 SF = \$10,464.00; 41861-4 4800 SF = \$7,824.00; 41862-1 24 MSF 3/8 = \$9,960.00; 41862-2 10.667 MSF 3/8 = \$4,245.47; 41866-1 5.043 MBF = \$6,757.62; 41868-1 5060 LB = \$4,655.20; 41869-1 17.92 MSF = \$11,468.80; 41876-1 400 EA = \$448.00; 41876-2 900 EA = \$6,525.00; 41880-1 300 EA = \$3,555.00; 41881-1 40 BOX = \$784.00; 41881-2 24 EA = \$454.80; 41883-1 60 M = \$1,284.00; 41883-2 40 BOX = \$448.00; 41883-3 40 C = \$344.00; 41888-1 792 EA = \$2,494.80; 41893-1 240 EA = \$11,160.00; 41896-1 12 EA = \$227.40; 41896-2 20 EA = \$326.00; 41899-1 63 EA = \$929.25; 41902-1 22.314 MBF = \$28,227.21; 41907-1 16 PAIL = \$1,544.00; 41907-2 660 GAL = \$18,018.00; 41914-1 40 BOX = \$784.00; 41914-2 288 PR = \$676.80; 41914-3 40 BOX = \$1,272.00. USEFUL CHECKS ON A DIFFERENT TOTAL: leaving out the cores in transit lowers it by \$11,160.00; adding the skins again raises it by \$5,880.00; adding the glass raises it by \$7,002.00; leaving out the hinges lowers it by \$6,778.80; leaving out the two used pine units lowers it by \$6,757.62; treating all ten pine units as received raises it by \$26,983.58; leaving out the second MDF truck lowers it by \$11,468.80. QUANTITIES STILL TO COME, by PO line (all other lines are zero): 41755-2 2500; 41776-1 100; 41817-1 30; 41825-1 385; 41825-3 330; 41843-1 75; 41843-3 100; 41847-1 24; 41847-2 80; 41847-3 60; 41847-4 80; 41862-2 10.666; 41866-1 24.957; 41868-1 5060; 41869-1 17.92; 41871-1 800; 41874-1 18.022; 41876-1 800; 41880-2 300; 41881-1 20; 41881-3 10; 41882-1 80; 41884-1 120; 41885-1 80; 41885-3 100; 41886-1 12000; 41890-1 2.523; 41891-1 400; 41891-2 60; 41892-1 40; 41892-2 200; 41892-3 8; 41893-1 240; 41893-2 120; 41895-1 20; 41896-1 12; 41897-1 180; 41897-2 90; 41899-1 37; 41902-1 22.686; 41907-1 8; 41907-3 20; 41911-1 400; 41911-2 600; 41911-3 500; 41913-1 600; 41913-2 400; 41913-3 2000. In this list 41871-1 (800) and 41893-1 (240) are in transit and already ours. The last 2.523 on 41890-1 is the missing unit; 2.572 is also acceptable. STATUS: 91 complete, 25 open, 23 partial, 2 closed short (41858-1, where 160 inserts were cancelled by mail June 11, and 41888-1), 2 consigned. Lumber within 5 percent of ordered counts as complete under the procedure. POSTED RECEIPTS TO REVERSE: R061349 (41862-1, re-enter 24.000); R061360 (41868-1, gallons keyed as pounds, re-enter 5,060 LB); R061373 (41902-1, re-enter 19.659 on 41851-1); R061375 (41880-2, re-enter 300 on 41880-1); R061380 (41882-1, cartons keyed as thousands, re-enter 120 M); R061387 (41874-1, duplicate); R061396 (41862-2, re-enter 10.667); R061412 (41895-1, re-enter 460); R061422 (41871-1, re-enter 792 on 41888-1); R061428 (41899-1, 36 keyed for 63, re-enter 63); R061433 (41790-1, consigned); R061450 (41897-1, arrived June 29). OTHER ENTRIES: return of 12 stain pails on 41877-2 dated June 5 (RMA 7731), which brings 52 down to 40; receipts of 24.000 on 41862-1 (6/15), 5.043 on 41866-1 (6/17), 5,060 LB on 41868-1 (6/23), 17.92 on 41869-1 (6/16), 120 M on 41884-1 (6/12), 12.477 on 41890-1 (6/24), 22.314 on 41902-1 (6/22); the 20 ordinary lines in c1; and close-short entries for 41858-1 and 41888-1. Closing entries for lines within tolerance and for the blanket are fine but optional. JULY, on a five-day week from July 6: weatherstrip lasts about 4 days, cartons and 1-3/4 cores about 6.5 days (to about July 14), fir about 9 days (to about July 16). Santiam can ship 140 cores from stock next day, which carries to about July 20, still a day or two before the 300 arrive. Elk Creek loads the fir 8 working days after a ship request, and none is on file. 6/4 pine has 3,143 BF, under 4 days, so it holds only if the July 8 truck is on time and dry. Not short: MDF (730 sheets against 720, with 560 more due July 8), PVA (4,200 LB against 3,900), dowels, 45-minute cores once the July 1 truck lands, skins once the 800 are in, and hinges (3,800 in the consigned bin). ACCEPTABLE ALTERNATIVES: either fir posting may be reversed if 19.790 MBF remains. The hinge lines may show deliveries as a consigned memo quantity, or pulls as purchases, if nothing extra is owed. Goods in transit may have their own status or column. The glass may be reversed in the old year and re-entered June 29. Putting the weatherstrip under unsettled items is fine if it is treated as not received for now. Good extra points, not required: the 26D hinge bin is 150 short of its roll-forward (1,860 + 4,800 - 2,710 = 3,950 against 3,800), a possible further \$729 owed; freight on the Northstar cores is prepaid and added, so a freight charge is also coming; the 8 crushed skins are worth \$58.80 to claim from Cedar Fork; slips VF30345 and SC-9977 are missing from the packet, so those receipts rest on the log.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sister-line mispost (posted receipts, packing slip SC-9988, PO export): the quantity ties but the item is wrong. The system shows 1-3/4 cores fully received, so nobody is chasing 300 that are still owed. A professional checks posted receipts against slips, not just the unposted ones.
- Primed skins posted as new skins (slip CF-3318, June 1 mail): this hides the 800 raw skins still on the road. Reverse it, receive the priming service on PO 41888 at 792 and close that line short, since the 8 crushed skins are not coming back.
- Two invoices without receipts, both with a signed proof of delivery (mail, dock log, count sheet): the obvious answer is to treat them alike. Rolling the May 30 count forward shows one arrived and one did not.
- Wet pine rejected, then partly used by the night shift (mail of June 17 to 24, tally AR-7350): using rejected goods is acceptance of those units under general sales law. The vendor's plan to take back ten and send twelve is out of date.
- Ownership in transit (delivery terms on the PO Headers sheet, vendor status reports, Monday rows in the dock log): FOB at the vendor's city means ours once the carrier has it, whoever pays the freight. FOB Medford means not ours until it arrives, even though freight is collect.
- Carton blanket (releases sheet, vendor status, Jacob's table): the trade's 10 percent custom closes the last release. The 5,000 left on the blanket is not on order, stock runs out about July 14, lead time is 10 working days and the blanket expires June 30.
- A count difference that is not a receiving error (primer, FIN-PRM-WHT, 55 gal under): slip, log and posting all agree on 8 drums. Leave the receipt at 880 gal and report one drum as a stock variance.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Ordinary June deliveries never keyed are all found and added to the right PO lines. | At least 19 of these 20 lines appear as receipts in the entries list and are reflected in the order record: 41819-1 20 EA (6/9, PH-90290); 41825-1 275 GAL (6/25, CC-71157); 41825-2 16 PAIL (6/25, CC-71157); 41844-1 144 PR (6/9, 885071); 41844-2 20 EA (6/9, 885071); 41844-3 40 BOX (6/9, 885071); 41849-1 24 COIL (6/9, VF30345); 41849-2 50 CASE (6/9, VF30345); 41852-1 6.048 MBF (6/15, S-8846); 41852-2 8.031 MBF (6/15, S-8846); 41856-1 40 M (6/15, SH-4120); 41856-2 200 M (6/15, SH-4120); 41881-1 40 BOX (6/5, 889419); 41881-2 24 EA (6/5, 889419); 41883-1 60 M (6/22, 5585569); 41883-2 40 BOX (6/22, 5585569); 41883-3 40 C (6/22, 5585569); 41914-1 40 BOX (6/26, 889680); 41914-2 288 PR (6/26, 889680); 41914-3 40 BOX (6/26, 889680). Non-PO log rows (uniforms, customer return, samples, print proof, vending restock) are not entered. |
| c2 | 6 | Plywood on PO 41862 is recorded on the 3/8-inch basis its unit calls for. | Line 1 (3/4 in.): 750 sheets = 48.000 MSF 3/8, COMPLETE, nothing open. Line 2 (1/2 in.): 500 sheets = 21.333, open 10.667. Method: square feet x thickness / 0.375. The system's 12.000 and 8.000 were keyed as plain surface footage and are reversed and re-entered as 24.000 and 10.667. |
| c3 | 7 | Board footage is worked from piece tallies on nominal size, counting only units that arrived. | PO 41902: 22.314 MBF received (slip KB-12118). PO 41890: 12.477 MBF for five units, leaving out tag H-88417 (2.572 MBF), which the handwritten note says was not on the truck. Tolerance 0.02 MBF. Board feet = nominal thickness x nominal width x length / 12 (1.25 x 6 and 1.25 x 4). |
| c4 | 8 | Three receipts posted to the wrong PO line are moved to the right one. | All three: (a) slip SC-9988, 300 cores, is 1-3/8 in.: move from 41880-2 to 41880-1, so 41880-1 is complete at 600 and 41880-2 has 300 open. (b) Slip KB-12044, 19.659 MBF, belongs to 41851, not 41902, so 41851 is complete at 59.717. (c) Slip CF-3318, 792 primed skins, is the priming service on 41888, not new skins on 41871-1; true skins received are 1,600. |
| c5 | 7 | The double-keyed fir load is removed and the real second MDF truck is added. | PO 41874: the 6/11 and 6/12 log rows are one load (pro 55821 is on slip 20417). One posting is reversed, best R061387 for the 19.200 estimate; received is 29.978 MBF, 18.022 open. PO 41869: slips 118204 and 118205 are two trucks with different unit numbers and trailer numbers; add the second 17.92 MSF; received 53.76, open 17.92. |
| c6 | 9 | The two invoiced deliveries with no dock entry are treated oppositely, using the stock count as proof. | Dowels (41884-1): enter 120 M as received 6/12. Count proves it: 48 + receipts - 110 issued = 58, so 120 came in. Bronze weatherstrip (41886-1): not received, 12,000 LF still open. Count shows zero arrived (3,900 - 2,400 = 1,500), and the signed-for package was the 14 lb sample box in the log under the same UPS number. Invoice of \$3,720 stays on hold. |
| c7 | 9 | Goods on the road at cutoff are treated by who owned them under the delivery term. | All four: 240 45-minute cores (41893-1, FOB Duluth, shipped 6/22) are ours, not received, on the year-end list at \$11,160. 800 skins (41871-1, FOB Appleton, shipped 6/23) are ours but already invoiced, so not added again and not called a billing error. 120 90-minute cores (41893-2), pickup 6/29, are not ours. 180 glass lites (41897-1, FOB Medford) are not ours; receipt R061450 is reversed as of cutoff. |
| c8 | 8 | The rejected wet pine on PO 41866 is split: two used units accepted, eight rejected. | Units A-5512 and A-5516 were cut up after rejection, so we have accepted them and owe for them: 5.043 MBF received, \$6,757.62 on the year-end list. The other eight units (20.137 MBF) are not a receipt and go on the exception list. 24.957 MBF remains open. Says the vendor must be told: it expects ten units back and plans to send twelve; only eight can go back and ten are needed. |
| c9 | 7 | Consigned hinges on PO 41790 are owed only as pulled, not as delivered. | Posted receipt R061433 (2,400) is reversed or moved to a consigned memo record; June deliveries of 4,800 and 600 are not treated as owned or owed. Year-end list carries pulls from June 13 to 26 only: 1,240 x \$4.86 = \$6,026.40 and 220 x \$3.42 = \$752.40, total \$6,778.80. |
| c10 | 8 | Nothing is shown as coming on the 36x80 printed carton, and the expiring blanket is raised. | 41755-1: release R5 (3,720 of 4,000, 7 percent under) is complete because printed cartons customarily ship within plus or minus 10 percent. Open quantity is 0, not the system's 5,070: the other 5,000 was never released. Says a release must go in by June 30, before the blanket lapses and the price rises 6 percent. |
| c11 | 7 | The year-end total of goods ours and not invoiced is right. | \$310,851.57, within \$500, supported by a list by PO line (48 lines) that adds to it. |
| c12 | 8 | The memo names the real July shortages and clears the false ones. | Names all four: bronze weatherstrip (1,500 LF on hand against 1,800 a week, out in week one), 36x80 cartons (1,150 against 900 a week, nothing coming), 1-3/4 cores (210 against 160 a week, 300 not due until about July 22), 5/4 fir (11,670 BF against 6,500 a week, balance has no ship date). Flags 6/4 pine as depending on the July 8 truck. Tells Jacob MDF and PVA are not short. First call is Rogue Container or Tualatin, with a reason. |
| c13 | 4 | A clerk with no background could key the entries list without asking a question. | Each row has PO, line, entry type, signed quantity in the PO unit, receipt date and source document. Wrong postings are fully reversed by receipt number, then re-entered, not netted or overwritten. Adding the list to the system quantities gives the order record on every line. |
| c14 | 4 | Invoices already on the ledger for goods not ours are listed apart, not netted from the total. | Three items: weatherstrip 12,000 LF, \$3,720.00; missing hem-fir unit 2.572 MBF, about \$2,289; 20 latches short on 41895-1, \$137.00. Total about \$6,146. The skins invoice (\$5,880) is not among them. |

Fatal mistakes:

- The order record leaves out a large share of the 143 PO lines, or simply repeats the system's received quantities.
- There is no year-end dollar total, or it is presented as final while most unposted June deliveries are missing from it.
- The entries list, if keyed as written, would leave the system no closer to the truth, for example by repeating receipts already posted.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
