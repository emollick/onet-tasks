# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cyltrack\_fix.zip

[Open the file](output/cyltrack_fix.zip) · ZIP archive, 2.2 MB

```
cyltrack_fix/closed_months.py  (3,114 bytes)
cyltrack_fix/nightly_post.sql  (7,337 bytes)
cyltrack_fix/cyltrack.db  (3,768,320 bytes)
cyltrack_fix/README.md  (5,414 bytes)
cyltrack_fix/tests/data/count_2026-03-31.csv  (1,757 bytes)
cyltrack_fix/tests/data/cyltrack_2026-04-02.db  (3,477,504 bytes)
cyltrack_fix/tests/run_tests.py  (28,762 bytes)
cyltrack_fix/tests/old/nightly_post.sql  (1,521 bytes)
cyltrack_fix/tests/old/cyljob.py  (4,095 bytes)
cyltrack_fix/tests/old/schema.sql  (4,960 bytes)
cyltrack_fix/tests/old/rent_run.sql  (2,353 bytes)
cyltrack_fix/repair.py  (14,171 bytes)
cyltrack_fix/cyljob.py  (8,216 bytes)
cyltrack_fix/schema.sql  (5,316 bytes)
cyltrack_fix/rent_run.sql  (2,692 bytes)
```

## march\_rent.xlsx

[Open the file](output/march_rent.xlsx) · Excel workbook, 176 KB

**Sheet: Summary**

| CylTrack: March rent and corrections from go-live |   |   |   |   |
|---|---|---|---|---|
| From the database of Thursday, April 2, 2026, 7:48 am. Lines and entries since then are not in here. |   |   |   |   |
| March | Amount |   |   |   |
| This morning's draft | 46841.9 |   |   |   |
| Right March rent | 45534.5 |   |   | Control figure for the new run, 558 lines, if nothing else comes in |
| Change | -1307.39 |   |   |   |
| Credits for January and February | -784.27 |   |   | 25 credit lines, 19 customers |
| March invoices, net | 44750.2 |   |   |   |
| January and February, closed | January | February | Together |   |
| Billed too much | 222.99 | 622.68 | 845.67 |   |
| already credited (CM-0219) | 0 | 61.4 | 61.4 |   |
| credit due | 222.99 | 561.28 | 784.27 | Sheet 'Credits' |
| Billed too little, not billed back | 86.77 | 199.7 | 286.47 | Sheet 'Not billed back' |
| What each fault did to the bill (+ billed too little, - too much) | January | February | March draft |   |
| Handheld lines posted twice, net of the hand entries about them | 0 | -1.44 | -222.29 | App 4.2 of 2/23 gives every send a new ID. The failed run of 3/17 kept its 132 rows |
| Voided tickets billed | 16.29 | 29.69 | 8.7 | A void only worked if it came in the same night as the ticket |
| Quantities corrected by the driver | 15.86 | 17.91 | 159.78 | First copy kept instead of the last, or both posted |
| Tyler accounts | 0 | 24.22 | 102.45 | Number typed without zeros: dropped, or posted to a Dallas, Garland or Fort Worth customer |
| Tickets that came in after the month closed | -4.62 | -49.55 | -46.19 | Dropped without a message |
| Movements on the wrong day | 16.64 | 21.87 | 50.93 | Evening scans since cyl02 (UTC) on 3/14; El Paso since go-live |
| Two leases, each taken off separately | -213.78 | -509.62 | -772.95 | 1042, 1225 and 876 |
| Month-end rate used for every day | 0 | -5.94 | -718.32 | List prices and contracts that changed during the month |
| Closed accounts left out | 33.39 | 49.88 | 130.5 | 297, 529, 846 and 1015 |
| Total | -136.22 | -422.98 | -1307.39 | Right less billed. The causes overlap: in another order the lines shift a little, the totals do not |
| Rows posted to the ledger | Reversed | Posted | Tickets |   |
| Handheld sent the line twice | 104 | 0 | 49 |   |
| Failed run of 3/17 kept its rows | 132 | 0 | 48 |   |
| Ticket voided | 31 | 0 | 14 |   |
| Driver corrected the quantity | 16 | 7 | 16 |   |
| Tyler number typed without zeros | 49 | 149 | 52 |   |
| Came in after the month closed, dropped | 0 | 20 | 11 |   |
| Posted on the wrong day | 333 | 333 | 113 | 40 more, dated wrong within January and February, are left: the correction would be two rows on March 1 that cancel. Their rent is in the credits |
| Hand entry taken back | 15 | 1 |   |   |
| Total | 680 | 510 |   | Sheet 'Ledger corrections', 1,190 rows |
| Count of March 31 | Lines |   |   |   |
| Agrees | 58 |   |   | Counted = screen = books |
| Agrees now | 26 |   |   | Screen was wrong, the repaired books agree with the crew |
| Explained | 3 |   |   | Cradle counted as bottles; 1206 counted together with 1207 |
| Open | 3 |   |   | 1373 argon K, 1288 oxygen S, 1288 nitrogen K |
| Open points | Money |   |   | Who |
| G-52394, 2 oxygen S returned 2/18, account sent as 88. Looks like 1288 Arapaho Road. If so: March 14.88 lower and a February credit of 5.28 | -20.16 |   |   | Garland, from the signed ticket |
| D-40635, 4 argon K delivered 3/26, account sent as 1733. Looks like 1373 Regal Row. If so: March 6.24 higher | 6.24 |   |   | Dallas, from the signed ticket. The driver (HH-07) is back 4/7 |
| 1042 Oak Cliff: credits of 352.30 are more than the March rent of 82.95. The invoice comes to -269.35 | -269.35 |   |   | Nancy: refund it or leave it on the account |
| 1442 Buckner Mechanical: the customer's own cylinder was on the year-end count and billed January 1 to 27 | -7.02 |   |   | Nancy: credit it too? Not in the credits |
| 785 Rio Bravo: 2 oxygen S short on the ticket of 3/9, keyed as of 3/13 | -1.92 |   |   | Katherine and Nancy: date it 3/9? Not in March |
| 1288 Arapaho Road: 3 nitrogen K missing |   |   |   | Cylinder control with the customer |

**Sheet: March by customer**

