# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 20588\_SetupSheet\_LastJob.pdf

[Open the file](inputs/20588_SetupSheet_LastJob.pdf) · PDF, 79 KB

```
--- page 1 of 2 ---
Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET
Form SS-1 Rev 5
Part no. / rev
20588 Rev B
Part name
Slide block, beater
Job no. / qty
26-0087 / 40 pcs
Material
Black acetal
Operation
OP10 - top side, only op
Machine
Haas VF-2
Program no.
O07148
File name
20588_OP10_O07148.nc
Size going in
1.250 x 3.000 x 4.000, sides finished
Est. cycle
1:35
Prepared by / date
H. Hall  15-Dec-25
OK by
C. Jenkins  15-Dec-25
WORKHOLDING
Vise / jaws
Vise 1, hard jaws 1.735
Parallels
.875 (Z0 comes out 2.125 up)
Work stop
Left end, on 3.000 side, rod below jaw top
Grip on part
.860 on finished 3.000 width
Jaw top at Z
-.390
-.250 (keyway, T9) / .140 clear
How part sits
Either face up, 4.000 length along the jaws, one end against the stop. Blank is square and the same all round until the keyway goes in.
PART ZERO
Work offset
G54
Distance
X0 is
Left end of part
0.000
from stop
Y0 is
Rear edge of part, at fixed jaw
0.000
from fixed jaw
Z0 is
Top of part
2.125
above vise bed
SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero)
SEQUENCE
Tool
What it does
Deepest Z
Comp
T3
Spot 2X 1/4-20, leaves .28 chamfer
-.140
-
T4
Drill 2X #7, peck
-.900
-
T5
Tap 2X 1/4-20, rigid
-.700
-
T9
Keyway .500 wide x .250 deep, rough down center then both walls
-.250
D9
T6
Break outside edges .020
-.120
-
CHECK AT THE MACHINE
Feature
Print size
Gage
Adjust with
Keyway width
.500 +.003 / -.000
Gage blocks
D9 wear
2X 1/4-20 UNC-2B
.60 min full thread
Plug 1/4-20
T5 (H5 for depth)
Thickness
1.250 (bought to size)
OD mic
Not cut, check blanks
NOTES TO SETUP
Lowest cut outside part / 
clearance to jaws
1. First piece: D9 wear at +.0050, cut, measure keyway, bring wear in. It opens up the keyway by whatever you take out.
2. 25 ft-lb on the vise. Acetal squeezes; keyway will read tight in the vise and open when you let go. Measure it out of the vise.
3. Use air, no coolant in the tapped holes before gaging.

--- page 2 of 2 ---
Sugar Creek Textile Machine Works, Inc. - CUTTER LIST
Form CL-1 Rev 5
Part no. / rev
20588 Rev B
Job no. / qty
26-0087 / 40
Machine
Haas VF-2
Programs
O07148
Prepared by / date
H. Hall 15-Dec-25
OK by
C. Jenkins 15-Dec-25
T
H
D
Used in op
Cutter
Dia
Fl
LOC / flute
Crib no.
Bin
Holder
Stickout set
Deepest Z
RPM
Feed IPM
Remarks
T3
H3
-
10
Spot drill 3/8 x 90 deg, cobalt
.375
2
.750
SD-0375
A3-2
ER32
1.250
-.140
.240
3000
12
Standing
T4
H4
-
10
Drill #7, jobber
.201
2
2.4375
DJ-007
B1-6
ER16 ext.
2.500
-.900
1.000
4500
27
Standing
T5
H5
-
10
Tap 1/4-20 spiral flute, H3, bott.
.250
3
1.000
TP-2520SF
C1-3
ER32 w/ tap collet
1.375
-.700
.800
800
40
Standing
Rigid tap
T9
H9
D9
10
End mill 3/8, 3FL carbide ZrN
.375
3
1.000
EM-0375S
A1-5
ER32
1.125
-.250
.350
8000
60 / 45
Standing
D9 geometry 0, wear +.0050 to start
T6
H6
-
10
Chamfer mill 1/2 x 90 deg
.500
4
.250
CM-0500
A3-1
ER32
1.250
-.120
.220
6000
40
Standing
Pull before loading
Nothing. All standing tools, T11-T20 not used.
Needs (Z 
+ .100)
Standing / 
Load
```

## 20716\_OP10\_O07161.nc

[Open the file](inputs/20716_OP10_O07161.nc) · machine code (G-code), 5 KB

