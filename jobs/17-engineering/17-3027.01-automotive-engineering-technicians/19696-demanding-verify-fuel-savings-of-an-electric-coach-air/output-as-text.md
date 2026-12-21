# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RB-26-071\_Coach\_2217\_calculations.xlsx

[Open the file](output/RB-26-071_Coach_2217_calculations.xlsx) · Excel workbook, 1,010 KB

**Sheet: Read me**

| Coach 2217 electric A/C: calculation workbook |   |
|---|---|
| Job | RB-26-071, agreement MRL-2026-014, Exhibit C. Coach 2217, chassis dyno Cell 2, May 11 to June 25, 2026. |
| Purpose | Shows how every number in the report comes from the test runs, the fuel certificates and the engine hours. |
| To trace a number | Start at Answers. Each line links to the cell that calculates it. That cell is a formula on the sheets below, back to Runs, and Runs reads the two log sheets. |
| Colours | Blue text: typed in from a source document. Black text: formula. Yellow cell: a result used in the report. |
| Units | US gallons at 60 F of the Phase 2 fuel (no biodiesel). Btu/h net cooling. Ranges are 95 percent. |
| Sheet | What it holds |
| Answers | Every result in the report, with a link |
| Adjustments | Each adjustment and judgment, with the reason (Exhibit C, 7.1) |
| Inputs | Certificates, Exhibit C weights, temperature shares, probe calibration |
| Runs | One row per test run: fuel, cooling, water, pack |
| Pack correction | Fuel owed for energy taken from the pack |
| Fuel rates | Average rate for each mode and condition, same fuel, pack at zero |
| G5.1 AC fuel | Guarantee 5.1 |
| G5.2 Cooling | Guarantee 5.2 and the humidity probe check |
| Generator drag | Extra fuel with the A/C off, and the belt-off check |
| Coach by mode | Annual saving for each coach and mode |
| Fleet | Annual saving, range and decision for each coach; guarantee 5.3 |
| Corvane check | The July 8 figures reproduced |
| Bridge | 732 gallons to the test result |
| Uncertainty | How the ranges were worked out; other choices |
| Log Phase 1, Log Phase 2 | 10-second cell logs |

**Sheet: Answers**

| Every result in the report, and where it is calculated |   |   |   |   |
|---|---|---|---|---|
| Values are live links. Follow the cell named in column D, then follow its formula back to Runs and to the 10-second logs. |   |   |   |   |
| Q | Result | Value | Where calculated | Runs or data behind it |
| 1 | 5.1 A/C fuel reduction (40% required) | 0.4546 | G5.1 AC fuel, F20 | All matrix runs |
| 1 | plus or minus | 0.0222 | Uncertainty, C36 |   |
| 1 | result | Met | G5.1 AC fuel, F22 |   |
| 1 | 5.2 Net cooling at Condition A, idle (95% required) | 1.545 | G5.2 Cooling, F6 | P1-10 to 12, P2-10 to 12 |
| 1 | 5.2 Net cooling at Condition A, urban (95% required) | 1.2612 | G5.2 Cooling, F7 | P1-16, 17R, 18, P2-16 to 18 |
| 1 | 5.2 Net cooling at Condition A, suburban (95% required) | 1.0215 | G5.2 Cooling, F8 | P1-22 to 24, P2-25 to 27 |
| 1 | 5.2 Net cooling at Condition A, highway (95% required) | 0.8854 | G5.2 Cooling, F9 | P1-04 to 06, P2-04 to 06 |
| 1 | electric net cooling, idle, Btu/h | 80305.7 | G5.2 Cooling, D6 |   |
| 1 | electric net cooling, urban, Btu/h | 84081.5 | G5.2 Cooling, D7 |   |
| 1 | electric net cooling, suburban, Btu/h | 86035.6 | G5.2 Cooling, D8 |   |
| 1 | electric net cooling, highway, Btu/h | 87374.9 | G5.2 Cooling, D9 |   |
| 1 | belt net cooling, idle, Btu/h | 51977.3 | G5.2 Cooling, B6 |   |
| 1 | belt net cooling, urban, Btu/h | 66667 | G5.2 Cooling, B7 |   |
| 1 | belt net cooling, suburban, Btu/h | 84225.7 | G5.2 Cooling, B8 |   |
| 1 | belt net cooling, highway, Btu/h | 98687.3 | G5.2 Cooling, B9 |   |
| 1 | plus or minus, highway | 0.015 | Uncertainty, C44 |   |
| 1 | result | Not met | G5.2 Cooling, H10 |   |
| 1 | 5.3 Average annual saving, gal (400 required) | 339.145 | Fleet, H45 | All matrix runs; FY26 hours |
| 1 | result | Not met | Fleet, H47 |   |
| 1 | 5.1 if generator drag counted as A/C fuel | 0.3798 | G5.1 AC fuel, F25 |   |
| 2 | Average saving per coach, gal/yr | 339.145 | Fleet, H40 |   |
| 2 | plus or minus (95%) | 53.5656 | Uncertainty, C17 |   |
| 2 | chance the average is 400 or more | 0.0115 | Uncertainty, C18 |   |
| 2 | Total of 35 coaches, gal/yr | 11870.1 | Fleet, H41 |   |
| 2 | Each coach | 471.179 | Fleet, H5 | Fleet column H, one row per coach (first coach shown) |
| 2 | Average engine hours | 3019.68 | Fleet, F40 |   |
| 2 | Average cooling hours | 1359.82 | Fleet, G40 |   |
| 2 | Added per 100 hours moved from below 60 F to the cooling range | 38.1907 | Uncertainty, C48 |   |
| 2 | Generator drag, idle, gal/h | 0.0315 | Generator drag, D6 |   |
| 2 | Generator drag, urban, gal/h | 0.0437 | Generator drag, D7 |   |
| 2 | Generator drag, suburban, gal/h | 0.067 | Generator drag, D8 |   |
| 2 | Generator drag, highway, gal/h | 0.0858 | Generator drag, D9 |   |
| 2 | Generator drag, highway, belt-off check, gal/h | 0.0742 | Generator drag, E16 | P2-01 to 03, P2-19 to 21 |
| 3 | Corvane saving, reproduced, gal/yr | 731.745 | Corvane check, D20 | Same runs |
| 3 | Bridge: Corvane, July 8 letter | 732 | Bridge, E6 |   |
| 3 | Bridge: Fuel owed for energy taken from the pack, which had been charged from the wall | -155.328 | Bridge, E7 |   |
| 3 | Bridge: Both phases put on the same fuel (heat per gallon) | -9.7901 | Bridge, E8 |   |
| 3 | Bridge: Actual cooling hours in place of 1,500 | -52.9542 | Bridge, E9 |   |
| 3 | Bridge: Actual mix of driving and weather in place of Exhibit C weights | 5.3954 | Bridge, E10 |   |
| 3 | Bridge: Generator drag during cooling hours | -81.1176 | Bridge, E11 |   |
| 3 | Bridge: Generator drag below 60 F, when the A/C is locked out | -99.0603 | Bridge, E12 |   |
| 4 | Chance that 2223 saves 300 or more | 0.4736 | Fleet, U24 | Fleet column U, one row per coach |
| 4 | Coaches to convert | 15 | Fleet, L42 | Fleet column L |
| 4 | Their total saving, gal/yr | 6669.76 | Fleet, H42 |   |
| 4 | Average saving if generator did not turn below 60 F, gal/yr | 438.205 | Fleet, P40 | Upper limit |

**Sheet: Adjustments**

| Adjustments and judgments (Exhibit C, 7.1) |   |   |   |   |
|---|---|---|---|---|
| No. | Adjustment | Reason | What was done | Where |
| 1 | Pack energy | The pack was on the shop charger before each A/C-on set and fed the A/C during the run (SOC fell up to 10.5 points in 20 minutes). MRL garages have no shore supply, so in service the engine supplies all of it. | Added fuel for net pack output in each A/C-on run, at the slope of fuel against generator output found in this test for each mode. The third repeats, when the pack had nearly settled, confirm it. | Pack correction; Runs AH-AN |
| 2 | Heat in the fuel | Phase 1 fuel had 10.2 percent biodiesel and 1.5 percent less heat per pound than Phase 2 fuel. | Phase 1 pounds multiplied by the ratio of net heats, then both phases divided by one density. Gallons are Phase 2 fuel at 60 F. On a fuel like Phase 1 every gallon figure would be 0.8 percent higher. | Inputs B10, B11; Fuel rates D |
| 3 | Supply humidity in Phase 2 | RH-04 was damaged on June 12 and replaced with RH-09, which reads low by a growing amount (3.1 %RH low at 57.6 percent). It worked at 73 to 83 percent, above its highest check point, and read 5 to 7 %RH low. Its "pass" was against a 3.5 %RH limit. | Supply humidity in Phase 2 worked back from the condensate weighed in each run. Temperatures and air flow are unchanged. The calibration trend and the fixed load bank give the same answer. | G5.2 Cooling rows 13-47; Runs AB-AG |
| 4 | Cooling scale factor | Required by Exhibit C 5.1. | Electric A/C fuel multiplied by belt cooling / electric cooling in each mode and condition. Used for 5.1 only. Annual fuel (5.3) uses the fuel actually burned. | G5.1 AC fuel H |
| 5 | Generator drag | The generator turns whenever the engine does. 5.3 is about fuel burned by the coaches, so drag counts in every engine hour. 5.1 is on less off within a phase, so by its wording drag does not count there. | Annual saving compares the full fuel rates of the two phases, A/C on and A/C off. | Generator drag; Coach by mode |
| 6 | Run P1-34 | Day tank topped off at about 10 min. | The 10 seconds containing the top-off (610 to 620 s) are left out; 1,190 s used. Its rate agrees with repeats 2 and 3. | Runs row 39 |
| 7 | Run P1-17 | Void: door interlock. Repeated as P1-17R. | Not used. | Runs row 21 |
| 8 | Runs P2-19 to P2-21 | Generator belt was off. The belt had squealed. Not matrix runs. | Not used in any average. Used as a check on the fuel match and the drag. Highway runs before (June 15) and after (June 23) fall on one line of fuel against generator output, so the squeal left no visible mark on the results. | Generator drag rows 13-20 |
| 9 | Outside temperature | Tests were at 65, 80 and 95 F; hours are in 5 F bands. | Straight line between tested temperatures at the middle of each band. Below 60 F, A/C off. | Inputs rows 25-32 |
| 10 | Retiring coaches | 2204 and 2212 retire in October and December 2026. | Kept in the 35-coach average, because 5.3 says so. Not recommended for conversion. | Fleet L, M |

**Sheet: Inputs**

