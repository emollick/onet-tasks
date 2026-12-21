# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 41-2307\_calculations.xlsx

[Open the file](output/41-2307_calculations.xlsx) · Excel workbook, 99 KB

**Sheet: Summary**

| 41-2307 Floor crossmember, aluminum, CM-28 |   |   |   |   |   |
|---|---|---|---|---|---|
| Results. Figures are linked to the sheets behind this one. |   |   |   |   |   |
| Result | 41-2307 | Limit / old | Unit | Result | Note |
| Section | IB-4-231 | 3 x 2 x .188 |   | OK | I-beam, AA std, 4 x 3 x 2.31 lb / ft, 6061-T6, ASTM B308. Lightest on the list that passes. |
| Item 1 cut length | 91 | 91.12 | in |   | 91.50 overall less two .25 end plates. Old tube was 91.12. |
| Sill movement, 1 g | 0.1218 | 0.14 | in | OK | Governs the section |
| Bending stress, 3 g, net | 12.5313 | 19.4872 | ksi | OK | At the body mount |
| Fatigue at mount holes, 1 g | 4.1771 | 6 | ksi | OK | At the body mount |
| All checks | 34 | 34 | OK of total | OK | Checks sheet |
| Welded assembly weight | 18.6852 | 49.5 | lb |   | Title block weight |
| Installed weight per crossmember | 19.1052 | 54.7 | lb |   | New with pads and tape. Old with two risers. |
| Saved per crossmember | 35.5948 |   | lb |   |   |
| Saved per bus | 391.543 | 350 | lb | OK | 11 crossmembers. Goal 350. Includes taking out 22 risers. |
| Runner-up sections |   |   |   |   |   |
| Item | lb / ft | Sill move (in) | Extra lb / bus | Passes |   |
| RT-4-2-188 | 2.481 | 0.1625 | 14.1808 | FAIL | Sill movement. |
| IB-4-279 | 2.793 | 0.1021 | 40.2068 | PASS | Passes, heavier. |
| RT-4-3-188 | 2.922 | 0.1229 | 50.9676 | PASS | Passes, heavier. |
| CA-4-174 | 1.738 | 0.175 | -47.7978 | FAIL | Flange too thin. Sill movement. Bolts cannot balance about web (4.2). |
| RT-4-2-125 | 1.69 | 0.2296 | -51.8017 | FAIL | Strength. Fatigue. Sill movement. |
| For the checker |   |   |   |   |   |
| 1. Top flange to end plate. A fillet on the outside face would hold the floor up, so that edge is a .13 bevel weld ground flush. DS-014 6.2 says fillet all around. Needs your acceptance. |   |   |   |   |   |
| 2. Mount bolts now sit within .81 of the web, over the frame outrigger. The old ones were 2.12 out. 41-9014 does not dimension the outrigger, so nut access under pad 41-2215 is not proven. |   |   |   |   |   |
| 3. Seat belt anchorage pull is not in the loads sheet or DS-014 and is not checked. |   |   |   |   |   |
| 4. Harness holes go through one .15 web instead of two .188 walls. Grommet 22-0417 needs a fit check on the thinner web. |   |   |   |   |   |
| 5. Mount hole edge distance is 1.84 dia. DS-014 5.1 allows 1.5 in extruded flanges. A full 2 dia leaves the washer only .019 off the root fillet, under the .03 hole tolerance. |   |   |   |   |   |
| 6. 41-9014 still shows 41-2207 and the riser. It needs a revision before body drop. |   |   |   |   |   |
| Prepared by: |   | Date: |   |   |   |
| Checked by: |   | Date: |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed in from the source named. Black = calculated. |   |   |   |   |   |
| Layout, body order 2270 (CM-28\_floor\_layout\_and\_loads.xlsx, Layout) |   |   |   |   |   |
| Description | Sta no. | Station (in) | Remarks | Trib. (in) | Part no. |
| Front sill | 0 | 0 | Bolts to cab bulkhead | 10 | 41-2201 |
| Stepwell crossmember, RH cut | 1 | 20 | Stays steel | 20 | 41-2210 |
| Standard crossmember | 2 | 40 |   | 20 | 41-2207 |
| Standard crossmember | 3 | 60 |   | 20 | 41-2207 |
| Standard crossmember | 4 | 80 |   | 20 | 41-2207 |
| Standard crossmember | 5 | 100 |   | 20 | 41-2207 |
| Standard crossmember | 6 | 120 |   | 21.5 | 41-2207 |
| Standard crossmember | 7 | 143 | Fwd of wheelhouse | 23 | 41-2207 |
| Wheelhouse crossmember | 8 | 166 | Stays steel | 23 | 41-2209 |
| Wheelhouse crossmember | 9 | 189 | Stays steel | 23 | 41-2209 |
| Standard crossmember | 10 | 212 | Aft of wheelhouse | 21.5 | 41-2207 |
| Standard crossmember | 11 | 232 |   | 20 | 41-2207 |
| Standard crossmember | 12 | 252 |   | 20 | 41-2207 |
| Standard crossmember | 13 | 272 |   | 20 | 41-2207 |
| Standard crossmember | 14 | 292 |   | 20 | 41-2207 |
| Lift bay crossmember | 15 | 312 | Stays steel | 20 | 41-2211 |
| Rear sill | 16 | 332 |   | 10 | 41-2202 |
| Crossmember count and tributary |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| 41-2207 stations per body | 11 | each | Counted from the layout above |   |   |
| Longest tributary length at a 41-2207 | 23 | in | Station 7, forward of wheelhouse. One part for all stations. |   |   |
| Lateral geometry, from body CL |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| Sill load point / end of crossmember | 45.75 | in | Loads sheet; 41-2207 Rev D, 91.50 overall |   |   |
| Body mount centerline | 17 | in | 41-9014 Rev B, 34.00 spread |   |   |
| Seat track | 14.5 | in | 41-9014 Rev B, 29.00 spread |   |   |
| Overhang, mount to sill | 28.75 | in |   |   |   |
| Span between mounts | 34 | in |   |   |   |
| Seat track inboard of mount | 2.5 | in |   |   |   |
| Pad face to underside of floor | 4.25 | in | 41-9014 Rev B |   |   |
| Loads, 1 g static (A. Kowalski, 08/11/2026) |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| D1 floor | 3.6 | lb/sq ft | Loads sheet |   |   |
| D3 sidewall, glass, half roof, rack | 58 | lb/ft per side | Loads sheet |   |   |
| L1 rack contents | 15 | lb/ft per side | Loads sheet |   |   |
| D4 double seat | 64 | lb | Loads sheet |   |   |
| L2 passengers on one double seat | 400 | lb | Loads sheet, 2 x 200 |   |   |
| Seat row pitch | 31 | in | Loads sheet |   |   |
| Share of seat load to sill | 0.5 |   | Loads sheet. The rest goes to the track. |   |   |
| L3 aisle crowd | 75 | lb/sq ft | Loads sheet |   |   |
| DS-014 Rev C limits |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| E | 10000000 | psi | Sec. 1 |   |   |
| Density | 0.098 | lb/cu in | Sec. 1 |   |   |
| Fty 6061, unwelded | 35 | ksi | Sec. 1, extrusion |   |   |
| Ftu 6061, unwelded | 38 | ksi | Sec. 1, extrusion |   |   |
| Allowable bending 6061 | 19.4872 | ksi | Sec. 2. Ftu / 1.95 governs. |   |   |
| Fty 6063, unwelded | 16 | ksi | Sec. 1, extrusion |   |   |
| Ftu 6063, unwelded | 22 | ksi | Sec. 1, extrusion |   |   |
| Allowable bending 6063 | 10.6667 | ksi | Sec. 2. Fty / 1.5 governs. |   |   |
| Fty 6061, within 1.0 in of a weld | 15 | ksi | Sec. 1 |   |   |
| Ftu 6061, within 1.0 in of a weld | 24 | ksi | Sec. 1 |   |   |
| Allowable bending at a weld | 10 | ksi | Sec. 2 |   |   |
| Strength load factor | 3 | x 1 g | Sec. 2 |   |   |
| Uplift load factor | 1.5 | x 1 g reaction | Sec. 2 |   |   |
| Sill point movement limit | 0.14 | in | Sec. 2, 1 g, gross section |   |   |

