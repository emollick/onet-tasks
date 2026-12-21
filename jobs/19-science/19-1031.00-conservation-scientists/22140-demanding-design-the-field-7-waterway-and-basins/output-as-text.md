# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Field7\_Design\_Computations.xlsx

[Open the file](output/Field7_Design_Computations.xlsx) · Excel workbook, 635 KB

**Sheet: 1 Summary**

| Field 7 gully control, Ash Creek Farm: design computations |   |   |   |   |
|---|---|---|---|---|
| WO 118264. Design standard LRM-07 Ch. 7 Rev 6. Elevations NAVD 88, ft. Station 0+00 is top of bank of Larkin Drain; east is right going up. |   |   |   |   |
| Result | Value | Needed or allowed | Check | Where |
| Basin A 10-year pool, routed | 898.706 | 898.8 | OK | 5 Basins. Limit is 0.5 ft below the Harkness Rd culvert |
| Basin B 10-year pool, routed | 891.768 | 892.1 | OK | 5 Basins. Limit is the ground at the ridge B end stakes |
| Ridge A settled top | 899.75 | 900.41 | OK | 5 Basins |
| Ridge B settled top | 892.8 | 893.1 | OK | 5 Basins |
| Overflow A crest length, ft | 20 | 17.8143 | OK | 5 Basins, 25-year |
| Overflow B crest length, ft | 28 | 27.7753 | OK | 5 Basins, 25-year |
| Basin A drained, hour | 21.25 | 48 | OK | 8 Routing; vegetable limit |
| Basin B drained, hour | 20.55 | 48 | OK | 8 Routing; vegetable limit |
| Outlet pipe, 15 in. run, capacity against flow, cfs | 3.9895 | 3.6791 | OK | 13 Outlet pipe (all three runs checked) |
| Pipe outlet invert against Larkin 10-year level | 854.75 | 854.702 | OK | 4 Drain datum, 13 Outlet pipe |
| Clear under Line 88, ft | 2.0792 | 2 | OK | 13 Outlet pipe |
| Least cover over Line 88 after grading, ft | 4.014 | 4 | OK | 14 Line 88 cover |
| Waterway fits under the field edge at every station | yes |   | OK | 10 Stations |
| Stress in the sand, 8+00 to 9+00, lb/sq ft | 0.0191 | 0.02 | OK | 9 Waterway |
| Stress in the sand, 9+00 to 12+00, lb/sq ft | 0.0179 | 0.02 | OK | 9 Waterway |
| Chute stone D50, in. | 8 | 7.2664 | OK | 15 Chute |
| Design flows, 10-year | cfs |   |   | Where |
| Waterway 12+00 to 8+00 | 25.0031 |   |   | 3 Hydrology, W1 |
| Waterway 8+00 to outlet | 36.9438 |   |   | 3 Hydrology, W1 + W2 |
| Grass width | ft | Bottom, ft |   | Where |
| 0+13 to 2+85 | 40 | 14 |   | 17 Lawrence, 10 Stations |
| At Line 88, 3+12 to 3+28 | 51 | 28 |   | 17 Lawrence, 10 Stations |
| 3+55 to 8+00 | 48 | 20 |   | 17 Lawrence, 10 Stations |
| 9+00 to 12+00 | 40 | 20 |   | 17 Lawrence, 10 Stations |
| How to use it: change yellow cells on sheet 2 (or on sheets 3, 13, 15, 16 where a yellow cell sits with its formula). Hydrology, unit hydrographs, basin routing, channel depths and every check on this page recalculate. Grey cells come from the survey surface and need field7\_surface.py if you move a … |   |   |   |   |
| Left to judgment: GIS sheet-flow lengths used as given (sheet 17 shows the 100 ft test); all of W2 loaded at 8+00; Harkness culvert taken as passing the full off-site flow. |   |   |   |   |

**Sheet: 2 Inputs**

| Inputs and their sources |   |   |   |
|---|---|---|---|
| Yellow cells are inputs; change them and everything else follows. Grey cells are pasted from the attached scripts (survey surface). White cells are formulas. |   |   |   |
| Item | Value | Unit | Source |
| Rainfall (LRM-07 Table 7-1) |   |   |   |
| 2-year, 24-hour | 2.35 | in | LRM-07 Table 7-1 |
| 5-year, 24-hour | 2.94 | in | LRM-07 Table 7-1 |
| 10-year, 24-hour | 3.4 | in | LRM-07 Table 7-1 |
| 25-year, 24-hour | 4.05 | in | LRM-07 Table 7-1 |
| Rainfall routed through the basins | 3.4 | in | LRM-07 7.5.1, 10-year. Type 4.05 here to watch the 25-year |
| Larkin Drain at the outlet (drain sheet 4) |   |   |   |
| Drain station where our centerline meets the drain | 41.2 | sta/100 | Field book 88 p.31 (41+20) |
| BM DR-14 on drain sheet (NGVD 29) | 862.4 | ft | Larkin sheet 4, bench marks |
| BM DR-14 on our survey (NAVD 88) | 861.84 | ft | Point 1; tied at end of day, 0.01 ft |
| Design bottom, 1971 grade, 40+00 | 851.46 | ft NGVD 29 | Larkin sheet 4 table |
| Design bottom, 1971 grade, 42+00 | 851.63 | ft NGVD 29 | Larkin sheet 4 table |
| Existing bottom, Nov 2025, 40+00 | 853.3 | ft NGVD 29 | Larkin sheet 4 table |
| Existing bottom, Nov 2025, 42+00 | 853.6 | ft NGVD 29 | Larkin sheet 4 table |
| 10-year water surface, 40+00 | 855.16 | ft NGVD 29 | Larkin sheet 4 table |
| 10-year water surface, 42+00 | 855.33 | ft NGVD 29 | Larkin sheet 4 table |
| Top of left (north) bank, 40+00 | 858.5 | ft NGVD 29 | Larkin sheet 4 table |
| Top of left (north) bank, 42+00 | 858.8 | ft NGVD 29 | Larkin sheet 4 table |
| Waterway |   |   |   |
| Side slope, horizontal to 1 | 8 |   | LRM-07 7.3.1 minimum |
| CI for stability: cut hay, 3 to 4 in. stubble (class D) | 4.44 |   | Espinoza 5/8/26; LRM-07 Table 7-6 |
| CI for capacity: uncut brome, 18 to 20 in. (class B) | 7.64 |   | Espinoza 5/8/26; LRM-07 Table 7-6 |
| Cover factor, grass mixture (Mix 3) | 0.75 |   | LRM-07 7.3.3 |
| Soil grain roughness ns | 0.0156 |   | LRM-07 7.3.3 |
| Added to 10-year flow depth | 0.3 | ft | LRM-07 7.3.4 |
| Allowable effective stress, loamy fine sand | 0.02 | lb/sq ft | Sample S-2 NP, d75 0.0095 in.; Table 7-7 |
| Allowable, loam topsoil (only if 12 in. or thicker) | 0.03 | lb/sq ft | Sample S-1 PI 12; Table 7-7. Not used: respread is 6 in. |
| Allowable effective stress, clay loam | 0.05 | lb/sq ft | Sample S-3 PI 17; Table 7-7 |
| Waterway layout (bottom width and grade, interpolated between points) |   |   |   |
| Grade point | Station, ft | Bottom el, ft | What sets it |
| P1 | 13.05 | 856.9 | Chute crest |
| P2 | 270 | 862.17 | D/S end of crossing grade |
| P3 | 320 | 863.29 | Line 88: 48 in. cover at edges of 28 ft bottom |
| P4 | 400 | 864.5 | Grade steep enough to keep 3+20 shallow |
| P5 | 550 | 865.97 | Follows field grade |
| P6 | 800 | 868.57 | W2 joins; grade flattens from 4.4% to 1% |
| P7 | 900 | 872.98 | Limit of 4.41% grade (stability in sand) |
| P8 | 1200 | 885.13 | Head of waterway, W1 joins |
| P9 | 1240 | 887.05 | Runs out to existing ground |
| Width point | Station, ft | Bottom width, ft |   |
| W1 | 13.05 | 14 | Chute crest |
| W2 | 285 | 14 | Start flare |
| W3 | 312 | 28 | Full width, 8 ft D/S of pipe |
| W4 | 328 | 28 | Full width, 8 ft U/S of pipe |
| W5 | 355 | 20 | End flare |
| W6 | 1200 | 20 | Head |
| W7 | 1240 | 20 | Run out |
| Basins |   |   |   |
| Basin A 10-year pool = overflow crest | 898.75 | ft | Design choice; must be at or above the routed peak |
| Basin A orifice diameter | 5.5 | in | Design choice |
| Basin A ground at riser | 894.75 | ft | Survey, CL 17+25 |
| Basin A overflow crest length built | 20 | ft | Design choice, at or above length needed |
| Basin A ground at the lower ridge end stake | 900.41 | ft | Points 3701, 3702 |
| Basin A ground at centerline stake | 894.38 | ft | Point 3700 |
| Basin B 10-year pool = overflow crest | 891.8 | ft | Design choice; must be at or above the routed peak |
| Basin B orifice diameter | 5 | in | Design choice |
| Basin B ground at riser | 888.25 | ft | Survey, CL 13+05 |

… (18 more rows in the original file)

**Sheet: 3 Hydrology**

| Runoff, time of concentration and peak flow |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LRM-07 7.2. Dual soils (C/D, B/D) take the first letter only where the 1998 tile record shows pattern tile; otherwise D. |   |   |   |   |   |   |   |   |   |   |   |   |
| Table 7-2, curve numbers used |   |   |   |   |   |   |   |   |   |   |   |   |
| Cover | A | B | C | D |   |   |   |   |   |   |   |   |
| SR | 67 | 78 | 85 | 89 |   |   |   |   |   |   |   |   |
| SR+CR | 64 | 75 | 82 | 85 |   |   |   |   |   |   |   |   |
| Subarea drainage status |   |   |   |   |   |   |   |   |   |   |   |   |
| Subarea | Acres | Tile, LF | LF per ac | Pattern tiled? | Soil loss, t/ac/yr | Why |   |   |   |   |   |   |
| OS | 4.9 | 0 | 0 | no | 2.4 | No tile found; landowner says none; TB-10 free water at 0.8 ft |   |   |   |   |   |   |
| A1 | 5.8 | 4980 | 858.621 | yes | 1.3 | 50 ft laterals |   |   |   |   |   |   |
| B1 | 8.9 | 7760 | 871.91 | yes | 1.5 | 50 ft laterals |   |   |   |   |   |   |
| W1 | 21.8 | 18580 | 852.294 | yes | 1.7 | 50 ft laterals |   |   |   |   |   |   |
| W2 | 9.6 | 430 | 44.7917 | no | 1.6 | 430 LF in 9.6 ac is one line, not a pattern; TB-9 free water at 1.0 ft, crop drowned |   |   |   |   |   |   |
| Curve number by soil and cover |   |   |   |   |   |   |   |   |   |   |   |   |
| Subarea | Map unit | Soil group | Acres | Cover | Group used | CN | Acres x CN |   |   |   |   |   |
| OS | BbB | C/D | 2.9 | SR | D | 89 | 258.1 |   |   |   |   |   |
| OS | Pe | C/D | 2 | SR | D | 89 | 178 |   |   |   |   |   |
| A1 | BbB | C/D | 4.1 | SR+CR | C | 82 | 336.2 |   |   |   |   |   |
| A1 | Pe | C/D | 1.7 | SR+CR | C | 82 | 139.4 |   |   |   |   |   |
| B1 | BbB | C/D | 6.2 | SR+CR | C | 82 | 508.4 |   |   |   |   |   |
| B1 | Pe | C/D | 2.7 | SR+CR | C | 82 | 221.4 |   |   |   |   |   |
| W1 | BbB | C/D | 10.4 | SR+CR | C | 82 | 852.8 |   |   |   |   |   |
| W1 | GyC | D | 3.9 | SR+CR | D | 85 | 331.5 |   |   |   |   |   |
| W1 | MfB | B/D | 4.6 | SR+CR | B | 75 | 345 |   |   |   |   |   |
| W1 | Pe | C/D | 2.9 | SR+CR | C | 82 | 237.8 |   |   |   |   |   |
| W2 | BbB | C/D | 5.1 | SR+CR | D | 85 | 433.5 |   |   |   |   |   |
| W2 | GyC | D | 2.6 | SR+CR | D | 85 | 221 |   |   |   |   |   |
| W2 | Pe | C/D | 1.9 | SR+CR | D | 85 | 161.5 |   |   |   |   |   |
| Time of concentration, velocity method (7.2.2) |   |   |   |   |   |   |   |   |   |   |   |   |
| Subarea | Sheet n | Sheet L, ft | Sheet slope | Swale L, ft | Swale slope | Sheet Tt, h | Swale V, ft/s | Swale Tt, h | Tc, h |   |   |   |
| OS | 0.06 | 180 | 0.015 | 420 | 0.018 | 0.1644 | 2.1641 | 0.0539 | 0.2183 |   |   |   |
| A1 | 0.17 | 210 | 0.016 | 330 | 0.02 | 0.4169 | 2.2811 | 0.0402 | 0.4571 |   |   |   |
| B1 | 0.17 | 230 | 0.014 | 520 | 0.018 | 0.473 | 2.1641 | 0.0667 | 0.5397 |   |   |   |
| W1 | 0.17 | 240 | 0.012 | 950 | 0.021 | 0.5205 | 2.3375 | 0.1129 | 0.6334 |   |   |   |
| W2 | 0.17 | 220 | 0.01 | 640 | 0.013 | 0.5222 | 1.8391 | 0.0967 | 0.6189 |   |   |   |
| Sheet-flow lengths are the GIS overland lengths, used as given. LRM-07 sets no length limit. See the 100 ft test on sheet 17. |   |   |   |   |   |   |   |   |   |   |   |   |
| Table 7-4 coefficients, Type II |   |   |   |   |   |   |   |   |   |   |   |   |
| Ia/P | C0 | C1 | C2 |   |   |   |   |   |   |   |   |   |
| 0.1 | 2.5532 | -0.6151 | -0.164 |   |   |   |   |   |   |   |   |   |
| 0.3 | 2.4653 | -0.6226 | -0.1166 |   |   |   |   |   |   |   |   |   |
| 0.35 | 2.419 | -0.6159 | -0.0882 |   |   |   |   |   |   |   |   |   |
| 0.4 | 2.3641 | -0.5986 | -0.0562 |   |   |   |   |   |   |   |   |   |
| 0.45 | 2.2924 | -0.57 | -0.0228 |   |   |   |   |   |   |   |   |   |
| 0.5 | 2.2028 | -0.516 | -0.0126 |   |   |   |   |   |   |   |   |   |
| Runoff and peak by subarea, graphical method (7.2.3) |   |   |   |   |   |   |   |   |   |   |   |   |
| Subarea | Acres | CN | Tc, h | Storm P, in | S, in | Ia/P | Runoff Q, in | log Tc | qu, csm/in | Peak, cfs | Volume, cu ft | Storm |
| OS | 4.9 | 89 | 0.2183 | 3.4 | 1.236 | 0.0727 | 2.2649 | -0.661 | 772.924 | 13.4031 | 40286.2 | 10-yr |
| A1 | 5.8 | 82 | 0.4571 | 3.4 | 2.1951 | 0.1291 | 1.7004 | -0.34 | 539.222 | 8.3093 | 35800 | 10-yr |
| B1 | 8.9 | 82 | 0.5397 | 3.4 | 2.1951 | 0.1291 | 1.7004 | -0.2678 | 494.525 | 11.6936 | 54934.5 | 10-yr |
| W1 | 21.8 | 81.0596 | 0.6334 | 3.4 | 2.3366 | 0.1374 | 1.6322 | -0.1983 | 449.716 | 25.0031 | 129164 | 10-yr |
| W2 | 9.6 | 85 | 0.6189 | 3.4 | 1.7647 | 0.1038 | 1.9296 | -0.2084 | 470.634 | 13.6217 | 67241.2 | 10-yr |
| OS | 4.9 | 89 | 0.2183 | 4.05 | 1.236 | 0.061 | 2.87 | -0.661 | 772.924 | 16.9839 | 51049.1 | 25-yr |
| A1 | 5.8 | 82 | 0.4571 | 4.05 | 2.1951 | 0.1084 | 2.2458 | -0.34 | 549.599 | 11.1856 | 47282.4 | 25-yr |
| B1 | 8.9 | 82 | 0.5397 | 4.05 | 2.1951 | 0.1084 | 2.2458 | -0.2678 | 504.357 | 15.7512 | 72554 | 25-yr |
| W1 | 21.8 | 81.0596 | 0.6334 | 4.05 | 2.3366 | 0.1154 | 2.1684 | -0.1983 | 459.479 | 33.9383 | 171597 | 25-yr |
| W2 | 9.6 | 85 | 0.6189 | 4.05 | 1.7647 | 0.0871 | 2.5025 | -0.2084 | 472.376 | 17.732 | 87208.3 | 25-yr |
| Waterway design points (10-year). Basins A and B hold the 10-year storm and drain by pipe, so OS, A1 and B1 do not reach the waterway. |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Acres | CN | Tc, h | Storm P, in | S, in | Ia/P | Runoff Q, in | log Tc | qu, csm/in | Peak, cfs | Travel V, ft/s | Subareas |
| 12+00 | 21.8 | 81.0596 | 0.6334 | 3.4 | 2.3366 | 0.1374 | 1.6322 | -0.1983 | 449.716 | 25.0031 |   | W1 |
| 8+00 | 31.4 | 82.2643 | 0.677 | 3.4 | 2.1559 | 0.1268 | 1.7199 | -0.1694 | 437.823 | 36.9438 | 2.5489 | W1+W2 |

