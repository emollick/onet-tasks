# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TM-3\_vehicle\_calculations.xlsx

[Open the file](output/TM-3_vehicle_calculations.xlsx) · Excel workbook, 147 KB

**Sheet: Summary**

| TM-3 inspection vehicle: margins against ES-210 Rev 6 |   |   |   |   |   |
|---|---|---|---|---|---|
| All values on this sheet are formulas. Change inputs on the Inputs sheet (blue on yellow) and the results here update. |   |   |   |   |   |
| ES-210 | Check | Required | Calculated | Result | Basis |
| 2.1 | Propulsion: traction / required force, lowest on the route | 2.0 or more | 1.6911 | BELOW: DEVIATION | Lowest drive friction 0.30; highest tether friction 0.40 |
| 2.2 | Drive rating: rated pull / required force | 1.25 or more | 1.6284 | PASS | Three track modules |
| 2.3 | Recovery: break load / highest recovery tension | 4.0 or more | 33.6057 | PASS | Dead vehicle, arms folded, PH-2 flooded, on a locked track |
| 2.4 | Winch: highest recovery tension (N) | 3,000 or less | 148.784 | PASS | HW-1700 rated line pull |
| 2.5 | Voltage at vehicle converter (V), load + 20 percent | 330 or more | 509.652 | PASS | 600 V supply, full reel, copper at 40 C |
| 2.5 | Surface voltage against tether rating (V) | 600 or less | 600 | PASS |   |
| 2.6 | Access: least clearance through MW-1 (mm) | 25 or more | 39.1145 | PASS | Access sheet, 3D |
| 2.7 | Trim: net weight / mass in air | 1.5% or less | 0.0079 | PASS | Set in a fresh-water tank |
| 3.2 | Tether reel (m): needed, and drum capacity | 1,520 to 1,620 | 1600 | PASS | Laid length + 5 percent + 35 m, to a stock reel |
| 4.3 | Track contact pressure (psi) | 50 or less | 5.7253 | PASS | SS-26-018 P5 |
| P1 | Time margin in the shutdown window (min) | 0 or more | 70.8133 | PASS | Reserve of the Authority not used |
| P2 | Axial scan spacing at outbound speed (mm) | 50 or less | 45 | PASS | Speed limit; trigger holds 47.5 mm |
| P4 | Location error along the pipe (ft) | 1.0 or less | 0.76 | PASS | Reset at each field joint |
| Capital | Purchased hardware (USD) | 285,000 or less | 284249 | PASS | Budget sheet (internal) |
| Where the traction factor is below 2.0 |   |   |   |   |   |
|   | First piece below 2.0 |   | TM3-114 |   |   |
|   | Length of main affected (ft) |   | 228 |   |   |
|   | Payout tension at which the tracks slip at GV-12 (N) |   | 254.065 |   |   |
|   | Payout tension that would give 2.0 at GV-12 (N) |   | 126.741 |   |   |
|   | Sensitivity at GV-12 | Required force (N) | Traction factor | Drive factor | Comment |
|   | Payout 150 N (design) | 478.984 | 1.6911 | 1.6284 | Low setting |
|   | Payout 180 N | 574.41 | 1.4101 | 1.3579 |   |
|   | Payout 190 N | 606.219 | 1.3362 | 1.2867 | Stop limit for the winch operator: drive factor still above 1.25 |
|   | Payout 220 N | 701.645 | 1.1544 | 1.1117 | Normal winch setting |
|   | Payout 150 N, breakaway friction (tether +0.02) | 507.404 | 1.5964 | 1.5372 | Restart after a joint hold |
|   | Payout 150 N, tether 3 g/m away from neutral | 507.448 | 1.5962 | 1.5371 | Acceptance limit for the delivered tether |
|   | Payout 150 N, mean friction values | 416.725 | 2.1705 | 1.8717 | For information; ES-210 3.1 does not allow the mean |
| Drag of the water is left out: the speed is below 0.3 m/s and the water is still (ES-210 item 3.3). |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = input. Black = formula. Source of each value is given. Three selections are drop-down lists. |   |   |   |
| Item | Value | Unit | Source or reason |
| SELECTION |   |   |   |
| Tether | TC-14 |   | Drop-down. AR-12 Tethers. |
| Arm set | RA-2 |   | Drop-down. AR-12 Propulsion. |
| Track module | DT-3 |   | Drop-down. AR-12 Propulsion. |
| RA-1 spring setting (used only if RA-1 is selected) | 1400 | N | 600 to 1,400 N, set before launch. |
| LOADS AND FRICTION |   |   |   |
| Payout tension at pipe side of manway guide | 150 | N | EQ-031: minimum for stable payout 150 N. Normal setting is 220 N. |
| Tether jacket friction (highest) | 0.4 |   | Coupon B maximum. |
| Drive urethane friction for traction (lowest) | 0.3 |   | Coupon B minimum. |
| Drive urethane friction for drag of a locked track (highest) | 0.37 |   | Coupon B maximum. |
| Gravity | 9.807 | m/s2 |   |
| Density of the job water | 997 | kg/m3 | Fresh water at 24 to 27 C, 310 mg/L dissolved solids (SS-26-018 s4). |
| Density of seawater used by the tether makers | 1025 | kg/m3 | AR-12 Tethers footnote. |
| ACCESS AND PIPE |   |   |   |
| Pipe clear inside diameter | 34.25 | in | C-102. |
| Manway clear bore | 22.5 | in | C-102. |
| Edge guard thickness, if fitted | 0 | mm | 0 = no guard. The optional guard is 5 mm. |
| Clearance required on all sides | 25 | mm | ES-210 item 2.6. |
| Vehicle overall length | 1050 | mm | Layout on drawing. Includes sonar heads and termination. |
| Front of vehicle to center of arm set | 655 | mm | Layout on drawing. |
| ELECTRICAL |   |   |   |
| Surface supply voltage | 600 | V DC | PS-600. |
| Converter shutdown voltage | 300 | V | VC-600. |
| Converter efficiency | 0.9 |   | VC-600. |
| Converter output rating | 2000 | W | VC-600. |
| Load increase for the check | 0.2 |   | ES-210 item 2.5. |
| Copper temperature | 40 | C | Assumed: part of the tether is on the drum, above water temperature. |
| SCANNING AND TIME |   |   |   |
| Number of PS-110 heads | 3 |   | Selected. |
| Time per 360 degree scan at 0.9 degree step | 1.5 | s | AR-12 PS-110. |
| Design axial spacing of scans | 47.5 | mm | SS-26-018 P2 limit is 50 mm. 5 percent held back. |
| Outbound speed | 0.09 | m/s | Selected. Must not exceed the scan-rate limit on the Time sheet. |
| Return speed | 0.18 | m/s | Selected. DT-3 maximum is 0.20 m/s. |
| Hold per field joint | 12 | s | SS-26-018 P3 minimum; CT-8 full sweep is 12 s. |
| Stop, line up and restart allowance per joint | 8 | s | Assumed. TM-1 overran by 2 hours on stops. |
| Half-speed length at each mitered bend | 1.5 | m | Keeps the scan spacing on the outside of the bend. |
| Turn-round at GV-12 | 5 | min | Assumed. |
| BUDGET |   |   |   |
| Approved capital for purchased hardware | 285000 | USD | K. Wagner, 9 March 2026. |
| Looked up from the selection | Value | Unit | Formula basis |
| Tether outside diameter | 24.5 | mm | AR-12 |
| Tether weight in seawater | -13 | g/m | AR-12 |
| Tether weight in the job water | 0.2002 | g/m | Seawater weight plus the buoyancy lost in fresh water |
| Tether minimum breaking load | 5000 | N | AR-12 |
| Power cores | 2 |   | AR-12 |
| Resistance per core, 20 C | 13.2 | ohm/km | AR-12 |
| Tether rated voltage | 600 | V DC | AR-12 |
| Preload per arm | 900 | N | AR-12 |
| Arms fold on power loss (1 = yes) | 1 |   | AR-12 |
| Rated pull per track module | 260 | N | AR-12 |
| Input power per track module | 150 | W | AR-12 |
| Maximum module speed | 0.2 | m/s | AR-12 |
| Stowed diameter | 380 | mm | AR-12 Propulsion footnote |
| Traction available, three tracks | 810 | N | Three arms x preload x lowest drive friction |
| Continuous rated pull, three tracks | 780 | N |   |
| Track pad area | 22800 | mm2 | AR-12 |

**Sheet: Register**

| Register data used by the look-ups (AR-12 issue 9) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tether | OD (mm) | Wt in seawater (g/m) | Power cores | Ohm/km per core, 20 C | Fiber | Rated V DC | Break load (kN) | Bend radius (mm) | Stock reel 1 (m) | Reel 2 (m) | Reel 3 (m) | USD/m | Drum capacity (m) | Lead (wk) |
| TC-07 | 13.5 | 42 | 2 | 33.3 | 2 | 600 | 2.2 | 140 | 1200 | 1600 | 2000 | 14.5 | 3900 | 9 |
| TC-11 | 24 | 0 | 4 | 13.2 | 4 | 600 | 6.2 | 260 | 1200 | 1600 | 2000 | 34 | 1690 | 12 |
| TC-14 | 24.5 | -13 | 2 | 13.2 | 4 | 600 | 5 | 260 | 1200 | 1600 | 2000 | 38 | 1620 | 14 |
| TC-19 | 21 | 165 | 4 | 5.21 | 2 | 600 | 15 | 300 | 800 | 1600 | 1600 | 29 | 2050 | 10 |
| TC-22 | 27 | -34 | 2 | 8.29 | 4 | 600 | 5.5 | 290 | 1200 | 1600 | 2000 | 41 | 1330 | 14 |
| Drum capacity from EQ-031. TC-07 uses the 14 mm row of the table. Reel 3 of TC-19 repeats 1600 because only two reels are stocked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arm set | Max preload per arm (N) | Min preload (N) | Folds on power loss (1 = yes) | Mass (kg) | Volume (L) | Power (W) | USD | Lead (wk) |   |   |   |   |   |   |
| RA-1 | 1400 | 600 | 0 | 17.5 | 7.8 | 60 | 44500 | 12 |   |   |   |   |   |   |
| RA-2 | 900 | 0 | 1 | 16 | 7.5 | 60 | 46000 | 12 |   |   |   |   |   |   |
| Track module | Rated pull (N) | Max speed (m/s) | Mass (kg) | Volume (L) | Power (W) | USD | Lead (wk) | Stowed dia. (mm) | Pad width (mm) | Pad length (mm) |   |   |   |   |
| DT-2 | 140 | 0.25 | 3.6 | 2 | 90 | 8900 | 8 | 380 |   |   |   |   |   |   |
| DT-3 | 260 | 0.2 | 5.4 | 2.9 | 150 | 12400 | 8 | 380 | 60 | 380 |   |   |   |   |
| DT-5 | 420 | 0.12 | 8.1 | 4 | 165 | 15900 | 10 | 420 | 70 | 380 |   |   |   |   |
| The register gives no pad size for DT-2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Friction**

| Friction values from TR-26-007 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sample | Load (N) | 1 | 2 | 3 | 4 | 5 | 6 | Min | Mean | Max |
| Coupon A (clean): tether jacket, PUR | 60 | 0.29 | 0.27 | 0.32 | 0.3 | 0.34 | 0.28 | 0.27 | 0.3 | 0.34 |
| Coupon A (clean): drive urethane | 450 | 0.47 | 0.44 | 0.52 | 0.49 | 0.46 | 0.5 | 0.44 | 0.48 | 0.52 |
| Coupon A (clean): UHMW-PE skid | 150 | 0.24 | 0.22 | 0.27 | 0.26 | 0.23 | 0.25 | 0.22 | 0.245 | 0.27 |
| Coupon B (TM-1 service): tether jacket, PUR | 60 | 0.34 | 0.31 | 0.37 | 0.4 | 0.33 | 0.36 | 0.31 | 0.3517 | 0.4 |
| Coupon B (TM-1 service): drive urethane | 450 | 0.33 | 0.3 | 0.36 | 0.31 | 0.37 | 0.34 | 0.3 | 0.335 | 0.37 |
| Coupon B (TM-1 service): UHMW-PE skid | 150 | 0.21 | 0.18 | 0.25 | 0.28 | 0.22 | 0.24 | 0.18 | 0.23 | 0.28 |
| Coupon B is used for the design: it carries the film and sediment SS-26-018 says to expect. ES-210 item 3.1: least favorable measured value, not the mean. |   |   |   |   |   |   |   |   |   |   |
| Traction uses the coupon B minimum. Tether drag, skid drag and locked-track drag use the coupon B maximum. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Route**

