# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CNC-STD-03\_RevE\_mill\_programming.docx

[Open the file](inputs/CNC-STD-03_RevE_mill_programming.docx) · Word document, 39 KB

#### Mill Programming Standard, Haas VMCs

Applies to VF-2 \#1, VF-3SS \#2 and VF-3SS \#3 (all Next Generation Control). The point is that anybody on any shift can pick up a program, read it, and restart it at a tool.

##### 1. Files

- One file per part number, named by O number: O04388.nc. Plain text, upper case, % on the first and last line.

- Everything the program needs is in that file. Local subprograms (M97 / M99) are fine. No M98 to another program.

- No macro variables in production programs.

##### 2. Header

- O number with part number and rev. Then customer, description, work order, machine, material and blank size, fixture, G54 location, programmer initials and date.

- List every tool the program uses, with H and D numbers. Do not list tools it does not use.

##### 3. Each tool

- Starts with an N number and a comment saying what it does. N100, N200, N300 and so on. Other lines do not need N numbers.

- Safe line first: G00 G17 G20 G40 G49 G80 G90. Then tool change, spindle, G54 with X and Y, then G43 with H. Operator must be able to restart at any N number.

- If the same tool does roughing and finishing, give each its own N number.

- Approach and retract at Z2. Come down to R.1 once you are over the work.

- Stage the next tool on the line after the tool change.

- Ends with air off, spindle off, G53 Z0, M01.

##### 4. Coolant

- Acetal, UHMW and nylon change parts run DRY with air. M83 on, M84 off. No M08 or M88 on these.

- Aluminum and stainless: M08.

##### 5. Milling

- Program the part line, not the tool center. Use G41 / G42 on every finished wall and let the D offset do the work.

- H number = tool number. D number = tool number for finish, tool number + 20 for rough or chamfer.

- Turn comp on and off with a G01 move, off the part, at least one tool radius long. Never on an arc.

- Arc on and arc off the finished wall. No plunging, stopping or Z moves against a finished wall.

- Climb cut finish passes.

- Arcs use I and J. No R arcs. Four places, always with a decimal point.

- G12 / G13 circular pocketing is OK for round bores.

##### 6. Holes

- Canned cycles: G82 spot and C'bore, G81 / G83 drill (peck when the tool list gives one), G84 rigid tap, G85 ream. Cancel with G80.

- G84 feed = RPM / TPI, written out to one decimal or better.

- Depth is to the full diameter. Add the drill point on thru holes.

##### 7. Engraving

- G47 P0 with the text in parentheses. Text exactly as on the print.

##### 8. Program stops

- When the operator has to touch the work: air off, spindle off, G53 Z0, G53 Y0 to bring the table forward, then M00.

- Comment right before the M00 saying what to do. Keep it short enough to read on the screen.

Example:

> M84  
> G00 Z2. M05  
> G53 G49 Z0.  
> G53 Y0.  
> (\*\*\* FLIP PART, STAMPED SIDE DOWN \*\*\*)  
> (\*\*\* TORQUE CLAMPS 25 FT-LB \*\*\*)  
> M00

##### 9. End of program

- G53 Z0, G53 Y0, M30, %.

##### Revisions

| Rev | Change                                            | Date       |
|-----|---------------------------------------------------|------------|
| E   | Added NGC auto air codes, dropped M08 on plastics | 09/15/2025 |
| D   | Added G47 engraving, retired DXF stick fonts      | 03/03/2024 |
| C   | D + 20 rule for roughing                          | 06/20/2022 |

## FX-2231\_setup\_sheet.pdf

[Open the file](inputs/FX-2231_setup_sheet.pdf) · PDF, 42 KB

