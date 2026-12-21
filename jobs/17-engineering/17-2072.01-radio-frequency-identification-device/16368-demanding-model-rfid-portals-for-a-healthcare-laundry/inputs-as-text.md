# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-11\_Conditions\_for\_RFID\_model.pdf

[Open the file](inputs/CR-2026-11_Conditions_for_RFID_model.pdf) · PDF, 4 KB

```
CR-2026-11 issue 2
Page 1
Wildcat Hills Healthcare Linen Cooperative
Conditions for the RFID reading model
CR-2026-11, issue 2, 5 June 2026. D. Hamilton, Director of Operations
1. What each read point is for
Clean shipping. Each member hospital is billed for the pieces that leave on its carts. The count at the lane is the
invoice. Soiled receiving. The count of what comes back, by hospital and by cart, is how we find losses.
2. Performance
No.
Condition
2.1
At each read point at least 99.5% of the pieces on every cart are read. This is a condition on each cart, not an average over
carts. Report the mean, the 5th percentile cart and the share of carts that meet it.
2.2
No more than 1 piece per cart passage is credited to a lane it did not go through, including when a loaded cart is standing
in the other lane.
3. Design cart for shipping
Take it from our own lane log, not from a guess. The design cart has the 95th percentile piece count and the 95th
percentile speed of outbound tugged carts in the log, each taken separately. It travels in a train of two, both carts
alike, hitched as on the drawing. The normal hand-pushed cart has the median piece count and median speed of
outbound hand-pushed carts.
4. Soiled cart
Same truck, same load envelope, 220 pieces, standing still on the scale for 15 seconds. Our soiled linen comes
back at about the moisture of the damp samples your Mr. Ward used.
5. What stays as it is
No.
Condition
5.1
Tug speeds, two-cart trains, staging lines and dispatch windows. We load six routes in two windows and there is no slack in
either.
5.2
The tags. They are paid for and sewn in.
5.3
The network switches. Ports at both docks are 802.3af. There are 120 V outlets at both docks.
5.4
Total equipment spend for both read points together: $12,000 at quotation 26-0417 prices, before tax and installation. The
board will not be asked twice.
Other changes on our side may be proposed, with the reason and the gain.
6. The model
It must run on an ordinary office computer. All inputs in one place, with units and the source of each. Given the
same inputs it must return the same answers. My staff will change piece counts, speeds, antenna and reader
settings and run it again without calling you. Show how closely it reproduces the May trial before it is used for
anything else.
7. Where a condition cannot be met
Say so plainly, give the best figure that can be reached within section 5, and say what would meet the need instead.
I will not accept a line that reads "expected to comply".
```

## Dock\_and\_floor\_notes.docx

[Open the file](inputs/Dock_and_floor_notes.docx) · Word document, 37 KB

#### Dock and floor notes for Panhandle Scale

Put together by Rosa Munoz, floor lead, with Pedro Papadakis, maintenance. 4 June 2026. Diane asked us to write down how the linen actually moves.

##### Clean side

- Pieces come off the ironers and folders, get counted onto trucks by hospital order, and are stretch-wrapped. One hem tag per piece.

- Sheets, blankets, gowns, towels and underpads are tagged wherever the sewing contractor found room on the hem, so the tags end up all over.

- Pillowcases come off the small-piece folder in flat bundles of ten with the hems all the same way. The tag is always in the same hem corner. First shift puts the bundles on the truck just as they come. Second shift turns every other pillowcase end for end because they say the stack sits flatter.

- First shift packs nearly everything that ships. Second shift only fills short orders.

- Trucks for a route are brought up to the staging line and wait there, anything from one to ten minutes, until the driver calls for them. The tug hitches two and goes straight through the lane to the trailer. Single carts and late orders get pushed by hand.

- Both lanes work at once when two trailers are in.

##### Lane log

- The beam log was put in by Pedro for the door timers. Beam A is on the plant side, beam B on the dock side. Each is stamped when the nose of a cart breaks it. Spacing is on his drawing.

- Piece counts in the log are from the packing screen, typed per cart. IN is empties coming back and has no pieces.

- Pedro waves a board through when he tests the beams. Beam B drops a reading now and then.

##### Soiled side

- Soiled linen comes back in tied bags on the same trucks, packed full. Each truck stops on the floor scale for its weight, 15 to 20 seconds, then goes to the sort room.

- In the sort room one truck is emptied at a time. The sorter keys in the truck number, cuts the bags and feeds the pieces onto the sort belt. The belt is 24 in wide and runs at 60 ft per minute. They feed about 40 pieces a minute and pieces lie no more than three deep, which is about 3 in of linen.

- The next trucks wait behind the wall at the sort room door. There is a 120 V outlet and a network port at the head of the belt, and clear space over the belt for about 10 ft. Plastic slider bed, steel side rails.

## Equipment\_data\_26-0417.pdf

