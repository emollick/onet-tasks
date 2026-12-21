# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dakota\_Hardcoat\_Quote\_26-0318.pdf

[Open the file](inputs/Dakota_Hardcoat_Quote_26-0318.pdf) · PDF, 4 KB

```
DAKOTA HARDCOAT & FINISHING
Moorhead, Minnesota   |   Hard anodize, Type II, chem film, passivate
Quote
26-0318
Date
March 4, 2026
Customer
Sheyenne Sampler Works, attn. Julia Walsh
Part
SS-4417-2 Rev C Drive Housing, 6061-T651, qty 24
Quoted by
Olga Martinez
Process
Item
Quoted
Specification
MIL-PRF-8625 Type III, Class 2 (dyed black), sealed hot DI water
Coating thickness
.0020 in. total, held .0018 to .0022 in. Eddy current readings on 3 parts per load, outside
face and floor of module pocket
Coverage
All surfaces. Solution flow in blind holes of this size is good; we agitate and see full
thickness to bottom
Pre-treatment
Non-etch clean and deoxidize. No measurable metal removed
Masking / plugs
None, per drawing note 2. If wanted later: $3.10 per hole, adds 3 working days
Racking
Titanium spring contacts on two of the .281 mounting holes. Expect small bare marks
inside those bores
Alloy / temper
One alloy per load. Do not mix 6061 with any other stock
Price
Qty
Each
Lot
24
$21.40
$513.60
Cert of conformance
$35.00
Total
$548.60
Conditions
1. Parts must arrive clean, deburred and free of layout dye, tape residue and marker. Sharp edges burn and chip in
hard coat; break them before shipping.
2. Pre-coat size of all features is the responsibility of the customer. We certify coating thickness, not finished part
dimensions. Type III cannot be stripped and recoated without loss of size.
3. Turnaround 5 working days from receipt. Our truck stops in Casselton Tuesdays and Fridays; slot held for Friday,
March 27.
4. Quote good 30 days.
```

## O04102.nc

[Open the file](inputs/O04102.nc) · machine code (G-code), 1 KB

```
%
O04102 (PROBE TIP FLANGE SS-2260 REV B)
(D CARPENTER  6-14-2019  LAST RUN 9-2025)
(G54 X0Y0 = CENTER OF PART, Z0 = TOP FINISHED FACE)
(STOCK 4.0 X 4.0 X .80 6061, 1.0 PARALLELS)
(D02 = .250 RADIUS)
G00 G17 G20 G40 G49 G80 G90
T1 M06 (3.0 FACE MILL)
G00 G54 X-3.7 Y-.9 S3000 M03
G43 H01 Z1. M08
Z0.
G01 X3.7 F45.
G00 Y.9
G01 X-3.7
G00 Z1. M09
G28 G91 Z0.
G90 M01
T2 M06 (1/2 3FL END MILL)
G00 G54 X0. Y0. S7000 M03
G43 H02 Z1. M08
Z.05
(1.500 PILOT BORE .375 DP, +-.005)
G13 Z-.375 I.24 K.75 Q.17 D02 F40.
G00 Z1. M09
G28 G91 Z0.
G90 M01
T4 M06 (3/8 X 90 SPOT)
G00 G54 X1.5 Y0. S5000 M03
G43 H04 Z1. M08
G99 G81 R.1 Z-.16 F15. L0
M97 P100
G80
G00 Z1. M09
G28 G91 Z0.
G90 M01
T16 M06 (5/16 DRILL)
G00 G54 X1.5 Y0. S4000 M03
G43 H16 Z1. M08
G99 G83 R.1 Z-.9 Q.25 F28. L0
M97 P100
G80
G00 Z1. M09
G28 G91 Z0.
G90 M01
T17 M06 (3/8-16 TAP, FLOAT HOLDER)
G00 G54 X1.5 Y0. S400 M03
G43 H17 Z1. M08
G99 G84 R.25 Z-.85 F25. L0
M97 P100
G80
G00 Z1. M09
G28 G91 Z0.
G90
G53 G00 Y0.
M30
N100 (4X ON 3.0 BC)
X1.5 Y0.
X0. Y1.5
X-1.5 Y0.
X0. Y-1.5
M99
%
```

