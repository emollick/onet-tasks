# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26118-E-CAL-0011\_R1\_Collector\_Study\_Results.xlsx

[Open the file](inputs/26118-E-CAL-0011_R1_Collector_Study_Results.xlsx) · Excel workbook, 17 KB

**Sheet: Summary**

| Collector System Study - Results Summary for Equipment Specification |   |   |
|---|---|---|
| Landsman Flats Wind Project  \|  Project 26118  \|  Calc 26118-E-CAL-0011 Rev 1  \|  2026-11-20  \|  By C. Diaz |   |   |
| No. | Item | Result |
| 1 | System | 34.5 kV, 3-phase, 60 Hz, solidly grounded wye at main transformer MV winding; one zigzag grounding transformer per circuit on the feeder side of the breaker |
| 2 | Circuits | 6 underground circuits (A to F), direct-buried Al, XLPE 35 kV 100% level, concentric neutral. Loop-through at each GSU; 2 branch points in above-grade junction boxes (JB-B1, JB-E1). No branching inside a GSU. |
| 3 | Maximum system voltage | 36.2 kV |
| 4 | HV voltage at GSU terminals, continuous | 0.976 to 1.043 pu of 34.5 kV across all operating cases (see GSU\_HV\_Results). All cases run on the center tap. |
| 5 | Maximum current through a GSU loop bus | 427 A, at the first turbine of circuits A, B and D (8 WTG, pf 0.90 at LV terminals, 0.975 pu voltage) |
| 6 | Maximum fault duty at a GSU | 14.7 kA sym three-phase at T-18, X/R 9.1; single line-to-ground 15.0 kA at the same GSU; substation bus 16.9 kA, X/R 21. Includes WTG converter contribution. Clearing time 0.15 s primary, 0.50 s backup. |
| 7 | GSU impedance | Modeled at 6.0% on the GSU's own kVA base, X/R 9. Reactive capability at the POI and voltage results were re-run and hold for any nominal impedance from 5.75% to 6.50%. |
| 8 | GSU vector group | HV delta, LV grounded wye, HV leads LV by 30 deg (Dyn1). GSUs are not a 34.5 kV ground source. |
| 9 | Temporary overvoltage | Line-to-ground 1.28 pu for up to 0.50 s on an islanded circuit with grounding transformer in service. Transfer trip to WTGs at 0.15 s. |
| 10 | Surge arresters | 35 kV class dead-front elbow arresters, 30 kV duty cycle / 24.4 kV MCOV, at the open bushings of the last GSU on every run and in both junction boxes. Protective margin above 20% on 150 kV BIL including separation effect. |
| 11 | GSU primary fusing | Partial-range current-limiting fuse in series with expulsion fuse to coordinate with feeder relay 51 curve U3, TD 2.0, pickup 560 A. Fuse minimum melt to be above inrush of 12 x FLA at 0.1 s and 25 x FLA at 0.01 s. Final curves from the GSU supplier required to close out coordination. |
| 12 | Energization | Circuits are energized with up to 8 GSUs connected. Inrush and sympathetic inrush checked; no controlled switching. |

**Sheet: WTG\_Schedule**

| WTG and GSU Pad Schedule (layout rev H) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Landsman Flats Wind Project  \|  Project 26118  \|  Calc 26118-E-CAL-0011 Rev 1  \|  2026-11-20  \|  By C. Diaz |   |   |   |   |   |   |   |   |
| WTG | Status | Circuit | Position from substation | Latitude | Longitude | GSU pad elevation (ft) | GSU pad elevation (m) | Remarks |
| T-01 | BUILD | A | 1 | 39.2124 | -102.953 | 4520 | 1378 |   |
| T-02 | BUILD | A | 2 | 39.2116 | -102.947 | 4575 | 1394 |   |
| T-03 | BUILD | A | 3 | 39.2108 | -102.941 | 4615 | 1407 |   |
| T-04 | BUILD | A | 4 | 39.2125 | -102.935 | 4589 | 1399 |   |
| T-05 | BUILD | A | 5 | 39.2125 | -102.93 | 4576 | 1395 |   |
| T-06 | BUILD | A | 6 | 39.2118 | -102.923 | 4599 | 1402 |   |
| T-07 | BUILD | A | 7 | 39.2121 | -102.917 | 4557 | 1389 |   |
| T-08 | BUILD | A | 8 | 39.2137 | -102.912 | 4605 | 1404 |   |
| T-09 | BUILD | B | 1 | 39.2297 | -102.953 | 4617 | 1407 |   |
| T-10 | BUILD | B | 2 | 39.2289 | -102.946 | 4589 | 1399 |   |
| T-11 | BUILD | B | 3 | 39.2294 | -102.94 | 4613 | 1406 |   |
| T-12 | DELETED |   |   |   |   |   |   | Deleted at layout rev F |
| T-13 | BUILD | B | 4 | 39.2285 | -102.935 | 4608 | 1405 |   |
| T-14 | BUILD | B | 5 | 39.2283 | -102.929 | 4592 | 1400 |   |
| T-15 | BUILD | B | 6 | 39.2296 | -102.924 | 4615 | 1407 |   |
| T-16 | BUILD | B | 7 | 39.2271 | -102.918 | 4596 | 1401 |   |
| T-17 | BUILD | B | 8 | 39.2302 | -102.911 | 4583 | 1397 |   |
| T-18 | BUILD | C | 1 | 39.2454 | -102.953 | 4728 | 1441 |   |
| T-19 | BUILD | C | 2 | 39.2445 | -102.947 | 4655 | 1419 |   |
| T-20 | BUILD | C | 3 | 39.2441 | -102.941 | 4718 | 1438 |   |
| T-21 | BUILD | C | 4 | 39.2433 | -102.935 | 4746 | 1447 |   |
| T-22 | BUILD | C | 5 | 39.2469 | -102.929 | 4667 | 1423 |   |
| T-23 | BUILD | C | 6 | 39.2441 | -102.924 | 4717 | 1438 |   |
| T-24 | BUILD | C | 7 | 39.2435 | -102.917 | 4703 | 1433 |   |
| T-25 | BUILD | D | 1 | 39.2076 | -102.901 | 4715 | 1437 |   |
| T-26 | BUILD | D | 2 | 39.2098 | -102.895 | 4735 | 1443 |   |
| T-27 | BUILD | D | 3 | 39.209 | -102.888 | 4685 | 1428 |   |
| T-28 | BUILD | D | 4 | 39.2091 | -102.883 | 4745 | 1446 |   |
| T-29 | BUILD | D | 5 | 39.2097 | -102.876 | 4729 | 1441 |   |
| T-30 | BUILD | D | 6 | 39.2074 | -102.871 | 4773 | 1455 |   |
| T-31 | DELETED |   |   |   |   |   |   | Deleted at layout rev G, setback |
| T-32 | BUILD | D | 7 | 39.2097 | -102.865 | 4769 | 1454 |   |
| T-33 | BUILD | D | 8 | 39.2098 | -102.86 | 4766 | 1453 |   |
| T-34 | BUILD | E | 1 | 39.2253 | -102.901 | 4758 | 1450 |   |
| T-35 | BUILD | E | 2 | 39.2231 | -102.894 | 4807 | 1465 |   |
| T-36 | BUILD | E | 3 | 39.2245 | -102.888 | 4774 | 1455 |   |
| T-37 | BUILD | E | 4 | 39.2227 | -102.883 | 4766 | 1453 |   |
| T-38 | BUILD | E | 5 | 39.2241 | -102.877 | 4819 | 1469 |   |
| T-39 | BUILD | E | 6 | 39.224 | -102.871 | 4820 | 1469 |   |
| T-40 | BUILD | E | 7 | 39.2243 | -102.866 | 4825 | 1471 |   |
| T-41 | BUILD | F | 1 | 39.2422 | -102.9 | 4862 | 1482 |   |
| T-42 | BUILD | F | 2 | 39.2403 | -102.895 | 4781 | 1457 |   |
| T-43 | BUILD | F | 3 | 39.2415 | -102.888 | 4792 | 1461 |   |
| T-44 | BUILD | F | 4 | 39.2396 | -102.883 | 4756 | 1450 |   |
| T-45 | BUILD | F | 5 | 39.2391 | -102.877 | 4764 | 1452 |   |
| T-46 | BUILD | F | 6 | 39.2419 | -102.871 | 4754 | 1449 |   |
| T-47 | BUILD | F | 7 | 39.24 | -102.865 | 4838 | 1475 |   |
| T-48 | ALTERNATE |   |   | 39.2441 | -102.906 | 4702 | 1433 | Permitted alternate, not in the build |
| T-49 | ALTERNATE |   |   | 39.2095 | -102.854 | 4735 | 1443 | Permitted alternate, not in the build |
| T-50 | ALTERNATE |   |   | 39.2236 | -102.854 | 4788 | 1459 | Permitted alternate, not in the build |
| T-51 | ALTERNATE |   |   | 39.2422 | -102.854 | 4811 | 1466 | Permitted alternate, not in the build |
| Position 1 is nearest the substation. |   |   |   |   |   |   |   |   |

