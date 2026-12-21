# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-11\_DC\_schedule\_through\_New\_Year.eml

[Open the file](inputs/2026-12-11_DC_schedule_through_New_Year.eml) · email, 2 KB

```
From: Raul Brooks <raul.brooks@tollhousetradesupply.com>
To: Orders Desk <orders@tollhousetradesupply.com>
Cc: Ryan Choi <ryan.choi@tollhousetradesupply.com>, Abigail Simmons <abigail.simmons@tollhousetradesupply.com>
Date: Fri, 11 Dec 2026 16:42:10 -0800
Subject: DC schedule through New Year

All,

Schedule for Fresno (FRS), Salt Lake City (SLC) and Memphis (MEM) from now through New Year. Please build orders to these dates and not the usual ones.

RELEASE
Orders signed off by end of day Wed 12/16 release Thu 12/17. All three DCs work Mon-Fri, closed Fri 12/25 and Fri 1/1. We do work Thu 12/24 and Thu 12/31.

PROCESSING, counted in DC working days after the release day
- PGR (parcel ground): ships 1 day after release
- PGD (parcel ground, dangerous goods): ships 2 days after release
- LTL (freight): ships 2 days after release
So a 12/17 release ships PGR Fri 12/18, and PGD and LTL Mon 12/21.

CARRIER DAYS
- Parcel picks up and delivers Mon-Fri except 12/25 and 1/1.
- LTL does not pick up or deliver on 12/24, 12/25, 12/31 or 1/1. If freight is ready on one of those days it goes out the next day the carrier runs.
- Transit days are in transit_days.csv, from origin DC to the first three digits of the destination ZIP. Count carrier running days, starting the day after it ships. Example: LTL that ships Mon 12/21 on a 3 day lane delivers Mon 12/28 (22, 23, 28).
- If the site isn't receiving the day it shows up, it goes on the next day the site does.

DANGEROUS GOODS
Only FRS and MEM are certified to ship DG. SLC can't, so there's no DG stock there.

INBOUND
Abigail's inbound tab has the dock dates. Stock can be put on an order released the working day after it docks, not sooner. Processing runs from that release. Example: docks Tue 12/22, releases Wed 12/23, PGD ships Mon 12/28. You can load those orders now with the later release date.

CHARGEBACKS
Freight carriers are billing us for every accessorial we don't declare up front. Last month that was $11,400. Put them on the order.

Raul
```

## PO\_JF-26-0417.pdf

[Open the file](inputs/PO_JF-26-0417.pdf) · PDF, 4 KB

```
Purchase order JF-26-0417
Page 1
Juniper Flat RV Resorts, LLC
1400 Kuenzli St, Suite 210, Reno, NV 89502
BLANKET PURCHASE ORDER
Purchase order
JF-26-0417
Issue date
January 9, 2026
Effective
January 9, 2026 to December 31, 2026
Supplier
Tollhouse Trade Supply, Inc., 4750 E Commerce Ave, Fresno, CA 93725
Supplier account
C-40881
Buyer
Cheryl Welch, Purchasing
Approved by
Charles Hart, VP Operations
Accounts payable contact
Teresa Kowalski
Type
Blanket, release by park
Not to exceed
$412,000.00 merchandise
Payment terms
Net 45 from invoice date
Delivery terms
F.O.B. Destination, freight prepaid and allowed
Pricing
Contract item list TTS-C-2217
Scope. Park supplies for calendar year 2026: safety, freeze protection, site and grounds, housekeeping and store
stock.
Terms
1. The not-to-exceed amount covers merchandise value. Sales tax is added by the supplier as it applies and does
not count against it.
2. Only merchandise received at the park, or at the off-season delivery point in the park directory, on or before
December 31, 2026 is payable under this order. Any balance left after that date lapses.
3. Issue a separate invoice for each delivery to each park. Show this purchase order number and the park number
on each. Invoices covering more than one park are returned.
4. Any invoice that takes the order over the not-to-exceed amount is returned in full. Increases need a written
change order signed by the approver.
5. Substitutions of equal or better function and rating may be shipped without a change order. Show the item
ordered next to the item shipped. The price is the lower of the contract price of the item ordered and that of the
item shipped.
6. Partial shipments are accepted. Freight, liftgate and delivery charges are included in contract prices.
Signed: Charles Hart, VP Operations     Date: January 9, 2026
```

## PO\_JF-27-0032.pdf

[Open the file](inputs/PO_JF-27-0032.pdf) · PDF, 4 KB

```
Purchase order JF-27-0032
Page 1
Juniper Flat RV Resorts, LLC
1400 Kuenzli St, Suite 210, Reno, NV 89502
BLANKET PURCHASE ORDER
Purchase order
JF-27-0032
Issue date
December 8, 2026
Effective
January 1, 2027 to December 31, 2027
Supplier
Tollhouse Trade Supply, Inc., 4750 E Commerce Ave, Fresno, CA 93725
Supplier account
C-40881
Buyer
Cheryl Welch, Purchasing
Approved by
Charles Hart, VP Operations
Accounts payable contact
Teresa Kowalski
Type
Blanket, release by park
Not to exceed
$152,000.00 merchandise
Payment terms
Net 45 from invoice date
Delivery terms
F.O.B. Destination, freight prepaid and allowed
Pricing
Contract item list TTS-C-2217
Scope. Season opening supplies for calendar year 2027: safety, freeze protection, site and grounds, housekeeping
and store stock.
Terms
1. The not-to-exceed amount covers merchandise value. Sales tax is added by the supplier as it applies and does
not count against it.
2. No deliveries under this order before January 4, 2027.
3. Issue a separate invoice for each delivery to each park. Show this purchase order number and the park number
on each. Invoices covering more than one park are returned.
4. Any invoice that takes the order over the not-to-exceed amount is returned in full. Increases need a written
change order signed by the approver.
5. Substitutions of equal or better function and rating may be shipped without a change order. Show the item
ordered next to the item shipped. The price is the lower of the contract price of the item ordered and that of the
item shipped.
6. Partial shipments are accepted. Freight, liftgate and delivery charges are included in contract prices.
7. Deliveries to parks closed for the winter are to be timed to arrive on or after the reopening date in the park
directory, unless the directory gives an off-season delivery point.
Signed: Charles Hart, VP Operations     Date: December 8, 2026
```

## bulk\_order\_load\_template\_v6.2.xlsx

[Open the file](inputs/bulk_order_load_template_v6.2.xlsx) · Excel workbook, 9 KB

**Sheet: Field guide**

| Field | Format | Use |
|---|---|---|
| ORDERS tab: one row per order |   |   |
| ext\_order\_ref | Text, 8 | JF + park number + dash + two digits, e.g. JF305-01. Never reused. |
| customer\_acct | Text | C-40881 for Juniper Flat. |
| ship\_to\_id | Text | From the ship-to export. Use the park the goods are for. |
| po\_number | Text | One PO per order. |
| dc | FRS, SLC, MEM | One DC per order. The order is rejected if any line is over what that DC has available on the release date. |
| ship\_method | PGR, PGD, LTL | One method per order, and every SKU on the order must carry that method in the item list. |
| release\_date | Date | A DC working day. |
| est\_ship\_date | Date |   |
| est\_delivery\_date | Date | The day the site will receive it. |
| invoice\_trigger | S, D, M | S: invoice posts at ship confirm (default if blank). D: invoice posts at carrier delivery scan. M: invoice posts when someone releases it by hand. |
| accessorials | Codes, \| between | LGT liftgate at delivery. LAD limited access location. RES residence. APT delivery appointment or call ahead. INS inside delivery. LTL orders only. |
| ovr\_name, ovr\_addr1, ovr\_city, ovr\_state, ovr\_zip | Text | Fill all five to send the order somewhere other than the address on the ship-to record. ZIP is five characters, stored as text. |
| order\_note | Text, 60 | Prints on the label and packing list. |
| LINES tab: one row per SKU per order |   |   |
| ext\_order\_ref, line\_no |   | Line numbers start at 1 on each order. |
| sku |   | Active SKUs only. Enter a kit as the kit SKU, not its components. |
| qty, uom | Whole number | In the UOM on the item list. |
| unit\_price, ext\_price | 2 decimals |   |
| sub\_for\_sku |   | The SKU the customer asked for, when a different item is shipped in its place. Not needed for a discontinued SKU and its listed replacement. |
| INVOICES tab: one row per order |   |   |
| ext\_order\_ref, park\_no, po\_number |   | The system makes one invoice per order. |
| invoice\_date | Date | Expected date the invoice posts. |
| merch\_amount | 2 decimals | Before tax. Tax is worked out by the system when the invoice posts. |
| due\_date | Date | From the customer's terms. |
| NOT LOADED tab: anything asked for that is not on an order |   |   |
| park\_no, sku, qty |   |   |
| reason, next\_step | Text |   |

**Sheet: ORDERS**

| ext\_order\_ref | customer\_acct | ship\_to\_id | po\_number | dc | ship\_method | release\_date | est\_ship\_date | est\_delivery\_date | invoice\_trigger | accessorials | ovr\_name | ovr\_addr1 | ovr\_city | ovr\_state | ovr\_zip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: LINES**

| ext\_order\_ref | line\_no | sku | qty | uom | unit\_price | ext\_price | sub\_for\_sku |
|---|---|---|---|---|---|---|---|

**Sheet: INVOICES**

| ext\_order\_ref | park\_no | po\_number | invoice\_date | merch\_amount | due\_date |
|---|---|---|---|---|---|

**Sheet: NOT LOADED**

| park\_no | sku | qty | reason | next\_step |
|---|---|---|---|---|

## contract\_item\_list.xlsx

[Open the file](inputs/contract_item_list.xlsx) · Excel workbook, 9 KB

**Sheet: Items**

