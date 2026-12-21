# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FT-26-07\_pilot\_plan\_rev1.docx

[Open the file](inputs/FT-26-07_pilot_plan_rev1.docx) · Word document, 40 KB

| **Document**    | FT-26-07, Rev 1, May 13, 2026                                                |
|-----------------|------------------------------------------------------------------------------|
| **Prepared by** | Jeanette Yoshida, Fleet Systems Analyst                                      |
| **Approved by** | Harold Burton, VP Live Operations; Reggie Payne, Feed Transportation Manager |
| **Site**        | Jonesboro feed mill, 24 bulk feed trucks (22 on routes each day, 2 spares)   |

#### 1. Purpose

Find out whether the Waymark system makes feed delivery more efficient on our roads and farms, and whether it should go on all 24 trucks. Today dispatch has no live view of a truck after it leaves the scale, and drivers find farms from paper maps and memory.

#### 2. What is on the pilot trucks

- GPS tracking unit that reports position once a minute over the cellular network. With no signal it stores positions and sends them later.

- Two of the eight trucks, 412 and 417, have a dual-mode modem that switches to satellite when cellular drops.

- In-cab tablet with truck-legal turn-by-turn navigation to the farm gate. It routes for 80,000 lb and avoids posted bridges.

- Farm geofences that stamp arrival and departure without the driver touching anything.

- In-cab alert after 5 minutes of idling.

#### 3. Trucks and dates

| **Group**      | **Trucks**                             |
|----------------|----------------------------------------|
| Pilot (8)      | 403, 407, 408, 412, 413, 415, 417, 418 |
| Comparison (8) | 402, 405, 409, 410, 414, 416, 420, 422 |
| Spares         | 425, 426 (no unit; in neither group)   |

| **Period**           | **Dates (2026)**       | **Use**                                               |
|----------------------|------------------------|-------------------------------------------------------|
| Baseline             | May 18 to June 26      | Both groups run as they do now                        |
| Install and training | June 29 to July 10     | Left out of all results                               |
| Pilot                | July 13 to September 4 | Pilot trucks use the system; comparison trucks do not |

Drivers stay with their trucks. Dispatch assigns loads the usual way, so the farm mix will differ between groups and between periods. The mill is closed May 25 and July 3.

#### 4. Measures and pass levels

|     | **Measure**                                                                                         | **Pass level**                |
|-----|-----------------------------------------------------------------------------------------------------|-------------------------------|
| A   | Out-of-route miles per load: odometer miles less the reference miles for that farm                  | Down 25% or more, net         |
| B   | Minutes over standard per load: scale out to scale in, less the standard minutes for that farm      | Down 5.0 minutes or more, net |
| C   | Idle hours per truck per day worked, from the weekly ECM downloads                                  | Down 20% or more, net         |
| D   | Live position reporting: positions received live as a share of positions expected, all pilot trucks | 95% or more                   |
| E   | Automatic farm stamps: loads with both arrival and departure stamped by geofence, all pilot loads   | 90% or more                   |
| F   | Simple payback for the recommended fleet setup                                                      | 15 months or less             |

#### 5. How the measures are worked

- Net change = (pilot group, pilot period less baseline) less (comparison group, pilot period less baseline). For a percentage, divide the net change by the pilot group's baseline value.

- A and B are plain averages over all loads in the group and period. C is total idle hours divided by total days worked.

- Out-of-route miles can be negative when a truck runs shorter than the truck-legal route. Keep those loads in.

- Split loads (two farms on one ticket) have no reference miles or standard minutes. Leave them out of A and B.

- Leave a load out of A if an odometer reading is missing or plainly mis-keyed, and out of B if a scale time is missing. It still counts in the other measure.

- Leave loads coded BD out of B. Loads coded FW stay in.

- Leave a truck-week out of C if the truck worked fewer than three days or there was no download.

- D and E include time when a unit was down.

#### 6. Values for the annual benefit

Supplied by Martha Garza, Cost Accounting, May 11, 2026, for fiscal 2027.

| **Item**                                            | **Value**           |
|-----------------------------------------------------|---------------------|
| Budgeted feed loads                                 | 21,000 per year     |
| Operating days                                      | 254 per year        |
| Route trucks working each day                       | 22                  |
| Running cost (fuel, tires, maintenance)             | \$0.97 per mile     |
| Driver cost, loaded                                 | \$31.40 per hour    |
| Share of driver time saved that Finance will credit | 50%                 |
| Idle fuel burn                                      | 0.8 gallon per hour |
| Diesel                                              | \$3.72 per gallon   |

Apply the net per-load changes in A and B to all budgeted loads, split loads included. Count the savings as measured, whether or not the measure reached its pass level.

Simple payback in months = one-time cost / (annual benefit less annual service fees) x 12. Waymark will quote the fleet after the pilot.

#### 7. Data

| **Source**           | **Kept by**           | **Notes**                                                                                                                                                                                                 |
|----------------------|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Feed load tickets    | Dispatch (Tuan Brown) | One row per ticket from the scale system. Odometer is keyed by the driver. STATUS: SHIP or VOID. DELAY: FW = waited at farm, BD = breakdown. FEED: STR starter, GRW grower, FIN finisher, WDR withdrawal. |
| Farm table           | Dispatch (Tuan Brown) | Reference miles, standard minutes and zone for each farm                                                                                                                                                  |
| ECM weekly downloads | Shop (Eric Jackson)   | Both groups. Idle excludes PTO time                                                                                                                                                                       |
| Waymark trip export  | Waymark portal        | Pilot trucks, pilot period. ref_no is our ticket number. pos_late = stored and sent later                                                                                                                 |
| Pilot log            | Dispatch (Tuan Brown) | Problems, fixes and driver comments                                                                                                                                                                       |

#### 8. Decision

After the pilot, Logistics Engineering reports the results and recommends one of three courses: equip the fleet as piloted, equip it with changes, or stop. Missing one pass level does not end the project by itself. The report should say what the miss means and what, if anything, would fix it.

## Waymark\_quote\_WM-Q-26-3187.pdf

