# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Julia\_SS-4417-2.docx

[Open the file](output/Note_to_Julia_SS-4417-2.docx) · Word document, 39 KB

**To:** Julia Walsh, Sheyenne Sampler Works  
**About:** SS-4417-2 Rev C drive housing, programs for the VF-2, start Monday March 23

Julia, the programs and Richard's setup sheet are ready. Please settle items 1 and 2 below before he cuts a good part. The programs assume yes to both. They have been checked on a computer against Nick's DXF and the sizes below. **They have not run on a machine**, so Richard starts on blank 17 as a practice piece, then checks one good part per side before running pairs.

#### Please okay before he cuts

[TABLE]

#### What will look wrong but is right

Before coating, the parts will not match the print. Both bearings will rattle in their seats and the NO-GO thread gages will go in. Please don't let anyone "fix" that. Richard's sheet gives him the numbers to hit now and the print numbers for after coating.

| **Feature**          | **Cut to** | **After coating (print)** |
|----------------------|------------|---------------------------|
| Seat A, 6005 bearing | 1.8529     | 1.8509 (1.8504 to 1.8514) |
| Seat B, 6202 bearing | 1.3805     | 1.3785 (1.3780 to 1.3790) |
| Dowel holes          | .2525      | .2505 (.2500 to .2510)    |
| Thickness            | 1.498      | 1.500 (1.495 to 1.505)    |

#### What I decided

- **Not one finished housing per green button, but close.** The two bearing seats are different sizes, you have one boring head, and resetting it takes about 30 minutes. One of each side per cycle would mean resetting it for every housing. So both vises get the same side: all of side A two at a time, one reset, then all of side B two at a time. That still averages one housing per cycle, with short stops to clear chips.

- **Blank 17 is out.** It is about .08 thinner than the rest and Cheyenne noted it may be a different bar. Olga won't mix alloys in a load. That leaves **25 blanks for 24 parts, so one spare.** If two are scrapped, you are short.

- **1/4-20 holes are thread milled, not tapped.** Neither 1/4-20 tap you have cuts big enough to pass the gage after coating, and they can't reach full thread depth without getting too close to the wiring channel. This leaves about .110 of wall over the channel; the print asks for .060.

- **10-32 holes use the GH11 tap.** The GH3 and GH7 would come out tight after coating.

- **Dowel holes use the .2525 reamer.** There is only one, so treat it kindly.

- **Bearing seats are bored with the boring head.** Duane's notes say the machine's own circles are .0008 to .0012 out of round, which would use up the whole tolerance.

- **Richard sweeps in every part on side B.** The print wants the two seats in line within .002 and the vise stop only repeats to .003. It adds a few minutes a part and should not be skipped.

#### Timing

My estimate: about 40 minutes of machine time per pair on side A and 12 on side B, before loading, sweeping and measuring. That is roughly 12 hours for all of side A and 7 for side B. Monday goes to setup, practice and the first good part, Tuesday and Wednesday to side A, Thursday to side B, Friday morning to deburring and washing. It fits, with little slack. If it slips, Olga's truck also stops on Tuesdays, so ask her about the 31st instead of rushing the bearing seats.

#### One thing your shop can't measure

How well the two bearing seats line up. The sweep controls it, and Richard can check that the part did not move, but the gages in the crib can't measure it directly. If you want the .002 proven on paper, one part needs to go on a coordinate measuring machine.

## O04171.nc

[Open the file](output/O04171.nc) · machine code (G-code), 6 KB

