# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## nghs\_inventory.db

[Open the file](output/nghs_inventory.db) · SQLite database, 236 KB

**Table: donors** (12 rows)

| donor\_id | name | donor\_type | city | state | contact | email | active |
|---|---|---|---|---|---|---|---|
| D-002 | Corwell Medical | MANUFACTURER | Mansfield | MA | Benjamin Gray | bgray@corwellmedical.com | Y |
| D-005 | St. Brendan's Medical Center | HOSPITAL | Boston | MA | Alejandra Tidwell | atidwell@stbrendansmc.org | Y |
| D-006 | Bay State Surgical Supply | DISTRIBUTOR | Woburn | MA | Bradley Cook | bcook@baystatesurgical.com | Y |
| D-009 | Brightwater Hygiene | MANUFACTURER | Lowell | MA | Customer Service | donations@brightwaterhygiene.com | Y |
| D-010 | Pell &amp; Rowe | MANUFACTURER | Warwick | RI | Product Donations | giving@pellrowe.com | Y |
| D-012 | Northway Disposables | MANUFACTURER | Nashua | NH | Order Desk | orders@northwaydisp.com | Y |
| D-013 | Medivane | MANUFACTURER | Hartford | CT | Community Programs | community@medivane.com | Y |
| D-015 | Quinsigamond Regional Hospital | HOSPITAL | Worcester | MA | Materials Management | matmgmt@quinsigamondregional.org | Y |
| D-018 | Seaport Ambulatory Surgery | HOSPITAL | Boston | MA | Front Desk | office@seaportasc.com | Y |
| D-019 | Ansonia Suture Co. | MANUFACTURER | Ansonia | CT | Sample Desk | samples@ansoniasuture.com | Y |
| D-021 | Merrow Street Community Clinic | OTHER | Lynn | MA | Clinic Manager | manager@merrowstreetclinic.org | Y |
| D-022 | Lumeric Instruments | MANUFACTURER | Gloucester | MA | Giving Desk | giving@lumericinstruments.com | Y |

**Table: carriers** (6 rows)

| scac | name |
|---|---|
| OWNV | NGHS van |
| PGMF | Pilgrim Motor Freight |
| NSHX | North Shore Express |
| UPSN | UPS |
| FDEG | FedEx Ground |
| DNRD | Donor delivered |

**Table: bins** (61 rows)

| bin | area |
|---|---|
| A-01 | Rack A pallet |
| A-02 | Rack A pallet |
| A-03 | Rack A pallet |
| A-04 | Rack A pallet |
| A-05 | Rack A pallet |
| A-06 | Rack A pallet |
| A-07 | Rack A pallet |
| A-08 | Rack A pallet |
| B-01 | Rack B pallet |
| B-02 | Rack B pallet |
| B-03 | Rack B pallet |
| B-04 | Rack B pallet |
| B-05 | Rack B pallet |
| B-06 | Rack B pallet |
| B-07 | Rack B pallet |

… (46 more rows in the original file)

**Table: status\_codes** (5 rows)

| status\_code | meaning |
|---|---|
| AVL | Available to allocate |
| SHT | Short-dated, partner must agree in writing |
| HLD | On hold, do not allocate |
| EXP | Expired |
| DMG | Damaged |

**Table: items** (95 rows)

