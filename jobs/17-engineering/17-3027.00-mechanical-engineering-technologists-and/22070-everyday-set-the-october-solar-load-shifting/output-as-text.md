# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LS-04\_Load\_Timetable\_Rev7.pdf

[Open the file](output/LS-04_Load_Timetable_Rev7.pdf) · PDF, 111 KB

```
LS-04  Shiftable Load Timetable
Buell Crossing Distribution Campus, Engine Rooms 1 and 2, Battery Room A, Tote Wash        Rev 7        Effective 2026-10-01 until replaced
Load
Monday to Friday
Saturday
Sunday
CH-3 ice build
Start 09:00, stops on full (16:00 to 17:00)
Start 09:00, stops on full (about 15:00)
Start 10:00, stops on full (about 15:30)
LT-1 / LT-2 freezer
Machines on by the hour, below. Room at -9.2 F at 
midnight to start.
Machines on by the hour, below. Room at -9.2 F 
at midnight to start.
Machines on by the hour, below. Room at -9.2 F 
at midnight to start.
HP-1 tote-wash water
Start 03:00, stops at 140 F (about 08:45)
Start 12:00, stops at 140 F (about 15:30)
Start 11:00, stops at 140 F (about 14:30)
BAT-A chargers
ON 00:00, OFF 06:00
ON 10:00, OFF 16:00
Equalize ON 10:00, OFF 14:00
Hour by hour   (shaded = running; figure = LT machines on, 0 = both off; column = hour beginning; last CH-3 and HP-1 hour is part-run)
Day
Load
00
01
02
03
04
05
06
07
08
09
10
11
12
13
14
15
16
17
18
19
20
21
22
23
Mon-Fri
CH-3
LT
1
1
1
1
1
1
1
0
0
0
2
2
2
2
2
2
1
1
0
0
0
1
1
1
HP-1
BAT-A
Saturday
CH-3
LT
0
0
0
0
1
1
0
0
0
0
2
2
2
2
2
2
1
1
0
0
0
0
0
0
HP-1
BAT-A
Sunday
CH-3
LT
0
0
0
0
1
1
0
0
0
1
1
2
2
2
2
2
1
1
0
0
0
0
0
0
HP-1
BAT-A
Notes for the watch

Ice bank below 300 ton-h at any time: start CH-3 by hand and call Utilities.

Freezer room average warmer than -6 F or colder than -12 F: put LT-1 and LT-2 in AUTO and call Utilities.

Freezer room at midnight should read -9.2 F. Warmer than -8.8 F or colder than -9.6 F: call Utilities.

Hot-gas defrost runs 05:00-06:00 and 17:00-18:00. One LT machine must be on. Second LT machine is last on, first off.

Monday to Friday 10:00-16:00: do not run HP-1 or BAT-A by hand. Campus load would go over 2,750 kW.

Company holidays: leave the timetable on the normal day of the week.

First night only: let the 22:00 CH-3 build on Wed 30 September run to full (about 05:30 Thursday), then start again at 09:00.
Prepared: D. Watkins      Checked: ____________________      Loaded to BAS: ____________________
```

## LS-04\_Rev7\_October\_Before\_and\_After.xlsx

[Open the file](output/LS-04_Rev7_October_Before_and_After.xlsx) · Excel workbook, 335 KB

**Sheet: Summary**

| October timetable for the shiftable loads: before and after |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Buell Crossing Distribution Campus. New timetable (LS-04 Rev 7) run on the October 2025 EMS record. |   |   |   |   |   |   |   |   |
| October 2025 | Before (Rev 6, metered) | After (Rev 7) | Change | Change % | New timetable, as issued in LS-04 Rev 7 | Monday to Friday | Saturday | Sunday |
| Solar available, kWh | 388383 | 388383 | 0 | 0 | CH-3 ice build | Start 09:00, stops on full (16:00 to 17:00) | Start 09:00, stops on full (about 15:00) | Start 10:00, stops on full (about 15:30) |
| Solar used, kWh | 314973 | 374080 | 59107.4 | 0.1877 |   |   |   |   |
| Solar curtailed, kWh | 73410 | 14302.6 | -59107.4 | -0.8052 | LT-1 / LT-2 freezer, machines on | 1 on 00-07, off 07-10, 2 on 10-16, 1 on 16-18, off 18-21, 1 on 21-24 | Off 00-04, 1 on 04-06, off 06-10, 2 on 10-16, 1 on 16-18, off 18-24 | Off 00-04, 1 on 04-06, off 06-09, 1 on 09-11, 2 on 11-16, 1 on 16-18, off 18-24 |
| Grid import, kWh | 1050752 | 991980 | -58771.5 | -0.0559 |   |   |   |   |
| Campus load, kWh | 1365725 | 1,366,060.89 | 335.889 | 0.0002 | HP-1 tote-wash water | Start 03:00, hot about 08:45 (no change) | Start 12:00, hot about 15:30 | Start 11:00, hot about 14:30 |
| Highest campus load, solar at zero, kW | 2458 | 2692 | 234 | 0.0952 |   |   |   |   |
| Highest grid import in an hour, kW | 2458 | 2414 | -44 | -0.0179 | BAT-A chargers | ON 00:00, OFF 06:00 (no change) | ON 10:00, OFF 16:00 | Equalize ON 10:00, OFF 14:00 |
| Share of available solar used | 0.811 | 0.9632 |   |   |   |   |   |   |
|   |   |   |   |   | Freezer at midnight to start | -9.2 F | -9.2 F | -9.2 F |
| Running rule | Limit | Result | Margin | Check |   |   |   |   |
| Highest campus load, kW, solar at zero | 2750 | 2692 | 58 | OK |   |   |   |   |
| Ice bank lowest, ton-h | 300 | 1339.67 | 1039.67 | OK |   |   |   |   |
| Freezer coldest, F | -12 | -11.6 | 0.4 | OK | What still gets curtailed |   |   |   |
| Freezer warmest, F | -6 | -6.4 | 0.4 | OK | Days | Before kWh | After kWh | Recovered kWh |
| Freezer furthest from start temperature at 24:00, F | 0 | 0 | 0 | OK | Monday to Friday | 33228 | 6810 | 26418 |
| LT machines on in hours 05 and 17, least | 1 | 1 | 0 | OK | Saturday | 24243 | 2676.03 | 21567 |
| LT shortest run, h | 2 | 2 | 0 | OK | Sunday | 15939 | 4816.55 | 11122.4 |
| LT most starts in a day on one machine | 4 | 3 | 1 | OK | Month | 73410 | 14302.6 | 59107.4 |
| CH-3 builds that stop on full the same day, of 31 days | 31 | 31 | 0 | OK |   |   |   |   |
| HP-1 latest finish, hour (tank hot by 20:00) | 20 | 15.4674 | 4.5326 | OK |   |   |   |   |
| HP-1 earliest start, hour | 3 | 3 | 0 | OK |   |   |   |   |
| BAT-A latest finish Mon-Fri and Sunday, hour | 14 | 14 | 0 | OK |   |   |   |   |
| Lowest grid import, kW | 75 | 75 | 0 | OK |   |   |   |   |
| Energy into each load, kWh | Before (metered) | After (register ratings) | Change | Change % |   |   |   |   |
| CH-3 ice bank chiller | 93099 | 93326.4 | 227.392 | 0.0024 |   |   |   |   |
| LT-1 / LT-2 freezer compressors | 197187 | 197200 | 13 | 0.0001 |   |   |   |   |
| HP-1 tote-wash water heater | 28877 | 28918.5 | 41.4967 | 0.0014 |   |   |   |   |
| BAT-A chargers | 44474 | 44528 | 54 | 0.0012 |   |   |   |   |
| Each load does the same work as before, so the gain is from timing and not from running less. |   |   |   |   |   |   |   |   |

