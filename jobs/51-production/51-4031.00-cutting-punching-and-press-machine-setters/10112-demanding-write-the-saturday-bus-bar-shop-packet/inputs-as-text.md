# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BF-07\_Bus\_Bar\_Fabrication\_RevF.docx

[Open the file](inputs/BF-07_Bus_Bar_Fabrication_RevF.docx) · Word document, 38 KB

#### BF-07 Bus Bar Fabrication

##### 1. Scope

Copper and aluminum flat bus bar sawed, punched and bent in the Raton bus room. Plating, insulating sleeve and epoxy are covered in BF-09.

##### 2. Spec sheets

The bus lead issues one spec sheet for each part number and dash number before bar is pulled. Operators work from the spec sheet, not from the print. A spec sheet gives:

- Part, rev, job and quantity. A part number used on two jobs can share a sheet if both quantities are shown.

- Bar size, alloy, temper, and any limit on origin.

- Cut length of the flat.

- Each hole: distance X from the gauge end, distance Y from the fence edge, and the tool.

- Each bend: distance from the gauge end to the bend line, angle, and UP or DOWN.

- The finished dimensions to check on the first piece, with the tolerance from the print.

- A sketch of the flat with the same numbers on it.

All X dimensions run from the gauge end. Do not chain them. Give them to three places. The gauge end is the end flagged G on the print.

The flat is drawn with the print's View A face up and the gauge end at the left. The fence edge is the bottom edge in View A. The bend line is the center of the bend on the flat, which is where the brake backstop is set. UP means the bar folds toward the face that is up.

##### 3. Material

Alloy and temper are as the print says. Origin is as the job notes say; where the job notes say nothing, any origin is acceptable. Only Engineering can approve a change of alloy, temper or size. Bars with a QA HOLD tag are not cut.

##### 4. Sawing

Full bars come with mill-sheared ends. Take 0.50 in. off one end to square it before the first part. Remnants already have sawed ends and are not squared again.

Kerf is 0.125 in. Allow one kerf for every part, including the last part off a bar.

The last 4.00 in. of every bar or remnant is held in the vise. No part can come out of it. It goes to scrap, or to the remnant tree with whatever is left ahead of it.

Example: a full 144.00 bar has 139.50 for parts and their kerfs. A 60.00 remnant has 56.00.

The cut plan lists each bar or remnant by rack tag, the parts in order from the squared end, and what is left over.

##### 5. Bend deduction, 90 degree bends

Deduction is subtracted from the sum of the outside dimensions, once for each 90 degree bend. Table values were set by test bends in March 2022.

| **Bar thickness** | **Punch nose** | **Nose radius** | **Die** | **Deduction per 90** |
|-------------------|----------------|-----------------|---------|----------------------|
| 1/4               | BT-12          | .125            | V2.0    | .38                  |
| 3/8               | BT-14          | .250            | V3.0    | .59                  |

The table applies to the punch nose shown. For any other nose, work from the test bend log. Log every test bend.

##### 6. Punching and tapping

Punch size is the finished hole size on the print. Burr side is the down face. Deburr before bending.

Tapped holes are tapped in the bus room after the hole is made.

##### 7. Identification

Mark part number, job and bar lot on each piece with paint pen, on the edge, not on the joint face. Bundle by job.

##### 8. Revision history

Rev D 03/08/22 deduction table. Rev E 05/30/24 saw rules. Rev F 08/19/25 spec sheet contents.

## Bus\_Room\_Machine\_Card.pdf

[Open the file](inputs/Bus_Room_Machine_Card.pdf) · PDF, 3 KB

```
BUS ROOM MACHINE CARD
Raton plant, Dept 22. Posted 12/15/25 after the tooling change. Capability figures are from the December checks on good
copper, 30 pieces each machine.
Cold saw (asset 2204)
Stop travel
2 to 100 in.
Length repeatability
±.015
Kerf
0.125
C-frame punch, 60 ton (asset 2211)
Gauging
X stop rail to 100 in., Y fence. Pin stop to locate from a hole already in the
bar, pins 5/16 to 11/16.
Hole position, from stop, fence or pin stop
±.005
Throat
8 in.
Open height, die to ram
4.50
Punch holder
2.50 diameter
Bar
Copper to 1/2 thick, 6 wide. Flat or formed.
Bus brake, CNC (asset 2217)
1/4 bar
Punch nose BT-21, R .250, die V2.0. Shortest outside leg 1.50.
3/8 bar
Punch nose BT-22, R .375, die V3.0. Shortest outside leg 2.25.
Finished leg repeatability
±.015 each bend
Angle
±0.5°
Drill press and tapping arm (asset 2209)
Drills
Fractional to 1 in., number and letter sets. Vise and fence.
Taps
1/4-20, 5/16-18, 3/8-16, 1/2-13, plug and bottoming, cut thread
```