| item\_id | description | category | mfr | mfr\_ref | base\_uom | sterile | shelf\_life\_months | storage | un\_number | hazard\_class | packing\_group | created\_on | created\_by | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NG-0104 | Catheter, Foley, 14Fr 5cc, latex, silicone-coated, sterile | Urology | Corwell Medical | CW-F14L | EA | Y | 60 | Ambient |   |   |   | 2025-04-05 | estephens |   |
| NG-0105 | Catheter, Foley, 16Fr 5cc, latex, silicone-coated, sterile | Urology | Corwell Medical | CW-F16L | EA | Y | 60 | Ambient |   |   |   | 2024-03-28 | estephens |   |
| NG-0106 | Catheter, Foley, 18Fr 5cc, latex, silicone-coated, sterile | Urology | Corwell Medical | CW-F18L | EA | Y | 60 | Ambient |   |   |   | 2024-03-02 | estephens |   |
| NG-0117 | Catheter, Foley, 14Fr 5cc, 100% silicone, sterile | Urology | Corwell Medical | CW-F14S | EA | Y | 60 | Ambient |   |   |   | 2024-12-24 | cvega |   |
| NG-0118 | Catheter, Foley, 16Fr 5cc, 100% silicone, sterile | Urology | Corwell Medical | CW-F16S | EA | Y | 60 | Ambient |   |   |   | 2024-02-11 | estephens |   |
| NG-0119 | Catheter, Foley, 18Fr 5cc, 100% silicone, sterile | Urology | Corwell Medical | CW-F18S | EA | Y | 60 | Ambient |   |   |   | 2024-02-14 | estephens |   |
| NG-0123 | Bag, urine drainage, 2000 mL, non-sterile, hook and cord | Urology | Corwell Medical | CW-UB2 | EA | N |   | Ambient |   |   |   | 2025-02-12 | estephens | No use-by date on label |
| NG-0142 | Syringe, 10 mL, Luer-lock, without needle, sterile | Syringes | Corwell Medical | CW-10LL | EA | Y | 60 | Ambient |   |   |   | 2025-01-30 | estephens |   |
| NG-0143 | Syringe, 10 mL, Luer-slip, without needle, sterile | Syringes | Corwell Medical | CW-10LS | EA | Y | 60 | Ambient |   |   |   | 2025-03-14 | cvega |   |
| NG-0147 | Syringe, 3 mL, Luer-lock, with 23G x 1 in needle, sterile | Syringes | Corwell Medical | CW-3LL23 | EA | Y | 60 | Ambient |   |   |   | 2024-10-24 | estephens |   |
| NG-0148 | Syringe, 5 mL, Luer-lock, without needle, sterile | Syringes | Corwell Medical | CW-5LL | EA | Y | 60 | Ambient |   |   |   | 2024-02-10 | cvega |   |
| NG-0149 | Syringe, 1 mL, tuberculin, with 27G x 1/2 in needle, sterile | Syringes | Corwell Medical | CW-1TB27 | EA | Y | 60 | Ambient |   |   |   | 2025-03-21 | estephens |   |
| NG-0163 | Glove, exam, nitrile, powder-free, small | Gloves | Corwell Medical | CW-NG-S | EA | N | 60 | Ambient |   |   |   | 2024-04-18 | estephens |   |
| NG-0164 | Glove, exam, nitrile, powder-free, medium | Gloves | Corwell Medical | CW-NG-M | EA | N | 60 | Ambient |   |   |   | 2024-02-15 | estephens |   |
| NG-0165 | Glove, exam, nitrile, powder-free, large | Gloves | Corwell Medical | CW-NG-L | EA | N | 60 | Ambient |   |   |   | 2024-11-17 | estephens |   |

… (80 more rows in the original file)

**Table: item\_packs** (220 rows)

| pack\_id | item\_id | code\_type | code | pack\_level | units\_per\_pack |
|---|---|---|---|---|---|
| 1 | NG-0104 | GTIN | 00860417301141 | EA | 1 |
| 2 | NG-0104 | GTIN | 10860417301148 | BX | 10 |
| 3 | NG-0104 | GTIN | 20860417301145 | CS | 100 |
| 4 | NG-0105 | GTIN | 00860417301165 | EA | 1 |
| 5 | NG-0105 | GTIN | 10860417301162 | BX | 10 |
| 6 | NG-0105 | GTIN | 20860417301169 | CS | 100 |
| 7 | NG-0106 | GTIN | 00860417301189 | EA | 1 |
| 8 | NG-0106 | GTIN | 10860417301186 | BX | 10 |
| 9 | NG-0106 | GTIN | 20860417301183 | CS | 100 |
| 10 | NG-0117 | GTIN | 00860417302742 | EA | 1 |
| 11 | NG-0117 | GTIN | 10860417302749 | BX | 10 |
| 12 | NG-0117 | GTIN | 20860417302746 | CS | 100 |
| 13 | NG-0118 | GTIN | 00860417302766 | EA | 1 |
| 14 | NG-0118 | GTIN | 10860417302763 | BX | 10 |
| 15 | NG-0118 | GTIN | 20860417302760 | CS | 100 |

