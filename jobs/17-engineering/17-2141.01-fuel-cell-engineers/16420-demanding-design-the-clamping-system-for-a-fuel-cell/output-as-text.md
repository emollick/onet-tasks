# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EP-096-03\_revA\_free\_end\_plate.dxf

[Open the file](output/EP-096-03_revA_free_end_plate.dxf) · CAD drawing (DXF), 55 KB

```
Drawing with 81 objects on the layers 0, Defpoints, OUTLINE, THRU, CBORE, SEAT, TAP-EDGE, HIDDEN, CENTRE, TEXT, DIM
Text in the drawing:
EP-096-03 A
TOP EDGE, seen from above. Outer face at the bottom of this view.
SECTION AT X = +95, looking toward +X (outer face on the right)
EP-096-03 REV A   FREE END PLATE   KINZIE STACK SERVICE CO.   mm, 1:1
MAIN VIEW: OUTER FACE. Origin at plate centre.
MATERIAL: ASTM A36 plate, finished 24.5 +0/-0.2. Zinc B633 Fe/Zn 8 type V after machining.
10X 11.0 THRU (layer THRU), recess 42.0 dia x 18.0 deep from the OUTER face (layer CBORE).
Tolerances and notes: drawing EP-096-03 rev A governs.
```

## EP-096-04\_revA\_port\_end\_plate.dxf

[Open the file](output/EP-096-04_revA_port_end_plate.dxf) · CAD drawing (DXF), 71 KB

```
Drawing with 152 objects on the layers 0, Defpoints, OUTLINE, THRU, CBORE, SEAT, TAP-EDGE, HIDDEN, CENTRE, TEXT, DIM
Text in the drawing:
AIR IN
AIR OUT
COOL IN
COOL OUT
H2 IN
H2 OUT
TOP
EP-096-04 A
TOP EDGE, seen from above. Outer face at the bottom of this view.
2X M8x1.25-6H, 16 min full thread, mid-thickness.
The same two in the bottom edge.
SECTION AT X = +95, looking toward +X (outer face on the right)
EP-096-04 REV A   PORT END PLATE   KINZIE STACK SERVICE CO.   mm, 1:1
MAIN VIEW: OUTER FACE. Origin at plate centre.
MATERIAL: ASTM A36 plate, finished 24.5 +0/-0.2. Zinc B633 Fe/Zn 8 type V after machining.
10X 11.0 THRU (layer THRU), counterbore 26.0 dia x 13.0 deep from the OUTER face (layer CBORE).
Port bores on layer THRU: 32.0 H8, 28.0 H8, 20.0 H8. Flat seats on layer SEAT are not cut lines.
MIRROR IMAGE of the cell plate view: air ports are on the right (+X). Do not reverse.
Tolerances and notes: drawing EP-096-04 rev A governs.
```

## KR-9\_96-cell\_clamping\_calculations.xlsx

[Open the file](output/KR-9_96-cell_clamping_calculations.xlsx) · Excel workbook, 233 KB

**Sheet: Summary**

| KR-9 96-cell stack clamping: result |   |   |   |   |   |
|---|---|---|---|---|---|
| All values are live. Change a yellow cell on "Inputs" and this page follows. Requirements: MIS-2216 rev C. |   |   |   |   |   |
| Check | Value | Limit | Margin | Result | Where |
| Anode land pressure, lowest, MPa | 1.1079 | 1 | 0.1079 | PASS | State S5 at 15,000 h: -28 C, pressures on |
| Cathode land pressure, highest, MPa | 1.8837 | 2 | 0.0581 | PASS | First cold start: stack hot, rods cold, just vented |
| Seal squeeze, lowest | 0.2569 | 0.2 | 0.0569 | PASS | First build, dry |
| Seal squeeze, highest | 0.2718 | 0.3 | 0.0282 | PASS | End of life |
| Free end plate bow, mm | 0.0395 | 0.06 | 0.3422 | PASS | At the highest load of the High case, thin limit |
| Port end plate bow, mm | 0.0419 | 0.06 | 0.3025 | PASS | The same |
| Overall length, longest, mm | 486.1 | 487 | 0.9 mm | PASS | Rod end to port end plate face; nominal is 0.6 less |
| Disc deflection / h0, highest | 0.5537 | 0.75 | 0.2617 | PASS |   |
| Disc deflection / h0, lowest | 0.3418 | 0.15 | 1.2784 | PASS |   |
| Solution converged, largest residual, N | 0.0995 | 5 |   | PASS | If FAIL, the input is far from the design; do not use the page |
| With every tolerance at its worst side together |   |   |   |   |   |
| Anode land pressure, lowest, MPa | 0.9705 | 1 | -0.0295 |   | Low case |
| Cathode land pressure, highest, MPa | 2.0203 | 2 | -0.0102 |   | High case |
| Not expected together: of 2,000 stacks drawn at random inside the tolerances, 1 went outside 1.0 to 2.0 MPa ("States"). |   |   |   |   |   |
| Design |   |   |   |   |   |
| Load set on the stack | 19.8 kN, at build and again after the acceptance run |   |   |   |   |
| Springs | 12 x FR-40x20.4x1.5-P per rod, single, alternating, 120 per stack |   |   |   |   |
| Seal | Addison S14-135 |   |   |   |   |
| End plates | A36 steel, 24.5 port, 24.5 free, 240 x 310 |   |   |   |   |
| Tie rods | M10 A193 B7 threaded rod, ten, 484.5 long |   |   |   |   |
| Load left at -28 C after 15,000 h | 17.6 kN nominal |   |   |   |   |
| Load found before the second setting, expected | 18.2 kN nominal, 16.9 to 19.0 |   |   |   |   |
| Assumptions to check |   |   |   |   |   |
| 1. Pressures are means over each cell. End plate bow is held to the MIS limit and is not added to them. |   |   |   |   |   |
| 2. GDL loss is carried on from 1,000 h to 15,000 h on the supplier's log line. Supplier data are at 80 C; the stack runs at 66 C, so this is on the safe side. |   |   |   |   |   |
| 3. For unloading from less than 2.0 MPa, the supplier's 2.0 MPa unloading curve is shifted to the pressure reached. Membrane creep and GDL expansion are neglected. |   |   |   |   |   |
| 4. The membrane stays wet after the acceptance run. Set wet\_keep to 0 for a full dry-out. |   |   |   |   |   |
| 5. Rods at 33 C on the acceptance stand (not measured). |   |   |   |   |   |
| 6. Overall length is measured from the port end plate outer face. Port fittings are part of the manifold interface. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are the inputs. The name in column D is the name used in the formulas. |   |   |   |   |
| Item | Value | Unit | Name | Source / remark |
| Design choices |   |   |   |   |
| Disc spring | FR-40x20.4x1.5 |   | SprPart | Fox River FR-25 part number without finish suffix. Order with suffix -P |
| Discs per rod, single, alternating | 12 | ea | N\_disc | Even number, so that both ends of the column rest on the large diameter |
| Seal bead free height | 1.35 | mm | Bead | Addison S14-135 |
| Clamp load set on the press, F set | 19800 | N | F\_set | Total of ten rods, at 20 C. Set at build and again after the 24 h acceptance run |
| End plate material | A36 steel |   | EPmat | Row name in "Materials" |
| Port end plate thickness, finished | 24.5 | mm | T\_port | From 1 in plate, 25.4 supplied, 0.8 clean-up |
| Free end plate thickness, finished | 24.5 | mm | T\_free | Same stock |
| Thickness tolerance, minus | 0.2 | mm | T\_tol | Drawings: +0 / -0.2. Bow is checked at the thin limit |
| Spring recess depth, free end plate | 18 | mm | Rec | 42 dia, outer face |
| Nut counterbore depth, port end plate | 13 | mm | Cb | 26 dia, outer face |
| Tie rod material | 4140 HT / A193 B7 |   | RodMat | Stock item TR-M10-B7-3M |
| Tie rod length | 484.5 | mm | L\_rod | Cut length, +/-0.3 |
| Rod end below port end plate outer face | 1 | mm | Setb | Set with a depth micrometer at assembly, +/-0.3 |
| Guide tube length | 22 | mm | L\_tube | Cut from TU-20x10.2, +/-0.1 |
| Cell stack |   |   |   |   |
| Cells | 96 | ea | n\_cell | MIS-2216 sec. 3 |
| Plates | 97 | ea | n\_plate | MIS-2216 sec. 3 |
| Plate thickness, mean of accepted plates | 3.6197 | mm | t\_plate | QP-07 lot B2602, mean of 99 accepted plates (drawing: 3.60 nominal) |
| Plate taper, top minus bottom, over 280 mm | 0.0105 | mm | taper | QP-07. All plates build the same way round, so the taper adds up |
| Membrane with electrodes, dry | 0.03 | mm | t\_mea | MIS-2216 sec. 3 |
| Membrane swelling, dry to wet | 0.12 |   | swell | MIS-2216 sec. 3 |
| Share of swelling kept after the acceptance run | 1 |   | wet\_keep | 1 = stays wet. Put 0 to see the effect of a full dry-out in service |
| Groove depth, each plate | 0.3 | mm | groove | BP-220-14 section B-B |
| Collector thickness, each of 2 | 2 | mm | t\_coll | MIS-2216 sec. 3 |
| Insulator thickness, each of 2 | 10 | mm | t\_ins | MIS-2216 sec. 3 |
| Active width | 110 | mm | act\_w | BP-220-14 |
| Active height | 200 | mm | act\_h | BP-220-14 |
| Anode land width | 1 | mm | land\_a | BP-220-14 section A-A |
| Cathode land width | 0.8 | mm | land\_c | BP-220-14 rev B (ECN-311; was 1.00 at rev A) |
| Land pitch | 2 | mm | pitch | BP-220-14 section A-A |
| Plate expansion through thickness | 0 | 1/K | a\_plate | BP-220-14 note 4 |
| Limits |   |   |   |   |
| Minimum contact pressure under the lands | 1 | MPa | p\_lo | Norwood TDS-235 |
| Maximum contact pressure under the lands | 2 | MPa | p\_hi | Norwood TDS-235, membranes of 20 micron or less (CCM-15 is 15 micron) |
| Seal squeeze, lowest | 0.2 |   | sq\_lo | Addison S14-DS |
| Seal squeeze, highest | 0.3 |   | sq\_hi | Addison S14-DS |
| End plate bow, highest | 0.06 | mm | bow\_lim | MIS-2216 4.4 |
| Overall length, highest | 487 | mm | L\_lim | MIS-2216 2.1 |
| Largest disc deflection / h0 | 0.75 |   | sh\_hi | Fox River use notes |
| Smallest disc deflection / h0 | 0.15 |   | sh\_lo | Fox River use notes |
| Pressures (gauge) |   |   |   |   |
| H2, running | 0.07 | MPa | pH\_run | MIS-2216 sec. 5 |
| Air, running | 0.055 | MPa | pA\_run | MIS-2216 sec. 5 |
| Coolant, running | 0.07 | MPa | pC\_run | MIS-2216 sec. 5 |
| All circuits, leak test | 0.1 | MPa | p\_leak | MIS-2216 sec. 5 |
| Temperatures |   |   |   |   |
| Bench | 20 | C | T\_ref | MIS-2216 sec. 5 |
| Stack, at the worst moment of a cold start | 64.7 | C | T\_core\_tr | FT-26-01: the minute with the largest growth of stack against rods |
| Rods, at the same moment | -16.275 | C | T\_rod\_tr | FT-26-01: mean of four rods at that minute |
| Stack, running in 40 C ambient | 66 | C | T\_hot | MIS-2216 sec. 5 |
| Rods, running in 40 C ambient | 49 | C | T\_rod\_hot | MIS-2216 sec. 5 |
| Rods, on the acceptance stand | 33 | C | T\_rod\_std | ASSUMED: interpolated between freezer trial (-6 C at -28 C) and 49 C at 40 C, for a 20 C shop |
| Parked in the freezer, all parts | -28 | C | T\_cold | MIS-2216 sec. 5 S5 |
| Time |   |   |   |   |
| Acceptance run before the load is set again | 24 | h | h\_acc | BS-084 step A |
| Check points in service | 1000 | h | h\_1 |   |

