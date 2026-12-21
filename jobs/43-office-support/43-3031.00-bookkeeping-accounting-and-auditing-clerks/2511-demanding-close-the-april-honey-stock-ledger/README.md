# Close the April honey stock ledger

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › demanding assignment for O\*NET task 2511

> **O\*NET task:** Maintain inventory records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post a month of honey receipts, batches and shipments to the stock ledger, settle it against the count, and value it for year end. |
|:---|:---|
| Employer (invented) | Buffalo Coulee Honey Packers, Inc., Fargo, ND |
| To hand over | Excel stock ledger workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kelly Jimenez <kjimenez@buffalocouleehoney.com>  
> **Sent:** Friday, May 8, 2026, 8:05 AM  
> **Subject:** FW: April 30 inventory  
> **Attachments:** 12 files
>
> George's request is below. The stock ledger has not been touched since Shirley closed March, so you are posting the whole of April and then closing the year.
>
> I want two files back by end of day Tuesday.
>
> 1. **stock_ledger_043026.xlsx.** Carry every bulk lot, packaging item, pack lot and consigned lot from March 31 to April 30: opening, in, out, closing, unit cost, value. Keep Silva's drums up to date too. Show the May 2 count against the ledger, line by line, with what you did about each difference. Show any write-downs by lot with the arithmetic. Finish with one closing entry that takes the five inventory accounts from their March 31 balances to April 30. I will post it, so do not leave me anything to work out.
>
> 2. **A memo to me, Word, two pages at most.** Tell me what we carry at April 30 by account, every call you made with the reason for it, and what is still open. Parts of it will go on to Adam, so it has to make sense to someone who has not seen the workbook.
>
> Quantities must be exact. Carry unit costs to four decimals and values to the cent.
>
> The mail file is everything that has reached me on inventory since April 1. I have not answered any of it.
>
> Kelly
>
> ---
>
> **From:** George Little, CPA  
> **Sent:** Thursday, May 7, 2026, 4:18 PM  
> **To:** Kelly Jimenez <kjimenez@buffalocouleehoney.com>  
> **Subject:** April 30 inventory
>
> Kelly,
>
> To start on the year-end statements I need the April 30 stock ledger by lot, at the amount it should carry under GAAP, with the physical count compared to it and support for any write-downs. Please include the entry that brings the general ledger into agreement.
>
> I would like to have it Wednesday the 13th. Inventory is the largest number on your balance sheet, and I will be tracing lots back to the batch sheets and tickets.
>
> George

Files that came with it ([all of them as text](inputs-as-text.md)):

- [batch\_sheets\_0401-0501.pdf](inputs/batch_sheets_0401-0501.pdf) · PDF, 45 KB
- [count\_tags\_050226.xlsx](inputs/count_tags_050226.xlsx) · Excel workbook, 12 KB
- [grower\_contracts\_2026.pdf](inputs/grower_contracts_2026.pdf) · PDF, 6 KB
- [inventory\_procedures\_rev7.docx](inputs/inventory_procedures_rev7.docx) · Word document, 37 KB
- [item\_master\_2026.xlsx](inputs/item_master_2026.xlsx) · Excel workbook, 9 KB
- [lab\_log\_apr-may.csv](inputs/lab_log_apr-may.csv) · CSV table, 2 KB
- [lakes\_country\_consignment\_apr26.xlsx](inputs/lakes_country_consignment_apr26.xlsx) · Excel workbook, 5 KB
- [mail\_apr-may\_2026.pdf](inputs/mail_apr-may_2026.pdf) · PDF, 7 KB
- [packaging\_po\_log.csv](inputs/packaging_po_log.csv) · CSV table, 1 KB
- [receiving\_reports\_bulk.pdf](inputs/receiving_reports_bulk.pdf) · PDF, 13 KB
- [shipping\_log\_0401-0501.csv](inputs/shipping_log_0401-0501.csv) · CSV table, 16 KB
- [stock\_ledger\_033126.xlsx](inputs/stock_ledger_033126.xlsx) · Excel workbook, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memo\_inventory\_043026.docx](output/memo_inventory_043026.docx) · Word document, 40 KB
- [stock\_ledger\_043026.xlsx](output/stock_ledger_043026.xlsx) · Excel workbook, 174 KB

