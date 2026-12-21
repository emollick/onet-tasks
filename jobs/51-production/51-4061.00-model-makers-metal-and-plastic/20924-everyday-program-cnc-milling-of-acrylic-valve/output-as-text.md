# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS26-0187\_setup\_sheet.xlsx

[Open the file](output/MS26-0187_setup_sheet.xlsx) · Excel workbook, 14 KB

**Sheet: SETUP 1**

| FOURCHE VALLEY FOODSERVICE EQUIPMENT  -  MODEL SHOP |   |   |   |   |   | SETUP SHEET   Form MS-14 (01/24) |   |   |
|---|---|---|---|---|---|---|---|---|
| Job no. | MS26-0187 |   | Machine |   | Haas VF-2, asset MS-114 |   |   |   |
| Customer / PO | Cache River Chicken Co. / 61844 |   | Program no. and file |   | O26187, file O26187.nc |   |   |   |
| Part no. / rev | CR-2207-01 rev B |   | Operation |   | Op 20. Setup 1 of 2. Top side complete, outside profile |   |   |   |
| Material and blank | Cast acrylic, clear, annealed. 5.75 x 3.75. No. 1 is 1.232 thick, no. 2 is 1.236. Rack C4. |   | Programmer / date |   | Malia Herrera / 05/12/26 |   |   |   |
| Est. cycle time | About 20 min a part plus checks (calculated) |   | Qty |   | 2 (1 and a spare) |   |   |   |
| Workholding (vise, parallels, jaw grip, part stop) |   | Kurt DX6, hard jaws 1.735 high, fixed jaw to the rear. 1-1/2 parallels, one against each jaw. Jaws grip the bottom .235 of the blank, which is extra stock. Jaw top is at Z-.977. Lowest end mill cut is Z-.930, so .047 clear. Do not use 1-3/8 parallels: the jaws would stand at Z-.852 and T2 would hit … |   |   |   |   |   |   |
| Work offset and zero (X, Y, Z, how picked up) |   | G54. X0 Y0 is the lower left corner of the FINISHED part, .125 in from the left end and .125 in from the front edge of the blank. Stop face is X-.125, fixed jaw face is Y3.625.<br>Z0 is the finished seal face, 1.212 above the top of the parallels. Pick up with the probe on seated blank no. 1: its … |   |   |   |   |   |   |
| How the part sits (which face up, which edge to fixed jaw and stop) |   | Seal face up (either face of the blank). Take the paper off both faces. 5.75 runs along X. One long sawn edge to the fixed jaw, one end to the left stop. |   |   |   |   |   |   |
| T / H / D | Tool | Cuts | RPM | Feed IPM | Deepest Z | Min reach | Tool life / chk | Remarks |
| T1 / H01 | Face mill 2.000 | Top face to Z0. Two levels, 3 rows each | 2800 | 45 / 34 | 0 | 0.10<br>(have 2.00) | Inserts clean, no nicks | N100. Takes .020 off no. 1, .024 off no. 2 |
| T7 / H07 | Spot and chamfer 90 deg | Spot H, G, C. Csk 8 screw holes .21 dia | 2000 | 8 | -0.15 | 0.25<br>(have 1.10) | Tip not chipped | N200. Csk is Z-.100 |
| T10 / H10 | Drill 1/8 | Port holes H and G | 2000 | 8 | -0.6 | 0.70<br>(have 1.90) | Lips stoned flat | N300. Ports open into these in setup 2 |
| T8 / H08 | Drill #21 (.159) | 8 tap drill holes, .619 to shoulder | 1800 | 7 | -0.667 | 0.77<br>(have 2.00) | Lips stoned flat | N400. .625 to shoulder is the max |
| T13 / H13 | Tap 10-32 H3 bottoming | 8 holes, rigid | 320 | 10 | -0.585 | 0.69<br>(have 1.10) | No metal in flutes | N500. Dry. .522 full thread |
| T11 / H11 | Drill 23/64 (.3594) | Stem bore C, through the extra stock | 1000 | 5 | -1.35 | 1.45<br>(have 3.10) | Lips stoned flat | N600. Goes .138 below the blank at the tip, clear of parallels and vise |
| T6 / H06 / D06 | End mill .125, 2 fl | Channels F, J finish. Groove K rough and semi-finish | 8000 | 32 / 26 | -0.2 | 0.30<br>(have 0.50) | Nicks, runout .0005 max | N700. STOP: groove .133 x .070. Set D06, H06 wear |
| T6 / H06 / D06 | End mill .125, 2 fl | Groove K finish .140 x .077 | 8000 | 26 | -0.077 | 0.18<br>(have 0.50) |   | N750. Restart here to recut the groove |
| T5 / H05 | End mill .1875, 2 fl | Channel E, pocket D, rough and finish | 8000 | 40 / 32 | -0.35 | 0.45<br>(have 0.70) | Nicks, runout .0005 max | N800. F10 in the pocket corners |
| T4 / H04 / D04 | End mill .250, 2 fl | Valve well B, rough and finish .750 dia | 7500 | 45 / 25 | -0.5 | 0.60<br>(have 0.90) | Nicks, runout .0005 max | N900. Starts in the stem hole. Wear set here carries to O26188 |
| T2 / H02 / D02 | End mill .500, 2 fl | Chamber A, rough and semi-finish | 6000 | 50 / 30 | -0.39 | 0.49<br>(have 1.50) | Nicks, runout .0005 max | N1000. STOP: 1.4916 dia x .390. Set D02, H02 wear |
| T2 / H02 / D02 | End mill .500, 2 fl | Chamber A finish 1.5016 dia x .400 | 6000 | 36 / 30 | -0.4 | 0.50<br>(have 1.50) |   | N1050. Restart here to recut the chamber |
| T2 / H02 / D02 | End mill .500, 2 fl | Outside profile. 3 rough levels, 1 full depth finish | 6000 | 60 / 45 | -0.93 | 1.03<br>(have 1.50) | No melted chips on flutes | N1100. .047 above the jaws |
| T12 / H12 | Reamer .3755 | Stem bore C, through the extra stock | 500 | 5 | -1.28 | 1.38<br>(have 3.20) | Indicate, .0005 max | N1200. Feeds in, feeds out. Dry |
| T7 / H07 | Spot and chamfer 90 deg | Top edge .020 x 45 | 6000 | 36 | -0.065 | 0.17<br>(have 1.10) |   | N1300. Tool center path, no D. Size it with H07 wear |
| Stops, checks and sizes to take at the machine |   | OPT STOP ON for both parts. Sizes are in inches. Take them before the vise is loosened.<br>1. After N700, groove K: should read .133 wide x .070 deep. If width is off, put the difference in D06 wear (.001 narrow = -.001). If depth is off, put it in H06 wear (.001 shallow = -.001). Then run … |   |   |   |   |   |   |
| Notes to operator |   | New program. Checked by computer simulation, not yet cut. Run graphics, then run part no. 1 single block at 25% rapid until each tool is in the cut.<br>Air only. No flood, no tap oil, no alcohol or solvent wipe. Any of them can craze acrylic. Blow out chips at every stop. If chips start to string … |   |   |   |   |   |   |

