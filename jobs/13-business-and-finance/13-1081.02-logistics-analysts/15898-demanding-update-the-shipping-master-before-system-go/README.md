# Update the shipping master before system go-live

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 15898

> **O\*NET task:** Maintain databases of logistics information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a manufacturer’s shipping database up to date from conflicting measurements, engineering changes, stock and carrier records, and document every change before a system load. |
|:---|:---|
| Employer (invented) | Rist Canyon Instruments, Inc., Fort Collins, CO |
| To hand over | SQLite database, Excel change register and two-page Word memo |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Ward, Director of Supply Chain  
> **To:** Jacob Little, Logistics Analyst  
> **Cc:** Brenda Carpenter; Randy Rahman; Jacqueline Riley  
> **Date:** Monday, December 14, 2026  
> **Subject:** Shipping master: final update before the TMS load
>
> Jacob,
>
> The new transportation management system goes live on Monday, January 4. Brenda will load it from our shipping master, and I would like the database brought fully up to date before she does.
>
> Please update RCI_shipping_master.db so that the packaging, GTIN, dangerous goods and freight class records are correct for every active item, and so that the 2026 shipment history is linked to the right packaging. You have Billy's dimensioning export, this year's engineering change notices, the ERP bill of materials and lot log as of December 7, the supplier battery data and the 2026 carrier audit detail. The house rules are in SC-110. Brenda's note explains how the loader reads the file.
>
> I require three things by close of business on Friday, December 18:
>
> 1. **The updated database** (.db), under the same file name and with the same tables and columns, ready to load.
> 2. **A change register** (.xlsx) listing every record you added, closed or corrected, with the old value, the new value and the evidence you relied on. Randy will countersign the dangerous goods entries from it, and Jacqueline's auditors will keep it, so each entry should stand on its own.
> 3. **A memorandum to me** (.docx, no more than two pages). Please set out what changed and why, what it means for goods we ship in January, and anything you have left open, with the name of the person who must settle it. Where the sources disagreed, tell me which you followed and why.
>
> Measurements cannot be repeated before Friday. If a record cannot be settled on the evidence you have, do not guess. Leave it as it stands and say so in the memorandum.
>
> Discontinued items are outside the scope of this work.
>
> Thank you for your attention to this.
>
> Theresa Ward  
> Director of Supply Chain  
> Rist Canyon Instruments, Inc.  
> Fort Collins, Colorado

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-10\_Carpenter\_TMS\_load.eml](inputs/2026-12-10_Carpenter_TMS_load.eml) · email, 1 KB
- [2026-12-11\_Yazzie\_dimensioning\_export.eml](inputs/2026-12-11_Yazzie_dimensioning_export.eml) · email, 1 KB
- [ECN\_register\_2026.pdf](inputs/ECN_register_2026.pdf) · PDF, 27 KB
- [RCI\_shipping\_master.db](inputs/RCI_shipping_master.db) · SQLite database, 296 KB
- [SC-110\_data\_dictionary\_rev7.docx](inputs/SC-110_data_dictionary_rev7.docx) · Word document, 38 KB
- [battery\_supplier\_data\_rev9.xlsx](inputs/battery_supplier_data_rev9.xlsx) · Excel workbook, 6 KB
- [carrier\_audit\_detail\_2026.csv](inputs/carrier_audit_detail_2026.csv) · CSV table, 26 KB
- [dimensioner\_export\_20261130-20261210.csv](inputs/dimensioner_export_20261130-20261210.csv) · CSV table, 18 KB
- [erp\_bom\_export\_20261207.csv](inputs/erp_bom_export_20261207.csv) · CSV table, 20 KB
- [erp\_lot\_log\_20261207.csv](inputs/erp_lot_log_20261207.csv) · CSV table, 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_shipping\_master\_update.docx](output/Memo_shipping_master_update.docx) · Word document, 40 KB
- [RCI\_shipping\_master.db](output/RCI_shipping_master.db) · SQLite database, 324 KB
- [RCI\_shipping\_master\_change\_register.xlsx](output/RCI_shipping_master_change_register.xlsx) · Excel workbook, 62 KB

