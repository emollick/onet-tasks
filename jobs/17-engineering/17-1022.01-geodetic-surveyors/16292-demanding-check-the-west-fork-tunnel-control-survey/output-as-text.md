# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## West\_Fork\_Control\_Check\_Computations.xlsx

[Open the file](output/West_Fork_Control_Check_Computations.xlsx) · Excel workbook, 141 KB

**Sheet: Load table**

| West Fork Storage Tunnel, Contract 2026-118: control points checked for loading |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| District Survey Section check of Ridgeline Job 26-0417, Rev 0 (November 13, 2026). Check dated November 19, 2026. |   |   |   |   |   |   |   |   |   |   |   |
| NAD 83(2011) epoch 2010.00, Ohio State Plane South Zone (3402), NAVD 88. Grid coordinates. US survey feet (3937/1200). |   |   |   |   |   |   |   |   |   |   |   |
|   | Load these (US survey feet) |   |   |   | Difference: this check minus Ridgeline Rev 0 (ft) |   |   |   |   |   |   |
| Point | Northing | Easting | Elevation | Ellipsoid height h | Northing | Easting | Elevation, vs Set A | Elevation, vs Set B | Ellipsoid height h | Can you use it? | Basis |
| CP-1 | 408469 | 1,389,035.92 | 495.261 | 386.477 | 0 | 0 | 0.005 | 0 | -0.009 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-2 | 410921 | 1,388,545.64 | 500.534 | 391.772 | 0 | 0 | 0.017 | 0 | -0.026 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-3 | 413644 | 1,389,006.46 | 502.632 | 393.869 | 0 | 0 | 0.016 | -0.014 | 0.009 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-4 | 416521 | 1,388,347.05 | 506.494 | 397.764 | -0.211 | 0.062 | 0.028 | -0.015 | 0.074 | YES. Position and elevation | GNSS position, two sessions, not the traverse. Level line L-1, recomputed. |
| CP-5 | 419274 | 1,387,564.53 | 513.412 | 404.687 | 0 | 0 | 0.042 | -0.014 | 0.006 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-6 | 421768 | 1,388,019.76 | 519.055 | 410.332 | 0 | 0 | 0.054 | -0.014 | -0.027 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-7 | 423568 | 1,385,982.86 | 672.951 | 564.288 | 0 | 0 | 0.025 | -0.057 | -0.01 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-8 | 424732 | 1,384,382.05 | 799.326 | 690.674 | 0 | 0 | 0.003 | -0.09 | -0.03 | YES. Position and elevation | GNSS position (same as Ridgeline). Level line L-1, recomputed. |
| CP-9 | HOLD | HOLD | HOLD | HOLD | - | - | - | - | - | NO. Hold position and elevation | Do not load. GNSS and levels disagree by 0.19 ft, and neither has an independent check. See sheet CP-9. |
| SH-1 | 418815 | 1,388,594.72 | none | none | -0.035 | 0.076 | - | - | - | YES. Position only | Traverse TR-1 with the grid scale applied once. No elevation exists for this point. |
| SH-2 | 417635 | 1,388,738.03 | none | none | -0.121 | 0.086 | - | - | - | YES. Position only | Traverse TR-1 with the grid scale applied once. No elevation exists for this point. |
| SH-3 | 417191 | 1,387,314.29 | none | none | -0.153 | -0.019 | - | - | - | YES. Position only | Traverse TR-1 with the grid scale applied once. No elevation exists for this point. |
| SH-4 | 418256 | 1,386,878.85 | none | none | -0.075 | -0.051 | - | - | - | YES. Position only | Traverse TR-1 with the grid scale applied once. No elevation exists for this point. |
| Before loading |   |   |   |   |   |   |   |   |   |   |   |
| 1. These values replace Ridgeline Rev 0 in full. Do not mix the two lists, and do not load Set A or Set B. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Delete CP-9 from any file already built, so it cannot be picked up by mistake. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Set the job units to US survey feet. An international foot setting shifts eastings by about 2.8 ft. |   |   |   |   |   |   |   |   |   |   |   |
| 4. The coordinates are grid. Apply the combined factor 0.99992616 to field distances once, in the instrument or in the software, not both. Check distances are at the foot of sheet Traverse TR-1. |   |   |   |   |   |   |   |   |   |   |   |
| 5. h is a GNSS height above the ellipsoid. It is not a NAVD 88 elevation. Do not build grade from it. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Findings**

| What we found, and where it is in the Ridgeline package |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cell references are to Ridgeline\_26-0417\_Reductions\_Rev0.xlsx unless a file is named. Effects in mm; 1 mm = 0.0033 ft. |   |   |   |   |   |   |
| No. | Finding | Where in the package | Ridgeline | This check | Effect | Asked of Ridgeline |
| 1 | One level reading typed wrong | 'Level reduction'!I36. Raw: Level\_raw\_L1\_L2.dat, run 103, setup 12, TP12, 10:41:16 and 10:41:30. | FS 1.46758 m | FS 1.47658 m (readings 1.47659 and 1.47657). Digits transposed. | Run 103 is 9.0 mm high and the CP-2 to CP-3 mean 4.5 mm high. It is the one section the letter sets apart: forward and back differed by 7.5 mm. Fixed, they differ by 1.4 mm. | Correct the cell. |
| 2 | Collimation correction has the wrong sign | 'Level summary'!G6:G14, L6:L14 and G22 add columns F and K. Peg tests: level book pp. 12 and 31. | Raw dH + C x (S BS - S FS) | Raw dH - C x (S BS - S FS). C is +0.0447 mm/m, so long sights read high. | 26.1 mm of the misclosure, nearly all of it between CP-6 and F 87 where sights are unbalanced. Forward and back still agree because the imbalance reverses with direction, so both runs carry the same error. | Reverse the sign on both lines. |
| 3 | Sets A and B are both wrong; F 87 is good | 'Level summary'!D26:D36 and G26:G36, O18. Letter, Levels. | Misclosure 30.3 mm. F 87 suspected. Choose A or B. | Misclosure 0.3 mm against 16.1 mm allowable at 6 sqrt(K). Hold both bench marks. | Set A is up to 16.5 mm (0.05 ft) low. Set B is up to 27.6 mm (0.09 ft) high. The line shows no sign that F 87 has moved since 2019. | Withdraw both sets. Issue one. |
| 4 | Antenna height at CP-4 entered as vertical; it is a slant | 'GNSS antenna'!G23:H23. Log session 309A, CP-4. Vectors B25, B28, B29 in the baseline export. | 1.6480 m | 1.5949 m | CP-4 is 53.1 mm low in session 309A. The adjustment spread it: CP-4 height 22.7 mm low, other heights moved by up to 9.1 mm. Horizontals do not change. | Correct the height and reprocess or correct the three vectors. |
| 5 | Scaling hid finding 4 | 'GNSS adjustment'!B8:B11 | First run 3.63, sigmas scaled by 1.91 to pass | 0.74 unscaled, passes (bounds 0.72 to 1.33) | The failed first run was the warning. The nine loops are each within one session, so they cannot show an antenna height error. Loops across sessions show 54 to 65 mm. | Rerun without the scalar. Add cross-session loops. |
| 6 | Grid scale applied twice to TR-1 | 'Traverse TR-1'!I7:I12 multiply by K3. TS\_raw\_TR-1.txt header: GEOM PPM -73.8. | HD x 0.99992616 | Listed HD is already at grid scale. Use as is. | Traverse is 73.8 ppm short. SH points are 25 to 47 mm (0.08 to 0.16 ft) out of place. The 67 mm at CP-4 becomes 2.6 mm. | Remove the second factor. Reissue SH-1 to SH-4. |
| 7 | Traverse position carried for CP-4 | 'Final coordinates'!G8:H8 point to 'Traverse TR-1'!O9, N9 | N 126955.8284  E 423169.0089 m | N 126955.7642  E 423169.0277 m (GNSS) | The list is 0.211 ft too far north and 0.062 ft too far west. The large residuals that led to this choice were vertical and came from finding 4. | Carry the GNSS position. |
| 8 | CP-9 has no independent check, and what there is disagrees | 'Level summary'!L22 (=-G22). 'GNSS v level'!F13. Session 309B. Level book daily notes 11/10: "out only". | Spur closes flat. 52 mm put down to the geoid. | No back run exists. GNSS and corrected levels differ by 57 mm (0.19 ft). | Cause not found. Position and elevation on hold. See sheet CP-9. | Ask A. Larson how the CP-9 antenna height was taken. Reobserve. |
| 9 | Vector count overstates the redundancy | 'GNSS adjustment'!B4:B7 | 36 vectors, 81 degrees of freedom | 18 independent vectors, 27 degrees of freedom | Published sigmas are somewhat optimistic. Coordinates do not change by more than 3.1 mm at CP-1 to CP-8. | State it in the report. |

**Sheet: Checks and basis**

| What we checked, what agreed, and what we assumed |   |   |
|---|---|---|
| Check | How | Result |
| District control records | Converted ECEF to latitude, longitude, h, N, E and k | HCE 12 and HCE 31 agree with the records to 0.1 mm. Feet and metre elevations of M 214 and F 87 agree. |
| HCE 12 against HCE 31 | Adjustment with HCE 12 alone held | HCE 31 comes out 1 mm E, 2 mm S and 8 mm up from record. Both held. |
| Antenna heights, 24 occupations | Recomputed from the logs; foot tape compared | 23 of 24 reproduce to 0.1 mm. Session 309A CP-4 does not (finding 4). Tape checks agree within 2 mm. |
| GNSS adjustment | Independent least squares of the 36 exported vectors with full covariance | With Ridgeline's inputs we reproduce every coordinate to 0.1 mm and the 3.63 first-run factor (3.64). So the method is sound and the input was wrong. |
| Repeat vectors across sessions | Four lines observed twice | Horizontal within 5.5 mm, vertical within 7.4 mm. |
| Level readings | All 1,160 readings reparsed, turning points and rods chained, means compared | 290 setups. One mismatch (finding 1). Even number of setups in every run, so rod zero error cancels. |
| Level sections | Forward against back after correction | All nine within 1.5 mm. Allowable 6 sqrt(K) is 3.5 to 6.0 mm. |
| Traverse angles and distances | Reduced from 112 pointings | Angles agree with Ridgeline to 0.05 seconds, HD means to 0.1 mm. Angular misclosure 0.6 seconds. |
| Levels against GNSS | h less GEOID18 against corrected elevations | CP-1 to CP-8 within 5 mm. CP-9 off by 57 mm. |
| Final list | Feet conversion and links followed back to source | Conversion right. CP-4 links to the traverse (finding 7). |
| Assumptions and limits |   |   |
| 1. The raw satellite files (RINEX) were not in the package. The GNSS check starts from the exported vectors. |   |   |
| 2. No contract accuracy tolerance was in the package. Levels are judged at 6 sqrt(K), tighter than the 12 sqrt(K) Ridgeline used. |   |   |
| 3. The GEOID18 values are Ridgeline's and District record values. They are used only to compare GNSS with levels. |   |   |
| 4. This is an office check. Nobody has been back to the marks. It assumes they have not been disturbed since November 10. |   |   |
| 5. Antenna heights use the start reading, as Ridgeline did. Start and end never differ by more than 1 mm. |   |   |
| 6. SH points were located from a single traverse, occupied once each. CP-4 at mid-loop is the outside check, at 2.6 mm. |   |   |
| 7. Blue figures are raw or transcribed inputs. Black figures are formulas. The least squares solution for the nine ECEF points was computed outside Excel and is proved on sheet GNSS vectors. |   |   |