| Route: tension, traction and recovery at every pipe piece |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Outbound: the tether is at rest in the pipe behind the vehicle, so tension at the vehicle builds from the payout tension by weight friction in each piece and by exp(friction x angle) at each bend. Recovery runs the same sum the other way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Mark | Station, upstream end (ft) | Laid length (ft) | Invert, upstream end (ft) | Horiz. bend (deg) | Vert. bend (deg) | Laid length (m) | Laid distance at end (ft) | Rise (m) | Total bend so far (deg) | Tether friction (N) | Tether lift (N) | Tether tension at vehicle (N) | Vehicle weight on slope (N) | Required force (N) |
| 1 | TM3-001 | 0 | 40 | -6 | 0 | 0 | 12.192 | 40 | 0 | 0 | 0.0096 | 0 | 150.01 | 0 | 150.01 |
| 2 | TM3-002 | 40 | 20 | -6 | 0 | 0 | 6.096 | 60 | 0 | 0 | 0.0048 | 0 | 150.014 | 0 | 150.014 |
| 3 | TM3-003 | 60 | 24 | -6 | 0 | 30 | 7.3152 | 84 | -3.6576 | 30 | 0.005 | -0.0072 | 184.964 | 0 | 184.964 |
| 4 | TM3-004 | 80.78 | 40 | -18 | 0 | 0 | 12.192 | 124 | -6.096 | 30 | 0.0083 | -0.012 | 184.96 | 0 | 184.96 |
| 5 | TM3-005 | 115.43 | 20 | -38 | 0 | 0 | 6.096 | 144 | -3.048 | 30 | 0.0041 | -0.006 | 184.958 | 0 | 184.958 |
| 6 | TM3-006 | 132.75 | 40 | -48 | 0 | 30 | 12.192 | 184 | 0 | 60 | 0.0096 | 0 | 228.06 | 0 | 228.06 |
| 7 | TM3-007 | 172.75 | 16 | -48 | 0 | 0 | 4.8768 | 200 | 0 | 60 | 0.0038 | 0 | 228.064 | 0 | 228.064 |
| 8 | TM3-008 | 188.75 | 40 | -48 | 0 | 0 | 12.192 | 240 | 0 | 60 | 0.0096 | 0 | 228.074 | 0 | 228.074 |
| 9 | TM3-009 | 228.75 | 40 | -48 | 0 | 0 | 12.192 | 280 | 0 | 60 | 0.0096 | 0 | 228.083 | 0 | 228.083 |
| 10 | TM3-010 | 268.75 | 40 | -48 | 0 | 0 | 12.192 | 320 | 0 | 60 | 0.0096 | 0 | 228.093 | 0 | 228.093 |
| 11 | TM3-011 | 308.75 | 40 | -48 | 0 | 0 | 12.192 | 360 | 0 | 60 | 0.0096 | 0 | 228.102 | 0 | 228.102 |
| 12 | TM3-012 | 348.75 | 40 | -48 | 0 | 0 | 12.192 | 400 | 0 | 60 | 0.0096 | 0 | 228.112 | 0 | 228.112 |
| 13 | TM3-013 | 388.75 | 40 | -48 | 0 | 0 | 12.192 | 440 | 0 | 60 | 0.0096 | 0 | 228.122 | 0 | 228.122 |
| 14 | TM3-014 | 428.75 | 40 | -48 | 0 | 0 | 12.192 | 480 | 0 | 60 | 0.0096 | 0 | 228.131 | 0 | 228.131 |
| 15 | TM3-015 | 468.75 | 40 | -48 | 0 | 0 | 12.192 | 520 | 0 | 60 | 0.0096 | 0 | 228.141 | 0 | 228.141 |
| 16 | TM3-016 | 508.75 | 40 | -48 | 0 | 0 | 12.192 | 560 | 0 | 60 | 0.0096 | 0 | 228.15 | 0 | 228.15 |
| 17 | TM3-017 | 548.75 | 40 | -48 | 0 | 0 | 12.192 | 600 | 0 | 60 | 0.0096 | 0 | 228.16 | 0 | 228.16 |
| 18 | TM3-018 | 588.75 | 40 | -48 | 0 | 0 | 12.192 | 640 | 0 | 60 | 0.0096 | 0 | 228.169 | 0 | 228.169 |
| 19 | TM3-019 | 628.75 | 40 | -48 | 0 | 0 | 12.192 | 680 | 0 | 60 | 0.0096 | 0 | 228.179 | 0 | 228.179 |
| 20 | TM3-020 | 668.75 | 40 | -48 | 0 | 0 | 12.192 | 720 | 0 | 60 | 0.0096 | 0 | 228.189 | 0 | 228.189 |
| 21 | TM3-021 | 708.75 | 40 | -48 | 0 | 0 | 12.192 | 760 | 0 | 60 | 0.0096 | 0 | 228.198 | 0 | 228.198 |
| 22 | TM3-022 | 748.75 | 40 | -48 | 0 | 0 | 12.192 | 800 | 0 | 60 | 0.0096 | 0 | 228.208 | 0 | 228.208 |
| 23 | TM3-023 | 788.75 | 40 | -48 | 0 | 0 | 12.192 | 840 | 0 | 60 | 0.0096 | 0 | 228.217 | 0 | 228.217 |
| 24 | TM3-024 | 828.75 | 40 | -48 | 0 | 0 | 12.192 | 880 | 0 | 60 | 0.0096 | 0 | 228.227 | 0 | 228.227 |
| 25 | TM3-025 | 868.75 | 40 | -48 | 0 | 0 | 12.192 | 920 | 0 | 60 | 0.0096 | 0 | 228.237 | 0 | 228.237 |
| 26 | TM3-026 | 908.75 | 40 | -48 | 0 | 0 | 12.192 | 960 | 0 | 60 | 0.0096 | 0 | 228.246 | 0 | 228.246 |
| 27 | TM3-027 | 948.75 | 40 | -48 | 0 | 0 | 12.192 | 1000 | 0 | 60 | 0.0096 | 0 | 228.256 | 0 | 228.256 |
| 28 | TM3-028 | 988.75 | 40 | -48 | 0 | 0 | 12.192 | 1040 | 0 | 60 | 0.0096 | 0 | 228.265 | 0 | 228.265 |
| 29 | TM3-029 | 1028.75 | 40 | -48 | 0 | 0 | 12.192 | 1080 | 0 | 60 | 0.0096 | 0 | 228.275 | 0 | 228.275 |
| 30 | TM3-030 | 1068.75 | 40 | -48 | 0 | 0 | 12.192 | 1120 | 0 | 60 | 0.0096 | 0 | 228.284 | 0 | 228.284 |
| 31 | TM3-031 | 1108.75 | 40 | -48 | 0 | 0 | 12.192 | 1160 | 0 | 60 | 0.0096 | 0 | 228.294 | 0 | 228.294 |
| 32 | TM3-032 | 1148.75 | 40 | -48 | 0 | 0 | 12.192 | 1200 | 0 | 60 | 0.0096 | 0 | 228.304 | 0 | 228.304 |
| 33 | TM3-033 | 1188.75 | 40 | -48 | 1.35 | 0 | 12.192 | 1240 | 0 | 61.35 | 0.0096 | 0 | 230.475 | 0 | 230.475 |
| 34 | TM3-034 | 1228.75 | 40 | -48 | 1.3 | 0 | 12.192 | 1280 | 0 | 62.65 | 0.0096 | 0 | 232.586 | 0 | 232.586 |
| 35 | TM3-035 | 1268.75 | 40 | -48 | 1.2 | 0 | 12.192 | 1320 | 0 | 63.85 | 0.0096 | 0 | 234.552 | 0 | 234.552 |
| 36 | TM3-036 | 1308.75 | 40 | -48 | 1.25 | 0 | 12.192 | 1360 | 0 | 65.1 | 0.0096 | 0 | 236.618 | 0 | 236.618 |
| 37 | TM3-037 | 1348.75 | 40 | -48 | 1.1 | 0 | 12.192 | 1400 | 0 | 66.2 | 0.0096 | 0 | 238.451 | 0 | 238.451 |
| 38 | TM3-038 | 1388.75 | 40 | -48 | 1.2 | 0 | 12.192 | 1440 | 0 | 67.4 | 0.0096 | 0 | 240.467 | 0 | 240.467 |
| 39 | TM3-039 | 1428.75 | 40 | -48 | 1.2 | 0 | 12.192 | 1480 | 0 | 68.6 | 0.0096 | 0 | 242.499 | 0 | 242.499 |
| 40 | TM3-040 | 1468.75 | 40 | -48 | 1.25 | 0 | 12.192 | 1520 | 0 | 69.85 | 0.0096 | 0 | 244.634 | 0 | 244.634 |
| 41 | TM3-041 | 1508.75 | 40 | -48 | 1.25 | 0 | 12.192 | 1560 | 0 | 71.1 | 0.0096 | 0 | 246.788 | 0 | 246.788 |
| 42 | TM3-042 | 1548.75 | 40 | -48 | 1.15 | 0 | 12.192 | 1600 | 0 | 72.25 | 0.0096 | 0 | 248.787 | 0 | 248.787 |
| 43 | TM3-043 | 1588.75 | 40 | -48 | 1.2 | 0 | 12.192 | 1640 | 0 | 73.45 | 0.0096 | 0 | 250.889 | 0 | 250.889 |
| 44 | TM3-044 | 1628.75 | 40 | -48 | 1.35 | 0 | 12.192 | 1680 | 0 | 74.8 | 0.0096 | 0 | 253.275 | 0 | 253.275 |
| 45 | TM3-045 | 1668.75 | 40 | -48 | 1.25 | 0 | 12.192 | 1720 | 0 | 76.05 | 0.0096 | 0 | 255.504 | 0 | 255.504 |
| 46 | TM3-046 | 1708.75 | 40 | -48 | 1.25 | 0 | 12.192 | 1760 | 0 | 77.3 | 0.0096 | 0 | 257.753 | 0 | 257.753 |
| 47 | TM3-047 | 1748.75 | 40 | -48 | 1.15 | 0 | 12.192 | 1800 | 0 | 78.45 | 0.0096 | 0 | 259.841 | 0 | 259.841 |
| 48 | TM3-048 | 1788.75 | 40 | -48 | 1.1 | 0 | 12.192 | 1840 | 0 | 79.55 | 0.0096 | 0 | 261.853 | 0 | 261.853 |
| 49 | TM3-049 | 1828.75 | 40 | -48 | 1.2 | 0 | 12.192 | 1880 | 0 | 80.75 | 0.0096 | 0 | 264.066 | 0 | 264.066 |
| 50 | TM3-050 | 1868.75 | 40 | -48 | 1.05 | 0 | 12.192 | 1920 | 0 | 81.8 | 0.0096 | 0 | 266.018 | 0 | 266.018 |
| 51 | TM3-051 | 1908.75 | 40 | -48 | 1.2 | 0 | 12.192 | 1960 | 0 | 83 | 0.0096 | 0 | 268.266 | 0 | 268.266 |
| 52 | TM3-052 | 1948.75 | 40 | -48 | 1.25 | 0 | 12.192 | 2000 | 0 | 84.25 | 0.0096 | 0 | 270.627 | 0 | 270.627 |
| 53 | TM3-053 | 1988.75 | 40 | -48 | 1.05 | 0 | 12.192 | 2040 | 0 | 85.3 | 0.0096 | 0 | 272.627 | 0 | 272.627 |
| 54 | TM3-054 | 2028.75 | 40 | -48 | 1.15 | 0 | 12.192 | 2080 | 0 | 86.45 | 0.0096 | 0 | 274.834 | 0 | 274.834 |
| 55 | TM3-055 | 2068.75 | 40 | -48 | 1.25 | 0 | 12.192 | 2120 | 0 | 87.7 | 0.0096 | 0 | 277.253 | 0 | 277.253 |
| 56 | TM3-056 | 2108.75 | 40 | -48 | 1.1 | 0 | 12.192 | 2160 | 0 | 88.8 | 0.0096 | 0 | 279.4 | 0 | 279.4 |
| 57 | TM3-057 | 2148.75 | 40 | -48 | 1.25 | 0 | 12.192 | 2200 | 0 | 90.05 | 0.0096 | 0 | 281.858 | 0 | 281.858 |

