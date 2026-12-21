# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B14\_A-101\_background.dxf

[Open the file](inputs/B14_A-101_background.dxf) · CAD drawing (DXF), 67 KB

```
Drawing with 160 objects on the layers 0, Defpoints, A-WALL, A-DOOR, A-GLAZ, A-SKYL, A-CLNG-GRID, A-CLNG-DIFF, A-EQPM, A-EQPM-MONO, A-RACK, A-ANNO-ROOM, A-ANNO-TAGS, A-ANNO-DIMS, E-LITE, E-LITE-ZONE, E-LITE-CTRL, E-LITE-TEXT
Text in the drawing:
W1
W2
W3
W4
W5
W6
W7
SK1
SK2
SK3
SK4
D1
D2
LP-14
101 METER SHOP
102 PARTS STORES
103 TRAINING ROOM
104 SUPERVISOR
105 CORRIDOR
BUILDING 14 - FLOOR AND CEILING PLAN   UNITS: FEET   0,0 = SW INSIDE CORNER OF ROOM 101
```

## B14\_A-101\_plan.pdf

[Open the file](inputs/B14_A-101_plan.pdf) · PDF, 9 KB

```
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
BENCH
TEST 1
TEST 2
ISSUE COUNTER
AISLE 1
AISLE 2
AISLE 3
AISLE 4
RECEIVING
W1
W2
W3
W4
W5
W6
W7
SK1
SK2
SK3
SK4
D1
D2
1-TON MONORAIL, RAIL AT 12'-6" AFF  (SEE NOTE 4)
LP-14
101  METER SHOP
102  PARTS STORES
103  TRAINING ROOM
104  SUPERVISOR
105  CORRIDOR
84'-0"
30'-0"
16'-0"
46'-6"
60'-0"
13'-6"
10'-0"
35'-6"
24'-0"  (RM 103)
0
10
20
30
40
50
60
70
80
90
100
110
120
130
0
10
20
30
40
50
60
1  FLOOR AND CEILING PLAN
SCALE 3/32" = 1'-0"  (11 x 17)     Grid figures are feet from 0,0 = SW inside corner of Room 101
N
TRUE N
ROOM SCHEDULE
RM
NAME
CLEAR DIM FT
SF
CEILING
HEIGHT AFF
101
METER SHOP
84 x 60
5,040
Exposed deck
18'-0"
102
PARTS STORES
46.5 x 35.5
1,651
Exposed deck
18'-0"
103
TRAINING ROOM
30 x 24
720
2x4 lay-in
9'-6"
104
SUPERVISOR
16 x 13.5
216
2x4 lay-in
9'-6"
105
CORRIDOR
16 x 10
160
2x4 lay-in
9'-6"
SKYLIGHTS (NEW UNITS, RF-2289)
TAG
ROUGH OPENING
CENTER X, Y (FT)
GLAZING
SK1
8'-0" (E-W) x 4'-0" (N-S)
12, 36
Prismatic diffusing
SK2
8'-0" (E-W) x 4'-0" (N-S)
32, 36
Prismatic diffusing
SK3
8'-0" (E-W) x 4'-0" (N-S)
52, 36
Prismatic diffusing
SK4
8'-0" (E-W) x 4'-0" (N-S)
72, 36
Prismatic diffusing
WINDOWS (SOUTH WALL)
TAG
FROM X
TO X
SILL
HEAD
W1
6
16
4'-0"
10'-0"
W2
21
31
4'-0"
10'-0"
W3
36
46
4'-0"
10'-0"
W4
51
61
4'-0"
10'-0"
W5
88
98
3'-0"
8'-0"
W6
101
111
3'-0"
8'-0"
W7
118
128
3'-0"
8'-0"
ROLL-UP DOORS
TAG
SIZE
TYPE
D1
12 x 12
Insulated, no lites
D2
10 x 10
Insulated, no lites
U/S DECK 18'-0"
MONORAIL 12'-6"
HEAD 10'-0"
SILL 4'-0"
SKYLIGHT, FLUSH CURB
BENCH 3'-0"
SOUTH
NORTH
2  SECTION, ROOM 101 LOOKING WEST
SCALE 3/32" = 1'-0"
NOTES
1. Record plan field checked 14 Apr 2026. Dimensions are to inside wall faces. All walls run full height to deck.
2. Racks in 102 are 8'-0" high. Aisles 6'-6" clear, centered at x = 89.75, 100.25, 110.75, 121.25.
3. Ceiling grids in 103, 104 and 105 are existing and stay. Diffusers shown stay.
4. Keep luminaires 3'-0" clear of the monorail centerline (y = 24).
5. Battery egress units and exit signs were replaced in 2024 and stay (not shown).
ELYSIAN BASIN
MUNICIPAL WATER
DISTRICT
Facilities Engineering
Los Angeles, California
SITE
Fletcher Yard
BUILDING
14 - Meter Shop
PROJECT
FE-26-031 Relight
RELATED
RF-2289 Reroof
DRAWN
H. Lane
CHECKED
M. Scott
DATE
20 Apr 2026
REV
2
TITLE
Floor & Ceiling Plan
SHEET
A-101
```

