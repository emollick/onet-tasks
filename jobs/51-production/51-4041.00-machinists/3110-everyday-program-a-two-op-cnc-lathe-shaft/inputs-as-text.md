# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BV-3318-04\_RevC\_stub\_shaft.pdf

[Open the file](inputs/BV-3318-04_RevC_stub_shaft.pdf) · PDF, 37 KB

```
2.000 ±.010
1.500 ±.005
1.500 ±.005
2.50 KEYWAY
.25
4.500 ±.005
(6.000) REF
9.500 ±.010
.06 x 45°
TAPER .750 ±.003 PER FT ON DIA
GAGE DIA Ø1.5000 ±.0010 AT COLLAR FACE (Z = 2.000)
63 FINISH.  BLUE TO GAGE TG-118, 75% MIN CONTACT
Ø1.750 ±.003
.03 x 45°
COLLAR, 2 PL
Ø1.3787 / 1.3781  GRIND  (35mm k6)
16 FINISH     -A-
.03 x 45° AFTER GRIND
Ø1.2500 / 1.2490   63 FINISH
↗ .002 TIR TO A
.03 x 45°
1.000-12 UNF-2A
MAJOR .998 / .987
P.D. .9441 / .9382
CHAM .08 x 45°
#5 CENTER DRILL, 60°
Ø.40 ±.02 AT FACE
1/2-13 UNC-2B
1.00 MIN FULL THD
27/64 DRILL x 1.38 ±.03
DEEP TO FULL DIA
CSK 60° x Ø.56 ±.01
(GRIND CENTER)
ROLL END
DRIVE END
A
B
C
D
D
DETAIL A   SCALE 4:1
.125 ±.005
Ø1.340 ±.005
COLLAR FACE: 63 FIN,
TURNED, NOT GROUND
DETAIL B   SCALE 4:1
.063 / .068
.675 / .680 FROM COLLAR FACE
Ø1.299 / 1.289
DETAIL C   SCALE 4:1
.188 ±.005
Ø.870 ±.005
.250 / .252
1.112/1.107
SECTION D-D   1:1
NOTES:
1. MATERIAL: ASTM A311 CL B GR 1144 (STRESSPROOF), 2.000 DIA C.D. BAR.
2. GRIND JOURNAL A BETWEEN CENTERS. LEAVE CENTERS IN PART.
3. TAPER TO BE .002 TIR MAX TO JOURNAL A.
4. INSIDE CORNERS R.03 MAX WHERE NO UNDERCUT IS SHOWN.
5. BREAK ALL OTHER SHARP EDGES .005-.015.
REV
DESCRIPTION
BY
DATE
A
RELEASED
BP
03/11/13
B
MATL WAS 1045; THD WAS 1.000-14 UNS
BP
06/02/17
C
ADDED RING GROOVE (DET B), SNAP RING WAS SET COLLAR
BP
09/22/26
BLUE VALLEY MILL & ROLL SERVICE
E. 23RD ST., KANSAS CITY, MO 64127
TITLE
SHAFT, STUB, FEED ROLL - DRIVE END
DRAWING NO.
BV-3318-04
REV
C
SCALE
1:1 U.O.S.
SHEET
1 OF 1
TOLERANCES U.O.S.:  .XX ±.01   .XXX ±.005   ANGLES ±1/2°   FINISH 125
DRAWN: B. PATEL   03/04/13        DIMENSIONS IN INCHES        USED ON: 10 x 42 ROLL STAND FEEDER
```

## BV-F12\_setup\_sheet\_blank.xlsx

[Open the file](inputs/BV-F12_setup_sheet_blank.xlsx) · Excel workbook, 7 KB

**Sheet: OP \_\_**

| BLUE VALLEY MILL &amp; ROLL SERVICE  -  CNC LATHE SETUP SHEET |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Form BV-F12  rev 3 |   |   |   |   |   |   |
| PART / REV |   |   | WO |   | OP |   |
| PART NAME |   |   | QTY |   | PROGRAM |   |
| MATERIAL |   |   | MACHINE |   | BY / DATE |   |
| STOCK |   |   | MAX RPM |   | EST CYCLE, MIN |   |
| WORKHOLDING |   |   |   |   |   |   |
| JAWS / BORE |   |   |   |   |   |   |
| LOCATES ON |   |   |   |   |   |   |
| GRIP LENGTH |   |   |   |   |   |   |
| STICKOUT |   |   |   |   |   |   |
| PRESSURE |   |   |   |   |   |   |
| TAILSTOCK |   |   |   |   |   |   |
| WORK OFFSET |   |   |   |   |   |   |
| Z0 / G54 |   |   |   |   |   |   |
| TOOLS (in order used) |   |   |   |   |   |   |
| STA | OFFSET | TOOL | WHAT IT DOES | NOSE R / TIP | TOUCH-OFF | NOTES |
| FIRST PIECE CHECKS |   |   |   |   |   |   |
| FEATURE | TOOL | PRINT / TRAVELER LIMITS | PROGRAMMED | ACTUAL | GAGE | NOTES |
| OPERATOR NOTES |   |   |   |   |   |   |

