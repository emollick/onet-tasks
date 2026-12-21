# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## L4\_Control\_Design\_Workbook\_RevA.xlsx

[Open the file](output/L4_Control_Design_Workbook_RevA.xlsx) · Excel workbook, 239 KB

**Sheet: Read me**

| Line 4 anodize robot: control software design workbook |   |   |
|---|---|---|
| Jefferson Air Brake Company, Watertown, NY. Goes with the software design description, Rev A, 24 July 2026. For review. |   |   |
| In short |   |   |
| Racks per 24 h at two VB to one PB | 105.024 | Spec 3.1: 105. Hard-cell ceiling with the sheet minimum drip: under 106. |
| Moves in the cycle that check OK | 34 of 34 | Robot time, time out of solution, minimum drip |
| Tank times inside PS-4410 | 31 of 31 | Minimum and maximum, every rack, every tank |
| 19 June as it happened, \$ | 9180 | NCR-26-0233 |
| 19 June with this software, \$ | 6240 | VB-2211 was past its etch limit 65 s into the stop. It cannot be saved from that state. |
| Wait for a planned gate visit, longest | 0:09:10 | No rack lost |
| Sheets |   |   |
| Cycle |   | Every robot move of one repeating cycle: start, from, to, drip. This is the timetable. |
| Tank times |   | Each rack in each tank against its PS-4410 limits, and tank by tank |
| Cycle chart |   | The same as a chart |
| Drip |   | Why 30 s over every tank cannot be done, and what is done instead |
| States |   | State and transition table |
| Interlocks |   | Interlock table |
| Stops |   | Stop response table |
| June 19 |   | The stop of 19 June, rack by rack |
| Stop cost |   | What stops, E-stops and gate visits cost, from simulation |
| Slot table |   | Timetable in the form to load in the PLC |
| Move data |   | Robot move times (input) |
| Limits |   | PS-4410 limits, rectifier times, costs (input) |
| Conventions |   |   |
| Blue numbers are inputs. Black numbers are formulas or results of the simulation. |   |   |
| Time in a tank: rack fully down to start of lift. Time out of solution: start of lift to rack fully down (PS-4410). |   |   |
| Change a lift start on sheet Cycle or a drip on sheet Limits and every check follows. |   |   |
| VB1 is the valve body rack that goes to Hard A, VB2 the one that goes to Hard B, PB the pipe bracket rack. |   |   |

**Sheet: Cycle**

| One repeating cycle: 2 VB racks and 1 PB rack, 34 moves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cycle time 0 is the PB rack lifting off the load stand. VB1 is the rack for Hard A, VB2 the rack for Hard B. The next cycle starts at 41:08 (2,468 s). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job start is the latest moment for JOB\_START. Blue = design input (lift start). Drip comes from sheet Limits. Everything else is worked out from sheets Move data and Limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle length, s |   |   | 2468 |   | Racks per 24 h |   | 105.024 |   | Spec 3.1 asks for 105 |   |   |   |   |   |   |
| # | Rack | Job start<br>m:ss | Lift start<br>m:ss | From |   | To |   | Drip<br>s | Rack down<br>m:ss | Robot free<br>m:ss | JOB\_NO | Lift start<br>s | Loaded travel<br>s | Rack down<br>s | Robot free<br>s |
| 1 | PB | 0:40:58.500000 | 0:00:00 | 1 | Load | 2 | Clean | 0 | 0:00:22.800000 | 0:00:27.800000 | 102 | 0 | 3.8 | 22.8 | 27.8 |
| 2 | VB1 | 0:00:30.400000 | 0:00:39 | 5 | Rinse 2 | 6 | Deox | 5 | 0:01:06.600000 | 0:01:11.600000 | 506 | 39 | 3.6 | 66.6 | 71.6 |
| 3 | PB | 0:01:14.600000 | 0:01:28 | 14 | Dryer | 15 | Unload | 0 | 0:01:51.200000 | 0:01:56.200000 | 1415 | 88 | 4.2 | 111.2 | 116.2 |
| 4 | VB2 | 0:01:58.800000 | 0:02:07 | 13 | DI rinse | 14 | Dryer | 10 | 0:02:40 | 0:02:45 | 1314 | 127 | 4 | 160 | 165 |
| 5 | VB1 | 0:02:56.600000 | 0:03:10 | 6 | Deox | 7 | Rinse 3 | 20 | 0:03:52.600000 | 0:03:57.600000 | 607 | 190 | 3.6 | 232.6 | 237.6 |
| 6 | VB1 | 0:04:00 | 0:04:08 | 9 | Hard A | 11 | Rinse 4 | 20 | 0:04:52.500000 | 0:04:57.500000 | 911 | 248 | 5.5 | 292.5 | 297.5 |
| 7 | VB1 | 0:04:58.100000 | 0:05:08 | 7 | Rinse 3 | 9 | Hard A | 5 | 0:05:37.600000 | 0:05:42.600000 | 709 | 308 | 5.6 | 337.6 | 342.6 |
| 8 | PB | 0:05:58.800000 | 0:06:11 | 2 | Clean | 3 | Rinse 1 | 30 | 0:07:03.800000 | 0:07:08.800000 | 203 | 371 | 3.8 | 423.8 | 428.8 |
| 9 | VB1 | 0:07:10.800000 | 0:07:24 | 11 | Rinse 4 | 13 | DI rinse | 5 | 0:07:53.200000 | 0:07:58.200000 | 1113 | 444 | 5.2 | 473.2 | 478.2 |
| 10 | PB | 0:08:01.100000 | 0:08:16 | 3 | Rinse 1 | 4 | Etch | 5 | 0:08:43.600000 | 0:08:48.600000 | 304 | 496 | 3.6 | 523.6 | 528.6 |
| 11 | PB | 0:08:51.500000 | 0:09:01 | 8 | Type II | 11 | Rinse 4 | 30 | 0:09:57.300000 | 0:10:02.300000 | 811 | 541 | 7.3 | 597.3 | 602.3 |
| 12 | VB2 | 0:10:05.100000 | 0:10:20 | 1 | Load | 2 | Clean | 0 | 0:10:42.800000 | 0:10:47.800000 | 102 | 620 | 3.8 | 642.8 | 647.8 |
| 13 | PB | 0:10:50.200000 | 0:10:58 | 4 | Etch | 5 | Rinse 2 | 11 | 0:11:31.600000 | 0:11:36.600000 | 405 | 658 | 3.6 | 691.6 | 696.6 |
| 14 | VB2 | 0:11:38.800000 | 0:11:53 | 14 | Dryer | 15 | Unload | 0 | 0:12:16.200000 | 0:12:21.200000 | 1415 | 713 | 4.2 | 736.2 | 741.2 |
| 15 | PB | 0:12:30.700000 | 0:12:46 | 5 | Rinse 2 | 6 | Deox | 5 | 0:13:13.600000 | 0:13:18.600000 | 506 | 766 | 3.6 | 793.6 | 798.6 |
| 16 | VB1 | 0:13:20.600000 | 0:13:33 | 13 | DI rinse | 14 | Dryer | 10 | 0:14:06 | 0:14:11 | 1314 | 813 | 4 | 846 | 851 |
| 17 | PB | 0:15:03.600000 | 0:15:17 | 6 | Deox | 7 | Rinse 3 | 20 | 0:15:59.600000 | 0:16:04.600000 | 607 | 917 | 3.6 | 959.6 | 964.6 |
| 18 | PB | 0:16:07.100000 | 0:16:17 | 11 | Rinse 4 | 12 | Hot DI seal | 5 | 0:16:44.600000 | 0:16:49.600000 | 1112 | 977 | 3.6 | 1004.6 | 1009.6 |
| 19 | PB | 0:16:52.300000 | 0:17:03 | 7 | Rinse 3 | 8 | Type II | 5 | 0:17:30.900000 | 0:17:35.900000 | 708 | 1023 | 3.9 | 1050.9 | 1055.9 |
| 20 | VB2 | 0:20:10.800000 | 0:20:22 | 2 | Clean | 3 | Rinse 1 | 30 | 0:21:14.800000 | 0:21:19.800000 | 203 | 1222 | 3.8 | 1274.8 | 1279.8 |
| 21 | VB1 | 0:21:53.200000 | 0:22:09 | 14 | Dryer | 15 | Unload | 0 | 0:22:32.200000 | 0:22:37.200000 | 1415 | 1329 | 4.2 | 1352.2 | 1357.2 |
| 22 | VB2 | 0:22:48 | 0:23:05 | 3 | Rinse 1 | 4 | Etch | 5 | 0:23:32.600000 | 0:23:37.600000 | 304 | 1385 | 3.6 | 1412.6 | 1417.6 |
| 23 | VB2 | 0:24:16.500000 | 0:24:21 | 4 | Etch | 5 | Rinse 2 | 11 | 0:24:54.600000 | 0:24:59.600000 | 405 | 1461 | 3.6 | 1494.6 | 1499.6 |
| 24 | VB2 | 0:25:53.500000 | 0:25:58 | 5 | Rinse 2 | 6 | Deox | 5 | 0:26:25.600000 | 0:26:30.600000 | 506 | 1558 | 3.6 | 1585.6 | 1590.6 |
| 25 | VB2 | 0:28:24.500000 | 0:28:29 | 6 | Deox | 7 | Rinse 3 | 20 | 0:29:11.600000 | 0:29:16.600000 | 607 | 1709 | 3.6 | 1751.6 | 1756.6 |
| 26 | VB2 | 0:29:19 | 0:29:28 | 10 | Hard B | 11 | Rinse 4 | 20 | 0:30:10.800000 | 0:30:15.800000 | 1011 | 1768 | 3.8 | 1810.8 | 1815.8 |
| 27 | VB2 | 0:30:16.100000 | 0:30:26 | 7 | Rinse 3 | 10 | Hard B | 5 | 0:30:57.400000 | 0:31:02.400000 | 710 | 1826 | 7.4 | 1857.4 | 1862.4 |
| 28 | VB1 | 0:31:05 | 0:31:19 | 1 | Load | 2 | Clean | 0 | 0:31:41.800000 | 0:31:46.800000 | 102 | 1879 | 3.8 | 1901.8 | 1906.8 |
| 29 | PB | 0:31:49.100000 | 0:32:04 | 12 | Hot DI seal | 13 | DI rinse | 30 | 0:32:56.800000 | 0:33:01.800000 | 1213 | 1924 | 3.8 | 1976.8 | 1981.8 |
| 30 | PB | 0:33:55.500000 | 0:34:00 | 13 | DI rinse | 14 | Dryer | 10 | 0:34:33 | 0:34:38 | 1314 | 2040 | 4 | 2073 | 2078 |
| 31 | VB1 | 0:36:32.300000 | 0:36:49 | 2 | Clean | 3 | Rinse 1 | 30 | 0:37:41.800000 | 0:37:46.800000 | 203 | 2209 | 3.8 | 2261.8 | 2266.8 |
| 32 | VB2 | 0:37:48.800000 | 0:38:02 | 11 | Rinse 4 | 13 | DI rinse | 5 | 0:38:31.200000 | 0:38:36.200000 | 1113 | 2282 | 5.2 | 2311.2 | 2316.2 |
| 33 | VB1 | 0:38:39.100000 | 0:38:54 | 3 | Rinse 1 | 4 | Etch | 5 | 0:39:21.600000 | 0:39:26.600000 | 304 | 2334 | 3.6 | 2361.6 | 2366.6 |
| 34 | VB1 | 0:40:05.500000 | 0:40:10 | 4 | Etch | 5 | Rinse 2 | 11 | 0:40:43.600000 | 0:40:48.600000 | 405 | 2410 | 3.6 | 2443.6 | 2448.6 |
|   | Moves checked OK |   |   | 34 of 34 |   |   |   |   |   |   |   |   |   |   |   |
|   | Robot carrying or working, share of cycle |   |   |   |   |   |   | 0.5944 |   |   |   |   |   |   |   |
|   | Smallest spare time before a job, s |   |   |   |   |   |   | 0.3 |   |   |   |   |   |   |   |
|   | The two smallest spares (rows with lift at 4:08 and 29:28) are the hard-cell changeovers. If a cell runs late there, the PLC may cut the drip at 9 or 10 from 20 s to not less than 10 s before the lift ends. That gives back up to 10 s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tank times**

