# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Branch\_added\_stock\_OH-IN.xlsx

[Open the file](inputs/Branch_added_stock_OH-IN.xlsx) · Excel workbook, 6 KB

**Sheet: Added stock**

| Added branch stock if OH/IN goes to scheduled route trucks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Amber Lockhart, Inventory Planning - 08/13/2026 - all dollars at cost |   |   |   |   |   |   |   |   |   |
| Branch no. | Branch | Route | Usage per working day (\$) | Days between deliveries now | Days between deliveries on route | Added cycle stock (\$) | Added safety stock, days | Added safety stock (\$) | Total added stock (\$) |
| 51 | Toledo | 1 | 8300 | 1.7 | 2.5 | 3300 | 0.5 | 4200 | 7500 |
| 53 | Sandusky | 1 | 4700 | 2.5 | 2.5 | 0 | 0.5 | 2400 | 2400 |
| 52 | Bedford Heights | 1 | 12600 | 1.3 | 2.5 | 7600 | 0.5 | 6300 | 13900 |
| 54 | Akron | 1 | 5600 | 2.5 | 2.5 | 0 | 0.5 | 2800 | 2800 |
| 61 | Findlay | 2 | 4300 | 2.5 | 2.5 | 0 | 0.5 | 2200 | 2200 |
| 62 | Lima | 2 | 4400 | 2.5 | 2.5 | 0 | 0.5 | 2200 | 2200 |
| 63 | Dayton | 2 | 7700 | 1.7 | 2.5 | 3100 | 0.5 | 3800 | 6900 |
| 64 | Columbus | 2 | 8200 | 1.7 | 2.5 | 3300 | 0.5 | 4100 | 7400 |
| 71 | South Bend | 3 | 5200 | 2.5 | 5 | 6500 | 1.5 | 7800 | 14300 |
| 72 | Kokomo | 3 | 2200 | 5 | 5 | 0 | 1 | 2200 | 2200 |
| 73 | Indianapolis | 3 | 8500 | 1.7 | 5 | 14000 | 1.5 | 12800 | 26800 |
| 74 | Fort Wayne | 3 | 4800 | 2.5 | 5 | 6000 | 1.5 | 7200 | 13200 |
|   | Total |   |   |   |   | 43800 |   | 58000 | 101800 |
| Cycle stock = daily usage x change in days between deliveries / 2. Rounded to \$100. |   |   |   |   |   |   |   |   |   |
| Safety days added so branches keep their current fill rate without leaning on HOT orders. If we don't add it I would expect HOTs to go up. |   |   |   |   |   |   |   |   |   |
| Bedford Heights usage includes the old Elyria business. |   |   |   |   |   |   |   |   |   |
| This is a one-time build in the first month or so, then it stays at that level. |   |   |   |   |   |   |   |   |   |

## Dock\_hours\_LTL\_vs\_route\_trucks.eml

[Open the file](inputs/Dock_hours_LTL_vs_route_trucks.eml) · email, 1 KB

```
From: Willie Choi <wchoi@kearsleysupply.com>
To: Jordan Nunez <jnunez@kearsleysupply.com>
Cc: Terrence Gibson <tgibson@kearsleysupply.com>
Date: Fri, 14 Aug 2026 15:42:00 -0400
Subject: Dock hours for the OH/IN route trucks

Jordan,

Terrence asked me for dock time, LTL versus the route trucks. I had two of the leads clock it last week.

LTL: 25 minutes per shipment. That covers staging, wrap, labels, the BOL and loading it on the Maumee trailer. HOT or standard, big or small, it comes out about the same.

Route truck: 3.5 hours per truck. Staging in reverse stop order, loading, straps and load bars, and the four stop manifests. It does not change much with how full the truck is.

Picking is the same either way, so I left it out. These are hours we would really add or drop, since shipping is on overtime most weeks and I have temps I can flex. Use the regular loaded DC rate.

Anything that still goes LTL still takes the 25 minutes.

Willie Choi
DC Operations Manager, Flint
Kearsley Supply Company
```

## FY2027\_planning\_rates.xlsx

[Open the file](inputs/FY2027_planning_rates.xlsx) · Excel workbook, 6 KB

**Sheet: FY27 rates**