```
%
O07161 (20716 REV C OP10 FRONT SIDE)
(HOUSING, GUIDE ROLL BEARING - DRIVE SIDE)
(POSTED 09-JAN-26  H.HALL  HAAS VF-2)
(VERIFIED 09-JAN-26)
(6061-T651)
(Z0 = FINISHED FRONT FACE, STOCK TOP AT Z+.100)
(VISE 1  G54)
(EST CYCLE 7:55)

G00 G17 G20 G40 G49 G80 G90 G98
G91 G28 Z0.
G90

N1 (T1 2.500 FACE MILL)
T1 M06
G00 G90 G54 X-1.7 Y-.8 S3000 M03
G43 H01 Z1. M08
G00 Z.11
G01 Z.01 F30.
X6.7 F60.
G00 Y-2.7
G01 X-1.7
G00 Z.5
X-1.7 Y-.8
G00 Z.1
G01 Z0. F30.
X6.7 F45.
G00 Y-2.7
G01 X-1.7
G00 Z1.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N2 (T2 1/2 3FL EM - ROUGH)
T2 M06
G00 G90 G54 X-.865 Y-2.05 S7600 M03
G43 H02 Z1. M08
G00 X-.865 Y-2.05
Z.1
G01 Z-.4 F60.
G01 X-.565 F90.
G03 X-.265 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.265 I.515 J0.
G01 X4.75
G02 X5.265 Y-.25 I0. J-.515
G01 Y-3.25
G02 X4.75 Y-3.765 I-.515 J0.
G01 X.25
G02 X-.265 Y-3.25 I0. J.515
G01 Y-1.75
G03 X-.565 Y-1.45 I-.3 J0.
G01 X-.865
G00 Z.1
G00 X-.865 Y-2.05
Z.1
G01 Z-.8 F60.
G01 X-.565 F90.
G03 X-.265 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.265 I.515 J0.
G01 X4.75
G02 X5.265 Y-.25 I0. J-.515
G01 Y-3.25
G02 X4.75 Y-3.765 I-.515 J0.
G01 X.25
G02 X-.265 Y-3.25 I0. J.515
G01 Y-1.75
G03 X-.565 Y-1.45 I-.3 J0.
G01 X-.865
G00 Z.1
G00 X-.865 Y-2.05
Z.1
G01 Z-1.18 F60.
G01 X-.565 F90.
G03 X-.265 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.265 I.515 J0.
G01 X4.75
G02 X5.265 Y-.25 I0. J-.515
G01 Y-3.25
G02 X4.75 Y-3.765 I-.515 J0.
G01 X.25
G02 X-.265 Y-3.25 I0. J.515
G01 Y-1.75
G03 X-.565 Y-1.45 I-.3 J0.
G01 X-.865
G00 Z.1
(ROUGH BEARING BORE)
G00 X1.99 Y-1.75
Z.07
G01 Z.02 F20.
G03 I-.24 J0. Z-.075 F50.
G03 I-.24 J0. Z-.17
G03 I-.24 J0. Z-.265
G03 I-.24 J0. Z-.36
G03 I-.24 J0. Z-.455
G03 I-.24 J0. Z-.55
G03 I-.24 J0.
G01 X1.97
G00 Z.2
G00 X2.41 Y-1.75
Z.07
G01 Z.02 F20.
G03 I-.66 J0. Z-.17 F70.
G03 I-.66 J0. Z-.36
G03 I-.66 J0. Z-.55
G03 I-.66 J0.
G01 X2.39
G00 Z.2
(C-BORE 2X .656)
G00 X4.328 Y-.625
Z.07
G01 Z.02 F20.
G03 I-.078 J0. Z-.0256 F25.
G03 I-.078 J0. Z-.0711
G03 I-.078 J0. Z-.1167
G03 I-.078 J0. Z-.1622
G03 I-.078 J0. Z-.2078
G03 I-.078 J0. Z-.2533
G03 I-.078 J0. Z-.2989
G03 I-.078 J0. Z-.3444
G03 I-.078 J0. Z-.39
G03 I-.078 J0.
G01 X4.308
G00 Z.2
G00 X4.328 Y-2.75
Z.07
G01 Z.02 F20.
G03 I-.078 J0. Z-.0256 F25.
G03 I-.078 J0. Z-.0711
G03 I-.078 J0. Z-.1167
G03 I-.078 J0. Z-.1622
G03 I-.078 J0. Z-.2078
G03 I-.078 J0. Z-.2533
G03 I-.078 J0. Z-.2989
G03 I-.078 J0. Z-.3444
G03 I-.078 J0. Z-.39
G03 I-.078 J0.
G01 X4.308
G00 Z.2
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N3 (T3 3/8 X 90 SPOT DRILL)
T3 M06
G00 G90 G54 X.8661 Y-.8661 S3000 M03
G43 H03 Z1. M08
G00 Z.2
G98 G81 Z-.14 R.1 F12.
X2.6339 Y-.8661
X2.6339 Y-2.6339
X.8661 Y-2.6339
X4.25 Y-2.75 Z-.54 R-.29
Y-.625
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N4 (T4 #7 .201 JOBBER DRILL)
T4 M06
G00 G90 G54 X.8661 Y-.8661 S4500 M03
G43 H04 Z1. M08
G00 Z.2
G98 G83 Z-.75 R.1 Q.2 F27.
X2.6339 Y-.8661
X2.6339 Y-2.6339
X.8661 Y-2.6339
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N5 (T5 1/4-20 SPIRAL FLUTE TAP)
T5 M06
G00 G90 G54 X.8661 Y-.8661 S800 M03
G43 H05 Z1. M08
G00 Z.2
G98 G84 Z-.6 R.2 F40.
X2.6339 Y-.8661
X2.6339 Y-2.6339
X.8661 Y-2.6339
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N11 (T11 13/32 STUB DRILL)
T11 M06
G00 G90 G54 X4.25 Y-2.75 S2800 M03
G43 H11 Z1. M08
G00 Z.2
G98 G83 Z-1.63 R-.29 Q.25 F22.
Y-.625
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N12 (T12 1/2 3FL EM 2.0 LOC - FINISH)
T12 M06
G00 G90 G54 X1.75 Y-1.75 S6500 M03
G43 H12 Z1. M08
(1.500 THRU BORE)
G00 X1.99 Y-1.75
Z-.48
G01 Z-.53 F20.
G03 I-.24 J0. Z-.63 F40.
G03 I-.24 J0. Z-.73
G03 I-.24 J0. Z-.83
G03 I-.24 J0. Z-.93
G03 I-.24 J0. Z-1.03
G03 I-.24 J0. Z-1.13
G03 I-.24 J0. Z-1.23
G03 I-.24 J0. Z-1.33
G03 I-.24 J0. Z-1.43
G03 I-.24 J0. Z-1.53
G03 I-.24 J0.
G01 X1.97
G00 Z-.5
G00 X2.235 Y-1.75
Z-.48
G01 Z-.53 F20.
G03 I-.485 J0. Z-.655 F50.
G03 I-.485 J0. Z-.78
G03 I-.485 J0. Z-.905
G03 I-.485 J0. Z-1.03
G03 I-.485 J0. Z-1.155
G03 I-.485 J0. Z-1.28
G03 I-.485 J0. Z-1.405
G03 I-.485 J0. Z-1.53
G03 I-.485 J0.
G01 X2.215
G01 X1.75 Y-1.75
G01 G41 D12 X2. Y-2. F40.
G03 X2.25 Y-1.75 I0. J.25
G03 I-.5 J0.
G03 X2. Y-1.5 I-.25 J0.
G01 G40 X1.75 Y-1.75
G00 Z-.5
(BEARING SEAT .560)
G01 Z-.56 F20.
X2.415 F40.
G03 I-.665 J0.
G01 X2.35
G00 Z.2
(FINISH OUTSIDE)
G00 X-.85 Y-2.05
Z.1
G01 Z-1.18 F60.
G01 G41 D12 X-.55 F45.
G03 X-.25 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.25 I.5 J0.
G01 X4.75
G02 X5.25 Y-.25 I0. J-.5
G01 Y-3.25
G02 X4.75 Y-3.75 I-.5 J0.
G01 X.25
G02 X-.25 Y-3.25 I0. J.5
G01 Y-1.75
G03 X-.55 Y-1.45 I-.3 J0.
G01 G40 X-.85
G00 Z.1
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N13 (T13 BORING HEAD 1.8504 BRG BORE)
T13 M06
G00 G90 G54 X1.75 Y-1.75 S1000 M03
G43 H13 Z1. M08
G00 Z.2
G98 G76 Z-.557 R.1 Q.01 F3.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N6 (T6 1/2 X 90 CHAMFER MILL)
T6 M06
G00 G90 G54 X-.7 Y-2.05 S6000 M03
G43 H06 Z1. M08
G00 X-.7 Y-2.05
Z.1
G01 Z-.12 F60.
G01 X-.4 F40.
G03 X-.1 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.1 I.35 J0.
G01 X4.75
G02 X5.1 Y-.25 I0. J-.35
G01 Y-3.25
G02 X4.75 Y-3.6 I-.35 J0.
G01 X.25
G02 X-.1 Y-3.25 I0. J.35
G01 Y-1.75
G03 X-.4 Y-1.45 I-.3 J0.
G01 X-.7
G00 Z.1
G00 X1.75 Y-1.75
G01 Z-.12 F30.
X2.5752 F40.
G03 I-.8252 J0.
G01 X2.5
G00 Z1.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

G91 G28 Y0.
G90
M30
%
```