| Inputs from the contract, certificates and calibration form |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed in from a source document. Black = formula. |   |   |   |   |   |   |   |   |   |   |
| 1. Fuel certificates |   |   |   |   |   |   |   |   |   |   |
| Item | Phase 1 (TC-26-3318) | Phase 2 (TC-26-4102) | Unit |   |   |   |   |   |   |   |
| Density at 60 F | 7.124 | 7.071 | lb/gal |   |   |   |   |   |   |   |
| Net heat of combustion | 18176 | 18452 | Btu/lb |   |   |   |   |   |   |   |
| Biodiesel content | 10.2 | 0.3 | % vol |   |   |   |   |   |   |   |
| Net heat per gallon | 129486 | 130474 | Btu/gal |   |   |   |   |   |   |   |
| Heat ratio, Phase 1 / Phase 2, per lb | 0.985 |   |   |   |   |   |   |   |   | Phase 1 lb x this = lb of Phase 2 fuel with the same heat |
| Reference fuel density (Phase 2 fuel) | 7.071 |   | lb/gal |   |   |   |   |   |   | All gallons are Phase 2 fuel (no biodiesel) at 60 F |
| 2. Exhibit C weights and limits |   |   |   |   |   |   |   |   |   |   |
| Mode | Weight |   | Condition | Weight |   |   |   |   |   |   |
| IDLE | 0.2 |   | A | 0.15 |   |   |   |   |   |   |
| URBAN | 0.15 |   | B | 0.5 |   |   |   |   |   |   |
| SUBURBAN | 0.25 |   | C | 0.35 |   |   |   |   |   |   |
| HIGHWAY | 0.4 |   |   |   |   |   |   |   |   |   |
| 5.1 A/C fuel reduction, at least | 0.4 |   |   |   |   |   |   |   |   |   |
| 5.2 Net cooling at Condition A, each mode, at least | 0.95 |   |   |   |   |   |   |   |   |   |
| 5.3 Average annual saving, gal, at least | 400 |   |   |   |   |   |   |   |   |   |
| Customer minimum per coach, gal/yr | 300 |   |   |   |   |   |   |   |   |   |
| 3. Share of each outside-temperature band given to each test condition |   |   |   |   |   |   |   |   |   |   |
| Straight line between the tested temperatures (65, 80, 95 F), using the middle of each 5 F band. Below 60 F the A/C is locked out, so the A/C-off rate applies. |   |   |   |   |   |   |   |   |   |   |
| Band | Below 60 F | 60-65 F | 65-70 F | 70-75 F | 75-80 F | 80-85 F | 85-90 F | 90-95 F | 95-100 F |   |
| Middle of band, F | off | 62.5 | 67.5 | 72.5 | 77.5 | 82.5 | 87.5 | 92.5 | 97.5 |   |
| Share to OFF | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Share to A | 0 | 0 | 0 | 0 | 0 | 0.1667 | 0.5 | 0.8333 | 1.1667 |   |
| Share to B | 0 | -0.1667 | 0.1667 | 0.5 | 0.8333 | 0.8333 | 0.5 | 0.1667 | -0.1667 |   |
| Share to C | 0 | 1.1667 | 0.8333 | 0.5 | 0.1667 | 0 | 0 | 0 | 0 |   |
| Alternative shares, used only as a sensitivity: nearest tested temperature |   |   |   |   |   |   |   |   |   |   |
| Nearest: OFF | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Nearest: A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |   |
| Nearest: B | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |   |
| Nearest: C | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 4. Supply-air humidity probe checks (form QF-118): reading less reference, %RH |   |   |   |   |   |   |   |   |   |   |
| Probe | at 11.3% | at 32.8% | at 57.6% | Used in |   |   |   |   |   |   |
| RH-04 | 0 | 0.2 | 0.3 | Phase 1 |   |   |   |   |   |   |
| RH-09 | -0.2 | -1.3 | -3.1 | Phase 2 |   |   |   |   |   |   |

**Sheet: Runs**

| Reduction of each test run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per run. Channel values are averages of the 10-second log. Fuel is scale weight at start less weight at end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Phase | Date | Mode | Condition | Repeat | Group key | Scale start, lb | Scale end, lb | Top-off, lb | Time used, s | Fuel, lb/h | Engine controller, L/h | Controller / scale (check) | Cell, F | Return dry bulb, F |
| P1-01 | 1 | 2026-05-11 | HIGHWAY | OFF | 1 | P1\|HIGHWAY\|OFF | 112.93 | 90.54 | 0 | 1200 | 67.17 | 34.4764 | 0.966 | 80.0207 |   |
| P1-02 | 1 | 2026-05-11 | HIGHWAY | OFF | 2 | P1\|HIGHWAY\|OFF | 90.545 | 68.045 | 0 | 1200 | 67.5 | 34.5764 | 0.964 | 80.0207 |   |
| P1-03 | 1 | 2026-05-11 | HIGHWAY | OFF | 3 | P1\|HIGHWAY\|OFF | 68.05 | 45.635 | 0 | 1200 | 67.245 | 34.4587 | 0.9644 | 80.0463 |   |
| P1-04 | 1 | 2026-05-11 | HIGHWAY | A | 1 | P1\|HIGHWAY\|A | 45.625 | 20.225 | 0 | 1200 | 76.2 | 39.1521 | 0.967 | 94.9686 | 79.9793 |
| P1-05 | 1 | 2026-05-11 | HIGHWAY | A | 2 | P1\|HIGHWAY\|A | 118.125 | 92.53 | 0 | 1200 | 76.785 | 39.3 | 0.9632 | 95.0463 | 80.0017 |
| P1-06 | 1 | 2026-05-12 | HIGHWAY | A | 3 | P1\|HIGHWAY\|A | 117.39 | 91.995 | 0 | 1200 | 76.185 | 39.107 | 0.966 | 94.938 | 79.981 |
| P1-07 | 1 | 2026-05-12 | IDLE | OFF | 1 | P1\|IDLE\|OFF | 91.995 | 89.8 | 0 | 1200 | 6.585 | 3.6488 | 1.0428 | 80.0066 |   |
| P1-08 | 1 | 2026-05-12 | IDLE | OFF | 2 | P1\|IDLE\|OFF | 89.795 | 87.635 | 0 | 1200 | 6.48 | 3.5822 | 1.0404 | 80.0446 |   |
| P1-09 | 1 | 2026-05-12 | IDLE | OFF | 3 | P1\|IDLE\|OFF | 87.635 | 85.45 | 0 | 1200 | 6.555 | 3.6252 | 1.0408 | 79.9959 |   |
| P1-10 | 1 | 2026-05-12 | IDLE | A | 1 | P1\|IDLE\|A | 85.445 | 81.615 | 0 | 1200 | 11.49 | 6.3748 | 1.0441 | 94.9967 | 80.0207 |
| P1-11 | 1 | 2026-05-13 | IDLE | A | 2 | P1\|IDLE\|A | 121.515 | 117.655 | 0 | 1200 | 11.58 | 6.3955 | 1.0394 | 94.9769 | 80.0017 |
| P1-12 | 1 | 2026-05-13 | IDLE | A | 3 | P1\|IDLE\|A | 117.65 | 113.805 | 0 | 1200 | 11.535 | 6.388 | 1.0422 | 94.9777 | 80.0025 |
| P1-13 | 1 | 2026-05-13 | URBAN | OFF | 1 | P1\|URBAN\|OFF | 113.805 | 103.43 | 0 | 1200 | 31.125 | 16.2281 | 0.9812 | 79.9992 |   |
| P1-14 | 1 | 2026-05-13 | URBAN | OFF | 2 | P1\|URBAN\|OFF | 103.435 | 93.155 | 0 | 1200 | 30.84 | 16.1169 | 0.9835 | 79.9661 |   |
| P1-15 | 1 | 2026-05-13 | URBAN | OFF | 3 | P1\|URBAN\|OFF | 93.15 | 82.765 | 0 | 1200 | 31.155 | 16.25 | 0.9816 | 79.9669 |   |
| P1-16 | 1 | 2026-05-14 | URBAN | A | 1 | P1\|URBAN\|A | 112.375 | 99.995 | 0 | 1200 | 37.14 | 19.4347 | 0.9848 | 95.0587 | 80.024 |
| P1-17 | 1 | 2026-05-14 | URBAN | A | 2 | VOID |   |   |   |   |   |   |   |   |   |
| P1-17R | 1 | 2026-05-14 | URBAN | A | 2 | P1\|URBAN\|A | 87.64 | 75.305 | 0 | 1200 | 37.005 | 19.2897 | 0.981 | 95.0322 | 80.0025 |
| P1-18 | 1 | 2026-05-14 | URBAN | A | 3 | P1\|URBAN\|A | 75.305 | 62.97 | 0 | 1200 | 37.005 | 19.3264 | 0.9829 | 94.9983 | 79.9686 |
| P1-19 | 1 | 2026-05-14 | SUBURBAN | OFF | 1 | P1\|SUBURBAN\|OFF | 62.96 | 48.485 | 0 | 1200 | 43.425 | 22.3128 | 0.967 | 80.0058 |   |
| P1-20 | 1 | 2026-05-15 | SUBURBAN | OFF | 2 | P1\|SUBURBAN\|OFF | 117.28 | 102.855 | 0 | 1200 | 43.275 | 22.1773 | 0.9645 | 79.9752 |   |
| P1-21 | 1 | 2026-05-15 | SUBURBAN | OFF | 3 | P1\|SUBURBAN\|OFF | 102.86 | 88.365 | 0 | 1200 | 43.485 | 22.3207 | 0.966 | 80.0289 |   |
| P1-22 | 1 | 2026-05-15 | SUBURBAN | A | 1 | P1\|SUBURBAN\|A | 88.365 | 71.47 | 0 | 1200 | 50.685 | 26.0355 | 0.9667 | 94.9983 | 79.9818 |
| P1-23 | 1 | 2026-05-15 | SUBURBAN | A | 2 | P1\|SUBURBAN\|A | 71.475 | 54.54 | 0 | 1200 | 50.805 | 26.1574 | 0.9689 | 95.0504 | 79.9967 |
| P1-24 | 1 | 2026-05-15 | SUBURBAN | A | 3 | P1\|SUBURBAN\|A | 54.53 | 37.665 | 0 | 1200 | 50.595 | 26.0322 | 0.9683 | 95.0058 | 80.0149 |
| P1-25 | 1 | 2026-05-18 | SUBURBAN | B | 1 | P1\|SUBURBAN\|B | 117.195 | 100.645 | 0 | 1200 | 49.65 | 25.4934 | 0.9663 | 80.0289 | 76.0347 |
| P1-26 | 1 | 2026-05-18 | SUBURBAN | B | 2 | P1\|SUBURBAN\|B | 100.635 | 83.965 | 0 | 1200 | 50.01 | 25.6583 | 0.9656 | 79.9917 | 75.976 |
| P1-27 | 1 | 2026-05-18 | SUBURBAN | B | 3 | P1\|SUBURBAN\|B | 83.965 | 67.335 | 0 | 1200 | 49.89 | 25.6293 | 0.9668 | 80.0992 | 75.9711 |
| P1-28 | 1 | 2026-05-18 | URBAN | B | 1 | P1\|URBAN\|B | 67.33 | 55.175 | 0 | 1200 | 36.465 | 19.0777 | 0.9846 | 79.9306 | 76.0017 |
| P1-29 | 1 | 2026-05-18 | URBAN | B | 2 | P1\|URBAN\|B | 55.18 | 42.975 | 0 | 1200 | 36.615 | 19.143 | 0.9839 | 80.0339 | 75.957 |
| P1-30 | 1 | 2026-05-19 | URBAN | B | 3 | P1\|URBAN\|B | 118.93 | 106.65 | 0 | 1200 | 36.84 | 19.2355 | 0.9826 | 80.0149 | 75.9603 |
| P1-31 | 1 | 2026-05-19 | IDLE | B | 1 | P1\|IDLE\|B | 106.65 | 102.895 | 0 | 1200 | 11.265 | 6.243 | 1.043 | 79.9769 | 76.0091 |
| P1-32 | 1 | 2026-05-19 | IDLE | B | 2 | P1\|IDLE\|B | 102.895 | 99.165 | 0 | 1200 | 11.19 | 6.1851 | 1.0402 | 79.914 | 75.986 |
| P1-33 | 1 | 2026-05-19 | IDLE | B | 3 | P1\|IDLE\|B | 99.16 | 95.43 | 0 | 1200 | 11.19 | 6.1901 | 1.0411 | 80.0364 | 76.0099 |
| P1-34 | 1 | 2026-05-19 | HIGHWAY | B | 1 | P1\|HIGHWAY\|B | 95.43 | 111.82 | 41.18 | 1190 | 74.995 | 38.5029 | 0.9662 | 80 | 75.9727 |
| P1-35 | 1 | 2026-05-20 | HIGHWAY | B | 2 | P1\|HIGHWAY\|B | 118.55 | 93.605 | 0 | 1200 | 74.835 | 38.4079 | 0.9659 | 80.0355 | 75.9934 |
| P1-36 | 1 | 2026-05-20 | HIGHWAY | B | 3 | P1\|HIGHWAY\|B | 93.6 | 68.625 | 0 | 1200 | 74.925 | 38.4967 | 0.967 | 80.0281 | 76.0083 |
| P1-37 | 1 | 2026-05-20 | HIGHWAY | C | 1 | P1\|HIGHWAY\|C | 68.625 | 44.18 | 0 | 1200 | 73.335 | 37.6541 | 0.9663 | 65.019 | 73.0281 |
| P1-38 | 1 | 2026-05-20 | HIGHWAY | C | 2 | P1\|HIGHWAY\|C | 44.175 | 19.69 | 0 | 1200 | 73.455 | 37.7128 | 0.9662 | 65.043 | 73.0041 |
| P1-39 | 1 | 2026-05-20 | HIGHWAY | C | 3 | P1\|HIGHWAY\|C | 118.81 | 94.265 | 0 | 1200 | 73.635 | 37.7769 | 0.9655 | 65.0066 | 73.0066 |
| P1-40 | 1 | 2026-05-21 | SUBURBAN | C | 1 | P1\|SUBURBAN\|C | 116.355 | 100.075 | 0 | 1200 | 48.84 | 25.1417 | 0.9688 | 64.9777 | 73.0207 |
| P1-41 | 1 | 2026-05-21 | SUBURBAN | C | 2 | P1\|SUBURBAN\|C | 100.07 | 83.855 | 0 | 1200 | 48.645 | 24.9822 | 0.9665 | 64.9777 | 73.0066 |
| P1-42 | 1 | 2026-05-21 | SUBURBAN | C | 3 | P1\|SUBURBAN\|C | 83.85 | 67.57 | 0 | 1200 | 48.84 | 25.1364 | 0.9686 | 65.0347 | 72.9736 |
| P1-43 | 1 | 2026-05-21 | URBAN | C | 1 | P1\|URBAN\|C | 67.565 | 55.74 | 0 | 1200 | 35.475 | 18.5289 | 0.983 | 64.9983 | 72.976 |
| P1-44 | 1 | 2026-05-21 | URBAN | C | 2 | P1\|URBAN\|C | 55.745 | 43.92 | 0 | 1200 | 35.475 | 18.4917 | 0.981 | 65.0273 | 72.9909 |
| P1-45 | 1 | 2026-05-22 | URBAN | C | 3 | P1\|URBAN\|C | 120.49 | 108.685 | 0 | 1200 | 35.415 | 18.526 | 0.9845 | 65.0893 | 72.962 |
| P1-46 | 1 | 2026-05-22 | IDLE | C | 1 | P1\|IDLE\|C | 108.69 | 105.315 | 0 | 1200 | 10.125 | 5.6058 | 1.042 | 64.9752 | 72.9992 |
| P1-47 | 1 | 2026-05-22 | IDLE | C | 2 | P1\|IDLE\|C | 105.315 | 101.955 | 0 | 1200 | 10.08 | 5.586 | 1.0429 | 64.9455 | 72.9645 |
| P1-48 | 1 | 2026-05-22 | IDLE | C | 3 | P1\|IDLE\|C | 101.96 | 98.565 | 0 | 1200 | 10.185 | 5.6207 | 1.0386 | 65.0405 | 73.0231 |
| P2-01 | 2 | 2026-06-15 | HIGHWAY | OFF | 1 | P2\|HIGHWAY\|OFF | 120.065 | 97.8 | 0 | 1200 | 66.795 | 34.5855 | 0.9672 | 79.9587 |   |
| P2-02 | 2 | 2026-06-15 | HIGHWAY | OFF | 2 | P2\|HIGHWAY\|OFF | 97.8 | 75.47 | 0 | 1200 | 66.99 | 34.7165 | 0.968 | 80.0264 |   |
| P2-03 | 2 | 2026-06-15 | HIGHWAY | OFF | 3 | P2\|HIGHWAY\|OFF | 75.47 | 53.16 | 0 | 1200 | 66.93 | 34.6322 | 0.9666 | 80.0587 |   |
| P2-04 | 2 | 2026-06-15 | HIGHWAY | A | 1 | P2\|HIGHWAY\|A | 53.165 | 29.175 | 0 | 1200 | 71.97 | 37.2661 | 0.9672 | 95.0512 | 80.0074 |
| P2-05 | 2 | 2026-06-15 | HIGHWAY | A | 2 | P2\|HIGHWAY\|A | 115.46 | 91.28 | 0 | 1200 | 72.54 | 37.5124 | 0.966 | 94.9835 | 79.9777 |
| P2-06 | 2 | 2026-06-15 | HIGHWAY | A | 3 | P2\|HIGHWAY\|A | 91.28 | 66.77 | 0 | 1200 | 73.53 | 37.9967 | 0.9653 | 94.9661 | 80.0025 |
| P2-07 | 2 | 2026-06-16 | IDLE | OFF | 1 | P2\|IDLE\|OFF | 119.31 | 117.09 | 0 | 1200 | 6.66 | 3.7017 | 1.0382 | 79.9496 |   |
| P2-08 | 2 | 2026-06-16 | IDLE | OFF | 2 | P2\|IDLE\|OFF | 117.095 | 114.88 | 0 | 1200 | 6.645 | 3.7054 | 1.0416 | 79.943 |   |