| Time of each rack in each tank against PS-4410 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Time in a tank runs from rack fully down to start of lift (PS-4410 note 1). All values come from sheet Cycle. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rack | Station | Step | Rack down<br>m:ss | Lift start<br>m:ss | Time in tank<br>s | Time in tank<br>m:ss | Min<br>s | Max<br>s | Over min by<br>s | Under max by<br>s | Share of max | Check | Remark |
| VB1 | 2 | Clean | 0:31:41.800000 | 0:36:49 | 307.2 | 0:05:07.200000 | 300 | 600 | 7.2 | 292.8 | 0.512 | OK |   |
| VB1 | 3 | Rinse 1 | 0:37:41.800000 | 0:38:54 | 72.2 | 0:01:12.200000 | 60 | 300 | 12.2 | 227.8 | 0.2407 | OK |   |
| VB1 | 4 | Etch | 0:39:21.600000 | 0:40:10 | 48.4 | 0:00:48.400000 | 45 | 70 | 3.4 | 21.6 | 0.6914 | OK |   |
| VB1 | 5 | Rinse 2 | 0:40:43.600000 | 0:00:39 | 63.4 | 0:01:03.400000 | 60 | 180 | 3.4 | 116.6 | 0.3522 | OK |   |
| VB1 | 6 | Deox | 0:01:06.600000 | 0:03:10 | 123.4 | 0:02:03.400000 | 120 | 300 | 3.4 | 176.6 | 0.4113 | OK |   |
| VB1 | 7 | Rinse 3 | 0:03:52.600000 | 0:05:08 | 75.4 | 0:01:15.400000 | 60 | 360 | 15.4 | 284.6 | 0.2094 | OK |   |
| VB1 | 9 | Hard A | 0:05:37.600000 | 0:04:08 | 2378.4 | 0:39:38.400000 | 2376 | 2545 | 2.4 | 166.6 | 0.9345 | OK | Full current 36:00. Lift 13 s after current zero, limit 180 s. |
| VB1 | 11 | Rinse 4 | 0:04:52.500000 | 0:07:24 | 151.5 | 0:02:31.500000 | 120 | 900 | 31.5 | 748.5 | 0.1683 | OK |   |
| VB1 | 13 | DI rinse | 0:07:53.200000 | 0:13:33 | 339.8 | 0:05:39.800000 | 60 | 360 | 279.8 | 20.2 | 0.9439 | OK |   |
| VB1 | 14 | Dryer | 0:14:06 | 0:22:09 | 483 | 0:08:03 | 480 | 1200 | 3 | 717 | 0.4025 | OK |   |
| VB2 | 2 | Clean | 0:10:42.800000 | 0:20:22 | 579.2 | 0:09:39.200000 | 300 | 600 | 279.2 | 20.8 | 0.9653 | OK |   |
| VB2 | 3 | Rinse 1 | 0:21:14.800000 | 0:23:05 | 110.2 | 0:01:50.200000 | 60 | 300 | 50.2 | 189.8 | 0.3673 | OK |   |
| VB2 | 4 | Etch | 0:23:32.600000 | 0:24:21 | 48.4 | 0:00:48.400000 | 45 | 70 | 3.4 | 21.6 | 0.6914 | OK |   |
| VB2 | 5 | Rinse 2 | 0:24:54.600000 | 0:25:58 | 63.4 | 0:01:03.400000 | 60 | 180 | 3.4 | 116.6 | 0.3522 | OK |   |
| VB2 | 6 | Deox | 0:26:25.600000 | 0:28:29 | 123.4 | 0:02:03.400000 | 120 | 300 | 3.4 | 176.6 | 0.4113 | OK |   |
| VB2 | 7 | Rinse 3 | 0:29:11.600000 | 0:30:26 | 74.4 | 0:01:14.400000 | 60 | 360 | 14.4 | 285.6 | 0.2067 | OK |   |
| VB2 | 10 | Hard B | 0:30:57.400000 | 0:29:28 | 2378.6 | 0:39:38.600000 | 2376 | 2545 | 2.6 | 166.4 | 0.9346 | OK | Full current 36:00. Lift 14 s after current zero, limit 180 s. |
| VB2 | 11 | Rinse 4 | 0:30:10.800000 | 0:38:02 | 471.2 | 0:07:51.200000 | 120 | 900 | 351.2 | 428.8 | 0.5236 | OK |   |
| VB2 | 13 | DI rinse | 0:38:31.200000 | 0:02:07 | 283.8 | 0:04:43.800000 | 60 | 360 | 223.8 | 76.2 | 0.7883 | OK |   |
| VB2 | 14 | Dryer | 0:02:40 | 0:11:53 | 553 | 0:09:13 | 480 | 1200 | 73 | 647 | 0.4608 | OK |   |
| PB | 2 | Clean | 0:00:22.800000 | 0:06:11 | 348.2 | 0:05:48.200000 | 300 | 600 | 48.2 | 251.8 | 0.5803 | OK |   |
| PB | 3 | Rinse 1 | 0:07:03.800000 | 0:08:16 | 72.2 | 0:01:12.200000 | 60 | 300 | 12.2 | 227.8 | 0.2407 | OK |   |
| PB | 4 | Etch | 0:08:43.600000 | 0:10:58 | 134.4 | 0:02:14.400000 | 120 | 150 | 14.4 | 15.6 | 0.896 | OK |   |
| PB | 5 | Rinse 2 | 0:11:31.600000 | 0:12:46 | 74.4 | 0:01:14.400000 | 60 | 180 | 14.4 | 105.6 | 0.4133 | OK |   |
| PB | 6 | Deox | 0:13:13.600000 | 0:15:17 | 123.4 | 0:02:03.400000 | 120 | 300 | 3.4 | 176.6 | 0.4113 | OK |   |
| PB | 7 | Rinse 3 | 0:15:59.600000 | 0:17:03 | 63.4 | 0:01:03.400000 | 60 | 360 | 3.4 | 296.6 | 0.1761 | OK |   |
| PB | 8 | Type II | 0:17:30.900000 | 0:09:01 | 1958.1 | 0:32:38.100000 | 1911 | 2080 | 47.1 | 121.9 | 0.9414 | OK | Full current 30:00. Lift 58 s after current zero, limit 180 s. |
| PB | 11 | Rinse 4 | 0:09:57.300000 | 0:16:17 | 379.7 | 0:06:19.700000 | 120 | 900 | 259.7 | 520.3 | 0.4219 | OK |   |
| PB | 12 | Hot DI seal | 0:16:44.600000 | 0:32:04 | 919.4 | 0:15:19.400000 | 900 | 1200 | 19.4 | 280.6 | 0.7662 | OK |   |
| PB | 13 | DI rinse | 0:32:56.800000 | 0:34:00 | 63.2 | 0:01:03.200000 | 60 | 360 | 3.2 | 296.8 | 0.1756 | OK |   |
| PB | 14 | Dryer | 0:34:33 | 0:01:28 | 483 | 0:08:03 | 480 | 1200 | 3 | 717 | 0.4025 | OK |   |
| Racks and tanks inside limits |   |   |   |   | 31 of 31 |   |   |   |   |   |   |   |   |
| Tank by tank: is there ever more than one rack in a station? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Station | Step | Racks per cycle | Occupied<br>s | Share of cycle | Shortest gap between racks<br>s | Check |   |   |   |   |   |   |
|   | 2 | Clean | 3 | 1234.6 | 0.5002 | 271.8 | OK |   |   |   |   |   |   |
|   | 3 | Rinse 1 | 3 | 254.6 | 0.1032 | 557.8 | OK |   |   |   |   |   |   |
|   | 4 | Etch | 3 | 231.2 | 0.0937 | 581.6 | OK |   |   |   |   |   |   |
|   | 5 | Rinse 2 | 3 | 201.2 | 0.0815 | 652.6 | OK |   |   |   |   |   |   |
|   | 6 | Deox | 3 | 370.2 | 0.15 | 603.6 | OK |   |   |   |   |   |   |
|   | 7 | Rinse 3 | 3 | 213.2 | 0.0864 | 651.6 | OK |   |   |   |   |   |   |
|   | 8 | Type II | 1 | 1958.1 | 0.7934 | 509.9 | OK |   |   |   |   |   |   |
|   | 9 | Hard A | 1 | 2378.4 | 0.9637 | 89.6 | OK |   |   |   |   |   |   |
|   | 10 | Hard B | 1 | 2378.6 | 0.9638 | 89.4 | OK |   |   |   |   |   |   |
|   | 11 | Rinse 4 | 3 | 1002.4 | 0.4062 | 153.3 | OK |   |   |   |   |   |   |
|   | 12 | Hot DI seal | 1 | 919.4 | 0.3725 | 1548.6 | OK |   |   |   |   |   |   |
|   | 13 | DI rinse | 3 | 686.8 | 0.2783 | 271.2 | OK |   |   |   |   |   |   |
|   | 14 | Dryer | 3 | 1519 | 0.6155 | 72 | OK |   |   |   |   |   |   |
|   | The gap is from start of lift of one rack to the next rack fully down. 19 s is the least that a lift and a lower take. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cycle chart**

- The cycle as a chart: where each rack is, and what the robot is doing

**Sheet: Drip**

| Drip: 30 s over every tank, and what the line can do instead |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Out of solution = lift 10 s + drip + travel + lower 9 s. Drag-out is the 14 January trial in PS-4410, straight line between its points. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Step | Longest normal loaded travel<br>s | Max out of solution<br>s | Out of solution with 30 s drip | 30 s fits the sheet? | Longest drip the sheet allows<br>s | Min drip<br>s | Timetable drip<br>s | Drag-out, 10 s drip<br>mL | Drag-out, timetable<br>mL | Drag-out, 30 s<br>mL | Racks per cycle | Why |
| 2 | Clean | 3.8 | 60 | 52.8 | yes | 37 | 10 | 30 | 430 | 240 | 240 | 3 | Cleaner. 30 s fits. |
| 3 | Rinse 1 | 3.6 | 60 | 52.6 | yes | 37 | 5 | 5 | rinse | rinse | rinse | 3 | Rinse water comes off. Longer drip saves no bath and costs robot time. |
| 4 | Etch | 3.6 | 35 | 52.6 | NO | 12 | 8 | 11 | 470 | 455 | 260 | 3 | 30 s would hold the rack 52.6 s in the air against 35 s. Etch film keeps working. |
| 5 | Rinse 2 | 3.6 | 60 | 52.6 | yes | 37 | 5 | 5 | rinse | rinse | rinse | 3 | Rinse water. |
| 6 | Deox | 3.6 | 45 | 52.6 | NO | 22 | 10 | 20 | 410 | 270 | 225 | 3 | 30 s would be 52.6 s against 45 s: deox stain. |
| 7 | Rinse 3 | 7.4 | 60 | 56.4 | yes | 33 | 5 | 5 | rinse | rinse | rinse | 3 | Rinse water. Also keeps the hard-cell changeover short. |
| 8 | Type II | 7.3 | 60 | 56.3 | yes | 33 | 10 | 30 | 560 | 300 | 300 | 1 | 30 s fits. |
| 9 | Hard A | 5.5 | 60 | 54.5 | yes | 35 | 10 | 20 | 520 | 340 | 280 | 1 | Cell changeover: 20 s is the most that still makes 105 a day (see below). |
| 10 | Hard B | 3.8 | 60 | 52.8 | yes | 37 | 10 | 20 | 520 | 340 | 280 | 1 | As Hard A. |
| 11 | Rinse 4 | 5.2 | 60 | 54.2 | yes | 35 | 5 | 5 | rinse | rinse | rinse | 3 | Rinse water. |
| 12 | Hot DI seal | 3.8 | 60 | 52.8 | yes | 37 | 10 | 30 | 400 | 235 | 235 | 1 | 30 s fits. |
| 13 | DI rinse | 4 | 90 | 53 | yes | 60 | 10 | 10 | rinse | rinse | rinse | 3 | DI water. Sheet minimum. |
|   | Bath carried over per cycle, mL |   |   |   |   |   |   |   | 5930 | 4110 | 3270 |   |   |
|   | Against 10 s drip |   |   |   |   |   |   |   |   | -0.3069 | -0.4486 |   |   |
| What 30 s does to the rate: the hard-cell changeover alone |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Step | 30 s everywhere | Timetable | Sheet minimum | Remark |   |   |   |   |   |   |   |   |
|   | Rack down to ready for lift (min time, Limits) | 2376 | 2376 | 2376 | 10 + 165 + 2,160 + 30 + 8 s, plus 3 s |   |   |   |   |   |   |   |   |
|   | Lift 9 to 11: lift + drip + travel + lower + release | 59.5 | 49.5 | 39.5 |   |   |   |   |   |   |   |   |   |
|   | Handshake, empty run 11 to 7, engage | 9.9 | 9.9 | 9.9 |   |   |   |   |   |   |   |   |   |
|   | Next rack 7 to 9: lift + drip + travel + lower | 54.6 | 29.6 | 29.6 |   |   |   |   |   |   |   |   |   |
|   | Shortest cycle the hard cells allow, s | 2500 | 2465 | 2455 | One rack per hard cell per cycle |   |   |   |   |   |   |   |   |
|   | Most racks in 24 h, two VB to one PB | 103.68 | 105.152 | 105.58 | Spec 3.1: 105. Even at the sheet minimum the line tops out under 106. |   |   |   |   |   |   |   |   |

**Sheet: States**

