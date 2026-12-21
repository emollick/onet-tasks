# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Schedule\_B\_Aged\_Storage\_Terms.pdf

[Open the file](inputs/Schedule_B_Aged_Storage_Terms.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Carpenters Bayou Tubular Services  |  Schedule B - Aged Storage Terms  |  Rev. 2, March 2, 2026
Page 1 of 2
Schedule B - Aged Storage Terms
Carpenters Bayou Tubular Services, 8820 Sheldon Road, Houston, TX 77049
Attachment to the Yard Storage and Handling Agreement. Rev. 2, March 2, 2026.
1. Who this covers
1.1 These terms replace the flat monthly storage rate for a customer that has signed this Schedule, from the
effective date on that customer's signature page. Effective dates are always the first of a month. Months
before the effective date are not rebilled.
1.2 Free days, rates, tier start days and the yard minimum may be negotiated. Where a customer's signed
figures differ from the standard ones below, the signed figures apply.
2. Age of pipe
2.1 Age is counted in calendar days from receipt. The day the pipe is received is day 1.
2.2 Pipe already on the ground on the effective date keeps its original receipt date. Its age does not start over
and it gets no new free days.
2.3 Releases are taken from the oldest receipt first, within the same customer, yard and item.
2.4 Pipe moved between our yards keeps its receipt date. The oldest receipts are moved first, and in the
receiving yard the pipe takes its place by receipt date.
2.5 Recounts: a shortage comes off the oldest receipt, like a release. An overage is treated as a new receipt
on the recount date.
3. Standard tiers
Tier
Age of pipe
Rate per ton per month
Free
Day 1 through day 30
No charge
Tier 1
Day 31 through day 180
$1.45
Tier 2
Day 181 through day 365
$2.05
Tier 3
Day 366 and after
$3.10
4. Monthly charge
4.1 Storage is charged by the day on the tons on the ground at the close of that day, at the yard where they
are. Pipe released or moved out during a day is not counted at that yard for that day.
4.2 Each day's tons are charged at the tier for the pipe's age on that day. Pipe that passes from one tier to the
next during a month is charged at each rate for the days it was in that tier.
4.3 The daily rate is the monthly rate divided by the number of calendar days in the month.
4.4 The charge is worked out as total ton-days in the tier, times the monthly rate, divided by days in the
month, and rounded to the cent once for each item, yard and tier.
5. Yard minimum
5.1 The standard minimum is $250.00 per customer per yard per month. Where the storage charge at a yard,
all items together, is more than zero but less than the minimum, a top-up brings it to the minimum.
5.2 There is no minimum at a yard where nothing was chargeable that month, for example where all the pipe
was still in its free days.

--- page 2 of 2 ---
Carpenters Bayou Tubular Services  |  Schedule B - Aged Storage Terms  |  Rev. 2, March 2, 2026
Page 2 of 2
6. Worked example, April 2026, standard terms
One customer, one yard, one item. 60.000 tons were received October 12, 2025 (receipt A) and 80.000 tons
March 20, 2026 (receipt B). 25.000 tons are released April 21, 2026.
Receipt A reaches day 181 on April 10. Receipt B reaches day 31 on April 19. The release comes off receipt
A, the older one, leaving 35.000 tons of it from April 21.
Receipt
Dates
Days
Tons
Tier
Ton-days
A
April 1 - 9
9
60.000
Tier 1
540.000
A
April 10 - 20
11
60.000
Tier 2
660.000
A
April 21 - 30
10
35.000
Tier 2
350.000
B
April 1 - 18
18
80.000
Free
1,440.000
B
April 19 - 30
12
80.000
Tier 1
960.000
Ton-days
Calculation
Charge
Tier 1
1,500.000
1,500.000 x $1.45 / 30
$72.50
Tier 2
1,010.000
1,010.000 x $2.05 / 30
$69.02
Storage charge
$141.52
Top-up to yard minimum
$250.00 - $141.52
$108.48
Total for the yard
$250.00
7. Other charges
7.1 Handling in, handling out, yard-to-yard transfers, inspection and thread work are billed under Schedule A
and are not changed by this Schedule.
Issued by: Barbara Shaw, VP Commercial, Carpenters Bayou Tubular Services
Customer signature pages are kept on file with Commercial.
```

## cbts\_mart.db

[Open the file](inputs/cbts_mart.db) · SQLite database, 716 KB

**Table: dim\_yard** (3 rows)

| yard\_sk | yard\_code | yard\_name | city | state | zip | acres |
|---|---|---|---|---|---|---|
| 1 | 01 | Sheldon Road | Houston | TX | 77044 | 64 |
| 2 | 02 | Beaumont Highway | Houston | TX | 77049 | 38 |
| 3 | 03 | Hempstead Road | Houston | TX | 77040 | 22 |

**Table: dim\_item** (30 rows)

| item\_sk | item\_no | item\_desc | product\_type | od | lb\_per\_ft | grade | end\_conn | length\_range |
|---|---|---|---|---|---|---|---|---|
| 1 | C1338-5450-J55-BTC | 13-3/8" 54.50# J55 BTC R3 CASING | CASING | 13-3/8" | 54.5 | J55 | BTC | R3 |
| 2 | C1338-6100-J55-BTC | 13-3/8" 61.00# J55 BTC R3 CASING | CASING | 13-3/8" | 61 | J55 | BTC | R3 |
| 3 | C1338-6800-L80-BTC | 13-3/8" 68.00# L80 BTC R3 CASING | CASING | 13-3/8" | 68 | L80 | BTC | R3 |
| 4 | C1600-7500-J55-BTC | 16" 75.00# J55 BTC R3 CASING | CASING | 16" | 75 | J55 | BTC | R3 |
| 5 | C2000-9400-K55-BTC | 20" 94.00# K55 BTC R3 CASING | CASING | 20" | 94 | K55 | BTC | R3 |
| 6 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | CASING | 9-5/8" | 36 | J55 | LTC | R3 |
| 7 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | CASING | 9-5/8" | 40 | J55 | LTC | R3 |
| 8 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | CASING | 9-5/8" | 40 | L80 | BTC | R3 |
| 9 | C0958-4700-P110-BTC | 9-5/8" 47.00# P110 BTC R3 CASING | CASING | 9-5/8" | 47 | P110 | BTC | R3 |
| 10 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | CASING | 8-5/8" | 32 | J55 | LTC | R3 |
| 11 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | CASING | 7-5/8" | 29.7 | P110 | BTC | R3 |
| 12 | C0700-2600-L80-LTC | 7" 26.00# L80 LTC R3 CASING | CASING | 7" | 26 | L80 | LTC | R3 |
| 13 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | CASING | 7" | 29 | P110 | BTC | R3 |
| 14 | C0700-3200-P110-BTC | 7" 32.00# P110 BTC R3 CASING | CASING | 7" | 32 | P110 | BTC | R3 |
| 15 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | CASING | 5-1/2" | 17 | P110 | BTC | R3 |

… (15 more rows in the original file)

**Table: dim\_customer** (23 rows)

| customer\_sk | customer\_no | customer\_name | customer\_type | storage\_rate | bill\_storage | valid\_from | valid\_to | current\_flag |
|---|---|---|---|---|---|---|---|---|
| 1 | 10001 | CBTS House Stock | HOUSE | 0 | N | 2022-12-31 | 9999-12-31 | Y |
| 2 | 10112 | Palo Verde Draw Operating | OPERATOR | 1.65 | Y | 2022-12-31 | 9999-12-31 | Y |
| 3 | 10118 | Tres Cruces Operating Co | OPERATOR | 1.65 | Y | 2022-12-31 | 9999-12-31 | Y |
| 4 | 10125 | Caprock Rim Resources | OPERATOR | 1.6 | Y | 2022-12-31 | 9999-12-31 | Y |
| 5 | 10131 | Gulf Meridian Tubulars | DISTRIBUTOR | 1.4 | Y | 2022-12-31 | 2024-12-31 | N |
| 6 | 10140 | Lone Mesa Exploration | OPERATOR | 1.75 | Y | 2022-12-31 | 9999-12-31 | Y |
| 7 | 10147 | Westbank Pipe &amp; Supply | DISTRIBUTOR | 1.5 | Y | 2022-12-31 | 9999-12-31 | Y |
| 8 | 10153 | Sabine Crest Petroleum | OPERATOR | 1.6 | Y | 2022-12-31 | 2023-12-31 | N |
| 9 | 10160 | Nueces Ridge Oil &amp; Gas | OPERATOR | 1.7 | Y | 2022-12-31 | 9999-12-31 | Y |
| 10 | 10166 | Armistead OCTG Distributors | DISTRIBUTOR | 1.45 | Y | 2022-12-31 | 9999-12-31 | Y |
| 11 | 10171 | Frio Bend Operating | OPERATOR | 1.75 | Y | 2022-12-31 | 9999-12-31 | Y |
| 12 | 10178 | Matagorda Offshore Services | SERVICE | 1.85 | Y | 2022-12-31 | 9999-12-31 | Y |
| 13 | 10184 | Blackland Drilling Supply | DISTRIBUTOR | 1.55 | Y | 2022-12-31 | 2025-06-30 | N |
| 14 | 10190 | Kestrel Tubular Trading | DISTRIBUTOR | 1.5 | Y | 2022-12-31 | 9999-12-31 | Y |
| 15 | 10197 | Pinto Creek Energy | OPERATOR | 1.65 | Y | 2022-12-31 | 2023-12-31 | N |

… (8 more rows in the original file)

**Table: dim\_date** (1,462 rows)

| date\_key | full\_date | cal\_year | cal\_month | month\_name | day\_of\_week | month\_end\_flag |
|---|---|---|---|---|---|---|
| 20221231 | 2022-12-31 | 2022 | 12 | December | Sat | Y |
| 20230101 | 2023-01-01 | 2023 | 1 | January | Sun | N |
| 20230102 | 2023-01-02 | 2023 | 1 | January | Mon | N |
| 20230103 | 2023-01-03 | 2023 | 1 | January | Tue | N |
| 20230104 | 2023-01-04 | 2023 | 1 | January | Wed | N |
| 20230105 | 2023-01-05 | 2023 | 1 | January | Thu | N |
| 20230106 | 2023-01-06 | 2023 | 1 | January | Fri | N |
| 20230107 | 2023-01-07 | 2023 | 1 | January | Sat | N |
| 20230108 | 2023-01-08 | 2023 | 1 | January | Sun | N |
| 20230109 | 2023-01-09 | 2023 | 1 | January | Mon | N |
| 20230110 | 2023-01-10 | 2023 | 1 | January | Tue | N |
| 20230111 | 2023-01-11 | 2023 | 1 | January | Wed | N |
| 20230112 | 2023-01-12 | 2023 | 1 | January | Thu | N |
| 20230113 | 2023-01-13 | 2023 | 1 | January | Fri | N |
| 20230114 | 2023-01-14 | 2023 | 1 | January | Sat | N |

… (1,447 more rows in the original file)

**Table: dim\_charge\_code** (12 rows)

| charge\_code | charge\_desc | uom | gl\_account | active\_flag | added\_on |
|---|---|---|---|---|---|
| STG100 | STORAGE | TON | 4100-10 | Y | 2022-03-01 |
| STG210 | STORAGE AGED TIER 1 | TDY | 4100-20 | Y | 2026-04-27 |
| STG220 | STORAGE AGED TIER 2 | TDY | 4100-20 | Y | 2026-04-27 |
| STG230 | STORAGE AGED TIER 3 | TDY | 4100-20 | Y | 2026-04-27 |
| STG290 | STORAGE YARD MINIMUM | EA | 4100-30 | Y | 2026-04-27 |
| HDL110 | HANDLING IN | TON | 4200-10 | Y | 2022-03-01 |
| HDL120 | HANDLING OUT | TON | 4200-10 | Y | 2022-03-01 |
| HDL150 | YARD TO YARD TRANSFER | TON | 4200-20 | Y | 2022-03-01 |
| INS310 | DRIFT &amp; VISUAL | JT | 4300-10 | Y | 2022-03-01 |
| INS320 | EMI INSPECTION | JT | 4300-10 | Y | 2022-03-01 |
| THD410 | THREAD CLEAN &amp; DOPE | EA | 4300-20 | Y | 2022-03-01 |
| STG150 | OUTSIDE RACK STORAGE | TON | 4100-10 | N | 2022-03-01 |

**Table: fact\_pipe\_movement** (3,859 rows)

| movement\_sk | movement\_date\_key | customer\_sk | yard\_sk | item\_sk | movement\_type | ticket\_no | reference | joints | footage | net\_tons | void\_flag | load\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100001 | 20221231 | 3 | 1 | 20 | OPB | OPENING | CUTOVER BAL | 265 | 11420.6 | 66.24 | N | 2022-12-31 23:15:00 |
| 100002 | 20221231 | 4 | 1 | 17 | OPB | OPENING | CUTOVER BAL | 454 | 19906.7 | 228.928 | N | 2022-12-31 23:15:00 |
| 100003 | 20221231 | 4 | 1 | 4 | OPB | OPENING | CUTOVER BAL | 165 | 6793.35 | 254.751 | N | 2022-12-31 23:15:00 |
| 100004 | 20221231 | 4 | 1 | 6 | OPB | OPENING | CUTOVER BAL | 293 | 12620.2 | 227.164 | N | 2022-12-31 23:15:00 |
| 100005 | 20221231 | 4 | 2 | 10 | OPB | OPENING | CUTOVER BAL | 159 | 6745.06 | 107.921 | N | 2022-12-31 23:15:00 |
| 100006 | 20221231 | 4 | 1 | 15 | OPB | OPENING | CUTOVER BAL | 477 | 20909.7 | 177.732 | N | 2022-12-31 23:15:00 |
| 100007 | 20221231 | 5 | 1 | 26 | OPB | OPENING | CUTOVER BAL | 434 | 13550.7 | 63.011 | N | 2022-12-31 23:15:00 |
| 100008 | 20221231 | 5 | 2 | 23 | OPB | OPENING | CUTOVER BAL | 491 | 15484 | 50.323 | N | 2022-12-31 23:15:00 |
| 100009 | 20221231 | 5 | 1 | 13 | OPB | OPENING | CUTOVER BAL | 122 | 5258.74 | 76.252 | N | 2022-12-31 23:15:00 |
| 100010 | 20221231 | 5 | 1 | 8 | OPB | OPENING | CUTOVER BAL | 203 | 8742.91 | 174.858 | N | 2022-12-31 23:15:00 |
| 100011 | 20221231 | 5 | 1 | 24 | OPB | OPENING | CUTOVER BAL | 443 | 13985.4 | 45.452 | N | 2022-12-31 23:15:00 |
| 100012 | 20221231 | 5 | 1 | 17 | OPB | OPENING | CUTOVER BAL | 307 | 13485.5 | 155.083 | N | 2022-12-31 23:15:00 |
| 100013 | 20221231 | 5 | 1 | 20 | OPB | OPENING | CUTOVER BAL | 212 | 9156.43 | 53.107 | N | 2022-12-31 23:15:00 |
| 100014 | 20221231 | 5 | 1 | 21 | OPB | OPENING | CUTOVER BAL | 147 | 6351.28 | 42.871 | N | 2022-12-31 23:15:00 |
| 100015 | 20221231 | 5 | 2 | 21 | OPB | OPENING | CUTOVER BAL | 162 | 7005 | 47.284 | N | 2022-12-31 23:15:00 |

… (3,844 more rows in the original file)

**Table: fact\_month\_end\_inventory** (4,409 rows)

| month\_end\_date\_key | customer\_sk | yard\_sk | item\_sk | joints | footage | net\_tons |
|---|---|---|---|---|---|---|
| 20221231 | 1 | 1 | 14 | 289 | 12308.8 | 196.941 |
| 20221231 | 1 | 1 | 22 | 206 | 8857.05 | 66.871 |
| 20221231 | 1 | 3 | 14 | 243 | 10379.6 | 166.073 |
| 20221231 | 1 | 3 | 21 | 445 | 19299.2 | 130.27 |
| 20221231 | 1 | 3 | 22 | 393 | 16906.4 | 127.643 |
| 20221231 | 3 | 1 | 20 | 265 | 11420.6 | 66.24 |
| 20221231 | 4 | 1 | 4 | 165 | 6793.35 | 254.751 |
| 20221231 | 4 | 1 | 6 | 293 | 12620.2 | 227.164 |
| 20221231 | 4 | 1 | 15 | 477 | 20909.7 | 177.732 |
| 20221231 | 4 | 1 | 17 | 454 | 19906.7 | 228.928 |
| 20221231 | 4 | 2 | 10 | 159 | 6745.06 | 107.921 |
| 20221231 | 5 | 1 | 8 | 203 | 8742.91 | 174.858 |
| 20221231 | 5 | 1 | 13 | 122 | 5258.74 | 76.252 |
| 20221231 | 5 | 1 | 17 | 307 | 13485.5 | 155.083 |
| 20221231 | 5 | 1 | 20 | 212 | 9156.43 | 53.107 |

… (4,394 more rows in the original file)

## mart\_table\_notes.md

[Open the file](inputs/mart_table_notes.md) · text, 4 KB

# Mart table notes - storage reporting

Thuy Santiago, Data & Reporting. Last touched 4/29/2026 (charge codes, upload layout).

`cbts_mart.db` is the nightly SQLite copy of the mart. The copy in this folder is from Sunday night, 5/3/2026, so it has April complete plus the first couple of days of May.

## Facts

### fact_pipe_movement
One row per ticket line, customer / yard / item. Everything that changes what is on the ground.

| column | notes |
|---|---|
| movement_sk | assigned in load order. Some tickets get keyed a day or two late, so it is not strictly in date order |
| movement_date_key | YYYYMMDD, the day the pipe physically moved. Use this one, not load_ts |
| customer_sk, yard_sk, item_sk | keys to the dims. customer_sk is the version in force on the movement date |
| movement_type | see below |
| ticket_no | yard ticket. The two halves of a yard transfer share one ticket number |
| reference | customer PO / AFE / work order |
| joints, footage, net_tons | signed: in is positive, out is negative. net_tons = footage x lb/ft / 2000, to 3 places |
| void_flag | Y = ticket was voided in the yard system (keyed twice, wrong customer). Leave these out |

Movement types:

| type | meaning | sign |
|---|---|---|
| OPB | balance carried over when the mart was started, dated 12/31/2022. No earlier receipt date was kept, so 12/31/2022 is the receipt date for this pipe | + |
| RCV | receipt, truck or rail | + |
| REL | release / load-out | - |
| TRO | transfer out to another of our yards | - |
| TRI | transfer in from another of our yards, always same day and same tons as its TRO | + |
| ADJ | recount adjustment | + or - |

### fact_month_end_inventory
Balance on the ground at close of the last day of each month, customer / yard / item. Built from the non-void movements. Only items with a balance have a row; an item that has gone to zero has no row for that month.

## Dims

**dim_customer** is type 2. A name or rate change closes the old row (valid_to) and opens a new customer_sk. `customer_no` is the one that stays put, so that is what to group on across time. `storage_rate` is the flat \$/ton/month. `bill_storage` = N is our own house stock.

**dim_item** one row per item_no. `lb_per_ft` is nominal weight with coupling.

**dim_yard** 01 Sheldon Road, 02 Beaumont Highway, 03 Hempstead Road.

**dim_date** 12/31/2022 to 12/31/2026.

**dim_charge_code** charge codes as set up in Sage, with unit of measure and GL account. The aged storage codes (STG210, STG220, STG230, STG290) went in 4/27/2026.

## Sage upload layout

Sage reads the file by column position. Header row, then one line per customer / yard / charge code, sorted in that order. No zero-amount lines.

| # | column | flat storage (STG100) | aged storage (STG210 / 220 / 230) | yard minimum (STG290) |
|---|---|---|---|---|
| 1 | BATCH | STG + YYYYMM | same | same |
| 2 | LINE | 1, 2, 3 ... through the whole file | same | same |
| 3 | CUSTNO | customer_no | same | same |
| 4 | INVDATE | last day of billing month, MM/DD/YYYY | same | same |
| 5 | CHGCODE | STG100 | by tier | STG290 |
| 6 | YARD | yard_code, 2 digits | same | same |
| 7 | QTY | month-end tons, 3 places | ton-days billed in that tier, 3 places | 1.000 |
| 8 | UOM | from dim_charge_code | same | same |
| 9 | RATE | \$/ton/month, 4 places | \$/ton/month for that tier, 4 places | same as AMOUNT, 4 places |
| 10 | AMOUNT | 2 places | 2 places | the top-up only, 2 places |
| 11 | GLACCT | from dim_charge_code | same | same |
| 12 | DESCR | charge_desc + MON YYYY, 40 characters max | same | same |

Sage does not recompute QTY x RATE, it takes AMOUNT as given.

## storage\_register.py

[Open the file](inputs/storage_register.py) · Python code, 9 KB

```
#!/usr/bin/env python3
"""
storage_register.py - monthly storage charge register

Carpenters Bayou Tubular Services - Data & Reporting

Reads the nightly mart copy and writes, for one billing month:
    storage_register_YYYY-MM.xlsx   Register + Summary tabs, for Billing to review
    storage_upload_YYYY-MM.csv      invoice lines for the Sage import

Usage:
    python storage_register.py --month 2026-03 --db cbts_mart.db --out .

Storage is month-end tons on the ground x the customer's flat $/ton/month rate.

Change log
    2022-03-14  A. Huang     first version
    2023-01-09  A. Huang     repointed to the mart (was reading the yard system directly)
    2023-08-02  A. Huang     bill_storage flag, so house stock drops out
    2024-11-19  T. Santiago  upload: skip zero lines, Sage rejects them
    2025-06-03  T. Santiago  Summary by customer and yard instead of customer only
"""
import argparse
import calendar
import csv
import datetime as dt
import os
import sqlite3
from collections import OrderedDict
from decimal import Decimal, ROUND_HALF_UP

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

COMPANY = "Carpenters Bayou Tubular Services"

CHARGE_CODE = "STG100"
GL_ACCOUNT = "4100-10"

# Sage reads these by position. Do not reorder.
UPLOAD_COLUMNS = ["BATCH", "LINE", "CUSTNO", "INVDATE", "CHGCODE", "YARD",
                  "QTY", "UOM", "RATE", "AMOUNT", "GLACCT", "DESCR"]

REGISTER_SQL = """
SELECT c.customer_no,
       c.customer_name,
       y.yard_code,
       i.item_no,
       i.item_desc,
       f.joints,
       f.footage,
       f.net_tons,
       c.storage_rate
  FROM fact_month_end_inventory f
  JOIN dim_customer c ON c.customer_sk = f.customer_sk
  JOIN dim_yard     y ON y.yard_sk     = f.yard_sk
  JOIN dim_item     i ON i.item_sk     = f.item_sk
 WHERE f.month_end_date_key = ?
   AND c.bill_storage = 'Y'
 ORDER BY c.customer_no, y.yard_code, i.item_no
"""


def dec(value, places="0.001"):
    """DB floats to Decimal at a fixed number of places."""
    return Decimal(str(value)).quantize(Decimal(places), rounding=ROUND_HALF_UP)


def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def month_end(month):
    year, mon = (int(p) for p in month.split("-"))
    return dt.date(year, mon, calendar.monthrange(year, mon)[1])


def date_key(d):
    return d.year * 10000 + d.month * 100 + d.day


def get_register(conn, last_day):
    rows = []
    for r in conn.execute(REGISTER_SQL, (date_key(last_day),)):
        tons = dec(r["net_tons"])
        rate = dec(r["storage_rate"], "0.0001")
        rows.append({
            "customer_no": r["customer_no"],
            "customer_name": r["customer_name"],
            "yard": r["yard_code"],
            "item_no": r["item_no"],
            "item_desc": r["item_desc"],
            "joints": r["joints"],
            "footage": dec(r["footage"], "0.01"),
            "tons": tons,
            "rate": rate,
            "charge": money(tons * rate),
        })
    return rows


def summarize(rows):
    """Roll the register up to customer / yard."""
    out = OrderedDict()
    for r in rows:
        key = (r["customer_no"], r["yard"])
        if key not in out:
            out[key] = {
                "customer_no": r["customer_no"],
                "customer_name": r["customer_name"],
                "yard": r["yard"],
                "rate": r["rate"],
                "items": 0,
                "tons": Decimal("0"),
                "charge": Decimal("0"),
            }
        s = out[key]
        s["items"] += 1
        s["tons"] += r["tons"]
        s["charge"] += r["charge"]
    return list(out.values())


# ---------------------------------------------------------------- workbook

HEAD_FILL = PatternFill("solid", fgColor="1F3A4D")
HEAD_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BODY_FONT = Font(name="Calibri", size=10)
BOLD_FONT = Font(name="Calibri", size=10, bold=True)
TOP_LINE = Border(top=Side(style="thin"))


def write_sheet(ws, title, last_day, columns, rows, total_fields):
    """columns = [(heading, field, width, number format or None), ...]"""
    ws["A1"] = "%s - %s" % (COMPANY, title)
    ws["A1"].font = Font(name="Calibri", size=13, bold=True)
    ws["A2"] = "Billing month: %s" % last_day.strftime("%B %Y")
    ws["A2"].font = BODY_FONT

    head = 4
    for c, (label, _, width, _) in enumerate(columns, 1):
        cell = ws.cell(head, c, label)
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(c)].width = width

    r = head
    for row in rows:
        r += 1
        for c, (_, field, _, fmt) in enumerate(columns, 1):
            cell = ws.cell(r, c, row[field])
            cell.font = BODY_FONT
            if fmt:
                cell.number_format = fmt

    r += 1
    ws.cell(r, 1, "Total").font = BOLD_FONT
    for c, (_, field, _, fmt) in enumerate(columns, 1):
        cell = ws.cell(r, c)
        cell.border = TOP_LINE
        if field in total_fields:
            cell.value = sum((row[field] for row in rows), Decimal("0"))
            cell.font = BOLD_FONT
            cell.number_format = fmt

    ws.freeze_panes = ws.cell(head + 1, 1)
    ws.auto_filter.ref = "A%d:%s%d" % (head, get_column_letter(len(columns)), r - 1)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "%d:%d" % (head, head)