| March invoice by customer |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| March rent plus the credits for January and February. The customer number is text: Tyler's 00417 and Dallas's 417 are different customers. |   |   |   |   |   |   |   |   |   |
| Branch | Account | Customer | Account status | March rent | January credit | February credit | Invoice total | This morning's draft | Rent against draft |
| Dallas | 548 | Ashford Iron Works |   | 247 | 0 | 0 | 247 | 246.98 | 0.02 |
| Dallas | 1173 | Ashford Surgical Center |   | 99.24 | 0 | 0 | 99.24 | 99.24 | 0 |
| Dallas | 873 | Ashford Welding |   | 182.26 | 0 | 0 | 182.26 | 206.19 | -23.93 |
| Dallas | 949 | Bluebonnet Auto Body |   | 226.92 | 0 | 0 | 226.92 | 217.8 | 9.12 |
| Dallas | 710 | Bonham Home Health |   | 41.99 | 0 | 0 | 41.99 | 55.59 | -13.6 |
| Dallas | 789 | Bonham Metal Products |   | 177.5 | 0 | 0 | 177.5 | 189.5 | -12 |
| Dallas | 180 | Bonham Sign Co. |   | 256.54 | 0 | 0 | 256.54 | 274.74 | -18.2 |
| Dallas | 1381 | Brookhollow Refrigeration |   | 275.94 | 0 | 0 | 275.94 | 254.1 | 21.84 |
| Dallas | 1442 | Buckner Mechanical |   | 132.82 | 0 | 0 | 132.82 | 132.82 | 0 |
| Dallas | 984 | Buckner Process Labs |   | 46.38 | 0 | 0 | 46.38 | 46.64 | -0.26 |
| Dallas | 1428 | Caddo Steel |   | 207.47 | 0 | 0 | 207.47 | 209.55 | -2.08 |
| Dallas | 1175 | Calloway Boiler &amp; Tank |   | 125.04 | -1.44 | -6.72 | 116.88 | 132.48 | -7.44 |
| Dallas | 1344 | Cartwright Metal Products |   | 85.56 | 0 | 0 | 85.56 | 46.92 | 38.64 |
| Dallas | 412 | Cedar Crest Fabrication |   | 180.04 | 0 | 0 | 180.04 | 222.24 | -42.2 |
| Dallas | 969 | Cedar Hill HVAC Service |   | 192.28 | 0 | 0 | 192.28 | 173.02 | 19.26 |
| Dallas | 583 | Cedar Hill Refrigeration |   | 289.61 | 0 | 0 | 289.61 | 305.81 | -16.2 |
| Dallas | 1075 | Cedar Hill Sign Co. |   | 334.41 | 0 | 0 | 334.41 | 342.81 | -8.4 |
| Dallas | 1207 | Commerce Street Rigging |   | 65.98 | 0 | 0 | 65.98 | 65.98 | 0 |
| Dallas | 1206 | Commerce Street Scenic |   | 113.54 | 0 | 0 | 113.54 | 113.54 | 0 |
| Dallas | 821 | Creekside Iron Works |   | 232.08 | 0 | 0 | 232.08 | 234.96 | -2.88 |
| Dallas | 848 | Creekside Steel |   | 284.95 | 0 | 0 | 284.95 | 286.83 | -1.88 |
| Dallas | 1411 | Dalworth Laboratories |   | 395.34 | 0 | 0 | 395.34 | 380.03 | 15.31 |
| Dallas | 565 | Duncan Manufacturing |   | 59.54 | 0 | 0 | 59.54 | 59.54 | 0 |
| Dallas | 1003 | Eastfield Auto Body |   | 177.82 | 0 | 0 | 177.82 | 189.09 | -11.27 |
| Dallas | 347 | Eastfield Mechanical |   | 183.7 | 0 | 0 | 183.7 | 183.7 | 0 |
| Dallas | 1481 | Elm Fork Analytical |   | 95.43 | 0 | 0 | 95.43 | 97.25 | -1.82 |
| Dallas | 541 | Farrell Muffler &amp; Brake |   | 137.21 | 0 | 0 | 137.21 | 149.49 | -12.28 |
| Dallas | 442 | Gillespie Metal Products |   | 461.49 | 0 | 0 | 461.49 | 470.73 | -9.24 |
| Dallas | 1328 | Grandview Laboratories |   | 451.97 | 0 | 0 | 451.97 | 454.06 | -2.09 |
| Dallas | 867 | Harlan Mechanical |   | 191.34 | 0 | 0 | 191.34 | 191.34 | 0 |
| Dallas | 893 | Harwood Steel Erectors |   | 184.23 | 0 | 0 | 184.23 | 167.31 | 16.92 |
| Dallas | 433 | Hickory Creek Equipment Rental |   | 433.13 | 0 | 0 | 433.13 | 452.93 | -19.8 |
| Dallas | 170 | Hollis Structural |   | 276.41 | 0 | 0 | 276.41 | 279.85 | -3.44 |
| Dallas | 175 | Hutchins Mechanical |   | 287.18 | 0 | 0 | 287.18 | 307.94 | -20.76 |
| Dallas | 321 | Italy Machine Works |   | 318.81 | 0 | 0 | 318.81 | 324.57 | -5.76 |
| Dallas | 1329 | Joshua Muffler &amp; Brake |   | 150.24 | 0 | 0 | 150.24 | 156 | -5.76 |
| Dallas | 1389 | Justin Muffler &amp; Brake |   | 98.92 | 0 | -5.22 | 93.7 | 136.12 | -37.2 |
| Dallas | 1031 | Kaufman Dialysis |   | 25.2 | 0 | 0 | 25.2 | 24.72 | 0.48 |
| Dallas | 1081 | Lakewood Plumbing Supply |   | 86.84 | 0 | 0 | 86.84 | 40.56 | 46.28 |
| Dallas | 529 | Lamar Street Auto Body | closed | 49.02 | 0 | 0 | 49.02 | 0 | 49.02 |
| Dallas | 1037 | Larkin Trailer Repair |   | 269.24 | 0 | 0 | 269.24 | 268.98 | 0.26 |
| Dallas | 1069 | Lemmon Home Health |   | 160.53 | 0 | 0 | 160.53 | 157.59 | 2.94 |
| Dallas | 1332 | Love Field Family Dental |   | 147 | 0 | 0 | 147 | 157.92 | -10.92 |
| Dallas | 851 | Mabank Refrigeration |   | 121.86 | 0 | 0 | 121.86 | 121.86 | 0 |
| Dallas | 562 | Mabank Structural |   | 110.63 | 0 | 0 | 110.63 | 118.05 | -7.42 |
| Dallas | 515 | Marsh Laboratories |   | 296.86 | 0 | 0 | 296.86 | 310.51 | -13.65 |
| Dallas | 162 | McKamy Boiler &amp; Tank |   | 209.07 | 0 | 0 | 209.07 | 201.94 | 7.13 |
| Dallas | 105 | McKamy Equipment Rental |   | 238.69 | 0 | 0 | 238.69 | 223.84 | 14.85 |
| Dallas | 238 | McKamy Muffler &amp; Brake |   | 201.55 | 0 | -1.05 | 200.5 | 221.71 | -20.16 |
| Dallas | 931 | Mockingbird Trailer Repair |   | 233.06 | 0 | 0 | 233.06 | 243.57 | -10.51 |
| Dallas | 181 | Mountain Creek Manufacturing |   | 92.56 | 0 | 0 | 92.56 | 92.56 | 0 |
| Dallas | 578 | Mountain Creek Muffler &amp; Brake |   | 160.49 | 0 | 0 | 160.49 | 162.33 | -1.84 |
| Dallas | 1114 | Nolan Trailer Repair |   | 45.24 | 0 | 0 | 45.24 | 45.24 | 0 |
| Dallas | 1042 | Oak Cliff Regional Surgical Center |   | 82.95 | -213.78 | -138.52 | -269.35 | 309.12 | -226.17 |
| Dallas | 1450 | Pioneer Boiler &amp; Tank |   | 237.12 | 0 | 0 | 237.12 | 186.68 | 50.44 |
| Dallas | 202 | Ranger Muffler &amp; Brake |   | 207.32 | 0 | 0 | 207.32 | 213.32 | -6 |
| Dallas | 1373 | Regal Row Stainless |   | 137.02 | 0 | 0 | 137.02 | 137.02 | 0 |

… (201 more rows in the original file)

**Sheet: March rent**

| March rent by customer and gas group |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| New draft next to the draft of April 2, 7:48 am. Cylinder-days are after leases. The last column splits the change by cause, in the order the causes are listed on the Summary. |   |   |   |   |   |   |   |   |   |   |
| Branch | Account | Customer | Gas group | Code | Cylinder-days | March rent | Cylinder-days, morning draft | Rent, morning draft | Change | Where the change comes from |
| Dallas | 548 | Ashford Iron Works | Oxygen | OXY | 897 | 215.28 | 898 | 215.52 | -0.24 | wrong day -0.24 |
| Dallas | 548 | Ashford Iron Works | 75/25 | MIX | 122 | 31.72 | 121 | 31.46 | 0.26 | wrong day +0.26 |
| Dallas | 1173 | Ashford Surgical Center | Nitrogen | NIT | 289 | 57.8 | 289 | 57.8 | 0 |   |
| Dallas | 1173 | Ashford Surgical Center | Medical oxygen | MED | 259 | 41.44 | 259 | 41.44 | 0 |   |
| Dallas | 873 | Ashford Welding | Acetylene | ACET | 236 | 54.28 | 219 | 50.37 | 3.91 | failed run of 3/17 posted twice +3.68; wrong day +0.23 |
| Dallas | 873 | Ashford Welding | 75/25 | MIX | 406 | 85.26 | 502 | 105.42 | -20.16 | failed run of 3/17 posted twice -20.16 |
| Dallas | 873 | Ashford Welding | Nitrogen | NIT | 178 | 42.72 | 210 | 50.4 | -7.68 | failed run of 3/17 posted twice -7.68 |
| Dallas | 949 | Bluebonnet Auto Body | Oxygen | OXY | 731 | 175.44 | 693 | 166.32 | 9.12 | quantity corrected by driver +9.12 |
| Dallas | 949 | Bluebonnet Auto Body | Argon | ARG | 198 | 51.48 | 198 | 51.48 | 0 |   |
| Dallas | 710 | Bonham Home Health | Medical oxygen | MED | 247 | 41.99 | 327 | 55.59 | -13.6 | line sent twice -9.86; hand entries taken back -4.76; wrong day +1.02 |
| Dallas | 789 | Bonham Metal Products | Acetylene | ACET | 480 | 147.6 | 486 | 160.38 | -12.78 | wrong day -1.98; month-end rate used for all days -10.80 |
| Dallas | 789 | Bonham Metal Products | Argon | ARG | 115 | 29.9 | 112 | 29.12 | 0.78 | wrong day +0.78 |
| Dallas | 180 | Bonham Sign Co. | Oxygen | OXY | 84 | 20.16 | 82 | 19.68 | 0.48 | line sent twice +0.48 |
| Dallas | 180 | Bonham Sign Co. | Acetylene | ACET | 132 | 40.56 | 132 | 43.56 | -3 | month-end rate used for all days -3.00 |
| Dallas | 180 | Bonham Sign Co. | Helium | HEL | 470 | 195.82 | 470 | 211.5 | -15.68 | month-end rate used for all days -15.68 |
| Dallas | 1381 | Brookhollow Refrigeration | Oxygen | OXY | 373 | 89.52 | 373 | 89.52 | 0 |   |
| Dallas | 1381 | Brookhollow Refrigeration | 75/25 | MIX | 717 | 186.42 | 633 | 164.58 | 21.84 | line sent twice +21.06; wrong day +0.78 |
| Dallas | 1442 | Buckner Mechanical | Argon | ARG | 422 | 109.72 | 422 | 109.72 | 0 |   |
| Dallas | 1442 | Buckner Mechanical | CO2 | CO2 | 105 | 23.1 | 105 | 23.1 | 0 |   |
| Dallas | 984 | Buckner Process Labs | Argon | ARG | 92 | 23.92 | 93 | 24.18 | -0.26 | wrong day -0.26 |
| Dallas | 984 | Buckner Process Labs | Nitrogen | NIT | 45 | 10.8 | 45 | 10.8 | 0 |   |
| Dallas | 984 | Buckner Process Labs | CO2 | CO2 | 53 | 11.66 | 53 | 11.66 | 0 |   |
| Dallas | 1428 | Caddo Steel | Oxygen | OXY | 292 | 70.08 | 291 | 69.84 | 0.24 | wrong day +0.24 |
| Dallas | 1428 | Caddo Steel | Acetylene | ACET | 135 | 42.23 | 135 | 44.55 | -2.32 | month-end rate used for all days -2.32 |
| Dallas | 1428 | Caddo Steel | Argon | ARG | 186 | 48.36 | 186 | 48.36 | 0 |   |
| Dallas | 1428 | Caddo Steel | 75/25 | MIX | 180 | 46.8 | 180 | 46.8 | 0 |   |
| Dallas | 1175 | Calloway Boiler &amp; Tank | Oxygen | OXY | 521 | 125.04 | 552 | 132.48 | -7.44 | late ticket -7.44 |
| Dallas | 1344 | Cartwright Metal Products | Acetylene | ACET | 168 | 42 | 112 | 28 | 14 | line sent twice +14.00 |
| Dallas | 1344 | Cartwright Metal Products | 75/25 | MIX | 198 | 43.56 | 86 | 18.92 | 24.64 | line sent twice +24.64 |
| Dallas | 412 | Cedar Crest Fabrication | Oxygen | OXY | 310 | 74.4 | 310 | 74.4 | 0 |   |
| Dallas | 412 | Cedar Crest Fabrication | Acetylene | ACET | 340 | 105.64 | 448 | 147.84 | -42.2 | line sent twice -35.64; month-end rate used for all days -6.56 |
| Dallas | 969 | Cedar Hill HVAC Service | Oxygen | OXY | 280 | 67.2 | 240 | 57.6 | 9.6 | line sent twice +10.08; wrong day -0.48 |
| Dallas | 969 | Cedar Hill HVAC Service | 75/25 | MIX | 326 | 84.76 | 287 | 74.62 | 10.14 | line sent twice +29.12; hand entries taken back -18.72; wrong day -0.26 |
| Dallas | 969 | Cedar Hill HVAC Service | Nitrogen | NIT | 168 | 40.32 | 170 | 40.8 | -0.48 | wrong day -0.48 |
| Dallas | 583 | Cedar Hill Refrigeration | Acetylene | ACET | 829 | 257.37 | 829 | 273.57 | -16.2 | month-end rate used for all days -16.20 |
| Dallas | 583 | Cedar Hill Refrigeration | 75/25 | MIX | 124 | 32.24 | 124 | 32.24 | 0 |   |
| Dallas | 1075 | Cedar Hill Sign Co. | Oxygen | OXY | 613 | 147.12 | 615 | 147.6 | -0.48 | wrong day -0.48 |
| Dallas | 1075 | Cedar Hill Sign Co. | Acetylene | ACET | 457 | 142.89 | 457 | 150.81 | -7.92 | month-end rate used for all days -7.92 |
| Dallas | 1075 | Cedar Hill Sign Co. | Nitrogen | NIT | 185 | 44.4 | 185 | 44.4 | 0 |   |
| Dallas | 1207 | Commerce Street Rigging | Oxygen | OXY | 107 | 25.68 | 107 | 25.68 | 0 |   |
| Dallas | 1207 | Commerce Street Rigging | Argon | ARG | 155 | 40.3 | 155 | 40.3 | 0 |   |
| Dallas | 1206 | Commerce Street Scenic | Oxygen | OXY | 186 | 44.64 | 186 | 44.64 | 0 |   |
| Dallas | 1206 | Commerce Street Scenic | Argon | ARG | 265 | 68.9 | 265 | 68.9 | 0 |   |
| Dallas | 821 | Creekside Iron Works | Oxygen | OXY | 337 | 80.88 | 363 | 87.12 | -6.24 | line sent twice -2.40; failed run of 3/17 posted twice -3.84 |
| Dallas | 821 | Creekside Iron Works | 75/25 | MIX | 720 | 151.2 | 704 | 147.84 | 3.36 | failed run of 3/17 posted twice +3.36 |
| Dallas | 848 | Creekside Steel | Acetylene | ACET | 601 | 185.89 | 569 | 187.77 | -1.88 | failed run of 3/17 posted twice +10.56; month-end rate used for all days -12.44 |
| Dallas | 848 | Creekside Steel | 75/25 | MIX | 381 | 99.06 | 381 | 99.06 | 0 |   |
| Dallas | 1411 | Dalworth Laboratories | Argon | ARG | 286 | 74.36 | 286 | 74.36 | 0 |   |
| Dallas | 1411 | Dalworth Laboratories | Nitrogen | NIT | 1118 | 268.32 | 1118 | 268.32 | 0 |   |
| Dallas | 1411 | Dalworth Laboratories | Helium | HEL | 129 | 52.66 | 83 | 37.35 | 15.31 | line sent twice +20.70; month-end rate used for all days -5.39 |
| Dallas | 565 | Duncan Manufacturing | Argon | ARG | 127 | 33.02 | 127 | 33.02 | 0 |   |
| Dallas | 565 | Duncan Manufacturing | 75/25 | MIX | 102 | 26.52 | 102 | 26.52 | 0 |   |
| Dallas | 1003 | Eastfield Auto Body | Acetylene | ACET | 574 | 177.82 | 573 | 189.09 | -11.27 | wrong day +0.33; month-end rate used for all days -11.60 |
| Dallas | 347 | Eastfield Mechanical | Oxygen | OXY | 495 | 118.8 | 495 | 118.8 | 0 |   |
| Dallas | 347 | Eastfield Mechanical | CO2 | CO2 | 295 | 64.9 | 295 | 64.9 | 0 |   |
| Dallas | 1481 | Elm Fork Analytical | Argon | ARG | 181 | 47.06 | 181 | 47.06 | 0 |   |
| Dallas | 1481 | Elm Fork Analytical | Nitrogen | NIT | 106 | 25.44 | 106 | 25.44 | 0 |   |