[Open the file](inputs/Waymark_quote_WM-Q-26-3187.pdf) · PDF, 4 KB

```
Waymark Fleet Systems   Quote WM-Q-26-3187
Page 1
Waymark Fleet Systems
Memphis, Tennessee
Fleet Quote WM-Q-26-3187
Customer
Cache River Poultry, Inc., Feed Transportation, Jonesboro, AR
Attention
Reggie Payne, Feed Transportation Manager
Prepared by
Olivia Long, Account Manager, olong@waymarkfleet.com
Date
September 2, 2026. Prices good through October 16, 2026
Term
36 months from activation, then month to month at the same rate
Base system, 24 trucks, as piloted on cellular units
One-time item
Qty
Unit price
Amount
Tracking unit, tablet and cab mount
24
$690.00
$16,560.00
Installation, trucks not in the pilot
16
$165.00
$2,640.00
Interface to scale ticket system
1
$14,500.00
$14,500.00
Driver and dispatcher training, on site
1
$3,200.00
$3,200.00
Total one-time
$36,900.00
Monthly service
Qty
Per truck
Per month
Tracking, farm geofences, idle alerts
24
$42.00
$1,008.00
Truck-legal navigation
24
$24.00
$576.00
Total monthly
$1,584.00
Choices by truck
Choice
One-time, per truck
Monthly, per truck
Add dual-mode cellular and satellite modem
$460.00
$36.00
Leave off navigation
No change
Less $24.00
Dual-mode can be ordered for any number of trucks, with the base system or later at the same price. The price is in
addition to the base system.
Notes
- The eight pilot units are on loan. They stay in the trucks and convert to purchase at the unit price above, with no
installation charge. Dual-mode charges apply to trucks 412 and 417 if those modems are kept.
- Cellular units store up to 72 hours of positions when out of coverage and send them when signal returns.
Navigation runs from maps stored on the tablet and does not need a signal.
- Dual-mode needs a clear view of the sky. It reports once a minute, the same as cellular.
- The interface sends ticket number and farm number to the tablet at scale out, and returns arrival and departure
times to the ticket.
- Installation is four trucks per day, weekends available. Hardware ships four weeks after order.
- Hardware is under warranty for the 36-month term. Units cancelled before 36 months are billed for half of the
remaining service.
- Prices include freight and sales tax.
```

## ecm\_weekly\_downloads.xlsx

[Open the file](inputs/ecm_weekly_downloads.xlsx) · Excel workbook, 18 KB

**Sheet: ECM weekly**