## Bus\_Schedule\_WK04.xlsx

[Open the file](inputs/Bus_Schedule_WK04.xlsx) · Excel workbook, 8 KB

**Sheet: WK04 Bus**

| COLFAX SWITCHGEAR &amp; ENCLOSURE CO. - RATON - BUS ROOM SCHEDULE, WEEK 04 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Printed Thu 01/15/26 06:50   Owner: V. Gibson   Includes Sat 01/17 overtime shift |   |   |   |   |   |   |   |   |   |   |
| Pri | Job | WO | Part | Rev | Description | Qty | Need at bus assy | Ship | Status | Remarks |
| 0 | J-4466 | 88214-01 | CB-2230 | C | Ground bus, 66 in. | 1 | 2026-01-13 | 2026-01-16 | COMPLETE | Done 1/13 BB |
| 0 | J-4466 | 88214-02 | CB-2409 | A | Cross bus, 36 in. | 3 | 2026-01-13 | 2026-01-16 | COMPLETE | Done 1/13 BB |
| 1 | J-4471 | 88231-01 | CB-2210-01 | B | Riser bar, main, bar 1 | 6 | 2026-01-20 | 2026-01-21 | OPEN | Torqued with bar 2 |
| 1 | J-4471 | 88231-02 | CB-2210-02 | B | Riser bar, main, bar 2 | 6 | 2026-01-20 | 2026-01-21 | OPEN |   |
| 1 | J-4471 | 88231-03 | CB-2214 | A | Splice, riser to main | 12 | 2026-01-20 | 2026-01-21 | OPEN |   |
| 1 | J-4471 | 88231-04 | CB-2216 | B | Neutral link | 4 | 2026-01-20 | 2026-01-21 | OPEN |   |
| 1 | J-4471 | 88231-05 | CB-2230 | C | Ground bus, 66 in. | 2 | 2026-01-20 | 2026-01-21 | OPEN |   |
| 2 | J-4483 | 88240-01 | CB-2310-01 | A | Tap bar, feeder, bar 1 | 6 | 2026-01-19 | 2026-01-23 | OPEN |   |
| 2 | J-4483 | 88240-09 | GP-1188 | B | Glastic bus support | 18 | 2026-01-19 | 2026-01-23 | OPEN - DEPT 40 | Not bus room |
| 2 | J-4483 | 88240-02 | CB-2310-02 | A | Tap bar, feeder, bar 2 | 6 | 2026-01-19 | 2026-01-23 | OPEN |   |
| 2 | J-4483 | 88240-03 | CB-2312 | A | Offset bar, neutral | 6 | 2026-01-19 | 2026-01-23 | OPEN |   |
| 2 | J-4483 | 88240-04 | CB-2314 | A | Main bus, 44 in. | 3 | 2026-01-19 | 2026-01-23 | OPEN |   |
| 2 | J-4483 | 88240-05 | CB-2316 | A | Splice, main bus | 6 | 2026-01-19 | 2026-01-23 | OPEN |   |
| 3 | J-4490 | 88252-01 | CB-2405-01 | C | Line bar, breaker to lug pad | 6 | 2026-01-26 | 2026-01-28 | OPEN | Print change out, see ECN |
| 3 | J-4490 | 88252-02 | CB-2405-02 | C | Line bar, breaker to lug pad, opp hand | 6 | 2026-01-26 | 2026-01-28 | OPEN | Print change out, see ECN |
| 3 | J-4490 | 88252-03 | CB-2407 | A | Bridge strap, fuse block | 12 | 2026-01-26 | 2026-01-28 | OPEN |   |
| 3 | J-4490 | 88252-04 | CB-2409 | A | Cross bus, 36 in. | 3 | 2026-01-26 | 2026-01-28 | OPEN |   |
| 3 | J-4490 | 88252-05 | CB-2230 | C | Ground bus, 66 in. | 2 | 2026-01-26 | 2026-01-28 | OPEN |   |
| 4 | S-118 | 88257-01 | CB-2501-01 | D | Jumper, L | 8 | 2026-02-06 |   | OPEN |   |
| 4 | S-118 | 88257-02 | CB-2501-02 | D | Jumper, L | 8 | 2026-02-06 |   | OPEN |   |
| 4 | S-118 | 88257-03 | CB-2501-03 | D | Jumper, L | 8 | 2026-02-06 |   | OPEN |   |
| 4 | S-118 | 88257-04 | CB-2501-04 | D | Jumper, L | 8 | 2026-02-06 |   | OPEN |   |