def write_workbook(path, last_day, register, summary):
    wb = Workbook()
    wb.properties.creator = "CBTS Data & Reporting"

    ws = wb.active
    ws.title = "Register"
    write_sheet(ws, "Storage Charge Register", last_day, [
        ("Customer No", "customer_no", 11, None),
        ("Customer", "customer_name", 32, None),
        ("Yard", "yard", 7, None),
        ("Item No", "item_no", 22, None),
        ("Description", "item_desc", 38, None),
        ("Joints", "joints", 9, "#,##0"),
        ("Footage", "footage", 13, "#,##0.00"),
        ("Tons", "tons", 12, "#,##0.000"),
        ("Rate $/Ton/Mo", "rate", 10, "0.00"),
        ("Storage Charge", "charge", 13, "#,##0.00"),
    ], register, {"joints", "footage", "tons", "charge"})

    ws = wb.create_sheet("Summary")
    write_sheet(ws, "Storage Charge Summary", last_day, [
        ("Customer No", "customer_no", 11, None),
        ("Customer", "customer_name", 32, None),
        ("Yard", "yard", 7, None),
        ("Items", "items", 8, "#,##0"),
        ("Tons", "tons", 12, "#,##0.000"),
        ("Storage Charge", "charge", 13, "#,##0.00"),
    ], summary, {"items", "tons", "charge"})

    wb.save(path)


