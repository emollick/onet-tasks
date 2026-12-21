# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-0212\_KTW2\_tow\_model.xlsx

[Open the file](output/ENG-0212_KTW2_tow_model.xlsx) · Excel workbook, 973 KB

**Sheet: Start**

| KTW-2 tow model: line and bird in steady tow |   |
|---|---|
| Work order ENG-0212. Supports the rig memo for Melozitna Block 2. Units are stated on every input. |   |
| What it does | Finds where the bird hangs, the line shape, tensions, hook angle and bird pitch at a steady airspeed. It is plain spreadsheet formulas: no macros, nothing to install. |
| Sheets |   |
| Inputs | Bird, line, fairing, ship geometry, limits and the two fitted drag values. |
| Rigs | Nine rigs side by side with a pass or fail against each limit. Type your line length, fairing and ballast in column K ("Your rig"). |
| Speed sweep | One rig from 30 to 80 KIAS, with what the cockpit line-angle display and load cell should read. Pick the rig in B4. |
| July check | Model against the July 2025 runs, with the DS-07 4.2 tolerances. |
| Cockpit | Ground speed and wind limits by air temperature, for Exhibit B 3.6. |
| Calc rigs, Calc sweep, Calc July | The working. Do not type here. |
| July data | The 1 Hz telemetry as received, with a run tag and two worked columns added. |
| To rerun |   |
| Another line length | Rigs, column K, row 5. Read the checks below it. |
| Another bird | Inputs section 2: mass, CG, ring, fin. Set a new drag area in section 1, or fit it from flights of that bird. |
| New flight data | Put the 1 Hz data on July data with run tags, then goal seek as described on July check. |
| Method |   |
| Bird | A rigid body pivoting at the bridle ring. Weight at the CG, drag along the coil axis 1.5 m below the ring, fin lift at station 8.10. Solving for zero moment gives the pitch and the load on the ring. |
| Line | Split into 60 elements, stepped from the ring up to the hook. Each carries its weight, drag square to the line (from the airspeed component square to the line) and a little skin friction along it. No stretch, no bending stiffness. |
| Fairing | Drag from the maker's wind tunnel table at the chord Reynolds number. Never flown here. The multiplier in Inputs C8 lets you test a worse result. |
| Ship | Pitch against airspeed from the July runs. It sets the antenna height above the hook, and the gap between the cockpit angle display and true vertical. |
| Limits of the model |   |
|   | Steady, level, straight flight only. It says nothing about swing, snatch loads, turns, flutter of the fairing, or icing. Flight data stops at 70 KIAS; 80 KIAS is extrapolated. |
| Colours | Yellow with blue text: input. Green OK, red NO: checks. |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. Change them here and every sheet follows. Units are in column D. |   |   |   |   |
| 1. Calibrated drag (set from the July 2025 flights, see July check) |   |   |   |   |
|   | Bird drag area, whole bird and bridle | 0.321 | m² | Fitted. GA drawing says "not measured". Goal seek: July check, mean bird pitch difference to 0. |
|   | Bare TC-22 drag coefficient, normal to the line, on diameter | 1.445 | - | Fitted. Goal seek: July check, mean hook angle difference to 0. A steady round cylinder would be about 1.2; the extra fits a line that vibrates. |
|   | Skin friction coefficient along the line | 0.01 | - | Assumed. 0 or 0.02 changes the hook angle by 0.01° or less. |
|   | Fairing drag multiplier on the maker's data | 1 | - | 1.0 = PDS-0880. Not flown. Raise it to test what poor fairing performance does. |
| 2. Bird KTW-2 |   |   |   |   |
|   | Bird mass, no ballast | 168 | kg | Weight and balance record, 6 Feb 2026 |
|   | Bird CG station, no ballast | 4.205 | m | Weight and balance record, 6 Feb 2026 |
|   | Bridle ring station | 4.2 | m | KTW2-100 Rev D |
|   | Ring to coil axis | 1.5 | m | KTW2-100 Rev D |
|   | Horizontal fin area | 0.36 | m² | KTW2-100 Rev D |
|   | Fin lift slope, on fin area, hull included | 3 | per rad | KTW2-100 Rev D |
|   | Fin lift station | 8.1 | m | KTW2-100 Rev D |
|   | Nose ballast bay station | 1.1 | m | Weight and balance record, Limits |
|   | Tail ballast bay station | 7.6 | m | Weight and balance record, Limits |
|   | Maximum ballast in one bay | 20 | kg | Weight and balance record, Limits |
|   | Maximum bird mass, all up | 200 | kg | Weight and balance record, Limits. Hull frame 4 |
|   | Bird GPS antenna above coil axis, at ring station | 0.25 | m | Run cards, Instrumentation |
| 3. Line and fairing |   |   |   |   |
|   | Line diameter | 0.022 | m | Stock list, TC-22 |
|   | Line mass | 0.42 | kg/m | Stock list, TC-22 |
|   | Fairing mass | 0.18 | kg/m | PDS-0880 |
|   | Fairing chord | 0.08 | m | PDS-0880 |
|   | Fairing segment length | 0.3 | m | PDS-0880 |
|   | Fairing segments on the shelf | 40 | - | Stock list, 2 Mar 2026. More are 56 days away. |
| 4. Ship 2 geometry (RLC-02 Supplement 4, S4.4). FS positive aft, WL positive up |   |   |   |   |
|   | Cargo hook, FS | 3.35 | m | RLC-02 Supplement 4, S4.4 |
|   | Cargo hook, WL | 0.62 | m | RLC-02 Supplement 4, S4.4 |
|   | Radar altimeter antenna face, FS | 4.78 | m | RLC-02 Supplement 4, S4.4 |
|   | Radar altimeter antenna face, WL | 0.97 | m | RLC-02 Supplement 4, S4.4 |
|   | Ship GPS antenna, FS | 3.25 | m | RLC-02 Supplement 4, S4.4 |
|   | Ship GPS antenna, WL | 3.47 | m | RLC-02 Supplement 4, S4.4 |
|   | Ship pitch at 0 KIAS on the straight-line fit | 2.3725 | deg | Straight-line fit to July runs, nose up positive. Live from July check. |
|   | Ship pitch slope | -0.0796 | deg/kt | Same fit. Gives about -4.0° at 80 KIAS, which is 10 kt past the July data. |
| 5. Limits |   |   |   |   |
|   | Maximum airspeed, bird on tow | 80 | KIAS | RLC-02 Supplement 4, S4.2 |
|   | Line angle at hook, from TRUE vertical | 30 | deg | RLC-02 Supplement 4, S4.2 |
|   | Margin to hold on line angle | 1 | deg | DS-07, 4.3 |
|   | Minimum vertical separation, altimeter face to coil axis | 34 | m | Exhibit B, 3.2 |
|   | Margin to hold on separation | 0.3 | m | DS-07, 4.3 |
|   | Bird pitch limit, either way | 2.5 | deg | Exhibit B, 3.4 |
|   | Limit load factor, non-human external cargo | 2.5 | - | 14 CFR 27.865(a), called up by DS-07, 3.2 |
|   | Weak link tolerance | 0.08 | - | Stock list, WL series |
|   | Lowest limit load of any other item in the load path | 6.8 | kN | TC-22-T termination 6.8. Others: BR-2 bridle 9.0, hook 11.4 (1,160 kg), SH-10 shackle 14. |
|   | Maximum external load, belly hook | 1160 | kg | RLC-02 Supplement 4, S4.2 |
| 6. Conditions and constants |   |   |   |   |
|   | Air temperature for the rig sheets | -30 | °C | Small effect at fixed KIAS. It only moves the fairing Reynolds number. |
|   | Lowest airspeed on line | 38.9008 | KIAS | Live from Cockpit: lowest ground speed, full tailwind, warmest air, highest ground. |
|   | Gravity | 9.8066 | m/s² |   |
|   | Sea level standard density | 1.225 | kg/m³ |   |
|   | Metres per second in a knot | 0.5144 | m/s |   |
| 7. Airspeed indicator, external load (RLC-02 S4.3) |   |   |   |   |
|   | KIAS | KCAS |   |   |
|   | 30 | 30 |   | KIAS to KCAS, straight lines between points. KCAS is taken as equivalent airspeed (the difference is under 0.1 kt here). |
|   | 40 | 39.8 |   |   |
|   | 50 | 49.3 |   |   |
|   | 60 | 58.9 |   |   |
|   | 70 | 68.4 |   |   |

… (9 more rows in the original file)

**Sheet: Rigs**