… (504 more rows in the original file)

**Sheet: Credits**

| Credits due for January and February |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Goes on the March invoice, one line per customer per month, all gas groups netted, each month on its own, less what was already credited. |   |   |   |   |   |   |   |   |
| Month | Account | Customer | Branch | Invoiced | Should have been | Already credited | Credit due | Why |
| January | 1175 | Calloway Boiler &amp; Tank | Dallas | 125.28 | 123.84 | 0 | 1.44 | late ticket -1.44 |
| January | 1042 | Oak Cliff Regional Surgical Center | Dallas | 284.34 | 70.56 | 0 | 213.78 | second lease -213.78 |
| January | 928 | Seagoville Welding | Dallas | 124.32 | 122.4 | 0 | 1.92 | late ticket -1.92 |
| January | 609 | Harmon Sign Co. | Fort Worth | 135.14 | 133.4 | 0 | 1.74 | quantity corrected by driver -1.74 |
| January | 1041 | Chisholm Dialysis | Garland | 41.37 | 40.11 | 0 | 1.26 | late ticket -1.26 |
| January | 971 | Elm Fork Rehabilitation Hospital | Garland | 150.95 | 148.1 | 0 | 2.85 | voided ticket -2.85 |
| February | 1175 | Calloway Boiler &amp; Tank | Dallas | 83.28 | 76.56 | 0 | 6.72 | late ticket -6.72 |
| February | 1389 | Justin Muffler &amp; Brake | Dallas | 121.58 | 116.36 | 0 | 5.22 | line sent twice -3.14; hand entries taken back -2.08 |
| February | 238 | McKamy Muffler &amp; Brake | Dallas | 163.75 | 162.7 | 0 | 1.05 | Tyler number without zeros -1.05 |
| February | 1042 | Oak Cliff Regional Surgical Center | Dallas | 270.48 | 70.56 | 61.4 | 138.52 | second lease -199.92. Already credited: CM-0219 |
| February | 1225 | Reunion Analytical | Dallas | 645.9 | 336.2 | 0 | 309.7 | second lease -309.70 |
| February | 928 | Seagoville Welding | Dallas | 148.08 | 121.2 | 0 | 26.88 | late ticket -26.88 |
| February | 1153 | Shady Grove Refrigeration | Dallas | 83.42 | 77.48 | 0 | 5.94 | month-end rate used for all days -5.94 |
| February | 417 | Trinity Forge &amp; Ornamental | Dallas | 56.44 | 51.24 | 0 | 5.2 | Tyler number without zeros -5.20 |
| February | 990 | Crandall Structural | Fort Worth | 51.18 | 50.94 | 0 | 0.24 | line sent twice -0.24 |
| February | 609 | Harmon Sign Co. | Fort Worth | 119.19 | 102.95 | 0 | 16.24 | quantity corrected by driver -16.24 |
| February | 1041 | Chisholm Dialysis | Garland | 39.06 | 27.3 | 0 | 11.76 | late ticket -11.76 |
| February | 971 | Elm Fork Rehabilitation Hospital | Garland | 151.57 | 146.25 | 0 | 5.32 | voided ticket -5.32 |
| February | 1143 | Keller Manufacturing | Garland | 78.54 | 74.36 | 0 | 4.18 | voided ticket -4.18 |
| February | 661 | Red Oak Boiler &amp; Tank | Waxahachie | 220.64 | 207.64 | 0 | 13 | late ticket -13.00 |
| February | 00905 | Jacksonville Steel | Tyler | 71.78 | 71.66 | 0 | 0.12 | Tyler number without zeros -0.12 |
| February | 00991 | Troup Plumbing Supply | Tyler | 424.14 | 421.26 | 0 | 2.88 | Tyler number without zeros -2.88 |
| February | 00342 | Winona Sign Co. | Tyler | 255.74 | 255.26 | 0 | 0.48 | Tyler number without zeros -0.48 |
| February | 00734 | Winona Veterinary Hospital | Tyler | 196.94 | 196.4 | 0 | 0.54 | Tyler number without zeros -0.54 |
| February | 216 | Upper Valley Plumbing Supply | El Paso | 71.43 | 64.14 | 0 | 7.29 | quantity corrected by driver -7.29 |
| Total |   |   |   | 4114.54 | 3268.87 | 61.4 | 784.27 |   |

**Sheet: Not billed back**