**Sheet: Circuit\_Sections**

| Collector Circuit Sections |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Landsman Flats Wind Project  \|  Project 26118  \|  Calc 26118-E-CAL-0011 Rev 1  \|  2026-11-20  \|  By C. Diaz |   |   |   |   |   |   |   |
| Circuit | From (substation side) | To | Conductor (AWG / kcmil) | Length (ft) | WTGs carried | MW carried | Max current (A) |
| A | SUB 34.5 kV bus | T-01 | 1000 Al | 14200 | 8 | 22.4 | 427 |
| A | T-01 | T-02 | 1000 Al | 3000 | 7 | 19.6 | 374 |
| A | T-02 | T-03 | 500 Al | 3330 | 6 | 16.8 | 320 |
| A | T-03 | T-04 | 500 Al | 1680 | 5 | 14 | 267 |
| A | T-04 | T-05 | 500 Al | 1580 | 4 | 11.2 | 214 |
| A | T-05 | T-06 | 500 Al | 2470 | 3 | 8.4 | 160 |
| A | T-06 | T-07 | 4/0 Al | 2210 | 2 | 5.6 | 107 |
| A | T-07 | T-08 | 4/0 Al | 3170 | 1 | 2.8 | 53 |
| B | SUB 34.5 kV bus | T-09 | 1000 Al | 9650 | 8 | 22.4 | 427 |
| B | T-09 | T-10 | 1000 Al | 1590 | 7 | 19.6 | 374 |
| B | T-10 | T-11 | 500 Al | 2370 | 6 | 16.8 | 320 |
| B | T-11 | JB-B1 | 500 Al | 650 | 5 | 14 | 267 |
| B | JB-B1 | T-13 | 500 Al | 1490 | 3 | 8.4 | 160 |
| B | T-13 | T-14 | 4/0 Al | 3150 | 2 | 5.6 | 107 |
| B | T-14 | T-15 | 4/0 Al | 2660 | 1 | 2.8 | 53 |
| B | JB-B1 | T-16 | 4/0 Al | 1480 | 2 | 5.6 | 107 |
| B | T-16 | T-17 | 4/0 Al | 2470 | 1 | 2.8 | 53 |
| C | SUB 34.5 kV bus | T-18 | 1000 Al | 3850 | 7 | 19.6 | 374 |
| C | T-18 | T-19 | 500 Al | 1680 | 6 | 16.8 | 320 |
| C | T-19 | T-20 | 500 Al | 1550 | 5 | 14 | 267 |
| C | T-20 | T-21 | 500 Al | 2290 | 4 | 11.2 | 214 |
| C | T-21 | T-22 | 500 Al | 2460 | 3 | 8.4 | 160 |
| C | T-22 | T-23 | 4/0 Al | 1490 | 2 | 5.6 | 107 |
| C | T-23 | T-24 | 4/0 Al | 2150 | 1 | 2.8 | 53 |
| D | SUB 34.5 kV bus | T-25 | 1000 Al | 6900 | 8 | 22.4 | 427 |
| D | T-25 | T-26 | 1000 Al | 1680 | 7 | 19.6 | 374 |
| D | T-26 | T-27 | 500 Al | 2380 | 6 | 16.8 | 320 |
| D | T-27 | T-28 | 500 Al | 2130 | 5 | 14 | 267 |
| D | T-28 | T-29 | 500 Al | 1500 | 4 | 11.2 | 214 |
| D | T-29 | T-30 | 500 Al | 2330 | 3 | 8.4 | 160 |
| D | T-30 | T-32 | 4/0 Al | 2550 | 2 | 5.6 | 107 |
| D | T-32 | T-33 | 4/0 Al | 1750 | 1 | 2.8 | 53 |
| E | SUB 34.5 kV bus | T-34 | 1000 Al | 12700 | 7 | 19.6 | 374 |
| E | T-34 | T-35 | 500 Al | 2680 | 6 | 16.8 | 320 |
| E | T-35 | JB-E1 | 500 Al | 510 | 5 | 14 | 267 |
| E | JB-E1 | T-36 | 500 Al | 2740 | 3 | 8.4 | 160 |
| E | T-36 | T-37 | 4/0 Al | 1540 | 2 | 5.6 | 107 |
| E | T-37 | T-38 | 4/0 Al | 3030 | 1 | 2.8 | 53 |
| E | JB-E1 | T-39 | 4/0 Al | 2960 | 2 | 5.6 | 107 |
| E | T-39 | T-40 | 4/0 Al | 2520 | 1 | 2.8 | 53 |
| F | SUB 34.5 kV bus | T-41 | 1000 Al | 18350 | 7 | 19.6 | 374 |
| F | T-41 | T-42 | 500 Al | 3270 | 6 | 16.8 | 320 |
| F | T-42 | T-43 | 500 Al | 1760 | 5 | 14 | 267 |
| F | T-43 | T-44 | 500 Al | 2790 | 4 | 11.2 | 214 |
| F | T-44 | T-45 | 500 Al | 2580 | 3 | 8.4 | 160 |
| F | T-45 | T-46 | 4/0 Al | 2120 | 2 | 5.6 | 107 |
| F | T-46 | T-47 | 4/0 Al | 3310 | 1 | 2.8 | 53 |
| Max current at pf 0.90 at LV terminals and 0.975 pu voltage. |   |   |   |   |   |   |   |