```
FX-2231  STARWHEEL SUBPLATE - SETUP SHEET
Trout River Change Parts, Inc.   VF-3SS #2 or #3    Rev C   10/06/25   N. Tesfaye
+X
+Y
13.50 BLANK (SQ)
4X CORNER CLAMP. Keep out beyond X±5.25 / Y±5.25
in each corner. TOP OF STUD Z+1.10
CENTER CLAMP, Ø5.00 washer. Goes on at the M00.
TOP OF BOLT HEAD Z+1.05
Wheel Ø11.500 (ref)
8X Ø.75 relief, .75 deep, under hub holes
PLAN
SUBPLATE
SPOILBOARD .75
BLANK .750
Z0
ELEVATION (center clamp on)
SETUP
1. Blank against the two stop pins, 4 corner clamps, 25 ft-lb. Stays clamped the whole cycle.
2. Pick up G54 X0 Y0 off the center bushing, Z0 off the top of the blank.
3. Program runs holes, bore, slots and engraving first, then stops at M00.
4. At M00: blow off chips, drop locating plug in the Ø2.500 bore, center clamp on, 35 ft-lb.
5. Profile runs with corner clamps AND center clamp on. Corner clamps hold the
    leftover frame so it can't grab the cutter.
6. With the center clamp on, nothing crosses the hub lower than Z+1.50.
7. Table forward at M00 and at end of program so you can reach it.
Subplate X0 Y0 sits near mid-table. All ±7.5 in. of X and Y travel from center is clear of doors and probes.
```

## O04388.nc

[Open the file](inputs/O04388.nc) · machine code (G-code), 2 KB

```
%
O04388 (NG-4102 REV A)
(CUST: DEVIL'S ELBOW BREWING)
(DESC: SPACER, NECK GUIDE, 750ML)
(WO: 26-0187)
(MACH: VF-3SS 2)
(MATL: ACETAL NAT, .500 PLANED, BLANK 5.75 X 3.75)
(FIXT: FX-2108 VACUUM)
(G54: X0 Y0 = CENTER OF PART, Z0 = TOP OF BLANK)
(PROG: NT  01/21/26)
(TOOLS)
(T1  1/2 X 90 SPOT/CHAMFER   H01 D21)
(T3  11/32 DRILL .344        H03)
(T9  1/2 2FL UPCUT           H09 D09 D29)
(T10 60 DEG ENGRAVER         H10)

N100 (SPOT 4 HOLES)
G00 G17 G20 G40 G49 G80 G90
T1 M06 (SPOT)
T3
S6000 M03
G54 G00 X2. Y1.
G43 H01 Z2.
M83
Z.1
G99 G82 X2. Y1. Z-.18 R.1 P100 F30.
X-2.
Y-1.
X2.
G80
M84
G00 Z2. M05
G53 G49 Z0.
M01

N200 (DRILL 4X .344 THRU)
G00 G17 G20 G40 G49 G80 G90
T3 M06 (.344 DRILL)
T10
S3500 M03
G54 G00 X2. Y1.
G43 H03 Z2.
M83
Z.1
G99 G83 X2. Y1. Z-.63 Q.25 R.1 F35.
X-2.
Y-1.
X2.
G80
M84
G00 Z2. M05
G53 G49 Z0.
M01

N300 (ENGRAVE P/N)
G00 G17 G20 G40 G49 G80 G90
T10 M06 (ENGRAVER)
T9
S10000 M03
G54 G00 X-1.2 Y-.1
G43 H10 Z2.
M83
Z.1
G47 P0 X-1.2 Y-.1 Z-.01 R.1 I0. J.188 E10. F25. (NG-4102 750ML)
M84
G00 Z2. M05
G53 G49 Z0.
M01

N400 (ROUGH OUTSIDE, .015/SIDE STOCK)
G00 G17 G20 G40 G49 G80 G90
T9 M06 (1/2 EM)
S10000 M03
G54 G00 X-.3 Y2.1
G43 H09 Z2.
M83
Z.1
G00 X-.3 Y2.1
G01 Z-.26 F30.
G41 D29 X-.3 Y1.8 F150.
G03 X0. Y1.5 I.3 J0.
G01 X2.
G02 X2.5 Y1. I0. J-.5
G01 Y-1.
G02 X2. Y-1.5 I-.5 J0.
G01 X-2.
G02 X-2.5 Y-1. I0. J.5
G01 Y1.
G02 X-2. Y1.5 I.5 J0.
G01 X.05
G03 X.35 Y1.8 I0. J.3
G01 G40 X.35 Y2.1
G00 Z.1
G00 X-.3 Y2.1
G01 Z-.52 F30.
G41 D29 X-.3 Y1.8 F150.
G03 X0. Y1.5 I.3 J0.
G01 X2.
G02 X2.5 Y1. I0. J-.5
G01 Y-1.
G02 X2. Y-1.5 I-.5 J0.
G01 X-2.
G02 X-2.5 Y-1. I0. J.5
G01 Y1.
G02 X-2. Y1.5 I.5 J0.
G01 X.05
G03 X.35 Y1.8 I0. J.3
G01 G40 X.35 Y2.1
G00 Z.1
M84
G00 Z2. M05
G53 G49 Z0.
M01

N500 (FINISH OUTSIDE)
G00 G17 G20 G40 G49 G80 G90
T9 M06 (1/2 EM)
T1
S10000 M03
G54 G00 X-.3 Y2.1
G43 H09 Z2.
M83
Z.1
G00 X-.3 Y2.1
G01 Z-.52 F30.
G41 D09 X-.3 Y1.8 F100.
G03 X0. Y1.5 I.3 J0.
G01 X2.
G02 X2.5 Y1. I0. J-.5
G01 Y-1.
G02 X2. Y-1.5 I-.5 J0.
G01 X-2.
G02 X-2.5 Y-1. I0. J.5
G01 Y1.
G02 X-2. Y1.5 I.5 J0.
G01 X.05
G03 X.35 Y1.8 I0. J.3
G01 G40 X.35 Y2.1
G00 Z.1
M84
G00 Z2. M05
G53 G49 Z0.
M01

N600 (CHAMFER TOP EDGE .030)
G00 G17 G20 G40 G49 G80 G90
T1 M06 (CHAMFER)
S8000 M03
G54 G00 X-.3 Y2.1
G43 H01 Z2.
M83
Z.1
G00 X-.3 Y2.1
G01 Z-.1 F30.
G41 D21 X-.3 Y1.8 F80.
G03 X0. Y1.5 I.3 J0.
G01 X2.
G02 X2.5 Y1. I0. J-.5
G01 Y-1.
G02 X2. Y-1.5 I-.5 J0.
G01 X-2.
G02 X-2.5 Y-1. I0. J.5
G01 Y1.
G02 X-2. Y1.5 I.5 J0.
G01 X.05
G03 X.35 Y1.8 I0. J.3
G01 G40 X.35 Y2.1
G00 Z.1
M84
G00 Z2. M05
G53 G49 Z0.
G53 Y0.
M30
%
```