| Billed too little in January and February |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The list Nancy asked for. Nothing on it goes to a customer. |   |   |   |   |   |   |   |
| Month | Account | Customer | Branch | Invoiced | Should have been | Short | Why |
| January | 105 | McKamy Equipment Rental | Dallas | 206.54 | 221.36 | 14.82 | voided ticket +14.82 |
| January | 297 | Second Avenue Iron | Dallas | 0 | 33.39 | 33.39 | closed account left out +33.39 |
| January | 1404 | Tarrant Muffler &amp; Brake | Dallas | 254.58 | 260.09 | 5.51 | quantity corrected by driver +5.51 |
| January | 1461 | Saddlebrook Plumbing Supply | Fort Worth | 245.66 | 253.98 | 8.32 | quantity corrected by driver +8.32 |
| January | 409 | Davenport HVAC Service | Waxahachie | 62.64 | 66.41 | 3.77 | quantity corrected by driver +3.77 |
| January | 00599 | Troup Iron Works | Tyler | 244.36 | 248.68 | 4.32 | voided ticket +4.32 |
| January | 1046 | Mesilla Dialysis | El Paso | 174.59 | 176.69 | 2.1 | wrong day +2.10 |
| January | 712 | Rio Bravo Home Health | El Paso | 419.92 | 423.78 | 3.86 | wrong day +3.86 |
| January | 802 | Sunland Veterinary Hospital | El Paso | 161.4 | 172.08 | 10.68 | wrong day +10.68 |
| February | 162 | McKamy Boiler &amp; Tank | Dallas | 193.2 | 197.11 | 3.91 | voided ticket +3.91 |
| February | 105 | McKamy Equipment Rental | Dallas | 179.1 | 200.94 | 21.84 | voided ticket +21.84 |
| February | 1404 | Tarrant Muffler &amp; Brake | Dallas | 219.26 | 227.38 | 8.12 | quantity corrected by driver +8.12 |
| February | 846 | Handley Drive Muffler | Fort Worth | 0 | 49.88 | 49.88 | closed account left out +49.88 |
| February | 1461 | Saddlebrook Plumbing Supply | Fort Worth | 231.36 | 256 | 24.64 | quantity corrected by driver +24.16; late ticket +0.48 |
| February | 494 | Turtle Creek Surgical Center | Fort Worth | 55.08 | 56.1 | 1.02 | line sent twice +1.02 |
| February | 1272 | Ennis Muffler &amp; Brake | Garland | 114.16 | 119.92 | 5.76 | late ticket +5.76 |
| February | 905 | Justin Equipment Rental | Garland | 146.87 | 146.99 | 0.12 | Tyler number without zeros +0.12 |
| February | 1076 | Lemmon Welding | Garland | 229.1 | 230.26 | 1.16 | late ticket +1.16 |
| February | 1268 | Rylie Trailer Repair | Garland | 164.84 | 165.88 | 1.04 | quantity corrected by driver +1.04 |
| February | 409 | Davenport HVAC Service | Waxahachie | 57.42 | 65.54 | 8.12 | quantity corrected by driver +8.12 |
| February | 762 | Roper Auto Body | Waxahachie | 141.8 | 142.34 | 0.54 | late ticket +0.54 |
| February | 1405 | Sunnyvale Ornamental Iron | Waxahachie | 108.04 | 108.28 | 0.24 | late ticket +0.24 |
| February | 00826 | Azalea Welding | Tyler | 157.92 | 159.12 | 1.2 | Tyler number without zeros +1.20 |
| February | 00417 | Neches Valley Pipe &amp; Weld | Tyler | 112 | 117.2 | 5.2 | Tyler number without zeros +5.20 |
| February | 01190 | Overton Auto Body | Tyler | 224.64 | 235.04 | 10.4 | Tyler number without zeros +10.40 |
| February | 00366 | Overton Fabrication | Tyler | 64.31 | 65.18 | 0.87 | Tyler number without zeros +0.87 |
| February | 00238 | Overton Veterinary Hospital | Tyler | 129.96 | 131.01 | 1.05 | Tyler number without zeros +1.05 |
| February | 00599 | Troup Iron Works | Tyler | 219.44 | 232.88 | 13.44 | voided ticket +13.44 |
| February | 00910 | Van Zandt Steel | Tyler | 153.37 | 162.57 | 9.2 | Tyler number without zeros +9.20 |
| February | 00959 | Whitehouse Pipe Services | Tyler | 210.25 | 216.61 | 6.36 | Tyler number without zeros +6.36 |
| February | 01391 | Whitehouse Refrigeration | Tyler | 69.3 | 69.39 | 0.09 | Tyler number without zeros +0.09 |
| February | 1046 | Mesilla Dialysis | El Paso | 319.64 | 329.3 | 9.66 | wrong day +9.66 |
| February | 712 | Rio Bravo Home Health | El Paso | 396.4 | 399.97 | 3.57 | wrong day +3.57 |
| February | 1089 | Sunland Home Health | El Paso | 57.54 | 59.64 | 2.1 | wrong day +2.10 |
| February | 802 | Sunland Veterinary Hospital | El Paso | 432.36 | 438.9 | 6.54 | wrong day +6.54 |
| February | 432 | Zaragoza Fabrication | El Paso | 83.04 | 86.67 | 3.63 | line sent twice +3.00; late ticket +0.63 |
| Total |   |   |   | 6240.09 | 6526.56 | 286.47 |   |

**Sheet: Ledger corrections**