**Sheet: Level setups**

| Level reduction by setup, from Level\_raw\_L1\_L2.dat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 290 setups. Blue = raw file reading. BS and FS are the means of the two readings. Last columns compare with Ridgeline sheet Level reduction, columns H and I. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highlighted row: Ridgeline's FS does not match the raw file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Setup | BS point | FS point | B1 (m) | F1 (m) | F2 (m) | B2 (m) | S B1 (m) | S F1 (m) | S F2 (m) | S B2 (m) | BS mean (m) | FS mean (m) | S BS (m) | S FS (m) |
| 101 | 1 | M 214 | TP1 | 1.6684 | 1.5039 | 1.504 | 1.6684 | 28.7 | 29.36 | 29.34 | 28.71 | 1.6684 | 1.5039 | 28.705 | 29.35 |
| 101 | 2 | TP1 | TP2 | 1.7019 | 1.5764 | 1.5763 | 1.702 | 29.19 | 28.11 | 28.1 | 29.18 | 1.7019 | 1.5764 | 29.185 | 28.105 |
| 101 | 3 | TP2 | TP3 | 1.6497 | 1.571 | 1.571 | 1.6497 | 30.55 | 29.22 | 29.19 | 30.54 | 1.6497 | 1.571 | 30.545 | 29.205 |
| 101 | 4 | TP3 | TP4 | 1.7032 | 1.3597 | 1.3596 | 1.7032 | 30.65 | 30.54 | 30.51 | 30.65 | 1.7032 | 1.3596 | 30.65 | 30.525 |
| 101 | 5 | TP4 | TP5 | 1.479 | 1.4239 | 1.4239 | 1.479 | 28.9 | 29.26 | 29.26 | 28.91 | 1.479 | 1.4239 | 28.905 | 29.26 |
| 101 | 6 | TP5 | CP-1 | 1.5504 | 1.6748 | 1.6747 | 1.5505 | 27.22 | 28.35 | 28.35 | 27.19 | 1.5505 | 1.6747 | 27.205 | 28.35 |
| 102 | 1 | CP-1 | TP1 | 1.6492 | 1.537 | 1.5369 | 1.6492 | 32.06 | 31.82 | 31.81 | 32.07 | 1.6492 | 1.5369 | 32.065 | 31.815 |
| 102 | 2 | TP1 | TP2 | 1.4851 | 1.4312 | 1.4313 | 1.485 | 30.31 | 30.77 | 30.78 | 30.3 | 1.485 | 1.4313 | 30.305 | 30.775 |
| 102 | 3 | TP2 | TP3 | 1.6105 | 1.5712 | 1.5712 | 1.6104 | 33 | 33.09 | 33.08 | 32.96 | 1.6105 | 1.5712 | 32.98 | 33.085 |
| 102 | 4 | TP3 | TP4 | 1.5557 | 1.417 | 1.4171 | 1.5557 | 31.72 | 32.81 | 32.83 | 31.71 | 1.5557 | 1.417 | 31.715 | 32.82 |
| 102 | 5 | TP4 | TP5 | 1.6814 | 1.3691 | 1.3692 | 1.6815 | 29.84 | 28.13 | 28.12 | 29.85 | 1.6815 | 1.3692 | 29.845 | 28.125 |
| 102 | 6 | TP5 | TP6 | 1.5626 | 1.365 | 1.3651 | 1.5627 | 31.03 | 31.41 | 31.42 | 31.02 | 1.5626 | 1.365 | 31.025 | 31.415 |
| 102 | 7 | TP6 | TP7 | 1.4792 | 1.4741 | 1.4739 | 1.4792 | 29.41 | 29.48 | 29.46 | 29.4 | 1.4792 | 1.474 | 29.405 | 29.47 |
| 102 | 8 | TP7 | TP8 | 1.6664 | 1.5741 | 1.5742 | 1.6663 | 29.41 | 30.13 | 30.16 | 29.4 | 1.6664 | 1.5741 | 29.405 | 30.145 |
| 102 | 9 | TP8 | TP9 | 1.5366 | 1.464 | 1.464 | 1.5366 | 31.04 | 31.57 | 31.54 | 31.05 | 1.5366 | 1.464 | 31.045 | 31.555 |
| 102 | 10 | TP9 | TP10 | 1.7322 | 1.5438 | 1.5438 | 1.7322 | 30.68 | 30.54 | 30.54 | 30.67 | 1.7322 | 1.5438 | 30.675 | 30.54 |
| 102 | 11 | TP10 | TP11 | 1.6788 | 1.556 | 1.556 | 1.6788 | 32.06 | 31.1 | 31.12 | 32.07 | 1.6788 | 1.556 | 32.065 | 31.11 |
| 102 | 12 | TP11 | TP12 | 1.6502 | 1.5327 | 1.5328 | 1.6502 | 33.04 | 30.88 | 30.89 | 33.04 | 1.6502 | 1.5327 | 33.04 | 30.885 |
| 102 | 13 | TP12 | TP13 | 1.731 | 1.5605 | 1.5606 | 1.731 | 28.64 | 29.23 | 29.23 | 28.62 | 1.731 | 1.5606 | 28.63 | 29.23 |
| 102 | 14 | TP13 | CP-2 | 1.584 | 1.5994 | 1.5994 | 1.584 | 32.11 | 32.61 | 32.62 | 32.1 | 1.584 | 1.5994 | 32.105 | 32.615 |
| 103 | 1 | CP-2 | TP1 | 1.5388 | 1.3871 | 1.387 | 1.539 | 35.38 | 33.63 | 33.62 | 35.42 | 1.5389 | 1.387 | 35.4 | 33.625 |
| 103 | 2 | TP1 | TP2 | 1.482 | 1.4206 | 1.4205 | 1.482 | 30.01 | 31.41 | 31.43 | 30.01 | 1.482 | 1.4206 | 30.01 | 31.42 |
| 103 | 3 | TP2 | TP3 | 1.5639 | 1.433 | 1.433 | 1.5638 | 34.88 | 34.36 | 34.35 | 34.85 | 1.5638 | 1.433 | 34.865 | 34.355 |
| 103 | 4 | TP3 | TP4 | 1.6527 | 1.5349 | 1.5349 | 1.6526 | 34.75 | 35.9 | 35.89 | 34.75 | 1.6527 | 1.5349 | 34.75 | 35.895 |
| 103 | 5 | TP4 | TP5 | 1.6295 | 1.5019 | 1.5018 | 1.6295 | 36.37 | 35.46 | 35.52 | 36.35 | 1.6295 | 1.5018 | 36.36 | 35.49 |
| 103 | 6 | TP5 | TP6 | 1.4664 | 1.613 | 1.6131 | 1.4664 | 31.14 | 32.25 | 32.27 | 31.14 | 1.4664 | 1.6131 | 31.14 | 32.26 |
| 103 | 7 | TP6 | TP7 | 1.5509 | 1.5014 | 1.5013 | 1.5508 | 33 | 34.22 | 34.23 | 32.99 | 1.5508 | 1.5013 | 32.995 | 34.225 |
| 103 | 8 | TP7 | TP8 | 1.5697 | 1.6502 | 1.6501 | 1.5697 | 36.32 | 34.03 | 34.04 | 36.32 | 1.5697 | 1.6502 | 36.32 | 34.035 |
| 103 | 9 | TP8 | TP9 | 1.6476 | 1.6704 | 1.6704 | 1.6476 | 32.49 | 34.18 | 34.2 | 32.51 | 1.6476 | 1.6704 | 32.5 | 34.19 |
| 103 | 10 | TP9 | TP10 | 1.6428 | 1.5669 | 1.5669 | 1.6429 | 32.71 | 32.05 | 32.07 | 32.72 | 1.6428 | 1.5669 | 32.715 | 32.06 |
| 103 | 11 | TP10 | TP11 | 1.5993 | 1.4132 | 1.4133 | 1.5992 | 33.06 | 32.4 | 32.39 | 33.05 | 1.5992 | 1.4132 | 33.055 | 32.395 |
| 103 | 12 | TP11 | TP12 | 1.5665 | 1.4766 | 1.4766 | 1.5664 | 31.81 | 31.51 | 31.51 | 31.81 | 1.5664 | 1.4766 | 31.81 | 31.51 |
| 103 | 13 | TP12 | TP13 | 1.4853 | 1.4487 | 1.4487 | 1.4853 | 31.68 | 31.75 | 31.75 | 31.67 | 1.4853 | 1.4487 | 31.675 | 31.75 |
| 103 | 14 | TP13 | CP-3 | 1.5483 | 1.6874 | 1.6875 | 1.5483 | 30.94 | 32.34 | 32.33 | 30.95 | 1.5483 | 1.6874 | 30.945 | 32.335 |
| 104 | 1 | CP-3 | TP1 | 1.5368 | 1.4565 | 1.4564 | 1.5368 | 33.2 | 31.44 | 31.45 | 33.17 | 1.5368 | 1.4564 | 33.185 | 31.445 |
| 104 | 2 | TP1 | TP2 | 1.5931 | 1.6128 | 1.6128 | 1.5931 | 34.91 | 35.5 | 35.5 | 34.94 | 1.5931 | 1.6128 | 34.925 | 35.5 |
| 104 | 3 | TP2 | TP3 | 1.655 | 1.5209 | 1.5209 | 1.655 | 34.58 | 34.75 | 34.72 | 34.56 | 1.655 | 1.5209 | 34.57 | 34.735 |
| 104 | 4 | TP3 | TP4 | 1.525 | 1.4517 | 1.4517 | 1.525 | 36.1 | 36.49 | 36.52 | 36.09 | 1.525 | 1.4517 | 36.095 | 36.505 |
| 104 | 5 | TP4 | TP5 | 1.5965 | 1.3897 | 1.3897 | 1.5965 | 30.92 | 32.14 | 32.13 | 30.92 | 1.5965 | 1.3897 | 30.92 | 32.135 |
| 104 | 6 | TP5 | TP6 | 1.6183 | 1.5723 | 1.5723 | 1.6183 | 35.63 | 36.5 | 36.48 | 35.63 | 1.6183 | 1.5723 | 35.63 | 36.49 |
| 104 | 7 | TP6 | TP7 | 1.5933 | 1.3295 | 1.3296 | 1.5932 | 35.19 | 36.54 | 36.52 | 35.2 | 1.5932 | 1.3296 | 35.195 | 36.53 |
| 104 | 8 | TP7 | TP8 | 1.6386 | 1.6918 | 1.692 | 1.6386 | 35.78 | 34.66 | 34.64 | 35.78 | 1.6386 | 1.6919 | 35.78 | 34.65 |
| 104 | 9 | TP8 | TP9 | 1.6941 | 1.6439 | 1.6439 | 1.6942 | 33.03 | 32.97 | 32.97 | 33.02 | 1.6941 | 1.6439 | 33.025 | 32.97 |
| 104 | 10 | TP9 | TP10 | 1.5314 | 1.6129 | 1.613 | 1.5314 | 34.71 | 34.84 | 34.79 | 34.72 | 1.5314 | 1.6129 | 34.715 | 34.815 |
| 104 | 11 | TP10 | TP11 | 1.7181 | 1.5883 | 1.5884 | 1.718 | 32.73 | 32.5 | 32.51 | 32.77 | 1.7181 | 1.5884 | 32.75 | 32.505 |
| 104 | 12 | TP11 | TP12 | 1.72 | 1.4346 | 1.4345 | 1.7201 | 36.26 | 36.91 | 36.91 | 36.24 | 1.72 | 1.4345 | 36.25 | 36.91 |
| 104 | 13 | TP12 | TP13 | 1.635 | 1.4937 | 1.4937 | 1.6349 | 36.25 | 35.23 | 35.21 | 36.28 | 1.635 | 1.4937 | 36.265 | 35.22 |
| 104 | 14 | TP13 | CP-4 | 1.4503 | 1.5289 | 1.529 | 1.4503 | 33.35 | 31.95 | 31.96 | 33.34 | 1.4503 | 1.529 | 33.345 | 31.955 |
| 105 | 1 | CP-4 | TP1 | 1.6586 | 1.6366 | 1.6365 | 1.6587 | 36.56 | 34.21 | 34.2 | 36.53 | 1.6587 | 1.6365 | 36.545 | 34.205 |
| 105 | 2 | TP1 | TP2 | 1.6703 | 1.5319 | 1.5319 | 1.6704 | 34.17 | 34.15 | 34.12 | 34.19 | 1.6703 | 1.5319 | 34.18 | 34.135 |
| 105 | 3 | TP2 | TP3 | 1.5479 | 1.389 | 1.3889 | 1.5479 | 35.31 | 36.58 | 36.58 | 35.25 | 1.5479 | 1.3889 | 35.28 | 36.58 |
| 105 | 4 | TP3 | TP4 | 1.6461 | 1.7063 | 1.7063 | 1.646 | 35.18 | 34.45 | 34.47 | 35.16 | 1.6461 | 1.7063 | 35.17 | 34.46 |
| 105 | 5 | TP4 | TP5 | 1.6785 | 1.5087 | 1.5087 | 1.6786 | 36.39 | 36.84 | 36.84 | 36.39 | 1.6785 | 1.5087 | 36.39 | 36.84 |
| 105 | 6 | TP5 | TP6 | 1.5267 | 1.3758 | 1.3758 | 1.5266 | 30.81 | 31.17 | 31.19 | 30.81 | 1.5267 | 1.3758 | 30.81 | 31.18 |
| 105 | 7 | TP6 | TP7 | 1.6966 | 1.5679 | 1.5679 | 1.6966 | 33.24 | 32.26 | 32.24 | 33.25 | 1.6966 | 1.5679 | 33.245 | 32.25 |
| 105 | 8 | TP7 | TP8 | 1.5976 | 1.5954 | 1.5953 | 1.5977 | 32.26 | 30.87 | 30.89 | 32.25 | 1.5976 | 1.5954 | 32.255 | 30.88 |

