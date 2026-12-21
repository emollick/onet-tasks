# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RB-F-114\_DFM\_Review\_Log\_WS-200\_RevA.xlsx

[Open the file](output/RB-F-114_DFM_Review_Log_WS-200_RevA.xlsx) · Excel workbook, 13 KB

**Sheet: DFM Log**

| ROUGEBEND METAL PRODUCTS, INC. |   |   |   |   |   |   |   |   | Form RB-F-114 Rev D |
|---|---|---|---|---|---|---|---|---|---|
| DFM Review Log |   |   |   |   |   |   |   |   |   |
| Customer |   | Larkline Kiosks, Inc., Ferndale, Michigan |   |   |   | Reviewed by | Arjun Flores, Manufacturing Engineering |   |   |
| Assembly / set |   | WS-200 Check-In Station, Wall-Mount |   |   |   | Review date | 06/16/2026 |   |   |
| Drawing revision |   | Rev A, 06/05/2026 (WS-200 to WS-205) |   |   |   | Quantity | First run 150 (August 2026), then about 600 a year |   |   |
| Files reviewed |   | WS-200\_Drawing\_Set\_RevA.pdf, WS-200\_BOM\_Rev-A.xlsx |   |   |   | Review result | Quote after A items settled |   |   |
| Priority: A = must be settled before we quote or cut. B = change recommended, for cost or quality. C = minor, or for information. |   |   |   |   |   |   |   |   |   |
| Number each item. Put the same number in a circle on the marked-up print. One problem per row. |   |   |   |   |   |   |   |   |   |
| Item | Drawing | Sheet / zone | Type | Priority | What we found | Guide section | Recommended change | Customer reply | Status |
| 1 | WS-200 to WS-205 | 1 to 6 / A2 | Tolerance | A | The title block asks for ±.010, ±.005 and ±0.5° on every dimension. Across bends we hold ±.030 and ±1°. Example: 13.875 on WS-201 would have to hold ±.005 across two bends. | 8 | On all six prints, replace the .XX, .XXX and angle lines with: CUT EDGE OR HOLE TO ANOTHER, SAME FLAT FACE ±.005. HOLE OR EDGE TO ONE BEND ±.015. ACROSS BENDS, OUTSIDE TO OUTSIDE ±.030. ANGLES ±1°. With the changes in this log, nothing needs to be tighter. |   | Open |
| 2 | WS-201, 202, 203, 205 | 2, 3, 4, 6 / A2 | Finish | A | "White" does not tell us which powder to run. No RAL number or powder code, gloss or texture is given. | 7.2 | Larkline to choose. We stock two whites: RAL 9016 fine texture or RAL 9003 smooth gloss. We suggest 9016 fine texture because it hides the ground corner welds better. Finish block: POWDER COAT, RAL 9016, FINE TEXTURE. |   | Open |
| 3 | WS-201, 202, 205 | 2 / B2, 3 / B2, 6 / A4 | Finish | A | Note 1 says to coat all surfaces after the hardware is in. As written, we would coat the threads, and the nuts and screws would not go on. | 7.3 | Add to note 1 on each print: MASK ALL STUD AND NUT THREADS. WS-201: 3 studs, 4 nuts. WS-202: 4 studs. WS-205: 2 studs. |   | Open |
| 4 | WS-201, 202, 203, 205 | 2, 3, 4, 6 / A2 | Material | C | Material says CRS and gauge, but no grade. | 2, 9 | Add the grade: CRS, ASTM A1008 CS TYPE B. This is what we stock and what we will quote. |   | Open |
| 5 | WS-200, BOM | 1 / A4, BOM item 6 | BOM | A | BOM item 6 (FH-832-8) says 4 per station. The prints call for 6: 2 on WS-201 and 4 on WS-202. | 9 | With item 10 accepted: BOM item 6 becomes qty 2, WS-201 only. Add a new line: STUD, CD WELD, #8-32 X .500, STEEL, QTY 4, SUPPLIED BY ROUGEBEND, WS-202. If the FH studs stay on WS-202, item 6 becomes qty 6. |   | Open |
| 6 | WS-200 | 1 / B2 | Missing info | B | Question: there is 120 VAC inside, and the only ground point is on WS-201. Powder coat insulates the joints, so the cover, tray, shelf and power supply bracket may not be grounded. | 7.3 | Larkline to decide: does your electrical safety review need these parts bonded? For the cover we suggest one #10-32 x .500 CD stud inside the front face, 2.00 from the left edge and 3.00 up from the bottom (seen from the front), threads masked, with a Ø.50 bare spot. Add a second ground lead and … |   | Open |
| 7 | WS-201 | 2 / D4, C4 | Fit | A | The pan will not fit inside the cover. Cover inside is 13.880 x 17.880 (14.00 x 18.00 less two .060 walls). The pan is 13.875 x 17.875, so the gap is .005 total. Four coated surfaces use up .010 to .016 before any bend tolerance. | 7.1, 8 | Change WS-201, not WS-202: 13.875 to 13.80 and 17.875 to 17.80. With both parts at their ±.030 limits and the heaviest coating, .004 total clearance is left.<br>To keep the holes lined up: .938 to .90 (2 places), 1.938 to 1.90, 1.50 to 1.46, 2.50 to 2.46, 9.00 to 8.96. The 12.00 x 16.00 wall holes … |   | Open |
| 8 | WS-201, WS-204 | 2 / B4, 5 / B3 | Fit | A | The two power supply bracket studs are 5.00 apart. The holes in WS-204 are 4.75 apart. The bracket will not go on. |   | Change WS-201 from 5.00 to 4.75, centered. Leave WS-204 at 4.75, which keeps more metal at the ends of the bracket. |   | Open |
| 9 | WS-201 | 2 / B4 | Finish | A | The ground stud has no masking shown. With powder under the ring terminal, the ground connection is not reliable. | 7.3 | Add at the FH-1032-8 callout: MASK THREADS AND Ø.50 BARE SPOT AROUND STUD, THIS SIDE. |   | Open |
| 10 | WS-202, WS-200 | 3 / C3, 1 / A4 | Hardware | A | Four flush-head studs are pressed through the front show face. The head outlines show through powder coat, which conflicts with note 2 (no marks visible at 3 ft). | 5.2 | Change the callout to: 4X #8-32 X .500 CD WELD STUD, FAR SIDE (INSIDE). Keep the 11.00 x 4.50 locations.<br>WS-200 note 2 becomes: ITEM 6 IS PRESSED INTO WS-201, AND CD STUDS ARE WELDED TO WS-202, AT THE FABRICATOR. |   | Open |
| 11 | WS-202 | 3 / C2 | Bend | A | The front row of vent slots is too close to the bend. The slot edge is .138 from the outside face (.200 less half of .125). Our minimum is .215. The slots would pull out of shape on a show face. | 3.1, 3.2 | Change .200 to .300 and .600 to .700, top and bottom sides. The slot edge is then .238 from the face and the rows stay .400 apart. |   | Open |
| 12 | WS-202 | 3 / D3 | Weld | A | "Weld 4 corners" does not give the weld type, length or grinding. | 6.2 | Change to: 4X CORNER SEAM, TIG FUSE, FULL LENGTH, GRIND OUTSIDE FLUSH. FRONT CORNERS CLOSED AND SMOOTH. NO RAISED BEAD INSIDE WITHIN 1.25 OF REAR EDGE. The last part keeps the pan flanges clear. |   | Open |
| 13 | WS-202 | 3 / C2, B4 | Fit | B | Clearance holes are tight after coating. Ø.177 closes to about .169 for a .164 screw that must reach a nut on another bent part. Ø.204 closes to about .196 for two .190 studs. | 7.1, 8 | Change the 4X Ø.177 side holes and the 2X Ø.204 shelf holes to Ø.219. The screw heads, and the shelf flange, still cover them. |   | Open |
| 14 | WS-203 | 4 / D1 | Bend | A | The top lip is .19. Our minimum flange in 16 ga is .300, so the brake cannot form it on standard tooling. | 3.1 | Change .19 to .40, the same as the bottom ledge. It still clears the inside of the cover. If the tablet needs a shorter lip, .30 is the minimum. |   | Open |
| 15 | WS-203 | 4 / A2 | Missing info | A | The finish block is blank. The BOM says powder coat, white. | 9 | Fill in the finish block with the same powder as item 2, and add the note POWDER COAT ALL SURFACES. No masking is needed. |   | Open |
| 16 | WS-203 | 4 / C4 | Fit | A | The 4X Ø.177 holes may not go over the cover studs. The 11.00 spacing runs across four bends, so it can be off by .030. After coating, a .164 stud has only about .005 of play. | 7.1, 8 | Change the 4X Ø.177 holes to Ø.219. Keep 11.00 x 4.50. We will check that this also clears the weld collar on our stock CD stud before you release Rev B. |   | Open |
| 17 | WS-203, BOM | 4 / D1, BOM item 18 | Fit | B | The foam tape is not squeezed. The space behind the tablet is .060 (.47 less .060 tray less .35 tablet), the same as the tape. The .47 offset can vary by .030, so a tablet could be loose. | 8 | Change .47 to .50 and BOM item 18 to tape .125 thick. The space is then .060 to .120, so the tape is always squeezed. Larkline to confirm the .125 tape. |   | Open |
| 18 | WS-204, BOM | 5 / A2, BOM item 4 | Material | A | 6061-T6 cracks when bent at a small radius. We stock it for flat parts only. | 2, 3.5 | Change the print and BOM item 4 to ALUM 5052-H32, .063. We stock it. If it must stay 6061-T6, the inside radius has to be .19 or more and we order a tool. |   | Open |
| 19 | WS-204 | 5 / B2 | Bend | A | The inside radius of .03 is sharper than our standard tool. | 3.1, 3.4 | Change R.03 to R.062, our standard for .063 5052-H32. |   | Open |
| 20 | WS-204 | 5 / D3 | Bend | A | The rear pair of Ø.177 holes is too close to the bend. The hole edge is .122 from the outside face. The minimum for .063 5052-H32 is .220. The screw heads would also hit the rear flange. | 3.1, 3.2 | Change .21 to .33. The hole edge is then .242 from the face. Keep the 2.90 spacing. The front holes are then .27 from the front edge, which is fine, and the power supply still fits on the 3.50 top. |   | Open |
| 21 | WS-205 | 6 / A2 | Material | A | The gauge and thickness do not agree. 14 ga is .075, and .060 is 16 ga. The BOM and the R.078 bend both point to 14 ga. | 2 | Change to: CRS, 14 GA (.075). Keep 14 ga and R.078. If you meant .060, tell us, because the bends change too. |   | Open |
| 22 | WS-205 | 6 / C3 | Missing info | A | The card reader holes are not located front to back. We have the 1.50 spacing but no dimension from an edge. | 9 | Add 1.00 from the rear outside face to the rear pair of holes. That is how it is drawn, and it leaves .50 behind the reader for the cable. Larkline to confirm 1.00. |   | Open |
| 23 | WS-205 | 6 / C4 | Fit | B | The 4X Ø.150 holes close to about .142 after coating. A #6 screw is .138, which leaves almost nothing for hole spacing. | 7.1 | Change the 4X Ø.150 holes to Ø.170. |   | Open |
| 24 | WS-205 | 6 / B3 | Missing info | C | Question: which faces of the shelf are show faces? The print does not say. The two flush-head studs will show a faint outline on the front of the rear flange, under the shelf. | 5.2, 9 | Larkline to decide. We suggest: SHOW FACES: TOP, FRONT LIP AND ENDS, with the studs left as drawn. If the rear flange is also a show face, change to 2X #10-32 X .500 CD studs and take 2 off BOM item 11. |   | Open |