| State and transition table |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Names are the ones used in the design description. Program: Std = standard program, F = safety program. A dash means no extra guard or action. |   |   |   |   |   |   |
| State | What it means, outputs | Leaves on | Only if | Action on the way | Next state | Program |
| LINE MODE (FB\_LineMode) |   |   |   |   |   |   |
| M0 INIT | CPU start or return of power. No job, no rectifier start, KE-1..3 = 0. | Start-up checks done | Robot heartbeat live, gateway count live, retained rack map passes its checksum | Compare rack map with PX-201..215 and PX-301. Work out every elapsed time from UTC time-in. Apply overrun table. | M1 if map agrees, M1 with map query on HMI if not | Std |
| M1 STOPPED | Line idle or stopped. Tank clocks run. No robot jobs. | START (SB-403, or second press of the button that made the reset) | No trip latched, robot AUTO, map agreed, services healthy | No racks in process: start timetable at cycle time 0. Racks in process: go and plan first. | M2 if empty, M3 if racks in process | Std |
| M2 TIMETABLE | Normal running. One timetable row after another. Jobs released only through the gate check (interlocks I-01 to I-14). | Row overdue by more than LATE\_MAX (5 s), or any rack predicted to pass a limit, or a rack marked OFF ROUTE | - | Stop releasing timetable rows. Build plan. | M3 | Std |
| M2 TIMETABLE |   | Run selection changed (MIX, VB ONLY, PB ONLY, RUN DOWN) | - | Slots not wanted are left empty from the next load move on. Racks in process are not touched. | M2 | Std |
| M2 TIMETABLE |   | Run down selected and last rack out | No rack in stations 1-14 or jaws | Timetable clock stops | M1 | Std |
| M3 RECOVERY | Planner owns the job list. No new loads except on slots the rejoin has fitted. | Plan shows all racks back on their slots | Last early move done | Set the common delay. Release timetable rows again. | M2 | Std |
| M3 RECOVERY |   | Rejoin finds no common delay under DELAY\_MAX (1,500 s) | - | Stay on planner. Refill: load only those slots that fit round the plan. | M2 when the last old rack is out | Std |
| M4 HOLD | Robot HOLD bit set. Standard program stop, not a safety function. Nobody may enter on it. | HOLD pressed on HMI, or any fault in the stop table that calls for HOLD | - | HOLD = 1. Shuttles stay. Rectifiers stay. Keep replanning every 5 s. | M4 | Std |
| M4 HOLD |   | START | Cause cleared | HOLD = 0, new plan, then CONTINUE if a job is held, or JOB\_START | M3 | Std |
| M5 ENTRY PREPARE | Entry asked for at SB-414 or SB-415. Lamp HL-411/412 flashes. HMI shows minutes to wait. | Window found | Robot empty and idle; trial plan with the robot away for VISIT\_PLAN (5:00) loses no rack and breaks no etch, deoxidize, Rinse 3 or anodize limit | Until then no rack is put into etch or loaded. Park robot with MOVE\_EMPTY. Ask safety program for entry. | M6 | Std |
| M5 ENTRY PREPARE |   | Request cancelled at HMI, or 15 min with no window | - | Lamp off. Back to the timetable. | M2 or M3 | Std |
| M6 ENTRY OPEN | Protective stop on. Gate unlocked. Lamp steady. Rectifiers stay on. Visit clock shown, amber at 4:00, horn at 4:30. | Gates closed and locked, both resets made | Safety program reports no trip | Make new plan while waiting for START | M9 | F + Std |
| M7 PROTECTIVE STOP | Robot halted in about 0.6 s, drives live. K11 off, shuttles dead. K12 on, rectifiers and gripper alive. Tank clocks run. | Cause cleared and both resets made | Safety program reports no trip | Replan every 5 s during the stop, assuming a restart now, so the HMI always shows what would be lost | M9 | F + Std |
| M8 E-STOP | Robot Cat 1 stop, drives off. K11 and K12 off. Rectifier contactors open, current zero in under 0.5 s. KE-1..3 set to 0. | Button pulled out, all guards closed, both resets made | Safety program reports no trip | Stamp CurrentZeroAt for each cell that had current. Robot: reset, drives on, path regain at 250 mm/s. | M9 | F + Std |
| M9 READY TO START | No trip. K11, K12 on. Robot ready 5.0 s after the stop bit clears. Horn 3 s. | START within 60 s | As M1 | Rack in jaws: CONTINUE. Jaws empty: new JOB\_START with the first job of the plan (the robot drops the held job). Cells: restart per rectifier table. | M3 | Std |
| M9 READY TO START |   | 60 s without START | - | Stay stopped, tank clocks run | M1 | Std |
| M10 MANUAL T1 | Keyed switch at robot cabinet in T1. 250 mm/s, enabling device. PLC issues no jobs. Jaws follow the pendant through the PLC, interlocks I-05 to I-08 still apply. | Switch back to AUTO | Gates closed, both resets made, rack map confirmed on HMI against PX-201..215 | Update rack map by station picked on HMI. Plan. | M9 | F + Std |
| M11 ON BATTERY | UPS-1 = 1. Robot, rectifiers, S1, S2 dead. PLC, HMI and switches live up to 20 min. | UPS-1 = 0 | Power back for 10 s | As M0, then as after an E-stop | M0 | Std |
| M11 ON BATTERY |   | UPS-1 = 1 for 15 min | - | Write rack map and records once more. No other action. | M11 | Std |
| ANY AUTO STATE |   | Light curtain, gate, PROFIsafe loss | - | Protective stop (safety program, no standard code in the path) | M7 | F |
| ANY STATE |   | E-stop | - | Emergency stop (safety program) | M8 | F |
| ANY STATE |   | UPS-1 = 1 | - | All KE = 0, stamp CurrentZeroAt, save map | M11 | Std |
| ROBOT JOB (FB\_RobotJob) |   |   |   |   |   |   |
| J0 IDLE | JOB\_START = 0. BUSY = 0. | Job handed over by dispatcher | Gate check passed, heartbeat live | Write JOB\_NO, DRIP and a new JOB\_ID (last + 1, never 0) | J1 | Std |
| J1 SET UP | Words stable for 100 ms | Timer | - | JOB\_START = 1 | J2 | Std |
| J2 WAIT ACCEPT | Old JOB\_DONE may still be on for 200 to 400 ms. It is ignored here. | JOB\_BUSY = 1 | JOB\_ID\_ECHO = JOB\_ID | JOB\_START = 0. From here JOB\_DONE counts. | J3 | Std |
| J2 WAIT ACCEPT |   | 1.0 s without BUSY, or echo wrong | - | JOB\_START = 0. Try once more with a new JOB\_ID, then alarm and HOLD. | J0 or J8 | Std |
| J3 TO FROM | PHASE 1 | PHASE = 2 | AT\_STATION = FROM, PX(FROM) = 1, cell interlock if FROM is 8, 9 or 10 | Gripper: clamp | J4 | Std |
| J4 PICK | PHASE 2, 3, 4 | PHASE = 3 and PX(FROM) goes to 0 | PX-301 = 1, ZS-301C = 1 | Stamp time out, start out-of-solution clock. Rack map: rack is in the jaws. | J5 | Std |
| J4 PICK |   | PHASE = 3 for 10 s but PX(FROM) still 1 | - | Rack did not lift. HOLD. | J8 | Std |
| J5 CARRY | PHASE 4, 5, 6. DRIP may be changed until PHASE leaves 3. | PHASE = 7 | AT\_STATION = TO, PX(TO) = 1 | Stamp time in. Rack map: rack is at TO. Gripper: open. | J6 | Std |
| J5 CARRY |   | PX-301 = 0 or ZS-301C = 0 | - | Rack lost from jaws. HOLD. Drop KE of the station under the robot if 8, 9 or 10. | J8 | Std |
| J6 RELEASE | PHASE 7 | JOB\_BUSY = 0 and JOB\_DONE = 1 | JOB\_ID\_ECHO = JOB\_ID, ZS-301O = 1, PX-301 = 0, PX(TO) = 1 | Job closed. Write job record. | J0 | Std |
| J7 HELD | Protective stop, E-stop or HOLD during a job | Restart, PHASE 3 to 7, or PX-301 = 1 | Robot ready | CONTINUE pulse 500 ms. The job can only finish at its own TO, which has been kept free. | State it left | Std |
| J7 HELD |   | Restart, PHASE 0 or 1 and PX-301 = 0 | Robot ready | Job void. New JOB\_START from the new plan. | J0 | Std |
| J7 HELD |   | Restart, PHASE 2, PX-301 = 1 or ZS-301O = 0 | Robot ready | CONTINUE, then let the job finish | J4 | Std |
| J8 JOB FAULT | Phase watchdog (element time + 3 s), map or jaw mismatch, robot fault | Fault reset on HMI | Operator confirms where the rack is | Map corrected, plan again | J0 | Std |
| J9 LINK LOST | Heartbeat unchanged for 500 ms. Status words are stale and are not used. YV-301 is left as it is. | Heartbeat moves again for 2 s | JOB\_ID\_ECHO = JOB\_ID, BUSY = 0, DONE = 1, PX(TO) = 1 | Job closed with PX times | J0 | Std |
| J9 LINK LOST |   | Heartbeat moves again for 2 s | BUSY = 1 and echo is ours | Carry on with the job | State given by PHASE | Std |
| J9 LINK LOST |   | Anything else | - | Ask operator where the rack is | J8 | Std |
| ANODIZE CELL (FB\_Cell, one each for 8, 9, 10) |   |   |   |   |   |   |
| C0 EMPTY | KE = 0, COMMAND = 0 | Job to this station accepted | KZ = 1, KE = 0 | - | C1 | Std |
| C1 RECEIVING | KE = 0. Rack coming down. | PX = 1 and PHASE = 7 | - | - | C2 | Std |
| C2 WAIT TO START | Rack seated, no current | Start permitted | Hood, level, agitation, bath temperature and gateway healthy. For 9 and 10: the other hard cell is not in C2 with KE on, C3 or C4 | KE = 1, write SETPOINT\_A, COMMAND = 1. Timer T\_FULL = target minus time already done. | C3 | Std |
| C3 CONTACT CHECK | Unit STATE 1, 10 s. Robot is letting go (5 s). | STATE = 2 | KC = 1 and ZS-301O = 1 not later than 8 s after RUN | - | C4 | Std |
| C3 CONTACT CHECK |   | Jaws not open at 8 s, or KC = 0 at 12 s, or code 11 | - | KE = 0 | C9 | Std |
| C4 RAMP UP | 60 s (RC-1) or 165 s (RC-2, RC-3). Not counted as coating time. | STATE = 3 | OUTPUT\_A at or above 95 % of setpoint | Stamp time at full current | C5 | Std |
| C5 HOLD | T\_FULL counts. PLC adds up its own amp-minutes from OUTPUT\_A. | T\_FULL reached | - | COMMAND = 2 | C6 | Std |
| C5 HOLD |   | T\_FULL reached while the robot is stopped | HOLD\_EXT\_MAX greater than 0 (default 0, decision 4) | Keep current on until the robot is back or HOLD\_EXT\_MAX is used up, then COMMAND = 2 | C5, then C6 | Std |
| C5 HOLD |   | KF = 0 with code 14, 17 or 30; KE lost; STATE = 9 | - | KE = 0, stamp CurrentZeroAt, keep T\_FULL | C8 | Std |
| C5 HOLD |   | Gateway count for this unit stops for 1.8 s | KZ = 0 (hardwired proof that current is on) | Alarm. Count T\_FULL on the PLC clock. | C10 | Std |
| C6 RAMP DOWN | 30 s, then 8 s for the relay | KZ = 1 | - | KE = 0. CurrentZeroAt = time KZ closed minus 8 s. | C7 | Std |
| C6 RAMP DOWN |   | 45 s without KZ = 1 | - | KE = 0 (contactor opens). Alarm. Robot stays out until KZ = 1. | C6 | Std |
| C7 READY, NO CURRENT | 3:00 clock from CurrentZeroAt. Robot may engage. | PX = 0 | Rack in jaws | - | C0 | Std |
| C7 READY, NO CURRENT |   | 3:00 passed | - | Rack marked STRIP. It still goes to Rinse 4 when the robot is free. | C7 | Std |
| C8 CURRENT LOST | Part coated. Off clock from CurrentZeroAt. | Ramp can start before 3:00 | RUN + 10 s contact check falls inside 3:00; feeder free; services healthy | FAULT RESET (COMMAND = 3) if needed, then restart for the time left | C2 | Std |

… (19 more rows in the original file)

**Sheet: Interlocks**