… (43 more rows and more columns in the original file)

**Sheet: Pack correction**

| Fuel owed for energy the 48 V pack supplied during the Phase 2 runs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The pack was charged from the wall before each set. On the road only the engine can put that energy back, so its fuel is added. Slope = extra lb/h of fuel per kW of generator output. |   |   |   |   |   |   |   |
| Mode | Runs | Slope used, lb/h per kW (12 runs) | Std error of slope | Slope from A/C-on runs only (check) | Std error (check) | R squared |   |
| IDLE | 12 | 0.7854 | 0.0057 | 0.7731 | 0.02 | 0.9995 |   |
| URBAN | 12 | 0.6816 | 0.0053 | 0.6625 | 0.0187 | 0.9994 |   |
| SUBURBAN | 12 | 0.6606 | 0.0141 | 0.6964 | 0.0653 | 0.9954 |   |
| HIGHWAY | 12 | 0.6448 | 0.0071 | 0.6185 | 0.0299 | 0.9988 |   |
| Runs behind each slope (A/C off and all A/C on) |   |   |   |   |   |   |   |
| Mode | Run | Condition | Generator, kW | Fuel as weighed, lb/h | Pack, kW | Pack less group mean, kW | Fuel less group mean, lb/h |
| IDLE | P2-07 | OFF | 0.1435 | 6.66 | 0.0195 |   |   |
| IDLE | P2-08 | OFF | 0.1529 | 6.645 | 0.0092 |   |   |
| IDLE | P2-09 | OFF | 0.1499 | 6.69 | 0.011 |   |   |
| IDLE | P2-10 | A | 5.332 | 10.77 | 3.0414 | 1.4874 | -1.15 |
| IDLE | P2-11 | A | 6.8851 | 11.97 | 1.489 | -0.065 | 0.05 |
| IDLE | P2-12 | A | 8.2411 | 13.02 | 0.1316 | -1.4224 | 1.1 |
| IDLE | P2-34 | B | 2.381 | 8.52 | 2.2436 | 1.046 | -0.785 |
| IDLE | P2-35 | B | 3.2967 | 9.225 | 1.3253 | 0.1278 | -0.08 |
| IDLE | P2-36 | B | 4.6 | 10.17 | 0.0237 | -1.1738 | 0.865 |
| IDLE | P2-49 | C | 1.2346 | 7.485 | 1.5157 | 0.7807 | -0.69 |
| IDLE | P2-50 | C | 2.0175 | 8.25 | 0.735 | 0 | 0.075 |
| IDLE | P2-51 | C | 2.7941 | 8.79 | -0.0458 | -0.7808 | 0.615 |
| URBAN | P2-13 | OFF | 0.1663 | 30.885 | -0.0068 |   |   |
| URBAN | P2-14 | OFF | 0.1527 | 30.93 | 0.0063 |   |   |
| URBAN | P2-15 | OFF | 0.1459 | 30.84 | 0.0152 |   |   |
| URBAN | P2-16 | A | 6.5385 | 35.235 | 2.8063 | 1.2679 | -0.88 |
| URBAN | P2-17 | A | 7.7243 | 36.12 | 1.6222 | 0.0839 | 0.005 |
| URBAN | P2-18 | A | 9.1559 | 36.99 | 0.1865 | -1.3518 | 0.875 |
| URBAN | P2-31 | B | 2.8195 | 32.82 | 2.2393 | 1.0502 | -0.675 |
| URBAN | P2-32 | B | 3.8684 | 33.495 | 1.1903 | 0.0012 | 0 |
| URBAN | P2-33 | B | 4.9216 | 34.17 | 0.1377 | -1.0514 | 0.675 |
| URBAN | P2-46 | C | 1.4493 | 31.77 | 1.5167 | 0.7572 | -0.55 |
| URBAN | P2-47 | C | 2.131 | 32.325 | 0.8356 | 0.0761 | 0.005 |
| URBAN | P2-48 | C | 3.0421 | 32.865 | -0.0737 | -0.8332 | 0.545 |
| SUBURBAN | P2-22 | OFF | 0.1527 | 43.14 | 0.007 |   |   |
| SUBURBAN | P2-23 | OFF | 0.1412 | 43.23 | 0.0156 |   |   |
| SUBURBAN | P2-24 | OFF | 0.1374 | 43.29 | 0.0219 |   |   |
| SUBURBAN | P2-25 | A | 6.8954 | 47.685 | 2.9462 | 1.4147 | -0.95 |
| SUBURBAN | P2-26 | A | 8.3237 | 48.585 | 1.515 | -0.0165 | -0.05 |
| SUBURBAN | P2-27 | A | 9.7081 | 49.635 | 0.1334 | -1.3982 | 1 |
| SUBURBAN | P2-28 | B | 3.1893 | 45 | 2.0243 | 0.8864 | -0.75 |
| SUBURBAN | P2-29 | B | 3.8547 | 45.555 | 1.3594 | 0.2215 | -0.195 |
| SUBURBAN | P2-30 | B | 5.1807 | 46.695 | 0.0301 | -1.1079 | 0.945 |
| SUBURBAN | P2-43 | C | 1.4519 | 44.43 | 1.5781 | 0.8142 | -0.305 |
| SUBURBAN | P2-44 | C | 2.2126 | 44.55 | 0.8183 | 0.0545 | -0.185 |
| SUBURBAN | P2-45 | C | 3.1358 | 45.225 | -0.1048 | -0.8687 | 0.49 |
| HIGHWAY | P2-01 | OFF | 0.17 | 66.795 | -0.0103 |   |   |
| HIGHWAY | P2-02 | OFF | 0.1406 | 66.99 | 0.0211 |   |   |
| HIGHWAY | P2-03 | OFF | 0.1449 | 66.93 | 0.017 |   |   |
| HIGHWAY | P2-04 | A | 7.867 | 71.97 | 2.7386 | 1.2397 | -0.71 |
| HIGHWAY | P2-05 | A | 8.9884 | 72.54 | 1.6145 | 0.1156 | -0.14 |
| HIGHWAY | P2-06 | A | 10.4592 | 73.53 | 0.1436 | -1.3553 | 0.85 |
| HIGHWAY | P2-37 | B | 3.38 | 68.895 | 2.1115 | 0.9609 | -0.64 |
| HIGHWAY | P2-38 | B | 4.2554 | 69.435 | 1.2364 | 0.0858 | -0.1 |
| HIGHWAY | P2-39 | B | 5.3893 | 70.275 | 0.1039 | -1.0467 | 0.74 |
| HIGHWAY | P2-40 | C | 1.7459 | 67.965 | 1.4675 | 0.7236 | -0.39 |
| HIGHWAY | P2-41 | C | 2.4031 | 68.325 | 0.8126 | 0.0687 | -0.03 |
| HIGHWAY | P2-42 | C | 3.264 | 68.775 | -0.0485 | -0.7923 | 0.42 |

