# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SR-235\_changeover\_note.docx

[Open the file](output/SR-235_changeover_note.docx) · Word document, 70 KB

#### SR-235 Burgundy: what changed, and the offset answer

To: Angela, Keoni 05-14-2026 Run date: Thurs 5/21, Liam, evening

##### Can we run the SR-210 programs with .59 / .60 out of D? No.

[TABLE]

##### What changed

[TABLE]

SR-210 is untouched, so Vincent’s spare stars still run. I did not edit O08012 or O07111: the cider and 375 stars (O06604, O06812) call them too, and the index does not show that. O08012 is already in memory, so it is not in the new file.

##### Calls I made

- **T17 = EM-500-3XR, the .488 regrind, 4500 RPM, 45 IPM.** T4 has 1.00 of flute and the body parts need 1.280. The new XLs are due 5/29 and the 5/8 is out for regrind. I used pocket 17 because D12 has -.0040 wear in it, and D13 and D16 are in use by T3 and T6.

- **Ø1.00 hold-down washers and 2.50 screws on the body stars.** The pocket wall is .39, down from .69. The cutter hits a Ø1.50 washer and the chamfer tool shank hits a Ø1.25. All of it is in the FX-14 drawer.

- Every size aims at the middle of the tolerance, same as SR-210. Anything I did not need to change is as it was.

##### What Liam should watch on the first piece

- H17 and D17 read zero now. Touch off, enter .4880, and mic the cutter. The pilot finish is figured for .488, so D17 will not fix it. Check the pilot at the M00.

- Pocket 3.555 and OD 11.495, top and bottom. T17 sticks out 2.25 and may lean.

- Going 01 to 02: back to 2.00 screws and Ø1.50 washers. A 2.50 bottoms out and does not clamp. Going 03 to 04: set G54 Z again.

##### Need from you before the 21st

- **Confirm we have 1.250 acetal** for two Ø11.75 rounds and one 8.00 x 6.95. Nothing I was given shows stock.

- **Set T17 up early.** There is one, and no backup in the crib. Check that it cuts to center, and that there is a spare ER32 holder. If it is bad, -01 and -03 cannot finish.

- **Have someone by the phone that night.** I checked the toolpaths on a computer against the drawings, crib limits and washers. They have not been on the control, so the first one needs graphics and a dry run.

## SR-235\_programs.nc

[Open the file](output/SR-235_programs.nc) · machine code (G-code), 15 KB

