# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ORQ-2026-0183\_OR-02\_Calculations.xlsx

[Open the file](output/ORQ-2026-0183_OR-02_Calculations.xlsx) · Excel workbook, 1.7 MB

**Sheet: Read me**

| Central Texas late deliveries: calculations behind the OR-02 |   |
|---|---|
| Ticket ORQ-2026-0183. Supports the problem definition dated 19 August 2026. |   |
| To trace a figure | Open "Figures", find the document section, and click the link in the last column. The numbered tabs are formulas on the "Log" tab. |
| Log tab | Columns A to T are the June and July move log, unchanged. Columns U to AQ (green headings) are formulas, one row per trip. |
| Other sources | Monthly figures, yard resources and standard hours are copied from the scorecard workbook. Rules are from OPS-114 rev. 6. Typed-in values are blue. |
| What counts as late | Arrived more than 30 minutes after window end. Own trucks. No arrival time: left out. National account count: any arrival after window end. |
| Which step held the load | Looks only at late deliveries. If loading started within 15 minutes of plan: road. Otherwise, whichever came last: machine released (machine) or truck free in the yard (truck). |
| Truck held for a machine | Minutes from the later of planned load time and truck free in the yard, to the machine being released. Only the truck that took the load is in the log. |
| Day before | The last business day before the delivery. Friday 3 July is treated as closed, so Monday 6 July looks back to Thursday 2 July. |
| What the log leaves out | Outside-haul trips (98 in the two months), machines customers collect themselves, orders changed after entry, first trucks sent elsewhere, and which national agreement a delivery falls under. |
| "If" figures | The "on-time if..." lines in tab 1 are arithmetic on what happened. They are not forecasts and take no account of knock-on effects. |
| Agreement with the scorecard | Tab 9 compares the log with the scorecard for June and July. Deliveries, pickups, on-time and 7 to 9 am share all agree. |
| Tabs | Figures; Inputs; 1 Yard by step; 2 Late codes; 3 Windows and accounts; 4 Machine readiness; 5 Trucks by day; 6 Pickups; 7 Monthly; 8 Truck request; 9 Log checks; Log |

**Sheet: Figures**

| Every figure in the OR-02, by section |   |   |   |
|---|---|---|---|
| Values are live links and are rounded the way the document shows them. Click the last column to go to the calculation. |   |   |   |
| OR-02 section | Figure | Value | Calculated in |
| 1. Problem statement | All yards: late | 492 | 1 Yard by step, cell D10 |
| 1. Problem statement | All yards: deliveries | 2543 | 1 Yard by step, cell C10 |
| 1. Problem statement | All yards: on-time | 0.8065 | 1 Yard by step, cell E10 |
| 1. Problem statement | On-time in 2025, weighted by deliveries | 0.9019 | 7 Monthly, cell B26 |
| 1. Problem statement | Scorecard goal, March 2027 | 0.92 | Inputs, cell B9 |
| 1. Problem statement | Share promised 7 to 9 am, 2025 | 0.3815 | 7 Monthly, cell B29 |
| 1. Problem statement | Share promised 7 to 9 am, June 2026 | 0.548 | 7 Monthly, cell B30 |
| 1. Problem statement | First Thing credits paid, June and July | 25800 | 3 Windows and accounts, cell B46 |
| 1. Problem statement | Outside haul cost, June and July | 31100 | 7 Monthly, cell B47 |
| 1. Problem statement | National account floor | 0.9 | Inputs, cell B10 |
| 1. Problem statement | National accounts on time, end of window | 0.7625 | 3 Windows and accounts, cell F14 |
| 2. Background | Six trucks, cost | 1272000 | 8 Truck request, cell B7 |
| 2. Background | Deliveries, July 2026 | 1239 | 7 Monthly, cell B34 |
| 2. Background | Deliveries, July 2025 | 1246 | 7 Monthly, cell B33 |
| 2. Background | On-time, July 2026 | 0.835 | 7 Monthly, cell B38 |
| 2. Background | On-time, July 2025 | 0.893 | 7 Monthly, cell B37 |
| 2. Background | Share promised 7 to 9 am, July 2026 | 0.511 | 7 Monthly, cell B31 |
| 2. Background | Share promised 7 to 9 am, July 2025 | 0.39 | 7 Monthly, cell B32 |
| 3. Current performance | Deliveries with no arrival time | 11 | 9 Log checks, cell B15 |
| 3. Current performance | Austin South: trucks | 10 | 1 Yard by step, cell B5 |
| 3. Current performance | Austin South: deliveries | 821 | 1 Yard by step, cell C5 |
| 3. Current performance | Austin South: on-time | 0.7881 | 1 Yard by step, cell E5 |
| 3. Current performance | Austin South: late | 174 | 1 Yard by step, cell D5 |
| 3. Current performance | Austin South: waited for machine | 167 | 1 Yard by step, cell F5 |
| 3. Current performance | Austin South: waited for truck | 7 | 1 Yard by step, cell I5 |
| 3. Current performance | Austin South: delayed on the road | 0 | 1 Yard by step, cell J5 |
| 3. Current performance | Round Rock: trucks | 8 | 1 Yard by step, cell B6 |
| 3. Current performance | Round Rock: deliveries | 618 | 1 Yard by step, cell C6 |
| 3. Current performance | Round Rock: on-time | 0.8285 | 1 Yard by step, cell E6 |
| 3. Current performance | Round Rock: late | 106 | 1 Yard by step, cell D6 |
| 3. Current performance | Round Rock: waited for machine | 102 | 1 Yard by step, cell F6 |
| 3. Current performance | Round Rock: waited for truck | 3 | 1 Yard by step, cell I6 |
| 3. Current performance | Round Rock: delayed on the road | 1 | 1 Yard by step, cell J6 |
| 3. Current performance | Cedar Park: trucks | 5 | 1 Yard by step, cell B7 |
| 3. Current performance | Cedar Park: deliveries | 372 | 1 Yard by step, cell C7 |
| 3. Current performance | Cedar Park: on-time | 0.8172 | 1 Yard by step, cell E7 |
| 3. Current performance | Cedar Park: late | 68 | 1 Yard by step, cell D7 |
| 3. Current performance | Cedar Park: waited for machine | 52 | 1 Yard by step, cell F7 |
| 3. Current performance | Cedar Park: waited for truck | 15 | 1 Yard by step, cell I7 |
| 3. Current performance | Cedar Park: delayed on the road | 1 | 1 Yard by step, cell J7 |
| 3. Current performance | Buda: trucks | 4 | 1 Yard by step, cell B8 |
| 3. Current performance | Buda: deliveries | 481 | 1 Yard by step, cell C8 |
| 3. Current performance | Buda: on-time | 0.7838 | 1 Yard by step, cell E8 |
| 3. Current performance | Buda: late | 104 | 1 Yard by step, cell D8 |
| 3. Current performance | Buda: waited for machine | 3 | 1 Yard by step, cell F8 |
| 3. Current performance | Buda: waited for truck | 101 | 1 Yard by step, cell I8 |
| 3. Current performance | Buda: delayed on the road | 0 | 1 Yard by step, cell J8 |
| 3. Current performance | Bastrop: trucks | 3 | 1 Yard by step, cell B9 |
| 3. Current performance | Bastrop: deliveries | 251 | 1 Yard by step, cell C9 |
| 3. Current performance | Bastrop: on-time | 0.8406 | 1 Yard by step, cell E9 |
| 3. Current performance | Bastrop: late | 40 | 1 Yard by step, cell D9 |
| 3. Current performance | Bastrop: waited for machine | 7 | 1 Yard by step, cell F9 |
| 3. Current performance | Bastrop: waited for truck | 33 | 1 Yard by step, cell I9 |
| 3. Current performance | Bastrop: delayed on the road | 0 | 1 Yard by step, cell J9 |
| 3. Current performance | All yards: trucks | 30 | 1 Yard by step, cell B10 |
| 3. Current performance | All yards: deliveries | 2543 | 1 Yard by step, cell C10 |
| 3. Current performance | All yards: on-time | 0.8065 | 1 Yard by step, cell E10 |

… (119 more rows in the original file)

**Sheet: Inputs**

