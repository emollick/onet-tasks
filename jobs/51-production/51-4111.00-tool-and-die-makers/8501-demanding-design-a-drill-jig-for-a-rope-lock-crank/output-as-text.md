# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T-231\_base\_and\_bushing\_plate.dxf

[Open the file](output/T-231_base_and_bushing_plate.dxf) · CAD drawing (DXF), 53 KB

```
Drawing with 123 objects on the layers 0, Defpoints, BASE_OUTLINE, BASE_HOLES_TOP, BASE_HOLES_BOTTOM, BASE_EDGE_HOLES, PLATE_OUTLINE, PLATE_HOLES_TOP, PLATE_EDGE_HOLES, CENTER, TEXT
Text in the drawing:
A BORE 1.0000
B .7505 x .880 DP
B .7505 x .880 DP
C REAM .3125
D .3743 x .42 DP
E TAP 5/16-18, BOTTOM
E TAP 5/16-18, BOTTOM
E TAP 5/16-18, BOTTOM
E TAP 5/16-18, BOTTOM
F
F
G
G
H
H
J
J
K
K
K
L
L
M
N
A 1.0006/1.0010
B .5005/.5009
C TAP 5/16-18
D SLOT, FIT TO QT-25
E
E
T-231-1 REV A  BASE, TOP VIEW.  INCHES, 1:1.  X0 Y0 = LOCATOR BORE, HOLE A.  SIZES AND DEPTHS PER SHEET 4.
T-231-2 REV A  BUSHING PLATE, TOP VIEW.  INCHES, 1:1.  ITS X0 Y0 (LOCATOR CENTER) IS AT X 0, Y 5.0000 IN THIS FILE.
HOLES A AND B: ROUGH .94 AND .47 ON THE BENCH.  FINISH BORE AT ASSEMBLY ONLY, SHEET 2 STEP 5.
PLATE X0 Y0
```

## T-231\_design\_note.docx

[Open the file](output/T-231_design_note.docx) · Word document, 120 KB

**DESIGN NOTE: DRILL JIG T-231 FOR RL-40-203**

To: Gerald Duncan, Shop Superintendent  
From: Ruben Reynolds, Toolroom  
Date: June 11, 2026

Mr. Duncan,

T-231 will hold the print on the castings we have. Worked out on all 48 that Miss Hollis measured, every one passes, both cavities, with no sorting. Nothing has to be bought. I do not agree that new bushings will put T-203 right. With new bushings it would put the link hole out of limits on about 6 castings in 10.

#### Mr. Griffin’s proposal

T-203 locates the crank by the **cast outside** of the hub, in a vee. The print measures the link hole from the **finished bore**. When the hub is cast large, the vee holds the part farther out and the centers come short, by .707 of the difference in diameter. The 40 pieces Miss Hollis inspected from the last lot follow that rule:

(picture)

- **It is the vee, not the bushing.** Hub size accounts for 96 percent of the variation in centers. The fitted slope is .696, against .707 by geometry. The link bushing has worn .0005 over its new limit, which can move a hole about .0003. The centers were spread over .018. Miss Hollis also measured the bushing at 4.2502 from the vee, where it belongs.

- **Why it began this winter.** On November 10 we began boring the hub before drilling, and the tolerance went from ±.010 to ±.003. Before that the bore was machined from the link hole, so hub size did not matter. The 4,000th hole came along at the same time, but did not cause it.

- **What new bushings would do now.** On the 48 castings just measured, T-203 would put 28 out of ±.003 even with its bushing exactly where it belongs: 10 of cavity 1 and 18 of cavity 2. On 310 pieces that is about 180.

- **The link pins would still not go in.** Plating takes .0006 to .0010 off the hole. Last lot was reamed .3751 to .3754 and came back .3741 to .3748. A new .3750 bushing and a reground .3750 reamer would do it again. The plater is within his certificates; the hole has to be reamed larger.

Mr. Griffin is right on three points. The link bushing does measure big, both cavities must run as they are, and we cannot throw castings away. The new jig is designed to the last two. His other suggestion, to copy T-203 and add the set screw hole, would keep the vee and so keep the trouble.

#### How the part is held, and why

|           | **Arrangement**                                                                                                                                                    | **Reason**                                                                                                                                               |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Located   | Finished face B on a hardened seat. Bore A on a short pin, .7505 to .7507. Front side of the link boss against one fixed stop pin, held there by a spring plunger. | These are the surfaces the print measures from. The pin stops .37 below the set screw hole, so the burr raised in the bore cannot lock the part on.      |
| Supported | A spring jack under the link boss and another under the spring boss, each locked by a thumb screw.                                                                 | The undersides are cast and vary from .348 to .418 above face B. A fixed rest would lift some parts off the seat. T-203 has nothing under the link boss. |
| Clamped   | One nut and C-washer on a 3/8 stud through the bore, straight down over the seat. Jacks are locked after the nut.                                                  | Clamping does not bend the arm or push against the bushings. The nut passes through the bore, so half a turn frees the part.                             |
| Guided    | Hinged bushing plate. Drill and reamer slip bushings share one liner. The set screw bushing is in a front block; the jig tips back for it.                         | All three holes in one loading. The bushing plate is bored in place, closed and latched, so errors in building the hinge do not enter the 4.250.         |

**The stop pin is the part to understand.** Measured from the arm, the link boss is about .032 to one side in cavity 1 and .074 to the other side in cavity 2. One position has to serve both. I worked out each choice on the 48 castings:

| **How the arm is squared up**                               | **Castings under minimum wall** | **Least link wall (.250)** | **Least spring wall (.188)** |
|-------------------------------------------------------------|---------------------------------|----------------------------|------------------------------|
| By the middle of the arm                                    | 22 of 48, all cavity 2          | .220                       | .215                         |
| By centering the link boss                                  | 6 of 48, all cavity 2           | .295                       | .179                         |
| By one stop, link hole set .037 off the boss center (T-231) | None                            | .265                       | .200                         |

#### The figures

