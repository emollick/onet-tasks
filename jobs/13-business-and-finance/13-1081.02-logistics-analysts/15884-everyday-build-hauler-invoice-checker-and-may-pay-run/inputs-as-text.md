# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-07\_Hauler\_Pay\_Procedure.docx

[Open the file](inputs/AP-07_Hauler_Pay_Procedure.docx) · Word document, 38 KB

#### Hauler Pay Procedure

Agate Flat Fiber Co. \| AP-07, rev. 4 \| April 27, 2026 \| Owner: Natalie Harrison, Controller

##### 1. What we check

- Every invoice line is matched to its scale ticket by ticket number. The ticket, not the invoice, is the record for hauler, date, lane, weight, times and redirects.

- Every line is re-rated from the Hauling Agreement schedules, then compared to the billed line total.

- Every ticket is checked against the paid register, and against the other lines in the same run.

##### 2. What we do with each line

| **What you find**                                                                              | **What we do**                                                                 | **Status** | **Code**  |
|------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|------------|-----------|
| Billed within \$2.00 of contract, over or under                                                | Pay as billed                                                                  | PAY        |           |
| Billed more than \$2.00 over contract                                                          | Pay the contract amount                                                        | ADJ        | See below |
| Billed more than \$2.00 under contract                                                         | Pay as billed. Tell the hauler; they can rebill the difference                 | PAY        | UB        |
| Ticket already paid in an earlier run                                                          | Pay nothing                                                                    | DENY       | DP        |
| Same ticket billed twice in this run                                                           | Pay the first one billed (earlier invoice), nothing on the second              | DENY       | DP        |
| Ticket belongs to a different hauler                                                           | Pay nothing until it is sorted out. The hauler on the ticket is paid as normal | HOLD       | HL        |
| No such ticket                                                                                 | Pay nothing until they send a ticket copy                                      | HOLD       | NT        |
| Ticket number is an obvious typo (hauler, date, lane and weight all match one unbilled ticket) | Correct the number, keep the original showing, and process as normal           | As normal  | Note it   |

Codes for ADJ lines: WT = tons or minimum; RT = rate or lane; FS = fuel percent; AC = detention or other accessorial; EX = multiplication error. If a line has more than one problem, show each.

##### 3. Coding

| **Account**                     | **Use for**                                          |
|---------------------------------|------------------------------------------------------|
| 5110 Freight in, yard           | Linehaul and fuel on loads delivered to AFY          |
| 5120 Freight, direct sales      | Linehaul and fuel on loads delivered anywhere else   |
| 5130 Detention and accessorials | Detention, live floor, redirect, for any destination |

Code what we pay. Lines paid as billed are coded from the billed amounts. Adjusted lines are coded from the contract amounts. The ticket decides the destination.

##### 4. AP import file

CSV with a header row. One row per invoice per account, no zero rows. The file total must equal the approved total for the run. Columns, in order:

| **Column**             | **Content**                                                           |
|------------------------|-----------------------------------------------------------------------|
| BATCH_ID               | HP + yymm + A (1st to 15th) or B (16th to month end), e.g. HP2604B    |
| VENDOR_NO              | Hauler number                                                         |
| PAYTO_NO               | From the vendor list. Same as VENDOR_NO unless the hauler is factored |
| INVOICE_NO             | Exactly as the hauler shows it                                        |
| INVOICE_DATE, DUE_DATE | mm/dd/yyyy. Due date is the pay date for the run                      |
| GL_ACCT                | 5110, 5120 or 5130                                                    |
| AMOUNT                 | Two decimals, no \$ or commas                                         |
| DESCR                  | HAUL mm/dd-mm/dd/yy for the run period                                |

##### 5. Unbilled loads

Each run lists completed tickets (status C) that no one has billed or been paid for, so we know what is still coming. Void tickets (status V) are not loads.

## APIMPORT\_HP2604B.csv

[Open the file](inputs/APIMPORT_HP2604B.csv) · CSV table, 2 KB