| Cache River Poultry - Feed Transportation Shop |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ECM weekly downloads, GPS pilot and comparison trucks, weeks of 5/18/2026 to 8/31/2026 |   |   |   |   |   |   |   |   |   |
| Pulled Friday after last load. Idle Hrs = parked, engine on, PTO off. PTO Hrs = auger running. |   |   |   |   |   |   |   |   |   |
| Truck | Week of | Days worked | Miles | Engine Hrs | Drive Hrs | PTO Hrs | Idle Hrs | Gallons | Shop remark |
| 402 | 2026-05-18 | 5 | 1097 | 41.7 | 23.8 | 8.1 | 9.8 | 193.3 |   |
| 403 | 2026-05-18 | 5 | 1257 | 43.1 | 25.9 | 7.5 | 9.7 | 217.8 |   |
| 405 | 2026-05-18 | 4 | 1152 | 36.6 | 24.4 | 5.3 | 6.9 | 195.8 |   |
| 407 | 2026-05-18 | 4 | 1030 | 35.8 | 21.9 | 6.1 | 7.8 | 178.3 |   |
| 408 | 2026-05-18 | 5 | 1281 | 42.3 | 26.5 | 7.1 | 8.7 | 220.2 |   |
| 409 | 2026-05-18 | 5 | 1189 | 41.9 | 25.4 | 9.3 | 7.2 | 207.5 |   |
| 410 | 2026-05-18 | 5 | 1293 | 43.2 | 26.7 | 8.2 | 8.3 | 223.4 |   |
| 412 | 2026-05-18 | 5 | 1416 | 46.5 | 30.5 | 7.4 | 8.6 | 242 |   |
| 413 | 2026-05-18 | 5 | 1327 | 43.9 | 28 | 7.9 | 8 | 228.1 |   |
| 414 | 2026-05-18 | 5 | 1307 | 44.4 | 27.3 | 8.4 | 8.7 | 226.2 |   |
| 415 | 2026-05-18 | 5 | 1325 | 43.6 | 27.5 | 8.2 | 7.9 | 228.1 |   |
| 416 | 2026-05-18 | 5 | 1173 | 40.1 | 24.2 | 6.7 | 9.2 | 202.9 |   |
| 417 | 2026-05-18 | 5 | 1375 | 45.3 | 28.5 | 7 | 9.8 | 235.9 |   |
| 418 | 2026-05-18 | 5 | 1360 | 43.9 | 27.5 | 7.7 | 8.7 | 233.6 |   |
| 420 | 2026-05-18 | 5 | 1218 | 40.8 | 25.6 | 7.3 | 7.9 | 209.9 |   |
| 422 | 2026-05-18 | 5 | 1200 | 42.1 | 25.1 | 8.6 | 8.4 | 209.2 |   |
| 402 | 2026-05-25 | 4 | 976 | 33.8 | 20.4 | 5.9 | 7.5 | 169.2 |   |
| 403 | 2026-05-25 | 4 | 1008 | 34.3 | 20.8 | 5.6 | 7.9 | 174.2 |   |
| 405 | 2026-05-25 | 4 | 1089 | 36.2 | 23.2 | 5.8 | 7.2 | 186.7 |   |
| 407 | 2026-05-25 | 4 | 950 | 35.4 | 20.2 | 8 | 7.2 | 167.8 |   |
| 408 | 2026-05-25 | 4 | 1139 | 37.9 | 23.8 | 6.8 | 7.3 | 196.2 |   |
| 409 | 2026-05-25 | 4 | 1185 | 37.6 | 24.2 | 6.2 | 7.2 | 202.5 |   |
| 410 | 2026-05-25 | 4 | 936 | 34.1 | 20.1 | 6.8 | 7.2 | 163.9 |   |
| 412 | 2026-05-25 | 4 | 1115 | 36.4 | 23.4 | 5.2 | 7.8 | 190.5 |   |
| 413 | 2026-05-25 | 4 | 1150 | 38.8 | 25.1 | 7 | 6.7 | 197.7 |   |
| 414 | 2026-05-25 | 4 | 962 | 33.4 | 20.6 | 6.1 | 6.7 | 166.6 |   |
| 415 | 2026-05-25 | 4 | 1107 | 35.6 | 23.1 | 5.6 | 6.9 | 189.1 |   |
| 416 | 2026-05-25 | 4 | 1020 | 34.9 | 21.4 | 5.9 | 7.6 | 176.2 |   |
| 417 | 2026-05-25 | 4 | 1199 | 39.9 | 25.3 | 6.6 | 8 | 206 |   |
| 418 | 2026-05-25 | 4 | 1120 | 37.8 | 23.3 | 6.7 | 7.8 | 193.4 |   |
| 420 | 2026-05-25 | 4 | 1016 | 35.5 | 21.5 | 6.7 | 7.3 | 176.5 |   |
| 422 | 2026-05-25 | 4 | 1009 | 35.3 | 21.4 | 7.1 | 6.8 | 175.5 |   |
| 402 | 2026-06-01 | 5 | 1331 | 44 | 27.5 | 8.3 | 8.2 | 229.4 |   |
| 403 | 2026-06-01 | 5 | 1464 | 48.7 | 32 | 8.1 | 8.6 | 250.6 |   |
| 405 | 2026-06-01 | 5 | 1344 | 43.2 | 28.1 | 7.7 | 7.4 | 230 |   |
| 407 | 2026-06-01 | 5 | 1386 | 46.4 | 28.9 | 9 | 8.5 | 239.4 |   |
| 408 | 2026-06-01 | 5 | 1238 | 43.5 | 26.2 | 8.1 | 9.2 | 215.2 |   |
| 409 | 2026-06-01 | 5 | 1478 | 48.5 | 31.6 | 9.1 | 7.8 | 253.6 |   |
| 410 | 2026-06-01 | 5 | 1370 | 45.6 | 28.6 | 7 | 10 | 235.3 |   |
| 412 | 2026-06-01 | 5 | 1502 | 50 | 32.1 | 8.1 | 9.8 | 257.6 |   |
| 413 | 2026-06-01 | 5 | 1403 | 44.5 | 29.2 | 8.3 | 7 | 239.9 |   |
| 414 | 2026-06-01 | 5 | 1365 | 44 | 29 | 7.3 | 7.7 | 233 |   |
| 415 | 2026-06-01 | 5 | 1268 | 42.3 | 26.7 | 7.9 | 7.7 | 218.5 |   |
| 416 | 2026-06-01 | 5 | 1301 | 44.2 | 27.8 | 7.9 | 8.5 | 224.4 |   |
| 417 | 2026-06-01 | 5 | 1426 | 45 | 29.6 | 7.3 | 8.1 | 243 |   |
| 418 | 2026-06-01 | 5 | 1375 | 47 | 29.7 | 7.9 | 9.4 | 236.8 |   |
| 420 | 2026-06-01 | 5 | 1446 | 47.5 | 29.6 | 8.1 | 9.8 | 248.7 |   |
| 422 | 2026-06-01 | 5 | 1270 | 42.6 | 27 | 7.1 | 8.5 | 218.3 |   |
| 402 | 2026-06-08 | 5 | 1356 | 43.5 | 28.3 | 6.7 | 8.5 | 231.4 |   |
| 403 | 2026-06-08 | 5 | 1372 | 46.9 | 29.5 | 7.4 | 10 | 236.1 |   |
| 405 | 2026-06-08 | 5 | 1205 | 42.6 | 25.3 | 8 | 9.3 | 209.9 |   |
| 407 | 2026-06-08 | 5 | 1371 | 46.2 | 29.1 | 8.2 | 8.9 | 236.2 |   |
| 408 | 2026-06-08 | 5 | 1275 | 46.9 | 27.1 | 9.1 | 10.7 | 223.7 |   |
| 409 | 2026-06-08 | 5 |   |   |   |   |   |   | No download, data port damaged |
| 410 | 2026-06-08 | 4 | 1118 | 35.8 | 23.5 | 5.2 | 7.1 | 190.4 |   |
| 412 | 2026-06-08 | 5 | 1393 | 46.4 | 29.4 | 7.4 | 9.6 | 239.2 |   |

… (200 more rows in the original file)

## farm\_table.xlsx

[Open the file](inputs/farm_table.xlsx) · Excel workbook, 10 KB

**Sheet: Farm table**