| Inputs and counting rules |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue = typed in from the source named. Change one and the workbook recalculates. |   |   |   |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |   |   |   |
| Scorecard allowance after window end (min) | 30 | OPS-114 s.5 |   |   |   |   |   |   |   |
| Load counted as started on plan if within (min) | 15 | Analyst rule. Only 3 of the 492 late loads started less than 30 min after plan, so the result is not sensitive to it. |   |   |   |   |   |   |   |
| Next-day order cutoff (hour, 24h) | 15 | OPS-114 s.2 |   |   |   |   |   |   |   |
| Evening marker (hour, 24h) | 17 | Interviews: list time used in the 2024 evening-list trial; also "changes after 5:00 pm" |   |   |   |   |   |   |   |
| Scorecard goal, March 2027 | 0.92 | P. Zhou email 3 Aug 2026 and interview |   |   |   |   |   |   |   |
| National account floor, end of window | 0.9 | Z. Boudreaux interview (agreements not seen) |   |   |   |   |   |   |   |
| First Thing credit (\$) | 150 | OPS-114 s.3 |   |   |   |   |   |   |   |
| Working hours per tech per shift | 7 | Yard resources sheet |   |   |   |   |   |   |   |
| Driver duty limit (hours) | 12 | OPS-114 s.7 |   |   |   |   |   |   |   |
| Pickup standard (business days) | 2 | OPS-114 s.6 |   |   |   |   |   |   |   |
| Price per truck (\$) | 212000 | J. Alvarado email 31 Jul 2026 |   |   |   |   |   |   |   |
| Driver, loaded, per year (\$) | 78000 | V. Pena interview |   |   |   |   |   |   |   |
| 2026 capital left for district (\$) | 480000 | V. Pena email 31 Jul 2026 |   |   |   |   |   |   |   |
| Time utilization floor | 0.66 | V. Pena interview |   |   |   |   |   |   |   |
| Capital committee date | 2026-10-14 | V. Pena email |   |   |   |   |   |   |   |
| Truck lead time, low (weeks) | 14 | J. Alvarado email |   |   |   |   |   |   |   |
| Truck lead time, high (weeks) | 16 | J. Alvarado email |   |   |   |   |   |   |   |
| Yards closed | 2026-07-03 | Move log field notes |   |   |   |   |   |   |   |
| Memorial Day (assumed closed) | 2026-05-25 | Analyst assumption. Affects no delivery in the log. |   |   |   |   |   |   |   |
| Yards (from Yard resources sheet, as of 31 July 2026; request from J. Alvarado email) |   |   |   |   |   |   |   |   |   |
| Yard | Code | Name | Trucks | Driver start (hour) | Gate opens (hour) | Techs, days | Techs, swing | Trucks requested | Rent-ready spots |
| Austin South | ATS | Austin South | 10 | 5.5 | 5.5 | 3 | 2 | 3 | 34 |
| Round Rock | RRK | Round Rock | 8 | 5.5 | 5.5 | 2 | 2 | 2 | 28 |
| Cedar Park | CPK | Cedar Park | 5 | 5.5 | 5.5 | 1 | 1 | 0 | 14 |
| Buda | BUD | Buda | 4 | 5.5 | 5 | 2 | 1 | 1 | 22 |
| Bastrop | BAS | Bastrop | 3 | 6 | 6 | 1 | 1 | 0 | 16 |
| Ready-line standard hours per unit (shop time study, March 2026) |   |   |   |   |   |   |   |   |   |
| Class | Standard hours | Description |   |   |   |   |   |   |   |
| AER | 1.4 | Aerial lifts |   |   |   |   |   |   |   |
| EXC | 1.8 | Excavators, skid steers, loaders |   |   |   |   |   |   |   |
| THL | 1.6 | Telehandlers and forklifts |   |   |   |   |   |   |   |
| PWR | 0.8 | Generators, light towers, compressors |   |   |   |   |   |   |   |
| CMP | 0.5 | Compaction and small equipment |   |   |   |   |   |   |   |

**Sheet: 1 Yard by step**

| Late deliveries by yard and by the step that held the load |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Own trucks, June and July 2026, deliveries with an arrival time. Late = more than 30 minutes after window end. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yard | Trucks | Deliveries with arrival | Late | On time | Waited for machine | Waited for truck (machine ready by plan) | Waited for truck (machine also late) | Waited for truck, total | Held up on the road | Share waited for machine | Share waited for truck | Share of all late | Share of all deliveries |
| Austin South | 10 | 821 | 174 | 0.7881 | 167 | 4 | 3 | 7 | 0 | 0.9598 | 0.0402 | 0.3537 | 0.3228 |
| Round Rock | 8 | 618 | 106 | 0.8285 | 102 | 0 | 3 | 3 | 1 | 0.9623 | 0.0283 | 0.2154 | 0.243 |
| Cedar Park | 5 | 372 | 68 | 0.8172 | 52 | 9 | 6 | 15 | 1 | 0.7647 | 0.2206 | 0.1382 | 0.1463 |
| Buda | 4 | 481 | 104 | 0.7838 | 3 | 90 | 11 | 101 | 0 | 0.0288 | 0.9712 | 0.2114 | 0.1891 |
| Bastrop | 3 | 251 | 40 | 0.8406 | 7 | 29 | 4 | 33 | 0 | 0.175 | 0.825 | 0.0813 | 0.0987 |
| All yards | 30 | 2543 | 492 | 0.8065 | 331 | 132 | 27 | 159 | 2 | 0.6728 | 0.3232 | 1 | 1 |
| Check: steps add to late |   |   | OK |   |   |   |   |   |   |   |   |   |   |
| How the step is set: a load waits on whichever is later, the released machine or the free truck (OPS-114 s.4). Load started within 15 min of plan = the delay came afterwards, on the road. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Groups of yards |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Late | Waited for machine | Waited for truck | Share machine | Share truck |   |   |   |   |   |   |   |   |
| Austin South + Round Rock (5 of the 6 trucks asked for) | 280 | 269 | 10 | 0.9607 | 0.0357 |   |   |   |   |   |   |   |   |
| Austin South + Round Rock + Cedar Park | 348 | 321 | 25 | 0.9224 | 0.0718 |   |   |   |   |   |   |   |   |
| Buda + Bastrop | 144 | 10 | 134 | 0.0694 | 0.9306 |   |   |   |   |   |   |   |   |
| Gap to goal (arithmetic on June and July, not a forecast) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On-time deliveries | 2051 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late deliveries allowed at 92% | 203 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fewer late needed, two months | 289 |   |   |   |   |   |   |   |   |   |   |   |   |
| Working days in the log | 44 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late per working day | 11.1818 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late per working day allowed at 92% | 4.6136 |   |   |   |   |   |   |   |   |   |   |   |   |
| On-time if every late delivery that waited for a truck had been on time | 0.8691 |   |   |   |   |   |   |   |   |   |   |   |   |
| ... after removing those whose machine was too late anyway | 0.862 |   |   |   |   |   |   |   |   |   |   |   |   |
| On-time if every late delivery that waited for a machine had been on time | 0.9367 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late: waited for machine, and truck that came was also after planned load time | 230 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late: waited for machine, truck in yard by planned load time | 101 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late: waited for machine, and that truck came too late to make the window even with no machine wait | 200 |   |   |   |   |   |   |   |   |   |   |   |   |
| On-time if machines had been ready but trucks came exactly when recorded | 0.858 |   |   |   |   |   |   |   |   |   |   |   |   |
| Median delay to load start, late deliveries (min) | 155 |   |   |   |   |   |   |   |   |   |   |   |   |
| Late with load starting under 30 min after plan | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| The truck that came is the truck that finally took the load. The log does not show whether a first truck was sent elsewhere, so the last machine figures are a range (floor to ceiling). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Late codes**

