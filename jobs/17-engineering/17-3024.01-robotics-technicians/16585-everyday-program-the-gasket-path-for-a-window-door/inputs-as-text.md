# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 41-2420-W\_revB.dxf

[Open the file](inputs/41-2420-W_revB.dxf) · CAD drawing (DXF), 42 KB

```
Drawing with 54 objects on the layers 0, Defpoints, DOOR_OUTLINE, FLANGE_INSIDE, CUTOUTS, STUDS, GASKET_CL_D, GASKET_CL_W, TEXT
Text in the drawing:
41-2420-W REV B  INSIDE VIEW  INCHES
ORIGIN = DATUM B / DATUM C
HINGE EDGE
LATCH EDGE
```

## 41-2420-W\_revB.pdf

[Open the file](inputs/41-2420-W_revB.pdf) · PDF, 41 KB

```
REV
A
DESCRIPTION
RELEASED FOR QUOTE
DATE
10/22/26
BY
CW
REV
B
DESCRIPTION
WINDOW UP 1.00; LATCH JOG ADDED. ECN 26-188
DATE
12/03/26
BY
CW
MERAMEC ENCLOSURE COMPANY
ST. LOUIS, MISSOURI
TITLE
DOOR, 24 x 20 WALL MOUNT,
WINDOW, GASKETED
DRAWN
C. WILLIAMSON
CHECKED
C. SANTIAGO
SIZE
B
SHEET
1 OF 1
DRAWING NO.
41-2420-W
REV
B
20.25
24.25
12.125
1.00
13.00
7.00
10.00
5.125
7.00 (studs)
4.00 (studs)
BEAD W
BEAD D
R1.00 TYP 4
BEAD W
R.50 TYP 4
CUTOUT
R.75 TYP 4 BEAD D
8X WELD STUD
10-32 x .62
GROUND STUD 1/4-20 x .75
2.00
2.00
.625 TYP
Ø.885 LATCH HOLE
A
LATCH EDGE
HINGE EDGE
BOTTOM EDGE
B
C
B-B
C-C
VIEW FROM INSIDE OF DOOR (GASKET SIDE)    SCALE 1:3
3.00
1.50
1.875
.625
R.50 TYP 4
DETAIL A   SCALE 1:1.75
.625
.75
.075
BEAD D
SECTION B-B   SCALE 1.4:1
.50
1.00
BEAD W
CUTOUT
EDGE
SECTION C-C   SCALE 1.4:1
NOTES:
1. DIMENSIONS IN INCHES, AFTER FORMING. TOL .XX ±.03, .XXX ±.010.
2. MATERIAL 14 GA (.075) 304 SS, #4 FINISH OUTSIDE.
3. GASKET BEADS POURED PER WI-GSK-07. DIMENSIONS ARE TO BEAD CENTERLINE.
    BEAD D (DOOR): 10 mm WIDE x 6 mm HIGH.   BEAD W (WINDOW): 8 mm WIDE x 4 mm HIGH.
    BEAD W FOLLOWS CUTOUT, .50 OFFSET ALL ROUND. BEAD W STUDS 1.00 FROM CUTOUT, CENTERED.
4. STUDS WELDED BEFORE GASKET. LATCH, HINGE AND GLAZING FITTED AFTER CURE.
5. CAD FILE 41-2420-W_revB.dxf: INSIDE VIEW, INCHES, ORIGIN AT DATUM B / DATUM C.
```

## CRC-03\_Cell3\_Reference\_revF.pdf

[Open the file](inputs/CRC-03_Cell3_Reference_revF.pdf) · PDF, 51 KB

