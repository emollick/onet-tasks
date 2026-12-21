# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Palletizing\_cell\_calculations.xlsx

[Open the file](output/Palletizing_cell_calculations.xlsx) · Excel workbook, 454 KB

**Sheet: Summary**

| Palletizing cell, Pack Lines 1-3: results against the conditions |   |   |   |   |
|---|---|---|---|---|
| All figures link to the sheets that follow. Blue = input taken from the folder or an assumption; black = formula. |   |   |   |   |
| Condition | Result | Limit | Met? | Basis |
| 1. Robot busy, worst of 27 mixes at target rates | 0.8297 | 0.85 | OK | Capacity. Needs SS-1608 at 14 x 7 = 98 per pallet |
| 2. Pallet stations per line | 2 | 2 | OK | Layout; a pallet takes 9 min or more to fill, change is done inside that |
| 3. Aisles clear: smallest gap, post to aisle line (in.) | 0.3878 | 0 | OK | Layout |
| 4. Installed cost with 10 % contingency (USD) | 434940 | 440000 | OK | Cost |
| Other checks |   |   |   |   |
| Gripper safety factor, lowest pick | 2.0629 | 2 | OK | Gripping, at 7,480 ft |
| Wrist load, heaviest pick (kg) | 123.225 | 130 | OK | Gripping |
| Reach margin, worst pick (mm) | 49.0636 | 0 | OK | Reach |
| Curtain to nearest hazard (in.) | 37.376 | 35.9055 | OK | Safety |
| Arm plus clearance under gas main (in.) | 142.913 | 146 | OK | Site |
| Pallets, posts, rear swing and PP-2 clearances | OK | OK | OK | Layout |
| All nine loads meet SH-014 | OK | OK | OK | Pallets |
| Output to the dock |   |   |   |   |
| June 2026 (cases/h) | 540.355 |   |   | Flow, from the pallet tags |
| Cell with second wrapper (cases/h) | 926.82 |   |   | Flow; June item mix, 85 % running time |
| Gain | 0.7152 |   |   |   |
| Cell with the existing wrapper only (cases/h) | 790.994 |   |   | Flow |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue cells may be changed; every other sheet recalculates. |   |   |   |   |   |   |   |
| Site and general |   |   |   |   |   |   |   |
| Altitude (ft) | 7480 | PB-101 section A-A, F.F. elevation |   |   |   |   |   |
| Sea-level rating pressure (mbar) | 1013.25 | HV-210 E, note 1 (1,013 mbar) |   |   |   |   |   |
| Gravity (m/s2) | 9.81 | HV-210 E |   |   |   |   |   |
| Friction, carton on foam | 0.5 | HV-210 E, sizing a pick |   |   |   |   |   |
| Gripper safety factor, minimum | 2 | HV-210 E, not less than 2.0 |   |   |   |   |   |
| Face coverage at which force is rated | 0.6 | HV-210 E, note 1 |   |   |   |   |   |
| Single-robot utilization limit | 0.85 | Kowalski message 06/29/2026 |   |   |   |   |   |
| Line running time | 0.85 | Walkdown notes: allow 85 % |   |   |   |   |   |
| Shift working time (h/day) | 9.5 | 06:30-16:30 less half-hour lunch |   |   |   |   |   |
| Tier sheets per load | 2 | SH-014 |   |   |   |   |   |
| Tier sheet thickness (in.) | 0.12 | Assumption: B-flute corrugated, about 3 mm (minimum 1.5 mm) |   |   |   |   |   |
| Tier sheet weight, each (lb) | 1.5 | Assumption; specify as a maximum |   |   |   |   |   |
| Stretch film weight per load (lb) | 1 | Assumption |   |   |   |   |   |
| Pallet length / entry depth (in.) | 48 | SH-014 |   |   |   |   |   |
| Pallet width / entry face (in.) | 40 | SH-014 |   |   |   |   |   |
| Pallet deck height (in.) | 5.5 | SH-014 |   |   |   |   |   |
| Pallet tare (lb) | 48 | SH-014 |   |   |   |   |   |
| Load height limit (in.) | 60 | SH-014 |   |   |   |   |   |
| Gross weight limit (lb) | 2250 | SH-014 |   |   |   |   |   |
| Deck coverage, minimum | 0.85 | SH-014 |   |   |   |   |   |
| Infeed top of roller (in.) | 30 | PB-101 |   |   |   |   |   |
| Approach lift above set-down (mm) | 100 | Assumption, for the reach check |   |   |   |   |   |
| lb to kg | 0.4536 |   |   |   |   |   |   |
| Installed cost limit (USD) | 440000 | Memorandum, condition 4 |   |   |   |   |   |
| Contingency | 0.1 | Memorandum, condition 4 |   |   |   |   |   |
| Active products (product master Rev F) |   |   |   |   |   |   |   |
| Item | Pack line | Case L (in.) | Case W (in.) | Case H (in.) | Case wt (lb) | Target rate (cases/min) | June cases / pallet |
| SS-1612 | 1 | 16 | 12 | 6 | 27 | 8.5 | 80 |
| SS-1210 | 1 | 12 | 10 | 7 | 18.5 | 10.5 | 112 |
| SS-1608 | 1 | 16 | 8 | 6.5 | 22 | 9.5 | 90 |
| GB-1610 | 2 | 16 | 10 | 8 | 30.5 | 6 | 72 |
| GB-1812 | 2 | 18 | 12 | 7 | 36.5 | 5 | 56 |
| GB-1411 | 2 | 14 | 11 | 8 | 27.5 | 6.5 | 66 |
| HP-2012 | 3 | 20 | 12 | 9 | 36 | 3.5 | 48 |
| HP-2416 | 3 | 24 | 16 | 8 | 45 | 2.5 | 30 |
| HP-2014 | 3 | 20 | 14 | 10 | 40 | 3 | 30 |
| Robots (NR-4417-EN issue 9) |   |   |   |   |   |   |   |
|   | NP-80 | NP-130 | NP-220 |   |   |   |   |
| Rated wrist load (kg) | 80 | 130 | 220 |   |   |   |   |
| Permissible wrist inertia (kg.m2) | 28 | 62 | 110 |   |   |   |   |
| Highest point of arm (mm) | 2890 | 3480 | 3920 |   |   |   |   |
| Rear swing radius (mm) | 690 | 870 | 980 |   |   |   |   |
| Connection (kVA) | 14 | 21 | 33 |   |   |   |   |
| Min. concrete thickness (mm) | 200 | 250 | 300 |   |   |   |   |
| Min. concrete strength (MPa) | 25 | 28 | 28 |   |   |   |   |
| Overturning moment (kN.m) | 24 | 46 | 71 |   |   |   |   |
| Dynamic vertical force (kN) | 16 | 27 | 39 |   |   |   |   |
| Mass (kg) | 890 | 1270 | 1840 |   |   |   |   |
| Stopping time at 100 % load (s) | 0.37 | 0.43 | 0.56 |   |   |   |   |
| Cycle P1 (s) | 7.2 | 7.7 | 8.3 |   |   |   |   |
| Cycle P2 (s) | 7.5 | 8.1 | 8.8 |   |   |   |   |
| Cycle P3 (s) | 8.1 | 8.7 | 9.4 |   |   |   |   |
| Cycle P4 (s) | 8.8 | 9.5 | 10.3 |   |   |   |   |
| Cycle P5 (s) | 10.2 | 11 | 11.9 |   |   |   |   |
| Controller reaction (s) | 0.02 |   |   |   |   |   |   |
| Clearance above arm (mm) | 150 |   |   |   |   |   |   |
| Motion profiles: peak horizontal acceleration of load |   |   |   |   |   |   |   |

… (28 more rows in the original file)

**Sheet: Patterns**

| Pallet patterns: how each layer is divided into picks |   |
|---|---|
| Heavy outline = one pick (one closed row). Number = pick order; cs = cases in the pick; P = motion profile. Coordinates of every pick are on sheet Gripping. |   |
| SS-1612:  10 cases per layer x 8 layers = 80 cases;  3 picks per layer | SS-1210:  16 cases per layer x 7 layers = 112 cases;  4 picks per layer |
| SS-1608:  14 cases per layer x 7 layers = 98 cases;  4 picks per layer | GB-1610:  12 cases per layer x 6 layers = 72 cases;  3 picks per layer |
| GB-1812:  8 cases per layer x 7 layers = 56 cases;  2 picks per layer | GB-1411:  11 cases per layer x 6 layers = 66 cases;  3 picks per layer |
| HP-2012:  8 cases per layer x 6 layers = 48 cases;  2 picks per layer | HP-2416:  5 cases per layer x 6 layers = 30 cases;  2 picks per layer |
| HP-2014:  6 cases per layer x 5 layers = 30 cases;  2 picks per layer |   |

**Sheet: Pallets**

| Pallet loads and robot time per case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Robot time per pallet = all picks + one P1 cycle per tier sheet. Utilization = robot time per case x target line rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Cases / layer | Layers | Cases / pallet | Load height (in.) | Gross weight (lb) | Deck covered | Picks / layer | Robot time / pallet (s) | Robot time / case (s) | Target rate (cases/min) | Robot utilization at target | Loads / h at target | June cases / pallet | Minutes to fill a pallet | SH-014 |
| SS-1612 | 10 | 8 | 80 | 53.74 | 2212 | 1 | 3 | 208.2 | 2.6025 | 8.5 | 0.3687 | 6.375 | 80 | 9.4118 | OK |
| SS-1210 | 16 | 7 | 112 | 54.74 | 2124 | 1 | 4 | 231 | 2.0625 | 10.5 | 0.3609 | 5.625 | 112 | 10.6667 | OK |
| SS-1608 | 14 | 7 | 98 | 51.24 | 2208 | 0.9333 | 4 | 231 | 2.3571 | 9.5 | 0.3732 | 5.8163 | 90 | 10.3158 | OK |
| GB-1610 | 12 | 6 | 72 | 53.74 | 2248 | 1 | 3 | 186.4 | 2.5889 | 6 | 0.2589 | 5 | 72 | 12 | OK |
| GB-1812 | 8 | 7 | 56 | 54.74 | 2096 | 0.9 | 2 | 169.4 | 3.025 | 5 | 0.2521 | 5.3571 | 56 | 11.2 | OK |
| GB-1411 | 11 | 6 | 66 | 53.74 | 1867 | 0.8823 | 3 | 166 | 2.5152 | 6.5 | 0.2725 | 5.9091 | 66 | 10.1538 | OK |
| HP-2012 | 8 | 6 | 48 | 59.74 | 1780 | 1 | 2 | 147.4 | 3.0708 | 3.5 | 0.1791 | 4.375 | 48 | 13.7143 | OK |
| HP-2416 | 5 | 6 | 30 | 53.74 | 1402 | 1 | 2 | 127.6 | 4.2533 | 2.5 | 0.1772 | 5 | 30 | 12 | OK |
| HP-2014 | 6 | 5 | 30 | 55.74 | 1252 | 0.875 | 2 | 110.4 | 3.68 | 3 | 0.184 | 6 | 30 | 10 | OK |
| SS-1608 changes from 15 x 6 = 90 (June) to 14 x 7 = 98. All other items keep the June count. SH-014 allows Ti-Hi changes on 30 days written notice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GB-1610 has only about 2 lb left to the 2,250 lb limit with sheets and film. Weigh ten loads before start-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other SS-1608 layers (fewest robot seconds found by exhaustive search of all legal rows) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cases / layer | Layers | Cases / pallet | Picks / layer | Robot s / case | Utilization | Worst mix |   |   |   |   |   |   |   |   |   |
| 13 | 7 | 91 | 4 | 2.5385 | 0.4019 | 0.8584 |   |   |   |   |   |   |   |   |   |
| 14 | 7 | 98 | 4 | 2.3571 | 0.3732 | 0.8297 |   |   |   |   |   |   |   |   |   |
| 15 | 6 | 90 | 5 | 2.7378 | 0.4335 | 0.89 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gripping**