| Rigs: side by side at the top of the approved airspeed range |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Overwrite any column, or use "Your rig". Columns are worst case: 80 KIAS for angle, tension and separation; both ends of the line-speed range for bird pitch. |   |   |   |   |   |   |   |   |   |   |
| Rig | Unit | 1. PROPOSED | 2. 40 m line as it is (R. Young) | 3. 40 m, maximum ballast | 4. 40 m, maximum ballast and all fairing | 5. Proposed, no fairing | 6. Proposed, fairing at hook end | 7. Proposed, plus 2 nose and 2 tail | 8. July 30 m rig, bird as weighed Feb 2026 | 9. Your rig |
| Line length, hook beam to bridle ring, weak link included | m | 34.55 | 40 | 40 | 40 | 34.55 | 34.55 | 34.55 | 30 | 34.55 |
| Fairing segments fitted | - | 40 | 0 | 0 | 40 | 0 | 40 | 40 | 0 | 40 |
| Fairing starts this far above the ring | m | 0 | 0 | 0 | 0 | 0 | 22.55 | 0 | 0 | 0 |
| Nose bay ballast | kg | 10 | 0 | 13 | 13 | 10 | 10 | 12 | 0 | 10 |
| Tail bay ballast | kg | 16 | 0 | 19 | 19 | 16 | 16 | 18 | 0 | 16 |
| Weak link, nominal | kN | 6 | 5 | 6 | 6 | 6 | 6 | 6 | 5 | 6 |
| Weak link position: hook or ring | - | hook | ring | hook | hook | hook | hook | hook | ring | hook |
| Results |   |   |   |   |   |   |   |   |   |   |
| Bird mass with ballast | kg | 194 | 168 | 200 | 200 | 194 | 194 | 198 | 168 | 194 |
| Bird CG station | m | 4.3249 | 4.205 | 4.3257 | 4.3257 | 4.3249 | 4.3249 | 4.3255 | 4.205 | 4.3249 |
| Line angle at hook, from true vertical | deg | 28.2708 | 39.5548 | 35.7673 | 30.7732 | 33.7133 | 28.1914 | 27.8481 | 34.1557 | 28.2708 |
| Tension at hook | kN | 2.1121 | 1.88 | 2.1646 | 2.1897 | 2.0876 | 2.1096 | 2.1502 | 1.8446 | 2.1121 |
| Tension at weak link | kN | 2.1121 | 1.7286 | 2.1646 | 2.1897 | 2.0876 | 2.1096 | 2.1502 | 1.7286 | 2.1121 |
| Weak link must not part below (tension x 2.5) | kN | 5.2803 | 4.3214 | 5.4114 | 5.4742 | 5.219 | 5.2739 | 5.3754 | 4.3214 | 5.2803 |
| Weak link parts between: low | kN | 5.52 | 4.6 | 5.52 | 5.52 | 5.52 | 5.52 | 5.52 | 4.6 | 5.52 |
| Weak link parts between: high | kN | 6.48 | 5.4 | 6.48 | 6.48 | 6.48 | 6.48 | 6.48 | 5.4 | 6.48 |
| Vertical separation, altimeter face to coil axis | m | 34.7756 | 37.2863 | 38.2456 | 39.6137 | 33.6186 | 33.9145 | 34.8313 | 29.2972 | 34.7756 |
| Bird pitch at maximum airspeed (nose up +) | deg | -1.9261 | -3.9763 | -1.8321 | -1.8321 | -1.9261 | -1.9261 | -1.8632 | -3.9763 | -1.9261 |
| Bird pitch at lowest line airspeed | deg | 1.7832 | -1.7835 | 1.871 | 1.871 | 1.7832 | 1.7832 | 1.8422 | -1.7835 | 1.7832 |
| Checks. Each must read OK |   |   |   |   |   |   |   |   |   |   |
| Line angle, DS-07 margin held |   | OK | NO | NO | NO | NO | OK | OK | NO | OK |
| Line angle, flight manual limit |   | OK | NO | NO | NO | NO | OK | OK | NO | OK |
| Separation, DS-07 margin held |   | OK | OK | OK | OK | NO | NO | OK | NO | OK |
| Separation, Exhibit B limit |   | OK | OK | OK | OK | NO | NO | OK | NO | OK |
| Bird pitch within limit, both ends |   | OK | NO | OK | OK | OK | OK | OK | NO | OK |
| Weak link low end (DS-07 3.2) |   | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Weak link high end (DS-07 3.3) |   | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Bird mass and bay limits |   | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Fairing in stock |   | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| External load on hook |   | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| No loose line left on the hook if the link parts |   | OK | NO | OK | OK | OK | OK | OK | NO | OK |
| ALL CHECKS |   | OK | NO | NO | NO | NO | NO | OK | NO | OK |
| Dynamic pressure at lowest line airspeed (used for row 24) | Pa | 243.061 | 243.061 | 243.061 | 243.061 | 243.061 | 243.061 | 243.061 | 243.061 | 243.061 |
| Sign and datum notes |   |   |   |   |   |   |   |   |   |   |
| Line angle here is from true vertical, which is what the 30° limit means. The cockpit display reads from the ship's own vertical axis. See Speed sweep for what the display will show. |   |   |   |   |   |   |   |   |   |   |
| Separation is taken at the ring station on the coil axis. Within ±2.5° of pitch the axis is level enough that the choice of station matters by 0.2 m at most. |   |   |   |   |   |   |   |   |   |   |
| A rig whose angle passes at the top of the range passes at every lower speed. Same for separation and tension. The Speed sweep sheet shows this. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Speed sweep**

| Speed sweep: one rig over the whole airspeed range |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick the rig by its column number on the Rigs sheet. Use this sheet for the first-flight card. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rig number (1 to 9) | 1 | 1. PROPOSED |   |   |   |   |   |   |   |   |   |   |   |
| KIAS | KCAS | Line angle, TRUE vertical, deg | Ship pitch, deg | COCKPIT display, line angle, deg | Tension at hook, kN | COCKPIT load cell, raw, kN | Tension at ring, kN | Bird pitch, deg | Separation, m | Ring aft of hook, m | Angle within DS-07 margin | Separation within DS-07 margin | Bird pitch within limit |
| 30 | 30 | 4.7179 | -0.0162 | 4.7017 | 2.061 | 2.1178 | 1.8977 | 2.7726 | 36.3531 | 1.6601 | OK | OK | NO |
| 35 | 34.9 | 6.3543 | -0.4143 | 5.9399 | 2.0609 | 2.1177 | 1.8977 | 2.2232 | 36.3267 | 2.2341 | OK | OK | OK |
| 40 | 39.8 | 8.213 | -0.8125 | 7.4005 | 2.0616 | 2.1184 | 1.8986 | 1.6649 | 36.2817 | 2.886 | OK | OK | OK |
| 45 | 44.55 | 10.2197 | -1.2106 | 9.0091 | 2.0632 | 2.12 | 1.9005 | 1.1295 | 36.2162 | 3.5916 | OK | OK | OK |
| 50 | 49.3 | 12.4206 | -1.6087 | 10.8119 | 2.0658 | 2.1226 | 1.9035 | 0.6103 | 36.1233 | 4.3697 | OK | OK | OK |
| 55 | 54.1 | 14.8101 | -2.0068 | 12.8033 | 2.0698 | 2.1265 | 1.9079 | 0.1095 | 35.9979 | 5.2183 | OK | OK | OK |
| 60 | 58.9 | 17.3459 | -2.4049 | 14.941 | 2.0751 | 2.1318 | 1.9137 | -0.3624 | 35.8361 | 6.1253 | OK | OK | OK |
| 65 | 63.65 | 19.9781 | -2.8031 | 17.175 | 2.0818 | 2.1385 | 1.921 | -0.7985 | 35.6359 | 7.0763 | OK | OK | OK |
| 70 | 68.4 | 22.6903 | -3.2012 | 19.4891 | 2.0901 | 2.1468 | 1.93 | -1.203 | 35.3941 | 8.0662 | OK | OK | OK |
| 75 | 73.2 | 25.4766 | -3.5993 | 21.8773 | 2.1002 | 2.1569 | 1.9408 | -1.5799 | 35.1063 | 9.095 | OK | OK | OK |
| 80 | 78 | 28.2708 | -3.9974 | 24.2734 | 2.1121 | 2.1688 | 1.9534 | -1.9261 | 34.7756 | 10.1399 | OK | OK | OK |
| 64 | 62.7 | 19.4442 | -2.7234 | 16.7208 | 2.0803 | 2.1371 | 1.9194 | -0.7138 | 35.6792 | 6.8827 | OK | OK | OK |
| Row 19 is a spare: type any speed. Keep rows 8 to 18 in rising order. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the angle limit is met |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KIAS at limit less DS-07 margin |   | not below 80 KIAS |   |   |   |   |   |   |   |   |   |   |   |
| KIAS at flight manual limit |   | not below 80 KIAS |   |   |   |   |   |   |   |   |   |   |   |
| The display reads low by the nose-down pitch of the ship, because its zero is the ship's vertical axis. 30° true shows as about 26° on the display at 80 KIAS. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Still-air hang check: bird hung from its ring, no wind. Bird should sit nose up by, deg |   |   |   |   |   |   | 4.7617 |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: July check**

| July 2025 check: model against flight, run by run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 4.2. Measured values are live averages of the 1 Hz data on the July data sheet, over the run card times. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Flight | Use in check? | KIAS | OAT, °C | Press. alt., m | Ship pitch, deg | Line angle, true: flight | model | diff, deg | Tension at hook: flight, kN | model | diff, % | Bird below ship GPS: flight, m | model | diff, m |
| R01 | 1 | yes | 39.8489 | 15.1289 | 295.961 | -0.8089 | 10.9111 | 10.8902 | -0.0209 | 1.6921 | 1.6874 | -0.2783 | 33.847 | 33.8462 | -0.0007 |
| R02 | 1 | yes | 39.7977 | 15.2148 | 300.54 | -0.8125 | 10.9727 | 10.8634 | -0.1093 | 1.6874 | 1.6874 | 0.0007 | 33.8413 | 33.8475 | 0.0062 |
| R03 | 1 | no | 50.7506 | 15.3341 | 295.441 | -1.6506 | 17.0624 | 16.9621 | -0.1002 | 1.7 | 1.6928 | -0.4237 | 33.4432 | 33.4791 | 0.0359 |
| R03R | 1 | yes | 49.8198 | 15.4233 | 285.147 | -1.6244 | 16.4419 | 16.4029 | -0.0389 | 1.6969 | 1.6921 | -0.2823 | 33.5086 | 33.5198 | 0.0113 |
| R04 | 1 | yes | 50.0929 | 15.4333 | 279.146 | -1.6048 | 16.5857 | 16.5656 | -0.0201 | 1.6963 | 1.6923 | -0.234 | 33.5101 | 33.5082 | -0.0019 |
| R05 | 1 | yes | 60.2829 | 15.3866 | 281.568 | -2.4573 | 22.9707 | 22.9708 | 0.0001 | 1.7131 | 1.7027 | -0.6064 | 32.9474 | 32.9434 | -0.004 |
| R06 | 1 | yes | 60.2506 | 15.2247 | 290.69 | -2.3812 | 22.9965 | 22.95 | -0.0464 | n/a | 1.7027 | n/a | 32.9467 | 32.9459 | -0.0008 |
| R07 | 1 | yes | 70.0744 | 15.0436 | 299.153 | -3.1756 | 29.3103 | 29.3187 | 0.0084 | 1.7249 | 1.7188 | -0.3539 | 32.1875 | 32.1739 | -0.0137 |
| R08 | 1 | yes | 69.7913 | 14.9375 | 299.447 | -3.175 | 29.1225 | 29.1349 | 0.0124 | 1.7289 | 1.7183 | -0.6133 | 32.209 | 32.1992 | -0.0098 |
| R09 | 2 | yes | 39.8432 | 13.558 | 296.591 | -0.8034 | 9.8193 | 9.7761 | -0.0432 | 1.8878 | 1.8841 | -0.2003 | 33.8959 | 33.8965 | 0.0006 |
| R10 | 2 | yes | 39.9722 | 13.6167 | 300.177 | -0.7967 | 9.8178 | 9.8372 | 0.0194 | 1.8889 | 1.8841 | -0.2535 | 33.8998 | 33.894 | -0.0058 |
| R11 | 2 | no | 50.2476 | 13.7536 | 294.459 | -1.5964 | 14.7798 | 15.016 | 0.2362 | 1.9279 | 1.8886 | -2.0385 | 33.6315 | 33.6172 | -0.0144 |
| R12 | 2 | yes | 50.2547 | 13.843 | 285.342 | -1.6628 | 15.0651 | 15.0199 | -0.0452 | 1.8945 | 1.8886 | -0.3063 | 33.6165 | 33.6167 | 0.0002 |
| R13 | 2 | yes | 60.0774 | 13.844 | 279.219 | -2.4226 | 20.7071 | 20.7086 | 0.0015 | 1.9025 | 1.898 | -0.2331 | 33.1621 | 33.1699 | 0.0078 |
| R14 | 2 | yes | 59.8424 | 13.7718 | 281.868 | -2.3424 | 20.5988 | 20.5674 | -0.0314 | 1.9058 | 1.8977 | -0.4256 | 33.1849 | 33.1831 | -0.0018 |
| R15 | 2 | yes | 69.6625 | 13.6363 | 290.036 | -3.205 | 26.5413 | 26.543 | 0.0017 | 1.9266 | 1.9126 | -0.7266 | 32.5429 | 32.5442 | 0.0013 |
| R16 | 2 | yes | 69.7937 | 13.462 | 298.029 | -3.2304 | 26.6468 | 26.6236 | -0.0232 | 1.9225 | 1.9129 | -0.4997 | 32.5405 | 32.5342 | -0.0063 |
|   |   | Flight 1 | Flight 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Bird mass as flown, kg |   | 160 | 180 |   |   |   | Runs used only |   |   |   |   |   |   |   |   |
| Bird CG station as flown, m |   | 4.35 | 4.333 |   |   |   |   |   | Line angle, deg |   |   | Tension, % |   |   | Vertical, m |
| Line length hook to ring, m (plain) |   | 30 | 30 |   |   |   | DS-07 tolerance |   | 1 |   |   | 3 |   |   | 0.3 |
| Load cell zero, kN |   | 0.06 |   |   |   |   | Largest difference |   | 0.1093 |   |   | 0.7266 |   |   | 0.0137 |
| Load cell check: scale weight, kg |   | 172.6 |   |   |   |   | Mean difference |   | -0.0223 |   |   | -0.358 |   |   | -0.0012 |
| Load cell check: reading, kN |   | 1.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load cell factor, true over (reading less zero) |   | 1.0016 |   |   |   |   | To refit for new flight data: Data &gt; What-If &gt; Goal Seek. Set S27 to 0 by changing Inputs C5 (bird drag area). Then set J27 to 0 by changing Inputs C6 (line drag). |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | The two fits barely affect each other: bird pitch does not depend on line drag. |   |   |   |   |   |   |   |   |
| Ship pitch against airspeed (straight line through all runs) |   |   |   |   |   |   | Line angle: the swing-frame reading is from the ship's vertical axis. True angle = reading minus ship pitch (nose up +). At 70 KIAS the ship is 3.2° nose down, so 26.1° on the display is 29.3° true. |   |   |   |   |   |   |   |   |
| Intercept, deg |   | 2.3725 |   |   |   |   | Float GPS fixes (fix\_q = 5) are dropped from the position averages. Times on the run cards are AKDT; the data is UTC (8 h ahead). |   |   |   |   |   |   |   |   |
| Slope, deg per kt |   | -0.0796 | All runs. Pitch depends on speed, not on the rig, within 0.1° across the two bird weights. |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cockpit**

