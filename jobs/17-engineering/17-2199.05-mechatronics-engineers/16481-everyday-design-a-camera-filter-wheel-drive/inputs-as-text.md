# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 640-2200\_wheel\_and\_drive\_space\_revC.pdf

[Open the file](inputs/640-2200_wheel_and_drive_space_revC.pdf) · PDF, 48 KB

```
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
POS 1
POS 2
POS 3
POS 4
POS 5
A
A
48.00 - 52.00
(slot travel, see note 5)
23.0 SQ MAX
GEAR RIM 180T, MOD 0.5, 20° PA
PITCH DIA 90.00, OD 91.00 h9
5X Ø21.5 THRU, CBORE Ø25.15 x 3.2 (REAR)
ON R28.00, 72° APART, POSITION ±0.10
INDEX MAGNET POCKET, 5X
Ø3.05 x 2.1 DEEP ON R37.0
HOME MAGNET POCKET, 1X
Ø3.05 x 2.1 DEEP ON R31.0
(POS 1 / POS 2 WEB ONLY)
R28.00
36°
VIEW FROM LENS SIDE (FRONT)   SCALE 1.5:1
POS 1 SHOWN ON OPTICAL AXIS, PLATE 640-2203 OMITTED
MOTOR ENVELOPE
(ON LENS SIDE OF PLATE)
FILTER
OPTICAL AXIS
< LENS
IMAGE
SENSOR >
MOTOR ENVELOPE
35.0 MAX incl. lead exit
5.00
MOUNT PLATE
640-2203, 2.5 THK
WHEEL 640-2201
6061-T6
HARD ANODIZE
PINION (BY DRIVE
DESIGN)
3.50
SECTION A-A   SCALE 1.5:1
1.5 ±0.3 TO SENSING ELEMENT
MAGNET FLUSH,
SOUTH FACE OUT
(FRONT)
SENSOR BOARD
640-2217 (2X SOT-23,
AT R37 AND R31)
DETAIL B  SENSOR GAP  SCALE 4:1
(ROTATED INTO PLANE, TYP R37 AND R31)
NOTES
1. DIMENSIONS IN mm. UNLESS NOTED ±0.10, ANGLES ±0.1°.
2. GEAR RIM: TOOTH THINNING FOR BACKLASH 0.02 - 0.05 AT PITCH
   LINE. RUNOUT TO BORE 0.03 TIR.
3. BEARING 640-2205 RADIAL PLAY IN SERVICE ±0.02 MAX.
4. SENSOR BOARD SITS ON THE PLATE 36° CLOCKWISE OF THE
   OPTICAL AXIS, LENS-SIDE VIEW. WITH ANY POS ON AXIS, ONE INDEX
   MAGNET IS AT THE R37 SENSOR. HOME MAGNET IS AT THE R31
   SENSOR WITH POS 1 ON AXIS.
5. MOTOR SLOT 48.00 - 52.00 C-C. ASSEMBLY FIXTURE TF-121 SETS C-C
   TO THE VALUE ON THE DRIVE DESIGN, ±0.03.
6. MOTOR FIXING: 4X M2 CLEARANCE SLOTS FOR 16.0 SQ PATTERN.
7. NO OIL OR GREASE IN THE WHEEL CAVITY.
8. POS 4 CELL STANDS 1.8 PROUD OF THE WHEEL, REAR SIDE.
VISTA ARROYO IMAGING
LOS ANGELES, CA
FILTER WHEEL AND DRIVE SPACE, VA-640 HEAD
DWG  640-2200
DRAWN  T. SMITH  2026-03-19
CHECKED  C. FRIEDMAN  2026-03-24
REV
C
SIZE
B
SCALE
AS NOTED
SHEET
1 OF 1
```

## 640-2201\_mass\_properties.txt

[Open the file](inputs/640-2201_mass_properties.txt) · text, 1 KB

```
MASS PROPERTIES REPORT
Assembly : 640-2201-ASSY  Filter wheel, less filters and magnets   Rev C
Config   : AS-MACHINED + 5X RETAINING RING 640-2207 + BEARING OUTER RACE
Exported : 2026-03-25 16:42  by T. Smith
Units    : g, mm
Origin   : wheel axis at front face.  +Y = POS 1 radial direction, +X = 90 deg
           clockwise from POS 1 seen from the lens side, +Z = toward image sensor

Material                6061-T6 (2.700 g/cm3), rings 302 SS, race 440C
Volume (wheel only)          19929.6 mm^3
Mass                           56.11 g

Center of mass
   X                          -0.020 mm
   Y                           0.040 mm
   Z                           2.310 mm

Moments of inertia about the wheel axis and origin
   Ixx                         31963 g.mm^2
   Iyy                         31977 g.mm^2
   Izz                         63094 g.mm^2
Products of inertia
   Ixy                           -11 g.mm^2
   Ixz                             3 g.mm^2
   Iyz                            -5 g.mm^2

Gear rim modelled at pitch diameter (90.00), teeth not resolved.
Index and home magnets (6X) are 0.11 g each and are not in this report.
```