… (32 more rows in the original file)

**Sheet: Loads**

| Loads on one crossmember, 1 g static |   |   |   |   |
|---|---|---|---|---|
| At the longest tributary length. Same left and right. Self weight is for the section picked. |   |   |   |   |
| Item | LC1 full coach | LC2 boarding | Unit | How it was figured |
| D1 floor, spread | 0.575 | 0.575 | lb/in | 3.6 psf x tributary |
| D2 self weight, spread | 0.1926 | 0.1926 | lb/in | Section picked |
| D3 sidewall etc., at sill | 111.167 | 111.167 | lb | Each side |
| L1 rack contents, at sill | 28.75 | 0 | lb | Each side. LC1 only. |
| D4 seat, at sill | 23.7419 | 23.7419 | lb | Per row x tributary / 31, half to sill |
| L2 passengers, at sill | 148.387 | 0 | lb | Same split as seat. LC1 only. |
| D4 seat, at track | 23.7419 | 23.7419 | lb | Other half |
| L2 passengers, at track | 148.387 | 0 | lb | LC1 only |
| L3 aisle crowd, between tracks | 0 | 11.9792 | lb/in | LC2 only |
| Totals used in the beam |   |   |   |   |
| w, spread over full length | 0.7676 | 0.7676 | lb/in | D1 + D2 |
| Ps, point load at each sill | 312.046 | 134.909 | lb | D3 + L1 + D4 + L2 |
| Pt, point load at each seat track | 172.129 | 23.7419 | lb | D4 + L2 |
| wc, between seat tracks | 0 | 11.9792 | lb/in | L3 |
| Beam results, 1 g. Two simple supports at the mounts, both ends overhanging (DS-014 Sec. 2). |   |   |   |   |
| Reaction at each mount | 519.292 | 367.465 | lb | Sum of one side |
| Moment at mount (top flange in tension) | 9288.54 | 4195.85 | lb-in | Ps a + w a^2 / 2 |
| Moment at body CL (top flange in tension) | 8747.3 | 2332.02 | lb-in | Same sign in both cases: the bottom flange stays in compression all the way across |
| Slope at mount x EI | 149871 | 50124.9 | lb-in2 | Mount moment, less relief from loads between the mounts |
| Sill movement x EI | 6,846,115.24 | 2,575,283.79 | lb-in3 | Overhang bending + mount slope x a |
| Sill point movement relative to mounts | 0.1218 | 0.0458 | in | Section picked, gross I |
| Same, by step integration (Beam sheet) | 0.1218 | 0.0458 | in | Independent check of the line above |
| LC1 governs the mount moment, the sill movement and the mount reaction. LC2 is carried through to show it does not. |   |   |   |   |

**Sheet: Sections**