| Gripping: every pick of every pattern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F = S x m x (g + a/mu). Profile = fastest whose required force is within the force available at Questa. u = in. from truck side along the 48 in. length; v = in. across the 40 in. width. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VG-1200 force available at Questa (N) |   |   |   |   |   | 1886.6 | VG-1200X (N) |   | 2500.32 |   |   |   |   |   |   |
| Item | Layer | Pick | Cases | Row along | u start | v start | Row length (in.) | Row depth (in.) | Row mass (kg) | Face covered | Force available (N) | F req. P1 | F req. P2 | F req. P3 | F req. P4 |
| SS-1612 | A | 1 | 4 | u | 0 | 0 | 48 | 16 | 48.988 | 1 | 1886.6 | 2136.86 | 1940.9 | 1744.95 | 1549 |
| SS-1612 | A | 2 | 3 | u | 0 | 16 | 48 | 12 | 36.741 | 0.762 | 1886.6 | 1602.64 | 1455.68 | 1308.71 | 1161.75 |
| SS-1612 | A | 3 | 3 | u | 0 | 28 | 48 | 12 | 36.741 | 0.762 | 1886.6 | 1602.64 | 1455.68 | 1308.71 | 1161.75 |
| SS-1612 | B | 1 | 4 | u | 0 | 24 | 48 | 16 | 48.988 | 1 | 1886.6 | 2136.86 | 1940.9 | 1744.95 | 1549 |
| SS-1612 | B | 2 | 3 | u | 0 | 12 | 48 | 12 | 36.741 | 0.762 | 1886.6 | 1602.64 | 1455.68 | 1308.71 | 1161.75 |
| SS-1612 | B | 3 | 3 | u | 0 | 0 | 48 | 12 | 36.741 | 0.762 | 1886.6 | 1602.64 | 1455.68 | 1308.71 | 1161.75 |
| SS-1210 | A | 1 | 4 | u | 0 | 0 | 48 | 10 | 33.5658 | 0.635 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | A | 2 | 4 | u | 0 | 10 | 48 | 10 | 33.5658 | 0.635 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | A | 3 | 4 | u | 0 | 20 | 48 | 10 | 33.5658 | 0.635 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | A | 4 | 4 | u | 0 | 30 | 48 | 10 | 33.5658 | 0.635 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | B | 1 | 4 | v | 0 | 0 | 40 | 12 | 33.5658 | 0.6452 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | B | 2 | 4 | v | 12 | 0 | 40 | 12 | 33.5658 | 0.6452 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | B | 3 | 4 | v | 24 | 0 | 40 | 12 | 33.5658 | 0.6452 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1210 | B | 4 | 4 | v | 36 | 0 | 40 | 12 | 33.5658 | 0.6452 | 1886.6 | 1464.14 | 1329.88 | 1195.62 | 1061.35 |
| SS-1608 | A | 1 | 4 | u | 0 | 0 | 32 | 16 | 39.9161 | 0.6773 | 1886.6 | 1741.14 | 1581.48 | 1421.81 | 1262.15 |
| SS-1608 | A | 2 | 3 | v | 32 | 0 | 24 | 16 | 29.9371 | 0.508 | 1597.32 | 1305.86 | 1186.11 | 1066.36 | 946.611 |
| SS-1608 | A | 3 | 4 | u | 16 | 24 | 32 | 16 | 39.9161 | 0.6773 | 1886.6 | 1741.14 | 1581.48 | 1421.81 | 1262.15 |
| SS-1608 | A | 4 | 3 | v | 0 | 16 | 24 | 16 | 29.9371 | 0.508 | 1597.32 | 1305.86 | 1186.11 | 1066.36 | 946.611 |
| SS-1608 | B | 1 | 4 | u | 0 | 24 | 32 | 16 | 39.9161 | 0.6773 | 1886.6 | 1741.14 | 1581.48 | 1421.81 | 1262.15 |
| SS-1608 | B | 2 | 3 | v | 32 | 16 | 24 | 16 | 29.9371 | 0.508 | 1597.32 | 1305.86 | 1186.11 | 1066.36 | 946.611 |
| SS-1608 | B | 3 | 4 | u | 16 | 0 | 32 | 16 | 39.9161 | 0.6773 | 1886.6 | 1741.14 | 1581.48 | 1421.81 | 1262.15 |
| SS-1608 | B | 4 | 3 | v | 0 | 0 | 24 | 16 | 29.9371 | 0.508 | 1597.32 | 1305.86 | 1186.11 | 1066.36 | 946.611 |
| GB-1610 | A | 1 | 4 | v | 0 | 0 | 40 | 16 | 55.3383 | 0.8467 | 1886.6 | 2413.86 | 2192.5 | 1971.15 | 1749.8 |
| GB-1610 | A | 2 | 4 | v | 16 | 0 | 40 | 16 | 55.3383 | 0.8467 | 1886.6 | 2413.86 | 2192.5 | 1971.15 | 1749.8 |
| GB-1610 | A | 3 | 4 | v | 32 | 0 | 40 | 16 | 55.3383 | 0.8467 | 1886.6 | 2413.86 | 2192.5 | 1971.15 | 1749.8 |
| GB-1610 | B | 1 | 4 | v | 0 | 0 | 40 | 16 | 55.3383 | 0.8467 | 1886.6 | 2413.86 | 2192.5 | 1971.15 | 1749.8 |
| GB-1610 | B | 2 | 4 | v | 16 | 0 | 40 | 16 | 55.3383 | 0.8467 | 1886.6 | 2413.86 | 2192.5 | 1971.15 | 1749.8 |
| GB-1610 | B | 3 | 4 | v | 32 | 0 | 40 | 16 | 55.3383 | 0.8467 | 1886.6 | 2413.86 | 2192.5 | 1971.15 | 1749.8 |
| GB-1812 | A | 1 | 4 | u | 0 | 2 | 48 | 18 | 66.2245 | 1 | 1886.6 | 2888.71 | 2623.81 | 2358.92 | 2094.02 |
| GB-1812 | A | 2 | 4 | u | 0 | 20 | 48 | 18 | 66.2245 | 1 | 1886.6 | 2888.71 | 2623.81 | 2358.92 | 2094.02 |
| GB-1812 | B | 1 | 4 | u | 0 | 20 | 48 | 18 | 66.2245 | 1 | 1886.6 | 2888.71 | 2623.81 | 2358.92 | 2094.02 |
| GB-1812 | B | 2 | 4 | u | 0 | 2 | 48 | 18 | 66.2245 | 1 | 1886.6 | 2888.71 | 2623.81 | 2358.92 | 2094.02 |
| GB-1411 | A | 1 | 4 | u | 2 | 0.5 | 44 | 14 | 49.8952 | 0.828 | 1886.6 | 2176.43 | 1976.85 | 1777.27 | 1577.68 |
| GB-1411 | A | 2 | 4 | u | 2 | 14.5 | 44 | 14 | 49.8952 | 0.828 | 1886.6 | 2176.43 | 1976.85 | 1777.27 | 1577.68 |
| GB-1411 | A | 3 | 3 | u | 3 | 28.5 | 42 | 11 | 37.4214 | 0.621 | 1886.6 | 1632.32 | 1482.63 | 1332.95 | 1183.26 |
| GB-1411 | B | 1 | 4 | u | 2 | 25.5 | 44 | 14 | 49.8952 | 0.828 | 1886.6 | 2176.43 | 1976.85 | 1777.27 | 1577.68 |
| GB-1411 | B | 2 | 4 | u | 2 | 11.5 | 44 | 14 | 49.8952 | 0.828 | 1886.6 | 2176.43 | 1976.85 | 1777.27 | 1577.68 |
| GB-1411 | B | 3 | 3 | u | 3 | 0.5 | 42 | 11 | 37.4214 | 0.621 | 1886.6 | 1632.32 | 1482.63 | 1332.95 | 1183.26 |
| HP-2012 | A | 1 | 4 | u | 0 | 0 | 48 | 20 | 65.3173 | 1 | 1886.6 | 2849.14 | 2587.87 | 2326.6 | 2065.33 |
| HP-2012 | A | 2 | 4 | u | 0 | 20 | 48 | 20 | 65.3173 | 1 | 1886.6 | 2849.14 | 2587.87 | 2326.6 | 2065.33 |
| HP-2012 | B | 1 | 4 | u | 0 | 20 | 48 | 20 | 65.3173 | 1 | 1886.6 | 2849.14 | 2587.87 | 2326.6 | 2065.33 |
| HP-2012 | B | 2 | 4 | u | 0 | 0 | 48 | 20 | 65.3173 | 1 | 1886.6 | 2849.14 | 2587.87 | 2326.6 | 2065.33 |
| HP-2416 | A | 1 | 3 | u | 0 | 0 | 48 | 24 | 61.235 | 1 | 1886.6 | 2671.07 | 2426.13 | 2181.19 | 1936.25 |
| HP-2416 | A | 2 | 2 | u | 0 | 24 | 48 | 16 | 40.8233 | 1 | 1886.6 | 1780.71 | 1617.42 | 1454.13 | 1290.83 |
| HP-2416 | B | 1 | 3 | u | 0 | 16 | 48 | 24 | 61.235 | 1 | 1886.6 | 2671.07 | 2426.13 | 2181.19 | 1936.25 |
| HP-2416 | B | 2 | 2 | u | 0 | 0 | 48 | 16 | 40.8233 | 1 | 1886.6 | 1780.71 | 1617.42 | 1454.13 | 1290.83 |
| HP-2014 | A | 1 | 3 | u | 3 | 0 | 42 | 20 | 54.4311 | 0.889 | 1886.6 | 2374.28 | 2156.56 | 1938.84 | 1721.11 |
| HP-2014 | A | 2 | 3 | u | 3 | 20 | 42 | 20 | 54.4311 | 0.889 | 1886.6 | 2374.28 | 2156.56 | 1938.84 | 1721.11 |
| HP-2014 | B | 1 | 3 | u | 3 | 20 | 42 | 20 | 54.4311 | 0.889 | 1886.6 | 2374.28 | 2156.56 | 1938.84 | 1721.11 |
| HP-2014 | B | 2 | 3 | u | 3 | 0 | 42 | 20 | 54.4311 | 0.889 | 1886.6 | 2374.28 | 2156.56 | 1938.84 | 1721.11 |
| Lowest actual safety factor |   |   |   |   |   |   | 2.0629 |   |   |   |   |   |   |   |   |
| Heaviest wrist load (kg) |   |   |   |   |   |   | 123.225 |   |   |   |   |   |   |   |   |
| Highest wrist inertia (kg.m2) |   |   |   |   |   |   | 17.0956 |   |   |   |   |   |   |   |   |
| Largest gripper overhang on truck side (in.) |   |   |   |   |   |   | 1.874 |   |   |   |   |   |   |   |   |
| Largest gripper overhang at pallet sides (in.) |   |   |   |   |   |   | 3.622 |   |   |   |   |   |   |   |   |
| SS-1608: the rows of three cover 51 % of the face. The data sheet rates the force from 60 % up, so the force is reduced in proportion (conservative reading, to be proved by a pull test). No SS-1608 layer of 85 % coverage exists in which every row covers 60 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Capacity**

