# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E-2631\_LSC\_solar\_calculations.xlsx

[Open the file](output/E-2631_LSC_solar_calculations.xlsx) · Excel workbook, 8.6 MB

**Sheet: Summary**

| E-2631 LSC solar process hot water: calculation summary |   |   |   |
|---|---|---|---|
| Live links, except where marked as code. Change the blue cells on Inputs and Layout and watch it move. |   |   |   |
| Savings |   |   |   |
| Item | Value | Unit | Note |
| Gas saved at the WH-1 meter | 10749.2 | therms/yr | Live hourly model. Reported as about 10,700 |
| Share of hot water gas with the new HX-2 bundle | 0.1629 |   | The honest measure for R2 |
| Share of FY26 hot water gas | 0.1196 |   | Before the bundle |
| Code model check | 10878 | therms/yr | 10-minute steps |
| Hot water gas, FY26 trend | 89902.3 | therms/yr |   |
| Hot water gas with new bundle, before solar | 65966 | therms/yr |   |
| 50% target would need | 32983 | therms/yr |   |
| Ceiling for any preheat system at 140 °F | 0.4804 |   | WH-1 inlet limit |
| Summer: June to September share | 0.2364 |   |   |
| Winter: December to February share | 0.0694 |   |   |
| System |   |   |   |
| Item | Value | Unit | Note |
| Collectors, Corvane CD-21 | 80 | modules | 16 strings of 5, facing south, 30° |
| Gross area | 4253.93 | ft² |   |
| Roof load | 2.7494 | psf | Limit 3.0 |
| Operating weight per module | 234.272 | lb |   |
| Storage | 16000 | gal | 2 x T-85 |
| P-1 solar loop | 53 gpm at 52 ft |   | High speed; normal flow 42 gpm |
| P-2 tank side | 49 gpm at 24 ft |   |   |
| P-3 tanks to WH-1 | 110 gpm at 65 ft |   |   |
| HX-3 | 820 | MBH | UA on HX\_Tanks\_Tie-in |
| Field mains | 2-1/2 in |   | Fixed by 12 lb/ft in Zones 2 and 3 |
| ET-1 | 422 | gal | Needs 303 |
| CT-1 / SC-1 | 119 gal / 120 ft |   |   |
| RV-1 | 75 | psig |   |
| Cold fill | 27 | psig | At the mechanical room |
| Glycol in the loop | 396.166 | gal | 40% propylene |
| Weekends |   |   |   |
| Item | Value | Unit | Note |
| Hottest tank water, ordinary weekend, typical year | 183.412 | °F | Limit 190 |
| Same, worst-case test | 183.6 | °F | Limit 190. Pasted from code |
| Ordinary weekend hours shut down, year plus worst-case test | 0 | h | Must be 0. The worst-case part is pasted from code |
| Holiday closures that boil, typical year | 3 | days | 1 to 3 depending on how the weather falls |
| Night cooling would lower the tanks by | 3.3128 | °F per night | The controls e-mail expects 30 |

**Sheet: OPR\_Check**

| Check against the Owner's Project Requirements, rev 2 |   |   |   |   |
|---|---|---|---|---|
| Live values where a number is quoted |   |   |   |   |
| Req. | Requirement | Result | Status | How |
| R1 | Preheat between HX-2 and WH-1. WH-1 carries full load without sun | Inlet held at 135 °F | Met | TV-1 falls back to HX-2 water on any fault. WH-1 unchanged |
| R2 | Displace 50% of hot water gas | 0.1629 | NOT MET | Not reachable: the 140 °F inlet limit caps any preheat at the figure on Baseline row 28, and the weekend limit caps the field at 80 modules |
| R3 | Evacuated tubes, one product | CD-21 | Met | Collector |
| R4 | Inside Zone 1 and R-102 clearances | 2.7494 | Met | psf against 3.0. Layout column L |
| R5 | No boiling in an ordinary clear summer weekend | 183.6 | Met | °F, worst case, against 190. Holiday Monday closures do boil, safely |
| R6 | No fans on the roof or in the yard | 0 fans | Met | SC-1 is natural draft |
| R7 | No hot water or glycol to sewer | 0 gal | Met | No dump valve. Relief goes to GT-1 |
| R8 | Unattended, restarts by itself | 1.3926 | Met | ET-1 size over need. Field refills after sunset and the panel releases P-1 in the morning |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = input. Black = formula. Grey = result pasted from the 10-minute code model (see Method). |   |   |   |
| 1 Site and plant |   |   |   |
| Item | Value | Unit | Source or reason |
| Latitude | 38.51 | deg N | SAC\_typical\_year\_v3 header |
| Longitude | -121.4 | deg E | same |
| Time zone meridian | -120 | deg | Weather file is Pacific Standard Time all year |
| Roof reflectance | 0.2 |   | Weather file header |
| Hot water setpoint | 162 | °F | TIC-101, DC-450 manual 4.4 |
| Water weight for metered flow | 8.33 | lb/gal |   |
| HX-2 fresh side in (guarantee) | 65 | °F | J. Carpenter e-mail, July 22 |
| HX-2 fresh side out (guarantee) | 113 | °F | same |
| HX-2 wastewater in (guarantee) | 125 | °F | same |
| HX-2 effectiveness with the new bundle | 0.8 |   | On the fresh side. FY26 trend shows no change with flow, so held constant. Overwrite to test a fouled bundle |
| Mixed water setpoint at WH-1 inlet (TV-1) | 135 | °F | Limit is 140 °F (DC-450 manual 4.3). 5 °F kept for control error |
| WH-1 inlet limit | 140 | °F | DC-450 manual 4.3 |
| 2 WH-1 efficiency, table 4-2 |   |   |   |
| Inlet °F | Efficiency |   |   |
| 60 | 0.976 |   |   |
| 70 | 0.969 |   |   |
| 80 | 0.96 |   |   |
| 90 | 0.949 |   |   |
| 100 | 0.934 |   |   |
| 110 | 0.914 |   |   |
| 120 | 0.888 |   |   |
| 130 | 0.852 |   |   |
| 140 | 0.802 |   |   |
| 3 Collector, Corvane CD-21 (selected) |   |   |   |
| Item | Value | Unit | Source or reason |
| Reference area for the coefficients | 4.94 | m² gross | PM-CD21-US sec. 2: coefficients are on GROSS area |
| eta0 | 0.585 |   | sec. 2 |
| a1 | 0.68 | W/m²K | sec. 2 |
| a2 | 0.0045 | W/m²K² | sec. 2 |
| K diffuse | 0.93 |   | sec. 2 |
| Module length up the slope | 2.03 | m | sec. 1 |
| Module width | 2.435 | m | sec. 1 |
| Module spacing along the row | 2.48 | m | sec. 1 |
| Dry weight | 78 | kg | sec. 1 |
| Frame CF-30 weight | 24 | kg | sec. 6, 20° to 35° |
| Fluid content | 4.1 | L | sec. 1 |
| Slope | 30 | deg | Best year on Options; within 35° structural limit |
| Row pitch | 12 | ft | Structural minimum is on Structure. 12 ft also gives a 6 ft aisle |
| Modules per string | 5 |   | Maker's limit 6. Five fits the bays between smoke vents, RTUs and the dryer exhaust clearance |
| Strings | 16 |   | See Layout and Options |
| Modules | 80 |   |   |
| Rows per block | 8 |   | Two blocks, W and E |
| Flow per string, normal | 10 | L/min | Maker's range 6 to 18 |
| Flow per string, high speed | 12.5 | L/min | Used when the tank bottom is hot |
| Tank bottom temperature that calls high speed | 160 | °F | Keeps the exchanger outlet below 190 °F late on Sunday |
| Soiling loss | 0.03 |   | Assumed: cleaned twice a year, lint-laden site |
| Angle, deg | K transverse | K longitudinal | Section 3. Tubes run up the slope, so transverse = east-west plane |
| 0 | 1 | 1 |   |
| 10 | 1 | 1 |   |
| 20 | 1 | 1 |   |
| 30 | 1 | 0.99 |   |
| 40 | 0.99 | 0.97 |   |
| 50 | 0.96 | 0.93 |   |
| 60 | 0.89 | 0.85 |   |
| 70 | 0.74 | 0.7 |   |
| 80 | 0.42 | 0.4 |   |

… (26 more rows in the original file)

**Sheet: Collector**

| Collector choice |   |   |   |   |
|---|---|---|---|---|
| Same roof, same load, same storage for both products |   |   |   |   |
| Item | TH-30 | CD-21 | Unit | Source |
| Reference area of the coefficients, per module | 2.96 | 4.94 | m² | TH-30 coefficients are on APERTURE, CD-21 on GROSS. Not comparable until multiplied by these areas |
| Gross area per module | 4.42 | 4.94 | m² | Data sheets |
| eta0 | 0.69 | 0.585 |   |   |
| a1 | 1.45 | 0.68 | W/m²K |   |
| a2 | 0.01 | 0.0045 | W/m²K² |   |
| Output per module, 800 W/m², 77 °F air, 140 °F glycol | 4938.67 | 7394.2 | Btu/h | Normal incidence |
| Output per module at 180 °F glycol | 4406.84 | 6984.5 | Btu/h |   |
| Operating weight per module | 290.869 | 234.272 | lb | TH-30 at FR-T2, CD-21 at CF-30 |
| Roof each module needs at 3.0 psf | 109.762 | 88.4044 | ft² |   |
| Output per ft² of roof at 140 °F | 44.9944 | 83.6406 | Btu/h·ft² | This is what decides it: the roof is limited by weight |
| Most modules that fit in Zone 1 (code search) | 84 | 90 |   | TH-30 in strings of 2 at 15 ft pitch (75 in strings of 5). CD-21 in strings of 5 at 11 ft |
| Savings, TH-30 at its roof maximum, CD-21 as designed | 9052 | 10878 | therms/yr | 10-minute model, TH-30 at 30°, 84 modules. CD-21 with 80 |
| Peak steam output per module | 176.8 | 445 | W | Data sheets. The one point in favor of TH-30; SC-1 deals with it |
| Maximum working pressure | 87 | 145 | psig | Data sheets |
| Decision |   |   |   |   |
| CD-21. Each pound of roof capacity collects nearly twice as much heat as TH-30. TH-30 cannot reach the CD-21 savings even with every usable spot on the roof filled. TH-30 also needs at least 25° of slope; CD-21 does not, but 30° is used anyway because it gives the best year for the same weekend … |   |   |   |   |

**Sheet: Structure**

| Roof load check against Natomas 26-117 |   |   |   |   |   |
|---|---|---|---|---|---|
| Method: operating weight / (module spacing x row pitch) + 0.35 psf piping allowance, limit 3.0 psf, Zone 1 only |   |   |   |   |   |
| Item | TH-30, 25-35° (FR-T2) | CD-21, 5-15° (CF-10) | CD-21, 20-35° (CF-30) | Unit | Source |
| Dry weight | 104 | 78 | 78 | kg | Data sheets |
| Frame | 27 | 14 | 24 | kg | Data sheets |
| Fluid | 0.9 | 4.1 | 4.1 | L | Data sheets |
| Operating weight | 131.936 | 96.264 | 106.264 | kg | Dry + frame + fluid |
| Module spacing | 2.24 | 2.48 | 2.48 | m | Data sheets |
| Load allowed | 3 | 3 | 3 | psf | 26-117 par. 1, Zone 1 |
| Field piping allowance | 0.35 | 0.35 | 0.35 | psf | 26-117 par. 2 |
| Operating weight | 290.869 | 212.226 | 234.272 | lb |   |
| Smallest row pitch allowed | 14.9354 | 9.8427 | 10.8652 | ft |   |
| Row pitch used | 15 | 10 | 12 | ft | Next practical step up |
| Load at that pitch | 2.9886 | 2.9583 | 2.7494 | psf | Must not exceed 3.0 |
| Result | OK | OK | OK |   |   |
| Slope limit 35°, module up to 2.1 m | OK (2.01 m) | OK (2.03 m) | OK |   | 26-117 par. 3 |
| Field piping inside Zone 1 against the 0.35 psf allowance |   |   |   |   |   |
| Item | Value | Unit |   |   |   |
| Pipe, glycol and insulation inside Zone 1 | 1470.03 | lb |   |   |   |
| Collector tributary area | 7811.02 | ft² |   |   |   |
| Average | 0.1882 | psf |   |   |   |
| Result | OK |   |   |   |   |
| Pipe lines in Zones 2 and 3: limit 12 lb/ft for each line |   |   |   |   |   |
| Line | Pipe, lb/ft | Glycol, lb/ft | Insulation + jacket, lb/ft | Total, lb/ft | Result |
| 2 in Type L copper (block W supply, zone 3) | 1.75 | 1.3953 | 1.8087 | 4.954 | OK |
| 2-1/2 in Sch 40 steel (field mains) | 5.79 | 2.1587 | 2.1157 | 10.0644 | OK |
| 3 in Sch 40 steel (not used) | 7.58 | 3.3332 | 2.3715 | 13.2847 | OVER, so the mains stop at 2-1/2 in |
| SC-1 finned pipe, 1-1/4 in, each line | 3.9 | 0.5667 | 0 | 4.4667 | OK |
| 2 in mineral wool at 8 lb/ft³ and 0.016 in aluminum jacket. The 12 lb/ft limit, not velocity, is what fixes the largest roof main at 2-1/2 in. |   |   |   |   |   |
| Tanks: 14 ft 9 in, under the 16 ft that the yard slab carries (26-117 par. 4). Nothing in this design stands on the mezzanine. |   |   |   |   |   |

