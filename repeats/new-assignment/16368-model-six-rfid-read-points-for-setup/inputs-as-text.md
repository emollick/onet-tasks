# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 36th\_St\_read\_point\_survey.xlsx

[Open the file](inputs/36th_St_read_point_survey.xlsx) · Excel workbook, 11 KB

**Sheet: Read points**

| 36th Street Depot: read point survey |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Surveyed 3-4 Feb 2026, R. Cole. Dimensions in inches unless noted. See drawing BRP-36-RF01 for the axes. |   |   |   |   |   |   |   |   |   |   |
| Read point | Location | Reader and where it mounts | Power at reader location | How the load moves | Load speed, ft/min | Time in front of antennas, s (stationary loads) | Tags in field per load | Antenna face to nominal tag plane, in | Antennas | Notes |
| RP-1 | Dock Door 1 | R1, north stand | PoE+ (802.3at) | Forklift | 264 | n/a | 98 | 36 | 4 | 2 pallets stacked, 48 totes each. Posted limit 3 mph. Loads run up to 12 in off center. |
| RP-2 | Dock Door 2 | R2, north stand | PoE+ (802.3at) | Forklift | 264 | n/a | 98 | 36 | 4 | Same stands and loads as Door 1. |
| RP-3 | Dock Door 3 | R3, IT closet wall | PoE (802.3af) | Forklift | 264 | n/a | 98 | 36 | 4 | Same stands and loads as Door 1. No room for an enclosure on the stand, so the reader goes in the IT closet. That switch is af only. |
| RP-4 | Wash Line Exit | R4, conveyor leg | PoE (802.3af) | Conveyor | 60 | n/a | 12 | 32 | 2 | One stack of 12 totes at a time, still wet. Stainless splash wall between this lane and soiled infeed. |
| RP-5 | Stretch Wrapper | R5, wrapper mast | PoE+ (802.3at) | Turntable | n/a | 28 | 49 | n/a | 2 | One pallet, 48 totes. 28 s is the wrap cycle with the table turning, from the PLC timer. |
| RP-6 | Rack Repair Cage Door | R6, cage header | PoE (802.3af) | Hand cart | 176 | n/a | 6 | 30 | 2 | 3 racks on a cart, 2 tags each. Walking pace, 2 mph. Mesh fence both sides of the door. |

**Sheet: Antennas**

| Antenna positions and cable routes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| X is across the load path, Y along it, Z height above floor, all to the center of the antenna face. Each read point has its own origin. |   |   |   |   |   |   |
| Read point | Reader port | X, in | Y, in | Z, in | Antenna faces | Cable run, ft (routed, with service loop) |
| RP-1 | 1 | 0 | 0 | 28 | Horizontal, +X | 14 |
| RP-1 | 2 | 0 | 0 | 70 | Horizontal, +X | 11 |
| RP-1 | 3 | 120 | 0 | 28 | Horizontal, -X | 42 |
| RP-1 | 4 | 120 | 0 | 70 | Horizontal, -X | 38 |
| RP-2 | 1 | 0 | 0 | 28 | Horizontal, +X | 14 |
| RP-2 | 2 | 0 | 0 | 70 | Horizontal, +X | 11 |
| RP-2 | 3 | 120 | 0 | 28 | Horizontal, -X | 42 |
| RP-2 | 4 | 120 | 0 | 70 | Horizontal, -X | 38 |
| RP-3 | 1 | 0 | 0 | 28 | Horizontal, +X | 50 |
| RP-3 | 2 | 0 | 0 | 70 | Horizontal, +X | 46 |
| RP-3 | 3 | 120 | 0 | 28 | Horizontal, -X | 72 |
| RP-3 | 4 | 120 | 0 | 70 | Horizontal, -X | 68 |
| RP-4 | 1 | 0 | 0 | 44 | Horizontal, +X | 9 |
| RP-4 | 2 | 32 | 0 | 102 | Straight down | 16 |
| RP-5 | 1 | 0 | 0 | 30 | Horizontal, +X | 12 |
| RP-5 | 2 | 0 | 0 | 66 | Horizontal, +X | 15 |
| RP-6 | 1 | 0 | 0 | 40 | Horizontal, +X | 8 |
| RP-6 | 2 | 72 | 0 | 40 | Horizontal, -X | 14 |