| **Print requirement**             | **Limit**      | **T-231**                      | **Basis**                                                                                          |
|-----------------------------------|----------------|--------------------------------|----------------------------------------------------------------------------------------------------|
| Bore A to link hole               | ±.003          | ±.0024 at worst, ±.0010 likely | Pin play .00055, boring .0005, hinge .00025, slip bushing .00055, reamer and bushing .00055        |
| Link hole after plating           | .3750 to .3760 | .3751 to .3758                 | R-3760 cuts .3761 to .3764, less plating                                                           |
| Link hole parallel to A           | .003 over boss | .0024 at worst, .0014 likely   | Face B squareness, bushing lean, reamer lean                                                       |
| Spring hole location              | ±.010          | ±.006, estimated               | Bushing ±.001, play, drill wander on a cast face                                                   |
| Set screw hole height, squareness | ±.010, 1°      | ±.005, 1/2°, estimated         | Bushing ±.002, drill wander                                                                        |
| Walls                             | .250 and .188  | .265 and .200, least of 48     | Measured at mid height. Full 1° draft would take up to .0065 off at the boss ends; both still pass |

Allowing for draft and for castings not measured, I expect no more than one wall failure in the whole rack. About 25 castings are spare.

#### What I gave up

- **The link hole will be .037 off the center of its boss.** It costs about .030 of link wall and looks wrong, but it is what lets both cavities pass. When the foundry corrects the pattern, the stop pin must be changed. It presses out.

- **Both .376 reamers in the crib are cut to 5-1/2 inches.** At full length the reamer hangs lower than the top of the jig on GD-2. A jig low enough to suit it would put the spring hole beyond the 4-inch stroke at spindle 3.

- **A hinged plate instead of a fixed one.** It adds .00025 to the error in centers. A fixed plate would not let the part come down over the clamp stud.

- **The operator tips 21 lb back for the set screw hole, every piece.** That is under the 25 lb limit. I figure loading and unloading at about the half minute allowed, but it has not been timed.

#### What I need from you or others

- **Miss Hollis:** gage pins .3760 and .3767 for Operation 30 by the proving run. They are not on the crib list. The .3750 pin must not be used to pass holes before plating. I ask for five pieces on the CMM by Thursday, June 25.

- **Miss Okafor:** the route sheet should read “ream .3760 to .3766 before plating.” With this reamer the tightest hole will leave the link pin .0001 of clearance after plating, and the loosest .0008. That meets the print. If the link needs more freedom than that, the print has to change.

- **You:** please withdraw T-203 from this part, and close NCR line 1 as a locating fault, not bushing wear. The leaning holes (line 5) I put down to the unsupported boss more than the dull reamer, but I cannot prove that from the record.

I assumed a drill thrust of up to 300 lb. The crib list does not give the head size of the quarter-turn screw, so the toolroom must measure it before milling the slot; the drawing says so.

## T-231\_drawing\_set\_RevA.pdf

[Open the file](output/T-231_drawing_set_RevA.pdf) · PDF, 138 KB