**Sheet: Layout**

| Array layout: strings, post rows and weights |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Feet from grid 1/A. E = east, N = north. Same coordinates as R-102 and drawing M-101 |   |   |   |   |   |   |   |   |   |   |   |
| West edge of block W modules, ft E |   |   |   | 24.2 |   |   |   |   |   |   |   |
| West edge of block E modules, ft E |   |   |   | 86.3 |   |   |   |   |   |   |   |
| Front post line behind the module front edge, ft |   |   |   | 0.5 | Assumed. Confirm against the CF-30 foot spacing from Corvane |   |   |   |   |   |   |
| Front to rear post line, ft |   |   |   | 5 |   |   |   |   |   |   |   |
| String | Block | Module front edge N, ft | Module rear edge N, ft | West edge E, ft | East edge E, ft | Front post line N, ft | Rear post line N, ft | Pitch to row behind, ft | Roof load, psf | Operating weight of string, lb | Inside Zone 1 (24-140, 24-152)? |
| W1 | W | 27.5 | 33.468 | 24.2 | 64.7348 | 28 | 33 | 12 | 2.7494 | 1171.36 | yes |
| W2 | W | 39.5 | 45.468 | 24.2 | 64.7348 | 40 | 45 | 24 | 2.7494 | 1171.36 | yes |
| W3 | W | 63.5 | 69.468 | 24.2 | 64.7348 | 64 | 69 | 12 | 2.7494 | 1171.36 | yes |
| W4 | W | 75.5 | 81.468 | 24.2 | 64.7348 | 76 | 81 | 28 | 2.7494 | 1171.36 | yes |
| W5 | W | 103.5 | 109.468 | 24.2 | 64.7348 | 104 | 109 | 12 | 2.7494 | 1171.36 | yes |
| W6 | W | 115.5 | 121.468 | 24.2 | 64.7348 | 116 | 121 | 12 | 2.7494 | 1171.36 | yes |
| W7 | W | 127.5 | 133.468 | 24.2 | 64.7348 | 128 | 133 | 12 | 2.7494 | 1171.36 | yes |
| W8 | W | 139.5 | 145.468 | 24.2 | 64.7348 | 140 | 145 | 12 | 2.7494 | 1171.36 | yes |
| E1 | E | 27.5 | 33.468 | 86.3 | 126.835 | 28 | 33 | 12 | 2.7494 | 1171.36 | yes |
| E2 | E | 39.5 | 45.468 | 86.3 | 126.835 | 40 | 45 | 12 | 2.7494 | 1171.36 | yes |
| E3 | E | 51.5 | 57.468 | 86.3 | 126.835 | 52 | 57 | 24 | 2.7494 | 1171.36 | yes |
| E4 | E | 75.5 | 81.468 | 86.3 | 126.835 | 76 | 81 | 12 | 2.7494 | 1171.36 | yes |
| E5 | E | 87.5 | 93.468 | 86.3 | 126.835 | 88 | 93 | 12 | 2.7494 | 1171.36 | yes |
| E6 | E | 99.5 | 105.468 | 86.3 | 126.835 | 100 | 105 | 12 | 2.7494 | 1171.36 | yes |
| E7 | E | 111.5 | 117.468 | 86.3 | 126.835 | 112 | 117 | 28 | 2.7494 | 1171.36 | yes |
| E8 | E | 139.5 | 145.468 | 86.3 | 126.835 | 140 | 145 | 12 | 2.7494 | 1171.36 | yes |
| Clearances kept (R-102): 4 ft round RTU-1 (no row in E 30-50, N 88-103), RTU-2 (E 96-116, N 120-135), SV-1 to SV-4, EF-3 (E 26-37, N 48-59) and the penthouse (N 27). 15 ft from DX-1 to DX-4 centerlines: the nearest item is cold header C at E 127.6, 20.4 ft away. 10 ft from the roof edge. |   |   |   |   |   |   |   |   |   |   |   |
| Posts must land on joists at 5 ft. R-102 does not show the joist direction. The 40 ft grid divides by 5 and the 36 ft grid does not, so the joists are taken to run north-south: posts then fall on joists at any row position and only the east-west post stations need to match. Natomas to confirm from … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Baseline**

| Hot water load and gas baseline |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FY26 trend checked against the WH-1 table, then restated with the new HX-2 bundle |   |   |   |   |   |   |   |   |   |   |   |
| 1 HX-2 and the trend |   |   |   |   |   |   |   |   |   |   |   |
| Month | Flow, gal | City water °F | Wastewater in °F | HX-2 out measured °F | HX-2 effectiveness | WH-1 gas measured, therms | Gas predicted from table 4-2, therms | Predicted / measured | HX-2 out, new bundle °F | Gas with new bundle, therms | Taken by E-2618, therms |
| Jul | 1247778 | 74.8504 | 128.48 | 101.467 | 0.4963 | 6730.16 | 6757.66 | 1.0041 | 117.754 | 5144.69 | 1585.47 |
| Aug | 1226670 | 76.6232 | 128.59 | 102.022 | 0.4887 | 6571.42 | 6590.19 | 1.0029 | 118.196 | 5013.57 | 1557.85 |
| Sep | 1213692 | 75.4704 | 128.46 | 100.975 | 0.4813 | 6596.64 | 6619.71 | 1.0035 | 117.862 | 4993.46 | 1603.18 |
| Oct | 1318698 | 70.735 | 127.352 | 97.5275 | 0.4732 | 7521.69 | 7383.28 | 0.9816 | 116.029 | 5620.71 | 1900.97 |
| Nov | 1143684 | 65.1674 | 125.614 | 93.3444 | 0.4661 | 6901.75 | 6928.59 | 1.0039 | 113.525 | 5103.45 | 1798.3 |
| Dec | 1290024 | 60.4487 | 123.84 | 89.5245 | 0.4587 | 8173.99 | 8202.94 | 1.0035 | 111.162 | 5997.14 | 2176.85 |
| Jan | 1287060 | 58.3341 | 123.594 | 87.7391 | 0.4506 | 8343.75 | 8367.5 | 1.0028 | 110.542 | 6046.22 | 2297.53 |
| Feb | 1209456 | 59.0877 | 123.617 | 87.7267 | 0.4438 | 7828.88 | 7864.18 | 1.0045 | 110.711 | 5665.49 | 2163.39 |
| Mar | 1299438 | 61.0275 | 124.574 | 88.748 | 0.4362 | 8300.56 | 8343.02 | 1.0051 | 111.865 | 5969.05 | 2331.51 |
| Apr | 1285320 | 64.0492 | 125.418 | 90.3848 | 0.4291 | 8063.33 | 8085.31 | 1.0027 | 113.144 | 5774.24 | 2289.09 |
| May | 1183854 | 67.8051 | 126.573 | 92.5613 | 0.4213 | 7214.43 | 7244.89 | 1.0042 | 114.819 | 5160.77 | 2053.66 |
| Jun | 1294338 | 71.7741 | 127.57 | 94.8838 | 0.4142 | 7655.65 | 7684.39 | 1.0038 | 116.411 | 5477.18 | 2178.47 |
| Year | 15000012 | 67.0743 | 126.129 | 93.8716 | 0.4538 | 89902.3 | 90071.7 | 1.0019 | 114.318 | 65966 | 23936.3 |
| HX-2 effectiveness fell from 0.50 to 0.41 over the year. The new bundle is guaranteed at 0.80 (62 gpm, 65 to 113 °F) and goes in November 7-8, seven months before the solar starts. The solar is therefore measured against the plant WITH the new bundle. October hours with a bad HX-2 sensor are … |   |   |   |   |   |   |   |   |   |   |   |
| The gas drop in column L belongs to E-2618, already signed. It is not counted in any solar figure in this workbook. |   |   |   |   |   |   |   |   |   |   |   |
| 2 Why 50% cannot be reached by preheating |   |   |   |   |   |   |   |   |   |   |   |
|   | Value | Unit |   |   |   |   |   |   |   |   |   |
| Gas for hot water with the new bundle | 65966 | therms | WH-1 locks out above 140 °F inlet. It must therefore always heat from 140 to 162 °F, and it does that at 80% efficiency instead of 90%. Even a free, unlimited solar system feeding 140 °F water every hour of the year stops short of 50%. |   |   |   |   |   |   |   |   |
| 50% of that | 32983 | therms |   |   |   |   |   |   |   |   |   |
| Gas left if ALL water reached WH-1 at 140 °F, every hour | 34275.6 | therms |   |   |   |   |   |   |   |   |   |
| Most that any preheat system could save | 0.4804 | % |   |   |   |   |   |   |   |   |   |
| Share of the heat that WH-1 must still add above 140 °F | 0.4614 | % |   |   |   |   |   |   |   |   |   |

**Sheet: Hourly**