## BV-S07\_ST20\_programming\_standard.docx

[Open the file](inputs/BV-S07_ST20_programming_standard.docx) · Word document, 38 KB

#### ST-20 Lathe Programming Standard

Blue Valley Mill & Roll Service. Applies to every program that goes in the ST-20, hand written or posted. O02954 is a good one to copy from.

##### 1. The machine

| Machine            | Haas ST-20, 2018, NGC control, 2-axis, 12-station turret. No live tools, no Y, no sub-spindle. |
|--------------------|------------------------------------------------------------------------------------------------|
| Spindle            | 4000 rpm max, 20 hp                                                                            |
| Max rpm we program | 2500 in the chuck only. 2000 with the tailstock up.                                            |
| Units              | Inch, diameter programming, feed per rev (G20, G99)                                            |
| Tailstock          | M21 forward to hold point, M22 back                                                            |
| Offsets            | G54 only. Tool number and offset number always match (T303).                                   |

##### 2. File and header

- One program per op. File name is the O number, .nc, plain text, upper case, % at top and bottom.

- O numbers come off the traveler.

- Header lists: part, rev and op; programmer, date and WO; material and stock; how it is held and stickout; where Z0 is; every tool in the program with nose radius where it has one.

##### 3. Tool blocks

- Each tool starts with an N number and a comment, and has to be restartable by itself: home, safe line (G20 G18 G40 G80 G99), tool, G54, G50 clamp, spindle, approach.

- Home with G53 G00 X0. first, then G53 G00 Z0. on its own line. Never both on one line, the tailstock is in the way.

- Come in Z first, then X. Leave X first, then Z. Start in G97, switch to G96 once you are down at the part, back to G97 before you go home.

- G97 for all hole work and threading.

- M01 between tools. M30 at the end.

##### 4. Cutting

- Z0 is the finished face of the end being cut.

- Program the middle of the tolerance. If the traveler gives a different size for an op, the traveler size is the one to program.

- Canned cycles are good: G71 / G70, G76, G83, G84 (rigid tap is on). One-line Haas format.

- Rough leaves .020 on diameter and .005 on faces for T02.

- Nose radius comp (G42 on the OD) on every finish pass that has a chamfer, taper or radius in it. Turn it on in the approach and off after you are clear.

- Dwell about a turn or two at the bottom of every groove.

- Nothing goes past the jaw face. Keep .10 minimum to the jaws on the last cut.

- First piece: the operator puts +.010 in X wear on T02, measures, and brings it in. Do not build that into the program.

##### 5. Tailstock jobs

- Face and center with the tailstock back. Then M05, M00 with a comment so the operator can blow out the center, then M21.

- Nothing but OD tools in the cut after M21.

- M22 after the last tool is home and before M30.

##### 6. Setup sheet

- Form BV-F12, one tab per op. The operator sets up from it without the programmer there, so fill in every box that applies: jaw bore and depth, what the part seats on, grip, stickout, tailstock, Z0.

- List every tool in the order it runs.

- First piece checks: every size the op makes, with limits, what was programmed, and the gage.

## O02954.nc

[Open the file](inputs/O02954.nc) · machine code (G-code), 1 KB