| Contract item list TTS-C-2217, acct C-40881 Juniper Flat RV Resorts. Printed 12/14/2026. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Price is set by ship date. Orders shipping through 12/31/2026 use the 2026 column, orders shipping on or after 1/1/2027 use the 2027 column. Kit prices are for the whole kit. |   |   |   |   |   |   |   |   |   |   |
| SKU | Description | Status | Replaced by | UOM | 2026 contract price | 2027 contract price | Ship method | UN no. | DG class / note | Ship wt (lb) |
| CS-1201 | Propane cylinder, 1 lb camp size, case of 12 | Active |   | CS | 71 | 71 | PGD | UN1978 | 2.1 LTD QTY | 24 |
| CS-1310 | LED camp lantern, 400 lumen, D cell (cells not included) | Active |   | EA | 19.5 | 19.5 | PGR |   |   | 2 |
| EL-8110 | LED wall pack, 40 W, dusk to dawn | Active |   | EA | 72 | 72 | PGR |   |   | 5 |
| GK-1500 | Registration hang tag, numbered, pack of 500 | Active |   | PK | 58 | 58 | PGR |   |   | 6 |
| JN-9010 | Can liner, 56 gal, 1.5 mil, case of 100 | Active |   | CS | 36 | 36 | PGR |   |   | 22 |
| JN-9020 | Toilet tissue, RV and septic safe, case of 60 rolls | Discontinued | JN-9022 | CS |   |   | PGR |   |   | 20 |
| JN-9022 | Toilet tissue, RV and septic safe, case of 96 rolls | Active |   | CS | 52.8 | 52.8 | PGR |   |   | 31 |
| JN-9040 | Nitrile gloves, 5 mil, case of 10 boxes | Active |   | CS | 68 | 68 | PGR |   |   | 13 |
| JN-9105 | Hand sanitizer gel, 70% alcohol, 1 gal, case of 4 | Active |   | CS | 52 | 52 | PGD | UN1987 | 3 LTD QTY | 34 |
| JN-9130 | Wasp and hornet spray, aerosol, 14 oz, case of 12 | Active |   | CS | 64 | 64 | PGD | UN1950 | 2.1 LTD QTY | 14 |
| KT-7001 | Cabin safety kit (see Kits tab) | Active |   | KIT | 104 | 104 | PGD | UN1044 | 2.2 LTD QTY | 11 |
| PL-3105 | Drinking water hose, unheated, 5/8 in x 50 ft | Active |   | EA | 31 | 31 | PGR |   |   | 6 |
| PL-3120 | Hose bibb vacuum breaker, brass, 3/4 in, pack of 10 | Active |   | PK | 57 | 57 | PGR |   |   | 4 |
| PL-3205 | RV sewer hose kit, 20 ft with fittings | Active |   | EA | 43 | 43 | PGR |   |   | 9 |
| PL-3320 | Heated drinking water hose, 25 ft, gen 1 | Discontinued | PL-3325 | EA |   |   | PGR |   |   | 8 |
| PL-3325 | Heated drinking water hose, 25 ft, 120 V, gen 2 | Active |   | EA | 84 | 84 | PGR |   |   | 8 |
| PL-3350 | Heated drinking water hose, 50 ft, 120 V, gen 2 | Active |   | EA | 129 | 129 | PGR |   |   | 15 |
| PL-3390 | Heated utility hose, 25 ft, 120 V, rubber, farm and stock tank | Active |   | EA | 61 | 61 | PGR |   |   | 10 |
| PL-3410 | Outdoor faucet cover, insulated, case of 12 | Active |   | CS | 38 | 38 | PGR |   |   | 5 |
| PL-3432 | RV antifreeze, propylene glycol, -50F, case of 6 gal | Active |   | CS | 29.4 | 29.4 | PGR |   | Not regulated | 53 |
| PL-3440 | Pipe heat cable, self-regulating, 30 ft | Active |   | EA | 41.5 | 41.5 | PGR |   |   | 4 |
| SF-4402 | Extinguisher, ABC dry chemical, 2.5 lb, 1A:10B:C, vehicle bracket | Active |   | EA | 28.9 | 28.9 | PGD | UN1044 | 2.2 LTD QTY | 5 |
| SF-4410 | Extinguisher, ABC dry chemical, 4 lb, 2A:10B:C, wall hook | Active |   | EA | 46.5 | 46.5 | PGD | UN1044 | 2.2 LTD QTY | 8 |
| SF-4425 | Extinguisher, ABC dry chemical, 5 lb, 3A:40B:C, wall hook | Active |   | EA | 62 | 62 | PGD | UN1044 | 2.2 LTD QTY | 10 |
| SF-4431 | Extinguisher, regular dry chemical, 5 lb, 40B:C, wall hook | Active |   | EA | 58.4 | 58.4 | PGD | UN1044 | 2.2 LTD QTY | 10 |
| SF-4450 | Extinguisher sign, 3-way projecting, plastic | Active |   | EA | 8.75 | 8.75 | PGR |   |   | 0.4 |
| SF-5204 | Smoke alarm, photoelectric, 9 V replaceable battery | Active |   | EA | 14.2 | 14.2 | PGR |   |   | 0.6 |
| SF-5208 | Smoke alarm, photoelectric, sealed 10-year lithium battery | Active |   | EA | 24.9 | 24.9 | PGR | UN3091 | Excepted, small cell in equipment | 0.6 |
| SF-5210 | Smoke/CO combination alarm, sealed 10-year lithium battery | Active |   | EA | 39.75 | 39.75 | PGR | UN3091 | Excepted, small cell in equipment | 0.8 |
| SF-6099 | First aid kit, 50 person, plastic case (old fill) | Discontinued | SF-6100 | EA |   |   | PGR |   |   | 6 |
| SF-6100 | First aid kit, 50 person, ANSI Class B, steel case | Active |   | EA | 58 | 58 | PGR |   |   | 7 |
| SF-6102 | First aid kit, 10 person, ANSI Class A, wall mount | Active |   | EA | 24 | 24 | PGR |   |   | 2 |
| ST-2010 | Fire ring, 36 in steel with swivel grate | Active |   | EA | 118 | 131 | LTL |   |   | 72 |
| ST-2012 | Fire ring, 30 in steel, no grate | Active |   | EA | 84 | 93 | LTL |   |   | 41 |
| ST-2050 | Picnic table, 6 ft, thermoplastic on steel frame, accessible end | Active |   | EA | 389 | 428 | LTL |   |   | 185 |
| ST-2051 | Picnic table, 6 ft, thermoplastic on steel frame | Discontinued | ST-2050 | EA |   |   | LTL |   |   | 180 |
| ST-2055 | Picnic table, 8 ft, galvanized frame, untreated pine planks | Active |   | EA | 312 | 343 | LTL |   |   | 210 |
| ST-2105 | Pedestal grill, 300 sq in, in-ground post | Active |   | EA | 146 | 161 | LTL |   |   | 48 |
| ST-2200 | Site number marker post, fiberglass, pack of 10 | Active |   | PK | 96 | 96 | PGR |   |   | 22 |
| ST-2310 | Speed bump, recycled rubber, 6 ft, with hardware | Active |   | EA | 142 | 142 | LTL |   |   | 66 |
| ST-2400 | Pet waste station, steel, with post and lid | Active |   | EA | 109 | 109 | PGR |   |   | 28 |
| ST-2404 | Pet waste bags, case of 2,000 | Active |   | CS | 44 | 44 | PGR |   |   | 14 |

**Sheet: Kits**

| Kit SKU | Component SKU | Component | Qty per kit |
|---|---|---|---|
| KT-7001 | SF-4410 | Extinguisher, ABC dry chemical, 4 lb, 2A:10B:C, wall hook | 1 |
| KT-7001 | SF-5210 | Smoke/CO combination alarm, sealed 10-year lithium battery | 1 |
| KT-7001 | SF-6102 | First aid kit, 10 person, ANSI Class A, wall mount | 1 |
| Kits are virtual. They have no stock of their own and are built at pick, all from one DC, from the same component stock that loose orders draw on. |   |   |   |

## invoice\_register\_2026.csv

[Open the file](inputs/invoice_register_2026.csv) · CSV table, 8 KB

| doc\_no | doc\_type | doc\_date | customer\_acct | cust\_location | po\_number | order\_no | merchandise | sales\_tax | doc\_total | status |
|---|---|---|---|---|---|---|---|---|---|---|
| IN-410804 | INVOICE | 2026-01-15 | C-40881 | 204 | JF-26-0417 | SO-705247 | 2503.47 | 0.00 | 2503.47 | Paid |
| IN-411000 | INVOICE | 2026-01-20 | C-40881 | 107 | JF-26-0417 | SO-706371 | 4500.69 | 359.16 | 4859.85 | Paid |
| IN-411758 | INVOICE | 2026-01-21 | C-40881 | 403 | JF-26-0417 | SO-706528 | 2588.82 | 177.33 | 2766.15 | Paid |
| IN-412416 | INVOICE | 2026-01-27 | C-40881 | 203 | JF-26-0417 | SO-707975 | 3192.76 | 0.00 | 3192.76 | Paid |
| IN-412840 | INVOICE | 2026-01-30 | C-40881 | 106 | JF-26-0417 | SO-708713 | 7054.30 | 562.93 | 7617.23 | Paid |
| IN-413720 | INVOICE | 2026-02-06 | C-40881 | 109 | JF-26-0417 | SO-710128 | 4279.62 | 341.51 | 4621.13 | Paid |
| IN-414178 | INVOICE | 2026-02-06 | C-40881 | 306 | JF-26-0417 | SO-710157 | 7024.11 | 568.95 | 7593.06 | Paid |
| IN-414737 | INVOICE | 2026-02-09 | C-40881 | 502 | JF-26-0417 | SO-710827 | 1584.78 | 130.74 | 1715.52 | Paid |
| IN-415001 | INVOICE | 2026-02-10 | C-40881 | 112 | JF-26-0417 | SO-711091 | 890.96 | 71.10 | 962.06 | Paid |
| IN-415554 | INVOICE | 2026-02-18 | C-40881 | 403 | JF-26-0417 | SO-712839 | 2587.45 | 177.24 | 2764.69 | Paid |
| IN-415958 | INVOICE | 2026-02-23 | C-40881 | 102 | JF-26-0417 | SO-714051 | 3458.16 | 275.96 | 3734.12 | Paid |
| IN-416031 | INVOICE | 2026-02-24 | C-40881 | 405 | JF-26-0417 | SO-714174 | 2573.65 | 154.42 | 2728.07 | Paid |
| IN-416602 | INVOICE | 2026-03-04 | C-40881 | 601 | JF-26-0417 | SO-716052 | 2756.66 | 0.00 | 2756.66 | Paid |
| IN-417042 | INVOICE | 2026-03-05 | C-40881 | 601 | JF-26-0417 | SO-716321 | 5059.93 | 0.00 | 5059.93 | Paid |
| IN-417781 | INVOICE | 2026-03-13 | C-40881 | 404 | JF-26-0417 | SO-718010 | 7319.44 | 439.17 | 7758.61 | Paid |
| IN-418621 | INVOICE | 2026-03-16 | C-40881 | 204 | JF-26-0417 | SO-718675 | 4691.52 | 0.00 | 4691.52 | Paid |
| IN-418873 | INVOICE | 2026-03-20 | C-40881 | 504 | JF-26-0417 | SO-719647 | 2843.72 | 234.61 | 3078.33 | Paid |
| IN-419670 | INVOICE | 2026-03-25 | C-40881 | 201 | JF-26-0417 | SO-720812 | 6463.99 | 0.00 | 6463.99 | Paid |
| IN-419869 | INVOICE | 2026-03-25 | C-40881 | 703 | JF-26-0417 | SO-720864 | 7235.85 | 434.15 | 7670.00 | Paid |
| IN-420423 | INVOICE | 2026-03-27 | C-40881 | 110 | JF-26-0417 | SO-721314 | 615.56 | 49.12 | 664.68 | Paid |
| IN-420798 | INVOICE | 2026-04-02 | C-40881 | 403 | JF-26-0417 | SO-722489 | 3956.83 | 271.04 | 4227.87 | Paid |
| IN-421023 | INVOICE | 2026-04-09 | C-40881 | 109 | JF-26-0388 | SO-740711 | 6346.04 | 506.41 | 6852.45 | Paid |
| IN-421295 | INVOICE | 2026-04-10 | C-40881 | 103 | JF-26-0417 | SO-724446 | 646.26 | 51.57 | 697.83 | Paid |
| IN-422079 | INVOICE | 2026-04-14 | C-40881 | 402 | JF-26-0388 | SO-716824 | 4895.47 | 335.34 | 5230.81 | Paid |
| IN-422236 | INVOICE | 2026-04-15 | C-40881 | 103 | JF-26-0417 | SO-725433 | 574.15 | 45.82 | 619.97 | Paid |
| IN-423051 | INVOICE | 2026-04-15 | C-40881 | 408 | JF-26-0417 | SO-725559 | 6923.32 | 346.17 | 7269.49 | Paid |
| IN-423583 | INVOICE | 2026-04-23 | C-40881 | 205 | JF-26-0417 | SO-727376 | 3864.18 | 336.18 | 4200.36 | Paid |
| IN-424248 | INVOICE | 2026-04-23 | C-40881 | 110 | JF-26-0388 | SO-736102 | 13563.30 | 1082.35 | 14645.65 | Paid |
| IN-424816 | INVOICE | 2026-04-24 | C-40881 | 113 | JF-26-0417 | SO-727510 | 1366.95 | 109.08 | 1476.03 | Paid |
| IN-425230 | INVOICE | 2026-04-28 | C-40881 | 306 | JF-26-0417 | SO-728381 | 625.14 | 50.64 | 675.78 | Paid |
| IN-425427 | INVOICE | 2026-04-29 | C-40881 | 307 | JF-26-0417 | SO-728732 | 2144.69 | 173.72 | 2318.41 | Paid |
| IN-426292 | INVOICE | 2026-05-01 | C-40881 | 110 | JF-26-0417 | SO-729062 | 4743.89 | 378.56 | 5122.45 | Paid |
| IN-426424 | INVOICE | 2026-05-05 | C-40881 | 105 | JF-26-0417 | SO-729963 | 6292.56 | 502.15 | 6794.71 | Paid |
| IN-427255 | INVOICE | 2026-05-06 | C-40881 | 114 | JF-26-0417 | SO-730235 | 6030.74 | 481.25 | 6511.99 | Paid |
| IN-427966 | INVOICE | 2026-05-08 | C-40881 | 306 | JF-26-0417 | SO-730587 | 4325.41 | 350.36 | 4675.77 | Paid |
| IN-428640 | INVOICE | 2026-05-11 | C-40881 | 406 | JF-26-0417 | SO-731299 | 7364.08 | 0.00 | 7364.08 | Paid |
| CM-428996 | CREDIT | 2026-05-12 | C-40881 | 301 | JF-26-0417 | RMA-5933 | -778.00 | -64.19 | -842.19 | Paid |
| IN-429228 | INVOICE | 2026-05-14 | C-40881 | 202 | JF-26-0417 | SO-732079 | 1491.23 | 0.00 | 1491.23 | Paid |
| IN-429354 | INVOICE | 2026-05-18 | C-40881 | 405 | JF-26-0388 | SO-743803 | 9433.37 | 566.00 | 9999.37 | Paid |
| IN-429514 | INVOICE | 2026-05-19 | C-40881 | 204 | JF-26-0417 | SO-733238 | 341.29 | 0.00 | 341.29 | Paid |
| IN-429593 | INVOICE | 2026-05-21 | C-40881 | 114 | JF-26-0417 | SO-733685 | 1089.42 | 86.94 | 1176.36 | Paid |
| IN-430483 | INVOICE | 2026-05-25 | C-40881 | 501 | JF-26-0417 | SO-734482 | 2660.04 | 186.20 | 2846.24 | Paid |
| IN-430595 | INVOICE | 2026-05-26 | C-40881 | 106 | JF-26-0417 | SO-734741 | 386.76 | 30.86 | 417.62 | Paid |
| IN-431011 | INVOICE | 2026-05-27 | C-40881 | 206 | JF-26-0417 | SO-734949 | 4147.39 | 360.82 | 4508.21 | Paid |
| IN-431651 | INVOICE | 2026-05-28 | C-40881 | 111 | JF-26-0417 | SO-735104 | 635.68 | 50.73 | 686.41 | Paid |
| IN-431895 | INVOICE | 2026-06-04 | C-40881 | 203 | JF-26-0417 | SO-736787 | 1106.74 | 0.00 | 1106.74 | Paid |
| IN-432198 | INVOICE | 2026-06-15 | C-40881 | 106 | JF-26-0417 | SO-739169 | 727.41 | 58.05 | 785.46 | Paid |
| IN-432333 | INVOICE | 2026-06-16 | C-40881 | 603 | JF-26-0417 | SO-739397 | 5251.86 | 0.00 | 5251.86 | Paid |
| IN-432772 | INVOICE | 2026-06-17 | C-40881 | 202 | JF-26-0417 | SO-739723 | 1915.35 | 0.00 | 1915.35 | Paid |
| IN-433255 | INVOICE | 2026-06-18 | C-40881 | 104 | JF-26-0388 | SO-755711 | 6571.96 | 524.44 | 7096.40 | Paid |
| IN-433740 | INVOICE | 2026-06-22 | C-40881 | 204 | JF-26-0417 | SO-740870 | 3435.14 | 0.00 | 3435.14 | Paid |
| IN-434104 | INVOICE | 2026-06-24 | C-40881 | 105 | JF-26-0388 | SO-747348 | 9747.70 | 777.87 | 10525.57 | Paid |
| IN-434692 | INVOICE | 2026-06-25 | C-40881 | 114 | JF-26-0417 | SO-741566 | 671.21 | 53.56 | 724.77 | Paid |
| IN-434805 | INVOICE | 2026-07-01 | C-40881 | 202 | JF-26-0417 | SO-742911 | 4388.80 | 0.00 | 4388.80 | Paid |
| IN-435169 | INVOICE | 2026-07-03 | C-40881 | 504 | JF-26-0417 | SO-743231 | 2299.82 | 189.74 | 2489.56 | Paid |
| IN-435638 | INVOICE | 2026-07-06 | C-40881 | 205 | JF-26-0417 | SO-743935 | 4996.06 | 434.66 | 5430.72 | Paid |
| IN-436538 | INVOICE | 2026-07-07 | C-40881 | 202 | JF-26-0417 | SO-744118 | 529.70 | 0.00 | 529.70 | Paid |
| IN-436698 | INVOICE | 2026-07-08 | C-40881 | 113 | JF-26-0417 | SO-744352 | 1896.24 | 151.32 | 2047.56 | Paid |
| IN-436824 | INVOICE | 2026-07-08 | C-40881 | 301 | JF-26-0417 | SO-744407 | 2630.41 | 217.01 | 2847.42 | Paid |