**Sheet: Timetable**

| Timetable and running data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Change one and the month recalculates. Every time is on the hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start and stop | Mon-Fri | Saturday | Sunday | Source / note | Hour | LT on, Mon-Fri | LT on, Sat | LT on, Sun | Glycol tons, Mon-Fri | Glycol tons, Sat | Glycol tons, Sun | Room F at end of hour, Mon-Fri | Room F, Sat | Room F, Sun |
| CH-3 start, hour | 9 | 9 | 10 | Runs straight through, stops itself on full | 0 | 1 | 0 | 0 | 88 | 84 | 76 | -9.2 | -8.8 | -8.8 |
| HP-1 start, hour | 3 | 12 | 11 | Runs straight through to 140 F | 1 | 1 | 0 | 0 | 86 | 82 | 74 | -9.2 | -8.4 | -8.4 |
| BAT-A on, hour | 0 | 10 | 10 | Sunday is the equalize charge | 2 | 1 | 0 | 0 | 84 | 80 | 72 | -9.2 | -8 | -8 |
| BAT-A hours | 6 | 6 | 4 | UE-017 | 3 | 1 | 0 | 0 | 84 | 80 | 72 | -9.2 | -7.6 | -7.6 |
| BAT-A kW | 264 | 264 | 110 | UE-017 | 4 | 1 | 1 | 1 | 88 | 82 | 72 | -9.2 | -7.8 | -7.8 |
| Tote-wash water, gal/day | 15000 | 9000 | 9000 | UE-017 | 5 | 1 | 1 | 1 | 96 | 84 | 74 | -9.2 | -8 | -8 |
| HP-1 run, h | 5.7791 | 3.4674 | 3.4674 | gal x 8.34 lb/gal x 85 F / 1,840 MBH | 6 | 1 | 0 | 0 | 112 | 90 | 76 | -9.2 | -7.6 | -7.6 |
| BAT-A off, hour | 6 | 16 | 14 |   | 7 | 0 | 0 | 0 | 126 | 98 | 80 | -8.6 | -7.2 | -7.2 |
|   |   |   |   |   | 8 | 0 | 0 | 0 | 138 | 106 | 84 | -8 | -6.8 | -6.8 |
| Ratings and limits | Value | Unit |   | Source | 9 | 0 | 0 | 1 | 148 | 112 | 88 | -7.4 | -6.4 | -7 |
| CH-3 running | 430 | kW |   | UE-017 | 10 | 2 | 2 | 1 | 156 | 118 | 92 | -8 | -7.2 | -7.2 |
| One LT machine | 290 | kW |   | UE-017, FT-26-05 | 11 | 2 | 2 | 2 | 162 | 122 | 96 | -8.6 | -8 | -8 |
| HP-1 running | 180 | kW |   | UE-017 | 12 | 2 | 2 | 2 | 166 | 124 | 98 | -9.2 | -8.8 | -8.8 |
| Water | 8.34 | lb/gal |   |   | 13 | 2 | 2 | 2 | 168 | 124 | 98 | -9.8 | -9.6 | -9.6 |
| City water | 55 | F |   | UE-017 | 14 | 2 | 2 | 2 | 168 | 122 | 96 | -10.4 | -10.4 | -10.4 |
| Tote-wash hot water | 140 | F |   | UE-017 | 15 | 2 | 2 | 2 | 164 | 118 | 94 | -11 | -11.2 | -11.2 |
| HP-1 output | 1840 | MBH |   | UE-017 | 16 | 1 | 1 | 1 | 156 | 114 | 92 | -11 | -11.4 | -11.4 |
| CH-3 output while building | 400 | tons |   | UE-017 | 17 | 1 | 1 | 1 | 146 | 108 | 90 | -11 | -11.6 | -11.6 |
| Ice bank full | 3200 | ton-h |   | UE-017 | 18 | 0 | 0 | 0 | 134 | 102 | 90 | -10.4 | -11.2 | -11.2 |
| Ice bank floor | 300 | ton-h |   | UE-017 | 19 | 0 | 0 | 0 | 124 | 96 | 90 | -9.8 | -10.8 | -10.8 |
| Campus load limit, solar at zero | 2750 | kW |   | UE-022 | 20 | 0 | 0 | 0 | 114 | 92 | 92 | -9.2 | -10.4 | -10.4 |
| Minimum import | 75 | kW |   | UE-022 | 21 | 1 | 0 | 0 | 106 | 88 | 92 | -9.2 | -10 | -10 |
| Freezer coldest | -12 | F |   | FT-26-05 | 22 | 1 | 0 | 0 | 98 | 86 | 90 | -9.2 | -9.6 | -9.6 |
| Freezer warmest | -6 | F |   | FT-26-05 | 23 | 1 | 0 | 0 | 88 | 88 | 90 | -9.2 | -9.2 | -9.2 |
| Freezer at midnight to start | -9.2 | F |   | Set by this timetable | Total | 24 | 16 | 16 | 3000 | 2400 | 2068 |   |   |   |
| Ice bank at 00:00, 1 October | 2357 | ton-h |   | Bank level at this hour once the weekly pattern is repeating | LT totals are machine-hours per day. Glycol totals are ton-h per day. |   |   |   |   |   |   |   |   |   |
| Freezer room change, F per hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Machines on | Mon-Fri | Saturday | Sunday | Source |   |   |   |   |   |   |   |   |   |   |
| 0 | 0.6 | 0.4 | 0.4 | FT-26-05 |   |   |   |   |   |   |   |   |   |   |
| 1 | 0 | -0.2 | -0.2 | FT-26-05 |   |   |   |   |   |   |   |   |   |   |
| 2 | -0.6 | -0.8 | -0.8 | FT-26-05 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Hourly**

