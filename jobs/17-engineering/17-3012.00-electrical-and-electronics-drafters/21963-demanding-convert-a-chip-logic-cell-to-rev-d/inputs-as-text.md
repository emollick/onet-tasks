# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-CR2-LIB-210\_revD\_schematics.pdf

[Open the file](inputs/BI-CR2-LIB-210_revD_schematics.pdf) · PDF, 15 KB

```
--- page 1 of 6 ---
BROOKLAND INSTITUTE FOR SPACE INSTRUMENTS
CELL SCHEMATICS: NOTES, INDEX
CRANE-2  ROWCTL
DWG  BI-CR2-LIB-210
REV  D   2026-11-04
SHEET 1 OF 6
ENG  J. CHAVEZ     CHK  M. OLSON     All sizes W/L in microns, drawn. See notes on sheet 1.
CRANE-2 ROW CONTROL CELLS, TRANSISTOR SCHEMATICS
NOTES
1.  Sizes are W/L in microns as drawn. W is the total width of the device. Layout may split a device into parallel gate fingers.
2.  Minimum gate length is 0.6. Where no other length is shown the device is 0.6 long.
3.  All P bodies to VDD, all N bodies to GND. Body connections are not drawn.
4.  Series devices are to be laid out in the order drawn, unless the sheet says otherwise.
5.  Source and drain are interchangeable. Device numbers are for this drawing only and do not appear in the layout database.
6.  Nets with the same name on a sheet are connected.
7.  Sheet 5: sizes marked LAYOUT are to be set by layout per ECN-2231.
INDEX
REVISIONS
2
INVX4
inverter, 4x
3
NAND2X1
2-input NAND
4
NOR2X1
2-input NOR
5
AOI221X1
2-2-1 AND-OR-INVERT
6
LATQX1
transparent latch
B
2025-02-11
Prototype issue, CRANE-1.
C
2025-06-24
Released to layout for CRANE-2. Keeper sizes set on sheet 6.
D
2026-11-04
ECN-2231: sheet 5 was AOI22X1, now AOI221X1. Sheets 2, 3, 4 and 6 not changed.
FUNCTION
INVX4
Y = NOT A
NAND2X1
Y = NOT (A AND B)
NOR2X1
Y = NOT (A OR B)
AOI221X1
Y = NOT ((A AND B) OR (C AND D) OR E)
LATQX1
Q follows D while CK is high, holds while CK is low

--- page 2 of 6 ---
BROOKLAND INSTITUTE FOR SPACE INSTRUMENTS
INVX4
CRANE-2  ROWCTL
DWG  BI-CR2-LIB-210
REV  D   2026-11-04
SHEET 2 OF 6
ENG  J. CHAVEZ     CHK  M. OLSON     All sizes W/L in microns, drawn. See notes on sheet 1.
MP1
13.2/0.6
MN1
6.0/0.6
VDD
GND
A
Y

--- page 3 of 6 ---
BROOKLAND INSTITUTE FOR SPACE INSTRUMENTS
NAND2X1
CRANE-2  ROWCTL
DWG  BI-CR2-LIB-210
REV  D   2026-11-04
SHEET 3 OF 6
ENG  J. CHAVEZ     CHK  M. OLSON     All sizes W/L in microns, drawn. See notes on sheet 1.
MP1
4.2/0.6
MP2
4.2/0.6
VDD
MN1
3.6/0.6
MN2
3.6/0.6
GND
Y
A
B
B

--- page 4 of 6 ---
BROOKLAND INSTITUTE FOR SPACE INSTRUMENTS
NOR2X1
CRANE-2  ROWCTL
DWG  BI-CR2-LIB-210
REV  D   2026-11-04
SHEET 4 OF 6
ENG  J. CHAVEZ     CHK  M. OLSON     All sizes W/L in microns, drawn. See notes on sheet 1.
MP1
7.2/0.6
MP2
7.2/0.6
VDD
MN1
1.8/0.6
MN2
1.8/0.6
Y
GND
A
B
B

--- page 5 of 6 ---
BROOKLAND INSTITUTE FOR SPACE INSTRUMENTS
AOI221X1
CRANE-2  ROWCTL
DWG  BI-CR2-LIB-210
REV  D   2026-11-04
SHEET 5 OF 6
ENG  J. CHAVEZ     CHK  M. OLSON     All sizes W/L in microns, drawn. See notes on sheet 1.
VDD
MP1
LAYOUT/0.6
MP2
LAYOUT/0.6
A
B
MP3
LAYOUT/0.6
MP4
LAYOUT/0.6
C
D
MP5
LAYOUT/0.6
E
Y
MN1
3.6/0.6
MN2
3.6/0.6
A
B
MN4
3.6/0.6
MN3
3.6/0.6
D
C
MN5
LAYOUT/0.6
E
GND
Sheet notes
a.  Replaces AOI22X1 (Rev C).
b.  Sizes marked LAYOUT per ECN-2231 item 2.
c.  The order of the three P groups between VDD and Y
     is layout's choice. Drawn order is for the page only.

--- page 6 of 6 ---
BROOKLAND INSTITUTE FOR SPACE INSTRUMENTS
LATQX1
CRANE-2  ROWCTL
DWG  BI-CR2-LIB-210
REV  D   2026-11-04
SHEET 6 OF 6
ENG  J. CHAVEZ     CHK  M. OLSON     All sizes W/L in microns, drawn. See notes on sheet 1.
MP1
3.6/0.6
MN1
1.8/0.6
VDD
GND
CK
CKB
CKB
MP2
3.6/0.6
CK
MN2
2.4/0.6
D
X
MP3
6.6/0.6
MN3
3.0/0.6
VDD
GND
QB
MP4
6.6/0.6
MN4
3.0/0.6
VDD
GND
Q
MP5
1.5/2.4
MN5
1.5/2.4
VDD
GND
keeper
```