**Sheet: Fuel rates**

| Average fuel rate in each mode and condition, both phases on the same fuel and with the pack at zero |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each figure is the mean of three repeats. Belt-drive pounds are multiplied by the heat ratio (Inputs B10), then both are divided by one density (Inputs B11). |   |   |   |   |   |   |   |   |   |   |   |
| Mode | Condition | Belt, lb/h as weighed | Belt, lb/h on reference fuel | Belt, gal/h | Electric, lb/h as weighed | Electric, lb/h pack at zero | Electric, gal/h | Belt less electric, gal/h | Mean pack output, kW | Electric, third repeat only, lb/h pack at zero | Electric, gal/h with no pack correction |
| IDLE | OFF | 6.54 | 6.4422 | 0.9111 | 6.665 | 6.665 | 0.9426 | -0.0315 | 0 | 6.69 | 0.9426 |
| IDLE | A | 11.535 | 11.3625 | 1.6069 | 11.92 | 13.1406 | 1.8584 | -0.2515 | 1.554 | 13.1234 | 1.6858 |
| IDLE | B | 11.215 | 11.0472 | 1.5623 | 9.305 | 10.2456 | 1.449 | 0.1134 | 1.1975 | 10.1886 | 1.3159 |
| IDLE | C | 10.13 | 9.9785 | 1.4112 | 8.175 | 8.7523 | 1.2378 | 0.1734 | 0.735 | 8.754 | 1.1561 |
| URBAN | OFF | 31.04 | 30.5757 | 4.3241 | 30.885 | 30.885 | 4.3678 | -0.0437 | 0 | 30.84 | 4.3678 |
| URBAN | A | 37.05 | 36.4958 | 5.1613 | 36.115 | 37.1636 | 5.2558 | -0.0944 | 1.5383 | 37.1171 | 5.1075 |
| URBAN | B | 36.64 | 36.0919 | 5.1042 | 33.495 | 34.3055 | 4.8516 | 0.2526 | 1.1891 | 34.2638 | 4.737 |
| URBAN | C | 35.455 | 34.9247 | 4.9391 | 32.32 | 32.8377 | 4.644 | 0.2951 | 0.7595 | 32.8148 | 4.5708 |
| SUBURBAN | OFF | 43.395 | 42.7459 | 6.0452 | 43.22 | 43.22 | 6.1123 | -0.067 | 0 | 43.29 | 6.1123 |
| SUBURBAN | A | 50.695 | 49.9367 | 7.0622 | 48.635 | 49.6467 | 7.0212 | 0.041 | 1.5315 | 49.7231 | 6.8781 |
| SUBURBAN | B | 49.85 | 49.1044 | 6.9445 | 45.75 | 46.5017 | 6.5764 | 0.3681 | 1.1379 | 46.7149 | 6.4701 |
| SUBURBAN | C | 48.775 | 48.0454 | 6.7947 | 44.735 | 45.2396 | 6.3979 | 0.3968 | 0.7639 | 45.1558 | 6.3265 |
| HIGHWAY | OFF | 67.305 | 66.2983 | 9.3761 | 66.905 | 66.905 | 9.4619 | -0.0858 | 0 | 66.93 | 9.4619 |
| HIGHWAY | A | 76.39 | 75.2474 | 10.6417 | 72.68 | 73.6465 | 10.4153 | 0.2264 | 1.4989 | 73.6226 | 10.2786 |
| HIGHWAY | B | 74.9183 | 73.7977 | 10.4367 | 69.535 | 70.2769 | 9.9387 | 0.4979 | 1.1506 | 70.342 | 9.8338 |
| HIGHWAY | C | 73.475 | 72.376 | 10.2356 | 68.355 | 68.8346 | 9.7348 | 0.5008 | 0.7439 | 68.7438 | 9.6669 |
| A/C-off rows: a negative figure in column I is the extra fuel the generator costs when the A/C is off. |   |   |   |   |   |   |   |   |   |   |   |
| Run-to-run scatter |   |   |   |   |   |   |   |   |   |   |   |
| Mode | Groups | Pooled std dev of one run, lb/h | Std error of a 3-run mean, lb/h |   |   |   |   |   |   |   |   |
| IDLE | 8 | 0.0484 | 0.0279 |   |   |   |   |   |   |   |   |
| URBAN | 8 | 0.1015 | 0.0586 |   |   |   |   |   |   |   |   |
| SUBURBAN | 8 | 0.1409 | 0.0814 |   |   |   |   |   |   |   |   |
| HIGHWAY | 8 | 0.1593 | 0.092 |   |   |   |   |   |   |   |   |

**Sheet: G5.1 AC fuel**

| Guarantee 5.1: weighted A/C fuel reduction |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A/C fuel = rate with A/C on less rate with A/C off, same mode and phase. The electric figure is then scaled to the cooling the belt-drive system delivered. |   |   |   |   |   |   |   |   |   |   |   |
| Mode | Condition | Weight | Belt A/C fuel, gal/h | Electric A/C fuel, gal/h | Belt net cooling, Btu/h | Electric net cooling, Btu/h | Scale factor | Electric, scaled, gal/h | Belt x weight | Electric scaled x weight | Electric cooling, probe as read |
| IDLE | A | 0.03 | 0.6958 | 0.9158 | 51977.3 | 80305.7 | 0.6472 | 0.5927 | 0.0209 | 0.0178 | 88554.4 |
| IDLE | B | 0.1 | 0.6513 | 0.5064 | 50472.6 | 52081.5 | 0.9691 | 0.4907 | 0.0651 | 0.0491 | 57229.1 |
| IDLE | C | 0.07 | 0.5001 | 0.2952 | 26016.6 | 26179.9 | 0.9938 | 0.2933 | 0.035 | 0.0205 | 29626.4 |
| URBAN | A | 0.0225 | 0.8372 | 0.8879 | 66667 | 84081.5 | 0.7929 | 0.704 | 0.0188 | 0.0158 | 92792.4 |
| URBAN | B | 0.075 | 0.7801 | 0.4837 | 51773.9 | 52534.8 | 0.9855 | 0.4767 | 0.0585 | 0.0358 | 57828.4 |
| URBAN | C | 0.0525 | 0.615 | 0.2762 | 25863.5 | 26106.7 | 0.9907 | 0.2736 | 0.0323 | 0.0144 | 29474.4 |
| SUBURBAN | A | 0.0375 | 1.0169 | 0.9089 | 84225.7 | 86035.6 | 0.979 | 0.8898 | 0.0381 | 0.0334 | 94992.6 |
| SUBURBAN | B | 0.125 | 0.8992 | 0.4641 | 51424.6 | 51361.7 | 1.0012 | 0.4647 | 0.1124 | 0.0581 | 56414 |
| SUBURBAN | C | 0.0875 | 0.7495 | 0.2856 | 26148.9 | 26171.1 | 0.9992 | 0.2854 | 0.0656 | 0.025 | 29627.5 |
| HIGHWAY | A | 0.06 | 1.2656 | 0.9534 | 98687.3 | 87374.9 | 1.1295 | 1.0768 | 0.0759 | 0.0646 | 96123.7 |
| HIGHWAY | B | 0.2 | 1.0606 | 0.4769 | 51397.9 | 51946.1 | 0.9894 | 0.4718 | 0.2121 | 0.0944 | 56927.3 |
| HIGHWAY | C | 0.14 | 0.8595 | 0.2729 | 25682.5 | 26032.2 | 0.9866 | 0.2692 | 0.1203 | 0.0377 | 29408.9 |
| Weighted sums |   | 1 |   |   |   |   |   |   | 0.8552 | 0.4664 |   |
| Reduction = 1 - electric / belt |   |   |   |   | 0.4546 |   |   |   |   |   |   |
| Required |   |   |   |   | 0.4 |   |   |   |   |   |   |
| Result |   |   |   |   | Met |   |   |   |   |   |   |
| For information: reduction before scaling for cooling |   |   |   |   | 0.4417 |   |   |   |   |   |   |
| For information: reduction if generator drag is counted as A/C fuel |   |   |   |   | 0.3798 |   |   |   |   |   |   |
| For information: reduction if the supply humidity probe is used as read |   |   |   |   | 0.5067 |   |   |   |   |   |   |

**Sheet: G5.2 Cooling**

