# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-041-131\_132\_end\_plates\_revA.pdf

[Open the file](output/26-041-131_132_end_plates_revA.pdf) · PDF, 700 KB

2 drawn or scanned pages (700 KB).

## 26-041-131\_end\_plate\_wet\_revA.dxf

[Open the file](output/26-041-131_end_plate_wet_revA.dxf) · CAD drawing (DXF), 58 KB

```
Drawing with 26 objects on the layers 0, Defpoints, OUTLINE, ROD_HOLES, PORTS, DOWELS_FAR_SIDE, FEET_BOTTOM_EDGE, CENTER, TEXT
Text in the drawing:
26-041-131 END PLATE, WET END, REV A. 1:1, MM, ORIGIN AT PLATE CENTER, 24.40 THK
VIEW ON OUTSIDE FACE, CURRENT TAB SIDE UP (+Y)
ROD_HOLES DIA 8.5 THRU. PORTS DIA 26 THRU
DOWELS_FAR_SIDE DIA 5 H7 x 6.5 DEEP FROM INSIDE FACE. MIRROR X WHEN CUTTING THAT FACE
FEET_BOTTOM_EDGE M6 x 12 DEEP IN THE EDGE, 12.2 FROM INSIDE FACE
```

## 26-041-132\_end\_plate\_dry\_revA.dxf

[Open the file](output/26-041-132_end_plate_dry_revA.dxf) · CAD drawing (DXF), 57 KB

```
Drawing with 20 objects on the layers 0, Defpoints, OUTLINE, ROD_HOLES, DOWELS_FAR_SIDE, FEET_BOTTOM_EDGE, CENTER, TEXT
Text in the drawing:
26-041-132 END PLATE, DRY END, REV A. 1:1, MM, ORIGIN AT PLATE CENTER, 24.40 THK
VIEW ON OUTSIDE FACE, CURRENT TAB SIDE UP (+Y)
ROD_HOLES DIA 12.5 THRU
DOWELS_FAR_SIDE DIA 5 H7 x 6.5 DEEP FROM INSIDE FACE. MIRROR X WHEN CUTTING THAT FACE
FEET_BOTTOM_EDGE M6 x 12 DEEP IN THE EDGE, 12.2 FROM INSIDE FACE
```

## 26-041\_clamp-up\_and\_hardware.xlsx

[Open the file](output/26-041_clamp-up_and_hardware.xlsx) · Excel workbook, 130 KB

**Sheet: Build sheet**

