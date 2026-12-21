# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cell2\_station\_sheet.pdf

[Open the file](inputs/Cell2_station_sheet.pdf) · PDF, 300 KB

```
--- page 1 of 3 ---
Skeleton Creek Wheat Genetics, LLC   Cell 2 station sheet   Rev F, 7 July 2026
Page 1 of 3
Cell 2 station sheet: tube handling bench, seed prep room
Rev F, 7 July 2026, J. Hansen. Nests retaught 6 July after the bench was moved; earlier coordinates are void. Taught
points are in cell2_nests.csv.
1. Bench layout, seen from above
Red holes are the taught points. Coordinates are in the robot base frame, Z up from the bench top.
Nest
Holds
Holes
Pitch along 1-12
Pitch along
rows
S1 to S4
Source rack
Rows A-F, 1-12 (72)
32 mm
32 mm
T1 to T4
Planter tray
Rows A-C, 1-12 (36)
32 mm
40 mm
LBL
Labeler V-block
1
SCL
Scale pan (removed for calibration)
1

--- page 2 of 3 ---
Skeleton Creek Wheat Genetics, LLC   Cell 2 station sheet   Rev F, 7 July 2026
Page 2 of 3
2. Tube, rack and tray heights (mm)
•
Tube: 20 mm OD, 95 mm tall with cap, about 15 g empty.
•
Each nest is taught at three corner holes with a tube seated in the hole and gripped 80 mm above its base. The
rack or tray may sit slightly turned, so work each nest from its own three points.
•
Tool orientation is locked to the nest when teaching: tool Z points down, tool X runs from hole 1 to hole 12, tool Y
runs from row A to the last row. Jaws open along tool X.
•
Release tubes 3 mm above the taught height so they drop to the floor of the hole.
3. Robot and gripper
Item
Value
Robot
UR5e, PolyScript 5.14, base on the bench top (Z 0)
Gripper
SMC MHZ2-20D air gripper, 10 mm stroke, 5 mm finger plates: 26 mm open, 16 mm closed
empty
TCP
p[0, 0, 0.172, 0, 0, 0] (between the finger pads)
Payload
0.92 kg with fingers, center of gravity [0, 0, 0.061] m. Tube and seed may be ignored
Home (deg)
-111.73, -111.54, 106.60, -85.06, -90.00, 158.27 (TCP at X 0, Y 360, Z 320)
4. Signals (standard I/O)
Signal
Use
Signal
Use
DO0
Close jaws
DI0
Air pressure OK
DO1
Open jaws
DI1
Jaws fully open
DO4
Amber light, operator needed
DI2
Jaws at tube width (tube held)
DO6
Labeler cycle
DI3
Jaws fully closed (empty)
DO0 and DO1 drive one 5/2 valve with two coils. Never have both on.
The floor scanner slows and stops the robot through the safety configuration. Programs do not handle it.

--- page 3 of 3 ---
Skeleton Creek Wheat Genetics, LLC   Cell 2 station sheet   Rev F, 7 July 2026
Page 3 of 3
5. Rules for one-off programs on Cell 2
1
Write the program as a URScript file. It is loaded through the Script File node in CELL2_RUN.urp, so the file
defines its functions and calls the main one on its last line.
2
Start with a header: file name, purpose, author, date, nests used, data files used.
3
Travel between nests with the TCP at Z 260 mm or higher, by joint move, at up to 1.2 rad/s and 2.0 rad/s². Solve
every joint target with Home as the near position (qnear), so the arm swings across the operator side and never
behind the base toward the wall.
4
Enter and leave holes straight up and down by linear move: up to 250 mm/s until 40 mm above the target, then 60
mm/s down and up to 100 mm/s out.
5
Check for a tube after every pick. If there is none, try once more. If the second try misses, raise the tool, switch on
the amber light and stop with a popup that names the rack and hole. Continue tries the same hole again. Never
skip a tube.
6
Check air pressure before the first move.
7
Have the operator confirm by popup what is in the nests at the start and at every change of racks or trays. Park at
Home while people are handling racks or trays.
8
Let the operator start part way through, by move number, so that an interrupted run can be finished.
9
Put a DRY_RUN switch at the top of the file. A dry run goes through every move but stays 100 mm above normal
height at the holes and leaves the jaws alone.
10 Write one log line per move: move number, source nest and hole, tray and hole, plot and entry.
11 Keep each list to 150 elements or fewer. Longer ones have been slow to load on this controller.
6. Revisions
Rev
Date
By
Change
C
11 Nov 2024
J. Hansen
Air gripper replaces electric; signals DI1 to DI3 added
D
3 Mar 2025
J. Hansen
Planter tray nests T1 to T4 added
E
9 Apr 2026
T. Washington
Labeler V-block added; DO6
F
7 July 2026
J. Hansen
Bench moved 6 July, all nests retaught; scale out for calibration
```

## PON27\_field\_book.xlsx

[Open the file](inputs/PON27_field_book.xlsx) · Excel workbook, 22 KB