## 20716\_OP20\_O07162.nc

[Open the file](inputs/20716_OP20_O07162.nc) · machine code (G-code), 2 KB

```
%
O07162 (20716 REV C OP20 BACK SIDE)
(HOUSING, GUIDE ROLL BEARING - DRIVE SIDE)
(POSTED 09-JAN-26  H.HALL  HAAS VF-2)
(VERIFIED 09-JAN-26)
(6061-T651)
(Z0 = FINISHED BACK FACE, STOCK TOP AT Z+.150)
(VISE 2  G55)
(EST CYCLE 3:50)

G00 G17 G20 G40 G49 G80 G90 G98
G91 G28 Z0.
G90

N1 (T1 2.500 FACE MILL)
T1 M06
G00 G90 G55 X-1.7 Y-.8 S3000 M03
G43 H01 Z1. M08
G00 Z.175
G01 Z.075 F30.
X6.7 F60.
G00 Y-2.7
G01 X-1.7
G00 Z.5
X-1.7 Y-.8
G00 Z.11
G01 Z.01 F30.
X6.7 F60.
G00 Y-2.7
G01 X-1.7
G00 Z.5
X-1.7 Y-.8
G00 Z.1
G01 Z0. F30.
X6.7 F45.
G00 Y-2.7
G01 X-1.7
G00 Z1.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N2 (T2 1/2 3FL EM - ROUGH)
T2 M06
G00 G90 G55 X-.865 Y-2.05 S7600 M03
G43 H02 Z1. M08
G00 X-.865 Y-2.05
Z.1
G01 Z-.33 F60.
G01 X-.565 F90.
G03 X-.265 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.265 I.515 J0.
G01 X4.75
G02 X5.265 Y-.25 I0. J-.515
G01 Y-3.25
G02 X4.75 Y-3.765 I-.515 J0.
G01 X.25
G02 X-.265 Y-3.25 I0. J.515
G01 Y-1.75
G03 X-.565 Y-1.45 I-.3 J0.
G01 X-.865
G00 Z.1
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N12 (T12 1/2 3FL EM 2.0 LOC - FINISH)
T12 M06
G00 G90 G55 X-.85 Y-2.05 S6500 M03
G43 H12 Z1. M08
G00 X-.85 Y-2.05
Z.1
G01 Z-.34 F60.
G01 G41 D12 X-.55 F45.
G03 X-.25 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.25 I.5 J0.
G01 X4.75
G02 X5.25 Y-.25 I0. J-.5
G01 Y-3.25
G02 X4.75 Y-3.75 I-.5 J0.
G01 X.25
G02 X-.25 Y-3.25 I0. J.5
G01 Y-1.75
G03 X-.55 Y-1.45 I-.3 J0.
G01 G40 X-.85
G00 Z.1
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N9 (T9 3/8 3FL EM - KEYWAY)
T9 M06
G00 G90 G55 X3.375 Y-3.8 S8000 M03
G43 H09 Z1. M08
G00 Z.1
G01 Z-.178 F40.
Y.3 F60.
G00 Z.1
Y-3.8
G01 Z-.188 F40.
G41 D09 X3.4375 F45.
Y.3
X3.3125
Y-3.8
G40 X3.375
G00 Z1.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N6 (T6 1/2 X 90 CHAMFER MILL)
T6 M06
G00 G90 G55 X-.7 Y-2.05 S6000 M03
G43 H06 Z1. M08
G00 X-.7 Y-2.05
Z.1
G01 Z-.12 F60.
G01 X-.4 F40.
G03 X-.1 Y-1.75 I0. J.3
G01 Y-.25
G02 X.25 Y.1 I.35 J0.
G01 X4.75
G02 X5.1 Y-.25 I0. J-.35
G01 Y-3.25
G02 X4.75 Y-3.6 I-.35 J0.
G01 X.25
G02 X-.1 Y-3.25 I0. J.35
G01 Y-1.75
G03 X-.4 Y-1.45 I-.3 J0.
G01 X-.7
G00 Z.1
G00 X1.75 Y-1.75
G01 Z-.12 F30.
X2.4 F40.
G03 I-.65 J0.
G01 X2.38
G00 Z.1
G00 X4.25 Y-.75
G01 Z-.12 F30.
X4.3531 F40.
G03 I-.1031 J0.
G01 X4.3331
G00 Z.1
G00 X4.25 Y-2.875
G01 Z-.12 F30.
X4.3531 F40.
G03 I-.1031 J0.
G01 X4.3331
G00 Z.1
G80 G40
M09
G91 G28 Z0. M05
G90
M01

G91 G28 Y0.
G90
M30
%
```