| Every row posted to the ledger by the repair |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REV takes back the row in 'Reverses'. MOVE and ADJ are the right entry. Corrections for January and February are dated March 1, the first open day (OPS-114 section 7). Dates are YYYY-MM-DD, as in CylTrack. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ledger row | Type | Reason | Ticket | Account | Customer | Item | Date | Qty | Reverses | Dated | Posted by | Why |
| 11004 | REV | Ticket voided | D-39413 | 105 | McKamy Equipment Rental | AR-S | 2026-03-01 | 3 | 1796 | 2026-01-13 | nightly | Ticket D-39413 was voided |
| 11005 | REV | Driver corrected the quantity | D-39424 | 1404 | Tarrant Muffler &amp; Brake | AC-4 | 2026-03-01 | -6 | 1959 | 2026-01-13 | nightly | Driver corrected 6 to 7 on D-39424 |
| 11006 | MOVE | Driver corrected the quantity | D-39424 | 1404 | Tarrant Muffler &amp; Brake | AC-4 | 2026-03-01 | 7 |   |   |   | D-39424 as it should be, for ledger 1959. Scanned 2026-01-13, month closed. |
| 11007 | REV | Driver corrected the quantity | F-30851 | 1461 | Saddlebrook Plumbing Supply | AR-K | 2026-03-01 | 5 | 2415 | 2026-01-16 | nightly | Driver corrected 5 to 3 on F-30851 |
| 11008 | MOVE | Driver corrected the quantity | F-30851 | 1461 | Saddlebrook Plumbing Supply | AR-K | 2026-03-01 | -3 |   |   |   | F-30851 as it should be, for ledger 2415. Scanned 2026-01-16, month closed. |
| 11009 | REV | Ticket voided | G-52180 | 971 | Elm Fork Rehabilitation Hospital | NI-K | 2026-03-01 | -1 | 2459 | 2026-01-17 | nightly | Ticket G-52180 was voided |
| 11010 | REV | Ticket voided | G-52180 | 971 | Elm Fork Rehabilitation Hospital | NI-K | 2026-03-01 | 2 | 2460 | 2026-01-17 | nightly | Ticket G-52180 was voided |
| 11011 | REV | Ticket voided | G-52180 | 971 | Elm Fork Rehabilitation Hospital | MO-E | 2026-03-01 | -1 | 2461 | 2026-01-17 | nightly | Ticket G-52180 was voided |
| 11012 | REV | Ticket voided | G-52180 | 971 | Elm Fork Rehabilitation Hospital | CO-50 | 2026-03-01 | -1 | 2462 | 2026-01-17 | nightly | Ticket G-52180 was voided |
| 11013 | REV | Driver corrected the quantity | W-50725 | 409 | Davenport HVAC Service | AC-MC | 2026-03-01 | 4 | 2537 | 2026-01-19 | nightly | Driver corrected 4 to 3 on W-50725 |
| 11014 | MOVE | Driver corrected the quantity | W-50725 | 409 | Davenport HVAC Service | AC-MC | 2026-03-01 | -3 |   |   |   | W-50725 as it should be, for ledger 2537. Scanned 2026-01-19, month closed. |
| 11015 | REV | Ticket voided | T-43145 | 00599 | Troup Iron Works | CO-50 | 2026-03-01 | -1 | 3056 | 2026-01-23 | nightly | Ticket T-43145 was voided |
| 11016 | REV | Ticket voided | T-43145 | 00599 | Troup Iron Works | CO-50 | 2026-03-01 | 2 | 3057 | 2026-01-23 | nightly | Ticket T-43145 was voided |
| 11017 | REV | Ticket voided | T-43145 | 00599 | Troup Iron Works | MX-S | 2026-03-01 | -2 | 3058 | 2026-01-23 | nightly | Ticket T-43145 was voided |
| 11018 | REV | Ticket voided | T-43145 | 00599 | Troup Iron Works | MX-S | 2026-03-01 | 3 | 3059 | 2026-01-23 | nightly | Ticket T-43145 was voided |
| 11019 | REV | Driver corrected the quantity | F-30990 | 609 | Harmon Sign Co. | AC-4 | 2026-03-01 | -7 | 3713 | 2026-01-29 | nightly | Driver corrected 7 to 5 on F-30990 |
| 11020 | MOVE | Driver corrected the quantity | F-30990 | 609 | Harmon Sign Co. | AC-4 | 2026-03-01 | 5 |   |   |   | F-30990 as it should be, for ledger 3713. Scanned 2026-01-29, month closed. |
| 11021 | REV | Driver corrected the quantity | E-28688 | 216 | Upper Valley Plumbing Supply | AC-4 | 2026-03-01 | 2 | 4015 | 2026-02-02 | nightly | Driver corrected 2 to 3 on E-28688 |
| 11022 | MOVE | Driver corrected the quantity | E-28688 | 216 | Upper Valley Plumbing Supply | AC-4 | 2026-03-01 | -3 |   |   |   | E-28688 as it should be, for ledger 4015. Scanned 2026-02-02, month closed. |
| 11023 | MOVE | Came in after the month closed, dropped | D-39640 | 1175 | Calloway Boiler &amp; Tank | OX-S | 2026-03-01 | 2 |   |   |   | D-39640 came in after the month closed and was dropped. Scanned 2026-01-26, month closed. |
| 11024 | MOVE | Came in after the month closed, dropped | D-39640 | 1175 | Calloway Boiler &amp; Tank | OX-S | 2026-03-01 | -3 |   |   |   | D-39640 came in after the month closed and was dropped. Scanned 2026-01-26, month closed. |
| 11025 | MOVE | Came in after the month closed, dropped | G-52249 | 1041 | Chisholm Dialysis | MO-H | 2026-03-01 | -2 |   |   |   | G-52249 came in after the month closed and was dropped. Scanned 2026-01-29, month closed. |
| 11026 | MOVE | Came in after the month closed, dropped | D-39738 | 928 | Seagoville Welding | OX-K | 2026-03-01 | -4 |   |   |   | D-39738 came in after the month closed and was dropped. Scanned 2026-01-30, month closed. |
| 11027 | MOVE | Came in after the month closed, dropped | D-39694 | 401 | Skillman Mechanical | AR-K | 2026-03-01 | 4 |   |   |   | D-39694 came in after the month closed and was dropped. Scanned 2026-01-29, month closed. |
| 11028 | MOVE | Came in after the month closed, dropped | D-39694 | 401 | Skillman Mechanical | AR-K | 2026-03-01 | -4 |   |   |   | D-39694 came in after the month closed and was dropped. Scanned 2026-01-29, month closed. |
| 11029 | REV | Driver corrected the quantity | F-31104 | 1461 | Saddlebrook Plumbing Supply | OX-S | 2026-03-01 | -4 | 4819 | 2026-02-09 | nightly | Driver corrected 4 to 6 on F-31104 |
| 11030 | MOVE | Driver corrected the quantity | F-31104 | 1461 | Saddlebrook Plumbing Supply | OX-S | 2026-03-01 | 6 |   |   |   | F-31104 as it should be, for ledger 4819. Scanned 2026-02-09, month closed. |
| 11031 | REV | Ticket voided | G-52335 | 1143 | Keller Manufacturing | AR-K | 2026-03-01 | -1 | 4960 | 2026-02-10 | nightly | Ticket G-52335 was voided |
| 11032 | REV | Ticket voided | D-39939 | 162 | McKamy Boiler &amp; Tank | AC-5 | 2026-03-01 | -3 | 5272 | 2026-02-12 | nightly | Ticket D-39939 was voided |
| 11033 | REV | Ticket voided | D-39939 | 162 | McKamy Boiler &amp; Tank | AC-5 | 2026-03-01 | 4 | 5273 | 2026-02-12 | nightly | Ticket D-39939 was voided |
| 11034 | REV | Tyler number typed without zeros | T-43293 | 905 | Justin Equipment Rental | OX-K | 2026-03-01 | -6 | 6423 | 2026-02-23 | nightly | Tyler ticket T-43293, account typed without zeros; belongs to 00905 |
| 11035 | MOVE | Tyler number typed without zeros | T-43293 | 00905 | Jacksonville Steel | OX-K | 2026-03-01 | 6 |   |   |   | T-43293 as it should be, for ledger 6423. Scanned 2026-02-23, month closed. |
| 11036 | REV | Tyler number typed without zeros | T-43293 | 905 | Justin Equipment Rental | OX-K | 2026-03-01 | 7 | 6424 | 2026-02-23 | nightly | Tyler ticket T-43293, account typed without zeros; belongs to 00905 |
| 11037 | MOVE | Tyler number typed without zeros | T-43293 | 00905 | Jacksonville Steel | OX-K | 2026-03-01 | -7 |   |   |   | T-43293 as it should be, for ledger 6424. Scanned 2026-02-23, month closed. |
| 11038 | REV | Tyler number typed without zeros | T-43293 | 905 | Justin Equipment Rental | CO-50 | 2026-03-01 | -2 | 6425 | 2026-02-23 | nightly | Tyler ticket T-43293, account typed without zeros; belongs to 00905 |
| 11039 | MOVE | Tyler number typed without zeros | T-43293 | 00905 | Jacksonville Steel | CO-50 | 2026-03-01 | 2 |   |   |   | T-43293 as it should be, for ledger 6425. Scanned 2026-02-23, month closed. |
| 11040 | REV | Tyler number typed without zeros | T-43293 | 905 | Justin Equipment Rental | CO-50 | 2026-03-01 | 1 | 6426 | 2026-02-23 | nightly | Tyler ticket T-43293, account typed without zeros; belongs to 00905 |
| 11041 | MOVE | Tyler number typed without zeros | T-43293 | 00905 | Jacksonville Steel | CO-50 | 2026-03-01 | -1 |   |   |   | T-43293 as it should be, for ledger 6426. Scanned 2026-02-23, month closed. |
| 11042 | MOVE | Tyler number typed without zeros | T-43297 | 00159 | Jacksonville Refrigeration | AC-5 | 2026-03-01 | 1 |   |   |   | T-43297 was sent as 159 and never posted. Scanned 2026-02-23, month closed. |
| 11043 | MOVE | Tyler number typed without zeros | T-43297 | 00159 | Jacksonville Refrigeration | AC-5 | 2026-03-01 | -1 |   |   |   | T-43297 was sent as 159 and never posted. Scanned 2026-02-23, month closed. |
| 11044 | MOVE | Tyler number typed without zeros | T-43299 | 00959 | Whitehouse Pipe Services | OX-S | 2026-03-01 | 7 |   |   |   | T-43299 was sent as 959 and never posted. Scanned 2026-02-23, month closed. |
| 11045 | MOVE | Tyler number typed without zeros | T-43299 | 00959 | Whitehouse Pipe Services | OX-S | 2026-03-01 | -5 |   |   |   | T-43299 was sent as 959 and never posted. Scanned 2026-02-23, month closed. |
| 11046 | MOVE | Tyler number typed without zeros | T-43299 | 00959 | Whitehouse Pipe Services | AC-5 | 2026-03-01 | 2 |   |   |   | T-43299 was sent as 959 and never posted. Scanned 2026-02-23, month closed. |
| 11047 | MOVE | Tyler number typed without zeros | T-43299 | 00959 | Whitehouse Pipe Services | AC-MC | 2026-03-01 | 2 |   |   |   | T-43299 was sent as 959 and never posted. Scanned 2026-02-23, month closed. |
| 11048 | MOVE | Tyler number typed without zeros | T-43299 | 00959 | Whitehouse Pipe Services | AC-MC | 2026-03-01 | -2 |   |   |   | T-43299 was sent as 959 and never posted. Scanned 2026-02-23, month closed. |
| 11049 | MOVE | Tyler number typed without zeros | T-43301 | 00826 | Azalea Welding | OX-S | 2026-03-01 | 2 |   |   |   | T-43301 was sent as 826 and never posted. Scanned 2026-02-24, month closed. |
| 11050 | MOVE | Tyler number typed without zeros | T-43301 | 00826 | Azalea Welding | OX-S | 2026-03-01 | -1 |   |   |   | T-43301 was sent as 826 and never posted. Scanned 2026-02-24, month closed. |
| 11051 | REV | Tyler number typed without zeros | T-43302 | 238 | McKamy Muffler &amp; Brake | MO-H | 2026-03-01 | -1 | 6534 | 2026-02-24 | nightly | Tyler ticket T-43302, account typed without zeros; belongs to 00238 |
| 11052 | MOVE | Tyler number typed without zeros | T-43302 | 00238 | Overton Veterinary Hospital | MO-H | 2026-03-01 | 1 |   |   |   | T-43302 as it should be, for ledger 6534. Scanned 2026-02-24, month closed. |
| 11053 | REV | Tyler number typed without zeros | T-43302 | 238 | McKamy Muffler &amp; Brake | MO-H | 2026-03-01 | 2 | 6535 | 2026-02-24 | nightly | Tyler ticket T-43302, account typed without zeros; belongs to 00238 |
| 11054 | MOVE | Tyler number typed without zeros | T-43302 | 00238 | Overton Veterinary Hospital | MO-H | 2026-03-01 | -2 |   |   |   | T-43302 as it should be, for ledger 6535. Scanned 2026-02-24, month closed. |
| 11055 | REV | Tyler number typed without zeros | T-43302 | 238 | McKamy Muffler &amp; Brake | MO-E | 2026-03-01 | -2 | 6536 | 2026-02-24 | nightly | Tyler ticket T-43302, account typed without zeros; belongs to 00238 |
| 11056 | MOVE | Tyler number typed without zeros | T-43302 | 00238 | Overton Veterinary Hospital | MO-E | 2026-03-01 | 2 |   |   |   | T-43302 as it should be, for ledger 6536. Scanned 2026-02-24, month closed. |
| 11057 | REV | Handheld sent the line twice | D-40104 | 1389 | Justin Muffler &amp; Brake | OX-S | 2026-03-01 | -1 | 6557 | 2026-02-24 | nightly | Handheld sent D-40104 counter 252 again; this is the extra copy |
| 11058 | REV | Handheld sent the line twice | D-40104 | 1389 | Justin Muffler &amp; Brake | NI-K | 2026-03-01 | -2 | 6579 | 2026-02-24 | nightly | Handheld sent D-40104 counter 254 again; this is the extra copy |
| 11059 | REV | Handheld sent the line twice | D-40104 | 1389 | Justin Muffler &amp; Brake | NI-K | 2026-03-01 | -2 | 6585 | 2026-02-24 | nightly | Handheld sent D-40104 counter 254 again; this is the extra copy |
| 11060 | MOVE | Tyler number typed without zeros | T-43305 | 01190 | Overton Auto Body | MX-S | 2026-03-01 | 8 |   |   |   | T-43305 was sent as 1190 and never posted. Scanned 2026-02-24, month closed. |

… (1,133 more rows in the original file)

**Sheet: Hand entries**