## PS-4417\_process\_and\_tools.xlsx

[Open the file](inputs/PS-4417_process_and_tools.xlsx) · Excel workbook, 10 KB

**Sheet: Process**

| TROUT RIVER CHANGE PARTS, INC. |   |   |   |   |   |
|---|---|---|---|---|---|
| PROCESS SHEET PS-4417 REV B   -   SW-4417-U / SW-4417-L INFEED STARWHEEL PLATES |   |   |   |   |   |
| Work order | WO 26-0318 |   | Machine | VF-3SS #2 (Cell 2), NGC control, 12,000 rpm |   |
| Customer | Okeefe Springs Bottling, Line 2 filler |   | Fixture | FX-2231 starwheel subplate |   |
| Qty | 3 ea upper, 3 ea lower (2 sets + 1 spare) |   | Work offset | G54  X0 Y0 = wheel C/L   Z0 = top of planed blank |   |
| Material | Acetal copolymer, natural, lot per traveler |   | Prepared | A. Vargas  02/09/26  (Rev B: pocket R per ECN 26-014) |   |
| Op | Work center | Description | Tool | Plate | Notes |
| 10 | Saw / planer | Saw blanks 13.50 x 13.50. Plane both faces to .750 ±.005. |   | Both |   |
| 20 | VF-3SS #2 | CNC mill complete from top face, one clamping on FX-2231. Sequence below. |   | Both | One program per plate. One piece per cycle. |
| 20.1 |   | Spot 6 bolt holes, 2 dowel holes and index mark. | T1 | Both | Lower: bolt and dowel C'sinks come from the spot. Upper: bolt spots get C'bored away, keep them under Ø.34. |
| 20.2 |   | Drill 6x bolt holes thru. | T3 / T2 | U / L | Upper Ø.344 = T3.  Lower Ø.257 tap drill = T2. |
| 20.3 |   | Drill 2x dowel holes thru, then ream. | T4, T5 | Both |   |
| 20.4 |   | C'bore 6x. | T6 | U |   |
| 20.5 |   | Rigid tap 6x 5/16-18 thru. | T7 | L | Full thread out the bottom. |
| 20.6 |   | Mill Ø2.500 center bore. Rough .015/side, then finish. | T9 | Both | Clear it all to chips. No loose slug. |
| 20.7 |   | Mill 3x slots thru. Rough down the middle, then finish the walls. | T9 / T8 | U / L | Upper .750 slots = T9.  Lower .406 slots = T8. |
| 20.8 |   | Engrave part number and bottle size. | T10 | Both | Text per print. |
| 20.9 |   | M00. Operator adds center clamp on FX-2231. Corner clamps stay on. |   | Both | See FX-2231 sheet for clamp heights. |
| 20.10 |   | Rough 12-pocket profile, .015/side stock, 2 depths. | T9 | Both | D29 |
| 20.11 |   | Finish profile, full depth, one pass, climb. | T9 | Both | D09. Bottle contact surface, no witness in the pockets. |
| 20.12 |   | Chamfer top edge of profile .030. | T1 | Both | D21, tip at Z-.100 gives .030. |
| 30 | Bench | Deburr by hand, bottom edges and holes. |   | Both |   |
| 40 | Inspection | Bore, dowels, C'bore depth, GO/NO-GO, pocket with Ø2.655 disc gage. |   | Both | First piece of each. |
| 50 | Assembly | Assemble with 6x standoff SO-310. Bag and tag. |   |   |   |
| Z depths: end mills break thru to Z-.775 (spoilboard, never past Z-.800). Drills, reamer and tap may go to Z-1.35, the subplate is relieved under all 8 hub holes. |   |   |   |   |   |
| Max depth of cut in acetal:  T9  .390   T8  .260.   Deeper than that they pull and leave fuzz. |   |   |   |   |   |
| Blanks are planed so do not face the top. |   |   |   |   |   |

