# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ET-0417\_calc\_sheet\_revA.xlsx

[Open the file](output/ET-0417_calc_sheet_revA.xlsx) · Excel workbook, 51 KB

**Sheet: Summary**

| ET-0417 Rev A  Calculation sheet: summary of checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |
| Designed: Logan Spencer, Robotics Engineering, 02/19/2026 | Checked: |   |   |   |   |
| Check | Governing part or item | Actual | Limit | Result | Clause |
| Lowest factor S, top horizontal | TT-3072-P | 4.3014 | 2 | OK | 2.3 |
| Lowest factor S, top vertical | TT-3072-P | 2.1507 | 2 | OK | 2.4 |
| Leveler side load, N | TT-3072-P | 59.9805 | 95 | OK | 2.5 |
| Tool plus part, kg | TT-3072-P | 45.8237 | 51 | OK | 2.6 |
| J4/J5 moment, top horizontal, N·m | TT-2026-S | 4.1535 | 232 | OK | 2.6 |
| J4/J5 moment, top vertical, N·m | TT-3072-P | 208.719 | 232 | OK | 2.6 |
| J4/J5 moment, any tilt and direction, N·m | TT-3072-P | 208.72 | 232 | OK | 2.6 |
| J6 moment, N·m | TT-2026-S | 4.1535 | 120 | OK | 2.6 |
| J4/J5 load inertia, kg·m² | TT-3072-P | 14.8142 | 24 | OK | 2.6 |
| J6 load inertia, kg·m² | TT-3072-P | 11.9826 | 14.4 | OK | 2.6 |
| Cup to edge, hole or cutout, mm | TT-2026-S | 15 | 10 | OK | 3.3 |
| Active cups | TT-2026-S | 4 | 4 | OK | 3.4 |
| Cup centroid to part CG, Y, mm | TT-2026-S | 51 | 60 | OK | 3.4 |
| Part end beyond nearest active cup, mm | TT-3072-P | 489.5 | 500 | OK | 3.5 |
| Press down, mm, against half of leveler stroke | LC-14-25 | 8 | 12.5 | OK | 3.6 |
| Racking edge to nearest tool part, mm | TT-2026-S | 117 | 115 | OK | CDS-14 6 |
| Evacuation time, s | Zone B (longer tubes) | 0.3404 | 0.5 | OK | 4.3 |
| Air use, both ejectors, L/min | VE-15-NO, 2 | 208 | 300 | OK | 4.4 |
| Flange face to face of top, end of press, mm | All | 153 | 140 | OK | CDS-14 7 |
| Flange face to face of top, gripped, mm | All | 156 | 250 | OK | CDS-14 7 |
| Tool envelope X, mm | Cup OD, zone B | 936 | 1200 | OK | CDS-14 7 |
| Tool envelope Y, mm | Cup OD | 376 | 600 | OK | CDS-14 7 |
| Frame deflection at outermost cup, mm | Zone B cup, top vertical | 0.7253 | 1 | OK | 5.3 |
| Flange screw engagement, mm, minimum | M8x30 | 9.5 | 8 | OK | 5.2 |
| Flange screw engagement, mm, maximum | M8x30 | 9.5 | 12 | OK | CDS-14 4 |
| ALL CHECKS |   |   |   | OK |   |
| Tool mass, kg |   | 13.4237 |   |   |   |

**Sheet: Inputs**

| 1  Inputs |   |   |   |
|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |
| Item | Value | Unit | Source |
| LOADS |   |   |   |
| Gravity | 9.81 | m/s² | ES-27 2.1 |
| Peak acceleration | 5 | m/s² | CDS-14 section 3 |
| Factor S | 2 | - | ES-27 2.2 |
| Friction, HPL dry no film, HNBR cup | 0.5 | - | ES-27 Table 1. Face is dry HPL, no film, TT-FAM-014 note 3 |
| ROBOT |   |   |   |
| Rated payload | 60 | kg | CDS-14 section 2 |
| J4/J5 moment rating | 290 | N·m | CDS-14 section 2 |
| J6 moment rating | 150 | N·m | CDS-14 section 2 |
| J4/J5 inertia rating | 30 | kg·m² | CDS-14 section 2 |
| J6 inertia rating | 18 | kg·m² | CDS-14 section 2 |
| Usable share of payload | 0.85 | - | ES-27 2.6 |
| Usable share of moment and inertia | 0.8 | - | ES-27 2.6 |
| J5 axis to flange face | 175 | mm | CDS-14 section 2 |
| CUP, LEVELER, BRACKET |   |   |   |
| Cup VC-1280 holding force at -60 kPa | 258 | N | Crib list, Cups |
| Cup loaded OD | 86 | mm | Crib list, Cups |
| Cup free height H | 31 | mm | Crib list, Cups |
| Cup stroke Z | 5 | mm | Crib list, Cups |
| Cup internal volume | 28 | cm³ | Crib list, Cups |
| Leveler LC-14-25 stroke S | 25 | mm | Crib list, Levelers |
| Leveler seat length A, free | 62 | mm | Crib list, Levelers |
| Leveler head B above mount face, free | 48 | mm | Crib list, Levelers |
| Leveler max side load | 95 | N | Crib list, Levelers |
| Bracket LB-40B thickness T | 10 | mm | Crib list, Brackets |
| Bracket LB-40B offset C | 45 | mm | Crib list, Brackets |
| GEOMETRY OF THE TOOL (design choice) |   |   |   |
| Adapter plate thickness, flange face to rail | 18 | mm | Sheet 3 |
| Rail depth | 40 | mm | Crib list, Frame |
| Rail C/L from flange axis, Y | 100 | mm | Sheet 1 |
| Zone A cups, \|X\| | 250 | mm | Sheet 1 |
| Zone B cups, \|X\| | 425 | mm | Sheet 1 |
| All cups, \|Y\| = rail C/L + bracket offset C | 145 | mm | Formula |
| Cross rail C/L, \|X\| | 390 | mm | Sheet 1 |
| Last plate to rail screw, \|X\| | 90 | mm | Sheet 3 |
| CELL |   |   |   |
| Programmed press down | 8 | mm | CDS-14 section 3 |
| Pick dwell | 0.5 | s | CDS-14 section 3 |
| Comb clearance, racking edge to tool | 115 | mm | CDS-14 section 6 |
| Flange to top, minimum | 140 | mm | CDS-14 section 7 |
| Flange to top, maximum | 250 | mm | CDS-14 section 7 |
| Air available at tool | 300 | L/min | CDS-14 section 8 |
| LAYOUT RULES |   |   |   |
| Cup OD to edge, hole or cutout, minimum | 10 | mm | ES-27 3.3 |
| Cup centroid to part CG, maximum each axis | 60 | mm | ES-27 3.4 |
| Part end beyond nearest active cup, maximum | 500 | mm | ES-27 3.5 |
| Active cups, minimum | 4 | - | ES-27 3.4 |
| STACK HEIGHTS FROM FLANGE FACE (+Z) |   |   |   |
| Cup face, free | 161 | mm | First contact with the top |
| Face of top at end of press down | 153 | mm | Robot pick height |
| Face of top, gripped and lifted | 156 | mm | Springs extended by the weight, cup drawn down by Z |
| Leveler head at end of press | 2 | mm | Positive = in front of the flange face |

**Sheet: Parts**

| 2  Part data, center of gravity and inertia |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |
| Item | TT-2026-S | TT-2436-G | TT-2460-G | TT-2460-P | TT-3072-P | TT-3060-TZ |
| Length L, X | 660 | 914 | 1524 | 1524 | 1829 | 1524 |
| Depth D, Y | 508 | 610 | 610 | 610 | 762 | 660 |
| Thickness | 20.7 | 30.3 | 30.3 | 30.3 | 30.3 | 30.3 |
| WT MAX, kg | 5.6 | 13.3 | 22.1 | 21.4 | 32.4 | 18.1 |
| Top edge length (trapezoid), else = L | 660 | 914 | 1524 | 1524 | 1829 | 762 |
| Hole Ø60: quantity | 0 | 1 | 2 | 0 | 2 | 0 |
| Hole \|X\| from C/L | 0 | 0 | 635 | 0 | 762 | 0 |
| Hole Y from racking edge | 0 | 545 | 545 | 0 | 697 | 0 |
| Cutout length X | 0 | 0 | 0 | 280 | 280 | 0 |
| Cutout lower edge Y | 0 | 0 | 0 | 400 | 552 | 0 |
| Cutout upper edge Y | 0 | 0 | 0 | 520 | 672 | 0 |
| Outline area, mm² | 335280 | 557540 | 929640 | 929640 | 1393698 | 754380 |
| Outline CG, Y | 254 | 305 | 305 | 305 | 381 | 293.333 |
| Holes area, mm² | 0 | 2827.43 | 5654.87 | 0 | 5654.87 | 0 |
| Cutout area, mm² | 0 | 0 | 0 | 33600 | 33600 | 0 |
| Net area, mm² | 335280 | 554713 | 923985 | 896040 | 1,354,443.13 | 754380 |
| Part CG from racking edge, Y | 254 | 303.777 | 303.531 | 299.188 | 373.95 | 293.333 |
| Second moment about CG, X axis, mm⁴ | 7210308160 | 17,124,059,714.12 | 28,497,600,892.84 | 27,948,756,851.35 | 64,970,355,629.50 | 26369772000 |
| Second moment about C/L, Y axis, mm⁴ | 12170664000 | 38,813,254,314.15 | 177,648,506,719.04 | 179710442720 | 385,017,050,791.92 | 91255462650 |
| Ixx about part CG, kg·m² | 0.1206 | 0.4116 | 0.6833 | 0.6691 | 1.5567 | 0.6341 |
| Iyy about part CG, kg·m² | 0.2035 | 0.9316 | 4.2507 | 4.2936 | 9.2126 | 2.1909 |
| Izz about part CG, kg·m² | 0.3237 | 1.3412 | 4.9306 | 4.9595 | 10.7643 | 2.8222 |
| Source: TT-FAM-014 Rev C. Corner radii are neglected in area, CG and inertia (effect on CG under 0.5 mm). CG X = 0 for every part; parts are symmetrical about C/L. |   |   |   |   |   |   |