**Sheet: GSU\_HV\_Results**

| Results at GSU HV Terminals |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Landsman Flats Wind Project  \|  Project 26118  \|  Calc 26118-E-CAL-0011 Rev 1  \|  2026-11-20  \|  By C. Diaz |   |   |   |   |   |   |   |   |   |   |
| WTG | Circuit | HV connection | Fed from | Feeds on to | Max loop bus current (A) | 3-ph fault (kA sym) | X/R | SLG fault (kA sym) | Min voltage (pu) | Max voltage (pu) |
| T-01 | A | Loop-through | SUB 34.5 kV bus | T-02 | 427 | 10.9 | 4.5 | 10.4 | 0.978 | 1.035 |
| T-02 | A | Loop-through | T-01 | T-03 | 374 | 10.1 | 4.1 | 9.6 | 0.978 | 1.037 |
| T-03 | A | Loop-through | T-02 | T-04 | 320 | 9.2 | 3.4 | 8.5 | 0.977 | 1.039 |
| T-04 | A | Loop-through | T-03 | T-05 | 267 | 8.8 | 3.1 | 8 | 0.977 | 1.04 |
| T-05 | A | Loop-through | T-04 | T-06 | 214 | 8.4 | 2.9 | 7.6 | 0.977 | 1.04 |
| T-06 | A | Loop-through | T-05 | T-07 | 160 | 7.9 | 2.7 | 7 | 0.976 | 1.041 |
| T-07 | A | Loop-through | T-06 | T-08 | 107 | 7.3 | 2.2 | 6.3 | 0.976 | 1.042 |
| T-08 | A | End of run | T-07 | - | 53 | 6.6 | 1.8 | 5.4 | 0.976 | 1.043 |
| T-09 | B | Loop-through | SUB 34.5 kV bus | T-10 | 427 | 12.3 | 5.6 | 12.1 | 0.979 | 1.033 |
| T-10 | B | Loop-through | T-09 | T-11 | 374 | 11.8 | 5.1 | 11.5 | 0.979 | 1.033 |
| T-11 | B | Loop-through | T-10 | JB-B1 | 320 | 10.9 | 4.1 | 10.4 | 0.978 | 1.035 |
| T-13 | B | Loop-through | JB-B1 | T-14 | 160 | 10.2 | 3.5 | 9.5 | 0.978 | 1.036 |
| T-14 | B | Loop-through | T-13 | T-15 | 107 | 8.9 | 2.4 | 7.8 | 0.978 | 1.037 |
| T-15 | B | End of run | T-14 | - | 53 | 8 | 1.9 | 6.7 | 0.978 | 1.038 |
| T-16 | B | Loop-through | JB-B1 | T-17 | 107 | 10 | 3 | 9.2 | 0.978 | 1.036 |
| T-17 | B | End of run | T-16 | - | 53 | 9 | 2.3 | 7.9 | 0.978 | 1.037 |
| T-18 | C | Loop-through | SUB 34.5 kV bus | T-19 | 374 | 14.7 | 9.1 | 15 | 0.98 | 1.029 |
| T-19 | C | Loop-through | T-18 | T-20 | 320 | 13.8 | 6.3 | 13.8 | 0.98 | 1.03 |
| T-20 | C | Loop-through | T-19 | T-21 | 267 | 13 | 5.1 | 12.8 | 0.98 | 1.031 |
| T-21 | C | Loop-through | T-20 | T-22 | 214 | 12 | 4 | 11.5 | 0.98 | 1.032 |
| T-22 | C | Loop-through | T-21 | T-23 | 160 | 11.1 | 3.4 | 10.3 | 0.979 | 1.033 |
| T-23 | C | Loop-through | T-22 | T-24 | 107 | 10.3 | 2.7 | 9.3 | 0.979 | 1.034 |
| T-24 | C | End of run | T-23 | - | 53 | 9.4 | 2.1 | 8.1 | 0.979 | 1.034 |
| T-25 | D | Loop-through | SUB 34.5 kV bus | T-26 | 427 | 13.4 | 6.7 | 13.4 | 0.98 | 1.031 |
| T-26 | D | Loop-through | T-25 | T-27 | 374 | 12.7 | 5.9 | 12.6 | 0.979 | 1.032 |
| T-27 | D | Loop-through | T-26 | T-28 | 320 | 11.7 | 4.5 | 11.3 | 0.979 | 1.034 |
| T-28 | D | Loop-through | T-27 | T-29 | 267 | 10.9 | 3.8 | 10.3 | 0.979 | 1.035 |
| T-29 | D | Loop-through | T-28 | T-30 | 214 | 10.4 | 3.4 | 9.7 | 0.978 | 1.035 |
| T-30 | D | Loop-through | T-29 | T-32 | 160 | 9.7 | 3 | 8.9 | 0.978 | 1.036 |
| T-32 | D | Loop-through | T-30 | T-33 | 107 | 8.7 | 2.3 | 7.6 | 0.978 | 1.037 |
| T-33 | D | End of run | T-32 | - | 53 | 8.2 | 2 | 6.9 | 0.978 | 1.038 |
| T-34 | E | Loop-through | SUB 34.5 kV bus | T-35 | 374 | 11.3 | 4.8 | 10.9 | 0.979 | 1.033 |
| T-35 | E | Loop-through | T-34 | JB-E1 | 320 | 10.4 | 3.9 | 9.8 | 0.978 | 1.035 |
| T-36 | E | Loop-through | JB-E1 | T-37 | 160 | 9.5 | 3.2 | 8.7 | 0.978 | 1.036 |
| T-37 | E | Loop-through | T-36 | T-38 | 107 | 8.9 | 2.6 | 7.9 | 0.978 | 1.037 |
| T-38 | E | End of run | T-37 | - | 53 | 7.9 | 2 | 6.7 | 0.978 | 1.038 |
| T-39 | E | Loop-through | JB-E1 | T-40 | 107 | 9.1 | 2.5 | 8 | 0.978 | 1.037 |
| T-40 | E | End of run | T-39 | - | 53 | 8.2 | 2 | 6.9 | 0.978 | 1.037 |
| T-41 | F | Loop-through | SUB 34.5 kV bus | T-42 | 374 | 9.8 | 4 | 9.3 | 0.978 | 1.036 |
| T-42 | F | Loop-through | T-41 | T-43 | 320 | 9 | 3.3 | 8.2 | 0.977 | 1.038 |
| T-43 | F | Loop-through | T-42 | T-44 | 267 | 8.6 | 3.1 | 7.8 | 0.977 | 1.039 |
| T-44 | F | Loop-through | T-43 | T-45 | 214 | 8 | 2.8 | 7.1 | 0.977 | 1.04 |
| T-45 | F | Loop-through | T-44 | T-46 | 160 | 7.5 | 2.5 | 6.6 | 0.976 | 1.041 |
| T-46 | F | Loop-through | T-45 | T-47 | 107 | 7 | 2.2 | 5.9 | 0.976 | 1.042 |
| T-47 | F | End of run | T-46 | - | 53 | 6.3 | 1.8 | 5.1 | 0.976 | 1.043 |

