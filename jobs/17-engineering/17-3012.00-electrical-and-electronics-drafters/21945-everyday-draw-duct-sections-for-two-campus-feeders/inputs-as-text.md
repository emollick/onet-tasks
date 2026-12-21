# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS-16-05\_Underground\_drafting\_standard.pdf

[Open the file](inputs/CS-16-05_Underground_drafting_standard.pdf) · PDF, 59 KB

```
--- page 1 of 3 ---
EPU CAD STANDARD CS-16-05
Underground electrical construction drawings
Rev 4, June 2023
Page 1
CS-16-05 Underground electrical construction drawings
Utilities CAD, Facilities Management, Elysian Pacific University. Applies to every drawing issued to the High Voltage
Shop for duct, manhole and cable work above 600 V.
1. Sheets and files
•
ANSI D, 34 x 22 in., on border EPU-D. Draw in model space at plotted size (1 unit = 1 in. on paper) or full size on a
layout with viewports. Either is accepted. Dimensions always read true size.
•
Issue one DXF (AutoCAD 2018 or earlier) holding all sheets, or one DXF per sheet, and one PDF plotted at full size
in black and white with all sheets in order.
•
Text is upper case. Minimum height on the plot is 0.10 in. View titles are 0.20 in.
•
Sheet 1 carries the route strip, the duct sections, the legend, the duct assignment schedule and the standard
notes. Sheet 2 carries the manhole developed view, the pulling schedule, the tag text and the order of work.
2. Duct sections
•
Cut every section looking away from the source, toward the load. Letter the sections A, B, C from the source.
•
Number the ducts left to right, top row first, in that view. A wall seen from the load-end manhole, facing back
toward the source, shows the same ducts in mirror image (Figure 1).
•
Scale 1-1/2 in. = 1 ft 0 in. Draw ducts, cables and envelope to scale. A break line is allowed in the cover above the
bank.
•
Show the bank as it will be when the work is finished. What comes out is stated in the schedule, not drawn.
•
On each section give the duct number and circuit at every duct, the envelope width and height, duct spacing,
cover and surface. Under the title give the run number, the two ends, the viewing direction and the length.
1
2
3
4
5
6
7
8
9
Source-end wall,
facing away from source
3
2
1
6
5
4
9
8
7
Load-end wall,
facing back to source
Source MH
Load MH
Section is cut looking this way
Figure 1. Duct numbering, three wide by three high
3. Symbols
Condition
Draw
Existing cable, in service
Cable outline, thin line, no fill
New cable
Cable outline, heavy line, solid fill
Abandoned cable
Cable outline, thin line, with an X through it, marked ABAND
Spare duct
Empty duct circle, marked SPARE
Blocked duct
Empty duct circle with one diagonal line, marked BLOCKED
Fiber optic innerduct
Four small circles inside the duct, no fill
Bank ground conductor
Small solid dot with leader

--- page 2 of 3 ---
EPU CAD STANDARD CS-16-05
Underground electrical construction drawings
Rev 4, June 2023
Page 2
4. Layers
Layer
Holds
Color
Lineweight, mm
E-UG-DUCT-EXST
Existing ducts and windows
8
0.18
E-UG-DUCT-NEWW
New ducts
3
0.35
E-UG-CONC
Duct bank envelope, manhole walls
7
0.50
E-UG-CABL-EXST
Existing cable in service
4
0.25
E-UG-CABL-NEWW
New cable and splices
1
0.70
E-UG-CABL-ABND
Abandoned cable
9
0.18
E-UG-GRND
Ground conductor and ground bar
3
0.35
E-UG-RACK
Stanchions and arms
6
0.25
E-UG-GRAD
Finish grade, trench, backfill, tape
2
0.25
E-ANNO-TEXT
Text and leaders
7
0.25
E-ANNO-DIMS
Dimensions
2
0.18
E-ANNO-SCHD
Schedules and notes
7
0.25
G-ANNO-TTLB
Border and title block
7
0.50
5. Manhole developed view
•
Draw the four walls side by side in one strip, in the order north, east, south, west, each as seen from inside the
manhole facing that wall. Scale 1/2 in. = 1 ft 0 in. Mark the compass corner at every joint.
•
Show duct windows with every duct numbered, stanchions, arm levels with height above floor, the ground bar,
and each cable from its window along its arm to the window where it leaves. Label each cable with its circuit.
Show the finished condition.
•
Draw splices as a heavy rectangle to length. Dimension splice centers and stanchions from a marked corner.
•
One line per circuit is enough. The three phases are not drawn separately.
6. Schedules
Duct assignment schedule. One row for every duct in every section. Columns: section, duct, circuit, cable, condition
when finished, work. The work column reads NONE, INSTALL, REMOVE AND REPLACE, or INSTALL PULL ROPE.
Pulling schedule. One row per pull, numbered in the order of work. Columns: pull, feeder, from, to, duct number in
each section, cable, duct length, cut length per conductor, reel at, winch at, maximum tension, duct fill. Below the
table, give the total footage of each cable type.
Cut length per conductor is the duct length plus these allowances. The ground conductor is cut to the same length.
Where
Allowance
Switchgear or transformer termination
25 ft
Manhole passed through without a splice
20 ft
Splice manhole, for each cable end
15 ft
Duct fill is the total cross-section of all conductors in the duct, ground included, over the inside area of the duct, to
the nearest whole percent. Use 5.00 in. inside diameter for every 5-in. duct regardless of material.
7. Standard new duct bank
•
Ducts: 5-in. PVC type DB-120, 5.563 in. outside diameter, at 7-1/2 in. centers both ways, on spacers every 5 ft.
•
Concrete: 3,000 psi, at least 3 in. outside every duct. Round the overall envelope width and height up to the next
1/2 in. Red dye in the top surface.

--- page 3 of 3 ---
EPU CAD STANDARD CS-16-05
Underground electrical construction drawings
Rev 4, June 2023
Page 3
•
Cover: 36 in. from finish grade to top of envelope, 48 in. under vehicle traffic.
•
Trench: vertical sides, same width as the envelope, concrete placed against undisturbed soil. Give the trench
depth from finish grade to the underside of the envelope.
•
Ground: one #4/0 bare stranded copper, continuous, on the centerline of the bank, 1-1/2 in. below the top of
the envelope.
•
Warning tape: 6 in. wide, red, 12 in. below finish grade, on the centerline.
•
Backfill: clean native soil in 8-in. lifts, compacted to 90 percent.
•
Fall: 3 in. in 100 ft minimum, toward the manhole.
8. Cable tags
One tag on each phase conductor in every manhole, vault and switching station, and on both sides of a splice. Give
the tag text on sheet 2 in this form:
Line 1
Feeder and phase
FDR 12-03 PH A
Line 2
Source to load
SWS-2 TO MH-24
Line 3
Cable
#4/0 AWG CU 15KV EPR
Line 4
Month and year installed
Left blank on the drawing: __/____
9. Standard notes
Place on sheet 1, word for word. Project notes follow from number 8.
1
ALL SECTIONS ARE VIEWED LOOKING AWAY FROM THE SOURCE. DUCT NUMBERS APPEAR REVERSED ON THE
LOAD-END WALL.
2
TREAT EVERY CABLE AS ENERGIZED UNTIL IT HAS BEEN TESTED DEAD AND GROUNDED AT THE WORK
LOCATION.
3
MANHOLES AND VAULTS ARE PERMIT-REQUIRED CONFINED SPACES.
4
VERIFY DUCT NUMBER AND CABLE TAG AT BOTH ENDS OF EACH RUN BEFORE PULLING OR CUTTING.
5
ROD, SWAB AND MANDREL EVERY DUCT BEFORE PULLING. MANDREL IS 4-1/2 IN. FOR 5-IN. DUCT.
6
SEAL EVERY DUCT, USED OR SPARE, AT BOTH ENDS WHEN THE WORK IS COMPLETE.
7
CALL DIGALERT (811) AT LEAST TWO WORKING DAYS BEFORE EXCAVATION.
10. Title block
Fill in sheet title, sheet number, scale, date, revision and drawn-by initials. Scale reads AS NOTED where views
differ. First issue to the Shop is revision 0, ISSUED FOR CONSTRUCTION. Checked and approved boxes are left empty
for signature.
```