**Sheet: Layout**

| 3  Cup layout, pick position and clearances (ES-27 Section 3, CDS-14 Section 6) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |
| Pick position and zones | TT-2026-S | TT-2436-G | TT-2460-G | TT-2460-P | TT-3072-P | TT-3060-TZ |
| Racking edge to flange axis, Y | 305 | 305 | 305 | 305 | 375 | 305 |
| C/L to flange axis, X | 0 | 0 | 0 | 0 | 0 | 0 |
| Zone A on (1 = on) | 1 | 1 | 1 | 1 | 1 | 1 |
| Zone B on (1 = on) | 0 | 0 | 1 | 1 | 1 | 1 |
| Active cup OD to nearest edge, hole or cutout, mm | TT-2026-S | TT-2436-G | TT-2460-G | TT-2460-P | TT-3072-P | TT-3060-TZ |
| A1  (+250, +145) | 15 | 117 | 117 | 67 | 71.56 | 167 |
| A2  (-250, +145) | 15 | 117 | 117 | 67 | 71.56 | 167 |
| A3  (-250, -145) | 37 | 117 | 117 | 117 | 187 | 117 |
| A4  (+250, -145) | 37 | 117 | 117 | 117 | 187 | 117 |
| B1  (+425, +145) | idle | idle | 117 | 117 | 199 | 23.883 |
| B2  (-425, +145) | idle | idle | 117 | 117 | 199 | 23.883 |
| B3  (-425, -145) | idle | idle | 117 | 117 | 187 | 117 |
| B4  (+425, -145) | idle | idle | 117 | 117 | 187 | 117 |
| Result | TT-2026-S | TT-2436-G | TT-2460-G | TT-2460-P | TT-3072-P | TT-3060-TZ |
| Smallest distance, mm | 15 | 117 | 117 | 67 | 71.56 | 23.883 |
| not less than 10 | OK | OK | OK | OK | OK | OK |
| Active cups | 4 | 4 | 8 | 8 | 8 | 8 |
| at least 4 | OK | OK | OK | OK | OK | OK |
| Cup centroid to part CG, X | 0 | 0 | 0 | 0 | 0 | 0 |
| Cup centroid to part CG, Y | 51 | 1.2233 | 1.4688 | 5.8122 | 1.0498 | 11.6667 |
| each within 60 | OK | OK | OK | OK | OK | OK |
| Part end beyond nearest active cup, X | 80 | 207 | 337 | 337 | 489.5 | 337 |
| not more than 500 | OK | OK | OK | OK | OK | OK |
| Racking edge to nearest tool part, mm | 117 | 117 | 117 | 117 | 187 | 117 |
| not less than 115 | OK | OK | OK | OK | OK | OK |
| Cup coordinates are tool X, Y from the flange axis (CDS-14 section 4). At pick, tool +X is downstream and +Y is away from the fence. |   |   |   |   |   |   |
| The lowest point of the tool at cart load is the loaded OD of the -Y cup row. Brackets, rails, plate and ejectors are all higher. |   |   |   |   |   |   |
| Both zones are symmetrical about the flange axis, so the centroid of the active cups is always on the axis. |   |   |   |   |   |   |
| Part ends use the full nominal length. The trapezoid ends are measured to the theoretical sharp corner. |   |   |   |   |   |   |

**Sheet: Holding**

| 4  Holding force and leveler side load (ES-27 2.2 to 2.5) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |
| Item | TT-2026-S | TT-2436-G | TT-2460-G | TT-2460-P | TT-3072-P | TT-3060-TZ |
| WT MAX, kg | 5.6 | 13.3 | 22.1 | 21.4 | 32.4 | 18.1 |
| Active cups n | 4 | 4 | 8 | 8 | 8 | 8 |
| Available holding force, n x cup force, N | 1032 | 1032 | 2064 | 2064 | 2064 | 2064 |
| Required, top horizontal, m(g+a)S, N | 165.872 | 393.946 | 654.602 | 633.868 | 959.688 | 536.122 |
| Actual S, top horizontal | 12.4433 | 5.2393 | 6.3061 | 6.5124 | 4.3014 | 7.6997 |
| S at least 2.0 | OK | OK | OK | OK | OK | OK |
| Required, top vertical, m(g+a)S/µ, N | 331.744 | 787.892 | 1309.2 | 1267.74 | 1919.38 | 1072.24 |
| Actual S, top vertical | 6.2217 | 2.6196 | 3.1531 | 3.2562 | 2.1507 | 3.8499 |
| S at least 2.0 | OK | OK | OK | OK | OK | OK |
| Side load per leveler, m(g+a)/n, N | 20.734 | 49.2433 | 40.9126 | 39.6168 | 59.9805 | 33.5076 |
| Leveler limit, N | 95 | 95 | 95 | 95 | 95 | 95 |
| within limit | OK | OK | OK | OK | OK | OK |
| Four cups would not hold TT-3060-TZ with the top vertical: required force in B11:G11 exceeds 4 x 258 = 1032 N for the last four part numbers. They need both zones. |   |   |   |   |   |   |
| Press down share of leveler stroke (limit 0.50) | 0.32 | OK |   |   |   |   |

**Sheet: BOM\_Mass**