## 26118-G-DBM-0001\_R2\_Design\_Basis.docx

[Open the file](inputs/26118-G-DBM-0001_R2_Design_Basis.docx) · Word document, 40 KB

**Design Basis Memorandum: Electrical and Site Criteria**

| Project            | Landsman Flats Wind, Kit Carson County, Colorado |
|--------------------|--------------------------------------------------|
| Owner              | Landsman Flats Wind, LLC                         |
| Project no.        | 26118                                            |
| Document           | 26118-G-DBM-0001, Rev 2, November 24, 2026       |
| Prepared / checked | T. Martinez / A. Abebe                           |

| **Rev** | **Date**   | **Description**                                |
|---------|------------|------------------------------------------------|
| 0       | 2026-09-08 | Issued with EPC proposal                       |
| 1       | 2026-10-19 | Climate data updated to 30-year station record |
| 2       | 2026-11-24 | Layout rev H, 45 WTG; division of supply added |

#### 1. Project

The project is a 126 MW wind farm of 45 turbines rated 2,800 kW each, connected by six 34.5 kV underground circuits to a new 34.5/230 kV collector substation. Each turbine has a pad-mounted GSU next to the tower base. Scheduled backfeed is August 1, 2028. Scheduled commercial operation is November 30, 2028.

#### 2. Site conditions

| **Condition**                      | **Design value**                                                         | **Source**                    |
|------------------------------------|--------------------------------------------------------------------------|-------------------------------|
| GSU pad elevation, built positions | 4,520 to 4,862 ft above sea level                                        | WTG schedule, layout rev H    |
| Maximum ambient temperature        | 43 °C (109 °F)                                                           | 30-year station record + 1 °C |
| Maximum 24-hour average ambient    | 32 °C (90 °F)                                                            | 30-year station record        |
| Minimum ambient temperature        | -34 °C (-29 °F)                                                          | 30-year station record        |
| Annual average temperature         | 10 °C (50 °F)                                                            | Station normals               |
| Relative humidity                  | 5% to 100%, condensing                                                   | Station normals               |
| Solar radiation                    | 1,100 W/m² maximum                                                       | NREL TMY file                 |
| Basic wind speed                   | 110 mph, 3-second gust, Risk Category II, Exposure C                     | ASCE 7-16                     |
| Ground snow load                   | 30 psf                                                                   | Kit Carson County             |
| Ice                                | 0.5 in radial with 40 mph concurrent wind                                | NESC / ASCE 7-16              |
| Hail                               | Up to 2 in diameter, several events per year                             | Owner site data               |
| Seismic                            | SDS 0.11 g, SD1 0.06 g, Site Class D, SDC B                              | Geotechnical report GR-2207   |
| Atmosphere                         | Rural, non-corrosive, frequent blowing dust. No salt exposure.           | Site visit 2026-07-15         |
| Lightning                          | Ground flash density 4 flashes/km²/yr                                    | Owner site data               |
| Wildlife                           | Rodents and snakes enter open cabinets. Cattle graze among the turbines. | Site visit 2026-07-15         |

#### 3. Collector electrical system

| **Parameter**                                               | **Value**                                                             |
|-------------------------------------------------------------|-----------------------------------------------------------------------|
| Nominal voltage                                             | 34.5 kV, 3-phase, 3-wire plus concentric neutral, 60 Hz               |
| Maximum system voltage                                      | 36.2 kV                                                               |
| System grounding                                            | Solidly grounded at substation; grounding transformer on each circuit |
| BIL, substation equipment                                   | 200 kV                                                                |
| BIL, collector cable, dead-front and pad-mounted equipment  | 150 kV                                                                |
| Collector cable                                             | Single-core Al, 35 kV, 100% level, 4/0 AWG to 1,000 kcmil             |
| Fault duty, voltage range, load currents, arresters, fusing | See 26118-E-CAL-0011                                                  |
| SCADA supply to GSU                                         | None. GSU contacts connect to the turbine controller.                 |

#### 4. Civil and environmental

Each GSU is set on a precast concrete box pad beside the tower. The box is open below for HV and LV cable entry. The pad is level within 1/4 in over its length. Pad size and cable openings are controlled by Civil.

Natural ester is counted as oil under 40 CFR 112. Secondary containment is a gravel-filled lined ring around each box pad and is in the civil scope. GSUs need no containment of their own.

Ground ring: 4/0 AWG bare copper, two tails at each box pad.

#### 5. Division of supply at the GSU

