# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OD-07\_posting\_stock\_movement.docx

[Open the file](inputs/OD-07_posting_stock_movement.docx) · Word document, 38 KB

#### OD-07 Posting stock movement

Arden Creek Tile & Stone. For order desks at branches that keep the stock record in the workbook. Revision 4, February 2026. Owner: Alice Perry, Inventory Control.

##### The record

- On hand is everything in the building, including stock on hold. Available is on hand less committed less hold.

- Order entry writes Committed when the order is taken. Posting a shipment relieves it.

- Keep one line per item and lot. A lot is shade and caliber (S14-C9), or the crate number for stone. Never combine lots. A new lot gets its own line with the bin from the receiving paper.

- Post in stock UOM. Warehouse paper is in cartons, pieces, bundles and pallets. The Item Master tab has the conversions.

- Add each movement to the bottom of the Movement Log, then bring the Stock Record balances and Last mvmt date up to date. Leave a line on the record when it goes to zero.

##### Codes

| Code | Use                                   | On hand  | Committed | Hold          |
|------|---------------------------------------|----------|-----------|---------------|
| SO   | Shipped or picked up against an order | −        | −         |               |
| CS   | Counter sale, never committed         | −        |           |               |
| RC   | Vendor receipt                        | \+       |           | \+ if damaged |
| TO   | Transfer out to a branch              | −        |           |               |
| TI   | Transfer in from a branch             | \+       |           |               |
| RT   | Customer return                       | \+       |           | \+ if disp. B |
| BK   | Broken in the warehouse               | −        |           |               |
| SM   | Sample                                | −        |           |               |
| HD   | Hold stock dumped                     | −        |           | −             |
| HR   | Hold stock released to sell           |          |           | −             |
| CC   | Count difference                      | \+ or −  |           |               |
| LC   | Lot correction, always a pair         | \+ and − |           |               |

##### Shipments

- Post what shipped, from the Shipped column, on the stamped date. A ticket that has not left by Friday close waits for next week. Voided tickets are not posted.

- Backorder: relieve only what shipped. The balance stays committed and is relieved when the fill ticket ships.

- Balance cancelled: relieve the full line.

- Customer took more than ordered: take the full quantity off on hand, and relieve only what was ordered.

- Pulled from another lot: take on hand from the lot that shipped, and relieve the lot on the ticket. Use two log lines.

##### Receipts and transfers

- Post what was received, not what the packing list says. Damaged stock we keep goes in on hand and on hold. Stock refused at the dock is never posted.

- Transfers out post on the ship date at the shipped quantity. Transfers in post on the received date at the received quantity. The sending branch settles any shortage.

##### Returns

- A goes back to its own lot. B goes in on hand and on hold. C is scrapped and never goes back on the record, so there is no stock posting.

##### Counts

- Post the week first, then compare the count with the book. The Friday count is taken after the last movement of the week.

- Two lots of one item off by the same amount in opposite directions is a lot mix-up. Post it as LC, whatever the value.

- Any other difference of \$150 or less at standard cost: post as CC.

- Over \$150: do not post. Leave the book balance alone and enter the line on the Recount tab. Inventory Control decides after the recount. If they approve it, post it as CC on the approval date and close the line.

## SAC\_stock\_record\_2026-09-11.xlsx

[Open the file](inputs/SAC_stock_record_2026-09-11.xlsx) · Excel workbook, 28 KB

**Sheet: Stock Record**