… (15 more rows in the original file)

**Sheet: States**

| Load states over the life of the stack |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nominal; then "Low" and "High" with every tolerance on "Inputs" at its worst side together. Pressures are under the lands, mean over the cell. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | NOMINAL |   |   |   |   |   |   | LOW CASE |   |   |   |   | HIGH CASE |
| No | State | Type | F N | Anode MPa | Cathode MPa | Squeeze | s/h0 | Seal N | Nominal inside limits? | F N | Anode MPa | Cathode MPa | Squeeze | s/h0 | F N |
| 1 | S1 Build, dry, new | contact, seal | 19800 | 1.402 | 1.7525 | 0.2575 | 0.5094 | 4378.15 | PASS | 19302 | 1.341 | 1.6763 | 0.2562 | 0.4115 | 20298 |
| 2 | S4 Acceptance stand, hot, vented, no settling yet | contact, seal | 20934.2 | 1.507 | 1.8837 | 0.2569 | 0.5487 | 4357.44 | PASS | 20272 | 1.4317 | 1.7896 | 0.2554 | 0.4524 | 21980.6 |
| 3 | S3 Acceptance stand, end of run | contact, seal | 19431.5 | 1.1796 | 1.4745 | 0.2625 | 0.4969 | 4180.74 | PASS | 18296.3 | 1.0606 | 1.3258 | 0.2614 | 0.3972 | 20458.4 |
| 4 | S1 After the run, as found | contact, seal | 18237.1 | 1.2761 | 1.5951 | 0.2631 | 0.4575 | 4200.19 | PASS | 16850.9 | 1.1345 | 1.4181 | 0.2619 | 0.3588 | 19021.9 |
| 5 | S1 Load set again | contact, seal | 19800 | 1.4153 | 1.7692 | 0.2641 | 0.5094 | 4231.34 | PASS | 19302 | 1.3526 | 1.6907 | 0.2635 | 0.4115 | 20298 |
| 6 | S2 Leak test | seal only | 20239.2 | 1.1564 | 1.4456 | 0.2625 | 0.5244 | 4181.36 | PASS | 19455.1 | 1.0687 | 1.3359 | 0.2616 | 0.4292 | 21228.1 |
| 7 | S4 Cold start, stack hot, rods cold, vented, first use | contact, seal | 20806.3 | 1.502 | 1.8776 | 0.2658 | 0.5442 | 4283.88 | PASS | 20132.6 | 1.4237 | 1.7797 | 0.265 | 0.4484 | 21827 |
| 8 | S3 The same, pressures on, first use | contact, seal | 21076.6 | 1.3226 | 1.6533 | 0.2648 | 0.5537 | 4252.21 | PASS | 20463 | 1.2499 | 1.5624 | 0.264 | 0.4579 | 22132.9 |
| 9 | S3 Running in 40 C ambient, first use | contact, seal | 20503.6 | 1.2714 | 1.5893 | 0.2645 | 0.5336 | 4242.82 | PASS | 19791.2 | 1.19 | 1.4875 | 0.2636 | 0.4387 | 21426.6 |
| 10 | S5 Cold start at -28 C, first use | contact, seal | 19242.6 | 1.1589 | 1.4486 | 0.2637 | 0.4906 | 4219.59 | PASS | 18312 | 1.0584 | 1.323 | 0.2626 | 0.3977 | 19858.5 |
| 11 | S1 Back at 20 C, first use | contact, seal | 19511 | 1.3861 | 1.7326 | 0.2651 | 0.4996 | 4263.84 | PASS | 18594.8 | 1.2863 | 1.6079 | 0.2642 | 0.4054 | 20216.1 |
| 12 | S4 Cold start, stack hot, rods cold, vented, 1,000 h | contact, seal | 19892.1 | 1.4658 | 1.8322 | 0.2692 | 0.5125 | 3768.82 | PASS | 18959.1 | 1.3655 | 1.7069 | 0.2685 | 0.4154 | 20783.2 |
| 13 | S3 The same, pressures on, 1,000 h | contact, seal | 20173.3 | 1.287 | 1.6087 | 0.2682 | 0.5221 | 3741.33 | PASS | 19312.7 | 1.1935 | 1.4918 | 0.2675 | 0.4252 | 21106.9 |
| 14 | S3 Running in 40 C ambient, 1,000 h | contact, seal | 19588 | 1.2345 | 1.5432 | 0.2678 | 0.5022 | 3732.84 | PASS | 18632.9 | 1.1328 | 1.416 | 0.267 | 0.4064 | 20387.7 |
| 15 | S5 Cold start at -28 C, 1,000 h | contact, seal | 18304.9 | 1.1198 | 1.3998 | 0.267 | 0.4597 | 3711.41 | PASS | 17115.7 | 0.9974 | 1.2467 | 0.266 | 0.3657 | 18796.2 |
| 16 | S1 Back at 20 C, 1,000 h | contact, seal | 18566.9 | 1.3469 | 1.6837 | 0.2685 | 0.4682 | 3750.77 | PASS | 17384.5 | 1.2245 | 1.5306 | 0.2677 | 0.3728 | 19142 |
| 17 | S4 Cold start, stack hot, rods cold, vented, 5,000 h | contact, seal | 19469.5 | 1.4631 | 1.8288 | 0.2707 | 0.4982 | 3375.66 | PASS | 18415.6 | 1.3533 | 1.6916 | 0.2701 | 0.4005 | 20302.7 |
| 18 | S3 The same, pressures on, 5,000 h | contact, seal | 19754.6 | 1.2844 | 1.6055 | 0.2697 | 0.5078 | 3351.29 | PASS | 18778.7 | 1.1818 | 1.4773 | 0.2691 | 0.4104 | 20632.9 |
| 19 | S3 Running in 40 C ambient, 5,000 h | contact, seal | 19163 | 1.2313 | 1.5391 | 0.2694 | 0.4879 | 3343.63 | PASS | 18090.8 | 1.1203 | 1.4004 | 0.2686 | 0.3917 | 19906.1 |
| 20 | S5 Cold start at -28 C, 5,000 h | contact, seal | 17865.9 | 1.1151 | 1.3939 | 0.2686 | 0.4455 | 3324.33 | PASS | 16562.7 | 0.9837 | 1.2296 | 0.2676 | 0.3513 | 18302 |
| 21 | S1 Back at 20 C, 5,000 h | contact, seal | 18128.9 | 1.3427 | 1.6783 | 0.27 | 0.454 | 3359.42 | PASS | 16823.5 | 1.2105 | 1.5131 | 0.2693 | 0.358 | 18645.3 |
| 22 | S4 Cold start, stack hot, rods cold, vented, 15,000 h | contact, seal | 19184.3 | 1.457 | 1.8213 | 0.2718 | 0.4886 | 3156.98 | PASS | 18048.7 | 1.3406 | 1.6757 | 0.2712 | 0.3905 | 19978.2 |
| 23 | S3 The same, pressures on, 15,000 h | contact, seal | 19472.4 | 1.2784 | 1.598 | 0.2707 | 0.4983 | 3134.31 | PASS | 18419.8 | 1.1697 | 1.4622 | 0.2701 | 0.4006 | 20313.9 |
| 24 | S3 Running in 40 C ambient, 15,000 h | contact, seal | 18877 | 1.225 | 1.5312 | 0.2704 | 0.4784 | 3127.07 | PASS | 17726.4 | 1.1076 | 1.3846 | 0.2697 | 0.3819 | 19581.9 |
| 25 | S5 Cold start at -28 C, 15,000 h | contact, seal | 17571.1 | 1.1079 | 1.3849 | 0.2696 | 0.4362 | 3108.9 | PASS | 16193.3 | 0.9705 | 1.2131 | 0.2686 | 0.3418 | 17971 |
| 26 | S1 Back at 20 C, 15,000 h | contact, seal | 17833.6 | 1.3356 | 1.6695 | 0.2711 | 0.4445 | 3141.72 | PASS | 16446.1 | 1.1968 | 1.4959 | 0.2703 | 0.3483 | 18311.4 |
|   | Lowest, contact states |   | 17571.1 | 1.1079 | 1.3849 | 0.2569 | 0.4362 |   |   | 16193.3 | 0.9705 | 1.2131 | 0.2554 | 0.3418 | 17971 |
|   | Highest, contact states |   | 21076.6 | 1.507 | 1.8837 | 0.2718 | 0.5537 |   |   | 20463 | 1.4317 | 1.7896 | 0.2712 | 0.4579 | 22132.9 |
|   | Largest residual of the solution, N |   | 0.0995 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Monte Carlo, run outside this workbook with the same model (2,000 stacks, tolerances spread evenly): |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Anode, 1 % of stacks below, MPa |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Cathode, 1 % of stacks above, MPa |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Share of stacks outside 1.0 to 2.0 MPa |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Length**

