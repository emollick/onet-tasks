# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DDS-26-041\_Rev1\_draw-roll-cartridge.docx

[Open the file](inputs/DDS-26-041_Rev1_draw-roll-cartridge.docx) · Word document, 41 KB

| **Field**  | **Entry**                                                            |
|------------|----------------------------------------------------------------------|
| Subject    | Draw roll drive cartridge, replacement                               |
| Machine    | RW-3 rewinder, converting line 3                                     |
| Work order | 26-0417                                                              |
| Author     | Richard Garrett, P.E., Reliability Engineering                       |
| Issue      | Rev 0 2026-05-11; Rev 1 2026-05-29 (changes listed in section 11)    |
| Drawings   | RW3-2210 assembly, RW3-2211 shaft, RW3-2212 housing, RW3-2213 covers |

#### 1 Purpose

The OEM cartridge on the RW-3 draw roll drive is obsolete. We will make two complete sets in the mill shop: one to install in the July outage and one spare. This sheet and layout sketch SK-1 Rev 1 are the design input for the drawings. SK-2 is the field check of the frame. All dimensions are in mm. If anything on an older OEM print differs, this sheet governs.

#### 2 Duty

15 kW, 900 rpm, V-belt drive on the pulley end, elastomer coupling to the roll on the other end. Belt load is fixed in direction and the inner rings rotate. Housing temperature 70 °C max. Paper dust and weekly washdown.

#### 3 Machine interface (existing, fixed)

| **Feature**                            | **Value**                                                                                          |
|----------------------------------------|----------------------------------------------------------------------------------------------------|
| Frame bore                             | ⌀150 H7, plate 40 thick                                                                            |
| Frame bolt pattern                     | 6 × M12 tapped through, equally spaced on ⌀180, one hole on the vertical centerline above the bore |
| Mounting face to pulley centerline     | 217 ± 0.5 (Rev 1)                                                                                  |
| Mounting face to coupling end of shaft | 143                                                                                                |
| Pulley hub                             | ⌀42 bore, 110 long, centerline at mid-length. Hub face sits on the shaft shoulder.                 |
| Coupling hub                           | ⌀38 bore, 80 long. Hub face sits on the shaft shoulder.                                            |
| Removal                                | Cartridge goes in and out from the coupling side through the frame bore with both covers on.       |

#### 4 Shaft

Zones listed from the coupling end. Overall length 415.

| **Zone**                                            | **Diameter and fit**                        | **Length**              | **Finish Ra, µm**                 |
|-----------------------------------------------------|---------------------------------------------|-------------------------|-----------------------------------|
| Coupling seat                                       | ⌀38 k6                                      | 80                      | 0.8                               |
| Seal land, coupling end                             | ⌀45 h11                                     | 32                      | 0.2 – 0.4, plunge ground, no lead |
| Lock nut thread with relief                         | To suit lock nut, 6g. Relief ⌀47.5 × 3 wide | 20 incl. relief         | 3.2                               |
| Bearing seat, locating                              | ⌀50 k5                                      | 26                      | 0.8                               |
| Center section                                      | ⌀62                                         | 80.00 between shoulders | 3.2                               |
| Bearing seat, floating, incl. retaining ring groove | ⌀50 k5                                      | 35                      | 0.8                               |
| Seal land, pulley end                               | ⌀45 h11                                     | 32 (Rev 1)              | 0.2 – 0.4, plunge ground, no lead |
| Pulley seat                                         | ⌀42 k6                                      | 110                     | 0.8                               |

- Keyseats to DIN 6885-1 for the keys in section 8, width N9. 70 long starting 5 from the shoulder on the coupling seat. 90 long starting 10 from the shoulder on the pulley seat. In line with each other.

- Tapped centers: M12 × 24 deep in the coupling end, M16 × 36 deep in the pulley end.

- Fillet at the two bearing shoulders R1.5 max. Other shoulders R1 max.

- Retaining ring sits against the outboard side of the floating bearing inner ring. The ring must go in with the widest bearing and thickest ring. Axial play of the bearing on the shaft 0.5 max.

#### 5 Bearing arrangement

- Two 6310-2Z/C3 ball bearings, greased for life.