| **Item**                                                       | **Supplied by**                | **Installed by** |
|----------------------------------------------------------------|--------------------------------|------------------|
| GSU, complete, filled, with internal switch and fuses          | GSU supplier                   | Contractor       |
| HV apparatus bushings, parking stands, bushing protective caps | GSU supplier                   | GSU supplier     |
| Elbows, dead-end plugs, elbow arresters, cable                 | Contractor (collector package) | Contractor       |
| LV spade terminals and their supports on the GSU               | GSU supplier                   | GSU supplier     |
| LV cable, lugs, bolting hardware for lugs                      | Contractor                     | Contractor       |
| Contact terminal box on GSU and wiring inside GSU              | GSU supplier                   | GSU supplier     |
| Control cable from GSU to tower base                           | Contractor                     | Contractor       |
| Box pad, conduit, ground ring, containment                     | Contractor (civil)             | Contractor       |
| Anchor clips or cleats                                         | GSU supplier                   | Contractor       |
| Freight to site                                                | GSU supplier                   | \-               |
| Unloading and setting                                          | \-                             | Contractor       |
| Field tests after setting                                      | \-                             | Contractor       |
| Padlocks                                                       | Owner                          | Owner            |

#### 6. Codes and units

NESC (IEEE C2) governs the wind farm. NFPA 70 applies inside the O&M building only. Equipment standards are those in force on the date of the purchase order. Project documents are in US customary units with metric in parentheses where useful to suppliers; electrical quantities are in SI.

#### 7. Document numbers reserved

| **Number**       | **Title**                                         |
|------------------|---------------------------------------------------|
| 26118-E-CAL-0011 | Collector system study                            |
| 26118-E-CAL-0014 | GSU rating, impedance and loss evaluation factors |
| 26118-E-SPC-0007 | Generator step-up transformers, pad-mounted       |
| 26118-E-SPC-0008 | 35 kV collector cable                             |
| 26118-E-SPC-0009 | Collector junction boxes                          |
| 26118-C-DWG-0120 | GSU box pad, plan and sections                    |

## ENG-STD-014\_R6\_Purchase\_Specifications.docx

[Open the file](inputs/ENG-STD-014_R6_Purchase_Specifications.docx) · Word document, 40 KB

**ENG-STD-014: Equipment Purchase Specifications**

Applies to: all engineered equipment bought by the Power & Renewables Group. Custodian: Engineering Standards, Jacksonville.

#### 1. Purpose

A purchase specification tells a supplier what to build and what to prove. It becomes part of the purchase order. This standard sets the arrangement, wording and attachments so that Procurement, suppliers and field staff find the same thing in the same place on every job.

#### 2. Arrangement

Use these numbered sections, in this order. Keep the section even if it holds one line.

| **Section**                                | **Contents**                                                                                                                                                         |
|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Scope                                    | Equipment, quantity, what Seller supplies, what others supply                                                                                                        |
| 2 Codes and standards                      | Only those that apply to the equipment; order of precedence if they conflict                                                                                         |
| 3 Service conditions                       | Site environment, electrical system, duty                                                                                                                            |
| 4 Rating and performance                   | Every value the Seller designs to or guarantees                                                                                                                      |
| 5 Design and construction                  | Active part, tank, terminals, finish                                                                                                                                 |
| 6 Accessories and controls                 | Gauges, contacts, wiring, interface to other equipment                                                                                                               |
| 7 Tests and inspection                     | Test, standard, extent, acceptance limit, witness points                                                                                                             |
| 8 Submittals                               | Document, quantity or format, due date, review time                                                                                                                  |
| 9 Packing, delivery and storage            | Delivery lots and dates, shipping condition, unloading, storage                                                                                                      |
| 10 Quality, spare parts and warranty       | QA program, spares, warranty terms                                                                                                                                   |
| Attachment A: Data sheet                   | All Buyer-specified values in a table with units. Must agree with sections 3 to 6.                                                                                   |
| Attachment B: Bidder's data and guarantees | Table for the bidder to fill in: guaranteed values, design data, dimensions and weights, sub-suppliers, delivery. Buyer's limit shown next to each guaranteed value. |
| Attachment C: Evaluation and exceptions    | How technical bids are evaluated. Form for exceptions by clause number.                                                                                              |

#### 3. Wording

- "Shall" for a requirement on the Seller. "Will" for something the Buyer does. Do not use "should", "adequate", "suitable for the purpose" or "or equal" without saying by what measure.

- One requirement, one place. Refer to it elsewhere by clause number. The data sheet is the only place where values are repeated.

- Number every clause (4.1, 4.1.1) so that a bidder can take exception to it.

- State performance and limits. Do not name a manufacturer or a catalog number. If only one design will fit an interface, give the dimension or rating that makes it so.

- Do not repeat the text of an industry standard. Cite it, and write down only the choices it leaves to the purchaser and the points where the job differs from it.

- Give every value with its unit, its basis (base kVA, reference temperature) and its tolerance where one applies.

- No "TBD" or "later" in an issued revision. If a value truly comes from the Seller, put it in Attachment B.

- Contract terms, price and payment belong to Procurement. Leave them out.

#### 4. Confidential information

The specification goes to several bidders. Do not include prices, financial assumptions, the prime contract, or third-party documents that their owner does not permit us to pass on. Restate the requirement in our own words.

#### 5. Cover page and page header

The cover page carries: company name, project name and number, Owner, document title, document number, revision, date, and the signature block (Prepared, Checked, Approved) with a revision table. The page header carries the document number and revision. Page numbers are "Page x of y". Include a table of contents if the document is over ten pages.

#### 6. Revisions

| **Revision** | **Meaning**                                                                 |
|--------------|-----------------------------------------------------------------------------|
| A, B, C ...  | Draft for internal check. Complete in content, not yet released to bidders. |
| 0            | Issued for bid                                                              |
| 1, 2 ...     | Conformed or changed after issue for bid                                    |

#### 7. Supporting calculation

Values worked out by Engineering (ratings, limits, evaluation factors) are backed by a calculation under its own number. A spreadsheet is accepted. It states purpose, inputs with source document and revision, method, results, and has live formulas so that the checker can follow it. The calculation is filed with the project and is not sent to bidders.

#### 8. File format

Issue the specification as an editable Word file until revision 0. File name: document number, underscore, R and revision, for example 26001-E-SPC-0002_RA.docx. Calculations follow the same pattern.

## LFW\_EPC\_Exhibit\_B-4\_Section\_7\_GSU.pdf