… (234 more rows and more columns in the original file)

**Sheet: Level summary**

| Level lines L-1 and L-2: collimation, closure and elevations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw height differences come from sheet Level setups. Elevations hold M 214 and F 87 as published by the District. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Collimation from the two peg tests (level book pp. 12 and 31) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Page | Set |   | Setup 1 A (m) | Setup 1 B (m) |   | Setup 2 A (m) |   | Setup 2 B (m) | C (mm/m) |   |   |   |   |   |   |
| 12 | 1 |   | 1.5855 | 1.4973 |   | 1.5023 |   | 1.4119 | 0.0442 |   |   |   |   |   |   |
| 12 | 2 |   | 1.5549 | 1.4667 |   | 1.5301 |   | 1.4397 | 0.0454 |   |   |   |   |   |   |
| 12 | 3 |   | 1.5669 | 1.4787 |   | 1.5378 |   | 1.4472 | 0.0466 |   |   |   |   |   |   |
| 12 | 4 |   | 1.5429 | 1.4547 |   | 1.504 |   | 1.4136 | 0.0436 |   |   |   |   |   |   |
| 31 | 1 |   | 1.4161 | 1.6187 |   | 1.361 |   | 1.5613 | 0.0456 |   |   |   |   |   |   |
| 31 | 2 |   | 1.4077 | 1.6104 |   | 1.3715 |   | 1.5719 | 0.044 |   |   |   |   |   |   |
| 31 | 3 |   | 1.4034 | 1.6059 |   | 1.4536 |   | 1.654 | 0.0432 |   |   |   |   |   |   |
| 31 | 4 |   | 1.3938 | 1.5964 |   | 1.4601 |   | 1.6605 | 0.0452 |   |   |   |   |   |   |
| Mean C, rounded as Ridgeline has it |   |   |   |   |   |   |   |   | 0.0447 |   |   |   |   |   |   |
| C is positive: the far rod reads high, so every reading is too large by C x sight length. The correction to BS - FS is therefore MINUS C x (sum of BS lengths - sum of FS lengths). Ridgeline added it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Line L-1, forward and back |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From | To | Fwd run | Raw dH (m) | S BS - S FS (m) | Coll. corr (mm) | Fwd dH (m) | Back run | Raw dH (m) | S BS - S FS (m) | Coll. corr (mm) | Back dH (m) | Fwd + Back (mm) | 6 sqrt(K) (mm) | Mean dH (m) | Dist K (km) |
| M 214 | CP-1 | 101 | 0.6432 | 0.4 | -0.0179 | 0.6432 | 118 | -0.643 | 0.695 | -0.0311 | -0.6431 | 0.1411 | 3.5496 | 0.6431 | 0.35 |
| CP-1 | CP-2 | 102 | 1.6077 | 0.72 | -0.0322 | 1.6077 | 117 | -1.6069 | 1.005 | -0.0449 | -1.6069 | 0.7579 | 5.5896 | 1.6073 | 0.8679 |
| CP-2 | CP-3 | 103 | 0.6385 | -1.005 | 0.0449 | 0.6386 | 116 | -0.64 | -0.03 | 0.0013 | -0.64 | -1.4237 | 5.7865 | 0.6393 | 0.9301 |
| CP-3 | CP-4 | 104 | 1.1779 | 0.285 | -0.0127 | 1.1779 | 115 | -1.1767 | -1.08 | 0.0483 | -1.1766 | 1.2355 | 5.8941 | 1.1772 | 0.965 |
| CP-4 | CP-5 | 105 | 2.1084 | 0.51 | -0.0228 | 2.1084 | 114 | -2.1084 | 0.61 | -0.0273 | -2.1084 | -0.0101 | 5.8325 | 2.1084 | 0.9449 |
| CP-5 | CP-6 | 106 | 1.7197 | -1.38 | 0.0617 | 1.7197 | 113 | -1.7202 | -1.075 | 0.0481 | -1.7201 | -0.3853 | 5.5705 | 1.7199 | 0.8619 |
| CP-6 | CP-7 | 107 | 46.9136 | 145.28 | -6.494 | 46.9071 | 112 | -46.9146 | -146.44 | 6.5459 | -46.908 | -0.9381 | 5.9549 | 46.9076 | 0.985 |
| CP-7 | CP-8 | 108 | 38.524 | 108.63 | -4.8558 | 38.5191 | 111 | -38.5245 | -122.435 | 5.4728 | -38.519 | 0.1421 | 5.35 | 38.5191 | 0.7951 |
| CP-8 | F 87 | 109 | 7.5946 | 26.235 | -1.1727 | 7.5934 | 110 | -7.5951 | -36.07 | 1.6123 | -7.5935 | -0.0754 | 4.1482 | 7.5935 | 0.478 |
| Line L-1 |   |   | 100.928 | 279.675 | -12.5015 | 100.915 |   | -100.929 | -304.82 | 13.6255 | -100.916 | -0.556 | 16.075 | 100.915 | 7.1779 |
|   |   |   |   |   |   |   |   |   |   | Published F 87 - M 214 (m) |   |   |   | 100.916 |   |
|   |   |   |   |   |   |   |   |   |   | Misclosure, observed - published (m) |   |   |   | -0.0003 |   |
|   |   |   |   |   |   |   |   |   |   | Misclosure (mm) |   |   |   | -0.2585 |   |
|   |   |   |   |   |   |   |   |   |   | Allowable, 6 sqrt(K) (mm) |   |   |   | 16.075 |   |
| 3. Where Ridgeline's 30.3 mm came from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause |   |   |   |   |   | mm |   |   |   |   |   |   |   |   |   |
| Run 103 setup 12 FS entered 9.0 mm low, half of it in the mean |   |   |   |   |   | 4.5 |   |   |   |   |   |   |   |   |   |
| Collimation applied with the wrong sign (twice the correction) |   |   |   |   |   | 26.1269 |   |   |   |   |   |   |   |   |   |
| Misclosure left after both are fixed |   |   |   |   |   | -0.2585 |   |   |   |   |   |   |   |   |   |
| Sum |   |   |   |   |   | 30.3685 |   |   |   |   |   |   |   |   |   |
| Ridgeline 'Level summary'!O18 (setup means rounded) |   |   |   |   |   | 30.3413 |   |   |   |   |   |   |   |   |   |
| 4. Elevations, and the check against GNSS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Cum. K (km) |   | M 214 only (m) | Adjusted, both held (m) |   | Ridgeline Set A (m) |   | Set A - check (mm) | Ridgeline Set B (m) | Set B - check (mm) | GNSS h - N (m) | GNSS - level (mm) |   |   |   |
| M 214 | 0 |   | 150.313 | 150.313 |   |   |   |   |   |   |   |   |   |   |   |
| CP-1 | 0.35 |   | 150.956 | 150.956 |   | 150.954 |   | -1.5056 | 150.956 | -0.0261 | 150.957 | 0.7043 |   |   |   |
| CP-2 | 1.2179 |   | 152.563 | 152.563 |   | 152.558 |   | -5.2112 | 152.563 | -0.0627 | 152.565 | 2.0479 |   |   |   |
| CP-3 | 2.148 |   | 153.202 | 153.202 |   | 153.198 |   | -4.709 | 153.207 | 4.3705 | 153.201 | -1.1013 |   |   |   |
| CP-4 | 3.113 |   | 154.38 | 154.38 |   | 154.371 |   | -8.7774 | 154.384 | 4.3812 | 154.382 | 2.084 |   |   |   |
| CP-5 | 4.0579 |   | 156.488 | 156.488 |   | 156.475 |   | -12.8158 | 156.493 | 4.3373 | 156.485 | -3.4321 |   |   |   |
| CP-6 | 4.9199 |   | 158.208 | 158.208 |   | 158.192 |   | -16.4818 | 158.213 | 4.315 | 158.203 | -4.7214 |   |   |   |
| CP-7 | 5.9049 |   | 205.116 | 205.116 |   | 205.108 |   | -7.6612 | 205.133 | 17.2992 | 205.12 | 4.5248 |   |   |   |
| CP-8 | 6.6999 |   | 243.635 | 243.635 |   | 243.634 |   | -0.7445 | 243.662 | 27.5764 | 243.636 | 0.8926 |   |   |   |
| F 87 | 7.1779 |   | 251.228 | 251.228 |   | 251.228 |   | 0 | 251.259 | 30.3413 |   |   |   |   |   |
| Set A spreads the two errors by distance and Set B carries them up the hill. With the errors removed F 87 checks to 0.3 mm, so both bench marks are held and neither set is needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All eight main line points agree with the corrected GNSS heights within 5 mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Spur L-2, CP-3 to CP-9 (one way only, no back run in the raw file) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From | To | Run | Raw dH (m) | S BS - S FS (m) | Coll. corr (mm) | dH (m) |   | Dist K (km) |   |   |   |   |   |   |   |
| CP-3 | CP-9 | 119 | 34.486 | 92.535 | -4.1363 | 34.4818 |   | 1.26 |   |   |   |   |   |   |   |
| Ridgeline 'Level summary'!L22 is =-G22: the forward run with its sign changed. The flat closure is that formula, not a measurement. See sheet CP-9. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: GNSS antenna**

