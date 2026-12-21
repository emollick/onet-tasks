# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BCF\_D\_border.dxf

[Open the file](inputs/BCF_D_border.dxf) · CAD drawing (DXF), 80 KB

```
Drawing with 1 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN
Text in the drawing:
```

## CDS-14\_cell\_data\_sheet\_revD.pdf

[Open the file](inputs/CDS-14_cell_data_sheet_revD.pdf) · PDF, 49 KB

```
--- page 1 of 3 ---
BAIRD CREEK CONTRACT FURNITURE, INC.
CDS-14   Rev D   01/30/2026
Cell data sheet for tool design. Dimensions mm, loads SI.
Page 1 of 3
Cell 14: edge finish unload and cart load
Plant 1, Line 3. Robot asset R-14. Prepared: K. Kowalski. Checked: A. Cunningham.
1. Cycle
Tops leave the edge finisher good face up, one at a time, every 22 s. They are pushed back against the fence and centered
by two arms. The robot picks from above, lifts, turns the top 90° so the racking edge is down, and lowers it into a slotted
cart. J6 does not rotate while a top is carried. The controller gets the part number from the line PLC before each pick, so
zone selection and pick position can change on every part.
2. Robot and wrist limits
Item
Value
Robot
Halvorsen HX60-2050, 6 axis, floor mounted
Rated payload at the flange, tool plus part
60 kg
J4 and J5 allowable moment
290 N·m
J6 allowable moment
150 N·m
J4 and J5 allowable load inertia
30 kg·m²
J6 allowable load inertia
18 kg·m²
J5 axis to flange face, along tool Z
175 mm
Allowable values are the maker's ratings. ES-27 sets how much of them may be used. J6 axis is the flange axis. J4 and J5
axes cross on it.
3. Motion with a top on the tool
Item
Value
Peak acceleration, any point on the top, any direction, controlled stops included
5.0 m/s²
Longest hold, pick to release
9 s
Pick dwell allowed for vacuum build, from cup contact
0.5 s
Press down after cup contact, programmed
8 mm
4. Tool flange
+X
+Y
6X M8 x 14 DEEP, EQ SP
ON Ø100, FIRST AT 30°
Ø8 H7 x 10 DEEP
AT 0° ON Ø100
VIEW ON FLANGE FACE, FROM THE TOOL SIDE
+Z
Ø63 H7
Ø125 h8
WRIST
HOUSING
Ø190
30
RECESS 6 DEEP
SECTION
Tool coordinates follow the flange: origin at the center of the flange face, +Z out of the flange toward the part. Do not let a
screw enter an M8 hole more than 12 mm. Face runout 0.02.

--- page 2 of 3 ---
BAIRD CREEK CONTRACT FURNITURE, INC.
CDS-14   Rev D   01/30/2026
Cell data sheet for tool design. Dimensions mm, loads SI.
Page 2 of 3
5. Pick station
FENCE
TOP, GOOD FACE UP
CENTERING ARM (2)
CELL C/L
RACKING EDGE
+X
+Y
FLOW
PICK STATION, VIEWED FROM ABOVE (24 x 60 TOP SHOWN)
Item
Value
Racking edge position
Against the fence, every part, ±1
Part center along the fence
On the cell C/L, every part, ±1.5
Tool orientation at pick
+X downstream, +Y away from the fence, +Z down
Fence and centering arm top
15 mm below the face of a 20.7 mm top. Tops all run on the same rollers, so
lower still on thicker parts
Pick position
Set per part number in the robot program, in X and Y. The tool drawing gives it as
the distance from racking edge to flange axis, and from C/L to flange axis
Space above the rollers
Open on all sides over the tool
6. Cart load
WRIST
TOOL
115 MIN, RACKING EDGE TO ANY PART OF TOOL
COMB 100 HIGH
LOWER INTO SLOT
GRAVITY = TOOL -Y
CART LOAD, END VIEW. PREVIOUS TOPS ARE BEHIND THE ONE BEING LOADED
Item
Value
Cart
Comb deck, open ends, no posts. Comb 100 high. Loaded from the back slot
forward, so the tool face is always open
Comb clearance
No part of the tool closer than 115 to the racking edge, for any top
Above the upper edge of the top
400 free. The tool may stand past the upper edge

--- page 3 of 3 ---
BAIRD CREEK CONTRACT FURNITURE, INC.
CDS-14   Rev D   01/30/2026
Cell data sheet for tool design. Dimensions mm, loads SI.
Page 3 of 3
7. Space around the tool
Item
Value
Flange face to face of top, top gripped
140 minimum, 250 maximum
Tool envelope, X by Y
1200 x 600 maximum, to fit tool stand TS-14
Behind the flange face
Outside Ø230 about the flange axis the tool may reach 40 back. Inside Ø230, bolt
heads only, 12 back, clear of the flange
8. Services at the flange
Service
Detail
Compressed air
One Ø10 tube, 5.5 bar regulated, dry, 40 µm. 300 L/min ANR maximum continuous at the tool
Signals
One M12 8 pin female connector. 24 VDC, 2 A total. 4 robot outputs, 2 robot inputs (PNP). Other two
pins are supply
Central vacuum
None in this cell
Tool changer
None. Tool bolts to the flange
9. Present tool
ET-0352, four Ø60 cups on a 280 x 280 square, one zone, 6.1 kg. Handles TT-2026-S only. All other tops are racked by
hand today, two people on 60 in and 72 in parts. ET-0352 is retired when the new tool is accepted.
10. Revisions
Rev
Date
Change
By
A
06/11/2024
First issue, TT-2026-S only
KK
B
03/04/2025
Press down 8, was 12
KK
C
12/02/2025
Cart changed to 100 comb, was 75. Clearance 115, was 90
KK
D
01/30/2026
Six part family. Peak acceleration 5.0, was 7.5. Flange figure redrawn
KK
```