```
%
O04171 (SS-4417-2 REV C DRIVE HOUSING - SIDE A UP, 1ST CLAMPING)
(G54 LEFT VISE, G55 RIGHT VISE, ONE PART IN EACH)
(X0Y0 = DATUM B/C CORNER, BACK RIGHT. Z0 = FINISHED SIDE A)
(BLOCK DELETE ON = LEFT VISE ONLY)
(SIZES ARE BEFORE HARD COAT - CHECK TO SETUP SHEET, NOT PRINT)
G00 G17 G20 G40 G49 G80 G90
T1 M06 (3.0 FACE MILL)
G00 G90 G54 X1.8 Y-1.1 S3000 M03
G43 H01 Z1. M08
M97 P100
/G00 G55 X1.8 Y-1.1
/M97 P100
M09
G28 G91 Z0.
G90 M01
T5 M06 (5/8 DRILL)
G00 G90 G54 X-1.625 Y-2. S2400 M03
G43 H05 Z1. M08
M97 P110
/G00 G55 X-1.625 Y-2.
/M97 P110
M09
G28 G91 Z0.
G90 M01
T2 M06 (1/2 END MILL - ROUGH SEAT, 1.2 BORE, POCKET)
G00 G90 G54 X-1.625 Y-2. S7000 M03
G43 H02 Z1. M08
M97 P120
/G00 G55 X-1.625 Y-2.
/M97 P120
M09
G28 G91 Z0.
G90 M01
T4 M06 (3/8 X 90 SPOT)
G00 G90 G54 X-3. Y-3.4 S5000 M03
G43 H04 Z1. M08
M97 P130
/G00 G55 X-3. Y-3.4
/M97 P130
M09
G28 G91 Z0.
G90 M01
T6 M06 (9/32 DRILL)
G00 G90 G54 X-.375 Y-.375 S4500 M03
G43 H06 Z1. M08
M97 P140
/G00 G55 X-.375 Y-.375
/M97 P140
M09
G28 G91 Z0.
G90 M01
T7 M06 (NO.7 DRILL)
G00 G90 G54 X-3. Y-3.4 S5500 M03
G43 H07 Z1. M08
M97 P150
/G00 G55 X-3. Y-3.4
/M97 P150
M09
G28 G91 Z0.
G90 M01
T8 M06 (15/64 DRILL)
G00 G90 G54 X-3.55 Y-.6 S5000 M03
G43 H08 Z1. M08
M97 P160
/G00 G55 X-3.55 Y-.6
/M97 P160
M09
G28 G91 Z0.
G90 M01
T10 M06 (.2525 REAMER)
G00 G90 G54 X-3.55 Y-.6 S1000 M03
G43 H10 Z1. M08
M97 P170
/G00 G55 X-3.55 Y-.6
/M97 P170
M09
G28 G91 Z0.
G90 M00 (CLEAN CHIPS OUT OF POCKETS AND HOLES)
T3 M06 (3/8 END MILL - POCKET WALLS, CBORES)
G00 G90 G54 X-4.25 Y-2. S7500 M03
G43 H03 Z1. M08
M97 P180
/G00 G55 X-4.25 Y-2.
/M97 P180
M09
G28 G91 Z0.
G90 M01
T12 M06 (1/8 END MILL - O-RING GROOVE)
G00 G90 G54 X-5.241 Y-2.966 S7500 M03
G43 H12 Z1. M08
M97 P200
/G00 G55 X-5.241 Y-2.966
/M97 P200
M09
G28 G91 Z0.
G90 M01
T11 M06 (THREAD MILL 1/4-20. D11 FINISH, D20 ROUGH)
G00 G90 G54 X-3. Y-3.4 S7500 M03
G43 H11 Z1. M08
M97 P220
/G00 G55 X-3. Y-3.4
/M97 P220
M09
G28 G91 Z0.
G90 M01
T4 M06 (3/8 X 90 - BREAK EDGES)
G00 G90 G54 X-6.4 Y.085 S5000 M03
G43 H04 Z1. M08
M97 P240
/G00 G55 X-6.4 Y.085
/M97 P240
M09
G28 G91 Z0.
G90 M00 (CLEAN CHIPS OUT OF SEAT A BEFORE BORING)
T13 M06 (BORING HEAD SET TO 1.8529)
G00 G90 G54 X-1.625 Y-2. S900 M03
G43 H13 Z1. M08
M97 P260
/G00 G55 X-1.625 Y-2.
/M97 P260
M09
G28 G91 Z0.
G90
G53 G00 Y0.
M30
N100 (FACE)
G01 Z.01 F60.
M97 P101
G01 Z0. F60.
M97 P101
G00 Z1.
M99
N101 G01 X-7.8 F45.
G00 Y-2.9
G01 X1.8
G00 Y-1.1
M99
N110 (START HOLES)
G99 G83 X-1.625 Y-2. R.1 Z-1.71 Q.5 F17.
G80
G99 G83 X-4.25 Y-2. R.1 Z-1.08 Q.5 F17.
G80
G00 Z1.
M99
N120 G00 Z.05
G13 Z-.4825 I.45 K.9185 Q.1565 D02 F40.
G13 Z-.85 I.45 K.591 Q.141 D02 F40.
G13 Z-1.22 I.45 K.591 Q.141 D02 F40.
G13 Z-1.585 I.45 K.591 Q.141 D02 F40.
G01 Z-.85 F100.
G13 Z-.85 I.601 D02 F40.
G13 Z-1.22 I.601 D02 F40.
G13 Z-1.585 I.601 D02 F40.
G00 Z.1
X-4.25
G01 Z0. F60.
M97 P121 L5
G00 Z1.
M99
N121 G91 G01 Z-.22 F30. (POCKET, ONE LEVEL)
G90 X-4.625 F55.
X-3.632
Y-1.757
X-4.868
Y-2.243
X-3.632
Y-2.
X-3.389
Y-1.514
X-5.111
Y-2.486
X-3.389
Y-2.
X-4.25
M99
N130 G99 G81 R.1 Z-.141 F15. L0
M97 P131
M97 P132
M97 P133
G80
G00 Z1.
M99
N131 X-3. Y-3.4 (1/4-20)
X-4.1
X-5.2
Y-.6
X-4.1
X-3.
M99
N132 X-3.55 Y-.6 (DOWELS)
X-4.65 Y-3.4
M99
N133 X-.375 Y-3.625 (MOUNTING)
Y-.375
X-5.625
Y-3.625
M99
N140 G99 G83 R.1 Z-1.68 Q.25 F31. L0
M97 P133
G80
G00 Z1.
M99
N150 G99 G83 R.1 Z-.79 Q.2 F33. L0
M97 P131
G80
G00 Z1.
M99
N160 G99 G83 R.1 Z-.71 Q.2 F30. L0
M97 P132
G80
G00 Z1.
M99
N170 G99 G85 R.1 Z-.57 F8. L0
M97 P132
G80
G00 Z1.
M99
N180 G00 Z.1
G01 Z-.367 F60.
M97 P181
G01 Z-.734 F60.
M97 P181
G01 Z-1.1 F60.
M97 P181
G00 Z.1
X-.375 Y-3.625
M97 P182
Y-.375
M97 P182
X-5.625
M97 P182
Y-3.625
M97 P182
G00 Z1.
M99
N181 G41 D03 G01 X-4.55 Y-2.451 F25.
G03 X-4.25 Y-2.751 R.3
G01 X-3.324
G03 X-3.124 Y-2.551 R.2
G01 Y-1.449
G03 X-3.324 Y-1.249 R.2
G01 X-5.176
G03 X-5.376 Y-1.449 R.2
G01 Y-2.551
G03 X-5.176 Y-2.751 R.2
G01 X-4.2
G03 X-3.9 Y-2.451 R.3
G40 G01 X-4.25 Y-2.
M99
N182 G00 Z.05
G13 Z-.27 I.22 D03 F15.
G00 Z.1
M99
N200 G00 Z.05 (CENTER, TWO DEPTHS)
G01 Z.005 F20.
X-4.25 Z-.052 F18.
M97 P201
X-3.259 Z-.102
M97 P201
X-3.259
G00 Z.02
M97 P202
G00 Z-.032
M97 P202
G00 Z.02
M97 P203
G00 Z-.032
M97 P203
G00 Z1.
M99
N201 G01 X-3.259 (GROOVE CENTERLINE)
G03 X-2.909 Y-2.616 R.35
G01 Y-1.384
G03 X-3.259 Y-1.034 R.35
G01 X-5.241
G03 X-5.591 Y-1.384 R.35
G01 Y-2.616
G03 X-5.241 Y-2.966 R.35
G01 X-4.25
M99
N202 X-5.241 Y-2.966 (OUTER WALL)
G41 D12 G01 Y-3.058 F40.
G91 X.991 Z-.072 F18.
G90 X-3.259
G03 X-2.817 Y-2.616 R.442
G01 Y-1.384
G03 X-3.259 Y-.942 R.442
G01 X-5.241
G03 X-5.683 Y-1.384 R.442
G01 Y-2.616
G03 X-5.241 Y-3.058 R.442
G01 X-4.15
G91 X.891 Z.072
G90 G40 Y-2.966 F40.
M99
N203 X-3.259 Y-2.966 (INNER WALL)
G41 D12 G01 Y-2.874 F40.
G91 X-.991 Z-.072 F18.
G90 X-5.241
G02 X-5.499 Y-2.616 R.258
G01 Y-1.384
G02 X-5.241 Y-1.126 R.258
G01 X-3.259
G02 X-3.001 Y-1.384 R.258
G01 Y-2.616
G02 X-3.259 Y-2.874 R.258
G01 X-4.35
G91 X-.891 Z.072
G90 G40 Y-2.966 F40.
M99
N220 M97 P221
X-4.1
M97 P221
X-5.2
M97 P221
Y-.6
M97 P221
X-4.1
M97 P221
X-3.
M97 P221
G00 Z1.
M99
N221 G00 Z.1
G01 Z-.7 F60.
G91 G41 D20 X.0165 Y-.11 F20.
G03 X.11 Y.11 R.11 Z.0125 F12.
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
G40 G00 X-.1265
G90 G01 Z-.7 F60.
G91 G41 D11 X.0165 Y-.11 F20.
G03 X.11 Y.11 R.11 Z.0125 F8.
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
I-.1265 Z.05
G40 G00 X-.1265
G90 Z.1
M99
N240 G00 Z-.1 (OUTSIDE EDGES)
G01 X.085 F30.
Y-4.085
X-6.085
Y.3
G00 Z.1
X-4.25 Y-2. (POCKET)
G01 Z-.1 F60.
Y-2.666 F30.
X-3.324
G03 X-3.209 Y-2.551 R.115
G01 Y-1.449
G03 X-3.324 Y-1.334 R.115
G01 X-5.176
G03 X-5.291 Y-1.449 R.115
G01 Y-2.551
G03 X-5.176 Y-2.666 R.115
G01 X-4.2
G00 Z.1
X-4.25 Y-2.966 (GROOVE EDGES .003)
G01 Z-.095 F15.
G01 F30.
M97 P201
G00 Z.1
X-1.625 Y-2. (SEAT A, 1.2 BORE)
G01 Z-.1 F60.
G91 X.8415 F30.
G03 I-.8415
G01 X-.8415
G90 Z-.5825 F60.
G91 X.516 F30.
G03 I-.516
G01 X-.516
G90 G00 Z.1
X-.375 Y-3.625 (CBORES)
M97 P241
Y-.375
M97 P241
X-5.625
M97 P241
Y-3.625
M97 P241
G00 Z1.
M99
N241 G01 Z-.1 F60.
G91 X.135 F30.
G03 I-.135
G01 X-.135
G90 G00 Z.1
M99
N260 G99 G85 X-1.625 Y-2. R.1 Z-.481 F1.8
G80
G00 Z1.
M99
%
```

