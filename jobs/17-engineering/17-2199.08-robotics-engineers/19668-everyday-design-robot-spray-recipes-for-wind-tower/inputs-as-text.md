# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS-114\_rev4\_exterior\_coating.docx

[Open the file](inputs/CS-114_rev4_exterior_coating.docx) · Word document, 39 KB

| **Owner**                    | **Approved**       | **Applies to**                                |
|------------------------------|--------------------|-----------------------------------------------|
| S. Ivanova, Coatings Manager | P. Weaver, Quality | T80 and T97 sections S1 to S4, exterior shell |

#### 1. Coating system

Corrosivity category C4, high durability. All film thicknesses are dry film (DFT).

| **Coat** | **Product**                   | **Color**  | **NDFT (µm)** | **Where applied**             |
|----------|-------------------------------|------------|---------------|-------------------------------|
| Primer   | EZ-90 zinc-rich epoxy         | Gray       | 60            | Primer line, before the booth |
| Midcoat  | EP-480 epoxy MIO              | Light gray | 120           | Booth 1 or 2                  |
| Topcoat  | PU-260 aliphatic polyurethane | RAL 7035   | 60            | Booth 1 or 2                  |
| Total    |                               |            | 240           |                               |

#### 2. Paint data

| **Property**               | **EP-480**     | **PU-260**  |
|----------------------------|----------------|-------------|
| Volume solids, mixed       | 80 %           | 60 %        |
| Density, mixed (kg/L)      | 1.45           | 1.28        |
| Mix ratio by volume, A:B   | 4 : 1          | 6 : 1       |
| Thinner                    | none           | none        |
| Max wet film per coat (µm) | 300            | 150         |
| Recoat window at 20 °C     | 5 h to 14 days | 5 h to 48 h |

Open time is the time in which fresh spray still flows into a wet edge. Past it, the lap stays visible and tends to hold dry spray.

| **Open time (min) at shell temperature** | **15 °C** | **20 °C** | **25 °C** | **30 °C** |
|------------------------------------------|-----------|-----------|-----------|-----------|
| EP-480                                   | 100       | 75        | 55        | 40        |
| PU-260                                   | 60        | 45        | 35        | 25        |

#### 3. Application conditions

- Booth setpoint is 20 °C all year. Sections stand in the booth until the shell is within 2 °C of setpoint.

- Relative humidity 80 % or less. Shell at least 3 °C above dew point.

- Both products are fed by the two-component proportioner, so pot life in the hose is covered by the purge timer.

#### 4. Coated area and hand zones

- The exterior coating stops 40 mm short of each flange face. The last 40 mm and the flange face are taped.

- The door hand zone on S1 is sprayed by the stripe crew, both coats, after the shell. Size and position are on drawing T97-EXT-001 sheet 2. The stripe crew blends the edge of the hand zone into the shell.

- Circumferential welds get a brushed stripe coat of primer on the primer line. No stripe coat is needed in the booth.

#### 5. Acceptance

| **Check**               | **Midcoat**          | **Topcoat**                       |
|-------------------------|----------------------|-----------------------------------|
| Average DFT of the coat | 120 µm or more       | 60 µm or more                     |
| Lowest single reading   | 96 µm                | 48 µm                             |
| Highest single reading  | 240 µm               | 120 µm                            |
| Appearance              | No runs or dry spray | No runs, dry spray or visible lap |

Readings to SSPC-PA 2, three areas per can. Midcoat is read before the topcoat goes on.

#### 6. Revision record

| **Rev** | **Date**   | **Change**                                  |
|---------|------------|---------------------------------------------|
| 2       | 2023-03-14 | Topcoat changed from 80 to 60 µm            |
| 3       | 2024-08-20 | Booth setpoint 20 °C, open time table added |
| 4       | 2025-12-10 | T97 added                                   |

## PR-207\_booth2\_robot\_standard.pdf

[Open the file](inputs/PR-207_booth2_robot_standard.pdf) · PDF, 83 KB