| Arden Creek Tile &amp; Stone   110 Sacramento   Core stock record |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| On hand and Hold at close Fri 9/11/2026. Committed as written by order entry through Fri 9/18/2026, shipments of 9/14 to 9/18 not yet relieved. |   |   |   |   |   |   |   |   |   |   |   |
| Total on-hand value at standard cost |   |   |   |   |   |   |   |   |   | 139412 |   |
| Item | Description | Lot | Bin | Stock UOM | On hand | Committed | Hold | Available | Std cost | On-hand value | Last mvmt |
| HAL-1224-BON | Halden porc 12x24 matte, Bone | S21-C9 | A-01 | SF | 3392 | 1312 | 0 | 2080 | 2.35 | 7971.2 | 2026-09-11 |
| HAL-1224-BON | Halden porc 12x24 matte, Bone | S22-C9 | A-02 | SF | 1542 | 400 | 0 | 1142 | 2.35 | 3623.7 | 2026-09-11 |
| HAL-1224-ASH | Halden porc 12x24 matte, Ash | S14-C9 | A-03 | SF | 928 | 896 | 0 | 32 | 2.35 | 2180.8 | 2026-09-09 |
| HAL-1224-ASH | Halden porc 12x24 matte, Ash | S15-C9 | A-04 | SF | 2106 | 480 | 64 | 1562 | 2.35 | 4949.1 | 2026-09-03 |
| HAL-1224-GRA | Halden porc 12x24 matte, Graphite | S08-C9 | A-05 | SF | 2784 | 1568 | 0 | 1216 | 2.35 | 6542.4 | 2026-09-10 |
| HAL-2424-BON | Halden porc 24x24 matte, Bone | S21-C0 | A-07 | SF | 1056 | 504 | 0 | 552 | 2.48 | 2618.88 | 2026-09-09 |
| HAL-2424-ASH | Halden porc 24x24 matte, Ash | S14-C0 | A-08 | SF | 1688 | 876 | 0 | 812 | 2.48 | 4186.24 | 2026-09-10 |
| HAL-2448-ASH | Halden porc 24x48 matte rect, Ash | S14-C1 | A-10 | SF | 1216 | 704 | 32 | 480 | 3.1 | 3769.6 | 2026-09-11 |
| HAL-2448-GRA | Halden porc 24x48 matte rect, Graphite | S08-C1 | A-11 | SF | 1032 | 192 | 0 | 840 | 3.1 | 3199.2 | 2026-09-10 |
| HAL-MOS2-BON | Halden 2x2 mosaic 12x12 sht, Bone | S21 | B-01 | SF | 424 | 120 | 0 | 304 | 7.4 | 3137.6 | 2026-09-10 |
| HAL-MOS2-ASH | Halden 2x2 mosaic 12x12 sht, Ash | S14 | B-02 | SF | 370 | 80 | 0 | 290 | 7.4 | 2738 | 2026-09-09 |
| COR-0636-OAK | Corrigan wood-look 6x36, Oak | T03-C5 | A-13 | SF | 2538 | 1377 | 0 | 1161 | 2.2 | 5583.6 | 2026-09-09 |
| COR-0636-OAK | Corrigan wood-look 6x36, Oak | T04-C5 | A-14 | SF | 829.5 | 0 | 0 | 829.5 | 2.2 | 1824.9 | 2026-09-08 |
| COR-0636-WAL | Corrigan wood-look 6x36, Walnut | T11-C5 | A-15 | SF | 1309.5 | 756 | 0 | 553.5 | 2.2 | 2880.9 | 2026-09-10 |
| COR-0636-WAL | Corrigan wood-look 6x36, Walnut | T12-C5 | A-16 | SF | 1134 | 0 | 0 | 1134 | 2.2 | 2494.8 | 2026-09-09 |
| COR-0636-DRI | Corrigan wood-look 6x36, Driftwood | T07-C5 | A-17 | SF | 702 | 324 | 0 | 378 | 2.2 | 1544.4 | 2026-09-08 |
| COR-0936-OAK | Corrigan wood-look 9x36, Oak | T03-C6 | A-18 | SF | 1485 | 837 | 0 | 648 | 2.55 | 3786.75 | 2026-09-04 |
| COR-0936-WAL | Corrigan wood-look 9x36, Walnut | T11-C6 | A-19 | SF | 0 | 0 | 0 | 0 | 2.55 | 0 | 2026-09-01 |
| COR-0936-WAL | Corrigan wood-look 9x36, Walnut | T12-C6 | A-20 | SF | 990 | 405 | 0 | 585 | 2.55 | 2524.5 | 2026-09-10 |
| MER-1224-CAL | Merida porc 12x24 polished, Calacatta | P31-C9 | C-01 | SF | 1440 | 512 | 0 | 928 | 3.85 | 5544 | 2026-09-09 |
| MER-1224-STA | Merida porc 12x24 polished, Statuario | P17-C9 | C-02 | SF | 1100 | 160 | 0 | 940 | 3.85 | 4235 | 2026-08-25 |
| PAV-2424-SLT | Patio paver 24x24 2cm, Slate | G05 | Y-04 | SF | 944 | 512 | 0 | 432 | 4.2 | 3964.8 | 2026-09-10 |
| SUB-0306-WHG | Subway 3x6 gloss, White | W60 | B-05 | SF | 3200 | 2250 | 0 | 950 | 1.45 | 4640 | 2026-09-08 |
| SUB-0306-WHG | Subway 3x6 gloss, White | W61 | B-06 | SF | 2050 | 0 | 0 | 2050 | 1.45 | 2972.5 | 2026-09-08 |
| SUB-0306-WHM | Subway 3x6 matte, White | W44 | B-07 | SF | 1424.38 | 440 | 0 | 984.375 | 1.45 | 2065.34 | 2026-09-10 |
| SUB-0306-GRY | Subway 3x6 gloss, Dove Gray | W19 | B-08 | SF | 770 | 0 | 0 | 770 | 1.55 | 1193.5 | 2026-09-03 |
| SUB-BN36-WHG | Subway 3x6 bullnose gloss, White | W60 | B-09 | EA | 578 | 300 | 0 | 278 | 0.62 | 358.36 | 2026-08-20 |
| WAL-0312-WHT | Tessera wall 3x12, White | V02 | B-11 | SF | 1045 | 352 | 0 | 693 | 2.9 | 3030.5 | 2026-09-11 |
| WAL-0312-SAG | Tessera wall 3x12, Sage | V09 | B-12 | SF | 531 | 154 | 0 | 377 | 3.4 | 1805.4 | 2026-09-04 |
| WAL-0312-NVY | Tessera wall 3x12, Navy | V13 | B-13 | SF | 429 | 143 | 0 | 286 | 3.4 | 1458.6 | 2026-09-10 |
| PEN-1212-WHT | Penny round mosaic 12x12 sht, White | W60 | B-15 | SF | 540 | 110 | 0 | 430 | 5.1 | 2754 | 2026-09-09 |
| HEX-1212-BLK | Hex 2in mosaic 12x12 sht, Black | K07 | B-16 | SF | 296 | 0 | 0 | 296 | 5.6 | 1657.6 | 2026-09-11 |
| HEX-1212-WHT | Hex 2in mosaic 12x12 sht, White | W60 | B-17 | SF | 460 | 120 | 0 | 340 | 5.6 | 2576 | 2026-09-04 |
| TRV-1818-HNF | Travertine 18x18 honed &amp; filled, Ivory | CR2208 | C-05 | SF | 594 | 342 | 0 | 252 | 4.75 | 2821.5 | 2026-08-27 |
| TRV-1818-HNF | Travertine 18x18 honed &amp; filled, Ivory | CR2231 | C-06 | SF | 279 | 0 | 27 | 252 | 4.75 | 1325.25 | 2026-09-09 |
| CAR-1212-HON | Carrara marble 12x12 honed | CR2187 | C-08 | SF | 440 | 210 | 0 | 230 | 8.9 | 3916 | 2026-09-11 |
| CAR-0306-HON | Carrara marble 3x6 honed | CR2190 | C-09 | SF | 290 | 45 | 0 | 245 | 9.6 | 2784 | 2026-08-27 |
| THN-LFT-WHT | Thinset large-format mod 50 lb, White | - | D-01 | BAG | 189 | 112 | 0 | 77 | 17.8 | 3364.2 | 2026-09-11 |
| THN-LFT-GRY | Thinset large-format mod 50 lb, Gray | - | D-02 | BAG | 64 | 178 | 0 | -114 | 16.9 | 1081.6 | 2026-09-08 |
| THN-UNM-GRY | Thinset unmodified 50 lb, Gray | - | D-03 | BAG | 129 | 10 | 0 | 119 | 12.4 | 1599.6 | 2026-09-11 |
| GRS-25-BON | Grout sanded 25 lb, Bone | - | D-05 | BAG | 63 | 25 | 0 | 38 | 15.25 | 960.75 | 2026-09-03 |
| GRS-25-CHR | Grout sanded 25 lb, Charcoal | - | D-06 | BAG | 71 | 30 | 0 | 41 | 15.25 | 1082.75 | 2026-08-20 |
| GRS-25-BRW | Grout sanded 25 lb, Bright White | - | D-07 | BAG | 22 | 22 | 0 | 0 | 15.25 | 335.5 | 2026-09-11 |
| GRU-10-WHT | Grout unsanded 10 lb, White | - | D-08 | BAG | 46 | 9 | 0 | 37 | 9.75 | 448.5 | 2026-09-09 |
| SEA-10-BON | Sealant color-match 10.5 oz, Bone | - | D-10 | EA | 74 | 24 | 0 | 50 | 6.85 | 506.9 | 2026-09-09 |
| SEA-10-CHR | Sealant color-match 10.5 oz, Charcoal | - | D-11 | EA | 58 | 24 | 0 | 34 | 6.85 | 397.3 | 2026-09-11 |
| BBD-35-12 | Backer board 3x5 x 1/2 | - | D-14 | SHT | 134 | 95 | 0 | 39 | 10.9 | 1460.6 | 2026-09-11 |
| UNC-RL323 | Uncoupling membrane 323 SF roll | - | D-16 | RL | 17 | 10 | 0 | 7 | 372 | 6324 | 2026-09-08 |
| WPM-5G | Waterproofing membrane 5 gal | - | D-17 | PL | 26 | 6 | 0 | 20 | 118 | 3068 | 2026-09-10 |
| EDG-38-SAT | Edge profile 3/8 x 8 ft, satin alum | - | E-01 | EA | 143 | 50 | 0 | 93 | 11.4 | 1630.2 | 2026-09-08 |
| EDG-12-SAT | Edge profile 1/2 x 8 ft, satin alum | - | E-02 | EA | 61 | 20 | 0 | 41 | 12.6 | 768.6 | 2026-09-11 |
| LVL-116-100 | Leveling clips 1/16, 100 ct bag | - | E-05 | BAG | 64 | 18 | 0 | 46 | 13.5 | 864 | 2026-09-11 |
| SLR-QT | Penetrating sealer, quart | - | E-08 | EA | 41 | 6 | 0 | 35 | 21 | 861 | 2026-09-11 |

**Sheet: Movement Log**