```
--- page 1 of 3 ---
Meramec Enclosure Company   |   Cell 3 Reference Card   |   CRC-03 Rev F   |   09/14/2026
Page 1 of 3
Cell 3 Reference Card: Gasket Dispensing
CRC-03 Rev F, 09/14/2026. Kept by Automation. Values copied from the controller on the date above.
1. Robot and tool
Robot / controller
FANUC M-10iD/12, R-30iB Plus, HandlingTool. ASCII upload enabled: .LS files load straight from
USB.
Tool
UTOOL 2: static mix head, TCP at nozzle tip. Tool points straight down at W 180, P 0, R 0 in UF3.
Payload schedule 2.
Nozzle
8 mm OD, 60 mm long. Above that the mix head body is 70 mm diameter.
Part frame
UFRAME 3, set on the nest (see section 2). Controller record: X 580.0, Y -310.0, Z 120.0, W 0, P 0, R
0.
Arm configuration
N U T, 0, 0, 0 over the whole nest.
Clear travel in UF3
X -200 to 720, Y -200 to 600, Z 2 to 320 with the tool straight down. No joint limits or singularities
inside this box.
PR[1] HOME
Taught joint position, nozzle over the purge cup. About X -180, Y -120, Z 250 in UF3. Every part
program starts and ends here.
Speed units
Linear and circular moves in mm/sec, whole numbers. Joint moves 50% or less.
2. Nest and UFRAME 3
The door sits outside face down on the nest pads, inside face up, held by vacuum. The bottom edge is pushed against
stops S1 and S2, and the hinge edge against S3 and S4.
UF3 axis
Zero
Positive direction
X
Door bottom edge (face of S1, S2)
Bottom toward top of door
Y
Door hinge edge (face of S3, S4)
Hinge toward latch
Z
Top of nest pads, where the door outside face rests
Up. The door inside face is at Z = sheet thickness (14
ga = 1.9 mm)

--- page 2 of 3 ---
Meramec Enclosure Company   |   Cell 3 Reference Card   |   CRC-03 Rev F   |   09/14/2026
Page 2 of 3
Nest seen from above. Pushers P1 and P2 slide to suit the door size and touch the outside of the flange.
Item
Where
Height above UF3 Z 0
S1, S2 stops
Against the bottom edge, outside the door
45 mm
S3, S4 stops
Against the hinge edge, outside the door
45 mm
P1, P2 pushers
Against the top and latch edges, outside the door
52 mm

--- page 3 of 3 ---
Meramec Enclosure Company   |   Cell 3 Reference Card   |   CRC-03 Rev F   |   09/14/2026
Page 3 of 3
3. Signals used by part programs
The cell PLC looks after guards, e-stop, vacuum, purge, mix head faults and part counting. Part programs only use the
signals below.
Signal
Name
Use
DI[21]
MIX HEAD READY
On when the head is purged and at temperature. Wait for it before leaving HOME.
DI[22]
SHOT ACTIVE
On while foam is flowing. Must be off before the recipe is changed.
DI[23]
VACUUM OK
Door present and held. Wait for it before leaving HOME.
DI[25]
RECIPE READY
Goes off when GO[2] changes, back on when the pumps are steady at the new
output, up to 1.5 s later.
DO[12]
SHOT REQUEST
On = pour. Opening lag 90 ms, closing lag 60 ms.
DO[13]
CYCLE COMPLETE
Turn off at start, on at the end.
DO[14]
ROBOT CLEAR
Off before entering the nest, on again once back at HOME. Releases the nest for
unloading.
GO[2]
RECIPE
Recipe number, see WI-GSK-07.
4. Desk estimate of robot time
Checked against the pendant timer on four programs in August 2026. Good to about a second.
Move
Allow
Joint move, HOME to nest or nest to HOME
1.2 s
Straight drop to bead height, or lift to travel height
0.4 s
Joint move between beads on the same door
0.8 s
Recipe change, from gun off to RECIPE READY
1.5 s (the lift and the move between beads happen inside
this time)
Bead, with run-in and run-out
Distance divided by bead speed
5. Files
Program name
DR + height + width + W if the door has a window. 41-1616-00 is DR1616.
Path sheet
PATH- + program name, .xlsx. A printed copy goes in the cell binder.
Points
Number in path order. Comments on points are 16 characters or fewer, remarks 32 or fewer.
Name in the header
Initial, last name, date.
```

## DR1616.LS

[Open the file](inputs/DR1616.LS) · LS file, 5 KB