| 26-041 clamp-up build sheet |   |   |   |
|---|---|---|---|
| 40-cell stack, Caballo Rim. Numbers come from the other sheets, so print after any change. |   |   |   |
| Set or cut | Value | Unit | How |
| Springs on each rod | 10 | discs | DS-25-12.2-1.5, all single, facing alternate ways. First disc outer rim down on washer D, last disc outer rim up against washer F |
| Spring stack height | 17.5 | mm | ±0.05. Discs only, between washers D and F. Over both washers it is 22.50. Free height is 20.5 |
| Nut torque at that height | 2.7805 | N·m | Cross-check, moly paste on. Expect 2.4 to 3.2. Outside that, stop and look. At the exact target load it is 2.74 |
| Rod cut length, M8 | 268 | mm | ±0.5. Make 8. About 5.3 of thread shows past the last nut at each end |
| Sleeve cut length, G10 12 x 8.4 | 210.2 | mm | ±0.1. Make 8. Ends 1.2 short of washer F. Do not cut long |
| Over the end plates, clamped | 216.341 | mm | Outside face to outside face. A check on the press closure |
| Clamp load | 2141.91 | N per rod | Target, 17,135 N on the stack |
| Length over rod ends | 268 | mm | Cabinet allows 285 |
| Design checks | ALL OK |   | All limits are listed in section 8 of Clamp-up |
| Not to scale. Letters match the hardware list. |   |   |   |
| Step |   |   |   |
| 1. Dry stack the plates and insulators without MEAs and measure the height. Nominal is 151.00. If it is off by more than 0.2, type it in Inputs before cutting sleeves and rods. |   |   |   |
| 2. Press one full spring stack on a piece of sleeve to 2,142 N and read the height. The catalog says 17.55. If it is off by more than 0.05, type it in Inputs and use the new set height. |   |   |   |
| 3. Close the cells and end plates in the press. The stack starts about 12 mm tall. Bring it within 5 mm of 216.3 over the end plates before starting any nut. |   |   |   |
| 4. Fit rods, then sleeves from the dry end until they stop on the inside face of 26-041-131. Then washer D, springs, washer F, full nut. Paste on the threads. |   |   |   |
| 5. Tighten in this order, hole numbers from 26-041-132: R2, R7, R3, R6, R1, R8, R4, R5. Take the springs down in even passes: 19.5, 18.5, then 17.50. |   |   |   |
| 6. Go round once more at the final height. Read the torque on each nut as it comes to height. |   |   |   |
| 7. Hold each full nut and lock the jam nut against it. Check the height again, and that three threads or more show at both ends. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow is typed in. Change these for the next stack and everything else follows. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Choices made for this stack |   |   |   |
| Disc spring stock no. | DS-25-12.2-1.5 |   | Pick from the list. See Spring options for why |
| Discs in series per rod | 10 |   | Use an even number, so an outer rim sits on both thrust washers |
| Discs nested in parallel | 1 |   | 1 = none nested |
| End plate stock no. | PL-1000 |   | Pick from the list. See Plate options |
| Rod position, inner pair, ±X | 30 | mm | Clears the current tab |
| Rod position, outer pair, ±X | 80 | mm | Clears the feet holes at ±60 |
| Rod position, both rows, ±Y | 70 | mm | 69 is the least that keeps 3 mm to the plate edge. 1 mm added for hole and sleeve play |
| End plate size along X | 210 | mm | Same as the bipolar plate |
| End plate size along Y | 174 | mm | Leaves 2 mm outside the 30 mm thrust washers |
| Spring height tolerance, ± | 0.05 | mm | Chosen so the proof test still passes at the tall end |
| Gap, sleeve end to nut-side washer, target | 1.2 | mm | Open even if springs are driven to 75 % of h0. Still reaches inside the last disc |
| Rod past the last nut, each end, target | 5 | mm | 4 threads, one more than the rule |
| Measured on the bench (leave blank to use nominal) |   |   |   |
| Height of plates and insulators dry stacked, no MEAs |   | mm | Nominal is 151.00. Sleeve and rod lengths follow |
| Height of one spring stack at the target load per rod |   | mm | Press reading on one full stack. Set height, sleeves and rods follow |
| Stack, from design basis rev 2 and drawing 26-041-110 |   |   |   |
| Cells | 40 |   | Design basis 1 |
| Active area, X | 125 | mm | Design basis 1 |
| Active area, Y | 80 | mm | Design basis 1 |
| Bipolar plate thickness | 3 | mm | Cells less one of these |
| Monopolar end plate thickness | 2 | mm | Two of these |
| CCM thickness | 0.035 | mm | Design basis 1 |
| Insulator thickness | 15 | mm | Two of these |
| Gasket groove depth | 0.8 | mm | 26-041-110 note 5 |
| Bead gasket free height | 1.4 | mm | 26-041-110 section |
| Subgasket frame thickness at the bead | 0.125 | mm | 26-041-110 section |
| Gasket centerline, active loop, X | 137 | mm | 26-041-110 |
| Gasket centerline, active loop, Y | 92 | mm | 26-041-110 |
| Gasket centerline, port loops, X | 28 | mm | 26-041-110 |
| Gasket centerline, port loops, Y | 26 | mm | 26-041-110 |
| Port loops | 6 |   | 26-041-110 |
| Gasket centerline corner radius | 4 | mm | 26-041-110 note 4 |
| Current tab width | 30 | mm | 26-041-120 |
| Bipolar plate and insulator size along Y | 120 | mm | 26-041-110, -120 |
| Port hole diameter, wet end plate | 26 | mm | 26-041-120 note 3 |
| Load cases, design basis 2 |   |   |   |
| Target GDL pressure | 1.2 | MPa |   |
| GDL pressure, least allowed | 1 | MPa | Cases B and D |
| GDL pressure, most allowed | 1.5 | MPa | Case C |
| Operating pressure | 50 | kPa g |   |
| Proof test pressure | 150 | kPa g |   |
| Shop temperature | 22 | °C |   |
| Hot shutdown temperature | 65 | °C |   |
| Coldest temperature | 5 | °C |   |
| Creep allowance per cell | 0.006 | mm |   |
| Gasket squeeze, least | 0.2 |   | D. Moore, gasket sheet |
| Gasket squeeze, most | 0.3 |   | D. Moore, gasket sheet |
| Expansion, per °C |   |   |   |
| Graphite/vinyl ester plate | 0 | /°C | Design basis 2 |
| PEI | 0.0001 | /°C | Design basis 2 |
| 6061 aluminum | 0 | /°C | Design basis 2 |
| A2 stainless rod and washer | 0 | /°C | Design basis 2 |
| Steel discs and thrust washers | 0 | /°C | Assumed, not in the design basis. Moves case C and D by under 0.01 MPa |
| Rods, sleeves and shop rules, design basis 3 to 6 |   |   |   |
| Tie rods | 8 |   |   |
| Rod diameter | 8 | mm | M8 |