## 640-2210\_filter\_drive\_requirements\_revB.docx

[Open the file](inputs/640-2210_filter_drive_requirements_revB.docx) · Word document, 40 KB

Design requirements \| Document 640-2210 \| Rev B \| 2026-04-09  
Vista Arroyo Imaging, Los Angeles, CA  
Owner: Judy Papadakis, Electromechanical \| Reviewed: Carl Friedman (Optics), Tyler Evans (Firmware), Liam Woods (Electronics)

#### 1. Scope

The VA-640 is a fixed-mast camera for wildfire watch. It shoots the same scene through five filters, and the analytics need the five frames close together in time. The filter wheel sits between the lens and the image sensor. This document covers what turns the wheel and senses its position: motor, pinion, gear mesh setting, sensors and magnets, motion settings, and the wiring to head board connector J7. The wheel, filters, bearing, light seal and mount plate are released (drawing 640-2200 Rev C).

#### 2. Requirements

| **ID**  | **Subject**                   | **Requirement**                                                                                                                                                                                                                              |
|---------|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R1**  | Positions                     | Five, in the order of the filter set list 640-2230. The wheel can turn either way and takes the shorter path.                                                                                                                                |
| **R2**  | Change time                   | 0.40 s or less from command to exposure ready, between any two positions. Fixed shares of this: driver wake 0.010 s, settle 0.040 s, sensor confirm 0.030 s.                                                                                 |
| **R3**  | Torque margin                 | Pull-out torque at least 2.0 times the required motor torque at every speed in the move. Applies from -20 to +60 °C and with the 12 V rail at its 10.8 V minimum. Gravity acts on the wheel unbalance (wheel axis is horizontal in service). |
| **R4**  | Unpowered hold                | No coil current between changes. Motor detent torque alone holds the wheel under 6 g in any direction, gravity included, with a margin of at least 1.5. Use minimum detent torque. Take no credit for friction or mesh loss.                 |
| **R5**  | Centering                     | Filter pocket center within ±0.25 mm of the optical axis along the direction of travel, coils off, worst-case sum.                                                                                                                           |
| **R6**  | Repeatability                 | Same pocket returns within ±0.10 mm, approached from either side, coils off, worst-case sum. Flat-field tables depend on this.                                                                                                               |
| **R7**  | Power                         | 12 V rail current 0.50 A or less at 10.8 V. Energy 2.5 J or less per change.                                                                                                                                                                 |
| **R8**  | Space                         | Motor, leads and pinion fit the drive space on 640-2200.                                                                                                                                                                                     |
| **R9**  | Sensing                       | INDEX reads true with any pocket on axis (within R5) and false when the nearest pocket is more than 3.0 mm off. HOME is true only at POS 1. From power-up at any wheel angle, the drive finds POS 1 in 3.0 s or less.                        |
| **R10** | Stray light and contamination | No light emitted from 350 to 1100 nm inside the wheel cavity. No oil or grease in the cavity.                                                                                                                                                |
| **R11** | Life                          | 10 years at 1,440 changes per day.                                                                                                                                                                                                           |
| **R12** | Parts cost                    | 55 USD or less per drive at 25-piece prices, from the approved parts list.                                                                                                                                                                   |
| **R13** | Supply                        | All parts at the dock within 4 weeks of order.                                                                                                                                                                                               |

#### 3. Head board interface

The stepper driver is on the head board and is already released. It takes microstep position, speed and acceleration targets from the camera processor.

| **Item**              | **Value**                                                                                                                          |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Motor rail**        | 12 V nominal, 10.8 to 14.4 V                                                                                                       |
| **Coil current**      | 0.10 to 0.70 A rms per phase, in 0.05 A steps                                                                                      |
| **Microstepping**     | 1/16 of a full step, sine. Microstep count 0 is a one-phase position (phase A full, phase B zero). Counting up drives A leading B. |
| **Speed limit**       | 4,500 full steps per second                                                                                                        |
| **Speed profile**     | Trapezoid: equal acceleration and deceleration, set in microsteps/s and microsteps/s²                                              |
| **Driver efficiency** | 85 % (rail to winding plus shaft)                                                                                                  |
| **Sensor supply**     | 3.3 V, 10 mA maximum. 10 kΩ pull-ups to 3.3 V are on the board for both sensor lines.                                              |
| **Home offset**       | Firmware stores one offset per camera from the HOME edge to POS 1, set at build by looking at the image, in whole full steps.      |

Connector J7, 8 way, 1.25 mm pitch:

| **Pin** | **Signal** | **Pin** | **Signal**   |
|---------|------------|---------|--------------|
| **1**   | MOT_A+     | 5       | 3V3_SNS      |
| **2**   | MOT_A-     | 6       | GND          |
| **3**   | MOT_B+     | 7       | SNS1 (INDEX) |
| **4**   | MOT_B-     | 8       | SNS2 (HOME)  |

#### 4. Calculation conventions

- Mesh efficiency 90 % for one spur mesh.

- Wheel friction: the highest valid running reading in FT-0412 at the temperature in question.

- Centering sum (R5): pocket position tolerance, wheel bearing play, half the maximum backlash, motor step accuracy, half a full step for the home offset, and any rounding of the index to whole full steps. Convert everything to mm at R28.

- Repeatability sum (R6): half the maximum backlash, motor step accuracy, wheel bearing play.

- Maximum backlash counts tooth thinning on both gears, the center distance setting and its tolerance, and runout on both gears.

- Rail power: copper loss in both phases plus peak shaft power, over driver efficiency, for the full change time.

#### 5. Revision history

| **Rev** | **Date**   | **Change**                                                                                         | **By**       |
|---------|------------|----------------------------------------------------------------------------------------------------|--------------|
| **A**   | 2026-03-26 | First issue                                                                                        | J. Papadakis |
| **B**   | 2026-04-09 | R4 raised from 4 g to 6 g after mast survey. R10 stray light added (C. Friedman). Section 4 added. | J. Papadakis |

## 640-2230\_filter\_set.xlsx

[Open the file](inputs/640-2230_filter_set.xlsx) · Excel workbook, 6 KB

**Sheet: Filter set**

| VA-640 filter set 640-2230 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order fixed for firmware and flat-field tables. Weighed by incoming inspection 2026-03-30, D-cal balance BAL-03. |   |   |   |   |   |   |   |   |   |   |   |   |
| POS | Part no. | Function | Material | Dia (mm) | Thickness (mm) | Density (g/cm3) | Weighed mass, mean (g) | Mass spread +/- (g) | Qty weighed | Source | Rev | Note |
| 1 | 640-2231 | Clear AR window (focus match) | B270 glass | 25 | 3.06 | 2.55 | 3.83 | 0.04 | 10 | Canyon Optical | A |   |
| 2 | 640-2232 | IR-cut, 400-680 nm pass | BK7 + dielectric | 25 | 3.01 | 2.51 | 3.71 | 0.03 | 10 | Canyon Optical | B |   |
| 3 | 640-2233 | Long-pass 850 nm (smoke / night) | RG850 | 25 | 3 | 2.93 | 4.31 | 0.03 | 10 | Canyon Optical | A |   |
| 4 | 640-2234 | Polarizer, haze, laminated pair in steel cell | BK7 pair + 416 SS cell | 25 | 5 | n/a (cell) | 8.9 | 0.11 | 10 | Marlow Polarizer | C | Heaviest position. Cell OD 25.0, sits 3.2 deep in pocket, 1.8 proud at rear |
| 5 | 640-2235 | Dark blank (flat-field / dark frame) | 6061-T6, black anodize | 25 | 2.73 | 2.7 | 3.62 | 0.02 | 10 | In house | A | Same retaining ring as glass |
| Retaining rings 640-2207 are counted in the wheel mass report, not here. |   |   |   |   |   |   |   |   |   |   |   |   |

## FT-0412\_wheel\_friction\_log.csv

[Open the file](inputs/FT-0412_wheel_friction_log.csv) · CSV table, 3 KB

