# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OPS-07\_flight\_path\_standard\_rev5.docx

[Open the file](inputs/OPS-07_flight_path_standard_rev5.docx) · Word document, 38 KB

Black River Skyworks, Watertown NY. Document OPS-07, revision 5, 9 February 2026. Owner: Roy Park, chief pilot.

#### 1 What this covers

Every path file that goes on the aircraft for a show. It applies to show segments, rehearsals and camera tests. It does not cover launch and landing, which the ground station handles, or pyro, which is OPS-03.

#### 2 Fleet

We own 112 Corvane L4 aircraft. A show flies 96, numbered 1 to 96. The other 16 are spares and take over the number of the aircraft they replace. All 96 stay in the air for the whole show. An aircraft that is not needed in a picture stays in the fence with its light off.

#### 3 Axes and units

Meters and seconds. x is east and y is north of the pad datum, z is up from the pad datum. Bearings are true. Every file for a site uses the axes on that site plan.

#### 4 Path file

One CSV per segment, ten rows per second per aircraft, sorted by time and then by aircraft. The first row is time 0.0 and the last is the segment length. Give positions to the millimeter.

| Column        | Meaning                                            |
|---------------|----------------------------------------------------|
| t_s           | seconds from the start of the segment, one decimal |
| drone_id      | 1 to 96                                            |
| x_m, y_m, z_m | position the aircraft is told to be at, site axes  |
| r, g, b       | light, 0 to 255. 0,0,0 is off                      |

The aircraft flies a straight line between rows. The light changes the moment its row is reached and holds until the next one.

#### 5 Limits

These already allow for wind up to our 8 m/s show limit. Do not add a margin for wind. The loader measures them on the path file over any half second and rejects the file if one aircraft goes over.

| Quantity                              | Limit    |
|---------------------------------------|----------|
| Horizontal speed                      | 6.0 m/s  |
| Climb                                 | 3.0 m/s  |
| Descent                               | 2.0 m/s  |
| Acceleration, all directions together | 2.5 m/s² |

#### 6 Spacing

Aircraft need more room above and below than side to side because of the air they push down. We use one figure for both. Take the distance between two aircraft with the height difference divided by 1.5:

spacing = √( Δx² + Δy² + (Δz / 1.5)² )

Spacing is never under 2.0 m between any two aircraft, lit or dark, at any time. This is measured where the aircraft are in the air. The loader cannot check it, so the programmer does.

#### 7 Fence

Every aircraft stays inside the flight fence on the site plan, and between its floor and ceiling, at all times.

#### 8 Handover between segments

A segment starts with each aircraft hovering where the last segment left it, and ends with each aircraft hovering where the next one picks it up. Aircraft keep their numbers. At the end of the segment each aircraft must really be within 0.25 m of its pick-up point and stopped. A locked segment is not reopened.

#### 9 Revision history

| Rev | Date       | Change                                                            |
|-----|------------|-------------------------------------------------------------------|
| 3   | 2024-11-18 | Moved to L4 aircraft                                              |
| 4   | 2025-06-02 | Descent limit cut from 2.5 to 2.0 m/s after the Clayton rehearsal |
| 5   | 2026-02-09 | Single spacing figure replaces the two separate ones              |

## belfry\_cue\_sheet\_v6.xlsx

[Open the file](inputs/belfry_cue_sheet_v6.xlsx) · Excel workbook, 7 KB

**Sheet: Seg 4 Belfry**