| October 2025, hour by hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Before = EMS record. After = metered other loads plus the four shiftable loads on the new timetable. kW are clock-hour averages, so kW = kWh. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour |   |   |   |   | BEFORE: campus, kW |   |   |   | BEFORE: shiftable loads, kW |   |   |   |   | AFTER: shiftable loads |   |
| Date | Hour beginning | Day | Pattern 1 M-F, 2 Sat, 3 Sun | Solar available kW | Campus load | Solar used | Solar curtailed | Grid import | CH-3 | LT-1/LT-2 | HP-1 | BAT-A | Other loads kW (not moved) | CH-3 part of hour run | CH-3 kW |
| 2025-10-01 | 0 | Wed | 1 | 0 | 2256 | 0 | 0 | 2256 | 427 | 287 | 0 | 265 | 1277 | 0 | 0 |
| 2025-10-01 | 1 | Wed | 1 | 0 | 2225 | 0 | 0 | 2225 | 431 | 288 | 0 | 267 | 1239 | 0 | 0 |
| 2025-10-01 | 2 | Wed | 1 | 0 | 2223 | 0 | 0 | 2223 | 429 | 286 | 0 | 269 | 1239 | 0 | 0 |
| 2025-10-01 | 3 | Wed | 1 | 0 | 2431 | 0 | 0 | 2431 | 434 | 293 | 183 | 257 | 1264 | 0 | 0 |
| 2025-10-01 | 4 | Wed | 1 | 0 | 2311 | 0 | 0 | 2311 | 284 | 291 | 181 | 259 | 1296 | 0 | 0 |
| 2025-10-01 | 5 | Wed | 1 | 0 | 2102 | 0 | 0 | 2102 | 0 | 295 | 181 | 264 | 1362 | 0 | 0 |
| 2025-10-01 | 6 | Wed | 1 | 0 | 1947 | 0 | 0 | 1947 | 0 | 288 | 179 | 0 | 1480 | 0 | 0 |
| 2025-10-01 | 7 | Wed | 1 | 146 | 2072 | 146 | 0 | 1926 | 0 | 292 | 178 | 0 | 1602 | 0 | 0 |
| 2025-10-01 | 8 | Wed | 1 | 920 | 2093 | 920 | 0 | 1173 | 0 | 291 | 138 | 0 | 1664 | 0 | 0 |
| 2025-10-01 | 9 | Wed | 1 | 1683 | 1987 | 1683 | 0 | 304 | 0 | 292 | 0 | 0 | 1695 | 1 | 430 |
| 2025-10-01 | 10 | Wed | 1 | 2429 | 1973 | 1898 | 531 | 75 | 0 | 292 | 0 | 0 | 1681 | 1 | 430 |
| 2025-10-01 | 11 | Wed | 1 | 2839 | 1970 | 1895 | 944 | 75 | 0 | 288 | 0 | 0 | 1682 | 1 | 430 |
| 2025-10-01 | 12 | Wed | 1 | 3161 | 1938 | 1863 | 1298 | 75 | 0 | 287 | 0 | 0 | 1651 | 1 | 430 |
| 2025-10-01 | 13 | Wed | 1 | 3179 | 1962 | 1887 | 1292 | 75 | 0 | 291 | 0 | 0 | 1671 | 1 | 430 |
| 2025-10-01 | 14 | Wed | 1 | 2824 | 1960 | 1885 | 939 | 75 | 0 | 292 | 0 | 0 | 1668 | 1 | 430 |
| 2025-10-01 | 15 | Wed | 1 | 2503 | 1961 | 1886 | 617 | 75 | 0 | 293 | 0 | 0 | 1668 | 1 | 430 |
| 2025-10-01 | 16 | Wed | 1 | 1793 | 1897 | 1793 | 0 | 104 | 0 | 285 | 0 | 0 | 1612 | 0.3156 | 135.697 |
| 2025-10-01 | 17 | Wed | 1 | 893 | 1858 | 893 | 0 | 965 | 0 | 286 | 0 | 0 | 1572 | 0 | 0 |
| 2025-10-01 | 18 | Wed | 1 | 136 | 1815 | 136 | 0 | 1679 | 0 | 283 | 0 | 0 | 1532 | 0 | 0 |
| 2025-10-01 | 19 | Wed | 1 | 0 | 1742 | 0 | 0 | 1742 | 0 | 283 | 0 | 0 | 1459 | 0 | 0 |
| 2025-10-01 | 20 | Wed | 1 | 0 | 1740 | 0 | 0 | 1740 | 0 | 293 | 0 | 0 | 1447 | 0 | 0 |
| 2025-10-01 | 21 | Wed | 1 | 0 | 1713 | 0 | 0 | 1713 | 0 | 290 | 0 | 0 | 1423 | 0 | 0 |
| 2025-10-01 | 22 | Wed | 1 | 0 | 2100 | 0 | 0 | 2100 | 433 | 289 | 0 | 0 | 1378 | 0 | 0 |
| 2025-10-01 | 23 | Wed | 1 | 0 | 2071 | 0 | 0 | 2071 | 435 | 291 | 0 | 0 | 1345 | 0 | 0 |
| 2025-10-02 | 0 | Thu | 1 | 0 | 2216 | 0 | 0 | 2216 | 427 | 294 | 0 | 264 | 1231 | 0 | 0 |
| 2025-10-02 | 1 | Thu | 1 | 0 | 2206 | 0 | 0 | 2206 | 428 | 292 | 0 | 266 | 1220 | 0 | 0 |
| 2025-10-02 | 2 | Thu | 1 | 0 | 2195 | 0 | 0 | 2195 | 434 | 290 | 0 | 267 | 1204 | 0 | 0 |
| 2025-10-02 | 3 | Thu | 1 | 0 | 2387 | 0 | 0 | 2387 | 427 | 291 | 180 | 268 | 1221 | 0 | 0 |
| 2025-10-02 | 4 | Thu | 1 | 0 | 2395 | 0 | 0 | 2395 | 429 | 284 | 178 | 263 | 1241 | 0 | 0 |
| 2025-10-02 | 5 | Thu | 1 | 0 | 2373 | 0 | 0 | 2373 | 320 | 285 | 182 | 265 | 1321 | 0 | 0 |
| 2025-10-02 | 6 | Thu | 1 | 0 | 1916 | 0 | 0 | 1916 | 0 | 295 | 181 | 0 | 1440 | 0 | 0 |
| 2025-10-02 | 7 | Thu | 1 | 136 | 1978 | 136 | 0 | 1842 | 0 | 288 | 181 | 0 | 1509 | 0 | 0 |
| 2025-10-02 | 8 | Thu | 1 | 863 | 1977 | 863 | 0 | 1114 | 0 | 286 | 138 | 0 | 1553 | 0 | 0 |
| 2025-10-02 | 9 | Thu | 1 | 1571 | 1845 | 1571 | 0 | 274 | 0 | 294 | 0 | 0 | 1551 | 1 | 430 |
| 2025-10-02 | 10 | Thu | 1 | 2291 | 1828 | 1753 | 538 | 75 | 0 | 290 | 0 | 0 | 1538 | 1 | 430 |
| 2025-10-02 | 11 | Thu | 1 | 2732 | 1836 | 1761 | 971 | 75 | 0 | 295 | 0 | 0 | 1541 | 1 | 430 |
| 2025-10-02 | 12 | Thu | 1 | 3088 | 1824 | 1749 | 1339 | 75 | 0 | 291 | 0 | 0 | 1533 | 1 | 430 |
| 2025-10-02 | 13 | Thu | 1 | 3008 | 1876 | 1801 | 1207 | 75 | 0 | 292 | 0 | 0 | 1584 | 1 | 430 |
| 2025-10-02 | 14 | Thu | 1 | 2679 | 1889 | 1814 | 865 | 75 | 0 | 293 | 0 | 0 | 1596 | 1 | 430 |
| 2025-10-02 | 15 | Thu | 1 | 2413 | 1891 | 1816 | 597 | 75 | 0 | 295 | 0 | 0 | 1596 | 1 | 430 |
| 2025-10-02 | 16 | Thu | 1 | 1473 | 1831 | 1473 | 0 | 358 | 0 | 288 | 0 | 0 | 1543 | 0.6179 | 265.702 |
| 2025-10-02 | 17 | Thu | 1 | 857 | 1795 | 857 | 0 | 938 | 0 | 290 | 0 | 0 | 1505 | 0 | 0 |
| 2025-10-02 | 18 | Thu | 1 | 121 | 1763 | 121 | 0 | 1642 | 0 | 291 | 0 | 0 | 1472 | 0 | 0 |
| 2025-10-02 | 19 | Thu | 1 | 0 | 1722 | 0 | 0 | 1722 | 0 | 286 | 0 | 0 | 1436 | 0 | 0 |
| 2025-10-02 | 20 | Thu | 1 | 0 | 1676 | 0 | 0 | 1676 | 0 | 289 | 0 | 0 | 1387 | 0 | 0 |
| 2025-10-02 | 21 | Thu | 1 | 0 | 1652 | 0 | 0 | 1652 | 0 | 293 | 0 | 0 | 1359 | 0 | 0 |
| 2025-10-02 | 22 | Thu | 1 | 0 | 2044 | 0 | 0 | 2044 | 431 | 297 | 0 | 0 | 1316 | 0 | 0 |
| 2025-10-02 | 23 | Thu | 1 | 0 | 1995 | 0 | 0 | 1995 | 427 | 294 | 0 | 0 | 1274 | 0 | 0 |
| 2025-10-03 | 0 | Fri | 1 | 0 | 2244 | 0 | 0 | 2244 | 426 | 290 | 0 | 265 | 1263 | 0 | 0 |
| 2025-10-03 | 1 | Fri | 1 | 0 | 2201 | 0 | 0 | 2201 | 432 | 285 | 0 | 267 | 1217 | 0 | 0 |
| 2025-10-03 | 2 | Fri | 1 | 0 | 2166 | 0 | 0 | 2166 | 432 | 285 | 0 | 265 | 1184 | 0 | 0 |
| 2025-10-03 | 3 | Fri | 1 | 0 | 2361 | 0 | 0 | 2361 | 430 | 289 | 180 | 263 | 1199 | 0 | 0 |
| 2025-10-03 | 4 | Fri | 1 | 0 | 2408 | 0 | 0 | 2408 | 432 | 288 | 179 | 261 | 1248 | 0 | 0 |
| 2025-10-03 | 5 | Fri | 1 | 0 | 2265 | 0 | 0 | 2265 | 214 | 290 | 178 | 268 | 1315 | 0 | 0 |
| 2025-10-03 | 6 | Fri | 1 | 0 | 1918 | 0 | 0 | 1918 | 0 | 290 | 180 | 0 | 1448 | 0 | 0 |
| 2025-10-03 | 7 | Fri | 1 | 136 | 2029 | 136 | 0 | 1893 | 0 | 302 | 181 | 0 | 1546 | 0 | 0 |