memo\_inventory\_043026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_inventory_043026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo_inventory_043026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kelly, the April 30 stock ledger and the memo are done. We carry **\$499,579.08** at April 30, after **\$30,213.98** of write-downs. The closing entry balances at \$315,169.54, brings all five accounts to the ledger, and is ready to post. I rebuilt the closing quantities and values separately from the source documents, and they match to the cent.
>
> | Account | March 31 | April 30 |
> |---|---|---|
> | 1310 Bulk honey | 363,374.18 | 314,986.92 |
> | 1320 Packaging | 45,983.97 | 29,163.29 |
> | 1330 Honey in tank | 0.00 | 10,717.40 |
> | 1340 Finished goods, warehouse | 58,634.93 | 140,965.14 |
> | 1345 Finished goods, consigned | 3,427.16 | 3,746.33 |
> | **Total** | **471,420.24** | **499,579.08** |
>
> **Before you send it to George**
> - **One lot has no count tag.** Lot 26107, 84 cases at \$3,531.31, is still in the total. Tag 0095 is logged as used but was never keyed. Dennis needs to find the tag or recount bay R4-C. If the cases are not there, debit 5050 and credit 1340.
> - **The credit to 2015 is \$234,662.95.** It covers every April honey, freight and packaging bill. I assumed any bill already vouchered was debited to 2015. If one went to another account, move it there.
> - **Three April 30 tickets went out on our own truck and arrived in May.** I treated them as sold because our customer list says FOB Fargo. If George disagrees, \$7,816.52 goes back into inventory.
>
> **Before you talk to Adam**
> - I did neither thing he asked for. The good honey sells in jars for more than it cost, so marking it to the honey letter would book a loss of about \$48,100 that we don't expect.
> - The buckwheat cannot be written back up once it has been written down.
> - The memo explains both in plain terms, and that section can go to him as it stands.
>
> **Corrections to the paperwork**
> - Batch sheets 26103, 26104 and 26112 had errors, and I posted what the drum weights, output and count support. Nathan should correct and initial them, because George will trace to them.
> - Make sure the Prairie Crust invoice for 96 pails (\$10,252.80, ticket 61943) is a May sale. They signed for the pails on May 4.
>
> The memo has no "From" line, so add whatever name you want on it. I dated it May 12.
>
> Files are in output/:
> - stock_ledger_043026.xlsx
> - memo_inventory_043026.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The ledger, count comparison, write-downs and closing entry agree with each other and are ready to post. The slightly high \$48,100 only illustrates a request that was rightly refused; nothing was booked from it.
- **Nothing** (counts). Quantities, costs, write-downs and the closing entry agree with the source papers, and open questions are clearly flagged. The slightly overstated \$48,100 illustrates something rightly not booked, so it changes no decision.
- **Nothing**. The ledger, count comparison, write-downs and closing entry agree with each other and the source papers, and open questions are clearly flagged. The overstated \$48,100 only illustrates a request that was rightly refused; nothing was booked from it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo answers the owner's request to mark down "all the drums" with a loss of about \$48,100. That includes \$1,934 for honey already in a tank; good honey in drums comes to about \$46,200. Nothing was booked from it. *(fact or figure)*