| Capacity: one NP-130 against all 27 item mixes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each item runs on its own pack line (product master). Utilization is the share of time the robot is busy with all three lines at target rate. |   |   |   |   |   |   |
| Line 1 | Line 2 | Line 3 | Robot busy, all lines at target | Within 85 %? | Cases / h at target | Cases / h at 85 % running |
| SS-1612 | GB-1610 | HP-2012 | 0.8067 | OK | 1080 | 918 |
| SS-1612 | GB-1610 | HP-2416 | 0.8048 | OK | 1020 | 867 |
| SS-1612 | GB-1610 | HP-2014 | 0.8116 | OK | 1050 | 892.5 |
| SS-1612 | GB-1812 | HP-2012 | 0.7999 | OK | 1020 | 867 |
| SS-1612 | GB-1812 | HP-2416 | 0.798 | OK | 960 | 816 |
| SS-1612 | GB-1812 | HP-2014 | 0.8048 | OK | 990 | 841.5 |
| SS-1612 | GB-1411 | HP-2012 | 0.8203 | OK | 1110 | 943.5 |
| SS-1612 | GB-1411 | HP-2416 | 0.8184 | OK | 1050 | 892.5 |
| SS-1612 | GB-1411 | HP-2014 | 0.8252 | OK | 1080 | 918 |
| SS-1210 | GB-1610 | HP-2012 | 0.799 | OK | 1200 | 1020 |
| SS-1210 | GB-1610 | HP-2416 | 0.797 | OK | 1140 | 969 |
| SS-1210 | GB-1610 | HP-2014 | 0.8038 | OK | 1170 | 994.5 |
| SS-1210 | GB-1812 | HP-2012 | 0.7922 | OK | 1140 | 969 |
| SS-1210 | GB-1812 | HP-2416 | 0.7902 | OK | 1080 | 918 |
| SS-1210 | GB-1812 | HP-2014 | 0.797 | OK | 1110 | 943.5 |
| SS-1210 | GB-1411 | HP-2012 | 0.8125 | OK | 1230 | 1045.5 |
| SS-1210 | GB-1411 | HP-2416 | 0.8106 | OK | 1170 | 994.5 |
| SS-1210 | GB-1411 | HP-2014 | 0.8174 | OK | 1200 | 1020 |
| SS-1608 | GB-1610 | HP-2012 | 0.8112 | OK | 1140 | 969 |
| SS-1608 | GB-1610 | HP-2416 | 0.8093 | OK | 1080 | 918 |
| SS-1608 | GB-1610 | HP-2014 | 0.8161 | OK | 1110 | 943.5 |
| SS-1608 | GB-1812 | HP-2012 | 0.8044 | OK | 1080 | 918 |
| SS-1608 | GB-1812 | HP-2416 | 0.8025 | OK | 1020 | 867 |
| SS-1608 | GB-1812 | HP-2014 | 0.8093 | OK | 1050 | 892.5 |
| SS-1608 | GB-1411 | HP-2012 | 0.8248 | OK | 1170 | 994.5 |
| SS-1608 | GB-1411 | HP-2416 | 0.8229 | OK | 1110 | 943.5 |
| SS-1608 | GB-1411 | HP-2014 | 0.8297 | OK | 1140 | 969 |
| Highest of 27 mixes |   |   | 0.8297 | OK |   |   |
| Lowest of 27 mixes |   |   | 0.7902 |   |   |   |
| Mr. Kowalski's check, worst mix, rebuilt |   |   |   |   |   |   |
| Item | This design | Kowalski: cases / layer | layers | picks / layer | Utilization, all P1, sea level | Same patterns, profiles the grip allows at 7,480 ft |
| GB-1411 | 0.2725 | 11 | 6 | 3 | 0.2528 | 0.2725 |
| HP-2014 | 0.184 | 6 | 5 | 2 | 0.154 | 0.184 |
| SS-1608 | 0.3732 | 15 | 6 | 5 | 0.4335 | 0.4335 |
| Total | 0.8297 |   |   |   | 0.8403 | 0.89 |
| His 84 % is reproduced. It used the sea-level holding force and fastest profile P1 for every pick. With the force at Questa, and the profiles that force allows, the same patterns give 89 %, over the 85 % limit. |   |   |   |   |   |   |
| The 14 x 7 pattern for SS-1608 brings the worst mix back under the limit. |   |   |   |   |   |   |
| Sensitivity of the worst mix |   |   |   |   |   |   |
| Case | Robot busy | Within 85 %? |   |   |   |   |
| SS-1608 rows of three run on P2 instead of P1 | 0.8387 | OK |   |   |   |   |
| All SS-1608 rows run on P2 | 0.8478 | OK |   |   |   |   |
| SS-1608 kept at the June 15 x 6 | 0.89 | NOT MET |   |   |   |   |
| Cycle times 2 % longer than the data sheet | 0.8463 | OK |   |   |   |   |
| Cycle-time growth that uses up the 85 % | 0.0245 |   |   |   |   |   |

**Sheet: Layout**

| Layout coordinates, inches from the PB-101 datum (brass pin) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same figures as drawing PB-102. Changing them here re-runs the reach and clearance checks. |   |   |   |   |   |   |   |   |
| Point | Description | Entry side | X (in.) | Y (in.) | x min | x max | y min | y max |
| R1 | Robot NP-130, axis 1 |   | 116.5 | 272 |   |   |   |   |
| 1A | Pallet station, Pack Line 1 | S | 31 | 210 | 11 | 51 | 186 | 234 |
| 1B | Pallet station, Pack Line 1 | S | 88 | 210 | 68 | 108 | 186 | 234 |
| 2A | Pallet station, Pack Line 2 | S | 145 | 210 | 125 | 165 | 186 | 234 |
| 2B | Pallet station, Pack Line 2 | S | 202 | 210 | 182 | 222 | 186 | 234 |
| 3A | Pallet station, Pack Line 3 | E | 198 | 261 | 174 | 222 | 241 | 281 |
| 3B | Pallet station, Pack Line 3 | E | 198 | 318 | 174 | 222 | 298 | 338 |
| I1 | Infeed pick point, Pack Line 1 |   | 38 | 338 | 23 | 53 | 312 | 408 |
| I2 | Infeed pick point, Pack Line 2 |   | 94 | 338 | 79 | 109 | 312 | 408 |
| I3 | Infeed pick point, Pack Line 3 |   | 150 | 338 | 135 | 165 | 312 | 408 |
| M1 | Tier-sheet magazine |   | 189 | 370 | 167 | 211 | 344 | 396 |
| Guarding lines |   |   |   |   |   |   |   |   |
| Aisle limit, south side of cell (y) |   |   | 144 |   |   |   |   |   |
| Aisle limit, east side of cell (x) |   |   | 264 |   |   |   |   |   |
| Curtain plane, south (y) |   |   | 146.75 |   |   |   |   |   |
| Curtain plane, east (x) |   |   | 261.25 |   |   |   |   |   |
| Post floor flange (in.) |   |   | 4.7244 |   |   |   |   |   |
| Clearance checks |   |   |   |   |   |   |   |   |
| Check |   |   | Value (in.) | Required | Result |   |   |   |
| Aisle clear of posts, south |   |   | 0.3878 | 0 | OK |   |   |   |
| Aisle clear of posts, east |   |   | 0.3878 | 0 | OK |   |   |   |
| 1A: pallet to post, west side |   |   | 6.0378 | 6 | OK |   |   |   |
| 1A: pallet to post, east side |   |   | 6.1378 | 6 | OK |   |   |   |
| 1B: pallet to post, west side |   |   | 6.1378 | 6 | OK |   |   |   |
| 1B: pallet to post, east side |   |   | 6.1378 | 6 | OK |   |   |   |
| 2A: pallet to post, west side |   |   | 6.1378 | 6 | OK |   |   |   |
| 2A: pallet to post, east side |   |   | 6.1378 | 6 | OK |   |   |   |
| 2B: pallet to post, west side |   |   | 6.1378 | 6 | OK |   |   |   |
| 2B: pallet to post, east side |   |   | 6.1378 | 6 | OK |   |   |   |
| 3A: pallet to post, south side |   |   | 6.1378 | 6 | OK |   |   |   |
| 3A: pallet to post, north side |   |   | 6.1378 | 6 | OK |   |   |   |
| 3B: pallet to post, south side |   |   | 6.1378 | 6 | OK |   |   |   |
| 3B: pallet to post, north side |   |   | 6.1378 | 6 | OK |   |   |   |
| 3A to 2B, neighboring pallet |   |   | 7 | 6 | OK |   |   |   |
| 3B to magazine |   |   | 6 | 6 | OK |   |   |   |
| Rear swing: robot to nearest pallet (1B/2A) |   |   | 38.9391 | 34.252 | OK |   |   |   |
| Rear swing: robot to infeed 2 |   |   | 40.6971 | 34.252 | OK |   |   |   |
| Rear swing: robot to infeed 3 |   |   | 44.071 | 34.252 | OK |   |   |   |
| PP-2 working depth kept clear (panel face y = 398, post P8 north edge) |   |   | 49.1378 | 42 | OK |   |   |   |
| All clearances |   |   |   |   | OK |   |   |   |