| Interlock table |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checked at JOB\_START or at the command, and again for as long as the action lasts. No HMI login removes an interlock. |   |   |   |   |   |   |
| No. | Action | Allowed only if all of this is true | Signals | Program | If it goes away during the action | Why |
| I-01 | Any JOB\_START | Robot AUTO, heartbeat live, no job busy, no stop or HOLD, rack map agrees with PX switches | NET-ROB, NET-ROBF, PX-201..215 | Std | See stop table | Robot must be on speaking terms with the PLC |
| I-02 | Pick from a tank | Minimum time in that tank reached by the time of lift; maximum respected or overrun rule applied | Rack record | Std | - | PS-4410 min and max |
| I-03 | Any loaded job | TO is empty (PX = 0 and map says empty) and stays reserved until the job closes | PX(TO), map | Std | HOLD if PX(TO) comes on before PHASE 6 | One rack per station; a held job can only finish at its own TO |
| I-04 | Any loaded job | FROM to TO is on the PS-4410 route for that rack and status (table ALLOWED\_MOVES) | Rack record | Std | - | URS 4.1, PS-4410 notes 3 to 8 |
| I-05 | Pick from 8, 9, 10 | KZ-n = 1 and KE-n = 0. OUTPUT\_A is never used for this. | KZ-1, KZ-2, KZ-3 | Std | KE is off, so current cannot return | Arc, burned part, hydrogen. Network value can be 2 s old or frozen. |
| I-06 | Put into 8, 9, 10 | KE-n = 0 and KZ-n = 1 | KE, KZ | Std | KE is off, so current cannot come on | As I-05 |
| I-07 | Jaws open | PHASE = 7 live, AT\_STATION = TO, PX(TO) = 1. In T1: PX of the station = 1. | NET-ROB, PX, YV-301 | Std | Jaws stay clamped | A rack is never let go in the air |
| I-08 | Jaws clamp | PHASE = 2 live, AT\_STATION = FROM, PX(FROM) = 1. At 8 to 10 also I-05, in T1 too. | NET-ROB, PX, KZ | Std | - | Stops a pendant pick from a live cell |
| I-09 | RUN, any rectifier | Rack seated and robot in PHASE 7 or gone; bath temperature in band; level OK; hood airflow OK; agitation on and air OK; gateway count live | PX, TT, LS, FS-501, YA, PS-101, GW\_COUNT | Std | Stop table | Service losses, URS 8.1 |
| I-10 | Current above contact check | Jaws open (ZS-301O = 1) within 8 s of RUN | ZS-301O | Std | KE = 0 | Ramp starts at 10 s; the robot must be off the rack by then |
| I-11 | RUN on RC-2 or RC-3 | The other one is not between RUN and the end of its ramp up | STATE 40013 of both, KE | Std | - | Shared feeder FDR-7 |
| I-12 | Put into etch (4) | Rinse 2 free, or free before the rack has to leave; no other rack needs the robot before the etch exit; no other rack reaches a limit before that exit; no entry request waiting | Timetable or planner | Std | - | VB etch window is 25 s wide |
| I-13 | Load (1 to 2) | SH-101A = 1; rack number read and family agrees with the slot; slot wanted | SH-101A, RF-101 | Std | - | Wrong family on a slot would go to the wrong bath |
| I-14 | Unload (14 to 15) | SH-115A = 1 and PX-215 = 0 | SH-115A, PX-215 | Std | Rack waits in dryer, no harm | - |
| I-15 | Shuttle index | K11 on, robot not at that station or jaws clear and arm up, START given since last trip | SH-101M, SH-115M | Std behind K11 | S1 drops, shuttle dead | Shuttle moves where people reach in |
| I-16 | DRIP value | Between the PS-4410 minimum and the maximum worked out for that job (sheet Drip) | Recipe | Std | Value is clipped and logged | Out-of-solution limit |
| I-17 | Heater on 2, 4, 6, 12 | Level switch healthy; temperature reading valid | LS, TT, KM | Std | KM = 0 | Dry heater |
| I-18 | Put into 2, 4, 6, 12, 13, 14 | Bath temperature in the PS-4410 band (13: conductivity under 20 uS/cm) | TT, CT-213 | Std | Rack in the tank carries on and is marked VISUAL | PS-4410 |
| I-19 | Automatic motion | Both gates closed and locked, both curtains clear, all E-stops out, no latched trip | GS, BL, ES (F-DI) | F | Protective or emergency stop | People |
| I-20 | Gate unlock | Protective or emergency stop on for at least 1.5 s | YL-411, YL-412 | F | - | Robot halts in about 0.6 s |
| I-21 | K11 (24V-S1) | As I-19 | Q60.0 | F | Shuttles dead | - |
| I-22 | K12 (24V-S2) | All E-stops out, no E-stop latched | Q60.1 | F | Rectifiers lose ENABLE | URS 6.1 |
| I-23 | Robot motion with a gate open | T1, limited speed, enabling device held | NET-ROBF | F | Protective stop | URS 6.6 done the safe way |

**Sheet: Stops**

| Stop response table |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| What each part of the line does for every kind of stop or fault. Tank clocks run through all of them. S1 and S2 are the 24 V buses switched by K11 and K12. |   |   |   |   |   |   |   |   |   |   |
| No. | Cause | How it is seen | Robot | Rack in the jaws | Shuttles | Rectifiers | Reset from | Back to running | Racks | Program |
| S-01 | Light curtain broken (load or unload) | BL-401, BL-402 | Protective stop, about 0.6 s, drives live | Held | Dead (S1) | Keep running. Hold ends on time, ramp down, 3:00 clock starts. | SB-413 (unload) or SB-411 / SB-416 (load), then the other side of the dryer | START, robot moves 5.0 s after the stop bit clears at the earliest | Plan from the state at restart. Rack in jaws goes first. | F, then Std |
| S-02 | Gate opened after a granted request | SB-414/415, then GS-411/412 | Already parked empty. Protective stop before unlock. | None, by design | Dead (S1) | Keep running | Button at the gate used, then the other side of the dryer | START | Window was chosen so that nothing is lost | F, then Std |
| S-03 | Gate opened without a request, or escape handle pulled | GS-411, GS-412 | Protective stop | Held | Dead (S1) | Keep running | As S-02 | START | As S-01 | F, then Std |
| S-04 | E-stop | ES-401 to 404 | Emergency stop, Cat 1, drives off, brakes on | Held only once the gripper valve is changed (page 1 of the design description) | Dead (S1) | ENABLE gone (S2). Current zero in under 0.5 s, no ramp. | E-stop pulled out, then button at either gate, then the other side of the dryer. Never the HMI. | Robot reset, drives on, path regain at 250 mm/s, then START | Part-coated racks: restart if the ramp can begin inside 3:00. RC-2 and RC-3 can only ramp one after the other: the second ramp cannot begin before 3:05, so with both hard cells part way one VB rack is always lost. | F, then Std |
| S-05 | HOLD pressed on HMI, or HOLD called by a fault | HMI | HOLD bit, same motion as a protective stop, not safety rated | Held | Live | Keep running | Fault acknowledged on HMI | START, then CONTINUE or new job | As S-01 | Std |
| S-06 | Standard PROFINET to the robot lost | Heartbeat unchanged 500 ms, alarm under 1 s | Finishes the job it is on, then waits. If it is at PHASE 2 or 7 it waits there for the jaws. | Arrives at TO and stays clamped: the PLC does not open jaws on stale words | Live | Keep running. No new start. | None | Automatic once the heartbeat is back 2 s and JOB\_ID\_ECHO, BUSY, DONE and PX agree; nobody was let in. Otherwise operator confirms. | No jobs until the link is back. PX switches still show arrivals. | Std |
| S-07 | PROFIsafe to the robot lost | F-communication error | Robot makes a protective stop by itself | Held | Dead (S1) | Keep running | Acknowledge the F-channel with the two resets | START | As S-01 | F, then Std |
| S-08 | Gateway or one rectifier stops talking | GW\_COUNT unchanged 1.8 s, alarm under 2 s | Runs on. Keeps out of that cell unless KZ = 1. | Carries on. If bound for that cell: lands, cell waits in C2. | Live | Unit runs on at its last setpoint. PLC times the hold and ends it with ENABLE if COMMAND 2 is not answered. No start on that unit. | None | Automatic when the count moves for 3 s | Rack leaves on time. Coating time is kept on the PLC clock. | Std |
| S-09 | Rectifier fault 14, 17, 30 | KF = 0, STATE = 9 | Runs on | Carries on | Live | Contactor open. Current lost, off clock runs. | FAULT RESET by PLC, once | Automatic re-ramp inside 3:00 and only one try | Strip if not back in time | Std |
| S-10 | Rectifier fault 21, 22 | KF = 0, STATE = 4 | Runs on | Carries on | Live | Unit ramps itself down. Off clock from current zero. | As S-09 | As S-09. Code 22 needs cooling water back first. | As S-09 | Std |
| S-11 | Contact check fails (11) | KC = 0, code 11 | Runs on | - | Live | Never started | PLC | Second try after 5 s | Second failure: cell out of use, rack back through Deox | Std |
| S-12 | Plant power lost | UPS-1 = 1 | Dead, brakes on | Held only once the gripper valve is changed | Dead | Dead. Zero current relay opens on loss of control power, so KZ = 0 and the robot stays out. | As E-stop | As E-stop. KZ must close before anyone goes near a cell. | Elapsed time from UTC stamps. Over 3:00 off: strip. One ramp at a time on FDR-7. | Std (F when PS-02 returns) |
| S-13 | UPS flat, PLC down | - | Dead | As S-12 | Dead | Dead | As E-stop | Start-up check M0 | Rack map and times are in retained memory, times are UTC, so the outage is counted | Std |
| S-14 | PLC goes to STOP or is restarted | - | PROFIsafe drops: protective stop | Held only once the gripper valve is changed: all outputs fall to 0 | Dead | KE = 0, contactors open | As E-stop | As E-stop | As S-12 | F, then Std |
| S-15 | Plant air under 80 psi (PS-101) | PS-101 = 0 for 2 s | No new job. Job in hand is finished: lowering is the safe way out. | Check valve holds the jaws once the valve is changed | Live | No new start. Air agitation is taken as lost, see S-19. | None | Automatic when air is back 10 s | Plan again | Std |
| S-16 | Gripper air under 75 psi (PS-301) | PS-301 = 0 | Empty: HOLD. Loaded: finish the job. | Check valve as above | Live | Keep running | HMI | START | Plan again | Std |
| S-17 | Anodize hood airflow lost | FS-501 = 0 for 3 s (trip 11,500 cfm). Early warning: FT-501 under 12,500 cfm. | Runs on to take racks out | Carries on | Live | No new start. All three ramp down. Off clocks run. | None | Airflow back 30 s: re-ramp inside 3:00, one hard cell at a time | As S-04 for the racks. No entry granted. Horn if somebody is in the cell. | Std |
| S-18 | Etch and deoxidize hood airflow lost | FS-502 = 0 for 3 s | Runs on. No rack into 4 or 6. Racks in 4 and 6 leave on time. | Carries on, but if bound for 4: HOLD, operator decides | Live | Keep running | None | Automatic, airflow back 30 s | Racks wait in clean and Rinse 1 | Std |
| S-19 | Air agitation lost at 8, 9, 10 | No switch on the I/O list. Taken from PS-101 and from YA output off. | Runs on | Carries on | Live | Type II keeps running, rack marked VISUAL. Hard cells ramp down after 30 s. | None | Re-ramp inside 3:00 | As S-09 | Std |
| S-20 | Chiller trouble | No run feedback on the I/O list. Taken from TT-209, TT-210: over 33.0 F for 60 s. | Runs on | Carries on | Live | No new start in that cell. Rack in the cell carries on, marked for V. Ward. Over 36.0 F: ramp down. | None | Automatic when the bath is under 33.0 F for 5 min | VB goes to the other hard cell if free | Std |
| S-21 | Level low in 8, 9, 10 | LS-208, 209, 210 | Runs on | Carries on | Live | That cell ramps down: part of the rack is dry. No new start. | HMI | After refill, inside 3:00 | As S-09 | Std |
| S-22 | Level low in 2, 4, 6, 12 | LS-202, 204, 206, 212 | No rack in. Rack in the tank leaves on time. | Carries on | Live | - | HMI | After refill | Heater off at once | Std |
| S-23 | Temperature out of band in 2, 4, 6, 12, 14, or DI over 20 uS/cm | TT, CT-213 | No rack in. Rack in the tank leaves on time, marked VISUAL. | Carries on | Live | - | None | Automatic | Racks wait upstream | Std |
| S-24 | Rack lost from the jaws | PX-301 = 0 or ZS-301C = 0 in PHASE 3 to 6 | HOLD | Gone | Live | KE = 0 at that station if it is 8, 9 or 10 | HMI, rack located by a person (gate entry) | START | Rack marked SCRAP or HOLD by the supervisor | Std |
| S-25 | Rack map does not agree with a PX switch | PX against map for 2 s, robot idle | Finish job, then HOLD | Carries on | Live | Keep running | HMI: operator confirms station and rack number | START | Plan again | Std |
| S-26 | Load or unload shuttle not ready | SH-101A, SH-115A | Runs on | Carries on | Live | Keep running | None | Automatic | Load: slot left empty. Unload: rack waits in the dryer. | Std |
| S-27 | HMI or historian down | Watchdog | Runs on | Carries on | Live | Keep running | None | Automatic | Records held in the PLC for 7 days of running and sent later | Std |

**Sheet: June 19**