| Movement log, September 2026. Enter + or - in stock UOM. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Code | Doc no. | Item | Lot | Doc qty | Stock UOM | On hand +/- | Committed +/- | Hold +/- | Note | By |
| 2026-09-01 | RC | RR 1181 | COR-0636-OAK | T03-C5 | 144 CTN | SF | 1944 |   |   |   | NF |
| 2026-09-01 | RC | RR 1181 | COR-0936-WAL | T12-C6 | 96 CTN | SF | 1296 |   |   |   | NF |
| 2026-09-01 | SO | 71798 | HEX-1212-BLK | K07 | 13 CTN | SF | -130 | -130 |   |   | NF |
| 2026-09-01 | SO | 71798 | WPM-5G | - | 3 PL | PL | -3 | -3 |   |   | NF |
| 2026-09-01 | SO | 71798 | HAL-2424-BON | S21-C0 | 4 CTN | SF | -48 | -48 |   |   | NF |
| 2026-09-01 | SO | 71799 | THN-LFT-WHT | - | 18 BAG | BAG | -18 | -18 |   |   | NF |
| 2026-09-01 | SO | 71799 | WAL-0312-NVY | V13 | 30 CTN | SF | -330 | -330 |   |   | NF |
| 2026-09-01 | SO | 71800 | GRS-25-BRW | - | 15 BAG | BAG | -15 | -15 |   |   | NF |
| 2026-09-01 | SO | 71800 | HAL-1224-BON | S22-C9 | 35 CTN | SF | -560 | -560 |   |   | NF |
| 2026-09-01 | SO | 71800 | MER-1224-CAL | P31-C9 | 32 CTN | SF | -512 | -512 |   |   | NF |
| 2026-09-01 | SO | 71801 | COR-0936-WAL | T11-C6 | 31 CTN | SF | -418.5 | -418.5 |   |   | NF |
| 2026-09-01 | SO | 71801 | EDG-12-SAT | - | 20 EA | EA | -20 | -20 |   |   | NF |
| 2026-09-01 | SO | 71802 | HAL-2424-BON | S21-C0 | 7 CTN | SF | -84 | -84 |   |   | NF |
| 2026-09-01 | BK | WH log | PAV-2424-SLT | G05 | 3 PCS | SF | -12 |   |   | Dropped | NF |
| 2026-09-02 | RC | RR 1182 | THN-LFT-GRY | - | 1 PLT | BAG | 56 |   |   |   | NF |
| 2026-09-02 | RC | RR 1182 | THN-UNM-GRY | - | 1 PLT | BAG | 56 |   |   |   | NF |
| 2026-09-02 | SO | 71803 | HAL-2424-BON | S21-C0 | 18 CTN | SF | -216 | -216 |   |   | NF |
| 2026-09-02 | SO | 71803 | HAL-2448-GRA | S08-C1 | 33 CTN | SF | -528 | -528 |   |   | NF |
| 2026-09-02 | SO | 71803 | HAL-1224-BON | S21-C9 | 22 CTN | SF | -352 | -352 |   |   | NF |
| 2026-09-02 | SO | 71804 | WAL-0312-NVY | V13 | 31 CTN | SF | -341 | -341 |   |   | NF |
| 2026-09-02 | SO | 71804 | HAL-MOS2-BON | S21 | 5 CTN | SF | -50 | -50 |   |   | NF |
| 2026-09-02 | SO | 71804 | GRS-25-BRW | - | 13 BAG | BAG | -13 | -13 |   |   | NF |
| 2026-09-02 | SO | 71805 | BBD-35-12 | - | 24 SHT | SHT | -24 | -24 |   |   | NF |
| 2026-09-02 | SO | 71806 | COR-0636-DRI | T07-C5 | 46 CTN | SF | -621 | -621 |   |   | NF |
| 2026-09-02 | SO | 71806 | GRS-25-BRW | - | 16 BAG | BAG | -16 | -16 |   |   | NF |
| 2026-09-02 | CS | 71807 | SLR-QT | - | 2 EA | EA | -2 |   |   |   | NF |
| 2026-09-02 | TO | T110-2286 | HAL-1224-BON | S21-C9 | 30 CTN | SF | -480 |   |   | to 114 Roseville | NF |
| 2026-09-02 | TO | T110-2286 | GRU-10-WHT | - | 12 BAG | BAG | -12 |   |   | to 114 Roseville | NF |
| 2026-09-02 | HD | WH log | SUB-0306-GRY | W19 | 2 CTN | SF | -20 |   | -20 | Vendor credit CM-3291 | NF |
| 2026-09-02 | CC | Recount 8/28 | UNC-RL323 | - | 1 RL | RL | -1 |   |   | OK A. Perry | NF |
| 2026-09-03 | RC | RR 1183 | HAL-1224-ASH | S15-C9 | 120 CTN | SF | 1920 |   | 64 | 4 ctn crushed, to hold | NF |
| 2026-09-03 | RC | RR 1183 | HAL-2448-ASH | S14-C1 | 64 CTN | SF | 1024 |   | 32 | 2 ctn wet, to hold | NF |
| 2026-09-03 | SO | 71808 | GRS-25-BRW | - | 13 BAG | BAG | -13 | -13 |   |   | NF |
| 2026-09-03 | SO | 71808 | SUB-0306-WHM | W44 | 44 CTN | SF | -440 | -440 |   |   | NF |
| 2026-09-03 | SO | 71808 | HAL-2448-ASH | S14-C1 | 48 CTN | SF | -768 | -768 |   |   | NF |
| 2026-09-03 | SO | 71808 | MER-1224-CAL | P31-C9 | 10 CTN | SF | -160 | -160 |   |   | NF |
| 2026-09-03 | SO | 71809 | SEA-10-BON | - | 8 EA | EA | -8 | -8 |   |   | NF |
| 2026-09-03 | SO | 71809 | LVL-116-100 | - | 10 BAG | BAG | -10 | -10 |   |   | NF |
| 2026-09-03 | SO | 71810 | UNC-RL323 | - | 3 RL | RL | -3 | -3 |   |   | NF |
| 2026-09-03 | SO | 71810 | HAL-1224-BON | S22-C9 | 16 CTN | SF | -256 | -256 |   |   | NF |
| 2026-09-03 | SO | 71810 | GRU-10-WHT | - | 18 BAG | BAG | -18 | -18 |   |   | NF |
| 2026-09-03 | SO | 71811 | SUB-0306-GRY | W19 | 12 CTN | SF | -120 | -120 |   |   | NF |
| 2026-09-03 | SO | 71811 | HAL-1224-BON | S21-C9 | 18 CTN | SF | -288 | -288 |   |   | NF |
| 2026-09-03 | SO | 71811 | HAL-MOS2-ASH | S14 | 12 CTN | SF | -120 | -120 |   |   | NF |
| 2026-09-03 | SO | 71811 | COR-0936-WAL | T12-C6 | 17 CTN | SF | -229.5 | -229.5 |   |   | NF |
| 2026-09-03 | SO | 71812 | HAL-2424-BON | S21-C0 | 42 CTN | SF | -504 | -504 |   |   | NF |
| 2026-09-03 | SO | 71812 | GRS-25-BON | - | 12 BAG | BAG | -12 | -12 |   |   | NF |
| 2026-09-03 | SO | 71813 | SLR-QT | - | 6 EA | EA | -6 | -6 |   |   | NF |
| 2026-09-03 | SO | 71813 | SUB-0306-WHM | W44 | 42 CTN | SF | -420 | -420 |   |   | NF |
| 2026-09-03 | CS | 71814 | WAL-0312-SAG | V09 | 4 CTN | SF | -44 |   |   |   | NF |
| 2026-09-03 | CS | 71814 | COR-0636-OAK | T03-C5 | 3 CTN | SF | -40.5 |   |   |   | NF |
| 2026-09-03 | RT | R110-0546 | SUB-0306-WHM | W44 | 3 CTN | SF | 30 |   |   | A | NF |
| 2026-09-04 | TI | T107-1866 | WPM-5G | - | 8 PL | PL | 8 |   |   | from 107 Concord | NF |
| 2026-09-04 | SO | 71815 | SUB-0306-WHM | W44 | 39 CTN | SF | -390 | -390 |   |   | NF |
| 2026-09-04 | SO | 71815 | HAL-2424-ASH | S14-C0 | 43 CTN | SF | -516 | -516 |   |   | NF |
| 2026-09-04 | SO | 71816 | HEX-1212-WHT | W60 | 39 CTN | SF | -390 | -390 |   |   | NF |
| 2026-09-04 | SO | 71816 | EDG-12-SAT | - | 30 EA | EA | -30 | -30 |   |   | NF |
| 2026-09-04 | SO | 71816 | THN-UNM-GRY | - | 11 BAG | BAG | -11 | -11 |   |   | NF |

… (83 more rows in the original file)

**Sheet: Recount**

| Count differences over the posting limit, waiting on recount |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Count date | Item | Lot | Bin | Stock UOM | Book | Count | Difference | Difference \$ | Status | Closed |
| 2026-08-21 | COR-0636-OAK | T03-C5 | A-13 | SF | 1984.5 | 1863 | -121.5 | -267.3 | Recounted 8/26 TK. 9 ctn found in A-12. No adjustment. | 2026-08-26 |
| 2026-08-28 | UNC-RL323 | - | D-16 | RL | 19 | 18 | -1 | -372 | Recounted 9/1 TK. 1 roll short confirmed. Posted 9/2, OK A. Perry. | 2026-09-02 |
| 2026-09-04 | CAR-0306-HON | CR2190 | C-09 | SF | 410 | 445 | 35 | 336 | Recounted 9/9 TK. Count sheet misread, book right. No adjustment. | 2026-09-09 |
| 2026-09-11 | MER-1224-STA | P17-C9 | C-02 | SF | 1100 | 1036 | -64 | -246.4 | Open. TK to recount week of 9/14. |   |

**Sheet: Item Master**