**Sheet: Reach**

| Reach: flange position for every pick at every station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limits interpolated from the NP-130 envelope. Low = first layer set down; high = top layer plus approach lift. Margin is to the nearer of the inner and outer limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest margin (mm) |   |   |   | 49.0636 | OK |   | in inches | 1.9316 |   |   |   |   |   |   |   |
| Station | Item | Layer | Pick | Flange x (in.) | Flange y (in.) | Radius (mm) | Height low (mm) | Height high (mm) | Env. row low | Env. row high | Max at low | Max at high | Min at low | Min at high | Margin (mm) |
| 1A | SS-1612 | A | 1 | 19 | 210 | 2934.8 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 127.035 |
| 1A | SS-1612 | A | 2 | 33 | 210 | 2641.63 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 420.204 |
| 1A | SS-1612 | A | 3 | 45 | 210 | 2403.79 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 658.043 |
| 1A | SS-1612 | B | 1 | 43 | 210 | 2442.4 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 619.436 |
| 1A | SS-1612 | B | 2 | 29 | 210 | 2723.88 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 337.959 |
| 1A | SS-1612 | B | 3 | 17 | 210 | 2977.79 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 84.0436 |
| 1A | SS-1210 | A | 1 | 16 | 210 | 2999.38 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 49.0636 |
| 1A | SS-1210 | A | 2 | 26 | 210 | 2786.4 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 262.044 |
| 1A | SS-1210 | A | 3 | 36 | 210 | 2580.85 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 467.591 |
| 1A | SS-1210 | A | 4 | 46 | 210 | 2384.66 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 663.783 |
| 1A | SS-1210 | B | 1 | 31 | 192 | 2974.11 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 74.3365 |
| 1A | SS-1210 | B | 2 | 31 | 204 | 2774.8 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 273.645 |
| 1A | SS-1210 | B | 3 | 31 | 216 | 2596.06 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 452.387 |
| 1A | SS-1210 | B | 4 | 31 | 228 | 2442.4 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 606.044 |
| 1A | SS-1608 | A | 1 | 19 | 210 | 2934.8 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 150.319 |
| 1A | SS-1608 | A | 2 | 31 | 226 | 2466.06 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 619.061 |
| 1A | SS-1608 | A | 3 | 43 | 210 | 2442.4 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 642.72 |
| 1A | SS-1608 | A | 4 | 31 | 194 | 2939.63 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 145.487 |
| 1A | SS-1608 | B | 1 | 43 | 210 | 2442.4 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 642.72 |
| 1A | SS-1608 | B | 2 | 31 | 226 | 2466.06 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 619.061 |
| 1A | SS-1608 | B | 3 | 19 | 210 | 2934.8 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 150.319 |
| 1A | SS-1608 | B | 4 | 31 | 194 | 2939.63 | 637.848 | 1731.5 | 3 | 6 | 3122.62 | 3085.12 | 993.692 | 1077.17 | 145.487 |
| 1A | GB-1610 | A | 1 | 31 | 194 | 2939.63 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 122.203 |
| 1A | GB-1610 | A | 2 | 31 | 210 | 2682.59 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 379.247 |
| 1A | GB-1610 | A | 3 | 31 | 226 | 2466.06 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 595.777 |
| 1A | GB-1610 | B | 1 | 31 | 194 | 2939.63 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 122.203 |
| 1A | GB-1610 | B | 2 | 31 | 210 | 2682.59 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 379.247 |
| 1A | GB-1610 | B | 3 | 31 | 226 | 2466.06 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 595.777 |
| 1A | GB-1812 | A | 1 | 22 | 210 | 2870.79 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 177.652 |
| 1A | GB-1812 | A | 2 | 40 | 210 | 2501.13 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 547.316 |
| 1A | GB-1812 | B | 1 | 40 | 210 | 2501.13 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 547.316 |
| 1A | GB-1812 | B | 2 | 22 | 210 | 2870.79 | 650.548 | 1820.4 | 3 | 7 | 3126.85 | 3048.44 | 991.575 | 1113.6 | 177.652 |
| 1A | GB-1411 | A | 1 | 18.5 | 210 | 2945.52 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 116.311 |
| 1A | GB-1411 | A | 2 | 32.5 | 210 | 2651.84 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 409.997 |
| 1A | GB-1411 | A | 3 | 45 | 210 | 2403.79 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 658.043 |
| 1A | GB-1411 | B | 1 | 43.5 | 210 | 2432.7 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 629.13 |
| 1A | GB-1411 | B | 2 | 29.5 | 210 | 2713.52 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 348.311 |
| 1A | GB-1411 | B | 3 | 17 | 210 | 2977.79 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 84.0436 |
| 1A | HP-2012 | A | 1 | 21 | 210 | 2892.06 | 701.348 | 1947.4 | 3 | 7 | 3143.78 | 2976.48 | 983.109 | 1198.26 | 84.4148 |
| 1A | HP-2012 | A | 2 | 41 | 210 | 2481.44 | 701.348 | 1947.4 | 3 | 7 | 3143.78 | 2976.48 | 983.109 | 1198.26 | 495.031 |
| 1A | HP-2012 | B | 1 | 41 | 210 | 2481.44 | 701.348 | 1947.4 | 3 | 7 | 3143.78 | 2976.48 | 983.109 | 1198.26 | 495.031 |
| 1A | HP-2012 | B | 2 | 21 | 210 | 2892.06 | 701.348 | 1947.4 | 3 | 7 | 3143.78 | 2976.48 | 983.109 | 1198.26 | 84.4148 |
| 1A | HP-2416 | A | 1 | 23 | 210 | 2849.59 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 212.248 |
| 1A | HP-2416 | A | 2 | 43 | 210 | 2442.4 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 619.436 |
| 1A | HP-2416 | B | 1 | 39 | 210 | 2520.91 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 540.925 |
| 1A | HP-2416 | B | 2 | 19 | 210 | 2934.8 | 675.948 | 1795 | 3 | 6 | 3135.32 | 3061.83 | 987.342 | 1098.33 | 127.035 |
| 1A | HP-2014 | A | 1 | 21 | 210 | 2892.06 | 726.748 | 1845.8 | 3 | 7 | 3152.25 | 3034.05 | 978.875 | 1130.53 | 141.988 |
| 1A | HP-2014 | A | 2 | 41 | 210 | 2481.44 | 726.748 | 1845.8 | 3 | 7 | 3152.25 | 3034.05 | 978.875 | 1130.53 | 552.604 |
| 1A | HP-2014 | B | 1 | 41 | 210 | 2481.44 | 726.748 | 1845.8 | 3 | 7 | 3152.25 | 3034.05 | 978.875 | 1130.53 | 552.604 |
| 1A | HP-2014 | B | 2 | 21 | 210 | 2892.06 | 726.748 | 1845.8 | 3 | 7 | 3152.25 | 3034.05 | 978.875 | 1130.53 | 141.988 |
| 1B | SS-1612 | A | 1 | 76 | 210 | 1881.02 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 782.683 |
| 1B | SS-1612 | A | 2 | 90 | 210 | 1712.62 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 614.285 |
| 1B | SS-1612 | A | 3 | 102 | 210 | 1617.29 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 518.962 |
| 1B | SS-1612 | B | 1 | 100 | 210 | 1629.61 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 531.281 |
| 1B | SS-1612 | B | 2 | 86 | 210 | 1755.04 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 656.705 |
| 1B | SS-1612 | B | 3 | 74 | 210 | 1909.27 | 625.148 | 1795 | 3 | 6 | 3118.38 | 3061.83 | 995.809 | 1098.33 | 810.939 |

… (251 more rows in the original file)

**Sheet: Safety**

| Safety distances (ISO 13855 method, as called up with ANSI R15.06) |   |   |   |   |
|---|---|---|---|---|
| S = K x T + C. K = 1,600 mm/s (63 in/s). T = device + safety PLC + robot input + robot stopping time. |   |   |   |   |
|   | LC30 light curtain | AG4 access grid | LS-55 scanner | Basis |
| Approach speed K (mm/s) | 1600 | 1600 | 1600 | Walking approach; allowed above 500 mm |
| Device response (s) | 0.014 | 0.012 | 0.08 | OSC-88 |
| Safety PLC (s) | 0.026 | 0.026 | 0.026 | OSC-88 |
| Robot safety input (s) | 0.02 | 0.02 | 0.02 | NR-4417-EN section 4 |
| Robot stopping time (s) | 0.43 | 0.43 | 0.43 | 100 % column: heaviest wrist load is 95 % of rated, next higher column applies |
| Total T (s) | 0.49 | 0.488 | 0.556 |   |
| C, reach through (mm) | 128 | 850 | 1080 | Curtain 8(d-14); multi-beam 850; scanner 1,200 - 0.4H with the field 300 mm above floor |
| Required distance S (mm) | 912 | 1630.8 | 1969.6 |   |
| Required distance S (in.) | 35.9055 | 64.2047 | 77.5433 |   |
| Provided: curtain to pallet, south stations (in.) | 39.25 |   |   | Layout |
| Provided: curtain to pallet, east stations (in.) | 39.25 |   |   | Layout |
| Less gripper overhang on truck side (in.) | 1.874 |   |   | Gripping; SS-1210 even layers |
| Provided to nearest hazard (in.) | 37.376 | 37.376 | 37.376 |   |
| Result | OK | NOT MET | NOT MET | Only the light curtain fits the bay |
| Margin (in.) | 1.4705 | -26.8287 | -40.1673 |   |
| Reaching over the curtain |   |   |   |   |
| Top beam above floor (mm) | Extra reach C\_RO (mm), hazard at 1,600-2,000 mm | S needed (in.) | Result | Note |
| 1,830 (stocked 1,810 mm unit, lowest beam 20 mm) | 550 | 52.5197 | NOT MET | C\_RO as I understand the ISO 13855 table for an upper edge of 1,800. The standard is not in the folder: Christian Clark to verify. |
| 2,200 (1,960 mm unit, lowest beam 240 mm) | 0 | 35.9055 | OK | Upper edge 2,200: no extra for hazards up to 2,000 mm. Lowest beam below 300 mm. Same verification. |
| Highest point of gripper at approach to top layer (mm) | 1947.4 |   | OK | Must stay at or below 2,000 mm for C\_RO = 0 |
| Gate G1: distance to stop after opening (in.) | 29.9843 |   |   | Magazine is nearer than this, so the gate is locked until the robot has stopped |