| 5  Tool mass roll-up, item by item from the BOM on sheet 1 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |   |   |   |   |
| Item | Crib no. | Description | Qty | Unit | Material | Unit mass g | Mass kg | Crib avail | Short? (buy) | Note |
| 1 | PL-6061-25 | ADAPTER PLATE. MAKE 1 PER SHEET 3 FROM 1 BLANK 300x300x25.4 | 1 | EA | 6061-T651 | 2548.5 | 2.5485 | 4 | No | Finished mass, 2700 kg/m³ |
| 2 | PL-6061-13 | MANIFOLD BRACKET. MAKE 2 PER SHEET 4 FROM 1 BLANK 300x300x12.7 | 1 | EA | 6061-T651 | 268.357 | 0.2684 | 2 | No | Finished mass of the 2 brackets |
| 3 | XR-40L | T-SLOT RAIL 40x40 LIGHT, MAIN. CUT 910 ±0.5 (SEE NOTE 8) | 2 | PC | 6063-T6 | 1383.2 | 2.7664 | 24.4 | No | Avail = 4 bars x 6.1 m. Both items from 1 bar |
| 4 | XR-40L | T-SLOT RAIL 40x40 LIGHT, CROSS. CUT 160 ±0.5 (SEE NOTE 8) | 2 | PC | 6063-T6 | 243.2 | 0.4864 | 24.4 | No | Avail = 4 bars x 6.1 m. Both items from 1 bar |
| 5 | JP-40T | JOINING PLATE, T, 40 SERIES, 120x80x6 | 4 | EA | 6061-T6 | 118 | 0.472 | 6 | No |   |
| 6 | EC-40 | END CAP 40x40, BLACK | 4 | EA | PA | 8 | 0.032 | 40 | No |   |
| 7 | LB-40B | LEVELER BRACKET, FLAT, 40 SERIES, FOR LC-14 | 8 | EA | CRIB STD | 118 | 0.944 | 16 | No |   |
| 8 | LC-14-25 | LEVEL COMPENSATOR, STD, 25 STROKE, WITH 2 NUTS | 8 | EA | CRIB STD | 208 | 1.664 | 12 | No |   |
| 9 | VC-1280 | CUP FLAT, CLEATED Ø80, NON-MARKING, G1/4 F | 8 | EA | HNBR | 82 | 0.656 | 12 | No |   |
| 10 | VE-15-NO | COMPACT EJECTOR 1.5 NO, CHECK VALVE, SWITCH, BLOW-OFF | 2 | EA | CRIB STD | 410 | 0.82 | 3 | No |   |
| 11 | FT-N38 | DOUBLE NIPPLE G3/8 M x G3/8 M | 2 | EA | BRASS | 38 | 0.076 | 12 | No |   |
| 12 | FT-F38-100 | VACUUM FILTER 100 µm, G3/8 F x G3/8 M | 2 | EA | CRIB STD | 88 | 0.176 | 4 | No |   |
| 13 | DM-4-38 | VACUUM DISTRIBUTOR, 4 WAY, G3/8 F x 4X G1/4 F | 2 | EA | ALUMINUM | 170 | 0.34 | 5 | No |   |
| 14 | FT-E14-8 | PUSH-IN ELBOW, SWIVEL, G1/4 M x 8 (8 LEVELER, 2 EJECTOR P) | 10 | EA | CRIB STD | 21 | 0.21 | 40 | No |   |
| 15 | FT-S14-8 | PUSH-IN STRAIGHT, G1/4 M x 8 (DISTRIBUTOR OUTLETS) | 8 | EA | CRIB STD | 16 | 0.128 | 50 | No |   |
| 16 | FT-Y10-8 | PUSH-IN Y, 10 TO 2x 8, AIR SUPPLY SPLIT | 1 | EA | CRIB STD | 24 | 0.024 | 9 | No |   |
| 17 | TB-8PU | TUBE PU Ø8 x Ø5.5 BLUE. CUT LIST ON SHEET 2 | 6 | m | PU | 32 | 0.192 | 90 | No |   |
| 18 | TC-8 | TUBE CLIP, SNAP-IN, SLOT 8 | 16 | EA | CRIB STD | 3 | 0.048 | 80 | No |   |
| 19 | CB-Y8-55 | Y CABLE, M12-8 M TO 2x M12-5 F, 1 m | 1 | EA | CRIB STD | 110 | 0.11 | 3 | No |   |
| 20 | TN-8-M8 | T-NUT, DROP-IN, SLOT 8, M8 | 48 | EA | STEEL | 11 | 0.528 | 200 | No |   |
| 21 | TN-8-M5 | T-NUT, DROP-IN, SLOT 8, M5 | 4 | EA | STEEL | 10 | 0.04 | 120 | No |   |
| 22 | SH-M8x16 | SHCS M8x16 (JOINING PLATES) | 20 | EA | 12.9 | 12 | 0.24 | 120 | No |   |
| 23 | SH-M8x20 | SHCS M8x20 (LEVELER BRACKETS) | 16 | EA | 12.9 | 14 | 0.224 | 180 | No |   |
| 24 | SH-M8x25 | SHCS M8x25 (MANIFOLD BRACKETS TO RAIL) | 4 | EA | 12.9 | 15 | 0.06 | 140 | No |   |
| 25 | SH-M8x30 | SHCS M8x30 (6 FLANGE, 8 PLATE TO RAILS) | 14 | EA | 12.9 | 17 | 0.238 | 90 | No |   |
| 26 | SH-M5x16 | SHCS M5x16 (TAG) | 2 | EA | 8.8 Zn | 4 | 0.008 | 200 | No |   |
| 27 | SH-M5x40 | SHCS M5x40 (DISTRIBUTORS TO BRACKETS) | 4 | EA | 8.8 Zn | 8 | 0.032 | 90 | No |   |
| 28 | SH-M5x45 | SHCS M5x45 (EJECTORS TO CROSS RAILS) | 4 | EA | 8.8 Zn | 9 | 0.036 | 90 | No |   |
| 29 | LW-M8 | WASHER, WEDGE-LOCK PAIR, M8 (FLANGE SCREWS) | 6 | EA | STEEL Zn | 3 | 0.018 | 150 | No |   |
| 30 | FW-M8 | FLAT WASHER M8 (8 PLATE TO RAIL, 4 MANIFOLD BRACKET) | 12 | EA | STEEL Zn | 2 | 0.024 | 400 | No |   |
| 31 | DP-8x24 | DOWEL PIN Ø8 m6 x 24 | 1 | EA | HARDENED | 9 | 0.009 | 24 | No |   |
| 32 | TG-ET | TOOL TAG, ENGRAVED, 60x25. TEXT IN NOTE 7 | 1 | EA | ANOD. AL | 5 | 0.005 | 12 | No |   |
|   |   | TOOL MASS, kg |   |   |   |   | 13.4237 |   |   |   |
| Unit masses and availability: EOAT crib list, export 02/09/2026. Avail = on hand less reserved. No item is short, so nothing has to be bought. |   |   |   |   |   |   |   |   |   |   |

**Sheet: CG\_Inertia**

