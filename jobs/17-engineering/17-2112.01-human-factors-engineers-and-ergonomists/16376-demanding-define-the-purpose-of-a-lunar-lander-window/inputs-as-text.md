# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HL2-CSD-0118\_crew\_station\_and\_suit.docx

[Open the file](inputs/HL2-CSD-0118_crew_station_and_suit.docx) · Word document, 37 KB

#### HL2-CSD-0118: Crew station and suit data

Halvorsen Space Systems, Inc. Crew Systems. Revision B, 6 February 2026. For use with CRP-120 and HL2-GA-0231.

##### 1. Crew station

Two identical stations, 500 mm left and right of the vehicle centreline. The crew stand on a platform, held by a hip and foot harness. The harness fixes the fore and aft position of the eye at X 2050 for every user; leaning toward the glass is not possible once the harness is locked. Each user has one platform setting, chosen before descent and held until harness release after landing.

| Item                                        | Value                                                                                                       |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Platform height above cabin floor           | 0 to 150 mm in 25 mm steps                                                                                  |
| Hand controller grip height                 | 1100 mm above cabin floor, fixed to structure, 230 mm either side of station centre                         |
| Acceptable grip height for the user         | From 150 mm below to 50 mm above the suited elbow rest height, measured from the surface the user stands on |
| Overhead above cabin floor                  | 2130 mm                                                                                                     |
| Minimum clearance, helmet crown to overhead | 25 mm                                                                                                       |
| Main display                                | Below and inboard of the window sill, readable from all platform settings                                   |

##### 2. Landing suit

Vented, not pressurized, for descent. Values are added to barefoot body dimensions.

| Item                                | Value                                         |
|-------------------------------------|-----------------------------------------------|
| Boot sole                           | +45 mm to eye, elbow and stature              |
| Helmet crown above top of head      | 85 mm                                         |
| Helmet visor, lower edge of vision  | 78 degrees below horizontal with head upright |
| Helmet visor, side vision           | 100 degrees each side                         |
| Visor transmittance                 | 0.86                                          |
| Glove effect on hand controller use | None found in the January fit check           |

Suit values were taken at the Denver fit check, 13 to 15 January 2026, eleven subjects standing erect in the harness.

##### 3. Reference population CRP-120

120 people, 60 women and 60 men, drawn to represent the range of body size we intend to fly. Measured barefoot, standing erect, mid-morning, at our Denver facility. Dimensions in mm. Each row is one person.

##### 4. Changes since revision A

Grip height moved from 1080 to 1100 mm. Platform range was 0 to 100 mm. Harness eye position confirmed on the mock-up.

## HL2-GA-0231\_revC\_cabin\_section.dxf

[Open the file](inputs/HL2-GA-0231_revC_cabin_section.dxf) · CAD drawing (DXF), 79 KB

```
Drawing with 61 objects on the layers 0, Defpoints, SHELL, FLOOR, WINDOW_ZONE, EYE_LINE, DESCENT_STAGE, TANKS, GEAR, CENTRELINE, DIMS, NOTES, BORDER
Text in the drawing:
FWD DECK EDGE, INCL BLANKET CLOSE-OUT
WINDOW ZONE (NOTE 3)
CREW EYE STATION, FROM HARNESS
CREW PLATFORM, SHOWN FULLY RAISED
HAND CONTROLLER GRIP
FWD FOOTPAD
OVERHEAD
CABIN FLOOR WL 7000
DESCENT STAGE
FOOTPAD PLANE WL 0
AFT
FORWARD (+X)
NOTES
1. SECTION AT LEFT CREW STATION, 500 LEFT OF CENTRELINE, LOOKING LEFT. RIGHT STATION SIMILAR. DIMENSIONS IN MM.
2. X FROM VEHICLE CENTRELINE, POSITIVE FORWARD. WL FROM FOOTPAD PLANE, GEAR EXTENDED AND UNLOADED.
3. WINDOW AND ITS FRAME TO STAY INSIDE WINDOW ZONE, WL 7000 TO 9150. CABIN SHELL FORWARD FACE FOLLOWS WINDOW CHOICE.
4. DECK EDGE SET BY TANK DIAMETER AND RUNS STRAIGHT ACROSS THE FRONT OF THE VEHICLE. NOT AVAILABLE FOR CHANGE.
5. SEE HL2-CSD-0118 FOR CREW STATION SETTINGS.
HALVORSEN SPACE SYSTEMS, INC.   DENVER, CO
HL-2 CREW LANDER: CABIN SECTION AT CREW STATION
DWG HL2-GA-0231   REV C   12 FEB 2026
SCALE 1:50 AT A2   UNITS MM
CONCEPT, NOT FOR MANUFACTURE
```

## HL2-GA-0231\_revC\_cabin\_section.pdf

[Open the file](inputs/HL2-GA-0231_revC_cabin_section.pdf) · PDF, 160 KB

1 drawn or scanned page (160 KB).

## HL2\_approach\_profiles\_rev4.xlsx

[Open the file](inputs/HL2_approach_profiles_rev4.xlsx) · Excel workbook, 17 KB

**Sheet: Read me**

- HL-2 approach profiles, rev 4
- Halvorsen Space Systems, GN&amp;C / M. Abernathy, 27 Feb 2026
- One row per second. time\_s = 0 is the end of the pitchover manoeuvre; negative times are the end of braking and the pitchover itself.
- altitude\_m: height of the footpad plane above the landing point.
- range\_to\_go\_m: horizontal distance from the vehicle centreline to the landing point. The landing point is dead ahead (zero crossrange) throughout.
- v\_horiz\_mps positive toward the landing point; v\_vert\_mps positive up.
- pitch\_back\_deg: tilt of the vehicle's long axis aft of local vertical. 0 = upright. When the vehicle is pitched back the front of the cabin floor is high.
- redesig\_radius\_m: how far the landing point can still be moved, any direction, with the propellant and tilt limits then remaining.
- Commit: last row with redesig\_radius\_m of 100 m or more. After that the vehicle goes where it is going.
- Profile S (shaped): flown for visibility and gentler handling. About 210 kg more propellant than F.
- Profile F (fuel-saving): later pitchover, steeper, harder braking.
- Rev 4 replaces rev 3 (Jan). Terminal descent changed to 1.5 m/s, 1.0 m/s below 8 m.