**Sheet: Print Checklist**

| Print checklist |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Enter Y, N or NA for each drawing. Give the log item number for every N. |   |   |   |   |   |   |   |
| Check | Dwg 1 | Dwg 2 | Dwg 3 | Dwg 4 | Dwg 5 | Dwg 6 | Log items |
| Drawing number | WS-200 | WS-201 | WS-202 | WS-203 | WS-204 | WS-205 |   |
| Part number, revision and date | Y | Y | Y | Y | Y | Y |   |
| Material, grade or alloy, and thickness agree | NA | N | N | N | Y | N | 4, 21. WS-204 print and BOM agree, but see 18 |
| Finish stated, with color code, gloss and texture | NA | N | N | N | Y | N | 2, 15 |
| Every feature sized and located | Y | Y | Y | Y | Y | N | 22 |
| Flanges at or above minimum | NA | Y | Y | N | Y | Y | 14 |
| Holes and slots clear of bends | NA | Y | N | Y | N | Y | 11, 20 |
| Bend radius suits the material | NA | Y | Y | Y | N | Y | 18, 19 |
| Bend and corner relief shown or left to us | NA | Y | Y | Y | NA | NA |   |
| Hardware part number, quantity and side | Y | Y | Y | NA | NA | Y |   |
| Hardware suits sheet, edge distance and face | NA | Y | N | NA | NA | N | 10, 24 |
| Weld callouts complete | NA | Y | N | NA | NA | NA | 12 |
| Masking shown for threads and ground points | NA | N | N | NA | NA | N | 3, 9 |
| Show faces marked | Y | NA | Y | NA | NA | N | 24 |
| Tolerances can be held in normal production | N | N | N | N | N | N | 1 |
| Mating parts line up and fit after coating | N | N | N | N | N | N | 7, 8, 13, 16, 17, 23 |
| Quantities and materials agree with parts list | N | N | N | Y | Y | N | 5, 21 |

