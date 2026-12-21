# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LS4\_FM\_Design\_Calculations.xlsx

[Open the file](output/LS4_FM_Design_Calculations.xlsx) · Excel workbook, 890 KB

**Sheet: Summary**

| LS-4 force main – design calculations: summary and checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Every number here is a live link. Change the blue cells on Inputs, PVI, Pumps or GMP and this page follows. |   |   |   |   |   |
| Result | Value | Limit | Unit | Check | Where and why |
| Pump selected | NX4-245-30 |   |   | PASS | Three identical. Screen of all five models on OperatingPoints, part E |
| Firm capacity, two pumps, aged pipe, low well | 942.499 | 900 | gpm | PASS | At least 900 |
| Highest station flow, two pumps, new pipe, high alarm | 1073.47 | 1150 | gpm | PASS | MH-117 reservation. Needs the third pump locked out |
| Total dynamic head at 900 gpm | 132.656 |   | ft |   | 30% basis had 109 ft |
| One pump, lowest flow | 601.065 | 280 | gpm | PASS | Bottom of allowable range |
| One pump, highest flow | 641.92 | 740 | gpm | PASS | Top of allowable range |
| Lowest flow per pump, two running | 471.25 | 280 | gpm | PASS | Bottom of allowable range |
| Highest shaft power, any running condition | 25.2162 | 30 | hp | PASS | Nameplate at 1.0 service factor |
| Velocity, one pump | 2.5618 | 2 | ft/s | PASS | Cleansing velocity |
| Least NPSH margin | 15.8617 | 0 | ft | PASS |   |
| Starts per hour, one motor taking every start | 7.9929 | 10 | per hr | PASS |   |
| Least cover, all survey shots | 6.54 | 6.5 | ft | PASS | At station 0+00 |
| Crossings with required clearance | 11 | 11 | of | PASS | Crossings sheet |
| Permit and geometry checks met | 22 | 22 | of | PASS | Crossings sheet |
| Worst pressure, HDPE, operating plus surge | 143.976 | 200 | psi | PASS | At station 18+50, under the creek |
| Worst pressure, C900, operating plus surge | 139.515 | 235 | psi | PASS | At station 16+50 |
| Time in full pipe at opening, average flow | 5.981 |   | h |   | To the AV-2 crest |
| Extra depth, all bands | 2600 |   | LF |   | Quantities5ft |
| Rock trench | 35 |   | CY |   | 66+00 to 67+89 |
| Trench deeper than 12 ft | 635 |   | LF |   | Williamson ridge, and the storm sewer to MH-117 |
| GMP force main subtotal | 1021350 |   | \$ |   | 5 October 2026 |
| Final force main subtotal | 1096349 |   | \$ |   |   |
| Change | 74999 |   | \$ |   |   |
| How the sheets fit together |   |   |   |   |   |
| Inputs: every constant, with its source. PVI: grade breaks; change an elevation and cover, clearance, quantities and dollars follow. |   |   |   |   |   |
| Profile and Crossings: cover at every survey shot, clearance at every crossing, permit geometry. |   |   |   |   |   |
| Pumps, Hydraulics, OperatingPoints: curves, system head and solved operating points for all five models and three pipe sizes. |   |   |   |   |   |
| Pressure, CyclesOdor, AirValves, Restraint: the supporting checks. Alternatives, GMP: what was turned down and what moves in dollars. |   |   |   |   |   |
| Elevations are NAVD88 feet. Stations are on the 30 percent survey centerline. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue cells on yellow are inputs. Each carries its source. Items marked ASSUMED are listed in the design memo. |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| Design choice |   |   |   |   |
| Pump model selected | NX4-245-30 |   | Sel\_pump | DFE-26-1187. Pick another model from the list to see where it runs |
| Flows and limits |   |   |   |   |
| Opening average daily flow (2027) | 75 | gpm | ADF\_open | Basis of design 2 |
| Interim average daily flow (2036) | 165 | gpm | ADF\_int | Basis of design 2 |
| Build-out average daily flow (2048) | 290 | gpm | ADF\_bo | Basis of design 2 |
| Opening peak hourly flow | 270 | gpm | PHF\_open | Basis of design 2 |
| Interim peak hourly flow | 530 | gpm | PHF\_int | Basis of design 2 |
| Firm capacity required | 900 | gpm | Q\_firm | Basis of design 2 |
| Maximum discharge at MH-117 | 1150 | gpm | Q\_max | Basis of design 2: not to be exceeded at any time |
| Minimum velocity at pumping rate | 2 | ft/s | V\_min | Ten States Standards 2014, 49 |
| Station (SD-01) |   |   |   |   |
| All pumps off | 1316 | ft | WW\_off | SD-01 |
| Lead pump on | 1319 | ft | WW\_lead | SD-01 |
| Lag pump on | 1320.5 | ft | WW\_lag | SD-01 |
| High alarm | 1321.5 | ft | WW\_alarm | SD-01 |
| Wet well volume | 376 | gal/ft | WW\_gal | SD-01 |
| Allowable starts | 10 | per hr | Starts\_max | SD-01, per motor |
| Largest motor the MCC and generator carry | 30 | hp | HP\_max | SD-01 |
| Pump head multiplier (curve tolerance) | 1 |   | HeadF | 1.00 is the published curve. 1.06 tests the upper limit of HI 14.6 grade 1U. Acts on OperatingPoints |
| Smallest sphere the pump must pass | 3 | in. | Solids\_min | Ten States Standards 2014, 42 (3 in. sphere) |
| Loss coefficient, one pump leg | 5.6 | K | K\_leg | SD-01, on velocity in 6.00 in. pipe |
| Inside diameter, pump leg | 6 | in. | D\_leg | SD-01 |
| Loss coefficient, common header | 2.1 | K | K\_hdr | SD-01, on velocity in 10.20 in. pipe |
| Inside diameter, header | 10.2 | in. | D\_hdr | SD-01 |
| Pipe |   |   |   |   |
| Outside diameter, C900 and DIPS HDPE | 11.1 | in. | OD\_in | GMP file, Pipe dimensions |
| Inside diameter, 10 in. C900 DR 18 | 9.79 | in. | ID\_pvc | GMP file, average inside diameter |
| Inside diameter, 10 in. HDPE DR 11 | 8.96 | in. | ID\_pe | GMP file, average inside diameter |
| Pressure class, C900 DR 18 | 235 | psi | PC\_pvc | GMP file |
| Pressure class, HDPE DR 11 | 200 | psi | PC\_pe | GMP file |
| Dimension ratio, C900 | 18 |   | DR\_pvc | District 6.02.1 |
| Dimension ratio, HDPE | 11 |   | DR\_pe | District 6.02.2 |
| Modulus, PVC (short term) | 400000 | psi | E\_pvc | ASSUMED: AWWA C900 / M23 value |
| Modulus, HDPE (short term, dynamic) | 150000 | psi | E\_pe | ASSUMED: PPI value for PE4710 surge |
| Bulk modulus of water | 300000 | psi | K\_w | Standard value |
| Hazen-Williams C, design (aged) | 120 |   | C\_des | Ten States Standards 2014, 49: 120 for smooth pipe. Used for firm capacity |
| Hazen-Williams C, new pipe | 150 |   | C\_new | ASSUMED: new PVC and HDPE. Used for motor load, range and the 1,150 gpm limit |
| Force main fittings to the AV-2 crest (K on velocity in C900) |   |   |   |   |
| Two 45 deg bends, 0.20 each | 0.4 | K |   | ASSUMED: handbook value |
| Two 22.5 deg bends, 0.10 each | 0.2 | K |   | ASSUMED: handbook value |
| One 11.25 deg bend | 0.05 | K |   | ASSUMED: handbook value |
| Two C900 to HDPE transitions, 0.10 each | 0.2 | K |   | ASSUMED: handbook value |
| Two air valve tees, run, 0.10 each | 0.2 | K |   | ASSUMED: handbook value |
| Velocity head at the crest | 1 | K |   | ASSUMED: handbook value |
| Total | 2.05 | K | K\_fm | Sum |
| Layout |   |   |   |   |
| HDPE begins | 1670 | sta | HDD\_beg | Design: west tie-in pit |
| HDPE ends | 2400 | sta | HDD\_end | Design: east tie-in pit |
| Casing begins | 4275 | sta | CAS\_beg | UP-26-2290 condition 2 |
| Casing ends | 4415 | sta | CAS\_end | UP-26-2290 condition 2 |
| Casing outside diameter | 20 | in. | OD\_case | District 6.04.4 |
| Alignment shift, left of 30% centerline | 6 | ft | Shift | Design: 25+24 to 34+94, clear of the parallel water main |
| Shift begins (moved PI) | 2524.32 | sta | Shift\_beg | Where the incoming tangent meets the line 6.0 ft left |
| Shift ends (moved PI) | 3494 | sta | Shift\_end | Where the outgoing tangent meets the line 6.0 ft left |
| Extra pipe length from the shift | 1.3 | ft | dL | Geometry of the two moved PIs. Stationing stays on the survey centerline |
| Parallel 8 in. water main, offset right | 6.5 | ft | WM\_off | TH-03 and locate marks, 26+60 to 33+60 |

… (19 more rows in the original file)

**Sheet: PVI**

| Pipe profile: grade breaks and vertical curves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Edit station, elevation or radius. Elevation is TOP OF BARREL. A radius of 0 is a plain grade break taken up in pipe joints. Keep stations in order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Top of barrel (ft) | Radius (ft) | Note | Grade ahead (%) | Angle back (deg) | Angle ahead (deg) | Break (deg) | Curve begins | Curve ends | Sag +1 crest -1 | Arc center sta | Arc center elev | Inside invert (ft) | Joints to share break at 1 deg |
| 0 | 1329.86 | 0 | Connect to vault stub | -0.22 | -0.1261 | -0.1261 | 0 | 0 | 0 | 1 | 0 | 1329.86 | 1328.99 | 0 |
| 1100 | 1327.44 | 0 |   | -2.3857 | -0.1261 | -1.3667 | -1.2406 | 1100 | 1100 | -1 | 1100 | 1327.44 | 1326.57 | 2 |
| 1240 | 1324.1 | 0 | Under gas | -3.6 | -1.3667 | -2.0618 | -0.6951 | 1240 | 1240 | -1 | 1240 | 1324.1 | 1323.23 | 1 |
| 1540 | 1313.3 | 0 |   | -2.069 | -2.0618 | -1.1853 | 0.8765 | 1540 | 1540 | 1 | 1540 | 1313.3 | 1312.43 | 1 |
| 1685 | 1310.3 | 200 | HDPE cold bend, west tie-in pit | -14.6078 | -1.1853 | -8.3109 | -7.1256 | 1672.55 | 1697.32 | -1 | 1668.41 | 1110.6 | 1309.46 | curve |
| 1787 | 1295.4 | 1100 | Drill curve | 0.297 | -8.3109 | 0.1702 | 8.4811 | 1706.3 | 1868.56 | 1 | 1865.29 | 2395.64 | 1294.56 | curve |
| 2292 | 1296.9 | 1100 | Drill curve | 14.5161 | 0.1702 | 8.2594 | 8.0893 | 2214.22 | 2368.97 | 1 | 2210.95 | 2396.66 | 1296.06 | curve |
| 2385 | 1310.4 | 200 | HDPE cold bend, east tie-in pit | 2 | 8.2594 | 1.1458 | -7.1137 | 2372.7 | 2397.43 | -1 | 2401.43 | 1110.69 | 1309.56 | curve |
| 2500 | 1312.7 | 0 |   | 3.4 | 1.1458 | 1.9473 | 0.8015 | 2500 | 2500 | 1 | 2500 | 1312.7 | 1311.83 | 1 |
| 2600 | 1316.1 | 0 |   | 4.0333 | 1.9473 | 2.3097 | 0.3624 | 2600 | 2600 | 1 | 2600 | 1316.1 | 1315.23 | 1 |
| 3200 | 1340.3 | 0 |   | 3.1 | 2.3097 | 1.7756 | -0.5341 | 3200 | 3200 | -1 | 3200 | 1340.3 | 1339.43 | 1 |
| 3400 | 1346.5 | 0 |   | 1.45 | 1.7756 | 0.8307 | -0.9449 | 3400 | 3400 | -1 | 3400 | 1346.5 | 1345.63 | 1 |
| 3600 | 1349.4 | 0 | High point, AV-1 | -2.875 | 0.8307 | -1.6468 | -2.4775 | 3600 | 3600 | -1 | 3600 | 1349.4 | 1348.53 | 3 |
| 3840 | 1342.5 | 0 | Under water service | -1.2167 | -1.6468 | -0.6971 | 0.9497 | 3840 | 3840 | 1 | 3840 | 1342.5 | 1341.63 | 1 |
| 4260 | 1337.39 | 0 | Low point, west bore pit | 0.32 | -0.6971 | 0.1833 | 0.8804 | 4260 | 4260 | 1 | 4260 | 1337.39 | 1336.52 | 1 |
| 4435 | 1337.95 | 0 | East bore pit | 5.3151 | 0.1833 | 3.0424 | 2.8591 | 4435 | 4435 | 1 | 4435 | 1337.95 | 1337.08 | 3 |
| 4800 | 1357.35 | 0 |   | 3.5 | 3.0424 | 2.0045 | -1.0379 | 4800 | 4800 | -1 | 4800 | 1357.35 | 1356.48 | 2 |
| 4900 | 1360.85 | 0 |   | 0.1938 | 2.0045 | 0.111 | -1.8935 | 4900 | 4900 | -1 | 4900 | 1360.85 | 1359.98 | 2 |
| 5700 | 1362.4 | 0 | Swale | 1.6667 | 0.111 | 0.9548 | 0.8438 | 5700 | 5700 | 1 | 5700 | 1362.4 | 1361.53 | 1 |
| 5850 | 1364.9 | 0 |   | 3.2667 | 0.9548 | 1.871 | 0.9162 | 5850 | 5850 | 1 | 5850 | 1364.9 | 1364.03 | 1 |
| 6000 | 1369.8 | 0 |   | 3.94 | 1.871 | 2.2563 | 0.3853 | 6000 | 6000 | 1 | 6000 | 1369.8 | 1368.93 | 1 |
| 6500 | 1389.5 | 0 |   | 1.2 | 2.2563 | 0.6875 | -1.5688 | 6500 | 6500 | -1 | 6500 | 1389.5 | 1388.63 | 2 |
| 6650 | 1391.3 | 0 | Under water main | 0.6667 | 0.6875 | 0.382 | -0.3056 | 6650 | 6650 | -1 | 6650 | 1391.3 | 1390.43 | 1 |
| 6740 | 1391.9 | 0 | Under road ditch | 5.6667 | 0.382 | 3.2433 | 2.8613 | 6740 | 6740 | 1 | 6740 | 1391.9 | 1391.03 | 3 |
| 6800 | 1395.3 | 0 |   | 1.05 | 3.2433 | 0.6016 | -2.6417 | 6800 | 6800 | -1 | 6800 | 1395.3 | 1394.43 | 3 |
| 7000 | 1397.4 | 0 | High point, AV-2 | -1 | 0.6016 | -0.5729 | -1.1745 | 7000 | 7000 | -1 | 7000 | 1397.4 | 1396.53 | 2 |
| 7300 | 1394.4 | 0 |   | -1.57 | -0.5729 | -0.8995 | -0.3265 | 7300 | 7300 | -1 | 7300 | 1394.4 | 1393.53 | 1 |
| 8300 | 1378.7 | 0 |   | -3.4231 | -0.8995 | -1.9605 | -1.061 | 8300 | 8300 | -1 | 8300 | 1378.7 | 1377.83 | 2 |
| 8430 | 1374.25 | 0 | Under water main | -1.1842 | -1.9605 | -0.6785 | 1.282 | 8430 | 8430 | 1 | 8430 | 1374.25 | 1373.38 | 2 |
| 9000 | 1367.5 | 0 |   | -2.3714 | -0.6785 | -1.3585 | -0.68 | 9000 | 9000 | -1 | 9000 | 1367.5 | 1366.63 | 1 |
| 9350 | 1359.2 | 0 | Under storm sewer | -1.1517 | -1.3585 | -0.6599 | 0.6986 | 9350 | 9350 | 1 | 9350 | 1359.2 | 1358.33 | 1 |
| 9640 | 1355.86 | 0 | MH-117 | -1.1517 | -0.6599 | -0.6599 | 0 | 9640 | 9640 | 1 | 9640 | 1355.86 | 1354.99 | 0 |
| On a vertical curve the PVI elevation is the tangent intersection, not the pipe. The pipe itself is on the Profile sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breaks smaller than the smallest standard bend (11.25 deg) are laid by deflecting joints, not more than 1 deg each, centered on the break. Largest is at the casing and road-ditch sags. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grades are never level. The flattest run is the Williamson ridge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Profile**