… (688 more rows and more columns in the original file)

**Sheet: Daily**

| October 2025, day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All figures come from the Hourly sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Solar available kWh | Used before kWh | Used after kWh | Curtailed before kWh | Curtailed after kWh | Grid import before kWh | Grid import after kWh | Highest campus load before kW | Highest campus load after kW | CH-3 run, h | CH-3 stops on full at | Ice bank low ton-h | Freezer coldest F | Freezer warmest F |
| 2025-10-01 | Wed | 22506 | 16885 | 20915 | 5621 | 1591 | 31462 | 27721.9 | 2431 | 2692 | 7.3156 | 16:18 | 1455 | -11 | -7.4 |
| 2025-10-02 | Thu | 21232 | 15715 | 19719 | 5517 | 1513 | 31395 | 27311.9 | 2395 | 2606 | 7.6179 | 16:37 | 1381.23 | -11 | -7.4 |
| 2025-10-03 | Fri | 22600 | 16733 | 20762 | 5867 | 1838 | 31104 | 27061.8 | 2408 | 2669 | 7.4246 | 16:25 | 1428.39 | -11 | -7.4 |
| 2025-10-04 | Sat | 22135 | 12461 | 19475 | 9674 | 2660.03 | 24489 | 16854 | 2139 | 2673 | 6.0275 | 15:01 | 1514.24 | -11.6 | -6.4 |
| 2025-10-05 | Sun | 20822 | 11315 | 16927.3 | 9507 | 3894.69 | 22759 | 17098 | 1835 | 2363 | 5.4469 | 15:26 | 1543.25 | -11.6 | -6.8 |
| 2025-10-06 | Mon | 14733 | 13551 | 14733 | 1182 | 0 | 33043 | 32591.4 | 2235 | 2635 | 7.0491 | 16:02 | 1520.01 | -11 | -7.4 |
| 2025-10-07 | Tue | 4393 | 4393 | 4393 | 0 | 0 | 42690 | 42620.2 | 2456 | 2608 | 7.7883 | 16:47 | 1339.67 | -11 | -7.4 |
| 2025-10-08 | Wed | 10516 | 10516 | 10516 | 0 | 0 | 37087 | 37005 | 2401 | 2657 | 7.3157 | 16:18 | 1454.97 | -11 | -7.4 |
| 2025-10-09 | Thu | 19653 | 15436 | 19018 | 4217 | 635 | 31770 | 28245.9 | 2401 | 2615 | 7.6178 | 16:37 | 1381.25 | -11 | -7.4 |
| 2025-10-10 | Fri | 20611 | 15767 | 19535 | 4844 | 1076 | 32134 | 28350.8 | 2452 | 2640 | 7.4247 | 16:25 | 1428.38 | -11 | -7.4 |
| 2025-10-11 | Sat | 14591 | 10765 | 14591 | 3826 | 0 | 25753 | 21358 | 2118 | 2632 | 6.0275 | 15:01 | 1514.25 | -11.6 | -6.4 |
| 2025-10-12 | Sun | 6194 | 6194 | 6194 | 0 | 0 | 27421 | 27388.3 | 1831 | 2329 | 5.4469 | 15:26 | 1543.24 | -11.6 | -6.8 |
| 2025-10-13 | Mon | 4854 | 4854 | 4854 | 0 | 0 | 41810 | 42577.4 | 2220 | 2647 | 7.0491 | 16:02 | 1520.01 | -11 | -7.4 |
| 2025-10-14 | Tue | 12571 | 12078 | 12571 | 493 | 0 | 35289 | 34700.2 | 2441 | 2629 | 7.7883 | 16:47 | 1339.67 | -11 | -7.4 |
| 2025-10-15 | Wed | 12059 | 11676 | 12059 | 383 | 0 | 36034 | 35595 | 2410 | 2673 | 7.3157 | 16:18 | 1454.97 | -11 | -7.4 |
| 2025-10-16 | Thu | 8731 | 8731 | 8731 | 0 | 0 | 38840 | 38902.9 | 2458 | 2642 | 7.6178 | 16:37 | 1381.25 | -11 | -7.4 |
| 2025-10-17 | Fri | 16769 | 14664 | 16612 | 2105 | 157 | 32508 | 30547.8 | 2402 | 2635 | 7.4247 | 16:25 | 1428.38 | -11 | -7.4 |
| 2025-10-18 | Sat | 17602 | 11499 | 17586 | 6103 | 16 | 25157 | 18490 | 2146 | 2668 | 6.0275 | 15:01 | 1514.25 | -11.6 | -6.4 |
| 2025-10-19 | Sun | 8726 | 8627 | 8726 | 99 | 0 | 24952 | 24831.3 | 1816 | 2349 | 5.4469 | 15:26 | 1543.24 | -11.6 | -6.8 |
| 2025-10-20 | Mon | 2990 | 2990 | 2990 | 0 | 0 | 43248 | 44004.4 | 2212 | 2615 | 7.0491 | 16:02 | 1520.01 | -11 | -7.4 |
| 2025-10-21 | Tue | 6001 | 6001 | 6001 | 0 | 0 | 40843 | 40806.2 | 2447 | 2594 | 7.7883 | 16:47 | 1339.67 | -11 | -7.4 |
| 2025-10-22 | Wed | 5379 | 5379 | 5379 | 0 | 0 | 40999 | 40953 | 2382 | 2593 | 7.3157 | 16:18 | 1454.97 | -11 | -7.4 |
| 2025-10-23 | Thu | 7174 | 7174 | 7174 | 0 | 0 | 39566 | 39588.9 | 2375 | 2612 | 7.6178 | 16:37 | 1381.25 | -11 | -7.4 |
| 2025-10-24 | Fri | 9306 | 9306 | 9306 | 0 | 0 | 38174 | 38118.8 | 2418 | 2621 | 7.4247 | 16:25 | 1428.38 | -11 | -7.4 |
| 2025-10-25 | Sat | 15606 | 10966 | 15606 | 4640 | 0 | 25505 | 20272 | 2143 | 2682 | 6.0275 | 15:01 | 1514.25 | -11.6 | -6.4 |
| 2025-10-26 | Sun | 16493 | 10160 | 15571.1 | 6333 | 921.86 | 23171 | 17745.2 | 1806 | 2348 | 5.4469 | 15:26 | 1543.24 | -11.6 | -6.8 |
| 2025-10-27 | Mon | 16740 | 14441 | 16740 | 2299 | 0 | 32881 | 31351.4 | 2253 | 2673 | 7.0491 | 16:02 | 1520.01 | -11 | -7.4 |
| 2025-10-28 | Tue | 14011 | 13311 | 14011 | 700 | 0 | 33652 | 32917.2 | 2434 | 2621 | 7.7883 | 16:47 | 1339.67 | -11 | -7.4 |
| 2025-10-29 | Wed | 6917 | 6917 | 6917 | 0 | 0 | 39716 | 39633 | 2396 | 2598 | 7.3157 | 16:18 | 1454.97 | -11 | -7.4 |
| 2025-10-30 | Thu | 1993 | 1993 | 1993 | 0 | 0 | 45002 | 45069.9 | 2379 | 2609 | 7.6178 | 16:37 | 1381.25 | -11 | -7.4 |
| 2025-10-31 | Fri | 4475 | 4475 | 4475 | 0 | 0 | 42298 | 42268.8 | 2378 | 2607 | 7.4247 | 16:25 | 1428.38 | -11 | -7.4 |
| Month |   | 388383 | 314973 | 374080 | 73410 | 14302.6 | 1050752 | 991980 | 2458 | 2692 | 217.038 |   | 1339.67 | -11.6 | -6.4 |
| Shaded rows are Saturdays and Sundays. Month row: sums, except highest load, ice bank low and freezer limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Charts**