## 20716\_OP30\_O07163.nc

[Open the file](inputs/20716_OP30_O07163.nc) · machine code (G-code), 1 KB

```
%
O07163 (20716 REV C OP30 TOP EDGE - LUBE AND JACKSCREW)
(HOUSING, GUIDE ROLL BEARING - DRIVE SIDE)
(POSTED 09-JAN-26  H.HALL  HAAS VF-2)
(VERIFIED 09-JAN-26)
(6061-T651)
(Z0 = TOP EDGE OF PART)
(VISE 1  G56)
(EST CYCLE 1:50)

G00 G17 G20 G40 G49 G80 G90 G98
G91 G28 Z0.
G90

N3 (T3 3/8 X 90 SPOT DRILL)
T3 M06
G00 G90 G56 X1.75 Y-.75 S3000 M03
G43 H03 Z1. M08
G00 Z.2
G98 G81 Z-.21 R.1 F12.
X3.375
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N7 (T7 5/16 STUB DRILL)
T7 M06
G00 G90 G56 X3.375 Y-.75 S3600 M03
G43 H07 Z1. M08
G00 Z.2
G98 G83 Z-1. R.1 Q.25 F25.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N15 (T15 11/32 STUB DRILL)
T15 M06
G00 G90 G56 X1.75 Y-.75 S3300 M03
G43 H15 Z1. M08
G00 Z.2
G98 G83 Z-.6 R.1 Q.25 F23.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N14 (T14 1/8 JOBBER DRILL - THRU TO BORE)
T14 M06
G00 G90 G56 X1.75 Y-.75 S6000 M03
G43 H14 Z1. M08
G00 Z.2
G98 G83 Z-1.07 R-.5 Q.1 F18.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N8 (T8 3/8-16 SPIRAL FLUTE TAP)
T8 M06
G00 G90 G56 X3.375 Y-.75 S640 M03
G43 H08 Z1. M08
G00 Z.2
G98 G84 Z-.85 R.2 F40.
G80 G40
M09
G91 G28 Z0. M05
G90
M01

N16 (T16 1/8-27 NPT TAP)
T16 M06
G00 G90 G56 X1.75 Y-.75 S300 M03
G43 H16 Z1. M08
G00 Z.2
G98 G84 Z-.47 R.2 F11.111
G80 G40
M09
G91 G28 Z0. M05
G90
M01

G91 G28 Y0.
G90
M30
%
```