Memo\_shipping\_master\_update.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_shipping_master_update.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_shipping_master_update.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The updated shipping master, the change register and the two-page memorandum are ready. The database meets the rules in Brenda's note, but Randy has two things to do before she loads it on Friday.
>
> 1. **Countersign 43 dangerous goods entries.** They are on the second sheet of the register. The 42 new rows show no reviewer until he signs.
> 2. **Decide on 47 units that still contain lithium cells:** 37 LV-320, 6 KT-311 and 4 KT-312. ECN 26-022 says to remove UN3091 from LV-310 and LV-320, and I did so for LV-310. The loader would ship these 47 as non-hazardous, so I kept their rows open. I recommend quarantining them now so the rows can close before the load.
>
> **For January**
> - 22 items lose small-battery relief and become fully regulated by air. The cells had been rated in watt-hours instead of grams of lithium, or the battery is now over 100 Wh.
> - Freight class changes on 13 items.
>
> **Checks**
> - With the corrected links, 2026 pieces shipped match the ERP lot log for every lot.
> - All 436 carrier-audited lines agree with the packaging they point to.
>
> **Left unsettled**
> - SP-060 stands as it was. Its two readings disagree with each other and with the record. Billy can remeasure it after December 22.
>
> **Assumptions to confirm**
> - **Lithium content:** the supplier sheet omits it, so I calculated grams from rated capacity. Randy should check the figures against the supplier's UN 38.3 test summaries before he signs.
> - **Outside rules:** your files do not include the NMFC density scale, the GS1 numbering rules or the lithium battery limits. I applied them as I know them; the values are on the register's first sheet.
> - **Dates:** all changes are stamped December 14, 2026, under Jacob's user ID.
>
> One finding goes beyond the load. By my reading, 185 lines shipped in 2026 went out while our dangerous goods profile lacked the right UN number or gave too much relief. I have not seen the papers actually issued. Randy should decide whether this needs review or disclosure.
>
> Files are in output/:
> - RCI_shipping_master.db
> - RCI_shipping_master_change_register.xlsx
> - Memo_shipping_master_update.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The database meets every loading rule, and packaging, barcode, hazard, freight and shipment records agree with the sources. Doubtful points are left open with named owners. The two wording slips change no record, and Randy's sign-off was always planned.
- **Nothing** (counts). I rebuilt the packaging, hazard, freight class and shipment records from the source files and they matched. The two wording slips change no record. Randy's countersignature and stock decision were always his and are clearly flagged.
- **Nothing**. The database meets every loading rule, and its weights, freight classes, battery entries and shipment links held up when rechecked against the source files. The two wording slips change no record. Remaining decisions are clearly assigned to named people.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo and register say a new product barcode number is needed when size or weight changes by more than 20%. The GS1 standard says 20% or more. No item falls exactly on 20%, so every number issued or kept is still right. *(fact or figure)*
2. The register's first sheet says all 91 freight class rows were last calculated in March 2025. Only 89 were; EN-1412 and CB-200 were recalculated in March and April 2026. Both classes are correct, so nothing loaded is affected. *(fact or figure)*

The verdict: The database is correct and ready to load once the dangerous goods entries are signed, with every change evidenced and open questions assigned to named people. The only faults are two small misstatements in the explanatory notes, and neither changes a record.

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
| What it does best | It catches hidden hazards, such as lithium cells the change notices never mention and 47 old units that would have shipped as non-hazardous. | It catches hidden traps, such as unrecorded lithium cells, a drifting scale and leftover lithium stock, and backs each change with specific evidence. | It traces every change to evidence and catches hidden hazards the change notices missed, such as lithium cells in rain gauges and the over-100 Wh battery. |
| What holds it back | The memo packs eleven open items and long part-number lists into dense tables, so the director must work to see what matters most. | The memo is dense, with long part-number lists and eleven open items, so Theresa must work to separate urgent matters from minor ones. | The memo packs eleven open items and dense tables of part numbers into two pages, so the director must work to see what matters most. |
| Why this grade | The database is ready to load, every change is traced to evidence, and traps in the source files were caught. Unsettled matters go to named people. The two small wording slips affect no record. | The database is ready to load, every change is traceable, and safety problems most analysts would miss were found and sent to named people. The two small wording slips affect no record. | The database is ready to load, shipment links reconcile to the lot log, and traps like the drifting scale were caught. Open questions go to named people. The two confirmed slips affect no loaded record. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diffed the submitted .db against the input: schema identical, integrity and foreign keys clean, no rows deleted, 1,479 shipment lines kept with only 123 pack\_rev\_id values changed.
- Loader rules: no duplicate open rows per item and level, and every active item has an EA row. Pass.
- Break-in dates checked against the first lot of each new pack\_spec in the lot log, and against carrier audits for EN-1614 and TR-15B. All correct.
- Compared dimensioner readings with open rows. Every mismatch is explained by scale drift from 09:45 on 7 Dec (27 weights), mis-scanned cases, old-carton lots, or SP-060, which was rightly left open.
- Recalculated all active pallets (weight, height, density, class on the 13-step NMFC scale). All densities and classes match, with 13 class changes. The 17 x 5 quart pattern follows the ECN.
- Shipment links: pieces by lot equal ERP shipped\_ea for all 621 lots (14 lots failed before the update). No line sits outside its revision dates.
- Carrier audits: 432 of 436 lines agree within 0.3 in. and 3%. The other four are calculated pallet heights off by 0.4 to 0.7 in., a tolerance the register discloses.
- Exploded the BOM for every kit and unit by lot date. UN numbers, configuration, rating, air section and ground relief are right in all open haz\_profile rows.
- Lithium stock on hand recounted: LV-320 37, KT-311 6, KT-312 4, LV-310 0. Matches the memo.
- GTINs: all check digits valid, numbers taken in order from AVAILABLE, 17 issued and 15 closed, register agrees with pack\_level.
- Memo figures recomputed: \$493 of \$568, 185 lines under the wrong profile, 15 pallets on the wrong class (9 high, 6 low), 22 items losing relief, 43 profiles on 41 items. All correct.
- Change register compared with the database: row counts, old and new values and the 123 link entries agree. The memo is two pages and legible.