## B14\_daylight\_hourly.csv

[Open the file](inputs/B14_daylight_hourly.csv) · CSV table, 430 KB

| # EBMWD FE-26-031 / RF-2289  Building 14 Fletcher Yard - annual daylight run with new RF-2289 skylights | electric lights off |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| # Run 22 Apr 2026 | D. Lopez. Typical weather year on the 2026 calendar. Hour = clock hour beginning (6 = 6:00 to 7:00) | average over the hour. |   |   |   |   |   |   |   |   |
| # Horizontal foot-candles at the calc plane at each zone's controlling (darkest) point. SKY = skylit | PRI = primary sidelit | SEC = secondary sidelit. 101/103/104 = room. |   |   |   |   |   |   |   |   |
| # yard\_open = 1 when the yard calendar has the building open (Mon-Fri 6:00-17:00 less 11 holidays; 2750 h). |   |   |   |   |   |   |   |   |   |   |
| date | dow | hour | yard\_open | 101\_SKY\_fc | 101\_PRI\_fc | 101\_SEC\_fc | 103\_PRI\_fc | 103\_SEC\_fc | 104\_PRI\_fc | 104\_SEC\_fc |
| 2026-01-01 | Thu | 0 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 1 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 2 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 3 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 4 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 5 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 6 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 7 | 0 | 7.2 | 12.2 | 4.7 | 9.9 | 4.0 | 10.8 | 4.7 |
| 2026-01-01 | Thu | 8 | 0 | 17.7 | 55.7 | 21.0 | 44.5 | 16.5 | 46.8 | 21.1 |
| 2026-01-01 | Thu | 9 | 0 | 30.4 | 71.2 | 30.3 | 63.7 | 23.5 | 64.1 | 29.7 |
| 2026-01-01 | Thu | 10 | 0 | 39.7 | 74.5 | 33.1 | 62.4 | 25.5 | 69.4 | 29.9 |
| 2026-01-01 | Thu | 11 | 0 | 42.2 | 75.6 | 32.9 | 65.5 | 24.5 | 69.0 | 31.5 |
| 2026-01-01 | Thu | 12 | 0 | 45.5 | 78.4 | 31.8 | 64.7 | 25.7 | 68.9 | 32.1 |
| 2026-01-01 | Thu | 13 | 0 | 37.3 | 74.3 | 29.6 | 65.3 | 23.4 | 63.6 | 30.9 |
| 2026-01-01 | Thu | 14 | 0 | 28.9 | 71.4 | 30.6 | 59.8 | 22.8 | 66.4 | 30.0 |
| 2026-01-01 | Thu | 15 | 0 | 17.6 | 48.3 | 19.5 | 40.4 | 15.2 | 44.0 | 19.8 |
| 2026-01-01 | Thu | 16 | 0 | 5.7 | 7.9 | 3.2 | 6.1 | 2.5 | 6.8 | 3.1 |
| 2026-01-01 | Thu | 17 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 18 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 19 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 20 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 21 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 22 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-01 | Thu | 23 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 0 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 1 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 2 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 3 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 4 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 5 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 6 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 7 | 1 | 6.2 | 6.0 | 2.5 | 5.1 | 1.9 | 5.4 | 2.3 |
| 2026-01-02 | Fri | 8 | 1 | 10.5 | 10.4 | 4.5 | 9.3 | 3.4 | 9.9 | 4.4 |
| 2026-01-02 | Fri | 9 | 1 | 11.7 | 11.2 | 4.5 | 9.1 | 3.4 | 9.7 | 4.4 |
| 2026-01-02 | Fri | 10 | 1 | 14.4 | 11.7 | 5.0 | 10.3 | 3.9 | 10.8 | 5.1 |
| 2026-01-02 | Fri | 11 | 1 | 15.3 | 15.5 | 6.6 | 12.7 | 4.6 | 13.3 | 6.1 |
| 2026-01-02 | Fri | 12 | 1 | 14.9 | 14.2 | 6.2 | 12.9 | 4.7 | 13.5 | 6.1 |
| 2026-01-02 | Fri | 13 | 1 | 14.0 | 12.1 | 4.9 | 10.4 | 4.2 | 11.2 | 5.0 |
| 2026-01-02 | Fri | 14 | 1 | 14.2 | 14.9 | 6.4 | 12.7 | 5.1 | 13.9 | 6.3 |
| 2026-01-02 | Fri | 15 | 1 | 10.4 | 9.6 | 4.1 | 8.4 | 3.2 | 8.7 | 3.9 |
| 2026-01-02 | Fri | 16 | 1 | 5.6 | 4.9 | 2.3 | 4.5 | 1.7 | 4.8 | 2.2 |
| 2026-01-02 | Fri | 17 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 18 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 19 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 20 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 21 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 22 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-02 | Fri | 23 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 0 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 1 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 2 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 3 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 4 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 5 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-01-03 | Sat | 6 | 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