| Kearsley Supply Company - FY2027 planning rates |   |   |   |
|---|---|---|---|
| Finance, issued 07/31/2026. Use for any project or change that comes to the CFO for approval. |   |   |   |
| Item | Rate | Unit | Note |
| On-highway diesel, plan | 3.8 | \$ / gal | Use for all carrier fuel surcharges, forward-looking |
| On-highway diesel, high case | 4.5 | \$ / gal | For sensitivity |
| Inventory carrying cost | 0.16 | per year | On average inventory at cost. Covers cost of money, insurance, taxes, shrink and obsolescence |
| DC hourly labor, loaded | 33.5 | \$ / hour | Flint DC, shipping and receiving |
| Branch warehouse labor, loaded | 29.25 | \$ / hour | Straight time |
| Branch warehouse labor, early or late hours | 36.75 | \$ / hour | Time outside posted branch hours |
| Delivery driver labor, loaded | 38.1 | \$ / hour | Company fleet |
| Project expense limit | 50000 | \$ | One-time project costs under this total are expensed in the year spent. At or over, see Finance for capital treatment |
| Payback guideline | 18 | months | Cost-saving projects: one-time cost / ongoing annual saving. Inventory build is shown separately as cash, not in payback |
| Weeks per year | 52 | weeks |   |

## LTL\_history\_OH-IN\_branches\_Aug25-Jul26.xlsx

[Open the file](inputs/LTL_history_OH-IN_branches_Aug25-Jul26.xlsx) · Excel workbook, 160 KB

**Sheet: LTL\_DETAIL**