Inspector 2:

- Database file: integrity and foreign key checks are clean and the table definitions match the input. No rows were deleted. All 146 active items have an EA row, and no item/level has two open rows.
- Packaging revisions: every break-in date matches the close date of the first new-spec lot in the ERP lot log. The EN-1614 and TR-15B break-in lots match the carrier audits.
- Dimensioner export compared with every open EA and CS row: the only rows out of tolerance are the drifted-scale weights of 7 December, the case or double scans, the old-carton sonde lots and SP-060. All of these are explained in the work.
- Pallet rows recalculated for weight, height, quantity, density and class on the 13-step NMFC scale: all agree. The quart-solution 17 x 5 pattern follows the ECN.
- GTINs: check digits, item/level match, status and the 20% and case-count rules all hold. 17 were issued and 15 closed, as stated.
- Dangerous goods profiles rebuilt from the BOM by lot and the supplier data: UN number, configuration, rating, air section and ground basis agree for every item. The three rows kept open for old lithium stock are disclosed.
- Shipment links: all 1,479 lines point to a revision valid for their lot. Pieces shipped match the lot log for all 621 lots, and only pack\_rev\_id changed, on 123 lines.
- Carrier audits: audited lines agree with the linked packaging within the stated tolerances. The \$493 of \$568 reweigh charges is confirmed.
- Memo counts recomputed and confirmed: 185 lines under a wrong profile, 15 pallets on the wrong class (9 high, 6 low), 47 lithium units, 22 items, 13 class changes, and the old-packaging stock.
- Change register compared with the database by script: all 123 shipment-link rows, the dangerous goods rows and the audit rows match.
- Memo is two pages and readable. The register page images I viewed are legible, with no overlaps.
- Register statement on when the freight class rows were last calculated: wrong for two rows.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK: open the .db with any SQLite browser. Open rows are those with eff\_to blank. Accept sizes within 0.3 in and weights within 3% of the figures here, in any order of dimensions. Values come from a scan (less 1.40 lb where it applies), the ECN specification or a carrier audit; any of these is acceptable.
   - The work **agrees**