- Coupling-end bearing locates. The lock nut clamps the inner ring to the shaft shoulder. The cover spigot clamps the outer ring to the housing shoulder. With the bearing clamped, the cover flange stands off the housing 0.2 to 0.7, worst case.

- Pulley-end bearing floats. The cover flange is tight on the housing. The outer ring needs at least 2.5 clear on each side, worst case, to the housing shoulder and to the cover spigot. SK-1 shows nominal 4.0 inboard and 3.0 outboard.

#### 6 Housing

- Flange ⌀210 × 20. Flange holes for M12 to suit the frame pattern.

- Pilot ⌀150 g6 × 45 long from the mounting face, then ⌀148 to the pulley end.

- Overall length 153. Bearing seats ⌀110 H7, 35.00 deep at the coupling end and 42 deep at the pulley end. Bore between shoulders ⌀98.

- Fillet at bearing shoulders R1.5 max. Fillet at pilot to mounting face R1 max.

- Cover holes both ends: 6 × M8 – 6H, equally spaced on ⌀130, 18 full thread, 24 drill, in line with the flange holes.

#### 7 Covers

| **Feature**                  | **Item 3, coupling end**  | **Item 4, pulley end**    |
|------------------------------|---------------------------|---------------------------|
| Outside diameter             | ⌀148                      | ⌀148                      |
| Flange thickness             | 20                        | 13.5                      |
| Spigot                       | ⌀110 f7 × 8.5 ± 0.1       | ⌀110 f7 × 8.0 ± 0.1       |
| Recess, from spigot end      | ⌀98 × 17 deep             | ⌀98 × 10 deep             |
| Seal bore, from outside face | H8 to suit seal, 8.5 deep | H8 to suit seal, 8.5 deep |
| Wall behind seal             | 3 thick, ⌀55 through      | 3 thick, ⌀55 through      |
| Screw holes                  | 6 × ⌀9 on ⌀130            | 6 × ⌀9 on ⌀130            |

#### 8 Purchased parts

- Use stocked parts only. Stores numbers and sizes are in the component data workbook, RW3-2210_component-and-fit-data.xlsx.

- Seals 45 × 65 × 8 NBR, both ends (Rev 1). Lips face outward.

- Keys 10 × 8 × 70 coupling end, 12 × 8 × 90 pulley end.

- Screws: class 8.8 socket head cap. Thread engagement in the ductile iron housing 1.5 × diameter minimum, and no screw may bottom. Tighten M8 to 25 N·m and M12 to 85 N·m.

#### 9 Geometry and general finish

| **Feature**                             | **Tolerance**                                                 |
|-----------------------------------------|---------------------------------------------------------------|
| Bearing seats on shaft (datums A and B) | Cylindricity 0.005                                            |
| Bearing shoulders on shaft              | Total runout 0.011 to A–B                                     |
| ⌀38 and ⌀42 seats                       | Circular runout 0.020 to A–B                                  |
| Seal lands                              | Circular runout 0.050 to A–B                                  |
| Housing mounting face (datum A)         | Flatness 0.02, Ra 1.6                                         |
| Housing pilot (datum B)                 | Perpendicularity 0.020 to A, Ra 1.6                           |
| Coupling-end bearing bore (datum C)     | Total runout 0.025 to A, B; Ra 1.6                            |
| Pulley-end bearing bore                 | Total runout 0.025 to C; Ra 1.6                               |
| Housing bearing shoulders               | Perpendicularity 0.020 to C                                   |
| Flange holes / tapped holes in housing  | Position ⌀0.40 / ⌀0.20 to A, B                                |
| Cover screw holes                       | Position ⌀0.40 to cover flange face and spigot                |
| Cover seal bore                         | Circular runout 0.050 to cover flange face and spigot, Ra 1.6 |

#### 10 Materials and coatings

| **Part** | **Material**                        | **Coating**                                                                         |
|----------|-------------------------------------|-------------------------------------------------------------------------------------|
| Shaft    | AISI 4140 HT, 28–32 HRC (Rev 1)     | Oil and wrap                                                                        |
| Housing  | Ductile iron, ASTM A536 Gr 65-45-12 | Paint mill gray outside. Mask pilot, mounting face, end faces, bores, tapped holes. |
| Covers   | Steel plate, ASTM A36               | Zinc phosphate and oil                                                              |