```
--- page 1 of 9 ---
PLAN, LEAF CLOSED
SECTION A-A, ON THE LINE OF CENTERS
A
A
B
B
C
C
1
2
3
4
5
8
9
24
23
12
16
14
26
20
17
18
18
1
6
23
24
22
7
18
4
17
13
12
2
15
7
20
7.35 BASE
4.72 TO TOP OF BUSHING
2.230 TO SEAT
5.97 OVER KNOB AND SIDE FEET
8.08 OVER ALL
4.2500 ±.0005
1.628
NOTES
1.
PART IS LOCATED ON FINISHED FACE -B- (SEAT OF ITEM 6), IN BORE -A- (PIN OF ITEM 6), AND
BY THE FRONT SIDE OF THE LINK BOSS AGAINST STOP PIN, ITEM 8. SPRING PLUNGER, ITEM
20, HOLDS IT TO THE STOP. THE CAST HUB O.D. IS NOT USED.
2.
STOP PIN IS SET SO THE LINK BOSS CENTER LIES .037 TOWARD THE STOP FROM THE LINK
HOLE CENTER. THIS IS INTENTIONAL. IT SHARES THE CAVITY 1 AND CAVITY 2 BOSS MISMATCH
BETWEEN THE TWO WALLS. DO NOT "CORRECT" IT. PART IS DRAWN AGAINST THE STOP.
3.
ITEM 7 JACKS RISE BY SPRING TO THE CAST UNDERSIDES AND ARE LOCKED BY ITEM 18. THEY
CARRY THE DRILL THRUST. TIGHTEN THE HUB NUT FIRST, THEN THE TWO JACK SCREWS.
4.
HUB NUT, ITEM 24, PASSES THROUGH BORE -A-. SLACKEN HALF A TURN, DRAW THE
C-WASHER, LIFT THE PART OVER THE NUT. DO NOT SUBSTITUTE A FLANGED NUT OR A 1/2
NUT: NEITHER PASSES A .751 BORE.
5.
GUARD PIN, ITEM 9, AND BLOCK, ITEM 5, STOP A PART LOADED OTHER SIDE UP FROM
SEATING.
6.
FEET ARE Ø1.00 (JF-100) BECAUSE Ø.625 FEET WOULD DROP IN THE 11/16 TABLE SLOTS OF
GD-2. SPINDLES 1, 2, 3: JIG ON THE FEET UNDER THE BASE. SPINDLE 4: JIG TIPPED BACK ON
THE FEET OF ITEM 3.
7.
STAMP 3/16 HIGH ON TOP OF ITEM 2: T-231 REV A RL-40-203 REV D.
8.
WEIGHT, WITH PART, 21 LB (CALCULATED). TS-04 LIMIT 25 LB. NO SHARP CORNERS.
9.
ITEM 12 SHOWN IN PLACE FOR DRILLING. ITEM 10 TAKES ITS PLACE FOR REAMING. SECTIONS
B-B AND C-C ARE ON SHEET 2. BILL OF MATERIAL IS ON SHEET 3.
CUTTER REACH ON GD-2, TABLE ON ITS BOTTOM STOP (INCHES ABOVE TABLE)
SP.
CUTTER
OUT OF JAWS
TIP, QUILL UP
MUST CLEAR
TIP AT DEPTH
1
23/64 DRILL D-2364
3.60
5.65
4.72
2.44
2
REAMER, ITEM 11
4.00
5.25
4.72
2.48
3
17/64 DRILL D-1764
3.05
6.20
4.72
2.46
4
#7 DRILL D-07
2.40
6.85
5.97 (KNOB)
3.52
TIP WITH QUILL UP = 12.50 - 3.25 - LENGTH OUT OF JAWS. THE QUILL TRAVELS 4.00. A FULL-LENGTH 7.00
REAMER WOULD STAND 3.75 ABOVE THE TABLE AND WOULD NOT CLEAR THE BUSHING. LOWERING THE
JIG TO SUIT IT WOULD PUT THE SPRING HOLE BEYOND THE STROKE AT SPINDLE 3. HENCE ITEM 11.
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
DRILL JIG, RL-40-203: ASSEMBLY
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231
SCALE
3/4 = 1
SHEET
1 OF 9
REV
A

--- page 2 of 9 ---
SECTION B-B, THROUGH HUB AND SET SCREW BUSHING  (3/4 = 1)
SECTION C-C, THROUGH SPRING BOSS, OFFSET  (3/4 = 1)
LEAF OMITTED. VIEWED FROM THE RIGHT.
VIEWED FROM THE RIGHT.  ITEM 26 HEAD SHOWN DIAGRAMMATICALLY.
5
21
6
3
15
15
24
23
.750 ±.002
3.240
2
14
7
19
27
27
18
9
20
26
3
OPENS 110°
8.3 OPEN
FRONT, LEAF OPEN TO LOAD  (3/8 = 1)
TABLE, GD-2
CHUCK, SPINDLE 4
#7 DRILL
4.99
OPERATOR
JIG TIPPED BACK FOR SPINDLE 4, FROM THE RIGHT END  (3/8 = 1)
HINGE BLOCK OMITTED TO SHOW THE PART.
ASSEMBLY, IN THIS ORDER
1.
PRESS ITEM 6 INTO ITEM 1. FIT FOUR FEET UNDER ITEM 1. SEAT OF ITEM 6 TO BE PARALLEL TO THE
PLANE OF THE FEET WITHIN .0005; GRIND FEET IN PLACE IF NEEDED. ALL FOUR FEET TO TOUCH.
2.
SCREW AND DOWEL ITEM 3 TO THE REAR EDGE OF ITEM 1, SQUARE TO THE BASE WITHIN .001 IN
3.00. FIT FOUR SIDE FEET. GRIND THEM FLAT TO .0005 AND PARALLEL TO THE LINE OF CENTERS
WITHIN .002 IN 5.00.
3.
SCREW AND DOWEL ITEM 4. PRESS ITEM 17 THROUGH THE EARS OF ITEM 2 WITH ITEM 4 BETWEEN
THEM. PIN ENDS LIE .25 INSIDE EACH EAR. LEAF TO SWING FREELY WITH NO SHAKE THAT CAN BE
FELT.
4.
GRIND THE REST PAD ON TOP OF ITEM 3 UNTIL THE UNDERSIDE OF THE CLOSED LEAF IS PARALLEL
TO THE SEAT OF ITEM 6 WITHIN .001 IN 4.00. FIT ITEM 26. A QUARTER TURN MUST HOLD THE LEAF
DOWN ON THE PAD.
5.
WITH THE JIG ON ITS FEET ON BP-1 AND THE LEAF CLOSED AND LATCHED, SET THE AXIS PARALLEL
TO THE FACE OF ITEM 3, INDICATE THE PIN OF ITEM 6 FOR ZERO, AND BORE BOTH BUSHING HOLES
IN ITEM 2 TO FINISH SIZE. LINK HOLE 4.2500 ±.0005. THIS IS THE ONE DIMENSION THE JIG EXISTS TO
HOLD.
6.
PRESS ITEMS 13 AND 14. DRILL AND TAP FOR ITEM 16 FROM THE BUSHING IN PLACE, .780 CENTER
TO CENTER.
7.
PRESS ITEM 21 IN ITEM 5. SET ITEM 5 SO THE BUSHING IS ON THE BORE CENTER WITHIN .002, .750
±.002 ABOVE THE SEAT, AND SQUARE TO THE LINE OF CENTERS WITHIN .005 IN 1.00. SCREW, REAM,
DOWEL.
8.
RUN ITEM 22 DOWN HARD IN ITEM 6 WITH THREAD-LOCKING COMPOUND. TOP OF STUD 2.30 ABOVE
SEAT.
9.
SET ITEM 20 SO ITS NOSE IS PUSHED BACK .06 TO .12 BY A CASTING HELD TO THE STOP. LOCK
WITH COMPOUND.
10.
JACKS TO RISE FREELY BY THEIR SPRINGS. WITH THE LOCK SCREW FINGER TIGHT A JACK SHALL
NOT SINK MORE THAN .001 UNDER 300 LB ON THE ARBOR PRESS.
CHECK THE FINISHED JIG
1.
ITEM 6 PIN TO LINK LINER, LEAF CLOSED: 4.2500 ±.0005. OPEN AND CLOSE FIVE TIMES; REPEAT
WITHIN .0005 TOTAL.
2.
LINK BUSHING AXIS SQUARE TO SEAT WITHIN .0003 PER INCH.
3.
STOP PIN CENTER .787 ±.001 FROM LINE OF CENTERS. SPRING BUSHING 1.628 / 1.366 ±.001.
4.
FIVE PIECES, BOTH CAVITIES, TO THE CMM BEFORE RELEASE (TS-04, 7).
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
DRILL JIG, RL-40-203: SECTIONS AND ASSEMBLY NOTES
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231
SCALE
AS NOTED
SHEET
2 OF 9
REV
A

--- page 3 of 9 ---
BILL OF MATERIAL, T-231
ITEM
QTY
DESCRIPTION
MATERIAL OR CRIB NO.
STOCK SIZE / LENGTH
SOURCE
ON HAND
1
1
BASE
1018 CF, 1.000 x 6.00
1.000 x 6.00 x 7.50
MADE
15 IN.
2
1
BUSHING PLATE (LEAF)
1018 CF, .750 x 4.00
.750 x 4.00 x 5.00
MADE
27 IN. (2, 3)
3
1
REAR PLATE
1018 CF, .750 x 4.00
.750 x 4.00 x 6.30
MADE
SAME BAR
4
1
HINGE BLOCK
1018 CF, 1.000 x 3.00
1.000 x 3.00 x 2.10
MADE
18 IN.
5
1
SET SCREW BUSHING BLOCK
1018 CF, .750 x 4.00
.750 x 2.00 x 1.85
MADE
SAME BAR
6
1
LOCATOR
O1 DRILL ROD Ø2.000
Ø2.000 x 2.20
MADE
6 IN.
7
2
JACK PLUNGER
O1 DRILL ROD Ø.750
Ø.750 x 2.00 EACH
MADE
29 IN.
8
1
STOP PIN
O1 DRILL ROD Ø.750
Ø.750 x 2.80
MADE
SAME BAR
9
1
GUARD PIN
O1 DRILL ROD Ø.375
Ø.375 x 2.10
MADE
36 IN.
10
1
REAMER BUSHING, HONED .3762/.3764
S-48-12-.3750
CRIB, ALTERED
ALTERED
4
11
2
REAMER Ø.3760, CUT TO 5.50
R-3760
CRIB, ALTERED
ALTERED
2
12
1
SLIP BUSHING, 23/64 DRILL
S-48-12-.3594
.750 BODY
STOCK
3
13
1
LINER, HEADLESS
L-64-12
Ø1.0017 x .750
STOCK
4
14
1
PRESS BUSHING, 17/64 DRILL
P-32-12-.2656
Ø.5016 x .750
STOCK
5
15
8
JIG FOOT Ø1.00 x .500
JF-100
STOCK
12
16
1
LOCK SCREW FOR SLIP BUSHING
LS-1
5/16-18
STOCK
6
17
1
HINGE PIN, GROUND
HP-31
Ø.3125 x 3.00
STOCK
3
18
2
KNURLED THUMB SCREW (JACK LOCK)
KS-31
5/16-18 x 1.50
STOCK
8
19
2
COMPRESSION SPRING
CS-25
.24 x 1.00, 9 LB/IN
STOCK
20
20
1
SPRING PLUNGER
SP-38
3/8-16 x 1.12
STOCK
6
21
1
PRESS BUSHING, #7 DRILL
P-26-12-.2010
Ø.4077 x .750
STOCK
2
22
1
STUD, B7
SD-38
3/8-16 x 3.00
STOCK
10
23
1
C-WASHER Ø1.50
CW-38
FOR 3/8 STUD
STOCK
4
24
1
HEX NUT, .562 A/F
HN-38
3/8-16, GR 8
STOCK
40
25
6
DOWEL PIN
DP-2510
Ø.2501 x 1.00
STOCK
50
26
1
QUARTER-TURN SCREW, LEAF
QT-25
1/4-20
STOCK
4
27
2
DOWEL PIN, AS PUSH PIN
DP-2510
Ø.2501 x 1.00
STOCK
INCL. 25
28
8
SOCKET HEAD CAP SCREW, FEET
SH-31
5/16-18 x .75
STOCK
150
29
3
SOCKET HEAD CAP SCREW, ITEM 3
SH-31
5/16-18 x 1.25
STOCK
INCL. 28
30
2
SOCKET HEAD CAP SCREW, ITEM 4
SH-31
5/16-18 x 1.50
STOCK
INCL. 28
31
2
SOCKET HEAD CAP SCREW, ITEM 5
SH-25
1/4-20 x 1.25
STOCK
200
NOTES
1.
NOTHING IS BOUGHT. PURCHASES $0. ALL CRIB AND RACK QUANTITIES ARE FROM THE
COUNT OF 05 JUN 2026.
2.
ITEMS 1 TO 11 HAVE DETAILS, SHEETS 4 TO 9. "ALTERED" MEANS A CRIB ITEM THE
TOOLROOM CHANGES.
3.
ITEM 28: LENGTH GIVES ABOUT .55 OF THREAD WITH THE HEAD SUNK IN THE FOOT. CHECK
AGAINST THE FOOT ON HAND.
4.
ITEM 11 TAKES BOTH R-3760 REAMERS IN THE CRIB. ORDER REPLACEMENTS FOR THE
SEPTEMBER RUN IF FULL-LENGTH ONES ARE WANTED.
5.
ITEM 23, C-WASHER, BEARS DIRECTLY ON THE CAST HUB FACE. THE SPHERICAL WASHERS IN
THE CRIB (SW-38) ARE Ø.812 AND WILL NOT PASS BORE -A-.
6.
ITEM 15: USE JF-100 ONLY. JF-62 IS Ø.625 AND WOULD DROP IN A TABLE SLOT.
7.
THREAD-LOCKING COMPOUND FOR ITEMS 20, 22 AND THE FOOT SCREWS.
SHEETS
SHEET
CONTENT
1
ASSEMBLY, PLAN AND SECTION A-A, REACH TABLE
2
SECTIONS B-B AND C-C, ASSEMBLY AND CHECKING NOTES
3
BILL OF MATERIAL
4
T-231-1 BASE
5
T-231-2 BUSHING PLATE (LEAF)
6
T-231-3 REAR PLATE
7
T-231-4 HINGE BLOCK, T-231-5 SET SCREW BUSHING BLOCK
8
T-231-6 LOCATOR, -7 JACK PLUNGER, -8 STOP PIN, -9 GUARD PIN
9
T-231-10 REAMER BUSHING, T-231-11 SHORT REAMER (ALTERED CRIB ITEMS)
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
BILL OF MATERIAL
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231
SCALE
NONE
SHEET
3 OF 9
REV
A

--- page 4 of 9 ---
E
E
E
E
F
F
G
G
H
H
J
J
K
K
K
L
L
A
B
B
C
D
M
N
1.250
6.100
1.900
2.000
4.250 ±.001
.787 ±.001
PLAN (TOP)
X0, Y0
M
.980
.630
.880 ±.005
7.350
FRONT EDGE
K
K
K
L
L
.100
.600
2.550
3.000
3.500
X0
.490
REAR EDGE
(VIEWED FROM BEHIND)
N
1.900
.630
RIGHT END
HOLE
NO.
LOCATION X, Y
SIZE
FOR / NOTE
A
1
0, 0 (ORIGIN)
BORE Ø1.0000 +.0003/-.0000 THRU
PRESS FOR ITEM 6. SQUARE TO TOP .0003
B
2
4.620, 0
1.875, 1.480
BORE Ø.7505 +.0005/-.0000 x .880 DEEP,
FLAT BOTTOM
SLIDING FIT FOR ITEM 7. FINISH 63
C
1
4.250 ±.001, -.787 ±.001
REAM Ø.3125 +.0002/-.0000 THRU
PRESS FOR ITEM 8
D
1
1.800, -1.080
REAM Ø.3743 +.0003/-.0000 x .42 DEEP MAX
PRESS FOR ITEM 9. DO NOT RUN INTO M
E
4
-.750, -1.400
5.600, -1.400
4.600, 1.500
-.750, 1.500
TAP 5/16-18 x .70 DEEP, FROM BOTTOM
FEET, ITEM 15
F
2
5.530, .500
5.530, 1.380
DRILL Ø.344 THRU, C'BORE Ø.50 x .33 DEEP
FROM BOTTOM
ITEM 30 INTO ITEM 4
G
2
5.780, .900
5.280, 1.720
REAM Ø.2500 THRU AT ASSEMBLY
DOWELS, ITEM 25, WITH ITEM 4
H
2
.280, -1.375
.700, -1.375
DRILL Ø.281 THRU, C'BORE Ø.41 x .28 DEEP
FROM BOTTOM
ITEM 31 INTO ITEM 5
J
2
-.120, -1.375
1.050, -1.375
REAM Ø.2500 THRU AT ASSEMBLY
DOWELS, ITEM 25, WITH ITEM 5
K
3
X .600, 2.550, 3.500
IN REAR EDGE, .490 DOWN
TAP 5/16-18 x .90 DEEP
ITEM 29, ITEM 3 TO BASE
L
2
X .100, 3.000
IN REAR EDGE, .490 DOWN
REAM Ø.2500 x .52 DEEP AT ASSEMBLY
DOWELS, ITEM 25, WITH ITEM 3
M
1
X 1.875
IN FRONT EDGE, .630 DOWN
DRILL Ø.257 INTO B (3.0 DEEP). TAP 5/16-18
x 1.25 DEEP
ITEM 18 AND TWO ITEM 27. PINS MUST
SLIDE
N
1
Y 0
IN RIGHT END, .630 DOWN
DRILL Ø.257 INTO B. TAP 5/16-18 THRU
ITEM 18
1.
MILL TOP AND BOTTOM TO .980, FLAT AND PARALLEL .001, FINISH 63. REAR EDGE SQUARE TO TOP
AND PARALLEL TO THE X AXIS WITHIN .001, FINISH 63.
2.
BORE A, B AND C IN ONE SETTING ON BP-1, X AXIS PARALLEL TO THE REAR EDGE.
3.
DEBUR WHERE M AND N BREAK INTO B. .10 OF STOCK REMAINS UNDER B: KEEP IT, IT CARRIES
THE SPRING.
T-231-1
BASE. 1 REQUIRED
MATERIAL
1018 CF FLAT, 1.000 x 6.00, FROM RACK
STOCK SIZE
1.000 x 6.00 x 7.50 LONG. SAW TO 4.0 WIDE
HEAT TREAT
STRESS RELIEVE AFTER ROUGHING. DO NOT HARDEN
FINISH
BRIGHT, OILED. 125 EXCEPT AS NOTED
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
BASE
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231-1
SCALE
1:1
SHEET
4 OF 9
REV
A

--- page 5 of 9 ---
A
B
C
D
E
E
X0, Y0 = CENTER OF
LOCATOR, ITEM 6
1.050
4.770
3.350
1.630
.950
1.750
.800
2.001 +.001/-.000
.750
.750
4.2500 ±.0005  AT ASSEMBLY, SHEET 2 STEP 5
1.200
PLAN (TOP)
.740
.370 ±.001
R.37
FRONT EDGE
UNDERSIDE IS DOWN
HOLE
LOCATION X, Y
SIZE
FOR / NOTE
A
4.2500 ±.0005, .000 ±.001
BORE Ø1.0006 +.0004/-.0000 THRU
PRESS FOR LINER, ITEM 13 (1.0015/1.0018). ROUGH
TO Ø.94; FINISH AT ASSEMBLY ONLY
B
1.628 ±.001, 1.366 ±.001
BORE Ø.5005 +.0004/-.0000 THRU
PRESS FOR BUSHING, ITEM 14 (.5014/.5017). ROUGH
TO Ø.47; FINISH AT ASSEMBLY ONLY
C
4.250, .780
TAP 5/16-18 THRU
LOCK SCREW, ITEM 16. LOCATE FROM LINER AT
ASSEMBLY
D
2.250, 2.370
SLOT TO PASS HEAD OF ITEM 26 WITH .015
CLEARANCE ALL ROUND, LONG WAY ALONG X.
DRAWN .34 x .70
MEASURE THE SCREW BEFORE MILLING. IF ITS GRIP
IS UNDER .740, SPOTFACE TOP OF LEAF TO SUIT
E
X 5.450 ±.005, BOTH EARS IN
LINE
REAM AND HONE Ø.0002 TO .0004 UNDER ITEM
17, THRU BOTH EARS IN ONE SETTING
PIN (Ø.3125 NOMINAL) IS TIGHT IN THE LEAF AND
TURNS IN ITEM 4. MEASURE THE PIN
NOTES
1.
MILL BOTH FACES TO .740, FLAT AND PARALLEL WITHIN .001. UNDERSIDE FINISH 63. ROUGH OUT, RELIEVE AT 1100°F OR
LET LIE OVERNIGHT, THEN FINISH, SO THE LEAF STAYS FLAT.
2.
SIDES OF THE 2.001 SLOT SQUARE TO HOLE E WITHIN .001. FIT TO ITEM 4 WITH .001 TO .002 TOTAL SIDE CLEARANCE.
3.
HOLES A AND B ARE BORED WITH THE LEAF HINGED, CLOSED AND LATCHED. DO NOT FINISH THEM ON THE BENCH. THIS
TAKES THE HINGE, DOWELS AND PAD OUT OF THE 4.2500.
4.
STAMP TOP, 3/16 HIGH: T-231 REV A / RL-40-203 REV D.
5.
STAMP BESIDE HOLE A, 1/8 HIGH: DRILL 23/64 THEN REAM .3760.
T-231-2
BUSHING PLATE (LEAF). 1 REQUIRED
MATERIAL
1018 CF FLAT, .750 x 4.00, FROM RACK
STOCK SIZE
.750 x 4.00 x 5.00 LONG
HEAT TREAT
STRESS RELIEVE ONLY
FINISH
BRIGHT, OILED. 125 EXCEPT AS NOTED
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
BUSHING PLATE (LEAF)
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231-2
SCALE
1:1
SHEET
5 OF 9
REV
A

--- page 6 of 9 ---
P
P
P
P
Q
Q
Q
R
R
S
T
X0
1.250
4.900
1.620
2.700  PAD
.500
2.540
2.280
3.040 (GRIND PAD AT ASSEMBLY)
.490
RELIEVE .030
FRONT FACE (AGAINST BASE), AS SEEN FROM THE OPERATOR'S SIDE
.740
.370
RIGHT END
HOLE
NO.
LOCATION X, HEIGHT ABOVE BOTTOM
SIZE
FOR / NOTE
P
4
-.750, .500 AND 4.350, .500
-.750, 2.540 AND 4.350, 2.540
TAP 5/16-18 x .60 DEEP FROM THE BACK FACE
SIDE FEET, ITEM 15
Q
3
.600, .490
2.550, .490
3.500, .490
DRILL Ø.344 THRU, C'BORE Ø.50 x .33 DEEP FROM THE BACK FACE
ITEM 29 INTO ITEM 1
R
2
.100, .490
3.000, .490
REAM Ø.2500 THRU AT ASSEMBLY
DOWELS, ITEM 25
S
1
1.620, 2.280
TAP 3/8-16 THRU
SPRING PLUNGER, ITEM 20. LOCK WITH COMPOUND
T
1
2.250, IN TOP EDGE, .370 FROM FRONT FACE
TAP 1/4-20 x .50 DEEP MAX. (S IS BELOW)
QUARTER-TURN SCREW, ITEM 26
NOTES
1.
MILL TO .740. FRONT AND BACK FACES FLAT AND PARALLEL WITHIN .001, FINISH 63.
2.
BOTTOM EDGE SQUARE TO FRONT FACE WITHIN .001.
3.
THE PAD, TOP EDGE FROM LEFT END TO X 2.700, IS THE ONLY PLACE THE LEAF RESTS.
LEAVE .010 ON IT AND GRIND AT ASSEMBLY, SHEET 2 STEP 4.
4.
BACK FACE CARRIES THE FOUR FEET FOR SPINDLE 4. AFTER THE FEET ARE FITTED GRIND
THEM FLAT WITHIN .0005.
T-231-3
REAR PLATE. 1 REQUIRED
MATERIAL
1018 CF FLAT, .750 x 4.00, FROM RACK
STOCK SIZE
.750 x 4.00 x 6.30 LONG. SAW TO 3.1 HIGH
HEAT TREAT
NONE
FINISH
BRIGHT, OILED. 125 EXCEPT AS NOTED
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
REAR PLATE
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231-3
SCALE
1:1
SHEET
6 OF 9
REV
A

--- page 7 of 9 ---
1.000
.420
2.430 ±.001
2.730
R.42
FRONT
2.000 +.000/-.001
2.850
HONE THRU TO .0002 TO .0004 OVER
ITEM 17 (Ø.3125 NOM.). PIN TURNS HERE.
RIGHT SIDE
.550
.950
1.430
1.770
.500
.250
.750
2 TAP 5/16-18 x 1.00 DEEP (ITEM 30)
2 REAM Ø.2500 x .52 DEEP AT
ASSEMBLY WITH ITEM 1 (ITEM 25)
BOTTOM, SEEN THROUGH FROM ABOVE.  LEFT FACE (TOWARD THE PART) AT TOP, FRONT AT LEFT
1.750
1.500 ±.001
1.900
.450
.330
.730
1.150
1.500
BORE Ø.4066 +.0004/-.0000 THRU.
PRESS FOR ITEM 21 (.4075/.4078).
SQUARE TO BACK FACE .001
FRONT
.750
.375
RIGHT SIDE
RIGHT-HAND FACE IN THIS
VIEW IS THE BACK FACE,
TOWARD THE HUB
2 TAP 1/4-20
x .75 DEEP
(ITEM 31)
DOWELS: 2 REAM Ø.2500 x .52 DEEP, AT .330 AND 1.500, AT ASSEMBLY (ITEM 25).
T-231-4
HINGE BLOCK. 1 REQUIRED
MATERIAL
1018 CF FLAT, 1.000 x 3.00, FROM RACK
STOCK SIZE
1.000 x 3.00 x 2.10 LONG. THE 3.00 STANDS VERTICAL
HEAT TREAT
NONE
FINISH
BOTTOM 63, SQUARE TO LEFT FACE AND TO HOLE .001
NOTE
THE SQUARE SHOULDER AT 2.730 STOPS THE LEAF AT ABOUT 110° OPEN. LEAVE IT SQUARE. HOLE PARALLEL
TO BOTTOM WITHIN .0005 IN 2.00.
T-231-5
SET SCREW BUSHING BLOCK. 1 REQUIRED
MATERIAL
1018 CF FLAT, .750 x 4.00, FROM RACK
STOCK SIZE
.750 x 2.00 x 1.85 (FROM THE DROP OF ITEM 3 OR 2)
HEAT TREAT
NONE
FINISH
BOTTOM 63, SQUARE TO BACK FACE .001
NOTE
BACK FACE STANDS 1.000 FROM THE BORE CENTER, .12 CLEAR OF THE CAST HUB, FOR CHIPS. BUSHING
FLUSH WITH BOTH FACES.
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
HINGE BLOCK AND SET SCREW BUSHING BLOCK
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231-4, -5
SCALE
1:1
SHEET
7 OF 9
REV
A

--- page 8 of 9 ---
Ø.7507 +.0000/-.0002
Ø1.625
Ø1.0008 +.0000/-.0002
.750 ±.001
.280
.950
LEAD 15° x .08
UNDERCUT .06 WIDE x .03 DEEP
IN SEAT, ROUND THE PIN
TAP 3/8-16 x 1.00 FULL THD.
FROM TOP OF PIN (ITEM 22)
SEAT -S-
3 CHIP SLOTS
.12 WIDE x .06 DEEP,
EQUALLY SPACED
PLAN (1:1)
T-231-6  LOCATOR  (1-1/2 : 1)
T-231-6
LOCATOR. 1 REQUIRED
MATERIAL
O1 DRILL ROD Ø2.000, FROM RACK
STOCK SIZE
Ø2.000 x 2.20 LONG
HEAT TREAT
HARDEN, DRAW TO 58-60 RC. STOP OFF THE THREAD
FINISH
GRIND PIN, SEAT -S- AND SHANK IN ONE CHUCKING. FINISH 16 ON PIN, 32 ON SEAT
HOLD
SEAT SQUARE TO PIN WITHIN .0002. PIN AND SHANK CONCENTRIC .0002 TIR. BORE -A- IS .7510 TO .7516 AT THIS
OPERATION: PIN CLEARANCE .0003 TO .0011.
WHY SHORT
PIN TOP IS .37 BELOW THE SET SCREW HOLE, SO THE BURR IN BORE -A- NEVER MEETS IT.
Ø.750 STOCK
1.620
.295
.567
Ø.190
CROWN R.12, POLISH
DRILL Ø.265 x .74 DEEP
FOR SPRING, ITEM 19
FLAT, 10° TO AXIS,
.100 DEEP AT THIS
END, RUNS OUT
AT .567
T-231-7  JACK PLUNGER  (1.4 : 1)
T-231-7
JACK PLUNGER. 2 REQUIRED
MATERIAL
O1 DRILL ROD Ø.750, FROM RACK
STOCK SIZE
Ø.750 x 2.00 LONG, EACH
HEAT TREAT
56-58 RC
FINISH
O.D. AS DRAWN ROD, POLISHED. FLAT 32
NOTE
FLAT DEEPER AT THE BOTTOM, SO DRILL
THRUST WEDGES IT ON THE SCREW.
Ø.5000 ±.0005
1.750
.900
Ø.3132 ±.0001
1.410
.200
RELIEF Ø.440
SPANS THE
PARTING LINE
T-231-8  STOP PIN  (1 : 1)
T-231-8
STOP PIN. 1 REQUIRED
MATERIAL
O1 DRILL ROD Ø.750, FROM RACK
STOCK SIZE
Ø.750 x 2.80 LONG
HEAT TREAT
58-60 RC. GRIND
FINISH
32. HEAD AND SHANK CONC. .0005 TIR
NOTE
HEAD Ø SETS THE .037 OFFSET. WHEN THE
FOUNDRY CORRECTS THE PATTERN, PRESS
OUT AND RE-FIGURE. (Ø.574 CENTERS THE
HOLE ON THE BOSS.)
2.070
Ø.375 STOCK
T-231-9  GUARD PIN
T-231-9
GUARD PIN. 1 REQUIRED
MATERIAL
O1 DRILL ROD Ø.375, FROM RACK. NOT
HARDENED
STOCK SIZE
Ø.375 x 2.10 LONG. CHAMFER .08 x .12 ONE
END
NOTE
STANDS 1.65 ABOVE BASE. KEEPS A PART
LOADED OTHER SIDE UP OFF THE LOCATOR.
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
LOCATOR, JACK PLUNGER, STOP PIN, GUARD PIN
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231-6 TO -9
SCALE
AS NOTED
SHEET
8 OF 9
REV
A

--- page 9 of 9 ---
HONE Ø.3763 ±.0001 THRU
(Ø.7497)
(.750)
(.4375)
ETCH ON HEAD:
T-231-10   REAM .3760
T-231-10  REAMER BUSHING, ALTERED FROM CRIB  (2 : 1)
T-231-10
REAMER BUSHING. 1 REQUIRED
MATERIAL
CRIB BUSHING S-48-12-.3750 (4 ON HAND). I.D. NOW .3751/.3754
WORK
HONE I.D. TO .3762/.3764. NOTHING ELSE CHANGES
HEAT TREAT
NONE. AS BOUGHT
HOLD
BORE CONCENTRIC WITH O.D. .0003 TIR, STRAIGHT .0001, FINISH 8
CHECK
ITEM 11 MUST PASS FREELY BY HAND. IF THE REAMER MIKES OVER .3761, HONE TO .0002 OVER THE REAMER
WHY
S-48-12-.3760 IS NOT STOCKED AND TAKES 10 WORKING DAYS. A .376 REAMER WILL NOT ENTER THE .3750
BUSHING.
ITEM 12
THE DRILL BUSHING S-48-12-.3594 IS NOT ALTERED. ETCH ON ITS HEAD: T-231-12 DRILL 23/64
5.50
(1.75 FLUTE)
1.50 CUT OFF
CUT OFF COOL. CHAMFER .03 x 45°
Ø.3760. DO NOT TOUCH THE FLUTES
T-231-11  REAMER, ALTERED FROM CRIB  (1 : 1)
T-231-11
REAMER, SHORT. 2 REQUIRED (ONE TO RUN, ONE SPARE)
MATERIAL
CRIB REAMER R-3760 (2 ON HAND), 7.00 LONG
WORK
CUT SHANK TO 5.50 OVER ALL WITH A CUTOFF WHEEL, WET. CHAMFER. DEBUR. ETCH SHANK: T-231-11
HEAT TREAT
NONE. AS BOUGHT
WHY
AT 7.00 LONG, 1.50 IN THE CHUCK, THE REAMER HANGS TO 3.75 ABOVE THE TABLE WITH THE QUILL FULL UP. TOP OF
BUSHING IS 4.72. AT 5.50 IT HANGS TO 5.25 AND CLEARS BY .53.
CHECK
INDICATE THE FLUTES IN SPINDLE 2: .002 TIR OR LESS. CUT A TEST HOLE IN DUCTILE IRON. HOLE MUST MEASURE
.3761 TO .3764.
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
SHERMAN CREEK STAGE HARDWARE CO., INC.   NEW YORK, NY
TITLE
REAMER BUSHING AND SHORT REAMER
PART SERVED
RL-40-203 REV D
DRAWN BY
R. REYNOLDS
DATE
11 JUN 2026
APPROVED
MACHINE / OPERATION
GD-2 / OP 30
GENERAL TOLERANCES (TS-04), INCHES
.XX ±.010   .XXX ±.005   .XXXX ±.0005   ANGLES ±1/2°
FINISH 125 UNLESS NOTED.  BREAK EDGES .015.  DO NOT SCALE.
THIRD ANGLE PROJECTION
TOOL NO.
T-231-10, -11
SCALE
AS NOTED
SHEET
9 OF 9
REV
A
```