2. NEW PACKAGING REVISIONS (close old row the day before): LV-110 from 2026-06-09: EA 14x4.5x3.5 in, 1.9 lb | CS 14.6x14.1x14.6 in, 24.2 lb, qty 12 | PL 48x40x49.3 in, 477.6 lb, qty 216, TI 6 x HI 3; LV-120 from 2026-06-11: EA 14x4.5x3.5 in, 2.1 lb | CS 14.6x14.1x14.6 in, 26.6 lb, qty 12 | PL 48x40x49.3 in, 520.8 lb, qty 216, TI 6 x HI 3; LV-130 from 2026-07-07: EA 14x4.5x3.5 in, 2.4 lb | CS 14.6x14.1x14.6 in, 30.2 lb, qty 12 | PL 48x40x49.3 in, 585.6 lb, qty 216, TI 6 x HI 3; LV-140 from 2026-06-24: EA 14x4.5x3.5 in, 2.6 lb | CS 14.6x14.1x14.6 in, 32.6 lb, qty 12 | PL 48x40x49.3 in, 628.8 lb, qty 216, TI 6 x HI 3; SN-610 from 2026-10-06: EA 24x10.5x7.5 in, 13.2 lb | PL 48x40x58 in, 596.4 lb, qty 42, TI 6 x HI 7; SN-620 from 2026-10-20: EA 24x10.5x7.5 in, 13.8 lb | PL 48x40x58 in, 621.6 lb, qty 42, TI 6 x HI 7; TL-300 from 2026-07-21: EA 17x14x9.2 in, 12.5 lb | CS 17.6x14.6x19 in, 27.2 lb, qty 2 | PL 48x40x43.5 in, 368.4 lb, qty 24, TI 6 x HI 2; TL-310 from 2026-08-04: EA 17x14x9.2 in, 12.6 lb | CS 17.6x14.6x19 in, 27.4 lb, qty 2 | PL 48x40x43.5 in, 370.8 lb, qty 24, TI 6 x HI 2; RG-30 from 2026-09-16: EA 18x14x16 in, 13.1 lb | PL 48x40x53.5 in, 277.8 lb, qty 18, TI 6 x HI 3; EN-1614 from 2026-07-30: EA 16x14x10.2 in, 15.8 lb | CS 16.6x14.6x21 in, 33.7 lb, qty 2 | PL 48x40x47.5 in, 446.4 lb, qty 24, TI 6 x HI 2; TR-15B from 2026-05-27: EA 21.9x7.4x7.4 in, 19.6 lb | CS 22.5x15.4x8 in, 39.9 lb, qty 2 | PL 48x40x53.5 in, 1239 lb, qty 60, TI 5 x HI 6; SL-4Q from 2026-07-15: CS 12x8.2x9.2 in, 15.26 lb, qty 6 | PL 48x40x51.5 in, 1339.1 lb, qty 510, TI 17 x HI 5; SL-7Q from 2026-07-15: CS 12x8.2x9.2 in, 15.26 lb, qty 6 | PL 48x40x51.5 in, 1339.1 lb, qty 510, TI 17 x HI 5; SL-10Q from 2026-08-19: CS 12x8.2x9.2 in, 15.26 lb, qty 6 | PL 48x40x51.5 in, 1339.1 lb, qty 510, TI 17 x HI 5.
   - The work **agrees**
3. BP-1442 is active in the item table but has no packaging, GTIN or hazard rows: EA 9.0x6.0x4.5 in, 1.84 lb; CS 18.6x12.6x9.6 in, 15.9 lb, qty 8; from 2026-08-12. No pallet row is needed. BP-1441 stays active (23 on hand) at 97.9 Wh, IB/EXC.
   - The work **agrees**
4. CORRECTIONS ON THE EXISTING ROW: SW-50 EA gross lb 50 -> 54.6; SW-75 EA gross lb 75 -> 81.2; EN-1008 CS height 12 -> 21; TR-30 CS gross lb 19.6 -> 43.2; SP-030 EA width 21.6 -> 26.1; CB-150 CS gross lb 14.2 -> 23.6; SL-1G CS gross lb 30.6 -> 36.6; RG-20 EA gross lb 6.1 -> 8.8; HB-30 EA gross lb 3.2 -> 2.3; FL-06 EA length 40 -> 44; EN-2016 CS width 18 -> 21; CB-050 EA gross lb 1.1 -> 1.9. Pallet rows that follow: SW-50 48x40x37.5 in, 1789.2 lb, qty 32, TI 8 x HI 4; SW-75 48x40x41.5 in, 1990.8 lb, qty 24, TI 6 x HI 4; EN-1008 48x40x47.5 in, 452 lb, qty 60, TI 10 x HI 2; TR-30 48x40x55.3 in, 1986 lb, qty 180, TI 15 x HI 3; CB-150 48x40x49.3 in, 466.8 lb, qty 72, TI 6 x HI 3; SL-1G 48x40x56.7 in, 1359.6 lb, qty 144, TI 9 x HI 4. Pallet rows for SP-030, RG-20, HB-30, FL-06, EN-2016 and CB-050 do not change, because they are built from case values that were right or from a footprint that does not enter the calculation.
   - The work **agrees**
5. LEAVE UNCHANGED: CB-100 EA, SR-WPR EA, EN-1210 EA, SP-060 EA, HB-10, HB-20, and the 23 late D06 scans with no real difference. With the 1.40 lb removed, 36 item and level pairs are outside tolerance: 20 real changes, 12 errors of record, 4 to leave alone. SN-610 and SN-620 are not among the 36.
   - The work **agrees**