| Guarantee 5.2: net cooling at Condition A, and the check on the supply humidity probe |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Net cooling = dry air flow x (return less supply enthalpy, less heat in the drained water). Supply sensors sit after the blowers, so blower heat is already taken off. |   |   |   |   |   |   |   |   |   |   |
| Mode | Belt, Btu/h | Electric, probe as read | Electric, weighed water | Ratio, probe as read | Ratio, weighed water | Required | Result | Ratio, weighed water in both phases |   |   |
| IDLE | 51977.3 | 88554.4 | 80305.7 | 1.7037 | 1.545 | 0.95 | Met | 1.5464 |   |   |
| URBAN | 66667 | 92792.4 | 84081.5 | 1.3919 | 1.2612 | 0.95 | Met | 1.2576 |   |   |
| SUBURBAN | 84225.7 | 94992.6 | 86035.6 | 1.1278 | 1.0215 | 0.95 | Met | 1.0225 |   |   |
| HIGHWAY | 98687.3 | 96123.7 | 87374.9 | 0.974 | 0.8854 | 0.95 | Not met | 0.8839 |   |   |
| Guarantee 5.2 |   |   |   |   |   |   | Not met |   |   |   |
| Coach builder design load at 95 F, full coach, Btu/h |   |   | 82000 |   |   |   |   |   |   |   |
| Check: water by probe against water weighed, and cooling against the fixed load bank |   |   |   |   |   |   |   |   |   |   |
| Phase | Mode | Condition | Water, probe, lb/h | Water, weighed, lb/h | Probe / weighed | Supply RH, probe | Probe error, %RH | Net cooling, probe | Net cooling, weighed | Load bank setting |
| P1 | IDLE | A | 14.6028 | 14.56 | 1.0029 | 84.7135 | -0.0485 | 51977.3 | 51931.6 | full output |
| P1 | URBAN | A | 18.5916 | 18.77 | 0.9905 | 86.3129 | 0.1665 | 66667 | 66857.5 | full output |
| P1 | SUBURBAN | A | 23.4944 | 23.42 | 1.0032 | 87.6168 | -0.0584 | 84225.7 | 84146.2 | full output |
| P1 | HIGHWAY | A | 27.593 | 27.75 | 0.9943 | 92.0986 | 0.1213 | 98687.3 | 98855.3 | full output |
| P1 | IDLE | B | 12.1573 | 12.36 | 0.9836 | 84.4223 | 0.263 | 50472.6 | 50689.4 | 52000 |
| P1 | URBAN | B | 12.3867 | 12.72 | 0.9738 | 78.4353 | 0.3277 | 51773.9 | 52129.6 | 52000 |
| P1 | SUBURBAN | B | 12.3257 | 12.61 | 0.9775 | 75.8344 | 0.2504 | 51424.6 | 51727.7 | 52000 |
| P1 | HIGHWAY | B | 12.3518 | 12.6 | 0.9803 | 75.8182 | 0.2183 | 51397.9 | 51662.4 | 52000 |
| P1 | IDLE | C | 3.7543 | 3.92 | 0.9577 | 73.7096 | 0.2053 | 26016.6 | 26193 | 26000 |
| P1 | URBAN | C | 3.6357 | 3.88 | 0.937 | 70.6278 | 0.2564 | 25863.5 | 26123.3 | 26000 |
| P1 | SUBURBAN | C | 3.6354 | 3.97 | 0.9157 | 69.6245 | 0.3279 | 26148.9 | 26504.5 | 26000 |
| P1 | HIGHWAY | C | 3.6228 | 3.91 | 0.9265 | 69.2176 | 0.2791 | 25682.5 | 25987.7 | 26000 |
| P2 | IDLE | A | 30.4432 | 22.72 | 1.3399 | 80.443 | -6.1331 | 88554.4 | 80305.7 | full output |
| P2 | URBAN | A | 31.722 | 23.57 | 1.3459 | 81.4691 | -6.4668 | 92792.4 | 84081.5 | full output |
| P2 | SUBURBAN | A | 32.5221 | 24.14 | 1.3472 | 81.4011 | -6.5267 | 94992.6 | 86035.6 | full output |
| P2 | HIGHWAY | A | 32.6944 | 24.51 | 1.3339 | 82.3876 | -6.4611 | 96123.7 | 87374.9 | full output |
| P2 | IDLE | B | 17.4123 | 12.6 | 1.3819 | 78.3876 | -6.086 | 57229.1 | 52081.5 | 52000 |
| P2 | URBAN | B | 17.6281 | 12.68 | 1.3902 | 78.6292 | -6.2886 | 57828.4 | 52534.8 | 52000 |
| P2 | SUBURBAN | B | 17.0746 | 12.35 | 1.3826 | 77.8295 | -5.9034 | 56414 | 51361.7 | 52000 |
| P2 | HIGHWAY | B | 17.3569 | 12.7 | 1.3667 | 78.4245 | -5.8871 | 56927.3 | 51946.1 | 52000 |
| P2 | IDLE | C | 7.6097 | 4.38 | 1.7374 | 73.4559 | -5.3814 | 29626.4 | 26179.9 | 26000 |
| P2 | URBAN | C | 7.526 | 4.37 | 1.7222 | 73.4769 | -5.2529 | 29474.4 | 26106.7 | 26000 |
| P2 | SUBURBAN | C | 7.6289 | 4.39 | 1.7378 | 73.4102 | -5.4012 | 29627.5 | 26171.1 | 26000 |
| P2 | HIGHWAY | C | 7.5447 | 4.38 | 1.7225 | 73.2014 | -5.2429 | 29408.9 | 26032.2 | 26000 |
| Check: RH-09 calibration trend carried up to the humidity it worked at (curve through its three check points) |   |   |   |   |   |   |   |   |   |   |
| Condition | True supply RH | Error by curve | Error found by water | Cooling ratio, highway, using curve only |   |   |   |   |   |   |
| A | 87.8221 | -6.0628 | -6.3969 | 0.89 |   |   |   |   |   |   |
| B | 84.359 | -5.6804 | -6.0413 |   |   |   |   |   |   |   |
| C | 78.7057 | -5.0801 | -5.3196 |   |   |   |   |   |   |   |
| Reading: the Phase 1 probe agrees with the weighed water. The Phase 2 probe reads 5 to 7 %RH low, as its own calibration trend predicts, and only the weighed-water figures match the load bank. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Generator drag**

| Extra fuel with the A/C off, from the belt-driven 48 V generator |   |   |   |   |   |
|---|---|---|---|---|---|
| The generator turns whenever the engine turns. Drag = electric coach A/C-off rate less belt coach A/C-off rate, same fuel basis. |   |   |   |   |   |
| Mode | Belt, A/C off, gal/h ref. fuel | Electric, A/C off, gal/h | Drag, gal/h | Exhibit C mode weight | Weighted, gal/h |
| IDLE | 0.9111 | 0.9426 | 0.0315 | 0.2 | 0.0063 |
| URBAN | 4.3241 | 4.3678 | 0.0437 | 0.15 | 0.0066 |
| SUBURBAN | 6.0452 | 6.1123 | 0.067 | 0.25 | 0.0168 |
| HIGHWAY | 9.3761 | 9.4619 | 0.0858 | 0.4 | 0.0343 |
| Weighted |   |   |   |   | 0.0639 |
| Independent check, highway, June 18: same coach and fuel, generator belt removed (runs P2-19, 20, 21) |   |   |   |   |   |
| Electric, A/C off, generator belt on, lb/h |   |   |   | 66.905 |   |
| Electric, A/C off, generator belt off, lb/h |   |   |   | 66.38 |   |
| Drag measured directly, gal/h |   |   |   | 0.0742 |   |
| Drag from the two-phase comparison, gal/h |   |   |   | 0.0858 |   |
| Belt-drive coach, A/C off, on reference fuel, lb/h |   |   |   | 66.2983 |   |
| Belt-off coach / belt-drive coach (1.000 = fuels matched exactly) |   |   |   | 1.0012 |   |
| Heat ratio implied by the engine |   |   |   | 0.9863 |   |
| Reading: with the generator belt off, the converted coach burns the same as the belt-drive coach to about 0.1 percent once the fuels are put on the same heat. The drag is real and comes from the generator. |   |   |   |   |   |
| In plain gallons the A/C-off rates of the two phases look alike only because the Phase 2 fuel carried more heat per pound, which hid the drag. |   |   |   |   |   |

**Sheet: Coach by mode**