[Open the file](inputs/Equipment_data_26-0417.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Panhandle Scale & Controls, Bridgeport, Nebraska
Page 1
Equipment data for job 26-0417
Extracts from manufacturers' sheets, assembled by W. Ross, Panhandle Scale & Controls, 2 June 2026. Items are
those on our price list.
1. Readers: Tessaline TR-440 (4 port) and TR-880 (8 port)
Item
TR-440
TR-880
Air protocol
EPC Gen2 / ISO 18000-63
same
Band
902 to 928 MHz, 50 channel hopping, centre 915 MHz
same
Antenna ports
4, RP-TNC. One port transmits at a time.
8, RP-TNC. One port transmits at a time.
Transmit setting (at the
reader port)
10.0 to 32.5 dBm in 0.25 dB steps. 30.0 dBm maximum when
powered from an 802.3af network port. Full 32.5 dBm needs
the PS-24 supply.
same
Port switching
5 ms. Dwell per port 50 to 2,000 ms, default 150 ms. Leaves
a port early when an inventory round comes back empty.
same
Sessions / targets
S0, S1, S2, S3. Single target (A) or dual target (A then B).
same
Q
Automatic, starting value settable 0 to 15
same
Triggers
2 opto-isolated inputs, start/stop read on either edge
4 inputs
Read speed
Up to 1,300 tags per second
Up to 1,300 tags per second
RF Modes (both readers)
RF Mode
Tag to reader coding
Backscatter link frequency
Tari (PIE, data-1 = 1.75
Tari)
Receive sensitivity
at port
0
FM0
640 kHz
6.25 us
-70 dBm
1
Miller 2
640 kHz
6.25 us
-73 dBm
2 (factory default)
Miller 4
320 kHz
12.5 us
-79 dBm
3
Miller 8
160 kHz
25 us
-85 dBm
RTcal 2.75 Tari. Pilot tone off. Tags carry a 96-bit EPC.
2. Antennas: Arroyo Pacific circular panels, 902 to 928 MHz
Model
Gain, circular
Gain to a linear tag, any
plane
Half-power beamwidth
Size
VSWR
AP-912C
12.0 dBic
9.0 dBi
40 deg
18 x 18 in
1.3
AP-909C
9.0 dBic
6.0 dBi
65 deg
10 x 10 in
1.3
AP-905C (slim)
5.5 dBic
2.5 dBi
100 deg
5 x 5 in
1.4
Gain to a linear tag by angle off axis, dBi, both planes
Off-axis angle, deg
0
10
20
30
40
50
60
70
80
AP-912C
9.0
8.3
6.0
2.0
-3.9
-11.0
-11.0
-11.0
-11.0
AP-909C
6.0
5.7
4.9
3.5
1.3
-1.8
-6.3
-13.0
-14.0
AP-905C
2.5
2.4
2.1
1.5
0.7
-0.5
-2.2
-4.8
-9.4
Behind the panel: 20 dB or more below the on-axis figure.
3. Tag: Corvane LT-70 sewn textile tag
Item
Value
Chip
Gen2 v2, 96-bit EPC
Size
70 x 15 x 1.5 mm, sewn in hem pouch

--- page 2 of 2 ---
Panhandle Scale & Controls, Bridgeport, Nebraska
Page 2
Item
Value
Turn-on power
-19 dBm arriving at the tag, as a 0 dBi linear reference antenna would receive it, in air, best orientation
(tag antenna included)
Return signal
Level back at the reader port = power at antenna + 2 x antenna gain - 2 x path loss - 8 dB, in air
(modulation loss and tag antenna included)
Temperature / wash
200 cycles, 120 C press
About 41,000 LT-70 are already sewn into the customer's linen.
4. Cable and screen
Item
Value
CX-240 antenna cable
7.6 dB per 100 ft at 915 MHz; allow 0.1 dB for each connector, two connectors per run
RS-88 lane screen
8 x 8 ft expanded metal panel, floor stand, covers a lane portal. 20 dB one-way loss through and
around the panel as installed.
Radio settings are the responsibility of the installing company. Sheets are issued for all regions.
```

## M-214\_revC\_shipping\_lanes.pdf

[Open the file](inputs/M-214_revC_shipping_lanes.pdf) · PDF, 35 KB

```
PLAN, SHIPPING LANES 1 AND 2   (DIMENSIONS GOVERN, DO NOT SCALE)
DOCK WALL AND TRAILERS
LANE 1
CART
CART
BEAM A
BEAM B
LANE 2
CART
CART
BEAM A
BEAM B
6'-0" BEAM A TO BEAM B
3'-0"
STAGING LINE (CART NOSE)
TO ANTENNA LINE
5'-7" FACE TO FACE
10'-0" LANE CENTRES
SPACE FOR SCREEN, 8 FT (NOT INSTALLED)
2'-0"
OUTBOUND
ELEVATION ACROSS ONE LANE   (LOOKING TO DOCK)
FIN. FLOOR
1'-10"
3'-0"
4'-1"
PST-8 POST, 3 SLOTS
LINEN
LOAD
2'-4"
5'-7"
0'-10"
4'-3"
CART TRAIN, SIDE VIEW
HITCH
4'-7" LOAD
6'-5" NOSE TO NOSE
NOTES
1. Antenna positions as quotation 26-0417. Cart runs on lane centre, guide rails both sides.
2. Reader cabinet is between the lanes at 9 ft. Every antenna run is 28 ft of cable including drop,
    both lanes and the soiled scale.
3. Soiled cart scale (not drawn): posts 5'-7" face to face, truck centred on the platform, same truck.
4. Trucks are fiberglass and poly. No metal sides.
5. Existing beams A and B give a dry contact each, spare pair at the reader cabinet.
6. Screen position is clear of forklift route. Checked 06/01/26 PP.
WILDCAT HILLS HEALTHCARE LINEN COOPERATIVE
GERING, NEBRASKA      MAINTENANCE DEPT.
SHIPPING LANES, RFID PORTAL LAYOUT
DWG M-214   REV C   06/01/26   DRAWN: P. PAPADAKIS   SHEET 1 OF 1
```

## Quotation\_26-0417\_revA.pdf

[Open the file](inputs/Quotation_26-0417_revA.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Quotation 26-0417 rev A, 27 May 2026
Page 1
Panhandle Scale & Controls
1140 Railroad Avenue, Bridgeport, Nebraska 69336
Preliminary quotation 26-0417, revision A    27 May 2026
For: Wildcat Hills Healthcare Linen Cooperative, Gering, Nebraska. Attention: Diane Hamilton
Prepared by: Justin Hawkins, justin.hawkins@panhandlescaleandcontrols.com
Scope
RFID reading of tagged linen at two points: clean shipping (lanes 1 and 2) and the soiled cart scale. Equipment
only. Installation, network drops and software interface quoted separately.
Shipping lanes 1 and 2
Qty
Item
Each
Amount
1
TR-440 reader, serving both lanes
$1,695
$1,695
4
AP-912C antenna, one each side of each lane at 3 ft 0 in
$289
$1,156
4
CX-240 cable set, 28 ft
$64
$256
4
PST-8 portal post
$385
$1,540
Subtotal
$4,647
Soiled cart scale
Qty
Item
Each
Amount
1
TR-440 reader
$1,695
$1,695
2
AP-912C antenna, one each side of the scale at 3 ft 0 in
$289
$578
2
CX-240 cable set, 28 ft
$64
$128
2
PST-8 portal post
$385
$770
Subtotal
$3,171
Equipment total
$7,818
Settings as quoted
As used in the May trial: reader setting 31.5 dBm, RF Mode 2, Session 2, single target A, all ports in rotation.
Readers run continuously during dispatch hours.
Expected performance
99.5% or better per cart at both points, subject to modelling.

--- page 2 of 2 ---
Quotation 26-0417 rev A, 27 May 2026
Page 2
Price list for changes to this quotation
Item
Description
Each
TR-440
Reader, 4 port
$1,695
TR-880
Reader, 8 port
$2,390
PS-24
24 V supply for TR readers, 120 V wall plug
$72
AP-912C
Panel antenna
$289
AP-909C
Panel antenna
$219
AP-905C
Panel antenna, slim
$164
CX-240/28
Antenna cable set, 28 ft, with connectors
$64
PST-8
Portal post, holds one or two antennas, slots at 1 ft 10 in, 3 ft 0 in and 4 ft 1 in
$385
BR-2
Conveyor bracket, holds up to two antennas over or beside a belt
$140
RS-88
Lane screen, 8 x 8 ft
$1,480
Prices hold to 31 July 2026. Nebraska sales tax not included.
```

## Schedule\_A\_cases.xlsx

[Open the file](inputs/Schedule_A_cases.xlsx) · Excel workbook, 7 KB

**Sheet: Schedule A**

| Schedule A to CR-2026-11: cases to be run in the model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wildcat Hills Healthcare Linen Cooperative. Issue 2, 5 June 2026. Do not renumber or rename. Add lines below F2 if more cases are needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Read point | Equipment and settings | Load and movement | Reader setting, dBm | Power at antenna, dBm | EIRP, dBm | RF Mode | Session and target | Pieces per cart | Speed, ft/s | Mean pieces read, % | 5th percentile cart, % | Carts at or above 99.5%, % | Pieces credited from other lane, per passage | Meets 2.1 / 2.2? (Y/N) |
| A1 | Lane 1, May trial | As run in the trial | Loads L1 to L3, hand-pushed. Measured result beside modelled. |   |   |   |   |   |   |   |   |   |   |   |   |
| A2 | Lane 1, May trial | As run in the trial | Loads L4 and L5, hand-pushed. Measured result beside modelled. |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Shipping | As quotation 26-0417 | Normal hand-pushed cart, other lane empty |   |   |   |   |   |   |   |   |   |   |   |   |
| B2 | Shipping | As quotation 26-0417 | Design cart, other lane empty |   |   |   |   |   |   |   |   |   |   |   |   |
| C0 | Shipping | Your recommended antennas and power, RF Mode 0 | Design cart, other lane empty, packed as first shift packs now |   |   |   |   |   |   |   |   |   |   |   |   |
| C1 | Shipping | Your recommended antennas and power, RF Mode 1 | Design cart, other lane empty, packed as first shift packs now |   |   |   |   |   |   |   |   |   |   |   |   |
| C2 | Shipping | Your recommended antennas and power, RF Mode 2 | Design cart, other lane empty, packed as first shift packs now |   |   |   |   |   |   |   |   |   |   |   |   |
| C3 | Shipping | Your recommended antennas and power, RF Mode 3 | Design cart, other lane empty, packed as first shift packs now |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Shipping | Your recommended equipment and settings | Design cart, other lane empty, packed as first shift packs now |   |   |   |   |   |   |   |   |   |   |   |   |
| D2 | Shipping | Your recommended equipment and settings | Design cart, with any change on our side you recommend |   |   |   |   |   |   |   |   |   |   |   |   |
| E1 | Soiled cart scale | As quotation 26-0417 | Soiled cart per section 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| E2 | Soiled cart scale | Best reachable at the scale within section 5 | Soiled cart per section 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| F1 | Shipping | Your recommended antennas and power, no screen | Lane 1 empty, normal loaded cart parked in lane 2 for 30 s |   |   |   |   |   |   |   |   |   |   |   |   |
| F2 | Shipping | Your recommended equipment and settings | Lane 1 empty, normal loaded cart parked in lane 2 for 30 s |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Equipment list**

| Equipment list for the recommendation, at quotation 26-0417 prices |   |   |   |   |
|---|---|---|---|---|
| Read point | Item | Quantity | Price each, \$ | Amount, \$ |

## Shipping\_lane\_log\_2026-05-11\_to\_05-23.csv

[Open the file](inputs/Shipping_lane_log_2026-05-11_to_05-23.csv) · CSV table, 75 KB

| pass\_no | date | lane | direction | beam\_A | beam\_B | mover | train\_id | train\_pos | cart\_no | route | flat\_sheet | fitted\_sheet | pillowcase | blanket | gown |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24801 | 05/11/2026 | 2 | OUT | 05:34:22.84 | 05:34:24.05 | TUG | T0001 | 1 | C-180 | R4 Sidney | 63 | 32 | 98 | 36 | 40 |
| 24802 | 05/11/2026 | 2 | OUT | 05:34:24.12 | 05:34:25.31 | TUG | T0001 | 2 | C-161 | R4 Sidney | 120 | 44 | 137 | 51 | 66 |
| 24803 | 05/11/2026 | 2 | OUT | 05:34:45.25 | 05:34:46.40 | TUG | T0002 | 1 | C-166 | R5 Torrington | 52 | 45 | 76 | 32 | 20 |
| 24804 | 05/11/2026 | 2 | OUT | 05:34:46.48 | 05:34:47.65 | TUG | T0002 | 2 | C-187 | R5 Torrington | 38 | 51 | 81 | 27 | 27 |
| 24805 | 05/11/2026 | 2 | OUT | 05:35:11.57 | 05:35:13.36 | HAND |   |   | C-112 | R1 Scottsbluff | 33 | 14 | 47 | 16 | 36 |
| 24806 | 05/11/2026 | 1 | OUT | 05:45:49.55 | 05:45:50.97 | TUG | T0003 | 1 | C-178 | R5 Torrington | 37 | 52 | 75 | 29 | 30 |
| 24807 | 05/11/2026 | 1 | OUT | 05:45:51.06 | 05:45:52.49 | TUG | T0003 | 2 | C-149 | R5 Torrington | 35 | 41 | 61 | 15 | 39 |
| 24808 | 05/11/2026 | 2 | OUT | 05:46:40.41 | 05:46:41.49 | TUG | T0004 | 1 | C-170 | R5 Torrington | 48 | 46 | 75 | 29 | 39 |
| 24809 | 05/11/2026 | 2 | OUT | 05:46:41.58 | 05:46:42.65 | TUG | T0004 | 2 | C-121 | R5 Torrington | 38 | 46 | 68 | 26 | 40 |
| 24810 | 05/11/2026 | 1 | OUT | 05:46:47.94 | 05:46:49.21 | TUG | T0005 | 1 | C-128 | R1 Scottsbluff | 50 | 42 | 77 | 45 | 32 |
| 24811 | 05/11/2026 | 1 | OUT | 05:46:49.30 | 05:46:50.58 | TUG | T0005 | 2 | C-136 | R1 Scottsbluff | 50 | 35 | 46 | 29 | 47 |
| 24812 | 05/11/2026 | 2 | OUT | 05:47:14.93 | 05:47:17.66 | HAND |   |   | C-156 | R2 Gering/Mitchell | 47 | 16 | 36 | 42 | 24 |
| 24813 | 05/11/2026 | 1 | OUT | 05:47:34.18 | 05:47:35.45 | TUG | T0007 | 1 | C-112 | R6 Chadron | 34 | 36 | 76 | 40 | 58 |
| 24814 | 05/11/2026 | 1 | OUT | 05:47:35.54 | 05:47:36.82 | TUG | T0007 | 2 | C-119 | R6 Chadron | 78 | 66 | 88 | 31 | 70 |
| 24815 | 05/11/2026 | 2 | OUT | 05:47:38.32 | 05:47:39.58 | TUG | T0006 | 1 | C-154 | R4 Sidney | 36 | 26 | 52 | 16 | 29 |
| 24816 | 05/11/2026 | 2 | OUT | 05:47:39.67 | 05:47:40.93 | TUG | T0006 | 2 | C-157 | R4 Sidney | 45 | 42 | 107 | 21 | 46 |
| 24817 | 05/11/2026 | 1 | OUT | 05:59:40.54 | 05:59:41.65 | TUG | T0008 | 1 | C-181 | R2 Gering/Mitchell | 86 | 32 | 108 | 49 | 57 |
| 24818 | 05/11/2026 | 1 | OUT | 05:59:41.74 | 05:59:42.87 | TUG | T0008 | 2 | C-187 | R2 Gering/Mitchell | 32 | 40 | 82 | 39 | 72 |
| 24819 | 05/11/2026 | 1 | OUT | 06:01:42.75 | 06:01:44.50 | HAND |   |   | C-121 | R1 Scottsbluff | 42 | 27 | 93 | 34 | 32 |
| 24820 | 05/11/2026 | 1 | OUT | 06:02:11.45 | 06:02:12.69 | TUG | T0009 | 1 | C-137 | R6 Chadron | 43 | 28 | 72 | 25 | 21 |
| 24821 | 05/11/2026 | 1 | OUT | 06:02:12.78 | 06:02:14.02 | TUG | T0009 | 2 | C-187 | R6 Chadron | 73 | 35 | 58 | 37 | 35 |
| 24822 | 05/11/2026 | 1 | OUT | 06:16:10.83 | 06:16:12.04 | TUG | T0010 | 1 | C-178 | R2 Gering/Mitchell | 67 | 41 | 61 | 32 | 39 |
| 24823 | 05/11/2026 | 1 | OUT | 06:16:12.13 | 06:16:13.34 | TUG | T0010 | 2 | C-104 | R2 Gering/Mitchell | 28 | 28 | 54 | 18 | 24 |
| 24824 | 05/11/2026 | 1 | OUT | 06:28:50.69 | 06:28:52.06 | TUG | T0011 | 1 | C-174 | R2 Gering/Mitchell | 57 | 25 | 56 | 32 | 27 |
| 24825 | 05/11/2026 | 1 | OUT | 06:28:52.15 | 06:28:53.50 | TUG | T0011 | 2 | C-165 | R2 Gering/Mitchell | 114 | 53 | 133 | 37 | 102 |
| 24826 | 05/11/2026 | 2 | OUT | 06:30:01.00 | 06:30:02.05 | TUG | T0012 | 1 | C-163 | R2 Gering/Mitchell | 58 | 44 | 85 | 39 | 40 |
| 24827 | 05/11/2026 | 2 | OUT | 06:30:02.11 | 06:30:03.15 | TUG | T0012 | 2 | C-115 | R2 Gering/Mitchell | 25 | 25 | 58 | 23 | 21 |
| 24828 | 05/11/2026 | 1 | OUT | 06:30:13.07 | 06:30:14.11 | TUG | T0013 | 1 | C-113 | R3 Alliance | 48 | 32 | 48 | 29 | 23 |
| 24829 | 05/11/2026 | 1 | OUT | 06:30:14.18 | 06:30:15.21 | TUG | T0013 | 2 | C-168 | R3 Alliance | 54 | 26 | 81 | 29 | 51 |
| 24830 | 05/11/2026 | 2 | OUT | 06:40:58.84 | 06:40:59.92 | TUG | T0014 | 1 | C-148 | R4 Sidney | 65 | 39 | 116 | 39 | 62 |
| 24831 | 05/11/2026 | 2 | OUT | 06:40:59.98 | 06:41:01.06 | TUG | T0014 | 2 | C-109 | R4 Sidney | 77 | 39 | 116 | 24 | 48 |
| 24832 | 05/11/2026 | 1 | OUT | 06:42:35.84 | 06:42:36.84 | TUG | T0015 | 1 | C-185 | R1 Scottsbluff | 77 | 50 | 87 | 19 | 51 |
| 24833 | 05/11/2026 | 1 | OUT | 06:42:36.91 | 06:42:37.91 | TUG | T0015 | 2 | C-153 | R1 Scottsbluff | 38 | 48 | 86 | 28 | 34 |
| 24834 | 05/11/2026 | 1 | OUT | 06:51:29.51 | 06:51:31.49 | HAND |   |   | C-107 | R6 Chadron | 62 | 35 | 87 | 54 | 64 |
| 24835 | 05/11/2026 | 2 | OUT | 06:52:49.99 | 06:52:51.25 | TUG | T0016 | 1 | C-105 | R4 Sidney | 25 | 37 | 47 | 25 | 37 |
| 24836 | 05/11/2026 | 2 | OUT | 06:52:51.35 | 06:52:52.63 | TUG | T0016 | 2 | C-176 | R4 Sidney | 31 | 23 | 61 | 19 | 23 |
| 24837 | 05/11/2026 | 1 | OUT | 06:53:15.62 | 06:53:16.63 | TUG | T0017 | 1 | C-188 | R4 Sidney | 57 | 37 | 76 | 25 | 42 |
| 24838 | 05/11/2026 | 1 | OUT | 06:53:16.70 | 06:53:17.72 | TUG | T0017 | 2 | C-177 | R4 Sidney | 53 | 34 | 64 | 32 | 41 |
| 24839 | 05/11/2026 | 1 | OUT | 06:53:39.64 | 06:53:40.91 | TUG |   |   | C-162 | R4 Sidney | 108 | 57 | 115 | 76 | 30 |
| 24840 | 05/11/2026 | 1 | OUT | 06:54:11.90 | 06:54:13.30 | TUG | T0018 | 1 | C-133 | R5 Torrington | 64 | 57 | 132 | 36 | 55 |
| 24841 | 05/11/2026 | 1 | OUT | 06:54:13.44 | 06:54:14.89 | TUG | T0018 | 2 | C-155 | R5 Torrington | 63 | 51 | 107 | 21 | 67 |
| 24842 | 05/11/2026 | 1 | IN | 08:00:15.59 | 08:00:17.35 | HAND |   |   | C-116 |   | 0 | 0 | 0 | 0 | 0 |
| 24843 | 05/11/2026 | 2 | IN | 09:06:06.17 | 09:06:07.20 | TUG | T0019 | 1 | C-139 |   | 0 | 0 | 0 | 0 | 0 |
| 24844 | 05/11/2026 | 2 | IN | 09:06:07.29 | 09:06:08.34 | TUG | T0019 | 2 | C-145 |   | 0 | 0 | 0 | 0 | 0 |
| 24845 | 05/11/2026 | 1 | IN | 10:07:49.00 | 10:07:50.89 | HAND |   |   | C-164 |   | 0 | 0 | 0 | 0 | 0 |
| 24846 | 05/11/2026 | 1 | IN | 10:51:13.01 | 10:51:14.76 | HAND |   |   | C-150 |   | 0 | 0 | 0 | 0 | 0 |
| 24847 | 05/11/2026 | 2 | IN | 11:38:57.27 | 11:38:58.43 | TUG | T0020 | 1 | C-174 |   | 0 | 0 | 0 | 0 | 0 |
| 24848 | 05/11/2026 | 2 | IN | 11:38:58.49 | 11:38:59.61 | TUG | T0020 | 2 | C-122 |   | 0 | 0 | 0 | 0 | 0 |
| 24849 | 05/11/2026 | 1 | IN | 11:54:47.00 | 11:54:48.94 | HAND |   |   | C-119 |   | 0 | 0 | 0 | 0 | 0 |
| 24850 | 05/11/2026 | 2 | OUT | 12:36:06.03 | 12:36:07.20 | TUG | T0021 | 1 | C-177 | R1 Scottsbluff | 33 | 23 | 70 | 24 | 37 |
| 24851 | 05/11/2026 | 2 | OUT | 12:36:07.27 | 12:36:08.44 | TUG | T0021 | 2 | C-158 | R1 Scottsbluff | 50 | 28 | 54 | 33 | 47 |
| 24852 | 05/11/2026 | 2 | OUT | 12:36:35.57 | 12:36:36.64 | TUG | T0022 | 1 | C-165 | R5 Torrington | 57 | 37 | 70 | 18 | 40 |
| 24853 | 05/11/2026 | 2 | OUT | 12:36:36.74 | 12:36:37.83 | TUG | T0022 | 2 | C-155 | R5 Torrington | 43 | 47 | 108 | 23 | 75 |
| 24854 | 05/11/2026 | 2 | OUT | 12:49:50.72 | 12:49:53.27 | HAND |   |   | C-121 | R6 Chadron | 46 | 40 | 103 | 59 | 54 |
| 24855 | 05/11/2026 | 1 | OUT | 12:49:51.90 | 12:49:52.81 | TUG | T0023 | 1 | C-149 | R2 Gering/Mitchell | 32 | 34 | 79 | 23 | 26 |
| 24856 | 05/11/2026 | 1 | OUT | 12:49:52.89 | 12:49:53.82 | TUG | T0023 | 2 | C-125 | R2 Gering/Mitchell | 73 | 36 | 97 | 39 | 47 |
| 24857 | 05/11/2026 | 1 | IN | 12:57:04.08 | 12:57:05.16 | TUG | T0024 | 1 | C-120 |   | 0 | 0 | 0 | 0 | 0 |
| 24858 | 05/11/2026 | 1 | IN | 12:57:05.23 | 12:57:06.30 | TUG | T0024 | 2 | C-180 |   | 0 | 0 | 0 | 0 | 0 |
| 24859 | 05/11/2026 | 1 | OUT | 13:01:02.03 | 13:01:04.09 | HAND |   |   | C-165 | R1 Scottsbluff | 64 | 46 | 110 | 25 | 41 |

… (744 more rows and more columns in the original file)

## Trial\_26-0417\_records.xlsx

[Open the file](inputs/Trial_26-0417_records.xlsx) · Excel workbook, 52 KB

**Sheet: Pass log**

| Panhandle Scale &amp; Controls   Job 26-0417   Lane 1 trial, Wildcat Hills Linen, 19-20 May 2026   P. Ward |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pass | Start | Load | Packed by shift | Speed ft/s | Pieces in load | Pieces read | Read % | Remarks |
| L1-1 | 05/19 13:18:45 | L1 | 1st | 3.16 | 318 | 298 | 93.7 | First pass. Cables checked. |
| L1-2 | 05/19 13:23:33 | L1 | 1st | 2.95 | 318 | 298 | 93.7 |   |
| L1-3 | 05/19 13:28:04 | L1 | 1st | 2.62 | 318 | 300 | 94.3 |   |
| L1-4 | 05/19 13:32:38 | L1 | 1st | 3.04 | 318 | 300 | 94.3 |   |
| L2-1 | 05/19 13:36:36 | L2 | 1st | 3.03 | 318 | 300 | 94.3 |   |
| L2-2 | 05/19 13:39:36 | L2 | 1st | 3.13 | 318 | 299 | 94 |   |
| L2-3 | 05/19 13:39:57 | L2 | 1st | 2.97 | 318 | 52 | 16.4 | ?? reader normal, lights normal. Turned cart round at the dock plate and brought it straight back through. |
| L2-3R | 05/19 13:53:55 | L2 | 1st | 3.01 | 318 | 299 | 94 | Re-run after coffee. Fine again. |
| L2-4 | 05/19 14:00:13 | L2 | 1st | 2.84 | 318 | 296 | 93.1 |   |
| L3-1 | 05/20 09:06:12 | L3 | 1st | 2.98 | 318 | 301 | 94.7 | Day 2 |
| L3-2 | 05/20 09:11:33 | L3 | 1st | 2.84 | 318 | 297 | 93.4 |   |
| L3-3 | 05/20 09:18:15 | L3 | 1st | 3.15 | 318 | 296 | 93.1 |   |
| L3-4 | 05/20 09:21:36 | L3 | 1st | 3.2 | 318 | 298 | 93.7 |   |
| L4-1 | 05/20 09:24:39 | L4 | 2nd | 3.04 | 318 | 306 | 96.2 |   |
| L4-2 | 05/20 09:31:11 | L4 | 2nd | 2.94 | 318 | 308 | 96.9 |   |
| L4-3 | 05/20 09:35:53 | L4 | 2nd | 2.96 | 318 | 309 | 97.2 |   |
| L5-1 | 05/20 09:41:06 | L5 | 2nd | 3.01 | 318 | 307 | 96.5 |   |
| L5-2 | 05/20 09:45:25 | L5 | 2nd | 3.11 | 318 | 309 | 97.2 |   |
| L5-3 | 05/20 09:48:52 | L5 | 2nd | 3.08 | 318 | 313 | 98.4 |   |

**Sheet: Load list**

| Load | EPC | Item |
|---|---|---|
| L1 | 3034214B7A10008ADDC6F6D5 | towel |
| L1 | 3034214B7A1000F0911D9943 | blanket |
| L1 | 3034214B7A1000B95B331B68 | blanket |
| L1 | 3034214B7A10006C33C1D656 | blanket |
| L1 | 3034214B7A1000D29B263770 | blanket |
| L1 | 3034214B7A100082151A906C | flat\_sheet |
| L1 | 3034214B7A1000693422FE54 | pillowcase |
| L1 | 3034214B7A1000CE5B3DC350 | gown |
| L1 | 3034214B7A100099D3DB0693 | gown |
| L1 | 3034214B7A1000D5731EB386 | underpad |
| L1 | 3034214B7A1000B602986272 | towel |
| L1 | 3034214B7A100020682E7C06 | pillowcase |
| L1 | 3034214B7A1000EB200E25AF | blanket |
| L1 | 3034214B7A10008A86B63674 | fitted\_sheet |
| L1 | 3034214B7A1000D35F4F80F1 | pillowcase |
| L1 | 3034214B7A100033D5EBE0FD | flat\_sheet |
| L1 | 3034214B7A10007FC68FF4C0 | pillowcase |
| L1 | 3034214B7A1000AE2C3F1E32 | pillowcase |
| L1 | 3034214B7A1000663F0AA4BD | flat\_sheet |
| L1 | 3034214B7A10007998EEE4C5 | pillowcase |
| L1 | 3034214B7A10001AC759FB8F | flat\_sheet |
| L1 | 3034214B7A10005713C9C4AB | underpad |
| L1 | 3034214B7A1000D3E68395DD | fitted\_sheet |
| L1 | 3034214B7A100095A81A07B1 | towel |
| L1 | 3034214B7A10006BEE327C3C | flat\_sheet |
| L1 | 3034214B7A1000F8D10020F7 | pillowcase |
| L1 | 3034214B7A10000DE40233FE | gown |
| L1 | 3034214B7A1000DE1FA9E3F7 | gown |
| L1 | 3034214B7A1000DEF2904CEE | gown |
| L1 | 3034214B7A1000DA16053EB9 | flat\_sheet |
| L1 | 3034214B7A1000792309DEC7 | blanket |
| L1 | 3034214B7A1000FAFE6AA022 | pillowcase |
| L1 | 3034214B7A100072981A53B9 | flat\_sheet |
| L1 | 3034214B7A1000AC6DC3C5E4 | flat\_sheet |
| L1 | 3034214B7A1000B66364C799 | towel |
| L1 | 3034214B7A1000C39B299085 | towel |
| L1 | 3034214B7A100087843C0D21 | towel |
| L1 | 3034214B7A100015E59D15FB | flat\_sheet |
| L1 | 3034214B7A100091640C4D1A | towel |
| L1 | 3034214B7A1000C06AB3F64B | pillowcase |
| L1 | 3034214B7A10003B98E46934 | towel |
| L1 | 3034214B7A100035E2BBE8EB | pillowcase |
| L1 | 3034214B7A100005CF087990 | underpad |
| L1 | 3034214B7A10000526C0B568 | fitted\_sheet |
| L1 | 3034214B7A1000D27BE067DA | underpad |
| L1 | 3034214B7A10007958722744 | towel |
| L1 | 3034214B7A1000B2C94AA0B4 | gown |
| L1 | 3034214B7A1000ADEA075F09 | towel |
| L1 | 3034214B7A1000F6A2648678 | blanket |
| L1 | 3034214B7A1000E75F701E56 | flat\_sheet |
| L1 | 3034214B7A1000C9AA84C582 | towel |
| L1 | 3034214B7A1000E8907BC879 | flat\_sheet |
| L1 | 3034214B7A1000B8663A32F8 | pillowcase |
| L1 | 3034214B7A100044A254ADFD | towel |
| L1 | 3034214B7A1000EBDD8BFF92 | flat\_sheet |
| L1 | 3034214B7A1000DAA463C642 | underpad |
| L1 | 3034214B7A10000E772514DC | gown |
| L1 | 3034214B7A1000B057C14F3D | underpad |
| L1 | 3034214B7A1000B990C856A5 | towel |

… (1,531 more rows in the original file)

**Sheet: Bench turn-on**

| Bench, shop floor Bridgeport, 12-13 May 2026. Power stepped up 0.5 dB at a time from 10.0 to 32.5. NR = no response at 32.5. |   |   |   |
|---|---|---|---|
| Sample | Linen | Inches of linen in front of tag | Reader setting at first response, dBm |
| 1 | dry | 0 | 20.5 |
| 2 | dry | 0 | 14.5 |
| 3 | dry | 0 | 16 |
| 4 | dry | 0 | 12.5 |
| 5 | dry | 0 | 11 |
| 6 | dry | 0 | 13.5 |
| 7 | dry | 0 | 21 |
| 8 | dry | 0 | 16.5 |
| 9 | dry | 0 | 16 |
| 10 | dry | 0 | 16 |
| 11 | dry | 0 | 16.5 |
| 12 | dry | 0 | 16 |
| 13 | dry | 0 | 12 |
| 14 | dry | 0 | 15.5 |
| 15 | dry | 0 | 15 |
| 16 | dry | 0 | 13.5 |
| 17 | dry | 0 | 16.5 |
| 18 | dry | 0 | 15.5 |
| 19 | dry | 0 | 17.5 |
| 20 | dry | 0 | 15.5 |
| 21 | dry | 0 | 24.5 |
| 22 | dry | 0 | 20.5 |
| 23 | dry | 0 | 18.5 |
| 24 | dry | 0 | 20 |
| 25 | dry | 0 | 12 |
| 26 | dry | 0 | 18.5 |
| 27 | dry | 0 | 14.5 |
| 28 | dry | 0 | 10.5 |
| 29 | dry | 0 | 16.5 |
| 30 | dry | 0 | 18 |
| 31 | dry | 2 | 12.5 |
| 32 | dry | 2 | 10 |
| 33 | dry | 2 | 14 |
| 34 | dry | 2 | 15 |
| 35 | dry | 2 | 15 |
| 36 | dry | 2 | 17 |
| 37 | dry | 2 | 11 |
| 38 | dry | 2 | 17 |
| 39 | dry | 2 | 12.5 |
| 40 | dry | 2 | 18.5 |
| 41 | dry | 2 | 17.5 |
| 42 | dry | 2 | 10 |
| 43 | dry | 2 | 14.5 |
| 44 | dry | 2 | 19 |
| 45 | dry | 2 | 13 |
| 46 | dry | 2 | 10 |
| 47 | dry | 2 | 20.5 |
| 48 | dry | 2 | 15 |
| 49 | dry | 2 | 19.5 |
| 50 | dry | 2 | 13.5 |
| 51 | dry | 2 | 12.5 |
| 52 | dry | 2 | 20.5 |
| 53 | dry | 2 | 18.5 |
| 54 | dry | 2 | 19 |
| 55 | dry | 2 | 21 |
| 56 | dry | 2 | 17 |
| 57 | dry | 2 | 17.5 |
| 58 | dry | 2 | 11 |

… (422 more rows in the original file)

**Sheet: Table read speed**

| 318 tagged pieces (L1) spread one deep on folding tables, every tag in easy range, one antenna, RF Mode 2, Session 2 target A. |   |   |   |
|---|---|---|---|
| Seconds from start | Run 1 tags | Run 2 tags | Run 3 tags |
| 0 | 0 | 0 | 0 |
| 0.1 | 25 | 23 | 25 |
| 0.2 | 48 | 48 | 48 |
| 0.3 | 71 | 73 | 71 |
| 0.4 | 94 | 97 | 96 |
| 0.5 | 115 | 122 | 121 |
| 0.6 | 138 | 146 | 147 |
| 0.7 | 164 | 170 | 174 |
| 0.8 | 189 | 195 | 199 |
| 0.9 | 215 | 218 | 224 |
| 1 | 237 | 241 | 248 |
| 1.1 | 261 | 264 | 274 |
| 1.2 | 284 | 287 | 300 |
| 1.3 | 308 | 312 | 318 |
| 1.4 | 318 | 318 | 318 |
| 1.5 | 318 | 318 | 318 |
| 1.6 | 318 | 318 | 318 |
| 1.7 | 318 | 318 | 318 |
| 1.8 | 318 | 318 | 318 |
| 1.9 | 318 | 318 | 318 |
| 2 | 318 | 318 | 318 |

**Sheet: Parked cart lane 2**

| Lane 1 empty. Lane 1 reader running as for the pass trial. Cart parked square to the lane 1 antennas. |   |   |   |   |   |
|---|---|---|---|---|---|
| Test | Load parked in lane 2 | Screen between lanes | Seconds | Pieces in load | Pieces of parked load read by lane 1 |
| 1 | L1 | none | 30 | 318 | 189 |
| 2 | L3 | none | 30 | 318 | 176 |
| 3 | L1 | yes (loan RS-88) | 30 | 318 | 0 |
| 4 | L3 | yes (loan RS-88) | 30 | 318 | 0 |

## Trial\_lane1\_reads\_2026-05-19\_20.csv

[Open the file](inputs/Trial_lane1_reads_2026-05-19_20.csv) · CSV table, 332 KB

| pass | time | antenna | epc | peak\_rssi\_dbm |
|---|---|---|---|---|
| L1-1 | 2026-05-19 13:18:45.209 | 1 | 3034214B7A1000DCC48624C2 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.213 | 1 | 3034214B7A1000F0911D9943 | -68.5 |
| L1-1 | 2026-05-19 13:18:45.216 | 1 | 3034214B7A10008179873C21 | -72.5 |
| L1-1 | 2026-05-19 13:18:45.220 | 1 | 3034214B7A1000F20F63F633 | -75.0 |
| L1-1 | 2026-05-19 13:18:45.224 | 1 | 3034214B7A10009F63307218 | -72.5 |
| L1-1 | 2026-05-19 13:18:45.228 | 1 | 3034214B7A1000C97498CE39 | -72.0 |
| L1-1 | 2026-05-19 13:18:45.232 | 1 | 3034214B7A1000FB24078B7A | -73.5 |
| L1-1 | 2026-05-19 13:18:45.235 | 1 | 3034214B7A1000940BD231D7 | -75.0 |
| L1-1 | 2026-05-19 13:18:45.240 | 1 | 3034214B7A10004593A3D730 | -72.0 |
| L1-1 | 2026-05-19 13:18:45.243 | 1 | 3034214B7A100007795B5640 | -68.5 |
| L1-1 | 2026-05-19 13:18:45.246 | 1 | 3034214B7A1000CFEE2A9D56 | -69.0 |
| L1-1 | 2026-05-19 13:18:45.250 | 1 | 3034214B7A10005B09867E95 | -76.0 |
| L1-1 | 2026-05-19 13:18:45.253 | 1 | 3034214B7A10005713C9C4AB | -70.5 |
| L1-1 | 2026-05-19 13:18:45.257 | 1 | 3034214B7A10006995045994 | -74.0 |
| L1-1 | 2026-05-19 13:18:45.260 | 1 | 3034214B7A1000B0F654F6B6 | -71.5 |
| L1-1 | 2026-05-19 13:18:45.272 | 2 | 3034214B7A1000B6F352E1B6 | -68.5 |
| L1-1 | 2026-05-19 13:18:45.275 | 2 | 3034214B7A10006B94607E8B | -70.5 |
| L1-1 | 2026-05-19 13:18:45.281 | 2 | 3034214B7A1000F3505DBD9F | -68.0 |
| L1-1 | 2026-05-19 13:18:45.286 | 2 | 3034214B7A10003F0D2F6694 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.290 | 2 | 3034214B7A10003EC57B8423 | -75.0 |
| L1-1 | 2026-05-19 13:18:45.294 | 2 | 3034214B7A100015E59D15FB | -75.5 |
| L1-1 | 2026-05-19 13:18:45.298 | 2 | 3034214B7A10003EB200F75C | -72.0 |
| L1-1 | 2026-05-19 13:18:45.307 | 1 | 3034214B7A10002BDEC579D5 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.317 | 2 | 3034214B7A1000E8E1B2E1B1 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.495 | 1 | 3034214B7A10001C398B4F96 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.511 | 1 | 3034214B7A1000FCDC78C9C9 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.627 | 1 | 3034214B7A1000E75F701E56 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.631 | 1 | 3034214B7A10004615AD2C10 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.663 | 2 | 3034214B7A1000FCD0180781 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.684 | 1 | 3034214B7A10000F3BD6BF6D | -77.0 |
| L1-1 | 2026-05-19 13:18:45.699 | 1 | 3034214B7A1000FAFE6AA022 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.709 | 2 | 3034214B7A1000AD4E83453B | -76.5 |
| L1-1 | 2026-05-19 13:18:45.735 | 2 | 3034214B7A10000A389469E3 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.756 | 1 | 3034214B7A1000CE5B3DC350 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.766 | 2 | 3034214B7A1000B9EA2C1629 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.775 | 1 | 3034214B7A100022E0D349B2 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.785 | 2 | 3034214B7A10007F9A3ECD14 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.795 | 1 | 3034214B7A100074EDAF1A15 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.804 | 2 | 3034214B7A10009FBE843521 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.808 | 2 | 3034214B7A1000A72FBCB7EE | -76.5 |
| L1-1 | 2026-05-19 13:18:45.812 | 2 | 3034214B7A10000651968208 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.845 | 1 | 3034214B7A10007189B7E73D | -76.5 |
| L1-1 | 2026-05-19 13:18:45.849 | 1 | 3034214B7A10009AFBCB957C | -76.5 |
| L1-1 | 2026-05-19 13:18:45.853 | 1 | 3034214B7A100091640C4D1A | -76.5 |
| L1-1 | 2026-05-19 13:18:45.862 | 2 | 3034214B7A1000DA16053EB9 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.866 | 2 | 3034214B7A1000560D009469 | -75.5 |
| L1-1 | 2026-05-19 13:18:45.892 | 2 | 3034214B7A10004975A8EEEE | -77.0 |
| L1-1 | 2026-05-19 13:18:45.904 | 1 | 3034214B7A100033D5EBE0FD | -76.5 |
| L1-1 | 2026-05-19 13:18:45.907 | 1 | 3034214B7A1000D363A6ED60 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.922 | 1 | 3034214B7A1000D417B4DBDD | -76.5 |
| L1-1 | 2026-05-19 13:18:45.932 | 2 | 3034214B7A1000E49E632B28 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.941 | 1 | 3034214B7A10008EEE39A753 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.945 | 1 | 3034214B7A100087843C0D21 | -77.0 |
| L1-1 | 2026-05-19 13:18:45.949 | 1 | 3034214B7A10007958722744 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.965 | 1 | 3034214B7A10001D6D646B7F | -76.5 |
| L1-1 | 2026-05-19 13:18:45.969 | 1 | 3034214B7A100001B1B70071 | -76.5 |
| L1-1 | 2026-05-19 13:18:45.973 | 1 | 3034214B7A1000B2C94AA0B4 | -76.0 |
| L1-1 | 2026-05-19 13:18:45.977 | 1 | 3034214B7A1000910B8DD4EA | -76.5 |
| L1-1 | 2026-05-19 13:18:45.981 | 1 | 3034214B7A10006BCCB0239D | -77.0 |

… (5,427 more rows in the original file)

## Trial\_report\_26-0417.docx

[Open the file](inputs/Trial_report_26-0417.docx) · Word document, 37 KB

#### Trial report, job 26-0417

Wildcat Hills Linen, Gering. Lane 1, 19 and 20 May 2026. Paul Ward. Records are in Trial_26-0417_records.xlsx and the reader export is Trial_lane1_reads_2026-05-19_20.csv.

##### Setup

| Item              | As run                                                                                        |
|-------------------|-----------------------------------------------------------------------------------------------|
| Reader            | TR-440, demo unit, on its PS-24 supply                                                        |
| Antennas          | Two AP-912C, one each side of lane 1, centred 3 ft 0 in off the floor, facing straight across |
| Portal width      | 5 ft 7 in between antenna faces, cart down the middle                                         |
| Cable             | 6 ft CX-240 to each antenna. Reader sat on a stool beside the lane.                           |
| Reader setting    | 31.5 dBm                                                                                      |
| RF Mode / session | Mode 2, Session 2, single target A                                                            |
| Port dwell        | 150 ms, left at default                                                                       |
| Lane 2            | Empty, except for the parked cart test                                                        |

##### Cart passes

Five loads of 318 tagged pieces, all clean and dry, packed by the regular crew on the standard poly truck. I had the first three from first shift. L4 and L5 were packed the night before by second shift. Each load was pushed through several times by hand at what I took to be a normal walking pace, about 3 ft per second. Loads were not repacked between passes. I normally rolled the cart back round the outside of the building, so there were a few minutes between passes.

Results by pass are on the Pass log sheet. One pass on L2 came out very low. I could find nothing wrong with the reader or the cables, and the re-run was normal.

The export lists a piece only when it was read. To see what was missed, compare it with the Load list sheet.

##### Bench work before the trial

12 and 13 May in our shop. One AP-912C, 6 ft CX-240, square on to a flat stack of folded linen with the face of the stack 6 ft 6 in from the antenna. A single tagged piece was put at a measured depth in the stack and the power stepped up until it answered. 30 tags at each depth, dry and then damp (spun, about 55% water by weight of dry linen). Every tag was on a different piece, set at whatever angle it folded to.

We did not get to try a loaded soiled cart. Infection control would not release one to us.

##### Table read speed

L1 spread one deep across the folding tables after the last pass of day 1. This was to see how fast the reader really goes in Mode 2. I did not have time to repeat it in the other modes.

##### Parked cart

With lane 1 empty and its reader running I parked a loaded cart in lane 2, square to the lane 1 antennas, for 30 seconds. Then the same with our loan RS-88 screen standing between the lanes.