| BELFRY  (Bell Night segment 4)  cue sheet for guide mix v6 |   |   |   |   |
|---|---|---|---|---|
| A. Lockhart  2026-04-08.  Times are seconds from the top of the segment, which is also 0:00 of belfry\_guide\_v6.mp3. |   |   |   |   |
| Cue | Time s | Music | Picture | Note |
| 4.01 | 0 | Low drone, nothing on top | Dark. Skein has just gone out. | Starts where segment 3 leaves us |
| 4.02 | 14 | Strings open | Bell begins to appear | Complete by 16, hanging still, hold a breath before the first strike |
| 4.03 | 18.02 | Bell, strike 1 | Bell swinging | Gerald's own recording of the bell |
| 4.04 | free | Bell, strikes 2 to 8 | Bell swinging | Not on the grid. I left his timing alone, follow the track |
| 4.05 | 42.6 | Bell, strike 9, louder | Last strike, swallows break out of the bell | Birds in the track from here |
| 4.06 | 52 | Harmony turns | Swallows turn over the water |   |
| 4.07 | 60 | Build | Swallows start finding the brig | Ten seconds of rise |
| 4.08 | 70 | BRASS HIT | Brig complete, all colors | This is the big one. Has to land |
| 4.09 | 77.5 | Brass, second phrase | Brig under way |   |
| 4.10 | 84.5 | Brass, third phrase | Brig under way |   |
| 4.11 | 91 | Brass, last phrase | Brig under way |   |
| 4.12 | 98 | Out | Brig goes out | Hold her right to the end of the chord |
| 4.13 | 116 | Low drone ends | Dark. Segment 5 lights up on the next downbeat | Segment 5 is locked |

**Sheet: Running order**

| Seg | Title | Show start | Length s | Programmer | Status |
|---|---|---|---|---|---|
| 1 | First Light | 0:00 | 84 | Yuki | locked |
| 2 | Stone Street | 1:24 | 131 | Yuki | locked |
| 3 | Skein | 3:35 | 104 | Gabriel | locked 2026-04-03 |
| 4 | Belfry | 5:19 | 116 | Gabriel | OPEN |
| 5 | Two Fifty | 7:15 | 98 | Yuki | locked 2026-04-06 |
| 6 | Goodnight | 8:53 | 72 | Yuki | locked |

## belfry\_drawings\_revC.dxf

[Open the file](inputs/belfry_drawings_revC.dxf) · CAD drawing (DXF), 31 KB

```
Drawing with 27 objects on the layers 0, Defpoints, BELL_BODY, BELL_LIP, BELL_BANDS, BELL_YOKE, BELL_CLAPPER, PIVOT, BRIG_HULL, BRIG_BOWSPRIT, BRIG_MASTS, BRIG_SAILS, BRIG_JIB, BRIG_SPANKER, BRIG_ENSIGN, BRIG_SEA, NOTES
Text in the drawing:
BELL - pivot at 0,0 - drawing units, no scale
BRIG ONEIDA - waterline y=0, midships x=180 on this sheet (x=0 in the points file) - drawing units, no scale
Y. Harrison 2026-03-30  rev C  approved B. Lawson 2026-04-02
```

## belfry\_guide\_v6.mp3

[Open the file](inputs/belfry_guide_v6.mp3) · sound, 1.3 MB

Sound file (1,361 KB).

## belfry\_points.csv

[Open the file](inputs/belfry_points.csv) · CSV table, 7 KB