**Sheet: Tools**

| TROUT RIVER CHANGE PARTS, INC. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| TOOL LIST  -  VF-3SS #2 CAROUSEL AS OF 02/09/26 |   |   |   |   |   |   |   |   |   |
| Tool | Description | Flutes | Flute length | H | D | RPM | Feed IPM (cutting) | Feed IPM (plunge) | Notes |
| T1 | 1/2 x 90° carbide spot / chamfer mill | 2 | .50 | H01 | D21 | 6000 spot / 8000 chamfer | 80. | 30. | Spot at 6000, plunge feed, .1 sec dwell |
| T2 | Letter F drill, .257, 118° | 2 | 2.75 | H02 |   | 4000 |   | 36. | Peck .200 |
| T3 | 11/32 drill, .344, 118° | 2 | 3.00 | H03 |   | 3500 |   | 35. | Peck .250 |
| T4 | 15/64 drill, .2344, 118° | 2 | 2.60 | H04 |   | 4000 |   | 32. | Peck .200 |
| T5 | .2500 reamer, straight flute, .06 lead | 6 | 1.50 | H05 |   | 1000 |   | 15. | New 01/22. Runs +.0002 in acetal. Feed in, feed out |
| T6 | C'bore .531 w/ .344 pilot, pilot .50 long | 3 | .80 | H06 |   | 800 |   | 6. | Dwell .3 sec at depth |
| T7 | 5/16-18 H5 plug tap, spiral point | 2 | 1.12 | H07 |   | 900 |   |   | Rigid. Dry. Lead is 4 threads |
| T8 | 5/16 upcut end mill for plastic | 2 | .88 | H08 | D08 | 12000 | 90. | 25. | Center cutting |
| T9 | 1/2 upcut end mill for plastic | 2 | 1.00 | H09 | D09 / D29 | 10000 | 150. rough / 100. finish | 30. | Center cutting. Rough and finish with the same tool |
| T10 | 60° engraver, .010 tip | 1 | .25 | H10 |   | 10000 | 25. | 10. | Letters .010 deep |
| T11 | 3.0 face mill, 45° | 5 |   | H11 | D11 |   |   |   | Standing tool, not used this job |
| T12 | 1/4 carbide end mill, alum. | 3 | .75 | H12 | D12 |   |   |   | Standing tool, not used this job |
| T13 | 3/8-16 spiral point tap | 3 | 1.25 | H13 |   |   |   |   | Standing tool, not used this job |
| T24 | Renishaw spindle probe |   |   | H24 |   |   |   |   | Leave in |