… (35 more rows in the original file)

## oms\_order\_lines\_oct-dec.csv

[Open the file](inputs/oms_order_lines_oct-dec.csv) · CSV table, 8 KB

| order\_no | order\_date | customer\_acct | ship\_to\_id | ship\_name | ship\_addr1 | ship\_city | ship\_state | payment | po\_number | status | est\_or\_actual\_delivery | sku | qty | unit\_price | ext\_price |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SO-764642 | 2026-10-02 | C-40881 | JF-406 | Juniper Flat - Madison Fork | 310 Targhee Pass Hwy | West Yellowstone | MT | ACCOUNT | JF-26-0417 | Delivered | 2026-10-08 | EL-8110 | 1 | 72.00 | 72.00 |
| SO-764872 | 2026-10-06 | C-40881 | JF-201 | Juniper Flat - Deschutes Rim | 61225 S Highway 97 | Bend | OR | ACCOUNT | JF-26-0417 | Delivered | 2026-10-12 | GK-1500 | 7 | 58.00 | 406.00 |
| SO-764872 | 2026-10-06 | C-40881 | JF-201 | Juniper Flat - Deschutes Rim | 61225 S Highway 97 | Bend | OR | ACCOUNT | JF-26-0417 | Delivered | 2026-10-12 | JN-9010 | 3 | 36.00 | 108.00 |
| SO-765045 | 2026-10-12 | C-40881 | JF-303 | Juniper Flat - Humboldt Junction | 5575 E Winnemucca Blvd | Winnemucca | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-16 | ST-2404 | 1 | 44.00 | 44.00 |
| SO-765173 | 2026-10-12 | C-40881 | JF-301 | Juniper Flat - Pahrump Valley | 3680 S Homestead Rd | Pahrump | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-16 | JN-9022 | 1 | 52.80 | 52.80 |
| SO-765523 | 2026-10-14 | C-40881 | JF-301 | Juniper Flat - Pahrump Valley | 3680 S Homestead Rd | Pahrump | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-20 | PL-3120 | 4 | 57.00 | 228.00 |
| SO-765889 | 2026-10-16 | C-40881 | JF-307 | Juniper Flat - Route 66 Williams | 1020 Rodeo Rd | Williams | AZ | ACCOUNT | JF-26-0417 | Delivered | 2026-10-22 | PL-3105 | 8 | 31.00 | 248.00 |
| SO-765889 | 2026-10-16 | C-40881 | JF-307 | Juniper Flat - Route 66 Williams | 1020 Rodeo Rd | Williams | AZ | ACCOUNT | JF-26-0417 | Delivered | 2026-10-22 | JN-9022 | 6 | 52.80 | 316.80 |
| SO-766284 | 2026-10-19 | C-40881 | JF-301 | Juniper Flat - Pahrump Valley | 3680 S Homestead Rd | Pahrump | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-23 | GK-1500 | 4 | 58.00 | 232.00 |
| SO-766284 | 2026-10-19 | C-40881 | JF-301 | Juniper Flat - Pahrump Valley | 3680 S Homestead Rd | Pahrump | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-23 | PL-3120 | 3 | 57.00 | 171.00 |
| SO-766556 | 2026-10-23 | C-40881 | JF-303 | Juniper Flat - Humboldt Junction | 5575 E Winnemucca Blvd | Winnemucca | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-29 | PL-3120 | 1 | 57.00 | 57.00 |
| SO-766556 | 2026-10-23 | C-40881 | JF-303 | Juniper Flat - Humboldt Junction | 5575 E Winnemucca Blvd | Winnemucca | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-29 | CS-1310 | 7 | 19.50 | 136.50 |
| SO-766556 | 2026-10-23 | C-40881 | JF-303 | Juniper Flat - Humboldt Junction | 5575 E Winnemucca Blvd | Winnemucca | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-10-29 | JN-9040 | 7 | 68.00 | 476.00 |
| SO-766817 | 2026-10-23 | C-40881 | JF-108 | Juniper Flat - Shasta View | 1418 S Mt Shasta Blvd | Mount Shasta | CA | ACCOUNT | JF-26-0417 | Delivered | 2026-10-29 | CS-1310 | 6 | 19.50 | 117.00 |
| SO-766817 | 2026-10-23 | C-40881 | JF-108 | Juniper Flat - Shasta View | 1418 S Mt Shasta Blvd | Mount Shasta | CA | ACCOUNT | JF-26-0417 | Delivered | 2026-10-29 | JN-9040 | 5 | 68.00 | 340.00 |
| SO-766817 | 2026-10-23 | C-40881 | JF-108 | Juniper Flat - Shasta View | 1418 S Mt Shasta Blvd | Mount Shasta | CA | ACCOUNT | JF-26-0417 | Delivered | 2026-10-29 | JN-9022 | 2 | 52.80 | 105.60 |
| SO-766923 | 2026-10-30 | C-40881 | JF-403 | Juniper Flat - Dinosaur Country | 2350 W Highway 40 | Vernal | UT | ACCOUNT | JF-26-0417 | Delivered | 2026-11-05 | EL-8110 | 2 | 72.00 | 144.00 |
| SO-766923 | 2026-10-30 | C-40881 | JF-403 | Juniper Flat - Dinosaur Country | 2350 W Highway 40 | Vernal | UT | ACCOUNT | JF-26-0417 | Delivered | 2026-11-05 | CS-1310 | 4 | 19.50 | 78.00 |
| SO-766923 | 2026-10-30 | C-40881 | JF-403 | Juniper Flat - Dinosaur Country | 2350 W Highway 40 | Vernal | UT | ACCOUNT | JF-26-0417 | Delivered | 2026-11-05 | JN-9022 | 5 | 52.80 | 264.00 |
| SO-767211 | 2026-11-09 | C-40881 | JF-207 | Juniper Flat - Methow Bend | 18210 Highway 20 | Winthrop | WA | ACCOUNT | JF-26-0417 | Delivered | 2026-11-13 | JN-9040 | 2 | 68.00 | 136.00 |
| SO-767211 | 2026-11-09 | C-40881 | JF-207 | Juniper Flat - Methow Bend | 18210 Highway 20 | Winthrop | WA | ACCOUNT | JF-26-0417 | Delivered | 2026-11-13 | JN-9022 | 7 | 52.80 | 369.60 |
| SO-767211 | 2026-11-09 | C-40881 | JF-207 | Juniper Flat - Methow Bend | 18210 Highway 20 | Winthrop | WA | ACCOUNT | JF-26-0417 | Delivered | 2026-11-13 | PL-3120 | 7 | 57.00 | 399.00 |
| SO-767319 | 2026-11-12 | C-40881 | JF-204 | Juniper Flat - Rogue Bend | 5010 Lower River Rd | Grants Pass | OR | ACCOUNT | JF-26-0417 | Delivered | 2026-11-18 | PL-3105 | 1 | 31.00 | 31.00 |
| SO-767319 | 2026-11-12 | C-40881 | JF-204 | Juniper Flat - Rogue Bend | 5010 Lower River Rd | Grants Pass | OR | ACCOUNT | JF-26-0417 | Delivered | 2026-11-18 | JN-9040 | 6 | 68.00 | 408.00 |
| SO-767319 | 2026-11-12 | C-40881 | JF-204 | Juniper Flat - Rogue Bend | 5010 Lower River Rd | Grants Pass | OR | ACCOUNT | JF-26-0417 | Delivered | 2026-11-18 | EL-8110 | 8 | 72.00 | 576.00 |
| SO-767515 | 2026-11-13 | C-40881 | JF-402 | Juniper Flat - Red Canyon | 780 E Highway 89 | Kanab | UT | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | ST-2404 | 3 | 44.00 | 132.00 |
| SO-767515 | 2026-11-13 | C-40881 | JF-402 | Juniper Flat - Red Canyon | 780 E Highway 89 | Kanab | UT | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | CS-1310 | 8 | 19.50 | 156.00 |
| SO-767515 | 2026-11-13 | C-40881 | JF-402 | Juniper Flat - Red Canyon | 780 E Highway 89 | Kanab | UT | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | JN-9022 | 6 | 52.80 | 316.80 |
| SO-767842 | 2026-11-13 | C-40881 | JF-405 | Juniper Flat - Snake River Rim | 2165 Blue Lakes Blvd N | Twin Falls | ID | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | EL-8110 | 1 | 72.00 | 72.00 |
| SO-767842 | 2026-11-13 | C-40881 | JF-405 | Juniper Flat - Snake River Rim | 2165 Blue Lakes Blvd N | Twin Falls | ID | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | JN-9010 | 1 | 36.00 | 36.00 |
| SO-768069 | 2026-11-13 | C-40881 | JF-303 | Juniper Flat - Humboldt Junction | 5575 E Winnemucca Blvd | Winnemucca | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | PL-3205 | 5 | 43.00 | 215.00 |
| SO-768069 | 2026-11-13 | C-40881 | JF-303 | Juniper Flat - Humboldt Junction | 5575 E Winnemucca Blvd | Winnemucca | NV | ACCOUNT | JF-26-0417 | Delivered | 2026-11-19 | JN-9010 | 4 | 36.00 | 144.00 |
| SO-768285 | 2026-11-19 | C-40881 | JF-114 | Juniper Flat - Tuolumne Oaks | 18520 Highway 120 | Groveland | CA | ACCOUNT | JF-26-0417 | Delivered | 2026-11-25 | JN-9010 | 3 | 36.00 | 108.00 |
| SO-768285 | 2026-11-19 | C-40881 | JF-114 | Juniper Flat - Tuolumne Oaks | 18520 Highway 120 | Groveland | CA | ACCOUNT | JF-26-0417 | Delivered | 2026-11-25 | CS-1310 | 2 | 19.50 | 39.00 |
| SO-768285 | 2026-11-19 | C-40881 | JF-114 | Juniper Flat - Tuolumne Oaks | 18520 Highway 120 | Groveland | CA | ACCOUNT | JF-26-0417 | Delivered | 2026-11-25 | ST-2404 | 5 | 44.00 | 220.00 |
| SO-771904 | 2026-12-02 | C-40881 | JF-405 | Juniper Flat - Snake River Rim | 2165 Blue Lakes Blvd N | Twin Falls | ID | ACCOUNT | JF-26-0417 | Allocated | 2026-12-18 | ST-2050 | 2 | 389.00 | 778.00 |
| SO-771904 | 2026-12-02 | C-40881 | JF-405 | Juniper Flat - Snake River Rim | 2165 Blue Lakes Blvd N | Twin Falls | ID | ACCOUNT | JF-26-0417 | Allocated | 2026-12-18 | ST-2010 | 4 | 118.00 | 472.00 |
| SO-772118 | 2026-12-03 | C-40881 | JF-401 | Juniper Flat - Moab Rim | 1430 N Highway 191 | Moab | UT | ACCOUNT | JF-26-0417 | Allocated | 2026-12-17 | KT-7001 | 4 | 104.00 | 416.00 |
| SO-772118 | 2026-12-03 | C-40881 | JF-401 | Juniper Flat - Moab Rim | 1430 N Highway 191 | Moab | UT | ACCOUNT | JF-26-0417 | Allocated | 2026-12-17 | PL-3325 | 4 | 84.00 | 336.00 |
| SO-772377 | 2026-12-04 | C-40881 | JF-504 | Juniper Flat - Palo Duro | 8400 S Interstate 27 | Amarillo | TX | ACCOUNT | JF-26-0417 | Allocated | 2026-12-18 | SF-4410 | 4 | 46.50 | 186.00 |
| SO-772377 | 2026-12-04 | C-40881 | JF-504 | Juniper Flat - Palo Duro | 8400 S Interstate 27 | Amarillo | TX | ACCOUNT | JF-26-0417 | Allocated | 2026-12-18 | JN-9022 | 2 | 52.80 | 105.60 |
| SO-772803 | 2026-12-07 | C-40881 | JF-304 | Juniper Flat - Quartzsite Flats | 1255 W Kuehn St | Quartzsite | AZ | ACCOUNT | JF-26-0417 | Allocated | 2026-12-21 | ST-2105 | 4 | 146.00 | 584.00 |
| SO-772803 | 2026-12-07 | C-40881 | JF-304 | Juniper Flat - Quartzsite Flats | 1255 W Kuehn St | Quartzsite | AZ | ACCOUNT | JF-26-0417 | Allocated | 2026-12-21 | ST-2404 | 2 | 44.00 | 88.00 |
| SO-773015 | 2026-12-08 | WEB-GUEST |   | Deschutes Rim RV | 61225 S Highway 97 | Bend | OR | VISA |   | Allocated | 2026-12-18 | PL-3325 | 6 | 84.00 | 504.00 |
| SO-773015 | 2026-12-08 | WEB-GUEST |   | Deschutes Rim RV | 61225 S Highway 97 | Bend | OR | VISA |   | Allocated | 2026-12-18 | PL-3432 | 2 | 29.40 | 58.80 |
| SO-773090 | 2026-12-08 | C-40881 | JF-108 | Juniper Flat - Shasta View | 1418 S Mt Shasta Blvd | Mount Shasta | CA | ACCOUNT | JF-26-0417 | Cancelled |   | ST-2050 | 2 | 389.00 | 778.00 |
| SO-773266 | 2026-12-09 | C-40881 | JF-307 | Juniper Flat - Route 66 Williams | 1020 Rodeo Rd | Williams | AZ | ACCOUNT | JF-26-0417 | Allocated | 2026-12-18 | PL-3325 | 4 | 84.00 | 336.00 |
| SO-773266 | 2026-12-09 | C-40881 | JF-307 | Juniper Flat - Route 66 Williams | 1020 Rodeo Rd | Williams | AZ | ACCOUNT | JF-26-0417 | Allocated | 2026-12-18 | PL-3410 | 1 | 38.00 | 38.00 |
| SO-773431 | 2026-12-10 | WEB-GUEST |   | Oakhurst Pines RV Park | 41775 Highway 41 | Oakhurst | CA | VISA |   | Allocated | 2026-12-16 | JN-9022 | 3 | 52.80 | 158.40 |
| SO-773431 | 2026-12-10 | WEB-GUEST |   | Oakhurst Pines RV Park | 41775 Highway 41 | Oakhurst | CA | VISA |   | Allocated | 2026-12-16 | JN-9010 | 2 | 36.00 | 72.00 |
| SO-773588 | 2026-12-11 | C-40881 | JF-205 | Juniper Flat - Icicle Creek | 9765 Icicle Rd | Leavenworth | WA | ACCOUNT | JF-26-0417 | Allocated | 2026-12-22 | ST-2010 | 4 | 118.00 | 472.00 |
| SO-773588 | 2026-12-11 | C-40881 | JF-205 | Juniper Flat - Icicle Creek | 9765 Icicle Rd | Leavenworth | WA | ACCOUNT | JF-26-0417 | Allocated | 2026-12-22 | SF-5210 | 6 | 39.75 | 238.50 |