## EOAT\_crib\_list\_2026-02-09.xlsx

[Open the file](inputs/EOAT_crib_list_2026-02-09.xlsx) · Excel workbook, 19 KB

**Sheet: Cups**

| EOAT CRIB LIST  -  Cups |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Contract Furniture, Plant 1 tool crib.  Export 02/09/2026 06:12.  Owner: L. Willis.  Dimensions mm. Letter dimensions: see ET-STD-011. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Description | Type | D nom | D eff | D loaded OD | Height free H | Cup stroke Z | Material | HPL contact | Holding force at -60 kPa, N | Internal vol cm³ | Thread | Mass g | On hand | Reserved |
| VC-1040 | Cup flat, cleated Ø40 | Flat, cleated | 40 | 36 | 44 | 20 | 3 | NBR | Marks | 61 | 4 | G1/8 F | 24 | 22 | 0 |
| VC-1050 | Cup flat, cleated Ø50 | Flat, cleated | 50 | 45 | 55 | 23 | 3 | NBR | Marks | 95 | 8 | G1/4 F | 34 | 16 | 4 |
| VC-1080 | Cup flat, cleated Ø80 | Flat, cleated | 80 | 74 | 86 | 31 | 5 | NBR | Marks | 258 | 28 | G1/4 F | 82 | 18 | 0 |
| VC-1110 | Cup flat, cleated Ø110 | Flat, cleated | 110 | 102 | 118 | 38 | 7 | NBR | Marks | 490 | 68 | G1/4 F | 160 | 4 | 0 |
| VC-1250 | Cup flat, cleated Ø50 | Flat, cleated | 50 | 45 | 55 | 23 | 3 | HNBR | Non-marking | 95 | 8 | G1/4 F | 34 | 20 | 8 |
| VC-1260 | Cup flat, cleated Ø60 | Flat, cleated | 60 | 55 | 65 | 26 | 4 | HNBR | Non-marking | 143 | 13 | G1/4 F | 47 | 24 | 6 |
| VC-1280 | Cup flat, cleated Ø80 | Flat, cleated | 80 | 74 | 86 | 31 | 5 | HNBR | Non-marking | 258 | 28 | G1/4 F | 82 | 16 | 4 |
| VC-1295 | Cup flat, cleated Ø95 | Flat, cleated | 95 | 88 | 102 | 35 | 6 | HNBR | Non-marking | 365 | 46 | G1/4 F | 118 | 6 | 0 |
| VC-1311 | Cup flat, cleated Ø110 | Flat, cleated | 110 | 102 | 118 | 38 | 7 | HNBR | Non-marking | 490 | 68 | G1/4 F | 160 | 2 | 0 |
| VC-1480 | Cup flat, cleated Ø80 | Flat, cleated | 80 | 74 | 86 | 31 | 5 | Silicone | Non-marking | 258 | 28 | G1/4 F | 82 | 6 | 0 |
| VC-2050 | Cup bellows 1.5 Ø50 | Bellows 1.5 | 50 | 40 | 56 | 38 | 14 | HNBR | Non-marking | 75 | 22 | G1/4 F | 46 | 12 | 0 |
| VC-2080 | Cup bellows 1.5 Ø80 | Bellows 1.5 | 80 | 66 | 88 | 52 | 22 | HNBR | Non-marking | 205 | 75 | G1/4 F | 112 | 10 | 0 |
| VC-2110 | Cup bellows 1.5 Ø110 | Bellows 1.5 | 110 | 94 | 120 | 66 | 28 | HNBR | Non-marking | 416 | 165 | G1/4 F | 205 | 0 | 0 |
| VC-2082 | Cup bellows 1.5 Ø80 | Bellows 1.5 | 80 | 66 | 88 | 52 | 22 | Silicone | Non-marking | 205 | 75 | G1/4 F | 112 | 3 | 0 |