… (30 more rows in the original file)

**Sheet: Clamp-up**

| Clamp-up calculation |   |   |   |   |   |
|---|---|---|---|---|---|
| Follows design basis section 2. Curves are read by straight line between the measured points. |   |   |   |   |   |
| 1. Gap and gasket squeeze at target pressure |   |   |   |   |   |
| Row below target in the GDL table | 6 |   |   |   |   |
| One GDL at target pressure | 0.1893 | mm |   |   | Mean of three coupons |
| Gap between plate lands, per cell | 0.4135 | mm |   |   | Two GDLs and the CCM |
| Bead height when clamped | 1.0885 | mm |   |   | Groove plus gap, less the subgasket frame |
| Gasket squeeze | 0.3115 | mm |   |   |   |
| Gasket squeeze, share of free height | 0.2225 |   |   |   | Must be 20 to 30 % |
| 2. Clamp load |   |   |   |   |   |
| Gasket centerline length, seven loops | 1057.93 | mm |   |   | Drawing 26-041-110 gives 1058 |
| Area inside the centerlines | 16875.9 | mm² |   |   | All seven loops, round corners taken off |
| Row below the squeeze in the gasket table | 6 |   |   |   |   |
| Gasket line load | 4.0565 | N/mm |   |   | Table is for 100 mm of bead |
| GDL load | 12000 | N |   |   |   |
| Gasket load | 4291.48 | N |   |   | Held at this value in every case |
| Separating force at operating pressure | 843.793 | N |   |   |   |
| Assembly load, whole stack | 17135.3 | N |   |   |   |
| Assembly load, each rod | 2141.91 | N |   |   |   |
| 3. Spring stack |   |   |   |   |   |
| Row of chosen disc | 8 |   |   |   |   |
| Disc free height l0 | 2.05 | mm |   |   |   |
| Disc cone height h0 | 0.55 | mm |   |   |   |
| Travel of one disc, mm (0, 25, 50, 75 % of h0) | 0 | 0.1375 | 0.275 | 0.4125 | Maker's sheet |
| Load of one disc, N | 0 | 1040 | 2005 | 2925 | Maker's sheet |
| Travel of each disc at assembly load | 0.2955 | mm |   |   |   |
| Share of h0 at assembly load | 0.5372 |   |   |   |   |
| Free height of the spring stack | 20.5 | mm |   |   |   |
| Spring stack height at assembly load, calculated | 17.5454 | mm |   |   | Discs only, washers not included |
| Same, after the press reading if there is one | 17.5454 | mm |   |   |   |
| Spring stack height to set | 17.5 | mm |   |   | Rounded down, so the load lands on the high side |
| Nut torque at assembly load | 2.7416 | N·m |   |   | T = K F d |
| Load on each rod at the set height | 2172.27 | N |   |   |   |
| Nut torque at the set height | 2.7805 | N·m |   |   | Cross-check only. The height governs |
| 4. Lengths |   |   |   |   |   |
| End plate, finished thickness | 24.4 | mm |   |   | Stock less the skim |
| Plates and insulators, no MEAs | 151 | mm |   |   |   |
| Stack between end plates, clamped | 167.541 | mm |   |   |   |
| Over the outside faces of the end plates, clamped | 216.341 | mm |   |   | Use this to check the press closure |
| Wet end plate inside face to nut-side washer | 211.441 | mm |   |   |   |
| Sleeve cut length | 210.2 | mm |   |   | Tolerance ±0.1 |
| Gap, sleeve to nut-side washer | 1.2408 | mm |   |   | Stays the same in all cases. The rod fixes both ends |
| Gap left if springs were driven to 75 % of h0 | 0.1158 | mm |   |   | Far past any case. Still not touching |
| Sleeve reach inside the last disc | 0.5092 | mm |   |   | Keeps the last disc on the sleeve, off the threads |
| Rod length needed | 267.441 | mm |   |   |   |
| Rod cut length | 268 | mm |   |   | Tolerance ±0.5. This is the length over the rod ends |
| Rod past the last nut, each end | 5.2796 | mm |   |   | If shared evenly |
| Nut to nut length | 240.441 | mm |   |   | Length of rod that expands |
| Stack, how tall before it is pressed | 12.4592 | mm |   |   | Taller than the clamped length by this much |
| Nuts can be started once the stack is within | 5 | mm |   |   | of its clamped length, springs free, jam nut off |
| 5. Expansion |   |   |   |   |   |
| Stack, end plates and spring hardware, per °C | 0.0064 | mm/°C |   |   | MEAs and gaskets ignored |
| Rods, nut to nut, per °C | 0.0041 | mm/°C |   |   |   |
| Extra squeeze on the springs, per °C | 0.0022 | mm/°C |   |   | Stack grows more than the rods |
| 6. Load cases |   |   |   |   |   |
|   | A. As assembled | B. Proof test | C. Hot, shut down | D. End of life, cold |   |
| Gas pressure, kPa g | 50 | 150 | 0 | 50 |   |
| Stack temperature, °C | 22 | 22 | 65 | 5 |   |
| Creep, mm | 0 | 0 | 0 | 0.24 | Cells x allowance per cell |
| Change in spring stack squeeze, mm | 0 | 0 | 0.0959 | -0.2779 | Plus is more squeeze |