## oms\_shipto\_export.csv

[Open the file](inputs/oms_shipto_export.csv) · CSV table, 5 KB

| ship\_to\_id | customer\_acct | cust\_location | ship\_name | addr1 | city | state | zip | country | last\_updated |
|---|---|---|---|---|---|---|---|---|---|
| JF-101 | C-40881 | 101 | Juniper Flat - Kaweah River | 44120 SIERRA DR | THREE RIVERS | CA | 93271 | US | 2025-07-07 |
| JF-102 | C-40881 | 102 | Juniper Flat - Oakhurst Pines | PO BOX 2217 | OAKHURST | CA | 93644 | US | 2025-06-06 |
| JF-103 | C-40881 | 103 | Juniper Flat - Estero Bay | 1680 QUINTANA RD | MORRO BAY | CA | 93442 | US | 2025-11-01 |
| JF-104 | C-40881 | 104 | Juniper Flat - Pismo Dunes | 2205 S DOLLIVER ST | PISMO BEACH | CA | 93449 | US | 2025-09-25 |
| JF-105 | C-40881 | 105 | Juniper Flat - Owens Valley | 2860 N SIERRA HWY | BISHOP | CA | 93514 | US | 2025-12-01 |
| JF-106 | C-40881 | 106 | Juniper Flat - Delta Lodi | 11530 W HIGHWAY 12 | LODI | CA | 95242 | US | 2025-06-22 |
| JF-107 | C-40881 | 107 | Juniper Flat - Feather River | PO BOX 344 | QUINCY | CA | 95971 | US | 2025-08-05 |
| JF-108 | C-40881 | 108 | Juniper Flat - Shasta View | 1418 S MT SHASTA BLVD | MOUNT SHASTA | CA | 96067 | US | 2025-04-04 |
| JF-109 | C-40881 | 109 | Juniper Flat - Redwood Harbor | 1890 HIGHWAY 101 S | CRESCENT CITY | CA | 95531 | US | 2025-12-05 |
| JF-110 | C-40881 | 110 | Juniper Flat - Hot Springs Mesa | 67430 DILLON RD | DESERT HOT SPRINGS | CA | 92240 | US | 2025-10-06 |
| JF-111 | C-40881 | 111 | Juniper Flat - Borrego Palms | PO BOX 1180 | BORREGO SPRINGS | CA | 92004 | US | 2025-08-14 |
| JF-112 | C-40881 | 112 | Juniper Flat - Kern River | 12710 SIERRA WAY | KERNVILLE | CA | 93238 | US | 2025-06-22 |
| JF-113 | C-40881 | 113 | Juniper Flat - Donner Meadow | 12650 NORTHWOODS BLVD | TRUCKEE | CA | 96161 | US | 2025-07-05 |
| JF-114 | C-40881 | 114 | Juniper Flat - Tuolumne Oaks | 18520 HIGHWAY 120 | GROVELAND | CA | 95321 | US | 2025-05-06 |
| JF-201 | C-40881 | 201 | Juniper Flat - Deschutes Rim | 61225 S HIGHWAY 97 | BEND | OR | 97702 | US | 2025-02-15 |
| JF-202 | C-40881 | 202 | Juniper Flat - Siuslaw Dunes | 87725 HIGHWAY 101 | FLORENCE | OR | 97439 | US | 2025-06-02 |
| JF-203 | C-40881 | 203 | Juniper Flat - Powder River | 2740 HUGHES LN | BAKER CITY | OR | 97814 | US | 2025-03-08 |
| JF-204 | C-40881 | 204 | Juniper Flat - Rogue Bend | 5010 LOWER RIVER RD | GRANTS PASS | OR | 97526 | US | 2025-08-07 |
| JF-205 | C-40881 | 205 | Juniper Flat - Icicle Creek | 9765 ICICLE RD | LEAVENWORTH | WA | 98826 | US | 2025-04-06 |
| JF-206 | C-40881 | 206 | Juniper Flat - Olympic Strait | 4430 LOWER ELWHA RD | PORT ANGELES | WA | 98362 | US | 2025-01-08 |
| JF-207 | C-40881 | 207 | Juniper Flat - Methow Bend | 18210 HIGHWAY 20 | WINTHROP | WA | 98862 | US | 2025-11-17 |
| JF-301 | C-40881 | 301 | Juniper Flat - Pahrump Valley | 3680 S HOMESTEAD RD | PAHRUMP | NV | 89048 | US | 2025-08-26 |
| JF-302 | C-40881 | 302 | Juniper Flat - Great Basin | 1105 E AULTMAN ST | ELY | NV | 89301 | US | 2025-09-01 |
| JF-303 | C-40881 | 303 | Juniper Flat - Humboldt Junction | 5575 E WINNEMUCCA BLVD | WINNEMUCCA | NV | 89445 | US | 2025-08-23 |
| JF-304 | C-40881 | 304 | Juniper Flat - Quartzsite Flats | PO BOX 4418 | QUARTZSITE | AZ | 85346 | US | 2025-07-17 |
| JF-305 | C-40881 | 305 | Juniper Flat - Glen Canyon | 690 HAUL RD | PAGE | AZ | 86040 | US | 2025-07-16 |
| JF-306 | C-40881 | 306 | Juniper Flat - San Pedro | 1060 S HIGHWAY 80 | BENSON | AZ | 85602 | US | 2025-09-03 |
| JF-307 | C-40881 | 307 | Juniper Flat - Route 66 Williams | 1020 RODEO RD | WILLIAMS | AZ | 86046 | US | 2025-08-05 |
| JF-401 | C-40881 | 401 | Juniper Flat - Moab Rim | 1430 N HIGHWAY 191 | MOAB | UT | 84532 | US | 2025-07-01 |
| JF-402 | C-40881 | 402 | Juniper Flat - Red Canyon | 780 E HIGHWAY 89 | KANAB | UT | 84741 | US | 2025-03-05 |
| JF-403 | C-40881 | 403 | Juniper Flat - Dinosaur Country | 2350 W HIGHWAY 40 | VERNAL | UT | 84078 | US | 2025-07-10 |
| JF-404 | C-40881 | 404 | Juniper Flat - Lake Coeur d'Alene | 4850 N RAMSEY RD | COEUR D'ALENE | ID | 83815 | US | 2025-12-28 |
| JF-405 | C-40881 | 405 | Juniper Flat - Snake River Rim | 2165 BLUE LAKES BLVD N | TWIN FALLS | ID | 83301 | US | 2025-11-01 |
| JF-406 | C-40881 | 406 | Juniper Flat - Madison Fork | PO BOX 909 | WEST YELLOWSTONE | MT | 59758 | US | 2025-03-04 |
| JF-407 | C-40881 | 407 | Juniper Flat - Flathead | 3915 HIGHWAY 93 S | KALISPELL | MT | 59901 | US | 2025-09-17 |
| JF-408 | C-40881 | 408 | Juniper Flat - Absaroka | 2730 NORTH FORK HWY | CODY | WY | 82414 | US | 2025-02-13 |
| JF-409 | C-40881 | 409 | Juniper Flat - Mesa Verde | 27360 HIGHWAY 160 | CORTEZ | CO | 81321 | US | 2025-05-11 |
| JF-410 | C-40881 | 410 | Juniper Flat - Arkansas Headwaters | PO BOX 615 | SALIDA | CO | 81201 | US | 2025-12-07 |
| JF-501 | C-40881 | 501 | Juniper Flat - Tucumcari Mesa | 1900 MOUNTAIN RD | TUCUMCARI | NM | 88401 | US | 2025-07-12 |
| JF-502 | C-40881 | 502 | Juniper Flat - Pedernales | 5690 W US HIGHWAY 290 | FREDERICKSBURG | TX | 78624 | US | 2025-09-01 |
| JF-503 | C-40881 | 503 | Juniper Flat - Aransas Bay | 2715 HIGHWAY 35 N | ROCKPORT | TX | 78382 | US | 2025-08-23 |
| JF-504 | C-40881 | 504 | Juniper Flat - Palo Duro | 8400 S INTERSTATE 27 | AMARILLO | TX | 79118 | US | 2025-06-19 |
| JF-601 | C-40881 | 601 | Juniper Flat - Kachemak Spit | 3735 HOMER SPIT RD | HOMER | AK | 99603 | US | 2025-06-20 |
| JF-602 | C-40881 | 602 | Juniper Flat - Matanuska | 7210 E PALMER-WASILLA HWY | PALMER | AK | 99645 | US | 2025-10-20 |
| JF-603 | C-40881 | 603 | Juniper Flat - Tok Junction | PO BOX 71 | TOK | AK | 99780 | US | 2025-07-06 |
| JF-701 | C-40881 | 701 | Juniper Flat - Frenchman Bay | 136 EDEN ST | BAR HARBOR | ME | 04609 | US | 2025-06-10 |
| JF-702 | C-40881 | 702 | Juniper Flat - Loon Valley | 64 CONNECTOR RD | LINCOLN | NH | 03251 | US | 2025-11-14 |
| JF-703 | C-40881 | 703 | Juniper Flat - Ottauquechee | PO BOX 188 | QUECHEE | VT | 05059 | US | 2025-09-25 |

## park\_directory\_winter\_2026-27.pdf