| Dispatcher late codes against the recorded times |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Late code | All late | Waited for machine | Truck (machine ready by plan) | Truck (machine also late) | Road | Share waited for machine |
| TRK no truck | 260 | 137 | 107 | 16 | 0 | 0.5269 |
| UNR not ready | 129 | 120 | 5 | 4 | 0 | 0.9302 |
| TRF traffic | 43 | 29 | 9 | 3 | 2 | 0.6744 |
| CUS customer | 28 | 19 | 8 | 1 | 0 | 0.6786 |
| OTH other | 20 | 17 | 1 | 2 | 0 | 0.85 |
| No code entered | 12 | 9 | 2 | 1 | 0 | 0.75 |
| Total | 492 | 331 | 132 | 27 | 2 | 0.6728 |
| Codes entered | 480 |   |   |   |   |   |
| TRK share of codes entered | 0.5417 |   |   |   |   |   |
| TRK codes by yard |   |   |   |   |   |   |
| Yard | TRK codes | Waited for machine | Truck (machine ready by plan) | Truck (machine also late) | Road | Share waited for machine |
| Austin South | 80 | 74 | 3 | 3 | 0 | 0.925 |
| Round Rock | 36 | 33 | 0 | 3 | 0 | 0.9167 |
| Cedar Park | 36 | 26 | 6 | 4 | 0 | 0.7222 |
| Buda | 83 | 3 | 75 | 5 | 0 | 0.0361 |
| Bastrop | 25 | 1 | 23 | 1 | 0 | 0.04 |
| Traffic |   |   |   |   |   |   |
| TRF codes | 43 |   |   |   |   |   |
| TRF with loading started more than 15 min late | 41 |   |   |   |   |   |
| Median load start delay, TRF (min) | 167 |   |   |   |   |   |
| Yard | Median drive min per mile |   |   |   |   |   |
| Austin South | 2.1875 |   |   |   |   |   |
| Round Rock | 2.1768 |   |   |   |   |   |
| Cedar Park | 2.1875 |   |   |   |   |   |
| Buda | 2.2124 |   |   |   |   |   |
| Bastrop | 2.1827 |   |   |   |   |   |

**Sheet: 3 Windows and accounts**

| On time by window, account, class and month |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Own trucks, deliveries with an arrival time. |   |   |   |   |   |   |   |
| Window |   |   |   |   |   |   |   |
| Segment | Deliveries with arrival | Late: scorecard | On time: scorecard | Late: end of window | On time: end of window | Share of deliveries | Share of late |
| 7 to 9 am | 1346 | 413 | 0.6932 | 495 | 0.6322 | 0.5293 | 0.8394 |
| 9 to 11 am | 447 | 60 | 0.8658 | 86 | 0.8076 | 0.1758 | 0.122 |
| 11 am to 1 pm | 320 | 17 | 0.9469 | 32 | 0.9 | 0.1258 | 0.0346 |
| 1 to 3 pm | 291 | 2 | 0.9931 | 5 | 0.9828 | 0.1144 | 0.0041 |
| 3 to 5 pm | 139 | 0 | 1 | 1 | 0.9928 | 0.0547 | 0 |
| Account |   |   |   |   |   |   |   |
| Segment | Deliveries with arrival | Late: scorecard | On time: scorecard | Late: end of window | On time: end of window | Share of deliveries | Share of late |
| National accounts | 998 | 189 | 0.8106 | 237 | 0.7625 | 0.3924 | 0.3841 |
| Local | 1545 | 303 | 0.8039 | 382 | 0.7528 | 0.6076 | 0.6159 |
| All | 2543 | 492 | 0.8065 | 619 | 0.7566 | 1 | 1 |
| Month |   |   |   |   |   |   |   |
| Segment | Deliveries with arrival | Late: scorecard | On time: scorecard | Late: end of window | On time: end of window | Share of deliveries | Share of late |
| June | 1310 | 288 | 0.7802 | 348 | 0.7344 | 0.5151 | 0.5854 |
| July | 1233 | 204 | 0.8345 | 271 | 0.7802 | 0.4849 | 0.4146 |
| National, June | 500 | 116 | 0.768 | 141 | 0.718 | 0.1966 | 0.2358 |
| National, July | 498 | 73 | 0.8534 | 96 | 0.8072 | 0.1958 | 0.1484 |
| Class |   |   |   |   |   |   |   |
| Segment | Deliveries with arrival | Late: scorecard | On time: scorecard | Late: end of window | On time: end of window | Share of deliveries | Share of late |
| Aerial lifts | 798 | 201 | 0.7481 | 239 | 0.7005 | 0.3138 | 0.4085 |
| Excavators, skid steers, loaders | 618 | 145 | 0.7654 | 179 | 0.7104 | 0.243 | 0.2947 |
| Telehandlers and forklifts | 389 | 75 | 0.8072 | 102 | 0.7378 | 0.153 | 0.1524 |
| Generators, light towers, compressors | 451 | 43 | 0.9047 | 62 | 0.8625 | 0.1773 | 0.0874 |
| Compaction and small equipment | 287 | 28 | 0.9024 | 37 | 0.8711 | 0.1129 | 0.0569 |
| Order timing |   |   |   |   |   |   |   |
| Segment | Deliveries with arrival | Late: scorecard | On time: scorecard | Late: end of window | On time: end of window | Share of deliveries | Share of late |
| Ordered by 3 pm cutoff | 1872 | 325 | 0.8264 | 414 | 0.7788 | 0.7361 | 0.6606 |
| Ordered after 3 pm cutoff | 671 | 167 | 0.7511 | 205 | 0.6945 | 0.2639 | 0.3394 |
| 7 to 9 am, ordered by cutoff | 1029 | 268 | 0.7396 | 324 | 0.6851 | 0.4046 | 0.5447 |
| 7 to 9 am, ordered after cutoff | 317 | 145 | 0.5426 | 171 | 0.4606 | 0.1247 | 0.2947 |
| Other counts |   |   |   |   |   |   |   |
| All deliveries in log (incl. no arrival time) | 2554 |   |   |   |   |   |   |
| Ordered after cutoff, all deliveries | 675 |   |   |   |   |   |   |
| Share ordered after cutoff | 0.2643 |   |   |   |   |   |   |
| of which same-day orders | 120 |   |   |   |   |   |   |
| First Thing deliveries after 9:00 am | 495 |   |   |   |   |   |   |
| First Thing credits paid, Jun-Jul (\$) | 25800 |   |   |   |   |   |   |
| Credits paid (count) | 172 |   |   |   |   |   |   |
| Share of possible claims paid | 0.3475 |   |   |   |   |   |   |
| Exposure if every one were claimed (\$) | 74250 |   |   |   |   |   |   |
| Late share, ordered after cutoff | 0.2489 |   |   |   |   |   |   |
| Late share, ordered by cutoff | 0.1736 |   |   |   |   |   |   |

**Sheet: 4 Machine readiness**