| PRO | BOL | SHIP\_DATE | BR | CITY | ST | ZIP | SVC | SPOTS | WEIGHT\_LB | CLASS | GROSS\_CHG | DISC | NET\_LINEHAUL | FSC\_PCT | FSC\_CHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418206717 | K733110 | 2025-08-04 | 51 | Toledo | OH | 43612 | STD | 4 | 3348 | 77.5 | 1247.46 | 0.72 | 349.29 | 0.27 | 94.31 |
| 418206720 | K733115 | 2025-08-04 | 57 | Elyria | OH | 44035 | STD | 3 | 2868 | 85 | 1376.64 | 0.72 | 385.46 | 0.27 | 104.07 |
| 418206744 | K733117 | 2025-08-04 | 52 | Bedford Heights | OH | 44146 | STD | 3 | 3079 | 92.5 | 1599.23 | 0.72 | 447.78 | 0.27 | 120.9 |
| 418206782 | K733119 | 2025-08-04 | 63 | Dayton | OH | 45414 | STD | 3 | 2737 | 77.5 | 1271.61 | 0.72 | 356.05 | 0.27 | 96.13 |
| 418206793 | K733120 | 2025-08-04 | 71 | South Bend | IN | 46619 | STD | 3 | 2430 | 100 | 1263.11 | 0.72 | 353.67 | 0.27 | 95.49 |
| 418206845 | K733123 | 2025-08-04 | 73 | Indianapolis | IN | 46203 | STD | 2 | 1595 | 92.5 | 1003.6 | 0.72 | 281.01 | 0.27 | 75.87 |
| 418206850 | K733128 | 2025-08-04 | 74 | Fort Wayne | IN | 46808 | STD | 2 | 1505 | 70 | 659.58 | 0.72 | 184.68 | 0.27 | 49.86 |
| 418206929 | K733129 | 2025-08-05 | 53 | Sandusky | OH | 44870 | STD | 1 | 889 | 100 | 607.26 | 0.72 | 170.03 | 0.27 | 45.91 |
| 418207006 | K733131 | 2025-08-05 | 54 | Akron | OH | 44312 | STD | 5 | 4863 | 77.5 | 2259.35 | 0.72 | 632.62 | 0.27 | 170.81 |
| 418207066 | K733136 | 2025-08-05 | 62 | Lima | OH | 45804 | STD | 2 | 1831 | 85 | 912.57 | 0.72 | 255.52 | 0.27 | 68.99 |
| 418207130 | K733141 | 2025-08-05 | 72 | Kokomo | IN | 46902 | STD | 2 | 1795 | 100 | 1169.95 | 0.72 | 327.59 | 0.27 | 88.45 |
| 418207211 | K733147 | 2025-08-06 | 51 | Toledo | OH | 43612 | STD | 4 | 3787 | 92.5 | 1625.76 | 0.72 | 455.21 | 0.27 | 122.91 |
| 418207249 | K733153 | 2025-08-06 | 57 | Elyria | OH | 44035 | HOT | 1 | 775 | 85 | 520 | 0.72 | 145.6 | 0.27 | 39.31 |
| 418207338 | K733155 | 2025-08-06 | 52 | Bedford Heights | OH | 44146 | STD | 3 | 2821 | 85 | 1382.29 | 0.72 | 387.04 | 0.27 | 104.5 |
| 418207430 | K733159 | 2025-08-06 | 63 | Dayton | OH | 45414 | STD | 3 | 2587 | 85 | 1306.43 | 0.72 | 365.8 | 0.27 | 98.77 |
| 418207434 | K733160 | 2025-08-06 | 72 | Kokomo | IN | 46902 | STD | 3 | 2493 | 70 | 1104.15 | 0.72 | 309.16 | 0.27 | 83.47 |
| 418207442 | K733165 | 2025-08-06 | 72 | Kokomo | IN | 46902 | HOT | 1 | 782 | 85 | 523.55 | 0.72 | 146.59 | 0.27 | 39.58 |
| 418207525 | K733170 | 2025-08-07 | 57 | Elyria | OH | 44035 | STD | 4 | 3307 | 70 | 1365.13 | 0.72 | 382.24 | 0.27 | 103.2 |
| 418207611 | K733176 | 2025-08-07 | 52 | Bedford Heights | OH | 44146 | STD | 4 | 3107 | 77.5 | 1400.64 | 0.72 | 392.18 | 0.27 | 105.89 |
| 418207635 | K733178 | 2025-08-07 | 61 | Findlay | OH | 45840 | STD | 2 | 1622 | 92.5 | 808.77 | 0.72 | 226.46 | 0.27 | 61.14 |
| 418207692 | K733183 | 2025-08-07 | 64 | Columbus | OH | 43207 | STD | 3 | 3190 | 85 | 1595 | 0.72 | 446.6 | 0.27 | 120.58 |
| 418207744 | K733187 | 2025-08-07 | 71 | South Bend | IN | 46619 | STD | 3 | 2831 | 77.5 | 1198.08 | 0.72 | 335.46 | 0.27 | 90.57 |
| 418207782 | K733188 | 2025-08-07 | 74 | Fort Wayne | IN | 46808 | STD | 4 | 3698 | 100 | 1901.33 | 0.72 | 532.37 | 0.27 | 143.74 |
| 418207787 | K733190 | 2025-08-08 | 51 | Toledo | OH | 43612 | STD | 3 | 2511 | 77.5 | 935.6 | 0.72 | 261.97 | 0.27 | 70.73 |
| 418207880 | K733192 | 2025-08-08 | 53 | Sandusky | OH | 44870 | STD | 2 | 1726 | 70 | 773.05 | 0.72 | 216.45 | 0.27 | 58.44 |
| 418207917 | K733197 | 2025-08-08 | 54 | Akron | OH | 44312 | STD | 4 | 3366 | 125 | 2277.77 | 0.72 | 637.78 | 0.27 | 172.2 |
| 418207969 | K733203 | 2025-08-08 | 62 | Lima | OH | 45804 | STD | 1 | 679 | 92.5 | 520 | 0.72 | 145.6 | 0.27 | 39.31 |
| 418207996 | K733208 | 2025-08-08 | 63 | Dayton | OH | 45414 | STD | 3 | 2776 | 85 | 1401.88 | 0.72 | 392.53 | 0.27 | 105.98 |
| 418208040 | K733213 | 2025-08-08 | 64 | Columbus | OH | 43207 | STD | 3 | 2715 | 85 | 1357.5 | 0.72 | 380.1 | 0.27 | 102.63 |
| 418208125 | K733219 | 2025-08-08 | 73 | Indianapolis | IN | 46203 | STD | 3 | 2437 | 100 | 1459.52 | 0.72 | 408.67 | 0.27 | 110.34 |
| 418208156 | K733223 | 2025-08-11 | 51 | Toledo | OH | 43612 | STD | 5 | 4798 | 70 | 1671.14 | 0.72 | 467.92 | 0.27 | 126.34 |
| 418208169 | K733227 | 2025-08-11 | 57 | Elyria | OH | 44035 | STD | 3 | 2784 | 85 | 1336.32 | 0.72 | 374.17 | 0.27 | 101.03 |
| 418208186 | K733230 | 2025-08-11 | 52 | Bedford Heights | OH | 44146 | STD | 6 | 5342 | 92.5 | 2330.69 | 0.72 | 652.59 | 0.27 | 176.2 |
| 418208196 | K733232 | 2025-08-11 | 61 | Findlay | OH | 45840 | STD | 2 | 2081 | 85 | 874.02 | 0.72 | 244.73 | 0.27 | 66.08 |
| 418208246 | K733236 | 2025-08-11 | 63 | Dayton | OH | 45414 | STD | 4 | 3620 | 100 | 2065.75 | 0.72 | 578.41 | 0.27 | 156.17 |
| 418208264 | K733241 | 2025-08-11 | 71 | South Bend | IN | 46619 | STD | 2 | 2073 | 92.5 | 1010.79 | 0.72 | 283.02 | 0.27 | 76.42 |
| 418208356 | K733243 | 2025-08-11 | 73 | Indianapolis | IN | 46203 | STD | 5 | 4256 | 77.5 | 2075.23 | 0.72 | 581.06 | 0.27 | 156.89 |
| 418208376 | K733249 | 2025-08-12 | 53 | Sandusky | OH | 44870 | STD | 2 | 1678 | 85 | 873.9 | 0.72 | 244.69 | 0.27 | 66.07 |
| 418208472 | K733252 | 2025-08-12 | 62 | Lima | OH | 45804 | STD | 2 | 2092 | 85 | 930.94 | 0.72 | 260.66 | 0.27 | 70.38 |
| 418208480 | K733255 | 2025-08-12 | 64 | Columbus | OH | 43207 | STD | 5 | 4739 | 85 | 2369.5 | 0.72 | 663.46 | 0.27 | 179.13 |
| 418208510 | K733256 | 2025-08-12 | 72 | Kokomo | IN | 46902 | STD | 2 | 1900 | 92.5 | 1161.68 | 0.72 | 325.27 | 0.27 | 87.82 |
| 418208600 | K733260 | 2025-08-12 | 74 | Fort Wayne | IN | 46808 | STD | 2 | 1602 | 70 | 702.09 | 0.72 | 196.59 | 0.27 | 53.08 |
| 418208629 | K733266 | 2025-08-13 | 51 | Toledo | OH | 43612 | STD | 3 | 2639 | 85 | 1068.8 | 0.72 | 299.26 | 0.27 | 80.8 |
| 418208686 | K733270 | 2025-08-13 | 52 | Bedford Heights | OH | 44146 | STD | 3 | 2313 | 70 | 974.7 | 0.72 | 272.92 | 0.27 | 73.69 |
| 418208747 | K733273 | 2025-08-13 | 63 | Dayton | OH | 45414 | STD | 3 | 2317 | 85 | 1170.09 | 0.72 | 327.63 | 0.27 | 88.46 |
| 418208758 | K733278 | 2025-08-13 | 73 | Indianapolis | IN | 46203 | STD | 3 | 3014 | 125 | 2140.54 | 0.72 | 599.35 | 0.27 | 161.82 |
| 418208810 | K733282 | 2025-08-14 | 57 | Elyria | OH | 44035 | STD | 2 | 1641 | 77.5 | 811.63 | 0.72 | 227.26 | 0.27 | 61.36 |
| 418208853 | K733286 | 2025-08-14 | 52 | Bedford Heights | OH | 44146 | STD | 2 | 1378 | 92.5 | 801.62 | 0.72 | 224.45 | 0.27 | 60.6 |
| 418208924 | K733289 | 2025-08-14 | 61 | Findlay | OH | 45840 | STD | 2 | 1369 | 85 | 643.98 | 0.72 | 180.31 | 0.27 | 48.68 |
| 418208987 | K733293 | 2025-08-14 | 64 | Columbus | OH | 43207 | STD | 5 | 4243 | 100 | 2397.29 | 0.72 | 671.24 | 0.27 | 181.23 |
| 418209040 | K733294 | 2025-08-14 | 71 | South Bend | IN | 46619 | STD | 3 | 2645 | 92.5 | 1289.7 | 0.72 | 361.12 | 0.27 | 97.5 |
| 418209066 | K733300 | 2025-08-14 | 72 | Kokomo | IN | 46902 | HOT | 1 | 729 | 100 | 551.51 | 0.72 | 154.42 | 0.27 | 41.69 |
| 418209105 | K733302 | 2025-08-14 | 73 | Indianapolis | IN | 46203 | STD | 2 | 1994 | 70 | 1017.93 | 0.72 | 285.02 | 0.27 | 76.96 |
| 418209195 | K733306 | 2025-08-14 | 74 | Fort Wayne | IN | 46808 | STD | 2 | 1786 | 77.5 | 837.33 | 0.72 | 234.45 | 0.27 | 63.3 |
| 418209210 | K733307 | 2025-08-15 | 51 | Toledo | OH | 43612 | STD | 3 | 3016 | 92.5 | 1294.77 | 0.72 | 362.54 | 0.27 | 97.89 |
| 418209302 | K733311 | 2025-08-15 | 53 | Sandusky | OH | 44870 | STD | 4 | 3233 | 77.5 | 1383.08 | 0.72 | 387.26 | 0.27 | 104.56 |
| 418209379 | K733312 | 2025-08-15 | 54 | Akron | OH | 44312 | STD | 3 | 2670 | 70 | 1159.58 | 0.72 | 324.68 | 0.27 | 87.66 |
| 418209433 | K733316 | 2025-08-15 | 62 | Lima | OH | 45804 | STD | 3 | 2874 | 92.5 | 1355.67 | 0.72 | 379.59 | 0.27 | 102.49 |
| 418209487 | K733318 | 2025-08-15 | 63 | Dayton | OH | 45414 | STD | 1 | 1072 | 92.5 | 642.7 | 0.72 | 179.96 | 0.27 | 48.59 |