… (more columns in the original file)

**Sheet: Levelers**

| EOAT CRIB LIST  -  Levelers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Contract Furniture, Plant 1 tool crib.  Export 02/09/2026 06:12.  Owner: L. Willis.  Dimensions mm. Letter dimensions: see ET-STD-011. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Description | Stroke S | A seat length (free) | B above mount face (free) | Mount thread | Rod thread (cup) | Vacuum port | Spring force start/end N | Max side load N | Nut A/F | Mass g | On hand | Reserved | Avail | Unit \$ |
| LC-10-15 | Level compensator, light | 15 | 42 | 36 | M16x1 | G1/8 M | G1/8 F | 4 / 9 | 40 | 22 | 96 | 18 | 0 | 18 | 38.5 |
| LC-14-25 | Level compensator, std | 25 | 62 | 48 | M20x1.5 | G1/4 M | G1/4 F | 8 / 19 | 95 | 30 | 208 | 14 | 2 | 12 | 54.2 |
| LC-14-50 | Level compensator, std, long | 50 | 92 | 78 | M20x1.5 | G1/4 M | G1/4 F | 8 / 24 | 70 | 30 | 262 | 6 | 0 | 6 | 61.8 |
| LC-20-25 | Level compensator, heavy | 25 | 74 | 60 | M30x1.5 | G3/8 M | G3/8 F | 14 / 30 | 180 | 41 | 455 | 4 | 0 | 4 | 96 |
| LC-14-25Q | Level compensator, old style | 25 | 60 | 50 | 3/4-16 | 1/4 NPT | 1/4 NPT | 8 / 19 | 80 | 28 | 220 | 9 | 0 | 9 | 0 |

… (more columns in the original file)

**Sheet: Brackets**

| EOAT CRIB LIST  -  Brackets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Contract Furniture, Plant 1 tool crib.  Export 02/09/2026 06:12.  Owner: L. Willis.  Dimensions mm. Letter dimensions: see ET-STD-011. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Description | Hole for | C offset from rail C/L | T plate thk | Width along rail | Bolting | Mass g | On hand | Reserved | Avail | Unit \$ | Lead, work days | Status | Remarks |
| LB-40A | Leveler bracket, flat, 40 series | Ø16.5 | 35 | 8 | 50 | 2x M8 into T-slot, 30 c/c | 74 | 10 | 0 | 10 | 14.1 | 3 | Active | For LC-10 |
| LB-40B | Leveler bracket, flat, 40 series | Ø20.5 | 45 | 10 | 50 | 2x M8 into T-slot, 30 c/c | 118 | 20 | 4 | 16 | 16.75 | 3 | Active | For LC-14 |
| LB-40H | Leveler bracket, heavy, 40 series | Ø30.5 | 55 | 12 | 70 | 2x M8 into T-slot, 50 c/c | 236 | 4 | 0 | 4 | 24.4 | 10 | Active | For LC-20 |
| LB-45B | Leveler bracket, flat, 45 series | Ø20.5 | 50 | 10 | 50 | 2x M8 into T-slot, 30 c/c | 125 | 7 | 0 | 7 | 0 | 0 | Obsolete | 45 series rail no longer stocked |

**Sheet: Ejectors**