[Open the file](inputs/LFW_EPC_Exhibit_B-4_Section_7_GSU.pdf) · PDF, 49 KB

```
--- page 1 of 3 ---
Landsman Flats Wind, LLC
Exhibit B-4, Section 7
Conformed copy, September 30, 2026. Confidential.
Page 1
EXHIBIT B-4
OWNER'S TECHNICAL REQUIREMENTS: ELECTRICAL BALANCE OF PLANT
Engineering, Procurement and Construction Agreement between Landsman Flats Wind, LLC ("Owner") and
Talbot Hammond Constructors, Inc. ("Contractor"), dated September 30, 2026. Conformed copy. Excerpt:
Section 7 only. Sections 1 to 6 and 8 to 15 are not reproduced here.
7. GENERATOR STEP-UP TRANSFORMERS (GSU)
7.1 General
7.1.1  Contractor shall supply one three-phase, pad-mounted, compartmental GSU for each Wind Turbine, plus
spare GSUs at the rate of one for each 25 installed GSUs or fraction of 25.
7.1.2  All GSUs, spares included, shall be of one design and fully interchangeable between turbine positions.
7.1.3  The GSU manufacturer shall have at least 5 years' experience with pad-mounted units for wind generation
and at least 200 units of 2,500 kVA or larger in wind service in North America.
7.1.4  GSU losses and ratings shall be based on the IEEE C57.12 series. Requirements of the Wind Turbine
supplier apply in addition to this Exhibit. Where they differ, the more stringent governs.
7.2 Rating
7.2.1  The nameplate kVA shall be a single self-cooled rating at 65 °C average winding rise and usual service
conditions per IEEE C57.12.00. Forced cooling is not permitted.
7.2.2  The nameplate kVA shall be not less than the Wind Turbine's maximum continuous apparent power over
its full power factor range, corrected for site altitude and ambient temperature, then rounded up to the next
multiple of 50 kVA. Correction shall use 0.4% per 100 m above 1,000 m, at the highest GSU pad, and
1.5% per °C of maximum 24-hour average ambient above 30 °C.
7.2.3  The HV winding shall have a de-energized tap changer, externally operated and padlockable, with two
2.5% taps above and two 2.5% taps below rated voltage, all at full capacity.
7.2.4  Average sound level shall not exceed 63 dB(A), measured at rated voltage and no load per IEEE
C57.12.90.
7.3 Loss evaluation
7.3.1  GSU bids shall be compared on evaluated cost: bid price + (A x guaranteed no-load loss, kW) + (B x
guaranteed load loss, kW). No-load loss is at rated voltage, 20 °C reference. Load loss is at nameplate
kVA, center tap, 85 °C reference. Contractor shall compute A and B in $/kW, round each to the nearest
$10/kW, and state them in the request for bids.
7.3.2  Basis: energy value $31.40/MWh, flat; evaluation period 25 years; discount rate 7.5%; end-of-year
payments; no escalation.
7.3.3  Factor A shall assume that the GSU is energized 8,760 hours per year. Factor B shall use the Owner's
annual power duration table for one average turbine, load loss in proportion to the square of kVA load at
rated voltage, and 0.98 power factor at all loads.
7.3.4  The energy value, discount rate and power duration table are confidential. They shall not be given to
bidders. Factors A and B may be.

--- page 2 of 3 ---
Landsman Flats Wind, LLC
Exhibit B-4, Section 7
Conformed copy, September 30, 2026. Confidential.
Page 2
7.3.5  If the tested average loss of all GSUs exceeds the guaranteed value, the purchase price shall be reduced by
the excess in kW times the same factor, for each GSU. No credit is given for lower losses. A GSU that
exceeds guaranteed no-load loss by more than 10% or guaranteed total loss by more than 6% may be
rejected.
7.4 Liquid and tank
7.4.1  The insulating liquid shall be new natural ester, less-flammable type, per IEEE C57.147, cooling class
KNAN. PCB content shall be non-detectable and stated on the nameplate. Cellulose insulation shall be
thermally upgraded.
7.4.2  Tanks shall be sealed, with welded or bolted and gasketed cover, and designed for the full liquid
temperature range at site. Bolted radiators are not permitted.
7.4.3  The enclosure shall meet IEEE C57.12.28, including tamper resistance. Color: Munsell 7GY 3.29/1.5
green. Coating damage shall be repaired before shipment.
7.4.4  Windings may be copper or aluminum. Bids shall state the material.
7.5 High-voltage side
7.5.1  HV terminations shall be dead-front, per IEEE 386, arranged for loop feed on every GSU, with current
class not less than the maximum collector current that can pass through any GSU.
7.5.2  Each GSU shall have an internal, gang-operated, two-position load-break switch that disconnects the
transformer winding and leaves the loop bus energized. It shall be operable by hot stick from the HV
compartment.
7.5.3  Each phase shall have a hot-stick removable expulsion fuse (bayonet type with drip guard) in series with an
under-oil partial-range current-limiting fuse.
7.6 Accessories
7.6.1  Each GSU shall have: dial liquid thermometer with maximum pointer; magnetic liquid level gauge;
pressure-vacuum gauge; pressure relief device; drain valve with sampler, inside the LV compartment and
lockable; upper fill/filter press valve; nitrogen/air test port; nameplate and one-line diagram of stainless
steel per IEEE C57.12.00. Alarm contacts shall suit the Wind Turbine controller. Contact wiring shall be
brought to one terminal box accessible without opening the HV compartment.
7.6.2  A liquid sample shall be obtainable without opening the HV compartment and with the GSU energized.

--- page 3 of 3 ---
Landsman Flats Wind, LLC
Exhibit B-4, Section 7
Conformed copy, September 30, 2026. Confidential.
Page 3
7.7 Tests
Test (IEEE C57.12.90 unless noted)
Extent
Winding resistance; ratio; polarity and phase relation; applied and induced
voltage; tank leak
Every GSU
No-load loss and exciting current at 100% and 110% rated voltage
Every GSU
Impedance and load loss, center tap
Every GSU
Functional check of gauges, contacts and switch
Every GSU
Temperature rise, at nameplate kVA and maximum losses
First GSU
Lightning impulse, all HV and LV terminals
First GSU and one further GSU from
each delivery lot
Sound level
First GSU
Insulation power factor; dissolved gas analysis before and after temperature rise
test
First GSU
Short-circuit withstand
Certified report of a like design, not
over 5 years old
7.7.1  Owner and Contractor may witness all tests on the first GSU. Contractor shall give Owner 15 business
days' notice.
7.8 Spare parts, warranty and documents
7.8.1  Contractor shall furnish, with the first delivery: one three-phase set of each fuse type for each 10 installed
GSUs or fraction of 10; two HV bushings; two LV phase bushings and one neutral bushing; one complete
gasket set for each spare GSU; one of each gauge.
7.8.2  The GSU warranty shall run 60 months from energization or 66 months from delivery, whichever ends
first, and shall include removal, freight both ways and reinstallation.
7.8.3  Owner shall receive certified outline, nameplate and wiring drawings for review (10 business days), and
test reports for each serial number before shipment.
```