**Sheet: Tag positions**

| Tag positions that must read |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Worst-case positions for each load, with the load drifted to the far side where that applies. |   |   |   |   |   |   |   |
| Read point | Position | Where on the load | X, in | Y, in | Z, in | Tag code (bench file) | Load loss on the path, dB each way |
| RP-1 | 1A | Left face, bottom tote | 48 | 0 | 10 | TL-D | 1 |
| RP-1 | 1B | Left face, top tote | 48 | 0 | 88 | TL-D | 1 |
| RP-1 | 1C | Right face, bottom tote | 72 | 0 | 10 | TL-D | 1 |
| RP-1 | 1D | Right face, top tote | 72 | 0 | 88 | TL-D | 1 |
| RP-1 | 1E | Center column, mid-height, tag facing in | 60 | 0 | 48 | TL-D | 5 |
| RP-1 | 1F | Pallet tag, center stringer | 60 | 0 | 4 | PL | 4 |
| RP-2 | 2A | Left face, bottom tote | 48 | 0 | 10 | TL-D | 1 |
| RP-2 | 2B | Left face, top tote | 48 | 0 | 88 | TL-D | 1 |
| RP-2 | 2C | Right face, bottom tote | 72 | 0 | 10 | TL-D | 1 |
| RP-2 | 2D | Right face, top tote | 72 | 0 | 88 | TL-D | 1 |
| RP-2 | 2E | Center column, mid-height, tag facing in | 60 | 0 | 48 | TL-D | 5 |
| RP-2 | 2F | Pallet tag, center stringer | 60 | 0 | 4 | PL | 4 |
| RP-3 | 3A | Left face, bottom tote | 48 | 0 | 10 | TL-D | 1 |
| RP-3 | 3B | Left face, top tote | 48 | 0 | 88 | TL-D | 1 |
| RP-3 | 3C | Right face, bottom tote | 72 | 0 | 10 | TL-D | 1 |
| RP-3 | 3D | Right face, top tote | 72 | 0 | 88 | TL-D | 1 |
| RP-3 | 3E | Center column, mid-height, tag facing in | 60 | 0 | 48 | TL-D | 5 |
| RP-3 | 3F | Pallet tag, center stringer | 60 | 0 | 4 | PL | 4 |
| RP-4 | 4A | Stack, near side, bottom tote | 24 | 0 | 34 | TL-W | 2 |
| RP-4 | 4B | Stack, near side, top tote | 24 | 0 | 56 | TL-W | 2 |
| RP-4 | 4C | Stack, far side, bottom tote | 40 | 0 | 34 | TL-W | 5 |
| RP-4 | 4D | Stack, far side, top tote | 40 | 0 | 56 | TL-W | 3 |
| RP-5 | 5A | Outer column, bottom tote | 42 | 0 | 20 | TL-D | 1 |
| RP-5 | 5B | Outer column, top tote | 42 | 0 | 90 | TL-D | 1 |
| RP-5 | 5C | Center column, mid-height, tag facing in | 66 | 0 | 48 | TL-D | 7 |
| RP-5 | 5D | Pallet tag, center stringer | 66 | 0 | 16 | PL | 4 |
| RP-6 | 6A | Rack post, left, low | 26 | 0 | 14 | RK | 0 |
| RP-6 | 6B | Rack post, right, low | 46 | 0 | 14 | RK | 0 |
| RP-6 | 6C | Rack post, right, high | 46 | 0 | 62 | RK | 0 |
| RP-6 | 6D | Rack post, cart center, behind rail | 36 | 0 | 38 | RK | 5 |

**Sheet: Stray tags**