| # FT-0412 filter wheel friction | VA-640 wheel 640-2201 with bearing 640-2205 and brush light seal 640-2206 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # Test: J. Flores. Fixture TF-118 | torque cell TC-09 (cal due 2026-11-02). Dummy filters fitted | wheel axis vertical |   |   |   |   |   |   |
| # Torque is at the wheel axis in mN.m. No drive fitted. Soak 2 h at each temperature before first run |   |   |   |   |   |   |   |   |
| run | date | wheel\_sn | temp\_C | direction | speed\_rpm | breakaway\_mNm | running\_mNm | note |
| 1 | 2026-04-07 | W03 | 25 | CW | 20 | 3.4 | 2.88 | first run after 500 turn run-in |
| 2 | 2026-04-07 | W03 | 25 | CCW | 20 | 3.33 | 2.93 |   |
| 3 | 2026-04-07 | W03 | 25 | CW | 60 | 3.35 | 3.0 |   |
| 4 | 2026-04-07 | W03 | 25 | CCW | 60 | 3.37 | 3.05 |   |
| 5 | 2026-04-07 | W03 | 25 | CW | 120 | 3.34 | 3.41 |   |
| 6 | 2026-04-07 | W03 | 25 | CCW | 120 | 3.42 | 3.46 |   |
| 7 | 2026-04-07 | W05 | 25 | CW | 20 | 3.6 | 2.99 |   |
| 8 | 2026-04-07 | W05 | 25 | CCW | 20 | 3.54 | 3.01 |   |
| 9 | 2026-04-07 | W05 | 25 | CW | 60 | 3.57 | 3.26 |   |
| 10 | 2026-04-07 | W05 | 25 | CCW | 60 | 3.55 | 3.21 |   |
| 11 | 2026-04-07 | W05 | 25 | CW | 120 | 3.52 | 3.61 |   |
| 12 | 2026-04-07 | W05 | 25 | CCW | 120 | 3.66 | 3.5 |   |
| 13 | 2026-04-07 | W08 | 25 | CW | 20 | 3.9 | 3.16 |   |
| 14 | 2026-04-07 | W08 | 25 | CCW | 20 | 3.62 | 3.05 |   |
| 15 | 2026-04-07 | W08 | 25 | CW | 60 | 3.66 | 3.26 |   |
| 16 | 2026-04-07 | W08 | 25 | CCW | 60 | 3.73 | 3.23 |   |
| 17 | 2026-04-07 | W08 | 25 | CW | 120 | 3.8 | 3.7 |   |
| 18 | 2026-04-07 | W08 | 25 | CCW | 120 | 3.81 | 3.71 |   |
| 19 | 2026-04-07 | W03 | 0 | CW | 20 | 4.72 | 3.99 |   |
| 20 | 2026-04-07 | W03 | 0 | CCW | 20 | 4.56 | 4.04 |   |
| 21 | 2026-04-07 | W03 | 0 | CW | 60 | 4.78 | 4.33 |   |
| 22 | 2026-04-07 | W03 | 0 | CCW | 60 | 4.52 | 4.34 |   |
| 23 | 2026-04-07 | W03 | 0 | CW | 120 | 4.7 | 4.75 |   |
| 24 | 2026-04-07 | W03 | 0 | CCW | 120 | 4.77 | 4.91 |   |
| 25 | 2026-04-07 | W05 | 0 | CW | 20 | 4.89 | 4.15 |   |
| 26 | 2026-04-07 | W05 | 0 | CCW | 20 | 4.79 | 4.05 |   |
| 27 | 2026-04-07 | W05 | 0 | CW | 60 | 4.73 | 4.48 |   |
| 28 | 2026-04-07 | W05 | 0 | CCW | 60 | 4.91 | 4.39 |   |
| 29 | 2026-04-07 | W05 | 0 | CW | 120 | 4.76 | 5.11 |   |
| 30 | 2026-04-07 | W05 | 0 | CCW | 120 | 4.96 | 5.03 |   |
| 31 | 2026-04-07 | W08 | 0 | CW | 20 | 5.16 | 4.36 |   |
| 32 | 2026-04-07 | W08 | 0 | CCW | 20 | 5.07 | 4.26 |   |
| 33 | 2026-04-07 | W08 | 0 | CW | 60 | 5.19 | 4.74 |   |
| 34 | 2026-04-07 | W08 | 0 | CCW | 60 | 5.03 | 4.82 |   |
| 35 | 2026-04-07 | W08 | 0 | CW | 120 | 5.12 | 5.14 |   |
| 36 | 2026-04-07 | W08 | 0 | CCW | 120 | 5.21 | 5.17 |   |
| 37 | 2026-04-08 | W03 | -20 | CW | 20 | 6.84 | 5.65 |   |
| 38 | 2026-04-08 | W03 | -20 | CCW | 20 | 6.71 | 5.67 |   |
| 39 | 2026-04-08 | W03 | -20 | CW | 60 | 6.64 | 6.34 |   |
| 40 | 2026-04-08 | W03 | -20 | CCW | 60 | 6.69 | 6.29 |   |
| 41 | 2026-04-08 | W03 | -20 | CW | 120 | 6.68 | 7.18 |   |
| 42 | 2026-04-08 | W03 | -20 | CCW | 120 | 6.46 | 7.15 |   |
| 43 | 2026-04-08 | W05 | -20 | CW | 20 | 6.78 | 5.92 |   |
| 44 | 2026-04-08 | W05 | -20 | CCW | 20 | 6.85 | 6.02 |   |
| 45 | 2026-04-08 | W05 | -20 | CW | 60 | 7.04 | 6.44 |   |
| 46 | 2026-04-08 | W05 | -20 | CCW | 60 | 6.95 | 12.46 | void - frost on fixture, dried and repeated |
| 47 | 2026-04-08 | W05 | -20 | CCW | 60 | 6.95 | 6.56 | repeat of previous run |
| 48 | 2026-04-08 | W05 | -20 | CW | 120 | 7.26 | 7.58 |   |
| 49 | 2026-04-08 | W05 | -20 | CCW | 120 | 7.16 | 7.34 |   |
| 50 | 2026-04-08 | W08 | -20 | CW | 20 | 7.04 | 6.4 |   |
| 51 | 2026-04-08 | W08 | -20 | CCW | 20 | 7.55 | 6.33 |   |
| 52 | 2026-04-08 | W08 | -20 | CW | 60 | 7.21 | 6.67 |   |
| 53 | 2026-04-08 | W08 | -20 | CCW | 60 | 7.33 | 6.66 |   |
| 54 | 2026-04-08 | W08 | -20 | CW | 120 | 7.52 | 7.61 |   |
| 55 | 2026-04-08 | W08 | -20 | CCW | 120 | 7.23 | 7.92 |   |
| 56 | 2026-04-09 | W03 | 60 | CW | 20 | 2.82 | 2.16 |   |