… (1,488 more rows and more columns in the original file)

**Sheet: NOTES**

| Export | TMS freight detail, outbound LTL, origin Flint DC (48507) to Ohio and Indiana branches |
|---|---|
| Carrier | Maumee Central Freight Lines (MCFL), acct 41-08837, prepaid |
| Ship dates | 08/03/2025 - 08/01/2026 (52 weeks) |
| Run by / date | T. Gibson 08/11/2026 |
| SHIP\_DATE | Day the order was released and picked up by MCFL (same day) |
| BR | Kearsley branch number |
| SVC | STD = standard replenishment. HOT = branch asked for it guaranteed, next day. ADJ = MCFL billing correction to an earlier PRO (same PRO with -A); dollars only, no freight moved |
| SPOTS | Trailer floor positions. One skid = 1 spot; 10-ft pipe bundle = 2. Our freight does not double-stack |
| CLASS | Billed freight class |
| GROSS\_CHG / DISC / NET\_LINEHAUL | Tariff charge, contract discount, and charge after discount |
| FSC\_PCT / FSC\_CHG | Fuel surcharge, percent of net linehaul, and amount |
| ACC\_CHG / ACC\_CODE | Accessorials: LG liftgate delivery \$78; GTD guaranteed next day \$95; RWGH reweigh \$25 |
| TOTAL\_BILLED | Net linehaul + fuel + accessorials |
| Br 57 Elyria | Closed 02/27/2026. Customers and stock orders moved to br 52 Bedford Heights |

