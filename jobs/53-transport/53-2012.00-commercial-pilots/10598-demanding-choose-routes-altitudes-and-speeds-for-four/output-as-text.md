# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Trip\_2612-09\_comparison.xlsx

[Open the file](output/Trip_2612-09_comparison.xlsx) · Excel workbook, 607 KB

**Sheet: Trip**

| Trip 2612-09, Thursday 17 December 2026: comparison behind the profile |   |   |   |   |   |
|---|---|---|---|---|---|
| N417CT. Type a different profile number in a yellow cell and the fuel carries through to the next leg. |   |   |   |   |   |
|   |   | Leg 1 | Leg 2 | Leg 3 | Leg 4 |
| From, to |   | KPWA to KTAD | KTAD to KROW | KROW to KTAD | KTAD to KPWA |
| First choice, profile number |   | 1 | 1 | 1 | 1 |
| Profile |   | T1 16,000, Normal Cruise | R3 FL190, Normal Cruise | R3 FL190, Normal Cruise, then FL200 from TCC | T2 FL210, Normal Cruise |
| Verdict |   | Works | Works, if ATC allows the level | Works | Works |
| Time | min | 114.537 | 93.9656 | 77.3957 | 77.3135 |
| Lands | UTC | 2026-12-17 13:55 | 2026-12-17 16:49 | 2026-12-17 20:47 | 2026-12-17 23:47 |
| Minutes ahead of the promise |   | 5.4634 | 11.0344 | 72.6043 | 42.6865 |
| Fuel burned with start and taxi | lb | 959.354 | 739.204 | 621.192 | 600.663 |
| Fuel on landing | lb | 1390.65 | 651.442 | 1278.81 | 678.144 |
| Above the floor | lb | 790.646 | 51.4415 | 678.808 | 78.1443 |
| Light chop in cruise | min | 0 | 0 | 0 | 0 |
| Moderate in cruise | min | 0 | 0 | 0 | 0 |
| Icing in cruise | min | 0 | 0 | 0 | 0 |
| Highest EDR in cruise |   | 0.11 | 0.09 | 0.09 | 0.08 |
| Cabin altitude | ft | 3427.35 | 5410.16 | 6053.22 | 6687.06 |
| If the crew goes to the second choice (other legs as above) |   |   |   |   |   |
| Second choice, profile number |   | 2 | 2 | 2 | 2 |
| Profile |   | T1 FL200, Normal Cruise | R4 FL190, 170 KIAS | R4 FL210, Normal Cruise, then FL200 from DHT | T2 FL230, Normal Cruise |
| Verdict |   | Breaks: late | Works, if ATC allows the level | Works, then fuel saver next leg | Works |
| Time | min | 125.354 | 110.814 | 91.5584 | 76.2456 |
| Lands | UTC | 2026-12-17 14:05 | 2026-12-17 17:06 | 2026-12-17 21:02 | 2026-12-17 23:46 |
| Minutes ahead of the promise |   | -5.3542 | -5.814 | 58.4416 | 43.7544 |
| Fuel burned with start and taxi | lb | 962.847 | 779.572 | 712.347 | 575.819 |
| Fuel on landing | lb | 1387.15 | 611.073 | 1187.65 | 702.989 |
| Above the floor | lb | 787.153 | 11.0735 | 587.653 | 102.989 |
| Light chop in cruise | min | 0 | 0 | 0 | 40.5613 |
| Moderate in cruise | min | 0 | 0 | 0 | 0 |
| Icing in cruise | min | 0 | 0 | 0 | 0 |
| Highest EDR in cruise |   | 0.08 | 0.09 | 0.08 | 0.14 |
| Cabin altitude | ft | 6053.22 | 5410.16 | 6687.06 | 7926.46 |
| Next leg's first choice would then land with | lb | 647.948 |   | 586.99 |   |
| How to use it |   |   |   |   |   |
| Leg 1 to Leg 4: twelve profiles side by side. Change a route, altitude or power in yellow and that column recalculates. Profile 3 on legs 2 and 4 is the fuel saver that the leg before is checked against, so keep it as the lowest-fuel option. |   |   |   |   |   |
| Inputs: fuel, floor, EDR limits, weather hour, and an extra headwind you can add to any leg. To see the picture the weather website shades, set light to 0.15 and moderate to 0.22. |   |   |   |   |   |
| Wave reports: Tuesday pilot reports against the grid. Set "Count the wave reports?" to No on Inputs to see why the grid alone would send you direct to Roswell. |   |   |   |   |   |
| Segments, Routes, Airplane, Weather: workings and source tables. |   |   |   |   |   |
| The arithmetic is the eight steps in "How we pick a profile". The worked example there comes out the same here (TAS 228, groundspeed 288, 10.4 min, 83 lb). |   |   |   |   |   |
| What I assumed |   |   |   |   |   |
| Climb and descent wind is the along-track part only, on the course of the first or last segment. In leg 2 the climb runs about 4 nm past Tobe. |   |   |   |   |   |
| Ride counts level cruise only. Where Tuesday pilots reported wave, the route point is treated as moderate at every level (Wave reports sheet). P19 is my judgment: no one reported from it. |   |   |   |   |   |
| Altitudes are pressure altitudes, as in the grid. At Thursday's altimeter settings an indicated 16,000 ft is about 16,300 ft pressure altitude. The difference is not in the numbers. |   |   |   |   |   |
| Cruise figures are for 9,300 lb. Leg 1 starts at 10,100 lb, so it may run slightly slower than shown. |   |   |   |   |   |
| The 170 KIAS fuel flows look low beside Normal Cruise: at FL190, about 5 kt slower for 13 percent less fuel. I used them as given but would not lean on them for the last few pounds. |   |   |   |   |   |
| Wrong-way level means odd thousands on a magnetic course of 180 to 359, or even thousands on 0 to 179. Lowest usable flight level follows the altimeter settings in the grid (14 CFR 91.121). |   |   |   |   |   |

**Sheet: Leg 1**

| Leg 1: KPWA to KTAD |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are yours to change: route, altitude, power, or a change at a fix. Times and fuel follow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Profile number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Profile | T1 16,000, Normal Cruise | T1 FL200, Normal Cruise | T1 17,000, Normal Cruise | T1 16,000, Normal Cruise, then Max Cruise from LBL | T1 16,000, Max Cruise | T1 FL200, Max Cruise | T2 16,000, Normal Cruise | T2 16,000, Max Cruise | T2 FL200, Normal Cruise | T2 FL180, Normal Cruise | T1 14,000, Normal Cruise | T3 16,000, Normal Cruise |
| Why it is here | FIRST CHOICE | SECOND CHOICE. Above any ice or shear near 160 | A thousand higher, wrong way for westbound | Makes up time if the headwind is stronger | Same ride, faster | Second choice, fast enough to be on time | The one everybody files | What Dr. Papadakis asked for | Guymon, above the shear | Guymon, lowest smooth level | Less headwind | South about |
| Verdict | Works | Breaks: late | Works, if ATC allows the level | Works, then fuel saver next leg | Breaks: next leg fuel | Breaks: next leg fuel | Breaks: ride | Breaks: ride, next leg fuel | Breaks: late | Breaks: level not usable | Breaks: ride, ice | Breaks: late |
| What to fly (change these) |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | T1 | T1 | T1 | T1 | T1 | T1 | T2 | T2 | T2 | T2 | T1 | T3 |
| Altitude, ft | 16000 | 20000 | 17000 | 16000 | 16000 | 20000 | 16000 | 16000 | 20000 | 18000 | 14000 | 16000 |
| Power | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Max Cruise | Max Cruise | Normal Cruise | Max Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise |
| Change at fix (blank = none) |   |   |   | LBL |   |   |   |   |   |   |   |   |
| Altitude after, ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Power after |   |   |   | Max Cruise |   |   |   |   |   |   |   |   |
| What you get |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, wheels up to wheels down, min | 114.537 | 125.354 | 116.454 | 110.487 | 106.53 | 117.563 | 112.931 | 104.999 | 124.094 | 118.222 | 112.145 | 125.686 |
| Time, h:mm | 1:55:00 | 2:05:00 | 1:56:00 | 1:50:00 | 1:47:00 | 1:58:00 | 1:53:00 | 1:45:00 | 2:04:00 | 1:58:00 | 1:52:00 | 2:06:00 |
| Lands, UTC | 2026-12-17 13:55 | 2026-12-17 14:05 | 2026-12-17 13:56 | 2026-12-17 13:50 | 2026-12-17 13:47 | 2026-12-17 13:58 | 2026-12-17 13:53 | 2026-12-17 13:45 | 2026-12-17 14:04 | 2026-12-17 13:58 | 2026-12-17 13:52 | 2026-12-17 14:06 |
| Lands, local | 2026-12-17 06:55 | 2026-12-17 07:05 | 2026-12-17 06:56 | 2026-12-17 06:50 | 2026-12-17 06:47 | 2026-12-17 06:58 | 2026-12-17 06:53 | 2026-12-17 06:45 | 2026-12-17 07:04 | 2026-12-17 06:58 | 2026-12-17 06:52 | 2026-12-17 07:06 |
| Minutes ahead of the promise | 5.4634 | -5.3542 | 3.546 | 9.5126 | 13.4703 | 2.4371 | 7.0687 | 15.0006 | -4.0945 | 1.7782 | 7.8553 | -5.6864 |
| Fuel burned with start and taxi, lb | 959.354 | 962.847 | 954.485 | 1024.16 | 1094.02 | 1091.68 | 946.463 | 1078.16 | 953.865 | 948.043 | 980.571 | 1045.38 |
| Fuel on landing, lb | 1390.65 | 1387.15 | 1395.52 | 1325.84 | 1255.98 | 1258.32 | 1403.54 | 1271.84 | 1396.14 | 1401.96 | 1369.43 | 1304.62 |
| Above the floor, lb | 790.646 | 787.153 | 795.515 | 725.838 | 655.985 | 658.321 | 803.537 | 671.836 | 796.135 | 801.957 | 769.429 | 704.619 |
| Next leg's first choice would land with, lb | 651.442 | 647.948 | 656.311 | 586.634 | 516.781 | 519.117 | 664.333 | 532.632 | 656.931 | 662.752 | 630.225 | 565.415 |
| Ride in level cruise |   |   |   |   |   |   |   |   |   |   |   |   |
| Smooth, min | 94.9319 | 98.5495 | 95.1493 | 90.8827 | 86.925 | 90.7582 | 61.6583 | 56.4409 | 97.2898 | 95.2171 | 82.4879 | 84.2723 |
| Light chop, min | 0 | 0 | 0 | 0 | 0 | 0 | 15.0166 | 13.7278 | 0 | 0 | 12.4021 | 21.8094 |
| Moderate, min | 0 | 0 | 0 | 0 | 0 | 0 | 16.6517 | 15.226 | 0 | 0 | 0.8499 | 0 |
| In icing, min | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 39.186 | 0 |
| Highest EDR | 0.11 | 0.08 | 0.1 | 0.11 | 0.11 | 0.08 | 0.21 | 0.21 | 0.08 | 0.09 | 0.26 | 0.14 |
| Cabin |   |   |   |   |   |   |   |   |   |   |   |   |
| Cabin altitude at highest level, ft | 3427.35 | 6053.22 | 4097.06 | 3427.35 | 3427.35 | 6053.22 | 3427.35 | 3427.35 | 6053.22 | 4758.05 | 2062.46 | 3427.35 |
| Below the limit by, ft | 6572.65 | 3946.78 | 5902.94 | 6572.65 | 6572.65 | 3946.78 | 6572.65 | 6572.65 | 3946.78 | 5241.95 | 7937.54 | 6572.65 |
| Climb and descent |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest EDR below cruise, departure field | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| Highest EDR below cruise, arrival field | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| Against the rules |   |   |   |   |   |   |   |   |   |   |   |   |
| No moderate in cruise | ok | ok | ok | ok | ok | ok | NO | NO | ok | ok | NO | ok |
| No icing in cruise | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | NO | ok |
| Below severe in climb and descent | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Promise kept | ok | NO | ok | ok | ok | ok | ok | ok | NO | ok | ok | NO |
| Floor kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Next leg still works | ok | ok | ok | fuel saver | NO | NO | ok | NO | ok | ok | ok | fuel saver |
| Cabin limit | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Minimum altitude | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Level usable (altimeter) | ok | ok | ok | ok | ok | ok | ok | ok | ok | NO | ok | ok |
| Cruise at a wrong-way level, nm | 0 | 0 | 299.066 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Workings |   |   |   |   |   |   |   |   |   |   |   |   |
| Route, nm | 348.2 | 348.2 | 348.2 | 348.2 | 348.2 | 348.2 | 339.8 | 339.8 | 339.8 | 339.8 | 348.2 | 376.4 |
| Climb table row | 9 | 11 | 9 | 9 | 9 | 11 | 9 | 9 | 11 | 10 | 8 | 9 |
| Climb, min | 9.75 | 14.35 | 10.8 | 9.75 | 9.75 | 14.35 | 9.75 | 9.75 | 14.35 | 11.85 | 7.95 | 9.75 |
| Climb distance in still air, nm | 26.74 | 40.64 | 29.89 | 26.74 | 26.74 | 40.64 | 26.74 | 26.74 | 40.64 | 33.04 | 21.44 | 26.74 |
| Climb fuel, lb | 102.9 | 138.9 | 111.4 | 102.9 | 102.9 | 138.9 | 102.9 | 102.9 | 138.9 | 119.9 | 86.9 | 102.9 |
| Climb wind level, ft | 9000 | 11000 | 9000 | 9000 | 9000 | 11000 | 9000 | 9000 | 11000 | 10000 | 8000 | 9000 |
| Wind from | 220 | 235 | 220 | 220 | 220 | 235 | 220 | 220 | 235 | 225 | 215 | 220 |
| Wind, kt | 36 | 37 | 36 | 36 | 36 | 37 | 36 | 36 | 37 | 36 | 37 | 36 |
| Course | 294 | 294 | 294 | 294 | 294 | 294 | 290 | 290 | 290 | 290 | 294 | 265 |
| Tailwind (+), kt | -9.9229 | -19.0564 | -9.9229 | -9.9229 | -9.9229 | -19.0564 | -12.3127 | -12.3127 | -21.2223 | -15.2143 | -7.0599 | -25.4558 |
| Top of climb, nm from departure | 25.1275 | 36.0823 | 28.1039 | 25.1275 | 25.1275 | 36.0823 | 24.7392 | 24.7392 | 35.5643 | 30.0352 | 20.5046 | 22.6034 |
| Descent table row | 9 | 11 | 9 | 9 | 9 | 11 | 9 | 9 | 11 | 10 | 8 | 9 |
| Descent, min | 6.8547 | 9.4547 | 7.5047 | 6.8547 | 6.8547 | 9.4547 | 6.8547 | 6.8547 | 9.4547 | 8.1547 | 5.4547 | 6.8547 |