| The stop of 19 June 2026, replayed with this software |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Start: robot and racks as the log has them at 14:20:10. Light curtain stop, reset at 14:24:40. Times are the PLC clock of the log. |   |   |   |   |   |   |   |   |   |
| A. Result |   |   |   |   |   |   |   |   |   |
| Rack | Where at 14:20:10 | What the software does with it |   |   |   |   | As it happened, \$ | With this software, \$ | Outcome |
| VB-2211 | 4 Etch | Past 1:45 at 14:21:15, with the curtain still broken. Lost before anyone could reset. Moved fourth, through Rinse 1, out wet. |   |   |   |   | 6240 | 6240 | Scrap. No software can save it from this state. |
| VB-2210 | 6 Deox | Third out, to Rinse 2 because Rinse 3 is full. 7:44 in Deox, 15 s inside the 8:00 scrap limit. Then Hard A. |   |   |   |   | 0 | 0 | Good. Visual at unload. |
| PB-0860 | 7 Rinse 3 | Past 6:00 at 14:23:59.6, so not anodized as it is. Second deox 1:01, Rinse 3 1:01, then Type II. |   |   |   |   | 640 | 0 | Good. Second deox on the traveler. |
| VB-2208 | 9 Hard A | Current stays on through the stop. 36:00 complete at 14:22:24. Second out, 15 s inside the 3:00 limit. |   |   |   |   | 1150 | 0 | Good. |
| VB-2209 | 10 Hard B | Current stays on through the stop. 36:00 complete at 14:27:48. Out at 14:28:57, 39 s after current zero. |   |   |   |   | 1150 | 0 | Good. |
| PB-0859 | 11 Rinse 4 | First to move, to clear Rinse 4 for VB-2208. Then seal 18:02. |   |   |   |   | 0 | 0 | Good. |
| Total |   |   |   |   |   |   | 9180 | 6240 | Saved: \$2,940 |
| B. The racks at the stop and at the restart |   |   |   |   |   |   |   |   |   |
| Rack | Station | Rack down | Time in tank at 14:20:10 | First limit | First limit passed at | Loss limit passed at | Time in tank at 14:24:45 | Must be lifted by | What sets it |
| VB-2211 | 4 Etch | 14:19 | 0:00:40 | 0:01:10 | 14:20 | 14:21 | 0:05:15 | already lost | Scrap over 1:45 |
| VB-2210 | 6 Deox | 14:18 | 0:01:25.600000 | 0:05:00 | 14:23 | 14:26 | 0:06:00.600000 | 14:26 | Scrap over 8:00 |
| PB-0860 | 7 Rinse 3 | 14:17 | 0:02:10.400000 | 0:06:00 | 14:23 | none | 0:06:45.400000 | no hurry | Over 6:00 it needs a second deox. More time in rinse adds nothing. |
| VB-2208 | 9 Hard A | 13:43 | 0:36:41 | 3:00 after zero | 14:25 | 14:25 | 0:41:16 | 14:25 | Full current from 13:46:24.0. Zero at 14:22:54.0, plus 3:00. |
| VB-2209 | 10 Hard B | 13:48 | 0:31:16.800000 | 3:00 after zero | 14:31 | 14:31 | 0:35:51.800000 | 14:31 | Full current from 13:51:48.2. Zero at 14:28:18.2, plus 3:00. |
| PB-0859 | 11 Rinse 4 | 14:12 | 0:08:01.500000 | 0:15:00 | 14:27 | none | 0:12:36.500000 | no hurry | Over 15:00 does no harm, but it blocks Rinse 4. |
| C. Every move, in order |   |   |   |   |   |   |   |   |   |
| # | Rack | Job start | From | To | Drip, s | Lift start | Rack down | Time in the tank it left | Why now, and the limit |
| 1 | PB-0859 | 14:24 | 11 Rinse 4 | 12 Hot DI seal | 5 | 14:24 | 14:25 | 0:12:48.800000 | Rinse 4 must be empty before VB-2208 can leave Hard A. Nothing else frees it. |
| 2 | VB-2208 | 14:25 | 9 Hard A | 11 Rinse 4 | 10 | 14:25 | 14:26 | 0:42:09.700000 | 15.3 s before its 3:00 runs out at 14:25:54.0 |
| 3 | VB-2210 | 14:26 | 6 Deox | 5 Rinse 2 | 10 | 14:26 | 14:27 | 0:07:44.500000 | 7:44.5 in Deox. 15.5 s before scrap at 14:26:44.4. Rinse 3 is full, so holding rinse 2 (PS-4410 note 5). |
| 4 | VB-2211 | 14:27 | 4 Etch | 3 Rinse 1 | 11 | 14:27 | 14:27 | 0:07:43.400000 | Scrap. Clears the etch tank as soon as no good rack is waiting on a limit. |
| 5 | VB-2208 | 14:28 | 11 Rinse 4 | 13 DI rinse | 5 | 14:28 | 14:28 | 0:02:01 | 2:01 in Rinse 4. Clears it for VB-2209. |
| 6 | VB-2209 | 14:28 | 10 Hard B | 11 Rinse 4 | 10 | 14:28 | 14:29 | 0:40:03.900000 | 39 s after current zero. Limit 180 s. |
| 7 | VB-2210 | 14:29 | 5 Rinse 2 | 9 Hard A | 5 | 14:29 | 14:30 | 0:02:44.900000 | 2:45 since Deox. Limit 6:00. Hard A is empty since 14:25:49. |
| 8 | VB-2211 | 14:30 | 3 Rinse 1 | 15 Unload | 5 | 14:30 | 14:31 | 0:02:48.200000 | 2:48 in a free rinse. Out wet (PS-4410 note 7). |
| 9 | VB-2208 | 14:31 | 13 DI rinse | 14 Dryer | 10 | 14:31 | 14:32 | 0:02:50.500000 |   |
| 10 | PB-0860 | 14:32 | 7 Rinse 3 | 6 Deox | 5 | 14:33 | 14:33 | 0:15:06.900000 | Second deox: limit 1:00 to 2:00. |
| 11 | PB-0860 | 14:34 | 6 Deox | 7 Rinse 3 | 10 | 14:34 | 14:35 | 0:01:01 | 1:01 in Deox. |
| 12 | PB-0860 | 14:36 | 7 Rinse 3 | 8 Type II | 5 | 14:36 | 14:36 | 0:01:01 | 1:01 in Rinse 3. Type II. |
| 13 | VB-2209 | 14:36 | 11 Rinse 4 | 13 DI rinse | 5 | 14:36 | 14:37 | 0:07:21.200000 | Held back in Rinse 4 until the dryer is nearly free, so DI rinse stays under 6:00. |
| 14 | VB-2208 | 14:40 | 14 Dryer | 15 Unload | 0 | 14:40 | 14:40 | 0:08:01 | 8:01 in the dryer. |
| 15 | VB-2209 | 14:40 | 13 DI rinse | 14 Dryer | 10 | 14:40 | 14:41 | 0:03:24 |   |
| 16 | PB-0859 | 14:43 | 12 Hot DI seal | 13 DI rinse | 30 | 14:43 | 14:44 | 0:18:02 | 18:02 in seal. Limit 15:00 to 20:00. Normal 30 s drip, there is time. |
| 17 | VB-2209 | 14:49 | 14 Dryer | 15 Unload | 0 | 14:49 | 14:49 | 0:08:01 |   |
| 18 | PB-0859 | 14:49 | 13 DI rinse | 14 Dryer | 10 | 14:49 | 14:50 | 0:05:35 | 5:35 in DI rinse. Limit 6:00. |
| 19 | PB-0859 | 14:58 | 14 Dryer | 15 Unload | 0 | 14:58 | 14:58 | 0:08:01 |   |
| 20 | PB-0860 | 15:08 | 8 Type II | 11 Rinse 4 | 10 | 15:08 | 15:09 | 0:31:51 | 30:00 at full current done. |
| 21 | PB-0860 | 15:11 | 11 Rinse 4 | 12 Hot DI seal | 5 | 15:11 | 15:11 | 0:02:01 |   |
| 22 | VB-2210 | 15:11 | 9 Hard A | 11 Rinse 4 | 10 | 15:11 | 15:12 | 0:41:27.400000 | 36:00 at full current done. About 2:00 after current zero. |
| 23 | VB-2210 | 15:14 | 11 Rinse 4 | 13 DI rinse | 5 | 15:14 | 15:14 | 0:02:01 |   |
| 24 | VB-2210 | 15:15 | 13 DI rinse | 14 Dryer | 10 | 15:15 | 15:16 | 0:01:01 |   |
| 25 | VB-2210 | 15:24 | 14 Dryer | 15 Unload | 0 | 15:24 | 15:24 | 0:08:01 |   |
| 26 | PB-0860 | 15:26 | 12 Hot DI seal | 13 DI rinse | 10 | 15:26 | 15:27 | 0:15:01 |   |
| 27 | PB-0860 | 15:28 | 13 DI rinse | 14 Dryer | 10 | 15:28 | 15:28 | 0:01:01 |   |
| 28 | PB-0860 | 15:36 | 14 Dryer | 15 Unload | 0 | 15:36 | 15:37 | 0:08:01 |   |
| D. Why this order: the first moves tried other ways |   |   |   |   |   |   |   |   |   |
|   | First moves |   |   | Lost as well as VB-2211 |   | Extra cost, \$ |   |   | Reason |
|   | PB-0859, VB-2208, VB-2210 (chosen) |   |   | nothing |   | 0 |   |   | All three limits met, with 15 s in hand |
|   | VB-2210, PB-0859, VB-2208 |   |   | VB-2208 |   | 1150 |   |   | Lifts at 14:26:23, 29 s late |
|   | PB-0859, VB-2210, VB-2208 |   |   | VB-2208 |   | 1150 |   |   | Lifts at 14:26:29, 35 s late |
|   | VB-2211 first, then PB-0859, VB-2208 |   |   | VB-2208 and VB-2210 |   | 7390 |   |   | Moving the scrap rack first costs two good ones |
|   | PB-0859, VB-2208, VB-2211, VB-2210 |   |   | VB-2210 |   | 6240 |   |   | VB-2210 lifts at 14:27:15, 30 s late |
| E. What this rests on |   |   |   |   |   |   |   |   |   |
| - | START is given before the robot is ready at 14:24:45.0 (5.0 s after the stop bit clears). It can come up to 15 s later. At 16 s VB-2208 is lost (\$1,150). |   |   |   |   |   |   |   |   |
| - | 14:24:40 is taken as the second of the two reset presses, the one that clears the stop. |   |   |   |   |   |   |   |   |
| - | Base case: current is ramped down at 36:00 even though the robot is stopped. If V. Ward allows the hold to run on up to 4:00 (decision 4), the first extra loss comes 92 s after 14:24:45 instead of 16 s. |   |   |   |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Stop cost**

| What a stop costs under this software |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From a simulation of this design: the same stop started at 83 points, every 30 s through the cycle, line full. Cost is the PS-4410 standard cost. Average over the cycle. |   |   |   |   |   |   |
| A. Protective stop or HOLD (light curtain, unplanned gate, HMI) |   |   |   |   |   |   |
| Stop length | Stops with no rack lost | Average racks lost | Average cost, \$ | With hold extension up to 4:00:<br>stops with no rack lost | With extension:<br>average cost, \$ | Extension saves, \$ per stop |
| 0:00:30 | 1 | 0 | 0 | 1 | 0 | 0 |
| 0:01:00 | 0.9639 | 0.0361 | 225.542 | 0.9639 | 225.542 | 0 |
| 0:02:00 | 0.8916 | 0.1084 | 462.41 | 0.8916 | 462.41 | 0 |
| 0:03:00 | 0.759 | 0.241 | 608.916 | 0.8072 | 571.928 | 36.988 |
| 0:04:00 | 0.7229 | 0.2892 | 670.602 | 0.8072 | 598.193 | 72.4096 |
| 0:05:00 | 0.6506 | 0.3614 | 741.446 | 0.7711 | 621.325 | 120.121 |
| 0:08:00 | 0.4217 | 0.7952 | 1927.71 | 0.506 | 1713.73 | 213.976 |
| 0:10:00 | 0.2892 | 1 | 2120.24 | 0.3976 | 1870.84 | 249.398 |
| B. E-stop (rectifiers lose current) |   |   |   |   |   |   |
| Stop length | Stops with no rack lost | Average racks lost | Average cost, \$ |   |   |   |
| 0:00:10 | 0.1205 | 1.2048 | 1219.64 |   |   |   |
| 0:00:30 | 0.1205 | 1.1205 | 1165.66 |   |   |   |
| 0:01:00 | 0.1205 | 1.1084 | 1427.83 |   |   |   |
| 0:02:00 | 0.1205 | 1.1566 | 1581.81 |   |   |   |
| 0:03:00 | 0 | 2.8313 | 3219.16 |   |   |   |
| 0:05:00 | 0 | 2.8434 | 3245.42 |   |   |   |
| 0:10:00 | 0 | 3.0361 | 4203.73 |   |   |   |
| An E-stop costs a VB rack almost every time, however short: RC-2 and RC-3 share feeder FDR-7, so the second ramp cannot begin before 3:05 after the stop. An E-stop is for danger, not for straightening a rack. |   |   |   |   |   |   |
| C. Planned gate visit: 4:00 inside and 1:00 to close up and reset |   |   |   |   |   |   |
| Request times tried, every 30 s through the cycle |   |   | 83 |   |   |   |
| Racks lost, and etch, deoxidize, Rinse 3 or anodize limits passed |   |   | 0 |   |   |   |
| Average wait from request to lamp, min:s |   |   | 0:01:51.687000 |   |   |   |
| Longest wait, min:s |   |   | 0:09:10 |   |   |   |
| Production time lost in the best windows (about 10 and 38 min into the cycle), min:s |   |   | 0:10:05 |   |   |   |
| Second test, 28 request times: line rejoins its timetable inside 15 min |   |   | 15 of 28 |   |   |   |
| time lost in those, min:s |   |   | 9:20 to 13:35 |   |   |   |
| in the others the line refills, time lost, min:s |   |   | up to 41:08 |   |   |   |
| Six visits a day in the best windows: racks a day not made |   |   | 4.4125 |   |   |   |
| D. Unplanned protective stop: how late the timetable is afterwards |   |   |   |   |   |   |
| Stop length | Start points tried | Back on timetable with one common delay | Middle value of the delay | Longest delay |   |   |
| 0:01:00 | 21 | 21 of 21 | 0:01:05 | 0:05:00 |   |   |
| 0:02:00 | 21 | 21 of 21 | 0:02:05 | 0:18:40 |   |   |
| 0:05:00 | 21 | 15 of 21 | 0:10:00 | 0:15:35 |   |   |
| Where no common delay is found, racks in process are finished by the planner and the line refills round them. That can cost up to a full cycle (3 racks of output, not scrap). |   |   |   |   |   |   |
| E. Empty start, run down, one family only |   |   |   |   |   |   |
| Run | Racks per 24 h, line full | Load to unload, one rack | Limits or clashes broken in the test run |   |   |   |
| Two VB to one PB | 105.024 | VB1 73:29, VB2 84:12, PB 84:07 | 0 |   |   |   |
| VB only | 70.0162 | 73:29 and 84:12 | 0 |   |   |   |
| PB only | 35.0081 | 84:07 | 0 |   |   |   |
| Start from empty, run down and one-family running use the same timetable with slots left empty. A timetable with racks taken out cannot clash, and the test runs confirm it. PB only on its own timetable could reach about 43 a day; not included. |   |   |   |   |   |   |
| Limits of the simulation |   |   |   |   |   |   |
| - Robot times are the r3 file. E-stop restart is given 15 s for drives on and path regain (assumed). |   |   |   |   |   |   |
| - Racks hanging in the air during a stop: the time hung after etch counts as etch time, after Deox as Deox time (decision 5). Other hanging time is not priced. |   |   |   |   |   |   |
| - No second fault during recovery. Planner width 12 to 20 plans. |   |   |   |   |   |   |