| Profile at every survey shot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ground is the 30% centerline survey. Where the pipe is shifted 6 ft left, ground is taken as the same as on centerline. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Station | Ground (ft) | Survey description | PVI row | Top of barrel (ft) | Centerline (ft) | Inside invert (ft) | Bottom of barrel (ft) | Cover (ft) | Required (ft) | Margin (ft) | Cover check | Depth to invert (ft) | Grade (%) | Offset left (ft) |
| 3001 | 0 | 1336.4 | FM CONN AT VALVE VAULT WALL | 1 | 1329.86 | 1329.4 | 1328.99 | 1328.93 | 6.54 | 6.5 | 0.04 | PASS | 7.4104 | -0.22 | 0 |
| 3003 | 50 | 1336.48 | GND PASTURE | 1 | 1329.75 | 1329.29 | 1328.88 | 1328.83 | 6.73 | 6.5 | 0.23 | PASS | 7.6004 | -0.22 | 0 |
| 3004 | 100 | 1336.68 | GND PASTURE | 1 | 1329.64 | 1329.18 | 1328.77 | 1328.71 | 7.04 | 6.5 | 0.54 | PASS | 7.9104 | -0.22 | 0 |
| 3005 | 150 | 1336.75 | GND PASTURE | 1 | 1329.53 | 1329.07 | 1328.66 | 1328.61 | 7.22 | 6.5 | 0.72 | PASS | 8.0904 | -0.22 | 0 |
| 3006 | 200 | 1336.8 | GND PASTURE | 1 | 1329.42 | 1328.96 | 1328.55 | 1328.49 | 7.38 | 6.5 | 0.88 | PASS | 8.2504 | -0.22 | 0 |
| 3007 | 250 | 1337.01 | GND PASTURE | 1 | 1329.31 | 1328.85 | 1328.44 | 1328.38 | 7.7 | 6.5 | 1.2 | PASS | 8.5704 | -0.22 | 0 |
| 3008 | 300 | 1337.16 | GND PASTURE | 1 | 1329.2 | 1328.74 | 1328.33 | 1328.28 | 7.96 | 6.5 | 1.46 | PASS | 8.8304 | -0.22 | 0 |
| 3009 | 350 | 1337.14 | GND PASTURE | 1 | 1329.09 | 1328.63 | 1328.22 | 1328.16 | 8.05 | 6.5 | 1.55 | PASS | 8.9204 | -0.22 | 0 |
| 3010 | 400 | 1337.27 | GND PASTURE | 1 | 1328.98 | 1328.52 | 1328.11 | 1328.06 | 8.29 | 6.5 | 1.79 | PASS | 9.1604 | -0.22 | 0 |
| 3011 | 450 | 1337.4 | GND PASTURE | 1 | 1328.87 | 1328.41 | 1328 | 1327.94 | 8.53 | 6.5 | 2.03 | PASS | 9.4004 | -0.22 | 0 |
| 3012 | 500 | 1337.6 | GND PASTURE | 1 | 1328.76 | 1328.3 | 1327.89 | 1327.84 | 8.84 | 6.5 | 2.34 | PASS | 9.7104 | -0.22 | 0 |
| 3013 | 550 | 1337.68 | GND PASTURE | 1 | 1328.65 | 1328.19 | 1327.78 | 1327.72 | 9.03 | 6.5 | 2.53 | PASS | 9.9004 | -0.22 | 0 |
| 3014 | 600 | 1337.94 | GND PASTURE | 1 | 1328.54 | 1328.08 | 1327.67 | 1327.62 | 9.4 | 6.5 | 2.9 | PASS | 10.2704 | -0.22 | 0 |
| 3015 | 650 | 1338 | GND PASTURE | 1 | 1328.43 | 1327.97 | 1327.56 | 1327.51 | 9.57 | 6.5 | 3.07 | PASS | 10.4404 | -0.22 | 0 |
| 3016 | 700 | 1337.86 | GND PASTURE | 1 | 1328.32 | 1327.86 | 1327.45 | 1327.39 | 9.54 | 6.5 | 3.04 | PASS | 10.4104 | -0.22 | 0 |
| 3017 | 750 | 1338.19 | GND PASTURE | 1 | 1328.21 | 1327.75 | 1327.34 | 1327.29 | 9.98 | 6.5 | 3.48 | PASS | 10.8504 | -0.22 | 0 |
| 3018 | 800 | 1338.2 | TOP OF BENCH | 1 | 1328.1 | 1327.64 | 1327.23 | 1327.17 | 10.1 | 6.5 | 3.6 | PASS | 10.9704 | -0.22 | 0 |
| 3019 | 850 | 1338.01 | GND PASTURE | 1 | 1327.99 | 1327.53 | 1327.12 | 1327.07 | 10.02 | 6.5 | 3.52 | PASS | 10.8904 | -0.22 | 0 |
| 3020 | 900 | 1337.75 | GND PASTURE | 1 | 1327.88 | 1327.42 | 1327.01 | 1326.95 | 9.87 | 6.5 | 3.37 | PASS | 10.7404 | -0.22 | 0 |
| 3021 | 950 | 1337.6 | GND PASTURE | 1 | 1327.77 | 1327.31 | 1326.9 | 1326.85 | 9.83 | 6.5 | 3.33 | PASS | 10.7004 | -0.22 | 0 |
| 3022 | 1000 | 1336.81 | GND PASTURE | 1 | 1327.66 | 1327.2 | 1326.79 | 1326.73 | 9.15 | 6.5 | 2.65 | PASS | 10.0204 | -0.22 | 0 |
| 3023 | 1050 | 1335.78 | GND PASTURE | 1 | 1327.55 | 1327.09 | 1326.68 | 1326.62 | 8.23 | 6.5 | 1.73 | PASS | 9.1004 | -0.22 | 0 |
| 3024 | 1100 | 1334.8 | GND PASTURE | 2 | 1327.44 | 1326.98 | 1326.57 | 1326.52 | 7.36 | 6.5 | 0.86 | PASS | 8.2304 | -2.3857 | 0 |
| 3025 | 1150 | 1333.65 | GND PASTURE | 2 | 1326.25 | 1325.78 | 1325.38 | 1325.32 | 7.4029 | 6.5 | 0.9029 | PASS | 8.2733 | -2.3857 | 0 |
| 3026 | 1200 | 1332.11 | GND PASTURE | 2 | 1325.05 | 1324.59 | 1324.18 | 1324.13 | 7.0557 | 6.5 | 0.5557 | PASS | 7.9261 | -2.3857 | 0 |
| 3027 | 1240 | 1331.2 | GND PASTURE | 3 | 1324.1 | 1323.64 | 1323.23 | 1323.17 | 7.1 | 6.5 | 0.6 | PASS | 7.9704 | -3.6 | 0 |
| 3028 | 1250 | 1330.75 | GND PASTURE | 3 | 1323.74 | 1323.28 | 1322.87 | 1322.82 | 7.01 | 6.5 | 0.51 | PASS | 7.8804 | -3.6 | 0 |
| 3029 | 1300 | 1329.01 | GND PASTURE | 3 | 1321.94 | 1321.48 | 1321.07 | 1321.02 | 7.07 | 6.5 | 0.57 | PASS | 7.9404 | -3.6 | 0 |
| 3030 | 1350 | 1327.4 | GND PASTURE | 3 | 1320.14 | 1319.68 | 1319.27 | 1319.21 | 7.26 | 6.5 | 0.76 | PASS | 8.1304 | -3.6 | 0 |
| 3031 | 1400 | 1325.5 | GND PASTURE | 3 | 1318.34 | 1317.88 | 1317.47 | 1317.41 | 7.16 | 6.5 | 0.66 | PASS | 8.0304 | -3.6 | 0 |
| 3032 | 1450 | 1323.75 | GND PASTURE | 3 | 1316.54 | 1316.08 | 1315.67 | 1315.62 | 7.21 | 6.5 | 0.71 | PASS | 8.0804 | -3.6 | 0 |
| 3033 | 1500 | 1321.77 | GND GRASS FLOODPLAIN | 3 | 1314.74 | 1314.28 | 1313.87 | 1313.82 | 7.03 | 6.5 | 0.53 | PASS | 7.9004 | -3.6 | 0 |
| 3034 | 1550 | 1320 | GND GRASS FLOODPLAIN | 4 | 1313.09 | 1312.63 | 1312.22 | 1312.17 | 6.9069 | 6.5 | 0.4069 | PASS | 7.7773 | -2.069 | 0 |
| 3035 | 1600 | 1318.9 | GND GRASS FLOODPLAIN | 4 | 1312.06 | 1311.6 | 1311.19 | 1311.13 | 6.8414 | 6.5 | 0.3414 | PASS | 7.7118 | -2.069 | 0 |
| 3036 | 1650 | 1317.6 | EDGE FLOODPLAIN | 4 | 1311.02 | 1310.56 | 1310.15 | 1310.1 | 6.5759 | 6.5 | 0.0759 | PASS | 7.4463 | -2.069 | 0 |
| 3037 | 1700 | 1317.42 | GND GRASS FLOODPLAIN | 5 | 1308.11 | 1307.65 | 1307.27 | 1307.18 | 9.3112 | 6.5 | 2.8112 | PASS | 10.147 | -14.6078 | 0 |
| 3038 | 1750 | 1317.01 | GND GRASS FLOODPLAIN | 5 | 1301.7 | 1301.23 | 1300.86 | 1300.77 | 15.3138 | 6.5 | 8.8138 | PASS | 16.1496 | -14.6078 | 0 |
| 3039 | 1800 | 1316.89 | GND GRASS FLOODPLAIN | 6 | 1297.58 | 1297.11 | 1296.74 | 1296.65 | 19.313 | 6.5 | 12.813 | PASS | 20.1489 | 0.297 | 0 |
| 3041 | 1850 | 1316.57 | GND GRASS FLOODPLAIN | 6 | 1295.74 | 1295.28 | 1294.91 | 1294.82 | 20.8263 | 6.5 | 14.3263 | PASS | 21.6621 | 0.297 | 0 |
| 3042 | 1900 | 1316.4 | GND GRASS FLOODPLAIN | 6 | 1295.74 | 1295.27 | 1294.9 | 1294.81 | 20.6644 | 6.5 | 14.1644 | PASS | 21.5002 | 0.297 | 0 |
| 3043 | 1950 | 1316.04 | GND GRASS FLOODPLAIN | 6 | 1295.88 | 1295.42 | 1295.05 | 1294.96 | 20.1558 | 6.5 | 13.6558 | PASS | 20.9917 | 0.297 | 0 |
| 3044 | 2000 | 1315.49 | GND GRASS FLOODPLAIN | 6 | 1296.03 | 1295.57 | 1295.2 | 1295.11 | 19.4573 | 6.5 | 12.9573 | PASS | 20.2932 | 0.297 | 0 |
| 3045 | 2040 | 1315.2 | GND GRASS FLOODPLAIN | 6 | 1296.15 | 1295.69 | 1295.32 | 1295.23 | 19.0485 | 6.5 | 12.5485 | PASS | 19.8843 | 0.297 | 0 |
| 3046 | 2050 | 1314.52 | GND GRASS FLOODPLAIN | 6 | 1296.18 | 1295.72 | 1295.35 | 1295.26 | 18.3388 | 6.5 | 11.8388 | PASS | 19.1746 | 0.297 | 0 |
| 3047 | 2060 | 1314 | TOP BANK W | 6 | 1296.21 | 1295.75 | 1295.38 | 1295.29 | 17.7891 | 6.5 | 11.2891 | PASS | 18.6249 | 0.297 | 0 |
| 3048 | 2072 | 1308.6 | TOE BANK W | 6 | 1296.25 | 1295.78 | 1295.41 | 1295.32 | 12.3535 | 6.5 | 5.8535 | PASS | 13.1893 | 0.297 | 0 |
| 3049 | 2080 | 1307.4 | THALWEG WILLOW FORK CR | 6 | 1296.27 | 1295.81 | 1295.43 | 1295.35 | 11.1297 | 6.5 | 4.6297 | PASS | 11.9655 | 0.297 | 0 |
| 3050 | 2092 | 1308.4 | TOE BANK E | 6 | 1296.31 | 1295.84 | 1295.47 | 1295.38 | 12.0941 | 6.5 | 5.5941 | PASS | 12.9299 | 0.297 | 0 |
| 3051 | 2100 | 1311.66 | GND GRASS FLOODPLAIN | 6 | 1296.33 | 1295.87 | 1295.49 | 1295.4 | 15.3303 | 6.5 | 8.8303 | PASS | 16.1661 | 0.297 | 0 |
| 3052 | 2106 | 1314.2 | TOP BANK E | 6 | 1296.35 | 1295.88 | 1295.51 | 1295.42 | 17.8525 | 6.5 | 11.3525 | PASS | 18.6883 | 0.297 | 0 |
| 3053 | 2150 | 1314.92 | GND GRASS FLOODPLAIN | 6 | 1296.48 | 1296.02 | 1295.64 | 1295.55 | 18.4418 | 6.5 | 11.9418 | PASS | 19.2776 | 0.297 | 0 |
| 3054 | 2200 | 1316 | GND GRASS FLOODPLAIN | 6 | 1296.63 | 1296.16 | 1295.79 | 1295.7 | 19.3733 | 6.5 | 12.8733 | PASS | 20.2091 | 0.297 | 0 |
| 3055 | 2250 | 1316.27 | GND GRASS FLOODPLAIN | 6 | 1297.36 | 1296.89 | 1296.52 | 1296.43 | 18.9126 | 6.5 | 12.4126 | PASS | 19.7484 | 0.297 | 0 |
| 3056 | 2300 | 1316.83 | GND GRASS FLOODPLAIN | 7 | 1300.27 | 1299.81 | 1299.44 | 1299.35 | 16.5557 | 6.5 | 10.0557 | PASS | 17.3915 | 14.5161 | 0 |
| 3057 | 2350 | 1316.96 | GND GRASS FLOODPLAIN | 7 | 1305.49 | 1305.03 | 1304.65 | 1304.56 | 11.4722 | 6.5 | 4.9722 | PASS | 12.3081 | 14.5161 | 0 |
| 3058 | 2400 | 1317.4 | GND GRASS FLOODPLAIN | 8 | 1310.7 | 1310.24 | 1309.86 | 1309.78 | 6.7 | 6.5 | 0.2 | PASS | 7.5358 | 2 | 0 |
| 3059 | 2450 | 1318.3 | GND PASTURE | 8 | 1311.7 | 1311.24 | 1310.83 | 1310.78 | 6.6 | 6.5 | 0.1 | PASS | 7.4704 | 2 | 0 |

… (161 more rows and more columns in the original file)

**Sheet: ProfileChart**

- Profile chart
- From the Profile sheet.

(1 chart on this sheet)

**Sheet: Crossings**