```
%
O07201 (SR-235-01 STAR BODY 750 BUR)
(REV A 05-14-2026  FROM O07101 REV B)
(G54 X0Y0 = FX-14 CENTER  Z0 = TOP OF SKIN)
(PLATE 1.250 - PUT D17 = .4880 AND TOUCH OFF H17 FIRST)
(RUN QTY 2 - INFEED AND DISCHARGE SAME)
G00 G17 G20 G40 G49 G80 G90
G69
M98 P07212 (HUB PATTERN - 1.250 PLATE)
N10 T10 M06 (ENGRAVER)
G00 G90 G54 X-1.35 Y2.6 S6000 M03
G43 H10 Z2.5 M08
G47 P0 (SR-235-01 750 BUR) X-1.35 Y2.6 I0. J.18 R1.35 Z1.24 E10. F20.
G00 Z2.5 M09
M05
G53 G00 Z0.
M00 (2.50 SCREWS - 1.00 DIA WASHERS - 4 HAND HOLES - PULL TOE CLAMPS)
N3 T3 M06 (3/4 ROUGHER)
G00 G90 G54 X7. Y0. S5000 M03
G43 H03 Z2.5 M08
G00 X7. Y0.
Z1.35
G01 Z.994 F50.
G68 X0. Y0. R0.
M98 P07211
G68 X0. Y0. R45.
M98 P07211
G68 X0. Y0. R90.
M98 P07211
G68 X0. Y0. R135.
M98 P07211
G68 X0. Y0. R180.
M98 P07211
G68 X0. Y0. R225.
M98 P07211
G68 X0. Y0. R270.
M98 P07211
G68 X0. Y0. R315.
M98 P07211
G69
G00 Z1.5
G00 X6.2735 Y3.1398
Z1.35
G01 Z.994 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 X7. Y0.
Z1.35
G01 Z.738 F50.
G68 X0. Y0. R0.
M98 P07211
G68 X0. Y0. R45.
M98 P07211
G68 X0. Y0. R90.
M98 P07211
G68 X0. Y0. R135.
M98 P07211
G68 X0. Y0. R180.
M98 P07211
G68 X0. Y0. R225.
M98 P07211
G68 X0. Y0. R270.
M98 P07211
G68 X0. Y0. R315.
M98 P07211
G69
G00 Z1.5
G00 X6.2735 Y3.1398
Z1.35
G01 Z.738 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 X7. Y0.
Z1.35
G01 Z.482 F50.
G68 X0. Y0. R0.
M98 P07211
G68 X0. Y0. R45.
M98 P07211
G68 X0. Y0. R90.
M98 P07211
G68 X0. Y0. R135.
M98 P07211
G68 X0. Y0. R180.
M98 P07211
G68 X0. Y0. R225.
M98 P07211
G68 X0. Y0. R270.
M98 P07211
G68 X0. Y0. R315.
M98 P07211
G69
G00 Z1.5
G00 X6.2735 Y3.1398
Z1.35
G01 Z.482 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 X7. Y0.
Z1.35
G01 Z.226 F50.
G68 X0. Y0. R0.
M98 P07211
G68 X0. Y0. R45.
M98 P07211
G68 X0. Y0. R90.
M98 P07211
G68 X0. Y0. R135.
M98 P07211
G68 X0. Y0. R180.
M98 P07211
G68 X0. Y0. R225.
M98 P07211
G68 X0. Y0. R270.
M98 P07211
G68 X0. Y0. R315.
M98 P07211
G69
G00 Z1.5
G00 X6.2735 Y3.1398
Z1.35
G01 Z.226 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 X7. Y0.
Z1.35
G01 Z-.03 F50.
G68 X0. Y0. R0.
M98 P07211
G68 X0. Y0. R45.
M98 P07211
G68 X0. Y0. R90.
M98 P07211
G68 X0. Y0. R135.
M98 P07211
G68 X0. Y0. R180.
M98 P07211
G68 X0. Y0. R225.
M98 P07211
G68 X0. Y0. R270.
M98 P07211
G68 X0. Y0. R315.
M98 P07211
G69
G00 Z1.5
G00 X6.2735 Y3.1398
Z1.35
G01 Z-.03 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 Z2.5 M09
M05
N17 T17 M06 (.488 REGRIND 1/2 XL - D17 = .4880)
G00 G90 G54 X6.2735 Y3.1398 S4500 M03
G43 H17 Z2.5 M08
G00 X6.2735 Y3.1398
Z1.35
G01 Z-.03 F50.
G01 G41 D17 X5.5806 Y2.8528 F45.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 Z2.5 M09
M05
N6 T6 M06 (1/2 X 90 CHAMFER)
G00 G90 G54 X6.2735 Y3.1398 S6000 M03
G43 H06 Z2.5 M08
G00 X6.2735 Y3.1398
Z1.35
G01 Z1.09 F50.
G01 G41 D16 X5.5806 Y2.8528 F60.
M98 P07221
G01 G40 X6.6562 Y2.2159
G00 Z1.5
G00 Z2.5 M09
M05
G53 G00 Z0.
G53 G00 Y0.
M30
O07202 (SR-235-02 STAR NECK 750 BUR)
(REV A 05-14-2026  FROM O07102 REV B)
(G54 X0Y0 = FX-14 CENTER  Z0 = TOP OF SKIN)
(PLATE .750 - USES SHOP HUB O08012 ALREADY IN MEMORY)
(RUN QTY 2 - INFEED AND DISCHARGE SAME)
G00 G17 G20 G40 G49 G80 G90
G69
M98 P08012 (HUB PATTERN)
N10 T10 M06 (ENGRAVER)
G00 G90 G54 X-1.35 Y2.6 S6000 M03
G43 H10 Z2. M08
G47 P0 (SR-235-02 750 BUR) X-1.35 Y2.6 I0. J.18 R.85 Z.74 E10. F20.
G00 Z2. M09
M05
G53 G00 Z0.
M00 (HOLD-DOWNS THRU 4 HAND HOLES - PULL TOE CLAMPS)
N3 T3 M06 (3/4 ROUGHER)
G00 G90 G54 X7. Y0. S5000 M03
G43 H03 Z2. M08
G00 X6.2735 Y3.1398
Z.85
G01 Z.49 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07222
G01 G40 X6.6562 Y2.2159
G00 Z1.
G00 X6.2735 Y3.1398
Z.85
G01 Z.23 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07222
G01 G40 X6.6562 Y2.2159
G00 Z1.
G00 X6.2735 Y3.1398
Z.85
G01 Z-.03 F50.
G01 G41 D13 X5.5806 Y2.8528 F100.
M98 P07222
G01 G40 X6.6562 Y2.2159
G00 Z1.
G00 Z2. M09
M05
N4 T4 M06 (1/2 3FL EM)
G00 G90 G54 X6.2735 Y3.1398 S6000 M03
G43 H04 Z2. M08
G00 X6.2735 Y3.1398
Z.85
G01 Z-.03 F50.
G01 G41 D04 X5.5806 Y2.8528 F72.
M98 P07222
G01 G40 X6.6562 Y2.2159
G00 Z1.
G00 Z2. M09
M05
N6 T6 M06 (1/2 X 90 CHAMFER)
G00 G90 G54 X6.2735 Y3.1398 S6000 M03
G43 H06 Z2. M08
G00 X6.2735 Y3.1398
Z.85
G01 Z.59 F50.
G01 G41 D16 X5.5806 Y2.8528 F60.
M98 P07222
G01 G40 X6.6562 Y2.2159
G00 Z1.
G00 Z2. M09
M05
G53 G00 Z0.
G53 G00 Y0.
M30
O07203 (SR-235-03 CENTER GUIDE BODY 750 BUR)
(REV A 05-14-2026  FROM O07103 REV A)
(G54 X0Y0 = FX-15 CENTER  Z0 = TOP OF PLATE)
(PLATE 1.250 - PUT D17 = .4880 AND TOUCH OFF H17 FIRST)
G00 G17 G20 G40 G49 G80 G90
G69
N5 T5 M06 (1/2 X 90 SPOT)
G00 G90 G54 X0. Y.5 S4000 M03
G43 H05 Z1. M08
G99 G81 Z-.1 R.1 F20
X0. Y-2.75
X-.75 Y-1.75
X.75 Y-1.75
G80
G00 Z1. M09
M05
N7 T7 M06 (.406 DRILL)
G00 G90 G54 X0. Y.5 S3000 M03
G43 H07 Z1. M08
G99 G83 Z-1.4 R.1 Q.25 F24
X0. Y-2.75
G80
G00 Z1. M09
M05
N8 T8 M06 (.242 DRILL)
G00 G90 G54 X-.75 Y-1.75 S3500 M03
G43 H08 Z1. M08
G99 G83 Z-1.36 R.1 Q.2 F20
X.75 Y-1.75
G80
G00 Z1. M09
M05
N9 T9 M06 (.2500 REAM)
G00 G90 G54 X-.75 Y-1.75 S800 M03
G43 H09 Z1. M08
G99 G85 Z-1.31 R.1 F8
X.75 Y-1.75
G80
G00 Z1. M09
M05
N4 T4 M06 (1/2 3FL EM)
G00 G90 G54 X0. Y.5 S6000 M03
G43 H04 Z1. M08
G00 X0. Y.5
Z.05
G13 D04 I.328 Z-.293 F72.
G13 D04 I.328 Z-.587 F72.
G13 D04 I.328 Z-.88 F72.
G00 Z.1
G00 X0. Y-2.75
Z.05
G13 D04 I.328 Z-.293 F72.
G13 D04 I.328 Z-.587 F72.
G13 D04 I.328 Z-.88 F72.
G00 Z.1
G00 Z1. M09
M05
N10 T10 M06 (ENGRAVER)
G00 G90 G54 X-1.35 Y-3.65 S6000 M03
G43 H10 Z1. M08
G47 P0 (SR-235-03 750 BUR) X-1.35 Y-3.65 I0. J.18 R.1 Z-.01 E10. F20.
G00 Z1. M09
M05
G53 G00 Z0.
M00 (2 SCREWS DOWN THRU C'BORES - PULL TOE CLAMPS)
N3 T3 M06 (3/4 ROUGHER)
G00 G90 G54 X.5 Y-5.44 S5000 M03
G43 H03 Z1. M08
G00 X.5 Y-5.44
Z.1
G01 Z-.256 F50.
G01 G41 D13 X.5 Y-4.69 F100.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 X.5 Y-5.44
Z.1
G01 Z-.512 F50.
G01 G41 D13 X.5 Y-4.69 F100.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 X.5 Y-5.44
Z.1
G01 Z-.768 F50.
G01 G41 D13 X.5 Y-4.69 F100.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 X.5 Y-5.44
Z.1
G01 Z-1.024 F50.
G01 G41 D13 X.5 Y-4.69 F100.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 X.5 Y-5.44
Z.1
G01 Z-1.28 F50.
G01 G41 D13 X.5 Y-4.69 F100.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 Z1. M09
M05
N17 T17 M06 (.488 REGRIND 1/2 XL - D17 = .4880)
G00 G90 G54 X.5 Y-5.44 S4500 M03
G43 H17 Z1. M08
G00 X.5 Y-5.44
Z.1
G01 Z-1.28 F50.
G01 G41 D17 X.5 Y-4.69 F45.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 Z1. M09
M05
N6 T6 M06 (1/2 X 90 CHAMFER)
G00 G90 G54 X.5 Y-5.44 S6000 M03
G43 H06 Z1. M08
G00 X.5 Y-5.44
Z.1
G01 Z-.16 F50.
G01 G41 D16 X.5 Y-4.69 F60.
M98 P07223
G01 G40 X-.5 Y-5.44
G00 Z.25
G00 Z1. M09
M05
G53 G00 Z0.
G53 G00 Y0.
M30
O07204 (SR-235-04 CENTER GUIDE NECK 750 BUR)
(REV A 05-14-2026  FROM O07104 REV A)
(G54 X0Y0 = FX-15 CENTER  Z0 = TOP OF PLATE)
(PLATE .750)
G00 G17 G20 G40 G49 G80 G90
G69
N5 T5 M06 (1/2 X 90 SPOT)
G00 G90 G54 X0. Y.5 S4000 M03
G43 H05 Z1. M08
G99 G81 Z-.1 R.1 F20
X0. Y-2.75
X-.75 Y-1.75
X.75 Y-1.75
G80
G00 Z1. M09
M05
N7 T7 M06 (.406 DRILL)
G00 G90 G54 X0. Y.5 S3000 M03
G43 H07 Z1. M08
G99 G83 Z-.9 R.1 Q.25 F24
X0. Y-2.75
G80
G00 Z1. M09
M05
N8 T8 M06 (.242 DRILL)
G00 G90 G54 X-.75 Y-1.75 S3500 M03
G43 H08 Z1. M08
G99 G83 Z-.86 R.1 Q.2 F20
X.75 Y-1.75
G80
G00 Z1. M09
M05
N9 T9 M06 (.2500 REAM)
G00 G90 G54 X-.75 Y-1.75 S800 M03
G43 H09 Z1. M08
G99 G85 Z-.81 R.1 F8
X.75 Y-1.75
G80
G00 Z1. M09
M05
N4 T4 M06 (1/2 3FL EM)
G00 G90 G54 X0. Y.5 S6000 M03
G43 H04 Z1. M08
G00 X0. Y.5
Z.05
G13 D04 I.328 Z-.38 F72.
G00 Z.1
G00 X0. Y-2.75
Z.05
G13 D04 I.328 Z-.38 F72.
G00 Z.1
G00 Z1. M09
M05
N10 T10 M06 (ENGRAVER)
G00 G90 G54 X-1.35 Y-3.65 S6000 M03
G43 H10 Z1. M08
G47 P0 (SR-235-04 750 BUR) X-1.35 Y-3.65 I0. J.18 R.1 Z-.01 E10. F20.
G00 Z1. M09
M05
G53 G00 Z0.
M00 (2 SCREWS DOWN THRU C'BORES - PULL TOE CLAMPS)
N3 T3 M06 (3/4 ROUGHER)
G00 G90 G54 X.5 Y-6.56 S5000 M03
G43 H03 Z1. M08
G00 X.5 Y-6.56
Z.1
G01 Z-.26 F50.
G01 G41 D13 X.5 Y-5.81 F100.
M98 P07224
G01 G40 X-.5 Y-6.56
G00 Z.25
G00 X.5 Y-6.56
Z.1
G01 Z-.52 F50.
G01 G41 D13 X.5 Y-5.81 F100.
M98 P07224
G01 G40 X-.5 Y-6.56
G00 Z.25
G00 X.5 Y-6.56
Z.1
G01 Z-.78 F50.
G01 G41 D13 X.5 Y-5.81 F100.
M98 P07224
G01 G40 X-.5 Y-6.56
G00 Z.25
G00 Z1. M09
M05
N4 T4 M06 (1/2 3FL EM)
G00 G90 G54 X.5 Y-6.56 S6000 M03
G43 H04 Z1. M08
G00 X.5 Y-6.56
Z.1
G01 Z-.78 F50.
G01 G41 D04 X.5 Y-5.81 F72.
M98 P07224
G01 G40 X-.5 Y-6.56
G00 Z.25
G00 Z1. M09
M05
N6 T6 M06 (1/2 X 90 CHAMFER)
G00 G90 G54 X.5 Y-6.56 S6000 M03
G43 H06 Z1. M08
G00 X.5 Y-6.56
Z.1
G01 Z-.16 F50.
G01 G41 D16 X.5 Y-5.81 F60.
M98 P07224
G01 G40 X-.5 Y-6.56
G00 Z.25
G00 Z1. M09
M05
G53 G00 Z0.
G53 G00 Y0.
M30
O07211 (POCKET HOG - 3/4 ROUGHER - SR-235-01)
(ONE POCKET ON +X  MAIN ROTATES W/ G68)
(TWO LOOPS - 3.555 POCKET IS WIDER THAN O07111 CLEARS)
G00 X7. Y0.
G01 X6.4 Y.4 F100.
X6. Y.4
G03 X6. Y-.4 R.4
G01 X6.4 Y-.4
G00 X7. Y0.
G01 X6.4 Y.75 F100.
X6. Y.75
G03 X6. Y-.75 R.75
G01 X6.4 Y-.75
G00 X7. Y0.
M99
O07212 (HUB 6-BOLT 4.00 BC - 1.250 PLATE)
(REV A 05-14-2026  FROM O08012 REV C)
(G54 X0Y0 = FX-14 CENTER  Z0 = TOP OF SKIN)
(PILOT FINISH IS FIGURED FOR .488 CUTTER - D17 DOES NOT MOVE IT)
N5 T5 M06 (1/2 X 90 SPOT)
G00 G90 G54 X1.7321 Y1. S4000 M03
G43 H05 Z2.5 M08
G99 G81 Z1.15 R1.35 F20
X0. Y2.
X-1.7321 Y1.
X-1.7321 Y-1.
X0. Y-2.
X1.7321 Y-1.
X2. Y0.
X-2. Y0.
G80
G00 Z2.5 M09
M05
N7 T7 M06 (.406 DRILL)
G00 G90 G54 X1.7321 Y1. S3000 M03
G43 H07 Z2.5 M08
G99 G83 Z-.15 R1.35 Q.25 F24
X0. Y2.
X-1.7321 Y1.
X-1.7321 Y-1.
X0. Y-2.
X1.7321 Y-1.
G80
G00 Z2.5 M09
M05
N8 T8 M06 (.242 DRILL)
G00 G90 G54 X2. Y0. S3500 M03
G43 H08 Z2.5 M08
G99 G83 Z-.11 R1.35 Q.2 F20
X-2. Y0.
G80
G00 Z2.5 M09
M05
N9 T9 M06 (.2500 REAM)
G00 G90 G54 X2. Y0. S800 M03
G43 H09 Z2.5 M08
G99 G85 Z-.06 R1.35 F8
X-2. Y0.
G80
G00 Z2.5 M09
M05
N4 T4 M06 (1/2 3FL EM)
G00 G90 G54 X1.7321 Y1. S6000 M03
G43 H04 Z2.5 M08
G00 X1.7321 Y1. (C'BORES)
Z1.3
G13 D04 I.328 Z.957 F72.
G13 D04 I.328 Z.663 F72.
G13 D04 I.328 Z.37 F72.
G00 Z1.35
G00 X0. Y2.
Z1.3
G13 D04 I.328 Z.957 F72.
G13 D04 I.328 Z.663 F72.
G13 D04 I.328 Z.37 F72.
G00 Z1.35
G00 X-1.7321 Y1.
Z1.3
G13 D04 I.328 Z.957 F72.
G13 D04 I.328 Z.663 F72.
G13 D04 I.328 Z.37 F72.
G00 Z1.35
G00 X-1.7321 Y-1.
Z1.3
G13 D04 I.328 Z.957 F72.
G13 D04 I.328 Z.663 F72.
G13 D04 I.328 Z.37 F72.
G00 Z1.35
G00 X0. Y-2.
Z1.3
G13 D04 I.328 Z.957 F72.
G13 D04 I.328 Z.663 F72.
G13 D04 I.328 Z.37 F72.
G00 Z1.35
G00 X1.7321 Y-1.
Z1.3
G13 D04 I.328 Z.957 F72.
G13 D04 I.328 Z.663 F72.
G13 D04 I.328 Z.37 F72.
G00 Z1.35
G00 Z2.5 M09
M05
N17 T17 M06 (.488 REGRIND 1/2 XL - D17 = .4880)
G00 G90 G54 X3.5 Y0. S4500 M03
G43 H17 Z2.5 M08
G00 X3.5 Y0. (HAND HOLES)
Z1.3
G13 D17 I.328 Z.93 F45.
G13 D17 I.328 Z.61 F45.
G13 D17 I.328 Z.29 F45.
G13 D17 I.328 Z-.03 F45.
G00 Z1.35
G00 X0. Y3.5
Z1.3
G13 D17 I.328 Z.93 F45.
G13 D17 I.328 Z.61 F45.
G13 D17 I.328 Z.29 F45.
G13 D17 I.328 Z-.03 F45.
G00 Z1.35
G00 X-3.5 Y0.
Z1.3
G13 D17 I.328 Z.93 F45.
G13 D17 I.328 Z.61 F45.
G13 D17 I.328 Z.29 F45.
G13 D17 I.328 Z-.03 F45.
G00 Z1.35
G00 X0. Y-3.5
Z1.3
G13 D17 I.328 Z.93 F45.
G13 D17 I.328 Z.61 F45.
G13 D17 I.328 Z.29 F45.
G13 D17 I.328 Z-.03 F45.
G00 Z1.35
G00 X0. Y0. (PILOT)
Z1.3
G13 D17 I.35 K1.24 Q.35 Z.93 F45.
G13 D17 I.35 K1.24 Q.35 Z.61 F45.
G13 D17 I.35 K1.24 Q.35 Z.29 F45.
G13 D17 I.35 K1.24 Q.35 Z-.03 F45.
G01 X.9065 Y-.1
G03 X1.0065 Y0. R.1

… (the rest is in the original file)
```