**Sheet: Job notes**

| Job | Customer | Equipment | Notes |
|---|---|---|---|
| J-4471 | Sangre Vista Regional Medical Center, Taos | 2500A, 480Y/277V main switchboard, 2 sections | Outage window at the hospital is booked for Sat 01/24, truck leaves Wed 01/21. Bus per section: three phases. Splices and neutral links are common to both sections. |
| J-4483 | Upper Canadian River Electric Cooperative, Springer substation | 1600A distribution switchboard, 2 sections | Federally funded, BABA applies: US-melted and US-manufactured copper only, every bus part on the job including neutral. Mill certs go out with the job by lot. Assembly crew is booked on this board Mon 01/19. |
| J-4490 | Vermejo Aggregate &amp; Lime, Maxwell pit | 1200A motor control lineup, 2 sections | Each section takes 3 ea CB-2405-01 and 3 ea CB-2405-02. Sections are assembled one at a time, section 1 first. Section 2 goes on the floor when section 1 comes off, about Tue 01/27. |
| S-118 | Stock | Jumper replenishment | Min/max order, bins still above min. |

## CB\_prints\_bus\_WK04.pdf

[Open the file](inputs/CB_prints_bus_WK04.pdf) · PDF, 50 KB

```
--- page 1 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
RISER BAR, MAIN, LAMINATED PAIR
SHEET
1 OF 1
DRAWN / DATE
H. FIELDS  06/18/25
PRINT NO.
CB-2210
REV
B
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
3. -01 DIMENSIONED. -02 NESTS WITH -01 AS SHOWN: GAP SHOWN IS HELD FULL LENGTH, INCLUDING THE RISER.
4. -02 BAR ENDS AND PAD HOLES LINE UP WITH -01 AT BOTH PADS. TORQUED TOGETHER THROUGH BOTH BARS, 1/2-13 GR 5 HARDWARE.
5. QTY PER PHASE: 1 EA -01, 1 EA -02.
REV
DESCRIPTION
DATE
BY
A
RELEASED
06/18/25
HF
B
-02 ADDED, BUS UPRATED 1600A TO 2500A
11/24/25
HF
G
4.62
18.00
7.50
3/8 GAP TYP
-01 (BAR 1)
-02 (BAR 2)
BEND 90° TYP
SIDE VIEW
-01 AND -02 ASSEMBLED
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW A - LOWER PAD, FROM ABOVE
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW B - UPPER PAD, FROM ABOVE

--- page 2 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
SPLICE, RISER TO MAIN
SHEET
1 OF 1
DRAWN / DATE
H. FIELDS  06/18/25
PRINT NO.
CB-2214
REV
A
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02 OR H04
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. GAUGE END OF BAR IS FLAGGED "G".
2. HOLE PATTERN CENTERED ON BAR WIDTH.
REV
DESCRIPTION
DATE
BY
A
RELEASED
06/18/25
HF
G
12.00
EDGE VIEW   3/8 THK
1.00
1.75
1.75
1.00
1.75
4.00
8X Ø9/16 THRU

--- page 3 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
NEUTRAL LINK
SHEET
1 OF 1
DRAWN / DATE
H. FIELDS  07/02/25
PRINT NO.
CB-2216
REV
B
NTS
BAR SIZE
1/4 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
REV
DESCRIPTION
DATE
BY
A
RELEASED
07/02/25
HF
B
LEG B 10.50 TO 11.00
09/09/25
HF
G
5.00
11.00
90°
SIDE VIEW
LEG A
LEG B
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW A - LEG A, FROM ABOVE
1.00
1.75
4.00
2X Ø9/16 THRU, ON BAR CL
VIEW B - LEG B, INSIDE FACE
ROTATED 90° CW, TOP END AT RIGHT

--- page 4 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
GROUND BUS, 66 IN.
SHEET
1 OF 1
DRAWN / DATE
G. WHITE  02/11/24
PRINT NO.
CB-2230
REV
C
NTS
BAR SIZE
1/4 x 2
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02 OR H04
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. GAUGE END OF BAR IS FLAGGED "G".
2. ALL HOLES ON BAR CENTERLINE. HOLE LOCATIONS FROM GAUGE END ±.03, NON-ACCUMULATIVE.
REV
DESCRIPTION
DATE
BY
A
RELEASED
02/11/24
GW
B
TAPPED HOLES ADDED
08/30/24
GW
C
TAPPED HOLES 4X TO 5X
03/21/25
HF
G
66.00
EDGE VIEW   1/4 THK
3.00
15 EQ SP @ 4.00 = 60.00
5.00
4 EQ SP @ 12.00 = 48.00
2.00
16X Ø7/16 THRU
5X 3/8-16 UNC-2B TAP THRU

--- page 5 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
TAP BAR, FEEDER, LAMINATED PAIR
SHEET
1 OF 1
DRAWN / DATE
H. FIELDS  10/06/25
PRINT NO.
CB-2310
REV
A
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
3. -01 DIMENSIONED. -02 NESTS OUTSIDE -01 AS SHOWN: GAP SHOWN IS HELD FULL LENGTH, BOTH LEGS.
4. -02 BAR ENDS AND PAD HOLES LINE UP WITH -01 AT BOTH PADS. TORQUED TOGETHER THROUGH BOTH BARS, 1/2-13 GR 5 HARDWARE.
5. QTY PER PHASE: 1 EA -01, 1 EA -02.
REV
DESCRIPTION
DATE
BY
A
RELEASED
10/06/25
HF
G
9.50
14.25
3/8 GAP TYP
-01 (BAR 1)
-02 (BAR 2)
LEG A
LEG B
BEND 90° TYP
SIDE VIEW
-01 AND -02 ASSEMBLED
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW A - LEG A, FROM ABOVE
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW B - LEG B, INSIDE FACE
ROTATED 90° CW, TOP END AT RIGHT

--- page 6 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
OFFSET BAR, NEUTRAL
SHEET
1 OF 1
DRAWN / DATE
G. WHITE  10/08/25
PRINT NO.
CB-2312
REV
A
NTS
BAR SIZE
1/4 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
3. DIMENSIONS ON SIDE VIEW ARE TO THE LOWER FACE OF THE BAR. 8.00 IS TO THE SHARP (THEORETICAL) CORNER.
REV
DESCRIPTION
DATE
BY
A
RELEASED
10/08/25
GW
G
8.00
24.00
2.50
45°
45°
SIDE VIEW
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW A - LOWER PAD, FROM ABOVE
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW B - UPPER PAD, FROM ABOVE

--- page 7 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
MAIN BUS, 44 IN.
SHEET
1 OF 1
DRAWN / DATE
H. FIELDS  10/06/25
PRINT NO.
CB-2314
REV
A
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02 OR H04
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. GAUGE END OF BAR IS FLAGGED "G".
2. END PADS: NEMA 4-HOLE PAD PATTERN, 1/2 IN. HARDWARE, CENTERED ON BAR WIDTH.
REV
DESCRIPTION
DATE
BY
A
RELEASED
10/06/25
HF
G
44.00
EDGE VIEW   3/8 THK
1.12
1.12
22.00
1.75
4.00
2X Ø9/16 THRU
NEMA 4-HOLE PAD, SEE NOTE 2
FIRST ROW AT 1.12 FROM END
NEMA 4-HOLE PAD, SEE NOTE 2
FIRST ROW AT 1.12 FROM END

--- page 8 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
SPLICE, MAIN BUS
SHEET
1 OF 1
DRAWN / DATE
H. FIELDS  10/06/25
PRINT NO.
CB-2316
REV
A
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02 OR H04
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. GAUGE END OF BAR IS FLAGGED "G".
2. HOLE PATTERN CENTERED ON BAR WIDTH.
REV
DESCRIPTION
DATE
BY
A
RELEASED
10/06/25
HF
G
8.00
EDGE VIEW   3/8 THK
1.00
1.75
2.50
1.75
1.00
1.75
4.00
8X Ø9/16 THRU

--- page 9 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
LINE BAR, BREAKER TO LUG PAD
SHEET
1 OF 1
DRAWN / DATE
G. WHITE  04/22/25
PRINT NO.
CB-2405
REV
B
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
3. -01 SHOWN. -02 OPPOSITE HAND.
4. 1/4-20 TAP IS FOR VOLTAGE SENSE LEAD. MUST FACE THE CT SIDE ON BOTH HANDS.
REV
DESCRIPTION
DATE
BY
A
RELEASED
04/22/25
GW
B
SENSE TAP ADDED
08/05/25
GW
G
7.00
20.00
90°
SIDE VIEW
LEG A
LEG B
1.00
1.75
1.75
4.00
4X Ø9/16 THRU
VIEW A - LEG A, FROM ABOVE
1.00
1.75
4.00
6.50
.75
1/4-20 UNC-2B TAP THRU
4X Ø9/16 THRU
VIEW B - LEG B, INSIDE FACE
ROTATED 90° CW, TOP END AT RIGHT

--- page 10 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
BRIDGE STRAP, FUSE BLOCK
SHEET
1 OF 1
DRAWN / DATE
G. WHITE  05/14/25
PRINT NO.
CB-2407
REV
A
NTS
BAR SIZE
1/4 x 2
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
3. PART IS SYMMETRICAL ABOUT ITS CENTER.
4. MOUNTS TO MOLDED FUSE BLOCK STUDS. HARDWARE 3/8-16.
REV
DESCRIPTION
DATE
BY
A
RELEASED
05/14/25
GW
G
8.500
.75
.75
5.00
3.00
90° TYP (4 BENDS)
SIDE VIEW
2.00
1.00
2X Ø7/16 THRU
VIEW A - FROM ABOVE

--- page 11 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
CROSS BUS, 36 IN.
SHEET
1 OF 1
DRAWN / DATE
G. WHITE  04/22/25
PRINT NO.
CB-2409
REV
A
NTS
BAR SIZE
3/8 x 4
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02 OR H04
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. GAUGE END OF BAR IS FLAGGED "G".
2. END PATTERNS CENTERED ON BAR WIDTH.
REV
DESCRIPTION
DATE
BY
A
RELEASED
04/22/25
GW
G
36.00
EDGE VIEW   3/8 THK
1.00
1.75
1.75
1.00
1.75
18.00 TO CL OF PAIR
1.75
4.00
8X Ø9/16 THRU
2X Ø9/16 THRU, ON BAR CL

--- page 12 of 12 ---
COLFAX SWITCHGEAR & ENCLOSURE CO.
RATON PLANT - BUS ENGINEERING     RATON, NEW MEXICO
DO NOT SCALE PRINT
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, FINISHED PART
.XX ±.03     .XXX ±.010
ANGLES ±1°    INSIDE BEND R = BAR THK
HOLE DIA +.015 / -.000
BREAK SHARP EDGES, NO BURRS
TITLE
JUMPER, L, TABULATED
SHEET
1 OF 1
DRAWN / DATE
G. WHITE  09/17/23
PRINT NO.
CB-2501
REV
D
NTS
BAR SIZE
1/4 x 2
MATERIAL / FINISH
C11000 ETP COPPER BAR, ASTM B187, TEMPER H02
BARE; SCOTCH-BRITE JOINT FACES AT ASSY
NOTES
1. FLATS ARE NOT SHOWN. BAR ROOM TO DEVELOP CUT LENGTH.
2. GAUGE END OF BAR IS FLAGGED "G".
3. ONE HOLE EACH LEG, ON BAR CENTERLINE.
REV
DESCRIPTION
DATE
BY
A
RELEASED
09/17/23
GW
C
-04 ADDED
06/12/24
GW
D
-03 LEG B 8.50 TO 8.75
02/03/25
HF
G
A
B
SIDE VIEW
90°
1.00
2.00
Ø7/16 THRU
VIEW A - LEG A, FROM ABOVE
1.00
2.00
Ø7/16 THRU
VIEW B - LEG B, INSIDE FACE
ROTATED 90° CW, TOP END AT RIGHT
DASH
A
B
-01
2.50
4.00
-02
3.00
6.50
-03
4.25
8.75
-04
3.00
11.00
A AND B ARE INSIDE DIMENSIONS
```