| The 25 entries people keyed, read one by one |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| An entry that took off a double has to go once the double itself is reversed, or the cylinders come off twice. Four were wrong when they were keyed: ledger 7985, 8756, 9156 and 9318. |   |   |   |   |   |   |   |   |   |
| Ledger row | Keyed | By | Account | Customer | Item | Qty | Note as keyed | Result | Why |
| 2106 | 2026-01-15 | mevans | 1000 | Buckner Pipe Services | AR-S | -1 | LD 2264 lost, billed replacement | Stays | Lost, form LD 2264 |
| 3489 | 2026-01-28 | mevans | 1442 | Buckner Mechanical | AR-S | -1 | cust-owned, loaded in error at YE | Stays | Kept as keyed. The cylinder was the customer's own from the start, so January 1 to 27 billed one too many: \$7.02. See Summary, open points |
| 4322 | 2026-02-04 | bmendoza | 610 | Lakewood Boiler &amp; Tank | NI-K | -2 | LD 2271 fire damage, billed | Stays | Fire damage, form LD 2271 |
| 6192 | 2026-02-20 | mevans | 1137 | Walnut Hill Mechanical | AC-4 | -1 | LD 2279 lost at jobsite | Stays | Lost, form LD 2279 |
| 6930 | 2026-02-27 | mevans | 1389 | Justin Muffler &amp; Brake | AR-S | 4 | dbl post D-40104 | Reversed | Hand entry took off the double on D-40104; the double itself is now reversed |
| 7983 | 2026-03-09 | mevans | 178 | Seagoville Sign Co. | AC-MC | -7 | tkt D-40272 doubled per driver | Reversed | Hand entry took off the double on D-40272; the double itself is now reversed |
| 7984 | 2026-03-09 | bmendoza | 1031 | Kaufman Dialysis | NI-K | -1 | LD 2286 lost, billed replacement | Stays | Lost, form LD 2286 |
| 7985 | 2026-03-09 | mevans | 1450 | Pioneer Boiler &amp; Tank | MX-S | -6 | posted twice tkt D-40239 | Reversed | Both MX-S lines of D-40239 were doubled (+6 and -6), net nothing, so this -6 took off six he has; the doubles are now reversed |
| 8330 | 2026-03-11 | bmendoza | 00991 | Troup Plumbing Supply | OX-K | -3 | xfer to 961 | Stays | Transfer to 961, both halves are there. The count agrees at 961 and at 00991 |
| 8331 | 2026-03-11 | bmendoza | 961 | Kessler Sign Co. | OX-K | 3 | xfer from 00991 | Stays | Transfer from 00991, see above |
| 8480 | 2026-03-12 | mevans | 1305 | Crockett Veterinary Hospital | MO-H | 1 | found behind shop, not on year-end sheet | Stays | Found cylinder. The count agrees |
| 8611 | 2026-03-13 | karmstrong | 785 | Rio Bravo Machine Works | OX-S | -2 | E-28920 short 2 off truck, driver confirmed | Stays | Kept as keyed on 3/13. The ticket is of 3/9, so four days of two cylinders are billed too many: \$1.92. The count agrees. See Summary, open points |
| 8612 | 2026-03-13 | bmendoza | 417 | Trinity Forge &amp; Ornamental | OX-K | -4 | not his, T-43392 | Reversed | T-43392 is a 00417 ticket; its lines are now moved there |
| 8756 | 2026-03-16 | mevans | 893 | Harwood Steel Erectors | OX-K | -6 | D-40356 same as D-40348, dbl | Reversed | D-40348 (8:14 am) and D-40356 (1:52 pm) are two deliveries, not one twice; count of 3/31 found all 21 |
| 8757 | 2026-03-16 | mevans | 318 | Big Sandy Equipment | OX-K | -3 | G-52540 | Reversed, 1 of 3 posted again | 2 for the double on G-52540, now reversed itself; 1 lost on LD 2291, posted again alone |
| 9156 | 2026-03-18 | mevans | 710 | Bonham Home Health | MO-E | 2 | D-40421 in twice, backed one out | Reversed | Both MO-E lines of D-40421 were doubled (+2 and -2), net nothing, so this +2 put on two he does not have; the doubles are now reversed |
| 9157 | 2026-03-18 | mevans | 1186 | Bluebonnet Muffler &amp; Brake | AC-5 | 6 | F-31515 posted twice on 3/17 | Reversed | Hand entry took off the double on F-31515; the double itself is now reversed |
| 9158 | 2026-03-18 | mevans | 01132 | Lindale Mechanical | MX-S | -2 | cust bought 2, inv 88140 | Stays | Sold, invoice 88140 |
| 9318 | 2026-03-19 | mevans | 596 | Kaufman Metal Products | MX-S | 7 | extra W-50938 | Reversed | Both lines of W-50938 were doubled (+7 and -7), net nothing, so this +7 put on seven he does not have; the doubles are now reversed |
| 9487 | 2026-03-20 | mevans | 562 | Mabank Structural | AC-4 | -3 | dbl D-40453 | Reversed | Hand entry took off the double on D-40453; the double itself is now reversed |
| 9706 | 2026-03-23 | mevans | 178 | Seagoville Sign Co. | AC-MC | 4 | D-40429 dbl, cust complaint | Reversed | Hand entry took off the double on D-40429; the double itself is now reversed |
| 9707 | 2026-03-23 | mevans | 969 | Cedar Hill HVAC Service | MX-S | 8 | customer called, D-40474 on there twice | Reversed | Hand entry took off the double on D-40474; the double itself is now reversed |
| 9858 | 2026-03-24 | mevans | 1002 | Seagoville Ornamental Iron | MX-S | 8 | dup W-50962 | Reversed | Hand entry took off the double on W-50962; the double itself is now reversed |
| 9859 | 2026-03-24 | mevans | 689 | Saddlebrook Fabrication | MX-K | 2 | D-40503 2x | Reversed | Hand entry took off the double on D-40503; the double itself is now reversed |
| 10494 | 2026-03-30 | mevans | 512 | Wilmer Refrigeration | MX-S | -5 | back out extra F-31592 | Reversed | Hand entry took off the double on F-31592; the double itself is now reversed |

**Sheet: Count 3-31**

| Count of March 31, reconciled |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 'Books now' is the repaired ledger at the minute the crew started at the account, so deliveries later that day are not in it. No entry was made to make anything agree. |   |   |   |   |   |   |   |   |   |   |   |
| Branch | Account | Customer | Item | Crew started | Counted | Screen that morning | Counted less screen | Books now | Counted less books | Result | What it was |
| Dallas | 1031 | Kaufman Dialysis | NI-K | 06:50 | 5 | 5 | 0 | 5 | 0 | Agrees |   |
| Dallas | 1042 | Oak Cliff Regional Surgical Center | MO-E | 07:08 | 26 | 26 | 0 | 26 | 0 | Agrees |   |
| Dallas | 1042 | Oak Cliff Regional Surgical Center | MO-H | 07:08 | 9 | 9 | 0 | 9 | 0 | Agrees |   |
| Dallas | 1075 | Cedar Hill Sign Co. | AC-4 | 07:20 | 17 | 17 | 0 | 17 | 0 | Agrees |   |
| Dallas | 1075 | Cedar Hill Sign Co. | NI-K | 07:20 | 6 | 6 | 0 | 6 | 0 | Agrees |   |
| Dallas | 1075 | Cedar Hill Sign Co. | OX-K | 07:20 | 19 | 19 | 0 | 19 | 0 | Agrees |   |
| Dallas | 1204 | Rhome Structural | AR-K | 07:31 | 21 | 21 | 0 | 21 | 0 | Agrees |   |
| Dallas | 1204 | Rhome Structural | OX-C12 | 07:31 | 12 | 1 | 11 | 1 | 11 | Explained | One cradle is one unit here and 12 cylinders for rent. The crew counted its 12 bottles. Nothing is wrong |
| Dallas | 1204 | Rhome Structural | OX-S | 07:31 | 23 | 23 | 0 | 23 | 0 | Agrees |   |
| Dallas | 1206 | Commerce Street Scenic | AR-S | 07:48 | 13 | 8 | 5 | 8 | 5 | Explained | Counted together with 1207 next door. 1207 has 5 on the books: 8 + 5 = 13 |
| Dallas | 1206 | Commerce Street Scenic | OX-S | 07:48 | 10 | 6 | 4 | 6 | 4 | Explained | Counted together with 1207 next door. 1207 has 4 on the books: 6 + 4 = 10 |
| Dallas | 1373 | Regal Row Stainless | AR-K | 08:07 | 15 | 11 | 4 | 11 | 4 | Open | Probably held ticket D-40635, 4 delivered 3/26, account sent as 1733. Not posted until Dallas has confirmed it from the signed ticket |
| Dallas | 1373 | Regal Row Stainless | MX-K | 08:07 | 6 | 6 | 0 | 6 | 0 | Agrees |   |
| Dallas | 1389 | Justin Muffler &amp; Brake | AR-S | 08:26 | 2 | 2 | 0 | 2 | 0 | Agrees |   |
| Dallas | 1389 | Justin Muffler &amp; Brake | NI-K | 08:26 | 10 | 14 | -4 | 10 | 0 | Agrees now | D-40104 was posted twice (-4) |
| Dallas | 1389 | Justin Muffler &amp; Brake | OX-S | 08:26 | 2 | 3 | -1 | 2 | 0 | Agrees now | D-40104 was posted twice (-1) |
| Dallas | 1428 | Caddo Steel | AC-MC | 08:43 | 6 | 6 | 0 | 6 | 0 | Agrees |   |
| Dallas | 1428 | Caddo Steel | AR-K | 08:43 | 6 | 6 | 0 | 6 | 0 | Agrees |   |
| Dallas | 1428 | Caddo Steel | MX-S | 08:43 | 7 | 7 | 0 | 7 | 0 | Agrees |   |
| Dallas | 1428 | Caddo Steel | OX-K | 08:43 | 10 | 10 | 0 | 10 | 0 | Agrees |   |
| Dallas | 1442 | Buckner Mechanical | AR-S | 08:52 | 14 | 14 | 0 | 14 | 0 | Agrees |   |
| Dallas | 1442 | Buckner Mechanical | CO-50 | 08:52 | 3 | 3 | 0 | 3 | 0 | Agrees |   |
| Dallas | 1450 | Pioneer Boiler &amp; Tank | MX-K | 09:05 | 5 | 3 | 2 | 5 | 0 | Agrees now | D-40239 was posted twice (+2) |
| Dallas | 1450 | Pioneer Boiler &amp; Tank | MX-S | 09:05 | 25 | 19 | 6 | 25 | 0 | Agrees now | Hand entry for D-40239 taken back (+6) |
| Dallas | 178 | Seagoville Sign Co. | AC-MC | 09:14 | 13 | 26 | -13 | 13 | 0 | Agrees now | D-40272 was posted twice (-7); D-40308: driver corrected the quantity, both copies were posted (-9); hand entry for D-40272 taken back (+7); hand entry for D-40429 taken back (-4) |
| Dallas | 178 | Seagoville Sign Co. | OX-K | 09:14 | 6 | 6 | 0 | 6 | 0 | Agrees |   |
| Dallas | 412 | Cedar Crest Fabrication | AC-4 | 09:30 | 10 | 14 | -4 | 10 | 0 | Agrees now | D-40259 was posted twice (-4) |
| Dallas | 412 | Cedar Crest Fabrication | OX-K | 09:30 | 10 | 10 | 0 | 10 | 0 | Agrees |   |
| Dallas | 417 | Trinity Forge &amp; Ornamental | AC-MC | 09:41 | 3 | 3 | 0 | 3 | 0 | Agrees |   |
| Dallas | 417 | Trinity Forge &amp; Ornamental | AR-K | 09:41 | 0 | 5 | -5 | 0 | 0 | Agrees now | T-43311 belongs to Tyler's 00417, posted to Dallas's 417 (-5) |
| Dallas | 417 | Trinity Forge &amp; Ornamental | OX-K | 09:41 | 0 | 0 | 0 | 0 | 0 | Agrees |   |
| Dallas | 417 | Trinity Forge &amp; Ornamental | OX-S | 09:41 | 4 | 4 | 0 | 4 | 0 | Agrees |   |
| Dallas | 710 | Bonham Home Health | MO-E | 10:02 | 10 | 17 | -7 | 10 | 0 | Agrees now | D-40231 was posted twice (-2); hand entry for D-40421 taken back (-2); D-40720 at 7:32 am that day, after the screen was printed and before the crew came (-3) |
| Dallas | 848 | Creekside Steel | AC-MC | 10:14 | 15 | 15 | 0 | 15 | 0 | Agrees |   |
| Dallas | 848 | Creekside Steel | MX-S | 10:14 | 13 | 13 | 0 | 13 | 0 | Agrees |   |
| Dallas | 887 | Sunnyvale Auto Body | OX-S | 10:31 | 5 | 1 | 4 | 5 | 0 | Agrees now | D-40207 was posted twice (+4) |
| Dallas | 893 | Harwood Steel Erectors | AC-4 | 10:46 | 7 | 7 | 0 | 7 | 0 | Agrees |   |
| Dallas | 893 | Harwood Steel Erectors | OX-K | 10:46 | 21 | 15 | 6 | 21 | 0 | Agrees now | D-40356 is a second delivery, Monique's entry taken back (+6) |
| Garland | 1137 | Walnut Hill Mechanical | AC-4 | 11:25 | 2 | 2 | 0 | 2 | 0 | Agrees |   |
| Garland | 1288 | Arapaho Road Mechanical | NI-K | 11:39 | 14 | 17 | -3 | 17 | -3 | Open | Nobody knows where the 3 went. Nothing keyed. Cylinder control follows up with the customer |
| Garland | 1288 | Arapaho Road Mechanical | OX-S | 11:39 | 4 | 6 | -2 | 6 | -2 | Open | Probably held ticket G-52394, 2 returned 2/18, account sent as 88. Not posted until Garland has confirmed it from the signed ticket |
| Garland | 318 | Big Sandy Equipment | MX-S | 11:53 | 9 | 9 | 0 | 9 | 0 | Agrees |   |
| Garland | 318 | Big Sandy Equipment | OX-K | 11:53 | 15 | 15 | 0 | 15 | 0 | Agrees |   |
| Garland | 961 | Kessler Sign Co. | OX-K | 12:03 | 14 | 14 | 0 | 14 | 0 | Agrees |   |
| Fort Worth | 1000 | Buckner Pipe Services | AC-5 | 08:10 | 7 | 7 | 0 | 7 | 0 | Agrees |   |
| Fort Worth | 1000 | Buckner Pipe Services | AR-S | 08:10 | 4 | 4 | 0 | 4 | 0 | Agrees |   |
| Fort Worth | 1000 | Buckner Pipe Services | OX-S | 08:10 | 4 | 4 | 0 | 4 | 0 | Agrees |   |
| Fort Worth | 1015 | Belknap Trailer Repair | AC-4 | 08:27 | 1 | 1 | 0 | 1 | 0 | Agrees |   |
| Fort Worth | 1015 | Belknap Trailer Repair | OX-K | 08:27 | 2 | 2 | 0 | 2 | 0 | Agrees |   |
| Fort Worth | 1186 | Bluebonnet Muffler &amp; Brake | AC-5 | 08:48 | 18 | 24 | -6 | 18 | 0 | Agrees now | Hand entry for F-31515 taken back (-6) |
| Fort Worth | 1305 | Crockett Veterinary Hospital | CO-50 | 09:01 | 7 | 7 | 0 | 7 | 0 | Agrees |   |
| Fort Worth | 1305 | Crockett Veterinary Hospital | MO-E | 09:01 | 10 | 10 | 0 | 10 | 0 | Agrees |   |
| Fort Worth | 1305 | Crockett Veterinary Hospital | MO-H | 09:01 | 14 | 14 | 0 | 14 | 0 | Agrees |   |
| Fort Worth | 1305 | Crockett Veterinary Hospital | NI-K | 09:01 | 7 | 7 | 0 | 7 | 0 | Agrees |   |
| Fort Worth | 524 | Duncan Pipe Services | AC-5 | 09:18 | 7 | 7 | 0 | 7 | 0 | Agrees |   |
| Fort Worth | 524 | Duncan Pipe Services | AR-K | 09:18 | 2 | 2 | 0 | 2 | 0 | Agrees |   |
| Fort Worth | 524 | Duncan Pipe Services | HE-K | 09:18 | 3 | 4 | -1 | 3 | 0 | Agrees now | F-31411 was voided after it was posted (-1) |