| EOAT CRIB LIST  -  Ejectors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Contract Furniture, Plant 1 tool crib.  Export 02/09/2026 06:12.  Owner: L. Willis.  Dimensions mm. Letter dimensions: see ET-STD-011. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Description | Nozzle | Suction flow L/min | Max vacuum kPa | Evac time to -60 kPa, s/L | Air use at 5.5 bar, L/min ANR | Suction valve (no power) | Check valve | Switch / output | Blow-off valve | Electrical | Air / vac ports | Size LxWxH | Mounting | Mass g |
| VE-10-NC | Compact ejector 1.0 NC | 1 | 38 | -85 | 3.1 | 48 | Suction OFF | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G1/4 F / G3/8 F | 128x34x92 | 2x M5 thru, 60 c/c | 395 |
| VE-10-NO | Compact ejector 1.0 NO | 1 | 38 | -85 | 3.1 | 48 | Suction ON | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G1/4 F / G3/8 F | 128x34x92 | 2x M5 thru, 60 c/c | 395 |
| VE-15-NC | Compact ejector 1.5 NC | 1.5 | 72 | -85 | 1.55 | 104 | Suction OFF | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G1/4 F / G3/8 F | 128x34x92 | 2x M5 thru, 60 c/c | 410 |
| VE-15-NO | Compact ejector 1.5 NO | 1.5 | 72 | -85 | 1.55 | 104 | Suction ON | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G1/4 F / G3/8 F | 128x34x92 | 2x M5 thru, 60 c/c | 410 |
| VE-20-NC | Compact ejector 2.0 NC | 2 | 125 | -85 | 0.9 | 186 | Suction OFF | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G1/4 F / G3/8 F | 152x42x104 | 2x M6 thru, 80 c/c | 690 |
| VE-20-NO | Compact ejector 2.0 NO | 2 | 125 | -85 | 0.9 | 186 | Suction ON | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G1/4 F / G3/8 F | 152x42x104 | 2x M6 thru, 80 c/c | 690 |
| VE-25-NO | Compact ejector 2.5 NO | 2.5 | 195 | -85 | 0.58 | 290 | Suction ON | Yes | 2 set points, 1x PNP | Yes | M12-5 M, 24 VDC, 2 DI 1 DO | G3/8 F / G1/2 F | 152x42x104 | 2x M6 thru, 80 c/c | 720 |
| VE-B15 | Basic ejector 1.5, no controls | 1.5 | 70 | -85 | 1.6 | 104 | None | No | None | No | None | G1/4 F / G3/8 F | 84x22x40 | 2x M4 thru, 30 c/c | 120 |

… (more columns in the original file)

**Sheet: Fittings**

| EOAT CRIB LIST  -  Fittings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Contract Furniture, Plant 1 tool crib.  Export 02/09/2026 06:12.  Owner: L. Willis.  Dimensions mm. Letter dimensions: see ET-STD-011. |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Description | Connection 1 | Connection 2 | Internal vol cm³ | Mass g | On hand | Reserved | Avail | Unit \$ | Lead, work days | Status | Remarks |
| DM-4-38 | Vacuum distributor, 4 way, aluminum | G3/8 F | 4x G1/4 F | 18 | 170 | 5 | 0 | 5 | 28.6 | 3 | Active | 90x30x30, 2x M5 thru, 70 c/c |
| DM-6-38 | Vacuum distributor, 6 way, aluminum | G3/8 F | 6x G1/4 F | 26 | 240 | 2 | 0 | 2 | 36.4 | 3 | Active | 130x30x30, 2x M5 thru, 110 c/c |
| FT-N38 | Double nipple, brass | G3/8 M | G3/8 M | 3 | 38 | 12 | 0 | 12 | 4.1 | 2 | Active |   |
| FT-S14-8 | Push-in straight, G1/4 M x 8 | G1/4 M | Ø8 tube | 1 | 16 | 60 | 10 | 50 | 2.35 | 2 | Active |   |
| FT-E14-8 | Push-in elbow, swivel, G1/4 M x 8 | G1/4 M | Ø8 tube | 1 | 21 | 48 | 8 | 40 | 3.15 | 2 | Active |   |
| FT-E18-6 | Push-in elbow, swivel, G1/8 M x 6 | G1/8 M | Ø6 tube | 0.5 | 12 | 35 | 0 | 35 | 2.7 | 2 | Active |   |
| FT-Y10-8 | Push-in Y, 10 to 2x 8 | Ø10 tube | 2x Ø8 tube | 2 | 24 | 9 | 0 | 9 | 5.6 | 2 | Active | Air supply split |
| FT-F14-100 | In-line vacuum filter, 100 µm, 8 x 8 | Ø8 tube | Ø8 tube | 6 | 34 | 14 | 0 | 14 | 12.8 | 3 | Active | Cartridge FC-100 |
| FT-F38-100 | Vacuum filter, 100 µm, G3/8 F x G3/8 M | G3/8 F | G3/8 M | 12 | 88 | 4 | 0 | 4 | 31.2 | 3 | Active | Between ejector and distributor |
| TB-8PU | Tube PU Ø8 x Ø5.5 blue |   |   | 23.8 | 32 | 90 | 0 | 90 | 1.1 | 2 | Active | Vol, mass, qty, \$ per meter |
| TB-6PU | Tube PU Ø6 x Ø4 blue |   |   | 12.6 | 19 | 75 | 0 | 75 | 0.8 | 2 | Active | Vol, mass, qty, \$ per meter |
| TB-10PU | Tube PU Ø10 x Ø7 black |   |   | 38.5 | 49 | 40 | 0 | 40 | 1.45 | 2 | Active | Vol, mass, qty, \$ per meter |
| CB-Y8-55 | Y cable, M12-8 M to 2x M12-5 F, 1 m | M12-8 M | 2x M12-5 F |   | 110 | 4 | 1 | 3 | 48 | 5 | Active | Pins per connection card EC-31 |
| CB-85 | Adapter cable, M12-8 M to M12-5 F, 1 m | M12-8 M | M12-5 F |   | 78 | 3 | 0 | 3 | 36 | 5 | Active | One ejector |
| TC-8 | Tube clip, snap-in, slot 8 | Slot 8 | Ø8 tube |   | 3 | 80 | 0 | 80 | 0.45 | 2 | Active |   |