**Sheet: SETUP 2**

| FOURCHE VALLEY FOODSERVICE EQUIPMENT  -  MODEL SHOP |   |   |   |   |   | SETUP SHEET   Form MS-14 (01/24) |   |   |
|---|---|---|---|---|---|---|---|---|
| Job no. | MS26-0187 |   | Machine |   | Haas VF-2, asset MS-114 |   |   |   |
| Customer / PO | Cache River Chicken Co. / 61844 |   | Program no. and file |   | O26188, file O26188.nc |   |   |   |
| Part no. / rev | CR-2207-01 rev B |   | Operation |   | Op 30. Setup 2 of 2. Face to .900, back side complete |   |   |   |
| Material and blank | Part from O26187. Finished 5.500 x 3.500 profile, 5.75 x 3.75 extra stock on the back, about 1.212 overall. |   | Programmer / date |   | Malia Herrera / 05/12/26 |   |   |   |
| Est. cycle time | About 9 min a part plus checks (calculated) |   | Qty |   | 2 (1 and a spare) |   |   |   |
| Workholding (vise, parallels, jaw grip, part stop) |   | Kurt DX6, same hard jaws, fixed jaw to the rear. 1-1/8 parallels, one against each jaw. Jaws grip .610 of the finished long edges. Jaw top is at Z-.290. Parallels bear on the outer .125 of the seal face only, clear of the groove and screw holes. Wipe jaws, parallels and seal face clean. Work stop … |   |   |   |   |   |   |
| Work offset and zero (X, Y, Z, how picked up) |   | G55. X0 Y0 is the lower left corner of the finished part as it sits. That corner is X5.500 on the drawing.<br>Pick up X and Y on the reamed stem bore, open at the top through the extra stock (probe or indicator). Bore center is X1.600 Y1.750, so G55 X = bore X minus 1.600, G55 Y = bore Y minus … |   |   |   |   |   |   |
| How the part sits (which face up, which edge to fixed jaw and stop) |   | Back face up, seal face down on the parallels. Turn it end for end about Y: left end goes to the right, the rear long edge (Y3.500) stays at the fixed jaw. Chamber A is now on the right, stem bore on the left. |   |   |   |   |   |   |
| T / H / D | Tool | Cuts | RPM | Feed IPM | Deepest Z | Min reach | Tool life / chk | Remarks |
| T1 / H01 | Face mill 2.000 | Rough off extra stock, 4 levels to Z+.015 | 2800 | 45 | 0.015 | 0.40<br>(have 2.00) | Inserts clean, no nicks | N100. .075 per pass, .100 is the max. The .125 lip comes off in thin strips on the last level. STOP: mic thickness |
| T1 / H01 | Face mill 2.000 | Finish back face to Z0 | 2800 | 34 | 0 | 0.12<br>(have 2.00) |   | N150. Leaves .900 |
| T7 / H07 | Spot and chamfer 90 deg | Spot P1, P2. Back edge .020 x 45 | 2000 / 6000 | 8 / 36 | -0.09 | 0.19<br>(have 1.10) | Tip not chipped | N200. Goes to 6000 rpm for the edge |
| T9 / H09 | Drill #3 (.213) | Ports P1, P2, .355 to shoulder | 1500 | 6 | -0.419 | 0.52<br>(have 2.50) | Lips stoned flat | N300. Breaks into the 1/8 holes. .360 to shoulder is the max |
| T4 / H04 / D04 | End mill .250, 2 fl | Counterbore M .625 x .125. Spotfaces .500 x .030 | 7500 | 25 / 22 | -0.125 | 0.23<br>(have 0.90) | Nicks, runout .0005 max | N400. Keep D04 wear from O26187 |
| T14 / H14 | Tap 1/4-28 H3 bottoming | Ports P1, P2, rigid | 280 | 10 | -0.34 | 0.44<br>(have 1.30) | No metal in flutes | N500. Dry. .269 full thread |
| T15 / H15 | Engraver 60 deg, .010 flat | OUT, IN, CR-2207-01 B | 8000 | 15 | -0.007 | 0.11<br>(have 0.80) | Look at the tip | N600. .007 dp gives a .018 stroke. Over .0087 dp the stroke is too wide |
| Stops, checks and sizes to take at the machine |   | OPT STOP ON for both parts. Take sizes before the vise is loosened.<br>1. Before N100: part flat on both parallels, zero picked up on the stem bore, stop and jaws below the cut.<br>2. After N100, thickness: should read .915. Mic it at the left end, between the parallels. If it is off, correct G55 Z … |   |   |   |   |   |   |
| Notes to operator |   | New program. Checked by computer simulation, not yet cut. Run graphics, then run part no. 1 single block at 25% rapid until each tool is in the cut.<br>Air only. No flood, no tap oil, no alcohol or solvent wipe. Blow out chips at every stop, and before the part goes on the parallels.<br>Do not turn … |   |   |   |   |   |   |

## O26187.nc