**Sheet: Planting**

| PON27  Preliminary Observation Nursery, 2027 harvest |   |   |
|---|---|---|
| Skeleton Creek Wheat Genetics, Enid, OK |   | Field book v2, 10 July 2026, C. Estrada / P. Hollis |
|   | Carrier (CAR) | Kremlin (KRE) |
| Design | RCB, 3 reps, 48 entries | RCB, 3 reps, 48 entries (separate randomization) |
| Field size | 12 ranges x 12 passes, 144 plots | 12 ranges x 12 passes, 144 plots |
| Reps | Rep 1 = ranges 1-4, rep 2 = 5-8, rep 3 = 9-12 | Same |
| Plot | 2.5 ft x 5 ft, 4 rows at 7.5 in | Same |
| Plot number | Range x 100 + pass (plot 1104 = range 11, pass 4) | Same |
| Orientation | Range 1 at south end; pass 1 on west side | Range 1 at south end; pass 1 on west side |
| Seed per plot | 9.0 g | 12.0 g (no-till behind canola) |
| Planter start | Southwest corner: pass 1, range 1 | Southeast corner at the gate: pass 12, range 1 |
| Planter path | Pass 1 northbound (range 1 to 12), pass 2 southbound (12 to 1), and so on back and forth to pass 12 | Pass 12 northbound (range 1 to 12), pass 11 southbound (12 to 1), and so on back and forth to pass 1 |
| Border | Bulk Gallagher through the drill box, not from tubes | Same |
| Trays | CAR-1 to CAR-4 | KRE-1 to KRE-4 |
| Planter trays hold 36 tubes: rows A-C, holes 1-12. The rider takes tubes A1 to A12, then B1 to B12, then C1 to C12, then the next tray, so each tray row is one pass in the order the planter trips the plots. |   |   |
| FILL = bulk Gallagher in the plot where a line was short of seed. FILL tubes are weighed for the site like any other. |   |   |
| v2: entry 33 cut to 2 tubes at CAR and 1 at KRE; entry 17 cut to 2 tubes at KRE (short after cleaning). FILL put in those plots. |   |   |

**Sheet: Entries**