| drawing | pt | part | x | y | r | g | b |
|---|---|---|---|---|---|---|---|
| BELL | 1 | body | -46.5 | -88.0 | 255 | 176 | 64 |
| BELL | 2 | body | -45.02 | -83.07 | 255 | 176 | 64 |
| BELL | 3 | body | -41.97 | -78.95 | 255 | 176 | 64 |
| BELL | 4 | body | -38.56 | -75.08 | 255 | 176 | 64 |
| BELL | 5 | body | -35.84 | -70.7 | 255 | 176 | 64 |
| BELL | 6 | body | -33.45 | -66.13 | 255 | 176 | 64 |
| BELL | 7 | body | -31.46 | -61.37 | 255 | 176 | 64 |
| BELL | 8 | body | -29.78 | -56.49 | 255 | 176 | 64 |
| BELL | 9 | body | -28.38 | -51.52 | 255 | 176 | 64 |
| BELL | 10 | body | -27.21 | -46.5 | 255 | 176 | 64 |
| BELL | 11 | body | -26.23 | -41.43 | 255 | 176 | 64 |
| BELL | 12 | body | -25.53 | -36.32 | 255 | 176 | 64 |
| BELL | 13 | body | -24.98 | -31.19 | 255 | 176 | 64 |
| BELL | 14 | body | -24.1 | -26.11 | 255 | 176 | 64 |
| BELL | 15 | body | -22.56 | -21.19 | 255 | 176 | 64 |
| BELL | 16 | body | -19.68 | -16.96 | 255 | 176 | 64 |
| BELL | 17 | body | -15.31 | -14.3 | 255 | 176 | 64 |
| BELL | 18 | body | -10.32 | -13.06 | 255 | 176 | 64 |
| BELL | 19 | body | -5.16 | -13.0 | 255 | 176 | 64 |
| BELL | 20 | body | 0.0 | -13.0 | 255 | 176 | 64 |
| BELL | 21 | body | 5.16 | -13.0 | 255 | 176 | 64 |
| BELL | 22 | body | 10.32 | -13.06 | 255 | 176 | 64 |
| BELL | 23 | body | 15.31 | -14.3 | 255 | 176 | 64 |
| BELL | 24 | body | 19.68 | -16.96 | 255 | 176 | 64 |
| BELL | 25 | body | 22.56 | -21.19 | 255 | 176 | 64 |
| BELL | 26 | body | 24.1 | -26.11 | 255 | 176 | 64 |
| BELL | 27 | body | 24.98 | -31.19 | 255 | 176 | 64 |
| BELL | 28 | body | 25.53 | -36.32 | 255 | 176 | 64 |
| BELL | 29 | body | 26.23 | -41.43 | 255 | 176 | 64 |
| BELL | 30 | body | 27.21 | -46.5 | 255 | 176 | 64 |
| BELL | 31 | body | 28.38 | -51.52 | 255 | 176 | 64 |
| BELL | 32 | body | 29.78 | -56.49 | 255 | 176 | 64 |
| BELL | 33 | body | 31.46 | -61.37 | 255 | 176 | 64 |
| BELL | 34 | body | 33.45 | -66.13 | 255 | 176 | 64 |
| BELL | 35 | body | 35.84 | -70.7 | 255 | 176 | 64 |
| BELL | 36 | body | 38.56 | -75.08 | 255 | 176 | 64 |
| BELL | 37 | body | 41.97 | -78.95 | 255 | 176 | 64 |
| BELL | 38 | body | 45.02 | -83.07 | 255 | 176 | 64 |
| BELL | 39 | body | 46.5 | -88.0 | 255 | 176 | 64 |
| BELL | 40 | lip | -40.69 | -88.0 | 255 | 214 | 130 |
| BELL | 41 | lip | -34.88 | -88.0 | 255 | 214 | 130 |
| BELL | 42 | lip | -29.06 | -88.0 | 255 | 214 | 130 |
| BELL | 43 | lip | -23.25 | -88.0 | 255 | 214 | 130 |
| BELL | 44 | lip | -17.44 | -88.0 | 255 | 214 | 130 |
| BELL | 45 | lip | -11.62 | -88.0 | 255 | 214 | 130 |
| BELL | 46 | lip | -5.81 | -88.0 | 255 | 214 | 130 |
| BELL | 47 | lip | 0.0 | -88.0 | 255 | 214 | 130 |
| BELL | 48 | lip | 5.81 | -88.0 | 255 | 214 | 130 |
| BELL | 49 | lip | 11.62 | -88.0 | 255 | 214 | 130 |
| BELL | 50 | lip | 17.44 | -88.0 | 255 | 214 | 130 |
| BELL | 51 | lip | 23.25 | -88.0 | 255 | 214 | 130 |
| BELL | 52 | lip | 29.06 | -88.0 | 255 | 214 | 130 |
| BELL | 53 | lip | 34.88 | -88.0 | 255 | 214 | 130 |
| BELL | 54 | lip | 40.69 | -88.0 | 255 | 214 | 130 |
| BELL | 55 | band | -18.06 | -26.0 | 255 | 214 | 130 |
| BELL | 56 | band | -12.04 | -26.0 | 255 | 214 | 130 |
| BELL | 57 | band | -6.02 | -26.0 | 255 | 214 | 130 |
| BELL | 58 | band | 0.0 | -26.0 | 255 | 214 | 130 |
| BELL | 59 | band | 6.02 | -26.0 | 255 | 214 | 130 |

… (133 more rows in the original file)

## corvane\_L4\_data\_sheet.pdf

[Open the file](inputs/corvane_L4_data_sheet.pdf) · PDF, 3 KB