## 20716\_RevC\_Housing.pdf

[Open the file](inputs/20716_RevC_Housing.pdf) · PDF, 42 KB

```
A
A
1.750
4.250
5.000
1.750
3.500
.750
2.875
4X R.25
1.625 ±.003
.500 +.002/-.000
.188 ±.003
1.500
.750
FRONT
BACK
⌀11/32 (.344) ↧.60, 1/8-27 NPT, L1 GAGE FLUSH
⌀.125 THRU TO BORE, SAME CL
⌀.3125 ↧1.00, 3/8-16 UNC-2B ↧.75 MIN FULL THD
ON CL OF KEYWAY
.560 ±.003
1.500
⌀1.8504
+.0010/-.0000
⌀1.500 ±.003
SECTION A-A
FRONT
BACK
4X ⌀.201 (#7) ↧.75, 1/4-20 UNC-2B ↧.50 MIN FULL THD
EQ SP ON ⌀2.500 B.C., 45° TO CL AS SHOWN
2X ⌀.406 THRU
C'BORE ⌀.656 ↧.390
NOTES:
1. MATERIAL: 6061-T651 ALUM PLATE, ASTM B209.
2. BREAK OUTSIDE EDGES, BEARING BORE AND BACK-SIDE
    HOLE EDGES .020 X 45°. DEBURR ALL OTHERS .005-.015.
3. TAPPED HOLES CHAMFERED TO MAJOR DIA +.015/.045.
4. MACHINED SURFACES 125 OR BETTER, BEARING BORE 63.
5. BEARING: 6204 (47 mm OD). BORE SIZE IS FOR A SLIP FIT.
6. KEYWAY RUNS FULL LENGTH OF BACK FACE.
7. NO PLATING OR PAINT.
REV
DESCRIPTION
DATE
BY
A
RELEASED FOR PRODUCTION
14-MAR-22
JA
B
LUBE PORT 1/8-27 NPT, WAS 1/4-28
02-AUG-23
JA
C
KEYWAY .500 +.002/-.000, WAS ±.005; 1.625 ±.003 ADDED
18-NOV-25
JA
SUGAR CREEK TEXTILE MACHINE WORKS, INC.
CHARLOTTE, NC
TITLE
HOUSING, GUIDE ROLL BEARING
DRIVE SIDE
DWG NO.
20716
REV
C
SIZE
B
DRAWN
J. ALVAREZ
CHECKED
C. CHAVEZ
SCALE / SHEET
FULL   1 OF 1
TOLERANCES UNLESS NOTED (INCHES)
.XX ±.010    .XXX ±.005    ANGLES ±1°
3RD ANGLE
```

## SetupSheet\_Form\_R5.xlsx

[Open the file](inputs/SetupSheet_Form_R5.xlsx) · Excel workbook, 12 KB

**Sheet: Setup**

| Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET |   |   |   | Form SS-1 Rev 5 |   |   |
|---|---|---|---|---|---|---|
| Part no. / rev |   |   | Part name |   |   |   |
| Job no. / qty |   |   | Material |   |   |   |
| Operation |   |   | Machine |   |   |   |
| Program no. |   |   | File name |   |   |   |
| Size going in |   |   | Est. cycle |   |   |   |
| Prepared by / date |   |   | OK by |   |   |   |
| WORKHOLDING |   |   |   |   |   |   |
| Vise / jaws |   |   | Parallels |   |   |   |
| Work stop |   |   | Grip on part |   |   |   |
| Jaw top at Z |   |   | Lowest cut outside part / clearance to jaws |   |   |   |
| How part sits |   |   |   |   |   |   |
| PART ZERO |   |   |   |   |   |   |
| Work offset |   |   |   | Distance |   |   |
| X0 is |   |   |   |   |   | from stop |
| Y0 is |   |   |   |   |   | from fixed jaw |
| Z0 is |   |   |   |   |   | above vise bed |
| SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero) |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |
| Tool | What it does |   |   |   | Deepest Z | Comp |
| CHECK AT THE MACHINE |   |   |   |   |   |   |
| Feature |   | Print size |   | Gage | Adjust with |   |
| NOTES TO SETUP |   |   |   |   |   |   |

**Sheet: Cutter List**

| Sugar Creek Textile Machine Works, Inc. - CUTTER LIST |   |   |   |   |   |   |   |   |   |   |   |   |   | Form CL-1 Rev 5 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part no. / rev |   |   |   |   |   | Job no. / qty |   |   |   |   |   | Machine |   |   |   |
| Programs |   |   |   |   |   | Prepared by / date |   |   |   |   |   | OK by |   |   |   |
| T | H | D | Used in op | Cutter | Dia | Fl | LOC / flute | Crib no. | Bin | Holder | Stickout set | Deepest Z | Needs (Z + .100) | RPM | Feed IPM |
| Pull before loading |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fill-In Notes**