| Antenna heights: slant measurement to vertical ARP |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ARP height = sqrt(S^2 - R^2) - 0.0443 m. Blue = occupation log, start reading, as Ridgeline used it. Column H is the height in the header of each vector in GNSS\_baselines\_26-0417.csv. |   |   |   |   |   |   |   |   |   |   |
| R, antenna centerline to notch (m) |   |   |   | 0.1698 |   | Notch above ARP (m) |   | 0.0443 |   |   |
| Session | Station | Log type | Start S (m) | End S (m) | Foot tape check (US ft) | Tape - S (mm) | Height used in vectors (m) | ARP height, check (m) | Check - used (mm) | Key |
| 307A | HCE 12 | Slant | 1.549 | 1.549 | 5.08 | -0.6129 | 1.4954 | 1.4954 | 0 | 307A\|HCE 12 |
| 307A | CP-1 | Slant | 1.825 | 1.825 | 5.99 | 0.7557 | 1.7728 | 1.7728 | 0 | 307A\|CP-1 |
| 307A | CP-2 | Slant | 1.595 | 1.595 | 5.23 | -0.8928 | 1.5416 | 1.5416 | 0 | 307A\|CP-2 |
| 307A | CP-3 | Slant | 1.534 | 1.535 | 5.03 | -0.8529 | 1.4803 | 1.4803 | 0 | 307A\|CP-3 |
| 307B | HCE 12 | Slant | 1.554 | 1.553 | 5.1 | 0.4831 | 1.5004 | 1.5004 | 0 | 307B\|HCE 12 |
| 307B | CP-3 | Slant | 1.796 | 1.796 | 5.89 | -0.7244 | 1.7437 | 1.7437 | 0 | 307B\|CP-3 |
| 307B | CP-4 | Slant | 1.511 | 1.511 | 4.96 | 0.811 | 1.4571 | 1.4571 | 0 | 307B\|CP-4 |
| 307B | CP-5 | Slant | 1.853 | 1.853 | 6.08 | 0.1877 | 1.8009 | 1.8009 | 0 | 307B\|CP-5 |
| 308A | HCE 31 | Slant | 1.59 | 1.59 | 5.22 | 1.0592 | 1.5366 | 1.5366 | 0 | 308A\|HCE 31 |
| 308A | CP-5 | Slant | 1.775 | 1.775 | 5.82 | -1.0605 | 1.7226 | 1.7226 | 0 | 308A\|CP-5 |
| 308A | CP-6 | Slant | 1.839 | 1.839 | 6.03 | -1.0523 | 1.7868 | 1.7868 | 0 | 308A\|CP-6 |
| 308A | CP-7 | Slant | 1.589 | 1.588 | 5.21 | -0.9888 | 1.5356 | 1.5356 | 0 | 308A\|CP-7 |
| 308B | HCE 31 | Slant | 1.741 | 1.741 | 5.71 | -0.5885 | 1.6884 | 1.6884 | 0 | 308B\|HCE 31 |
| 308B | CP-7 | Slant | 1.822 | 1.822 | 5.98 | 0.7076 | 1.7698 | 1.7698 | 0 | 308B\|CP-7 |
| 308B | CP-8 | Slant | 1.593 | 1.594 | 5.23 | 1.1072 | 1.5396 | 1.5396 | 0 | 308B\|CP-8 |
| 308B | CP-1 | Slant | 1.616 | 1.617 | 5.3 | -0.5568 | 1.5628 | 1.5628 | 0 | 308B\|CP-1 |
| 309A | CP-2 | Slant | 1.51 | 1.511 | 4.95 | -1.237 | 1.4561 | 1.4561 | 0 | 309A\|CP-2 |
| 309A | CP-4 | Slant | 1.648 | 1.648 | 5.41 | 0.9713 | 1.648 | 1.5949 | -53.1 | 309A\|CP-4 |
| 309A | CP-6 | Slant | 1.594 | 1.594 | 5.23 | 0.1072 | 1.5406 | 1.5406 | 0 | 309A\|CP-6 |
| 309A | CP-8 | Slant | 1.602 | 1.602 | 5.26 | 1.2512 | 1.5487 | 1.5487 | 0 | 309A\|CP-8 |
| 309B | HCE 12 | Slant | 1.719 | 1.718 | 5.64 | 0.0754 | 1.6663 | 1.6663 | 0 | 309B\|HCE 12 |
| 309B | HCE 31 | Slant | 1.652 | 1.651 | 5.42 | 0.0193 | 1.599 | 1.599 | 0 | 309B\|HCE 31 |
| 309B | CP-5 | Slant | 1.672 | 1.671 | 5.49 | 1.3553 | 1.6191 | 1.6191 | 0 | 309B\|CP-5 |
| 309B | CP-9 | Slant | 1.585 | 1.586 | 5.2 | -0.0368 | 1.5316 | 1.5316 | 0 | 309B\|CP-9 |
| Session 309A, CP-4: the log has the slant box ticked and the foot tape (5.41 ft) agrees with 1.648 m as a slant to the notch. Ridgeline 'GNSS antenna'!G23 types it as Vertical and H23 passes 1.648 straight through. |   |   |   |   |   |   |   |   |   |   |
| The vectors to and from CP-4 in that session (B25, B28, B29) put the mark 53.1 mm too low. Horizontal is not affected. The other 23 heights reproduce to 0.1 mm. |   |   |   |   |   |   |   |   |   |   |

**Sheet: GNSS vectors**