… (17 more rows in the original file)

## KSM-26\_stepper\_catalog\_p14-16.pdf

[Open the file](inputs/KSM-26_stepper_catalog_p14-16.pdf) · PDF, 154 KB

```
--- page 1 of 3 ---
Kestrel Small Motors   KSM-26   January 2026
14
Small steppers, 15 to 28 mm
Catalog KSM-26, pages 14 to 16. Bipolar, two phase. All values at 20 °C unless stated.
Ratings
Model
Frame
Length
L (mm)
Step
angle
Phase
current
(A rms)
Phase
res. (Ω)
Phase
ind.
(mH)
Holding
torque
(mN·m)
Detent
torque
min / typ
(mN·m)
Rotor
inertia
(g·cm²)
Mass
(g)
Shaft
(mm)
Life (h)
KS15P-050
Ø15
can-stack
PM
13.5
18°
0.25
20
5.2
4.5
0.35 /
0.50
0.06
12
1.5
2,000
KS20P-050
Ø20
can-stack
PM
18.5
7.5°
0.35
15
6.8
11
1.0 / 1.4
1.2
25
2.0
3,000
H20-28-050
20 mm sq.
hybrid
28
1.8°
0.50
6.6
2.1
14.5
1.3 / 1.6
1.8
50
4.0
10,000
H20-33-020
20 mm sq.
hybrid
33
1.8°
0.20
46
21
22
1.8 / 2.2
2.6
60
4.0
10,000
H20-33-060
20 mm sq.
hybrid
33
1.8°
0.60
5.0
1.6
22.5
1.8 / 2.2
2.6
60
4.0
10,000
H20-42-080
20 mm sq.
hybrid
42
1.8°
0.80
4.3
1.5
36
2.6 / 3.2
3.6
80
4.0
10,000
H28-32-067
28 mm sq.
hybrid
32
1.8°
0.67
5.6
4.2
60
4.0 / 5.0
9.0
110
5.0
10,000
H20-33-060-
PG5
as above +
5.18:1
planetary
54.5
0.347°
at
output
0.60
5.0
1.6
90 at
output
n/a
2.6
94
4.0
2,500
Length L is from the mounting face to the rear cover. Leads exit radially within L on all models.
Holding torque is with both phases at rated current. Detent torque is with the windings open.
Rest positions. With the windings open, the rotor settles at the full-step positions where one phase carries the full current and the
other is at zero. They repeat every step angle. Step accuracy is ±5 % of one step, not cumulative.
Life is running hours at rated current and half of pull-out torque. H models have ball bearings, KS models have sintered sleeves.
Operating ambient -30 to +70 °C. Maximum winding temperature 130 °C.

--- page 2 of 3 ---
Kestrel Small Motors   KSM-26   January 2026
15
Pull-out torque
Measured at 12.0 V supply with a chopper drive at rated rms current, sine 1/16 microstepping. Speed is given in full steps per
second.
Pull-out torque (mN·m) against full steps per second
Model
250
500
1000
1500
2000
2500
3000
3500
4000
4500
5000
KS15P-050
3.5
3.2
2.3
1.6
1.2
-
-
-
-
-
-
KS20P-050
8.4
7.5
5.0
3.5
2.6
-
-
-
-
-
-
H20-28-050
11.5
11.4
10.5
9.1
7.7
6.5
5.5
4.8
4.2
3.8
3.4
H20-33-020
17.4
14.6
9.0
6.2
4.7
3.7
3.1
2.7
2.3
2.1
1.9
H20-33-060
18.5
18.3
17.2
15.1
12.9
11.0
9.4
8.2
7.2
6.5
5.9
H20-42-080
29.0
28.7
27.1
24.1
20.6
17.6
15.2
13.2
11.7
10.5
9.5
H28-32-067
47.6
44.8
34.0
24.9
19.2
15.6
13.0
11.2
9.8
8.7
7.9
Other supply voltages. The speed axis scales with supply voltage. To read a 12 V curve for supply V, enter it at speed × 12 / V.
Temperature. No correction from -30 to +40 °C ambient. Above +40 °C, take 8 % off the pull-out torque.
Current. Below rated current, pull-out torque at low speed falls in proportion to current.
The PG5 version uses the H20-33-060 curve at the motor shaft. Planetary head efficiency 80 %, backlash 1.5° at the output.

--- page 3 of 3 ---
Kestrel Small Motors   KSM-26   January 2026
16
Mounting and leads
Frame
Face
Mounting
Pilot (mm)
Shaft length from face (mm)
Ø15 PM
Ø15
2 × M1.6 ears on 20.0 centres
Ø6 × 0.8
5.0
Ø20 PM
Ø20
2 × M2 ears on 26.0 centres
Ø8 × 1.0
8.0
20 mm hybrid
20.0 × 20.0
4 × M2, 2.5 deep min, on 16.0 square
Ø16 × 1.5
12.0
28 mm hybrid
28.2 × 28.2
4 × M2.5, 2.5 deep min, on 23.0 square
Ø22 × 2.0
15.0
Lead colors, all models
Lead
Winding
Black
A +
Green
A -
Red
B +
Blue
B -
With current stepping A leading B, the shaft turns clockwise seen from the shaft end. Swap one pair to reverse.
```

