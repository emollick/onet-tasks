# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4417-03\_setup.xlsx

[Open the file](output/4417-03_setup.xlsx) · Excel workbook, 12 KB

**Sheet: OP 10**

| CADIZ STAGE EQUIPMENT CO.   LATHE SETUP SHEET |   |   |   |   | FORM MS-07A |
|---|---|---|---|---|---|
| Part no. / rev | 4417-03 Rev B |   | Program no. | O17310 (new, not proved out) |   |
| Description | STUD AXLE, TENSION FLOOR BLOCK |   | Op | 10 |   |
| Work order / qty | 26-1187 / 36 good, plus 1 for setup |   | Machine | M/C 22 Haas ST-20 |   |
| Material / blank | 1144 Stressproof CD 1.750 dia x 24 in. bar, 8 bars |   | Programmer / date | N. McDonald 07/14/26 |   |
| Workholding | 8 in. chuck on bar. Bar pulled by hand to stop T12 |   | Jaws / collet | Jaws to hold 1.750 rd. No set no. on traveler |   |
| G54 Z0 is | Finished face, THREAD end |   | Jaw face is at Z | Z-4.20 |   |
| Stock or part past jaw face | 4.23 (includes .030 to face) |   | Pieces per bar | 5. 8 bars = 40, need 37 |   |
| TOOLS, IN ORDER OF USE |   |   |   |   |   |
| Station | Tool | Nose R or width | Speed | Feed | What it does |
| T12 | Bar stop | 3/4 dia | Stopped | G98 F20. | Stops bar at Z.030. M00 to pull bar |
| T1 | OD rough CNMG 432 MR | R.0312 | 550 sfm<br>G50 S2500 | .008 face<br>.010 turn | Face to Z.005. Rough all ODs, .080 per side |
| T2 | OD finish DNMG 431 PF | R.0156 | 700 sfm<br>G50 S2500 | .003 | Finish face, all ODs, shoulders, chamfers |
| T3 | OD groove | .125 wide<br>left corner | 300 sfm<br>G50 S2500 | .003 | Thread relief .660 dia.<br>Left corner at Z-1.250 |
| T4 | Ring groove | .047 wide<br>left corner | 250 sfm<br>G50 S2500 | .002 | Ring groove .940 dia.<br>Left corner at Z-1.438 |
| T5 | OD thread RH 16ER AG60 | Set at tip | 800 rpm | .0625 lead<br>1st pass .012 | 3/4-16 UNF-2A. Tip stops at Z-1.180 |
| T6 | Part off | .125 wide<br>left corner | 300 sfm<br>G50 S1500 | .003, .002<br>below .250 dia | Part off at Z-3.895. Leaves .020 on head |
| FIRST PIECE CHECKS |   |   |   |   |   |
| No. | Feature | Low limit | High limit | Check with | Remarks |
| 1 | Bushing journal dia | 0.998 | 0.999 | 0-1 mic | Program .9985. Size with T2 X wear |
| 2 | Journal finish, Ra |   | 32 | Profilometer or comparator | 32 applies to journal only. 125 elsewhere |
| 3 | Underside of head square to journal |   | 0.002 | Indicator, journal in V-block | Datum A is the journal |
| 4 | Runout to journal, head OD and thread PD |   | 0.005 | Indicator, journal in V-block | Check each one |
| 5 | Underside of head to shoulder | 2.12 | 2.13 | Depth mic | Print 2.125 |
| 6 | Shoulder to thread end | 1.245 | 1.255 | Depth mic | Print 1.250 |
| 7 | Head OD | 1.62 | 1.63 | 1-2 mic | Print 1.625. Not cut again in op 20 |
| 8 | Fillet under head, radius |   | 0.03 | Radius gage | Max only. T2 nose leaves about .016 |
| 9 | Thread major dia | 0.7391 | 0.7485 | 0-1 mic | 3/4-16 UNF-2A. Program .7438 |
| 10 | Thread pitch dia | 0.7029 | 0.7079 | Thread mic | Go / no-go rings 2A too. See note 5 |
| 11 | Thread relief dia | 0.655 | 0.665 | Blade mic or caliper | Print .660 |
| 12 | Thread relief width | 0.12 | 0.13 | Caliper | Print .125. Blade width |
| 13 | Thread relief corner radius |   | 0.015 | Comparator | T3 corners are R.008 |
| 14 | Ring groove, underside of head to head-side wall | 1.934 | 1.94 | Caliper or height gage | Print 1.937. Wall NEAREST the head |
| 15 | Ring groove width | 0.046 | 0.049 | Gage blocks or pins | Blade .047 |
| 16 | Ring groove dia | 0.936 | 0.944 | Blade mic | Print .940 |
| 17 | Chamfer, thread end | 0.05 | 0.07 | Comparator | .06 x 45°, ±1° |
| 18 | Chamfer, journal shoulder | 0.02 | 0.04 | Comparator | .03 x 45°, ±1° |
| 19 | Chamfer, underside of head | 0.02 | 0.04 | Comparator | .03 x 45°, ±1°. 1 of 2, other is op 20 |
| OPERATOR NOTES |   |   |   |   |   |
| 1. Z0: set G54 so the jaw face reads Z-4.20. The stop then puts the raw bar end at Z.030. T12 is set at its face.<br>2. One cycle = one part, with one bar pull at the M00. Part-off blade clears the jaws by .305. Do not shorten the stickout.<br>3. 5 parts per bar, stub is about 4.4 in. Do not pull a … |   |   |   |   |   |