**Sheet: Site**

| Site checks: altitude, headroom, floor, air and power |   |   |   |   |
|---|---|---|---|---|
| Check | Value | Limit | Result | Basis |
| Air pressure at 7,480 ft (mbar) | 767.711 |   |   | Standard atmosphere |
| Share of sea-level pressure | 0.7577 |   |   | Vacuum is a fixed 59 % of local air pressure, so holding force falls in proportion |
| VG-900 holding force at Questa (N) | 1401.69 |   |   |   |
| VG-1200 holding force at Questa (N) | 1886.6 |   |   | 2,490 N at sea level |
| VG-1200X holding force at Questa (N) | 2500.32 |   |   |   |
| Working vacuum to expect at Questa (mbar below atmosphere) | 454.603 |   |   | 600 mbar at sea level |
| Lowest vacuum that still gives S = 2.0 on GB-1812 (mbar) | 440.752 |   |   | Set the gripper vacuum alarm at or above this |
| NP-130 on floor: arm + 150 mm clearance (in.) | 142.913 | 146 | OK | Gas main, bottom of pipe 12 ft 2 in. |
| NP-130 on 300 mm riser (in.) | 154.724 | 146 | NOT MET | Riser R-5 not possible under the gas main |
| NP-220 on floor (in.) | 160.236 | 146 | NOT MET | Would need the gas main moved (E-6) |
| Existing slab thickness (mm) | 152.4 | 250 | NOT MET | PB-101 note 3: 6 in. slab |
| Existing slab strength (MPa) | 24.1317 | 28 | NOT MET | PB-101 note 3: 3,500 psi |
| New footing thickness, 18 in. (mm) | 457.2 | 250 | OK | Price item E-3 |
| Footing 60 x 60 x 18: weight (kN) | 25.4852 |   |   | 24 kN/m3 |
| Footing: resisting moment if free-standing (kN.m) | 39.9937 | 46 | NOT MET | Generous: counts the full 27 kN. The 60 x 60 pad alone tips; it must be doweled to the slab or enlarged (structural engineer) |
| Compressed air, one VG-1200 (Nl/min) | 860 | 1500 | OK | Spare at the bay, walkdown notes |
| 480 V current, one NP-130 (A) | 25.2591 | 100 | OK | Spare in PP-2; leaves about 75 A for conveyors and controls |
| Heaviest wrist load (kg) | 123.225 | 130 | OK | GB-1812 row of four + VG-1200 |
| Same row with VG-1200X (kg) | 152.225 | 130 | NOT MET | VG-1200X is too heavy for the NP-130 |
| Highest wrist inertia (kg.m2) | 17.0956 | 62 | OK | Uniform row and gripper |
| Tier sheets used per 9.5 h day at June mix | 266.719 |   |   |   |
| Sheets in a full magazine (22 in. stack) | 183.333 |   |   | C-2: sheets 18 to 40 in. above floor |
| Hours per magazine fill | 6.53 |   |   | Fill before the shift and at lunch |

**Sheet: Flow**

| From the cell to the dock: wrapper, lift truck and output |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| June figures are computed from sheet June tags. |   |   |   |   |   |   |
| June 2026 |   |   |   |   |   |   |
| Cases wrapped in June | 82134 |   |   |   |   |   |
| Loads | 1265 |   |   |   |   |   |
| Working days | 16 |   |   |   |   |   |
| June output (cases/h) | 540.355 | Average over 9.5 working hours |   |   |   |   |
| June loads per hour | 8.3224 |   |   |   |   |   |
| Wrap time (min) | 4.2478 | wrap on to wrap off |   |   |   |   |
| Change gap when a load is waiting (min) | 0.7555 | gaps over 15 min (lunch, stops) left out |   |   |   |   |
| Wrapper start to start when a load is waiting (min) | 5.0081 |   |   |   |   |   |
| One wrapper, loads per hour | 11.9806 | best single hour in June was 11 |   |   |   |   |
| Cell output at the June item mix |   |   |   |   |   |   |
| Three lines at target (cases/h) | 1090.38 | June mix of items on each line |   |   |   |   |
| At 85 % running time (cases/h) | 926.82 |   |   |   |   |   |
| Loads per hour at 85 % running | 14.0378 |   |   |   |   |   |
| Average cases per load | 66.023 |   |   |   |   |   |
| Busiest case: loads per hour, quickest-filling item on each line, 85 % running | 15.5415 |   |   |   |   |   |
| Wrappers in the plan | 2 |   |   |   |   |   |
| Wrapper capacity (loads/h) | 23.9612 |   |   |   |   |   |
| Robot busy, June mix at 85 % running | 0.691 |   |   |   |   |   |
| Loads per hour delivered | 14.0378 |   |   |   |   |   |
| OUTPUT TO THE DOCK (cases/h) | 926.82 | smallest of lines, robot, wrappers and lift truck |   |   |   |   |
| Gain over June | 0.7152 |   |   |   |   |   |
| Same cell with the one existing wrapper (cases/h) | 790.994 | the wrapper would hold the dock to this |   |   |   |   |
| Gain over June with one wrapper | 0.4638 |   |   |   |   |   |
| Item | June cases | Target rate (cases/min) | Minutes at target | Cases / load (new) | Loads | Line |
| SS-1612 | 20000 | 8.5 | 2352.94 | 80 | 250 | 1 |
| SS-1210 | 4144 | 10.5 | 394.667 | 112 | 37 | 1 |
| SS-1608 | 16020 | 9.5 | 1686.32 | 98 | 163.469 | 1 |
| GB-1610 | 13248 | 6 | 2208 | 72 | 184 | 2 |
| GB-1812 | 3024 | 5 | 604.8 | 56 | 54 | 2 |
| GB-1411 | 11616 | 6.5 | 1787.08 | 66 | 176 | 2 |
| HP-2012 | 6672 | 3.5 | 1906.29 | 48 | 139 | 3 |
| HP-2416 | 3570 | 2.5 | 1428 | 30 | 119 | 3 |
| HP-2014 | 3840 | 3 | 1280 | 30 | 128 | 3 |
| Line | June cases | Cases/min, June mix | Loads/h, June mix | Robot busy, June mix |   |   |
| 1 | 40164 | 9.0583 | 6.0958 | 0.3697 |   |   |
| 2 | 27888 | 6.0628 | 5.4001 | 0.2633 |   |   |
| 3 | 14082 | 3.0518 | 5.0192 | 0.1799 |   |   |
| Lift truck, one driver |   |   |   |   |   |   |
| Pick up full load, take to wrapper, set empty (min) | 1.3576 | June tags |   |   |   |   |
| Take off wrapped load, set next one on (min) | 0.7555 | June tags |   |   |   |   |
| Drive back to the cell (min) | 0.5 | Assumption; not scanned |   |   |   |   |
| Truck time per load (min) | 2.6131 |   |   |   |   |   |
| Truck busy, June mix | 0.6114 |   |   |   |   |   |
| Truck busy, busiest case | 0.6769 | Second certified driver covers breaks and peaks |   |   |   |   |
| Shortest time to fill a pallet at target (min) | 9.4118 | The line has this long before it needs the second station |   |   |   |   |
| June: last case to empty set, 95th percentile (min) | 5.5133 | Inside the fill time |   |   |   |   |
| Truck busy with no line stops at all, busiest items | 0.7963 | Second driver needed if this lasts |   |   |   |   |
| Truck capacity (loads/h) | 22.9613 |   |   |   |   |   |
| Cross-check by minute-by-minute simulation (values only, rounded; outside this workbook) |   |   |   |   |   |   |
| Case (June mix, 85 % running, random line stops, 32 shifts) | Cases / h | Truck busy |   |   |   |   |
| One wrapper | 740 | 0.53 |   |   |   |   |
| Two wrappers | 900 | 0.53 |   |   |   |   |
| The simulation includes start-of-shift fill and loads left unwrapped at the bell, so it sits a little under the steady figure above. |   |   |   |   |   |   |

**Sheet: Cost**