**Sheet: Slot table**

| Slot table: the timetable in the form the PLC holds it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seconds from the moment the rack of that slot lifts off the load stand. One row per move of the slot. Load time in the cycle is in row 5. Copy to DB\_Timetable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot PB |   |   |   |   | Slot VB2 |   |   |   |   | Slot VB1 |   |   |   |   |
| Load at cycle s | 0 |   |   |   | Load at cycle s | 620 |   |   |   | Load at cycle s | 1879 |   |   |   |
| Step | From | To | Drip | Lift at, s | Step | From | To | Drip | Lift at, s | Step | From | To | Drip | Lift at, s |
| 1 | 1 | 2 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 1 | 1 | 2 | 0 | 0 |
| 2 | 2 | 3 | 30 | 371 | 2 | 2 | 3 | 30 | 602 | 2 | 2 | 3 | 30 | 330 |
| 3 | 3 | 4 | 5 | 496 | 3 | 3 | 4 | 5 | 765 | 3 | 3 | 4 | 5 | 455 |
| 4 | 4 | 5 | 11 | 658 | 4 | 4 | 5 | 11 | 841 | 4 | 4 | 5 | 11 | 531 |
| 5 | 5 | 6 | 5 | 766 | 5 | 5 | 6 | 5 | 938 | 5 | 5 | 6 | 5 | 628 |
| 6 | 6 | 7 | 20 | 917 | 6 | 6 | 7 | 20 | 1089 | 6 | 6 | 7 | 20 | 779 |
| 7 | 7 | 8 | 5 | 1023 | 7 | 7 | 10 | 5 | 1206 | 7 | 7 | 9 | 5 | 897 |
| 8 | 8 | 11 | 30 | 3009 | 8 | 10 | 11 | 20 | 3616 | 8 | 9 | 11 | 20 | 3305 |
| 9 | 11 | 12 | 5 | 3445 | 9 | 11 | 13 | 5 | 4130 | 9 | 11 | 13 | 5 | 3501 |
| 10 | 12 | 13 | 30 | 4392 | 10 | 13 | 14 | 10 | 4443 | 10 | 13 | 14 | 10 | 3870 |
| 11 | 13 | 14 | 10 | 4508 | 11 | 14 | 15 | 0 | 5029 | 11 | 14 | 15 | 0 | 4386 |
| 12 | 14 | 15 | 0 | 5024 |   |   |   |   |   |   |   |   |   |   |
| Cycle length, s | 2468 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Move data**

| Robot move times used by the formulas |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From L4\_robot\_move\_times\_r3.csv. Seconds. Blue = input. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ENGAGE | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LIFT | 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOWER | 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RELEASE | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Handshake allowance per job (FN-L4-07: 200 to 400 ms) | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOADED: rack clear at FROM to rack stopped over TO |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| from \\ to | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 1 |   | 3.8 | 5.3 | 6.8 | 8.2 | 9.6 | 11.1 | 12.8 | 14.5 | 16.3 | 17.9 | 19.3 | 20.9 | 22.6 | 24.6 |
| 2 | 3.8 |   | 3.8 | 5.2 | 6.6 | 8.1 | 9.5 | 11.2 | 13 | 14.8 | 16.3 | 17.8 | 19.3 | 21.1 | 23.1 |
| 3 | 5.3 | 3.8 |   | 3.6 | 5.1 | 6.5 | 8 | 9.6 | 11.4 | 13.2 | 14.8 | 16.2 | 17.8 | 19.5 | 21.5 |
| 4 | 6.8 | 5.2 | 3.6 |   | 3.6 | 5.1 | 6.5 | 8.2 | 10 | 11.8 | 13.3 | 14.8 | 16.3 | 18.1 | 20.1 |
| 5 | 8.2 | 6.6 | 5.1 | 3.6 |   | 3.6 | 5.1 | 6.8 | 8.5 | 10.3 | 11.9 | 13.3 | 14.9 | 16.6 | 18.6 |
| 6 | 9.6 | 8.1 | 6.5 | 5.1 | 3.6 |   | 3.6 | 5.3 | 7.1 | 8.9 | 10.4 | 11.9 | 13.4 | 15.2 | 17.2 |
| 7 | 11.1 | 9.5 | 8 | 6.5 | 5.1 | 3.6 |   | 3.9 | 5.6 | 7.4 | 9 | 10.4 | 12 | 13.8 | 15.8 |
| 8 | 12.8 | 11.2 | 9.6 | 8.2 | 6.8 | 5.3 | 3.9 |   | 4 | 5.8 | 7.3 | 8.8 | 10.3 | 12.1 | 14.1 |
| 9 | 14.5 | 13 | 11.4 | 10 | 8.5 | 7.1 | 5.6 | 4 |   | 4 | 5.5 | 7 | 8.5 | 10.3 | 12.3 |
| 10 | 16.3 | 14.8 | 13.2 | 11.8 | 10.3 | 8.9 | 7.4 | 5.8 | 4 |   | 3.8 | 5.2 | 6.8 | 8.5 | 10.5 |
| 11 | 17.9 | 16.3 | 14.8 | 13.3 | 11.9 | 10.4 | 9 | 7.3 | 5.5 | 3.8 |   | 3.6 | 5.2 | 7 | 9 |
| 12 | 19.3 | 17.8 | 16.2 | 14.8 | 13.3 | 11.9 | 10.4 | 8.8 | 7 | 5.2 | 3.6 |   | 3.8 | 5.5 | 7.5 |
| 13 | 20.9 | 19.3 | 17.8 | 16.3 | 14.9 | 13.4 | 12 | 10.3 | 8.5 | 6.8 | 5.2 | 3.8 |   | 4 | 6 |
| 14 | 22.6 | 21.1 | 19.5 | 18.1 | 16.6 | 15.2 | 13.8 | 12.1 | 10.3 | 8.5 | 7 | 5.5 | 4 |   | 4.2 |
| 15 | 24.6 | 23.1 | 21.5 | 20.1 | 18.6 | 17.2 | 15.8 | 14.1 | 12.3 | 10.5 | 9 | 7.5 | 6 | 4.2 |   |
| EMPTY: jaws clear at FROM to jaws lined up at TO |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| from \\ to | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 1 | 0 | 2.5 | 3.3 | 4.2 | 5 | 5.8 | 6.6 | 7.5 | 8.5 | 9.5 | 10.4 | 11.2 | 12.1 | 13.1 | 14.2 |
| 2 | 2.5 | 0 | 2.5 | 3.3 | 4.1 | 4.9 | 5.7 | 6.7 | 7.7 | 8.7 | 9.5 | 10.4 | 11.2 | 12.2 | 13.4 |
| 3 | 3.3 | 2.5 | 0 | 2.4 | 3.2 | 4 | 4.8 | 5.8 | 6.8 | 7.8 | 8.7 | 9.5 | 10.4 | 11.3 | 12.5 |
| 4 | 4.2 | 3.3 | 2.4 | 0 | 2.4 | 3.2 | 4 | 5 | 6 | 7 | 7.8 | 8.7 | 9.5 | 10.5 | 11.7 |
| 5 | 5 | 4.1 | 3.2 | 2.4 | 0 | 2.4 | 3.2 | 4.2 | 5.2 | 6.2 | 7 | 7.8 | 8.7 | 9.7 | 10.8 |
| 6 | 5.8 | 4.9 | 4 | 3.2 | 2.4 | 0 | 2.4 | 3.3 | 4.3 | 5.3 | 6.2 | 7 | 7.9 | 8.9 | 10 |
| 7 | 6.6 | 5.7 | 4.8 | 4 | 3.2 | 2.4 | 0 | 2.5 | 3.5 | 4.5 | 5.4 | 6.2 | 7.1 | 8.1 | 9.2 |
| 8 | 7.5 | 6.7 | 5.8 | 5 | 4.2 | 3.3 | 2.5 | 0 | 2.6 | 3.6 | 4.5 | 5.3 | 6.2 | 7.2 | 8.3 |
| 9 | 8.5 | 7.7 | 6.8 | 6 | 5.2 | 4.3 | 3.5 | 2.6 | 0 | 2.6 | 3.5 | 4.3 | 5.2 | 6.2 | 7.3 |
| 10 | 9.5 | 8.7 | 7.8 | 7 | 6.2 | 5.3 | 4.5 | 3.6 | 2.6 | 0 | 2.5 | 3.3 | 4.2 | 5.2 | 6.3 |
| 11 | 10.4 | 9.5 | 8.7 | 7.8 | 7 | 6.2 | 5.4 | 4.5 | 3.5 | 2.5 | 0 | 2.4 | 3.3 | 4.3 | 5.4 |
| 12 | 11.2 | 10.4 | 9.5 | 8.7 | 7.8 | 7 | 6.2 | 5.3 | 4.3 | 3.3 | 2.4 | 0 | 2.5 | 3.5 | 4.6 |
| 13 | 12.1 | 11.2 | 10.4 | 9.5 | 8.7 | 7.9 | 7.1 | 6.2 | 5.2 | 4.2 | 3.3 | 2.5 | 0 | 2.6 | 3.7 |
| 14 | 13.1 | 12.2 | 11.3 | 10.5 | 9.7 | 8.9 | 8.1 | 7.2 | 6.2 | 5.2 | 4.3 | 3.5 | 2.6 | 0 | 2.7 |
| 15 | 14.2 | 13.4 | 12.5 | 11.7 | 10.8 | 10 | 9.2 | 8.3 | 7.3 | 6.3 | 5.4 | 4.6 | 3.7 | 2.7 | 0 |

… (1 more sheets in the original file: Limits)

## L4\_Software\_Design\_Description\_RevA.docx

[Open the file](output/L4_Software_Design_Description_RevA.docx) · Word document, 680 KB

**Line 4 anodize robot: control software design description**

For Jefferson Air Brake Company, Watertown, NY, from Kestner-Voss Industrial Systems. Answers JAB-URS-0417 Rev C. Rev A for review, 24 July 2026. Goes with L4_Control_Design_Workbook_RevA.xlsx.

The line can make the 105 racks a day at two VB to one PB with every PS-4410 limit held, on the robot, tanks and rectifiers you have. It needs shorter drips than the spec asks for over some tanks. On 19 June this software would have lost one rack, VB-2211 at \$6,240, instead of \$9,180. That rack was past its etch limit 65 seconds into the stop and nothing in the software could have saved it.

##### Changes needed to installed equipment

**1. Gripper valve YV-301. Required before the software runs with racks.** The valve is a single solenoid with spring return, and the jaws open when it loses 24 V. It is fed from 24V-S2, which every E-stop switches off. There is no mechanical latch. So an E-stop, a power cut or a PLC stop with a rack in the jaws drops the rack. **This is true today, under the interim program.** The April E-stop test was done with the robot empty and could not show it. The software cannot fix it.

Change: a 5/2 double-solenoid valve that stays where it was last put, with pilot check valves at the cylinder so the jaws hold without air. Clamp coil on 24V-A, open coil on 24V-S2. One more output point. Until it is fitted, keep people clear of a loaded robot, and do no stop test with a rack in the jaws (your 9.2).

**2. A reset button outside the load opening (SB-416).** The gates and the unload opening have one, the load opening has none. One pushbutton on a fail-safe input. Until it is fitted, the load curtain is reset from SB-411 at Gate 1, if Tammy accepts the view from there.

**To be measured, because it could become a third:** the distance from each light curtain to the nearest point the robot reaches. It is not on the drawing. With a 0.6 s robot stop and about 0.15 s for curtain and PLC, a person walking at 1.6 m/s covers 1.2 m, before any allowance for reach. The drawing scales to about 0.9 m between opening and station.

##### Decisions we need from you

|       | **Who**        | **Decision**                                                                                                                                                                                                        | **Built this way until you answer**                                                                        |
|-------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| **1** | Olivia, Tammy  | Pay for and fit the gripper valve and the load reset button.                                                                                                                                                        | The software supports both valve types by one constant. No running with racks on the old valve.            |
| **2** | Vincent        | Accept the drip table in section 3 in place of 30 s everywhere. 30 s breaks your 35 s and 45 s limits at etch and deoxidize and holds the line to 103.7 racks a day.                                                | Etch 11 s, deoxidize 20 s, hard cells 20 s, clean, Type II and seal 30 s, rinses 5 s, DI 10 s.             |
| **3** | Tammy          | No self-restart, no reset from the HMI, no bypass of gates or curtains (6.4, 6.5, 6.6). Reset takes two presses, one each side of the dryer, because the dryer hides one end from the other.                        | As stated. A mirror or a button inside the cell could bring it down to one press, if you approve the view. |
| **4** | Vincent        | If the robot is stopped when a rack reaches full time, may the current stay on up to 4:00 longer? At 0.00005 in. a minute that is 0.0020 in. at most, inside 0.0021. PS-4410 gives no maximum for time at current.  | Off. Switched on, it would save about \$120 on an average 5-minute stop.                                   |
| **5** | Vincent        | PS-4410 has no rule for a rack left hanging in the air by a stop. We propose one in section 9.4.                                                                                                                    | Our rule is used, and the rack is held at unload for you.                                                  |
| **6** | Vincent, Tammy | Response to loss of hood air, chiller, agitation and level (section 12).                                                                                                                                            | On anodize hood loss all three rectifiers ramp down. That can cost three racks.                            |
| **7** | Tammy          | Send ESA-0412. The whole recovery depends on leaving rectifiers on with people in the cell, and we have not seen it. Confirm too that sampling with the robot under a monitored standstill fits your lockout rules. | Rectifiers stay on through light curtain and gate stops.                                                   |