| Machine readiness, truck waiting and shop work order |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Released by planned load time | Deliveries | Released by plan | Share | 7 to 9 am deliveries | Released by plan | Share | Late when released by plan | Late when not released by plan |
| Austin South | 822 | 569 | 0.6922 | 436 | 223 | 0.5115 | 0.007 | 0.6719 |
| Round Rock | 621 | 460 | 0.7407 | 321 | 179 | 0.5576 | 0.0022 | 0.6562 |
| Cedar Park | 373 | 285 | 0.7641 | 195 | 124 | 0.6359 | 0.0352 | 0.6591 |
| Buda | 485 | 454 | 0.9361 | 256 | 226 | 0.8828 | 0.2 | 0.4516 |
| Bastrop | 253 | 233 | 0.9209 | 145 | 127 | 0.8759 | 0.1255 | 0.55 |
| All yards | 2554 | 2001 | 0.7835 | 1353 | 879 | 0.6497 | 0.0673 | 0.6486 |
| By class | Deliveries | Released by plan | Share |   |   |   |   |   |
| Aerial lifts | 801 | 569 | 0.7104 |   |   |   |   |   |
| Excavators, skid steers, loaders | 622 | 450 | 0.7235 |   |   |   |   |   |
| Telehandlers and forklifts | 390 | 298 | 0.7641 |   |   |   |   |   |
| Generators, light towers, compressors | 452 | 411 | 0.9093 |   |   |   |   |   |
| Compaction and small equipment | 289 | 273 | 0.9446 |   |   |   |   |   |
| Trucks held at the dock for a machine (truck free, planned load time passed, machine not released) |   |   |   |   |   |   |   |   |
| Yard | Times | Hours | Average (min) | Hours per working day |   |   |   |   |
| Austin South | 249 | 289.883 | 69.8514 | 6.5883 |   |   |   |   |
| Round Rock | 158 | 190.733 | 72.4304 | 4.3348 |   |   |   |   |
| Cedar Park | 82 | 94.3 | 69 | 2.1432 |   |   |   |   |
| Buda | 18 | 14.3667 | 47.8889 | 0.3265 |   |   |   |   |
| Bastrop | 16 | 8.7167 | 32.6875 | 0.1981 |   |   |   |   |
| All yards | 523 | 598 | 68.6042 | 13.5909 |   |   |   |   |
| Median wait (min) | 61 |   |   |   |   |   |   |   |
| Counts only the truck that finally took the load. Trucks sent elsewhere first are not in the log, so this is a minimum. |   |   |   |   |   |   |   |   |
| Late deliveries that waited for a machine: was the work visible in time? |   |   |   |   |   |   |   |   |
| Late, waited for machine | 331 |   |   |   |   |   |   |   |
| Machine in yard by 3 pm the business day before | 293 |   |   |   |   |   |   |   |
| share | 0.8852 |   |   |   |   |   |   |   |
| Order entered by 3 pm the business day before | 208 |   |   |   |   |   |   |   |
| Order entered by 5 pm the business day before | 311 |   |   |   |   |   |   |   |
| share | 0.9396 |   |   |   |   |   |   |   |
| Both in yard and ordered by 3 pm the day before | 181 |   |   |   |   |   |   |   |
| share | 0.5468 |   |   |   |   |   |   |   |
| ... and the shop then released a machine due out on a later day first | 156 |   |   |   |   |   |   |   |
| share | 0.8619 |   |   |   |   |   |   |   |
| 7 to 9 am deliveries planned to load by 7:30 am | 1327 |   |   |   |   |   |   |   |
| share | 0.9808 |   |   |   |   |   |   |   |
| Released on the delivery day itself, machines not ready by plan | 553 |   |   |   |   |   |   |   |
| Machines not ready by plan, all deliveries | 553 |   |   |   |   |   |   |   |
| "In yard" uses Unit Returned. Machines with no return time (transfers, new) are not counted as in the yard. The log shows only machines that went out on our trucks. |   |   |   |   |   |   |   |   |
| Shop standard hours against scheduled hours (average working day) |   |   |   |   |   |   |   |   |
| Yard | Standard hours delivered, total | Per day | Techs | Scheduled hours per day | Share used |   |   |   |
| Austin South | 1094.4 | 24.8727 | 5 | 35 | 0.7106 |   |   |   |
| Round Rock | 800.2 | 18.1864 | 4 | 28 | 0.6495 |   |   |   |
| Cedar Park | 491.9 | 11.1795 | 2 | 14 | 0.7985 |   |   |   |
| Buda | 641.7 | 14.5841 | 3 | 21 | 0.6945 |   |   |   |
| Bastrop | 342.9 | 7.7932 | 2 | 14 | 0.5567 |   |   |   |
| All yards | 3371.1 | 76.6159 | 16 | 112 | 0.6841 |   |   |   |
| Leaves out work not in the log: machines picked up by customers, sent by outside haul or to other districts, re-checks, and moving parked machines. Treat as a lower figure. |   |   |   |   |   |   |   |   |

**Sheet: 5 Trucks by day**

| First-window demand and trucks in the yard, by yard and day |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Working days in the log | 44 |   |   |   |   |   |   |   |   |   |
| Yard | Trucks | 7 to 9 am deliveries | Per day | Per truck per day | Days with more than one per truck | Trucks in yard at 7:00, average | Days with none in yard at 7:00 | Trips per truck per day |   |   |
| Austin South | 10 | 436 | 9.9091 | 0.9909 | 19 | 6.9773 | 0 | 3.0886 |   |   |
| Round Rock | 8 | 321 | 7.2955 | 0.9119 | 16 | 5.6136 | 0 | 3.0597 |   |   |
| Cedar Park | 5 | 195 | 4.4318 | 0.8864 | 14 | 2.9773 | 2 | 2.9318 |   |   |
| Buda | 4 | 256 | 5.8182 | 1.4545 | 35 | 1.2273 | 13 | 4.0682 |   |   |
| Bastrop | 3 | 145 | 3.2955 | 1.0985 | 18 | 1.3636 | 9 | 3.1742 |   |   |
| "In yard at 7:00" = not loading and not out on a trip. It includes trucks waiting for a machine or for a later planned load, so it does not mean spare. |   |   |   |   |   |   |   |   |   |   |
| Truck-days with last return past driver limit | 10 |   |   |   |   |   |   |   |   |   |
| Return to gate later than 12 hours after scheduled driver start. The most is 10 minutes. Not a duty record: drivers may have started later than scheduled. |   |   |   |   |   |   |   |   |   |   |
| Longest overrun (min) | 10 |   |   |   |   |   |   |   |   |   |
| Daily counts |   |   |   |   |   |   |   |   |   |   |
|   | Austin South |   | Round Rock |   | Cedar Park |   | Buda |   | Bastrop |   |
| Day | 7 to 9 am deliveries | Loading or out at 7:00 | 7 to 9 am deliveries | Loading or out at 7:00 | 7 to 9 am deliveries | Loading or out at 7:00 | 7 to 9 am deliveries | Loading or out at 7:00 | 7 to 9 am deliveries | Loading or out at 7:00 |
| 2026-06-01 | 16 | 7 | 5 | 0 | 4 | 1 | 4 | 3 | 3 | 2 |
| 2026-06-02 | 11 | 3 | 6 | 1 | 6 | 1 | 3 | 1 | 5 | 2 |
| 2026-06-03 | 10 | 0 | 8 | 3 | 2 | 2 | 7 | 3 | 2 | 1 |
| 2026-06-04 | 14 | 3 | 11 | 2 | 4 | 2 | 2 | 1 | 2 | 1 |
| 2026-06-05 | 14 | 4 | 10 | 3 | 6 | 4 | 7 | 4 | 2 | 1 |
| 2026-06-08 | 9 | 2 | 7 | 3 | 4 | 3 | 7 | 4 | 5 | 3 |
| 2026-06-09 | 10 | 1 | 9 | 4 | 7 | 1 | 5 | 1 | 6 | 1 |
| 2026-06-10 | 7 | 1 | 11 | 2 | 2 | 0 | 4 | 2 | 6 | 3 |
| 2026-06-11 | 7 | 4 | 4 | 0 | 6 | 5 | 6 | 3 | 5 | 3 |
| 2026-06-12 | 4 | 2 | 9 | 4 | 6 | 1 | 6 | 3 | 5 | 3 |
| 2026-06-15 | 12 | 1 | 11 | 2 | 2 | 1 | 5 | 2 | 6 | 3 |
| 2026-06-16 | 7 | 4 | 5 | 2 | 1 | 0 | 6 | 4 | 4 | 2 |
| 2026-06-17 | 12 | 4 | 4 | 1 | 3 | 1 | 7 | 4 | 3 | 2 |
| 2026-06-18 | 12 | 3 | 7 | 2 | 2 | 1 | 9 | 1 | 2 | 0 |
| 2026-06-19 | 6 | 2 | 12 | 3 | 5 | 2 | 7 | 2 | 2 | 2 |
| 2026-06-22 | 13 | 3 | 8 | 4 | 8 | 5 | 7 | 2 | 4 | 1 |
| 2026-06-23 | 18 | 3 | 5 | 2 | 5 | 3 | 7 | 3 | 3 | 2 |
| 2026-06-24 | 12 | 5 | 7 | 0 | 5 | 1 | 5 | 4 | 6 | 2 |
| 2026-06-25 | 6 | 4 | 10 | 5 | 2 | 1 | 8 | 4 | 5 | 3 |
| 2026-06-26 | 8 | 4 | 6 | 3 | 7 | 4 | 7 | 2 | 3 | 1 |
| 2026-06-29 | 13 | 8 | 9 | 4 | 5 | 4 | 8 | 3 | 1 | 1 |
| 2026-06-30 | 11 | 5 | 9 | 3 | 6 | 2 | 7 | 4 | 3 | 0 |
| 2026-07-01 | 10 | 3 | 8 | 4 | 3 | 2 | 5 | 3 | 0 | 0 |
| 2026-07-02 | 11 | 3 | 11 | 6 | 3 | 1 | 7 | 4 | 3 | 2 |
| 2026-07-06 | 10 | 2 | 9 | 2 | 4 | 3 | 8 | 4 | 3 | 2 |
| 2026-07-07 | 12 | 6 | 7 | 4 | 4 | 2 | 6 | 3 | 2 | 1 |
| 2026-07-08 | 9 | 4 | 9 | 3 | 4 | 3 | 3 | 3 | 3 | 2 |
| 2026-07-09 | 9 | 2 | 6 | 1 | 3 | 2 | 5 | 2 | 1 | 0 |
| 2026-07-10 | 7 | 2 | 6 | 1 | 3 | 1 | 5 | 1 | 2 | 1 |
| 2026-07-13 | 4 | 0 | 5 | 2 | 2 | 1 | 7 | 1 | 4 | 3 |
| 2026-07-14 | 13 | 5 | 2 | 0 | 6 | 3 | 5 | 3 | 3 | 1 |
| 2026-07-15 | 8 | 3 | 4 | 2 | 8 | 3 | 6 | 3 | 5 | 3 |
| 2026-07-16 | 10 | 5 | 6 | 2 | 4 | 2 | 5 | 4 | 3 | 1 |
| 2026-07-17 | 9 | 3 | 8 | 2 | 3 | 0 | 3 | 1 | 1 | 0 |
| 2026-07-20 | 12 | 3 | 8 | 2 | 9 | 4 | 7 | 4 | 2 | 1 |
| 2026-07-21 | 9 | 1 | 3 | 0 | 1 | 0 | 4 | 4 | 4 | 1 |
| 2026-07-22 | 4 | 0 | 10 | 5 | 8 | 4 | 7 | 3 | 4 | 2 |
| 2026-07-23 | 5 | 1 | 6 | 2 | 2 | 1 | 5 | 2 | 2 | 2 |
| 2026-07-24 | 8 | 4 | 3 | 0 | 3 | 1 | 4 | 3 | 3 | 3 |
| 2026-07-27 | 10 | 2 | 8 | 4 | 8 | 4 | 9 | 3 | 3 | 2 |
| 2026-07-28 | 13 | 3 | 3 | 1 | 4 | 0 | 5 | 4 | 5 | 2 |
| 2026-07-29 | 13 | 3 | 5 | 2 | 3 | 2 | 5 | 2 | 4 | 2 |
| 2026-07-30 | 14 | 4 | 9 | 3 | 5 | 3 | 4 | 2 | 4 | 2 |
| 2026-07-31 | 4 | 1 | 12 | 4 | 7 | 2 | 7 | 3 | 1 | 0 |

