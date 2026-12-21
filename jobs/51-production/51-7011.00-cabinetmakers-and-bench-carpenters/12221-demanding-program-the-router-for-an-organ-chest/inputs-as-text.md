# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## O9001\_surface\_spoilboard.nc

[Open the file](inputs/O9001_surface_spoilboard.nc) · machine code (G-code), 1 KB

```
%
O9001 (SURFACE SPOILBOARD)
(D DELGADO 2-9-26  RUNS FINE)
(T1 = 2.5 SPOILBOARD CUTTER IN POCKET 1 FOR THIS JOB ONLY)
(G54 X3.000 Y2.500 Z0 = OLD SPOILBOARD SURFACE)
(TAKES .010)
G20 G17 G90 G40 G49 G80 G94
M61 (STOPS DOWN)
G53 G0 Z0
T1 M6
G54
S14000 M3
G4 P3.0
M8 (HOOD DOWN)
G0 X-2.000 Y-1.500
G43 H1 Z1.000
G1 Z-0.010 F40.
F450.
#101=-1.500
WHILE [#101 LE 46.000] DO1
G1 Y#101
X92.500
#101=#101+2.000
G1 Y#101
X-2.000
#101=#101+2.000
END1
G0 Z1.000
M9 (HOOD UP)
M5
G53 G0 Z0
G53 G0 X0 Y50.000
M30
%
```

## Op58\_choir\_grid\_and\_bores.xlsx

[Open the file](inputs/Op58_choir_grid_and_bores.xlsx) · Excel workbook, 11 KB

**Sheet: Grid**