| Hourly model, live: one typical year, Pacific Standard Time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A-M pasted (repaired trend, weather, and the beam shading fraction from the code ray-trace of the real layout). Columns N-AW are formulas and follow Inputs. Tank = four layers in series, TK-2 top (T1) to TK-1 bottom (T4). Temperatures °F, heat MBH. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | PST, start of hour | Local time | Flow to WH-1, gpm | City water °F | Wastewater to HX-2 °F | HX-2 out FY26, measured °F | WH-1 gas FY26, measured CFH | GHI W/m² | DNI W/m² | DHI W/m² | Tdb °C | Beam shade fraction | Day of year | Declination | Hour angle |
| 1 | 2025-06-30 23:00 | 2025-07-01 | 0 | 76.2 | 93.7 | 88.9 | 0 | 0 | 0 | 0 | 18.9 | 0 | 181 | 0.4055 | 2.972 |
| 2 | 2025-07-01 | 2025-07-01 01:00 | 0 | 76.5 | 92.5 | 88 | 0 | 0 | 0 | 0 | 18 | 0 | 182 | 0.4045 | -3.0502 |
| 3 | 2025-07-01 01:00 | 2025-07-01 02:00 | 0 | 76.6 | 91.5 | 87.1 | 0 | 0 | 0 | 0 | 16.8 | 0 | 182 | 0.4045 | -2.7884 |
| 4 | 2025-07-01 02:00 | 2025-07-01 03:00 | 0 | 76.8 | 90.6 | 86.4 | 0 | 0 | 0 | 0 | 15.6 | 0 | 182 | 0.4045 | -2.5266 |
| 5 | 2025-07-01 03:00 | 2025-07-01 04:00 | 41.2 | 73 | 123.1 | 98.1 | 1332 | 0 | 0 | 0 | 15.1 | 0 | 182 | 0.4045 | -2.2648 |
| 6 | 2025-07-01 04:00 | 2025-07-01 05:00 | 54.1 | 73.3 | 123.9 | 99 | 1814 | 0 | 0 | 0 | 15.3 | 0 | 182 | 0.4045 | -2.003 |
| 7 | 2025-07-01 05:00 | 2025-07-01 06:00 | 54.6 | 73.3 | 128.6 | 100.9 | 1743 | 84 | 125 | 69 | 15.8 | 0 | 182 | 0.4045 | -1.7412 |
| 8 | 2025-07-01 06:00 | 2025-07-01 07:00 | 59.1 | 73.8 | 127.9 | 101.1 | 1894 | 192 | 278 | 106 | 17 | 0 | 182 | 0.4045 | -1.4794 |
| 9 | 2025-07-01 07:00 | 2025-07-01 08:00 | 58.8 | 73.7 | 127.9 | 100.8 | 1882 | 328 | 388 | 137 | 18.3 | 0 | 182 | 0.4045 | -1.2176 |
| 10 | 2025-07-01 08:00 | 2025-07-01 09:00 | 60.3 | 73.5 | 127.2 | 99.9 | 1905 | 357 | 293 | 164 | 19.7 | 0 | 182 | 0.4045 | -0.9558 |
| 11 | 2025-07-01 09:00 | 2025-07-01 10:00 | 59.8 | 74.1 | 127.4 | 100.7 | 1905 | 480 | 369 | 186 | 21.7 | 0 | 182 | 0.4045 | -0.694 |
| 12 | 2025-07-01 10:00 | 2025-07-01 11:00 | 53.8 | 73.7 | 127.9 | 101.3 | 1661 | 642 | 490 | 202 | 23.7 | 0 | 182 | 0.4045 | -0.4322 |
| 13 | 2025-07-01 11:00 | 2025-07-01 12:00 | 48.8 | 72.9 | 126.7 | 99.6 | 1595 | 670 | 481 | 211 | 25.5 | 0 | 182 | 0.4045 | -0.1704 |
| 14 | 2025-07-01 12:00 | 2025-07-01 13:00 | 53.2 | 73.7 | 128.3 | 101.2 | 1687 | 657 | 462 | 212 | 27.4 | 0 | 182 | 0.4045 | 0.0914 |
| 15 | 2025-07-01 13:00 | 2025-07-01 14:00 | 59.3 | 73.9 | 128.8 | 101.9 | 1836 | 599 | 428 | 206 | 28.8 | 0 | 182 | 0.4045 | 0.3532 |
| 16 | 2025-07-01 14:00 | 2025-07-01 15:00 | 55 | 73.6 | 129.7 | 101.6 | 1753 | 605 | 497 | 191 | 30 | 0 | 182 | 0.4045 | 0.615 |
| 17 | 2025-07-01 15:00 | 2025-07-01 16:00 | 55.4 | 73.2 | 127.4 | 99.8 | 1777 | 462 | 413 | 171 | 30.2 | 0 | 182 | 0.4045 | 0.8768 |
| 18 | 2025-07-01 16:00 | 2025-07-01 17:00 | 51 | 72.7 | 128.4 | 100.5 | 1649 | 328 | 335 | 145 | 30.4 | 0 | 182 | 0.4045 | 1.1386 |
| 19 | 2025-07-01 17:00 | 2025-07-01 18:00 | 44.8 | 72.7 | 129.8 | 101 | 1415 | 201 | 232 | 116 | 29.7 | 0 | 182 | 0.4045 | 1.4004 |
| 20 | 2025-07-01 18:00 | 2025-07-01 19:00 | 33.5 | 73.2 | 127.3 | 100.1 | 1051 | 127 | 254 | 81 | 28.6 | 0 | 182 | 0.4045 | 1.6622 |
| 21 | 2025-07-01 19:00 | 2025-07-01 20:00 | 0 | 73.8 | 122.1 | 97.8 | 0 | 0 | 0 | 0 | 27.7 | 0 | 182 | 0.4045 | 1.924 |
| 22 | 2025-07-01 20:00 | 2025-07-01 21:00 | 0 | 74.3 | 117.5 | 95.8 | 0 | 0 | 0 | 0 | 25.8 | 0 | 182 | 0.4045 | 2.1858 |
| 23 | 2025-07-01 21:00 | 2025-07-01 22:00 | 0 | 74.7 | 113.5 | 94 | 0 | 0 | 0 | 0 | 24 | 0 | 182 | 0.4045 | 2.4476 |
| 24 | 2025-07-01 22:00 | 2025-07-01 23:00 | 0 | 75.1 | 109.9 | 92.5 | 0 | 0 | 0 | 0 | 22.1 | 0 | 182 | 0.4045 | 2.7094 |
| 25 | 2025-07-01 23:00 | 2025-07-02 | 0 | 75.5 | 106.8 | 91.1 | 0 | 0 | 0 | 0 | 20.2 | 0 | 182 | 0.4045 | 2.9712 |
| 26 | 2025-07-02 | 2025-07-02 01:00 | 0 | 75.8 | 104.1 | 89.9 | 0 | 0 | 0 | 0 | 21.2 | 0 | 183 | 0.4034 | -3.0511 |
| 27 | 2025-07-02 01:00 | 2025-07-02 02:00 | 0 | 76 | 101.7 | 88.8 | 0 | 0 | 0 | 0 | 19.6 | 0 | 183 | 0.4034 | -2.7893 |
| 28 | 2025-07-02 02:00 | 2025-07-02 03:00 | 0 | 76.3 | 99.6 | 87.9 | 0 | 0 | 0 | 0 | 18.9 | 0 | 183 | 0.4034 | -2.5275 |
| 29 | 2025-07-02 03:00 | 2025-07-02 04:00 | 40.7 | 73.4 | 125.5 | 100 | 1294 | 0 | 0 | 0 | 18.1 | 0 | 183 | 0.4034 | -2.2657 |
| 30 | 2025-07-02 04:00 | 2025-07-02 05:00 | 55.4 | 74.1 | 123.4 | 99.2 | 1802 | 0 | 0 | 0 | 18.5 | 0 | 183 | 0.4034 | -2.0039 |
| 31 | 2025-07-02 05:00 | 2025-07-02 06:00 | 57.9 | 74 | 129 | 100.8 | 1802 | 91 | 187 | 68 | 18.3 | 0 | 183 | 0.4034 | -1.7421 |
| 32 | 2025-07-02 06:00 | 2025-07-02 07:00 | 63.8 | 73.3 | 128 | 100.4 | 2036 | 214 | 350 | 106 | 19.8 | 0 | 183 | 0.4034 | -1.4803 |
| 33 | 2025-07-02 07:00 | 2025-07-02 08:00 | 62.5 | 73.7 | 129 | 101.3 | 1972 | 357 | 447 | 137 | 21.1 | 0 | 183 | 0.4034 | -1.2185 |
| 34 | 2025-07-02 08:00 | 2025-07-02 09:00 | 60.6 | 72.6 | 128.2 | 100.9 | 1896 | 457 | 446 | 164 | 22.6 | 0 | 183 | 0.4034 | -0.9567 |
| 35 | 2025-07-02 09:00 | 2025-07-02 10:00 | 62 | 72.9 | 128.2 | 100.7 | 1984 | 544 | 449 | 186 | 25.1 | 0 | 183 | 0.4034 | -0.6949 |
| 36 | 2025-07-02 10:00 | 2025-07-02 11:00 | 54.4 | 73.7 | 127.6 | 100.8 | 1735 | 665 | 516 | 202 | 27.2 | 0 | 183 | 0.4034 | -0.4331 |
| 37 | 2025-07-02 11:00 | 2025-07-02 12:00 | 53.5 | 73.3 | 129.9 | 101.1 | 1701 | 808 | 626 | 211 | 28.8 | 0 | 183 | 0.4034 | -0.1713 |
| 38 | 2025-07-02 12:00 | 2025-07-02 13:00 | 56.4 | 73.9 | 126.2 | 100.1 | 1810 | 782 | 593 | 212 | 30.5 | 0 | 183 | 0.4034 | 0.0905 |
| 39 | 2025-07-02 13:00 | 2025-07-02 14:00 | 57 | 73.2 | 127.5 | 100 | 1822 | 730 | 570 | 206 | 32.3 | 0 | 183 | 0.4034 | 0.3523 |
| 40 | 2025-07-02 14:00 | 2025-07-02 15:00 | 61.4 | 73.9 | 127.3 | 100 | 1969 | 419 | 274 | 191 | 32.8 | 0 | 183 | 0.4034 | 0.6141 |
| 41 | 2025-07-02 15:00 | 2025-07-02 16:00 | 59.2 | 73.6 | 130.1 | 101.3 | 1891 | 519 | 493 | 171 | 33.4 | 0 | 183 | 0.4034 | 0.8759 |
| 42 | 2025-07-02 16:00 | 2025-07-02 17:00 | 56.8 | 73.8 | 129.7 | 102.2 | 1757 | 353 | 379 | 145 | 33.9 | 0 | 183 | 0.4034 | 1.1377 |
| 43 | 2025-07-02 17:00 | 2025-07-02 18:00 | 50.6 | 73.5 | 128.3 | 102.4 | 1561 | 231 | 313 | 116 | 32.7 | 0 | 183 | 0.4034 | 1.3995 |
| 44 | 2025-07-02 18:00 | 2025-07-02 19:00 | 37 | 74.4 | 128.3 | 101.3 | 1173 | 123 | 233 | 81 | 32.1 | 0 | 183 | 0.4034 | 1.6613 |
| 45 | 2025-07-02 19:00 | 2025-07-02 20:00 | 0 | 74.8 | 123 | 98.9 | 0 | 0 | 0 | 0 | 30.4 | 0 | 183 | 0.4034 | 1.9231 |
| 46 | 2025-07-02 20:00 | 2025-07-02 21:00 | 0 | 75.2 | 118.3 | 96.7 | 0 | 0 | 0 | 0 | 29 | 0 | 183 | 0.4034 | 2.1849 |
| 47 | 2025-07-02 21:00 | 2025-07-02 22:00 | 0 | 75.5 | 114.2 | 94.9 | 0 | 0 | 0 | 0 | 26.7 | 0 | 183 | 0.4034 | 2.4467 |
| 48 | 2025-07-02 22:00 | 2025-07-02 23:00 | 0 | 75.8 | 110.6 | 93.2 | 0 | 0 | 0 | 0 | 25.2 | 0 | 183 | 0.4034 | 2.7085 |
| 49 | 2025-07-02 23:00 | 2025-07-03 | 0 | 76.1 | 107.4 | 91.7 | 0 | 0 | 0 | 0 | 23.2 | 0 | 183 | 0.4034 | 2.9703 |
| 50 | 2025-07-03 | 2025-07-03 01:00 | 0 | 76.3 | 104.6 | 90.4 | 0 | 0 | 0 | 0 | 17.2 | 0 | 184 | 0.4021 | -3.052 |
| 51 | 2025-07-03 01:00 | 2025-07-03 02:00 | 0 | 76.5 | 102.1 | 89.3 | 0 | 0 | 0 | 0 | 15.1 | 0 | 184 | 0.4021 | -2.7902 |
| 52 | 2025-07-03 02:00 | 2025-07-03 03:00 | 0 | 76.7 | 99.9 | 88.3 | 0 | 0 | 0 | 0 | 13.9 | 0 | 184 | 0.4021 | -2.5284 |
| 53 | 2025-07-03 03:00 | 2025-07-03 04:00 | 41 | 73.5 | 123.6 | 98.7 | 1326 | 0 | 0 | 0 | 12.7 | 0 | 184 | 0.4021 | -2.2666 |
| 54 | 2025-07-03 04:00 | 2025-07-03 05:00 | 52.6 | 73.6 | 123.9 | 98.4 | 1773 | 0 | 0 | 0 | 13.1 | 0 | 184 | 0.4021 | -2.0048 |
| 55 | 2025-07-03 05:00 | 2025-07-03 06:00 | 59 | 73.4 | 128.2 | 100.3 | 1850 | 70 | 287 | 36 | 13.7 | 0 | 184 | 0.4021 | -1.743 |
| 56 | 2025-07-03 06:00 | 2025-07-03 07:00 | 64.8 | 73.3 | 127.7 | 100.9 | 2044 | 227 | 559 | 55 | 14.9 | 0 | 184 | 0.4021 | -1.4812 |
| 57 | 2025-07-03 07:00 | 2025-07-03 08:00 | 62.9 | 73.7 | 127.7 | 101 | 1959 | 408 | 685 | 72 | 16.8 | 0 | 184 | 0.4021 | -1.2194 |

… (8,704 more rows and more columns in the original file)

**Sheet: Monthly**