## Copper\_Rack\_Count\_2026-01-14.csv

[Open the file](inputs/Copper_Rack_Count_2026-01-14.csv) · CSV table, 3 KB

| tag | bar\_size\_in | alloy | temper | lot | melt\_mfg\_origin | length\_in | location | status | remark |
|---|---|---|---|---|---|---|---|---|---|
| A1-01 | 3/8 x 4 | C11000 | H02 | US-2296 | USA | 144.00 | Rack A1 | OK |   |
| A1-02 | 3/8 x 4 | C11000 | H02 | US-2296 | USA | 144.00 | Rack A1 | OK |   |
| A1-03 | 3/8 x 4 | C11000 | H02 | MX-5538 | Mexico | 144.00 | Rack A1 | OK |   |
| A1-04 | 3/8 x 4 | C11000 | H02 | MX-5538 | Mexico | 144.00 | Rack A1 | OK |   |
| A1-05 | 3/8 x 4 | C11000 | H02 | MX-5538 | Mexico | 144.00 | Rack A1 | OK |   |
| A1-06 | 3/8 x 4 | C11000 | H02 | MX-5538 | Mexico | 144.00 | Rack A1 | OK |   |
| A2-01 | 3/8 x 4 | C11000 | H02 | MX-5544 | Mexico | 144.00 | Rack A2 | QA HOLD | NCR 26-004, edge laminations, awaiting mill rep |
| A2-02 | 3/8 x 4 | C11000 | H02 | MX-5544 | Mexico | 144.00 | Rack A2 | QA HOLD | NCR 26-004, edge laminations, awaiting mill rep |
| A2-03 | 3/8 x 4 | C11000 | H04 | MX-5522 | Mexico | 144.00 | Rack A2 | OK |   |
| A2-04 | 3/8 x 4 | C11000 | H04 | MX-5522 | Mexico | 144.00 | Rack A2 | OK |   |
| A2-05 | 3/8 x 4 | C11000 | H04 | US-2288 | USA | 144.00 | Rack A2 | OK |   |
| A3-01 | 1/2 x 4 | C11000 | H02 | MX-5502 | Mexico | 144.00 | Rack A3 | OK |   |
| A3-02 | 1/2 x 4 | C11000 | H02 | MX-5502 | Mexico | 144.00 | Rack A3 | OK |   |
| A3-03 | 1/2 x 4 | C11000 | H02 | MX-5502 | Mexico | 144.00 | Rack A3 | OK |   |
| A3-04 | 1/2 x 4 | C11000 | H04 | US-2270 | USA | 144.00 | Rack A3 | OK |   |
| B1-01 | 1/4 x 4 | C11000 | H02 | US-2290 | USA | 144.00 | Rack B1 | OK |   |
| B1-02 | 1/4 x 4 | C11000 | H02 | MX-5536 | Mexico | 144.00 | Rack B1 | OK |   |
| B1-03 | 1/4 x 4 | C11000 | H02 | MX-5536 | Mexico | 144.00 | Rack B1 | OK |   |
| B1-04 | 1/4 x 4 | C11000 | H04 | MX-5509 | Mexico | 144.00 | Rack B1 | OK |   |
| B2-01 | 1/4 x 2 | C11000 | H02 | US-2293 | USA | 144.00 | Rack B2 | OK |   |
| B2-02 | 1/4 x 2 | C11000 | H02 | US-2293 | USA | 144.00 | Rack B2 | OK |   |
| B2-03 | 1/4 x 2 | C11000 | H02 | MX-5541 | Mexico | 144.00 | Rack B2 | OK |   |
| B2-04 | 1/4 x 2 | C11000 | H02 | MX-5541 | Mexico | 144.00 | Rack B2 | OK |   |
| B2-05 | 1/4 x 2 | C11000 | H02 | MX-5541 | Mexico | 144.00 | Rack B2 | OK |   |
| B2-06 | 1/4 x 2 | C11000 | H02 | MX-5541 | Mexico | 144.00 | Rack B2 | OK |   |
| B2-07 | 1/4 x 2 | C11000 | H02 | MX-5541 | Mexico | 144.00 | Rack B2 | OK |   |
| B3-01 | 1/4 x 3 | C11000 | H02 | MX-5529 | Mexico | 144.00 | Rack B3 | OK |   |
| B3-02 | 1/4 x 3 | C11000 | H02 | MX-5529 | Mexico | 144.00 | Rack B3 | OK |   |
| B3-03 | 1/4 x 3 | C11000 | H02 | MX-5529 | Mexico | 144.00 | Rack B3 | OK |   |
| B3-04 | 1/4 x 3 | C11000 | H02 | MX-5529 | Mexico | 144.00 | Rack B3 | OK |   |
| C1-01 | 3/8 x 4 | 6101 | T61 | AL-0917 | USA | 144.00 | Rack C1 | OK |   |
| C1-02 | 3/8 x 4 | 6101 | T61 | AL-0917 | USA | 144.00 | Rack C1 | OK |   |
| C1-03 | 3/8 x 4 | 6101 | T61 | AL-0917 | USA | 144.00 | Rack C1 | OK |   |
| R-11 | 3/8 x 4 | C11000 | H02 | US-2296 | USA | 30.25 | Remnant tree | OK | Saw-cut both ends |
| R-12 | 3/8 x 4 | C11000 | H04 | US-2288 | USA | 45.00 | Remnant tree | OK | Saw-cut both ends |
| R-14 | 3/8 x 4 | C11000 | H02 | MX-5538 | Mexico | 31.50 | Remnant tree | OK | Saw-cut both ends |
| R-15 | 3/8 x 4 | C11000 | H02 | MX-5530 | Mexico | 13.75 | Remnant tree | OK | Saw-cut both ends |
| R-17 | 1/4 x 4 | C11000 | H02 | US-2290 | USA | 31.00 | Remnant tree | OK | Saw-cut both ends |
| R-18 | 1/4 x 4 | C11000 | H02 | MX-5536 | Mexico | 19.50 | Remnant tree | OK | Saw-cut both ends |
| R-20 | 1/4 x 2 | C11000 | H02 | MX-5541 | Mexico | 71.00 | Remnant tree | OK | Saw-cut both ends |
| R-21 | 1/4 x 2 | C11000 | H02 | US-2293 | USA | 38.50 | Remnant tree | OK | Saw-cut both ends |
| R-23 | 1/4 x 3 | C11000 | H02 | MX-5529 | Mexico | 52.25 | Remnant tree | OK | Saw-cut both ends |
| R-24 | 1/2 x 4 | C11000 | H02 | MX-5502 | Mexico | 66.00 | Remnant tree | OK | Saw-cut both ends |