… (58 more rows in the original file)

**Sheet: Spring options**

| Spring options |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every disc on the shelf, at the most in series that stock and the 14 limit allow. Below that, nested stacks and the near choices. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GDL pressures at the calculated height. Same clamp load, expansion and creep as the Clamp-up sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Disc | In series | Nested | Bore fits sleeve | Discs needed | On hand | Share of h0 at A | Share of h0 at C | Share of h0 at D | GDL at C, MPa | GDL at D, MPa | Height at A, mm | Result |   |   |   |
| DS-16-8.2-0.9 | 14 | 1 | too small | 112 | 160 | flat | flat | flat | 1.3048 | 1.1418 | 9.5111 | Will not go over the sleeve | 0 | 0.0875 | 0.175 |
| DS-18-8.2-1 | 14 | 1 | too small | 112 | 200 | flat | flat | flat | 1.3047 | 1.1419 | 11.7105 | Will not go over the sleeve | 0 | 0.1 | 0.2 |
| DS-20-8.2-1 | 14 | 1 | too small | 112 | 220 | flat | flat | flat | 1.2997 | 1.156 | 11.6347 | Will not go over the sleeve | 0 | 0.1375 | 0.275 |
| DS-20-10.2-1.1 | 14 | 1 | too small | 112 | 120 | flat | flat | flat | 1.3074 | 1.1336 | 14.8909 | Will not go over the sleeve | 0 | 0.1125 | 0.225 |
| DS-22.5-11.2-1.25 | 11 | 1 | too small | 88 | 90 | 0.8383 | 0.8559 | 0.7877 | 1.3181 | 1.1029 | 14.6394 | Will not go over the sleeve | 0 | 0.125 | 0.25 |
| DS-25-12.2-0.9 | 8 | 1 | yes | 64 | 64 | flat | flat | flat | 1.2966 | 1.1657 | 0.2527 | Squeezed past 75 % of h0 | 0 | 0.175 | 0.35 |
| DS-25-12.2-1.25 | 7 | 1 | yes | 56 | 60 | 0.7214 | 0.7414 | 0.6646 | 1.3252 | 1.0836 | 10.1149 | Works | 0 | 0.175 | 0.35 |
| DS-25-12.2-1.5 | 12 | 1 | yes | 96 | 100 | 0.5372 | 0.5516 | 0.4951 | 1.3268 | 1.0755 | 21.0545 | Works | 0 | 0.1375 | 0.275 |
| DS-28-14.2-1.5 | 5 | 1 | loose | 40 | 40 | 0.5494 | 0.5795 | 0.4637 | 1.3682 | 0.9537 | 8.9645 | GDL falls below limit at end of life | 0 | 0.1625 | 0.325 |
| DS-31.5-16.3-1.75 | 3 | 1 | loose | 24 | 24 | 0.3969 | 0.4437 | 0.2641 | 1.4763 | 0.656 | 6.5166 | GDL falls below limit at end of life | 0 | 0.175 | 0.35 |
| Nested stacks and near choices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DS-25-12.2-0.9 | 2 | 3 | yes | 48 | 64 | 0.5802 | 0.6505 | 0.381 | 1.4296 | 0.7145 | 5.9877 | GDL falls below limit at end of life | 0 | 0.175 | 0.35 |
| DS-25-12.2-0.9 | 4 | 2 | yes | 64 | 64 | 0.9953 | flat | 0.8957 | 1.3326 | 1.063 | 7.2132 | Squeezed past 75 % of h0 | 0 | 0.175 | 0.35 |
| DS-25-12.2-1.25 | 3 | 2 | yes | 48 | 60 | 0.3262 | 0.3728 | 0.1935 | 1.5006 | 0.539 | 8.915 | GDL falls below limit at end of life | 0 | 0.175 | 0.35 |
| DS-25-12.2-1.5 | 6 | 1 | yes | 48 | 100 | 0.5372 | 0.5667 | 0.4528 | 1.3713 | 0.9447 | 10.5272 | GDL falls below limit at end of life | 0 | 0.1375 | 0.275 |
| DS-25-12.2-1.5 | 8 | 1 | yes | 64 | 100 | 0.5372 | 0.5592 | 0.474 | 1.3491 | 1.0101 | 14.0363 | Works | 0 | 0.1375 | 0.275 |
| DS-25-12.2-1.5 | 10 | 1 | yes | 80 | 100 | 0.5372 | 0.5546 | 0.4867 | 1.3357 | 1.0493 | 17.5454 | CHOSEN | 0 | 0.1375 | 0.275 |
| DS-25-12.2-1.5 | 12 | 1 | yes | 96 | 100 | 0.5372 | 0.5516 | 0.4951 | 1.3268 | 1.0755 | 21.0545 | Works | 0 | 0.1375 | 0.275 |
| Why ten of DS-25-12.2-1.5. It fits the 12 mm sleeve and carries the load near mid travel. Eight discs pass case D with only 0.01 MPa in hand. Twelve pass too, but case B sets the margin and extra discs do not help it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seven of DS-25-12.2-1.25 also pass on paper. They run at about 74 % of h0 hot, against a 75 % limit, so a small setting error takes them over. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| An odd number in series puts one inner rim on a washer. An even number keeps outer rims on both. Working columns O to Z are hidden. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Plate options**