#### 11 Revision history

[TABLE]

## DS-102-F1\_check-sheet\_RW3-2210-set.xlsx

[Open the file](inputs/DS-102-F1_check-sheet_RW3-2210-set.xlsx) · Excel workbook, 10 KB

**Sheet: Check comments**

| CARDWELL-HALE PAPER COMPANY – TULSA TISSUE MILL |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| DRAWING CHECK SHEET     Form DS-102-F1  Rev 4 |   |   |   |   |   |   |   |   |   |
| Work order |   | 26-0417 |   |   | Drawn by | B. Rivera |   |   |   |
| Machine |   | RW-3 rewinder |   |   | Checked by |   |   |   |   |
| Drawing set |   | RW3-2210, -2211, -2212, -2213, Rev A |   |   | Date checked |   |   |   |   |
| Design input |   | DDS-26-041 Rev 1, SK-1 Rev 1, SK-2 |   |   | Check no. | 1 |   |   |   |
| No. | Dwg no. | Zone | Feature | As drawn | Change to | Reason and source | Cat. (1/2/3) | Drafter action | Back-check |

**Sheet: Disposition**

| DISPOSITION BY DRAWING |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A = approve   B = approve as noted, no recheck   C = correct and return for recheck   (DS-102 section 6) |   |   |   |   |   |   |   |
| Dwg no. | Title | Rev | No. of comments, cat. 1 | No. of comments, cat. 2 | No. of comments, cat. 3 | Disposition | Checker initials / date |
| RW3-2210 | Draw roll drive cartridge – assembly | A |   |   |   |   |   |
| RW3-2211 | Shaft, draw roll drive | A |   |   |   |   |   |
| RW3-2212 | Housing, bearing cartridge | A |   |   |   |   |   |
| RW3-2213 | Covers, bearing cartridge | A |   |   |   |   |   |

**Sheet: Check points**

| CHECK POINTS |   |   |   |   |   |
|---|---|---|---|---|---|
| Enter OK, the comment number(s), or N/A for each drawing. |   |   |   |   |   |
| No. | Check point | RW3-2210 | RW3-2211 | RW3-2212 | RW3-2213 |
| 1 | Title block: form, units, title, number, scale, work order |   |   |   |   |
| 2 | Material, hardness, coating |   |   |   |   |
| 3 | Agrees with current revision of design input |   |   |   |   |
| 4 | Overall equals sum of steps. No feature missing or double dimensioned |   |   |   |   |
| 5 | Fit class and limits shown and in agreement |   |   |   |   |
| 6 | Mating features agree between drawings (patterns, diameters, depths) |   |   |   |   |
| 7 | Axial stack-up and running clearances |   |   |   |   |
| 8 | Threads: size, pitch, class, depth, engagement |   |   |   |   |
| 9 | Keyseats, ring grooves, reliefs, fillets suit purchased parts |   |   |   |   |
| 10 | Geometric tolerances: symbol, value, datum letters identified |   |   |   |   |
| 11 | Surface finish |   |   |   |   |
| 12 | Views, sections and details correct and sufficient |   |   |   |   |
| 13 | Parts list: every balloon listed, numbers, quantities, sizes |   |   |   |   |
| 14 | Notes |   |   |   |   |

**Sheet: Calcs**

| CHECK CALCULATIONS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Show nominal, minimum and maximum for each stack. Give the required value and its source. |   |   |   |   |   |   |   |
| No. | Stack or check | Arithmetic | Nominal | Min | Max | Required | Result |

## DS-102\_Rev7\_drawing-practice-and-checking.pdf