| Cockpit: ground speed and wind limits from air temperature |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Holds for any rig that passes every check up to the maximum airspeed. If you change to a rig with a lower speed limit, change the airspeed in C5. |   |   |   |   |   |   |   |   |   |   |   |
|   | Contract wind limit | 10 | m/s | Exhibit B, 3.5 |   |   |   |   |   |   |   |
|   | Airspeed limit for the rig | 80 | KIAS | RLC-02 Supplement 4. Overwrite for a slower rig. |   |   |   |   |   |   |   |
|   | Lowest contract ground speed | 30 | m/s | Exhibit B, 3.3 |   |   |   |   |   |   |   |
|   | Highest contract ground speed | 35 | m/s | Exhibit B, 3.3 |   |   |   |   |   |   |   |
|   | Lowest ship height above sea level | 125 | m | Ground 60 m + bird 30 m + separation 35 m. Densest air, so the worst case for ground speed. |   |   |   |   |   |   |   |
|   | Highest ship height above sea level | 515 | m | Ground 450 m + 30 m + 35 m |   |   |   |   |   |   |   |
|   | Sea level pressure | 1013.25 | hPa | Standard. A cold high of 1040 hPa costs about 0.5 m/s. |   |   |   |   |   |   |   |
|   | Calibrated airspeed at the limit | 78 | KCAS | RLC-02 S4.3 |   |   |   |   |   |   |   |
|   | Lowest airspeed on line | 38.9008 | KIAS | 30 m/s over the ground, full tailwind, 0 °C, highest ground |   |   |   |   |   |   |   |
|   | Table 1. Worst case over the block (lowest ship height unless stated). Never less than needed: floors are capped at 30 m/s. |   |   |   |   |   |   |   |   |   |   |
|   | OAT, °C | Density, kg/m³ | True airspeed at limit, m/s | Headwind up to which 30 m/s holds, m/s | same, kt | Lowest ground speed upwind (full wind), m/s | same, kt | KIAS needed for 30 m/s into full wind | Downwind, KIAS from | Downwind, KIAS to | Same limit at highest ground: lowest ground speed, m/s |
|   | -30 | 1.4303 | 37.1348 | 7.1348 | 13.8689 | 27.1348 | 52.7459 | 86.335 | 42.3254 | 75.3291 | 28.0097 |
|   | -25 | 1.4015 | 37.5147 | 7.5147 | 14.6073 | 27.5147 | 53.4843 | 85.4395 | 41.8776 | 74.5537 | 28.3985 |
|   | -20 | 1.3738 | 37.8907 | 7.8907 | 15.3383 | 27.8907 | 54.2153 | 84.5706 | 41.4432 | 73.8014 | 28.7835 |
|   | -15 | 1.3472 | 38.2631 | 8.2631 | 16.0622 | 28.2631 | 54.9391 | 83.7271 | 41.0214 | 73.071 | 29.1646 |
|   | -10 | 1.3216 | 38.6319 | 8.6319 | 16.779 | 28.6319 | 55.6559 | 82.9077 | 40.6118 | 72.3615 | 29.5421 |
|   | -5 | 1.297 | 38.9971 | 8.9971 | 17.4891 | 28.9971 | 56.366 | 82.1114 | 40.2136 | 71.672 | 29.9159 |
|   | 0 | 1.2732 | 39.359 | 9.359 | 18.1925 | 29.359 | 57.0695 | 81.3371 | 39.8317 | 71.0015 | 30 |
|   | Table 2. Ground speed into wind at the airspeed limit, m/s, capped at the 35 m/s contract top. Shaded: below 30 m/s, relief needed. |   |   |   |   |   |   |   |   |   |   |
|   | OAT, °C   \|   headwind, m/s → | 0 | 2 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |   |
|   | -30 | 35 | 35 | 33.1348 | 32.1348 | 31.1348 | 30.1348 | 29.1348 | 28.1348 | 27.1348 |   |
|   | -25 | 35 | 35 | 33.5147 | 32.5147 | 31.5147 | 30.5147 | 29.5147 | 28.5147 | 27.5147 |   |
|   | -20 | 35 | 35 | 33.8907 | 32.8907 | 31.8907 | 30.8907 | 29.8907 | 28.8907 | 27.8907 |   |
|   | -15 | 35 | 35 | 34.2631 | 33.2631 | 32.2631 | 31.2631 | 30.2631 | 29.2631 | 28.2631 |   |
|   | -10 | 35 | 35 | 34.6319 | 33.6319 | 32.6319 | 31.6319 | 30.6319 | 29.6319 | 28.6319 |   |
|   | -5 | 35 | 35 | 34.9971 | 33.9971 | 32.9971 | 31.9971 | 30.9971 | 29.9971 | 28.9971 |   |
|   | 0 | 35 | 35 | 35 | 34.359 | 33.359 | 32.359 | 31.359 | 30.359 | 29.359 |   |
|   | Table 3. Same as Table 2, in knots. |   |   |   |   |   |   |   |   |   |   |
|   | OAT, °C   \|   headwind, kt → | 0 | 3.8877 | 7.7754 | 9.7192 | 11.6631 | 13.6069 | 15.5508 | 17.4946 | 19.4385 |   |
|   | -30 | 68.0346 | 68.0346 | 64.4089 | 62.4651 | 60.5213 | 58.5774 | 56.6336 | 54.6897 | 52.7459 |   |
|   | -25 | 68.0346 | 68.0346 | 65.1473 | 63.2035 | 61.2597 | 59.3158 | 57.372 | 55.4281 | 53.4843 |   |
|   | -20 | 68.0346 | 68.0346 | 65.8783 | 63.9345 | 61.9907 | 60.0468 | 58.103 | 56.1591 | 54.2153 |   |
|   | -15 | 68.0346 | 68.0346 | 66.6022 | 64.6583 | 62.7145 | 60.7706 | 58.8268 | 56.8829 | 54.9391 |   |
|   | -10 | 68.0346 | 68.0346 | 67.319 | 65.3752 | 63.4313 | 61.4875 | 59.5436 | 57.5998 | 55.6559 |   |
|   | -5 | 68.0346 | 68.0346 | 68.0291 | 66.0852 | 64.1414 | 62.1975 | 60.2537 | 58.3098 | 56.366 |   |
|   | 0 | 68.0346 | 68.0346 | 68.0346 | 66.7887 | 64.8448 | 62.901 | 60.9572 | 59.0133 | 57.0695 |   |

**Sheet: Calc rigs**