… (205 more rows in the original file)

**Table: lots** (467 rows)

| lot\_id | item\_id | lot\_no | expiry\_date | expiry\_basis | mfg\_date | remarks |
|---|---|---|---|---|---|---|
| 1 | NG-0201 | 22J7200 | 2027-09-30 | LABEL |   |   |
| 2 | NG-0352 | PR246930 |   | NONE |   |   |
| 3 | NG-0104 | 22B7463 | 2027-02-02 | LABEL |   |   |
| 4 | NG-0367 | N24937 | 2027-06-30 | LABEL |   |   |
| 5 | NG-0306 | KA2903 | 2028-10-31 | LABEL |   |   |
| 6 | NG-0268 | N48791 |   | NONE |   |   |
| 7 | NG-0341 | BW41829 | 2027-01-31 | LABEL |   |   |
| 8 | NG-0106 | 22D7660 | 2027-04-02 | LABEL |   |   |
| 9 | NG-0106 | 22E7391 | 2027-05-31 | LABEL |   |   |
| 10 | NG-0366 | N46045 |   | NONE |   |   |
| 11 | NG-0366 | N43905 |   | NONE |   |   |
| 12 | NG-0214 | 24E6222 | 2029-05-31 | LABEL |   |   |
| 13 | NG-0117 | 24J9699 | 2029-09-30 | LABEL |   |   |
| 14 | NG-0230 | 26C7387 | 2031-03-31 | LABEL |   |   |
| 15 | NG-0118 | 21F2794 | 2026-06-30 | LABEL |   |   |

… (452 more rows in the original file)

**Table: receipts** (73 rows)

| receipt\_no | donor\_id | received\_date | carrier\_scac | pro\_no | donor\_ref | handling\_units | gross\_wt\_kg | status | entered\_by | entered\_on | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R26-0121 | D-015 | 2026-04-02 | OWNV |   |   | 14 | 64.5 | POSTED | ltesfaye | 2026-04-03 |   |
| R26-0122 | D-006 | 2026-04-06 | NSHX | 40691418 | BS-71379 | 3 | 193.9 | POSTED | ltesfaye | 2026-04-07 |   |
| R26-0123 | D-005 | 2026-04-08 | OWNV |   |   | 13 | 42.8 | POSTED | ltesfaye | 2026-04-11 |   |
| R26-0124 | D-006 | 2026-04-10 | NSHX | 42738671 | BS-78977 | 2 | 611.5 | POSTED | ltesfaye | 2026-04-14 |   |
| R26-0125 | D-021 | 2026-04-13 | DNRD |   |   | 4 | 78.8 | POSTED | estephens | 2026-04-14 |   |
| R26-0126 | D-006 | 2026-04-16 | PGMF | 43999324 | BS-71442 | 1 | 361 | POSTED | ltesfaye | 2026-04-21 |   |
| R26-0127 | D-002 | 2026-04-20 | NSHX | 48442895 | CM-PL-446626 | 3 | 111.5 | POSTED | ltesfaye | 2026-04-23 |   |
| R26-0128 | D-015 | 2026-04-21 | OWNV |   |   | 10 | 32.1 | POSTED | estephens | 2026-04-25 |   |
| R26-0129 | D-005 | 2026-04-24 | OWNV |   |   | 12 | 48.3 | POSTED | estephens | 2026-04-29 |   |
| R26-0130 | D-010 | 2026-04-27 | PGMF | 48525935 | PR-4805 | 4 | 363 | POSTED | ltesfaye | 2026-04-28 |   |
| R26-0131 | D-006 | 2026-04-30 | NSHX | 49273768 | BS-75888 | 3 | 85.9 | POSTED | ltesfaye | 2026-05-01 |   |
| R26-0132 | D-021 | 2026-05-04 | DNRD |   |   | 9 | 79.5 | POSTED | ltesfaye | 2026-05-06 |   |
| R26-0133 | D-019 | 2026-05-05 | UPSN | 1ZG92D80GMCYHL2CE8 | ASC1944 | 2 | 180.2 | POSTED | estephens | 2026-05-07 |   |
| R26-0134 | D-018 | 2026-05-08 | OWNV |   |   | 5 | 73.9 | POSTED | estephens | 2026-05-11 |   |
| R26-0135 | D-019 | 2026-05-11 | PGMF | 45652029 | ASC9617 | 1 | 298.9 | POSTED | estephens | 2026-05-16 |   |