| 6  Tool center of gravity and inertia in tool coordinates (origin at flange face) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Group | Qty | Unit mass g | Mass kg | \|X\| | \|Y\| | Z | Paired 1 = yes | Size X | Size Y | Size Z | Ixx | Iyy | Izz |
| 1 | Adapter plate | 1 | 2548.5 | 2.5485 | 0 | 0 | 9 | 1 | 220 | 240 | 18 | 0.0125 | 0.0106 | 0.0225 |
| 2 | Manifold brackets | 2 | 134.179 | 0.2684 | 215 | 73.7 | 35 | 1 | 90 | 12.7 | 48 | 0.0018 | 0.013 | 0.014 |
| 3 | Main rails | 2 | 1383.2 | 2.7664 | 0 | 100 | 38 | 1 | 910 | 40 | 40 | 0.0324 | 0.1953 | 0.2189 |
| 4 | Cross rails | 2 | 243.2 | 0.4864 | 390 | 0 | 38 | 1 | 40 | 160 | 40 | 0.0018 | 0.0748 | 0.0751 |
| 5 | Joining plates | 4 | 118 | 0.472 | 390 | 87 | 15 | 1 | 120 | 80 | 6 | 0.0039 | 0.0725 | 0.0762 |
| 6 | End caps | 4 | 8 | 0.032 | 456 | 100 | 38 | 1 | 3 | 40 | 40 | 0.0004 | 0.0067 | 0.007 |
| 7 | Leveler brackets, zone A | 4 | 118 | 0.472 | 250 | 126 | 63 | 1 | 50 | 92 | 10 | 0.0097 | 0.0315 | 0.0374 |
| 7 | Leveler brackets, zone B | 4 | 118 | 0.472 | 425 | 126 | 63 | 1 | 50 | 92 | 10 | 0.0097 | 0.0872 | 0.0932 |
| 8 | Levelers, zone A | 4 | 208 | 0.832 | 250 | 145 | 70 | 1 | 20 | 20 | 120 | 0.0226 | 0.0571 | 0.0695 |
| 8 | Levelers, zone B | 4 | 208 | 0.832 | 425 | 145 | 70 | 1 | 20 | 20 | 120 | 0.0226 | 0.1554 | 0.1678 |
| 9 | Cups, zone A | 4 | 82 | 0.328 | 250 | 145 | 143 | 1 | 70 | 70 | 26 | 0.0138 | 0.0274 | 0.0277 |
| 9 | Cups, zone B | 4 | 82 | 0.328 | 425 | 145 | 143 | 1 | 70 | 70 | 26 | 0.0138 | 0.0661 | 0.0664 |
| 10 | Ejectors | 2 | 410 | 0.82 | 353 | 2 | 34 | 1 | 34 | 128 | 92 | 0.0026 | 0.1038 | 0.1034 |
| 11 | Double nipples | 2 | 38 | 0.076 | 331 | 52.3 | 10 | 1 | 10 | 17 | 17 | 0.0002 | 0.0083 | 0.0085 |
| 12 | Filters (size assumed) | 2 | 88 | 0.176 | 293 | 52.3 | 10 | 1 | 65 | 40 | 40 | 0.0005 | 0.0152 | 0.0157 |
| 13 | Distributors | 2 | 170 | 0.34 | 215 | 52.3 | 10 | 1 | 90 | 30 | 30 | 0.001 | 0.016 | 0.0169 |
| 14 | Elbows, zone A levelers | 4 | 21 | 0.084 | 262 | 145 | 18 | 1 | 20 | 20 | 20 | 0.0018 | 0.0058 | 0.0075 |
| 14 | Elbows, zone B levelers | 4 | 21 | 0.084 | 413 | 145 | 18 | 1 | 20 | 20 | 20 | 0.0018 | 0.0144 | 0.0161 |
| 14 | Elbows, ejector P ports | 2 | 21 | 0.042 | 328 | 48 | 10 | 1 | 20 | 20 | 20 | 0.0001 | 0.0045 | 0.0046 |
| 15 | Straight fittings | 8 | 16 | 0.128 | 215 | 28 | 12 | 1 | 60 | 25 | 15 | 0.0001 | 0.006 | 0.0061 |
| 16 | Air Y | 1 | 24 | 0.024 | 135 | -60 | 10 | 0 | 40 | 20 | 10 | 0.0001 | 0.0004 | 0.0005 |
| 17 | Tube, m (average position) | 6 | 32 | 0.192 | 230 | 100 | 38 | 1 | 0 | 0 | 0 | 0.0022 | 0.0104 | 0.0121 |
| 18 | Tube clips | 16 | 3 | 0.048 | 150 | 110 | 38 | 1 | 0 | 0 | 0 | 0.0007 | 0.0011 | 0.0017 |
| 19 | Y cable (average position) | 1 | 110 | 0.11 | 0 | 60 | 15 | 0 | 300 | 20 | 20 | 0.0004 | 0.0009 | 0.0012 |
| 20 | T-nuts M8, plate | 8 | 11 | 0.088 | 68.28 | 100 | 24 | 1 | 0 | 0 | 0 | 0.0009 | 0.0005 | 0.0013 |
| 20 | T-nuts M8, leveler brackets A | 8 | 11 | 0.088 | 250 | 100 | 52 | 1 | 30 | 0 | 0 | 0.0011 | 0.0057 | 0.0064 |
| 20 | T-nuts M8, leveler brackets B | 8 | 11 | 0.088 | 425 | 100 | 52 | 1 | 30 | 0 | 0 | 0.0011 | 0.0161 | 0.0168 |
| 20 | T-nuts M8, joining plates | 20 | 11 | 0.22 | 390 | 90 | 24 | 1 | 70 | 30 | 0 | 0.0019 | 0.0337 | 0.0354 |
| 20 | T-nuts M8, manifold brackets | 4 | 11 | 0.044 | 215 | 86 | 38 | 1 | 70 | 0 | 0 | 0.0004 | 0.0021 | 0.0024 |
| 21 | T-nuts M5, ejectors | 4 | 10 | 0.04 | 376 | 2 | 38 | 1 | 0 | 60 | 0 | 0.0001 | 0.0057 | 0.0057 |
| 22 | SHCS M8x16 | 20 | 12 | 0.24 | 390 | 90 | 14 | 1 | 70 | 30 | 0 | 0.002 | 0.0366 | 0.0386 |
| 23 | SHCS M8x20, zone A | 8 | 14 | 0.112 | 250 | 100 | 64 | 1 | 30 | 0 | 0 | 0.0016 | 0.0075 | 0.0081 |
| 23 | SHCS M8x20, zone B | 8 | 14 | 0.112 | 425 | 100 | 64 | 1 | 30 | 0 | 0 | 0.0016 | 0.0207 | 0.0214 |
| 24 | SHCS M8x25 | 4 | 15 | 0.06 | 215 | 73 | 38 | 1 | 70 | 0 | 0 | 0.0004 | 0.0029 | 0.0031 |
| 25 | SHCS M8x30, flange | 6 | 17 | 0.102 | 35.36 | 35.36 | 14 | 1 | 0 | 0 | 0 | 0.0001 | 0.0001 | 0.0003 |
| 25 | SHCS M8x30, plate to rail | 8 | 17 | 0.136 | 68.28 | 100 | 7 | 1 | 0 | 0 | 0 | 0.0014 | 0.0006 | 0.002 |
| 26 | SHCS M5x16, tag | 2 | 4 | 0.008 | -88 | 0 | 14 | 0 | 0 | 50 | 0 | 0 | 0.0001 | 0.0001 |
| 27 | SHCS M5x40 | 4 | 8 | 0.032 | 215 | 55 | 19 | 1 | 70 | 0 | 0 | 0.0001 | 0.0015 | 0.0016 |
| 28 | SHCS M5x45 | 4 | 9 | 0.036 | 355 | 2 | 38 | 1 | 0 | 60 | 0 | 0.0001 | 0.0046 | 0.0045 |
| 29 | Wedge-lock washers | 6 | 3 | 0.018 | 35.36 | 35.36 | 19 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 30 | Flat washers, plate | 8 | 2 | 0.016 | 68.28 | 100 | -1 | 1 | 0 | 0 | 0 | 0.0002 | 0.0001 | 0.0002 |
| 30 | Flat washers, manifold brackets | 4 | 2 | 0.008 | 215 | 66 | 38 | 1 | 70 | 0 | 0 | 0 | 0.0004 | 0.0004 |
| 31 | Dowel pin | 1 | 9 | 0.009 | 50 | 0 | 4 | 0 | 0 | 0 | 24 | 0 | 0 | 0 |
| 32 | Tag | 1 | 5 | 0.005 | -88 | 0 | 18.5 | 0 | 25 | 60 | 1 | 0 | 0 | 0 |
|   | SUM about flange origin |   |   | 13.4237 |   |   |   |   |   |   |   | 0.1696 | 1.1234 | 1.2183 |
|   | Check: mass equals the BOM roll-up |   |   | OK |   |   |   |   |   |   |   |   |   |   |
|   | CG X, mm (unpaired items only) |   |   | 0.1897 |   |   |   |   |   |   |   |   |   |   |
|   | CG Y, mm (unpaired items only) |   |   | 0.3844 |   |   |   |   |   |   |   |   |   |   |
|   | CG Z, mm |   |   | 39.3872 |   |   |   |   |   |   |   |   |   |   |
| Paired = items placed at equal and opposite positions about the flange axis, so they cancel in CG X and Y. Positions shown are for one of the set (RMS where a set has more than one \|X\|). Products of inertia are under 0.02 kg·m² and are neglected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Filter and nipple lengths, joining plate outline, tube and cable positions are assumed; ET-STD-011 does not give them. They are 0.6 kg of the total. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wrist\_Loads**

| 7  Combined mass, wrist moment and inertia (ES-27 2.6) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |   |
| Item | TT-2026-S | TT-2436-G | TT-2460-G | TT-2460-P | TT-3072-P | TT-3060-TZ | Limit |
| Tool plus part, kg | 19.0237 | 26.7237 | 35.5237 | 34.8237 | 45.8237 | 31.5237 | 51 |
| within 85 % of payload | OK | OK | OK | OK | OK | OK |   |
| Part CG from flange axis, tool Y, mm | -51 | -1.2233 | -1.4688 | -5.8122 | -1.0498 | -11.6667 |   |
| Part CG from flange face, tool Z, mm | 166.35 | 171.15 | 171.15 | 171.15 | 171.15 | 171.15 |   |
| Combined CG X, mm | 0.1338 | 0.0953 | 0.0717 | 0.0731 | 0.0556 | 0.0808 |   |
| Combined CG Y, mm | -14.7416 | -0.4157 | -0.7685 | -3.4236 | -0.6297 | -6.535 |   |
| Combined CG Z, mm | 76.7613 | 104.964 | 121.359 | 120.359 | 132.551 | 115.042 |   |
| J4/J5 moment, top horizontal: M(g+a) x CG offset from J6 axis, N·m | 4.1535 | 0.1688 | 0.4061 | 1.7661 | 0.429 | 3.0512 | 232 |
| within 80 % | OK | OK | OK | OK | OK | OK |   |
| J4/J5 moment, top vertical: M(g+a) x (175 + CG Z), N·m | 70.9313 | 110.803 | 155.916 | 152.328 | 208.719 | 135.41 | 232 |
| within 80 % | OK | OK | OK | OK | OK | OK |   |
| J4/J5 moment, any tilt and direction: M(g+a) x distance from wrist center to CG, N·m | 71.0528 | 110.803 | 155.917 | 152.338 | 208.72 | 135.445 | 232 |
| within 80 % | OK | OK | OK | OK | OK | OK |   |
| J6 moment, top vertical: M(g+a) x CG offset from J6 axis, N·m | 4.1535 | 0.1688 | 0.4061 | 1.7661 | 0.429 | 3.0512 | 120 |
| within 80 % | OK | OK | OK | OK | OK | OK |   |
| J6 moment, top horizontal: J6 axis is vertical, so gravity gives none. The row above covers acceleration. |   |   |   |   |   |   |   |
| Inertia about wrist center, tool X direction, kg·m² | 1.5535 | 2.771 | 4.0972 | 3.9998 | 6.2046 | 3.5711 | 24 |
| J4/J5 within 80 % | OK | OK | OK | OK | OK | OK |   |
| Inertia about wrist center, tool Y direction, kg·m² | 2.5755 | 4.2447 | 8.6182 | 8.5773 | 14.8142 | 6.0791 | 24 |
| J4/J5 within 80 % | OK | OK | OK | OK | OK | OK |   |
| Inertia about J6 axis, kg·m² | 1.5566 | 2.5595 | 6.149 | 6.1785 | 11.9826 | 4.043 | 14.4 |
| J6 within 80 % | OK | OK | OK | OK | OK | OK |   |
| Tool alone: J4/J5 moment, top vertical, N·m | 42.6211 |   |   |   |   |   |   |
| Highest J4/J5 moment as a share of the rating (limit 0.80) | 0.7197 |   |   |   |   |   |   |
| Tool mass that would bring TT-3072-P to the J4/J5 limit, same CG, kg | 20.7559 |   |   |   |   |   |   |
| J4 and J5 axes cross on the J6 axis, 175 mm behind the flange face. Moment uses (g+a) on the full mass, ES-27 Rev 6. |   |   |   |   |   |   |   |
| CG Z uses the gripped height with the leveler springs extended, which is the longest arm. |   |   |   |   |   |   |   |

**Sheet: Vacuum**