## T-231\_setup\_sheet\_Op30.pdf

[Open the file](output/T-231_setup_sheet_Op30.pdf) · PDF, 59 KB

```
SETUP SHEET    RL-40-203 Rev D, Crank, cam, rope lock    OPERATION 30
Sherman Creek Stage Hardware Co., Inc.     W.O. 26-0629, 310 pieces, starts Mon 29 JUN 2026     Operator: Mr. Estrada     Sheet Rev A, 11 JUN 2026
Machine GD-2     Jig T-231 Rev A (21 lb with part)     Part comes from Op 20 with bore -A- and face -B- finished.  Flood coolant on all spindles.
Sp.
Work
Cutter (crib no.)
Bushing
Out of jaws
RPM
Feed
Stop: tip above
table
1
Drill link hole thru
23/64 drill, D-2364
T-231-12, marked DRILL
23/64
3.60
850
5 in/min (.006)
2.44
2
Ream link hole thru
.3760 reamer, SHORT,
T-231-11
T-231-10, marked REAM
.3760
4.00 (1.50 in
jaws)
450
4-1/2 in/min (.010)
2.48
3
Drill spring hole thru
17/64 drill, D-1764
Fixed in leaf
3.05 (not less
than 1.00 in
jaws)
1150
5-3/4 in/min (.005)
2.46
4
Drill set screw hole
into bore, jig tipped
back
#7 drill, D-07
Fixed in front block
2.40
1150 (top
step)
4-1/2 in/min (.004)
3.52
Use the nearest speed step that is not higher. Feeds are hand feeds to start from. If the drill squeals or the reamer tears, stop and call the toolroom.
BEFORE THE FIRST PIECE
1.
Table hard down on its bottom stop. Leave it there. The cutter lengths
above work only at that height.
2.
Rear rail on. Table wiped. Feet must not rock.
3.
Spindle 2: indicate the reamer, .002 or less.
4.
Set all four stops from the table with a height gage. Try each one
slowly with a casting in the jig, never with the jig empty.
5.
Send the first piece to the CMM. Then run five pieces, at least two
from each cavity, and wait for Miss Hollis to release them.
EACH PIECE
1.
Jig at the left end of the table, clear of spindle 1. Both jack screws
loose, leaf open. Brush off the seat, pin and stop.
2.
Lower the part over the stud, face -B- DOWN, spring boss to the
REAR. Link boss goes behind the stop pin. If it will not sit down, it is
wrong side up. Do not force it.
3.
Press the hub down and see that the link boss touches the stop pin.
C-washer on, nut tight with the 6 in. wrench (about 10 lb-ft).
4.
Then tighten jack screw 1 (right end) and jack screw 2 (front), finger
tight. Always after the nut.
5.
Close the leaf, quarter turn. Put in the DRILL bushing, turn it under the
lock screw.
6.
Spindle 1, drill. Change to the REAM bushing. Spindle 2, ream, and
feed out with the spindle turning. Take the bushing out.
7.
Slide the jig about 1-3/8 forward off the rail. Spindle 3, drill the spring
hole.
8.
Tip the jig BACK onto its four rear feet, base toward you. Spindle 4,
drill the set screw hole.
9.
Set the jig back down on its base feet. Open the leaf, loosen both jack
screws, slacken the nut half a turn, draw the C-washer, lift the part
over the nut.
JIG FROM ABOVE, LEAF CLOSED (part in broken line)
Quarter turn
Stop pin
Jack
screw 1
Jack screw 2
Set screw
bushing
Lock screw
CHECKS
Feature, before
plating
Limits
How often
Link hole size
.3760 to .3766. Gage pins
.3760 GO, .3767 NO-GO, from
Inspection
First 5, then 1 in 10,
and after any reamer
change
Bore -A- to link hole
4.247 to 4.253, CMM
First 5, then 1 in 25
Link hole lean
.003 over the boss, CMM
With centers
Wall at link hole
.250 least
1 in 10, thinnest
place
Wall at spring hole
.188 least
1 in 10, each cavity
Spring hole
Ø.262 to .271; 1.628 and 1.366
±.010
First 5, then 1 in 25
Set screw hole
.740 to .760 from face -B-; into
bore; front side
First 5, then 1 in 25
DO NOT use the .3750 pin G-203 on the link hole here. Plating takes
up .0006 to .0010. A hole that just takes that pin now will refuse it
after plating.
GOOD TO KNOW
1.
The link hole will look about .037 off center in its boss, toward the rear.
That is correct. It lets both cavities hold their walls.
2.
Run cavity 1 and 2 mixed. Nothing on the jig changes between them.
3.
Change to the spare short reamer if a hole falls under .3761, or at 150
pieces.
4.
Lay aside and tag: any casting that will not reach the stop, any wall
under the limit, any cold shut. There are only about 25 spare.
5.
If a jack slips, a lock loosens or the leaf has shake, stop. The holes
will lean.
JIG TIPPED BACK FOR SPINDLE 4, FROM THE RIGHT END
#7 drill
Operator
this side
Column side
```