**Sheet: 6 Pickups**

| Pickups against the two-business-day standard |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Own trucks. Business days from the off-rent call to arrival at site. OPS-114 section 6. |   |   |   |   |   |   |   |
| Yard | Pickups | Within two business days | Share | Later than two days | June share | July share | Longest (business days) |
| Austin South | 537 | 537 | 1 | 0 | 1 | 1 | 2 |
| Round Rock | 456 | 456 | 1 | 0 | 1 | 1 | 2 |
| Cedar Park | 272 | 272 | 1 | 0 | 1 | 1 | 2 |
| Buda | 231 | 113 | 0.4892 | 118 | 0.3776 | 0.5714 | 6 |
| Bastrop | 166 | 166 | 1 | 0 | 1 | 1 | 2 |
| All yards | 1662 | 1544 | 0.929 | 118 | 0.9254 | 0.9325 | 6 |

**Sheet: 7 Monthly**

| Monthly scorecard, January 2025 to July 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the Monthly tab of the scorecard workbook. Formulas below the table. |   |   |   |   |   |   |   |   |   |   |
| Month | Deliveries (own trucks) | Pickups (own trucks) | Share of deliveries promised 7-9 am | On-time, scorecard | Trucks on roster | Outside-haul trips | Outside-haul cost (\$) | First Thing credits paid (\$) | Shop + driver overtime (hrs) | Time utilization |
| 2025-01-01 | 1082 | 751 | 0.372 | 0.908 | 28 | 33 | 9800 | 0 | 212 | 0.672 |
| 2025-02-01 | 1054 | 714 | 0.379 | 0.912 | 28 | 31 | 9200 | 0 | 204 | 0.669 |
| 2025-03-01 | 1182 | 793 | 0.384 | 0.903 | 28 | 36 | 10900 | 0 | 238 | 0.681 |
| 2025-04-01 | 1216 | 811 | 0.381 | 0.897 | 28 | 38 | 11500 | 0 | 251 | 0.688 |
| 2025-05-01 | 1201 | 822 | 0.377 | 0.901 | 28 | 37 | 11300 | 0 | 247 | 0.691 |
| 2025-06-01 | 1231 | 819 | 0.386 | 0.896 | 28 | 41 | 12600 | 0 | 259 | 0.694 |
| 2025-07-01 | 1246 | 838 | 0.39 | 0.893 | 28 | 43 | 13100 | 0 | 266 | 0.693 |
| 2025-08-01 | 1226 | 831 | 0.383 | 0.899 | 28 | 40 | 12100 | 0 | 255 | 0.69 |
| 2025-09-01 | 1197 | 806 | 0.388 | 0.901 | 28 | 38 | 11600 | 0 | 243 | 0.684 |
| 2025-10-01 | 1256 | 842 | 0.381 | 0.894 | 28 | 42 | 12900 | 0 | 262 | 0.689 |
| 2025-11-01 | 1097 | 771 | 0.376 | 0.91 | 28 | 34 | 10200 | 0 | 221 | 0.676 |
| 2025-12-01 | 1020 | 755 | 0.379 | 0.914 | 28 | 30 | 8900 | 0 | 198 | 0.661 |
| 2026-01-01 | 1141 | 757 | 0.431 | 0.887 | 28 | 39 | 12000 | 4350 | 241 | 0.668 |
| 2026-02-01 | 1154 | 761 | 0.462 | 0.874 | 30 | 41 | 12700 | 6150 | 256 | 0.671 |
| 2026-03-01 | 1302 | 824 | 0.488 | 0.849 | 30 | 47 | 14700 | 9300 | 302 | 0.684 |
| 2026-04-01 | 1330 | 849 | 0.507 | 0.831 | 30 | 49 | 15400 | 10950 | 318 | 0.688 |
| 2026-05-01 | 1323 | 858 | 0.523 | 0.817 | 30 | 48 | 15100 | 11700 | 321 | 0.686 |
| 2026-06-01 | 1315 | 818 | 0.548 | 0.78 | 30 | 52 | 16500 | 14550 | 347 | 0.689 |
| 2026-07-01 | 1239 | 844 | 0.511 | 0.835 | 30 | 46 | 14600 | 11250 | 329 | 0.687 |
| Comparisons |   |   |   |   |   |   |   |   |   |   |
| 2025 on-time, weighted by deliveries | 0.9019 |   |   |   |   |   |   |   |   |   |
| 2025 lowest month | 0.893 |   |   |   |   |   |   |   |   |   |
| 2025 highest month | 0.914 |   |   |   |   |   |   |   |   |   |
| 2025 share promised 7 to 9 am, weighted | 0.3815 |   |   |   |   |   |   |   |   |   |
| June 2026 share promised 7 to 9 am | 0.548 |   |   |   |   |   |   |   |   |   |
| July 2026 share promised 7 to 9 am | 0.511 |   |   |   |   |   |   |   |   |   |
| July 2025 share promised 7 to 9 am | 0.39 |   |   |   |   |   |   |   |   |   |
| July 2025 deliveries | 1246 |   |   |   |   |   |   |   |   |   |
| July 2026 deliveries | 1239 |   |   |   |   |   |   |   |   |   |
| July 2025 pickups | 838 |   |   |   |   |   |   |   |   |   |
| July 2026 pickups | 844 |   |   |   |   |   |   |   |   |   |
| July 2025 on-time | 0.893 |   |   |   |   |   |   |   |   |   |
| July 2026 on-time | 0.835 |   |   |   |   |   |   |   |   |   |
| Correlation, 7 to 9 am share and on-time, 19 months | -0.9679 |   |   |   |   |   |   |   |   |   |
| Outside haul cost, Jan-Jul 2025 | 78400 |   |   |   |   |   |   |   |   |   |
| Outside haul cost, Jan-Jul 2026 | 101000 |   |   |   |   |   |   |   |   |   |
| Outside haul trips, Jan-Jul 2025 | 259 |   |   |   |   |   |   |   |   |   |
| Outside haul trips, Jan-Jul 2026 | 322 |   |   |   |   |   |   |   |   |   |
| Overtime hours, Jan-Jul 2025 | 1677 |   |   |   |   |   |   |   |   |   |
| Overtime hours, Jan-Jul 2026 | 2114 |   |   |   |   |   |   |   |   |   |
| First Thing credits, Jan-Jul 2026 | 68250 |   |   |   |   |   |   |   |   |   |
| Outside haul cost, Jun-Jul 2026 | 31100 |   |   |   |   |   |   |   |   |   |
| Outside haul trips, Jun-Jul 2026 | 98 |   |   |   |   |   |   |   |   |   |
| Deliveries, Jan-Jul 2026 over Jan-Jul 2025 | 0.0721 |   |   |   |   |   |   |   |   |   |
| Time utilization, July 2026 | 0.687 |   |   |   |   |   |   |   |   |   |
| Time utilization, lowest month since Jan 2025 | 0.661 |   |   |   |   |   |   |   |   |   |
| Deliveries per working day, Jun-Jul | 58.0455 |   |   |   |   |   |   |   |   |   |
| Pickups per working day, Jun-Jul | 37.7727 |   |   |   |   |   |   |   |   |   |