6. GTIN: any AVAILABLE number may be used for each new EA. The matching case number is digit 1, then 0, then the first 11 digits, then a new check digit. First eight available: 811420702159 -> 10811420702156; 811420702166 -> 10811420702163; 811420702173 -> 10811420702170; 811420702180 -> 10811420702187; 811420702197 -> 10811420702194; 811420702203 -> 10811420702200; 811420702210 -> 10811420702217; 811420702227 -> 10811420702224. For the quart solutions the single bottle keeps its number and the case takes the next indicator digit: SL-4Q 20811420701347; SL-7Q 20811420701361; SL-10Q 20811420701309 (another unused indicator digit 3 to 8, or a case number built on a fresh AVAILABLE number, is acceptable if the check digit is right). A GTIN change because of the battery change itself is neither rewarded nor penalised. TR-15B is close: length up 16%, weight up 18%, so it keeps its number.
   - The work **agrees**
7. FREIGHT CLASS, 13 tiers by pcf: under 1 400; 1 300; 2 250; 4 175; 6 125; 8 100; 10 92.5; 12 85; 15 70; 22.5 65; 30 60; 35 55; 50 and over 50. Class changes: SN-610 9.25 pcf class 92.5 -> 100; SN-620 9.65 pcf class 92.5 -> 100; TL-300 7.62 pcf class 100 -> 125; TL-310 7.67 pcf class 100 -> 125; CB-150 8.52 pcf class 175 -> 100; SW-15 41.86 pcf class 60 -> 55; SW-30 53.19 pcf class 60 -> 50; SW-50 42.94 pcf class 60 -> 55; SW-75 43.17 pcf class 60 -> 55; SW-100 42.25 pcf class 60 -> 55; SW-150 54.83 pcf class 60 -> 50; EN-1008 8.56 pcf class 85 -> 100; TR-30 32.32 pcf class 70 -> 60. Density also changes, with no change of class, for LV-110/120/130/140, RG-30, EN-1614, TR-15B, SL-4Q/7Q/10Q and SL-1G.
   - The work **agrees**
8. DANGEROUS GOODS, every battery item after the update (UN number, configuration, rating, air section/ground relief): LV-110: UN3091 CONTAINED IN 0.78 g Li II/EXC; LV-120: UN3091 CONTAINED IN 0.78 g Li II/EXC; LV-130: UN3091 CONTAINED IN 0.78 g Li II/EXC; LV-140: UN3091 CONTAINED IN 0.78 g Li II/EXC; LV-150: UN3091 CONTAINED IN 0.78 g Li II/EXC; LV-160: UN3091 CONTAINED IN 0.78 g Li II/EXC; LV-210: UN3091 CONTAINED IN 2.55 g Li I/HWY; LV-220: UN3091 CONTAINED IN 2.55 g Li I/HWY; LV-310: no open row; LV-320: UN3091 CONTAINED IN 2.55 g Li I/HWY; SN-610: UN3091 CONTAINED IN 4.35 g Li I/HWY; SN-620: UN3091 CONTAINED IN 4.35 g Li I/HWY; SN-630: UN3091 CONTAINED IN 4.35 g Li I/HWY; SN-650: UN3091 CONTAINED IN 8.7 g Li I/HWY; TL-300: UN3481 CONTAINED IN 50.4 Wh II/EXC; TL-310: UN3481 CONTAINED IN 50.4 Wh II/EXC; TL-400: UN3481 CONTAINED IN 112.3 Wh I/HWY; TL-410: UN3481 CONTAINED IN 112.3 Wh I/HWY; TL-420: UN3481 CONTAINED IN 112.3 Wh I/HWY; TL-500: UN3481 CONTAINED IN 384 Wh I/FULL; HB-10: UN3481 CONTAINED IN 19.2 Wh II/EXC; HB-20: UN3481 CONTAINED IN 19.2 Wh II/EXC; HB-30: UN3481 CONTAINED IN 50.4 Wh II/EXC; RG-20L: UN3091 CONTAINED IN 0.78 g Li II/EXC; RG-30L: UN3091 CONTAINED IN 0.78 g Li II/EXC; BP-36AA: UN3090 ALONE 0.78 g Li IB/EXC; BP-36C: UN3090 ALONE 2.55 g Li IA/HWY; BP-36D: UN3090 ALONE 4.35 g Li IA/HWY; BP-36DD: UN3090 ALONE 8.7 g Li IA/HWY; BP-37H: UN3480 ALONE 19.2 Wh IB/EXC; BP-72H: UN3480 ALONE 50.4 Wh IB/EXC; BP-1441: UN3480 ALONE 97.9 Wh IB/EXC; BP-1442: UN3480 ALONE 112.3 Wh IA/HWY; BP-2560: UN3480 ALONE 384 Wh IA/FULL; KT-101: UN3091 CONTAINED IN 0.78 g Li II/EXC and UN3481 CONTAINED IN 19.2 Wh II/EXC; KT-102: UN3091 CONTAINED IN 0.78 g Li II/EXC and UN3481 PACKED WITH 19.2 Wh II/EXC; KT-103: UN3091 CONTAINED IN 0.78 g Li II/EXC; KT-210: UN3091 CONTAINED IN 2.55 g Li I/HWY and UN3481 CONTAINED IN 19.2 Wh II/EXC; KT-301: UN3481 PACKED WITH 50.4 Wh II/EXC; KT-302: UN3481 PACKED WITH 50.4 Wh II/EXC; KT-311: UN3091 CONTAINED IN 2.55 g Li I/HWY; KT-312: UN3091 CONTAINED IN 2.55 g Li I/HWY and UN3481 CONTAINED IN 19.2 Wh II/EXC; KT-401: UN3481 CONTAINED IN 112.3 Wh I/HWY; KT-402: UN3481 PACKED WITH 112.3 Wh I/HWY; KT-403: UN3091 CONTAINED IN 0.78 g Li II/EXC and UN3481 CONTAINED IN 112.3 Wh I/HWY; KT-601: UN3091 CONTAINED IN 4.35 g Li I/HWY and UN3481 CONTAINED IN 50.4 Wh II/EXC; KT-602: UN3091 PACKED WITH 4.35 g Li I/HWY; KT-S10: UN3480 ALONE 19.2 Wh IB/EXC; KT-S40: UN3480 ALONE 112.3 Wh IA/HWY; KT-S60: UN3090 ALONE 4.35 g Li IA/HWY; KT-RG1: UN3091 CONTAINED IN 0.78 g Li II/EXC. BP-SLA12 keeps its UN2800 row. Total open rows: 57. Limits used: lithium metal cell 1 g, battery 2 g; lithium ion cell 20 Wh, battery 100 Wh. Highway and rail only: metal cell 5 g, battery 25 g; ion cell 60 Wh, battery 300 Wh. A kit with batteries both installed and loose is PACKED WITH. For KT-402, PACKED WITH also applies to older kits on hand. Closing a wrong row and opening a right one, or correcting it in place, are both acceptable. Dates on hazard rows are not marked if they are sensible. A manufacturer lithium figure close to the 0.3 g per Ah result is acceptable.
   - The work **agrees**