**Sheet: Frame\_Hardware**

| EOAT CRIB LIST  -  Frame / Hardware |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Contract Furniture, Plant 1 tool crib.  Export 02/09/2026 06:12.  Owner: L. Willis.  Dimensions mm. Letter dimensions: see ET-STD-011. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Description | Size | Material | Mass | Mass unit | Ix cm⁴ | Iy cm⁴ | On hand | Reserved | Avail | Unit \$ | Lead, work days | Status | Remarks |
| XR-40L | T-slot rail 40x40 light, slot 8 | 40x40, 6100 bar | 6063-T6 | 1.52 | kg/m | 9.1 | 9.1 | 4 | 0 | 4 | 78 | 3 | Active | Price per bar. Cut in toolroom, saw ±0.5 |
| XR-40H | T-slot rail 40x40 heavy, slot 8 | 40x40, 6100 bar | 6063-T6 | 2.1 | kg/m | 12.6 | 12.6 | 2 | 0 | 2 | 104 | 3 | Active | Price per bar |
| XR-4080L | T-slot rail 40x80 light, slot 8 | 40x80, 6100 bar | 6063-T6 | 2.74 | kg/m | 16.8 | 64.5 | 2 | 0 | 2 | 139 | 3 | Active | Price per bar |
| GB-40 | Gusset bracket 40, die cast, w/ 2x M8 + T-nuts | 38x38x35 | Al | 74 | g |   |   | 34 | 4 | 30 | 6.9 | 2 | Active |   |
| JP-40T | Joining plate, T, 40 series | 120x80x6 | 6061-T6 | 118 | g |   |   | 6 | 0 | 6 | 13.2 | 3 | Active | 5x Ø9 |
| EC-40 | End cap 40x40, black | 40x40 | PA | 8 | g |   |   | 40 | 0 | 40 | 0.6 | 2 | Active |   |
| TN-8-M8 | T-nut, drop-in, slot 8, M8 | M8 | Steel | 11 | g |   |   | 220 | 20 | 200 | 0.85 | 2 | Active | 12 N·m max |
| TN-8-M5 | T-nut, drop-in, slot 8, M5 | M5 | Steel | 10 | g |   |   | 120 | 0 | 120 | 0.85 | 2 | Active |   |
| TN-8-M6 | T-nut, drop-in, slot 8, M6 | M6 | Steel | 10 | g |   |   | 60 | 0 | 60 | 0.85 | 2 | Active |   |
| PL-6061-16 | Plate blank 16 (5/8) | 300x300x15.9 | 6061-T651 | 3.86 | kg |   |   | 3 | 0 | 3 | 44 | 3 | Active | Sawn blank, as-rolled faces |
| PL-6061-19 | Plate blank 19 (3/4) | 300x300x19.05 | 6061-T651 | 4.63 | kg |   |   | 3 | 0 | 3 | 52 | 3 | Active | Sawn blank, as-rolled faces |
| PL-6061-25 | Plate blank 25 (1) | 300x300x25.4 | 6061-T651 | 6.17 | kg |   |   | 4 | 0 | 4 | 68 | 3 | Active | Sawn blank, as-rolled faces |
| PL-6061-13 | Plate blank 13 (1/2) | 300x300x12.7 | 6061-T651 | 3.09 | kg |   |   | 2 | 0 | 2 | 36 | 3 | Active | Sawn blank, as-rolled faces |
| SH-M5x16 | SHCS M5x16 | M5 | 8.8 Zn | 4 | g |   |   | 200 | 0 | 200 | 0.1 | 2 | Active |   |
| SH-M5x40 | SHCS M5x40 | M5 | 8.8 Zn | 8 | g |   |   | 90 | 0 | 90 | 0.14 | 2 | Active |   |
| SH-M5x45 | SHCS M5x45 | M5 | 8.8 Zn | 9 | g |   |   | 90 | 0 | 90 | 0.15 | 2 | Active | Thru VE-10 / VE-15 body into T-nut |
| SH-M6x50 | SHCS M6x50 | M6 | 8.8 Zn | 13 | g |   |   | 60 | 0 | 60 | 0.18 | 2 | Active |   |
| SH-M8x16 | SHCS M8x16 | M8 | 12.9 | 12 | g |   |   | 120 | 0 | 120 | 0.22 | 2 | Active |   |
| SH-M8x20 | SHCS M8x20 | M8 | 12.9 | 14 | g |   |   | 180 | 0 | 180 | 0.24 | 2 | Active |   |
| SH-M8x25 | SHCS M8x25 | M8 | 12.9 | 15 | g |   |   | 140 | 0 | 140 | 0.26 | 2 | Active |   |
| SH-M8x30 | SHCS M8x30 | M8 | 12.9 | 17 | g |   |   | 90 | 0 | 90 | 0.28 | 2 | Active |   |
| SH-M10x25 | SHCS M10x25 | M10 | 12.9 | 26 | g |   |   | 60 | 0 | 60 | 0.38 | 2 | Active |   |
| LW-M8 | Washer, wedge-lock pair, M8 | M8 | Steel Zn | 3 | g |   |   | 150 | 0 | 150 | 0.55 | 2 | Active | 2.5 thick per pair, OD 13.5 |
| FW-M8 | Flat washer M8 | M8 | Steel Zn | 2 | g |   |   | 400 | 0 | 400 | 0.04 | 2 | Active | 1.6 thick, OD 16 |
| DP-8x16 | Dowel pin Ø8 m6 x 16 | Ø8 | Hardened | 6 | g |   |   | 30 | 0 | 30 | 0.6 | 2 | Active |   |
| DP-8x24 | Dowel pin Ø8 m6 x 24 | Ø8 | Hardened | 9 | g |   |   | 24 | 0 | 24 | 0.7 | 2 | Active |   |
| DP-10x24 | Dowel pin Ø10 m6 x 24 | Ø10 | Hardened | 15 | g |   |   | 18 | 0 | 18 | 0.85 | 2 | Active |   |
| TG-ET | Tool tag, engraved, 60x25 | 60x25x1 | Anod. Al | 5 | g |   |   | 12 | 0 | 12 | 7.5 | 5 | Active | Text per ES-27 |