| Cache River Poultry - Feed Delivery Farm Table |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Effective 04/06/2026. Origin: Jonesboro feed mill scale. Reference miles = shortest truck-legal route (80,000 lb), round trip. |   |   |   |   |   |   |   |   |
| Standard minutes = scale out to scale in, round trip, full load to one farm. |   |   |   |   |   |   |   |   |
| Farm no. | County | Zone | Houses | Gate lat | Gate long | Reference miles RT | Standard minutes RT | Road note |
| 1013 | Greene | 1 | 2 | 36.1041 | -90.6721 | 47 | 103 | Posted bridge on short route, 15 T |
| 1014 | Greene | 1 | 2 | 36.1422 | -90.5687 | 60 | 120 |   |
| 1020 | Lawrence | 3 | 8 | 36.0401 | -91.1337 | 69 | 132 | Posted bridge on short route, 15 T |
| 1023 | Randolph | 4 | 8 | 36.2989 | -91.1413 | 98 | 170 | Posted bridge on short route, 15 T |
| 1027 | Craighead | 1 | 2 | 35.747 | -90.7422 | 16 | 63 |   |
| 1029 | Craighead | 1 | 6 | 35.9364 | -90.6103 | 23 | 72 |   |
| 1030 | Clay | 3 | 2 | 36.3334 | -90.5155 | 92 | 162 |   |
| 1035 | Greene | 1 | 4 | 36.106 | -90.6712 | 45 | 101 |   |
| 1039 | Lawrence | 3 | 6 | 36.0507 | -91.1853 | 79 | 145 | Posted bridge on short route, 15 T |
| 1040 | Randolph | 4 | 4 | 36.3246 | -90.9428 | 93 | 163 |   |
| 1051 | Poinsett | 2 | 8 | 35.5364 | -90.6168 | 55 | 114 |   |
| 1053 | Jackson | 2 | 4 | 35.5243 | -91.2247 | 86 | 154 |   |
| 1073 | Craighead | 1 | 8 | 35.8445 | -90.5837 | 19 | 67 |   |
| 1081 | Craighead | 1 | 8 | 35.7916 | -90.5931 | 19 | 67 |   |
| 1084 | Greene | 1 | 4 | 36.1052 | -90.5279 | 51 | 109 |   |
| 1086 | Clay | 3 | 4 | 36.3467 | -90.5513 | 85 | 153 |   |
| 1088 | Lawrence | 3 | 4 | 36.071 | -91.0196 | 54 | 112 |   |
| 1089 | Sharp | 4 | 8 | 36.1676 | -91.49 | 122 | 201 |   |
| 1090 | Craighead | 1 | 8 | 35.8105 | -90.5105 | 31 | 82 |   |
| 1091 | Sharp | 4 | 4 | 36.2654 | -91.4564 | 123 | 202 |   |
| 1093 | Greene | 1 | 6 | 36.1619 | -90.6248 | 58 | 118 |   |
| 1095 | Jackson | 2 | 4 | 35.6137 | -91.2258 | 78 | 144 |   |
| 1121 | Craighead | 1 | 2 | 35.9207 | -90.7169 | 14 | 60 |   |
| 1123 | Jackson | 2 | 4 | 35.6462 | -91.1324 | 70 | 133 |   |
| 1127 | Craighead | 1 | 8 | 35.7598 | -90.5426 | 27 | 77 |   |
| 1128 | Craighead | 1 | 4 | 35.8726 | -90.4916 | 31 | 82 |   |
| 1136 | Craighead | 1 | 6 | 35.7304 | -90.8162 | 24 | 73 |   |
| 1144 | Sharp | 4 | 4 | 36.1587 | -91.4825 | 116 | 193 |   |
| 1150 | Greene | 1 | 4 | 36.1022 | -90.5074 | 55 | 114 |   |
| 1152 | Craighead | 1 | 6 | 35.7863 | -90.4978 | 32 | 84 |   |
| 1153 | Craighead | 1 | 4 | 35.9192 | -90.76 | 16 | 63 |   |
| 1158 | Greene | 1 | 2 | 36.1318 | -90.6709 | 49 | 106 |   |
| 1159 | Greene | 1 | 8 | 36.0821 | -90.656 | 41 | 95 |   |
| 1161 | Lawrence | 3 | 4 | 35.9762 | -91.0313 | 47 | 103 |   |
| 1163 | Craighead | 1 | 6 | 35.7522 | -90.5675 | 26 | 76 |   |
| 1166 | Craighead | 1 | 4 | 35.7944 | -90.5996 | 19 | 67 |   |
| 1168 | Craighead | 1 | 2 | 35.8774 | -90.8234 | 16 | 63 |   |
| 1176 | Clay | 3 | 4 | 36.3528 | -90.5446 | 87 | 155 |   |
| 1181 | Randolph | 4 | 8 | 36.2921 | -91.0457 | 86 | 154 |   |
| 1182 | Lawrence | 3 | 2 | 36.1075 | -91.0384 | 67 | 129 |   |
| 1184 | Jackson | 2 | 4 | 35.6264 | -91.2102 | 81 | 148 |   |
| 1188 | Poinsett | 2 | 8 | 35.5648 | -90.8266 | 50 | 107 |   |
| 1193 | Clay | 3 | 6 | 36.3114 | -90.5688 | 88 | 157 |   |
| 1201 | Poinsett | 2 | 4 | 35.5944 | -90.7669 | 44 | 99 |   |
| 1206 | Greene | 1 | 8 | 36.162 | -90.5986 | 59 | 119 |   |
| 1209 | Randolph | 4 | 2 | 36.3534 | -90.9553 | 92 | 162 |   |
| 1213 | Poinsett | 2 | 4 | 35.5897 | -90.7546 | 42 | 97 |   |
| 1217 | Greene | 1 | 8 | 36.1685 | -90.6344 | 60 | 120 |   |
| 1219 | Randolph | 4 | 2 | 36.3808 | -91.094 | 107 | 182 |   |
| 1224 | Lawrence | 3 | 4 | 36.082 | -91.0051 | 57 | 116 |   |
| 1226 | Poinsett | 2 | 2 | 35.6197 | -90.668 | 38 | 92 |   |
| 1228 | Craighead | 1 | 2 | 35.8704 | -90.5411 | 26 | 76 |   |
| 1233 | Randolph | 4 | 6 | 36.3982 | -91.148 | 115 | 192 |   |
| 1234 | Lawrence | 3 | 4 | 36.1186 | -91.1372 | 73 | 137 |   |
| 1239 | Greene | 1 | 2 | 36.0656 | -90.4701 | 55 | 114 |   |
| 1264 | Randolph | 4 | 4 | 36.4038 | -91.0152 | 106 | 180 |   |

… (35 more rows in the original file)

## feed\_load\_tickets\_2026-05-18\_2026-09-04.csv

[Open the file](inputs/feed_load_tickets_2026-05-18_2026-09-04.csv) · CSV table, 347 KB