| BATCH\_ID | VENDOR\_NO | PAYTO\_NO | INVOICE\_NO | INVOICE\_DATE | DUE\_DATE | GL\_ACCT | AMOUNT | DESCR |
|---|---|---|---|---|---|---|---|---|
| HP2604B | 2104 | 2104 | 0426-2 | 04/30/2026 | 05/06/2026 | 5110 | 2063.10 | HAUL 04/16-04/30/26 |
| HP2604B | 2104 | 2104 | 0426-2 | 04/30/2026 | 05/06/2026 | 5120 | 5131.65 | HAUL 04/16-04/30/26 |
| HP2604B | 2104 | 2104 | 0426-2 | 04/30/2026 | 05/06/2026 | 5130 | 273.00 | HAUL 04/16-04/30/26 |
| HP2604B | 2111 | 2111 | 8813 | 04/23/2026 | 05/06/2026 | 5110 | 2338.08 | HAUL 04/16-04/30/26 |
| HP2604B | 2111 | 2111 | 8813 | 04/23/2026 | 05/06/2026 | 5120 | 13506.67 | HAUL 04/16-04/30/26 |
| HP2604B | 2111 | 2111 | 8813 | 04/23/2026 | 05/06/2026 | 5130 | 410.00 | HAUL 04/16-04/30/26 |
| HP2604B | 2111 | 2111 | 8827 | 04/30/2026 | 05/06/2026 | 5110 | 1367.21 | HAUL 04/16-04/30/26 |
| HP2604B | 2111 | 2111 | 8827 | 04/30/2026 | 05/06/2026 | 5120 | 9277.22 | HAUL 04/16-04/30/26 |
| HP2604B | 2111 | 2111 | 8827 | 04/30/2026 | 05/06/2026 | 5130 | 244.00 | HAUL 04/16-04/30/26 |
| HP2604B | 2118 | 2118 | LBT-26-0424 | 04/23/2026 | 05/06/2026 | 5110 | 4569.02 | HAUL 04/16-04/30/26 |
| HP2604B | 2118 | 2118 | LBT-26-0424 | 04/23/2026 | 05/06/2026 | 5120 | 17722.16 | HAUL 04/16-04/30/26 |
| HP2604B | 2118 | 2118 | LBT-26-0424 | 04/23/2026 | 05/06/2026 | 5130 | 610.00 | HAUL 04/16-04/30/26 |
| HP2604B | 2118 | 2118 | LBT-26-0430 | 04/30/2026 | 05/06/2026 | 5110 | 5085.86 | HAUL 04/16-04/30/26 |
| HP2604B | 2118 | 2118 | LBT-26-0430 | 04/30/2026 | 05/06/2026 | 5120 | 11843.22 | HAUL 04/16-04/30/26 |
| HP2604B | 2118 | 2118 | LBT-26-0430 | 04/30/2026 | 05/06/2026 | 5130 | 553.00 | HAUL 04/16-04/30/26 |
| HP2604B | 2126 | 2940 | 3298 | 04/23/2026 | 05/06/2026 | 5110 | 2899.08 | HAUL 04/16-04/30/26 |
| HP2604B | 2126 | 2940 | 3298 | 04/23/2026 | 05/06/2026 | 5120 | 5174.77 | HAUL 04/16-04/30/26 |
| HP2604B | 2126 | 2940 | 3302 | 04/30/2026 | 05/06/2026 | 5110 | 2156.04 | HAUL 04/16-04/30/26 |
| HP2604B | 2126 | 2940 | 3302 | 04/30/2026 | 05/06/2026 | 5120 | 4620.16 | HAUL 04/16-04/30/26 |
| HP2604B | 2126 | 2940 | 3302 | 04/30/2026 | 05/06/2026 | 5130 | 189.00 | HAUL 04/16-04/30/26 |
| HP2604B | 2133 | 2133 | EC1189 | 04/30/2026 | 05/06/2026 | 5110 | 7403.17 | HAUL 04/16-04/30/26 |
| HP2604B | 2133 | 2133 | EC1189 | 04/30/2026 | 05/06/2026 | 5120 | 9857.44 | HAUL 04/16-04/30/26 |
| HP2604B | 2133 | 2133 | EC1189 | 04/30/2026 | 05/06/2026 | 5130 | 483.00 | HAUL 04/16-04/30/26 |

## Hauling\_Agreement\_2026\_Schedules\_A-C.pdf