| 8  Zone volume, evacuation time and air use (ES-27 Section 4) |   |   |   |   |
|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |
| Item | Zone A | Zone B | Unit | Source |
| Cups | 112 | 112 | cm³ | 4 x VC-1280 |
| Vacuum tube length (cut list below) | 2.15 | 2.8 | m | Sheet 2 cut list |
| Tube volume | 51.17 | 66.64 | cm³ | TB-8PU, 23.8 cm³ per m |
| Distributor DM-4-38 | 18 | 18 | cm³ | Crib list, Fittings |
| Filter FT-F38-100 | 12 | 12 | cm³ | Crib list, Fittings |
| Nipple FT-N38 and 8 tube fittings | 11 | 11 | cm³ | Crib list. Not named in ES-27 4.3; added to be safe |
| Zone volume | 204.17 | 219.64 | cm³ |   |
| Ejector evacuation figure | 1.55 | 1.55 | s/L | VE-15-NO, to -60 kPa |
| Evacuation time | 0.3165 | 0.3404 | s |   |
| within the pick dwell | OK | OK |   |   |
| Largest zone volume the dwell allows | 322.581 | 322.581 | cm³ | Leaves room for the bore of the levelers, which the crib list does not give |
| Air use at 5.5 bar, ejector on | 104 | 104 | L/min | VE-15-NO, ANR |
| Total, both ejectors on | 208 |   | L/min |   |
| within air available at the flange | OK |   |   |   |
| Tube cut list, TB-8PU | Zone A, m | Zone B, m |   |   |
| Distributor to cup 1 | 0.35 | 0.95 |   |   |
| Distributor to cup 2 | 0.7 | 0.5 |   |   |
| Distributor to cup 3 | 0.75 | 0.45 |   |   |
| Distributor to cup 4 | 0.35 | 0.9 |   |   |
| Air Y to ejector P | 0.35 | 0.7 |   |   |
| Total tube, m | 6 | OK |   | Must equal BOM item 17 |
| Robot outputs used (4 available) | 4 | OK |   | 2 DI per ejector: suction, blow-off |
| Robot inputs used (2 available) | 2 | OK |   | 1 DO per ejector: part present |

**Sheet: Frame\_Screws**

| 9  Frame deflection and screw engagement (ES-27 5.2, 5.3) |   |   |   |
|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |
| Item | Value | Unit | Basis |
| Load per cup, heaviest top (TT-3072-P), side load | 59.9805 | N | m(g+a)/n |
| Weight of cup, leveler and bracket with (g+a) | 6.0425 | N |   |
| Design load per cup station | 66.023 | N | Top vertical, load along tool -Y. This is the worst position |
| E, 6063-T6 | 69000 | N/mm² | Handbook |
| G, 6063-T6 | 26000 | N/mm² | Handbook |
| I, XR-40L | 91000 | mm⁴ | Crib list, 9.1 cm⁴ |
| Torsion constant, XR-40L, lower estimate | 3500 | mm⁴ | Not in the crib list. Section in ET-STD-011 Fig. 3 solves to 8100 mm⁴ at 2.01 kg/m; reduced by (1.52/2.01)³ for the listed mass |
| Arm, rail center to cup face | 118 | mm |   |
| Torque on rail per cup station | 7790.71 | N·mm |   |
| Cantilever to cross rail, from last plate screw | 300 | mm |   |
| Torque carried to each cross rail joint | 11945.8 | N·mm | Zone B torque plus the zone A share |
| 1. Rail bending at zone B cup | 0.1697 | mm | Cantilever, two loads |
| 2. Frame sway: cross rail holds the two main rails as a couple | 0.202 | mm |   |
| 3. Rail twist between cross rail and zone B cup | 0.3536 | mm |   |
| Deflection at outermost cup | 0.7253 | mm | Limit 1 mm |
| within 1 mm | OK |   |   |
| Deflection at zone A cup, for information | 0.8764 | mm | Twist between plate and cross rail |
| Same load with no cross rails, zone B cup | 5.1703 | mm | Why the cross rails are at X ±390: without them the main rails twist |
| Screw | Value | Unit | Basis |
| Flange M8x30: engagement in flange | 9.5 | mm | Length less wedge-lock pair 2.5 less plate. ES-27: 8 min. CDS-14: 12 max |
| 8 to 12 | OK |   |   |
| Plate to rail M8x30: end of screw below rail face | 10.4 | mm | T-nut sits 3 to 9 below the rail face, slot is 14 deep |
| 9 to 14 | OK |   |   |
| Leveler bracket M8x20: end of screw below rail face | 10 | mm | No washer |
| 9 to 14 | OK |   |   |
| Joining plate M8x16: end of screw below rail face | 10 | mm | No washer |
| 9 to 14 | OK |   |   |
| Manifold bracket M8x25: end of screw below rail face | 10.7 | mm | With flat washer |
| 9 to 14 | OK |   |   |
| Ejector M5x45: end of screw below rail face | 11 | mm | Through W = 34 |
| 9 to 14 | OK |   |   |
| Distributor M5x40: engagement in tapped bracket | 10 | mm | ES-27 5.2: 1.5 x 5 = 7.5 min. Bracket is 12.7 thick |
| 7.5 to 12.7 | OK |   |   |
| Tag M5x16: engagement in tapped plate | 15 | mm | 7.5 min, 18 max |
| 7.5 to 18 | OK |   |   |

**Sheet: Robot\_Data**

| 10  Robot load data, pick positions and zones, in tool coordinates (CDS-14 section 4) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tool ET-0417 Rev A.  Asset R-14, Cell 14.  WO ENG-26-0188.  SI units, mm.  Blue = input from a source document or a design choice. Black = formula. |   |   |   |   |   |   |   |
| Load data | Tool alone | Tool + TT-3072-P | Unit |   |   |   |   |
| Mass | 13.4237 | 45.8237 | kg |   |   |   |   |
| CG X | 0.1897 | 0.0556 | mm |   |   |   |   |
| CG Y | 0.3844 | -0.6297 | mm |   |   |   |   |
| CG Z from flange face | 39.3872 | 132.551 | mm |   |   |   |   |
| Ixx about CG | 0.1488 | 1.8703 | kg·m² |   |   |   |   |
| Iyy about CG | 1.1025 | 10.4799 | kg·m² |   |   |   |   |
| Izz about CG | 1.2183 | 11.9826 | kg·m² |   |   |   |   |
| Ixx about flange origin | 0.1696 | 2.6754 | kg·m² |   |   |   |   |
| Iyy about flange origin | 1.1234 | 11.285 | kg·m² |   |   |   |   |
| Izz about J6 axis | 1.2183 | 11.9826 | kg·m² |   |   |   |   |
| Part number | Pick X: C/L to flange axis | Pick Y: racking edge to flange axis | Zone A | Zone B | Part CG X, tool | Part CG Y, tool | Part CG Z, tool |
| TT-2026-S | 0 | 305 | ON | OFF | 0 | -51 | 166.35 |
| TT-2436-G | 0 | 305 | ON | OFF | 0 | -1.2233 | 171.15 |
| TT-2460-G | 0 | 305 | ON | ON | 0 | -1.4688 | 171.15 |
| TT-2460-P | 0 | 305 | ON | ON | 0 | -5.8122 | 171.15 |
| TT-3072-P | 0 | 375 | ON | ON | 0 | -1.0498 | 171.15 |
| TT-3060-TZ | 0 | 305 | ON | ON | 0 | -11.6667 | 171.15 |
| Height, flange face to face of top | Value |   | Unit |   |   |   |   |
| First cup contact | 161 |   | mm |   |   |   |   |
| End of 8 mm press down (pick height) | 153 |   | mm |   |   |   |   |
| Gripped and lifted | 156 |   | mm |   |   |   |   |
| Cup | Tool X | Tool Y | Zone |   |   |   |   |
| A1 | 250 | 145 | A |   |   |   |   |
| A2 | -250 | 145 | A |   |   |   |   |
| A3 | -250 | -145 | A |   |   |   |   |
| A4 | 250 | -145 | A |   |   |   |   |
| B1 | 425 | 145 | B |   |   |   |   |
| B2 | -425 | 145 | B |   |   |   |   |
| B3 | -425 | -145 | B |   |   |   |   |
| B4 | 425 | -145 | B |   |   |   |   |
| Ejectors are normally open: with no signal the suction is ON. For a part that uses zone A only, zone B has to be switched OFF (signal ON) before the pick. |   |   |   |   |   |   |   |
| Load data for the other five tops: combined mass and CG are in Wrist\_Loads rows 5 and 9 to 11. |   |   |   |   |   |   |   |

## ET-0417\_revA\_drawing\_set.pdf

[Open the file](output/ET-0417_revA_drawing_set.pdf) · PDF, 2.8 MB

5 drawn or scanned pages (2,867 KB).

## ET-0417\_sh1\_revA.dxf

[Open the file](output/ET-0417_sh1_revA.dxf) · CAD drawing (DXF), 617 KB