| Clearance at every crossing, and permit geometry |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Clearance is outside of pipe to outside of utility. Force main passes below every utility. |   |   |   |   |   |   |   |   |   |   |   |   |
| Test hole | Station | Utility | Owner | Outside dia. (in.) | Top of utility (ft) | Bottom of utility (ft) | Top of force main (ft) | Clearance (ft) | Required (ft) | Margin (ft) | Check | Rule |
| TH-01 | 620 | 8 in. PVC water main | Tri-Creek Rural Water | 9.05 | 1331.15 | 1330.4 | 1328.5 | 1.8998 | 1.5 | 0.3998 | PASS | DANR 18 in. |
| TH-02 | 1240 | 8 in. steel gas, high pressure | East River Pipeline | 8.63 | 1327.05 | 1326.33 | 1324.1 | 2.2308 | 2 | 0.2308 | PASS | East River 24 in., sewer below |
| TH-04 | 2910 | 2 in. fiber duct | Prairie Loop Telecom | 2.4 | 1331.64 | 1331.44 | 1328.6 | 2.8367 | 1 | 1.8367 | PASS | Prairie Loop 12 in. |
| TH-05 | 3840 | 2 in. PE water service | Tri-Creek Rural Water | 2.375 | 1344.62 | 1344.42 | 1342.5 | 1.9221 | 1.5 | 0.4221 | PASS | DANR 18 in. |
| TH-06 | 4295 | Buried telephone | Prairie Loop Telecom | 1.2 | 1344.17 | 1344.07 | 1337.5 | 6.1972 | 1 | 5.1972 | PASS | Prairie Loop 12 in.; measured to top of casing |
| TH-07 | 5520 | 8 in. clay drain tile | M. Williamson | 9.5 | 1365.72 | 1364.93 | 1362.05 | 2.8771 | 1 | 1.8771 | PASS | Williamson 1 ft |
| TH-08 | 6650 | 8 in. PVC water main | Tri-Creek Rural Water | 9.05 | 1393.8 | 1393.05 | 1391.3 | 1.7458 | 1.5 | 0.2458 | PASS | DANR 18 in. |
| TH-09 | 6760 | Underground primary 7.2 kV | Split Prairie Electric | 4.5 | 1397.76 | 1397.38 | 1393.03 | 4.3517 | 1 | 3.3517 | PASS | Split Prairie 12 in. below |
| TH-10 | 8430 | 12 in. PVC water main | Tri-Creek Rural Water | 13.2 | 1377.1 | 1376 | 1374.25 | 1.75 | 1.5 | 0.25 | PASS | DANR 18 in. |
| TH-11 | 9350 | 36 in. RCP storm sewer | Willow Fork Township | 44 | 1364.92 | 1361.25 | 1359.2 | 2.0533 | 1 | 1.0533 | PASS | Township 12 in.; 24 in. avoids flowable fill |
| TH-03 | 2815 | 8 in. PVC water main, parallel | Tri-Creek Rural Water | 9.05 | 1325.1 | 1324.35 | 1324.77 | 11.6604 | 10 | 1.6604 | PASS | DANR 10 ft side to side, edge to edge; 26+60 to 33+60 |
| Permit and standard geometry |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Station | Check | Source |   | Reference elev (ft) |   | Top of force main (ft) | Provided | Required | Margin | Check | Note |
| Creek | 2060 | Top of pipe below thalweg: west top of bank | FP-2026-073 cond. 2 |   | 1307.4 |   | 1296.21 | 11.1891 | 10 | 1.1891 | PASS |   |
| Creek | 2080 | Top of pipe below thalweg: thalweg | FP-2026-073 cond. 2 |   | 1307.4 |   | 1296.27 | 11.1297 | 10 | 1.1297 | PASS |   |
| Creek | 2106 | Top of pipe below thalweg: east top of bank | FP-2026-073 cond. 2 |   | 1307.4 |   | 1296.35 | 11.0525 | 10 | 1.0525 | PASS |   |
| Bore | 1860 | Bottom of bore above quartzite | Geotechnical report 4 |   | 1286.2 |   | 1295.65 | 8.2939 | 5 | 3.2939 | PASS |   |
| Bore | 2000 | Bottom of bore above quartzite | Geotechnical report 4 |   | 1286.72 |   | 1296.03 | 8.1606 | 5 | 3.1606 | PASS |   |
| Bore | 2080 | Bottom of bore above quartzite | Geotechnical report 4 |   | 1287.01 |   | 1296.27 | 8.1035 | 5 | 3.1035 | PASS |   |
| Bore | 2200 | Bottom of bore above quartzite | Geotechnical report 4 |   | 1287.45 |   | 1296.63 | 8.0179 | 5 | 3.0179 | PASS |   |
| Bore | 2240 | Bottom of bore above quartzite | Geotechnical report 4 |   | 1287.6 |   | 1297.05 | 8.2915 | 5 | 3.2915 | PASS |   |
| SD 11 | 4285 | West ditch: top of casing below flowline | UP-26-2290 cond. 3 |   | 1344.2 |   | 1337.47 | 6.3592 | 5 | 1.3592 | PASS | Casing centered on carrier |
| SD 11 | 4285 | West ditch: cover to carrier pipe | District 6.03.1 |   | 1344.2 |   | 1337.47 | 6.73 | 6.5 | 0.23 | PASS | Governs over the highway condition |
| SD 11 | 4405 | East ditch: top of casing below flowline | UP-26-2290 cond. 3 |   | 1344.6 |   | 1337.85 | 6.3752 | 5 | 1.3752 | PASS | Casing centered on carrier |
| SD 11 | 4405 | East ditch: cover to carrier pipe | District 6.03.1 |   | 1344.6 |   | 1337.85 | 6.746 | 6.5 | 0.246 | PASS | Governs over the highway condition |
| SD 11 | 4380 | Top of casing below edge of pavement | UP-26-2290 cond. 3 |   | 1350.7 |   | 1337.77 | 12.5552 | 8 | 4.5552 | PASS | East shoulder shot used: lower than the pavement edge |
| Bore | 1787 | Entry angle (deg), least | Geotechnical report 4 |   |   |   |   | 8.3109 | 8 | 0.3109 | PASS |   |
| Bore | 1787 | Entry angle (deg), most | Geotechnical report 4 |   |   |   |   | 8.3109 | 14 | 5.6891 | PASS |   |
| Bore | 2292 | Exit angle (deg), least | Geotechnical report 4 |   |   |   |   | 8.2594 | 6 | 2.2594 | PASS |   |
| Bore | 2292 | Exit angle (deg), most | Geotechnical report 4 |   |   |   |   | 8.2594 | 12 | 3.7406 | PASS |   |
| Bore | 1787 | Drill curve radius (ft) | Geotechnical report 4 |   |   |   |   | 1100 | 1000 | 100 | PASS |   |
| Wetland | 1710 | West tie-in pit, ft outside limit 17+10 (pit ends 17+00) | FP-2026-073 cond. 1 |   |   |   |   | 10 | 0 | 10 | PASS |   |
| Wetland | 2360 | East tie-in pit, ft outside limit 23+60 (pit begins 23+70) | FP-2026-073 cond. 1 |   |   |   |   | 10 | 0 | 10 | PASS |   |
| Easement | 2815 | Pipe centerline inside edge of easement at the shift (ft) | District 6.04.1 |   |   |   |   | 9 | 8 | 1 | PASS |   |
| Discharge | 9640 | Inside invert above MH-117 flow line (ft) | Ten States 2014, 49 (1 ft at most) |   | 1354.2 |   | 1355.86 | 0.7896 | 1 | 0.2104 | PASS | Enters at 0.8 ft; bench to suit |

**Sheet: Borings**

| Rock surface and water level, from CG-26-331 |   |   |   |   |   |
|---|---|---|---|---|---|
| Straight line between borings. Where the report did not meet rock the surface is not drawn and no rock is counted. |   |   |   |   |   |
| Boring | Station | Quartzite (ft) | Water level used (ft) | – | Remark |
| B-1 | 300 |   | 1320.2 |   | Measured |
| B-2 | 1400 |   | 1313 |   | Measured |
| B-3 | 1860 | 1286.2 | 1311 |   | Measured |
| B-4 | 2240 | 1287.6 | 1311.2 |   | Measured |
| B-5 | 3000 |   | 1318.4 |   | Boring dry: bottom of hole used as upper bound |
| B-6 | 3300 | 1335.6 | 1334 |   | Boring dry: bottom of hole used as upper bound |
| B-7 | 3600 | 1345 | 1343.4 |   | Boring dry: bottom of hole used as upper bound |
| B-8 | 3900 | 1333.5 | 1335.3 |   | Measured |
| B-9 | 4250 |   | 1336.1 |   | Measured |
| B-10 | 5150 |   | 1355.3 |   | Measured |
| B-11 | 5600 |   | 1358.6 |   | Measured |
| B-12 | 6300 | 1373.8 | 1372.2 |   | Boring dry: bottom of hole used as upper bound |
| B-13 | 6650 | 1392 | 1386.6 |   | Boring dry: bottom of hole used as upper bound |
| B-14 | 7000 | 1395.2 | 1393.6 |   | Boring dry: bottom of hole used as upper bound |
| B-15 | 7350 | 1388.6 | 1387 |   | Boring dry: bottom of hole used as upper bound |
| B-16 | 8390 |   | 1368.2 |   | Boring dry: bottom of hole used as upper bound |
| B-17 | 9500 |   | 1355.8 |   | Measured |
| Rock surface runs (borings that met quartzite, in order) |   |   |   |   |   |
| Boring | Station | Quartzite (ft) |   |   |   |
| B-3 | 1860 | 1286.2 |   |   |   |
| B-4 | 2240 | 1287.6 |   |   |   |
| B-6 | 3300 | 1335.6 |   |   |   |
| B-7 | 3600 | 1345 |   |   |   |
| B-8 | 3900 | 1333.5 |   |   |   |
| B-12 | 6300 | 1373.8 |   |   |   |
| B-13 | 6650 | 1392 |   |   |   |
| B-14 | 7000 | 1395.2 |   |   |   |
| B-15 | 7350 | 1388.6 |   |   |   |
| Rock is drawn and counted from 18+60 to 22+40, 33+00 to 39+00 and 63+00 to 73+50 only. Between those runs the borings did not reach it. |   |   |   |   |   |

**Sheet: Quantities5ft**

| Open-cut quantities at 5 ft steps |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is the midpoint of a 5 ft length. HDPE and casing lengths are left out. Depth bands are the GMP bands, measured to the inside invert. |   |   |   |   |   |   |   |   |   |   |   |   |
| Extra depth 9-11 (LF) | 1850 | 11-13 (LF) | 620 | 13-15 (LF) | 130 | 15-21 (LF) | 0 |   |   |   |   |   |
| Rock (CY) | 35.0713 | Wet trench (LF) | 615 | Trench over 12 ft (LF) | 635 | Deepest trench (ft) | 13.9911 |   |   |   |   |   |
| Station | Ground (ft) | PVI row | Top of barrel (ft) | Open cut? (1/0) | Depth to invert (ft) | Trench depth to bedding (ft) | Quartzite (ft) | Rock depth (ft) | Rock (CY) | Water level (ft) | Wet trench? (1/0) | Deeper than 12 ft? (1/0) |
| 2.5 | 1336.4 | 1 | 1329.85 | 1 | 7.4199 | 7.9745 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 7.5 | 1336.41 | 1 | 1329.84 | 1 | 7.4389 | 7.9935 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 12.5 | 1336.42 | 1 | 1329.83 | 1 | 7.4579 | 8.0125 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 17.5 | 1336.43 | 1 | 1329.82 | 1 | 7.4769 | 8.0315 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 22.5 | 1336.44 | 1 | 1329.81 | 1 | 7.4959 | 8.0505 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 27.5 | 1336.44 | 1 | 1329.8 | 1 | 7.5149 | 8.0695 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 32.5 | 1336.45 | 1 | 1329.79 | 1 | 7.5339 | 8.0885 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 37.5 | 1336.46 | 1 | 1329.78 | 1 | 7.5529 | 8.1075 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 42.5 | 1336.47 | 1 | 1329.77 | 1 | 7.5719 | 8.1265 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 47.5 | 1336.48 | 1 | 1329.76 | 1 | 7.5909 | 8.1455 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 52.5 | 1336.49 | 1 | 1329.74 | 1 | 7.6159 | 8.1705 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 57.5 | 1336.51 | 1 | 1329.73 | 1 | 7.6469 | 8.2015 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 62.5 | 1336.53 | 1 | 1329.72 | 1 | 7.6779 | 8.2325 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 67.5 | 1336.55 | 1 | 1329.71 | 1 | 7.7089 | 8.2635 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 72.5 | 1336.57 | 1 | 1329.7 | 1 | 7.7399 | 8.2945 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 77.5 | 1336.59 | 1 | 1329.69 | 1 | 7.7709 | 8.3255 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 82.5 | 1336.61 | 1 | 1329.68 | 1 | 7.8019 | 8.3565 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 87.5 | 1336.63 | 1 | 1329.67 | 1 | 7.8329 | 8.3875 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 92.5 | 1336.65 | 1 | 1329.66 | 1 | 7.8639 | 8.4185 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 97.5 | 1336.67 | 1 | 1329.65 | 1 | 7.8949 | 8.4495 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 102.5 | 1336.68 | 1 | 1329.63 | 1 | 7.9194 | 8.474 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 107.5 | 1336.69 | 1 | 1329.62 | 1 | 7.9374 | 8.492 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 112.5 | 1336.7 | 1 | 1329.61 | 1 | 7.9554 | 8.51 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 117.5 | 1336.7 | 1 | 1329.6 | 1 | 7.9734 | 8.528 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 122.5 | 1336.71 | 1 | 1329.59 | 1 | 7.9914 | 8.546 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 127.5 | 1336.72 | 1 | 1329.58 | 1 | 8.0094 | 8.564 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 132.5 | 1336.73 | 1 | 1329.57 | 1 | 8.0274 | 8.582 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 137.5 | 1336.73 | 1 | 1329.56 | 1 | 8.0454 | 8.6 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 142.5 | 1336.74 | 1 | 1329.55 | 1 | 8.0634 | 8.618 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 147.5 | 1336.75 | 1 | 1329.54 | 1 | 8.0814 | 8.636 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 152.5 | 1336.75 | 1 | 1329.52 | 1 | 8.0984 | 8.653 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 157.5 | 1336.76 | 1 | 1329.51 | 1 | 8.1144 | 8.669 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 162.5 | 1336.76 | 1 | 1329.5 | 1 | 8.1304 | 8.685 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 167.5 | 1336.77 | 1 | 1329.49 | 1 | 8.1464 | 8.701 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 172.5 | 1336.77 | 1 | 1329.48 | 1 | 8.1624 | 8.717 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 177.5 | 1336.78 | 1 | 1329.47 | 1 | 8.1784 | 8.733 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 182.5 | 1336.78 | 1 | 1329.46 | 1 | 8.1944 | 8.749 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 187.5 | 1336.79 | 1 | 1329.45 | 1 | 8.2104 | 8.765 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 192.5 | 1336.79 | 1 | 1329.44 | 1 | 8.2264 | 8.781 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 197.5 | 1336.8 | 1 | 1329.43 | 1 | 8.2424 | 8.797 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 202.5 | 1336.81 | 1 | 1329.41 | 1 | 8.2664 | 8.821 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 207.5 | 1336.83 | 1 | 1329.4 | 1 | 8.2984 | 8.853 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 212.5 | 1336.85 | 1 | 1329.39 | 1 | 8.3304 | 8.885 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 217.5 | 1336.87 | 1 | 1329.38 | 1 | 8.3624 | 8.917 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 222.5 | 1336.89 | 1 | 1329.37 | 1 | 8.3944 | 8.949 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 227.5 | 1336.92 | 1 | 1329.36 | 1 | 8.4264 | 8.981 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 232.5 | 1336.94 | 1 | 1329.35 | 1 | 8.4584 | 9.013 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 237.5 | 1336.96 | 1 | 1329.34 | 1 | 8.4904 | 9.045 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 242.5 | 1336.98 | 1 | 1329.33 | 1 | 8.5224 | 9.077 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 247.5 | 1337 | 1 | 1329.32 | 1 | 8.5544 | 9.109 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 252.5 | 1337.02 | 1 | 1329.3 | 1 | 8.5834 | 9.138 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 257.5 | 1337.03 | 1 | 1329.29 | 1 | 8.6094 | 9.164 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 262.5 | 1337.05 | 1 | 1329.28 | 1 | 8.6354 | 9.19 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 267.5 | 1337.06 | 1 | 1329.27 | 1 | 8.6614 | 9.216 |   | 0 | 0 | 1320.2 | 0 | 0 |
| 272.5 | 1337.08 | 1 | 1329.26 | 1 | 8.6874 | 9.242 |   | 0 | 0 | 1320.2 | 0 | 0 |

… (1,873 more rows in the original file)

**Sheet: Pumps**

