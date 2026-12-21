# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2617\_Check\_Comments\_60pct.pdf

[Open the file](inputs/2617_Check_Comments_60pct.pdf) · PDF, 563 KB

```
--- page 1 of 4 ---
SK-1 removals    CHECK COMMENTS    H. SHAW, P.E.    10/09/26    PAGE 1 OF 4
1
Trough between TS-1 and EP comes out too.
Show it removed, add it to note 2, and take it
off the new work plan.

--- page 2 of 4 ---
SK-1 new work    CHECK COMMENTS    H. SHAW, P.E.    10/09/26    PAGE 2 OF 4
2
ATS-2 is 36" wide, not 30". Hold the west edge.
SBP-1 stays where it is. Fix the dims.
3
Show the pad under ATS-2: 3" past the enclosure
at front and both sides, tight to the wall.
4
Move LSP-B to the east wall, centerline 6'-0"
north of the south wall. Re-route F3. Dimension it.
5
Show the 3'-0" clear space at SBP-1.
6
Pump room is B-16, not B-18.

--- page 3 of 4 ---
SK-2    CHECK COMMENTS    H. SHAW, P.E.    10/09/26    PAGE 3 OF 4
7
CB-14, not CB-12.
8
ATS-2 is 400A, not 260A.
9
F7 ground is #4, not #6.
10
Name these GCB-1 (100A)
and GCB-2 (400A).
11
Add engine start circuits C1 (ATS-1 to EG-1)
and C2 (ATS-2 to EG-1). Dashed. 2#12, 3/4"C each.
12
Add ckt 4, 100A/3P spare,
and spaces 5 and 6.

--- page 4 of 4 ---
SK-3    CHECK COMMENTS    H. SHAW, P.E.    10/09/26    PAGE 4 OF 4
13
C1 and C2 are 2#12, not #14.
14
Pad is 4" high, not 6".
15
Delete detail 4. The trough is coming out.
```

## 2617\_Design\_Data.xlsx

[Open the file](inputs/2617_Design_Data.xlsx) · Excel workbook, 12 KB

**Sheet: Feeders**