| Entry | Line | Pedigree | Type | Protein 2026, % | Test wt 2026, lb/bu |
|---|---|---|---|---|---|
| 1 | SCW23-1032-2 | Big Country/Doublestop CL+//SCW17-234 | F5:7 line | 11.4 | 60.5 |
| 2 | SCW23-1053-8 | Iba/Duster | F5:7 line | 12.5 | 62.1 |
| 3 | SCW23-1053-10 | Iba/Duster | F5:7 line | 11.6 | 58.4 |
| 4 | SCW23-1063-43 | Endurance/Doublestop CL+ | F5:7 line | 13.3 | 61.2 |
| 5 | SCW23-1063-58 | Endurance/Doublestop CL+ | F5:7 line | 11.7 | 61.8 |
| 6 | SCW23-1077-18 | Doublestop CL+/Uncharted | F5:7 line | 11.4 | 61.4 |
| 7 | SCW23-1077-39 | Doublestop CL+/Uncharted | F5:7 line | 12.7 | 61.6 |
| 8 | SCW23-1077-48 | Doublestop CL+/Uncharted | F5:7 line | 12.8 | 60.6 |
| 9 | SCW23-1077-57 | Doublestop CL+/Uncharted | F5:7 line | 12.5 | 59.8 |
| 10 | SCW23-1079-44 | Smith's Gold/Green Hammer | F5:7 line | 12.5 | 62 |
| 11 | SCW23-1079-49 | Smith's Gold/Green Hammer | F5:7 line | 12.9 | 62 |
| 12 | SCW23-1116-14 | Endurance/Smith's Gold//SCW17-239 | F5:7 line | 13 | 61.1 |
| 13 | SCW23-1116-27 | Endurance/Smith's Gold//SCW17-239 | F5:7 line | 12.9 | 61.6 |
| 14 | SCW23-1116-55 | Endurance/Smith's Gold//SCW17-239 | F5:7 line | 12.9 | 60 |
| 15 | SCW23-1116-57 | Endurance/Smith's Gold//SCW17-239 | F5:7 line | 12 | 62 |
| 16 | SCW23-1127-13 | Uncharted/OK Corral | F5:7 line | 13.2 | 58.5 |
| 17 | SCW23-1127-30 | Uncharted/OK Corral | F5:7 line | 13.3 | 59.4 |
| 18 | SCW23-1127-45 | Uncharted/OK Corral | F5:7 line | 11.9 | 62.1 |
| 19 | SCW23-1144-35 | Doublestop CL+/Bentley//SCW17-259 | F5:7 line | 11.8 | 59.2 |
| 20 | SCW23-1144-40 | Doublestop CL+/Bentley//SCW17-259 | F5:7 line | 13.1 | 60.6 |
| 21 | SCW23-1144-41 | Doublestop CL+/Bentley//SCW17-259 | F5:7 line | 12.1 | 61.3 |
| 22 | SCW23-1157-14 | Smith's Gold/Gallagher | F5:7 line | 12.5 | 60.7 |
| 23 | SCW23-1157-20 | Smith's Gold/Gallagher | F5:7 line | 11.4 | 58.8 |
| 24 | SCW23-1157-23 | Smith's Gold/Gallagher | F5:7 line | 11.5 | 61 |
| 25 | SCW23-1157-52 | Smith's Gold/Gallagher | F5:7 line | 13 | 60.5 |
| 26 | SCW23-1170-13 | Uncharted/Smith's Gold | F5:7 line | 11.2 | 59.8 |
| 27 | SCW23-1170-42 | Uncharted/Smith's Gold | F5:7 line | 12.8 | 61.7 |
| 28 | SCW23-1170-54 | Uncharted/Smith's Gold | F5:7 line | 10.9 | 58 |
| 29 | SCW23-1178-25 | OK Corral/Bentley | F5:7 line | 11.5 | 61.5 |
| 30 | SCW23-1178-45 | OK Corral/Bentley | F5:7 line | 11 | 60.3 |
| 31 | SCW23-1178-59 | OK Corral/Bentley | F5:7 line | 11.1 | 60.8 |
| 32 | SCW23-1189-10 | Green Hammer/Uncharted | F5:7 line | 11.7 | 57.9 |
| 33 | SCW23-1189-22 | Green Hammer/Uncharted | F5:7 line | 12.8 | 59.8 |
| 34 | SCW23-1189-35 | Green Hammer/Uncharted | F5:7 line | 11 | 61.3 |
| 35 | SCW23-1250-11 | Uncharted/Iba | F5:7 line | 11.9 | 60.6 |
| 36 | SCW23-1250-13 | Uncharted/Iba | F5:7 line | 12.3 | 61.9 |
| 37 | SCW23-1250-26 | Uncharted/Iba | F5:7 line | 11 | 61 |
| 38 | SCW23-1250-32 | Uncharted/Iba | F5:7 line | 11 | 59.6 |
| 39 | SCW23-1279-18 | Big Country/Gallagher | F5:7 line | 11.3 | 61.3 |
| 40 | SCW23-1279-24 | Big Country/Gallagher | F5:7 line | 13.4 | 58.2 |
| 41 | SCW23-1279-53 | Big Country/Gallagher | F5:7 line | 11.5 | 61.3 |
| 42 | SCW23-1294-16 | Bentley/Smith's Gold | F5:7 line | 13.2 | 61.6 |
| 43 | SCW23-1294-30 | Bentley/Smith's Gold | F5:7 line | 12.5 | 61 |
| 44 | SCW23-1294-33 | Bentley/Smith's Gold | F5:7 line | 12.7 | 62.1 |
| 45 | Gallagher | released variety | check | 12.4 | 61 |
| 46 | Smith's Gold | released variety | check | 11.5 | 59 |
| 47 | Showdown | released variety | check | 12.5 | 58.9 |
| 48 | Green Hammer | released variety | check | 12.4 | 58.8 |

**Sheet: Carrier plots**