```
/PROG  DR1616
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "41-1616-00 DOOR";
PROG_SIZE	= 2306;
CREATE		= DATE 25-03-11  TIME 09:12:40;
MODIFIED	= DATE 25-08-19  TIME 15:41:06;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 35;
MEMORY_SIZE	= 2706;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !**************************** ;
   2:  !DR1616  DOOR 41-1616-00 REV D ;
   3:  !BEAD D ONLY. JOINT ON BOTTOM RUN ;
   4:  !J MARSHALL 3/11/25 ;
   5:  !**************************** ;
   6:  UFRAME_NUM=3 ;
   7:  UTOOL_NUM=2 ;
   8:  PAYLOAD[2] ;
   9:  DO[12:SHOT REQUEST]=OFF ;
  10:J PR[1:HOME] 50% FINE ;
  11:  DO[13:CYCLE COMPLETE]=OFF ;
  12:  WAIT DI[23:VACUUM OK]=ON ;
  13:  WAIT DI[21:MIX HEAD READY]=ON ;
  14:  !RECIPE 1 = DOOR BEAD ;
  15:  GO[2:RECIPE]=1 ;
  16:  WAIT DI[25:RECIPE READY]=ON ;
  17:  DO[14:ROBOT CLEAR]=OFF ;
  18:  !BEAD D ;
  19:J P[1:D above in] 50% FINE ;
  20:L P[2:D run-in] 500mm/sec FINE ;
  21:L P[3:D gun on] 150mm/sec CNT100    TB    .09sec,DO[12:SHOT REQUEST]=ON ;
  22:L P[4:bottom] 150mm/sec CNT100 ;
  23:C P[5:btm/latch via]    
    :  P[6:btm/latch end] 150mm/sec CNT100 ;
  24:L P[7:latch side] 150mm/sec CNT100 ;
  25:C P[8:top/latch via]    
    :  P[9:top/latch end] 150mm/sec CNT100 ;
  26:L P[10:top] 150mm/sec CNT100 ;
  27:C P[11:top/hinge via]    
    :  P[12:top/hinge end] 150mm/sec CNT100 ;
  28:L P[13:hinge side] 150mm/sec CNT100 ;
  29:C P[14:btm/hinge via]    
    :  P[15:btm/hinge end] 150mm/sec CNT100 ;
  30:L P[16:D gun off] 150mm/sec CNT100    TB    .06sec,DO[12:SHOT REQUEST]=OFF ;
  31:L P[17:D run-out] 150mm/sec CNT50 ;
  32:L P[18:D above out] 500mm/sec CNT50 ;
  33:J PR[1:HOME] 50% FINE ;
  34:  DO[14:ROBOT CLEAR]=ON ;
  35:  DO[13:CYCLE COMPLETE]=ON ;
/POS
P[1:"D above in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   181.375  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2:"D run-in"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   181.375  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[3:"D gun on"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   206.375  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[4:"bottom"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   377.825  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[5:"btm/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    21.455  mm,	Y =   391.295  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[6:"btm/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    34.925  mm,	Y =   396.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[7:"latch side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   377.825  mm,	Y =   396.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[8:"top/latch via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   391.295  mm,	Y =   391.295  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[9:"top/latch end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   396.875  mm,	Y =   377.825  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[10:"top"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   396.875  mm,	Y =    34.925  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[11:"top/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   391.295  mm,	Y =    21.455  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[12:"top/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =   377.825  mm,	Y =    15.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[13:"hinge side"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    34.925  mm,	Y =    15.875  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[14:"btm/hinge via"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    21.455  mm,	Y =    21.455  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[15:"btm/hinge end"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =    34.925  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[16:"D gun off"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   214.375  mm,	Z =     9.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[17:"D run-out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   244.375  mm,	Z =    29.900  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[18:"D above out"]{
   GP1:
	UF : 3, UT : 2,		CONFIG : 'N U T, 0, 0, 0',
	X =    15.875  mm,	Y =   244.375  mm,	Z =    80.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
/END
```

## PATH-DR1616.xlsx