| Charts |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average day and storage levels, October 2025. Chart data is below the charts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Solar available | Solar used, before | Solar used, after | Highest load, before | Highest load, after | 2,750 kW limit | Date, 24 rows a day | Ice bank ton-h | Floor | Full | Freezer F | Coldest | Warmest |
| 0 | 0 | 0 | 0 | 2256 | 1831 | 2750 | 1 | 2269 | 300 | 3200 | -9.2 | -12 | -6 |
| 1 | 0 | 0 | 0 | 2241 | 1812 | 2750 | 1 | 2183 | 300 | 3200 | -9.2 | -12 | -6 |
| 2 | 0 | 0 | 0 | 2233 | 1805 | 2750 | 1 | 2099 | 300 | 3200 | -9.2 | -12 | -6 |
| 3 | 0 | 0 | 0 | 2431 | 1998 | 2750 | 1 | 2015 | 300 | 3200 | -9.2 | -12 | -6 |
| 4 | 0 | 0 | 0 | 2458 | 2030 | 2750 | 1 | 1927 | 300 | 3200 | -9.2 | -12 | -6 |
| 5 | 0 | 0 | 0 | 2456 | 2108 | 2750 | 1 | 1831 | 300 | 3200 | -9.2 | -12 | -6 |
| 6 | 0 | 0 | 0 | 1974 | 1968 | 2750 | 1 | 1719 | 300 | 3200 | -9.2 | -12 | -6 |
| 7 | 37.9355 | 37.9355 | 37.9355 | 2072 | 1782 | 2750 | 1 | 1593 | 300 | 3200 | -8.6 | -12 | -6 |
| 8 | 452.774 | 452.774 | 452.774 | 2093 | 1804.23 | 2750 | 1 | 1455 | 300 | 3200 | -8 | -12 | -6 |
| 9 | 970.968 | 932.355 | 948.226 | 1987 | 2125 | 2750 | 1 | 1707 | 300 | 3200 | -7.4 | -12 | -6 |
| 10 | 1408.9 | 1190.26 | 1385.61 | 1973 | 2691 | 2750 | 1 | 1951 | 300 | 3200 | -8 | -12 | -6 |
| 11 | 1679.19 | 1259.39 | 1607.77 | 1970 | 2692 | 2750 | 1 | 2189 | 300 | 3200 | -8.6 | -12 | -6 |
| 12 | 1828.45 | 1296.45 | 1702.16 | 1938 | 2682 | 2750 | 1 | 2423 | 300 | 3200 | -9.2 | -12 | -6 |
| 13 | 1809.61 | 1297.19 | 1690.03 | 1962 | 2681 | 2750 | 1 | 2655 | 300 | 3200 | -9.8 | -12 | -6 |
| 14 | 1651.55 | 1256.26 | 1596.33 | 1960 | 2678 | 2750 | 1 | 2887 | 300 | 3200 | -10.4 | -12 | -6 |
| 15 | 1375.52 | 1150.1 | 1349.62 | 1961 | 2678 | 2750 | 1 | 3123 | 300 | 3200 | -11 | -12 | -6 |
| 16 | 890.193 | 864.323 | 873.258 | 1919 | 2200.95 | 2750 | 1 | 3093.23 | 300 | 3200 | -11 | -12 | -6 |
| 17 | 396.516 | 396.516 | 396.516 | 1858 | 1862 | 2750 | 1 | 2947.23 | 300 | 3200 | -11 | -12 | -6 |
| 18 | 26.871 | 26.871 | 26.871 | 1815 | 1532 | 2750 | 1 | 2813.23 | 300 | 3200 | -10.4 | -12 | -6 |
| 19 | 0 | 0 | 0 | 1765 | 1478 | 2750 | 1 | 2689.23 | 300 | 3200 | -9.8 | -12 | -6 |
| 20 | 0 | 0 | 0 | 1748 | 1460 | 2750 | 1 | 2575.23 | 300 | 3200 | -9.2 | -12 | -6 |
| 21 | 0 | 0 | 0 | 1714 | 1714 | 2750 | 1 | 2469.23 | 300 | 3200 | -9.2 | -12 | -6 |
| 22 | 0 | 0 | 0 | 2105 | 1672 | 2750 | 1 | 2371.23 | 300 | 3200 | -9.2 | -12 | -6 |
| 23 | 0 | 0 | 0 | 2071 | 1635 | 2750 | 1 | 2283.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2195.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2109.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2025.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1941.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1853.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1757.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1645.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1519.23 | 300 | 3200 | -8.6 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1381.23 | 300 | 3200 | -8 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1633.23 | 300 | 3200 | -7.4 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 1877.23 | 300 | 3200 | -8 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2115.23 | 300 | 3200 | -8.6 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2349.23 | 300 | 3200 | -9.2 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2581.23 | 300 | 3200 | -9.8 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2813.23 | 300 | 3200 | -10.4 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 3049.23 | 300 | 3200 | -11 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 3140.39 | 300 | 3200 | -11 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2994.39 | 300 | 3200 | -11 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2860.39 | 300 | 3200 | -10.4 | -12 | -6 |
|   |   |   |   |   |   |   | 2 | 2736.39 | 300 | 3200 | -9.8 | -12 | -6 |