# ---------------------------------------------------------------- upload

def write_upload(path, last_day, summary):
    batch = "STG" + last_day.strftime("%Y%m")
    line = 0
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(UPLOAD_COLUMNS)
        for s in summary:
            if s["charge"] == 0:
                continue
            line += 1
            w.writerow([
                batch, line, s["customer_no"], last_day.strftime("%m/%d/%Y"),
                CHARGE_CODE, s["yard"],
                "%.3f" % s["tons"], "TON", "%.4f" % s["rate"], "%.2f" % s["charge"],
                GL_ACCOUNT,
                "STORAGE %s" % last_day.strftime("%b %Y").upper(),
            ])
    return line


def main():
    ap = argparse.ArgumentParser(description="Monthly storage charge register")
    ap.add_argument("--month", required=True, help="billing month, YYYY-MM")
    ap.add_argument("--db", default="cbts_mart.db", help="path to the mart copy")
    ap.add_argument("--out", default=".", help="output folder")
    args = ap.parse_args()

    last_day = month_end(args.month)
    conn = sqlite3.connect(args.db)
    conn.row_factory = sqlite3.Row

    register = get_register(conn, last_day)
    if not register:
        raise SystemExit("No month-end inventory for %s - has the snapshot been loaded?" % args.month)
    summary = summarize(register)

    xlsx = os.path.join(args.out, "storage_register_%s.xlsx" % args.month)
    upload = os.path.join(args.out, "storage_upload_%s.csv" % args.month)
    write_workbook(xlsx, last_day, register, summary)
    lines = write_upload(upload, last_day, summary)

    print("%s  %d register rows, %d upload lines, total $%s" % (
        args.month, len(register), lines,
        "{:,.2f}".format(sum(s["charge"] for s in summary))))