```
--- page 1 of 2 ---
PR-207 rev 1
Page 1
PR-207 Booth 2 paint robot: application standard
Shades Valley Tower & Plate, Plant 2. Rev 1, 2025-12-19. Prepared by J. Kealoha, Automation. Approved by K.
Begay, Manufacturing Engineering.
1. Booth and axes
The robot rides on a floor rail beside the section. The section lies on powered rotators with its axis level. It stands
still while the gun runs along it, then turns by one index for the next stroke. The gun is level with the section axis
and square to the shell. The fan stands across the direction of travel.
Item
Value
Rail travel, usable
X 0 to 31 500 mm. Home is X 0
Flange A face, section on the stop
X 1000 mm
Rail centerline to section axis
3700 mm
Working range R, rail centerline to spray tip
1000 to 2150 mm
Carriage speed while spraying
0.50 to 1.00 m/s, entered in steps of 10 mm/s
Carriage acceleration and braking
1.0 m/s²
Standoff, spray tip to shell
350 mm, fixed
Least clearance, gun to any part of the section
150 mm
Spray gun
One airless gun, reversible flat tip
Rotators
0 to 360°, readout 0.01°. Positive turn brings the next higher
clock angle to the gun
2. Stroke pattern
• Fan overlap is at least 50 % at the widest point of the section. It may rise to 65 % at the narrow end, since the
stroke count stays the same over the full length.
• The number of strokes is a whole, even number, so the carriage ends at home. Round the count up.
• Odd strokes run from home outward. Even strokes run back.
• Midcoat stroke 1 is laid at 180° from the 0° mark. The topcoat pattern starts half an index later, so the laps do
not stack. Clock angles count clockwise seen from flange A.
• A coat is sprayed without a stop. The time from the first trigger-on to the last trigger-off must be inside the open
time of the paint, so that the closing lap goes into a wet edge.
• One tip and one pressure per coat for the whole tower. Use only settings with pattern result OK in the tip trials.

--- page 2 of 2 ---
PR-207 rev 1
Page 2
3. Film and speed
Programs aim for an average DFT 10 % above the NDFT in CS-114. Each can is one speed zone. Speed is set
on the mean OD of the can. Transfer efficiency in the tip trials is paint solids landed on the panel divided by paint
solids sprayed.
4. Trigger and coating edges
The fan must run 50 mm past every coating edge, onto the tape or into the hand zone. That applies at trigger-on
and at trigger-off. The carriage is at full speed before trigger-on and starts braking after trigger-off.
Gun delay
Time
Signal on to full fan
80 ms
Signal off to fan closed
50 ms
Any stroke whose centerline passes through a hand zone is broken there. The carriage keeps its speed across
the gap.
5. Allowances
Item
Value
Trigger-off to next trigger-on at the end of a stroke (brake, index, settle, run up)
6.0 s
Hose fill and flush, mixed paint, per coat per section
5.5 L
6. What a recipe holds
A recipe is for one section and one coat. It is keyed in by hand at the booth panel.
Block
Entries
Header
Section, coat, product, tip, pressure, stroke count, index angle, clock angle of
stroke 1
Speed zones, one line per can
Rail X at start and end, R at start and end, carriage speed
Trigger, outward strokes
Rail X of signal on and signal off
Trigger, return strokes
Rail X of signal on and signal off
Broken strokes
Stroke numbers, and rail X of the extra off and on signals for each direction
```

## T80\_paint\_log\_2025.xlsx

[Open the file](inputs/T80_paint_log_2025.xlsx) · Excel workbook, 12 KB

**Sheet: Log**