| Calculation: rigs at maximum airspeed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No inputs here. Marches the line from the bridle ring (element 1) up to the hook in 60 equal elements. One block of 10 columns per case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | 1. PROPOSED |   |   |   |   |   |   |   |   |   | 2. 40 m line as it is (R. Young) |   |   |   |   |
| KIAS | 80 |   |   |   |   |   |   |   |   |   | 80 |   |   |   |   |
| KCAS | 78 |   |   |   |   |   |   |   |   |   | 78 |   |   |   |   |
| Equivalent airspeed, m/s | 40.1266 |   |   |   |   |   |   |   |   |   | 40.1266 |   |   |   |   |
| Dynamic pressure q, Pa | 986.215 |   |   |   |   |   |   |   |   |   | 986.215 |   |   |   |   |
| Air temp, °C | -30 |   |   |   |   |   |   |   |   |   | -30 |   |   |   |   |
| Pressure altitude, m | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Density, kg/m³ | 1.4517 |   |   |   |   |   |   |   |   |   | 1.4517 |   |   |   |   |
| True airspeed, m/s | 36.8603 |   |   |   |   |   |   |   |   |   | 36.8603 |   |   |   |   |
| Bird mass, kg | 194 |   |   |   |   |   |   |   |   |   | 168 |   |   |   |   |
| Bird CG station, m | 4.3249 |   |   |   |   |   |   |   |   |   | 4.205 |   |   |   |   |
| Bird weight, N | 1902.49 |   |   |   |   |   |   |   |   |   | 1647.52 |   |   |   |   |
| Bird drag, N | 316.575 |   |   |   |   |   |   |   |   |   | 316.575 |   |   |   |   |
| Pitch, first pass, rad | -0.0338 |   |   |   |   |   |   |   |   |   | -0.0704 |   |   |   |   |
| Pitch, Newton 1, rad | -0.0336 |   |   |   |   |   |   |   |   |   | -0.0694 |   |   |   |   |
| Pitch, Newton 2, rad | -0.0336 |   |   |   |   |   |   |   |   |   | -0.0694 |   |   |   |   |
| Fin lift, N (up +) | -35.8056 |   |   |   |   |   |   |   |   |   | -73.9184 |   |   |   |   |
| Horizontal load at ring, N | 316.396 |   |   |   |   |   |   |   |   |   | 315.813 |   |   |   |   |
| Vertical load at ring, N | 1927.66 |   |   |   |   |   |   |   |   |   | 1699.48 |   |   |   |   |
| Line length hook to ring, m | 34.55 |   |   |   |   |   |   |   |   |   | 40 |   |   |   |   |
| Element length, m | 0.5758 |   |   |   |   |   |   |   |   |   | 0.6667 |   |   |   |   |
| Fairing length, m | 12 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Fairing start above ring, m | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Kinematic viscosity, m²/s | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Fairing Reynolds number | 270173 |   |   |   |   |   |   |   |   |   | 269180 |   |   |   |   |
| Fairing cd used | 0.1196 |   |   |   |   |   |   |   |   |   | 0.1196 |   |   |   |   |
| RESULT bird pitch, deg | -1.9261 |   |   |   |   |   |   |   |   |   | -3.9763 |   |   |   |   |
| RESULT tension at ring, N | 1953.45 |   |   |   |   |   |   |   |   |   | 1728.58 |   |   |   |   |
| RESULT tension at hook, N | 2112.1 |   |   |   |   |   |   |   |   |   | 1879.99 |   |   |   |   |
| RESULT line angle at hook, true, deg | 28.2708 |   |   |   |   |   |   |   |   |   | 39.5548 |   |   |   |   |
| RESULT ring aft of hook, m | 10.1399 |   |   |   |   |   |   |   |   |   | 17.8042 |   |   |   |   |
| RESULT ring below hook, m | 32.8276 |   |   |   |   |   |   |   |   |   | 35.3411 |   |   |   |   |
| Element, counted from the ring | faired fraction | sin, node | cos, node | sin, mid | cos, mid | angle mid, rad | H, N | V, N | aft, m | down, m | faired fraction | sin, node | cos, node | sin, mid | cos, mid |
| 0 |   |   |   |   |   |   | 316.396 | 1927.66 | 0 | 0 |   |   |   |   |   |
| 1 | 1 | 0.162 | 0.9868 | 0.1632 | 0.9866 | 0.1639 | 321.618 | 1930.2 | 0.094 | 0.5681 | 0 | 0.1827 | 0.9832 | 0.1883 | 0.9821 |
| 2 | 1 | 0.1644 | 0.9864 | 0.1655 | 0.9862 | 0.1663 | 326.834 | 1932.74 | 0.1893 | 1.136 | 0 | 0.1939 | 0.981 | 0.1994 | 0.9799 |
| 3 | 1 | 0.1667 | 0.986 | 0.1679 | 0.9858 | 0.1687 | 332.043 | 1935.27 | 0.286 | 1.7037 | 0 | 0.2049 | 0.9788 | 0.2104 | 0.9776 |
| 4 | 1 | 0.1691 | 0.9856 | 0.1703 | 0.9854 | 0.1711 | 337.247 | 1937.79 | 0.384 | 2.2711 | 0 | 0.2158 | 0.9764 | 0.2213 | 0.9752 |
| 5 | 1 | 0.1715 | 0.9852 | 0.1726 | 0.985 | 0.1735 | 342.444 | 1940.29 | 0.4834 | 2.8383 | 0 | 0.2266 | 0.974 | 0.232 | 0.9727 |
| 6 | 1 | 0.1738 | 0.9848 | 0.175 | 0.9846 | 0.1759 | 347.634 | 1942.78 | 0.5842 | 3.4052 | 0 | 0.2373 | 0.9714 | 0.2426 | 0.9701 |
| 7 | 1 | 0.1761 | 0.9844 | 0.1773 | 0.9842 | 0.1782 | 352.819 | 1945.27 | 0.6863 | 3.9719 | 0 | 0.2479 | 0.9688 | 0.2532 | 0.9674 |
| 8 | 1 | 0.1785 | 0.9839 | 0.1796 | 0.9837 | 0.1806 | 357.997 | 1947.74 | 0.7897 | 4.5384 | 0 | 0.2584 | 0.966 | 0.2635 | 0.9646 |
| 9 | 1 | 0.1808 | 0.9835 | 0.1819 | 0.9833 | 0.1829 | 363.168 | 1950.2 | 0.8945 | 5.1046 | 0 | 0.2687 | 0.9632 | 0.2738 | 0.9618 |
| 10 | 1 | 0.1831 | 0.9831 | 0.1842 | 0.9829 | 0.1853 | 368.333 | 1952.65 | 1.0006 | 5.6706 | 0 | 0.2789 | 0.9603 | 0.284 | 0.9588 |
| 11 | 1 | 0.1854 | 0.9827 | 0.1865 | 0.9825 | 0.1876 | 373.491 | 1955.09 | 1.108 | 6.2363 | 0 | 0.289 | 0.9573 | 0.294 | 0.9558 |
| 12 | 1 | 0.1876 | 0.9822 | 0.1888 | 0.982 | 0.1899 | 378.643 | 1957.53 | 1.2167 | 6.8018 | 0 | 0.2989 | 0.9543 | 0.3039 | 0.9527 |
| 13 | 1 | 0.1899 | 0.9818 | 0.191 | 0.9816 | 0.1922 | 383.788 | 1959.95 | 1.3267 | 7.367 | 0 | 0.3087 | 0.9511 | 0.3136 | 0.9496 |
| 14 | 1 | 0.1922 | 0.9814 | 0.1933 | 0.9811 | 0.1945 | 388.927 | 1962.36 | 1.438 | 7.932 | 0 | 0.3184 | 0.9479 | 0.3232 | 0.9463 |
| 15 | 1 | 0.1944 | 0.9809 | 0.1955 | 0.9807 | 0.1968 | 394.058 | 1964.76 | 1.5506 | 8.4967 | 0 | 0.328 | 0.9447 | 0.3327 | 0.943 |
| 16 | 1 | 0.1966 | 0.9805 | 0.1978 | 0.9803 | 0.1991 | 399.183 | 1967.15 | 1.6644 | 9.0612 | 0 | 0.3374 | 0.9414 | 0.3421 | 0.9397 |
| 17 | 1 | 0.1989 | 0.98 | 0.2 | 0.9798 | 0.2013 | 404.301 | 1969.53 | 1.7796 | 9.6254 | 0 | 0.3467 | 0.938 | 0.3513 | 0.9363 |
| 18 | 1 | 0.2011 | 0.9796 | 0.2022 | 0.9793 | 0.2036 | 409.412 | 1971.9 | 1.896 | 10.1893 | 0 | 0.3559 | 0.9345 | 0.3604 | 0.9328 |
| 19 | 1 | 0.2033 | 0.9791 | 0.2044 | 0.9789 | 0.2058 | 414.517 | 1974.26 | 2.0137 | 10.753 | 0 | 0.3649 | 0.931 | 0.3694 | 0.9293 |
| 20 | 1 | 0.2055 | 0.9787 | 0.2066 | 0.9784 | 0.2081 | 419.614 | 1976.61 | 2.1327 | 11.3164 | 0 | 0.3738 | 0.9275 | 0.3782 | 0.9257 |
| 21 | 0.8394 | 0.2077 | 0.9782 | 0.2092 | 0.9779 | 0.2108 | 426.598 | 1978.38 | 2.2531 | 11.8795 | 0 | 0.3826 | 0.9239 | 0.3869 | 0.9221 |
| 22 | 0 | 0.2108 | 0.9775 | 0.2148 | 0.9767 | 0.2165 | 443.42 | 1977.07 | 2.3769 | 12.4419 | 0 | 0.3912 | 0.9203 | 0.3955 | 0.9185 |
| 23 | 0 | 0.2188 | 0.9758 | 0.2229 | 0.9749 | 0.2247 | 460.15 | 1975.64 | 2.5052 | 13.0033 | 0 | 0.3997 | 0.9166 | 0.404 | 0.9148 |
| 24 | 0 | 0.2268 | 0.9739 | 0.2308 | 0.973 | 0.2329 | 476.784 | 1974.08 | 2.6381 | 13.5635 | 0 | 0.4081 | 0.9129 | 0.4123 | 0.9111 |

… (36 more rows and more columns in the original file)

**Sheet: Calc sweep**