| Section study: every beam shape on the Magic City list, 08/03/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Angles and flat bar left out: single angles and bars are not floor beams at this span. LC1, longest tributary. Self weight is each section's own. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Shape | Alloy | d (in) | b (in) | tf (in) | tw (in) | lb / ft | Area (sq in) | Area vs list wt | Ix (in4) | Iy (in4) | Outstand or flat / t | Web h / t | 34.00 / ry | S net at mount (in3) |
| IB-3-164 | I-beam, AA std | 6061-T6 | 3 | 2.5 | 0.2 | 0.13 | 1.637 | 1.3917 | -0.0003 | 2.2369 | 0.5221 | 5.925 | 20 | 55.5098 | 1.1134 |
| IB-3-203 | I-beam, AA std | 6061-T6 | 3 | 2.5 | 0.26 | 0.15 | 2.03 | 1.7256 | -0.0003 | 2.7133 | 0.6787 | 4.5192 | 16.5333 | 54.2146 | 1.3369 |
| IB-4-231 | I-beam, AA std | 6061-T6 | 4 | 3 | 0.23 | 0.15 | 2.311 | 1.9647 | -0.0002 | 5.6218 | 1.0369 | 6.1957 | 23.6 | 46.8005 | 2.2237 |
| IB-4-279 | I-beam, AA std | 6061-T6 | 4 | 3 | 0.29 | 0.17 | 2.793 | 2.375 | 0 | 6.7132 | 1.3075 | 4.8793 | 20.1176 | 45.8248 | 2.6369 |
| IB-5-370 | I-beam, AA std | 6061-T6 | 5 | 3.5 | 0.32 | 0.19 | 3.7 | 3.1221 | -0.0077 | 13.8389 | 2.2904 | 5.1719 | 22.9474 | 39.6959 | 4.5291 |
| IB-6-403 | I-beam, AA std | 6061-T6 | 6 | 4 | 0.29 | 0.19 | 4.03 | 3.4271 | 0.0001 | 21.9875 | 3.0985 | 6.569 | 28.5263 | 35.7575 | 6.2059 |
| CA-3-114 | Channel, AA std | 6061-T6 | 3 | 1.75 | 0.17 | 0.13 | 1.135 | 0.9676 | 0.0026 | 1.4403 | 0.2998 | 9.5294 | 20.4615 | 61.0805 | 0.8027 |
| CA-3-160 | Channel, AA std | 6061-T6 | 3 | 1.75 | 0.26 | 0.17 | 1.597 | 1.3584 | 0.0003 | 1.9669 | 0.4173 | 6.0769 | 14.5882 | 61.3474 | 1.0842 |
| CA-4-174 | Channel, AA std | 6061-T6 | 4 | 2 | 0.23 | 0.15 | 1.738 | 1.4778 | -0 | 3.9064 | 0.6012 | 8.0435 | 23.6 | 53.3066 | 1.6698 |
| CA-5-221 | Channel, AA std | 6061-T6 | 5 | 2.25 | 0.26 | 0.15 | 2.212 | 1.8688 | -0.0064 | 7.8303 | 0.973 | 8.0769 | 29.8667 | 47.1191 | 2.7258 |
| CA-6-283 | Channel, AA std | 6061-T6 | 6 | 2.5 | 0.29 | 0.17 | 2.834 | 2.41 | 0.0001 | 14.3547 | 1.534 | 8.0345 | 31.8824 | 42.6163 | 4.241 |
| CS-3-142 | Channel, Am. std (C) | 6061-T6 | 3 | 1.41 | 0.273 | 0.17 | 1.42 | 1.187 | -0.0169 | 1.6454 | 0.2326 | 4.5421 | 14.4353 | 76.8153 | 0.8641 |
| CS-4-185 | Channel, Am. std (C) | 6061-T6 | 4 | 1.58 | 0.296 | 0.18 | 1.85 | 1.5488 | -0.0155 | 3.8088 | 0.3778 | 4.7297 | 18.9333 | 68.8431 | 1.5591 |
| CS-4-216 | Channel, Am. std (C) | 6061-T6 | 4 | 1.647 | 0.296 | 0.247 | 2.16 | 1.8168 | -0.0109 | 4.1661 | 0.446 | 4.7297 | 13.7976 | 68.6188 | 1.7473 |
| CS-5-232 | Channel, Am. std (C) | 6061-T6 | 5 | 1.75 | 0.32 | 0.19 | 2.32 | 1.9484 | -0.0124 | 7.4545 | 0.578 | 4.875 | 22.9474 | 62.4222 | 2.5087 |
| RT-2-1-125A | Rect tube | 6063-T52 | 2 | 1 | 0.125 | 0.125 | 0.808 | 0.6875 | 0.0006 | 0.3317 | 0.1051 | 6 | 14 | 86.941 | 0.2424 |
| SQ-2-2-125 | Square tube | 6061-T6 | 2 | 2 | 0.125 | 0.125 | 1.103 | 0.9375 | -0.0005 | 0.5518 | 0.5518 | 14 | 14 | 44.319 | 0.4624 |
| SQ-2-2-250 | Square tube | 6061-T6 | 2 | 2 | 0.25 | 0.25 | 2.058 | 1.75 | 0 | 0.9115 | 0.9115 | 6 | 6 | 47.1118 | 0.755 |
| RT-3-1.5-125A | Rect tube | 6063-T52 | 3 | 1.5 | 0.125 | 0.125 | 1.249 | 1.0625 | 0.0004 | 1.2087 | 0.3962 | 10 | 22 | 55.6812 | 0.6659 |
| RT-3-2-125 | Rect tube | 6061-T6 | 3 | 2 | 0.125 | 0.125 | 1.396 | 1.1875 | 0.0004 | 1.4671 | 0.7718 | 14 | 22 | 42.1736 | 0.8382 |
| RT-3-2-188 | Rect tube | 6061-T6 | 3 | 2 | 0.1875 | 0.1875 | 2.04 | 1.7344 | -0.0002 | 2.0506 | 1.0613 | 8.6667 | 14 | 43.4633 | 1.166 |
| RT-3-2-250 | Rect tube | 6061-T6 | 3 | 2 | 0.25 | 0.25 | 2.646 | 2.25 | 0 | 2.5469 | 1.2969 | 6 | 10 | 44.7838 | 1.4413 |
| SQ-3-3-125 | Square tube | 6061-T6 | 3 | 3 | 0.125 | 0.125 | 1.69 | 1.4375 | 0.0003 | 1.984 | 1.984 | 22 | 22 | 28.9405 | 1.1828 |
| SQ-3-3-250 | Square tube | 6061-T6 | 3 | 3 | 0.25 | 0.25 | 3.234 | 2.75 | 0 | 3.4948 | 3.4948 | 10 | 10 | 30.1602 | 2.0733 |
| RT-4-1.75-125A | Rect tube | 6063-T52 | 4 | 1.75 | 0.125 | 0.125 | 1.617 | 1.375 | 0 | 2.7415 | 0.7318 | 12 | 30 | 46.6061 | 1.1802 |
| RT-4-2-125 | Rect tube | 6061-T6 | 4 | 2 | 0.125 | 0.125 | 1.69 | 1.4375 | 0.0003 | 2.9762 | 0.9919 | 14 | 30 | 40.9315 | 1.2975 |
| RT-4-2-188 | Rect tube | 6061-T6 | 4 | 2 | 0.1875 | 0.1875 | 2.481 | 2.1094 | -0.0002 | 4.2161 | 1.3704 | 8.6667 | 19.3333 | 42.1821 | 1.8312 |
| RT-4-2-250 | Rect tube | 6061-T6 | 4 | 2 | 0.25 | 0.25 | 3.234 | 2.75 | 0 | 5.3073 | 1.6823 | 6 | 14 | 43.4705 | 2.2963 |
| RT-4-3-188 | Rect tube | 6061-T6 | 4 | 3 | 0.1875 | 0.1875 | 2.922 | 2.4844 | -0.0001 | 5.5799 | 3.5359 | 14 | 19.3333 | 28.4993 | 2.5131 |
| SQ-4-4-250 | Square tube | 6061-T6 | 4 | 4 | 0.25 | 0.25 | 4.41 | 3.75 | 0 | 8.8281 | 8.8281 | 14 | 14 | 22.1595 | 4.0567 |
| RT-5-2-125A | Rect tube | 6063-T52 | 5 | 2 | 0.125 | 0.125 | 1.984 | 1.6875 | 0.0003 | 5.2041 | 1.2119 | 14 | 38 | 40.1204 | 1.8404 |
| RT-6-2-188 | Rect tube | 6061-T6 | 6 | 2 | 0.1875 | 0.1875 | 3.363 | 2.8594 | -0.0001 | 11.8987 | 1.9886 | 8.6667 | 30 | 40.7701 | 3.5374 |
| Area includes root fillets on AA std shapes (R .25, .30 on 6 in). Area vs list wt compares area x density with the supplier weight; within 2 % on every row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net section at the mount: two .406 holes in the bottom flange of an I-beam, one in a channel, one through both walls of a tube. Tubes would also need crush sleeves (DS-014 4.2), not counted in weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compression flange is the bottom one, unbraced for 34.00 between mounts. Outstand for an I-beam is taken from the web face. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A red buckling ratio means "reduce per the Aluminum Design Manual", not automatic rejection. None was reduced: every section with a red ratio also fails height, sill movement or bolting. RT-5-2-125A and the 5 and 6 in shapes are ruled out on height alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A 3 in section cannot work even with a riser. The stiffest on the list, SQ-3-3-250, moves more than the 0.140 in limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Beam**