## SR-235\_setup\_sheets.xlsx

[Open the file](output/SR-235_setup_sheets.xlsx) · Excel workbook, 17 KB

**Sheet: SR-235-01**

| SETUP SHEET |   | SR-235-01   STAR BODY 750 BUR |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Machine | Haas VF-3 |   |   |   |   |   |   |
| Main prog | O07201 |   |   |   |   |   |   |
| Subs | O07212 hub, O07211 hog, O07221 profile |   |   |   |   |   |   |
| Fixture | FX-14 |   |   |   |   |   |   |
| G54 | X0 Y0 center bushing,  Z0 = TOP OF SKIN (bottom of part) |   |   |   |   |   |   |
| Blank | Acetal blk, round Ø11.75, planed 1.250 ±.005 |   |   |   |   |   |   |
| Qty | 2 |   |   |   |   |   |   |
| Rev / by | A 05-14-2026     by: \_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| DIFFERENT FROM BORDEAUX (SR-210) |   |   |   |   |   |   |   |
| 1.  Plate is 1.250, not .750. Z0 is still top of skin, so the top of the part is at Z1.250. |   |   |   |   |   |   |   |
| 2.  NEW TOOL T17 in pocket 17. T4 has 1.00 of flute and this cut is 1.280 deep. It is the only one in the building. |   |   |   |   |   |   |   |
| 3.  Touch off H17 and put D17 = .4880, wear 0. Both read zero now. Enter the diameter, not the radius. Leave D04, D13 and D16 alone. |   |   |   |   |   |   |   |
| 4.  Mic T17 first. .4870 to .4890 is good. Outside that, do not run it, call Angela. Pilot bore comes out at cutter dia + 2.013. |   |   |   |   |   |   |   |
| 5.  Hold-down screws are 2.50 long. 2.00 only catches .06 of thread, 3.00 bottoms out. |   |   |   |   |   |   |   |
| 6.  Hold-down washers are Ø1.00. Pocket wall is only .39 here: T3 and T17 hit a Ø1.50 washer, the T6 shank hits a Ø1.25. |   |   |   |   |   |   |   |
| 7.  C'bores are .88 deep, so the same hub screws fit. Clearance moves are up .50 (Z2.5, Z1.5, Z1.35). |   |   |   |   |   |   |   |
| 8.  Dry run the first one: graphics, then single block with rapids turned down. |   |   |   |   |   |   |   |
| TOOLS (program order) |   |   |   |   |   |   |   |
| T | Tool | Holder | LOC | Stickout | H | D (value) | Use |
| 5 | 1/2 x 90° spot | ER20 | - | 1.5 | H05 | - | Spot all holes |
| 7 | .406 drill | ER20 | 3 | 3.4 | H07 | - | Hub / mount holes thru |
| 8 | .242 drill | ER20 | 2.2 | 2.5 | H08 | - | Dowels, pre-ream |
| 9 | .2500 reamer | ER20 | 1.5 | 1.9 | H09 | - | Dowels |
| 4 | 1/2 3FL EM | ER32 (nut Ø1.97) | 1 | 1.25 | H04 | D04  .5000 | C'bores only, 3 steps. Too short for the rest |
| 17 | 1/2 3FL XL regrind, Ø.488 (crib EM-500-3XR) | ER32 (nut Ø1.97) | 2 | 2.25 min | H17 | D17  .4880 | Hand holes, pilot, and finish profile after T3 |
| 10 | Engraver .02 flat | ER20 | - | 1.2 | H10 | - | P/N |
| 3 | 3/4 rougher | 3/4 EM holder | 1.75 | 2.25 | H03 | D13  .7900 | Rough profile, leaves .020/side |
| 6 | 1/2 x 90° chamfer mill | ER20 | - | 1.4 | H06 | D16  .2000 | .06 chamfer on profile. Tip runs .16 below top |
| HOLDING |   |   |   |   |   |   |   |
| 1st: 4 toe clamps on edge of blank off the corner studs, 1.00 step up (.50 more than Bordeaux). |   |   |   |   |   |   |   |
| After M00: 4 button head 3/8-16 x 2.50 with Ø1.00 x .19 washers down thru hand holes into H1-H4. Then pull toe clamps. |   |   |   |   |   |   |   |
| Head + washer stands .40 above plate. Center the washers on the hand holes. |   |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |   |
| 1.  Hub pattern, then engrave |   |   |   |   |   |   |   |
| 2.  M00 - check pilot and c'bores while the toe clamps are still on, then change over clamps |   |   |   |   |   |   |   |
| 3.  Rough profile T3, 5 depths, two hog loops per pocket |   |   |   |   |   |   |   |
| 4.  Finish profile T17 in one pass, full depth |   |   |   |   |   |   |   |
| 5.  Chamfer T6 |   |   |   |   |   |   |   |
| 6.  Flip on bench, break far face by hand |   |   |   |   |   |   |   |
| FIRST PIECE |   |   |   |   |   |   |   |
| # | Feature | Dwg | Aim | Actual |   | Gage | If it is off |
| 1 | Pocket dia | 3.550 +.010/-.000 | 3.555 |   |   | Telescoping / plug | Measure top and bottom, T17 is long and can lean. Small: lower D17 by the error, rerun from N17 in O07201 |
| 2 | Wall, pocket bottom to hand hole edge | ref | 0.39 |   |   | Caliper |   |
| 3 | OD | 11.500 +.000/-.010 | 11.495 |   |   | Caliper across lands | Big: same D17 fix as the pocket. Small OD or big pocket: raise D17 before star 2 and tell Angela |
| 4 | Pilot bore | 2.500 +.002/-.000 | 2.501 |   |   | Bore gage | Check at the M00. D17 does not move it. If it is out, leave the toe clamps on and call Angela |
| 5 | C'bore depth | .88 | 0.88 |   |   | Depth mic | Follows plate thickness, 1 for 1 |
| 6 | Dowel holes | .2500 +.0005/-0 | pin |   |   | Gage pin |   |
| 7 | Thickness | 1.250 ±.005 | 1.25 |   |   | Mic | Mic the blank before you load it |