… (5 more rows in the original file)

**Sheet: 4 Drain datum**

| Larkin Drain levels moved from NGVD 29 to NAVD 88 |   |   |   |   |
|---|---|---|---|---|
| Drain sheet 4 is on NGVD 29; our survey and LRM-07 are on NAVD 88. The shift is measured on the one bench mark common to both, DR-14. |   |   |   |   |
| Shift, NAVD 88 minus NGVD 29 | -0.56 | ft |   |   |
| At our outlet, 41+20 | NGVD 29 | NAVD 88 | Survey shot | Cross-check |
| Design bottom, 1971 | 851.562 | 851.002 |   | October 2026 dip takes the drain to this |
| Existing bottom | 853.48 | 852.92 | 852.91 | Points 1009, 1010 |
| 10-year water surface | 855.262 | 854.702 |   | Pipe outlet invert and waterway outlet both stay above this |
| Top of left bank | 858.68 | 858.12 | 858.13 | Point 1007 |
| The existing bottom and the bank agree with our shots within 0.02 ft after the shift, so one bench mark is enough to trust it. Used unshifted, the drain sheet would put every drain level 0.56 ft too high. |   |   |   |   |
| Design section at the left bank, distance measured along our centerline |   |   |   |   |
| Drain centerline, station | -13.55 | ft | Midpoint of surveyed tops of bank |   |
| Half of 6 ft design bottom | 3 | ft | Sheet 4 note 1 |   |
| Toe of left bank = toe of chute | -10.55 | ft |   |   |
| Design bank line at the 10-year level, station | -5 | ft | 1.5:1 bank. Nothing of ours may be drainward of this line |   |

**Sheet: 5 Basins**

| Basins: sediment, pools, ridges, overflow, drawdown |   |   |   |   |
|---|---|---|---|---|
| LRM-07 7.5. The full 10-year runoff will not fit behind either ridge, so both basins are routed (sheet 8). |   |   |   |   |
| Item | Basin A | Basin B | Unit | Basis |
| Sediment storage, 10 years | 4342.5 | 3003.75 | cu ft | Tons/ac x ac x 10 yr x 0.9 x 2000 / 80 (7.5.2) |
| Sediment elevation (routing starts here) | 896.59 | 889.85 | ft | Read back from stage-storage |
| 10-year runoff volume | 76086.2 | 54934.5 | cu ft | Sheet 3 |
| Storage needed with no routing | 80428.7 | 57938.2 | cu ft | 7.5.1(b) |
| Highest pool the site allows | 898.8 | 892.1 | ft | A: 0.5 ft below culvert outlet (7.5.3). B: settled top no higher than ground at the end stakes |
| Storage at that pool | 40006 | 33485 | cu ft | Sheet 6 |
| Fits without routing? | no | no |   | So the pipe flow during the storm has to be credited, which takes routing |
| Routed 10-year peak pool | 898.706 | 891.768 | ft | Sheet 8 |
| Design pool = overflow crest | 898.75 | 891.8 | ft | Input |
| Design pool at or above routed peak | OK | OK |   | 7.5.1 |
| Design pool within the site limit | OK | OK |   | 7.5.3 |
| Settled ridge top | 899.75 | 892.8 | ft | Pool + 1.0 ft (7.5.4) |
| Settled height at centerline | 5.37 | 4.91 | ft |   |
| Top as built at centerline | 900.287 | 893.291 | ft | Built 10% high (7.5.4) |
| Settled top below ground at end stakes | OK | OK |   | Ridge closes inside the stakes |
| 25-year peak to overflow | 28.1695 | 43.9207 | cfs | Sheet 3; everything upstream |
| Head on crest | 0.7 | 0.7 | ft | Leaves 0.3 ft to settled top (7.5.5) |
| Crest length needed | 17.8143 | 27.7753 | ft | Q = 2.7 L H^1.5 |
| Crest length built | 20 | 28 | ft |   |
| Length enough | OK | OK |   |   |
| Orifice plate elevation | 892.25 | 885.75 | ft | 2.5 ft below ground at riser (7.6.1) |
| Peak orifice flow | 2.0185 | 1.6106 | cfs | Sheet 8, Q = 0.6 A (2gh)^0.5 |
| Pool back to sediment elevation, hours from start of storm | 21.25 | 20.55 | h | Sheet 8 |
| Latest hour allowed | 48 | 48 | h | 24 h after hour 24 because of the 2028 cucumbers (7.5.6) |
| Drawdown | OK | OK |   |   |
| Riser slots: open area per foot of riser | 60 | 60 | sq in/ft | Specified, from ground to pool |
| Intake flow at design pool, only slots above sediment | 4.2474 | 3.6408 | cfs | Integrated over the open height |
| At least twice the orifice flow | OK | OK |   | 7.6.1 |

**Sheet: 6 Stage-storage**

| Stage-storage, from the survey surface |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Pasted from script field7\_surface.py (triangulated 21 April 2026 shots, 2 ft cells). Space taken by the settled ridge (6 ft top, 3:1) is left out, LRM-07 7.5.4. |   |   |   |   |   |   |   |   |   |
| Basin A, settled top at |   | 899.75 |   |   | Basin B, settled top at |   | 892.8 |   |   |
| El, ft | Area, sq ft | Natural volume, cu ft | Taken by ridge, cu ft | Net storage, cu ft | El, ft | Area, sq ft | Natural volume, cu ft | Taken by ridge, cu ft | Net storage, cu ft |
| 894.3 | 0 | 0 | 0 | 0 | 887.9 | 0 | 0 | 0 | 0 |
| 894.4 | 0 | 0 | 0 | 0 | 888 | 0 | 1 | 1 | 0 |
| 894.5 | 0 | 1 | 1 | 0 | 888.1 | 0 | 5 | 5 | 0 |
| 894.6 | 0 | 7 | 7 | 0 | 888.2 | 8 | 18 | 18 | 0 |
| 894.7 | 8 | 20 | 20 | 0 | 888.3 | 48 | 41 | 38 | 3 |
| 894.8 | 40 | 44 | 42 | 2 | 888.4 | 128 | 79 | 68 | 11 |
| 894.9 | 112 | 84 | 74 | 10 | 888.5 | 240 | 135 | 105 | 30 |
| 895 | 216 | 142 | 116 | 26 | 888.6 | 388 | 212 | 151 | 61 |
| 895.1 | 400 | 221 | 166 | 55 | 888.7 | 564 | 315 | 207 | 108 |
| 895.2 | 588 | 326 | 222 | 104 | 888.8 | 848 | 445 | 270 | 175 |
| 895.3 | 800 | 458 | 286 | 172 | 888.9 | 1108 | 607 | 334 | 273 |
| 895.4 | 1048 | 623 | 358 | 265 | 889 | 1400 | 803 | 405 | 398 |
| 895.5 | 1332 | 821 | 438 | 383 | 889.1 | 1716 | 1035 | 482 | 553 |
| 895.6 | 1644 | 1056 | 524 | 532 | 889.2 | 2056 | 1306 | 564 | 742 |
| 895.7 | 1984 | 1330 | 617 | 713 | 889.3 | 2424 | 1618 | 652 | 966 |
| 895.8 | 2468 | 1646 | 711 | 935 | 889.4 | 2828 | 1973 | 745 | 1228 |
| 895.9 | 2864 | 2005 | 804 | 1201 | 889.5 | 3372 | 2374 | 839 | 1535 |
| 896 | 3300 | 2411 | 903 | 1508 | 889.6 | 3816 | 2823 | 929 | 1894 |
| 896.1 | 3744 | 2866 | 1006 | 1860 | 889.7 | 4284 | 3322 | 1024 | 2298 |
| 896.2 | 4232 | 3374 | 1116 | 2258 | 889.8 | 4772 | 3874 | 1124 | 2750 |
| 896.3 | 4744 | 3936 | 1231 | 2705 | 889.9 | 5284 | 4481 | 1228 | 3253 |
| 896.4 | 5272 | 4557 | 1351 | 3206 | 890 | 5820 | 5145 | 1337 | 3808 |
| 896.5 | 6044 | 5239 | 1463 | 3776 | 890.1 | 6380 | 5869 | 1451 | 4418 |
| 896.6 | 6620 | 5984 | 1575 | 4409 | 890.2 | 7164 | 6656 | 1557 | 5099 |
| 896.7 | 7260 | 6797 | 1694 | 5103 | 890.3 | 7800 | 7507 | 1660 | 5847 |
| 896.8 | 7940 | 7680 | 1817 | 5863 | 890.4 | 8440 | 8426 | 1767 | 6659 |
| 896.9 | 8648 | 8636 | 1944 | 6692 | 890.5 | 9124 | 9416 | 1879 | 7537 |
| 897 | 9364 | 9667 | 2076 | 7591 | 890.6 | 9812 | 10478 | 1994 | 8484 |
| 897.1 | 10344 | 10778 | 2209 | 8569 | 890.7 | 10552 | 11615 | 2112 | 9503 |
| 897.2 | 11140 | 11971 | 2328 | 9643 | 890.8 | 11556 | 12831 | 2235 | 10596 |
| 897.3 | 11960 | 13249 | 2451 | 10798 | 890.9 | 12352 | 14127 | 2337 | 11790 |
| 897.4 | 12808 | 14614 | 2577 | 12037 | 891 | 13168 | 15508 | 2442 | 13066 |
| 897.5 | 13684 | 16069 | 2707 | 13362 | 891.1 | 14028 | 16975 | 2550 | 14425 |
| 897.6 | 14576 | 17616 | 2841 | 14775 | 891.2 | 14892 | 18532 | 2662 | 15870 |
| 897.7 | 15508 | 19259 | 2979 | 16280 | 891.3 | 15812 | 20181 | 2775 | 17406 |
| 897.8 | 16748 | 21000 | 3108 | 17892 | 891.4 | 16768 | 21927 | 2893 | 19034 |
| 897.9 | 17732 | 22840 | 3225 | 19615 | 891.5 | 18040 | 23771 | 3002 | 20769 |
| 898 | 18732 | 24783 | 3345 | 21438 | 891.6 | 19048 | 25719 | 3096 | 22623 |
| 898.1 | 19760 | 26830 | 3468 | 23362 | 891.7 | 20092 | 27771 | 3191 | 24580 |
| 898.2 | 20820 | 28985 | 3595 | 25390 | 891.8 | 21160 | 29932 | 3290 | 26642 |
| 898.3 | 21884 | 31248 | 3724 | 27524 | 891.9 | 22260 | 32202 | 3389 | 28813 |
| 898.4 | 22980 | 33624 | 3857 | 29767 | 892 | 23364 | 34585 | 3492 | 31093 |
| 898.5 | 24428 | 36114 | 3966 | 32148 | 892.1 | 24484 | 37082 | 3597 | 33485 |
| 898.6 | 25596 | 38720 | 4070 | 34650 | 892.2 | 25992 | 39696 | 3681 | 36015 |
| 898.7 | 26792 | 41445 | 4177 | 37268 | 892.3 | 27176 | 42428 | 3754 | 38674 |
| 898.8 | 27988 | 44292 | 4286 | 40006 | 892.4 | 28368 | 45282 | 3830 | 41452 |
| 898.9 | 29192 | 47264 | 4398 | 42866 | 892.5 | 29612 | 48259 | 3907 | 44352 |
| 899 | 30448 | 50363 | 4512 | 45851 | 892.6 | 30864 | 51361 | 3984 | 47377 |
| 899.1 | 32156 | 53591 | 4622 | 48969 | 892.7 | 32140 | 54593 | 4065 | 50528 |
| 899.2 | 33488 | 56951 | 4701 | 52250 | 892.8 | 34292 | 57955 | 4146 | 53809 |
| 899.3 | 34828 | 60446 | 4782 | 55664 |   |   |   |   |   |
| 899.4 | 36208 | 64080 | 4865 | 59215 |   |   |   |   |   |
| 899.5 | 37564 | 67851 | 4949 | 62902 |   |   |   |   |   |
| 899.6 | 38908 | 71761 | 5035 | 66726 |   |   |   |   |   |
| 899.7 | 40260 | 75807 | 5122 | 70685 |   |   |   |   |   |
| 899.8 | 42508 | 79990 | 5167 | 74823 |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: 7 Unit hydrographs**

| NRCS unit hydrographs (peak factor 484) and storage-indication tables |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Used by sheet 8. Time step 0.05 h. Ordinates run from longest lag to zero so they line up with the rain above each row. |   |   |   |   |   |   |   |   |   |   |
| dt | 0.05 | h |   |   |   |   |   |   |   |   |
| DUH and Type II mass curve |   |   |   |   |   |   |   |   |   |   |
| t/Tp | q/qp |   | Hour | P/P24 |   |   |   |   |   |   |
| 0 | 0 |   | 0 | 0 |   |   |   |   |   |   |
| 0.1 | 0.03 |   | 2 | 0.022 |   |   |   |   |   |   |
| 0.2 | 0.1 |   | 4 | 0.048 |   |   |   |   |   |   |
| 0.3 | 0.19 |   | 6 | 0.08 |   |   |   |   |   |   |
| 0.4 | 0.31 |   | 7 | 0.098 |   |   |   |   |   |   |
| 0.5 | 0.47 |   | 8 | 0.12 |   |   |   |   |   |   |
| 0.6 | 0.66 |   | 8.5 | 0.133 |   |   |   |   |   |   |
| 0.7 | 0.82 |   | 9 | 0.147 |   |   |   |   |   |   |
| 0.8 | 0.93 |   | 9.5 | 0.163 |   |   |   |   |   |   |
| 0.9 | 0.99 |   | 9.75 | 0.172 |   |   |   |   |   |   |
| 1 | 1 |   | 10 | 0.181 |   |   |   |   |   |   |
| 1.1 | 0.99 |   | 10.5 | 0.204 |   |   |   |   |   |   |
| 1.2 | 0.93 |   | 11 | 0.235 |   |   |   |   |   |   |
| 1.3 | 0.86 |   | 11.5 | 0.283 |   |   |   |   |   |   |
| 1.4 | 0.78 |   | 11.75 | 0.357 |   |   |   |   |   |   |
| 1.5 | 0.68 |   | 12 | 0.663 |   |   |   |   |   |   |
| 1.6 | 0.56 |   | 12.5 | 0.735 |   |   |   |   |   |   |
| 1.7 | 0.46 |   | 13 | 0.772 |   |   |   |   |   |   |
| 1.8 | 0.39 |   | 13.5 | 0.799 |   |   |   |   |   |   |
| 1.9 | 0.33 |   | 14 | 0.82 |   |   |   |   |   |   |
| 2 | 0.28 |   | 16 | 0.88 |   |   |   |   |   |   |
| 2.2 | 0.207 |   | 20 | 0.952 |   |   |   |   |   |   |
| 2.4 | 0.147 |   | 24 | 1 |   |   |   |   |   |   |
| 2.6 | 0.107 |   |   |   |   |   |   |   |   |   |
| 2.8 | 0.077 |   |   |   |   |   |   |   |   |   |
| 3 | 0.055 |   |   |   |   |   |   |   |   |   |
| 3.2 | 0.04 |   |   |   |   |   |   |   |   |   |
| 3.4 | 0.029 |   |   |   |   |   |   |   |   |   |
| 3.6 | 0.021 |   |   |   |   |   |   |   |   |   |
| 3.8 | 0.015 |   |   |   |   |   |   |   |   |   |
| 4 | 0.011 |   |   |   |   |   |   |   |   |   |
| 4.5 | 0.005 |   |   |   |   |   |   |   |   |   |
| 5 | 0 |   |   |   |   |   |   |   |   |   |
| Unit hydrograph by area |   |   |   |   |   |   |   |   |   |   |
|   |   | OS | A1 | B1 |   |   |   |   |   |   |
| Acres |   | 4.9 | 5.8 | 8.9 |   |   |   |   |   |   |
| Tc, h |   | 0.2183 | 0.4571 | 0.5397 |   |   |   |   |   |   |
| S, in |   | 1.236 | 2.1951 | 2.1951 |   |   |   |   |   |   |
| Tp, h |   | 0.156 | 0.2993 | 0.3488 |   |   |   |   |   |   |
| qp, cfs/in |   | 23.7573 | 14.6569 | 19.2941 |   |   |   |   |   |   |
| Volume check |   | 0.9987 | 1.0011 | 1.0014 |   |   |   |   |   |   |
| Lag no. | Lag, h | OS raw | A1 raw | B1 raw | OS | A1 | B1 |   |   |   |
| 59 | 2.95 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 58 | 2.9 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 57 | 2.85 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 56 | 2.8 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 55 | 2.75 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 54 | 2.7 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 53 | 2.65 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 52 | 2.6 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 51 | 2.55 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 50 | 2.5 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 49 | 2.45 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 48 | 2.4 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 47 | 2.35 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |

… (105 more rows in the original file)

**Sheet: 8 Routing**

| 10-year hydrographs routed through basins A and B (live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change orifice, rainfall, CN or Tc anywhere and this follows. Inflow is the Type II storm through the 484 unit hydrograph; outflow is the orifice only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak inflow, cfs |   |   |   |   |   |   |   |   | 21.2236 | 12.5278 |   |   |   |   |   |
| Peak pool, ft |   |   |   |   |   |   |   |   |   |   |   | 898.706 |   |   | 891.768 |
| Peak outflow, cfs; empty at, h |   |   |   |   |   |   |   |   |   |   | 2.0185 |   | 21.25 | 1.6106 |   |
| Hour | P, in | OS runoff, in | A1 and B1 runoff, in | OS step | A1/B1 step | OS flow, cfs | A1 flow, cfs | B1 flow, cfs | Inflow A, cfs | Inflow B, cfs | Outflow A, cfs | Pool A, ft | A above sediment, h | Outflow B, cfs | Pool B, ft |
| -2.95 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.9 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.85 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.8 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.75 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.7 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.65 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.6 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.55 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.5 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.45 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.4 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.35 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.3 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.25 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.2 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.15 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.1 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2.05 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -2 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.95 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.9 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.85 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.8 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.75 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.7 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.65 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.6 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.55 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.5 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.45 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.4 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.35 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.3 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.25 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.2 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.15 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.1 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1.05 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -1 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.95 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.9 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.85 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.8 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.75 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.7 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.65 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.6 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.55 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.5 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.45 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.4 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.35 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| -0.3 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |

… (966 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: 9 Waterway**

| Waterway: stability and capacity by reach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LRM-07 7.3. Stability with the grass cut for hay (class D, CF 0.75). Capacity with it uncut at 18 to 20 in. (class B). Both in every reach. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reach | From | To | Q10, cfs | Bottom width, ft | Grade | Soil at finished bottom | Allowable, lb/sq ft | Mown depth, ft | Mown V, ft/s | Effective stress, lb/sq ft | Stable? | Uncut depth, ft | Design depth, ft | Design top width, ft |
| Outlet | 0+13 | 2+70 | 36.9438 | 14 | 0.0205 | Clay loam (TB-1) | 0.05 | 0.6803 | 2.7933 | 0.0213 | OK | 1.1676 | 1.4676 | 37.482 |
| Below Line 88 | 2+70 | 2+85 | 36.9438 | 14 | 0.0224 | Clay loam | 0.05 | 0.6626 | 2.8888 | 0.0228 | OK | 1.1348 | 1.4348 | 36.9572 |
| At Line 88 | 3+12 | 3+28 | 36.9438 | 28 | 0.0151 | Clay loam fill (TB-2) | 0.05 | 0.5745 | 1.9726 | 0.0096 | OK | 1.0705 | 1.3705 | 49.9272 |
| Above Line 88 | 3+55 | 4+00 | 36.9438 | 20 | 0.0151 | Clay loam | 0.05 | 0.6525 | 2.2449 | 0.0129 | OK | 1.1708 | 1.4708 | 43.5323 |
| Lower middle | 4+00 | 5+50 | 36.9438 | 20 | 0.0098 | Clay loam (TB-3) | 0.05 | 0.7445 | 1.9117 | 0.0092 | OK | 1.3513 | 1.6513 | 46.4208 |
| Upper middle | 5+50 | 8+00 | 36.9438 | 20 | 0.0104 | Clay loam; sand possible above 6+00 | 0.02 | 0.7312 | 1.9545 | 0.0096 | OK | 1.325 | 1.625 | 45.9998 |
| Steep 1 | 8+00 | 9+00 | 25.0031 | 20 | 0.0441 | Loamy fine sand (TB-4) | 0.02 | 0.4091 | 2.6261 | 0.0191 | OK | 0.7716 | 1.0716 | 37.1451 |
| Steep 2 | 9+00 | 12+00 | 25.0031 | 20 | 0.0405 | Loamy fine sand (TB-5, 6) | 0.02 | 0.4199 | 2.5489 | 0.0179 | OK | 0.7937 | 1.0937 | 37.4997 |
| Topsoil is respread 6 in. thick, so it gets no credit (7.3.3) and the soil under it sets the allowable stress. The finished bottom from 8+00 to 12+00 sits in the loamy fine sand, which is the weakest soil on the line: that is what sets 20 ft there and holds the grade to 4.41%. Above 6+00 the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outlet water surface (7.3.5): at the chute crest the mown-grass 10-year surface is |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Waterway water surface at crest | 857.58 | ft |   |   |   |   |   |   |   |   |   |   |   |   |
| 10-year water surface, Larkin Drain | 854.702 | ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Waterway at or above drain | OK |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 10 Stations**

| Waterway fit along the line: depth needed against depth available |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The top of the design section may not stand above the field (7.3.4), and the bottom may not drop below Line 88 cover. Field elevation is the lower of the two sides at the edge of the grass, pasted from the survey. |   |   |   |   |   |   |   |   |   |   |   |   |
| Station, ft | Field el, lower side | Existing CL el | Bottom el | Bottom width, ft | Grade | Q10, cfs | Design depth needed, ft | Depth available, ft | Fits? | Top width at field, ft | Cut (-) or fill (+) at CL, ft | Design top width, ft |
| 15 | 858.56 | 855.09 | 856.94 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.62 | OK | 39.9201 | 1.85 | 37.482 |
| 25 | 858.76 | 855.41 | 857.145 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.6149 | OK | 39.8385 | 1.7351 | 37.482 |
| 50 | 859.28 | 856.22 | 857.658 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.6222 | OK | 39.9546 | 1.4378 | 37.482 |
| 100 | 860.26 | 857.35 | 858.683 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.5767 | OK | 39.2267 | 1.3333 | 37.482 |
| 150 | 861.22 | 858.38 | 859.709 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.5112 | OK | 38.1789 | 1.3288 | 37.482 |
| 200 | 862.28 | 859.46 | 860.734 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.5457 | OK | 38.731 | 1.2743 | 37.482 |
| 250 | 863.33 | 860.54 | 861.76 | 14 | 0.0205 | 36.9438 | 1.4676 | 1.5702 | OK | 39.1231 | 1.2198 | 37.482 |
| 275 | 863.82 | 861.05 | 862.282 | 14 | 0.0224 | 36.9438 | 1.4348 | 1.538 | OK | 38.608 | 1.232 | 36.9572 |
| 285 | 864.02 | 861.25 | 862.506 | 14 | 0.0224 | 36.9438 | 1.4348 | 1.514 | OK | 38.224 | 1.256 | 36.9572 |
| 300 | 864.31 | 861.56 | 862.842 | 21.7778 | 0.0224 | 36.9438 | 1.305 | 1.468 | OK | 45.2658 | 1.282 | 42.6575 |
| 310 | 864.49 | 861.76 | 863.066 | 26.963 | 0.0224 | 36.9438 | 1.2494 | 1.424 | OK | 49.747 | 1.306 | 46.9532 |
| 320 | 864.66 | 861.96 | 863.29 | 28 | 0.0151 | 36.9438 | 1.3705 | 1.37 | OK | 49.92 | 1.33 | 49.9272 |
| 330 | 864.88 | 862.18 | 863.441 | 27.4074 | 0.0151 | 36.9438 | 1.3764 | 1.4388 | OK | 50.4274 | 1.2613 | 49.4293 |
| 340 | 865.09 | 862.4 | 863.592 | 24.4444 | 0.0151 | 36.9438 | 1.4091 | 1.4975 | OK | 48.4044 | 1.1925 | 46.9908 |
| 355 | 865.37 | 862.71 | 863.819 | 20 | 0.0151 | 36.9438 | 1.4708 | 1.5506 | OK | 44.81 | 1.1094 | 43.5323 |
| 375 | 865.72 | 863.08 | 864.122 | 20 | 0.0151 | 36.9438 | 1.4708 | 1.5981 | OK | 45.57 | 1.0419 | 43.5323 |
| 400 | 866.15 | 863.54 | 864.5 | 20 | 0.0098 | 36.9438 | 1.6513 | 1.65 | OK | 46.4 | 0.96 | 46.4208 |
| 450 | 866.67 | 864.15 | 864.99 | 20 | 0.0098 | 36.9438 | 1.6513 | 1.68 | OK | 46.88 | 0.84 | 46.4208 |
| 500 | 867.17 | 864.7 | 865.48 | 20 | 0.0098 | 36.9438 | 1.6513 | 1.69 | OK | 47.04 | 0.78 | 46.4208 |
| 550 | 867.62 | 865.28 | 865.97 | 20 | 0.0104 | 36.9438 | 1.625 | 1.65 | OK | 46.4 | 0.69 | 45.9998 |
| 600 | 868.24 | 865.91 | 866.49 | 20 | 0.0104 | 36.9438 | 1.625 | 1.75 | OK | 48 | 0.58 | 45.9998 |
| 625 | 868.49 | 866.21 | 866.75 | 20 | 0.0104 | 36.9438 | 1.625 | 1.74 | OK | 47.84 | 0.54 | 45.9998 |
| 650 | 868.74 | 866.51 | 867.01 | 20 | 0.0104 | 36.9438 | 1.625 | 1.73 | OK | 47.68 | 0.5 | 45.9998 |
| 700 | 869.19 | 867.06 | 867.53 | 20 | 0.0104 | 36.9438 | 1.625 | 1.66 | OK | 46.56 | 0.47 | 45.9998 |
| 750 | 869.7 | 868.07 | 868.05 | 20 | 0.0104 | 36.9438 | 1.625 | 1.65 | OK | 46.4 | -0.02 | 45.9998 |
| 799 | 870.26 | 869.1 | 868.56 | 20 | 0.0104 | 36.9438 | 1.625 | 1.7004 | OK | 47.2064 | -0.5404 | 45.9998 |
| 810 | 870.67 | 869.53 | 869.011 | 20 | 0.0441 | 25.0031 | 1.0716 | 1.659 | OK | 46.544 | -0.519 | 37.1451 |
| 850 | 872.26 | 871.16 | 870.775 | 20 | 0.0441 | 25.0031 | 1.0716 | 1.485 | OK | 43.76 | -0.385 | 37.1451 |
| 900 | 874.22 | 873.16 | 872.98 | 20 | 0.0405 | 25.0031 | 1.0937 | 1.24 | OK | 39.84 | -0.18 | 37.4997 |
| 950 | 876.2 | 875.2 | 875.005 | 20 | 0.0405 | 25.0031 | 1.0937 | 1.195 | OK | 39.12 | -0.195 | 37.4997 |
| 1000 | 878.26 | 877.27 | 877.03 | 20 | 0.0405 | 25.0031 | 1.0937 | 1.23 | OK | 39.68 | -0.24 | 37.4997 |
| 1050 | 880.27 | 879.3 | 879.055 | 20 | 0.0405 | 25.0031 | 1.0937 | 1.215 | OK | 39.44 | -0.245 | 37.4997 |
| 1100 | 882.21 | 881.31 | 881.08 | 20 | 0.0405 | 25.0031 | 1.0937 | 1.13 | OK | 38.08 | -0.23 | 37.4997 |
| 1150 | 884.21 | 883.35 | 883.105 | 20 | 0.0405 | 25.0031 | 1.0937 | 1.105 | OK | 37.68 | -0.245 | 37.4997 |
| 1200 | 886.29 | 885.42 | 885.13 | 20 | 0.048 | 25.0031 | 1.0502 | 1.16 | OK | 38.56 | -0.29 | 36.8024 |
| 3+20 uses the flatter grade on its upstream side. It is the tight spot: depth is capped by the gas line below and the field above, so the bottom has to be 28 ft wide. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 11 Width options**

| What each bottom width does at the three controlling places |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Live sweep. Top width = b + 2z(d + 0.3). The chosen widths are 14, 28 and 20 ft. |   |   |   |   |   |   |   |   |   |
| Steep reach in sand, 8+00 to 9+00 |   |   |   |   |   |   |   |   |   |
| Bottom, ft | Top width, ft | Design depth, ft | Depth limit, ft | Fits depth? | Effective stress | Allowable | Stable? | Works? | 40 ft or less? |
| 8 | 28.4763 | 1.2798 | 99 | yes | 0.038 | 0.02 | no | no | yes |
| 10 | 29.6277 | 1.2267 | 99 | yes | 0.0332 | 0.02 | no | no | yes |
| 12 | 30.9329 | 1.1833 | 99 | yes | 0.0293 | 0.02 | no | no | yes |
| 14 | 32.3601 | 1.1475 | 99 | yes | 0.026 | 0.02 | no | no | yes |
| 16 | 33.8837 | 1.1177 | 99 | yes | 0.0233 | 0.02 | no | no | yes |
| 18 | 35.4838 | 1.0927 | 99 | yes | 0.021 | 0.02 | no | no | yes |
| 20 | 37.1451 | 1.0716 | 99 | yes | 0.0191 | 0.02 | yes | yes | yes |
| 22 | 38.8556 | 1.0535 | 99 | yes | 0.0174 | 0.02 | yes | yes | yes |
| 24 | 40.6062 | 1.0379 | 99 | yes | 0.016 | 0.02 | yes | yes | no |
| 26 | 42.3898 | 1.0244 | 99 | yes | 0.0147 | 0.02 | yes | yes | no |
| 28 | 44.2008 | 1.0125 | 99 | yes | 0.0136 | 0.02 | yes | yes | no |
| 30 | 46.0345 | 1.0022 | 99 | yes | 0.0127 | 0.02 | yes | yes | no |
| 32 | 47.8876 | 0.993 | 99 | yes | 0.0118 | 0.02 | yes | yes | no |
| 34 | 49.757 | 0.9848 | 99 | yes | 0.011 | 0.02 | yes | yes | no |
| 36 | 51.6406 | 0.9775 | 99 | yes | 0.0103 | 0.02 | yes | yes | no |
| 38 | 53.5362 | 0.971 | 99 | yes | 0.0097 | 0.02 | yes | yes | no |
| 40 | 55.4424 | 0.9651 | 99 | yes | 0.0092 | 0.02 | yes | yes | no |
| No depth limit applies here; the waterway can be cut as deep as needed. 99 means no limit. |   |   |   |   |   |   |   |   |   |
| At Line 88, 3+20 |   |   |   |   |   |   |   |   |   |
| Widening also raises the lowest legal bottom, because the pipe climbs to the east. That is why the limit shrinks as the bottom widens. |   |   |   |   |   |   |   |   |   |
| Bottom, ft | Top width, ft | Design depth, ft | Depth limit, ft | Fits depth? | Effective stress | Allowable | Stable? | Works? | 40 ft or less? |
| 8 | 36.2966 | 1.7685 | 1.38 | no | 0.0224 | 0.05 | yes | no | yes |
| 10 | 37.1933 | 1.6996 | 1.38 | no | 0.0202 | 0.05 | yes | no | yes |
| 12 | 38.2395 | 1.64 | 1.38 | no | 0.0183 | 0.05 | yes | no | yes |
| 14 | 39.4145 | 1.5884 | 1.38 | no | 0.0167 | 0.05 | yes | no | yes |
| 16 | 40.699 | 1.5437 | 1.38 | no | 0.0152 | 0.05 | yes | no | no |
| 18 | 42.0764 | 1.5048 | 1.38 | no | 0.014 | 0.05 | yes | no | no |
| 20 | 43.5323 | 1.4708 | 1.38 | no | 0.0129 | 0.05 | yes | no | no |
| 22 | 45.0546 | 1.4409 | 1.38 | no | 0.0119 | 0.05 | yes | no | no |
| 24 | 46.6332 | 1.4146 | 1.38 | no | 0.0111 | 0.05 | yes | no | no |
| 26 | 48.2598 | 1.3912 | 1.38 | no | 0.0103 | 0.05 | yes | no | no |
| 28 | 49.9272 | 1.3705 | 1.38 | yes | 0.0096 | 0.05 | yes | yes | no |
| 30 | 51.6298 | 1.3519 | 1.38 | yes | 0.009 | 0.05 | yes | yes | no |
| 32 | 53.3627 | 1.3352 | 1.3491 | yes | 0.0085 | 0.05 | yes | yes | no |
| 34 | 55.1218 | 1.3201 | 1.3182 | yes | 0.008 | 0.05 | yes | yes | no |
| 36 | 56.9038 | 1.3065 | 1.2873 | no | 0.0075 | 0.05 | yes | no | no |
| 38 | 58.7059 | 1.2941 | 1.2564 | no | 0.0071 | 0.05 | yes | no | no |
| 40 | 60.5255 | 1.2828 | 1.2255 | no | 0.0067 | 0.05 | yes | no | no |
| Middle reach, 5+50 |   |   |   |   |   |   |   |   |   |
| Bottom, ft | Top width, ft | Design depth, ft | Depth limit, ft | Fits depth? | Effective stress | Allowable | Stable? | Works? | 40 ft or less? |
| 8 | 39.6197 | 1.9762 | 1.65 | no | 0.0154 | 0.05 | yes | no | yes |
| 10 | 40.4467 | 1.9029 | 1.65 | no | 0.014 | 0.05 | yes | no | no |
| 12 | 41.4186 | 1.8387 | 1.65 | no | 0.0128 | 0.05 | yes | no | no |
| 14 | 42.5178 | 1.7824 | 1.65 | no | 0.0117 | 0.05 | yes | no | no |
| 16 | 43.7277 | 1.733 | 1.65 | no | 0.0108 | 0.05 | yes | no | no |
| 18 | 45.0332 | 1.6896 | 1.65 | no | 0.0099 | 0.05 | yes | no | no |
| 20 | 46.4208 | 1.6513 | 1.65 | yes | 0.0092 | 0.05 | yes | yes | no |
| 22 | 47.879 | 1.6174 | 1.65 | yes | 0.0085 | 0.05 | yes | yes | no |
| 24 | 49.3978 | 1.5874 | 1.65 | yes | 0.0079 | 0.05 | yes | yes | no |
| 26 | 50.9689 | 1.5606 | 1.65 | yes | 0.0074 | 0.05 | yes | yes | no |
| 28 | 52.585 | 1.5366 | 1.65 | yes | 0.0069 | 0.05 | yes | yes | no |
| 30 | 54.2402 | 1.515 | 1.65 | yes | 0.0065 | 0.05 | yes | yes | no |
| 32 | 55.9294 | 1.4956 | 1.65 | yes | 0.0061 | 0.05 | yes | yes | no |
| 34 | 57.6482 | 1.478 | 1.65 | yes | 0.0058 | 0.05 | yes | yes | no |
| 36 | 59.3929 | 1.4621 | 1.65 | yes | 0.0054 | 0.05 | yes | yes | no |
| 38 | 61.1605 | 1.4475 | 1.65 | yes | 0.0051 | 0.05 | yes | yes | no |

… (1 more rows in the original file)

**Sheet: 12 Manning iterations**

| Grassed channel flow depth, solved for n and depth together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per case. Each pass: P = b + 2d(1+z^2)^0.5, qr = VR = Q/P, n = exp(CI(0.0133 ln(qr)^2 - 0.0954 ln(qr) + 0.297) - 4.16), then d is scaled until Manning's equation carries Q. Fourteen passes; the last column shows how far the flow is off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Q, cfs | b, ft | S, ft/ft | CI | d1 | d2 | d3 | d4 | d5 | d6 | d7 | d8 | d9 | d10 | d11 |
| Outlet, cut (D) | 36.9438 | 14 | 0.0205 | 4.44 | 0.8 | 0.6982 | 0.6831 | 0.6807 | 0.6803 | 0.6803 | 0.6803 | 0.6803 | 0.6803 | 0.6803 | 0.6803 |
| Outlet, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Below Line 88, cut (D) | 36.9438 | 14 | 0.0224 | 4.44 | 0.8 | 0.683 | 0.6659 | 0.6631 | 0.6627 | 0.6626 | 0.6626 | 0.6626 | 0.6626 | 0.6626 | 0.6626 |
| Below Line 88, uncut (B) | 36.9438 | 14 | 0.0224 | 7.64 | 0.8 | 1.0487 | 1.1147 | 1.1302 | 1.1338 | 1.1346 | 1.1348 | 1.1348 | 1.1348 | 1.1348 | 1.1348 |
| At Line 88, cut (D) | 36.9438 | 28 | 0.0151 | 4.44 | 0.8 | 0.6109 | 0.5811 | 0.5758 | 0.5748 | 0.5746 | 0.5746 | 0.5745 | 0.5745 | 0.5745 | 0.5745 |
| At Line 88, uncut (B) | 36.9438 | 28 | 0.0151 | 7.64 | 0.8 | 0.9981 | 1.0523 | 1.066 | 1.0694 | 1.0702 | 1.0704 | 1.0704 | 1.0704 | 1.0705 | 1.0705 |
| Above Line 88, cut (D) | 36.9438 | 20 | 0.0151 | 4.44 | 0.8 | 0.6765 | 0.6567 | 0.6533 | 0.6527 | 0.6526 | 0.6525 | 0.6525 | 0.6525 | 0.6525 | 0.6525 |
| Above Line 88, uncut (B) | 36.9438 | 20 | 0.0151 | 7.64 | 0.8 | 1.0693 | 1.1454 | 1.1646 | 1.1693 | 1.1704 | 1.1707 | 1.1707 | 1.1708 | 1.1708 | 1.1708 |
| Lower middle, cut (D) | 36.9438 | 20 | 0.0098 | 4.44 | 0.8 | 0.754 | 0.7462 | 0.7448 | 0.7446 | 0.7446 | 0.7445 | 0.7445 | 0.7445 | 0.7445 | 0.7445 |
| Lower middle, uncut (B) | 36.9438 | 20 | 0.0098 | 7.64 | 0.8 | 1.1918 | 1.3106 | 1.3412 | 1.3488 | 1.3507 | 1.3512 | 1.3513 | 1.3513 | 1.3513 | 1.3513 |
| Upper middle, cut (D) | 36.9438 | 20 | 0.0104 | 4.44 | 0.8 | 0.7429 | 0.7333 | 0.7316 | 0.7313 | 0.7312 | 0.7312 | 0.7312 | 0.7312 | 0.7312 | 0.7312 |
| Upper middle, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Steep 1, cut (D) | 25.0031 | 20 | 0.0441 | 4.44 | 0.8 | 0.4635 | 0.4187 | 0.4109 | 0.4094 | 0.4092 | 0.4091 | 0.4091 | 0.4091 | 0.4091 | 0.4091 |
| Steep 1, uncut (B) | 25.0031 | 20 | 0.0441 | 7.64 | 0.8 | 0.7785 | 0.7733 | 0.772 | 0.7717 | 0.7716 | 0.7716 | 0.7716 | 0.7716 | 0.7716 | 0.7716 |
| Steep 2, cut (D) | 25.0031 | 20 | 0.0405 | 4.44 | 0.8 | 0.4734 | 0.4294 | 0.4217 | 0.4203 | 0.42 | 0.4199 | 0.4199 | 0.4199 | 0.4199 | 0.4199 |
| Steep 2, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 15, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 25, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 50, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 100, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 150, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 200, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 250, uncut (B) | 36.9438 | 14 | 0.0205 | 7.64 | 0.8 | 1.0721 | 1.1453 | 1.1625 | 1.1665 | 1.1674 | 1.1676 | 1.1676 | 1.1676 | 1.1676 | 1.1676 |
| Station 275, uncut (B) | 36.9438 | 14 | 0.0224 | 7.64 | 0.8 | 1.0487 | 1.1147 | 1.1302 | 1.1338 | 1.1346 | 1.1348 | 1.1348 | 1.1348 | 1.1348 | 1.1348 |
| Station 285, uncut (B) | 36.9438 | 14 | 0.0224 | 7.64 | 0.8 | 1.0487 | 1.1147 | 1.1302 | 1.1338 | 1.1346 | 1.1348 | 1.1348 | 1.1348 | 1.1348 | 1.1348 |
| Station 300, uncut (B) | 36.9438 | 21.7778 | 0.0224 | 7.64 | 0.8 | 0.9519 | 0.992 | 1.0018 | 1.0042 | 1.0048 | 1.0049 | 1.005 | 1.005 | 1.005 | 1.005 |
| Station 310, uncut (B) | 36.9438 | 26.963 | 0.0224 | 7.64 | 0.8 | 0.9115 | 0.9401 | 0.9471 | 0.9488 | 0.9493 | 0.9494 | 0.9494 | 0.9494 | 0.9494 | 0.9494 |
| Station 320, uncut (B) | 36.9438 | 28 | 0.0151 | 7.64 | 0.8 | 0.9981 | 1.0523 | 1.066 | 1.0694 | 1.0702 | 1.0704 | 1.0704 | 1.0704 | 1.0705 | 1.0705 |
| Station 330, uncut (B) | 36.9438 | 27.4074 | 0.0151 | 7.64 | 0.8 | 1.0023 | 1.0578 | 1.0718 | 1.0752 | 1.0761 | 1.0763 | 1.0763 | 1.0764 | 1.0764 | 1.0764 |
| Station 340, uncut (B) | 36.9438 | 24.4444 | 0.0151 | 7.64 | 0.8 | 1.0254 | 1.0881 | 1.1039 | 1.1079 | 1.1088 | 1.1091 | 1.1091 | 1.1091 | 1.1091 | 1.1091 |
| Station 355, uncut (B) | 36.9438 | 20 | 0.0151 | 7.64 | 0.8 | 1.0693 | 1.1454 | 1.1646 | 1.1693 | 1.1704 | 1.1707 | 1.1707 | 1.1708 | 1.1708 | 1.1708 |
| Station 375, uncut (B) | 36.9438 | 20 | 0.0151 | 7.64 | 0.8 | 1.0693 | 1.1454 | 1.1646 | 1.1693 | 1.1704 | 1.1707 | 1.1707 | 1.1708 | 1.1708 | 1.1708 |
| Station 400, uncut (B) | 36.9438 | 20 | 0.0098 | 7.64 | 0.8 | 1.1918 | 1.3106 | 1.3412 | 1.3488 | 1.3507 | 1.3512 | 1.3513 | 1.3513 | 1.3513 | 1.3513 |
| Station 450, uncut (B) | 36.9438 | 20 | 0.0098 | 7.64 | 0.8 | 1.1918 | 1.3106 | 1.3412 | 1.3488 | 1.3507 | 1.3512 | 1.3513 | 1.3513 | 1.3513 | 1.3513 |
| Station 500, uncut (B) | 36.9438 | 20 | 0.0098 | 7.64 | 0.8 | 1.1918 | 1.3106 | 1.3412 | 1.3488 | 1.3507 | 1.3512 | 1.3513 | 1.3513 | 1.3513 | 1.3513 |
| Station 550, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 600, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 625, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 650, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 700, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 750, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 799, uncut (B) | 36.9438 | 20 | 0.0104 | 7.64 | 0.8 | 1.1742 | 1.2866 | 1.3155 | 1.3227 | 1.3244 | 1.3248 | 1.325 | 1.325 | 1.325 | 1.325 |
| Station 810, uncut (B) | 25.0031 | 20 | 0.0441 | 7.64 | 0.8 | 0.7785 | 0.7733 | 0.772 | 0.7717 | 0.7716 | 0.7716 | 0.7716 | 0.7716 | 0.7716 | 0.7716 |
| Station 850, uncut (B) | 25.0031 | 20 | 0.0441 | 7.64 | 0.8 | 0.7785 | 0.7733 | 0.772 | 0.7717 | 0.7716 | 0.7716 | 0.7716 | 0.7716 | 0.7716 | 0.7716 |
| Station 900, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 950, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 1000, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 1050, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 1100, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 1150, uncut (B) | 25.0031 | 20 | 0.0405 | 7.64 | 0.8 | 0.7953 | 0.7941 | 0.7938 | 0.7938 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 | 0.7937 |
| Station 1200, uncut (B) | 25.0031 | 20 | 0.048 | 7.64 | 0.8 | 0.7622 | 0.7531 | 0.7509 | 0.7503 | 0.7502 | 0.7502 | 0.7502 | 0.7502 | 0.7502 | 0.7502 |
| Steep reach in b=8 D | 25.0031 | 8 | 0.0441 | 4.44 | 0.8 | 0.599 | 0.5762 | 0.573 | 0.5726 | 0.5725 | 0.5725 | 0.5725 | 0.5725 | 0.5725 | 0.5725 |
| Steep reach in b=8 B | 25.0031 | 8 | 0.0441 | 7.64 | 0.8 | 0.938 | 0.9707 | 0.9778 | 0.9793 | 0.9797 | 0.9797 | 0.9798 | 0.9798 | 0.9798 | 0.9798 |
| Steep reach in b=10 D | 25.0031 | 10 | 0.0441 | 4.44 | 0.8 | 0.5645 | 0.5352 | 0.5306 | 0.5299 | 0.5298 | 0.5297 | 0.5297 | 0.5297 | 0.5297 | 0.5297 |
| Steep reach in b=10 B | 25.0031 | 10 | 0.0441 | 7.64 | 0.8 | 0.896 | 0.9196 | 0.9251 | 0.9263 | 0.9266 | 0.9267 | 0.9267 | 0.9267 | 0.9267 | 0.9267 |
| Steep reach in b=12 D | 25.0031 | 12 | 0.0441 | 4.44 | 0.8 | 0.5367 | 0.5024 | 0.4968 | 0.4958 | 0.4956 | 0.4956 | 0.4956 | 0.4956 | 0.4956 | 0.4956 |
| Steep reach in b=12 B | 25.0031 | 12 | 0.0441 | 7.64 | 0.8 | 0.8627 | 0.8783 | 0.8821 | 0.883 | 0.8832 | 0.8833 | 0.8833 | 0.8833 | 0.8833 | 0.8833 |

… (105 more rows and more columns in the original file)

… (8 more sheets in the original file: 13 Outlet pipe, 14 Line 88 cover, 15 Chute, 16 Tile Main 2, 17 Lawrence, 18 Quantities, 19 Layout, 20 Script check)

## Field7\_Drawings\_11x17.pdf

[Open the file](output/Field7_Drawings_11x17.pdf) · PDF, 496 KB

```
--- page 1 of 13 ---
HARKNESS ROAD
LARKIN DRAIN
flow
Tile Main 2, 8 in. clay
Gas Line 88, 12.75 in. steel
0+00
4+00
8+00
12+00
16+00
20+00
OS  4.9 ac
A1  5.8 ac
B1  8.9 ac
W1  21.8 ac
W2
9.6 ac
RIDGE A, sta 17+00
RIDGE B, sta 12+80
Overflow A
Overflow B
GRASSED WATERWAY
0+13 to 12+40
OUTLET PIPE
48 ft E of centerline
ROCK CHUTE
Line 88 crossing at 3+20
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
GENERAL PLAN AND INDEX
Scale: 1 in. = 300 ft
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
1 of 13
N
0
300
600
900 ft
GENERAL PLAN
SHEET INDEX
1
General plan and index
2
Basins A and B, plan
3
Waterway plan and profile, 0+00 to 6+40
4
Waterway plan and profile, 6+20 to 12+60
5
Outlet pipe profile
6
Waterway sections
7
Gas Line 88 crossing
8
Ridge and overflow details
9
Riser, tile and seep drain details
10
Rock chute and pipe outlet
11
Layout table
12
Quantities and materials
13
Sequence, dates and notes
DESIGN BASIS
Item
Value
Design storm
10-yr, 3.40 in.
Overflow storm
25-yr, 4.05 in.
Waterway, 12+00 to 8+00
25.0 cfs
Waterway, 8+00 to outlet
36.9 cfs
Pool A / Pool B
898.75 / 891.80
Ridge A / B, settled top
899.75 / 892.80
Peak pipe flow
3.7 cfs
Larkin 10-yr level at 41+20
854.70 NAVD 88
Larkin design bottom
851.00 NAVD 88
LEGEND
Staked centerline, stations in feet from Larkin Drain
Edge of grassed waterway
New outlet pipe
New slotted seep drain
Gas Line 88
Tile Main 2, 8 in. clay
4 in. tile laterals, 1998 record, not field checked
Existing contour, 1 ft, April 2026 survey
New ridge
Overflow section
READ THESE FIRST
1.
Ridges A and B and the waterway centerline stay where they are staked. Do not shift them.
2.
All elevations are NAVD 88. The county drain sheet is NGVD 29: subtract 0.56 ft from any
level on it before using it here.
3.
Gas Line 88 crosses at 3+20. No digging in the 50 ft easement (2+95 to 3+45) without the
Erie Huron inspector on site. See sheet 7.
4.
Tile Main 2 crosses at 9+40 and is the only drain for the east side. It stays in service
through the whole job. See sheet 9.
5.
Everything but permanent seed is placed 22 June to 10 July 2026. Permanent seed is a second
trip, 10 to 28 August. See sheet 13.
6.
Nothing may stick out into the Larkin Drain design section. The drain is being dipped to its
1971 bottom in October 2026.
7.
Tile laterals are drawn from the 1998 record. Expose them before grading.
8.
Call MISS DIG 811 before any digging.
BENCH MARKS
Point
Description
Northing
Easting
Elev
1
DR-14, chiseled X, drain crossing headwall
301415.8
13292690.2
861.84
2
Iron rod with cap, east of draw
302034.3
13292914.0
873.37
3
Iron rod with cap, west side
302882.6
13292723.1
904.92
4
Mag nail, Harkness Rd shoulder
303446.0
13293045.1
904.31

--- page 2 of 13 ---
890
895
900
900
905
905
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
TB-7
TB-8
TB-10
TB-11
RIDGE A
settled top 899.75
RIDGE B
settled top 892.80
OVERFLOW A
crest 898.75, 20 ft long
OVERFLOW B
crest 891.80, 28 ft long
RISER A, 17+25
plate 892.25, 5.5 in. orifice
RISER B, 13+05
plate 885.75, 5.0 in. orifice
Pool A, 10-year, 898.75
Pool B, 10-year, 891.80
10 in. HDPE, 420 ft, 1.55%
12 in. HDPE
see sheet 5
BORROW AREA, clay loam
no deeper than 2.3 ft; backfill with sand from waterway
24 in. culvert
outlet invert 899.30
South right-of-way line
Harkness Road
Waterway head,
sheet 4
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
BASINS A AND B, PLAN
Scale: 1 in. = 60 ft
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
2 of 13
N
0
60
120
180 ft
BASINS A AND B
Existing contours at 1 ft. Blue shade is the 10-year pool; fine dashes inside it are the 10-year sediment level (A 896.59, B 889.85). Red squares are the steel ridge stakes.
BASIN DATA
Basin A
Basin B
10-year pool, overflow crest
898.75
891.80
Settled ridge top
899.75
892.80
Ridge top at centerline as built, 10% high
900.29
893.29
10-year sediment level (clean out at this level)
896.59
889.85
Riser ground / orifice plate
894.75 / 892.25
888.25 / 885.75
Storage at pool, cu ft
38,600
26,600
Overflow crest, length / 25-year flow
20 ft / 28 cfs
28 ft / 44 cfs
Pool back to sediment level, hour of storm
21
21
NOTES
1.
Farmed ground drains into the pools as it does now. Do not berm the pool
edges.
2.
Ridge tops are level between the points on sheet 11. Build each 10% higher
than settled height at every station.
3.
Overflow crests are cut into undisturbed ground at the west ends. The B crest
runs 2 ft past the west stake; the ridge itself stops 31 ft short of it.
4.
Take the laterals out under both ridges and plug them with 5 ft of clay loam
each side. One on the record runs almost along ridge B and two along ridge A.
5.
Core trench under ridge B goes through the sand into clay loam, 60 ft W to 60 ft E. See
sheet 8.
6.
Seed both ridges front and back, the overflow crests, and their outlets down to the
waterway head.
7.
The borrow area is probably planted to corn. Agree the limits with Mr. Espinoza before
stripping.
8.
Put back 0.8 ft of topsoil on the borrow area and leave it draining to riser B.

--- page 3 of 13 ---
855
860
865
0+00
1+00
2+00
3+00
4+00
5+00
6+00
TB-1
TB-2
TB-3
ROCK CHUTE
sheet 10
LARKIN
DRAIN
GAS LINE 88, 12.75 in. steel
50 ft easement, 2+95 to 3+45
Grass 51 ft wide at 3+20
Grass 40 ft wide, 0+13 to 2+85
Grass 48 ft wide, 3+55 to 8+00
20 ft bottom
15 in. HDPE outlet pipe, 48 ft E of centerline
Increaser 15 x 12 in., 3+50
14 ft bottom
Pipe outlet
sheet 10
2.05%
2.24%
1.51%
0.98%
1.04%
Larkin 10-yr 854.70
1971 design bottom 851.00
Chute crest 0+13
856.90
Line 88, top 859.22 at centerline
4.07 ft cover after grading
2+70
862.17
3+20
863.29
4+00
864.50
5+50
865.97
Outlet pipe invert, 48 ft E, beyond (sheet 5)
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
WATERWAY PLAN AND PROFILE, 0+00 TO 6+40
Scale: plan 1 in. = 50 ft; profile 50 ft across, 5 ft up
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
3 of 13
N
0
50
100
150 ft
PLAN
Green solid: edge of grass. Green dashed: edge of level bottom. Contours are existing ground.
850
850
855
855
860
860
865
865
870
870
0+00
0+50
1+00
1+50
2+00
2+50
3+00
3+50
4+00
4+50
5+00
5+50
6+00
PROFILE ON CENTERLINE
Black: finished bottom. Blue: 10-year water, uncut grass. Brown dashes: gully bottom. Brown dots: field at edge of grass.
Existing CL
Finished bottom
Cut (-) fill (+)
Bottom width
855.41
857.15
+1.7
14
856.22
857.66
+1.4
14
857.35
858.68
+1.3
14
858.38
859.71
+1.3
14
859.46
860.73
+1.3
14
860.54
861.76
+1.2
14
861.56
862.84
+1.3
22
862.62
863.74
+1.1
21
863.54
864.50
+1.0
20
864.15
864.99
+0.8
20
864.70
865.48
+0.8
20
865.28
865.97
+0.7
20
865.91
866.49
+0.6
20
861.96
863.29
+1.3
28
0
50
100 ft
NOTES
1.
Tops of the cut bank meet
the field at 8:1. No
berms: side water has to
get in.
2.
Grade within 0.1 ft
elsewhere; in the Line 88
easement nothing below the
line shown and no more
than 0.05 ft above it.
3.
Compact clay loam in the
old gully in 8 in. lifts
before shaping.
4.
Finished grade includes 6
in. of topsoil.
5.
Bottom widths taper
evenly: 14 to 28 ft over
2+85 to 3+12, 28 to 20 ft
over 3+28 to 3+55.
6.
Waterway clay loam from
this sheet goes to the
ridges.

--- page 4 of 13 ---
870
875
890
7+00
8+00
9+00
10+00
11+00
12+00
TB-4
TB-5
TB-6
TB-7
RIDGE B
sheet 8
Bend, 11+90
12 in. HDPE outlet pipe
Seep drain S1
Seep drain S2
TILE MAIN 2: replace 115 ft with
8 in. SDR 35 PVC, sheet 9
Grass 40 ft wide, 9+00 to 12+00
Grass 48 ft wide to 8+00,
tapering to 40 ft at 9+00
20 ft bottom throughout
Ends of 1998 laterals, 9 each:
expose, cut back, cap
Cattails and wet ground,
8+00 to 9+50 on 21 April
1.04%
4.41%
4.05%
4.80%
Loamy fine sand on clay loam, from TB-4 to TB-7
Tile Main 2, FL 872.82 at 9+40
1.1 ft cover: replace with PVC
8+00
868.57
9+00
872.98
12+00
885.13
12+40, ends at
existing ground
Ridge B
892.80
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
WATERWAY PLAN AND PROFILE, 6+20 TO 12+60
Scale: plan 1 in. = 50 ft; profile 50 ft across, 6 ft up
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
4 of 13
N
0
50
100
150 ft
PLAN
Green solid: edge of grass. Green dashed: edge of level bottom. Contours are existing ground.
865
865
870
870
875
875
880
880
885
885
890
890
6+50
7+00
7+50
8+00
8+50
9+00
9+50
10+00
10+50
11+00
11+50
12+00
12+50
PROFILE ON CENTERLINE
Black: finished bottom. Blue: 10-year water, uncut grass. Brown dashes: gully bottom. Brown dots: field at edge of grass. Dotted fill: loamy fine sand.
Existing CL
Finished bottom
Cut (-) fill (+)
Bottom width
866.51
867.01
+0.5
20
867.06
867.53
+0.5
20
868.07
868.05
0.0
20
869.12
868.57
-0.5
20
871.16
870.78
-0.4
20
873.16
872.98
-0.2
20
875.20
875.00
-0.2
20
877.27
877.03
-0.2
20
879.30
879.06
-0.2
20
881.31
881.08
-0.2
20
883.35
883.11
-0.2
20
885.42
885.13
-0.3
20
886.90
887.05
+0.1
20
0
50
100 ft
NOTES
1.
Sand from this sheet goes
to the borrow area. Do not
use it in a ridge, in the
gully or on Line 88.
2.
Do not overcut. The grass
is holding loamy fine sand
here, at the limit of what
it can take.
3.
Keep Main 2 flowing. Pump
around it while the pipe
is changed.
4.
If a W1 lateral is running
when found, stop and call
before capping it.
5.
Finished grade includes 6
in. of topsoil.
6.
From 12+00 shape up to
meet existing ground at
12+40.
7.
If the wet ground near
8+60 is new or larger than
on 21 April, call before
digging.

--- page 5 of 13 ---
15 in. HDPE, 0.33%
15 in. HDPE, 0.33%
12 in. HDPE, 4.33%
12 in. HDPE, 1.41%
12 in. HDPE, 2.30%
OUTLET, invert 854.75
Larkin 10-yr 854.70
last 10 ft rigid, animal guard
LINE 88 at PH-5, top 860.30
pipe invert 855.80, 25 in. clear below
Increaser 15 x 12 in.
15 in. inv 855.90, 12 in. inv 856.15
862.60
866.80
S2 joins here
12 in. HDPE, 2.30%
12 in. HDPE, 5.53%
12 in. HDPE, 1.52%
10 in. HDPE, 1.55%
TILE MAIN 2, FL 873.22, new PVC here
pipe invert 871.05, 12 in. clear below
Bend 23 deg., 11+90
882.40
RISER B, 13+05
plate 885.75, 12 in. inv 884.30
10 in. inv 884.47
RISER A, 17+25
plate 892.25, inv 891.00
Ridge B
Ridge A
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
OUTLET PIPE PROFILE
Scale: 1 in. = 60 ft across, 10 ft up
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
5 of 13
PIPE P 0+00 TO P 8+80
Stationed along the pipe from its outlet in Larkin Drain. The pipe runs 48 ft E of the waterway centerline to 11+90, then bends to riser B.
850
850
860
860
870
870
P 0+00
858.7
854.75
-0+04 
P 1+00
860.7
855.08
0+96 
P 2+00
862.7
855.40
1+96 
P 3+00
864.7
855.73
2+97 
P 4+00
866.6
858.20
3+98 
P 5+00
867.6
862.53
4+98 
P 6+00
868.7
863.99
5+99 
P 7+00
869.7
865.40
7+00 
P 8+00
870.5
866.81
8+00 
Ground
Invert
CL station
0
60
120 ft
870
870
880
880
890
890
900
900
P 9+00
874.7
869.12
9+01 
P 10+00
878.8
871.94
10+01 
P 11+00
882.8
877.47
11+01 
P 12+00
886.6
882.57
12+00 
P 13+00
888.3
884.09
12+92 
P 14+00
889.6
885.81
13+91
P 15+00
891.1
887.36
14+91
P 16+00
892.7
888.92
15+91
P 17+00
894.2
890.47
16+91
Ground
Invert
CL station
PIPE P 8+70 TO RISER A
0
60
120 ft
RUNS
Run
Size
Length, ft
Flattest
Full flow, cfs
Design, cfs
Ratio
Riser A to riser B
10 in.
420
1.55%
2.96
2.02
1.5
Riser B to 3+50
12 in.
961
1.41%
4.58
3.63
1.3
3+50 to Larkin Drain
15 in.
353
0.33%
3.99
3.68
1.1
NOTES
1.
Dual-wall corrugated HDPE, smooth inside, soil-tight joints. Solid
wall, not slotted.
2.
30 in. of cover over the pipe wherever the field is farmed. Least on
the line is 31 in., at the outlet.
3.
Trench is 7 to 10 ft deep from 2+00 to 4+40. Shore or slope it. No one
in an unprotected trench over 5 ft.
4.
Bed on 4 in. of sand or pea gravel and haunch to mid-pipe. Through ridges A
and B bed and backfill with clay loam only, for 25 ft each side of the ridge
line.
5.
Reconnect every lateral the trench cuts with rigid pipe on firm bedding.
6.
Lay from the outlet up. Nothing is backfilled until inverts are checked.

--- page 6 of 13 ---
8:1
8:1
14 ft
grass 40 ft
1.5
8:1
8:1
28 ft
grass 51 ft
1.4
8:1
8:1
20 ft
grass 48 ft
1.7
8:1
8:1
20 ft
grass 40 ft
1.1
856
858
860
857
859
861
859
861
863
860
862
864
861
863
865
863
865
867
864
866
868
865
867
869
867
869
871
868
870
872
870
872
874
872
874
876
877
879
881
881
883
885
885
887
889
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
WATERWAY SECTIONS
Scale: 1 in. = 20 ft across, 5 ft up
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
6 of 13
TYPICAL SECTIONS
Looking up the waterway (north). West is left. Dimensions are level distances.
OUTLET, 0+13 TO 2+85
Shown at 1+50. Grade 2.05%. Clay loam.
AT LINE 88, 3+12 TO 3+28
Shown at 3+20. Level bottom at 863.29.
MIDDLE, 3+55 TO 8+00
Shown at 6+00. Grade 0.98 and 1.04%. Clay loam.
UPPER, 9+00 TO 12+00
Shown at 10+50. Grade 4.05%. Loamy fine sand.
Green: finished grade. Brown dashes: existing. Blue: 10-year water, uncut grass. Tan: 6 in. topsoil. The design depth shown is the 10-year depth plus 0.3 ft. Typical sections are drawn at 1 in. = 20 ft across, 4 ft up.
CROSS-SECTIONS
1 in. = 20 ft across, 5 ft up. Existing and finished grade. C = cut, F = fill at centerline.
0+50
bottom 857.66, 14 ft   F 1.4
20 W
0 
20 E
1+00
bottom 858.68, 14 ft   F 1.3
20 W
0 
20 E
2+00
bottom 860.73, 14 ft   F 1.3
20 W
0 
20 E
2+70
bottom 862.17, 14 ft   F 1.2
20 W
0 
20 E
3+20
bottom 863.29, 28 ft   F 1.3
20 W
0 
20 E
4+00
bottom 864.50, 20 ft   F 1.0
20 W
0 
20 E
5+00
bottom 865.48, 20 ft   F 0.8
20 W
0 
20 E
6+00
bottom 866.49, 20 ft   F 0.6
20 W
0 
20 E
7+00
bottom 867.53, 20 ft   F 0.5
20 W
0 
20 E
8+00
bottom 868.57, 20 ft   C 0.5
20 W
0 
20 E
8+50
bottom 870.78, 20 ft   C 0.4
20 W
0 
20 E
9+00
bottom 872.98, 20 ft   C 0.2
20 W
0 
20 E
10+00
bottom 877.03, 20 ft   C 0.2
20 W
0 
20 E
11+00
bottom 881.08, 20 ft   C 0.2
20 W
0 
20 E
12+00
bottom 885.13, 20 ft   C 0.3
20 W
0 
20 E
Only Line 88 (3+20) and Tile Main 2 (9+40) are known to cross the waterway. See sheets 7 and 9.
0
20
40
60 ft

--- page 7 of 13 ---
4.0 ft least cover
PH-1
860.10
PH-2
859.25
PH-3
859.22
PH-4
859.28
PH-5
860.30
15 in. HDPE (17.6 in. outside)
invert 855.80, outside top 857.16
25 in. clear
(24 needed)
Line 88 top + 48 in.
Level bottom 863.29, 28 ft wide
Compacted clay loam fill in old gully,
1.4 ft most (3 ft allowed)
Edge of grass, 25 ft
25 in.
50 ft easement
Line 88, 12.75 in. OD, top 860.30
Vacuum or hand dig only
within 24 in. of Line 88
Increaser at 3+50,
30 ft from Line 88
Existing ground, restored
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
GAS LINE 88 CROSSING
Scale: 1 in. = 10 ft across, 4 ft up
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
7 of 13
SECTION ALONG LINE 88 AT 3+20
Looking up the waterway (north). Top-of-pipe from five potholes, 21 April 2026; straight between them.
854
856
858
860
862
864
866
50 W
40 W
30 W
20 W
10 W
0 CL
10 E
20 E
30 E
40 E
50 E
60 E
PIPE PROFILE THROUGH THE EASEMENT, 48 FT E
1 in. = 10 ft across, 4 ft up.
854
856
858
860
862
864
866
2+80
2+90
3+00
3+10
3+20
3+30
3+40
3+50
3+60
0
10
20 ft
ERIE HURON CONDITIONS (A. Fowler, 7 May 2026) AND HOW THE WORK MEETS THEM
Condition
This design
1
48 in. cover at every point graded; fill 3 ft at most
4.01 ft least cover, at 14 ft E. 1.4 ft of fill. Nothing may be
finished below 863.29 in the easement
2
Foreign pipe under, 60 to 90 degrees, 24 in. clear
Under, 90 degrees, 25 in. clear, at pothole PH-5
3
No rock, risers, orifices, junctions or trees within 25 ft
Nearest fitting is 30 ft away. Chute is 307 ft away
4
No machine digging within 24 in.; support the pipe
Vacuum or hand dig to expose; sling Line 88 until backfill
is at its springline
5
Over 40,000 lb gross: mats or 5 ft of cover
Mats on every crossing. After grading there is 4 ft of cover in
the waterway and 4.9 ft over the pipe trench
6
14 days written notice; inspector on site in the easement
Notice by 8 June. Crossing work 25 and 26 June
ORDER OF WORK IN THE EASEMENT
1.
Inspector on site. Lay mats. Expose Line 88 at PH-5 by vacuum or hand.
2.
Trench from both sides to 24 in. from the pipe, then by hand. Lay the 15 in. pipe with no
joint within 10 ft of Line 88.
3.
Check inverts and the 24 in. clear with the inspector before backfill.
4.
Strip the gully, fill in 8 in. lifts with a plate or walk-behind roller, shape to grade.
5.
Survey finished grade on a 5 ft grid over the pipe, 30 ft W to 30 ft E. Give Erie Huron the
shots.
KEY
Finished grade
Existing ground
Lowest finished grade allowed
Line 88
New 15 in. outlet pipe
The waterway bottom cannot go lower here (cover) and its
edges cannot be built up above the field (LRM-07 7.3.4).
That is why it is 51 ft wide at this one place.
This sheet and sheet 5 are the plan and profile Erie Huron
asked for.

--- page 8 of 13 ---
Settled top 899.75
As built 10% high: 900.29 at centerline
Overflow crest 898.75, level, 20 ft
on undisturbed ground
10-year pool 898.75
Ends at ground, 112 E
Top ends 87 W, 5:1 down to crest
Settled top 892.80
As built 10% high: 893.29 at centerline
Overflow crest 891.80, level, 28 ft
on undisturbed ground
10-year pool 891.80
Ends at ground, 103 E
Top ends 79 W, 5:1 down to crest
Core trench through sand,
60 W to 60 E
12 in. pipe, clay
loam backfill
3:1
3:1
Downstream
Pool
6 ft
4.9 ft (A: 5.4)
10-year pool 891.80
Settled top 892.80 (A: 899.75)
As built 893.29 (A: 900.29)
Core trench, ridge B only: 8 ft bottom, 1:1 sides,
1 ft into clay loam, about 3.7 ft deep
Loamy fine sand
(not at ridge A)
Strip 0.8 ft
of topsoil
Pool side
12 ft level crest
Ease down to field grade,
never steeper than 5%
Existing ground
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
RIDGE AND OVERFLOW DETAILS
Scale: as noted
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
8 of 13
RIDGE A ALONG THE STAKED LINE, 17+00
Looking up the draw. 1 in. = 30 ft across, 5 ft up.
894
896
898
900
902
120 W
100 W
80 W
60 W
40 W
20 W
0 CL
20 E
40 E
60 E
80 E
100 E
120 E
RIDGE B ALONG THE STAKED LINE, 12+80
Looking up the draw. 1 in. = 30 ft across, 5 ft up.
884
886
888
890
892
894
896
120 W
100 W
80 W
60 W
40 W
20 W
0 CL
20 E
40 E
60 E
80 E
100 E
120 E
SECTION THROUGH RIDGE AT CENTERLINE (B SHOWN)
1 in. = 10 ft across, 5 ft up.
0
10
20 ft
OVERFLOW SECTION, ACROSS THE CREST
1 in. = 10 ft across, 5 ft up.
A
B
Crest elevation
898.75
891.80
Crest length
20 ft
28 ft
Crest from / to, ft W of centerline
92 / 112
84 / 112
End slopes
5:1
5:1
25-year flow / depth on crest
28 cfs / 0.7 ft
44 cfs / 0.7 ft
OVERFLOW NOTES
1.
Cut only. If fill is needed to make the crest, stop and call.
2.
Check crest with a level on a 5 ft grid: within 0.05 ft.
3.
Grass a path at least 40 ft wide from each crest down to the draw.
RIDGE NOTES
1.
Ridges stay on the steel stakes. Both end inside them.
2.
Strip 0.8 ft of topsoil under the whole ridge. Scarify 4 in.
3.
Fill is clay loam like sample S-3 (PI 17): from the waterway between 0+13 and 8+00, then from
the pool B borrow. No loamy sand, no topsoil, no frozen or wet soil.
4.
Place in 8 in. loose lifts. Compact to 95% of 112.5 lb/cu ft (standard), 14.5 to 18.5% moisture.
One density test every lift under the centerline and every 200 cu yd.
5.
Build every part of the ridge 10% higher than settled height. The red dashed line is what gets
staked.
6.
Ridge B sits on 1.8 ft of loose sand with water in it on 22 April. The core trench is what keeps
the pool from running under it. Pump it dry, show it to the inspector before refilling, and
widen it if sand shows at either end.
7.
Ridge A is on clay loam. If sand shows after stripping, core it the same way.
8.
Laterals under a ridge come out. Plug the cut ends with 5 ft of compacted clay loam.
9.
Topsoil 6 in., seed and mulch front, top and back.

--- page 9 of 13 ---
Pool 891.80
10-yr sediment 889.85
Ground 888.25
Concrete pad, 2 x 2 ft
2.5 ft
Solid cap, bolted, at settled
ridge top; orange marker post
12 in. riser, 60 sq in. of 1 in. holes
per foot, ground to pool
Solid barrel below ground
ORIFICE PLATE 885.75
5.0 in. hole, 1/4 in. galvanized
12 in. out, inv 884.30
10 in. from A,
inv 884.47
New 8 in. SDR 35 PVC, FL 872.82 at centerline, 115 ft long:
40 ft W to 75 ft E along the tile (east end is off the sheet)
Finished bottom 874.60
1.1 ft over the pipe
Adapter to clay tile
Edge of grass
Topsoil
Loamy fine sand
Clay loam
4 in. slotted tubing with sock,
invert 0.3 ft into clay loam
Clean coarse sand
to topsoil
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
RISER, TILE AND SEEP DRAIN DETAILS
Scale: as noted
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
9 of 13
RISER AND ORIFICE PLATE (B SHOWN)
1 in. = 2 ft
0
2
4 ft
Riser
A
B
Ground
894.75
888.25
Orifice plate
892.25
885.75
Orifice diameter
5.5 in.
5.0 in.
Peak flow
2.0 cfs
1.6 cfs
Pipe out, invert
891.00 (10)
884.30 (12)
Top of holes
898.75
891.80
Cap
899.75
892.80
1.
Drill the orifice round and sharp, within
1/16 in. Plate slides out from the top for
cleaning.
2.
Riser A is an end tee. Riser B is in line.
3.
The pool empties through the orifice only.
Do not add holes below ground.
TILE MAIN 2 UNDER THE WATERWAY
Along the tile, looking up the draw. 1 in. = 10 ft across, 4 ft up.
870
872
874
876
878
40 W
30 W
20 W
10 W
0 CL
10 E
20 E
30 E
40 E
1.
Main 2 drains the whole east side. Keep it running: pump from
a pit above the cut to below it, day and night, until the new
pipe is in.
2.
Lay the PVC at the old grade, 0.6%. Join to clay with flexible
adapters on firm soil. Solid pipe, no slots.
3.
Replace any cracked clay tile found at the ends until sound
tile is reached.
4.
The 12 in. outlet pipe goes under at 48 ft E with 12 in. between
them. Lay the outlet pipe first, backfill and tamp, then lay the
PVC across it.
5.
Tap seep drain S1 into the PVC at 28 ft E with a wye.
6.
Fill the old blowout hole with compacted clay loam.
SEEP DRAINS S1 AND S2
1 in. = 2 ft
1.
Both run 28 ft E of the centerline, 3 to 8 ft outside the grass edge. S1 from 11+90 to 9+67, into
Main 2. S2 from 9+50 to 8+05, then 20 ft of solid pipe to the outlet pipe at 8+00.
2.
They pick up the water that stands on the clay loam under the sand. That water kept the draw wet for
days after rain and would drown the new grass.
3.
Depth follows the top of the clay loam: about 3.1 ft at TB-6, 3.6 ft at TB-5, 2.7 ft at TB-4. Grade
follows the field, 1% or more. Bottom must not rise above the sand.
4.
West side has none. The W1 laterals end within 15 ft of the centerline every 50 ft and should do
that job. If water still shows on the west cut bank once the waterway is shaped, call.
OLD LATERALS
1.
W1 side: nine ends are drawn between 8+30 and 12+34, 13 to 15 ft W. Expose each, cut back to 25 ft
W, and plug. If one is running, stop and call: it needs an outlet, not a plug.
2.
Outlet pipe trench: seven laterals cross it between 13+39 and 16+41. Reconnect across the trench
with rigid pipe.
S1 and S2 inverts are on sheet 11.

--- page 10 of 13 ---
4:1
CREST 0+13.05
856.90
TOE -0+10.55, 851.00
at left edge of 1971 bottom
Larkin 10-year 854.70
Silt today, 852.9
1971 design section: 6 ft bottom, 1.5:1
Nothing above or inside this line
Toe key, 4 x 2 ft,
top 850.50
16 in. of D50 8 in. angular rock
on non-woven geotextile
Apron 6 ft
Field, 858.4
Old gully bottom
LARKIN DRAIN
6 ft design bottom
flow
Top of bank
14 ft
48 ft
15 in. outlet pipe, 48 ft E
first 10 ft rigid
Rock pad 6 x 6 ft, flush with bank
Crest 856.90, 14 ft wide
3:1 sides, rock to 2 ft up
Cut back 3:1 to field, grassed
Edge of grass, 40 ft wide
3:1
14 ft
2 ft
853.64 at 0+00
Geotextile under and
behind all rock
Topsoil, seed, blanket
Invert 854.75 at -0+04,
animal guard
10 ft rigid pipe, then
dual-wall HDPE, 0.33%
10-year 854.70
Rock pad, set into the bank
1971 design bank
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
ROCK CHUTE AND PIPE OUTLET
Scale: as noted
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
10 of 13
CHUTE PROFILE ON CENTERLINE
1 in. = 5 ft both ways
848
850
852
854
856
858
860
-0+25
-0+20
-0+15
-0+10
-0+05
0+00
0+05
0+10
0+15
0+20
0
5
10 ft
PLAN
1 in. = 20 ft. Up the waterway is right.
N
0
20
40 ft
CHUTE SECTION AT 0+00
1 in. = 5 ft both ways. Looking up.
PIPE OUTLET, 48 FT E
1 in. = 5 ft both ways
CHUTE DATA
Value
10-year flow
36.9 cfs
Flow per foot of crest
2.64 cfs/ft
Drop, crest to 1971 bottom
5.9 ft
Slope
4:1 (25%)
Stone size needed, with the 1.2 factor
7.3 in.
Stone size used, D50
8 in.
Thickness
16 in.
Rock, chute, key and outlet pad
75 tons
Larkin 10-year level
854.70
Waterway level at crest, 10-year
857.6
NOTES
1.
Work in the drain needs a drain use permit. J. Robinson
stakes the 1971 section before digging.
2.
Dig out the silt at the toe. The rod went 1.3 to 1.5 ft
through muck to hard bottom.
3.
Rock finishes at or behind the 1971 section line so the
October dip clears it. Backfill over the toe key with what
came out.
4.
Angular limestone or fieldstone, D50 8 in., D100 12 to 16
in., D15 4 in. or more. No broken concrete.
5.
Place rock the day the subgrade is approved. No dumping
down the slope.
6.
Bypass the drain and the gully around the work.

--- page 11 of 13 ---
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
LAYOUT TABLE
Scale: none
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
11 of 13
STAKEOUT POINTS
Michigan State Plane South (2113), international feet, NAVD 88. Station and offset from the staked centerline. East is right going up the draw.
Point
What
Station
Offset
Northing
Easting
Elev
Elevation is
A1
Ridge end, east (ties to ground)
17+00
111.5 E
303089.6
13293047.0
899.75
settled top
A2
Ridge at centerline stake
17+00
CL
303098.8
13292935.8
899.75
settled top; build to
900.29
A3
Ridge end, west (top of 5:1 end slope)
17+00
87 W
303105.9
13292849.1
899.75
settled top
A4
Overflow crest, east end
17+00
92 W
303106.3
13292844.2
898.75
crest
A5
Overflow crest, west end
17+00
112 W
303107.9
13292824.2
898.75
crest
A6
Riser A
17+25
CL
303123.7
13292937.8
892.25
orifice plate
B1
Ridge end, east (ties to ground)
12+80
103 E
302667.0
13292990.2
892.80
settled top
B2
Ridge at centerline stake
12+80
CL
302681.5
13292888.2
892.80
settled top; build to
893.29
B3
Ridge end, west (top of 5:1 end slope)
12+80
79 W
302692.7
13292810.0
892.80
settled top
B4
Overflow crest, east end
12+80
84 W
302693.4
13292805.1
891.80
crest
B5
Overflow crest, west end
12+80
112 W
302697.3
13292777.3
891.80
crest
B6
Riser B
13+05
CL
302706.3
13292891.7
885.75
orifice plate
W1
Chute toe, centerline
-0+10.55
CL
301399.5
13292749.5
851.00
top of rock
W2
Chute crest, west corner
0+13.05
7 W
301423.4
13292743.6
856.90
top of rock
W3
Chute crest, east corner
0+13.05
7 E
301422.7
13292757.6
856.90
top of rock
W4
Waterway grade point, centerline
2+70
CL
301679.6
13292764.0
862.17
finished bottom, 14 ft wide
W5
Waterway grade point, centerline
3+20
CL
301729.5
13292767.2
863.29
finished bottom, 28 ft wide
W6
Waterway grade point, centerline
4+00
CL
301809.3
13292773.2
864.50
finished bottom, 20 ft wide
W7
Waterway grade point, centerline
5+50
CL
301958.7
13292786.9
865.97
finished bottom, 20 ft wide
W8
Waterway grade point, centerline
8+00
CL
302206.8
13292817.3
868.57
finished bottom, 20 ft wide
W9
Waterway grade point, centerline
9+00
CL
302305.8
13292831.6
872.98
finished bottom, 20 ft wide
W10
Waterway grade point, centerline
12+00
CL
302602.4
13292876.7
885.13
finished bottom, 20 ft wide
W11
Waterway grade point, centerline
12+40
CL
302641.9
13292882.5
887.05
finished bottom, 20 ft wide
Point
What
Station
Offset
Northing
Easting
Elev
Elevation is
P1
Pipe outlet, end of rigid pipe
-0+04.00
48 E
301403.8
13292797.8
854.75
invert
P2
Line 88 crossing at PH-5
3+20
48 E
301726.2
13292815.1
855.80
invert
P3
15 x 12 in. increaser
3+50
48 E
301756.0
13292817.3
855.90
invert 15 in.; 12 in. is
856.15
P4
Pipe grade break
5+00
48 E
301904.3
13292829.7
862.60
invert
P5
Pipe grade break
8+00
48 E
302200.1
13292864.8
866.80
invert
P6
Under Tile Main 2
9+85
48 E
302382.6
13292891.7
871.05
invert
P7
Pipe bend, 23 degrees
11+90
48 E
302585.4
13292922.7
882.40
invert
T1
Main 2 new pipe, east end
9+90
56 E
302386.2
13292900.2
873.28
flow line
T2
Main 2 at centerline
9+40
CL
302345.3
13292837.5
872.82
flow line
T3
Main 2 new pipe, west end
9+14
31 W
302324.5
13292803.3
872.55
flow line
S1
Seep drain S1, top
11+90
28 E
302588.3
13292902.9
882.76
invert
S2
S1 into Main 2 new pipe
9+67
28 E
302367.8
13292869.2
873.27
invert
S3
Seep drain S2, top
9+50
28 E
302351.0
13292866.7
872.85
invert
S4
S2, end of slotted pipe
8+05
28 E
302207.9
13292845.7
867.81
invert
S5
S2 into outlet pipe
8+00
48 E
302200.1
13292864.8
867.55
invert of 4 in. at top of
wye
E1
Borrow area corner
13+70
75 E
302760.9
13292974.8
E2
Borrow area corner
13+70
165 E
302749.1
13293064.1
E3
Borrow area corner
14+90
165 E
302870.9
13293079.2
E4
Borrow area corner
14+90
75 E
302881.2
13292989.8
WATERWAY STAKES
Centerline every 50 ft. Grass edge is where the 8:1 side meets the field.
Station
Northing
Easting
Exist.
Finish
Half bot.
Grass W / E
0+25
301435.0
13292751.2
855.41
857.15
7.0
20 / 20
0+50
301459.9
13292752.3
856.22
857.66
7.0
20 / 20
1+00
301509.9
13292754.7
857.35
858.68
7.0
20 / 20
1+50
301559.8
13292757.2
858.38
859.71
7.0
20 / 19
2+00
301609.8
13292759.8
859.46
860.73
7.0
20 / 20
2+50
301659.7
13292762.7
860.54
861.76
7.0
20 / 20
3+00
301709.6
13292765.9
861.56
862.84
10.9
23 / 23
3+20
301729.5
13292767.2
861.96
863.29
14.0
25 / 26
3+50
301759.5
13292769.4
862.62
863.74
10.7
23 / 23
Station
Northing
Easting
Exist.
Finish
Half bot.
Grass W / E
4+00
301809.3
13292773.2
863.54
864.50
10.0
24 / 24
4+50
301859.1
13292777.4
864.15
864.99
10.0
24 / 24
5+00
301908.9
13292781.9
864.70
865.48
10.0
24 / 24
5+50
301958.7
13292786.9
865.28
865.97
10.0
24 / 23
6+00
302008.4
13292792.3
865.91
866.49
10.0
24 / 24
6+50
302058.1
13292798.0
866.51
867.01
10.0
24 / 24
7+00
302107.7
13292804.1
867.06
867.53
10.0
24 / 24
7+50
302157.3
13292810.6
868.07
868.05
10.0
23 / 23
8+00
302206.8
13292817.3
869.12
868.57
10.0
24 / 24
Station
Northing
Easting
Exist.
Finish
Half bot.
Grass W / E
8+50
302256.3
13292824.3
871.16
870.78
10.0
22 / 22
9+00
302305.8
13292831.6
873.16
872.98
10.0
20 / 20
9+50
302355.2
13292839.0
875.20
875.00
10.0
20 / 20
10+00
302404.7
13292846.5
877.27
877.03
10.0
20 / 20
10+50
302454.1
13292854.1
879.30
879.06
10.0
20 / 20
11+00
302503.5
13292861.7
881.31
881.08
10.0
19 / 19
11+50
302552.9
13292869.2
883.35
883.11
10.0
19 / 19
12+00
302602.4
13292876.7
885.42
885.13
10.0
20 / 19
1.
Check in on DR-14 (861.84) and CP 2 before staking. If they differ by more than 0.03 ft, stop.
2.
Ridge elevations are settled. Stake ridges at settled top plus 10% of the height at that station.
3.
Pipe points are inverts. Steel ridge stakes and centerline flags were set 21 April; protect them.
4.
Finished waterway elevations include 6 in. of topsoil.

--- page 12 of 13 ---
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
QUANTITIES AND MATERIALS
Scale: none
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
12 of 13
BID QUANTITIES
In place unless noted. Rounded up. Field counts are from the 1998 record and are paid as found.
Item
Quantity
Unit
Basis
1
Mobilization
1
LS
2
Erosion and sediment control during construction,
including bypass pumping of the draw and Main 2
1
LS
3
Strip and stockpile topsoil, 0.8 ft
1,830
cu yd
waterway 1,110; ridges 275; borrow 320;
overflows 125
4
Waterway excavation to 0.5 ft below finished grade
1,420
cu yd
0+13 to 8+00 clay loam 920, 8+00 to 12+40
mostly sand 495
5
Compacted clay loam fill in old gully
120
cu yd
in place
6
Core trench under ridge B, 8 ft bottom, 120 ft long
140
cu yd
excavate and refill, in place
7
Ridge A fill, compacted, built 10% high
580
cu yd
in place, from stripped ground
8
Ridge B fill, compacted, built 10% high
500
cu yd
in place, from stripped ground
9
Borrow from pool B
610
cu yd
balance after waterway clay loam is used, 15%
shrink
10
Sand and surplus soil placed in borrow area, graded
500
cu yd
11
Overflow sections A and B, shape to grade
2
each
crests 20 ft and 28 ft
12
Respread topsoil, 6 in. on seeded areas
1,240
cu yd
rest goes back on the borrow area
13
10 in. dual-wall HDPE outlet pipe
420
lin ft
riser A to riser B
14
12 in. dual-wall HDPE outlet pipe
965
lin ft
riser B to 3+50
15
15 in. dual-wall HDPE outlet pipe
345
lin ft
3+50 to rigid outlet
16
15 in. rigid outlet pipe with animal guard
10
lin ft
17
15 x 12 in. increaser and 23 degree bend
1
LS
18
Line 88 crossing: expose by vacuum or hand, support,
backfill
1
LS
inspector on site
19
Riser with orifice plate, trash cap and marker
2
each
5.5 in. at A, 5.0 in. at B
20
8 in. SDR 35 PVC for Tile Main 2, with two adapters
115
lin ft
21
4 in. slotted seep drain with sock
370
lin ft
S1 and S2
22
4 in. solid connection, S2 to outlet pipe
25
lin ft
23
Repair or reconnect 4 in. laterals cut by the pipe trench
or borrow
9
each
7 at the pipe trench, 2 in the borrow area; as
found
24
Remove 4 in. laterals under ridges, plug both sides
3
each
drawn at N 302,690; 303,090; 303,111
25
Expose, cut back and cap W1 lateral ends
9
each
as found
26
Chute and outlet-pad rock, D50 8 in., angular
75
tons
16 in. thick
27
Non-woven geotextile
140
sq yd
28
Temporary oats, 64 lb/ac, by 10 July
1.7
acre
29
Permanent Mix 3 with oats, 10 to 28 August
1.7
acre
second trip
30
Straw mulch, 2 tons/ac, anchored, two applications
4.1
tons
off the blanket
31
Short-term straw blanket, July
3,450
sq yd
waterway bottom plus 2 ft each side, 10% laps
32
Straw-coconut blanket over permanent seed, August
3,450
sq yd
same area
33
Equipment mats at Line 88
1
LS
loads over 40,000 lb
MATERIALS
Item
Requirement
Ridge and gully fill
Clay loam like S-3: PI 15 to 20, standard density 112.5 lb/cu ft at 15.5% moisture. 95% compaction.
Outlet pipe
Dual-wall corrugated HDPE, smooth inside, n 0.012, soil-tight joints. Outside diameters: 10 in. 11.4; 12
in. 14.5; 15 in. 17.6. A larger outside diameter in the 15 in. size breaks the 24 in. clear under Line
88.
Rigid outlet
10 ft of 15 in. PVC or galvanized steel, hinged animal guard, 1 in. bar spacing.
Risers
12 in. HDPE or PVC, 1 in. round holes, at least 60 sq in. per foot from ground to pool. Orifice plate
1/4 in. galvanized steel.
Main 2
8 in. SDR 35 PVC, gasketed, with flexible adapters to 8 in. clay.
Seep drain
4 in. slotted corrugated tubing with knit sock, clean coarse sand envelope.
Rock
Angular, sound, D50 8 in., D100 12 to 16 in., 16 in. thick.
Geotextile
Non-woven, 8 oz/sq yd or heavier, 12 in. laps, upstream over downstream.
July blanket
Single-net straw, biodegradable net, good for 1.5 lb/sq ft.
August blanket
Double-net straw-coconut, biodegradable net, good for 2.0 lb/sq ft. Waterway bottom plus 2 ft up each
side.
Straw
Clean small-grain straw, 2 tons/ac, crimped or tacked.
Temporary seed
Oats, 64 lb/ac.
Permanent seed
Authority Mix 3, pure live seed per acre: smooth bromegrass 12 lb, endophyte-free tall fescue 10 lb,
redtop 1 lb; with oats 32 lb.
Fertilizer
No phosphorus: soil test is 61 ppm Bray P1. No lime: pH is 6.9. Nitrogen 40 lb/ac at permanent seeding.
Potassium only if the full soil test calls for it.
SOIL BALANCE, CU YD
Quantity
Clay loam needed: ridges 1,080 + core trench 140, with 15% for shrink
1,400
From the waterway between 0+13 and 8+00, after the old gully is filled
785
From the pool B borrow area
610
Sand from the waterway above 8+00, put back in the borrow area
500
Topsoil stripped / respread on grass / back on the borrow area
1,830 / 1,240 / 590

--- page 13 of 13 ---
Detroit Straits Water Authority
Land Resources
Horizontal MI State Plane South (2113), intl ft. Vertical NAVD 88
ASH CREEK FARM, FIELD 7
Gully control: two basins, outlet pipe, waterway, rock chute
Washtenaw County, Michigan     WO 118264
SEQUENCE, DATES AND NOTES
Scale: none
at 11 x 17 in.
FOR PE REVIEW
Not for construction until sealed
Issued 22 May 2026, design standard LRM-07 Ch. 7 Rev 6
Designed by
Reviewed: I. Howell, PE
Date
Sheet
13 of 13
BEFORE THE CONTRACTOR STARTS
By
What
Who
Fri 29 May
PE review done, drawings sealed
DSWA
Mon 1 June
Sheets 5 and 7 to Erie Huron; consent takes about a week
DSWA
Mon 1 June
Drain use permit application to the Drain Commissioner; soil erosion
permit and wet-ground questions settled with the county and EGLE
DSWA
Mon 8 June
14-day written notice to Erie Huron (last day for work on 22 June)
DSWA
Fri 12 June
Contract awarded, pipe and rock ordered, test stockpile source agreed
DSWA / Contractor
Tue 16 June
MISS DIG 811 ticket (19 June is a holiday)
Contractor
CONSTRUCTION, 22 JUNE TO 10 JULY 2026
Days
Work
Mon 22 June
Mobilize. Stake. Erosion controls. Mats at Line 88. Expose W1 lateral ends and Main 2.
Tue 23 to Wed 24 June
Rock chute and pipe outlet in the Larkin bank. Drain and gully bypassed.
Thu 25 to Fri 26 June

… (the rest is in the original file)
```

## Field7\_Memo.docx

[Open the file](output/Field7_Memo.docx) · Word document, 40 KB

**MEMO**

**To:** Isabella Howell, PE; Alan Miller, Land Resources  
**From:**  
**Date:** 22 May 2026  
**Subject:** Ash Creek Farm Field 7 gully control, WO 118264: design for PE review

The job works with the ridges and centerline where they are staked. Three things did not go as hoped: the grass has to be wider than 40 ft in the middle, the basin pipe has to go to Larkin Drain, and permanent seed has to wait until August. Isabella, the decision that could change the drawings is the sheet-flow length, item 1 on page 2.

##### What is designed

| **Part**                | **Design (elevations NAVD 88)**                                                                                                                                                              |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Basin A, sta 17+00      | 10-year pool 898.75, settled ridge top 899.75, 5.5 in. orifice, 20 ft overflow at the west end                                                                                               |
| Basin B, sta 12+80      | 10-year pool 891.80, settled ridge top 892.80, 5.0 in. orifice, 28 ft overflow at the west end. The borings show wet loamy sand under this ridge, so it gets a 120 ft clay loam core trench. |
| Outlet pipe             | 10 in. A to B, 12 in. to 3+50, 15 in. to the drain; 1,734 ft in all, 48 ft east of centerline below 11+90. Peak flow 3.7 cfs.                                                                |
| Waterway, 12+40 to 0+13 | 8:1 sides, bottom 20 ft, then 28 ft at the gas line, then 14 ft. 10-year flow 25 cfs above 8+00, 37 cfs below.                                                                               |
| Rock chute, 0+13        | 14 ft wide, 4:1, 5.9 ft drop, 8 in. stone, 75 tons. Toe is set to the 1971 drain bottom, so the October dip will not undercut it.                                                            |
| Tile Main 2, 9+40       | Only 1.1 ft of cover left under the new waterway, so 115 ft is replaced in rigid PVC. It stays in service. Two seep drains dry up the draw.                                                  |

##### What would not fit, and what I did

- **Basin storage.** Holding the whole 10-year runoff plus sediment takes 80,400 cu ft at A and 57,900 at B. The site allows about 40,000 and 33,500 before water reaches the Harkness culvert limit or runs round ridge B. I routed the storm and took credit for the pipe, as 7.5.1 permits. Both pools then fit and are drained by hour 21, inside the 24-hour vegetable limit for the 2028 cucumbers.

- **Gas Line 88, 3+20.** Cover in the gully is 2.7 ft now and Erie Huron wants 4 ft. The waterway bottom cannot go lower and the sides cannot be bermed, so it widens. Least cover is 4.01 ft, which leaves the contractor no room to cut low.

- **Pipe under Line 88.** On the centerline no pipe size can clear the gas line by 24 in. and still reach the drain above its 10-year level. At pothole PH-5, 48 ft east, it clears by 25 in.

- **Larkin Drain levels.** The county sheet is on NGVD 29. I took 0.56 ft off everything on it, from the bench mark both surveys share.

- **Seed.** Mid-summer brome and fescue mostly fail, so all but the permanent seed is done by 10 July. July gets oats, straw and blanket; Mix 3 goes in on a second trip, 10 to 28 August. The manual gives no dates. These are the usual southern Michigan ones from general knowledge, so please check them against the NRCS table.

##### Answers for Lawrence

**40 ft of grass: yes on about half the length, no on the rest.** He gets 40 ft from 0+13 to 2+85 and from 9+00 to 12+00. It is 48 ft from 3+55 to 8+00 (narrowing to 40 by 9+00) and 51 ft for a short flare at the gas line. The middle is nearly flat and cannot be dug deeper without losing cover on the gas line. Held to 40 ft, the 10-year storm would stand 0.1 to 0.3 ft over the field edge. The extra grass comes to about 0.1 acre. He can hay it twice a year at 3 in. or higher, once we accept the stand at 80% cover.

**Pipe let out at the top of the grass: no.** The waterway’s own 10-year level there is 885.92, above the basin B orifice at 885.75, so the pipe would be under water and the basin would not drain as designed. The added flow would also overload the sandy reach: stress 0.022 against 0.020 lb/sq ft allowed. Fixing that takes more than 40 ft of grass where he now gets 40, and he would have about 9 hours of steady flow on hay ground after each storm. We need Erie Huron’s consent for the waterway fill either way. His east-side tile stays connected throughout.

##### Isabella: please decide or agree

1\. **Sheet-flow length.** I used the GIS overland lengths, 180 to 240 ft, as given; LRM-07 sets no limit. Current NRCS practice stops at 100 ft. At 100 ft the waterway flows rise to about 33 and 48 cfs. The pools, risers and pipe still work. The waterway above 8+00 needs a 28 ft bottom and 45 ft of grass, the gas crossing is 0.04 ft too shallow and must be redone, the overflows grow to 21 and 34 ft, and the chute stone goes up a size. I recommend the lengths as given, because 7.2.2 governs here and GIS traced them to the first swale; 100 ft is the more cautious choice. **If you want 100 ft, we need to know before anything goes to Erie Huron.**

2\. **Soil groups.** Dual-group soils count as drained only where the 1998 pattern tile is on record. W2 and the land north of Harkness count as undrained.

3\. **Ridge fill.** Gloria suggested pool B. I use clay loam from the lower waterway first, about 785 cu yd, and 610 from pool B. The waterway soil needs a compaction test first. Sand from above 8+00 stays out of the ridges.

4\. **Overflow B** runs 2 ft past the west ridge stake. The stake does not move.

5\. **Line 88 grading tolerance** of +0.05 / -0.00 ft, shot on a 5 ft grid.

6\. **Two loading assumptions.** The Harkness culvert passes the full off-site flow to basin A, and all of W2 enters at 8+00. Both are on the safe side.

##### To line up before 22 June

| **By**         | **What**                                                                                                                                                                                                                      | **Who**    |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| Fri 29 May     | Review finished and drawings sealed                                                                                                                                                                                           | Isabella   |
| Mon 1 June     | Drawing sheets 5 and 7 to Alexander Fowler; he needs about a week. Give 14 days’ written notice by **Mon 8 June** and book his inspector for 25 and 26 June.                                                                  | Alan       |
| Mon 1 June     | Ask the Drain Commissioner’s office about a permit for the chute and pipe outlet. Ask the county about a soil erosion permit, and EGLE and USDA about the cattails near 8+60. I have seen no permit on file for any of these. | Alan       |
| Before bidding | Put the August seeding trip in the contract as its own item. Agree with Lawrence on access, the 48 and 51 ft widths, and the borrow area at 13+70 to 14+90, which is probably in corn.                                        | Alan       |
| Fri 12 June    | Award, so pipe and rock can be ordered                                                                                                                                                                                        | Alan       |
| Tue 16 June    | MISS DIG ticket, ahead of the 19 June holiday                                                                                                                                                                                 | Contractor |

The window has 14 working days and no rain days. If it runs short, leave the waterway above 8+00 for the August trip. Tile laterals are drawn from the 1998 record and have to be exposed before grading.

## field7\_surface.py

[Open the file](output/field7_surface.py) · Python code, 8 KB

```
"""Field 7 gully control, WO 118264. Survey-surface work behind the design workbook.

What it does
  1. Stage-storage behind ridges A and B from the 21 April 2026 shots, ridge body left out (workbook sheet 6)
  2. Waterway and ridge earthwork, grass width along the line (sheets 10, 17, 18)
  3. Cover over the outlet pipe every 20 ft (sheet 13)
  4. Independent routing of the 10-year storm through both basins (sheet 20)
Run:  python3 field7_surface.py <survey PNEZD csv> <base dxf>
Needs numpy, scipy, ezdxf. Change the DESIGN block to follow a change in the workbook.
"""
import csv, sys, collections
from math import pi, sqrt
import numpy as np, ezdxf
from scipy.spatial import Delaunay
from scipy.interpolate import LinearNDInterpolator

# ---------------- DESIGN (ft, NAVD 88; station along staked centerline, offset + east) ----------------
PVI = [(13.05,856.90),(270,862.17),(320,863.29),(400,864.50),(550,865.97),(800,868.57),(900,872.98),(1200,885.13),(1240,887.05)]
WID = [(13.05,14),(285,14),(312,28),(328,28),(355,20),(1200,20),(1240,20)]
SIDE = 8.0; TOPSOIL = 0.5; STRIP = 0.8
BAS = dict(
  A=dict(pool=898.75, top=899.75, west=3701, east=3702, sta=1700, crest_w=(-92,-112), orifice=5.5, plate=892.25, sed=4342.5, areas=('OS','A1')),
  B=dict(pool=891.80, top=892.80, west=3281, east=3282, sta=1280, crest_w=(-84,-112), orifice=5.0, plate=885.75, sed=3003.75, areas=('B1',)))
PIPE_OFF = 48.0                                            # outlet pipe line east of centerline
PIPE = [(15,[(-4,854.75),(320,855.80),(350,855.90)]),(12,[(350,856.15),(500,862.60),(800,866.80),(985,871.05),(1190,882.40),(1305,884.30)]),(10,[(1305,884.47),(1725,891.00)])]
OD = {10:11.4, 12:14.5, 15:17.6}
AREA = dict(OS=(4.9,89.0,0.2183), A1=(5.8,82.0,0.4571), B1=(8.9,82.0,0.5397))   # ac, CN, Tc h (sheet 3)
P10 = 3.40
# -------------------------------------------------------------------------------------------------------

survey, base = sys.argv[1], sys.argv[2]
PTS = [(int(r['P']),float(r['N']),float(r['E']),float(r['Z']),r['D']) for r in csv.DictReader(open(survey))]
BYNO = {p:(e,n,z) for p,n,e,z,d in PTS}
AL = next(np.array([(p[0],p[1]) for p in e.get_points('xy')]) for e in ezdxf.readfile(base).modelspace() if e.dxf.layer=='C-ALGN' and e.dxftype()=='LWPOLYLINE')
SEG = np.diff(AL,axis=0); SL = np.hypot(*SEG.T); ST = np.r_[0,np.cumsum(SL)]

def to_xy(s,o=0.0):
    i = min(max(np.searchsorted(ST,s,'right')-1,0),len(SL)-1); u = SEG[i]/SL[i]
    return AL[i]+u*(s-ST[i])+np.array([u[1],-u[0]])*o

def to_so(E,N):
    q = np.array([E,N]); t = ((q-AL[:-1])*SEG).sum(1)/SL**2; c = np.clip(t,0,1); c[0]=min(t[0],1); c[-1]=max(t[-1],0)
    p = AL[:-1]+SEG*c[:,None]; i = np.hypot(*(q-p).T).argmin(); u = SEG[i]/SL[i]; w = q-p[i]
    return ST[i]+c[i]*SL[i], w[0]*u[1]-w[1]*u[0]

ground_codes = lambda d: d=='GS' or d.startswith(('TOB GLY','TOE GLY','STK')) or (d.startswith('CL ') and 'RD' not in d)
gp = np.array([(e,n,z) for p,n,e,z,d in PTS if ground_codes(d)])
TIN = LinearNDInterpolator(Delaunay(gp[:,:2]),gp[:,2])

rows = collections.defaultdict(dict); SECT = [0,50,100,150,200,250,300,320]+list(range(350,1251,50))+list(range(1280,2031,30))
for p,n,e,z,d in PTS:
    if ground_codes(d):
        s,o = to_so(e,n); k = min(SECT,key=lambda x:abs(x-s))
        if abs(k-s)<4: rows[k][round(o,1)] = z
K = sorted(rows); ROW = {k:np.array(sorted(rows[k].items())) for k in K}

def ground(s,o):
    """Existing ground, straight line between surveyed cross-sections."""
    s,o = np.broadcast_arrays(np.clip(np.asarray(s,float),K[0],K[-1]),np.asarray(o,float)); out = np.empty(s.shape)
    for a,b in zip(K,K[1:]):
        m = (s>=a)&(s<=b)
        if m.any():
            za = np.interp(o[m],*ROW[a].T); zz = np.interp(o[m],*ROW[b].T); out[m] = za+(zz-za)*(s[m]-a)/(b-a)
    return out

zb = lambda s: np.interp(s,*zip(*PVI)); bw = lambda s: np.interp(s,*zip(*WID))
fin = lambda s,o: zb(s)+np.maximum(np.abs(o)-bw(s)/2,0)/SIDE
def edge(s,side):
    o = np.arange(bw(s)/2,75,.25); k = np.where((fin(s,o)>=ground(s,side*o)-1e-6)&(o>=8.5))[0]; return o[k[0]]

def stage(b,dx=2.0):
    W,E = np.array(BYNO[b['west']][:2]),np.array(BYNO[b['east']][:2]); L = np.hypot(*(E-W)); u = (E-W)/L; n = np.array([-u[1],u[0]]); n = n if n[1]>0 else -n
    A,B = np.meshgrid(np.arange(-70,L+70,dx)+dx/2,np.arange(0,420,dx)+dx/2); Z = TIN(W[0]+A*u[0]+B*n[0],W[1]+A*u[1]+B*n[1])
    face = b['top']-np.maximum(B-3,0)/3; net = np.where(np.isnan(Z),np.nan,np.fmax(Z,face)); out = []
    for z in np.arange(np.nanmin(Z)//.1*.1,b['top']+.05,.1):
        h = np.where(np.isnan(net),0,np.maximum(z-net,0)); g = np.where(np.isnan(Z),0,np.maximum(z-Z,0)); out.append((z,(h>0).sum()*dx*dx,g.sum()*dx*dx,h.sum()*dx*dx))
    return np.array(out)

print('1. STAGE-STORAGE  el, area sq ft, natural cu ft, net of ridge cu ft'); STG = {}
for k,b in BAS.items():
    STG[k] = stage(b); print(' Basin',k,' net at pool %.2f = %.0f cu ft'%(b['pool'],np.interp(b['pool'],STG[k][:,0],STG[k][:,3])))
    for r in STG[k][::5]: print('   %.1f %8.0f %8.0f %8.0f'%tuple(r))

print('2. WATERWAY EARTHWORK, cu yd, after stripping 0.8 ft, to 0.5 ft below finished grade'); oo = np.arange(-40,40.01,.5)
def earth(a,b):
    t = collections.Counter()
    for s in np.arange(a+2.5,b,5.):
        g = ground(s,oo); l,r = edge(s,-1),edge(s,1); m = (oo>=-l)&(oo<=r); strip = np.where(np.abs(oo)>6,STRIP,0)*m; d = (g-strip-fin(s,oo)+TOPSOIL)*m; w = 2.5/27
        t['strip']+=strip.sum()*w; t['cut']+=np.maximum(d,0).sum()*w; t['fill']+=np.maximum(-d,0).sum()*w; t['acres']+=(l+r)*5/43560; t['acres over 40 ft']+=max(l+r-40,0)*5/43560; t['bottom+4 sq yd']+=(bw(s)+4)*5/9
    return {k:round(float(v),3) for k,v in t.items()}
for a,b in ((13.05,800),(800,1240),(13.05,1240)): print('  %.0f to %.0f'%(a,b),earth(a,b))
print('  grass width:',' '.join('%d:%.1f'%(s,edge(s,-1)+edge(s,1)) for s in list(range(25,1201,50))+[320,330]))
for k,b in BAS.items():
    vol = foot = 0.; half = np.arange(-40,40,.5); we = b['crest_w'][0]+5
    for x in np.arange(we,130,1.):
        g = ground(b['sta']+half,x); h = b['top']-g[80]
        if h<=0: break
        top = b['top']-np.maximum(np.abs(half)-3,0)/3; m = top>g; built = b['top']+.1*h-np.maximum(np.abs(half)-3,0)*1.1/3
        vol += np.where(m,built-g+STRIP,0).sum()*.5; foot += m.sum()*.5
    print('  ridge',k,'fill built 10%% high %.0f cu yd, footprint %.0f sq ft'%(vol/27,foot))

print('3. OUTLET PIPE COVER'); low = (9,0)
for D,run in PIPE:
    for s in np.arange(run[0][0],run[-1][0]+.1,20.):
        o = PIPE_OFF if s<=1190 else max(0,PIPE_OFF*(1305-s)/115); inv = np.interp(s,*zip(*run)); c = float(ground(max(s,0),o))-(inv-(OD[D]-D)/24+OD[D]/12); low = min(low,(c,s))
print('  least cover %.2f ft near station %.0f'%low)

print('4. ROUTING CHECK')
M = np.array([[0,0],[2,.022],[4,.048],[6,.080],[7,.098],[8,.120],[8.5,.133],[9,.147],[9.5,.163],[9.75,.172],[10,.181],[10.5,.204],[11,.235],[11.5,.283],[11.75,.357],[12,.663],[12.5,.735],[13,.772],[13.5,.799],[14,.820],[16,.880],[20,.952],[24,1.]])
U = np.array([[0,0],[.1,.03],[.2,.1],[.3,.19],[.4,.31],[.5,.47],[.6,.66],[.7,.82],[.8,.93],[.9,.99],[1,1],[1.1,.99],[1.2,.93],[1.3,.86],[1.4,.78],[1.5,.68],[1.6,.56],[1.7,.46],[1.8,.39],[1.9,.33],[2,.28],[2.2,.207],[2.4,.147],[2.6,.107],[2.8,.077],[3,.055],[3.2,.04],[3.4,.029],[3.6,.021],[3.8,.015],[4,.011],[4.5,.005],[5,0]])
dt = .05; T = np.arange(0,60+dt/2,dt)
def hydrograph(a):
    ac,cn,tc = AREA[a]; S = 1000/cn-10; p = np.interp(T,*M.T)*P10; q = np.where(p>.2*S,(p-.2*S)**2/(p+.8*S),0); Tp = dt/2+.6*tc
    u = np.interp(np.arange(0,5*Tp+dt,dt)/Tp,*U.T); u *= ac*3630/(u.sum()*dt*3600); return np.convolve(np.diff(q,prepend=0),u)[:len(T)]
for k,b in BAS.items():
    I = sum(hydrograph(a) for a in b['areas']); el,vo = STG[k][:,0],STG[k][:,3]; z0 = np.interp(b['sed'],vo,el); ar = pi*(b['orifice']/12)**2/4
    qo = lambda z: .6*ar*sqrt(max(64.4*(z-b['plate']),0)); V=b['sed']; O=0.; rec=[(z0,V,0.)]
    for i in range(1,len(T)):
        rhs = V+((I[i]+I[i-1])/2-O/2)*dt*3600; g = lambda v: v+qo(np.interp(v,vo,el))*dt*1800-rhs
        if g(b['sed'])>=0: V,z,O = b['sed'],z0,min(qo(z0),(I[i]+I[i-1])/2)
        else:
            lo,hi = b['sed'],vo[-1]
            for _ in range(50):
                m = (lo+hi)/2; lo,hi = (m,hi) if g(m)<0 else (lo,m)
            V=(lo+hi)/2; z=np.interp(V,vo,el); O=qo(z)
        rec.append((z,V,O))
    rec = np.array(rec); print('  Basin %s: inflow %.2f cfs, sediment el %.2f, peak pool %.2f, orifice %.2f cfs, back to sediment at hour %.1f'%(k,I.max(),z0,rec[:,0].max(),rec[:,2].max(),T[np.where(rec[:,1]>b['sed']+1)[0][-1]]))
```