```
%
O02954 (BV-2207-11 REV A  PIN GATE PIVOT  OP 20)
(PROG P JOHNSON  08-19-26  WO 26-1102)
(MATL 1018 CD 1.000 RD X 3.62 SAW CUT)
(HOLD 3-JAW HARD JAWS  3.00 STICKOUT)
(G54 Z0 = FINISHED FACE  .06 FACE STOCK)
(T01 CNMG 432 ROUGH  .0313 R)
(T02 DNMG 431 FINISH .0156 R)
(T03 .125 OD GROOVE  Z AT CHUCK SIDE EDGE)
(RAN 40 PCS 08-24-26  NO CHANGES)

N1 (T01 ROUGH FACE AND TURN)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T101
G54
G50 S2500
G97 S2000 M03
G00 Z.1 M08
X1.1
G96 S600
Z.005
G01 X-.063 F.008
G00 Z.1
X1.1
G71 P100 Q110 U.02 W.005 D.08 F.012
N100 G00 X.428
G01 X.748 Z-.06 F.005
Z-2.5
N110 X1.06
G97 S2000
G53 G00 X0. M09
G53 G00 Z0.
M01

N2 (T02 FINISH FACE AND TURN)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T202
G54
G50 S2500
G97 S2500 M03
G00 Z.1 M08
X.9
G96 S750
Z0.
G01 X-.0313 F.005
G00 Z.1
G42 X1.1
G70 P100 Q110
G00 G40 X1.2
G97 S2000
G53 G00 X0. M09
G53 G00 Z0.
M01

N3 (T03 GROOVE .125 X .600 DIA)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T303
G54
G50 S2500
G97 S1500 M03
G00 Z-.437 M08
X.85
G96 S350
G01 X.6 F.003
G04 P0.2
G00 X.85
G97 S1500
G53 G00 X0. M09
G53 G00 Z0.
M05
M30
%
```

## ST20\_turret\_10-15-26.xlsx

[Open the file](inputs/ST20_turret_10-15-26.xlsx) · Excel workbook, 9 KB

**Sheet: TURRET**

| ST-20 TURRET LOADOUT |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| As of 10/15/26 6:40 AM - S. Jimenez. All stations RH holders, insert down, M03. |   |   |   |   |   |   |   |   |
| STA | OFFS | TOOL / HOLDER | INSERT / CUTTER | NOSE R | TIP DIR | Z TOUCH-OFF POINT | REACH / LIMIT | STATUS |
| T01 | 01 | OD rough, DCLNR-16-4D | CNMG 432, coated carb P25 | .0313 | 3 | tip | max DOC .15/side | in |
| T02 | 02 | OD finish, DDJNR-16-4D (93°) | DNMG 431, coated carb P15 | .0156 | 3 | tip | 27° max in-copy | in |
| T03 | 03 | OD groove, .125 wide | GRIP .125, flat bottom | .008 | - | chuck-side edge | .50 max depth/side | in |
| T04 | 04 | OD thread, 16ER holder | 16ER 12UN, full profile 60° | - | - | center of point | .067 point to either edge of insert | in - new edge 10/13 |
| T05 | 05 | OD ring groove, .065 wide | .065 full-width insert, sharp | .003 | - | chuck-side edge | .100 max depth/side | in - new 10/12 |
| T06 | 06 | Center drill, ER32 | #5 plain, HSS, 60° (3/16 pilot x 3/16 long, 7/16 body) | - | - | pilot tip | .60 stickout | in |
| T07 | 07 | Drill, ER32 | 27/64 cobalt jobber, 135° split point | - | - | point | 2.9 stickout | in |
| T08 | 08 | Rigid tap, ER32 tap collet | 1/2-13 H3 spiral flute, semi-bottoming, TiN | - | - | end of tap | 1.75 stickout | in |
| T09 | 09 | Countersink, ER32 | 3/4 x 60° 3-flute, .12 flat on nose | - | - | nose flat | 1.5 stickout | in |
| T10 | 10 | 3/4 boring bar, SCLCR | CCMT 32.51 | .0156 | 2 | tip | 3.5 reach | LEAVE IN - WO 26-1179 |
| T11 | 11 | (open) |   |   |   |   |   | empty |
| T12 | 12 | Work stop, 3/4 round |   | - | - | end |   | in |

**Sheet: SFM-IPR**