## Cable\_and\_duct\_register\_extract.xlsx

[Open the file](inputs/Cable_and_duct_register_extract.xlsx) · Excel workbook, 11 KB

**Sheet: Cables**

| Medium-voltage cable register, campus core |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 9 March 2026 by Utilities CAD. OD is over the jacket or sheath, per cable. |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Status | kV | From | To | Via | Make-up | Conductor | Insulation and covering | OD each, in. | Ground conductor | Year installed | Remarks |
| 12-01 | In service | 12.47 | SWS-2 | VLT-2 | MH-11, MH-12 | 3-1/C | 500 kcmil Cu | EPR 133%, PVC jkt | 1.53 | #4/0 AWG Cu green THWN-2 | 2011 | North tunnel route |
| 12-02 | In service | 12.47 | SWS-2 | VLT-4 | MH-11, MH-13 | 3-1/C | 500 kcmil Cu | EPR 133%, PVC jkt | 1.53 | #4/0 AWG Cu green THWN-2 | 2011 |   |
| 12-03 | In service | 12.47 | SWS-2 | MH-24 | MH-21, MH-22, MH-23 | 3-1/C | #4/0 AWG Cu | EPR 133%, PVC jkt | 1.27 | #2 AWG Cu green THW | 1998 | Continues as 12-03N past MH-24 |
| 12-04 | In service | 12.47 | SWS-2 | VLT-6 | MH-11, MH-14 | 3-1/C | 350 kcmil Cu | EPR 133%, PVC jkt | 1.42 | #2/0 AWG Cu green THWN-2 | 2007 |   |
| 12-05 | In service | 12.47 | SWS-2 | Hale Library | MH-21, MH-22 | 3-1/C | 350 kcmil Cu | EPR 133%, PVC jkt | 1.42 | #2/0 AWG Cu green THWN-2 | 2007 | Lateral UG-133 |
| 12-06 | In service | 12.47 | SWS-2 | VLT-7 | MH-11, MH-14, MH-15 | 3-1/C | 350 kcmil Cu | EPR 133%, PVC jkt | 1.42 | #2/0 AWG Cu green THWN-2 | 2007 |   |
| 12-07 (old) | To be removed | 12.47 | SWS-2 | VLT-9 | MH-21, MH-22, MH-23 | 1-3/C | 350 kcmil Cu | PILC, lead sheath | 2.85 | None, sheath bonded | 1968 | DI-26-014. Failed VLF 12/2025 |
| 12-07 | Planned | 12.47 | SWS-2 | VLT-9 | MH-21, MH-22, MH-23 | 3-1/C | 500 kcmil Cu | EPR 133%, PVC jkt | 1.53 | #4/0 AWG Cu green THWN-2 |   | DI-26-014. Lengths per E-UG-2607 |
| 12-08 | In service | 12.47 | SWS-1 | VLT-3 | MH-02, MH-03 | 3-1/C | #4/0 AWG Cu | XLPE 133%, PVC jkt | 1.24 | #2 AWG Cu green THW | 1994 | Watch list, 1994 XLPE |
| 12-09 | In service | 12.47 | SWS-2 | MH-31 | MH-21 | 3-1/C | #4/0 AWG Cu | EPR 133%, PVC jkt | 1.27 | #2 AWG Cu green THW | 1998 | Turns north at MH-21, UG-127 |
| 12-10 | In service | 12.47 | SWS-1 | VLT-5 | MH-02, MH-04 | 3-1/C | 500 kcmil Cu | EPR 133%, PVC jkt | 1.53 | #4/0 AWG Cu green THWN-2 | 2016 |   |
| 12-11 | Planned | 12.47 | SWS-2 | VLT-9 | MH-21, MH-22, MH-23 | 3-1/C | 500 kcmil Cu | EPR 133%, PVC jkt | 1.53 | #4/0 AWG Cu green THWN-2 |   | DI-26-014. New. Lengths per E-UG-2607 |
| 4-01 | Removed | 4.16 | Old Sub | Bldg 12 | MH-02 | 1-3/C | #2/0 AWG Cu | PILC, lead sheath | 1.95 |   | 1959 | Removed 2016 |
| 4-02 | Abandoned in place | 4.16 | SWS-2 | MH-24 | MH-21, MH-22, MH-23 | 1-3/C | #2/0 AWG Cu | PILC, lead sheath | 1.95 |   | 1961 | Isolated 2011, capped both ends |
| 4-03 | Removed | 4.16 | Old Sub | Bldg 20 | MH-11 | 1-3/C | #2/0 AWG Cu | PILC, lead sheath | 1.95 |   | 1961 | Removed 2012 |
| FO-1 | In service |   | SWS-1 | Data Center | MH-02 to MH-06 | 4-cell innerduct | 144 SM fiber | 4 x 1-1/4 in. HDPE | 1.66 |   | 2009 | OD is one cell |
| FO-2 | In service |   | SWS-2 | MH-24 | MH-21, MH-22, MH-23 | 4-cell innerduct | 144 SM fiber | 4 x 1-1/4 in. HDPE | 1.66 |   | 2009 | OD is one cell. One cell used, three empty |