**Sheet: 8 Truck request**

| The truck request in figures |   |   |
|---|---|---|
| Arithmetic on the request as written. No view is taken on whether to buy. |   |   |
| Item | Value | Note |
| Trucks asked for | 6 | Austin South 3, Round Rock 2, Buda 1 |
| Of which Austin South and Round Rock | 5 |   |
| Trucks, total (\$) | 1272000 | Trucks only |
| Cost of the Austin South and Round Rock trucks (\$) | 1060000 |   |
| Drivers, per year (\$) | 468000 | Not in the \$1,272,000 |
| Whole trucks that fit in the 2026 balance | 2 | Before any drivers; headcount is frozen to 31 December |
| Cost of those trucks (\$) | 424000 |   |
| Earliest delivery if approved 14 October, low lead time | 2027-01-20 |   |
| Earliest delivery, high lead time | 2027-02-03 |   |
| Late at Austin South and Round Rock | 280 |   |
| waited for a truck | 10 | The most that any number of extra trucks could have helped there in June and July |

**Sheet: 9 Log checks**

| Does the log agree with the scorecard, and what is missing from it |   |   |   |   |
|---|---|---|---|---|
| Check | Log | Scorecard | Agrees? | Note |
| Deliveries, June | 1315 | 1315 | Yes |   |
| Deliveries, July | 1239 | 1239 | Yes |   |
| Pickups, June | 818 | 818 | Yes |   |
| Pickups, July | 844 | 844 | Yes |   |
| On-time, June | 0.7802 | 0.78 | Yes |   |
| On-time, July | 0.8345 | 0.835 | Yes |   |
| 7 to 9 am share, June | 0.5475 | 0.548 | Yes |   |
| 7 to 9 am share, July | 0.5109 | 0.511 | Yes |   |
| Gap in the log | Count |   |   | What we did |
| Deliveries with no arrival time | 11 |   |   | Left out of on-time, as the scorecard does |
| Late deliveries with no code | 12 |   |   | Kept; step is set from times, not codes |
| Deliveries with no return time | 34 |   |   | Transfers or new units. Not counted as in the yard the day before |
| Duplicate move numbers | 0 |   |   |   |
| Move numbers skipped in the sequence | 765 |   |   | Outside-haul trips explain at most 98. Open question for Pedro Adams |
| Outside-haul trips, not in the log | 98 |   |   | No GPS, so their on-time is unknown |

… (1 more sheets in the original file: Log)

## ORQ-2026-0183\_OR-02\_Problem\_Definition.docx

[Open the file](output/ORQ-2026-0183_OR-02_Problem_Definition.docx) · Word document, 153 KB

*Form OR-02, rev. 4, March 2025. Operations Analytics, Barton Ridge Equipment Rentals.*

| Ticket           | ORQ-2026-0183                         |
|------------------|---------------------------------------|
| Title            | Central Texas late deliveries         |
| Sponsor          | Pamela Zhou, VP Operations            |
| Prepared by      |                                       |
| Version and date | Version 1, for review. 19 August 2026 |
| Review meeting   | Friday 21 August 2026                 |

#### 1. Problem statement

In June and July 2026, about one in five of our Central Texas deliveries arrived late: 492 of 2,543. On-time was 80.7%, against 90.2% for 2025 and a goal of 92% by March 2027. It fell every month from January to June, while the share of deliveries promised for 7 to 9 am rose from 38% last year to 55% in June. Almost all of the time is lost in the yard before loading starts, and the reason differs by yard. At Austin South, Round Rock and Cedar Park, most late loads were waiting for a machine the shop had not yet released. At Buda and Bastrop, most were waiting for a truck. Nobody has the job of matching the order the shop works in to the order the trucks load in. The costs we can see over the two months are \$25,800 in First Thing credits and \$31,100 for outside hauls. National accounts, which are promised 90%, got 76.3% by the way they count it.

#### 2. Background

On 31 July Jorge asked for six more trucks, at \$1,272,000. Roy, Hannah and Zachary each gave a different cause for the same drop. Pamela asked for one agreed statement of the problem before anyone works on an answer.

- **What changed.** The First Thing program started on 5 January. Two trucks were added in February, one at Austin South and one at Buda. Scheduled shop headcount did not change.

- **What happened after those two trucks.** July 2026 had almost the same volume as July 2025 (1,239 deliveries against 1,246) and two more trucks. On-time was 83.5% against 89.3%. The share promised for 7 to 9 am was 51% against 39%.

- **What is waiting on this.** Capital papers close on 30 September for the 14 October committee. Two national account agreements renew in February 2027. The goal is due in March 2027, when the spring peak starts.

#### 3. Current performance

**How we counted.** Late means the truck reached the gate more than 30 minutes after the window ended (OPS-114, section 5). Own trucks only; the 11 deliveries with no arrival time are left out. The source is the June and July move log, which agrees with the scorecard for both months. Each late delivery is put against the step that held it: if the machine was released after the truck was free, it waited for the machine; if the truck came last, it waited for the truck.

**Table 1. Late deliveries by yard and by step, June and July 2026**

| **Yard**      | **Trucks** | **Deliveries** | **On time** | **Late** | **Waited for machine** | **Waited for truck** | **Delayed on the road** |
|---------------|------------|----------------|-------------|----------|------------------------|----------------------|-------------------------|
| Austin South  | 10         | 821            | 78.8%       | 174      | 167                    | 7                    | 0                       |
| Round Rock    | 8          | 618            | 82.8%       | 106      | 102                    | 3                    | 1                       |
| Cedar Park    | 5          | 372            | 81.7%       | 68       | 52                     | 15                   | 1                       |
| Buda          | 4          | 481            | 78.4%       | 104      | 3                      | 101                  | 0                       |
| Bastrop       | 3          | 251            | 84.1%       | 40       | 7                      | 33                   | 0                       |
| **All yards** | **30**     | **2,543**      | **80.7%**   | **492**  | **331**                | **159**              | **2**                   |

In 27 of the 159 that waited for a truck, the machine also missed its planned load time.

(picture: Left: monthly on-time percentage falling as the 7 to 9 am share rises, January 2025 to July 2026. Right: late deliveries by yard split by machine wait, truck wait and road.)

- **Gap to goal.** At 92%, 203 deliveries could have been late. We had 492. That is 11.2 late a working day, against 4.6 at goal.