| Plot | Rep | Range | Pass | Entry | Line | Note |
|---|---|---|---|---|---|---|
| 101 | 1 | 1 | 1 | 24 | SCW23-1157-23 |   |
| 102 | 1 | 1 | 2 | 20 | SCW23-1144-40 |   |
| 103 | 1 | 1 | 3 | 46 | Smith's Gold | check |
| 104 | 1 | 1 | 4 | 35 | SCW23-1250-11 |   |
| 105 | 1 | 1 | 5 | 36 | SCW23-1250-13 |   |
| 106 | 1 | 1 | 6 | 16 | SCW23-1127-13 |   |
| 107 | 1 | 1 | 7 | 6 | SCW23-1077-18 |   |
| 108 | 1 | 1 | 8 | 11 | SCW23-1079-49 |   |
| 109 | 1 | 1 | 9 | 41 | SCW23-1279-53 |   |
| 110 | 1 | 1 | 10 | 14 | SCW23-1116-55 |   |
| 111 | 1 | 1 | 11 | 27 | SCW23-1170-42 |   |
| 112 | 1 | 1 | 12 | 7 | SCW23-1077-39 |   |
| 201 | 1 | 2 | 1 | 3 | SCW23-1053-10 |   |
| 202 | 1 | 2 | 2 | 15 | SCW23-1116-57 |   |
| 203 | 1 | 2 | 3 | 17 | SCW23-1127-30 |   |
| 204 | 1 | 2 | 4 | 34 | SCW23-1189-35 |   |
| 205 | 1 | 2 | 5 | 48 | Green Hammer | check |
| 206 | 1 | 2 | 6 | 21 | SCW23-1144-41 |   |
| 207 | 1 | 2 | 7 | 19 | SCW23-1144-35 |   |
| 208 | 1 | 2 | 8 | 5 | SCW23-1063-58 |   |
| 209 | 1 | 2 | 9 | 37 | SCW23-1250-26 |   |
| 210 | 1 | 2 | 10 | 13 | SCW23-1116-27 |   |
| 211 | 1 | 2 | 11 | 42 | SCW23-1294-16 |   |
| 212 | 1 | 2 | 12 | 44 | SCW23-1294-33 |   |
| 301 | 1 | 3 | 1 | 32 | SCW23-1189-10 |   |
| 302 | 1 | 3 | 2 | 10 | SCW23-1079-44 |   |
| 303 | 1 | 3 | 3 | 18 | SCW23-1127-45 |   |
| 304 | 1 | 3 | 4 | 39 | SCW23-1279-18 |   |
| 305 | 1 | 3 | 5 | 47 | Showdown | check |
| 306 | 1 | 3 | 6 | 2 | SCW23-1053-8 |   |
| 307 | 1 | 3 | 7 | 38 | SCW23-1250-32 |   |
| 308 | 1 | 3 | 8 | 12 | SCW23-1116-14 |   |
| 309 | 1 | 3 | 9 | 43 | SCW23-1294-30 |   |
| 310 | 1 | 3 | 10 | 33 | SCW23-1189-22 |   |
| 311 | 1 | 3 | 11 | 29 | SCW23-1178-25 |   |
| 312 | 1 | 3 | 12 | 26 | SCW23-1170-13 |   |
| 401 | 1 | 4 | 1 | 1 | SCW23-1032-2 |   |
| 402 | 1 | 4 | 2 | 23 | SCW23-1157-20 |   |
| 403 | 1 | 4 | 3 | 40 | SCW23-1279-24 |   |
| 404 | 1 | 4 | 4 | 9 | SCW23-1077-57 |   |
| 405 | 1 | 4 | 5 | 31 | SCW23-1178-59 |   |
| 406 | 1 | 4 | 6 | 25 | SCW23-1157-52 |   |
| 407 | 1 | 4 | 7 | 8 | SCW23-1077-48 |   |
| 408 | 1 | 4 | 8 | 30 | SCW23-1178-45 |   |
| 409 | 1 | 4 | 9 | 45 | Gallagher | check |
| 410 | 1 | 4 | 10 | 28 | SCW23-1170-54 |   |
| 411 | 1 | 4 | 11 | 4 | SCW23-1063-43 |   |
| 412 | 1 | 4 | 12 | 22 | SCW23-1157-14 |   |
| 501 | 2 | 5 | 1 | 46 | Smith's Gold | check |
| 502 | 2 | 5 | 2 | 26 | SCW23-1170-13 |   |
| 503 | 2 | 5 | 3 | 10 | SCW23-1079-44 |   |
| 504 | 2 | 5 | 4 | 17 | SCW23-1127-30 |   |
| 505 | 2 | 5 | 5 | 23 | SCW23-1157-20 |   |
| 506 | 2 | 5 | 6 | 39 | SCW23-1279-18 |   |
| 507 | 2 | 5 | 7 | 4 | SCW23-1063-43 |   |
| 508 | 2 | 5 | 8 | 3 | SCW23-1053-10 |   |
| 509 | 2 | 5 | 9 | 43 | SCW23-1294-30 |   |
| 510 | 2 | 5 | 10 | 37 | SCW23-1250-26 |   |
| 511 | 2 | 5 | 11 | 29 | SCW23-1178-25 |   |

… (85 more rows in the original file)

**Sheet: Kremlin plots**