| Annual saving by coach and mode |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours are from D. Arnold's workbook, July 7. Hours in each band are shared to the test conditions (Inputs rows 29-32), then multiplied by belt less electric fuel rate (Fuel rates column I). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Mode | Below 60 F | 60-65 F | 65-70 F | 70-75 F | 75-80 F | 80-85 F | 85-90 F | 90-95 F | 95-100 F | Total hours | Cooling hours | Hours at OFF | Hours at A | Hours at B |
| 2201 | IDLE | 345.2 | 63.4 | 66.1 | 54 | 45.4 | 27.2 | 13.8 | 5.1 | 0.6 | 620.8 | 275.6 | 345.2 | 16.3833 | 95.6 |
| 2201 | URBAN | 238.4 | 37.6 | 42.6 | 41.9 | 29.1 | 18.8 | 9.8 | 3.5 | 0.4 | 422.1 | 183.7 | 238.4 | 11.4167 | 67.1167 |
| 2201 | SUBURBAN | 239.7 | 41.3 | 48.4 | 46.4 | 33.7 | 20.4 | 10.3 | 3.9 | 0.4 | 444.5 | 204.8 | 239.7 | 12.2667 | 75.2 |
| 2201 | HIGHWAY | 1097.9 | 196.9 | 224.9 | 194.6 | 146.9 | 91.1 | 50.2 | 17 | 1.9 | 2021.4 | 923.5 | 1097.9 | 56.6667 | 327.917 |
| 2202 | IDLE | 311.8 | 58 | 59.8 | 55.4 | 41.6 | 26.1 | 14.6 | 5.2 | 0.6 | 573.1 | 261.3 | 311.8 | 16.6833 | 92.4833 |
| 2202 | URBAN | 221.7 | 38.9 | 42.5 | 38.4 | 31.1 | 16.8 | 9.5 | 3.4 | 0.4 | 402.7 | 181 | 221.7 | 10.85 | 64.9667 |
| 2202 | SUBURBAN | 249.6 | 47.9 | 52.1 | 43.4 | 35.3 | 21.5 | 10.9 | 4 | 0.5 | 465.2 | 215.6 | 249.6 | 12.95 | 75.7667 |
| 2202 | HIGHWAY | 1105.5 | 210.5 | 213.8 | 200.2 | 143.8 | 87.8 | 46.2 | 18.8 | 2.1 | 2028.7 | 923.2 | 1105.5 | 55.85 | 319.533 |
| 2203 | IDLE | 317.9 | 57.4 | 60.1 | 56.9 | 41.2 | 25.7 | 13.7 | 5.2 | 0.6 | 578.7 | 260.8 | 317.9 | 16.1667 | 92.2667 |
| 2203 | URBAN | 193.8 | 35.6 | 37.1 | 36.7 | 27.8 | 17.2 | 8.8 | 3.3 | 0.4 | 360.7 | 166.9 | 193.8 | 10.4833 | 60.9833 |
| 2203 | SUBURBAN | 205.5 | 39.2 | 45 | 39.6 | 30.4 | 19.1 | 9.2 | 3.4 | 0.5 | 391.9 | 186.4 | 205.5 | 11.2 | 67.1 |
| 2203 | HIGHWAY | 1018.5 | 197 | 216.9 | 203.3 | 144.6 | 97.3 | 50.2 | 17.7 | 2.3 | 1947.8 | 929.3 | 1018.5 | 58.75 | 334.217 |
| 2204 | IDLE | 320.1 | 50.5 | 63.2 | 58.5 | 42 | 25.1 | 13.4 | 4.9 | 0.6 | 578.3 | 258.2 | 320.1 | 15.6667 | 94.7 |
| 2204 | URBAN | 263.1 | 40.4 | 41.9 | 42.2 | 30.3 | 17.9 | 9.6 | 3.7 | 0.4 | 449.5 | 186.4 | 263.1 | 11.3333 | 66.8667 |
| 2204 | SUBURBAN | 258.3 | 38.2 | 41.4 | 38.7 | 30.4 | 19.2 | 9.7 | 3.5 | 0.4 | 439.8 | 181.5 | 258.3 | 11.4333 | 66.5833 |
| 2204 | HIGHWAY | 1069.4 | 186.1 | 190.2 | 167 | 130.8 | 79.6 | 42.9 | 16.5 | 1.8 | 1884.3 | 814.9 | 1069.4 | 50.5667 | 283.417 |
| 2205 | IDLE | 316.8 | 59.3 | 70.5 | 53.2 | 45.1 | 28.2 | 14.8 | 5.2 | 0.7 | 593.8 | 277 | 316.8 | 17.25 | 97.7 |
| 2205 | URBAN | 213.9 | 40.3 | 43.6 | 42.1 | 32.2 | 19.6 | 9.8 | 3.8 | 0.4 | 405.7 | 191.8 | 213.9 | 11.8 | 70.2333 |
| 2205 | SUBURBAN | 203.9 | 39.5 | 40.5 | 39.4 | 28.4 | 17.8 | 9.3 | 3.6 | 0.4 | 382.8 | 178.9 | 203.9 | 11.0833 | 63.55 |
| 2205 | HIGHWAY | 1188.7 | 207.5 | 213.3 | 199.6 | 160.1 | 99.2 | 53 | 18.8 | 2.2 | 2142.4 | 953.7 | 1188.7 | 61.2667 | 346.117 |
| 2207 | IDLE | 347 | 53.2 | 59.6 | 51.8 | 41.5 | 27.8 | 14 | 4.7 | 0.5 | 600.1 | 253.1 | 347 | 16.1333 | 92.4167 |
| 2207 | URBAN | 211.2 | 35 | 38.7 | 36.3 | 27.5 | 16.4 | 8.3 | 3.2 | 0.4 | 377 | 165.8 | 211.2 | 10.0167 | 59.9667 |
| 2207 | SUBURBAN | 240.1 | 36 | 44.2 | 39.5 | 27.6 | 18.8 | 9 | 3.5 | 0.4 | 419.1 | 179 | 240.1 | 11.0167 | 64.8 |
| 2207 | HIGHWAY | 1179.6 | 176.6 | 209.4 | 182.3 | 137 | 90 | 45.5 | 15.4 | 1.9 | 2037.7 | 858.1 | 1179.6 | 52.8 | 310.783 |
| 2208 | IDLE | 311 | 54.9 | 56.9 | 52.8 | 39.1 | 23.6 | 13.2 | 5 | 0.5 | 557 | 246 | 311 | 15.2833 | 86.3333 |
| 2208 | URBAN | 235.4 | 41.5 | 46.6 | 41.8 | 29.2 | 19.4 | 10.9 | 3.9 | 0.4 | 429.1 | 193.7 | 235.4 | 12.4 | 68.2833 |
| 2208 | SUBURBAN | 234.2 | 43.9 | 45.2 | 40.8 | 32.7 | 19.2 | 9.4 | 4 | 0.5 | 429.9 | 195.7 | 234.2 | 11.8167 | 69.15 |
| 2208 | HIGHWAY | 1042.3 | 194.3 | 200.4 | 193.7 | 139.2 | 90.5 | 46.4 | 16.5 | 2 | 1925.3 | 883 | 1042.3 | 54.3667 | 314.9 |
| 2209 | IDLE | 280.5 | 49.8 | 57 | 52.3 | 39.1 | 25.3 | 12.8 | 4.6 | 0.5 | 521.9 | 241.4 | 280.5 | 15.0333 | 88.1 |
| 2209 | URBAN | 230.5 | 42.7 | 45.7 | 41.1 | 32.8 | 19.6 | 10.1 | 3.8 | 0.4 | 426.7 | 196.2 | 230.5 | 11.95 | 70.3333 |
| 2209 | SUBURBAN | 240.2 | 40.3 | 44.5 | 42.7 | 32.4 | 19.5 | 9.9 | 3.7 | 0.4 | 433.6 | 193.4 | 240.2 | 11.75 | 70.8 |
| 2209 | HIGHWAY | 1176.4 | 202.5 | 224.6 | 195.5 | 150.9 | 94.3 | 49.6 | 18.6 | 2.1 | 2114.5 | 938.1 | 1176.4 | 58.4667 | 333.317 |
| 2210 | IDLE | 292.5 | 51.8 | 54.5 | 54.1 | 40.9 | 23.8 | 12.9 | 4.3 | 0.6 | 535.4 | 242.9 | 292.5 | 14.7 | 88.4833 |
| 2210 | URBAN | 238.2 | 39.1 | 42.4 | 39.2 | 30.7 | 18.3 | 9.5 | 3.5 | 0.4 | 421.3 | 183.1 | 238.2 | 11.1833 | 66.25 |
| 2210 | SUBURBAN | 303.5 | 50 | 60.1 | 54.4 | 40.2 | 24.6 | 13.1 | 4.7 | 0.5 | 551.1 | 247.6 | 303.5 | 15.15 | 90.1333 |
| 2210 | HIGHWAY | 1073.3 | 169.2 | 197.5 | 179 | 133.7 | 87.3 | 43.6 | 16.6 | 1.9 | 1902.1 | 828.8 | 1073.3 | 52.4 | 302.633 |
| 2211 | IDLE | 275.4 | 45 | 47.2 | 45.5 | 33 | 20.8 | 10.5 | 3.8 | 0.5 | 481.7 | 206.3 | 275.4 | 12.4667 | 73.75 |
| 2211 | URBAN | 201.9 | 31 | 35.9 | 33 | 23.2 | 16 | 8.1 | 2.7 | 0.3 | 352.1 | 150.2 | 201.9 | 9.3167 | 54.4333 |
| 2211 | SUBURBAN | 308 | 49.4 | 54.8 | 50.1 | 35.8 | 23.1 | 11.5 | 4.4 | 0.5 | 537.6 | 229.6 | 308 | 13.85 | 81.4333 |
| 2211 | HIGHWAY | 915.6 | 151.8 | 181.6 | 147.3 | 119.5 | 71.1 | 37.7 | 14.1 | 1.6 | 1640.3 | 724.7 | 915.6 | 44.3167 | 258.383 |
| 2212 | IDLE | 294.6 | 57.6 | 59.7 | 57.4 | 40.6 | 25.1 | 13.7 | 5 | 0.6 | 554.3 | 259.7 | 294.6 | 15.9 | 91.3833 |
| 2212 | URBAN | 213.7 | 37.8 | 43.3 | 37.5 | 28.1 | 18.8 | 9.4 | 3.2 | 0.4 | 392.2 | 178.5 | 213.7 | 10.9667 | 63.9167 |
| 2212 | SUBURBAN | 279.1 | 56.9 | 60.1 | 50.7 | 41.7 | 24.7 | 13.2 | 4.6 | 0.6 | 531.6 | 252.5 | 279.1 | 15.25 | 88.4833 |
| 2212 | HIGHWAY | 925.2 | 157.2 | 174.6 | 172.2 | 128.6 | 78.1 | 39.9 | 15.2 | 1.7 | 1692.7 | 767.5 | 925.2 | 47.6167 | 283.45 |
| 2214 | IDLE | 310.7 | 50.9 | 59.3 | 55 | 39.2 | 23.8 | 13.5 | 5.1 | 0.5 | 558 | 247.3 | 310.7 | 15.55 | 88.9167 |
| 2214 | URBAN | 196.7 | 39 | 38 | 36.7 | 27.9 | 17 | 9.5 | 3.5 | 0.4 | 368.7 | 172 | 196.7 | 10.9667 | 60.8667 |
| 2214 | SUBURBAN | 267.7 | 47.7 | 54.1 | 48 | 37.3 | 22.8 | 12.6 | 4.5 | 0.5 | 495.2 | 227.5 | 267.7 | 14.4333 | 82.1167 |
| 2214 | HIGHWAY | 909.6 | 164.2 | 195.9 | 169.8 | 131.6 | 82 | 40.7 | 15 | 1.8 | 1710.6 | 801 | 909.6 | 48.6167 | 290.733 |
| 2215 | IDLE | 262.9 | 45.2 | 49.2 | 47.9 | 36.3 | 21.4 | 12.1 | 4.2 | 0.5 | 479.7 | 216.8 | 262.9 | 13.7 | 79.3667 |
| 2215 | URBAN | 136.3 | 24.2 | 27.9 | 22.7 | 19.3 | 11.6 | 5.9 | 2.2 | 0.3 | 250.4 | 114.1 | 136.3 | 7.0667 | 40.9833 |
| 2215 | SUBURBAN | 186.5 | 31.2 | 33.6 | 29.9 | 22.3 | 14.9 | 8.2 | 2.9 | 0.3 | 329.8 | 143.3 | 186.5 | 9.35 | 50.8833 |
| 2215 | HIGHWAY | 208.8 | 35.7 | 42.1 | 35.1 | 27.2 | 16.5 | 9.2 | 3.5 | 0.4 | 378.5 | 169.7 | 208.8 | 10.7333 | 60.15 |
| 2216 | IDLE | 325.3 | 49 | 51.2 | 52 | 39.6 | 23.3 | 12.8 | 4.6 | 0.5 | 558.3 | 233 | 325.3 | 14.7 | 85.8667 |
| 2216 | URBAN | 178.5 | 27.5 | 32.1 | 28.8 | 21.8 | 14.2 | 6.9 | 2.5 | 0.3 | 312.6 | 134.1 | 178.5 | 8.25 | 48.9833 |
| 2216 | SUBURBAN | 190.1 | 30.5 | 37.2 | 32.2 | 24.5 | 16.3 | 8.3 | 3 | 0.3 | 342.4 | 152.3 | 190.1 | 9.7167 | 55.8167 |
| 2216 | HIGHWAY | 220.4 | 35 | 40.4 | 34.8 | 25.7 | 18.2 | 8.8 | 3.4 | 0.4 | 387.1 | 166.7 | 220.4 | 10.7333 | 59.7833 |
| 2217 | IDLE | 281.3 | 44.4 | 45.8 | 42.5 | 32.3 | 19.7 | 10.5 | 3.5 | 0.3 | 480.3 | 199 | 281.3 | 11.8 | 70.6 |

… (87 more rows and more columns in the original file)

**Sheet: Fleet**