| End plate options |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Simple beam across the two rod rows, clamp load spread over the active area width. |   |   |   |   |   |   |   |   |
| Load is the highest of all cases at the short end of the height tolerance (Clamp-up section 7). |   |   |   |   |   |   |   |   |
| Stock no. | Stock, mm | Finished, mm | Deflection, dry end, mm | Deflection, wet end, mm | Bending stress, MPa | Over rod ends, mm | On hand | Result |
| PL-0625 | 15.875 | 14.875 | 0.225 | 0.299 | 77.9144 | 249 | 1 | Bends too much |
| PL-0750 | 19.05 | 18.05 | 0.1259 | 0.1674 | 52.9148 | 255 | 2 | Bends too much |
| PL-1000 | 25.4 | 24.4 | 0.051 | 0.0677 | 28.9569 | 268 | 2 | CHOSEN, thinnest that works |
| PL-1250 | 31.75 | 30.75 | 0.0255 | 0.0338 | 18.2323 | 281 | 1 | Works |
| Wet end takes both columns of port holes out of the plate width for the full span. That overstates the loss, since the holes only cover part of it. |   |   |   |   |   |   |   |   |
| Deflection goes with span cubed, so moving the rods in to y = 69 does not rescue the 3/4 in plate. Nor does the full 235 width. |   |   |   |   |   |   |   |   |
| Cross-check done outside this sheet: a plate finite element model with the real rod, port and gasket layout, at the case C load for the calculated height, gave 0.054 mm dry end and 0.064 mm wet end for 24.40 mm, and 0.147 mm wet end for 18.05 mm. |   |   |   |   |   |   |   |   |

**Sheet: Hardware list**