| GNSS network: all 36 vectors, antenna height corrected, HCE 12 and HCE 31 held |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vectors and covariances are from GNSS\_baselines\_26-0417.csv. No scaling of the vector sigmas. Blue = processor export. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corrected vector = export + (height change at From) x up(From) - (height change at To) x up(To). Residual v = adjusted - corrected. W = inverse of the 3 x 3 covariance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vector | Session | From | To | dX (m) | dY (m) | dZ (m) | Ht change From (m) | Ht change To (m) | dX corr (m) | dY corr (m) | dZ corr (m) | Cxx | Cxy | Cxz | Cyy |
| B01 | 307A | HCE 12 | CP-1 | 2607.98 | -269.465 | -801.233 | 0 | 0 | 2607.98 | -269.465 | -801.233 | 0 | -0 | 0 | 0 |
| B02 | 307A | HCE 12 | CP-2 | 2397.91 | 180.59 | -222.951 | 0 | 0 | 2397.91 | 180.59 | -222.951 | 0 | -0 | 0 | 0 |
| B03 | 307A | HCE 12 | CP-3 | 2469.1 | 714.689 | 423.644 | 0 | 0 | 2469.1 | 714.689 | 423.644 | 0 | -0 | 0 | 0 |
| B04 | 307A | CP-1 | CP-2 | -210.073 | 450.055 | 578.283 | 0 | 0 | -210.073 | 450.055 | 578.283 | 0 | -0 | 0 | 0 |
| B05 | 307A | CP-1 | CP-3 | -138.881 | 984.154 | 1224.88 | 0 | 0 | -138.881 | 984.154 | 1224.88 | 0 | -0 | 0 | 0 |
| B06 | 307A | CP-2 | CP-3 | 71.1915 | 534.098 | 646.595 | 0 | 0 | 71.1915 | 534.098 | 646.595 | 0 | -0 | 0 | 0 |
| B07 | 307B | HCE 12 | CP-3 | 2469.1 | 714.691 | 423.636 | 0 | 0 | 2469.1 | 714.691 | 423.636 | 0 | -0 | 0 | 0 |
| B08 | 307B | HCE 12 | CP-4 | 2197.06 | 1240.63 | 1101.07 | 0 | 0 | 2197.06 | 1240.63 | 1101.07 | 0 | -0 | 0 | 0 |
| B09 | 307B | HCE 12 | CP-5 | 1890.9 | 1738.19 | 1749.02 | 0 | 0 | 1890.9 | 1738.19 | 1749.02 | 0 | -0 | 0 | 0 |
| B10 | 307B | CP-3 | CP-4 | -272.039 | 525.938 | 677.431 | 0 | 0 | -272.039 | 525.938 | 677.431 | 0 | -0 | 0 | 0 |
| B11 | 307B | CP-3 | CP-5 | -578.203 | 1023.5 | 1325.38 | 0 | 0 | -578.203 | 1023.5 | 1325.38 | 0 | -0 | 0 | 0 |
| B12 | 307B | CP-4 | CP-5 | -306.163 | 497.567 | 647.954 | 0 | 0 | -306.163 | 497.567 | 647.954 | 0 | -0 | 0 | 0 |
| B13 | 308A | HCE 31 | CP-5 | -1441.61 | -1697.09 | -2023.01 | 0 | 0 | -1441.61 | -1697.09 | -2023.01 | 0 | -0 | 0 | 0 |
| B14 | 308A | HCE 31 | CP-6 | -1366.31 | -1207.38 | -1430 | 0 | 0 | -1366.31 | -1207.38 | -1430 | 0 | -0 | 0 | 0 |
| B15 | 308A | HCE 31 | CP-7 | -2025.22 | -967.928 | -985.9 | 0 | 0 | -2025.22 | -967.928 | -985.9 | 0 | -0 | 0 | 0 |
| B16 | 308A | CP-5 | CP-6 | 75.2991 | 489.705 | 593.01 | 0 | 0 | 75.2991 | 489.705 | 593.01 | 0 | -0 | 0 | 0 |
| B17 | 308A | CP-5 | CP-7 | -583.61 | 729.159 | 1037.11 | 0 | 0 | -583.61 | 729.159 | 1037.11 | 0 | -0 | 0 | 0 |
| B18 | 308A | CP-6 | CP-7 | -658.909 | 239.454 | 444.099 | 0 | 0 | -658.909 | 239.454 | 444.099 | 0 | -0 | 0 | 0 |
| B19 | 308B | HCE 31 | CP-7 | -2025.22 | -967.929 | -985.897 | 0 | 0 | -2025.22 | -967.929 | -985.897 | 0 | -0 | 0 | 0 |
| B20 | 308B | HCE 31 | CP-8 | -2536.67 | -828.602 | -694.891 | 0 | 0 | -2536.67 | -828.602 | -694.891 | 0 | -0 | 0 | 0 |
| B21 | 308B | HCE 31 | CP-1 | -724.521 | -3704.76 | -4573.26 | 0 | 0 | -724.521 | -3704.76 | -4573.26 | 0 | -0 | 0 | 0 |
| B22 | 308B | CP-7 | CP-8 | -511.452 | 139.327 | 291.006 | 0 | 0 | -511.452 | 139.327 | 291.006 | 0 | -0 | 0 | 0 |
| B23 | 308B | CP-7 | CP-1 | 1300.7 | -2736.83 | -3587.37 | 0 | 0 | 1300.7 | -2736.83 | -3587.37 | 0 | -0 | 0 | 0 |
| B24 | 308B | CP-8 | CP-1 | 1812.15 | -2876.15 | -3878.37 | 0 | 0 | 1812.15 | -2876.15 | -3878.37 | 0 | -0 | 0 | 0 |
| B25 | 309A | CP-2 | CP-4 | -200.856 | 1060.08 | 1323.98 | 0 | -0.0531 | -200.852 | 1060.04 | 1324.02 | 0 | -0 | 0 | 0 |
| B26 | 309A | CP-2 | CP-6 | -431.708 | 2047.31 | 2564.99 | 0 | 0 | -431.708 | 2047.31 | 2564.99 | 0 | -0 | 0 | 0 |
| B27 | 309A | CP-2 | CP-8 | -1602.08 | 2426.09 | 3300.09 | 0 | 0 | -1602.08 | 2426.09 | 3300.09 | 0 | -0 | 0 | 0 |
| B28 | 309A | CP-4 | CP-6 | -230.852 | 987.229 | 1241 | -0.0531 | 0 | -230.856 | 987.27 | 1240.97 | 0 | -0 | 0 | 0 |
| B29 | 309A | CP-4 | CP-8 | -1401.22 | 1366.01 | 1976.1 | -0.0531 | 0 | -1401.22 | 1366.05 | 1976.07 | 0 | -0 | 0 | 0 |
| B30 | 309A | CP-6 | CP-8 | -1170.37 | 378.779 | 735.098 | 0 | 0 | -1170.37 | 378.779 | 735.098 | 0 | -0 | 0 | 0 |
| B31 | 309B | HCE 12 | HCE 31 | 3332.51 | 3435.29 | 3772.03 | 0 | 0 | 3332.51 | 3435.29 | 3772.03 | 0 | -0 | 0 | 0 |
| B32 | 309B | HCE 12 | CP-5 | 1890.9 | 1738.19 | 1749.02 | 0 | 0 | 1890.9 | 1738.19 | 1749.02 | 0 | -0 | 0 | 0 |
| B33 | 309B | HCE 12 | CP-9 | 1286.84 | 830.007 | 757.657 | 0 | 0 | 1286.84 | 830.007 | 757.657 | 0 | -0 | 0 | 0 |
| B34 | 309B | HCE 31 | CP-5 | -1441.61 | -1697.1 | -2023.01 | 0 | 0 | -1441.61 | -1697.1 | -2023.01 | 0 | -0 | 0 | 0 |
| B35 | 309B | HCE 31 | CP-9 | -2045.67 | -2605.28 | -3014.38 | 0 | 0 | -2045.67 | -2605.28 | -3014.38 | 0 | -0 | 0 | 0 |
| B36 | 309B | CP-5 | CP-9 | -604.058 | -908.186 | -991.368 | 0 | 0 | -604.058 | -908.186 | -991.368 | 0 | -0 | 0 | 0 |
| Sum of vWv |   |   |   | 60.1694 |   |   |   |   |   |   |   |   |   |   |   |
| Degrees of freedom |   |   |   | 81 |   |   |   |   |   |   |   |   |   |   |   |
| Variance factor |   |   |   | 0.7428 |   |   |   |   |   |   |   |   |   |   |   |
| 95% bounds, low / high |   |   |   | 0.716 | 1.3307 |   |   |   |   |   |   |   |   |   |   |
| Test |   |   |   | PASS |   |   |   |   |   |   |   |   |   |   |   |
| Ridgeline first run |   |   |   | 3.63 |   |   |   |   |   |   |   |   |   |   |   |
| Ridgeline's first run failed at 3.63 because of the CP-4 height. Scaling all sigmas by 1.91 ('GNSS adjustment'!B9) made the test pass and left the error in. With the height fixed the network passes as observed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 36 vectors come from 6 sessions of 4 receivers, so 18 are independent. The test counts all 36, as Ridgeline did. Four different independent sets of 18 gave horizontals within 1.6 mm and heights within 3.1 mm at CP-1 to CP-8 (4.6 mm at CP-9). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Proof that the ECEF coordinates are the least squares solution: at each point the weighted residuals sum to zero |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point |   |   |   | Sum x (1/m) | Sum y (1/m) | Sum z (1/m) |   |   | Equivalent shift, largest axis (mm) |   |   |   |   |   |   |
| CP-1 |   |   |   | 0.3843 | -0.0115 | -0.1971 |   |   | 0.0004 |   |   |   |   |   |   |
| CP-2 |   |   |   | -0.5482 | 0.0734 | 0.0166 |   |   | 0.0005 |   |   |   |   |   |   |
| CP-3 |   |   |   | 0.3703 | 0.0512 | 0.2335 |   |   | 0.0003 |   |   |   |   |   |   |
| CP-4 |   |   |   | -0.3127 | 0.0026 | 0.2333 |   |   | 0.0003 |   |   |   |   |   |   |
| CP-5 |   |   |   | -0.5083 | -0.4673 | -0.7024 |   |   | 0.0006 |   |   |   |   |   |   |
| CP-6 |   |   |   | 0.7038 | 0.1366 | 0.0038 |   |   | 0.0006 |   |   |   |   |   |   |
| CP-7 |   |   |   | 0.308 | 0.601 | 0.7211 |   |   | 0.001 |   |   |   |   |   |   |
| CP-8 |   |   |   | -0.4751 | -0.448 | -0.4231 |   |   | 0.0008 |   |   |   |   |   |   |
| CP-9 |   |   |   | 0.1421 | 0.0298 | 0.007 |   |   | 0.0003 |   |   |   |   |   |   |
| Loops that cross sessions (up component, mm). Same-session loops cannot show an antenna height error because the same wrong height is in every vector at that station. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (5 more rows and more columns in the original file)

**Sheet: GNSS points**

| Adjusted GNSS points: ECEF to latitude, longitude, height and Ohio South grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ECEF of CP points is the least squares solution (solved outside the workbook; sheet GNSS vectors proves it). Everything to the right is computed here. GRS 80 ellipsoid. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | X (m) | Y (m) | Z (m) | Lat (rad) | Lon (rad) | Ellip. ht h (m) | Northing (m) | Easting (m) | Scale k | theta | Ridgeline h (m) | h - Ridgeline (mm) | N - Ridgeline (mm) | GEOID18 N (m) | h - N (m) |
| CP-1 | 471400 | -4,933,709.64 | 4,001,315.35 | 0.6825 | -1.4755 | 117.799 | 124502 | 423379 | 0.9999 | 0.6808 | 117.801 | -2.7515 | 0.0233 | -33.158 | 150.957 |
| CP-2 | 471190 | -4,933,259.59 | 4,001,893.63 | 0.6826 | -1.4756 | 119.412 | 125249 | 423230 | 0.9999 | 0.681 | 119.42 | -8.1828 | -0.0015 | -33.153 | 152.565 |
| CP-3 | 471261 | -4,932,725.49 | 4,002,540.22 | 0.6827 | -1.4755 | 120.051 | 126079 | 423370 | 0.9999 | 0.6811 | 120.049 | 2.6983 | 0.014 | -33.15 | 153.201 |
| CP-4 | 470989 | -4,932,199.55 | 4,003,217.65 | 0.6829 | -1.4756 | 121.239 | 126956 | 423169 | 0.9999 | 0.6812 | 121.216 | 22.6579 | -0.0375 | -33.143 | 154.382 |
| CP-5 | 470683 | -4,931,701.98 | 4,003,865.60 | 0.683 | -1.4756 | 123.349 | 127795 | 422931 | 0.9999 | 0.6814 | 123.347 | 1.908 | -0.0325 | -33.136 | 156.485 |
| CP-6 | 470758 | -4,931,212.27 | 4,004,458.62 | 0.6831 | -1.4756 | 125.07 | 128555 | 423069 | 0.9999 | 0.6815 | 125.078 | -8.321 | -0.0002 | -33.134 | 158.203 |
| CP-7 | 470099 | -4,930,972.82 | 4,004,902.71 | 0.6832 | -1.4757 | 171.995 | 129104 | 422448 | 0.9999 | 0.6816 | 171.998 | -3.0742 | -0.0135 | -33.125 | 205.12 |
| CP-8 | 469588 | -4,930,833.49 | 4,005,193.72 | 0.6833 | -1.4758 | 210.518 | 129459 | 421960 | 0.9999 | 0.6816 | 210.527 | -9.0996 | -0.0577 | -33.118 | 243.636 |
| CP-9 | 470079 | -4,932,610.17 | 4,002,874.24 | 0.6828 | -1.4758 | 154.605 | 126508 | 422214 | 0.9999 | 0.6812 | 154.604 | 0.7033 | -0.0117 | -33.136 | 187.741 |
| HCE 12 | 468792 | -4,933,440.18 | 4,002,116.58 | 0.6826 | -1.4761 | 223.095 | 125507 | 420831 | 0.9999 | 0.681 | 223.095 | -0.0191 | 0.0124 | -33.127 | 256.221 |
| HCE 31 | 472125 | -4,930,004.89 | 4,005,888.61 | 0.6834 | -1.4753 | 196.616 | 130307 | 424584 | 0.9999 | 0.6818 | 196.616 | -0.0188 | -0.0561 | -33.14 | 229.756 |
| Held: HCE 12 and HCE 31, District record ECEF. They convert to the record latitude, longitude, height, northing, easting and k. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The CP-4 antenna correction moves ellipsoid heights at all nine points and leaves every horizontal position within 0.1 mm of Ridgeline's GNSS values. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CP-9 values are shown for tracing only. They rest on one antenna setup and are not released. See sheet CP-9. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GEOID18 values are copied from 'GNSS adjustment'!H54:H64. The geoid grid was not in the package, so they are not independently checked. No elevation in the Load table uses them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: TS observations**