| HOW WE FILL THESE OUT  (SS-1 / CL-1 Rev 5, C. Jenkins 8-Sep-25) |   |
|---|---|
| 1 | One Setup page per operation (copy the tab, name it OP10, OP20 ...). One Cutter List for the whole job. Don't print this tab. |
| 2 | Fixed jaw is at the rear (Y+). Work stop is always at the left end of the vise, and stays below the jaw tops. |
| 3 | X0 and Y0: say what they are on the part, then give the distance from the stop face and from the fixed jaw face, with direction (right of stop, toward operator). Zero if they are the same. |
| 4 | Z0: give the height above the vise bed. Setup touches tools off on the bed with the 2.000 block, so that height is exactly what gets keyed into the G54 / G55 / G56 Z. |
| 5 | Grip: at least .350 on saw-cut stock, at least .750 on finished sides. Keep every cut that goes outside the part at least .100 above the jaws. Pick a parallel we own that does both. |
| 6 | Stickout for tools we load: deepest Z below the finished top, plus .100. Never less than the flute length (no chucking on flutes). Round up to the next 1/8. Taps and boring bars: use the figure on the crib list. |
| 7 | Standing tools T1-T10: copy what the carousel sheet says is in there and check it reaches. Don't re-set a standing tool. Job tools go in T11-T20. |
| 8 | H number = T number. Put a D number only on tools the program really comps; dash for the rest. |
| 9 | Comp is posted as WEAR (tool path already has the cutter radius in it). D geometry stays 0.0000. For the first piece put +.0050 in D wear, measure, then bring it in. Setting 40 is DIAMETER on our Haas. |
| 10 | Boring heads: preset .005 under low limit for the first pass, then dial to the middle of the tolerance. Give both numbers. |
| 11 | RPM and feed come from the posted program. If a tool has several feeds, give the main cutting feeds (rough / finish), not the plunge. |
| 12 | Check at the machine: every toleranced size on the print that this op makes (anything with its own tolerance, not title-block), plus overall thickness and every tapped hole. Say which offset or tool moves it. |
| 13 | Notes: load direction, deburr between ops, what to do on the first piece, vise torque, anything that bites. |

## Traveler\_26-0118.pdf

[Open the file](inputs/Traveler_26-0118.pdf) · PDF, 4 KB

```
SHOP TRAVELER
JOB 26-0118
Customer
Crowders Nonwovens LLC, Gastonia NC
Cust. PO
CN-44871
Part / rev
20716 Rev C
Order date
06-Jan-26
Description
Housing, guide roll bearing, drive side
Ship by
Fri 23-Jan-26
Qty ordered
24
Qty to start
25 (1 for setup)
Material
6061-T651 plate, 1.750 thick, cert req'd
Saw-cut blank
1.750 x 3.750 x 5.250
Last run
Rev B, job 24-0392, 12 pcs, old machine
Planner
L. Zhou
Op
Work
center
Description
Program
Setup
hr
Good
Scrap
Init / date
05
SAW
Cut 25 blanks from 1.750 plate, 3.750 x 5.250
+.030/-.000 on sawn sides. Deburr.
0.3
25
0
JM 1/12
10
VF-2
CNC mill front side. Vise 1.
O07161
1.5
20
VF-2
CNC mill back side, keyway. Vise 2. Run 10 and 20
together, both vises loaded.
O07162
0.5
30
VF-2
CNC drill and tap top edge, lube port and jackscrew.
Vise 1 after all of 10/20 is done.
O07163
0.5
40
BENCH
Deburr all, blow out tapped holes and lube port, wash.
50
INSP
First piece after op 10 and after op 20. Final: bearing
bore 100%, rest per sample plan.
60
SHIP
Bag individually, cardboard between layers.
Job notes
1/6 LZ: Customer has one line down waiting on 4 of these. Partial OK, first 4 to ship Tue 1/20 if we can.
1/9 HH: Programs posted and verified, on the VF-2 USB. Setup sheet to follow.
1/12 JM: Blanks cut, on cart by the VF-2. Came in 3.755-3.765 and 5.255-5.270.
```

## VF2\_Tooling\_and\_Crib.xlsx

[Open the file](inputs/VF2_Tooling_and_Crib.xlsx) · Excel workbook, 13 KB

**Sheet: VF-2 Carousel**