| Hardware list, one stack |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All from stock counted 2026-11-13. Letters match the sketch on the build sheet. |   |   |   |   |   |   |   |   |   |   |
| Item | Stock no. | Description | Size | Qty per stack | Unit | On hand | Left over | Unit cost, \$ | Cost, \$ | Use |
| A, G | NT-M8 | Hex nut, DIN 934 | M8, 6.5 high, 13 AF | 16 | ea | 140 | 124 | 0.11 | 1.76 | One at the wet end, one at the dry end of each rod |
| B | WA-M8 | Flat washer, DIN 125 | 8.4 x 16 x 1.6 | 8 | ea | 260 | 252 | 0.05 | 0.4 | Wet end, between nut and plate |
| C | SL-12-84 | Tube, insulating | OD 12.0 x ID 8.4 x 1 m | 2 | pc | 5 | 3 | 14.6 | 29.2 | Cut 8 sleeves at 210.2 ±0.1, 4 from a length |
| D | WA-12-H | Thrust washer, hardened | 12.5 x 30 x 2.0 | 8 | ea | 52 | 44 | 0.88 | 7.04 | On the dry end plate, under the springs |
| E | DS-25-12.2-1.5 | Disc spring, DIN 2093 | 25 x 12.2 x 1.5 | 80 | ea | 100 | 20 | 0.52 | 41.6 | 10 per rod, single, alternating |
| F | WA-M8-H | Thrust washer, hardened | 8.4 x 30 x 3.0 | 8 | ea | 48 | 40 | 0.92 | 7.36 | Between springs and nut |
| H | NT-M8-J | Jam nut, DIN 439 | M8, 4.0 high, 13 AF | 8 | ea | 85 | 77 | 0.12 | 0.96 | Dry end, against the full nut |
| J | RD-M8-1M | Threaded rod | M8 x 1.25 x 1 m | 3 | pc | 6 | 3 | 7.85 | 23.55 | Cut 8 rods at 268 ±0.5, 3 from a length |
| K | PN-5-12 | Dowel pin, ISO 8734 | 5 m6 x 12 | 4 | ea | 40 | 36 | 0.36 | 1.44 | Two per end plate, 6 mm into plate and 6 mm into insulator |
| L | PL-1000 | Plate | 1 in x 12 x 24 in | 1 | pc | 2 | 1 | 117 | 117 | Makes 26-041-131 and 26-041-132, both from one piece |
| M | SC-M6-16 | Socket head cap screw | M6 x 16 | 4 | ea | 120 | 116 | 0.16 | 0.64 | Feet, two per end plate. Rail plus washer must be 4 mm or more, or the screw bottoms |
| N | WA-M6 | Flat washer, DIN 125 | 6.4 x 12 x 1.6 | 4 | ea | 300 | 296 | 0.04 | 0.16 | Under the feet screws, since the rails are slotted. Not called for in the design basis |
| P | MP-100 | Moly assembly paste | 1 lb can | as needed | can | 2 |   | 28 |   | Threads of all rods. Not in the total |
|   | Total |   |   |   |   |   |   |   | 231.11 | Whole bars, tubes and plate, last price paid |
|   | Everything is on the shelf |   |   |   |   |   |   |   |   |   |
|   | Not listed: plates, MEAs, GK-14 gaskets, insulators, current collectors and the G1/4 fittings. |   |   |   |   |   |   |   |   |   |

**Sheet: Test data**