| Traverse TR-1: every pointing, from TS\_raw\_TR-1.txt |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = raw listing. HD check = SD x sin(zenith) x (1 - 73.8 ppm). It matches the listed HD on every line, so the listed HD is already at grid scale. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Station | HI | Set | Face | Target | Hz D | M | S | Hz (deg) | Zen D | M | S | Zenith (deg) | SD (m) | HD (m) |
| 1 | CP-5 | 1.641 | 1 | 1 | CP-6 | 123 | 41 | 59.5 | 123.7 | 89 | 52 | 32 | 89.8756 | 772.753 | 772.694 |
| 1 | CP-5 | 1.641 | 1 | 1 | SH-1 | 227 | 22 | 5.8 | 227.368 | 90 | 3 | 29.9 | 90.0583 | 343.782 | 343.757 |
| 1 | CP-5 | 1.641 | 1 | 2 | SH-1 | 47 | 22 | 4.4 | 47.3679 | 269 | 56 | 28.5 | 269.941 | 343.782 | 343.757 |
| 1 | CP-5 | 1.641 | 1 | 2 | CP-6 | 303 | 41 | 56.2 | 303.699 | 270 | 7 | 23.4 | 270.123 | 772.753 | 772.694 |
| 1 | CP-5 | 1.641 | 2 | 1 | CP-6 | 168 | 41 | 58.1 | 168.7 | 89 | 52 | 30.7 | 89.8752 | 772.753 | 772.694 |
| 1 | CP-5 | 1.641 | 2 | 1 | SH-1 | 272 | 22 | 6.2 | 272.368 | 90 | 3 | 27.3 | 90.0576 | 343.782 | 343.756 |
| 1 | CP-5 | 1.641 | 2 | 2 | SH-1 | 92 | 22 | 4.8 | 92.368 | 269 | 56 | 26.4 | 269.941 | 343.782 | 343.756 |
| 1 | CP-5 | 1.641 | 2 | 2 | CP-6 | 348 | 41 | 57.9 | 348.699 | 270 | 7 | 25.3 | 270.124 | 772.753 | 772.694 |
| 1 | CP-5 | 1.641 | 3 | 1 | CP-6 | 213 | 41 | 59.1 | 213.7 | 89 | 52 | 32.1 | 89.8756 | 772.751 | 772.693 |
| 1 | CP-5 | 1.641 | 3 | 1 | SH-1 | 317 | 22 | 5.9 | 317.368 | 90 | 3 | 27.9 | 90.0577 | 343.783 | 343.757 |
| 1 | CP-5 | 1.641 | 3 | 2 | SH-1 | 137 | 22 | 4.1 | 137.368 | 269 | 56 | 26.1 | 269.941 | 343.782 | 343.757 |
| 1 | CP-5 | 1.641 | 3 | 2 | CP-6 | 33 | 41 | 57 | 33.6992 | 270 | 7 | 25.2 | 270.124 | 772.752 | 772.693 |
| 1 | CP-5 | 1.641 | 4 | 1 | CP-6 | 258 | 41 | 59 | 258.7 | 89 | 52 | 31.9 | 89.8755 | 772.752 | 772.693 |
| 1 | CP-5 | 1.641 | 4 | 1 | SH-1 | 2 | 22 | 4.7 | 2.368 | 90 | 3 | 29.5 | 90.0582 | 343.782 | 343.756 |
| 1 | CP-5 | 1.641 | 4 | 2 | SH-1 | 182 | 22 | 3.8 | 182.368 | 269 | 56 | 27.3 | 269.941 | 343.783 | 343.757 |
| 1 | CP-5 | 1.641 | 4 | 2 | CP-6 | 78 | 41 | 58.1 | 78.6995 | 270 | 7 | 23.3 | 270.123 | 772.752 | 772.694 |
| 2 | SH-1 | 1.611 | 1 | 1 | CP-5 | 100 | 26 | 25.7 | 100.441 | 89 | 56 | 30.8 | 89.9419 | 343.782 | 343.757 |
| 2 | SH-1 | 1.611 | 1 | 1 | SH-2 | 339 | 30 | 4.6 | 339.501 | 90 | 15 | 56 | 90.2656 | 362.281 | 362.251 |
| 2 | SH-1 | 1.611 | 1 | 2 | SH-2 | 159 | 30 | 7.6 | 159.502 | 269 | 43 | 56.4 | 269.732 | 362.281 | 362.25 |
| 2 | SH-1 | 1.611 | 1 | 2 | CP-5 | 280 | 26 | 26.2 | 280.441 | 270 | 3 | 23.5 | 270.057 | 343.782 | 343.757 |
| 2 | SH-1 | 1.611 | 2 | 1 | CP-5 | 145 | 26 | 25.9 | 145.44 | 89 | 56 | 29.1 | 89.9414 | 343.782 | 343.756 |
| 2 | SH-1 | 1.611 | 2 | 1 | SH-2 | 24 | 30 | 4.7 | 24.5013 | 90 | 15 | 55 | 90.2653 | 362.281 | 362.251 |
| 2 | SH-1 | 1.611 | 2 | 2 | SH-2 | 204 | 30 | 6 | 204.502 | 269 | 43 | 57.5 | 269.733 | 362.281 | 362.251 |
| 2 | SH-1 | 1.611 | 2 | 2 | CP-5 | 325 | 26 | 26.2 | 325.441 | 270 | 3 | 19.8 | 270.055 | 343.782 | 343.757 |
| 2 | SH-1 | 1.611 | 3 | 1 | CP-5 | 190 | 26 | 24.9 | 190.44 | 89 | 56 | 28.3 | 89.9412 | 343.782 | 343.756 |
| 2 | SH-1 | 1.611 | 3 | 1 | SH-2 | 69 | 30 | 5.7 | 69.5016 | 90 | 15 | 54.5 | 90.2651 | 362.281 | 362.25 |
| 2 | SH-1 | 1.611 | 3 | 2 | SH-2 | 249 | 30 | 5.9 | 249.502 | 269 | 43 | 55.8 | 269.732 | 362.281 | 362.25 |
| 2 | SH-1 | 1.611 | 3 | 2 | CP-5 | 10 | 26 | 27.4 | 10.4409 | 270 | 3 | 22.8 | 270.056 | 343.782 | 343.757 |
| 2 | SH-1 | 1.611 | 4 | 1 | CP-5 | 235 | 26 | 24.6 | 235.44 | 89 | 56 | 29.9 | 89.9416 | 343.781 | 343.756 |
| 2 | SH-1 | 1.611 | 4 | 1 | SH-2 | 114 | 30 | 6 | 114.502 | 90 | 15 | 56.1 | 90.2656 | 362.281 | 362.251 |
| 2 | SH-1 | 1.611 | 4 | 2 | SH-2 | 294 | 30 | 6.2 | 294.502 | 269 | 43 | 56.3 | 269.732 | 362.281 | 362.25 |
| 2 | SH-1 | 1.611 | 4 | 2 | CP-5 | 55 | 26 | 27.2 | 55.4409 | 270 | 3 | 24.8 | 270.057 | 343.782 | 343.757 |
| 3 | SH-2 | 1.594 | 1 | 1 | SH-1 | 229 | 52 | 49.7 | 229.881 | 89 | 45 | 23.8 | 89.7566 | 362.28 | 362.25 |
| 3 | SH-2 | 1.594 | 1 | 1 | CP-4 | 76 | 8 | 28.3 | 76.1412 | 90 | 1 | 21.1 | 90.0225 | 359.962 | 359.935 |
| 3 | SH-2 | 1.594 | 1 | 2 | CP-4 | 256 | 8 | 23.3 | 256.14 | 269 | 58 | 37.2 | 269.977 | 359.962 | 359.935 |
| 3 | SH-2 | 1.594 | 1 | 2 | SH-1 | 49 | 52 | 46.3 | 49.8795 | 270 | 14 | 32.9 | 270.243 | 362.281 | 362.25 |
| 3 | SH-2 | 1.594 | 2 | 1 | SH-1 | 274 | 52 | 49.7 | 274.88 | 89 | 45 | 25.3 | 89.757 | 362.281 | 362.251 |
| 3 | SH-2 | 1.594 | 2 | 1 | CP-4 | 121 | 8 | 27.7 | 121.141 | 90 | 1 | 19.9 | 90.0222 | 359.962 | 359.935 |
| 3 | SH-2 | 1.594 | 2 | 2 | CP-4 | 301 | 8 | 23.9 | 301.14 | 269 | 58 | 37.1 | 269.977 | 359.962 | 359.936 |
| 3 | SH-2 | 1.594 | 2 | 2 | SH-1 | 94 | 52 | 46.5 | 94.8796 | 270 | 14 | 31 | 270.242 | 362.28 | 362.25 |
| 3 | SH-2 | 1.594 | 3 | 1 | SH-1 | 319 | 52 | 50 | 319.881 | 89 | 45 | 25.1 | 89.757 | 362.281 | 362.251 |
| 3 | SH-2 | 1.594 | 3 | 1 | CP-4 | 166 | 8 | 27.1 | 166.141 | 90 | 1 | 20.5 | 90.0224 | 359.962 | 359.935 |
| 3 | SH-2 | 1.594 | 3 | 2 | CP-4 | 346 | 8 | 23.9 | 346.14 | 269 | 58 | 36.6 | 269.977 | 359.961 | 359.935 |
| 3 | SH-2 | 1.594 | 3 | 2 | SH-1 | 139 | 52 | 45.9 | 139.879 | 270 | 14 | 31.6 | 270.242 | 362.281 | 362.251 |
| 3 | SH-2 | 1.594 | 4 | 1 | SH-1 | 4 | 52 | 50.7 | 4.8807 | 89 | 45 | 23.2 | 89.7564 | 362.281 | 362.251 |
| 3 | SH-2 | 1.594 | 4 | 1 | CP-4 | 211 | 8 | 28.3 | 211.141 | 90 | 1 | 18.7 | 90.0219 | 359.961 | 359.935 |
| 3 | SH-2 | 1.594 | 4 | 2 | CP-4 | 31 | 8 | 22.9 | 31.1397 | 269 | 58 | 35.9 | 269.977 | 359.962 | 359.935 |
| 3 | SH-2 | 1.594 | 4 | 2 | SH-1 | 184 | 52 | 45.2 | 184.879 | 270 | 14 | 28.7 | 270.241 | 362.281 | 362.251 |
| 4 | CP-4 | 1.668 | 1 | 1 | SH-2 | 229 | 11 | 12.4 | 229.187 | 89 | 59 | 31 | 89.9919 | 359.961 | 359.935 |
| 4 | CP-4 | 1.668 | 1 | 1 | SH-3 | 152 | 49 | 42.4 | 152.828 | 89 | 47 | 46.4 | 89.7962 | 375.267 | 375.237 |
| 4 | CP-4 | 1.668 | 1 | 2 | SH-3 | 332 | 49 | 37.3 | 332.827 | 270 | 12 | 5.7 | 270.202 | 375.267 | 375.237 |
| 4 | CP-4 | 1.668 | 1 | 2 | SH-2 | 49 | 11 | 7.6 | 49.1854 | 270 | 0 | 19.5 | 270.005 | 359.96 | 359.934 |
| 4 | CP-4 | 1.668 | 2 | 1 | SH-2 | 274 | 11 | 11.2 | 274.186 | 89 | 59 | 33 | 89.9925 | 359.962 | 359.935 |
| 4 | CP-4 | 1.668 | 2 | 1 | SH-3 | 197 | 49 | 42 | 197.828 | 89 | 47 | 47.6 | 89.7966 | 375.267 | 375.236 |
| 4 | CP-4 | 1.668 | 2 | 2 | SH-3 | 17 | 49 | 39.8 | 17.8277 | 270 | 12 | 4.9 | 270.201 | 375.268 | 375.238 |
| 4 | CP-4 | 1.668 | 2 | 2 | SH-2 | 94 | 11 | 8 | 94.1856 | 270 | 0 | 18.1 | 270.005 | 359.961 | 359.935 |
| 4 | CP-4 | 1.668 | 3 | 1 | SH-2 | 319 | 11 | 13.3 | 319.187 | 89 | 59 | 32.8 | 89.9924 | 359.961 | 359.935 |