## WS-200\_Drawing\_Set\_RevA\_DFM\_Markup.pdf

[Open the file](output/WS-200_Drawing_Set_RevA_DFM_Markup.pdf) · PDF, 113 KB

```
--- page 1 of 6 ---
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES:
   .XX     ±.010
   .XXX   ±.005
   ANGLES   ±0.5°
REMOVE ALL BURRS AND SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
FINISH
SEE DETAILS
MATERIAL
SEE PARTS LIST
DATE
06/05/2026
CHECKED
A. JOHNSON
DRAWN
K. FISHER
LARKLINE KIOSKS, INC.
FERNDALE, MICHIGAN
TITLE
CHECK-IN STATION, WALL-MOUNT
SIZE
B
DWG NO.
WS-200
REV
A
SCALE
1:4
SHEET
1 OF 6
CAD FILE
WS-200
REV
DESCRIPTION
DATE
A
FIRST RELEASE FOR SUPPLIER REVIEW
06/05/2026
1
2
3
4
5
6
EXPLODED VIEW, NOT TO SCALE
CARD READER
(BY LARKLINE)
14.00
18.00
12.00
16.00
WALL FASTENER PATTERN (4 PL), SHOWN HIDDEN
6.00
4.00
3.50
WALL
4X ITEM 9,
2 PER SIDE
NOTES:
1. PARTS LIST: SEE WS-200_BOM_REV-A.XLSX. FIND NUMBERS MATCH BALLOONS.
2. ITEM 6 IS PRESSED INTO WS-201 AND WS-202 AT THE FABRICATOR. SEE DETAILS.
3. ASSEMBLY SEQUENCE: MOUNT WS-201 TO WALL, ATTACH WS-204 WITH POWER SUPPLY,
    MOUNT TABLET AND WS-203 TO WS-202, SLIDE WS-202 OVER WS-201, INSTALL 4 SIDE SCREWS.
4. INDOOR USE. MOUNT ABOVE COUNTER OR CASEWORK.
5. WS-202 OUTSIDE FACES ARE THE SHOW SURFACES.
RED = ROUGEBEND DFM REVIEW OF REV A. CIRCLED NUMBERS MATCH THE ITEMS IN LOG RB-F-114.
1
1
CHANGE TOLERANCES, ALL SHEETS, TO:
CUT EDGE OR HOLE TO ANOTHER,
   SAME FLAT FACE  ±.005
HOLE OR EDGE TO ONE BEND  ±.015
ACROSS BENDS, OUTSIDE TO OUTSIDE  ±.030
ANGLES  ±1°
10
10
NOTE 2: ITEM 6 IS PRESSED INTO WS-201, AND CD STUDS
ARE WELDED TO WS-202, AT THE FABRICATOR.
5
5
BOM ITEM 6 (FH-832-8) SAYS 4, PRINTS SHOW 6.
With item 10: item 6 becomes QTY 2, WS-201 only.
Add a BOM line: STUD, CD WELD, #8-32 X .500, QTY 4, WS-202.
6
QUESTION: BOND THE COVER?
120 VAC inside. Powder coat
insulates the joints, and only
WS-201 has a ground point.
If yes, see the log for a stud
size and location.

--- page 2 of 6 ---
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES:
   .XX     ±.010
   .XXX   ±.005
   ANGLES   ±0.5°
REMOVE ALL BURRS AND SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
FINISH
POWDER COAT, WHITE
MATERIAL
CRS, 16 GA (.060)
DATE
06/05/2026
CHECKED
A. JOHNSON
DRAWN
K. FISHER
LARKLINE KIOSKS, INC.
FERNDALE, MICHIGAN
TITLE
BACK PAN
SIZE
B
DWG NO.
WS-201
REV
A
SCALE
1:3
SHEET
2 OF 6
CAD FILE
WS-201
REV
DESCRIPTION
DATE
A
FIRST RELEASE FOR SUPPLIER REVIEW
06/05/2026
13.875
12.00
17.875
16.00
2.50
1.50
5.00
.938
.938
9.00
4X Ø.312 THRU
Ø1.375 THRU
(1 IN CONDUIT)
2X FH-832-8
STUD, THIS
SIDE
FH-1032-8 STUD,
THIS SIDE. GROUND.
1.25
.625
14.00
1.938
4X S-832-1 NUT, 2 PER SIDE,
NUT INSIDE. BOTH SIDES SAME.
TYPICAL FLANGE SECTION  SCALE 1:1
R.062 TYP
1.25
NOTES:
1. FINISH AFTER HARDWARE INSTALLATION. POWDER COAT ALL SURFACES.
2. FLANGES 90° ON 4 SIDES. OPEN CORNERS ARE ACCEPTABLE.
3. CORNER RELIEF PER FABRICATOR STANDARD.
4. MATES WITH WS-202, WHICH SLIDES OVER THE FLANGES.
RED = ROUGEBEND DFM REVIEW OF REV A. CIRCLED NUMBERS MATCH THE ITEMS IN LOG RB-F-114.
1
1
CHANGE TOLERANCES, ALL SHEETS, TO:
CUT EDGE OR HOLE TO ANOTHER,
   SAME FLAT FACE  ±.005
HOLE OR EDGE TO ONE BEND  ±.015
ACROSS BENDS, OUTSIDE TO OUTSIDE  ±.030
ANGLES  ±1°
13.80
7
17.80
7
.90
.90
1.46
2.46
8.96
1.90
7
THE PAN WILL NOT FIT IN THE COVER AFTER COATING.
Cover inside is 13.880 x 17.880. Four coats take up to .016.
13.875 TO 13.80.  17.875 TO 17.80.
To keep the holes lined up:
.938 TO .90 (2 PL).  1.938 TO 1.90.
1.50 TO 1.46.  2.50 TO 2.46.  9.00 TO 8.96.
12.00 x 16.00 and 14.00 DO NOT CHANGE. Leave WS-202 as is.
4.75
8
8
5.00 TO 4.75, CENTERED. MATCHES THE HOLES IN WS-204.
9
ADD: MASK THREADS AND
Ø.50 BARE SPOT AROUND
STUD, THIS SIDE.
3
ADD: MASK ALL STUD AND NUT THREADS
(3 studs, 4 nuts)
2
FINISH BLOCK: POWDER COAT, RAL 9016, FINE TEXTURE
Larkline to choose: RAL 9016 fine texture (our suggestion)
or RAL 9003 smooth gloss. We stock both.
4
MATERIAL BLOCK: CRS, ASTM A1008 CS TYPE B, 16 GA (.060)
Adds the grade.
4
2

--- page 3 of 6 ---
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES:
   .XX     ±.010
   .XXX   ±.005
   ANGLES   ±0.5°
REMOVE ALL BURRS AND SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
FINISH
POWDER COAT, WHITE
MATERIAL
CRS, 16 GA (.060)
DATE
06/05/2026
CHECKED
A. JOHNSON
DRAWN
K. FISHER
LARKLINE KIOSKS, INC.
FERNDALE, MICHIGAN
TITLE
FRONT COVER
SIZE
B
DWG NO.
WS-202
REV
A
SCALE
1:4
SHEET
3 OF 6
CAD FILE
WS-202
REV
DESCRIPTION
DATE
A
FIRST RELEASE FOR SUPPLIER REVIEW
06/05/2026
8.75
5.625
11.00
4.50
12.25
18.00
14.00
4.00
6.75
5.25
Ø.75 THRU
2X Ø.204 THRU
4X FH-832-8 STUD,
FAR SIDE (INSIDE)
4X R.125
2.25 TYP
2.50
10X SLOT .125 X 1.50,
TOP AND BOTTOM SIDES
(20X TOTAL)
4.00
.625
14.00
2.00
4X Ø.177 THRU, 2 PER SIDE
WELD 4 CORNERS
.200
.600
R.062 TYP
FRONT FACE
SECTION THRU VENTS, TOP SIDE (BOTTOM SAME)  SCALE 2:1
NOTES:
1. FINISH AFTER HARDWARE INSTALLATION. POWDER COAT ALL SURFACES.
2. ALL OUTSIDE FACES ARE SHOW SURFACES. NO MARKS VISIBLE AT 3 FT.
3. SIDES 90° ON 4 SIDES, OPEN AT REAR.
4. WINDOW IS SIZED TO TABLET DISPLAY. DO NOT CHANGE.
RED = ROUGEBEND DFM REVIEW OF REV A. CIRCLED NUMBERS MATCH THE ITEMS IN LOG RB-F-114.
1
1
CHANGE TOLERANCES, ALL SHEETS, TO:
CUT EDGE OR HOLE TO ANOTHER,
   SAME FLAT FACE  ±.005
HOLE OR EDGE TO ONE BEND  ±.015
ACROSS BENDS, OUTSIDE TO OUTSIDE  ±.030
ANGLES  ±1°
10
4X #8-32 X .500
CD WELD STUD, FAR
SIDE (INSIDE).
FH head outlines
show through coating.
Keep 11.00 x 4.50.
.300
.700
11
FIRST SLOT ROW IS TOO CLOSE TO THE BEND.
Slot edge is .138 from the face, minimum .215.
.200 TO .300.  .600 TO .700.
TOP AND BOTTOM SIDES.
12
4X CORNER SEAM, TIG FUSE, FULL LENGTH,
GRIND OUTSIDE FLUSH. FRONT CORNERS CLOSED
AND SMOOTH. NO RAISED BEAD INSIDE WITHIN
1.25 OF REAR EDGE.
Ø.219
13
Ø.219 13
3
ADD: MASK ALL 4 STUD
THREADS
2
FINISH BLOCK: POWDER COAT, RAL 9016, FINE TEXTURE
Larkline to choose: RAL 9016 fine texture (our suggestion)
or RAL 9003 smooth gloss. We stock both.
4
MATERIAL BLOCK: CRS, ASTM A1008 CS TYPE B, 16 GA (.060)
Adds the grade.
13
4X Ø.177 TO Ø.219.  2X Ø.204 TO Ø.219.
Coating closes the holes by up to .008, so the
screws and shelf studs are too tight as drawn.
4
2

--- page 4 of 6 ---
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES:
   .XX     ±.010
   .XXX   ±.005
   ANGLES   ±0.5°
REMOVE ALL BURRS AND SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
FINISH
MATERIAL
CRS, 16 GA (.060)
DATE
06/05/2026
CHECKED
A. JOHNSON
DRAWN
K. FISHER
LARKLINE KIOSKS, INC.
FERNDALE, MICHIGAN
TITLE
TABLET TRAY
SIZE
B
DWG NO.
WS-203
REV
A
SCALE
1:2
SHEET
4 OF 6
CAD FILE
WS-203
REV
DESCRIPTION
DATE
A
FIRST RELEASE FOR SUPPLIER REVIEW
06/05/2026
11.70
11.00
6.00
5.50
4.50
7.02
Ø1.00 THRU
4X Ø.177 THRU
8X RELIEF .08 X .15
6.00
10.00
SECTION A-A (FRONT IS DOWN)  SCALE 1:2
A
A
B
B
6.90
SECTION B-B
SCALE 1:2
TOP
FRONT
.19
TOP LIP  SCALE 2:1
.40
BOTTOM LEDGE  SCALE 2:1
R.062 TYP
.47
LEFT SIDE (RIGHT SIDE OPP)  SCALE 2:1
NOTES:
1. TRAY HOLDS TABLET AGAINST INSIDE OF WS-202 WITH FOAM TAPE (ITEM 18) ON WEB.
2. TOP LIP KEEPS TABLET FROM LIFTING OUT. BOTTOM LEDGE CARRIES TABLET WEIGHT.
3. ALL BENDS 90°.
RED = ROUGEBEND DFM REVIEW OF REV A. CIRCLED NUMBERS MATCH THE ITEMS IN LOG RB-F-114.
1
1
CHANGE TOLERANCES, ALL SHEETS, TO:
CUT EDGE OR HOLE TO ANOTHER,
   SAME FLAT FACE  ±.005
HOLE OR EDGE TO ONE BEND  ±.015
ACROSS BENDS, OUTSIDE TO OUTSIDE  ±.030
ANGLES  ±1°
.40
14
UNDER MINIMUM FLANGE (.300).
.19 TO .40, AS BOTTOM LEDGE.
.50
17
.47 TO .50, AND FOAM TAPE (BOM
ITEM 18) TO .125 THICK.
As drawn, the .060 tape is not squeezed
and the tablet could be loose.
Larkline to confirm the tape.
Ø.219
16
4X Ø.177 TO Ø.219.
Spacing crosses four bends and
coating closes the holes.
POWDER COAT
15
2
4
15
FINISH BLOCK IS BLANK. FILL IT IN TO MATCH ITEM 2.
ADD NOTE 4: POWDER COAT ALL SURFACES.
The BOM says powder coat, white. No masking needed.
2
FINISH BLOCK: POWDER COAT, RAL 9016, FINE TEXTURE
Larkline to choose: RAL 9016 fine texture (our suggestion)
or RAL 9003 smooth gloss. We stock both.
4
MATERIAL BLOCK: CRS, ASTM A1008 CS TYPE B, 16 GA (.060)
Adds the grade.

--- page 5 of 6 ---
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES:
   .XX     ±.010
   .XXX   ±.005
   ANGLES   ±0.5°
REMOVE ALL BURRS AND SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
FINISH
NONE
MATERIAL
ALUM 6061-T6, .063
DATE
06/05/2026
CHECKED
A. JOHNSON
DRAWN
K. FISHER
LARKLINE KIOSKS, INC.
FERNDALE, MICHIGAN
TITLE
POWER SUPPLY BRACKET
SIZE
B
DWG NO.
WS-204
REV
A
SCALE
1:1
SHEET
5 OF 6
CAD FILE
WS-204
REV
DESCRIPTION
DATE
A
FIRST RELEASE FOR SUPPLIER REVIEW
06/05/2026
5.50
3.25
3.50
.21
2.90
4X Ø.177 THRU
(PWR SUPPLY, M4)
TOP VIEW
4.75
.625
2X Ø.190 THRU
3.50
1.25
R.03
SIDE VIEW
REAR (MOUNTS TO WS-201)
NOTES:
1. MOUNTS TO 2X FH-832-8 STUDS ON WS-201 WITH ITEM 8.
2. POWER SUPPLY (ITEM 15) SITS ON TOP FACE, SCREWS FROM BELOW.
3. NO FINISH REQUIRED. LIGHT HANDLING MARKS ACCEPTABLE.
RED = ROUGEBEND DFM REVIEW OF REV A. CIRCLED NUMBERS MATCH THE ITEMS IN LOG RB-F-114.
1
1
CHANGE TOLERANCES, ALL SHEETS, TO:
CUT EDGE OR HOLE TO ANOTHER,
   SAME FLAT FACE  ±.005
HOLE OR EDGE TO ONE BEND  ±.015
ACROSS BENDS, OUTSIDE TO OUTSIDE  ±.030
ANGLES  ±1°
.33
20
REAR HOLES ARE TOO CLOSE TO THE BEND.
.21 TO .33. KEEP 2.90.
Hole edge is .122 from the face,
minimum .220.
R.062
19
R.03 TO R.062.
Our standard tool for
.063 5052-H32.
5052-H32
18
18
MATERIAL BLOCK: ALUM 5052-H32, .063. CHANGE BOM ITEM 4 TOO.
6061-T6 cracks at this bend, and we stock it for flat parts only.
8
4.75 IS OK. DO NOT CHANGE. WS-201 CHANGES TO MATCH.

--- page 6 of 6 ---
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES:
   .XX     ±.010
   .XXX   ±.005
   ANGLES   ±0.5°
REMOVE ALL BURRS AND SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
FINISH
POWDER COAT, WHITE
MATERIAL
CRS, 14 GA (.060)
DATE
06/05/2026
CHECKED
A. JOHNSON
DRAWN
K. FISHER
LARKLINE KIOSKS, INC.
FERNDALE, MICHIGAN
TITLE
CARD READER SHELF
SIZE
B
DWG NO.
WS-205
REV
A
SCALE
1:1
SHEET
6 OF 6
CAD FILE
WS-205
REV
DESCRIPTION
DATE
A
FIRST RELEASE FOR SUPPLIER REVIEW
06/05/2026
5.50
2.00
3.50
1.50
4X Ø.150 THRU
(CARD READER)
TOP VIEW
FRONT EDGE
4.00
.75
2X FH-1032-8 STUD,
FAR SIDE
3.50
1.50
.50
R.078 TYP
SIDE VIEW
NOTES:
1. FINISH AFTER HARDWARE INSTALLATION. POWDER COAT ALL SURFACES.
2. MOUNTS THRU 2X Ø.204 HOLES IN WS-202 WITH ITEM 10. STUDS POINT INTO THE CABINET.
3. CARD READER (ITEM 16) SITS ON TOP FACE, SCREWS FROM BELOW.
RED = ROUGEBEND DFM REVIEW OF REV A. CIRCLED NUMBERS MATCH THE ITEMS IN LOG RB-F-114.
1
1
CHANGE TOLERANCES, ALL SHEETS, TO:
CUT EDGE OR HOLE TO ANOTHER,
   SAME FLAT FACE  ±.005
HOLE OR EDGE TO ONE BEND  ±.015
ACROSS BENDS, OUTSIDE TO OUTSIDE  ±.030
ANGLES  ±1°
1.00
22
ADD THIS DIMENSION.
Card reader holes are not
located front to back.
1.00 is how it is drawn.
Larkline to confirm.
Ø.170
23
23
4X Ø.150 TO Ø.170.
Coating closes the holes
to about .142 for a .138 screw.
24
QUESTION: SHOW FACES?
Which shelf faces show? Stud
heads will show on this flange.
3
NOTE 1, ADD: MASK BOTH STUD THREADS.
3
4
MATERIAL BLOCK, ADD GRADE: ASTM A1008 CS TYPE B.
2
FINISH BLOCK: POWDER COAT, RAL 9016, FINE TEXTURE
Larkline to choose: RAL 9016 fine texture (our suggestion)
or RAL 9003 smooth gloss. We stock both.
(.075)
21
4
21
14 GA IS .075, NOT .060. CHANGE TO: CRS, 14 GA (.075). KEEP 14 GA AND R.078.
2
```