| Pump data, DFE-26-1187 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Head is fitted as H = H0 - k Q², efficiency as a parabola through the published points. Residuals are shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Motor (hp) | BEP (gpm) | Range low (gpm) | Range high (gpm) | Solids (in.) | Price each (\$) | Lead (weeks) | H0 (ft) | k | Eff a | Eff b | Eff c | Worst head residual (ft) | Worst eff. residual (pts) | POR low, 70% BEP |
| NX4-200-25 | 25 | 480 | 230 | 655 | 3 | 21400 | 10 | 125.505 | 0.0001 | -0.0003 | 0.2875 | 0.0125 | 0.0481 | 0.0375 | 336 |
| NX4-225-25 | 25 | 470 | 220 | 650 | 3 | 23900 | 12 | 165.5 | 0.0001 | -0.0003 | 0.2432 | 14.3464 | 0 | 0.0488 | 329 |
| NX4-240-30H | 30 | 550 | 290 | 745 | 2.5 | 25200 | 10 | 177.996 | 0.0002 | -0.0002 | 0.2618 | -0.0143 | 0.0406 | 0.0214 | 385 |
| NX4-245-30 | 30 | 545 | 280 | 740 | 3 | 28600 | 14 | 182.993 | 0.0002 | -0.0002 | 0.2438 | 0.0714 | 0.0509 | 0.0357 | 381.5 |
| NX6-260-40 | 40 | 620 | 340 | 850 | 3 | 33900 | 16 | 195.979 | 0.0002 | -0.0002 | 0.2193 | 0.0214 | 0.0305 | 0.0467 | 434 |
| NX4-200-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow (gpm) | Flow² | Head (ft) | Efficiency (%) | NPSHr (ft) | Fitted head | Fitted eff. | Shaft hp |   |   |   |   |   |   |   |   |
| 0 | 0 | 125.5 |   |   | 125.505 |   |   |   |   |   |   |   |   |   |   |
| 100 | 10000 | 124.7 | 25.8 | 9.2 | 124.675 | 25.7708 | 12.2168 |   |   |   |   |   |   |   |   |
| 200 | 40000 | 122.2 | 45.5 | 10 | 122.185 | 45.5375 | 13.5514 |   |   |   |   |   |   |   |   |
| 300 | 90000 | 118 | 59.3 | 11.5 | 118.034 | 59.3125 | 15.0761 |   |   |   |   |   |   |   |   |
| 400 | 160000 | 112.2 | 67.1 | 13.7 | 112.223 | 67.0958 | 16.8948 |   |   |   |   |   |   |   |   |
| 500 | 250000 | 104.8 | 68.9 | 16.7 | 104.752 | 68.8875 | 19.1998 |   |   |   |   |   |   |   |   |
| 600 | 360000 | 95.6 | 64.7 | 20.5 | 95.6203 | 64.6875 | 22.3968 |   |   |   |   |   |   |   |   |
| 700 | 490000 | 84.8 | 54.5 | 25.2 | 84.8285 | 54.4958 | 27.5157 |   |   |   |   |   |   |   |   |
| 800 | 640000 | 72.4 | 38.3 | 30.7 | 72.3763 | 38.3125 | 38.1637 |   |   |   |   |   |   |   |   |
| NX4-225-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow (gpm) | Flow² | Head (ft) | Efficiency (%) | NPSHr (ft) | Fitted head | Fitted eff. | Shaft hp |   |   |   |   |   |   |   |   |
| 0 | 0 | 165.5 |   |   | 165.5 |   |   |   |   |   |   |   |   |   |   |
| 100 | 10000 | 164.1 | 36.1 | 9.2 | 164.1 | 36.075 | 11.487 |   |   |   |   |   |   |   |   |
| 200 | 40000 | 159.9 | 52.6 | 10 | 159.9 | 52.6298 | 15.3445 |   |   |   |   |   |   |   |   |
| 300 | 90000 | 152.9 | 64 | 11.6 | 152.9 | 64.0107 | 18.0959 |   |   |   |   |   |   |   |   |
| 400 | 160000 | 143.1 | 70.2 | 13.8 | 143.1 | 70.2179 | 20.5853 |   |   |   |   |   |   |   |   |
| 500 | 250000 | 130.5 | 71.3 | 16.9 | 130.5 | 71.2512 | 23.1256 |   |   |   |   |   |   |   |   |
| 600 | 360000 | 115.1 | 67.1 | 20.7 | 115.1 | 67.1107 | 25.986 |   |   |   |   |   |   |   |   |
| 700 | 490000 | 96.9 | 57.8 | 25.5 | 96.9 | 57.7964 | 29.6364 |   |   |   |   |   |   |   |   |
| 800 | 640000 | 75.9 | 43.3 | 31.1 | 75.9 | 43.3083 | 35.405 |   |   |   |   |   |   |   |   |
| NX4-240-30H |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow (gpm) | Flow² | Head (ft) | Efficiency (%) | NPSHr (ft) | Fitted head | Fitted eff. | Shaft hp |   |   |   |   |   |   |   |   |
| 0 | 0 | 178 |   |   | 177.996 |   |   |   |   |   |   |   |   |   |   |
| 100 | 10000 | 176.2 | 23.8 | 9.2 | 176.165 | 23.7833 | 18.7048 |   |   |   |   |   |   |   |   |
| 200 | 40000 | 170.7 | 42.8 | 9.8 | 170.675 | 42.8214 | 20.13 |   |   |   |   |   |   |   |   |
| 300 | 90000 | 161.5 | 57.1 | 10.9 | 161.524 | 57.1 | 21.4302 |   |   |   |   |   |   |   |   |
| 400 | 160000 | 148.7 | 66.6 | 12.6 | 148.712 | 66.619 | 22.5483 |   |   |   |   |   |   |   |   |
| 500 | 250000 | 132.2 | 71.4 | 14.8 | 132.241 | 71.3786 | 23.3922 |   |   |   |   |   |   |   |   |
| 600 | 360000 | 112.1 | 71.4 | 17.7 | 112.109 | 71.3786 | 23.7972 |   |   |   |   |   |   |   |   |
| 700 | 490000 | 88.3 | 66.6 | 21.2 | 88.3159 | 66.619 | 23.4338 |   |   |   |   |   |   |   |   |
| 800 | 640000 | 60.9 | 57.1 | 25.4 | 60.8629 | 57.1 | 21.5333 |   |   |   |   |   |   |   |   |
| NX4-245-30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow (gpm) | Flow² | Head (ft) | Efficiency (%) | NPSHr (ft) | Fitted head | Fitted eff. | Shaft hp |   |   |   |   |   |   |   |   |
| 0 | 0 | 183 |   |   | 182.993 |   |   |   |   |   |   |   |   |   |   |
| 100 | 10000 | 180.9 | 22.2 | 9.2 | 180.934 | 22.2167 | 20.5658 |   |   |   |   |   |   |   |   |
| 200 | 40000 | 174.8 | 39.9 | 9.8 | 174.755 | 39.8857 | 22.1283 |   |   |   |   |   |   |   |   |
| 300 | 90000 | 164.5 | 53.1 | 10.9 | 164.458 | 53.0786 | 23.4726 |   |   |   |   |   |   |   |   |
| 400 | 160000 | 150 | 61.8 | 12.6 | 150.041 | 61.7952 | 24.5256 |   |   |   |   |   |   |   |   |
| 500 | 250000 | 131.5 | 66 | 14.9 | 131.506 | 66.0357 | 25.1443 |   |   |   |   |   |   |   |   |
| 600 | 360000 | 108.8 | 65.8 | 17.8 | 108.851 | 65.8 | 25.0647 |   |   |   |   |   |   |   |   |
| 700 | 490000 | 82.1 | 61.1 | 21.4 | 82.0772 | 61.0881 | 23.7503 |   |   |   |   |   |   |   |   |
| 800 | 640000 | 51.2 | 51.9 | 25.6 | 51.1845 | 51.9 | 19.9235 |   |   |   |   |   |   |   |   |
| NX6-260-40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow (gpm) | Flow² | Head (ft) | Efficiency (%) | NPSHr (ft) | Fitted head | Fitted eff. | Shaft hp |   |   |   |   |   |   |   |   |
| 0 | 0 | 196 |   |   | 195.979 |   |   |   |   |   |   |   |   |   |   |
| 100 | 10000 | 194.2 | 20.2 | 9.1 | 194.229 | 20.1842 | 24.3 |   |   |   |   |   |   |   |   |
| 200 | 40000 | 189 | 36.8 | 9.6 | 188.979 | 36.8094 | 25.9292 |   |   |   |   |   |   |   |   |
| 300 | 90000 | 180.2 | 49.9 | 10.4 | 180.228 | 49.8969 | 27.3637 |   |   |   |   |   |   |   |   |
| 400 | 160000 | 168 | 59.4 | 11.7 | 167.977 | 59.4467 | 28.5421 |   |   |   |   |   |   |   |   |
| 500 | 250000 | 152.2 | 65.5 | 13.4 | 152.226 | 65.4589 | 29.3626 |   |   |   |   |   |   |   |   |

… (4 more rows and more columns in the original file)

**Sheet: Hydraulics**

| System head, selected pump and 10 in. pipe |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Static head is measured to the AV-2 crest, not MH-117. Below AV-2 the pipe falls faster than friction uses head, so it runs part full and puts no head on the pump. |   |   |   |   |   |   |
| Control elevation |   |   |   |   |   |   |
| Top of barrel at AV-2 (ft) | 1397.4 |   |   |   |   |   |
| Inside crown at AV-2 (ft): used for firm capacity | 1397.35 |   |   |   |   |   |
| Inside invert at AV-2 (ft): used for highest flow | 1396.53 |   |   |   |   |   |
| MH-117 discharge, pipe centerline (ft) | 1355.4 |   |   |   |   |   |
| Length of C900 to AV-2 (ft) | 6271.3 |   |   |   |   |   |
| Length of HDPE (ft) | 730 |   |   |   |   |   |
| Static head, pumps off to crown at AV-2 (ft) | 81.3454 |   |   |   |   |   |
| Static head the 30% basis used, to MH-117 (ft) | 39.4 |   |   |   |   |   |
| Head build-up at firm capacity, two pumps, C = design, wet well at pumps off |   |   |   |   |   |   |
| Station flow (gpm) | 900 |   |   |   |   |   |
| Static head to crown at AV-2 (ft) | 81.3454 |   |   |   |   |   |
| Friction, C900 (ft) | 40.8473 |   |   |   |   |   |
| Friction, HDPE (ft) | 7.3201 |   |   |   |   |   |
| Pump leg losses (ft) | 2.2673 |   |   |   |   |   |
| Header losses (ft) | 0.4072 |   |   |   |   |   |
| Force main fittings and crest velocity head (ft) | 0.4684 |   |   |   |   |   |
| Total dynamic head at firm capacity (ft) | 132.656 |   |   |   |   |   |
| Head the selected pump makes at half that flow (ft) | 141.288 |   |   |   |   |   |
| Margin (ft) | 8.6326 |   |   |   |   |   |
| System and pump curves (chart data) |   |   |   |   |   |   |
| Station flow (gpm) | System, aged pipe, low well | System, new pipe, high well | One pump | Two pumps | System, one pump, aged | System, one pump, new |
| 0 | 81.3454 | 75.0296 | 182.993 | 182.993 | 81.3454 | 76.0296 |
| 50 | 81.5831 | 75.1901 | 182.479 | 182.865 | 81.6041 | 76.2111 |
| 100 | 82.2074 | 75.6129 | 180.934 | 182.479 | 82.2914 | 76.6969 |
| 150 | 83.177 | 76.2707 | 178.359 | 181.835 | 83.3659 | 77.4597 |
| 200 | 84.4723 | 77.1505 | 174.755 | 180.934 | 84.8082 | 78.4864 |
| 250 | 86.0803 | 78.2438 | 170.121 | 179.775 | 86.6052 | 79.7686 |
| 300 | 87.9915 | 79.5441 | 164.458 | 178.359 | 88.7473 | 81.2999 |
| 350 | 90.1981 | 81.0465 | 157.764 | 176.686 | 91.2268 | 83.0751 |
| 400 | 92.694 | 82.7467 | 150.041 | 174.755 | 94.0376 | 85.0903 |
| 450 | 95.4739 | 84.6414 | 141.288 | 172.567 | 97.1744 | 87.3419 |
| 500 | 98.5331 | 86.7274 | 131.506 | 170.121 | 100.632 | 89.8268 |
| 550 | 101.868 | 89.0021 | 120.693 | 167.418 | 104.408 | 92.5423 |
| 600 | 105.474 | 91.4632 | 108.851 | 164.458 | 108.497 | 95.4862 |
| 650 | 109.349 | 94.1084 | 95.9789 | 161.24 | 112.897 | 98.6563 |
| 700 | 113.489 | 96.9359 | 82.0772 | 157.764 | 117.604 | 102.051 |
| 750 | 117.892 | 99.9438 | 67.1457 | 154.031 | 122.616 | 105.667 |
| 800 | 122.556 | 103.131 | 51.1845 | 150.041 | 127.93 | 109.505 |
| 850 | 127.478 | 106.495 |   | 145.793 | 133.545 | 113.562 |
| 900 | 132.656 | 110.035 |   | 141.288 | 139.458 | 117.837 |
| 950 | 138.088 | 113.749 |   | 136.526 | 145.666 | 122.328 |
| 1000 | 143.771 | 117.637 |   | 131.506 | 152.169 | 127.034 |
| 1050 | 149.706 | 121.697 |   | 126.228 | 158.964 | 131.955 |
| 1100 | 155.888 | 125.928 |   | 120.693 | 166.049 | 137.089 |
| 1150 | 162.319 | 130.329 |   | 114.901 | 173.424 | 142.435 |
| 1200 | 168.994 | 134.9 |   | 108.851 | 181.087 | 147.992 |
| 1250 | 175.914 | 139.638 |   | 102.544 | 189.035 | 153.759 |
| 1300 | 183.077 | 144.544 |   | 95.9789 | 197.268 | 159.735 |

(1 chart on this sheet)

**Sheet: OperatingPoints**

| Pump operating points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Newton steps in columns W to AB solve pump head = system head. Change any input and they re-solve. Flow is per pump; station flow is for all pumps running. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Selected pump |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump | Condition | Pumps on | C | Wet well (ft) | Control elev (ft) | ID C900 (in.) | ID HDPE (in.) | Length C900 (ft) | Length HDPE (ft) | Flow per pump (gpm) | Station flow (gpm) | Head (ft) | Pump eff. (%) | Shaft hp | Motor (hp) |
| NX4-245-30 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 471.25 | 942.499 | 137.256 | 65.275 | 25.0231 | 30 |
| NX4-245-30 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 536.735 | 1073.47 | 123.662 | 66.4693 | 25.2162 | 30 |
| NX4-245-30 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 601.065 | 601.065 | 108.588 | 65.7734 | 25.0585 | 30 |
| NX4-245-30 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 641.92 | 641.92 | 98.1288 | 64.3697 | 24.7116 | 30 |
| NX4-245-30 | One pump, new pipe, high alarm (lag pump failed to start) | 1 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 644.949 | 644.949 | 97.3259 | 64.2358 | 24.6764 | 30 |
| NX4-245-30 | NOT PERMITTED: three pumps, new pipe, high alarm | 3 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 438.469 | 1315.41 | 143.398 | 63.9563 | 24.8259 | 30 |
| NX4-245-30 | FAULT: one pump, AV-2 stuck shut, lower leg siphoning full | 1 | 150 | 1320.5 | 1355.4 | 9.79 | 8.96 | 8911.3 | 730 | 736.236 | 736.236 | 71.3589 | 58.2758 | 22.7657 | 30 |
| The last two rows show why the third pump must be locked out and why AV-2 must be able to open. Neither is an operating condition. The siphon row is an upper bound; the crest would reach vapor pressure first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. All five models on the 10 in. main |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump | Condition | Pumps on | C | Wet well (ft) | Control elev (ft) | ID C900 (in.) | ID HDPE (in.) | Length C900 (ft) | Length HDPE (ft) | Flow per pump (gpm) | Station flow (gpm) | Head (ft) | Pump eff. (%) | Shaft hp | Motor (hp) |
| NX4-200-25 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 357.984 | 715.968 | 114.867 | 64.5555 | 16.0854 | 25 |
| NX4-200-25 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 443.868 | 887.735 | 109.15 | 68.6195 | 17.8293 | 25 |
| NX4-200-25 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 525.884 | 525.884 | 102.547 | 68.3751 | 19.9169 | 25 |
| NX4-200-25 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 600.833 | 600.833 | 95.5372 | 64.6273 | 22.4293 | 25 |
| NX4-225-25 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 463.114 | 926.229 | 135.474 | 71.4723 | 22.1672 | 25 |
| NX4-225-25 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 541.433 | 1082.87 | 124.459 | 70.1634 | 24.253 | 25 |
| NX4-225-25 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 625.586 | 625.586 | 110.71 | 65.2201 | 26.8162 | 25 |
| NX4-225-25 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 680.378 | 680.378 | 100.692 | 60.032 | 28.8182 | 25 |
| NX4-240-30H | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 471.49 | 942.981 | 137.31 | 70.5067 | 23.1872 | 30 |
| NX4-240-30H | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 541.119 | 1082.24 | 124.406 | 71.9547 | 23.6253 | 30 |
| NX4-240-30H | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 611.748 | 611.748 | 109.503 | 71.0661 | 23.8035 | 30 |
| NX4-240-30H | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 656.6 | 656.6 | 99.0915 | 69.2693 | 23.7193 | 30 |
| NX4-245-30 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 471.25 | 942.499 | 137.256 | 65.275 | 25.0231 | 30 |
| NX4-245-30 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 536.735 | 1073.47 | 123.662 | 66.4693 | 25.2162 | 30 |
| NX4-245-30 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 601.065 | 601.065 | 108.588 | 65.7734 | 25.0585 | 30 |
| NX4-245-30 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 641.92 | 641.92 | 98.1288 | 64.3697 | 24.7116 | 30 |
| NX6-260-40 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 520.37 | 1040.74 | 148.588 | 66.2499 | 29.4724 | 40 |
| NX6-260-40 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 595.12 | 1190.24 | 133.994 | 67.8947 | 29.6593 | 40 |
| NX6-260-40 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 9.79 | 8.96 | 6271.3 | 730 | 678.098 | 678.098 | 115.504 | 67.4056 | 29.3426 | 40 |
| NX6-260-40 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 9.79 | 8.96 | 6271.3 | 730 | 725.477 | 725.477 | 103.866 | 66.0339 | 28.816 | 40 |
| C. All five models on a 12 in. main (C900 ID 11.65, HDPE ID 10.66) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump | Condition | Pumps on | C | Wet well (ft) | Control elev (ft) | ID C900 (in.) | ID HDPE (in.) | Length C900 (ft) | Length HDPE (ft) | Flow per pump (gpm) | Station flow (gpm) | Head (ft) | Pump eff. (%) | Shaft hp | Motor (hp) |
| NX4-200-25 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 471.496 | 942.992 | 107.051 | 68.9873 | 18.4758 | 25 |
| NX4-200-25 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 556.936 | 1113.87 | 99.7562 | 67.2307 | 20.8681 | 25 |
| NX4-200-25 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 601.487 | 601.487 | 95.472 | 64.5798 | 22.4549 | 25 |
| NX4-200-25 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 662.733 | 662.733 | 89.0443 | 58.9944 | 25.2603 | 25 |
| NX4-225-25 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 577.145 | 1154.29 | 118.867 | 68.5131 | 25.2857 | 25 |
| NX4-225-25 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 643.717 | 1287.43 | 107.488 | 63.6753 | 27.4403 | 25 |
| NX4-225-25 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 686.583 | 686.583 | 99.5045 | 59.3466 | 29.07 | 25 |
| NX4-225-25 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 726.762 | 726.762 | 91.5543 | 54.4261 | 30.8723 | 25 |
| NX4-240-30H | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 571.61 | 1143.22 | 118.196 | 71.8624 | 23.7414 | 30 |
| NX4-240-30H | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 627.382 | 1254.76 | 105.958 | 70.5485 | 23.7947 | 30 |
| NX4-240-30H | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 660.272 | 660.272 | 98.2065 | 69.0798 | 23.7037 | 30 |
| NX4-240-30H | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 692.645 | 692.645 | 90.1905 | 67.1313 | 23.4991 | 30 |
| NX4-245-30 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 564.561 | 1129.12 | 117.351 | 66.3956 | 25.1978 | 30 |
| NX4-245-30 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 615.803 | 1231.61 | 104.894 | 65.3532 | 24.9592 | 30 |
| NX4-245-30 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 644.484 | 644.484 | 97.4496 | 64.2567 | 24.6819 | 30 |
| NX4-245-30 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 673.886 | 673.886 | 89.4663 | 62.7504 | 24.2624 | 30 |
| NX6-260-40 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 632.737 | 1265.47 | 125.911 | 67.9748 | 29.5967 | 40 |
| NX6-260-40 | Highest flow: two pumps, new pipe, high alarm | 2 | 150 | 1321.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 691.875 | 1383.75 | 112.201 | 67.0886 | 29.22 | 40 |
| NX6-260-40 | One pump, lowest flow: aged pipe, pumps off | 1 | 120 | 1316 | 1397.35 | 11.65 | 10.66 | 6271.3 | 730 | 733.129 | 733.129 | 101.912 | 65.7379 | 28.701 | 40 |
| NX6-260-40 | One pump, highest flow: new pipe, lag-on level | 1 | 150 | 1320.5 | 1396.53 | 11.65 | 10.66 | 6271.3 | 730 | 766.293 | 766.293 | 93.2093 | 64.2154 | 28.0879 | 40 |
| D. All five models on an 8 in. main (C900 ID 7.98; HDPE ID 7.31 scaled from the 10 in. DR 11 ratio, not in the GMP file) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump | Condition | Pumps on | C | Wet well (ft) | Control elev (ft) | ID C900 (in.) | ID HDPE (in.) | Length C900 (ft) | Length HDPE (ft) | Flow per pump (gpm) | Station flow (gpm) | Head (ft) | Pump eff. (%) | Shaft hp | Motor (hp) |
| NX4-200-25 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 7.98 | 7.31 | 6271.3 | 730 | 233.431 | 466.863 | 120.982 | 50.8094 | 14.0359 | 25 |
| NX4-225-25 | Firm capacity: two pumps, aged pipe, well at pumps off | 2 | 120 | 1316 | 1397.35 | 7.98 | 7.31 | 6271.3 | 730 | 317.29 | 634.579 | 151.406 | 65.4538 | 18.534 | 25 |