## SM-210\_Module\_Outline.pdf

[Open the file](inputs/SM-210_Module_Outline.pdf) · PDF, 31 KB

```
NORTHPLAIN SENSING
SM-210 Grain Moisture / Temperature Module   |   Outline drawing OD-210 issue 3   |   August 2024
LABEL AREA
SM-210
2.230 ±.005
1.480 ±.005
R.188 +.010/-.000, 4 vertical corners
1.060 ±.010
R.04 max bottom edge
M12-5 pigtail, exits top
Mounting
•  Drop-in fit. Module sits flat on the pocket floor and is held by a .060 silicone pad under the customer cover.
•  Recommended pocket: 2.250 x 1.500, minimum depth 1.080. Allow .010 nominal clearance per side.
•  Housing: PBT, black. Potted. Mass 88 g.
•  Operating range -40 to +70 C. Output SDI-12.
•  Do not press, clamp or adhesive-bond the sides of the module.
Ordering
SM-210-05
0.5 m pigtail
SM-210-20
2 m pigtail
SM-210-H
High-temperature potting, dryer service
All dimensions inches. Northplain Sensing reserves the right to change specifications. OD-210-3
```

## SS-4417-2\_RevC.dxf

[Open the file](inputs/SS-4417-2_RevC.dxf) · CAD drawing (DXF), 40 KB

```
Drawing with 32 objects on the layers 0, Defpoints, SIDE_A, SIDE_B_FROM_SIDE_A, CENTER, TEXT
Text in the drawing:
SS-4417-2 REV C  DRIVE HOUSING  (ALL GEOMETRY VIEWED FROM SIDE A, PRINT NOMINALS)
0,0 = DATUM B / DATUM C CORNER.  PDF PRINT GOVERNS.
```

## SS-4417-2\_RevC\_Drive\_Housing.pdf

[Open the file](inputs/SS-4417-2_RevC_Drive_Housing.pdf) · PDF, 47 KB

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
SHEYENNE SAMPLER WORKS
CASSELTON, NORTH DAKOTA
THIRD ANGLE PROJECTION
DIMENSIONS IN INCHES
TITLE
DRIVE HOUSING, TRUCK PROBE SAMPLER
MATERIAL
6061-T651 PLATE
DRAWN
N. BEGAY  11/18/2025
DWG NO.
SS-4417-2
REV
C
CHECKED
J. WALSH  02/06/2026
SCALE
1:1 UNLESS NOTED (ANSI B)
SHEET
1 OF 2
A
A
B
B
TOP VIEW (SIDE A)
6.000 ±.010
1.625
4.250
4.000 ±.010
2.000
B
C
6X 1/4-20 UNC-2B
↧.625 MIN FULL THREAD
C'SINK Ø.28 X 90°
DRILL DEPTH: SEE NOTE 6
Ø.010
A
B
C
2X Ø.2500 +.0010/-.0000
↧.500 MIN FULL DIA.
Ø.003
A
D
B
O-RING GROOVE (.139 CORD)
SEE DETAIL D, SHEET 2
MODULE POCKET
2.250 X 1.500  ↧1.100
4X CORNER R.125
4X Ø.281 THRU
C'BORE Ø.438 ↧.270
SECTION A-A
1.500 ±.005
SEAT A
1.100
SEAT A: Ø1.8504 +.0010/-.0000 (47mm H7, 6005-2RS)
↧.480 +.005/-.000   32 µin   DATUM D
A
Ø1.200 ±.005 THRU
SEAT B: Ø1.3780 +.0010/-.0000 (35mm H7, 6202-2RS)
↧.433 +.005/-.000   32 µin
Ø.002
D
A
(SEAT B AXIS TO SEAT A AXIS)
NOTES:
1. MATERIAL: 6061-T651 ALUMINUM PLATE, 1.625 NOM.
2. FINISH: HARD ANODIZE PER MIL-PRF-8625 TYPE III, CLASS 2,
    BLACK, .0020 THICK. ALL SURFACES INCLUDING BORES, HOLES
    AND THREADS. NO MASKING, NO PLUGGING OF THREADS.
