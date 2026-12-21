# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FRB-26-031\_core\_leak\_RevB.pdf

[Open the file](inputs/FRB-26-031_core_leak_RevB.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
FRB-26-031 Rev B   HAI internal
Page 1
FAILURE REVIEW BOARD REPORT FRB-26-031
Article
PTMU S/N 001, P/N 417-1000
Test
Pressure cycling, Specification 417-SP-001 para 3.2.7.4, 25,000 cycles at 0 to 62 psig, 450 F inlet
Event
External leak, heat exchanger core, 21 April 2026, 09:14
Board
E. Li (chair), D. Ramirez, W. Welch, Quality, Materials Laboratory
Report
Revision B, 7 May 2026. Replaces Revision A, 29 April 2026.
Distribution
HAI internal. A customer copy goes out through Contracts.
1. Event
Cycling began on 30 March on the hot air rig. At cycle 11,840 the rig tripped on low outlet pressure. A leak of 0.9
lbm/min was found at the hot-side inlet header of core S/N 1, at the header-to-corebar corner nearest the mounting
lug. The specification allows no external leakage above 0.02 lbm/min up to 25,000 cycles. The test was stopped. The
article was removed on 22 April.
2. Test history of S/N 001
Test
Para
Dates
Result
Proof pressure, 1.5 x
3.2.7.1
16-27 Feb 26
Passed
Vibration, three axes
3.2.7.3
2-20 Mar 26
Passed. 0.4 percent shift in second mode,
within limits
Pressure cycling
3.2.7.4
30 Mar-21 Apr 26
Stopped at 11,840 of 25,000 cycles
3. Findings
3.1 Dye penetrant and sectioning show a fatigue crack 31 mm long. It starts at the toe of the header fillet on the inner
surface and runs through the 2.0 mm header wall. Striation count gives about 9,000 cycles of growth.
3.2 The braze joint next to the crack is sound. Fillet size, gap and void fraction (1.8 percent against 5 percent allowed)
conform to drawing 417-2200 Rev A. Header material and hardness conform.
3.3 The header fillet radius measured 1.5 mm. Drawing 417-2200 Rev A calls for 1.5 mm, plus or minus 0.2.
3.4 A refined finite element model with the measured thermal gradient gives a peak strain range at the fillet 1.7 times
the figure in the preliminary stress report. Predicted life is 8,000 to 14,000 cycles.
3.5 Cores S/N 2 to 6 were checked by coordinate measurement and leak test. All conform to Rev A. None leaks.
4. Cause
Low-cycle thermal fatigue at the hot-side header fillet. The preliminary stress report used a uniform metal
temperature and did not capture the gradient near the lug.

--- page 2 of 2 ---
FRB-26-031 Rev B   HAI internal
Page 2
5. Configuration
5.1 Cores were made by Salt River Thermal Products to PO 61544, build to print, drawing 417-2200 Rev A. The
supplier has no design responsibility. Supplier warranty under the PO covers conformance to drawing, material and
workmanship.
5.2 Where the cores are now:
Core S/N
Location
1
Removed from PTMU S/N 001, sectioned
2
Installed, PTMU S/N 002
3
Installed, PTMU S/N 003
4
Installed, PTMU S/N 004
5, 6
Stores, bin Q14
5.3 Effectivity: all PTMU serial numbers. Rev A cores are not to be flown or counted toward qualification.
6. Corrective action under study
6.1 Redesign. Header fillet to 4.0 mm, local wall to 3.2 mm, lug moved 18 mm outboard. Drawing 417-2200 Rev B.
Work began 4 May. Release is planned three weeks later. The external envelope is unchanged.
6.2 Repair. Braze build-up of the Rev A fillet to about 3 mm. The Materials Laboratory has made two coupons. There
is no fatigue data on the build-up alloy at 450 F.
6.3 The change to the header alters core stiffness and mass at the lug. Proof, vibration and pressure cycling must be
run again on the new core.
7. Qualification sequence
7.1 Qualification test procedure 417-QTP-001 sets Phase A (proof, vibration, pressure cycling), Phase B
(thermal/altitude) and Phase C (1,000 h endurance). Phase C follows Phase B on the same article. Phases B and C
may be run on a second article at the same configuration while Phase A is in work.
7.2 Phase B is six weeks in the chamber without a break. A stop of more than 48 h restarts the count. The PTMU with
its ducting occupies 1.1 m3.
7.3 Phases B and C on S/N 001 and S/N 002 are on hold. EMI and power quality on S/N 002 are not affected by the
core.
8. Open items
No.
Action
Owner
Due
1
Release 417-2200 Rev B
E. Li
22 May 26
2
Recovery options and estimate
D. Ramirez
8 May 26, done
3
Decide recovery path
S. Oliver
open
4
Scrap tags, cores S/N 1 to 6, on release of Rev B or on rejection of repair
W. Welch
open
5
Customer brief through Contracts
D. Perez
open
Signed for the Board: E. Li, 7 May 2026
```

## FRB-26-031\_recovery\_options\_R2.xlsx

[Open the file](inputs/FRB-26-031_recovery_options_R2.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| FRB-26-031 core leak, recovery options, Rev 2, 8-May-26 |   |   |   |   |
|---|---|---|---|---|
| D. Ramirez / E. Li.  Cost is the sum of the task estimates on each tab, burdened at CY26 rates. |   |   |   |   |
| Path | What it is | Weeks from 4-May to re-enter Phase B (thermal/altitude) | Task cost | Notes |
| A | Redesign header. New cores on standard lead. Repeat Phase A on S/N 001, then B and C on S/N 001. | 32 | 731500 | One test article, one crew. Lowest cost of the two redesign paths. |
| B | Redesign header. New cores expedited. S/N 001 repeats Phase A while S/N 002 starts Phase B at the same time. | 14 | 1030500 | Second crew on swing shift. Supplier slot is held to 29-May. |
| C | Keep the Rev A core. Braze-build-up repair on the header, clear the rest by similarity and analysis. | 11 | 550900 | Cheapest. Needs Kittredge airworthiness to accept similarity in place of test. |

**Sheet: Path A**

| Path A task estimate |   |   |   |   |
|---|---|---|---|---|
| # | Task | Weeks | Resources | Cost, CY26 burdened |
| 1 | Header redesign, stress, drawing 417-2200 Rev B release | 3 | MECH 620 h; SYS 140 h | 131494 |
| 2 | Core fabrication, standard lead, qty 2 (see quote) | 20 | Material raw 161,600 | 184725 |
| 3 | First article inspection of new cores | in above | MECH 60 h; TECH 40 h | 14713 |
| 4 | Remove and replace core, S/N 001 and 002. Per unit: TECH 190 h, MECH 36 h | 2 | TECH 380 h; MECH 72 h | 54983 |
| 5 | Repeat proof, vibration, pressure cycling on S/N 001 (1 + 2 + 4 wk) | 7 | TEST 860 h; TECH 1,040 h; ODC raw 54,000 | 314928 |
| 6 | Update qualification stress report | with teardown | MECH 180 h | 30649 |
|   | Total |   |   | 731492 |

**Sheet: Path B**

| Path B task estimate |   |   |   |   |
|---|---|---|---|---|
| # | Task | Weeks | Resources | Cost, CY26 burdened |
| 1 | Header redesign, stress, drawing 417-2200 Rev B release | 3 | MECH 620 h; SYS 140 h | 131494 |
| 2 | Core fabrication, expedited, qty 2 (see quote) | 9 | Material raw 279,360 | 319336 |
| 3 | First article inspection of new cores | in above | MECH 60 h; TECH 40 h | 14713 |
| 4 | Remove and replace core, S/N 001 and 002. Per unit: TECH 190 h, MECH 36 h | 2 | TECH 380 h; MECH 72 h | 54983 |
| 5 | Repeat proof, vibration, pressure cycling on S/N 001 (1 + 2 + 4 wk). Phase B starts on S/N 002 in parallel | 7, parallel | TEST 860 h; TECH 1,040 h; ODC raw 54,000 | 314928 |
| 6 | Second crew, swing shift, and second rig set-up | with above | TEST 480 h; TECH 560 h; ODC raw 22,000 | 164422 |
| 7 | Update qualification stress report | with teardown | MECH 180 h | 30649 |
|   | Total |   |   | 1030525 |

**Sheet: Path C**

| Path C task estimate |   |   |   |   |
|---|---|---|---|---|
| # | Task | Weeks | Resources | Cost, CY26 burdened |
| 1 | Braze build-up repair development, repair of one core from stores and fit to S/N 001 | 4 | MECH 340 h; TECH 260 h | 87124 |
| 2 | Similarity and fatigue analysis package | in above | MECH 520 h; SYS 160 h | 118171 |
| 3 | Repeat proof, vibration, pressure cycling on S/N 001 (1 + 2 + 4 wk) | 7 | TEST 860 h; TECH 1,040 h; ODC raw 54,000 | 314928 |
| 4 | Update qualification stress report | with teardown | MECH 180 h | 30649 |
|   | Total |   |   | 550872 |

**Sheet: Supplier quote**

| Salt River Thermal Products, quotation SRQ-2611, 7-May-26, valid to 29-May-26 |   |   |   |
|---|---|---|---|
| Core assembly, drawing 417-2200 Rev B (draft). Prices raw, FOB Phoenix. |   |   |   |
| Item | Qty | Unit price | Terms |
| Core, Rev B, one release, 1-4 pieces | 1-4 | 46800 | 20 weeks from release of drawing and order |
| Core, Rev B, one release, 5-8 pieces | 5-8 | 41500 | 20 weeks from release of drawing and order. Split delivery accepted at the same price. |
| Tooling change and NRE | 1 lot | 68000 | Due at order. Non-refundable. |
| Expedite slot fee | 1 lot | 85000 | 9 weeks from release. Holds furnace slot, up to 2 cores. Non-refundable. Slot held to 29-May-26 without order. |
| Expedite surcharge | per expedited core | 35% | On the unit price of expedited cores only. |
| Cancellation |   |   | After braze start 100% of unit price. Before braze start 40%. |

## HAI\_forward\_rates\_CY26-27.xlsx

[Open the file](inputs/HAI_forward_rates_CY26-27.xlsx) · Excel workbook, 6 KB

**Sheet: Forward rates**

| Harquahala Aerosystems, Inc.   Forward pricing rates, CY2026-CY2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| HAI PROPRIETARY. Not for release outside HAI. Submitted direct to DCMA under FPRP 26-01, 9-Jan-26. Rate years are calendar years. |   |   |   |   |   |
| Code | Labor category | Direct \$/h CY26 | Burdened \$/h CY26 | Direct \$/h CY27 | Burdened \$/h CY27 |
| PM | Program management | 74.1 | 192.33 | 76.69 | 204.77 |
| PLN | Planner / program control | 46.2 | 119.92 | 47.82 | 127.68 |
| SYS | Systems engineer | 71.35 | 185.19 | 73.85 | 197.19 |
| MECH | Mechanical / aero engineer | 65.6 | 170.27 | 67.9 | 181.3 |
| ELEC | Electrical engineer | 67.45 | 175.07 | 69.81 | 186.4 |
| SW | Software engineer | 70.1 | 181.95 | 72.55 | 193.72 |
| TEST | Test engineer | 61.8 | 160.41 | 63.96 | 170.78 |
| TECH | Technician / assembler | 39.4 | 112.43 | 40.78 | 119.7 |
| Indirect rates |   | CY26 |   | CY27 |   |
| Fringe, on direct labor |   | 0.365 |   | 0.371 |   |
| Engineering overhead, on labor + fringe |   | 0.71 |   | 0.742 |   |
| Manufacturing overhead (TECH only) |   | 0.88 |   | 0.915 |   |
| Material and subcontract handling |   | 0.028 |   | 0.03 |   |
| G&amp;A, on total cost input |   | 0.112 |   | 0.118 |   |
| Factor, material and subcontract |   | 1.1431 |   | 1.1515 |   |
| Factor, ODC and travel (G&amp;A only) |   | 1.112 |   | 1.118 |   |
| Burdened labor = direct x (1+fringe) x (1+overhead) x (1+G&amp;A). Fee not included. |   |   |   |   |   |

## JobCost\_2004417\_2026-04.csv

[Open the file](inputs/JobCost_2004417_2026-04.csv) · CSV table, 111 KB

| Period | PostDate | WorkDate | Job | CA | WP | EOC | Src | Ref | EmpID\_Vendor | LaborCat | Hours | RawCost | FringeOH\_MH | GA | TotalCost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04 | 2026-04-01 |   | 2004417 | 2.2 | 2.2-04 | MATL | JE | JE-0426-007 | Salt River Thermal Products |   |   | -82600.00 | -2312.80 | -9510.23 | -94423.03 |
| 2026-04 | 2026-04-01 |   | 2004417 | 3.1 | 3.1-04 | MATL | JE | JE-0426-009 | Mesa Circuit Works |   |   | -11840.00 | -331.52 | -1363.21 | -13534.73 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-10412-14 | 10412 | PM | 7.5 | 579.68 | 773.38 | 151.54 | 1504.60 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-10412-14 | 10412 | PM | 7.0 | 541.03 | 721.82 | 141.44 | 1404.29 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-10412-14 | 10412 | PM | 6.0 | 463.74 | 618.70 | 121.23 | 1203.67 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-10877-14 | 10877 | PM | 6.5 | 475.54 | 634.44 | 124.32 | 1234.30 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-10877-14 | 10877 | PM | 8.0 | 585.28 | 780.85 | 153.01 | 1519.14 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-10877-14 | 10877 | PM | 7.5 | 548.70 | 732.05 | 143.44 | 1424.19 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-11503-14 | 11503 | PM | 7.5 | 530.48 | 707.74 | 138.68 | 1376.90 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-11503-14 | 11503 | PM | 7.0 | 495.11 | 660.55 | 129.43 | 1285.09 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-11503-14 | 11503 | PM | 6.5 | 459.75 | 613.38 | 120.19 | 1193.32 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-12260-14 | 12260 | PLN | 6.0 | 282.60 | 377.03 | 73.88 | 733.51 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-12260-14 | 12260 | PLN | 6.0 | 282.60 | 377.03 | 73.88 | 733.51 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-12260-14 | 12260 | PLN | 4.0 | 188.40 | 251.35 | 49.25 | 489.00 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-13044-14 | 13044 | PLN | 6.0 | 268.14 | 357.74 | 70.10 | 695.98 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-13044-14 | 13044 | PLN | 6.5 | 290.49 | 387.56 | 75.94 | 753.99 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.1 | 1.1-01 | LABOR | TS | TS-13044-14 | 13044 | PLN | 4.0 | 178.76 | 238.49 | 46.73 | 463.98 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-10951-14 | 10951 | SYS | 6.0 | 431.52 | 575.71 | 112.81 | 1120.04 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-10951-14 | 10951 | SYS | 5.5 | 395.56 | 527.74 | 103.41 | 1026.71 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-11820-14 | 11820 | SYS | 4.5 | 323.06 | 431.01 | 84.46 | 838.53 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-11820-14 | 11820 | SYS | 5.5 | 394.85 | 526.79 | 103.22 | 1024.86 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-11820-14 | 11820 | SYS | 5.5 | 394.85 | 526.79 | 103.22 | 1024.86 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-12466-14 | 12466 | SYS | 5.5 | 406.17 | 541.89 | 106.18 | 1054.24 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-12466-14 | 12466 | SYS | 4.5 | 332.32 | 443.36 | 86.88 | 862.56 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-12466-14 | 12466 | SYS | 5.0 | 369.25 | 492.63 | 96.53 | 958.41 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-13107-14 | 13107 | SYS | 5.0 | 345.25 | 460.62 | 90.26 | 896.13 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-13107-14 | 13107 | SYS | 5.0 | 345.25 | 460.62 | 90.26 | 896.13 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 1.2 | 1.2-01 | LABOR | TS | TS-13107-14 | 13107 | SYS | 5.5 | 379.77 | 506.67 | 99.28 | 985.72 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-11144-14 | 11144 | MECH | 5.5 | 372.79 | 497.36 | 97.46 | 967.61 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-11144-14 | 11144 | MECH | 4.5 | 305.01 | 406.93 | 79.74 | 791.68 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-11144-14 | 11144 | MECH | 5.0 | 338.90 | 452.14 | 88.60 | 879.64 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-11632-14 | 11632 | MECH | 6.0 | 408.30 | 544.73 | 106.74 | 1059.77 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-11632-14 | 11632 | MECH | 5.0 | 340.25 | 453.94 | 88.95 | 883.14 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-11632-14 | 11632 | MECH | 4.5 | 306.22 | 408.54 | 80.05 | 794.81 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-12703-14 | 12703 | MECH | 6.5 | 412.43 | 550.24 | 107.82 | 1070.49 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-12703-14 | 12703 | MECH | 5.5 | 348.98 | 465.59 | 91.23 | 905.80 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-12703-14 | 12703 | MECH | 5.5 | 348.98 | 465.59 | 91.23 | 905.80 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-20318-14 | 20318 | TECH | 7.0 | 272.72 | 427.13 | 78.38 | 778.23 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-20318-14 | 20318 | TECH | 5.0 | 194.80 | 305.10 | 55.99 | 555.89 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-20318-14 | 20318 | TECH | 7.5 | 292.20 | 457.64 | 83.98 | 833.82 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-20744-14 | 20744 | TECH | 7.0 | 269.78 | 422.53 | 77.54 | 769.85 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-20744-14 | 20744 | TECH | 5.5 | 211.97 | 331.99 | 60.92 | 604.88 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 2.1 | 2.1-04 | LABOR | TS | TS-20744-14 | 20744 | TECH | 6.5 | 250.51 | 392.35 | 72.00 | 714.86 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 2.2 | 2.2-05 | LABOR | TS | TS-12088-14 | 12088 | MECH | 4.5 | 308.52 | 411.61 | 80.65 | 800.78 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 2.2 | 2.2-05 | LABOR | TS | TS-12088-14 | 12088 | MECH | 5.0 | 342.80 | 457.35 | 89.62 | 889.77 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 2.2 | 2.2-05 | LABOR | TS | TS-12088-14 | 12088 | MECH | 3.5 | 239.96 | 320.14 | 62.73 | 622.83 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-11277-14 | 11277 | ELEC | 6.5 | 455.45 | 607.64 | 119.07 | 1182.16 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-11277-14 | 11277 | ELEC | 8.5 | 595.59 | 794.61 | 155.70 | 1545.90 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-12015-14 | 12015 | ELEC | 6.0 | 412.98 | 550.98 | 107.96 | 1071.92 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-12015-14 | 12015 | ELEC | 7.5 | 516.23 | 688.73 | 134.96 | 1339.92 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-12015-14 | 12015 | ELEC | 6.5 | 447.39 | 596.89 | 116.96 | 1161.24 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-12839-14 | 12839 | ELEC | 7.5 | 527.55 | 703.83 | 137.91 | 1369.29 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-12839-14 | 12839 | ELEC | 7.5 | 527.55 | 703.83 | 137.91 | 1369.29 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-12839-14 | 12839 | ELEC | 8.5 | 597.89 | 797.67 | 156.30 | 1551.86 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-13310-14 | 13310 | ELEC | 6.0 | 420.12 | 560.50 | 109.83 | 1090.45 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-13310-14 | 13310 | ELEC | 7.0 | 490.14 | 653.92 | 128.13 | 1272.19 |
| 2026-04 | 2026-04-06 | 2026-04-01 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-20566-14 | 20566 | TECH | 6.5 | 256.49 | 401.71 | 73.72 | 731.92 |
| 2026-04 | 2026-04-06 | 2026-04-02 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-20566-14 | 20566 | TECH | 5.5 | 217.03 | 339.91 | 62.38 | 619.32 |
| 2026-04 | 2026-04-06 | 2026-04-03 | 2004417 | 3.1 | 3.1-04 | LABOR | TS | TS-20566-14 | 20566 | TECH | 6.0 | 236.76 | 370.81 | 68.05 | 675.62 |

… (839 more rows and more columns in the original file)

## KDA-24-0417\_conformed\_excerpts\_P00009.pdf

[Open the file](inputs/KDA-24-0417_conformed_excerpts_P00009.pdf) · PDF, 15 KB

```
--- page 1 of 6 ---
KDA-24-0417 conformed excerpts through P00009
Page 1
SUBCONTRACT KDA-24-0417
Conformed excerpts through Modification P00009, with Change Direction Letter KDA-CDL-011 and contract
correspondence register. Prepared by HAI Contracts for program use. The signed subcontract governs.
Buyer
Kittredge Defense Aviation, Inc., 4400 Meacham Field Loop, Fort Worth, TX
Seller
Harquahala Aerosystems, Inc., 21600 N. 15th Avenue, Phoenix, AZ
Type
Cost-plus-incentive-fee (CPIF), development. Incrementally funded.
Item
Power and Thermal Management Unit (PTMU), Type IV, P/N 417-1000
Prime contract
U.S. Air Force. DO rating applies.
Effective date
1 October 2024
Buyer subcontract administrator
Doris Flores
Seller contracts manager
Diane Perez
SECTION B SUPPLIES, COST AND FEE
B.1 Line items. 0001 design and development of the PTMU. 0002 qualification of the PTMU to Specification
417-SP-001. 0003 six (6) PTMU units, S/N 001 through 006, of which S/N 001 and 002 are qualification articles and
S/N 003 through 006 are for delivery. 0004 data in accordance with the CDRL.
B.2 Cost and fee (line items 0001 through 0004).
Element
Amount or term
Target cost
$33,500,000
Target fee (8.0 percent of target cost)
$2,680,000
Target cost plus target fee
$36,180,000
Share, allowable cost above target
Buyer 75 percent, Seller 25 percent
Share, allowable cost below target
Buyer 70 percent, Seller 30 percent
Minimum fee (3.5 percent of target cost)
$1,172,500
Maximum fee (12.0 percent of target cost)
$4,020,000
B.3 Adjustment. Target cost, target fee, minimum fee and maximum fee are adjusted only by bilateral modification.
B.4 Funding. This subcontract is incrementally funded. The amount presently available for payment and allotted to
line items 0001 through 0004, including any change directed under Section I, is $31,050,000. Of this amount
$28,750,000 is allotted to cost and $2,300,000 is allotted to fee. Buyer may allot further funds by unilateral
modification. Allotment history is below.
Mod
Date
Allotted, total
Cost
Fee
P00001
1-Oct-24
$5,400,000
$5,000,000
$400,000
P00003
11-Feb-25
$10,800,000
$10,000,000
$800,000
P00006
6-May-25
$19,440,000
$18,000,000
$1,440,000
P00008
14-Oct-25
$31,050,000
$28,750,000
$2,300,000

--- page 2 of 6 ---
KDA-24-0417 conformed excerpts through P00009
Page 2
SECTION C STATEMENT OF WORK (excerpt)
C.3.1 Seller shall design, build and qualify the PTMU. The PTMU comprises an air cycle machine, a plate-fin heat
exchanger core, a digital controller with embedded software, and a power electronics module.
C.3.4 Controller software shall implement the external interfaces defined in the External Interface Control Document,
EICD 417-ICD-003, Revision E.
C.3.6 All six units shall be delivered or dispositioned in the qualified configuration.
C.3.9 Seller shall operate an earned value management system consistent with the guidelines in EIA-748. Formal
validation by the Government is not required at the present value of this subcontract.
SECTION E INSPECTION AND ACCEPTANCE (excerpt)
E.2 Final acceptance follows Buyer approval of the qualification report and completion of the functional and physical
configuration audits (FCA/PCA). Buyer has thirty (30) working days to review the qualification report.
SECTION F DELIVERIES AND PERFORMANCE (excerpt)
F.1 Final acceptance of S/N 003 through 006 and the acceptance data package: 29 January 2027.
F.2 Seller shall tell Buyer in writing, with reasons and a recovery date, when it expects a delivery date in F.1 will not
be met.
F.3 Liquidated damages: none.
SECTION G ADMINISTRATION (excerpt)
G.1 The Subcontract Administrator named on the first page is the only person authorized to direct a change to this
subcontract on behalf of Buyer. Such direction is valid only in writing and signed by the Subcontract Administrator.
G.2 Members of Buyer's engineering, quality and program staff may clarify technical matters within the existing
statement of work. They have no authority to add work or to change cost, fee, schedule or specification.
G.5 Seller's indirect and labor rates. Seller may submit rate data direct to the Defense Contract Management Agency.
Buyer has no right of access to Seller's rate data under this subcontract.
G.7 Interim vouchers are submitted twice a month. Fee is billed at the target rate on incurred cost, subject to
adjustment at completion.
SECTION H SPECIAL TERMS (excerpt)
H.2 Organizational points of contact are in Attachment 4 (not reproduced).
H.4 Basis of qualification. Qualification is by test to Specification 417-SP-001, in the order given in the approved
qualification test procedure. Use of similarity or analysis in place of test requires the prior written approval of Buyer's
Airworthiness Board.
H.7 Buyer's fiscal year for funding purposes ends 30 September.
H.9 Key personnel. Program Manager: Samantha Oliver. Substitution needs fourteen days' notice.

--- page 3 of 6 ---
KDA-24-0417 conformed excerpts through P00009
Page 3
SECTION I CLAUSES INCORPORATED BY REFERENCE (excerpt)
The following clauses are incorporated with the same force and effect as if set out in full, in the version in effect on 1
October 2024. Where the sense requires, "Government" and "Contracting Officer" mean Buyer and Buyer's
Subcontract Administrator, "Contractor" means Seller and "contract" means this subcontract. In FAR 52.215-2 and
52.216-7 "Government" keeps its original meaning.
Clause
Title
Fill-in or note
52.202-1
Definitions
52.203-13
Contractor Code of Business Ethics and Conduct
52.204-21
Basic Safeguarding of Covered Contractor Information Systems
52.211-15
Defense Priority and Allocation Requirements
52.215-2
Audit and Records, Negotiation
52.215-10
Price Reduction for Defective Certified Cost or Pricing Data
52.216-7
Allowable Cost and Payment
52.216-10
Incentive Fee
See B.2 for amounts
52.222-26
Equal Opportunity
52.227-11
Patent Rights, Ownership by the Contractor
52.228-7
Insurance, Liability to Third Persons
52.230-2
Cost Accounting Standards
52.232-22
Limitation of Funds
Applies until the subcontract is
fully funded
52.232-20
Limitation of Cost
Applies once the subcontract is
fully funded
52.242-1
Notice of Intent to Disallow Costs
52.242-15
Stop-Work Order, Alternate I
52.243-2
Changes, Cost-Reimbursement, Alternate V
52.243-7
Notification of Changes
Paragraph (b): 30 calendar days.
Paragraph (d): 30 calendar days
52.244-2
Subcontracts
52.244-5
Competition in Subcontracting
52.245-1
Government Property
52.246-8
Inspection of Research and Development, Cost-Reimbursement
52.249-6
Termination (Cost-Reimbursement)
52.249-14
Excusable Delays
DFARS 252.204-7012
Safeguarding Covered Defense Information
DFARS 252.227-7013
Rights in Technical Data
DFARS 252.234-7002
Earned Value Management System
As tailored by C.3.9
DFARS 252.242-7005
Contractor Business Systems
DFARS 252.246-7007
Counterfeit Electronic Part Detection

--- page 4 of 6 ---
KDA-24-0417 conformed excerpts through P00009
Page 4
SECTION J CDRL A007, COST PERFORMANCE REPORT
Field
Requirement
Title
Cost Performance Report (CPR)
Frequency
Monthly. Data as of the last calendar day of the month.
Due
To the Subcontract Administrator by the 12th working day after month end
Part 1, by control account
Current period and cumulative BCWS, BCWP, ACWP, schedule variance and cost variance. BAC,
EAC and variance at completion. Management reserve, authorized unpriced work and contract budget
base shown separately.
Part 2, estimate at completion
Most likely, best case and worst case, with the basis and assumptions of each. Projected fee at the
most likely case.
Part 3, variance analysis
Required for each control account where cumulative SV or CV exceeds both 10 percent and $100,000,
or variance at completion exceeds both 10 percent and $150,000. SV percent is on BCWS, CV percent
on BCWP, VAC percent on BAC. Give cause, effect on cost and schedule at completion, and
corrective action.
Part 4, schedule
Forecast date for final acceptance (F.1) and what drives it.
Part 5, funding
Funds allotted, cost incurred to date, forecast date at which the allotment is used up, and further funds
required.
Format
Seller format accepted. Dollars burdened through G&A, fee shown separately.
Addressee
doris.flores@kittredge-da.com (changed by P00009, 26-Mar-26)
MODIFICATION RECORD
Mod
Date
Purpose
P00001
1-Oct-24
Award, initial funding
P00002
18-Nov-24
Attachment 2 drawing list corrected
P00003
11-Feb-25
Funding
P00004
27-Mar-25
EICD 417-ICD-003 Rev D to Rev E, no change in cost
P00005
15-Apr-25
Key personnel
P00006
6-May-25
Funding
P00007
21-Aug-25
Specification 417-SP-001 Rev C, vibration spectrum, no change in cost
P00008
14-Oct-25
Funding
P00009
26-Mar-26
CDRL A007 addressee

--- page 5 of 6 ---
KDA-24-0417 conformed excerpts through P00009
Page 5
CHANGE DIRECTION LETTER KDA-CDL-011
Kittredge Defense Aviation, Inc.
21 April 2026
To: Diane Perez, Contracts Manager, Harquahala Aerosystems, Inc.
Subject: Subcontract KDA-24-0417, Changes clause. Ground cart cooling port.
1. Under the Changes clause you are directed to add a ground cart cooling port to the PTMU, as shown on sketch
KDA-SK-2291, and to supply one port adapter for each deliverable unit.
2. Begin on 1 June 2026. Work under this letter is to be complete by 30 September 2026. The port is outside the
qualification configuration.
3. Cost under this letter shall not exceed $480,000 until it is made definite by modification. Fee will be settled at that
time. Submit a priced proposal by 30 June 2026.
4. This letter adds no funds. Work is to be charged to the present allotment.
5. All other terms are unchanged.
Doris Flores
Subcontract Administrator
Kittredge Defense Aviation, Inc.

--- page 6 of 6 ---
KDA-24-0417 conformed excerpts through P00009
Page 6
CONTRACT CORRESPONDENCE REGISTER, KDA-24-0417
Kept by HAI Contracts. Formal letters only. Printed 11 May 2026.
Serial
Date
From
Subject
HAI-417-001
4-Oct-24
HAI
Acknowledgement of award
HAI-417-006
13-Dec-24
HAI
Limitation of Funds, notice under P00001
KDA-417-004
11-Feb-25
KDA
Transmittal, P00003
HAI-417-011
4-Apr-25
HAI
Limitation of Funds, notice under P00003
KDA-417-007
6-May-25
KDA
Transmittal, P00006
HAI-417-015
24-Jun-25
HAI
CDR minutes, transmittal of draft
HAI-417-018
5-Aug-25
HAI
Limitation of Funds, notice under P00006
KDA-417-012
21-Aug-25
KDA
Transmittal, P00007
HAI-417-022
18-Sep-25
HAI
CDR action items closed
KDA-417-015
14-Oct-25
KDA
Transmittal, P00008
HAI-417-027
22-Dec-25
HAI
Qualification test procedure approved copy
HAI-417-029
30-Jan-26
HAI
Key personnel, vacation cover
HAI-417-031
2-Mar-26
HAI
Development test report, CDRL A014
KDA-417-019
26-Mar-26
KDA
Transmittal, P00009
HAI-417-033
16-Apr-26
HAI
CPR, March 2026, CDRL A007
KDA-417-021
21-Apr-26
KDA
Change Direction Letter KDA-CDL-011
HAI-417-034
24-Apr-26
HAI
Notice of qualification test stoppage, S/N 001
HAI-417-035
29-Apr-26
HAI
Acknowledgement of KDA-CDL-011
```

## PMO-DI-014\_RevF\_earned\_value.docx

[Open the file](inputs/PMO-DI-014_RevF_earned_value.docx) · Word document, 38 KB

#### PMO-DI-014 Earned value and cost reporting

Desk instruction. Revision F, 12 January 2026. Owner: Program Management Office. Applies to cost-type programs at Deer Valley above \$10 million.

##### 1. Purpose

This instruction tells program staff how to build the monthly cost performance report from the job cost ledger, the work package status and the control account managers' (CAM) estimates. The subcontract and its CDRL come first where they differ.

##### 2. Terms

| Term        | Use at HAI                                                                                         |
|-------------|----------------------------------------------------------------------------------------------------|
| BCWS        | Budgeted cost of work scheduled. Planned value from the baseline.                                  |
| BCWP        | Budgeted cost of work performed. Earned value.                                                     |
| ACWP        | Actual cost of work performed, burdened through G&A.                                               |
| PMB         | Performance measurement baseline. The sum of control account budgets and any undistributed budget. |
| CBB         | Contract budget base. Negotiated cost plus the estimated cost of authorized unpriced work.         |
| MR          | Management reserve. Inside the CBB, outside the PMB.                                               |
| ETC, EAC    | Estimate to complete, estimate at completion. EAC = ACWP + ETC.                                    |
| SV, CV, VAC | BCWP - BCWS. BCWP - ACWP. BAC - EAC.                                                               |

##### 3. Earned value techniques

The technique for each work package is set when the baseline is approved and is listed in the work package status file. It does not change while the work package is open.

| Technique           | When value is earned                                                                                                          |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Weighted milestone  | The milestone weight is earned when the completion criterion in the status file is met. No partial credit inside a milestone. |
| 50/50               | Half at start, half when the completion criterion is met.                                                                     |
| Units received      | Equal value for each unit received and accepted.                                                                              |
| Material at receipt | On receipt and acceptance of the line in the receiving log.                                                                   |
| Measured            | Units complete divided by total units.                                                                                        |
| LOE                 | With the passage of time, equal to BCWS.                                                                                      |

##### 4. Actual cost

4.1 The job cost ledger is the source of ACWP. The program month closes on the third working day. The ledger is not reopened for a closed month.

4.2 Work received or accepted in the month with no invoice posted at close is reported as an estimated actual. Price it at PO value with the current material and subcontract factor. The entry is reversed in the next month when the invoice posts.

4.3 A charge that belongs to another job or work package is moved by journal entry in the next open month. Note it in the report if it changes a reported variance.

4.4 Ledger columns. Labor cost is hours at the employee's actual rate. Fringe, overhead and material handling are in one column. TotalCost is burdened through G&A.

##### 5. Estimate to complete

5.1 CAMs send hours by labor category and raw dollars for material, subcontracts and other direct cost. Program control prices them at the forward rates for the calendar year in which the work is done.

5.2 CAM estimates are due on the fourth working day. The program manager approves the EAC that goes in the report.

5.3 Management reserve is not part of the EAC.

##### 6. Baseline changes

6.1 Budgets move by baseline change request (BCR). The program manager approves all BCRs. Each use of management reserve is logged with the BCR number, the control account and the date.

6.2 Budget for a directed change goes to undistributed budget until the work is planned in control accounts. BCRs take effect in the month they are approved.

##### 7. Records

Keep the report, its workbook, the CAM inputs and the notes behind each adjustment in the program folder for the life of the contract plus six years.

##### 8. Revision record

| Rev | Date      | Change                                                    |
|-----|-----------|-----------------------------------------------------------|
| D   | 9-Feb-24  | Ledger columns updated for new ERP release                |
| E   | 20-Jan-25 | Close moved from fifth to third working day               |
| F   | 12-Jan-26 | Section 4.4 added. Threshold table removed, see each CDRL |

## PTMU\_CAM\_ETC\_2026-04.xlsx

[Open the file](inputs/PTMU_CAM_ETC_2026-04.xlsx) · Excel workbook, 10 KB

**Sheet: ETC input**

| CAM estimate-to-complete input, work remaining after 30-Apr-26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours by labor category. Dollars are raw, before material handling and G&amp;A. Turned in 5-6 May. FRB-26-031 recovery is in the recovery options file, not here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP | CAM | Type | Category / item | Note | May-26 | Jun-26 | Jul-26 | Aug-26 | Sep-26 | Oct-26 | Nov-26 | Dec-26 | Jan-27 | Total |
| 1.1-01 | S. Oliver | Hours | PM |   | 475 | 475 | 475 | 475 | 475 | 475 | 475 | 475 | 475 | 4275 |
| 1.1-01 | S. Oliver | Hours | PLN |   | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 2160 |
| 1.1-01 | S. Oliver | ODC \$ | Travel and reviews |   | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 31500 |
| 1.2-01 | E. Li | Hours | SYS |   | 505 | 505 | 505 | 505 | 505 | 505 | 505 | 505 | 505 | 4545 |
| 2.1-05 | E. Li | Hours | MECH |   | 640 | 600 | 420 |   |   |   |   |   |   | 1660 |
| 2.1-05 | E. Li | Hours | SYS |   |   | 90 | 80 |   |   |   |   |   |   | 170 |
| 2.2-04 | E. Li | Material \$ | Core supplier warranty recovery (leak) | credit, per W. Welch |   |   |   | -310000 |   |   |   |   |   | -310000 |
| 2.2-05 | E. Li | Hours | MECH |   |   |   |   |   | 260 | 520 | 240 |   |   | 1020 |
| 3.1-04 | B. Russell | Hours | ELEC |   | 380 |   |   |   |   |   |   |   |   | 380 |
| 3.1-04 | B. Russell | Hours | TECH |   | 160 |   |   |   |   |   |   |   |   | 160 |
| 3.1-04 | B. Russell | Material \$ | Rev D boards and parts |   | 46000 |   |   |   |   |   |   |   |   | 46000 |
| 3.1-05 | B. Russell | Hours | ELEC |   |   | 320 | 260 | 200 | 160 |   |   |   |   | 940 |
| 3.1-05 | B. Russell | Hours | TECH |   |   | 200 | 180 | 100 |   |   |   |   |   | 480 |
| 3.2-05 | B. Russell | Subcontract \$ | PEM sub M7 |   |   |   | 210500 |   |   |   |   |   |   | 210500 |
| 3.2-05 | B. Russell | Subcontract \$ | PEM sub M8 |   |   |   |   |   | 210500 |   |   |   |   | 210500 |
| 3.2-06 | B. Russell | Hours | ELEC |   | 46 | 46 | 46 | 46 | 46 | 46 | 46 |   |   | 322 |
| 4.1-04 | M. Wang | Hours | SW |   | 900 | 900 | 860 | 600 |   |   |   |   |   | 3260 |
| 4.1-04 | M. Wang | ODC \$ | Tool licenses |   |   | 24000 |   |   |   |   |   |   |   | 24000 |
| 4.1-04 | M. Wang | Hours | SW | EICD Rev F bus messages | 420 | 420 | 340 |   |   |   |   |   |   | 1180 |
| 4.1-05 | M. Wang | Hours | SW |   |   |   |   | 180 | 440 | 420 | 300 |   |   | 1340 |
| 5.1-05 | W. Welch | Hours | TECH |   | 1250 | 420 |   |   |   |   |   |   |   | 1670 |
| 5.1-05 | W. Welch | Hours | MECH |   | 140 | 80 |   |   |   |   |   |   |   | 220 |
| 5.1-06 | W. Welch | Hours | TECH |   | 700 | 1400 | 1450 | 480 |   |   |   |   |   | 4030 |
| 5.1-06 | W. Welch | Hours | MECH |   |   | 160 | 160 | 100 |   |   |   |   |   | 420 |
| 5.1-06 | W. Welch | Hours | PLN |   | 120 | 120 | 120 | 60 |   |   |   |   |   | 420 |
| 5.2-04 | W. Welch | Material \$ | Kit lot B |   | 133800 |   |   |   |   |   |   |   |   | 133800 |
| 6.2-03 | D. Ramirez | Hours | TEST |   | 1180 | 260 |   |   |   |   |   |   |   | 1440 |
| 6.2-03 | D. Ramirez | Hours | TECH |   | 1120 | 240 |   |   |   |   |   |   |   | 1360 |
| 6.2-03 | D. Ramirez | ODC \$ | LN2, chamber consumables |   | 41000 |   |   |   |   |   |   |   |   | 41000 |
| 6.2-04 | D. Ramirez | Hours | TEST |   |   | 420 | 640 | 620 | 260 |   |   |   |   | 1940 |
| 6.2-04 | D. Ramirez | Hours | TECH |   |   | 560 | 860 | 840 | 320 |   |   |   |   | 2580 |
| 6.2-04 | D. Ramirez | ODC \$ | Endurance rig power and filters |   |   |   | 38000 |   |   |   |   |   |   | 38000 |
| 6.2-05 | D. Ramirez | Hours | TEST |   |   |   |   | 420 |   |   |   |   |   | 420 |
| 6.2-05 | D. Ramirez | Hours | TECH |   |   |   |   | 220 |   |   |   |   |   | 220 |
| 6.2-05 | D. Ramirez | ODC \$ | EMI lab fee |   |   |   |   | 26500 |   |   |   |   |   | 26500 |
| 6.2-06 | D. Ramirez | Hours | TEST |   |   |   |   |   | 240 | 460 | 140 |   |   | 840 |
| 6.2-06 | D. Ramirez | Hours | TECH |   |   |   |   |   | 200 | 60 |   |   |   | 260 |
| 7.1-01 | D. Ramirez | Hours | SYS |   |   | 160 | 180 | 150 |   |   |   |   |   | 490 |
| 7.1-02 | D. Ramirez | Hours | MECH |   |   | 150 | 150 | 150 | 150 | 150 | 150 |   |   | 900 |
| 7.1-03 | D. Ramirez | Hours | SYS |   |   |   |   |   |   |   |   | 320 | 380 | 700 |
| 7.1-03 | D. Ramirez | Hours | PLN |   |   |   |   |   |   |   |   | 160 | 180 | 340 |

**Sheet: CAM notes**

| Notes as submitted |   |   |
|---|---|---|
| CA | CAM | Note |
| 1.1 / 1.2 | S. Oliver / E. Li | Same staffing through 29-Jan-27. |
| 2.1 | E. Li | Drawing close-out only. On track for 24-Jul. |
| 2.2 | E. Li | Post-test stress correlation. Follows the qualification teardown. |
| 2.2 | W. Welch | Added the core supplier recovery in August. They built leakers, they pay. Raw 310,000. |
| 3.1 | B. Russell | Rev D plus build and support. Sized to finish near budget. |
| 3.2 | B. Russell | Two sub milestones left, M7 and M8, firm price. Plus my sub management time. |
| 4.1 | M. Wang | 479 requirements left at about the hours per requirement we have been running. Rev F messages on their own line, 14 messages. |
| 5.1 | W. Welch | S/N 005 and 006 only. 004 is done less controller. |
| 5.2 | W. Welch | Lot B, harness and sensors. First part landed 5-May. |
| 6.1 | D. Ramirez | Closed. |
| 6.2 | D. Ramirez | Phases B and C, EMI, teardown and report as baselined. Phase A is in the recovery options. |
| 7.1 | D. Ramirez | As baselined. FCA/PCA and data package follow the qualification report approval. |

## PTMU\_CPR\_2026-03\_submitted.xlsx

[Open the file](inputs/PTMU_CPR_2026-03_submitted.xlsx) · Excel workbook, 14 KB

**Sheet: Format 1 Mar-26**

| Harquahala Aerosystems, Inc.   Cost Performance Report, Format 1 (WBS) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Subcontract KDA-24-0417   Power and Thermal Management Unit (PTMU)   CDRL A007   Report period: March 2026 (1-31 Mar 2026)   Submitted 16-Apr-26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Whole dollars, burdened through G&amp;A, fee excluded.  Negotiated cost 33,500,000.  Authorized unpriced work 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CA | Control account | CAM | BCWS cur | BCWP cur | ACWP cur | SV cur | CV cur | BCWS cum | BCWP cum | ACWP cum | SV cum | CV cum | BAC | LRE (EAC) | VAC |
| 1.1 | Program management | S. Oliver | 120000 | 120000 | 131400 | 0 | -11400 | 2160000 | 2160000 | 2280915 | 0 | -120915 | 3360000 | 3470000 | -110000 |
| 1.2 | Systems engineering &amp; integration | E. Li | 90000 | 90000 | 94800 | 0 | -4800 | 1620000 | 1620000 | 1650742 | 0 | -30742 | 2520000 | 2560000 | -40000 |
| 2.1 | Air cycle machine | E. Li | 455000 | 350000 | 171900 | -105000 | 178100 | 3650000 | 3545000 | 3884071 | -105000 | -339071 | 4150000 | 4280000 | -130000 |
| 2.2 | Heat exchanger core | E. Li | 180000 | 360000 | 103700 | 180000 | 256300 | 2300000 | 2300000 | 2395095 | 0 | -95095 | 2480000 | 2560000 | -80000 |
| 3.1 | Controller hardware | B. Russell | 250000 | 450000 | 176300 | 200000 | 273700 | 2400000 | 1900000 | 2492635 | -500000 | -592635 | 2900000 | 2960000 | -60000 |
| 3.2 | Power electronics module | B. Russell | 9167 | 9167 | 9900 | 0 | -733 | 2638167 | 2638167 | 2770361 | 0 | -132194 | 3640000 | 3740000 | -100000 |
| 4.1 | Control software | M. Wang | 142857 | 600426 | 243600 | 457569 | 356826 | 2935714 | 2988298 | 3180020 | 52584 | -191722 | 3950000 | 4190000 | -240000 |
| 5.1 | Unit fabrication &amp; assembly | W. Welch | 450000 | 225000 | 228700 | -225000 | -3700 | 2025000 | 1575000 | 1764716 | -450000 | -189716 | 2700000 | 2760000 | -60000 |
| 5.2 | Unit material | W. Welch | 490000 | 0 | 6100 | -490000 | -6100 | 2350000 | 1860000 | 1887766 | -490000 | -27766 | 2350000 | 2390000 | -40000 |
| 6.1 | Development test | D. Ramirez | 0 | 0 | 0 | 0 | 0 | 1150000 | 1150000 | 1287000 | 0 | -137000 | 1150000 | 1287000 | -137000 |
| 6.2 | Qualification test | D. Ramirez | 183000 | 183000 | 201500 | 0 | -18500 | 725000 | 725000 | 727491 | 0 | -2491 | 2300000 | 2420000 | -120000 |
| 7.1 | Technical data &amp; airworthiness | D. Ramirez | 0 | 0 | 12800 | 0 | -12800 | 132000 | 132000 | 109480 | 0 | 22520 | 600000 | 560000 | 40000 |
|   | Performance measurement baseline |   | 2370024 | 2387593 | 1380700 | 17569 | 1006893 | 24085881 | 22593465 | 24430292 | -1492416 | -1836827 | 32100000 | 33177000 | -1077000 |
|   | Management reserve |   |   |   |   |   |   |   |   |   |   |   | 1400000 |   |   |
|   | Contract budget base |   |   |   |   |   |   |   |   |   |   |   | 33500000 |   |   |

**Sheet: Format 3 Baseline**

| Format 3   Time-phased PMB (BCWS by month) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No baseline changes processed since BCR-014 (Jan 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CA | Control account | Oct-24 | Nov-24 | Dec-24 | Jan-25 | Feb-25 | Mar-25 | Apr-25 | May-25 | Jun-25 | Jul-25 | Aug-25 | Sep-25 | Oct-25 | Nov-25 |
| 1.1 | Program management | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 | 120000 |
| 1.2 | Systems engineering &amp; integration | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 | 90000 |
| 2.1 | Air cycle machine | 0 | 0 | 270000 | 0 | 0 | 630000 | 0 | 0 | 562500 | 0 | 687500 | 0 | 400000 | 0 |
| 2.2 | Heat exchanger core | 0 | 0 | 0 | 0 | 248000 | 0 | 0 | 0 | 372000 | 0 | 320000 | 0 | 320000 | 0 |
| 3.1 | Controller hardware | 0 | 0 | 0 | 0 | 315000 | 0 | 0 | 385000 | 0 | 0 | 375000 | 0 | 375000 | 0 |
| 3.2 | Power electronics module | 0 | 0 | 9167 | 249166 | 9167 | 9167 | 509166 | 9167 | 9167 | 9166 | 759167 | 9167 | 9166 | 389167 |
| 4.1 | Control software | 0 | 0 | 0 | 0 | 0 | 480000 | 0 | 320000 | 0 | 0 | 0 | 522500 | 427500 | 0 |
| 5.1 | Unit fabrication &amp; assembly | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 225000 | 225000 | 0 |
| 5.2 | Unit material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484000 | 0 | 0 | 396000 | 490000 | 0 |
| 6.1 | Development test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6.2 | Qualification test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.1 | Technical data &amp; airworthiness | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 132000 | 0 | 0 |
|   | PMB | 210000 | 210000 | 489167 | 459166 | 782167 | 1329167 | 719166 | 924167 | 1637667 | 219166 | 2351667 | 1494667 | 2456666 | 599167 |

… (more columns in the original file)

**Sheet: Trend**

| Cumulative performance by month, total PMB |   |   |   |   |   |
|---|---|---|---|---|---|
| Month | BCWS cum | BCWP cum | ACWP cum | CPI cum | SPI cum |
| Oct-24 | 210000 | 210000 | 301005 | 0.698 | 1 |
| Nov-24 | 420000 | 420000 | 617133 | 0.681 | 1 |
| Dec-24 | 909167 | 909167 | 1083572 | 0.839 | 1 |
| Jan-25 | 1368333 | 1368333 | 1715084 | 0.798 | 1 |
| Feb-25 | 2150500 | 2150500 | 2482350 | 0.866 | 1 |
| Mar-25 | 3479667 | 2999667 | 3422198 | 0.877 | 0.862 |
| Apr-25 | 4198833 | 4198833 | 4434530 | 0.947 | 1 |
| May-25 | 5123000 | 4418000 | 5477337 | 0.807 | 0.862 |
| Jun-25 | 6760667 | 6276667 | 6775817 | 0.926 | 0.928 |
| Jul-25 | 6979833 | 6979833 | 8174536 | 0.854 | 1 |
| Aug-25 | 9331500 | 7894000 | 9794901 | 0.806 | 0.846 |
| Sep-25 | 10826167 | 10694167 | 11815890 | 0.905 | 0.988 |
| Oct-25 | 13282833 | 12480333 | 13833172 | 0.902 | 0.94 |
| Nov-25 | 13882000 | 13507000 | 15850570 | 0.852 | 0.973 |
| Dec-25 | 16103167 | 15358167 | 18106871 | 0.848 | 0.954 |
| Jan-26 | 19435333 | 17617333 | 20544207 | 0.858 | 0.906 |
| Feb-26 | 21715857 | 20205872 | 23049592 | 0.877 | 0.93 |
| Mar-26 | 24085881 | 22593465 | 24430292 | 0.925 | 0.938 |

**Sheet: MR log**

| Management reserve log |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | BCR | Description | From MR | To CA | MR balance |
| 2024-10-28 | BCR-001 | Initial PMB established |   |   | 2100000 |
| 2025-04-22 | BCR-006 | Foil bearing second source rig scope, work to start May 2025 | 240000 | 2.1 | 1860000 |
| 2025-09-30 | BCR-011 | Added vibration fixture, work to start Oct 2025 | 160000 | 6.2 | 1700000 |
| 2026-01-20 | BCR-014 | PEM source inspection and unit PEM screening, work to start Feb 2026 | 300000 | 3.2 | 1400000 |

**Sheet: Format 5 Mar-26**

- Format 5   Explanations and problem analyses, March 2026
- Summary. Cumulative CV is driven by controller hardware (3.1), where Rev B and Rev C board re-spins were charged with no remaining budget. SV is in 3.1, 5.1 and 5.2.
- 3.1 Controller hardware. Cum CV: Rev B power-up faults and a Rev C connector pin-out error each cost a board turn. Rev D closes the open layout items and is expected to release in mid April. LRE 2,960,000 assumes Rev D is the last turn.
- 5.1 Unit assembly. S/N 003 completed ATP on 18 March. S/N 004 in build, half its value not earned until ATP, which is most of the CV and SV. S/N 005 waiting on kits.
- 5.2 Unit material. Kit lot A late from Dunmore Valve and Aerolane. Now expected late April. No effect on final acceptance.
- 6.1 Development test. Complete. Overrun from second performance map run.
- 6.2 Qualification. Proof pressure and vibration passed on S/N 001. Pressure cycling started 30 March.
- 1.1 and 1.2. Level-of-effort staffing is planned flat through final acceptance. Final acceptance forecast 29 January 2027.
- Management reserve 1,400,000. No use this period.
- LRE total 33,177,000. Best case 32,900,000. Worst case 34,000,000.
- Funding. Allotted through P00008. See subcontract file.

## PTMU\_IMS\_extract\_2026-04-30.xlsx

[Open the file](inputs/PTMU_IMS_extract_2026-04-30.xlsx) · Excel workbook, 12 KB

**Sheet: IMS**

| PTMU integrated master schedule extract, status date 30-Apr-26 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 5-day calendar, holidays worked inside durations. All links finish-to-start. FRB-26-031 recovery not loaded. |   |   |   |   |   |   |   |   |   |   |
| UID | WP | Task | Dur (wd) | Baseline start | Baseline finish | Start | Finish | % comp | Pred UID | Resource |
| 10 | 2.1-01 | Trade study closed | 45 | 2024-10-14 | 2024-12-13 | 2024-10-14 | 2024-12-18 | 100 |   | Eng |
| 20 | 2.1-01 | PDR held, actions closed | 65 | 2024-12-16 | 2025-03-14 | 2024-12-16 | 2025-03-21 | 100 | 10 | Eng |
| 30 | 2.1-02 | Rotor and housing models released | 65 | 2025-03-17 | 2025-06-13 | 2025-03-17 | 2025-06-27 | 100 |   | Eng |
| 40 | 2.1-02 | CDR held, actions closed | 55 | 2025-06-16 | 2025-08-29 | 2025-06-16 | 2025-09-12 | 100 | 30 | Eng |
| 50 | 2.1-03 | Rotating group balanced | 75 | 2025-07-07 | 2025-10-17 | 2025-07-07 | 2025-10-31 | 100 |   | Eng |
| 60 | 2.1-03 | Dev ACM #2 accepted | 40 | 2025-10-20 | 2025-12-12 | 2025-10-20 | 2025-12-19 | 100 | 50 | Eng |
| 70 | 2.1-04 | Rig run-in complete | 55 | 2025-11-03 | 2026-01-16 | 2025-11-03 | 2026-01-23 | 100 |   | Eng |
| 80 | 2.1-04 | Overspeed and bearing life runs complete | 35 | 2026-01-19 | 2026-03-06 | 2026-01-19 | 2026-03-26 | 100 | 70 | Eng |
| 90 | 2.1-04 | Test data accepted, rig report released | 15 | 2026-03-09 | 2026-03-27 | 2026-03-09 | 2026-04-10 | 100 | 80 | Eng |
| 100 | 2.1-05 | Bearing life analysis released | 40 | 2026-03-02 | 2026-04-24 | 2026-03-02 | 2026-04-22 | 100 |   | Eng |
| 110 | 2.1-05 | Final drawing set released | 65 | 2026-04-27 | 2026-07-24 | 2026-04-27 | 2026-07-24 | 0 | 100 | Eng |
| 120 | 2.2-01 | Core sizing released | 75 | 2024-11-04 | 2025-02-14 | 2024-11-04 | 2025-02-14 | 100 |   | Eng |
| 130 | 2.2-01 | Core drawing 417-2200 Rev A released | 85 | 2025-02-17 | 2025-06-13 | 2025-02-17 | 2025-06-20 | 100 | 120 | Eng |
| 140 | 2.2-02 | Tooling accepted | 75 | 2025-05-05 | 2025-08-15 | 2025-05-05 | 2025-08-22 | 100 |   | Eng |
| 150 | 2.2-02 | Braze schedule qualified | 45 | 2025-08-18 | 2025-10-17 | 2025-08-18 | 2025-10-24 | 100 | 140 | Eng |
| 160 | 2.2-03 | Dev cores (2) delivered | 75 | 2025-09-08 | 2025-12-19 | 2025-09-08 | 2025-12-17 | 100 |   | Eng |
| 170 | 2.2-04 | Cores S/N 1-2 received and accepted | 45 | 2025-12-01 | 2026-01-30 | 2025-12-01 | 2026-01-28 | 100 |   | Eng |
| 180 | 2.2-04 | Cores S/N 3-4 received and accepted | 20 | 2026-02-02 | 2026-02-27 | 2026-02-02 | 2026-03-03 | 100 | 170 | Eng |
| 190 | 2.2-04 | Cores S/N 5-6 received and accepted | 20 | 2026-03-02 | 2026-03-27 | 2026-03-02 | 2026-03-24 | 100 | 180 | Eng |
| 200 | 2.2-05 | Preliminary stress report released | 35 | 2026-01-05 | 2026-02-20 | 2026-01-05 | 2026-02-26 | 100 |   | Eng |
| 210 | 2.2-05 | Post-test stress correlation report released | 185 | 2026-02-23 | 2026-11-06 | 2026-02-23 | 2026-11-06 | 0 | 200 | Eng |
| 220 | 3.1-01 | Architecture review closed | 70 | 2024-11-11 | 2025-02-14 | 2024-11-11 | 2025-02-28 | 100 |   | Elec |
| 230 | 3.1-01 | Schematic released | 65 | 2025-02-17 | 2025-05-16 | 2025-02-17 | 2025-06-06 | 100 | 220 | Elec |
| 240 | 3.1-02 | Rev A boards powered | 55 | 2025-05-19 | 2025-08-01 | 2025-05-19 | 2025-08-29 | 100 |   | Elec |
| 250 | 3.1-02 | Rev B boards functional | 65 | 2025-08-04 | 2025-10-31 | 2025-08-04 | 2025-12-05 | 100 | 240 | Elec |
| 260 | 3.1-03 | Rev C boards through functional test | 75 | 2025-10-20 | 2026-01-30 | 2025-10-20 | 2026-03-13 | 100 |   | Elec |
| 270 | 3.1-04 | Rev D released to fab | 25 | 2026-01-19 | 2026-02-20 | 2026-01-19 | 2026-04-17 | 100 |   | Elec |
| 280 | 3.1-04 | Rev D boards pass ATP | 25 | 2026-02-23 | 2026-03-27 | 2026-02-23 | 2026-05-29 | 40 | 270 | Elec |
| 290 | 3.1-05 | Controllers S/N 4-6 built | 24 | 2026-03-30 | 2026-04-30 | 2026-03-30 | 2026-06-26 | 0 |   | Elec |
| 300 | 3.1-05 | Controller hardware qualification support complete | 106 | 2026-05-01 | 2026-09-25 | 2026-05-01 | 2026-09-25 | 0 | 290 | Elec |
| 310 | 3.2-01 | PEM subcontract awarded | 80 | 2024-10-14 | 2025-01-31 | 2024-10-14 | 2025-01-31 | 100 |   | Elec |
| 320 | 3.2-02 | Sub M1 PDR | 60 | 2025-02-03 | 2025-04-25 | 2025-02-03 | 2025-04-25 | 100 |   | Elec |
| 330 | 3.2-02 | Sub M2 CDR | 85 | 2025-04-28 | 2025-08-22 | 2025-04-28 | 2025-09-05 | 100 | 320 | Elec |
| 340 | 3.2-03 | Sub M3 EDU 1 delivered | 60 | 2025-08-25 | 2025-11-14 | 2025-08-25 | 2025-11-21 | 100 |   | Elec |
| 350 | 3.2-03 | Sub M4 EDU 2 delivered | 45 | 2025-11-17 | 2026-01-16 | 2025-11-17 | 2026-01-20 | 100 | 340 | Elec |
| 360 | 3.2-04 | Sub M5 parts kitted | 25 | 2026-01-19 | 2026-02-20 | 2026-01-19 | 2026-02-20 | 100 |   | Elec |
| 370 | 3.2-04 | Sub M6 qual PEMs accepted at source | 49 | 2026-02-23 | 2026-04-30 | 2026-02-23 | 2026-04-28 | 100 | 360 | Elec |
| 380 | 3.2-05 | Sub M7 unit PEMs 1-2 accepted | 65 | 2026-05-04 | 2026-07-31 | 2026-05-04 | 2026-07-31 | 0 |   | Elec |
| 390 | 3.2-05 | Sub M8 unit PEMs 3-4 accepted | 35 | 2026-08-03 | 2026-09-18 | 2026-08-03 | 2026-09-18 | 0 | 380 | Elec |
| 400 | 4.1-01 | Requirements baselined | 105 | 2024-11-04 | 2025-03-28 | 2024-11-04 | 2025-04-11 | 100 |   | SW |
| 410 | 4.1-01 | Architecture baselined | 45 | 2025-03-31 | 2025-05-30 | 2025-03-31 | 2025-06-06 | 100 | 400 | SW |
| 420 | 4.1-02 | Build 1 code complete | 70 | 2025-06-02 | 2025-09-05 | 2025-06-02 | 2025-09-19 | 100 |   | SW |
| 430 | 4.1-02 | Build 1 unit test complete | 40 | 2025-09-08 | 2025-10-31 | 2025-09-08 | 2025-11-14 | 100 | 420 | SW |
| 440 | 4.1-03 | Build 2 code complete | 60 | 2025-11-03 | 2026-01-23 | 2025-11-03 | 2026-02-06 | 100 |   | SW |
| 450 | 4.1-03 | Build 2 unit test complete | 25 | 2026-01-26 | 2026-02-27 | 2026-01-26 | 2026-03-20 | 100 | 440 | SW |
| 460 | 4.1-04 | Formal verification (940 requirements) | 150 | 2026-02-02 | 2026-08-28 | 2026-02-02 | 2026-08-28 | 49 | 450 | SW |
| 470 | 4.1-05 | Verification results and traceability released | 85 | 2026-06-01 | 2026-09-25 | 2026-06-01 | 2026-09-25 | 0 |   | SW |
| 480 | 4.1-05 | Accomplishment summary released | 40 | 2026-09-28 | 2026-11-20 | 2026-09-28 | 2026-11-20 | 0 | 470 | SW |
| 490 | 5.1-01 | Assemble and test unit S/N 001 | 75 | 2025-09-08 | 2025-12-19 | 2025-09-08 | 2026-01-09 | 100 |   | Assembly |
| 500 | 5.1-02 | Assemble and test unit S/N 002 | 75 | 2025-10-20 | 2026-01-30 | 2025-10-20 | 2026-02-13 | 100 |   | Assembly |
| 510 | 5.1-03 | Assemble and test unit S/N 003 | 60 | 2025-12-08 | 2026-02-27 | 2025-12-08 | 2026-03-18 | 100 |   | Assembly |
| 520 | 5.1-04 | Assemble and test unit S/N 004 | 57 | 2026-01-12 | 2026-03-31 | 2026-01-12 | 2026-06-05 | 95 | 280 | Assembly |
| 530 | 5.1-05 | Assemble and test unit S/N 005 | 60 | 2026-03-09 | 2026-05-29 | 2026-03-09 | 2026-06-26 | 15 |   | Assembly |
| 540 | 5.1-06 | Assemble and test unit S/N 006 | 65 | 2026-05-04 | 2026-07-31 | 2026-05-04 | 2026-08-21 | 0 |   | Assembly |
| 550 | 5.2-01 | Lot 1 received | 105 | 2025-02-03 | 2025-06-27 | 2025-02-03 | 2025-07-11 | 100 |   | Assembly |
| 560 | 5.2-01 | Lot 2 received | 65 | 2025-06-30 | 2025-09-26 | 2025-06-30 | 2025-09-30 | 100 | 550 | Assembly |
| 570 | 5.2-02 | Kits received | 95 | 2025-06-02 | 2025-10-10 | 2025-06-02 | 2025-10-08 | 100 |   | Assembly |

… (23 more rows in the original file)

**Sheet: Lab bookings**

| Environmental lab bookings, Deer Valley, as of 7-May-26 |   |   |   |   |   |
|---|---|---|---|---|---|
| Chamber and rig bookings by job. Contact lab scheduler to change. |   |   |   |   |   |
| Resource | From | To | Job | Description | Status |
| TC-1 | 2026-04-13 | 2026-05-29 | 2203980 | APU inlet door actuator | In use. TC-1 max article 0.4 m3 |
| TC-1 | 2026-06-08 | 2026-08-14 | 2204102 | Fuel valve family qual | Firm |
| TC-2 | 2026-04-27 | 2026-06-05 | 2004417 | PTMU Phase B | Released 22-Apr, FRB-26-031 |
| TC-2 | 2026-06-08 | 2026-07-10 | 2204455 | Precooler qual, part 1 | Firm |
| TC-2 | 2026-07-13 | 2026-07-24 | Lab | Chamber refrigeration overhaul | Firm |
| TC-2 | 2026-07-27 | 2026-09-04 | 2204455 | Precooler qual, part 2 | Firm |
| Vibe-1 | 2026-06-15 | 2026-07-02 | 2204102 | Fuel valve family qual | Firm |
| Hot air rig | 2026-03-30 | 2026-05-01 | 2004417 | PTMU pressure cycling | Stopped 21-Apr |
| Endurance rig | 2026-06-08 | 2026-09-11 | 2004417 | PTMU Phase C | Holding |
| EMI (Sonoran) | 2026-08-03 | 2026-08-21 | 2004417 | PTMU EMI/PQ, S/N 002 | PO 62418 |
| TC-2 | 2027-02-08 | 2027-02-26 | 2204610 | Cabin outflow valve | Tentative |

## PTMU\_WP\_status\_2026-04.xlsx

[Open the file](inputs/PTMU_WP_status_2026-04.xlsx) · Excel workbook, 14 KB

**Sheet: Work packages**

| PTMU work package status, data date 30-Apr-26 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Earned value through March as reported. April column is what the CAMs turned in. Whole dollars. |   |   |   |   |   |   |   |   |   |   |
| WP | Title | CAM | EV technique | Budget (BAC) | Baseline start | Baseline finish | BCWS cum Apr | BCWP cum Mar | CAM claim cum Apr | Claim % |
| 1.1-01 | Program management and control | S. Oliver | LOE | 3360000 | 2024-10-01 | 2027-01-29 | 2280000 | 2160000 | 2280000 | 0.6786 |
| 1.2-01 | Systems engineering and integration | E. Li | LOE | 2520000 | 2024-10-01 | 2027-01-29 | 1710000 | 1620000 | 1710000 | 0.6786 |
| 2.1-01 | ACM concept and preliminary design | E. Li | Weighted milestone | 900000 | 2024-10-14 | 2025-03-14 | 900000 | 900000 | 900000 | 1 |
| 2.1-02 | ACM detail design | E. Li | Weighted milestone | 1250000 | 2025-03-17 | 2025-08-29 | 1250000 | 1250000 | 1250000 | 1 |
| 2.1-03 | ACM development hardware | E. Li | Weighted milestone | 800000 | 2025-07-07 | 2025-12-12 | 800000 | 800000 | 800000 | 1 |
| 2.1-04 | Rotor and foil bearing rig test | E. Li | Weighted milestone | 700000 | 2025-11-03 | 2026-03-27 | 700000 | 595000 | 700000 | 1 |
| 2.1-05 | ACM design closure | E. Li | Weighted milestone | 500000 | 2026-03-02 | 2026-07-24 | 200000 | 0 | 200000 | 0.4 |
| 2.2-01 | Core design | E. Li | Weighted milestone | 620000 | 2024-11-04 | 2025-06-13 | 620000 | 620000 | 620000 | 1 |
| 2.2-02 | Core tooling and braze process development | E. Li | Weighted milestone | 640000 | 2025-05-05 | 2025-10-17 | 640000 | 640000 | 640000 | 1 |
| 2.2-03 | Development cores | E. Li | Weighted milestone | 380000 | 2025-09-08 | 2025-12-19 | 380000 | 380000 | 380000 | 1 |
| 2.2-04 | Qualification and unit cores, 6 ship sets | E. Li | Units received | 540000 | 2025-12-01 | 2026-03-27 | 540000 | 540000 | 540000 | 1 |
| 2.2-05 | Core stress and qualification reporting | E. Li | Weighted milestone | 300000 | 2026-01-05 | 2026-11-06 | 120000 | 120000 | 120000 | 0.4 |
| 3.1-01 | Controller architecture and schematic | B. Russell | Weighted milestone | 700000 | 2024-11-11 | 2025-05-16 | 700000 | 700000 | 700000 | 1 |
| 3.1-02 | Board layout, Rev A and Rev B | B. Russell | Weighted milestone | 750000 | 2025-05-19 | 2025-10-31 | 750000 | 750000 | 750000 | 1 |
| 3.1-03 | Rev C build and bring-up | B. Russell | Weighted milestone | 450000 | 2025-10-20 | 2026-01-30 | 450000 | 450000 | 450000 | 1 |
| 3.1-04 | Board design close (Rev D) | B. Russell | Weighted milestone | 500000 | 2026-01-19 | 2026-03-27 | 500000 | 0 | 250000 | 0.5 |
| 3.1-05 | Controller build and qualification support | B. Russell | Weighted milestone | 500000 | 2026-03-30 | 2026-09-25 | 150000 | 0 | 0 | 0 |
| 3.2-01 | PEM specification and source selection | B. Russell | Weighted milestone | 240000 | 2024-10-14 | 2025-01-31 | 240000 | 240000 | 240000 | 1 |
| 3.2-02 | PEM design to CDR (subcontract) | B. Russell | Weighted milestone | 1250000 | 2025-02-03 | 2025-08-22 | 1250000 | 1250000 | 1250000 | 1 |
| 3.2-03 | Engineering PEMs (subcontract) | B. Russell | Weighted milestone | 760000 | 2025-08-25 | 2026-01-16 | 760000 | 760000 | 760000 | 1 |
| 3.2-04 | Qualification PEMs, qty 2 (subcontract) | B. Russell | Weighted milestone | 690000 | 2026-01-19 | 2026-04-30 | 690000 | 241500 | 690000 | 1 |
| 3.2-05 | Unit PEMs, qty 4 (subcontract) | B. Russell | Weighted milestone | 480000 | 2026-05-04 | 2026-09-18 | 0 | 0 | 0 | 0 |
| 3.2-06 | PEM subcontract management | B. Russell | LOE | 220000 | 2024-12-02 | 2026-11-30 | 155833 | 146667 | 155833 | 0.7083 |
| 4.1-01 | Software requirements and architecture | M. Wang | Weighted milestone | 800000 | 2024-11-04 | 2025-05-30 | 800000 | 800000 | 800000 | 1 |
| 4.1-02 | Build 1 code and unit test | M. Wang | Weighted milestone | 950000 | 2025-06-02 | 2025-10-31 | 950000 | 950000 | 950000 | 1 |
| 4.1-03 | Build 2 code and unit test | M. Wang | Weighted milestone | 900000 | 2025-11-03 | 2026-02-27 | 900000 | 900000 | 900000 | 1 |
| 4.1-04 | Formal verification (940 requirements) | M. Wang | Measured: verified / 940 | 1000000 | 2026-02-02 | 2026-08-28 | 428571 | 338298 | 490426 | 0.4904 |
| 4.1-05 | Certification data package | M. Wang | Weighted milestone | 300000 | 2026-06-01 | 2026-11-20 | 0 | 0 | 0 | 0 |
| 5.1-01 | Assemble and test unit S/N 001 | W. Welch | 50/50 | 450000 | 2025-09-08 | 2025-12-19 | 450000 | 450000 | 450000 | 1 |
| 5.1-02 | Assemble and test unit S/N 002 | W. Welch | 50/50 | 450000 | 2025-10-20 | 2026-01-30 | 450000 | 450000 | 450000 | 1 |
| 5.1-03 | Assemble and test unit S/N 003 | W. Welch | 50/50 | 450000 | 2025-12-08 | 2026-02-27 | 450000 | 450000 | 450000 | 1 |
| 5.1-04 | Assemble and test unit S/N 004 | W. Welch | 50/50 | 450000 | 2026-01-12 | 2026-03-31 | 450000 | 225000 | 450000 | 1 |
| 5.1-05 | Assemble and test unit S/N 005 | W. Welch | 50/50 | 450000 | 2026-03-09 | 2026-05-29 | 225000 | 0 | 225000 | 0.5 |
| 5.1-06 | Assemble and test unit S/N 006 | W. Welch | 50/50 | 450000 | 2026-05-04 | 2026-07-31 | 0 | 0 | 0 | 0 |
| 5.2-01 | Long-lead castings and bearings | W. Welch | Material at receipt | 880000 | 2025-02-03 | 2025-09-26 | 880000 | 880000 | 880000 | 1 |
| 5.2-02 | Unit kits S/N 001-002 | W. Welch | Material at receipt | 490000 | 2025-06-02 | 2025-10-10 | 490000 | 490000 | 490000 | 1 |
| 5.2-03 | Unit kits S/N 003-004 | W. Welch | Material at receipt | 490000 | 2025-09-01 | 2026-01-16 | 490000 | 490000 | 490000 | 1 |
| 5.2-04 | Unit kits S/N 005-006 | W. Welch | Material at receipt | 490000 | 2025-12-01 | 2026-03-31 | 490000 | 0 | 343000 | 0.7 |
| 6.1-01 | Component development tests | D. Ramirez | Weighted milestone | 520000 | 2025-09-01 | 2025-12-19 | 520000 | 520000 | 520000 | 1 |
| 6.1-02 | System development test | D. Ramirez | Weighted milestone | 630000 | 2025-12-01 | 2026-02-20 | 630000 | 630000 | 630000 | 1 |
| 6.2-01 | Qualification procedures and fixtures | D. Ramirez | Weighted milestone | 420000 | 2025-10-06 | 2026-02-13 | 420000 | 420000 | 420000 | 1 |
| 6.2-02 | Qualification Phase A: proof, vibration, pressure cycling (S/N 001) | D. Ramirez | Weighted milestone | 610000 | 2026-02-16 | 2026-04-24 | 610000 | 305000 | 610000 | 1 |
| 6.2-03 | Qualification Phase B: thermal/altitude | D. Ramirez | Weighted milestone | 430000 | 2026-04-27 | 2026-06-05 | 0 | 0 | 0 | 0 |
| 6.2-04 | Qualification Phase C: 1,000 h endurance | D. Ramirez | Weighted milestone | 560000 | 2026-06-08 | 2026-09-11 | 0 | 0 | 0 | 0 |
| 6.2-05 | EMI and power quality (S/N 002) | D. Ramirez | Weighted milestone | 120000 | 2026-08-03 | 2026-08-21 | 0 | 0 | 0 | 0 |
| 6.2-06 | Teardown inspection and qualification report | D. Ramirez | Weighted milestone | 160000 | 2026-09-14 | 2026-11-06 | 0 | 0 | 0 | 0 |
| 7.1-01 | System safety assessment | D. Ramirez | Weighted milestone | 220000 | 2025-04-07 | 2026-08-28 | 132000 | 132000 | 132000 | 0.6 |
| 7.1-02 | Operating and maintenance manuals | D. Ramirez | Weighted milestone | 180000 | 2026-05-04 | 2026-11-27 | 0 | 0 | 0 | 0 |
| 7.1-03 | FCA/PCA and acceptance data package | D. Ramirez | Weighted milestone | 200000 | 2026-12-21 | 2027-01-29 | 0 | 0 | 0 | 0 |

**Sheet: Milestones**

| Milestones and completion criteria |   |   |   |   |   |
|---|---|---|---|---|---|
| WP | Milestone / completion criterion | Weight | Baseline date | Actual date | CAM note |
| 2.1-01 | Trade study closed | 0.3 | 2024-12-13 | 2024-12-18 |   |
| 2.1-01 | PDR held, actions closed | 0.7 | 2025-03-14 | 2025-03-21 |   |
| 2.1-02 | Rotor and housing models released | 0.45 | 2025-06-13 | 2025-06-27 |   |
| 2.1-02 | CDR held, actions closed | 0.55 | 2025-08-29 | 2025-09-12 |   |
| 2.1-03 | Rotating group balanced | 0.5 | 2025-10-17 | 2025-10-31 |   |
| 2.1-03 | Dev ACM #2 accepted | 0.5 | 2025-12-12 | 2025-12-19 |   |
| 2.1-04 | Rig run-in complete | 0.35 | 2026-01-16 | 2026-01-23 |   |
| 2.1-04 | Overspeed and bearing life runs complete | 0.5 | 2026-03-06 | 2026-03-26 |   |
| 2.1-04 | Test data accepted, rig report released | 0.15 | 2026-03-27 | 2026-04-10 | Closed. EL |
| 2.1-05 | Bearing life analysis released | 0.4 | 2026-04-24 | 2026-04-22 |   |
| 2.1-05 | Final drawing set released | 0.6 | 2026-07-24 |   |   |
| 2.2-01 | Core sizing released | 0.4 | 2025-02-14 | 2025-02-14 |   |
| 2.2-01 | Core drawing 417-2200 Rev A released | 0.6 | 2025-06-13 | 2025-06-20 |   |
| 2.2-02 | Tooling accepted | 0.5 | 2025-08-15 | 2025-08-22 |   |
| 2.2-02 | Braze schedule qualified | 0.5 | 2025-10-17 | 2025-10-24 |   |
| 2.2-03 | Dev cores (2) delivered | 1 | 2025-12-19 | 2025-12-17 |   |
| 2.2-04 | Cores S/N 1-2 received and accepted | 0.3333 | 2026-01-30 | 2026-01-28 |   |
| 2.2-04 | Cores S/N 3-4 received and accepted | 0.3333 | 2026-02-27 | 2026-03-03 |   |
| 2.2-04 | Cores S/N 5-6 received and accepted | 0.3333 | 2026-03-27 | 2026-03-24 | In stores, bin Q14 |
| 2.2-05 | Preliminary stress report released | 0.4 | 2026-02-20 | 2026-02-26 |   |
| 2.2-05 | Post-test stress correlation report released | 0.6 | 2026-11-06 |   |   |
| 3.1-01 | Architecture review closed | 0.45 | 2025-02-14 | 2025-02-28 |   |
| 3.1-01 | Schematic released | 0.55 | 2025-05-16 | 2025-06-06 |   |
| 3.1-02 | Rev A boards powered | 0.5 | 2025-08-01 | 2025-08-29 |   |
| 3.1-02 | Rev B boards functional | 0.5 | 2025-10-31 | 2025-12-05 |   |
| 3.1-03 | Rev C boards through functional test | 1 | 2026-01-30 | 2026-03-13 |   |
| 3.1-04 | Rev D released to fab | 0.5 | 2026-02-20 | 2026-04-17 |   |
| 3.1-04 | Rev D boards pass ATP | 0.5 | 2026-03-27 |   | Boards due 22-May. BR |
| 3.1-05 | Controllers S/N 4-6 built | 0.3 | 2026-04-30 |   |   |
| 3.1-05 | Controller hardware qualification support complete | 0.7 | 2026-09-25 |   |   |
| 3.2-01 | PEM subcontract awarded | 1 | 2025-01-31 | 2025-01-31 |   |
| 3.2-02 | Sub M1 PDR | 0.4 | 2025-04-25 | 2025-04-25 |   |
| 3.2-02 | Sub M2 CDR | 0.6 | 2025-08-22 | 2025-09-05 |   |
| 3.2-03 | Sub M3 EDU 1 delivered | 0.5 | 2025-11-14 | 2025-11-21 |   |
| 3.2-03 | Sub M4 EDU 2 delivered | 0.5 | 2026-01-16 | 2026-01-20 |   |
| 3.2-04 | Sub M5 parts kitted | 0.35 | 2026-02-20 | 2026-02-20 |   |
| 3.2-04 | Sub M6 qual PEMs accepted at source | 0.65 | 2026-04-30 | 2026-04-28 | Source acceptance signed 28-Apr. BR |
| 3.2-05 | Sub M7 unit PEMs 1-2 accepted | 0.5 | 2026-07-31 |   |   |
| 3.2-05 | Sub M8 unit PEMs 3-4 accepted | 0.5 | 2026-09-18 |   |   |
| 4.1-01 | Requirements baselined | 0.6 | 2025-03-28 | 2025-04-11 |   |
| 4.1-01 | Architecture baselined | 0.4 | 2025-05-30 | 2025-06-06 |   |
| 4.1-02 | Build 1 code complete | 0.55 | 2025-09-05 | 2025-09-19 |   |
| 4.1-02 | Build 1 unit test complete | 0.45 | 2025-10-31 | 2025-11-14 |   |
| 4.1-03 | Build 2 code complete | 0.6 | 2026-01-23 | 2026-02-06 |   |
| 4.1-03 | Build 2 unit test complete | 0.4 | 2026-02-27 | 2026-03-20 |   |
| 4.1-05 | Verification results and traceability released | 0.6 | 2026-09-25 |   |   |
| 4.1-05 | Accomplishment summary released | 0.4 | 2026-11-20 |   |   |
| 5.1-01 | Start | 0.5 | 2025-09-08 | 2025-09-15 |   |
| 5.1-01 | Unit through acceptance test (ATP) | 0.5 | 2025-12-19 | 2026-01-09 |   |
| 5.1-02 | Start | 0.5 | 2025-10-20 | 2025-10-27 |   |
| 5.1-02 | Unit through acceptance test (ATP) | 0.5 | 2026-01-30 | 2026-02-13 |   |
| 5.1-03 | Start | 0.5 | 2025-12-08 | 2025-12-15 |   |
| 5.1-03 | Unit through acceptance test (ATP) | 0.5 | 2026-02-27 | 2026-03-18 |   |
| 5.1-04 | Start | 0.5 | 2026-01-12 | 2026-02-09 |   |
| 5.1-04 | Unit through acceptance test (ATP) | 0.5 | 2026-03-31 | 2026-04-29 | Complete less controller. WW |
| 5.1-05 | Start | 0.5 | 2026-03-09 | 2026-04-13 | Frame and duct sub-assembly. Core not in yet. WW |
| 5.1-05 | Unit through acceptance test (ATP) | 0.5 | 2026-05-29 |   |   |
| 5.1-06 | Start | 0.5 | 2026-05-04 |   |   |

… (27 more rows in the original file)

**Sheet: 4.1-04 count**

| Software verification count, 940 requirements total |   |   |
|---|---|---|
| Month end | Verified and witnessed, cum | Open problem reports |
| 2026-02-28 | 92 | 7 |
| 2026-03-31 | 318 | 19 |
| 2026-04-30 | 461 | 23 |

## PTMU\_mail\_export\_2026-05-12.txt

[Open the file](inputs/PTMU_mail_export_2026-05-12.txt) · text, 7 KB

```
Mailbox export, folder PTMU/April report, 13 items, oldest first

From: Vehicle Systems IPT Lead <vehicle.systems.ipt@kittredge-da.com>
To: Malia Wang <malia.wang@harquahala-aero.com>
Date: Thu, 16 Apr 2026 08:52
Subject: EICD Rev F

Malia,
Rev F of the EICD goes into our library today. It adds 14 bus messages the vehicle management computer needs from the PTMU, mostly health data. We need them in your verification build so we can start integration in August. Can your team get going? I don't see this as a big deal, same bus, same rates.
Thanks for being so easy to work with.

------------------------------------------------------------------------

From: Malia Wang <malia.wang@harquahala-aero.com>
To: Vehicle Systems IPT Lead <vehicle.systems.ipt@kittredge-da.com>
Date: Thu, 16 Apr 2026 13:20
Subject: RE: EICD Rev F

Sure. I'm putting four people on it from tomorrow. Looks like 1,500 hours or so all in with test. Will send you message tables next week.
Malia

------------------------------------------------------------------------

From: Danielle Ramirez <danielle.ramirez@harquahala-aero.com>
To: PTMU Program <ptmu-program@harquahala-aero.com>
Date: Wed, 22 Apr 2026 07:15
Subject: Qual rig, yesterday

All,
Core on 001 let go yesterday morning on the hot air rig. Article is off and going to the materials lab. Chamber slot for Phase B is released so the precooler people can't say we sat on it. FRB is stood up, Emeka chairs.
Vibration rig and EMI dates are unchanged for now.
Danielle

------------------------------------------------------------------------

From: Diane Perez <diane.perez@harquahala-aero.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Amber Simmons <amber.simmons@harquahala-aero.com>
Date: Wed, 22 Apr 2026 16:41
Subject: KDA-CDL-011, ground cart port

Sam,
Signed letter from Doris is in the contract file. Emeka and Willie gave me a rough number: $452,000 cost, burdened through G&A, no fee. Level across June to September. I'll have the priced proposal out by the end of June. Nobody has set up a control account for it yet.
Diane

------------------------------------------------------------------------

From: Danielle Ramirez <danielle.ramirez@harquahala-aero.com>
To: PTMU program control <ptmu-control@harquahala-aero.com>
Date: Thu, 30 Apr 2026 15:03
Subject: April status, 6.2 and 7.1

Status is in the file. I took the cycling milestone. We ran the test and we have the data, the report is being written. The repeat is new work and it's in the recovery options.
7.1 no change.
Danielle

------------------------------------------------------------------------

From: Amber Simmons <amber.simmons@harquahala-aero.com>
To: PTMU Program <ptmu-program@harquahala-aero.com>
Date: Tue, 5 May 2026 17:10
Subject: April is closed

April closed tonight. Ledger extract is posted. I can't reopen it, so please don't ask.
AP still has a stack of supplier invoices on the desk, they'll post in May.
Amber

------------------------------------------------------------------------

From: Brian Russell <brian.russell@harquahala-aero.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Willie Welch <willie.welch@harquahala-aero.com>
Date: Wed, 6 May 2026 06:48
Subject: 3.1 and the reserve

Sam,
Before April goes out. 3.1 has been red since the fall because of the Rev B and Rev C turns, and nobody gave us budget for those. There's 1.4M sitting in reserve doing nothing. Can we move 450K into 3.1, dated February, so the cum variance washes out? Then Kittredge stops asking me about it every month. Happy to write the BCR.
Rev D boards are due the 22nd, through ATP by the 29th. Unit 004 is sitting on the bench with no controller until then. I put my ETC in so we finish near budget. Two of the four engineers are still chasing the power-up fault on Rev C, so it's tight, but I'd rather not show a bigger number until Rev D is in.
Brian

------------------------------------------------------------------------

From: Willie Welch <willie.welch@harquahala-aero.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Emeka Li <emeka.li@harquahala-aero.com>
Date: Wed, 6 May 2026 11:30
Subject: Core supplier

Sam,
Salt River shipped us cores that crack at half life. That is a warranty claim all day long. I've put 310K back in the ETC for August and I'll get purchasing to write the letter.
My units: 003 is done, 004 done less controller, 005 started, 006 waits on kits. Nothing in the leak changes my number.
Willie

------------------------------------------------------------------------

From: Doris Flores <doris.flores@kittredge-da.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Diane Perez <diane.perez@harquahala-aero.com>
Date: Thu, 7 May 2026 14:22
Subject: Funding

Samantha,
Three things for your April report please.
1. Our finance people are building the next funding action. I need what you need to get through 30 September, our year end, and what you need to finish. Cost and fee apart.
2. When does the money we have given you run out? Last month's report only said "see subcontract file".
3. From the day I have a number I can stand behind, a funding mod takes us six weeks. I can't shorten that. I can sometimes get a partial in four if someone senior asks and the case is written down.
Doris

------------------------------------------------------------------------

From: Doris Flores <doris.flores@kittredge-da.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Diane Perez <diane.perez@harquahala-aero.com>, Emeka Li <emeka.li@harquahala-aero.com>
Date: Fri, 8 May 2026 10:05
Subject: Similarity

Samantha,
I asked about clearing the repaired core by similarity. The Airworthiness Board won't look at it before its 25 June meeting. The secretary said they have turned down the last two like it, for lack of fatigue data, but they would read a package. Please don't plan on it as a yes.
Doris

------------------------------------------------------------------------

From: Emeka Li <emeka.li@harquahala-aero.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Danielle Ramirez <danielle.ramirez@harquahala-aero.com>
Date: Fri, 8 May 2026 17:36
Subject: Recovery options

Sam,
R2 of the options is in the folder with the supplier quote. Danielle priced the test articles, I priced the redesign. The quote is for whatever quantity we tell them, we used two because that is what we need for qual.
Rev B drawing is on track for the 22nd. Salt River hold the furnace slot to the 29th, after that it goes to somebody else.
If you want my view, A is the cheap one and it keeps Danielle's crew sane.
Emeka

------------------------------------------------------------------------

From: Deer Valley Facilities <facilities@harquahala-aero.com>
To: All Deer Valley <all-dv@harquahala-aero.com>
Date: Mon, 11 May 2026 09:00
Subject: Parking lot C resurfacing

Lot C is closed 18-22 May. Use lot E and the north gate. Shuttle every 15 minutes from 5:30.

------------------------------------------------------------------------

From: Danielle Ramirez <danielle.ramirez@harquahala-aero.com>
To: Samantha Oliver <samantha.oliver@harquahala-aero.com>
Cc: Emeka Li <emeka.li@harquahala-aero.com>
Date: Mon, 11 May 2026 12:44
Subject: RE: Recovery options

Sam,
One more thing, since Emeka spoke for my crew. B is fine with us if the second shift is real people and not the same people twice. The weeks in the table are elapsed weeks for our tasks, from the day Emeka started the redesign. After Phase B starts, everything downstream takes as long as it says in the schedule.
Danielle
```

## Receiving\_and\_open\_PO\_2004417.xlsx

[Open the file](inputs/Receiving_and_open_PO_2004417.xlsx) · Excel workbook, 9 KB

**Sheet: Receipts**

| Receiving log, job 2004417, 1-Jan-26 to 8-May-26 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Amounts are raw PO value. Report run 8-May-26 07:42. |   |   |   |   |   |   |   |   |
| Receiver | Received | PO | Supplier | WP | Description | PO value received | Invoice posted to job | Invoice |
| 88102 | 2026-01-22 | 61702 | Pinal Duct &amp; Fabrication | 5.2-03 | Kit ducts S/N 003-004 | 96400 | 9-Feb-26 | INV 20418 |
| 88109 | 2026-01-22 | 61930 | Dunmore Valve Co. | 5.2-03 | Kit valves S/N 003-004 ln 1-2 | 141300 | 12-Feb-26 | INV 9701 |
| 88110 | 2026-01-22 | 61955 | Aerolane Actuation | 5.2-03 | Kit actuators S/N 003-004 | 118900 | 20-Feb-26 | INV A-3308 |
| 88127 | 2026-01-28 | 61544 | Salt River Thermal Products | 2.2-04 | Cores S/N 1-2, dwg 417-2200 Rev A | 82600 | 18-Feb-26 | INV SR-20488 |
| 88151 | 2026-02-09 | 62310 | Mesa Circuit Works | 3.1-03 | Rev C boards, qty 6 | 21350 | 3-Mar-26 | INV 77190 |
| 88160 | 2026-02-18 | 62188 | Agua Fria Calibration | 6.2-01 | Vibration fixture inserts | 14720 | 11-Mar-26 | INV 29871 |
| 88177 | 2026-02-20 | 61877 | Cascadia Power Conversion | 3.2-04 | Sub M5, qualification PEM parts kitted (milestone certificate) | 211300 | 16-Mar-26 | INV CPC-1105 |
| 88189 | 2026-03-03 | 61544 | Salt River Thermal Products | 2.2-04 | Cores S/N 3-4, dwg 417-2200 Rev A | 82600 | 25-Mar-26 | INV SR-20566 |
| 88201 | 2026-03-12 | 62361 | Copperline Industrial Gas | 6.2-02 | Helium and LN2, March deliveries | 7310 | 16-Apr-26 | INV 5190-26 |
| 88213 | 2026-03-24 | 61544 | Salt River Thermal Products | 2.2-04 | Cores S/N 5-6, dwg 417-2200 Rev A | 82600 | 9-Apr-26 | INV SR-20619 |
| 88240 | 2026-03-27 | 62310 | Mesa Circuit Works | 3.1-04 | Rev C rework parts | 11840 | 14-Apr-26 | INV 77412 |
| 88246 | 2026-04-13 | 62402 | Mesa Circuit Works | 3.1-04 | Rev D stencil and NRE ln 1 | 9240 | 20-Apr-26 | INV 77498 |
| 88249 | 2026-04-15 | 62377 | Pinal Fastener | 5.1-04 | Hardware kits | 3218.75 | 17-Apr-26 | INV 118830 |
| 88251 | 2026-04-21 | 61930 | Dunmore Valve Co. | 5.2-04 | First article charge ln 4 | 4480 | 28-Apr-26 | INV 9920 |
| 88258 | 2026-04-23 | 61930 | Dunmore Valve Co. | 5.2-04 | Kit valves S/N 005-006 ln 3 | 128750 |   |   |
| 88259 | 2026-04-23 | 61702 | Pinal Duct &amp; Fabrication | 5.2-04 | Kit ducts S/N 005-006 | 92600 |   |   |
| 88260 | 2026-04-23 | 61955 | Aerolane Actuation | 5.2-04 | Kit actuators S/N 005-006 | 78800 |   |   |
| 88266 | 2026-04-28 | 61877 | Cascadia Power Conversion | 3.2-04 | Sub M6, qualification PEMs qty 2, source acceptance certificate | 392400 |   | INV CPC-1163 dated 6-May-26, in approval |
| 88268 | 2026-04-29 | 62361 | Copperline Industrial Gas | 6.2-02 | LN2, April deliveries | 6850 |   |   |
| 88274 | 2026-05-05 | 62015 | Gila Harness &amp; Cable | 5.2-04 | Kit lot B harness, partial (1 of 2) | 48200 |   |   |
| 88276 | 2026-05-06 | 62390 | Estrella Office Supply | 1.1-01 | Binders, label stock | 212.4 |   |   |

**Sheet: Open POs**

| Open purchase orders, job 2004417, as of 30-Apr-26 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Open value is raw, not received. Cancellation figure is what we would owe if the order were cancelled now, per PO terms. |   |   |   |   |   |   |
| PO | Supplier | WP | Item | Open value | Owed on cancellation, % of open value | Terms note |
| 61877 | Cascadia Power Conversion | 3.2-05 | Sub M7 and M8, unit PEMs qty 4 | 421000 | 0.75 | Parts on order for both lots |
| 62015 | Gila Harness &amp; Cable | 5.2-04 | Harness sets S/N 005-006 | 96400 | 1 | Cut to length, no return |
| 62044 | Verde Sensors | 5.2-04 | Pressure and temperature sensors | 37400 | 0.6 | Restock 60% |
| 62402 | Mesa Circuit Works | 3.1-04 | Rev D boards qty 8, parts | 46000 | 1 | In fab |
| 62188 | Agua Fria Calibration | 6.2-04 | Endurance rig filters and transducers | 21500 | 0.4 |   |
| 62431 | Copperline Industrial Gas | 6.2-03 | LN2 blanket, chamber runs | 41000 | 0 | Pay as delivered |
| 62418 | Sonoran EMC Lab | 6.2-05 | EMI lab, 3 weeks from 3-Aug | 26500 | 0.25 | 25% inside 120 days |
| 62299 | Lattice Verification Tools | 4.1-04 | License renewal, June | 24000 | 0 | Can be cancelled to 31-May |