**Sheet: Duct runs**

| Duct run register, MH-21 to MH-24 area |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lengths are wall to wall. What is in each duct: see the HV-12 inspection sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | From (source end) | To (load end) | Heading | Ducts wide | Ducts high | Duct size, in. | Duct type | Duct OD, in. | Centers, in. | Envelope width, in. | Envelope height, in. | Cover to top of envelope, in. | Surface | Duct length, ft | Bank ground |
| UG-117 | SWS-2 | MH-11 | North | 3 | 4 | 5 | Asbestos-cement | 5.5 | 7.5 | 27 | 34.5 | 45 | Concrete walk | 140 | None |
| UG-118 | SWS-2 | MH-21 | East | 3 | 3 | 5 | Asbestos-cement | 5.5 | 7.5 | 27 | 27 | 42 | Concrete walk | 162 | None |
| UG-119 | MH-21 | MH-22 | East | 3 | 3 | 5 | Asbestos-cement | 5.5 | 7.5 | 27 | 27 | 48 | Asphalt, service road | 318 | None |
| UG-120 | MH-22 | MH-23 | East | 2 | 3 | 5 | PVC DB-120 | 5.563 | 7.5 | 19.5 | 27 | 44 | Turf | 204 | #4/0 bare Cu, centerline, 1-1/2 in. below top |
| UG-099 | MH-23 | VLT-9 | South | 1 | 1 | 4 | Bitumen fiber | 4.5 |   |   |   | 30 | Turf | 88 | None |
| UG-121 | MH-23 | VLT-9 | South | 2 | 2 | 5 | PVC DB-120 | 5.563 | 7.5 |   |   |   | Turf | 86 | See CS-16-05 |
| UG-122 | MH-23 | MH-24 | East | 2 | 3 | 5 | PVC DB-120 | 5.563 | 7.5 | 19.5 | 27 | 44 | Turf | 231 | #4/0 bare Cu, centerline, 1-1/2 in. below top |
| UG-127 | MH-21 | MH-31 | North | 2 | 1 | 5 | Asbestos-cement | 5.5 | 7.5 | 19.5 | 12 | 40 | Planting | 185 | None |
| UG-133 | MH-22 | Hale Library | North | 1 | 2 | 4 | PVC DB-120 | 4.5 | 6 | 10.5 | 16.5 | 36 | Planting | 74 | None |