| Booth 1 &amp; 2 paint log - T80 exterior, manual spray |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Litres = mixed litres incl. hose fill and flush. Door frames and stripe coats are booked to the stripe crew, not here. A re-spray gets its own line and counts as usage. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Tower | Section | Coat | Booth | Crew | Litres mixed | Spray start | Spray stop | Avg DFT (µm) | Booth °C | Remarks |
| 2025-07-07 | T80-031 | S1 | midcoat | 2 | B | 55 | 09:05 | 10:37 | 161 | 20.7 |   |
| 2025-07-08 | T80-031 | S1 | topcoat | 2 | B | 41 | 06:35 | 08:00 | 75 | 19.5 |   |
| 2025-07-10 | T80-031 | S2 | midcoat | 1 | A | 77 | 07:15 | 09:22 | 166 | 19.6 |   |
| 2025-07-11 | T80-031 | S2 | topcoat | 1 | A | 55 | 06:05 | 07:52 | 83 | 19.1 | filter change |
| 2025-07-14 | T80-031 | S3 | midcoat | 2 | B | 81 | 13:40 | 15:50 | 165 | 20 |   |
| 2025-07-15 | T80-031 | S3 | topcoat | 2 | B | 53 | 09:35 | 11:19 | 80 | 21.6 |   |
| 2025-07-17 | T80-031 | S4 | midcoat | 1 | C | 77 | 06:40 | 08:34 | 165 | 19.6 |   |
| 2025-07-18 | T80-031 | S4 | topcoat | 1 | C | 49 | 09:35 | 11:10 | 83 | 21.9 |   |
| 2025-07-21 | T80-032 | S1 | midcoat | 2 | B | 61 | 06:05 | 07:44 | 159 | 21.9 |   |
| 2025-07-22 | T80-032 | S1 | topcoat | 2 | B | 37 | 09:20 | 10:45 | 82 | 21.7 |   |
| 2025-07-24 | T80-032 | S2 | midcoat | 2 | A | 68 | 13:40 | 15:33 | 160 | 19.6 | pump 2 cold start, slow |
| 2025-07-25 | T80-032 | S2 | topcoat | 2 | A | 52 | 13:05 | 14:40 | 82 | 19.5 |   |
| 2025-07-28 | T80-032 | S3 | midcoat | 1 | B | 83 | 07:05 | 09:23 | 156 | 19.3 |   |
| 2025-07-29 | T80-032 | S3 | topcoat | 1 | B | 50 | 06:35 | 08:30 | 89 | 19.6 |   |
| 2025-07-30 | T80-032 | S4 | midcoat | 2 | A | 76 | 06:15 | 08:14 | 168 | 19.6 |   |
| 2025-07-31 | T80-032 | S4 | topcoat | 2 | A | 53 | 07:15 | 08:49 | 80 | 22.3 |   |
| 2025-08-04 | T80-033 | S1 | midcoat | 2 | C | 59 | 06:05 | 07:42 | 172 | 18.6 |   |
| 2025-08-05 | T80-033 | S1 | topcoat | 2 | C | 40 | 07:40 | 08:54 | 86 | 22.2 |   |
| 2025-08-07 | T80-033 | S2 | midcoat | 2 | C | 76 | 13:15 | 15:34 | 173 | 20.6 | pump 2 cold start, slow |
| 2025-08-08 | T80-033 | S2 | topcoat | 2 | C | 51 | 09:15 | 11:00 | 85 | 21.8 | filter change |
| 2025-08-11 | T80-033 | S3 | midcoat | 2 | C | 81 | 13:15 | 15:37 | 174 | 19.1 |   |
| 2025-08-12 | T80-033 | S3 | topcoat | 2 | C | 57 | 13:35 | 15:18 | 85 | 19.1 |   |
| 2025-08-14 | T80-033 | S4 | midcoat | 2 | A | 73 | 06:35 | 08:31 | 166 | 18.7 |   |
| 2025-08-15 | T80-033 | S4 | topcoat | 2 | A | 49 | 09:20 | 10:55 | 80 | 21.5 |   |
| 2025-08-18 | T80-034 | S1 | midcoat | 1 | A | 59 | 09:40 | 11:12 | 166 | 22.2 |   |
| 2025-08-19 | T80-034 | S1 | topcoat | 1 | A | 39 | 06:40 | 07:59 | 86 | 19.6 | filter change |
| 2025-08-21 | T80-034 | S2 | midcoat | 1 | A | 79 | 09:40 | 11:48 | 169 | 18.9 |   |
| 2025-08-22 | T80-034 | S2 | topcoat | 1 | A | 53 | 06:20 | 07:53 | 87 | 22 |   |
| 2025-08-23 | T80-034 | S2 | topcoat | 1 | A | 18 | 13:10 | 13:56 | 78 | 19.9 | re-spray, dry overspray band |
| 2025-08-25 | T80-034 | S3 | midcoat | 1 | C | 81 | 13:20 | 15:35 | 162 | 21.3 |   |
| 2025-08-26 | T80-034 | S3 | topcoat | 1 | C | 54 | 09:05 | 10:58 | 86 | 19.1 |   |
| 2025-08-28 | T80-034 | S4 | midcoat | 1 | B | 76 | 09:35 | 11:35 | 163 | 19.6 |   |
| 2025-08-29 | T80-034 | S4 | topcoat | 1 | B | 49 | 09:35 | 11:12 | 83 | 21.5 |   |
| 2025-09-01 | T80-035 | S1 | midcoat | 2 | A | 58 | 07:05 | 08:46 | 163 | 21 |   |
| 2025-09-02 | T80-035 | S1 | topcoat | 2 | A | 41 | 06:40 | 07:54 | 83 | 19.6 |   |
| 2025-09-04 | T80-035 | S2 | midcoat | 1 | C | 78 | 09:15 | 11:35 | 172 | 21.4 |   |
| 2025-09-05 | T80-035 | S2 | topcoat | 1 | C | 53 | 13:35 | 15:31 | 81 | 22.1 |   |
| 2025-09-08 | T80-035 | S3 | midcoat | 1 | C | 80 | 06:40 | 09:04 | 163 | 19 |   |
| 2025-09-09 | T80-035 | S3 | topcoat | 1 | C | 54 | 13:15 | 15:10 | 89 | 18.6 | new hose, extra fill |
| 2025-09-11 | T80-035 | S4 | midcoat | 1 | B | 68 | 13:35 | 15:35 | 168 | 21.1 |   |
| 2025-09-12 | T80-035 | S4 | topcoat | 1 | B | 50 | 06:15 | 07:39 | 91 | 19.7 |   |
| 2025-09-15 | T80-036 | S1 | midcoat | 1 | C | 58 | 07:20 | 08:51 | 162 | 20.7 |   |
| 2025-09-16 | T80-036 | S1 | topcoat | 1 | C | 40 | 09:20 | 10:34 | 86 | 21.7 |   |
| 2025-09-18 | T80-036 | S2 | midcoat | 2 | A | 80 | 09:05 | 11:31 | 170 | 21.7 |   |
| 2025-09-19 | T80-036 | S2 | topcoat | 2 | A | 57 | 13:05 | 15:00 | 83 | 20.4 |   |
| 2025-09-22 | T80-036 | S3 | midcoat | 2 | C | 86 | 06:20 | 08:35 | 171 | 20.4 |   |
| 2025-09-23 | T80-036 | S3 | topcoat | 2 | C | 55 | 06:15 | 08:09 | 84 | 19.1 |   |
| 2025-09-25 | T80-036 | S4 | midcoat | 2 | C | 72 | 13:35 | 15:33 | 170 | 21.5 |   |
| 2025-09-26 | T80-036 | S4 | midcoat | 2 | C | 16 | 06:10 | 06:43 | 156 | 20.6 | re-spray, low DFT upper cans |
| 2025-09-27 | T80-036 | S4 | topcoat | 2 | C | 52 | 09:40 | 11:16 | 82 | 21.9 |   |
| 2025-09-29 | T80-037 | S1 | midcoat | 2 | C | 58 | 13:15 | 14:43 | 158 | 21.1 |   |
| 2025-09-30 | T80-037 | S1 | topcoat | 2 | C | 42 | 07:20 | 08:28 | 79 | 21.8 | new hose, extra fill |
| 2025-10-02 | T80-037 | S2 | midcoat | 1 | B | 78 | 09:20 | 11:36 | 169 | 20.8 |   |
| 2025-10-03 | T80-037 | S2 | topcoat | 1 | B | 57 | 06:05 | 07:44 | 84 | 21.6 |   |
| 2025-10-06 | T80-037 | S3 | midcoat | 1 | C | 82 | 06:40 | 08:49 | 172 | 21.4 |   |
| 2025-10-07 | T80-037 | S3 | topcoat | 1 | C | 58 | 09:20 | 11:06 | 81 | 21.9 |   |
| 2025-10-09 | T80-037 | S4 | midcoat | 2 | B | 80 | 06:05 | 08:14 | 157 | 19.9 |   |