| Item master, core stock. Standard costs set 1/1/2026. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Description | Stock UOM | Pack | Stock units per pack | Pcs per pack | Stock units per pc | Packs per pallet | Std cost per stock UOM |
| HAL-1224-BON | Halden porc 12x24 matte, Bone | SF | CTN | 16 | 8 | 2 | 40 | 2.35 |
| HAL-1224-ASH | Halden porc 12x24 matte, Ash | SF | CTN | 16 | 8 | 2 | 40 | 2.35 |
| HAL-1224-GRA | Halden porc 12x24 matte, Graphite | SF | CTN | 16 | 8 | 2 | 40 | 2.35 |
| HAL-2424-BON | Halden porc 24x24 matte, Bone | SF | CTN | 12 | 3 | 4 | 40 | 2.48 |
| HAL-2424-ASH | Halden porc 24x24 matte, Ash | SF | CTN | 12 | 3 | 4 | 40 | 2.48 |
| HAL-2448-ASH | Halden porc 24x48 matte rect, Ash | SF | CTN | 16 | 2 | 8 | 32 | 3.1 |
| HAL-2448-GRA | Halden porc 24x48 matte rect, Graphite | SF | CTN | 16 | 2 | 8 | 32 | 3.1 |
| HAL-MOS2-BON | Halden 2x2 mosaic 12x12 sht, Bone | SF | CTN | 10 | 10 | 1 | 60 | 7.4 |
| HAL-MOS2-ASH | Halden 2x2 mosaic 12x12 sht, Ash | SF | CTN | 10 | 10 | 1 | 60 | 7.4 |
| COR-0636-OAK | Corrigan wood-look 6x36, Oak | SF | CTN | 13.5 | 9 | 1.5 | 48 | 2.2 |
| COR-0636-WAL | Corrigan wood-look 6x36, Walnut | SF | CTN | 13.5 | 9 | 1.5 | 48 | 2.2 |
| COR-0636-DRI | Corrigan wood-look 6x36, Driftwood | SF | CTN | 13.5 | 9 | 1.5 | 48 | 2.2 |
| COR-0936-OAK | Corrigan wood-look 9x36, Oak | SF | CTN | 13.5 | 6 | 2.25 | 48 | 2.55 |
| COR-0936-WAL | Corrigan wood-look 9x36, Walnut | SF | CTN | 13.5 | 6 | 2.25 | 48 | 2.55 |
| MER-1224-CAL | Merida porc 12x24 polished, Calacatta | SF | CTN | 16 | 8 | 2 | 40 | 3.85 |
| MER-1224-STA | Merida porc 12x24 polished, Statuario | SF | CTN | 16 | 8 | 2 | 40 | 3.85 |
| PAV-2424-SLT | Patio paver 24x24 2cm, Slate | SF | CTN | 8 | 2 | 4 | 36 | 4.2 |
| SUB-0306-WHG | Subway 3x6 gloss, White | SF | CTN | 10 | 80 | 0.125 | 90 | 1.45 |
| SUB-0306-WHM | Subway 3x6 matte, White | SF | CTN | 10 | 80 | 0.125 | 90 | 1.45 |
| SUB-0306-GRY | Subway 3x6 gloss, Dove Gray | SF | CTN | 10 | 80 | 0.125 | 90 | 1.55 |
| SUB-BN36-WHG | Subway 3x6 bullnose gloss, White | EA | BOX | 50 |   |   |   | 0.62 |
| WAL-0312-WHT | Tessera wall 3x12, White | SF | CTN | 11 | 44 | 0.25 | 72 | 2.9 |
| WAL-0312-SAG | Tessera wall 3x12, Sage | SF | CTN | 11 | 44 | 0.25 | 72 | 3.4 |
| WAL-0312-NVY | Tessera wall 3x12, Navy | SF | CTN | 11 | 44 | 0.25 | 72 | 3.4 |
| PEN-1212-WHT | Penny round mosaic 12x12 sht, White | SF | CTN | 10 | 10 | 1 | 60 | 5.1 |
| HEX-1212-BLK | Hex 2in mosaic 12x12 sht, Black | SF | CTN | 10 | 10 | 1 | 60 | 5.6 |
| HEX-1212-WHT | Hex 2in mosaic 12x12 sht, White | SF | CTN | 10 | 10 | 1 | 60 | 5.6 |
| TRV-1818-HNF | Travertine 18x18 honed &amp; filled, Ivory | SF | CTN | 9 | 4 | 2.25 | 50 | 4.75 |
| CAR-1212-HON | Carrara marble 12x12 honed | SF | CTN | 10 | 10 | 1 | 60 | 8.9 |
| CAR-0306-HON | Carrara marble 3x6 honed | SF | CTN | 5 | 40 | 0.125 | 96 | 9.6 |
| THN-LFT-WHT | Thinset large-format mod 50 lb, White | BAG | PLT | 56 |   |   |   | 17.8 |
| THN-LFT-GRY | Thinset large-format mod 50 lb, Gray | BAG | PLT | 56 |   |   |   | 16.9 |
| THN-UNM-GRY | Thinset unmodified 50 lb, Gray | BAG | PLT | 56 |   |   |   | 12.4 |
| GRS-25-BON | Grout sanded 25 lb, Bone | BAG | PLT | 80 |   |   |   | 15.25 |
| GRS-25-CHR | Grout sanded 25 lb, Charcoal | BAG | PLT | 80 |   |   |   | 15.25 |
| GRS-25-BRW | Grout sanded 25 lb, Bright White | BAG | PLT | 80 |   |   |   | 15.25 |
| GRU-10-WHT | Grout unsanded 10 lb, White | BAG | CS | 4 |   |   |   | 9.75 |
| SEA-10-BON | Sealant color-match 10.5 oz, Bone | EA | CS | 12 |   |   |   | 6.85 |
| SEA-10-CHR | Sealant color-match 10.5 oz, Charcoal | EA | CS | 12 |   |   |   | 6.85 |
| BBD-35-12 | Backer board 3x5 x 1/2 | SHT | PLT | 50 |   |   |   | 10.9 |
| UNC-RL323 | Uncoupling membrane 323 SF roll | RL |   |   |   |   |   | 372 |
| WPM-5G | Waterproofing membrane 5 gal | PL |   |   |   |   |   | 118 |
| EDG-38-SAT | Edge profile 3/8 x 8 ft, satin alum | EA | BDL | 10 |   |   |   | 11.4 |
| EDG-12-SAT | Edge profile 1/2 x 8 ft, satin alum | EA | BDL | 10 |   |   |   | 12.6 |
| LVL-116-100 | Leveling clips 1/16, 100 ct bag | BAG | CS | 10 |   |   |   | 13.5 |
| SLR-QT | Penetrating sealer, quart | EA | CS | 6 |   |   |   | 21 |

## branch\_transfers\_wk38.pdf

[Open the file](inputs/branch_transfers_wk38.pdf) · PDF, 55 KB

