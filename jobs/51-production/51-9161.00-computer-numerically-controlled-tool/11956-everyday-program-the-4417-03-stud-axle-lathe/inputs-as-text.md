# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4417-03\_B\_stud\_axle.pdf

[Open the file](inputs/4417-03_B_stud_axle.pdf) · PDF, 9 KB

```
4
4
3
3
2
2
1
1
A
A
B
B
.375
2.125
1.250
(3.750)
1.06
1.60
TO FULL DIA
1.937 ±.003
Ø1.625
Ø.9990 / .9980
A
(BUSHING JOURNAL)
32
3/4-16 UNF-2A
TO RELIEF
.06 × 45°
.03 × 45°
.03 × 45° 2 PL
R.03 MAX
Ø.125 ONE SIDE
INTO AXIAL HOLE
Ø.188 × 1.60 DP
Ø.339 (LTR R) × .56 DP
C'SK 90° × Ø.43
1/8-27 NPT, GAGE FLUSH ±1 TURN
HEAD END VIEW
.002
A
UNDERSIDE OF HEAD
.005
A
HEAD O.D. AND THREAD P.D.
C
D
DETAIL C
SCALE 12:1
.046 / .049
Ø.940 ±.004
RETAINING RING
5100-100
DETAIL D
SCALE 6:1
.125
Ø.660
CORNERS R.015 MAX
NOTES:
1.  MATERIAL: AISI 1144 STRESSPROOF, C.D. ROUND, Ø1.750.
2.  REMOVE ALL BURRS. BREAK SHARP EDGES .005-.015 UNLESS SHOWN.
3.  CROSS HOLE MUST BREAK INTO AXIAL HOLE. BLOW CLEAR BEFORE FITTING GOES IN.
4.  FINISH: BLACK OXIDE AFTER MACHINING. DIMENSIONS APPLY BEFORE FINISH.
5.  CENTER DRILL PERMITTED IN THREAD END, Ø.25 MAX.
6.  MATES WITH BUSHING 4417-05 AND KEEPER NUT 3/4-16 (PURCHASED).
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
.XX  ±.01      .XXX  ±.005
ANGLES ±1°      FINISH 125 Ra
DRAWN   J. MOORE     06/02/26
CHECKED D. JACKSON   06/04/26
RELEASED  ECO 2619   06/23/26
THIRD ANGLE PROJECTION
CADIZ STAGE EQUIPMENT CO.
DALLAS, TEXAS
TITLE
STUD AXLE, TENSION FLOOR BLOCK
SIZE
B
DWG NO.
4417-03
REV
B
SHEET
1 OF 1
SCALE 2:1 EXCEPT AS NOTED        DO NOT SCALE DRAWING
REV
DESCRIPTION
DATE
A
INITIAL RELEASE (PURCHASED PART)
03/14/23
B
GREASE PORT WAS 1/4-28; ADDED RING GROOVE; NOW MAKE
06/23/26
```

## MC22\_tooling\_sheet.xlsx

[Open the file](inputs/MC22_tooling_sheet.xlsx) · Excel workbook, 8 KB

**Sheet: Turret M-C 22**

| M/C 22 HAAS ST-20   STANDING TOOLS |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checked 07/06/26 A. Evans. These stay in the turret. If you need something else, T11 is the pocket to swap. |   |   |   |   |   |   |
| Sta | Tool | Insert / size | Nose R or width | Tip dir | Reach / max | Notes |
| T1 | OD rough, 95° RH | CNMG 432 MR, P25 | 0.0312 | 3 |   | Faces and turns |
| T2 | OD finish, 93° RH | DNMG 431 PF, P15 | 0.0156 | 3 |   | Faces, turns, backs up to 25° |
| T3 | OD groove | .125 wide, R.008 corners | 0.125 |   | .250 deep | Set on left corner |
| T4 | Ring groove | .047 wide, square | 0.047 |   | .060 deep | Set on left corner. For 1 in. rings, .046 slot |
| T5 | OD thread RH | 16ER AG60, 48-8 TPI |   |   |   | .047 from left edge of insert to tip |
| T6 | Part off | .125 wide, neutral | 0.125 |   | 2.00 dia | Set on left corner. New blade 06/22 |
| T7 | Spot drill | 1/2 dia 90° carbide |   |   | .22 deep | Also does countersinks to .44 dia |
| T8 | Drill 3/16 (.1875) | Cobalt, 135° split point |   |   | 2.10 flute | Point length .039 |
| T9 | Drill ltr R (.339) | HSS, 118° point |   |   | 2.75 flute | Point length .102 |
| T10 | Tap 1/8-27 NPT | HSS, 4 flute |   |   |   | Tip at Z-.470 gages flush on this tap. Checked on 4402-11, AE |
| T11 | Boring bar 1/2 | CCMT 32.51 | 0.0156 | 2 | 2.00 reach | Min bore .60. Swap pocket |
| T12 | Bar stop | 3/4 dia, flat face |   |   |   | Set at the face |