**Sheet: OP 20**

| CADIZ STAGE EQUIPMENT CO.   LATHE SETUP SHEET |   |   |   |   | FORM MS-07A |
|---|---|---|---|---|---|
| Part no. / rev | 4417-03 Rev B |   | Program no. | O17320 (new, not proved out) |   |
| Description | STUD AXLE, TENSION FLOOR BLOCK |   | Op | 20 |   |
| Work order / qty | 26-1187 / 36 good, plus 1 for setup |   | Machine | M/C 22 Haas ST-20 |   |
| Material / blank | 1144 Stressproof, part from op 10 (3.770 long) |   | Programmer / date | N. McDonald 07/14/26 |   |
| Workholding | Soft jaws on journal. UNDERSIDE OF HEAD SEATED ON JAW FACE |   | Jaws / collet | SJ-14, bored 1.000 dia x 2.00 deep, mouth relieved |   |
| G54 Z0 is | Finished face, HEAD end |   | Jaw face is at Z | Z-.375 |   |
| Stock or part past jaw face | .395 (includes .020 to face) |   | Pieces per bar | 1 part per cycle, hand load |   |
| TOOLS, IN ORDER OF USE |   |   |   |   |   |
| Station | Tool | Nose R or width | Speed | Feed | What it does |
| T1 | OD rough CNMG 432 MR | R.0312 | 550 sfm<br>G50 S3000 | .008 | Rough face head to Z.005 |
| T2 | OD finish DNMG 431 PF | R.0156 | 700 sfm<br>G50 S3000 | .003 | Finish face to Z0, chamfer .03 x 45° |
| T7 | Spot drill 1/2 dia 90° carbide | 1/2 dia | 1200 rpm | .003 | Spot and csk .43 dia. Point Z-.215 |
| T8 | Drill 3/16 (.1875) cobalt 135° | .1875 dia | 1600 rpm | .003<br>peck .150 | Axial hole. Point Z-1.639 = 1.60 full dia |
| T9 | Drill ltr R HSS 118° | .339 dia | 900 rpm | .005<br>peck .200 | Tap drill. Point Z-.662 = .56 full dia |
| T10 | Tap 1/8-27 NPT HSS | 1/8-27 | 250 rpm | .037037 lead | Rigid tap. Tip Z-.470 gages flush |
| FIRST PIECE CHECKS |   |   |   |   |   |
| No. | Feature | Low limit | High limit | Check with | Remarks |
| 1 | Head thickness | 0.37 | 0.38 | 0-1 mic | Print .375. Size with G54 Z, not T2 wear (T2 is shared with op 10) |
| 2 | Chamfer, head face | 0.02 | 0.04 | Comparator | .03 x 45°, ±1°. 2 of 2 |
| 3 | Head face finish, Ra |   | 125 | Comparator | No nub in the center |
| 4 | Countersink dia | 0.42 | 0.44 | Caliper or comparator | Print .43. Check before the tap burrs it |
| 5 | Countersink angle | 89° | 91° | Comparator | 90° included, set by the tool |
| 6 | Tap drill dia | 0.334 | 0.344 | Gage pins | Ltr R .339. Check at the M01 after T9, before tap |
| 7 | Tap drill depth, full dia | 0.55 | 0.57 | Depth gage | Print .56. Cone below it is extra |
| 8 | Axial hole dia | 0.183 | 0.193 | Gage pins | Print .188 |
| 9 | Axial hole depth, full dia | 1.59 | 1.61 | Flat-end .183 pin and depth mic | Print 1.60 from head face. Point is .039 deeper |
| 10 | 1/8-27 NPT thread | 1 turn under flush | 1 turn over flush | L1 plug gage | Flush to head face. 1 turn = .037. Move with T10 Z wear |
| OPERATOR NOTES |   |   |   |   |   |
| 1. BEFORE STARTING: check that SJ-14 is open all the way through. The stud is 3.375 long under the head and the 1.00 dia runs 2.125, so if the 2.00 deep bore has a floor the stud bottoms before the head seats. The thread end goes 1.375 past a 2.00 bore. Make sure it has room.<br>2. Z0: set G54 so … |   |   |   |   |   |