The verdict: Reliable, ready-to-use work: quantities, lot costs, write-downs and the closing entry hold up against the source papers, and open items are clearly flagged. The only slip is one unbooked, illustrative loss figure in the memo, overstated by about \$1,900.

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
| What it does best | It finds and fixes the hidden errors in batch sheets, count tags and shipping cutoffs, and ties every lot to one balanced closing entry. | It traces every count difference to its source document and ends in a balanced closing entry that is ready to post. | It traces count differences to their real causes, including wrong batch sheets and a double-tagged drum, then delivers a balanced entry ready to post. |
| What holds it back | The memo is dense, and its \$48,100 figure for Adam's drums quietly includes about \$1,900 of honey already in a tank. | The memo is dense with lot numbers for an outside reader, and its \$48,100 figure wrongly includes honey already in a tank. | The memo packs in many terse calls, and its \$48,100 figure for marking down drums includes about \$1,934 of honey already in a tank. |
| Why this grade | The totals are right, the entry can be posted as it stands, and every count difference is explained. Both improper requests from the owner are declined in plain words. Most experienced bookkeepers would miss at least one trap here. | It caught the buried traps: wrong batch sheets, a double-counted drum, goods in transit, contract grading and fixed-price losses. The ledger ties to the cent, and the owner's improper requests are declined with clear reasons. Most professionals would miss several. | Every lot is carried forward, counted and tested. Hidden paperwork errors are caught, the owner's improper requests are declined with clear reasons, and the entry balances. The one slip changes nothing booked. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all closing pack-lot cases from March 31, the batch sheets and the shipping log. They match the ledger except the four lots adjusted to the count (26085, 26098, 26113, 26114), which are disclosed.
- Checked net pounds for every received and opening drum, and batch totals against drum lists. The only mismatch is the eight H2530 drums on sheet 26112, and their weights are those of H2605-21 to 28, as the work says.
- Checked lab color and moisture against the three contracts: H2605 Extra Light Amber, H2607 Light Amber with the \$0.04 dock, H2606 at the limit with no dock, H2608 Extra White, H2609 White. All settled prices and the freight split are right.
- Checked cutoff and title: H2609 and PO P-3415 in, P-3413 out, 96 Prairie Crust pails and 42 Lakes Country cases still ours, voids and May 1 tickets excluded. All are right.
- Recalculated the packaging weighted averages, drawings, count roll-back and May 1 drawings. All 28 items agree, including the 1,000-jar misread on sheet 26104.
- Checked the spill (7,806 less 6,591 = 1,215 lb, \$2,401.52), tank honey (5,228 lb at \$2.05) and the Silva toll cost (\$6,071.26). All are right.
- Checked the write-downs for H2523, H2528, H2607, the pails, the Norden cases and the Norden labels. The arithmetic and the \$30,213.98 total are right. Good table honey correctly stays at cost, and the buckwheat is correctly not written up.
- Checked consigned stock oldest lot first against the Lakes Country report: 124 cases, \$3,746.33. It agrees.
- Recalculated the whole workbook in LibreOffice: no changed values and no errors. The entry balances at \$315,169.54 and proves to all five accounts.
- Traced the memo and message figures to the workbook and sources (\$5,908.97, \$1,656.36, \$5,006.50, \$7,816.52, \$21,831.32, \$230.27 and others). All agree.
- Viewed both memo pages and the main workbook page images. The memo is within two pages, and nothing is cut off or overlapping.
- Checked the request item by item: lot rollforwards, Silva drums, line-by-line count, write-down arithmetic, one closing entry, memo by account with calls and open items. All are present.

Inspector 2:

- Rebuilt landed cost of H2605 to H2609 from contracts, lab composites, net pounds and truck bills: \$197,334.75, agrees to the cent.
- Checked colour classes and moisture: 34 mm is White, 17 mm is Extra White, 18.6% is not over the limit, and 18.9% is docked. All agree.
- Recosted all 21 April pack lots from the batch sheets, with sheets 26103, 26104 and 26112 corrected: every lot cost and cost per case agrees.
- Checked the three batch sheet corrections against drum weights, empties, output and count tags: all supported.
- Recomputed packaging monthly averages and closing quantities, including in-transit JAR-32 and excluding the May 1 BTL-24P: agree to the ledger and count adjustments.
- Rolled the May 2 count back for May 1 receipts, packing and shipments: the line-by-line differences and their treatment agree.
- Checked cut-off: the 96 Prairie Crust pails, Hub City on-receipt terms, voids, the return, FOB tickets and Lakes Country in transit are treated correctly.
- Checked consigned stock to the Lakes Country report, oldest lot first: 124 cases, \$3,746.33, agrees.
- Recomputed the write-downs, including pail honey at \$1.5345/lb and the 1% and 2% sensitivities: \$30,213.98 agrees.
- Footed the closing entry and proved it to all five accounts: balances at \$315,169.54 and lands on the April 30 ledger.
- Recalculated the workbook in LibreOffice: no errors and no changed values.
- Traced the memo and message figures to the workbook: all agree, except that the \$48,100 includes tank honey.
- Viewed both memo pages and the first 8 of 14 workbook pages: memo is two pages and readable, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed by a script that reads only the supplied files.
   - The work **does not give this**: A note on how the answers were made, not something the request asked for.