```
Corvane L4
Light show aircraft. Data sheet DS-L4-11, September 2024.
Airframe
Take-off weight
412 g with standard light
Size, motor to motor
238 mm
Propeller
127 mm, 4 off, guarded option
Flight time, hover, 20 °C
19 min
Flight
Top speed, level
12 m/s
Top climb / descent
5 m/s / 4 m/s
Top acceleration
6 m/s²
Wind, operating
up to 10 m/s
Position hold, RTK fixed
±0.05 m horizontal, ±0.08 m vertical
Path following delay
under 0.2 s typical
Light
Output
1,050 lm, RGBW, even through the lower hemisphere
Color depth
8 bit per channel
Response
under 10 ms
Radio
Links
2.4 GHz and 900 MHz, dual redundant
Clock
GPS disciplined, fleet spread under 5 ms
Figures are for a factory aircraft without guards at sea level in still air and are not guaranteed. Corvane
Aerial may change them without notice.
```

## flight\_log\_2026-03-24.csv

[Open the file](inputs/flight_log_2026-03-24.csv) · CSV table, 415 KB

| # Black River Skyworks - L4 response flight | Jefferson County fairgrounds | Tue 2026-03-24 14:10 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # Pilot R. Park. Aircraft 014 | 047 | 088 (show weight | guards on | firmware 3.8.2). RTK fixed throughout. |   |   |   |   |
| # Wind 3 m/s W | steady. 10 rows per second. cmd = position in the path file | act = RTK position. |   |   |   |   |   |   |
| t\_s | drone\_id | maneuver | cmd\_x\_m | cmd\_y\_m | cmd\_z\_m | act\_x\_m | act\_y\_m | act\_z\_m |
| 0.0 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -12.011 | 8.01 | 30.016 |
| 0.0 | 47 | HOLD | 0.0 | 8.0 | 34.0 | -0.006 | 8.002 | 33.995 |
| 0.0 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.99 | 8.004 | 38.003 |
| 0.1 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -12.001 | 8.014 | 30.012 |
| 0.1 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.011 | 8.003 | 34.021 |
| 0.1 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.01 | 8.004 | 38.017 |
| 0.2 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.996 | 8.001 | 29.991 |
| 0.2 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.035 | 8.017 | 34.002 |
| 0.2 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.979 | 7.991 | 38.012 |
| 0.3 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -12.012 | 8.012 | 29.998 |
| 0.3 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.021 | 8.029 | 34.04 |
| 0.3 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.986 | 7.993 | 38.025 |
| 0.4 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.983 | 8.003 | 30.006 |
| 0.4 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.011 | 8.022 | 34.043 |
| 0.4 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.988 | 8.008 | 38.019 |
| 0.5 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.992 | 8.013 | 30.003 |
| 0.5 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.017 | 8.024 | 34.034 |
| 0.5 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.985 | 7.989 | 38.048 |
| 0.6 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -12.01 | 7.984 | 29.993 |
| 0.6 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.021 | 8.013 | 34.021 |
| 0.6 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.976 | 7.985 | 38.05 |
| 0.7 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.985 | 8.018 | 30.007 |
| 0.7 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.028 | 8.021 | 34.043 |
| 0.7 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.988 | 8.01 | 38.046 |
| 0.8 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.985 | 8.014 | 30.01 |
| 0.8 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.034 | 8.026 | 34.044 |
| 0.8 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.007 | 8.012 | 38.05 |
| 0.9 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.984 | 8.022 | 30.011 |
| 0.9 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.018 | 7.996 | 34.051 |
| 0.9 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.999 | 8.007 | 38.043 |
| 1.0 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.954 | 7.99 | 30.033 |
| 1.0 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.006 | 8.015 | 34.035 |
| 1.0 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.976 | 8.017 | 38.038 |
| 1.1 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.977 | 7.995 | 30.052 |
| 1.1 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.026 | 8.014 | 34.054 |
| 1.1 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 11.983 | 8.018 | 38.047 |
| 1.2 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.992 | 7.997 | 30.041 |
| 1.2 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.026 | 7.999 | 34.031 |
| 1.2 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.004 | 8.025 | 38.072 |
| 1.3 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.998 | 7.995 | 30.033 |
| 1.3 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.018 | 8.016 | 34.039 |
| 1.3 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.007 | 8.03 | 38.045 |
| 1.4 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.975 | 8.012 | 30.031 |
| 1.4 | 47 | HOLD | 0.0 | 8.0 | 34.0 | -0.002 | 8.019 | 34.046 |
| 1.4 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.006 | 8.035 | 38.035 |
| 1.5 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -12.002 | 8.003 | 30.036 |
| 1.5 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.023 | 8.007 | 34.049 |
| 1.5 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.015 | 8.03 | 38.006 |
| 1.6 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.989 | 7.993 | 30.018 |
| 1.6 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.004 | 7.993 | 34.036 |
| 1.6 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.004 | 8.018 | 38.009 |
| 1.7 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.991 | 7.997 | 30.01 |
| 1.7 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.003 | 7.994 | 34.028 |
| 1.7 | 88 | HOLD | 12.0 | 8.0 | 38.0 | 12.023 | 8.027 | 38.033 |
| 1.8 | 14 | HOLD | -12.0 | 8.0 | 30.0 | -11.974 | 8.008 | 30.025 |
| 1.8 | 47 | HOLD | 0.0 | 8.0 | 34.0 | 0.019 | 8.01 | 34.049 |