## approved\_parts\_filter\_drive.xlsx

[Open the file](inputs/approved_parts_filter_drive.xlsx) · Excel workbook, 14 KB

**Sheet: Motors**

| Approved parts, filter wheel drive: motors |   |   |   |   |   |
|---|---|---|---|---|---|
| Vendor: Kestrel Small Motors. Performance data in KSM-26 catalog pages. List updated 2026-04-10, D. Hawkins. |   |   |   |   |   |
| Part no. | Description | Unit price, 1-24 (USD) | Unit price, 25+ (USD) | Vendor stock | Lead time (weeks) |
| KS15P-050 | Can-stack PM stepper, Ø15, 18 deg | 9.8 | 7.1 | 310 | 1 |
| KS20P-050 | Can-stack PM stepper, Ø20, 7.5 deg | 12.4 | 9.2 | 185 | 1 |
| H20-28-050 | Hybrid stepper, 20 mm sq, 28 long, 0.50 A | 34.5 | 27.8 | 96 | 1 |
| H20-33-020 | Hybrid stepper, 20 mm sq, 33 long, 0.20 A | 37 | 29.9 | 40 | 1 |
| H20-33-060 | Hybrid stepper, 20 mm sq, 33 long, 0.60 A | 37 | 29.9 | 72 | 1 |
| H20-42-080 | Hybrid stepper, 20 mm sq, 42 long, 0.80 A | 43.2 | 35.6 | 55 | 1 |
| H28-32-067 | Hybrid stepper, 28 mm sq, 32 long, 0.67 A | 31 | 24.6 | 140 | 1 |
| H20-33-060-PG5 | H20-33-060 with 5.18:1 planetary head | 92 | 78.5 | 12 | 5 |
| Leads 150 mm, 28 AWG, stripped ends. Sold each, no minimum. |   |   |   |   |   |

**Sheet: Pinions**