… (14 more rows in the original file)

**Sheet: Leg 2**

| Leg 2: KTAD to KROW |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are yours to change: route, altitude, power, or a change at a fix. Times and fuel follow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Profile number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Profile | R3 FL190, Normal Cruise | R4 FL190, 170 KIAS | R3 FL190, 170 KIAS | R3 FL190, Normal Cruise, then 16,000 from TCC | R3 FL200, Normal Cruise | R3 FL180, Normal Cruise | R3 16,000, Normal Cruise | R2 FL190, Normal Cruise | R1 FL190, Normal Cruise | R4 FL190, Normal Cruise | R4 FL190, Long Range | R3 FL190, Long Range |
| Why it is here | FIRST CHOICE | SECOND CHOICE. 40 nm more room from the wave | Fuel saver for the first choice | If ATC will not give FL190 past Tucumcari | Next level up | Next level down | Low, more cabin margin | Tucumcari without Tobe | Direct, the shortest | Long way at Normal Cruise | Long way at Long Range | First choice at Long Range |
| Verdict | Works, if ATC allows the level | Works, if ATC allows the level | Works, if ATC allows the level | Works | Breaks: cabin | Breaks: level not usable | Works, if ATC allows the level | Breaks: ride | Breaks: ride | Breaks: fuel floor | Breaks: fuel floor | Works, if ATC allows the level |
| What to fly (change these) |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | R3 | R4 | R3 | R3 | R3 | R3 | R3 | R2 | R1 | R4 | R4 | R3 |
| Altitude, ft | 19000 | 19000 | 19000 | 19000 | 20000 | 18000 | 16000 | 19000 | 19000 | 19000 | 19000 | 19000 |
| Power | Normal Cruise | 170 KIAS | 170 KIAS | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Long Range | Long Range |
| Change at fix (blank = none) |   |   |   | TCC |   |   |   |   |   |   |   |   |
| Altitude after, ft |   |   |   | 16000 |   |   |   |   |   |   |   |   |
| Power after |   |   |   |   |   |   |   |   |   |   |   |   |
| What you get |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, wheels up to wheels down, min | 93.9656 | 110.814 | 95.2866 | 92.8131 | 94.5093 | 93.2706 | 91.8443 | 84.9861 | 79.4511 | 109.239 | 127.561 | 108.961 |
| Time, h:mm | 1:34:00 | 1:51:00 | 1:35:00 | 1:33:00 | 1:35:00 | 1:33:00 | 1:32:00 | 1:25:00 | 1:19:00 | 1:49:00 | 2:08:00 | 1:49:00 |
| Lands, UTC | 2026-12-17 16:49 | 2026-12-17 17:06 | 2026-12-17 16:50 | 2026-12-17 16:48 | 2026-12-17 16:50 | 2026-12-17 16:48 | 2026-12-17 16:47 | 2026-12-17 16:40 | 2026-12-17 16:34 | 2026-12-17 17:04 | 2026-12-17 17:23 | 2026-12-17 17:04 |
| Lands, local | 2026-12-17 09:49 | 2026-12-17 10:06 | 2026-12-17 09:50 | 2026-12-17 09:48 | 2026-12-17 09:50 | 2026-12-17 09:48 | 2026-12-17 09:47 | 2026-12-17 09:40 | 2026-12-17 09:34 | 2026-12-17 10:04 | 2026-12-17 10:23 | 2026-12-17 10:04 |
| Minutes ahead of the promise | 11.0344 | -5.814 | 9.7134 | 12.1869 | 10.4907 | 11.7294 | 13.1557 | 20.0139 | 25.5489 | -4.2393 | -22.5613 | -3.9607 |
| Fuel burned with start and taxi, lb | 739.204 | 779.572 | 682.663 | 753.603 | 729.702 | 748.098 | 766.673 | 674.421 | 634.695 | 848.63 | 814.772 | 711.15 |
| Fuel on landing, lb | 651.442 | 611.073 | 707.983 | 637.043 | 660.943 | 642.548 | 623.973 | 716.224 | 755.95 | 542.015 | 575.874 | 679.496 |
| Above the floor, lb | 51.4415 | 11.0735 | 107.983 | 37.043 | 60.9435 | 42.5475 | 23.9727 | 116.224 | 155.95 | -57.9846 | -24.1265 | 79.4957 |
| Next leg's first choice would land with, lb | - | - | - | - | - | - | - | - | - | - | - | - |
| Ride in level cruise |   |   |   |   |   |   |   |   |   |   |   |   |
| Smooth, min | 70.0044 | 86.8528 | 71.3254 | 70.8019 | 68.6481 | 71.2094 | 52.8138 | 39.411 | 12.7237 | 85.2781 | 103.6 | 84.9995 |
| Light chop, min | 0 | 0 | 0 | 0 | 0 | 0 | 20.3693 | 0 | 0 | 0 | 0 | 0 |
| Moderate, min | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.6139 | 42.7661 | 0 | 0 | 0 |
| In icing, min | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Highest EDR | 0.09 | 0.09 | 0.09 | 0.11 | 0.08 | 0.12 | 0.15 | 0.16 | 0.16 | 0.09 | 0.09 | 0.09 |
| Cabin |   |   |   |   |   |   |   |   |   |   |   |   |
| Cabin altitude at highest level, ft | 5410.16 | 5410.16 | 5410.16 | 5410.16 | 6053.22 | 4758.05 | 3427.35 | 5410.16 | 5410.16 | 5410.16 | 5410.16 | 5410.16 |
| Below the limit by, ft | 351.841 | 351.841 | 351.841 | 351.841 | -291.216 | 1003.95 | 2334.65 | 351.841 | 351.841 | 351.841 | 351.841 | 351.841 |
| Climb and descent |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest EDR below cruise, departure field | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 |
| Highest EDR below cruise, arrival field | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 |
| Against the rules |   |   |   |   |   |   |   |   |   |   |   |   |
| No moderate in cruise | ok | ok | ok | ok | ok | ok | ok | NO | NO | ok | ok | ok |
| No icing in cruise | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Below severe in climb and descent | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Promise kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Floor kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | NO | NO | ok |
| Next leg still works | - | - | - | - | - | - | - | - | - | - | - | - |
| Cabin limit | ok | ok | ok | ok | NO | ok | ok | ok | ok | ok | ok | ok |
| Minimum altitude | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Level usable (altimeter) | ok | ok | ok | ok | ok | NO | ok | ok | ok | ok | ok | ok |
| Cruise at a wrong-way level, nm | 94.2385 | 182.287 | 94.2385 | 0 | 115.746 | 125.751 | 133.946 | 94.2385 | 0 | 182.287 | 182.287 | 94.2385 |
| Workings |   |   |   |   |   |   |   |   |   |   |   |   |
| Route, nm | 281.8 | 329.4 | 281.8 | 281.8 | 281.8 | 281.8 | 281.8 | 251.7 | 237.7 | 329.4 | 329.4 | 281.8 |
| Climb table row | 10 | 10 | 10 | 10 | 11 | 10 | 9 | 10 | 10 | 10 | 10 | 10 |
| Climb, min | 10.7809 | 10.7809 | 10.7809 | 10.7809 | 12.0309 | 9.5309 | 7.4309 | 10.7809 | 10.7809 | 10.7809 | 10.7809 | 10.7809 |
| Climb distance in still air, nm | 30.9332 | 30.9332 | 30.9332 | 30.9332 | 34.7332 | 27.1332 | 20.8332 | 30.9332 | 30.9332 | 30.9332 | 30.9332 | 30.9332 |
| Climb fuel, lb | 100.047 | 100.047 | 100.047 | 100.047 | 109.547 | 90.547 | 73.547 | 100.047 | 100.047 | 100.047 | 100.047 | 100.047 |
| Climb wind level, ft | 12000 | 12000 | 12000 | 12000 | 13000 | 12000 | 11000 | 12000 | 12000 | 12000 | 12000 | 12000 |
| Wind from | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 |
| Wind, kt | 47 | 47 | 47 | 47 | 50 | 47 | 44 | 47 | 47 | 47 | 47 | 47 |
| Course | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 164 | 182 | 90 | 90 | 90 |
| Tailwind (+), kt | 44.1656 | 44.1656 | 44.1656 | 44.1656 | 46.9846 | 44.1656 | 41.3465 | -3.2786 | -17.6065 | 44.1656 | 44.1656 | 44.1656 |
| Top of climb, nm from departure | 38.8689 | 38.8689 | 38.8689 | 38.8689 | 44.1543 | 34.1488 | 25.9539 | 30.3441 | 27.7696 | 38.8689 | 38.8689 | 38.8689 |
| Descent table row | 10 | 10 | 10 | 9 | 11 | 10 | 9 | 10 | 10 | 10 | 10 | 10 |
| Descent, min | 10.1803 | 10.1803 | 10.1803 | 8.2303 | 10.8303 | 9.5303 | 8.2303 | 10.1803 | 10.1803 | 10.1803 | 10.1803 | 10.1803 |