… (26 more rows in the original file)

**Sheet: T80 areas**

| T80 exterior area, hand zone and flange mask bands already taken off |   |
|---|---|
| Section | Sprayed area per coat (m²) |
| S1 | 190.4 |
| S2 | 251.7 |
| S3 | 262.3 |
| S4 | 238.6 |
| Tower | 943 |

**Sheet: Paint prices**

| 2026 contract prices, mixed basis, delivered Plant 2 (H. Stephens, Purchasing, 2025-12-18) |   |   |   |
|---|---|---|---|
| Product | Use | Price (USD per mixed litre) | Supply |
| EP-480 | midcoat | 13.8 | 200 L drum kit |
| PU-260 | topcoat | 21.4 | 20 L kit |
| EZ-90 | primer (primer line) | 18.95 | 200 L drum kit |
| TH-12 | thinner / flush | 3.1 | 200 L drum |

## T97-EXT-001\_revB.pdf

[Open the file](inputs/T97-EXT-001_revB.pdf) · PDF, 12 KB

```
--- page 1 of 2 ---
SHADES VALLEY TOWER & PLATE  -  BIRMINGHAM, AL
T97 TOWER - EXTERIOR ARRANGEMENT
Drawn D. Parker 2025-11-20   Checked P. Weaver 2025-12-04
DWG T97-EXT-001
REV B
SCALE 1:125
SHEET 1 OF 2
01
2900
02
2900
03
2900
04
2850
05
2850
06
2800
17200
OD 4300
OD 4300
SECTION S1 (BASE)
FLANGE A
FLANGE B
DOOR AND HAND ZONE, SEE SHEET 2
01
2950
02
2950
03
2950
04
2950
05
2950
06
2950
07
2900
08
2900
23500
OD 4300
OD 4000
SECTION S2
FLANGE A
FLANGE B
01
2960
02
2960
03
2960
04
2960
05
2960
06
2960
07
2960
08
2960
09
2920
26600
OD 4000
OD 3600
SECTION S3
FLANGE A
FLANGE B
01
2950
02
2950
03
2950
04
2950
05
2950
06
2950
07
2950
08
2950
09
2950
10
2850
29400
OD 3600
OD 2900
SECTION S4 (TOP)
FLANGE A
FLANGE B
NOTES
1. DIMENSIONS IN MM. OD IS OUTSIDE OF SHELL.
2. SECTIONS SHOWN LYING DOWN, FLANGE A (LOWER FLANGE) AT LEFT.
3. CAN DATA: SEE T97_CAN_SCHEDULE. HEIGHTS INCLUDE WELD-NECK FLANGES.
4. 0 DEG MARK: S1 DOOR CENTERLINE. S2 TO S4 STAMPED ON FLANGE A.
5. NO OTHER ATTACHMENTS ON THE EXTERIOR SHELL.
6. COATING TO CS-114.
REV A  2025-11-20  FIRST ISSUE
REV B  2025-12-04  DOOR HAND ZONE ADDED (WAS ON DOOR DRAWING)

--- page 2 of 2 ---
SHADES VALLEY TOWER & PLATE  -  BIRMINGHAM, AL
S1 DOOR HAND ZONE AND FLANGE EDGE
Drawn D. Parker 2025-11-20   Checked P. Weaver 2025-12-04
DWG T97-EXT-001
REV B
SCALE AS NOTED
SHEET 2 OF 2
A   DOOR HAND ZONE, SHELL DEVELOPED (UNROLLED), SEEN FROM OUTSIDE   1:25
CIRC. WELD 01/02
FLANGE A FACE
0 DEG, DOOR CL
DOOR OPENING 800 x 2400
HAND ZONE 1500 x 3000  (STRIPE CREW)
600
3000
2100 TO DOOR CENTER
750 ARC
750 ARC
B   SECTION THROUGH DOOR FRAME AT DOOR CENTER   1:25
120
FRAME STANDS 120 PROUD OF THE SHELL CREST ON BOTH SIDES.
C   FLANGE EDGE, BOTH ENDS, ALL SECTIONS   1:2
40
EXTERIOR COATING
TAPE
FLANGE FACE
THE ARC DIMENSIONS ARE MEASURED ON THE OUTSIDE OF THE SHELL, OD 4300.
```