| Op. 58 Harpswell - Choir chest - GRID, left to right |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Seen from above, front of chest toward you. Inches from finished left end of table (= left end of grid). Grid glued up 11 Feb 2026, checked against this list by S. Fuller 12 Feb, all within .005. |   |   |   |   |   |   |
| Channel (position) | Note no. | Note | Left edge of channel | Channel width | Bar to the right | Remarks |
| 1 | 1 | C2 | 2 | 1.75 | 0.75 | Left end rail is 2.000 |
| 2 | 3 | D2 | 4.5 | 1.75 | 0.75 |   |
| 3 | 5 | E2 | 7 | 1.75 | 0.75 |   |
| 4 | 7 | F#2 | 9.5 | 1.5 | 0.75 |   |
| 5 | 9 | G#2 | 11.75 | 1.5 | 0.75 |   |
| 6 | 11 | A#2 | 14 | 1.5 | 0.75 |   |
| 7 | 13 | C3 | 16.25 | 1.25 | 0.75 |   |
| 8 | 15 | D3 | 18.25 | 1.25 | 0.75 |   |
| 9 | 17 | E3 | 20.25 | 1.25 | 0.75 |   |
| 10 | 19 | F#3 | 22.25 | 1.125 | 0.75 |   |
| 11 | 21 | G#3 | 24.125 | 1.125 | 0.75 |   |
| 12 | 23 | A#3 | 26 | 1.125 | 0.75 |   |
| 13 | 25 | C4 | 27.875 | 1 | 0.75 |   |
| 14 | 27 | D4 | 29.625 | 1 | 0.75 |   |
| 15 | 29 | E4 | 31.375 | 1 | 0.75 |   |
| 16 | 31 | F#4 | 33.125 | 0.75 | 0.625 |   |
| 17 | 33 | G#4 | 34.5 | 0.75 | 0.625 |   |
| 18 | 35 | A#4 | 35.875 | 0.75 | 0.625 |   |
| 19 | 37 | C5 | 37.25 | 0.625 | 0.625 |   |
| 20 | 39 | D5 | 38.5 | 0.625 | 0.625 | Bar patched on underside, sound |
| 21 | 41 | E5 | 39.75 | 0.625 | 0.625 |   |
| 22 | 43 | F#5 | 41 | 0.5 | 0.5 |   |
| 23 | 45 | G#5 | 42 | 0.5 | 0.5 |   |
| 24 | 47 | A#5 | 43 | 0.5 | 0.5 |   |
| 25 | 49 | C6 | 44 | 0.5 | 0.5 |   |
| 26 | 51 | D6 | 45 | 0.5 | 0.5 |   |
| 27 | 53 | E6 | 46 | 0.5 | 0.5 |   |
| 28 | 55 | F#6 | 47 | 0.5 | 0.5 |   |
| 29 | 57 | G#6 | 48 | 0.5 | 0.5 |   |
| 30 | 59 | A#6 | 49 | 0.5 | 0.5 |   |
| 31 | 61 | C7 | 50 | 0.5 | 0.5 | Top note, centre of chest |
| 32 | 60 | B6 | 51 | 0.5 | 0.5 |   |
| 33 | 58 | A6 | 52 | 0.5 | 0.5 |   |
| 34 | 56 | G6 | 53 | 0.5 | 0.5 |   |
| 35 | 54 | F6 | 54 | 0.5 | 0.5 |   |
| 36 | 52 | D#6 | 55 | 0.5 | 0.5 |   |
| 37 | 50 | C#6 | 56 | 0.5 | 0.5 |   |
| 38 | 48 | B5 | 57 | 0.5 | 0.5 |   |
| 39 | 46 | A5 | 58 | 0.5 | 0.5 |   |
| 40 | 44 | G5 | 59 | 0.5 | 0.625 |   |
| 41 | 42 | F5 | 60.125 | 0.625 | 0.625 |   |
| 42 | 40 | D#5 | 61.375 | 0.625 | 0.625 |   |
| 43 | 38 | C#5 | 62.625 | 0.625 | 0.625 |   |
| 44 | 36 | B4 | 63.875 | 0.75 | 0.625 |   |
| 45 | 34 | A4 | 65.25 | 0.75 | 0.625 |   |
| 46 | 32 | G4 | 66.625 | 0.75 | 0.75 |   |
| 47 | 30 | F4 | 68.125 | 1 | 0.75 |   |
| 48 | 28 | D#4 | 69.875 | 1 | 0.75 |   |
| 49 | 26 | C#4 | 71.625 | 1 | 0.75 |   |
| 50 | 24 | B3 | 73.375 | 1.125 | 0.75 |   |
| 51 | 22 | A3 | 75.25 | 1.125 | 0.75 |   |
| 52 | 20 | G3 | 77.125 | 1.125 | 0.75 |   |
| 53 | 18 | F3 | 79 | 1.25 | 0.75 |   |
| 54 | 16 | D#3 | 81 | 1.25 | 0.75 |   |
| 55 | 14 | C#3 | 83 | 1.25 | 0.75 |   |
| 56 | 12 | B2 | 85 | 1.5 | 0.75 |   |
| 57 | 10 | A2 | 87.25 | 1.5 | 0.75 |   |

… (4 more rows in the original file)

**Sheet: Bores**