## LFW\_WTG\_Power\_Duration\_P50.csv

[Open the file](inputs/LFW_WTG_Power_Duration_P50.csv) · CSV table, 1 KB

| # Landsman Flats Wind - Owner energy assessment rev 3 (2026-08-21) |   |   |
|---|---|---|
| # Site-average WTG: net power at LV terminals after wake | availability | icing and curtailment; P50 long-term year |
| # Hours in the zero bin include calm | high-wind cut-out and turbine downtime |   |
| bin\_kW | mean\_power\_kW | hours\_per\_year |
| 0 | 0 | 1037.6 |
| 0-100 | 69 | 279.1 |
| 100-200 | 147 | 446.5 |
| 200-300 | 251 | 336.5 |
| 300-400 | 349 | 352.6 |
| 400-500 | 450 | 260.0 |
| 500-600 | 550 | 276.3 |
| 600-700 | 650 | 273.6 |
| 700-800 | 748 | 214.6 |
| 800-900 | 850 | 216.3 |
| 900-1000 | 949 | 208.0 |
| 1000-1100 | 1049 | 217.1 |
| 1100-1200 | 1147 | 180.4 |
| 1200-1300 | 1249 | 170.5 |
| 1300-1400 | 1350 | 169.3 |
| 1400-1500 | 1451 | 167.7 |
| 1500-1600 | 1551 | 165.8 |
| 1600-1700 | 1649 | 155.0 |
| 1700-1800 | 1750 | 161.2 |
| 1800-1900 | 1851 | 150.2 |
| 1900-2000 | 1949 | 147.5 |
| 2000-2100 | 2049 | 152.5 |
| 2100-2200 | 2150 | 141.3 |
| 2200-2300 | 2250 | 190.8 |
| 2300-2400 | 2349 | 184.1 |
| 2400-2500 | 2450 | 183.9 |
| 2500-2600 | 2550 | 169.4 |
| 2600-2700 | 2649 | 387.1 |
| 2700-2800 | 2764 | 689.8 |
| 2800 | 2800 | 1075.3 |

## NWS-0417-US\_R05\_MV\_Transformer\_Interface.pdf

[Open the file](inputs/NWS-0417-US_R05_MV_Transformer_Interface.pdf) · PDF, 67 KB

```
--- page 1 of 3 ---
Norvanta Wind Systems Inc.
NWS-0417-US Rev 05
Confidential. Extraction of values permitted as stated in section 1.
Page 1
Electrical Interface Requirements
Customer-Supplied Medium-Voltage Transformer
Turbine type: NV140-2.8, 60 Hz, full-scale converter, 690 V  |  Document NWS-0417-US  |  Revision 05  | 
2026-06-12
Rev
Date
Change
03
2024-11-04
Harmonic table re-measured for converter type C7
04
2025-09-18
Short-circuit limit at turbine main breaker revised; interface terminal strip X17 added
05
2026-06-12
LV cable interface changed to 8 conductors per phase for NV140-2.8
1. Purpose and use
This document gives the requirements that a pad-mounted or substation-type transformer supplied by the
customer must meet to be connected to an NV140-2.8 wind turbine. Compliance is a condition of the turbine
warranty. The turbine has no transformer of its own for power export. Turbine auxiliaries are fed from the 690 V
busbar on the turbine side of the terminals, so all values below are net values at the terminals.
This document is confidential to the turbine customer and its contractor. Values may be extracted into a
transformer specification. The document itself, and the turbine type name, shall not be passed to transformer
suppliers.
Figure 1. Supply boundary
G
~
~
Aux. supply
Generator
Converter
Main breaker Q1
Turbine supply
Customer supply
Turbine LV terminals = reference point for this document
MV transformer
LV wye (X0 grounded) / HV delta
Collector cable
34.5 kV
2. Electrical data at the turbine LV terminals
Quantity
Value
Rated active power
2,800 kW
Power factor at rated active power
Any value from 0.90 overexcited to 0.90 underexcited, continuous
Reactive power, any active power from 0 to
2,800 kW
Up to ±1,356 kvar, continuous, including at zero wind
Rated voltage
690 V, 3-phase, 60 Hz
Maximum continuous current
2,603 A. At voltage below 1.00 pu the converter reduces reactive power to
hold this limit.
Turbine contribution to a fault on the 34.5 kV
side
1.1 pu of rated current, sustained 150 ms
Direct current component in LV phase current
Not more than 0.5% of rated current
Operating profile
Full load is reached from no load in less than 10 minutes. 3,000 to 5,000
load cycles per year are to be expected.

--- page 2 of 3 ---
Norvanta Wind Systems Inc.
NWS-0417-US Rev 05
Confidential. Extraction of values permitted as stated in section 1.
Page 2
The active power rating is maintained up to an ambient temperature of 43 °C. There is no turbine derating with
altitude below 2,000 m.
3. Voltage and frequency range
Table 3. Voltage at the LV terminals
Voltage (pu of 690 V)
Duration
0.90 to 1.10
Continuous, at full apparent power within the current limit in section 2
1.10 to 1.15
3 s
1.15 to 1.20
0.5 s
0 to 0.90
Fault ride-through, current limited to 1.1 pu
Frequency 59.0 to 60.6 Hz continuous; 57.0 to 61.8 Hz for 180 s.
Power flows from LV to HV. With overexcited operation the LV voltage is above the HV voltage in per unit. The
transformer core shall be rated for continuous operation at 1.10 pu voltage on the LV winding at rated frequency
with full load current.
4. Harmonic current emission
Maximum values measured over the full power range, in percent of rated current (2,343 A at unity power factor),
phase values at the LV terminals.
Table 4. Harmonic currents
Order
5
7
11
13
17
19
23
25
29
%
2.1
1.6
1.0
0.9
0.6
0.5
0.5
0.4
0.3
Order
31
35
37
39
41
43
47
49
%
0.3
0.2
0.2
0.1
0.7
0.7
0.2
0.2
Total harmonic current distortion 3.3%. Even and triplen orders are each below 0.1%. Orders 41 and 43 result
from the 2.5 kHz converter switching frequency.
5. Transformer requirements
Item
Requirement
5.1 Rating
Rated power shall not be below the maximum continuous apparent power at the LV terminals
under the site conditions.
5.2 Vector group
HV delta, LV wye, Dyn1. Neutral X0 brought out on its own bushing, fully rated, and solidly
grounded at the transformer.
5.3 LV fault level
The symmetrical three-phase short-circuit current delivered from the grid through the transformer
to the LV terminals shall not exceed 50 kA rms (rating of main breaker Q1 at 690 V). It shall be
checked with rated LV voltage, an infinite HV bus and the lowest impedance permitted by the
manufacturing tolerance.
5.4 Impedance
Nominal impedance not above 7.0% on the rated power of the transformer.
5.5 Electrostatic shield
A grounded metallic shield is required between the HV and LV windings.
5.6 LV insulation
Insulation class 1.2 kV, BIL 30 kV at minimum. The winding shall withstand repetitive converter
voltage with dv/dt of 500 V/µs and 1.6 kV peak line-to-ground.
5.7 LV disconnecting
device
None required in the transformer. Breaker Q1 protects the LV cables.
5.8 Short-circuit duration
Withstand for 2 s at the fault level of 5.3.
5.9 Energization
The transformer is energized from the 34.5 kV side with breaker Q1 open.

--- page 3 of 3 ---
Norvanta Wind Systems Inc.
NWS-0417-US Rev 05
Confidential. Extraction of values permitted as stated in section 1.
Page 3
6. LV cable interface
Item
Value
Phase conductors
8 per phase, single-core, 750 kcmil Al, 1 kV, class B stranding
Neutral / ground
4 conductors, 500 kcmil Al, landed at X0
Lugs at transformer
Two-hole long-barrel compression, NEMA hole spacing (1/2 in holes, 1-3/4 in centers), tin
plated. Cables and lugs are supplied by the customer.
Cable entry
From below, through conduit in the transformer foundation
Space
Phase terminals shall accept all 8 lugs without stacking more than two lugs per hole position
(back to back). Terminals shall be supported so that the bushing carries no cable weight.
7. Signals to the turbine controller
The turbine reads the transformer condition at terminal strip X17 in the tower base. X17 has four digital inputs (24
V DC, wetted from the turbine, 10 mA) and one analog input for a Pt100 three-wire sensor. Contacts shall be
closed in the healthy state and open on fault or loss of wiring.
X17 input
Signal from the transformer
Turbine reaction
1
Liquid temperature, high
Warning; power reduced in steps
2
Liquid temperature, high-high
Turbine stop, Q1 opens
3
Liquid level, low
Turbine stop, Q1 opens
4
Tank pressure, high
Turbine stop, Q1 opens
Analog
Top liquid temperature, Pt100 (-50 to 150 °C)
Logged, 10-minute mean
The transformer supplier selects the set points. They shall be shown on the transformer drawings.
8. Grounding
The transformer tank, the X0 bushing and the electrostatic shield shall each have a visible connection to the
foundation ground ring. Two ground pads on the tank are required at minimum.
9. Documents to be submitted to Norvanta
Nameplate drawing, outline drawing, factory test report with measured impedance and losses, and the connection
diagram of the signal contacts. One set for each transformer design, 60 days before first energization.
```