[Open the file](inputs/DS-102_Rev7_drawing-practice-and-checking.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Cardwell-Hale Paper Company  |  Tulsa Tissue Mill
DS-102 Rev 7
Page 1
Drawing Practice and Checking
Document
Revision
Effective
Owner
DS-102
7
2025-09-15
Carmen Scott, Drafting Supervisor
1 Scope
1.1  Applies to machine part and assembly drawings made by or for Tulsa Mill Engineering. ASME Y14.5-2018
applies where this standard is silent.
1.2  No drawing goes to the shop until it is checked by someone other than the person who drew it.
2 Title block and sheet
2.1  Metric drawings use form CH-C-MM. Inch drawings use CH-C-IN. One set, one unit system. The form
carries the units statement and the default tolerances, so the wrong form is a wrong drawing.
2.2  Default tolerances on CH-C-MM: X ± 0.5, X.X ± 0.2, X.XX ± 0.05, angles ± 0.5°. Machined finish Ra 3.2 µm.
2.3  Letter revisions (A, B) are for check. Number revisions (0, 1) are released.
2.4  Material block gives specification, grade and condition, with hardness where the design input gives one.
3 Dimensions and tolerances
3.1  Every feature has a size and a location, given once. Leave one step in a chain undimensioned, or show it in
parentheses as a reference.
3.2  Show ISO fits as class and limits together, for example Ø50 k5 (50.013 / 50.002). The shop works to the
limits.
3.3  Dimension keyseat depth from the bottom of the keyseat to the opposite side of the shaft.
3.4  Every datum letter used in a feature control frame is identified by a datum symbol on the same sheet.
3.5  Where the as-modeled size and the dimension differ, the dimension governs. Never scale a print.
4 Assemblies and parts lists
4.1  Every balloon has a line in the parts list and every line has a balloon. Parts list numbers agree with the detail
drawing title blocks.
4.2  Different screw lengths are different items. Purchased parts carry a stores number.
4.3  Assembly drawings show interface dimensions to existing equipment, and any gap or clearance the fitter
must set or check.
5 Checking
5.1  Order of work: design input and its revision first, then each detail, then mating parts against each other, then
the assembly, then the title block and notes.
5.2  Mark the check print in these colors. Every dimension, tolerance, symbol, note, parts list line and title block
entry is marked.
Color
Use
Yellow highlight
Verified correct.
Red
Correction. Strike the wrong entry and write the right one next to it. Circle anything missing and
write in what goes there. Put the comment number in a circle at the mark.
Blue
Question for the engineer or note to the drafter. Not a change.

--- page 2 of 2 ---
Cardwell-Hale Paper Company  |  Tulsa Tissue Mill
DS-102 Rev 7
Page 2
5.3  Each red mark has a line on check sheet DS-102-F1 with the same number, the drawing number and the
zone. Give the corrected value and where it comes from (section of the design input, sketch, component data,
calculation, or section of this standard). One comment may cover a change that repeats on one sheet. A change
on two sheets gets a line for each.
5.4  Categories:
Cat.
Meaning
1
Fit, function, strength, safety or interface. The part would be scrapped, would not assemble, or would fail early.
2
Drawing error or omission that the shop or stores would have to stop and ask about.
3
Preference or clarity. The drafter may decline with a reason.
5.5  Work out stack-ups and clearances at nominal, minimum and maximum and record them on the Calcs tab.
Use the drawing tolerances and the purchased part tolerances.
5.6  The checker does not edit the drawing file. The drafter corrects, initials each line, and returns the new print
with the old check print.
6 Disposition
Code
Meaning
When
A
Approve
No comments, or category 3 only.
B
Approve as noted, no recheck
Category 2 only, and no more than three on the sheet.
C
Correct and return for recheck
Any category 1, or more than three category 2.
6.1  Enter the code for each drawing on the Disposition tab and write it on the check print above the title block,
with initials and date. The checker does not sign the CHECKED block until the code is A or B.
```

## RW3-2210\_component-and-fit-data.xlsx

[Open the file](inputs/RW3-2210_component-and-fit-data.xlsx) · Excel workbook, 8 KB

**Sheet: Purchased parts**

| RW-3 DRAW ROLL DRIVE CARTRIDGE – PURCHASED PART DATA |   |   |   |   |   |
|---|---|---|---|---|---|
| WO 26-0417.  Pulled from storeroom item master 2026-06-01, J. Singh.  Dimensions in mm. |   |   |   |   |   |
| Stores no. | Description | Size and tolerance | Mating requirements | On hand | Bin |
| 14-20633 | BALL BEARING 6310-2Z/C3 | Bore 50; OD 110; width 27 (tol +0 / –0.12); corner radius r min 2.0 | Shaft shoulder dia 61 min; housing shoulder dia 99 max; mating fillet ra 2.0 max | 4 | C-07-2 |
| 14-27050 | LOCK NUT, SELF-LOCKING, NYLON INSERT | Thread M50 × 1.5 – 6H; OD 70; width 14 | No shaft keyway or lockwasher needed | 3 | C-07-5 |
| 14-31187 | RADIAL SHAFT SEAL, NBR, SPRING LOADED | 45 × 65 × 8 | Shaft h11, Ra 0.2 – 0.8; bore H8 | 11 | C-09-1 |
| 14-31162 | RADIAL SHAFT SEAL, NBR, SPRING LOADED | 45 × 62 × 8 | Shaft h11, Ra 0.2 – 0.8; bore H8.  NO LONGER STOCKED, USE 14-31187 | 0 | C-09-1 |
| 14-40050 | RETAINING RING, EXTERNAL, DIN 471 | 50 × 2; ring thickness 2.00 (tol +0 / –0.07); lug circle 64.5 when open | Groove dia 47 h12; groove width 2.15 H13; land outboard of groove 4.5 min | 25 | C-11-3 |
| 22-10870 | KEY, FORM A, DIN 6885 | 10 × 8 × 70 | For shaft over 30 to 38. Shaft keyseat depth t1 = 5.0 +0.2/0 | 6 | D-02-4 |
| 22-12890 | KEY, FORM A, DIN 6885 | 12 × 8 × 90 | For shaft over 38 to 44. Shaft keyseat depth t1 = 5.0 +0.2/0 | 8 | D-02-4 |
| 31-08025 | SCREW, SOC HD CAP, CL 8.8 | M8 × 1.25 × 25 | Head dia 13, head height 8; clearance hole 9.0 | 210 | E-01-2 |
| 31-08030 | SCREW, SOC HD CAP, CL 8.8 | M8 × 1.25 × 30 | Head dia 13, head height 8; clearance hole 9.0 | 185 | E-01-2 |
| 31-08035 | SCREW, SOC HD CAP, CL 8.8 | M8 × 1.25 × 35 | Head dia 13, head height 8; clearance hole 9.0 | 140 | E-01-2 |
| 31-08040 | SCREW, SOC HD CAP, CL 8.8 | M8 × 1.25 × 40 | Head dia 13, head height 8; clearance hole 9.0 | 95 | E-01-2 |
| 31-12045 | SCREW, SOC HD CAP, CL 8.8 | M12 × 1.75 × 45 | Head dia 18, head height 12; clearance hole 13.5 | 60 | E-01-4 |

**Sheet: Fit limits**

| ISO 286 LIMITS FOR SIZES ON THIS JOB |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Deviations in µm, limits in mm. |   |   |   |   |   |   |
| Size | Class | Feature | Upper dev. | Lower dev. | Max limit | Min limit |
| ⌀38 | k6 | Shaft | 18 | 2 | 38.018 | 38.002 |
| ⌀42 | k6 | Shaft | 18 | 2 | 42.018 | 42.002 |
| ⌀45 | h11 | Shaft | 0 | -160 | 45 | 44.84 |
| ⌀47 | h12 | Shaft (ring groove) | 0 | -250 | 47 | 46.75 |
| ⌀50 | k5 | Shaft | 13 | 2 | 50.013 | 50.002 |
| ⌀50 | k6 | Shaft | 18 | 2 | 50.018 | 50.002 |
| ⌀110 | f7 | Spigot | -36 | -71 | 109.964 | 109.929 |
| ⌀150 | g6 | Pilot | -14 | -39 | 149.986 | 149.961 |
| ⌀62 | H8 | Bore | 46 | 0 | 62.046 | 62 |
| ⌀65 | H8 | Bore | 46 | 0 | 65.046 | 65 |
| ⌀110 | H7 | Bore | 35 | 0 | 110.035 | 110 |
| ⌀150 | H7 | Bore | 40 | 0 | 150.04 | 150 |
| 10 | N9 | Keyseat width | 0 | -36 | 10 | 9.964 |
| 12 | N9 | Keyseat width | 0 | -43 | 12 | 11.957 |
| 2.15 | H13 | Ring groove width | 140 | 0 | 2.29 | 2.15 |

## RW3-2210\_thru\_2213\_RevA\_for-check.pdf

[Open the file](inputs/RW3-2210_thru_2213_RevA_for-check.pdf) · PDF, 91 KB

```
--- page 1 of 4 ---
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
UNLESS OTHERWISE SPECIFIED
METRIC – DIMENSIONS ARE IN mm
TOLERANCES:
  X          ± 0.5
  X.X       ± 0.2
  X.XX     ± 0.05
  ANGLES ± 0.5°
INTERPRET PER ASME Y14.5-2018
MACHINED FINISH Ra 3.2 µm
THIRD ANGLE
PROJECTION
TITLE BLOCK CH-C-MM
CARDWELL-HALE PAPER COMPANY
TULSA TISSUE MILL  –  MILL ENGINEERING, TULSA, OK
TITLE
DRAW ROLL DRIVE CARTRIDGE – ASSEMBLY
MATERIAL
SEE PARTS LIST
QTY PER ASSY
–
DRAWN
B. RIVERA  2026-06-05
CHECKED
APPROVED
WORK ORDER
26-0417
MACHINE
RW-3 REWINDER
SCALE
1:1
SIZE
C
DRAWING NO.
RW3-2210
REV
A
SHEET
1 OF 1
FOR CHECK – NOT RELEASED FOR MANUFACTURE
REV
A
DESCRIPTION
ISSUED FOR CHECK
DATE
2026-06-05
BY
B. RIVERA
DRIVE PULLEY (REF)
COUPLING HUB (REF)
MACHINE
SIDE FRAME
207 ± 0.5  (MOUNTING FACE TO PULLEY CL)
(415)
(143)
⌀150 H7/g6  FRAME BORE 150 H7 EXISTING
GAP 0.2 – 0.7
SEE NOTE 4
1
2
3
4
5
6
7
8
9
10
11
12
VIEW FROM COUPLING END
SCALE 1:2
NOTES:
1. HEAT BEARINGS TO 110 °C MAX TO FIT. PRESS ON INNER RING ONLY.
2. SEAL LIPS FACE OUTWARD. PACK LIPS WITH GREASE AT ASSEMBLY.
3. TIGHTEN M8 TO 25 N·m, M12 TO 85 N·m.
4. ITEM 3 CLAMPS THE COUPLING-END BEARING. WITH SCREWS
    SNUG, GAP AT COVER FLANGE 0.2 – 0.7 ALL ROUND,
    CHECK 3 PLACES.
5. PULLEY-END BEARING FREE TO FLOAT IN HOUSING.
6. PULLEY, COUPLING HUB AND SIDE FRAME SHOWN FOR
    REFERENCE ONLY.
7. TURN SHAFT BY HAND AFTER ASSEMBLY. NO BINDING OR RUB.
ITEM
QTY
DESCRIPTION
DWG NO. / SIZE
STORES NO.
1
1
SHAFT, DRAW ROLL DRIVE
RW3-2211
–
2
1
HOUSING, BEARING CARTRIDGE
RW3-2213
–
3
1
COVER, COUPLING END
RW3-2212-1
–
4
1
COVER, PULLEY END
RW3-2212-2
–
5
2
BALL BEARING 6310-2Z/C3
50 × 110 × 27
14-20633
6
2
RADIAL SHAFT SEAL, NBR, SPRING LOADED
45 × 65 × 8
14-31187
7
1
LOCK NUT, SELF-LOCKING, NYLON INSERT
M50 × 1.5
14-27050
9
1
KEY, FORM A, DIN 6885
10 × 8 × 70
22-10870
10
1
KEY, FORM A, DIN 6885
12 × 8 × 90
22-12890
11
12
SCREW, SOC HD CAP, CL 8.8
M8 × 1.25 × 30
31-08030
12
6
SCREW, SOC HD CAP, CL 8.8
M12 × 1.75 × 45
31-12045
PARTS LIST

--- page 2 of 4 ---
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
UNLESS OTHERWISE SPECIFIED
METRIC – DIMENSIONS ARE IN mm
TOLERANCES:
  X          ± 0.5
  X.X       ± 0.2
  X.XX     ± 0.05
  ANGLES ± 0.5°
INTERPRET PER ASME Y14.5-2018
MACHINED FINISH Ra 3.2 µm
THIRD ANGLE
PROJECTION
TITLE BLOCK CH-C-MM
CARDWELL-HALE PAPER COMPANY
TULSA TISSUE MILL  –  MILL ENGINEERING, TULSA, OK
TITLE
SHAFT, DRAW ROLL DRIVE
MATERIAL
AISI 1045 COLD DRAWN BAR
QTY PER ASSY
1
DRAWN
B. RIVERA  2026-06-05
CHECKED
APPROVED
WORK ORDER
26-0417
MACHINE
RW-3 REWINDER
SCALE
1:1
SIZE
C
DRAWING NO.
RW3-2211
REV
A
SHEET
1 OF 1
FOR CHECK – NOT RELEASED FOR MANUFACTURE
REV
A
DESCRIPTION
ISSUED FOR CHECK
DATE
2026-06-05
BY
B. RIVERA
A
A
B
B
C
⌀38 k6 (38.018 / 38.002)
0.020 A–B
⌀45 h11 (45.000 / 44.840)
0.050 A–B
M50 × 2 – 6g
1 × 45° LEAD
⌀47.5 × 3 WIDE
THREAD RELIEF
⌀50 k5 (50.013 / 50.002)
0.005
⌀62
⌀50 k5 (50.018 / 50.002)
0.005
⌀45 h11 (45.000 / 44.840)
0.050 A–B
⌀42 k6 (42.018 / 42.002)
0.020 A–B
A
B
0.011 A–B
2 SHOULDERS
0.8
0.4
0.8
0.8
1.6
0.8
80.0
(32)
20.0
26.0
80.00
35.0
22.0
110.0
415
70.0
5.0
90.0
10.0
R2.5 MAX, 2 SHOULDERS
1 × 45°
2 ENDS
M12 × 1.75 – 6H ↧24
WITH 60° CENTER
M16 × 2 – 6H ↧36
WITH 60° CENTER
10 N9 (10.000 / 9.964)
37.0 +0/–0.2
1.6
SECTION A–A
SCALE 2:1
12 N9 (12.000 / 11.957)
37.0 +0/–0.2
1.6
SECTION B–B
SCALE 2:1
27.10 +0.10/0
2.15 H13
⌀47 h12
(47.00 / 46.75)
DETAIL C
SCALE 3:1
NOTES:
1. REMOVE BURRS. BREAK SHARP EDGES 0.2 – 0.5.
2. KEYSEATS IN LINE WITHIN 0.5°.
3. ⌀45 SEAL LANDS PLUNGE GROUND, NO LEAD MARKS.
4. FINISH GRIND BEARING SEATS AND SEAL LANDS BETWEEN CENTERS.
5. STAMP DRAWING NO. AND REV ON COUPLING-END FACE, 3 HIGH.
6. SHOULDER RADII R1 MAX EXCEPT WHERE SHOWN.
7. OIL AND WRAP AFTER INSPECTION.

--- page 3 of 4 ---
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
UNLESS OTHERWISE SPECIFIED
METRIC – DIMENSIONS ARE IN mm
TOLERANCES:
  X          ± 0.5
  X.X       ± 0.2
  X.XX     ± 0.05
  ANGLES ± 0.5°
INTERPRET PER ASME Y14.5-2018
MACHINED FINISH Ra 3.2 µm
THIRD ANGLE
PROJECTION
TITLE BLOCK CH-C-MM
CARDWELL-HALE PAPER COMPANY
TULSA TISSUE MILL  –  MILL ENGINEERING, TULSA, OK
TITLE
HOUSING, BEARING CARTRIDGE
MATERIAL
DUCTILE IRON, ASTM A536 GR 65-45-12
QTY PER ASSY
1
DRAWN
B. RIVERA  2026-06-05
CHECKED
APPROVED
WORK ORDER
26-0417
MACHINE
RW-3 REWINDER
SCALE
1:1
SIZE
C
DRAWING NO.
RW3-2212
REV
A
SHEET
1 OF 1
FOR CHECK – NOT RELEASED FOR MANUFACTURE
REV
A
DESCRIPTION
ISSUED FOR CHECK
DATE
2026-06-05
BY
B. RIVERA
⌀110 H7 (110.035 / 110.000)
⌀98
⌀110 H7 (110.035 / 110.000)
⌀150 g6 (149.986 / 149.961)
0.020 A
B
⌀148
⌀210
A
0.02
0.025 A B
COUPLING-END BORE
0.025 C
PULLEY-END BORE
0.020 C
2 SHOULDERS
1.6
1.6
1.6
Ra 1.6
35.00
42.0
153.0
20.0
R1.5 MAX
2 PLACES
R1 MAX
1 × 45°
2 ENDS
6X ⌀13.5 THRU
EQ SP ON ⌀180 BC
ONE ON VERTICAL CL
⌀0.40 A B
6X M8 × 1.25 – 6H ↧18, DRILL ↧24
EQ SP ON ⌀128 BC, BOTH ENDS
IN LINE WITH ⌀13.5 HOLES
⌀0.20 A B
60° TYP
SECTION ON VERTICAL CL
PULLEY-END VIEW
NOTES:
1. REMOVE BURRS. BREAK SHARP EDGES 0.2 – 0.5.
2. INDICATE PULLEY-END SEAT FROM COUPLING-END SEAT BEFORE FINISH BORING.
3. CLEAN ALL TAPPED HOLES. NO CHIPS IN BORES.
4. PAINT EXTERIOR MILL GRAY. MASK ⌀150 PILOT, MOUNTING FACE (DATUM A),
    END FACES, BORES AND TAPPED HOLES.
5. STAMP DRAWING NO. AND REV ON FLANGE RIM, 5 HIGH.

--- page 4 of 4 ---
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
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
TOLERANCES:
  .X        ± .03
  .XX      ± .01
  .XXX    ± .005
  ANGLES ± 1°
INTERPRET PER ASME Y14.5-2018
MACHINED FINISH 125 µin Ra
THIRD ANGLE
PROJECTION
TITLE BLOCK CH-C-IN
CARDWELL-HALE PAPER COMPANY
TULSA TISSUE MILL  –  MILL ENGINEERING, TULSA, OK
TITLE
COVERS, BEARING CARTRIDGE
MATERIAL
STEEL PLATE, ASTM A36
QTY PER ASSY
1 EACH –1, –2
DRAWN
B. RIVERA  2026-06-05
CHECKED
APPROVED
WORK ORDER
26-0417
MACHINE
RW-3 REWINDER
SCALE
1:1
SIZE
C
DRAWING NO.
RW3-2213
REV
A
SHEET
1 OF 1
FOR CHECK – NOT RELEASED FOR MANUFACTURE
REV
A
DESCRIPTION
ISSUED FOR CHECK
DATE
2026-06-05
BY
B. RIVERA
⌀148
⌀65 H8 (65.046 / 65.000)
⌀55
⌀110 f7 (109.964 / 109.929)
⌀98
8.5
8.5 ± 0.1
28.5
17.0
1 × 30°
1 × 45°
A
6X ⌀9.0 THRU
EQ SP ON ⌀130 BC
⌀0.40 A B
RW3-2213-1
COVER, COUPLING END (ITEM 3)
⌀148
⌀62 H8 (62.046 / 62.000)
⌀55
⌀110 f7 (109.964 / 109.929)
⌀98
8.5
11.0 ± 0.1
24.5
13.0
1 × 30°
1 × 45°
A
6X ⌀9.0 THRU
EQ SP ON ⌀130 BC
⌀0.40 A B
RW3-2213-2
COVER, PULLEY END (ITEM 4)
B
0.050 A B
SEAL BORE Ra 1.6
Ra 1.6 SPIGOT
B
0.050 A B
SEAL BORE Ra 1.6
Ra 1.6 SPIGOT
NOTES:
1. REMOVE BURRS. BREAK SHARP EDGES 0.2 – 0.5.
2. SEAL BORE FREE OF SCRATCHES AND TOOL MARKS ALONG THE AXIS.
3. ⌀9 HOLES LOCATED FROM SPIGOT, DATUM B.
4. ZINC PHOSPHATE AND OIL ALL OVER.
5. STAMP DRAWING NO., DASH NO. AND REV ON OUTER FACE, 3 HIGH.
```

## SK-1\_SK-2\_layout-and-field-check.pdf

[Open the file](inputs/SK-1_SK-2_layout-and-field-check.pdf) · PDF, 1,000 KB

2 drawn or scanned pages (1,000 KB).