| Monthly and annual results |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SUMIFS on Hourly |   |   |   |   |   |   |   |   |   |
| Month | Gas without solar, therms | Gas with solar, therms | Saved, therms | Saved, % | Solar heat to process, MMBtu | Heat collected into tanks, MMBtu | Sun absorbed by field, MMBtu | Pump hours | Average WH-1 inlet °F |
| Jan | 6046.22 | 5683.59 | 362.632 | 0.06 | 37.796 | 44.3754 | 62.6713 | 201 | 114.067 |
| Feb | 5665.49 | 5125.96 | 539.532 | 0.0952 | 56.1781 | 61.9246 | 79.8436 | 230 | 116.287 |
| Mar | 5969.05 | 4959.81 | 1009.24 | 0.1691 | 104.402 | 110.973 | 133.304 | 295 | 121.51 |
| Apr | 5774.24 | 4699.97 | 1074.27 | 0.186 | 110.879 | 117.027 | 139.832 | 317 | 123.5 |
| May | 5160.77 | 4058.74 | 1102.03 | 0.2135 | 113.374 | 127.09 | 154.432 | 331 | 126.316 |
| Jun | 5477.18 | 4203.62 | 1273.55 | 0.2325 | 130.705 | 129.327 | 150.368 | 330 | 128.534 |
| Jul | 5144.69 | 3898.25 | 1246.44 | 0.2423 | 127.719 | 133.419 | 156.21 | 335 | 130.042 |
| Aug | 5013.57 | 3812.63 | 1200.94 | 0.2395 | 122.99 | 135.778 | 158.023 | 332 | 130.233 |
| Sep | 4993.46 | 3837.33 | 1156.12 | 0.2315 | 118.512 | 117.191 | 140.112 | 306 | 129.584 |
| Oct | 5620.71 | 4578.65 | 1042.06 | 0.1854 | 107.115 | 112.293 | 131.225 | 294 | 125.78 |
| Nov | 5103.45 | 4687.28 | 416.17 | 0.0815 | 43.0931 | 52.3441 | 70.643 | 222 | 118.048 |
| Dec | 5997.14 | 5670.99 | 326.152 | 0.0544 | 34.0106 | 37.1811 | 55.7102 | 187 | 114.327 |
| Year | 65966 | 55216.8 | 10749.2 | 0.1629 | 1106.77 | 1178.92 | 1432.37 | 3380 | 123.176 |
| 10-minute code model (pasted) |   |   | 10878 |   |   |   |   |   |   |
| Difference, live hourly model |   |   | -0.0118 |   |   |   |   |   |   |
| Yield per m² gross, kWh |   |   | 874.259 |   |   |   |   |   |   |
| Electricity for P-1 and P-2, kWh |   |   | 2539.95 |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Weekend**

| R5: riding through a weekend closure |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every weekend in the typical year, the worst-case weekend test, and night cooling |   |   |   |   |   |   |   |   |
| 1 Every Sunday in the typical year |   |   |   |   |   |   |   |   |
| Sunday | Tank average, Saturday 1 pm °F | Solar heat in, Sat 1 pm to Sun night, MMBtu | Tank average, Sunday night °F | Highest HX-3 outlet °F | Shut-down hours | Worst-case test: highest HX-3 outlet °F | Worst-case test: shut-downs | Closure type |
| 2025-07-06 | 140.364 | 4.7516 | 173.862 | 188.971 | 6 |   |   | July 4 week (Friday holiday) |
| 2025-07-13 | 123.525 | 6.7156 | 172.446 | 183.412 | 0 | 182.5 | 0 | Ordinary |
| 2025-07-20 | 123.853 | 6.5755 | 171.509 | 182.261 | 0 | 183.6 | 0 | Ordinary |
| 2025-07-27 | 123.727 | 6.4792 | 170.689 | 180.852 | 0 | 182.3 | 0 | Ordinary |
| 2025-08-03 | 124.225 | 6.4907 | 171.076 | 181.5 | 0 | 183 | 0 | Ordinary |
| 2025-08-10 | 123.948 | 6.3418 | 169.862 | 180.294 | 0 | 181.1 | 0 | Ordinary |
| 2025-08-17 | 123.681 | 6.4883 | 170.815 | 181.414 | 0 | 181.5 | 0 | Ordinary |
| 2025-08-24 | 124.234 | 6.319 | 170.135 | 180.577 | 0 | 182.2 | 0 | Ordinary |
| 2025-08-31 | 123.764 | 6.632 | 172.084 | 183.538 | 0 |   |   | Sunday + Monday holiday |
| 2025-09-07 | 124.155 | 6.5564 | 172.044 | 183.054 | 0 | 180.6 | 0 | Ordinary |
| 2025-09-14 | 123.872 | 6.2412 | 169.126 | 180.334 | 0 | 180.5 | 0 | Ordinary |
| 2025-09-21 | 124.423 | 6.0143 | 167.97 | 179.116 | 0 | 178.3 | 0 | Ordinary |
| 2025-09-28 | 122.579 | 5.8803 | 165.165 | 176.189 | 0 | 177.3 | 0 | Ordinary |
| 2025-10-05 | 121.961 | 5.8584 | 164.02 | 175.997 | 0 | 175.8 | 0 | Ordinary |
| 2025-10-12 | 122.198 | 5.5861 | 162.476 | 173.941 | 0 | 173.8 | 0 | Ordinary |
| 2025-10-19 | 121.57 | 5.4448 | 160.873 | 172.396 | 0 | 171.5 | 0 | Ordinary |
| 2025-10-26 | 120.957 | 5.2633 | 158.676 | 170.427 | 0 | 168.3 | 0 | Ordinary |
| 2025-11-02 | 118.023 | 4.5088 | 149.903 | 160.646 | 0 | 167.6 | 0 | Ordinary |
| 2025-11-09 | 117.844 | 3.8773 | 144.966 | 156.14 | 0 | 161.8 | 0 | Ordinary |
| 2025-11-16 | 119.501 | 4.0619 | 147.838 | 159.41 | 0 | 157.4 | 0 | Ordinary |
| 2025-11-23 | 111.748 | 0.1919 | 111.054 | 113.591 | 0 | 158.7 | 0 | Ordinary |
| 2025-11-30 | 115.539 | 3.3249 | 137.944 | 148.871 | 0 |   |   | Ordinary |
| 2025-12-07 | 110.533 | 0.1282 | 109.377 | 111.194 | 0 | 151.9 | 0 | Ordinary |
| 2025-12-14 | 114.743 | 2.4124 | 130.373 | 139.225 | 0 | 151.3 | 0 | Ordinary |
| 2025-12-21 | 109.193 | 2.131 | 122.793 | 136.011 | 0 | 151.2 | 0 | Ordinary |
| 2025-12-28 | 108.858 | 0.244 | 108.586 | 110.884 | 0 |   |   | Ordinary |
| 2026-01-04 | 109.151 | 0.0951 | 107.509 | 110.245 | 0 |   |   | Ordinary |
| 2026-01-11 | 115.479 | 3.6471 | 140.463 | 151.827 | 0 | 154.1 | 0 | Ordinary |
| 2026-01-18 | 114.44 | 3.3195 | 136.987 | 149.665 | 0 | 157.3 | 0 | Ordinary |
| 2026-01-25 | 109.938 | 0.2146 | 109.381 | 111.633 | 0 | 160.9 | 0 | Ordinary |
| 2026-02-01 | 110.108 | 2.8063 | 129.239 | 137.825 | 0 | 160.1 | 0 | Ordinary |
| 2026-02-08 | 115.538 | 1.2793 | 122.959 | 131.831 | 0 | 161.1 | 0 | Ordinary |
| 2026-02-15 | 116.787 | 4.9098 | 151.435 | 165.951 | 0 | 166 | 0 | Ordinary |
| 2026-02-22 | 109.676 | 0.3588 | 110.325 | 111.858 | 0 | 169.5 | 0 | Ordinary |
| 2026-03-01 | 110.728 | 0.6839 | 113.859 | 117.077 | 0 | 170.1 | 0 | Ordinary |
| 2026-03-08 | 118.422 | 5.7977 | 160.253 | 172.306 | 0 | 171.3 | 0 | Ordinary |
| 2026-03-15 | 116.096 | 5.7432 | 157.255 | 169.414 | 0 | 174.3 | 0 | Ordinary |
| 2026-03-22 | 116.56 | 6.4483 | 162.746 | 174.492 | 0 | 174.7 | 0 | Ordinary |
| 2026-03-29 | 119.003 | 6.5108 | 165.64 | 177.329 | 0 | 177.4 | 0 | Ordinary |
| 2026-04-05 | 119.116 | 6.9135 | 169.145 | 181.096 | 0 | 177.8 | 0 | Ordinary |
| 2026-04-12 | 119.341 | 6.3255 | 164.687 | 176.215 | 0 | 178.5 | 0 | Ordinary |
| 2026-04-19 | 117.438 | 4.3424 | 147.811 | 156.01 | 0 | 178.6 | 0 | Ordinary |
| 2026-04-26 | 117.785 | 6.2315 | 163.077 | 175.218 | 0 | 177.7 | 0 | Ordinary |
| 2026-05-03 | 117.123 | 5.6957 | 158.351 | 169.267 | 0 | 177.5 | 0 | Ordinary |
| 2026-05-10 | 120.406 | 6.7668 | 169.297 | 181.109 | 0 | 178 | 0 | Ordinary |
| 2026-05-17 | 120.705 | 6.5129 | 167.856 | 179.001 | 0 | 178.9 | 0 | Ordinary |
| 2026-05-24 | 121.968 | 6.547 | 169.403 | 179.762 | 0 |   |   | Sunday + Monday holiday |
| 2026-05-31 | 121.439 | 6.8247 | 171.088 | 182.146 | 0 | 178.4 | 0 | Ordinary |
| 2026-06-07 | 121.682 | 6.6294 | 170.015 | 180.592 | 0 | 179.4 | 0 | Ordinary |
| 2026-06-14 | 121.927 | 6.3571 | 167.909 | 178.456 | 0 | 180 | 0 | Ordinary |
| 2026-06-21 | 122.939 | 6.3886 | 169.283 | 179.33 | 0 | 179.9 | 0 | Ordinary |
| 2026-06-28 | 123.269 | 6.3529 | 169.312 | 180.161 | 0 | 182.9 | 0 | Ordinary |
| Highest, ordinary | 124.423 | 6.9135 | 172.446 | 183.412 | 0 | 183.6 | 0 |   |
| Worst-case test (code): the Saturday and Sunday of every ordinary weekend are both replaced by the sunniest day within 15 days of the date, at the warmest daily average temperature of that window, with clean collectors. It has to stay under 190 °F with no shut-down. Blank = holiday weekend, or no … |   |   |   |   |   |   |   |   |
| 2 Holiday closures (two days in a row, no draw) |   |   |   |   |   |   |   |   |
| Closed day | Shut-down hours | Highest loop temp. while pumping °F |   |   |   |   |   |   |

… (22 more rows in the original file)

**Sheet: Hydraulics**