```
--- page 1 of 5 ---
Arden Creek Tile & Stone
BRANCH TRANSFER
T110-2291
From branch
110 Sacramento
To branch
114 Roseville
Shipped
09/14/26
Received
Item
Description
Lot
Requested
Shipped
Received
To bin
HAL-1224-BON
Halden porc 12x24 matte, Bone
S21-C9
20 CTN
20 CTN
COR-0636-WAL
Corrigan wood-look 6x36, Walnut
T12-C5
12 CTN
12 CTN
GRS-25-CHR
Grout sanded 25 lb, Charcoal
-
10 BAG
10 BAG
SEA-10-CHR
Sealant color-match 10.5 oz, Charcoal
-
1 CS
1 CS
Notes
Shipped by
C. Foster
Received by
Sending branch copy

--- page 2 of 5 ---
Arden Creek Tile & Stone
BRANCH TRANSFER
T110-2292
From branch
110 Sacramento
To branch
118 Fresno
Shipped
09/16/26
Received
Item
Description
Lot
Requested
Shipped
Received
To bin
SUB-0306-WHG
Subway 3x6 gloss, White
W61
40 CTN
40 CTN
MER-1224-CAL
Merida porc 12x24 polished, Calacatta
P31-C9
10 CTN
10 CTN
WPM-5G
Waterproofing membrane 5 gal
-
6 PL
6 PL
Notes
Shipped by
C. Foster
Received by
Sending branch copy

--- page 3 of 5 ---
Arden Creek Tile & Stone
BRANCH TRANSFER
T110-2293
From branch
110 Sacramento
To branch
121 Reno
Shipped
09/18/26
Received
Item
Description
Lot
Requested
Shipped
Received
To bin
COR-0636-DRI
Corrigan wood-look 6x36, Driftwood
T07-C5
14 CTN
14 CTN
UNC-RL323
Uncoupling membrane 323 SF roll
-
2 RL
2 RL
PAV-2424-SLT
Patio paver 24x24 2cm, Slate
G05
12 CTN
12 CTN
Notes
Shipped by
C. Foster
Received by
Sending branch copy

--- page 4 of 5 ---
Arden Creek Tile & Stone
BRANCH TRANSFER
T107-1874
From branch
107 Concord
To branch
110 Sacramento
Shipped
09/14/26
Received
09/15/26
Item
Description
Lot
Requested
Shipped
Received
To bin
HAL-1224-GRA
Halden porc 12x24 matte, Graphite
S08-C9
24 CTN
24 CTN
24 CTN
A-05
HEX-1212-WHT
Hex 2in mosaic 12x12 sht, White
W60
10 CTN
10 CTN
9 CTN
B-17
SLR-QT
Penetrating sealer, quart
-
4 CS
4 CS
4 CS
E-08
Notes
HEX-1212-WHT: 1 ctn short off truck. Concord told
Shipped by
B. Bowman
Received by
W. Gonzalez
Receiving branch copy

--- page 5 of 5 ---
Arden Creek Tile & Stone
BRANCH TRANSFER
T114-0966
From branch
114 Roseville
To branch
110 Sacramento
Shipped
09/17/26
Received
09/17/26
Item
Description
Lot
Requested
Shipped
Received
To bin
COR-0936-OAK
Corrigan wood-look 9x36, Oak
T05-C6
22 CTN
22 CTN
22 CTN
A-21
GRU-10-WHT
Grout unsanded 10 lb, White
-
3 CS
3 CS
3 CS
D-08
Notes
COR-0936-OAK: New lot here
Shipped by
A. Yang
Received by
W. Gonzalez
Receiving branch copy
```

## count\_sheet\_2026-09-18.pdf

[Open the file](inputs/count_sheet_2026-09-18.pdf) · PDF, 51 KB

```
Arden Creek Tile & Stone
110 Sacramento
CYCLE COUNT SHEET
Blind count
Date
Fri 9/18/26, started 4:45 pm after last truck and will call
Counted by
T. Kim
Bin
Item
Description
Lot
Count
A-03
HAL-1224-ASH
Halden porc 12x24 matte, Ash
S14-C9
58 CTN
A-05
HAL-1224-GRA
Halden porc 12x24 matte, Graphite
S08-C9
152 CTN
A-06
HAL-1224-ASH
Halden porc 12x24 matte, Ash
S16-C9
76 CTN
A-07
HAL-2424-BON
Halden porc 24x24 matte, Bone
S21-C0
61 CTN + 1 PCS
A-11
HAL-2448-GRA
Halden porc 24x48 matte rect, Graphite
S08-C1
50 CTN
A-15
COR-0636-WAL
Corrigan wood-look 6x36, Walnut
T11-C5
67 CTN
A-16
COR-0636-WAL
Corrigan wood-look 6x36, Walnut
T12-C5
66 CTN
A-19
COR-0936-WAL
Corrigan wood-look 9x36, Walnut
T11-C6
5 CTN
A-20
COR-0936-WAL
Corrigan wood-look 9x36, Walnut
T12-C6
47 CTN + 2 PCS
B-05
SUB-0306-WHG
Subway 3x6 gloss, White
W60
165 CTN
B-06
SUB-0306-WHG
Subway 3x6 gloss, White
W61
237 CTN
B-15
PEN-1212-WHT
Penny round mosaic 12x12 sht, White
W60
43 CTN
B-17
HEX-1212-WHT
Hex 2in mosaic 12x12 sht, White
W60
50 CTN + 9 SHTS
C-08
CAR-1212-HON
Carrara marble 12x12 honed
CR2187
58 CTN + 9 PCS
D-01
THN-LFT-WHT
Thinset large-format mod 50 lb, White
-
2 PLT + 53 BAG
D-02
THN-LFT-GRY
Thinset large-format mod 50 lb, Gray
-
1 PLT + 52 BAG
D-07
GRS-25-BRW
Grout sanded 25 lb, Bright White
-
39 BAG
D-16
UNC-RL323
Uncoupling membrane 323 SF roll
-
8 RL
E-01
EDG-38-SAT
Edge profile 3/8 x 8 ft, satin alum
-
21 BDL + 2 EA
E-05
LVL-116-100
Leveling clips 1/16, 100 ct bag
-
10 CS + 4 BAG
RECOUNTS FROM LAST WEEK
Bin
Item
Lot
Result
C-02
MER-1224-STA
P17-C9
Recounted 9/16 TK. 4 CTN short is right. Post it. OK A. Perry 9/17
```

## pick\_tickets\_wk38.pdf

[Open the file](inputs/pick_tickets_wk38.pdf) · PDF, 84 KB