## BI-CR2-PDK-014\_iss7\_layout\_rules.pdf

[Open the file](inputs/BI-CR2-PDK-014_iss7_layout_rules.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
BI-CR2-PDK-014  Issue 7  2026-02-19   Brookland Institute for Space Instruments, Microelectronics Group
Page 1
B05 layout rules and process data, digital cells
BI-CR2-PDK-014, Issue 7, 19 February 2026. Keeper: Astrid Carter. Applies to the 0.5 micron, three metal process used for
CRANE-1 and CRANE-2, digital supply 3.3 V.
1. Units and grid
The layout database is in lambda. One lambda is 0.30 micron, and one DXF drawing unit is one lambda. Schematics are in
microns. The drawing grid is 0.5 lambda (0.15 micron). Every edge must sit on it.
2. Layers
DXF layer
What it is
Notes
NWELL
N well
P devices sit inside it
ACTIVE
Active area
A gate is wherever POLY crosses ACTIVE
POLY
Gate polysilicon
NSEL
N+ select
N source and drain, and well ties
PSEL
P+ select
P source and drain, and substrate ties
CONT
Contact
POLY or ACTIVE up to MET1
MET1
Metal 1
VIA1
Via
MET1 to MET2
MET2
Metal 2
Chip wiring, see 5.3
PRBND
Cell boundary
Placement outline, not a mask
PINTXT
Pin names
Text only, at the pin centre
3. Design rules (lambda)
Rule
Description
Value
NW.1
NWELL width
12
NW.2
NWELL to NWELL spacing
18
NW.3
NWELL overlap of P source/drain active
6
NW.4
NWELL to N source/drain active outside the well
6
NW.5
NWELL overlap of well tie active
3
NW.6
NWELL to substrate tie active
3
AC.1
ACTIVE width
3
AC.2
ACTIVE to ACTIVE spacing, same select type
3
AC.3
ACTIVE to ACTIVE spacing, opposite select types
4
PO.1
POLY width
2
PO.2
POLY to POLY spacing
3
PO.3
Gate extension of POLY past ACTIVE
2
PO.4
ACTIVE extension past POLY gate
3
PO.5
Field POLY to unrelated ACTIVE
1
SE.1
Select overlap of ACTIVE
2
SE.2
NSEL and PSEL may touch but may not overlap
CT.1
CONT size, exact
2 x 2
CT.2
CONT to CONT spacing
3
CT.3
POLY overlap of CONT
1.5
CT.4
ACTIVE overlap of CONT
1.5
CT.5
CONT on ACTIVE to POLY gate
2
CT.6
CONT on POLY to ACTIVE
2
M1.1
MET1 width
3
M1.2
MET1 to MET1 spacing
3

--- page 2 of 2 ---
BI-CR2-PDK-014  Issue 7  2026-02-19   Brookland Institute for Space Instruments, Microelectronics Group
Page 2
Rule
Description
Value
M1.3
MET1 overlap of CONT or VIA1
1
V1.1
VIA1 size, exact. VIA1 may sit directly on CONT
2 x 2
M2.1
MET2 width
3
M2.2
MET2 to MET2 spacing
3
M2.3
MET2 overlap of VIA1
1
CT.4
CT.5
PO.2
PO.3
PO.4
M1.3
Figure 1. Two gates sharing a contacted
source/drain. Contacted gate pitch is 8.
4. Process data
Item
N
P
Unit
Switch resistance per square, gate fully on, 3.3 V
11.5
27.0
kilohm
Width loss, each active edge that crosses the gate
0.15
0.15
micron
Length loss, each gate edge
0.05
0.05
micron
Gate capacitance
2.5
2.5
fF per sq. micron
Source/drain sheet resistance
80
105
ohm per square
Contact resistance, each
60
110
ohm
Switch resistance of one device is the per-square value times electrical L over electrical W. Electrical size is drawn size less
the edge losses. For device sizing, use switch resistance only and ignore contacts and source/drain sheet.
5. Cell library conventions
5.1 Cell height is 64. Supply rails are MET1, 8 wide, centred on the bottom edge (GND) and top edge (VDD) of PRBND.
5.2 Cell width is a multiple of 8. MET2 tracks run vertically at multiples of 8 from the left edge of PRBND.
5.3 Cells use MET1 and the layers below it. MET2 belongs to chip wiring. Chip wiring drops onto a pin with one VIA1 at the
pin centre.
5.4 A pin is a piece of MET1 at least 4 x 4 centred on a track at y = 24.5, with its name on PINTXT.
5.5 NWELL runs from y = 24.5 to y = 69.5. NWELL and both selects are drawn 4.5 past PRBND at each side.
5.6 Every cell, filler included, carries the same substrate tie strip under the GND rail and well tie strip under the VDD rail, 5
tall, with contacts every 8 starting at x = 4. They are shared with the next row and are not to be cut or moved.
5.7 Cells are placed edge to edge. Alternate rows are flipped top to bottom and share rails. Cells may also be flipped left to
right.
5.8 FILL1, FILL2, FILL3 and FILL4 are one, two, three and four tracks wide. Gaps in a row are not allowed.
5.9 DXF exchange: one block per cell, named for the cell, block origin at the lower left corner of PRBND, every shape a
closed rectangle. Overlapping shapes on a layer merge.
```

## ECN-2231.docx

[Open the file](inputs/ECN-2231.docx) · Word document, 37 KB

#### Engineering change notice ECN-2231

| Project   | CRANE-2 readout chip | Block     | ROWCTL (64 channels)                |
|-----------|----------------------|-----------|-------------------------------------|
| Raised by | Jennifer Chavez      | Date      | 4 November 2026, updated 6 November |
| Approved  | Mary Olson           | Drawing   | BI-CR2-LIB-210 Rev D                |
| Action    | Layout (A. Carter)   | Needed by | Mask data freeze, 20 November 2026  |

##### Change

Replace cell AOI22X1 with a new cell AOI221X1 at every place it is used in ROWCTL. The new cell has a fifth input, E.

Was: Y = NOT ((A AND B) OR (C AND D))  
Now: Y = NOT ((A AND B) OR (C AND D) OR E)

##### Reason

The detector team wants to take pedestal frames with every channel read out, whatever the row selects are doing. Billy Howell showed on CRANE-1 that stepping the selects to get the same effect couples into the front end. With E high the row driver stays on. E comes from the FULLRD bit of the configuration register. The bit is loaded once, before a run starts, and stays put until the next run. A to D switch on every row and set the row time.

##### Requirements

1.  Output drive. Through the worst path, the switch resistance from Y to VDD, and from Y to GND, must be no higher than in AOI22X1 as it now stands in the layout database. Use the method in BI-CR2-PDK-014 section 4. We have no slack in the row time to give away.

2.  Sizes. MN1 to MN4 stay at 3.6/0.6. All P widths, and the width of MN5, are layout's to set so that item 1 is met. All gates 0.6 long.

3.  Pins A, B, C, D and Y stay exactly where they are. The wiring to them is finished.

4.  Pin E is new. It goes on a MET2 track, at the usual pin height, and at the same place in the cell everywhere. Dmitri Butler will wire it.

5.  One cell design is preferred. If a placement needs something different, say which one and why.

##### Cells not changed by this notice

INVX4, NAND2X1, NOR2X1, LATQX1. Schematics are as released at Rev C. These go to mask in the same database, so layout is to confirm they agree with the drawing before the freeze.

## crane2\_stdlib\_revC.dxf

[Open the file](inputs/crane2_stdlib_revC.dxf) · CAD drawing (DXF), 81 KB

```
Drawing with 19 objects on the layers 0, Defpoints, NWELL, ACTIVE, POLY, NSEL, PSEL, CONT, MET1, MET2, VIA1, PRBND, PINTXT, NOTES
Text in the drawing:
INVX4
NAND2X1
NOR2X1
AOI22X1
LATQX1
FILL1
FILL2
FILL3
FILL4
CRANE-2 ROWCTL CELL LIBRARY  REV C
```

## dbutler\_rowctl\_handoff.eml

[Open the file](inputs/dbutler_rowctl_handoff.eml) · email, 1 KB

```
From: Dmitri Butler <dbutler@brooklandinstruments.org>
To: Astrid Carter <acarter@brooklandinstruments.org>
Cc: Jennifer Chavez <jchavez@brooklandinstruments.org>
Date: Tue, 10 Nov 2026 16:58:12 -0500
Subject: ROWCTL dumps for the AOI change

Astrid,

Two files from today's database:

  rowctl_placement.csv   every cell in the block, 16 rows, filler included
  rowctl_m2_wires.csv    every vertical metal 2 wire over the block

All in microns from the lower left corner of the block. A cell's x,y is the
lower left corner of its outline as placed, after any flip.

There is filler beside every AOI22 and you can have it. Use it up, swap it for
a narrower one, whatever you need. Everything that isn't filler has to stay
where it is, because the metal 2 is done and signed off and I am not opening
it again before the 20th.

For the new E pin I will bring one metal 2 wire straight down the track, over
the full height of the row, so that track has to be empty for the full height
at each place the cell is used.

When you're done, send the placement back with the same columns and I'll read
it straight in. New filler can be named XFN0001 and up. Keep the instance names
on everything else.

Dmitri
```

## rowctl\_m2\_wires.csv

[Open the file](inputs/rowctl_m2_wires.csv) · CSV table, 32 KB

| # block ROWCTL  chip CRANE-2  MET2 vertical wires  2026-11-10 16:44  dbutler  FROZEN |   |   |   |
|---|---|---|---|
| # x\_um = wire centre line | wire width 1.20 um |   |   |
| net | x\_um | y\_from\_um | y\_to\_um |
| lq&lt;00&gt; | 2.40 | 6.75 | 10.95 |
| lq&lt;04&gt; | 2.40 | 27.45 | 31.65 |
| lq&lt;08&gt; | 2.40 | 45.15 | 48.75 |
| lq&lt;12&gt; | 2.40 | 64.65 | 70.05 |
| lq&lt;16&gt; | 2.40 | 83.55 | 87.15 |
| lq&lt;20&gt; | 2.40 | 107.25 | 112.65 |
| lq&lt;24&gt; | 2.40 | 121.95 | 127.95 |
| lq&lt;28&gt; | 2.40 | 142.65 | 146.85 |
| lq&lt;32&gt; | 2.40 | 160.35 | 162.75 |
| lq&lt;36&gt; | 2.40 | 182.85 | 185.25 |
| lq&lt;40&gt; | 2.40 | 195.75 | 199.95 |
| lq&lt;44&gt; | 2.40 | 219.45 | 223.65 |
| lq&lt;48&gt; | 2.40 | 237.15 | 243.15 |
| lq&lt;52&gt; | 2.40 | 260.85 | 266.85 |
| lq&lt;56&gt; | 2.40 | 270.75 | 276.75 |
| lq&lt;60&gt; | 2.40 | 299.25 | 305.25 |
| selA | 4.80 | 4.35 | 7.95 |
| selA | 4.80 | 25.65 | 31.65 |
| selA | 4.80 | 43.95 | 46.35 |
| selA | 4.80 | 68.85 | 72.45 |
| selA | 4.80 | 80.55 | 84.75 |
| selA | 4.80 | 104.85 | 108.45 |
| selA | 4.80 | 120.75 | 123.15 |
| selA | 4.80 | 145.65 | 151.05 |
| selA | 4.80 | 160.35 | 165.75 |
| selA | 4.80 | 181.65 | 185.25 |
| selA | 4.80 | 198.75 | 204.75 |
| selA | 4.80 | 218.25 | 223.65 |
| selA | 4.80 | 237.15 | 241.35 |
| selA | 4.80 | 256.65 | 262.05 |
| selA | 4.80 | 271.35 | 276.75 |
| selA | 4.80 | 298.05 | 300.45 |
| cal&lt;00&gt; | 7.20 | 6.75 | 10.95 |
| cal&lt;04&gt; | 7.20 | 30.45 | 32.85 |
| cal&lt;08&gt; | 7.20 | 42.15 | 46.35 |
| cal&lt;12&gt; | 7.20 | 65.85 | 70.05 |
| cal&lt;16&gt; | 7.20 | 83.55 | 87.15 |
| cal&lt;20&gt; | 7.20 | 107.25 | 113.25 |
| cal&lt;24&gt; | 7.20 | 121.95 | 127.35 |
| cal&lt;28&gt; | 7.20 | 145.65 | 149.25 |
| cal&lt;32&gt; | 7.20 | 157.95 | 161.55 |
| cal&lt;36&gt; | 7.20 | 179.85 | 185.25 |
| cal&lt;40&gt; | 7.20 | 198.75 | 202.35 |
| cal&lt;44&gt; | 7.20 | 222.45 | 226.05 |
| cal&lt;48&gt; | 7.20 | 237.15 | 239.55 |
| cal&lt;52&gt; | 7.20 | 259.65 | 262.05 |
| cal&lt;56&gt; | 7.20 | 273.15 | 276.75 |
| cal&lt;60&gt; | 7.20 | 296.25 | 300.45 |
| selB | 9.60 | 6.75 | 12.15 |
| selB | 9.60 | 27.45 | 31.65 |
| selB | 9.60 | 40.95 | 46.35 |
| selB | 9.60 | 64.65 | 70.05 |
| selB | 9.60 | 83.55 | 88.95 |
| selB | 9.60 | 103.05 | 108.45 |
| selB | 9.60 | 121.95 | 127.95 |
| selB | 9.60 | 145.65 | 149.85 |
| selB | 9.60 | 160.35 | 166.35 |

… (1,061 more rows in the original file)

## rowctl\_placement.csv

[Open the file](inputs/rowctl_placement.csv) · CSV table, 18 KB

| # block ROWCTL  chip CRANE-2  placement dump  2026-11-10 16:42  dbutler |   |   |   |   |   |
|---|---|---|---|---|---|
| # x\_um | y\_um = lower left corner of placed PRBND   orient: R0 | MX = flipped top to bottom | MY = flipped left to right | R180 = both |   |
| inst | cell | x\_um | y\_um | orient | row |
| XCH00\_SEL | AOI22X1 | 0.00 | 0.00 | R0 | 0 |
| XF0000 | FILL1 | 14.40 | 0.00 | R0 | 0 |
| XF0001 | FILL3 | 16.80 | 0.00 | R0 | 0 |
| XCH00\_GATE | NAND2X1 | 24.00 | 0.00 | R0 | 0 |
| XCH00\_INH | NOR2X1 | 33.60 | 0.00 | R0 | 0 |
| XCH00\_LAT | LATQX1 | 43.20 | 0.00 | R0 | 0 |
| XCH00\_DRV | INVX4 | 72.00 | 0.00 | R0 | 0 |
| XF0002 | FILL1 | 81.60 | 0.00 | R0 | 0 |
| XCH01\_SEL | AOI22X1 | 84.00 | 0.00 | R0 | 0 |
| XF0003 | FILL3 | 98.40 | 0.00 | R0 | 0 |
| XCH01\_GATE | NAND2X1 | 105.60 | 0.00 | R0 | 0 |
| XCH01\_INH | NOR2X1 | 115.20 | 0.00 | R0 | 0 |
| XCH01\_LAT | LATQX1 | 124.80 | 0.00 | R0 | 0 |
| XCH01\_DRV | INVX4 | 153.60 | 0.00 | R0 | 0 |
| XF0004 | FILL2 | 163.20 | 0.00 | R0 | 0 |
| XF0005 | FILL4 | 168.00 | 0.00 | R0 | 0 |
| XF0006 | FILL2 | 177.60 | 0.00 | MY | 0 |
| XCH02\_DRV | INVX4 | 182.40 | 0.00 | MY | 0 |
| XCH02\_LAT | LATQX1 | 192.00 | 0.00 | MY | 0 |
| XCH02\_INH | NOR2X1 | 220.80 | 0.00 | MY | 0 |
| XCH02\_GATE | NAND2X1 | 230.40 | 0.00 | MY | 0 |
| XF0007 | FILL3 | 240.00 | 0.00 | MY | 0 |
| XF0008 | FILL1 | 247.20 | 0.00 | MY | 0 |
| XCH02\_SEL | AOI22X1 | 249.60 | 0.00 | MY | 0 |
| XF0009 | FILL2 | 264.00 | 0.00 | MY | 0 |
| XCH03\_DRV | INVX4 | 268.80 | 0.00 | MY | 0 |
| XCH03\_LAT | LATQX1 | 278.40 | 0.00 | MY | 0 |
| XCH03\_INH | NOR2X1 | 307.20 | 0.00 | MY | 0 |
| XCH03\_GATE | NAND2X1 | 316.80 | 0.00 | MY | 0 |
| XF0010 | FILL3 | 326.40 | 0.00 | MY | 0 |
| XF0011 | FILL1 | 333.60 | 0.00 | MY | 0 |
| XCH03\_SEL | AOI22X1 | 336.00 | 0.00 | MY | 0 |
| XCH04\_SEL | AOI22X1 | 0.00 | 19.20 | MX | 1 |
| XF0012 | FILL3 | 14.40 | 19.20 | MX | 1 |
| XCH04\_GATE | NAND2X1 | 21.60 | 19.20 | MX | 1 |
| XCH04\_INH | NOR2X1 | 31.20 | 19.20 | MX | 1 |
| XCH04\_LAT | LATQX1 | 40.80 | 19.20 | MX | 1 |
| XCH04\_DRV | INVX4 | 69.60 | 19.20 | MX | 1 |
| XF0013 | FILL1 | 79.20 | 19.20 | MX | 1 |
| XCH05\_SEL | AOI22X1 | 81.60 | 19.20 | MX | 1 |
| XF0014 | FILL4 | 96.00 | 19.20 | MX | 1 |
| XCH05\_GATE | NAND2X1 | 105.60 | 19.20 | MX | 1 |
| XCH05\_INH | NOR2X1 | 115.20 | 19.20 | MX | 1 |
| XCH05\_LAT | LATQX1 | 124.80 | 19.20 | MX | 1 |
| XCH05\_DRV | INVX4 | 153.60 | 19.20 | MX | 1 |
| XF0015 | FILL1 | 163.20 | 19.20 | MX | 1 |
| XF0016 | FILL4 | 165.60 | 19.20 | MX | 1 |
| XF0017 | FILL4 | 175.20 | 19.20 | MX | 1 |
| XF0018 | FILL2 | 184.80 | 19.20 | R180 | 1 |
| XCH06\_DRV | INVX4 | 189.60 | 19.20 | R180 | 1 |
| XCH06\_LAT | LATQX1 | 199.20 | 19.20 | R180 | 1 |
| XCH06\_INH | NOR2X1 | 228.00 | 19.20 | R180 | 1 |
| XCH06\_GATE | NAND2X1 | 237.60 | 19.20 | R180 | 1 |
| XF0019 | FILL2 | 247.20 | 19.20 | R180 | 1 |
| XF0020 | FILL1 | 252.00 | 19.20 | R180 | 1 |
| XCH06\_SEL | AOI22X1 | 254.40 | 19.20 | R180 | 1 |
| XF0021 | FILL1 | 268.80 | 19.20 | R180 | 1 |

… (454 more rows in the original file)