| Tags that must not read |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Nearest tags that can sit still in range while the read point is live. Same axes as the read point. |   |   |   |   |   |   |   |
| Read point | Position | What it is | X, in | Y, in | Z, in | Tag code (bench file) | Fixed isolation on the path, dB (stands, walls, fence) |
| RP-1 | 1S1 | Load in Door 2 lane, near face | 204 | 0 | 48 | TL-D | 12 |
| RP-1 | 1S2 | Staged load, Lane A | -36 | 192 | 48 | TL-D | 0 |
| RP-2 | 2S1 | Load in Door 1 lane, near face | -84 | 0 | 48 | TL-D | 12 |
| RP-2 | 2S2 | Load in Door 3 lane, near face | 204 | 0 | 48 | TL-D | 12 |
| RP-3 | 3S1 | Load in Door 2 lane, near face | -84 | 0 | 48 | TL-D | 12 |
| RP-3 | 3S2 | Staged load, Lane C | 156 | 192 | 48 | TL-D | 0 |
| RP-4 | 4S1 | Soiled infeed lane, nearest stack | 132 | 0 | 44 | TL-D | 18 |
| RP-4 | 4S2 | Next stack, upstream on accumulation | 32 | 78 | 44 | TL-W | 0 |
| RP-5 | 5S1 | Wrapped load on outfeed | 66 | 168 | 48 | TL-D | 0 |
| RP-5 | 5S2 | Lane B staging, first load | 198 | 0 | 48 | TL-D | 10 |
| RP-6 | 6S1 | Scrap rack row along fence | 150 | 0 | 40 | RK | 9 |
| RP-6 | 6S2 | Racks waiting outside cage | 36 | 132 | 40 | RK | 3 |

## BRP-36-RF01\_read\_point\_layout.pdf

[Open the file](inputs/BRP-36-RF01_read_point_layout.pdf) · PDF, 53 KB

```
--- page 1 of 2 ---
BURLINGAME RETURNABLE PACKAGING: 36TH STREET DEPOT
DOCK DOORS 1-3: PLAN AND TYPICAL ELEVATION
DWG BRP-36-RF01  REV A
R. COLE  5 FEB 2026
SHEET 1 OF 2
Dimensions in inches. X across the load path, Y along it into the building, Z up from floor. Survey workbook has the coordinates.
−100
0
100
200
300
400
500
X, in
−50
0
50
100
150
200
250
Y, in
DOOR 1
LOAD
48 x 45
travel
P1 P2
P3 P4
DOOR 2
LOAD
48 x 45
travel
P1 P2
P3 P4
DOOR 3
LOAD
48 x 45
travel
P1 P2
P3 P4
STAGED
LANE A
1S2
STAGED
LANE C
3S2
168 door to door
168
120 face to face
192
36
36
PLAN: DOCK DOORS 1-3 (X shown from Door 1 origin)
−20
0
20
40
60
80
100
120
140
X, in
0
20
40
60
80
100
120
Z, in
nominal load, 2 pallets
120
36 nominal
28
70
12
ELEVATION: TYPICAL DOOR (looking into building)
P1
P2
P3
P4
1A
1B
1C
1D
1E
1F

--- page 2 of 2 ---
BURLINGAME RETURNABLE PACKAGING: 36TH STREET DEPOT
RP-4, RP-5, RP-6: ELEVATIONS
DWG BRP-36-RF01  REV A
R. COLE  5 FEB 2026
SHEET 2 OF 2
Dimensions in inches. X across the load path, Y along it into the building, Z up from floor. Survey workbook has the coordinates.
0
25
50
75
100
125
150
X, in
0
20
40
60
80
100
120
Z, in
conveyor
splash wall
soiled infeed
4S1
4S2: next stack, 78 upstream (Y = 78), X 32, Z 44
24
102
32 nominal
44
RP-4 WASH LINE EXIT (looking along travel)
P1
P2
4A
4B
4C
4D
0
50
100
150
200
X, in
0
20
40
60
80
100
Z, in
turntable
Lane B
5S2
5S1: wrapped load on outfeed, Y = 168, X 66, Z 48
66 to table center
132
30
66
RP-5 STRETCH WRAPPER (looking along outfeed)
P1
P2
5A
5B
5C
5D
0
25
50
75
100
125
150
X, in
0
20
40
60
80
100
Z, in
racks on cart
mesh fence line
scrap racks
6S1
6S2: racks waiting outside cage, Y = 132, X 36, Z 40
72
40
78
RP-6 RACK REPAIR CAGE DOOR (looking into cage)
P1
P2
6A
6B
6C
6D
LEGEND
Antenna and facing. P1-P4 is the reader port.
Tag position that must read. Number matches the survey.
Stray tag that must not read.
Load outline. Antenna panels are drawn 10 in square whatever the model.
```