… (58 more rows in the original file)

**Table: receipt\_lines** (471 rows)

| line\_id | receipt\_no | line\_no | item\_id | lot\_id | pack\_level | pack\_qty | qty\_ea | status\_code | bin | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R26-0121 | 1 | NG-0201 | 1 | BX | 3 | 150 | AVL | D-04 |   |
| 2 | R26-0121 | 2 | NG-0352 | 2 | CS | 4 | 200 | AVL | E-08 |   |
| 3 | R26-0121 | 3 | NG-0104 | 3 | EA | 5 | 5 | AVL | E-10 |   |
| 4 | R26-0121 | 4 | NG-0367 | 4 | BX | 2 | 24 | AVL | E-03 |   |
| 5 | R26-0121 | 5 | NG-0306 | 5 | EA | 13 | 13 | AVL | C-01 |   |
| 6 | R26-0121 | 6 | NG-0268 | 6 | EA | 30 | 30 | AVL | E-04 |   |
| 7 | R26-0121 | 7 | NG-0341 | 7 | EA | 11 | 11 | AVL | FL-02 |   |
| 8 | R26-0121 | 8 | NG-0106 | 8 | EA | 17 | 17 | AVL | E-03 |   |
| 9 | R26-0121 | 9 | NG-0106 | 9 | BX | 3 | 30 | AVL | E-05 |   |
| 10 | R26-0122 | 1 | NG-0366 | 10 | CS | 4 | 200 | AVL | E-05 |   |
| 11 | R26-0122 | 2 | NG-0366 | 11 | CS | 10 | 500 | AVL | E-10 |   |
| 12 | R26-0122 | 3 | NG-0214 | 12 | CS | 4 | 800 | AVL | B-10 |   |
| 13 | R26-0122 | 4 | NG-0117 | 13 | CS | 11 | 1100 | AVL | E-08 |   |
| 14 | R26-0122 | 5 | NG-0230 | 14 | BX | 9 | 225 | AVL | E-04 |   |
| 15 | R26-0123 | 1 | NG-0118 | 15 | EA | 18 | 18 | SHT | E-02 |   |

… (456 more rows in the original file)

**Table: discrepancies** (15 rows)