… (14 more rows in the original file)

**Sheet: Leg 3**

| Leg 3: KROW to KTAD |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are yours to change: route, altitude, power, or a change at a fix. Times and fuel follow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Profile number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Profile | R3 FL190, Normal Cruise, then FL200 from TCC | R4 FL210, Normal Cruise, then FL200 from DHT | R3 FL190, Normal Cruise | R3 FL210, Normal Cruise, then FL220 from TCC | R3 FL190, Max Cruise, then FL200 from TCC | R3 FL190, Long Range, then FL200 from TCC | R2 FL190, Normal Cruise, then FL200 from TCC | R1 FL200, Normal Cruise | R1 FL240, Normal Cruise | R3 FL180, Normal Cruise | R3 17,000, Normal Cruise, then 16,000 from TCC | R4 FL210, Long Range, then FL200 from DHT |
| Why it is here | FIRST CHOICE | SECOND CHOICE. 40 nm more room from the wave | One level all the way | Higher, if the rough air tops out higher | First choice, faster | First choice, less fuel | Tucumcari without Tobe | Direct, the shortest | Direct, higher | Lower | Lower still | Long way at Long Range |
| Verdict | Works | Works, then fuel saver next leg | Works, if ATC allows the level | Works | Works, then fuel saver next leg | Works | Breaks: ride | Breaks: ride | Breaks: ride | Breaks: level not usable | Breaks: ride | Works |
| What to fly (change these) |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | R3 | R4 | R3 | R3 | R3 | R3 | R2 | R1 | R1 | R3 | R3 | R4 |
| Altitude, ft | 19000 | 21000 | 19000 | 21000 | 19000 | 19000 | 19000 | 20000 | 24000 | 18000 | 17000 | 21000 |
| Power | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Max Cruise | Long Range | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Long Range |
| Change at fix (blank = none) | TCC | DHT |   | TCC | TCC | TCC | TCC |   |   |   | TCC | DHT |
| Altitude after, ft | 20000 | 20000 |   | 22000 | 20000 | 20000 | 20000 |   |   |   | 16000 | 20000 |
| Power after |   |   |   |   | Max Cruise | Long Range |   |   |   |   |   | Long Range |
| What you get |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, wheels up to wheels down, min | 77.3957 | 91.5584 | 77.2201 | 78.0366 | 74.1646 | 85.699 | 69.108 | 65.302 | 66.5563 | 77.1127 | 77.2238 | 102.391 |
| Time, h:mm | 1:17:00 | 1:32:00 | 1:17:00 | 1:18:00 | 1:14:00 | 1:26:00 | 1:09:00 | 1:05:00 | 1:07:00 | 1:17:00 | 1:17:00 | 1:42:00 |
| Lands, UTC | 2026-12-17 20:47 | 2026-12-17 21:02 | 2026-12-17 20:47 | 2026-12-17 20:48 | 2026-12-17 20:44 | 2026-12-17 20:56 | 2026-12-17 20:39 | 2026-12-17 20:35 | 2026-12-17 20:37 | 2026-12-17 20:47 | 2026-12-17 20:47 | 2026-12-17 21:12 |
| Lands, local | 2026-12-17 13:47 | 2026-12-17 14:02 | 2026-12-17 13:47 | 2026-12-17 13:48 | 2026-12-17 13:44 | 2026-12-17 13:56 | 2026-12-17 13:39 | 2026-12-17 13:35 | 2026-12-17 13:37 | 2026-12-17 13:47 | 2026-12-17 13:47 | 2026-12-17 14:12 |
| Minutes ahead of the promise | 72.6043 | 58.4416 | 72.7799 | 71.9634 | 75.8354 | 64.301 | 80.892 | 84.698 | 83.4437 | 72.8873 | 72.7762 | 47.6091 |
| Fuel burned with start and taxi, lb | 621.192 | 712.347 | 627.363 | 605.143 | 700.207 | 584.705 | 563.025 | 534.07 | 514.533 | 637.541 | 658.736 | 675.824 |
| Fuel on landing, lb | 1278.81 | 1187.65 | 1272.64 | 1294.86 | 1199.79 | 1315.29 | 1336.97 | 1365.93 | 1385.47 | 1262.46 | 1241.26 | 1224.18 |
| Above the floor, lb | 678.808 | 587.653 | 672.637 | 694.857 | 599.793 | 715.295 | 736.975 | 765.93 | 785.467 | 662.459 | 641.264 | 624.176 |
| Next leg's first choice would land with, lb | 678.144 | 586.99 | 671.973 | 694.194 | 599.129 | 714.631 | 736.311 | 765.267 | 784.804 | 661.796 | 640.601 | 623.512 |
| Ride in level cruise |   |   |   |   |   |   |   |   |   |   |   |   |
| Smooth, min | 53.0265 | 64.4392 | 53.5009 | 49.5174 | 49.7954 | 61.3298 | 23.653 | 7.2704 | 1.3867 | 0 | 0 | 75.2717 |
| Light chop, min | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 55.2935 | 0 | 0 |
| Moderate, min | 0 | 0 | 0 | 0 | 0 | 0 | 21.0858 | 32.4124 | 30.2504 | 0 | 57.7546 | 0 |
| In icing, min | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Highest EDR | 0.09 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 | 0.16 | 0.16 | 0.16 | 0.14 | 0.3 | 0.08 |
| Cabin |   |   |   |   |   |   |   |   |   |   |   |   |
| Cabin altitude at highest level, ft | 6053.22 | 6687.06 | 5410.16 | 7311.52 | 6053.22 | 6053.22 | 6053.22 | 6053.22 | 8531.71 | 4758.05 | 4097.06 | 6687.06 |
| Below the limit by, ft | 3946.78 | 3312.94 | 4589.84 | 2688.47 | 3946.78 | 3946.78 | 3946.78 | 3946.78 | 1468.29 | 5241.95 | 5902.94 | 3312.94 |
| Climb and descent |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest EDR below cruise, departure field | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 |
| Highest EDR below cruise, arrival field | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| Against the rules |   |   |   |   |   |   |   |   |   |   |   |   |
| No moderate in cruise | ok | ok | ok | ok | ok | ok | NO | NO | NO | ok | NO | ok |
| No icing in cruise | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Below severe in climb and descent | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Promise kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Floor kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Next leg still works | ok | fuel saver | ok | ok | fuel saver | ok | ok | ok | ok | ok | ok | ok |
| Cabin limit | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Minimum altitude | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Level usable (altimeter) | ok | ok | ok | ok | ok | ok | ok | ok | ok | NO | ok | ok |
| Cruise at a wrong-way level, nm | 0 | 0 | 137.153 | 0 | 0 | 0 | 0 | 0 | 0 | 85.3473 | 0 | 0 |
| Workings |   |   |   |   |   |   |   |   |   |   |   |   |
| Route, nm | 281.8 | 329.4 | 281.8 | 281.8 | 281.8 | 281.8 | 251.7 | 237.7 | 237.7 | 281.8 | 281.8 | 329.4 |
| Climb table row | 10 | 11 | 10 | 11 | 10 | 10 | 10 | 11 | 13 | 10 | 9 | 11 |
| Climb, min | 11.9145 | 14.6645 | 11.9145 | 14.6645 | 11.9145 | 11.9145 | 11.9145 | 13.1645 | 19.7645 | 10.6645 | 9.6145 | 14.6645 |
| Climb distance in still air, nm | 33.8277 | 42.3277 | 33.8277 | 42.3277 | 33.8277 | 33.8277 | 33.8277 | 37.6277 | 58.5277 | 30.0277 | 26.8777 | 42.3277 |
| Climb fuel, lb | 113.638 | 133.638 | 113.638 | 133.638 | 113.638 | 113.638 | 113.638 | 123.138 | 168.138 | 104.138 | 95.6385 | 133.638 |
| Climb wind level, ft | 11000 | 12000 | 11000 | 12000 | 11000 | 11000 | 11000 | 12000 | 14000 | 11000 | 10000 | 12000 |
| Wind from | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 |
| Wind, kt | 61 | 67 | 61 | 67 | 61 | 61 | 61 | 67 | 76 | 61 | 57 | 67 |
| Course | 22 | 50 | 22 | 22 | 22 | 22 | 22 | 2 | 2 | 22 | 22 | 50 |
| Tailwind (+), kt | 36.7107 | 60.7226 | 36.7107 | 40.3216 | 36.7107 | 36.7107 | 36.7107 | 19.5889 | 22.2202 | 36.7107 | 34.3035 | 60.7226 |
| Top of climb, nm from departure | 41.1175 | 57.1688 | 41.1175 | 52.1826 | 41.1175 | 41.1175 | 41.1175 | 41.9257 | 65.8472 | 36.5527 | 32.3745 | 57.1688 |
| Descent table row | 11 | 11 | 10 | 12 | 11 | 11 | 11 | 11 | 13 | 10 | 9 | 11 |
| Descent, min | 9.4547 | 9.4547 | 8.8047 | 10.8547 | 9.4547 | 9.4547 | 9.4547 | 9.4547 | 12.1547 | 8.1547 | 6.8547 | 9.4547 |

… (14 more rows in the original file)

**Sheet: Leg 4**