```
Drawing with 1,456 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN, FILL, THIN, PHANTOM, TUBE, SECTION
Text in the drawing:
PLAN, VIEWED FROM THE ROBOT (AS SEEN FROM ABOVE AT PICK)
FRONT, VIEWED FROM THE FENCE SIDE
RIGHT SIDE
VIEW ON CUP FACE, TURNED 180° SO THAT +X IS RIGHT AND +Y IS UP
+X
+Y
+X
+Z
+Y
+Z
+X
+Y
FLANGE FACE TO FACE OF TOP: 161 AT FIRST CONTACT, 153 AT END OF 8 PRESS DOWN, 156 GRIPPED AND LIFTED
(CDS-14: 140 TO 250)
ROBOT FLANGE (REF)
WRIST (REF)
A1
A2
A3
A4
B1
B2
B3
B4
ZONE A
ZONE A
ZONE B
ZONE B
1
3
5
6
4
10
11
12
13
2
15
14
30
8
7
9
23
29
25
32
26
24
27
28
21
31
22
20
PICTORIAL, ROBOT SIDE UP. NOT TO SCALE
TUBE, CLIPS, AIR Y AND CABLE (ITEMS 16 TO 19) ARE ON SHEET 2, NOT IN THESE VIEWS
ITEM
CRIB NO.
DESCRIPTION
QTY
MATERIAL
1
PL-6061-25
ADAPTER PLATE. MAKE 1 PER SHEET 3 FROM 1 BLANK 300x300x25.4
1
6061-T651
2
PL-6061-13
MANIFOLD BRACKET. MAKE 2 PER SHEET 4 FROM 1 BLANK 300x300x12.7
1
6061-T651
3
XR-40L
T-SLOT RAIL 40x40 LIGHT, MAIN. CUT 910 ±0.5 (SEE NOTE 8)
2
6063-T6
4
XR-40L
T-SLOT RAIL 40x40 LIGHT, CROSS. CUT 160 ±0.5 (SEE NOTE 8)
2
6063-T6
5
JP-40T
JOINING PLATE, T, 40 SERIES, 120x80x6
4
6061-T6
6
EC-40
END CAP 40x40, BLACK
4
PA
7
LB-40B
LEVELER BRACKET, FLAT, 40 SERIES, FOR LC-14
8
CRIB STD
8
LC-14-25
LEVEL COMPENSATOR, STD, 25 STROKE, WITH 2 NUTS
8
CRIB STD
9
VC-1280
CUP FLAT, CLEATED Ø80, NON-MARKING, G1/4 F
8
HNBR
10
VE-15-NO
COMPACT EJECTOR 1.5 NO, CHECK VALVE, SWITCH, BLOW-OFF
2
CRIB STD
11
FT-N38
DOUBLE NIPPLE G3/8 M x G3/8 M
2
BRASS
12
FT-F38-100
VACUUM FILTER 100 µm, G3/8 F x G3/8 M
2
CRIB STD
13
DM-4-38
VACUUM DISTRIBUTOR, 4 WAY, G3/8 F x 4X G1/4 F
2
ALUMINUM
14
FT-E14-8
PUSH-IN ELBOW, SWIVEL, G1/4 M x 8 (8 LEVELER, 2 EJECTOR P)
10
CRIB STD
15
FT-S14-8
PUSH-IN STRAIGHT, G1/4 M x 8 (DISTRIBUTOR OUTLETS)
8
CRIB STD
16
FT-Y10-8
PUSH-IN Y, 10 TO 2x 8, AIR SUPPLY SPLIT
1
CRIB STD
17
TB-8PU
TUBE PU Ø8 x Ø5.5 BLUE. CUT LIST ON SHEET 2
6.0 m
PU
18
TC-8
TUBE CLIP, SNAP-IN, SLOT 8
16
CRIB STD
19
CB-Y8-55
Y CABLE, M12-8 M TO 2x M12-5 F, 1 m
1
CRIB STD
20
TN-8-M8
T-NUT, DROP-IN, SLOT 8, M8
48
STEEL
21
TN-8-M5
T-NUT, DROP-IN, SLOT 8, M5
4
STEEL
22
SH-M8x16
SHCS M8x16 (JOINING PLATES)
20
12.9
23
SH-M8x20
SHCS M8x20 (LEVELER BRACKETS)
16
12.9
24
SH-M8x25
SHCS M8x25 (MANIFOLD BRACKETS TO RAIL)
4
12.9
25
SH-M8x30
SHCS M8x30 (6 FLANGE, 8 PLATE TO RAILS)
14
12.9
26
SH-M5x16
SHCS M5x16 (TAG)
2
8.8 Zn
27
SH-M5x40
SHCS M5x40 (DISTRIBUTORS TO BRACKETS)
4
8.8 Zn
28
SH-M5x45
SHCS M5x45 (EJECTORS TO CROSS RAILS)
4
8.8 Zn
29
LW-M8
WASHER, WEDGE-LOCK PAIR, M8 (FLANGE SCREWS)
6
STEEL Zn
30
FW-M8
FLAT WASHER M8 (8 PLATE TO RAIL, 4 MANIFOLD BRACKET)
12
STEEL Zn
31
DP-8x24
DOWEL PIN Ø8 m6 x 24
1
HARDENED
32
TG-ET
TOOL TAG, ENGRAVED, 60x25. TEXT IN NOTE 7
1
ANOD. AL
ALL 32 ITEMS ARE ACTIVE AND IN STOCK ON THE 02/09/2026 CRIB LIST. NOTHING TO BUY.
ITEMS 1 AND 2 ARE ISSUED AS BLANKS, 1 EACH. ITEMS 3 AND 4 TOGETHER: 2.14 m, FROM ONE 6100 BAR.
TOOL DATA, FROM FLANGE FACE AND FLANGE AXIS
TOOL MASS
13.4 kg
CG X / Y / Z
0.2 / 0.4 / 39.4 mm
INERTIA ABOUT CG, kg·m²
Ixx 0.15
Iyy 1.10
Izz 1.22
TORQUES
FLANGE SCREWS M8x30, ITEM 25 (6), WITH ITEM 29
35 N·m, CROSS PATTERN
ALL M8 INTO T-NUTS, ITEMS 22 TO 25
12 N·m. DO NOT EXCEED
M5x45 INTO T-NUTS, ITEM 28
5 N·m
M5 INTO TAPPED ALUMINUM, ITEMS 26, 27
4 N·m
CUP POSITIONS ±1 ARE SET WITH THE BRACKETS ON THE RAILS.  THE FOUR -Y CUPS ARE THE LOWEST PART OF THE TOOL AT CART LOAD.  OVERALL 936 x 376 x 173 HIGH, CUPS FREE.
NOTES
1. TOOL COORDINATES PER CDS-14 SECTION 4: ORIGIN AT CENTER OF FLANGE FACE,
    +Z TOWARD THE PART. DOWEL (ITEM 31) IS ON +X.
2. ASSEMBLY ORDER: (a) PRESS DOWEL INTO PLATE, 8.0 ±0.3 PROUD OF THE FLANGE SIDE.
    (b) BOLT RAILS TO PLATE ON THE BENCH. THESE HEADS FACE THE ROBOT AND CANNOT BE
    REACHED ONCE THE TOOL IS ON THE FLANGE. (c) SQUARE THE FRAME, FIT CROSS RAILS.
    (d) FIT BRACKETS, LEVELERS, CUPS. (e) FIT EJECTOR, NIPPLE, FILTER, DISTRIBUTOR.
    (f) BOLT TOOL TO FLANGE.
3. FLANGE SCREWS ARE REACHED FROM THE CUP SIDE, BETWEEN THE RAILS, WITH THE
    FRAME ON. ENGAGEMENT IN FLANGE 9.5 (8 MIN, 12 MAX).
4. EJECTORS: BASE (EXHAUST) TOWARD THE ROBOT, VACUUM PORT V IN LINE WITH THE
    DISTRIBUTOR. SLIDE EJECTOR IN Y AND MANIFOLD BRACKET IN X AND Z SO THE THREADED
    STACK LINES UP FREE, THEN TIGHTEN. STACK LENGTH IS SET AT FIT.
5. FILTERS (ITEM 12) ARE SERVICED FROM THE CUP SIDE WITH THE TOOL ON THE ROBOT.
6. CLAMP LEVELERS WITH BOTH NUTS TIGHT ON THE BRACKET. PAINT MARK ALL SCREWS.
7. TAG TEXT: ET-0417 / 13.4 kg / R-14. DRILL TAG 2X Ø5.5, 50 APART.
8. SAW RAILS SQUARE, ±0.5. DEBURR. EC-40 CAPS ON MAIN RAILS ONLY.
9. NOTHING ADJUSTS BETWEEN PART NUMBERS. DO NOT MOVE BRACKETS AFTER SET-UP.
10. SEAL G THREADS WITH NON-SILICONE SEALANT.
```

## ET-0417\_sh2\_revA.dxf

[Open the file](output/ET-0417_sh2_revA.dxf) · CAD drawing (DXF), 160 KB