| Calculation: speed sweep of the selected rig |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No inputs here. Marches the line from the bridle ring (element 1) up to the hook in 60 equal elements. One block of 10 columns per case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | sweep 1 |   |   |   |   |   |   |   |   |   | sweep 2 |   |   |   |   |
| KIAS | 30 |   |   |   |   |   |   |   |   |   | 35 |   |   |   |   |
| KCAS | 30 |   |   |   |   |   |   |   |   |   | 34.9 |   |   |   |   |
| Equivalent airspeed, m/s | 15.4333 |   |   |   |   |   |   |   |   |   | 17.9541 |   |   |   |   |
| Dynamic pressure q, Pa | 145.89 |   |   |   |   |   |   |   |   |   | 197.439 |   |   |   |   |
| Air temp, °C | -30 |   |   |   |   |   |   |   |   |   | -30 |   |   |   |   |
| Pressure altitude, m | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Density, kg/m³ | 1.4517 |   |   |   |   |   |   |   |   |   | 1.4517 |   |   |   |   |
| True airspeed, m/s | 14.177 |   |   |   |   |   |   |   |   |   | 16.4926 |   |   |   |   |
| Bird mass, kg | 194 |   |   |   |   |   |   |   |   |   | 194 |   |   |   |   |
| Bird CG station, m | 4.3249 |   |   |   |   |   |   |   |   |   | 4.3249 |   |   |   |   |
| Bird weight, N | 1902.49 |   |   |   |   |   |   |   |   |   | 1902.49 |   |   |   |   |
| Bird drag, N | 46.8306 |   |   |   |   |   |   |   |   |   | 63.378 |   |   |   |   |
| Pitch, first pass, rad | 0.0483 |   |   |   |   |   |   |   |   |   | 0.0387 |   |   |   |   |
| Pitch, Newton 1, rad | 0.0484 |   |   |   |   |   |   |   |   |   | 0.0388 |   |   |   |   |
| Pitch, Newton 2, rad | 0.0484 |   |   |   |   |   |   |   |   |   | 0.0388 |   |   |   |   |
| Fin lift, N (up +) | 7.6245 |   |   |   |   |   |   |   |   |   | 8.274 |   |   |   |   |
| Horizontal load at ring, N | 46.7758 |   |   |   |   |   |   |   |   |   | 63.3302 |   |   |   |   |
| Vertical load at ring, N | 1897.13 |   |   |   |   |   |   |   |   |   | 1896.67 |   |   |   |   |
| Line length hook to ring, m | 34.55 |   |   |   |   |   |   |   |   |   | 34.55 |   |   |   |   |
| Element length, m | 0.5758 |   |   |   |   |   |   |   |   |   | 0.5758 |   |   |   |   |
| Fairing length, m | 12 |   |   |   |   |   |   |   |   |   | 12 |   |   |   |   |
| Fairing start above ring, m | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Kinematic viscosity, m²/s | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Fairing Reynolds number | 105271 |   |   |   |   |   |   |   |   |   | 122435 |   |   |   |   |
| Fairing cd used | 0.1338 |   |   |   |   |   |   |   |   |   | 0.1301 |   |   |   |   |
| RESULT bird pitch, deg | 2.7726 |   |   |   |   |   |   |   |   |   | 2.2232 |   |   |   |   |
| RESULT tension at ring, N | 1897.71 |   |   |   |   |   |   |   |   |   | 1897.73 |   |   |   |   |
| RESULT tension at hook, N | 2061.01 |   |   |   |   |   |   |   |   |   | 2060.89 |   |   |   |   |
| RESULT line angle at hook, true, deg | 4.7179 |   |   |   |   |   |   |   |   |   | 6.3543 |   |   |   |   |
| RESULT ring aft of hook, m | 1.6601 |   |   |   |   |   |   |   |   |   | 2.2341 |   |   |   |   |
| RESULT ring below hook, m | 34.5045 |   |   |   |   |   |   |   |   |   | 34.4675 |   |   |   |   |
| Element, counted from the ring | faired fraction | sin, node | cos, node | sin, mid | cos, mid | angle mid, rad | H, N | V, N | aft, m | down, m | faired fraction | sin, node | cos, node | sin, mid | cos, mid |
| 0 |   |   |   |   |   |   | 46.7758 | 1897.13 | 0 | 0 |   |   |   |   |   |
| 1 | 1 | 0.0246 | 0.9997 | 0.0249 | 0.9997 | 0.0249 | 47.6745 | 1900.5 | 0.0143 | 0.5757 | 1 | 0.0334 | 0.9994 | 0.0337 | 0.9994 |
| 2 | 1 | 0.0251 | 0.9997 | 0.0253 | 0.9997 | 0.0253 | 48.5731 | 1903.86 | 0.0289 | 1.1513 | 1 | 0.0339 | 0.9994 | 0.0342 | 0.9994 |
| 3 | 1 | 0.0255 | 0.9997 | 0.0257 | 0.9997 | 0.0257 | 49.4717 | 1907.23 | 0.0437 | 1.7269 | 1 | 0.0345 | 0.9994 | 0.0348 | 0.9994 |
| 4 | 1 | 0.0259 | 0.9997 | 0.0261 | 0.9997 | 0.0261 | 50.3703 | 1910.59 | 0.0587 | 2.3026 | 1 | 0.0351 | 0.9994 | 0.0353 | 0.9994 |
| 5 | 1 | 0.0264 | 0.9997 | 0.0266 | 0.9996 | 0.0266 | 51.2688 | 1913.96 | 0.074 | 2.8782 | 1 | 0.0356 | 0.9994 | 0.0359 | 0.9994 |
| 6 | 1 | 0.0268 | 0.9996 | 0.027 | 0.9996 | 0.027 | 52.1673 | 1917.32 | 0.0896 | 3.4538 | 1 | 0.0362 | 0.9993 | 0.0364 | 0.9993 |
| 7 | 1 | 0.0272 | 0.9996 | 0.0274 | 0.9996 | 0.0274 | 53.0658 | 1920.68 | 0.1054 | 4.0295 | 1 | 0.0367 | 0.9993 | 0.037 | 0.9993 |
| 8 | 1 | 0.0276 | 0.9996 | 0.0278 | 0.9996 | 0.0278 | 53.9643 | 1924.05 | 0.1214 | 4.6051 | 1 | 0.0373 | 0.9993 | 0.0375 | 0.9993 |
| 9 | 1 | 0.028 | 0.9996 | 0.0282 | 0.9996 | 0.0282 | 54.8627 | 1927.41 | 0.1377 | 5.1807 | 1 | 0.0378 | 0.9993 | 0.0381 | 0.9993 |
| 10 | 1 | 0.0285 | 0.9996 | 0.0287 | 0.9996 | 0.0287 | 55.7611 | 1930.77 | 0.1542 | 5.7563 | 1 | 0.0384 | 0.9993 | 0.0386 | 0.9993 |
| 11 | 1 | 0.0289 | 0.9996 | 0.0291 | 0.9996 | 0.0291 | 56.6594 | 1934.14 | 0.1709 | 6.3319 | 1 | 0.0389 | 0.9992 | 0.0392 | 0.9992 |
| 12 | 1 | 0.0293 | 0.9996 | 0.0295 | 0.9996 | 0.0295 | 57.5578 | 1937.5 | 0.1879 | 6.9074 | 1 | 0.0394 | 0.9992 | 0.0397 | 0.9992 |
| 13 | 1 | 0.0297 | 0.9996 | 0.0299 | 0.9996 | 0.0299 | 58.4561 | 1940.86 | 0.2051 | 7.483 | 1 | 0.04 | 0.9992 | 0.0403 | 0.9992 |
| 14 | 1 | 0.0301 | 0.9995 | 0.0303 | 0.9995 | 0.0303 | 59.3543 | 1944.22 | 0.2225 | 8.0586 | 1 | 0.0405 | 0.9992 | 0.0408 | 0.9992 |
| 15 | 1 | 0.0305 | 0.9995 | 0.0307 | 0.9995 | 0.0307 | 60.2525 | 1947.58 | 0.2402 | 8.6341 | 1 | 0.0411 | 0.9992 | 0.0413 | 0.9991 |
| 16 | 1 | 0.0309 | 0.9995 | 0.0311 | 0.9995 | 0.0311 | 61.1507 | 1950.94 | 0.2582 | 9.2097 | 1 | 0.0416 | 0.9991 | 0.0419 | 0.9991 |
| 17 | 1 | 0.0313 | 0.9995 | 0.0315 | 0.9995 | 0.0315 | 62.0489 | 1954.3 | 0.2763 | 9.7852 | 1 | 0.0421 | 0.9991 | 0.0424 | 0.9991 |
| 18 | 1 | 0.0317 | 0.9995 | 0.0319 | 0.9995 | 0.0319 | 62.947 | 1957.66 | 0.2947 | 10.3608 | 1 | 0.0427 | 0.9991 | 0.0429 | 0.9991 |
| 19 | 1 | 0.0321 | 0.9995 | 0.0323 | 0.9995 | 0.0323 | 63.8451 | 1961.02 | 0.3133 | 10.9363 | 1 | 0.0432 | 0.9991 | 0.0434 | 0.9991 |
| 20 | 1 | 0.0325 | 0.9995 | 0.0327 | 0.9995 | 0.0327 | 64.7432 | 1964.38 | 0.3322 | 11.5118 | 1 | 0.0437 | 0.999 | 0.044 | 0.999 |
| 21 | 0.8394 | 0.0329 | 0.9995 | 0.0332 | 0.9994 | 0.0332 | 65.9252 | 1967.56 | 0.3513 | 12.0874 | 0.8394 | 0.0442 | 0.999 | 0.0446 | 0.999 |
| 22 | 0 | 0.0335 | 0.9994 | 0.0341 | 0.9994 | 0.0342 | 68.5912 | 1969.85 | 0.371 | 12.6629 | 0 | 0.045 | 0.999 | 0.0458 | 0.9989 |
| 23 | 0 | 0.0348 | 0.9994 | 0.0355 | 0.9994 | 0.0355 | 71.2567 | 1972.12 | 0.3914 | 13.2383 | 0 | 0.0467 | 0.9989 | 0.0476 | 0.9989 |
| 24 | 0 | 0.0361 | 0.9993 | 0.0368 | 0.9993 | 0.0368 | 73.922 | 1974.4 | 0.4126 | 13.8138 | 0 | 0.0485 | 0.9988 | 0.0494 | 0.9988 |

… (36 more rows and more columns in the original file)

**Sheet: Calc July**