| Installed cost against the limit |   |   |   |   |   |
|---|---|---|---|---|---|
| Unit prices: cell\_budget\_prices\_2026-07-02.xlsx (good through 09/30/2026). New Mexico gross receipts tax excluded, as in the price sheet. |   |   |   |   |   |
| Ref | Item | Qty | Unit price (USD) | Amount (USD) | Remark |
| R-2 | Norrland NP-130 with controller, pendant, base plate | 1 | 92400 | 92400 | 14 weeks |
| R-4 | Safety-rated zone monitoring | 1 | 7900 | 7900 | Six stations, magazine and cell limits |
| G-2 | Halvorsen VG-1200 with tier-sheet cups | 1 | 19600 | 19600 |   |
| C-1 | Infeed conveyor with case turner and row former | 3 | 17800 | 53400 | 96 in. long each |
| C-2 | Tier-sheet magazine | 1 | 4900 | 4900 |   |
| S-1 | Perimeter guarding with one interlocked gate | 1 | 21300 | 21300 | About 18 ft of the 110 ft run; rest used for infeed tunnel covers |
| S-2 | Station divider guard | 4 | 950 | 3800 |   |
| S-3 | Light curtain LC30 | 6 | 3150 | 18900 | One per pallet station |
| S-6 | Safety PLC panel and field wiring | 1 | 14600 | 14600 |   |
| E-1 | Controls panel, HMI, programming, integration | 1 | 48000 | 48000 |   |
| E-2 | Mechanical and electrical installation | 1 | 37500 | 37500 |   |
| E-3 | Robot footing 60 x 60 x 18 in. | 1 | 9800 | 9800 |   |
| E-4 | Acceptance test, commissioning, training | 1 | 16500 | 16500 |   |
| E-5 | Freight and rigging | 1 | 8200 | 8200 |   |
| W-1 | Semi-automatic turntable stretch wrapper | 1 | 27900 | 27900 | Second wrapper; without it the dock does not see the gain |
| A-1 | ALLOWANCE: muting sensors and lamps, and 1,960 mm curtains in place of 1,810 mm | 6 | 1200 | 7200 | My estimate. Not priced in the folder; Ostrander to quote |
| A-2 | ALLOWANCE: doweling or enlarging the footing | 1 | 3500 | 3500 | My estimate. Structural engineer to size |
|   | Subtotal |   |   | 395400 |   |
|   | Contingency, 10 % |   |   | 39540 |   |
|   | Installed cost |   |   | 434940 |   |
|   | Limit |   |   | 440000 |   |
|   | Under the limit by |   |   | 5060 |   |
| What other arrangements would cost (USD, with 10 % contingency) |   |   |   |   |   |
|   | Arrangement |   | Change | Installed cost | Why not |
|   | NP-220 with VG-1200X |   | 57000 | 497640 | Arm is too tall for the gas main (E-6 added); 20 weeks; no faster, see Alternatives |
|   | Second NP-130 with gripper, magazine, controls, footing |   | 205100 | 660550 | Over the limit; two grippers also need 1,720 Nl/min against 1,500 spare |
|   | Automatic in-line wrapper W-2 in place of W-1 |   | 68600 | 510400 | Over the limit; 22 weeks |
|   | No second wrapper |   | -27900 | 404250 | Cheaper, but the dock gets far less of the gain |
|   | Access grids AG4 in place of curtains |   | -15780 | 417582 | Needs 64 in. from grid to pallet; does not fit the bay |

… (2 more sheets in the original file: Alternatives, June tags)

## Palletizing\_cell\_design\_report.docx

[Open the file](output/Palletizing_cell_design_report.docx) · Word document, 721 KB

Cerro Montoso Pumice Company, Questa, New Mexico. July 2026. Prepared for Alice Romero, Operations Manager.

#### Summary for Mr. Murray

**Recommendation: approve one Norrland NP-130 robot cell with a second stretch wrapper, at an installed cost of \$434,940 including 10 percent contingency.** That is \$5,060 under the \$440,000 limit.

**What it delivers.** Pack-out will send about **925 cases per hour** to the dock, against **540 in June**, a gain of about 72 percent. This assumes the June mix of items and lines that run 85 percent of the time. The second wrapper (\$27,900) is part of the reason: with only the existing one, the dock would get about 790.

| **Condition**                                       | **Result**                                                                           | **Met?**                               |
|-----------------------------------------------------|--------------------------------------------------------------------------------------|----------------------------------------|
| 1\. All three lines at target rate, any active item | Robot busy 83 % of the time on the worst mix; the limit for a one-robot cell is 85 % | Yes, with one change of pallet pattern |
| 2\. Two pallet stations per line                    | Six stations; the truck changes one while the robot fills the other                  | Yes                                    |
| 3\. Both 12-foot aisles clear                       | No post or guard stands in either aisle                                              | Yes                                    |
| 4\. Not over \$440,000                              | \$434,940, including \$10,700 of my own allowances for items not in the price file   | Yes                                    |

**What you give up.** The pool stone item, SS-1608, must change from 90 to 98 cases per pallet. The accounts need 30 days written notice. With the present pallet the robot would be busy 89 percent of the time, and the lines would stop.

**What to know before signing.** Three points must be cleared before the robot order is released, because any of them could change the design. The first two should be asked for now, so the answers are here by July 31:

- Norrland shows by simulation that the arm clears a full pallet next to the one it is filling.

- Halvorsen confirms the gripper at our altitude. It holds about 24 percent less at 7,480 feet than its data sheet says. I have allowed for this; Norrland’s capacity check did not.

- A structural engineer settles the robot footing. The priced size is thick enough, but too small to hold the robot by its weight alone.

**Decisions needed.** (1) By July 20: book the footing contractor, up to \$13,300, so the work falls in the August 10 to 21 shutdown. The contractor needs three weeks, so July 31 is too late. (2) On July 31: approve the cell. The robot takes 14 weeks; start-up would be in early to mid-December.

#### 1. Selected equipment

| **Item**    | **Selection**                                                                           | **Why**                                                                                                                    |
|-------------|-----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Robot       | Norrland NP-130 on the floor, with safety-rated zone monitoring                         | Reaches all six stations; fits under the gas main; the only size that does both                                            |
| Gripper     | Halvorsen VG-1200 with tier-sheet cups                                                  | Holds every row at Questa if the robot slows for heavy rows; the larger VG-1200X overloads the NP-130 (152 kg against 130) |
| Infeeds     | 3 conveyors with case turner and row former, 96 in. long                                | Pick points at y = 338, all alike                                                                                          |
| Tier sheets | 1 magazine, beside the gate                                                             | One fill lasts about 6.5 hours; fill before the shift and at lunch                                                         |
| Guarding    | 6 light curtains LC30 (one per station), 4 dividers, mesh and one gate, SP-4 safety PLC | One curtain per station lets the truck in at one while the robot works at another                                          |
| Wrapping    | Second semi-automatic turntable wrapper beside the first                                | One wrapper cannot keep up (section 6)                                                                                     |
| Footing     | New 18 in. concrete footing                                                             | The 6 in. slab is too thin and too weak for the robot                                                                      |

#### 2. What the building requires

- **Altitude.** Air pressure at 7,480 ft is 768 mbar, 76 percent of sea level. A vacuum gripper loses holding force in the same proportion. The VG-1200 holds 1,887 N here, not 2,490 N. The robot itself needs no derating below 3,000 m.

- **Gas main, 146 in. above the floor.** The NP-130 arm reaches 137.0 in. and needs 5.9 in. free above it: 142.9 in. It fits with 3 in. to spare, without a riser. The gas main stays where it is. The NP-220 would need 160 in.

- **Floor.** The slab is 6 in. thick at 3,500 psi. The robot needs 10 in. (250 mm) at 4,000 psi (28 MPa). The 18 in. footing in the price file meets both. Standing free, though, a 60 x 60 in. pad resists 40 kN.m at best, and the robot applies 46. It must be doweled to the slab or made larger.

- **Panel PP-2.** A space 30 in. wide and 42 in. deep in front of it stays outside the guard, so that Charles can work on it live (the usual electrical code clearance for 480/277 V). The robot draws about 25 A of the 100 A spare.

- **Compressed air.** The gripper uses 860 of the 1,500 Nl/min spare. Two grippers would need 1,720.

- **Dust.** Pumice fines cut the sealer pads in five weeks, so expect the gripper foam to last far less than the four to six months in the data sheet. Keep a spare foam face, empty the dust cups every shift, and inspect weekly. Set the vacuum alarm at 441 mbar below atmosphere; with a weaker vacuum, the heaviest rows lose their safety factor of 2.

#### 3. Capacity

##### How the robot time was found

The robot lifts one closed row at a time. Heavy rows must be moved more gently, because the gripper holds less here. For each row I took the fastest Norrland motion profile that keeps Halvorsen’s safety factor of 2.0 at Questa. The lowest factor on any pick is 2.06 (GB-1812). The heaviest load on the wrist is 123 kg against 130.

Each pattern is the one needing the least robot time among all legal layers: rows of one to four cases, at least 10 in. deep, no overhang, and 85 percent of the deck covered. Two tier sheets per pallet add one fast cycle each.

| **Item**    | **Layer x layers** | **Cases** | **Picks per layer (cases, profile)** | **Load (in. / lb)** | **Robot s per case** | **Target (cases/min)** | **Robot busy** |
|-------------|--------------------|-----------|--------------------------------------|---------------------|----------------------|------------------------|----------------|
| SS-1612     | 10 x 8             | 80        | 4 P3, 3 P1, 3 P1                     | 53.7 / 2,212        | 2.60                 | 8.5                    | 36.9 %         |
| SS-1210     | 16 x 7             | 112       | 4 x (4 P1)                           | 54.7 / 2,124        | 2.06                 | 10.5                   | 36.1 %         |
| **SS-1608** | **14 x 7**         | **98**    | 4, 3, 4, 3, all P1                   | 51.2 / 2,208        | 2.36                 | 9.5                    | **37.3 %**     |
| GB-1610     | 12 x 6             | 72        | 3 x (4 P4)                           | 53.7 / 2,248        | 2.59                 | 6.0                    | 25.9 %         |
| GB-1812     | 8 x 7              | 56        | 2 x (4 P5)                           | 54.7 / 2,096        | 3.03                 | 5.0                    | 25.2 %         |
| **GB-1411** | 11 x 6             | 66        | 4 P3, 4 P3, 3 P1                     | 53.7 / 1,867        | 2.52                 | 6.5                    | **27.2 %**     |
| HP-2012     | 8 x 6              | 48        | 2 x (4 P5)                           | 59.7 / 1,780        | 3.07                 | 3.5                    | 17.9 %         |
| HP-2416     | 5 x 6              | 30        | 3 P5, 2 P1                           | 53.7 / 1,402        | 4.25                 | 2.5                    | 17.7 %         |
| **HP-2014** | 6 x 5              | 30        | 2 x (3 P4)                           | 55.7 / 1,252        | 3.68                 | 3.0                    | **18.4 %**     |

**Worst mix: SS-1608 + GB-1411 + HP-2014 = 83.0 percent.** The other 26 mixes run from 79 to 82.5 percent. The reserve is thin. If real cycles come out more than 2.4 percent longer than Norrland’s data, the worst mix passes 85 percent. The acceptance test must therefore run this mix.

I read “any active item on any line” as any item of that line: the product master gives each item to one pack line. Three lines all running SS-1608 would be beyond any single robot.

##### Mr. Kowalski’s check

His 84 percent can be reproduced, but it used the sea-level holding force and the fastest profile for every pick. At Questa, full rows of seven of the nine items would fall below the safety factor at that speed. With his patterns and the speeds the grip allows here, the same mix takes **89 percent**. Changing SS-1608 from 15 x 6 to 14 x 7 brings it to 83. It removes one pick per layer and puts more cases on each pallet. His step up, the NP-220 with the VG-1200X, gives no relief: it is slower on every profile and comes out at 84 percent.

##### Pallet patterns

Figure 1 shows every pattern and its picks. Two items need a note.