```
Drawing with 509 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN, FILL, THIN, PHANTOM, TUBE, SECTION
Text in the drawing:
VACUUM AND AIR SCHEMATIC
LEFT OF THE CHAIN LINE IS ROBOT (REFERENCE). ITEM NUMBERS ARE BOM ITEMS ON SHEET 1. LENGTHS ARE CUT LENGTHS.
COMPRESSED AIR
5.5 bar, Ø10 TUBE
Y
16
Ø8, 0.35 m
EJECTOR, ZONE A   VE-15-NO
NO VALVE
24 V = OFF
VENTURI
EXHAUST
CHECK
S
SWITCH
BLOW-OFF
10
14
11
12
100 µm
13
DM-4-38
Ø8 x 0.35 m
LC
A1
(+250, +145)
Ø8 x 0.70 m
LC
A2
(-250, +145)
Ø8 x 0.75 m
LC
A3
(-250, -145)
Ø8 x 0.35 m
LC
A4
(+250, -145)
15
17
18
14
8
9
Ø8, 0.70 m
EJECTOR, ZONE B   VE-15-NO
NO VALVE
24 V = OFF
VENTURI
EXHAUST
CHECK
S
SWITCH
BLOW-OFF
10
14
11
12
100 µm
13
DM-4-38
Ø8 x 0.95 m
LC
B1
(+425, +145)
Ø8 x 0.50 m
LC
B2
(-425, +145)
Ø8 x 0.45 m
LC
B3
(-425, -145)
Ø8 x 0.90 m
LC
B4
(+425, -145)
15
17
18
14
8
9
M12 8 PIN, 24 VDC
4 OUT, 2 IN
19
M12-5
M12-5
SIGNALS (PINS PER CONNECTION CARD EC-31)
ZONE
EJECTOR SUCTION
EJECTOR BLOW-OFF
PART PRESENT SWITCH
A (4 CUPS)
1 ROBOT OUTPUT
1 ROBOT OUTPUT
1 ROBOT INPUT. H1 -60 kPa, RELEASE -5 kPa
B (4 CUPS)
1 ROBOT OUTPUT
1 ROBOT OUTPUT
1 ROBOT INPUT. H1 -60 kPa, RELEASE -5 kPa
SUCTION VALVES ARE NORMALLY OPEN: OUTPUT OFF = SUCTION ON, OUTPUT ON = SUCTION OFF.
FOR TT-2026-S AND TT-2436-G TURN ZONE B OFF (OUTPUT ON) BEFORE CUP CONTACT.
IF 24 V OR AIR IS LOST THE VALVES FALL OPEN AND THE CHECK VALVES HOLD THE VACUUM. THE TOP STAYS HELD.
PICK POSITIONS AND ZONES
PART NUMBER
PICK X
PICK Y
ZONE A
ZONE B
PART PRESENT
PART CG IN TOOL X, Y, Z
WT MAX
TT-2026-S
0
305
ON
OFF
A
0.0, -51.0, 166.4
5.6
TT-2436-G
0
305
ON
OFF
A
0.0, -1.2, 171.2
13.3
TT-2460-G
0
305
ON
ON
A AND B
0.0, -1.5, 171.2
22.1
TT-2460-P
0
305
ON
ON
A AND B
0.0, -5.8, 171.2
21.4
TT-3072-P
0
375
ON
ON
A AND B
0.0, -1.0, 171.2
32.4
TT-3060-TZ
0
305
ON
ON
A AND B
0.0, -11.7, 171.2
18.1
PICK Y = RACKING EDGE TO FLANGE AXIS. PICK X = C/L OF TOP (CELL C/L) TO FLANGE AXIS. mm.
TOOL +X IS DOWNSTREAM, +Y IS AWAY FROM THE FENCE, +Z IS DOWN. J6 IS THE SAME FOR ALL SIX.
PICK HEIGHTS
FLANGE FACE TO FACE OF TOP
TOOL Z
PRESS TRAVEL
FIRST CUP CONTACT
161
0
END OF PRESS DOWN, HOLD 0.5 s OR UNTIL PART PRESENT
153
8
GRIPPED AND LIFTED (SPRINGS EXTENDED)
156
-
ROBOT LOAD DATA, TOOL COORDINATES
ROBOT LOAD DATA
TOOL ALONE
TOOL + TT-3072-P
UNIT
MASS
13.4
45.8
kg
CG X / Y / Z, FROM FLANGE FACE AND AXIS
0.2 / 0.4 / 39.4
0.1 / -0.6 / 132.6
mm
Ixx ABOUT CG
0.15
1.87
kg·m²
Iyy ABOUT CG
1.10
10.48
kg·m²
Izz ABOUT CG
1.22
11.98
kg·m²
Ixx ABOUT FLANGE ORIGIN
0.17
2.68
kg·m²
Iyy ABOUT FLANGE ORIGIN
1.12
11.29
kg·m²
Izz ABOUT J6 (FLANGE) AXIS
1.22
11.98
kg·m²
AXES PARALLEL TO TOOL X, Y, Z. TOP ON TT-3072-P AT PICK Y 375. LOADS FOR THE OTHER TOPS ARE IN THE CALCULATION SHEET.
VACUUM CHECK
ZONE CHECK
ZONE A
ZONE B
VOLUME, cm³
204
220
EVACUATION TO -60 kPa, s (0.5 ALLOWED)
0.32
0.34
AIR USE, L/min ANR
104
104
AIR USE, BOTH ON (300 AVAILABLE)
208

TUBE CUT LIST
TUBE TB-8PU, ITEM 17: FROM, TO
ZONE A, m
ZONE B, m
DISTRIBUTOR TO CUP 1
0.35
0.95
DISTRIBUTOR TO CUP 2
0.70
0.50
DISTRIBUTOR TO CUP 3
0.75
0.45
DISTRIBUTOR TO CUP 4
0.35
0.90
AIR Y TO EJECTOR PORT P
0.35
0.70
TOTAL 6.00 m
2.50
3.50
ROUTING
1. ZONE A LONG TUBES (CUPS A2, A3): IN THE OUTER SLOTS OF THE MAIN RAILS,
    BETWEEN RAIL AND LEVELER HEADS.
2. ZONE B LONG TUBES (CUPS B1, B4): IN THE INNER SLOTS OF THE MAIN RAILS,
    UNDER THE MANIFOLD BRACKET AND THE CROSS RAIL.
3. CLIP WITH TC-8 (ITEM 18, 16 PCS) AT 150 MAX SPACING.
4. POINT EACH LEVELER PORT ALONG THE RAIL. LEAVE SLACK FOR 8 mm OF HEAD TRAVEL
    AT PRESS DOWN (25 mm AT FULL STROKE).
5. TIE THE AIR Y BETWEEN THE ADAPTER PLATE AND THE +X MANIFOLD BRACKET.
6. THE ROBOT'S Ø10 AIR TUBE PUSHES STRAIGHT INTO THE AIR Y. NO Ø10 TUBE ON THE BOM.
7. KEEP TUBE AND CABLE CLEAR OF THE Ø230 WRIST ZONE BEHIND THE FLANGE FACE.
8. MIN BEND RADIUS PER TUBE MAKER. NO TUBE BELOW THE -Y CUP EDGE (TOOL Y -188).
```

## ET-0417\_sh3\_revA.dxf

[Open the file](output/ET-0417_sh3_revA.dxf) · CAD drawing (DXF), 177 KB