| Solar loop: pipe sizes, heat loss and pump P-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Darcy-Weisbach with Swamee-Jain friction factor, at the high speed flow unless noted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg | From / to | Strings served | Length, ft | Count | Size | ID, in | OD, in | Flow normal, gpm | Flow high, gpm | Weight, lb/ft | Velocity high, ft/s | Zone 1 share | Volume, gal | Friction, ft/100 ft | Loss, MBH/°F |
| C1 | Cold: P-1, HX-3, up PC-1 to roof | 16 | 64 | 1 | 2-1/2 S40 | 2.469 | 2.875 | 42.2675 | 52.8344 | 10.0644 | 3.5405 | 0 | 15.9178 | 2.2925 | 0.015 |
| C2 | Cold: PC-1 to block E header (E 127.6) | 16 | 84 | 1 | 2-1/2 S40 | 2.469 | 2.875 | 42.2675 | 52.8344 | 10.0644 | 3.5405 | 0 | 20.8921 | 2.2925 | 0.0197 |
| C3 | Cold: E 127.6 to E 23 along N 155.5 | 8 | 105 | 1 | 2 L | 1.985 | 2.125 | 21.1338 | 26.4172 | 4.954 | 2.7388 | 0 | 16.8799 | 1.7311 | 0.0203 |
| C4 | Cold header W, N 155.5 to fourth tap | 8 | 46 | 1 | 2 L | 1.985 | 2.125 | 21.1338 | 26.4172 | 4.954 | 2.7388 | 0 | 7.395 | 1.7311 | 0.0089 |
| C5 | Cold header W, taps 4 to 6 | 4 | 40 | 1 | 1-1/2 L | 1.505 | 1.625 | 10.5669 | 13.2086 | 3.5462 | 2.3822 | 0 | 3.6965 | 1.9174 | 0.0066 |
| C6 | Cold header W, taps 6 to 8 | 2 | 36 | 1 | 1-1/4 L | 1.265 | 1.375 | 5.2834 | 6.6043 | 2.9524 | 1.6859 | 0 | 2.3504 | 1.3116 | 0.0054 |
| C7 | Cold header E, N 155.5 to fourth tap | 8 | 74 | 1 | 2 L | 1.985 | 2.125 | 21.1338 | 26.4172 | 4.954 | 2.7388 | 0.95 | 11.8963 | 1.7311 | 0.0143 |
| C8 | Cold header E, taps 4 to 6 | 4 | 24 | 1 | 1-1/2 L | 1.505 | 1.625 | 10.5669 | 13.2086 | 3.5462 | 2.3822 | 1 | 2.2179 | 1.9174 | 0.0039 |
| C9 | Cold header E, taps 6 to 8 | 2 | 24 | 1 | 1-1/4 L | 1.265 | 1.375 | 5.2834 | 6.6043 | 2.9524 | 1.6859 | 1 | 1.5669 | 1.3116 | 0.0036 |
| C10 | Cold branch to each string | 1 | 4 | 16 | 3/4 L | 0.785 | 0.875 | 2.6417 | 3.3022 | 1.9703 | 2.189 | 1 | 1.6091 | 3.7896 | 0.0076 |
| H1 | Hot branch from each string | 1 | 4 | 16 | 3/4 L | 0.785 | 0.875 | 2.6417 | 3.3022 | 1.9703 | 2.189 | 1 | 1.6091 | 3.7896 | 0.0076 |
| H2 | Hot header W, taps 8 to 6 | 2 | 36 | 1 | 1-1/4 L | 1.265 | 1.375 | 5.2834 | 6.6043 | 2.9524 | 1.6859 | 1 | 2.3504 | 1.3116 | 0.0054 |
| H3 | Hot header W, taps 6 to 4 | 4 | 40 | 1 | 1-1/2 L | 1.505 | 1.625 | 10.5669 | 13.2086 | 3.5462 | 2.3822 | 1 | 3.6965 | 1.9174 | 0.0066 |
| H4 | Hot header W, fourth tap to N 153 | 8 | 44 | 1 | 2 L | 1.985 | 2.125 | 21.1338 | 26.4172 | 4.954 | 2.7388 | 0.95 | 7.0735 | 1.7311 | 0.0085 |
| H5 | Hot: E 65.4 to E 85.5 along N 153 | 8 | 20 | 1 | 2 L | 1.985 | 2.125 | 21.1338 | 26.4172 | 4.954 | 2.7388 | 0 | 3.2152 | 1.7311 | 0.0039 |
| H6 | Hot header E, taps 8 to 6 | 2 | 24 | 1 | 1-1/4 L | 1.265 | 1.375 | 5.2834 | 6.6043 | 2.9524 | 1.6859 | 1 | 1.5669 | 1.3116 | 0.0036 |
| H7 | Hot header E, taps 6 to 4 | 4 | 24 | 1 | 1-1/2 L | 1.505 | 1.625 | 10.5669 | 13.2086 | 3.5462 | 2.3822 | 1 | 2.2179 | 1.9174 | 0.0039 |
| H8 | Hot header E, fourth tap to N 153 | 8 | 72 | 1 | 2 L | 1.985 | 2.125 | 21.1338 | 26.4172 | 4.954 | 2.7388 | 0.95 | 11.5748 | 1.7311 | 0.0139 |
| H9 | Hot: E 85.5 to PC-1 along N 153 | 16 | 122 | 1 | 2-1/2 S40 | 2.469 | 2.875 | 42.2675 | 52.8344 | 10.0644 | 3.5405 | 0 | 30.3433 | 2.2925 | 0.0286 |
| H10 | Hot: down PC-1 to HX-3 | 16 | 62 | 1 | 2-1/2 S40 | 2.469 | 2.875 | 42.2675 | 52.8344 | 10.0644 | 3.5405 | 0 | 15.4203 | 2.2925 | 0.0145 |
| 2 in mineral wool (0.026 Btu/h·ft·°F, hot) on every line; 25% added for supports, valves and unions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| String taps are at the top (north) edge of each row, 5.8 ft north of the front edge. Branch lengths are allowances. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Whole loop |   | 1069 |   |   |   |   |   |   |   |   |   | 163.49 |   | 0.2016 |
| Pump P-1: longest circuit, string W1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item |   | Normal | High speed | Unit |   |   |   |   |   |   |   |   |   |   |
|   | Flow |   | 42.2675 | 52.8344 | gpm |   |   |   |   |   |   |   |   |   |   |
|   | Pipe friction, +40% for fittings |   | 13.2237 | 19.7602 | ft |   |   |   |   |   |   |   |   |   |   |
|   | String of collectors: n (0.25 V² + 1.0 V) mbar |   | 5.6303 | 8.2946 | ft |   |   |   |   |   |   |   |   |   |   |
|   | Balancing valve CBV on the longest circuit |   | 1.92 | 3 | ft |   |   |   |   |   |   |   |   |   |   |
|   | HX-3, glycol side |   | 6.4 | 10 | ft |   |   |   |   |   |   |   |   |   |   |
|   | Air separator, strainer, check valve, flow meter |   | 3.84 | 6 | ft |   |   |   |   |   |   |   |   |   |   |
|   | Total |   | 31.014 | 47.0548 | ft |   |   |   |   |   |   |   |   |   |   |
|   | P-1 selection, +10% |   |   | 52 | ft |   |   |   |   |   |   |   |   |   |   |
|   | Motor at 60% pump efficiency |   |   | 1.1737 | bhp |   |   |   |   |   |   |   |   |   |   |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Highest velocity (limit 8 ft/s) |   | 3.5405 | OK |   |   |   |   |   |   |   |   |   |   |   |
|   | Highest friction (limit 4 ft/100 ft) |   | 3.7896 | OK |   |   |   |   |   |   |   |   |   |   |   |
|   | Lowest velocity (limit 2 ft/s) |   | 1.6859 | Header tails run below 2 ft/s. Listed as a departure |   |   |   |   |   |   |   |   |   |   |   |
|   | String flow, L/min (maker: 6 to 18) |   | 10 | OK |   |   |   |   |   |   |   |   |   |   |   |
|   | Lowest P-1 speed, % of high speed |   | 0.52 | Minimum speed stop: 6.5 L/min per string, above the 6 L/min wetting limit |   |   |   |   |   |   |   |   |   |   |   |
|   | Collector temperature rise at 1000 W/m², °F |   | 36.7753 | Normal flow |   |   |   |   |   |   |   |   |   |   |   |
|   | Header drop / string drop |   | 0.4866 | Balancing valves needed on each string (par. 6.1), not only reverse return |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: HX\_Tanks\_Tie-in**

| Exchanger HX-3, tanks, pumps P-2 and P-3, tie-in to WH-1 |   |   |   |
|---|---|---|---|
| 1 Solar heat exchanger HX-3 |   |   |   |
| Item | Value | Unit | Basis |
| Highest hourly heat to tank | 783.468 | MBH | Hourly. The code model at 10 minutes gives 785 MBH |
| Design duty | 820 | MBH | Above both |
| Glycol flow / capacity | 42.2675 | gpm | Normal flow |
| Water flow for equal capacity | 39.494 | gpm | Water at 150 °F, 8.17 lb/gal |
| Tank water in, design | 140 | °F | Weekday afternoon |
| Tank water out | 182.356 | °F |   |
| Glycol in | 192.944 | °F |   |
| Glycol out | 150.589 | °F |   |
| Mean temperature difference | 10.5889 | °F | Equal capacities, so constant along the plates |
| UA required | 77.4398 | MBH/°F |   |
| U, clean glycol to water in a plate exchanger | 530 | Btu/h·ft²°F | Assumed; maker to confirm |
| Plate area with 15% margin | 168.03 | ft² |   |
| 2 Pumps P-2 (tank side) and P-3 (tanks to WH-1) |   |   |   |
| Item | Value | Unit | Basis |
| P-2 flow, high speed | 49.3675 | gpm | Follows P-1 speed |
| P-2 head, HX-3 | 10 | ft | Maximum allowed at high speed |
| P-2 head, pipe, fittings, strainer | 11 | ft | About 150 ft of 3 in suction and 2-1/2 in discharge, with fittings |
| P-2 selection | 24 | ft |   |
| P-2 power at 60% | 0.4987 | bhp |   |
| P-3 flow | 110 | gpm | WH-1 maximum, DC-450 manual 4.1. Highest hour on the trend is 75 gpm |
| P-3 head | 65 | ft | Assumed: 12 ft lift to spray header, 23 ft spray nozzles, 12 ft TV-1, 18 ft pipe. Check against HX-2 outlet pressure on site |
| P-3 power at 60% | 3.0093 | bhp |   |
| Suction head available at 190 °F | 13.7909 | ft | Vented tank drawn down to 4 ft above the pump, 3 ft suction loss. Buy pumps that need less than 10 ft |
| 3 Tank choice and fit on the yard slab (free area 26 x 13 ft, 15 ft 0 in under the pipe rack) |   |   |   |
| Tank pair | Length used, ft | Width used, ft | Result |
| 2 x T-50: 9,300 gal, 13.33 ft high | 21.6667 | 10.8333 | Fits, 20 in under the rack |
| 2 x T-65: 12,200 gal, 14.17 ft high | 23.6667 | 11.8333 | Fits, 10 in under the rack |
| 2 x T-85: 16,000 gal, 14.75 ft high | 25.6667 | 12.8333 | Fits, 3 in under the rack |
| 2 x T-100: 18,900 gal, 15.33 ft high | 27.6667 | 13.8333 | Does not fit: too tall for the rack. too long. too wide. |
| 2 x T-120: 22,800 gal, 17.67 ft high | 27.6667 | 13.8333 | Does not fit: too tall for the rack. too long. too wide. |
| Water growth, 115 to 190 °F, per tank | 192.212 | gal | Nominal 8,500 less working 8,000 leaves 500 gal of room. LV-1 level set with this in mind |
| Crossover TK-1 to TK-2 | 4 in |   | TK-1 top to TK-2 bottom, flows either way on level alone. About 0.3 ft loss at 110 gpm |
| 4 Tie-in and the 140 °F limit |   |   |   |
| Item | Value | Unit | Basis |
| Tank top on a worst-case Monday | 183.6 | °F | Weekend |
| HX-2 water | 114.318 | °F | Average |
| Tank share of the flow on such a Monday | 0.2985 |   | TV-1 mixes down with HX-2 water |
| TV-1 capacity for 110 gpm at 5 psi | 49.1935 | Cv |   |
| WH-1 firing at Tmix and 57 gpm | 930.099 | MBH | Minimum fire is 450 MBH (10:1) |
| WH-1 flow below which the burner cycles at Tmix | 27.5777 | gpm | Lowest running hour on the trend is above 30 gpm |
| Heater efficiency below 30% fire | not published |   | Table 4-2 covers 30 to 100% input. At 135 °F inlet WH-1 runs near 20%. Savings assume the table still holds; confirm with Halvorsen |

… (4 more sheets in the original file: Stagnation, Options, Departures, Method)

## E-2631\_LSC\_solar\_drawings.pdf

[Open the file](output/E-2631_LSC_solar_drawings.pdf) · PDF, 102 KB