| Plot | Rep | Range | Pass | Entry | Line | Note |
|---|---|---|---|---|---|---|
| 101 | 1 | 1 | 1 | 16 | SCW23-1127-13 |   |
| 102 | 1 | 1 | 2 | 23 | SCW23-1157-20 |   |
| 103 | 1 | 1 | 3 | 35 | SCW23-1250-11 |   |
| 104 | 1 | 1 | 4 | 15 | SCW23-1116-57 |   |
| 105 | 1 | 1 | 5 | 31 | SCW23-1178-59 |   |
| 106 | 1 | 1 | 6 | 24 | SCW23-1157-23 |   |
| 107 | 1 | 1 | 7 | 10 | SCW23-1079-44 |   |
| 108 | 1 | 1 | 8 | 40 | SCW23-1279-24 |   |
| 109 | 1 | 1 | 9 | 25 | SCW23-1157-52 |   |
| 110 | 1 | 1 | 10 | 20 | SCW23-1144-40 |   |
| 111 | 1 | 1 | 11 | 47 | Showdown | check |
| 112 | 1 | 1 | 12 | 4 | SCW23-1063-43 |   |
| 201 | 1 | 2 | 1 | 27 | SCW23-1170-42 |   |
| 202 | 1 | 2 | 2 | 26 | SCW23-1170-13 |   |
| 203 | 1 | 2 | 3 | 21 | SCW23-1144-41 |   |
| 204 | 1 | 2 | 4 | 44 | SCW23-1294-33 |   |
| 205 | 1 | 2 | 5 | 1 | SCW23-1032-2 |   |
| 206 | 1 | 2 | 6 | 45 | Gallagher | check |
| 207 | 1 | 2 | 7 | 36 | SCW23-1250-13 |   |
| 208 | 1 | 2 | 8 | 2 | SCW23-1053-8 |   |
| 209 | 1 | 2 | 9 | 11 | SCW23-1079-49 |   |
| 210 | 1 | 2 | 10 | 13 | SCW23-1116-27 |   |
| 211 | 1 | 2 | 11 | 28 | SCW23-1170-54 |   |
| 212 | 1 | 2 | 12 | 7 | SCW23-1077-39 |   |
| 301 | 1 | 3 | 1 | 42 | SCW23-1294-16 |   |
| 302 | 1 | 3 | 2 | 46 | Smith's Gold | check |
| 303 | 1 | 3 | 3 | 43 | SCW23-1294-30 |   |
| 304 | 1 | 3 | 4 | 3 | SCW23-1053-10 |   |
| 305 | 1 | 3 | 5 | 32 | SCW23-1189-10 |   |
| 306 | 1 | 3 | 6 | 6 | SCW23-1077-18 |   |
| 307 | 1 | 3 | 7 | 5 | SCW23-1063-58 |   |
| 308 | 1 | 3 | 8 | 12 | SCW23-1116-14 |   |
| 309 | 1 | 3 | 9 | 8 | SCW23-1077-48 |   |
| 310 | 1 | 3 | 10 | 18 | SCW23-1127-45 |   |
| 311 | 1 | 3 | 11 | 29 | SCW23-1178-25 |   |
| 312 | 1 | 3 | 12 | 19 | SCW23-1144-35 |   |
| 401 | 1 | 4 | 1 | 14 | SCW23-1116-55 |   |
| 402 | 1 | 4 | 2 | 39 | SCW23-1279-18 |   |
| 403 | 1 | 4 | 3 | 33 | SCW23-1189-22 |   |
| 404 | 1 | 4 | 4 | 48 | Green Hammer | check |
| 405 | 1 | 4 | 5 | 37 | SCW23-1250-26 |   |
| 406 | 1 | 4 | 6 | 17 | SCW23-1127-30 |   |
| 407 | 1 | 4 | 7 | 30 | SCW23-1178-45 |   |
| 408 | 1 | 4 | 8 | 38 | SCW23-1250-32 |   |
| 409 | 1 | 4 | 9 | 41 | SCW23-1279-53 |   |
| 410 | 1 | 4 | 10 | 34 | SCW23-1189-35 |   |
| 411 | 1 | 4 | 11 | 9 | SCW23-1077-57 |   |
| 412 | 1 | 4 | 12 | 22 | SCW23-1157-14 |   |
| 501 | 2 | 5 | 1 | 5 | SCW23-1063-58 |   |
| 502 | 2 | 5 | 2 | 45 | Gallagher | check |
| 503 | 2 | 5 | 3 | 9 | SCW23-1077-57 |   |
| 504 | 2 | 5 | 4 | 4 | SCW23-1063-43 |   |
| 505 | 2 | 5 | 5 | 14 | SCW23-1116-55 |   |
| 506 | 2 | 5 | 6 | 40 | SCW23-1279-24 |   |
| 507 | 2 | 5 | 7 | 21 | SCW23-1144-41 |   |
| 508 | 2 | 5 | 8 | 32 | SCW23-1189-10 |   |
| 509 | 2 | 5 | 9 | 23 | SCW23-1157-20 |   |
| 510 | 2 | 5 | 10 | 38 | SCW23-1250-32 |   |
| 511 | 2 | 5 | 11 | 12 | SCW23-1116-14 |   |

… (85 more rows in the original file)

**Sheet: Carrier map**

| Carrier - entry by plot, looking north (range 12 at top) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rep | Range | Pass 1 | Pass 2 | Pass 3 | Pass 4 | Pass 5 | Pass 6 | Pass 7 | Pass 8 | Pass 9 | Pass 10 | Pass 11 | Pass 12 |
| 3 | 12 | 47 | 40 | 20 | 18 | 34 | 21 | 15 | 37 | 4 | 2 | 6 | 41 |
| 3 | 11 | 8 | 43 | 14 | 10 | 12 | 24 | 26 | 23 | 35 | 42 | 45 | 7 |
| 3 | 10 | 27 | 39 | 9 | 28 | 1 | 17 | 11 | 36 | 30 | 5 | 48 | 3 |
| 3 | 9 | 25 | 22 | FILL | 38 | 44 | 29 | 16 | 46 | 13 | 19 | 31 | 32 |
| 2 | 8 | 5 | 24 | 41 | 38 | 2 | 42 | 28 | 13 | 36 | 7 | 45 | 33 |
| 2 | 7 | 15 | 22 | 44 | 1 | 32 | 27 | 25 | 6 | 8 | 34 | 47 | 35 |
| 2 | 6 | 16 | 14 | 18 | 40 | 31 | 21 | 12 | 48 | 11 | 19 | 9 | 20 |
| 2 | 5 | 46 | 26 | 10 | 17 | 23 | 39 | 4 | 3 | 43 | 37 | 29 | 30 |
| 1 | 4 | 1 | 23 | 40 | 9 | 31 | 25 | 8 | 30 | 45 | 28 | 4 | 22 |
| 1 | 3 | 32 | 10 | 18 | 39 | 47 | 2 | 38 | 12 | 43 | 33 | 29 | 26 |
| 1 | 2 | 3 | 15 | 17 | 34 | 48 | 21 | 19 | 5 | 37 | 13 | 42 | 44 |
| 1 | 1 | 24 | 20 | 46 | 35 | 36 | 16 | 6 | 11 | 41 | 14 | 27 | 7 |
| Yellow = check, red = FILL |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Kremlin map**