| TICKET | SHIP\_DATE | TRUCK | DRIVER | FARM | FARM2 | FEED | NET\_TONS | SCALE\_OUT | SCALE\_IN | ODO\_OUT | ODO\_IN | DELAY | STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 618241 | 05/18/2026 | 420 | 2821 | 1316 |   | FIN | 23.24 | 04:48 | 07:32 | 471575 | 471671 |   | SHIP |
| 618242 | 05/18/2026 | 402 | 2449 | 1206 |   | GRW | 24.48 | 04:57 | 06:58 | 396013 | 396073 |   | SHIP |
| 618243 | 05/18/2026 | 418 | 2377 | 1093 |   | GRW | 24.90 | 05:08 | 07:16 | 450832 | 450893 |   | SHIP |
| 618244 | 05/18/2026 | 413 | 2524 | 1291 |   | FIN | 24.31 | 05:10 | 08:21 | 235739 | 235860 |   | SHIP |
| 618245 | 05/18/2026 | 410 | 2659 | 1217 |   | GRW | 22.64 | 05:10 | 07:35 | 375750 | 375824 |   | SHIP |
| 618246 | 05/18/2026 | 417 | 2929 | 1039 |   | GRW | 23.14 | 05:11 | 07:55 | 206197 | 206282 |   | SHIP |
| 618247 | 05/18/2026 | 407 | 2667 | 1184 |   | STR | 24.15 | 05:14 | 07:48 | 169500 | 169583 |   | SHIP |
| 618248 | 05/18/2026 | 405 | 2114 | 1382 |   | STR | 24.90 | 05:20 | 08:02 | 488081 | 488164 |   | SHIP |
| 618249 | 05/18/2026 | 409 | 2153 | 1365 |   | STR | 24.27 | 05:21 | 07:38 | 490854 | 490926 |   | SHIP |
| 618250 | 05/18/2026 | 403 | 2233 | 1375 |   | GRW | 22.94 | 05:23 | 07:55 | 404590 | 404639 | FW | SHIP |
| 618251 | 05/18/2026 | 414 | 2121 | 1051 |   | WDR | 22.03 | 05:28 | 07:42 | 477855 | 477918 |   | SHIP |
| 618252 | 05/18/2026 | 412 | 2438 | 1090 |   | FIN | 23.57 | 05:32 | 06:56 | 441884 | 441917 |   | SHIP |
| 618253 | 05/18/2026 | 408 | 2619 | 1300 |   | GRW | 23.78 | 05:33 | 08:07 | 255369 | 255449 |   | SHIP |
| 618254 | 05/18/2026 | 416 | 2593 | 1375 |   | FIN | 22.95 | 05:34 | 07:12 | 159411 | 159452 |   | SHIP |
| 618255 | 05/18/2026 | 415 | 2405 | 1294 |   | WDR | 23.90 | 05:37 | 07:56 | 426293 | 426370 |   | SHIP |
| 618256 | 05/18/2026 | 422 | 2736 | 1269 |   | FIN | 23.03 | 05:39 | 07:25 | 228329 | 228378 |   | SHIP |
| 618257 | 05/18/2026 | 412 | 2438 | 1309 |   | WDR | 23.40 | 07:19 | 10:03 | 441917 | 442008 |   | SHIP |
| 618258 | 05/18/2026 | 402 | 2449 | 1201 |   | FIN | 22.84 | 07:37 | 09:32 | 396073 | 396120 |   | SHIP |
| 618259 | 05/18/2026 | 416 | 2593 | 1144 | 1089 | FIN | 23.83 | 07:41 | 11:44 | 159453 | 159582 |   | SHIP |
| 618260 | 05/18/2026 | 418 | 2377 | 1163 |   | GRW | 23.09 | 07:42 | 09:09 | 450893 | 450920 |   | SHIP |
| 618261 | 05/18/2026 | 422 | 2736 | 1128 |   | FIN | 23.02 | 08:02 | 09:24 | 228379 | 228411 |   | SHIP |
| 618262 | 05/18/2026 | 409 | 2153 | 1127 |   | GRW | 23.76 | 08:04 | 09:25 | 490927 | 490955 |   | SHIP |
| 618263 | 05/18/2026 | 410 | 2659 | 1081 |   | GRW | 22.85 | 08:06 | 09:20 | 375824 | 375849 |   | SHIP |
| 618264 | 05/18/2026 | 414 | 2121 | 1027 |   | GRW | 23.79 | 08:08 | 09:18 | 477918 | 477935 |   | SHIP |
| 618265 | 05/18/2026 | 420 | 2821 | 1381 |   | GRW | 23.61 | 08:10 | 10:56 | 471672 | 471777 |   | SHIP |
| 618266 | 05/18/2026 | 407 | 2667 | 1053 |   | GRW | 21.96 | 08:18 | 11:01 | 169584 | 169671 |   | SHIP |
| 618267 | 05/18/2026 | 415 | 2405 | 1309 |   | FIN | 24.84 | 08:19 | 10:56 | 426370 | 426455 |   | SHIP |
| 618268 | 05/18/2026 | 417 | 2929 | 1224 |   | FIN | 22.75 | 08:19 | 10:28 | 206282 | 206341 |   | SHIP |
| 618269 | 05/18/2026 | 403 | 2233 | 1374 |   | GRW | 22.83 | 08:33 | 11:35 | 404640 | 404730 | FW | SHIP |
| 618270 | 05/18/2026 | 405 | 2114 | 1184 |   | GRW | 22.52 | 08:34 | 11:23 | 488165 | 488263 |   | SHIP |
| 618271 | 05/18/2026 | 408 | 2619 | 1378 |   | STR | 24.33 | 08:39 | 11:13 | 255449 | 255533 |   | SHIP |
| 618272 | 05/18/2026 | 413 | 2524 | 1294 |   | FIN | 23.05 | 08:59 | 11:31 | 235861 | 235934 |   | SHIP |
| 618273 | 05/18/2026 | 418 | 2377 | 1289 |   | STR | 24.69 | 09:31 | 11:20 | 450921 | 450969 |   | SHIP |
| 618274 | 05/18/2026 | 410 | 2659 | 1159 |   | GRW | 23.35 | 09:49 | 11:28 | 375849 | 375891 |   | SHIP |
| 618275 | 05/18/2026 | 422 | 2736 | 1051 |   | GRW | 23.10 | 09:49 | 12:01 | 228411 | 228483 |   | SHIP |
| 618276 | 05/18/2026 | 414 | 2121 | 1089 |   | GRW | 24.11 | 09:53 | 13:26 | 477935 | 478069 |   | SHIP |
| 618277 | 05/18/2026 | 409 | 2153 | 1188 |   | STR | 22.69 | 09:58 | 11:53 | 490955 | 491006 |   | SHIP |
| 618278 | 05/18/2026 | 402 | 2449 | 1365 |   | GRW | 23.09 | 10:06 | 12:20 | 396121 | 396190 |   | SHIP |
| 618279 | 05/18/2026 | 412 | 2438 | 1316 |   | GRW | 22.53 | 10:30 | 13:25 | 442009 | 442103 |   | SHIP |
| 618280 | 05/18/2026 | 417 | 2929 | 1089 |   | FIN | 23.79 | 10:56 | 14:16 | 206342 | 206466 |   | SHIP |
| 618281 | 05/18/2026 | 415 | 2405 | 1152 |   | STR | 23.70 | 11:34 | 13:15 | 426455 | 426496 |   | SHIP |
| 618282 | 05/18/2026 | 420 | 2821 | 1321 |   | FIN | 23.37 | 11:35 | 14:17 | 471777 | 471873 |   | SHIP |
| 618283 | 05/18/2026 | 407 | 2667 | 1289 |   | FIN | 24.12 | 11:38 | 13:19 | 169671 | 169715 |   | SHIP |
| 618284 | 05/18/2026 | 408 | 2619 | 1023 |   | WDR | 23.36 | 11:49 | 14:27 | 255533 | 255623 |   | SHIP |
| 618285 | 05/18/2026 | 413 | 2524 | 1023 |   | FIN | 24.20 | 11:55 | 14:35 | 235934 | 236026 |   | SHIP |
| 618286 | 05/18/2026 | 418 | 2377 | 1136 |   | GRW | 23.44 | 11:55 | 13:25 | 450969 | 450995 |   | SHIP |
| 618287 | 05/18/2026 | 405 | 2114 | 1020 |   | GRW | 24.69 | 12:00 | 14:09 | 488263 | 488332 |   | SHIP |
| 618288 | 05/18/2026 | 410 | 2659 | 1020 |   | GRW | 24.49 | 12:04 | 14:25 | 375892 | 375966 |   | SHIP |
| 618289 | 05/18/2026 | 403 | 2233 | 1354 |   | WDR | 23.77 | 12:06 | 15:20 | 404731 | 404838 |   | SHIP |
| 618290 | 05/18/2026 | 416 | 2593 | 1152 |   | GRW | 23.27 | 12:15 | 13:46 | 159583 | 159616 |   | SHIP |
| 618291 | 05/18/2026 | 409 | 2153 | 1084 |   | FIN | 23.19 | 12:23 | 14:18 | 491006 | 491062 |   | SHIP |
| 618292 | 05/18/2026 | 422 | 2736 | 1089 |   | FIN | 23.59 | 12:33 | 15:39 | 228483 | 228607 |   | SHIP |
| 618293 | 05/18/2026 | 402 | 2449 | 1027 |   | STR | 23.17 | 12:49 | 14:15 | 396191 | 396212 | FW | SHIP |
| 618294 | 05/18/2026 | 415 | 2405 | 1088 |   | GRW | 24.47 | 13:47 | 15:49 | 426496 | 426551 |   | SHIP |
| 618295 | 05/18/2026 | 412 | 2438 | 1296 |   | WDR | 23.51 | 13:48 | 16:36 | 442103 | 442202 |   | SHIP |
| 618296 | 05/18/2026 | 414 | 2121 | 1023 |   | STR | 24.41 | 13:51 | 16:40 | 478069 | 478172 |   | SHIP |
| 618297 | 05/18/2026 | 418 | 2377 | 1291 |   | FIN | 23.46 | 13:54 | 18:07 | 450996 | 451141 |   | SHIP |
| 618298 | 05/18/2026 | 407 | 2667 | 1159 | 1369 | FIN | 24.21 | 13:58 | 16:42 | 169715 | 169776 | FW | SHIP |
| 618299 | 05/18/2026 | 416 | 2593 | 1300 |   | WDR | 24.25 | 14:11 | 16:42 | 159617 | 159705 |   | SHIP |