```
--- page 1 of 6 ---
CVH FACILITIES ENGINEERING
Linen Services Center, 8350 Elder Creek Road, Sacramento
E-2631 LSC SOLAR PROCESS HOT WATER
ROOF ARRAY PLAN
Scale: 1" = 20'-0" at 11x17
Rev 0, 2026-08-18. For committee and pricing. Not for construction.
Drawn: ________  Checked: ________  Engineer of record: ________
M-101
1 of 6
10'-0" FROM ROOF EDGE: NO EQUIPMENT OUTSIDE THIS LINE
1
2
3
4
5
6
7
A
B
C
D
E
F
ZONE 1  3.0 psf
ZONE 2  NO ADDED LOAD EXCEPT PIPE TO 12 lb/ft EACH LINE
ZONE 3  PIPE ONLY, TO 12 lb/ft EACH LINE
PENTHOUSE 12'-0" H
RTU-1
RTU-2
SV-1
SV-2
SV-3
SV-4
EF-3
DX-1
DX-2
DX-3
DX-4
15'-0" CLEAR OF DRYER STACKS, TYP.
RD
RD
RD
RD
PC-1 4x4
W1
W2
W3
W4
W5
W6
W7
W8
E1
E2
E3
E4
E5
E6
E7
E8
SC-1 STAGNATION COOLER: 2 x 60 ft FINNED PIPE, NO FAN, GUARDED. HOT SURFACE 300 °F
1-1/4" EXPANSION LINE
2-1/2" GLYCOL SUPPLY TO FIELD (COLD)
2-1/2" GLYCOL RETURN FROM FIELD (HOT)
2" COLD TO BLOCK W
2" HOT
2"
1-1/2"
1-1/4"
2"
1-1/2"
1-1/4"
2"
1-1/2"
1-1/4"
2"
1-1/2"
1-1/4"
V
V
V
T
T
S
SE-1
12'-0"
24'-0"
12'-0"
28'-0"
12'-0"
12'-0"
12'-0"
27'-6"
12'-0"
12'-0"
24'-0"
12'-0"
12'-0"
12'-0"
28'-0"
24'-2"
40'-6"
40'-6"
86'-4" TO BLOCK E
24'-0"
116'-0" ZONE 1
N
Plan north is true north.
Collectors face due south.
0
10
20
30
40
feet
ARRAY
Item
Value
Collector
Corvane CD-21, 80 modules
Strings
16 of 5 in series: W1-W8, E1-E8
Slope / frame
30° / CF-30, attached posts
Azimuth
180° (true south)
Row pitch
12'-0" in each group
Operating weight
234 lb (106 kg) per module
1,172 lb per string
Roof load
2.75 psf with 0.35 psf piping. Limit 3.0
Aisle between rows
6'-0" clear
LEGEND
Glycol supply to field, cold
Glycol return from field, hot
Expansion line and SC-1 finned cooler
Post line, front and rear. N positions on M-102
Shutoff V and balancing valve CBV at each string inlet
V
Manual vent, capped, normally closed
T
TE-1 (string W1), TE-2 (string E1)
S
SE-1 sun sensor, on the 30° plane
4'-0" clearance, R-102 note 4
NOTES
1. Base plan: R-102 rev C. All positions in feet from grid 1/A. Modules are drawn to
their plan size at 30°.
2. Glycol enters each string at the header marked cold and leaves at the other end.
No row has two coupled strings, so no PM-K compensator is needed. Stainless hose
at both ends of each string.
3. Supply: tee to block E at E 127.6, then on to block W. The block E supply drops
under the hot main.
4. Each roof line weighs 10.1 lb/ft or less full and insulated. Supports at joists (5 ft), by
Natomas.
5. SC-1 slopes down in the direction of flow. No valve between the field and RV-1.
6. Shade from the penthouse and RTUs costs about 1% of the year's direct sun,
nearly all in winter. It is in the savings.
7. Frames, posts, curbs, guards: by others.

--- page 2 of 6 ---
CVH FACILITIES ENGINEERING
Linen Services Center, 8350 Elder Creek Road, Sacramento
E-2631 LSC SOLAR PROCESS HOT WATER
POST LINES, ROW SECTION, TANK YARD
Scale: As noted at 11x17
Rev 0, 2026-08-18. For committee and pricing. Not for construction.
Drawn: ________  Checked: ________  Engineer of record: ________
M-102
2 of 6
POST LINE TABLE (feet from grid 1/A)
String
West edge E
East edge E
Module front
edge N
Front post line
N
Rear post line
N
Pitch to next
row N
Weight, string
Load on roof,
psf
W1
24.2
64.7
27.5
28.0
33.0
12
1,172 lb
2.75
W2
24.2
64.7
39.5
40.0
45.0
24
1,172 lb
2.75
W3
24.2
64.7
63.5
64.0
69.0
12
1,172 lb
2.75
W4
24.2
64.7
75.5
76.0
81.0
28
1,172 lb
2.75
W5
24.2
64.7
103.5
104.0
109.0
12
1,172 lb
2.75
W6
24.2
64.7
115.5
116.0
121.0
12
1,172 lb
2.75
W7
24.2
64.7
127.5
128.0
133.0
12
1,172 lb
2.75
W8
24.2
64.7
139.5
140.0
145.0
last row
1,172 lb
2.75
E1
86.3
126.8
27.5
28.0
33.0
12
1,172 lb
2.75
E2
86.3
126.8
39.5
40.0
45.0
12
1,172 lb
2.75
E3
86.3
126.8
51.5
52.0
57.0
24
1,172 lb
2.75
E4
86.3
126.8
75.5
76.0
81.0
12
1,172 lb
2.75
E5
86.3
126.8
87.5
88.0
93.0
12
1,172 lb
2.75
E6
86.3
126.8
99.5
100.0
105.0
12
1,172 lb
2.75
E7
86.3
126.8
111.5
112.0
117.0
28
1,172 lb
2.75
E8
86.3
126.8
139.5
140.0
145.0
last row
1,172 lb
2.75
FOR NATOMAS STRUCTURAL (letter 26-117, par. 5)
• Slope 30° from horizontal. Module 2.030 m (6'-8") up the slope, 2.435 m (8'-0") wide, 2.480 m (8'-1 5/8") center to center. Attached frames. No ballast.
• Operating weight per module: 78 kg collector + 24 kg frame + 4.1 L glycol = 106.3 kg = 234.3 lb. Four posts each, 59 lb dead load per post before rails.
28.8 lb per foot of row.
• Tributary area 8.14 ft x 12 ft = 97.6 ft². 234.3 / 97.6 + 0.35 = 2.75 psf. Gaps of more than 12 ft are counted at 12 ft.
• Post lines 5'-0" apart are assumed. Confirm against the CF-30 foot spacing from Corvane before setting posts.
• R-102 does not show the joist direction. The joists are taken to run north-south at 5 ft, because the 40 ft grid divides by 5 and the 36 ft grid does not. Post
stations along each row then go on joist lines (E 25, 30, 35 ...), with a rail between post and frame. If the joists run east-west, tell us and the rows will be
moved to suit.
• Pipe outside Zone 1: 2-1/2" steel 10.1 lb/ft, 2" copper 5.0 lb/ft, SC-1 4.5 lb/ft each line. Limit 12 lb/ft each.
TYPICAL STRING CONNECTION
Not to scale. Cold header on the outer side, hot header on the inner side of block W. Block E is mirrored.
1
2
3
4
5
TE
V-W1
CBV-W1
hose
hose
VO-W1 LO
DV-W1 NC, capped
TE-1 on W1, TE-2 on E1 only
COLD HEADER
HOT HEADER
3/4" Type L copper, brazed, 2 in mineral wool, aluminum jacket. Set each CBV to 2.6 gpm (10 L/min). CBV carries test ports. VO is locked open: close it only
with the string covered and drained, or the string has no relief. Confirm the port positions with Corvane.
SECTION THROUGH TWO ROWS, LOOKING WEST
Scale 1/4" = 1'-0". South is on the left.
ROOF MEMBRANE EL. 28'-0"
5'-0"
7'-0"
12'-0" ROW PITCH
6'-0"
6'-0" aisle
30°
Top of manifold about 4'-8"
above membrane
Front edge 1'-0" clear, set
by post height, by others
SOLAR STORAGE YARD, PLAN
Scale 1" = 5'-0". Free area 26'-0" x 13'-0". Orientation along the east wall to be set on site.
EAST WALL OF BUILDING, MECHANICAL ROOM BEHIND
TK-1 (cooler)
T-85, 8,000 gal working
10'-10" dia x 14'-9" high
TK-2 (hotter)
T-85, 8,000 gal working
10'-10" dia x 14'-9" high
10'-10"
2'-0"
10'-10"
26'-0"
1'-2" each end
13'-0" (tank 10'-10", 1'-1" each side)
TANK UNDER PIPE RACK
Elevation, 1/8" = 1'-0".
EXISTING PIPE RACK
14'-9"
15'-0" clear
Tank notes. 1. T-85 is the largest tank that fits: T-100 is 15'-4" high and will not go under the rack. 2. Only 3 in is left above the tank. Run the vent, high level switch and manway off the side or off the
top outside the rack line, and slide the tanks in from the open side. 3. Filled, each tank weighs about 70,000 lb. The slab is cleared for filled tanks to 16 ft (26-117 par. 4). 4. Nozzles: 3" bottom, 3" top,
4" crossover, 2" drain with capped hose end, 4" screened vent. 5. Set the fill level so the water can grow 190 gal per tank as it warms.

--- page 3 of 6 ---
CVH FACILITIES ENGINEERING
Linen Services Center, 8350 Elder Creek Road, Sacramento
E-2631 LSC SOLAR PROCESS HOT WATER
FLOW DIAGRAM
Scale: None
Rev 0, 2026-08-18. For committee and pricing. Not for construction.
Drawn: ________  Checked: ________  Engineer of record: ________
M-501
3 of 6
ROOF, EL. 28'-0"
MECHANICAL ROOM AT GRADE (SOLAR EQUIPMENT)
YARD SLAB, EAST WALL
HOT WATER PLANT (EXISTING EQUIPMENT SHOWN GREY)
W1 (5 modules)
W2 (5 modules)
W3 to W7, same
W8 (5 modules)
V-W1
CBV-W1
VO-W1 LO
E1 (5 modules)
E2 (5 modules)
E3 to E7, same
E8 (5 modules)
V-E1
CBV-E1
VO-E1 LO
MV-2 NC
MV-3 NC
MV-1 NC
TE
1
TE
2
2" TO BLOCK W
2-1/2"
2" FROM BLOCK W
SE
1
sun sensor, 30° plane
TE
14
outdoor air
2-1/2"
2
EXPANSION LINE
1-1/4", NO VALVES
SC-1 STAGNATION COOLER
2 x 60 ft finned pipe, natural draft, no fan. 152 MBH at 300 °F steam, 100 °F air
9
CT-1
119 gal
bare steel,
cools glycol
ET-1
422 gal
air 24 psig
V-23 LO, no handle
PT
1
TE
13
PI
5
RV-1
SET 75 psig
1,000 MBH
RELIEF TO GT-1, 1-1/4"
GT-1
120 gal
vented, 40% PG
LSL
1
P-4
hand start
V-24 NC
CV-5
AS-1
air + dirt
MV-4 NC
V-3 LO
TE
3
HX-3
820 MBH
plate, 316
V-4 LO
TE
4
V-1
STR-1
P-1
53 gpm, 52 ft
VFD
CV-1
V-2
FT
1
1
PI
1
PI
2
2-1/2"
V-7
TE
6
2-1/2" STAINLESS
4
V-8
CV-2
P-2
49 gpm, 24 ft, VFD
V-6
V-5
STR-2
TE
5
3
3" STAINLESS
PI
PI-3
vent, screened
TK-2
T-85, 8,000 gal
190 °F MAX
hotter
vent, screened
TK-1
T-85, 8,000 gal
190 °F MAX
cooler
4" CROSSOVER
V-13
V-12
TE
10
TE
9
TE
8
TE
7
LT
2
LT
1
LSHH
1
DV-2 NC, capped
DV-1 NC
V-11
V-14
V-15
5
3" STAINLESS
P-3
110 gpm, 65 ft, VFD
V-9
CV-3
PT
2
dP, TV-1
V-10
FO-1  1" min. flow
PI
6
PI
7
PI
8
PI
4
PI
9
PI
10
PI
11
XV-2, FC
S
CITY WATER
65 °F avg
BFP (E)
HX-2 (E)
new bundle
Nov 2026
plant wastewater in and out (E)
TE
11
6
CV-4
3" HX-2 WATER, 114 °F avg
V-17
V-21
M
LV-1, FC
S
XV-1, FC
V-22
3" FILL TO TK-1, HELD ON LEVEL
10
V-16
TV-1
M
holds 135 °F
spring return: hot port shut
V-18
TE
12
TSH
1
FT
2
7
WH-1 (E)
DC-450
140 °F INLET
MAXIMUM
TSH-3 (E)
8
162 °F TO WASHERS (E)
V-19 NC   TV-1 bypass, HX-2 water only
SCP-1 SOLAR CONTROL PANEL
BACnet to BAS. All yellow instruments,
VFDs, LV-1, TV-1, XV-1, XV-2. See M-602
Stream
Size
Normal gpm
High gpm
Design °F
Highest °F
1
Glycol to field
2-1/2"
42
53
151
170
2
Glycol from field
2-1/2"
42
53
193
196
3
Tank water to HX-3
3"
39
49
140
170
4
Tank water from HX-3
2-1/2"
39
49
182
184
5
Tank water to TV-1
3"
0 to 57
110
145
184
6
HX-2 water
3"
57
110
114
118
7
Mixed water to WH-1
3"
57
110
135
139
8
Hot water to washers (E)
exist.
57
110
162
162
9
Expansion line
1-1/4"
0
12 burst
ambient
300 steam
10
Fill to TK-1
3"
0 to 57
110
114
118
Glycol 40% propylene. Cold fill 27 psig at PT-1. Loop design 75 psig (RV-1), test 113 psig. Tank side vented.
Normal is 10 L/min per string, high is 12.5 L/min. Highest = worst clear summer weekend, ordinary closure.
SYMBOLS
Isolation valve, open
Same, normally closed (NC)
Balancing valve CBV
Control valve, powered
Check valve
Instrument wired to SCP-1
LO = locked open. FC = closes on power or signal loss. (E) = existing. PI = local gauge. MV = manual vent, capped.
A broken line passes under, no connection. Every PI tap has a test port. Colors: blue glycol cold, red glycol hot, orange expansion, green tank water, grey existing.
Flow path. Glycol: P-1, field, AS-1, HX-3, P-1. Tank water: TK-1 bottom, P-2, HX-3, TK-2 top. Plant water: HX-2,
then LV-1 into TK-1, crossover, TK-2 top, P-3, TV-1, WH-1. Whatever TV-1 does not take from the tanks comes
straight from HX-2. On any fault TV-1 goes to HX-2 water and the plant runs as it does today.

--- page 4 of 6 ---
CVH FACILITIES ENGINEERING
Linen Services Center, 8350 Elder Creek Road, Sacramento
E-2631 LSC SOLAR PROCESS HOT WATER
EQUIPMENT SCHEDULE
Scale: None
Rev 0, 2026-08-18. For committee and pricing. Not for construction.
Drawn: ________  Checked: ________  Engineer of record: ________
M-601
4 of 6
EQUIPMENT SCHEDULE
Tag
Qty
Equipment
Duty and size
Construction and limits
Location
Remarks
COL-W1 to W8, E1
to E8
80
Evacuated tube collector, Corvane
CD-21, frame CF-30
53.2 ft² (4.94 m²) gross each. 16 strings of 5 in series. 30° slope, facing
south. 2.6 gpm (10 L/min) per string normal, 3.3 (12.5) high, 1.7 (6.5)
minimum
145 psig (10 bar). 234 lb (106 kg) operating with frame.
Dry collector reaches 547 °F (286 °C)
Roof, Zone 1
Positions on M-101 and M-102. No substitutes: TH-30 may
not be mixed
P-1
1
Solar loop pump, inline, VFD
53 gpm at 52 ft, 40% propylene glycol. Normal running 42 gpm. 1.2 bhp,
2 hp motor
125 psig, 250 °F. Mechanical seal for glycol, EPDM-free
Mechanical room
Minimum speed stop at 52% of full flow (1.7 gpm per string)
P-2
1
Tank side pump, inline, VFD
49 gpm at 24 ft, water to 190 °F. 0.5 bhp, 1 hp motor
Stainless or bronze wetted parts. NPSH required under
10 ft
Mechanical room
Tank is vented. Set pump below tank outlet
P-3
1
Preheat transfer pump, VFD
110 gpm at 65 ft, water to 190 °F. 3.0 bhp, 5 hp motor
Stainless or bronze wetted parts. NPSH required under
10 ft
Mechanical room
Head assumes 20 psig at WH-1 inlet. Check HX-2 outlet
pressure on site first. FO-1 keeps 20 gpm minimum
P-4
1
Glycol fill pump, hand start
5 gpm at 90 ft
125 psig
Mechanical room
No automatic makeup (par. 5.2)
HX-3
1
Solar heat exchanger, plate, single
wall
820 MBH. Glycol 42 gpm 193 to 151 °F. Water 39 gpm 140 to 182 °F.
UA 77 MBH/°F, about 170 ft². 10 ft maximum drop each side at high flow
316 stainless plates. 125 psig, 300 °F. Brazed, or
gaskets rated for glycol at 300 °F
Mechanical room
Tag is HX-3 because HX-2 is the wastewater reclaimer
TK-1, TK-2
2
Solar storage tank, size T-85
8,000 gal working each, 16,000 gal total. In series by a 4 in crossover.
Inlet diffusers top and bottom
Vented, stainless lined, factory insulated. 190 °F
maximum. 10'-10" dia, 14'-9" high
Yard slab
3 in under the pipe rack. Side or offset nozzles
AS-1
1
Air and dirt separator
53 gpm, 2-1/2 in
125 psig, 300 °F. Valved hand vent
Mechanical room
Hot leg, ahead of HX-3
ET-1
1
Expansion tank, full acceptance
bladder
422 gal (1,600 L). Needs 303 gal. Precharge 24 psig, cold fill 27 psig
ASME, 125 psig, bladder for propylene glycol, 160 °F or
better
Mechanical room floor
Takes the whole field as steam. On the slab, not the
mezzanine
CT-1
1
Cooling tank ahead of ET-1
119 gal
ASME, 125 psig, bare steel, top in and bottom out
Mechanical room floor
Keeps hot glycol off the bladder. Guard it
SC-1
1
Stagnation cooler, finned pipe, natural
draft
152 MBH at 300 °F steam and 100 °F still air. 2 lines of 60 ft, 1-1/4 in
tube, 4-1/4 in aluminum fins
125 psig, 350 °F. 4.5 lb/ft each line
Roof, N 161.6 and 164 No fan, use permit condition 14. Falls toward PC-1. Maker to
confirm rating. Perforated guard
RV-1
1
ASME relief valve
Set 75 psig. 1,000 MBH or more. 1 x 1-1/4 in
Rated for glycol and steam
Mechanical room
No valve between RV-1 and the collectors. Discharge to GT-1
GT-1
1
Glycol fill and catch tank
120 gal, with level gauge and LSL-1
Vented, stainless, 210 °F
Mechanical room
Label fluid, concentration and date (par. 5.3)
TV-1
1
Three-way mixing valve, WH-1 inlet
110 gpm, Cv 50, holds 135 °F
Spring return: hot port shut on loss of power
At WH-1 inlet
WH-1 locks out above 140 °F inlet
LV-1, XV-1
1 each
Tank fill level valve and shutoff
110 gpm, 3 in
Both close on loss of power
Fill line to TK-1
XV-1 closes on high-high level
XV-2
1
Hot water safety shutoff
110 gpm, 3 in
Closes on loss of power
P-3 discharge
Tripped by TSH-1 at 139 °F, hard wired
SCP-1
1
Solar control panel
See M-602
BACnet to BAS
Mechanical room
Restarts by itself after a power loss
Glycol
440 gal
Inhibited propylene glycol, 40%, high
temperature solar grade
396 gal in the loop plus 10%
Protects to about -6 °F
Factory mixed. Never top up with water
Pipe. Glycol 2 in and smaller: Type L copper, brazed. Glycol 2-1/2 in: Schedule 40 black steel, welded. Tank side and tie-in: 304L stainless, Schedule 10S. Insulation. Glycol: 2 in mineral wool, aluminum jacket outdoors.
Tank side: 1-1/2 in, aluminum jacket outdoors. CT-1 and SC-1: none. Supports: by others.

--- page 5 of 6 ---
CVH FACILITIES ENGINEERING
Linen Services Center, 8350 Elder Creek Road, Sacramento
E-2631 LSC SOLAR PROCESS HOT WATER
INSTRUMENTS AND SEQUENCE
Scale: None
Rev 0, 2026-08-18. For committee and pricing. Not for construction.
Drawn: ________  Checked: ________  Engineer of record: ________
M-602
5 of 6
CONTROL POINTS (price from this list and M-501)
Tag
Service
Type
Range
Signal
TE-1, TE-2
Collector outlet, strings W1 and E1
RTD, metal sheathed cable
0 to 600 °F
AI x 2
TE-3
Glycol into HX-3
RTD in well
0 to 350 °F
AI
TE-4
Glycol out of HX-3
RTD in well
0 to 350 °F
AI
TE-5
Tank water into HX-3
RTD in well
0 to 250 °F
AI
TE-6
Tank water out of HX-3
RTD in well
0 to 250 °F
AI
TE-7, TE-8
TK-1 bottom, top
RTD in well
0 to 250 °F
AI x 2
TE-9, TE-10
TK-2 bottom, top
RTD in well
0 to 250 °F
AI x 2
TE-11
HX-2 outlet
RTD, matched pair with TE-12
0 to 250 °F
AI
TE-12
WH-1 inlet, mixed
RTD, matched pair with TE-11
0 to 250 °F
AI
TE-13
Glycol out of CT-1
RTD in well
0 to 350 °F
AI
TE-14
Outdoor air
RTD, shaded
0 to 130 °F
AI
SE-1
Sun on the 30° plane
Pyranometer
0 to 1,400 W/m²
AI
FT-1
Glycol flow
Magnetic or vortex
0 to 80 gpm
AI
FT-2
WH-1 inlet flow
Existing meter HW_FLOW_GPM
existing
BACnet
PT-1
Loop pressure at ET-1
Transmitter
0 to 100 psig
AI
PT-2
P-3 discharge, against HX-2 line
Differential transmitter
±30 psi
AI
LT-1, LT-2
TK-1, TK-2 level
Hydrostatic
0 to 15 ft
AI x 2
LSHH-1
TK-1 high-high level
Float switch
DI, hard wired to XV-1
LSL-1
GT-1 low level
Float switch
DI
TSH-1
WH-1 inlet high limit
Aquastat, 139 °F, hand reset
DI, hard wired to XV-2,
P-3
P-1, P-2, P-3
VFDs
Start, status, speed, fault
DO, DI, AO, DI x 3
TV-1
Mixing valve, spring return
Modulating, with position
AO, AI
LV-1
Tank fill, fails closed
Modulating
AO
XV-1, XV-2
Shutoffs, fail closed
Two position, with end switch
DO, DI x 2
WH-1 gas
Submeter WH1_GAS_CFH
Existing
existing
BACnet
Hand instruments, not wired: PI-1 to PI-11 pressure gauges with snubbers and test ports. BAS: 21 analog in, 5 analog out, 5 digital out,
11 digital in, 2 existing points, plus calculated heat and therms.
Savings meter. Solar heat = FT-2 x 8.33 x 60 x (TE-12 - TE-11). Therms = gas WH-1 would burn at TE-11 less gas at TE-12, both from
DC-450 table 4-2, summed every hour. Report monthly. The HX-2 savings (E-2618) stay out of it because TE-11 is after HX-2.
SEQUENCE OF OPERATION
1. Start and stop. P-1 starts at minimum speed when SE-1 is above 150 W/m² and the hotter of TE-1 and TE-2 is 12 °F above TE-5. P-2 starts
when TE-3 is 5 °F above TE-5. Both stop when TE-3 is less than 4 °F above TE-5 for 5 minutes. The 12 on, 4 off in the August 6 e-mail is kept.
2. Speed. P-1 runs at 10 L/min per string (42 gpm at FT-1) and slows in weak sun, never below 6.5 L/min per string (27.5 gpm). P-2 follows so
that the water rise equals the glycol drop. When TE-5 passes 160 °F both go to high speed (53 and 49 gpm). This keeps TE-6 under 190 °F late
on a Sunday.
3. Weekend. Storage carries an ordinary closure. No action and no setpoint change. Delete the night cooling block (item 4 of the August 6
e-mail). These tubes are vacuum insulated. A full night of pumping would cool 16,000 gal by about 3 °F, not 30 °F, and burn pump power.
4. Tank high limit. Alarm when TE-6 reaches 186 °F. At 190 °F stop P-1 and P-2 and set SHUTDOWN. The field boils, SC-1 condenses, ET-1
takes the glycol. Expected on up to three holiday closure days a year. Send an information message, not a call-out.
5. Restart after shutdown or power loss. Hold P-1 off until all are true: sun has been below 20 W/m² for 2 hours, TE-1 and TE-2 are under 250
°F, PT-1 is above 24 psig. Then release to automatic. A power cut shorter than 3 minutes restarts at once if TE-1 and TE-2 are under 250 °F. No
operator action.
6. Tie-in. When FT-2 shows flow and TE-10 is 2 °F above TE-11, P-3 runs to hold PT-2 at zero, so both ports of TV-1 see equal pressure. TV-1
holds TE-12 at 135 °F. When the tanks are cooler than HX-2 water, TV-1 closes the hot port and P-3 stops.
7. WH-1 protection. If TSH-1 reaches 139 °F, XV-2 closes and P-3 stops by hard wire, and TV-1 springs to HX-2 water. WH-1 never sees more
than 140 °F. WH-1 controls are not changed.
8. Tank level. LV-1 holds LT-1 at the cold set level while P-3 runs and stays closed otherwise, so the water can grow in a weekend warm-up.
LSHH-1 closes XV-1. No drain or overflow valve is automatic. Nothing goes to sewer.
9. Cold weather. Glycol side: none needed to -6 °F. Tank side: below 35 °F at TE-14, run P-2 for 5 minutes each hour.
10. Alarms. PT-1 below 20 or above 65 psig. LSL-1. TE-13 above 160 °F. P-1 running with FT-1 below 25 gpm. TE-6 above 186 °F. TSH-1.
LSHH-1. VFD fault. Any sensor out of range.
11. Holding the collectors off. Never close V or VO valves, or stop P-1 at noon, for convenience. To service the field, work before sunrise or
cover the collectors.
WHAT THE PANEL SHOULD SHOW
State
P-1
P-2
P-3
TV-1 hot port
When
Collect and serve
on
on
on
modulating
Working day with sun
Collect only
on
on
off
shut
Saturday after 1 pm, Sunday, holiday
Serve only
off
off
on
modulating
Early morning, evening
Plant on HX-2 water
off
off
off
shut
Tanks cool, or any tie-in fault
SHUTDOWN
off
off
as needed
as needed
Tanks full, or power lost in sun

--- page 6 of 6 ---
CVH FACILITIES ENGINEERING
Linen Services Center, 8350 Elder Creek Road, Sacramento
E-2631 LSC SOLAR PROCESS HOT WATER
VALVES, DEPARTURES FROM 23 21 13
Scale: None
Rev 0, 2026-08-18. For committee and pricing. Not for construction.
Drawn: ________  Checked: ________  Engineer of record: ________
M-603
6 of 6
VALVE SCHEDULE
Tag
Service
Size
Type
Normal
V-W1 to W8, V-E1 to E8
String inlet
3/4 in
Ball, 400 °F seats
Open
CBV-W1 to W8, E1 to E8
String balancing, with test ports
3/4 in
Balancing, 300 °F
Set 2.6 gpm
VO-W1 to W8, E1 to E8
String outlet
3/4 in
Ball, metal seat, 600 °F
Locked open
DV-W1 to W8, E1 to E8
String drain
1/2 in
Ball, capped
Closed
MV-1 to MV-3
Roof vents
1/2 in
Needle, capped
Closed
MV-4
AS-1 hand vent
1/2 in
Needle, capped
Closed
V-1, V-2
P-1
2-1/2 in
Butterfly, 300 °F
Open
V-3, V-4
HX-3 glycol
2-1/2 in
Butterfly, 300 °F
Locked open
V-5, V-6
P-2
3, 2-1/2 in
Ball or butterfly, 250 °F
Open
V-7, V-8
HX-3 tank side
2-1/2 in
Ball or butterfly, 250 °F
Open
V-9, V-10
P-3
3 in
Butterfly, 250 °F
Open
V-11, V-14
Tanks to and from HX-3
3, 2-1/2 in
Butterfly, 250 °F
Open
V-12, V-13
Crossover
4 in
Butterfly, 250 °F
Open
V-15, V-16
TK-2 draw, TK-1 fill
3 in
Butterfly, 250 °F
Open
V-17, V-18
TV-1 cold and hot
3 in
Butterfly, 250 °F
Open
V-19
TV-1 bypass, HX-2 water
3 in
Butterfly
Closed
V-21, V-22
LV-1 and XV-1
3 in
Butterfly
Open
V-23
ET-1 service
1-1/4 in
Ball, handle removed
Locked open
V-24
Glycol fill
3/4 in
Ball
Closed
DV-1, DV-2
Tank drains
2 in
Ball, capped hose end
Closed
CV-1
P-1 discharge
2-1/2 in
Silent check, metal seat
Flow to field
CV-2, CV-3
P-2, P-3 discharge
2-1/2, 3 in
Silent check
Flow from pump
CV-4
HX-2 outlet
3 in
Silent check
Flow to WH-1
CV-5
P-4 discharge
3/4 in
Check
Flow to loop
STR-1, STR-2
P-1, P-2 suction
2-1/2, 3 in
Y strainer, 20 mesh
In line
FO-1
P-3 minimum flow to TK-2
1 in
Orifice, 20 gpm at 60 ft
Open
Tank drain-down. A tank holds 8,000 gal. Let it cool to plant temperature and clear it with the discharge permit holder
before any of it goes to the sewer (R7). Plan it for winter.
DEPARTURES FROM ENGINEERING STANDARD 23 21 13 (par. 1.5)
Par.
Used here
Reason
1.1
Glycol loop limited to 75 psig by RV-1 and tested at 113 psig (1.5 x 75) for 4 hours
with the 40% glycol mix, not water. Tank side piping tested to par. 1.1 with the tanks
isolated.
188 psig is above the collector limit of 145 psig. Water left in the U-tubes would
dilute the glycol.
1.2
Velocity below 2 ft/s in the last taps of each header, in SC-1 and in the expansion
line.
Flow falls to one string at the header ends. Smaller pipe there would pass the 4 ft
per 100 ft limit. The expansion line has no flow in normal running.
2.1
2 in and smaller on the glycol loop: Type L copper, brazed (BCuP), no soft solder.
The field reaches about 300 °F as steam and up to 547 °F at a dry collector. 95-5
solder melts at about 450 °F and is weak well below that.
2.2
Glycol, 2-1/2 in: Schedule 40 black steel, welded or flanged with graphite gaskets.
No grooved EPDM couplings. Tank side, all sizes: 304L stainless, Schedule 10S.
EPDM couplings are not rated for stagnation steam. The tanks are vented, so their
water carries oxygen and would rust black steel.
2.3
Final connections at collectors: corrugated stainless hose with metal seats.
EPDM and PEX fail at stagnation temperature.
2.4
Vents, drains and gauge nipples on glycol: brass or stainless.
Hot glycol strips zinc and the zinc uses up the corrosion inhibitor.
3.1
2 in mineral wool on the whole glycol loop, with high temperature removable covers
on valves.
Flexible elastomeric is limited to about 220 °F.
3.2
Outdoor jacket: 0.016 in stucco aluminum, banded.
White PVC softens at about 150 °F and turns brittle in sun.
4.1
Manual vents with capped, normally closed valves at roof high points. One air and
dirt separator AS-1 at grade.
A float vent would let steam out and empty the loop the first time the field boils.
4.2
ET-1 sized for glycol expansion from 40 °F plus the full contents of the collectors
and hot headers as steam. Connected at the field outlet through SC-1 and CT-1, not
at the pump suction.
A tank sized for water expansion alone would lift the relief valve at the first
stagnation. The field must be able to empty toward the tank, past the cooler.
4.3
RV-1 discharges to the glycol tank GT-1, not to the floor drain.
OPR R7: no glycol to sewer.
4.4
No valve between the collectors and RV-1. ET-1 has one locked open service valve.
String outlet valves and HX-3 glycol valves are locked open.
A closed valve would cut the collectors off from their relief. The ASME code does
not allow it.
5.1
Inhibited PROPYLENE glycol, 40% by volume, high temperature solar grade,
factory mixed.
HX-3 is single wall and the glycol is at higher pressure than the water that washes
hospital linen. Ethylene glycol is toxic, and ordinary inhibitors break down at
stagnation temperature. Protects to about -6 °F; the typical year low is 29 °F.
Followed as written: 1.3, 1.4, 3.3, 4.5, 5.2 (hand-started feed, low level alarm, no automatic makeup), 5.3, 6.1 (a balancing valve on each string) and 6.2.
```