**Sheet: Speeds and feeds**

| SPEEDS AND FEEDS BY MATERIAL, M/C 22 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SFM with G96, or RPM with G97 where marked. Feed is in/rev. D is depth per side, Q is peck. |   |   |   |   |   |   |   |   |   |
|   |   | 1018 CD |   | 1144 Stressproof |   | 4140 HT |   | 6061-T6 |   |
| Sta | Cut | Speed | Feed | Speed | Feed | Speed | Feed | Speed | Feed |
| T1 | Rough | 450 sfm | .010, D.080 | 550 sfm | .010, D.080 | 400 sfm | .008, D.060 | 1000 sfm | .012, D.100 |
| T1 | Rough facing | 450 sfm | .008 | 550 sfm | .008 | 400 sfm | .006 | 1000 sfm | .010 |
| T2 | Finish | 600 sfm | .004 | 700 sfm | .003 | 500 sfm | .003 | 1200 sfm | .004 |
| T3 | Groove .125 | 275 sfm | .003 | 300 sfm | .003 | 225 sfm | .002 | 600 sfm | .004 |
| T4 | Ring groove | 225 sfm | .002 | 250 sfm | .002 | 200 sfm | .0015 | 500 sfm | .002 |
| T5 | Thread | 700 rpm | D.012 | 800 rpm | D.012 | 600 rpm | D.010 | 1200 rpm | D.015 |
| T6 | Part off | 250 sfm | .003, .002 below .250 dia | 300 sfm | .003, .002 below .250 dia | 225 sfm | .002 | 500 sfm | .004, .002 below .250 dia |
| T7 | Spot / csk | 1000 rpm | .003 | 1200 rpm | .003 | 800 rpm | .002 | 2500 rpm | .004 |
| T8 | 3/16 drill | 1500 rpm | .003, Q.150 | 1600 rpm | .003, Q.150 | 1000 rpm | .002, Q.100 | 3000 rpm | .004, Q.200 |
| T9 | Ltr R drill | 800 rpm | .005, Q.200 | 900 rpm | .005, Q.200 | 600 rpm | .004, Q.150 | 2200 rpm | .007, Q.300 |
| T10 | 1/8-27 NPT | 200 rpm | lead | 250 rpm | lead | 150 rpm | lead | 400 rpm | lead |
| T11 | Bore | 400 sfm | .004, D.030 | 450 sfm | .004, D.030 | 350 sfm | .003, D.020 | 900 sfm | .005, D.040 |

## MS-07A\_setup\_sheet\_blank.xlsx

[Open the file](inputs/MS-07A_setup_sheet_blank.xlsx) · Excel workbook, 6 KB

**Sheet: OP \_\_**

| CADIZ STAGE EQUIPMENT CO.   LATHE SETUP SHEET |   |   |   |   | FORM MS-07A |
|---|---|---|---|---|---|
| Part no. / rev |   |   | Program no. |   |   |
| Description |   |   | Op |   |   |
| Work order / qty |   |   | Machine |   |   |
| Material / blank |   |   | Programmer / date |   |   |
| Workholding |   |   | Jaws / collet |   |   |
| G54 Z0 is |   |   | Jaw face is at Z |   |   |
| Stock or part past jaw face |   |   | Pieces per bar |   |   |
| TOOLS, IN ORDER OF USE |   |   |   |   |   |
| Station | Tool | Nose R or width | Speed | Feed | What it does |
| FIRST PIECE CHECKS |   |   |   |   |   |
| No. | Feature | Low limit | High limit | Check with | Remarks |
| OPERATOR NOTES |   |   |   |   |   |

## MS-07\_lathe\_programming\_standard.docx

[Open the file](inputs/MS-07_lathe_programming_standard.docx) · Word document, 40 KB

MS-07 Rev 6. Covers M/C 22 (Haas ST-20, next generation control, 12 station turret, 8 in. chuck). It is here so that anybody on either shift can pick up anybody else's program and run it.

#### 1. Files and header

- One file per operation, plain text, named with the O-number: O17710.nc. The O-number comes from the traveler.

- First and last line are %. Comments in parentheses, capitals only. No parentheses inside parentheses.