**Sheet: D offsets**

| TROUT RIVER CHANGE PARTS, INC. |   |   |   |
|---|---|---|---|
| CUTTER COMP VALUES SET ON CONTROL  (Setting 40 = DIAMETER, wear 0) |   |   |   |
| Offset | Value (dia) | Tool | Use |
| D08 | 0.3125 | T8 | Finish, size |
| D09 | 0.5 | T9 | Finish, size |
| D21 | 0.14 | T1 | Chamfer, .030 x 45° with tip at Z-.100 |
| D28 | 0.3325 | T8 | Rough, leaves .010 per side |
| D29 | 0.53 | T9 | Rough, leaves .015 per side |
| Operator trims size at the control with wear. Program to the print. |   |   |   |

## SW-4417-L\_RevB.dxf

[Open the file](inputs/SW-4417-L_RevB.dxf) · CAD drawing (DXF), 20 KB

```
Drawing with 19 objects on the layers 0, Defpoints, PROFILE, HOLES, CBORE, SLOTS, CENTER, TEXT
Text in the drawing:
SW-4417-L 500ML
SW-4417-L REV B  1:1  TOP FACE VIEW  0,0 = BORE CL
```

## SW-4417-U\_RevB.dxf

[Open the file](inputs/SW-4417-U_RevB.dxf) · CAD drawing (DXF), 21 KB

```
Drawing with 25 objects on the layers 0, Defpoints, PROFILE, HOLES, CBORE, SLOTS, CENTER, TEXT
Text in the drawing:
SW-4417-U 500ML
SW-4417-U REV B  1:1  TOP FACE VIEW  0,0 = BORE CL
```

## SW-4417\_RevB.pdf

[Open the file](inputs/SW-4417_RevB.pdf) · PDF, 97 KB