… (687 more rows in the original file)

(4 charts on this sheet)

**Sheet: Changeover**

| Changeover night, 30 September to 4 October 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Why the 22:00 build on Wednesday 30 September still has to run to full after Rev 7 is loaded. |   |   |   |   |   |   |   |   |   |   |   |
| Bank full on Wed 30 Sep at (hour, Rev 6 sheet says about 05:30) |   |   |   |   |   |   | 5.5 |   |   |   |   |
| Date | Hour beginning | Glycol load tons | A: CH-3 part of hour run | A: ice bank, end of hour ton-h | B: CH-3 part of hour run | B: ice bank, end of hour ton-h |   | Case | Lowest ice bank ton-h | Floor ton-h | Result |
| 2026-09-30 | 5 | 96 |   | 3152 |   | 3152 |   | A: Wed 22:00 build runs to full, then Rev 7 | 457.967 | 300 | Holds |
| 2026-09-30 | 6 | 112 | 0 | 3040 | 0 | 3040 |   | B: no Wed 22:00 build, first build Thu 09:00 | -224 | 300 | Too low |
| 2026-09-30 | 7 | 126 | 0 | 2914 | 0 | 2914 |   |   |   |   |   |
| 2026-09-30 | 8 | 138 | 0 | 2776 | 0 | 2776 |   | Below zero means the bank is empty and the glycol load is not being carried. |   |   |   |
| 2026-09-30 | 9 | 148 | 0 | 2628 | 0 | 2628 |   | October 2026 starts on a Thursday, so these are the real changeover days. |   |   |   |
| 2026-09-30 | 10 | 156 | 0 | 2472 | 0 | 2472 |   |   |   |   |   |
| 2026-09-30 | 11 | 162 | 0 | 2310 | 0 | 2310 |   |   |   |   |   |
| 2026-09-30 | 12 | 166 | 0 | 2144 | 0 | 2144 |   |   |   |   |   |
| 2026-09-30 | 13 | 168 | 0 | 1976 | 0 | 1976 |   |   |   |   |   |
| 2026-09-30 | 14 | 168 | 0 | 1808 | 0 | 1808 |   |   |   |   |   |
| 2026-09-30 | 15 | 164 | 0 | 1644 | 0 | 1644 |   |   |   |   |   |
| 2026-09-30 | 16 | 156 | 0 | 1488 | 0 | 1488 |   |   |   |   |   |
| 2026-09-30 | 17 | 146 | 0 | 1342 | 0 | 1342 |   |   |   |   |   |
| 2026-09-30 | 18 | 134 | 0 | 1208 | 0 | 1208 |   |   |   |   |   |
| 2026-09-30 | 19 | 124 | 0 | 1084 | 0 | 1084 |   |   |   |   |   |
| 2026-09-30 | 20 | 114 | 0 | 970 | 0 | 970 |   |   |   |   |   |
| 2026-09-30 | 21 | 106 | 0 | 864 | 0 | 864 |   |   |   |   |   |
| 2026-09-30 | 22 | 98 | 1 | 1166 | 0 | 766 |   |   |   |   |   |
| 2026-09-30 | 23 | 88 | 1 | 1478 | 0 | 678 |   |   |   |   |   |
| 2026-10-01 | 0 | 88 | 1 | 1790 | 0 | 590 |   |   |   |   |   |
| 2026-10-01 | 1 | 86 | 1 | 2104 | 0 | 504 |   |   |   |   |   |
| 2026-10-01 | 2 | 84 | 1 | 2420 | 0 | 420 |   |   |   |   |   |
| 2026-10-01 | 3 | 84 | 1 | 2736 | 0 | 336 |   |   |   |   |   |
| 2026-10-01 | 4 | 88 | 1 | 3048 | 0 | 248 |   |   |   |   |   |
| 2026-10-01 | 5 | 96 | 0.5 | 3152 | 0 | 152 |   |   |   |   |   |
| 2026-10-01 | 6 | 112 | 0 | 3040 | 0 | 40 |   |   |   |   |   |
| 2026-10-01 | 7 | 126 | 0 | 2914 | 0 | -86 |   |   |   |   |   |
| 2026-10-01 | 8 | 138 | 0 | 2776 | 0 | -224 |   |   |   |   |   |
| 2026-10-01 | 9 | 148 | 1 | 3028 | 1 | 28 |   |   |   |   |   |
| 2026-10-01 | 10 | 156 | 0.7049 | 3153.97 | 1 | 272 |   |   |   |   |   |
| 2026-10-01 | 11 | 162 | 0 | 2991.97 | 1 | 510 |   |   |   |   |   |
| 2026-10-01 | 12 | 166 | 0 | 2825.97 | 1 | 744 |   |   |   |   |   |
| 2026-10-01 | 13 | 168 | 0 | 2657.97 | 1 | 976 |   |   |   |   |   |
| 2026-10-01 | 14 | 168 | 0 | 2489.97 | 1 | 1208 |   |   |   |   |   |
| 2026-10-01 | 15 | 164 | 0 | 2325.97 | 1 | 1444 |   |   |   |   |   |
| 2026-10-01 | 16 | 156 | 0 | 2169.97 | 1 | 1688 |   |   |   |   |   |
| 2026-10-01 | 17 | 146 | 0 | 2023.97 | 1 | 1942 |   |   |   |   |   |
| 2026-10-01 | 18 | 134 | 0 | 1889.97 | 1 | 2208 |   |   |   |   |   |
| 2026-10-01 | 19 | 124 | 0 | 1765.97 | 1 | 2484 |   |   |   |   |   |
| 2026-10-01 | 20 | 114 | 0 | 1651.97 | 1 | 2770 |   |   |   |   |   |
| 2026-10-01 | 21 | 106 | 0 | 1545.97 | 1 | 3064 |   |   |   |   |   |
| 2026-10-01 | 22 | 98 | 0 | 1447.97 | 0.4503 | 3146.13 |   |   |   |   |   |
| 2026-10-01 | 23 | 88 | 0 | 1359.97 | 0 | 3058.13 |   |   |   |   |   |
| 2026-10-02 | 0 | 88 | 0 | 1271.97 | 0 | 2970.13 |   |   |   |   |   |
| 2026-10-02 | 1 | 86 | 0 | 1185.97 | 0 | 2884.13 |   |   |   |   |   |
| 2026-10-02 | 2 | 84 | 0 | 1101.97 | 0 | 2800.13 |   |   |   |   |   |
| 2026-10-02 | 3 | 84 | 0 | 1017.97 | 0 | 2716.13 |   |   |   |   |   |
| 2026-10-02 | 4 | 88 | 0 | 929.967 | 0 | 2628.13 |   |   |   |   |   |
| 2026-10-02 | 5 | 96 | 0 | 833.967 | 0 | 2532.13 |   |   |   |   |   |
| 2026-10-02 | 6 | 112 | 0 | 721.967 | 0 | 2420.13 |   |   |   |   |   |
| 2026-10-02 | 7 | 126 | 0 | 595.967 | 0 | 2294.13 |   |   |   |   |   |
| 2026-10-02 | 8 | 138 | 0 | 457.967 | 0 | 2156.13 |   |   |   |   |   |
| 2026-10-02 | 9 | 148 | 1 | 709.967 | 1 | 2408.13 |   |   |   |   |   |
| 2026-10-02 | 10 | 156 | 1 | 953.967 | 1 | 2652.13 |   |   |   |   |   |
| 2026-10-02 | 11 | 162 | 1 | 1191.97 | 1 | 2890.13 |   |   |   |   |   |
| 2026-10-02 | 12 | 166 | 1 | 1425.97 | 1 | 3124.13 |   |   |   |   |   |