## O17310.nc

[Open the file](output/O17310.nc) · machine code (G-code), 2 KB

```
%
O17310 (4417-03 STUD AXLE OP10)
(PART NO 4417-03 REV B   OP 10)
(M/C 22 HAAS ST-20   1144 STRESSPROOF CD 1.750 DIA BAR 24 IN LG)
(G54 Z0 = FINISHED FACE, THREAD END)
(JAW FACE AT Z-4.20   BAR OUT 4.23)
(PROG N MCDONALD 07-14-26   NEW, NOT PROVED OUT YET)
(T12 BAR STOP)
(T1  CNMG 432 ROUGH)
(T2  DNMG 431 FINISH)
(T3  GROOVE .125 W, SET ON LEFT CORNER)
(T4  RING GROOVE .047 W, SET ON LEFT CORNER)
(T5  THREAD 16ER AG60, SET AT TIP)
(T6  PART OFF .125 W, SET ON LEFT CORNER)

N12 (T12 BAR STOP)
G53 G0 X0
G53 G0 Z0
G0 G18 G20 G40 G80 G99
T1212
G97 M05
G54 G0 X0 Z1.
G98 G1 Z.03 F20. (IN/MIN, SPINDLE IS STOPPED)
M00 (PULL BAR TO STOP, CLAMP, CLOSE DOOR)
G99 G0 Z1.
G53 G0 X0
G53 G0 Z0
M01

N1 (T1 ROUGH FACE AND TURN)
G0 G18 G20 G40 G80 G99
T0101
G50 S2500
G96 S550 M03
G54 G0 X1.85 Z.1
M08
Z.005
G1 X-.0625 F.008
G0 Z.1
X1.8
G71 P100 Q110 U.02 W.005 D.08 F.01
N100 G0 G42 X.6238
G1 Z0 F.003
X.7438 Z-.06 (THREAD OD)
Z-1.25
X.9385
X.9985 Z-1.28 (JOURNAL)
Z-3.375 (SQUARE CORNER, T2 NOSE LEAVES R.016)
X1.565
X1.625 Z-3.405 (HEAD OD)
Z-3.93
N110 G40 X1.8
M09
G53 G0 X0
G53 G0 Z0
M01

N2 (T2 FINISH FACE AND TURN)
G0 G18 G20 G40 G80 G99
T0202
G50 S2500
G96 S700 M03
G54 G0 X.8 Z.1
M08
Z0
G1 X-.035 F.003
G0 Z.1
X1.8
G70 P100 Q110
M09
G53 G0 X0
G53 G0 Z0
M01 (CHECK JOURNAL AND LENGTHS)

N3 (T3 THREAD RELIEF)
G0 G18 G20 G40 G80 G99
T0303
G50 S2500
G96 S300 M03
G54 G0 X1.85 Z.1
M08
Z-1.25
X1.05
G1 X.66 F.003
G4 P0.1
G0 X1.1
M09
G53 G0 X0
G53 G0 Z0
M01

N4 (T4 RING GROOVE)
G0 G18 G20 G40 G80 G99
T0404
G50 S2500
G96 S250 M03
G54 G0 X1.85 Z.1
M08
Z-1.438
X1.05
G1 X.94 F.002
G4 P0.1
G0 X1.1
M09
G53 G0 X0
G53 G0 Z0
M01 (CHECK RING GROOVE)

N5 (T5 THREAD 3/4-16 UNF-2A)
G0 G18 G20 G40 G80 G99
T0505
G97 S800 M03
G54 G0 X.95 Z.2
M08
M24 (NO PULL OUT, THREAD RUNS INTO RELIEF)
G76 X.6693 Z-1.18 K.0373 D.012 F.0625 A60
M23
M09
G53 G0 X0
G53 G0 Z0
M01 (CHECK THREAD BEFORE PART OFF)

N6 (T6 PART OFF, LEAVES .020 ON HEAD)
G0 G18 G20 G40 G80 G99
T0606
G50 S1500
G96 S300 M03
G54 G0 X1.85 Z.1
M08
Z-3.895
G1 X.25 F.003
M36 (CATCHER UP)
G1 X-.02 F.002
G0 X1.85
M37 (CATCHER DOWN)
M09
G53 G0 X0
G53 G0 Z0
M05
M30
%
```