| Beam check by step integration, half beam from body CL |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Independent of the formulas on Loads. 0.25 in steps, trapezoid rule, deflection set to zero at the mount. Moment positive = top flange in tension. |   |   |   |   |   |   |   |   |
| x from CL (in) | M LC1 (lb-in) | M LC2 (lb-in) | Slope LC1 x1000 | Slope LC2 x1000 | Drop LC1 (in) | Drop LC2 (in) | Running sum LC1 | Running sum LC2 |
| 0 | 8747.3 | 2332.02 | 0 | 0 | -0.0225 | -0.0068 | 0 | 0 |
| 0.25 | 8747.33 | 2332.42 | 0.0389 | 0.0104 | -0.0225 | -0.0068 | 0 | 0 |
| 0.5 | 8747.4 | 2333.62 | 0.0778 | 0.0207 | -0.0225 | -0.0068 | 0 | 0 |
| 0.75 | 8747.52 | 2335.61 | 0.1167 | 0.0311 | -0.0225 | -0.0068 | 0 | 0 |
| 1 | 8747.69 | 2338.4 | 0.1556 | 0.0415 | -0.0225 | -0.0068 | 0.0001 | 0 |
| 1.25 | 8747.9 | 2341.98 | 0.1945 | 0.0519 | -0.0224 | -0.0068 | 0.0001 | 0 |
| 1.5 | 8748.17 | 2346.36 | 0.2334 | 0.0624 | -0.0224 | -0.0067 | 0.0002 | 0 |
| 1.75 | 8748.48 | 2351.54 | 0.2723 | 0.0728 | -0.0223 | -0.0067 | 0.0002 | 0.0001 |
| 2 | 8748.84 | 2357.52 | 0.3112 | 0.0833 | -0.0222 | -0.0067 | 0.0003 | 0.0001 |
| 2.25 | 8749.25 | 2364.29 | 0.3501 | 0.0938 | -0.0221 | -0.0067 | 0.0004 | 0.0001 |
| 2.5 | 8749.7 | 2371.86 | 0.389 | 0.1043 | -0.0221 | -0.0067 | 0.0005 | 0.0001 |
| 2.75 | 8750.21 | 2380.22 | 0.4279 | 0.1149 | -0.022 | -0.0066 | 0.0006 | 0.0002 |
| 3 | 8750.76 | 2389.39 | 0.4668 | 0.1255 | -0.0218 | -0.0066 | 0.0007 | 0.0002 |
| 3.25 | 8751.36 | 2399.34 | 0.5058 | 0.1361 | -0.0217 | -0.0066 | 0.0008 | 0.0002 |
| 3.5 | 8752 | 2410.1 | 0.5447 | 0.1468 | -0.0216 | -0.0065 | 0.001 | 0.0003 |
| 3.75 | 8752.7 | 2421.65 | 0.5836 | 0.1576 | -0.0214 | -0.0065 | 0.0011 | 0.0003 |
| 4 | 8753.44 | 2434 | 0.6225 | 0.1684 | -0.0213 | -0.0064 | 0.0012 | 0.0003 |
| 4.25 | 8754.24 | 2447.14 | 0.6615 | 0.1792 | -0.0211 | -0.0064 | 0.0014 | 0.0004 |
| 4.5 | 8755.08 | 2461.09 | 0.7004 | 0.1901 | -0.021 | -0.0064 | 0.0016 | 0.0004 |
| 4.75 | 8755.96 | 2475.82 | 0.7393 | 0.2011 | -0.0208 | -0.0063 | 0.0018 | 0.0005 |
| 5 | 8756.9 | 2491.36 | 0.7783 | 0.2121 | -0.0206 | -0.0063 | 0.0019 | 0.0005 |
| 5.25 | 8757.88 | 2507.69 | 0.8172 | 0.2233 | -0.0204 | -0.0062 | 0.0021 | 0.0006 |
| 5.5 | 8758.91 | 2524.82 | 0.8562 | 0.2344 | -0.0202 | -0.0061 | 0.0024 | 0.0006 |
| 5.75 | 8759.99 | 2542.74 | 0.8951 | 0.2457 | -0.02 | -0.0061 | 0.0026 | 0.0007 |
| 6 | 8761.12 | 2561.47 | 0.9341 | 0.2571 | -0.0197 | -0.006 | 0.0028 | 0.0008 |
| 6.25 | 8762.3 | 2580.98 | 0.973 | 0.2685 | -0.0195 | -0.006 | 0.003 | 0.0008 |
| 6.5 | 8763.52 | 2601.3 | 1.012 | 0.28 | -0.0193 | -0.0059 | 0.0033 | 0.0009 |
| 6.75 | 8764.79 | 2622.41 | 1.051 | 0.2916 | -0.019 | -0.0058 | 0.0035 | 0.001 |
| 7 | 8766.11 | 2644.32 | 1.09 | 0.3033 | -0.0187 | -0.0057 | 0.0038 | 0.001 |
| 7.25 | 8767.48 | 2667.03 | 1.1289 | 0.3152 | -0.0184 | -0.0057 | 0.0041 | 0.0011 |
| 7.5 | 8768.89 | 2690.53 | 1.1679 | 0.3271 | -0.0182 | -0.0056 | 0.0044 | 0.0012 |
| 7.75 | 8770.35 | 2714.83 | 1.2069 | 0.3391 | -0.0179 | -0.0055 | 0.0047 | 0.0013 |
| 8 | 8771.87 | 2739.92 | 1.2459 | 0.3512 | -0.0176 | -0.0054 | 0.005 | 0.0014 |
| 8.25 | 8773.43 | 2765.81 | 1.2849 | 0.3635 | -0.0172 | -0.0053 | 0.0053 | 0.0015 |
| 8.5 | 8775.03 | 2792.5 | 1.324 | 0.3758 | -0.0169 | -0.0052 | 0.0056 | 0.0015 |
| 8.75 | 8776.69 | 2819.99 | 1.363 | 0.3883 | -0.0166 | -0.0051 | 0.006 | 0.0016 |
| 9 | 8778.39 | 2848.27 | 1.402 | 0.4009 | -0.0162 | -0.005 | 0.0063 | 0.0017 |
| 9.25 | 8780.14 | 2877.35 | 1.4411 | 0.4136 | -0.0159 | -0.0049 | 0.0067 | 0.0018 |
| 9.5 | 8781.94 | 2907.22 | 1.4801 | 0.4265 | -0.0155 | -0.0048 | 0.007 | 0.0019 |
| 9.75 | 8783.79 | 2937.89 | 1.5192 | 0.4395 | -0.0151 | -0.0047 | 0.0074 | 0.0021 |
| 10 | 8785.68 | 2969.36 | 1.5582 | 0.4526 | -0.0148 | -0.0046 | 0.0078 | 0.0022 |
| 10.25 | 8787.63 | 3001.63 | 1.5973 | 0.4659 | -0.0144 | -0.0045 | 0.0082 | 0.0023 |
| 10.5 | 8789.62 | 3034.69 | 1.6364 | 0.4793 | -0.014 | -0.0044 | 0.0086 | 0.0024 |
| 10.75 | 8791.66 | 3068.55 | 1.6755 | 0.4929 | -0.0135 | -0.0043 | 0.009 | 0.0025 |
| 11 | 8793.74 | 3103.2 | 1.7146 | 0.5066 | -0.0131 | -0.0041 | 0.0094 | 0.0026 |
| 11.25 | 8795.88 | 3138.66 | 1.7537 | 0.5205 | -0.0127 | -0.004 | 0.0099 | 0.0028 |
| 11.5 | 8798.06 | 3174.9 | 1.7928 | 0.5345 | -0.0122 | -0.0039 | 0.0103 | 0.0029 |
| 11.75 | 8800.29 | 3211.95 | 1.8319 | 0.5487 | -0.0118 | -0.0037 | 0.0108 | 0.003 |
| 12 | 8802.57 | 3249.79 | 1.8711 | 0.5631 | -0.0113 | -0.0036 | 0.0112 | 0.0032 |
| 12.25 | 8804.9 | 3288.43 | 1.9102 | 0.5776 | -0.0109 | -0.0035 | 0.0117 | 0.0033 |
| 12.5 | 8807.27 | 3327.86 | 1.9494 | 0.5923 | -0.0104 | -0.0033 | 0.0122 | 0.0035 |
| 12.75 | 8809.69 | 3368.1 | 1.9886 | 0.6072 | -0.0099 | -0.0032 | 0.0127 | 0.0036 |
| 13 | 8812.16 | 3409.13 | 2.0277 | 0.6223 | -0.0094 | -0.003 | 0.0132 | 0.0038 |
| 13.25 | 8814.68 | 3450.95 | 2.0669 | 0.6376 | -0.0089 | -0.0029 | 0.0137 | 0.0039 |
| 13.5 | 8817.25 | 3493.57 | 2.1061 | 0.653 | -0.0083 | -0.0027 | 0.0142 | 0.0041 |
| 13.75 | 8819.86 | 3536.99 | 2.1454 | 0.6686 | -0.0078 | -0.0025 | 0.0147 | 0.0043 |
| 14 | 8822.53 | 3581.21 | 2.1846 | 0.6845 | -0.0073 | -0.0024 | 0.0153 | 0.0044 |