| Op. 58 Choir - BORE LIST (round bore diameter, inches) - W. Williamson, final 13 Feb 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Diameter of the wind hole for each pipe. Row 1 is nearest the front of the chest. |   |   |   |   |   |
| Note no. | Note | Row 1<br>Gedackt 8' | Row 2<br>Principal 4' | Row 3<br>Chimney Flute 4' | Row 4<br>Fifteenth 2' |
| 1 | C2 | 1.0625 | 0.8125 | 0.6875 | 0.5 |
| 2 | C#2 | 1.0625 | 0.8125 | 0.6875 | 0.5 |
| 3 | D2 | 1 | 0.8125 | 0.6875 | 0.5 |
| 4 | D#2 | 1 | 0.8125 | 0.6875 | 0.5 |
| 5 | E2 | 1 | 0.75 | 0.6875 | 0.5 |
| 6 | F2 | 1 | 0.75 | 0.6875 | 0.5 |
| 7 | F#2 | 0.9375 | 0.75 | 0.625 | 0.5 |
| 8 | G2 | 0.9375 | 0.75 | 0.625 | 0.5 |
| 9 | G#2 | 0.9375 | 0.75 | 0.625 | 0.4375 |
| 10 | A2 | 0.9375 | 0.75 | 0.625 | 0.4375 |
| 11 | A#2 | 0.875 | 0.6875 | 0.625 | 0.4375 |
| 12 | B2 | 0.875 | 0.6875 | 0.625 | 0.4375 |
| 13 | C3 | 0.875 | 0.6875 | 0.625 | 0.4375 |
| 14 | C#3 | 0.875 | 0.6875 | 0.625 | 0.4375 |
| 15 | D3 | 0.75 | 0.6875 | 0.5625 | 0.4375 |
| 16 | D#3 | 0.75 | 0.6875 | 0.5625 | 0.4375 |
| 17 | E3 | 0.75 | 0.625 | 0.5625 | 0.4375 |
| 18 | F3 | 0.75 | 0.625 | 0.5625 | 0.4375 |
| 19 | F#3 | 0.6875 | 0.625 | 0.5625 | 0.4375 |
| 20 | G3 | 0.6875 | 0.625 | 0.5625 | 0.4375 |
| 21 | G#3 | 0.6875 | 0.625 | 0.5625 | 0.375 |
| 22 | A3 | 0.6875 | 0.625 | 0.5625 | 0.375 |
| 23 | A#3 | 0.6875 | 0.5625 | 0.5 | 0.375 |
| 24 | B3 | 0.6875 | 0.5625 | 0.5 | 0.375 |
| 25 | C4 | 0.625 | 0.5625 | 0.5 | 0.375 |
| 26 | C#4 | 0.625 | 0.5625 | 0.5 | 0.375 |
| 27 | D4 | 0.625 | 0.5625 | 0.5 | 0.375 |
| 28 | D#4 | 0.625 | 0.5625 | 0.5 | 0.375 |
| 29 | E4 | 0.625 | 0.5 | 0.5 | 0.375 |
| 30 | F4 | 0.625 | 0.5 | 0.5 | 0.375 |
| 31 | F#4 | 0.5625 | 0.5 | 0.4375 | 0.375 |
| 32 | G4 | 0.5625 | 0.5 | 0.4375 | 0.375 |
| 33 | G#4 | 0.5625 | 0.5 | 0.4375 | 0.375 |
| 34 | A4 | 0.5625 | 0.5 | 0.4375 | 0.375 |
| 35 | A#4 | 0.5625 | 0.4375 | 0.4375 | 0.3125 |
| 36 | B4 | 0.5625 | 0.4375 | 0.4375 | 0.3125 |
| 37 | C5 | 0.5 | 0.4375 | 0.4375 | 0.3125 |
| 38 | C#5 | 0.5 | 0.4375 | 0.4375 | 0.3125 |
| 39 | D5 | 0.5 | 0.4375 | 0.4375 | 0.3125 |
| 40 | D#5 | 0.5 | 0.4375 | 0.4375 | 0.3125 |
| 41 | E5 | 0.5 | 0.4375 | 0.4375 | 0.3125 |
| 42 | F5 | 0.5 | 0.4375 | 0.4375 | 0.3125 |
| 43 | F#5 | 0.4375 | 0.375 | 0.375 | 0.25 |
| 44 | G5 | 0.4375 | 0.375 | 0.375 | 0.25 |
| 45 | G#5 | 0.4375 | 0.375 | 0.375 | 0.25 |
| 46 | A5 | 0.4375 | 0.375 | 0.375 | 0.25 |
| 47 | A#5 | 0.4375 | 0.375 | 0.375 | 0.25 |
| 48 | B5 | 0.4375 | 0.375 | 0.375 | 0.25 |
| 49 | C6 | 0.375 | 0.3125 | 0.375 | 0.25 |
| 50 | C#6 | 0.375 | 0.3125 | 0.375 | 0.25 |
| 51 | D6 | 0.375 | 0.3125 | 0.3125 | 0.25 |
| 52 | D#6 | 0.375 | 0.3125 | 0.3125 | 0.25 |
| 53 | E6 | 0.375 | 0.3125 | 0.3125 | 0.25 |
| 54 | F6 | 0.375 | 0.3125 | 0.3125 | 0.25 |
| 55 | F#6 | 0.3125 | 0.25 | 0.3125 | 0.1875 |
| 56 | G6 | 0.3125 | 0.25 | 0.3125 | 0.1875 |
| 57 | G#6 | 0.3125 | 0.25 | 0.25 | 0.1875 |