- **SS-1608.** The rows of three cover 51 percent of the gripper face; the data sheet rates the force from 60 percent up. I reduced the force in proportion and still have a factor of 2.4. No SS-1608 layer that meets the 85 percent deck rule avoids this, so it needs a pull test. All SS-1608 rows are gripped 8 in. off center, to keep the gripper inside the station.

- **GB-1610** leaves about 2 lb to the 2,250 lb limit once sheets and film are counted. June loads had the same count. Weigh ten before start-up, and buy tier sheets of 1.5 lb or less.

(picture)

*Figure 1. Pallet patterns. Heavy outline = one pick; number = pick order; cs = cases; P = motion profile. Coordinates are in the workbook.*

#### 4. Layout and reach

(picture)

*Figure 2. Plan, from drawing PB-102. Set out from the drawing, not from this figure.*

| **Point**    | **X (in.)** | **Y (in.)** | **Point**          | **X (in.)** | **Y (in.)** |
|--------------|-------------|-------------|--------------------|-------------|-------------|
| Robot center | 116.5       | 272         | Station 3A         | 198         | 261         |
| Station 1A   | 31          | 210         | Station 3B         | 198         | 318         |
| Station 1B   | 88          | 210         | Pick point, line 1 | 38          | 338         |
| Station 2A   | 145         | 210         | Pick point, line 2 | 94          | 338         |
| Station 2B   | 202         | 210         | Pick point, line 3 | 150         | 338         |

- Four stations face the south aisle and two face the east aisle. Six in one row do not fit: they need 347 in. at this spacing, and the bay has 264.

- The truck enters every pallet from its 40 in. face, with at least 6 in. clear on each side.

- All 307 flange positions in the workbook lie inside the robot’s envelope, including a 4 in. lift above set-down. The tightest has 1.9 in. (49 mm) left, at the outer edges of 1A and 2B. Set the robot center within 1/4 in.

- **Open point: the neighboring stack.** On about half the picks at 1A and 2B, the arm passes over the pallet beside it. The data sheet gives no arm shape, so I cannot prove clearance over a 60 in. load. If the simulation shows a clash, the robot would sometimes have to wait for the truck, and the layout must be revised first.

- **Limit of this layout: no walkway to the robot.** The bay is too small for one behind the stations. People reach the robot and the row formers through an emptied station, with the robot locked out. I recommend 3B for this.

#### 5. Keeping people and the lift truck safe

(picture)

*Figure 3. Section through station 1B, looking west: aisle, light curtain, pallet, robot, infeed.*

##### The truck and the robot do not wait for each other

1.  **While a station is filling,** its curtain is live. Anyone or anything that breaks it stops the robot.

2.  **When the pallet is full,** the robot moves to the other station of that line. Its safety controller then shuts the full station’s zone to the robot, and a light tells Terry it is free.

3.  **Terry drives in.** The curtain lets the truck through only if the zone is shut and two separate sensors see a truck. The robot goes on working elsewhere.

4.  **A person on foot at a shut station still stops the robot,** because no truck is seen. This matters: an empty station is a 52 in. wide opening to the robot.

5.  **When the empty pallet is in and the truck is out,** the curtain goes live again and the station returns to the robot.

A stop caused by a person is reset only by hand at the panel, after checking that nobody is inside. The truck sensors go on the guard structure, never in the aisle.

##### Safety distance

The time from curtain to standstill is 0.49 s: curtain 14 ms, PLC 26, robot input 20, robot 430 (the 100 percent load column, since the wrist carries 95 percent). At a walking speed of 63 in/s, plus 5 in. for reaching through the beams, the curtain must stand **35.9 in.** from the hazard.

The pallets stand 39.25 in. behind the curtain. After 1.9 in. of gripper overhang, **37.4 in.** remain. Floor stops hold the pallets there. The cheaper AG4 access grid needs 64 in. and a floor scanner 78 in.; neither fits the bay.

**Use the 1,960 mm curtain, not the stocked 1,810 mm.** A person could reach over a beam that ends at 72 in. while the gripper is at that height, and the distance would grow to about 52.5 in. Mounted from 9.4 to 86.6 in. above the floor, the taller curtain avoids this.

##### Other guarding

- **Zone monitoring** keeps the gripper and load out of both aisles and off the walls. The robot could otherwise reach them.

- **Performance level.** Curtains and PLC are rated PL e, and the robot’s zone monitoring PL d. The risk assessment should confirm PL d for the whole chain.

- **Gate G1** beside the magazine is locked until the robot has stopped. Do not open it while PP-2 is open.

- **Wall openings.** A fixed cover 36 in. long over each infeed, with the 8 in. wall, keeps hands 44 in. from the robot side. The opening left for cases is bigger than the standard tables cover, so the risk assessment must accept it or add a curtain at the wall.

- **Dividers** are 55 in. high between stations, so a driver cannot stray into the next one and the arm can pass above.

#### 6. Output to the dock

No load moves to the dock unwrapped, so output is set by the slowest of the lines, the robot, the wrappers and the truck.

| **Step**                                                      | **Loads per hour** | **Cases per hour** |
|---------------------------------------------------------------|--------------------|--------------------|
| June 2026, measured (1,265 tags, 16 days of 9.5 hours)        | 8.3                | 540                |
| Three lines at target, 85 % running, June item mix            | 14.0               | 927                |
| One wrapper: a new load every 5.0 minutes when a queue stands | 12.0               | 791                |
| Two wrappers                                                  | 24.0               | not limiting       |
| Lift truck, one driver: about 2.6 minutes per load            | 23.0               | not limiting       |
| **Delivered with the recommended cell**                       | **14.0**           | **about 925**      |

With the robot running and one wrapper, loads would queue on the floor: the cell makes 14 an hour and the wrapper takes 12. A separate simulation, with random line stops and the start and end of each shift, gave about 900 with two wrappers and 740 with one. It supports the same choice.

Terry would be busy about 61 percent of the time, or about 80 percent if all lines ran without a stop on their fastest-filling items. One driver is enough. The second certified driver should cover his breaks, because the cell has no other way to clear pallets. The shortest pallet fill is 9.4 minutes; in June, 95 percent of changes were done within 5.5 minutes of the last case.

#### 7. Cost

| **Price ref.** | **Item**                                                                 | **USD**     |
|----------------|--------------------------------------------------------------------------|-------------|
| R-2, R-4       | NP-130 robot with zone monitoring                                        | 100,300     |
| G-2            | VG-1200 gripper                                                          | 19,600      |
| C-1, C-2       | Three infeeds at 17,800; one magazine at 4,900                           | 58,300      |
| S-1, S-2       | Mesh guarding and gate 21,300; four dividers at 950                      | 25,100      |
| S-3, S-6       | Six light curtains at 3,150; safety PLC 14,600                           | 33,500      |
| E-1            | Controls, programming and integration                                    | 48,000      |
| E-2, E-4, E-5  | Installation 37,500; acceptance and training 16,500; freight 8,200       | 62,200      |
| E-3            | Robot footing                                                            | 9,800       |
| W-1            | Second stretch wrapper                                                   | 27,900      |
| Allowance      | Truck sensors and lamps, and taller curtains: six at 1,200 (my estimate) | 7,200       |
| Allowance      | Doweling or enlarging the footing (my estimate)                          | 3,500       |
|                | Subtotal                                                                 | 395,400     |
|                | Contingency, 10 percent                                                  | 39,540      |
|                | **Installed cost**                                                       | **434,940** |
|                | Under the \$440,000 limit by                                             | 5,060       |

The two allowances cover items the price file does not include. Ostrander and the footing contractor should quote them before July 31. Gross receipts tax is excluded, as in the price file. Not included: tier sheets, spare foam, the risk assessment if an outside firm does it, and any cost of palletizing by hand elsewhere during installation. Prices hold until September 30.

#### 8. Other arrangements considered

| **Arrangement**                | **Installed cost** | **Why not**                                                                          |
|--------------------------------|--------------------|--------------------------------------------------------------------------------------|
| NP-220 with VG-1200X           | \$497,640          | Too tall for the gas main, which must then move (two days down); 20 weeks; no faster |
| Two NP-130 robots              | \$660,550          | Over the limit; not enough compressed air; no room                                   |
| NP-80                          | Not priced         | Reach of 94 in. does not cover six stations; 80 kg wrist limit                       |
| Keep only the existing wrapper | \$404,250          | Saves \$30,690, but loses about 135 cases per hour                                   |
| Automatic in-line wrapper      | \$510,400          | Over the limit; 22 weeks                                                             |

#### 9. What must be done before the cell can start up

##### Before the robot order is released

| **No.** | **Point to clear**                                                                                                                             | **Who**              | **If it fails**                               |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|-----------------------------------------------|
| 1       | Arm simulation with the PB-102 coordinates: clearance over full 1B and 2A, cycle time of the worst mix, travel past a zone limit on a stop     | Norrland             | Revise the layout or stacking order           |
| 2       | Written confirmation of 1,887 N at 7,480 ft, the reduced force on SS-1608 rows of three, and gripping 8 in. off center; pull test on our cases | Halvorsen, Norrland  | Slower SS-1608 rows: 84 to 85 % busy          |
| 3       | Footing design for 46 kN.m: dowels or a larger pad                                                                                             | Structural engineer  | Larger pad; allowance carried                 |
| 4       | Truck sensors, the 1,960 mm curtain and its reach-over distance                                                                                | Ostrander, C. Clark  | Robot stops at each truck entry; output falls |
| 5       | Width of the lift truck against the 52.3 in. between posts                                                                                     | Terry Rios, C. Green | Revise post spacing                           |

##### Dates

| **By**                     | **Action**                                                                                                                                                            | **Who**                        |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| July 20                    | Book the footing contractor for August 10 (three-week lead). If this is missed, the pour falls outside the shutdown, which Charles asked us to avoid                  | Mr. Murray, J. Kelley          |
| July 31                    | Approve the cell; place orders as points 1 to 5 clear                                                                                                                 | Mr. Murray                     |
| August 10-21               | Cut the slab and pour the footing by August 12. With a 14-day cure it is ready August 26; fence it off until then                                                     | C. Green                       |
| October                    | Infeeds, panel and guards arrive. Give the four accounts 30 days written notice of SS-1608 at 14 x 7 = 98                                                             | J. Kelley                      |
| November 6                 | Robot arrives, if ordered July 31 (14 weeks)                                                                                                                          | Norrland                       |
| November to early December | Remove the hand stations, install, test. My estimate is about four weeks; use Fridays to Sundays and Thanksgiving where possible                                      | Integrator, C. Green           |
| **Before power-up**        | **ANSI R15.06 risk assessment on file**                                                                                                                               | C. Clark                       |
| Before start-up            | Curtain stop times measured; worst mix run at target rate for one hour with the robot at or under 85 %; ten GB-1610 loads weighed; operators and both drivers trained | Integrator, G. Jordan, T. Rios |