… (33 more rows in the original file)

**Sheet: Tyler tickets**

| Tyler tickets sent without the zeros in front |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Since the February 23 app update a typed number loses its zeros. Tyler handhelds serve Tyler accounts only, so each could only be one account and is posted there. Tyler should still check this list against the signed tickets. |   |   |   |   |   |   |   |   |
| Ticket | Date | Handheld | Number sent | Posted to | Customer | Was posted to | Items | Borne out by the count |
| T-43293 | 2026-02-23 | HH-18 | 905 | 00905 | Jacksonville Steel | Justin Equipment Rental | OX-K +6, OX-K -7, CO-50 +2, CO-50 -1 |   |
| T-43297 | 2026-02-23 | HH-19 | 159 | 00159 | Jacksonville Refrigeration | nobody, it was dropped | AC-5 +1, AC-5 -1 |   |
| T-43299 | 2026-02-23 | HH-18 | 959 | 00959 | Whitehouse Pipe Services | nobody, it was dropped | OX-S +7, AC-5 +2, OX-S -5, AC-MC +2, AC-MC -2 |   |
| T-43301 | 2026-02-24 | HH-18 | 826 | 00826 | Azalea Welding | nobody, it was dropped | OX-S +2, OX-S -1 |   |
| T-43302 | 2026-02-24 | HH-18 | 238 | 00238 | Overton Veterinary Hospital | McKamy Muffler &amp; Brake | MO-H +1, MO-E +2, MO-H -2 |   |
| T-43305 | 2026-02-24 | HH-18 | 1190 | 01190 | Overton Auto Body | nobody, it was dropped | MX-S +8, AR-K -3, AR-K +3 |   |
| T-43308 | 2026-02-25 | HH-20 | 910 | 00910 | Van Zandt Steel | nobody, it was dropped | AC-MC +4 |   |
| T-43311 | 2026-02-25 | HH-20 | 417 | 00417 | Neches Valley Pipe &amp; Weld | Trinity Forge &amp; Ornamental | AR-K +5 | yes |
| T-43313 | 2026-02-25 | HH-20 | 910 | 00910 | Van Zandt Steel | nobody, it was dropped | MX-K +1, MX-K -1, AC-MC +6 |   |
| T-43316 | 2026-02-26 | HH-18 | 366 | 00366 | Overton Fabrication | nobody, it was dropped | AC-4 +1 |   |
| T-43318 | 2026-02-26 | HH-20 | 734 | 00734 | Winona Veterinary Hospital | nobody, it was dropped | MO-E +1, MO-H -1, MO-E -1 |   |
| T-43320 | 2026-02-26 | HH-20 | 1120 | 01120 | Kilgore Boiler &amp; Tank | Crockett Fabrication | AC-5 +1, AC-5 -1 |   |
| T-43322 | 2026-02-26 | HH-18 | 991 | 00991 | Troup Plumbing Supply | nobody, it was dropped | CO-50 +1, OX-K -10, OX-S +4, MX-K +1 | yes |
| T-43327 | 2026-02-26 | HH-18 | 1391 | 01391 | Whitehouse Refrigeration | nobody, it was dropped | AR-K +3, AR-K -4, AC-4 +1 |   |
| T-43332 | 2026-02-28 | HH-20 | 342 | 00342 | Winona Sign Co. | nobody, it was dropped | CO-50 +7, CO-50 -7, OX-K +2, OX-K -4 |   |
| T-43340 | 2026-03-03 | HH-20 | 775 | 00775 | Swan Rehabilitation Hospital | nobody, it was dropped | MO-E -2 |   |
| T-43357 | 2026-03-05 | HH-20 | 1073 | 01073 | Lindale Sign Co. | nobody, it was dropped | OX-S +2, OX-S -1, MX-K +1, AR-K -4, AR-K +1 |   |
| T-43367 | 2026-03-06 | HH-18 | 905 | 00905 | Jacksonville Steel | Justin Equipment Rental | CO-50 +1 |   |
| T-43371 | 2026-03-09 | HH-20 | 1430 | 01430 | Overton Muffler &amp; Brake | nobody, it was dropped | AC-4 +5, AC-4 -3, OX-K -5, OX-K +4, MX-K +1 |   |
| T-43378 | 2026-03-10 | HH-18 | 238 | 00238 | Overton Veterinary Hospital | McKamy Muffler &amp; Brake | MO-H +1, CO-50 +1, CO-50 -3, MO-E -2, MO-E +3 |   |
| T-43382 | 2026-03-10 | HH-19 | 927 | 00927 | Longview Metal Products | nobody, it was dropped | CO-50 +1, CO-50 -1 |   |
| T-43392 | 2026-03-11 | HH-19 | 417 | 00417 | Neches Valley Pipe &amp; Weld | Trinity Forge &amp; Ornamental | OX-K +6, OX-K -2 | yes |
| T-43399 | 2026-03-12 | HH-20 | 1190 | 01190 | Overton Auto Body | nobody, it was dropped | MX-S +6, MX-S -7, AR-K +1 |   |
| T-43401 | 2026-03-12 | HH-18 | 775 | 00775 | Swan Rehabilitation Hospital | nobody, it was dropped | MO-E +1, MO-E -1 |   |
| T-43412 | 2026-03-16 | HH-20 | 1073 | 01073 | Lindale Sign Co. | nobody, it was dropped | AR-K +2, AR-K -4, OX-S +2, OX-S -1, AC-4 -2, MX-K +2, AC-4 +1 |   |
| T-43414 | 2026-03-16 | HH-18 | 1190 | 01190 | Overton Auto Body | nobody, it was dropped | MX-S +7, MX-S -7 |   |
| T-43415 | 2026-03-17 | HH-19 | 1120 | 01120 | Kilgore Boiler &amp; Tank | Crockett Fabrication | AC-MC +1, MX-K +1, AC-5 -3, MX-K -2, AC-5 +3 |   |
| T-43416 | 2026-03-17 | HH-20 | 905 | 00905 | Jacksonville Steel | Justin Equipment Rental | OX-K +4, OX-K -2, CO-50 +1 |   |
| T-43428 | 2026-03-19 | HH-18 | 366 | 00366 | Overton Fabrication | nobody, it was dropped | OX-K +3, OX-K -3 |   |
| T-43433 | 2026-03-19 | HH-20 | 905 | 00905 | Jacksonville Steel | Justin Equipment Rental | OX-K +6, OX-K -6, CO-50 +4 |   |
| T-43434 | 2026-03-19 | HH-18 | 203 | 00203 | Hideaway Pipe Services | nobody, it was dropped | AC-5 +2, AC-5 -2, OX-K -3, AR-K +1, AR-K -2 |   |
| T-43438 | 2026-03-20 | HH-18 | 240 | 00240 | Kilgore Brewing Co. | nobody, it was dropped | CO-50 +2, CO-50 -3, NI-K +1, HE-K +1, NI-K -4, HE-K -3 | yes |
| T-43449 | 2026-03-24 | HH-20 | 927 | 00927 | Longview Metal Products | nobody, it was dropped | CO-50 -1 |   |
| T-43456 | 2026-03-24 | HH-18 | 238 | 00238 | Overton Veterinary Hospital | McKamy Muffler &amp; Brake | MO-H +2, CO-50 +3, MO-H -2, MO-E +3, CO-50 -4, MO-E -1 |   |
| T-43457 | 2026-03-25 | HH-20 | 1190 | 01190 | Overton Auto Body | nobody, it was dropped | MX-S +2, MX-S -1, AR-K +2, AR-K -1 |   |
| T-43459 | 2026-03-25 | HH-19 | 905 | 00905 | Jacksonville Steel | Justin Equipment Rental | CO-50 +4, CO-50 -3, OX-K +2, OX-K -2 |   |
| T-43462 | 2026-03-25 | HH-20 | 342 | 00342 | Winona Sign Co. | nobody, it was dropped | MX-K +5, OX-K -3, MX-K -5, OX-K +5, CO-50 -6, CO-50 +7 |   |
| T-43464 | 2026-03-25 | HH-20 | 1398 | 01398 | Overton Steel | nobody, it was dropped | CO-50 +5, CO-50 -6 |   |
| T-43466 | 2026-03-25 | HH-19 | 385 | 00385 | Bullard Welding | nobody, it was dropped | AC-4 +1, OX-K -1 |   |
| T-43468 | 2026-03-26 | HH-20 | 905 | 00905 | Jacksonville Steel | Justin Equipment Rental | OX-K +3, CO-50 +2, CO-50 -1 |   |
| T-43471 | 2026-03-26 | HH-19 | 1398 | 01398 | Overton Steel | nobody, it was dropped | CO-50 +2 |   |
| T-43474 | 2026-03-26 | HH-19 | 238 | 00238 | Overton Veterinary Hospital | McKamy Muffler &amp; Brake | MO-H +1, CO-50 +3, CO-50 -3 |   |
| T-43476 | 2026-03-27 | HH-20 | 1430 | 01430 | Overton Muffler &amp; Brake | nobody, it was dropped | AC-4 +5, AC-4 -4 |   |
| T-43477 | 2026-03-28 | HH-19 | 240 | 00240 | Kilgore Brewing Co. | nobody, it was dropped | NI-K +2, NI-K -2, HE-K +1, HE-K -1 | yes |
| T-43478 | 2026-03-28 | HH-18 | 927 | 00927 | Longview Metal Products | nobody, it was dropped | CO-50 -2 |   |
| T-43483 | 2026-03-30 | HH-18 | 1120 | 01120 | Kilgore Boiler &amp; Tank | Crockett Fabrication | MX-K -2 |   |
| T-43484 | 2026-03-30 | HH-20 | 775 | 00775 | Swan Rehabilitation Hospital | nobody, it was dropped | MO-E +1 |   |
| T-43485 | 2026-03-31 | HH-18 | 238 | 00238 | Overton Veterinary Hospital | McKamy Muffler &amp; Brake | MO-E +1 |   |
| T-43489 | 2026-03-31 | HH-18 | 1132 | 01132 | Lindale Mechanical | nobody, it was dropped | AR-K +3, AR-K -2 |   |
| T-43496 | 2026-04-01 | HH-19 | 238 | 00238 | Overton Veterinary Hospital | McKamy Muffler &amp; Brake | CO-50 -2, MO-E +2 |   |
| T-43498 | 2026-04-01 | HH-20 | 1132 | 01132 | Lindale Mechanical | nobody, it was dropped | AC-4 +1 |   |
| T-43500 | 2026-04-01 | HH-18 | 826 | 00826 | Azalea Welding | nobody, it was dropped | NI-K +5, NI-K -5 |   |