## ECN\_26-003\_CB-2405.eml

[Open the file](inputs/ECN_26-003_CB-2405.eml) · email, 1 KB

```
From: Gregory White <gregory.white@colfaxswitchgear.example>
To: Victoria Gibson <victoria.gibson@colfaxswitchgear.example>, Bobby Novak <bobby.novak@colfaxswitchgear.example>
Cc: Heather Fields <heather.fields@colfaxswitchgear.example>
Date: Tue, 13 Jan 2026 16:22:08 -0700
Subject: ECN 26-003  CB-2405 rev B to rev C

Victoria, Bobby,

ECN 26-003 is approved. The vault is backed up, so the rev C print will not post until next week. Build from rev B plus this note.

ECN:        26-003
Print:      CB-2405, rev B to rev C, both dash numbers
Reason:     Breaker supplier changed the line terminal from 1/2 to 5/8 hardware
Change:     Leg A pad, 4X 9/16 THRU becomes 4X 11/16 THRU
No change:  Leg A hole spacing and edge distances, all of leg B, sense tap
Effective:  J-4490 and everything after. No stock on hand to rework.

Thanks for being patient with the vault.

Gregory White
Bus Engineering, Raton
```

## RE\_3-8x4\_copper\_delivery.eml

[Open the file](inputs/RE_3-8x4_copper_delivery.eml) · email, 1 KB