… (66 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Selection**

| Comparison of the alternatives at the farthest point (GV-12) |   |   |   |   |   |
|---|---|---|---|---|---|
| Every column uses the same route, friction values and payout tension as the Inputs sheet. Route sum at the end of piece 120. |   |   |   |   |   |
| A. Tethers |   |   |   |   |   |
|   | TC-07 | TC-11 | TC-14 | TC-19 | TC-22 |
| Weight in job water (g/m) | 46.0079 | 12.6669 | 0.2002 | 174.698 | -17.9685 |
| Tether order length, calculated (m) | 1520 | 1520 | 1520 | 1520 | 1520 |
| Stock reel (m) | 1600 | 1600 | 1600 | 1600 | 1600 |
| Drum capacity (m) | 3900 | 1690 | 1620 | 2050 | 1330 |
| Fits the drum | PASS | PASS | PASS | PASS | FAIL |
| Required force at GV-12 (N) | 903.291 | 594.461 | 478.984 | 2095.32 | 650.088 |
| Traction factor, selected arms | 0.8967 | 1.3626 | 1.6911 | 0.3866 | 1.246 |
| Loop resistance, hot (ohm) | 114.936 | 22.78 | 45.5601 | 8.9912 | 28.6131 |
| Voltage at converter (V) | 0 | 558.799 | 509.652 | 584.452 | 547.147 |
| Voltage check (330 V) | FAIL | PASS | PASS | PASS | PASS |
| Break load (N) | 2200 | 6200 | 5000 | 15000 | 5500 |
| Reel price (USD) | 23200 | 54400 | 60800 | 46400 | 65600 |
| Reel for the selected tether (m) | 1600 |   |   |   |   |
| Drum capacity for it (m) | 1620 |   |   |   |   |
| B. Propulsion |   |   |   |   |   |
|   | RA-2 (900 N) | RA-1 at 1,400 N | RA-1 at 600 N | RA-1 set to just reach 2.0 | CR-4, 8 slabs, level |
| Force normal to the lining (N) | 2700 | 4200 | 1800 | 3193.23 | 1377.74 |
| Traction at lowest friction (N) | 810 | 1260 | 540 | 957.968 | 413.321 |
| Required force at GV-12 (N) | 478.984 | 478.984 | 478.984 | 478.984 | 478.984 |
| Traction factor (2.0 wanted) | 1.6911 | 2.6306 | 1.1274 | 2 | 0.8629 |
| Drag if power is lost (N) | 46.1074 | 1554 | 666 | 1181.49 | 509.762 |
| Recovery tension at manway (N) | 148.784 | 4945.19 | 2120.58 | 3760.3 | 1623.61 |
| Recovery: break load factor (4.0) | 33.6057 | 1.0111 | 2.3578 | 1.3297 | 3.0796 |
| Recovery: winch rated 3,000 N | PASS | FAIL | PASS | FAIL | PASS |
| No RA-1 spring setting works: at 600 N it has too little traction; at the setting that reaches 2.0 the locked tracks cannot be recovered within the winch rating or the 4.0 factor. |   |   |   |   |   |
| C. CR-4 crawler on the slopes |   |   |   |   |   |
|   | Value | Unit |   |   |   |
| CR-4 mass (kg) | 62 | kg |   |   |   |
| CR-4 volume (L) | 31 | L |   |   |   |
| Ballast slabs | 8 |   |   |   |   |
| Slab mass (kg) | 15 | kg |   |   |   |
| Slab volume (L) | 1.33 | L |   |   |   |
| Net weight in job water | 140.485 | kg |   |   |   |
| Friction needed to stand on the 18 degree slope | 0.3249 |   |   |   |   |
| Friction needed to stand on the 30 degree slope | 0.5774 |   |   |   |   |
| Lowest measured drive friction | 0.3 |   |   |   |   |
| Weight down the 30 degree slope | 688.868 | N |   |   |   |
| Traction on the 30 degree slope | 357.946 | N |   |   |   |
| CR-4 cannot climb the 18 degree east slope even with no tether: adding ballast raises traction and slope load in the same ratio. |   |   |   |   |   |
| D. Adding thrusters to the selected vehicle |   |   |   |   |   |
| Number of TH-2 thrusters (110 N, 620 W) | 0 | 1 | 2 |   |   |
| Traction plus thrust (N) | 810 | 920 | 1030 |   |   |
| Factor at GV-12 | 1.6911 | 1.9207 | 2.1504 |   |   |
| Load + 20 percent (W) | 909.6 | 1653.6 | 2397.6 |   |   |
| Voltage at converter (V) | 509.652 | 379.316 | 0 |   |   |
| Converter 2 kW | PASS | PASS | FAIL |   |   |
| Extra cost (USD) | 0 | 7800 | 15600 |   |   |
| Voltage 0 = the line cannot deliver the load. Thruster wash would also lift the invert sediment in front of the camera. |   |   |   |   |   |

**Sheet: Recovery**

| Recovery cases |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Case (vehicle unpowered at GV-12) | Vehicle drag (N) | Tension at manway (N) | Break load factor | Winch rated 3,000 N | ES-210 | Comment |
| 1. Design case: arms folded, PH-2 flooded, resting on a locked track | 46.1074 | 148.784 | 33.6057 | PASS | PASS | Worst credible failure. Highest of all route positions is in the Summary. |
| 2. As 1, one or two arms stuck out | 46.1074 | 148.784 | 33.6057 | PASS | PASS | Two arms out and one folded do not span the bore (below), so there is no preload. Drag is as case 1. |
| 3. All three arms stuck out at full preload and drives dead | 1045.11 | 3326.47 | 1.5031 | FAIL | FAIL | Not taken as credible: needs three jams plus loss of drive. Shown so the limit is known. |
| Do two stuck arms span the bore? |   |   |   |   |   |   |
| Radius of a working track (bore / 2) | 434.975 | mm |   |   |   |   |
| Radius of a folded track | 190 | mm |   |   |   |   |
| Side between the two stuck tracks | 753.399 | mm |   |   |   |   |
| Side from stuck to folded track | 554.931 | mm |   |   |   |   |
| Radius of the circle through all three | 377.863 | mm | Smaller than the pipe radius, so the three tracks cannot be wedged |   |   |   |
| Trip setting on recovery |   |   |   |   |   |   |
| Winch recovery trip to be set | 1200 | N | Keeps the 4.0 factor whatever the vehicle does. The trip is adjustable from 500 to 3,300 N |   |   |   |
| Pull that reaches the vehicle at GV-12 at that trip | 376.588 | N |   |   |   |   |

**Sheet: Electrical**

| Electrical check (ES-210 item 2.5) |   |   |   |   |
|---|---|---|---|---|
| Load at 48 V | Qty | W each | W | Note |
| Track modules | 3 | 150 | 450 | At rated pull. The real pull is lower. |
| Arm set | 1 | 60 | 60 |   |
| PS-110 heads | 3 | 18 | 54 |   |
| CT-8 camera | 1 | 24 | 24 |   |
| LT-4 lights | 2 | 45 | 90 |   |
| MC-1 tilt sensor | 1 | 2 | 2 |   |
| OD-1 odometer | 1 | 3 | 3 |   |
| PH-2 electronics | 1 | 75 | 75 |   |
| Estimated load |   |   | 758 |   |
| Load with increase | 909.6 | W |   | ES-210 item 2.5: estimated load + 20 percent |
| Converter rating used | 0.4548 |   |   | VC-600, 2 kW |
| Power into the converter | 1010.67 | W |   |   |
| Tether length energized (full reel) | 1600 | m |   | Set by the Selection sheet |
| Loop resistance, hot | 45.5601 | ohm |   | Out and back; parallel pairs where there are four cores |
| Most power the line can deliver | 1975.41 | W |   |   |
| Voltage at the converter | 509.652 | V |   | 0 means the line cannot carry the load |
| Voltage required | 330 | V |   | 10 percent above shutdown |
| Voltage margin above shutdown | 0.6988 |   |   |   |
| Line current | 1.9831 | A |   | Slip ring is rated 10 A, 600 V DC |
| Surface power | 1189.83 | W |   | PS-600 is rated 4 kW |

**Sheet: Access**

| Passage through MW-1 (ES-210 item 2.6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method: at each tilt the vehicle touches the near edge of the neck (N), the far wall of the neck (top end) and the pipe floor (bottom end), each held off by the clearance. The length between is the longest rigid body that passes at that tilt. 3D: checked at 11 offsets y across the body. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bore radius |   |   | 434.975 | mm |   |   |   |   |   |   |   |   |   |   |   |
| Neck radius |   |   | 285.75 | mm |   |   |   |   |   |   |   |   |   |   |   |
| Longest body that keeps the clearance |   |   | 1122.3 | mm | Limit for the selected stowed diameter |   |   |   |   |   |   |   |   |   |   |
| Tilt at which it is tightest |   |   | 55 | deg |   |   |   |   |   |   |   |   |   |   |   |
| Longest body at clearance + 20 mm |   |   | 1019.85 | mm |   |   |   |   |   |   |   |   |   |   |   |
| Vehicle overall length |   |   | 1050 | mm |   |   |   |   |   |   |   |   |   |   |   |
| Least clearance of the vehicle |   |   | 39.1145 | mm | Interpolated between cases A and B |   |   |   |   |   |   |   |   |   |   |
| Nose clearance in the 30 degree miter |   |   | 37.9302 | mm | Taken as the front of the track pads (190 mm ahead of arm center) reaches the miter |   |   |   |   |   |   |   |   |   |   |
| Bore on the 30 degree miter plane |   |   | 900.639 | mm | Arm reach is 380 to 920 mm |   |   |   |   |   |   |   |   |   |   |
| Half angle of a manway opening, seen from the axis |   |   | 41.0665 | deg | Tracks sit 60 degrees from the crown, so they clear the MW-1 and MW-2 openings |   |   |   |   |   |   |   |   |   |   |
| Case A |   |   | 25 |   |   |   |   |   |   |   |   |   |   |   |   |
| Tilt (deg) | N | Top | Bottom | Length | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| y fraction |   |   |   |   | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
| 35 | 305.21 | -392.497 | 879.307 | 1271.8 | 305.21 | 305.388 | 305.942 | 306.944 | 308.527 | 310.921 | 314.528 | 320.087 | 329.153 | 345.999 | 417.702 |
| 36 | 304.862 | -400.138 | 855.585 | 1255.72 | 304.862 | 305.033 | 305.569 | 306.54 | 308.077 | 310.411 | 313.941 | 319.402 | 328.346 | 345.038 | 416.544 |
| 37 | 304.355 | -407.93 | 832.985 | 1240.91 | 304.355 | 304.521 | 305.039 | 305.98 | 307.474 | 309.75 | 313.206 | 318.574 | 327.4 | 343.944 | 415.26 |
| 38 | 303.69 | -415.874 | 811.427 | 1227.3 | 303.69 | 303.85 | 304.352 | 305.264 | 306.717 | 308.938 | 312.323 | 317.601 | 326.315 | 342.716 | 413.848 |
| 39 | 302.867 | -423.927 | 790.836 | 1214.76 | 302.867 | 303.022 | 303.508 | 304.392 | 305.806 | 307.975 | 311.292 | 316.485 | 325.091 | 341.356 | 412.311 |
| 40 | 301.887 | -431.9 | 771.149 | 1203.05 | 301.887 | 302.036 | 302.507 | 303.366 | 304.743 | 306.862 | 310.114 | 315.225 | 323.728 | 339.863 | 410.648 |
| 41 | 300.749 | -440.033 | 752.307 | 1192.34 | 300.749 | 300.894 | 301.35 | 302.184 | 303.526 | 305.598 | 308.789 | 313.823 | 322.228 | 338.238 | 408.86 |
| 42 | 299.454 | -448.23 | 734.258 | 1182.49 | 299.454 | 299.594 | 300.037 | 300.848 | 302.157 | 304.184 | 307.318 | 312.279 | 320.591 | 336.481 | 406.947 |
| 43 | 298.002 | -456.476 | 716.955 | 1173.43 | 298.002 | 298.138 | 298.568 | 299.358 | 300.636 | 302.621 | 305.701 | 310.592 | 318.816 | 334.593 | 404.911 |
| 44 | 296.394 | -464.807 | 700.356 | 1165.16 | 296.394 | 296.526 | 296.944 | 297.714 | 298.963 | 300.91 | 303.938 | 308.764 | 316.905 | 332.575 | 402.751 |
| 45 | 294.63 | -473.219 | 684.422 | 1157.64 | 294.63 | 294.759 | 295.166 | 295.918 | 297.139 | 299.05 | 302.031 | 306.796 | 314.858 | 330.427 | 400.469 |
| 46 | 292.71 | -481.692 | 669.119 | 1150.81 | 292.71 | 292.836 | 293.234 | 293.968 | 295.165 | 297.041 | 299.979 | 304.687 | 312.676 | 328.149 | 398.064 |
| 47 | 290.637 | -490.252 | 654.415 | 1144.67 | 290.637 | 290.759 | 291.148 | 291.867 | 293.041 | 294.886 | 297.783 | 302.438 | 310.36 | 325.744 | 395.538 |
| 48 | 288.409 | -498.979 | 640.283 | 1139.26 | 288.409 | 288.529 | 288.909 | 289.614 | 290.767 | 292.584 | 295.444 | 300.051 | 307.909 | 323.21 | 392.892 |
| 49 | 286.027 | -507.916 | 626.698 | 1134.61 | 286.027 | 286.145 | 286.518 | 287.21 | 288.345 | 290.137 | 292.963 | 297.526 | 305.326 | 320.549 | 390.126 |
| 50 | 283.494 | -517.077 | 613.635 | 1130.71 | 283.494 | 283.609 | 283.976 | 284.656 | 285.775 | 287.544 | 290.34 | 294.863 | 302.61 | 317.763 | 387.241 |
| 51 | 280.808 | -526.475 | 601.074 | 1127.55 | 280.808 | 280.922 | 281.282 | 281.954 | 283.058 | 284.807 | 287.576 | 292.063 | 299.763 | 314.851 | 384.239 |
| 52 | 277.971 | -536.126 | 588.997 | 1125.12 | 277.971 | 278.084 | 278.44 | 279.103 | 280.194 | 281.927 | 284.672 | 289.128 | 296.785 | 311.814 | 381.119 |
| 53 | 274.985 | -546.051 | 577.385 | 1123.44 | 274.985 | 275.095 | 275.448 | 276.104 | 277.186 | 278.904 | 281.629 | 286.058 | 293.677 | 308.654 | 377.883 |
| 54 | 271.849 | -556.269 | 566.223 | 1122.49 | 271.849 | 271.958 | 272.308 | 272.959 | 274.033 | 275.739 | 278.448 | 282.854 | 290.441 | 305.371 | 374.532 |
| 55 | 268.564 | -566.805 | 555.498 | 1122.3 | 268.564 | 268.673 | 269.021 | 269.668 | 270.736 | 272.434 | 275.13 | 279.517 | 287.077 | 301.967 | 371.067 |
| 56 | 265.132 | -577.685 | 545.197 | 1122.88 | 265.132 | 265.241 | 265.587 | 266.233 | 267.297 | 268.989 | 271.676 | 276.048 | 283.586 | 298.442 | 367.489 |
| 57 | 261.555 | -588.942 | 535.307 | 1124.25 | 261.555 | 261.663 | 262.009 | 262.654 | 263.716 | 265.405 | 268.086 | 272.449 | 279.969 | 294.798 | 363.799 |
| 58 | 257.831 | -600.609 | 525.819 | 1126.43 | 257.831 | 257.94 | 258.287 | 258.932 | 259.995 | 261.683 | 264.363 | 268.719 | 276.228 | 291.036 | 359.998 |
| 59 | 253.964 | -612.728 | 516.724 | 1129.45 | 253.964 | 254.074 | 254.422 | 255.069 | 256.135 | 257.826 | 260.506 | 264.861 | 272.364 | 287.156 | 356.088 |
| 60 | 249.954 | -625.344 | 508.013 | 1133.36 | 249.954 | 250.065 | 250.415 | 251.066 | 252.137 | 253.833 | 256.518 | 260.876 | 268.377 | 283.16 | 352.069 |
| 61 | 245.803 | -638.511 | 499.678 | 1138.19 | 245.803 | 245.914 | 246.268 | 246.924 | 248.002 | 249.706 | 252.399 | 256.764 | 264.269 | 279.049 | 347.942 |
| 62 | 241.511 | -652.289 | 491.714 | 1144 | 241.511 | 241.624 | 241.981 | 242.645 | 243.731 | 245.446 | 248.151 | 252.527 | 260.042 | 274.825 | 343.71 |
| 63 | 237.08 | -666.75 | 484.089 | 1150.84 | 237.08 | 237.194 | 237.557 | 238.229 | 239.326 | 241.054 | 243.774 | 248.167 | 255.696 | 270.489 | 339.373 |
| 64 | 232.511 | -681.976 | 476.703 | 1158.68 | 232.511 | 232.627 | 232.996 | 233.678 | 234.788 | 236.533 | 239.272 | 243.684 | 251.232 | 266.041 | 334.933 |
| 65 | 227.806 | -698.062 | 469.543 | 1167.6 | 227.806 | 227.925 | 228.3 | 228.993 | 230.119 | 231.883 | 234.644 | 239.08 | 246.653 | 261.485 | 330.391 |
| 66 | 222.966 | -715.121 | 462.57 | 1177.69 | 222.966 | 223.087 | 223.471 | 224.176 | 225.32 | 227.105 | 229.892 | 234.357 | 241.96 | 256.82 | 325.748 |
| 67 | 217.993 | -733.285 | 455.828 | 1189.11 | 217.993 | 218.117 | 218.509 | 219.228 | 220.392 | 222.202 | 225.018 | 229.515 | 237.153 | 252.048 | 321.006 |
| 68 | 212.887 | -752.712 | 449.334 | 1202.05 | 212.887 | 213.015 | 213.416 | 214.151 | 215.336 | 217.174 | 220.022 | 224.557 | 232.235 | 247.17 | 316.166 |
| 69 | 207.652 | -773.588 | 443.017 | 1216.61 | 207.652 | 207.783 | 208.194 | 208.947 | 210.155 | 212.023 | 214.908 | 219.484 | 227.207 | 242.189 | 311.229 |
| 70 | 202.287 | -796.141 | 436.931 | 1233.07 | 202.287 | 202.422 | 202.845 | 203.616 | 204.85 | 206.751 | 209.675 | 214.297 | 222.07 | 237.106 | 306.198 |
| 71 | 196.796 | -820.644 | 431.189 | 1251.83 | 196.796 | 196.935 | 197.37 | 198.161 | 199.423 | 201.359 | 204.326 | 208.998 | 216.827 | 231.922 | 301.074 |
| 72 | 191.179 | -847.433 | 425.428 | 1272.86 | 191.179 | 191.322 | 191.77 | 192.582 | 193.875 | 195.85 | 198.863 | 203.588 | 211.478 | 226.639 | 295.858 |
| 73 | 185.439 | -876.924 | 419.995 | 1296.92 | 185.439 | 185.586 | 186.048 | 186.883 | 188.208 | 190.223 | 193.286 | 198.07 | 206.025 | 221.258 | 290.552 |
| 74 | 179.576 | -909.636 | 414.904 | 1324.54 | 179.576 | 179.728 | 180.205 | 181.065 | 182.423 | 184.482 | 187.599 | 192.445 | 200.471 | 215.781 | 285.157 |
| 75 | 173.593 | -946.229 | 410.077 | 1356.31 | 173.593 | 173.751 | 174.243 | 175.128 | 176.523 | 178.629 | 181.802 | 186.714 | 194.816 | 210.21 | 279.676 |
| Case B |   |   | 45 |   |   |   |   |   |   |   |   |   |   |   |   |
| Tilt (deg) | N | Top | Bottom | Length | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| y fraction |   |   |   |   | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
| 35 | 285.21 | -347.8 | 815.875 | 1163.67 | 285.21 | 285.312 | 285.64 | 286.257 | 287.288 | 288.95 | 291.628 | 296.041 | 303.743 | 319.132 | 393.079 |

… (40 more rows and more columns in the original file)

**Sheet: Mass**

| Mass, displacement, trim and balance (ES-210 item 2.7) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| x is measured from the front of the vehicle. Net = mass - density x volume. Positions are from the drawing. Foam volumes are inputs, chosen to bring net weight and moment near zero. |   |   |   |   |   |   |   |   |
| Item | Qty | Mass each (kg) | Volume each (L) | x (mm) | Mass (kg) | Volume (L) | Net in job water (kg) | Note |
| Arm set | 1 | 16 | 7.5 | 655 | 16 | 7.5 | 8.5225 | From the selection |
| Track modules | 3 | 5.4 | 2.9 | 655 | 16.2 | 8.7 | 7.5261 | From the selection |
| PH-2 electronics housing | 1 | 13 | 18.5 | 655 | 13 | 18.5 | -5.4445 | Inside the 220 mm bore of the arm set |
| VC-600 converter | 1 | 1.4 | 0 | 655 | 1.4 | 0 | 1.4 | Inside PH-2 |
| MC-1 tilt sensor | 1 | 0.2 | 0 | 655 | 0.2 | 0 | 0.2 | Inside PH-2. Tilt only; compass not used |
| PS-110 head A | 1 | 3.1 | 1.5 | 66 | 3.1 | 1.5 | 1.6045 | Scan plane at x = 20 |
| PS-110 head B | 1 | 3.1 | 1.5 | 164 | 3.1 | 1.5 | 1.6045 | Scan plane at x = 210 |
| PS-110 head C | 1 | 3.1 | 1.5 | 304 | 3.1 | 1.5 | 1.6045 | Scan plane at x = 257.5 |
| CT-8 camera | 1 | 2.9 | 1.6 | 100 | 2.9 | 1.6 | 1.3048 |   |
| LT-4 lights | 2 | 0.6 | 0.25 | 72 | 1.2 | 0.5 | 0.7015 |   |
| OD-1 odometer | 1 | 0.8 | 0.3 | 890 | 0.8 | 0.3 | 0.5009 | On the tail end of one track module, folds with the arm |
| JB-2 junction box | 1 | 3 | 1.6 | 975 | 3 | 1.6 | 1.4048 |   |
| TT-1 termination | 1 | 2 | 0.5 | 1015 | 2 | 0.5 | 1.5015 |   |
| FR-10 frame, 1,000 mm rails | 1 | 7.6 | 2.9 | 530 | 7.6 | 2.9 | 4.7087 |   |
| SK-1 runners | 1 | 0.9 | 0.95 | 530 | 0.9 | 0.95 | -0.0471 |   |
| BF-19 foam: between stowed arms | 12 | 0.195 | 1 | 655 | 2.34 | 12 | -9.624 | Qty in liters. Register limit about 12 L |
| BF-19 foam: front ring | 10 | 0.195 | 1 | 337 | 1.95 | 10 | -8.02 | Qty in liters |
| BF-19 foam: sensor cluster | 5 | 0.195 | 1 | 130 | 0.975 | 5 | -4.01 | Qty in liters |
| BF-19 foam: tail ring | 7.6 | 0.195 | 1 | 972 | 1.482 | 7.6 | -6.0952 | Qty in liters |
| BW-3 trim plates, 316 stainless | 3 | 0.5 | 0.063 | 900 | 1.5 | 0.189 | 1.3116 | Fitted number and place set in the tank |
| TOTAL |   |   |   |   | 82.747 | 82.339 | 0.655 |   |
| Net weight in the job water | 0.655 | kg | Aim: 0 to +1.0 kg, so a dead vehicle rests on the invert and not at the crown |   |   |   |   |   |
| Net weight / mass in air | 0.0079 |   | ES-210 item 2.7: not above 1.5 percent |   |   |   |   |   |
| Trim limit, 1.5 percent of mass | 1.2412 | kg | This limit, not the calculated trim, is used as the vehicle weight in the Route sheet |   |   |   |   |   |
| Nose-down moment about the arm set | -0.1407 | kg.m | Near zero means the vehicle lies level when the arms fold |   |   |   |   |   |
| Foam total | 34.6 | L |   |   |   |   |   |   |
| Free volume of PH-2 that could flood | 11.5 | L | AR-12 |   |   |   |   |   |
| Weight of the failed vehicle: trim limit plus flooded PH-2 | 124.615 | N |   |   |   |   |   |   |
| Lift on the 440 lb (200 kg) hoist, including flooded housing | 94.247 | kg | Out of the water. Hoist SWL 200 kg (C-102) |   |   |   |   |   |
| Space for foam |   | Length (mm) | Gross (L) | Other parts (L) | Available (L) | Foam (L) | Fill |   |
| Front ring |   | 110 | 12.4753 | 1.42 | 11.0553 | 10 | 0.9045 |   |
| Sensor cluster |   | 70 | 7.9388 | 2.35 | 5.5888 | 5 | 0.8946 |   |
| Tail ring |   | 115 | 13.0423 | 2.6 | 10.4423 | 7.6 | 0.7278 |   |

**Sheet: Time**

| Scan rate and shutdown plan |   |   |   |   |   |
|---|---|---|---|---|---|
| A. Scan rate and total time | 1 | 2 | 3 | 4 |   |
| Highest speed for the design spacing (m/s) | 0.0317 | 0.0633 | 0.095 | 0.1267 |   |
| Outbound speed used (m/s) | 0.0317 | 0.0633 | 0.09 | 0.09 |   |
| Outbound travel (min) | 744.354 | 372.177 | 261.902 | 261.902 |   |
| Half speed at 6 miters (min) | 4.7368 | 2.3684 | 1.6667 | 1.6667 |   |
| Joint holds and stops (min) | 39.6667 | 39.6667 | 39.6667 | 39.6667 |   |
| Turn-round at GV-12 (min) | 5 | 5 | 5 | 5 |   |
| Return (min) | 130.951 | 130.951 | 130.951 | 130.951 |   |
| Total (min) | 924.708 | 550.163 | 439.187 | 439.187 |   |
| Window (min) | 510 | 510 | 510 | 510 |   |
| Margin (min) | -414.708 | -40.163 | 70.8133 | 70.8133 |   |
| Margin with every allowance removed (50 mm spacing, return at module maximum) (min) | -354.659 | -1.0907 | 116.765 | 175.693 |   |
| Field joints | 119 |   |   |   |   |
| Margin, selected number of heads (min) | 70.8133 |   |   |   |   |
| Total, selected number of heads (min) | 439.187 |   |   |   |   |
| Time per joint that would use all the margin (s) | 55.7042 |   |   |   |   |
| Arrival at GV-12 after leaving MW-1 (min) | 303.236 |   |   |   |   |
| B. Shutdown, 8 to 9 November 2026 | Minutes | Start | End | By |   |
| Close GV-11 and GV-12, lockout, depressurize | 75 | 19:00 | 20:15 | Authority |   |
| Ventilate, enter west vault, remove MW-1 cover | 45 | 20:15 | 21:00 | Authority |   |
| Lower vehicle, enter pipe, trim and function check | 30 | 21:00 | 21:30 | Contractor |   |
| Survey and return to MW-1 (window) | 510 | 21:30 | 1900-01-01 06:00 | Contractor |   |
| Lift vehicle out through MW-1 | 20 | 1900-01-01 06:00 | 1900-01-01 06:20 | Contractor |   |
| Replace cover and gasket, leave vault | 60 | 1900-01-01 06:20 | 1900-01-01 07:20 | Authority |   |
| Fill, pressurize, hand over | 40 | 1900-01-01 07:20 | 1900-01-01 08:00 | Authority |   |
| Reserve held by the Authority | 60 | 1900-01-01 08:00 | 1900-01-01 09:00 | Authority |   |
| C. Check points | Laid distance (ft) | Joints held | Planned clock | Latest clock | Behind plan allowed (min) |
| Leave MW-1 | 0 | 0 | 21:30 | 22:26 | 56.7644 |
| PI-2, foot of west slope | 144 | 5 | 21:40 | 22:37 | 56.7644 |
| Start of long curve | 1200 | 32 | 22:48 | 23:45 | 56.7644 |
| End of long curve | 2360 | 61 | 1900-01-01 00:04 | 1900-01-01 01:00 | 56.7644 |
| PI-3 | 3016 | 78 | 1900-01-01 00:47 | 1900-01-01 01:43 | 56.7644 |
| PI-4 | 3656 | 94 | 1900-01-01 01:28 | 1900-01-01 02:25 | 56.7644 |
| PI-5, foot of east slope | 4412 | 113 | 1900-01-01 02:18 | 1900-01-01 03:14 | 56.7644 |
| GV-12, turn round | 4640 | 119 | 1900-01-01 02:33 | 1900-01-01 03:30 | 56.7644 |
| Turn-back time: whatever the vehicle has reached, it starts home | 1900-01-01 03:30 |   |   |   |   |
| Back at MW-1 under its own power if turned then (farthest point) | 1900-01-01 05:40 |   |   |   |   |
| Dead-vehicle winch speed (m/s) | 0.2 |   |   |   |   |
| Back at MW-1 on the winch if dead at that time, 10 min to decide | 1900-01-01 05:37 |   |   |   |   |
| Must be at MW-1 by | 1900-01-01 06:00 |   |   |   |   |
| D. Location along the pipe (SS-26-018 P4) |   |   |   |   |   |
| Odometer drift | 0.015 |   |   |   |   |
| Longest piece between resets (ft) | 40 |   |   |   |   |
| Pick of the joint on camera or sonar (ft) | 0.16 | Assumed: 50 mm |   |   |   |
| Worst location error, reset at every joint (ft) | 0.76 | Limit 1.0 ft |   |   |   |
| Error without resets (ft) | 69.6 |   |   |   |   |

**Sheet: Budget**

| Purchased hardware and order dates (internal) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item | Description | Qty | USD each | USD | Lead (wk) | Order by | Note |
| TC-14 | Tether, one full stock reel (m) | 1600 | 38 | 60800 | 14 | 2026-05-08 | Order is by the meter, one uncut reel |
| RA-2 | Radial arm set | 1 | 46000 | 46000 | 12 | 2026-05-22 | Food-grade oil fill in arm gearboxes |
| DT-3 | Track module | 3 | 12400 | 37200 | 8 | 2026-06-19 | Food-grade oil fill |
| PS-110 | Profiling sonar | 3 | 19800 | 59400 | 10 | 2026-06-05 | A and C 1.35 MHz; B to order at 2.0 MHz |
| CT-8 | Pan-tilt-zoom camera | 1 | 13600 | 13600 | 8 | 2026-06-19 |   |
| LT-4 | LED light | 2 | 950 | 1900 | 4 | 2026-07-17 |   |
| MC-1 | Tilt sensor | 1 | 850 | 850 | 3 | 2026-07-24 | Roll and pitch only; compass does not work in steel pipe |
| OD-1 | Idler-wheel odometer | 1 | 2400 | 2400 | 5 | 2026-07-10 |   |
| PS-600 | Surface supply, 600 V DC, 4 kW | 1 | 14700 | 14700 | 8 | 2026-06-19 |   |
| LIM-1 | Line-insulation monitor with trip | 1 | 2900 | 2900 | 4 | 2026-07-17 |   |
| VC-600 | Vehicle converter | 1 | 4200 | 4200 | 8 | 2026-06-19 |   |
| PH-2 | Electronics housing | 1 | 21000 | 21000 | 12 | 2026-05-22 |   |
| JB-2 | Junction box and harness | 1 | 3800 | 3800 | 6 | 2026-07-03 |   |
| TT-1 | Tether termination with swivel | 1 | 4400 | 4400 | 6 | 2026-07-03 |   |
| FR-10 | Frame, 1,000 mm rails | 1 | 7500 | 7500 | 5 | 2026-07-10 | Rails necked to 8 mm at the scan window |
| SK-1 | UHMW-PE runners | 1 | 1150 | 1150 | 3 | 2026-07-24 |   |
| BF-19 | Syntactic foam (L) | 34.6 | 62 | 2145.2 | 6 | 2026-07-03 |   |
| BW-3 | Trim plate, 316 stainless, 0.5 kg | 8 | 38 | 304 | 2 | 2026-07-31 | 3 fitted, 5 spare. No lead in drinking water |
| HW-1700 | Tether winch | 1 | 0 | 0 | 0 | - | Company owned; cost carried separately |
|   | Total purchased hardware |   |   | 284249 |   |   |   |
|   | Approved capital |   |   | 285000 |   |   |   |
|   | Left over |   |   | 750.8 |   |   |   |
|   | Parts needed in Miami by |   |   | 2026-08-14 | Assumed: six weeks of assembly and tests before the factory demonstration on September 25, 2026 |   |   |
|   | Earliest order date needed (longest lead) |   |   | 2026-05-08 |   |   |   |

## TM-3\_vehicle\_design\_report.docx

[Open the file](output/TM-3_vehicle_design_report.docx) · Word document, 594 KB

Transmission Main TM-3, Harbor Crossing

**Inspection vehicle system: design report**

Tamiami Conduit Inspection, Inc., for the Biscayne Islands Water Authority. Scope of Services SS-26-018 Rev 2. Company standard ES-210 Rev 6. Issued for review 27 March 2026. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_ Checked by: \_\_\_\_\_\_\_\_\_\_\_\_ Approved by: \_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Summary

We will build one rigid, neutrally buoyant vehicle, 1,050 mm long and 380 mm in diameter when stowed. Three radial arms press urethane tracks against the pipe wall and hold it on the pipe axis. Three profiling sonars scan the full circumference, and a color camera sweeps every field joint on the way out. It runs on a 600 V tether that neither sinks nor floats in fresh water, paid out from the HW-1700 winch at MW-1.

The plan takes 7 h 19 min of the 8 h 30 min available for survey and return, which leaves 71 minutes. If power fails at any point, the arms fold by spring and the winch pulls the vehicle home with about 150 N (34 lb).

**One requirement is not met.** The propulsion factor is 2.0 or more from MW-1 to bend PI-5, then falls to **1.69** at GV-12. The last 228 ft of the 4,640 ft main is affected. No arrangement of approved parts closes this gap within the manway size, the budget and the recovery rule. Section 4.1 is the deviation statement that ES-210 section 6 asks for. All other requirements are met.

| **ES-210** | **Check**                                           | **Required**    | **Calculated** | **Result**    |
|------------|-----------------------------------------------------|-----------------|----------------|---------------|
| 2.1        | Traction / required propulsive force, worst point   | 2.0 or more     | 1.69           | **Deviation** |
| 2.2        | Continuous rated pull / required force              | 1.25 or more    | 1.63           | Met           |
| 2.3        | Tether breaking load / highest recovery tension     | 4.0 or more     | 33             | Met           |
| 2.4        | Highest recovery tension                            | 3,000 N or less | 149 N          | Met           |
| 2.5        | Voltage at the vehicle converter, load + 20 percent | 330 V or more   | 510 V          | Met           |
| 2.5        | Surface supply voltage                              | 600 V or less   | 600 V          | Met           |
| 2.6        | Least clearance through MW-1, in and out            | 25 mm or more   | 39 mm          | Met           |
| 2.7        | Net weight in job water / mass in air               | 1.5% or less    | 0.8%           | Met           |
| 3.2        | Tether order length, to a stock reel                | 1,520 m or more | 1,600 m        | Met           |
| 4.3        | Track pressure on the lining                        | 50 psi or less  | 5.7 psi        | Met           |

The calculations are in the workbook TM-3_vehicle_calculations.xlsx. The vehicle is drawn to scale in TM-3_vehicle_general_arrangement.pdf.

#### 2. What the main demands

Four facts about TM-3 decide the design.

- **Bends.** The four miters in the vertical plane, two in plan and the long beveled-joint curve add up to 165.75 degrees. The tether drags around every one, and each bend multiplies its tension. With the highest measured jacket friction (0.40) the tension at GV-12 is 3.2 times the tension at the winch.

- **Slopes.** The pipe falls at 30 degrees after PI-1 and climbs at 18 degrees after PI-5. A vehicle that relies on its weight needs a friction of 0.58 and 0.33 to stand on them. The lowest measured value on the TM-1 lining is 0.30.

- **One small opening.** The vehicle must turn from a 22.5 in neck into a 34.25 in pipe.

- **One night.** The Authority's tasks and reserve take 4 h 40 min of the 14 hours. We have 30 min to launch, 8 h 30 min to survey and return, and 20 min to lift out.

The distance used here is the laid length, 4,640 ft (1,414 m), not the horizontal stationing of 4,622 ft. Friction values are the least favorable results from coupon B of TR-26-007, which carries the film and sediment that SS-26-018 tells us to expect.

#### 3. What we will build

(picture)

*Figure 1. The vehicle in working position. The joint being swept is 200 to 300 mm ahead of the nose, before any track has reached it. Dimensions in mm.*

| **Function**   | **Selected**                                                                   | **Why this one**                                                                                                                                                                                        |
|----------------|--------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Propulsion** | RA-2 arm set with three DT-3 tracks                                            | 900 N per arm, independent of slope. Arms fold in 4 s when power is lost. DT-2 is too weak (drive factor 0.88). DT-5 adds cost, limits the return to 0.12 m/s and raises the stowed diameter to 420 mm. |
| **Tether**     | TC-14, one 1,600 m reel                                                        | Weighs +0.2 g/m in fresh water, so it adds almost no drag. Fits the drum (1,620 m).                                                                                                                     |
| **Profiling**  | Three PS-110 sonars                                                            | 1.5 mm radial resolution, 0.9 degree step. Three are needed to finish in the window.                                                                                                                    |
| **Video**      | CT-8 camera, two LT-4 lights                                                   | Sweeps a full joint in 12 s.                                                                                                                                                                            |
| **Location**   | OD-1 odometer, MC-1 tilt sensor                                                | Distance is reset at every joint. MC-1 gives roll, so features have a clock position. Its compass is not used, because it cannot work inside a steel pipe.                                              |
| **Power**      | PS-600 supply with LIM-1, VC-600                                               | 600 V is the tether limit, so PS-1000 is ruled out. PS-400 cannot carry the load. LIM-1 trips the supply if the insulation fails.                                                                       |
| **Body**       | PH-2, JB-2, TT-1, FR-10 frame, SK-1 runners, 34.6 L of BF-19 foam, BW-3 plates | PH-2 sits inside the arm set to save length. The foam is split front and back so the vehicle lies level when the arms fold.                                                                             |
| **Topside**    | HW-1700 winch                                                                  | As assigned. Level wind to be set for 24.5 mm.                                                                                                                                                          |

The tracks sit at 2, 6 and 10 o'clock. That keeps them 60 degrees from the crown. The MW-1 and MW-2 openings extend 41 degrees either side of it, so no track can drop into a neck.

##### Arrangements considered and not used

| **Alternative**                    | **Reason**                                                                                                                                                                                                                                                                                                                     |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CR-4 crawler with lead ballast** | It cannot climb the 18 degree slope, even with no tether, and it slides on the 30 degree slope. More ballast adds traction and slope load in the same ratio. On the level its factor at full ballast is 0.86. The ballast is 120 kg of lead in a drinking-water main.                                                          |
| **RA-1 arm set (1,400 N springs)** | Traction factor 2.63, but the arms stay out when power is lost and the worm drives lock. Dragging it from GV-12 takes 4,945 N at the winch, over the 3,000 N rating and equal to the tether's breaking load. No spring setting works: at 600 N traction is only 1.13, and the setting that gives 2.0 needs 3,760 N to recover. |
| **TC-11 tether**                   | Neutral in seawater only. In fresh water it weighs 12.7 g/m and lowers the propulsion factor from 1.69 to 1.36.                                                                                                                                                                                                                |
| **TC-07, TC-19, TC-22 tethers**    | TC-07 cannot carry the power and is heavy in fresh water. TC-19 weighs 175 g/m. A 1,600 m reel of TC-22 does not fit the drum.                                                                                                                                                                                                 |
| **MB-360 ring sonar**              | Cannot see closer than 0.50 m. The wall is 0.435 m from the axis.                                                                                                                                                                                                                                                              |
| **PS-60 sonar**                    | 10 mm resolution. The scope asks for 2 mm.                                                                                                                                                                                                                                                                                     |
| **TH-2 thrusters**                 | One raises the factor only to 1.92. Two exceed both the converter rating and what the tether can deliver. The wash would also lift the sediment in front of the camera.                                                                                                                                                        |
| **Two RA-2 sets**                  | The arm sets alone are 1,040 mm long. The body would need a joint, and the cost is far above the approved budget.                                                                                                                                                                                                              |

#### 4. Margins

##### 4.1 Propulsion, and the deviation on item 2.1

The winch cannot pay out freely. It must hold at least 150 N to stay stable (EQ-031), and the vehicle has to pull against it. Tension at the vehicle is the winch tension multiplied by exp(friction x bend angle), plus the weight friction of the tether. At GV-12 that is 150 N x 3.18 + 2 N = 479 N. The tracks can deliver 3 x 900 N x 0.30 = 810 N. Drag of the water is left out because the speed is below 0.3 m/s in still water (item 3.3).

(picture)

*Figure 2. Force needed and force available along the route.*

| **ES-210 section 6**         | **Statement**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Calculated value**         | 1.69 at GV-12, against 2.0. The value is 2.17 just before PI-5 and 1.90 just after it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Part of route affected**   | From PI-5 (sta 44+00.75, joint TM3-114) to GV-12: pieces 114 to 120, 228 ft laid, 4.9 percent of the main.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **If the margin is used up** | The tracks slip and the vehicle stops. Nothing is damaged: the pads are urethane at 5.7 psi. Nothing is lost: recovery does not depend on traction. The cost is up to 228 ft of main not surveyed. At lowest friction the tracks slip when the winch tension reaches 254 N.                                                                                                                                                                                                                                                                                                                                                    |
| **Control**                  | \(a\) The winch is held at the 150 N low setting for the whole outbound run, read on a calibrated tension display. **At 190 N the operator calls a stop.** The standard 400 N payout alarm is above the slip tension and gives no protection here. (b) The pilot compares the odometer with track speed and sees slip at once. (c) If the tracks slip: stop, back up 1 to 2 m to relax the tether, and go forward at half speed. (d) The tether is weighed in fresh water on delivery and refused if it is more than 3 g/m from neutral. (e) Payout tension and wet-lining pull are measured before the factory demonstration. |

How sensitive the figure is, at GV-12:

| **Condition**                                                      | **Required force** | **Traction factor** | **Drive factor** |
|--------------------------------------------------------------------|--------------------|---------------------|------------------|
| Winch at 150 N (design)                                            | 479 N              | 1.69                | 1.63             |
| Winch at 150 N, restart after a joint hold (tether friction +0.02) | 507 N              | 1.60                | 1.54             |
| Winch at 150 N, tether 3 g/m from neutral                          | 507 N              | 1.60                | 1.54             |
| Winch at 190 N (stop limit)                                        | 606 N              | 1.34                | 1.29             |
| Winch at 220 N (its normal setting)                                | 702 N              | 1.15                | 1.11             |
| Winch at 150 N, average friction instead of worst                  | 417 N              | 2.17                | 1.87             |

At the normal winch setting the factor would fall below 2.0 halfway round the long curve and the drive rating would also fail. The low setting is therefore part of the design, not a preference.

##### 4.2 Recovery (items 2.3 and 2.4)

The design case is a vehicle with no power at GV-12, arms folded, PH-2 flooded (11.5 L), resting on a locked urethane track. It weighs 125 N in the water and takes 46 N to drag. The winch sees 149 N, which is the highest value for any position on the route. Climbing the 30 degree west slope needs 126 N.

One or two arms that fail to fold do not change this. With the third arm folded, the three tracks fit inside a 378 mm radius circle and cannot wedge in a 435 mm radius pipe. All three arms would have to jam at full load, and the drives fail as well, before there was a problem. That case would need 3,327 N, which is above the winch rating. We do not consider it credible, and the fold test before launch (section 6) guards against it.

The winch recovery trip will be set at 1,200 N, so the 4.0 factor on the tether holds whatever the vehicle meets.

##### 4.3 Electrical (item 2.5)

The estimated load is 758 W. With 20 percent added and 90 percent converter efficiency, the tether delivers 1,011 W at 2.0 A. The loop resistance of the full reel is 45.6 ohm at 40 C. The converter sees 510 V, 70 percent above its shutdown voltage. The winch slip ring is rated 600 V and 10 A.

##### 4.4 Access (item 2.6)

A rigid body of 380 mm diameter passes from the neck into the pipe with 25 mm clear all round only if it is 1,122 mm long or less. Our vehicle is 1,050 mm, including sonar heads and termination. The tightest position is at 55 degrees of tilt, with 39 mm clear. A separate three-dimensional distance check gave the same figure. A bare 1,250 mm frame would have no clearance at all. The folded vehicle leaves by the same path, tail first.

(picture)

*Figure 3. Five positions through MW-1, drawn to scale. Least clearance to the lining in mm, calculated in three dimensions, from left to right: 96, 59, 39, 80 and 245 mm.*

In the 30 degree miters the nose clears the wall by 38 mm, and the arms need a reach of 901 mm against the 920 mm available.

##### 4.5 Trim (item 2.7)

Mass is 83 kg and net weight in water is 0.7 kg, against a limit of 1.2 kg. We trim slightly heavy so that a dead vehicle rests on the invert, away from the manway necks. Trim is set in fresh water with stainless plates. With a flooded housing the lift at the hoist is 94 kg, against 200 kg rated.

#### 5. Survey performance

| **Scope**             | **How it is met**                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **P1 Whole interior** | The vehicle is launched, then poled back toward GV-11 until the nose is at the MW-1 centerline, so the first pipe length is scanned. At GV-12 it closes on the seat flange at 0.03 m/s, so that the front sonar alone keeps the spacing over the last 0.3 m.                                                                                                                                                                                        |
| **P2 Profile**        | One PS-110 takes 1.5 s per turn and would need over 12 hours for one pass. Three share the work. Their scan planes are spaced so that the turns interleave at **47.5 mm**. The odometer triggers the scans, so a change of speed does not open a gap. The speed limit is 0.095 m/s and we plan 0.09. At the miters the vehicle runs at half speed. The middle sonar runs at 2.0 MHz and the other two fire in turn, so they do not hear each other. |
| **P3 Video**          | The camera looks forward into water the tracks have not touched. At each of the 119 field joints the vehicle stops for the 12 s sweep. We allow 8 s more to line up and restart. Profiling and video are both done on the way out, because the water behind the vehicle will be black.                                                                                                                                                              |
| **P4 Location**       | The odometer drifts 1.5 percent, which would be 70 ft by GV-12. It is therefore reset at every joint against the lay schedule. The worst error is 0.76 ft. The pieces of unusual length (12, 16, 20, 24 and 36 ft) confirm that the joint count is right. The winch counter is a cross-check only.                                                                                                                                                  |
| **P5 Lining**         | Track pressure is 5.7 psi. No metal touches the lining. The tether turns the manway edge on the roller guide.                                                                                                                                                                                                                                                                                                                                       |

One point has to be proven by test. Three 8 mm struts cross the view of the second and third sonars. They should weaken the echo over 3 to 5 degrees and not block it, and no point on the wall is shaded for two sonars at once. If an echo is lost, the spacing in those narrow strips would be up to 95 mm. We will check this in a test pipe before the factory demonstration and slim the struts if needed.

#### 6. Operating plan for the shutdown

| **Clock, 8 to 9 Nov 2026** | **Activity**                                                                                                                                                                                                                                                        | **By**     |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 19:00 to 21:00             | Close valves, lock out, depressurize; open MW-1                                                                                                                                                                                                                     | Authority  |
| 21:00 to 21:30             | Lower the vehicle with power off and turn it into the pipe. Check trim. Pole it back to the start point. Power up and check sonar and video. **Cut the power and confirm the arms fold within 4 s.** Extend, move clear of the neck, isolate, fit the manway guide. | Contractor |
| 21:30 to 02:33             | Outbound survey at 0.09 m/s, winch at 150 N, 119 joint holds                                                                                                                                                                                                        | Contractor |
| 02:33 to 02:38             | Scan to the GV-12 seat flange, check the record, turn round                                                                                                                                                                                                         | Contractor |
| 02:38 to 04:49             | Return at 0.18 m/s under its own power, winch keeping pace                                                                                                                                                                                                          | Contractor |
| 04:49 to 06:00             | **Time in hand: 71 min**                                                                                                                                                                                                                                            |            |
| 06:00 to 06:20             | Remove the guide, fold the arms, lift out. Count all parts.                                                                                                                                                                                                         | Contractor |
| 06:20 to 08:00             | Close MW-1, fill, pressurize, hand over                                                                                                                                                                                                                             | Authority  |
| 08:00 to 09:00             | Authority reserve, not used                                                                                                                                                                                                                                         | Authority  |

If the vehicle comes home on time, the lift-out starts early and the time goes back to the Authority.

**Check points on the way out.** The survey chief compares the clock with this table at each bend.

| **Point**                | **Laid distance** | **Planned** | **Latest** |
|--------------------------|-------------------|-------------|------------|
| PI-2, foot of west slope | 144 ft            | 21:40       | 22:37      |
| Start of long curve      | 1,200 ft          | 22:49       | 23:45      |
| End of long curve        | 2,360 ft          | 00:04       | 01:00      |
| PI-3                     | 3,016 ft          | 00:47       | 01:43      |
| PI-4                     | 3,656 ft          | 01:29       | 02:25      |
| PI-5, foot of east slope | 4,412 ft          | 02:18       | 03:14      |
| GV-12                    | 4,640 ft          | 02:33       | 03:30      |

**Turn-back rule.** At 03:30 the vehicle starts home from wherever it is. From GV-12 it is then back at MW-1 by 05:41 under its own power, or by 05:38 on the winch at 0.20 m/s.

**Joint stops are the main time risk.** TM-1 overran by two hours on stops. Here each joint is allowed 20 s, and the time in hand is used up if the average reaches 56 s. The pilot runs the stop from a fixed sequence, rehearsed at the factory demonstration.

**Three sonars are needed for the same reason.** Two would put the plan 40 minutes over the window. With every allowance removed, two sonars would still finish one minute late.

**Crew.** Four people: pilot and survey chief, sonar and video operator, winch operator (Jeffrey Black), and tether and vault attendant. The winch post is continuous for over seven hours, so a second person must be trained to hold the 150 N setting. We assume vault entry is under the Authority's permit.

#### 7. How the vehicle is brought back

Nothing has to work on the vehicle for it to come home. With the power cut, the arms fold, the vehicle is close to weightless, and the tether is strong enough by a factor of 33.

| **If this happens**                                      | **We do this**                                                                                                                                                  |
|----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Vehicle loses power, or the insulation monitor trips** | Arms fold by themselves. Try one restart within 10 minutes. If it fails, tow home.                                                                              |
| **Control link is lost**                                 | Cut the power at the surface. Arms fold. Tow home.                                                                                                              |
| **One track drive fails and locks**                      | Cut the power and tow home. Driving on would scrub the locked track along the lining.                                                                           |
| **Arms do not fold on command**                          | Drive back under power. At MW-1, cut the power and free the arm from the manway with a pole tool before lifting.                                                |
| **Tracks slip near GV-12**                               | Use the slip procedure in section 4.1. If it fails twice, turn back and report the station reached.                                                             |
| **One sonar fails**                                      | Continue on two at about 0.06 m/s if the vehicle is past 1,700 ft. Before that, return and decide at MW-1 whether a partial survey is worth the remaining time. |
| **Winch or site power fails**                            | The tether needs about 150 N (34 lb). The crew can haul the vehicle in by hand.                                                                                 |
| **Towing tension rises to 1,200 N**                      | The winch trips. Pay out a little, let the vehicle settle, and pull again. The winch is rated to 3,000 N if more is needed, with the Director's agreement.      |

All fasteners are captive or wired. Parts and tools are counted in and out of the vault.

#### 8. Return to drinking-water service

- **Oil.** The track drives and arm gearboxes come filled with ISO 22 hydraulic oil, which is not acceptable here. They will be ordered with food-grade oil (NSF H1 registered). The makers offer other fills at no charge.

- **No lead.** The standard trim weights and the crawler ballast are lead. We use 316 stainless plates.

- **Wetted materials** are polyurethane, UHMW polyethylene, 6061-T6 aluminum, 316 stainless and sealed syntactic foam. The register does not record drinking-water certification. We will ask each maker for NSF/ANSI/CAN 61 evidence and give the Authority the list before the factory demonstration.

- **Cleaning.** This vehicle and tether have not been in any other water. They are washed and disinfected in the yard, travel covered, and are disinfected again at the vault. The tether is wiped with disinfectant as it pays out. We propose a chlorine solution of 200 mg/L and ask the Authority to confirm its own procedure.

- **Electrical safety.** The 600 V supply is isolated from ground and trips on an insulation fault. It stays off while anyone is at the water.

#### 9. Assumptions and points to confirm

- **MW-2.** C-101 lists no openings between MW-1 and GV-12 except the air release at PI-6, but MW-2 was built at sta 45+60. We assume its neck is still open to the pipe. The Authority is asked to say how it was closed inside.

- **Outlines.** The register gives mass and volume for the sonars, camera, lights, junction box and termination, but no dimensions. They are drawn to the register volume. We will obtain the makers' drawings before metal is cut. There is 72 mm of length to spare before the clearance falls below 25 mm.

- **RA-2.** The maker is to confirm that the three arms have separate gearboxes and can be pushed in by hand.

- **Manway guide.** We assume it can be fitted after the vehicle is in the pipe and removed before it comes out, within the launch and lift-out times. This is to be rehearsed in the yard.

- **Tests before 25 September 2026:** tether weight in fresh water; payout tension with the new tether, all layers; trim and level in the tank; power-cut folding; pull on wet mortar lining; passage through a mock-up of MW-1; sonar coverage in a test pipe; full joint-stop rehearsal.

##### Items outside the approved register

The design does not depend on either of these.

- **Powered tether feeder at the manway guide.** The whole propulsion shortfall comes from the winch's 150 N minimum. A feeder that delivered the tether at 100 N would raise the factor at GV-12 to 2.5 and remove the deviation. It would have to be found, priced and tested.

- **Neck edge guard.** A 5 mm UHMW polyethylene split collar, shop-made, protects the lining edge if the hoist swings. Clearance with it fitted is 36 mm.

#### Annex A. Internal: for the Director of Engineering. Remove before issue to the Authority.

##### A.1 Decisions needed from you

1.  **Accept or reject the deviation on ES-210 item 2.1** (1.69 at GV-12, below 2.0 for the last 228 ft). ES-210 section 6 asks for this in writing before fabrication. I recommend acceptance: running out of margin costs survey length, not the vehicle.

2.  **Release of orders.** The tether has the longest lead, 14 weeks. It must be ordered by **8 May 2026** to leave six weeks for assembly and tests before the demonstration on 25 September. The Authority's comments are due by 24 April, so you can wait for them and still meet that date.

3.  **Budget with no contingency.** Purchased hardware comes to **\$284,249** against \$285,000, leaving \$751. There are no spares, and any price increase puts us over. If the FR-12 frame on the shelf is already paid for, cutting it to 1,000 mm would release the \$7,500 for FR-10. I have not counted on this.

4.  **Tether feeder.** Say whether you want Kevin to look for one. It is the only way I have found to reach 2.0, and it would need money outside this request.

##### A.2 Views from the field and the shop

| **View**                                                | **Position**                   | **Reason**                                                                                                                                                                                                                    |
|---------------------------------------------------------|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Raymond: use CR-4 again**                             | Disagree                       | TM-1 was dead level. CR-4 cannot hold the 18 or 30 degree slopes here at the lowest measured friction, and its ballast is lead.                                                                                               |
| **Raymond: one launch, no tow**                         | Agree                          | The plan is one launch, out and back under its own power. Towing is for failures only.                                                                                                                                        |
| **Raymond: video on the way back was useless**          | Agree                          | All video and profiling is outbound. I have left out the rear camera (CF-2), which saves \$2,900.                                                                                                                             |
| **Raymond: counter and vehicle disagreed by 11 m**      | Agree                          | Location comes from the odometer, reset at each joint against the lay schedule.                                                                                                                                               |
| **Raymond: stops cost 2 hours**                         | Agree                          | 20 s per joint is in the plan, and 71 min is in hand.                                                                                                                                                                         |
| **Raymond: Jeffrey can hold the low setting all night** | Agree, and the design needs it | Please have him told formally: 150 N throughout, stop at 190 N. He also needs a trained relief.                                                                                                                               |
| **Kevin: RA-1 grips harder and keeps its grip**         | Right on grip, disagree on use | Its grip when power drops is the problem. It would take 4,945 N to drag home. RA-2 cannot slide down a slope when it lets go, because the vehicle weighs under 1.3 kg in water.                                               |
| **Kevin: TC-11 is the neutral tether**                  | Disagree                       | It is neutral in seawater. In fresh water it weighs 12.7 g/m. It would save \$6,400 and lower the factor to 1.36. Its heavier copper is a real advantage, but TC-14 already gives 510 V.                                      |
| **Kevin: use the 1,250 mm FR-12 frame**                 | Disagree at that length        | The diameter fits, but the length cannot make the turn: there is no clearance even before the sonars are added. A 1,000 mm frame is needed. Its five-week lead does not hold up the build, because the tether takes 14 weeks. |

##### A.3 Order list

| **Item**   | **Description**                                   | **Qty** | **USD each** | **USD**     | **Lead (wk)** | **Order by** |
|------------|---------------------------------------------------|---------|--------------|-------------|---------------|--------------|
| **TC-14**  | Tether, one uncut 1,600 m reel (m)                | 1,600   | 38           | 60,800      | 14            | May 8        |
| **RA-2**   | Radial arm set, food-grade oil fill               | 1       | 46,000       | 46,000      | 12            | May 22       |
| **DT-3**   | Track module, food-grade oil fill                 | 3       | 12,400       | 37,200      | 8             | Jun 19       |
| **PS-110** | Profiling sonar: two at 1.35 MHz, one at 2.0 MHz  | 3       | 19,800       | 59,400      | 10            | Jun 5        |
| **CT-8**   | Pan-tilt-zoom camera                              | 1       | 13,600       | 13,600      | 8             | Jun 19       |
| **LT-4**   | LED light                                         | 2       | 950          | 1,900       | 4             | Jul 17       |
| **MC-1**   | Tilt sensor (compass not used)                    | 1       | 850          | 850         | 3             | Jul 24       |
| **OD-1**   | Idler-wheel odometer                              | 1       | 2,400        | 2,400       | 5             | Jul 10       |
| **PS-600** | Surface supply, 600 V DC, 4 kW                    | 1       | 14,700       | 14,700      | 8             | Jun 19       |
| **LIM-1**  | Line-insulation monitor with trip                 | 1       | 2,900        | 2,900       | 4             | Jul 17       |
| **VC-600** | Vehicle converter                                 | 1       | 4,200        | 4,200       | 8             | Jun 19       |

… (the rest is in the original file)

## TM-3\_vehicle\_design\_report.pdf

[Open the file](output/TM-3_vehicle_design_report.pdf) · PDF, 580 KB

```
--- page 1 of 9 ---
Transmission Main TM-3, Harbor Crossing
Inspection vehicle system: design report
Tamiami Conduit Inspection, Inc., for the Biscayne Islands Water Authority. Scope of Services SS-26-018 Rev 2. Company 
standard ES-210 Rev 6. Issued for review 27 March 2026. Prepared by: ____________   Checked by: ____________   
Approved by: ____________
1. Summary
We will build one rigid, neutrally buoyant vehicle, 1,050 mm long and 380 mm in diameter when stowed. Three 
radial arms press urethane tracks against the pipe wall and hold it on the pipe axis. Three profiling sonars scan 
the full circumference, and a color camera sweeps every field joint on the way out. It runs on a 600 V tether 
that neither sinks nor floats in fresh water, paid out from the HW-1700 winch at MW-1.
The plan takes 7 h 19 min of the 8 h 30 min available for survey and return, which leaves 71 minutes. If power 
fails at any point, the arms fold by spring and the winch pulls the vehicle home with about 150 N (34 lb).
One requirement is not met. The propulsion factor is 2.0 or more from MW-1 to bend PI-5, then falls to 1.69 at 
GV-12. The last 228 ft of the 4,640 ft main is affected. No arrangement of approved parts closes this gap within 
the manway size, the budget and the recovery rule. Section 4.1 is the deviation statement that ES-210 section 
6 asks for. All other requirements are met.
ES-210
Check
Required
Calculated
Result
2.1
Traction / required propulsive force, worst point
2.0 or more
1.69
Deviation
2.2
Continuous rated pull / required force
1.25 or more
1.63
Met
2.3
Tether breaking load / highest recovery tension
4.0 or more
33
Met
2.4
Highest recovery tension
3,000 N or less
149 N
Met
2.5
Voltage at the vehicle converter, load + 20 percent
330 V or more
510 V
Met
2.5
Surface supply voltage
600 V or less
600 V
Met
2.6
Least clearance through MW-1, in and out
25 mm or more
39 mm
Met
2.7
Net weight in job water / mass in air
1.5% or less
0.8%
Met
3.2
Tether order length, to a stock reel
1,520 m or more
1,600 m
Met
4.3
Track pressure on the lining
50 psi or less
5.7 psi
Met
The calculations are in the workbook TM-3_vehicle_calculations.xlsx. The vehicle is drawn to scale in TM-
3_vehicle_general_arrangement.pdf.
2. What the main demands
Four facts about TM-3 decide the design.

Bends. The four miters in the vertical plane, two in plan and the long beveled-joint curve add up to 165.75 
degrees. The tether drags around every one, and each bend multiplies its tension. With the highest 
measured jacket friction (0.40) the tension at GV-12 is 3.2 times the tension at the winch.

Slopes. The pipe falls at 30 degrees after PI-1 and climbs at 18 degrees after PI-5. A vehicle that relies on its 
weight needs a friction of 0.58 and 0.33 to stand on them. The lowest measured value on the TM-1 lining is 
0.30.

One small opening. The vehicle must turn from a 22.5 in neck into a 34.25 in pipe.

One night. The Authority's tasks and reserve take 4 h 40 min of the 14 hours. We have 30 min to launch, 8 
h 30 min to survey and return, and 20 min to lift out.
The distance used here is the laid length, 4,640 ft (1,414 m), not the horizontal stationing of 4,622 ft. Friction 
values are the least favorable results from coupon B of TR-26-007, which carries the film and sediment that SS-
26-018 tells us to expect.
TM-3 inspection vehicle design report, 27 March 2026    Page 1

--- page 2 of 9 ---
3. What we will build
Figure 1. The vehicle in working position. The joint being swept is 200 to 300 mm ahead of the nose, before any track has reached 
it. Dimensions in mm.
Function
Selected
Why this one
Propulsion
RA-2 arm set with three DT-3 tracks
900 N per arm, independent of slope. Arms fold in 4 s when power is lost. 
DT-2 is too weak (drive factor 0.88). DT-5 adds cost, limits the return to 
0.12 m/s and raises the stowed diameter to 420 mm.
Tether
TC-14, one 1,600 m reel
Weighs +0.2 g/m in fresh water, so it adds almost no drag. Fits the drum 
(1,620 m).
Profiling
Three PS-110 sonars
1.5 mm radial resolution, 0.9 degree step. Three are needed to finish in the 
window.
Video
CT-8 camera, two LT-4 lights
Sweeps a full joint in 12 s.
Location
OD-1 odometer, MC-1 tilt sensor
Distance is reset at every joint. MC-1 gives roll, so features have a clock 
position. Its compass is not used, because it cannot work inside a steel 
pipe.
Power
PS-600 supply with LIM-1, VC-600
600 V is the tether limit, so PS-1000 is ruled out. PS-400 cannot carry the 
load. LIM-1 trips the supply if the insulation fails.
Body
PH-2, JB-2, TT-1, FR-10 frame, SK-1 
runners, 34.6 L of BF-19 foam, BW-3 
plates
PH-2 sits inside the arm set to save length. The foam is split front and back 
so the vehicle lies level when the arms fold.
Topside
HW-1700 winch
As assigned. Level wind to be set for 24.5 mm.
The tracks sit at 2, 6 and 10 o'clock. That keeps them 60 degrees from the crown. The MW-1 and MW-2 
openings extend 41 degrees either side of it, so no track can drop into a neck.
TM-3 inspection vehicle design report, 27 March 2026    Page 2

--- page 3 of 9 ---
Arrangements considered and not used
Alternative
Reason
CR-4 crawler with lead ballast
It cannot climb the 18 degree slope, even with no tether, and it slides on the 30 degree slope. 
More ballast adds traction and slope load in the same ratio. On the level its factor at full ballast is 
0.86. The ballast is 120 kg of lead in a drinking-water main.
RA-1 arm set (1,400 N springs)
Traction factor 2.63, but the arms stay out when power is lost and the worm drives lock. Dragging 
it from GV-12 takes 4,945 N at the winch, over the 3,000 N rating and equal to the tether's 
breaking load. No spring setting works: at 600 N traction is only 1.13, and the setting that gives 2.0 
needs 3,760 N to recover.
TC-11 tether
Neutral in seawater only. In fresh water it weighs 12.7 g/m and lowers the propulsion factor from 
1.69 to 1.36.
TC-07, TC-19, TC-22 tethers
TC-07 cannot carry the power and is heavy in fresh water. TC-19 weighs 175 g/m. A 1,600 m reel 
of TC-22 does not fit the drum.
MB-360 ring sonar
Cannot see closer than 0.50 m. The wall is 0.435 m from the axis.
PS-60 sonar
10 mm resolution. The scope asks for 2 mm.
TH-2 thrusters
One raises the factor only to 1.92. Two exceed both the converter rating and what the tether can 
deliver. The wash would also lift the sediment in front of the camera.
Two RA-2 sets
The arm sets alone are 1,040 mm long. The body would need a joint, and the cost is far above the 
approved budget.
4. Margins
4.1 Propulsion, and the deviation on item 2.1
The winch cannot pay out freely. It must hold at least 150 N to stay stable (EQ-031), and the vehicle has to pull 
against it. Tension at the vehicle is the winch tension multiplied by exp(friction x bend angle), plus the weight 
friction of the tether. At GV-12 that is 150 N x 3.18 + 2 N = 479 N. The tracks can deliver 3 x 900 N x 0.30 = 810 
N. Drag of the water is left out because the speed is below 0.3 m/s in still water (item 3.3).
Figure 2. Force needed and force available along the route.
ES-210 section 6
Statement
Calculated value
1.69 at GV-12, against 2.0. The value is 2.17 just before PI-5 and 1.90 just after it.
Part of route affected
From PI-5 (sta 44+00.75, joint TM3-114) to GV-12: pieces 114 to 120, 228 ft laid, 4.9 percent of the 
main.
If the margin is used up
The tracks slip and the vehicle stops. Nothing is damaged: the pads are urethane at 5.7 psi. Nothing is 
lost: recovery does not depend on traction. The cost is up to 228 ft of main not surveyed. At lowest 
friction the tracks slip when the winch tension reaches 254 N.
TM-3 inspection vehicle design report, 27 March 2026    Page 3

--- page 4 of 9 ---
ES-210 section 6
Statement
Control
(a) The winch is held at the 150 N low setting for the whole outbound run, read on a calibrated tension 
display. At 190 N the operator calls a stop. The standard 400 N payout alarm is above the slip tension 
and gives no protection here. (b) The pilot compares the odometer with track speed and sees slip at 
once. (c) If the tracks slip: stop, back up 1 to 2 m to relax the tether, and go forward at half speed. (d) 
The tether is weighed in fresh water on delivery and refused if it is more than 3 g/m from neutral. (e) 
Payout tension and wet-lining pull are measured before the factory demonstration.
How sensitive the figure is, at GV-12:
Condition
Required force
Traction factor
Drive factor
Winch at 150 N (design)
479 N
1.69
1.63
Winch at 150 N, restart after a joint hold (tether friction +0.02)
507 N
1.60
1.54
Winch at 150 N, tether 3 g/m from neutral
507 N
1.60
1.54
Winch at 190 N (stop limit)
606 N
1.34
1.29
Winch at 220 N (its normal setting)
702 N
1.15
1.11
Winch at 150 N, average friction instead of worst
417 N
2.17
1.87
At the normal winch setting the factor would fall below 2.0 halfway round the long curve and the drive rating 
would also fail. The low setting is therefore part of the design, not a preference.
4.2 Recovery (items 2.3 and 2.4)
The design case is a vehicle with no power at GV-12, arms folded, PH-2 flooded (11.5 L), resting on a locked 
urethane track. It weighs 125 N in the water and takes 46 N to drag. The winch sees 149 N, which is the highest 
value for any position on the route. Climbing the 30 degree west slope needs 126 N.
One or two arms that fail to fold do not change this. With the third arm folded, the three tracks fit inside a 378 
mm radius circle and cannot wedge in a 435 mm radius pipe. All three arms would have to jam at full load, and 
the drives fail as well, before there was a problem. That case would need 3,327 N, which is above the winch 
rating. We do not consider it credible, and the fold test before launch (section 6) guards against it.
The winch recovery trip will be set at 1,200 N, so the 4.0 factor on the tether holds whatever the vehicle meets.
4.3 Electrical (item 2.5)
The estimated load is 758 W. With 20 percent added and 90 percent converter efficiency, the tether delivers 
1,011 W at 2.0 A. The loop resistance of the full reel is 45.6 ohm at 40 C. The converter sees 510 V, 70 percent 
above its shutdown voltage. The winch slip ring is rated 600 V and 10 A.
4.4 Access (item 2.6)
A rigid body of 380 mm diameter passes from the neck into the pipe with 25 mm clear all round only if it is 
1,122 mm long or less. Our vehicle is 1,050 mm, including sonar heads and termination. The tightest position is 
at 55 degrees of tilt, with 39 mm clear. A separate three-dimensional distance check gave the same figure. A 
bare 1,250 mm frame would have no clearance at all. The folded vehicle leaves by the same path, tail first.
TM-3 inspection vehicle design report, 27 March 2026    Page 4

--- page 5 of 9 ---
Figure 3. Five positions through MW-1, drawn to scale. Least clearance to the lining in mm, calculated in three dimensions, from 
left to right: 96, 59, 39, 80 and 245 mm.
In the 30 degree miters the nose clears the wall by 38 mm, and the arms need a reach of 901 mm against the 
920 mm available.
4.5 Trim (item 2.7)
Mass is 83 kg and net weight in water is 0.7 kg, against a limit of 1.2 kg. We trim slightly heavy so that a dead 
vehicle rests on the invert, away from the manway necks. Trim is set in fresh water with stainless plates. With a 
flooded housing the lift at the hoist is 94 kg, against 200 kg rated.
5. Survey performance
Scope
How it is met
P1 Whole interior
The vehicle is launched, then poled back toward GV-11 until the nose is at the MW-1 centerline, so the first 
pipe length is scanned. At GV-12 it closes on the seat flange at 0.03 m/s, so that the front sonar alone keeps 
the spacing over the last 0.3 m.
P2 Profile
One PS-110 takes 1.5 s per turn and would need over 12 hours for one pass. Three share the work. Their scan 
planes are spaced so that the turns interleave at 47.5 mm. The odometer triggers the scans, so a change of 
speed does not open a gap. The speed limit is 0.095 m/s and we plan 0.09. At the miters the vehicle runs at 
half speed. The middle sonar runs at 2.0 MHz and the other two fire in turn, so they do not hear each other.
P3 Video
The camera looks forward into water the tracks have not touched. At each of the 119 field joints the vehicle 
stops for the 12 s sweep. We allow 8 s more to line up and restart. Profiling and video are both done on the 
way out, because the water behind the vehicle will be black.
P4 Location
The odometer drifts 1.5 percent, which would be 70 ft by GV-12. It is therefore reset at every joint against the 
lay schedule. The worst error is 0.76 ft. The pieces of unusual length (12, 16, 20, 24 and 36 ft) confirm that the 
joint count is right. The winch counter is a cross-check only.
P5 Lining
Track pressure is 5.7 psi. No metal touches the lining. The tether turns the manway edge on the roller guide.
One point has to be proven by test. Three 8 mm struts cross the view of the second and third sonars. They 
should weaken the echo over 3 to 5 degrees and not block it, and no point on the wall is shaded for two sonars 
at once. If an echo is lost, the spacing in those narrow strips would be up to 95 mm. We will check this in a test 
pipe before the factory demonstration and slim the struts if needed.
6. Operating plan for the shutdown
Clock, 8 to 9 Nov 2026
Activity
By
19:00 to 21:00
Close valves, lock out, depressurize; open MW-1
Authority
21:00 to 21:30
Lower the vehicle with power off and turn it into the pipe. Check trim. Pole it back to 
the start point. Power up and check sonar and video. Cut the power and confirm 
the arms fold within 4 s. Extend, move clear of the neck, isolate, fit the manway 
guide.
Contractor
21:30 to 02:33
Outbound survey at 0.09 m/s, winch at 150 N, 119 joint holds
Contractor
02:33 to 02:38
Scan to the GV-12 seat flange, check the record, turn round
Contractor
TM-3 inspection vehicle design report, 27 March 2026    Page 5

--- page 6 of 9 ---
Clock, 8 to 9 Nov 2026
Activity
By
02:38 to 04:49
Return at 0.18 m/s under its own power, winch keeping pace
Contractor
04:49 to 06:00
Time in hand: 71 min
06:00 to 06:20
Remove the guide, fold the arms, lift out. Count all parts.
Contractor
06:20 to 08:00
Close MW-1, fill, pressurize, hand over
Authority
08:00 to 09:00
Authority reserve, not used
Authority
If the vehicle comes home on time, the lift-out starts early and the time goes back to the Authority.
Check points on the way out. The survey chief compares the clock with this table at each bend.
Point
Laid distance
Planned
Latest
PI-2, foot of west slope
144 ft
21:40
22:37
Start of long curve
1,200 ft
22:49
23:45
End of long curve
2,360 ft
00:04
01:00
PI-3
3,016 ft
00:47
01:43
PI-4
3,656 ft
01:29
02:25
PI-5, foot of east slope
4,412 ft
02:18
03:14
GV-12
4,640 ft
02:33
03:30
Turn-back rule. At 03:30 the vehicle starts home from wherever it is. From GV-12 it is then back at MW-1 by 
05:41 under its own power, or by 05:38 on the winch at 0.20 m/s.
Joint stops are the main time risk. TM-1 overran by two hours on stops. Here each joint is allowed 20 s, and 
the time in hand is used up if the average reaches 56 s. The pilot runs the stop from a fixed sequence, 
rehearsed at the factory demonstration.
Three sonars are needed for the same reason. Two would put the plan 40 minutes over the window. With 
every allowance removed, two sonars would still finish one minute late.
Crew. Four people: pilot and survey chief, sonar and video operator, winch operator (Jeffrey Black), and tether 
and vault attendant. The winch post is continuous for over seven hours, so a second person must be trained to 
hold the 150 N setting. We assume vault entry is under the Authority's permit.
7. How the vehicle is brought back
Nothing has to work on the vehicle for it to come home. With the power cut, the arms fold, the vehicle is close 
to weightless, and the tether is strong enough by a factor of 33.
If this happens
We do this
Vehicle loses power, or the insulation 
monitor trips
Arms fold by themselves. Try one restart within 10 minutes. If it fails, tow home.
Control link is lost
Cut the power at the surface. Arms fold. Tow home.
One track drive fails and locks
Cut the power and tow home. Driving on would scrub the locked track along the lining.
Arms do not fold on command
Drive back under power. At MW-1, cut the power and free the arm from the manway 
with a pole tool before lifting.
Tracks slip near GV-12
Use the slip procedure in section 4.1. If it fails twice, turn back and report the station 
reached.
One sonar fails
Continue on two at about 0.06 m/s if the vehicle is past 1,700 ft. Before that, return and 
decide at MW-1 whether a partial survey is worth the remaining time.
Winch or site power fails
The tether needs about 150 N (34 lb). The crew can haul the vehicle in by hand.
Towing tension rises to 1,200 N
The winch trips. Pay out a little, let the vehicle settle, and pull again. The winch is rated to 
3,000 N if more is needed, with the Director's agreement.
TM-3 inspection vehicle design report, 27 March 2026    Page 6

--- page 7 of 9 ---
All fasteners are captive or wired. Parts and tools are counted in and out of the vault.
8. Return to drinking-water service

Oil. The track drives and arm gearboxes come filled with ISO 22 hydraulic oil, which is not acceptable here. 
They will be ordered with food-grade oil (NSF H1 registered). The makers offer other fills at no charge.

No lead. The standard trim weights and the crawler ballast are lead. We use 316 stainless plates.

Wetted materials are polyurethane, UHMW polyethylene, 6061-T6 aluminum, 316 stainless and sealed 
syntactic foam. The register does not record drinking-water certification. We will ask each maker for 
NSF/ANSI/CAN 61 evidence and give the Authority the list before the factory demonstration.

Cleaning. This vehicle and tether have not been in any other water. They are washed and disinfected in the 
yard, travel covered, and are disinfected again at the vault. The tether is wiped with disinfectant as it pays 
out. We propose a chlorine solution of 200 mg/L and ask the Authority to confirm its own procedure.

Electrical safety. The 600 V supply is isolated from ground and trips on an insulation fault. It stays off while 
anyone is at the water.
9. Assumptions and points to confirm

MW-2. C-101 lists no openings between MW-1 and GV-12 except the air release at PI-6, but MW-2 was 
built at sta 45+60. We assume its neck is still open to the pipe. The Authority is asked to say how it was 
closed inside.

Outlines. The register gives mass and volume for the sonars, camera, lights, junction box and termination, 
but no dimensions. They are drawn to the register volume. We will obtain the makers' drawings before 
metal is cut. There is 72 mm of length to spare before the clearance falls below 25 mm.

RA-2. The maker is to confirm that the three arms have separate gearboxes and can be pushed in by hand.

Manway guide. We assume it can be fitted after the vehicle is in the pipe and removed before it comes 
out, within the launch and lift-out times. This is to be rehearsed in the yard.

Tests before 25 September 2026: tether weight in fresh water; payout tension with the new tether, all 
layers; trim and level in the tank; power-cut folding; pull on wet mortar lining; passage through a mock-up 
of MW-1; sonar coverage in a test pipe; full joint-stop rehearsal.
Items outside the approved register
The design does not depend on either of these.

Powered tether feeder at the manway guide. The whole propulsion shortfall comes from the winch's 150 
N minimum. A feeder that delivered the tether at 100 N would raise the factor at GV-12 to 2.5 and remove 
the deviation. It would have to be found, priced and tested.

Neck edge guard. A 5 mm UHMW polyethylene split collar, shop-made, protects the lining edge if the hoist 
swings. Clearance with it fitted is 36 mm.
TM-3 inspection vehicle design report, 27 March 2026    Page 7

--- page 8 of 9 ---
Annex A. Internal: for the Director of Engineering. Remove before issue to the 
Authority.
A.1 Decisions needed from you
1.
Accept or reject the deviation on ES-210 item 2.1 (1.69 at GV-12, below 2.0 for the last 228 ft). ES-210 
section 6 asks for this in writing before fabrication. I recommend acceptance: running out of margin costs 
survey length, not the vehicle.
2.
Release of orders. The tether has the longest lead, 14 weeks. It must be ordered by 8 May 2026 to leave 
six weeks for assembly and tests before the demonstration on 25 September. The Authority's comments 
are due by 24 April, so you can wait for them and still meet that date.
3.
Budget with no contingency. Purchased hardware comes to $284,249 against $285,000, leaving $751. 
There are no spares, and any price increase puts us over. If the FR-12 frame on the shelf is already paid for, 
cutting it to 1,000 mm would release the $7,500 for FR-10. I have not counted on this.
4.
Tether feeder. Say whether you want Kevin to look for one. It is the only way I have found to reach 2.0, 
and it would need money outside this request.
A.2 Views from the field and the shop
View
Position
Reason
Raymond: use CR-4 again
Disagree
TM-1 was dead level. CR-4 cannot hold the 18 or 30 degree slopes here at 
the lowest measured friction, and its ballast is lead.
Raymond: one launch, no tow
Agree
The plan is one launch, out and back under its own power. Towing is for 
failures only.
Raymond: video on the way back 
was useless
Agree
All video and profiling is outbound. I have left out the rear camera (CF-2), 
which saves $2,900.
Raymond: counter and vehicle 
disagreed by 11 m
Agree
Location comes from the odometer, reset at each joint against the lay 
schedule.
Raymond: stops cost 2 hours
Agree
20 s per joint is in the plan, and 71 min is in hand.
Raymond: Jeffrey can hold the low 
setting all night
Agree, and the design 
needs it
Please have him told formally: 150 N throughout, stop at 190 N. He also 
needs a trained relief.
Kevin: RA-1 grips harder and keeps 
its grip
Right on grip, 
disagree on use
Its grip when power drops is the problem. It would take 4,945 N to drag 
home. RA-2 cannot slide down a slope when it lets go, because the vehicle 
weighs under 1.3 kg in water.
Kevin: TC-11 is the neutral tether
Disagree
It is neutral in seawater. In fresh water it weighs 12.7 g/m. It would save 
$6,400 and lower the factor to 1.36. Its heavier copper is a real advantage, 
but TC-14 already gives 510 V.
Kevin: use the 1,250 mm FR-12 
frame
Disagree at that 
length
The diameter fits, but the length cannot make the turn: there is no 
clearance even before the sonars are added. A 1,000 mm frame is needed. 
Its five-week lead does not hold up the build, because the tether takes 14 
weeks.
TM-3 inspection vehicle design report, 27 March 2026    Page 8

--- page 9 of 9 ---
A.3 Order list
Item
Description
Qty
USD each
USD
Lead 
(wk)
Order by
TC-14
Tether, one uncut 1,600 m reel (m)
1,600
38
60,800
14
May 8
RA-2
Radial arm set, food-grade oil fill
1
46,000
46,000
12
May 22
DT-3
Track module, food-grade oil fill
3
12,400
37,200
8
Jun 19
PS-110
Profiling sonar: two at 1.35 MHz, one at 2.0 MHz
3
19,800
59,400
10
Jun 5
CT-8
Pan-tilt-zoom camera
1
13,600
13,600
8
Jun 19
LT-4
LED light
2
950
1,900
4
Jul 17
MC-1
Tilt sensor (compass not used)
1
850
850
3
Jul 24
OD-1
Idler-wheel odometer
1
2,400
2,400
5
Jul 10
PS-600
Surface supply, 600 V DC, 4 kW
1
14,700
14,700
8
Jun 19
LIM-1
Line-insulation monitor with trip
1
2,900
2,900
4
Jul 17
VC-600
Vehicle converter
1
4,200
4,200
8
Jun 19
PH-2
Electronics housing
1
21,000
21,000
12
May 22
JB-2
Junction box and harness
1
3,800
3,800
6
Jul 3
TT-1
Tether termination with swivel
1
4,400
4,400
6
Jul 3
FR-10
Frame, 1,000 mm rails
1
7,500
7,500
5
Jul 10
SK-1
UHMW-PE runners
1
1,150
1,150
3
Jul 24
BF-19
Syntactic foam (L)
34.6
62
2,145
6
Jul 3
BW-3
Trim plate, 316 stainless (3 fitted, 5 spare)
8
38
304
2
Jul 31
Total purchased hardware (approved $285,000)
284,249
Order-by dates put every part in Miami by 14 August 2026, six weeks before the factory demonstration. The six weeks are 
my assumption. Prices and lead times are from AR-12 issue 9.
TM-3 inspection vehicle design report, 27 March 2026    Page 9
```

## TM-3\_vehicle\_general\_arrangement.pdf

[Open the file](output/TM-3_vehicle_general_arrangement.pdf) · PDF, 71 KB

```
STOWED - SIDE ELEVATION
SCALE 1:5. Entry and withdrawal condition. Nose (up-station end) to the right.
520 ARM SET
113
112 WINDOW
655 NOSE TO ARM CENTER
1,000 FRAME RAILS
1,050 OVERALL  [41.3 in]
DIA. 380 STOWED
A
B
C
STOWED - NOSE
SCALE 1:5. Seen from in front.
HEAD B
CAMERA
HEAD A
LT
LT
HEAD C is on the axis, behind B.
Runners and rails at 12, 4 and 8 o'clock.
STOWED - SECTION AT ARM SET
SCALE 1:5. PH-2 in the 220 mm bore.
380 [15.0 in]
PH-2
DIA. 215
Tracks at 2, 6 and 10 o'clock.
Foam between the arms not shown.
WORKING POSITION - SIDE ELEVATION IN THE 36-INCH MAIN
SCALE 1:5. Arms out, vehicle on the pipe axis. Upper two tracks appear at half height because they sit 60 degrees from the crown.
870 CLEAR  [34.25 in]
380 PAD
47.5
190
200 to 300
FIELD JOINT BEING SWEPT
CAMERA VIEW
TC-14 TETHER,
DIA. 24.5  (14)
SCAN PLANES A, B, C
PH-2 HOUSING
FOAM
FOAM
SONAR C
SONAR B
SONAR A
CAMERA
LIGHT
TRACK DT-3
TRACK DT-3
JB-2
RADIAL ARM RA-2
ODOMETER
UP-STATION, TO GV-12  >
WORKING POSITION - SECTION
SCALE 1:5. Looking up-station, at the arm center.
MANWAY OPENING
+/- 41 DEG (MW-1, MW-2)
PH-2
PIPE BORE
DIA. 870
900 N
PER ARM
Contact pressure 5.7 psi (limit 50 psi). Arm reach 380 to 920 mm dia.; needed 870 to 901.
PASSING THE ACCESS MW-1 - FIVE POSITIONS
SCALE 1:10. Vehicle drawn as its full stowed envelope, 1,050 x dia. 380. Entry runs left to right; withdrawal is the same path in reverse, tail first. Clearance is the least 3D distance to lining at each position (required: 25).
1  VERTICAL.  LEAST CLEARANCE 96
2  TILT 75.  LEAST CLEARANCE 59
3  TILT 55 - TIGHTEST.  LEAST CLEARANCE 39
4  TILT 30.  LEAST CLEARANCE 80
5  IN THE PIPE.  LEAST CLEARANCE 245
571.5 BORE  [22.5 in]
457 [18 in]
870
30-DEGREE MITER (PI-1)
SCALE 1:10. Front of the track pads at the miter, the tightest place for the nose.
38 CLEAR
PARTS LIST
ITEM
QTY
REGISTER NO.
DESCRIPTION
1
3
PS-110
Profiling sonar: A, C 1.35 MHz; B 2.0 MHz
2
1
CT-8
Pan-tilt-zoom color camera
3
2
LT-4
LED light
4
1
RA-2
Radial arm set, 900 N per arm, folds on power loss
5
3
DT-3
Track module, pad 60 x 380
6
1
PH-2
Electronics housing; VC-600 and MC-1 inside
7
1
OD-1
Idler-wheel odometer, on upper left track module
8
1
JB-2
Junction box and harness
9
1
TT-1
Tether termination with swivel
10
1
FR-10
Frame, 6061-T6, three rails x 1,000
11
34.6 L
BF-19
Syntactic foam, sealed: three rings, and between arms
12
1 set
SK-1
UHMW-PE runners, three, gapped at scan planes
13
3
BW-3
316 stainless trim plates, at tail (not shown)
14
1,600 m
TC-14
Tether, dia. 24.5
-
1
PS-600 + LIM-1
Surface supply 600 V DC with insulation trip
-
1
HW-1700
Company winch, level wind set to 24.5
MAIN DATA
Mass in air / displaced volume
83 kg / 82 L
Net weight in job water
+0.7 kg (limit +/- 1.2 kg)
Arm preload / traction at lowest friction
900 N per arm / 810 N
Outbound / return speed
0.09 / 0.18 m/s
Load at 48 V / supply
758 W / 600 V DC
NOTES
1. Dimensions in millimeters; inches in brackets. Do not scale from a reduced print. Full size sheet 22 x 34 in.
2. Pipe and manway from C-102 Rev C and its CAD file. The register gives mass and volume but no outline for
    PS-110 (drawn dia. 120 x 133), CT-8 (dia. 130 x 120), LT-4, JB-2 and TT-1. Outlines are drawn to the register
    volume. Confirm with the makers' drawings before cutting metal.
3. Rails are necked to dia. 8 through the window between x = 170 and 280 from the nose. Cables run behind
    the rails. Nothing else crosses scan planes B and C.
4. No metal part touches the lining. Tracks are urethane; runners are UHMW-PE. No lead anywhere.
5. Every fastener captive or wired. Count in, count out.
6. Lift with two slings from the tail frame plate. The tether is not the lifting line.
7. Manway guide is fitted after the vehicle is in the pipe and removed before it comes out.
8. Power is off until the vehicle is in the pipe and people are clear of the water.
A
B
C
D
E
F
G
TAMIAMI CONDUIT INSPECTION, INC.  -  MIAMI, FLORIDA
TM-3 HARBOR CROSSING - INSPECTION VEHICLE
GENERAL ARRANGEMENT: STOWED, WORKING, PASSING THE ACCESS
DRAWN
CHECKED
APPROVED
DATE
27 MAR 2026
SIZE
ANSI D, 22 x 34
SCALE
1:5 AND 1:10
DRAWING NO.
REV / SHEET
0  /  1 OF 1
1
1
1
2
3
11
6
5
5
4
8
9
11
10
12
5
4
7
8
```