| Length budget |   |   |   |   |
|---|---|---|---|---|
| At 20 C, load set at build. "Top rods" is y = +124, where the plate taper makes the stack longest. |   |   |   |   |
| Item | Bottom rods | Centre | Top rods | Remark |
| Port end plate | 24.5 | 24.5 | 24.5 | Outer face is the port end datum. Nuts and rod ends are below it |
| Port nuts, washers, rod ends | 0 | 0 | 0 | Inside the 13 mm counterbores: they add nothing |
| Plates | 350.658 | 351.108 | 351.558 | QP-07 thickness, not the 3.60 nominal |
| Gaps: 2 GDL + membrane, under load | 38.6253 | 38.6253 | 38.6253 | From the solution, state 1 |
| Collectors | 4 | 4 | 4 |   |
| Insulators | 20 | 20 | 20 |   |
| Free end plate, floor under the recess | 6.5 | 6.5 | 6.5 | The springs stand on the recess floor, so only the floor adds length |
| Spring column, loaded | 24.7707 | 24.7707 | 24.7707 | Equal at all ten rods: equal load |
| Thrust washer | 5 | 5 | 5 |   |
| Nut | 8.4 | 8.4 | 8.4 |   |
| Top of nut above the port face | 482.454 | 482.904 | 483.354 |   |
| Outermost point: rod end above the port face | 485.5 | 485.5 | 485.5 | The rods are all equal and square to the port end plate, so this is the same at every rod and does not change at the second setting |
| Thread past the nut | 3.0464 | 2.5962 | 2.1461 |   |
| Overall length |   |   | 485.5 |   |
| Longest, rod length +0.3 and rod end set +0.3 |   |   | 486.1 | PASS, 0.9 mm left |
| Column length available for springs |   |   | 25.4169 | Keeps one thread (1.5 mm) past the nut at the top rods |
| Rod in tension between washer faces |   |   |   |   |
| Port washer, plate under counterbore, stack, floor, springs, thrust washer |   |   |   |   |
| Length |   |   | 463.504 |   |
| What can move the nut up (thread past the nut gets shorter) |   |   |   |   |
| Cause |   |   | mm | Remark |
| Plate lot mean at the drawing limit, 3.63 |   |   | 1.0023 | Next lots |
| Discs 15 % stiff: they compress less |   |   | 0.9755 | Fox River load tolerance (High case at set) |
| Disc free height, +0.10 each, root sum square |   |   | 0.3464 | Worst sum would be N x 0.10 |
| End plate +0, recess depth -0.1, rod length -0.3, rod set -0.3 |   |   | 0.7 |   |
| Root sum square |   |   | 1.602 |   |
| Thread past the nut then |   |   | 0.5442 | PASS, nut fully on the thread |
| Guide tube: gap to the thrust washer at the smallest column height |   |   | 2.1587 | PASS: the tube must never carry load |
| End plate corners: expected length difference, top minus bottom, 310 mm |   |   | 1.1253 | This is right for this stack. The nuts must not be used to take it out |

**Sheet: End plates**

| End plate bow |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plate as a beam 310 wide on the rod lines, 190 apart, load spread over the 110 mm active width; then a factor from a 3-D finite element model of each plate. |   |   |   |   |   |   |   |   |   |   |   |
| Highest clamp load, High case, N |   |   |   | 22132.9 |   |   |   |   |   |   |   |
| Beam width / span / load width, mm |   |   |   | 310 | 190 | 110 |   |   |   |   |   |
| Finite element factor, free end plate |   |   |   | 1.08 |   |   |   |   |   |   |   |
| Finite element factor, port end plate |   |   |   | 1.1452 |   |   |   |   |   |   |   |
| Bow = factor x F (8L^3 - 4Lc^2 + c^3) / (384 E I),  I = b T^3 / 12 |   |   |   |   |   |   |   |   |   |   |   |
| Chosen plates | E GPa | T min mm | Bow mm | Limit mm | Margin | Bending MPa | Yield MPa |   |   | Verdict |   |
| Free end plate | 200 | 24.3 | 0.0395 | 0.06 | 0.3422 | 24.4843 | 250 |   |   | PASS |   |
| Port end plate | 200 | 24.3 | 0.0419 | 0.06 | 0.3025 | 24.4843 | 250 |   |   | PASS |   |
| Other stock, at the same load. "Length" is the change in overall length if used for the port end plate (the free end plate adds only its recess floor) |   |   |   |   |   |   |   |   |   |   |   |
| Stock | Nominal | Supplied mm | Clean-up mm | Finished mm | E GPa | Bow free mm | Bow port mm | Length mm | USD blank | Bow verdict | Remark |
| A36 hot rolled plate | 3/4 in | 19.05 | 0.8 | 18.25 | 200 | 0.0932 | 0.0988 | -6.25 | 41 | FAIL both |   |
| A36 hot rolled plate | 7/8 in | 22.23 | 0.8 | 21.43 | 200 | 0.0575 | 0.061 | -3.07 | 48 | FAIL port | Port end plate over the limit, free end plate with little left |
| A36 hot rolled plate | 1 in | 25.4 | 0.8 | 24.6 | 200 | 0.038 | 0.0403 | 0.1 | 55 | PASS both | Chosen. Cheapest that passes for both plates |
| A36 hot rolled plate | 1-1/4 in | 31.75 | 1 | 30.75 | 200 | 0.0195 | 0.0207 | 6.25 | 69 | PASS both | Longer, no need |
| 1018 cold finished flat | 3/4 in | 19.05 | 0.15 | 18.9 | 205 | 0.0818 | 0.0868 | -5.6 | 66 | FAIL both |   |
| 1018 cold finished flat | 1 in | 25.4 | 0.15 | 25.25 | 205 | 0.0343 | 0.0364 | 0.75 | 88 | PASS both | Passes. \$33 more per blank |
| 304 stainless plate | 3/4 in | 19.05 | 0.8 | 18.25 | 193 | 0.0966 | 0.1024 | -6.25 | 167 | FAIL both |   |
| 304 stainless plate | 1 in | 25.4 | 0.8 | 24.6 | 193 | 0.0394 | 0.0418 | 0.1 | 221 | PASS both | Passes. Four times the price, no benefit |
| 6061-T651 plate | 1 in | 25.4 | 0.4 | 25 | 68.9 | 0.1052 | 0.1116 | 0.5 | 61 | FAIL both | This is the 84-cell plate size |
| 6061-T651 plate | 1-1/4 in | 31.75 | 0.4 | 31.35 | 68.9 | 0.0534 | 0.0566 | 6.85 | 77 | PASS both | Passes by 4 to 10 %, but about 7 mm longer: costs three or four discs per rod |
| 6061-T651 plate | 1-1/2 in | 38.1 | 0.4 | 37.7 | 68.9 | 0.0307 | 0.0325 | 13.2 | 92 | PASS both | Longer still |
| 7075-T651 plate | 1-1/4 in | 31.75 | 0.4 | 31.35 | 71.7 | 0.0513 | 0.0544 | 6.85 | 158 | PASS both | As 6061 1-1/4, twice the price |
| EP-084-03 on hand, 6061-T6 | 25.4 | 25.4 | 0 | 25.4 | 68.9 | 0.1003 | 0.1064 |   | 0 | FAIL both | Ms. Peterson, point 1 |
| Finite element check (run outside this workbook; results entered as numbers) |   |   |   |   |   |   |   |   |   |   |   |
| Plate | T mm | E GPa | Mesh mm | Load N | Bow, FE mm | Bow, beam mm | Factor |   |   |   |   |
| Free end plate, chosen | 24.5 | 200 | 5 | 22000 | 0.0382 | 0.0354 | 1.0775 |   |   |   |   |
| Port end plate, chosen | 24.5 | 200 | 5 | 22000 | 0.0405 | 0.0354 | 1.1418 |   |   |   |   |
| Free, 7/8 in stock | 21.4 | 200 | 5 | 22000 | 0.0565 | 0.0532 | 1.0627 |   |   |   |   |
| Port, 7/8 in stock | 21.4 | 200 | 5 | 22000 | 0.0603 | 0.0532 | 1.1334 |   |   |   |   |
| EP-084-03, recess recut 18.9 deep | 25.4 | 68.9 | 5 | 22000 | 0.1 | 0.0923 | 1.0832 |   |   |   |   |
| EP-084-03 as it is | 25.4 | 68.9 | 5 | 22000 | 0.0967 | 0.0923 | 1.0469 |   |   |   |   |
| Port in 6061, 25.4 | 25.4 | 68.9 | 5 | 22000 | 0.1057 | 0.0923 | 1.1447 |   |   |   |   |
| Plain plate, rod holes only | 24.5 | 200 | 5 | 22000 | 0.0366 | 0.0354 | 1.032 |   |   |   |   |
| Free end plate, finer mesh | 24.5 | 200 | 3.12 | 22000 | 0.0383 | 0.0354 | 1.08 |   |   |   |   |
| Port end plate, finer mesh | 24.5 | 200 | 3.12 | 22000 | 0.0406 | 0.0354 | 1.1452 |   |   |   |   |
| 3-D bricks with incompatible modes; holes, recesses, counterbores and port bores included. Load 18 kN on the active field and 4 kN on the seal lines. Ten equal rod forces. |   |   |   |   |   |   |   |   |   |   |   |
| Bow = centre, less the mean along the two rod lines between y = -124 and +124. Insulator and collector stiffness left out. Tapped M8 holes left out. |   |   |   |   |   |   |   |   |   |   |   |
| The factor holds for plates of this outline from about 20 to 32 mm thick. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Springs**