… (more columns in the original file)

**Sheet: Stock items**

| High Voltage Shop stock items used on 12.47 kV feeders |   |   |   |   |
|---|---|---|---|---|
| Exported 9 March 2026 |   |   |   |   |
| Stock no. | Description | Unit | OD, in. | Use |
| 26-0915 | Cable, 1/C 500 kcmil Cu, 15 kV, EPR 133%, Cu tape shield, PVC jacket | ft | 1.53 | Feeder phases |
| 26-0912 | Cable, 1/C 350 kcmil Cu, 15 kV, EPR 133%, Cu tape shield, PVC jacket | ft | 1.42 |   |
| 26-0908 | Cable, 1/C #4/0 AWG Cu, 15 kV, EPR 133%, Cu tape shield, PVC jacket | ft | 1.27 |   |
| 26-0440 | Wire, #4/0 AWG Cu, 600 V, green, THWN-2 | ft | 0.642 | Feeder ground |
| 26-0431 | Wire, #4/0 AWG Cu, bare, 19 strand | ft | 0.528 | Duct bank ground |
| 26-2210 | Splice, in-line cold shrink, 15 kV, 500 kcmil, 28 in. finished | ea |   | One per phase |
| 26-2304 | Termination, cold shrink, indoor, 15 kV, 500 kcmil | ea |   | One per phase per end |
| 26-3105 | Tape, arc-proof, 3 in. x 20 ft, asbestos free | roll |   | Half-lapped |
| 26-3340 | Duct plug, 5 in., expanding | ea |   |   |
| 26-3341 | Duct plug, 4 in., expanding | ea |   | UG-099 |
| 26-3360 | Pull rope, 1/2 in. polypropylene | ft |   | Spare ducts |
| 26-3402 | Cable tag, phenolic, engraved, 4 lines | ea |   | CS-16-05, section 8 |