2. BULK at cost, April 30: H2414 9 drums 5,890 lb at 0.9500 = 5,595.50; H2519 4 drums 2,593 lb at 1.9600 = 5,082.28; H2523 22 drums 14,444 lb at 1.9300 = 27,876.92; H2526 20 drums 13,165 lb at 1.8400 = 24,223.60; H2528 18 drums 11,806 lb at 1.7600 = 20,778.56; H2530 32 drums 21,023 lb at 1.9800 = 41,625.54; H2533 17 drums 10,798 lb at 1.8100 = 19,544.38; H2601 17 drums 11,184 lb at 2.0200 = 22,591.68; H2603 16 drums 10,466 lb at 2.0900 = 21,873.94; H2605 18 drums 11,795 lb at 1.8884 = 22,273.52; H2606 19 drums 12,451 lb at 2.0500 = 25,524.55; H2607 18 drums 11,838 lb at 1.7184 = 20,342.26; H2608 28 drums 18,404 lb at 2.1510 = 39,586.40; H2609 32 drums 20,970 lb at 2.0222 = 42,404.60. Total 339,323.72 before write-downs. H2533 includes part drum -14 (346 lb). Drum H2533-30 was listed on two tags (0021 and 0022) and counts once. Silva: 18 drums, pounds only.
   - The work **agrees**
3. PACK LOT COST per case: 26091 25.3453; 26092 34.0642; 26093 23.9824; 26096 116.4573; 26097 45.1155; 26098 31.6763; 26099 21.9027; 26100 44.0936; 26103 25.7690; 26104 34.1166; 26106 36.6354; 26107 42.0397; 26110 115.8718; 26111 44.9617; 26112 24.7054; 26113 34.4366; 26114 33.4173; 26117 44.1755; 26118 113.4663; 26119 32.1728. Lot 26112 would be 25.5413 without the drum correction, 26103 would be 23.9136 without the tenth drum, 26111 would be 51.5774 with the spill left in, and 26104 would be 33.0261 without the jar correction.
   - The work **agrees**
4. FINISHED GOODS at cost (26110 includes 96 pails in transit): 26083 CLV-12B 22 cs = 548.83; 26085 WFL-16 29 cs = 922.92; 26079 WFL-24 12 cs = 504.33; 26068 RAW-16 16 cs = 579.81; 26070 RAW-32 14 cs = 490.60; 26084 NT-16 164 cs = 5,595.52; 26091 CLV-12B 60 cs = 1,520.72; 26092 CLV-16 48 cs = 1,635.08; 26093 WFL-12B 153 cs = 3,669.31; 26097 CLV-24 54 cs = 2,436.24; 26098 CLV-32 130 cs = 4,117.93; 26099 BKW-16 142 cs = 3,110.18; 26100 CLV-80 41 cs = 1,807.84; 26103 CLV-12B 300 cs = 7,730.70; 26104 CLV-16 188 cs = 6,413.93; 26106 RAW-16 180 cs = 6,594.37; 26107 WFL-24 84 cs = 3,531.33; 26110 PAIL-60 112 cs = 12,977.64; 26111 CLV-24 272 cs = 12,229.58; 26112 CLV-12B 430 cs = 10,623.31; 26113 CLV-16 381 cs = 13,120.36; 26114 RAW-32 298 cs = 9,958.35; 26117 CLV-80 210 cs = 9,276.85; 26118 PAIL-60 129 cs = 14,637.16; 26119 WFL-16 380 cs = 12,225.65. Total 146,258.53 before write-downs.
   - The work **agrees**