… (8,203 more rows in the original file)

## ledyard\_point\_site\_plan.dxf

[Open the file](inputs/ledyard_point_site_plan.dxf) · CAD drawing (DXF), 19 KB

```
Drawing with 23 objects on the layers 0, Defpoints, FLIGHT_FENCE, LAWN, SHORELINE, PAD, VIEWPOINT, TEXT, NORTH
Text in the drawing:
FLIGHT FENCE  floor 25 m  ceiling 100 m above pad datum
LEDYARD POINT LAWN  grade +2.6
V  view point  (62.0, -41.0)  grade +2.6
center of view, brg 305 true
PAD DATUM 0,0,0
OPEN LAKE
BLACK RIVER BAY
F1 (-76.6, -12.3)
F2 (-19.3, 69.6)
F3 (-22.2, 86.3)
F4 (-45.1, 102.4)
F5 (-104.8, 17.2)
F6 (-102.8, 6.0)
N
```

## ledyard\_point\_site\_plan.pdf

[Open the file](inputs/ledyard_point_site_plan.pdf) · PDF, 23 KB

```
−100
−50
0
50
100
150
x, meters east of pad datum
−50
0
50
100
y, meters north of pad datum
FLIGHT FENCE  floor 25 m  ceiling 100 m above pad datum
LEDYARD POINT LAWN  grade +2.6
V  view point  (62.0, -41.0)  grade +2.6
center of view, brg 305 true
PAD DATUM 0,0,0
OPEN LAKE
BLACK RIVER BAY
F1 (-76.6, -12.3)
F2 (-19.3, 69.6)
F3 (-22.2, 86.3)
F4 (-45.1, 102.4)
F5 (-104.8, 17.2)
F6 (-102.8, 6.0)
N
BLACK RIVER SKYWORKS   Ledyard Point, Sackets Harbor NY   Bell Night, Sat July 11 2026
Site plan SP-2, rev 1, 2026-03-19, surveyed by R. Park with RTK rover. Axes match the path files: x east, y north, z up. Meters.
```

## notes\_lawson\_meeting\_2026-04-09.eml

[Open the file](inputs/notes_lawson_meeting_2026-04-09.eml) · email, 2 KB

```
From: Willie Sandoval <willie@blackriverskyworks.com>
To: Graciela Vandenberg <graciela@blackriverskyworks.com>
Cc: Yuki Harrison <yuki@blackriverskyworks.com>
Date: Fri, 10 Apr 2026 09:22:41 -0400
Subject: Bell Night: notes from the Thursday sit-down with Brenda Lawson

Graciela,

Typed up from my pad before I lose it. Brenda Lawson was there for the Harbor Bell Committee, and Gerald Begay came with her. He hung the bell the first time in 1981 and has rung it ever since.

Belfry (segment 4)
- She wants the bell as it is in the tower. It hangs from a yoke and swings about 35 degrees each side, and the clapper strikes once on each side. She said the wide swing is the thing everybody in the village remembers, so that is the one she cares about most.
- Gerald will be on the lawn on the night. He says every cartoon bell he has ever seen rings at the wrong moment and he is looking forward to one that doesn't.
- Swallows nested in the belfry for years and went up every time the bell rang. At the last strike she wants them to come out of the bell, go round once over the water, and turn into the brig. She wants a good long look at them, 20 seconds at least.
- The brig is the Oneida. She should be setting out for the open lake, not coming home. Brenda asked for her to look like she is on water and not "stuck on a wall".
- Brenda signed off Yuki's rev C drawings on April 2. She is fine with us using fewer dots, or different ones, as long as it is still her bell (yoke, flared lip, clapper) and still a two-masted brig with square sails and the red ensign at the stern.

Other things
- Parking at the school, shuttle from 7:30. The committee pays for the shuttle.
- Rain date is Sunday July 12.
- She asked about a second show in September. I said we'd talk after this one.
- Deposit check received, no. 2217. Put it in the safe.
- Porta-johns: four, plus one accessible. Village is arranging.
- Lawn opens 8:00, show at 9:50. She expects 900 people.
- Someone needs to ring the marina about moorings 11 to 14 before June.

Yuki, she loved the sails.

Willie
```