| Calculation: July runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No inputs here. Marches the line from the bridle ring (element 1) up to the hook in 60 equal elements. One block of 10 columns per case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | R01 |   |   |   |   |   |   |   |   |   | R02 |   |   |   |   |
| KIAS | 39.8489 |   |   |   |   |   |   |   |   |   | 39.7977 |   |   |   |   |
| KCAS | 39.6519 |   |   |   |   |   |   |   |   |   | 39.6018 |   |   |   |   |
| Equivalent airspeed, m/s | 20.3987 |   |   |   |   |   |   |   |   |   | 20.3729 |   |   |   |   |
| Dynamic pressure q, Pa | 254.865 |   |   |   |   |   |   |   |   |   | 254.221 |   |   |   |   |
| Air temp, °C | 15.1289 |   |   |   |   |   |   |   |   |   | 15.2148 |   |   |   |   |
| Pressure altitude, m | 295.961 |   |   |   |   |   |   |   |   |   | 300.54 |   |   |   |   |
| Density, kg/m³ | 1.1821 |   |   |   |   |   |   |   |   |   | 1.1811 |   |   |   |   |
| True airspeed, m/s | 20.7655 |   |   |   |   |   |   |   |   |   | 20.748 |   |   |   |   |
| Bird mass, kg | 160 |   |   |   |   |   |   |   |   |   | 160 |   |   |   |   |
| Bird CG station, m | 4.35 |   |   |   |   |   |   |   |   |   | 4.35 |   |   |   |   |
| Bird weight, N | 1569.06 |   |   |   |   |   |   |   |   |   | 1569.06 |   |   |   |   |
| Bird drag, N | 81.8117 |   |   |   |   |   |   |   |   |   | 81.605 |   |   |   |   |
| Pitch, first pass, rad | 0.0329 |   |   |   |   |   |   |   |   |   | 0.033 |   |   |   |   |
| Pitch, Newton 1, rad | 0.033 |   |   |   |   |   |   |   |   |   | 0.0331 |   |   |   |   |
| Pitch, Newton 2, rad | 0.033 |   |   |   |   |   |   |   |   |   | 0.0331 |   |   |   |   |
| Fin lift, N (up +) | 9.0755 |   |   |   |   |   |   |   |   |   | 9.0848 |   |   |   |   |
| Horizontal load at ring, N | 81.7673 |   |   |   |   |   |   |   |   |   | 81.5603 |   |   |   |   |
| Vertical load at ring, N | 1562.69 |   |   |   |   |   |   |   |   |   | 1562.68 |   |   |   |   |
| Line length hook to ring, m | 30 |   |   |   |   |   |   |   |   |   | 30 |   |   |   |   |
| Element length, m | 0.5 |   |   |   |   |   |   |   |   |   | 0.5 |   |   |   |   |
| Fairing length, m | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Fairing start above ring, m | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Kinematic viscosity, m²/s | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Fairing Reynolds number | 109557 |   |   |   |   |   |   |   |   |   | 109348 |   |   |   |   |
| Fairing cd used | 0.1329 |   |   |   |   |   |   |   |   |   | 0.1329 |   |   |   |   |
| RESULT bird pitch, deg | 1.8891 |   |   |   |   |   |   |   |   |   | 1.8958 |   |   |   |   |
| RESULT tension at ring, N | 1564.82 |   |   |   |   |   |   |   |   |   | 1564.81 |   |   |   |   |
| RESULT tension at hook, N | 1687.44 |   |   |   |   |   |   |   |   |   | 1687.43 |   |   |   |   |
| RESULT line angle at hook, true, deg | 10.8902 |   |   |   |   |   |   |   |   |   | 10.8634 |   |   |   |   |
| RESULT ring aft of hook, m | 3.6874 |   |   |   |   |   |   |   |   |   | 3.6782 |   |   |   |   |
| RESULT ring below hook, m | 29.7486 |   |   |   |   |   |   |   |   |   | 29.7499 |   |   |   |   |
| Element, counted from the ring | faired fraction | sin, node | cos, node | sin, mid | cos, mid | angle mid, rad | H, N | V, N | aft, m | down, m | faired fraction | sin, node | cos, node | sin, mid | cos, mid |
| 0 |   |   |   |   |   |   | 81.7673 | 1562.69 | 0 | 0 |   |   |   |   |   |
| 1 | 0 | 0.0523 | 0.9986 | 0.0535 | 0.9986 | 0.0535 | 85.801 | 1564.53 | 0.0268 | 0.4993 | 0 | 0.0521 | 0.9986 | 0.0534 | 0.9986 |
| 2 | 0 | 0.0548 | 0.9985 | 0.056 | 0.9984 | 0.056 | 89.833 | 1566.36 | 0.0548 | 0.9985 | 0 | 0.0546 | 0.9985 | 0.0559 | 0.9984 |
| 3 | 0 | 0.0573 | 0.9984 | 0.0585 | 0.9983 | 0.0585 | 93.8633 | 1568.19 | 0.084 | 1.4976 | 0 | 0.0571 | 0.9984 | 0.0584 | 0.9983 |
| 4 | 0 | 0.0597 | 0.9982 | 0.061 | 0.9981 | 0.061 | 97.8919 | 1570 | 0.1145 | 1.9967 | 0 | 0.0596 | 0.9982 | 0.0608 | 0.9981 |
| 5 | 0 | 0.0622 | 0.9981 | 0.0635 | 0.998 | 0.0635 | 101.918 | 1571.8 | 0.1462 | 2.4957 | 0 | 0.0621 | 0.9981 | 0.0633 | 0.998 |
| 6 | 0 | 0.0647 | 0.9979 | 0.0659 | 0.9978 | 0.066 | 105.943 | 1573.6 | 0.1792 | 2.9946 | 0 | 0.0645 | 0.9979 | 0.0658 | 0.9978 |
| 7 | 0 | 0.0672 | 0.9977 | 0.0684 | 0.9977 | 0.0685 | 109.966 | 1575.38 | 0.2134 | 3.4934 | 0 | 0.067 | 0.9978 | 0.0682 | 0.9977 |
| 8 | 0 | 0.0696 | 0.9976 | 0.0709 | 0.9975 | 0.0709 | 113.987 | 1577.16 | 0.2488 | 3.9922 | 0 | 0.0695 | 0.9976 | 0.0707 | 0.9975 |
| 9 | 0 | 0.0721 | 0.9974 | 0.0733 | 0.9973 | 0.0734 | 118.005 | 1578.92 | 0.2855 | 4.4908 | 0 | 0.0719 | 0.9974 | 0.0731 | 0.9973 |
| 10 | 0 | 0.0745 | 0.9972 | 0.0757 | 0.9971 | 0.0758 | 122.021 | 1580.67 | 0.3234 | 4.9894 | 0 | 0.0743 | 0.9972 | 0.0756 | 0.9971 |
| 11 | 0 | 0.077 | 0.997 | 0.0782 | 0.9969 | 0.0783 | 126.035 | 1582.42 | 0.3625 | 5.4879 | 0 | 0.0768 | 0.997 | 0.078 | 0.997 |
| 12 | 0 | 0.0794 | 0.9968 | 0.0806 | 0.9967 | 0.0807 | 130.047 | 1584.16 | 0.4028 | 5.9862 | 0 | 0.0792 | 0.9969 | 0.0804 | 0.9968 |
| 13 | 0 | 0.0818 | 0.9966 | 0.083 | 0.9965 | 0.0831 | 134.056 | 1585.88 | 0.4443 | 6.4845 | 0 | 0.0816 | 0.9967 | 0.0828 | 0.9966 |
| 14 | 0 | 0.0842 | 0.9964 | 0.0854 | 0.9963 | 0.0855 | 138.063 | 1587.6 | 0.487 | 6.9827 | 0 | 0.084 | 0.9965 | 0.0852 | 0.9964 |
| 15 | 0 | 0.0866 | 0.9962 | 0.0878 | 0.9961 | 0.088 | 142.068 | 1589.3 | 0.5309 | 7.4808 | 0 | 0.0864 | 0.9963 | 0.0876 | 0.9962 |
| 16 | 0 | 0.089 | 0.996 | 0.0902 | 0.9959 | 0.0904 | 146.069 | 1591 | 0.576 | 7.9787 | 0 | 0.0888 | 0.996 | 0.09 | 0.9959 |
| 17 | 0 | 0.0914 | 0.9958 | 0.0926 | 0.9957 | 0.0928 | 150.069 | 1592.69 | 0.6223 | 8.4766 | 0 | 0.0912 | 0.9958 | 0.0924 | 0.9957 |
| 18 | 0 | 0.0938 | 0.9956 | 0.095 | 0.9955 | 0.0951 | 154.065 | 1594.37 | 0.6698 | 8.9743 | 0 | 0.0936 | 0.9956 | 0.0948 | 0.9955 |
| 19 | 0 | 0.0962 | 0.9954 | 0.0974 | 0.9952 | 0.0975 | 158.059 | 1596.04 | 0.7185 | 9.4719 | 0 | 0.0959 | 0.9954 | 0.0971 | 0.9953 |
| 20 | 0 | 0.0985 | 0.9951 | 0.0997 | 0.995 | 0.0999 | 162.05 | 1597.7 | 0.7684 | 9.9694 | 0 | 0.0983 | 0.9952 | 0.0995 | 0.995 |
| 21 | 0 | 0.1009 | 0.9949 | 0.1021 | 0.9948 | 0.1023 | 166.038 | 1599.35 | 0.8194 | 10.4668 | 0 | 0.1007 | 0.9949 | 0.1018 | 0.9948 |
| 22 | 0 | 0.1033 | 0.9947 | 0.1044 | 0.9945 | 0.1046 | 170.023 | 1600.99 | 0.8716 | 10.9641 | 0 | 0.103 | 0.9947 | 0.1042 | 0.9946 |
| 23 | 0 | 0.1056 | 0.9944 | 0.1068 | 0.9943 | 0.107 | 174.005 | 1602.62 | 0.925 | 11.4612 | 0 | 0.1053 | 0.9944 | 0.1065 | 0.9943 |
| 24 | 0 | 0.1079 | 0.9942 | 0.1091 | 0.994 | 0.1093 | 177.984 | 1604.25 | 0.9796 | 11.9583 | 0 | 0.1077 | 0.9942 | 0.1088 | 0.9941 |

… (36 more rows and more columns in the original file)

**Sheet: July data**

