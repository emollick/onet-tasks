# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IWS-0417\_Exhibit\_B\_delivery\_points.pdf

[Open the file](inputs/IWS-0417_Exhibit_B_delivery_points.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
IWS-0417 Exhibit B Rev. 4
Page 1
INTERCONNECTION AND WHOLESALE SERVICE AGREEMENT NO.
IWS-0417
EXHIBIT B, REVISION 4
Delivery Points, Ownership and Metering
Between Bay Counties Power Company ("Company") and Bullfrog Landing Improvement District
("District"). Effective October 1, 2022. Supersedes Revision 3 dated May 14, 2014.
B.1 Delivery points
Delivery Point 1 (DP1)
Delivery Point 2 (DP2)
Location
Symmes Road Substation
Big Bend South Substation
Company source
69 kV circuit 6614, structure 112
69 kV circuit 6608
Point of ownership change
69 kV line-side terminals of District
disconnect 89-T1
13.2 kV load-side terminals of breaker 52-2
Substation transformer
T-1, 69 to 13.2Y/7.62 kV, 15/20 MVA.
District owned
T-2, 69 to 13.2Y/7.62 kV, 12/16 MVA.
Company owned
Meter location
69 kV, at 89-T1
13.2 kV, at 52-2
District feeders served
11, 12
21, 22
Metering CT / PT
200:5 / 600:1
800:5 / 60:1
Accuracy class
0.2
0.2
B.2 Billing registers
(a) The billing voltage under the Agreement is 69 kV at both delivery points.
(b) The DP1 registers record energy as metered.
(c) The DP2 meter is programmed for transformer loss compensation. Each interval value stored in the DP2
billing registers is the metered 13.2 kV energy plus the calculated losses of T-2:
L = 12.6 + 57.0 x (P / 10,000)2 kW
where P is the metered 13.2 kV interval demand in kW, positive toward the District. If the compensated value
is negative it is stored in the received register.
(d) Both meters are bidirectional. Interval length is 60 minutes. Meter clocks are held to Eastern Standard
Time through the year.

--- page 2 of 2 ---
IWS-0417 Exhibit B Rev. 4
Page 2
B.3 Transformer test data
From certified test reports on file with both parties.
Unit
Serial
Base rating
No-load loss at rated
voltage
Load loss at base rating, 85
C
Impedance
T-1
G-77121-A
15,000 kVA
14.2 kW
68.0 kW
8.1 %
T-2
G-80466-B
12,000 kVA
12.6 kW
82.1 kW
7.9 %
B.4 Data access
The Company will furnish hourly register data for both delivery points within ten business days of a written
request. District contact for metering matters is the meter shop. Company contact is M. Kaplan, Wholesale
Accounts.
B.5 Meter tests
Each delivery point meter is tested annually. Results of the most recent tests: DP1, March 11, 2026, 100.02
percent full load, 100.01 percent light load. DP2, March 12, 2026, 99.99 percent full load, 100.03 percent light
load.
B.6 Generation within the District
Customer generation connected to the District system remains the responsibility of the District. Energy
delivered to the Company at DP2 is credited at the hourly rate in Exhibit D.
For the Company: /s/ M. Kaplan
For the District: /s/ V. Patterson
September 19, 2022
September 21, 2022
```

## bcp\_delivery\_point\_intervals.csv

[Open the file](inputs/bcp_delivery_point_intervals.csv) · CSV table, 475 KB

| BAY COUNTIES POWER COMPANY - WHOLESALE METER DATA SERVICES |   |   |   |   |   |
|---|---|---|---|---|---|
| Customer: Bullfrog Landing Improvement District   Agreement: IWS-0417   Requested by: M. Kaplan   Run: 2026-08-05 |   |   |   |   |   |
| Clock: EST all year (no daylight adjustment). Registers are billing registers per Exhibit B. |   |   |   |   |   |
| INTERVAL\_END\_EST | DP1\_KWH\_DEL | DP1\_KVARH | DP2\_KWH\_DEL | DP2\_KWH\_REC | DP2\_KVARH |
| 2025-06-01 01:00 | 3316.8 | 951.0 | 1703.0 | 0.0 | 464.8 |
| 2025-06-01 02:00 | 3153.1 | 896.6 | 1630.0 | 0.0 | 442.7 |
| 2025-06-01 03:00 | 3044.6 | 845.9 | 1544.4 | 0.0 | 412.0 |
| 2025-06-01 04:00 | 3061.3 | 887.7 | 1523.6 | 0.0 | 405.2 |
| 2025-06-01 05:00 | 3125.7 | 902.2 | 1554.2 | 0.0 | 415.9 |
| 2025-06-01 06:00 | 3374.1 | 987.9 | 1714.5 | 0.0 | 470.6 |
| 2025-06-01 07:00 | 3530.9 | 1021.8 | 1638.1 | 0.0 | 459.4 |
| 2025-06-01 08:00 | 3609.5 | 1034.1 | 1465.5 | 0.0 | 393.2 |
| 2025-06-01 09:00 | 3790.8 | 1061.7 | 1274.2 | 0.0 | 349.2 |
| 2025-06-01 10:00 | 3829.5 | 1175.1 | 1449.5 | 0.0 | 394.7 |
| 2025-06-01 11:00 | 4083.5 | 1218.3 | 1183.4 | 0.0 | 329.3 |
| 2025-06-01 12:00 | 4347.0 | 1384.0 | 1374.1 | 0.0 | 383.1 |
| 2025-06-01 13:00 | 4382.4 | 1299.6 | 1276.7 | 0.0 | 351.7 |
| 2025-06-01 14:00 | 4480.0 | 1363.4 | 1514.2 | 0.0 | 389.8 |
| 2025-06-01 15:00 | 4686.5 | 1350.5 | 1747.1 | 0.0 | 459.1 |
| 2025-06-01 16:00 | 4679.6 | 1382.6 | 2031.9 | 0.0 | 539.9 |
| 2025-06-01 17:00 | 4724.4 | 1325.5 | 2225.7 | 0.0 | 590.9 |
| 2025-06-01 18:00 | 4856.4 | 1441.1 | 2608.8 | 0.0 | 714.4 |
| 2025-06-01 19:00 | 4772.3 | 1364.7 | 2882.7 | 0.0 | 795.5 |
| 2025-06-01 20:00 | 4590.2 | 1311.3 | 2993.4 | 0.0 | 811.5 |
| 2025-06-01 21:00 | 4227.3 | 1167.1 | 2607.7 | 0.0 | 668.6 |
| 2025-06-01 22:00 | 3941.3 | 1123.7 | 2360.3 | 0.0 | 629.6 |
| 2025-06-01 23:00 | 3633.7 | 1040.9 | 2083.9 | 0.0 | 554.8 |
| 2025-06-02 00:00 | 3397.4 | 994.1 | 1836.6 | 0.0 | 503.2 |
| 2025-06-02 01:00 | 3201.1 | 945.0 | 1639.8 | 0.0 | 440.2 |
| 2025-06-02 02:00 | 3171.0 | 903.0 | 1531.4 | 0.0 | 385.4 |
| 2025-06-02 03:00 | 3025.0 | 890.7 | 1405.4 | 0.0 | 373.2 |
| 2025-06-02 04:00 | 3024.2 | 873.8 | 1377.5 | 0.0 | 358.3 |
| 2025-06-02 05:00 | 3593.2 | 1023.5 | 1447.2 | 0.0 | 386.0 |
| 2025-06-02 06:00 | 4430.6 | 1247.9 | 1673.3 | 0.0 | 450.8 |
| 2025-06-02 07:00 | 4956.9 | 1431.1 | 1668.6 | 0.0 | 433.3 |
| 2025-06-02 08:00 | 5115.3 | 1510.4 | 1354.8 | 0.0 | 362.7 |
| 2025-06-02 09:00 | 5430.0 | 1679.4 | 1333.7 | 0.0 | 350.3 |
| 2025-06-02 10:00 | 5535.3 | 1610.6 | 1318.1 | 0.0 | 348.6 |
| 2025-06-02 11:00 | 5711.4 | 1725.9 | 1038.2 | 0.0 | 294.0 |
| 2025-06-02 12:00 | 6072.8 | 1792.4 | 1042.4 | 0.0 | 274.9 |
| 2025-06-02 13:00 | 6041.5 | 1787.3 | 1104.1 | 0.0 | 302.8 |
| 2025-06-02 14:00 | 6223.6 | 1825.8 | 1288.8 | 0.0 | 342.9 |
| 2025-06-02 15:00 | 6292.3 | 1842.0 | 1706.7 | 0.0 | 452.9 |
| 2025-06-02 16:00 | 5842.1 | 1722.3 | 1591.2 | 0.0 | 431.9 |
| 2025-06-02 17:00 | 5590.8 | 1650.3 | 1947.6 | 0.0 | 552.0 |
| 2025-06-02 18:00 | 5370.1 | 1473.3 | 2474.8 | 0.0 | 645.2 |
| 2025-06-02 19:00 | 5269.3 | 1557.1 | 2766.5 | 0.0 | 691.8 |
| 2025-06-02 20:00 | 4939.0 | 1408.1 | 2753.8 | 0.0 | 749.3 |
| 2025-06-02 21:00 | 4638.8 | 1273.4 | 2551.3 | 0.0 | 710.4 |
| 2025-06-02 22:00 | 4256.7 | 1204.3 | 2258.3 | 0.0 | 603.8 |
| 2025-06-02 23:00 | 3645.3 | 1012.0 | 1947.8 | 0.0 | 513.1 |
| 2025-06-03 00:00 | 3297.1 | 976.9 | 1775.6 | 0.0 | 481.2 |
| 2025-06-03 01:00 | 3162.6 | 923.5 | 1650.2 | 0.0 | 467.3 |
| 2025-06-03 02:00 | 3165.9 | 912.2 | 1583.8 | 0.0 | 421.5 |
| 2025-06-03 03:00 | 3068.8 | 868.2 | 1511.3 | 0.0 | 400.2 |
| 2025-06-03 04:00 | 3228.6 | 949.1 | 1485.3 | 0.0 | 407.9 |
| 2025-06-03 05:00 | 3659.5 | 1041.7 | 1602.8 | 0.0 | 413.6 |
| 2025-06-03 06:00 | 4577.7 | 1288.2 | 1801.7 | 0.0 | 483.7 |
| 2025-06-03 07:00 | 5239.3 | 1468.9 | 1729.4 | 0.0 | 464.0 |
| 2025-06-03 08:00 | 5394.9 | 1532.2 | 1555.9 | 0.0 | 418.4 |

… (10,168 more rows in the original file)

## bcp\_wholesale\_invoices.xlsx

[Open the file](inputs/bcp_wholesale_invoices.xlsx) · Excel workbook, 6 KB

**Sheet: INVOICES**

| Bay Counties Power Company - wholesale invoices, energy quantities |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Agreement IWS-0417. Keyed from invoices by N. Woods. |   |   |   |   |   |   |   |   |
| Invoice | Month | DP1 kWh | DP1 peak kW | DP2 kWh delivered | DP2 kWh received | DP2 kWh net | DP2 peak kW | Total billed kWh |
| W-88313 | 2025-07 | 3475070 | 6886 | 1570633 | 0 | 1570633 | 3480 | 5045703 |
| W-88430 | 2025-08 | 3464406 | 6906 | 1666331 | 0 | 1666331 | 3592 | 5130737 |
| W-88546 | 2025-09 | 3268172 | 6655 | 1499095 | 0 | 1499095 | 3551 | 4767267 |
| W-88662 | 2025-10 | 2990675 | 6402 | 1247339 | 44 | 1247295 | 3319 | 4237970 |
| W-88755 | 2025-11 | 2808580 | 6002 | 1136388 | 727 | 1135661 | 2998 | 3944241 |
| W-88867 | 2025-12 | 2983183 | 6978 | 1122715 | 1342 | 1121373 | 3376 | 4104556 |
| W-89004 | 2026-01 | 2950265 | 6549 | 1087594 | 3357 | 1084237 | 3219 | 4034502 |
| W-89109 | 2026-02 | 2571610 | 6149 | 891965 | 5869 | 886096 | 3139 | 3457706 |
| W-89219 | 2026-03 | 3029485 | 6742 | 1101598 | 3556 | 1098042 | 3391 | 4127527 |
| W-89332 | 2026-04 | 3011748 | 6343 | 1112302 | 1241 | 1111062 | 3010 | 4122810 |
| W-89454 | 2026-05 | 3258691 | 6630 | 1298015 | 271 | 1297744 | 3157 | 4556435 |
| W-89561 | 2026-06 | 3285697 | 6645 | 1529940 | 0 | 1529940 | 3510 | 4815637 |
|   | Total | 37097582 |   | 15263915 | 16407 | 15247509 |   | 52345091 |

## cis\_account\_master.xlsx

[Open the file](inputs/cis_account_master.xlsx) · Excel workbook, 77 KB

**Sheet: ACCOUNTS**

| Bullfrog Landing Improvement District - CIS account master extract |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Extracted 08/06/2026 N. Woods. Residential names withheld. |   |   |   |   |   |   |   |   |   |   |   |
| Account | Service address | Description | Rate | Status | Read cycle | Service start | Transformer ID | Line section | Meter no. (current) | Billing mult. (current) | Floor area, SF (commercial, where on file) |
| 20402-7 | 291 Bullfrog Creek Rd | Residential | RS | ACTIVE | 1 | 2024-10-12 | T11101 | 11-A | 40360169 | 1 |   |
| 20406-2 | 3278 Bullfrog Creek Rd | Residential | RS | ACTIVE | 1 | 2004-07-09 | T11101 | 11-A | 65718261 | 1 |   |
| 20414-8 | 4368 Symmes Ct | Residential | RS | ACTIVE | 4 | 2010-09-06 | T11101 | 11-A | 62316562 | 1 |   |
| 20421-1 | 5179 Osprey Bend | Residential | RS | ACTIVE | 4 | 2009-07-12 | T11101 | 11-A | 56545240 | 1 |   |
| 20424-7 | 9778 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2010-10-01 | T11101 | 11-A | 60926481 | 1 |   |
| 20432-7 | 1534 Symmes Ct | Residential | RS | ACTIVE | 2 | 2005-05-31 | T11101 | 11-A | 56306056 | 1 |   |
| 20435-4 | 1970 Bullfrog Creek Rd | Residential | RS | ACTIVE | 3 | 2020-02-01 | T11101 | 11-A | 49292324 | 1 |   |
| 20438-7 | 511 Bullfrog Creek Rd | Residential | RS | ACTIVE | 1 | 2025-02-05 | T11104 | 11-A | 53764438 | 1 |   |
| 20444-2 | 4731 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2020-01-16 | T11104 | 11-A | 74876879 | 1 |   |
| 20452-2 | 8848 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2017-01-13 | T11104 | 11-A | 43196134 | 1 |   |
| 20458-0 | 2308 Osprey Bend | Residential | RS | ACTIVE | 1 | 2007-05-17 | T11104 | 11-A | 52704624 | 1 |   |
| 20459-8 | 975 Symmes Ct | Residential | RS | ACTIVE | 1 | 2011-04-11 | T11104 | 11-A | 40692391 | 1 |   |
| 20467-9 | 9402 Symmes Ct | Residential | RS | ACTIVE | 3 | 2023-07-09 | T11104 | 11-A | 43766654 | 1 |   |
| 20471-7 | 8684 Symmes Ct | Residential | RS | ACTIVE | 2 | 2013-10-20 | T11104 | 11-A | 61300407 | 1 |   |
| 20473-3 | 5688 Osprey Bend | Residential | RS | ACTIVE | 1 | 2024-08-26 | T11104 | 11-A | 73403518 | 1 |   |
| 20481-0 | 3335 Symmes Ct | Residential | RS | ACTIVE | 3 | 2015-11-15 | T11105 | 11-A | 34513066 | 1 |   |
| 20487-9 | 7213 Osprey Bend | Residential | RS | ACTIVE | 2 | 2020-10-07 | T11105 | 11-A | 50268842 | 1 |   |
| 20492-2 | 6580 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2019-10-22 | T11105 | 11-A | 53797885 | 1 |   |
| 20493-0 | 7822 Symmes Ct | Residential | RS | ACTIVE | 3 | 2011-05-25 | T11105 | 11-A | 78668581 | 1 |   |
| 20495-8 | 9501 Osprey Bend | Residential | RS | ACTIVE | 3 | 2010-03-28 | T11105 | 11-A | 46256892 | 1 |   |
| 20500-2 | 9370 Osprey Bend | Residential | RS | ACTIVE | 4 | 2017-01-01 | T11105 | 11-A | 62389719 | 1 |   |
| 20502-8 | 1363 Symmes Ct | Residential | RS | ACTIVE | 1 | 2006-05-02 | T11105 | 11-A | 76916027 | 1 |   |
| 20510-9 | 2586 Symmes Ct | Residential | RS | ACTIVE | 2 | 2008-06-22 | T11105 | 11-A | 61790665 | 1 |   |
| 20512-3 | 1289 Bullfrog Creek Rd | Residential | RS | ACTIVE | 3 | 2020-11-24 | T11106 | 11-A | 40670984 | 1 |   |
| 20514-9 | 6502 Symmes Ct | Residential | RS | ACTIVE | 2 | 2018-02-04 | T11106 | 11-A | 42053090 | 1 |   |
| 20515-6 | 8032 Bullfrog Creek Rd | Residential | RS | ACTIVE | 2 | 2018-04-18 | T11106 | 11-A | 60166094 | 1 |   |
| 20519-0 | 7353 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2019-06-12 | T11106 | 11-A | 38010994 | 1 |   |
| 20521-4 | 6341 Osprey Bend | Residential | RS | ACTIVE | 2 | 2022-01-23 | T11106 | 11-A | 33823365 | 1 |   |
| 20522-5 | 1495 Symmes Ct | Residential | RS | ACTIVE | 3 | 2024-04-27 | T11106 | 11-A | 57418921 | 1 |   |
| 20523-4 | 3986 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2016-03-26 | T11106 | 11-A | 74743528 | 1 |   |
| 20529-1 | 6757 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2007-02-10 | T11108 | 11-A | 70752524 | 1 |   |
| 20530-9 | 4398 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2010-03-21 | T11108 | 11-A | 63438584 | 1 |   |
| 20535-6 | 8034 Bullfrog Creek Rd | Residential | RS | ACTIVE | 2 | 2024-10-25 | T11108 | 11-A | 61249520 | 1 |   |
| 20536-6 | 3732 Symmes Ct | Residential | RS | ACTIVE | 4 | 2021-02-06 | T11108 | 11-A | 61941937 | 1 |   |
| 20538-8 | 1049 Symmes Ct | Residential | RS | ACTIVE | 2 | 2008-11-10 | T11108 | 11-A | 57789389 | 1 |   |
| 20543-8 | 2679 Bullfrog Creek Rd | Residential | RS | ACTIVE | 2 | 2012-10-21 | T11108 | 11-A | 57373050 | 1 |   |
| 20547-6 | 8694 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2015-07-15 | T11108 | 11-A | 52445399 | 1 |   |
| 20551-9 | 960 Symmes Ct | Residential | RS | ACTIVE | 2 | 2005-08-06 | T11111 | 11-A | 73860157 | 1 |   |
| 20555-0 | 3576 Symmes Ct | Residential | RS | ACTIVE | 2 | 2009-05-08 | T11111 | 11-A | 74657104 | 1 |   |
| 20559-1 | 7613 Osprey Bend | Residential | RS | ACTIVE | 1 | 2020-09-10 | T11111 | 11-A | 73156691 | 1 |   |
| 20562-8 | 7938 Osprey Bend | Residential | RS | ACTIVE | 1 | 2004-04-01 | T11111 | 11-A | 61624831 | 1 |   |
| 20564-7 | 5289 Symmes Ct | Residential | RS | ACTIVE | 3 | 2015-05-15 | T11111 | 11-A | 53747314 | 1 |   |
| 20572-7 | 3706 Osprey Bend | Residential | RS | ACTIVE | 3 | 2012-12-08 | T11113 | 11-A | 49882680 | 1 |   |
| 20574-5 | 9394 Symmes Ct | Residential | RS | ACTIVE | 4 | 2005-12-17 | T11113 | 11-A | 54343094 | 1 |   |
| 20580-0 | 4793 Symmes Ct | Residential | RS | ACTIVE | 3 | 2007-05-18 | T11113 | 11-A | 71118112 | 1 |   |
| 20582-8 | 6094 Bullfrog Creek Rd | Residential | RS | ACTIVE | 1 | 2011-08-30 | T11113 | 11-A | 76496909 | 1 |   |
| 20590-5 | 9299 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2023-10-11 | T11113 | 11-A | 78387870 | 1 |   |
| 20598-8 | 2765 Bullfrog Creek Rd | Residential | RS | ACTIVE | 3 | 2021-09-20 | T11115 | 11-A | 57352460 | 1 |   |
| 20605-8 | 687 Osprey Bend | Residential | RS | ACTIVE | 4 | 2021-12-22 | T11115 | 11-A | 61363408 | 1 |   |
| 20606-1 | 1306 Osprey Bend | Residential | RS | ACTIVE | 1 | 2012-08-07 | T11115 | 11-A | 53818273 | 1 |   |
| 20612-9 | 141 Bullfrog Creek Rd | Residential | RS | ACTIVE | 4 | 2014-11-16 | T11115 | 11-A | 31597730 | 1 |   |
| 20619-5 | 7653 Symmes Ct | Residential | RS | ACTIVE | 4 | 2008-03-07 | T11115 | 11-A | 59611276 | 1 |   |
| 20620-6 | 3347 Osprey Bend | Residential | RS | ACTIVE | 2 | 2016-07-09 | T11115 | 11-A | 54843811 | 1 |   |
| 20626-3 | 5534 Osprey Bend | Residential | RS | ACTIVE | 1 | 2018-05-25 | T11118 | 11-A | 67901548 | 1 |   |
| 20628-3 | 2018 Symmes Ct | Residential | RS | ACTIVE | 2 | 2021-04-01 | T11118 | 11-A | 32615151 | 1 |   |
| 20630-4 | 3855 Symmes Ct | Residential | RS | ACTIVE | 2 | 2011-05-23 | T11118 | 11-A | 33605007 | 1 |   |
| 20634-6 | 9493 Symmes Ct | Residential | RS | ACTIVE | 3 | 2008-04-24 | T11118 | 11-A | 39309537 | 1 |   |

… (1,196 more rows in the original file)

**Sheet: CODES**

| Code | Meaning |
|---|---|
| RS | Residential |
| GS | General service, non-demand |
| GSD | General service demand |
| GSDP | General service demand, metered at 13.2 kV, customer-owned transformer |
| DIST | District-owned facility. Metered, not billed |
| SGI | Generator interconnection. Meter at 13.2 kV |
| ACTIVE | Account open in a customer's name |
| INACT | Meter set, no account holder. Reads continue, no bill issued |
| RD\_TYPE A | Actual read |
| RD\_TYPE E | Estimated read |
| RD\_TYPE I | Initial read, meter set |
| RD\_TYPE F | Final read, meter removed |
| REG\_KWH\_DEL | Register, energy delivered to customer |
| REG\_KWH\_REC | Register, energy received from customer |
| DMD\_KW | Billing demand for the read period, multiplier applied |
| BILLED\_KWH | kWh on the bill after multiplier, net metering and credits |

## cis\_meter\_reads\_2025-06\_to\_2026-07.csv

[Open the file](inputs/cis_meter_reads_2025-06_to_2026-07.csv) · CSV table, 777 KB

| ACCT | METER\_NO | READ\_DATE | RD\_TYPE | REG\_KWH\_DEL | REG\_KWH\_REC | BILL\_MULT | DMD\_KW | BILLED\_KWH |
|---|---|---|---|---|---|---|---|---|
| 20402-7 | 40360169 | 2025-06-02 | A | 18750 | 8736 | 1 |   |   |
| 20406-2 | 65718261 | 2025-06-02 | A | 928371 |   | 1 |   |   |
| 20438-7 | 53764438 | 2025-06-02 | A | 425261 |   | 1 |   |   |
| 20458-0 | 52704624 | 2025-06-02 | A | 405113 |   | 1 |   |   |
| 20459-8 | 40692391 | 2025-06-02 | A | 292458 |   | 1 |   |   |
| 20473-3 | 73403518 | 2025-06-02 | A | 138103 |   | 1 |   |   |
| 20502-8 | 76916027 | 2025-06-02 | A | 95196 |   | 1 |   |   |
| 20559-1 | 73156691 | 2025-06-02 | A | 199690 |   | 1 |   |   |
| 20562-8 | 61624831 | 2025-06-02 | A | 93230 |   | 1 |   |   |
| 20582-8 | 76496909 | 2025-06-02 | A | 163608 |   | 1 |   |   |
| 20606-1 | 53818273 | 2025-06-02 | A | 776123 |   | 1 |   |   |
| 20626-3 | 67901548 | 2025-06-02 | A | 946592 | 8317 | 1 |   |   |
| 20640-2 | 45746556 | 2025-06-02 | A | 960401 |   | 1 |   |   |
| 20656-9 | 47296398 | 2025-06-02 | A | 15088 |   | 1 |   |   |
| 20687-7 | 50342222 | 2025-06-02 | A | 43824 |   | 1 |   |   |
| 20697-5 | 32009390 | 2025-06-02 | A | 408880 |   | 1 |   |   |
| 20765-5 | 32912328 | 2025-06-02 | A | 251575 |   | 1 |   |   |
| 20809-7 | 70970626 | 2025-06-02 | A | 607672 |   | 1 |   |   |
| 20818-5 | 45335444 | 2025-06-02 | A | 281087 |   | 1 |   |   |
| 20828-9 | 44003200 | 2025-06-02 | A | 41912 |   | 1 |   |   |
| 20830-2 | 49568419 | 2025-06-02 | A | 149124 |   | 1 |   |   |
| 20840-7 | 75225780 | 2025-06-02 | A | 346330 |   | 1 |   |   |
| 20845-6 | 47388130 | 2025-06-02 | A | 256778 |   | 1 |   |   |
| 20847-7 | 75931179 | 2025-06-02 | A | 95523 |   | 1 |   |   |
| 20881-8 | 36373799 | 2025-06-02 | A | 162500 |   | 1 |   |   |
| 20885-4 | 42834071 | 2025-06-02 | A | 746373 |   | 1 |   |   |
| 20888-9 | 46350748 | 2025-06-02 | A | 138444 |   | 1 |   |   |
| 20890-7 | 39277330 | 2025-06-02 | A | 492366 |   | 1 |   |   |
| 20900-3 | 58900496 | 2025-06-02 | A | 480541 |   | 1 |   |   |
| 20916-4 | 62707601 | 2025-06-02 | A | 38084 |   | 1 |   |   |
| 20926-5 | 52499566 | 2025-06-02 | A | 197341 |   | 1 |   |   |
| 20949-5 | 54696634 | 2025-06-02 | A | 903650 |   | 1 |   |   |
| 20952-8 | 34723224 | 2025-06-02 | A | 38970 |   | 1 |   |   |
| 20958-1 | 42630114 | 2025-06-02 | A | 679204 | 9672 | 1 |   |   |
| 20984-3 | 77437534 | 2025-06-02 | A | 953194 |   | 1 |   |   |
| 21014-9 | 70567921 | 2025-06-02 | A | 188097 |   | 1 |   |   |
| 21045-4 | 36552362 | 2025-06-02 | A | 735104 |   | 1 |   |   |
| 21060-5 | 64413228 | 2025-06-02 | A | 149905 |   | 1 |   |   |
| 21062-5 | 72517785 | 2025-06-02 | A | 423050 |   | 1 |   |   |
| 21075-6 | 50131608 | 2025-06-02 | A | 189293 |   | 1 |   |   |
| 21079-8 | 35020304 | 2025-06-02 | A | 640717 |   | 1 |   |   |
| 21088-0 | 33149801 | 2025-06-02 | A | 904458 |   | 1 |   |   |
| 21094-4 | 40246798 | 2025-06-02 | A | 864468 |   | 1 |   |   |
| 21107-0 | 32525201 | 2025-06-02 | A | 2221 |   | 1 |   |   |
| 21122-9 | 33392095 | 2025-06-02 | A | 438197 |   | 1 |   |   |
| 21124-7 | 50033089 | 2025-06-02 | A | 300991 |   | 1 |   |   |
| 21125-9 | 51401722 | 2025-06-02 | A | 231763 |   | 1 |   |   |
| 21140-1 | 41413097 | 2025-06-02 | A | 831180 |   | 1 |   |   |
| 21150-4 | 58022317 | 2025-06-02 | A | 46633 |   | 1 |   |   |
| 21168-6 | 36885741 | 2025-06-02 | A | 190097 |   | 1 |   |   |
| 21171-2 | 58472221 | 2025-06-02 | A | 809385 |   | 1 |   |   |
| 21175-7 | 57691920 | 2025-06-02 | A | 410243 |   | 1 |   |   |
| 21202-9 | 54373935 | 2025-06-02 | A | 168789 |   | 1 |   |   |
| 21210-4 | 45585897 | 2025-06-02 | A | 325642 |   | 1 |   |   |
| 21253-3 | 66299535 | 2025-06-02 | A | 314124 |   | 1 |   |   |
| 21267-7 | 43722352 | 2025-06-02 | A | 90364 |   | 1 |   |   |
| 21282-5 | 45322014 | 2025-06-02 | A | 698818 |   | 1 |   |   |
| 21286-4 | 36556116 | 2025-06-02 | A | 877416 |   | 1 |   |   |
| 21288-9 | 69295444 | 2025-06-02 | A | 141427 |   | 1 |   |   |

… (17,399 more rows in the original file)

## development\_status\_DS-2026-02.docx

[Open the file](inputs/development_status_DS-2026-02.docx) · Word document, 37 KB

#### Development status report, June 30, 2026

To: Vernon Patterson, District Engineer  
From: Kayla Harrison, Development Coordinator  
Date: July 15, 2026  
Ref: DS-2026-02

This is the semiannual status of land development in the District. Permit counts are from the county portal. Certificates of occupancy (CO) are as of June 30, 2026.

##### Residential

| Project                   | Line section | Lots or units | COs issued | Occupied | District approval                            | Last CO expected |
|---------------------------|--------------|---------------|------------|----------|----------------------------------------------|------------------|
| Heron Reach Phase 1       | 22-A         | 162           | 162        | 162      | Complete                                     |                  |
| Heron Reach Phase 2       | 22-B         | 118           | 46         | 37       | Approved, bonded                             | February 2028    |
| Heron Reach Phase 3       | 22-D         | 96            | 0          | 0        | Approved, bonded                             | May 2028         |
| Mangrove Flats apartments | 21-C         | 240           | 0          | 0        | Not approved. Site plan hearing October 2026 |                  |

Nine Phase 2 homes have a CO and are held as builder inventory. Meters are set. The builder runs the air conditioning at a high setpoint. Sales have averaged 1.6 closings a month since January. Phase 3 pads and cable went in with the Phase 2 road work. Phase 3 homes are the same four floor plans as Phase 2.

##### Commercial and industrial

| Project                               | Line section | Size                          | District approval                       | Service status                                                     | In service    |
|---------------------------------------|--------------|-------------------------------|-----------------------------------------|--------------------------------------------------------------------|---------------|
| Landing Town Center, grocery          | 22-C         | 44,000 SF                     | Approved, bonded                        | 1,500 and 1,000 kVA pads energized                                 | November 2027 |
| Landing Town Center, inline shops     | 22-C         | 36,000 SF                     | Approved, bonded                        | 750 kVA pad energized, two 500 kVA pads to be energized at fit-out | April 2028    |
| Tarpon Cold Storage, freezer addition | 12-B         | 52,000 SF added to 130,000 SF | Approved, agreement signed              | One new 1,000 kVA pad, three-phase, 2026 purchase lot              | January 2027  |
| Alafia Commerce Park                  | 22-E         | 7 parcels, 61 acres           | Plat of 2007 only. No site plan on file | 7 pads energized since the plat                                    | None          |

Load letters on file: Town Center grocery 1,150 kW connected. Town Center shops 640 kW connected. Tarpon addition 1,900 kW connected, including battery charging and dock equipment. Tarpon's letter says the addition will hold the same temperature and run the same shifts as the existing freezer.

Commerce Park: the owner of record is in receivership. The receiver told me in May that no sale is pending and asked for nothing from the District.

All approved projects are scheduled to be complete and occupied before July 1, 2028.

##### Population

| As of April 1 | Permanent residents | Occupied homes | Persons per home |
|---------------|---------------------|----------------|------------------|
| 2024          | 2,884               | 1,118          | 2.58             |
| 2025          | 2,933               | 1,137          | 2.58             |
| 2026          | 2,967               | 1,150          | 2.58             |

The county forecast for the planning area is 1.9 percent a year through 2030. It covers a larger area than the District.

## feeder\_data\_sheet.pdf

[Open the file](inputs/feeder_data_sheet.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
FD-01 Rev. 2
Page 1
Bullfrog Landing Improvement District
Feeder Data Sheet FD-01, sheet 1 of 2: 13.2 kV one-line, normal configuration
BCP 69 kV circuit 6614
T-1 15/20 MVA
District
M
13.2 kV bus
52-11
S
52-12
S
BCP 69 kV circuit 6608
T-2 12/16 MVA
BCP
M
13.2 kV bus
52-21
S
52-22
S
11-A
11-B
11-C
11-D
12-A
12-B
12-C
21-A
21-B
21-C
21-D
22-A
22-B
22-C
22-D
22-E
TS-4 (N.O.)
TS-2 (N.O.)
TS-7 (N.O.)
TS-9 (N.O.)
G
Landing Solar I
1,750 kW AC
M = BCP billing meter    S = feeder relay / SCADA point    N.O. = normally open tie    Each section is a switched lateral off the feeder main. Not to scale.

--- page 2 of 2 ---
FD-01 Rev. 2
Page 2
Feeder Data Sheet FD-01, sheet 2 of 2: feeder data and planning model results
Feeder
Main conductor
Circuit miles, 3-phase /
1-phase
Reference load,
kW
Primary conductor loss at
reference load, kW
Secondary and service
conductor loss at reference
load, kW
11
336.4 ACSR, 1/0 ACSR laterals
5.1 / 8.4
3,600
118
52
12
477 AAC
3.8 / 1.1
4,300
86
17
21
336.4 ACSR, 1/0 AL UG laterals
4.6 / 6.9
3,300
92
39
22
750 AL UG, 1/0 AL UG laterals
6.2 / 7.7
2,400
52
21
Notes
1. Results are from the 2023 planning model, summer peak case, balanced three-phase load flow with load allocated by connected kVA. Landing Solar I off.
2. Reference load is the total feeder demand used in the case. Feeder 22 was modeled at the demand forecast for the approved phases of Heron Reach and
Landing Town Center.
3. Distribution transformers are not included in the conductor losses. See the transformer inventory.
4. Average feeder power factor in the case was 0.96 with fixed capacitor banks in service.
5. SCADA points: feeder relay three-phase kW, hourly average, transducer class 0.5. Clock is local time.
Drawn C. Burton. Checked V. Patterson. Issued 11/30/2023.
```

## interconnection\_register.xlsx

[Open the file](inputs/interconnection_register.xlsx) · Excel workbook, 9 KB

**Sheet: REGISTER**

| Customer-owned generation interconnected to the District system |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Updated 07/10/2026 |   |   |   |   |   |   |   |   |
| No. | Account | Owner type | Line section | kW AC | kW DC | In service | Status | Arrangement |
| IC-0001 | 24899-7 | Residential rooftop | 21-B | 6.9 | 8 | 2018-03-09 | In service | Net metering, two-register meter |
| IC-0002 | 24265-7 | Residential rooftop | 21-B | 8 | 9.3 | 2018-04-14 | In service | Net metering, two-register meter |
| IC-0003 | 24020-9 | Residential rooftop | 21-A | 8.9 | 10.3 | 2018-05-20 | In service | Net metering, two-register meter |
| IC-0004 | 24929-9 | Residential rooftop | 21-B | 6.5 | 7.6 | 2018-06-25 | In service | Net metering, two-register meter |
| IC-0005 | 21194-2 | Residential rooftop | 11-B | 8.3 | 9.7 | 2018-07-31 | In service | Net metering, two-register meter |
| IC-0006 | 21393-4 | Residential rooftop | 11-B | 8.1 | 9.4 | 2018-09-05 | In service | Net metering, two-register meter |
| IC-0007 | 23520-8 | Residential rooftop | 21-A | 8.5 | 9.9 | 2018-10-11 | In service | Net metering, two-register meter |
| IC-0008 | 23470-8 | Residential rooftop | 21-A | 5.8 | 6.7 | 2018-11-16 | In service | Net metering, two-register meter |
| IC-0009 | 23806-5 | Residential rooftop | 21-A | 4.8 | 5.6 | 2018-12-22 | In service | Net metering, two-register meter |
| IC-0010 | 24385-6 | Residential rooftop | 21-B | 8.2 | 9.5 | 2019-01-27 | In service | Net metering, two-register meter |
| IC-0011 | 24706-1 | Residential rooftop | 21-B | 6.6 | 7.7 | 2019-03-04 | In service | Net metering, two-register meter |
| IC-0012 | 24827-5 | Residential rooftop | 21-B | 8.1 | 9.4 | 2019-04-09 | In service | Net metering, two-register meter |
| IC-0013 | 24775-3 | Residential rooftop | 21-B | 7.5 | 8.7 | 2019-05-15 | In service | Net metering, two-register meter |
| IC-0014 | 21250-8 | Residential rooftop | 11-B | 6.4 | 7.4 | 2019-06-20 | In service | Net metering, two-register meter |
| IC-0015 | 23643-1 | Residential rooftop | 21-A | 8 | 9.3 | 2019-07-26 | In service | Net metering, two-register meter |
| IC-0016 | 24222-7 | Residential rooftop | 21-B | 7.1 | 8.2 | 2019-08-31 | In service | Net metering, two-register meter |
| IC-0017 | 24992-7 | Residential rooftop | 21-B | 6.4 | 7.4 | 2019-10-06 | In service | Net metering, two-register meter |
| IC-0018 | 21783-2 | Residential rooftop | 11-B | 6 | 7 | 2019-11-11 | In service | Net metering, two-register meter |
| IC-0019 | 21887-5 | Residential rooftop | 11-B | 5.5 | 6.4 | 2019-12-17 | In service | Net metering, two-register meter |
| IC-0020 | 24798-6 | Residential rooftop | 21-B | 5.4 | 6.3 | 2020-01-22 | In service | Net metering, two-register meter |
| IC-0021 | 23996-0 | Residential rooftop | 21-A | 5.3 | 6.2 | 2020-02-27 | In service | Net metering, two-register meter |
| IC-0022 | 23612-0 | Residential rooftop | 21-A | 6.4 | 7.4 | 2020-04-03 | In service | Net metering, two-register meter |
| IC-0023 | 24257-7 | Residential rooftop | 21-B | 5.2 | 6 | 2020-05-09 | In service | Net metering, two-register meter |
| IC-0024 | 23691-8 | Residential rooftop | 21-A | 8.1 | 9.4 | 2020-06-14 | In service | Net metering, two-register meter |
| IC-0025 | 24708-3 | Residential rooftop | 21-B | 5.5 | 6.4 | 2020-07-20 | In service | Net metering, two-register meter |
| IC-0026 | 24755-4 | Residential rooftop | 21-B | 5 | 5.8 | 2020-08-25 | In service | Net metering, two-register meter |
| IC-0027 | 22893-3 | Residential rooftop | 12-C | 6.5 | 7.5 | 2020-09-30 | In service | Net metering, two-register meter |
| IC-0028 | 23445-0 | Residential rooftop | 21-A | 5.6 | 6.5 | 2020-11-05 | In service | Net metering, two-register meter |
| IC-0029 | 23686-5 | Residential rooftop | 21-A | 6.5 | 7.6 | 2020-12-11 | In service | Net metering, two-register meter |
| IC-0030 | 22237-8 | Residential rooftop | 11-C | 4.9 | 5.7 | 2021-01-16 | In service | Net metering, two-register meter |
| IC-0032 | 21464-2 | Residential rooftop | 11-B | 8.1 | 9.4 | 2021-03-29 | In service | Net metering, two-register meter |
| IC-0033 | 24384-1 | Residential rooftop | 21-B | 5.3 | 6.2 | 2021-05-04 | In service | Net metering, two-register meter |
| IC-0034 | 24168-3 | Residential rooftop | 21-A | 6.3 | 7.3 | 2021-06-09 | In service | Net metering, two-register meter |
| IC-0035 | 22000-5 | Residential rooftop | 11-C | 7.8 | 9.1 | 2021-07-15 | In service | Net metering, two-register meter |
| IC-0036 | 21763-5 | Residential rooftop | 11-B | 8.9 | 10.4 | 2021-08-20 | In service | Net metering, two-register meter |
| IC-0037 | 23415-2 | Residential rooftop | 21-A | 8.2 | 9.5 | 2021-09-25 | In service | Net metering, two-register meter |
| IC-0038 | 24479-2 | Residential rooftop | 21-B | 8.9 | 10.3 | 2021-10-31 | In service | Net metering, two-register meter |
| IC-0039 | 23928-1 | Residential rooftop | 21-A | 7.8 | 9.1 | 2021-12-06 | In service | Net metering, two-register meter |
| IC-0040 | 20626-3 | Residential rooftop | 11-A | 5.1 | 5.9 | 2022-01-11 | In service | Net metering, two-register meter |
| IC-0041 | 23910-9 | Residential rooftop | 21-A | 7.1 | 8.3 | 2022-02-16 | In service | Net metering, two-register meter |
| IC-0042 | 23990-2 | Residential rooftop | 21-A | 7.7 | 9 | 2022-03-24 | In service | Net metering, two-register meter |
| IC-0043 | 23535-6 | Residential rooftop | 21-A | 4.7 | 5.5 | 2022-04-29 | In service | Net metering, two-register meter |
| IC-0044 | 25641-3 | Residential rooftop | 22-A | 7.3 | 8.5 | 2022-06-04 | In service | Net metering, two-register meter |
| IC-0045 | 21557-3 | Residential rooftop | 11-B | 6 | 7 | 2022-07-10 | In service | Net metering, two-register meter |
| IC-0046 | 22152-7 | Residential rooftop | 11-C | 7.7 | 8.9 | 2022-08-15 | In service | Net metering, two-register meter |
| IC-0047 | 24063-2 | Residential rooftop | 21-A | 8.1 | 9.4 | 2022-09-20 | In service | Net metering, two-register meter |
| IC-0048 | 23705-2 | Residential rooftop | 21-A | 6.3 | 7.3 | 2022-10-26 | In service | Net metering, two-register meter |
| IC-0049 | 25312-5 | Residential rooftop | 22-A | 7.1 | 8.2 | 2022-12-01 | In service | Net metering, two-register meter |
| IC-0050 | 24441-0 | Residential rooftop | 21-B | 8.9 | 10.3 | 2023-01-06 | In service | Net metering, two-register meter |
| IC-0051 | 24138-4 | Residential rooftop | 21-A | 8.6 | 10 | 2023-02-11 | In service | Net metering, two-register meter |
| IC-0052 | 23409-3 | Residential rooftop | 21-A | 5.8 | 6.8 | 2023-03-19 | In service | Net metering, two-register meter |
| IC-0053 | 22884-7 | Residential rooftop | 12-C | 8.8 | 10.2 | 2023-04-24 | In service | Net metering, two-register meter |
| IC-0054 | 24569-2 | Residential rooftop | 21-B | 5.1 | 5.9 | 2023-05-30 | In service | Net metering, two-register meter |
| IC-0055 | 23316-9 | Residential rooftop | 21-A | 7.1 | 8.3 | 2023-07-05 | In service | Net metering, two-register meter |
| IC-0056 | 24369-0 | Residential rooftop | 21-B | 5 | 5.8 | 2023-08-10 | In service | Net metering, two-register meter |
| IC-0057 | 20958-1 | Residential rooftop | 11-B | 5.7 | 6.6 | 2023-09-15 | In service | Net metering, two-register meter |
| IC-0058 | 25707-0 | Residential rooftop | 22-A | 4.6 | 5.4 | 2023-10-21 | In service | Net metering, two-register meter |

… (19 more rows in the original file)

## line\_crew\_switching\_log.pdf

[Open the file](inputs/line_crew_switching_log.pdf) · PDF, 5 KB

```
Line crew log
Page 1
Bullfrog Landing Improvement District
Switching and line crew log, 07/01/2025 to 06/30/2026
C. Burton, Line Superintendent. Times are local.
Date
Time
Section
Entry
By
07/03/2025
18:40
11-B
Lightning. Fuse T-cutout F-1162 blown, Pelican Ln. Replaced,
31 customers out 1 h 10 min.
CB
07/16/2025
10:15
21
Cap bank C-21A, blown fuse phase B. Replaced.
CB
08/06/2025
08:00
12-C
SO-25-033. Closed TS-4, opened SW-131. 12-C moved to Feeder
11 for pole change at Bulkhead St.
CB
08/06/2025
13:00
12-C
SO-25-033 complete. 12-C back on Feeder 12.
CB
08/16/2025
08:50
22
Feeder 22 relay comm card replaced, SCADA point tested with
control desk.
IZ
09/11/2025
21:05
11-D
Vehicle hit pole 11D-44. No interruption.
CB
09/22/2025
10:00
11-C
SO-25-041. Closed TS-4, opened SW-117. 11-C moved to Feeder
12. Feeder 11 cable SW-117 to SW-121 out for replacement.
Planned return 11/07.
CB
09/26/2025
14:20
22-D
Last of the Phase 3 pads terminated and energized. Dates by
unit are in the transformer inventory.
CB
10/14/2025
07:30
11-D
LED conversion start. By street, inventory updated by date.
CB
10/15/2025
09:00
22-C
Energized Town Center pads, 1500 and 1000. 750 pad followed
on 10/22. Two 500s set, left dead.
CB
10/28/2025
02:15
21-A
Squirrel at T21 riser. Fuse replaced. 14 customers out 50
min.
CB
11/07/2025
11:30
11-C
SO-25-041. New cable failed VLF test at splice 2. Return to
Feeder 11 postponed. Splice crew to call.
CB
11/20/2025
08:00
22
Recloser R-22 battery replaced.
CB
11/25/2025
13:45
11-C
SO-25-041. Splice 2 cut out and remade. Retest to be
scheduled.
CB
12/17/2025
16:10
12-A
Gantry Ct tap fuse. 6 customers out 35 min.
CB
01/14/2026
09:30
ALL
Annual tie patrol. TS-2, TS-4, TS-7, TS-9 open and tagged.
System normal.
CB
01/21/2026
07:30
21-A
LED conversion, Landing Village. 21-B follows in February,
21-C in March.
CB
02/18/2026
09:00
21-B
SO-26-006. Closed TS-9, opened SW-214. 21-B on Feeder 22 for
terminator repair.
CB
02/18/2026
15:00
21-B
SO-26-006 complete. 21-B back on Feeder 21.
CB
03/12/2026
10:00
DP2
BCP annual meter test, no interruption. IZ present.
IZ
03/30/2026
19:25
22-A
Padmount T22 elbow flashover, Egret Landing Dr. 7 customers
out 3 h 5 min.
CB
04/22/2026
07:00
11-B
SO-26-014. Closed TS-2, opened SW-108. 11-B on Feeder 12 for
recloser maintenance.
CB
04/22/2026
16:00
11-B
SO-26-014 complete. 11-B back on Feeder 11.
CB
05/19/2026
09:10
22-E
Patrol of Commerce Park pads. Enclosures sound, all seven
energized, no load connected. Grass cut.
CB
06/08/2026
17:50
21-C
Storm. Tap fuse Big Bend Rd. 22 customers out 1 h 20 min.
CB
06/23/2026
08:30
ALL
Hurricane season tie check. All ties open. System normal.
CB
```

## meter\_shop\_log.xlsx

[Open the file](inputs/meter_shop_log.xlsx) · Excel workbook, 12 KB

**Sheet: EXCHANGES**

| Meter shop log - exchanges, 07/2025 to 06/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| I. Zhou |   |   |   |   |   |   |   |   |   |   |   |
| Date | Account | Description | Meter out | Final register | Mult. out | Meter in | Start register | Mult. in | Reason | Notes | By |
| 2025-07-15 | 22138-3 | Residential | 44040922 | 701292 | 1 | 64751042 | 0 | 1 | Customer request |   | IZ |
| 2025-08-11 | 23156-1 | Harbor Frontage Boatyard | 56587681 | 76303 | 80 | 46534580 | 0 | 80 | Display fault |   | IZ |
| 2025-08-21 | 24636-7 | Residential | 46604965 | 637650 | 1 | 67577124 | 0 | 1 | Display fault |   | IZ |
| 2025-09-02 | 25203-5 | Residential | 48205461 | 339534 | 1 | 36777701 | 0 | 1 | AMR module failed |   | IZ |
| 2025-09-22 | 23232-9 | Industrial Way Flex Unit M | 57469369 | 394203 | 1 | 65971385 | 0 | 1 | AMR module failed |   | IZ |
| 2025-11-12 | 23119-7 | Tarpon Cold Storage LLC | 70374171 | 12018.2 | 240 | 65451820 | 0 | 160 | AMR module failed | Cooler room, CT cabinet locked, no key on site. Set from order sheet. | IZ |
| 2025-11-18 | 23121-0 | Gulfline Corrugated Inc | 58569771 | 12692.3 | 320 | 36425129 | 0 | 320 | Age changeout | Set OK, rotation checked. | IZ |
| 2025-11-20 | 23022-4 | Residential | 45983882 | 823471 | 1 | 71407519 | 0 | 1 | AMR module failed |   | IZ |
| 2025-12-05 | 23662-4 | Residential | 71125145 | 704957 | 1 | 60638905 | 0 | 1 | Age changeout |   | IZ |
| 2026-01-06 | 25041-9 | Noodle House | 47797924 | 801890 | 1 | 60400777 | 0 | 1 | AMR module failed |   | IZ |
| 2026-01-26 | 21184-0 | Residential | 40503383 | 51439 | 1 | 55332172 | 0 | 1 | Age changeout |   | IZ |
| 2026-01-26 | 24505-1 | Residential | 38210723 | 872231 | 1 | 74802735 | 0 | 1 | Display fault |   | IZ |
| 2026-01-30 | 24999-0 | Residential | 69854076 | 221806 | 1 | 44814756 | 0 | 1 | AMR module failed |   | IZ |
| 2026-02-09 | 21401-1 | Residential | 67236369 | 734886 | 1 | 75194178 | 0 | 1 | Age changeout |   | IZ |
| 2026-02-11 | 23145-9 | Bayline Printing | 44985971 | 7019.27 | 80 | 45099878 | 0 | 40 | CTs oversized, customer load | CTs replaced same visit, 400:5 out, 200:5 in. Load check OK. | IZ |
| 2026-02-11 | 25229-4 | Residential | 63938951 | 139854 | 1 | 36895618 | 0 | 1 | Customer request |   | IZ |
| 2026-02-16 | 23744-2 | Residential | 77533148 | 192706 | 1 | 61047638 | 0 | 1 | Glass fogged |   | IZ |
| 2026-04-06 | 22641-9 | Residential | 37539946 | 349596 | 1 | 53005033 | 0 | 1 | Glass fogged |   | IZ |
| 2026-05-11 | 21688-9 | Residential | 45696744 | 469689 | 1 | 37966718 | 0 | 1 | AMR module failed |   | IZ |
| 2026-06-01 | 22358-9 | Residential | 39113477 | 563981 | 1 | 72692427 | 0 | 1 | Age changeout |   | IZ |
| 2026-06-12 | 22179-9 | Residential | 76635620 | 88022 | 1 | 35994653 | 0 | 1 | Display fault |   | IZ |

**Sheet: ACCURACY TESTS**

| Sample and complaint tests, percent registration |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Date | Account | Description | Meter | Full load, % | Light load, % | Result |
| 2025-07-07 | 25422-1 | Residential | 62858755 | 100 | 99.77 | Pass |
| 2025-07-28 | 23103-0 | Residential | 72171162 | 99.92 | 99.81 | Pass |
| 2025-07-29 | 22249-6 | Residential | 49147250 | 100.21 | 99.81 | Pass |
| 2025-08-08 | 24762-8 | Residential | 50198191 | 99.96 | 100.04 | Pass |
| 2025-08-27 | 20885-4 | Residential | 42834071 | 100.08 | 99.97 | Pass |
| 2025-08-27 | 25530-3 | Residential | 65184121 | 99.78 | 99.82 | Pass |
| 2025-09-08 | 21035-5 | Residential | 53568953 | 99.69 | 100.05 | Pass |
| 2025-09-08 | 24076-3 | Residential | 34509769 | 99.86 | 100.02 | Pass |
| 2025-09-15 | 21057-0 | Residential | 60617027 | 99.66 | 100.08 | Pass |
| 2025-09-29 | 22532-6 | Residential | 53286183 | 99.71 | 99.86 | Pass |
| 2025-09-30 | 20737-1 | Residential | 33211697 | 99.73 | 100.3 | Pass |
| 2025-10-06 | 20834-1 | Residential | 33973092 | 99.9 | 100.08 | Pass |
| 2025-10-13 | 24195-6 | Residential | 71179907 | 99.89 | 100.12 | Pass |
| 2025-10-20 | 21945-4 | Residential | 48382683 | 99.97 | 100.05 | Pass |
| 2025-10-20 | 24624-6 | Residential | 47240194 | 99.87 | 99.86 | Pass |
| 2025-10-23 | 25407-7 | Residential | 41368845 | 100.05 | 99.73 | Pass |
| 2025-11-20 | 24504-1 | Residential | 54325104 | 100.09 | 99.86 | Pass |
| 2025-11-24 | 22119-8 | Residential | 56697608 | 99.8 | 99.91 | Pass |
| 2025-11-24 | 22815-0 | Tire &amp; Lube 41 | 77741581 | 100.14 | 99.99 | Pass |
| 2025-12-09 | 20809-7 | Residential | 70970626 | 100.02 | 100.04 | Pass |
| 2025-12-16 | 20628-3 | Residential | 32615151 | 100.02 | 100.01 | Pass |
| 2025-12-22 | 24322-1 | Residential | 33054634 | 100.02 | 100.17 | Pass |
| 2025-12-22 | 25187-0 | Residential | 49650560 | 99.87 | 99.98 | Pass |
| 2025-12-24 | 20927-7 | Residential | 55226037 | 100.01 | 100.03 | Pass |
| 2026-01-06 | 24282-7 | Residential | 56554838 | 99.95 | 99.86 | Pass |
| 2026-01-08 | 25386-9 | Residential | 44167310 | 100.09 | 100.12 | Pass |
| 2026-01-12 | 22475-4 | Residential | 39450182 | 99.92 | 100.21 | Pass |
| 2026-01-16 | 23853-6 | Residential | 34010266 | 99.67 | 99.75 | Pass |
| 2026-01-28 | 22094-5 | Residential | 34156486 | 99.96 | 99.93 | Pass |
| 2026-03-02 | 21150-4 | Residential | 58022317 | 99.74 | 99.76 | Pass |
| 2026-03-16 | 20502-8 | Residential | 76916027 | 99.61 | 99.95 | Pass |
| 2026-03-19 | 24949-8 | Residential | 58381746 | 100.05 | 99.94 | Pass |
| 2026-03-23 | 22342-8 | Residential | 32167155 | 99.72 | 99.9 | Pass |
| 2026-04-08 | 22541-0 | Residential | 44329965 | 100.05 | 99.94 | Pass |
| 2026-04-21 | 24228-9 | Residential | 48672980 | 100.22 | 99.84 | Pass |
| 2026-04-27 | 23910-9 | Residential | 51022909 | 99.69 | 99.73 | Pass |
| 2026-05-04 | 20920-5 | Residential | 59051499 | 100.07 | 99.96 | Pass |
| 2026-05-04 | 21688-9 | Residential | 37966718 | 99.97 | 100.1 | Pass |
| 2026-05-18 | 21288-9 | Residential | 69295444 | 99.73 | 100.05 | Pass |
| 2026-05-18 | 23702-8 | Residential | 67482775 | 100.08 | 100.2 | Pass |
| 2026-05-28 | 21304-2 | Residential | 38579313 | 99.86 | 99.84 | Pass |
| 2026-06-09 | 24055-6 | Residential | 71392773 | 99.85 | 99.8 | Pass |
| 2026-06-17 | 24331-6 | Residential | 38416280 | 99.97 | 99.85 | Pass |
| 2026-06-22 | 24673-7 | Residential | 73839883 | 100.09 | 99.98 | Pass |

**Sheet: CT-PT INVENTORY**

| Instrument transformers in service |   |   |   |   |   |
|---|---|---|---|---|---|
| Last updated 03/2024 |   |   |   |   |   |
| Account | Description | CT ratio | PT ratio | Installed | Last field check |
| 22718-2 | Kumquat Grove Assisted Living | 400:5 | none | 2005-04-06 | 2024-02-20 |
| 22721-9 | Riverview Dr Medical Plaza | 400:5 | none | 2008-08-02 | 2024-02-06 |
| 22724-0 | Grove Elementary Annex | 400:5 | none | 2004-11-05 | 2024-02-13 |
| 22753-4 | Bullfrog Crossing - Harborview Market (grocery) | 800:5 | none | 2006-10-01 | 2023-05-16 |
| 22785-9 | Bullfrog Crossing - Suite 120 dollar store | 200:5 | none | 2006-03-19 | 2024-02-13 |
| 22804-1 | Taqueria La Boya | 200:5 | none | 2004-07-03 | 2023-05-16 |
| 22814-4 | Gulf Breeze Motor Inn | 400:5 | none | 2004-02-22 | 2024-02-06 |
| 22846-0 | Crossings Office Park Bldg 1 | 400:5 | none | 2004-07-23 | 2024-02-20 |
| 22848-2 | Crossings Office Park Bldg 2 | 400:5 | none | 2003-12-08 | 2024-02-20 |
| 23119-7 | Tarpon Cold Storage LLC | 1200:5 | none | 2009-07-25 | 2024-02-20 |
| 23121-0 | Gulfline Corrugated Inc | 1600:5 | none | 2004-06-14 | 2023-05-16 |
| 23129-7 | Bulkhead Marine Fabricators | 1600:5 | none | 2003-09-20 | 2023-05-23 |
| 23132-6 | Palm River Ready-Mix | 600:5 | none | 2004-06-10 | 2024-02-13 |
| 23139-3 | Citrus Crown Juice Co (primary metered) | 100:5 | 60:1 | 1997-03-11 | 2024-02-20 |
| 23144-0 | Delmar Plastics (primary metered) | 100:5 | 60:1 | 2008-08-04 | 2024-02-13 |
| 23145-9 | Bayline Printing | 400:5 | none | 2006-11-02 | 2024-02-20 |
| 23149-0 | Sabal Distribution Center | 600:5 | none | 2012-05-06 | 2024-02-20 |
| 23156-1 | Harbor Frontage Boatyard | 400:5 | none | 2004-03-30 | 2023-05-23 |
| 23161-4 | Dockmaster Marina | 400:5 | none | 2004-07-22 | 2024-02-06 |
| 23168-8 | Reefer Plug Yard | 400:5 | none | 2011-06-26 | 2024-02-20 |
| 25005-1 | Summerfield Plaza Grocery | 800:5 | none | 2012-09-02 | 2023-05-23 |
| 25013-4 | Summerfield Plaza - Suite 1 pharmacy | 200:5 | none | 2012-02-18 | 2024-02-06 |
| 25014-4 | Summerfield Plaza - Suite 4 gym | 200:5 | none | 2011-05-22 | 2023-05-23 |
| 25060-4 | Big Bend Imaging Center | 400:5 | none | 2014-02-07 | 2024-02-13 |
| 25068-5 | Schoolhouse Rd Ice Plant | 400:5 | none | 2010-06-25 | 2023-05-16 |
| 25075-7 | Summerfield Suites Hotel | 600:5 | none | 2012-11-13 | 2024-02-20 |
| 25083-3 | Landing Middle School | 1200:5 | none | 2009-09-03 | 2023-05-23 |
| 25089-4 | District Water Plant No. 1 | 400:5 | none | 2008-11-26 | 2024-02-20 |
| 25098-2 | Landing Solar I (generator, primary metered) | 100:5 | 60:1 | 2022-11-17 | 2023-05-23 |
| 26061-6 | Heron Reach Clubhouse &amp; Pool | 200:5 | none | 2019-07-01 | 2024-02-13 |
| 26070-0 | Heron Reach Charter Academy | 1200:5 | none | 2020-04-24 | 2023-05-23 |
| 26081-5 | District Water Reuse Plant | 600:5 | none | 2019-04-27 | 2024-02-06 |

## scada\_feeder\_hourly\_avg\_kW.csv

[Open the file](inputs/scada_feeder_hourly_avg_kW.csv) · CSV table, 354 KB

| Timestamp (local, hour beginning) | FDR11\_kW | FDR12\_kW | FDR21\_kW | FDR22\_kW |
|---|---|---|---|---|
| 06/01/2025 00:00 | 1392 | 2055 | 1239 | 594 |
| 06/01/2025 01:00 | 1258 | 2040 | 1138 | 552 |
| 06/01/2025 02:00 | 1167 | 1955 | 1105 | 518 |
| 06/01/2025 03:00 | 1090 | 1937 | 1025 | 509 |
| 06/01/2025 04:00 | 1080 | 1958 | 1013 | 498 |
| 06/01/2025 05:00 | 1104 | 1997 | 1037 | 506 |
| 06/01/2025 06:00 | 1232 | 2114 | 1141 | 564 |
| 06/01/2025 07:00 | 1359 | 2145 | 1037 | 584 |
| 06/01/2025 08:00 | 1397 | 2195 | 881 | 569 |
| 06/01/2025 09:00 | 1554 | 2221 | 687 | 576 |
| 06/01/2025 10:00 | 1647 | 2161 | 813 | 621 |
| 06/01/2025 11:00 | 1774 | 2278 | 525 | 646 |
| 06/01/2025 12:00 | 1970 | 2349 | 693 | 673 |
| 06/01/2025 13:00 | 2116 | 2245 | 539 | 724 |
| 06/01/2025 14:00 | 2177 | 2298 | 751 | 749 |
| 06/01/2025 15:00 | 2291 | 2379 | 937 | 797 |
| 06/01/2025 16:00 | 2309 | 2347 | 1156 | 862 |
| 06/01/2025 17:00 | 2413 | 2288 | 1324 | 889 |
| 06/01/2025 18:00 | 2522 | 2314 | 1681 | 906 |
| 06/01/2025 19:00 | 2515 | 2248 | 1924 | 950 |
| 06/01/2025 20:00 | 2330 | 2227 | 2030 | 943 |
| 06/01/2025 21:00 | 2058 | 2158 | 1790 | 807 |
| 06/01/2025 22:00 | 1794 | 2127 | 1610 | 744 |
| 06/01/2025 23:00 | 1578 | 2054 | 1386 | 685 |
| 06/02/2025 00:00 | 1337 | 2046 | 1239 | 586 |
| 06/02/2025 01:00 | 1204 | 1976 | 1107 | 520 |
| 06/02/2025 02:00 | 1115 | 2037 | 1036 | 486 |
| 06/02/2025 03:00 | 1020 | 1974 | 934 | 453 |
| 06/02/2025 04:00 | 991 | 2015 | 931 | 438 |
| 06/02/2025 05:00 | 1038 | 2533 | 975 | 456 |
| 06/02/2025 06:00 | 1182 | 3220 | 1131 | 531 |
| 06/02/2025 07:00 | 1353 | 3579 | 1069 | 584 |
| 06/02/2025 08:00 | 1492 | 3595 | 765 | 580 |
| 06/02/2025 09:00 | 1574 | 3824 | 743 | 583 |
| 06/02/2025 10:00 | 1743 | 3774 | 696 | 611 |
| 06/02/2025 11:00 | 1858 | 3832 | 392 | 632 |
| 06/02/2025 12:00 | 2008 | 4051 | 353 | 677 |
| 06/02/2025 13:00 | 2129 | 3906 | 344 | 746 |
| 06/02/2025 14:00 | 2307 | 3875 | 477 | 798 |
| 06/02/2025 15:00 | 2428 | 3828 | 885 | 808 |
| 06/02/2025 16:00 | 2494 | 3335 | 802 | 773 |
| 06/02/2025 17:00 | 2478 | 3075 | 1151 | 783 |
| 06/02/2025 18:00 | 2504 | 2829 | 1614 | 846 |
| 06/02/2025 19:00 | 2470 | 2782 | 1858 | 905 |
| 06/02/2025 20:00 | 2277 | 2631 | 1885 | 857 |
| 06/02/2025 21:00 | 2017 | 2602 | 1725 | 802 |
| 06/02/2025 22:00 | 1689 | 2524 | 1545 | 702 |
| 06/02/2025 23:00 | 1489 | 2136 | 1303 | 628 |
| 06/03/2025 00:00 | 1282 | 1989 | 1199 | 562 |
| 06/03/2025 01:00 | 1192 | 1944 | 1089 | 548 |
| 06/03/2025 02:00 | 1142 | 2014 | 1067 | 511 |
| 06/03/2025 03:00 | 1096 | 1958 | 1006 | 490 |
| 06/03/2025 04:00 | 1080 | 2126 | 1000 | 475 |
| 06/03/2025 05:00 | 1149 | 2489 | 1072 | 515 |
| 06/03/2025 06:00 | 1261 | 3294 | 1194 | 593 |
| 06/03/2025 07:00 | 1422 | 3791 | 1100 | 619 |
| 06/03/2025 08:00 | 1591 | 3776 | 905 | 640 |
| 06/03/2025 09:00 | 1690 | 3780 | 357 | 618 |
| 06/03/2025 10:00 | 1843 | 3848 | 531 | 655 |

… (10,165 more rows in the original file)

## street\_lighting\_inventory.xlsx

[Open the file](inputs/street_lighting_inventory.xlsx) · Excel workbook, 7 KB

**Sheet: LIGHTS**

| Street and area lighting inventory - unmetered, photocell controlled, one cell per fixture |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev. 06/30/2026 |   |   |   |   |   |   |
| Line section | Street | Qty | Original fixture | Original input, W each (with ballast) | LED replacement input, W each | Date converted |
| 11-A | Bullfrog Creek Rd | 7 | HPS 100W | 130 | 54 | 2025-11-05 |
| 11-A | Symmes Ct | 10 | HPS 100W | 130 | 54 | 2025-11-05 |
| 11-A | Osprey Bend | 10 | HPS 100W | 130 | 54 | 2025-11-05 |
| 11-B | Old Landing Rd | 13 | HPS 100W | 130 | 54 | 2025-12-09 |
| 11-B | Pelican Ln | 13 | HPS 100W | 130 | 54 | 2025-12-09 |
| 11-B | Cannery St | 9 | HPS 100W | 130 | 54 | 2025-12-09 |
| 11-B | Net House Ln | 13 | HPS 100W | 130 | 54 | 2025-12-09 |
| 11-C | Kumquat Grove Dr | 8 | HPS 100W | 130 |   |   |
| 11-C | Satsuma Way | 10 | HPS 100W | 130 |   |   |
| 11-C | Riverview Dr | 8 | HPS 100W | 130 |   |   |
| 11-C | Tangelo Ct | 10 | HPS 100W | 130 |   |   |
| 11-D | US-41 S | 39 | HPS 250W | 300 | 110 | 2025-10-14 |
| 12-A | Industrial Way | 17 | HPS 250W | 300 |   |   |
| 12-A | Gantry Ct | 13 | HPS 250W | 300 |   |   |
| 12-B | Pendola Pt Rd | 14 | HPS 250W | 300 |   |   |
| 12-B | Cold Storage Row | 11 | HPS 250W | 300 |   |   |
| 12-C | Harbor Frontage Rd | 10 | HPS 100W | 130 |   |   |
| 12-C | Bulkhead St | 7 | HPS 100W | 130 |   |   |
| 21-A | Landing Village Blvd | 15 | HPS 100W | 130 | 54 | 2026-01-21 |
| 21-A | Mullet Run | 14 | HPS 100W | 130 | 54 | 2026-01-21 |
| 21-A | Tarpon Key Ct | 11 | HPS 100W | 130 | 54 | 2026-01-21 |
| 21-B | Village West Dr | 14 | HPS 100W | 130 | 54 | 2026-02-10 |
| 21-B | Needlerush Way | 11 | HPS 100W | 130 | 54 | 2026-02-10 |
| 21-B | Sawgrass Pl | 12 | HPS 100W | 130 | 54 | 2026-02-10 |
| 21-C | Big Bend Rd | 18 | HPS 250W | 300 | 110 | 2026-03-03 |
| 21-C | Summerfield Plz | 15 | HPS 250W | 300 | 110 | 2026-03-03 |
| 21-D | Schoolhouse Rd | 8 | HPS 100W | 130 |   |   |
| 21-D | Solar Tract Rd | 9 | HPS 100W | 130 |   |   |
| 22-A | Heron Reach Blvd | 16 | LED | 54 |   |   |
| 22-A | Egret Landing Dr | 13 | LED | 54 |   |   |
| 22-A | Spoonbill Ct | 12 | LED | 54 |   |   |
| 22-B | Wood Stork Way | 9 | LED | 54 |   |   |
| 22-B | Limpkin Ln | 13 | LED | 54 |   |   |
| 22-B | Bittern Ct | 10 | LED | 54 |   |   |
| 22-C | Town Center Ave | 22 | LED | 110 |   |   |
| 22-D | Roseate Run | 13 | LED | 54 |   |   |
| 22-D | Ibis Crossing | 12 | LED | 54 |   |   |
| 22-E | Commerce Park Dr | 37 | HPS 250W | 300 |   |   |

## transformer\_inventory.xlsx

[Open the file](inputs/transformer_inventory.xlsx) · Excel workbook, 18 KB

**Sheet: TRANSFORMERS**

| Distribution transformer inventory - District-owned units |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rev. 07/02/2026 C. Burton. Losses from the manufacturer test sheet for the unit or its purchase lot. |   |   |   |   |   |   |   |   |   |   |
| Transformer ID | Line section | Feeder (normal) | kVA | Phase | Mount | Date energized | Status | No-load loss, W | Load loss at rated kVA, W | Remarks |
| T11101 | 11-A | 11 | 50 | 1 | OH | 2001-03-20 | ENERGIZED | 165 | 590 |   |
| T11104 | 11-A | 11 | 50 | 1 | OH | 2001-07-20 | ENERGIZED | 165 | 590 |   |
| T11105 | 11-A | 11 | 50 | 1 | OH | 2007-03-04 | ENERGIZED | 165 | 590 |   |
| T11106 | 11-A | 11 | 37.5 | 1 | OH | 2001-05-03 | ENERGIZED | 135 | 470 |   |
| T11108 | 11-A | 11 | 25 | 1 | OH | 2003-12-15 | ENERGIZED | 100 | 340 |   |
| T11111 | 11-A | 11 | 25 | 1 | OH | 2000-03-12 | ENERGIZED | 100 | 340 |   |
| T11113 | 11-A | 11 | 37.5 | 1 | OH | 2008-05-05 | ENERGIZED | 135 | 470 |   |
| T11115 | 11-A | 11 | 25 | 1 | OH | 2005-08-11 | ENERGIZED | 100 | 340 |   |
| T11118 | 11-A | 11 | 25 | 1 | OH | 2002-02-19 | ENERGIZED | 100 | 340 |   |
| T11120 | 11-A | 11 | 37.5 | 1 | OH | 2008-05-06 | ENERGIZED | 135 | 470 |   |
| T11123 | 11-A | 11 | 50 | 1 | OH | 2007-08-20 | ENERGIZED | 165 | 590 |   |
| T11124 | 11-A | 11 | 37.5 | 1 | OH | 2007-06-30 | ENERGIZED | 135 | 470 |   |
| T11126 | 11-A | 11 | 50 | 1 | OH | 2003-06-30 | ENERGIZED | 165 | 590 |   |
| T11127 | 11-A | 11 | 25 | 1 | OH | 2003-07-01 | ENERGIZED | 100 | 340 |   |
| T11129 | 11-A | 11 | 37.5 | 1 | OH | 2001-07-23 | ENERGIZED | 135 | 470 |   |
| T11131 | 11-A | 11 | 50 | 1 | OH | 2003-08-09 | ENERGIZED | 165 | 590 |   |
| T11134 | 11-A | 11 | 37.5 | 1 | OH | 1997-02-15 | ENERGIZED | 135 | 470 |   |
| T11137 | 11-A | 11 | 25 | 1 | OH | 1998-09-18 | ENERGIZED | 100 | 340 |   |
| T11140 | 11-A | 11 | 25 | 1 | OH | 2003-10-14 | ENERGIZED | 100 | 340 |   |
| T11143 | 11-B | 11 | 37.5 | 1 | OH | 1993-07-06 | ENERGIZED | 135 | 470 |   |
| T11146 | 11-B | 11 | 25 | 1 | OH | 2000-07-24 | ENERGIZED | 100 | 340 |   |
| T11148 | 11-B | 11 | 37.5 | 1 | OH | 1990-03-17 | ENERGIZED | 135 | 470 |   |
| T11151 | 11-B | 11 | 37.5 | 1 | OH | 1994-05-26 | ENERGIZED | 135 | 470 |   |
| T11154 | 11-B | 11 | 50 | 1 | OH | 1993-03-25 | ENERGIZED | 165 | 590 |   |
| T11157 | 11-B | 11 | 37.5 | 1 | OH | 1990-05-09 | ENERGIZED | 135 | 470 |   |
| T11159 | 11-B | 11 | 37.5 | 1 | OH | 1993-02-17 | ENERGIZED | 135 | 470 |   |
| T11161 | 11-B | 11 | 25 | 1 | OH | 1998-06-22 | ENERGIZED | 100 | 340 |   |
| T11164 | 11-B | 11 | 25 | 1 | OH | 2000-01-18 | ENERGIZED | 100 | 340 |   |
| T11167 | 11-B | 11 | 37.5 | 1 | OH | 1992-02-29 | ENERGIZED | 135 | 470 |   |
| T11169 | 11-B | 11 | 50 | 1 | OH | 1996-03-28 | ENERGIZED | 165 | 590 |   |
| T11171 | 11-B | 11 | 25 | 1 | OH | 1996-07-08 | ENERGIZED | 100 | 340 |   |
| T11173 | 11-B | 11 | 37.5 | 1 | OH | 2006-02-14 | ENERGIZED | 135 | 470 |   |
| T11174 | 11-B | 11 | 37.5 | 1 | OH | 1994-07-23 | ENERGIZED | 135 | 470 |   |
| T11175 | 11-B | 11 | 25 | 1 | OH | 1998-09-01 | ENERGIZED | 100 | 340 |   |
| T11178 | 11-B | 11 | 37.5 | 1 | OH | 1997-12-07 | ENERGIZED | 135 | 470 |   |
| T11180 | 11-B | 11 | 37.5 | 1 | OH | 1991-02-14 | ENERGIZED | 135 | 470 |   |
| T11182 | 11-B | 11 | 50 | 1 | OH | 2001-04-23 | ENERGIZED | 165 | 590 |   |
| T11185 | 11-B | 11 | 50 | 1 | OH | 1996-06-18 | ENERGIZED | 165 | 590 |   |
| T11188 | 11-B | 11 | 25 | 1 | OH | 2000-07-22 | ENERGIZED | 100 | 340 |   |
| T11189 | 11-B | 11 | 25 | 1 | OH | 1996-01-09 | ENERGIZED | 100 | 340 |   |
| T11190 | 11-B | 11 | 37.5 | 1 | OH | 1997-11-16 | ENERGIZED | 135 | 470 |   |
| T11193 | 11-B | 11 | 37.5 | 1 | OH | 1989-11-09 | ENERGIZED | 135 | 470 |   |
| T11195 | 11-B | 11 | 37.5 | 1 | OH | 1990-11-22 | ENERGIZED | 135 | 470 |   |
| T11196 | 11-B | 11 | 37.5 | 1 | OH | 1996-08-25 | ENERGIZED | 135 | 470 |   |
| T11197 | 11-B | 11 | 37.5 | 1 | OH | 1995-08-13 | ENERGIZED | 135 | 470 |   |
| T11198 | 11-B | 11 | 50 | 1 | OH | 2004-06-24 | ENERGIZED | 165 | 590 |   |
| T11201 | 11-B | 11 | 50 | 1 | OH | 1999-11-25 | ENERGIZED | 165 | 590 |   |
| T11204 | 11-B | 11 | 50 | 1 | OH | 1992-06-08 | ENERGIZED | 165 | 590 |   |
| T11206 | 11-B | 11 | 25 | 1 | OH | 2003-05-19 | ENERGIZED | 100 | 340 |   |
| T11207 | 11-B | 11 | 37.5 | 1 | OH | 1991-01-12 | ENERGIZED | 135 | 470 |   |
| T11210 | 11-B | 11 | 25 | 1 | OH | 2005-08-05 | ENERGIZED | 100 | 340 |   |
| T11213 | 11-B | 11 | 50 | 1 | OH | 1992-03-24 | ENERGIZED | 165 | 590 |   |
| T11216 | 11-B | 11 | 50 | 1 | OH | 1991-02-14 | ENERGIZED | 165 | 590 |   |
| T11218 | 11-C | 11 | 50 | 1 | OH | 2002-10-24 | ENERGIZED | 165 | 590 |   |
| T11221 | 11-C | 11 | 50 | 1 | OH | 2008-02-27 | ENERGIZED | 165 | 590 |   |
| T11223 | 11-C | 11 | 50 | 1 | OH | 1999-11-04 | ENERGIZED | 165 | 590 |   |
| T11224 | 11-C | 11 | 50 | 1 | OH | 2005-09-01 | ENERGIZED | 165 | 590 |   |

… (206 more rows in the original file)

**Sheet: LINE SECTIONS**

| Line section | Normal feeder | Area served |
|---|---|---|
| 11-A | 11 | Bullfrog Creek Rd north of Symmes |
| 11-B | 11 | Old Landing neighborhood |
| 11-C | 11 | Kumquat Grove / Riverview Dr |
| 11-D | 11 | US-41 commercial strip |
| 12-A | 12 | Industrial Way |
| 12-B | 12 | Cold Storage Row / Pendola Pt Rd |
| 12-C | 12 | Harbor frontage |
| 21-A | 21 | Landing Village east |
| 21-B | 21 | Landing Village west |
| 21-C | 21 | Big Bend Rd mixed use |
| 21-D | 21 | School / solar tract |
| 22-A | 22 | Heron Reach Phase 1 |
| 22-B | 22 | Heron Reach Phase 2 |
| 22-C | 22 | Landing Town Center |
| 22-D | 22 | Heron Reach Phase 3 |
| 22-E | 22 | Alafia Commerce Park |