## O04172.nc

[Open the file](output/O04172.nc) · machine code (G-code), 2 KB

```
%
O04172 (SS-4417-2 REV C DRIVE HOUSING - SIDE B UP, 2ND CLAMPING)
(G54 LEFT VISE, G55 RIGHT VISE, ONE PART IN EACH)
(X0Y0 = CENTER OF 1.2 BORE, SWEEP EVERY PART)
(Z0 = FINISHED SIDE B)
(BLOCK DELETE ON = LEFT VISE ONLY)
(SIZES ARE BEFORE HARD COAT - CHECK TO SETUP SHEET, NOT PRINT)
G00 G17 G20 G40 G49 G80 G90
T1 M06 (3.0 FACE MILL)
G00 G90 G54 X6.2 Y.9 S3000 M03
G43 H01 Z1. M08
M97 P100
/G00 G55 X6.2 Y.9
/M97 P100
M09
G28 G91 Z0.
G90 M01
T2 M06 (1/2 END MILL - ROUGH SEAT B, CHANNEL)
G00 G90 G54 X0. Y0. S7000 M03
G43 H02 Z1. M08
M97 P120
/G00 G55 X0. Y0.
/M97 P120
M09
G28 G91 Z0.
G90 M01
T4 M06 (3/8 X 90 - SPOT AND BREAK EDGES)
G00 G90 G54 X.9 Y0. S5000 M03
G43 H04 Z1. M08
M97 P130
/G00 G55 X.9 Y0.
/M97 P130
M09
G28 G91 Z0.
G90 M01
T15 M06 (NO.21 DRILL)
G00 G90 G54 X.9 Y0. S6000 M03
G43 H15 Z1. M08
M97 P140
/G00 G55 X.9 Y0.
/M97 P140
M09
G28 G91 Z0.
G90 M00 (CLEAN CHIPS OUT OF HOLES AND SEAT B)
T16 M06 (10-32 TAP GH11, FLOAT HOLDER)
G00 G90 G54 X.9 Y0. S480 M03
G43 H16 Z1. M08
M97 P150
/G00 G55 X.9 Y0.
/M97 P150
M09
G28 G91 Z0.
G90 M01
T13 M06 (BORING HEAD SET TO 1.3805)
G00 G90 G54 X0. Y0. S900 M03
G43 H13 Z1. M08
M97 P160
/G00 G55 X0. Y0.
/M97 P160
M09
G28 G91 Z0.
G90
G53 G00 Y0.
M30
N100 (FACE)
G01 Z.01 F60.
M97 P101
G01 Z0. F60.
M97 P101
G00 Z1.
M99
N101 G01 X-3.45 F45.
G00 Y-.9
G01 X6.2
G00 Y.9
M99
N120 G00 Z.05
G13 Z-.4355 I.6823 D02 F40.
G00 Z.1
X1.25 Y1.4 (CHANNEL)
G01 Z0. F40.
M97 P121 L3
G01 X2.7
X1.975
Z-.3 F60.
M97 P122
G01 Z-.6 F60.
M97 P122
G00 Z1.
M99
N121 G91 G01 X1.45 Z-.1 F30.
X-1.45 Z-.1
G90
M99
N122 G41 D02 G01 Y1.124 F30.
X2.7
G03 X2.7 Y1.676 J.276
G01 X1.25
G03 X1.25 Y1.124 J-.276
G01 X2.075
G40 Y1.4
X1.975
M99
N130 G99 G81 R.1 Z-.108 F15. L0
M97 P131
G80
G99 G81 R.1 Z-.156 F15. L0
M97 P132
G80
G00 X0. Y0.
G01 Z-.1 F60. (SEAT B, 1.2 BORE)
G91 X.6053 F30.
G03 I-.6053
G01 X-.6053
G90 Z-.5765 F60.
G91 X.475 F30.
G03 I-.475
G01 X-.475
G90 G00 Z.1
X1.975 Y1.4 (CHANNEL)
G01 Z-.1 F60.
Y1.209 F30.
X2.7
G03 X2.7 Y1.591 J.191
G01 X1.25
G03 X1.25 Y1.209 J-.191
G01 X2.025
G00 Z.1
X-2. Y2.085 (OUTSIDE EDGES)
Z-.1
G01 X4.46 F30.
Y-2.085
X-1.71
Y2.4
G00 Z1.
M99
N131 X.9 Y0. (10-32)
X-.45 Y.7794
Y-.7794
M99
N132 X-1.25 Y-1.625 (MOUNTING)
Y1.625
X4.
Y-1.625
M99
N140 G99 G83 R.1 Z-.668 Q.16 F24. L0
M97 P131
G80
G00 Z1.
M99
N150 G99 G84 R.25 Z-.5 F15. L0
M97 P131
G80
G00 Z1.
M99
N160 G99 G85 X0. Y0. R.1 Z-.4345 F1.8
G80
G00 Z1.
M99
%
```