## E-2631\_LSC\_solar\_memo.docx

[Open the file](output/E-2631_LSC_solar_memo.docx) · Word document, 91 KB

**Memo**

**To** Helen Henry, LSC plant manager; Barbara Sandoval, Capital Planning

**From** Facilities Engineering, for Andrea Webb, Energy Programs

**Date** August 18, 2026

**Subject** E-2631, solar hot water at the linen plant: what it will save and how it will run

**The solar system will save about 10,700 therms of gas a year. That is 16% of the gas the plant will use for hot water, not the 50% the committee was told in June.** No system on this site that only preheats water for WH-1, the gas water heater, can reach 50%. We recommend that the committee replace the 50% target with 10,700 therms a year before it votes on August 20.

The figure is for a typical weather year. Plan on 9,700 to 11,800 in any one year. In summer the system covers about a quarter of the hot water gas, in midwinter about 7%.

##### Gas burned for hot water, therms a year

(picture)

##### Why it is not 50%

- **The heat recovery project goes first.** The new HX-2 bundle goes in this November and saves about 23,900 therms a year. Barbara already signed for that under E-2618, so we do not count it again. It also means the water reaching the solar system is already warm, about 114 °F.

- **WH-1 sets a ceiling.** It locks out if the water entering it is above 140 °F, and the washers need 162 °F. It must always add the last 22 degrees, and it is less efficient on warm water. Even an endless supply of free 140 °F water would save only 48%.