#### 1 Where this design differs from your spec

Everything not listed here is done as written. The full answer, clause by clause, is in section 16.

| **Clause** | **You asked for**                                    | **You get**                                                                                            | **Why**                                                                                                                                                                                                                                                                          |
|------------|------------------------------------------------------|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.2**    | 30 s drip over every tank                            | A drip for each tank                                                                                   | Etch allows 35 s out of solution and 30 s drip makes it 52.6 s. Deoxidize allows 45 s and gets the same 52.6 s. The hard-cell changeover alone would then take a 2,500 s cycle, 103.7 racks a day. Over a rinse tank the drip is rinse water and saves no bath.                  |
| **5.3**    | Tank timers stop with the line                       | Tank clocks never stop. The HMI also shows the length of the stop.                                     | The bath does not stop. Held timers are why PB-0860 went to anodize after 7:32 in Rinse 3 on 19 June.                                                                                                                                                                            |
| **6.1**    | E-stop takes out robot, shuttles and rectifiers      | As asked. The gripper is taken out of the E-stop circuit.                                              | See page 1.                                                                                                                                                                                                                                                                      |
| **6.4**    | Restart on its own when the curtain or gate is clear | Reset and START by a person                                                                            | A person can walk through a 1,100 by 1,900 mm opening and stand inside with the beam clear. Your 6.7 says they do. The loss on 19 June came from what the program did, not from the walk: the etch rack was lost at 65 s and the other three losses go away with the rules here. |
| **6.5**    | E-stop reset at the HMI in the booth                 | Reset at the gates, then START                                                                         | The HMI is not a safety device, and the dryer cabinet, 3.2 m high and closed to the hood, hides the unload end from the booth.                                                                                                                                                   |
| **6.6**    | Ten-minute bypass with the robot in automatic        | No bypass. Racks are freed by the planner, or by hand in T1 at 250 mm/s with the enabling device held. | It would put people beside a robot at full speed. After a stop the planner frees the racks anyway.                                                                                                                                                                               |
| **6.7**    | Operators step through the openings                  | They may, after asking at SB-415. The lamp tells them when no rack is at risk.                         | Each unplanned step through is a protective stop. Asking first costs time but no racks.                                                                                                                                                                                          |

#### 2 The line in figures

(picture: Chart of racks in each tank and robot moves through one 2,468 second cycle)

Figure 1. One repeating cycle of 41:08. VB1 goes to Hard A, VB2 to Hard B, PB to Type II.

- **Cycle:** 2,468 s for two VB and one PB: 105.0 racks in 24 h. 34 moves. The robot works 59 % of the time.

- **The hard cells set the pace.** Contact check 10 s, ramp 165 s, hold 36:00, ramp down 30 s, relay 8 s: 2,373 s before the rack may move, plus a 90 s changeover. Even with the shortest drips in PS-4410 the line tops out at about 105.5 a day. There is nothing above 105 to be had from software.

- **The margin is thin there and nowhere else.** 0.3 to 0.6 s of spare plus a 3 s allowance on each hard-cell changeover. If a cell runs late the PLC may cut that drip from 20 s to not less than 10 s before the lift ends.

- **Stops come off the 105.** A planned gate visit costs no rack. In the best window of each cycle it costs about 10 minutes of production, so six a day take about 4.4 racks off the daily count. Taken at once, at any moment, it can cost up to a full cycle.

- **First rack out** of an empty line: 73 to 84 minutes after it is loaded. VB only: 70 racks a day. PB only: 35 on the same timetable.

#### 3 Drip

The shortest job between neighbors takes 10 s lift, 3.6 s travel and 9 s lower, 22.6 s before any drip. What PS-4410 leaves for drip is the maximum time out of solution less that. Sheet Drip has the sums.

| **Tank**               | **Spec** | **Timetable** | **Longest the sheet allows** | **Reason**                                 |
|------------------------|----------|---------------|------------------------------|--------------------------------------------|
| **2 Clean**            | 30       | **30**        | 37                           |                                            |
| **4 Etch**             | 30       | **11**        | 12                           | Limit 35 s out of solution. 1.4 s in hand. |
| **6 Deoxidize**        | 30       | **20**        | 22                           | Limit 45 s                                 |
| **8 Type II, 12 Seal** | 30       | **30**        | 33, 37                       |                                            |
| **9, 10 Hard**         | 30       | **20**        | 35, 37                       | Longest that makes 105 a day               |
| **3, 5, 7, 11 Rinses** | 30       | **5**         | 31 to 37                     | Nothing but rinse water to save            |
| **13 DI rinse**        | 30       | **10**        | 60                           | PS-4410 minimum                            |

Against 10 s everywhere this takes about 31 % off the bath carried over in a cycle. Thirty seconds everywhere would take off 45 % but cannot be run. Your process engineer can change every drip from the HMI (4.3). The PLC clips the value between the PS-4410 minimum and the limit for that job, and warns if the new set no longer makes 105.

#### 4 Dispatch: how the robot gets its next job

Three layers. The timetable runs the line when nothing is wrong. The planner takes over when something is. The gate check stands in front of both and has the last word on every job.

##### 4.1 Timetable

The timetable is one list of 34 rows per cycle (workbook sheet Cycle; sheet Slot table has it in the form to load). Each cycle has three **slots**: PB, VB2, VB1. A rack takes a slot when it is loaded and keeps it to unload. Every move of that rack is a fixed number of seconds after its load.

- Job time: JOB_START goes out at lift time − 4.0 s engage − empty travel − 0.5 s handshake. The robot lifts as soon as it has engaged, so a job is never sent early. If the robot has more than 5 s spare it is sent ahead with MOVE_EMPTY.

- The line starts from empty, runs down, and runs VB only or PB only by leaving slots empty. Taking racks out of a timetable that does not clash cannot make it clash. No other timetables are needed.

- All timetable times are shifted by one number, **tDelay**. If a row is late by less than LATE_MAX (5 s), tDelay grows by that much. If more, or if any rack would then pass a limit, the planner takes over.

- Slots are loaded only if RF-101 reads the family the slot wants. Otherwise the slot stays empty and is logged.

##### 4.2 Gate check

Run in the scan that sends JOB_START. All of interlocks I-01 to I-14 in sheet Interlocks must be true. The main ones: the destination is empty and stays reserved until the job closes; the rack may go there (table 5.2); the minimum time is reached; a cell is entered only with its zero current relay closed and its ENABLE off; no rack goes into etch unless Rinse 2 and the robot are free for it to come out.

##### 4.3 Planner

The planner starts from the real state: where each rack is, how long it has been there, what is in the jaws, when each current reached zero. It tries sequences of jobs, prices what each would lose from the PS-4410 cost table, and keeps the cheapest. It is a search of fixed width, so run time and memory are bounded and it codes in structured text without recursion.

[TABLE]

| **Station**                     | **Earliest lift**               | **Action limit, cost**                | **Loss limit, cost**                                                |
|---------------------------------|---------------------------------|---------------------------------------|---------------------------------------------------------------------|
| **1**                           | at once                         | none                                  |                                                                     |
| **2, 3, 5 before Deox, 11, 13** | minimum + 1 s                   | maximum, 25 (no harm, but avoid)      | none                                                                |
| **4 VB**                        | down + 46 s                     | down + 1:10, 200                      | down + 1:45, 6,240                                                  |
| **4 PB**                        | down + 2:01                     | down + 2:30, 30                       | down + 4:00, 2,180                                                  |
| **6**                           | down + 2:01, second deox 1:01   | down + 5:00, 30; second deox 2:00, 40 | down + 8:00, scrap cost                                             |
| **7, or 3 and 5 after Deox**    | down + 1:01                     | first rinse after Deox + 6:00, 60     | none. After it the only exit is Deox.                               |
| **8, 9, 10**                    | current zero + 8 s              | as loss                               | current zero + 3:00, strip cost. Less than 20 s in hand: 5 % of it. |
| **12**                          | down + 15:01                    | down + 20:00, 25                      | none                                                                |
| **14**                          | down + 8:01                     | down + 20:00, 10                      | none                                                                |
| **Any rack already lost**       | free rinse + 1:01, else at once | none                                  | none, so it moves after the rest                                    |

Using Rinse 2 or Rinse 1 as the holding rinse costs 1, so Rinse 3 is preferred. When a plan is chosen it is tidied once: a rack leaves Rinse 4, seal or DI rinse later if it would only overstay in the next tank, and the normal drip is used wherever the robot has time.

- **When it runs:** every 5 s during any stop, as if the line could restart now, so the HMI always shows what is safe and what would be lost. Then once more at reset. Time allowed: 3 s, inside the robot's own 5.0 s.

- **If it fails to answer in time:** take the rack with the nearest loss limit whose next station is free. If that station is full, first move the rack in it.

- **How to test the code:** the June 19 sheet. From that state, width 20 to 40 must lose VB-2211 only, and the first three jobs must be 1112, 911, 605.

##### 4.4 Back onto the timetable

After a stop each rack still owns its slot. The job is to find one delay that puts them all back.

[TABLE]

In the simulation, stops of one and two minutes always came back this way. Half the time the line was no later than the stop itself. After an unplanned five-minute stop it came back in 15 of 21 cases, about 10 minutes late at the middle value. In the other 6 the line refills, which can cost a cycle of output but no racks.

##### 4.5 Gate visits

When somebody presses SB-414 or SB-415 the PLC stops loading and stops putting racks into etch. It then tests each idle moment of the robot: if the robot were away for 5:00 from now, would any rack be lost or pass an etch, deoxidize, Rinse 3 or anodize limit? At the first moment where the answer is no it parks the robot, puts on the protective stop, unlocks the gate and lights the lamp. Average wait 1:52, longest 9:10. The HMI also counts down to the next best window, about 10 minutes and again 38 minutes into each cycle, where the visit costs least. Routine sampling should use that.

#### 5 Data

##### 5.1 Rack record and station map

Both retained. All times are UTC date-and-time from the PLC clock, never running timers, so a power cut or a change of summer time does not upset them. Time in tank is always now minus TimeIn.

| **Field**            | **Type**          | **Meaning**                                                                              |
|----------------------|-------------------|------------------------------------------------------------------------------------------|
| **RackNo, Family**   | STRING\[10\], INT | From RF-101 at load. 1 = VB, 2 = PB                                                      |
| **Slot, SlotNo**     | INT, DINT         | Which of the three slots, and the running number of the cycle                            |
| **Station**          | INT               | 1 to 15, 0 = in the jaws, −1 = out                                                       |
| **TimeIn, TimeLift** | DT                | Rack fully down; start of lift                                                           |
| **PostDeoxFrom**     | DT                | Down in the first rinse after Deox. The 6:00 counts from here through any holding rinse. |
| **tFullDone**        | TIME              | Time at full current so far, ramps left out. Kept through a loss of current.             |
| **AmpMin**           | REAL              | Added up in the PLC. The unit's own count is lost if its control power is cycled.        |
| **CurrentZeroAt**    | DT                | Time the zero current relay closed minus 8 s, or the moment ENABLE was lost              |
| **Fate**             | INT               | 0 OK, 1 VISUAL, 2 BORE CHECK, 3 SECOND DEOX, 4 STRIP, 5 SCRAP                            |
| **Hist\[1..20\]**    | STRUCT            | Station, in, lift, drip, overrun, what was done. Goes to the historian.                  |

##### 5.2 Moves a rack is allowed to make

| **Rack**                                                 | **Job numbers**                                                                         |
|----------------------------------------------------------|-----------------------------------------------------------------------------------------|
| **Both, before anodize**                                 | 102, 203, 304, 405, 506, 607. If Rinse 3 is occupied: 605 or 603 instead of 607.        |
| **VB**                                                   | 709, 710. From a holding rinse: 509, 510, 309, 310. Then 911 or 1011, 1113, 1314, 1415. |
| **PB**                                                   | 708\. From a holding rinse: 508, 308. Then 811, 1112, 1213, 1314, 1415.                 |
| **Second deox**                                          | 706, 506 or 306, then 607 and on as above                                               |
| **Cell would not start, or hung too long after a rinse** | 806, 906, 1006, then as a second deox (decision 5)                                      |
| **Scrap**                                                | 403, 405, 407 or 603, 605, 607 into a free rinse, then 315, 515 or 715. Out wet.        |
| **Robot empty**                                          | MOVE_EMPTY to any station                                                               |

##### 5.3 Recipes

One recipe for VB and one for PB, holding the numbers in sheet Limits: minimum, maximum, drip, current density, time at full current. Only the process engineer login can change them. Each change is logged with old value, new value, name and time, and applies to racks loaded after it.