… (55 more rows and more columns in the original file)

**Sheet: Traverse TR-1**

| Traverse TR-1 recomputed with the grid scale applied once |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as Ridgeline (start and close on CP-5, backsight CP-6, compass rule). Only the distance scale is changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combined factor |   |   | 0.9999 |   |   |   |   |   |   | Start azimuth CP-5 to CP-6 (deg) |   |   | 10.3448 |
| Already applied in the instrument as GEOM PPM -73.8 (TS\_raw\_TR-1.txt header). Ridgeline multiplied the listed HD by it again in column I. Here the listed HD is used as the grid distance. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At | BS | FS | Mean angle (deg) | Adj angle (deg) | Azimuth (deg) | HD mean both ends (m) | Grid dist (m) | dE (m) | dN (m) | Comp. dE (m) | Comp. dN (m) | Northing (m) | Easting (m) |
| CP-5 |   |   |   |   |   |   |   |   |   |   |   | 127795 | 422931 |
| CP-5 | CP-6 | SH-1 | 103.669 | 103.669 | 114.013 | 343.757 | 343.757 | 314.005 | -139.892 | 314.004 | -139.892 | 127655 | 423245 |
| SH-1 | CP-5 | SH-2 | 239.061 | 239.061 | 173.075 | 362.25 | 362.25 | 43.6796 | -359.608 | 43.6793 | -359.607 | 127295 | 423288 |
| SH-2 | SH-1 | CP-4 | 206.261 | 206.261 | 199.335 | 359.935 | 359.935 | -119.171 | -339.634 | -119.171 | -339.634 | 126956 | 423169 |
| CP-4 | SH-2 | SH-3 | 283.642 | 283.642 | 302.977 | 375.238 | 375.238 | -314.784 | 204.241 | -314.784 | 204.242 | 127160 | 422854 |
| SH-3 | CP-4 | SH-4 | 214.798 | 214.798 | 337.775 | 350.888 | 350.888 | -132.722 | 324.818 | -132.723 | 324.819 | 127485 | 422722 |
| SH-4 | SH-3 | CP-5 | 236.206 | 236.206 | 33.9808 | 373.93 | 373.93 | 208.995 | 310.072 | 208.995 | 310.072 | 127795 | 422931 |
| CP-5 | SH-4 | CP-6 | 156.364 | 156.364 | 10.3448 |   |   |   |   |   |   |   |   |
| Sums |   |   | 1440 |   |   | 2166 | 2166 | 0.0016 | -0.0024 |   |   |   |   |
| Angular misclosure (deg, sec) |   |   | -0.0002 | -0.65 |   |   |   |   |   |   |   |   |   |
| Linear misclosure (m), ratio 1: |   |   | 0.0028 | 763000 |   |   |   |   |   |   |   |   |   |
| A loop that starts and ends on the same point closes just as well at the wrong scale, so the 1:755,000 ratio could not show this. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scale test on the CP-5 to CP-6 backsight |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line |   |   | GNSS grid distance (m) | TR-1 listed HD (m) | Ridgeline HD x CF (m) | HD - GNSS (mm) | HD x CF - GNSS (mm) |   |   |   |   |   |   |
| CP-5 to CP-6 |   |   | 772.693 | 772.693 | 772.636 | 0.6041 | -56.4516 |   |   |   |   |   |   |
| The evidence is in Ridgeline's own sheet: 'Traverse TR-1'!F28 (772.6935) matches the GNSS grid distance and I28 (772.6364) is 56 mm short. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check at CP-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CP-4 |   |   | Northing (m) | Easting (m) | dN from GNSS (mm) | dE from GNSS (mm) | Distance (mm) |   |   |   |   |   |   |
| GNSS, two sessions |   |   | 126956 | 423169 |   |   |   |   |   |   |   |   |   |
| TR-1, scale applied once |   |   | 126956 | 423169 | 2.1607 | -1.413 | 2.5817 |   |   |   |   |   |   |
| TR-1, Ridgeline (in final list) |   |   | 126956 | 423169 | 64.2733 | -18.7299 | 66.9467 |   |   |   |   |   |   |
| SH points: change from Ridgeline |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point |   |   | Northing (m) | Easting (m) | dN (mm) | dE (mm) | Distance (mm) |   |   |   |   |   |   |
| SH-1 |   |   | 127655 | 423245 | -10.4817 | 23.1832 | 25.4427 |   |   |   |   |   |   |
| SH-2 |   |   | 127295 | 423288 | -37.0745 | 26.2475 | 45.4252 |   |   |   |   |   |   |
| SH-3 |   |   | 127160 | 422854 | -46.9045 | -5.8143 | 47.2635 |   |   |   |   |   |   |
| SH-4 |   |   | 127485 | 422722 | -22.8962 | -15.5064 | 27.6529 |   |   |   |   |   |   |
| A least squares solution that also holds CP-4 moves the SH points by 1.4 mm or less, so the method of adjustment does not matter here. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field check distances for the layout crew, from the Load table coordinates |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From |   | To | Grid (US sft) | Ground (US sft) | Difference (ft) |   |   |   |   |   |   |   |   |
| CP-5 |   | CP-6 | 2535.08 | 2535.26 | 0.1872 |   |   |   |   |   |   |   |   |
| CP-5 |   | CP-4 | 2862.11 | 2862.32 | 0.2114 |   |   |   |   |   |   |   |   |
| CP-5 |   | SH-1 | 1127.81 | 1127.89 | 0.0833 |   |   |   |   |   |   |   |   |
| SH-1 |   | SH-2 | 1188.48 | 1188.57 | 0.0878 |   |   |   |   |   |   |   |   |
| SH-2 |   | CP-4 | 1180.89 | 1180.98 | 0.0872 |   |   |   |   |   |   |   |   |
| CP-4 |   | SH-3 | 1231.1 | 1231.19 | 0.0909 |   |   |   |   |   |   |   |   |
| SH-3 |   | SH-4 | 1151.21 | 1151.29 | 0.085 |   |   |   |   |   |   |   |   |
| SH-4 |   | CP-5 | 1226.8 | 1226.89 | 0.0906 |   |   |   |   |   |   |   |   |
| An instrument with no grid scale set reads the ground distance (horizontal). With the combined factor set once it reads the grid distance. If it reads the same amount short of grid, the factor is on twice. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: CP-9**