```
--- page 1 of 2 ---
8
8
7
7
6
6
5
5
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
C
C
D
D
SW-4417-U 500ML
+X
+Y
A
A
Ø2.500 +.002/-.000
THRU
6X Ø.344 THRU
C'BORE Ø.531 x .312 +.010/-.000 DP
EQ SP ON Ø4.500 B.C.
2X Ø.2500 +.0005/-.0000 REAM THRU
ON Ø4.500 B.C., 180° APART
C'SINK 90° TO Ø.27
3X .750 WIDE SLOT THRU
FULL R ENDS, ON Ø7.000 B.C.
120° APART
INDEX MARK Ø.125 x 90° SPOT
4.300 ABOVE C/L, POCKET #1
ENGRAVE SW-4417-U 500ML
TOP FACE, .188 HIGH x .010 DP
START X-1.400 Y-3.600
30°
30° TYP
20°
120°
Ø11.500 ±.010
Ø12.000 POCKET C/L
TOP FACE VIEW   SCALE 1:2
.750 ±.005
.030 ±.010 x 45°
TOP EDGE, ALL AROUND
POCKET PROFILE
SECTION A-A   SCALE 1:2
12X R1.330 ±.005
24X R.125 TANGENT
Ø2.590 BOTTLE REF
Ø12.000
DETAIL B - POCKET #1 (TOP)   SCALE 1:1
NOTES:
1. MATL: ACETAL COPOLYMER, NATURAL WHITE, FDA. 3/4 SHEET PLANED TO .750 ±.005.
2. UPPER PLATE OF STARWHEEL ASSY SW-4417. POCKET PROFILE COMMON TO BOTH PLATES.
3. PROFILE, HOLES AND SLOTS BASIC TO BORE C/L. SEE DXF FOR PROFILE NODES.
4. BREAK ALL OTHER EDGES .005-.015 BY HAND. NO BURRS, NO FUZZ.
5. TOL UNLESS NOTED: .XXX ±.005   .XX ±.010   ANGLES ±0.25°
6. BOTTLE: 500 ML SPORT CAP, CUSTOMER DWG OS-500-11.
REV
DESCRIPTION
DATE
BY / CHK
B
POCKET R WAS 1.310, NEW 500 ML BOTTLE (ECN 26-014)
02/04/26
DC / DW
A
SHOP RELEASE
11/18/25
DC / DW
TROUT RIVER CHANGE PARTS, INC.
JACKSONVILLE, FLORIDA
TITLE
PLATE, UPPER, INFEED STARWHEEL, 12 POCKET
MATERIAL
ACETAL, NAT.
CUSTOMER
OKEEFE SPRINGS BOTTLING - LINE 2 FILLER
SIZE / SCALE
B   1:2
DRAWN
D. CONTRERAS  11/14/25
CHECKED
D. WOODS  02/04/26
ASSY
SW-4417
SHEET
1 OF 2
PART NUMBER
SW-4417-U
REV
B
CAD FILE
SW-4417-U_RevB.dxf

--- page 2 of 2 ---
8
8
7
7
6
6
5
5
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
C
C
D
D
SW-4417-L 500ML
+X
+Y
A
A
Ø2.500 +.002/-.000
THRU
6X 5/16-18 UNC-2B THRU
TAP DRILL Ø.257, C'SINK 90° TO Ø.34
EQ SP ON Ø4.500 B.C.
2X Ø.2500 +.0005/-.0000 REAM THRU
ON Ø4.500 B.C., 180° APART
C'SINK 90° TO Ø.27
3X .406 WIDE SLOT THRU
FULL R ENDS, ON Ø7.000 B.C.
120° APART
INDEX MARK Ø.125 x 90° SPOT
4.300 ABOVE C/L, POCKET #1
ENGRAVE SW-4417-L 500ML
TOP FACE, .188 HIGH x .010 DP
START X-1.400 Y-3.600
30°
30° TYP
20°
120°
Ø11.500 ±.010
Ø12.000 POCKET C/L
TOP FACE VIEW   SCALE 1:2
.750 ±.005
.030 ±.010 x 45°
TOP EDGE, ALL AROUND
POCKET PROFILE
SECTION A-A   SCALE 1:2
12X R1.330 ±.005
24X R.125 TANGENT
Ø2.590 BOTTLE REF
Ø12.000
DETAIL B - POCKET #1 (TOP)   SCALE 1:1
NOTES:
1. MATL: ACETAL COPOLYMER, NATURAL WHITE, FDA. 3/4 SHEET PLANED TO .750 ±.005.
2. LOWER PLATE OF STARWHEEL ASSY SW-4417. POCKET PROFILE COMMON TO BOTH PLATES.
3. PROFILE, HOLES AND SLOTS BASIC TO BORE C/L. SEE DXF FOR PROFILE NODES.
4. BREAK ALL OTHER EDGES .005-.015 BY HAND. NO BURRS, NO FUZZ.
5. TOL UNLESS NOTED: .XXX ±.005   .XX ±.010   ANGLES ±0.25°
6. BOTTLE: 500 ML SPORT CAP, CUSTOMER DWG OS-500-11.
REV
DESCRIPTION
DATE
BY / CHK
B
POCKET R WAS 1.310, NEW 500 ML BOTTLE (ECN 26-014)
02/04/26
DC / DW
A
SHOP RELEASE
11/18/25
DC / DW
TROUT RIVER CHANGE PARTS, INC.
JACKSONVILLE, FLORIDA
TITLE
PLATE, LOWER, INFEED STARWHEEL, 12 POCKET
MATERIAL
ACETAL, NAT.
CUSTOMER
OKEEFE SPRINGS BOTTLING - LINE 2 FILLER
SIZE / SCALE
B   1:2
DRAWN
D. CONTRERAS  11/14/25
CHECKED
D. WOODS  02/04/26
ASSY
SW-4417
SHEET
2 OF 2
PART NUMBER
SW-4417-L
REV
B
CAD FILE
SW-4417-L_RevB.dxf
```
