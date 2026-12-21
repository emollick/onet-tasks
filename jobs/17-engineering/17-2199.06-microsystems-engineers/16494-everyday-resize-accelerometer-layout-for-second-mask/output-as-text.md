# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HL20\_CD\_sheet\_revB.xlsx

[Open the file](output/HL20_CD_sheet_revB.xlsx) · Excel workbook, 21 KB

**Sheet: Dims**

| HL20 DEV - critical dimension sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Layout rev: B    File: HL20\_DEV\_revB.dxf    Date: 16 Nov 2026    By: T. Franklin    All dims um, finished = mean of top and bottom CD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Feature | Layer | Type | Target finished | Tol +/- | Bias per edge, edge 1 | Bias per edge, edge 2 | Drawn | Predicted finished | Within tol? | Guide limit (drawn) | Guide ref | Rule OK? | Rev A drawn | Bias source and remarks |
| FLX | Flexure leg width | SOI | line | 3.93 | 0.1 | 0.4098 | 0.4098 | 4.75 | 3.9303 | Y | 3 | L1 | Y | 4.2 | Both edges face trenches over 20 um: lot CD-SEM value. Target set by f0. |
| RF | Rotor finger width | SOI | line | 4 | 0.2 | 0.1843 | 0.2754 | 4.46 | 4.0002 | Y | 3 | L1 | Y | 4.2 | Edge 1 faces the sense gap, edge 2 the back gap. Ladder values. |
| SF | Stator finger width | SOI | line | 4 | 0.2 | 0.1843 | 0.2754 | 4.46 | 4.0002 | Y | 3 | L1 | Y | 4.2 | Same as RF. |
| GS | Sense gap | SOI | space | 2.5 | 0.15 | 0.1843 | 0.1843 | 2.13 | 2.4987 | Y | 1.8 | S1 | Y | 2.3 | Ladder, between 2.0 and 2.3. |
| GB | Back gap | SOI | space | 7.5 | 0.3 | 0.2754 | 0.2754 | 6.95 | 7.5009 | Y | 1.8 | S1 | Y | 7.3 | Ladder, between 5.0 and 7.3. |
| STP | Shock stop gap | SOI | space | 2 | 0.2 | 0.17 | 0.17 | 1.8 | 2.14 | Y | 1.8 | S1 | Y | 1.8 | Off nominal: held at the S1 minimum. See note 1. |
| HOL | Release hole, square | HOLE | space | 10 | 0.5 | 0.3 | 0.3 | 9.4 | 10 | Y | 4 | H1 | Y | 9.8 | Lot CD-SEM value for the hole itself. |
| Finger cell check (RF+GS+SF+GB, drawn) = 18.00 |   |   |   |   |   |   |   | 18 | Y |   |   |   |   |   |   |
| Aspect ratio, narrowest drawn trench (guide S2, max 14) |   |   |   |   |   |   |   | 13.8889 | Y |   |   |   |   |   |   |
| Release hole pitch, X |   |   |   |   |   |   |   | 26 |   |   |   |   |   | 45 | Continuous grid centred on the die. |
| Release hole pitch, Y |   |   |   |   |   |   |   | 26 |   |   |   |   |   | 45 |   |
| Farthest point to etch edge, plate, drawn |   |   |   |   |   |   |   | 11.738 | Y |   |   |   |   |   | Holds over the whole released part: see Rule checks. |
| Guide R3 limit (guide rev 4.2) |   |   |   |   |   |   |   | 12 |   |   |   |   |   | 25 |   |
| Holes in each plate-to-flexure arm |   |   |   |   |   |   |   | 4 |   |   |   |   |   | 3 | At x = +/-910, y = +/-12 and +/-36. |
| Holes in plate, X count |   |   |   |   |   |   |   | 69 |   |   |   |   |   | 40 |   |
| Holes in plate, Y count |   |   |   |   |   |   |   | 34 |   |   |   |   |   | 20 |   |
| Plate edge to nearest hole, X |   |   |   |   |   |   |   | 11.3 |   |   |   |   |   |   |   |
| Plate edge to nearest hole, Y |   |   |   |   |   |   |   | 16.3 |   |   |   |   |   |   |   |
| Hole area, share of plate, drawn (guide H2, max 20%) |   |   |   |   |   |   |   | 0.128 | Y |   |   |   |   |   |   |
| Sense gap minus stop gap, finished (DT-02, min 0.25) |   |   |   |   |   |   |   | 0.3587 | Y |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. STP cannot hit its 2.00 nominal. With this lot's etch it would have to be drawn at about 1.67, and guide S1 stops at 1.80 (S2 stops at 1.79). Oriskany will not waive S1, so it stays at 1.80 and should finish at 2.14. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| That is inside 2.00 +/-0.20 and 0.36 below the sense gap, so the stop still engages first. Only 0.06 is left to the 2.20 upper limit, which a run etching 0.03 per edge heavier would use up. The sense gap would open with it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Bias is from our lot OM26-0871, applied edge by edge by the width of the trench beside the edge. It replaces 0.10 everywhere. Mike Meyer (12 Nov) confirms no change to etch, resist or mask shop. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. The first rotor and last stator finger in each bank (8 of 368) have one edge on open field, lose more there, and should finish near 3.87. In tolerance, so drawn like the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Plate outline, anchors, trusses and other non-critical edges are drawn at nominal, no bias, as at rev A. Flexure and rotor finger centrelines have not moved. Stator fingers moved 0.09 to set the gaps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Lot data**