… (127 more rows in the original file)

(2 charts on this sheet)

**Sheet: Checks**

| Checks on the section picked |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each limit is from DS-014 Rev C unless noted. |   |   |   |   |   |   |
| Section properties |   |   |   |   |   |   |
| Section | IB-4-231 |   |   |   |   |   |
| Depth d (in) | 4 |   |   |   |   |   |
| Flange width b (in) | 3 |   |   |   |   |   |
| Flange tf (in) | 0.23 |   |   |   |   |   |
| Web tw (in) | 0.15 |   |   |   |   |   |
| Weight (lb / ft) | 2.311 |   |   |   |   |   |
| Area (sq in) | 1.9647 |   |   |   |   |   |
| Ix gross (in4) | 5.6218 |   |   |   |   |   |
| Root fillet R (in) | 0.25 |   |   |   |   |   |
| S gross (in3) | 2.8109 |   |   |   |   |   |
| S net, two .406 holes in bottom flange (in3) | 2.2237 |   |   |   |   |   |
| S net, one .344 hole in top flange (in3) | 2.5631 |   |   |   |   |   |
| Check | Value | Limit | Unit | Ratio | Result | Basis |
| Bending and stiffness |   |   |   |   |   |   |
| Bending at mount, 3 g, net section | 12.5313 | 19.4872 | ksi | 0.6431 | OK | Sec. 2. Full mount moment used at the holes, though they sit .75 to each side. |
| Fatigue at mount holes, 1 g, net section | 4.1771 | 6 | ksi | 0.6962 | OK | Sec. 2 |
| Fatigue at seat track hole, 1 g, net section | 3.624 | 6 | ksi | 0.604 | OK | Sec. 2. Mount moment used, a little high for x = 14.50. |
| Sill point movement, 1 g, gross section | 0.1218 | 0.14 | in | 0.8698 | OK | Sec. 2. This one picks the section. |
| Same, with web shear flexibility added | 0.1257 | 0.14 | in | 0.8979 | OK | Not required by DS-014. G = 3,800 ksi, handbook value. |
| Web shear at mount, 3 g | 1.6706 | 13.4715 | ksi | 0.124 | OK | Shear yield Fty / 1.732, with the 1.5 factor |
| Buckling, so the full limits may be used |   |   |   |   |   |   |
| Flange outstand / tf | 6.1957 | 6.7 |   | 0.9247 | OK | Sec. 3, from web face |
| Web clear height / tw | 23.6 | 33 |   | 0.7152 | OK | Sec. 3 |
| Bottom flange unbraced, 34.00 / ry | 46.8005 | 60 |   | 0.78 | OK | Sec. 3. Mount to mount. Overhang is 28.75, shorter. |
| Fit |   |   |   |   |   |   |
| Section + pad 26-0311 | 4.25 | 4.25 | in | 1 | OK | 41-9014 Rev B, pad face to floor. Exactly fills the 4.25. No riser. |
| Lowest point of end plate below floor | 4.19 | 4.25 | in | 0.9859 | OK | 41-9014 Rev B keep-out line |
| Overall length + tape 26-0325 each end | 91.624 | 91.625 | in | 1 | OK | 41-9014 Rev B, sill to sill 91.62. Tape fills the .06 gap. |
| Nut washer edge, outer mount bolt, from body CL | 18.156 | 18.3 | in | 0.9921 | OK | Clear of frame rail web. Rail position scaled off 41-9014, not dimensioned. |
| Mount bolts, 4 x 3/8 each side, uplift |   |   |   |   |   |   |
| Tension per bolt | 194.734 | 4100 | lb | 0.0475 | OK | Sec. 2 and 5.4 |
| Tension per bolt, doubled for prying | 389.469 | 4100 | lb | 0.095 | OK | Upper bound on prying |
| Bottom flange bending at web face | 11.0435 | 19.4872 | ksi | 0.5667 | OK | Cantilever strip, width = 2 x arm, not over bolt spacing |
| Sill joint and weld |   |   |   |   |   |   |
| Shear per sill bolt, 3 g | 234.034 | 2400 | lb | 0.0975 | OK | Sec. 5.4 |
| Fillet throat shear, 3 g, web fillets only | 1.6752 | 6.5 | ksi | 0.2577 | OK | Sec. 6.1. Flange welds ignored. |
| Bending at weld toe, 1 g | 0.0422 | 1.8 | ksi | 0.0234 | OK | Sec. 2 |
| Bending 1.0 in from weld, 3 g, welded properties | 0.4604 | 10 | ksi | 0.046 | OK | Sec. 1 and 2 |
| Fillet leg, minimum | 0.13 | 0.13 | in | 1 | OK | Sec. 6.1 |
| Fillet leg, not over web thickness | 0.13 | 0.15 | in | 0.8667 | OK | Sec. 6.1 |
| End plate thickness, minimum | 0.25 | 0.25 | in | 1 | OK | Sec. 6.2 |
| Weld to body mount CL | 28.37 | 6 | in | 0.2115 | OK | Sec. 4.1 |
| Holes |   |   |   |   |   |   |
| Mount hole edge distance in flange | 0.69 | 0.5625 | in | 0.8152 | OK | Sec. 5.1, 1.5 dia allowed in extruded flange. 1.84 dia as drawn. |
| Mount hole spacing | 1.5 | 1.125 | in | 0.75 | OK | Sec. 5.1 |
| Mount washer clear of root fillet | 0.079 | 0.03 | in | 0.3797 | OK | Sec. 5.2. Limit is the .03 hole location tolerance. A 1.50 gauge leaves only .019. |
| Track hole edge distance | 0.69 | 0.625 | in | 0.9058 | OK | Sec. 5.1 |
| Track washer clear of root fillet | 0.141 | 0.03 | in | 0.2128 | OK | Sec. 5.2 |
| Harness hole dia / depth | 0.375 | 0.5 |   | 0.75 | OK | Sec. 5.3 |
| Harness hole center inside middle two thirds | 1.5 | 0.6667 | in | 0.4444 | OK | Sec. 5.3 |
| Harness hole to mount CL | 9 | 4 | in | 0.4444 | OK | Sec. 5.3 |
| End plate hole edge distance, top and sides | 0.75 | 0.75 | in | 1 | OK | Sec. 5.1. Same pattern as steel. |
| Sill bolt washer clear of flange weld | 0.214 | 0.03 | in | 0.1402 | OK | Sec. 5.2 |
| Seat load comes down through the track and plywood onto the whole flange width, so the track bolt offset does not twist the beam. |   |   |   |   |   |   |
| Seat belt anchorage pull is not in the loads sheet or DS-014, so it is not checked here. The track joint changes from a steel rivet nut to a through bolt. |   |   |   |   |   |   |
| Fore-aft and lateral body loads go through shear plates 41-2230 (41-9014 note 4), not these bolts. |   |   |   |   |   |   |