**Sheet: SR-235-02**

| SETUP SHEET |   | SR-235-02   STAR NECK 750 BUR |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Machine | Haas VF-3 |   |   |   |   |   |   |
| Main prog | O07202 |   |   |   |   |   |   |
| Subs | O08012 hub (already in memory), O07222 profile |   |   |   |   |   |   |
| Fixture | FX-14 |   |   |   |   |   |   |
| G54 | X0 Y0 center bushing,  Z0 = TOP OF SKIN (bottom of part) |   |   |   |   |   |   |
| Blank | Acetal blk, round Ø11.75, planed .750 ±.005 |   |   |   |   |   |   |
| Qty | 2 |   |   |   |   |   |   |
| Rev / by | A 05-14-2026     by: \_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| DIFFERENT FROM BORDEAUX (SR-210) |   |   |   |   |   |   |   |
| 1.  Runs like SR-210-02. Same plate, tools, offsets, screws and washers. T17 is not used. |   |   |   |   |   |   |   |
| 2.  New: program numbers, pocket 1.320 (was 1.220), P/N. The pocket is the only size that changed. |   |   |   |   |   |   |   |
| 3.  Hub sub is still the shop O08012. It is in memory already and is not in the new file. |   |   |   |   |   |   |   |
| 4.  COMING OFF SR-235-01: go back to 2.00 screws and Ø1.50 washers, toe clamps back down .50. A 2.50 screw bottoms out and will not clamp this plate. |   |   |   |   |   |   |   |
| TOOLS (program order) |   |   |   |   |   |   |   |
| T | Tool | Holder | LOC | Stickout | H | D (value) | Use |
| 5 | 1/2 x 90° spot | ER20 | - | 1.5 | H05 | - | Spot all holes |
| 7 | .406 drill | ER20 | 3 | 3.4 | H07 | - | Hub / mount holes thru |
| 8 | .242 drill | ER20 | 2.2 | 2.5 | H08 | - | Dowels, pre-ream |
| 9 | .2500 reamer | ER20 | 1.5 | 1.9 | H09 | - | Dowels |
| 4 | 1/2 3FL EM | ER32 (nut Ø1.97) | 1 | 1.25 | H04 | D04  .5000 | C'bores, hand holes, pilot, finish profile |
| 10 | Engraver .02 flat | ER20 | - | 1.2 | H10 | - | P/N |
| 3 | 3/4 rougher | 3/4 EM holder | 1.75 | 2.25 | H03 | D13  .7900 | Rough profile, leaves .020/side |
| 6 | 1/2 x 90° chamfer mill | ER20 | - | 1.4 | H06 | D16  .2000 | .06 chamfer on profile. Tip runs .16 below top |
| HOLDING |   |   |   |   |   |   |   |
| 1st: 4 toe clamps on edge of blank off the corner studs, .50 step up. |   |   |   |   |   |   |   |
| After M00: 4 button head 3/8-16 x 2.00 with Ø1.50 x .19 washers down thru hand holes into H1-H4. Then pull toe clamps. |   |   |   |   |   |   |   |
| Head + washer stands .40 above plate. |   |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |   |
| 1.  Hub pattern, then engrave |   |   |   |   |   |   |   |
| 2.  M00 - change over clamps |   |   |   |   |   |   |   |
| 3.  Rough profile T3, 3 depths |   |   |   |   |   |   |   |
| 4.  Finish profile T4 in one pass, full depth |   |   |   |   |   |   |   |
| 5.  Chamfer T6 |   |   |   |   |   |   |   |
| 6.  Flip on bench, break far face by hand |   |   |   |   |   |   |   |
| FIRST PIECE |   |   |   |   |   |   |   |
| # | Feature | Dwg | Aim | Actual |   | Gage | If it is off |
| 1 | Pocket dia | 1.320 +.010/-.000 | 1.325 |   |   | Telescoping / plug | Small: lower D04 by the error, rerun from N4 in O07202. D04 back to .5000 after the job |
| 2 | Wall, pocket bottom to hand hole edge | ref | 1.51 |   |   | Caliper |   |
| 3 | OD | 11.500 +.000/-.010 | 11.495 |   |   | Caliper across lands | Big: same D04 fix as the pocket |
| 4 | Pilot bore | 2.500 +.002/-.000 | 2.501 |   |   | Bore gage |   |
| 5 | C'bore depth | .38 | 0.38 |   |   | Depth mic |   |
| 6 | Dowel holes | .2500 +.0005/-0 | pin |   |   | Gage pin |   |
| 7 | Thickness | .750 ±.005 | 0.75 |   |   | Mic |   |