| Disc springs: Fox River FR-25 list and selection |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each size is judged at the rod load from "Inputs", in the column length that the 487 mm envelope leaves. Rate and deflection come from the list points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load per rod, set N |   |   | 1980 |   | Column length available mm |   |   |   |   | 25.4169 |   | Lowest F per rod N |   |   | 1757.11 |
| Part | Series | De | Di | t | l0 | h0 | F 0.25h0 N | F 0.5h0 N | F 0.75h0 N | F 1.0h0 N | g each | USD | Deflection at set mm | s/h0 at set | Height loaded mm |
| FR-12.5x6.2x0.7 | A | 12.5 | 6.2 | 0.7 | 1 | 0.3 | 239 | 455 | 660 | 855 | 0.5 | 0.2 | - | 9.99 | - |
| FR-12.5x6.2x0.5 | B | 12.5 | 6.2 | 0.5 | 0.85 | 0.35 | 120 | 215 | 293 | 365 | 0.4 | 0.19 | - | 9.99 | - |
| FR-16x8.2x0.9 | A | 16 | 8.2 | 0.9 | 1.25 | 0.35 | 365 | 695 | 1015 | 1320 | 1 | 0.24 | - | 9.99 | - |
| FR-16x8.2x0.6 | B | 16 | 8.2 | 0.6 | 1.05 | 0.45 | 172 | 305 | 410 | 505 | 0.7 | 0.22 | - | 9.99 | - |
| FR-18x9.2x1 | A | 18 | 9.2 | 1 | 1.4 | 0.4 | 450 | 865 | 1255 | 1630 | 1.5 | 0.26 | - | 9.99 | - |
| FR-18x9.2x0.7 | B | 18 | 9.2 | 0.7 | 1.2 | 0.5 | 233 | 415 | 565 | 700 | 1 | 0.25 | - | 9.99 | - |
| FR-20x10.2x1.1 | A | 20 | 10.2 | 1.1 | 1.55 | 0.45 | 550 | 1050 | 1520 | 1975 | 2 | 0.29 | - | 9.99 | - |
| FR-20x10.2x0.8 | B | 20 | 10.2 | 0.8 | 1.35 | 0.55 | 305 | 545 | 750 | 930 | 1.5 | 0.27 | - | 9.99 | - |
| FR-22.5x11.2x1.25 | A | 22.5 | 11.2 | 1.25 | 1.75 | 0.5 | 695 | 1330 | 1930 | 2510 | 2.9 | 0.34 | 0.3858 | 0.7716 | 1.3642 |
| FR-22.5x11.2x0.8 | B | 22.5 | 11.2 | 0.8 | 1.45 | 0.65 | 305 | 535 | 705 | 855 | 1.9 | 0.3 | - | 9.99 | - |
| FR-25x12.2x1.5 | A | 25 | 12.2 | 1.5 | 2.05 | 0.55 | 1040 | 2005 | 2925 | 3820 | 4.4 | 0.4 | 0.2714 | 0.4935 | 1.7786 |
| FR-25x12.2x0.9 | B | 25 | 12.2 | 0.9 | 1.6 | 0.7 | 365 | 645 | 860 | 1050 | 2.6 | 0.35 | - | 9.99 | - |
| FR-28x14.2x1.5 | A | 28 | 14.2 | 1.5 | 2.15 | 0.65 | 1035 | 1970 | 2840 | 3680 | 5.4 | 0.46 | 0.3269 | 0.5029 | 1.8231 |
| FR-28x14.2x1 | B | 28 | 14.2 | 1 | 1.8 | 0.8 | 475 | 830 | 1105 | 1340 | 3.6 | 0.41 | - | 9.99 | - |
| FR-31.5x16.3x1.75 | A | 31.5 | 16.3 | 1.75 | 2.45 | 0.7 | 1390 | 2670 | 3870 | 5035 | 7.8 | 0.57 | 0.2557 | 0.3652 | 2.1943 |
| FR-31.5x16.3x1.25 | B | 31.5 | 16.3 | 1.25 | 2.15 | 0.9 | 790 | 1410 | 1915 | 2360 | 5.6 | 0.51 | 0.7079 | 0.7865 | 1.4421 |
| FR-35.5x18.3x2 | A | 35.5 | 18.3 | 2 | 2.8 | 0.8 | 1865 | 3575 | 5185 | 6745 | 11.4 | 0.72 | 0.2135 | 0.2668 | 2.5865 |
| FR-35.5x18.3x1.25 | B | 35.5 | 18.3 | 1.25 | 2.25 | 1 | 730 | 1275 | 1700 | 2060 | 7.1 | 0.6 | 0.9444 | 0.9444 | 1.3056 |
| FR-40x20.4x2.25 | A | 40 | 20.4 | 2.25 | 3.15 | 0.9 | 2335 | 4480 | 6500 | 8455 | 16.4 | 0.92 | 0.1908 | 0.212 | 2.9592 |
| FR-40x20.4x1.5 | B | 40 | 20.4 | 1.5 | 2.65 | 1.15 | 1110 | 1955 | 2620 | 3200 | 10.9 | 0.78 | 0.5858 | 0.5094 | 2.0642 |
| FR-45x22.4x2.5 | A | 45 | 22.4 | 2.5 | 3.5 | 1 | 2775 | 5320 | 7715 | 10035 | 23.5 | 1.17 | 0.1784 | 0.1784 | 3.3216 |
| FR-45x22.4x1.75 | B | 45 | 22.4 | 1.75 | 3.05 | 1.3 | 1525 | 2700 | 3645 | 4475 | 16.4 | 1 | 0.4509 | 0.3468 | 2.5991 |
| FR-50x25.4x3 | A | 50 | 25.4 | 3 | 4.1 | 1.1 | 4255 | 8215 | 11975 | 15640 | 34.3 | 1.52 | 0.128 | 0.1163 | 3.972 |
| FR-50x25.4x2 | B | 50 | 25.4 | 2 | 3.4 | 1.4 | 1950 | 3490 | 4760 | 5900 | 22.9 | 1.27 | 0.3568 | 0.2549 | 3.0432 |
| FR-56x28.5x3 | A | 56 | 28.5 | 3 | 4.3 | 1.3 | 4140 | 7895 | 11390 | 14750 | 43 | 1.87 | 0.1554 | 0.1196 | 4.1446 |
| FR-56x28.5x2 | B | 56 | 28.5 | 2 | 3.6 | 1.6 | 1910 | 3335 | 4440 | 5380 | 28.7 | 1.56 | 0.4196 | 0.2623 | 3.1804 |
| Nested (parallel) discs: load adds but height adds too, so for the same length the rate is higher. They were not pursued. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finish: -P (zinc phosphate and oil, stock). The -Z discs are zinc electroplated at 42 to 52 HRC. That is the usual cause of delayed hydrogen cracking: radial cracks from the bore within days, no wear. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Returns" shows this pattern on 5 of 14 stacks, and on two new stacks within a week of build. -M (mechanical zinc, no hydrogen from plating) is an accepted alternative at 3 weeks lead time. 412 FR-40x20.4x2.25-Z on hand must not be used here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chosen disc |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| t mm |   |   | 1.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| l0 mm |   |   | 2.65 |   |   |   |   |   |   |   |   |   |   |   |   |
| h0 mm |   |   | 1.15 |   |   |   |   |   |   |   |   |   |   |   |   |
| F at 0.75 h0, N |   |   | 2620 |   |   |   |   |   |   |   |   |   |   |   |   |
| K of disc, N/mm |   |   | 2782.17 |   | Disc curve (Almen-Laszlo form): F = K s \[ (h0-s)(h0-s/2)/t^2 + 1 \]. K is set at 0.75 h0. The check at the other list points: |   |   |   |   |   |   |   |   |   |   |
| Formula at 0.25 h0, N |   |   | 1108.41 | list | 1110 | -0.0014 |   |   |   |   |   |   |   |   |   |
| Formula at 0.5 h0, N |   |   | 1952.36 | list | 1955 | -0.0014 |   |   |   |   |   |   |   |   |   |
| Formula at 0.75 h0, N |   |   | 2620 | list | 2620 | 0 |   |   |   |   |   |   |   |   |   |
| Formula at 1 h0, N |   |   | 3199.49 | list | 3200 | -0.0002 |   |   |   |   |   |   |   |   |   |
| Why twelve discs and two settings. Same model, run outside this workbook; repeat any line by changing N\_disc and F\_set on "Inputs" |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discs per rod |   | Set again after run? |   |   |   |   | Best load N | Anode lowest | Cathode highest | Result |   |   |   |   |   |
| 4 |   | yes |   |   |   |   | 20900 | 0.905 | 2.115 | fails |   |   |   |   |   |
| 6 |   | yes |   |   |   |   | 20400 | 0.989 | 2.014 | fails |   |   |   |   |   |
| 8 |   | yes |   |   |   |   | 20100 | 1.044 | 1.953 | 0.4 kN spare |   |   |   |   |   |
| 10 |   | yes |   |   |   |   | 19900 | 1.079 | 1.91 | 0.8 kN spare |   |   |   |   |   |
| 12 |   | yes |   |   |   |   | 19700 | 1.099 | 1.873 | 1.1 kN spare |   |   |   |   |   |
| 12 |   | no |   |   |   |   | 20400 | 1.049 | 1.948 | 0.5 kN spare |   |   |   |   |   |
| "Best load" is the set load with equal room to both limits. 12 discs is the most the 487 mm envelope takes. 4 discs is the 84-cell arrangement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Seal**