- **Sundays set the size.** The plant is closed from Saturday 1 pm to Monday 4 am, but the sun still shines. The heat has to fit in the tanks. The largest tanks that fit under the yard pipe rack hold 16,000 gallons, and they can take the output of 80 collectors. The roof could hold 90, for about 1,400 more therms, but then the system would boil on ordinary summer Sundays.

##### What will be built

Eighty Corvane CD-21 collectors in 16 rows at a 30° tilt on the west half of the roof. Glycol, an antifreeze, carries the heat down to an exchanger in the mechanical room. The heat is stored in two 8,000-gallon water tanks in the yard. Warm tank water then feeds WH-1. WH-1 stays and can carry the whole plant with no sun. There are no fans and nothing goes to the sewer.

##### What Helen will have to live with

- **Nothing to do on a normal day or weekend.** The system starts, stops and looks after itself. In the worst clear summer weekend we tested, the tanks reach 184 °F against a limit of 190 °F.

- **It will boil on one to three holiday closures a year.** With two closed days in a row and full sun (Memorial Day, Labor Day, some July 4ths), the tanks fill and the collectors boil dry. The design expects this. Steam is cooled on the roof, the glycol waits in a tank, and it refills after sunset. The panel will report it. Nobody needs to come in. The first is likely to be July 4 and 5, 2027.

- **A power cut on a sunny day does the same thing.** There is no generator. Solar is back the next morning. Hot water for the washers does not depend on it.

- **Do not switch the solar pump off in daylight or close valves on the roof.** Work on the collectors before sunrise or with covers on.

- **Hot surfaces and hot water.** Monday’s tank water can be 184 °F. The roof cooler can reach 300 °F after a shutdown. Both need signs and guards.

- **Upkeep.** Wash the collectors with low-pressure water twice a year because of the dryer lint. Test the glycol every year, after Labor Day. Never top it up with water.

- **Less yard.** The tanks fill the free area and stand 3 inches under the pipe rack. Draining one means letting 8,000 gallons cool and clearing it with Melissa Watkins first.

##### Decisions we made

| **Decision**                               | **Why**                                                                                                                                                                                                                                                                           |
|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Corvane CD-21, not Thermavane TH-30        | The roof is limited by weight. For the same weight CD-21 collects nearly twice the heat. TH-30 would save about 9,000 therms with the roof full.                                                                                                                                  |
| 80 collectors, not 90                      | It keeps ordinary summer weekends from boiling, with 6 °F to spare.                                                                                                                                                                                                               |
| Savings counted after HX-2                 | HX-2 will be running seven months before solar starts. Counting from last year’s gas would claim the same therms twice.                                                                                                                                                           |
| No night cooling on weekends               | The controls contractor proposed running the pumps at night to cool the tanks, as at the Roseville clinic. These collectors are vacuum insulated. A night of pumping would cool the tanks 3 °F, not the 30 °F expected. It is deleted.                                            |
| Water to WH-1 held at 135 °F               | This keeps 5 °F below the lockout. If the control fails, WH-1 gets the same water it would get without solar.                                                                                                                                                                     |
| No solar bypass around WH-1                | It would add less than 2% to the savings and needs extra safety controls.                                                                                                                                                                                                         |
| 13 departures from the CVH piping standard | The standard is written for ordinary heating loops and its materials would fail when this one boils. The biggest: non-toxic glycol, welded or brazed pipe, a much larger expansion tank, and relief to a glycol tank instead of the floor drain. All are listed on drawing M-603. |

##### Still to confirm before anything is ordered

- **Jeremy Porter, Natomas:** which way the roof joists run. We assumed north-south. If not, the rows move.

- **Corvane:** frame foot spacing and pipe connection positions.

- **Halvorsen, maker of WH-1:** efficiency at low fire. The manual gives none below 30% input and WH-1 will often run near 20%. A worse figure would change the savings.

- **HX-2:** the solar works if the bundle is late, and saves slightly more until it arrives.

Cost, structural steel and electrical are not covered here. The calculations and drawings are sent with this memo.