- **Trend.** June was the worst month since at least January 2025 (78.0%). July was better (83.5%), with a smaller 7 to 9 am share. The two lines move together, but that alone does not prove one causes the other.

- **Time of day.** The 7 to 9 am window has 53% of deliveries and 84% of the late ones. On-time in that window is 69.3%; from the 11 am window on, it is 94.7% or better.

- **Machines.** When the machine was released by its planned load time, Austin South was late 0.7% of the time and Round Rock 0.2%. When it was not, about two in three were late.

- **Trucks.** Buda has 5.8 deliveries a day promised for 7 to 9 am and 4 trucks. Pickups slip there too: 118 of 231 took longer than the two business days in OPS-114. The other four yards had none over.

- **National accounts.** Counted to the end of the window, as their agreements do, on-time was 76.3% against a floor of 90%. On the scorecard the same deliveries show 81.1%. The log does not say which agreement each delivery belongs to.

**What the log cannot settle.** In 230 of the 331 late deliveries that waited for a machine, the truck that took the load also came after the planned time. An extra truck would not have helped those, because there was still no machine to load. But we cannot tell if a first truck was sent elsewhere because the machine was not ready, or if none was free. So getting machines ready on time would have put on-time somewhere between 86% and 94%, and we cannot yet say where.

#### 4. What we were told and what the records show

| **What we were told**                                                        | **What the records show**                                                                                                                                                                                                                                                                                                          | **Our reading**                                                                                                           |
|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Jorge:** we are short of trucks. More than half the late codes are TRK.    | The count is right: 260 of 480. But in 137 of those 260, the truck was in the yard before the machine was released. That was 74 of 80 at Austin South and 3 of 83 at Buda.                                                                                                                                                         | **Right for Buda and Bastrop.** Not for the other three yards. The code does not tell us the cause.                       |
| **Jorge:** out of trucks by seven every morning.                             | At 7:00 am Austin South had 7 of its 10 trucks in the yard on average, and never none. Buda had none on 13 of 44 days.                                                                                                                                                                                                             | **Right for Buda on some days.** In the yard does not mean spare: some were waiting to load.                              |
| **Jorge:** drivers wait half an hour here and there.                         | Trucks were held for an unreleased machine 523 times, 69 minutes on average. That is 13.6 truck-hours every working day.                                                                                                                                                                                                           | **Bigger than thought.**                                                                                                  |
| **Hannah:** two more techs would fix it.                                     | The machines delivered need about 77 standard hours a day; 112 are scheduled (68%). Some shop work is not in the log. Of the 331 late loads that waited for a machine, 181 had the machine in the yard and the order entered by 3:00 pm the day before. In 156 of those, the shop released a machine due out on a later day first. | **Not shown.** The records point to which machine is worked first, and when the shop finds out, more than to total hours. |
| **Hannah:** about 80% are ready before the truck is due to load.             | 78% overall. 65% for 7 to 9 am deliveries, and 51% for those at Austin South.                                                                                                                                                                                                                                                      | **Right on average.** The average hides the morning.                                                                      |
| **Zachary:** First Thing is a good program and the yards are not keeping up. | The yards are missing the window: 495 of 1,346 First Thing deliveries came after 9:00. But on-time has fallen as the 7 to 9 am share has grown, and the order screen fills in 7 to 9 whether or not the customer needs it.                                                                                                         | **Half the picture.** The promise and the yards' ability to meet it have to be looked at together.                        |
| **Zachary:** maybe one order in ten comes in after the cutoff.               | 675 of 2,554 (26%) came in after the 3:00 pm cutoff. They were late 24.9% of the time; orders in by the cutoff, 17.4%.                                                                                                                                                                                                             | **More than twice that,** and it adds to the problem. It is not the main cause.                                           |
| **Roy:** most of this is Austin South.                                       | Austin South has 35% of the late deliveries and 32% of all deliveries. Buda's on-time is as low (78.4% against 78.8%).                                                                                                                                                                                                             | **The largest share, not most.**                                                                                          |
| **Roy:** I-35 and the roadworks at Round Rock.                               | Only 2 of 492 late loads started loading on plan and lost the time on the road. Of 43 traffic codes, 41 had already started loading late. Drive pace from Round Rock matches the other yards (2.2 minutes a mile).                                                                                                                 | **Not shown.**                                                                                                            |

##### The truck question

**"How many more trucks?" is the wrong question to start from.** It assumes trucks are what holds up deliveries at every yard. They are not.

- **Five of the six trucks are for Austin South and Round Rock.** Of their 280 late deliveries, 10 waited for a truck. 269 waited for a machine, so an extra truck would have had nothing to load.

- **Buda is different, and so is Bastrop.** 134 of their 144 late deliveries waited for a truck. The request has one truck for Buda and does not mention Bastrop.

- **Trucks alone do not reach the goal.** If every late delivery that waited for a truck had been on time, the district would have been at 86.9%.

- **The \$1,272,000 leaves out the drivers,** about \$468,000 a year. The 2026 budget balance of \$480,000 covers two trucks, and no drivers can be added until after 31 December.

The question we propose: **at each yard, what has to be in place before the first loads are due, and what mix of shop work order, order timing, delivery windows, shifts and trucks gets it there at the least cost?**

Trucks stay in as one possible answer. We are not saying that Buda needs one, or that Austin South never will. On 19 of 44 days it had more 7 to 9 am deliveries than trucks, so a truck limit could show up there once machines are ready on time.

#### 5. Decisions to support

| **Decision**                                                                    | **Who decides**                                                                           | **How often**                    | **What they can change**                                                                                                                                    |
|---------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Which machine the shop works next, set against tomorrow's loads             | **Nobody today.** Hannah sets the shop's order, Jorge sets the board. Both report to Roy. | Daily                            | The order of work, when the shop sees the next day's orders, and who settles a conflict. The board now prints at 5:00 am, and the day shift starts at 6:00. |
| 2\. Which truck takes which load, and when to book an outside haul              | Jorge                                                                                     | Daily                            | Assignments, when the board is fixed, how pickups are fitted in. Outside haul needs booking by 10:00 am the day before.                                     |
| 3\. Which delivery windows we offer, and what the order screen fills in         | Zachary                                                                                   | Standing rule; applied per order | The default, and how reps offer windows. The First Thing offer itself cannot change before 2027.                                                            |
| 4\. Whether to take an order after 3:00 pm                                      | Branch managers under OPS-114. In practice, the order desk.                               | Per order                        | Which late orders are accepted, and the window they are given.                                                                                              |
| 5\. Where techs and trucks are based, and shift starts                          | Roy                                                                                       | As needed; no set rule           | Shift times and day/swing split (two weeks' notice). Truck moves between yards (a day's notice).                                                            |
| 6\. Whether a capital request goes forward, for how many trucks, where and when | Pamela brings it. Capital committee approves.                                             | Once: 14 October or later        | Number, yards, 2026 or 2027 money.                                                                                                                          |
| 7\. Which on-time count is the goal                                             | Pamela                                                                                    | Once                             | Scorecard, national account count, or both.                                                                                                                 |

#### 6. Objectives and measures

| **What counts as better**                        | **How it is measured**                                                                        | **Now**                                                                                                                            |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **1. More deliveries on time** (the main goal)   | Scorecard: arrived within 30 minutes of window end. Goal 92% by March 2027.                   | 80.7%, June and July                                                                                                               |
| **2. National accounts at or above their floor** | Arrived by window end, no allowance. Floor 90% in each of four agreements.                    | 76.3%, all four together                                                                                                           |
| **3. Lower cost of delivery**                    | Outside haul, First Thing credits and overtime. New trucks and drivers are added if proposed. | January to July, against 2025: outside haul \$101,000 (was \$78,400); credits \$68,250 (was nil); overtime 2,114 hours (was 1,677) |
| **4. Pickups on time**                           | Within two business days of the call (OPS-114, section 6).                                    | Buda 49%. Other yards 100%                                                                                                         |
| **5. Rental machines out earning**               | Time utilization, whole district. Must stay at or above 66%.                                  | 68.7% in July                                                                                                                      |

**Where these pull against each other**