**One matter needs your plan, Ms. Romero.** The hand stations must come out before the cell goes in, and the lines palletize in this bay. Someone must settle where pallets are built by hand during those weeks without blocking either aisle.

#### 10. Assumptions

- Each item runs only on the pack line shown in the product master.

- The cartoners hold target rate once cases have somewhere to go, and lines run 85 percent of the time.

- Norrland’s average cycle times apply to this layout, as its data sheet allows.

- The vacuum stays at 59 percent of local air pressure, so holding force falls with air pressure (standard atmosphere at 7,480 ft).

- Below 60 percent face coverage, holding force falls in proportion to the area covered.

- Tier sheets are B-flute board, 0.12 in. thick, 1.5 lb or less; film weighs 1 lb per load.

- The case turner fits in the 44 in. of conveyor ahead of the 52 in. row former.

- Unused mesh from the 110 ft in the guarding price makes the infeed tunnel covers.

- The drive back from the wrapper takes 0.5 minute; it is not scanned. Other truck and wrapper times come from the June tags.

- ISO 13855 distances are from my knowledge of the standard, which is not in the folder. Christian Clark should check them.

- Control cabinets fit the 30 x 20 in. space shown east of station 2B.

- Someone still applies pallet tags, fills the magazine and cleans the photo-eyes. This is not costed.

Calculations: Palletizing_cell_calculations.xlsx. Drawing: PB-102 (DXF and PDF; the number is provisional).

## PB-102\_palletizing\_cell\_layout.dxf

[Open the file](output/PB-102_palletizing_cell_layout.dxf) · CAD drawing (DXF), 257 KB

```
Drawing with 769 objects on the layers 0, Defpoints, A-WALL, A-COLS, A-GRID, A-AISLE, E-POWR, P-GAS, M-CONV-EXIST, A-ANNO, A-DIMS, A-TTLB, A-SECT, M-ROBOT, M-ROBOT-ENV, M-INFEED, M-PALLET, S-GUARD, S-CURTAIN, S-ZONE, S-FOOTING, E-CLEAR, E-CTRL, N-DIMS, N-TEXT, N-TABLE, N-SECT
Text in the drawing:
PACK LINE 1
DISCH. C/L
PACK LINE 2
DISCH. C/L
PACK LINE 3
DISCH. C/L
1
2
B
A
12'-0" LIFT TRUCK AISLE AND EGRESS - KEEP CLEAR
12'-0" LIFT TRUCK AISLE AND EGRESS - KEEP CLEAR
TO STRETCH WRAPPER AND DOCK
PP-2
DATUM 0,0 - BRASS PIN, INSIDE FACE OF WEST WALL, SOUTH LIMIT OF BAY
N
2" GAS MAIN OVER
PP-2 SPACE
30 x 42 CLEAR
R1  NP-130
FOOTING
REAR SWING R34.25
PICK 1
PICK 2
PICK 3
ROW
FORMER
52 LONG
TUNNEL
COVER
36 LONG
1A
1B
2A
2B
3A
3B
TIER-SHEET
MAGAZINE
GATE G1
2 x 20
CONTROLS
HMI, RESET
WORKING
SPACE 42
ROBOT ZONE LIMIT (TYP.)
ROBOT C/L
STATION C/L
SAFETY LIGHT CURTAIN, TYP. 6 OPENINGS (CLEAR 52.3)
A
A
B
PALLETIZING CELL - PROPOSED PLAN
DRAWING X,Y = INCHES FROM THE PB-101 DATUM PIN. DO NOT SCALE PRINT. WORK FROM DIMENSIONS AND SCHEDULES.
2" GAS MAIN, B.O.P. 146 (AT Y = 262)
INFEED 1
INFEED 3
VG-1200
3A / 3B
PP-2 BEYOND
HIGHEST POINT OF ARM 137.0 (3,480 mm)
AISLE
SECTION A-A, LOOKING NORTH
STATION 3A LOAD SHOWN AT MAXIMUM CASE HEIGHT (HP-2012, 59.5 + TIER SHEETS). ARM SHOWN SCHEMATICALLY. F.F. EL. 7480'-0"
2" GAS MAIN, Y = 262, B.O.P. 146
INFEED 2
TUNNEL COVER
1B
LIGHT CURTAIN LC30
BEAMS 9.4 TO 86.6 A.F.F.
(240 TO 2,200 mm)
HIGHEST POINT OF ARM 137.0
AISLE
SECTION B-B, LOOKING WEST
THROUGH STATION 1B AND INFEED 2. DIVIDER SHOWN DASHED. 39.25 = CURTAIN TO PALLET; REQUIRED SAFETY DISTANCE 35.9 + 1.9 GRIPPER OVERHANG = 37.8
FOOTING 18 THICK
SET-OUT SCHEDULE 1 - ROBOT, STATIONS AND PICK POINTS (INCHES FROM DATUM 0,0)
POINT
DESCRIPTION
X (IN.)
Y (IN.)
REMARK
R1
Robot NP-130, axis 1 center
116.50
272.00
Base plate 35.4 sq., flush with floor
1A
Pallet station 1A, center (Pack Line 1)
31.00
210.00
40 in. face to south; x 11-51, y 186-234
1B
Pallet station 1B, center (Pack Line 1)
88.00
210.00
40 in. face to south; x 68-108, y 186-234
2A
Pallet station 2A, center (Pack Line 2)
145.00
210.00
40 in. face to south; x 125-165, y 186-234
2B
Pallet station 2B, center (Pack Line 2)
202.00
210.00
40 in. face to south; x 182-222, y 186-234
3A
Pallet station 3A, center (Pack Line 3)
198.00
261.00
40 in. face to east; x 174-222, y 241-281
3B
Pallet station 3B, center (Pack Line 3)
198.00
318.00
40 in. face to east; x 174-222, y 298-338
I1
Infeed 1 pick point (row center, Pack Line 1)
38.00
338.00
Infeed 96 long, south end at y = 312
I2
Infeed 2 pick point (row center, Pack Line 2)
94.00
338.00
Infeed 96 long, south end at y = 312
I3
Infeed 3 pick point (row center, Pack Line 3)
150.00
338.00
Infeed 96 long, south end at y = 312
M1
Tier-sheet magazine, center
189.00
370.00
44 (E-W) x 52 (N-S)
SET-OUT SCHEDULE 2 - GUARDS AND EQUIPMENT
MARK
ITEM
X (IN.)
Y (IN.)
P1-P5
Curtain posts, south
2.60 / 59.50 / 116.50 / 173.50 / 230.50
146.75
P6-P8
Curtain posts, east
261.25
232.50 / 289.50 / 346.50
D1-D3
Dividers, 55 high, 2 thick
59.50 / 116.50 / 173.50
149 to 234
D4
Divider, 55 high, 2 thick
174 to 259
289.50
F1
Mesh guard, 2.4 m (94.5)
230.50
149 to 232.50
F2
Mesh guard
230.50 to 259
232.50
F3
Mesh guard
232 to 259
346.50
F4
Mesh guard, gate G1 in it
232
346.50 to 408
G1
Gate, double leaf, interlocked
232
353 to 393
C1
Controls (size by supplier)
233 to 263
210 to 230
T1-T3
Infeed tunnel covers
as infeeds
372 to 408
FT1
Robot footing, 60 x 60 x 18 *
86.50 to 146.50
242 to 302
NOTES
1. Base drawing PB-101 Rev 2 (C. Green, 06/19/2026). Existing hand stations and old table removed first.
2. Set out from the brass datum pin. Robot and pick points +/- 1/4 in.; pallet stops +/- 1/2 in.
    Reach reserve at the farthest row is 1.9 in. - do not move R1, 1A or 2B without a new reach check.
3. Nothing stands in either 12-ft aisle. Outer edge of post flanges: y = 144.4 and x = 263.6.
4. Robot on the floor, no riser. Arm 137.0 + 5.9 clearance = 142.9, under gas main at 146.
    Finished base level not more than 1 in. above the floor.
5. * Footing: 18 thick, 4,000 psi (28 MPa) min., 8 x M24 anchors. 60 x 60 does not resist the 46 kN.m
    overturning moment by weight alone. Structural engineer to confirm dowels or plan size before the pour.
6. Pallet stops on the floor at the back of each station hold the 39.25 setback.
7. 6 in. or more clear on each side of every pallet to post, divider, guard or neighboring pallet.
8. Light curtains: lowest beam 240 mm, top beam 2,200 mm above floor. One per opening.
9. Dividers end at the back of the pallet. Arm clearance over 1B when setting 1A, and over 2A when
    setting 2B, to be proven in the Norrland simulation before the order is released.
10. PP-2: 30 wide x 42 deep working space stays outside the guard. Nothing stored there.
    Gate G1 is not opened while PP-2 is open.
11. Robot zone monitoring holds gripper and load inside the zone limit shown; each station and the
    magazine is a separate switched zone.
12. Not for construction until Norrland, Halvorsen, the structural engineer and the
    R15.06 risk assessment have cleared the points in the design report, section 9.
LEGEND
Robot and gripper
Maximum reach R126.4 (3,210 mm); rear swing R34.25 (870 mm)
Infeed conveyor, row former, magazine
Pallet station, arrow = truck entry
Posts, guards, dividers, gate, tunnel covers
Safety light curtain
Robot zone limit (safety-rated)
Electrical working space
Robot footing
Aisle limit
Gas main overhead
CERRO MONTOSO PUMICE COMPANY
PACKING BUILDING - PACK-OUT BAY
ROBOTIC PALLETIZING CELL, PACK LINES 1-3
PLAN, SECTIONS AND SET-OUT   -   QUESTA, NEW MEXICO
DWG PB-102  REV A
(NUMBER TO BE CONFIRMED)
JULY 2026 - FOR APPROVAL
DRAWN:                     CHECKED:                     APPROVED:
PRINT SCALE 1:40 ON ANSI D
UNITS: INCHES
```

## PB-102\_palletizing\_cell\_layout.pdf

[Open the file](output/PB-102_palletizing_cell_layout.pdf) · PDF, 1.1 MB

1 drawn or scanned page (1,163 KB).