## SS-4417-2\_RevC\_Setup\_Sheet.pdf

[Open the file](output/SS-4417-2_RevC_Setup_Sheet.pdf) · PDF, 21 KB

```
--- page 1 of 4 ---
SS-4417-2 Rev C  DRIVE HOUSING
Setup sheet, Haas VF-2   |   24 pcs, 6061-T651   |   page 1 of 4
Left to right on every tool: left vise G54, then right vise G55. All sizes in inches, BEFORE hard coat unless it says otherwise.
READ THIS FIRST. The numbers on this sheet are BEFORE hard coat. They are not the print numbers, on purpose.
The coating makes every hole .002 smaller and every outside size .002 bigger. So before coating these are all RIGHT. Do not
move an offset to fix them:
• The 6005 and 6202 bearings drop in loose, about .0025 shake.  • Thread NO-GO gages go in, 1/4-20 and 10-32 both.
• Both bearing seats measure about .0025 over the print size.  • The dowel holes take a .252 pin.
How the job runs
1.  O04171 = side A, O04172 = side B. Both fit in memory together (about 9,300 of the 13,400 characters free). Both vises get
the same side, so every cycle does two parts. Run all of side A, reset the boring head once, then run all of side B.
2.  BLOCK DELETE ON = left vise only. OFF = both vises. First parts are left vise only. When running both, both vises must
be loaded.
3.  OPTION STOP ON for first parts. Each program also stops by itself (M00) to clean chips out, with vacuum or brush: two
times on side A, once on side B. Then green button.
4.  Warm the spindle up 20 minutes before touching off or measuring anything.
5.  Blank 17 is the practice piece. It is thin and may be different metal. Mark it SCRAP. It never goes to the coater. That leaves
25 good blanks for 24 parts. Save blank 22 (saw mark) as the spare. Keep the ding on blank 9 off the B and C edges. See
the HOLD on page 4 before you cut a good part.
Tools: load once, they stay in for both sides. Pockets 9 and 14 stay empty.
T
Crib #
Tool
Stick-out
H (write in)
D = radius
Side
Watch
1
FM-01
Face mill 3.00
2.75
A B
2
EM-01
End mill 1/2, 3 flute
1.75
D02 .2500
A B
Use a sharp-corner one. It
goes 1.585 deep: not less
than 1.70 out
3
EM-03
End mill 3/8, 3 flute
1.50
D03 .1875
A
Not EM-09 (steel)
4
SP-01
3/8 x 90° spot, sharp point
1.50
A B
Used twice on side A
5
DR-08
Drill 5/8 carbide tip
3.75
A
6
DR-05
Drill 9/32
3.20
A
7
DR-01
Drill #7 (.201)
1.60
A
Depth matters: channel is
under it
8
DR-03
Drill 15/64
2.80
A
10
RM-04
Reamer .2525
3.00
A
Not the .2500 or .2505
11
TM-01
Thread mill, single row
1.00
D11 .0920 to start
D20 .0980, leave it
A
Set D11 on blank 17, page
4
12
EM-07
End mill 1/8, 3 flute
.60
D12 .0625
A
Not EM-08 (steel)
13
BH-01
Boring head
3.00
A B
1.8529 side A, 1.3805 side
B
15
DR-02
Drill #21 (.159)
1.40
B
16
TP-05
Tap 10-32 GH11, float holder
1.60
B
Read the shank. Not GH3
or GH7
D numbers are radius (Setting 40). To make a pocket, bore or groove .001 bigger, make D .0005 smaller. D20 belongs to no tool. It is the
roughing pass of the thread mill.
Touching off
1.  Vise empty. Stand the 2.000 setter on the LEFT vise bed. Touch every tool on it and store it as H.
2.  Stand the setter on the RIGHT vise bed and touch T2 again. If it touches .001 higher than on the left, add .001 to every G55
Z on this sheet. If lower, take it off.
3.  Parallels: the 1/8 thick 1.000 pair in the left vise, the 7/8 pair in the right. There is only one pair of each height, so G54 Z and
G55 Z are different.

--- page 2 of 4 ---
SS-4417-2 Rev C  DRIVE HOUSING
Setup sheet, Haas VF-2   |   24 pcs, 6061-T651   |   page 2 of 4
Left to right on every tool: left vise G54, then right vise G55. All sizes in inches, BEFORE hard coat unless it says otherwise.
CLAMPING 1  |  O04171  |  SIDE A UP
FIXED JAW (back of machine)
MOVING JAW (you stand here)
SEAT A
MODULE
POCKET
X0 Y0
STOP
right end
C edge
B edge
LOOKING DOWN, AS IT SITS IN THE VISE
vise bed
moving
fixed
Z0
stock that faces off
SIDE A UP
raw side down
parallels tight to jaws
1.000 left / 7/8 right
Z0 sits 1.565 above the parallels
2.565 above the LEFT vise bed
2.440 above the RIGHT vise bed
LOOKING FROM THE RIGHT-HAND END
X
Y
Z (type it in)
G54 left
Face of the stop, right end.
Write in: ______________
Back edge of the blank.
Write in: ______________
+.565
G55 right
Same, right vise.
Write in: ______________
Same, right vise.
Write in: ______________
+.440 (plus or minus bed difference,
page 1)
1.  Move the stop to the RIGHT end of each vise. Keep it at least 1/4 in. below Z0 so cutters clear it.
2.  Blank on the parallels, long edge to the fixed jaw, right end against the stop. Saw marks or the worse face up. Same snug
handle pull every part, tap down, parallels tight.
3.  X and Y are set once with the edge finder (touch above the jaws, allow .100 for its radius). Not for every part.
4.  Check: in MDI, G54 and T2 with H02 at Z1. should hang about .94 above a raw 1.626 blank. If it is not close, stop.
What to check, side A (before coat)
Feature
Should read NOW
Print, after coat
If it is off
Seat A bore, every part
1.8529 (1.8526 to 1.8532)
1.8504 to 1.8514
Boring head, .0005 a line on dia.
Seat A depth
.4825 (.481 to .4845)
.480 to .485
Shallow .001: H02 down .001
1.2 bore
1.202 (1.199 to 1.205)
1.195 to 1.205
D02
Module pocket
2.252 x 1.502, ±.003
1.100 deep ±.003. Corners R.20
2.250 x 1.500 x 1.100
(print corner R.125)
Size: D03
Depth: H02 and H03 the same
amount
O-ring groove
.184 wide ±.003
.104 deep ±.002. No scratches
.182 ±.005
.104 ±.003
Width: D12
Depth: H12
1/4-20 threads, 6
GO runs in 12-1/2 turns or more.
NO-GO ALSO GOES IN
2B: GO goes,
NO-GO does not
D11, only by the steps on page 4
#7 hole depth, A1 A2
About .76 by depth mic. Never over .80
.060 wall to channel
H07
Dowel holes, 2
.252 pin goes, .253 pin does not
.2500 to .2510
Nothing to adjust. Stop, check the
reamer is the .2525
Mounting holes, 4
.281 to .285. C'bore .440 ±.003, .270 deep
±.003
.281 / .438 / .270
D03, H03
C edge to seat A wall
.699 ±.003
1.625 to center
Big .001: G54/G55 X up .001
B edge to seat A wall
1.074 ±.003
2.000 to center
Big .001: G54/G55 Y up .001
Thickness, A to raw side
1.565 ±.003
none yet
Thick .001: G54/G55 Z down .001

--- page 3 of 4 ---
SS-4417-2 Rev C  DRIVE HOUSING
Setup sheet, Haas VF-2   |   24 pcs, 6061-T651   |   page 3 of 4
Left to right on every tool: left vise G54, then right vise G55. All sizes in inches, BEFORE hard coat unless it says otherwise.
CLAMPING 2  |  O04172  |  SIDE B UP
FIXED JAW (back of machine)
MOVING JAW (you stand here)
SEAT B
X0 Y0 = center of the bore
(pocket is underneath)
WIRING CHANNEL
STOP
left end
C edge
B edge
LOOKING DOWN, AS IT SITS IN THE VISE
vise bed
moving
fixed
Z0
stock that faces off
SIDE B UP
finished side A down
parallels tight to jaws
1.000 left / 7/8 right
Z0 sits 1.498 above the parallels
2.498 above the LEFT vise bed
2.373 above the RIGHT vise bed
LOOKING FROM THE RIGHT-HAND END
X and Y
Z (type it in)
G54 left
Center of the 1.2 bore. Sweep it in again for every part.
+.498
G55 right
Center of the 1.2 bore. Sweep it in again for every part.
+.373 (plus or minus bed difference, page 1)
1.  Boring head is now at 1.3805 (page 4). Do not start this side until every side A is done.
2.  Move the stop to the LEFT end of each vise, at least 1/4 in. below Z0.
3.  Turn the part over sideways, like a page. The edge that was at the back stays at the back. The big bore ends up at the
LEFT. If it is on the right, the part is in wrong.
4.  Clean side A, the parallels and the jaws. One chip here tilts the bore. Same snug pull, tap down, both parallels tight.
5.  Sweep the 1.2 bore, every part, both vises. Blake first, then the .0005 Interapid in the spindle. Compare opposite sides: left
against right, front against back, each pair within .0005. Little bumps where the circle changes direction are normal. Put that
center in G54 X Y (left) or G55 X Y (right).
6.  This sweep is the only thing that lines seat B up with seat A (print: .002). The stop only repeats to .003, so it cannot do it.
Never skip it.
What to check, side B (before coat)
Feature
Should read NOW
Print, after coat
If it is off
Thickness, side A to
side B
1.498 (1.495 to 1.501)
1.495 to 1.505
Thick .001: G54/G55 Z down .001
Seat B bore, every part
1.3805 (1.3802 to 1.3808)
1.3780 to 1.3790
Boring head dial
Seat B depth
.4355 (.434 to .4375)
.433 to .438
Shallow .001: H02 down .001
Seat B in line with seat A
Re-sweep the 1.2 bore before unclamping
the first part: opposite sides still within .0005
.002 position
Part moved or sweep was off. Sweep
again before the next one
Wiring channel
.552 wide ±.005, 2.002 long
.600 deep ±.003
.550 ±.010 x 2.000
.600 ±.005
Width: D02
Depth: H02
Channel to edges
C edge to near end 2.599 ±.005
B edge to near wall .324 ±.005
2.600 / .325
Sweep the bore again
10-32 threads, 3
GO runs in 12 turns or more.
NO-GO ALSO GOES IN
2B: GO goes,
NO-GO does not
Nothing to adjust. Check the tap says
GH11
Mounting hole edges
About .312 across the bevel
break .010 to .020
H04

--- page 4 of 4 ---
SS-4417-2 Rev C  DRIVE HOUSING
Setup sheet, Haas VF-2   |   24 pcs, 6061-T651   |   page 4 of 4
Left to right on every tool: left vise G54, then right vise G55. All sizes in inches, BEFORE hard coat unless it says otherwise.
FIRST PARTS, BORING HEAD, THREAD MILL, CLEANUP
1. Practice on blank 17, side A (left vise, BLOCK DELETE ON)
1.  17 is thin. The face mill will cut air and depths measured from its top read about .02 shallow. That is expected. Use it for
diameters and threads only.
2.  Set the boring head to about 1.845. Single block and low rapid until each tool is down at Z.1, then let it run. Watch every tool
the first time.
3.  Thread mill. D11 starts at .0920. The NO-GO should not go in. Take D11 down .0005, restart at T11, try again. When the
NO-GO first goes in (more than 3 turns), take D11 down one more .0005 and stop there. It should end up near .0900. Write
it here: D11 = __________. If it lands outside .0885 to .0915, stop and recheck D11 and D20.
4.  Boring head. The program leaves 1.837. Restart at T13, measure, dial, repeat up to 1.8529. Set the bore gage with the
micrometer. Go up in small steps. Finish with a light one.
2. First good part, side A (left vise, BLOCK DELETE ON)
1.  HOLD. Do not cut a good part until both are signed: Julia okays pocket corners R.20 ________   Olga says growth is
.0010 per surface ________
2.  Back the head off to about 1.851. Run the part. Measure the seat before unclamping, dial up to 1.8529, restart at T13.
3.  Check everything in the side A list. Fix offsets. Then BLOCK DELETE OFF and run the rest in pairs. With an odd one left
over, BLOCK DELETE ON again.
3. Change over to side B, after the last side A
1.  Reset the boring head: about 1.373 to start. Blank 17 goes in side B up, left vise, BLOCK DELETE ON, swept in. The
program leaves 1.3646. Work up to 1.3805 by restarting at T13.
2.  First good part: back off to about 1.379, run, measure, dial to 1.3805, restart at T13. Check the side B list, then run pairs.
How often to check
Bearing seats: every part, both sides. Everything else: the first part from each vise, then one part every third cycle, and again
after any tool or offset change. Let a part cool to the touch before you trust a bore reading.
If something looks wrong
You see
Do this
Boring head moved, bumped or chipped
insert
Stop. Set the head small again (1.845 side A, 1.373 side B), put one part in the left vise,
BLOCK DELETE ON, and work up to size by restarting at T13.
Seat over 1.8532 or 1.3808
Set the part aside and tell Julia. Do not send it: coating cannot be stripped and redone
without losing size.
Restarting in the middle
Every T line is a safe place to start. After T3, T11 or T13, check for chips before you start.
No feed, alarm, or the tool is not where this
sheet says
Reset, Z home, recheck G54/G55 Z and that tool's H. The program itself should not need
changing.
Before the parts go on the coating truck, Friday March 27
1.  The program breaks the edges on both faces. By hand: the 4 upright corners (about .015), where the .281 holes come out at
the bottom of the counterbore, and any burr in the channel or threads.
2.  Groove edges: do not file. The program already breaks them .003 and the limit is .005. Nothing scratchy on the groove floor.
3.  Wash out every hole. No chips, layout dye, tape or marker. Count 24. Blank 17 and any spare stay home.
4.  When they come back: GO goes and NO-GO does not, the bearings slip in without shake, a .250 pin fits the dowel holes, and
an SM-210 drops in the pocket.
First part side A OK: ____________________ Date: __________
First part side B OK: ____________________ Date: __________
```