… (4 more rows in the original file)

**Sheet: Screws**

| Op. 58 Choir - BEARER SCREWS, through bearer and table into grid |   |
|---|---|
| 3/16" clearance hole through table, on the centre of the bar or end rail listed, one at each of the five bearer centrelines (65 in all). |   |
| Screw line | Where |
| 1 | Left end rail, 0.750 from left end of table |
| 2 | Bar to the right of channel 3 |
| 3 | Bar to the right of channel 8 |
| 4 | Bar to the right of channel 13 |
| 5 | Bar to the right of channel 19 |
| 6 | Bar to the right of channel 25 |
| 7 | Bar to the right of channel 31 |
| 8 | Bar to the right of channel 37 |
| 9 | Bar to the right of channel 43 |
| 10 | Bar to the right of channel 49 |
| 11 | Bar to the right of channel 54 |
| 12 | Bar to the right of channel 58 |
| 13 | Right end rail, 0.750 from right end of table |

## Op58\_choir\_table\_and\_sliders\_drawing.pdf

[Open the file](inputs/Op58_choir_table_and_sliders_drawing.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
STROUDWATER ORGAN WORKS   Portland, Maine
Op. 58  Church of the Good Harbor, Harpswell   CHOIR CHEST
TABLE, plan from above, with sliders in place (stops on)
Drawn A. Russell   29 Jan 2026   Rev A  9 Feb 2026   Sheet 1 of 2
C2
D2
E2
F#2
G#2
A#2
C3
D3
E3
F#3
G#3
A#3
C4
D4
E4
F#4
G#4
A#4
C5
D5
E5
F#5
G#5
A#5
C6
D6
E6
F#6
G#6
A#6
C7
B6
A6
G6
F6
D#6
C#6
B5
A5
G5
F5
D#5
C#5
B4
A4
G4
F4
D#4
C#4
B3
A3
G3
F3
D#3
C#3
B2
A2
G2
F2
D#2
C#2
Row 1  Gedackt 8'
Row 2  Principal 4'
Row 3  Chimney Flute 4'
Row 4  Fifteenth 2'
100-1/2   table
105-1/4   slider
3/4, end of table to end of slider, stop on
1, hole to end of slider
20-3/4
3-1/4
4-3/4
4-3/4
4-3/4
3-1/4
Channels shown dashed, below the table. Channel positions and widths are in the workbook, sheet Grid. Row centrelines are slider centrelines.
BACK OF CHEST
FRONT OF CHEST
NOTES
1.  Table: Baltic birch plywood, 3/4 nominal. Face grain left to right. Square corners, no edge treatment.
2.  Sliders: tempered hardboard, 1/4 nominal. Four alike except for the openings. Square corners.
3.  Openings for wind: see workbook, sheet Bores, and Shop Standard 7. Not drawn here.
4.  Bearer screws: 3/16 through table, see workbook, sheet Screws. Lines of screws are on the bearer centrelines (sheet 2).
5.  Slider hole for motor link: 3/8 through, on slider centreline.
6.  Slider travel 7/8, to the right, as Op. 55.
7.  Motors at the right-hand end, SDM-4, one per slider.
8.  Toeboards are a separate job and go by the openings actually cut in the table.

--- page 2 of 2 ---
STROUDWATER ORGAN WORKS   Portland, Maine
Op. 58  Church of the Good Harbor, Harpswell   CHOIR CHEST
SECTION through table, looking left, and slider detail
Drawn A. Russell   29 Jan 2026   Rev A  9 Feb 2026   Sheet 2 of 2
SECTION, front of chest at left.  Not to scale. Toeboards shown for reference
GRID CHANNEL (runs front to back)
TABLE
Row 1  Gedackt 8'  toeboard
Row 2  Principal 4'  toeboard
Row 3  Chimney Flute 4'  toeboard
Row 4  Fifteenth 2'  toeboard
1
4-5/8
4-3/4
4-3/4
4-5/8
1
Bearer centrelines, and lines of bearer screws, from front of table
2
2-1/4
2-1/4
2-1/4
2
2-1/2
2-1/2
2-1/2
2-1/2
Widths of bearers and slider spaces
SLIDER, right-hand end (not to scale)   4 off
1
2-1/2
3/8 through
Slider width 2-1/2, plus nothing, minus 1/64. Length 105-1/4.
Cut all four from one blank. Order and spacing on the blank as the programmer likes.
Mark each slider with its row number on the tail, outside the last opening (pencil is fine).
```

## Op58\_choir\_table\_plan.dxf

[Open the file](inputs/Op58_choir_table_plan.dxf) · CAD drawing (DXF), 36 KB

```
Drawing with 141 objects on the layers 0, Defpoints, TABLE_OUTLINE, CHANNELS, SLIDERS, BEARER_CL, ROW_CL, NOTES
Text in the drawing:
C2
D2
E2
F#2
G#2
A#2
C3
D3
E3
F#3
G#3
A#3
C4
D4
E4
F#4
G#4
A#4
C5
D5
E5
F#5
G#5
A#5
C6
D6
E6
F#6
G#6
A#6
C7
B6
A6
G6
F6
D#6
C#6
B5
A5
G5
F5
D#5
C#5
B4
A4
G4
F4
D#4
C#4
B3
A3
G3
F3
D#3
C#3
B2
A2
G2
F2
D#2
C#2
OP. 58 CHOIR  TABLE PLAN FROM ABOVE  FULL SIZE, INCHES
```

## Router\_programming\_notes.pdf

[Open the file](inputs/Router_programming_notes.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Router programming notes
Stroudwater Organ Works. 4 x 8 three-axis router with 8-pocket changer, control replaced in 2019. Kept by
Dwight Delgado, last changed 6 January 2026.
1. The bed
X8.000
X24.000
X40.000
X56.000
X72.000
X88.000
X travel ends 96.000
BED, seen from above, operator at the bottom
Index bushings on machine Y1.250
left stops (red), face at machine X0
front stops (red), face at machine Y0
machine X0 Y0
Programs are in inches. X runs along the bed, left to right. Y runs front to back. Z is up. The spoilboard is 98 x
51.
2. Travel and zeros
Machine coordinates (spindle centre)
Notes
X
-0.500 to 96.000
Soft limits. A move past a limit stops the program where it is, spindle
running, tool in the work.
Y
-0.500 to 50.000
Same
Z
0 at the top, down 9 inches
G53 G0 Z0 is the safe height for tool changes and long moves
G54 is always X3.000 Y2.500 in machine coordinates. Put the blank against the stops and the corner of the
blank is at X-3.000 Y-2.500 in G54. Part zero is the front left corner of the finished part (for a table, the front left
corner of the table), so there is 3" of waste at the left end and 2-1/2" along the front. All parts of one chest use
the same zero, sliders included, so X means the same thing on every part.
G55 to G59 are free. The programmer puts the values on the setup sheet and the operator keys them in.
Z0 is the top of the spoilboard in every work offset. We do not zero on top of the work. The tool setter reads
every tool at its lowest point and loads the length in the H offset for that pocket.
3. Work longer than the machine
We index it. There are six hardened bushings along the front of the bed, at machine Y1.250 and X8.000, 24.000,
40.000, 56.000, 72.000 and 88.000, for 1/2" ground pins. The tops of the bushings are 5/32" below the
spoilboard. A seated pin stands 5/8" above the spoilboard. Program .500 holes in the work to suit, slide the work

--- page 2 of 2 ---
along, drop it on two pins, and carry on in another work offset. On the last three jobs the error after a shift was
.003 to .004.
The work can overhang the bed at either end on roller stands. The stops have to be down for the work to slide
past them.
4. Depth
Cutters may go to Z-0.030 at the deepest. Drill points may go to Z-0.125. Anything deeper hurts the spoilboard
or a bushing.
5. Holding
Vacuum through the spoilboard in four zones, each 24" of X, with hand valves. Full vacuum is 22" Hg with the
bed covered. It is a 10 hp pump, so every open hole costs you. Screws into the spoilboard are fine in waste
areas if the setup sheet shows where they are. No clamps on top of the work.
6. Codes
Code
What it does here
% and O
File starts and ends with %. Second line is O and four digits. Op. 58 has O5801 to O5899. One
program per file, named like O5801.nc
G0 G1 G2 G3
Arcs take I and J, incremental from the start of the arc. Full circles need I or J, not R. Z in an arc line
gives a helix.
G17 G20 G90
Normal state. G91 works, but don't leave it on.
G40 G41 G42
Cutter comp with D. Comp has to be switched on in a straight move longer than the tool radius.
Alarms on an inside radius smaller than the tool radius.
G43 H
Length offset. H is the pocket number. Cancel with G49.
G53
Machine coordinates, one line only
G81 G83 G80
Drill, peck drill, cancel. R and Z are absolute in G90. G98 returns to start height, G99 to R.
G4 P
Dwell, seconds
M0 M1 M30
Stop, optional stop, end
M3 M5
Spindle on, off. 3,000 to 24,000 rpm. Allow 3 seconds to come up.
M6
Tool change, T first. Goes to Z0 by itself but leaves G43 alive, so call the next H before any Z move.
M8 M9
Dust hood down, up
M60 M61
Stops up, stops down. When up they stand 1" above the spoilboard.
M98 P, M99
Subprogram call and return, if both are in the same file
Rapid is 1,200 ipm in X and Y. Highest feed is 600 ipm. Acceleration is modest, so in small holes you will never
see a high feed anyway. Feeds and speeds are the programmer's business. Put them on the setup sheet.
Comments go in round brackets, capitals, no brackets inside brackets. Keep lines under 80 characters.
7. What the operator needs on a setup sheet
Program numbers in running order, which blank and which way round, work offset values, tools and pockets,
pins and stops, where the waste screws are if any, when to stop and what to measure, what to do with the part
after. I read it at the machine with gloves on, so big and plain.
```

## Router\_tool\_list\_2026-02-16.xlsx

[Open the file](inputs/Router_tool_list_2026-02-16.xlsx) · Excel workbook, 6 KB

**Sheet: Router tools**

| ROUTER TOOL LIST - measured by D. Delgado, Mon 16 Feb 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pockets 1-8 are in the changer now. Drawer tools can be swapped in, but tell me which pocket. Offsets H and D use the pocket number. All right-hand rotation. |   |   |   |   |   |   |   |   |   |   |
| Pocket | Tool | Nominal dia | Measured dia | Flutes | Cutting length | Up-cut length at tip | Point beyond spurs | Stick-out below nut | Max rpm | Condition / remarks |
| 1 | Compression spiral, carbide | 0.375 | 0.3735 | 2 | 1.125 | 0.3 |   | 1.6 | 24000 | Resharpened Jan, measured twice |
| 2 | Compression spiral, carbide | 0.25 | 0.249 | 2 | 0.875 | 0.19 |   | 1.3 | 24000 | New |
| 3 | Down-cut spiral, carbide | 0.25 | 0.2485 | 2 | 0.75 |   |   | 1.25 | 24000 | Good |
| 4 | Brad point drill, carbide tipped | 0.1875 | 0.1875 | 2 | 1.1 |   | 0.06 | 1.75 | 8000 | Good |
| 5 | Brad point drill, carbide tipped | 0.25 | 0.25 | 2 | 1.25 |   | 0.07 | 1.75 | 8000 | Good |
| 6 | Brad point drill, carbide tipped | 0.3125 | 0.3125 | 2 | 1.25 |   | 0.08 | 1.75 | 8000 | Good |
| 7 | Brad point drill, carbide tipped | 0.375 | 0.375 | 2 | 1.5 |   | 0.085 | 1.9 | 8000 | Spurs touched up |
| 8 | Brad point drill, carbide tipped | 0.5 | 0.5 | 2 | 1.5 |   | 0.1 | 1.9 | 6000 | Good |
| drawer | Down-cut spiral, carbide | 0.125 | 0.1245 | 2 | 0.5 |   |   | 1 | 24000 | Two on hand |
| drawer | Up-cut spiral, carbide | 0.1875 | 0.187 | 2 | 0.75 |   |   | 1.15 | 24000 | Used for the mortises on Op. 56 |
| drawer | Up-cut spiral, carbide | 0.375 | 0.374 | 2 | 1.25 |   |   | 1.7 | 24000 | Roughing only, one flute nicked |
| drawer | Ball nose, carbide | 0.5 | 0.4985 | 2 | 1 |   |   | 1.8 | 18000 |   |
| drawer | Spoilboard cutter, insert | 2.5 | 2.498 | 3 | 0.35 |   |   | 1.5 | 16000 | Inserts turned 9 Feb. Runs in pocket 1 when surfacing |
| drawer | V-tool, 60 degree | 0.75 |   | 2 | 0.6 |   |   | 1.4 | 18000 | For toe countersinks |

## Shop\_Standard\_07\_slider\_chests.docx

[Open the file](inputs/Shop_Standard_07_slider_chests.docx) · Word document, 37 KB

#### Shop Standard 7: Slider chests, tables and sliders

Stroudwater Organ Works, Portland, Maine  
First written 1998, R. Taylor. This issue 3 March 2024. Ask Rosemary or Nicole before departing from it.

##### 1. What the parts do

The grid is a row of channels, one for each note, running front to back. The table is glued over the grid and closes the tops of the channels. Each stop has a slider lying on the table, running left to right across all the channels. The toeboard sits above the slider, held off it by bearers on either side.

Table, slider and toeboard each have one opening for each note of the stop. With the stop on, the three line up and wind passes from the channel to the pipe. With the stop off, the slider has moved to the right by its travel and the openings are shut.

##### 2. Openings

2.1 The table and the slider get the same opening: same shape, same size, same centre with the stop on. Centres are on the centre of the channel and the centre of the slider.

2.2 With the stop off there is to be at least 1/8" of solid slider or table between any opening in the slider and any opening in the table. Less than that and it will run when the weather turns, and by then the toeboards are down.

2.3 An opening stays at least 1/16" inside the channel walls on both sides.

2.4 Leave at least 3/8" of slider between an opening and the edge of the slider.

2.5 The bore list is written as round bores. Use a round bore wherever it will satisfy 2.2 to 2.4. Round is quicker and laps better. Where it won't, cut one slot of the same area instead, long way along the channel, on the same centre.

2.6 Nothing narrower than 3/16". Narrow slots fill with graphite.

2.7 One opening per note. No pairs of small holes, they whistle.

2.8 Corners stay as the cutter leaves them. No chisel work.

2.9 Area is to be within 5 per cent of the area of the listed bore. Outside that it is the voicer's decision, not ours.

##### 3. Running faces

The top of the table and both faces of the slider are running faces. They are rubbed with graphite and that is all. We don't sand them after machining beyond one wipe with 320 on a flat block, because sanding rounds the openings. They need to come off the router clean.

The underside of the table is glued to the grid.

##### 4. Holes that are not on the drawing

Any hole through a finished table or slider that isn't on the drawing is a leak. We do not plug.

##### 5. Travel

Every stop motor has a collar that sets its travel. The motor always comes home to the same place with the stop on, and the collar decides how far it goes for off. Whoever programs the table and sliders writes the collar for each stop on the setup sheet, and Dwight fits it.

##### 6. Tolerances

Position of any opening, table or slider: within .010. Slider opening to the table opening below it: within .010.

Width of an opening, left to right: plus nothing, minus .005. Length of a slot: plus or minus .010.

Table outline: plus or minus 1/32". Slider width: plus nothing, minus 1/64". Edges of sliders straight within 1/64" in the length.

## Stop\_motor\_data\_sheet.pdf

[Open the file](inputs/Stop_motor_data_sheet.pdf) · PDF, 3 KB

```
SDM-4 Slider Motor
Merriam & Locke Organ Supply, Worcester, Massachusetts. Data sheet 114, issue 6.
A quiet geared motor for drawing one slider on and off. Crank and link drive, with stops at both ends. Supplied
with a set of five travel collars.
Travel collars
Collar
Travel
Time, on to off
C-08
1/2"
0.18 s
C-10
5/8"
0.21 s
C-12
3/4"
0.24 s
C-14 (fitted at the factory)
7/8"
0.27 s
C-16
1"
0.30 s
There are no settings between collars. The collar changes the off end of the stroke only. The on end is fixed, so
changing a collar does not move the linkage hole or the motor. One collar per motor, changed with a 3 mm hex
key in about five minutes.
Other data
Item
Value
Supply
24 V DC, 3.2 A peak
Pull at the link
22 lb, any collar
Link pin
3/8" diameter, nylon bushed
Slider thickness
3/16" to 3/8"
Repeatability at each end
.005
Weight
2 lb 11 oz
Operating range
40 to 110 F
Handwritten on the shop copy: "4 for Op. 58 Choir, received 1/22, shelf C. All collars in the bags. DD"
```

## Williamson\_bores\_2026-02-13.eml

[Open the file](inputs/Williamson_bores_2026-02-13.eml) · email, 1 KB

```
From: William Williamson <william@stroudwaterorganworks.com>
To: Arthur Russell <arthur@stroudwaterorganworks.com>
Cc: Nicole Simmons <nicole@stroudwaterorganworks.com>
Date: Fri, 13 Feb 2026 16:42:08 -0500
Subject: Op. 58 Choir, bores are final

Arthur,

The bore list in the workbook is final. I went through it again after
hearing the room on Wednesday with Malia Lockhart at the console, and
the only change is the Gedackt bottom octave, which is up a sixteenth.
It is a dry room with a low ceiling and the Gedackt has to carry the
hymns by itself most Sundays.

As ever, what I care about is the area of the hole, not its shape. Give
me what is on the list within the usual five per cent, over or under. The
bottom C and C# of the Gedackt are the two I would least like to starve.
I don't want them much bigger either, or they'll be slow.

If any pipe has to come in under that I'd like to know before it's cut,
because I can open the toe a little or cut up lower, but only if I plan
for it.

Pressure is 2 3/4 inches.

William
```

## stock\_check\_2026-02-16.txt

[Open the file](inputs/stock_check_2026-02-16.txt) · text, 1 KB

```
STOCK CHECK  Op. 58 Choir         D. Delgado      Mon 2/16/26

TABLE BLANK   (1 only)
  Baltic birch, 13 ply, "3/4"     ripped from the 5 x 10
  26 wide x 108 long, face grain runs the long way
  thickness, 8 places with the calipers:
     .704  .706  .709  .711  .708  .705  .703  .707
  front edge and left end are trimmed straight and square to each other
  bow about 3/16 in the length, pulls flat by hand
  good face marked with a pencil X.  Best face up, please.
  No second blank. Supplier says 2 weeks on the next 5 x 10.

SLIDER BLANK  (2, one is a spare)
  tempered hardboard, smooth both sides, "1/4"
  17 wide x 112 long
  thickness  .241  .243  .245  .242  .244
  front edge and left end straight and square
  flat

SPOILBOARD    surfaced 2/9, good for this job
              (MDF, 3/4, all bushings are below the surface)

INDEX PINS    4 on hand, .500 ground

ROLLER STANDS 3, they go up to bed height

Weather has been dry, shop 64 F / 34 % this week.
                                                         DD
```