- Header gives part number, rev, op, machine and material, where Z0 is, where the jaws are, programmer and date, and the tool list.

- Inches, diameter programming, feed per rev (G99). Every tool starts with its own safe line so it can be restarted from the N-number. N-number matches the tool number.

#### 2. Zero and tool offsets

- G54 Z0 is the FINISHED face of the part for that op. Minus Z goes toward the chuck.

- Turning, drilling and tapping tools are set at the tip. Parting and grooving blades (T3, T4, T6) are set on the LEFT corner, the one toward the chuck. The right corner is the blade width in the plus direction.

- T5 is set at the thread tip. The insert carries .047 of body to the left of the tip. Keep it off the shoulder.

- Program to the middle of the print tolerance. The operator sizes with wear offsets.

- Nose radius and tip direction are in the offset page. Use G42 on finish profiles that have a chamfer or radius. G42 goes on the first line of the profile and G40 on the last, as in O17710.

#### 3. Speed limits

| **Setup**                                         | **G50 limit**                   |
|---------------------------------------------------|---------------------------------|
| Bar through the spindle, all turning and grooving | S2500                           |
| Second op in soft jaws, part already cut off      | S3000                           |
| Parting, any setup                                | S1500                           |
| Threading, drilling, tapping                      | G97, rpm from the tooling sheet |

SFM, feed and depth of cut come from the tooling sheet for the material. If you think a number on that sheet is wrong, tell Martha. Do not just change it in the program.

#### 4. Tool changes

- Go home before every index. From an outside cut, G53 G0 X0 and then G53 G0 Z0. From a hole, Z comes out first.

- Coolant on (M08) for every cutting tool, off before going home. M01 after every tool.

- Never rapid to a Z that is inside raw stock. Come in at Z.1 above the stock diameter, then move.

#### 5. Stock to leave

- Roughing leaves .020 on diameter and .005 on faces. Finish with T2.

- Facing goes past center by twice the nose radius, so there is no nub.

- Parting leaves .020 on the cut-off face for the second op to clean up.

#### 6. Cycles on this control

The ST-20 takes the one-line cycles. Two-line Fanuc G71 and G76 will alarm.

| **Cycle**  | **Form we use**        | **Notes**                                                                              |
|------------|------------------------|----------------------------------------------------------------------------------------|
| Rough turn | G71 P Q U W D F        | D is depth per side. First profile line moves X only.                                  |
| Finish     | G70 P Q                | Uses the feeds written inside the profile.                                             |
| Thread     | G76 X Z K D F A60      | X is minor diameter, K is thread height per side, D is first pass per side, F is lead. |
| Drill      | G81 Z R F, G83 Z R Q F | Q is peck. Cancel with G80. Z is the drill POINT.                                      |
| Tap        | G84 Z R F              | Rigid. F is lead. No M03 before it, the cycle starts the spindle.                      |

#### 7. Bar work

- Bars are 24 in. so nothing sticks out past the back of the spindle. No bar feeder. The bar is pulled by hand to the stop on T12.

- The program starts with T12 at X0 Z.030 and an M00. The .030 is what gets faced. Operator opens the chuck with the pedal, pulls the bar to the stop, clamps, closes the door and hits cycle start. One cycle, one part.

- Keep .25 to .40 between the left side of the parting blade and the jaws. Any less is a crash, any more is chatter.

- Last part in a bar must still have 1.5 in. of grip.

- Turn the biggest diameter past where the blade comes through, so you part a clean diameter.

- M36 catcher up before the part drops, M37 down after the blade is clear.

#### 8. Second op in soft jaws

- Seat the part on the jaw face, not just in the bore. Nothing cuts closer than .10 to the jaw face.

- If the first op already finished a diameter, do not skim it again.

#### 9. Setup sheet

- Every program gets one, on form MS-07A, one tab per op in one workbook. Name it with the part number: 4417-07_setup.xlsx.

- List only the tools the program calls. List every size the program makes under first piece checks, with the print limits.

#### Revisions

| **Rev** | **Date**   | **Change**                                  | **By** |
|---------|------------|---------------------------------------------|--------|
| 4       | 08/2023    | Dropped the old TL-1, M/C 22 only           | MS     |
| 5       | 01/2025    | Added catcher, M36 and M37                  | BN     |
| 6       | 03/16/2026 | 24 in. bars, stop moved to T12, form MS-07A | MS     |

## O17710.nc

[Open the file](inputs/O17710.nc) · machine code (G-code), 1 KB