| Kremlin - entry by plot, looking north (range 12 at top) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rep | Range | Pass 1 | Pass 2 | Pass 3 | Pass 4 | Pass 5 | Pass 6 | Pass 7 | Pass 8 | Pass 9 | Pass 10 | Pass 11 | Pass 12 |
| 3 | 12 | FILL | 7 | 29 | 3 | 32 | 4 | 46 | 24 | 20 | 27 | 2 | 11 |
| 3 | 11 | 41 | 13 | 34 | 18 | 45 | 35 | 9 | FILL | 8 | 15 | 12 | 28 |
| 3 | 10 | 26 | 37 | 47 | 5 | 42 | 38 | 22 | 30 | 16 | 19 | 40 | 1 |
| 3 | 9 | 10 | 39 | 6 | 31 | 21 | 36 | 44 | 23 | 48 | 25 | 43 | 14 |
| 2 | 8 | 10 | 17 | 35 | 1 | FILL | 44 | 15 | 20 | 29 | 47 | 16 | 19 |
| 2 | 7 | 6 | 31 | 43 | 2 | 11 | 37 | 30 | 36 | 3 | 26 | 42 | 46 |
| 2 | 6 | 48 | 25 | 24 | 18 | 34 | 8 | 13 | 27 | 7 | 41 | 22 | 39 |
| 2 | 5 | 5 | 45 | 9 | 4 | 14 | 40 | 21 | 32 | 23 | 38 | 12 | 28 |
| 1 | 4 | 14 | 39 | 33 | 48 | 37 | 17 | 30 | 38 | 41 | 34 | 9 | 22 |
| 1 | 3 | 42 | 46 | 43 | 3 | 32 | 6 | 5 | 12 | 8 | 18 | 29 | 19 |
| 1 | 2 | 27 | 26 | 21 | 44 | 1 | 45 | 36 | 2 | 11 | 13 | 28 | 7 |
| 1 | 1 | 16 | 23 | 35 | 15 | 31 | 24 | 10 | 40 | 25 | 20 | 47 | 4 |
| Yellow = check, red = FILL |   |   |   |   |   |   |   |   |   |   |   |   |   |

## PON27\_source\_racks.csv

[Open the file](inputs/PON27_source_racks.csv) · CSV table, 14 KB

| rack | hole | entry | line | site | grams | packed | by | remarks |
|---|---|---|---|---|---|---|---|---|
| S1 | A1 | 1 | SCW23-1032-2 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A2 | 2 | SCW23-1053-8 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A3 | 3 | SCW23-1053-10 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A4 | 4 | SCW23-1063-43 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A5 | 5 | SCW23-1063-58 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A6 | 6 | SCW23-1077-18 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A7 | 7 | SCW23-1077-39 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A8 | 8 | SCW23-1077-48 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A9 | 10 | SCW23-1079-44 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A10 | 11 | SCW23-1079-49 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A11 | 12 | SCW23-1116-14 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | A12 | 13 | SCW23-1116-27 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B1 | 1 | SCW23-1032-2 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B2 | 2 | SCW23-1053-8 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B3 | 3 | SCW23-1053-10 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B4 | 4 | SCW23-1063-43 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B5 | 5 | SCW23-1063-58 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B6 | 6 | SCW23-1077-18 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B7 | 7 | SCW23-1077-39 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B8 | 8 | SCW23-1077-48 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B9 | 10 | SCW23-1079-44 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B10 | 11 | SCW23-1079-49 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B11 | 12 | SCW23-1116-14 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | B12 | 13 | SCW23-1116-27 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C1 | 1 | SCW23-1032-2 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C2 | 2 | SCW23-1053-8 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C3 | 3 | SCW23-1053-10 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C4 | 4 | SCW23-1063-43 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C5 | 5 | SCW23-1063-58 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C6 | 6 | SCW23-1077-18 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C7 | 7 | SCW23-1077-39 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C8 | 8 | SCW23-1077-48 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C9 | 10 | SCW23-1079-44 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C10 | 11 | SCW23-1079-49 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C11 | 12 | SCW23-1116-14 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | C12 | 13 | SCW23-1116-27 | CAR | 9.0 | 2026-07-07 | JV |   |
| S1 | D1 | 1 | SCW23-1032-2 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D2 | 2 | SCW23-1053-8 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D3 | 3 | SCW23-1053-10 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D4 | 4 | SCW23-1063-43 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D5 | 5 | SCW23-1063-58 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D6 | 6 | SCW23-1077-18 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D7 | 7 | SCW23-1077-39 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D8 | 8 | SCW23-1077-48 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D9 | 10 | SCW23-1079-44 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D10 | 11 | SCW23-1079-49 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D11 | 12 | SCW23-1116-14 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | D12 | 13 | SCW23-1116-27 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E1 | 1 | SCW23-1032-2 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E2 | 2 | SCW23-1053-8 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E3 | 3 | SCW23-1053-10 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E4 | 4 | SCW23-1063-43 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E5 | 5 | SCW23-1063-58 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E6 | 6 | SCW23-1077-18 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E7 | 7 | SCW23-1077-39 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E8 | 8 | SCW23-1077-48 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E9 | 10 | SCW23-1079-44 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E10 | 11 | SCW23-1079-49 | KRE | 12.0 | 2026-07-07 | JV |   |
| S1 | E11 | 12 | SCW23-1116-14 | KRE | 12.0 | 2026-07-07 | JV |   |