**Sheet: Weight**

| Weight and metal |   |   |   |   |   |
|---|---|---|---|---|---|
| Mount and sill bolts are left out of both totals. |   |   |   |   |   |
| 41-2307 welded assembly |   |   |   |   |   |
| Part | Qty | Weight each (lb) | Total (lb) |   | Basis |
| Item 1 I-beam, before holes | 1 | 17.5251 | 17.5251 |   | Supplier lb / ft x cut length |
| Item 2 end plates, before holes | 2 | 0.6159 | 1.2319 |   | .25 x 4.19 x 6.00 |
| Less holes | 1 | -0.1049 | -0.1049 |   | 8 mount, 2 track, 2 harness, 8 end plate |
| Weld metal | 2 | 0.0166 | 0.0331 |   | Approximate |
| 41-2307 welded assembly |   |   | 18.6852 |   | Goes in the title block |
| Installed weight, per crossmember |   |   |   |   |   |
| Part | Qty | Weight each (lb) | Total (lb) |   | Basis |
| 41-2207 steel crossmember | 1 | 49.5 | 49.5 |   | Weights sheet; title block of 41-2207 Rev D |
| 41-2212 riser, steel | 2 | 2.6 | 5.2 |   | Weights sheet |
| Steel, installed |   |   | 54.7 |   |   |
| 41-2307 welded assembly | 1 | 18.6852 | 18.6852 |   | Above |
| Pad 26-0311 | 2 | 0.2 | 0.4 |   | DS-014 Sec. 7 |
| Tape 26-0325, 6.00 long each end | 2 | 0.01 | 0.02 |   | DS-014 Sec. 7, .02 lb / ft |
| Aluminum, installed |   |   | 19.1052 |   |   |
| Saved per crossmember |   |   | 35.5948 |   |   |
| Crossmembers per bus | 11 |   |   |   | Layout |
| Saved per bus |   |   | 391.543 |   |   |
| Promised to sales |   |   | 350 |   | D. Turner, 08/18/2026 |
| Margin over promise |   |   | 41.5428 |   |   |
| Saved per bus if the risers had stayed |   |   | 334.343 |   | For reference. The crossmember alone would miss the 350. |
| Metal for one bus |   |   |   |   |   |
| Stock item | Cut length (in) | Pieces needed | Stock length (in) | Pieces / stick | Sticks |
| IB-4-231  (6061-T6, ASTM B308) | 91 | 11 | 300 | 3 | 4 |
| FB-250-6  (6061-T6, ASTM B221) | 4.19 | 22 | 144 | 33 | 1 |
| Saw kerf allowed (in) | 0.125 |   |   |   |   |
| Stock item | \$ / ft | On hand (pcs) | Cost per bus |   | Basis |
| IB-4-231 | 10.74 | 46 | 1074 |   | Full sticks. Saw cutting extra. Prices good 30 days from 08/03/2026. |
| FB-250-6 | 6.95 | 19 | 83.4 |   | 6 in bar, cut to 4.19: bar width is the 6.00 side of the plate. |
| Metal per bus |   |   | 1157.4 |   |   |
| One bus only. Multiply by the bus count for the bid; no order quantity was given. |   |   |   |   |   |