```
Drawing with 456 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN, FILL, THIN, PHANTOM, TUBE, SECTION
Text in the drawing:
A1
A2
A3
A4
A5
A6
B1
B2
B3
B4
B5
B6
B7
B8
C1
D1
D2
X
X
VIEW ON CUP SIDE. +X RIGHT, +Y UP, AS THE FLANGE VIEW IN CDS-14
SECTION X-X
VIEW ON FLANGE SIDE. +X LEFT, +Y UP
+X
+Y
+X
+Y
A1
A2
A3
A4
A5
A6
B1
B2
B3
B4
B5
B6
B7
B8
C1
D1
D2
Ø100 BC
4X R10
A
0.03
Ra 1.6
0.05
A
Ra 3.2
Ø0.02
A
B
Ra 1.6
DETAIL Y
BLANK: CRIB PL-6061-25, 300 x 300 x 25.4, 6061-T651. ONE PIECE, PILOT IS SOLID WITH THE PLATE. FINISHED MASS 2.55 kg.
ORIGIN OF ALL DIMENSIONS IS THE FLANGE AXIS, CENTER OF THE Ø63 PILOT.
DETAIL Y, PILOT ROOT, 4:1
UNDERCUT IN FACE A
0.75 WIDE x 0.5 DEEP
OR ROOT RADIUS 0.3 MAX
0.5 x 45°
FACE A
Ø63 h7
HOLE
X
Y
SIZE AND DEPTH
POSITION TO A B C
USE
A1
+43.30
+25.00
Ø9.0 +0.2/0 THRU
Ø0.2
M8 TO FLANGE, ON Ø100 BC
A2
0
+50.00
Ø9.0 +0.2/0 THRU
Ø0.2
M8 TO FLANGE, ON Ø100 BC
A3
-43.30
+25.00
Ø9.0 +0.2/0 THRU
Ø0.2
M8 TO FLANGE, ON Ø100 BC
A4
-43.30
-25.00
Ø9.0 +0.2/0 THRU
Ø0.2
M8 TO FLANGE, ON Ø100 BC
A5
0
-50.00
Ø9.0 +0.2/0 THRU
Ø0.2
M8 TO FLANGE, ON Ø100 BC
A6
+43.30
-25.00
Ø9.0 +0.2/0 THRU
Ø0.2
M8 TO FLANGE, ON Ø100 BC
B1
-90.00
+100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B2
-35.00
+100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B3
+35.00
+100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B4
+90.00
+100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B5
-90.00
-100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B6
-35.00
-100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B7
+35.00
-100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
B8
+90.00
-100.00
Ø9.0 +0.2/0 THRU
Ø0.4
M8 TO RAIL T-NUTS
C1
+50.00
0
Ø8 H7 (8.015/8.000) THRU, REAM
Ø0.04 TO A B
DOWEL Ø8 m6. DATUM C
D1
-88.00
+25.00
M5 x 0.8 - 6H THRU, TAP DRILL Ø4.2
Ø0.4
TAG
D2
-88.00
-25.00
M5 x 0.8 - 6H THRU, TAP DRILL Ø4.2
Ø0.4
TAG
NOTES
1. MACHINE FACE A, PILOT AND ALL HOLES IN ONE SETTING FROM THE FLANGE SIDE.
    TURN OVER AND FACE THE CUP SIDE TO 18.0. BOTH AS-ROLLED FACES ARE REMOVED
    (BLANK 25.4, FINISHED 22.0 OVER PILOT).
2. THE TWO SIDES ARE NOT THE SAME. LOOKING AT THE FLANGE SIDE, C1 (DOWEL) IS TO THE
    LEFT OF CENTER AND D1, D2 (TAG) ARE TO THE RIGHT.
3. CHAMFER BOTH ENDS OF ALL HOLES 0.3 TO 0.5 x 45°. M5 THREADS 0.5 x 45°.
4. CLEAR ANODIZE 10 µm AFTER MACHINING. SIZES APPLY AFTER ANODIZE. PILOT GROWS
    ABOUT 0.01 ON DIAMETER. MASK C1 AND D1, D2.
5. HOLE COORDINATES ARE BASIC. THE POSITION TOLERANCES IN THE TABLE GOVERN THE HOLES.
    OTHER DIMENSIONS WITH ONE DECIMAL ±0.2 UNLESS NOTED.
6. OUTSIDE EDGES MAY BE SAWN AND MILLED TO CLEAN UP. Ra 3.2 UNLESS NOTED.
7. INSPECT AND RECORD: PILOT DIAMETER, C1 DIAMETER AND X POSITION, THICKNESS.
8. MARK ET-0417-1 ON THE CUP SIDE, CLEAR OF THE RAIL BANDS (Y ±80 TO ±120).
QTY: 1
```

## ET-0417\_sh4\_revA.dxf

[Open the file](output/ET-0417_sh4_revA.dxf) · CAD drawing (DXF), 109 KB

```
Drawing with 93 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN, FILL, THIN, PHANTOM, TUBE, SECTION
Text in the drawing:
2X SLOT 9.0 +0.2/0 WIDE, THRU
CENTERS 14.0 AND 28.0 FROM HOLE LINE
2X M5 x 0.8 - 6H THRU, TAP DRILL Ø4.2
CHAMFER 0.5 x 45° BOTH ENDS
FRONT
SIDE
ET-0417-2 MANIFOLD BRACKET, 2 REQUIRED. HOLDS THE DISTRIBUTOR TO THE MAIN RAIL AND SETS ITS HEIGHT.
MAIN RAIL, ITEM 3
THIS BRACKET
DISTRIBUTOR, ITEM 13
M8x25 + FLAT WASHER,
ITEMS 24, 30. 12 N·m
M5x40, ITEM 27. 4 N·m
FITTED, END VIEW LOOKING ALONG THE RAIL. REFERENCE
NOTES
1. MAKE 2 FROM CRIB BLANK PL-6061-13, 300 x 300 x 12.7. KEEP THE AS-ROLLED FACES.
2. DIMENSIONS ARE FROM THE C/L AND THE LINE OF THE TWO M5 HOLES. THE PART FLOATS IN ITS
    SLOTS, SO NO DIMENSION IS TIED TO THE FLANGE AXIS. FITTED POSITION: C/L AT X ±215 (REF).
3. ONE DECIMAL ±0.2, WHOLE NUMBERS ±0.5. Ra 6.3. DEBURR.
4. THE SLOTS GIVE 14 mm OF HEIGHT ADJUSTMENT. ET-STD-011 DOES NOT GIVE THE HEIGHT OF THE
    EJECTOR VACUUM PORT, SO THE DISTRIBUTOR IS LINED UP TO THE PORT AT ASSEMBLY.
5. MASS 0.13 kg EACH.
QTY: 2
```

## ET-0417\_sh5\_revA.dxf

[Open the file](output/ET-0417_sh5_revA.dxf) · CAD drawing (DXF), 219 KB

```
Drawing with 457 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN, FILL, THIN, PHANTOM, TUBE, SECTION
Text in the drawing:
CUP OVERLAY. TOPS VIEWED FROM ABOVE, GOOD FACE UP, RACKING EDGE DOWN (AS TT-FAM-014 AND THE PICK STATION VIEW IN CDS-14)
IN THIS VIEW TOOL +X (DOWNSTREAM) IS TO THE LEFT AND +Y IS UP. THE TOP IS TURNED 90° FOR CART LOAD AND THE RACKING EDGE THEN POINTS DOWN.
CUP ACTIVE, AT LOADED OD Ø86
CUP IDLE, ZONE OFF
FLANGE AXIS (PICK POSITION)
CENTER OF GRAVITY OF THE TOP
+X
+Y
A1
A2
A3
A4
B1
B2
B3
B4
TT-2026-S
STUDENT DESK TOP 20 x 26.  ZONE A ONLY, ZONE B OFF
15 MIN
A1
A2
A3
A4
B1
B2
B3
B4
TT-2436-G
TRAINING TOP 24 x 36, 1 GROMMET.  ZONE A ONLY, ZONE B OFF
117 MIN
A1
A2
A3
A4
B1
B2
B3
B4
TT-2460-G
TRAINING TOP 24 x 60, 2 GROMMETS.  ZONES A + B
117 MIN
A1
A2
A3
A4
B1
B2
B3
B4
TT-2460-P
TRAINING TOP 24 x 60, POWER CUTOUT.  ZONES A + B
67 MIN
A1
A2
A3
A4
B1
B2
B3
B4
TT-3072-P
CONFERENCE TOP 30 x 72, POWER CUTOUT, 2 GROMMETS.  ZONES A + B
71.6 MIN
A1
A2
A3
A4
B1
B2
B3
B4
TT-3060-TZ
TRAPEZOID TOP 60 / 30 x 26.  ZONES A + B
23.9 MIN
PART
NUMBER
ZONES
ON
ACTIVE
CUPS
IDLE
CUPS
PICK Y: RACKING EDGE
TO FLANGE AXIS
PICK X: C/L TO
FLANGE AXIS
CG FROM
RACKING EDGE
CG FROM
C/L
CUP CENTROID
TO CG, Y (60 MAX)
SMALLEST CUP TO EDGE
OR CUTOUT (10 MIN)
WHERE

END BEYOND CUP,
X (500 MAX)
RACKING EDGE TO
TOOL (115 MIN)
TT-2026-S
A
A1-A4
B1-B4
305
0
254.0
0
51.0
15.0
A1, A2 TO UPPER EDGE
80.0
117
TT-2436-G
A
A1-A4
B1-B4
305
0
303.8
0
1.2
117.0
ALL FOUR, RACKING / UPPER EDGE
207.0
117
TT-2460-G
A + B
A1-A4, B1-B4
NONE
305
0
303.5
0
1.5
117.0
+Y AND -Y ROWS TO EDGES
337.0
117
TT-2460-P
A + B
A1-A4, B1-B4
NONE
305
0
299.2
0
5.8
67.0
A1, A2 TO POWER CUTOUT
337.0
117
TT-3072-P
A + B
A1-A4, B1-B4
NONE
375
0
374.0
0
1.0
71.6
A1, A2 TO CUTOUT CORNER
489.5
187
TT-3060-TZ
A + B
A1-A4, B1-B4
NONE
305
0
293.3
0
11.7
23.9
B1, B2 TO SLOPED SIDE
337.0
117
1. DISTANCES ARE NOMINAL, AT THE LOADED CUP OD. CUP CENTROID IS ON THE FLANGE AXIS WITH EITHER ZONE SELECTION.
2. IDLE CUPS B1 TO B4 HANG PAST THE ENDS OF TT-2026-S AND OVER THE ENDS OF TT-2436-G. ZONE B MUST BE OFF ON BOTH.
3. AT THE END OF PRESS DOWN THE IDLE CUPS OVER TT-2026-S SIT 8 BELOW THE FACE OF THE TOP, 7 ABOVE THE FENCE AND CENTERING ARMS.
4. TT-3072-P IS PICKED AT Y 375. THE OTHER FIVE ARE PICKED AT Y 305.
5. ON THE TRAPEZOID, ENDS ARE MEASURED TO THE SHARP CORNER (1524 LENGTH).
```