```
--- page 1 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71846
Customer
Natomas Floor & Tile
2280 Del Paso Rd, Sacramento
Order
S260914
Cust PO
NFT-3381
Entered
09/08/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-1224-BON
Halden porc 12x24 matte, Bone
S21-C9
A-01
544.00 SF
34 CTN
34 CTN
2
HAL-MOS2-BON
Halden 2x2 mosaic 12x12 sht, Bone
S21
B-01
60.00 SF
6 CTN
6 CTN
3
THN-LFT-WHT
Thinset large-format mod 50 lb, White
-
D-01
24 BAG
24 BAG
4
GRS-25-BON
Grout sanded 25 lb, Bone
-
D-05
6 BAG
6 BAG
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/14/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71847
Customer
Hollis Brothers Construction
Jobsite, 4410 Truxel Ct, Sacramento
Order
S260921
Cust PO
HB 26-117
Entered
09/08/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
COR-0636-OAK
Corrigan wood-look 6x36, Oak
T03-C5
A-13
837.00 SF
62 CTN
48 CTN
2
THN-LFT-GRY
Thinset large-format mod 50 lb, Gray
-
D-02
40 BAG
40 BAG
3
UNC-RL323
Uncoupling membrane 323 SF roll
-
D-16
4 RL
4 RL
Warehouse notes
Ln 1: 1 plt on truck. 14 ctn to follow, B/O
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/14/26

--- page 2 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
COUNTER TICKET
71848
Customer
CASH SALE
Counter
Order
C118203
Cust PO
-
Entered
09/14/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
SUB-0306-GRY
Subway 3x6 gloss, Dove Gray
W19
B-08
30.00 SF
3 CTN
3 CTN
2
GRU-10-WHT
Grout unsanded 10 lb, White
-
D-08
2 BAG
2 BAG
3
SLR-QT
Penetrating sealer, quart
-
E-08
1 EA
1 EA
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/14/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71849
Customer
Midtown Tile Studio
1817 J St, Sacramento
Order
S260930
Cust PO
verbal
Entered
09/09/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
CAR-0306-HON
Carrara marble 3x6 honed
CR2190
C-09
45.00 SF
9 CTN
10 CTN
2
CAR-1212-HON
Carrara marble 12x12 honed
CR2187
C-08
50.00 SF
5 CTN
5 CTN
Warehouse notes
Ln 1: Cust took 1 extra ctn, added to order
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/14/26

--- page 3 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71850
Customer
Bridgeway Commercial Interiors
Jobsite, 900 Enterprise Dr, West Sacramento
Order
S260933
Cust PO
BCI-70455
Entered
09/09/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-2448-ASH
Halden porc 24x48 matte rect, Ash
S14-C1
A-10
448.00 SF
28 CTN
2
EDG-38-SAT
Edge profile 3/8 x 8 ft, satin alum
-
E-01
30 EA
3
LVL-116-100
Leveling clips 1/16, 100 ct bag
-
E-05
12 BAG
Warehouse notes
VOID 9/14 CF. Wrong ship-to. Reprinted as 71853.
Picked
Checked
Customer / driver signature
VOID
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71851
Customer
Foothill Flooring Co.
615 Pleasant Valley Rd, Placerville
Order
S260935
Cust PO
20991
Entered
09/09/26
Via
Common carrier
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
COR-0936-OAK
Corrigan wood-look 9x36, Oak
T03-C6
A-18
594.00 SF
44 CTN
44 CTN
2
GRS-25-CHR
Grout sanded 25 lb, Charcoal
-
D-06
8 BAG
8 BAG
3
SEA-10-CHR
Sealant color-match 10.5 oz, Charcoal
-
D-11
24 EA
2 CS
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/15/26

--- page 4 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71852
Customer
Elk Grove Tile Works
9070 Survey Rd, Elk Grove
Order
S260938
Cust PO
EG1182
Entered
09/10/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
SUB-0306-WHG
Subway 3x6 gloss, White
W60
B-05
750.00 SF
75 CTN
75 CTN
2
SUB-BN36-WHG
Subway 3x6 bullnose gloss, White
W60
B-09
200 EA
4 BOX
3
GRS-25-BRW
Grout sanded 25 lb, Bright White
-
D-07
10 BAG
10 BAG
4
THN-LFT-WHT
Thinset large-format mod 50 lb, White
-
D-01
18 BAG
18 BAG
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/15/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71853
Customer
Bridgeway Commercial Interiors
Jobsite, 900 Enterprise Dr, West Sacramento
Order
S260933
Cust PO
BCI-70455
Entered
09/09/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-2448-ASH
Halden porc 24x48 matte rect, Ash
S14-C1
A-10
448.00 SF
28 CTN
28 CTN
2
EDG-38-SAT
Edge profile 3/8 x 8 ft, satin alum
-
E-01
30 EA
3 BDL
3
LVL-116-100
Leveling clips 1/16, 100 ct bag
-
E-05
12 BAG
12 BAG
Warehouse notes
Replaces 71850.
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/15/26

--- page 5 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71854
Customer
Marbury Contractors
Jobsite, 3300 Folsom Blvd, Sacramento
Order
S260941
Cust PO
MC-2204
Entered
09/10/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
THN-LFT-GRY
Thinset large-format mod 50 lb, Gray
-
D-02
50 BAG
24 BAG
2
BBD-35-12
Backer board 3x5 x 1/2
-
D-14
40 SHT
40 SHT
3
WPM-5G
Waterproofing membrane 5 gal
-
D-17
4 PL
4 PL
Warehouse notes
Ln 1: 24 was all we had. 26 B/O to RR 1188
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/15/26
Arden Creek Tile & Stone
110 Sacramento warehouse
COUNTER TICKET
71855
Customer
CASH SALE
Counter
Order
C118211
Cust PO
-
Entered
09/15/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
PAV-2424-SLT
Patio paver 24x24 2cm, Slate
G05
Y-04
20.00 SF
2 CTN + 1 PCS
2 CTN + 1 PCS
2
SEA-10-BON
Sealant color-match 10.5 oz, Bone
-
D-10
3 EA
3 EA
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/15/26

--- page 6 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71856
Customer
Placer Bath & Kitchen
1405 Vernon St, Roseville
Order
S260944
Cust PO
PBK-0915
Entered
09/10/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
MER-1224-CAL
Merida porc 12x24 polished, Calacatta
P31-C9
C-01
288.00 SF
18 CTN
18 CTN
2
HEX-1212-WHT
Hex 2in mosaic 12x12 sht, White
W60
B-17
40.00 SF
4 CTN
4 CTN
3
GRU-10-WHT
Grout unsanded 10 lb, White
-
D-08
4 BAG
4 BAG
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/15/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71857
Customer
Delta Interiors
212 Main St, Isleton
Order
S260947
Cust PO
D-5530
Entered
09/10/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-1224-GRA
Halden porc 12x24 matte, Graphite
S08-C9
A-05
736.00 SF
46 CTN
46 CTN
2
HAL-2448-GRA
Halden porc 24x48 matte rect, Graphite
S08-C1
A-11
192.00 SF
12 CTN
10 CTN
3
GRS-25-CHR
Grout sanded 25 lb, Charcoal
-
D-06
12 BAG
12 BAG
Warehouse notes
Ln 2: Cust cut to 10 ctn, cancel balance
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/16/26

--- page 7 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71858
Customer
Crestline Property Services
7200 Greenhaven Dr, Sacramento
Order
S260950
Cust PO
WO 88213
Entered
09/11/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
WAL-0312-WHT
Tessera wall 3x12, White
V02
B-11
220.00 SF
20 CTN
20 CTN
2
PEN-1212-WHT
Penny round mosaic 12x12 sht, White
W60
B-15
110.00 SF
11 CTN
11 CTN
3
THN-UNM-GRY
Thinset unmodified 50 lb, Gray
-
D-03
10 BAG
10 BAG
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/16/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71859
Customer
Lodi Tile & Supply
128 S Cherokee Ln, Lodi
Order
S260952
Cust PO
LTS 4417
Entered
09/11/26
Via
Common carrier
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
COR-0636-WAL
Corrigan wood-look 6x36, Walnut
T11-C5
A-15
486.00 SF
36 CTN
36 CTN
2
COR-0636-DRI
Corrigan wood-look 6x36, Driftwood
T07-C5
A-17
216.00 SF
16 CTN
16 CTN
3
EDG-12-SAT
Edge profile 1/2 x 8 ft, satin alum
-
E-02
20 EA
2 BDL
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/16/26

--- page 8 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
COUNTER TICKET
71860
Customer
CASH SALE
Counter
Order
C118219
Cust PO
-
Entered
09/16/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HEX-1212-BLK
Hex 2in mosaic 12x12 sht, Black
K07
B-16
7.00 SF
7 SHTS
7 SHTS
2
THN-UNM-GRY
Thinset unmodified 50 lb, Gray
-
D-03
2 BAG
2 BAG
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/16/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71861
Customer
Carmichael Stoneworks
5644 Marconi Ave, Carmichael
Order
S260955
Cust PO
CS-611
Entered
09/11/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
TRV-1818-HNF
Travertine 18x18 honed & filled, Ivory
CR2208
C-05
234.00 SF
26 CTN
26 CTN
2
SLR-QT
Penetrating sealer, quart
-
E-08
6 EA
1 CS
3
GRU-10-WHT
Grout unsanded 10 lb, White
-
D-08
5 BAG
5 BAG
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/16/26

--- page 9 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71862
Customer
Marbury Contractors
Jobsite, 3300 Folsom Blvd, Sacramento
Order
S260941
Cust PO
MC-2204
Entered
09/10/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
THN-LFT-GRY
Thinset large-format mod 50 lb, Gray
-
D-02
26 BAG
26 BAG
Warehouse notes
Fills B/O from 71854.
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/17/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71863
Customer
Tahoe Ridge Homes
Lot 14, Donner Pass Rd, Truckee
Order
S260958
Cust PO
TRH 1090
Entered
09/14/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-1224-ASH
Halden porc 12x24 matte, Ash
S14-C9
A-03
704.00 SF
44 CTN
44 CTN
2
HAL-MOS2-ASH
Halden 2x2 mosaic 12x12 sht, Ash
S14
B-02
80.00 SF
8 CTN
8 CTN
3
THN-LFT-WHT
Thinset large-format mod 50 lb, White
-
D-01
30 BAG
30 BAG
4
GRS-25-BON
Grout sanded 25 lb, Bone
-
D-05
9 BAG
9 BAG
Warehouse notes
Ln 1: Pulled from S16-C9 instead, OK per cust
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/17/26

--- page 10 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71864
Customer
Natomas Floor & Tile
2280 Del Paso Rd, Sacramento
Order
S260960
Cust PO
NFT-3390
Entered
09/14/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-2424-ASH
Halden porc 24x24 matte, Ash
S14-C0
A-08
456.00 SF
38 CTN
38 CTN
2
SUB-0306-WHM
Subway 3x6 matte, White
W44
B-07
240.00 SF
24 CTN
24 CTN
3
SEA-10-BON
Sealant color-match 10.5 oz, Bone
-
D-10
12 EA
1 CS
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/17/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71865
Customer
Hollis Brothers Construction
Jobsite, 4410 Truxel Ct, Sacramento
Order
S260921
Cust PO
HB 26-117
Entered
09/08/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
COR-0636-OAK
Corrigan wood-look 6x36, Oak
T03-C5
A-13
189.00 SF
14 CTN
14 CTN
Warehouse notes
Fills B/O from 71847.
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/17/26

--- page 11 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71866
Customer
Rio Linda Builders
Jobsite, 6600 Dry Creek Rd, Rio Linda
Order
S260963
Cust PO
RLB-227
Entered
09/14/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
COR-0936-WAL
Corrigan wood-look 9x36, Walnut
T12-C6
A-20
405.00 SF
30 CTN
26 CTN
2
UNC-RL323
Uncoupling membrane 323 SF roll
-
D-16
3 RL
3 RL
3
LVL-116-100
Leveling clips 1/16, 100 ct bag
-
E-05
6 BAG
6 BAG
Warehouse notes
Ln 1: Last 4 ctn wait for next delivery, per cust. B/O
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/17/26
Arden Creek Tile & Stone
110 Sacramento warehouse
COUNTER TICKET
71867
Customer
CASH SALE
Counter
Order
C118226
Cust PO
-
Entered
09/17/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
SUB-0306-WHG
Subway 3x6 gloss, White
W61
B-06
60.00 SF
6 CTN
6 CTN
2
SUB-BN36-WHG
Subway 3x6 bullnose gloss, White
W60
B-09
12 EA
12 EA
3
GRS-25-BRW
Grout sanded 25 lb, Bright White
-
D-07
1 BAG
1 BAG
4
EDG-38-SAT
Edge profile 3/8 x 8 ft, satin alum
-
E-01
3 EA
3 EA
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/17/26

--- page 12 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71868
Customer
Placer Bath & Kitchen
1405 Vernon St, Roseville
Order
S260966
Cust PO
PBK-0921
Entered
09/15/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
WAL-0312-SAG
Tessera wall 3x12, Sage
V09
B-12
154.00 SF
14 CTN
14 CTN
2
CAR-1212-HON
Carrara marble 12x12 honed
CR2187
C-08
70.00 SF
7 CTN
7 CTN
3
WPM-5G
Waterproofing membrane 5 gal
-
D-17
2 PL
2 PL
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/18/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71869
Customer
Elk Grove Tile Works
9070 Survey Rd, Elk Grove
Order
S260969
Cust PO
EG1190
Entered
09/15/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
SUB-0306-WHG
Subway 3x6 gloss, White
W60
B-05
900.00 SF
90 CTN
80 CTN W60, 10 CTN W61
2
WAL-0312-NVY
Tessera wall 3x12, Navy
V13
B-13
88.00 SF
8 CTN
8 CTN
3
GRS-25-BRW
Grout sanded 25 lb, Bright White
-
D-07
12 BAG
12 BAG
Warehouse notes
Ln 1: 10 ctn from W61 for laundry rm, OK per cust
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/18/26

--- page 13 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71870
Customer
Delta Interiors
212 Main St, Isleton
Order
S260971
Cust PO
D-5541
Entered
09/15/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-2424-BON
Halden porc 24x24 matte, Bone
S21-C0
A-07
384.00 SF
32 CTN
32 CTN
2
HAL-1224-BON
Halden porc 12x24 matte, Bone
S22-C9
A-02
400.00 SF
25 CTN
25 CTN
3
THN-LFT-GRY
Thinset large-format mod 50 lb, Gray
-
D-02
32 BAG
32 BAG
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/18/26
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71871
Customer
Crestline Property Services
7200 Greenhaven Dr, Sacramento
Order
S260974
Cust PO
WO 88240
Entered
09/16/26
Via
Our truck
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
PAV-2424-SLT
Patio paver 24x24 2cm, Slate
G05
Y-04
320.00 SF
40 CTN
40 CTN
2
BBD-35-12
Backer board 3x5 x 1/2
-
D-14
25 SHT
25 SHT
Warehouse notes
Picked
CF
Checked
WG
Customer / driver signature
SHIPPED 09/18/26

--- page 14 of 14 ---
Arden Creek Tile & Stone
110 Sacramento warehouse
PICK TICKET
71872
Customer
Foothill Flooring Co.
615 Pleasant Valley Rd, Placerville
Order
S260977
Cust PO
21004
Entered
09/16/26
Via
Common carrier
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
HAL-1224-GRA
Halden porc 12x24 matte, Graphite
S08-C9
A-05
480.00 SF
30 CTN
2
GRS-25-CHR
Grout sanded 25 lb, Charcoal
-
D-06
10 BAG
Warehouse notes
Carrier no-show Fri. Staged dock 3, goes Mon 9/21.
Picked
CF
Checked
WG
Customer / driver signature
Arden Creek Tile & Stone
110 Sacramento warehouse
COUNTER TICKET
71873
Customer
CASH SALE
Counter
Order
C118231
Cust PO
-
Entered
09/18/26
Via
Will call
Ln
Item
Description
Lot
Bin
Ordered
Pack qty
SHIPPED
1
COR-0636-OAK
Corrigan wood-look 6x36, Oak
T04-C5
A-14
73.50 SF
5 CTN + 4 PCS
5 CTN + 4 PCS
2
LVL-116-100
Leveling clips 1/16, 100 ct bag
-
E-05
2 BAG
2 BAG
3
THN-LFT-WHT
Thinset large-format mod 50 lb, White
-
D-01
6 BAG
6 BAG
Warehouse notes
Picked
CF
Checked
TK
Customer / driver signature
SHIPPED 09/18/26
```