**Sheet: Profile S**

| time\_s | time\_to\_touchdown\_s | phase | altitude\_m | range\_to\_go\_m | v\_horiz\_mps | v\_vert\_mps | pitch\_back\_deg | redesig\_radius\_m |
|---|---|---|---|---|---|---|---|---|
| -12 | 134 | braking | 1342.6 | 3195.7 | 87.1 | -25.1 | 63 | 313 |
| -11 | 133 | braking | 1317.5 | 3110.4 | 83.6 | -25 | 63 | 309 |
| -10 | 132 | braking | 1292.6 | 3028.6 | 80.1 | -24.8 | 63 | 306 |
| -9 | 131 | braking | 1267.8 | 2950.2 | 76.6 | -24.7 | 63 | 303 |
| -8 | 130 | pitchover | 1243.2 | 2875.3 | 73.2 | -24.5 | 61.3 | 299 |
| -7 | 129 | pitchover | 1218.8 | 2803.6 | 70.3 | -24.4 | 56.8 | 296 |
| -6 | 128 | pitchover | 1194.4 | 2734.6 | 67.9 | -24.3 | 50.3 | 292 |
| -5 | 127 | pitchover | 1170.2 | 2667.6 | 66 | -24.2 | 42.6 | 289 |
| -4 | 126 | pitchover | 1146.1 | 2602.3 | 64.7 | -24.1 | 34.5 | 286 |
| -3 | 125 | pitchover | 1122 | 2538.2 | 63.7 | -24 | 26.8 | 282 |
| -2 | 124 | pitchover | 1098 | 2474.9 | 63 | -24 | 20.3 | 279 |
| -1 | 123 | pitchover | 1074 | 2412.2 | 62.4 | -24 | 15.8 | 275 |
| 0 | 122 | approach | 1050 | 2350 | 62 | -24 | 14.1 | 272 |
| 1 | 121 | approach | 1026 | 2288.2 | 61.6 | -23.9 | 15 | 269 |
| 2 | 120 | approach | 1002.2 | 2226.9 | 61.1 | -23.8 | 15.8 | 265 |
| 3 | 119 | approach | 978.5 | 2166.1 | 60.6 | -23.6 | 16.6 | 262 |
| 4 | 118 | approach | 954.9 | 2105.8 | 60 | -23.5 | 17.4 | 258 |
| 5 | 117 | approach | 931.5 | 2046 | 59.5 | -23.3 | 18.1 | 255 |
| 6 | 116 | approach | 908.2 | 1986.9 | 58.9 | -23.2 | 18.8 | 252 |
| 7 | 115 | approach | 885.2 | 1928.3 | 58.2 | -23 | 19.4 | 248 |
| 8 | 114 | approach | 862.3 | 1870.4 | 57.6 | -22.8 | 20 | 245 |
| 9 | 113 | approach | 839.6 | 1813.2 | 56.9 | -22.6 | 20.6 | 241 |
| 10 | 112 | approach | 817.2 | 1756.6 | 56.2 | -22.3 | 21.1 | 238 |
| 11 | 111 | approach | 794.9 | 1700.8 | 55.5 | -22.1 | 21.6 | 235 |
| 12 | 110 | approach | 773 | 1645.7 | 54.7 | -21.9 | 22.1 | 231 |
| 13 | 109 | approach | 751.2 | 1591.4 | 53.9 | -21.6 | 22.5 | 228 |
| 14 | 108 | approach | 729.8 | 1537.8 | 53.2 | -21.3 | 23 | 224 |
| 15 | 107 | approach | 708.6 | 1485.1 | 52.3 | -21 | 23.4 | 221 |
| 16 | 106 | approach | 687.7 | 1433.1 | 51.5 | -20.8 | 23.7 | 218 |
| 17 | 105 | approach | 667.1 | 1382.1 | 50.7 | -20.5 | 24.1 | 214 |
| 18 | 104 | approach | 646.8 | 1331.8 | 49.8 | -20.1 | 24.4 | 211 |
| 19 | 103 | approach | 626.8 | 1282.5 | 48.9 | -19.8 | 24.7 | 207 |
| 20 | 102 | approach | 607.1 | 1234 | 48 | -19.5 | 25 | 204 |
| 21 | 101 | approach | 587.8 | 1186.5 | 47.1 | -19.2 | 25.2 | 201 |
| 22 | 100 | approach | 568.8 | 1139.9 | 46.2 | -18.8 | 25.5 | 197 |
| 23 | 99 | approach | 550.1 | 1094.2 | 45.2 | -18.5 | 25.7 | 194 |
| 24 | 98 | approach | 531.8 | 1049.4 | 44.3 | -18.1 | 25.9 | 190 |
| 25 | 97 | approach | 513.8 | 1005.6 | 43.3 | -17.8 | 26.1 | 187 |
| 26 | 96 | approach | 496.2 | 962.8 | 42.3 | -17.4 | 26.2 | 184 |
| 27 | 95 | approach | 479 | 921 | 41.4 | -17.1 | 26.4 | 180 |
| 28 | 94 | approach | 462.1 | 880.1 | 40.4 | -16.7 | 26.5 | 177 |
| 29 | 93 | approach | 445.6 | 840.2 | 39.4 | -16.3 | 26.6 | 173 |
| 30 | 92 | approach | 429.5 | 801.4 | 38.4 | -15.9 | 26.7 | 170 |
| 31 | 91 | approach | 413.7 | 763.5 | 37.4 | -15.6 | 26.8 | 167 |
| 32 | 90 | approach | 398.4 | 726.7 | 36.3 | -15.2 | 26.8 | 163 |
| 33 | 89 | approach | 383.4 | 690.8 | 35.3 | -14.8 | 26.9 | 160 |
| 34 | 88 | approach | 368.8 | 656 | 34.3 | -14.4 | 26.9 | 156 |
| 35 | 87 | approach | 354.6 | 622.2 | 33.3 | -14 | 26.9 | 153 |
| 36 | 86 | approach | 340.7 | 589.4 | 32.3 | -13.6 | 26.9 | 150 |
| 37 | 85 | approach | 327.3 | 557.7 | 31.2 | -13.2 | 26.9 | 146 |
| 38 | 84 | approach | 314.3 | 526.9 | 30.2 | -12.8 | 26.8 | 143 |
| 39 | 83 | approach | 301.6 | 497.2 | 29.2 | -12.5 | 26.8 | 139 |
| 40 | 82 | approach | 289.4 | 468.5 | 28.2 | -12.1 | 26.7 | 136 |
| 41 | 81 | approach | 277.5 | 440.8 | 27.2 | -11.7 | 26.6 | 133 |
| 42 | 80 | approach | 266 | 414.1 | 26.2 | -11.3 | 26.5 | 129 |
| 43 | 79 | approach | 254.9 | 388.4 | 25.2 | -10.9 | 26.4 | 126 |
| 44 | 78 | approach | 244.2 | 363.7 | 24.2 | -10.5 | 26.3 | 122 |
| 45 | 77 | approach | 233.9 | 340 | 23.2 | -10.1 | 26.1 | 119 |
| 46 | 76 | approach | 223.9 | 317.3 | 22.2 | -9.8 | 25.9 | 116 |