**Missing from what we were sent:** the rack area. SETPOINT_A is current density times area, 36 or 15 A per square foot. Copy the two setpoints from the interim program and have Vincent confirm them before the first run.

#### 6 Robot handshake

(picture: Timing chart of the job signals between PLC and robot)

Figure 2. One job. Not to scale.

1\. Write JOB_NO, DRIP and a new JOB_ID. Wait 100 ms. Set JOB_START.

2\. Wait for JOB_BUSY **and** JOB_ID_ECHO = JOB_ID, at most 1.0 s. Clear JOB_START. **JOB_DONE is not looked at before this point**: it stays on from the last job for 200 to 400 ms, and a program that reads it early will think a job is finished that has not begun.

3\. PHASE 2: clamp, if AT_STATION = FROM, its PX switch is on and the cell interlock is true. PHASE 3 and PX(FROM) off: stamp TimeLift, rack is in the jaws.

4\. PHASE 7: if AT_STATION = TO and PX(TO) is on, stamp TimeIn and open the jaws. If PX(TO) is off the jaws stay shut.

5\. The job is closed when JOB_BUSY is off, JOB_DONE is on, the echo is ours, ZS-301O is on, PX-301 is off and PX(TO) is on. All six.

- FROM and TO cannot be changed once the job is busy. That is why TO stays reserved, and why a held rack always goes on to where it was going.

- After a protective stop with the jaws empty (PHASE 0 or 1, PX-301 off) the PLC sends a new JOB_START and the held job is dropped. With a rack in the jaws it sends CONTINUE.

- Each phase has a watchdog: element time plus 3 s.

- FN-L4-07 does not give a job number for MOVE_EMPTY. Use the constant JOB_MOVE_EMPTY_BASE + station. We will give you its value, and confirm that the recovery jobs in 5.2 are in the robot program, before coding starts.

#### 7 Rectifier handshake

| **Step**            | **PLC**                                                                                                                                                                     | **Wait for**                 | **Time**    |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-------------|
| **1 Rack in**       | ENABLE off. Robot may enter only with the zero current relay closed.                                                                                                        | PX on and PHASE 7            |             |
| **2 Run**           | ENABLE on, SETPOINT_A, COMMAND 1. Not if hood, level, agitation, temperature or gateway is bad. Not on RC-2 or RC-3 while the other is between RUN and the end of its ramp. | STATE 1                      | under 2 s   |
| **3 Contact check** | Jaws must be open by 8 s or ENABLE goes off. The ramp would start at 10 s.                                                                                                  | CONTACT OK, STATE 2          | 10 s        |
| **4 Ramp up**       | Does not count as coating time                                                                                                                                              | STATE 3                      | 60 or 165 s |
| **5 Hold**          | Count time at full current and amp-minutes                                                                                                                                  | 30:00 or 36:00               |             |
| **6 Ramp down**     | COMMAND 2                                                                                                                                                                   | Zero current relay KZ closed | 30 + 8 s    |
| **7 Ready**         | ENABLE off. The 3:00 started 8 s before KZ closed, so 172 s are left.                                                                                                       | Robot takes the rack         | under 172 s |

- **Zero current is taken only from the hardwired relay.** OUTPUT_A is up to 2 s old, and is frozen if the gateway loses the unit.

- The relay also opens when the unit loses control power. A dead unit therefore keeps the robot out. Nothing on the HMI overrides that: an electrician isolates the feeder first.

- **Restart on a part-coated rack:** allowed if the ramp can begin within 3:00 of current zero. The unit does its full contact check and ramp, then runs only the time still missing.

- **RC-2 and RC-3 share feeder FDR-7.** After an E-stop the second cannot begin its ramp until 10 + 165 + 10 s after the first is told to run, which is already over 3:00. With both hard cells part way, one VB rack is always lost. The cell further along is restarted first.

#### 8 Modes and states

(picture: State diagram of the line modes)

Figure 3. Line modes. M0 start-up, M10 manual T1 and M11 on battery are left out. Curtain, gate and E-stop act from every automatic mode.

The complete state and transition table for the line, the robot job, the anodize cells, the reset chain and the rack status is in workbook sheet States. It is part of this design.

- **START** is SB-403 in the booth, or a second press of the button that made the reset. Reset alone never moves anything. The robot is not ready until 5.0 s after the stop clears, so a START inside those 5 s costs no time.

- **HOLD** on the HMI stops the robot through the standard program. It is for process trouble. Nobody may enter on it.

- **T1** is for what the planner cannot solve. The keyed switch is outside Gate 1. Curtains and gates do not stop the robot while the enabling device is held at 250 mm/s. Jaw and zero-current interlocks stay active. Going back to AUTO needs both resets and a check of the rack map.

#### 9 Stops

Workbook sheet Stops covers 27 causes. The main ones:

| **Cause**                  | **Robot**                                              | **Rectifiers**                                         | **Reset**                           | **What follows**                                                                  |
|----------------------------|--------------------------------------------------------|--------------------------------------------------------|-------------------------------------|-----------------------------------------------------------------------------------|
| **Light curtain, gate**    | Protective stop, 0.6 s, rack held                      | **Stay on.** Hold ends on time, ramps down, 3:00 runs. | Two presses at the cell             | Planner                                                                           |
| **E-stop**                 | Cat 1, drives off, rack held once the valve is changed | Off at once, no ramp                                   | E-stop out, two presses at the cell | Path regain at 250 mm/s, then planner. Part-coated racks restarted one at a time. |
| **HOLD**                   | As protective stop, not safety rated                   | Stay on                                                | HMI                                 | Planner                                                                           |
| **Robot network lost**     | Finishes its job, then waits                           | Stay on                                                | None                                | Section 11                                                                        |
| **Rectifier network lost** | Runs on                                                | Stay on, timed by the PLC                              | None                                | Section 11                                                                        |
| **Rectifier trip**         | Runs on                                                | That unit off                                          | PLC, one try                        | Restart inside 3:00, else strip                                                   |
| **Power cut**              | Dead, rack held once the valve is changed              | Off                                                    | As E-stop                           | Section 11.4                                                                      |
| **PLC stop**               | Protective stop, as PROFIsafe drops                    | Off (ENABLE falls)                                     | As E-stop                           | As power cut                                                                      |

##### 9.1 Why the rectifiers stay on

The interim program cut RC-2 and RC-3 on a light curtain stop. Nothing in the wiring asks for that: K11 drops the shuttles only. With current on, VB-2208 and VB-2209 would have finished on time. This rests on ESA-0412 (decision 7).

##### 9.2 What a stop costs

| **Stop**                                | **30 s** | **1 min** | **2 min** | **4 min** | **5 min** | **10 min** |
|-----------------------------------------|----------|-----------|-----------|-----------|-----------|------------|
| **Light curtain or gate: no rack lost** | 100%     | 96%       | 89%       | 72%       | 65%       | 29%        |
| **Average cost**                        | \$0      | \$226     | \$462     | \$671     | \$741     | \$2,120    |
| **E-stop: no rack lost**                | 12%      | 12%       | 12%       | \-        | 0%        | 0%         |
| **Average cost**                        | \$1,166  | \$1,428   | \$1,582   | \-        | \$3,245   | \$4,204    |

From a simulation of this design with the stop started every 30 s through the cycle. What is still lost is mostly a rack caught in etch: VB has 60 s between its minimum and scrap. Two things follow. A planned visit costs no racks and an unplanned one may. And an E-stop costs a VB rack nearly every time, so it should be for danger only.

##### 9.3 After any stop

1\. Each rack's elapsed time is worked out from its time-in. Racks past a limit get their Fate from the overrun table.

2\. A rack in the jaws is finished first. It has nowhere else to go.

3\. The planner orders the rest. Racks already lost move last.

4\. Each overrun and what was done is written to the rack record.

##### 9.4 Racks left hanging (decision 5)

PS-4410 gives a maximum time out of solution but not what to do when it is passed. Proposed:

| **Hung after**                 | **Rule**                                                                                                                                                                             |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Etch**                       | The film keeps etching. Add the time it hung, beyond the normal carry, to the time in the tank and use the etch table: VB over 1:45 scrap, over 1:10 bore check; PB over 4:00 scrap. |
| **Deoxidize**                  | Add the time it hung in the same way and use the deoxidize table.                                                                                                                    |
| **Rinse 3 or a holding rinse** | Over 60 s: do not anodize. The job ends in the cell because it cannot be changed, but no current is started. Then Deox 1:00 to 2:00 and Rinse 3 again.                               |
| **Any other tank**             | Over the limit: carry on, visual at unload.                                                                                                                                          |

#### 10 Entry, reset and restart

##### 10.1 Two presses

The dryer cabinet splits the cell: from the west end you cannot see the unload station, and from the unload end you cannot see all of the tank side. A person who has stepped in can be at either end. So:

| **What tripped**          | **First press**                    | **Second press, within 60 s** |
|---------------------------|------------------------------------|-------------------------------|
| **BL-401 load curtain**   | SB-416 (new). Until fitted, SB-411 | SB-412 or SB-413              |
| **GS-411 Gate 1**         | SB-411                             | SB-412 or SB-413              |
| **BL-402 unload curtain** | SB-413                             | SB-411 (or SB-416)            |
| **GS-412 Gate 2**         | SB-412                             | SB-411 (or SB-416)            |
| **E-stop**                | SB-411 or SB-412                   | One on the other side         |

- A press counts on release, between 0.2 and 3 s. A button stuck on is a fault.

- All gates closed and locked, both curtains clear, all E-stops out, before the first press counts. If anything opens, both are void.

- Two people with a radio can do it without walking. Whoever presses must look first: no software replaces that.

- The horn sounds for 3 s before anything moves. ES-404 is inside the cell at station 8, and both gates have escape handles.

##### 10.2 Planned entry

Robot parked empty, protective stop on, 1.5 s wait, gate unlocked by YL-411 or YL-412, lamp steady. Rectifiers on. The clock turns amber at 4:00 and the horn sounds at 4:30, when the plan's 5:00 is nearly used. If nobody opens the gate within 60 s it is closed up again and reset. The same request at SB-415 is used before stepping through the unload opening.

We suggest each person hangs their own padlock on the open gate. That is a site rule for Tammy to set.

#### 11 Loss of communication and loss of power

##### 11.1 Robot network

- Seen by: robot HEARTBEAT unchanged for 500 ms. Alarm in under 1 s (7.2 asks 2 s).

- The status words freeze at their last values. From that moment the PLC uses none of them: no job is sent or closed, no jaw is moved.

- The robot finishes the job it is on. If it needs the jaws in PHASE 2 or 7 it waits there. The rack is then in a tank, which is safe.

- PX switches are hardwired and still show a rack arriving. Anodize cells carry on.

- Back after 2 s of good heartbeat if echo, BUSY, DONE and PX agree. If they do not, the operator says where the rack is.

##### 11.2 PROFIsafe to the robot

The robot makes a protective stop by itself and the safety program latches one. Treated as a light curtain stop.

##### 11.3 Rectifier network

- Seen by: GW_COUNT unchanged for 1.8 s. The gateway keeps answering with old numbers, so a good Modbus reply proves nothing. Alarm under 2 s.

- **The unit would run for ever.** It has no time limit on the hold. The PLC times the hold itself, on its own clock, from the moment STATE 3 was seen. If the link was lost in the ramp, from RUN + 10 s + ramp time.

- KZ open is hardwired proof that current is flowing.

- At the end of the hold: COMMAND 2. If STATE 4 is not seen in 3 s, ENABLE off. Current falls in under 0.5 s without a ramp, KZ closes, the rack leaves on time. It is marked VISUAL.

- No new rack is started on that unit until the link has been good for 3 s.

##### 11.4 Power

24V-A stays up on UPS-1 for 20 minutes. Robot, rectifiers, S1 and S2 do not.

1\. UPS-1 on: all ENABLE outputs off, CurrentZeroAt stamped for each cell that had current, map saved.

2\. The HMI keeps showing each rack and its time. The map and times are in retained memory, so a flat UPS loses nothing.

3\. Power back: compare map with PX-201 to 215 and PX-301. If they disagree the operator confirms rack by rack.

4\. Two resets, START, then the planner. Elapsed times count the whole outage.

5\. Cells: over 3:00 is strip. Otherwise restart, one hard cell at a time.

#### 12 Services

Your 8.1 asks us to propose. Values in bold are our assumptions, for decision 6.

| **Lost**                 | **Seen by**                                                                                                  | **Response**                                                                                                                                                                     |
|--------------------------|--------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Anodize hood**         | FS-501 off 3 s (trip 11,500 cfm). Warning at FT-501 under **12,500**; normal is about 14,000.                | Hydrogen is made as long as current flows. No new start, all three units ramp down, no entry, horn if anyone is inside. If air is back for 30 s within 3:00, restart and finish. |
| **Etch and deox hood**   | FS-502 off 3 s                                                                                               | No rack into 4 or 6. Racks there leave on time. No entry.                                                                                                                        |
| **Chiller**              | No run signal on the I/O list. TT-209 or TT-210 over 33.0 F for 60 s.                                        | No new start in that cell. The rack in it carries on and is held for Vincent. Over **36.0 F** it ramps down.                                                                     |
| **Agitation**            | No switch on the I/O list. Taken from PS-101 and the YA outputs. A failed blower or valve would not be seen. | Hard cells ramp down after **30 s**. Type II carries on, rack marked VISUAL.                                                                                                     |

… (the rest is in the original file)