| Choice of seal bead |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Squeeze at the largest and the smallest cell gap of the nominal states of the chosen design. Supplier range 20 to 30 %, at nominal dimensions, at all times in service. |   |   |   |   |   |   |   |   |   |
| Largest gap mm |   | 0.4032 |   |   |   |   |   |   |   |
| Smallest gap mm |   | 0.3831 |   |   |   |   |   |   |   |
| Part | Bead mm | Height at largest gap | Squeeze, lowest | Height at smallest gap | Squeeze, highest | Seal load, new, N | Verdict | On hand / price USD | Remark |
| S14-115 | 1.15 | 1.0032 | 0.1277 | 0.9831 | 0.1451 | 1381.8 | FAIL | 0 / 1.18 | Too loose: hydrogen leakage not assured |
| S14-125 | 1.25 | 1.0032 | 0.1975 | 0.9831 | 0.2135 | 2772.23 | FAIL | 40 / 1.18 | Below 20 % at first build |
| S14-135 | 1.35 | 1.0032 | 0.2569 | 0.9831 | 0.2718 | 4357.44 | PASS | 0 / 1.18 | Chosen. Min 1,000, 10 working days |
| S14-145 | 1.45 | 1.0032 | 0.3082 | 0.9831 | 0.322 | 6204.66 | FAIL | 2,610 / paid | Above 30 % from the first day. Bead splits at the parting line |
| Why the 84-cell bead does not carry over: NC-235 is a thinner grade than NC-280 (0.235 against 0.280 by the grade numbers), so the groove-to-groove space is smaller. |   |   |   |   |   |   |   |   |   |
| Line load at end of life, N/mm |   |   | 2.0347 | least for H2 to 0.15 MPa: 0.8 |   |   |   |   |   |
| For information, squeeze with bead +/-0.02 and both groove depths +/-0.02 at worst together |   |   |   |   | 0.2157 | 0.3116 | The supplier range is stated for nominal dimensions. |   |   |

**Sheet: Requests**

| Figures behind the answers to the requests |   |   |   |   |
|---|---|---|---|---|
| Item | Value | Unit | Verdict | Reading |
| Mr. Hawkins: 24 kN at the bench |   |   |   |   |
| Cathode land pressure at the bench at 24 kN | 2.2298 | MPa | FAIL | Over 2.0 MPa before the stack ever runs. Put 24000 in F\_set to see every state |
| Largest bench load that stays inside 2.0 MPa at the first cold start | 20823.3 | N |   | Approximate; nominal, no tolerance |
| Crushed or pierced GDL, lowest build load in returns | 23.6 | kN |   | 5 of 5 stacks at or above this load |
| Load kept at -28 C after 15,000 h, new design | 17.5711 | kN |   |   |
| Mean load found on the returned freezer stacks | 9.2778 | kN |   |   |
| Ms. Peterson 1: EP-084-03 end plates |   |   |   |   |
| Bow at the highest clamp load | 0.1003 | mm | FAIL | Limit 0.060 |
| Value on the books | 2596 | USD |   | Already spent. Two steel blanks cost \$110 per stack |
| Ms. Peterson 2: S14-145 seals |   |   |   |   |
| Squeeze, lowest to highest | 30.8% to 32.2% |   | FAIL | Limit 30 % |
| Value on the books | 2923.2 | USD |   |   |
| S14-135 for the first 41 stacks | 4644.48 | USD |   |   |
| Ms. Peterson 3: torque wrench |   |   |   |   |
| Scatter of load at 4.2 N·m, standard deviation | 0.1982 |   |   | Lowest to highest: 14.9 to 27.1 kN |
| Width of the window: lowest to highest allowed set load | 0.1116 |   |   | Total, nominal. A torque wrench cannot hold it; the press can, at 1 % of reading |

**Sheet: MIS check**

| MIS-2216 rev C, line by line |   |   |   |
|---|---|---|---|
| Ref | Requirement | This design | Result |
| 2.1 | Overall length 487.0 max at 20 C | 485.5 nominal, 486.1 longest. Port fittings not counted | PASS |
| 2.2 | End plates within 240 x 312 | 240 x 310 | PASS |
| 2.3 | Ten M10 at x +/-95, y 0, +/-62, +/-124 | As stated, both plates | PASS |
| 2.4 | M8 x 1.25, 16 deep, two top, two bottom, x +/-70, mid-thickness | On port end plate drawing EP-096-04 | PASS |
| 2.5 | Unit 1,180 lb minimum | End plates add 15.7 kg. Keep all ballast until the unit is weighed | Weigh |
| 4.1 | GDL 1.0 to 2.0 MPa, both sides, contact states, to 15,000 h | Anode lowest 1.11, cathode highest 1.88 MPa, nominal | PASS |
| 4.2 | Seal squeeze 20 to 30 % | 25.7% to 27.2% | PASS |
| 4.3 | Sprung rods, Fox River stock discs | 12 x FR-40x20.4x1.5-P per rod | PASS |
| 4.4 | Bow 0.060 max, both plates, highest load | Free 0.039, port 0.042 mm | PASS |
| 4.5 | No adjustment in the field | Load set twice in the shop: at build, and after the acceptance run. Never again | PASS |
| 4.6 | 8 mm clear air from live parts, or insulation | 15 mm from rod to cell plate; 10 mm G-10 insulator to each end plate | PASS |
| 4.7 | Stocked parts and materials should be used | Stocked: A36, B7 rod, nuts, TW-40, FW-M10, tube, -P discs, inserts, collectors, insulators. Not used: EP-084-03, S14-145, -Z discs (they fail the document or crack) | PASS |
| 4.8 | End plates not wetted | PPS inserts in all six ports | PASS |
| 6 | Port bores 32, 28, 20 H8 with flat seats 44, 36, 28 dia | On EP-096-04. View from outside is mirror image of BP-220-14 | PASS |

**Sheet: Parts and buy**