```
From: Denise Dean <denise.dean@colfaxswitchgear.example>
To: Victoria Gibson <victoria.gibson@colfaxswitchgear.example>
Cc: Bobby Novak <bobby.novak@colfaxswitchgear.example>, Donna Garrett <donna.garrett@colfaxswitchgear.example>
Date: Wed, 14 Jan 2026 14:05:41 -0700
Subject: RE: 3/8 x 4 copper delivery

Hi Victoria,

Here is where we are on 3/8 x 4:

PO 61877, 6 bars C11000 H02, 3/8 x 4 x 12 ft, Mexican melt. On the truck out of El Paso, dock appointment Thursday 1/22 at 7:00 am. I asked for sooner and there is nothing sooner.
PO 61902, 4 bars C11000 H02, 3/8 x 4 x 12 ft, US melt. Mill is quoting the week of 2/9.

Pueblo and Lubbock both checked their racks for me this morning. Neither has any 3/8 x 4 to send. Nothing is open on the other bar sizes.

Donna's count from today is in the shared folder. She walked every rack herself, so you can trust it. The two bars on QA hold stay put until the mill rep has been out, and he has not given us a date.

Denise Dean
Materials, Raton

> From: Victoria Gibson
> Sent: Wednesday, January 14, 2026 9:12 AM
> Denise, what is the story on 3/8 x 4? We have a Saturday shift to feed.
```