| FEEDER SCHEDULE DATA |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Loomis Hall, Rm B-14   Project 2617   H. Shaw   10/09/26 |   |   |   |   |   |   |
| All conductors copper, THWN-2, sized at 75 C. Conduit EMT indoors, RMC in the areaway. |   |   |   |   |   |   |
| Tag | From | To | Overcurrent device | Conductors | Conduit | Remarks |
| F1 | MSB, CB-14 | ATS-1 (normal) | 100A/3P | 4#3 + #8G | 1-1/4" | New CB in existing space |
| F2 | EG-1, GCB-1 | ATS-1 (emergency) | 100A/3P | 4#3 + #8G | 1-1/4" | Existing CB |
| F3 | ATS-1 | LSP-B | - | 4#3 + #8G | 1-1/4" | Protected by CB-14 or GCB-1 |
| F4 | MSB, CB-16 | ATS-2 (normal) | 400A/3P | 2 sets (4#3/0 + #3G) | 2" each | New CB in existing space |
| F5 | EG-1, GCB-2 | ATS-2 (emergency) | 400A/3P | 2 sets (4#3/0 + #3G) | 2" each | Existing CB |
| F6 | ATS-2 | SDP-1 | - | 2 sets (4#3/0 + #3G) | 2" each | Protected by CB-16 or GCB-2 |
| F7 | SDP-1, ckt 1 | SBP-1 | 225A/3P | 4#4/0 + #4G | 2-1/2" |   |
| F8 | SDP-1, ckt 2 | SBP-2 (existing) | 100A/3P | 4#3 + #8G | 1-1/4" | Up to Rm 203, 2nd floor |
| F9 | SDP-1, ckt 3 | BP-1 controller (existing) | 60A/3P | 3#8 + #10G | 3/4" | To Pump Rm B-16 |
| C1 | ATS-1 | EG-1 control panel | - | 2#12 | 3/4" | Engine start |
| C2 | ATS-2 | EG-1 control panel | - | 2#12 | 3/4" | Engine start |

**Sheet: Equipment**

| EQUIPMENT SCHEDULE DATA |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Loomis Hall, Rm B-14   Project 2617   H. Shaw   10/09/26 |   |   |   |   |   |   |   |   |   |
| Dimensions in inches. |   |   |   |   |   |   |   |   |   |
| Mark | Description | Rating | Mounting | W | D | H | Short circuit rating | Weight, lb | New / existing |
| ATS-1 | Automatic transfer switch, life safety | 100A, 3P, solid neutral, 208Y/120V | Wall, NEMA 1 | 24 | 12 | 48 | 42 kA | 210 | New |
| ATS-2 | Automatic transfer switch, optional standby | 400A, 3P, solid neutral, 208Y/120V | Floor, on pad, NEMA 1 | 36 | 20 | 78 | 42 kA | 560 | New |
| SDP-1 | Standby distribution panelboard | 400A bus, 400A MCB, 208Y/120V, 3PH, 4W | Wall, NEMA 1 | 36 | 12 | 72 | 42 kA | 480 | New |
| SBP-1 | Lab standby panelboard | 225A bus, 225A MCB, 42 ckt, 208Y/120V, 3PH, 4W | Surface, NEMA 1 | 20 | 5.75 | 62 | 42 kA | 190 | New |
| LSP-B | Life safety panelboard | 100A bus, 100A MCB, 30 ckt, 208Y/120V, 3PH, 4W | Surface, NEMA 1 | 20 | 5.75 | 50 | 42 kA | 150 | New |
| MSB | Main switchboard | 2000A, 208Y/120V, 3PH, 4W | Floor | 120 | 36 | 90 | 65 kA |   | Existing |
| EG-1 | Diesel generator, south areaway | 150 kW / 187.5 kVA, 208Y/120V, 3PH, 4W | Outdoor enclosure |   |   |   |   |   | Existing |
| SBP-2 | Standby panelboard, Rm 203 | 100A MLO, 208Y/120V, 3PH, 4W | Surface |   |   |   |   |   | Existing |
| BP-1 | Domestic booster pump, Pump Rm B-16 | 10 HP, 208V, 3PH, 30.8A FLC | - |   |   |   |   |   | Existing |

**Sheet: SDP-1**

| PANEL SDP-1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Loomis Hall, Rm B-14   Project 2617   H. Shaw   10/09/26 |   |   |   |   |   |
| 208Y/120V, 3PH, 4W. 400A bus, 400A MCB, 42 kA. Wall mounted, Rm B-14. Fed from ATS-2 by F6. Each position is 3-pole. |   |   |   |   |   |
| Ckt | Load | CB (A/P) | Connected VA, total for the load | Feeder | Remarks |
| 1 | Panel SBP-1 | 225/3 | From SBP-1 totals | F7 |   |
| 2 | Panel SBP-2 (existing), Rm 203 | 100/3 | 18270 | F8 | By phase: A 6,120   B 5,840   C 6,310 |
| 3 | Booster pump BP-1, 10 HP | 60/3 | 11088 | F9 | 30.8A FLC, equal on three phases |
| 4 | Spare | 100/3 | 0 |   |   |
| 5 | Space | - | 0 |   |   |
| 6 | Space | - | 0 |   |   |

**Sheet: SBP-1**

| PANEL SBP-1 |   |   |   |
|---|---|---|---|
| Loomis Hall, Rm B-14   Project 2617   H. Shaw   10/09/26 |   |   |   |
| 208Y/120V, 3PH, 4W. 225A bus, 225A MCB, 42 circuits, 42 kA. Surface, Rm B-14. Fed from SDP-1 ckt 1 by F7. |   |   |   |
| Ckt | Load | CB (A/P) | Connected VA, total for the load |
| 1,3 | ULT freezer FRZ-1, Rm 204 | 20/2 | 1660 |
| 2,4 | ULT freezer FRZ-2, Rm 204 | 20/2 | 1660 |
| 5,7 | ULT freezer FRZ-3, Rm 206 | 20/2 | 1660 |
| 6,8 | ULT freezer FRZ-4, Rm 206 | 20/2 | 1660 |
| 9,11 | ULT freezer FRZ-5, Rm 310 | 20/2 | 1840 |
| 10,12 | ULT freezer FRZ-6, Rm 310 | 20/2 | 1840 |
| 13,15,17 | Cold room CR-1 cond. unit | 30/3 | 5400 |
| 14,16,18 | Cold room CR-2 cond. unit | 30/3 | 5400 |
| 19 | CR-1 evaporator &amp; controls | 20/1 | 650 |
| 20 | CR-2 evaporator &amp; controls | 20/1 | 650 |
| 21 | Incubator, Rm 208 | 20/1 | 1150 |
| 22 | Incubator, Rm 312 | 20/1 | 1150 |
| 23 | Refrigerators, Rm 205 | 20/1 | 980 |
| 24 | Refrigerators, Rm 311 | 20/1 | 980 |
| 25 | BMS panel DDC-1 | 20/1 | 500 |
| 26 | BMS panel DDC-2 | 20/1 | 500 |
| 27,29,31 | Sump pump SP-1, 2 HP | 20/3 | 2700 |
| 28,30,32 | Sump pump SP-2, 2 HP | 20/3 | 2700 |
| 33 | Telecom rack, Rm 101A | 20/1 | 1440 |
| 34 | Security head end, Rm 101A | 20/1 | 1200 |
| 35 | O2 monitor, LN2 fill station | 20/1 | 300 |
| 36 | Receptacles, Rm B-14 | 20/1 | 540 |
| 37 | Fume hood alarms | 20/1 | 360 |
| 38 | Spare | 20/1 | 0 |
| 39 | Spare | 20/1 | 0 |
| 40 | Spare | 20/1 | 0 |
| 41 | Space | - | 0 |
| 42 | Space | - | 0 |

**Sheet: LSP-B**

| PANEL LSP-B |   |   |   |
|---|---|---|---|
| Loomis Hall, Rm B-14   Project 2617   H. Shaw   10/09/26 |   |   |   |
| 208Y/120V, 3PH, 4W. 100A bus, 100A MCB, 30 circuits, 42 kA. Surface, Rm B-14. Fed from ATS-1 by F3. |   |   |   |
| Ckt | Load | CB (A/P) | Connected VA, total for the load |
| 1 | Egress ltg, basement corr | 20/1 | 860 |
| 2 | Egress ltg, 1st fl corr | 20/1 | 940 |
| 3 | Egress ltg, Stair A | 20/1 | 720 |
| 4 | Egress ltg, Stair B | 20/1 | 720 |
| 5 | Egress ltg, 2nd fl corr | 20/1 | 980 |
| 6 | Egress ltg, 3rd fl corr | 20/1 | 980 |
| 7 | Exit signs, bsmt thru 2nd | 20/1 | 210 |
| 8 | Exit signs, 3rd &amp; 4th | 20/1 | 190 |
| 9 | Egress ltg, 4th fl corr | 20/1 | 910 |
| 10 | Fire alarm control panel (red CB, lock-on) | 20/1 | 1200 |
| 11 | Rm B-14 egress ltg | 20/1 | 180 |
| 12 | FA annunciator, main lobby (lock-on) | 20/1 | 300 |
| 13 | EG-1 battery charger | 20/1 | 900 |
| 14 | Egress ltg, Lecture Hall 118 | 20/1 | 1150 |
| 15 | Exterior egress ltg | 20/1 | 540 |
| 16 | FA NAC booster, 2nd fl (lock-on) | 20/1 | 800 |
| 17 | FA NAC booster, 4th fl (lock-on) | 20/1 | 800 |
| 18 | Egress ltg, 2nd fl labs | 20/1 | 640 |
| 19 | Egress ltg, 3rd fl labs | 20/1 | 640 |
| 20 | Egress ltg, 4th fl labs | 20/1 | 640 |
| 21 | Spare | 20/1 | 0 |
| 22 | Spare | 20/1 | 0 |
| 23 | Spare | 20/1 | 0 |
| 24 | Spare | 20/1 | 0 |
| 25 | Spare | 20/1 | 0 |
| 26 | Spare | 20/1 | 0 |
| 27 | Space | - | 0 |
| 28 | Space | - | 0 |
| 29 | Space | - | 0 |
| 30 | Space | - | 0 |

## 2617\_Sheet\_List\_and\_Cover\_Copy.docx

[Open the file](inputs/2617_Sheet_List_and_Cover_Copy.docx) · Word document, 38 KB

Corlear Hale Engineers, PLLC  
118 Water Street, 9th Floor, New York, NY 10005

#### Loomis Hall, Room B-14: sheet list and cover sheet copy

Gansevoort University project 2617. Prepared by Helen Shaw, P.E., October 9, 2026.

##### 1. Title block text

| **Field**     | **Text**                                                  |
|---------------|-----------------------------------------------------------|
| Project title | EMERGENCY AND STANDBY POWER / TRANSFER SWITCH REPLACEMENT |
| Building      | LOOMIS HALL, ROOM B-14                                    |
| Address       | 72 LISPENARD SQUARE, NEW YORK, NY 10013                   |
| Project no.   | 2617                                                      |
| Issue no. 1   | 10/16/26, ISSUED FOR ENG'R CHECK                          |
| Sheet status  | FOR ENGINEER'S CHECK / NOT FOR CONSTRUCTION               |

##### 2. Sheet list

| **Sheet** | **Title**                              | **Scale**    | **Made from**             |
|-----------|----------------------------------------|--------------|---------------------------|
| E-001     | COVER SHEET, GENERAL NOTES AND SYMBOLS | None         | New. Copy in section 3    |
| E-101     | ROOM B-14 PLAN, REMOVALS               | 3/4" = 1'-0" | SK-1                      |
| E-102     | ROOM B-14 PLAN, NEW WORK               | 3/4" = 1'-0" | SK-1                      |
| E-301     | ONE-LINE DIAGRAM                       | NTS          | SK-2                      |
| E-401     | PANEL SCHEDULES SDP-1, SBP-1, LSP-B    | None         | New. Design data workbook |
| E-402     | FEEDER AND EQUIPMENT SCHEDULES         | None         | New. Design data workbook |
| E-501     | DETAILS                                | NTS          | SK-3                      |

The SK numbers end with this issue. Every reference on every sheet goes to a number in this list. On SK-2, the blanks in notes 4 and 5 are E-401 and E-402. Where SK-1, SK-2 or SK-3 sent the reader to SK-2 for feeder or ground sizes, send them to the feeder schedule on E-402.

##### 3. Cover sheet, E-001

The cover carries the project title, building and address, the drawing index, the scope and general notes below, a symbol legend and an abbreviation list. Make the legend and the abbreviation list from what is used in the set, and leave out what is not.

**Scope of work**

Replace transfer switch TS-1 and panel EP with two transfer switches and three panelboards, so that life safety loads and optional standby loads are on separate systems. Generator EG-1, switchboard MSB, panel SBP-2 and booster pump BP-1 remain.

**General notes**

1.  All work shall conform to the New York City Electrical Code and the New York City Building Code, current editions.

2.  Visit the site and verify existing conditions and dimensions before ordering equipment or starting work.

3.  Keep TS-1 and EP in service until ATS-1, ATS-2, SDP-1, SBP-1 and LSP-B are installed, tested and accepted.

4.  Schedule each shutdown in writing with University Facilities & Construction at least 10 working days ahead.

5.  Provide a fire watch and temporary power for life safety loads during each changeover.

6.  All conductors shall be copper with THWN-2 insulation. Conduit shall be EMT indoors and rigid metal conduit in the areaway.

7.  Run life safety wiring (F1, F2, F3 and LSP-B branch circuits) in raceways and boxes separate from all other wiring.

8.  Provide an equipment grounding conductor in every raceway. Do not use the raceway as the only ground path.

9.  Seal every penetration of a fire-rated wall or floor with a listed firestop system matching the rating.

10. Label equipment with engraved nameplates giving its mark, voltage, source and feeder tag. Life safety nameplates shall be red with white letters.

11. Provide typed circuit directories in SBP-1 and LSP-B that match sheet E-401 as built.

12. Test both transfer switches under load with EG-1 running, with the Engineer present.

## GU\_CAD-E-04\_Electrical\_Sets.pdf

[Open the file](inputs/GU_CAD-E-04_Electrical_Sets.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CAD-E-04 rev 6
Page 1
Gansevoort University Facilities & Construction
CAD Standard, Electrical Drawing Sets
Document CAD-E-04, revision 6, effective March 2, 2026. Owner: CAD and Records Office.
1. Sheets and files
Sheet size is 24 x 36 inches, landscape. Every sheet, including the cover, uses the title block in
GU_TB_24x36.dxf (block GU-TB-2436), unscaled.
One DXF file per sheet, AutoCAD 2013 format or later, with one layout named for the sheet. The title block goes in
the layout at 1:1. The drawing is in model space, at full size for plans, and is shown through a viewport at the
sheet scale. Schedules and notes may be drawn in the layout.
File name: project number, hyphen, sheet number. Example: 2209-E-101.dxf. The bound set is a single PDF at
full size, in sheet order, one bookmark per sheet, named for the project and issue date. Example:
2209_Electrical_2026-02-13.pdf.
2. Title block fields
Field
Entry
PROJ1, PROJ2, BLDG, ADDR, PROJNO
From the project record. The same on every sheet.
TITLE1 to TITLE3
Sheet title, capitals, as in the drawing index.
SCALE
The plan scale, NTS, or NONE for sheets of notes and schedules.
DATE
Date of the current issue, MM/DD/YY.
DRAWN
Initials of the drafter who prepared the issued sheet.
CHECKED
Leave blank. The checker initials it.
CADFILE
File name of the sheet, with extension.
SHEETNO, SHEETOF
Sheet number, and its place in the set, as in 3 OF 9.
ISS1 to ISS6
Number, date and description of each issue. First issue on the top line.
STATUS1, STATUS2
Issue status. Required on every sheet until the set is sealed.
The engineer's seal box stays empty.
3. Text and dimensions
Text is Arial, capitals. Plotted height is 1/8 inch for notes, labels and dimensions, 3/16 inch for note headings and
1/4 inch for drawing titles. Nothing on the drawing plots smaller than 3/32 inch. Title block text is fixed by the
block. Dimensions are in feet and inches with tick marks.
4. Layers and plotting
All sheets plot in black. Lineweights are set by layer.
Layer
Use
Weight, mm
Linetype
A-WALL, A-DOOR, A-ANNO
Room background
0.50, 0.25, 0.25
Continuous
E-EXST, E-EXST-ANNO
Equipment existing to remain
0.25
Continuous
E-RMVL-EQPM, E-RMVL-FDR,
E-RMVL-ANNO
Equipment and feeders to be removed,
and notes
0.50, 0.35, 0.25
Dashed
(notes
continuous)
E-NEWW-EQPM, E-NEWW-FDR,
E-NEWW-ANNO, E-NEWW-DIMS
New equipment and feeders, notes
and dimensions
0.50, 0.50, 0.25,
0.18
Continuous
E-NEWW-CLRS
Clear working space
0.18
Dashed

--- page 2 of 2 ---
CAD-E-04 rev 6
Page 2
Layer
Use
Weight, mm
Linetype
E-ONEL-EXST, E-ONEL-NEWW
One-line, existing and new
0.25, 0.50
Continuous
E-CTRL
Control wiring
0.25
Dashed
E-DETL, E-ANNO
Details, general notes and schedules
0.35, 0.25
Continuous
G-TTLB, G-TTLB-TEXT
Title block
0.70, 0.25
Continuous
Z-DRAFT
Draft stamps. Never on an issued
sheet.
-
-
A removals plan and a new work plan are made from one background. On the removals plan, all E-NEWW layers
are off. On the new work plan, all E-RMVL layers are off.
5. References between sheets
Sheets are cited as SHEET E-102 and details as DET 2/E-501. A reference must lead to a sheet and detail that is
in the set.
6. Panel schedules
Draw each panel as one table with odd circuits on the left and even circuits on the right. Circuits 1 and 2 are phase
A, 3 and 4 phase B, 5 and 6 phase C, and so on down the panel. For each pole show circuit number, breaker,
load and connected VA in the column of its phase. A load on two or three poles is split equally among them. A
distribution panel with 3-pole positions is drawn with one line per position and the VA of each phase.
The heading gives mark, location, voltage, bus, main, short circuit rating, mounting and source. The foot gives
connected VA on each phase, total connected kVA to one decimal, and connected amperes at 208V, three phase,
to the nearest ampere. No demand factors are applied.
7. Transmittal
Each issue goes out with a one-page transmittal in PDF on the office address. It gives the date, the project name
and number, the addressee and copies, the purpose of the issue, and a list of the sheets with number, title, issue
number and date. It lists the files sent. Anything the checker must decide or know is stated under Remarks.
```

## GU\_TB\_24x36.dxf

[Open the file](inputs/GU_TB_24x36.dxf) · CAD drawing (DXF), 42 KB

```
Drawing with 1 objects on the layers 0, Defpoints, A-WALL, A-WALL-PATT, A-DOOR, A-ANNO, E-EXST, E-EXST-ANNO, E-RMVL-EQPM, E-RMVL-FDR, E-RMVL-ANNO, E-NEWW-EQPM, E-NEWW-FDR, E-NEWW-CLRS, E-NEWW-ANNO, E-NEWW-DIMS, E-CTRL, E-DETL, E-DETL-PATT, E-ANNO, G-TTLB, G-TTLB-TEXT, G-VPRT, Z-DRAFT
Text in the drawing:
```

## SK-1\_RmB14\_Plan.dxf

[Open the file](inputs/SK-1_RmB14_Plan.dxf) · CAD drawing (DXF), 58 KB

```
Drawing with 143 objects on the layers 0, Defpoints, A-WALL, A-WALL-PATT, A-DOOR, A-ANNO, E-EXST, E-EXST-ANNO, E-RMVL-EQPM, E-RMVL-FDR, E-RMVL-ANNO, E-NEWW-EQPM, E-NEWW-FDR, E-NEWW-CLRS, E-NEWW-ANNO, E-NEWW-DIMS, E-CTRL, E-DETL, E-DETL-PATT, E-ANNO, G-TTLB, G-TTLB-TEXT, G-VPRT, Z-DRAFT
Text in the drawing:
CORRIDOR
BC-1
PUMP RM
B-16
ELECTRICAL ROOM
B-14
SOUTH AREAWAY
MSB
(E.T.R.)
3'-0" CLR WORKING SPACE
N
TS-1
EP
WIRING TROUGH
(E.T.R.)
FROM EG-1
1
2
3
4
REMOVAL NOTES
1. REMOVE TRANSFER SWITCH TS-1 AND SUPPORTS
    AFTER ATS-1 AND ATS-2 ARE ACCEPTED.
2. REMOVE PANEL EP. EXTEND BRANCH CIRCUITS TO
    LSP-B AND SBP-1. REFEED SBP-2 AND BP-1 FROM
    SDP-1. SEE SK-2.
3. REMOVE NORMAL FEEDER, MSB TO TS-1, BACK TO MSB.
    EXISTING CB IN MSB TO REMAIN AS SPARE.
4. REMOVE EMERGENCY FEEDER, EG-1 TO TS-1. CAP
    SLEEVE IN SOUTH WALL AND SEAL WATERTIGHT.
SDP-1
ATS-2
SBP-1
LSP-B
ATS-1
F1
F4
F2
FROM EG-1
F5
FROM EG-1
F3
F6
F7
F8
UP TO SBP-2
RM 203, 2ND FL
F9
TO BP-1 IN
PUMP RM B-18
NEW WORK NOTES
1. FEEDER RUNS ARE OVERHEAD AND DIAGRAMMATIC.
    FOR SIZES SEE SK-2.
2. HOLD 3'-0" CLEAR WORKING SPACE IN FRONT OF ALL
    EQUIPMENT. DASHED AREAS ARE CLEAR SPACE.
3. CONCRETE PAD AT ATS-2: SEE DET 2/SK-3.
4. GROUNDING: SEE DET 3/SK-3.
5. ENGINE START WIRING ATS-1, ATS-2 TO EG-1:
    SEE DET 1/SK-3.
ROOM B-14 PLAN
SCALE: 3/4" = 1'-0"
SK-1   60% DRAFT   09/25/26   E. WHEELER
LOOMIS HALL RM B-14   PROJ 2617
```

## SK-2\_OneLine.dxf

[Open the file](inputs/SK-2_OneLine.dxf) · CAD drawing (DXF), 45 KB

```
Drawing with 178 objects on the layers 0, Defpoints, A-WALL, A-WALL-PATT, A-DOOR, A-ANNO, E-EXST, E-EXST-ANNO, E-RMVL-EQPM, E-RMVL-FDR, E-RMVL-ANNO, E-NEWW-EQPM, E-NEWW-FDR, E-NEWW-CLRS, E-NEWW-ANNO, E-NEWW-DIMS, E-CTRL, E-DETL, E-DETL-PATT, E-ANNO, G-TTLB, G-TTLB-TEXT, G-VPRT, Z-DRAFT, E-ONEL-EXST, E-ONEL-NEWW
Text in the drawing:
MSB (E.T.R.)
2000A, 208Y/120V, 3PH, 4W, 65 kA
ELEC RM B-14
EXISTING UTILITY SERVICE
2000A/3P
CB-12
100A/3P (NEW)
CB-16
400A/3P (NEW)
OTHER EXIST.
FEEDERS
EG-1 (E.T.R.)
150 kW / 187.5 kVA
208Y/120V, 3PH, 4W
SOUTH AREAWAY
G
100A/3P
400A/3P
F1
4#3 + #8G
1-1/4"C
F4
2 SETS (4#3/0 + #3G), 2"C EACH
F2
4#3 + #8G, 1-1/4"C
F5
2 SETS (4#3/0 + #3G)
2"C EACH
N
E
ATS-1
100A, 3P, SOLID NEUTRAL
42 kA
LIFE SAFETY
SEE DET 1/SK-3
N
E
ATS-2
260A, 3P, SOLID NEUTRAL
42 kA
OPTIONAL STANDBY
SEE DET 1/SK-3
F3
4#3 + #8G
1-1/4"C
LSP-B
100A BUS, 30 CKT
208Y/120V, 3PH, 4W
100A MCB
F6
2 SETS (4#3/0 + #3G)
2"C EACH
SDP-1
400A, 208Y/120V
3PH, 4W, 42 kA
400A MCB
225A/3P
1
100A/3P
2
60A/3P
3
F7
4#4/0 + #6G
2-1/2"C
F8
4#3 + #8G
1-1/4"C
F9
3#8 + #10G
3/4"C
SBP-1
225A MCB, 42 CKT
SBP-2 (E.T.R.)
100A MLO, RM 203
10
BP-1 (E.T.R.)
10 HP BOOSTER PUMP
PUMP RM B-16
NOTES
1. LIGHT LINE IS EXISTING TO REMAIN (E.T.R.). HEAVY LINE IS NEW.
2. FOR EQUIPMENT LOCATIONS SEE SK-1.
3. FOR GROUNDING SEE DET 3/SK-3.
4. FOR PANEL SCHEDULES SEE SHEET ______.
5. FOR FEEDER AND EQUIPMENT SCHEDULES SEE SHEET ______.
ONE-LINE DIAGRAM
SCALE: NTS
SK-2   60% DRAFT   09/25/26   E. WHEELER   LOOMIS HALL RM B-14   PROJ 2617
```

## SK-3\_Details.dxf

[Open the file](inputs/SK-3_Details.dxf) · CAD drawing (DXF), 45 KB

```
Drawing with 152 objects on the layers 0, Defpoints, A-WALL, A-WALL-PATT, A-DOOR, A-ANNO, E-EXST, E-EXST-ANNO, E-RMVL-EQPM, E-RMVL-FDR, E-RMVL-ANNO, E-NEWW-EQPM, E-NEWW-FDR, E-NEWW-CLRS, E-NEWW-ANNO, E-NEWW-DIMS, E-CTRL, E-DETL, E-DETL-PATT, E-ANNO, G-TTLB, G-TTLB-TEXT, G-VPRT, Z-DRAFT
Text in the drawing:
ATS-1 CONTROLLER
ENGINE START CONTACT
(CLOSES TO START)
14
15
ATS-2 CONTROLLER
ENGINE START CONTACT
(CLOSES TO START)
14
15
EG-1 CONTROL PANEL
(E.T.R.)
REMOTE START
1
2
C1:  2#14, 3/4"C
C2:  2#14, 3/4"C
EITHER SWITCH STARTS EG-1. FIELD WIRING SHOWN DASHED.
1
ENGINE START WIRING
SCALE: NTS
ATS-2
ENCLOSURE
3/8" DIA x 3" ADHESIVE
ANCHOR, TYP OF 4
3/4" CHAMFER, TYP
#4 @ 12" E.W.
#4 DOWEL @ 18"
EPOXY 3" INTO SLAB
EXISTING SLAB ON GRADE
6"
3"
3"
2
EQUIPMENT PAD AT ATS-2
SCALE: NTS
MSB (E.T.R.)
SERVICE EQUIPMENT
ATS-1 OR ATS-2
3P, SOLID NEUTRAL
EG-1 (E.T.R.)

NEUTRAL
EGC
NEUTRAL
EGC
MAIN BONDING
JUMPER (E.T.R.)
EXISTING GROUNDING ELECTRODE SYSTEM
NO NEUTRAL-TO-
GROUND BOND
AT GENERATOR
GND BUS
NEUT BAR
GENERATOR IS NOT A SEPARATELY DERIVED SYSTEM. NEUTRAL IS BONDED AT THE SERVICE ONLY.
SEE SK-2 FOR FEEDER AND GROUND SIZES.
3
SYSTEM GROUNDING DIAGRAM
SCALE: NTS
6" x 6" WIRING TROUGH
1-5/8" STRUT BRACKET @ 48"
4
WIRING TROUGH SUPPORT
SCALE: NTS
SK-3   60% DRAFT   09/25/26   E. WHEELER   LOOMIS HALL RM B-14   PROJ 2617
```