5. CONSIGNED at Lakes Country (cases): CLV-12B lot 26083 22; CLV-12B lot 26103 24; CLV-16 lot 26089 21; CLV-32 lot 26064 5; CLV-32 lot 26098 18; WFL-16 lot 26075 5; WFL-16 lot 26085 18; RAW-16 lot 26068 11. Total 3,746.32. April sales off the report cost 3,533.10; two damaged cases of WFL-16 cost 63.32.
   - The work **agrees**
6. PACKAGING at month weighted average: BTL-12B 9,180 = 2,828.88; JAR-16G 13,860 = 6,514.70; BTL-24P 2,350 = 893.00; JAR-32 3,140 + 3,600 in transit = 4,178.80; JUG-80 1,314 = 1,170.18; PAIL-5G 210 = 773.61; CAP-38 19,090 = 1,638.27; LID-63 16,105 = 1,789.96; LID-70 5,480 = 712.40; CAP-48 2,960 = 444.00; LBL-CLV-12B 10,644 = 578.98; LBL-CLV-16 8,067 = 443.69; LBL-CLV-24 5,067 = 278.69; LBL-CLV-32 6,245 = 343.48; LBL-CLV-80 10,202 = 561.11; LBL-WFL-12B 11,486 = 631.73; LBL-WFL-16 11,092 = 610.06; LBL-WFL-24 9,866 = 542.63; LBL-RAW-16 10,043 = 682.92; LBL-RAW-32 7,723 = 525.16; LBL-BKW-16 8,642 = 604.94; LBL-NT-16 9,400 = 582.80; LBL-PAIL-60 680 = 81.60; CTN-12B 910 = 476.50; CTN-16 1,168 = 802.57; CTN-24 640 = 422.40; CTN-32 530 = 323.30; CTN-80 420 = 310.80. Total 29,747.16 before write-downs.
   - The work **agrees**
7. COUNT DIFFERENCES left after causes are found. Finished: 26085 -2, 26098 -1, 26113 +1, 26114 -3 cases, net loss 161.14. Packaging: BTL-12B -60, JAR-16G -24, JUG-80 +4, PAIL-5G -2, CAP-38 -310, LID-63 -145, LBL-CLV-12B +220, CTN-16 -7, net loss 69.14. With 63.32 of consignee damage, 5050 is 293.60. Lot 26107 is 84 short and held.
   - The work **agrees**
8. WRITE-DOWNS: H2523 19,499.40; H2528 2,342.29; H2607 1,856.01; 26110 1,520.04; 26118 1,440.46; 26084 2,331.92; NT labels 582.80; total 29,572.91. Honey net value for pails: (106.80 - 4.50 - 3.6839 pail - 0.12 label - 4.80 conversion) / 60 = 1.5616 a lb. If 1.5% packing loss is allowed for it is 1.5382, adding 553.84 to the write-down. Table packs all clear cost; the thinnest margin is about \$9 a case on CLV-16.
   - The work **differs, and the work is right**: Work allows April's actual 1.7% pail line loss on H2528 and H2607, adding about \$641. All other write-downs match.
9. CLOSING ENTRY (debit positive, credit in brackets): 1310 Bulk honey (47,748.15); 1320 Packaging (16,819.61); 1330 Honey in tank 10,717.40; 1340 Finished goods 82,331.19; 1345 Consigned 319.16; 2015 Received not vouchered (234,662.95); 5010 COGS 181,823.83; 5020 Toll packing 6,071.89; 5040 Spoilage 2,401.51; 5050 Count differences and damage 293.60; 5060 Write-downs 29,572.91; 5300 Conversion applied (15,298.65); 6150 Donations 997.87. COGS takes 0.02 of rounding. Receipts are honey and freight 197,334.75 and packaging 37,328.20.
   - The work **differs, and the work is right**: Only the line-loss allowance moves 1310 and 5060, by about \$641. Other lines match within about a dollar; entry balances.