| Approved parts, filter wheel drive: module 0.5 stock pinions |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vendor: Dunmore Gear Stock. 20 deg pressure angle, hubless, 5.0 face. List updated 2026-04-10, D. Hawkins. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Teeth | Module | Pitch dia (mm) | OD (mm) | Face (mm) | Material | Bore (mm, H7) | Inertia (g.cm2) | Tangential load limit (N) | Vendor stock | Lead time (weeks) | Unit price, 1-24 (USD) | Unit price, 25+ (USD) |
| DS-050-12-A | 12 | 0.5 | 6 | 7 | 5 | Acetal, brass bore insert | 2 | 0.02 | 6 | 140 | 1 | 7.97 | 5.9 |
| DS-050-14-A | 14 | 0.5 | 7 | 8 | 5 | Acetal, brass bore insert | 2 | 0.03 | 6 | 95 | 1 | 7.97 | 5.9 |
| DS-050-15-A | 15 | 0.5 | 7.5 | 8.5 | 5 | Acetal, brass bore insert | 3 | 0.05 | 6 | 0 | 6 | 8.23 | 6.1 |
| DS-050-16-A | 16 | 0.5 | 8 | 9 | 5 | Acetal, brass bore insert | 4 | 0.06 | 6 | 60 | 1 | 8.37 | 6.2 |
| DS-050-18-A | 18 | 0.5 | 9 | 10 | 5 | Acetal, brass bore insert | 4 | 0.08 | 6 | 0 | 7 | 8.37 | 6.2 |
| DS-050-20-A | 20 | 0.5 | 10 | 11 | 5 | Acetal, brass bore insert | 4 | 0.1 | 8 | 118 | 1 | 8.64 | 6.4 |
| DS-050-22-A | 22 | 0.5 | 11 | 12 | 5 | Acetal, brass bore insert | 4 | 0.13 | 8 | 44 | 1 | 8.78 | 6.5 |
| DS-050-24-A | 24 | 0.5 | 12 | 13 | 5 | Acetal, brass bore insert | 4 | 0.17 | 8 | 82 | 1 | 9.05 | 6.7 |
| DS-050-25-A | 25 | 0.5 | 12.5 | 13.5 | 5 | Acetal, brass bore insert | 4 | 0.19 | 8 | 36 | 1 | 9.05 | 6.7 |
| DS-050-28-A | 28 | 0.5 | 14 | 15 | 5 | Acetal, brass bore insert | 4 | 0.28 | 8 | 51 | 1 | 9.59 | 7.1 |
| DS-050-30-A | 30 | 0.5 | 15 | 16 | 5 | Acetal, brass bore insert | 4 | 0.35 | 8 | 73 | 1 | 9.86 | 7.3 |
| DS-050-36-A | 36 | 0.5 | 18 | 19 | 5 | Acetal, brass bore insert | 4 | 0.66 | 8 | 40 | 1 | 10.8 | 8 |
| DS-050-12-B | 12 | 0.5 | 6 | 7 | 5 | Brass C360 | 3 | 0.05 | 25 | 210 | 1 | 10.53 | 7.8 |
| DS-050-16-B | 16 | 0.5 | 8 | 9 | 5 | Brass C360 | 4 | 0.16 | 25 | 160 | 1 | 11.07 | 8.2 |
| DS-050-18-B | 18 | 0.5 | 9 | 10 | 5 | Brass C360 | 4 | 0.26 | 25 | 150 | 1 | 11.34 | 8.4 |
| DS-050-20-B | 20 | 0.5 | 10 | 11 | 5 | Brass C360 | 4 | 0.41 | 25 | 175 | 1 | 11.61 | 8.6 |
| DS-050-24-B | 24 | 0.5 | 12 | 13 | 5 | Brass C360 | 4 | 0.86 | 25 | 120 | 1 | 12.29 | 9.1 |
| DS-050-25-B | 25 | 0.5 | 12.5 | 13.5 | 5 | Brass C360 | 4 | 1.02 | 25 | 0 | 4 | 12.56 | 9.3 |
| DS-050-30-B | 30 | 0.5 | 15 | 16 | 5 | Brass C360 | 4 | 2.1 | 25 | 88 | 1 | 13.77 | 10.2 |
| DS-050-16-S | 16 | 0.5 | 8 | 9 | 5 | 303 stainless | 4 | 0.15 | 40 | 30 | 2 | 19.04 | 14.1 |
| DS-050-20-S | 20 | 0.5 | 10 | 11 | 5 | 303 stainless | 4 | 0.38 | 40 | 22 | 3 | 20.12 | 14.9 |
| DS-050-24-S | 24 | 0.5 | 12 | 13 | 5 | 303 stainless | 4 | 0.8 | 40 | 30 | 2 | 21.33 | 15.8 |
| Tooth thinning for backlash 0.02 - 0.05 mm at the pitch line, all materials. Runout to bore 0.02 TIR. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Acetal runs dry against anodized aluminum, brass or steel. Brass and 303 need a light oil or grease film. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fix to motor shaft with retaining compound (shop stock, SC-38). Sold each, no minimum. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Position sensors**

| Approved parts, filter wheel drive: position sensors |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vendor: Westport Components. Hall levels in mT at the sensing element. List updated 2026-04-10, D. Hawkins. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Type | Package | Supply (V) | Operate point (mT) | Release point (mT) | Update | Supply current | Output | Unit price, 1-24 (USD) | Unit price, 25+ (USD) | Vendor stock | Lead time (weeks) | Note |
| HS-21U | Hall switch, unipolar, south pole | SOT-23 | 2.7 - 5.5 | 12 typ / 17 max | 8 min / 10 typ | Continuous, 10 us | 2.5 mA | Open drain, low = magnet present | 0.84 | 0.62 | 2400 | 1 | Home edge repeats within ±0.05 mm over -40 to +85 C with a Ø3 magnet |
| HS-24L | Hall latch, bipolar | SOT-23 | 2.7 - 5.5 | +3 typ / +5 max | -3 typ / -5 max | Continuous, 10 us | 2.5 mA | Open drain, holds last state | 0.8 | 0.59 | 1800 | 1 | Needs alternating poles to reset |
| HS-30U | Hall switch, unipolar, south pole | SOT-23 | 4.5 - 24 | 12 typ / 17 max | 8 min / 10 typ | Continuous, 10 us | 4 mA | Open drain, low = magnet present | 0.78 | 0.57 | 3100 | 1 |   |
| HS-08M | Hall switch, omnipolar, micropower | SOT-23 | 1.8 - 5.5 | 3.0 typ / 3.5 max | 1.5 min / 2.0 typ | Sampled, every 50 ms | 0.005 mA | Push-pull, low = either pole present | 0.66 | 0.48 | 5200 | 1 | Responds to north or south |
| OS-940 | Slotted interrupter, IR LED 940 nm | Through hole, 5 mm slot | 3.0 - 5.5 | n/a | n/a | Continuous, 15 us | 18 mA | Open collector | 1.95 | 1.52 | 860 | 1 | Needs a flag on the wheel |
| RS-850 | Reflective sensor, VCSEL 850 nm | SMD 3.2 x 2.0 | 3.0 - 5.5 | n/a | n/a | Continuous, 5 us | 9 mA | Open collector | 2.6 | 2.1 | 400 | 2 |   |
| Sold each on cut tape. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Magnets**