## O17320.nc

[Open the file](output/O17320.nc) · machine code (G-code), 2 KB

```
%
O17320 (4417-03 STUD AXLE OP20)
(PART NO 4417-03 REV B   OP 20)
(M/C 22 HAAS ST-20   1144 STRESSPROOF, PART FROM OP 10)
(G54 Z0 = FINISHED FACE, HEAD END)
(SOFT JAWS SJ-14, UNDERSIDE OF HEAD SEATED ON JAW FACE)
(JAW FACE AT Z-.375   PART OUT .395 WITH .020 TO FACE)
(PROG N MCDONALD 07-14-26   NEW, NOT PROVED OUT YET)
(HEAD OD IS FINISHED IN OP 10, DO NOT SKIM)
(T1  CNMG 432 ROUGH)
(T2  DNMG 431 FINISH)
(T7  SPOT DRILL 1/2 DIA 90 DEG)
(T8  DRILL 3/16)
(T9  DRILL LTR R .339)
(T10 TAP 1/8-27 NPT)

N1 (T1 ROUGH FACE HEAD)
G53 G0 X0
G53 G0 Z0
G0 G18 G20 G40 G80 G99
T0101
G50 S3000
G96 S550 M03
G54 G0 X1.725 Z.1
M08
Z.005
G1 X-.0625 F.008
G0 Z.1
M09
G53 G0 X0
G53 G0 Z0
M01

N2 (T2 FINISH FACE AND CHAMFER)
G0 G18 G20 G40 G80 G99
T0202
G50 S3000
G96 S700 M03
G54 G0 X1.725 Z.1
M08
Z0
G1 X-.035 F.003
G0 Z.1
X1.3
G42 X1.465 Z.05
G1 X1.645 Z-.04 F.003 (.03 X 45 DEG, RUNS OFF THE OD)
G0 G40 X1.8
M09
G53 G0 X0
G53 G0 Z0
M01

N7 (T7 SPOT AND CSK .43 DIA)
G0 G18 G20 G40 G80 G99
T0707
G97 S1200 M03
G54 G0 X0 Z.1
M08
G81 Z-.215 R.1 F.003
G80
M09
G53 G0 Z0
G53 G0 X0
M01

N8 (T8 AXIAL HOLE, 1.60 FULL DIA + .039 POINT)
G0 G18 G20 G40 G80 G99
T0808
G97 S1600 M03
G54 G0 X0 Z.1
M08
G83 Z-1.639 R.1 Q.15 F.003
G80
M09
G53 G0 Z0
G53 G0 X0
M01

N9 (T9 TAP DRILL, .56 FULL DIA + .102 POINT)
G0 G18 G20 G40 G80 G99
T0909
G97 S900 M03
G54 G0 X0 Z.1
M08
G83 Z-.662 R.1 Q.2 F.005
G80
M09
G53 G0 Z0
G53 G0 X0
M01

N10 (T10 TAP 1/8-27 NPT)
G0 G18 G20 G40 G80 G99
T1010
M05 (G84 STARTS THE SPINDLE)
G97 S250
G54 G0 X0 Z.2
M08
G84 Z-.47 R.2 F.037037
G80
M09
G53 G0 Z0
G53 G0 X0
M05
M30
%
```