… (8,705 more rows in the original file)

## B14\_existing\_lighting\_survey.xlsx

[Open the file](inputs/B14_existing_lighting_survey.xlsx) · Excel workbook, 10 KB

**Sheet: Luminaire survey**

| Building 14, Fletcher Yard: existing interior lighting survey |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Surveyed by M. Scott, 14 Apr 2026. Input W from ballast labels. WO 88412. One line per luminaire. |   |   |   |   |   |   |   |
| Tag | Room | Type | Lamps | Input W | LP-14 ckt | Switched from | Condition |
| 14-01 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 1 | LP-14 breaker | OK |
| 14-02 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 1 | LP-14 breaker | OK |
| 14-03 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 1 | LP-14 breaker | Lamp out |
| 14-04 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 1 | LP-14 breaker | OK |
| 14-05 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 1 | LP-14 breaker | OK |
| 14-06 | 101 | HID high bay, retrofit LED lamp | (1) LED corn lamp | 205 | 1 | LP-14 breaker | Lamp swapped by yard, 2021 |
| 14-07 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 3 | LP-14 breaker | OK |
| 14-08 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 3 | LP-14 breaker | OK |
| 14-09 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 3 | LP-14 breaker | Lens yellowed |
| 14-10 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 3 | LP-14 breaker | OK |
| 14-11 | 101 | HID high bay, retrofit LED lamp | (1) LED corn lamp | 205 | 3 | LP-14 breaker | Lamp swapped by yard, 2021 |
| 14-12 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 3 | LP-14 breaker | OK |
| 14-13 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 5 | LP-14 breaker | OK |
| 14-14 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 5 | LP-14 breaker | Cycling |
| 14-15 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 5 | LP-14 breaker | OK |
| 14-16 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 5 | LP-14 breaker | OK |
| 14-17 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 5 | LP-14 breaker | Lamp out |
| 14-18 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 5 | LP-14 breaker | OK |
| 14-19 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 7 | LP-14 breaker | OK |
| 14-20 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 7 | LP-14 breaker | Lens missing |
| 14-21 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 7 | LP-14 breaker | OK |
| 14-22 | 101 | HID high bay, retrofit LED lamp | (1) LED corn lamp | 205 | 7 | LP-14 breaker | Lamp swapped by yard, 2021 |
| 14-23 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 7 | LP-14 breaker | OK |
| 14-24 | 101 | HID high bay, 16 in reflector | (1) M400/U | 458 | 7 | LP-14 breaker | OK |
| 14-25 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-26 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-27 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-28 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | One lamp out |
| 14-29 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-30 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-31 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-32 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-33 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-34 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | Sockets brittle |
| 14-35 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-36 | 102 | 8 ft strip, open | (2) F96T8 | 110 | 9 | Wall switch at D2 | OK |
| 14-37 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-38 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | Lens cracked |
| 14-39 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-40 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-41 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-42 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-43 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-44 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-45 | 103 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-46 | 104 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-47 | 104 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-48 | 104 | 2x4 troffer, prismatic | (3) F32T8 | 88 | 11 | Wall switch | OK |
| 14-49 | 105 | 1x4 troffer, prismatic | (2) F32T8 | 59 | 11 | Wall switch | OK |
| 14-50 | 105 | 1x4 troffer, prismatic | (2) F32T8 | 59 | 11 | Wall switch | OK |