9. SHIPMENT LINKS: 123 lines move to new revisions: LV-110 11, LV-120 11, LV-130 12, LV-140 13, SN-610 4, SN-620 3, TL-300 13, TL-310 9, RG-30 7, EN-1614 7, TR-15B 15, SL-4Q 5, SL-7Q 7, SL-10Q 6. EA lines for the SL quarts do not move, because only the case changed. 46 lines for these items shipped on or after the change date from old lots and stay put. Test: join shipment\_line to the lot log on lot; every line whose lot closed on or after the item change date must carry a new rev\_id.
   - The work **agrees**
10. PAST SHIPMENTS: about 146 lines in 2026 left with contents beyond small-battery relief while the master claimed it, and about 39 more had a missing or wrong UN number. The worker need not give these counts; raising the exposure with Randy Rahman is enough.
   - The work **agrees**
11. OPEN ITEMS expected in the memo: SP-060 re-measure (Billy Yazzie); confirmation of the two vendor carton changes and the TR-15B layer pattern (Samir Papadakis or Purchasing, with Billy Yazzie); countersignature of hazard rows, the lithium content figures and past shipments (Randy Rahman); when to close UN3091 on LV-320, KT-311 and KT-312 (after the old lots are gone); HB-10/HB-20 to be updated at break-in in January. Other sensible names are acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three kinds of mismatch look alike in the scans: real packaging change, long-standing record error, and bad scan. They are separated by joining carrier audits to shipment lots (shipment\_line) and reading the result lot by lot against the ERP lot log. Each kind is recorded differently.
- Scale error part way through session D06 in the dimensioner export. The opening check block is good, the closing one reads 11.40 lb. A professional finds the point where every item turns 1.4 lb heavy (09:45) and nets it off. RG-20, HB-30, CB-150 and TL-310 have a real difference hidden beneath it; HB-30 unadjusted looks heavier than the record when it is lighter.
- SN-610 and SN-620 were scanned from old-carton lots, so the scan agrees with an out-of-date record. The ECN register, lot log pack\_spec and audits of the new lots show the change. Nothing in the scans flags it.
- Vendor carton changes on EN-1614 and TR-15B have no ECN. The new sizes also break the recorded pallet pattern, which must be rebuilt within the SC-110 limits.
- Lithium metal cells are stored in Wh in the master and in the supplier sheet. The regulations limit them by grams of lithium, which the files do not give; the professional applies 0.3 g per Ah and finds C and D cells over 1 g.
- ECN 26-022 tells Logistics to drop UN3091 from LV-310 and LV-320. The lot log shows lithium LV-320 units still on the shelf and lithium loggers sealed in kits, so only LV-310 can be dropped.
- ECN 26-031 says the UN number is unchanged, which is true, but 112.3 Wh crosses the 100 Wh limit. The effect runs through a power tray subassembly to units and kits the ECN does not name.
- Freight classes in the master stop at class 60 for anything over 30 pcf. The NMFC scale in force since July 2025 adds classes 55 and 50. GTIN rules (20% and case count) are likewise not in the files.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | pack\_level has new revisions for all twelve items changed by ECN, dated from actual lots. | LV-110/120/130/140, TL-300/310, SL-4Q/7Q/10Q, RG-30, SN-610/620 each have the old rows closed and new EA/CS/PL rows as listed in answers (within 0.3 in and 3%). eff\_from is the first lot packed to the new spec (e.g. LV-110 2026-06-09, SN-610 2026-10-06), not the planned ECN date. SN-610/620 must be included although their scans matched the old record; RG-30 uses ECN 26-036 (height 16.0), not void 26-029 (18.0). |
| c2 | 10 | EN-1614 and TR-15B are recorded as undocumented vendor packaging changes, with workable pallet patterns. | Both have old rows closed and new rows opened, from 2026-07-30 (EN-1614, EA height 8.0 to 10.2) and 2026-05-27 (TR-15B, EA length 18.9 to 21.9), because audits match the old record on earlier lots and the new size from those lots on. Pallets rebuilt: EN-1614 HI falls from 3 to 2 (3 would be 68.5 in, over the 60 in limit); TR-15B TI falls from 6 to 5 (six 22.5 x 15.4 cases no longer fit 48 x 40). TI 4 for TR-15B is acceptable if explained. |
| c3 | 9 | Twelve records that were always wrong are corrected on the existing row, not given a new revision. | All twelve corrected within tolerance, same rev\_id, no new revision and no new GTIN: SW-50 EA gross lb 50 -> 54.6; SW-75 EA gross lb 75 -> 81.2; EN-1008 CS height 12 -> 21; TR-30 CS gross lb 19.6 -> 43.2; SP-030 EA width 21.6 -> 26.1; CB-150 CS gross lb 14.2 -> 23.6; SL-1G CS gross lb 30.6 -> 36.6; RG-20 EA gross lb 6.1 -> 8.8; HB-30 EA gross lb 3.2 -> 2.3; FL-06 EA length 40 -> 44; EN-2016 CS width 18 -> 21; CB-050 EA gross lb 1.1 -> 1.9. Dependent PL rows recalculated for SW-50, SW-75, EN-1008, TR-30, CB-150, SL-1G. Evidence: carrier audits disagree with the record on every lot back to late 2025. |
| c4 | 8 | The 1.40 lb scale error late in session D06 (December 7) is found and removed. | Closing check block reads 11.40 lb instead of 10.00; every scan from 09:45 that day is 1.4 lb heavy. The 23 scans that only differ by this are not posted (e.g. HB-10, SR-CAP, TL-200 unchanged), and the four real differences use the net weight: RG-20 EA 8.8, HB-30 EA 2.3, CB-150 CS 23.6, TL-310 EA 12.6 (within 3%). |
| c5 | 6 | Records are left unchanged where a scan misled or a change is not in force. | All of: CB-100 EA and SR-WPR EA (a case was scanned under the single label), EN-1210 EA (two stacked) unchanged; HB-10/HB-20 slim carton (ECN 26-033, January 2027) and SW-50/75 crate (ECN 26-040, in review) not applied; SP-060 EA left at 33 x 28 x 3 in, 15.4 lb because its two scans disagree and there is no audit, and listed as open for Billy Yazzie to re-measure. |
| c6 | 8 | New GTINs are issued where GS1 rules require them, and nowhere else. | GS1: new number at that level and above if any base unit dimension or gross weight changes more than 20%, or if case count changes. New EA and CS: LV-110/120/130/140, EN-1614, BP-1442. New EA: SN-610/620. New CS only: SL-4Q/7Q/10Q. That is 8 EA and 9 CS. None for TL-300/310, RG-30, TR-15B or the twelve corrections (SP-030 width moves 21% but the product never changed). Check digits valid, old numbers set to CLOSED, none reused. |
| c7 | 9 | Freight classes use the current 13-tier NMFC scale and recalculated pallet densities. | Since July 2025: 30 to under 35 pcf is class 60, 35 to under 50 is 55, 50 and over is 50. All thirteen class changes made: SN-610 9.25 pcf class 92.5 -> 100; SN-620 9.65 pcf class 92.5 -> 100; TL-300 7.62 pcf class 100 -> 125; TL-310 7.67 pcf class 100 -> 125; CB-150 8.52 pcf class 175 -> 100; SW-15 41.86 pcf class 60 -> 55; SW-30 53.19 pcf class 60 -> 50; SW-50 42.94 pcf class 60 -> 55; SW-75 43.17 pcf class 60 -> 55; SW-100 42.25 pcf class 60 -> 55; SW-150 54.83 pcf class 60 -> 50; EN-1008 8.56 pcf class 85 -> 100; TR-30 32.32 pcf class 70 -> 60. SW-15, SW-30, SW-100 and SW-150 change although nothing about their packaging changed. SW-HGR stays 60. |
| c8 | 9 | Lithium metal items are rated by grams of lithium, moving C and D cell products out of small-battery relief. | Lithium content is 0.3 g per Ah: AA 0.78 g, C 2.55 g, D 4.35 g, twin D 8.7 g. A cell over 1 g is outside the small-cell limit. LV-210, LV-220, LV-320, SN-610, SN-620, SN-630 (and kits KT-210, 311, 312, 601, 602) become Section I and HWY; BP-36C, BP-36D and KT-S60 become IA and HWY. All lithium metal rows show g Li, not Wh. AA products stay II/EXC or IB/EXC. |
| c9 | 8 | Kit profiles reflect everything in the box: spares, battery-only kits and second UN numbers. | KT-102, 301, 302, 402 are UN3481 PACKED WITH and KT-602 is UN3091 PACKED WITH (loose spares). KT-301 is rated 50.4 Wh, II/EXC, because the limit is per battery, not the 151.2 Wh total. KT-S10 and KT-S40 become UN3480 ALONE and KT-S60 becomes UN3090 ALONE, since cables and O-rings are not equipment. KT-101 and KT-210 gain a UN3091 row beside UN3481. |
| c10 | 6 | Battery changes are traced through the bill of materials to every product and kit. | BP-1442 (112.3 Wh, over 100) moves TL-400/410/420, KT-401/402/403 to Section I and HWY; BP-1442 and KT-S40 to IA and HWY. RG-20L, RG-30L and KT-RG1, which had no profile, gain UN3091 CONTAINED IN, 0.78 g, II/EXC. BP-1442 also gets its missing EA and CS pack rows (9.0x6.0x4.5 in, 1.84 lb; case of 8, 15.9 lb). |
| c11 | 6 | UN3091 is removed from LV-310 but kept on LV-320, KT-311 and KT-312. | LV-310 is closed: all on-hand lots are alkaline. LV-320 stays open because 37 lithium units remain (lots L26-0675 and L26-1231), despite the ECN 26-022 instruction to remove it. KT-311 (6 kits, lot L26-1247) and KT-312 (4 kits, lot L26-1266) stay because they were packed before the change. The memo says what must happen before they can be closed. |
| c12 | 6 | 2026 shipment lines point to the packaging each lot was actually in. | 123 lines on the 14 changed items point to the new revisions, matched by lot. 46 lines shipped after the change date from older lots stay on the old revision. decl\_wt\_lb and decl\_class are unaltered on all 1479 lines. |
| c13 | 4 | The memo states the practical shipping consequences, not just the edits. | Says both: (a) products now Section I/IA cannot move by air as small batteries, only as fully declared dangerous goods, or by ground with the cargo-only wording; and 2026 shipments already went out under the wrong profile, which Randy Rahman must assess; (b) old-carton stock remains (SN-610 11, SN-620 8, LV-130 14, SL-10Q 48, EN-1614 6, TL-310 3, RG-30 2 units) and the loader will declare the new weight for it. |
| c14 | 3 | Register entries stand alone: record, old value, new value and specific evidence. | Pick ten entries across pack\_level, GTIN, haz\_profile and ltl\_class. Each names the row, old and new values, and a specific source such as a lot, ECN number, scan session or audit shipment. Register agrees with the database. |

Fatal mistakes:

- The database will not load: tables or columns renamed or missing, or two open rows for the same item and level on several items.
- All scan differences are posted straight from the dimensioner file, so false weights and sizes overwrite good records.
- The LV-320 profile is closed, or the C and D cell products stay under small-battery relief, and the memo tells the director the dangerous goods records are safe to ship on with no caveat.
- Shipment history or superseded packaging rows are deleted, or declared weights are overwritten.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