| Annual saving and decision for each coach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Decision rule: convert if the best estimate is 300 gal/yr or more and the coach is not retiring in 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Garage | Model year | Assignment | Planned retirement | Engine hours | Cooling hours (60 F and up) | Saving, gal/yr | Plus or minus, gal/yr (95%) | Low | High | Convert? | Reason | Generator drag, gal/yr | of which below 60 F | Saving if generator did not turn below 60 F |
| 2201 | Scranton | 2018 | New York line | 2032 | 3508.8 | 1587.6 | 471.179 | 79.7139 | 391.465 | 550.893 | Yes | Above 300 | 241.275 | 131.583 | 602.761 |
| 2202 | Scranton | 2018 | New York line | 2031 | 3469.7 | 1581.1 | 472.865 | 79.888 | 392.977 | 552.753 | Yes | Above 300 | 240.938 | 131.116 | 603.981 |
| 2203 | Scranton | 2018 | New York line | 2032 | 3279.1 | 1543.4 | 472.113 | 75.483 | 396.63 | 547.596 | Yes | Above 300 | 227.421 | 119.666 | 591.779 |
| 2204 | Scranton | 2013 | New York line | 10/2026 | 3351.9 | 1441 | 408.981 | 75.5735 | 333.407 | 484.554 | No | Retires 10/2026 | 229.055 | 130.674 | 539.654 |
| 2205 | Scranton | 2018 | New York line | 2032 | 3524.7 | 1601.4 | 473.9 | 82.8688 | 391.031 | 556.769 | Yes | Above 300 | 245.953 | 135.007 | 608.907 |
| 2207 | Scranton | 2018 | New York line | 2031 | 3433.9 | 1456 | 416.099 | 79.9768 | 336.122 | 496.076 | Yes | Above 300 | 238.346 | 137.487 | 553.586 |
| 2208 | Scranton | 2018 | New York line | 2032 | 3341.3 | 1518.4 | 453.045 | 76.1661 | 376.879 | 529.211 | Yes | Above 300 | 230.346 | 125.234 | 578.279 |
| 2209 | Scranton | 2018 | New York line | 2031 | 3496.7 | 1569.1 | 467.821 | 82.5967 | 385.224 | 550.418 | Yes | Above 300 | 245.617 | 135.968 | 603.788 |
| 2210 | Scranton | 2018 | Philadelphia line | 2032 | 3409.9 | 1502.4 | 435.448 | 77.465 | 357.983 | 512.913 | Yes | Above 300 | 235.46 | 132.08 | 567.528 |
| 2211 | Scranton | 2018 | Philadelphia line | 2031 | 3011.7 | 1310.8 | 381.591 | 67.6193 | 313.972 | 449.21 | Yes | Above 300 | 207.372 | 116.724 | 498.315 |
| 2212 | Scranton | 2013 | Philadelphia line | 12/2026 | 3170.8 | 1458.2 | 424.477 | 69.8238 | 354.653 | 494.3 | No | Retires 12/2026 | 215.507 | 116.731 | 541.207 |
| 2214 | Scranton | 2018 | Philadelphia line | 2031 | 3132.5 | 1447.8 | 430.209 | 69.414 | 360.795 | 499.623 | Yes | Above 300 | 213.691 | 114.392 | 544.601 |
| 2215 | Scranton | 2016 | Protection / spare | 2029 | 1438.4 | 643.9 | 145.468 | 22.8023 | 122.666 | 168.27 | No | Below 300 | 80.6585 | 44.6669 | 190.135 |
| 2216 | Scranton | 2016 | Protection / spare | 2029 | 1600.4 | 686.1 | 149.313 | 24.3791 | 124.934 | 173.692 | No | Below 300 | 87.4388 | 49.7158 | 199.029 |
| 2218 | Hazleton | 2018 | I-81 / I-78 express | 2032 | 3356.4 | 1521.9 | 457.815 | 76.5645 | 381.25 | 534.379 | Yes | Above 300 | 233.683 | 127.279 | 585.094 |
| 2219 | Hazleton | 2018 | I-81 / I-78 express | 2032 | 3433.6 | 1526 | 452.612 | 78.3729 | 374.239 | 530.985 | Yes | Above 300 | 239.523 | 133.082 | 585.693 |
| 2220 | Hazleton | 2018 | I-81 / I-78 express | 2032 | 3420.2 | 1524.7 | 447.258 | 77.0987 | 370.159 | 524.357 | Yes | Above 300 | 236.219 | 130.817 | 578.075 |
| 2221 | Hazleton | 2018 | I-81 / I-78 express | 2032 | 3245.8 | 1443.5 | 414.306 | 70.6999 | 343.606 | 485.005 | Yes | Above 300 | 220.325 | 122.276 | 536.582 |
| 2222 | Hazleton | 2018 | I-81 / I-78 express | 2032 | 3099.6 | 1426 | 423.505 | 70.3397 | 353.165 | 493.844 | Yes | Above 300 | 215.293 | 116.874 | 540.379 |
| 2223 | Hazleton | 2017 | Local and college | 2030 | 2905.3 | 1389.3 | 298.597 | 42.4344 | 256.162 | 341.031 | No | Below 300, too close to call | 146.111 | 76.4452 | 375.042 |
| 2224 | Hazleton | 2017 | Local and college | 2030 | 2896.5 | 1314.3 | 276.995 | 42.0399 | 234.955 | 319.034 | No | Below 300, too close to call | 147.205 | 80.1302 | 357.125 |
| 2226 | Hazleton | 2017 | Local and college | 2030 | 2907.8 | 1278.9 | 260.488 | 41.0801 | 219.407 | 301.568 | No | Below 300, too close to call | 144.999 | 80.9248 | 341.412 |
| 2227 | Hazleton | 2017 | Local and college | 2030 | 2810.8 | 1343.5 | 284.594 | 40.3893 | 244.205 | 324.983 | No | Below 300, too close to call | 140.969 | 73.7295 | 358.323 |
| 2228 | Hazleton | 2017 | Local and college | 2030 | 2985.2 | 1339.9 | 273.314 | 42.4066 | 230.907 | 315.721 | No | Below 300, too close to call | 149.863 | 82.7297 | 356.044 |
| 2229 | Hazleton | 2017 | Local and college | 2030 | 2956.6 | 1358.4 | 284.532 | 42.3671 | 242.165 | 326.899 | No | Below 300, too close to call | 148.906 | 80.3643 | 364.897 |
| 2230 | Hazleton | 2017 | Local and college | 2030 | 2911 | 1310 | 273.236 | 42.2404 | 230.995 | 315.476 | No | Below 300, too close to call | 146.362 | 80.3607 | 353.596 |
| 2232 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2832.6 | 1252.4 | 231.534 | 35.8944 | 195.639 | 267.428 | No | Below 300 | 133.762 | 74.6584 | 306.192 |
| 2233 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2738.9 | 1254.5 | 231.504 | 33.8673 | 197.636 | 265.371 | No | Below 300 | 126.435 | 68.3814 | 299.885 |
| 2234 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2785.9 | 1246.6 | 233.349 | 35.513 | 197.836 | 268.862 | No | Below 300 | 131.639 | 72.7871 | 306.137 |
| 2235 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2970.7 | 1365.4 | 254.895 | 37.1366 | 217.758 | 292.032 | No | Below 300 | 138.383 | 74.8753 | 329.77 |
| 2236 | Mount Pocono | 2017 | Resort shuttle | 2030 | 3012.5 | 1376.3 | 254.122 | 36.9423 | 217.18 | 291.065 | No | Below 300 | 139.987 | 75.8868 | 330.009 |
| 2237 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2722.4 | 1270.2 | 237.333 | 34.0677 | 203.266 | 271.401 | No | Below 300 | 127.12 | 68.0003 | 305.334 |
| 2239 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2906 | 1251.6 | 227.26 | 36.3457 | 190.914 | 263.606 | No | Below 300 | 135.731 | 77.2023 | 304.462 |
| 2241 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2821.9 | 1271.9 | 237.883 | 35.6221 | 202.262 | 273.506 | No | Below 300 | 132.881 | 73.0755 | 310.959 |
| 2243 | Mount Pocono | 2017 | Resort shuttle | 2030 | 2799.4 | 1181.1 | 212.443 | 35.5255 | 176.917 | 247.968 | No | Below 300 | 131.752 | 76.188 | 288.631 |
| Average of 35 |   |   |   |   | 3019.68 | 1359.82 | 339.145 | 53.5656 | 285.58 | 392.711 |   |   | 180.178 | 99.0603 | 438.205 |
| Total of 35 |   |   |   |   | 105689 | 47593.6 | 11870.1 |   |   |   |   |   | 6306.23 | 3467.11 | 15337.2 |
| Total of coaches to convert |   |   |   |   | 50163.9 | 22560.1 | 6669.76 |   |   |   | 15 | coaches | 3471.46 | 1909.58 | 8579.35 |
| Guarantee 5.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average saving, gal/yr |   |   |   |   |   |   | 339.145 |   |   |   |   |   |   |   |   |
| Required |   |   |   |   |   |   | 400 |   |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   | Not met |   |   |   |   |   |   |   |   |
| Unit 2217 is left out: it is already converted and its hours stop on May 8. Column P is an upper limit: it assumes the drag could be removed completely below 60 F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (5 more sheets in the original file: Corvane check, Bridge, Uncertainty, Log Phase 1, Log Phase 2)

## RB-26-071\_Coach\_2217\_findings.docx

[Open the file](output/RB-26-071_Coach_2217_findings.docx) · Word document, 170 KB

**To:** Bruce Hollis, General Manager, and Kathleen Brown, Director of Maintenance, Moosic Ridge Lines  
**From:** Roaring Brook Coach Works, Test and Development  
**Copy:** Corvane Thermal Systems  
**Date:** July 24, 2026 **Job:** RB-26-071, agreement MRL-2026-014, Exhibit C

#### The answers

**We recommend converting 15 of your 35 coaches.** The electric air conditioning does save fuel, but about half of what Corvane’s letter says: an average of **339 gallons a coach a year, not 732**. It met one of the three guarantees.

**1. Did it meet the guarantees?** One met, two not met.

| **Guarantee (Exhibit C)**                        | **Required**               | **Measured**                                           | **95% range**            | **Result**  |
|--------------------------------------------------|----------------------------|--------------------------------------------------------|--------------------------|-------------|
| 5.1 Less fuel used for air conditioning          | at least 40%               | 45%                                                    | 43 to 48%                | **Met**     |
| 5.2 Cooling on a 95 F day, in every driving mode | at least 95% of belt drive | 89% on the highway; over 100% in the other three modes | 87 to 90% on the highway | **Not met** |
| 5.3 Average fuel saved per coach per year        | at least 400 gal           | 339 gal                                                | 285 to 395 gal           | **Not met** |

**2. How much fuel would it save?** An average of 339 gallons a coach a year, give or take about 55. The chance that the true average reaches 400 is about 1 in 100. Single coaches run from 145 gallons (spare) to 474 (New York line). All 35 are in section 2.

**3. Why not 732?** Corvane’s arithmetic is right, but four things were left out or assumed. The largest is a new generator that drags on the engine all year, whether or not the air conditioning is running (180 gallons). Next is electricity that came from our shop charger and that your engines would have to supply (155 gallons). Section 3 gives every step.

**4. Which coaches?** These 15. Each saves between 382 and 474 gallons a year, 6,670 gallons together:

| **Garage** | **Work**            | **Units to convert**                     |
|------------|---------------------|------------------------------------------|
| Scranton   | New York line       | 2201, 2202, 2203, 2205, 2207, 2208, 2209 |
| Scranton   | Philadelphia line   | 2210, 2211, 2214                         |
| Hazleton   | I-81 / I-78 express | 2218, 2219, 2220, 2221, 2222             |

##### What to do by July 31

- Send Corvane written notice listing the 15 units above (Exhibit C, 8.1).

- In the same notice, open the price adjustment that 8.2 allows, because guarantees 5.2 and 5.3 were not met. You keep the right to order.

- Ask Corvane for two things: a way to stop the generator from turning when there is no cooling to do, and more time to decide on the seven Hazleton local coaches (section 4). The right to order them ends July 31.

#### 1. The three guarantees