**Sheet: SR-235-03**

| SETUP SHEET |   | SR-235-03   CENTER GUIDE BODY 750 BUR |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Machine | Haas VF-3 |   |   |   |   |   |   |
| Main prog | O07203 |   |   |   |   |   |   |
| Subs | O07223 profile |   |   |   |   |   |   |
| Fixture | FX-15 |   |   |   |   |   |   |
| G54 | X0 Y0 fixture center,  Z0 = TOP OF PLATE |   |   |   |   |   |   |
| Blank | Acetal blk, 8.00 x 6.95 (X ±4.00, Y -4.75 to +2.20), planed 1.250 ±.005 |   |   |   |   |   |   |
| Qty | 1 |   |   |   |   |   |   |
| Rev / by | A 05-14-2026     by: \_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| DIFFERENT FROM BORDEAUX (SR-210) |   |   |   |   |   |   |   |
| 1.  Plate is 1.250, not .750. Z0 is TOP OF PLATE on this fixture. Set G54 Z again, it will not match the stars or SR-235-04. |   |   |   |   |   |   |   |
| 2.  NEW TOOL T17 in pocket 17 does the finish pass. T4 has 1.00 of flute and this cut is 1.280 deep. Only one in the building. |   |   |   |   |   |   |   |
| 3.  H17 touched off, D17 = .4880, wear 0 (same as SR-235-01). Mic it first. Leave D04, D13 and D16 alone. |   |   |   |   |   |   |   |
| 4.  Blank is .30 shorter on the filler side (+2.20, was +2.50). On the old size T3 leaves a thin .10 strip along that edge. |   |   |   |   |   |   |   |
| 5.  C'bores are .88 deep. Same 1.50 socket head screws as before, heads sit .50 below the top. |   |   |   |   |   |   |   |
| 6.  Profile starts at Y-5.44 (was Y-5.74). |   |   |   |   |   |   |   |
| 7.  Dry run it: graphics, then single block with rapids turned down. |   |   |   |   |   |   |   |
| TOOLS (program order) |   |   |   |   |   |   |   |
| T | Tool | Holder | LOC | Stickout | H | D (value) | Use |
| 5 | 1/2 x 90° spot | ER20 | - | 1.5 | H05 | - | Spot all holes |
| 7 | .406 drill | ER20 | 3 | 3.4 | H07 | - | Hub / mount holes thru |
| 8 | .242 drill | ER20 | 2.2 | 2.5 | H08 | - | Dowels, pre-ream |
| 9 | .2500 reamer | ER20 | 1.5 | 1.9 | H09 | - | Dowels |
| 4 | 1/2 3FL EM | ER32 (nut Ø1.97) | 1 | 1.25 | H04 | D04  .5000 | C'bores only, 3 steps. Too short for the rest |
| 10 | Engraver .02 flat | ER20 | - | 1.2 | H10 | - | P/N |
| 3 | 3/4 rougher | 3/4 EM holder | 1.75 | 2.25 | H03 | D13  .7900 | Rough profile, leaves .020/side |
| 17 | 1/2 3FL XL regrind, Ø.488 (crib EM-500-3XR) | ER32 (nut Ø1.97) | 2 | 2.25 min | H17 | D17  .4880 | Finish profile |
| 6 | 1/2 x 90° chamfer mill | ER20 | - | 1.4 | H06 | D16  .2000 | .06 chamfer on profile. Tip runs .16 below top |
| HOLDING |   |   |   |   |   |   |   |
| 1st: 4 toe clamps on the corners of the blank, step up .50 more than Bordeaux. |   |   |   |   |   |   |   |
| After M00: 2 SHCS 3/8-16 x 1.50 in the c'bores into M1 M2. Then pull toe clamps. |   |   |   |   |   |   |   |
| Offcuts held with double-stick tape. |   |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |   |
| 1.  Holes, c'bores, engrave |   |   |   |   |   |   |   |
| 2.  M00 - change over clamps |   |   |   |   |   |   |   |
| 3.  Rough T3, 5 depths |   |   |   |   |   |   |   |
| 4.  Finish T17 full depth |   |   |   |   |   |   |   |
| 5.  Chamfer T6 |   |   |   |   |   |   |   |
| 6.  Far face by hand |   |   |   |   |   |   |   |
| FIRST PIECE |   |   |   |   |   |   |   |
| # | Feature | Dwg | Aim | Actual |   | Gage | If it is off |
| 1 | Waist width at Y0 | 2.880 +.000/-.020 | 2.87 |   |   | Caliper | Measure top and bottom. Big: lower D17 by the error, rerun from N17 |
| 2 | Filler edge to M1 hole CL at X0 | 1.131 +.000/-.010 | 1.126 |   |   | Height gage | Moves half of what you change D17 |
| 3 | Back edge from Y0 | 4.190 ±.005 | 4.19 |   |   | Height gage | Moves half of what you change D17 |
| 4 | C'bore depth | .88 | 0.88 |   |   | Depth mic |   |
| 5 | Nose radius | R.125 ±.015 | 0.125 |   |   | Radius gage |   |
| 6 | Thickness | 1.250 ±.005 | 1.25 |   |   | Mic | Mic the blank before you load it |