## T97\_can\_schedule.xlsx

[Open the file](inputs/T97_can_schedule.xlsx) · Excel workbook, 7 KB

**Sheet: T97 cans**

| Shades Valley Tower &amp; Plate - Plant 2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| T97 tower - can schedule, ref drawing T97-EXT-001 rev B |   |   |   |   |   |   |   |   |
| Issued 2025-12-09  D. Parker, Tower Engineering |   |   |   |   |   |   |   |   |
| Section | Can | Height (mm) | From flange A (mm) | To flange A (mm) | OD lower edge (mm) | OD upper edge (mm) | Plate t (mm) | Steel mass (kg) |
| S1 | S1-01 | 2900 | 0 | 2900 | 4300 | 4300 | 42 | 12790 |
| S1 | S1-02 | 2900 | 2900 | 5800 | 4300 | 4300 | 40 | 12187 |
| S1 | S1-03 | 2900 | 5800 | 8700 | 4300 | 4300 | 38 | 11583 |
| S1 | S1-04 | 2850 | 8700 | 11550 | 4300 | 4300 | 36 | 10789 |
| S1 | S1-05 | 2850 | 11550 | 14400 | 4300 | 4300 | 34 | 10194 |
| S1 | S1-06 | 2800 | 14400 | 17200 | 4300 | 4300 | 34 | 10016 |
| S1 | TOTAL | 17200 |   |   |   |   |   | 67559 |
| S2 | S2-01 | 2950 | 0 | 2950 | 4300 | 4262 | 32 | 9892 |
| S2 | S2-02 | 2950 | 2950 | 5900 | 4262 | 4225 | 30 | 9196 |
| S2 | S2-03 | 2950 | 5900 | 8850 | 4225 | 4187 | 28 | 8511 |
| S2 | S2-04 | 2950 | 8850 | 11800 | 4187 | 4149 | 28 | 8433 |
| S2 | S2-05 | 2950 | 11800 | 14750 | 4149 | 4112 | 26 | 7764 |
| S2 | S2-06 | 2950 | 14750 | 17700 | 4112 | 4074 | 26 | 7693 |
| S2 | S2-07 | 2900 | 17700 | 20600 | 4074 | 4037 | 24 | 6920 |
| S2 | S2-08 | 2900 | 20600 | 23500 | 4037 | 4000 | 24 | 6856 |
| S2 | TOTAL | 23500 |   |   |   |   |   | 65265 |
| S3 | S3-01 | 2960 | 0 | 2960 | 4000 | 3955 | 24 | 6926 |
| S3 | S3-02 | 2960 | 2960 | 5920 | 3955 | 3911 | 22 | 6281 |
| S3 | S3-03 | 2960 | 5920 | 8880 | 3911 | 3866 | 22 | 6209 |
| S3 | S3-04 | 2960 | 8880 | 11840 | 3866 | 3822 | 20 | 5583 |
| S3 | S3-05 | 2960 | 11840 | 14800 | 3822 | 3777 | 20 | 5518 |
| S3 | S3-06 | 2960 | 14800 | 17760 | 3777 | 3733 | 19 | 5182 |
| S3 | S3-07 | 2960 | 17760 | 20720 | 3733 | 3688 | 19 | 5120 |
| S3 | S3-08 | 2960 | 20720 | 23680 | 3688 | 3644 | 18 | 4793 |
| S3 | S3-09 | 2920 | 23680 | 26600 | 3644 | 3600 | 18 | 4672 |
| S3 | TOTAL | 26600 |   |   |   |   |   | 50284 |
| S4 | S4-01 | 2950 | 0 | 2950 | 3600 | 3530 | 18 | 4645 |
| S4 | S4-02 | 2950 | 2950 | 5900 | 3530 | 3460 | 17 | 4302 |
| S4 | S4-03 | 2950 | 5900 | 8850 | 3460 | 3389 | 17 | 4214 |
| S4 | S4-04 | 2950 | 8850 | 11800 | 3389 | 3319 | 16 | 3886 |
| S4 | S4-05 | 2950 | 11800 | 14750 | 3319 | 3249 | 16 | 3804 |
| S4 | S4-06 | 2950 | 14750 | 17700 | 3249 | 3179 | 15 | 3491 |
| S4 | S4-07 | 2950 | 17700 | 20650 | 3179 | 3108 | 15 | 3414 |
| S4 | S4-08 | 2950 | 20650 | 23600 | 3108 | 3038 | 15 | 3337 |
| S4 | S4-09 | 2950 | 23600 | 26550 | 3038 | 2968 | 16 | 3477 |
| S4 | S4-10 | 2850 | 26550 | 29400 | 2968 | 2900 | 18 | 3689 |
| S4 | TOTAL | 29400 |   |   |   |   |   | 38259 |
| Notes |   |   |   |   |   |   |   |   |
| 1. Flange A is the lower (larger) flange of each section, flange B the upper. |   |   |   |   |   |   |   |   |
| 2. First and last can heights include the weld-neck flange, so heights add up to flange face to flange face. |   |   |   |   |   |   |   |   |
| 3. ODs are outside of shell at the can edge. Taper is straight between edges. S1 is cylindrical. |   |   |   |   |   |   |   |   |
| 4. Door frame is in S1, cans 01 and 02. See drawing sheet 2. |   |   |   |   |   |   |   |   |