… (59 more rows in the original file)

**Sheet: Basis**

| Basis, assumptions and how the timetable was chosen |   |   |
|---|---|---|
| How the month was run |   |   |
| Other loads = metered campus load less the four metered shiftable loads, hour by hour. They are not changed. |   |   |
| The four loads go back in at their UE-017 ratings and the new times. Solar used = the smaller of solar available and campus load less 75 kW (UE-022). |   |   |
| The 2,750 kW check is on total campus load with solar counted as zero, using the metered October 2025 other loads (UE-022 planning rule). |   |   |
| The ice bank carries the glycol load alone when CH-3 is off. With CH-3 on, 400 tons serves the glycol load first and the rest makes ice. The last hour of a build is part-run. |   |   |
| CH-3 finishes at slightly different times each day because the start is fixed and the stop is on full. This also shows in the Rev 6 meter record. |   |   |
| Freezer temperature starts at -9.2 F and moves by the FT-26-05 rates. Saturday and Sunday are calendar days. |   |   |
| Second LT machine is taken as last on, first off. That keeps every run at 2 h or more on both machines. |   |   |
| Assumptions |   |   |
| The test month starts as if the new timetable were already repeating, so the ice bank opens at the level on sheet Timetable, B30. It closes 31 October within about 60 ton-h of that. The real first night is on sheet Changeover. |   |   |
| The glycol load is the October 2025 average for each type of day, not the actual load on each date. |   |   |
| Four night hours on 9 October are EMS estimates. There was no sun in those hours, so the solar result does not depend on them. |   |   |
| Columbus Day runs as a normal Monday, as in Rev 6. |   |   |
| How the timetable was chosen |   |   |
| Whole-hour timetables were searched by computer for the most solar used across October 2025, with every rule on the Summary sheet enforced. CH-3 starts from 06:00 to 14:00 Mon-Fri and 07:00 to 13:00 Sat and Sun were tried in every combination. Starts outside those hours were spot-checked with CH-3 … |   |   |
| For each set of CH-3 starts the best freezer, HP-1 and BAT-A hours were solved exactly. Where several timetables tied, the one with the most freezer margin, fewest compressor starts and fewest changes from Rev 6 was kept. |   |   |
| Best result by Mon-Fri CH-3 start | Solar used, kWh | Less than chosen, kWh |
| 08:00 | 373852 | 228 |
| 09:00 (chosen) | 374080 | 0 |
| 10:00 | 373994 | 86 |
| 11:00 | 373752 | 328 |
| 12:00 | 373483 | 597 |
| If the campus limit were | Solar used, kWh | Against chosen, kWh |
| 2,650 kW | 371137 | -2943 |
| 2,690 kW | 373950 | -130 |
| 2,700 kW | 374080 | 0 |
| 2,750 kW (chosen) | 374080 | 0 |
| No limit (best found) | 380033 | 5953 |
| These two tables are fixed results from the search. They do not recalculate. CH-3 starts near the best were tried for the limit table. |   |   |