… (229 more rows in the original file)

## TUBE\_RELABEL\_0412.script

[Open the file](inputs/TUBE_RELABEL_0412.script) · SCRIPT file, 4 KB

```
# ------------------------------------------------------------------
# TUBE_RELABEL_0412.script
# Cell 2, UR5e, PolyScript 5.14
# One-off: second label on 24 tubes of the 2026 increase lots.
#   Rack in nest S1, rows A and B. Each tube goes to the labeler
#   V-block (LBL), is labeled, and goes back to the same hole.
# Author: T. Washington        Date: 12 Apr 2026
# Nests as taught 9 Apr 2026
# ------------------------------------------------------------------

global DRY_RUN = False
global HOME    = [-1.9501, -1.9467, 1.8605, -1.4846, -1.5708, 2.7623]
global Z_TRAVEL = 0.260
global PITCH    = 0.032

# S1 hole A1, tool X along holes 1 to 12, tool Y along rows A to F
global S1  = p[0.3921, 0.2497, 0.0920, 0.0052, 3.1412, 0.0007]
global LBL = p[-0.4772, 0.2103, 0.1312, 0.0041, 3.1390, 0.0020]

# ---------- gripper ----------
def jaws_open():
  set_standard_digital_out(0, False)
  set_standard_digital_out(1, True)
  local n = 0
  while (not get_standard_digital_in(1) and n < 100):
    sleep(0.01)
    n = n + 1
  end
end

# returns True when a tube is in the jaws
def jaws_close():
  set_standard_digital_out(1, False)
  set_standard_digital_out(0, True)
  sleep(0.35)
  return (get_standard_digital_in(2) and not get_standard_digital_in(3))
end

# ---------- motion ----------
# same point, at travel height
def above(target):
  return p[target[0], target[1], Z_TRAVEL, target[3], target[4], target[5]]
end

def lifted(target, dz):
  return p[target[0], target[1], target[2] + dz, target[3], target[4], target[5]]
end

def travel_to(target):
  movej(get_inverse_kin(above(target), qnear=HOME), a=2.0, v=1.2)
end

def go_down(target):
  movel(lifted(target, 0.040), a=1.0, v=0.25)
  movel(target, a=0.5, v=0.06)
end

def go_up(target):
  movel(lifted(target, 0.040), a=0.5, v=0.10)
  movel(above(target), a=1.0, v=0.25)
end

def call_operator(msg):
  set_standard_digital_out(4, True)
  popup(msg, title="Cell 2", warning=True, error=False, blocking=True)
  set_standard_digital_out(4, False)
end

def pick(target, label):
  travel_to(target)
  if (DRY_RUN):
    go_down(lifted(target, 0.100))
    go_up(lifted(target, 0.100))
  else:
    jaws_open()
    go_down(target)
    while (not jaws_close()):
      jaws_open()
      go_up(target)
      call_operator(str_cat("No tube at ", label))
      go_down(target)
    end
    go_up(target)
  end
end

def place(target):
  travel_to(target)
  if (DRY_RUN):
    go_down(lifted(target, 0.100))
    go_up(lifted(target, 0.100))
  else:
    go_down(lifted(target, 0.003))
    jaws_open()
    go_up(target)
  end
end

# ---------- main ----------
def TUBE_RELABEL_0412():
  set_tcp(p[0, 0, 0.172, 0, 0, 0])
  set_payload(0.92, [0, 0, 0.061])

  while (not get_standard_digital_in(0)):
    call_operator("Air pressure is low. Restore air, then Continue.")
  end
  movej(HOME, a=1.4, v=1.0)
  jaws_open()
  call_operator("Rack in S1, tubes in rows A and B, labeler on. Continue to start.")

  local first = request_integer_from_primary_client("Start at tube number (1 to 24)")
  if (first < 1 or first > 24):
    first = 1
  end

  local i = first - 1
  while (i < 24):
    local row = floor(i / 12)
    local col = i - 12 * row
    local hole = pose_trans(S1, p[col * PITCH, row * PITCH, 0, 0, 0, 0])
    textmsg("RELABEL tube ", i + 1)

    pick(hole, str_cat("S1 tube ", i + 1))
    place(LBL)
    set_standard_digital_out(6, True)      # labeler cycle
    sleep(1.8)
    set_standard_digital_out(6, False)
    pick(LBL, "labeler")
    place(hole)
    i = i + 1
  end

  movej(HOME, a=1.4, v=1.0)
  popup("Relabel complete, 24 tubes.", title="Cell 2", blocking=True)
end

TUBE_RELABEL_0412()
```