| disc\_id | receipt\_no | item\_id | disc\_type | listed\_ea | received\_ea | remarks |
|---|---|---|---|---|---|---|
| 1 | R26-0138 | NG-0314 | OVER | 144 | 180 |   |
| 2 | R26-0126 | NG-0163 | SHORT | 18000 | 16000 |   |
| 3 | R26-0169 | NG-0366 | SHORT | 450 | 350 | Per count |
| 4 | R26-0185 | NG-0302 | OVER | 432 | 720 |   |
| 5 | R26-0169 | NG-0371 | SHORT | 1248 | 1056 |   |
| 6 | R26-0137 | NG-0375 | SHORT | 220 | 180 |   |
| 7 | R26-0151 | NG-0323 | SHORT | 1400 | 1200 |   |
| 8 | R26-0142 | NG-0210 | OVER | 400 | 450 |   |
| 9 | R26-0148 | NG-0391 | OVER | 11000 | 13000 |   |
| 10 | R26-0190 | NG-0142 | SHORT | 38400 | 19200 | 24 of 48 cases were Luer-slip. Pallet received on R26-0187 |
| 11 | R26-0190 | NG-0143 | OVER | 0 | 19200 | Not on packing list, came in place of Luer-lock. Received on R26-0187 |
| 12 | R26-0190 | NG-0215 | SHORT | 3600 | 3200 | 2 cases short, noted on carrier receipt 10/05. Received on R26-0187 |
| 13 | R26-0191 | NG-0251 | DAMAGE | 440 | 400 | 2 cases wet, noted on carrier receipt |
| 14 | R26-0191 | NG-0305 | OVER | 240 | 288 | 24 boxes, 20 listed |
| 15 | R26-0191 | NG-0321 | SHORT | 300 | 280 | 28 boxes, 30 listed |

**Table: shipments** (7 rows)

| shipment\_no | ship\_date | partner | country | mode | container\_no |
|---|---|---|---|---|---|
| S26-014 | 2026-05-20 | Cap Nord Clinics Association | Haiti | OCEAN | NGHU 214480-0 |
| S26-015 | 2026-06-09 | Merrow Street Community Clinic | United States | LOCAL |   |
| S26-016 | 2026-06-30 | Southern Highlands Mission Hospital | Tanzania | OCEAN | TRDU 630917-8 |
| S26-017 | 2026-07-21 | Barrio Alto Health Post | Honduras | AIR |   |
| S26-018 | 2026-08-12 | Cap Nord Clinics Association | Haiti | OCEAN | TRDU 655201-7 |
| S26-019 | 2026-09-16 | St. Paul River Health Network | Liberia | OCEAN | NGHU 218836-8 |
| S26-020 | 2026-09-24 | Barrio Alto Health Post | Honduras | AIR |   |

**Table: issue\_lines** (164 rows)

| issue\_id | shipment\_no | lot\_id | qty\_ea |
|---|---|---|---|
| 1 | S26-019 | 317 | 250 |
| 2 | S26-018 | 134 | 100 |
| 3 | S26-018 | 46 | 600 |
| 4 | S26-017 | 81 | 120 |
| 5 | S26-019 | 5 | 6 |
| 6 | S26-020 | 11 | 250 |
| 7 | S26-019 | 12 | 800 |
| 8 | S26-017 | 13 | 550 |
| 9 | S26-014 | 14 | 112 |
| 10 | S26-015 | 17 | 50 |
| 11 | S26-017 | 19 | 21 |
| 12 | S26-018 | 26 | 1280 |
| 13 | S26-020 | 27 | 640 |
| 14 | S26-014 | 32 | 24 |
| 15 | S26-014 | 33 | 12 |

… (149 more rows in the original file)

**Table: recall\_watch** (15 rows)