- Keeping spare machines ready helps on-time but lowers utilization and fills rent-ready parking. Vikram puts a point of utilization at about \$34,000 a month.

- Putting deliveries first in the morning pushes pickups back. If pickups slip for long, the yard runs short of machines.

- Preparing machines the evening before helps the first loads, but the work is wasted if the order then changes. That ended the 2024 evening list.

- Offering 7 to 9 am to everyone helps sales. It also puts more than half the day's deliveries into the window we miss most.

- The scorecard allows 30 minutes and the national accounts do not. A change can help one and not the other.

#### 7. Constraints

| **Limit**                                                                                                    | **Firm or negotiable**                                                                      | **Source**           |
|--------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|----------------------|
| No machine is loaded before full inspection and release. No partial releases.                                | Firm                                                                                        | OPS-114 s.7; Oscar   |
| Drivers: 12 hours on duty at most, plus federal hours of service. No departure that cannot be back in time.  | Firm                                                                                        | OPS-114 s.7; Oscar   |
| Truck gates: Austin South, Round Rock, Cedar Park 5:30 am; Buda 5:00; Bastrop 6:00.                          | Firm. Austin South is a neighborhood agreement; Round Rock and Cedar Park are city permits. | OPS-114 s.7; Oscar   |
| Austin South: no engines or wash bay before 6:00 am. Indoor work can start earlier.                          | Firm                                                                                        | Oscar                |
| First Thing stays as printed through 31 December 2026.                                                       | Firm until then, negotiable after                                                           | Zachary              |
| National account floor of 90%, and no giving up national account volume to raise the percentage.             | Firm                                                                                        | Zachary; Pamela      |
| No net added headcount through 31 December 2026. Overtime and shift changes are fine inside budget.          | Firm until then                                                                             | Vikram               |
| Capital: \$480,000 left for 2026. Anything above is a 2027 request.                                          | Firm                                                                                        | Vikram               |
| Trucks take 14 to 16 weeks. Approved on 14 October, they arrive between 20 January 2027 and 3 February 2027. | Firm                                                                                        | Jorge                |
| Time utilization at or above 66%.                                                                            | Firm                                                                                        | Vikram               |
| Rent-ready parking: 34 spots at Austin South, 114 in the district.                                           | Firm for this work                                                                          | Yard resources       |
| 3:00 pm cutoff for next-day orders.                                                                          | Negotiable. The rule exists; exceptions are routine.                                        | OPS-114 s.2; Zachary |
| Reps are not to have orders refused by the system. Showing them which windows are full is acceptable.        | Negotiable                                                                                  | Zachary              |
| Shift times, tech split, truck base, board print time, order of shop work.                                   | Negotiable, with notice                                                                     | Roy, Hannah, Jorge   |
| A trial starts at one yard, not in the last week of a month, and is bedded in before March.                  | Negotiable                                                                                  | Roy                  |

#### 8. Uncertainties

- **Order changes after 5:00 pm.** Roy's guess is one order in eight. Nobody records it. It decides how much evening preparation would hold.

- **When machines come back, and in what state.** Customers decide when a rental ends. Inspection finds what needs repair.

- **Season.** The peak is March to June. Our two months catch the end of one and none of the build-up.

- **Customers.** Zachary guesses a third of 7 to 9 am customers would accept 9 to 11. None have been asked.

- **National renewals.** Two in February 2027, terms unknown.

- **Traffic and site access.** Small in these two months, but outside our control.

#### 9. Scope

| **In**                                                                          | **Out, and why**                                                                                               |
|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| Deliveries from the five Central Texas yards, from order entry to the site gate | Houston and Dallas. Pamela: they can come later.                                                               |
| Shop ready line: what is worked first, when, and by which shift                 | Heavy repair and field service. Separate crews.                                                                |
| Dispatch board, truck assignment, where trucks are based, outside haul          | Inspection, driver-hour and gate rules. They are limits, not choices.                                          |
| Delivery windows, the order-screen default and the 3:00 pm cutoff               | Ending or rewriting First Thing before 31 December. What it should be in 2027 is in.                           |
| Pickups, where they use the same trucks or feed the yard                        | Pickup performance as a goal of its own, beyond the two-day standard.                                          |
| Number and location of trucks, as one option among several                      | Size of the rental fleet, rental pricing and national account terms.                                           |
|                                                                                 | Calling customers before a late delivery. It may matter to customers, but it does not make a delivery on time. |

#### 10. Assumptions and open questions

**We have assumed** that June and July are a fair picture of the problem, though not of the peak; that GPS, gate and release times are right; that where a truck carried several items, the lead machine stands for the load; that everyone confirmed for 7 to 9 am is in First Thing; and that the March 2026 shop standard hours still hold. The 98 outside-haul trips are not in the log, so we do not know if they were on time.

**Open questions.** Dates are proposed and will be confirmed at the meeting. The first three are needed there.

|     | **Question**                                                                                                                                                                | **Owner**         | **Needed by** |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|---------------|
| 1   | Is the goal the scorecard, the national account count, or both?                                                                                                             | Pamela Zhou       | Fri 21 Aug    |
| 2   | Who owns matching the shop's work order to the truck board?                                                                                                                 | Roy Gutierrez     | Fri 21 Aug    |
| 3   | Does a truck request still go to the 14 October committee? If so, papers close on 30 September and that sets our deadline.                                                  | Pamela Zhou       | Fri 21 Aug    |
| 4   | How does each of the four national agreements count on-time: over what period, with outside hauls or without, and what happens below 90%? Which deliveries belong to which? | Zachary Boudreaux | Fri 28 Aug    |
| 5   | Does the printed rate sheet stop us changing the order-screen default before 31 December?                                                                                   | Zachary Boudreaux | Fri 28 Aug    |
| 6   | Which 7 to 9 am customers need that window? Ask a sample.                                                                                                                   | Zachary Boudreaux | Fri 11 Sep    |
| 7   | How many orders change after 5:00 pm? Count them for two weeks from 24 August.                                                                                              | Zachary Boudreaux | Fri 11 Sep    |
| 8   | Who may accept orders after 3:00 pm? OPS-114 says the branch manager. We did not interview any.                                                                             | Roy Gutierrez     | Fri 28 Aug    |
| 9   | Buda's gate opens at 5:00 am but its drivers start at 5:30. Is there a reason?                                                                                              | Roy Gutierrez     | Fri 28 Aug    |
| 10  | Does the dispatch system keep the first truck assigned? We need it for the 230 late loads where truck and machine both missed the plan.                                     | Jorge Alvarado    | Fri 28 Aug    |
| 11  | Why did 118 Buda pickups run past two business days? And which yards used the 98 outside hauls, and were they on time?                                                      | Jorge Alvarado    | Fri 28 Aug    |
| 12  | How much ready-line work is not in the log: customer pickups, transfers, outside hauls, moving parked machines?                                                             | Hannah McDonald   | Fri 4 Sep     |
| 13  | On 10 truck-days the last return was up to 10 minutes past 12 hours from scheduled driver start. Did those drivers start later than scheduled?                              | Oscar Holmes      | Fri 28 Aug    |
| 14  | What is a point of on-time worth, and what does an overtime hour cost?                                                                                                      | Vikram Pena       | Fri 11 Sep    |
| 15  | Why does the log skip 765 move numbers? Outside hauls explain 98 at most.                                                                                                   | Pedro Adams       | Wed 26 Aug    |

#### 11. Agreement

Agreeing means this is the problem we want worked on, with these limits and this scope. It does not commit anyone to a solution, and it does not approve or reject any trucks.

| **Name**          | **Role**                      | **Agreed (Y/N)** | **Date** |
|-------------------|-------------------------------|------------------|----------|
| Pamela Zhou       | VP Operations (sponsor)       |                  |          |
| Roy Gutierrez     | District Operations Manager   |                  |          |
| Jorge Alvarado    | Transportation Manager        |                  |          |
| Hannah McDonald   | Shop Manager                  |                  |          |
| Zachary Boudreaux | Director of Sales             |                  |          |
| Vikram Pena       | Finance Director, Operations  |                  |          |
| Oscar Holmes      | Safety and Compliance Manager |                  |          |