| utc | ias\_kt | oat\_c | palt\_ft | gs\_kt | trk\_deg | hdg\_deg | roll\_deg | pitch\_deg | loadcell\_kN | line\_ang\_deg | rel\_N\_m | rel\_E\_m | rel\_U\_m | fix\_q | bird\_pitch\_deg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-07-09T17:42:11Z | 35 | 15.1 | 955 | 29.7 | 32.6 | 35 | -0.3 | -0.6 | 1.738 | 6 | -2.28 | -1.19 | -33.95 | 4 | 2.7 |
| 2025-07-09T17:42:12Z | 35.1 | 15 | 950 | 29.7 | 32.6 | 35 | -1.3 | -0.7 | 1.733 | 8.2 | -2.43 | -1.66 | -33.92 | 4 | 2.9 |
| 2025-07-09T17:42:13Z | 35.2 | 15.1 | 955 | 29.8 | 32.6 | 35 | 0.2 | 0 | 1.763 | 9.7 | -2.89 | -1.74 | -33.98 | 4 | 2.4 |
| 2025-07-09T17:42:14Z | 35.3 | 15.2 | 955 | 29.9 | 32.6 | 35 | -0.4 | -0.3 | 1.741 | 10.5 | -3.29 | -1.94 | -33.82 | 4 | 2.7 |
| 2025-07-09T17:42:15Z | 35.4 | 15.1 | 950 | 30 | 32.6 | 35 | -0.6 | -0.4 | 1.755 | 10.2 | -3.38 | -1.96 | -33.84 | 4 | 2.9 |
| 2025-07-09T17:42:16Z | 35.5 | 15.3 | 950 | 30.1 | 32.6 | 35 | -0.2 | -0.3 | 1.737 | 9.8 | -3.34 | -1.63 | -33.83 | 4 | 2.8 |
| 2025-07-09T17:42:17Z | 35.6 | 15.2 | 955 | 30.2 | 32.6 | 35 | -0.3 | -0.5 | 1.736 | 9.2 | -3.11 | -1.38 | -33.94 | 4 | 2.9 |
| 2025-07-09T17:42:18Z | 35.6 | 15.1 | 945 | 30.3 | 32.6 | 35 | -0.2 | -0.6 | 1.761 | 7.7 | -2.78 | -1.12 | -33.97 | 4 | 2.8 |
| 2025-07-09T17:42:19Z | 35.7 | 15.2 | 955 | 30.4 | 32.6 | 35 | -0.5 | -0.6 | 1.77 | 6.8 | -2.29 | -0.94 | -34.04 | 4 | 2.9 |
| 2025-07-09T17:42:20Z | 35.8 | 15.2 | 945 | 30.5 | 32.6 | 35 | -0.3 | -0.2 | 1.738 | 7.6 | -2.04 | -1.05 | -33.98 | 4 | 2.7 |
| 2025-07-09T17:42:21Z | 35.9 | 15.1 | 950 | 30.6 | 32.7 | 35 | -0.1 | -0.6 | 1.695 | 6.2 | -2.11 | -0.97 | -34.09 | 4 | 2.3 |
| 2025-07-09T17:42:22Z | 36 | 15 | 955 | 30.7 | 32.7 | 35 | -0.2 | -0.4 | 1.75 | 6.9 | -2.3 | -1.17 | -33.98 | 4 | 2.3 |
| 2025-07-09T17:42:23Z | 36.1 | 15.1 | 955 | 30.8 | 32.7 | 35 | -0.1 | -0.5 | 1.799 | 7.8 | -2.7 | -1.36 | -33.97 | 4 | 2.2 |
| 2025-07-09T17:42:24Z | 36.2 | 15.1 | 955 | 30.9 | 32.7 | 35 | -0.5 | -0.2 | 1.761 | 9.4 | -3.15 | -1.49 | -33.8 | 4 | 2.1 |
| 2025-07-09T17:42:25Z | 36.3 | 15.2 | 950 | 31 | 32.7 | 35 | 0.6 | -0.3 | 1.708 | 10.8 | -3.41 | -1.96 | -33.87 | 4 | 2.1 |
| 2025-07-09T17:42:26Z | 36.4 | 15 | 955 | 31 | 32.7 | 35 | -0.2 | 0 | 1.74 | 11.1 | -3.47 | -2.05 | -33.77 | 4 | 2.1 |
| 2025-07-09T17:42:27Z | 36.5 | 15.1 | 950 | 31.1 | 32.7 | 35 | 0.4 | -0.5 | 1.729 | 10.1 | -3.3 | -2.2 | -33.83 | 4 | 2 |
| 2025-07-09T17:42:28Z | 36.6 | 15.1 | 955 | 31.2 | 32.7 | 35 | -0.1 | 0 | 1.741 | 10.2 | -2.95 | -2.07 | -33.89 | 4 | 1.9 |
| 2025-07-09T17:42:29Z | 36.7 | 15.2 | 950 | 31.3 | 32.7 | 35 | 0.4 | -0.9 | 1.772 | 9.1 | -2.69 | -1.75 | -33.92 | 4 | 2.3 |
| 2025-07-09T17:42:30Z | 36.8 | 15.1 | 945 | 31.4 | 32.7 | 35 | 0 | -0.7 | 1.744 | 7.5 | -2.35 | -1.48 | -33.96 | 4 | 2.2 |
| 2025-07-09T17:42:31Z | 36.9 | 15 | 955 | 31.5 | 32.7 | 35 | -0.6 | -0.2 | 1.725 | 7.3 | -2.06 | -1.31 | -34.03 | 4 | 2.7 |
| 2025-07-09T17:42:32Z | 36.9 | 15 | 960 | 31.6 | 32.7 | 35 | 0.3 | -0.6 | 1.693 | 6.9 | -1.81 | -1.6 | -34.03 | 4 | 2.5 |
| 2025-07-09T17:42:33Z | 37 | 15.2 | 960 | 31.7 | 32.7 | 35 | 0.5 | -0.3 | 1.762 | 7.7 | -1.98 | -1.64 | -33.96 | 4 | 2.7 |
| 2025-07-09T17:42:34Z | 37.1 | 15.2 | 960 | 31.8 | 32.7 | 35 | 0.2 | -0.5 | 1.755 | 8.3 | -2.3 | -1.93 | -33.94 | 4 | 2.5 |
| 2025-07-09T17:42:35Z | 37.2 | 15 | 950 | 31.9 | 32.7 | 35 | 0.5 | -0.7 | 1.784 | 9.4 | -2.56 | -2.43 | -33.83 | 4 | 2.9 |
| 2025-07-09T17:42:36Z | 37.3 | 15.1 | 955 | 32 | 32.8 | 35 | -0.3 | -0.5 | 1.798 | 10.1 | -2.86 | -2.8 | -33.85 | 4 | 2.5 |
| 2025-07-09T17:42:37Z | 37.4 | 15 | 955 | 32.1 | 32.8 | 35 | -0.6 | -0.7 | 1.782 | 11.4 | -3.19 | -2.86 | -33.77 | 4 | 2.8 |
| 2025-07-09T17:42:38Z | 37.5 | 15 | 955 | 32.1 | 32.8 | 35 | 0.3 | -0.8 | 1.732 | 10.6 | -2.97 | -3.08 | -33.75 | 4 | 2.2 |
| 2025-07-09T17:42:39Z | 37.6 | 15.1 | 960 | 32.2 | 32.8 | 35 | 0.3 | -1.1 | 1.695 | 10.1 | -2.84 | -2.78 | -33.89 | 4 | 2.3 |
| 2025-07-09T17:42:40Z | 37.7 | 15.1 | 950 | 32.3 | 32.8 | 35 | -0.1 | -0.1 | 1.736 | 10.2 | -2.57 | -2.4 | -33.9 | 4 | 2.3 |
| 2025-07-09T17:42:41Z | 37.8 | 15.1 | 960 | 32.4 | 32.8 | 35 | -1.1 | -0.7 | 1.752 | 8.2 | -2.19 | -2.34 | -33.94 | 4 | 2.1 |
| 2025-07-09T17:42:42Z | 37.9 | 15.2 | 960 | 32.5 | 32.8 | 35 | 0.2 | -0.8 | 1.74 | 7.4 | -1.95 | -2.02 | -33.96 | 4 | 2.1 |
| 2025-07-09T17:42:43Z | 38 | 15.2 | 950 | 32.6 | 32.8 | 35 | -0.7 | -0.8 | 1.737 | 7.3 | -1.85 | -1.86 | -33.96 | 4 | 1.8 |
| 2025-07-09T17:42:44Z | 38.1 | 15.2 | 960 | 32.7 | 32.8 | 35 | -1 | -0.2 | 1.698 | 7.9 | -1.89 | -2.02 | -34 | 4 | 1.6 |
| 2025-07-09T17:42:45Z | 38.1 | 15.1 | 955 | 32.8 | 32.8 | 35 | 0.4 | -1.5 | 1.746 | 7.3 | -2.37 | -1.97 | -33.97 | 4 | 1.9 |
| 2025-07-09T17:42:46Z | 38.2 | 15.2 | 955 | 32.9 | 32.8 | 35 | 0.1 | -0.5 | 1.763 | 9.2 | -2.8 | -2.12 | -33.83 | 4 | 1.8 |
| 2025-07-09T17:42:47Z | 38.3 | 15.1 | 955 | 33 | 32.8 | 35 | -0.3 | -0.5 | 1.752 | 11 | -3.09 | -2.54 | -33.83 | 4 | 1.7 |
| 2025-07-09T17:42:48Z | 38.4 | 15.2 | 955 | 33.1 | 32.8 | 35 | -0.7 | -1 | 1.731 | 11.3 | -3.63 | -2.53 | -33.76 | 4 | 1.9 |
| 2025-07-09T17:42:49Z | 38.5 | 15.1 | 965 | 33.2 | 32.8 | 35 | 0 | -0.6 | 1.719 | 11.8 | -3.56 | -2.69 | -33.74 | 4 | 1.8 |
| 2025-07-09T17:42:50Z | 38.6 | 15 | 960 | 33.3 | 32.8 | 35 | 0.1 | -0.6 | 1.707 | 11.4 | -3.52 | -2.27 | -33.85 | 4 | 1.7 |
| 2025-07-09T17:42:51Z | 38.7 | 15.2 | 960 | 33.4 | 32.8 | 35 | -0.1 | -0.5 | 1.739 | 10.6 | -3.35 | -1.93 | -33.89 | 4 | 2.1 |
| 2025-07-09T17:42:52Z | 38.8 | 15.1 | 955 | 33.4 | 32.9 | 35 | -0.3 | -1.1 | 1.756 | 8.4 | -3.01 | -1.72 | -33.9 | 4 | 2.2 |
| 2025-07-09T17:42:53Z | 38.9 | 15 | 955 | 33.5 | 32.9 | 35 | -0.2 | -0.7 | 1.793 | 8.1 | -2.45 | -1.68 | -33.95 | 4 | 2.1 |
| 2025-07-09T17:42:54Z | 39 | 15.2 | 960 | 33.6 | 32.9 | 35 | -0.6 | -0.9 | 1.724 | 7.3 | -2.55 | -1.23 | -33.99 | 4 | 2.6 |
| 2025-07-09T17:42:55Z | 39.1 | 15.2 | 950 | 33.7 | 32.9 | 35 | -0.1 | -0.9 | 1.731 | 7.6 | -2.8 | -0.97 | -34.04 | 4 | 2.5 |
| 2025-07-09T17:42:56Z | 39.2 | 14.9 | 965 | 33.8 | 32.9 | 35 | 0.6 | -0.2 | 1.763 | 9.2 | -2.74 | -1.47 | -33.94 | 4 | 2.3 |
| 2025-07-09T17:42:57Z | 39.3 | 15.3 | 960 | 33.9 | 32.9 | 35 | -0.3 | -0.6 | 1.785 | 9.7 | -3.14 | -1.74 | -33.82 | 4 | 2.2 |
| 2025-07-09T17:42:58Z | 39.4 | 15.1 | 960 | 34 | 32.9 | 35 | 0.4 | -1.1 | 1.743 | 10.7 | -3.69 | -1.92 | -33.76 | 4 | 2.1 |
| 2025-07-09T17:42:59Z | 39.4 | 15.2 | 955 | 34.1 | 32.9 | 35 | -1.2 | -0.7 | 1.772 | 11.6 | -3.89 | -2.24 | -33.8 | 4 | 2.2 |
| 2025-07-09T17:43:00Z | 39.5 | 15.2 | 960 | 34.2 | 32.9 | 35 | -0.5 | -0.5 | 1.767 | 12.3 | -4.22 | -2.08 | -33.67 | 4 | 1.9 |
| 2025-07-09T17:43:01Z | 39.6 | 15 | 955 | 34.3 | 32.9 | 35 | -0.9 | -1.1 | 1.751 | 11.9 | -3.88 | -2.28 | -33.72 | 4 | 1.8 |
| 2025-07-09T17:43:02Z | 39.7 | 15.1 | 960 | 34.4 | 32.9 | 35 | 0.6 | -0.4 | 1.726 | 11.6 | -3.58 | -2.06 | -33.76 | 4 | 1.5 |
| 2025-07-09T17:43:03Z | 39.8 | 15.2 | 965 | 34.5 | 32.9 | 35 | -0.4 | -1 | 1.772 | 10 | -3.24 | -1.9 | -33.85 | 4 | 1.5 |
| 2025-07-09T17:43:04Z | 39.9 | 15.1 | 970 | 34.6 | 32.9 | 35 | -0.9 | -1 | 1.788 | 9.4 | -2.9 | -1.58 | -33.88 | 4 | 1.4 |
| 2025-07-09T17:43:05Z | 40 | 15.1 | 960 | 34.6 | 32.9 | 35 | 0 | -1 | 1.734 | 8 | -2.53 | -1.68 | -34.03 | 4 | 1.5 |
| 2025-07-09T17:43:06Z | 40 | 15.2 | 965 | 34.7 | 32.9 | 35 | 0 | -0.5 | 1.751 | 8.4 | -2.53 | -1.64 | -33.97 | 4 | 1.4 |
| 2025-07-09T17:43:07Z | 40 | 15 | 970 | 34.6 | 32.9 | 35 | -0.4 | -0.9 | 1.766 | 8.3 | -2.7 | -1.69 | -34 | 4 | 1.6 |
| 2025-07-09T17:43:08Z | 40 | 15 | 965 | 34.6 | 32.9 | 35 | -0.8 | -0.7 | 1.733 | 9.7 | -2.85 | -2.05 | -33.88 | 4 | 1.9 |
| 2025-07-09T17:43:09Z | 40 | 15.1 | 960 | 34.6 | 32.9 | 35 | 0.4 | -0.9 | 1.776 | 10.9 | -3.38 | -2.25 | -33.77 | 4 | 1.6 |

… (2,651 more rows and more columns in the original file)

## ENG-0212\_KTW2\_tow\_rig\_memo.docx

[Open the file](output/ENG-0212_KTW2_tow_rig_memo.docx) · Word document, 147 KB

**MEMO** Turnagain Airborne Geophysics, LLC

**To:** Victoria Garza, Engineering Manager **Date:** 6 March 2026 **Work order:** ENG-0212  
**Prepared by:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
**Subject:** KTW-2 tow rig for Melozitna Block 2

#### 1. Summary

**Build a 34.55 m TC-22 line with fairing on the bottom 12 m, 26 kg of lead ballast, and a 6.0 kN weak link at the hook end.** By analysis it meets the limits on separation, line angle, bird attitude, strength and load at every airspeed up to 80 KIAS, with the DS-07 margins in hand. Everything is on the shelf. If Terrence starts cutting on Monday, the line is ready at the end of Wednesday 11 March.

**The 40 m line will not do.** It gives the separation, but the line angle reaches 39.6° at 80 KIAS against a limit of 30°, and the bird flies too nose-down.

**We need relief from Melozitna, by 16 March.** In cold air the 80 KIAS limit stops us making 30 m/s over the ground into the full 10 m/s wind. The request is in section 5.

**The main unknown is the fairing.** We have never flown it, and its drag here is the maker's wind tunnel figure. The rig needs a stepped first flight before it goes on survey.