## ENG-014\_RF\_model\_standard\_RevC.docx

[Open the file](inputs/ENG-014_RF_model_standard_RevC.docx) · Word document, 39 KB

#### 1. Scope

Applies to every fixed UHF read point we install, at our depots and at customer docks. No hardware is bought and no reader is set until the read point has been modeled to this standard.

#### 2. Path model

- Free-space path loss at 915 MHz over the straight line from antenna face to tag. Do not use it closer than 20 in.

- Our panels are circular and the parts list gives dBic. Use linear gain, dBic less 3 dB, for both the tag link and EIRP. Take no further polarization loss.

- Off-axis roll-off is 12 x (angle off boresight / beamwidth)^2 dB, with the full half-power beamwidth from the parts list. Cap it at 20 dB, which also covers the back of the panel.

- Cable loss is length times the parts list figure, plus 0.5 dB per run for connectors and jumper. It counts on the way out and on the way back.

- Load loss from the survey counts each way. Fixed isolation is used for stray tags.

- Tag figures come from our own bench sweep. Threshold is incident power on an isotropic basis, so tag antenna gain is already in it. Power radiated back by the tag is incident power less backscatter loss. Use only the 902-928 MHz points.

- For tags that must read, take the worst threshold and the worst backscatter loss across samples and band. For stray tags, take the most sensitive threshold.

#### 3. Margins and limits

| Check         | Requirement                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| Forward link  | Incident power at least 6 dB above tag threshold                                                 |
| Return link   | Signal at the reader port at least 6 dB above reader sensitivity in the chosen mode              |
| Coverage      | Both links met at every surveyed tag position by at least one antenna, the same antenna for both |
| Stray tags    | Incident power from every antenna at least 3 dB below the most sensitive threshold               |
| FCC 15.247    | Conducted power at the antenna terminal and EIRP each held 0.5 dB under the limit                |
| Reader supply | No port set above the maximum for the supply at that location                                    |
| Read time     | Time in the zone at least 1.5 times the inventory time                                           |

#### 4. Read time

- Read zone length is 2 x D x tan(beamwidth / 2), where D is antenna face to nominal tag plane. Time in the zone is that length over load speed. For stationary loads use the surveyed time.

- Inventory time is tags in field over the bench read rate for the mode, plus 0.05 s for each antenna on the reader.

#### 5. Settings

- Mode: the slowest mode that meets the read time. If none does, the combination fails.

- Power: the lowest that meets both links, with the same power at the antenna terminal on every port of a read point. Set each port to that power plus its own cable loss, rounded up to the next reader step. Check stray tags and FCC at the rounded settings.

- Session: S1 for moving loads, S2 for stationary loads.

- Starting Q: the smallest Q with 2^Q at or above the tags in field.

#### 6. Choosing antenna and cable

- One antenna model and one cable type per read point.

- Take the combination with the lowest material cost, antennas plus cable assemblies, that passes every check. Keep the results for the combinations that were passed over, with the checks they failed.

## ENG-021\_RFID\_parts\_list\_Rev7.pdf

[Open the file](inputs/ENG-021_RFID_parts_list_Rev7.pdf) · PDF, 4 KB