3. ALL DIMENSIONS AND THREAD CLASSES APPLY AFTER FINISH.
4. UNLESS NOTED: .XX ±.01   .XXX ±.005   ANGLES ±1°.
5. BREAK SHARP EDGES .010-.020. GROOVE EDGES .005 MAX.
6. SIDE A HOLES OVER WIRING CHANNEL: KEEP .060 MIN WALL
    BETWEEN DEEPEST POINT OF HOLE (INCL. DRILL POINT) AND
    CHANNEL FLOOR. CHANNEL IS POTTED, MODULE SIDE IS NOT.
7. O-RING GROOVE: 32 µin, TOOL LAY TO FOLLOW GROOVE. NO
    RADIAL SCRATCHES OR DWELL MARKS ON SEALING FLOOR.
8. SEE SHEET 2 FOR SIDE B, SECTION B-B AND HOLE TABLE.
REV
DESCRIPTION
DATE
BY
A
RELEASED
11/18/25
NB
B
6202 SEAT WAS 6002; NOTE 2 WAS TYPE II
12/22/25
NB
C
ADDED WIRING CHANNEL SIDE B, NOTE 6
02/06/26
NB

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
SHEYENNE SAMPLER WORKS
CASSELTON, NORTH DAKOTA
THIRD ANGLE PROJECTION
DIMENSIONS IN INCHES
TITLE
DRIVE HOUSING, TRUCK PROBE SAMPLER
MATERIAL
6061-T651 PLATE
DRAWN
N. BEGAY  11/18/2025
DWG NO.
SS-4417-2
REV
C
CHECKED
J. WALSH  02/06/2026
SCALE
1:1 UNLESS NOTED (ANSI B)
SHEET
2 OF 2
1.625
2.600
2.000
.600
2.000
B
C
BOTTOM VIEW (SIDE B)
WIRING CHANNEL
2.000 X .550 ±.010  ↧.600 ±.005
FULL R ENDS
3X 10-32 UNF-2B ↧.375 MIN FULL THREAD
EQ SP ON Ø1.800 B.C., ONE ON
HORIZONTAL CENTERLINE AS SHOWN
SEAT B, SEE SECTION A-A SHEET 1
SECTION B-B (THRU Y = .600)
.600
.060 MIN (NOTE 6)
.625
.182 ±.005
.104 ±.003
DETAIL D - O-RING GROOVE (5:1)
GROOVE CENTERLINE: 2.682 X 1.932 RECTANGLE,
R.350 CORNERS, CENTERED ON MODULE POCKET
HOLE TABLE  (X FROM DATUM C, Y FROM DATUM B, VIEWED FROM SIDE A)
TAG
X
Y
SIDE
SIZE
A1
3.000
0.600
A
1/4-20 UNC-2B
A2
4.100
0.600
A
1/4-20 UNC-2B
A3
5.200
0.600
A
1/4-20 UNC-2B
A4
3.000
3.400
A
1/4-20 UNC-2B
A5
4.100
3.400
A
1/4-20 UNC-2B
A6
5.200
3.400
A
1/4-20 UNC-2B
D1
3.550
0.600
A
Ø.2500 DOWEL
D2
4.650
3.400
A
Ø.2500 DOWEL
M1
0.375
0.375
THRU
Ø.281 / C'BORE A
M2
0.375
3.625
THRU
Ø.281 / C'BORE A
M3
5.625
0.375
THRU
Ø.281 / C'BORE A
M4
5.625
3.625
THRU
Ø.281 / C'BORE A
S1
1.625
2.000
A/B
SEATS A, B, Ø1.200 THRU
R1
2.525
2.000
B
10-32 UNF-2B
R2
1.175
2.779
B
10-32 UNF-2B
R3
1.175
1.221
B
10-32 UNF-2B
COVER SS-4418 SHARES HOLES A1-A6, D1, D2.
NOTES ON SHEET 1 APPLY.
```

## VF-2\_notes\_Duane.docx

[Open the file](inputs/VF-2_notes_Duane.docx) · Word document, 38 KB

#### The VF-2: what she is and what she isn't

Duane Carpenter, started when I was getting ready to retire. Last changes 1/14/2026, stopped in to help Richard. Keep this in the sleeve on the side of the control.

##### Machine

| Model             | Haas VF-2, built 11/1996, 40 taper. Original control.                                                                                                                                                                                     |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Travels           | X 30, Y 16, Z 20                                                                                                                                                                                                                          |
| Spindle           | 7500 rpm, 15 hp                                                                                                                                                                                                                           |
| Tool changer      | 20 pocket carousel. Pockets 9 and 14 drop tools, I have them taped off. Do not use them.                                                                                                                                                  |
| Coolant           | Flood only (M08/M09).                                                                                                                                                                                                                     |
| 4th axis          | None                                                                                                                                                                                                                                      |
| Options NOT on it | Rigid tapping. Macros. Rotation and scaling (G68, G51). Probing. High speed look-ahead. Haas wanted more than she is worth to turn them on.                                                                                               |
| What works fine   | G02/G03 including helical moves, G12/G13, G41/G42, G73 G76 G81-G86 G89, G54-G59, M97 and M98 subs with L counts, L0 in a canned cycle.                                                                                                    |
| Memory            | 13,400 characters free after the jobs that have to stay in there. Comments count. Floppy is dead. We load a program over the serial cable from the old laptop, then run it from memory. DNC has never worked since the board was swapped. |

##### Settings I keep

| Setting | Name                  | Set to |
|---------|-----------------------|--------|
| 9       | Dimensioning          | INCH   |
| 15      | H & T code agreement  | ON     |
| 22      | Can cycle delta Z     | .050   |
| 27      | G76/G77 shift dir     | X-     |
| 28      | Can cycle act w/o X/Y | OFF    |
| 33      | Coordinate system     | FANUC  |
| 40      | Tool offset measure   | RADIUS |
| 42      | M00 after tool change | OFF    |
| 52      | G83 retract above R   | 0\.    |
| 58      | Cutter compensation   | FANUC  |

##### How she cuts

- Tapping is in the float holders with G84. Leave at least .10 under the tap, it keeps going a little after the spindle reverses, and the holder pulls some too.

- HFO had the ballbar on her 11/2024. Backlash is about .0006 in X, .0004 in Y and I have the comp in. Circles still come out .0008 to .0012 out of round with a bump at the quadrants. Plenty good for clearance bores and counterbores. I never put a bearing in one.

- She positions well going back to the same spot in one clamping, .0003 or so. Drilled and bored patterns are right on.

- Let her warm up 20 minutes or Z walks about .0015.

- Aluminum chips pack in deep pockets. No air blast.

##### How I write them

- One program per clamping. O number in the 4100s (next free ones start at O04171), % top and bottom, capital letters, decimal points on everything.

- Every tool starts with its own G54 or G55, speed, and G43 H, and ends with coolant off and Z home, so he can restart at any tool. M01 between tools.

- Offsets go in by hand from the setup sheet, so write them down. Look at O04102 for the general idea.

- No tool number over 20.

##### Richard

Good kid, careful, about eight months on the machine. He can touch off tools, find an edge, sweep in a bore, set the boring head and change an offset. He does not edit programs. He checks the first one against the print with the mics, the thread gages and a bearing, and if it is off he will move an offset until it matches the print, so tell him what he should be reading.

## VF2\_tool\_crib\_March.xlsx

[Open the file](inputs/VF2_tool_crib_March.xlsx) · Excel workbook, 10 KB

**Sheet: Cutting tools**

| Sheyenne Sampler Works - tool crib, VF-2 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted 3/6/26 R. Washington. S and F are what Duane ran in 6061 with flood. Qty is what is in the drawer, good condition unless noted. |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib # | Description | Cut dia | Flutes | Flute length | OAL | Max stickout from holder | Holder | Qty | S (rpm) | F (in/min) | Max depth/pass 6061 | Remarks |
| FM-01 | Face mill 3.00 x 45 deg, ground alum inserts | 3 | 5 | 0.2 |   | 2.75 | CT40 shell arbor | 1 | 3000 | 45 | 0.08 |   |
| EM-01 | End mill 1/2 3FL carbide ZrN | 0.5 | 3 | 1.25 | 3 | 1.75 | ER32 | 3 | 7000 | 63 | .500 side / .250 slot | .015 nose rad on one, others sharp |
| EM-02 | End mill 3/4 2FL HSS | 0.75 | 2 | 1.5 | 3.5 | 2 | Weldon | 1 | 3000 | 18 | 0.375 | dull-ish |
| EM-03 | End mill 3/8 3FL carbide | 0.375 | 3 | 1.125 | 2.5 | 1.5 | ER32 | 4 | 7500 | 45 | .375 side / .190 slot |   |
| EM-04 | End mill 5/16 3FL carbide long | 0.3125 | 3 | 1.25 | 3 | 1.6 | ER16 | 0 | 7500 | 40 | .300 side | snapped last one Feb, not reordered |
| EM-05 | End mill 1/4 3FL carbide STUB | 0.25 | 3 | 0.375 | 2 | 0.95 | ER16 | 5 | 7500 | 32 | .250 side / .125 slot | shank is full 1/4, no neck relief |
| EM-06 | End mill 3/16 3FL carbide | 0.1875 | 3 | 0.5625 | 2 | 0.8 | ER16 | 2 | 7500 | 22 | 0.09 |   |
| EM-07 | End mill 1/8 3FL carbide | 0.125 | 3 | 0.25 | 1.5 | 0.6 | ER16 | 6 | 7500 | 18 | 0.06 |   |
| EM-08 | End mill 1/8 4FL AlTiN (steel) | 0.125 | 4 | 0.25 | 1.5 | 0.6 | ER16 | 4 |   |   |   | steel only |
| EM-09 | End mill 3/8 4FL carbide AlTiN (steel) | 0.375 | 4 | 0.875 | 2.5 | 1.3 | ER32 | 2 |   |   |   | steel only |
| BM-01 | Ball mill 1/4 2FL | 0.25 | 2 | 0.5 | 2.5 | 1.25 | ER16 | 1 | 7500 | 30 | 0.06 |   |
| SP-01 | 3/8 x 90 deg spot/chamfer, 2FL carbide, sharp point | 0.375 | 2 | 0.1875 | 2.5 | 1.5 | ER32 | 3 | 5000 | 15 |   | F30 when running it along an edge |
| CM-01 | Chamfer mill 1/2 x 90 deg, .10 flat tip | 0.5 | 4 | 0.2 | 3 | 1.5 | ER32 | 1 | 5000 | 35 | 0.04 |   |
| CS-01 | Countersink 82 deg 1/2 6FL HSS | 0.5 | 6 |   | 2.5 | 1.5 | drill chuck | 2 | 600 | 4 |   |   |
| DR-01 | Drill #7 (.201) screw mach. 118 deg | 0.201 | 2 | 1.31 | 2.44 | 1.6 | ER16 | 5 | 5500 | 33 | peck .200 |   |
| DR-02 | Drill #21 (.159) screw mach. 118 deg | 0.159 | 2 | 1.12 | 2.12 | 1.4 | ER16 | 6 | 6000 | 24 | peck .160 |   |
| DR-03 | Drill 15/64 (.2344) jobber 118 deg | 0.2344 | 2 | 2.6 | 3.9 | 2.8 | ER16 | 4 | 5000 | 30 | peck .200 |   |
| DR-04 | Drill 1/4 (.250) jobber 118 deg | 0.25 | 2 | 2.75 | 4 | 3 | ER16 | 7 | 4800 | 30 | peck .250 |   |
| DR-05 | Drill 9/32 (.281) jobber 118 deg | 0.2812 | 2 | 2.9 | 4.25 | 3.2 | ER16 | 3 | 4500 | 31 | peck .250 |   |
| DR-06 | Drill 5/16 jobber 118 deg | 0.3125 | 2 | 3.1 | 4.5 | 3.4 | ER32 | 3 | 4000 | 28 | peck .250 |   |
| DR-07 | Drill F (.257) jobber 118 deg | 0.257 | 2 | 2.8 | 4.1 | 3 | ER16 | 2 | 4800 | 30 | peck .250 |   |
| DR-08 | Drill 5/8 carbide tip, 140 deg | 0.625 | 2 | 3 | 5.5 | 3.75 | ER32 | 1 | 2400 | 17 | peck .500 |   |
| RM-01 | Reamer .2495 HSS straight fl | 0.2495 | 6 | 1.5 | 6 | 3 | ER16 | 1 | 1000 | 8 |   |   |
| RM-02 | Reamer .2500 HSS straight fl | 0.25 | 6 | 1.5 | 6 | 3 | ER16 | 2 | 1000 | 8 |   |   |
| RM-03 | Reamer .2505 HSS straight fl | 0.2505 | 6 | 1.5 | 6 | 3 | ER16 | 2 | 1000 | 8 |   |   |
| RM-04 | Reamer .2525 HSS straight fl | 0.2525 | 6 | 1.5 | 6 | 3 | ER16 | 1 | 1000 | 8 |   | bought for a bushing job, used once. Cuts to size |
| RM-05 | Reamer .3125 HSS straight fl | 0.3125 | 6 | 1.5 | 6 | 3 | ER32 | 1 | 900 | 8 |   |   |
| TP-01 | Tap 1/4-20 spiral point plug (3-5 thd chamfer) GH3 | 0.25 | 2 | 1 | 2.5 | 1.75 | Float (T/C) | 4 | 500 |   |   |   |
| TP-02 | Tap 1/4-20 spiral point plug (3-5 thd chamfer) GH5 | 0.25 | 2 | 1 | 2.5 | 1.75 | Float (T/C) | 3 | 500 |   |   |   |
| TP-03 | Tap 10-32 spiral flute semi-bottoming (2-3 thd) GH3 | 0.19 | 3 | 0.88 | 2.38 | 1.6 | Float (T/C) | 3 | 500 |   |   |   |
| TP-04 | Tap 10-32 spiral flute semi-bottoming (2-3 thd) GH7 | 0.19 | 3 | 0.88 | 2.38 | 1.6 | Float (T/C) | 2 | 500 |   |   |   |
| TP-05 | Tap 10-32 spiral flute semi-bottoming (2-3 thd) GH11 | 0.19 | 3 | 0.88 | 2.38 | 1.6 | Float (T/C) | 2 | 500 |   |   |   |
| TP-06 | Tap 3/8-16 spiral point plug GH3 | 0.375 | 3 | 1.25 | 2.94 | 2 | Float (T/C) | 2 | 400 |   |   |   |
| TM-01 | Thread mill 60 deg, SINGLE PROFILE (one row of teeth), full form 20 TPI, .0063 crest flat | 0.18 | 3 |   | 2.5 | 1 | ER16 | 2 | 7500 | 12 |   | neck .120 dia x .80 reach; tooth row is .050 tall, profile center .025 up from end |
| BH-01 | Boring head w/ 3/4 bar, fine adjust .0005/div on dia, range 1.00 - 2.50 | 1.00-2.50 | 1 |   | 5 | 3 | CT40 integral | 1 | 900 | 2.7 | .010 on side | ONLY ONE. Reset to a new dia = test cuts and bore gauge, figure 30 min. Holds .0003 once set. Sharp corner insert TNR .008 |
| SS-01 | Slitting saw 3 x 1/16 | 3 | 30 |   |   | 2.5 | arbor | 1 |   |   |   |   |

**Sheet: Workholding + gages**

| Item | Qty | Details |
|---|---|---|
| Kurt D675 6" vise | 2 | Jaws 6" wide, 1.735 tall above the vise bed. Fixed jaw to the back. Both bolted on and swept in: left one G54, right one G55, jaw centers 15.0 apart in X. Swivel bases off. |
| Hard jaws | 2 | sets, ground |
| Soft jaws 6061 | 1 | set, already cut up from another job, not worth saving |
| Parallels 1/8 thick x 6 long | 1 set | pairs, 3/4 to 1-5/8 tall by 1/8 |
| Parallels 1/2 thick x 6 long | 1 pair ea | 1.000, 1.250, 1.500 tall |
| Vise work stop | 2 | clamp-on, adjustable. Richard gets about .002-.003 repeat off it loading by hand |
| Edge finder .200 | 1 |   |
| Edge probe / spindle probe | 0 | never had one |
| Blake co-ax indicator | 1 | centers a bore, feeler down to 3/8 hole. Good to about .0005 |
| Interapid .0005 test indicator | 1 | in the spindle mount |
| Dial bore gage 1.0 - 2.5, .0001 grad | 1 | w/ setting rings 1.250 and 2.000; micrometer for anything else |
| Pin gages minus .061-.250, .251-.500 | 1 | set |
| Thread gages GO/NOGO 2B | 1 | ea 1/4-20, 10-32, 3/8-16. Standard, not oversize |
| Depth mic 0-3 | 1 |   |
| Z setter 2.000 | 1 | for touching off tools |
| 6005-2RS, 6202-2RS bearings | 1 | ea, kept on the bench for trying in the housings |

## blank\_check\_2026-03-09.csv

[Open the file](inputs/blank_check_2026-03-09.csv) · CSV table, 1 KB

| Blank | Length X (in) | Width Y (in) | Thk min (in) | Thk max (in) | Checked by | Note |
|---|---|---|---|---|---|---|
| 1 | 6.002 | 3.997 | 1.625 | 1.629 | RW |   |
| 2 | 5.996 | 3.997 | 1.624 | 1.626 | RW |   |
| 3 | 6.002 | 4.002 | 1.616 | 1.618 | RW |   |
| 4 | 6.001 | 4.002 | 1.612 | 1.614 | RW |   |
| 5 | 5.997 | 4.003 | 1.631 | 1.633 | RW |   |
| 6 | 6.000 | 4.001 | 1.629 | 1.630 | RW |   |
| 7 | 5.997 | 4.001 | 1.622 | 1.624 | RW |   |
| 8 | 5.999 | 3.997 | 1.637 | 1.638 | RW |   |
| 9 | 5.998 | 3.998 | 1.626 | 1.628 | RW | small ding on edge, ok |
| 10 | 5.996 | 4.004 | 1.621 | 1.622 | RW |   |
| 11 | 6.002 | 4.002 | 1.631 | 1.632 | RW |   |
| 12 | 5.999 | 4.000 | 1.635 | 1.637 | RW |   |
| 13 | 5.997 | 4.000 | 1.626 | 1.630 | RW |   |
| 14 | 6.001 | 4.004 | 1.638 | 1.640 | RW |   |
| 15 | 5.997 | 3.998 | 1.632 | 1.634 | CM |   |
| 16 | 6.001 | 4.000 | 1.616 | 1.620 | CM |   |
| 17 | 6.001 | 3.999 | 1.541 | 1.544 | CM | diff bar? rest came off the 1-5/8 plate |
| 18 | 6.003 | 4.001 | 1.624 | 1.625 | CM |   |
| 19 | 6.002 | 4.001 | 1.617 | 1.620 | CM |   |
| 20 | 5.997 | 4.001 | 1.626 | 1.628 | CM |   |
| 21 | 6.001 | 4.003 | 1.634 | 1.638 | CM |   |
| 22 | 5.996 | 3.998 | 1.639 | 1.643 | CM | saw mark one face |
| 23 | 6.003 | 4.004 | 1.631 | 1.633 | CM |   |
| 24 | 6.004 | 3.998 | 1.617 | 1.620 | CM |   |
| 25 | 6.002 | 4.002 | 1.617 | 1.621 | CM |   |
| 26 | 5.997 | 4.000 | 1.623 | 1.626 | CM |   |