**Sheet: SR-235-04**

| SETUP SHEET |   | SR-235-04   CENTER GUIDE NECK 750 BUR |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Machine | Haas VF-3 |   |   |   |   |   |   |
| Main prog | O07204 |   |   |   |   |   |   |
| Subs | O07224 profile |   |   |   |   |   |   |
| Fixture | FX-15 |   |   |   |   |   |   |
| G54 | X0 Y0 fixture center,  Z0 = TOP OF PLATE |   |   |   |   |   |   |
| Blank | Acetal blk, 12.00 x 9.05 (X ±6.00, Y -5.65 to +3.40), planed .750 ±.005 |   |   |   |   |   |   |
| Qty | 1 |   |   |   |   |   |   |
| Rev / by | A 05-14-2026     by: \_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| DIFFERENT FROM BORDEAUX (SR-210) |   |   |   |   |   |   |   |
| 1.  Runs like SR-210-04. Same blank, tools, offsets and screws. T17 is not used. |   |   |   |   |   |   |   |
| 2.  New: program numbers, P/N, and every arc and the back edge come in .050 (waist 5.120, was 5.220). |   |   |   |   |   |   |   |
| 3.  COMING OFF SR-235-03: set G54 Z again, top of this plate is .50 lower. Toe clamps back down .50. |   |   |   |   |   |   |   |
| 4.  Profile starts at Y-6.56 (was Y-6.61). |   |   |   |   |   |   |   |
| TOOLS (program order) |   |   |   |   |   |   |   |
| T | Tool | Holder | LOC | Stickout | H | D (value) | Use |
| 5 | 1/2 x 90° spot | ER20 | - | 1.5 | H05 | - | Spot all holes |
| 7 | .406 drill | ER20 | 3 | 3.4 | H07 | - | Hub / mount holes thru |
| 8 | .242 drill | ER20 | 2.2 | 2.5 | H08 | - | Dowels, pre-ream |
| 9 | .2500 reamer | ER20 | 1.5 | 1.9 | H09 | - | Dowels |
| 4 | 1/2 3FL EM | ER32 (nut Ø1.97) | 1 | 1.25 | H04 | D04  .5000 | C'bores, finish profile |
| 10 | Engraver .02 flat | ER20 | - | 1.2 | H10 | - | P/N |
| 3 | 3/4 rougher | 3/4 EM holder | 1.75 | 2.25 | H03 | D13  .7900 | Rough profile, leaves .020/side |
| 6 | 1/2 x 90° chamfer mill | ER20 | - | 1.4 | H06 | D16  .2000 | .06 chamfer on profile. Tip runs .16 below top |
| HOLDING |   |   |   |   |   |   |   |
| 1st: 4 toe clamps on the corners of the blank. |   |   |   |   |   |   |   |
| After M00: 2 SHCS 3/8-16 x 1.50 in the c'bores into M1 M2. Then pull toe clamps. |   |   |   |   |   |   |   |
| Offcuts held with double-stick tape. |   |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |   |
| 1.  Holes, c'bores, engrave |   |   |   |   |   |   |   |
| 2.  M00 - change over clamps |   |   |   |   |   |   |   |
| 3.  Rough T3, 3 depths |   |   |   |   |   |   |   |
| 4.  Finish T4 full depth |   |   |   |   |   |   |   |
| 5.  Chamfer T6 |   |   |   |   |   |   |   |
| 6.  Far face by hand |   |   |   |   |   |   |   |
| FIRST PIECE |   |   |   |   |   |   |   |
| # | Feature | Dwg | Aim | Actual |   | Gage | If it is off |
| 1 | Waist width at Y0 | 5.120 +.000/-.020 | 5.11 |   |   | Caliper | Big: lower D04 by the error, rerun from the second N4. D04 back to .5000 after the job |
| 2 | Filler edge to M1 hole CL at X0 | 2.251 +.000/-.010 | 2.246 |   |   | Height gage | Moves half of what you change D04 |
| 3 | Back edge from Y0 | 5.310 ±.005 | 5.31 |   |   | Height gage | Moves half of what you change D04 |
| 4 | C'bore depth | .38 | 0.38 |   |   | Depth mic |   |
| 5 | Nose radius | R.125 ±.015 | 0.125 |   |   | Radius gage |   |
| 6 | Thickness | .750 ±.005 | 0.75 |   |   | Mic |   |