## Maumee\_Central\_2026-27\_renewal\_letter.pdf

[Open the file](inputs/Maumee_Central_2026-27_renewal_letter.pdf) · PDF, 4 KB

```
Maumee Central Freight Lines
1180 Tollgate Rd., Maumee, OH 43537   |   419-555-0176
Page 1
August 14, 2026
Keisha Sandoval, Director of Logistics
Kearsley Supply Company
4410 Dort Industrial Dr., Flint, MI 48507
Account 41-08837: contract year October 5, 2026 to October 3, 2027
Keisha, thank you for the call on Tuesday. Here are the renewal terms, and the answer to your question about the
Ohio and Indiana branch freight.
1. Base rates
Our class rates go up 5.2 percent on October 5, 2026. This applies to every lane on the account. Your last increase
was July 7, 2025, so everything we billed you in the past 12 months was on one set of rates.
2. Discount
Your discount off class rates follows the net linehaul (after discount, before fuel and accessorials) you expect to ship
with us in the contract year. It applies to all shipments on the account, including minimum charges.
Tier
Expected net linehaul, contract year
Discount
1 (current)
$750,000 and over
72.0%
2
$350,000 to $749,999
70.0%
3
Under $350,000
67.5%
If the branch freight stays with us you stay in Tier 1. If you move it to truckload on October 5, we would set the tier on
what is left, and that discount would apply from the same day. We set one tier for the whole account.
3. Last 12 months on the account
Net linehaul billed, August 2025 through July 2026, all at 72.0 percent off:
Net linehaul, $
Aug-Oct 25
Nov-Jan 26
Feb-Apr 26
May-Jul 26
12 months
OH/IN branch replenishment
148,904.56
126,876.00
137,706.98
152,521.93
566,009.47
Michigan customer direct
83,114.62
71,206.35
74,890.18
86,241.07
315,452.22
Vendor inbound (collect)
24,873.40
21,965.12
23,518.77
26,102.94
96,460.23
Account total
256,892.58
220,047.47
236,115.93
264,865.94
977,921.92
4. Fuel surcharge
No change to the table. Percent of net linehaul, U.S. average on-highway diesel:
Diesel, $/gal
FSC
Diesel, $/gal
FSC
Diesel, $/gal
FSC
3.40 - 3.499
25.5%
3.90 - 3.999
28.0%
4.40 - 4.499
30.5%
3.50 - 3.599
26.0%
4.00 - 4.099
28.5%
4.50 - 4.599
31.0%
3.60 - 3.699
26.5%
4.10 - 4.199
29.0%
4.60 - 4.699
31.5%
3.70 - 3.799
27.0%
4.20 - 4.299
29.5%
4.70 - 4.799
32.0%
3.80 - 3.899
27.5%
4.30 - 4.399
30.0%
4.80 - 4.899
32.5%
5. Accessorials
No change. Liftgate delivery $78.00, guaranteed next day $95.00, reweigh and inspection $25.00.
I will need your decision on volume by September 18 so the new pricing can be loaded.
Jeanette Coleman
National Account Manager, Maumee Central Freight Lines
jcoleman@maumeecentral.com
```