| notice\_no | notice\_date | mfr | mfr\_ref | lot\_from | lot\_to | reason | action |
|---|---|---|---|---|---|---|---|
| RW-0098 | 2026-01-14 | Corwell Medical | CW-IV18 | 24H3000 | 24H3499 | Catheter tip separation | Stop use, return to maker |
| RW-0099 | 2026-01-29 | Pell &amp; Rowe | GM-4 | PR240100 | PR240199 | Reads low below 70 mg/dL | Stop use, return to maker |
| RW-0101 | 2026-02-17 | Ansonia Suture Co. | SK-20 | KA3000 | KA3050 | Needle detachment | Stop use, quarantine |
| RW-0102 | 2026-02-26 | Northway Disposables | ND-LAC2 | N40200 | N40290 | Tray lid seal | Stop use, quarantine |
| RW-0104 | 2026-03-12 | Medivane | FD-1012 | M40001 | M40120 | Adhesive left on skin | Stop use, return to maker |
| RW-0105 | 2026-04-08 | Corwell Medical | CW-ET75 | 23C0100 | 23C0180 | Cuff leak | Stop use, quarantine |
| RW-0107 | 2026-04-30 | Halden Care A/S | HC-F1010 | 4080003 | 4080503 | Carton mislabeled for size | Stop use, quarantine |
| RW-0108 | 2026-05-21 | Tarrant &amp; Pike Surgical | TP-DR34 | S0100 | S0155 | Adhesive strip missing | Stop use, quarantine |
| RW-0110 | 2026-06-18 | Brightwater Hygiene | BW-PV16 | BW52100 | BW52160 | Cap leak | Stop use, return to maker |
| RW-0111 | 2026-07-02 | Corwell Medical | CW-3LL23 | 25B0400 | 25B0460 | Needle hub loose | Stop use, return to maker |
| RW-0113 | 2026-07-28 | Ansonia Suture Co. | PY-40 | KB0010 | KB0099 | Wrong needle in pack | Stop use, return to maker |
| RW-0114 | 2026-08-19 | Pell &amp; Rowe | BV-A1 | PR250010 | PR250055 | Valve sticks | Stop use, quarantine |
| RW-0116 | 2026-09-10 | Northway Disposables | ND-GS3L | N50900 | N50985 | Seam strength below level 3 | Stop use, quarantine |
| RW-0117 | 2026-10-02 | Tarrant &amp; Pike Surgical | TP-YNK-V | R2118 | R2124 | Incomplete pouch seal, sterility not assured | Stop use, quarantine, notify anyone supplied |
| RW-0118 | 2026-10-09 | Corwell Medical | CW-F14L | 24A0050 | 24A0110 | Balloon deflates slowly | Stop use, return to maker |

## Receiving\_note\_OPS-2291.docx

[Open the file](output/Receiving_note_OPS-2291.docx) · Word document, 39 KB

**To:** Julie Morgan, Evelyn Stephens **Cc:** Clyde Vega **From:** Lawrence Tesfaye **Date:** October 20, 2026

All six receipts are posted. **Five of the nine items on Julie’s St. Paul River list can’t be filled as planned**, and one of those five looks fine in the database when it isn’t.

#### 1. Yankauers: the database shows 1,000. Only 650 are safe to send.

- The 350 on the shelf (lot R2119, bin B-06) are under **recall RW-0117**: incomplete pouch seal, sterility not assured. They were posted before the notice, so they still show as available until Evelyn makes fix A in section 4. **Please don’t allocate lot R2119.**

- **St. Paul River already has some.** We shipped them 250 from R2119 on S26-019 on September 16. The notice says to tell anyone supplied. Julie, can you contact them?

- 14 of the 26 new Bay State cases (700, lot R2121) are in the same recall, so I put them on hold. The good ones are R2126 (600) and R2087 (50). **R2121, R2126 and R2087 are all in bin B-07**, so whoever picks must read the lot on each case.

#### 2. Julie’s list against what you can allocate

| **Item**                 | **Need** | **Available** | **Gap**                   |
|--------------------------|----------|---------------|---------------------------|
| 10 mL Luer-lock syringes | 40,000   | 23,200        | **short 16,800**          |
| 20G IV catheters         | 3,500    | 3,337         | **short 163**             |
| Yankauers, vented        | 1,000    | 650           | **short 350**             |
| Nitrile gloves XL        | 10,000   | 9,000         | **short 1,000**           |
| 4-0 polypropylene suture | 200      | 0             | **216 if partner agrees** |
| 3-0 nylon suture         | 600      | 732           | OK                        |
| Hand sanitizer 500 mL    | 400      | 480           | OK, see section 3         |
| Pulse oximeters          | 12       | 12            | OK, see section 3         |
| Spare batteries          | 24       | 24            | OK, see section 3         |

- **Syringes:** half the Corwell syringes are **Luer-slip**. The packing list says Luer-lock, but the tag on the second pallet (19,200, lot 26H0502) is the slip code. They are in as Luer-slip, NG-0143. We have no other 10 mL Luer-lock. There are 28,019 of the 5 mL Luer-lock if St. Paul River can use them.