| Parts for one stack and for the first 41 stacks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| On-hand figures: stock list of 4 March 2026. Prices as listed; end plate price is the blank only (machining and plating to be quoted). |   |   |   |   |   |   |   |   |
| Part | Description | Per stack | 41 stacks | On hand | To buy | USD each | USD to buy | Remark |
| EP-096-04 port end plate | A36, 1 in stock, 24.5 finished | 1 | 41 | 0 | 41 | 55 | 2255 | Lincoln Park Precision |
| EP-096-03 free end plate | A36, 1 in stock, 24.5 finished | 1 | 41 | 0 | 41 | 55 | 2255 | Lincoln Park Precision |
| TR-M10-B7-3M threaded rod | Cut to 484.5. Six rods per 3 m length | 1.6667 | 69 | 14 | 55 | 31.4 | 1727 | Lengths. 14 on hand make 8 stacks |
| FR-40x20.4x1.5-P disc | Zinc phosphate and oil | 120 | 4920 | 0 | 4920 | 0.78 | 3837.6 | Fox River stock. -P only |
| TW-40 thrust washer | 40 x 10.5 x 5.0 | 10 | 410 | 230 | 180 | 2.65 | 477 | Enough for 23 stacks |
| HN-M10-8 nut | ISO 4032 class 8 | 20 | 820 | 650 | 170 | 0.14 | 23.8 |   |
| FW-M10 washer | ISO 7089 | 10 | 410 | 900 | 0 | 0.05 | 0 | Port end |
| TU-20x10.2 tube | Guide tube GT-096-01, 22.0 long, 40 per 1 m length | 0.25 | 11 | 5 | 6 | 44 | 264 | Lengths |
| S14-135 cell seal | Bead 1.35 | 96 | 3936 | 0 | 3936 | 1.18 | 4644.48 | 10 working days. One order of 3,936 is over the 1,000 minimum |
| CC-220-02 collector | Carries over | 2 | 82 | 31 | 51 | 46 | 2346 | Needed whatever the clamp |
| IP-220-02 insulator | Carries over | 2 | 82 | 27 | 55 | 38.5 | 2117.5 | Needed whatever the clamp |
| PI-AIR insert | Carries over | 2 | 82 | 44 | 38 | 9.8 | 372.4 |   |
| PI-COOL insert | Carries over | 2 | 82 | 44 | 38 | 8.9 | 338.2 |   |
| PI-H2 insert | Carries over | 2 | 82 | 41 | 41 | 8.4 | 344.4 |   |
| Total |   |   |   |   |   |   | 21002.4 |   |
| Cell plates, GDL and membranes are not part of this list. Lot B2602 has 99 accepted plates: one stack and two spares. |   |   |   |   |   |   |   |   |

**Sheet: Hand check**

| Hand check of the solution |   |   |   |
|---|---|---|---|
| A straight-line estimate that does not use "Solver". The two should agree within a few percent. |   |   |   |
| Step | Value | Unit | How |
| Disc rate at the set load | 25.5499 | kN/mm | Ten rods, one disc each: slope of the disc curve |
| Disc deflection at the set load | 0.5858 | mm | From the disc curve |
| Spring column rate | 2.1292 | kN/mm | Twelve discs in series |
| GDL slope on unloading, 1.0 to 2.0 MPa | 0.0037 | mm/MPa | Norwood table |
| GDL rate, 192 layers | 13.7638 | kN/mm | Half the layers on anode lands, half on cathode lands |
| Rod rate | 256.524 | kN/mm |   |
| Load change per mm of lost stack height | 1.8308 | kN/mm | Springs, GDL and rods in series. The 84-cell stacks lost 9.5 kN per mm ("Returns") |
| GDL loss from second setting to 15,000 h, 192 layers | -0.8053 | mm |   |
| Shrinkage, 20 C to -28 C | -0.3109 | mm |   |
| Separating force: elastic return of the GDL against the springs | 0.1653 | mm | Small, and it adds to the clamp load |
| Clamp load at -28 C after 15,000 h | 18.0592 | kN |   |
| the same from "Solver" | 17.5711 | kN | Solver also includes the extra GDL set after the first hot run |
| difference | 0.0278 |   |   |
| Growth in a cold start | 0.7044 | mm |   |
| Highest clamp load, first cold start | 21.0897 | kN |   |
| the same from "Solver" | 20.8063 | kN |   |
| difference | 0.0136 |   |   |
| Rod and small parts |   |   |   |
| Rod stress at the highest load | 43.8841 | MPa | 15 % added for discs that differ between rods. Yield 720 MPa |
| Load lost when the press lets go (rods take up their stretch) | 0.1423 | kN | Press to 20.0 kN to leave 19.8 kN |
| Air gap, rod to cell plate | 15 | mm | MIS-2216 4.6 asks for 8 mm. Even with the rod to one side of the 11 mm hole: 14.5 |
| Bending of rod from the wedge, worst rod | 27.6138 | MPa | End plates out of parallel by the plate wedge, rod ends taken as held. No spherical washers needed |
| Floor under the springs: ring shear | 3.1161 | MPa | Recess floor, free end plate |
| Free nut advance at the second setting | 0.8526 | mm | Expected: about half a turn (1.5 mm per turn) |
| Weight |   |   |   |
| Port end plate, steel | 13.0143 | kg |   |
| Free end plate, steel | 12.3029 | kg |   |
| Two 84-cell end plates, 6061 | 9.6275 | kg |   |
| Gain from the end plates | 15.6897 | kg | Takes the place of steel ballast (71 kg carried now). Weigh the unit before any ballast comes out: 1,180 lb minimum. The 12 extra cells add a little more |

**Sheet: Geometry**

| Seal, contact and pressure areas |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Seal centrelines from BP-220-14 rev B DXF, layer SEAL-CL. Each loop is a rectangle with 5 mm corner radii. |   |   |   |   |   |   |   |
| Loop | Width mm | Height mm | Corner R mm | Number | Length, all mm | Area, all mm2 | Pressure inside |
| Active field | 118 | 208 | 5 | 1 | 643.416 | 24522.5 | H2 (highest of the two faces) |
| Air manifold | 60 | 34 | 5 | 2 | 358.832 | 4037.08 | Air |
| Coolant manifold | 40 | 34 | 5 | 2 | 278.832 | 2677.08 | Coolant |
| H2 manifold | 32 | 34 | 5 | 2 | 246.832 | 2133.08 | H2 |
| Total |   |   |   |   | 1527.91 | 33369.8 |   |
| Seal centreline length | 1527.91 | mm |   |   |   |   |   |
| Active area | 22000 | mm2 |   |   |   |   |   |
| Contact area, anode lands | 11000 | mm2 | 50 % of the active area. The supplier pressures are for full-face contact, so the load must be divided by the land area |   |   |   |   |
| Contact area, cathode lands | 8800 | mm2 | 40 % of the active area |   |   |   |   |
| Separating force, running | 2275.33 | N | H2 over the whole active field: worst for the anode side |   |   |   |   |
| Separating force, leak test | 3336.98 | N |   |   |   |   |   |
| GDL force for 1.0 MPa on the anode lands | 11000 | N | Least GDL force |   |   |   |   |
| GDL force for 2.0 MPa on the cathode lands | 17600 | N | Greatest GDL force. The two together leave a window of 1.60 : 1 |   |   |   |   |
| Rod length under tension | 463.504 | mm | Between nut faces |   |   |   |   |
| Rod stiffness, ten rods | 256524 | N/mm |   |   |   |   |   |
| Length of stack, collectors, insulators | 414.183 | mm |   |   |   |   |   |
| Stack growth per K, plates, insulators, collectors | 0.0116 | mm/K | GDL and membrane expansion neglected. Insulators taken at stack temperature |   |   |   |   |
| Rod growth per K, less the steel parts it passes through | 0.0051 | mm/K | End plates, springs and washers taken at rod temperature |   |   |   |   |
| Solver step factor | 0.7311 |   | Only speeds up the solution in "Solver"; it does not change the answer |   |   |   |   |

… (6 more sheets in the original file: Curves, Materials, Returns, QP-07, FT-26-01, Solver)

## KR-9\_96-cell\_clamping\_cover\_note.docx

[Open the file](output/KR-9_96-cell_clamping_cover_note.docx) · Word document, 38 KB

#### KR-9 96-cell stack: clamping system

**To:** Tyrone Gonzalez **From:** Amy Green **Date:** March 11, 2026 **Copy:** Ronald Stephens

At nominal dimensions the design meets every binding requirement of MIS-2216 rev C. It is ready for your review. Clamp at **19.8 kN**, set on the press at build and **again after the 24 h acceptance run**. None of the four requests can be accepted as asked; the reasons are below.

##### What I chose

| **Part**       | **Choice**                                                                                                                                              |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| **End plates** | A36 steel, 1 in stock, finished 24.5 mm, zinc plated, both ends. Port nuts sit in counterbores and springs in 18 mm recesses, to save length.           |
| **Springs**    | Twelve Fox River FR-40x20.4x1.5-P per rod. This is the softest column that fits. It loses about 1.8 kN per mm of settling; the 84-cell stacks lost 9.5. |
| **Tie rods**   | Ten M10 B7 threaded rods, 484.5 mm, from stock                                                                                                          |
| **Cell seal**  | Addison S14-135                                                                                                                                         |

##### Margin