… (17 more rows and more columns in the original file)

**Sheet: Pressure**

| Operating and surge pressure at every survey shot |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Operating line is the highest steady case: highest two-pump flow with aged-pipe friction. Surge is the full Joukowsky rise for stopping that flow at once, with no credit for attenuation. |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Highest station flow (gpm) |   |   | 1073.47 | Worst HDPE, operating (psi) |   |   |   | 65.4697 |   |
|   |   | Velocity in C900 (ft/s) |   |   | 4.5753 | Worst HDPE, operating + surge (psi) |   |   |   | 143.976 |   |
|   |   | Velocity in HDPE (ft/s) |   |   | 5.4622 | at station |   |   |   | 1850 |   |
|   |   | Wave speed, C900 (ft/s) |   |   | 1292.45 | Worst C900, operating + surge (psi) |   |   |   | 139.515 |   |
|   |   | Wave speed, HDPE (ft/s) |   |   | 1069.08 | at station |   |   |   | 1650 |   |
|   |   | Surge, C900 (psi) |   |   | 79.4992 | Worst no-flow pressure at pump shutoff (psi) |   |   |   | 90.5716 |   |
|   |   | Surge, HDPE (psi) |   |   | 78.5068 | C900 collapse under full vacuum: buckling pressure (psi) |   |   |   | 190.315 |   |
|   |   | Friction slope, C900, aged (ft/ft) |   |   | 0.009 | HDPE, twice the surge on top of operating (psi) |   |   |   | 222.483 |   |
|   |   | Friction slope, HDPE, aged (ft/ft) |   |   | 0.0139 | HDPE occasional-surge allowance, 2.0 x class (psi) |   |   |   | 400 |   |
|   |   | Pump shutoff head above high alarm (ft elev) |   |   | 1504.49 | AV-1 static pressure (psi) |   |   |   | 20.9558 |   |
| Station | Centerline (ft) | Pipe | Static HGL (ft) | Operating HGL (ft) | Static (psi) | Operating (psi) | Surge (psi) | Operating + surge (psi) | Pressure class (psi) | Check | Pump shutoff, no flow (psi) |
| 0 | 1329.4 | C900 | 1397.35 | 1464.09 | 29.4147 | 58.3102 | 79.4992 | 137.809 | 235 | PASS | 75.7991 |
| 50 | 1329.29 | C900 | 1397.35 | 1463.64 | 29.4623 | 58.1624 | 79.4992 | 137.662 | 235 | PASS | 75.8467 |
| 100 | 1329.18 | C900 | 1397.35 | 1463.19 | 29.5099 | 58.0146 | 79.4992 | 137.514 | 235 | PASS | 75.8943 |
| 150 | 1329.07 | C900 | 1397.35 | 1462.74 | 29.5575 | 57.8669 | 79.4992 | 137.366 | 235 | PASS | 75.942 |
| 200 | 1328.96 | C900 | 1397.35 | 1462.29 | 29.6052 | 57.7191 | 79.4992 | 137.218 | 235 | PASS | 75.9896 |
| 250 | 1328.85 | C900 | 1397.35 | 1461.84 | 29.6528 | 57.5713 | 79.4992 | 137.071 | 235 | PASS | 76.0372 |
| 300 | 1328.74 | C900 | 1397.35 | 1461.39 | 29.7004 | 57.4235 | 79.4992 | 136.923 | 235 | PASS | 76.0848 |
| 350 | 1328.63 | C900 | 1397.35 | 1460.93 | 29.748 | 57.2757 | 79.4992 | 136.775 | 235 | PASS | 76.1324 |
| 400 | 1328.52 | C900 | 1397.35 | 1460.48 | 29.7956 | 57.1279 | 79.4992 | 136.627 | 235 | PASS | 76.1801 |
| 450 | 1328.41 | C900 | 1397.35 | 1460.03 | 29.8433 | 56.9802 | 79.4992 | 136.479 | 235 | PASS | 76.2277 |
| 500 | 1328.3 | C900 | 1397.35 | 1459.58 | 29.8909 | 56.8324 | 79.4992 | 136.332 | 235 | PASS | 76.2753 |
| 550 | 1328.19 | C900 | 1397.35 | 1459.13 | 29.9385 | 56.6846 | 79.4992 | 136.184 | 235 | PASS | 76.3229 |
| 600 | 1328.08 | C900 | 1397.35 | 1458.68 | 29.9861 | 56.5368 | 79.4992 | 136.036 | 235 | PASS | 76.3705 |
| 650 | 1327.97 | C900 | 1397.35 | 1458.23 | 30.0337 | 56.389 | 79.4992 | 135.888 | 235 | PASS | 76.4182 |
| 700 | 1327.86 | C900 | 1397.35 | 1457.77 | 30.0813 | 56.2412 | 79.4992 | 135.74 | 235 | PASS | 76.4658 |
| 750 | 1327.75 | C900 | 1397.35 | 1457.32 | 30.129 | 56.0935 | 79.4992 | 135.593 | 235 | PASS | 76.5134 |
| 800 | 1327.64 | C900 | 1397.35 | 1456.87 | 30.1766 | 55.9457 | 79.4992 | 135.445 | 235 | PASS | 76.561 |
| 850 | 1327.53 | C900 | 1397.35 | 1456.42 | 30.2242 | 55.7979 | 79.4992 | 135.297 | 235 | PASS | 76.6086 |
| 900 | 1327.42 | C900 | 1397.35 | 1455.97 | 30.2718 | 55.6501 | 79.4992 | 135.149 | 235 | PASS | 76.6563 |
| 950 | 1327.31 | C900 | 1397.35 | 1455.52 | 30.3194 | 55.5023 | 79.4992 | 135.002 | 235 | PASS | 76.7039 |
| 1000 | 1327.2 | C900 | 1397.35 | 1455.07 | 30.3671 | 55.3545 | 79.4992 | 134.854 | 235 | PASS | 76.7515 |
| 1050 | 1327.09 | C900 | 1397.35 | 1454.62 | 30.4147 | 55.2068 | 79.4992 | 134.706 | 235 | PASS | 76.7991 |
| 1100 | 1326.98 | C900 | 1397.35 | 1454.16 | 30.4623 | 55.059 | 79.4992 | 134.558 | 235 | PASS | 76.8467 |
| 1150 | 1325.78 | C900 | 1397.35 | 1453.71 | 30.9787 | 55.38 | 79.4992 | 134.879 | 235 | PASS | 77.3631 |
| 1200 | 1324.59 | C900 | 1397.35 | 1453.26 | 31.4951 | 55.7009 | 79.4992 | 135.2 | 235 | PASS | 77.8795 |
| 1240 | 1323.64 | C900 | 1397.35 | 1452.9 | 31.9082 | 55.9577 | 79.4992 | 135.457 | 235 | PASS | 78.2926 |
| 1250 | 1323.28 | C900 | 1397.35 | 1452.81 | 32.064 | 56.0745 | 79.4992 | 135.574 | 235 | PASS | 78.4485 |
| 1300 | 1321.48 | C900 | 1397.35 | 1452.36 | 32.8433 | 56.6583 | 79.4992 | 136.158 | 235 | PASS | 79.2277 |
| 1350 | 1319.68 | C900 | 1397.35 | 1451.91 | 33.6225 | 57.2421 | 79.4992 | 136.741 | 235 | PASS | 80.0069 |
| 1400 | 1317.88 | C900 | 1397.35 | 1451.46 | 34.4017 | 57.826 | 79.4992 | 137.325 | 235 | PASS | 80.7861 |
| 1450 | 1316.08 | C900 | 1397.35 | 1451 | 35.1809 | 58.4098 | 79.4992 | 137.909 | 235 | PASS | 81.5653 |
| 1500 | 1314.28 | C900 | 1397.35 | 1450.55 | 35.9601 | 58.9936 | 79.4992 | 138.493 | 235 | PASS | 82.3446 |
| 1550 | 1312.63 | C900 | 1397.35 | 1450.1 | 36.6731 | 59.5111 | 79.4992 | 139.01 | 235 | PASS | 83.0575 |
| 1600 | 1311.6 | C900 | 1397.35 | 1449.65 | 37.1209 | 59.7636 | 79.4992 | 139.263 | 235 | PASS | 83.5053 |
| 1650 | 1310.56 | C900 | 1397.35 | 1449.2 | 37.5687 | 60.016 | 79.4992 | 139.515 | 235 | PASS | 83.9532 |
| 1700 | 1307.65 | HDPE | 1397.35 | 1448.6 | 38.8308 | 61.0194 | 78.5068 | 139.526 | 200 | PASS | 85.2152 |
| 1750 | 1301.23 | HDPE | 1397.35 | 1447.91 | 41.6068 | 63.4946 | 78.5068 | 142.001 | 200 | PASS | 87.9912 |
| 1800 | 1297.11 | HDPE | 1397.35 | 1447.21 | 43.39 | 64.977 | 78.5068 | 143.484 | 200 | PASS | 89.7744 |
| 1850 | 1295.28 | HDPE | 1397.35 | 1446.52 | 44.1836 | 65.4697 | 78.5068 | 143.976 | 200 | PASS | 90.5681 |
| 1900 | 1295.27 | HDPE | 1397.35 | 1445.82 | 44.1871 | 65.1724 | 78.5068 | 143.679 | 200 | PASS | 90.5716 |
| 1950 | 1295.42 | HDPE | 1397.35 | 1445.13 | 44.1228 | 64.8073 | 78.5068 | 143.314 | 200 | PASS | 90.5073 |
| 2000 | 1295.57 | HDPE | 1397.35 | 1444.43 | 44.0585 | 64.4422 | 78.5068 | 142.949 | 200 | PASS | 90.443 |
| 2040 | 1295.69 | HDPE | 1397.35 | 1443.88 | 44.0071 | 64.1501 | 78.5068 | 142.657 | 200 | PASS | 90.3915 |
| 2050 | 1295.72 | HDPE | 1397.35 | 1443.74 | 43.9943 | 64.0771 | 78.5068 | 142.584 | 200 | PASS | 90.3787 |
| 2060 | 1295.75 | HDPE | 1397.35 | 1443.6 | 43.9814 | 64.004 | 78.5068 | 142.511 | 200 | PASS | 90.3658 |
| 2072 | 1295.78 | HDPE | 1397.35 | 1443.43 | 43.966 | 63.9164 | 78.5068 | 142.423 | 200 | PASS | 90.3504 |
| 2080 | 1295.81 | HDPE | 1397.35 | 1443.32 | 43.9557 | 63.858 | 78.5068 | 142.365 | 200 | PASS | 90.3401 |

… (171 more rows in the original file)

… (6 more sheets in the original file: CyclesOdor, AirValves, Restraint, Alternatives, Alt36, GMP)

## LS4\_FM\_Design\_Memo.docx

[Open the file](output/LS4_FM_Design_Memo.docx) · Word document, 164 KB

**DESIGN MEMORANDUM**

**To:** Alexis Jacobs, P.E.

**From:** Ryan Richards

**Cc:** Timothy Henry

**Date:** December 18, 2026

**Subject:** LS-4 force main, 90 percent design, Willow Fork Sanitary District

**Order three NX4-245-30 pumps.** The main stays 10 in. It has two air valves instead of four. The force main subtotal goes from \$1,021,350 to \$1,096,349, up \$74,999. Of that, \$46,400 is odor control.

The 30 percent head was too low. It measured static head to MH-117. The highest point of the pipe is at 70+00, 42 ft above the outlet, and the pumps must lift to it. Static head is 81 ft, not 39 ft. Total head at 900 gpm is 133 ft, not 109 ft. The pump in the GMP, NX4-200-25, would give 716 gpm with two running.

**Three things need you before the 22nd or the order:**

- **Third pump.** Three pumps running would send 1,315 gpm to MH-117, over the 1,150 gpm limit. The station package must lock out the third pump. SD-01 calls it standby but shows no interlock.

- **Nitrate feed.** The skid needs a pad, power and a feed point at LS-4, which is in the station package. The District buys the chemical. If they refuse it, the GMP drops \$41,000 and comment 2 is not answered.

- **Pump order.** Lead time is 14 weeks. Ordered December 23, they arrive about March 31. The price holds through January 29.

#### 1. What I chose

**Pipe.** 10 in. C900 DR 18 in open cut (8,771 LF), 10 in. HDPE DR 11 drilled under the creek (730 LF, 16+70 to 24+00), and a 20 in. steel casing under SD 11 (140 LF). The worst pressure, with the full surge of an instant stop, is 144 psi in the HDPE under the creek (class 200) and 140 psi in the C900 (class 235).

**Alignment.** On the survey centerline, except 25+24 to 34+94, where the pipe is 6.0 ft left to clear the parallel Tri-Creek main. Two moved PIs use the same bends, so no fittings are added.

**Profile.** Every grade is designed, and none is level. Cover is at least 6.54 ft against the 6.5 ft minimum. The flattest grade is 0.19 percent, through the Williamson ridge. All ten utility crossings pass below with the required clearance.

**Pumps.** Flows below are for the 10 in. main. Low flow is aged pipe (C = 120) at pumps-off level; high flow is new pipe (C = 150) with a high wet well.

| **Model**   | **Two pumps, low / high (gpm)** | **One pump, high (gpm)** | **Most shaft hp / motor** | **Price each** | **Result**                                                                    |
|-------------|---------------------------------|--------------------------|---------------------------|----------------|-------------------------------------------------------------------------------|
| NX4-200-25  | 716 / 888                       | 601                      | 22.4 / 25                 | \$21,400       | Rejected. Short of 900 gpm.                                                   |
| NX4-225-25  | 926 / 1,083                     | 680                      | 28.8 / 25                 | \$23,900       | Rejected. Overloads its 25 hp motor and leaves its range on one pump.         |
| NX4-240-30H | 943 / 1,082                     | 657                      | 23.8 / 30                 | \$25,200       | Rejected. Passes a 2.5 in. solid; 3 in. is required.                          |
| NX4-245-30  | 942 / 1,073                     | 642                      | 25.2 / 30                 | \$28,600       | Chosen. Meets every requirement.                                              |
| NX6-260-40  | 1,041 / 1,190                   | 725                      | 29.7 / 40                 | \$33,900       | Rejected. Over 1,150 gpm, and 40 hp exceeds the 30 hp starters and generator. |

#### 2. Adam Jimenez's comments of 25 November

**1. Air valves.** Two, both sewage combination valves in 60 in. manholes with insulated covers.

- **AV-1, 36+00.** A true high point. The SD 11 ditches force the pipe down to a low point at 42+60, so the knob stays. It vents air and opens if power fails.

- **AV-2, 70+00.** The highest point on the line. Below it the pipe drains to MH-117 after each cycle, so this valve lets air in and out all day. It sees almost no line pressure and needs a low-pressure seal. Check this one first on every round: if it sticks shut, the lower leg siphons and the pump runs out to the edge of its range.

- **None at 8+00 or 52+00.** The pipe now falls all the way from the vault to the creek, and rises all the way through the Williamson ridge. Neither has a high point.

**2. Odor.** At opening, sewage spends 6.0 hours in the full pipe and 0.4 hours in the wet well. That falls to 2.7 hours in the pipe in 2036 and 1.5 at build-out. Untreated, summer sulfide could reach about 17 mg/L; complaints start near 0.5. The plan is a nitrate feed at LS-4 from opening day and an epoxy lining in MH-117. Review the feed once flows pass the 2036 level.

**3. Pumps.** The motor never carries more than 84 percent of nameplate. One pump runs inside its preferred range (382 to 654 gpm), and one pump carries every peak through 2036 (530 gpm). The LS-2 failure is not explained in the file, but NX4-225-25 shows how it can happen: it meets the duty point, then pulls 29 hp on a 25 hp motor when it runs alone.