## memo.docx

[Open the file](output/memo.docx) · Word document, 39 KB

To: Scott Richards, Nancy Wang From: Samuel Snyder April 2, 2026

**March can go out Monday at noon, with the new draft.** It is \$45,534.48, not this morning's \$46,841.87, and \$784.27 in credits for January and February goes on the same invoices. The fix has to go onto cyl02 before the rent run on Monday morning. Nothing on cyl02 has changed yet.

The repaired books agree with Monique's crews on 84 of the 90 lines they counted. Three more are only a matter of how the crew counted, and three are open (below). I also ran every night since January again through the new programs, and they gave the same books and the same March draft.

|             | **Billed**  | **Should be** | **Too much**              | **Too little**           |
|-------------|-------------|---------------|---------------------------|--------------------------|
| January     | \$42,324.79 | \$42,188.57   | \$222.99, 6 customers     | \$86.77, 9 customers     |
| February    | \$38,977.33 | \$38,554.35   | \$622.68, 19 customers    | \$199.70, 27 customers   |
| March draft | \$46,841.87 | \$45,534.48   | \$2,512.50, 135 customers | \$1,205.11, 68 customers |

#### What was wrong, and what it did to the March draft

- **Two leases on one gas.** The held cylinders were counted once for each lease. Customers 1042, 1225 and 876. Too much by \$772.95, and \$723.40 in January and February.

- **Month-end rate for the whole month.** The March 16 increases on acetylene and helium were charged from March 1. Too much by \$718.32.

- **Deliveries and returns posted twice.** Since the handheld update of February 23 every resend has a new ID, and we checked only the ID. The failed run of March 17 also kept its rows, so the rerun posted them again. Too much by \$222.29.

- **Closed accounts left out.** 297, 529, 846 and 1015. Too little by \$130.50; three of them now get a March invoice.

- **Tickets lost or misread.** Tyler numbers typed without their zeros, tickets that arrived after a month closed, late voids, drivers' corrections, and evening scans dated a day late (El Paso since January, everyone since the move to cyl02). Too little by \$275.67, net.

HandTrac's advice to ignore a repeated device and counter would have dropped about 390 real lines, because the three replacement handhelds started again at 1. The fix also looks at the scan time.

I read all 25 hand entries. Fifteen come out: eleven because the double or the wrong account they covered is now fixed itself, and four because they were wrong when keyed (893 Harwood, 1450 Pioneer, 710 Bonham, 596 Kaufman Metal). **Please do not key the count sheet to match, and key nothing more for doubles.**

#### Leilani's six

| **Customer**      | **Answer**     | **What she can tell him**                                                                                                                                                                                                                                                                        |
|-------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 412 Cedar Crest   | He is right    | Four came on 3/5, once; D-40259 was posted twice. March acetylene drops from \$147.84 to \$105.64. The price did go up to .33 on 3/16.                                                                                                                                                           |
| 417 Trinity Forge | He is right    | The argon went to a Tyler customer whose number is 00417. All argon is off March (\$40.30), and so are two days of oxygen that was not his (\$1.92). Credit for February: \$5.20.                                                                                                                |
| 893 Harwood Steel | No credit      | There were two deliveries of 6 on 3/11: D-40348 at 8:14 am and D-40356 at 1:52 pm. We counted 21 on site on 3/31, which is right only with both. The 6 Monique took off go back on, so there are no five days to credit and March oxygen is \$116.82, not \$95.70. Send him both signed tickets. |
| 1042 Oak Cliff    | They are right | Both leases, 22 cylinders, now come off. March drops from \$309.12 to \$82.95. Credits: January \$213.78; February \$199.92 less CM-0219, so \$138.52.                                                                                                                                           |
| 661 Red Oak       | He is right    | W-50869 reached us on 3/5, after February closed, and was dropped. The 10 are off from 2/24. Credit for February \$13.00; March argon drops from \$177.32 to \$96.72.                                                                                                                            |
| 774 Pecan Grove   | Half right     | .21 holds through 3/15. A new contract rate of .25 starts 3/16 and the later one applies. March 75/25 is \$185.90, not \$201.50.                                                                                                                                                                 |

#### For you to decide

- **Scott:** who puts this on cyl02 Monday morning. The old programs run every night until then; the repair cleans up those nights too, so use Monday's database, not the copy in the zip.

- **Nancy:** Oak Cliff's credits are \$269.35 more than its March rent. Refund it, or leave it on the account? I would leave it unless they ask for a check.

- **Nancy:** two small ones I left as keyed. Buckner Mechanical was billed \$7.02 in January for its own cylinder. Rio Bravo pays \$1.92 too much in March because a short delivery was keyed four days late.

- **Garland and Dallas:** two tickets carry an account that does not exist, and I did not post them. G-52394 (88) looks like 1288 Arapaho Road; March would be \$14.88 lower and February a \$5.28 credit. D-40635 (1733) looks like 1373 Regal Row; March would be \$6.24 higher. Someone has to read the signed tickets. If Garland can do it before the rent run, good; neither is a reason to hold March.

- **Cylinder control:** Arapaho Road is still 3 nitrogen short and nobody knows why. I keyed nothing.

#### What I assumed

- A Tyler handheld means a Tyler account. I posted 52 such tickets without waiting for the signed copies. The count bears out the three accounts it covered; Tyler should check the list in the workbook.

- Losses, sales, transfers and found cylinders are as people keyed them, and the .25 rate for Pecan Grove matches a signed contract.

- CylTrack cannot hold a credit, so AR enters the 25 credit lines on the invoices. They are in the workbook, and so is Nancy's list of what we billed too little (\$286.47).