## receivers\_wk38.pdf

[Open the file](inputs/receivers_wk38.pdf) · PDF, 58 KB

```
--- page 1 of 5 ---
Arden Creek Tile & Stone
110 Sacramento
RECEIVING REPORT
RR 1187
Vendor
Halden Ceramics USA
Received
09/14/26
Vendor doc
Packing list HC-884120
Our PO
P45102
Carrier
Container drayage
Received by
W. Gonzalez
Item
Description
Lot
Bin
On packing list
Good
Damaged, kept
Refused
HAL-1224-ASH
Halden porc 12x24 matte, Ash
S16-C9
A-06
120 CTN
120 CTN
HAL-1224-BON
Halden porc 12x24 matte, Bone
S22-C9
A-02
80 CTN
77 CTN
3 CTN
HAL-2424-ASH
Halden porc 24x24 matte, Ash
S14-C0
A-08
40 CTN
40 CTN
HAL-MOS2-ASH
Halden 2x2 mosaic 12x12 sht, Ash
S14
B-02
24 CTN
24 CTN
Receiving notes
HAL-1224-ASH S16-C9: New lot
HAL-1224-BON S22-C9: 3 ctn crushed corner, to hold cage. Photos to vendor
White: order desk    Yellow: purchasing    Pink: warehouse
RECEIVED 09/14/26

--- page 2 of 5 ---
Arden Creek Tile & Stone
110 Sacramento
RECEIVING REPORT
RR 1188
Vendor
Montrose Setting Materials
Received
09/16/26
Vendor doc
Delivery ticket 5520917
Our PO
P45118
Carrier
Vendor truck
Received by
W. Gonzalez
Item
Description
Lot
Bin
On packing list
Good
Damaged, kept
Refused
THN-LFT-GRY
Thinset large-format mod 50 lb, Gray
-
D-02
3 PLT
3 PLT
THN-LFT-WHT
Thinset large-format mod 50 lb, White
-
D-01
1 PLT
54 BAG
2 BAG
GRS-25-BRW
Grout sanded 25 lb, Bright White
-
D-07
40 BAG
40 BAG
GRS-25-BON
Grout sanded 25 lb, Bone
-
D-05
40 BAG
40 BAG
Receiving notes
THN-LFT-WHT: 2 bags torn, refused at dock, went back on truck
White: order desk    Yellow: purchasing    Pink: warehouse
RECEIVED 09/16/26

--- page 3 of 5 ---
Arden Creek Tile & Stone
110 Sacramento
RECEIVING REPORT
RR 1189
Vendor
Westbrook Wall Tile Co.
Received
09/16/26
Vendor doc
Packing slip 70338
Our PO
P45109
Carrier
Common carrier
Received by
W. Gonzalez
Item
Description
Lot
Bin
On packing list
Good
Damaged, kept
Refused
SUB-0306-WHG
Subway 3x6 gloss, White
W61
B-06
90 CTN
90 CTN
WAL-0312-SAG
Tessera wall 3x12, Sage
V10
B-14
36 CTN
36 CTN
WAL-0312-WHT
Tessera wall 3x12, White
V02
B-11
72 CTN
71 CTN
SUB-BN36-WHG
Subway 3x6 bullnose gloss, White
W60
B-09
12 BOX
12 BOX
Receiving notes
WAL-0312-SAG V10: New lot
WAL-0312-WHT V02: 1 ctn short on slip, noted on BOL
White: order desk    Yellow: purchasing    Pink: warehouse
RECEIVED 09/16/26

--- page 4 of 5 ---
Arden Creek Tile & Stone
110 Sacramento
RECEIVING REPORT
RR 1190
Vendor
Trimline Profiles
Received
09/17/26
Vendor doc
Packing slip TP-20661
Our PO
P45121
Carrier
Parcel / LTL
Received by
W. Gonzalez
Item
Description
Lot
Bin
On packing list
Good
Damaged, kept
Refused
EDG-38-SAT
Edge profile 3/8 x 8 ft, satin alum
-
E-01
10 BDL
10 BDL
EDG-12-SAT
Edge profile 1/2 x 8 ft, satin alum
-
E-02
15 BDL
15 BDL
LVL-116-100
Leveling clips 1/16, 100 ct bag
-
E-05
6 CS
6 CS
Receiving notes
All OK
White: order desk    Yellow: purchasing    Pink: warehouse
RECEIVED 09/17/26

--- page 5 of 5 ---
Arden Creek Tile & Stone
110 Sacramento
RECEIVING REPORT
RR 1191
Vendor
Alto Stone Importers
Received
09/18/26
Vendor doc
Packing list ASI-3309
Our PO
P45087
Carrier
Container drayage
Received by
W. Gonzalez
Item
Description
Lot
Bin
On packing list
Good
Damaged, kept
Refused
TRV-1818-HNF
Travertine 18x18 honed & filled, Ivory
CR2244
C-07
50 CTN
48 CTN
2 CTN
CAR-1212-HON
Carrara marble 12x12 honed
CR2187
C-08
30 CTN
30 CTN
BBD-35-12
Backer board 3x5 x 1/2
-
D-14
2 PLT
2 PLT
Receiving notes
TRV-1818-HNF CR2244: New crate. 2 ctn broken, to hold cage
White: order desk    Yellow: purchasing    Pink: warehouse
RECEIVED 09/18/26
```