| Lot OM26-0871 (rev A): etch bias and resonance |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From HL20\_revA\_metrology.xlsx. Wafers W03, W07, W11, five sites each. Finished = mean of top and bottom CD. W11/E sense gap: the rejected shot (charging) is left out, the 30 Oct re-shot is used. |   |   |   |   |   |   |   |
| ID | Feature | Drawn | Finished, W03 | Finished, W07 | Finished, W11 | Lot mean | Bias per edge |
| FLX | Flexure leg width | 4.2 | 3.405 | 3.379 | 3.357 | 3.3803 | 0.4098 |
| RF | Rotor finger width | 4.2 | 3.749 | 3.731 | 3.711 | 3.7303 | 0.2348 |
| SF | Stator finger width | 4.2 | 3.741 | 3.729 | 3.721 | 3.7303 | 0.2348 |
| GS | Sense gap | 2.3 | 2.67 | 2.679 | 2.693 | 2.6807 | 0.1903 |
| GB | Back gap | 7.3 | 7.844 | 7.859 | 7.878 | 7.8603 | 0.2802 |
| STP | Shock stop gap | 1.8 | 2.125 | 2.143 | 2.151 | 2.1397 | 0.1698 |
| HOL | Release hole, square | 9.8 | 10.381 | 10.402 | 10.417 | 10.4 | 0.3 |
| Trench ladder (foundry PCM, W07, mid-height) |   |   |   | Does the ladder describe our part? Rev A check |   |   |   |
| Trench drawn | Trench finished | Bias per edge |   | ID | Bias from ladder | Bias measured | Difference |
| 1.8 | 2.14 | 0.17 |   | STP | 0.17 | 0.1698 | -0.0002 |
| 2 | 2.36 | 0.18 |   | GS | 0.19 | 0.1903 | 0.0003 |
| 2.3 | 2.68 | 0.19 |   | GB | 0.28 | 0.2802 | 0.0002 |
| 3 | 3.42 | 0.21 |   | RF | 0.235 | 0.2348 | -0.0002 |
| 5 | 5.5 | 0.25 |   | HOL | 0.3124 | 0.3 | -0.0124 |
| 7.3 | 7.86 | 0.28 |   | A finger has one edge on the sense gap and one on the back gap. |   |   |   |
| 10 | 10.63 | 0.315 |   | Square holes lose slightly less than a long trench, so HOL |   |   |   |
| 15 | 15.74 | 0.37 |   | uses the measured hole value, not the ladder. |   |   |   |
| 20 | 20.81 | 0.405 |   |   |   |   |   |
| 30 | 30.82 | 0.41 |   |   |   |   |   |
| 60 | 60.82 | 0.41 |   |   |   |   |   |
| Resonance, zero bias (Hz) |   |   |   |   |   |   |   |
| Site | W03 | W07 | W11 |   |   |   |   |
| C | 1176 | 1149 | 1139 |   |   |   |   |
| N | 1153 | 1138 | 1136 |   |   |   |   |
| E | 1143 | 1146 | 1124 |   |   |   |   |
| S | 1150 | 1131 | 1124 |   |   |   |   |
| W | 1154 | 1149 | 1142 |   |   |   |   |
| Mean of 15 | 1143.6 |   |   |   |   |   |   |