## Test\_Bend\_Log.xlsx

[Open the file](inputs/Test_Bend_Log.xlsx) · Excel workbook, 7 KB

**Sheet: Test bends**

| BUS BRAKE - TEST BEND LOG |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Coupon 4 in. or 2 in. wide as noted. Flat mic'd before, both legs after, outside face to end. Inches. |   |   |   |   |   |   |   |   |   |   |
| Date | By | Punch nose | Die | Bar | Lot | Angle (deg) | Flat before | Leg 1 outside | Leg 2 outside | Note |
| 2025-10-14 | E. Fowler | BT-12 | V2.0 | 1/4 x 4 | MX-5517 | 90 | 10 | 4.194 | 6.195 |   |
| 2025-10-14 | E. Fowler | BT-14 | V3.0 | 3/8 x 4 | US-2281 | 90 | 12 | 5.101 | 7.494 |   |
| 2025-11-04 | B. Boudreaux | BT-14 | V3.0 | 3/8 x 4 | MX-5530 | 89.5 | 12 | 5.098 | 7.496 |   |
| 2025-11-04 | B. Boudreaux | BT-12 | V2.0 | 1/4 x 2 | MX-5519 | 90 | 8 | 3.403 | 4.988 |   |
| 2025-11-20 | E. Fowler | BT-14 | V3.0 | 3/8 x 4 | MX-5530 | 90 | 12 | 5.094 | 7.494 | Light orange peel on outside |
| 2025-12-09 | E. Fowler | BT-12 | V2.0 | 1/4 x 4 | US-2290 | 90.5 | 10 | 4.193 | 6.197 |   |
| 2025-12-11 | G. White |   |   |   |   |   |   |   |   | BT-12 and BT-14 pulled. BT-21 and BT-22 installed, nose radius now matches print (R = bar thk). |
| 2025-12-11 | E. Fowler | BT-22 | V3.0 | 3/8 x 4 | US-2296 | 90 | 12 | 6.334 | 6.326 |   |
| 2025-12-11 | E. Fowler | BT-22 | V3.0 | 3/8 x 4 | US-2296 | 90 | 10.002 | 5.331 | 5.331 |   |
| 2025-12-11 | E. Fowler | BT-21 | V2.0 | 1/4 x 4 | US-2290 | 90 | 10 | 5.221 | 5.219 |   |
| 2025-12-11 | E. Fowler | BT-21 | V2.0 | 1/4 x 2 | MX-5541 | 86.5 | 8.001 | 4.244 | 4.235 | Overbent, angle no good, redo |
| 2025-12-11 | E. Fowler | BT-21 | V2.0 | 1/4 x 2 | MX-5541 | 90 | 8 | 3.421 | 5.017 |   |
| 2025-12-18 | B. Boudreaux | BT-22 | V3.0 | 3/8 x 4 | MX-5538 | 90 | 12.001 | 5.128 | 7.539 |   |
| 2025-12-18 | B. Boudreaux | BT-21 | V2.0 | 1/4 x 4 | MX-5536 | 90.5 | 10 | 4.221 | 6.222 |   |
| 2026-01-06 | B. Boudreaux | BT-22 | V3.0 | 3/8 x 4 | MX-5538 | 90 | 12 | 5.733 | 6.933 |   |
| 2026-01-06 | B. Boudreaux | BT-21 | V2.0 | 1/4 x 2 | MX-5541 | 90 | 8.002 | 4.223 | 4.217 |   |
| 2026-01-13 | E. Fowler | BT-22 | V3.0 | 3/8 x 4 | MX-5538 | 89.5 | 10 | 4.331 | 6.333 |   |
| 2026-01-13 | E. Fowler | BT-21 | V2.0 | 1/4 x 4 | US-2290 | 90 | 10 | 4.223 | 6.221 |   |

## Tool\_Crib\_Bus\_Punch.csv

[Open the file](inputs/Tool_Crib_Bus_Punch.csv) · CSV table, 1 KB

| station\_tool | punch\_size\_in | decimal | shape | die\_for\_1/4\_bar | die\_for\_3/8\_bar | on\_hand | condition | note |
|---|---|---|---|---|---|---|---|---|
| P-05 | 5/16 | .3125 | Round | Y | N | 2 | Good | 1/4 bar only |
| P-07 | 7/16 | .4375 | Round | Y | Y | 3 | Good |   |
| P-09 | 9/16 | .5625 | Round | Y | Y | 4 | 2 sharp / 2 need grind |   |
| P-11 | 11/16 | .6875 | Round | Y | Y | 2 | Good |   |
| P-13 | 13/16 | .8125 | Round | Y | Y | 1 | Good |   |
| P-15 | 7/16 x 3/4 |   | Obround | Y | Y | 1 | Good |   |
| P-16 | 9/16 x 1 |   | Obround | Y | Y | 1 | Chipped | Do not use, reorder placed 1/8 |
| P-20 | 1 1/4 | 1.250 | Round | Y | N | 1 | Good |   |