## cell2\_nests.csv

[Open the file](inputs/cell2_nests.csv) · CSV table, 2 KB

| nest | point | x\_mm | y\_mm | z\_mm | rx\_rad | ry\_rad | rz\_rad | taught | by | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | A1 | 388.4 | 255.9 | 92.1 | -0.008 | 3.141 | 0.000 | 2026-07-06 | TW | after bench move |
| S1 | A12 | 36.4 | 254.1 | 91.9 | -0.008 | 3.141 | 0.000 | 2026-07-06 | TW |   |
| S1 | F1 | 387.5 | 415.9 | 92.1 | -0.008 | 3.141 | 0.000 | 2026-07-06 | TW |   |
| S2 | A1 | -34.4 | 255.1 | 91.9 | -0.008 | -3.140 | 0.000 | 2026-07-06 | TW |   |
| S2 | A12 | -386.4 | 256.9 | 92.3 | -0.008 | -3.140 | 0.000 | 2026-07-06 | TW |   |
| S2 | F1 | -33.6 | 415.1 | 91.9 | -0.008 | -3.140 | 0.000 | 2026-07-06 | TW |   |
| S3 | A1 | 389.3 | 465.6 | 92.3 | -0.005 | 3.140 | -0.003 | 2026-07-06 | TW |   |
| S3 | A12 | 37.2 | 464.4 | 91.9 | -0.005 | 3.140 | -0.003 | 2026-07-06 | TW |   |
| S3 | F1 | 388.7 | 625.6 | 92.0 | -0.005 | 3.140 | -0.003 | 2026-07-06 | TW |   |
| S4 | A1 | -35.1 | 463.7 | 92.2 | -0.003 | -3.141 | -0.002 | 2026-07-06 | TW |   |
| S4 | A12 | -387.1 | 464.3 | 92.4 | -0.003 | -3.141 | -0.002 | 2026-07-06 | TW |   |
| S4 | F1 | -34.8 | 623.7 | 92.4 | -0.003 | -3.141 | -0.002 | 2026-07-06 | TW |   |
| T1 | A1 | 281.2 | -236.2 | 98.1 | -2.213 | -2.228 | 0.001 | 2026-07-06 | TW |   |
| T1 | A12 | 278.8 | 115.7 | 98.3 | -2.213 | -2.228 | 0.001 | 2026-07-06 | TW |   |
| T1 | C1 | 361.2 | -235.7 | 98.0 | -2.213 | -2.228 | 0.001 | 2026-07-06 | TW |   |
| T2 | A1 | 411.4 | -233.9 | 98.3 | -2.223 | -2.215 | 0.003 | 2026-07-06 | TW |   |
| T2 | A12 | 412.6 | 118.1 | 98.7 | -2.223 | -2.215 | 0.003 | 2026-07-06 | TW |   |
| T2 | C1 | 491.4 | -234.1 | 98.0 | -2.223 | -2.215 | 0.003 | 2026-07-06 | TW |   |
| T3 | A1 | -281.1 | 114.8 | 97.9 | -2.214 | 2.226 | -0.003 | 2026-07-06 | TW |   |
| T3 | A12 | -283.0 | -237.2 | 98.0 | -2.214 | 2.226 | -0.003 | 2026-07-06 | TW |   |
| T3 | C1 | -361.1 | 115.3 | 97.7 | -2.214 | 2.226 | -0.003 | 2026-07-06 | TW |   |
| T4 | A1 | -415.2 | 114.3 | 98.0 | -2.228 | 2.213 | 0.000 | 2026-07-06 | TW |   |
| T4 | A12 | -412.8 | -237.7 | 97.5 | -2.228 | 2.213 | 0.000 | 2026-07-06 | TW |   |
| T4 | C1 | -495.3 | 113.7 | 97.9 | -2.228 | 2.213 | 0.000 | 2026-07-06 | TW |   |
| LBL | drop | -474.8 | 214.6 | 131.4 | 0.004 | 3.139 | 0.002 | 2026-07-06 | TW | labeler V-block; single point |
| SCL | pan | 476.1 | 212.9 | 118.0 | 0.001 | 3.140 | -0.003 | 2026-03-18 | JH | scale removed 1 Jul for calibration |