## 41-2307\_RevA\_crossmember\_aluminum.dxf

[Open the file](output/41-2307_RevA_crossmember_aluminum.dxf) · CAD drawing (DXF), 117 KB

```
Drawing with 115 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, TITLE, PHANTOM, HATCH, VPORT
Text in the drawing:
```

## 41-2307\_RevA\_crossmember\_aluminum.pdf

[Open the file](output/41-2307_RevA_crossmember_aluminum.pdf) · PDF, 424 KB

```
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.06     .XXX  ±.010
HOLE LOCATION ±.03     ANGLES ±1°
BREAK SHARP EDGES .02 MAX
THIRD ANGLE PROJECTION
NAME
DATE
DRAWN
L. CASTRO
CHECKED
APPROVED
PRYOR CREEK COACH
BILLINGS, MONTANA
TITLE
CROSSMEMBER, FLOOR, STA
CM-28 BODY (ALUMINUM)
SIZE
B
DWG NO.
41-2307
REV
A
SCALE
NOTED
EST. WEIGHT
18.7 LB
SHEET
1 OF 1
REV
DESCRIPTION
DATE
BY / ECN
A
NEW PART. REPLACES 41-2207 (STEEL)
TOP VIEW   SCALE 1:8
2X .344 DIA THRU TOP FLANGE, FWD OF WEB (SEAT TRACK)
8X .406 DIA THRU
BOTTOM FLANGE
FWD
B
FRONT ELEVATION (LOOKING AFT)   SCALE 1:8
2X 1.50 DIA THRU WEB.
GROMMET 22-0417 AT ASSY
A
A
1
2
3
C
D
4X .406 DIA THRU
TOP EDGE FLUSH WITH BEAM
END PLATE (ITEM 2)   SCALE 1:2
FLOOR
3
PAD 41-2215 (REF)
FWD
SECTION A-A AT BODY MOUNT   SCALE 1:2
BODY MOUNT CL
SEAT TRACK CL
ABOUT MOUNT CL
DETAIL B   SCALE 1:2   OPPOSITE SIDE SAME, MIRRORED
.13
G
.13
DETAIL C   SCALE 2:1
GRIND TOP FLUSH, FULL FLANGE WIDTH
.13
.13
DETAIL D   SCALE 2:1
SAME FILLET ON WEB AND FLANGE EDGES
ITEM
QTY
DESCRIPTION
MATERIAL
1
1
I-BEAM, AA STD, 4 X 3 X 2.31 LB/FT X 91.00 LG. STOCK IB-4-231
6061-T6, ASTM B308
2
2
END PLATE, .25 X 4.19 X 6.00. CUT FROM STOCK FB-250-6
6061-T6, ASTM B221
3
2
PAD, .250 X 4.00 X 6.00, P/N 26-0311. 4.00 LATERAL
UHMW, BLACK
4
2
TAPE, .062 X 4.00 X 6.00 LG, P/N 26-0325. END PLATE TO SILL
EPDM, ADH ONE SIDE
5
32
FLANGED BUSHING, P/N 26-0340. 3/8 BOLTS AT MOUNTS AND SILLS
NYLON
NOTES:
1. WELD PER AWS D1.2, GMAW, ER5356 FILLER. SEE DETAILS C AND D.
2. NO WELD WITHIN 6.0 OF A BODY MOUNT CL. NO HOLES OTHER THAN SHOWN.
3. NOTHING ABOVE THE TOP FLANGE: NO WELD BEAD, SPATTER OR END PLATE EDGE. FLOOR SITS ON IT.
4. MILL FINISH. DO NOT E-COAT.
5. ITEMS 3, 4 AND 5 GO ON AT BODY DROP. ITEM 5 UNDER HEAD AND NUT OF EVERY 3/8 BOLT.
6. BODY MOUNTS: 4X 3/8-16 GR 8 BOLTS EACH SIDE, ZINC FLAKE, STRAIGHT THRU BOTTOM FLANGE.
    DRILL PAD 41-2215 AND ITEM 3 TO MATCH. RISER 41-2212 IS NOT USED.
7. SILL JOINTS: 4X 3/8-16 GR 8 EACH END, ZINC FLAKE. MATCH-DRILL SILL FROM END PLATE.
8. SEAT TRACK: 5/16-18 THRU BOLT AND LOCK NUT. NO RIVET NUTS.
9. REPLACES 41-2207. 11 PER CM-28 BODY, STATIONS 2 THRU 7 AND 10 THRU 14.
    SEE 41-9014 FOR INSTALLATION.
10. CALCULATED WEIGHT 18.7 LB WELDED. ITEMS 3 AND 4 ADD .4 LB.
```