**Sheet: Night readings**

| Night light readings, electric light only, 14 Apr 2026, 8:15 pm to 9:30 pm |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Meter: Konica Minolta T-10A, cal due Nov 2026. Foot-candles. |   |   |   |   |   |   |
| Room | Height | Points | Average fc | Min fc | Max fc | Comment |
| 101 | 3 ft | 30 | 37 | 14 | 61 | Dark at NW corner and between rows over the test benches |
| 102 | Floor | 16 | 13 | 5 | 24 | Labels on lower shelves hard to read |
| 103 | 30 in | 12 | 46 | 29 | 58 |   |
| 104 | 30 in | 6 | 52 | 41 | 60 |   |
| 105 | Floor | 4 | 15 | 11 | 18 |   |

**Sheet: Panel LP-14**

| Panel LP-14, 480Y/277 V, 3 ph, 4 W, 100 A main lugs, 24 circuit, Building 14 Room 101 west wall |   |   |   |
|---|---|---|---|
| Directory checked against the panel 14 Apr 2026. Fed from MSB-F ckt 9. |   |   |   |
| Ckt | Breaker | Description | Connected VA |
| 1 | 20A 1P | Rm 101 high bays, tags 01-06 | 2495 |
| 2 | 20A 1P | Exterior wall packs, N and W | 310 |
| 3 | 20A 1P | Rm 101 high bays, tags 07-12 | 2495 |
| 4 | 20A 1P | Exterior wall packs, S and E | 310 |
| 5 | 20A 1P | Rm 101 high bays, tags 13-18 | 2748 |
| 6 | 20A 1P | Egress units and exit signs | 180 |
| 7 | 20A 1P | Rm 101 high bays, tags 19-24 | 2495 |
| 8 | 20A 1P | Unit heater fan UH-1 (277 V) | 620 |
| 9 | 20A 1P | Rm 102 strips | 1320 |
| 10 | 20A 1P | Spare | 0 |
| 11 | 20A 1P | Rms 103, 104, 105 troffers | 1174 |
| 12 | 20A 1P | Spare | 0 |
| 13 | - | Space | 0 |
| 14 | - | Space | 0 |
| 15 | - | Space | 0 |
| 16 | - | Space | 0 |
| 17 | - | Space | 0 |
| 18 | - | Space | 0 |
| 19 | - | Space | 0 |
| 20 | - | Space | 0 |
| 21 | - | Space | 0 |
| 22 | - | Space | 0 |
| 23 | - | Space | 0 |
| 24 | - | Space | 0 |

## EBMWD\_approved\_lighting\_2026.xlsx