## seg3\_exit.csv

[Open the file](inputs/seg3_exit.csv) · CSV table, 2 KB

| drone\_id | x\_m | y\_m | z\_m |
|---|---|---|---|
| 1 | -56.57 | 38.97 | 62.28 |
| 2 | -60.87 | 57.24 | 81.12 |
| 3 | -37.93 | 77.8 | 84.24 |
| 4 | -62.57 | 30.41 | 61.71 |
| 5 | -75.94 | 23.51 | 73.69 |
| 6 | -53.42 | 43.48 | 64.56 |
| 7 | -39.22 | 63.75 | 74.82 |
| 8 | -55.0 | 41.23 | 63.42 |
| 9 | -42.66 | 71.04 | 80.82 |
| 10 | -79.6 | 6.08 | 71.97 |
| 11 | -50.55 | 59.78 | 75.12 |
| 12 | -41.08 | 73.3 | 81.96 |
| 13 | -84.46 | 11.35 | 78.82 |
| 14 | -78.78 | 19.46 | 75.4 |
| 15 | -75.34 | 12.17 | 69.4 |
| 16 | -65.6 | 50.49 | 77.7 |
| 17 | -64.03 | 52.74 | 78.84 |
| 18 | -59.73 | 34.47 | 60.0 |
| 19 | -80.2 | 17.43 | 76.26 |
| 20 | -54.56 | 66.25 | 85.68 |
| 21 | -86.27 | 20.98 | 79.69 |
| 22 | -37.64 | 66.01 | 75.96 |
| 23 | -48.97 | 62.03 | 76.26 |
| 24 | -45.82 | 66.54 | 78.54 |
| 25 | -70.34 | 43.73 | 74.28 |
| 26 | -64.59 | 39.73 | 66.86 |
| 27 | -68.85 | 33.65 | 69.42 |
| 28 | -45.53 | 54.74 | 70.26 |
| 29 | -76.76 | 10.14 | 70.26 |
| 30 | -90.53 | 14.89 | 82.26 |
| 31 | -73.92 | 14.19 | 68.55 |
| 32 | -84.85 | 23.0 | 78.84 |
| 33 | -82.01 | 27.06 | 77.13 |
| 34 | -59.29 | 59.5 | 82.26 |
| 35 | -66.01 | 37.71 | 67.71 |
| 36 | -83.43 | 25.03 | 77.98 |
| 37 | -73.1 | 27.57 | 71.98 |
| 38 | -63.17 | 41.76 | 66.0 |
| 39 | -58.44 | 48.52 | 69.42 |
| 40 | -89.11 | 16.92 | 81.4 |
| 41 | -77.36 | 21.49 | 74.55 |
| 42 | -83.04 | 13.38 | 77.97 |
| 43 | -42.38 | 59.25 | 72.54 |
| 44 | -66.83 | 24.33 | 64.28 |
| 45 | -67.18 | 48.23 | 76.56 |
| 46 | -44.24 | 68.79 | 79.68 |
| 47 | -51.41 | 70.76 | 87.96 |
| 48 | -39.51 | 75.55 | 83.1 |
| 49 | -94.78 | 8.81 | 84.82 |
| 50 | -68.76 | 45.98 | 75.42 |
| 51 | -67.43 | 35.68 | 68.56 |
| 52 | -40.8 | 61.5 | 73.68 |
| 53 | -81.62 | 15.4 | 77.11 |
| 54 | -47.11 | 52.49 | 69.12 |
| 55 | -74.91 | 37.19 | 72.86 |
| 56 | -63.99 | 28.39 | 62.56 |
| 57 | -58.15 | 36.72 | 61.14 |
| 58 | -70.27 | 31.62 | 70.28 |
| 59 | -36.07 | 68.26 | 77.1 |