… (76 more rows in the original file)

**Sheet: Profile F**

| time\_s | time\_to\_touchdown\_s | phase | altitude\_m | range\_to\_go\_m | v\_horiz\_mps | v\_vert\_mps | pitch\_back\_deg | redesig\_radius\_m |
|---|---|---|---|---|---|---|---|---|
| -12 | 96 | braking | 937.6 | 2054.6 | 94.5 | -27.3 | 63 | 184 |
| -11 | 95 | braking | 910.4 | 1961.9 | 91 | -27.1 | 63 | 180 |
| -10 | 94 | braking | 883.4 | 1872.7 | 87.5 | -27 | 63 | 177 |
| -9 | 93 | braking | 856.5 | 1786.9 | 84 | -26.8 | 63 | 173 |
| -8 | 92 | braking | 829.7 | 1704.6 | 80.6 | -26.7 | 63 | 170 |
| -7 | 91 | braking | 803.1 | 1625.8 | 77.1 | -26.5 | 63 | 167 |
| -6 | 90 | pitchover | 776.7 | 1550.4 | 73.7 | -26.4 | 61.5 | 163 |
| -5 | 89 | pitchover | 750.3 | 1478.3 | 70.7 | -26.2 | 57.7 | 160 |
| -4 | 88 | pitchover | 724.2 | 1408.9 | 68.2 | -26.1 | 52.4 | 156 |
| -3 | 87 | pitchover | 698.1 | 1341.8 | 66.2 | -26.1 | 46.7 | 153 |
| -2 | 86 | pitchover | 672 | 1276.5 | 64.6 | -26 | 41.4 | 150 |
| -1 | 85 | pitchover | 646 | 1212.6 | 63.2 | -26 | 37.5 | 146 |
| 0 | 84 | approach | 620 | 1150 | 62 | -26 | 36 | 143 |
| 1 | 83 | approach | 594.1 | 1088.7 | 60.6 | -25.8 | 36.6 | 139 |
| 2 | 82 | approach | 568.5 | 1028.7 | 59.2 | -25.5 | 37.1 | 136 |
| 3 | 81 | approach | 543.1 | 970.3 | 57.7 | -25.2 | 37.5 | 133 |
| 4 | 80 | approach | 518.2 | 913.3 | 56.2 | -24.8 | 37.9 | 129 |
| 5 | 79 | approach | 493.6 | 857.9 | 54.6 | -24.3 | 38.2 | 126 |
| 6 | 78 | approach | 469.5 | 804.2 | 52.9 | -23.8 | 38.4 | 122 |
| 7 | 77 | approach | 446 | 752.2 | 51.2 | -23.3 | 38.6 | 119 |
| 8 | 76 | approach | 423 | 701.9 | 49.4 | -22.7 | 38.7 | 116 |
| 9 | 75 | approach | 400.5 | 653.4 | 47.6 | -22.1 | 38.8 | 112 |
| 10 | 74 | approach | 378.8 | 606.6 | 45.8 | -21.5 | 38.8 | 109 |
| 11 | 73 | approach | 357.6 | 561.8 | 44 | -20.8 | 38.8 | 105 |
| 12 | 72 | approach | 337.2 | 518.7 | 42.1 | -20.1 | 38.8 | 101 |
| 13 | 71 | approach | 317.5 | 477.6 | 40.2 | -19.3 | 38.7 | 95 |
| 14 | 70 | approach | 298.5 | 438.4 | 38.3 | -18.6 | 38.6 | 88 |
| 15 | 69 | approach | 280.3 | 401 | 36.4 | -17.8 | 38.5 | 82 |
| 16 | 68 | approach | 262.9 | 365.6 | 34.5 | -17 | 38.3 | 76 |
| 17 | 67 | approach | 246.2 | 332 | 32.6 | -16.2 | 38.1 | 70 |
| 18 | 66 | approach | 230.4 | 300.4 | 30.7 | -15.4 | 37.9 | 65 |
| 19 | 65 | approach | 215.4 | 270.7 | 28.8 | -14.6 | 37.6 | 60 |
| 20 | 64 | approach | 201.2 | 242.8 | 26.9 | -13.8 | 37.3 | 54 |
| 21 | 63 | approach | 187.8 | 216.8 | 25.1 | -13 | 36.9 | 50 |
| 22 | 62 | approach | 175.2 | 192.6 | 23.3 | -12.2 | 36.5 | 45 |
| 23 | 61 | approach | 163.4 | 170.2 | 21.5 | -11.4 | 36 | 41 |
| 24 | 60 | approach | 152.4 | 149.5 | 19.8 | -10.6 | 35.5 | 36 |
| 25 | 59 | approach | 142.1 | 130.6 | 18.1 | -9.8 | 35 | 33 |
| 26 | 58 | approach | 132.7 | 113.3 | 16.5 | -9.1 | 34.3 | 29 |
| 27 | 57 | approach | 124 | 97.6 | 14.9 | -8.3 | 33.6 | 25 |
| 28 | 56 | approach | 116 | 83.5 | 13.3 | -7.6 | 32.9 | 22 |
| 29 | 55 | approach | 108.7 | 70.9 | 11.9 | -6.9 | 32 | 19 |
| 30 | 54 | approach | 102.1 | 59.8 | 10.5 | -6.3 | 31 | 16 |
| 31 | 53 | approach | 96.1 | 50 | 9.2 | -5.7 | 30 | 14 |
| 32 | 52 | approach | 90.7 | 41.4 | 7.9 | -5.1 | 28.8 | 11 |
| 33 | 51 | approach | 85.9 | 34.1 | 6.8 | -4.5 | 27.4 | 9 |
| 34 | 50 | approach | 81.6 | 27.9 | 5.7 | -4 | 25.9 | 7 |
| 35 | 49 | approach | 77.8 | 22.7 | 4.7 | -3.6 | 24.2 | 6 |
| 36 | 48 | approach | 74.4 | 18.4 | 3.9 | -3.2 | 22.3 | 4 |
| 37 | 47 | approach | 71.4 | 14.9 | 3.1 | -2.8 | 20.2 | 3 |
| 38 | 46 | approach | 68.7 | 12.2 | 2.4 | -2.5 | 17.7 | 2 |
| 39 | 45 | approach | 66.3 | 10 | 1.9 | -2.3 | 14.8 | 1 |
| 40 | 44 | approach | 64.1 | 8.4 | 1.5 | -2.1 | 11.6 | 0 |
| 41 | 43 | approach | 62 | 7.1 | 1.2 | -2 | 7.8 | 0 |
| 42 | 42 | approach | 60 | 6 | 1 | -2 | 3.5 | 0 |
| 43 | 41 | terminal | 58.2 | 5 | 0.9 | -1.5 | 3.2 | 0 |
| 44 | 40 | terminal | 56.8 | 4.2 | 0.8 | -1.5 | 3.2 | 0 |
| 45 | 39 | terminal | 55.2 | 3.4 | 0.7 | -1.5 | 3.2 | 0 |
| 46 | 38 | terminal | 53.8 | 2.7 | 0.6 | -1.5 | 3.2 | 0 |