| **NX4-245-30 running condition** | **Each pump (gpm)** | **Station (gpm)** | **Head (ft)** | **Shaft hp (30 max)** | **Allowable 280 to 740 gpm** |
|----------------------------------|---------------------|-------------------|---------------|-----------------------|------------------------------|
| Two pumps, aged pipe, low well   | 471                 | 942               | 137           | 25.0                  | Inside                       |
| Two pumps, new pipe, high well   | 537                 | 1,073             | 124           | 25.2                  | Inside                       |
| One pump, aged pipe, low well    | 601                 | 601               | 109           | 25.1                  | Inside                       |
| One pump, new pipe, lag level    | 642                 | 642               | 98            | 24.7                  | Inside                       |

(picture)

**4. Depth.** The trench, to the bottom of the bedding, is deeper than 12 ft in two places. Both are marked on the profile. From 50+26 to 53+54 it reaches 14.0 ft, to keep an air valve off the Williamson field. From 93+34 to MH-117 it reaches 13.1 ft, to pass under the storm sewer and meet the trunk.

**5. Mr. Williamson.** Nothing is at, above or within 4 ft below the surface from 46+20 to 63+00. That covers valves, boxes, vents, markers and tracer wire stations. Cover is at least 6.5 ft, more than his 6 ft. The clay tile clears by 2.9 ft.

#### 3. What I turned down

| **Alternative**                              | **Cost against the design** | **Why not**                                                                                                                 |
|----------------------------------------------|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| 12 in. main                                  | +\$161,805                  | No pump quoted passes every test on it. With three of the five, one pump runs below 2 ft/s. Sewage stays 40 percent longer. |
| 8 in. main                                   | Not priced                  | The best pump quoted gives 732 gpm with two running. 900 is required.                                                       |
| Grade out 36+00 and drop AV-1                | +\$120,868                  | A trench to 20.7 ft with 303 CY of quartzite, to save one \$19,400 valve.                                                   |
| Gravity sewer from 70+00 to MH-117           | +\$47,580                   | Seven manholes in place of one valve, three of them in front of the houses.                                                 |
| Air valve at 8+00, pipe following the ground | +\$14,915                   | Costs more than the extra depth, and adds a valve to maintain.                                                              |
| Pass over the water main at 66+50            | Not priced                  | Cover would be 4.2 ft at the main and 2.4 ft in the road ditch.                                                             |

#### 4. Where requirements pulled against each other

- **No structure on Williamson, against shallow trench.** I gave up depth: 328 ft is below the reach of Adam’s crew.

- **Cover, rock and the water main at 66+50.** The main cannot move or be shut off in summer, blasting is barred, and going over breaks the cover rule. The pipe goes 1.75 ft under it. The cost is 35 CY of quartzite by breaker.

- **10 ft from the parallel main, against 8 ft inside the easement.** The pipe can sit only 4.3 to 7.0 ft left. At 6.0 ft it has 11.7 ft to the main and 9.0 ft to the easement edge. Only one hole was dug there, so pothole at 27+00, 30+00 and 33+00 first.

- **Highway permit against District cover.** The permit allows the casing 5 ft below the ditches. Cover of 6.5 ft to the carrier governs, so the casing is 6.4 ft down. I gave up 1.4 ft of trench depth from 38+40 to 46+00.

- **Solids passage against efficiency.** NX4-240-30H is \$3,400 less, about 5 points more efficient and 4 weeks sooner. I gave those up for the 3 in. passage.

- **Creek depth against quartzite.** The top of pipe is at least 11.1 ft below the thalweg (10 required). The bore stays 8.0 ft above rock (5 required).

#### 5. Assumptions to confirm

- **State criteria.** The DANR and Ten States texts were not in the job folder. I used these from knowledge and they need a check: C = 120 for design, 3 in. solids, 2 ft/s, 18 in. below and 10 ft beside water mains, and entry no more than 1 ft above the MH-117 flow line (ours is 0.79 ft).

- **Hydraulics.** C = 150 for new pipe. Fitting losses to 70+00 of K = 2.05. If the pumps test 6 percent high on head, the top of their curve tolerance, the highest flow is 1,110 gpm and the motors stay within nameplate.

- **Grade breaks.** Section 6.02.3 calls for standard bends. Breaks here are 2.9 degrees or less, too small for any bend. I show them laid by joint deflection, 1 degree a joint. The District should agree.

- **Ground and rock.** Ground under the shifted pipe is taken as equal to the centerline. Rock is a straight line between borings. One foot either way moves item 8 between 16 and 67 CY, \$5,000 to \$20,800. Where a boring was dry, its bottom is used as the water level.

- **Surge.** Computed as an instant stop, with no transient model. Pipe moduli, soil strengths for restraint, a bore 1.5 times the pipe and a casing centered on the pipe are typical values, listed on the Inputs and Restraint sheets.

- **Sulfide.** BOD of 200 mg/L and 17°C. There is no sample. Chemical cost is not priced.

- **Seasons.** Williamson allows no traffic from April 20 to July 1 or after November 1. Cross the main at 66+50 outside May 15 to September 15. SD 11 pits close by November 1. With service due October 15, the Williamson work falls in July to September.

#### 6. What moves against Timothy's GMP

| **Item** | **Description**                                  | **Unit** | **GMP** | **Final** | **Change** | **Unit price**       | **Dollars**   |
|----------|--------------------------------------------------|----------|---------|-----------|------------|----------------------|---------------|
| 1        | 10 in. C900 DR 18 PVC, open cut, to 9 ft         | LF       | 8,700   | 8,771     | +71        | \$64                 | +\$4,544      |
| 2        | 10 in. HDPE DR 11 DIPS by directional drill      | LF       | 800     | 730       | -70        | \$168                | -\$11,760     |
| 3        | 20 in. steel casing, auger bore, with carrier    | LF       | 140     | 140       | 0          | \$540                | 0             |
| 4        | Extra depth, invert 9 to 11 ft                   | LF       | 300     | 1,850     | +1,550     | \$6.50               | +\$10,075     |
| 5        | Extra depth, invert 11 to 13 ft                  | LF       | 0       | 620       | +620       | \$13                 | +\$8,060      |
| 6        | Extra depth, invert 13 to 15 ft                  | LF       | 0       | 130       | +130       | \$24                 | +\$3,120      |
| 7        | Extra depth, invert 15 to 21 ft                  | LF       | 0       | 0         | 0          | \$78                 | 0             |
| 8        | Quartzite trench, mechanical, 36 in. pay width   | CY       | 0       | 35        | +35        | \$310                | +\$10,850     |
| 9        | Air valve and 60 in. manhole, complete           | EA       | 4       | 2         | -2         | \$19,400             | -\$38,800     |
| 10       | Connect to MH-117, core and bench                | EA       | 1       | 1         | 0          | \$6,800              | 0             |
| 11       | Pumps: NX4-200-25 to NX4-245-30, furnish and set | EA       | 3       | 3         | 0          | \$25,900 to \$33,100 | +\$21,600     |
| 12       | Fittings and restraint                           | LS       | 1       | 1         | 0          | \$38,500             | 0             |
| 13       | Testing, tracer wire, seeding                    | LS       | 1       | 1         | 0          | \$52,000             | 0             |
| New      | Trench dewatering, sustained                     | LF       | 0       | 615       | +615       | \$34                 | +\$20,910     |
| New      | Force main discharge manhole lining, 60 in.      | EA       | 0       | 1         | +1         | \$5,400              | +\$5,400      |
| New      | Nitrate feed system, skid and tank               | EA       | 0       | 1         | +1         | \$41,000             | +\$41,000     |
|          | **Subtotal, \$1,021,350 to \$1,096,349**         |          |         |           |            |                      | **+\$74,999** |

Items 12 and 13 are carried as priced. The bends are the same count and size as the base map. Timothy should confirm item 12 covers the two HDPE wall anchors and 60 ft of restrained C900 at each end. Extra depth is paid on top of item 1.

## LS4\_FM\_Plan\_and\_Profile\_90pct.pdf

[Open the file](output/LS4_FM_Plan_and_Profile_90pct.pdf) · PDF, 231 KB