[Open the file](inputs/park_directory_winter_2026-27.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
Juniper Flat RV Resorts. Park directory, winter 2026-27. Revised December 1, 2026.
Page 1
Juniper Flat RV Resorts: park directory, winter 2026-27
48 parks. Deliveries to the delivery address only. Once a closed park reopens it receives Monday to Friday. Deliveries that arrive on a day a park is not receiving wait for
its next receiving day.
Park
Name
Delivery address
Mailing address
Sites /
cabins
Season
Receives
Unloading
Notes
101
Kaweah River
44120 Sierra Dr, Three Rivers, CA
93271
Same
86 / 10
Year round
Mon-Fri
Tractor with
forks
102
Oakhurst Pines
41775 Highway 41, Oakhurst, CA
93644
PO Box 2217, Oakhurst,
CA 93644
112 / 14
Year round
Mon-Fri
Tractor with
forks
103
Estero Bay
1680 Quintana Rd, Morro Bay, CA
93442
Same
74 / 0
Year round
Mon-Fri
No dock, no
forks
Tight gate on Quintana, pup
trailer only
104
Pismo Dunes
2205 S Dolliver St, Pismo Beach,
CA 93449
Same
140 / 0
Year round
Mon-Fri
Tractor with
forks
105
Owens Valley
2860 N Sierra Hwy, Bishop, CA
93514
Same
95 / 12
Year round
Mon-Fri. Office
closed Dec 30 to Jan
3
No dock, no
forks
106
Delta Lodi
11530 W Highway 12, Lodi, CA
95242
Same
168 / 6
Year round
Mon-Fri
Dock
107
Feather River
70250 Highway 70, Quincy, CA
95971
PO Box 344, Quincy, CA
95971
60 / 8
Closed for winter,
reopens Apr 15,
2027
No receiving
No dock, no
forks
Off season: None. Gate locked,
nobody on site until reopening.
108
Shasta View
1418 S Mt Shasta Blvd, Mount
Shasta, CA 96067
Same
70 / 12
Year round
Mon-Fri
No dock, no
forks
109
Redwood Harbor
1890 Highway 101 S, Crescent
City, CA 95531
Same
88 / 0
Year round
Mon-Fri
No dock, no
forks
110
Hot Springs Mesa
67430 Dillon Rd, Desert Hot
Springs, CA 92240
Same
210 / 0
Year round
Mon-Fri
Tractor with
forks
Peak season now, snowbirds in
111
Borrego Palms
2190 Borrego Springs Rd, Borrego
Springs, CA 92004
PO Box 1180, Borrego
Springs, CA 92004
122 / 0
Year round
Mon, Wed, Fri
No dock, no
forks
112
Kern River
12710 Sierra Way, Kernville, CA
93238
Same
90 / 10
Year round
Mon-Fri
No dock, no
forks
113
Donner Meadow
12650 Northwoods Blvd, Truckee,
CA 96161
Same
66 / 10
Closed for winter,
reopens May 1,
2027
Mon, Wed
No dock, no
forks
Off season: Caretaker takes
small parcels Mon and Wed.
No trucks until the road opens
May 1.
114
Tuolumne Oaks
18520 Highway 120, Groveland, CA
95321
Same
78 / 14
Year round
Mon-Fri. Office
closed Dec 24 to Jan
3
No dock, no
forks
201
Deschutes Rim
61225 S Highway 97, Bend, OR
97702
Same
130 / 14
Year round
Mon-Fri
Tractor with
forks
202
Siuslaw Dunes
87725 Highway 101, Florence, OR
97439
Same
102 / 0
Year round
Mon-Fri
No dock, no
forks
203
Powder River
2740 Hughes Ln, Baker City, OR
97814
Same
64 / 6
Closed for winter,
reopens Apr 1,
2027
Tue, Thu
Tractor with
forks
Off season: Caretaker on site
Tue and Thu, can take anything
including freight.

--- page 2 of 3 ---
Juniper Flat RV Resorts. Park directory, winter 2026-27. Revised December 1, 2026.
Page 2
Park
Name
Delivery address
Mailing address
Sites /
cabins
Season
Receives
Unloading
Notes
204
Rogue Bend
5010 Lower River Rd, Grants Pass,
OR 97526
Same
92 / 8
Year round
Mon-Fri
No dock, no
forks
205
Icicle Creek
9765 Icicle Rd, Leavenworth, WA
98826
Same
84 / 16
Year round
Mon-Fri
Tractor with
forks
206
Olympic Strait
4430 Lower Elwha Rd, Port
Angeles, WA 98362
Same
76 / 8
Year round
Mon-Fri
No dock, no
forks
207
Methow Bend
18210 Highway 20, Winthrop, WA
98862
Same
58 / 10
Closed for winter,
reopens Apr 15,
2027
No receiving
No dock, no
forks
Off season: Send off-season
deliveries c/o Park 205 Icicle
Creek. Mark boxes PARK 207.
301
Pahrump Valley
3680 S Homestead Rd, Pahrump,
NV 89048
Same
185 / 0
Year round
Mon-Fri
Tractor with
forks
302
Great Basin
1105 E Aultman St, Ely, NV 89301
Same
72 / 8
Year round
Mon-Fri. Office
closed Dec 31 to Jan
3
No dock, no
forks
303
Humboldt Junction
5575 E Winnemucca Blvd,
Winnemucca, NV 89445
Same
98 / 6
Year round
Mon-Fri
No dock, no
forks
304
Quartzsite Flats
1255 W Kuehn St, Quartzsite, AZ
85346
PO Box 4418, Quartzsite,
AZ 85346
260 / 0
Year round
Mon-Fri
Tractor with
forks
Peak season now
305
Glen Canyon
690 Haul Rd, Page, AZ 86040
Same
104 / 10
Year round
Mon-Fri
No dock, no
forks
306
San Pedro
1060 S Highway 80, Benson, AZ
85602
Same
132 / 0
Year round
Mon-Fri
Tractor with
forks
307
Route 66 Williams
1020 Rodeo Rd, Williams, AZ
86046
Same
110 / 12
Year round
Mon-Fri
No dock, no
forks
401
Moab Rim
1430 N Highway 191, Moab, UT
84532
Same
118 / 16
Year round
Mon-Fri
Tractor with
forks
402
Red Canyon
780 E Highway 89, Kanab, UT
84741
Same
80 / 12
Year round
Mon-Fri. Office
closed Dec 24 to Jan
3
No dock, no
forks
403
Dinosaur Country
2350 W Highway 40, Vernal, UT
84078
Same
90 / 8
Year round
Mon-Fri
No dock, no
forks
404
Lake Coeur
d'Alene
4850 N Ramsey Rd, Coeur d'Alene,
ID 83815
Same
108 / 10
Year round
Mon-Fri
Tractor with
forks
405
Snake River Rim
2165 Blue Lakes Blvd N, Twin Falls,
ID 83301
Same
96 / 6
Year round
Mon-Fri
No dock, no
forks
406
Madison Fork
310 Targhee Pass Hwy, West
Yellowstone, MT 59758
PO Box 909, West
Yellowstone, MT 59758
142 / 18
Closed for winter,
reopens May 1,
2027
No receiving
Tractor with
forks
Off season: None. Snowed in.
407
Flathead
3915 Highway 93 S, Kalispell, MT
59901
Same
100 / 12
Year round
Tue, Thu
Tractor with
forks
408
Absaroka
2730 North Fork Hwy, Cody, WY
82414
Same
120 / 14
Closed for winter,
reopens May 1,
2027
No receiving
No dock, no
forks
Off season: None.
409
Mesa Verde
27360 Highway 160, Cortez, CO
81321
Same
86 / 8
Year round
Mon-Fri
No dock, no
forks

--- page 3 of 3 ---
Juniper Flat RV Resorts. Park directory, winter 2026-27. Revised December 1, 2026.
Page 3
Park
Name
Delivery address
Mailing address
Sites /
cabins
Season
Receives
Unloading
Notes
410
Arkansas
Headwaters
8040 W Highway 50, Salida, CO
81201
PO Box 615, Salida, CO
81201
74 / 8
Year round
Mon-Fri
No dock, no
forks
501
Tucumcari Mesa
1900 Mountain Rd, Tucumcari, NM
88401
Same
92 / 0
Year round
Mon-Fri
No dock, no
forks
502
Pedernales
5690 W US Highway 290,
Fredericksburg, TX 78624
Same
126 / 12
Year round
Mon-Fri
Tractor with
forks
503
Aransas Bay
2715 Highway 35 N, Rockport, TX
78382
Same
174 / 12
Year round
Mon-Fri
Tractor with
forks
Winter Texans in through
March
504
Palo Duro
8400 S Interstate 27, Amarillo, TX
79118
Same
150 / 10
Year round
Mon-Fri
Dock
601
Kachemak Spit
3735 Homer Spit Rd, Homer, AK
99603
Same
68 / 6
Closed for winter,
reopens May 15,
2027
No receiving
No dock, no
forks
Off season: None.
602
Matanuska
7210 E Palmer-Wasilla Hwy,
Palmer, AK 99645
Same
90 / 10
Year round
Mon-Fri
No dock, no
forks
603
Tok Junction
1313 Alaska Hwy, Tok, AK 99780
PO Box 71, Tok, AK
99780
84 / 4
Closed for winter,
reopens May 15,
2027
No receiving
No dock, no
forks
Off season: None.
701
Frenchman Bay
136 Eden St, Bar Harbor, ME
04609
Same
98 / 10
Closed for winter,
reopens May 8,
2027
No receiving
No dock, no
forks
Off season: Send off-season
deliveries c/o Park 702 Loon
Valley. Mark boxes PARK 701.
702
Loon Valley
64 Connector Rd, Lincoln, NH
03251
Same
82 / 14
Year round
Mon-Fri. Office
closed Dec 25 to Jan
3
No dock, no
forks
Ski season, cabins full from
Dec 26
703
Ottauquechee
5870 Woodstock Rd, Quechee, VT
05059
PO Box 188, Quechee,
VT 05059
70 / 8
Closed for winter,
reopens May 1,
2027
No receiving
No dock, no
forks
Off season: None.
```

## park\_requests\_2027.xlsx

[Open the file](inputs/park_requests_2027.xlsx) · Excel workbook, 26 KB

**Sheet: California**

| Juniper Flat RV Resorts - 2027 season requests, California |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item no. | Item | Unit | 101<br>Kaweah River | 102<br>Oakhurst Pines | 103<br>Estero Bay | 104<br>Pismo Dunes | 105<br>Owens Valley | 106<br>Delta Lodi | 107<br>Feather River | 108<br>Shasta View | 109<br>Redwood Harbor | 110<br>Hot Springs Mesa | 111<br>Borrego Palms | 112<br>Kern River | 113<br>Donner Meadow |
| SAFETY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea | 8 |   |   | 12 | 14 | 10 |   |   |   | 14 |   |   |   |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit |   |   |   |   |   |   | 8 | 12 |   |   |   | 10 | 10 |
| SF-5210 | Smoke/CO combo alarm | ea | 10 | 14 |   |   | 12 |   |   |   |   |   |   |   |   |
| SF-5204 | Smoke alarm, 9 volt | ea |   | 8 |   |   |   | 6 |   |   |   |   |   | 10 |   |
| SF-6099 | First aid kit, 50 person | ea |   |   |   | 2 | 1 | 2 | 2 | 2 |   | 2 | 2 |   | 2 |
| FREEZE PROTECTION |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea |   |   | 8 | 10 | 10 |   |   | 12 |   | 12 | 8 |   |   |
| PL-3410 | Faucet covers | cs of 12 |   | 3 |   |   |   |   | 2 | 2 |   |   |   |   |   |
| PL-3432 | RV antifreeze | cs of 6 |   |   |   |   |   |   | 4 | 3 |   |   |   |   | 8 |
| PL-3440 | Heat cable, 30 ft | ea | 6 |   |   |   | 10 |   | 6 | 10 |   |   |   |   |   |
| SITE AND GROUNDS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea | 8 | 10 |   | 12 | 6 | 14 | 5 | 6 | 6 | 12 |   |   | 6 |
| ST-2010 | Fire ring w/ grate, 36 in | ea | 12 | 14 |   |   | 10 |   |   | 8 |   | 10 |   | 12 |   |
| ST-2105 | Pedestal grill | ea |   |   | 8 | 12 |   | 12 |   |   | 8 |   | 10 | 8 |   |
| ST-2310 | Speed bump, 6 ft | ea |   |   |   | 4 |   | 6 |   |   |   | 6 |   |   |   |
| ST-2200 | Site number posts | pk of 10 | 3 |   |   |   | 4 | 6 |   |   |   | 7 | 5 |   |   |
| ST-2400 | Dog waste station | ea | 4 | 3 |   |   | 2 |   |   | 4 |   | 2 |   | 2 |   |
| ST-2404 | Dog waste bags | cs of 2000 | 4 | 1 | 4 | 4 | 3 |   |   |   | 1 | 1 |   | 3 | 4 |
| EL-8110 | Wall pack light | ea | 4 |   |   |   |   |   | 8 |   |   |   |   |   | 4 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea |   |   |   |   |   |   |   |   | 4 |   | 10 |   |   |
| PL-3120 | Vacuum breakers | pk of 10 |   | 1 |   |   |   |   |   |   |   | 3 |   | 3 | 2 |
| PL-3205 | Sewer hose kit | ea |   |   | 12 | 6 | 6 |   |   |   |   |   |   |   |   |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 10 | 10 | 8 | 6 | 4 | 6 | 16 |   | 8 | 8 |   | 8 |   |
| JN-9010 | Trash bags, 56 gal | cs of 100 |   | 6 | 2 | 4 | 6 | 8 | 4 | 2 |   | 4 | 6 |   |   |
| JN-9040 | Nitrile gloves | cs |   | 3 | 1 |   |   |   | 2 |   | 2 |   | 1 |   |   |
| JN-9105 | Hand sanitizer, gallons | cs of 4 | 3 |   |   |   |   | 3 |   | 1 | 3 |   |   | 1 |   |
| JN-9130 | Wasp spray | cs of 12 |   | 2 |   | 2 |   |   |   |   |   |   |   |   | 3 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 |   |   | 4 |   |   |   |   |   |   |   |   |   |   |
| CS-1310 | Camp lantern (store) | ea |   | 6 | 6 |   |   | 12 |   | 6 |   |   |   |   |   |
| GK-1500 | Hang tags | pk of 500 | 1 | 1 | 1 |   |   |   |   |   |   |   | 1 | 2 | 2 |

… (more columns in the original file)

**Sheet: OR-WA**

| Juniper Flat RV Resorts - 2027 season requests, OR-WA |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |   |   |   |   |
| Item no. | Item | Unit | 201<br>Deschutes Rim | 202<br>Siuslaw Dunes | 203<br>Powder River | 204<br>Rogue Bend | 205<br>Icicle Creek | 206<br>Olympic Strait | 207<br>Methow Bend | Region total |
| SAFETY |   |   |   |   |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea | 8 |   | 6 | 6 | 12 |   |   | 32 |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit |   |   |   |   |   | 8 | 10 | 18 |
| SF-5210 | Smoke/CO combo alarm | ea | 14 |   |   |   | 16 |   |   | 30 |
| SF-5204 | Smoke alarm, 9 volt | ea |   |   |   |   |   |   |   | 0 |
| SF-6099 | First aid kit, 50 person | ea |   |   |   |   | 2 | 2 |   | 4 |
| FREEZE PROTECTION |   |   |   |   |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea | 14 |   |   |   | 10 |   |   | 24 |
| PL-3410 | Faucet covers | cs of 12 | 3 |   | 2 | 2 | 2 |   | 1 | 10 |
| PL-3432 | RV antifreeze | cs of 6 | 6 |   | 8 |   | 4 |   | 8 | 26 |
| PL-3440 | Heat cable, 30 ft | ea |   |   |   |   |   |   | 12 | 12 |
| SITE AND GROUNDS |   |   |   |   |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea | 10 | 8 | 6 | 6 | 6 |   | 5 | 41 |
| ST-2010 | Fire ring w/ grate, 36 in | ea | 16 | 10 | 10 | 10 | 10 |   | 8 | 64 |
| ST-2105 | Pedestal grill | ea |   | 8 |   | 8 |   | 8 |   | 24 |
| ST-2310 | Speed bump, 6 ft | ea | 4 |   |   |   |   |   |   | 4 |
| ST-2200 | Site number posts | pk of 10 | 13 |   | 4 | 4 | 5 |   | 6 | 32 |
| ST-2400 | Dog waste station | ea |   |   |   |   | 2 |   | 2 | 4 |
| ST-2404 | Dog waste bags | cs of 2000 | 1 |   | 1 | 2 | 1 |   | 2 | 7 |
| EL-8110 | Wall pack light | ea |   |   |   | 8 |   |   | 8 | 16 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea |   |   |   | 4 |   |   | 6 | 10 |
| PL-3120 | Vacuum breakers | pk of 10 |   |   |   |   |   |   |   | 0 |
| PL-3205 | Sewer hose kit | ea |   | 6 |   | 6 |   | 6 |   | 18 |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 6 |   | 8 | 10 | 10 | 4 | 12 | 50 |
| JN-9010 | Trash bags, 56 gal | cs of 100 | 8 | 6 | 4 |   | 4 | 4 | 8 | 34 |
| JN-9040 | Nitrile gloves | cs | 1 | 1 |   |   | 1 | 2 |   | 5 |
| JN-9105 | Hand sanitizer, gallons | cs of 4 |   | 3 | 2 |   |   |   | 2 | 7 |
| JN-9130 | Wasp spray | cs of 12 |   | 1 | 2 |   | 3 |   |   | 6 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 |   |   |   |   | 4 | 2 |   | 6 |
| CS-1310 | Camp lantern (store) | ea |   | 6 |   |   |   |   |   | 6 |
| GK-1500 | Hang tags | pk of 500 |   | 1 |   |   |   | 1 |   | 2 |

**Sheet: NV-AZ**

| Juniper Flat RV Resorts - 2027 season requests, NV-AZ |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |   |   |   |   |
| Item no. | Item | Unit | 301<br>Pahrump Valley | 302<br>Great Basin | 303<br>Humboldt Junction | 304<br>Quartzsite Flats | 305<br>Glen Canyon | 306<br>San Pedro | 307<br>Route 66 Williams | Region total |
| SAFETY |   |   |   |   |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea | 12 |   | 9 | 10 |   | 8 | 10 | 49 |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit |   |   |   |   | 10 |   |   | 10 |
| SF-5210 | Smoke/CO combo alarm | ea |   | 8 |   |   |   |   |   | 8 |
| SF-5204 | Smoke alarm, 9 volt | ea |   |   |   |   |   | 6 |   | 6 |
| SF-6099 | First aid kit, 50 person | ea |   |   |   | 2 | 2 | 3 | 3 | 10 |
| FREEZE PROTECTION |   |   |   |   |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea |   | 10 | 12 | 16 | 8 |   | 12 | 58 |
| PL-3410 | Faucet covers | cs of 12 |   | 2 | 2 |   |   |   | 3 | 7 |
| PL-3432 | RV antifreeze | cs of 6 |   | 8 | 3 |   | 3 |   |   | 14 |
| PL-3440 | Heat cable, 30 ft | ea |   |   | 8 |   | 4 |   |   | 12 |
| SITE AND GROUNDS |   |   |   |   |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea | 10 | 5 |   | 14 | 8 | 8 | 8 | 53 |
| ST-2010 | Fire ring w/ grate, 36 in | ea | 12 |   | 10 |   | 12 |   | 14 | 48 |
| ST-2105 | Pedestal grill | ea | 10 |   |   | 12 |   | 10 |   | 32 |
| ST-2310 | Speed bump, 6 ft | ea | 6 |   |   | 8 |   | 4 |   | 18 |
| ST-2200 | Site number posts | pk of 10 |   | 8 |   |   |   | 14 |   | 22 |
| ST-2400 | Dog waste station | ea |   |   |   |   | 2 |   | 3 | 5 |
| ST-2404 | Dog waste bags | cs of 2000 |   |   | 2 | 4 | 1 | 1 | 1 | 9 |
| EL-8110 | Wall pack light | ea |   |   | 6 | 4 | 6 |   | 4 | 20 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea | 6 |   |   | 6 |   |   | 6 | 18 |
| PL-3120 | Vacuum breakers | pk of 10 | 3 |   | 2 |   |   | 1 | 2 | 8 |
| PL-3205 | Sewer hose kit | ea |   | 6 | 12 |   |   |   | 4 | 22 |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 12 | 8 | 4 |   | 8 |   | 8 | 40 |
| JN-9010 | Trash bags, 56 gal | cs of 100 | 8 |   | 4 | 6 |   | 4 | 2 | 24 |
| JN-9040 | Nitrile gloves | cs |   | 3 |   | 1 | 2 |   |   | 6 |
| JN-9105 | Hand sanitizer, gallons | cs of 4 |   |   |   |   | 1 |   | 1 | 2 |
| JN-9130 | Wasp spray | cs of 12 |   | 1 | 2 |   |   | 1 | 2 | 6 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 | 6 |   | 3 |   |   |   | 2 | 11 |
| CS-1310 | Camp lantern (store) | ea |   | 12 |   | 6 |   | 6 |   | 24 |
| GK-1500 | Hang tags | pk of 500 |   | 2 | 1 |   | 2 |   |   | 5 |

**Sheet: Rockies**

| Juniper Flat RV Resorts - 2027 season requests, Rockies |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item no. | Item | Unit | 401<br>Moab Rim | 402<br>Red Canyon | 403<br>Dinosaur Country | 404<br>Lake Coeur d'Alene | 405<br>Snake River Rim | 406<br>Madison Fork | 407<br>Flathead | 408<br>Absaroka | 409<br>Mesa Verde | 410<br>Arkansas Headwaters | Region total |
| SAFETY |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea |   |   | 8 | 8 | 6 |   |   | 12 | 6 |   | 40 |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit | 16 | 12 |   |   |   | 18 |   |   |   | 8 | 54 |
| SF-5210 | Smoke/CO combo alarm | ea |   |   |   | 10 |   |   | 12 | 14 |   |   | 36 |
| SF-5204 | Smoke alarm, 9 volt | ea |   | 12 |   |   | 6 |   |   |   |   |   | 18 |
| SF-6099 | First aid kit, 50 person | ea |   |   | 1 |   |   |   |   | 1 | 1 | 3 | 6 |
| FREEZE PROTECTION |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea | 12 |   | 10 | 12 | 10 | 12 | 12 | 10 | 10 | 10 | 98 |
| PL-3410 | Faucet covers | cs of 12 | 3 | 2 | 2 | 3 | 2 | 4 | 2 | 3 |   |   | 21 |
| PL-3432 | RV antifreeze | cs of 6 | 2 |   | 3 | 2 | 8 |   |   | 2 | 6 |   | 23 |
| PL-3440 | Heat cable, 30 ft | ea | 4 | 10 | 10 |   | 4 |   | 6 |   | 4 |   | 38 |
| SITE AND GROUNDS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea | 10 | 6 | 6 | 8 | 6 | 12 | 8 | 10 | 6 | 5 | 77 |
| ST-2010 | Fire ring w/ grate, 36 in | ea | 16 | 10 | 10 | 12 | 10 | 20 | 12 | 16 | 10 | 8 | 124 |
| ST-2105 | Pedestal grill | ea | 8 |   |   |   | 8 |   |   | 8 |   |   | 24 |
| ST-2310 | Speed bump, 6 ft | ea |   |   |   | 4 |   |   |   |   |   |   | 4 |
| ST-2200 | Site number posts | pk of 10 | 12 | 3 |   |   |   | 5 |   |   |   |   | 20 |
| ST-2400 | Dog waste station | ea |   | 2 |   |   | 2 | 2 |   |   | 3 |   | 9 |
| ST-2404 | Dog waste bags | cs of 2000 | 3 | 1 | 1 | 2 |   | 4 | 3 | 4 | 3 |   | 21 |
| EL-8110 | Wall pack light | ea |   |   | 8 | 4 |   |   |   |   |   | 8 | 20 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea |   |   | 4 |   |   |   | 10 | 4 |   | 6 | 24 |
| PL-3120 | Vacuum breakers | pk of 10 |   | 3 |   |   |   |   | 1 | 1 |   | 2 | 7 |
| PL-3205 | Sewer hose kit | ea |   |   |   |   | 4 | 4 |   |   |   |   | 8 |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |   |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 8 |   |   | 12 | 6 | 16 | 8 | 8 | 16 | 4 | 78 |
| JN-9010 | Trash bags, 56 gal | cs of 100 | 4 | 2 | 2 | 4 | 4 | 4 | 4 |   | 4 | 4 | 32 |
| JN-9040 | Nitrile gloves | cs | 3 | 1 | 1 |   | 3 | 2 | 3 |   |   | 3 | 16 |
| JN-9105 | Hand sanitizer, gallons | cs of 4 |   |   | 2 |   | 1 | 2 |   |   |   |   | 5 |
| JN-9130 | Wasp spray | cs of 12 |   | 3 | 3 |   | 1 |   |   |   |   | 1 | 8 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 | 6 |   | 6 | 4 |   |   | 2 | 4 |   | 4 | 26 |
| CS-1310 | Camp lantern (store) | ea |   |   |   |   |   |   |   |   |   | 6 | 6 |
| GK-1500 | Hang tags | pk of 500 | 1 |   |   | 1 | 1 |   |   |   |   | 1 | 4 |

**Sheet: NM-TX**

| Juniper Flat RV Resorts - 2027 season requests, NM-TX |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |   |
| Item no. | Item | Unit | 501<br>Tucumcari Mesa | 502<br>Pedernales | 503<br>Aransas Bay | 504<br>Palo Duro | Region total |
| SAFETY |   |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea |   | 10 | 12 | 10 | 32 |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit |   |   |   |   | 0 |
| SF-5210 | Smoke/CO combo alarm | ea |   | 12 | 12 |   | 24 |
| SF-5204 | Smoke alarm, 9 volt | ea |   |   |   | 10 | 10 |
| SF-6099 | First aid kit, 50 person | ea | 2 |   | 1 |   | 3 |
| FREEZE PROTECTION |   |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea | 8 |   | 10 | 14 | 32 |
| PL-3410 | Faucet covers | cs of 12 | 2 |   |   | 4 | 6 |
| PL-3432 | RV antifreeze | cs of 6 |   |   |   | 8 | 8 |
| PL-3440 | Heat cable, 30 ft | ea |   |   |   | 12 | 12 |
| SITE AND GROUNDS |   |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea |   | 10 | 12 | 12 | 34 |
| ST-2010 | Fire ring w/ grate, 36 in | ea |   | 12 |   | 14 | 26 |
| ST-2105 | Pedestal grill | ea | 8 | 10 | 14 | 10 | 42 |
| ST-2310 | Speed bump, 6 ft | ea |   | 4 | 6 | 6 | 16 |
| ST-2200 | Site number posts | pk of 10 |   |   |   |   | 0 |
| ST-2400 | Dog waste station | ea |   |   |   | 2 | 2 |
| ST-2404 | Dog waste bags | cs of 2000 | 1 |   | 4 |   | 5 |
| EL-8110 | Wall pack light | ea |   |   |   |   | 0 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea | 6 |   |   |   | 6 |
| PL-3120 | Vacuum breakers | pk of 10 |   | 2 |   |   | 2 |
| PL-3205 | Sewer hose kit | ea |   |   | 4 |   | 4 |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 12 |   | 10 | 8 | 30 |
| JN-9010 | Trash bags, 56 gal | cs of 100 | 4 | 4 | 6 |   | 14 |
| JN-9040 | Nitrile gloves | cs | 2 | 3 |   |   | 5 |
| JN-9105 | Hand sanitizer, gallons | cs of 4 |   | 3 |   |   | 3 |
| JN-9130 | Wasp spray | cs of 12 |   | 3 |   | 1 | 4 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 | 2 | 2 |   |   | 4 |
| CS-1310 | Camp lantern (store) | ea |   | 12 |   |   | 12 |
| GK-1500 | Hang tags | pk of 500 | 1 | 2 |   |   | 3 |

**Sheet: Alaska**

| Juniper Flat RV Resorts - 2027 season requests, Alaska |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |
| Item no. | Item | Unit | 601<br>Kachemak Spit | 602<br>Matanuska | 603<br>Tok Junction | Region total |
| SAFETY |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea | 6 | 8 |   | 14 |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit |   |   | 4 | 4 |
| SF-5210 | Smoke/CO combo alarm | ea |   | 10 |   | 10 |
| SF-5204 | Smoke alarm, 9 volt | ea |   |   |   | 0 |
| SF-6099 | First aid kit, 50 person | ea |   | 2 | 2 | 4 |
| FREEZE PROTECTION |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea |   | 12 | 6 | 18 |
| PL-3410 | Faucet covers | cs of 12 | 2 | 2 | 2 | 6 |
| PL-3432 | RV antifreeze | cs of 6 | 2 |   | 4 | 6 |
| PL-3440 | Heat cable, 30 ft | ea |   |   |   | 0 |
| SITE AND GROUNDS |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea |   |   |   | 0 |
| ST-2010 | Fire ring w/ grate, 36 in | ea |   |   |   | 0 |
| ST-2105 | Pedestal grill | ea |   |   |   | 0 |
| ST-2310 | Speed bump, 6 ft | ea |   |   |   | 0 |
| ST-2200 | Site number posts | pk of 10 |   | 5 |   | 5 |
| ST-2400 | Dog waste station | ea | 3 |   |   | 3 |
| ST-2404 | Dog waste bags | cs of 2000 | 2 |   |   | 2 |
| EL-8110 | Wall pack light | ea |   | 4 |   | 4 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea |   |   |   | 0 |
| PL-3120 | Vacuum breakers | pk of 10 | 1 |   |   | 1 |
| PL-3205 | Sewer hose kit | ea |   |   |   | 0 |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 8 | 16 | 12 | 36 |
| JN-9010 | Trash bags, 56 gal | cs of 100 | 6 |   | 4 | 10 |
| JN-9040 | Nitrile gloves | cs | 1 | 2 |   | 3 |
| JN-9105 | Hand sanitizer, gallons | cs of 4 |   | 2 | 2 | 4 |
| JN-9130 | Wasp spray | cs of 12 | 1 | 1 |   | 2 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 | 6 | 4 |   | 10 |
| CS-1310 | Camp lantern (store) | ea |   |   |   | 0 |
| GK-1500 | Hang tags | pk of 500 | 1 |   | 2 | 3 |

**Sheet: New England**

| Juniper Flat RV Resorts - 2027 season requests, New England |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collected from park managers Nov 16 to Dec 11. Item numbers are off last year's order guide. |   |   |   |   |   |   |
| Item no. | Item | Unit | 701<br>Frenchman Bay | 702<br>Loon Valley | 703<br>Ottauquechee | Region total |
| SAFETY |   |   |   |   |   |   |
| SF-4410 | Fire extinguisher, 4 lb wall type | ea |   |   | 6 | 6 |
| KT-7001 | Cabin safety kit (extinguisher + alarm + first aid) | kit |   | 14 |   | 14 |
| SF-5210 | Smoke/CO combo alarm | ea | 10 |   | 8 | 18 |
| SF-5204 | Smoke alarm, 9 volt | ea |   |   |   | 0 |
| SF-6099 | First aid kit, 50 person | ea |   | 1 |   | 1 |
| FREEZE PROTECTION |   |   |   |   |   |   |
| PL-3320 | Heated water hose, 25 ft (site hookups) | ea |   | 12 |   | 12 |
| PL-3410 | Faucet covers | cs of 12 | 2 |   | 2 | 4 |
| PL-3432 | RV antifreeze | cs of 6 | 6 | 4 |   | 10 |
| PL-3440 | Heat cable, 30 ft | ea |   |   |   | 0 |
| SITE AND GROUNDS |   |   |   |   |   |   |
| ST-2051 | Picnic table, 6 ft | ea | 8 | 6 |   | 14 |
| ST-2010 | Fire ring w/ grate, 36 in | ea | 10 | 8 | 8 | 26 |
| ST-2105 | Pedestal grill | ea |   |   | 6 | 6 |
| ST-2310 | Speed bump, 6 ft | ea |   |   |   | 0 |
| ST-2200 | Site number posts | pk of 10 |   |   |   | 0 |
| ST-2400 | Dog waste station | ea |   |   |   | 0 |
| ST-2404 | Dog waste bags | cs of 2000 |   | 2 | 3 | 5 |
| EL-8110 | Wall pack light | ea | 4 |   | 4 | 8 |
| PL-3105 | Drinking water hose, 50 ft, plain | ea |   |   | 4 | 4 |
| PL-3120 | Vacuum breakers | pk of 10 |   |   |   | 0 |
| PL-3205 | Sewer hose kit | ea |   |   | 12 | 12 |
| HOUSEKEEPING AND STORE |   |   |   |   |   |   |
| JN-9020 | Toilet tissue | cs of 60 rolls | 12 | 10 |   | 22 |
| JN-9010 | Trash bags, 56 gal | cs of 100 | 8 | 6 | 2 | 16 |
| JN-9040 | Nitrile gloves | cs |   |   |   | 0 |
| JN-9105 | Hand sanitizer, gallons | cs of 4 | 1 |   |   | 1 |
| JN-9130 | Wasp spray | cs of 12 | 1 |   | 3 | 4 |
| CS-1201 | Propane, 1 lb cans (store) | cs of 12 |   |   |   | 0 |
| CS-1310 | Camp lantern (store) | ea |   |   |   | 0 |
| GK-1500 | Hang tags | pk of 500 | 1 | 1 |   | 2 |

**Sheet: Manager notes**

| Park | Name | Date | Note |
|---|---|---|---|
| 101 | Kaweah River | 11/18 | Extinguishers are spares for the shop and the golf carts. Ones on the buildings were serviced in October. |
| 102 | Oakhurst Pines | 11/20 | 9 volt alarms for the 8 older cabins, the batteries we have are dead anyway. I went ahead and ordered a little tissue and trash bags on my card 12/10. |
| 103 | Estero Bay | 11/24 | Hoses would be nice to sell out of the store. We don't get freezes. |
| 104 | Pismo Dunes | 11/19 | 12 extinguishers to get ahead of 2028 when the current ones hit their date. Heated hoses: a few winter people ask to borrow one. |
| 105 | Owens Valley | 12/1 | Fire dept walked the property 11/30 and wrote us up. 14 hookup pedestals and laundry with no extinguisher. Reinspection is Jan 6. Pipes froze twice already. Office shuts Dec 30 to Jan 3. |
| 106 | Delta Lodi | 11/17 | Extinguishers: extras for the storage units. No rush. |
| 107 | Feather River | 11/16 | We're shut. Nothing needed until we open 4/15, kits are for the cabins then. |
| 108 | Shasta View | 12/4 | All 12 cabins are rented through ski season and the old alarms and extinguishers came out with the remodel. Nothing in there right now. I cancelled the two tables I had ordered, they're on this list instead. |
| 110 | Hot Springs Mesa | 11/23 | Snowbirds are in and they eat up tables and grills. Extinguishers are to replace ones that still have a couple of years left. Hoses for the store. |
| 111 | Borrego Palms | 11/30 | Mail goes to the PO box. Gate is open for deliveries Mon, Wed, Fri only. Hoses just to have a few on the shelf. |
| 112 | Kern River | 12/2 | Cabins already have working extinguishers and alarms, kits are so they all match for 2027. |
| 113 | Donner Meadow | 11/16 | Kits are for when the cabins open in May. Caretaker can stash boxes in the office. |
| 114 | Tuolumne Oaks | 12/3 | Kits are an upgrade, what we have passed inspection in September. We close the office Christmas Eve through Jan 3. |
| 201 | Deschutes Rim | 12/8 | Put 6 heated hoses and 2 cases of antifreeze on my card on 12/8 because it was 9 degrees. They count toward my numbers. Extinguishers are backups for the maintenance carts. |
| 203 | Powder River | 12/1 | Closed but the caretaker lives here. The 6 extinguishers are for the caretaker house and shop, the old ones lost pressure and we tossed them. |
| 204 | Rogue Bend | 11/20 | Extinguishers for a second set in the clubhouse. Already covered otherwise. |
| 205 | Icicle Creek | 12/7 | County fire marshal notice dated 12/3: 12 missing or dead extinguishers, correct by Jan 8 or the cabins get closed. I ordered 6 combo alarms and 4 fire rings on 12/11, subtract those. We'll hold boxes for Methow Bend too. |
| 206 | Olympic Strait | 12/2 | 8 cabins booked over New Year's. Extinguishers were recalled and hauled off, alarms are from 2009. |
| 207 | Methow Bend | 11/17 | Kits can wait for April, cabins are drained and locked. |
| 301 | Pahrump Valley | 11/19 | 12 extinguishers, spares. Would be good to have a few on hand. |
| 302 | Great Basin | 12/2 | Was minus 4 last night. Office closed Dec 31 to Jan 3. |
| 303 | Humboldt Junction | 12/8 | Insurance inspection found 9 sites and the pump house without extinguishers, they want photos of new ones by Jan 11. |
| 304 | Quartzsite Flats | 12/4 | Extinguishers: 10 went flat in the heat and were pulled, those spots are bare with a full park. The heated hoses are only for store stock, it's 70 here. Ordered 4 grills and 2 cases of dog bags on 12/7. |
| 305 | Glen Canyon | 12/3 | Cabins are occupied by the dam contractors until March and have no alarms or extinguishers since the rewire. |
| 306 | San Pedro | 11/19 | Extinguishers to swap older ones sometime next year. |
| 307 | Route 66 Williams | 12/9 | 10 extinguishers failed the annual check, tagged out of service. I bought 4 heated hoses and a case of faucet covers 12/9, take them off mine. |
| 401 | Moab Rim | 12/4 | Kits: 4 ordered on 12/3 with 4 hoses, need the other 12. All 16 cabins are open this winter and the new units have bare walls. |
| 402 | Red Canyon | 11/30 | Kits are to freshen up the cabins in spring, current gear is in date. Closed Dec 24 to Jan 3. |
| 403 | Dinosaur Country | 12/3 | 8 extinguishers tagged dead by the service company, nothing in those spots now. |
| 404 | Lake Coeur d'Alene | 11/20 | Extinguishers just to have extras. |
| 405 | Snake River Rim | 12/3 | I already got 2 tables and 4 rings coming, ordered 12/2. Extinguishers are spares for the maintenance barn. |
| 406 | Madison Fork | 11/16 | Everything for May. Road isn't plowed. |
| 407 | Flathead | 12/1 | Winter hours, I'm only here to receive Tue and Thu. |
| 408 | Absaroka | 11/16 | All of this is for the May opening. |
| 409 | Mesa Verde | 12/2 | 6 extinguishers stolen off the bathhouse and laundry. Nothing there at the moment. |
| 410 | Arkansas Headwaters | 12/4 | 8 cabins rented all winter. Old alarms chirped so people took them down, and the extinguishers are out of date. Mail is the PO box, deliveries to the highway address. |
| 502 | Pedernales | 11/23 | Extinguishers are for 2027 replacements, ours are tagged through next fall. |
| 503 | Aransas Bay | 12/9 | Insurance carrier inspected 12/7, 12 extinguishers missing on the docks and in the bathhouses. They will drop us if it isn't fixed by Jan 8. Heated hoses for the store if there are any. |
| 504 | Palo Duro | 12/5 | 10 extinguishers condemned. I got 4 on order 12/4 along with 2 cases of tissue, still need the rest. Cold enough here that the hoses are not optional. |
| 601 | Kachemak Spit | 11/16 | Closed until mid May, no one to sign. |
| 602 | Matanuska | 12/8 | Borough fire inspector was here 12/7, short 8 extinguishers, he's back Jan 15. Also low on propane for the store. |
| 603 | Tok Junction | 11/16 | Opening May 15. Please don't send anything before. |
| 701 | Frenchman Bay | 11/17 | Loon Valley will hold our boxes for the winter. |
| 702 | Loon Valley | 12/7 | 14 cabins full from Dec 26 and there's nothing on the walls since the old gear was pulled. Need the kits before we close the office on Christmas. |
| 703 | Ottauquechee | 11/17 | Closed. Extinguishers are for opening in May. |

## stock\_snapshot\_2026-12-14.xlsx

[Open the file](inputs/stock_snapshot_2026-12-14.xlsx) · Excel workbook, 11 KB

**Sheet: On hand**

| Stock snapshot, Mon 12/14/2026 6:10 AM. Available = on hand less allocated (open orders, all customers) less QC hold. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| SKU | Description | DC | On hand | Allocated | QC hold | Available |
| CS-1201 | Propane cylinder, 1 lb camp size, case of 12 | FRS | 114 | 16 | 2 | 96 |
| CS-1201 | Propane cylinder, 1 lb camp size, case of 12 | SLC | 0 | 0 | 0 | 0 |
| CS-1201 | Propane cylinder, 1 lb camp size, case of 12 | MEM | 96 | 22 | 4 | 70 |
| CS-1310 | LED camp lantern, 400 lumen, D cell (cells not included) | FRS | 97 | 23 | 2 | 72 |
| CS-1310 | LED camp lantern, 400 lumen, D cell (cells not included) | SLC | 64 | 16 | 0 | 48 |
| CS-1310 | LED camp lantern, 400 lumen, D cell (cells not included) | MEM | 78 | 14 | 4 | 60 |
| EL-8110 | LED wall pack, 40 W, dusk to dawn | FRS | 93 | 7 | 2 | 84 |
| EL-8110 | LED wall pack, 40 W, dusk to dawn | SLC | 40 | 0 | 0 | 40 |
| EL-8110 | LED wall pack, 40 W, dusk to dawn | MEM | 37 | 1 | 0 | 36 |
| GK-1500 | Registration hang tag, numbered, pack of 500 | FRS | 51 | 7 | 4 | 40 |
| GK-1500 | Registration hang tag, numbered, pack of 500 | SLC | 25 | 3 | 0 | 22 |
| GK-1500 | Registration hang tag, numbered, pack of 500 | MEM | 22 | 4 | 0 | 18 |
| JN-9010 | Can liner, 56 gal, 1.5 mil, case of 100 | FRS | 373 | 73 | 0 | 300 |
| JN-9010 | Can liner, 56 gal, 1.5 mil, case of 100 | SLC | 182 | 0 | 2 | 180 |
| JN-9010 | Can liner, 56 gal, 1.5 mil, case of 100 | MEM | 247 | 27 | 0 | 220 |
| JN-9022 | Toilet tissue, RV and septic safe, case of 96 rolls | FRS | 295 | 35 | 0 | 260 |
| JN-9022 | Toilet tissue, RV and septic safe, case of 96 rolls | SLC | 164 | 24 | 0 | 140 |
| JN-9022 | Toilet tissue, RV and septic safe, case of 96 rolls | MEM | 212 | 48 | 4 | 160 |
| JN-9040 | Nitrile gloves, 5 mil, case of 10 boxes | FRS | 82 | 2 | 0 | 80 |
| JN-9040 | Nitrile gloves, 5 mil, case of 10 boxes | SLC | 49 | 9 | 0 | 40 |
| JN-9040 | Nitrile gloves, 5 mil, case of 10 boxes | MEM | 74 | 14 | 0 | 60 |
| JN-9105 | Hand sanitizer gel, 70% alcohol, 1 gal, case of 4 | FRS | 74 | 4 | 0 | 70 |
| JN-9105 | Hand sanitizer gel, 70% alcohol, 1 gal, case of 4 | SLC | 0 | 0 | 0 | 0 |
| JN-9105 | Hand sanitizer gel, 70% alcohol, 1 gal, case of 4 | MEM | 44 | 0 | 0 | 44 |
| JN-9130 | Wasp and hornet spray, aerosol, 14 oz, case of 12 | FRS | 58 | 6 | 0 | 52 |
| JN-9130 | Wasp and hornet spray, aerosol, 14 oz, case of 12 | SLC | 0 | 0 | 0 | 0 |
| JN-9130 | Wasp and hornet spray, aerosol, 14 oz, case of 12 | MEM | 44 | 4 | 0 | 40 |
| KT-7001 | Cabin safety kit (see Kits tab) | FRS |   |   |   | 42 |
| KT-7001 | Cabin safety kit (see Kits tab) | SLC |   |   |   | 0 |
| KT-7001 | Cabin safety kit (see Kits tab) | MEM |   |   |   | 50 |
| PL-3105 | Drinking water hose, unheated, 5/8 in x 50 ft | FRS | 162 | 12 | 0 | 150 |
| PL-3105 | Drinking water hose, unheated, 5/8 in x 50 ft | SLC | 120 | 28 | 2 | 90 |
| PL-3105 | Drinking water hose, unheated, 5/8 in x 50 ft | MEM | 160 | 40 | 0 | 120 |
| PL-3120 | Hose bibb vacuum breaker, brass, 3/4 in, pack of 10 | FRS | 67 | 5 | 2 | 60 |
| PL-3120 | Hose bibb vacuum breaker, brass, 3/4 in, pack of 10 | SLC | 27 | 3 | 0 | 24 |
| PL-3120 | Hose bibb vacuum breaker, brass, 3/4 in, pack of 10 | MEM | 34 | 4 | 0 | 30 |
| PL-3205 | RV sewer hose kit, 20 ft with fittings | FRS | 83 | 11 | 0 | 72 |
| PL-3205 | RV sewer hose kit, 20 ft with fittings | SLC | 65 | 5 | 0 | 60 |
| PL-3205 | RV sewer hose kit, 20 ft with fittings | MEM | 56 | 8 | 0 | 48 |
| PL-3325 | Heated drinking water hose, 25 ft, 120 V, gen 2 | FRS | 49 | 5 | 0 | 44 |
| PL-3325 | Heated drinking water hose, 25 ft, 120 V, gen 2 | SLC | 91 | 19 | 0 | 72 |
| PL-3325 | Heated drinking water hose, 25 ft, 120 V, gen 2 | MEM | 20 | 0 | 0 | 20 |
| PL-3350 | Heated drinking water hose, 50 ft, 120 V, gen 2 | FRS | 0 | 0 | 0 | 0 |
| PL-3350 | Heated drinking water hose, 50 ft, 120 V, gen 2 | SLC | 29 | 5 | 0 | 24 |
| PL-3350 | Heated drinking water hose, 50 ft, 120 V, gen 2 | MEM | 0 | 0 | 0 | 0 |
| PL-3390 | Heated utility hose, 25 ft, 120 V, rubber, farm and stock tank | FRS | 212 | 52 | 0 | 160 |
| PL-3390 | Heated utility hose, 25 ft, 120 V, rubber, farm and stock tank | SLC | 283 | 61 | 2 | 220 |
| PL-3390 | Heated utility hose, 25 ft, 120 V, rubber, farm and stock tank | MEM | 100 | 10 | 0 | 90 |
| PL-3410 | Outdoor faucet cover, insulated, case of 12 | FRS | 105 | 15 | 0 | 90 |
| PL-3410 | Outdoor faucet cover, insulated, case of 12 | SLC | 131 | 11 | 0 | 120 |
| PL-3410 | Outdoor faucet cover, insulated, case of 12 | MEM | 68 | 8 | 0 | 60 |
| PL-3432 | RV antifreeze, propylene glycol, -50F, case of 6 gal | FRS | 166 | 22 | 4 | 140 |
| PL-3432 | RV antifreeze, propylene glycol, -50F, case of 6 gal | SLC | 121 | 25 | 0 | 96 |
| PL-3432 | RV antifreeze, propylene glycol, -50F, case of 6 gal | MEM | 101 | 17 | 4 | 80 |
| PL-3440 | Pipe heat cable, self-regulating, 30 ft | FRS | 73 | 13 | 0 | 60 |
| PL-3440 | Pipe heat cable, self-regulating, 30 ft | SLC | 134 | 24 | 0 | 110 |
| PL-3440 | Pipe heat cable, self-regulating, 30 ft | MEM | 53 | 13 | 0 | 40 |
| SF-4402 | Extinguisher, ABC dry chemical, 2.5 lb, 1A:10B:C, vehicle bracket | FRS | 367 | 57 | 0 | 310 |

… (57 more rows in the original file)

**Sheet: Inbound**

| Supplier PO | SKU | DC | Dock date | Qty | Status |
|---|---|---|---|---|---|
| P88284 | ST-2050 | FRS | 2026-12-18 | 48 | In transit, dock appointment confirmed |
| P88321 | ST-2105 | FRS | 2026-12-18 | 24 | In transit, dock appointment confirmed |
| P88358 | ST-2050 | SLC | 2026-12-21 | 30 | In transit, dock appointment confirmed |
| P88395 | ST-2010 | FRS | 2026-12-21 | 48 | In transit, dock appointment confirmed |
| P88432 | SF-4410 | FRS | 2026-12-22 | 54 | In transit, dock appointment confirmed |
| P88469 | PL-3325 | FRS | 2026-12-23 | 40 | In transit, dock appointment confirmed |
| P88506 | SF-4410 | MEM | 2027-01-12 | 144 | Confirmed by supplier |
| P88543 | ST-2010 | SLC | 2027-01-13 | 120 | Confirmed by supplier |
| P88580 | PL-3325 | SLC | 2027-01-14 | 120 | Confirmed by supplier |
| P88617 | ST-2105 | MEM | 2027-01-15 | 72 | Confirmed by supplier |
| P88654 | SF-4410 | FRS | 2027-01-19 | 144 | Confirmed by supplier |
| P88691 | ST-2050 | SLC | 2027-01-20 | 90 | Confirmed by supplier |
| P88728 | ST-2310 | FRS | 2027-01-20 | 24 | Confirmed by supplier |
| P88765 | ST-2050 | FRS | 2027-01-25 | 60 | Confirmed by supplier |
| P88802 | ST-2010 | MEM | 2027-01-27 | 60 | Confirmed by supplier |
| P88839 | ST-2050 | MEM | 2027-02-09 | 60 | Confirmed by supplier |

## transit\_days.csv

[Open the file](inputs/transit_days.csv) · CSV table, 2 KB

| origin\_dc | dest\_zip3 | parcel\_ground\_days | ltl\_days |
|---|---|---|---|
| FRS | 032 | 5 | 6 |
| FRS | 046 | 5 | 7 |
| FRS | 050 | 5 | 6 |
| FRS | 597 | 4 | 4 |
| FRS | 599 | 4 | 5 |
| FRS | 783 | 4 | 5 |
| FRS | 786 | 4 | 4 |
| FRS | 791 | 3 | 4 |
| FRS | 812 | 4 | 4 |
| FRS | 813 | 3 | 3 |
| FRS | 824 | 4 | 4 |
| FRS | 833 | 3 | 3 |
| FRS | 838 | 4 | 4 |
| FRS | 840 | 3 | 3 |
| FRS | 845 | 3 | 3 |
| FRS | 847 | 3 | 3 |
| FRS | 853 | 2 | 2 |
| FRS | 856 | 3 | 3 |
| FRS | 860 | 3 | 3 |
| FRS | 884 | 3 | 4 |
| FRS | 890 | 2 | 2 |
| FRS | 893 | 3 | 3 |
| FRS | 894 | 2 | 2 |
| FRS | 920 | 2 | 2 |
| FRS | 922 | 2 | 2 |
| FRS | 932 | 1 | 1 |
| FRS | 934 | 1 | 1 |
| FRS | 935 | 2 | 2 |
| FRS | 936 | 1 | 1 |
| FRS | 952 | 1 | 1 |
| FRS | 953 | 1 | 1 |
| FRS | 955 | 2 | 3 |
| FRS | 959 | 2 | 2 |
| FRS | 960 | 2 | 2 |
| FRS | 961 | 2 | 2 |
| FRS | 974 | 3 | 3 |
| FRS | 975 | 2 | 3 |
| FRS | 977 | 3 | 3 |
| FRS | 978 | 3 | 4 |
| FRS | 983 | 4 | 4 |
| FRS | 988 | 4 | 4 |
| FRS | 996 | 6 | no service |
| FRS | 997 | 7 | no service |
| SLC | 032 | 5 | 6 |
| SLC | 046 | 5 | 6 |
| SLC | 050 | 5 | 6 |
| SLC | 597 | 2 | 2 |
| SLC | 599 | 2 | 3 |
| SLC | 783 | 4 | 4 |
| SLC | 786 | 3 | 4 |
| SLC | 791 | 3 | 3 |
| SLC | 812 | 2 | 2 |
| SLC | 813 | 2 | 2 |
| SLC | 824 | 2 | 2 |
| SLC | 833 | 1 | 1 |
| SLC | 838 | 2 | 3 |
| SLC | 840 | 1 | 1 |
| SLC | 845 | 1 | 1 |
| SLC | 847 | 1 | 1 |

… (70 more rows in the original file)