- **20G catheters:** two Corwell cases never arrived (3,200, not 3,600). St. Brendan’s added 137. We also have 2,408 of the 22G and 3,804 of the 18G.

- **XL gloves:** Corwell packs XL at 90 to a box, not 100. We have 35,000 large.

- **4-0 suture:** the 216 expire **July 10, 2027**, three days under our nine-month rule, so they are short-dated and won’t show as available. St. Paul River must agree in writing before you send them, so please ask now. The only other 4-0 we received (60, St. Brendan’s) had already expired. We have 4,608 of the 5-0.

- **Add the 12 finger sensors (NG-0397)?** They came in a separate carton and aren’t on your list. The packing slip doesn’t show a sensor in the oximeter box, so the oximeters probably can’t be used without them.

#### 3. Dangerous goods on this container

Three items on the list are regulated, so **Shipping needs to know now** to have the papers and booking right for Friday.

- Hand sanitizer: UN1170, class 3, packing group II

- Pulse oximeters, battery fitted: UN3481, class 9

- Spare batteries: UN3480, class 9

Brightwater’s safety sheet leaves the sanitizer classification to the shipper. I worked it out from 70% ethyl alcohol and a 19 °C flash point; Shipping should confirm it before signing. All 40 cases are also on the open rack (**G-12**) and should be in flammable storage. That’s about 240 liters, so check the cabinet has room.

#### 4. Evelyn: fixes in the locked records

| **Fix**                | **Where**                                                        | **Change**                                                                                                                                                                    |
|------------------------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A. Before Thursday** | receipt_lines, line_id 317 (R26-0171 line 1, Yankauer lot R2119) | status_code from AVL to **HLD**. Leave the quantity at 600. I tested this on a copy: v_available drops to 650.                                                                |
| **B. Not urgent**      | lots, lot_id 134 (NG-0172 surgical glove 7.5, lot 25M0417)       | expiry_date from 2028-12-01 to **2028-12-31**. The barcode gives month only, which means the last day. St. Brendan’s sent more of this lot, so I had to use the existing row. |

When Clyde moves stock, these bins will need changing too: R2119 (line_id 317) and R2121 (line_id 450) to Q‑01, and the sanitizer (line_ids 465 and 466) to wherever it goes.

#### 5. Still open

- **22 NG tubes (St. Brendan’s, lot 24F0317) are on hold.** The use-by date is torn off every label. Corwell may be able to give it from the lot number. If so, Evelyn: in lots, lot_id 437, fill in expiry_date and change expiry_basis from UNK to LABEL; then in receipt_lines, line_id 438, change status_code from HLD to whatever the date gives.

- **38 silicone Foleys, 16Fr:** the code was typed with two digits swapped. It and Clyde’s sheet both point to silicone, but St. Brendan’s list says latex. They show as available; please have Clyde check the label, lot and date before any go out.

- **Corwell (Benjamin Gray):** ask about the wrong syringes, and whether 24 Luer-lock cases could get here before Friday.

#### 6. For the record

- **Differences logged.** Corwell: Luer-lock short 19,200, Luer-slip over 19,200, 20G short 400. Bay State: 40 drapes wet, silk 2-0 over 48, \#10 scalpels short 20.

- **Not available, St. Brendan’s:** 60 4-0 sutures and 16 lap sponge packs are expired (still in bins C‑02 and E‑06). Short-dated: 48 silk 2-0 (October 31), 14 staplers, 18 ET tubes 7.0.

- **Sean’s draft** is cleared and redone. It had both Corwell deliveries on one receipt, and the glove manufacture dates entered as expiry dates.

- **Counts I settled:** gauze is 18 cases (the sheet says 17, but the tally, scans and carton count all say 18). 20G is 16 cases (18 scans, two of them double pulls).

- **Set up:** donor D-022 Lumeric, items NG-0393 to NG-0397. Corrected Sean’s new XL glove item (NG-0392) to 90 a box, 900 a case.