```
--- page 1 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
GENERAL SHEET AND INDEX
STA 0+00 TO STA 96+40
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
AS SHOWN
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
1 OF 9
INDEX MAP   1 IN. = 400 FT
SHEET 2
SHEET 3
SHEET 4
SHEET 5
SHEET 6
SHEET 7
SHEET 8
SHEET 9
0+00
12+00
24+50
34+50
46+50
59+00
71+50
83+50
96+40
LS-4
WILLOW FORK CREEK
AV-1
SD HIGHWAY 11
AV-2
483RD AVE
TAMARACK RD
MH-117
N
OVERALL PROFILE   HORIZONTAL 1 IN. = 400 FT   VERTICAL 1 IN. = 40 FT
1280
1300
1320
1340
1360
1380
1400
0+00
10+00
20+00
30+00
40+00
50+00
60+00
70+00
80+00
90+00
AV-1, 36+00
AV-2, 70+00: HIGHEST POINT, 1397.40
WILLIAMSON RIDGE: DEEP CUT, NO VALVE
SD 11 CASING
WILLOW FORK CREEK, DRILLED
WATER MAIN, 66+50
MH-117
BENCH AT 8+00: NO VALVE
UTILITY CLEARANCE (FEET)
HOLE
STATION
UTILITY
OWNER
TOP
BOTTOM
TOP OF FM
CLEAR
REQ.
TH-01
6+20
8 IN. PVC WATER MAIN
TRI-CREEK
1331.15
1330.40
1328.50
1.90
1.5
TH-02
12+40
8 IN. STEEL GAS, HIGH PRESSURE
EAST RIVER
1327.05
1326.33
1324.10
2.23
2.0
TH-03
26+60-33+60
8 IN. PVC WATER MAIN, PARALLEL
TRI-CREEK
1325.10
1324.35
to side
11.66
10.0
TH-04
29+10
2 IN. FIBER DUCT
PRAIRIE LOOP
1331.64
1331.44
1328.60
2.84
1.0
TH-05
38+40
2 IN. PE WATER SERVICE
TRI-CREEK
1344.62
1344.42
1342.50
1.92
1.5
TH-06
42+95
BURIED TELEPHONE
PRAIRIE LOOP
1344.17
1344.07
1337.87
6.20
1.0
TH-07
55+20
8 IN. CLAY DRAIN TILE
WILLIAMSON
1365.72
1364.93
1362.05
2.88
1.0
TH-08
66+50
8 IN. PVC WATER MAIN
TRI-CREEK
1393.80
1393.05
1391.30
1.75
1.5
TH-09
67+60
UG PRIMARY 7.2 KV, 4 IN. CONDUIT
SPLIT PRAIRIE
1397.76
1397.38
1393.03
4.35
1.0
TH-10
84+30
12 IN. PVC WATER MAIN
TRI-CREEK
1377.10
1376.00
1374.25
1.75
1.5
TH-11
93+50
36 IN. RCP STORM SEWER
TOWNSHIP
1364.92
1361.25
1359.20
2.05
1.0
At TH-06 the clearance is to the top of the steel casing. The force main passes below every utility it crosses.
HORIZONTAL BENDS (STANDARD FITTINGS)
PI
STATION
OFFSET
BEND
NORTHING
EASTING
RESTRAIN
PI-1
10+20
0
22.5° RT
488442.94
2988410.07
20 FT EACH SIDE
PI-2
25+24.3
0
22.5° LT
488168.80
2989889.20
20 FT EACH SIDE
PI-3
34+94
6.0 FT LT
45° RT
488370.16
2990836.52
20 FT EACH SIDE
PI-4
46+20
0
45° LT
487755.54
2991782.95
20 FT EACH SIDE
PI-5
63+20
0
11.25° RT
488108.99
2993445.80
20 FT EACH SIDE
PI-6
74+00
0
11.25° LT
488123.13
2994525.71
20 FT EACH SIDE
PI-7
90+00
0
22.5° RT
488455.79
2996090.75
20 FT EACH SIDE
STRUCTURES AND PIPE LIMITS
STATION
ITEM
0+00
CONNECT TO EXISTING 10 IN. MJ STUB AT VALVE VAULT, CENTERLINE 1329.40
16+70 - 24+00
10 IN. HDPE DR 11 DIPS BY DIRECTIONAL DRILL, 730 LF
36+00
AV-1, SEWAGE COMBINATION AIR VALVE, 60 IN. MANHOLE
42+75 - 44+15
20 IN. O.D. STEEL CASING BY AUGER BORE, 140 LF
70+00
AV-2, SEWAGE COMBINATION AIR VALVE, LOW-PRESSURE SEAL, 60 IN. MANHOLE
96+40
CORE, CONNECT, BENCH AND LINE EXISTING MH-117
BALANCE
10 IN. C900 DR 18 PVC, OPEN CUT, 8,771 LF
GENERAL NOTES
1.
Horizontal is project ground grid, US survey feet; vertical is NAVD88, from Prairie Meridian Surveying
job 26-0418. Stations are on the surveyed 30 percent centerline on every sheet, including where the
pipe is offset from it.
2.
Elevations labeled TOP are top of pipe barrel. INV is inside invert. Barrel outside diameter is 11.1 in. for
both pipe types.
3.
Open-cut pipe: PVC, AWWA C900, DR 18, gasketed, green or marked SEWER. Drilled pipe: HDPE,
PE4710, DR 11, DIPS, butt fused; inside beads stay. Buried fittings: ductile iron, AWWA C153,
mechanical joint with restraint glands, fusion-bonded epoxy inside and out.
4.
Lay to the grades shown. No level runs. Keep the grade within 0.05 ft of the profile at utility crossings
and at AV-1 and AV-2.
5.
Minimum cover is 6.5 ft to top of barrel, ditches included. No insulation is used.
6.
Bedding is 6 in. below the barrel. In quartzite, excavate to the bottom of bedding, 36 in. wide. Between
64+50 and 68+50, and near any water main, break rock mechanically. Blasting is not allowed within 200
ft of a main.
7.
Bends are standard fittings. Restrain joints as listed. Restrain C900 for 60 ft back from each HDPE end
against pull-back.
8.
Grade breaks of 3 degrees or less are laid by deflecting joints, 1 degree at most each, centered on the
break. Keep deflected joints out of the casing.
9.
At each water main and service, center one full length of force main pipe on the crossing.
10.
Utilities are from test holes of October 27 to 30, 2026. Call for locates and expose each crossing again
before excavating.
11.
Quartzite is drawn only between borings that met it. Expect differences of 1 ft either way.
12.
Dewater where the strip below the profile says so. Discharge through a sediment filter, not into the
wetland.
13.
Test open-cut and drilled pipe together at 150 psi at the low point, 18+60. Isolate the air valves for the
test.
14.
Lay tracer wire with the pipe. On the Williamson tract bring no test station, marker or box to the surface;
carry the wire through to 46+00 and 63+40.
15.
Station structure, vault, controls, generator and pump electrical work are in the station package.
SHEET INDEX
SHEET
TITLE
STATIONS
1
GENERAL SHEET AND INDEX
2
PLAN AND PROFILE
0+00 TO 12+00
3
PLAN AND PROFILE
12+00 TO 24+50
4
PLAN AND PROFILE
24+50 TO 34+50
5
PLAN AND PROFILE
34+50 TO 46+50
6
PLAN AND PROFILE
46+50 TO 59+00
7
PLAN AND PROFILE
59+00 TO 71+50
8
PLAN AND PROFILE
71+50 TO 83+50
9
PLAN AND PROFILE
83+50 TO 96+40
DESIGN DATA
ITEM
VALUE
PUMPS, THREE IDENTICAL
NX4-245-30, 30 HP, 1,770 RPM
FIRM CAPACITY, TWO PUMPS
942 GPM (900 REQUIRED)
HIGHEST STATION FLOW, TWO PUMPS
1,073 GPM (1,150 ALLOWED)
ONE PUMP
601 TO 642 GPM
TOTAL DYNAMIC HEAD AT 900 GPM
133 FT
WORST PRESSURE WITH SURGE, HDPE
144 PSI (CLASS 200)
WORST PRESSURE WITH SURGE, C900
140 PSI (CLASS 235)
PIPE QUANTITIES
ITEM
QUANTITY
10 IN. C900 DR 18 PVC, OPEN CUT, TO 9 FT INVERT
8,771 LF
10 IN. HDPE DR 11 DIPS BY DIRECTIONAL DRILL
730 LF
20 IN. STEEL CASING, AUGER BORE, WITH CARRIER
140 LF
EXTRA DEPTH, INVERT 9 TO 11 FT
1,850 LF
EXTRA DEPTH, INVERT 11 TO 13 FT
620 LF
EXTRA DEPTH, INVERT 13 TO 15 FT
130 LF
QUARTZITE TRENCH, MECHANICAL, 36 IN. PAY WIDTH
35 CY
TRENCH DEWATERING, SUSTAINED
615 LF
AIR VALVE AND 60 IN. MANHOLE, COMPLETE
2 EA
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
10 IN. HDPE DR 11 FORCE MAIN, DRILLED
STEEL CASING
SURVEY (30 PERCENT) CENTERLINE
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
QUARTZITE SURFACE
WATER
GAS
COMMUNICATIONS
UNDERGROUND POWER
STORM SEWER
GRAVITY SEWER
DRAIN TILE
CREEK TOP OF BANK
WETLAND LIMIT
ROAD RIGHT-OF-WAY
EDGE OF PAVEMENT OR GRAVEL
PROPERTY LINE
BUILDING
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
ABBREVIATIONS
AV  AIR VALVE
BOT  BOTTOM
CL  CENTERLINE
DIPS  DUCTILE IRON PIPE SIZE
EL  ELEVATION
EX  EXISTING
FL  FLOW LINE
FM  FORCE MAIN
INV  INSIDE INVERT
LF  LINEAR FEET
LT, RT  LEFT, RIGHT, LOOKING EAST ALONG STATIONS
MH  MANHOLE
MJ  MECHANICAL JOINT
PI  POINT OF INTERSECTION
R/W  RIGHT-OF-WAY
TCRW  TRI-CREEK RURAL WATER
TH  TEST HOLE
UG  UNDERGROUND

--- page 2 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 0+00 TO STA 12+00
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
2 OF 9
0+00
1+00
2+00
3+00
4+00
5+00
6+00
7+00
8+00
9+00
10+00
11+00
12+00
MATCH LINE STA 12+00, SEE SHEET 3
WFSD / KELLER TRUST
30 FT PERM. EASEMENT
N 78°00'00" E
S 79°30'00" E
STA 0+00  CONNECT TO 10 IN. MJ
AT VALVE VAULT, CL EL 1329.40
EX LS-4 VALVE VAULT
(STATION PACKAGE)
PI-1  STA 10+20  22.5° RT BEND
N 488442.94  E 2988410.07
RESTRAIN 20 FT EACH SIDE
EX 8 IN. PVC WATER MAIN (TCRW)
STA 6+20, TH-01
B-1
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1280
1280
1290
1290
1300
1300
1310
1310
1320
1320
1330
1330
1340
1340
1350
1350
1360
1360
1370
1370
-0.22%
-2.39%
10 IN. C900 DR 18 PVC, OPEN CUT, 0+00 TO 12+00
EX 8 IN. PVC WATER MAIN (TCRW)
STA 6+20, TOP 1331.15, BOT 1330.40
1.90 FT CLEAR (1.5 REQ.)
CONNECT TO 10 IN. MJ AT VAULT WALL
STA 0+00, CL EL 1329.40
B-1, 8 FT RT
STA 0+00
TOP 1329.86
INV 1328.99
STA 11+00
TOP 1327.44
INV 1326.57
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 12+00, SEE SHEET 3
0+00
1336.40
1329.86
6.5
0+50
1336.48
1329.75
6.7
1+00
1336.68
1329.64
7.0
1+50
1336.75
1329.53
7.2
2+00
1336.80
1329.42
7.4
2+50
1337.01
1329.31
7.7
3+00
1337.16
1329.20
8.0
3+50
1337.14
1329.09
8.1
4+00
1337.27
1328.98
8.3
4+50
1337.40
1328.87
8.5
5+00
1337.60
1328.76
8.8
5+50
1337.68
1328.65
9.0
6+00
1337.94
1328.54
9.4
6+50
1338.00
1328.43
9.6
7+00
1337.86
1328.32
9.5
7+50
1338.19
1328.21
10.0
8+00
1338.20
1328.10
10.1
8+50
1338.01
1327.99
10.0
9+00
1337.75
1327.88
9.9
9+50
1337.60
1327.77
9.8
10+00
1336.81
1327.66
9.1
10+50
1335.78
1327.55
8.2
11+00
1334.80
1327.44
7.4
11+50
1333.65
1326.25
7.4
12+00
1332.11
1325.05
7.1
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
WATER
BUILDING
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.54 ft at
0+00. Minimum is 6.50 ft.
2.
The pipe falls from the vault to the creek. There is no high point at 8+00, so there is no air
valve; air returns to AV-0 in the vault.
3.
Center one full length of force main pipe on the water main at 6+20.
4.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.
5.
Verify the vault stub elevation, 1329.40 centerline, before laying.

--- page 3 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 12+00 TO STA 24+50
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
3 OF 9
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
23+00
24+00
MATCH LINE STA 12+00, SEE SHEET 2
MATCH LINE STA 24+50, SEE SHEET 4
30 FT PERM. EASEMENT
S 79°30'00" E
10 IN. HDPE DR 11 BY DIRECTIONAL DRILL
16+70 TO 24+00, 730 LF
WILLOW FORK CREEK
STA 16+70  C900 TO HDPE TRANSITION
WALL ANCHOR; RESTRAIN C900 60 FT WEST
STA 24+00  HDPE TO C900 TRANSITION
WALL ANCHOR; RESTRAIN C900 60 FT EAST
EX 8 IN. STEEL GAS, HIGH PRESSURE
STA 12+40, TH-02
WEST TIE-IN PIT, 16+60 TO 17+00
EAST TIE-IN PIT, 23+70 TO 24+10
B-2
B-3
B-4
WETLAND LIMIT, STA 17+10
WETLAND LIMIT, STA 23+60
FLOODPLAIN LIMIT, STA 15+50
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1260
1260
1270
1270
1280
1280
1290
1290
1300
1300
1310
1310
1320
1320
1330
1330
1340
1340
1350
1350
-2.39%
-3.60%
-2.07%
+0.30%
+2.00%
10 IN. C900 DR 18 PVC, OPEN CUT, 12+00 TO 16+70
10 IN. HDPE DR 11 DIPS, DIRECTIONAL DRILL, 730 LF
C900
FLOODPLAIN, 15+50 TO 24+50: NO SURFACE STRUCTURES
WETLAND, 17+10 TO 23+60: NO OPEN CUT, PITS OR EQUIPMENT
DEWATER
DEWATER
EX 8 IN. STEEL GAS, HIGH PRESSURE
STA 12+40, TOP 1327.05, BOT 1326.33
2.23 FT CLEAR (2.0 REQ.)
DRILL ENTRY AT GROUND, STA 16+31
8.3 DEG
WILLOW FORK CREEK THALWEG 1307.40
STA 20+80, TOP OF PIPE 11.1 FT BELOW
DRILL EXIT AT GROUND, STA 24+38
8.3 DEG
B-2, 6 FT LT
B-3, 12 FT RT
B-4, 12 FT LT
STA 12+40
TOP 1324.10
INV 1323.23
STA 15+40
TOP 1313.30
INV 1312.43
BEGIN CURVE, R = 200 FT
STA 16+72.6, TOP 1310.56
END CURVE, R = 200 FT
STA 16+97.3, TOP 1308.50
BEGIN CURVE, R = 1,100 FT
STA 17+06.3, TOP 1307.19
END CURVE, R = 1,100 FT
STA 18+68.6, TOP 1295.64
BEGIN CURVE, R = 1,100 FT
STA 22+14.2, TOP 1296.67
END CURVE, R = 1,100 FT
STA 23+69.0, TOP 1308.07
BEGIN CURVE, R = 200 FT
STA 23+72.7, TOP 1308.61
END CURVE, R = 200 FT
STA 23+97.4, TOP 1310.65
PERMIT LINE, EL 1297.40, 10 FT BELOW
THALWEG, TOP OF BANK TO TOP OF BANK
QUARTZITE SURFACE, STRAIGHT LINE
BETWEEN BORINGS, ±1 FT
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 12+00, SEE SHEET 2
MATCH LINE STA 24+50, SEE SHEET 4
12+00
1332.11
1325.05
7.1
12+50
1330.75
1323.74
7.0
13+00
1329.01
1321.94
7.1
13+50
1327.40
1320.14
7.3
14+00
1325.50
1318.34
7.2
14+50
1323.75
1316.54
7.2
15+00
1321.77
1314.74
7.0
15+50
1320.00
1313.09
6.9
16+00
1318.90
1312.06
6.8
16+50
1317.60
1311.02
6.6
17+00
1317.42
1308.11
9.3
17+50
1317.01
1301.70
15.3
18+00
1316.89
1297.58
19.3
18+50
1316.57
1295.74
20.8
19+00
1316.40
1295.74
20.7
19+50
1316.04
1295.88
20.2
20+00
1315.49
1296.03
19.5
20+50
1314.52
1296.18
18.3
21+00
1311.66
1296.33
15.3
21+50
1314.92
1296.48
18.4
22+00
1316.00
1296.63
19.4
22+50
1316.27
1297.36
18.9
23+00
1316.83
1300.27
16.6
23+50
1316.96
1305.49
11.5
24+00
1317.40
1310.70
6.7
24+50
1318.30
1311.70
6.6
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
10 IN. HDPE DR 11 FORCE MAIN, DRILLED
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
QUARTZITE SURFACE
GAS
CREEK TOP OF BANK
WETLAND LIMIT
PROPERTY LINE
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.58 ft at
16+50. Minimum is 6.50 ft.
2.
Gas at 12+40: hand dig within 3 ft, East River Pipeline inspector present. Force main
passes below.
3.
Drill from the west, entering at 16+31, and pull the string from the east. Both angles suit
either direction.
4.
Keep the bottom of the bore 5 ft above quartzite. Computed least is 8.0 ft for a 16.6 in.
bore.
5.
No excavation, pits, stockpiles or equipment between 17+10 and 23+60. Spoil leaves the
floodplain within 14 days.
6.
File the frac-out plan 30 days before drilling.
7.
Survey the pilot hole at each rod.
8.
Cold-bend the HDPE in each tie-in pit to a 200 ft radius or flatter. No bend is needed.

--- page 4 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 24+50 TO STA 34+50
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
4 OF 9
25+00
26+00
27+00
28+00
29+00
30+00
31+00
32+00
33+00
34+00
MATCH LINE STA 24+50, SEE SHEET 3
MATCH LINE STA 34+50, SEE SHEET 5
OAKES FAMILY LLC
30 FT PERM. EASEMENT
S 79°30'00" E
N 78°00'00" E
FORCE MAIN 6.0 FT LT OF SURVEY CL, PI-2 TO PI-3
11.7 FT CLEAR OF WATER MAIN, 9.0 FT INSIDE EASEMENT
PI-2  STA 25+24.3  22.5° LT BEND
N 488168.80  E 2989889.20
RESTRAIN 20 FT EACH SIDE
EX 2 IN. FIBER DUCT
STA 29+10, TH-04
EX 8 IN. PVC WATER MAIN (TCRW), PARALLEL
6.5 FT RT OF SURVEY CL, 26+60 TO 33+60 (TH-03)
SURVEY (30 PERCENT) CENTERLINE
B-5
B-6
FLOODPLAIN LIMIT, STA 24+50
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1280
1280
1290
1290
1300
1300
1310
1310
1320
1320
1330
1330
1340
1340
1350
1350
1360
1360
1370
1370
+2.00%
+3.40%
+4.03%
+3.10%
+1.45%
10 IN. C900 DR 18 PVC, OPEN CUT, 24+50 TO 34+50
DEWATER, 24+00 TO 25+97
EX 2 IN. FIBER DUCT
STA 29+10, TOP 1331.64, BOT 1331.44
2.84 FT CLEAR (1.0 REQ.)
EX 8 IN. PVC WATER MAIN, PARALLEL, TOP 1325.10
STA 28+15 (TH-03), 11.7 FT CLEAR TO SIDE (10.0 REQ.)
B-5, 11 FT LT
B-6, 10 FT LT
STA 25+00
TOP 1312.70
INV 1311.83
STA 26+00
TOP 1316.10
INV 1315.23
STA 32+00
TOP 1340.30
INV 1339.43
STA 34+00
TOP 1346.50
INV 1345.63
QUARTZITE SURFACE, STRAIGHT LINE
BETWEEN BORINGS, ±1 FT
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 24+50, SEE SHEET 3
MATCH LINE STA 34+50, SEE SHEET 5
24+50
1318.30
1311.70
6.6
25+00
1319.78
1312.70
7.1
25+50
1321.31
1314.40
6.9
26+00
1322.80
1316.10
6.7
26+50
1324.74
1318.12
6.6
27+00
1326.78
1320.13
6.6
27+50
1329.09
1322.15
6.9
28+00
1331.00
1324.17
6.8
28+50
1333.05
1326.18
6.9
29+00
1335.13
1328.20
6.9
29+50
1337.20
1330.22
7.0
30+00
1339.40
1332.23
7.2
30+50
1341.34
1334.25
7.1
31+00
1343.15
1336.27
6.9
31+50
1345.07
1338.28
6.8
32+00
1347.00
1340.30
6.7
32+50
1348.61
1341.85
6.8
33+00
1350.08
1343.40
6.7
33+50
1351.67
1344.95
6.7
34+00
1353.20
1346.50
6.7
34+50
1353.86
1347.22
6.6
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
SURVEY (30 PERCENT) CENTERLINE
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
QUARTZITE SURFACE
WATER
COMMUNICATIONS
PROPERTY LINE
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.60 ft at
24+50. Minimum is 6.50 ft.
2.
The survey centerline is dashed. The pipe is moved 6.0 ft left from PI-2 to PI-3 for 10 ft of
side clearance to the parallel Tri-Creek main.
3.
The parallel main was exposed at one point only. Pothole it at 27+00, 30+00 and 33+00
before trenching. Move the pipe left if needed, but not beyond 7.0 ft.
4.
Stationing stays on the survey centerline. The pipe is 1.3 ft longer.
5.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.

--- page 5 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 34+50 TO STA 46+50
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
5 OF 9
35+00
36+00
37+00
38+00
39+00
40+00
41+00
42+00
43+00
44+00
45+00
46+00
MATCH LINE STA 34+50, SEE SHEET 4
MATCH LINE STA 46+50, SEE SHEET 6
A
30 FT PERM. EASEMENT
S 57°00'00" E
AV-1  STA 36+00
SEWAGE COMBINATION AIR VALVE
IN 60 IN. PRECAST MANHOLE
20 IN. O.D. STEEL CASING BY AUGER BORE
42+75 TO 44+15, 140 LF
PI-3  STA 34+94, 6.0 FT LT  45° RT BEND
N 488370.16  E 2990836.52
RESTRAIN 20 FT EACH SIDE
PI-4  STA 46+20  45° LT BEND
N 487755.54  E 2991782.95
RESTRAIN 20 FT EACH SIDE
EX 2 IN. PE WATER SERVICE (TCRW)
STA 38+40, TH-05
EX BURIED TELEPHONE
STA 42+95, TH-06
BORE PIT, 42+35 TO 42+75
RECEIVING PIT, 44+15 TO 44+35
B-7
B-8
B-9
SD HIGHWAY 11, ASPHALT
R/W, 42+70
R/W, 44+20
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1300
1300
1310
1310
1320
1320
1330
1330
1340
1340
1350
1350
1360
1360
1370
1370
1380
1380
1390
1390
+1.45%
-2.88%
-1.22%
+0.32%
+5.32%
10 IN. C900 DR 18 PVC, OPEN CUT, 34+50 TO 42+75
C900 IN CASING
10 IN. C900 DR 18 PVC, OPEN CUT, 44+15 TO 46+50
SD 11 R/W: NO STRUCT.
WILLIAMSON, FROM 46+20
DEWATER
DEWATER
AV-1  STA 36+00, RIM 1356.4
SEWAGE COMB. AIR VALVE, PLUG VALVE
60 IN. MANHOLE, INSULATED COVER
EX 2 IN. PE WATER SERVICE (TCRW)
STA 38+40, TOP 1344.62, BOT 1344.42
1.92 FT CLEAR (1.5 REQ.)
EX BURIED TELEPHONE
STA 42+95, TOP 1344.17, BOT 1344.07
6.20 FT CLEAR TO CASING (1.0 REQ.)
SD 11 W DITCH FL 1344.20, STA 42+85
COVER 6.73 FT; CASING 6.36 FT BELOW FL
SD 11 E DITCH FL 1344.60, STA 44+05
COVER 6.75 FT; CASING 6.38 FT BELOW FL
B-7, 8 FT LT
B-8, 9 FT RT
B-9, 20 FT LT
SD HIGHWAY 11 CL, STA 43+45
STA 36+00
TOP 1349.40
INV 1348.53
STA 38+40
TOP 1342.50
INV 1341.63
STA 42+60
TOP 1337.39
INV 1336.52
STA 44+35
TOP 1337.95
INV 1337.08
20 IN. O.D. STEEL CASING, AUGER BORE
42+75 TO 44+15, 140 LF
CARRIER RESTRAINED, ON SPACERS
QUARTZITE SURFACE, STRAIGHT LINE
BETWEEN BORINGS, ±1 FT
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 34+50, SEE SHEET 4
MATCH LINE STA 46+50, SEE SHEET 6
34+50
1353.86
1347.22
6.6
35+00
1354.86
1347.95
6.9
35+50
1355.60
1348.68
6.9
36+00
1356.00
1349.40
6.6
36+50
1355.71
1347.96
7.7
37+00
1354.78
1346.53
8.3
37+50
1353.26
1345.09
8.2
38+00
1352.10
1343.65
8.4
38+50
1350.65
1342.38
8.3
39+00
1349.49
1341.77
7.7
39+50
1348.00
1341.16
6.8
40+00
1347.25
1340.55
6.7
40+50
1346.71
1339.95
6.8
41+00
1346.00
1339.34
6.7
41+50
1346.04
1338.73
7.3
42+00
1346.20
1338.12
8.1
42+50
1346.63
1337.51
9.1
43+00
1348.05
1337.52
10.5
43+50
1351.35
1337.68
13.7
44+00
1345.83
1337.84
8.0
44+50
1348.61
1338.75
9.9
45+00
1350.36
1341.40
9.0
45+50
1351.88
1344.06
7.8
46+00
1353.50
1346.72
6.8
46+50
1356.21
1349.38
6.8
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
STEEL CASING
SURVEY (30 PERCENT) CENTERLINE
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
QUARTZITE SURFACE
WATER
COMMUNICATIONS
ROAD RIGHT-OF-WAY
EDGE OF PAVEMENT OR GRAVEL
PROPERTY LINE
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.60 ft at
36+00. Minimum is 6.50 ft.
2.
AV-1 is at a true high point. The low point at 42+60 is set by the SD 11 ditches and cannot
be raised.
3.
Cover over the carrier at the ditches (6.5 ft) governs over the permit depth for the casing (5
ft).
4.
Expose the telephone at 42+95 before boring. Close pits and restore shoulders before
November 1.
5.
No structure inside the right-of-way, 42+70 to 44+20.
6.
Water service at 38+40 is live. Center a full pipe length on it.
7.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.

--- page 6 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 46+50 TO STA 59+00
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
6 OF 9
47+00
48+00
49+00
50+00
51+00
52+00
53+00
54+00
55+00
56+00
57+00
58+00
59+00
MATCH LINE STA 46+50, SEE SHEET 5
MATCH LINE STA 59+00, SEE SHEET 7
MIGUEL WILLIAMSON, CULTIVATED
EASEMENT 46+20 TO 63+00
30 FT PERM. EASEMENT
N 78°00'00" E
EX 8 IN. CLAY DRAIN TILE
STA 55+20, TH-07
B-10
B-11
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1310
1310
1320
1320
1330
1330
1340
1340
1350
1350
1360
1360
1370
1370
1380
1380
1390
1390
1400
1400
+5.32%
+3.50%
+0.19%
+1.67%
+3.27%
10 IN. C900 DR 18 PVC, OPEN CUT, 46+50 TO 59+00
WILLIAMSON, 46+20 TO 63+00: NO STRUCTURE AT OR WITHIN 4 FT OF THE SURFACE
TRENCH OVER 12 FT, 50+26 TO 53+54, 14.0 FT AT DEEPEST
EX 8 IN. CLAY DRAIN TILE
STA 55+20, TOP 1365.72, BOT 1364.93
2.88 FT CLEAR (1.0 REQ.)
B-10, 10 FT RT
B-11, 10 FT LT
STA 48+00
TOP 1357.35
INV 1356.48
STA 49+00
TOP 1360.85
INV 1359.98
STA 57+00
TOP 1362.40
INV 1361.53
STA 58+50
TOP 1364.90
INV 1364.03
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 46+50, SEE SHEET 5
MATCH LINE STA 59+00, SEE SHEET 7
46+50
1356.21
1349.38
6.8
47+00
1358.66
1352.03
6.6
47+50
1361.27
1354.69
6.6
48+00
1364.00
1357.35
6.7
48+50
1365.68
1359.10
6.6
49+00
1367.61
1360.85
6.8
49+50
1369.48
1360.95
8.5
50+00
1371.20
1361.04
10.2
50+50
1372.09
1361.14
10.9
51+00
1373.16
1361.24
11.9
51+50
1373.85
1361.33
12.5
52+00
1374.00
1361.43
12.6
52+50
1373.58
1361.53
12.1
53+00
1373.20
1361.62
11.6
53+50
1372.35
1361.72
10.6
54+00
1371.84
1361.82
10.0
54+50
1371.04
1361.92
9.1
55+00
1370.20
1362.01
8.2
55+50
1370.01
1362.11
7.9
56+00
1369.57
1362.21
7.4
56+50
1369.25
1362.30
6.9
57+00
1369.00
1362.40
6.6
57+50
1369.79
1363.23
6.6
58+00
1370.79
1364.07
6.7
58+50
1371.60
1364.90
6.7
59+00
1373.16
1366.53
6.6
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
DRAIN TILE
PROPERTY LINE
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.56 ft at
57+50. Minimum is 6.50 ft.
2.
No manhole, valve box, vent, marker post or other structure on the Williamson tract, at the
surface or within 4 ft below it.
3.
The pipe rises all the way through the ridge at 52+00, so no air valve is needed there. This
is the reason for the deep trench.
4.
Trench is deeper than 12 ft from 50+26 to 53+54 (14.0 ft at most, to bottom of bedding).
5.
Support the clay tile at 55+20. Replace any broken section with rigid pipe on firm bearing.
6.
Strip 12 in. of topsoil, store it apart and put it back last. No construction traffic April 20 to
July 1, or after November 1, without written consent.
7.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.

--- page 7 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 59+00 TO STA 71+50
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
7 OF 9
59+00
60+00
61+00
62+00
63+00
64+00
65+00
66+00
67+00
68+00
69+00
70+00
71+00
MATCH LINE STA 59+00, SEE SHEET 6
MATCH LINE STA 71+50, SEE SHEET 8
A
WILLIAMSON
JORGENSEN
30 FT PERM. EASEMENT
N 78°00'00" E
N 89°15'00" E
AV-2  STA 70+00
SEWAGE COMBINATION AIR VALVE
IN 60 IN. PRECAST MANHOLE
PI-5  STA 63+20  11.25° RT BEND
N 488108.99  E 2993445.80
RESTRAIN 20 FT EACH SIDE
EX 8 IN. PVC WATER MAIN (TCRW)
STA 66+50, TH-08
EX UG PRIMARY 7.2 KV, 4 IN. CONDUIT
STA 67+60, TH-09
B-12
B-13
B-14
483RD AVE, GRAVEL
R/W, 66+77
R/W, 67+43
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1340
1340
1350
1350
1360
1360
1370
1370
1380
1380
1390
1390
1400
1400
1410
1410
1420
1420
1430
1430
+3.27%
+3.94%
+1.20%
+0.67%
+5.67%
+1.05%
-1.00%
10 IN. C900 DR 18 PVC, OPEN CUT, 59+00 TO 71+50
WILLIAMSON, 46+20 TO 63+00: NO STRUCTURE AT OR WITHIN 4 FT OF THE SURFACE
483RD R/W
QUARTZITE TRENCH, 66+00 TO 67+89, BREAKER ONLY
EX 8 IN. PVC WATER MAIN (TCRW)
STA 66+50, TOP 1393.80, BOT 1393.05
1.75 FT CLEAR (1.5 REQ.)
EX UG PRIMARY 7.2 KV, 4 IN. CONDUIT
STA 67+60, TOP 1397.76, BOT 1397.38
4.35 FT CLEAR (1.0 REQ.)
AV-2  STA 70+00, RIM 1404.4
SEWAGE COMB. AIR VALVE, PLUG VALVE
60 IN. MANHOLE, INSULATED COVER
483RD AVE W DITCH FL 1398.60
STA 66+85, COVER 7.07 FT
483RD AVE E DITCH FL 1398.70
STA 67+35, COVER 6.83 FT
B-12, 8 FT RT
B-13, 14 FT LT
B-14, 9 FT RT
STA 60+00
TOP 1369.80
INV 1368.93
STA 65+00
TOP 1389.50
INV 1388.63
STA 66+50
TOP 1391.30
INV 1390.43
STA 67+40
TOP 1391.90
INV 1391.03
STA 68+00
TOP 1395.30
INV 1394.43
STA 70+00
TOP 1397.40
INV 1396.53
QUARTZITE SURFACE, STRAIGHT LINE
BETWEEN BORINGS, ±1 FT
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 59+00, SEE SHEET 6
MATCH LINE STA 71+50, SEE SHEET 8
59+00
1373.16
1366.53
6.6
59+50
1375.02
1368.17
6.9
60+00
1376.60
1369.80
6.8
60+50
1378.54
1371.77
6.8
61+00
1380.76
1373.74
7.0
61+50
1382.84
1375.71
7.1
62+00
1384.72
1377.68
7.0
62+50
1386.68
1379.65
7.0
63+00
1388.80
1381.62
7.2
63+50
1390.66
1383.59
7.1
64+00
1392.52
1385.56
7.0
64+50
1394.44
1387.53
6.9
65+00
1396.20
1389.50
6.7
65+50
1397.60
1390.10
7.5
66+00
1399.11
1390.70
8.4
66+50
1400.40
1391.30
9.1
67+00
1401.84
1391.63
10.2
67+50
1401.20
1392.47
8.7
68+00
1401.99
1395.30
6.7
68+50
1402.80
1395.83
7.0
69+00
1403.16
1396.35
6.8
69+50
1403.61
1396.88
6.7
70+00
1404.00
1397.40
6.6
70+50
1403.66
1396.90
6.8
71+00
1403.51
1396.40
7.1
71+50
1403.35
1395.90
7.4
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
QUARTZITE SURFACE
WATER
UNDERGROUND POWER
ROAD RIGHT-OF-WAY
EDGE OF PAVEMENT OR GRAVEL
PROPERTY LINE
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.60 ft at
70+00. Minimum is 6.50 ft.
2.
Water main at 66+50 feeds 41 services with no loop. Support it at 10 ft at most. Cross it
outside May 15 to September 15.
3.
Rock is broken out mechanically. No blasting within 200 ft of any water main.
4.
Center one full length of force main pipe on the water main. Center the rock trench on the
survey line and over-excavate to the bottom of bedding.
5.
AV-2 is the highest point on the line and controls the pumps. Use a low-pressure seal; the
valve sees almost no line pressure.
6.
Power at 67+60: ask for the outage 10 days ahead.
7.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.

--- page 8 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 71+50 TO STA 83+50
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
8 OF 9
72+00
73+00
74+00
75+00
76+00
77+00
78+00
79+00
80+00
81+00
82+00
83+00
MATCH LINE STA 71+50, SEE SHEET 7
MATCH LINE STA 83+50, SEE SHEET 9
JORGENSEN
OUTLOT B, TAMARACK RIDGE
30 FT PERM. EASEMENT
N 89°15'00" E
N 78°00'00" E
PI-6  STA 74+00  11.25° LT BEND
N 488123.13  E 2994525.71
RESTRAIN 20 FT EACH SIDE
B-15
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1340
1340
1350
1350
1360
1360
1370
1370
1380
1380
1390
1390
1400
1400
1410
1410
1420
1420
1430
1430
-1.00%
-1.57%
-3.42%
10 IN. C900 DR 18 PVC, OPEN CUT, 71+50 TO 83+50
B-15, 9 FT LT
STA 73+00
TOP 1394.40
INV 1393.53
STA 83+00
TOP 1378.70
INV 1377.83
QUARTZITE SURFACE, STRAIGHT LINE
BETWEEN BORINGS, ±1 FT
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 71+50, SEE SHEET 7
MATCH LINE STA 83+50, SEE SHEET 9
71+50
1403.35
1395.90
7.4
72+00
1403.00
1395.40
7.6
72+50
1402.36
1394.90
7.5
73+00
1401.85
1394.40
7.4
73+50
1401.20
1393.62
7.6
74+00
1400.57
1392.83
7.7
74+50
1399.70
1392.05
7.7
75+00
1399.01
1391.26
7.8
75+50
1398.30
1390.48
7.8
76+00
1397.40
1389.69
7.7
76+50
1396.64
1388.90
7.7
77+00
1395.90
1388.12
7.8
77+50
1394.99
1387.34
7.7
78+00
1394.13
1386.55
7.6
78+50
1393.52
1385.77
7.8
79+00
1392.53
1384.98
7.5
79+50
1391.78
1384.20
7.6
80+00
1391.00
1383.41
7.6
80+50
1390.24
1382.62
7.6
81+00
1389.27
1381.84
7.4
81+50
1388.46
1381.06
7.4
82+00
1387.68
1380.27
7.4
82+50
1386.72
1379.49
7.2
83+00
1385.80
1378.70
7.1
83+50
1384.91
1376.99
7.9
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
QUARTZITE SURFACE
PROPERTY LINE
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 7.10 ft at
83+00. Minimum is 6.50 ft.
2.
Below AV-2 the pipe runs part full and drains to MH-117 after each pump cycle. Do not
flatten any grade on this sheet.
3.
Rock was met at B-15, 12.6 ft down, below the trench.
4.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.

--- page 9 of 9 ---
WILLOW FORK SANITARY DISTRICT
MINNEHAHA COUNTY, SOUTH DAKOTA
LIFT STATION 4 FORCE MAIN
CONTRACT WFSD 2026-02, PROGRESSIVE DESIGN-BUILD
PLAN AND PROFILE
STA 83+50 TO STA 96+40
DESIGN-BUILDER
QUARRY LINE UNDERGROUND, INC.
DESIGNED
R. RICHARDS
CHECKED
DATE
DECEMBER 18, 2026
SCALE
HORIZ. 1 IN. = 50 FT; VERT. 1 IN. = 10 FT
DATUM
NAVD88; PROJECT GROUND GRID, US SURVEY FT
PRELIMINARY
90 PERCENT SUBMITTAL
NOT FOR CONSTRUCTION UNTIL SEALED
SHEET
9 OF 9
84+00
85+00
86+00
87+00
88+00
89+00
90+00
91+00
92+00
93+00
94+00
95+00
96+00
MATCH LINE STA 83+50, SEE SHEET 8
30 FT PERM. EASEMENT
N 78°00'00" E
S 79°30'00" E
EX MH-117  STA 96+40
RIM 1367.50, FLOW LINE 1354.20
CORE, CONNECT, BENCH AND LINE
FM CENTERLINE IN 1355.40
PI-7  STA 90+00  22.5° RT BEND
N 488455.79  E 2996090.75
RESTRAIN 20 FT EACH SIDE
EX 12 IN. PVC WATER MAIN (TCRW)
STA 84+30, TH-10
EX 36 IN. RCP STORM SEWER
STA 93+50, TH-11
TAMARACK ROAD
CURB AND GUTTER
B-16
B-17
R/W, 84+37
R/W, 85+03
LINDEN PLACE
R/W, 93+50
R/W, 94+10
N
PLAN   1 IN. = 50 FT
0
50
100
150
200 FT
1320
1320
1330
1330
1340
1340
1350
1350
1360
1360
1370
1370
1380
1380
1390
1390
1400
1400
1410
1410
-3.42%
-1.18%
-2.37%
-1.15%
10 IN. C900 DR 18 PVC, OPEN CUT, 83+50 TO 96+40
TRENCH OVER 12 FT, 93+34 TO 96+40
DEWATER, 95+21 TO MH-117
EX 12 IN. PVC WATER MAIN (TCRW)
STA 84+30, TOP 1377.10, BOT 1376.00
1.75 FT CLEAR (1.5 REQ.)
EX 36 IN. RCP STORM SEWER
STA 93+50, TOP 1364.92, BOT 1361.25
2.05 FT CLEAR (1.0 REQ.)
EX MH-117, 60 IN., RIM 1367.50
FLOW LINE 1354.20, FM INVERT IN 1354.99
CORE, CONNECT, BENCH AND LINE
B-16, 10 FT RT
TAMARACK ROAD CL, STA 84+70
LINDEN PLACE CL, STA 93+80
B-17, 9 FT LT
STA 84+30
TOP 1374.25
INV 1373.38
STA 90+00
TOP 1367.50
INV 1366.63
STA 93+50
TOP 1359.20
INV 1358.33
STA 96+40
TOP 1355.86
INV 1354.99
EXISTING GROUND AT SURVEY CL
MATCH LINE STA 83+50, SEE SHEET 8
83+50
1384.91
1376.99
7.9
84+00
1384.02
1375.28
8.7
84+50
1383.39
1374.01
9.4
85+00
1382.33
1373.42
8.9
85+50
1381.59
1372.83
8.8
86+00
1380.66
1372.24
8.4
86+50
1379.90
1371.64
8.3
87+00
1379.06
1371.05
8.0
87+50
1378.07
1370.46
7.6
88+00
1377.20
1369.87
7.3
88+50
1376.39
1369.28
7.1
89+00
1375.67
1368.68
7.0
89+50
1375.12
1368.09
7.0
90+00
1374.24
1367.50
6.7
90+50
1373.48
1366.31
7.2
91+00
1372.76
1365.13
7.6
91+50
1372.17
1363.94
8.2
92+00
1371.40
1362.76
8.6
92+50
1370.81
1361.57
9.2
93+00
1370.46
1360.39
10.1
93+50
1370.00
1359.20
10.8
94+00
1369.73
1358.62
11.1
94+50
1369.13
1358.05
11.1
95+00
1368.80
1357.47
11.3
95+50
1368.39
1356.90
11.5
96+00
1367.96
1356.32
11.6
96+40
1367.50
1355.86
11.6
STA
GRD
TOP
CVR
PROFILE   HORIZONTAL 1 IN. = 50 FT   VERTICAL 1 IN. = 10 FT
GRD = existing ground.  TOP = top of barrel.  CVR = cover, ft.  INV = inside invert.  Grades are west to east.
LEGEND
10 IN. C900 DR 18 PVC FORCE MAIN
PERMANENT EASEMENT
EXISTING GROUND (PROFILE)
WATER
STORM SEWER
ROAD RIGHT-OF-WAY
EDGE OF PAVEMENT OR GRAVEL
BUILDING
GRAVITY SEWER
BORING (CG-26-331)
UTILITY CROSSING / TEST HOLE (26-0418)
SHEET NOTES
1.
Cover is measured to the surveyed centerline shots. Least cover on this sheet is 6.74 ft at
90+00. Minimum is 6.50 ft.
2.
Water main at 84+30 is a transmission main. Center one full pipe length on it.
3.
Storm sewer at 93+50: clearance is over 24 in., so flowable fill is not needed.
4.
Trench is deeper than 12 ft from 93+34 to MH-117 (13.1 ft at the manhole), because the
storm sewer and the trunk are there.
5.
Core MH-117, seal with a flexible boot, bench to the trunk flow line and line the manhole.
6.
The 15 in. trunk was not exposed. Confirm the flow line before coring.
7.
Grade breaks are laid by deflecting joints, 1 degree at most each, centered on the break.
No vertical fittings are used.
```