## tip\_trials\_booth2\_2025-12.csv

[Open the file](inputs/tip_trials_booth2_2025-12.csv) · CSV table, 5 KB

| run | date | material | batch | tip | pressure\_bar | standoff\_mm | booth\_temp\_C | fan\_width\_mm | flow\_L\_min | transfer\_eff\_pct | pattern | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT-001 | 2025-12-08 | EP-480 | 48-25K117 | 521 | 180 | 350 | 20.2 | 287 | 1.69 | 82.6 | OK | even |
| TT-002 | 2025-12-08 | EP-480 | 48-25K117 | 521 | 200 | 350 | 19.9 | 292 | 1.80 | 79.6 | OK | even |
| TT-003 | 2025-12-08 | EP-480 | 48-25K117 | 521 | 220 | 350 | 20.6 | 297 | 1.87 | 76.1 | OK | even |
| TT-004 | 2025-12-08 | EP-480 | 48-25K117 | 621 | 180 | 350 | 20.2 | 347 | 1.69 | 81.9 | Tails | fingers at fan ends |
| TT-005 | 2025-12-08 | EP-480 | 48-25K117 | 621 | 200 | 350 | 20.5 | 352 | 1.79 | 79.4 | OK |   |
| TT-006 | 2025-12-08 | EP-480 | 48-25K117 | 621 | 220 | 350 | 20.6 | 357 | 1.89 | 76.2 | OK | even |
| TT-007 | 2025-12-08 | EP-480 | 48-25K117 | 721 | 180 | 350 | 19.5 | 402 | 1.71 | 81.7 | OK |   |
| TT-008 | 2025-12-08 | EP-480 | 48-25K117 | 721 | 200 | 350 | 19.5 | 407 | 1.78 | 78.2 | OK |   |
| TT-009 | 2025-12-08 | EP-480 | 48-25K117 | 721 | 220 | 350 | 20.5 | 412 | 1.89 | 75.4 | OK |   |
| TT-010 | 2025-12-08 | EP-480 | 48-25K117 | 723 | 180 | 350 | 20.1 | 402 | 2.05 | 81.2 | Tails |   |
| TT-011 | 2025-12-09 | EP-480 | 48-25K117 | 723 | 200 | 350 | 19.4 | 407 | 2.16 | 78.2 | OK |   |
| TT-012 | 2025-12-09 | EP-480 | 48-25K117 | 723 | 220 | 350 | 19.9 | 412 | 2.24 | 75.7 | OK |   |
| TT-013 | 2025-12-09 | EP-480 | 48-25K117 | 823 | 180 | 350 | 20.6 | 462 | 2.05 | 78.1 | Tails |   |
| TT-014 | 2025-12-09 | EP-480 | 48-25K117 | 823 | 200 | 350 | 19.6 | 467 | 2.16 | 75.1 | Tails | fingers at fan ends |
| TT-015 | 2025-12-09 | EP-480 | 48-25K117 | 823 | 220 | 350 | 19.6 | 472 | 2.24 | 71.6 | Heavy edges |   |
| TT-016 | 2025-12-09 | EP-480 | 48-25K117 | 521 | 180 | 350 | 19.6 | 283 | 1.70 | 82.1 | OK |   |
| TT-017 | 2025-12-09 | EP-480 | 48-25K117 | 521 | 200 | 350 | 20.7 | 288 | 1.80 | 79.1 | OK |   |
| TT-018 | 2025-12-09 | EP-480 | 48-25K117 | 521 | 220 | 350 | 19.7 | 293 | 1.89 | 76.6 | OK |   |
| TT-019 | 2025-12-09 | EP-480 | 48-25K117 | 621 | 180 | 350 | 20.6 | 343 | 1.71 | 81.7 | Tails |   |
| TT-020 | 2025-12-09 | EP-480 | 48-25K117 | 621 | 200 | 350 | 20.5 | 348 | 1.79 | 79.4 | OK |   |
| TT-021 | 2025-12-10 | EP-480 | 48-25K117 | 621 | 220 | 350 | 19.8 | 353 | 1.88 | 75.7 | OK |   |
| TT-022 | 2025-12-10 | EP-480 | 48-25K117 | 721 | 180 | 350 | 20.1 | 398 | 1.70 | 82.1 | OK | even |
| TT-023 | 2025-12-10 | EP-480 | 48-25K117 | 721 | 200 | 350 | 20.2 | 403 | 1.80 | 78.9 | OK |   |
| TT-024 | 2025-12-10 | EP-480 | 48-25K117 | 721 | 220 | 350 | 20.6 | 408 | 1.88 | 75.4 | OK | even |
| TT-025 | 2025-12-10 | EP-480 | 48-25K117 | 723 | 180 | 350 | 19.7 | 398 | 2.05 | 81.4 | Tails |   |
| TT-026 | 2025-12-10 | EP-480 | 48-25K117 | 723 | 200 | 350 | 19.8 | 403 | 2.16 | 78.9 | OK |   |
| TT-027 | 2025-12-10 | EP-480 | 48-25K117 | 723 | 220 | 350 | 19.9 | 408 | 2.24 | 75.2 | OK |   |
| TT-028 | 2025-12-10 | EP-480 | 48-25K117 | 823 | 180 | 350 | 19.7 | 458 | 2.05 | 78.3 | Tails | tails both sides |
| TT-029 | 2025-12-10 | EP-480 | 48-25K117 | 823 | 200 | 350 | 19.8 | 463 | 2.16 | 74.6 | Tails | fingers at fan ends |
| TT-030 | 2025-12-10 | EP-480 | 48-25K117 | 823 | 220 | 350 | 20.2 | 468 | 2.26 | 71.8 | Heavy edges |   |
| TT-031 | 2025-12-11 | EP-480 | 48-25K117 | 721 | 180 | 300 | 19.5 | 346 | 1.71 | 84.6 | OK |   |
| TT-032 | 2025-12-11 | EP-480 | 48-25K117 | 721 | 180 | 400 | 20.5 | 455 | 1.70 | 77.0 | Tails |   |
| TT-033 | 2025-12-11 | EP-480 | 48-25K117 | 621 | 200 | 300 | 20.3 | 301 | 1.79 | 82.0 | OK |   |
| TT-034 | 2025-12-11 | EP-480 | 48-25K117 | 621 | 200 | 400 | 20.0 | 398 | 1.80 | 74.2 | OK | even |
| TT-035 | 2025-12-11 | PU-260 | 26-25K042 | 513 | 140 | 350 | 19.6 | 287 | 0.61 | 79.6 | OK |   |
| TT-036 | 2025-12-11 | PU-260 | 26-25K042 | 513 | 160 | 350 | 20.7 | 292 | 0.66 | 76.6 | OK |   |
| TT-037 | 2025-12-11 | PU-260 | 26-25K042 | 513 | 180 | 350 | 20.6 | 297 | 0.70 | 73.8 | OK |   |
| TT-038 | 2025-12-11 | PU-260 | 26-25K042 | 615 | 140 | 350 | 20.5 | 347 | 0.81 | 79.4 | OK |   |
| TT-039 | 2025-12-11 | PU-260 | 26-25K042 | 615 | 160 | 350 | 20.1 | 352 | 0.87 | 75.9 | OK |   |
| TT-040 | 2025-12-15 | PU-260 | 26-25K042 | 615 | 180 | 350 | 19.9 | 357 | 0.92 | 73.4 | OK |   |
| TT-041 | 2025-12-15 | PU-260 | 26-25K042 | 717 | 140 | 350 | 20.5 | 402 | 1.05 | 78.7 | Tails |   |
| TT-042 | 2025-12-15 | PU-260 | 26-25K042 | 717 | 160 | 350 | 19.5 | 407 | 1.12 | 75.2 | OK |   |
| TT-043 | 2025-12-15 | PU-260 | 26-25K042 | 717 | 180 | 350 | 20.2 | 412 | 1.19 | 72.9 | OK |   |
| TT-044 | 2025-12-15 | PU-260 | 26-25K042 | 719 | 140 | 350 | 19.6 | 402 | 1.30 | 78.9 | OK |   |
| TT-045 | 2025-12-15 | PU-260 | 26-25K042 | 719 | 160 | 350 | 20.6 | 407 | 1.41 | 75.9 | OK |   |
| TT-046 | 2025-12-15 | PU-260 | 26-25K042 | 719 | 180 | 350 | 19.8 | 412 | 1.48 | 72.9 | OK |   |
| TT-047 | 2025-12-15 | PU-260 | 26-25K042 | 817 | 140 | 350 | 20.6 | 462 | 1.04 | 75.1 | Tails | tails both sides |
| TT-048 | 2025-12-15 | PU-260 | 26-25K042 | 817 | 160 | 350 | 20.4 | 467 | 1.12 | 71.8 | Tails | fingers at fan ends |
| TT-049 | 2025-12-15 | PU-260 | 26-25K042 | 817 | 180 | 350 | 20.2 | 472 | 1.17 | 69.3 | Heavy edges |   |
| TT-050 | 2025-12-16 | PU-260 | 26-25K042 | 513 | 140 | 350 | 20.5 | 283 | 0.62 | 79.6 | OK |   |
| TT-051 | 2025-12-16 | PU-260 | 26-25K042 | 513 | 160 | 350 | 20.0 | 288 | 0.66 | 76.6 | OK |   |
| TT-052 | 2025-12-16 | PU-260 | 26-25K042 | 513 | 180 | 350 | 19.7 | 293 | 0.70 | 73.1 | OK |   |
| TT-053 | 2025-12-16 | PU-260 | 26-25K042 | 615 | 140 | 350 | 20.2 | 343 | 0.82 | 79.4 | OK |   |
| TT-054 | 2025-12-16 | PU-260 | 26-25K042 | 615 | 160 | 350 | 19.8 | 348 | 0.87 | 75.9 | OK | even |
| TT-055 | 2025-12-16 | PU-260 | 26-25K042 | 615 | 180 | 350 | 20.1 | 353 | 0.92 | 72.7 | OK |   |
| TT-056 | 2025-12-16 | PU-260 | 26-25K042 | 717 | 140 | 350 | 20.3 | 398 | 1.04 | 78.4 | Tails | tails both sides |
| TT-057 | 2025-12-16 | PU-260 | 26-25K042 | 717 | 160 | 350 | 19.6 | 403 | 1.11 | 75.7 | OK |   |
| TT-058 | 2025-12-16 | PU-260 | 26-25K042 | 717 | 180 | 350 | 20.2 | 408 | 1.17 | 72.9 | OK | even |
| TT-059 | 2025-12-16 | PU-260 | 26-25K042 | 719 | 140 | 350 | 20.3 | 398 | 1.29 | 78.5 | OK |   |

… (9 more rows in the original file)