… (38 more rows in the original file)

## HL2\_crew\_reference\_population\_CRP-120.csv

[Open the file](inputs/HL2_crew_reference_population_CRP-120.csv) · CSV table, 5 KB

| ref\_id | sex | age\_yr | stature\_mm | standing\_eye\_height\_mm | shoulder\_height\_mm | standing\_elbow\_rest\_height\_mm | body\_mass\_kg |
|---|---|---|---|---|---|---|---|
| CRP-001 | M | 52 | 1886 | 1786 | 1516 | 1166 | 92.0 |
| CRP-002 | F | 33 | 1728 | 1615 | 1413 | 1057 | 64.5 |
| CRP-003 | F | 35 | 1646 | 1524 | 1328 | 1062 | 63.0 |
| CRP-004 | F | 37 | 1731 | 1630 | 1425 | 1097 | 72.1 |
| CRP-005 | M | 35 | 1872 | 1753 | 1545 | 1189 | 79.1 |
| CRP-006 | F | 51 | 1555 | 1459 | 1264 | 1019 | 50.4 |
| CRP-007 | F | 53 | 1601 | 1507 | 1309 | 1010 | 59.0 |
| CRP-008 | F | 46 | 1684 | 1568 | 1374 | 1070 | 57.3 |
| CRP-009 | F | 32 | 1718 | 1611 | 1416 | 1083 | 60.0 |
| CRP-010 | M | 33 | 1788 | 1675 | 1473 | 1137 | 76.9 |
| CRP-011 | F | 39 | 1602 | 1487 | 1298 | 996 | 54.2 |
| CRP-012 | F | 42 | 1651 | 1539 | 1347 | 1032 | 62.9 |
| CRP-013 | F | 47 | 1546 | 1435 | 1271 | 947 | 61.6 |
| CRP-014 | M | 43 | 1868 | 1758 | 1537 | 1182 | 83.1 |
| CRP-015 | M | 37 | 1719 | 1598 | 1409 | 1080 | 78.5 |
| CRP-016 | F | 35 | 1701 | 1591 | 1400 | 1054 | 68.4 |
| CRP-017 | M | 48 | 1790 | 1689 | 1459 | 1119 | 80.0 |
| CRP-018 | M | 50 | 1800 | 1680 | 1454 | 1127 | 79.0 |
| CRP-019 | M | 31 | 1747 | 1640 | 1415 | 1126 | 79.4 |
| CRP-020 | M | 33 | 1854 | 1737 | 1527 | 1153 | 84.0 |
| CRP-021 | F | 42 | 1599 | 1495 | 1310 | 1008 | 55.8 |
| CRP-022 | F | 41 | 1623 | 1524 | 1325 | 1047 | 62.6 |
| CRP-023 | F | 54 | 1668 | 1575 | 1360 | 1062 | 65.9 |
| CRP-024 | M | 44 | 1828 | 1723 | 1498 | 1152 | 85.4 |
| CRP-025 | F | 41 | 1599 | 1490 | 1316 | 993 | 53.9 |
| CRP-026 | F | 42 | 1680 | 1565 | 1375 | 1029 | 61.8 |
| CRP-027 | M | 48 | 1747 | 1645 | 1427 | 1102 | 69.4 |
| CRP-028 | M | 46 | 1713 | 1601 | 1386 | 1061 | 66.7 |
| CRP-029 | M | 35 | 1814 | 1702 | 1452 | 1137 | 86.2 |
| CRP-030 | F | 50 | 1696 | 1603 | 1406 | 1064 | 62.7 |
| CRP-031 | M | 50 | 1778 | 1654 | 1508 | 1124 | 72.0 |
| CRP-032 | F | 55 | 1728 | 1625 | 1418 | 1120 | 64.0 |
| CRP-033 | M | 51 | 1776 | 1656 | 1494 | 1120 | 85.9 |
| CRP-034 | M | 38 | 1816 | 1703 | 1510 | 1133 | 87.9 |
| CRP-035 | M | 39 | 1792 | 1657 | 1477 | 1122 | 89.1 |
| CRP-036 | M | 47 | 1705 | 1599 | 1417 | 1052 | 75.9 |
| CRP-037 | F | 47 | 1668 | 1555 | 1350 | 1072 | 64.8 |
| CRP-038 | F | 49 | 1581 | 1467 | 1275 | 966 | 50.6 |
| CRP-039 | F | 53 | 1629 | 1529 | 1336 | 1014 | 61.1 |
| CRP-040 | F | 38 | 1669 | 1565 | 1376 | 1056 | 63.2 |
| CRP-041 | F | 55 | 1703 | 1602 | 1391 | 1086 | 68.8 |
| CRP-042 | F | 31 | 1679 | 1558 | 1390 | 1058 | 65.4 |
| CRP-043 | F | 32 | 1591 | 1488 | 1311 | 996 | 53.6 |
| CRP-044 | F | 56 | 1682 | 1566 | 1374 | 1050 | 64.1 |
| CRP-045 | F | 55 | 1616 | 1514 | 1329 | 1027 | 60.0 |
| CRP-046 | M | 38 | 1829 | 1717 | 1499 | 1124 | 75.8 |
| CRP-047 | F | 34 | 1682 | 1570 | 1370 | 1023 | 64.6 |
| CRP-048 | M | 39 | 1669 | 1557 | 1352 | 1067 | 75.1 |
| CRP-049 | M | 32 | 1770 | 1665 | 1454 | 1110 | 70.1 |
| CRP-050 | M | 54 | 1748 | 1645 | 1437 | 1128 | 75.3 |
| CRP-051 | M | 48 | 1693 | 1589 | 1393 | 1051 | 68.4 |
| CRP-052 | F | 46 | 1512 | 1391 | 1232 | 961 | 54.2 |
| CRP-053 | M | 37 | 1639 | 1533 | 1333 | 1056 | 72.5 |
| CRP-054 | M | 43 | 1709 | 1595 | 1405 | 1057 | 82.4 |
| CRP-055 | M | 35 | 1662 | 1555 | 1342 | 1081 | 79.0 |
| CRP-056 | M | 51 | 1833 | 1725 | 1518 | 1149 | 86.4 |
| CRP-057 | F | 43 | 1565 | 1453 | 1281 | 1002 | 46.7 |
| CRP-058 | F | 31 | 1713 | 1605 | 1399 | 1090 | 67.2 |
| CRP-059 | F | 37 | 1656 | 1534 | 1347 | 1036 | 61.8 |