| Leg 4: KTAD to KPWA |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are yours to change: route, altitude, power, or a change at a fix. Times and fuel follow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Profile number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Profile | T2 FL210, Normal Cruise | T2 FL230, Normal Cruise | T2 FL210, Long Range | T2 FL220, Normal Cruise | T2 FL200, Normal Cruise | T2 FL190, Normal Cruise | T2 17,000, Normal Cruise | T2 FL250, Normal Cruise | T2 FL270, Normal Cruise | T2 FL210, Max Cruise | T1 FL210, Normal Cruise | T3 FL210, Normal Cruise |
| Why it is here | FIRST CHOICE | SECOND CHOICE. If the ice tops reach FL210 | Fuel saver for the first choice | Between the two, wrong way for eastbound | A thousand lower, wrong way for eastbound | Next eastbound level down | In the cloud | More tailwind | Above the shear | First choice, faster | North about | South about |
| Verdict | Works | Works | Works | Works, if ATC allows the level | Works, if ATC allows the level | Breaks: ice | Breaks: ice | Breaks: ride | Breaks: cabin | Works | Breaks: ice | Works |
| What to fly (change these) |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | T2 | T2 | T2 | T2 | T2 | T2 | T2 | T2 | T2 | T2 | T1 | T3 |
| Altitude, ft | 21000 | 23000 | 21000 | 22000 | 20000 | 19000 | 17000 | 25000 | 27000 | 21000 | 21000 | 21000 |
| Power | Normal Cruise | Normal Cruise | Long Range | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Normal Cruise | Max Cruise | Normal Cruise | Normal Cruise |
| Change at fix (blank = none) |   |   |   |   |   |   |   |   |   |   |   |   |
| Altitude after, ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Power after |   |   |   |   |   |   |   |   |   |   |   |   |
| What you get |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, wheels up to wheels down, min | 77.3135 | 76.2456 | 82.7559 | 76.8539 | 77.484 | 77.963 | 78.8687 | 74.859 | 75.4882 | 75.0899 | 80.3625 | 86.3285 |
| Time, h:mm | 1:17:00 | 1:16:00 | 1:23:00 | 1:17:00 | 1:17:00 | 1:18:00 | 1:19:00 | 1:15:00 | 1:15:00 | 1:15:00 | 1:20:00 | 1:26:00 |
| Lands, UTC | 2026-12-17 23:47 | 2026-12-17 23:46 | 2026-12-17 23:53 | 2026-12-17 23:47 | 2026-12-17 23:47 | 2026-12-17 23:48 | 2026-12-17 23:49 | 2026-12-17 23:45 | 2026-12-17 23:45 | 2026-12-17 23:45 | 2026-12-17 23:50 | 2026-12-17 23:56 |
| Lands, local | 2026-12-17 17:47 | 2026-12-17 17:46 | 2026-12-17 17:53 | 2026-12-17 17:47 | 2026-12-17 17:47 | 2026-12-17 17:48 | 2026-12-17 17:49 | 2026-12-17 17:45 | 2026-12-17 17:45 | 2026-12-17 17:45 | 2026-12-17 17:50 | 2026-12-17 17:56 |
| Minutes ahead of the promise | 42.6865 | 43.7544 | 37.2441 | 43.1461 | 42.516 | 42.037 | 41.1313 | 45.141 | 44.5118 | 44.9101 | 39.6375 | 33.6715 |
| Fuel burned with start and taxi, lb | 600.663 | 575.819 | 561.135 | 588.147 | 612.221 | 625.326 | 654.841 | 552.941 | 545.199 | 673.856 | 621.87 | 662.823 |
| Fuel on landing, lb | 678.144 | 702.989 | 717.672 | 690.66 | 666.586 | 653.482 | 623.967 | 725.867 | 733.608 | 604.952 | 656.938 | 615.985 |
| Above the floor, lb | 78.1443 | 102.989 | 117.672 | 90.6605 | 66.5864 | 53.4818 | 23.9672 | 125.867 | 133.608 | 4.952 | 56.9378 | 15.9846 |
| Next leg's first choice would land with, lb | - | - | - | - | - | - | - | - | - | - | - | - |
| Ride in level cruise |   |   |   |   |   |   |   |   |   |   |   |   |
| Smooth, min | 47.6276 | 1.3484 | 53.07 | 44.968 | 49.9981 | 52.3771 | 28.3063 | 0 | 29.5023 | 45.404 | 50.6766 | 56.6426 |
| Light chop, min | 0 | 40.5613 | 0 | 0 | 0 | 0 | 28.5765 | 0 | 0 | 0 | 0 | 0 |
| Moderate, min | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35.2231 | 0 | 0 | 0 | 0 |
| In icing, min | 0 | 0 | 0 | 0 | 0 | 36.4677 | 38.691 | 0 | 0 | 0 | 41.2672 | 0 |
| Highest EDR | 0.08 | 0.14 | 0.08 | 0.1 | 0.08 | 0.1 | 0.13 | 0.19 | 0.11 | 0.08 | 0.08 | 0.08 |
| Cabin |   |   |   |   |   |   |   |   |   |   |   |   |
| Cabin altitude at highest level, ft | 6687.06 | 7926.46 | 6687.06 | 7311.52 | 6053.22 | 5410.16 | 4097.06 | 9127.12 | 10287.9 | 6687.06 | 6687.06 | 6687.06 |
| Below the limit by, ft | 3312.94 | 2073.54 | 3312.94 | 2688.47 | 3946.78 | 4589.84 | 5902.94 | 872.88 | -287.871 | 3312.94 | 3312.94 | 3312.94 |
| Climb and descent |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest EDR below cruise, departure field | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 |
| Highest EDR below cruise, arrival field | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 |
| Against the rules |   |   |   |   |   |   |   |   |   |   |   |   |
| No moderate in cruise | ok | ok | ok | ok | ok | ok | ok | NO | ok | ok | ok | ok |
| No icing in cruise | ok | ok | ok | ok | ok | NO | NO | ok | ok | ok | NO | ok |
| Below severe in climb and descent | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Promise kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Floor kept | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Next leg still works | - | - | - | - | - | - | - | - | - | - | - | - |
| Cabin limit | ok | ok | ok | ok | ok | ok | ok | ok | NO | ok | ok | ok |
| Minimum altitude | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Level usable (altimeter) | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| Cruise at a wrong-way level, nm | 0 | 0 | 0 | 227.895 | 246.481 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Workings |   |   |   |   |   |   |   |   |   |   |   |   |
| Route, nm | 339.8 | 339.8 | 339.8 | 339.8 | 339.8 | 339.8 | 339.8 | 339.8 | 339.8 | 339.8 | 348.2 | 376.4 |
| Climb table row | 11 | 12 | 11 | 12 | 11 | 10 | 9 | 13 | 14 | 11 | 11 | 11 |
| Climb, min | 13.5309 | 16.8309 | 13.5309 | 15.0309 | 12.0309 | 10.7809 | 8.4809 | 20.8309 | 25.8309 | 13.5309 | 13.5309 | 13.5309 |
| Climb distance in still air, nm | 39.4332 | 49.8832 | 39.4332 | 44.1332 | 34.7332 | 30.9332 | 23.9832 | 62.7832 | 79.0832 | 39.4332 | 39.4332 | 39.4332 |
| Climb fuel, lb | 120.047 | 142.547 | 120.047 | 130.547 | 109.547 | 100.047 | 82.047 | 168.547 | 199.547 | 120.047 | 120.047 | 120.047 |
| Climb wind level, ft | 13000 | 14000 | 13000 | 14000 | 13000 | 12000 | 11000 | 15000 | 16000 | 13000 | 13000 | 13000 |
| Wind from | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 | 255 |
| Wind, kt | 50 | 53 | 50 | 53 | 50 | 49 | 46 | 56 | 60 | 50 | 50 | 50 |
| Course | 104 | 104 | 104 | 104 | 104 | 104 | 104 | 104 | 104 | 104 | 90 | 129 |
| Tailwind (+), kt | 43.731 | 46.3548 | 43.731 | 46.3548 | 43.731 | 42.8564 | 40.2325 | 48.9787 | 52.4772 | 43.731 | 48.2963 | 29.3893 |
| Top of climb, nm from departure | 49.2952 | 62.8864 | 49.2952 | 55.7458 | 43.5019 | 38.6337 | 29.67 | 79.7877 | 101.675 | 49.2952 | 50.3247 | 46.0609 |
| Descent table row | 11 | 12 | 11 | 12 | 11 | 10 | 9 | 13 | 14 | 11 | 11 | 11 |
| Descent, min | 13.155 | 14.505 | 13.155 | 13.855 | 12.455 | 11.805 | 10.505 | 15.805 | 17.155 | 13.155 | 13.155 | 13.155 |