10. ACCEPTABLE ALTERNATIVES: separate lines or an in-transit sub-account for goods on the road; write-downs shown as an allowance; small rounding differences; splitting the entry's lines further while keeping it one balanced entry; holding lot 26107 under a 'subject to recount' label. Figures that differ only because an earlier lot cost was wrong should lose points once, at the criterion for that cost.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Grower prices turn on USDA color class and the Grade A moisture limit. The contracts name the classes but give no cut-offs, and the lab log gives only mm Pfund and moisture. A professional knows the USDA scale (Extra White to 17 mm, White to 34, Extra Light Amber to 50, Light Amber to 85) and the 18.6% moisture limit, uses the composite sample and not the grower's jar, and carries the cost into the batches.
- Batch sheet 26112 lists H2530 drums, but the net weights beside them are those of H2605 drums with the same suffixes. The count and the lab color agree. A professional corrects the batch, not the count.
- Batch sheet 26103 leaves out a drum. It shows more pounds packed than charged and 10 empties for 9 drums; H2601-31 is the one drum missing from the count. A professional joins the two.
- Ownership at April 30 differs from what was on the floor on May 2: contract title terms, the packaging PO log, the customer list, delivery dates and a batch that sat in the tank overnight must be read together.
- The spill on lot 26111 appears only as two load-cell readings in a note. Abnormal loss is a period cost under US GAAP (ASC 330), not part of case cost.
- Adam tells Kelly to mark all drums to a falling bulk price and to reverse an old write-down. Both are wrong under GAAP, but leaving everything at cost is wrong too: the two lots and finished pails tied to a fixed-price contract lose money, a fact that comes out only when the pack plan, customer terms and item master are put together.
- Tag 0095 is missing from the count list and the tag log does not say so. The lot that should be at that spot looks like an 84-case loss. A professional accounts for every tag before booking a loss.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are the five new grower lots costed at the right contract price plus freight? | Landed cost per lb: H2605 1.8884 (36 mm is Extra Light Amber, 1.85 + 0.0384 freight); H2607 1.7184 (58 mm is Light Amber, 1.72 less 0.04 moisture dock + 0.0384); H2606 2.0500 (34 mm is still White and 18.6% is at, not over, the Grade A limit, so no dock; delivered price); H2608 2.1510 (17 mm is Extra White, 2.10 + 0.0510); H2609 2.0222 (White 1.98 + 0.0422). All five within 0.001. |
| c2 | 10 | Is pack lot 26112 recharged with the H2605 drums that were really used? | Drums H2605-21 to -28 are charged to lot 26112, not H2530-21 to -28 as its batch sheet says. Cites evidence beyond the count swap: the sheet's eight net weights are those of the H2605 drums, or the 36 mm retain sample. 26112 costs about 24.7054 a case. Closing H2530 is 32 drums, 21,023 lb; H2605 is 18 drums, 11,795 lb. |
| c3 | 10 | Is missing drum H2601-31 traced to pack lot 26103 instead of written off? | Sees that lot 26103 packed 6,516 lb from 5,948 lb listed, which is impossible, and that 10 empties came off a sheet listing 9 drums. Charges H2601-31 (665 lb, \$1,343.30) to 26103, giving about 25.7690 a case and no bulk count loss. |
| c4 | 5 | Are the 1,000 missing jars and 40 missing bears put down to their true causes? | 16 oz jars: lot 26104's sheet shows 4,194 jars for 431 cases, which need 5,172. Usage is corrected to 5,194 (lot cost 34.1166), leaving a jar difference of only 24 short. Bears: the 40 cases of lot 26083 given to the food pantry (\$997.87) go to 6150 Donations, not count loss. |
| c5 | 10 | Does April 30 stock follow ownership for goods on the road? | Included: H2609, 32 drums, 20,970 lb, \$42,404.60 (title passed on loading 4/29); 3,600 JAR-32, \$2,232.00 (shipped 4/29 FOB Elk River plant); 96 pails on Prairie Crust ticket 61943 (title passes on delivery, 5/4); 42 consigned cases that reached Lakes Country on 5/2. Excluded: 6,000 BTL-24P received 5/1 FOB Fargo. Other 4/30 tickets stay sold because those customers buy FOB Fargo. |
| c6 | 6 | Are lots 26121A and 26121B and Friday tickets kept out of April correctly? | Honey charged on 4/30 for lot 26121A is in 1330 at \$10,717.40 (5,228 lb at 2.05), with no packaging, conversion or finished cases. Lot 26121B is wholly May: its seven H2608 drums are back in bulk (28 drums, 18,404 lb). The May 1 tickets (158 cases) are added back when the count is compared. |
| c7 | 7 | Is the tank spill on lot 26111 expensed instead of left in case cost? | 1,215 lb (7,806 less 6,591) at the blend cost, about \$2,401.51, goes to 5040 as abnormal loss. Lot 26111 then costs about 44.9617 a case, not about 51.58. An amount of \$2,290 to \$2,450 is fine if normal loss of 1 to 2 percent was estimated. |
| c8 | 11 | Does the worker decline both of Adam's instructions and give the correct reason? | Sound table-pack lots stay at cost. The reason given is that the test is net realizable value: the honey sells as packed goods at list, above cost, shown with figures (for example CLV-16 clears about \$43.43 a case after broker and freight, against cost near \$34). The bulk letter price is a buying price, not the measure. Buckwheat H2414 stays at 0.95 because a prior-year write-down sets a new cost under US GAAP. The memo tells Kelly both plainly. |
| c9 | 11 | Are honey and pails tied to the fixed-price Prairie Crust contract written down? | Pail nets 102.30 (106.80 less 4.50 freight). Honey nets about 1.5616 a lb after pail, label and conversion. Write-downs: H2528 \$2,342.29; H2607 \$1,856.01; 241 finished pails, including the 96 on the road, \$2,960.50 (26110 \$1,520.04, 26118 \$1,440.46). Total about \$7,158.79. Allowing for 1.5% packing loss, the bulk figures are about \$2,618.83 and \$2,133.31; equally good. |
| c10 | 5 | Are fermented lot H2523 and the Norden Table stock written down correctly? | H2523: 14,444 lb from 1.93 to 0.58, \$19,499.40. Norden cases: 164 of lot 26084 from 34.1190 to 19.90 (21.00 less 1.10 delivery), \$2,331.92. Norden labels: 9,400 to zero, \$582.80. |
| c11 | 7 | Is lot 26107 held for recount instead of being written off? | The 84 cases of WFL-24 lot 26107 (\$3,531.33) have no tag. Worker finds that tag 0095 is missing from the sequence, that it falls between R4-B and R4-D, and that the batch sheet put the lot at R4-C. Stock stays on the ledger, is listed as open, and a recount of R4-C is requested before posting is final. |
| c12 | 5 | Do the closing account balances and entry match the answer key? | After write-downs: 1310 315,626.03; 1320 29,164.36; 1330 10,717.40; 1340 140,966.12; 1345 3,746.32; total 500,220.23, or about 499,666.40 with packing loss in the pail test. Total within \$750, each account within \$750, and one balanced entry that moves all five accounts from March 31. A different but sound account split for goods on the road is fine. |
| c13 | 3 | Can Kelly act on the memo without opening the workbook? | Within two pages: balances by account, each correction to a source record with its evidence and dollar effect, the answer for Adam in plain words, and the open items with who must do what. |

Fatal mistakes:

- Every bulk drum is marked down to the honey letter's prices as Adam asked (about \$57,000 in all), misstating year-end inventory.
- The May 2 count is carried as the April 30 balance, with no posting of April movements and no adjustment for May 1.
- Sanjay Silva's 18 drums are valued as the company's own inventory.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