[Open the file](inputs/EBMWD_approved_lighting_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Luminaires**

| EBMWD approved interior luminaires, 2026 blanket (BPO 26-0118) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All units 120-277 V, 0-10 V driver, dim to 10% light then off on relay. Photometrics from LM-79 reports on file. Issued 12 Jan 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Type | Description | Catalog no. | Use | Delivered lumens | Input W, full | Input W at 10% light | lm/W | Spacing criterion (SC) | CCT / CRI | L90 hours | Size | CU table |
| LHB-120 | Linear LED high bay, 2 ft body, wide | Corvane LX2-12L-40K-W | High bay | 12000 | 77 | 10.5 | 156 | 1.3 | 4000 K / 80 | &gt;60,000 | 24 x 18 in | LHB series |
| LHB-150 | Linear LED high bay, 2 ft body, wide | Corvane LX2-15L-40K-W | High bay | 15000 | 98 | 13 | 153 | 1.3 | 4000 K / 80 | &gt;60,000 | 24 x 18 in | LHB series |
| LHB-180 | Linear LED high bay, 4 ft body, wide | Corvane LX4-18L-40K-W | High bay | 18000 | 117 | 16 | 154 | 1.3 | 4000 K / 80 | &gt;60,000 | 48 x 18 in | LHB series |
| LHB-240 | Linear LED high bay, 4 ft body, wide | Corvane LX4-24L-40K-W | High bay | 24000 | 160 | 21 | 150 | 1.3 | 4000 K / 80 | &gt;60,000 | 48 x 18 in | LHB series |
| RHB-130 | Round LED high bay, 90 deg lens | Hollis Bay R13-40-90 | High bay | 13000 | 92 | 12.5 | 141 | 1 | 4000 K / 80 | &gt;60,000 | 13 in dia | RHB series |
| RHB-180 | Round LED high bay, 90 deg lens | Hollis Bay R18-40-90 | High bay | 18000 | 126 | 17 | 143 | 1 | 4000 K / 80 | &gt;60,000 | 15 in dia | RHB series |
| LS-048 | LED strip, 4 ft, aisle lens | Tamarack Lighting TS4-48-40K | Aisle / low bay | 4800 | 32 | 4.5 | 150 | 1.3 | 4000 K / 80 | &gt;60,000 | 48 x 4 in | LS series |
| LS-090 | LED strip, 8 ft, aisle lens | Tamarack Lighting TS8-90-40K | Aisle / low bay | 9000 | 62 | 8.5 | 145 | 1.3 | 4000 K / 80 | &gt;60,000 | 96 x 4 in | LS series |
| TR-26 | Recessed LED troffer 2x4, lay-in | Norwell Panelite 24-26-35K | Lay-in ceiling | 2600 | 19 | 2.9 | 137 | 1.3 | 3500 K / 80 | &gt;54,000 | 2 x 4 ft | TR / TN series |
| TR-33 | Recessed LED troffer 2x4, lay-in | Norwell Panelite 24-33-35K | Lay-in ceiling | 3300 | 25 | 3.7 | 132 | 1.3 | 3500 K / 80 | &gt;54,000 | 2 x 4 ft | TR / TN series |
| TR-44 | Recessed LED troffer 2x4, lay-in | Norwell Panelite 24-44-35K | Lay-in ceiling | 4400 | 34 | 4.9 | 129 | 1.3 | 3500 K / 80 | &gt;54,000 | 2 x 4 ft | TR / TN series |
| TN-20 | Recessed LED troffer 1x4, lay-in | Norwell Panelite 14-20-35K | Lay-in ceiling | 2000 | 17 | 2.5 | 118 | 1.3 | 3500 K / 80 | &gt;54,000 | 1 x 4 ft | TR / TN series |
| TN-32 | Recessed LED troffer 1x4, lay-in | Norwell Panelite 14-32-35K | Lay-in ceiling | 3200 | 25 | 3.6 | 128 | 1.3 | 3500 K / 80 | &gt;54,000 | 1 x 4 ft | TR / TN series |

**Sheet: CU tables**

| Coefficients of utilization, zonal cavity method, floor cavity reflectance 20% |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CU is on delivered lumens, so luminaire efficiency is already in. Interpolate on RCR. |   |   |   |   |   |   |   |
| LHB series |   |   |   |   |   |   |   |
| Ceiling refl. % | 80 | 80 | 70 | 70 | 50 | 50 | 30 |
| Wall refl. % | 50 | 30 | 50 | 30 | 50 | 30 | 30 |
| RCR 0 | 1.19 | 1.19 | 1.16 | 1.16 | 1.11 | 1.11 | 1.06 |
| RCR 1 | 1.07 | 1.03 | 1.05 | 1.01 | 1 | 0.98 | 0.95 |
| RCR 2 | 0.96 | 0.9 | 0.94 | 0.89 | 0.91 | 0.86 | 0.84 |
| RCR 3 | 0.86 | 0.79 | 0.85 | 0.78 | 0.82 | 0.76 | 0.74 |
| RCR 4 | 0.77 | 0.7 | 0.76 | 0.69 | 0.74 | 0.67 | 0.66 |
| RCR 5 | 0.69 | 0.61 | 0.68 | 0.61 | 0.66 | 0.6 | 0.59 |
| RCR 6 | 0.62 | 0.54 | 0.62 | 0.54 | 0.6 | 0.53 | 0.52 |
| RCR 7 | 0.56 | 0.48 | 0.56 | 0.48 | 0.54 | 0.47 | 0.46 |
| RCR 8 | 0.51 | 0.43 | 0.5 | 0.43 | 0.49 | 0.42 | 0.41 |
| RCR 9 | 0.46 | 0.38 | 0.46 | 0.38 | 0.45 | 0.38 | 0.37 |
| RCR 10 | 0.42 | 0.34 | 0.42 | 0.34 | 0.41 | 0.34 | 0.33 |
| RHB series |   |   |   |   |   |   |   |
| Ceiling refl. % | 80 | 80 | 70 | 70 | 50 | 50 | 30 |
| Wall refl. % | 50 | 30 | 50 | 30 | 50 | 30 | 30 |
| RCR 0 | 1.19 | 1.19 | 1.16 | 1.16 | 1.11 | 1.11 | 1.06 |
| RCR 1 | 1.09 | 1.05 | 1.06 | 1.04 | 1.02 | 1 | 0.97 |
| RCR 2 | 0.99 | 0.94 | 0.97 | 0.93 | 0.94 | 0.9 | 0.88 |
| RCR 3 | 0.9 | 0.84 | 0.89 | 0.83 | 0.86 | 0.81 | 0.79 |
| RCR 4 | 0.82 | 0.75 | 0.81 | 0.74 | 0.79 | 0.73 | 0.72 |
| RCR 5 | 0.75 | 0.67 | 0.74 | 0.67 | 0.72 | 0.66 | 0.65 |
| RCR 6 | 0.68 | 0.61 | 0.67 | 0.6 | 0.65 | 0.59 | 0.58 |
| RCR 7 | 0.62 | 0.54 | 0.61 | 0.54 | 0.6 | 0.53 | 0.53 |
| RCR 8 | 0.56 | 0.49 | 0.56 | 0.49 | 0.55 | 0.48 | 0.48 |
| RCR 9 | 0.52 | 0.44 | 0.51 | 0.44 | 0.5 | 0.43 | 0.43 |
| RCR 10 | 0.47 | 0.4 | 0.47 | 0.4 | 0.46 | 0.39 | 0.39 |
| LS series |   |   |   |   |   |   |   |
| Ceiling refl. % | 80 | 80 | 70 | 70 | 50 | 50 | 30 |
| Wall refl. % | 50 | 30 | 50 | 30 | 50 | 30 | 30 |
| RCR 0 | 1.19 | 1.19 | 1.16 | 1.16 | 1.11 | 1.11 | 1.06 |
| RCR 1 | 1.07 | 1.04 | 1.05 | 1.02 | 1.01 | 0.98 | 0.95 |
| RCR 2 | 0.96 | 0.91 | 0.94 | 0.89 | 0.91 | 0.87 | 0.84 |
| RCR 3 | 0.87 | 0.8 | 0.85 | 0.79 | 0.82 | 0.77 | 0.75 |
| RCR 4 | 0.78 | 0.7 | 0.77 | 0.69 | 0.74 | 0.68 | 0.67 |
| RCR 5 | 0.7 | 0.62 | 0.69 | 0.61 | 0.67 | 0.6 | 0.59 |
| RCR 6 | 0.63 | 0.55 | 0.62 | 0.55 | 0.6 | 0.54 | 0.53 |
| RCR 7 | 0.57 | 0.49 | 0.56 | 0.49 | 0.55 | 0.48 | 0.47 |
| RCR 8 | 0.52 | 0.44 | 0.51 | 0.43 | 0.5 | 0.43 | 0.42 |
| RCR 9 | 0.47 | 0.39 | 0.46 | 0.39 | 0.45 | 0.38 | 0.38 |
| RCR 10 | 0.43 | 0.35 | 0.42 | 0.35 | 0.41 | 0.34 | 0.34 |
| TR / TN series |   |   |   |   |   |   |   |
| Ceiling refl. % | 80 | 80 | 70 | 70 | 50 | 50 | 30 |
| Wall refl. % | 50 | 30 | 50 | 30 | 50 | 30 | 30 |
| RCR 0 | 1.19 | 1.19 | 1.16 | 1.16 | 1.11 | 1.11 | 1.06 |
| RCR 1 | 1.05 | 1.01 | 1.03 | 0.99 | 0.99 | 0.96 | 0.92 |
| RCR 2 | 0.93 | 0.87 | 0.91 | 0.85 | 0.88 | 0.83 | 0.8 |
| RCR 3 | 0.82 | 0.75 | 0.81 | 0.74 | 0.78 | 0.72 | 0.7 |
| RCR 4 | 0.73 | 0.65 | 0.72 | 0.64 | 0.69 | 0.63 | 0.61 |
| RCR 5 | 0.65 | 0.56 | 0.64 | 0.56 | 0.62 | 0.55 | 0.54 |
| RCR 6 | 0.58 | 0.49 | 0.57 | 0.49 | 0.55 | 0.48 | 0.47 |
| RCR 7 | 0.52 | 0.43 | 0.51 | 0.43 | 0.5 | 0.42 | 0.42 |
| RCR 8 | 0.47 | 0.38 | 0.46 | 0.38 | 0.45 | 0.38 | 0.37 |
| RCR 9 | 0.43 | 0.34 | 0.42 | 0.34 | 0.41 | 0.33 | 0.33 |
| RCR 10 | 0.39 | 0.31 | 0.38 | 0.3 | 0.37 | 0.3 | 0.3 |

**Sheet: Controls**

| EBMWD approved lighting controls, 2026 blanket (BPO 26-0118) |   |   |   |   |
|---|---|---|---|---|
| Type | Description | Catalog no. | Coverage / capacity | Notes |
| ZC-1 | Zone controller, one relay and one 0-10 V channel, 120/277 V | Lumenar ZC1-277 | 16 A ballast/LED, up to 40 drivers | One per control zone. Takes occupancy, photosensor and wall station inputs. Reports kWh. |
| LCP-T | Network time clock and lighting gateway | Lumenar GW-8 | Up to 60 devices per gateway | Holds the yard calendar. Mount beside the panel. |
| PS-O | Open loop photosensor, aimed at skylight | Lumenar PS-SKY | One signal can feed several zones | Mount in or beside skylight well, sees daylight only. |
| PS-C | Closed loop photosensor, ceiling or stem mount | Lumenar PS-CL | 8 to 16 ft mounting. Views a circle about as wide as its height above the work | Must see its own zone only. Keep out of direct view of luminaires and windows. |
| OS-C | Ceiling occupancy sensor, dual technology | Lumenar OS-DT500 | 500 sf at 8 to 10 ft | Occupancy or vacancy mode. |
| OS-K | Corridor occupancy sensor, PIR | Lumenar OS-HALL | 10 x 40 ft at 8 to 10 ft |   |
| OS-A | Aisle occupancy sensor, PIR, narrow view | Lumenar OS-AISLE | 8 x 40 ft (20 ft each way) at 12 to 18 ft | One per aisle, centered on the aisle. |
| OS-H | High mount occupancy sensor, PIR | Lumenar OS-HB | 20 ft radius at 12 to 18 ft | Open areas. |
| WS-D | Wall station, on/off, raise/lower | Lumenar WS-4 | Up to 4 zones | Plate engraved by zone. |
| WS-O | Wall override switch, 2 hour | Lumenar WS-2H | 1 zone or group | After-hours use with time clock. |

## ES-410\_interior\_lighting\_standard.pdf

[Open the file](inputs/ES-410_interior_lighting_standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
EBMWD ES-410 Rev 5
Page 1
ES-410 Interior Lighting: Shops, Stores and Support Spaces
Elysian Basin Municipal Water District, Facilities Engineering Standards. Revision 5, effective 5 January 2026.
Approved: L. Carter, Engineering Manager.
1 Purpose
1.1  Light the task with the fewest connected watts that hold the target, then keep the lights down or off whenever
daylight or an empty room allows it.
1.2  The power limits below are District limits. Energy Code forms are prepared by Plan Review from the finished
design.
2 Design criteria
Space
Target,
maintained
average fc
Calc plane
Luminaire
height AFF
Cavity reflectance
ceiling / wall / floor
%
Light
loss
factor
Power
limit W/sf
Meter / equipment shop
50
3.0 ft AFF
14.5 ft
50 / 30 / 20
0.81
0.50
Parts stores (racked)
20
Floor
14 ft
50 / 30 / 20
0.81
0.35
Training / meeting room
30
2.5 ft AFF
Ceiling, 9.5 ft
80 / 50 / 20
0.85
0.50
Private office
30
2.5 ft AFF
Ceiling, 9.5 ft
80 / 50 / 20
0.85
0.50
Corridor
10
Floor
Ceiling, 9.5 ft
80 / 50 / 20
0.85
0.35
2.1  Use the reflectances as effective cavity values with no further correction. Light loss factor covers lamp lumen
and dirt depreciation.
3 Luminaires and layout
3.1  Choose from the current approved list. One luminaire type per room unless there is a reason.
3.2  Size by the lumen method (zonal cavity). In racked stores, multiply by a further 0.80 for rack obstruction.
3.3  Luminaire spacing: no more than SC times the height of the luminaire above the calc plane, in each direction.
Distance from a wall to the first row: no more than half of that.
3.4  In racked stores put a row on the centerline of each aisle and light the receiving strip as its own row.
3.5  Keep luminaires out from under skylight openings. In lay-in ceilings, luminaires sit in full grid tiles clear of
diffusers.
3.6  Run rows parallel to the windows so each row can dim on its own.
4 Daylit zones
4.1  Skylit: the skylight rough opening plus 0.7 times the ceiling height in every direction, stopped at full-height
walls.
4.2  Primary sidelit: from the window wall in by one window head height, for the width of the window plus half a
head height each side.
4.3  Secondary sidelit: the next head height in, same width. Stop all zones at full-height walls and merge zones
that touch or overlap.
4.4  A luminaire belongs to the zone its center falls in. If zones overlap, primary comes first, then skylit, then
secondary.

--- page 2 of 2 ---
EBMWD ES-410 Rev 5
Page 2
5 Controls
5.1  Every luminaire in a daylit zone gets continuous dimming from a photosensor, whatever the wattage. Skylit,
primary and secondary luminaires are separate control zones. Luminaires outside daylit zones are never
dimmed by a photosensor.
5.2  Daylight dimming holds daylight plus electric light at the target. It goes to 10% light at the lowest, then off when
daylight alone reaches 150% of target. Fade 30 seconds or slower, off delay 10 minutes.
5.3  High-end trim: cap every zone so that electric light alone gives the target and no more (trim = target divided by
design fc).
5.4  Shops: yard calendar on the time clock, on at opening, off at closing, with 2 hour wall overrides. No occupancy
sensors over running equipment.
5.5  Racked stores: one occupancy zone per aisle, plus receiving. Dim to 20% after 15 minutes empty, off at
closing.
5.6  Training rooms and offices: manual on, raise/lower at the door, automatic off after 20 minutes empty.
5.7  Corridors: occupancy sensor, dim to 50% after 15 minutes empty, off at closing.
6 Energy estimate
6.1  Existing: surveyed input watts of every luminaire, lamps burning or not, times building open hours.
6.2  New: open hours only, hour by hour for daylit zones using the daylight run at the zone's controlling point.
Electric light needed = (target less daylight) divided by design fc, held between 10% and the trim level. Zones
off under 5.2 draw nothing. Take input watts as a straight line between the 10% and full values in the
approved list.
6.3  Then take off the occupancy credit: racked stores 35%, training rooms 30%, offices 25%, corridors 40%, shops
none.
7 Design package
7.1  Lighting plan: to scale on the architectural background. Luminaires with type tags, daylit zone outlines, control
zone and circuit for each luminaire, sensors and wall stations, legend.
7.2  Lighting workbook: luminaire schedule, room calculations, control zone schedule with settings, energy
estimate. Live formulas where practical.
```