… (4,673 more rows in the original file)

## gps\_pilot\_log.docx

[Open the file](inputs/gps_pilot_log.docx) · Word document, 38 KB

Kept by Tuan Brown, Feed Dispatch Supervisor

| **Date** | **Truck**     | **Entry**                                                                                                                                                                                                                |
|----------|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7/6      | All 8         | Units and tablets in. Waymark trainer here Tuesday and Wednesday.                                                                                                                                                        |
| 7/10     | All 8         | Every driver has run at least two loads with navigation.                                                                                                                                                                 |
| 7/13     | All 8         | Pilot starts. All eight showing on the map at 5:30.                                                                                                                                                                      |
| 7/16     | 413           | Driver says he knows the farms and only starts navigation for ones he has not been to. Asked him to run it every load.                                                                                                   |
| 7/21     | 403, 407, 418 | Trucks drop off the map in the hills in Randolph and Sharp counties, then the trail fills in on the way back. 412 and 417 stay on.                                                                                       |
| 7/23     | 408           | Driver reported navigation taking him the long way to farm 1023. Short way has a bridge posted 15 tons. Navigation is right. Same thing at 1013, 1020 and 1039. Some of our trucks have been using those bridges loaded. |
| 7/27     | Several       | No arrival stamps at 1084, 1144 or 1150 since we started. Pins were set on the mailing address, not the gate.                                                                                                            |
| 7/29     |               | Pins moved to the gate at all three. Stamps working.                                                                                                                                                                     |
| 8/3      | 415           | Unit dead at start of shift. No tracking or navigation.                                                                                                                                                                  |
| 8/6      | 415           | Shop found a blown fuse and a pinched wire. Unit back on for first load.                                                                                                                                                 |
| 8/7      | 418           | Lost power on the first load and sat on the shoulder a while. Limped through two more. Shop says turbo.                                                                                                                  |
| 8/10     | 418           | In the shop. Driver on spare 426 until it is fixed. No unit in 426.                                                                                                                                                      |
| 8/12     | Several       | Complaints about the idle alert with the heat. Told drivers it stays at 5 minutes.                                                                                                                                       |
| 8/19     |               | Farm called out of feed. Could see which truck was closest to the mill and moved the load up without calling around.                                                                                                     |
| 8/24     | 418           | Back in service with its unit.                                                                                                                                                                                           |
| 8/25     | 413           | Still not starting navigation most loads. Talked to him again.                                                                                                                                                           |
| 9/1      |               | Navigation keeps working with no signal. Maps are stored on the tablet. Only the live position drops.                                                                                                                    |
| 9/4      | All 8         | Last day of pilot. Units stay in and on until there is a decision.                                                                                                                                                       |