if __name__ == "__main__":
    main()
```

## storage\_register\_2026-03.xlsx

[Open the file](inputs/storage_register_2026-03.xlsx) · Excel workbook, 15 KB

**Sheet: Register**

| Carpenters Bayou Tubular Services - Storage Charge Register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Billing month: March 2026 |   |   |   |   |   |   |   |   |   |
| Customer No | Customer | Yard | Item No | Description | Joints | Footage | Tons | Rate \$/Ton/Mo | Storage Charge |
| 10112 | Palo Verde Draw Operating | 01 | C0700-2600-L80-LTC | 7" 26.00# L80 LTC R3 CASING | 251 | 10747.8 | 139.721 | 1.65 | 230.54 |
| 10112 | Palo Verde Draw Operating | 01 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 213 | 9139.91 | 164.518 | 1.65 | 271.45 |
| 10112 | Palo Verde Draw Operating | 01 | C0958-4700-P110-BTC | 9-5/8" 47.00# P110 BTC R3 CASING | 107 | 4539.34 | 106.675 | 1.65 | 176.01 |
| 10112 | Palo Verde Draw Operating | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 300 | 9417.33 | 30.606 | 1.65 | 50.5 |
| 10112 | Palo Verde Draw Operating | 02 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 139 | 6118.35 | 61.184 | 1.65 | 100.95 |
| 10112 | Palo Verde Draw Operating | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 101 | 4360.42 | 87.208 | 1.65 | 143.89 |
| 10112 | Palo Verde Draw Operating | 02 | C0958-4700-P110-BTC | 9-5/8" 47.00# P110 BTC R3 CASING | 153 | 6524.47 | 153.324 | 1.65 | 252.98 |
| 10112 | Palo Verde Draw Operating | 02 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 327 | 10333.8 | 33.585 | 1.65 | 55.42 |
| 10118 | Tres Cruces Operating Co | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 481 | 20788 | 120.57 | 1.65 | 198.94 |
| 10118 | Tres Cruces Operating Co | 01 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 375 | 16554.2 | 165.542 | 1.65 | 273.14 |
| 10118 | Tres Cruces Operating Co | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 224 | 9647.14 | 139.884 | 1.65 | 230.81 |
| 10118 | Tres Cruces Operating Co | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 101 | 4355.12 | 87.102 | 1.65 | 143.72 |
| 10118 | Tres Cruces Operating Co | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 619 | 19271 | 89.61 | 1.65 | 147.86 |
| 10118 | Tres Cruces Operating Co | 02 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 240 | 7584.52 | 24.65 | 1.65 | 40.67 |
| 10125 | Caprock Rim Resources | 01 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 477 | 20909.7 | 177.732 | 1.6 | 284.37 |
| 10125 | Caprock Rim Resources | 01 | C0512-2300-P110-BTC | 5-1/2" 23.00# P110 BTC R3 CASING | 164 | 7157.33 | 82.309 | 1.6 | 131.69 |
| 10125 | Caprock Rim Resources | 01 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | 344 | 14644.6 | 234.314 | 1.6 | 374.9 |
| 10125 | Caprock Rim Resources | 01 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 936 | 40148.9 | 722.681 | 1.6 | 1156.29 |
| 10125 | Caprock Rim Resources | 01 | C1600-7500-J55-BTC | 16" 75.00# J55 BTC R3 CASING | 165 | 6793.35 | 254.751 | 1.6 | 407.6 |
| 10125 | Caprock Rim Resources | 02 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | 137 | 5826.97 | 93.232 | 1.6 | 149.17 |
| 10131 | Gulf Meridian Tubulars | 01 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 212 | 9156.43 | 53.107 | 1.45 | 77.01 |
| 10131 | Gulf Meridian Tubulars | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 451 | 19402.5 | 281.336 | 1.45 | 407.94 |
| 10131 | Gulf Meridian Tubulars | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 149 | 6416.38 | 128.328 | 1.45 | 186.08 |
| 10131 | Gulf Meridian Tubulars | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 258 | 8126.1 | 26.408 | 1.45 | 38.29 |
| 10131 | Gulf Meridian Tubulars | 01 | T0312-0930-L80-EUE | 3-1/2" 9.30# L80 EUE R2 TUBING | 188 | 5845.75 | 27.182 | 1.45 | 39.41 |
| 10131 | Gulf Meridian Tubulars | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 356 | 15439.3 | 104.216 | 1.45 | 151.11 |
| 10131 | Gulf Meridian Tubulars | 02 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 208 | 6570.95 | 21.355 | 1.45 | 30.96 |
| 10140 | Lone Mesa Exploration | 02 | C0512-2000-L80-LTC | 5-1/2" 20.00# L80 LTC R3 CASING | 172 | 7484.79 | 74.848 | 1.75 | 130.98 |
| 10140 | Lone Mesa Exploration | 02 | C0512-2300-P110-BTC | 5-1/2" 23.00# P110 BTC R3 CASING | 563 | 24746 | 284.579 | 1.75 | 498.01 |
| 10140 | Lone Mesa Exploration | 02 | C0700-3200-P110-BTC | 7" 32.00# P110 BTC R3 CASING | 213 | 9073.33 | 145.173 | 1.75 | 254.05 |
| 10140 | Lone Mesa Exploration | 02 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 228 | 9876.93 | 146.673 | 1.75 | 256.68 |
| 10140 | Lone Mesa Exploration | 02 | C0858-3200-J55-LTC | 8-5/8" 32.00# J55 LTC R3 CASING | 258 | 10964.1 | 175.425 | 1.75 | 306.99 |
| 10140 | Lone Mesa Exploration | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 243 | 10468.6 | 209.371 | 1.75 | 366.4 |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 89 | 3823.41 | 55.44 | 1.5 | 83.16 |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 217 | 9416.82 | 139.84 | 1.5 | 209.76 |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 147 | 6379.27 | 127.585 | 1.5 | 191.38 |
| 10147 | Westbank Pipe &amp; Supply | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 263 | 11332.6 | 226.652 | 1.5 | 339.98 |
| 10147 | Westbank Pipe &amp; Supply | 01 | T0278-0650-J55-EUE | 2-7/8" 6.50# J55 EUE R2 TUBING | 239 | 7533.81 | 24.485 | 1.5 | 36.73 |
| 10147 | Westbank Pipe &amp; Supply | 03 | C0412-1160-P110-LTC | 4-1/2" 11.60# P110 LTC R3 CASING | 320 | 13804.1 | 80.064 | 1.5 | 120.1 |
| 10147 | Westbank Pipe &amp; Supply | 03 | C0412-1510-P110-BTC | 4-1/2" 15.10# P110 BTC R3 CASING | 237 | 10092.4 | 76.198 | 1.5 | 114.3 |
| 10147 | Westbank Pipe &amp; Supply | 03 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 231 | 9956.18 | 199.124 | 1.5 | 298.69 |
| 10153 | Sabine Crest Energy LLC | 01 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 161 | 7064.15 | 60.045 | 1.65 | 99.07 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-J55-LTC | 9-5/8" 40.00# J55 LTC R3 CASING | 51 | 2211.58 | 44.232 | 1.65 | 72.98 |
| 10153 | Sabine Crest Energy LLC | 01 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 427 | 18426.6 | 368.53 | 1.65 | 608.07 |
| 10153 | Sabine Crest Energy LLC | 01 | C1338-6100-J55-BTC | 13-3/8" 61.00# J55 BTC R3 CASING | 54 | 2301.68 | 70.202 | 1.65 | 115.83 |
| 10153 | Sabine Crest Energy LLC | 01 | C2000-9400-K55-BTC | 20" 94.00# K55 BTC R3 CASING | 205 | 8417.16 | 395.606 | 1.65 | 652.75 |
| 10153 | Sabine Crest Energy LLC | 01 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 557 | 17559.7 | 57.07 | 1.65 | 94.17 |
| 10153 | Sabine Crest Energy LLC | 02 | C0512-1700-P110-BTC | 5-1/2" 17.00# P110 BTC R3 CASING | 528 | 23168.5 | 196.932 | 1.65 | 324.94 |
| 10153 | Sabine Crest Energy LLC | 02 | C0958-4000-L80-BTC | 9-5/8" 40.00# L80 BTC R3 CASING | 130 | 5606.67 | 112.133 | 1.65 | 185.02 |
| 10153 | Sabine Crest Energy LLC | 02 | T0278-0650-L80-EUE | 2-7/8" 6.50# L80 EUE R2 TUBING | 285 | 8996.46 | 29.239 | 1.65 | 48.24 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0412-1350-P110-BTC | 4-1/2" 13.50# P110 BTC R3 CASING | 572 | 24767.2 | 167.177 | 1.7 | 284.2 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0512-2000-P110-BTC | 5-1/2" 20.00# P110 BTC R3 CASING | 698 | 30757.4 | 307.574 | 1.7 | 522.88 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 211 | 9077.38 | 131.619 | 1.7 | 223.75 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0758-2970-P110-BTC | 7-5/8" 29.70# P110 BTC R3 CASING | 137 | 5924.21 | 87.975 | 1.7 | 149.56 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | C0958-3600-J55-LTC | 9-5/8" 36.00# J55 LTC R3 CASING | 390 | 16769.8 | 301.858 | 1.7 | 513.16 |
| 10160 | Nueces Ridge Oil &amp; Gas | 03 | C0700-2600-L80-LTC | 7" 26.00# L80 LTC R3 CASING | 310 | 13264.6 | 172.44 | 1.7 | 293.15 |
| 10160 | Nueces Ridge Oil &amp; Gas | 03 | C0700-2900-P110-BTC | 7" 29.00# P110 BTC R3 CASING | 360 | 15458.7 | 224.15 | 1.7 | 381.06 |

… (54 more rows in the original file)

**Sheet: Summary**

| Carpenters Bayou Tubular Services - Storage Charge Summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Billing month: March 2026 |   |   |   |   |   |
| Customer No | Customer | Yard | Items | Tons | Storage Charge |
| 10112 | Palo Verde Draw Operating | 01 | 4 | 441.52 | 728.5 |
| 10112 | Palo Verde Draw Operating | 02 | 4 | 335.301 | 553.24 |
| 10118 | Tres Cruces Operating Co | 01 | 5 | 602.708 | 994.47 |
| 10118 | Tres Cruces Operating Co | 02 | 1 | 24.65 | 40.67 |
| 10125 | Caprock Rim Resources | 01 | 5 | 1471.79 | 2354.85 |
| 10125 | Caprock Rim Resources | 02 | 1 | 93.232 | 149.17 |
| 10131 | Gulf Meridian Tubulars | 01 | 5 | 516.361 | 748.73 |
| 10131 | Gulf Meridian Tubulars | 02 | 2 | 125.571 | 182.07 |
| 10140 | Lone Mesa Exploration | 02 | 6 | 1036.07 | 1813.11 |
| 10147 | Westbank Pipe &amp; Supply | 01 | 5 | 574.002 | 861.01 |
| 10147 | Westbank Pipe &amp; Supply | 03 | 3 | 355.386 | 533.09 |
| 10153 | Sabine Crest Energy LLC | 01 | 6 | 995.685 | 1642.87 |
| 10153 | Sabine Crest Energy LLC | 02 | 3 | 338.304 | 558.2 |
| 10160 | Nueces Ridge Oil &amp; Gas | 02 | 5 | 996.203 | 1693.55 |
| 10160 | Nueces Ridge Oil &amp; Gas | 03 | 2 | 396.59 | 674.21 |
| 10166 | Armistead OCTG Distributors | 01 | 5 | 702.042 | 1017.96 |
| 10166 | Armistead OCTG Distributors | 02 | 2 | 250.675 | 363.48 |
| 10171 | Frio Bend Operating | 01 | 5 | 1322.07 | 2313.63 |
| 10178 | Matagorda Offshore Services | 03 | 1 | 137.265 | 253.94 |
| 10184 | Blackland Supply &amp; Rental | 02 | 8 | 1355.42 | 2100.89 |
| 10184 | Blackland Supply &amp; Rental | 03 | 4 | 1225.39 | 1899.35 |
| 10190 | Kestrel Tubular Trading | 01 | 7 | 811.304 | 1216.97 |
| 10190 | Kestrel Tubular Trading | 02 | 5 | 554.249 | 831.37 |
| 10197 | Pinto Creek Energy | 01 | 2 | 545.093 | 926.66 |
| 10197 | Pinto Creek Energy | 03 | 1 | 27.862 | 47.37 |
| 10203 | San Bernard Midstream | 03 | 3 | 489.7 | 930.43 |
| 10209 | Switchgrass Completions | 02 | 2 | 353.606 | 636.49 |
| 10215 | Cypress Fork Resources | 01 | 4 | 711.308 | 1173.66 |
| 10215 | Cypress Fork Resources | 02 | 4 | 697.484 | 1150.85 |
| Total |   |   | 110 | 17486.8 | 28390.8 |

## storage\_terms.csv

[Open the file](inputs/storage_terms.csv) · CSV table, 1 KB

| customer\_no | customer\_name | effective\_from | effective\_to | free\_days | tier1\_rate | tier2\_from\_day | tier2\_rate | tier3\_from\_day | tier3\_rate | yard\_minimum | signed | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10118 | Tres Cruces Operating Co | 4/1/2026 |   | 30 | 1.45 | 181 | 2.05 | 366 | 3.10 | 250.00 | 3/12/2026 | Std |
| 10131 | Gulf Meridian Tubulars | 4/1/2026 | 4/30/2026 | 60 | 1.30 | 181 | 1.85 | 366 | 2.75 | 250.00 | 3/18/2026 | 60 days free for April only per BS |
| 10131 | Gulf Meridian Tubulars | 5/1/2026 |   | 30 | 1.30 | 181 | 1.85 | 366 | 2.75 | 250.00 | 3/18/2026 |   |
| 10140 | Lone Mesa Exploration | 5/1/2026 |   | 30 | 1.45 | 181 | 2.05 | 366 | 3.10 | 250.00 | 4/22/2026 | Std |
| 10153 | Sabine Crest Energy LLC | 4/1/2026 |   | 30 | 1.45 | 181 | 2.05 | 366 | 3.10 | 250.00 | 3/5/2026 | Std |
| 10160 | Nueces Ridge Oil &amp; Gas | 4/1/2026 |   | 45 | 1.50 | 181 | 2.05 | 366 | 3.10 | 250.00 | 3/24/2026 | 45 free |
| 10166 | Armistead OCTG Distributors | 4/1/2026 |   | 30 | 1.30 | 121 | 1.85 | 366 | 2.75 | 250.00 | 3/26/2026 | Tier 2 starts day 121 |
| 10178 | Matagorda Offshore Services | 6/1/2026 |   | 30 | 1.60 | 181 | 2.25 | 366 | 3.25 | 400.00 | 4/29/2026 |   |
| 10197 | Pinto Creek Energy | 4/1/2026 |   | 30 | 1.45 | 181 | 2.05 | 366 | 3.10 | 250.00 | 3/30/2026 | Std |
| 10203 | San Bernard Midstream | 4/1/2026 |   | 30 | 1.60 | 181 | 2.25 | 366 | 3.25 | 0.00 | 3/31/2026 | Minimum waived |

## storage\_upload\_2026-03.csv

[Open the file](inputs/storage_upload_2026-03.csv) · CSV table, 3 KB

| BATCH | LINE | CUSTNO | INVDATE | CHGCODE | YARD | QTY | UOM | RATE | AMOUNT | GLACCT | DESCR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| STG202603 | 1 | 10112 | 03/31/2026 | STG100 | 01 | 441.520 | TON | 1.6500 | 728.50 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 2 | 10112 | 03/31/2026 | STG100 | 02 | 335.301 | TON | 1.6500 | 553.24 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 3 | 10118 | 03/31/2026 | STG100 | 01 | 602.708 | TON | 1.6500 | 994.47 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 4 | 10118 | 03/31/2026 | STG100 | 02 | 24.650 | TON | 1.6500 | 40.67 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 5 | 10125 | 03/31/2026 | STG100 | 01 | 1471.787 | TON | 1.6000 | 2354.85 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 6 | 10125 | 03/31/2026 | STG100 | 02 | 93.232 | TON | 1.6000 | 149.17 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 7 | 10131 | 03/31/2026 | STG100 | 01 | 516.361 | TON | 1.4500 | 748.73 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 8 | 10131 | 03/31/2026 | STG100 | 02 | 125.571 | TON | 1.4500 | 182.07 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 9 | 10140 | 03/31/2026 | STG100 | 02 | 1036.069 | TON | 1.7500 | 1813.11 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 10 | 10147 | 03/31/2026 | STG100 | 01 | 574.002 | TON | 1.5000 | 861.01 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 11 | 10147 | 03/31/2026 | STG100 | 03 | 355.386 | TON | 1.5000 | 533.09 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 12 | 10153 | 03/31/2026 | STG100 | 01 | 995.685 | TON | 1.6500 | 1642.87 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 13 | 10153 | 03/31/2026 | STG100 | 02 | 338.304 | TON | 1.6500 | 558.20 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 14 | 10160 | 03/31/2026 | STG100 | 02 | 996.203 | TON | 1.7000 | 1693.55 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 15 | 10160 | 03/31/2026 | STG100 | 03 | 396.590 | TON | 1.7000 | 674.21 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 16 | 10166 | 03/31/2026 | STG100 | 01 | 702.042 | TON | 1.4500 | 1017.96 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 17 | 10166 | 03/31/2026 | STG100 | 02 | 250.675 | TON | 1.4500 | 363.48 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 18 | 10171 | 03/31/2026 | STG100 | 01 | 1322.068 | TON | 1.7500 | 2313.63 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 19 | 10178 | 03/31/2026 | STG100 | 03 | 137.265 | TON | 1.8500 | 253.94 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 20 | 10184 | 03/31/2026 | STG100 | 02 | 1355.418 | TON | 1.5500 | 2100.89 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 21 | 10184 | 03/31/2026 | STG100 | 03 | 1225.390 | TON | 1.5500 | 1899.35 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 22 | 10190 | 03/31/2026 | STG100 | 01 | 811.304 | TON | 1.5000 | 1216.97 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 23 | 10190 | 03/31/2026 | STG100 | 02 | 554.249 | TON | 1.5000 | 831.37 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 24 | 10197 | 03/31/2026 | STG100 | 01 | 545.093 | TON | 1.7000 | 926.66 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 25 | 10197 | 03/31/2026 | STG100 | 03 | 27.862 | TON | 1.7000 | 47.37 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 26 | 10203 | 03/31/2026 | STG100 | 03 | 489.700 | TON | 1.9000 | 930.43 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 27 | 10209 | 03/31/2026 | STG100 | 02 | 353.606 | TON | 1.8000 | 636.49 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 28 | 10215 | 03/31/2026 | STG100 | 01 | 711.308 | TON | 1.6500 | 1173.66 | 4100-10 | STORAGE MAR 2026 |
| STG202603 | 29 | 10215 | 03/31/2026 | STG100 | 02 | 697.484 | TON | 1.6500 | 1150.85 | 4100-10 | STORAGE MAR 2026 |