## OH-IN\_route\_truck\_proposal.docx

[Open the file](inputs/OH-IN_route_truck_proposal.docx) · Word document, 38 KB

#### Ohio / Indiana branches: move from LTL to route trucks

Terrence Gibson, Transportation Supervisor  
August 12, 2026

Today every stock order for the Ohio and Indiana branches goes out LTL on Maumee Central the day it is released. I want to put that freight on three scheduled multi-stop truckload routes run by Shiawassee Valley Transport out of the Flint DC. Start date would be Monday, October 5, 2026.

##### Routes

| **Route**         | **Stops, in order**                          | **Leaves Flint**     | **Back in Flint** | **Runs** |
|-------------------|----------------------------------------------|----------------------|-------------------|----------|
| 1 Lake Erie       | Toledo, Sandusky, Bedford Heights, Akron     | Tue and Fri, 3:30 am | Same day          | 2 a week |
| 2 I-75 / Columbus | Findlay, Lima, Dayton, Columbus              | Mon and Thu, 3:30 am | Next day          | 2 a week |
| 3 Indiana         | South Bend, Kokomo, Indianapolis, Fort Wayne | Wed, 5:00 am         | Next day          | 1 a week |

When a run falls on a holiday it slides to the next working day, so figure the full 52 weeks: 104, 104 and 52 runs.

##### What rides and what doesn't

- All standard (STD) orders ride the truck. Each truck takes everything released since the last one was closed out. Cutoff is end of day the working day before it leaves, so the Tuesday truck carries Friday and Monday releases, and the Friday truck carries Tuesday through Thursday.

- HOT orders stay LTL, guaranteed, the same as now. I am assuming the number of HOTs holds where it is.

- A 53-ft trailer gives us 26 floor spots. Anything over 26 on a run goes LTL standard the way it does today. I would rather do that than pay for a second truck.

##### Branch notes

- Elyria (57) closed February 27 and its business went to Bedford Heights (52), so there is no Elyria stop. Count the Elyria history with Bedford Heights.

- Sandusky, Lima and Kokomo have no dock. Every route has one of them, so every run needs a liftgate trailer.

- Toledo and Findlay will get their truck before the branch opens. One person has to come in one hour early for each delivery. The other branches receive in normal hours.

##### One-time costs