| Press data, D. Moore |   |   |   |   |   |
|---|---|---|---|---|---|
| Copied from 26-041\_compression\_data.xlsx. The averages are live. |   |   |   |   |   |
| GDL lot 88213, 2026-10-29. Thickness of one GDL, mm, third loading cycle. |   |   |   |   |   |
| Pressure, MPa | Coupon A | Coupon B | Coupon C | Mean |   |
| 0 | 0.2371 | 0.235 | 0.2329 | 0.235 |   |
| 0.2 | 0.2215 | 0.2206 | 0.2194 | 0.2205 |   |
| 0.4 | 0.2135 | 0.2109 | 0.2101 | 0.2115 |   |
| 0.6 | 0.206 | 0.2043 | 0.2032 | 0.2045 |   |
| 0.8 | 0.1998 | 0.1983 | 0.1974 | 0.1985 |   |
| 1 | 0.1953 | 0.1937 | 0.1915 | 0.1935 |   |
| 1.25 | 0.1895 | 0.1877 | 0.1874 | 0.1882 |   |
| 1.5 | 0.1854 | 0.1842 | 0.1818 | 0.1838 |   |
| 2 | 0.1788 | 0.1756 | 0.1757 | 0.1767 |   |
| Bead gasket GK-14, 2026-10-30. Force in N on a 100 mm length, third loading cycle. |   |   |   |   |   |
| Squeeze, mm | Sample 1 | Sample 2 | Sample 3 | Mean | Squeeze, % |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.1 | 98 | 87 | 91 | 92 | 7.1429 |
| 0.15 | 157 | 149 | 144 | 150 | 10.7143 |
| 0.2 | 223 | 216 | 212 | 217 | 14.2857 |
| 0.25 | 306 | 287 | 289 | 294 | 17.8571 |
| 0.3 | 393 | 373 | 380 | 382 | 21.4286 |
| 0.35 | 498 | 483 | 474 | 485 | 25 |
| 0.4 | 611 | 601 | 606 | 606 | 28.5714 |
| 0.45 | 767 | 747 | 742 | 752 | 32.1429 |

**Sheet: Stock**

| Stock on hand, hardware and material |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from TSW\_stock\_list\_2026-11-13.xlsx (J. Baker). Replace with the new count for the next job. |   |   |   |   |   |   |   |   |
| Stock no. | Description | Size | Material / grade | Unit | On hand | Unit cost | Bin | Remarks |
| PL-0625 | Plate | 5/8 in x 12 x 24 in | 6061-T651 | pc | 1 | 74 | Rack 2 | E = 68.9 GPa, yield 276 MPa (all 6061 plate) |
| PL-0750 | Plate | 3/4 in x 12 x 24 in | 6061-T651 | pc | 2 | 88.5 | Rack 2 |   |
| PL-1000 | Plate | 1 in x 12 x 24 in | 6061-T651 | pc | 2 | 117 | Rack 2 |   |
| PL-1250 | Plate | 1-1/4 in x 12 x 24 in | 6061-T651 | pc | 1 | 146 | Rack 2 |   |
| PL-G10-250 | Sheet | 1/4 in x 12 x 12 in | G10/FR4 | pc | 3 | 31.2 | Rack 1 |   |
| RD-M6-1M | Threaded rod | M6 x 1 m | A2-70 | pc | 4 | 5.1 | R1 |   |
| RD-M8-1M | Threaded rod | M8 x 1.25 x 1 m | A2-70 | pc | 6 | 7.85 | R1 | Stress area 36.6 mm2, yield 450 MPa min |
| RD-M10-1M | Threaded rod | M10 x 1.5 x 1 m | A2-70 | pc | 2 | 11.4 | R1 |   |
| SL-12-84 | Tube, insulating | OD 12.0 x ID 8.4 x 1 m | G10 | pc | 5 | 14.6 | R1 | Tie rod sleeve, M8 |
| SL-10-64 | Tube, insulating | OD 10.0 x ID 6.4 x 1 m | G10 | pc | 3 | 12.9 | R1 | Tie rod sleeve, M6 |
| NT-M8 | Hex nut, DIN 934 | M8, 6.5 high, 13 AF | A2-70 | ea | 140 | 0.11 | B04 |   |
| NT-M8-J | Jam nut, DIN 439 | M8, 4.0 high, 13 AF | A2-035 | ea | 85 | 0.12 | B04 | Locking |
| NT-M6 | Hex nut, DIN 934 | M6, 5.0 high, 10 AF | A2-70 | ea | 200 | 0.07 | B03 |   |
| NT-M10 | Hex nut, DIN 934 | M10, 8.0 high, 17 AF | A2-70 | ea | 36 | 0.19 | B05 |   |
| WA-M8 | Flat washer, DIN 125 | 8.4 x 16 x 1.6 | A2 | ea | 260 | 0.05 | B04 |   |
| WA-M8-H | Thrust washer, hardened | 8.4 x 30 x 3.0 | Steel, Zn-Ni | ea | 48 | 0.92 | B04 | Goes on nut side of disc springs |
| WA-12-H | Thrust washer, hardened | 12.5 x 30 x 2.0 | Steel, Zn-Ni | ea | 52 | 0.88 | B04 | Goes under disc springs on aluminum |
| WA-M6 | Flat washer, DIN 125 | 6.4 x 12 x 1.6 | A2 | ea | 300 | 0.04 | B03 |   |
| PN-5-12 | Dowel pin, ISO 8734 | 5 m6 x 12 | A1 | ea | 40 | 0.36 | B09 | 6 mm in each part |
| PN-4-10 | Dowel pin, ISO 8734 | 4 m6 x 10 | A1 | ea | 25 | 0.31 | B09 |   |
| SC-M6-16 | Socket head cap screw | M6 x 16 | A2-70 | ea | 120 | 0.16 | B03 | Cabinet feet |
| SC-M4-12 | Socket head cap screw | M4 x 12 | A2-70 | ea | 180 | 0.09 | B02 |   |
| FT-G14-8 | Push fitting, straight | G1/4 x 8 mm tube, 17 AF | PP/EPDM | ea | 22 | 6.4 | C02 | Long shank, 45 under hex |
| FT-G14-10 | Push fitting, straight | G1/4 x 10 mm tube, 17 AF | PP/EPDM | ea | 14 | 7.1 | C02 | Long shank, 45 under hex |
| GK-14 | Bead gasket, molded set | 1.40 free height | Silicone 40A | set | 46 | 9.75 | D01 | 26-041, 1 set per cell |
| MP-100 | Moly assembly paste | 1 lb can | - | can | 2 | 28 | Bench | K = 0.16 on A2 rod and nut |
| OR-2-012 | O-ring | AS568-012 | EPDM 70 | ea | 95 | 0.14 | D03 |   |
| OR-2-112 | O-ring | AS568-112 | EPDM 70 | ea | 60 | 0.17 | D03 |   |