## DI-26-014\_Feeders\_12-07\_12-11.pdf

[Open the file](inputs/DI-26-014_Feeders_12-07_12-11.pdf) · PDF, 55 KB

```
--- page 1 of 2 ---
ELYSIAN PACIFIC UNIVERSITY  |  Facilities Management, Utilities Engineering
Design Instruction DI-26-014
Project UT-2026-031   Issued 6 March 2026   A. Mensah, PE
Page 1 of 2
Replace feeder 12-07 and install feeder 12-11, SWS-2 to VLT-9
To
Utilities CAD (T. Wagner)
Project
UT-2026-031
From
Alejandra Mensah, PE
Date
6 March 2026
Copies
Tunde McDonald, High Voltage Shop; Timothy Hart, Project Manager
Drawing
E-UG-2607, two sheets
1. Scope
Feeder 12-07 is a 1968 lead cable and failed its VLF test in December. It is replaced along its whole length. Feeder
12-11 is new and gives the Keller vault a second supply. Both run from Switching Station 2 (SWS-2) through MH-21,
MH-22 and MH-23 to VLT-9. The High Voltage Shop pulls, splices and terminates. The duct bank from MH-23 to
VLT-9 (UG-121) is new and will be built by the Shop’s civil crew from the same drawing.
UG-127 to MH-31 (12-09)
UG-133 to Hale Library (12-05)
UG-122 to MH-24
UG-118  162 ft
Section A
UG-119  318 ft
Section B
UG-120  204 ft
Section C
UG-121  86 ft  NEW
Section D
SWS-2
12.47 kV
MH-21
MH-22
splices
MH-23
VLT-9
Keller Bldg
N
Route sketch, not to scale
2. Duct assignments for the new cable
Duct numbers below follow CS-16-05, section 2. Run UG-121 takes ducts 1 and 2; ducts 3 and 4 are left spare with a
pull rope in each.
Feeder
UG-118 (Sec. A)
UG-119 (Sec. B)
UG-120 (Sec. C)
UG-121 (Sec. D)
12-07
Duct 9
Duct 3
Duct 2
Duct 1
12-11
Duct 3
Duct 6
Duct 4
Duct 2
12-07 goes back into the ducts the lead cable comes out of, except on the last run, where it moves from the old
single 4-in. duct (UG-099) to the new bank. 12-11 uses ducts that are spare today. All other circuits stay where they
are. 12-03, 12-05 and 12-09 remain energized throughout.
3. Cable
Each feeder: three single conductors 500 kcmil copper, 15 kV, EPR 133%, copper tape shield, PVC jacket (stock
26-0915), and one #4/0 copper 600 V green THWN-2 ground (stock 26-0440), all in one duct. Diameters are in the
cable register.

--- page 2 of 2 ---
ELYSIAN PACIFIC UNIVERSITY  |  Facilities Management, Utilities Engineering
Design Instruction DI-26-014
Project UT-2026-031   Issued 6 March 2026   A. Mensah, PE
Page 2 of 2
4. Pulls and splices
1
Each feeder is made up of two pulls, SWS-2 to MH-22 and MH-22 to VLT-9. The cable passes through MH-21 and
MH-23 without a splice.
2
Reels stand at MH-22 for every pull. The winch is at SWS-2 for the west pulls and at VLT-9 for the east pulls.
3
Maximum pulling tension 8,000 lb with pulling eyes on the three phase conductors. Maximum sidewall pressure
500 lb/ft.
4
Splices in MH-22 only: one in-line cold-shrink splice per phase (stock 26-2210, 28 in. long finished). Splice the
ground with a compression C-tap and bond it to the manhole ground bar, together with the shield bond from
each splice.
5
Phase to phase straight through: A to A, B to B, C to C. Phase tape is black A, red B, blue C.
5. Racking in MH-22
Feeder
Wall
Arm level
Center of splices
12-07
South
B
4 ft 0 in. from west corner
12-11
South
C
8 ft 0 in. from west corner
All three phases and the ground of a feeder sit on one arm level. Existing cables on the other arms are not moved.
Fireproof the new cables in MH-22 with arc-proof tape, half-lapped, over the full exposed length on both sides of
the splice. MH-21 and MH-23 need no developed view. The Shop racks those on site.
6. Order of work
1
Build UG-121, rod it and pass a 4-1/2 in. mandrel through all four ducts.
2
Pull, splice, terminate and test 12-11. Energize 12-11 and transfer VLT-9 to it.
3
Open and ground 12-07 at SWS-2 and VLT-9 and prove it dead in MH-22 before anyone cuts it.
4
EH&S removes the arc-proof tape from the old 12-07 in MH-21, MH-22 and MH-23. The tape contains asbestos
and the sheath is lead. The Shop does not handle the cable until EH&S has released each manhole.
5
Remove the old 12-07 from SWS-2 to VLT-9. Plug UG-099 at both ends and leave it in the ground.
6
Rod and mandrel the 12-07 ducts, then pull, splice, terminate, test and energize the new 12-07.
7. Existing conditions to carry on the drawing
1
4-02 is a dead 4.16 kV cable, isolated in 2011. It stays in place. Show it as abandoned.
2
UG-118 and UG-119 are asbestos-cement duct. No cutting, chipping or coring of these ducts.
3
One duct in UG-118 and one in UG-119 are blocked. They are not being repaired under this project.
8. New duct bank UG-121
Two wide by two high, 5-in. ducts, to the standard duct bank in CS-16-05, section 7. The route is turf for its whole
length and carries no vehicles, so standard cover applies and the bank is not reinforced. Finish grade is level across
the trench.
Alejandra Mensah, PE
Senior Electrical Engineer, Utilities Engineering
a.mensah@elysianpacific.edu
```