| Approved parts, filter wheel drive: sensing magnets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vendor: Westport Components. NdFeB N42, nickel plated, axially magnetized. Field facing the south pole, at 20 C. List updated 2026-04-10, D. Hawkins. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Dia (mm) | Length (mm) | Mass each (g) | Gap to sensing element (mm) | B at 0 mm offset (mT) | B at 1 mm offset (mT) | B at 2 mm offset (mT) | B at 2.5 mm offset (mT) | B at 3 mm offset (mT) | B at 3.5 mm offset (mT) | B at 4 mm offset (mT) | B at 5 mm offset (mT) | Pack size | Price per pack (USD) | Packs in stock |
| NM-3010-42 | 3 | 1 | 0.05 | 1.2 | 131 | 97.4 | 24.8 | 5.7 | -2 | -4.2 | -4.5 | -3.4 | 50 | 9.5 | 60 |
| NM-3010-42 | 3 | 1 | 0.05 | 1.5 | 97.8 | 73.4 | 24.5 | 9.3 | 1.6 | -1.6 | -2.7 | -2.7 | 50 | 9.5 | 60 |
| NM-3010-42 | 3 | 1 | 0.05 | 1.8 | 73.6 | 56.4 | 22.7 | 10.8 | 3.8 | 0.3 | -1.3 | -1.9 | 50 | 9.5 | 60 |
| NM-3020-42 | 3 | 2 | 0.11 | 1.2 | 182.5 | 138.2 | 44.4 | 16.8 | 3.5 | -2.2 | -4.2 | -4.5 | 50 | 11 | 60 |
| NM-3020-42 | 3 | 2 | 0.11 | 1.5 | 137.8 | 105.9 | 41.8 | 20 | 7.6 | 1.2 | -1.7 | -3.2 | 50 | 11 | 60 |
| NM-3020-42 | 3 | 2 | 0.11 | 1.8 | 105.3 | 82.7 | 37.8 | 20.8 | 10 | 3.7 | 0.4 | -2.1 | 50 | 11 | 60 |
| NM-2020-42 | 2 | 2 | 0.05 | 1.2 | 121.1 | 71.9 | 15.3 | 4.7 | 0.2 | -1.6 | -2.2 | -2.1 | 50 | 9 | 60 |
| NM-2020-42 | 2 | 2 | 0.05 | 1.5 | 84.2 | 54.8 | 16.2 | 6.9 | 2.2 | -0.1 | -1.1 | -1.5 | 50 | 9 | 60 |
| NM-2020-42 | 2 | 2 | 0.05 | 1.8 | 60.4 | 42.3 | 15.7 | 8 | 3.5 | 1.1 | -0.2 | -1 | 50 | 9 | 60 |
| Offset is sideways travel between magnet axis and sensing element. Minus sign = field reverses (sensor sees north). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field falls 0.11 % per deg C of magnet temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bond with epoxy SC-12 (shop stock). Sold by the pack only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hardware**

| Approved parts, filter wheel drive: boards, connector, fixings |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| List updated 2026-04-10, D. Hawkins. |   |   |   |   |   |   |   |   |
| Part no. | Description | Vendor | Unit price, 1-24 (USD) | Unit price, 25+ (USD) | Stock | Lead time (weeks) | Sold by | Note |
| BD-640-2217 | Sensor board 640-2217, bare, 2X SOT-23 + 2X 100 nF, 120 mm tail leads | In house | 5.2 | 4.1 | 60 | 1 | each | Capacitors fitted, sensors not fitted |
| CN-125-08H | J7 mating housing, 8 way, 1.25 mm pitch | Westport Components | 0.52 | 0.41 | 900 | 1 | each |   |
| CN-125-T | Crimp contact, 26-30 AWG, for CN-125-08H | Westport Components | 0.09 | 0.06 | 12000 | 1 | each | One per way |
| SK-M2x5-A2 | Screw, M2 x 5, socket head, A2, with patch | Shop | 0.14 | 0.11 | 2000 | 0 | each | Motor to plate: 4 per motor |
| SK-M2x4-A2 | Screw, M2 x 4, pan head, A2 | Shop | 0.12 | 0.09 | 1500 | 0 | each | Sensor board to plate: 2 per board |