#### Driver comments, collected September 3

| **Truck** | **Comment**                                                                                 |
|-----------|---------------------------------------------------------------------------------------------|
| 403       | Good for night and fog. Gate pins save backing out of the wrong drive.                      |
| 407       | Like it. Would want it in the spares too.                                                   |
| 408       | Trust it now that I know why it goes around the bridges.                                    |
| 412       | No problems. Never lost signal that I could tell.                                           |
| 413       | Do not need it for farms I have hauled to for 14 years. Tablet is in the way of the mirror. |
| 415       | Fine after they fixed the wiring.                                                           |
| 417       | Dispatch calls me a lot less.                                                               |
| 418       | Helps on new farms. Idle beeper is too loud.                                                |

## waymark\_trip\_export\_2026-07-13\_2026-09-04.csv

[Open the file](inputs/waymark_trip_export_2026-07-13_2026-09-04.csv) · CSV table, 77 KB

| unit | vehicle | modem | trip\_date | ref\_no | farm\_geofence | nav\_started | pos\_expected | pos\_live | pos\_late | geo\_arrive | geo\_depart | offroute\_alerts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WM-70210 | 403 | CELL | 2026-07-13 | 620536 | 1291 | Y | 200 | 169 | 29 | 06:15 | 06:53 | 2 |
| WM-70219 | 412 | DUAL | 2026-07-13 | 620537 | 1166 | Y | 71 | 69 | 2 | 05:11 | 05:50 | 2 |
| WM-70225 | 415 | CELL | 2026-07-13 | 620539 | 1289 | Y | 95 | 94 | 1 | 05:37 | 06:15 | 0 |
| WM-70213 | 407 | CELL | 2026-07-13 | 620540 | 1188 | Y | 114 | 113 | 1 | 05:47 | 06:22 | 1 |
| WM-70216 | 408 | CELL | 2026-07-13 | 620541 | 1081 | Y | 79 | 77 | 2 | 05:33 | 06:07 | 0 |
| WM-70222 | 413 | CELL | 2026-07-13 | 620544 | 1053 | Y | 169 | 169 | 0 | 06:20 | 06:59 | 1 |
| WM-70228 | 417 | DUAL | 2026-07-13 | 620547 | 1184 | Y | 139 | 137 | 2 | 06:31 | 07:13 | 1 |
| WM-70231 | 418 | CELL | 2026-07-13 | 620548 | 1176 | Y | 156 | 151 | 4 | 06:39 | 07:17 | 0 |
| WM-70219 | 412 | DUAL | 2026-07-13 | 620549 | 1233 | Y | 196 | 193 | 3 | 07:53 | 08:37 | 1 |
| WM-70216 | 408 | CELL | 2026-07-13 | 620551 | 1123 | Y | 138 | 131 | 7 | 07:54 | 08:37 | 0 |
| WM-70225 | 415 | CELL | 2026-07-13 | 620552 | 1217 | Y | 167 | 165 | 2 | 08:26 | 09:31 | 0 |
| WM-70213 | 407 | CELL | 2026-07-13 | 620554 | 1356 | Y | 162 | 158 | 4 | 08:35 | 09:07 | 1 |
| WM-70228 | 417 | DUAL | 2026-07-13 | 620558 | 1051 | Y | 128 | 125 | 3 | 09:22 | 10:04 | 2 |
| WM-70222 | 413 | CELL | 2026-07-13 | 620560 | 1291 | N | 191 | 177 | 12 | 09:56 | 10:34 | 0 |
| WM-70231 | 418 | CELL | 2026-07-13 | 620562 | 1321 | Y | 182 | 181 | 1 | 09:57 | 10:32 | 1 |
| WM-70210 | 403 | CELL | 2026-07-13 | 620563 | 1051 | Y | 126 | 121 | 5 | 09:33 | 10:19 | 1 |
| WM-70216 | 408 | CELL | 2026-07-13 | 620566 | 1089 | Y | 190 | 143 | 46 | 11:15 | 11:53 | 1 |
| WM-70219 | 412 | DUAL | 2026-07-13 | 620568 | 1289 | Y | 97 | 96 | 1 | 10:57 | 11:35 | 1 |
| WM-70213 | 407 | CELL | 2026-07-13 | 620570 | 1086 | Y | 155 | 155 | 0 | 11:35 | 12:16 | 0 |
| WM-70225 | 415 | CELL | 2026-07-13 | 620571 | 1093 | Y | 133 | 128 | 5 | 11:30 | 12:09 | 1 |
| WM-70228 | 417 | DUAL | 2026-07-13 | 620574 | 1188 | Y | 127 | 126 | 1 | 11:58 | 12:39 | 0 |
| WM-70210 | 403 | CELL | 2026-07-13 | 620576 | 1152 | Y | 88 | 86 | 2 | 11:49 | 12:25 | 0 |
| WM-70231 | 418 | CELL | 2026-07-13 | 620577 | 1084 | Y | 123 | 123 | 0 |   |   | 2 |
| WM-70222 | 413 | CELL | 2026-07-13 | 620579 | 1369 | Y | 119 | 115 | 3 | 13:04 | 13:38 | 0 |
| WM-70219 | 412 | DUAL | 2026-07-13 | 620580 | 1020 | Y | 126 | 123 | 3 | 13:19 | 13:54 | 0 |
| WM-70210 | 403 | CELL | 2026-07-13 | 620584 | 1158 | Y | 114 | 112 | 2 | 14:04 | 14:49 | 0 |
| WM-70225 | 415 | CELL | 2026-07-13 | 620585 | 1397 | Y | 150 | 144 | 6 | 14:21 | 14:58 | 1 |
| WM-70216 | 408 | CELL | 2026-07-13 | 620586 | 1228 | Y | 74 | 74 | 0 | 13:52 | 14:27 | 0 |
| WM-70213 | 407 | CELL | 2026-07-13 | 620587 | 1334 | Y | 79 | 77 | 2 | 14:00 | 14:35 | 0 |
| WM-70228 | 417 | DUAL | 2026-07-13 | 620588 | 1334 | Y | 69 | 67 | 2 | 13:59 | 14:39 | 0 |
| WM-70213 | 407 | CELL | 2026-07-14 | 620591 | 1233 | Y | 195 | 152 | 35 | 06:00 | 06:41 | 1 |
| WM-70219 | 412 | DUAL | 2026-07-14 | 620593 | 1333 | Y | 172 | 169 | 2 | 05:52 | 06:36 | 0 |
| WM-70231 | 418 | CELL | 2026-07-14 | 620595 | 1159 | Y | 112 | 112 | 0 | 05:36 | 06:16 | 1 |
| WM-70228 | 417 | DUAL | 2026-07-14 | 620596 | 1310 | N | 101 | 99 | 2 | 05:35 | 06:15 | 0 |
| WM-70225 | 415 | CELL | 2026-07-14 | 620598 | 1317 | Y | 204 | 154 | 44 | 06:35 | 07:12 | 1 |
| WM-70216 | 408 | CELL | 2026-07-14 | 620599 | 1193 | Y | 158 | 154 | 4 | 06:18 | 07:02 | 0 |
| WM-70222 | 413 | CELL | 2026-07-14 | 620600 | 1269 | Y | 111 | 109 | 2 | 05:54 | 06:35 | 1 |
| WM-70210 | 403 | CELL | 2026-07-14 | 620602 | 1269 | Y | 105 | 100 | 5 | 06:00 | 06:44 | 1 |
| WM-70231 | 418 | CELL | 2026-07-14 | 620608 | 1388 | Y | 142 | 137 | 5 | 08:13 | 08:52 | 0 |
| WM-70228 | 417 | DUAL | 2026-07-14 | 620609 | 1051 | Y | 105 | 101 | 4 | 07:57 | 08:31 | 0 |
| WM-70222 | 413 | CELL | 2026-07-14 | 620612 | 1310 | N | 101 | 101 | 0 | 08:11 | 08:45 | 0 |
| WM-70210 | 403 | CELL | 2026-07-14 | 620613 | 1081 | N | 95 | 90 | 5 | 08:16 | 08:57 | 0 |
| WM-70219 | 412 | DUAL | 2026-07-14 | 620615 | 1184 | N | 159 | 153 | 5 | 09:03 | 09:47 | 0 |
| WM-70216 | 408 | CELL | 2026-07-14 | 620617 | 1206 | Y | 130 | 127 | 3 | 09:06 | 09:50 | 0 |
| WM-70213 | 407 | CELL | 2026-07-14 | 620618 | 1159 | N | 102 | 100 | 2 | 09:10 | 09:53 | 0 |
| WM-70225 | 415 | CELL | 2026-07-14 | 620621 | 1365 | Y | 128 | 122 | 5 | 10:01 | 10:37 | 0 |
| WM-70228 | 417 | DUAL | 2026-07-14 | 620624 | 1181 | Y | 171 | 168 | 3 | 10:38 | 11:13 | 1 |
| WM-70222 | 413 | CELL | 2026-07-14 | 620627 | 1300 | N | 152 | 150 | 2 | 10:47 | 11:19 | 0 |
| WM-70210 | 403 | CELL | 2026-07-14 | 620628 | 1161 | Y | 106 | 105 | 1 | 10:33 | 11:11 | 0 |
| WM-70231 | 418 | CELL | 2026-07-14 | 620630 | 1291 | Y | 201 | 152 | 40 | 11:43 | 12:22 | 0 |
| WM-70216 | 408 | CELL | 2026-07-14 | 620632 | 1136 | Y | 68 | 66 | 2 | 11:10 | 11:47 | 0 |
| WM-70213 | 407 | CELL | 2026-07-14 | 620633 | 1176 | Y | 165 | 164 | 1 | 12:04 | 12:43 | 2 |
| WM-70219 | 412 | DUAL | 2026-07-14 | 620634 | 1081 | Y | 70 | 67 | 3 | 11:30 | 12:13 | 0 |
| WM-70225 | 415 | CELL | 2026-07-14 | 620638 | 1051 | Y | 139 | 135 | 4 | 12:44 | 13:23 | 0 |
| WM-70210 | 403 | CELL | 2026-07-14 | 620640 | 1376 | Y | 109 | 105 | 3 | 12:48 | 13:24 | 2 |
| WM-70216 | 408 | CELL | 2026-07-14 | 620641 | 1184 | N | 158 | 154 | 3 | 13:36 | 14:16 | 0 |
| WM-70228 | 417 | DUAL | 2026-07-14 | 620642 | 1289 | Y | 106 | 104 | 2 | 13:22 | 13:59 | 1 |
| WM-70219 | 412 | DUAL | 2026-07-14 | 620643 | 1397 | N | 139 | 137 | 2 | 13:42 | 14:23 | 0 |
| WM-70222 | 413 | CELL | 2026-07-14 | 620645 | 1369 | N | 116 | 112 | 4 | 13:36 | 14:20 | 0 |

… (1,130 more rows in the original file)