| **Check**                                         | **Result**       | **Limit**  | **Margin**   |
|---------------------------------------------------|------------------|------------|--------------|
| GDL pressure, lowest (anode, −28 °C, 15,000 h)    | 1.11 MPa         | 1.0 min    | 11 %         |
| GDL pressure, highest (cathode, first cold start) | 1.88 MPa         | 2.0 max    | 6 %          |
| Seal squeeze over life                            | 25.7 to 27.2 %   | 20 to 30 % | 2.8 points   |
| End plate bow, free / port                        | 0.039 / 0.042 mm | 0.060 max  | 30 % or more |
| Overall length, longest                           | 486.1 mm         | 487.0 max  | 0.9 mm       |

The GDL window is narrow because rev B of the cell plate cut the cathode land to 0.80 mm: the cathode side sees 25 % more pressure than the anode side. If every tolerance falls on its worst side at once, the pressures reach 0.97 and 2.02 MPa, just outside. In 2,000 random cases, one did. With a single setting at build, the anode side falls below 1.0 MPa before 15,000 h.

##### The requests

- **Mr. Hawkins, 24 kN at the bench: no.** It puts 2.23 MPa on the cathode lands before the stack has run. All five returned stacks built at 23.6 kN or more had crushed or pierced GDL. He is right that the stacks end up loose, but the cause is stiff springs, not a low start. The new stack still holds 17.6 kN at −28 °C after 15,000 h; his freezer returns averaged 9.3. I used his freezer trial. The highest load comes 30 minutes after start, when the stack is hot and the rods are still at −16 °C.

- **Ms. Peterson, 22 EP-084-03 end plates: no.** In 25.4 mm aluminum they bow 0.100 mm against 0.060. The \$2,600 is already spent; two steel blanks cost \$110 per stack.

- **Ms. Peterson, 2,610 S14-145 seals: no.** Squeeze is 31 % at build and 32 % later. Above 30 % the bead splits. S14-135 for 41 stacks costs \$4,640.

- **Ms. Peterson, torque wrench: no.** At 4.2 N·m the returned stacks had been built at anything from 14.9 to 27.1 kN. The press holds the load within 0.3 kN, and QA already uses it for the lift-off check.

##### Before Thursday, and after

- **The drawings need signatures.** The boxes are blank. The numbers EP-096-03 and -04, SA-096-01, TR-096-01 and GT-096-01 are my proposals.

- **Please confirm the port inserts.** The new port end plate is 24.5 mm thick; the old one was 25.4. I have no insert drawing. Someone should measure one of each before the plates are cut.

- **Order on Thursday:** S14-135 seals (10 working days) and -P discs. Plates take 11 working days with plating, so all arrive by March 27, for the first article on April 20.

- **Stop using the zinc-plated -Z discs,** on 84-cell stacks too. Five of the 14 returns and two new stacks had discs cracked from the bore. This is typical of hydrogen from electroplating.

- **Please ask Ms. Peterson** whether fixture AF-9 lets a 16 mm socket reach the port nuts, which now sit in 26 mm counterbores. I have assumed that it does.

- **Leave the ballast in** until a finished unit is weighed. The end plates add about 16 kg.

- **The end plates will not be parallel.** The plates are thicker at the top, so the stack is 1.1 mm longer there. The crew must leave it; BS-084 step 6 would have them pull it out with the nuts.

## KR-9\_96-cell\_clamping\_drawings.pdf

[Open the file](output/KR-9_96-cell_clamping_drawings.pdf) · PDF, 107 KB