**Sheet: f0 calc**

| Moving mass and resonance from finished dims |   |   |   |   |
|---|---|---|---|---|
| Quantity | Rev B | Unit | Note | Rev A, as measured |
| Device thickness | 25 | um |   | 25 |
| Young's modulus, &lt;110&gt; | 169 | GPa | legs run along y, flat &lt;110&gt; | 169 |
| Density | 2330 | kg/m3 |   | 2330 |
| Plate X | 1800 | um |   | 1800 |
| Plate Y | 900 | um |   | 900 |
| Holes in plate | 2346 |   | rev B: 69 x 34 at 26.00 pitch | 800 |
| Hole, finished | 10 | um |   | 10.4 |
| Rotor fingers | 184 |   | 46 x 4 banks | 184 |
| Rotor finger length | 150 | um |   | 150 |
| Rotor finger width, finished | 4.0002 | um |   | 3.7303 |
| Arms, net area (both) | 5600 | um2 | 32 x 100 each, less holes | 5751.04 |
| Trusses, effective area | 920 | um2 | move at half amplitude, so 1/4 mass | 920 |
| Moving mass | 87.5105 | ug | legs neglected | 95.7106 |
| Flexure leg length | 400 | um |   | 400 |
| Flexure leg width, finished | 3.9303 | um |   | 3.3803 |
| Stiffness, x | 8.0161 | N/m | 4 folded flexures, 2 legs in series each | 5.0998 |
| f0, ideal | 1523.25 | Hz | zero bias, rigid anchors and trusses | 1161.76 |
| f0 measured, rev A mean |   | Hz | 15 dies, vacuum probe, zero bias | 1143.6 |
| Measured / ideal | 0.9844 |   | same factor carried to rev B | 0.9844 |
| f0, predicted | 1499.44 | Hz | design centre |   |
| f0 target | 1500 | Hz | HL20-DT-02 |   |
| Difference | -0.0004 |   | limit +/-2% on design centre |   |
| Leg width that gives 1500 Hz | 3.9313 | um | finished; sets the FLX target |   |
| f0, leg 0.10 narrower | 1442.58 | Hz | FLX tolerance, low side. Limit 1380 |   |
| f0, leg 0.10 wider | 1557.03 | Hz | FLX tolerance, high side. Limit 1620 |   |
| Finger overlap | 140 | um |   | 140 |
| C0 per side | 1.5211 | pF | S1 or S2, two banks in parallel. Limits 1.4 to 1.6 | 1.4262 |
| Mass, worst case | 85.504 | ug | 24.5 um device, bias 0.03 per edge heavier. Min 84 |   |
| Notes |   |   |   |   |
| The ideal formula reads about 1.6% high against rev A. It assumes rigid anchors and trusses and an exact 400 um leg. Sizing the leg on it alone would have put rev B near 1477 Hz. |   |   |   |   |
| The factor could move a little at rev B. A wider leg loads its ends more, which costs an estimated 0.2%. The shorter release leaves firmer anchors, which can only raise f0. Fully rigid is the ideal line above, 1.5% over target, so the centre stays inside +/-2% either way. |   |   |   |   |
| Hole pitch: 25.00 (72 x 36 holes) would also pass R3, but the plate would weigh 86.1 ug and fall to about 84.1 in the worst case. At 26.00 there is 1.4 ug more and R3 still holds at 11.74. |   |   |   |   |
| Mass leaves out the legs and the etch loss on the plate outline (about 0.1 ug), as at rev A. |   |   |   |   |

**Sheet: Rule checks**