## ES-27\_EOAT\_design\_rev6.docx

[Open the file](inputs/ES-27_EOAT_design_rev6.docx) · Word document, 41 KB

Owner: S. Diaz, Manufacturing Engineering. Reviewed: A. Cunningham (Safety), L. Hollis (Toolroom), L. Willis (Tool crib).

#### 1 Scope

**1.1** Applies to every robot tool designed or changed for Plants 1 and 2. Section 3 and Section 4 apply to vacuum tools only.

**1.2** Tools built before Rev 4 may stay in service. Any change to one brings it under this revision.

#### 2 Loads

**2.1** Part mass is the WT MAX on the part drawing. Take g as 9.81 m/s². Take acceleration from the cell data sheet.

**2.2** Holding force is figured at -60 kPa at the cup, with the crib list holding force. The factor S is 2.0 in both cases below.

**2.3** Top face horizontal, cups above: F = m (g + a) S.

**2.4** Top face vertical, held by friction: F = m (g + a) S / µ. Use Table 1 for µ. A tool that tilts is checked in both positions.

| **Table 1. Surface**     | **µ, HNBR or NBR** | **µ, PU** |
|--------------------------|--------------------|-----------|
| HPL, dry, no film        | 0.50               | 0.55      |
| HPL with protective film | 0.35               | 0.40      |
| Melamine, dry            | 0.45               | 0.50      |
| Raw particleboard or MDF | 0.50               | 0.60      |
| Powder coated steel      | 0.45               | 0.50      |

**2.5** Weight in shear is shared equally between active cups. The share, m (g + a) / n, must not exceed the maximum side load of the leveler.

**2.6** Tool plus part: no more than 85 % of rated payload. Moment, figured with (g + a), and load inertia: no more than 80 % of the robot rating on J4, J5 and J6. Check with the tool tilted if the cell tilts the part.

#### 3 Cups and cup layout

**3.1** Silicone is not allowed in any plant area. It ruins adhesion in edge banding and powder coat.

**3.2** Cups that touch a decorative face are non-marking.

**3.3** At the loaded OD, every active cup is at least 10 mm from any part edge, hole or cutout. Nominal dimensions are used.

**3.4** At least four active cups on any part. Their centroid is within 60 mm of the part's center of gravity in X and in Y.

**3.5** No end of a part may lie more than 500 mm beyond the center of the nearest active cup, measured along X. This keeps long tops from whipping and opening the end cups.

**3.6** Every cup is on a spring leveler. The programmed press down uses no more than half the leveler stroke.

**3.7** Cups that are not active on a part are switched off. They may hang past the edge or rest on the part. A cup over an edge, hole or cutout is never left on.

**3.8** No adjustment by hand between part numbers.