## EPU-D\_border.dxf

[Open the file](inputs/EPU-D_border.dxf) · CAD drawing (DXF), 37 KB

```
Drawing with 55 objects on the layers 0, Defpoints, E-UG-DUCT-EXST, E-UG-DUCT-NEWW, E-UG-CONC, E-UG-CABL-EXST, E-UG-CABL-NEWW, E-UG-CABL-ABND, E-UG-GRND, E-UG-RACK, E-UG-GRAD, E-ANNO-TEXT, E-ANNO-DIMS, E-ANNO-SCHD, G-ANNO-TTLB
Text in the drawing:
ELYSIAN PACIFIC
UNIVERSITY
FACILITIES MANAGEMENT
UTILITIES ENGINEERING
LOS ANGELES, CALIFORNIA
REVISIONS
NO.
DATE
DESCRIPTION
BY
ENGINEER SEAL AND SIGNATURE
REFERENCE DRAWINGS AND DOCUMENTS
PROJECT TITLE
SHEET TITLE
PROJECT NO.
SCALE
DATE
DRAWN BY
CHECKED BY
APPROVED BY
STATUS
DRAWING NO.
SHEET
REVISION
EPU-D  34 X 22  PLOT 1:1
```

## Field\_sheets\_SWS-2\_to\_VLT-9\_Feb2026.pdf