```
--- page 1 of 4 ---
KINZIE STACK SERVICE CO.  -  CHICAGO, IL
CLAMPED STACK ASSEMBLY, KR-9, 96 CELLS
DWG  SA-096-01
REV  A
SHEET 1 OF 4
SCALE  1:2.5
mm.  THIRD ANGLE.  ASME Y14.5-2018
DRAWN
CHECKED
APPROVED / DATE
SIDE VIEW, END PLATES CUT AT THE TIE RODS (x = +95)
PORT END
FREE (SPRING) END
anode faces look this way
485.5 ±0.6 OVERALL AT 20 °C  (487.0 MAX)
413.7 AT STACK CENTRE, LOADED (SEE NOTE 6)
24.5
24.5
1
7
8
10
9
11
3
2
4
6
7
5
VIEW ON FREE END
(looking at the anode side; key notches top left)
R1
R2
R3
R4
R5
R6
R7
R8
R9
R10
190
240
310
62 TYP
ITEM
PART NO.
DESCRIPTION
QTY
1
EP-096-04
Port end plate, A36 steel, zinc plated (sheet 2)
1
2
EP-096-03
Free end plate, A36 steel, zinc plated (sheet 3)
1
3
TR-096-01
Tie rod, M10 x 1.5, B7, 484.5 long (sheet 4)
10
4
FR-40x20.4x1.5-P
Disc spring, Fox River, phosphate and oil. NOT -Z
120
5
GT-096-01
Guide tube 20.0 x 10.2 x 22.0 (sheet 4)
10
6
TW-40
Thrust washer 40 x 10.5 x 5.0, hardened
10
7
HN-M10-8
Hex nut M10, ISO 4032, class 8
20
8
FW-M10
Flat washer M10, ISO 7089
10
9
CC-220-02
Current collector, 2.0
2
10
IP-220-02
Insulator plate, G-10/FR4, 10.0
2
11
-
Cell stack: 97 plates BP-220-14 rev B, 192 NC-235, 96 CCM-15
1
12
S14-135
Cell seal, bead 1.35, Addison
96
13
PI-AIR / PI-COOL / PI-H2
Port insert, PPS GF40 (not shown)
2 each
NOTES
1.  Clamp load: 19.8 kN total, at 20 °C, set on the stack press. Set it at build and again after the 24 h acceptance run.
     Do not set by torque. Follow the clamping sheet for the 96-cell stack.
2.  Twelve discs per rod, single, alternating. Large diameter on the recess floor and on the thrust washer.
3.  Rod ends at the port end: 1.0 ±0.3 below the outer face. This fixes the overall length.
4.  At the free end at least 0.5 of thread must show past every nut.
5.  Port end plate outer face is the mirror image of the cell plate view: see sheet 2 before fitting.
6.  Plates of lot B2602 are thicker at the top. The stack is about 1.1 longer at the top edge of the end plates than at the
     bottom edge. This is correct. Do not bring the end plates parallel with the nuts.
7.  Live parts to clamping hardware: 15 air from cell plate to rod; insulator plate to each end plate (8 required).
8.  Nuts marked with paint after the leak test. No adjustment after that.
9.  Requirements: MIS-2216 rev C. Seal, GDL and membrane handling as BS-084.

--- page 2 of 4 ---
KINZIE STACK SERVICE CO.  -  CHICAGO, IL
PORT END PLATE
DWG  EP-096-04
REV  A
SHEET 2 OF 4
SCALE  1:2, DETAILS 1:1
mm.  THIRD ANGLE.  ASME Y14.5-2018
DRAWN
CHECKED
APPROVED / DATE
VIEW ON OUTER FACE
(stand outside the stack at the port end; TOP is up)
A
A
A
A
A
A
A
A
A
A
AIR IN
C
AIR OUT
C
COOL IN
D
COOL OUT
D
H2 IN
E
H2 OUT
E
TOP
EP-096-04 A
(mark here, note 9)
F
F
F
F
38.0
14.0
52.0
140.0 (4X TAP)
190.0
240.0 ±0.3
310.0 ±0.3
62.0
62.0
62.0
62.0
248.0
123.0
123.0
B
C
S
S
SECTION S-S, 1:2
24.5 +0/-0.2
A
INNER FACE
OUTER FACE
ROD HOLE A, 1:1
⌀11.0 ±0.1
⌀26.0 ±0.2
13.0 ±0.1
10X THRU
hole and counterbore
Floor flat, Ra 3.2.
Corner R0.5 max.
PORT C, D, E, 1:1 (C shown)
⌀ SEAT
⌀ BORE H8
bores
each seat, Ra 1.6
TAP F, 4X, 1:1
12.25
16 MIN
M8 x 1.25 - 6H, 16 min full thread
Drill ⌀6.8 x 20 deep, 21 max
Two in top edge, two in bottom edge
A dimension is from the inner face
TAG
SERVICE
X
Y
SIZE
SEAT
A
Tie rods, 10X
±95.0
0, ±62.0, ±124.0
⌀11.0 thru, c'bore ⌀26.0 x 13.0
-
C
Air in / air out
+38.0
+123.0 / -123.0
⌀32.0 H8 (+0.039 / 0) thru
⌀44
D
Coolant in / out
-14.0
+123.0 / -123.0
⌀28.0 H8 (+0.033 / 0) thru
⌀36
E
H2 in / H2 out
-52.0
+123.0 / -123.0
⌀20.0 H8 (+0.033 / 0) thru
⌀28
F
Frame bolts, 4X
±70.0
top and bottom edge
M8 x 1.25 - 6H, 16 min
-
HOLE TABLE. Origin at plate centre. X + to the right and Y + up IN THIS VIEW.
NOTES
1.  Material: ASTM A36 hot rolled plate, 1 in (25.4). Machine or grind both faces, about equal stock from each. Finished 13.0 kg.
2.  This view is the MIRROR IMAGE of the cell plate drawing (air is on the right). Do not reverse it.
3.  Datum A inner face. B centre plane of the 240 width. C centre plane of the 310 height.
4.  Both faces Ra 1.6. No centre-punch or scribe marks on the inner face or inside the port seats (dashed).
5.  Break edges 0.3 to 0.5 x 45°. Port bores: break 0.2 max, both ends. No burrs.
6.  Zinc electroplate after machining: ASTM B633, Fe/Zn 8, type V. All sizes apply after plating.
7.  M8 threads: plug or chase after plating, gauge 6H.
8.  Untoleranced dimensions ±0.2. Dimensions locating tagged holes are basic.
9.  Mark "TOP" and "EP-096-04 A" on the outer face, 4 high, 0.2 deep max, where shown.
10. Use with DXF file EP-096-04_revA_port_end_plate.dxf (same view, 1:1). The drawing governs.
⏥
0.05
0.05
A
⌀0.3
A
B
C
⌀0.2
A
B
C
⏥
0.03
⌀0.3
A
B
C

--- page 3 of 4 ---
KINZIE STACK SERVICE CO.  -  CHICAGO, IL
FREE END PLATE
DWG  EP-096-03
REV  A
SHEET 3 OF 4
SCALE  1:2, DETAILS 1:1
mm.  THIRD ANGLE.  ASME Y14.5-2018
DRAWN
CHECKED
APPROVED / DATE
VIEW ON OUTER FACE
(stand outside the stack at the free end; plate is the same either way up)
A
A
A
A
A
A
A
A
A
A
EP-096-03 A
(mark here, note 8)
190.0
240.0 ±0.3
310.0 ±0.3
62.0
62.0
62.0
62.0
248.0
B
C
S
S
SECTION S-S, 1:2
24.5 +0/-0.2
A
INNER FACE
OUTER FACE
ROD HOLE A, 1:1
⌀11.0 ±0.1
⌀42.0 +0.2/0
18.0 ±0.1
10X THRU
hole and recess
Floor flat, Ra 3.2.
Corner R0.5 max.
6.5 nominal floor.
4.0 wall to plate edge.
TAG SERVICE
X
Y
SIZE
A
Tie rods, 10X
±95.0
0, ±62.0, ±124.0
⌀11.0 thru, recess ⌀42.0 x 18.0 deep
HOLE TABLE. Origin at plate centre. X + to the right and Y + up IN THIS VIEW.
NOTES
1.  Material: ASTM A36 hot rolled plate, 1 in (25.4). Machine or grind both faces, about equal stock from each. Finished 12.3 kg.
2.  Datum A inner face. B centre plane of the 240 width. C centre plane of the 310 height.
3.  Both faces Ra 1.6. No centre-punch or scribe marks on the inner face. No ports and no tapped holes.
4.  Recess depth is measured from the outer face. Recess walls Ra 3.2.
5.  Break edges 0.3 to 0.5 x 45°. At the ⌀11.0 hole in the recess floor: 0.3 max. No burrs.
6.  Zinc electroplate after machining: ASTM B633, Fe/Zn 8, type V. All sizes apply after plating.
7.  Untoleranced dimensions ±0.2. Dimensions locating tagged holes are basic.
8.  Mark "EP-096-03 A" on the outer face, 4 high, 0.2 deep max, where shown.
9.  Use with DXF file EP-096-03_revA_free_end_plate.dxf (same view, 1:1). The drawing governs.
⏥
0.05
0.05
A
⌀0.3
A
B
C

--- page 4 of 4 ---
KINZIE STACK SERVICE CO.  -  CHICAGO, IL
TIE ROD, GUIDE TUBE AND SPRING COLUMN
DWG  TR-096-01 / GT-096-01
REV  A
SHEET 4 OF 4
SCALE  AS NOTED
mm.  THIRD ANGLE.  ASME Y14.5-2018
DRAWN
CHECKED
APPROVED / DATE
SPRING COLUMN, FREE END, 2:1
shown at 19.8 kN total (1.98 kN per rod)
24.8 (REF)
18.0
6.5
22.0 TUBE
2.1 NOM, 0.5 MIN
Nut HN-M10-8
Thrust washer TW-40
12 discs FR-40x20.4x1.5-P,
single, alternating
Guide tube GT-096-01
Free end plate EP-096-03
First disc: large diameter down on the recess floor.
Last disc: large diameter up against the thrust washer.
The tube must stay clear of the thrust washer.
PORT END, 2:1
1.0 ±0.3 BELOW FACE
13.0
Nut HN-M10-8
Washer FW-M10
INNER FACE
TIE ROD TR-096-01, 1:1 (broken view), 10 per stack
484.5 ±0.3
M10 x 1.5 - 6g, full length
Cut from stock TR-M10-B7-3M: ASTM A193 B7, plain. Six rods per 3 m.
Saw or turn. Ends square, chamfer 1 x 45°, no burrs. Nut HN-M10-8 must
run on by hand from both ends. Bow 0.5 max over the length.
Do not plate. Coat with a thin film of light oil.
GUIDE TUBE GT-096-01, 1:1, 10 per stack
22.0 ±0.1
⌀20.0 (STOCK)
⌀10.2
Cut from TU-20x10.2, 1045 ground.
Ends square 0.05, Ra 3.2.
Break edges 0.3, no burrs.
Harden 50 to 55 HRC after cutting.
Do not electroplate. Oil.
DISC SPRING FR-40x20.4x1.5-P, BUY FROM FOX RIVER STOCK
ITEM
VALUE
Outside / inside diameter
⌀40 / ⌀20.4
Thickness t / free height l0
1.5 / 2.65 (h0 = 1.15)
Per rod / per stack
12 / 120
Load at 0.59 deflection, 0.51 h0
1.98 kN (clamp set, per rod)
Load in service, per rod, nominal
1.76 to 2.11 kN
Largest deflection, do not pass
0.86 (0.75 h0), 2.62 kN
Finish
-P zinc phosphate and oil
NOTES
1.  Do not use -Z (zinc electroplated) discs. They crack from the bore.
     -M (mechanical zinc) may be used in place of -P.
2.  Do not mix with 84-cell discs FR-40x20.4x2.25.
3.  Wipe off loose oil. Keep oil off the cell seals.
4.  Keep the disc edges flush with the thrust washer edge within 0.5.
FOR REFERENCE
Rod in tension, between washer faces: 463.5.
Highest rod stress about 44 MPa (yield 720).
```

## KR-9\_96-cell\_clamping\_sheet.docx

[Open the file](output/KR-9_96-cell_clamping_sheet.docx) · Word document, 92 KB

#### Clamping sheet, KR-9 stack, 96 cells

Use with drawing SA-096-01. For this stack it replaces steps 3 to 7 of section 3 and step D of section 4 in BS-084 rev F. Everything else in BS-084 stays. **The load is set on the press, twice: at build, and again after the 24 h run.**

| **Press load to set** | **Load check (lift-off)** | **Discs per rod**      | **Rod end at port end**    | **Overall length**              |
|-----------------------|---------------------------|------------------------|----------------------------|---------------------------------|
| **20.0 kN**           | **19.5 to 20.1 kN**       | **12**, finish -P only | 1.0 ±0.3 mm below the face | 485.5 ±0.6, never over 487.0 mm |

| **Do not** use the torque wrench. **Do not** use the nuts to make the end plates parallel. **Do not** fit -Z discs or 84-cell discs. Cell seals are **S14-135**, not S14-145. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### A. Fit the clamp

[TABLE]

##### B. First setting, at 20 ±3 °C

**4.** Put the stack in the press, spider on all ten thrust washers, upper platen free to swivel. Go to 5 kN. Disc edges must be flush with the washers within 0.5 mm.

**5.** Go to **20.0 kN**. Hold for 5 minutes and keep it at 20.0. With the load on, run all ten nuts down **by hand** until they touch. Hold the port nuts still. No wrench.

**6.** Let the press off. Then check the load: bring it up slowly until every nut turns freely by hand, and read the press. It must be **19.5 to 20.1 kN**. If not, repeat steps 5 and 6.

**7.** Measure and write down: overall length; at least 0.5 mm of thread past every nut; length over the end plates at the four corners. The **top is longer than the bottom by 0.9 to 1.4 mm** (plate lot B2602). That is right. Leave it. Left and right must agree within 0.25 mm.

##### C. 24 h acceptance run (BS-084 section 4, steps A and B)

**8.** Run as BS-084. Cool until stack and rods are both at 20 ±3 °C. Vent all three circuits to zero. Disconnect.

##### D. Second setting, before the leak test

**9.** Check the load as in step 6 and write it down **before** you touch a nut. Expect about 18.2 kN. Below 16.5 or above 19.5: stop and call engineering.

**10.** Set the load again: steps 5 and 6. Each nut goes down by about half a turn. The check must read **19.5 to 20.1 kN**.

**11.** Leak test (BS-084 step C). Then mark every nut with paint and take the photo. **No nut is touched after this**, here or in the field.

##### Record

| Stack serial       |     | Plate lot            |     | Date / name         |     |
|--------------------|-----|----------------------|-----|---------------------|-----|
| First setting, kN  |     | Load after run, kN   |     | Second setting, kN  |     |
| Overall length, mm |     | Top minus bottom, mm |     | Temp. 1st / 2nd, °C |     |

Also needed: a caliper or height gauge that reads 500 mm. Other plate lots: expected top minus bottom = 107 x (mean of t1 to t3, less mean of t4 to t6) from the QP-07 record, ±0.25 mm.