#### 4 Vacuum circuit

**4.1** Cups that switch together are a zone. Each zone has its own ejector and its own vacuum switch.

**4.2** The part stays held if air or 24 V is lost. An ejector whose suction valve is ON with no power, and which has a check valve, meets this clause.

**4.3** Evacuation time is the zone volume times the ejector s/L figure. Zone volume is cups, tube, distributor and filter. It must fit inside the pick dwell on the cell data sheet.

**4.4** Total air use, all ejectors on, stays within the air available at the flange.

**4.5** One 100 µm filter per zone, reachable without removing the tool. Blow-off on every zone.

**4.6** Part present is the AND of the switches for the zones in use. Set points: H1 -60 kPa, release -5 kPa.

#### 5 Adapter plate, frame and hardware

**5.1** Adapter plates are 6061-T6, clear anodized 10 µm, at least 15 mm thick, with a male pilot of 3 to 5 mm in h7 fit to the flange recess and one dowel hole. Dowel: m6 pin, H7 in the plate. Use every flange screw hole.

**5.2** Flange screws are M8 grade 12.9, 35 N·m, with wedge-lock washers. Engagement in the steel flange is at least 8 mm. Screws in tapped aluminum: at least 1.5 x diameter.

**5.3** Frames are made from crib rail. At least two screws at every joint, so nothing can turn on one screw. The frame carries the load with no more than 1 mm deflection at the outermost cup.

**5.4** Flange screws can be reached with the frame on the plate, or the drawing states the assembly order.

**5.5** Use crib items. Nothing marked Obsolete or Do not use. If an item is short or not in the crib, mark it on the BOM with quantity to buy and lead time.

**5.6** Every tool carries tag TG-ET with the tool number, tool mass and robot asset number.

#### 6 Drawings

**6.1** Border BCF_D_border.dxf, D size, mm, third angle. Designer fills in the title block except CHECKED, TOOLROOM and APPROVED.

| **Sheet**                 | **Must show**                                                                                                                                                                                                                                                                                                                      |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Assembly                  | Plan, front and side views. Overall size, cup positions from the flange axis, flange face to cup face (free and gripped). Zones identified. Balloons and BOM with crib number, description, quantity, material. Vacuum schematic, or a sheet of its own. Screw torques. Tool mass, center of gravity from the flange, and inertia. |
| Detail, one per made part | Every feature located and toleranced from the flange axis. Material, finish, thread callouts. Enough to machine the part with no other document. Rail cut lengths may be in the BOM.                                                                                                                                               |
| Cup overlay               | Every part number, with active and idle cups, flange axis position from the racking edge and C/L, part center of gravity, smallest cup to edge or cutout distance.                                                                                                                                                                 |

**6.2** Tool numbers come from Manufacturing Engineering. Sheets are numbered within the tool number.

#### 7 Calculation sheet

**7.1** One workbook per tool, with formulas live. It covers, for every part number: required and available holding force in both positions, actual S, leveler side load, combined mass, moment and inertia on J4/J5 and on J6, each against its limit.

**7.2** It also covers zone volume, evacuation time, air use and the tool mass roll-up, item by item from the BOM. Robot load data for the tool alone and for tool plus heaviest part are stated in kg, mm and kg·m².

#### 8 Revisions

| **Rev** | **Date**   | **Change**                                                                                 |
|---------|------------|--------------------------------------------------------------------------------------------|
| 4       | 05/08/2023 | D size border. Calculation sheet required.                                                 |
| 5       | 09/16/2024 | Clause 3.5 added after TT-3072 drop in Plant 2. Silicone banned.                           |
| 6       | 11/17/2025 | Moment figured with (g + a). Overlay sheet required for tools that run more than one part. |

## ET-STD-011\_component\_dims\_revD.pdf

[Open the file](inputs/ET-STD-011_component_dims_revD.pdf) · PDF, 35 KB