**5.1 Fuel used for air conditioning: met.** Exhibit C counts the extra fuel burned when the air conditioning is switched on. For the same cooling, the electric system used 45 percent less. That definition leaves out the generator’s drag, because the generator turns with the air conditioning on or off. If the drag were counted, the reduction would be 38 percent. The guarantee is judged on its own wording, so it is met.

**5.2 Cooling on a 95 F day: not met.** It had to be met in each of the four driving modes. It falls short in one, the highway.

| **Cooling at 95 F, Btu/h** | **Belt drive** | **Electric** | **Electric as % of belt** | **95% needed** |
|----------------------------|----------------|--------------|---------------------------|----------------|
| Idle                       | 52,000         | 80,300       | 155%                      | Met            |
| Urban                      | 66,700         | 84,100       | 126%                      | Met            |
| Suburban                   | 84,200         | 86,000       | 102%                      | Met            |
| Highway                    | 98,700         | 87,400       | 89%                       | Not met        |

Corvane’s letter shows 97 percent on the highway. The difference is one sensor. The humidity probe in the supply duct was damaged on June 12, and we fitted a replacement before Phase 2. The replacement passed its check, but it reads low in damp air, which makes the cooling look larger than it was. We weighed the water the air conditioner drained in every run, and the probe’s figures would need at least a third more water than we collected. With the weighed water, the electric system’s cooling matches our fixed test loads of 52,000 and 26,000 Btu/h within about 1 percent. With the probe, it is 8 to 14 percent too high.

What passengers will notice: at a stop, about 55 percent more cooling than today, not the 70 percent in the letter. On the highway, less than today, but still above the 82,000 Btu/h the coach builder calls for with a full coach at 95 F.

**5.3 Annual fuel: not met.** The average over the 35 coaches is 339 gallons against 400. Exhibit C includes the two coaches retiring this year, so we did too.

#### 2. Fuel saved by each coach

We took the fuel each system burned in the test, in each driving mode and temperature, and applied it to each coach’s own engine hours for the year to June 30, 2026. The cooling is locked out below 60 F, so the electric system saves nothing in those hours. It costs a little, because of the generator. On average, 55% of a coach’s engine hours are below 60 F.

**Figure 1. Gallons saved a year by coach. Thin lines show the 95% range.**

(picture)

**How sure are we?** For the average, 95 percent sure of 285 to 395 gallons. Most of that range comes from comparing two test phases run on two batches of fuel. The range covers the test only. It does not cover differences between coach 2217 and your other coaches, or a different year. As a guide to weather, 100 more hours above 60 F in place of colder hours would add about 38 gallons a coach.

**Table 1. Every coach on belt drive, gallons a year**

| **Unit**    | **Work**            | **Engine hours** | **Hours 60 F and up** | **Gallons saved** | **95% range** | **Convert?**   | **Why not**       |
|-------------|---------------------|------------------|-----------------------|-------------------|---------------|----------------|-------------------|
| 2201        | New York line       | 3,509            | 1,588                 | **471**           | ± 80          | Yes            | –                 |
| 2202        | New York line       | 3,470            | 1,581                 | **473**           | ± 80          | Yes            | –                 |
| 2203        | New York line       | 3,279            | 1,543                 | **472**           | ± 75          | Yes            | –                 |
| 2204        | New York line       | 3,352            | 1,441                 | **409**           | ± 75          | No             | Retires 10/2026   |
| 2205        | New York line       | 3,525            | 1,601                 | **474**           | ± 85          | Yes            | –                 |
| 2207        | New York line       | 3,434            | 1,456                 | **416**           | ± 80          | Yes            | –                 |
| 2208        | New York line       | 3,341            | 1,518                 | **453**           | ± 75          | Yes            | –                 |
| 2209        | New York line       | 3,497            | 1,569                 | **468**           | ± 85          | Yes            | –                 |
| 2210        | Philadelphia line   | 3,410            | 1,502                 | **435**           | ± 75          | Yes            | –                 |
| 2211        | Philadelphia line   | 3,012            | 1,311                 | **382**           | ± 70          | Yes            | –                 |
| 2212        | Philadelphia line   | 3,171            | 1,458                 | **424**           | ± 70          | No             | Retires 12/2026   |
| 2214        | Philadelphia line   | 3,132            | 1,448                 | **430**           | ± 70          | Yes            | –                 |
| 2215        | Spare               | 1,438            | 644                   | **145**           | ± 25          | No             | Below 300         |
| 2216        | Spare               | 1,600            | 686                   | **149**           | ± 25          | No             | Below 300         |
| 2218        | I-81 / I-78 express | 3,356            | 1,522                 | **458**           | ± 75          | Yes            | –                 |
| 2219        | I-81 / I-78 express | 3,434            | 1,526                 | **453**           | ± 80          | Yes            | –                 |
| 2220        | I-81 / I-78 express | 3,420            | 1,525                 | **447**           | ± 75          | Yes            | –                 |
| 2221        | I-81 / I-78 express | 3,246            | 1,444                 | **414**           | ± 70          | Yes            | –                 |
| 2222        | I-81 / I-78 express | 3,100            | 1,426                 | **424**           | ± 70          | Yes            | –                 |
| 2223        | Local, college      | 2,905            | 1,389                 | **299**           | ± 40          | No             | Too close to call |
| 2224        | Local, college      | 2,896            | 1,314                 | **277**           | ± 40          | No             | Too close to call |
| 2226        | Local, college      | 2,908            | 1,279                 | **260**           | ± 40          | No             | Too close to call |
| 2227        | Local, college      | 2,811            | 1,344                 | **285**           | ± 40          | No             | Too close to call |
| 2228        | Local, college      | 2,985            | 1,340                 | **273**           | ± 40          | No             | Too close to call |
| 2229        | Local, college      | 2,957            | 1,358                 | **285**           | ± 40          | No             | Too close to call |
| 2230        | Local, college      | 2,911            | 1,310                 | **273**           | ± 40          | No             | Too close to call |
| 2232        | Resort shuttle      | 2,833            | 1,252                 | **232**           | ± 35          | No             | Below 300         |
| 2233        | Resort shuttle      | 2,739            | 1,254                 | **232**           | ± 35          | No             | Below 300         |
| 2234        | Resort shuttle      | 2,786            | 1,247                 | **233**           | ± 35          | No             | Below 300         |
| 2235        | Resort shuttle      | 2,971            | 1,365                 | **255**           | ± 35          | No             | Below 300         |
| 2236        | Resort shuttle      | 3,012            | 1,376                 | **254**           | ± 35          | No             | Below 300         |
| 2237        | Resort shuttle      | 2,722            | 1,270                 | **237**           | ± 35          | No             | Below 300         |
| 2239        | Resort shuttle      | 2,906            | 1,252                 | **227**           | ± 35          | No             | Below 300         |
| 2241        | Resort shuttle      | 2,822            | 1,272                 | **238**           | ± 35          | No             | Below 300         |
| 2243        | Resort shuttle      | 2,799            | 1,181                 | **212**           | ± 35          | No             | Below 300         |
| **Average** | **35 coaches**      | **3,020**        | **1,360**             | **339**           | **± 55**      | **15 coaches** |                   |

#### 3. From 732 gallons to 339

We repeated Corvane’s calculation from the same runs and got the same figure. The difference comes from the steps below. Taking them in another order would move some gallons from one step to another, but not change the total.

**Figure 2. Gallons per coach per year. “Drag” is the generator’s drag on the engine.**

(picture)

| **Step**                   | **Gallons** | **Why**                                                                                                                                                                                                          |
|----------------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Corvane’s letter           | 732         | 0.488 gallons an hour x 1,500 hours.                                                                                                                                                                             |
| Battery charge             | −155        | We charged the 48-volt battery from the wall before each set of cooling runs, and it then helped run the air conditioning. Your garages have no such charger, so the engine would have to make that electricity. |
| Same fuel                  | −10         | Phase 1 fuel had 10 percent biodiesel and less heat in each gallon than Phase 2 fuel. We put both on the Phase 2 fuel.                                                                                           |
| Actual A/C hours           | −53         | Your 35 coaches averaged 1,360 hours at 60 F and above, not 1,500. The 15 coaches we recommend averaged 1,504, close to Corvane’s figure.                                                                        |
| Actual routes and weather  | +5          | Your own mix of driving and temperatures, in place of the Exhibit C weights.                                                                                                                                     |
| Generator drag, A/C hours  | −81         | The belt-driven generator turns whenever the engine does. It costs 0.03 gallons an hour at idle and up to 0.09 on the highway.                                                                                   |
| Generator drag, below 60 F | −99         | The same drag in the 1,660 hours a year when there is no cooling to save fuel on.                                                                                                                                |
| **Roaring Brook result**   | **339**     | **Average of 35 coaches.**                                                                                                                                                                                       |

**Is the drag real?** In plain gallons, the two systems burn almost the same with the air conditioning off, so it is easy to miss. The richer Phase 2 fuel hid it. On June 18 the generator belt was off for three highway runs. The converted coach then burned 0.07 gallons an hour less, and matched the belt-drive coach to about 0.1 percent once the fuels were put on the same basis.

#### 4. Which coaches to convert

**Convert 15.** The lowest, 2211, is at 382 gallons, and its whole range is above your 300 minimum. So is every other coach on the list.

**Do not convert 2204 and 2212.** On hours they would pass (409 and 424 gallons), but they retire in October and December 2026. They also have a different engine from the coach we tested.

**Too close to call: the seven Hazleton local and college coaches** (2223, 2224, 2226, 2227, 2228, 2229, 2230). Their best estimates are 260 to 299 gallons, with a range of about ± 40. Unit 2223, at 299, is an even bet. The others are more likely below 300 than above. By your rule we leave all seven out. If you want a sixteenth coach, it should be 2223.

**Do not convert the two spares and the nine Mount Pocono shuttles.** The spares run too few hours. The shuttles spend much of their time idling, where the electric system saves least. None is above 255 gallons.

**What could change this.** If Corvane can stop the generator from turning below 60 F, the average could rise by up to 99 gallons, to about 438. The seven Hazleton coaches could then save up to 341 to 375 gallons. Most of the shuttles would sit near 300. These are upper limits; we have not tested such a change.

#### 5. Adjustments and assumptions

Exhibit C (7.1) asks us to state each adjustment and the reason. The workbook’s Adjustments sheet has the details.

- **Battery:** fuel added for the electricity the battery supplied in each run. The third run of each set, when the battery had nearly settled, gives almost the same average (342 gallons).

- **Fuel:** both phases put on equal heat content, from the laboratory certificates. Gallons are at 60 F. Matching the fuels by the June 18 runs instead would give 361 gallons, still short of 400.

- **Humidity probe:** Phase 2 cooling worked out from the weighed water. Phase 1 is used as measured, because that probe agreed with the water.

- **Cooling delivered:** for 5.1 only, electric fuel scaled to the belt-drive system’s cooling, as Exhibit C requires. Annual savings use the fuel actually burned.

- **Temperature:** we tested at 65, 80 and 95 F and drew straight lines between. Another reasonable method adds 12 gallons to the average.

- **Runs:** P1-17 was void and repeated. In P1-34 the ten seconds of the tank top-off were left out. The June 18 runs without the generator belt are used only as a check.

- **Next year:** we assumed the same hours, routes and weather as the year to June 30, 2026.

Released for the Test House (Exhibit C, 7.3): Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_