[Open the file](inputs/Hauling_Agreement_2026_Schedules_A-C.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Agate Flat Fiber Co. - 2026 Hauling Agreement, Schedules A-C - HA-2026-01
Page 1
AGATE FLAT FIBER CO.
2026 Hauling Agreement HA-2026-01: Schedules A, B and C
These schedules form part of the Hauling Agreement between Agate Flat Fiber Co. ("AFF") and each contract hauler
that has signed it. One set of rates applies to all haulers. Schedule A is revised effective May 1, 2026. Schedules B
and C carry over from the 2025 agreement with no change.
Schedule A: Linehaul rates
Rates are US dollars per green ton of 2,000 lb, except lane 12, which is a flat amount per load. The date of delivery
decides which column applies, whatever the pickup or invoice date.
Lane
From
To
Product
Sched.
miles
Basis
Delivered through
4/30/26
Delivered on or
after 5/1/26
01
KES
CBD
Chips (CHIP)
172
per ton
$38.20
$39.35
02
KES
BPK
Sawdust (SAWD)
74
per ton
$18.35
$18.90
03
SCV
CBD
Chips (CHIP)
155
per ton
$34.90
$35.95
04
SCV
COG
Hog fuel (HOGF)
16
per ton
$7.30
$7.50
05
DCL
BPK
Sawdust (SAWD)
128
per ton
$29.20
$30.10
06
DCL
AFY
Bark (BARK)
58
per ton
$15.25
$15.70
07
CAN
CBD
Chips (CHIP)
98
per ton
$23.65
$22.90
08
CAN
AFY
Bark (BARK)
80
per ton
$19.60
$20.20
09
LNK
DRY
Dry shavings (SHAV)
108
per ton
$33.40
$34.40
10
AFY
BUT
Bark fines (BFIN)
105
per ton
$25.20
$25.95
11
LNK
AFY
Dry shavings (SHAV)
72
per ton
$25.40
$26.15
12
AFY
COG
Hog fuel (HOGF)
3
per load
$112.00
$116.00
Lane 07 was rebid in April 2026.
Code
Location
Code
Location
KES
Kestrel Lumber, White City
CBD
North Spit Chip Dock, Coos Bay
SCV
Sardine Creek Veneer, Gold Hill
BPK
Basin Panel Products, Klamath Falls
DCL
Deer Creek Lumber, Selma
COG
Whetstone Cogen, White City
CAN
Canyon Stud Mill, Riddle
DRY
Applegate Bend Dairy, Grants Pass
LNK
Link River Planing, Klamath Falls
BUT
Butte Valley Growers, Macdoel CA
AFY
Agate Flat yard, White City
A-1. Weight
Loads pay on the certified destination scale net. Where the destination has no scale (DRY, BUT), or its scale is
down, the origin net governs. Net pounds divided by 2,000 gives billed tons to two decimals.
A-2. Minimum load
A per-ton load that scales under the minimum is paid at the minimum: 14.00 tons for dry shavings, 22.00 tons for all
other products. The minimum does not apply to lane 12.
A-3. Redirected loads
A load that AFF dispatch redirects after loading pays the lane rate to the place it was actually delivered, plus the
redirect fee in Schedule C.

--- page 2 of 2 ---
Agate Flat Fiber Co. - 2026 Hauling Agreement, Schedules A-C - HA-2026-01
Page 2
Schedule B: Fuel surcharge
The surcharge is a percentage of linehaul only. It does not apply to detention or other accessorials. The index is the
EIA weekly retail price for No. 2 diesel, West Coast less California, in dollars per gallon. The price published on a
Monday applies to loads delivered from the next day, Tuesday, through the following Monday.
Index price
Surcharge
Index price
Surcharge
Under $3.500
0.0%
$4.400 to $4.499
10.0%
$3.500 to $3.599
1.0%
$4.500 to $4.599
11.0%
$3.600 to $3.699
2.0%
$4.600 to $4.699
12.0%
$3.700 to $3.799
3.0%
$4.700 to $4.799
13.0%
$3.800 to $3.899
4.0%
$4.800 to $4.899
14.0%
$3.900 to $3.999
5.0%
$4.900 to $4.999
15.0%
$4.000 to $4.099
6.0%
$5.000 to $5.099
16.0%
$4.100 to $4.199
7.0%
$5.100 to $5.199
17.0%
$4.200 to $4.299
8.0%
$5.200 to $5.299
18.0%
$4.300 to $4.399
9.0%
$5.300 to $5.399
19.0%
Above $5.399, add 1.0% for each further $0.10.
Schedule C: Accessorials
Charge
Amount
Terms
Detention
$84.00 per hour
One hour is free at loading and one hour at unloading, each counted separately
from ticket time in to ticket time out. Time past the free hour pays in completed
quarter hours ($21.00 each). Unused free time at one end does not carry to the
other.
Live-floor trailer
$40.00 per load
Loads delivered to DRY or BUT, which cannot tip a chip van. Not payable
elsewhere, whatever trailer is used.
Redirect
$60.00 per load
Loads marked REDIR = Y on the ticket.
Accessorials are paid only when the hauler bills them. AFF does not add charges a hauler has left off an invoice.
Billing
C-1. Each invoice line must show one AFF scale ticket number. Loads without a valid ticket number are not payable
until a ticket copy is supplied.
C-2. Linehaul and fuel are each rounded to the cent, per load. Fuel is figured on the rounded linehaul.
C-3. AFF pays loads delivered from the 1st to the 15th on the 21st, and loads delivered from the 16th to month end
on the 6th. A late-billed load goes in the next pay run after it is billed.
C-4. If AFF pays less than billed, it will tell the hauler which ticket was changed and why. The hauler has 60 days to
dispute.
Issued April 20, 2026 for Agate Flat Fiber Co. by Janice Wong, General Manager
Signed copies on file: 2104 Crabtree, 2111 Howell, 2118 Little Butte, 2126 Sams Valley, 2133 Evans Creek
```

## diesel\_index\_log.csv

[Open the file](inputs/diesel_index_log.csv) · CSV table, 1 KB

| PUBLISHED | USD\_PER\_GAL | SERIES | ENTERED\_BY |
|---|---|---|---|
| 03/09/2026 | 4.571 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 03/16/2026 | 4.604 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 03/23/2026 | 4.655 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 03/30/2026 | 4.718 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 04/06/2026 | 4.731 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 04/13/2026 | 4.702 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 04/20/2026 | 4.688 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 04/27/2026 | 4.641 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 05/04/2026 | 4.583 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 05/11/2026 | 4.497 | EIA No 2 Diesel Retail - West Coast less California | TM |
| 05/18/2026 | 4.471 | EIA No 2 Diesel Retail - West Coast less California | TM |

## hauler\_invoices\_2026-05A.xlsx

[Open the file](inputs/hauler_invoices_2026-05A.xlsx) · Excel workbook, 24 KB

**Sheet: Headers**

| VENDOR\_NO | HAULER | INVOICE\_NO | INVOICE\_DATE | RECEIVED | LINE\_COUNT | INVOICE\_TOTAL | KEYED\_BY |
|---|---|---|---|---|---|---|---|
| 2104 | Crabtree Chip Haul | 0526-1 | 2026-05-16 | 2026-05-18 | 29 | 8381.97 | JS |
| 2111 | Howell &amp; Sons Trucking LLC | 8841 | 2026-05-09 | 2026-05-11 | 23 | 16495.5 | JS |
| 2111 | Howell &amp; Sons Trucking LLC | 8857 | 2026-05-16 | 2026-05-18 | 19 | 13576 | JS |
| 2118 | Little Butte Transport Inc | LBT-26-0508 | 2026-05-08 | 2026-05-11 | 36 | 26131.8 | JS |
| 2118 | Little Butte Transport Inc | LBT-26-0515 | 2026-05-15 | 2026-05-15 | 29 | 16871 | JS |
| 2126 | Sams Valley Hauling LLC | 3306 | 2026-05-08 | 2026-05-11 | 27 | 9248.72 | JS |
| 2126 | Sams Valley Hauling LLC | 3310 | 2026-05-15 | 2026-05-15 | 17 | 7753.96 | JS |
| 2133 | Evans Creek Trucking | EC1194 | 2026-05-16 | 2026-05-18 | 39 | 22256 | JS |

**Sheet: Lines**

| VENDOR\_NO | INVOICE\_NO | LINE | TICKET\_NO | DELIV\_DATE | FROM | TO | PRODUCT | TONS | RATE | LINEHAUL | FUEL\_PCT | FUEL\_AMT | DET\_HRS | DET\_AMT | OTHER\_DESC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2104 | 0526-1 | 1 | 61502 | 2026-05-01 | SCV | COG | HOGF | 22.96 | 7.5 | 172.2 | 0.12 | 20.66 |   |   |   |
| 2104 | 0526-1 | 2 | 61507 | 2026-05-01 | DCL | AFY | BARK | 22.78 | 15.7 | 357.65 | 0.12 | 42.92 | 2 | 168 |   |
| 2104 | 0526-1 | 3 | 61512 | 2026-05-01 | AFY | COG | HOGF |   | 116 | 116 | 0.12 | 13.92 |   |   |   |
| 2104 | 0526-1 | 4 | 61515 | 2026-05-04 | DCL | AFY | BARK | 24.43 | 15.7 | 383.55 | 0.12 | 46.03 |   |   |   |
| 2104 | 0526-1 | 5 | 61524 | 2026-05-04 | DCL | AFY | BARK | 24.28 | 15.7 | 381.2 | 0.12 | 45.74 |   |   |   |
| 2104 | 0526-1 | 6 | 61532 | 2026-05-05 | SCV | COG | HOGF | 23.72 | 7.5 | 177.9 | 0.11 | 19.57 |   |   |   |
| 2104 | 0526-1 | 7 | 61543 | 2026-05-05 | SCV | COG | HOGF | 24.06 | 7.5 | 180.45 | 0.11 | 19.85 | 1.75 | 147 |   |
| 2104 | 0526-1 | 8 | 61547 | 2026-05-05 | AFY | COG | HOGF |   | 116 | 116 | 0.11 | 12.76 |   |   |   |
| 2104 | 0526-1 | 9 | 61551 | 2026-05-05 | AFY | COG | HOGF |   | 116 | 116 | 0.11 | 12.76 | 1 | 84 |   |
| 2104 | 0526-1 | 10 | 61557 | 2026-05-06 | DCL | AFY | BARK | 22.68 | 15.7 | 356.08 | 0.11 | 39.17 |   |   |   |
| 2104 | 0526-1 | 11 | 61566 | 2026-05-06 | DCL | AFY | BARK | 22.83 | 15.7 | 358.43 | 0.11 | 39.43 |   |   |   |
| 2104 | 0526-1 | 12 | 61584 | 2026-05-07 | SCV | COG | HOGF | 23.58 | 7.5 | 176.85 | 0.11 | 19.45 |   |   |   |
| 2104 | 0526-1 | 13 | 61589 | 2026-05-07 | DCL | AFY | BARK | 24.08 | 15.7 | 378.06 | 0.11 | 41.59 | 1.75 | 147 |   |
| 2104 | 0526-1 | 14 | 61594 | 2026-05-07 | AFY | COG | HOGF |   | 116 | 116 | 0.11 | 12.76 |   |   |   |
| 2104 | 0526-1 | 15 | 61597 | 2026-05-08 | SCV | COG | HOGF | 22.57 | 7.5 | 169.28 | 0.11 | 18.62 |   |   |   |
| 2104 | 0526-1 | 16 | 61608 | 2026-05-08 | DCL | AFY | BARK | 22.42 | 15.7 | 351.99 | 0.11 | 38.72 |   |   |   |
| 2104 | 0526-1 | 17 | 61615 | 2026-05-08 | AFY | COG | HOGF |   | 116 | 116 | 0.11 | 12.76 | 1 | 84 |   |
| 2104 | 0526-1 | 18 | 61620 | 2026-05-11 | DCL | AFY | BARK | 22.31 | 15.7 | 350.27 | 0.11 | 38.53 |   |   |   |
| 2104 | 0526-1 | 19 | 61630 | 2026-05-11 | DCL | AFY | BARK | 24.57 | 15.7 | 385.75 | 0.11 | 42.43 |   |   |   |
| 2104 | 0526-1 | 20 | 16645 | 2026-05-12 | SCV | COG | HOGF | 24.86 | 7.5 | 186.45 | 0.1 | 18.65 | 0.5 | 42 |   |
| 2104 | 0526-1 | 21 | 61652 | 2026-05-12 | SCV | COG | HOGF | 22.94 | 7.5 | 172.05 | 0.1 | 17.21 |   |   |   |
| 2104 | 0526-1 | 22 | 61655 | 2026-05-12 | AFY | COG | HOGF |   | 116 | 116 | 0.1 | 11.6 |   |   |   |
| 2104 | 0526-1 | 23 | 61658 | 2026-05-12 | AFY | COG | HOGF |   | 116 | 116 | 0.1 | 11.6 | 1 | 84 |   |
| 2104 | 0526-1 | 24 | 61668 | 2026-05-13 | DCL | AFY | BARK | 25.09 | 15.7 | 393.91 | 0.1 | 39.39 | 2.5 | 210 |   |
| 2104 | 0526-1 | 25 | 61677 | 2026-05-13 | DCL | AFY | BARK | 22.87 | 15.7 | 359.06 | 0.1 | 35.91 |   |   |   |
| 2104 | 0526-1 | 26 | 61704 | 2026-05-15 | SCV | COG | HOGF | 22.52 | 7.5 | 168.9 | 0.1 | 16.89 |   |   |   |
| 2104 | 0526-1 | 27 | 61708 | 2026-05-15 | SCV | COG | HOGF | 24.22 | 7.5 | 181.65 | 0.1 | 18.17 |   |   |   |
| 2104 | 0526-1 | 28 | 61711 | 2026-05-15 | AFY | COG | HOGF |   | 116 | 116 | 0.1 | 11.6 |   |   |   |
| 2104 | 0526-1 | 29 | 61715 | 2026-05-15 | AFY | COG | HOGF |   | 116 | 116 | 0.1 | 11.6 |   |   |   |
| 2111 | 8841 | 1 | 61477 | 2026-04-30 | KES | BPK | SAWD | 23.16 | 18.35 | 424.99 | 0.12 | 51 |   |   |   |
| 2111 | 8841 | 2 | 61494 | 2026-05-01 | KES | CBD | CHIP | 23.68 | 39.35 | 931.81 | 0.12 | 111.82 |   |   |   |
| 2111 | 8841 | 3 | 61500 | 2026-05-01 | AFY | BUT | BFIN | 24.03 | 25.95 | 623.58 | 0.12 | 74.83 |   |   | LIVE FLOOR |
| 2111 | 8841 | 4 | 61504 | 2026-05-01 | DCL | BPK | SAWD | 25.14 | 30.1 | 756.71 | 0.12 | 90.81 |   |   |   |
| 2111 | 8841 | 5 | 61509 | 2026-05-01 | LNK | AFY | SHAV | 17.48 | 26.15 | 457.1 | 0.12 | 54.85 |   |   |   |
| 2111 | 8841 | 6 | 61514 | 2026-05-04 | CAN | CBD | CHIP | 23.07 | 22.9 | 618.3 | 0.12 | 74.2 |   |   |   |
| 2111 | 8841 | 7 | 61518 | 2026-05-04 | SCV | CBD | CHIP | 23.48 | 35.95 | 844.11 | 0.12 | 101.29 |   |   |   |
| 2111 | 8841 | 8 | 61527 | 2026-05-04 | CAN | AFY | BARK | 23.54 | 20.2 | 475.51 | 0.12 | 57.06 | 0.5 | 42 |   |
| 2111 | 8841 | 9 | 61529 | 2026-05-05 | SCV | CBD | CHIP | 23.7 | 35.95 | 852.02 | 0.11 | 93.72 |   |   |   |
| 2111 | 8841 | 10 | 61531 | 2026-05-05 | KES | BPK | SAWD | 24.94 | 18.9 | 471.37 | 0.11 | 51.85 |   |   |   |
| 2111 | 8841 | 11 | 61533 | 2026-05-05 | KES | BPK | SAWD | 23.86 | 18.9 | 450.95 | 0.11 | 49.6 |   |   |   |
| 2111 | 8841 | 12 | 61542 | 2026-05-05 | LNK | AFY | SHAV | 15.96 | 26.15 | 417.35 | 0.11 | 45.91 |   |   |   |
| 2111 | 8841 | 13 | 61544 | 2026-05-05 | KES | BPK | SAWD | 22.47 | 18.9 | 424.68 | 0.11 | 46.71 |   |   |   |
| 2111 | 8841 | 14 | 61552 | 2026-05-06 | AFY | BUT | BFIN | 24.73 | 25.95 | 641.74 | 0.11 | 70.59 |   |   | LIVE FLOOR |
| 2111 | 8841 | 15 | 61554 | 2026-05-06 | SCV | CBD | CHIP | 24.29 | 35.95 | 873.23 | 0.11 | 96.06 |   |   |   |
| 2111 | 8841 | 16 | 61555 | 2026-05-06 | KES | CBD | CHIP | 24.68 | 39.35 | 971.16 | 0.11 | 106.83 |   |   |   |
| 2111 | 8841 | 17 | 61567 | 2026-05-06 | LNK | AFY | SHAV | 16.17 | 26.15 | 422.85 | 0.11 | 46.51 |   |   |   |
| 2111 | 8841 | 18 | 61576 | 2026-05-07 | DCL | AFY | BARK | 24.27 | 15.7 | 381.04 | 0.11 | 41.91 |   |   |   |
| 2111 | 8841 | 19 | 61583 | 2026-05-07 | KES | CBD | CHIP | 23.87 | 39.35 | 939.28 | 0.11 | 103.32 |   |   |   |
| 2111 | 8841 | 20 | 61590 | 2026-05-07 | DCL | AFY | BARK | 24.46 | 15.7 | 384.02 | 0.11 | 42.24 |   |   |   |
| 2111 | 8841 | 21 | 61596 | 2026-05-08 | DCL | BPK | SAWD | 24.75 | 30.1 | 744.98 | 0.11 | 81.95 |   |   |   |
| 2111 | 8841 | 22 | 61599 | 2026-05-08 | AFY | BUT | BFIN | 24.22 | 25.95 | 628.51 | 0.11 | 69.14 |   |   | LIVE FLOOR |
| 2111 | 8841 | 23 | 61603 | 2026-05-08 | SCV | CBD | CHIP | 23.33 | 35.95 | 838.71 | 0.11 | 92.26 | 1.25 | 105 |   |
| 2111 | 8857 | 1 | 61617 | 2026-05-11 | KES | CBD | CHIP | 24.39 | 39.35 | 959.75 | 0.11 | 105.57 |   |   |   |
| 2111 | 8857 | 2 | 61624 | 2026-05-11 | DCL | BPK | SAWD | 24 | 30.1 | 722.4 | 0.11 | 79.46 |   |   |   |
| 2111 | 8857 | 3 | 61626 | 2026-05-11 | KES | BPK | SAWD | 24.55 | 18.9 | 464 | 0.11 | 51.04 | 1 | 84 |   |
| 2111 | 8857 | 4 | 61631 | 2026-05-11 | LNK | DRY | SHAV | 14.74 | 34.4 | 507.06 | 0.11 | 55.78 |   |   | LIVE FLOOR |
| 2111 | 8857 | 5 | 61635 | 2026-05-12 | KES | BPK | SAWD | 22.57 | 18.9 | 426.57 | 0.1 | 42.66 |   |   |   |
| 2111 | 8857 | 6 | 61637 | 2026-05-12 | SCV | CBD | CHIP | 24.06 | 35.95 | 864.96 | 0.1 | 86.5 |   |   |   |
| 2111 | 8857 | 7 | 61640 | 2026-05-12 | AFY | BUT | BFIN | 23.65 | 25.95 | 613.72 | 0.1 | 61.37 | 0.25 | 21 | LIVE FLOOR |

… (160 more rows and more columns in the original file)

## hauler\_vendors.csv

[Open the file](inputs/hauler_vendors.csv) · CSV table, 1 KB

| VENDOR\_NO | NAME | CONTACT | PHONE | ADDRESS | PAYTO\_NO | STATUS | COI\_EXPIRES | NOTES |
|---|---|---|---|---|---|---|---|---|
| 2104 | Crabtree Chip Haul | Terry Crabtree | 541-555-0143 | PO Box 388, Eagle Point OR 97524 | 2104 | A | 09/30/2026 | Owner-operator, 1 truck |
| 2109 | Trail Creek Trucking |   | 541-555-0118 | PO Box 71, Trail OR 97541 | 2109 | I | 12/31/2024 | Retired 2024 |
| 2111 | Howell &amp; Sons Trucking LLC | Joseph Howell | 541-555-0162 | 4410 Foothill Rd, Central Point OR 97502 | 2111 | A | 03/01/2027 |   |
| 2118 | Little Butte Transport Inc | Selam Little | 541-555-0177 | 7725 Agate Rd, White City OR 97503 | 2118 | A | 11/15/2026 |   |
| 2126 | Sams Valley Hauling LLC | Jesse Fields | 541-555-0109 | PO Box 1204, Gold Hill OR 97525 | 2940 | A | 08/01/2026 | Receivables assigned eff 02/01/2026 - pay factor, see 2940 |
| 2133 | Evans Creek Trucking | Office | 541-555-0186 | PO Box 655, Rogue River OR 97537 | 2133 | A | 01/15/2027 |   |
| 2940 | Siskiyou Receivables Funding | Remittance Desk | 541-555-0130 | PO Box 4417, Medford OR 97501 | 2940 | A |   | Factor for 2126. Not a hauler |

## paid\_tickets\_register.csv

[Open the file](inputs/paid_tickets_register.csv) · CSV table, 36 KB

| RUN\_ID | VENDOR\_NO | INVOICE\_NO | TICKET\_NO | DELIV\_DATE | AMT\_PAID | PAID\_DATE |
|---|---|---|---|---|---|---|
| HP2603B | 2104 | 0326-2 | 60827 | 03/16/2026 | 239.79 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60828 | 03/16/2026 | 190.50 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60833 | 03/16/2026 | 124.32 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60835 | 03/16/2026 | 124.32 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60844 | 03/17/2026 | 202.60 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60849 | 03/17/2026 | 194.91 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60854 | 03/17/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60858 | 03/17/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60869 | 03/18/2026 | 191.73 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60871 | 03/18/2026 | 404.29 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60878 | 03/18/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60885 | 03/19/2026 | 197.04 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60890 | 03/19/2026 | 375.76 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60892 | 03/19/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60897 | 03/20/2026 | 204.81 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60909 | 03/20/2026 | 246.79 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60916 | 03/20/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60919 | 03/20/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60924 | 03/23/2026 | 192.79 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60932 | 03/23/2026 | 194.76 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60934 | 03/23/2026 | 209.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60940 | 03/23/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60951 | 03/24/2026 | 203.34 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60954 | 03/24/2026 | 404.97 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60963 | 03/24/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60973 | 03/25/2026 | 204.81 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60976 | 03/25/2026 | 411.29 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60982 | 03/25/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60988 | 03/26/2026 | 185.60 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 60999 | 03/26/2026 | 429.90 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61006 | 03/26/2026 | 125.44 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61014 | 03/27/2026 | 405.31 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61023 | 03/27/2026 | 405.82 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61027 | 03/30/2026 | 413.68 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61042 | 03/30/2026 | 403.26 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61057 | 03/31/2026 | 208.17 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61062 | 03/31/2026 | 400.31 | 04/06/2026 |
| HP2603B | 2104 | 0326-2 | 61065 | 03/31/2026 | 126.56 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60820 | 03/16/2026 | 589.09 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60821 | 03/16/2026 | 806.08 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60824 | 03/16/2026 | 475.20 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60831 | 03/16/2026 | 612.05 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60834 | 03/16/2026 | 505.17 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60840 | 03/17/2026 | 922.08 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60841 | 03/17/2026 | 607.11 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60856 | 03/17/2026 | 539.15 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60861 | 03/18/2026 | 393.87 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60863 | 03/18/2026 | 534.63 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60870 | 03/18/2026 | 463.24 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60873 | 03/18/2026 | 413.34 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60874 | 03/18/2026 | 770.73 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60876 | 03/18/2026 | 516.26 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60882 | 03/19/2026 | 1007.99 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60899 | 03/20/2026 | 719.92 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60900 | 03/20/2026 | 820.68 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60908 | 03/20/2026 | 524.18 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60913 | 03/20/2026 | 398.27 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60915 | 03/20/2026 | 465.12 | 04/06/2026 |
| HP2603B | 2111 | 8752 | 60922 | 03/23/2026 | 612.71 | 04/06/2026 |

… (593 more rows in the original file)

## scale\_tickets\_0416-0515.csv

[Open the file](inputs/scale_tickets_0416-0515.csv) · CSV table, 44 KB

| TICKET\_NO | STATUS | HAULER | TRUCK | EQUIP | PRODUCT | FROM | TO | SHIP\_DATE | LOAD\_IN | LOAD\_OUT | ORIG\_NET\_LB | DELIV\_DATE | UNLD\_IN | UNLD\_OUT | DEST\_GROSS\_LB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61288 | C | 2133 | EC9 | CV | CHIP | CAN | CBD | 04/16/2026 | 05:02 | 05:41 | 46140 | 04/16/2026 | 08:01 | 08:35 | 75620 |
| 61289 | C | 2111 | H21 | CV | CHIP | SCV | CBD | 04/16/2026 | 05:22 | 05:55 | 48100 | 04/16/2026 | 09:21 | 10:16 | 77460 |
| 61290 | C | 2126 | SV2 | CV | CHIP | SCV | CBD | 04/16/2026 | 05:28 | 05:58 | 45520 | 04/16/2026 | 09:26 | 10:15 | 74100 |
| 61291 | C | 2111 | H27 | WF | BFIN | AFY | BUT | 04/16/2026 | 05:23 | 06:15 | 47920 | 04/16/2026 | 08:42 | 09:15 |   |
| 61292 | C | 2118 | LB5 | CV | CHIP | SCV | CBD | 04/16/2026 | 06:02 | 06:36 | 47080 | 04/16/2026 | 10:10 | 10:50 | 76700 |
| 61293 | C | 2118 | LB8 | WF | SAWD | KES | BPK | 04/16/2026 | 06:16 | 06:39 | 48720 | 04/16/2026 | 08:20 | 08:55 | 78620 |
| 61294 | C | 2118 | LB3 | WF | SAWD | KES | BPK | 04/16/2026 | 06:17 | 06:45 | 50220 | 04/16/2026 | 08:33 | 08:58 | 79700 |
| 61295 | C | 2118 | LB6 | CV | CHIP | KES | CBD | 04/16/2026 | 06:06 | 06:48 | 46360 | 04/16/2026 | 10:42 | 12:02 | 75700 |
| 61296 | C | 2133 | EC7 | CV | CHIP | CAN | CBD | 04/16/2026 | 06:17 | 06:51 | 48200 | 04/16/2026 | 09:12 | 09:46 | 77460 |
| 61297 | C | 2126 | SV1 | CV | SAWD | DCL | BPK | 04/16/2026 | 06:26 | 07:11 | 49500 | 04/16/2026 | 10:04 | 10:53 | 78900 |
| 61298 | C | 2111 | H24 | CV | CHIP | SCV | CBD | 04/16/2026 | 06:30 | 08:55 | 50180 | 04/16/2026 | 12:31 | 13:53 | 79960 |
| 61299 | C | 2118 | LB8 | WF | SHAV | LNK | DRY | 04/16/2026 | 09:15 | 10:03 | 35460 | 04/16/2026 | 12:35 | 13:02 |   |
| 61300 | C | 2118 | LB3 | WF | SHAV | LNK | AFY | 04/16/2026 | 09:18 | 10:12 | 31460 | 04/16/2026 | 11:52 | 12:43 | 61980 |
| 61301 | C | 2111 | H27 | WF | SHAV | LNK | AFY | 04/16/2026 | 10:05 | 10:38 | 32080 | 04/16/2026 | 12:21 | 13:08 | 61960 |
| 61302 | C | 2133 | EC9 | CV | BARK | CAN | AFY | 04/16/2026 | 10:45 | 11:09 | 48880 | 04/16/2026 | 13:00 | 13:46 | 77860 |
| 61303 | C | 2133 | EC7 | CV | BARK | CAN | AFY | 04/16/2026 | 11:56 | 12:38 | 47100 | 04/16/2026 | 14:31 | 14:57 | 75860 |
| 61304 | C | 2133 | EC7 | CV | BARK | DCL | AFY | 04/17/2026 | 05:07 | 05:29 | 50280 | 04/17/2026 | 06:58 | 07:53 | 79620 |
| 61305 | C | 2126 | SV2 | CV | CHIP | SCV | CBD | 04/17/2026 | 05:14 | 05:53 | 50300 | 04/17/2026 | 09:21 | 10:11 | 79420 |
| 61306 | C | 2118 | LB8 | WF | BFIN | AFY | BUT | 04/17/2026 | 05:05 | 05:56 | 47220 | 04/17/2026 | 08:24 | 08:53 |   |
| 61307 | C | 2118 | LB5 | CV | CHIP | CAN | CBD | 04/17/2026 | 05:41 | 06:33 | 50060 | 04/17/2026 | 08:54 | 09:34 | 79960 |
| 61308 | C | 2111 | H21 | CV | SAWD | KES | BPK | 04/17/2026 | 06:27 | 07:02 | 45700 | 04/17/2026 | 08:50 | 09:21 | 75180 |
| 61309 | C | 2104 | C1 | CV | HOGF | SCV | COG | 04/17/2026 | 06:27 | 07:09 | 48320 | 04/17/2026 | 07:38 | 08:34 | 77860 |
| 61310 | C | 2111 | H24 | CV | CHIP | KES | CBD | 04/17/2026 | 06:36 | 07:16 | 48480 | 04/17/2026 | 11:05 | 11:31 | 77720 |
| 61311 | C | 2133 | EC9 | CV | CHIP | SCV | CBD | 04/17/2026 | 06:30 | 07:20 | 48400 | 04/17/2026 | 10:46 | 11:24 | 77040 |
| 61312 | C | 2126 | SV1 | CV | HOGF | SCV | COG | 04/17/2026 | 06:35 | 07:24 | 50040 | 04/17/2026 | 07:54 | 08:22 | 79900 |
| 61313 | C | 2118 | LB3 | WF | BFIN | AFY | BUT | 04/17/2026 | 05:20 | 07:43 | 49520 | 04/17/2026 | 10:05 | 11:01 |   |
| 61314 | C | 2126 | SV1 | CV | HOGF | SCV | COG | 04/17/2026 | 08:47 | 09:15 | 46920 | 04/17/2026 | 09:40 | 10:26 | 76160 |
| 61315 | C | 2104 | C1 | CV | HOGF | SCV | COG | 04/17/2026 | 08:59 | 09:25 | 49720 | 04/17/2026 | 09:57 | 10:28 | 79960 |
| 61316 | C | 2133 | EC7 | CV | BARK | DCL | AFY | 04/17/2026 | 09:08 | 10:03 | 44680 | 04/17/2026 | 11:26 | 12:22 | 74220 |
| 61317 | C | 2118 | LB8 | WF | SHAV | LNK | AFY | 04/17/2026 | 09:43 | 10:07 | 32940 | 04/17/2026 | 11:51 | 12:17 | 62900 |
| 61318 | C | 2111 | H21 | CV | SHAV | LNK | AFY | 04/17/2026 | 09:41 | 10:37 | 29860 | 04/17/2026 | 12:21 | 12:45 | 59160 |
| 61319 | C | 2126 | SV1 | CV | HOGF | AFY | COG | 04/17/2026 | 10:36 | 11:01 | 48300 | 04/17/2026 | 11:17 | 11:42 | 78480 |
| 61320 | C | 2104 | C1 | CV | HOGF | AFY | COG | 04/17/2026 | 10:38 | 11:13 | 48080 | 04/17/2026 | 11:20 | 11:44 | 78060 |
| 61321 | C | 2118 | LB5 | CV | BARK | CAN | AFY | 04/17/2026 | 11:44 | 12:12 | 49580 | 04/17/2026 | 14:04 | 14:43 | 79300 |
| 61322 | C | 2118 | LB3 | WF | SHAV | LNK | AFY | 04/17/2026 | 11:51 | 12:32 | 30200 | 04/17/2026 | 14:19 | 14:55 | 60080 |
| 61323 | C | 2104 | C1 | CV | HOGF | AFY | COG | 04/17/2026 | 11:54 | 12:46 | 49460 | 04/17/2026 | 12:55 | 13:48 | 78400 |
| 61324 | C | 2111 | H24 | CV | CHIP | KES | CBD | 04/20/2026 | 05:12 | 05:52 | 46980 | 04/20/2026 | 09:43 | 10:18 | 76920 |
| 61325 | C | 2118 | LB8 | WF | SHAV | LNK | DRY | 04/20/2026 | 05:03 | 05:56 | 27000 | 04/20/2026 | 08:20 | 08:47 |   |
| 61326 | C | 2126 | SV1 | CV | SAWD | KES | BPK | 04/20/2026 | 05:07 | 06:02 | 50220 | 04/20/2026 | 07:49 | 08:26 | 79240 |
| 61327 | C | 2111 | H27 | WF | BFIN | AFY | BUT | 04/20/2026 | 05:37 | 06:08 | 48880 | 04/20/2026 | 08:35 | 09:13 |   |
| 61328 | C | 2118 | LB5 | CV | SAWD | DCL | BPK | 04/20/2026 | 05:19 | 06:09 | 48480 | 04/20/2026 | 09:09 | 09:46 | 77220 |
| 61329 | C | 2118 | LB3 | WF | BFIN | AFY | BUT | 04/20/2026 | 05:38 | 06:19 | 48940 | 04/20/2026 | 08:39 | 09:09 |   |
| 61330 | C | 2104 | C1 | CV | HOGF | SCV | COG | 04/20/2026 | 05:59 | 06:30 | 46500 | 04/20/2026 | 06:54 | 07:18 | 75780 |
| 61331 | C | 2133 | EC9 | CV | CHIP | SCV | CBD | 04/20/2026 | 05:53 | 06:45 | 44840 | 04/20/2026 | 10:18 | 10:49 | 74800 |
| 61332 | C | 2118 | LB6 | CV | CHIP | SCV | CBD | 04/20/2026 | 06:11 | 07:01 | 49820 | 04/20/2026 | 10:34 | 10:58 | 78760 |
| 61333 | C | 2111 | H21 | CV | SAWD | KES | BPK | 04/20/2026 | 06:36 | 07:20 | 48660 | 04/20/2026 | 09:01 | 09:55 | 77080 |
| 61334 | C | 2104 | C1 | CV | BARK | DCL | AFY | 04/20/2026 | 07:43 | 08:12 | 44780 | 04/20/2026 | 09:36 | 10:00 | 73620 |
| 61335 | C | 2126 | SV1 | CV | SHAV | LNK | AFY | 04/20/2026 | 08:46 | 09:23 | 34740 | 04/20/2026 | 11:04 | 11:59 | 63960 |
| 61336 | C | 2111 | H27 | WF | SHAV | LNK | AFY | 04/20/2026 | 10:03 | 10:35 | 32120 | 04/20/2026 | 12:17 | 12:53 | 62120 |
| 61337 | C | 2111 | H21 | CV | SHAV | LNK | AFY | 04/20/2026 | 10:15 | 10:52 | 33640 | 04/20/2026 | 12:35 | 13:04 | 62940 |
| 61338 | C | 2104 | C1 | CV | HOGF | AFY | COG | 04/20/2026 | 10:05 | 10:56 | 47740 | 04/20/2026 | 11:02 | 11:24 | 77300 |
| 61339 | C | 2111 | H24 | CV | SAWD | DCL | BPK | 04/21/2026 | 05:31 | 05:54 | 44560 | 04/21/2026 | 08:48 | 09:19 | 74600 |
| 61340 | C | 2126 | SV1 | CV | BARK | DCL | AFY | 04/21/2026 | 05:51 | 06:18 | 46440 | 04/21/2026 | 07:44 | 08:33 | 76280 |
| 61341 | C | 2133 | EC7 | CV | CHIP | CAN | CBD | 04/21/2026 | 05:49 | 06:22 | 46920 | 04/21/2026 | 08:35 | 09:24 | 75740 |
| 61342 | C | 2118 | LB8 | WF | SAWD | KES | BPK | 04/21/2026 | 05:43 | 06:23 | 45940 | 04/21/2026 | 08:03 | 08:51 | 75600 |
| 61343 | C | 2118 | LB5 | CV | SAWD | KES | BPK | 04/21/2026 | 05:54 | 06:24 | 49600 | 04/21/2026 | 08:06 | 08:40 | 78580 |
| 61344 | C | 2111 | H21 | CV | CHIP | SCV | CBD | 04/21/2026 | 05:56 | 06:51 | 47340 | 04/21/2026 | 10:26 | 11:19 | 76380 |
| 61345 | C | 2118 | LB3 | WF | SAWD | KES | BPK | 04/21/2026 | 06:34 | 06:56 | 48260 | 04/21/2026 | 08:39 | 09:35 | 79100 |
| 61346 | C | 2118 | LB6 | CV | CHIP | SCV | CBD | 04/21/2026 | 06:32 | 07:00 | 48120 | 04/21/2026 | 10:33 | 11:01 | 77020 |

… (365 more rows and more columns in the original file)