| Rule checks on HL20\_DEV\_revB.dxf |   |   |   |   |   |
|---|---|---|---|---|---|
| Guide OM-DG-25 rev 4.2, targets HL20-DT-02 issue 2. "DXF" values were measured on the finished file, the rest are calculated in this workbook. |   |   |   |   |   |
| Ref | Check | Limit | Rev B | OK? | How |
| G1 | All vertices on 0.005 um grid, points off grid | 0 | 0 | Y | DXF |
| L1 | Narrowest drawn silicon line | 3.0 min | 4.46 | Y | Dims; DXF agrees |
| L2 | Web between two holes, narrowest | 6.0 min | 14.6 | Y | DXF, arm column |
| L2 | Web between hole and trench, narrowest | 6.0 min | 9.3 | Y | DXF, end of arm |
| S1 | Narrowest drawn trench | 1.8 min | 1.8 | Y | Dims; DXF agrees. Shock stop, at the limit |
| S2 | Aspect ratio, narrowest trench | 14 max | 13.8889 | Y | Dims |
| H1 | Release hole side | 4.0 to 20 | 9.4 | Y | Dims |
| H2 | Hole area, share of plate | 20% max | 0.128 | Y | Dims |
| M1 | Metal inside silicon | 5 min | 10 | Y | DXF |
| M2 | Metal pad side | 80 min | 100 | Y | DXF, 7 pads |
| R3 | Plate: farthest point to a drawn etch edge | 12 max | 11.738 | Y | DXF, between four holes. Formula on Dims agrees |
| R3 | Plate, top and bottom edge strips | 12 max | 10.295 | Y | DXF |
| R3 | Arms and where they join the plate | 12 max | 11.411 | Y | DXF. Rev A drew 19.7 here |
| R3 | Trusses | 12 max | 10 | Y | DXF. 20 wide, no holes needed |
| R3 | Flexure legs and rotor fingers | 12 max | 2.375 | Y | DXF |
| R4 | Anchored silicon, narrowest width | 84 min | 90 | Y | Stator bars, unchanged from rev A. Accepted in Mike Meyer's mail, 12 Nov |
| 5 | Closed polylines only on SOI, HOLE, METAL, DIE; layer names; units um; one die | all | met | Y | DXF |
| 5 | Die label polygons read HL20-B | B | B | Y | DXF, matches file name |
| DT-02 s3 | Fixed items against rev A: die, pads, plate outline, 18.00 cell, 4 x 46 cells, 150 / 140 finger length and overlap, 400 leg, leg centrelines | no change | no change | Y | DXF, rev B compared with rev A |
| DT-02 s1 | f0 design centre, Hz | 1470 to 1530 | 1499.44 | Y | f0 calc |
| DT-02 s1 | Moving mass, ug | 84 min | 87.5105 | Y | f0 calc |
| DT-02 s1 | C0 per side, pF | 1.4 to 1.6 | 1.5211 | Y | f0 calc |
| DT-02 s1 | Stop gap below sense gap, finished | 0.25 min | 0.3587 | Y | Dims. Same gap drawn left and right |

**Sheet: Rev log**

| Rev | Date | By | Change |
|---|---|---|---|
| P1 | 2026-05-15 | TF | Plan layout for review |
| P2 | 2026-05-29 | TF | Finger banks from 44 to 46 per bank. Stop nub moved to anchor neck |
| A | 2026-06-12 | TF | Released to Oriskany, 0.10 um per edge bias from guide rev 4.1 |
| B | 2026-11-16 | TF | For release to Oriskany, guide rev 4.2. Bias from lot OM26-0871 in place of 0.10 um. Drawn: FLX 4.20 to 4.75 for 1500 Hz, RF and SF 4.20 to 4.46, GS 2.30 to 2.13, GB 7.30 to 6.95, HOL 9.80 to 9.40. STP stays at 1.80 (S1). Plate holes 40 x 20 at 45 pitch to 69 x 34 at 26 pitch, arm holes 3 to 4 per … |

## HL20\_DEV\_revB.dxf

[Open the file](output/HL20_DEV_revB.dxf) · CAD drawing (DXF), 468 KB

```
Drawing with 2,790 objects on the layers 0, Defpoints, DIE, SOI, HOLE, METAL, NOTES
Text in the drawing:
HL20 ACCELEROMETER DIE  DEV  REV B
DRAWN T. FRANKLIN  2026-11-16   UNITS UM   DIE 2600 X 1900   SENSE AXIS = X
PM
PM
S1
S1
S2
S2
GND
```