… (61 more rows in the original file)

## NPW\_HL2\_window\_concepts\_revB.xlsx

[Open the file](inputs/NPW_HL2_window_concepts_revB.xlsx) · Excel workbook, 9 KB

**Sheet: Concepts**

| Natoma Pressure Window Company: HL-2 window concepts for discussion |   |   |   |   |
|---|---|---|---|---|
| K. Hanson, 24 Feb 2026, rev B. Per crew station (two per vehicle, mirror image). Dimensions in mm, heights above cabin floor, X forward of vehicle centreline. |   |   |   |   |
| Item | Vista | Kestrel | Deepwell | Split (upper + chin) |
| Idea | Big, upright, square-on view. Widest pane we can offer. | Tall narrow pane leaned out at the top, sill close in to the crew. | Kestrel carried down to thigh height. | Short upright upper pane plus a small port down by the toes. |
| Sill, X | 2350 | 2330 | 2330 | 2350 |
| Sill, height | 1240 | 1020 | 800 | 1450 |
| Clear length along glass | 870 | 1170 | 1400 | 650 |
| Lean from vertical, deg (top forward) | 0 | 20 | 20 | 0 |
| Clear width | 560 | 460 | 460 | 560 |
| Stack depth, inboard to outboard clear edge | 95 | 95 | 110 | 95 |
| Pane areal mass, kg/m2 | 74 | 74 | 74 | 74 |
| Frame and seal, kg per m of clear perimeter | 5.2 | 5.2 | 5.2 | 5.2 |
| Panes, kg | 36.0528 | 39.8268 | 47.656 | 26.936 |
| Frame and seal, kg | 14.872 | 16.952 | 19.344 | 12.584 |
| Chin port, kg | 0 | 0 | 0 | 11 |
| Assembly mass per station, kg | 50.9248 | 56.7788 | 67 | 50.52 |
| What can be changed | Head can come down up to 200. Sill sits on the main ring frame and stays put. | Head can come down up to 200 by shortening the pane. Sill, lean and width stay (console below, frame bay either side). | Head can come down up to 200. Sill, lean and width stay. | Upper pane as Vista. Chin port fixed. |

**Sheet: Notes**

- Sill and head positions are the inboard clear edges. The outboard clear opening is the same size, carried square to the glass through the stack depth. Nothing inside the tunnel is transparent.
- Sill height and X are at the bottom inboard clear edge. "Clear length" runs up the glass from there.
- Each pane is centred on its crew station, 500 mm left or right of vehicle centreline.
- Split: chin port inboard clear opening runs from X 2550, height 50 (aft lower edge) to X 2700, height 300 (forward upper edge), 260 wide.
- Stack: two redundant pressure panes, one micrometeoroid/thermal pane. Stack and areal mass from A. Perry sizing note SN-441, good to about 5%.
- All four sit inside the window zone on HL2-GA-0231.
- The old "Porthole" concept (Nov) was dropped at the January review.

## RFCP-HL2-0417\_descent\_windows.pdf