| Haas VF-2 (2014, 8100 rpm, 20-pocket) - what is in the carousel as of Mon 12-Jan-26, W. Jimenez |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Pocket | Type | Cutter | Crib no. | Dia | Flutes | LOC / flute | Holder | Stickout set | Remarks |
| 1 | Standing | Face mill 2.500, 45 deg, alum. inserts | FM-250 | 2.5 | 5 |   | CAT40 shell mill, 3/4 pilot | n/a | Insert corners indexed 1/7 |
| 2 | Standing | End mill 1/2, 3FL carbide ZrN | EM-0500S | 0.5 | 3 | 1.25 | CAT40 ER32 | 1.5 | Rougher |
| 3 | Standing | Spot drill 3/8 x 90 deg, cobalt | SD-0375 | 0.375 | 2 | 0.75 | CAT40 ER32 | 1.25 |   |
| 4 | Standing | Drill #7, jobber, HSS bright | DJ-007 | 0.201 | 2 | 2.4375 | CAT40 ER16 ext. | 2.5 |   |
| 5 | Standing | Tap 1/4-20 spiral flute, H3, bottoming | TP-2520SF | 0.25 | 3 | 1 | CAT40 ER32 w/ tap collet | 1.375 | Rigid tap |
| 6 | Standing | Chamfer mill 1/2 x 90 deg, carbide | CM-0500 | 0.5 | 4 | 0.25 | CAT40 ER32 | 1.25 | Sharp point |
| 7 | Standing | Drill 5/16, stub, HSS bright | DS-0312 | 0.3125 | 2 | 1.5625 | CAT40 ER32 | 1.625 | 3/8-16 tap drill |
| 8 | Standing | Tap 3/8-16 spiral flute, H3, bottoming | TP-3716SF | 0.375 | 3 | 1.25 | CAT40 ER32 w/ tap collet | 1.75 | Rigid tap |
| 9 | Standing | End mill 3/8, 3FL carbide ZrN | EM-0375S | 0.375 | 3 | 1 | CAT40 ER32 | 1.125 | Finisher, keep for slots |
| 10 | Standing | End mill 1/4, 3FL carbide ZrN | EM-0250S | 0.25 | 3 | 0.75 | CAT40 ER16 ext. | 0.875 |   |
| 11 | Job | End mill 3/4, 3FL rougher | EM-0750R | 0.75 | 3 | 1.5 | CAT40 end mill holder 3/4 | 1.75 | Left from job 26-0104, done |
| 12 | Job | Drill 5/8, jobber | DJ-0625 | 0.625 | 2 | 4.875 | CAT40 drill chuck | 5 | Left from job 26-0104, done |
| 13 | Empty |   |   |   |   |   |   |   |   |
| 14 | Job | End mill 1/4 ball, 2FL | EB-0250 | 0.25 | 2 | 0.75 | CAT40 ER16 ext. | 1 | Left from job 26-0109, done |
| 15 | Empty |   |   |   |   |   |   |   |   |
| 16 | Empty |   |   |   |   |   |   |   |   |
| 17 | Empty |   |   |   |   |   |   |   |   |
| 18 | Empty |   |   |   |   |   |   |   |   |
| 19 | Empty |   |   |   |   |   |   |   |   |
| 20 | Empty |   |   |   |   |   |   |   |   |

**Sheet: Crib Cutters**

| Tool crib - cutters on the shelf, counted 9-Jan-26, W. Jimenez |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Crib no. | Description | Dia | Flutes | LOC / flute | OAL | Bin | Qty | Remarks |
| EM-0250S | End mill 1/4, 3FL carbide ZrN | 0.25 | 3 | 0.75 | 2.5 | A1-2 | 4 |   |
| EB-0250 | End mill 1/4 ball, 2FL carbide | 0.25 | 2 | 0.75 | 2.5 | A1-3 | 2 |   |
| EM-0375S | End mill 3/8, 3FL carbide ZrN | 0.375 | 3 | 1 | 2.5 | A1-5 | 3 |   |
| EM-0375L | End mill 3/8, 3FL carbide ZrN, long | 0.375 | 3 | 1.5 | 3.5 | A1-6 | 1 |   |
| EM-0500S | End mill 1/2, 3FL carbide ZrN | 0.5 | 3 | 1.25 | 3 | A2-1 | 5 |   |
| EM-0500L | End mill 1/2, 3FL carbide ZrN, long | 0.5 | 3 | 2 | 4 | A2-2 | 2 | Finish only |
| EM-0500X | End mill 1/2, 4FL carbide AlTiN | 0.5 | 4 | 1.25 | 3 | A2-3 | 3 | Steel / ductile |
| EM-0750R | End mill 3/4, 3FL rougher | 0.75 | 3 | 1.5 | 4 | A2-6 | 1 |   |
| CM-0500 | Chamfer mill 1/2 x 90 deg, carbide | 0.5 | 4 | 0.25 | 2.5 | A3-1 | 2 |   |
| SD-0375 | Spot drill 3/8 x 90 deg, cobalt | 0.375 | 2 | 0.75 | 2.5 | A3-2 | 3 |   |
| FM-250 | Face mill 2.500, 45 deg | 2.5 | 5 |   |   | A3-5 | 1 | On arbor, T1 |
| DJ-036 | Drill #36, jobber | 0.1065 | 2 | 1.4375 | 2.5 | B1-1 | 6 |   |
| DS-0125 | Drill 1/8, stub | 0.125 | 2 | 0.875 | 1.875 | B1-2 | 5 |   |
| DJ-0125 | Drill 1/8, jobber | 0.125 | 2 | 1.625 | 2.75 | B1-3 | 9 |   |
| DJ-007 | Drill #7, jobber | 0.201 | 2 | 2.4375 | 3.625 | B1-6 | 7 |   |
| DJ-F | Drill F, jobber | 0.257 | 2 | 2.875 | 4.125 | B2-1 | 4 |   |
| DS-0312 | Drill 5/16, stub | 0.3125 | 2 | 1.5625 | 2.8125 | B2-3 | 4 |   |
| DJ-0312 | Drill 5/16, jobber | 0.3125 | 2 | 3.1875 | 4.5 | B2-4 | 3 |   |
| DS-0344 | Drill 11/32, stub | 0.3438 | 2 | 1.6875 | 3 | B2-5 | 3 |   |
| DJ-0344 | Drill 11/32, jobber | 0.3438 | 2 | 3.4375 | 4.75 | B2-6 | 2 |   |
| DS-0406 | Drill 13/32, stub | 0.4062 | 2 | 1.9375 | 3.25 | B3-1 | 3 |   |
| DJ-0406 | Drill 13/32, jobber | 0.4062 | 2 | 3.875 | 5.25 | B3-2 | 2 |   |
| DJ-0531 | Drill 17/32, jobber, 1/2 shk | 0.5312 | 2 | 4.75 | 6 | B3-4 | 2 |   |
| DJ-0625 | Drill 5/8, jobber, 1/2 shk | 0.625 | 2 | 4.875 | 6.25 | B3-5 | 1 |   |
| TP-0632 | Tap 6-32 spiral flute, H3 | 0.138 | 3 | 0.6875 | 2 | C1-1 | 4 | Sets at .875 out |
| TP-2520SF | Tap 1/4-20 spiral flute, H3, bottoming | 0.25 | 3 | 1 | 2.5 | C1-3 | 6 | Sets at 1.375 out |
| TP-2528SF | Tap 1/4-28 spiral flute, H3, bottoming | 0.25 | 3 | 1 | 2.5 | C1-4 | 2 | Sets at 1.375 out |
| TP-3716SF | Tap 3/8-16 spiral flute, H3, bottoming | 0.375 | 3 | 1.25 | 2.9375 | C1-6 | 3 | Sets at 1.750 out |
| TP-N125 | Tap 1/8-27 NPT, 4FL | 0.4375 | 4 | 0.75 | 2.125 | C2-1 | 2 | 7/16 shank. Sets at 1.375 out |
| TP-N250 | Tap 1/4-18 NPT, 4FL | 0.5625 | 4 | 1.0625 | 2.4375 | C2-2 | 1 | Sets at 1.500 out |
| BH-2 | Boring head, 2 in. body, 3/4 carbide-tipped bar, range 1.500-2.250 | 1.5-2.25 | 1 |   |   | D1 | 1 | Stored on its own CAT40 arbor. Bar is 2.500 out. Dial = .001 on dia. Load with insert pointing X+ at M19; Setting 27 at X- so G76 backs off the wall |
| BH-3 | Boring head, 3 in. body, 1 in. bar, range 2.250-3.500 | 2.25-3.5 | 1 |   |   | D1 | 1 | Own arbor. Bar is 3.500 out. Dial = .001 on dia |