[Open the file](inputs/PATH-DR1616.xlsx) · Excel workbook, 46 KB

**Sheet: Path sheet**

| PATH SHEET: CELL 3 GASKET DISPENSING |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Program |   | DR1616 |   |   |   | Sheet rev | B |   |
| Part / drawing rev |   | 41-1616-00 Rev D |   |   |   | Date | 08/19/2025 |   |
| Description |   | Door, 16 x 16 wall mount, solid |   |   |   | Written by | J. Marshall |   |
| Frame / tool |   | UFRAME 3 / UTOOL 2 |   |   |   | Process spec | WI-GSK-07 Rev D |   |
| Travel height |   | Z 80 mm. Highest item in nest is the pushers at 52 mm. |   |   |   | Nozzle attitude | W 180, P 0, R 0 |   |
| BEADS |   |   |   |   |   |   |   |   |
| Bead | Recipe | Output g/s | Target g/m | Speed mm/s | Closed loop mm | Poured length mm (loop + 8) | Pour time s | Shot weight g (±10 %) |
| D | 1 | 2.1 | 14 | 150 | 1491.3 | 1499.3 | 9.9953 | 20.9902 |
| ROBOT TIME ESTIMATE |   |   |   |   |   |   |   |   |
| HOME to above run-in |   |   |   |   | 1.2 |   |   |   |
| Drop to bead height |   |   |   |   | 0.4 |   |   |   |
| Bead D with 25 mm run-in and run-out (36.1 mm of path) |   |   |   |   | 10.4027 |   |   |   |
| Lift to travel height |   |   |   |   | 0.4 |   |   |   |
| Return to HOME |   |   |   |   | 1.2 |   |   |   |
| Total, s |   |   |   |   | 13.6027 |   |   |   |
| POINTS (UF3, mm) |   |   |   |   |   |   |   |   |
| Point | Comment | X | Y | Z | Motion | Speed | Term. | Output |
| P1 | D above in | 15.875 | 181.375 | 80 | J | 50% | FINE |   |
| P2 | D run-in | 15.875 | 181.375 | 9.9 | L | 500mm/sec | FINE |   |
| P3 | D gun on | 15.875 | 206.375 | 9.9 | L | 150mm/sec | CNT100 | DO\[12\] ON, TB .09 s |
| P4 | bottom | 15.875 | 377.825 | 9.9 | L | 150mm/sec | CNT100 |   |
| P5 | btm/latch via | 21.455 | 391.295 | 9.9 | C via | 150mm/sec |   |   |
| P6 | btm/latch end | 34.925 | 396.875 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P7 | latch side | 377.825 | 396.875 | 9.9 | L | 150mm/sec | CNT100 |   |
| P8 | top/latch via | 391.295 | 391.295 | 9.9 | C via | 150mm/sec |   |   |
| P9 | top/latch end | 396.875 | 377.825 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P10 | top | 396.875 | 34.925 | 9.9 | L | 150mm/sec | CNT100 |   |
| P11 | top/hinge via | 391.295 | 21.455 | 9.9 | C via | 150mm/sec |   |   |
| P12 | top/hinge end | 377.825 | 15.875 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P13 | hinge side | 34.925 | 15.875 | 9.9 | L | 150mm/sec | CNT100 |   |
| P14 | btm/hinge via | 21.455 | 21.455 | 9.9 | C via | 150mm/sec |   |   |
| P15 | btm/hinge end | 15.875 | 34.925 | 9.9 | C end | 150mm/sec | CNT100 |   |
| P16 | D gun off | 15.875 | 214.375 | 9.9 | L | 150mm/sec | CNT100 | DO\[12\] OFF, TB .06 s |
| P17 | D run-out | 15.875 | 244.375 | 29.9 | L | 150mm/sec | CNT50 |   |
| P18 | D above out | 15.875 | 244.375 | 80 | L | 500mm/sec | CNT50 |   |
| FLOOR SIGN-OFF |   |   |   |   |   |   |   |   |
| Step |   |   | Result |   |   | By | Date |   |
| Dry run, T1, head empty |   |   | OK, no touch-up |   |   | J. Marshall | 08/19/2025 |   |
| Dry run, AUTO 100 % |   |   | OK, 13.9 s on pendant timer |   |   | J. Marshall | 08/19/2025 |   |
| First article, bead D weight |   |   | 21.4 g |   |   | C. Bowman | 08/20/2025 |   |
| First article, width / height / joint |   |   | 10.2 / 6.1 mm, joint closed |   |   | C. Bowman | 08/20/2025 |   |
| SHEET REVISIONS |   |   |   |   |   |   |   |   |
| A | 03/11/2025 | First issue |   |   |   |   | J. Marshall |   |
| B | 08/19/2025 | Run-out 20 to 30 mm and recipe wait added, per WI-GSK-07 Rev D |   |   |   |   | J. Marshall |   |