[Open the file](output/O26187.nc) · machine code (G-code), 12 KB

```
%
O26187 (CR-2207-01 REV B  SETUP 1 OF 2  TOP SIDE)
(CUSTOMER  CACHE RIVER CHICKEN CO.  PO 61844)
(PART  MANIFOLD BODY, SAUCE VALVE WORKING MODEL)
(DRAWING  CR-2207-01 REV B)
(JOB  MS26-0187   OP 20   QTY 2)
(FILE  O26187.NC)
(PROGRAMMER  MALIA HERRERA   DATE  05/12/26)
(MACHINE  HAAS VF-2  MS-114)
(MATERIAL  CAST ACRYLIC, CLEAR, ANNEALED. PAPER OFF BOTH FACES)
(STOCK  5.75 X 3.75 X 1.232 NO. 1, 1.236 NO. 2)

(WORK ZERO G54)
(X0 Y0  LOWER LEFT CORNER OF FINISHED PART, .125 IN FROM)
(       LEFT END AND FRONT EDGE OF THE BLANK)
(Z0     FINISHED SEAL FACE, 1.212 ABOVE THE TOP OF THE PARALLELS)
(       TOP OF SEATED BLANK NO. 1 IS Z+.020, NO. 2 IS Z+.024)
(SEAL FACE UP. 1-1/2 PARALLELS. JAWS GRIP .235, JAW TOP AT Z-.977)
(LOWEST MILL CUT IS Z-.930, .047 ABOVE THE JAWS)

(TOOLS)
(T1   FACE MILL 2.000              T2   END MILL .500)
(T4   END MILL .250                T5   END MILL .1875)
(T6   END MILL .125                T7   SPOT AND CHAMFER 90 DEG)
(T8   DRILL NO. 21 .159            T10  DRILL 1/8)
(T11  DRILL 23/64                  T12  REAMER .3755)
(T13  TAP 10-32 H3 BOTTOMING)

(AIR ONLY, M83. NO FLOOD, NO TAP OIL. COOLANT CRAZES ACRYLIC)
(OPT STOP ON. SIZES ARE CHECKED AT THE M01 STOPS)
(SETTING 40 DIAMETER. D02 .5000  D04 .2500  D06 .1250  WEAR ZERO)

G00 G17 G20 G40 G49 G80 G90

(T1 FACE MILL 2.000 - FACE TOP TO Z0)
N100 T1 M06
G90 G54 G00 X-1.3 Y3.1 S2800 M03
G43 H01 Z1.0
M83
G00 Z.15
G01 Z.008 F40.0
G01 X6.8 F45.0
G01 Y1.75
G01 X-1.3
G01 Y.4
G01 X6.8
G01 Z.15 F100.0
(FINISH PASS, ALL ROWS CUT X PLUS)
G00 X-1.3 Y3.1
G01 Z0. F40.0
G01 X6.8 F34.0
G01 Z.15 F100.0
G00 X-1.3 Y1.75
G01 Z0. F40.0
G01 X6.8 F34.0
G01 Z.15 F100.0
G00 X-1.3 Y.4
G01 Z0. F40.0
G01 X6.8 F34.0
G01 Z.15 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (TOP FACE CLEAN ALL OVER)

(T7 SPOT AND CHAMFER - SPOT HOLES, CSK COVER SCREW HOLES)
N200 T7 M06
G90 G54 G00 X1.5 Y1.75 S2000 M03
G43 H07 Z1.0
M83
G00 Z.1
(SPOT H, G AND C)
G99 G82 X1.5 Y1.75 Z-.05 R.1 P.2 F8.0
X2.9 Y2.5
X3.9 Y1.75 Z-.15
(8X CSK .21 DIA)
X.25 Y.25 Z-.1
X2.75 Y.25
X5.25 Y.25
X5.25 Y1.75
X5.25 Y3.25
X2.75 Y3.25
X.25 Y3.25
X.25 Y1.75
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01

(T10 DRILL 1/8 - PORT HOLES H AND G)
N300 T10 M06
G90 G54 G00 X1.5 Y1.75 S2000 M03
G43 H10 Z1.0
M83
G00 Z.1
G99 G83 X1.5 Y1.75 Z-.6 R.1 Q.08 F8.0
X2.9 Y2.5
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01

(T8 DRILL NO. 21 - 8X TAP DRILL, .619 TO SHOULDER)
N400 T8 M06
G90 G54 G00 X.25 Y.25 S1800 M03
G43 H08 Z1.0
M83
G00 Z.1
G99 G83 X.25 Y.25 Z-.667 R.1 Q.1 F7.0
X2.75 Y.25
X5.25 Y.25
X5.25 Y1.75
X5.25 Y3.25
X2.75 Y3.25
X.25 Y3.25
X.25 Y1.75
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (BLOW CHIPS OUT OF 8 HOLES)

(T13 TAP 10-32 UNF - 8X RIGID)
N500 T13 M06
G90 G54 G00 X.25 Y.25 S320 M03
G43 H13 Z1.0
M83
G00 Z.1
G99 G84 X.25 Y.25 Z-.585 R.1 F10.0
X2.75 Y.25
X5.25 Y.25
X5.25 Y1.75
X5.25 Y3.25
X2.75 Y3.25
X.25 Y3.25
X.25 Y1.75
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (TRY THREAD GAGE, .500 MIN FULL THREAD)

(T11 DRILL 23/64 - STEM BORE C, THRU THE EXTRA STOCK)
N600 T11 M06
G90 G54 G00 X3.9 Y1.75 S1000 M03
G43 H11 Z1.0
M83
G00 Z.1
G99 G83 X3.9 Y1.75 Z-1.35 R.1 Q.12 F5.0
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (CHIPS OUT OF THE BORE)

(T6 END MILL .125 - CHANNELS F AND J, GROOVE K TO SEMI-FINISH)
N700 T6 M06
G90 G54 G00 X3.9 Y1.75 S8000 M03
G43 H06 Z1.0
M83
(CHANNEL F ROUGH, STARTS IN THE STEM HOLE)
G00 Z.1
G01 Z-.1 F20.0
G01 Y2.25 F32.0
G03 X3.65 Y2.5 I-.25 J0.
G01 X2.9
G01 Z.1 F100.0
G00 X3.9 Y1.75
G01 Z-.195 F20.0
G01 Y2.25 F32.0
G03 X3.65 Y2.5 I-.25 J0.
G01 X2.9
G01 Z.1 F100.0
(CHANNEL F FINISH, BOTH WALLS CLIMB)
G187 P3
G00 X3.9 Y1.75
G01 Z-.2 F20.0
G01 X3.9315 F26.0
G01 Y2.25
G03 X3.65 Y2.5315 I-.2815 J0.
G01 X2.9
G03 X2.9 Y2.4685 I0. J-.0315 F8.0
G01 X3.65 F26.0
G02 X3.8685 Y2.25 I0. J-.2185 F20.0
G01 Y1.75 F26.0
G01 Z.1 F100.0
G187
(CHANNEL J ROUGH)
G00 X3.1 Y1.
G01 Z.02 F20.0
G01 Y1.75 Z-.1 F15.0
G01 Y1. Z-.195
G01 Y1.75 F32.0
G01 Z.1 F100.0
(CHANNEL J FINISH, BOTH WALLS CLIMB)
G187 P3
G00 X3.1 Y1.
G01 Z-.19 F20.0
G01 X3.1315 Z-.2 F10.0
G01 Y1.75 F26.0
G03 X3.0685 Y1.75 I-.0315 J0. F8.0
G01 Y1. F26.0
G01 Z.1 F100.0
G187
(GROOVE K ROUGH ON CENTERLINE)
G00 X1.5 Y.55
G01 Z.01 F20.0
G01 X2.5 Z-.035 F15.0
G01 X4.575 F32.0
G03 X4.95 Y.925 I0. J.375
G01 Y2.575
G03 X4.575 Y2.95 I-.375 J0.
G01 X.925
G03 X.55 Y2.575 I0. J-.375
G01 Y.925
G03 X.925 Y.55 I.375 J0.
G01 X2.5
G01 X3.5 Z-.07 F15.0
G01 X4.575 F32.0
G03 X4.95 Y.925 I0. J.375
G01 Y2.575
G03 X4.575 Y2.95 I-.375 J0.
G01 X.925
G03 X.55 Y2.575 I0. J-.375
G01 Y.925
G03 X.925 Y.55 I.375 J0.
G01 X3.5
G01 Z.1 F100.0
(GROOVE K SEMI-FINISH, .133 WIDE X .070 DP)
G00 X2.5 Y.55
G01 Z-.07 F20.0
(OUTER WALL)
G01 G41 D06 X2.7 Y.4835 F26.0
G01 X4.575
G03 X5.0165 Y.925 I0. J.4415
G01 Y2.575
G03 X4.575 Y3.0165 I-.4415 J0.
G01 X.925
G03 X.4835 Y2.575 I0. J-.4415
G01 Y.925
G03 X.925 Y.4835 I.4415 J0.
G01 X2.8
G01 G40 X3. Y.55
(INNER WALL)
G01 X3.4
G01 G41 D06 X3.2 Y.6165
G01 X.925
G02 X.6165 Y.925 I0. J.3085
G01 Y2.575
G02 X.925 Y2.8835 I.3085 J0.
G01 X4.575
G02 X4.8835 Y2.575 I0. J-.3085
G01 Y.925
G02 X4.575 Y.6165 I-.3085 J0.
G01 X3.1
G01 G40 X2.9 Y.55
G01 Z.1 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (GROOVE SHOULD READ .133 WIDE X .070 DP)

(T6 END MILL .125 - GROOVE K FINISH, .140 WIDE X .077 DP)
N750 T6 M06
G90 G54 G00 X2. Y.55 S8000 M03
G43 H06 Z1.0
M83
G187 P3
G00 Z.1
G01 Z-.068 F20.0
G01 X2.5 Z-.077 F10.0
(OUTER WALL)
G01 G41 D06 X2.7 Y.48 F26.0
G01 X4.575
G03 X5.02 Y.925 I0. J.445
G01 Y2.575
G03 X4.575 Y3.02 I-.445 J0.
G01 X.925
G03 X.48 Y2.575 I0. J-.445
G01 Y.925
G03 X.925 Y.48 I.445 J0.
G01 X2.8
G01 G40 X3. Y.55
(INNER WALL)
G01 X3.4
G01 G41 D06 X3.2 Y.62
G01 X.925
G02 X.62 Y.925 I0. J.305
G01 Y2.575
G02 X.925 Y2.88 I.305 J0.
G01 X4.575
G02 X4.88 Y2.575 I0. J-.305
G01 Y.925
G02 X4.575 Y.62 I-.305 J0.
G01 X3.1
G01 G40 X2.9 Y.55
G01 Z.1 F100.0
G187
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (GROOVE .137-.143 WIDE, .075-.079 DP)

(T5 END MILL .1875 - CHANNEL E, POCKET D)
N800 T5 M06
G90 G54 G00 X3.9 Y1.75 S8000 M03
G43 H05 Z1.0
M83
(CHANNEL E ROUGH, STARTS IN THE STEM HOLE)
G00 Z.1
G01 Z-.1 F20.0
G01 X2.05 F40.0
G01 Z.1 F100.0
G00 X3.9 Y1.75
G01 Z-.2 F20.0
G01 X2.05 F40.0
G01 Z.1 F100.0
G00 X3.9 Y1.75
G01 Z-.295 F20.0
G01 X2.05 F40.0
G01 Z.1 F100.0
(CHANNEL E FINISH, BOTH WALLS CLIMB)
G187 P3
G00 X3.9 Y1.75
G01 Z-.3 F20.0
G01 Y1.7812 F32.0
G01 X2.05
G03 X2.05 Y1.7188 I0. J-.0312 F10.0
G01 X3.9 F32.0
G01 Z.1 F100.0
G187
(POCKET D ROUGH)
G00 X2.75 Y1.05
G01 Z.02 F20.0
G01 X3.45 Z-.0475 F15.0
G01 X2.75 Z-.115
G01 X3.5 F40.0
G01 X3.1
G01 Y.9038
G01 X3.575
G03 X3.5963 Y.925 I0. J.0212 F10.0
G01 Y1.175 F40.0
G03 X3.575 Y1.1963 I-.0213 J0. F10.0
G01 X2.625 F40.0
G03 X2.6037 Y1.175 I0. J-.0212 F10.0
G01 Y.925 F40.0
G03 X2.625 Y.9038 I.0213 J0. F10.0
G01 X3.1 F40.0
G01 X2.75 Y1.05
G01 X3.45 Z-.1725 F15.0
G01 X2.75 Z-.23
G01 X3.5 F40.0
G01 X3.1
G01 Y.9038
G01 X3.575
G03 X3.5963 Y.925 I0. J.0212 F10.0
G01 Y1.175 F40.0
G03 X3.575 Y1.1963 I-.0213 J0. F10.0
G01 X2.625 F40.0
G03 X2.6037 Y1.175 I0. J-.0212 F10.0
G01 Y.925 F40.0
G03 X2.625 Y.9038 I.0213 J0. F10.0
G01 X3.1 F40.0
G01 X2.75 Y1.05
G01 X3.45 Z-.2875 F15.0
G01 X2.75 Z-.345
G01 X3.5 F40.0
G01 X3.1
G01 Y.9038
G01 X3.575
G03 X3.5963 Y.925 I0. J.0212 F10.0
G01 Y1.175 F40.0
G03 X3.575 Y1.1963 I-.0213 J0. F10.0
G01 X2.625 F40.0
G03 X2.6037 Y1.175 I0. J-.0212 F10.0
G01 Y.925 F40.0
G03 X2.625 Y.9038 I.0213 J0. F10.0
G01 X3.1 F40.0
G01 Z.1 F100.0
(POCKET D FINISH, FLOOR AND WALLS)
G187 P3
G00 X2.7 Y1.05
G01 Z-.335 F20.0
G01 X3. Z-.35 F10.0
G01 X2.65 F32.0
G01 X3.55
G01 X3.
G01 X3. Y.9938
G03 X3.1 Y.8938 I.1 J0. F20.0
G01 X3.575 F32.0
G03 X3.6063 Y.925 I0. J.0312 F10.0
G01 Y1.175 F32.0
G03 X3.575 Y1.2063 I-.0312 J0. F10.0
G01 X2.625 F32.0
G03 X2.5938 Y1.175 I0. J-.0312 F10.0
G01 Y.925 F32.0
G03 X2.625 Y.8938 I.0312 J0. F10.0
G01 X3.1 F32.0
G01 X3.15
G03 X3.25 Y.9938 I0. J.1
G01 Z.1 F100.0
G187
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (LOOK AT CHANNEL AND POCKET FINISH)

(T4 END MILL .250 - VALVE WELL B)
N900 T4 M06
G90 G54 G00 X3.9 Y1.75 S7500 M03
G43 H04 Z1.0
M83
(ROUGH, STARTS IN THE STEM HOLE)
G00 Z.1
G01 Z-.165 F20.0
G01 X3.98 F30.0
G03 X3.765 Y1.75 I-.1075 J0. F45.0
G03 X4.09 Y1.75 I.1625 J0.
G03 X3.66 Y1.75 I-.215 J0.
G03 X3.66 Y1.75 I.24 J0.
G01 X3.9 Y1.75
G01 Z-.33 F20.0
G01 X3.98 F30.0
G03 X3.765 Y1.75 I-.1075 J0. F45.0
G03 X4.09 Y1.75 I.1625 J0.
G03 X3.66 Y1.75 I-.215 J0.
G03 X3.66 Y1.75 I.24 J0.
G01 X3.9 Y1.75
G01 Z-.495 F20.0
G01 X3.98 F30.0
G03 X3.765 Y1.75 I-.1075 J0. F45.0
G03 X4.09 Y1.75 I.1625 J0.
G03 X3.66 Y1.75 I-.215 J0.
G03 X3.66 Y1.75 I.24 J0.
G01 X3.9 Y1.75
(FINISH .750 DIA X .500 DP)
G187 P3
G01 Z-.5 F20.0
G01 G41 D04 X4.075 Y1.55 F25.0
G03 X4.275 Y1.75 I0. J.2
G03 X4.275 Y1.75 I-.375 J0.
G03 X4.075 Y1.95 I-.2 J0.
G01 G40 X3.9 Y1.75
G01 Z.1 F100.0
G187
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (WELL .747-.753 DIA, .500 DP)

(T2 END MILL .500 - CHAMBER A ROUGH AND SEMI-FINISH)
N1000 T2 M06
G90 G54 G00 X1.7 Y1.75 S6000 M03
G43 H02 Z1.0
M83
G00 Z.1
G01 Z.02 F30.0
G03 X1.7 Y1.75 Z-.08 I-.2 J0. F25.0
G03 X1.7 Y1.75 Z-.185 I-.2 J0.
G03 X1.7 Y1.75 Z-.29 I-.2 J0.
G03 X1.7 Y1.75 Z-.39 I-.2 J0.
G03 X1.155 Y1.75 I-.2725 J0. F50.0
G03 X1.99 Y1.75 I.4175 J0.
G03 X1.99 Y1.75 I-.49 J0.
G01 X1.5 Y1.75 F60.0
(SEMI-FINISH 1.4916 DIA X .390 DP)
G01 G41 D02 X1.8458 Y1.35 F30.0
G03 X2.2458 Y1.75 I0. J.4
G03 X2.2458 Y1.75 I-.7458 J0.
G03 X1.8458 Y2.15 I-.4 J0.
G01 G40 X1.5 Y1.75
G01 Z.1 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (CHAMBER SHOULD READ 1.4916 DIA X .390 DP)

(T2 END MILL .500 - CHAMBER A FINISH, 1.5016 DIA X .400 DP)
N1050 T2 M06
G90 G54 G00 X1.7 Y1.75 S6000 M03
G43 H02 Z1.0
M83
G187 P3
G00 Z.1
G01 Z-.385 F30.0
G03 X1.7 Y1.75 Z-.4 I-.2 J0. F20.0
(FLOOR)
G03 X1.15 Y1.75 I-.275 J0. F36.0
G03 X1.15 Y1.75 I.35 J0.
G01 X1.5 Y1.75
(WALL)
G01 G41 D02 X1.8508 Y1.35 F30.0
G03 X2.2508 Y1.75 I0. J.4
G03 X2.2508 Y1.75 I-.7508 J0.
G03 X1.8508 Y2.15 I-.4 J0.
G01 G40 X1.5 Y1.75
G01 Z.1 F100.0
G187
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (CHAMBER 1.500-1.503 DIA, .397-.403 DP)

(T2 END MILL .500 - OUTSIDE PROFILE TO Z-.930)
N1100 T2 M06
G90 G54 G00 X6.5 Y1.7 S6000 M03
G43 H02 Z1.0
M83
(ROUGH, .010 LEFT ON THE WALLS)
G00 Z.1
G01 Z-.31 F40.0
G01 X6.16 Y2.15 F60.0
G03 X5.76 Y1.75 I0. J-.4
G01 X5.76 Y.25
G02 X5.25 Y-.26 I-.51 J0.
G01 X.25 Y-.26
G02 X-.26 Y.25 I0. J.51
G01 X-.26 Y3.25
G02 X.25 Y3.76 I.51 J0.
G01 X5.25 Y3.76
G02 X5.76 Y3.25 I0. J-.51
G01 X5.76 Y1.75
G01 Y1.65
G03 X6.16 Y1.25 I.4 J0.
G01 X6.5 Y1.7 F100.0
G01 Z-.62 F40.0
G01 X6.16 Y2.15 F60.0
G03 X5.76 Y1.75 I0. J-.4
G01 X5.76 Y.25
G02 X5.25 Y-.26 I-.51 J0.
G01 X.25 Y-.26
G02 X-.26 Y.25 I0. J.51
G01 X-.26 Y3.25
G02 X.25 Y3.76 I.51 J0.
G01 X5.25 Y3.76
G02 X5.76 Y3.25 I0. J-.51
G01 X5.76 Y1.75
G01 Y1.65
G03 X6.16 Y1.25 I.4 J0.
G01 X6.5 Y1.7 F100.0
G01 Z-.93 F40.0
G01 X6.16 Y2.15 F60.0
G03 X5.76 Y1.75 I0. J-.4
G01 X5.76 Y.25
G02 X5.25 Y-.26 I-.51 J0.
G01 X.25 Y-.26
G02 X-.26 Y.25 I0. J.51
G01 X-.26 Y3.25
G02 X.25 Y3.76 I.51 J0.
G01 X5.25 Y3.76
G02 X5.76 Y3.25 I0. J-.51
G01 X5.76 Y1.75
G01 Y1.65
G03 X6.16 Y1.25 I.4 J0.
(FINISH, FULL DEPTH, CLIMB)
G187 P3
G01 X6.3 Y1.75 F100.0
G01 G41 D02 X5.9 Y2.15 F45.0
G03 X5.5 Y1.75 I0. J-.4
G01 X5.5 Y.25
G02 X5.25 Y0. I-.25 J0.
G01 X.25 Y0.
G02 X0. Y.25 I0. J.25
G01 X0. Y3.25
G02 X.25 Y3.5 I.25 J0.
G01 X5.25 Y3.5
G02 X5.5 Y3.25 I0. J-.25
G01 X5.5 Y1.75
G01 Y1.65
G03 X5.9 Y1.25 I.4 J0.
G01 G40 X6.3 Y1.65
G01 Z.1 F100.0
G187
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (PROFILE 5.500 X 3.500 +/- .005)


… (the rest is in the original file)
```