**Sheet: Holders**

| CAT40 holders not in the carousel, 12-Jan-26 |   |   |   |
|---|---|---|---|
| Holder | Takes | Free | Remarks |
| CAT40 ER32 | 3/32 to 3/4 shank | 6 | Full set of collets |
| CAT40 ER16 ext. | 1/32 to 3/8 shank | 3 | Slim nose |
| ER32 tap collets | 1/4-20, 3/8-16, 1/2-13, 1/8 NPT, 1/4 NPT | 1 ea | Go in an ER32 holder, rigid tap only |
| CAT40 end mill holder 1/2 | 1/2 shank | 2 | Weldon flat needed. Our 1/2 ZrN cutters are plain shank |
| CAT40 end mill holder 3/4 | 3/4 shank | 1 |   |
| CAT40 drill chuck | 0 to 1/2 shank | 2 | Not for anything under 1/4 |

**Sheet: Workholding**

| VF-2 workholding that lives at the machine |   |   |   |
|---|---|---|---|
| Item | Size | Qty | Remarks |
| Vise 1 (left) | 6 in. jaws, 8.8 in. max opening | 1 | Stays on table, dialed in. Hard ground jaws, jaw top is 1.735 above vise bed |
| Vise 2 (right) | 6 in. jaws, 8.8 in. max opening | 1 | Matched pair with Vise 1, beds within .0005. Same jaws, 1.735. 14 in. center to center from Vise 1 |
| Parallels, matched pairs | 1/8 thick x 6 long | 1 pr ea | Heights .500  .625  .750  .875  1.000  1.125  1.250  1.375  1.500  1.625 |
| Work stop | Clamps to left end of vise body | 2 | One per vise. 3/8 rod, height adjusts |
| Setting block | 2.000 | 1 | For touching tools off on the vise bed |
| Torque wrench | 3/8 to 100 ft-lb | 1 | 60 ft-lb on saw-cut aluminum, 35 ft-lb on finished sides |

**Sheet: Gages**

| Gages at the VF-2 bench |   |   |   |
|---|---|---|---|
| Gage | Range | Reads | Remarks |
| Dial caliper | 0-6 in. | .001 |   |
| OD mic | 1-2 in. | .0001 |   |
| Dial bore gage | 1.4-2.4 in. | .0001 | Ring set 1.8504 in gage drawer |
| Depth mic | 0-4 in. | .001 |   |
| Gage blocks, 81 pc | .050-4.000 | - | Keyways: .500 go, .502 no-go stacks |
| Pin gages, minus | .061-.500 | .001 |   |
| Thread plug 1/4-20 2B | go / no-go | - |   |
| Thread plug 3/8-16 2B | go / no-go | - |   |
| NPT L1 plug 1/8-27 | L1 | - | Flush to notch, +/- 1 turn |
| Height gage on plate | 0-12 in. | .001 | Plate is next to the deburr bench |