**Sheet: Plot**

(empty)

## WI-GSK-07\_Poured\_Gaskets\_revE.docx

[Open the file](inputs/WI-GSK-07_Poured_Gaskets_revE.docx) · Word document, 39 KB

#### WI-GSK-07: Poured Gaskets, Doors and Covers

| Rev | Date       | Change                                                              | By        |
|-----|------------|---------------------------------------------------------------------|-----------|
| C   | 02/17/2025 | Window bead added                                                   | C. Bowman |
| D   | 08/18/2025 | Run-out lengthened from 20 to 30 mm. Recipe wait added.             | C. Bowman |
| E   | 06/22/2026 | Recipe outputs re-weighed after pump rebuild. No change to targets. | C. Bowman |

##### 1. Scope

Two-part polyurethane foam gasket poured in Cell 3 on Type 4 and 4X doors and covers. Applies to every part program that runs in the cell.

##### 2. Beads

| Bead      | Finished size (W x H) | Target weight | Nozzle height above door face | Recipe |
|-----------|-----------------------|---------------|-------------------------------|--------|
| D, door   | 10 x 6 mm             | 14.0 g/m      | 8 mm                          | 1      |
| W, window | 8 x 4 mm              | 7.5 g/m       | 6 mm                          | 2      |

Weight tolerance is ±10 % on the whole bead. Path tolerance is ±0.5 mm on the drawing centerline.

##### 3. Pump recipes

| Recipe | Output   | Used for                 |
|--------|----------|--------------------------|
| 1      | 2.10 g/s | Bead D                   |
| 2      | 1.20 g/s | Bead W                   |
| 3      | 3.40 g/s | Purge and weigh cup only |

Output is fixed by the recipe, so travel speed sets the bead: speed = output ÷ target weight.

##### 4. Path

1.  Keep the nozzle vertical, with no wrist rotation during a bead.

2.  Hold one speed for the whole bead, corners included. Run straights as linear moves and corners as circular moves, with points at the tangents and CNT100 on every bead point.

3.  Run-in: start 25 mm before the gun-on point, on the same straight, at bead height.

4.  Place the joint on the bottom run of the bead. Keep gun-on and gun-off at least 50 mm from the nearest corner tangent.

5.  Overlap: gun off 8 mm past the gun-on point.

6.  Run-out: carry on 30 mm past gun off along the bead line at bead speed, rising 20 mm, then lift straight up.

7.  Offset the gun signals for valve lag (cell card, section 3) so that foam starts and stops at the programmed points.

8.  At bead height keep the outside of the nozzle 5 mm or more from studs, flanges and hardware. Drop and lift vertically.

9.  Travel between beads, and to and from HOME, at least 25 mm above the highest item in the nest or on the door.

10. Where a door has more than one bead, pour the inner bead first and work outward. The head drips a little, so do not carry it across a wet bead.

11. Do not leave the head idle more than 10 s between beads. The PLC purges after that.

##### 5. Material limits

Cream time is 35 s at 72 °F. The joint has to close inside that time from gun on. Tack-free after 12 min, full cure 24 h.

##### 6. First article

Automation dry-runs the program with the head empty. Quality then weighs the first door before and after each bead, measures width and height at the four sides and the joint, and records the result on the path sheet.