… (14 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change any yellow cell. Everything else follows. |   |   |   |   |   |   |
| Per leg |   | Leg 1 | Leg 2 | Leg 3 | Leg 4 | Where it comes from |
| From |   | KPWA | KTAD | KROW | KTAD | Trip sheet |
| To |   | KTAD | KROW | KTAD | KPWA | Trip sheet |
| Direction in route library |   | O | O | R | R | O as printed, R return |
| Wheels up | UTC | 2026-12-17 12:00 | 2026-12-17 15:15 | 2026-12-17 19:30 | 2026-12-17 22:30 | Trip sheet. Locked by Judy |
| Promised on the ground | UTC | 2026-12-17 14:00 | 2026-12-17 17:00 | 2026-12-17 22:00 | 2026-12-18 00:30 | Trip sheet |
| Does being late break it? |   | Yes | No | Yes | Yes | Leg 2: the ambulance will wait |
| Patient on board? |   | No | Yes | No | No | Trip sheet |
| Weather hour used |   | Thu 17 12Z | Thu 17 15Z | Thu 17 21Z | Fri 18 00Z | Closest to mid-leg. Checked below |
| Cabin altitude limit | ft | 10000 | 5762 | 10000 | 10000 | Leg 2: Dr. Hughes's letter. Others: house rule |
| Extra headwind to test | kt | 0 | 0 | 0 | 0 | Added all along the leg, climb and descent too |
| Arrival local time | h from UTC | -7 | -7 | -7 | -6 | MST, MST, MST, CST |
| Departure field elevation | ft | 1300 | 5762 | 3671 | 5762 | Route library |
| Arrival field elevation | ft | 5762 | 3671 | 5762 | 1300 | Route library |
| Ramp fuel at start | lb | 2350 | 1390.65 | 1900 | 1278.81 | Trip sheet. Legs 2 and 4 are what is left from the leg before |
| Whole trip |   | Value | Where it comes from |   |   |   |
| Fuel floor on landing | lb | 600 | Trip sheet |   |   |   |
| Start and taxi, each departure | lb | 50 | How we pick a profile, step 6 |   |   |   |
| Approach time, each arrival | min | 3 | Step 6 |   |   |   |
| Approach fuel, each arrival | lb | 30 | Step 6 |   |   |   |
| Light turbulence from EDR |   | 0.13 | Grid notes, row for airplanes under 15,500 lb. The website shading uses 0.15 |   |   |   |
| Moderate from EDR |   | 0.16 | Same row. The website shading uses 0.22 |   |   |   |
| Severe from EDR |   | 0.36 | Same row. The website shading uses 0.44 |   |   |   |
| Cabin differential | psi | 5 | Operating data |   |   |   |
| Count the wave reports? |   | Yes | Yes or No. No shows the grid by itself |   |   |   |
| Sea level pressure | psi | 14.696 | Standard atmosphere |   |   |   |
| Weather hour check | UTC | Leg 1 | Leg 2 | Leg 3 | Leg 4 | Hours from mid-leg of the first choice |
| Tue 15 18Z | 2026-12-15 18:00 | 42.9545 | 46.033 | 50.145 | 53.1443 |   |
| Thu 17 12Z | 2026-12-17 12:00 | 0.9545 | 4.033 | 8.145 | 11.1443 |   |
| Thu 17 15Z | 2026-12-17 15:00 | 2.0455 | 1.033 | 5.145 | 8.1443 |   |
| Thu 17 18Z | 2026-12-17 18:00 | 5.0455 | 1.967 | 2.145 | 5.1443 |   |
| Thu 17 21Z | 2026-12-17 21:00 | 8.0455 | 4.967 | 0.855 | 2.1443 |   |
| Fri 18 00Z | 2026-12-18 | 11.0455 | 7.967 | 3.855 | 0.8557 |   |
| Closest hour |   | Thu 17 12Z | Thu 17 15Z | Thu 17 21Z | Fri 18 00Z |   |
| Same as the hour used? |   | Yes | Yes | Yes | Yes |   |

**Sheet: Segments**

| Segment workings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per route segment for each profile, eight rows per profile. Steps 2, 3 and the worked example in "How we pick a profile". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg | Profile | Seq | Route key | Route row | From | To | nm | True course | Var E | Min alt | Starts at nm | Ends at nm | After change? | Altitude | Power |
| 1 | 1 | 1 | O\|T1\|1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 0 | 59.6 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 2 | O\|T1\|2 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 59.6 | 119 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 3 | O\|T1\|3 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 119 | 186.3 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 4 | O\|T1\|4 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 186.3 | 228.5 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 5 | O\|T1\|5 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 228.5 | 270.7 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 6 | O\|T1\|6 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 270.7 | 312.8 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 7 | O\|T1\|7 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 312.8 | 348.2 | 0 | 16000 | Normal Cruise |
| 1 | 1 | 8 | O\|T1\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2 | 1 | O\|T1\|1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 0 | 59.6 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 2 | O\|T1\|2 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 59.6 | 119 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 3 | O\|T1\|3 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 119 | 186.3 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 4 | O\|T1\|4 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 186.3 | 228.5 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 5 | O\|T1\|5 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 228.5 | 270.7 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 6 | O\|T1\|6 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 270.7 | 312.8 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 7 | O\|T1\|7 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 312.8 | 348.2 | 0 | 20000 | Normal Cruise |
| 1 | 2 | 8 | O\|T1\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 3 | 1 | O\|T1\|1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 0 | 59.6 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 2 | O\|T1\|2 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 59.6 | 119 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 3 | O\|T1\|3 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 119 | 186.3 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 4 | O\|T1\|4 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 186.3 | 228.5 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 5 | O\|T1\|5 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 228.5 | 270.7 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 6 | O\|T1\|6 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 270.7 | 312.8 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 7 | O\|T1\|7 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 312.8 | 348.2 | 0 | 17000 | Normal Cruise |
| 1 | 3 | 8 | O\|T1\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 4 | 1 | O\|T1\|1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 0 | 59.6 | 0 | 16000 | Normal Cruise |
| 1 | 4 | 2 | O\|T1\|2 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 59.6 | 119 | 0 | 16000 | Normal Cruise |
| 1 | 4 | 3 | O\|T1\|3 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 119 | 186.3 | 0 | 16000 | Normal Cruise |
| 1 | 4 | 4 | O\|T1\|4 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 186.3 | 228.5 | 1 | 16000 | Max Cruise |
| 1 | 4 | 5 | O\|T1\|5 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 228.5 | 270.7 | 1 | 16000 | Max Cruise |
| 1 | 4 | 6 | O\|T1\|6 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 270.7 | 312.8 | 1 | 16000 | Max Cruise |
| 1 | 4 | 7 | O\|T1\|7 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 312.8 | 348.2 | 1 | 16000 | Max Cruise |
| 1 | 4 | 8 | O\|T1\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 5 | 1 | O\|T1\|1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 0 | 59.6 | 0 | 16000 | Max Cruise |
| 1 | 5 | 2 | O\|T1\|2 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 59.6 | 119 | 0 | 16000 | Max Cruise |
| 1 | 5 | 3 | O\|T1\|3 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 119 | 186.3 | 0 | 16000 | Max Cruise |
| 1 | 5 | 4 | O\|T1\|4 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 186.3 | 228.5 | 0 | 16000 | Max Cruise |
| 1 | 5 | 5 | O\|T1\|5 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 228.5 | 270.7 | 0 | 16000 | Max Cruise |
| 1 | 5 | 6 | O\|T1\|6 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 270.7 | 312.8 | 0 | 16000 | Max Cruise |
| 1 | 5 | 7 | O\|T1\|7 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 312.8 | 348.2 | 0 | 16000 | Max Cruise |
| 1 | 5 | 8 | O\|T1\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 6 | 1 | O\|T1\|1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 0 | 59.6 | 0 | 20000 | Max Cruise |
| 1 | 6 | 2 | O\|T1\|2 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 59.6 | 119 | 0 | 20000 | Max Cruise |
| 1 | 6 | 3 | O\|T1\|3 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 119 | 186.3 | 0 | 20000 | Max Cruise |
| 1 | 6 | 4 | O\|T1\|4 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 186.3 | 228.5 | 0 | 20000 | Max Cruise |
| 1 | 6 | 5 | O\|T1\|5 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 228.5 | 270.7 | 0 | 20000 | Max Cruise |
| 1 | 6 | 6 | O\|T1\|6 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 270.7 | 312.8 | 0 | 20000 | Max Cruise |
| 1 | 6 | 7 | O\|T1\|7 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 312.8 | 348.2 | 0 | 20000 | Max Cruise |
| 1 | 6 | 8 | O\|T1\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 7 | 1 | O\|T2\|1 | 8 | KPWA | P04 | 50.1 | 290 | 3 | 4000 | 0 | 50.1 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 2 | O\|T2\|2 | 9 | P04 | P05 | 50 | 290 | 3.7 | 4000 | 50.1 | 100.1 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 3 | O\|T2\|3 | 10 | P05 | P06 | 49.8 | 291 | 4.5 | 4500 | 100.1 | 149.9 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 4 | O\|T2\|4 | 11 | P06 | GUY | 49.7 | 291 | 5.2 | 5500 | 149.9 | 199.6 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 5 | O\|T2\|5 | 12 | GUY | P07 | 46.8 | 284 | 5.9 | 6500 | 199.6 | 246.4 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 6 | O\|T2\|6 | 13 | P07 | P08 | 46.8 | 285 | 6.6 | 8000 | 246.4 | 293.2 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 7 | O\|T2\|7 | 14 | P08 | KTAD | 46.6 | 285 | 7.3 | 9500 | 293.2 | 339.8 | 0 | 16000 | Normal Cruise |
| 1 | 7 | 8 | O\|T2\|8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 8 | 1 | O\|T2\|1 | 8 | KPWA | P04 | 50.1 | 290 | 3 | 4000 | 0 | 50.1 | 0 | 16000 | Max Cruise |

… (327 more rows and more columns in the original file)

**Sheet: Wave reports**

| Tuesday pilot reports that show what the grid leaves out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The grid is a 20 km model with smoothed terrain. Its EDR covers shear and boundary-layer turbulence, not mountain wave. Grid values are the Tuesday 18Z hour at the nearest route point and level. |   |   |   |   |   |   |   |   |   |   |   |
| Report (Tue) | Altitude | Aircraft | Position given | Lat | Lon | nm west of the Tobe-Tucumcari line | Nearest route point | On route | Reported ride | Grid EDR there | What the grid calls it |
| 1748Z | 19000 | PC-12 | CIM084024 | 36.477 | -104.375 | 37 | P14 | R1 | MOD, wave +/-1000 fpm | 0.09 | Smooth |
| 1806Z | 21000 | King Air 200 | CIM090005 | 36.48 | -104.769 | 56 | P14 | west of R1 | MOD, wave, worse at 170 | 0.08 | Smooth |
| 1822Z | 21000 | King Air 200 | TCC299050 | 35.679 | -104.418 | 40 | P15 | R1 | MOD, wave +/-1200 fpm | 0.08 | Smooth |
| 1840Z | 19000 | King Air 90 | CIM074038 | 36.58 | -104.092 | 24 | P18 | R2 | MOD, wave +/-1000 fpm. Smooth 25 E | 0.09 | Smooth |
| 1905Z | 19000 | PC-12 | TCC239046 | 34.878 | -104.46 | 42 | P16 | R1 | LGT-MOD, wave | 0.08 | Smooth |
| 1935Z | 23000 | King Air 90 | CIM100030 | 36.337 | -104.281 | 33 | P14 | R1 / R2 | MOD, wave. Climb from 190 no help | 0.08 | Smooth |
| 2005Z | 21000 | B738 | TCC299050 | 35.679 | -104.418 | 40 | P15 | R1 | LGT CHOP (a heavier airplane, same air) | 0.08 | Smooth |
| 2014Z | 20000 | King Air 90 | CIM147054 | 35.676 | -104.399 | 39 | P15 | R1 | MOD. Deviated E to TCC, smooth 35 E | 0.08 | Smooth |
| 2036Z | 20000 | TBM 9 | CIM103046 | 36.217 | -103.982 | 18 | P18 | R2 (midway P18-P19) | LGT-MOD, wave +/-700. Smooth 20 E | 0.08 | Smooth |
| 1811Z | 19000 | King Air 90 | TCC352083 | 36.565 | -103.611 | 1 | P20 | R3 | NEG, smooth all the way down from LAA | 0.08 | Smooth |
| 1915Z | 17000 | King Air 200 | TCC352042 | 35.882 | -103.605 | 0 | P21 | R3 | NEG | 0.09 | Smooth |
| 2022Z | 18000 | PC-12 | TCC352045 | 35.932 | -103.605 | 0 | P21 | R3 | NEG | 0.08 | Smooth |
| 1912Z | 19000 | PC-12 | TBE | 37.258 | -103.6 | 0 | TBE | R3 / R4 / T1 | NEG | 0.08 | Smooth |
| 2048Z | 19000 | King Air 90 | TCC | 35.182 | -103.599 | 0 | TCC | R2 / R3 | NEG | 0.08 | Smooth |
| 1755Z | 16000 | PC-12 | TCC194040 | 34.561 | -103.897 | 15 | P22 | R2 / R3 | NEG | 0.09 | Smooth |
| 1942Z | 16000 | C425 | ROW015040 | 33.916 | -104.219 | 31 | P23 | R2 / R3 | OCNL LGT CHOP | 0.1 | Smooth |
| Positions use 8 deg E variation at CIM and ROW and 7.4 to 7.6 at TCC. CIM was not in the folder: I used 36.491 N 104.872 W. |   |   |   |   |   |   |   |   |   |   |   |
| Reading: on Tuesday the wave was rough from the mountains out to about 18 nm west of the Tobe-Tucumcari line, at FL190 to FL230. On the line itself, FL170 to FL190 was reported smooth. Climbing did not help. |   |   |   |   |   |   |   |   |   |   |   |
| Ridge winds Tuesday were about 35 kt. Thursday is forecast 40 to 50 by 15Z and 45 to 55 in the afternoon, so expect the wave at least this strong and possibly farther east. |   |   |   |   |   |   |   |   |   |   |   |
| Points treated as wave turbulence in level cruise (edit to test) |   |   |   |   |   |   |   |   |   |   |   |
| Route point | EDR to use at least | Why |   |   |   |   |   |   |   |   |   |
| P14 | 0.16 | Reported MOD at FL190 |   |   |   |   |   |   |   |   |   |
| P15 | 0.16 | Reported MOD at FL200 and FL210 |   |   |   |   |   |   |   |   |   |
| P16 | 0.16 | Reported LGT-MOD at FL190, with weaker wind than Thursday |   |   |   |   |   |   |   |   |   |
| P18 | 0.16 | Reported MOD at FL190 |   |   |   |   |   |   |   |   |   |
| P19 | 0.16 | My judgment, no report from here. It lies between the LGT-MOD report 22 nm NW and the smooth reports on the Tobe-Tucumcari line |   |   |   |   |   |   |   |   |   |
|   |   | spare |   |   |   |   |   |   |   |   |   |
|   |   | spare |   |   |   |   |   |   |   |   |   |
|   |   | spare |   |   |   |   |   |   |   |   |   |

**Sheet: Routes**

| Route library, west side |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rev 7, 2 Nov 2026. Courses are true. O = outbound as printed, R = the return direction (built from the same rows). |   |   |   |   |   |   |   |   |   |   |
| Key | Direction | Route | Seq | From | To | Dist nm | True course | Variation E | Min alt ft | Return course |
| O\|T1\|1 | O | T1 | 1 | KPWA | P01 | 59.6 | 294 | 3 | 4000 | 114 |
| O\|T1\|2 | O | T1 | 2 | P01 | GAG | 59.4 | 295 | 3.9 | 4000 | 114 |
| O\|T1\|3 | O | T1 | 3 | GAG | LBL | 67.3 | 309 | 4.7 | 5000 | 128 |
| O\|T1\|4 | O | T1 | 4 | LBL | P02 | 42.2 | 276 | 5.5 | 6000 | 96 |
| O\|T1\|5 | O | T1 | 5 | P02 | P03 | 42.2 | 276 | 6.1 | 7000 | 96 |
| O\|T1\|6 | O | T1 | 6 | P03 | TBE | 42.1 | 276 | 6.8 | 8500 | 96 |
| O\|T1\|7 | O | T1 | 7 | TBE | KTAD | 35.4 | 270 | 7.4 | 9500 | 90 |
| O\|T2\|1 | O | T2 | 1 | KPWA | P04 | 50.1 | 290 | 3 | 4000 | 110 |
| O\|T2\|2 | O | T2 | 2 | P04 | P05 | 50 | 290 | 3.7 | 4000 | 110 |
| O\|T2\|3 | O | T2 | 3 | P05 | P06 | 49.8 | 291 | 4.5 | 4500 | 110 |
| O\|T2\|4 | O | T2 | 4 | P06 | GUY | 49.7 | 291 | 5.2 | 5500 | 110 |
| O\|T2\|5 | O | T2 | 5 | GUY | P07 | 46.8 | 284 | 5.9 | 6500 | 104 |
| O\|T2\|6 | O | T2 | 6 | P07 | P08 | 46.8 | 285 | 6.6 | 8000 | 104 |
| O\|T2\|7 | O | T2 | 7 | P08 | KTAD | 46.6 | 285 | 7.3 | 9500 | 104 |
| O\|T3\|1 | O | T3 | 1 | KPWA | P09 | 49.7 | 265 | 3 | 3500 | 85 |
| O\|T3\|2 | O | T3 | 2 | P09 | P10 | 49.8 | 265 | 3.8 | 4000 | 85 |
| O\|T3\|3 | O | T3 | 3 | P10 | P11 | 49.8 | 265 | 4.5 | 4500 | 85 |
| O\|T3\|4 | O | T3 | 4 | P11 | PNH | 49.9 | 265 | 5.3 | 5500 | 85 |
| O\|T3\|5 | O | T3 | 5 | PNH | DHT | 65.9 | 321 | 6 | 6000 | 141 |
| O\|T3\|6 | O | T3 | 6 | DHT | P12 | 37.2 | 309 | 6.7 | 7000 | 129 |
| O\|T3\|7 | O | T3 | 7 | P12 | P13 | 37.1 | 309 | 7.1 | 9000 | 129 |
| O\|T3\|8 | O | T3 | 8 | P13 | KTAD | 37 | 309 | 7.5 | 9500 | 129 |
| O\|R1\|1 | O | R1 | 1 | KTAD | P14 | 47.5 | 182 | 8 | 12000 | 2 |
| O\|R1\|2 | O | R1 | 2 | P14 | P15 | 47.6 | 182 | 8 | 10500 | 2 |
| O\|R1\|3 | O | R1 | 3 | P15 | P16 | 47.5 | 182 | 8 | 9000 | 2 |
| O\|R1\|4 | O | R1 | 4 | P16 | P17 | 47.6 | 182 | 8 | 8000 | 2 |
| O\|R1\|5 | O | R1 | 5 | P17 | KROW | 47.5 | 182 | 8 | 7500 | 2 |
| O\|R2\|1 | O | R2 | 1 | KTAD | P18 | 43.2 | 164 | 8 | 11500 | 344 |
| O\|R2\|2 | O | R2 | 2 | P18 | P19 | 43.3 | 164 | 7.8 | 10000 | 344 |
| O\|R2\|3 | O | R2 | 3 | P19 | TCC | 43.3 | 164 | 7.6 | 8500 | 344 |
| O\|R2\|4 | O | R2 | 4 | TCC | P22 | 40.6 | 202 | 7.4 | 7500 | 22 |
| O\|R2\|5 | O | R2 | 5 | P22 | P23 | 40.6 | 202 | 7.7 | 7500 | 22 |
| O\|R2\|6 | O | R2 | 6 | P23 | KROW | 40.7 | 203 | 7.9 | 7000 | 22 |
| O\|R3\|1 | O | R3 | 1 | KTAD | TBE | 35.4 | 90 | 8 | 9500 | 270 |
| O\|R3\|2 | O | R3 | 2 | TBE | P20 | 41.5 | 180 | 7.4 | 8500 | 360 |
| O\|R3\|3 | O | R3 | 3 | P20 | P21 | 41.5 | 180 | 7.4 | 8000 | 360 |
| O\|R3\|4 | O | R3 | 4 | P21 | TCC | 41.5 | 180 | 7.4 | 7500 | 360 |
| O\|R3\|5 | O | R3 | 5 | TCC | P22 | 40.6 | 202 | 7.4 | 7500 | 22 |
| O\|R3\|6 | O | R3 | 6 | P22 | P23 | 40.6 | 202 | 7.7 | 7500 | 22 |
| O\|R3\|7 | O | R3 | 7 | P23 | KROW | 40.7 | 203 | 7.9 | 7000 | 22 |
| O\|R4\|1 | O | R4 | 1 | KTAD | TBE | 35.4 | 90 | 8 | 9500 | 270 |
| O\|R4\|2 | O | R4 | 2 | TBE | P24 | 43.2 | 144 | 7.4 | 8500 | 324 |
| O\|R4\|3 | O | R4 | 3 | P24 | DHT | 43.3 | 144 | 7.1 | 7000 | 324 |
| O\|R4\|4 | O | R4 | 4 | DHT | P25 | 48.4 | 189 | 6.7 | 6500 | 8 |
| O\|R4\|5 | O | R4 | 5 | P25 | TXO | 48.5 | 189 | 6.8 | 6500 | 9 |
| O\|R4\|6 | O | R4 | 6 | TXO | P26 | 36.8 | 230 | 6.9 | 6500 | 49 |
| O\|R4\|7 | O | R4 | 7 | P26 | P27 | 36.8 | 230 | 7.3 | 6500 | 49 |
| O\|R4\|8 | O | R4 | 8 | P27 | KROW | 37 | 230 | 7.7 | 7000 | 50 |
| R\|T1\|1 | R | T1 | 1 | KTAD | TBE | 35.4 | 90 | 7.4 | 9500 |   |
| R\|T1\|2 | R | T1 | 2 | TBE | P03 | 42.1 | 96 | 6.8 | 8500 |   |
| R\|T1\|3 | R | T1 | 3 | P03 | P02 | 42.2 | 96 | 6.1 | 7000 |   |
| R\|T1\|4 | R | T1 | 4 | P02 | LBL | 42.2 | 96 | 5.5 | 6000 |   |
| R\|T1\|5 | R | T1 | 5 | LBL | GAG | 67.3 | 128 | 4.7 | 5000 |   |
| R\|T1\|6 | R | T1 | 6 | GAG | P01 | 59.4 | 114 | 3.9 | 4000 |   |
| R\|T1\|7 | R | T1 | 7 | P01 | KPWA | 59.6 | 114 | 3 | 4000 |   |
| R\|T2\|1 | R | T2 | 1 | KTAD | P08 | 46.6 | 104 | 7.3 | 9500 |   |
| R\|T2\|2 | R | T2 | 2 | P08 | P07 | 46.8 | 104 | 6.6 | 8000 |   |

… (39 more rows in the original file)

**Sheet: Airplane**

| N417CT tables |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from N417CT\_operating\_data.xlsx. Straight line between levels. |   |   |   |   |   |   |   |   |
| Pressure altitude | Max Cruise TAS | Max Cruise lb/hr | Normal Cruise TAS | Normal Cruise lb/hr | Long Range TAS | Long Range lb/hr | 170 KIAS TAS | 170 KIAS lb/hr |
| 10000 | 240 | 684 | 222 | 548 | 186 | 424 | 198 | 470 |
| 12000 | 243 | 664 | 226 | 524 | 189 | 402 | 204 | 446 |
| 14000 | 247 | 640 | 229 | 499 | 192 | 382 | 211 | 424 |
| 16000 | 250 | 612 | 232 | 474 | 196 | 364 | 218 | 404 |
| 18000 | 251 | 582 | 234 | 450 | 200 | 348 | 225 | 388 |
| 20000 | 250 | 550 | 235 | 427 | 203 | 334 | 233 | 376 |
| 22000 | 248 | 516 | 234 | 404 | 205 | 322 | 241 | 366 |
| 24000 | 244 | 480 | 231 | 382 | 206 | 312 | - | - |
| 26000 | 238 | 444 | 226 | 360 | 206 | 304 | - | - |
| 28000 | 230 | 408 | 219 | 338 | 204 | 298 | - | - |
| Power setting | TAS change per deg C warmer than ISA, kt | Fuel flow change per deg C warmer |   |   |   |   |   |   |
| Max Cruise | -0.5 | -0.003 |   |   |   |   |   |   |
| Normal Cruise | -0.4 | -0.003 |   |   |   |   |   |   |
| Long Range | 0 | -0.003 |   |   |   |   |   |   |
| 170 KIAS | 0 | -0.003 |   |   |   |   |   |   |
| Climb to altitude | Minutes | Distance nm | Fuel lb |   |   |   |   |   |
| 0 | 0 | 0 | 0 |   |   |   |   |   |
| 2000 | 1 | 2.4 | 14 |   |   |   |   |   |
| 4000 | 2 | 5 | 27 |   |   |   |   |   |
| 6000 | 3.1 | 7.8 | 40 |   |   |   |   |   |
| 8000 | 4.3 | 10.9 | 53 |   |   |   |   |   |
| 10000 | 5.6 | 14.4 | 67 |   |   |   |   |   |
| 12000 | 7 | 18.4 | 81 |   |   |   |   |   |
| 14000 | 8.6 | 23 | 96 |   |   |   |   |   |
| 16000 | 10.4 | 28.3 | 112 |   |   |   |   |   |
| 18000 | 12.5 | 34.6 | 129 |   |   |   |   |   |
| 20000 | 15 | 42.2 | 148 |   |   |   |   |   |
| 22000 | 18 | 51.6 | 169 |   |   |   |   |   |
| 24000 | 21.6 | 63.1 | 193 |   |   |   |   |   |
| 26000 | 26 | 77.4 | 221 |   |   |   |   |   |
| 28000 | 31.6 | 95.7 | 255 |   |   |   |   |   |
| Descent from altitude | Minutes | Distance at 200 KIAS nm | Distance at 170 KIAS nm | Fuel lb |   |   |   |   |
| 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2000 | 1.3 | 4.5 | 3.8 | 7.3 |   |   |   |   |
| 4000 | 2.7 | 9.2 | 7.7 | 14.7 |   |   |   |   |
| 6000 | 4 | 13.9 | 11.7 | 22 |   |   |   |   |
| 8000 | 5.3 | 18.9 | 15.9 | 29.3 |   |   |   |   |
| 10000 | 6.7 | 24 | 20.1 | 36.7 |   |   |   |   |
| 12000 | 8 | 29.2 | 24.6 | 44 |   |   |   |   |
| 14000 | 9.3 | 34.7 | 29.1 | 51.3 |   |   |   |   |
| 16000 | 10.7 | 40.3 | 33.8 | 58.7 |   |   |   |   |
| 18000 | 12 | 46 | 38.7 | 66 |   |   |   |   |
| 20000 | 13.3 | 52 | 43.7 | 73.3 |   |   |   |   |
| 22000 | 14.7 | 58.2 | 48.9 | 80.7 |   |   |   |   |
| 24000 | 16 | 64.6 | 54.3 | 88 |   |   |   |   |
| 26000 | 17.3 | 71.3 | 59.9 | 95.3 |   |   |   |   |
| 28000 | 18.7 | 78.2 | 65.7 | 102.7 |   |   |   |   |
| Airport | Elevation ft |   |   |   |   |   |   |   |
| KPWA | 1300 |   |   |   |   |   |   |   |
| KTAD | 5762 |   |   |   |   |   |   |   |
| KROW | 3671 |   |   |   |   |   |   |   |

**Sheet: Weather**

| Weather grid |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every line of planning\_grid\_15Dec\_18Z.csv, unchanged. Column A is a lookup key. |   |   |   |   |   |   |   |   |   |
| Key | Hour | Point | Level ft | Wind from, true | Wind kt | Temp C | EDR | Icing | Altimeter inHg |
| Tue 15 18Z\|KPWA\|8000 | Tue 15 18Z | KPWA | 8000 | 225 | 33 | 1 | 0.11 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|9000 | Tue 15 18Z | KPWA | 9000 | 235 | 32 | -1 | 0.1 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|10000 | Tue 15 18Z | KPWA | 10000 | 240 | 34 | -3 | 0.1 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|11000 | Tue 15 18Z | KPWA | 11000 | 245 | 34 | -5 | 0.1 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|12000 | Tue 15 18Z | KPWA | 12000 | 250 | 35 | -7 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|13000 | Tue 15 18Z | KPWA | 13000 | 255 | 37 | -9 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|14000 | Tue 15 18Z | KPWA | 14000 | 255 | 39 | -11 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|15000 | Tue 15 18Z | KPWA | 15000 | 255 | 41 | -13 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|16000 | Tue 15 18Z | KPWA | 16000 | 255 | 44 | -15 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|17000 | Tue 15 18Z | KPWA | 17000 | 255 | 45 | -17 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|18000 | Tue 15 18Z | KPWA | 18000 | 255 | 48 | -19 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|19000 | Tue 15 18Z | KPWA | 19000 | 255 | 49 | -21 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|20000 | Tue 15 18Z | KPWA | 20000 | 255 | 53 | -23 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|21000 | Tue 15 18Z | KPWA | 21000 | 255 | 54 | -25 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|22000 | Tue 15 18Z | KPWA | 22000 | 255 | 57 | -28 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|23000 | Tue 15 18Z | KPWA | 23000 | 255 | 59 | -30 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|24000 | Tue 15 18Z | KPWA | 24000 | 255 | 61 | -32 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|25000 | Tue 15 18Z | KPWA | 25000 | 255 | 63 | -34 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|26000 | Tue 15 18Z | KPWA | 26000 | 255 | 65 | -36 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|27000 | Tue 15 18Z | KPWA | 27000 | 255 | 68 | -38 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|KPWA\|28000 | Tue 15 18Z | KPWA | 28000 | 255 | 69 | -40 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|8000 | Tue 15 18Z | GAG | 8000 | 235 | 28 | 2 | 0.11 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|9000 | Tue 15 18Z | GAG | 9000 | 240 | 30 | 0 | 0.11 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|10000 | Tue 15 18Z | GAG | 10000 | 245 | 31 | -2 | 0.1 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|11000 | Tue 15 18Z | GAG | 11000 | 250 | 32 | -4 | 0.1 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|12000 | Tue 15 18Z | GAG | 12000 | 255 | 33 | -6 | 0.09 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|13000 | Tue 15 18Z | GAG | 13000 | 255 | 34 | -8 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|14000 | Tue 15 18Z | GAG | 14000 | 255 | 36 | -10 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|15000 | Tue 15 18Z | GAG | 15000 | 255 | 39 | -12 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|16000 | Tue 15 18Z | GAG | 16000 | 255 | 41 | -14 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|17000 | Tue 15 18Z | GAG | 17000 | 255 | 43 | -16 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|18000 | Tue 15 18Z | GAG | 18000 | 255 | 45 | -18 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|19000 | Tue 15 18Z | GAG | 19000 | 255 | 48 | -20 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|20000 | Tue 15 18Z | GAG | 20000 | 255 | 50 | -22 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|21000 | Tue 15 18Z | GAG | 21000 | 255 | 52 | -24 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|22000 | Tue 15 18Z | GAG | 22000 | 255 | 54 | -27 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|23000 | Tue 15 18Z | GAG | 23000 | 255 | 57 | -29 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|24000 | Tue 15 18Z | GAG | 24000 | 255 | 58 | -31 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|25000 | Tue 15 18Z | GAG | 25000 | 255 | 60 | -33 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|26000 | Tue 15 18Z | GAG | 26000 | 255 | 63 | -35 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|27000 | Tue 15 18Z | GAG | 27000 | 255 | 65 | -37 | 0.08 | 0 | 30.03 |
| Tue 15 18Z\|GAG\|28000 | Tue 15 18Z | GAG | 28000 | 255 | 66 | -39 | 0.07 | 0 | 30.03 |
| Tue 15 18Z\|LBL\|8000 | Tue 15 18Z | LBL | 8000 | 250 | 25 | 3 | 0.12 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|9000 | Tue 15 18Z | LBL | 9000 | 250 | 28 | 1 | 0.12 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|10000 | Tue 15 18Z | LBL | 10000 | 255 | 29 | -1 | 0.12 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|11000 | Tue 15 18Z | LBL | 11000 | 255 | 30 | -3 | 0.1 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|12000 | Tue 15 18Z | LBL | 12000 | 255 | 32 | -5 | 0.09 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|13000 | Tue 15 18Z | LBL | 13000 | 260 | 35 | -7 | 0.07 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|14000 | Tue 15 18Z | LBL | 14000 | 260 | 37 | -9 | 0.08 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|15000 | Tue 15 18Z | LBL | 15000 | 260 | 39 | -11 | 0.07 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|16000 | Tue 15 18Z | LBL | 16000 | 260 | 40 | -13 | 0.08 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|17000 | Tue 15 18Z | LBL | 17000 | 260 | 42 | -15 | 0.08 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|18000 | Tue 15 18Z | LBL | 18000 | 260 | 45 | -18 | 0.07 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|19000 | Tue 15 18Z | LBL | 19000 | 260 | 48 | -20 | 0.07 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|20000 | Tue 15 18Z | LBL | 20000 | 260 | 49 | -22 | 0.08 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|21000 | Tue 15 18Z | LBL | 21000 | 260 | 52 | -24 | 0.07 | 0 | 30.01 |
| Tue 15 18Z\|LBL\|22000 | Tue 15 18Z | LBL | 22000 | 260 | 53 | -26 | 0.08 | 0 | 30.01 |

… (4,731 more rows in the original file)

## Trip\_2612-09\_profile.pdf

[Open the file](output/Trip_2612-09_profile.pdf) · PDF, 581 KB

```
--- page 1 of 5 ---
TRIP 2612-09   Thursday 17 December 2026
N417CT, King Air C90B
Watson / Stevens
For Judith Reynolds, to approve. All four legs work inside the house rules: every promise kept, no moderate or ice
planned in cruise, and every landing above 600 lb. The tight one is the patient leg, which reaches Roswell with 51 lb over
the floor.
First choice
Time
Lands
Fuel on
landing
Level
cruise
Cabin to set
Second choice, and what sends
them there
1
KPWA to KTAD
T1: Gage, Liberal, Tobe
16,000, Normal Cruise
1:55
0655 MST
1355Z
1,391 lb
Smooth,
95 min
6,100 ft
(lowest 3,427)
T1 at FL200, Normal. Ice or chop at
16,000. 5 min late.
2
KTAD to KROW
R3: Tobe, Tucumcari
FL190, Normal Cruise
1:34
0949 MST
1649Z
651 lb
Smooth,
70 min
5,500 ft
(lowest 5,410)
R4 by Dalhart, FL190, 170 KIAS.
Wave on the Tobe-Tucumcari line.
Lands 611 lb.
3
KROW to KTAD
R3: Tucumcari, Tobe
FL190 then FL200, Normal
Cruise
1:17
1347 MST
2047Z
1,279 lb
Smooth,
53 min
6,200 ft
(lowest 6,053)
R4 by Dalhart, FL210 then FL200.
Same reason. Then leg 4 at Long
Range.
4
KTAD to KPWA
T2: Guymon
FL210, Normal Cruise
1:17
1747 CST
2347Z
678 lb
Smooth,
48 min
6,800 ft
(lowest 6,687)
T2 at FL230. Ice at FL210. Light
chop, 41 min.
Why these
• Leg 1: 16,000 by Liberal sits above the ice and north of the shear at Guymon, with less headwind than higher up. It lands
5 minutes ahead of the promise at Normal Cruise.
• Leg 2: the smoothest route that meets both of Dr. Hughes's conditions. FL190 holds the cabin at 5,410 ft. Her limit is
5,762, which is reached at 19,545 ft. Going east first adds 44 nm over direct and keeps clear of the mountain wave.
• Leg 3: the same route back, at the first levels above the afternoon rough air. Leg 4: FL210 is the gap between the icing
cloud (tops near FL200) and the shear under the jet (from FL230).
What I turned down
• "Straight there and fast" for Dr. Papadakis (Guymon, 16,000, Max Cruise). It saves 10 minutes, with 15 of moderate
turbulence near Guymon, and leaves leg 2 about 70 lb under the floor. Max Cruise at 16,000 by Liberal is smooth but also
leaves leg 2 short.
• Guymon higher up. FL200 is 4 minutes late. FL180 is not usable with altimeters this low.
• Direct to Roswell, or direct Tucumcari (14 and 9 minutes shorter). The grid shows both as smooth. It does not model
mountain wave. On Tuesday seven turboprops reported moderate or light-to-moderate wave on those lines from FL190
to FL230, three of them C90-size King Airs. The Tobe-Tucumcari line was smooth. That also rules out direct on leg 3.
• Leg 2 at FL200: cabin 6,053 ft. Leg 4 at FL190 or lower: icing. FL250: moderate. FL270: cabin 10,288 ft.
What you and the crew should know
• Leg 2 has little room. About 6 kt more headwind than forecast on legs 1 and 2 uses up the 51 lb. At 170 KIAS it takes 13
kt, though our 170 KIAS fuel figures look a little generous beside Normal Cruise and I would not lean on them for the last
few pounds. There is no Jet A at Trinidad and no weight to carry more. The crew needs 1,340 lb on landing at Trinidad;
below 1,285 they stop and call you.
• The wave could reach our line. Tuesday's nearest rough report was 18 nm west of it. Ridge winds go from about 35 kt
to 40 to 55 on Thursday. The second choice is thin on fuel, so waiting at Trinidad is a real possibility.
• Trinidad is rough all day, worst about 2 PM. EDR reaches 0.33, and severe for our airplane starts at 0.36. At that
number the plan stops for legs 3 and 4. Please settle now what happens to the surgeons if they cannot get out.
• Read the EDR numbers Thursday, not the website colors. Ours are 0.13 light, 0.16 moderate, 0.36 severe. The
shading is for bigger airplanes and shows the moderate shear near Guymon as light.
• This is one model run, two days ahead. Cloud tops are rated fair. Winds build during leg 1: blending the 12Z and 15Z
hours costs 2 of its 5 spare minutes and 13 lb. No terminal forecast reached Thursday when this was pulled, and Trinidad
has none. About 9 kt more headwind loses the 0700 promise, so Judy may want to warn the surgeons that 0705 is
possible.
Approved (J. Reynolds): ______________________________      Date and time: ____________________
Weather: planning grid run Tue 15 Dec 18Z, pilot reports to 2145Z. Recheck Thursday morning before use.
Trip 2612-09, page 1 of 5

--- page 2 of 5 ---
LEG 1   KPWA to KTAD
Thursday 17 December 2026   N417CT
Wheels up 1200Z / 0600 CST
ROUTE
ALTITUDE
POWER
TIME
LANDS
FUEL ON LANDING
T1: Gage, Liberal, Tobe
16,000
Normal Cruise
1:55
1355Z / 0655 MST
1,391 lb
Thick line: plan. Dashed: second choice. Hatched: moderate for us (EDR 0.16 up). Plain tan: light (0.13). Blue: ice, dots moderate. Dotted: company
minimum. Brown: highest ground on the segment.
Fix
Next
course,
mag
Altitude
Ground
speed
nm to
go
Elapsed
Time, Z
Fuel left,
lb
No less
than, lb
Actual time
/ fuel
KPWA Wiley Post
291
1,300
348
0:00
1200
2,300
2,249
Top of climb
291
16,000
197
323
0:10
1210
2,197
2,146
GAG Gage
304
16,000
205
229
0:38
1238
1,974
1,923
LBL Liberal
270
16,000
185
162
0:58
1258
1,820
1,769
TBE Tobe
263
16,000
181
35
1:39
1339
1,500
1,450
START DOWN
263
16,000
19
1:45
1345
1,458
1,407
KTAD Trinidad
5,762
0
1:55
1355
1,391
1,340
Start down
19 nm from Trinidad, 17 nm past Tobe, at 1,500 ft/min.
Slow down
170 KIAS or less from top of descent to the field. It is moderate all the way down.
Cabin
Set 6,100 ft, 500 ft/min. That is about what the Trinidad field will read (altimeter 29.57), so nothing to change
on the way down.
Ride
Climb: smooth, but in ice from about 9,500 to 14,500 ft, moderate in the lower half, 4 minutes. Cruise:
smooth. By 15Z the grid has light chop near Tobe, so you may feel some there. Last 10 minutes: moderate.
Liberal check
Plan is 1258Z. After 1300Z, 0700 MST is at risk: Max Cruise from Liberal saves 4 minutes and costs 65 lb.
Then fly leg 2 at 170 KIAS. Do not use Max any earlier: leg 2 needs the fuel.
Trinidad
Landing is before sunrise (0704 MST). The tower 1.8 nm north of the field (5,980 ft MSL) is unlit. Wind 230
at 18, gusts 27. No Jet A.
SECOND CHOICE
Go if the new run shows EDR 0.13 or more, or any ice, at 16,000
on this route, or somebody ahead reports it.
Same route, FL200, Normal Cruise. Cabin 6,100. Smooth, but
more headwind. Lands 0705 MST, 5 minutes late. Leg 2 still
works. Do not buy the 5 minutes with Max Cruise: you would land
at Trinidad with 1,258 lb and could not reach Roswell above the
floor.
Fix
Next
mag
Altitude
Elapsed
Fuel
left
KPWA
291
0:00
2,300
Top of climb
291
FL200
0:14
2,161
GAG
304
0:42
1,967
LBL
270
1:03
1,819
TBE
263
1:50
1,493
Down at 27 nm
263
1:53
1,469
KTAD
2:05
1,387
Weather: planning grid run Tue 15 Dec 18Z, pilot reports to 2145Z. Recheck Thursday morning before use.
Trip 2612-09, page 2 of 5

--- page 3 of 5 ---
LEG 2   KTAD to KROW
Thursday 17 December 2026   N417CT
Wheels up 1515Z / 0815 MST
ROUTE
ALTITUDE
POWER
TIME
LANDS
FUEL ON LANDING
R3: Tobe, Tucumcari
FL190
Normal Cruise
1:34
1649Z / 0949 MST
651 lb
Thick line: plan. Hatched: moderate for us (EDR 0.16 up). Plain tan: light (0.13). Mountain wave is not in the picture; see page 1. Dotted: company
minimum. Brown: highest ground on the segment.
Fix
Next
course,
mag
Altitude
Ground
speed
nm to
go
Elapsed
Time, Z
Fuel left,
lb
No less
than, lb
Actual time
/ fuel
KTAD Trinidad
082
5,762
282
0:00
1515
1,341
1,290
TBE Tobe
173
climbing
246
0:10
1525
1,248
1,197
Top of climb
173
FL190
202
243
0:11
1526
1,241
1,190
TCC Tucumcari
195
FL190
173
122
0:47
1602
978
927
START DOWN
195
FL190
28
1:21
1636
738
687
KROW Roswell
3,671
0
1:34
1649
651
600
Before takeoff
Fuel on landing at Trinidad decides it. 1,340 lb or more: as planned. 1,285 to 1,340: fly 170 KIAS (1 minute
longer, 56 lb less). Below 1,285: stay put and call Judith.
Cabin
Limit 5,762 ft. Set 5,500 before takeoff, 300 ft/min. The field will read about 6,130 (29.52), so the cabin
should only ever go down. FL190 needs 4.85 psi. If it will not hold that, go down to 16,000. Set 3,900 at top
of descent.
Start down
28 nm from Roswell, 1,500 ft/min.
Slow down
170 KIAS from top of descent, and at once if cruise is anything but smooth.
Ride
First 9 minutes moderate, to about 17,000 ft. Then smooth for 70 minutes. Moderate again below 13,500,
the last 10 minutes. Tell Jacqueline both times so medication and straps are ready before you roll.
Altitude
File FL190 all the way. South of Tucumcari it is a wrong-way level, so ask early. If refused: 16,000 from
Tucumcari, still smooth, 15 lb more. Not FL200 (cabin 6,053) and not FL180 (altimeters are too low to use
it).
SECOND CHOICE
Go if anyone reports wave or moderate between Tobe and
Tucumcari near FL190, or EDR there reaches 0.13. Only with
1,380 lb or more at Trinidad. With less, wait on the ground and
call Judith.
R4 by Dalhart and Texico, FL190, 170 KIAS. Cabin 5,500. Smooth.
Lands 1706Z with 611 lb, 11 over the floor. Normal Cruise lands
with 542. Wrong-way level from Dalhart on.
Fix
Next
mag
Altitude
Elapsed
Fuel
left
KTAD
082
0:00
1,341
TBE
137
0:10
1,248
Top of climb
137
FL190
0:11
1,241
DHT
182
0:31
1,112
TXO
223
1:03
912
Down at 25 nm
222
1:38
697
KROW
1:51
611
Weather: planning grid run Tue 15 Dec 18Z, pilot reports to 2145Z. Recheck Thursday morning before use.
Trip 2612-09, page 3 of 5

--- page 4 of 5 ---
LEG 3   KROW to KTAD
Thursday 17 December 2026   N417CT
Wheels up 1930Z / 1230 MST
ROUTE
ALTITUDE
POWER
TIME
LANDS
FUEL ON LANDING
R3: Tucumcari, Tobe
FL190, then
FL200
Normal Cruise
1:17
2047Z / 1347 MST
1,279 lb
Thick line: plan. Hatched: moderate for us (EDR 0.16 up). Plain tan: light (0.13). Mountain wave is not in the picture; see page 1. Dotted: company
minimum. Brown: highest ground on the segment.
Fix
Next
course,
mag
Altitude
Ground
speed
nm to
go
Elapsed
Time, Z
Fuel left,
lb
No less
than, lb
Actual time
/ fuel
KROW Roswell
014
3,671
282
0:00
1930
1,850
1,772
Top of climb
014
FL190
276
241
0:12
1942
1,736
1,659
TCC Tucumcari
353
to FL200
240
160
0:30
2000
1,610
1,532
TBE Tobe
262
FL200
156
35
1:01
2031
1,391
1,314
START DOWN
262
FL200
24
1:05
2035
1,361
1,283
KTAD Trinidad
5,762
0
1:17
2047
1,279
1,201
Go or stay
Trinidad is the roughest it gets all day: EDR 0.33, and severe for us starts at 0.36. If the new run shows
0.36, or anyone reports severe, stay in Roswell and call Judith.
Start down
24 nm from Trinidad, 11 nm past Tobe, 1,500 ft/min.
Slow down
170 KIAS or less before you leave FL200, and all the way to the field.
Cabin
Set 6,200 ft, 500 ft/min. That is about what the Trinidad field will read (29.41), so nothing to change on the
way down.
Ride
First 10 minutes moderate, to about 17,500 ft. Cruise smooth, about 1,500 ft above the rough air. Last 11
minutes moderate, strong near the field.
If it is bumpy
Same route, higher: FL210, then FL220 from Tucumcari. Costs 1 minute. Cabin 7,400.
Trinidad
230 at 24, gusts 34. No Jet A.
SECOND CHOICE
Go if wave or moderate is reported between Tucumcari and Tobe
near FL200, or you felt it on leg 2. The wind over the mountains is
strongest this afternoon.
R4 by Texico and Dalhart, FL210, then FL200 from Dalhart,
Normal Cruise. Cabin 6,800, then 6,200 at top of descent. Smooth.
Ready to load at 1402 MST. Then fly leg 4 at Long Range, which
lands with 627 lb. At Normal Cruise it would be 587.
Fix
Next
mag
Altitude
Elapsed
Fuel
left
KROW
042
0:00
1,850
Top of climb
042
FL210
0:15
1,716
TXO
002
0:25
1,648
DHT
317
FL200
0:48
1,491
TBE
262
1:15
1,300
Down at 24 nm
262
1:19
1,270
KTAD
1:32
1,188
Weather: planning grid run Tue 15 Dec 18Z, pilot reports to 2145Z. Recheck Thursday morning before use.
Trip 2612-09, page 4 of 5

--- page 5 of 5 ---
LEG 4   KTAD to KPWA
Thursday 17 December 2026   N417CT
Wheels up 2230Z / 1530 MST
ROUTE
ALTITUDE
POWER
TIME
LANDS
FUEL ON LANDING
T2: Guymon
FL210
Normal Cruise
1:17
2347Z / 1747 CST
678 lb
Thick line: plan. Dashed: second choice. Hatched: moderate for us (EDR 0.16 up). Plain tan: light (0.13). Blue: ice, dots moderate. Dotted: company
minimum. Brown: highest ground on the segment.
Fix
Next
course,
mag
Altitude
Ground
speed
nm to
go
Elapsed
Time, Z
Fuel left,
lb
No less
than, lb
Actual time
/ fuel
KTAD Trinidad
097
5,762
340
0:00
2230
1,229
1,151
Top of climb
097
FL210
303
291
0:14
2244
1,109
1,031
GUY Guymon
105
FL210
298
200
0:32
2302
985
907
START DOWN
106
FL210
53
1:01
2331
780
703
KPWA Wiley Post
1,300
0
1:17
2347
678
600
Go or stay
Trinidad is still EDR 0.32. If it shows 0.36, or severe is reported, stay and call Judith.
Start down
53 nm from Wiley Post, 1,500 ft/min.
Slow down
170 KIAS from top of descent. Not below 140 in the ice.
Cabin
Set 6,800 ft. At top of descent set 1,600, 500 ft/min.
Ride
First 8 minutes moderate, to about 16,000 ft. Cruise smooth, in the gap between the cloud and the jet.
Coming down: ice from about 19,500 to 8,000 ft, moderate in the middle, 12 minutes. Moderate bumps
below 13,500, the last 11 minutes.
Fuel
If leg 3 went by Dalhart, fly this at Long Range: 1:23, 40 lb less.
Wiley Post
Dark, light rain, broken 3,500, overcast 6,000. Wind 230 at 15, gusts 24, about 19 kt across the north-south
runways in gusts. 13/31 is closed. Front due about 0000Z.
SECOND CHOICE
Go if tops or ice are reported at FL210. If EDR at FL230 reads 0.16
or more, ask for FL220 (wrong-way, smoother). Never go under:
FL190 is in ice from Guymon east.
Same route, FL230, Normal Cruise. Cabin 8,000. Light chop for 41
minutes. If neither level is clean, wait: you have 43 minutes before
1830 CST is at risk.
Fix
Next
mag
Altitude
Elapsed
Fuel
left
KTAD
097
0:00
1,229
Top of climb
097
FL230
0:17
1,086
GUY
105
0:31
991
Down at 59 nm
106
0:59
813
KPWA
1:16
703
Weather: planning grid run Tue 15 Dec 18Z, pilot reports to 2145Z. Recheck Thursday morning before use.
Trip 2612-09, page 5 of 5
```