| CP-9: why position and elevation are on hold |   |   |   |
|---|---|---|---|
| Values on this sheet are evidence only. Do not load them. |   |   |   |
| Test | Value | Unit | Reading |
| GNSS ellipsoid height, adjusted | 154.605 | m | One session (309B), one antenna setup. |
| GEOID18 height, from Ridgeline | -33.136 | m |   |
| GNSS height less geoid | 187.741 | m |   |
| Elevation by spur L-2, both level errors fixed | 187.684 | m | One-way run from CP-3. |
| GNSS minus level | 56.69 | mm | Ridgeline has 52 mm against Set A ('GNSS v level'!F13). It grows once the levels are right. |
| Same, in US survey feet | 0.186 | ft | About 2 1/4 inches. |
| Largest GNSS minus level at CP-1 to CP-8 | 4.7214 | mm | CP-9 is more than ten times this. |
| Is it the geoid? Full range of GEOID18 over all 11 points | 40 | mm | No support for it. The misfit is larger than the total geoid change across the project, and CP-7 and CP-8, which sit higher, agree within 5 mm. |
| Is it the antenna height? Drop in GNSS height if 1.585 m was vertical to ARP, not slant | 53.4 | mm | Would explain most of it. But the log is ticked slant, and start, end and foot tape (5.20 ft) all agree with each other. This is a question for the operator. It is not a correction we can make. |
| Misfit left if that were so | 3.29 | mm |   |
| Is it the spur? Back runs on L-2 | 0 | runs | Cannot be ruled out. A bad turn or a wrong mark on a one-way run leaves no trace. |
| Position |   |   |   |
| Northing and easting reproduce Ridgeline's values and we found no error in them. |   |   |   |
| But all three vectors to CP-9 share the one tripod setup in session 309B. A centering error or the wrong mark would move all three together and leave the residuals clean. |   |   |   |
| That is also why the letter's small vertical residuals at CP-9 do not test it. The other eight CP points have two or more occupations. |   |   |   |
| Something about CP-9 is wrong by 57 mm and we cannot say whether it is the GNSS setup or the levels. Until we can, the position is on hold with the elevation. |   |   |   |
| What will release CP-9 |   |   |   |
| 1. GNSS: at least one new session on CP-9, fresh tripod setup at a different height, slant and vertical both measured, with at least two of HCE 12, HCE 31, CP-3, CP-5 occupied. |   |   |   |
| 2. Levels: run L-2 back from CP-9 to CP-3. Forward and back to agree within 6 sqrt(K), 6.7 mm for 1.26 km. |   |   |   |
| 3. New position within 10 mm of the session 309B position, and GNSS minus level within 10 mm. The 10 mm figures are our proposal; the contract tolerance was not in the package. |   |   |   |

**Sheet: Ridgeline list**

| Ridgeline final coordinate list, Rev 0, copied for comparison |   |   |   |   |   |
|---|---|---|---|---|---|
| Values from sheet Final coordinates of Ridgeline\_26-0417\_Reductions\_Rev0.xlsx. Superseded for loading by sheet Load table. |   |   |   |   |   |
| Point | Northing (US sft) | Easting (US sft) | Elev Set A (US sft) | Elev Set B (US sft) | Ellip. ht h (US sft) |
| CP-1 | 408469 | 1,389,035.92 | 495.256 | 495.261 | 386.486 |
| CP-2 | 410921 | 1,388,545.64 | 500.517 | 500.534 | 391.798 |
| CP-3 | 413644 | 1,389,006.46 | 502.616 | 502.646 | 393.86 |
| CP-4 | 416521 | 1,388,346.99 | 506.466 | 506.509 | 397.69 |
| CP-5 | 419274 | 1,387,564.53 | 513.37 | 513.426 | 404.681 |
| CP-6 | 421768 | 1,388,019.76 | 519.001 | 519.069 | 410.359 |
| CP-7 | 423568 | 1,385,982.86 | 672.926 | 673.008 | 564.298 |
| CP-8 | 424732 | 1,384,382.05 | 799.323 | 799.416 | 690.704 |
| CP-9 | 415050 | 1,385,212.37 | 615.773 | 615.803 | 507.231 |
| SH-1 | 418815 | 1,388,594.65 |   |   |   |
| SH-2 | 417635 | 1,388,737.94 |   |   |   |
| SH-3 | 417191 | 1,387,314.31 |   |   |   |
| SH-4 | 418257 | 1,386,878.90 |   |   |   |

## West\_Fork\_Control\_Check\_Memo.docx

[Open the file](output/West_Fork_Control_Check_Memo.docx) · Word document, 40 KB

**Queen City Water Reclamation District, Survey Section**

Memorandum

| **To**         | Dwight Stephens and Harold Hoffman, Kessler-Trumbull Joint Venture; Joan Graham, PS, Ridgeline Geomatics |
|----------------|----------------------------------------------------------------------------------------------------------|
| **Cc**         | Olivia Hart                                                                                              |
| **From**       | Survey Section                                                                                           |
| **Checked by** | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_                                                             |
| **Date**       | November 19, 2026                                                                                        |
| **Subject**    | West Fork Storage Tunnel, Contract 2026-118: what to load for primary control                            |

##### Decision

**Load the table below on Friday, in place of Ridgeline's list. CP-1 to CP-8 and SH-1 to SH-4 are good to use. CP-9 is not.**

- **Elevations: load neither Set A nor Set B.** Both carry the same two errors. With those fixed the level line closes within 0.3 mm (0.001 ft), and there is only one set of elevations.

- **CP-4: use the GNSS position, not the traverse.** The traverse had its scale correction applied twice. The same error put all four SH points 0.08 to 0.16 ft out of place, and the table corrects them.

- **CP-9: the vent shaft crew cannot use it on Monday, for position or elevation.** Two measurements of its height differ by 0.19 ft, and nothing in the package shows which is wrong.

| **Point** | **Northing** | **Easting** | **Elevation** | **Can you use it?**                 |
|-----------|--------------|-------------|---------------|-------------------------------------|
| **CP-1**  | 408468.922   | 1389035.917 | 495.261       | YES: Position and elevation         |
| **CP-2**  | 410921.170   | 1388545.635 | 500.534       | YES: Position and elevation         |
| **CP-3**  | 413643.629   | 1389006.462 | 502.632       | YES: Position and elevation         |
| **CP-4**  | 416520.703   | 1388347.052 | 506.494       | YES: Position and elevation         |
| **CP-5**  | 419273.763   | 1387564.528 | 513.412       | YES: Position and elevation         |
| **CP-6**  | 421767.632   | 1388019.757 | 519.055       | YES: Position and elevation         |
| **CP-7**  | 423567.506   | 1385982.861 | 672.951       | YES: Position and elevation         |
| **CP-8**  | 424732.363   | 1384382.050 | 799.326       | YES: Position and elevation         |
| **CP-9**  | **HOLD**     | **HOLD**    | **HOLD**      | **NO: Hold position and elevation** |
| **SH-1**  | 418814.802   | 1388594.724 | none          | YES: Position only                  |
| **SH-2**  | 417634.992   | 1388738.028 | none          | YES: Position only                  |
| **SH-3**  | 417190.793   | 1387314.293 | none          | YES: Position only                  |
| **SH-4**  | 418256.469   | 1386878.852 | none          | YES: Position only                  |

US survey feet. NAD 83(2011) epoch 2010.00, Ohio South Zone, grid; NAVD 88. Ellipsoid heights and the difference from Ridgeline at every point are in the workbook, sheet Load table.

##### Harold: what you can build from

- **CP-1 to CP-8:** line and grade.

- **SH-1 to SH-4:** line only. They have no elevations. Bring grade from CP-4 or CP-5.

- **CP-9:** nothing, not even temporary work. The unexplained difference is about 2 1/4 inches.

- **Ridgeline's list of November 13:** throw it out, and recheck anything already set from it.

- **Before the shaft layout,** have the crew measure CP-5 to CP-6. It should read 2,535.26 ft level distance with no grid factor set, or 2,535.08 ft with the factor (0.99992616) set once. If it reads 2,534.89 ft, the factor is on twice. Stop and fix it.

##### Why not Set A or Set B

Joan, cell references here and below are to your Rev 0 workbook. Ridgeline's 30.3 mm misclosure is arithmetic, not the mark and not the observing:

- **A typed reading.** Run 103, setup 12, foresight on TP12 is 1.47658 m in the raw file and 1.46758 in 'Level reduction'!I36. That adds 4.5 mm to the line, and it is why CP-2 to CP-3 was the one section that differed by 7.5 mm.

- **The collimation sign.** Your peg tests give C = +0.0447 mm/m, so long sights read high and the correction must be subtracted. 'Level summary' columns G and L add it. That is another 26.1 mm, nearly all on the hill above CP-6, where backsights and foresights are unequal. Forward and back runs still agree because both carry the same error.

Fixed, the line misses F 87 by 0.3 mm in 7.2 km, so we hold both bench marks. The levels give no sign that F 87 has moved. Set A is up to 0.054 ft low (CP-6), and Set B is up to 0.090 ft high (CP-8). As an outside check, corrected elevations at CP-1 to CP-8 agree with GNSS within 5 mm (0.016 ft).

##### Why GNSS at CP-4, and why the SH points moved

**Traverse.** The total station listing (header, GEOM PPM -73.8) already reduced the distances to grid. 'Traverse TR-1'!I7:I12 multiplies them by the combined factor again. A loop that closes on its own start cannot show a scale error, so 1:755,000 looked fine. Row 28 of that sheet does show it: the unmultiplied CP-5 to CP-6 distance matches GNSS within 1 mm, and the multiplied one is 56 mm short. With the factor applied once, the traverse meets GNSS at CP-4 within 2.6 mm instead of 67 mm.

**GNSS at CP-4.** The large residuals there were vertical only. In session 309A the log records 1.648 m as a slant, but 'GNSS antenna'!G23 treats it as vertical. The correct height is 1.5949 m, a 53 mm error in three vectors. The first-run variance factor of 3.63 was the warning, and scaling the sigmas by 1.91 hid it. Corrected, the network passes unscaled at 0.74. Northings and eastings do not change. Ellipsoid heights do, by 0.074 ft at CP-4 and 0.030 ft or less elsewhere.

##### Why CP-9 is on hold

The GNSS height (less geoid) is 57 mm above the leveled elevation. No other point is off by more than 5 mm, including CP-7 and CP-8, which sit higher. GEOID18 changes by only 40 mm across the whole project, so we do not accept the geoid as the reason. Neither measurement has a check of its own:

- **Levels.** Spur L-2 was run one way. 'Level summary'!L22 is the forward run with its sign reversed, so the flat closure is not a measurement.

- **GNSS.** CP-9 had one session and one tripod setup. All three vectors share that setup, so small residuals cannot show a centering or antenna height error. We found no error in the position, but nothing independent confirms it.

One lead: if the logged 1.585 m was really a vertical height, 53 of the 57 mm would be explained. The log says slant and the tape check agrees, so we have not applied it.

##### What happens next

| **Who**   | **What**                                                                                                                               | **When**               |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Joan      | Tell Dwight and us if you disagree with any correction above. Ask A. Larson how the CP-9 antenna was measured.                         | Friday, before loading |
| Dwight    | Load the table. Take CP-9 out of every file. Move the vent shaft crew off Monday.                                                      | Friday                 |
| Ridgeline | At CP-9, observe a new GNSS session on a fresh setup and run the L-2 levels back to CP-3. Release criteria are on workbook sheet CP-9. | Week of November 30    |
| Ridgeline | Issue stamped Rev 1 for the twelve released points, with one set of elevations. Add CP-9 when it clears.                               | Next week              |

**Limits.** This is an office check of the package. It did not include the raw satellite files, so the GNSS check starts from the exported vectors. It gave no contract tolerance, so we judged levels at 6 mm x sqrt(km). Full computations: West_Fork_Control_Check_Computations.xlsx.