## O26188.nc

[Open the file](output/O26188.nc) · machine code (G-code), 8 KB

```
%
O26188 (CR-2207-01 REV B  SETUP 2 OF 2  BACK SIDE)
(CUSTOMER  CACHE RIVER CHICKEN CO.  PO 61844)
(PART  MANIFOLD BODY, SAUCE VALVE WORKING MODEL)
(DRAWING  CR-2207-01 REV B)
(JOB  MS26-0187   OP 30   QTY 2)
(FILE  O26188.NC)
(PROGRAMMER  MALIA HERRERA   DATE  05/12/26)
(MACHINE  HAAS VF-2  MS-114)
(MATERIAL  CAST ACRYLIC, CLEAR, ANNEALED)
(STOCK  PART FROM O26187. 5.500 X 3.500 PROFILE WITH 5.75 X 3.75)
(       EXTRA STOCK ON THE BACK. 1.212 THICK OVERALL)

(WORK ZERO G55)
(X0 Y0  LOWER LEFT CORNER OF FINISHED PART AS IT SITS, BACK UP.)
(       X0 IS DRAWING X5.500. DATUM B IS ON THE RIGHT AT X5.500)
(       PICK UP REAMED STEM BORE C. BORE CENTER IS X1.600 Y1.750)
(Z0     FINISHED BACK FACE, .900 ABOVE THE TOP OF THE PARALLELS)
(       TOP OF THE EXTRA STOCK IS ABOUT Z+.312)
(PART TURNED OVER END FOR END ABOUT Y. SEAL FACE DOWN ON)
(1-1/8 PARALLELS. JAWS GRIP .610, JAW TOP AT Z-.290)

(TOOLS)
(T1   FACE MILL 2.000              T4   END MILL .250)
(T7   SPOT AND CHAMFER 90 DEG      T9   DRILL NO. 3 .213)
(T14  TAP 1/4-28 H3 BOTTOMING      T15  ENGRAVER 60 DEG)

(AIR ONLY, M83. NO FLOOD, NO TAP OIL. COOLANT CRAZES ACRYLIC)
(OPT STOP ON. SIZES ARE CHECKED AT THE M01 STOPS)
(SETTING 40 DIAMETER. D04 .2500, KEEP ANY WEAR SET IN O26187)

G00 G17 G20 G40 G49 G80 G90

(T1 FACE MILL 2.000 - ROUGH OFF EXTRA STOCK TO Z+.015)
N100 T1 M06
G90 G55 G00 X-1.3 Y3.1 S2800 M03
G43 H01 Z1.0
M83
G00 Z.45
G01 Z.24 F40.0
G01 X6.8 F45.0
G01 Y1.75
G01 X-1.3
G01 Y.4
G01 X6.8
G01 Z.45 F100.0
G00 X-1.3 Y3.1
G01 Z.165 F40.0
G01 X6.8 F45.0
G01 Y1.75
G01 X-1.3
G01 Y.4
G01 X6.8
G01 Z.45 F100.0
G00 X-1.3 Y3.1
G01 Z.09 F40.0
G01 X6.8 F45.0
G01 Y1.75
G01 X-1.3
G01 Y.4
G01 X6.8
G01 Z.45 F100.0
G00 X-1.3 Y3.1
G01 Z.015 F40.0
G01 X6.8 F45.0
G01 Y1.75
G01 X-1.3
G01 Y.4
G01 X6.8
G01 Z.45 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (MIC THICKNESS, SHOULD BE .915. CORRECT G55 Z)

(T1 FACE MILL 2.000 - FINISH BACK FACE TO Z0, .900 THK)
(ALL ROWS CUT X PLUS)
N150 T1 M06
G90 G55 G00 X-1.3 Y3.1 S2800 M03
G43 H01 Z1.0
M83
G00 Z.15
G01 Z0. F40.0
G01 X6.8 F34.0
G01 Z.15 F100.0
G00 X-1.3 Y1.75
G01 Z0. F40.0
G01 X6.8 F34.0
G01 Z.15 F100.0
G00 X-1.3 Y.4
G01 Z0. F40.0
G01 X6.8 F34.0
G01 Z.15 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (THICKNESS .895-.905)

(T7 SPOT AND CHAMFER - SPOT PORTS, BACK EDGE .020 X 45)
N200 T7 M06
G90 G55 G00 X4. Y1.75 S2000 M03
G43 H07 Z1.0
M83
G00 Z.1
(SPOT P1 AND P2)
G99 G82 X4. Y1.75 Z-.09 R.1 P.2 F8.0
X2.6 Y2.5
G80
(EDGE CHAMFER ALL AROUND)
S6000 M03
G00 X6. Y2.15
G01 Z-.065 F40.0
G01 X5.95 Y2.15 F36.0
G03 X5.55 Y1.75 I0. J-.4
G01 X5.55 Y.25
G02 X5.25 Y-.05 I-.3 J0.
G01 X.25 Y-.05
G02 X-.05 Y.25 I0. J.3
G01 X-.05 Y3.25
G02 X.25 Y3.55 I.3 J0.
G01 X5.25 Y3.55
G02 X5.55 Y3.25 I0. J-.3
G01 X5.55 Y1.75
G01 X5.55 Y1.65
G03 X5.95 Y1.25 I.4 J0.
G01 Z.1 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01

(T9 DRILL NO. 3 - PORTS P1 AND P2, .355 TO SHOULDER)
N300 T9 M06
G90 G55 G00 X4. Y1.75 S1500 M03
G43 H09 Z1.0
M83
G00 Z.1
G99 G83 X4. Y1.75 Z-.419 R.1 Q.1 F6.0
X2.6 Y2.5
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (BLOW CHIPS OUT OF BOTH PORTS)

(T4 END MILL .250 - COUNTERBORE M, PORT SPOTFACES)
N400 T4 M06
G90 G55 G00 X1.6 Y1.75 S7500 M03
G43 H04 Z1.0
M83
(COUNTERBORE M ROUGH, STARTS IN THE STEM BORE)
G00 Z.1
G01 Z-.06 F20.0
G01 X1.7775 F25.0
G03 X1.7775 Y1.75 I-.1775 J0.
G01 X1.6
G01 Z-.12 F20.0
G01 X1.7775 F25.0
G03 X1.7775 Y1.75 I-.1775 J0.
G01 X1.6
(COUNTERBORE M FINISH .625 DIA X .125 DP)
G187 P3
G01 Z-.125 F20.0
G01 G41 D04 X1.7325 Y1.57 F22.0
G03 X1.9125 Y1.75 I0. J.18
G03 X1.9125 Y1.75 I-.3125 J0.
G03 X1.7325 Y1.93 I-.18 J0.
G01 G40 X1.6 Y1.75
G01 Z.1 F100.0
(SPOTFACE P1 .500 DIA X .030 DP)
G00 X4. Y1.75
G01 Z.01 F20.0
G01 X4.115
G03 X4.115 Y1.75 Z-.025 I-.115 J0.
G03 X4.115 Y1.75 I-.115 J0.
G01 X4.
G01 Z-.03 F8.0
G01 G41 D04 X4.11 Y1.61 F20.0
G03 X4.25 Y1.75 I0. J.14
G03 X4.25 Y1.75 I-.25 J0.
G03 X4.11 Y1.89 I-.14 J0.
G01 G40 X4. Y1.75
G01 Z.1 F100.0
(SPOTFACE P2 .500 DIA X .030 DP)
G00 X2.6 Y2.5
G01 Z.01 F20.0
G01 X2.715
G03 X2.715 Y2.5 Z-.025 I-.115 J0.
G03 X2.715 Y2.5 I-.115 J0.
G01 X2.6
G01 Z-.03 F8.0
G01 G41 D04 X2.71 Y2.36 F20.0
G03 X2.85 Y2.5 I0. J.14
G03 X2.85 Y2.5 I-.25 J0.
G03 X2.71 Y2.64 I-.14 J0.
G01 G40 X2.6 Y2.5
G01 Z.1 F100.0
G187
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (C-BORE .622-.628 DIA, .122-.128 DP)

(T14 TAP 1/4-28 UNF - PORTS P1 AND P2 RIGID)
N500 T14 M06
G90 G55 G00 X4. Y1.75 S280 M03
G43 H14 Z1.0
M83
G00 Z.1
G99 G84 X4. Y1.75 Z-.34 R.1 F10.0
X2.6 Y2.5
G80
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (TRY THREAD GAGE, .250 MIN FULL THREAD)

(T15 ENGRAVER 60 DEG - ENGRAVE BACK, .007 DP, .018 STROKE)
N600 T15 M06
G90 G55 G00 X3.8 Y1.25 S8000 M03
G43 H15 Z1.0
M83
G00 Z.1
(OUT, .150 HIGH, LOWER LEFT AT X3.800 Y1.250)
G00 X3.845 Y1.25
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X3.857 Y1.25 F15.0
G03 X3.89 Y1.283 I0. J.033
G01 X3.89 Y1.367
G03 X3.857 Y1.4 I-.033 J0.
G01 X3.833 Y1.4
G03 X3.8 Y1.367 I0. J-.033
G01 X3.8 Y1.283
G03 X3.833 Y1.25 I.033 J0.
G01 X3.845 Y1.25
G01 Z.1 F100.0
G00 X3.944 Y1.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X3.944 Y1.283 F15.0
G03 X3.977 Y1.25 I.033 J0.
G01 X4.001 Y1.25
G03 X4.034 Y1.283 I0. J.033
G01 X4.034 Y1.4
G01 Z.1 F100.0
G00 X4.088 Y1.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X4.178 Y1.4 F15.0
G01 Z.1 F100.0
G00 X4.133 Y1.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X4.133 Y1.25 F15.0
G01 Z.1 F100.0
(IN, .150 HIGH, LOWER LEFT AT X2.500 Y2.000)
G00 X2.5 Y2.
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X2.5 Y2.15 F15.0
G01 Z.1 F100.0
G00 X2.554 Y2.
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X2.554 Y2.15 F15.0
G01 X2.644 Y2.
G01 X2.644 Y2.15
G01 Z.1 F100.0
(CR-2207-01 B, .125 HIGH, LOWER LEFT AT X0.500 Y0.400)
G00 X.575 Y.5
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X.575 Y.4975 F15.0
G03 X.5475 Y.525 I-.0275 J0.
G01 X.5275 Y.525
G03 X.5 Y.4975 I0. J-.0275
G01 X.5 Y.4275
G03 X.5275 Y.4 I.0275 J0.
G01 X.5475 Y.4
G03 X.575 Y.4275 I0. J.0275
G01 X.575 Y.425
G01 Z.1 F100.0
G00 X.62 Y.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X.62 Y.525 F15.0
G01 X.6637 Y.525
G02 X.695 Y.4938 I0. J-.0312
G02 X.6637 Y.4625 I-.0313 J0.
G01 X.62 Y.4625
G01 Z.1 F100.0
G00 X.6637 Y.4625
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X.695 Y.4 F15.0
G01 Z.1 F100.0
G00 X.74 Y.4625
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X.79 Y.4625 F15.0
G01 Z.1 F100.0
G00 X.835 Y.4975
G01 Z.02 F40.0
G01 Z-.007 F5.0
G02 X.8625 Y.525 I.0275 J0. F15.0
G01 X.8825 Y.525
G02 X.91 Y.4975 I0. J-.0275
G01 X.91 Y.48
G01 X.835 Y.4
G01 X.91 Y.4
G01 Z.1 F100.0
G00 X.955 Y.4975
G01 Z.02 F40.0
G01 Z-.007 F5.0
G02 X.9825 Y.525 I.0275 J0. F15.0
G01 X1.0025 Y.525
G02 X1.03 Y.4975 I0. J-.0275
G01 X1.03 Y.48
G01 X.955 Y.4
G01 X1.03 Y.4
G01 Z.1 F100.0
G00 X1.1125 Y.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.1225 Y.4 F15.0
G03 X1.15 Y.4275 I0. J.0275
G01 X1.15 Y.4975
G03 X1.1225 Y.525 I-.0275 J0.
G01 X1.1025 Y.525
G03 X1.075 Y.4975 I0. J-.0275
G01 X1.075 Y.4275
G03 X1.1025 Y.4 I.0275 J0.
G01 X1.1125 Y.4
G01 Z.1 F100.0
G00 X1.195 Y.525
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.27 Y.525 F15.0
G01 X1.2175 Y.4
G01 Z.1 F100.0
G00 X1.315 Y.4625
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.365 Y.4625 F15.0
G01 Z.1 F100.0
G00 X1.4475 Y.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.4575 Y.4 F15.0
G03 X1.485 Y.4275 I0. J.0275
G01 X1.485 Y.4975
G03 X1.4575 Y.525 I-.0275 J0.
G01 X1.4375 Y.525
G03 X1.41 Y.4975 I0. J-.0275
G01 X1.41 Y.4275
G03 X1.4375 Y.4 I.0275 J0.
G01 X1.4475 Y.4
G01 Z.1 F100.0
G00 X1.53 Y.5
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.5525 Y.525 F15.0
G01 X1.5525 Y.4
G01 Z.1 F100.0
G00 X1.53 Y.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.575 Y.4 F15.0
G01 Z.1 F100.0
G00 X1.7025 Y.4
G01 Z.02 F40.0
G01 Z-.007 F5.0
G01 X1.7025 Y.525 F15.0
G01 X1.7437 Y.525
G02 X1.775 Y.495 I.0006 J-.0306
G02 X1.7437 Y.465 I-.0306 J.0006
G01 X1.7025 Y.465
G01 Z.1 F100.0
G00 X1.7437 Y.465
G01 Z.02 F40.0
G01 Z-.007 F5.0
G02 X1.7775 Y.4325 I.0007 J-.0332 F15.0
G02 X1.7437 Y.4 I-.0331 J.0007
G01 X1.7025 Y.4
G01 Z.1 F100.0
G00 Z1.0
M05
M84
G91 G28 Z0.
G90
M01 (CHECK PART BEFORE LOOSENING THE VISE)

(END)
G91 G28 Z0.
G28 Y0.
G90
M30
%
```