| STARTING SPEEDS / FEEDS - ST-20, FLOOD COOLANT |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SFM for speeds, IPR for feeds, DOC is per side. Back off if it talks.  P. Johnson, rev 02/26 |   |   |   |   |   |   |   |   |   |   |   |   |
| MATERIAL | ROUGH SFM | ROUGH IPR | ROUGH DOC | FINISH SFM | FIN IPR (125) | FIN IPR (63) | GROOVE .125 SFM / IPR | RING GRV .065 SFM / IPR | THREAD SFM | HSS / COB DRILL SFM / IPR | CTR DRILL + CSK SFM / IPR | TAP SFM |
| 1018 CD | 600 | 0.012 | 0.08 | 750 | 0.006 | 0.005 | 350 / .003 | 300 / .002 | 400 | 90 / .007 | 80 / .004 | 35 |
| 1045 HR | 500 | 0.012 | 0.1 | 650 | 0.006 | 0.004 | 325 / .003 | 275 / .002 | 375 | 75 / .007 | 70 / .004 | 30 |
| 1144 STRESSPROOF | 550 | 0.012 | 0.1 | 700 | 0.006 | 0.004 | 350 / .003 | 300 / .002 | 400 | 80 / .007 | 80 / .004 | 30 |
| 4140 PH (28-32 Rc) | 425 | 0.01 | 0.08 | 550 | 0.005 | 0.004 | 275 / .003 | 225 / .002 | 300 | 50 / .005 | 50 / .003 | 15 |
| 8620 | 500 | 0.012 | 0.1 | 650 | 0.006 | 0.004 | 325 / .003 | 275 / .002 | 375 | 70 / .006 | 70 / .004 | 30 |
| 303 SS | 450 | 0.01 | 0.08 | 600 | 0.006 | 0.004 | 275 / .003 | 225 / .002 | 300 | 65 / .006 | 60 / .003 | 20 |
| 316 SS | 350 | 0.01 | 0.07 | 450 | 0.005 | 0.004 | 200 / .003 | 175 / .002 | 225 | 40 / .005 | 40 / .003 | 12 |
| GREY IRON CL 30 | 400 | 0.014 | 0.1 | 500 | 0.008 | 0.006 | 225 / .004 | - | 250 | 80 / .009 | 70 / .005 | 30 |

**Sheet: HOLDING**

| WORKHOLDING ON THE ST-20 |   |
|---|---|
| ITEM | DETAIL |
| Chuck | 8" 3-jaw hydraulic. 2.06 ID drawtube, so 2" bar passes through. |
| Hard jaws | Serrated, .87 to 2.6 OD range, 1.50 grip depth. Normal pressure 250 psi on steel bar. |
| Soft jaws | Mild steel, 2.00 tall, 6 sets on the shelf uncut. Operator bores at the machine to the dims on the setup sheet, ring in place. 150-175 psi on finished diameters. |
| Spindle stop | Adjustable, inside drawtube, 3 to 14 in. from jaw face. Seats on OD faces or shoulders; also takes a 1-1/4 pad. |
| Live center | MT4 extended point, 60°. Point is .75 dia and stands 2.25 out from the 2.25 dia body. |
| Tailstock | Hydraulic. Operator sets the hold point and the force (about 300 lb on shafts under 1-1/2). |

## WO\_26-1187\_traveler.pdf

[Open the file](inputs/WO_26-1187_traveler.pdf) · PDF, 3 KB

```
BLUE VALLEY MILL & ROLL SERVICE
JOB TRAVELER
WO
26-1187
Part / Rev
BV-3318-04 / C
Customer
Plains Crown Milling, Salina KS
Name
Shaft, stub, feed roll - drive end
Cust PO
PC-70442
Qty
12 + 1 setup piece = 13
Released
10/12/26 R. Parker
Ship by
10/30/26
Material
1144 Stressproof, 2.000 CD rd, ht 8K2217
Machine, ops 20-30
Haas ST-20
Op
Dept
Instructions
Qty / initials / date
10
SAW
Cut 13 pcs 9.69 ±.03 long. Deburr ends.
13 ok M. Riley 10/14
20
ST-20
CNC turn roll end. PROGRAM O03420. Hold 2.000 bar in hard jaws. Face,
1/2-13 hole complete with 60° grind center, taper complete, collar OD complete
to size for its full length.
30
ST-20
CNC turn drive end. PROGRAM O03421. Soft jaws on collar OD, seat on the
taper-side collar face. Face to 9.500 length, center, bring up tailstock, turn to the
collar complete incl. both reliefs, ring groove and 1.000-12 thread. Turn bearing
journal 1.391 / 1.395 for grind. All other diameters to print.
40
MILL
Keyway 1/4 x 2.50 per print.
45
BENCH
Deburr. Chase threads if needed.
50
GRIND
Grind journal A between centers to print. Collar face is not ground.
60
INSP
100% journal, seat, thread, length. Blue taper to TG-118, record on 2 pcs.
70
SHIP
Oil, sleeve threads, crate.
Gages in the crib for this job
TG-118 taper ring gage, .750 TPF, 1.5000 large end.   1.000-12 UNF-2A go / no-go rings.   1/2-13 2B plug.   0-1, 1-2 mics; 0-1, 1-2
groove (blade) mics; 12" caliper; 12" height gage; 60° center gage.
```