[Open the file](inputs/Field_sheets_SWS-2_to_VLT-9_Feb2026.pdf) · PDF, 67 KB

```
--- page 1 of 6 ---
HIGH VOLTAGE SHOP
Form HV-12  Manhole and duct inspection
Sheet 1 of 6
Rev. 2019
Location
SWS-2, cable basement
Date
2/17/2026
Crew
B. Foster, A. Flores
Inside size
n/a
Water
none
Air test
OK 20.9 / 0 / 0
Draw each duct face AS YOU SEE IT standing inside and facing that wall. Write the cable tag in each duct. Do not number the ducts. CAD does that.
EAST WALL
ducts to MH-21
12-03
FO-2
empty
mandrel OK
12-05
empty
mandrel OK
12-09
4-02
lead, dead
blocked
71 ft
12-07
lead
left as seen
right as seen
Remarks
One bank only on this wall, 3 wide x 3 high, 5 in. asbestos-cement.
Rod stops at 71 ft in the blocked duct. Tried twice. Feels like a crushed joint.
4-02 cut and capped in basement, red DEAD tag dated 2011.
All live cables tagged and match the one-line on the wall.
Spare breaker cubicle for 12-11 is cubicle 8, directly above this wall.
Inspected by
B. Foster
Reviewed
T. McDonald 2/20

--- page 2 of 6 ---
HIGH VOLTAGE SHOP
Form HV-12  Manhole and duct inspection
Sheet 2 of 6
Rev. 2019
Location
MH-21
Date
2/17/2026
Crew
B. Foster, A. Flores
Inside size
8 ft E-W x 6 ft N-S x 7 ft high
Water
4 in., pumped
Air test
OK 20.9 / 0 / 0
Draw each duct face AS YOU SEE IT standing inside and facing that wall. Write the cable tag in each duct. Do not number the ducts. CAD does that.
WEST WALL
ducts to SWS-2
empty
FO-2
12-03
12-09
empty
12-05
12-07
lead
blocked
91 ft
no tag
lead
left as seen
right as seen
EAST WALL
ducts to MH-22
FO-2
12-03
12-07
lead
12-05
blocked
140 ft
empty
mandrel OK
no tag
lead
empty
mandrel OK
empty
mandrel OK
left as seen
right as seen
NORTH WALL to MH-31
12-09
empty
left as seen
right as seen
SOUTH WALL
no ducts. racks, 2 stanchions.
Remarks
Untagged lead cable on both walls is 4-02. Traced with tone from SWS-2, dead.
Rod from this end stops at 91 ft going west (162 ft run, same spot as from SWS-2).
Rod stops at 140 ft in the blocked duct going east.
12-07 wrapped in old gray tape, treat as asbestos. Same in MH-22 and MH-23.
FO-2 in 4-cell innerduct, coil on south rack.
12-09 turns north here and does not go on to MH-22.
Inspected by
B. Foster
Reviewed
T. McDonald 2/20

--- page 3 of 6 ---
HIGH VOLTAGE SHOP
Form HV-12  Manhole and duct inspection
Sheet 3 of 6
Rev. 2019
Location
MH-22
Date
2/18/2026
Crew
B. Foster, A. Flores
Inside size
12 ft E-W x 8 ft N-S x 7.5 high
Water
2 in., pumped
Air test
OK 20.9 / 0 / 0
Draw each duct face AS YOU SEE IT standing inside and facing that wall. Write the cable tag in each duct. Do not number the ducts. CAD does that.
WEST WALL
ducts to MH-21
12-07
lead
12-03
FO-2
empty
blocked
178 ft
12-05
empty
empty
4-02
lead
left as seen
right as seen
EAST WALL
ducts to MH-23
12-03
12-07
lead
FO-2
empty
mandrel OK
4-02
lead
empty
mandrel OK
left as seen
right as seen
NORTH WALL lateral to Hale Library, 4 in. ducts
12-05
empty
SOUTH WALL
no ducts. racks only, see sheet 4.
Remarks
Center of west window: 4 ft 0 in. from N corner, 3 ft 9 in. above floor.
Center of east window: 4 ft 0 in. from N corner, 3 ft 9 in. above floor.
Center of north window: 8 ft 0 in. from W corner, 1 ft 9 in. above floor. Ducts 6 in. center to center.
West and east windows: ducts 7-1/2 in. center to center both ways.
Rod stops at 178 ft going west in the blocked duct (318 ft run).
Tagged 4-02 in this hole on 2/18 after tone test.
Inspected by
B. Foster
Reviewed
T. McDonald 2/20

--- page 4 of 6 ---
HIGH VOLTAGE SHOP
Form HV-12  Manhole and duct inspection
Sheet 4 of 6
Rev. 2019
Location
MH-22, racks
Date
2/18/2026
Crew
B. Foster, A. Flores
Inside size
12 ft E-W x 8 ft N-S x 7.5 high
Water
2 in., pumped
Air test
OK 20.9 / 0 / 0
Draw each duct face AS YOU SEE IT standing inside and facing that wall. Write the cable tag in each duct. Do not number the ducts. CAD does that.
NORTH WALL
facing north
W corner
E corner
A 6'-0"
B 4'-6"
C 3'-0"
D 1'-6"
FO-2
12-05 to lateral
4-02 dead
window
SOUTH WALL
facing south
E corner
W corner
A 6'-0"
B 4'-6"
C 3'-0"
D 1'-6"
12-03
12-07 lead, gray tape
ground bar 24 in.
Stanchions, both walls: 2, 6 and 10 ft from W corner.
Heights are arm level above floor. D empty on both walls.
South wall C and D empty. Ground bar: center 4'-0" from W corner, 9 in. above floor. No racks on E and W walls.
Inspected by
B. Foster
Reviewed
T. McDonald 2/20

--- page 5 of 6 ---
HIGH VOLTAGE SHOP
Form HV-12  Manhole and duct inspection
Sheet 5 of 6
Rev. 2019
Location
MH-23
Date
2/19/2026
Crew
A. Flores, J. Adams
Inside size
8 ft E-W x 8 ft N-S x 7 ft high
Water
9 in., pumped
Air test
OK 20.9 / 0 / 0
Draw each duct face AS YOU SEE IT standing inside and facing that wall. Write the cable tag in each duct. Do not number the ducts. CAD does that.
WEST WALL
ducts to MH-22
12-07
lead
12-03
empty
FO-2
empty
no tag
lead
left as seen
right as seen
EAST WALL
ducts to MH-24
12-03
empty
empty
FO-2
no tag
lead
empty
left as seen
right as seen
SOUTH WALL
to VLT-9, old single 4 in. duct
12-07
lead
NORTH WALL
no ducts. racks, 2 stanchions.
Remarks
Untagged lead cable is 4-02, goes on east to MH-24.
Old single duct to VLT-9 is in the SW part of the south wall, 18 in. from W corner.
South wall is clear from there to the E corner. Room for a new 2 x 2 window.
12-03 and FO-2 also go on east. Only 12-07 turns south.
Frame and cover 1 in. low, surface is turf.
Inspected by
A. Flores
Reviewed
T. McDonald 2/20

--- page 6 of 6 ---
HIGH VOLTAGE SHOP
Form HV-12  Manhole and duct inspection
Sheet 6 of 6
Rev. 2019
Location
VLT-9, Keller Research Building
Date
2/19/2026
Crew
A. Flores, J. Adams
Inside size
14 ft E-W x 10 ft N-S x 9 ft high
Water
none
Air test
OK 20.9 / 0 / 0
Draw each duct face AS YOU SEE IT standing inside and facing that wall. Write the cable tag in each duct. Do not number the ducts. CAD does that.
NORTH WALL to MH-23, old single 4 in. duct
12-07
lead
Remarks
Only one duct enters this vault today.
North wall clear east of the old duct for a new 2 x 2 window.
Two-position switch installed by project UT-2025-118. 12-07 lands on way 1, way 2 is empty for 12-11.
12-07 potheads at way 1 are compound filled.
Inspected by
A. Flores
Reviewed
T. McDonald 2/20
```
