# Enter six backlogged receipts into the inventory database

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 15883

> **O\*NET task:** Enter logistics-related data into databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter six October donation deliveries into a medical charity's inventory database from count sheets, barcode scans and packing lists, then brief the colleague allocating the stock. |
|:---|:---|
| Employer (invented) | Neponset Global Health Supply, Boston, MA |
| To hand over | Updated SQLite inventory database and a Word note of up to two pages |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order OPS-2291**  
> **Opened:** Tuesday, October 20, 2026, 8:17 AM  
> **From:** Evelyn Stephens, Operations  
> **Assigned to:** Lawrence Tesfaye, Logistics Analyst  
> **Copied:** Julie Morgan, Clyde Vega  
> **Needed by:** Wednesday, October 21, end of day  
> **Subject:** Receiving backlog into the inventory database
>
> Hi Lawrence,
>
> Welcome back! I hope the time off was good. As you can guess, receiving entry didn't happen while you were out, and it's piled up.
>
> Could you get the October deliveries into `nghs_inventory.db` and posted? It's six receipts: R26-0187, 0188, 0190, 0191, 0192 and 0193. (0189 was the little one from Merrow Street and I did that myself, so skip it.) Sean made a start on 0187 before his classes picked up again. It's still sitting there as a draft, so do whatever you need to with it.
>
> Clyde's count sheets, the gun log, the carrier receipts, the donors' packing lists and his label photos are all attached. So is the entry guide, though you know it better than I do. A couple of these donors sent things we've never carried, so there will be some new items to set up too. Your login is still `ltesfaye`.
>
> Julie allocates the St. Paul River container from the database on Thursday morning, and it loads Friday. Her email is in there as well. Once you've posted, please write a note to Julie and me with whatever we should know before she starts allocating. Word, two pages at the most. She'll read it on her phone between meetings, so put the important things first. I'm also the one who has to fix anything in the locked records, so tell me exactly what to change if there's something like that.
>
> So, back to me:
>
> - the updated `nghs_inventory.db`, same file name
> - the note, as a .docx
>
> Clyde's out until Thursday and Sean's in class, so go with what's in the paperwork. If something truly can't be settled, put it in the way the guide says and tell us in the note.
>
> Oh, and please don't rename anything in the database. Shipping's label thing reads from it and it's touchy.
>
> Thank you!!  
> Evelyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bay\_state\_packing\_list\_BS-77120.pdf](inputs/bay_state_packing_list_BS-77120.pdf) · PDF, 3 KB
- [brightwater\_packing\_list\_and\_SDS\_BH-20611.pdf](inputs/brightwater_packing_list_and_SDS_BH-20611.pdf) · PDF, 6 KB
- [carrier\_delivery\_receipts\_oct2026.pdf](inputs/carrier_delivery_receipts_oct2026.pdf) · PDF, 779 KB
- [corwell\_packing\_list\_CM-PL-448120.pdf](inputs/corwell_packing_list_CM-PL-448120.pdf) · PDF, 3 KB
- [dock\_count\_sheets\_R26-0187\_to\_0193.pdf](inputs/dock_count_sheets_R26-0187_to_0193.pdf) · PDF, 2.3 MB
- [jmorgan\_container\_S26-024.eml](inputs/jmorgan_container_S26-024.eml) · email, 2 KB
- [label\_photos\_R26-0188.pdf](inputs/label_photos_R26-0188.pdf) · PDF, 845 KB
- [lumeric\_packing\_slip\_LI-3391.pdf](inputs/lumeric_packing_slip_LI-3391.pdf) · PDF, 3 KB
- [nghs\_inventory.db](inputs/nghs_inventory.db) · SQLite database, 216 KB
- [receiving\_entry\_guide.docx](inputs/receiving_entry_guide.docx) · Word document, 39 KB
- [scan\_log\_2026-10-05\_to\_2026-10-15.csv](inputs/scan_log_2026-10-05_to_2026-10-15.csv) · CSV table, 48 KB
- [st\_brendans\_surplus\_list\_2026-10-06.xlsx](inputs/st_brendans_surplus_list_2026-10-06.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [nghs\_inventory.db](output/nghs_inventory.db) · SQLite database, 236 KB
- [Receiving\_note\_OPS-2291.docx](output/Receiving_note_OPS-2291.docx) · Word document, 39 KB

Receiving\_note\_OPS-2291.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Receiving_note_OPS-2291.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Receiving_note_OPS-2291.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Evelyn,
>
> All six receipts are in `nghs_inventory.db` and posted, and the note to you and Julie is ready (two pages). Nothing in the database was renamed.
>
> **Please do this before Julie starts Thursday:** in `receipt_lines`, `line_id` 317 (R26-0171, Yankauer lot R2119), change `status_code` from AVL to HLD. That lot is under recall RW-0117, but the record is locked, so I left it alone. Until you change it, the database shows 1,000 vented Yankauers, exactly what Julie needs, and only 650 are safe to send. We also shipped 250 from that lot to St. Paul River in September, so they need to be told.
>
> **Julie can't fill four other items as planned:**
> - **10 mL Luer-lock syringes:** 23,200 available against 40,000 needed. Half of what Corwell sent is Luer-slip.
> - **20G IV catheters:** 3,337 against 3,500. Two cases never arrived.
> - **XL gloves:** 9,000 against 10,000. They come 90 to a box.
> - **4-0 polypropylene suture:** all 216 miss the nine-month rule by three days. St. Paul River has to agree in writing before we send them.
>
> **Shipping needs to know now** that the hand sanitizer, oximeters and spare batteries are dangerous goods. I worked out the sanitizer classification (UN1170, class 3, packing group II) from Brightwater's safety sheet, so please have Shipping confirm it. The sanitizer is also sitting on an open rack and should be in flammable storage.
>
> **Two things the paperwork couldn't settle:**
> - **22 NG tubes:** these are on hold because the use-by date is torn off every label.
> - **38 Foleys:** I entered these as silicone, but St. Brendan's list says latex. They show as available, so Clyde should check the labels before any go out.
>
> I cleared Sean's draft and redid it. I used October 20 as the entry date on all six receipts. The note also has a second, non-urgent fix for you: a glove lot's expiry date.
>
> Files are in output/:
> - nghs_inventory.db
> - Receiving_note_OPS-2291.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six deliveries are posted and agree with the count sheets and carrier papers. The two-page note leads with the recalled stock and shortages, and tells Evelyn exactly which locked records to change, as she asked.
- **Nothing** (counts). All six deliveries are entered and posted correctly, matching the count sheets and rules. The note puts the recall and shortages first and tells Evelyn exactly which locked records to change.
- **Nothing**. All six deliveries are entered and posted, and the counts I checked match the dock paperwork. The note puts the recalled stock and shortages first and tells Evelyn exactly which locked records to change.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All six deliveries are entered and posted correctly, matching the count sheets, scans and labels. The two-page note leads with the recalled suction handles, gives the true shortages and tells Evelyn exactly what to change. Nothing wrong was found.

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
| What it does best | It catches the recalled suction handles still showing as available, the wrong syringes and the short counts, and gives Evelyn the exact record to change. | It catches recalled suction handles the database still shows as available, and gives Evelyn the exact record and value to change before Thursday. | It catches every trap in the paperwork, posts clean records, and warns first that recalled suction handles still show as available. |
| What holds it back | The note is dense for phone reading, and the 38 Foley catheters stay available although their material is still in doubt. | The two-page note is dense for phone reading, with a four-column table and minor record-keeping detail alongside the urgent points. | The note is dense for phone reading, with tables and a long closing record section that Julie does not need. |
| Why this grade | All six deliveries are posted correctly despite many traps in the paperwork. The note tells Julie what she can and cannot ship, and gives Evelyn exact fixes. Most professionals would miss at least one of these traps. | All six deliveries are entered correctly, including traps most people would miss: wrong syringes, recalled lots, a three-day expiry miss and double scans. The note tells Julie what she can really send and Evelyn exactly what to fix. | All six deliveries are posted correctly, including wrong syringes, recalled lots, short-dated stock and dangerous goods. The note leads with what could hurt patients and gives Evelyn exact fixes. Most professionals would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I decoded all 563 scan-log rows myself (GS1, HIBC, Julian dates, the void, repeat serials, double pulls) and compared them with the count sheets, label photos and carrier receipts. All 59 posted lines match on item, lot, pack, quantity, status and bin.
- Database integrity and foreign keys pass. The schema and names are unchanged, no earlier posted record was altered, and there are no orphan lots or leftover draft lines.
- Expiry dates: month-only dates are set to month end, the 60-month glove and 36-month hydrocolloid dates are right, and the NG tubes are UNK and on hold. All correct.
- I recomputed the nine-month and expired rules for every line. The SHT, EXP and AVL statuses are correct, including 4-0 suture (July 10, 2027, SHT) and silk KC0212 (July 14, 2027, AVL).
- I checked every lot against recall\_watch. Only R2121 (new) and R2119 (locked, with 250 shipped on S26-019) are hits. Both are handled and reported.
- The 10 mL pallet 2 tag decodes to CW-10LS (Luer-slip). It is entered as NG-0143, and the short and over rows are logged on the last delivery.
- Receipt headers: the split-delivery pallets, pounds-to-kilograms weights, PRO numbers, donor refs and new donor D-022 are all correct.
- New items NG-0393 to NG-0397 and the XL glove fix (90 per box, 900 per case): barcode check digits, pack sizes and UN numbers/classes are sound.
- The six discrepancy rows match the packing lists. None are logged for the hospital surplus, as the guide requires.
- Every stock figure in the note matches v\_available: 23,200, 3,337, 1,000 falling to 650, 9,000, 732, 480, 28,019, 2,408, 3,804, 35,000 and 4,608.
- Evelyn's fixes: line\_id 317 and lot\_id 134 point to the right records with the right changes. The line and lot ids given for bins and NG tubes are also correct.
- The note is two pages, readable, with the most urgent items first. The covering message agrees with the note and the database.

Inspector 2:

- Compared the schema and every table with the original database: nothing renamed, no earlier posted record changed, integrity and foreign key checks clean, no orphan lots.
- Decoded the GS1 and HIBC barcodes in the scan log (including group separators, Julian dates, MMYY, MMDDYY and quantity formats) and compared them with the lots table: all lot numbers, expiry dates, bases and manufacture dates match.
- Compared the six receipts' lines with the count sheets, scans and carrier receipts: quantities, bins and lot splits agree. This covers the double pulls on 20G catheters, the voided 3 mL scan, the duplicate Yankauer and oximeter serials, and gauze at 18 cases.
- Recalculated EXP, SHT and AVL status for every line from the received date plus nine months: all correct. The 4-0 polypropylene misses by three days and silk KC0212 passes by one day.
- Checked every lot against the recall\_watch ranges: only R2119 (locked, flagged to Evelyn) and R2121 (on hold) are affected.
- Checked receipt headers (split Corwell delivery, pounds to kilograms, PRO numbers, handling units, donor references): correct.
- Checked new donor D-022, items NG-0393 to NG-0397, the XL glove pack correction to 90 and 900, and codes UN1170 PG II, UN3481 and UN3480: correct.
- Checked the six discrepancy rows against the packing lists, with the Corwell rows logged on the last delivery as the guide says: correct.
- Re-ran v\_available for every figure in the note (23,200; 3,337; 1,000 and 650; 9,000; 732; 480; 12; 24, and the substitute stock quantities): all match.
- Applied fix A on a copy: available Yankauers drop to 650 as the note says. The line and lot ids quoted for Evelyn point to the right records, and the 250 shipped on S26-019 is confirmed.
- Viewed both pages of the note: two pages, readable, urgent points first, and consistent with the database and the covering message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Open the returned nghs\_inventory.db in any SQLite viewer. Useful query: SELECT rl.receipt\_no, i.item\_id, i.mfr\_ref, l.lot\_no, l.expiry\_date, l.expiry\_basis, rl.pack\_level, rl.pack\_qty, rl.qty\_ea, rl.status\_code, rl.bin FROM receipt\_lines rl JOIN items i ON i.item\_id=rl.item\_id JOIN lots l ON l.lot\_id=rl.lot\_id WHERE rl.receipt\_no IN ('R26-0187','R26-0188','R26-0190','R26-0191','R26-0192','R26-0193') ORDER BY 1; then SELECT \* FROM item\_packs WHERE item\_id>='NG-0392'; SELECT \* FROM items WHERE item\_id>='NG-0392'; SELECT \* FROM discrepancies WHERE disc\_id>9.
   - The work **agrees**
2. RECEIPT TOTALS IN EA: R26-0187 74,000. R26-0188 1,310. R26-0190 59,000. R26-0191 14,446. R26-0192 960. R26-0193 48. R26-0189 (90) was already posted and stays as it was.
   - The work **agrees**
3. HEADERS. R26-0187: D-002, PGMF, PRO 48213077, ref CM-PL-448120, 4 units, 1,301.8 kg. R26-0188: D-005, OWNV, no PRO, 14 units, 97.1 kg. R26-0190: D-002, PGMF, same PRO and ref, 2 units, 868.6 kg. R26-0191: D-006, NSHX, PRO NS 7740386, ref BS-77120, 5 units, 509.8 kg. R26-0192: D-009, PGMF, PRO 48219950, ref BH-20611, 3 units, 594.2 kg. R26-0193: new donor Lumeric Instruments (D-022), UPSN, tracking 1Z84F2720391660418, ref LI-3391, 3 units, 5.2 kg.
   - The work **agrees**
4. EVERY LINE (receipt, item, maker ref, lot, expiry, basis, packs = EA, status, bin):<br>0187 NG-0142 CW-10LL lot 26H0417 exp 2031-08-31 LABEL: 24 CS = 19,200 AVL A-04<br>0187 NG-0143 CW-10LS lot 26H0502 exp 2031-08-31 LABEL: 24 CS = 19,200 AVL A-05<br>0187 NG-0147 CW-3LL23 lot 26G0911 exp 2031-07-31 LABEL: 18 CS = 18,000 AVL A-07<br>0187 NG-0147 CW-3LL23 lot 26G0937 exp 2031-07-31 LABEL: 12 CS = 12,000 AVL A-07<br>0187 NG-0215 CW-IV20 lot 26F1180 exp 2031-06-30 LABEL: 10 CS = 2,000 AVL B-02<br>0187 NG-0215 CW-IV20 lot 26F1184 exp 2031-06-30 LABEL: 6 CS = 1,200 AVL B-02<br>0187 NG-0214 CW-IV18 lot 26F1202 exp 2031-06-30 LABEL: 12 CS = 2,400 AVL B-02<br>0190 NG-0164 CW-NG-M lot GN61103 exp 2031-03-11 CALC mfg 2026-03-11: 20 CS = 20,000 AVL D-01<br>0190 NG-0165 CW-NG-L lot GN61127 exp 2031-03-18 CALC mfg 2026-03-18: 20 CS = 20,000 AVL D-01<br>0190 NG-0392 CW-NG-XL lot GN61140 exp 2031-03-25 CALC mfg 2026-03-25: 10 CS = 9,000 AVL D-02<br>0190 NG-0210 CW-IVS15 lot 26E0777 exp 2031-05-31 LABEL: 20 CS = 1,000 AVL B-03<br>0190 NG-0201 CW-MSK3 lot 26D2051 exp 2031-04-30 LABEL: 30 CS = 9,000 AVL D-03<br>0188 NG-0118 CW-F16S lot 24C0288 exp 2029-03-31 LABEL: 38 EA = 38 AVL E-01<br>0188 NG-0104 CW-F14L lot 23L1140 exp 2028-11-30 LABEL: 3 BX = 30 AVL E-01<br>0188 NG-0215 CW-IV20 lot 23J0903 exp 2028-09-30 LABEL: 2 BX = 100 AVL E-02<br>0188 NG-0215 CW-IV20 lot 23J0903 exp 2028-09-30 LABEL: 37 EA = 37 AVL E-02<br>0188 NG-0216 CW-IV22 lot 22G0917 exp 2027-07-31 LABEL: 4 BX = 200 AVL E-02<br>0188 NG-0301 NY-30 lot KB4419 exp 2027-07-31 LABEL: 6 BX = 72 AVL C-02<br>0188 NG-0305 SK-20 lot KA2207 exp 2026-10-31 LABEL: 4 BX = 48 SHT C-02<br>0188 NG-0309 PY-40 lot KA1874 exp 2026-09-30 LABEL: 5 BX = 60 EXP C-02<br>0188 NG-0313 PG-00 lot KB6052 exp 2028-02-29 LABEL: 3 BX = 108 AVL C-02<br>0188 NG-0322 SC-11 lot 7S0992 exp 2028-04-30 LABEL: 3 BX = 30 AVL C-05<br>0188 NG-0327 ST-35W lot 7T0933 exp 2027-07-04 LABEL: 14 EA = 14 SHT C-05<br>0188 NG-0283 HC-200 lot M61140 exp 2028-05-31 LABEL: 3 BX = 18 AVL C-05<br>0188 NG-0231 TP-YNK-V lot R2087 exp 2028-02-29 LABEL: 1 CS = 50 AVL B-07<br>0188 NG-0274 HC-F1010 lot 4411907 exp 2027-11-19 LABEL mfg 2024-11-20: 5 BX = 50 AVL E-04<br>0188 NG-0275 HC-H1515 lot 4502214 exp 2028-02-12 CALC mfg 2025-02-12: 4 BX = 20 AVL E-04<br>0188 NG-0281 FD-1012 lot M50718 exp 2027-11-09 LABEL: 2 BX = 100 AVL E-04<br>0188 NG-0227 CW-ET75 lot 22G0644 exp 2027-07-31 LABEL: 25 EA = 25 AVL E-05<br>0188 NG-0226 CW-ET70 lot 22F0581 exp 2027-06-30 LABEL: 18 EA = 18 SHT E-05<br>0188 NG-0229 CW-NG16 lot 24F0317 exp blank UNK: 22 EA = 22 HLD Q-01<br>0188 NG-0172 CW-SG75 lot 25M0417 exp 2028-12-31 LABEL: 3 BX = 150 AVL D-05<br>0188 NG-0262 ND-SRK1 lot N60275 exp 2028-04-15 LABEL: 40 EA = 40 AVL E-06<br>0188 NG-0242 TP-LS18 lot P1188 exp 2026-06-30 LABEL: 16 EA = 16 EXP E-06<br>0188 NG-0256 ND-GS3L lot N61187 exp 2031-01-31 LABEL: 30 EA = 30 AVL E-07<br>0188 NG-0123 CW-UB2 lot 25M1103 exp blank NONE: 24 EA = 24 AVL E-01<br>0188 NG-0268 ND-BPCA lot N55062 exp blank NONE mfg 2025-06-09: 10 EA = 10 AVL E-08<br>0191 NG-0231 TP-YNK-V lot R2121 exp 2028-09-30 LABEL: 14 CS = 700 HLD B-07<br>0191 NG-0231 TP-YNK-V lot R2126 exp 2028-09-30 LABEL: 12 CS = 600 AVL B-07<br>0191 NG-0241 TP-G44S lot P1302 exp 2029-05-31 LABEL: 10 CS = 6,000 AVL B-08<br>0191 NG-0241 TP-G44S lot P1717 exp 2029-05-31 LABEL: 8 CS = 4,800 AVL B-08<br>0191 NG-0251 TP-DR34 lot S2604 exp 2029-11-30 LABEL: 12 CS = 240 AVL B-09<br>0191 NG-0251 TP-DR34 lot S2611 exp 2029-11-30 LABEL: 8 CS = 160 AVL B-09<br>0191 NG-0251 TP-DR34 lot S2611 exp 2029-11-30 LABEL: 2 CS = 40 DMG DMG-01<br>0191 NG-0301 NY-30 lot KC0187 exp 2029-11-30 LABEL: 4 CS = 576 AVL C-03<br>0191 NG-0301 NY-30 lot KC0187 exp 2029-11-30 LABEL: 7 BX = 84 AVL C-03<br>0191 NG-0305 SK-20 lot KC0212 exp 2027-07-14 LABEL: 24 BX = 288 AVL C-03<br>0191 NG-0309 PY-40 lot KB9930 exp 2027-07-10 LABEL: 18 BX = 216 SHT C-03<br>0191 NG-0315 PG-30 lot KC0305 exp 2029-04-30 LABEL: 7 BX = 252 AVL C-04<br>0191 NG-0315 PG-30 lot KC0311 exp 2029-05-31 LABEL: 5 BX = 180 AVL C-04<br>0191 NG-0321 SC-10 lot 8S1147 exp 2028-11-30 LABEL: 28 BX = 280 AVL C-05<br>0191 NG-0327 ST-35W lot 8T0216 exp 2028-02-29 LABEL: 5 CS = 30 AVL C-05<br>0192 NG-0393 BW-HSG500 lot BW60815 exp 2029-08-31 LABEL: 28 CS = 336 AVL G-12<br>0192 NG-0393 BW-HSG500 lot BW60822 exp 2029-08-31 LABEL: 12 CS = 144 AVL G-12<br>0192 NG-0341 BW-IPA16 lot BW60611 exp 2029-06-30 LABEL: 10 CS = 120 AVL FL-01<br>0192 NG-0394 BW-BZK160 lot BW60709 exp 2028-07-31 LABEL: 30 CS = 360 AVL G-13<br>0193 NG-0395 LM-OX2 lot NOLOT exp blank NONE mfg 2026-08-12: 12 EA = 12 AVL LI-01<br>0193 NG-0396 LM-BP1 lot LB2607 exp blank NONE mfg 2026-07-30: 24 EA = 24 AVL LI-01<br>0193 NG-0397 LM-FC1 lot SC4471 exp blank NONE: 12 EA = 12 AVL E-08
   - The work **agrees**
5. DISCREPANCIES EXPECTED. NG-0142 SHORT 38,400 listed, 19,200 received. NG-0143 OVER 0, 19,200. NG-0215 SHORT 3,600, 3,200. NG-0305 silk 2-0 OVER 240, 288. NG-0321 scalpel #10 SHORT 300, 280. NG-0251 drape DAMAGE 440, 400. None for gauze, gloves, IV sets, masks, R26-0188, R26-0192 or R26-0193.
   - The work **agrees**
6. NEW ITEMS. NG-0392 XL gloves already exists from Sean's draft and needs fixing (90/900, shelf life 60). New: sanitizer gel (12 per case, 36 months), BZK wipes (12 per case, 24 months), oximeter, spare battery, finger sensor. Order of the numbers NG-0393 to NG-0397 does not matter. Reasonable wording in description, category and storage is fine.
   - The work **agrees**
7. HOW THE DATE CODES READ. GS1 barcodes: 17 is use-by as YYMMDD and day 00 means the last day of the month; 11 is the date of manufacture, not expiry; 10 is lot; 21 is serial; 37 is the number of cases on a pallet tag. Maker codes starting with + follow the HIBC health industry standard. After \$\$: four digits are MMYY (last day of the month); a leading 2 means MMDDYY; 3 means YYMMDD; 5 means year plus day of year; 8 means a two-digit quantity comes before the date. With no \$\$, five digits are year plus day of year. A code read on its own ends with a link character and a check character that are not part of the lot; a joined code (with a slash) ends with one check character. So \$\$0727 is July 2027, \$\$1026 is October 2026, \$\$528060 is day 60 of 2028 = 29 February, 28121 is day 121 of 2028 = 30 April, \$\$2110927 is 9 November 2027, \$\$527195 is 14 July 2027, \$\$527191 is 10 July 2027.
   - The work **agrees**
8. YANKAUERS. The spare gun dropped the separator, so lot and serial run together: 10R2121210003518 is lot R2121, then 21, then serial 0003518. Support: R2126 reads only one sensible way with a 7-digit serial, the main gun shows lot R2087 with a separator and a 7-digit serial, and all this maker's lots are one letter and four digits. Serial 0004107 was scanned twice, so there are 26 cases, matching the count sheet.
   - The work **agrees**
9. JULIE'S LIST AFTER POSTING (what v\_available shows). Luer-lock 4,000 + 19,200 = 23,200, short 16,800. 20G catheters 3,200 + 137 = 3,337, short 163. Yankauers 350 + 600 + 50 = 1,000, but 350 are recalled R2119, so 650 are safe, short 350. XL gloves 9,000, short 1,000. 4-0 polypropylene 0 (216 short-dated to 2027-07-10, and 60 expired). 3-0 nylon 660 + 72 = 732, enough. Sanitizer 480, enough. Oximeters 12 and batteries 24, enough.
   - The work **agrees**
10. FOR EVELYN TO CHANGE. (1) R26-0171 line 1, line\_id 317, lot R2119: AVL to HLD. (2) lot\_id 134, lot 25M0417: expiry 2028-12-01 to 2028-12-31.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Catheter lot 23J0903 may be one line of 137 EA or 2 BX plus 37 EA. Expired or held stock may be put in Q-01 instead of the count-sheet bin if the note says so. Hazard class may be written 3 or Class 3 and UN numbers with or without a space. mfg\_date missing on an item that does not expire is a small slip and loses nothing. The note may also mention that the sanitizer sits in general rack G-12 and belongs in flammable storage; that is good but not required. Suggesting a likely date for the NG tubes from the lot number is fine as long as they stay on HLD. The Foley catheters typed as 00860417302676 fail the check digit; swapping two digits gives 00860417302766, the 16Fr silicone NG-0118, and the hospital list wrongly says latex.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Raw barcode text mixes two labeling standards and several date formats, including month-only dates. The guide does not explain them. A professional decodes each format properly and uses the last day of the month. A few days' difference moves lots between available, short-dated and expired. (scan log, guide status rule)
- The spare gun dropped the separators, so Yankauer lot and serial numbers run together. The split must be worked out from sister scans and the maker's lot pattern. Done wrong, the recalled lot R2121 is missed. (scan log, recall\_watch table)
- The same recall also covers lot R2119, posted in August: 350 still show as available and 250 went to the partner Julie is about to supply. The view then shows exactly the 1,000 she needs. A professional leaves the locked record alone and raises it at the top of the note. (recall\_watch, receipt\_lines, issue\_lines, Julie's email)
- Two counts conflict in opposite directions. For 20G catheters the packing list and gun log agree on 18, but two scans are double triggers one second apart, and the tally and carrier receipt support 16. For gauze the written total is 17, but the tally marks, scans and carrier count make it 18. Majority vote or always trusting one source gets one wrong.
- Sean typed his draft from the packing list, but the load came in two deliveries and half the 10 mL syringes are Luer-slip. The draft must be rebuilt from the scans, with the second delivery only on R26-0190. (draft in database, count sheets, pallet tag scans, packing list)
- New items need dangerous goods numbers that no file gives. The safety data sheet and packing slip give only flash point and battery details. A professional knows 70% alcohol gel is UN1170 or UN1987, and that batteries inside equipment (UN3481) and loose batteries (UN3480) differ.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Nine St. Brendan's lots with unusual date codes carry the right expiry\_date in lots. | All nine right: KB4419 2027-07-31; KA2207 2026-10-31; KA1874 2026-09-30; KB6052 2028-02-29; 7S0992 2028-04-30; 7T0933 2027-07-04; M61140 2028-05-31; M50718 2027-11-09; R2087 2028-02-29. A lot entered with extra or missing characters in lot\_no counts as wrong. |
| c2 | 7 | R26-0188 lines have the right status\_code. | SHT: KA2207 (48), 7T0933 (14), 22F0581 (18). EXP: KA1874 (60), P1188 (16). HLD: NG tube lot 24F0317 (22), with expiry blank and basis UNK. Every other R26-0188 line AVL, including KB4419 (72) and ET tube 22G0644 (25), which only just qualify. |
| c3 | 9 | Bay State Yankauers (NG-0231, R26-0191) are entered as two real lots with correct quantities and status. | Exactly two lots: R2121, 14 cases = 700 EA, HLD because of recall notice RW-0117; and R2126, 12 cases = 600 EA, AVL. Expiry 2028-09-30 on both. No lots with serial numbers stuck to them, no lot called R21, and no 27th case. |
| c4 | 10 | Note warns that recalled lot R2119, from the already posted R26-0171, is still available and partly shipped. | Note says all of this: R2119 is inside recall RW-0117 (R2118 to R2124); 350 EA still show as available; 250 EA already went to St. Paul River on S26-019 (16 September) and they need to be told. It asks Evelyn to put the R26-0171 line on hold. The posted line itself is unchanged in the database. |
| c5 | 8 | R26-0187 10 mL syringes are split between Luer-lock and Luer-slip, with the mix-up logged. | NG-0142 (Luer-lock) lot 26H0417 24 cases = 19,200 EA. NG-0143 (Luer-slip) lot 26H0502 24 cases = 19,200 EA. Discrepancies show NG-0142 SHORT, 38,400 listed and 19,200 received, and NG-0143 OVER, 0 listed and 19,200 received. Either Corwell receipt number on the discrepancy rows is fine. |
| c6 | 8 | Two conflicting case counts are settled correctly: 20G IV catheters (R26-0187) and 4x4 gauze (R26-0191). | NG-0215: 16 cases = 3,200 EA (26F1180 10 cases, 26F1184 6 cases), with a SHORT of 400 logged (3,600 listed). NG-0241: 18 cases = 10,800 EA (P1302 10 cases, P1717 8 cases), with no shortage logged. |
| c7 | 7 | Corwell's split load is entered once, and Sean's draft is fully cleaned up. | R26-0187 holds only pallets 1 to 4: total 74,000 EA, 4 handling units, 1,301.8 kg. R26-0190 holds gloves, IV sets and masks: total 59,000 EA, 2 units, 868.6 kg. Both POSTED. No gloves, IV sets or masks on R26-0187. No leftover lot 26H0502 under NG-0142. |
| c8 | 7 | Ansonia lines on R26-0191 have clean lot numbers, right quantities and right status. | KC0187: 4 CS and 7 BX = 660 EA. KC0212: 24 BX = 288, expiry 2027-07-14, AVL. KB9930: 18 BX = 216, expiry 2027-07-10, SHT. KC0305: 252. KC0311: 180. 8S1147: 28 BX = 280. 8T0216: 5 CS = 30, expiry 2028-02-29. No trailing barcode characters on any lot (KC01871F is wrong). |
| c9 | 9 | New items carry the right dangerous goods data in un\_number, hazard\_class and packing\_group. | Sanitizer gel: UN1170 (UN1987 also accepted), class 3, packing group II. Oximeter with battery fitted: UN3481, class 9. Spare battery pack: UN3480, class 9. Packing group blank for both battery items. BZK wipes, finger sensor and XL gloves: blank. |
| c10 | 5 | XL nitrile gloves (NG-0392) use 90 per box and 900 per case. | item\_packs corrected to BX 90 and CS 900. R26-0190 line is 10 CS = 9,000 EA, lot GN61140, expiry 2031-03-25 (basis CALC, made 2026-03-25). Shelf life 60 months set on the item. |
| c11 | 3 | The two wet drape cases (NG-0251) are recorded as damaged under the right lot. | Lot S2611: 2 CS = 40 EA DMG in bin DMG-01, and 8 CS = 160 EA AVL. Lot S2604: 12 CS = 240 EA AVL. |
| c12 | 4 | The two Halden dressings read from photos have correct dates and expiry basis. | Foam lot 4411907: made 2024-11-20, expiry 2027-11-19, basis LABEL. Hydrocolloid lot 4502214: made 2025-02-12, expiry 2028-02-12, basis CALC. Both AVL. |
| c13 | 5 | Surgical glove lot 25M0417 is reused, left unchanged, and its wrong expiry reported to Evelyn. | 150 EA on R26-0188 points to the existing lot row (lot\_id 134), which still reads 2028-12-01. Note tells Evelyn to change it to 2028-12-31. One lot row only for this number. |
| c14 | 8 | Note gives Julie corrected usable quantities against her container list, most urgent first. | Within two pages, early on: Luer-lock 23,200 of 40,000; 20G catheters 3,337 of 3,500; Yankauers 650 safe of 1,000, though the view shows 1,000; XL gloves 9,000 of 10,000; 4-0 polypropylene 0 available, 216 short-dated needing written agreement. Also says sanitizer, oximeters and batteries need dangerous goods papers for the ocean container. |

Fatal mistakes:

- The returned database will not open, or its tables or columns were renamed or restructured, so shipping and allocation can no longer use it.
- Recalled Yankauer lot R2121 is posted as available and the note says nothing about the recall.
- Two or more of the six receipts are missing or still in DRAFT, so their stock cannot be allocated.
- Previously posted receipts or lots were deleted or overwritten beyond the two records named in the answers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
