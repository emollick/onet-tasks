# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CV60-2550\_manual\_extract.pdf

[Open the file](inputs/CV60-2550_manual_extract.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Corvane Robotics   CV60-PM-EN issue 09   Extract
Page 1
Corvane Robotics CV-60/2.55
Product manual extract, sections 2 and 5. Document CV60-PM-EN issue 09, June 2025. Six-axis articulated robot,
floor or pedestal mount.
2.1 Main data
Item
Value
Rated load at flange, including tool
60 kg
Reach, axis 1 to axis 5
2550 mm
Position repeatability
0.07 mm
Forearm (axis 3) supplementary load
15 kg, independent of flange load
Robot mass
655 kg
Protection, wrist
IP67
Distance, axis 5 centre to flange face
170 mm
Air lines through forearm to wrist
6 x dia. 8 mm
Signal cable to wrist
24 cores, one shielded pair for analogue
2.2 Axis data
Axis
Range (deg)
Max. speed (deg/s)
Permissible load moment
(N.m)
Permissible load inertia
(kg.m2)
1
+/-180
140
2
+90/-135
125
3
+230/-160
140
4
+/-360
205
206
28
5
+/-125
200
206
28
6
+/-360
300
127
11
All of these limits apply together: rated load, load moment and load inertia. Moment is static and is taken about the
axis named. Operation above any limit voids the gear unit warranty.

--- page 2 of 2 ---
Corvane Robotics   CV60-PM-EN issue 09   Extract
Page 2
2.3 Load diagram
0
100
200
300
400
500
600
0
100
200
300
400
500
60 kg
50 kg
40 kg
30 kg
Offset of load centre of gravity from axis 6 (mm)
Distance from flange face (mm)
Figure 2-4. Permissible position of the combined centre of gravity of tool and workpiece, for the mass shown. The area under the
line is allowed.
5.1 Tool flange
View on flange face
Outside dia. 125 h8
Centring bore dia. 63 H7, 6 deep
6 x M8, 12 deep, equally spaced on 100 PCD,
   first hole on +X
Dowel hole dia. 8 H7, 10 deep, on 100 PCD,
   30 degrees from +X, counter-clockwise
Flange pattern ISO 9409-1-100-6-M8
Full size drawing: CV60_flange.dxf
+X
+Y
Figure 5-1. Tool flange. Tighten M8 class 12.9 to 35 N.m.
5.2 Tool data
Enter tool mass, centre of gravity and inertia for each load state in the controller. Wrong load data lowers path
accuracy and gives false collision alarms.
```

## CV60\_flange.dxf

[Open the file](inputs/CV60_flange.dxf) · CAD drawing (DXF), 64 KB

```
Drawing with 37 objects on the layers 0, Defpoints, OUTLINE, CENTRE, HIDDEN, DIM, TEXT, BRICK
Text in the drawing:
+X
+Y
VIEW ON FLANGE FACE
FLANGE FACE
ROBOT SIDE
6 x M8, 12 DEEP, EQUALLY SPACED ON %%c100, FIRST ON +X
%%c8 H7, 10 DEEP, ON %%c100 AT 30 DEG FROM +X
ISO 9409-1-100-6-M8
AXIS 5 CENTRE TO FLANGE FACE: 170
CORVANE ROBOTICS CV-60/2.55   FIG. 5-1   ISSUE 09   MM
```

## EOAT-P7\_requirements\_revB.docx

[Open the file](inputs/EOAT-P7_requirements_revB.docx) · Word document, 39 KB

#### EOAT-P7: Setting gripper for Press 7. Requirements

| Document     | Date             | Change                                                                         |
|--------------|------------------|--------------------------------------------------------------------------------|
| Rev A, R. Li | 12 October 2026  | First issue                                                                    |
| Rev B, R. Li | 16 November 2026 | R3, R7 and R12 revised after comment from Pressing, Maintenance and Purchasing |

##### 1. Background

The company employs about 1,350 people at Mount Union and two smaller works. Press 7 makes pressed refractory brick in two-cavity dies. Four setters per shift now lift the green brick from the outfeed belt to tunnel kiln cars. A Corvane CV-60/2.55 robot was installed in September and commissioned with a test weight in October. It has no gripper. This document states what the gripper has to do.

The robot program, the pick station, the guarding and the kiln car locator are complete or in other hands. They are not part of this work.

##### 2. Requirements

| No. | Requirement                                                                                                                                                       | Raised by  |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| R1  | Pick green brick from the Press 7 pick station (drawing P7-LAY-014) and set them on kiln cars to Kiln Standard KS-14.                                             | R. Fisher  |
| R2  | Handle every item on the Press 7 shape schedule of 9 November 2026 with one tool.                                                                                 | B. Palmer  |
| R3  | Carry five brick per pick on every item.                                                                                                                          | B. Palmer  |
| R4  | Clear the press at its scheduled stroke rate with at least 10% in hand.                                                                                           | B. Palmer  |
| R5  | Change between 9 inch and 13-1/2 inch brick in ten minutes or less, by one operator, with the tool on the robot and no loose parts over the kiln car.             | B. Palmer  |
| R6  | Stay within the robot manufacturer's ratings for every item, with the tool as built.                                                                              | R. Li      |
| R7  | Operators are not to adjust clamp air. The last operator-set regulator on Press 4 was found at four different settings in one week.                               | J. Stone   |
| R8  | Leave no visible mark, crack or chipped corner on the brick. Laboratory report LR-26-118 applies.                                                                 | H. Ivanova |
| R9  | Meet the company's duty to its people under the robot safety standard in force. The cell is fenced and interlocked, but a fitter enters it with the arm overhead. | A. Moore   |
| R10 | Run on plant air as it is found at the robot drop (logger AL-22, week of 2 November).                                                                             | J. Stone   |
| R11 | Keep running in brick dust on three shifts. Wear parts are to be changed by one fitter with hand tools.                                                           | J. Stone   |
| R12 | Purchased parts for one tool to cost no more than \$5,000 at the prices in the preferred components list. Tool room labour and plate are booked separately.       | A. Salazar |

##### 3. How it will be made

- Purchased parts come from the preferred components list. A part not on the list needs a written reason and adds eight weeks.

- Made parts are cut and machined in the Mount Union tool room. Waterjet for plate from 6 to 25 mm. Three-axis mill with 1000 x 500 mm travel. Manual lathe. The tool room does not weld aluminium.

- The first tool is to be on the robot for trials in the week of 25 January 2027. A spare follows if the trial is accepted.

##### 4. Drawing practice

- Millimetres. Third angle projection. ANSI B or D sheets.

- Drawing numbers run from JMR-T-7301. The general arrangement takes the first number. Each made part has its own number.

- Title block shows title, number, revision, scale, material, finish, mass, general tolerance, date and "Drawn by". "Checked by" is left open.

- General tolerance ISO 2768-mK unless stated. Fits, flatness and dowel positions are stated where they matter.

- DXF files are drawn full size in model space, one file per drawing. The waterjet is programmed from them.

- The parts list gives item, drawing or part number, description, material, quantity, mass and price.

## KS-14\_rev6\_kiln\_car\_setting.pdf

[Open the file](inputs/KS-14_rev6_kiln_car_setting.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Jacks Mountain Refractories Company   Kiln Standard KS-14 Rev 6   Controlled copy when viewed on the kiln page
Page 1
Kiln Standard KS-14, Revision 6
Setting of pressed brick on tunnel kiln cars, Kilns 2 and 3
Effective 3 August 2026. Owner: R. Fisher, Kiln Superintendent. Replaces Revision 5 of 11 March 2024
1. Scope
1.1 This standard covers straights, arches and wedges in the 9 inch and 13-1/2 inch series set on edge, by hand or
by robot. Keys, skews and special shapes follow KS-15.
1.2 Dimensions are for green brick unless a fired size is stated.
2. The pack
2.1 Each car takes two packs. A pack is eight courses high. Every brick stands on edge with the 115 mm dimension
vertical.
2.2 Figure 1 shows one course in plan. Brick stand side by side in a row with a flue gap G between them. Rows follow
one another end to end with an end gap E.
15 brick at pitch P
5 rows
end gap E
FAR SIDE OF CAR. Row 1 is set first.
ROBOT SIDE. Last row.
P
flue gap G
brick length
Plan detail, two rows
Figure 1. Course plan, 3 inch thick brick, 9 inch long
2.3 Brick pitch P and the counts per row are fixed by Table 1. Pitch is measured head to head. All heads in one row
point the same way and the next row is reversed.
Table 1. Course patterns
Series
Brick pitch P
(mm)
Flue gap G at head
(mm)
Brick per row
Rows per course
End gap E (mm)
9 x 4-1/2 x 2-1/2
83.0
19.0
15
5
28
9 x 4-1/2 x 3
85.0
8.5
15
5
28
13-1/2 x 4-1/2 x 3
92.0
15.5
12
3
28

--- page 2 of 3 ---
Jacks Mountain Refractories Company   Kiln Standard KS-14 Rev 6   Controlled copy when viewed on the kiln page
Page 2
2.4 Flue gap at the head is to be not less than 8 mm and not more than 20 mm after setting. Below 8 mm,
magnesia-carbon brick stick and the gas does not pass. Above 20 mm, the course above bridges badly.
2.5 End gap is 28 mm nominal on every course. It may close to 25 mm after the car is pushed. It is not to be opened
up to suit equipment, because the pack then hangs over the deck edge and fouls the kiln seal.
2.6 Alternate courses are turned through 90 degrees, as in Figure 2. The pattern within the course does not change.
Car deck
Course 1
Course 2, turned 90 degrees
Course 3, as course 1
115
Figure 2. Part elevation, first three courses
3. Order of setting
3.1 Row 1 is at the far side of the car. Rows follow one after another toward the setter. No brick is ever lowered
between two standing rows.
3.2 Within a row, brick are set in groups, working in one direction from the closed end of the row to the open end.
Each group goes down next to the group before it at the same pitch P. The setter may take any group size that
divides the row.
Group 1
Group 2
Group 3
setting direction along the row
Figure 3. Plan of one row set in three groups of five
3.3 On turned courses the same order is followed, turned through 90 degrees.
4. Contact with standing brick
4.1 Standing green brick are not to be touched, pushed or dragged by hands, gloves or equipment. A brick that has
been moved after setting is taken off the car.
4.2 A finished course may stand up to 3 mm proud in places because green height varies. Nothing is to reach lower
than 5 mm above the base of the brick being set.
4.3 A brick is let go only after it is standing on the deck or on the course below. Brick are not dropped onto the course.
Tools are drawn clear of the end faces before they are lifted.

--- page 3 of 3 ---
Jacks Mountain Refractories Company   Kiln Standard KS-14 Rev 6   Controlled copy when viewed on the kiln page
Page 3
5. Rejection
5.1 Brick with a corner crack, lamination or loose edge longer than 6 mm are taken off before the car enters the dryer.
The setter records the shape, mix and die cavity.
Rev.
Date
Change
4
14 Sep 2021
Kiln 3 added.
5
11 Mar 2024
Deck overhang rule, clause 2.5.
6
3 Aug 2026
Robot setting on Press 7 added. Table 1 pitches restated in millimetres.
```

## LR-26-118\_green\_handling\_tests.pdf

[Open the file](inputs/LR-26-118_green_handling_tests.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Jacks Mountain Refractories Company   LR-26-118   30 Oct 2026
Page 1
Ceramic Laboratory Report LR-26-118
Handling tests on green brick, Press 7 mixes
Issued 30 October 2026. H. Ivanova, Laboratory Manager. Copies: R. Li, B. Palmer, R. Fisher
1. Why this was done
Automation Engineering asked for figures on how hard a green brick may be pressed on its faces and how well
gripper pads hold it. The five mixes released to the Press 7 setting robot were tested between 12 and 27 October. All
brick were taken from the outfeed within twenty minutes of pressing.
2. Face pressure at first damage
A brick was held upright and loaded across its two 115 mm high end faces between 40 x 60 mm platens faced with 10
mm rubber. Load was raised in 0.02 MPa steps and held for five seconds. The figure recorded is the pressure at
which the first lamination, corner crack or crushed patch could be seen under a x10 glass. Twelve brick per mix.
Values in MPa.
Mix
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
Mean
Lowest
LW-162
0.18
0.20
0.22
0.17
0.18
0.22
0.15
0.20
0.19
0.19
0.16
0.19
0.19
0.15
SD-227
0.61
0.51
0.57
0.55
0.55
0.61
0.61
0.49
0.59
0.55
0.55
0.47
0.56
0.47
HA-70
0.70
0.78
0.70
0.74
0.70
0.76
0.66
0.76
0.74
0.72
0.76
0.80
0.73
0.66
MC-12
0.94
0.94
0.98
0.92
0.92
1.00
1.02
0.92
0.94
0.92
0.88
0.90
0.94
0.88
MCR-60
0.49
0.49
0.47
0.49
0.51
0.53
0.47
0.47
0.41
0.53
0.43
0.49
0.48
0.41
The large 229.5 x 115 mm faces were not tested. House practice since the Press 2 pick-off work in 2019 is to keep
steady handling pressure at or below one half of the lowest value observed. The laboratory sees no reason to change
that for these mixes. Damage in LW-162 does not show on the surface until the brick is dried.
3. Friction of pad materials
The pad was pressed against an end face at 0.10 MPa and the brick was pulled in the plane of the face until it
slipped. "New" is a clean pad on a brushed face. "As run" is the same pad after 500 closures on unbrushed brick from
the same mix, not cleaned. Ten pulls each. Static coefficient.
Pad
Mix
New, mean
As run, mean
As run, lowest
JP-1
LW-162
0.71
0.54
0.50
JP-1
SD-227
0.74
0.56
0.52
JP-1
HA-70
0.73
0.54
0.50
JP-1
MC-12
0.49
0.34
0.31
JP-1
MCR-60
0.68
0.50
0.46
JP-2
LW-162
0.60
0.48
0.44
JP-2
SD-227
0.63
0.49
0.45
JP-2
HA-70
0.61
0.47
0.44
JP-2
MC-12
0.41
0.30
0.27
JP-2
MCR-60
0.58
0.45
0.41
JP-3
LW-162
0.66
0.50
0.46
JP-3
SD-227
0.68
0.52
0.48
JP-3
HA-70
0.66
0.50
0.46

--- page 2 of 2 ---
Jacks Mountain Refractories Company   LR-26-118   30 Oct 2026
Page 2
Pad
Mix
New, mean
As run, mean
As run, lowest
JP-3
MC-12
0.45
0.32
0.29
JP-3
MCR-60
0.62
0.47
0.43
JP-4
LW-162
0.70
0.54
0.50
JP-4
SD-227
0.74
0.55
0.52
JP-4
HA-70
0.72
0.54
0.50
JP-4
MC-12
0.49
0.34
0.31
JP-4
MCR-60
0.67
0.50
0.46
JP numbers are tool room stock numbers. Friction did not change by more than 0.02 between 0.05 and 0.30 MPa.
JP-3 had begun to tear at the edges by the end of 500 closures on SD-227 and HA-70.
4. Corner and edge condition
Pads that bear within 5 mm of an edge chipped the corner in 7 of 60 trials on MCR-60. With the pad held at least 10
mm inside the top and bottom edges there was no corner damage in any mix. On end faces narrower than the pad, a
pad that overhung both long edges evenly did no harm at these pressures.
5. Attitude
Brick gripped with the pads centred on the mid-height of the end faces hung level. With the pads 20 mm above
mid-height the brick still hung level. With the pads 20 mm below, two in ten MC-12 brick rolled about the pads when
the fixture was jogged.
Samples are kept until 31 January 2027. Raw sheets are in lab book 88, pages 31 to 46.
```

## P7\_air\_drop\_log.csv

[Open the file](inputs/P7_air_drop_log.csv) · CSV table, 55 KB

| # Logger AL-22 | Press 7 robot air drop | upstream of cell filter-regulator. 5-minute records. Gauge pressure. |
|---|---|---|
| time | avg\_psig | min\_psig |
| 2026-11-02 00:00 | 87.8 | 86.3 |
| 2026-11-02 00:05 | 88.2 | 86.7 |
| 2026-11-02 00:10 | 88.3 | 87.2 |
| 2026-11-02 00:15 | 86.7 | 85.6 |
| 2026-11-02 00:20 | 87.4 | 86.1 |
| 2026-11-02 00:25 | 87.5 | 85.3 |
| 2026-11-02 00:30 | 87.2 | 85.6 |
| 2026-11-02 00:35 | 88.4 | 87.8 |
| 2026-11-02 00:40 | 88.7 | 87.7 |
| 2026-11-02 00:45 | 88.8 | 87.2 |
| 2026-11-02 00:50 | 88.1 | 86.6 |
| 2026-11-02 00:55 | 88.0 | 86.5 |
| 2026-11-02 01:00 | 87.7 | 85.9 |
| 2026-11-02 01:05 | 86.9 | 84.9 |
| 2026-11-02 01:10 | 89.4 | 88.3 |
| 2026-11-02 01:15 | 89.0 | 88.1 |
| 2026-11-02 01:20 | 87.6 | 85.8 |
| 2026-11-02 01:25 | 86.3 | 85.0 |
| 2026-11-02 01:30 | 88.0 | 85.8 |
| 2026-11-02 01:35 | 88.9 | 87.6 |
| 2026-11-02 01:40 | 89.3 | 86.7 |
| 2026-11-02 01:45 | 89.4 | 87.5 |
| 2026-11-02 01:50 | 87.6 | 86.8 |
| 2026-11-02 01:55 | 88.6 | 87.1 |
| 2026-11-02 02:00 | 87.8 | 86.7 |
| 2026-11-02 02:05 | 88.2 | 87.2 |
| 2026-11-02 02:10 | 88.6 | 87.7 |
| 2026-11-02 02:15 | 88.3 | 88.3 |
| 2026-11-02 02:20 | 87.5 | 85.7 |
| 2026-11-02 02:25 | 88.5 | 86.8 |
| 2026-11-02 02:30 | 87.7 | 87.4 |
| 2026-11-02 02:35 | 87.4 | 85.6 |
| 2026-11-02 02:40 | 87.2 | 86.6 |
| 2026-11-02 02:45 | 88.5 | 86.8 |
| 2026-11-02 02:50 | 88.3 | 87.8 |
| 2026-11-02 02:55 | 88.4 | 87.1 |
| 2026-11-02 03:00 | 87.3 | 86.1 |
| 2026-11-02 03:05 | 88.1 | 86.6 |
| 2026-11-02 03:10 | 88.3 | 86.6 |
| 2026-11-02 03:15 | 88.1 | 86.1 |
| 2026-11-02 03:20 | 88.5 | 87.7 |
| 2026-11-02 03:25 | 87.9 | 85.7 |
| 2026-11-02 03:30 | 89.6 | 89.0 |
| 2026-11-02 03:35 | 88.4 | 87.4 |
| 2026-11-02 03:40 | 87.2 | 87.0 |
| 2026-11-02 03:45 | 87.5 | 86.7 |
| 2026-11-02 03:50 | 88.3 | 87.1 |
| 2026-11-02 03:55 | 88.5 | 87.2 |
| 2026-11-02 04:00 | 87.4 | 86.9 |
| 2026-11-02 04:05 | 88.0 | 85.9 |
| 2026-11-02 04:10 | 88.0 | 86.4 |
| 2026-11-02 04:15 | 88.4 | 86.0 |
| 2026-11-02 04:20 | 88.2 | 87.7 |
| 2026-11-02 04:25 | 88.0 | 87.1 |
| 2026-11-02 04:30 | 87.0 | 84.2 |
| 2026-11-02 04:35 | 87.3 | 85.8 |
| 2026-11-02 04:40 | 87.9 | 85.8 |
| 2026-11-02 04:45 | 88.4 | 87.0 |

… (1,958 more rows in the original file)

## P7\_green\_dimension\_log.csv

[Open the file](inputs/P7_green_dimension_log.csv) · CSV table, 54 KB

| time | item | mix | die\_set | stroke\_no | cavity | length\_mm | height\_mm | weight\_kg |
|---|---|---|---|---|---|---|---|---|
| 2026-11-04 07:12:00 | 7-2003 | MC-12 | D-114 | 36894 | A | 229.7 | 115.1 | 6.11 |
| 2026-11-04 07:12:00 | 7-2003 | MC-12 | D-114 | 36894 | B | 228.9 | 114.9 | 6.05 |
| 2026-11-04 07:12:08 | 7-2003 | MC-12 | D-114 | 36895 | A | 230.2 | 114.9 | 6.15 |
| 2026-11-04 07:12:08 | 7-2003 | MC-12 | D-114 | 36895 | B | 228.8 | 115.1 | 6.05 |
| 2026-11-04 07:12:17 | 7-2003 | MC-12 | D-114 | 36896 | A | 230.0 | 115.5 | 6.09 |
| 2026-11-04 07:12:17 | 7-2003 | MC-12 | D-114 | 36896 | B | 228.6 | 114.9 | 6.10 |
| 2026-11-04 07:12:25 | 7-2003 | MC-12 | D-114 | 36897 | A | 229.9 | 114.9 | 6.10 |
| 2026-11-04 07:12:25 | 7-2003 | MC-12 | D-114 | 36897 | B | 229.1 | 115.2 | 6.13 |
| 2026-11-04 07:12:34 | 7-2003 | MC-12 | D-114 | 36898 | A | 230.3 | 115.2 | 6.13 |
| 2026-11-04 07:12:34 | 7-2003 | MC-12 | D-114 | 36898 | B | 228.5 | 115.4 | 6.13 |
| 2026-11-04 07:12:42 | 7-2003 | MC-12 | D-114 | 36899 | A | 230.0 | 115.2 | 6.08 |
| 2026-11-04 07:12:42 | 7-2003 | MC-12 | D-114 | 36899 | B | 228.5 | 115.4 | 6.12 |
| 2026-11-04 07:12:51 | 7-2003 | MC-12 | D-114 | 36900 | A | 229.9 | 115.0 | 6.15 |
| 2026-11-04 07:12:51 | 7-2003 | MC-12 | D-114 | 36900 | B | 229.0 | 114.9 | 6.10 |
| 2026-11-04 07:13:00 | 7-2003 | MC-12 | D-114 | 36901 | A | 229.7 | 115.0 | 6.07 |
| 2026-11-04 07:13:00 | 7-2003 | MC-12 | D-114 | 36901 | B | 229.0 | 114.6 | 6.14 |
| 2026-11-04 07:13:08 | 7-2003 | MC-12 | D-114 | 36902 | A | 229.5 | 115.3 | 6.16 |
| 2026-11-04 07:13:08 | 7-2003 | MC-12 | D-114 | 36902 | B | 228.4 | 115.2 | 6.13 |
| 2026-11-04 07:13:17 | 7-2003 | MC-12 | D-114 | 36903 | A | 230.1 | 115.3 | 6.16 |
| 2026-11-04 07:13:17 | 7-2003 | MC-12 | D-114 | 36903 | B | 228.9 | 115.2 | 6.11 |
| 2026-11-04 07:13:25 | 7-2003 | MC-12 | D-114 | 36904 | A | 230.2 | 114.9 | 6.10 |
| 2026-11-04 07:13:25 | 7-2003 | MC-12 | D-114 | 36904 | B | 228.6 | 115.0 | 6.09 |
| 2026-11-04 07:13:34 | 7-2003 | MC-12 | D-114 | 36905 | A | 230.0 | 115.2 | 6.17 |
| 2026-11-04 07:13:34 | 7-2003 | MC-12 | D-114 | 36905 | B | 229.0 | 115.1 | 6.16 |
| 2026-11-04 07:13:42 | 7-2003 | MC-12 | D-114 | 36906 | A | 230.0 | 114.8 | 6.11 |
| 2026-11-04 07:13:42 | 7-2003 | MC-12 | D-114 | 36906 | B | 228.5 | 115.2 | 6.08 |
| 2026-11-04 07:13:51 | 7-2003 | MC-12 | D-114 | 36907 | A | 229.8 | 115.1 | 6.14 |
| 2026-11-04 07:13:51 | 7-2003 | MC-12 | D-114 | 36907 | B | 228.4 | 115.1 | 6.10 |
| 2026-11-04 07:14:00 | 7-2003 | MC-12 | D-114 | 36908 | A | 229.9 | 115.0 | 6.05 |
| 2026-11-04 07:14:00 | 7-2003 | MC-12 | D-114 | 36908 | B | 229.0 | 114.9 | 6.14 |
| 2026-11-04 07:14:08 | 7-2003 | MC-12 | D-114 | 36909 | A | 229.9 | 114.8 | 6.08 |
| 2026-11-04 07:14:08 | 7-2003 | MC-12 | D-114 | 36909 | B | 229.1 | 115.2 | 6.09 |
| 2026-11-04 07:14:17 | 7-2003 | MC-12 | D-114 | 36910 | A | 230.0 | 115.1 | 6.16 |
| 2026-11-04 07:14:17 | 7-2003 | MC-12 | D-114 | 36910 | B | 229.0 | 115.6 | 6.12 |
| 2026-11-04 07:14:25 | 7-2003 | MC-12 | D-114 | 36911 | A | 229.8 | 114.6 | 6.15 |
| 2026-11-04 07:14:25 | 7-2003 | MC-12 | D-114 | 36911 | B | 228.8 | 115.0 | 6.13 |
| 2026-11-04 07:14:34 | 7-2003 | MC-12 | D-114 | 36912 | A | 230.0 | 115.0 | 6.20 |
| 2026-11-04 07:14:34 | 7-2003 | MC-12 | D-114 | 36912 | B | 228.7 | 115.1 | 6.15 |
| 2026-11-04 07:14:42 | 7-2003 | MC-12 | D-114 | 36913 | A | 230.2 | 115.4 | 6.13 |
| 2026-11-04 07:14:42 | 7-2003 | MC-12 | D-114 | 36913 | B | 228.8 | 114.9 | 6.11 |
| 2026-11-04 07:14:51 | 7-2003 | MC-12 | D-114 | 36914 | A | 230.0 | 114.8 | 6.20 |
| 2026-11-04 07:14:51 | 7-2003 | MC-12 | D-114 | 36914 | B | 229.2 | 115.0 | 6.14 |
| 2026-11-04 07:15:00 | 7-2003 | MC-12 | D-114 | 36915 | A | 229.8 | 114.9 | 6.15 |
| 2026-11-04 07:15:00 | 7-2003 | MC-12 | D-114 | 36915 | B | 229.2 | 114.9 | 6.09 |
| 2026-11-04 07:15:08 | 7-2003 | MC-12 | D-114 | 36916 | A | 230.1 | 114.9 | 6.11 |
| 2026-11-04 07:15:08 | 7-2003 | MC-12 | D-114 | 36916 | B | 229.2 | 115.0 | 6.17 |
| 2026-11-04 07:15:17 | 7-2003 | MC-12 | D-114 | 36917 | A | 229.5 | 114.6 | 6.13 |
| 2026-11-04 07:15:17 | 7-2003 | MC-12 | D-114 | 36917 | B | 229.0 | 115.2 | 6.13 |
| 2026-11-04 07:15:25 | 7-2003 | MC-12 | D-114 | 36918 | A | 229.9 | 115.0 | 6.08 |
| 2026-11-04 07:15:25 | 7-2003 | MC-12 | D-114 | 36918 | B | 228.7 | 114.8 | 6.11 |
| 2026-11-04 07:15:34 | 7-2003 | MC-12 | D-114 | 36919 | A | 230.2 | 115.0 | 6.05 |
| 2026-11-04 07:15:34 | 7-2003 | MC-12 | D-114 | 36919 | B | 229.0 | 114.8 | 6.14 |
| 2026-11-04 07:15:42 | 7-2003 | MC-12 | D-114 | 36920 | A | 230.2 | 115.2 | 6.08 |
| 2026-11-04 07:15:42 | 7-2003 | MC-12 | D-114 | 36920 | B | 229.4 | 114.9 | 6.12 |
| 2026-11-04 07:15:51 | 7-2003 | MC-12 | D-114 | 36921 | A | 230.3 | 115.0 | 6.13 |
| 2026-11-04 07:15:51 | 7-2003 | MC-12 | D-114 | 36921 | B | 229.0 | 114.8 | 6.10 |
| 2026-11-04 07:16:00 | 7-2003 | MC-12 | D-114 | 36922 | A | 229.8 | 115.0 | 6.16 |
| 2026-11-04 07:16:00 | 7-2003 | MC-12 | D-114 | 36922 | B | 229.0 | 115.1 | 6.10 |
| 2026-11-04 07:16:08 | 7-2003 | MC-12 | D-114 | 36923 | A | 230.5 | 115.0 | 6.15 |

… (781 more rows in the original file)

## P7\_pick\_station.dxf

[Open the file](inputs/P7_pick_station.dxf) · CAD drawing (DXF), 74 KB

```
Drawing with 47 objects on the layers 0, Defpoints, OUTLINE, CENTRE, HIDDEN, DIM, TEXT, BRICK
Text in the drawing:
PICK CENTRE
PLAN. 9 x 4-1/2 x 3 BRICK SHOWN
SIDE RAILS
TRAVEL
SECTION AT PICK CENTRE, 9 INCH
BELT TOP 850 ABOVE FLOOR
SECTION AT PICK CENTRE, 13-1/2 INCH
NOTES
1. TILTER STANDS BRICK ON EDGE, LENGTH ACROSS BELT, CENTRED WITHIN 1.0.
2. SERVO INDEXED BELT. PITCH AND COUNT ARE SET BY RECIPE, 60 TO 200 PITCH, 1 TO 6 BRICK.
3. NO FRAME, RAIL OR SENSOR WITHIN 300 OF BELT CENTRE ABOVE BELT TOP IN THE PICK AREA.
4. NEXT GROUP WAITS AT LEAST 120 CLEAR OF THE GROUP BEING PICKED.
DRAWING P7-LAY-014  REV C   PRESS 7 PICK STATION   MM   J. PARKER  14 OCT 2026
```

## P7\_robot\_commissioning\_2026-10-22.pdf

[Open the file](inputs/P7_robot_commissioning_2026-10-22.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Jacks Mountain Refractories Company   Cell 7-R1 commissioning   23 Oct 2026
Page 1
Press 7 setting robot: commissioning record
Cell 7-R1, Corvane CV-60/2.55, serial 60-25-01187. Recorded 20 to 22 October 2026 by J. Parker, Controls. Test
tool: steel frame with bolt-on weights, 60.0 kg in all, centre of gravity 180 mm below the flange.
1. Set position check
The test tool was driven to 24 points over both packs and all eight course heights. Largest error in plan, including belt
position at the pick station: 1.5 mm. Largest error in height: 1.1 mm.
2. Cycle time
Pick station to car and back, empty belt, production speed. Each figure is the mean of one full pass of a course in the
program order. Dwell for clamp and release is included at 0.4 s each.
Run
Pack
Course
Cycle (s)
1
1
1
15.9
2
1
2
15.6
3
1
3
15.5
4
1
5
15.0
5
1
7
14.7
6
1
8
14.5
7
2
1
15.8
8
2
2
15.2
9
2
4
15.1
10
2
5
14.9
11
2
7
14.4
12
2
8
14.6
Mean
15.1
Cycle time did not depend on load between 35 and 60 kg. The controller was already at its jerk limit on the short
moves.
3. Accelerations at the load
Accelerometer fixed at the centre of gravity of the test tool. Peak of each run after a 40 Hz low-pass filter. Gravity is
taken out. Vertical runs are the downward move being arrested.
Condition
Direction
Run 1 (m/s2)
Run 2 (m/s2)
Run 3 (m/s2)
Production path, full cycle
Horizontal
3.4
3.6
3.5
Production path, full cycle
Vertical
2.3
2.5
2.4
Protective stop (category 1), gate opened
Horizontal
4.9
5.1
5.0
Protective stop (category 1), gate opened
Vertical
3.3
3.4
3.2
Emergency stop (category 0), worst of path
Horizontal
6.6
6.8
6.5
Emergency stop (category 0), worst of path
Vertical
4.4
4.6
4.5
Runs were taken one direction at a time. The emergency stop during the swing from belt to car, where the arm is also
coming down, was not recorded separately.

--- page 2 of 2 ---
Jacks Mountain Refractories Company   Cell 7-R1 commissioning   23 Oct 2026
Page 2
4. Services at the arm
Valve terminal VT-71 is on the forearm. Four 5/2 double solenoid stations are free. One 0 to 10 V analogue output
and sixteen inputs are free and wired to the wrist plug. Supply is the Press 7 drop through the cell filter-regulator.
Signed: J. Parker, 23 October 2026
```

## P7\_shape\_schedule\_2026-11.xlsx

[Open the file](inputs/P7_shape_schedule_2026-11.xlsx) · Excel workbook, 9 KB

**Sheet: Press 7 items**

| Press 7 shape schedule - items released to the setting robot |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Planning sheet PS-7, issue of 9 November 2026. B. Palmer. Green (as-pressed) sizes in millimetres. Brick name sizes are fired inches. |   |   |   |   |   |   |   |   |   |   |
| Item | Shape | Mix | Green length L (mm) | Green height on edge H (mm) | Thickness, head (mm) | Thickness, small (mm) | Taper runs | Cavities per stroke | Strokes per minute | Pieces planned FY2027 |
| 7-1001 | 9 x 4-1/2 x 2-1/2 Straight | SD-227 | 229.5 | 115 | 64 | 64 | none | 2 | 8 | 412000 |
| 7-1002 | 9 x 4-1/2 x 2-1/2 Straight | HA-70 | 229.5 | 115 | 64 | 64 | none | 2 | 8 | 286000 |
| 7-1003 | 9 x 4-1/2 x 2-1/2 Straight | MC-12 | 229.5 | 115 | 64 | 64 | none | 2 | 8 | 158000 |
| 7-1004 | 9 x 4-1/2 x 2-1/2 Straight | LW-162 | 229.5 | 115 | 64 | 64 | none | 2 | 8 | 96000 |
| 7-1011 | 9 x 4-1/2 x 2-1/2 No. 1 Arch | SD-227 | 229.5 | 115 | 64 | 54.5 | across 115 | 2 | 8 | 88000 |
| 7-1012 | 9 x 4-1/2 x 2-1/2 No. 1 Arch | HA-70 | 229.5 | 115 | 64 | 54.5 | across 115 | 2 | 8 | 61000 |
| 7-1021 | 9 x 4-1/2 x 2-1/2 No. 2 Arch | SD-227 | 229.5 | 115 | 64 | 44.5 | across 115 | 2 | 8 | 34000 |
| 7-1024 | 9 x 4-1/2 x 2-1/2 No. 2 Arch | LW-162 | 229.5 | 115 | 64 | 44.5 | across 115 | 2 | 8 | 12000 |
| 7-1031 | 9 x 4-1/2 x 2-1/2 No. 1 Wedge | SD-227 | 229.5 | 115 | 64 | 48 | along 229.5 | 2 | 8 | 79000 |
| 7-1032 | 9 x 4-1/2 x 2-1/2 No. 1 Wedge | HA-70 | 229.5 | 115 | 64 | 48 | along 229.5 | 2 | 8 | 54000 |
| 7-1033 | 9 x 4-1/2 x 2-1/2 No. 1 Wedge | MC-12 | 229.5 | 115 | 64 | 48 | along 229.5 | 2 | 8 | 47000 |
| 7-1041 | 9 x 4-1/2 x 2-1/2 No. 2 Wedge | SD-227 | 229.5 | 115 | 64 | 38 | along 229.5 | 2 | 8 | 31000 |
| 7-1043 | 9 x 4-1/2 x 2-1/2 No. 2 Wedge | MC-12 | 229.5 | 115 | 64 | 38 | along 229.5 | 2 | 8 | 22000 |
| 7-1044 | 9 x 4-1/2 x 2-1/2 No. 2 Wedge | LW-162 | 229.5 | 115 | 64 | 38 | along 229.5 | 2 | 8 | 15000 |
| 7-2001 | 9 x 4-1/2 x 3 Straight | SD-227 | 229.5 | 115 | 76.5 | 76.5 | none | 2 | 7 | 203000 |
| 7-2002 | 9 x 4-1/2 x 3 Straight | HA-70 | 229.5 | 115 | 76.5 | 76.5 | none | 2 | 7 | 174000 |
| 7-2003 | 9 x 4-1/2 x 3 Straight | MC-12 | 229.5 | 115 | 76.5 | 76.5 | none | 2 | 7 | 221000 |
| 7-2004 | 9 x 4-1/2 x 3 Straight | LW-162 | 229.5 | 115 | 76.5 | 76.5 | none | 2 | 7 | 41000 |
| 7-2005 | 9 x 4-1/2 x 3 Straight | MCR-60 | 229.5 | 115 | 76.5 | 76.5 | none | 2 | 7 | 118000 |
| 7-2013 | 9 x 4-1/2 x 3 No. 1 Arch | MC-12 | 229.5 | 115 | 76.5 | 70 | across 115 | 2 | 7 | 66000 |
| 7-2015 | 9 x 4-1/2 x 3 No. 1 Arch | MCR-60 | 229.5 | 115 | 76.5 | 70 | across 115 | 2 | 7 | 39000 |
| 7-2033 | 9 x 4-1/2 x 3 No. 1 Wedge | MC-12 | 229.5 | 115 | 76.5 | 63.5 | along 229.5 | 2 | 7 | 58000 |
| 7-2035 | 9 x 4-1/2 x 3 No. 1 Wedge | MCR-60 | 229.5 | 115 | 76.5 | 63.5 | along 229.5 | 2 | 7 | 27000 |
| 7-3002 | 13-1/2 x 4-1/2 x 3 Straight | HA-70 | 344 | 115 | 76.5 | 76.5 | none | 2 | 4 | 36000 |
| 7-3003 | 13-1/2 x 4-1/2 x 3 Straight | MC-12 | 344 | 115 | 76.5 | 76.5 | none | 2 | 4 | 72000 |
| 7-3005 | 13-1/2 x 4-1/2 x 3 Straight | MCR-60 | 344 | 115 | 76.5 | 76.5 | none | 2 | 4 | 44000 |
| 7-3033 | 13-1/2 x 4-1/2 x 3 No. 1 Wedge | MC-12 | 344 | 115 | 76.5 | 63.5 | along 344 | 2 | 4 | 29000 |
| 7-3035 | 13-1/2 x 4-1/2 x 3 No. 1 Wedge | MCR-60 | 344 | 115 | 76.5 | 63.5 | along 344 | 2 | 4 | 16000 |
| Total |   |   |   |   |   |   |   |   |   | 2539000 |
| "Taper runs across 115": the 115 mm dimension goes from head thickness at one edge to small thickness at the other. The end faces are trapezoids. |   |   |   |   |   |   |   |   |   |   |
| "Taper runs along" the length: one end face is head thickness, the other is small thickness. |   |   |   |   |   |   |   |   |   |   |
| Tapers are central. The two end faces of every item are square to the length. |   |   |   |   |   |   |   |   |   |   |
| Tilter sets every item on edge (115 mm vertical). Arches come off the tilter standing on the thick edge. |   |   |   |   |   |   |   |   |   |   |
| Keys, skews and bullnose stay on Press 4 and Press 2. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Mixes**

| Mixes run on Press 7 |   |   |   |   |   |
|---|---|---|---|---|---|
| Green bulk density is the mean of the last twelve shift checks. |   |   |   |   |   |
| Mix | Trade name | Type | Green bulk density (g/cm3) | Usual brick temperature off press (C) | Remarks |
| LW-162 | Hearthrock LW | Lightweight fireclay | 1.62 | 22 | Soft off the press. No hand stacking over 4 high before drying. |
| SD-227 | Juniata SD | Superduty fireclay | 2.27 | 24 |   |
| HA-70 | Aughwick 70 | 70% alumina | 2.58 | 24 |   |
| MC-12 | Shirley MC-12 | Magnesia-carbon, resin bonded, 12% flake graphite | 3.02 | 46 | Warm mixed. Leaves black dust on everything. |
| MCR-60 | Blacklog MCR | Magnesia-chrome, direct-bonded grade | 3.14 | 25 | Edges friable until fired. |

## Preferred\_components\_EOAT\_2026.xlsx

[Open the file](inputs/Preferred_components_EOAT_2026.xlsx) · Excel workbook, 16 KB

**Sheet: Guided cylinders**

| Guided cylinders, Tarrant Pneumatics TG series (double acting, twin guide rods, magnetic piston) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Guide rods lie one above the other in the H direction. Plug ports on both W faces and on the end cap. Working pressure 0.1 to 1.0 MPa. Wiper option -W adds 0.05 kg and \$31. |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Bore (mm) | Stroke (mm) | Rod dia. (mm) | Body width W (mm) | Body height H (mm) | Body length, retracted, less plate (mm) | Front plate thickness (mm) | Mass (kg) | Max. moment on plate about W axis (N.m) | Body mounting, top (W x length pitch, mm) | Front plate tapped holes (W x H pitch, mm) | Price (USD) |
| TG25-20 | 25 | 20 | 10 | 42 | 93 | 64 | 10 | 0.9 | 26 | 4 x M6, 30 x 60 | 4 x M6, 28 x 78 | 176 |
| TG25-30 | 25 | 30 | 10 | 42 | 93 | 74 | 10 | 0.98 | 26 | 4 x M6, 30 x 60 | 4 x M6, 28 x 78 | 182 |
| TG25-50 | 25 | 50 | 10 | 42 | 93 | 94 | 10 | 1.14 | 21 | 4 x M6, 30 x 60 | 4 x M6, 28 x 78 | 194 |
| TG32-20 | 32 | 20 | 12 | 48 | 112 | 70 | 12 | 1.43 | 45 | 4 x M8, 34 x 66 | 4 x M8, 32 x 94 | 209 |
| TG32-30 | 32 | 30 | 12 | 48 | 112 | 80 | 12 | 1.55 | 45 | 4 x M8, 34 x 66 | 4 x M8, 32 x 94 | 215 |
| TG32-50 | 32 | 50 | 12 | 48 | 112 | 100 | 12 | 1.79 | 37 | 4 x M8, 34 x 66 | 4 x M8, 32 x 94 | 227 |
| TG40-20 | 40 | 20 | 16 | 54 | 120 | 75 | 12 | 1.75 | 72 | 4 x M8, 40 x 72 | 4 x M8, 36 x 100 | 250 |
| TG40-30 | 40 | 30 | 16 | 54 | 120 | 85 | 12 | 1.9 | 72 | 4 x M8, 40 x 72 | 4 x M8, 36 x 100 | 256 |
| TG40-50 | 40 | 50 | 16 | 54 | 120 | 105 | 12 | 2.2 | 59 | 4 x M8, 40 x 72 | 4 x M8, 36 x 100 | 268 |
| TG50-20 | 50 | 20 | 20 | 64 | 148 | 80 | 16 | 3.05 | 118 | 4 x M10, 46 x 90 | 4 x M10, 44 x 124 | 346 |
| TG50-30 | 50 | 30 | 20 | 64 | 148 | 90 | 16 | 3.25 | 118 | 4 x M10, 46 x 90 | 4 x M10, 44 x 124 | 352 |
| TG50-50 | 50 | 50 | 20 | 64 | 148 | 110 | 16 | 3.65 | 97 | 4 x M10, 46 x 90 | 4 x M10, 44 x 124 | 364 |
| TG63-20 | 63 | 20 | 20 | 78 | 162 | 84 | 16 | 4.07 | 165 | 4 x M10, 58 x 100 | 4 x M10, 54 x 138 | 433 |
| TG63-30 | 63 | 30 | 20 | 78 | 162 | 94 | 16 | 4.33 | 165 | 4 x M10, 58 x 100 | 4 x M10, 54 x 138 | 439 |
| TG63-50 | 63 | 50 | 20 | 78 | 162 | 114 | 16 | 4.85 | 135 | 4 x M10, 58 x 100 | 4 x M10, 54 x 138 | 451 |

**Sheet: Compact cylinders**

| Compact cylinders, Tarrant TC series (double acting, magnetic piston) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Unguided. Rod is not to carry side load or moment. |   |   |   |   |   |   |   |
| Part no. | Bore (mm) | Stroke (mm) | Body square (mm) | Body length (mm) | Mass (kg) | Side load allowed | Price (USD) |
| TC25-15 | 25 | 15 | 40 | 48 | 0.22 | none | 43 |
| TC25-30 | 25 | 30 | 40 | 63 | 0.3 | none | 48 |
| TC32-15 | 32 | 15 | 46 | 48 | 0.31 | none | 49 |
| TC32-30 | 32 | 30 | 46 | 63 | 0.4 | none | 54 |
| TC40-15 | 40 | 15 | 55 | 51 | 0.43 | none | 57 |
| TC40-30 | 40 | 30 | 55 | 66 | 0.55 | none | 62 |
| TC50-15 | 50 | 15 | 66 | 54 | 0.61 | none | 71 |
| TC50-30 | 50 | 30 | 66 | 69 | 0.76 | none | 76 |
| TC63-15 | 63 | 15 | 77 | 59 | 0.85 | none | 93 |
| TC63-30 | 63 | 30 | 77 | 74 | 1.04 | none | 98 |
| TC80-15 | 80 | 15 | 98 | 67 | 1.44 | none | 126 |
| TC80-30 | 80 | 30 | 98 | 82 | 1.68 | none | 131 |

**Sheet: Linear guides**

| Profile rail guides, Orrin Linear |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Moments are static permissible for one carriage. Scraper seal kit suits abrasive dust. |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Rail width (mm) | Assembled height (mm) | Carriage W x L (mm) | Mass | Permissible pitch moment Mp (N.m) | Permissible roll moment Mr (N.m) | Permissible yaw moment My (N.m) | Price (USD) |
| OL12-C | Carriage, size 12 | 12 | 13 | 27 x 35 | 0.04 kg | 13 | 22 | 13 | 34 |
| OL15-C | Carriage, size 15 | 15 | 24 | 47 x 57 | 0.19 kg | 68 | 95 | 68 | 41 |
| OL20-C | Carriage, size 20 | 20 | 30 | 63 x 75 | 0.41 kg | 155 | 220 | 155 | 57 |
| OL25-C | Carriage, size 25 | 23 | 36 | 70 x 84 | 0.62 kg | 265 | 390 | 265 | 71 |
| OL12-R | Rail, size 12 | 12 |   |   | 0.65 kg/m |   |   |   | 62 /m |
| OL15-R | Rail, size 15 | 15 |   |   | 1.45 kg/m |   |   |   | 54 /m |
| OL20-R | Rail, size 20 | 20 |   |   | 2.20 kg/m |   |   |   | 66 /m |
| OL25-R | Rail, size 25 | 23 |   |   | 3.10 kg/m |   |   |   | 81 /m |
| OLxx-SK | Scraper seal kit, per carriage |   |   |   | 0.01 kg |   |   |   | 12 |

**Sheet: Grippers**

| Parallel grippers, Tarrant TP series |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Grip force at 0.6 MPa with fingers at the length shown. |   |   |   |   |   |   |   |
| Part no. | Stroke per jaw (mm) | Grip force (N) | At finger length (mm) | Max. finger length (mm) | Body W x H x L (mm) | Mass (kg) | Price (USD) |
| TP64 | 6 | 420 | 50 | 80 | 36 x 49 x 73 | 0.28 | 388 |
| TP100 | 10 | 1150 | 80 | 125 | 50 x 73 x 112 | 0.93 | 612 |
| TP160 | 16 | 2900 | 100 | 180 | 70 x 109 x 176 | 3.1 | 1040 |
| TW80 | 80 | 610 | 100 | 160 | 96 x 62 x 260 | 3.4 | 1185 |
| TW150 | 150 | 640 | 100 | 180 | 96 x 62 x 410 | 5.2 | 1490 |

**Sheet: Pads**

| Gripper pad sheet stock, 300 x 600 mm |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pads are cut to size and bonded to a backing strip. Compressive stress is for a 40 x 60 mm pad at the deflection shown. Price per sheet. Friction: see laboratory report LR-26-118. |   |   |   |   |   |   |   |   |   |   |
| Stock no. | Material | Thickness (mm) | Stress at 5% (MPa) | Stress at 10% (MPa) | Stress at 20% (MPa) | Stress at 30% (MPa) | Stress at 40% (MPa) | Max. working deflection (%) | Typical life on abrasive brick (picks) | Price (USD/sheet) |
| JP-1 | Natural rubber, 40 Shore A, solid | 10 | 0.12 | 0.26 | 0.62 | 1.15 | not given | 40 | 120000 | 64 |
| JP-2 | Cast polyurethane, 60 Shore A, solid | 10 | 0.3 | 0.66 | 1.6 | 3.1 | not given | 30 | 400000 | 92 |
| JP-3 | Closed-cell neoprene foam | 12 | 0.012 | 0.022 | 0.048 | 0.085 | 0.135 | 50 | 15000 | 28 |
| JP-4 | Laminate: 3 mm natural rubber 40 Shore A face on 9 mm microcellular urethane | 12 | 0.013 | 0.026 | 0.056 | 0.1 | 0.17 | 50 | 90000 | 118 |

**Sheet: Plate and profile**

| Plate and profile held in tool room stores |   |   |   |   |
|---|---|---|---|---|
| 6061-T6: density 2.70 g/cm3, yield 276 MPa, E 69 GPa. 7075-T6: 2.81, 503 MPa, 72 GPa. A36: 7.85, 250 MPa, 200 GPa. |   |   |   |   |
| Stock no. | Description | Thickness / section (mm) | Mass | Price (USD) |
| AL61-08 | 6061-T6 plate | 8 | 21.6 kg/m2 | 128 /m2 |
| AL61-10 | 6061-T6 plate | 10 | 27.0 kg/m2 | 157 /m2 |
| AL61-12 | 6061-T6 plate | 12 | 32.4 kg/m2 | 188 /m2 |
| AL61-15 | 6061-T6 plate | 15 | 40.5 kg/m2 | 236 /m2 |
| AL61-20 | 6061-T6 plate | 20 | 54.0 kg/m2 | 311 /m2 |
| AL75-06 | 7075-T6 plate | 6 | 16.9 kg/m2 | 196 /m2 |
| AL75-08 | 7075-T6 plate | 8 | 22.5 kg/m2 | 255 /m2 |
| AL75-12 | 7075-T6 plate | 12 | 33.7 kg/m2 | 372 /m2 |
| ST36-06 | A36 steel plate | 6 | 47.1 kg/m2 | 70 /m2 |
| ST36-10 | A36 steel plate | 10 | 78.5 kg/m2 | 112 /m2 |
| ST41-08 | 4140 prehard flat, 60 wide | 8 x 60 | 3.77 kg/m | 41 /m |
| PR40-40 | Slotted aluminium profile 40 x 40, light | 40 x 40 | 1.6 kg/m | 19 /m |
| PR40-80 | Slotted aluminium profile 40 x 80, light | 40 x 80 | 2.9 kg/m | 33 /m |
| PR45-90 | Slotted aluminium profile 45 x 90 | 45 x 90 | 4.2 kg/m | 47 /m |

**Sheet: Air and sensing**

| Air and sensing |   |   |   |
|---|---|---|---|
| Mass is for one piece unless shown per metre. |   |   |   |
| Part no. | Description | Mass (kg) | Price (USD) |
| TV-PR1 | Electronic proportional regulator, 0.02 to 0.9 MPa, 0-10 V, panel or arm mount | 0.35 | 412 |
| TV-MR1 | Manual precision regulator with gauge and lock | 0.3 | 74 |
| TV-PC6 | Pilot-operated check valve, G1/8, 6 mm tube | 0.04 | 29 |
| TV-PC8 | Pilot-operated check valve, G1/4, 8 mm tube | 0.07 | 36 |
| TV-FC6 | Speed controller, meter-out, G1/8, 6 mm tube | 0.02 | 9 |
| TV-FC8 | Speed controller, meter-out, G1/4, 8 mm tube | 0.03 | 11 |
| TV-QE4 | Quick exhaust valve, G1/4 | 0.06 | 22 |
| TV-52S | 5/2 valve, single solenoid, spring return | 0.18 | 81 |
| TV-52D | 5/2 valve, double solenoid, detented | 0.22 | 104 |
| TV-53C | 5/3 valve, centre closed | 0.24 | 119 |
| TV-SL | Silencer, sintered, G1/4 | 0.02 | 6 |
| TS-PS1 | Digital pressure switch, 2 outputs, M12 | 0.05 | 96 |
| TS-MS1 | Cylinder switch, solid state, 0.3 m lead with M8 | 0.01 | 27 |
| TS-MA1 | Cylinder position transmitter, 0-10 V, 32 mm range | 0.02 | 142 |
| TS-PX1 | Inductive proximity sensor, M12, 4 mm, flush | 0.03 | 24 |
| TS-PE1 | Photoelectric sensor, background suppression, 20-200 mm, M8 plug | 0.02 | 118 |
| TS-JB8 | Sensor junction box, 8 x M8, M12 trunk | 0.14 | 88 |
| TF-MF6 | Manifold block, 6 outlet, G1/8, aluminium | 0.12 | 31 |
| TF-T6 | Polyurethane tube 6 x 4 | 0.019 /m | 0.60 /m |
| TF-T8 | Polyurethane tube 8 x 5.5 | 0.036 /m | 0.95 /m |
| TF-BH8 | Bulkhead union, 8 mm | 0.03 | 7 |

**Sheet: Fixings**

| Fixings |   |   |   |
|---|---|---|---|
| Class 12.9 socket head cap screws, black. Dowels hardened. |   |   |   |
| Part no. | Description | Mass each (kg) | Price each (USD) |
| M5x16 | SHCS M5 x 16 | 0.004 | 0.12 |
| M6x16 | SHCS M6 x 16 | 0.006 | 0.15 |
| M6x20 | SHCS M6 x 20 | 0.007 | 0.16 |
| M8x20 | SHCS M8 x 20 | 0.012 | 0.21 |
| M8x25 | SHCS M8 x 25 | 0.014 | 0.23 |
| M8x30 | SHCS M8 x 30 | 0.015 | 0.25 |
| M10x30 | SHCS M10 x 30 | 0.028 | 0.38 |
| DP6x20 | Dowel pin 6 m6 x 20 | 0.004 | 0.55 |
| DP8x20 | Dowel pin 8 m6 x 20 | 0.008 | 0.7 |
| DP8x30 | Dowel pin 8 m6 x 30 | 0.012 | 0.82 |
| IP-8 | Indexing plunger, 8 mm pin, M16 x 1.5 body, locking | 0.09 | 23.5 |
| CL-M8 | Adjustable clamping lever, M8 x 25 | 0.05 | 8.4 |
| HI-M6 | Wire thread insert M6 x 1.5D | 0.001 | 0.45 |
| HI-M8 | Wire thread insert M8 x 1.5D | 0.002 | 0.55 |
| NW-M8 | Wedge-lock washer M8 | 0.002 | 0.48 |

## RE\_Press\_4\_setting\_tool.eml

[Open the file](inputs/RE_Press_4_setting_tool.eml) · email, 3 KB

```
From: Ronald Fisher <r.fisher@jacksmtnrefractories.com>
To: Robert Li <r.li@jacksmtnrefractories.com>
Cc: Brenda Palmer <b.palmer@jacksmtnrefractories.com>, Angela Salazar <a.salazar@jacksmtnrefractories.com>, Joan Stone <j.stone@jacksmtnrefractories.com>
Date: Mon, 16 Nov 2026 16:42:00 -0500
Subject: RE: Press 4 setting tool, what we learned

Robert,

You asked for the history on the Press 4 tool before anyone draws a new one. This is what I have in the kiln log.

The contractor's tool lifted four straights at a time by the ends. One full-width jaw each side, faced with 3/8 inch hard rubber, one cylinder. It ran from 9 February to 3 April on a two-cavity die, Juniata SD and Shirley.

It dropped brick from the first week. The ones that fell were nearly always second and fourth in the group. The contractor put it down to worn pads and changed them. It went on dropping brick. He then raised the clamp air from 50 to 75 psi. After that we still lost some, and the dryer began to reject first and third brick with corner cracks. We parked it on 3 April with 211 dropped brick and 600-odd cracked.

Two smaller things. The tool knocked standing brick when it was lowered for the next row, because the jaw was an inch and a quarter thick with the pad on. And on 18 March the air hose came off at the swivel with a full load over the car. All four fell. No one was under it.

I would ask that the new tool does not leave me with the same list.

Ronald Fisher
Kiln Superintendent, Kilns 2 and 3


From: Brenda Palmer
Sent: Monday, November 16, 2026 1:15 PM
To: Robert Li
Cc: Ronald Fisher; Angela Salazar; Joan Stone
Subject: RE: Press 4 setting tool, what we learned

Robert,

For the record, I want five on the long brick as well as the nine-inch. I do not want the cell running two ways, and five is what we told the board. If there is a reason it cannot be done I will need to see it in figures.

The die sets on Press 7 are the ones we have. D-114 and D-120 are past half life and will not be replaced before the summer.

Brenda Palmer
Production Manager, Pressing


From: Angela Salazar
Sent: Friday, November 13, 2026 10:08 AM
To: Robert Li
Cc: Ronald Fisher; Brenda Palmer; Joan Stone
Subject: RE: Press 4 setting tool, what we learned

Robert,

The preferred list is current as of this week. The TG and TC cylinders, the rail and the pad sheet are on the shelf in Altoona, two days. The wide-opening grippers are ten weeks.

Please ask whoever draws this to dimension it so that my people can make it without telephoning. The Press 4 drawings had no hole depths and no datum, and the jaw was made twice.

Angela Salazar
Purchasing and Tool Room
```