… (37 more rows in the original file)

## seg5\_entry.csv

[Open the file](inputs/seg5_entry.csv) · CSV table, 2 KB

| drone\_id | x\_m | y\_m | z\_m |
|---|---|---|---|
| 1 | -79.8 | 18.0 | 46.0 |
| 2 | -76.36 | 22.92 | 46.0 |
| 3 | -72.92 | 27.83 | 46.0 |
| 4 | -69.48 | 32.75 | 46.0 |
| 5 | -66.03 | 37.66 | 46.0 |
| 6 | -62.59 | 42.58 | 46.0 |
| 7 | -59.15 | 47.49 | 46.0 |
| 8 | -55.71 | 52.41 | 46.0 |
| 9 | -52.27 | 57.32 | 46.0 |
| 10 | -48.83 | 62.24 | 46.0 |
| 11 | -45.39 | 67.15 | 46.0 |
| 12 | -41.94 | 72.07 | 46.0 |
| 13 | -79.8 | 18.0 | 50.5 |
| 14 | -76.36 | 22.92 | 50.5 |
| 15 | -72.92 | 27.83 | 50.5 |
| 16 | -69.48 | 32.75 | 50.5 |
| 17 | -66.03 | 37.66 | 50.5 |
| 18 | -62.59 | 42.58 | 50.5 |
| 19 | -59.15 | 47.49 | 50.5 |
| 20 | -55.71 | 52.41 | 50.5 |
| 21 | -52.27 | 57.32 | 50.5 |
| 22 | -48.83 | 62.24 | 50.5 |
| 23 | -45.39 | 67.15 | 50.5 |
| 24 | -41.94 | 72.07 | 50.5 |
| 25 | -79.8 | 18.0 | 55.0 |
| 26 | -76.36 | 22.92 | 55.0 |
| 27 | -72.92 | 27.83 | 55.0 |
| 28 | -69.48 | 32.75 | 55.0 |
| 29 | -66.03 | 37.66 | 55.0 |
| 30 | -62.59 | 42.58 | 55.0 |
| 31 | -59.15 | 47.49 | 55.0 |
| 32 | -55.71 | 52.41 | 55.0 |
| 33 | -52.27 | 57.32 | 55.0 |
| 34 | -48.83 | 62.24 | 55.0 |
| 35 | -45.39 | 67.15 | 55.0 |
| 36 | -41.94 | 72.07 | 55.0 |
| 37 | -79.8 | 18.0 | 59.5 |
| 38 | -76.36 | 22.92 | 59.5 |
| 39 | -72.92 | 27.83 | 59.5 |
| 40 | -69.48 | 32.75 | 59.5 |
| 41 | -66.03 | 37.66 | 59.5 |
| 42 | -62.59 | 42.58 | 59.5 |
| 43 | -59.15 | 47.49 | 59.5 |
| 44 | -55.71 | 52.41 | 59.5 |
| 45 | -52.27 | 57.32 | 59.5 |
| 46 | -48.83 | 62.24 | 59.5 |
| 47 | -45.39 | 67.15 | 59.5 |
| 48 | -41.94 | 72.07 | 59.5 |
| 49 | -79.8 | 18.0 | 64.0 |
| 50 | -76.36 | 22.92 | 64.0 |
| 51 | -72.92 | 27.83 | 64.0 |
| 52 | -69.48 | 32.75 | 64.0 |
| 53 | -66.03 | 37.66 | 64.0 |
| 54 | -62.59 | 42.58 | 64.0 |
| 55 | -59.15 | 47.49 | 64.0 |
| 56 | -55.71 | 52.41 | 64.0 |
| 57 | -52.27 | 57.32 | 64.0 |
| 58 | -48.83 | 62.24 | 64.0 |
| 59 | -45.39 | 67.15 | 64.0 |

… (37 more rows in the original file)