```
Approved RFID parts list
Burlingame Returnable Packaging  |  ENG-021 Rev 7, 19 January 2026  |  S. Robinson. Prices from Corvane quote
Q-26-0117, good through 31 March 2026, freight included.
1. Reader
Item
Corvane CR-4 fixed reader
Ports
4, monostatic, RP-TNC. Power set separately on each port.
Port power
10.00 to 31.50 dBm in 0.25 dB steps
Maximum port power by supply
PoE (802.3af): 30.00 dBm
PoE+ (802.3at): 31.50 dBm
Band
902 to 928 MHz, FCC Part 15.247, frequency hopping
Price
$1,480.00 each. Six already in stock for 36th Street.
2. Reader modes
Mode
Link
Bench read rate, tags/s
Reader sensitivity, dBm
1
FM0, 640 kHz BLF
430
-58
2
Miller 2, 320 kHz BLF
260
-65
3
Miller 4, 250 kHz BLF
130
-71
4
Miller 8, 250 kHz BLF
62
-76
Measured by B. Scott, November 2025, with 100 tote labels on one antenna. Sensitivity is at the reader port with the
transmitter on and typical dock reflections, so the reader hears less well than the Corvane data sheet says.
3. Antennas
Model
Type
Gain,
dBic
Beamwidth, az
and el
VSWR
max
Connector
Price
each
PA-9
Panel, 10 x 10 in, circular
9.0
68 deg
1.3:1
N female
$139.00
PN-12
Panel, narrow beam, 17 x 17 in,
circular
12.0
40 deg
1.3:1
N female
$285.00
PC-6
Compact panel, 5 x 5 in, circular
6.0
100 deg
1.5:1
RP-TNC
female
$88.00
Beamwidth is the full half-power width. All three are rated IP67 and can go in the wash area.
4. Antenna cable, made up to length
Type
Loss at 915 MHz, dB per
100 ft
Minimum bend radius,
installed
Cable, per ft
Ends and make-up, per
assembly
LMR-240
7.6
0.75 in
$1.15
$19.00
LMR-400
3.9
1.00 in
$1.95
$27.00
Corvane makes up assemblies to the foot. Order by read point, port and length so they arrive tagged. Lead time 8 working
days.
```

## tag\_bench\_sweep\_2026-01.csv

[Open the file](inputs/tag_bench_sweep_2026-01.csv) · CSV table, 55 KB

| test\_date | sample | tag\_code | mounting | freq\_mhz | threshold\_dbm | backscatter\_loss\_db |
|---|---|---|---|---|---|---|
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 860 | -17.0 | 8.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 862 | -16.6 | 7.7 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 864 | -16.7 | 7.8 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 866 | -16.7 | 7.6 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 868 | -17.1 | 7.6 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 870 | -17.2 | 7.5 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 872 | -17.4 | 7.3 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 874 | -17.6 | 7.4 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 876 | -17.7 | 7.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 878 | -17.6 | 7.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 880 | -18.1 | 7.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 882 | -17.9 | 6.9 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 884 | -17.9 | 7.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 886 | -17.9 | 7.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 888 | -17.9 | 7.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 890 | -17.6 | 7.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 892 | -17.8 | 7.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 894 | -17.7 | 7.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 896 | -17.6 | 7.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 898 | -17.7 | 7.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 900 | -17.9 | 7.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 902 | -17.7 | 7.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 904 | -17.8 | 7.5 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 906 | -17.8 | 7.5 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 908 | -17.8 | 7.3 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 910 | -18.0 | 7.4 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 912 | -18.1 | 7.5 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 914 | -17.8 | 7.5 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 916 | -17.7 | 7.3 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 918 | -17.6 | 7.3 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 920 | -17.4 | 7.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 922 | -17.2 | 7.3 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 924 | -16.9 | 7.3 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 926 | -16.9 | 7.4 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 928 | -17.0 | 7.5 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 930 | -16.7 | 7.4 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 932 | -16.9 | 7.6 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 934 | -16.9 | 7.7 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 936 | -16.9 | 7.6 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 938 | -16.8 | 7.9 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 940 | -17.2 | 8.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 942 | -16.9 | 7.9 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 944 | -16.6 | 8.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 946 | -16.9 | 8.4 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 948 | -16.6 | 8.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 950 | -16.4 | 8.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 952 | -16.2 | 8.0 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 954 | -16.1 | 8.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 956 | -15.9 | 8.1 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 958 | -15.8 | 8.2 |
| 2026-01-13 | TL-D-01 | TL-D | Tote label, HDPE tote, dry | 960 | -15.7 | 8.0 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 860 | -16.8 | 8.0 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 862 | -16.7 | 7.9 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 864 | -16.5 | 8.0 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 866 | -16.4 | 8.1 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 868 | -16.6 | 7.9 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 870 | -16.4 | 7.8 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 872 | -16.5 | 8.0 |
| 2026-01-13 | TL-D-02 | TL-D | Tote label, HDPE tote, dry | 874 | -16.5 | 7.7 |

… (706 more rows in the original file)