```
ET-STD-011   EOAT CRIB COMPONENTS - LETTER DIMENSIONS
Read with the EOAT crib list. Dimensions in mm. Not to scale between figures.
40 SERIES
RAIL (END)
C
A
H
B
T
D OD (loaded)
VACUUM PORT, SIDE OF HEAD
PANEL FACE
FIG. 1  LEVELER, BRACKET AND CUP, FREE LENGTH
A is measured from the cup side of the bracket plate to the cup seat, spring extended. Pressing the tool down by s shortens A by s
and raises the leveler head: B becomes B + s. s must not exceed stroke S.
H is the free cup height. Under vacuum the cup shortens by Z (crib list, 'Cup stroke Z').
Clamped in the bracket hole by two thin nuts, one each side (included).
RAIL
C
c/c
W
20
27
FIG. 2  LB-40 BRACKET, PLAN (LB-40B SHOWN)
2x Ø9 for M8. Reversible: hole may be set to either side of the rail.
40
8.2
3
14
FIG. 3  XR-40L RAIL SECTION
Core bore Ø6.8, tap M8 x 20 if end bolted. T-nut TN-8-M8 is 6 thick below the 3 lip.
TOP
L
W
VALVES
P  AIR
V  VAC
EXHAUST IN BASE
H
M
50
FIG. 4  VE COMPACT EJECTOR. M IS THE MOUNTING c/c IN THE CRIB LIST
Mounting holes pass through W. Center of mass may be taken at mid L, mid W, H/2.
M
L
FIG. 5  DM-4 DISTRIBUTOR
G3/8 inlet on the end face. G1/4 outlets on one face.
BAIRD CREEK CONTRACT FURNITURE, INC.
EOAT CRIB COMPONENTS, LETTER DIMENSIONS
DWG  ET-STD-011      REV  D      SHEET 1 OF 1
DRAWN  L. HOLLIS  08/14/25      APPR  A. CUNNINGHAM  08/19/25
```

## TT-FAM-014\_revC.dxf

[Open the file](inputs/TT-FAM-014_revC.dxf) · CAD drawing (DXF), 150 KB

```
Drawing with 183 objects on the layers 0, Defpoints, BORDER, TITLE, OUTLINE, CUTOUT, CENTER, DIM, TEXT, HIDDEN
Text in the drawing:
TT-2026-S
STUDENT DESK TOP 20 x 26
RACKING EDGE
R50 TYP (4)
TT-2436-G
TRAINING TOP 24 x 36, 1 GROMMET
RACKING EDGE
R25 TYP (4)
Ø60 THRU
TT-2460-G
TRAINING TOP 24 x 60, 2 GROMMETS
RACKING EDGE
R25 TYP (4)
2X Ø60 THRU
TT-2460-P
TRAINING TOP 24 x 60, POWER CUTOUT
RACKING EDGE
R25 TYP (4)
POWER CUTOUT
TT-3072-P
CONFERENCE TOP 30 x 72, POWER CUTOUT, 2 GROMMETS
RACKING EDGE
R25 TYP (4)
2X Ø60 THRU
POWER CUTOUT
TT-3060-TZ
TRAPEZOID TOP 60 / 30 x 26
RACKING EDGE
R25 TYP (4)
SIDES 60° TO
RACKING EDGE (REF)
PART NO.
DESCRIPTION
L (X)
D (Y)
THK
FACE CONST.
WT NOM kg
WT MAX kg
TT-2026-S
STUDENT DESK TOP 20 x 26
660
508
20.7
B
5.4
5.6
TT-2436-G
TRAINING TOP 24 x 36, 1 GROMMET
914
610
30.3
A
12.7
13.3
TT-2460-G
TRAINING TOP 24 x 60, 2 GROMMETS
1524
610
30.3
A
21.2
22.1
TT-2460-P
TRAINING TOP 24 x 60, POWER CUTOUT
1524
610
30.3
A
20.6
21.4
TT-3072-P
CONFERENCE TOP 30 x 72, POWER CUTOUT, 2 GROMMETS
1829
762
30.3
A
31.1
32.4
TT-3060-TZ
TRAPEZOID TOP 60 / 30 x 26
1524
660
30.3
A
17.3
18.1
NOTES
1. VIEWS SHOW THE DECORATIVE FACE (GOOD FACE UP, AS CONVEYED). PARTS ARE SYMMETRICAL ABOUT THE VERTICAL CENTERLINE.
2. CONSTRUCTION A: 28.6 PARTICLEBOARD CORE, 720 kg/m³, HPL 1.2 FACE, 0.5 BACKER.  B: 19.0 CORE, SAME FACE AND BACKER.
3. FACE: HPL, SUEDE FINISH, DRY, NO PROTECTIVE FILM. FLATNESS 1.5 OVER ANY 600.
4. WT MAX = NOMINAL + 4 % CORE DENSITY AND MOISTURE ALLOWANCE, ROUNDED UP.
5. EDGE: 2 mm ABS BAND ALL AROUND EXCEPT CUTOUTS. OUTLINE DIMENSIONS ARE OVER THE BAND.
6. CUTOUTS AND GROMMET HOLES ARE THROUGH. GROMMETS AND POWER UNITS ARE FITTED AFTER RACKING.
7. TOLERANCES: OUTLINE ±0.8, CUTOUT SIZE AND LOCATION ±0.8.
```

## TT-FAM-014\_revC.pdf

[Open the file](inputs/TT-FAM-014_revC.pdf) · PDF, 419 KB

1 drawn or scanned page (419 KB).