```
%
O17710 (4417-07 KEEPER PIN OP10)
(PART NO 4417-07 REV C   OP 10)
(M/C 22 HAAS ST-20   1018 CD 1.000 DIA BAR 24 IN LG)
(G54 Z0 = FINISHED FACE, SHANK END)
(JAW FACE AT Z-2.85   BAR OUT 2.88)
(PROG B NGUYEN 02-11-25)
(03-04-25 BN  PART OFF FEED .004 TO .003, CHATTER)
(03-17-26 BN  BAR STOP NOW T12, 24 IN BARS)
(T1  CNMG 432 ROUGH)
(T2  DNMG 431 FINISH)
(T6  PART OFF .125 W, SET ON LEFT CORNER)
(T12 BAR STOP)

N12 (T12 BAR STOP)
G53 G0 X0
G53 G0 Z0
G0 G18 G20 G40 G80 G99
T1212
G97 M05
G54 G0 X0 Z1.
G1 Z.03 F.05
M00 (PULL BAR TO STOP, CLAMP, CLOSE DOOR)
G0 Z1.
G53 G0 X0
G53 G0 Z0
M01

N1 (T1 ROUGH FACE AND TURN)
G0 G18 G20 G40 G80 G99
T0101
G50 S2500
G96 S450 M03
G54 G0 X1.1 Z.1
M08
Z.005
G1 X-.0625 F.008
G0 Z.1
X1.05
G71 P100 Q110 U.02 W.005 D.08 F.01
N100 G0 G42 X.398
G1 Z0 F.004
X.498 Z-.05
Z-2.22
G2 X.558 Z-2.25 R.03
G1 X.898
X.938 Z-2.27
Z-2.61
N110 G40 X1.05
M09
G53 G0 X0
G53 G0 Z0
M01

N2 (T2 FINISH FACE AND TURN)
G0 G18 G20 G40 G80 G99
T0202
G50 S2500
G96 S600 M03
G54 G0 X.65 Z.1
M08
Z0
G1 X-.035 F.004
G0 Z.1
X1.05
G70 P100 Q110
M09
G53 G0 X0
G53 G0 Z0
M01

N6 (T6 PART OFF, LEAVES .020 ON HEAD)
G0 G18 G20 G40 G80 G99
T0606
G50 S1500
G96 S250 M03
G54 G0 X1.1 Z.1
M08
Z-2.583
G1 X.25 F.003
M36 (CATCHER UP)
G1 X-.02 F.002
G0 X1.2
M37 (CATCHER DOWN)
M09
G53 G0 X0
G53 G0 Z0
M05
M30
%
```

## WO-26-1187\_traveler.pdf

[Open the file](inputs/WO-26-1187_traveler.pdf) · PDF, 4 KB

```
CADIZ STAGE EQUIPMENT CO.
Shop Traveler
Work order
26-1187
Released
07/10/26 H. Jones
Part / rev
4417-03 Rev B
Due to stock
07/31/26
Description
STUD AXLE, TENSION FLOOR BLOCK
Qty to make
36 good, plus 1 for setup
Used on
4417 Tension floor block, 8 in. sheave
Job
S-2258 Garland ISD, two auditoriums
Material
1144 Stressproof CD rd 1.750 dia
Issue
8 bars at 24 in. Heat T40817
Op
Work center
Instructions
Program
Std
hr
Qty / by / date
05
SAW-3
Cut 1.750 rd to 24 in. lengths. Deburr ends to go through the
spindle.
.5
10
M/C 22
Haas ST-20
From bar. Face thread end, turn all diameters including head
OD, cut thread relief and ring groove, thread 3/4-16, part off
with .020 on the head face.
O17310
NEW
20
M/C 22
Haas ST-20
Soft jaws SJ-14, bored 1.000 dia x 2.00 deep, mouth relieved
for the fillet. Seat underside of head on the jaws. Face head to
length, chamfer, grease port and axial hole complete.
O17320
NEW
30
DRILL-2
Cross hole .125 with fixture DF-52. Break into axial hole.
1.2
40
BENCH
Deburr, wash, blow out grease passage.
1.0
50
OUTSIDE
Black oxide, Lamar Metal Finishing. Cert required.
60
QC
Final inspection, C. Cole. Sample 5, journal and thread 100%.
1.5
70
STOCK
Bag in pairs, bin F-14.
Planner notes
First time in house. Rev A studs were bought complete from a vendor, so there is no program or setup history for this part.
Ops 10 and 20 run back to back on M/C 22. Std hours for both to be filled in after the first run.
Grease fitting 1/8 NPT and retaining ring 5100-100 are installed at assembly. They are not on this order.
Scrap / rework log
Date
Op
Qty
Reason
By
```