**Sheet: Stock discs**

| Stock on hand, disc springs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from TSW\_stock\_list\_2026-11-13.xlsx. mm and N, one disc, maker's sheet values. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stock no. | De | Di | t | l0 | h0 | s @ 0.25 h0 | F @ 0.25 h0 | s @ 0.50 h0 | F @ 0.50 h0 | s @ 0.75 h0 | F @ 0.75 h0 | On hand | Unit cost | Remarks |
| DS-16-8.2-0.9 | 16 | 8.2 | 0.9 | 1.25 | 0.35 | 0.0875 | 365 | 0.175 | 695 | 0.2625 | 1015 | 160 | 0.21 |   |
| DS-18-8.2-1 | 18 | 8.2 | 1 | 1.4 | 0.4 | 0.1 | 425 | 0.2 | 815 | 0.3 | 1180 | 200 | 0.24 |   |
| DS-20-8.2-1 | 20 | 8.2 | 1 | 1.55 | 0.55 | 0.1375 | 495 | 0.275 | 915 | 0.4125 | 1295 | 220 | 0.27 |   |
| DS-20-10.2-1.1 | 20 | 10.2 | 1.1 | 1.55 | 0.45 | 0.1125 | 550 | 0.225 | 1050 | 0.3375 | 1520 | 120 | 0.29 |   |
| DS-22.5-11.2-1.25 | 22.5 | 11.2 | 1.25 | 1.75 | 0.5 | 0.125 | 695 | 0.25 | 1330 | 0.375 | 1930 | 90 | 0.38 |   |
| DS-25-12.2-0.9 | 25 | 12.2 | 0.9 | 1.6 | 0.7 | 0.175 | 365 | 0.35 | 645 | 0.525 | 860 | 64 | 0.41 |   |
| DS-25-12.2-1.25 | 25 | 12.2 | 1.25 | 1.95 | 0.7 | 0.175 | 850 | 0.35 | 1575 | 0.525 | 2215 | 60 | 0.46 |   |
| DS-25-12.2-1.5 | 25 | 12.2 | 1.5 | 2.05 | 0.55 | 0.1375 | 1040 | 0.275 | 2005 | 0.4125 | 2925 | 100 | 0.52 | Full box of 100 |
| DS-28-14.2-1.5 | 28 | 14.2 | 1.5 | 2.15 | 0.65 | 0.1625 | 1035 | 0.325 | 1970 | 0.4875 | 2840 | 40 | 0.66 |   |
| DS-31.5-16.3-1.75 | 31.5 | 16.3 | 1.75 | 2.45 | 0.7 | 0.175 | 1390 | 0.35 | 2670 | 0.525 | 3870 | 24 | 0.93 | Left over from 25-009 |