## returns\_wk38.pdf

[Open the file](inputs/returns_wk38.pdf) · PDF, 53 KB

```
--- page 1 of 3 ---
Arden Creek Tile & Stone
110 Sacramento
RETURN / INSPECTION
R110-0551
Customer
Delta Interiors
Orig ticket
71812
Received
09/14/26
Item
Description
Lot
Qty back
Disp.
Inspection
HAL-2424-BON
Halden porc 24x24 matte, Bone
S21-C0
6 CTN
A
Full ctns, bands on
GRS-25-BON
Grout sanded 25 lb, Bone
-
3 BAG
A
Unopened
Disp.  A = restock   B = hold   C = scrap
Inspected by
R. Parker
Arden Creek Tile & Stone
110 Sacramento
RETURN / INSPECTION
R110-0552
Customer
Lodi Tile & Supply
Orig ticket
71801
Received
09/15/26
Item
Description
Lot
Qty back
Disp.
Inspection
COR-0936-WAL
Corrigan wood-look 9x36, Walnut
T11-C6
5 CTN
A
Overage, sealed ctns. Back to A-19
Disp.  A = restock   B = hold   C = scrap
Inspected by
R. Parker

--- page 2 of 3 ---
Arden Creek Tile & Stone
110 Sacramento
RETURN / INSPECTION
R110-0553
Customer
Crestline Property Services
Orig ticket
71833
Received
09/16/26
Item
Description
Lot
Qty back
Disp.
Inspection
WAL-0312-WHT
Tessera wall 3x12, White
V02
4 CTN
B
Cust says glaze crazing. Hold for vendor
THN-UNM-GRY
Thinset unmodified 50 lb, Gray
-
5 BAG
C
Bags wet, dumped
Disp.  A = restock   B = hold   C = scrap
Inspected by
R. Parker
Arden Creek Tile & Stone
110 Sacramento
RETURN / INSPECTION
R110-0554
Customer
Hollis Brothers Construction
Orig ticket
71822
Received
09/17/26
Item
Description
Lot
Qty back
Disp.
Inspection
COR-0636-OAK
Corrigan wood-look 6x36, Oak
T04-C5
9 CTN
A
Full ctns
EDG-38-SAT
Edge profile 3/8 x 8 ft, satin alum
-
4 EA
A
COR-0636-OAK
Corrigan wood-look 6x36, Oak
T04-C5
5 PCS
C
Chipped, no credit
Disp.  A = restock   B = hold   C = scrap
Inspected by
R. Parker

--- page 3 of 3 ---
Arden Creek Tile & Stone
110 Sacramento
RETURN / INSPECTION
R110-0555
Customer
Midtown Tile Studio
Orig ticket
71849
Received
09/18/26
Item
Description
Lot
Qty back
Disp.
Inspection
CAR-0306-HON
Carrara marble 3x6 honed
CR2190
2 CTN
A
Sealed, bought extra
Disp.  A = restock   B = hold   C = scrap
Inspected by
R. Parker
```

## warehouse\_log\_wk38.xlsx

[Open the file](inputs/warehouse_log_wk38.xlsx) · Excel workbook, 6 KB

**Sheet: Wk 38**

| 110 SAC WAREHOUSE LOG: BROKEN / SAMPLES / HOLD |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Week of 9/14/26. Write it down when it happens. |   |   |   |   |   |   |   |
| Date | Item | Lot | Qty | Unit | Reason | Remarks | Init |
| 2026-09-14 | HAL-2448-GRA | S08-C1 | 1 | PC | BROKEN | Forklift tine, A-11 | CF |
| 2026-09-14 | HAL-1224-ASH | S15-C9 | 4 | CTN | HOLD - DUMP | Vendor credit CM-3307 in. Into bin 3 dumpster | WG |
| 2026-09-15 | MER-1224-CAL | P31-C9 | 2 | PC | SAMPLE | Sample board, showroom | RP |
| 2026-09-15 | WAL-0312-NVY | V13 | 6 | PC | SAMPLE | Architect kit, Bridgeway | RP |
| 2026-09-15 | SUB-0306-WHM | W44 | 1 | CTN | BROKEN | Dropped at strapping table, whole ctn | CF |
| 2026-09-16 | HEX-1212-WHT | W60 | 2 | SHTS | SAMPLE | Showroom | RP |
| 2026-09-16 | THN-LFT-GRY | - | 1 | BAG | BROKEN | Torn bag | CF |
| 2026-09-16 | TRV-1818-HNF | CR2231 | 3 | CTN | HOLD - OK | A. Perry looked at it, fill is fine. Back to stock C-06 | WG |
| 2026-09-17 | HAL-2424-ASH | S14-C0 | 2 | PC | BROKEN | Corner chips found picking 71864 | CF |
| 2026-09-17 | CAR-1212-HON | CR2187 | 1 | PC | SAMPLE | Counter, cust to match | RP |
| 2026-09-17 | COR-0936-OAK | T03-C6 | 3 | PC | SAMPLE | Display panel | RP |
| 2026-09-18 | HAL-2448-ASH | S14-C1 | 2 | CTN | HOLD - DUMP | Vendor credit CM-3311 in | WG |
| 2026-09-18 | SEA-10-BON | - | 2 | EA | BROKEN | Tubes split | CF |
| 2026-09-18 | PAV-2424-SLT | G05 | 1 | PC | BROKEN | Cracked on rack | CF |