| **Item**                                          | **Source**           | **Cost** |
|---------------------------------------------------|----------------------|----------|
| Electric pallet jacks, 3 (Sandusky, Lima, Kokomo) | Quote, 7/30          | \$15,450 |
| Route and stop-sequence setup in the WMS/TMS      | Vendor SOW, 8/6      | \$14,500 |
| Dock bumpers, plate repair and lighting, Findlay  | Contractor bid, 7/22 | \$7,400  |
| Load bars, straps, freight blankets, Flint DC     | Catalog              | \$4,860  |
| Total                                             |                      | \$42,210 |

##### Rough savings

We paid Maumee Central \$751,907 on these lanes in the last 52 weeks. At Shiawassee's mileage rate and stop charges the trucks come to about \$445,000 a year. That is roughly \$307,000 a year. This is before truck fuel and the smaller charges, and I have not done anything with the HOTs or the overflow.

We also paid out \$9,640 in freight claims on these lanes last year that the carrier would not cover. I think that comes down with freight handled once instead of three or four times, but I have nothing to back up a number.

## Shiawassee\_Valley\_quote\_SV-26-0493.pdf

[Open the file](inputs/Shiawassee_Valley_quote_SV-26-0493.pdf) · PDF, 5 KB

```
Shiawassee Valley Transport
2240 W. M-21, Owosso, MI 48867   |   989-555-0142   |   MC and DOT authority on file
Page 1
Quote SV-26-0493
August 10, 2026 (good through September 30, 2026)
Kearsley Supply Company
Attn: Terrence Gibson, Transportation
4410 Dort Industrial Dr., Flint, MI 48507
Terrence, here is pricing for the three scheduled routes we went over. Rates are for contract truckload with a 53-ft dry
van and one driver, out of your Flint DC and back to it.
Routes and miles
Route
Legs (practical miles)
Round trip
Runs/yr
Layover Tolls/run
1
Flint - Toledo 107 - Sandusky 57 - Bedford Hts 68 - Akron 28 - Flint 240
500
104
No
$58.00
2
Flint - Findlay 153 - Lima 34 - Dayton 76 - Columbus 71 - Flint 249
583
104
Yes
none
3
Flint - South Bend 203 - Kokomo 86 - Indianapolis 54 - Ft Wayne 126 - Flint 187
656
52
Yes
none
Charges
Charge
Rate
How it applies
Linehaul
$2.58 per mile
All round-trip miles, loaded and empty
Stop-off
$85.00 per stop
First delivery is included; each one after it is charged
Liftgate trailer
$65.00 per run
When requested (all three routes as discussed)
Driver layover
$290.00 per run
Routes marked Yes above; too long for one driver in a day under HOS
Tolls
At cost
Amounts above are the current 5-axle charges
Fuel surcharge
Per mile, table below
All round-trip miles
Detention
$80.00 per hour
After 45 minutes free at each stop, billed by the quarter hour
Fuel surcharge
Based on the weekly U.S. average on-highway diesel price.
Diesel, $/gal
$/mile
Diesel, $/gal
$/mile
Diesel, $/gal
$/mile
3.50 - 3.559
0.38
3.92 - 3.979
0.45
4.34 - 4.399
0.52
3.56 - 3.619
0.39
3.98 - 4.039
0.46
4.40 - 4.459
0.53
3.62 - 3.679
0.40
4.04 - 4.099
0.47
4.46 - 4.519
0.54
3.68 - 3.739
0.41
4.10 - 4.159
0.48
4.52 - 4.579
0.55
3.74 - 3.799
0.42
4.16 - 4.219
0.49
4.58 - 4.639
0.56
3.80 - 3.859
0.43
4.22 - 4.279
0.50
4.64 - 4.699
0.57
3.86 - 3.919
0.44
4.28 - 4.339
0.51
4.70 - 4.759
0.58
Terms
1. Twelve months from start date. Linehaul, stop-off, liftgate and layover rates are firm for the term. Either side may
end the agreement with 60 days' written notice.
2. The runs are a fixed schedule. Each scheduled run is billed whatever the load. Driver and equipment are held for
you.
3. Maximum load 43,000 lb with a liftgate trailer. Branch staff unload. Driver moves freight to the tail or liftgate.
4. Cargo liability $100,000 per load. Net 30 days.
Thank you for the chance to quote. We can be ready for October 5.
Betty Bergstrom
Pricing Manager, Shiawassee Valley Transport
bbergstrom@shiawasseevalleytransport.com
```