[Open the file](inputs/RFCP-HL2-0417_descent_windows.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
RFCP-HL2-0417   Halvorsen Space Systems, Inc.
Page 1
Request for Concept Papers RFCP-HL2-0417
Descent crew station windows, HL-2 crew lander
Halvorsen Space Systems, Inc., Denver, CO. Issued 20 February 2026. Papers due 3 April 2026.
Crew systems: Folake Ivanova. Guidance and trajectories: Madison Abernathy.
1. What we are asking
HL-2 will land two crew and their cargo near the lunar south pole. The vehicle lands itself. The crew stand at
two stations, watch, and can move the landing point or abort. Our first cabin layout had windows because
landers have windows. Before we cut two large holes in a pressure vessel we want the reason written down.
We are asking a small number of window and display firms for a concept paper on one question: during
descent and just after landing, what is direct view through a window for on this vehicle, and what does
that purpose require of the window, the crew station and the rest of the vehicle? A paper that argues for
no window is acceptable. A brochure is not.
2. What the paper should contain
Ten pages at most, figures included. State the purpose or purposes, and those you considered and rejected.
Give the geometry in vehicle coordinates. Say under which landing conditions the purpose is met and under
which it is not. Comment on the draft requirements in section 6, with replacement wording where you think a
draft cannot or should not stand. Say what you do not know and what is the least costly test that would settle
it. We will fold the best arguments into the system requirements review in June.
3. Mission outline
Event
Elapsed time
Notes
Launch and transfer
Day 1 to 5
Crew in the transfer vehicle
Lunar orbit, lander checkout
Day 5 to 8
Crew move to HL-2 on day 7
Descent and landing
Day 8
Crew in landing suits, vented, visors down, standing in harness
Surface stay
Day 8 to 15
Cabin is the habitat. Crew watch each other and the lander
surroundings from inside
Ascent
Day 15
Docking is by sensor and a separate overhead port, not part of
this request
Pitchover turns the vehicle from its braking attitude so that the crew station faces the landing area. Two
approach profiles are being carried, S and F, and are supplied as second-by-second tables. F is lighter by
about 210 kg of propellant. The trajectory board chooses in June and at present leans toward F. The crew
may move the landing point up to commit, which is the last moment at which it can still be moved 100 m. After
landing the vehicle may sit tilted by as much as 8 degrees in any direction.
4. How the vehicle chooses where to land
A lidar hazard map is built during approach and shown to the crew on the main display with the selected
landing point marked. Two external cameras on the descent stage can be shown on the same display. Map,
cameras and display share one processor string and one power bus. Vehicle touchdown limits are a rock of
0.5 m and a local slope of 10 degrees. Plume analysis has dust hiding the surface from about 50 m altitude
down to contact, from any viewpoint on the vehicle; the radar altimeter and inertial system carry the last part of
the descent.

--- page 2 of 2 ---
RFCP-HL2-0417   Halvorsen Space Systems, Inc.
Page 2
5. Light at the landing site
Approach heading is 214 degrees on the site grid, the same for every opportunity. Sun azimuth below is the
direction from the site toward the Sun, on the same grid, both measured clockwise. Figures are for the time of
touchdown. Take solar illuminance at normal incidence as 133,000 lux and local soil albedo as 0.12.
Opportunity
Day in window
Sun azimuth, deg
Sun elevation, deg
L1
0
25.0
2.0
L2
4
336.2
2.6
L3
11
250.9
1.5
L4
13
226.5
0.9
We expect to launch to whichever opportunity is open and do not want to give any of them up without a
reason.
6. Draft requirements for comment
These were written quickly and have not been tested against each other. We do not expect all of them to
survive.
No.
Draft wording
W-1
The landing point shall be in direct view of both crew from the end of pitchover to touchdown.
W-2
The forward footpad shall be in direct view at contact.
W-3
Every member of the crew reference population, suited, shall be able to use the window for its purpose at a
platform setting the crew station allows.
W-4
After landing, the local horizon shall be in direct view from each station with the vehicle at rest at any tilt up to the
landing limit.
W-5
Window assembly mass shall not exceed 54 kg per crew station.
W-6
The window and its frame shall stay within the window zone on HL2-GA-0231.
W-7
Direct view shall allow the crew to detect surface hazards that exceed the touchdown limits in time to move the
landing point 100 m.
W-8
The window shall meet W-1 to W-7 at every landing opportunity and on either approach profile.
7. Supporting data
HL2-GA-0231 rev C, cabin section at crew station. HL-2 approach profiles rev 4. HL2-CSD-0118, crew station
and suit data. CRP-120, crew reference population. The descent stage, gear and crew station are not open for
change in this request. Window concept, use of the platform, trajectory preference and operating limits are.
Angles up and down from the crew station should be quoted from the body horizontal, a line parallel to the
cabin floor.
```

## TR-26-03\_run\_file.csv

[Open the file](inputs/TR-26-03_run_file.csv) · CSV table, 103 KB

| run\_no | date | participant | block | condition | scene | site\_truth | map\_status | sun\_elev\_deg | sun\_rel\_az\_deg | response | t\_command\_s | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01-12 | P01 | 1 | W | U05 | unsafe | n/a | 9 | 140 | redesignate | 10.9 |   |
| 2 | 2026-01-12 | P01 | 1 | W | U20 | unsafe | n/a | 9 | 140 | accept | 3.8 |   |
| 3 | 2026-01-12 | P01 | 1 | W | U16 | unsafe | n/a | 9 | 105 | redesignate | 5.3 |   |
| 4 | 2026-01-12 | P01 | 1 | W | S06 | safe | n/a | 9 | 105 | accept | 5.3 |   |
| 5 | 2026-01-12 | P01 | 1 | W | U05 | unsafe | n/a | 9 | 105 | redesignate | 12.2 |   |
| 6 | 2026-01-12 | P01 | 1 | W | S13 | safe | n/a | 9 | 140 | accept | 11.8 |   |
| 7 | 2026-01-12 | P01 | 1 | W | U03 | unsafe | n/a | 9 | 140 | redesignate | 9.1 |   |
| 8 | 2026-01-12 | P01 | 1 | W | U09 | unsafe | n/a | 9 | 140 | redesignate | 14.6 |   |
| 9 | 2026-01-12 | P01 | 1 | W | U14 | unsafe | n/a | 9 | 105 | redesignate | 6.7 |   |
| 10 | 2026-01-12 | P01 | 1 | W | U03 | unsafe | n/a | 9 | 105 | redesignate | 9.7 |   |
| 11 | 2026-01-12 | P01 | 1 | W | U19 | unsafe | n/a | 9 | 140 | redesignate | 12.4 |   |
| 12 | 2026-01-12 | P01 | 1 | W | U17 | unsafe | n/a | 9 | 140 | redesignate | 17.8 |   |
| 13 | 2026-01-12 | P01 | 1 | W | U11 | unsafe | n/a | 9 | 140 | redesignate | 8.3 |   |
| 14 | 2026-01-12 | P01 | 1 | W | U24 | unsafe | n/a | 9 | 140 | redesignate | 9.6 |   |
| 15 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | redesignate | 4.7 |   |
| 16 | 2026-01-12 | P01 | 1 | W | S08 | safe | n/a | 9 | 140 | redesignate | 6.4 |   |
| 17 | 2026-01-12 | P01 | 1 | W | S11 | safe | n/a | 9 | 140 | accept | 6.1 |   |
| 18 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | redesignate | 23.9 |   |
| 19 | 2026-01-12 | P01 | 1 | W | U23 | unsafe | n/a | 9 | 105 | redesignate | 4.5 |   |
| 20 | 2026-01-12 | P01 | 1 | W | U20 | unsafe | n/a | 9 | 105 | accept | 7.1 |   |
| 21 | 2026-01-12 | P01 | 1 | W | U01 | unsafe | n/a | 9 | 140 | redesignate | 7.4 |   |
| 22 | 2026-01-12 | P01 | 1 | W | U05 | unsafe | n/a | 9 | 140 | redesignate | 5.6 |   |
| 23 | 2026-01-12 | P01 | 1 | W | U18 | unsafe | n/a | 9 | 105 | redesignate | 6.0 |   |
| 24 | 2026-01-12 | P01 | 1 | W | S18 | safe | n/a | 9 | 140 | redesignate | 5.0 |   |
| 25 | 2026-01-12 | P01 | 1 | W | S03 | safe | n/a | 9 | 140 | accept | 10.4 |   |
| 26 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | redesignate | 11.7 |   |
| 27 | 2026-01-12 | P01 | 1 | W | U06 | unsafe | n/a | 9 | 140 | redesignate | 7.6 |   |
| 28 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | accept | 5.0 |   |
| 29 | 2026-01-12 | P01 | 1 | W | S13 | safe | n/a | 9 | 140 | redesignate | 11.5 |   |
| 30 | 2026-01-12 | P01 | 1 | W | S08 | safe | n/a | 9 | 140 | accept | 13.4 |   |
| 31 | 2026-01-12 | P01 | 1 | W | S19 | safe | n/a | 9 | 140 | redesignate | 6.1 |   |
| 32 | 2026-01-12 | P01 | 1 | W | S23 | safe | n/a | 9 | 140 | redesignate | 10.2 |   |
| 33 | 2026-01-12 | P01 | 1 | W | S24 | safe | n/a | 9 | 105 | redesignate | 13.2 |   |
| 34 | 2026-01-12 | P01 | 1 | W | S21 | safe | n/a | 9 | 105 | accept | 8.0 |   |
| 35 | 2026-01-12 | P01 | 1 | W | S04 | safe | n/a | 9 | 105 | redesignate | 9.4 |   |
| 36 | 2026-01-12 | P01 | 1 | W | S23 | safe | n/a | 9 | 105 | redesignate | 12.2 |   |
| 37 | 2026-01-12 | P01 | 2 | C | S09 | safe | n/a | 9 | 140 | accept | 9.7 |   |
| 38 | 2026-01-12 | P01 | 2 | C | S17 | safe | n/a | 9 | 140 | redesignate | 11.0 |   |
| 39 | 2026-01-12 | P01 | 2 | C | U02 | unsafe | n/a | 9 | 140 | redesignate | 9.4 |   |
| 40 | 2026-01-12 | P01 | 2 | C | U16 | unsafe | n/a | 9 | 140 | accept | 12.4 |   |
| 41 | 2026-01-12 | P01 | 2 | C | U21 | unsafe | n/a | 9 | 140 | redesignate | 7.4 |   |
| 42 | 2026-01-12 | P01 | 2 | C | S12 | safe | n/a | 9 | 105 | redesignate | 9.1 |   |
| 43 | 2026-01-12 | P01 | 2 | C | U15 | unsafe | n/a | 9 | 140 | redesignate | 11.6 |   |
| 44 | 2026-01-12 | P01 | 2 | C | S02 | safe | n/a | 9 | 105 | redesignate | 9.8 |   |
| 45 | 2026-01-12 | P01 | 2 | C | U16 | unsafe | n/a | 9 | 105 | redesignate | 5.9 |   |
| 46 | 2026-01-12 | P01 | 2 | C | S24 | safe | n/a | 9 | 140 | accept | 14.6 |   |
| 47 | 2026-01-12 | P01 | 2 | C | S19 | safe | n/a | 9 | 105 | accept | 8.0 |   |
| 48 | 2026-01-12 | P01 | 2 | C | S24 | safe | n/a | 9 | 140 | accept | 6.6 |   |
| 49 | 2026-01-12 | P01 | 2 | C | U21 | unsafe | n/a | 9 | 140 | accept | 5.7 |   |
| 50 | 2026-01-12 | P01 | 2 | C | U22 | unsafe | n/a | 9 | 140 | accept | 5.5 |   |
| 51 | 2026-01-12 | P01 | 2 | C | U03 | unsafe | n/a | 9 | 105 | redesignate | 7.3 |   |
| 52 | 2026-01-12 | P01 | 2 | C | U15 | unsafe | n/a | 9 | 105 | redesignate | 6.6 |   |
| 53 | 2026-01-12 | P01 | 2 | C | S08 | safe | n/a | 9 | 140 | redesignate | 6.4 |   |
| 54 | 2026-01-12 | P01 | 2 | C | S07 | safe | n/a | 9 | 105 | accept | 6.8 |   |
| 55 | 2026-01-12 | P01 | 2 | C | S22 | safe | n/a | 9 | 140 | accept | 8.8 |   |
| 56 | 2026-01-12 | P01 | 2 | C | S20 | safe | n/a | 9 | 105 | accept | 8.7 |   |
| 57 | 2026-01-12 | P01 | 2 | C | U04 | unsafe | n/a | 9 | 105 | accept | 5.6 |   |
| 58 | 2026-01-12 | P01 | 2 | C | S19 | safe | n/a | 9 | 140 | accept | 6.3 |   |
| 59 | 2026-01-12 | P01 | 2 | C | U05 | unsafe | n/a | 9 | 140 | redesignate | 6.4 |   |

… (1,677 more rows in the original file)

## TR-26-03\_window\_trial\_report.docx

[Open the file](inputs/TR-26-03_window_trial_report.docx) · Word document, 67 KB

#### TR-26-03: Landing site judgement with and without a window

Natoma Pressure Window Company, Sacramento. Sophia Banks, test laboratory. 20 February 2026.

##### Summary

Twelve pilots judged simulated lunar landing sites through a mocked-up window, from a camera picture, from a hazard map, or from the map and window together. With the window alone they detected 90% of unsafe sites, against 78% with the camera picture. Adding the window to the hazard map raised detection from 69% to 85%. Average decision time with map and window was 10.5 seconds.

(picture)

##### Method

- Participants: twelve current helicopter or fixed-wing test pilots, eleven men and one woman, age 34 to 52, all with corrected vision of 20/20 or better. Flight suits, no helmet.

- Window: full-size Vista opening over a projected scene. Participants stood with the eye held at 1720 mm above the floor by an adjustable step. The landing point sat at a constant 48 degrees below horizontal for the whole run.

- Scenes: 24 safe and 24 unsafe. An unsafe scene had a block field with blocks of 3 m or larger, or a crater rim 15 m or more across, at the landing point. Sun elevation 9 degrees, Sun 105 or 140 degrees from the approach heading. No dust.

- Task: accept the landing point or redesignate with the hand controller. Time runs from the landing point coming into view (or the display coming on) to the command. Participants could take as long as they wished.

- Hazard map: correct in most runs. In one third of the unsafe runs with a map, the map was made to miss the hazard and show the site as clear. Participants were told beforehand that the map could be wrong.

- Each participant did 36 runs in each of the four conditions, 18 safe and 18 unsafe, in blocks. Order of blocks was rotated.

##### Results

| Condition                 | Unsafe sites detected | Mean decision time, all runs (s) |
|---------------------------|-----------------------|----------------------------------|
| W: window only            | 90%                   | 8.9                              |
| C: camera picture only    | 78%                   | 8.4                              |
| H: hazard map only        | 69%                   | 6.4                              |
| HW: hazard map and window | 85%                   | 10.5                             |

A run counted as a detection when the participant redesignated away from an unsafe site. Commands on safe sites are in the run file and are not reported here.

##### Run file

TR-26-03_run_file.csv holds all 1736 runs, including 8 void runs that were repeated at once. condition is W, C, H or HW. map_status is correct, missed or n/a. response is accept or redesignate, blank for a void run.

##### Comments from participants

"With the map I mostly looked at the map." (P08)

"I only went out the window when something on the display bothered me, or I had time left." (P05)

"Camera was fine. I would just rather look at the real thing." (P11)

## call\_notes\_2026-03-10.txt

[Open the file](inputs/call_notes_2026-03-10.txt) · text, 1 KB

```
Call with Halvorsen, Tue 10 March 2026, 10:00
On: Folake Ivanova, Madison Abernathy (Halvorsen). Luz Hollis, Walter Meyer (us).
Typed up by Luz, sorry for the shorthand

- Folake: wants the argument, not the product. Three other firms writing. She
  will read ours herself and then hand it to her chief engineer, who thinks
  windows are nostalgia.
- Walter asked if W-1..W-8 are fixed. No. "Tell us what you would write instead."
- Madison: F is ahead with the board because of the 210 kg. Nobody from crew
  systems has given her a reason to keep S. She would listen to a number.
- Madison: neither profile can be shaped further before June. It is S or F.
- Cameras: two on the descent stage, forward and down. Same box runs cameras,
  hazard map and the display. A second box is "not in the plan but not crazy".
- How often is the map wrong? Madison: do not know yet. Expect rarely. Bench
  testing in the fall.
- Crew will have trained on it for a year and will probably trust it.
- Walter: how long do they have once the site comes into view? Madison: it is in
  the tables, work it out.
- Deck: tanks are bought. Not moving.
- Folake asked us to keep it readable. Her chief engineer is not a human
  factors person.
- Follow up: Luz to send paper by 3 April.
```

## email\_thread\_window\_pick.eml

[Open the file](inputs/email_thread_window_pick.eml) · email, 2 KB

```
From: John Hawkins <jhawkins@natomawindow.com>
To: Luz Hollis <lhollis@natomawindow.com>
Cc: Kwame Hanson <khanson@natomawindow.com>, <>
Date: Thu, 12 Mar 2026 16:42:10 -0700
Subject: RE: RE: HL-2 window, which one are we leading with?

All good stuff. I still think this is Vista's to lose. It is under their mass
number as it stands, it photographs well, and Sophia's trial was run on it:
90% against 78% for a camera, and people made up their minds in about ten
seconds. Short crew are covered because Halvorsen's platform goes up 150 mm.

On the Sun, Olivia's switchable tint is the answer and nobody else in this
competition has it. I would put that on page one. Bright Sun, dark glass, done.

And if Folake really wants to see the footpad, offer Split as the option.

John

-----Original Message-----
From: Olivia Tidwell
Sent: Thursday, March 12, 2026 11:08 AM
To: Kwame Hanson; John Hawkins; Luz Hollis
Cc: Aaron Perry
Subject: RE: HL-2 window, which one are we leading with?

Tint numbers, since John asked. Full stack, visible band, measured on the
300 mm coupons:

  clear state   0.71
  dark state    0.02
  switching     about 12 s clear to dark at 20 C, slower cold
  haze          0.4% new

It is even over the whole pane, we cannot darken part of it. Adds under 1 kg.
We also have the plain roll-up shade from the hyperbaric line, opaque black,
stops anywhere on its track. Nobody ever asks for that one.

Olivia

-----Original Message-----
From: Kwame Hanson
Sent: Wednesday, March 11, 2026 5:20 PM
To: John Hawkins; Luz Hollis
Cc: Olivia Tidwell; Aaron Perry
Subject: HL-2 window, which one are we leading with?

Rev B of the concept sheet is on the drive. Masses: Vista 50.9, Kestrel 56.8,
Deepwell 67.0, Split 50.5. The limit is 54. Aaron says the ring frame under
the Vista sill is not negotiable, and the console stops Kestrel's sill going
any lower. Heads can come down up to 200 on any of the single panes.

Deepwell has by far the best look-down if that is what they care about. I would
need to find 13 kg.

Kwame
```