## RE\_26118\_GSU\_pad\_limits\_and\_delivery.eml

[Open the file](inputs/RE_26118_GSU_pad_limits_and_delivery.eml) · email, 3 KB

```
From: Matthew Stephens <m.stephens@talbothammond.com>
To: Terrence Martinez <t.martinez@talbothammond.com>
Cc: Otis Harvey <o.harvey@talbothammond.com>, Amber Abebe <a.abebe@talbothammond.com>
Date: Wed, 09 Dec 2026 15:42:10 -0500
Subject: RE: 26118 Landsman Flats - GSU pad limits and delivery for the transformer spec

Terrence,

Civil limits for the GSU, from 26118-C-DWG-0120 Rev B. These are fixed, the precaster already has the mold.

- Overall GSU envelope, radiators and hoods included: 104 in wide x 108 in deep x 92 in high, max
- GSU base (the part that bears on the box pad): 92 in wide x 60 in deep max. It has to land on at least 4 in of concrete on all four sides of the opening.
- Opening in box pad: 80 in wide x 22 in deep, under the cabinet. All HV and LV cable comes up through it. The front edge of the opening is 4 in behind the front face of the base.
- HV compartment on the left, LV on the right, facing the front. The conduits are cast in that way.
- HV conduit: six 5 in (one per phase, in and out). Biggest HV cable is 1,000 kcmil.
- LV conduit: eight 6 in power, one 2 in control.
- Total weight, filled: 27,000 lb max
- 10 ft clear in front for hot stick work. Nothing behind the unit closer than 5 ft.

I need certified outline drawings with base dimensions, weight and center of gravity no later than 8 weeks after PO. First pads are poured in September.

Matt

Matthew Stephens, PE
Civil Lead, Landsman Flats Wind
Talbot Hammond Constructors, Inc.


-----Original Message-----
From: Otis Harvey
Sent: Tuesday, December 8, 2026 9:17 AM
To: Terrence Martinez
Cc: Matthew Stephens; Amber Abebe
Subject: 26118 Landsman Flats - GSU pad limits and delivery for the transformer spec

Terrence,

Delivery the way I want it. All DAP, on the truck at the turbine or the yard, we unload.

  Lot 1: circuits A and B, first truck Monday April 17, 2028
  Lot 2: circuits C and D, first truck Monday May 15, 2028
  Lot 3: circuits E and F plus the spares, first truck Monday June 12, 2028

Each lot complete within 3 weeks of its first truck. No more than 8 units a week, Monday to Thursday, 7 am to 3 pm. Lot 3 spares go to the O&M yard, everything else direct to the pad. Serial numbers and gross weight to me 10 business days before each truck.

Units come filled. No field filling. We set with a 90 ton RT crane and a four-leg sling, so lifting lugs at four points, and I want jacking pads too. Shock recorder on every truck, and I want the g limit in writing before the first one shows up.

Units will sit on their pads without power from delivery to backfeed (August 1, 2028), some of them into October. Spares sit outside for years. Cabinets need to stay dry and mouse proof the whole time.

PO is planned for March 15, 2027.

Otis Harvey
Construction Manager
```