#### 2. The rig to build

| **Item**         | **Build**                                                                                                                                                                                                                                                                               |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Line             | New TC-22, cut from the 60 m reel (TC-22-R), **34.4 m** eye to eye, TC-22-T termination each end, proof loaded. With the 0.15 m weak link the overall length is **34.55 m, cargo hook beam to bridle ring**. Accept 34.45 to 34.65 m overall. If shackles add length, shorten the line. |
| Order, hook down | Cargo hook with swing frame and load cell; **weak link WL-6.0 with breakaway BC-2 alongside**; line; bridle ring BR-2. No weak link at the bird. The signal cable plugs straight through at the bird end.                                                                               |
| Fairing          | **All 40 FS-80 segments, 12.0 m, on the bottom of the line.** Start against the bottom termination and butt them together going up. Top 22.4 m stays bare. Position matters: at the hook end the same fairing gives 33.9 m separation and fails.                                        |
| Ballast          | **Nose bay (1.10): 10 kg. Tail bay (7.60): 16 kg.** Use lead cartridges **BP-1L** only (26 of the 40 on the shelf). No steel plates BP-1S in either bay.                                                                                                                                |
| Bird as built    | **194 kg, CG at station 4.325.** Enter in the weight and balance record (DS-07, 5.2). Bird, line and fairing together: 211 kg on the hook.                                                                                                                                              |
| Handling         | Do not coil the faired part to less than 1.2 m diameter. Check clips every 25 flight hours.                                                                                                                                                                                             |

**Why these choices.** Line drag, not bird drag, sets the hook angle, so the shortest line that gives the separation is best. Without fairing no ballast we can carry is enough: the best case is still over 33° at 80 KIAS. Ballast pulls the angle in. The nose and tail split levels the bird, because the February receiver and battery moved the CG forward to 4.205. WL-5.0 could part at 4.6 kN, below the 5.28 kN we need. WL-7.0 could hold to 7.56 kN, above the 6.8 kN limit load of the line terminations.

**Why the weak link moves.** If it parts at the bird, 34 m of bare line stays on the hook. In July the empty line streamed back and began to whip at 60 kt. The tail rotor is 5 to 7 m aft of the hook, and its lowest point is only 0.35 m above hook height. At the hook end, the line falls away with the bird.

#### 3. The rig against every limit

| **Limit (worst case, 80 KIAS unless stated)**          | **Required**            | **Proposed rig**                          | **Result**                         | **40 m line as it is** |
|--------------------------------------------------------|-------------------------|-------------------------------------------|------------------------------------|------------------------|
| Vertical separation, Exhibit B 3.2 + DS-07 4.3         | 34.0 m + 0.3 m          | 34.8 m                                    | Meets, 0.5 m beyond margin         | 37.3 m                 |
| Line angle from true vertical, RLC-02 S4.2 + DS-07 4.3 | 30° less 1.0°           | 28.3°                                     | Meets, 0.7° beyond margin          | 39.6° FAILS            |
| Bird pitch, Exhibit B 3.4, 39 to 80 KIAS               | within ±2.5°            | +1.8° to -1.9°                            | Meets                              | -1.8° to -4.0° FAILS   |
| Weak link, lowest parting load, DS-07 3.2              | ≥ 2.5 × tension         | 5.52 kN against 5.28 kN (tension 2.11 kN) | Meets                              | 4.60 against 4.32 kN   |
| Weak link, highest parting load, DS-07 3.3             | \< 6.8 kN (termination) | 6.48 kN                                   | Meets                              | 5.40 kN                |
| Bird mass; ballast per bay                             | 200 kg; 20 kg           | 194 kg; 10 and 16 kg                      | Meets                              | 168 kg; none           |
| External load, belly hook                              | 1,160 kg                | 211 kg                                    | Meets                              | 185 kg                 |
| Fairing airspeed; temperature                          | 120 KCAS; -45 °C        | 78 KCAS; -30 °C                           | Meets                              | n/a                    |
| Gross weight with external load                        | 2,500 kg                | Ship, fuel and crew up to 2,289 kg        | Raymond to check on the load sheet | \-                     |
| Heading error, Exhibit B 4                             | 1.0 nT                  | Not analysed. Lead, no steel              | Check on site                      | \-                     |

(picture)

#### 4. How far to trust the model

Two numbers were fitted to the July data: bird drag area (0.321 m²) and bare line drag coefficient (1.445). One pair fits both bird weights at all speeds. The check uses 15 of the 17 runs. Run 3 (speed wandered, repeated as 3R) and run 11 (broke off into a turn) are out, as is the run 6 load cell.

|                             | **Line angle** | **Tension** | **Vertical position** | **Bird pitch** |
|-----------------------------|----------------|-------------|-----------------------|----------------|
| DS-07 4.2 tolerance         | 1.0°           | 3 %         | 0.3 m                 | 0.5°           |
| Largest difference, any run | 0.1°           | 0.7 %       | 0.02 m                | 0.04°          |

**What the July data cannot check:** the fairing, and anything above 70 KIAS. If the fairing has 30 % more drag than the maker says, we are at 29° at 80 KIAS. At 75 % more we are at 30°. Separation holds until it is double. So a poor fairing costs us airspeed, not separation. The model covers steady, straight flight only, not swing, turns, flutter or ice.

#### 5. Speed and wind limits

The rig needs no airspeed limit below the 80 KIAS already in the supplement. What changes with temperature is the ground speed that 80 KIAS gives. **Cockpit card:**

| **Outside air temperature, °C**                                        | **-30**  | **-25**  | **-20**  | **-15**  | **-10**  | **-5**   | **0**    |
|------------------------------------------------------------------------|----------|----------|----------|----------|----------|----------|----------|
| **Into wind:** 30 m/s can be held in a headwind up to, kt (m/s)        | 13 (7.1) | 14 (7.5) | 15 (7.8) | 16 (8.2) | 16 (8.6) | 17 (8.9) | 18 (9.3) |
| **Into wind: stop the line** if 80 KIAS gives a ground speed below, kt | 53       | 54       | 55       | 55       | 56       | 57       | 58       |

- **Airspeed: never above 80 KIAS**, for any reason. On line, not below 35 KIAS (the bird goes nose-up).

- **Ground speed: 59 to 68 kt** (30 to 35 m/s), both ways. Into wind, if 80 KIAS comes first, fly the ground speed it gives, down to the stop figure. Below that figure the wind is over 10 m/s. Until Melozitna has agreed, the stop figure is 59 kt at every temperature.

- **Work at 78 KIAS.** In July the speed wandered by about 1.5 kt on line. That costs 2 kt of ground speed, so use the last 2 kt only in smooth air. If it is rough, stop the line early.

- **Downwind:** no relief needed. Expect 40 to 75 KIAS.

- **Line angle display: never above 25°.** The display reads from the ship, not from true vertical. At 80 KIAS the ship is about 4° nose-down, so 25° on the display is 29° true and 26° is the limit.

**Request to Melozitna (Exhibit B 3.6).** To Silvia Hernandez by 16 March. Susan can lift this text:

[TABLE]

#### 6. Answer to Raymond: why not the 40 m line

Raymond is right that the 40 m line clears 34 m. It gives 37.3 m at 80 KIAS (not 40, because the line trails). It fails on other limits.

- **Line angle.** July was not comfortably inside 30°. The display showed 26° at 70 KIAS, but the ship was 3° nose-down, so the true angle was **29.3°**. The 40 m line reaches 29° at 64 KIAS and 30° at 66 KIAS. At -30 °C into 10 m/s of wind, 64 KIAS is only 20 m/s over the ground.

- **The extra 8 kg.** It went in at station 1.30, so it pulls the nose down. With no ballast the bird is past 2.5° nose-down from 50 KIAS and reaches 4.0° at 80.

- **Ballast alone.** With the bird at its 200 kg limit, the bare 40 m line is still at 35.8°. With all the fairing as well, it is 30.8°.

- **Fairing.** Without it, the proposed rig is at 33.7° and 33.6 m at 80 KIAS, and fails both. It covers only the bottom 12 m and clips off by hand for coiling.

- **The stack of plates.** They are mild steel. The tail bay is 1.7 m from the magnetometer. A rough estimate is 0.7 nT for each plate, against a 1.0 nT limit on heading error. Use the lead.

- **The weak link.** With the ballast we need, WL-5.0 is too weak under DS-07, at either end of the line. It also has to move to the hook end, to keep a loose line away from the tail rotor.

- **78 knots.** 30 m/s into 10 m/s is 78 kt true airspeed. The airspeed indicator would read about 86 KIAS at -30 °C and 81 KIAS at 0 °C over the low ground. Both are above 80.

#### 7. To settle before survey

**Before the trucks leave (23 March)**

- **Flight manual (Victoria, Raymond).** RLC-02 Supplement 4 does not mention line fairing or a weak link at the hook. Settle whether it needs a revision before the rig flies.

- **Parts above the weak link (Terrence).** The files give no ratings for the load cell, swing frame and their fittings. DS-07 3.3 needs each limit load above 6.48 kN. Also fix the load cell connector that dropped out on run 6.

- **Weigh and hang (Terrence).** Weigh the ballasted bird and find its CG. Hung from its ring in still air it should sit **4.8° nose-up** (±0.5°). Every 10 mm of CG error moves that by 0.4°.

- **Fairing fit (Terrence).** Trial fit all 40 segments and check that each swivels freely and cannot creep up the line. Leave one or two outside overnight and work the clips cold.

- **Spares.** Take the second WL-6.0, the second BC-2 and the other 14 lead cartridges. There is no spare fairing and more is 56 days away. The angle margin needs at least 36 of the 40 segments.

**First flight, at the block, before the first line on 25 March.** DS-07 6.1 steps. Read both displays on two opposite headings:

| **KIAS**                                      | **40** | **50** | **60** | **70** | **80** |
|-----------------------------------------------|--------|--------|--------|--------|--------|
| Line angle display should read (±1.0°)        | 7.4°   | 10.8°  | 14.9°  | 19.5°  | 24.3°  |
| Load cell display should read, raw (±0.06 kN) | 2.12   | 2.12   | 2.13   | 2.15   | 2.17   |
| Bird pitch should read (±0.5°)                | +1.7°  | +0.6°  | -0.4°  | -1.2°  | -1.9°  |

- **If a reading is outside its band, do not go faster.** If the angle is high, add 2 kg to each bay (198 kg, 0.4° better, all limits still met). If it is still high, cap the airspeed where the display reads 25°, and go back to Melozitna with a new ground speed. With no fairing at all the cap would be 72 KIAS.

- **Also check:** that the fairing does not flutter and the line does not swing sideways; the airspeed correction, by GPS both ways (it was measured with the KTW-1 on tow); and magnetometer heading error on all four headings.

- **Then** Raymond and Victoria sign the card (DS-07 6.2). Allow time for this on 24 March.

**Assumptions.** Separation is measured at the ring station. The ship's pitch at 80 KIAS is the July trend carried on from 70 (if the ship were level, separation would be 0.1 m less). Ship height is 125 m above sea level at lowest. The model is ENG-0212_KTW2_tow_model.xlsx; inputs are in yellow, and another line or bird can be tried in the column "Your rig".
