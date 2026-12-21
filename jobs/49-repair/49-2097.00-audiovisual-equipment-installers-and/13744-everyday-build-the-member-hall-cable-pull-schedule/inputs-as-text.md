# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cable\_Schedule\_Form\_LV-12.xlsx

[Open the file](inputs/Cable_Schedule_Form_LV-12.xlsx) · Excel workbook, 15 KB

**Sheet: Pull Schedule**

| DOUBLE MESA ELECTRIC CO.  \|  LOW VOLTAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PULL SCHEDULE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job no.: |   |   |   |   | Drawing set / rev: |   |   |   |   |   |   |   |   |   |   |
| Job name: |   |   |   |   | Prepared by / date: |   |   |   |   |   |   |   |   |   |   |
| Cable no. | Wire code | Signal | End A device | End A port | End B device | End B port | J-hook group | Horizontal ft | Vertical ft | Slack ft | Total ft | Pull length ft | Route / notes | Pulled by | Date |

**Sheet: Terminations**

| DOUBLE MESA ELECTRIC CO.  \|  LOW VOLTAGE |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| TERMINATIONS |   |   |   |   |   |   |   |   |   |   |
| Job no.: |   |   |   |   | Drawing set / rev: |   |   |   |   |   |
| Job name: |   |   |   |   | Prepared by / date: |   |   |   |   |   |
| Cable no. | Conductor | End A device | End A terminal / pin | End A connector | End B device | End B terminal / pin | End B connector | Notes | Termd by | Tested |

**Sheet: Wire Totals**

| DOUBLE MESA ELECTRIC CO.  \|  LOW VOLTAGE |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WIRE TOTALS |   |   |   |   |   |   |   |   |   |
| Job no.: |   |   |   |   | Drawing set / rev: |   |   |   |   |
| Job name: |   |   |   |   | Prepared by / date: |   |   |   |   |
| Wire code | Description | No. of runs | Total pull length ft | Total + 10% ft | On shelf, usable ft | Short ft | Full reel / box ft | Reels to order | Notes |

**Sheet: Shop Standards**

| CABLE SCHEDULE: SHOP STANDARDS |   |
|---|---|
| Form LV-12, rev 09/2025. Leave this tab in the file. |   |
| What goes on the pull schedule |   |
| 1 | One line per cable. Field cables only. Anything that starts and ends inside the rack belongs to the rack shop. |
| 2 | End A is the rack end. On speaker loops End A is the end nearer the rack along the loop. End B is the other end. |
| 3 | Each speaker-to-speaker piece is its own cable with its own number. |
| Cable numbers |   |
| 4 | M mic and line.  V HDBaseT and SDI video.  N network.  C control, RS-232 and contacts.  R antenna.  S speaker. |
| 5 | Number from 01 within each letter (M-01, M-02). Keep ports on the same piece of rack gear in port order. |
| 6 | Speakers: zone letter plus position in the loop, so S-A1 is the home run to speaker A1 and S-A2 is A1 to A2. Single speakers: S-L, S-R. |
| Pull length |   |
| 7 | Horizontal: follow the pathway on the plan from directly above the rack to directly above the device (include conduit). |
| 8 | Vertical: pathway height minus device height. Speaker-to-speaker pieces have a vertical at both ends. |
| 9 | Slack at the rack: 15 ft, measured from pathway height. This covers the drop into the rack and the service loop, so do not add a rack vertical. |
| 10 | Slack at the device: 3 ft at a box, 5 ft at a ceiling or surface mounted device. Speaker-to-speaker pieces get 5 ft at each end. |
| 11 | Add the four up, then round each cable up to the next 5 ft. A total already on a 5 stays as it is. |
| Conductor colors |   |
| 12 | 2-conductor: RED is + or hot, BLACK is - or return. |
| 13 | 4-conductor on RS-232: RED carries data from the rack to the field. WHITE carries data from the field to the rack. BLACK ground. GREEN spare. |
| 14 | 4-conductor on screen control: BLACK common. RED up. WHITE down. GREEN stop. |
| 15 | 4-conductor on volume control: RED supply. WHITE wiper. BLACK ground. GREEN spare. |
| 16 | Shield on 4-conductor: land the drain on ground at the rack end. Where the rack terminals have no ground, tie it to the rack ground bar. Cut back and sleeve it at the field end. Fold back and sleeve spare conductors at both ends. |
| 17 | Mic and line shields: follow the job details. |
| Terminations tab |   |
| 18 | One line per conductor, plus one for the drain where there is one. Category cable and coax get one line per cable. |
| 19 | Give the terminal or pin as marked on the equipment. Put speaker tap settings in the notes on the line for the cable feeding that speaker. |
| Wire totals |   |
| 20 | Add up pull lengths by wire code, add 10%, compare with the shelf. Order full reels or boxes to cover any short. |
| 21 | Plenum jobs: count only CMP on the shelf. Reels held for another job do not count. |
| 22 | Full reel or box: 22-2S 1000.  22-4S 1000.  18-2 1000.  C6 1000.  C6A 1000.  RG6 1000.  8X 500.  16-2 500.  12-2 500. |
| Example lines, job 26-071 |   |
|   | M-04 \| 22-2S \| Pulpit mic 2 \| DSP-1 \| IN 4 \| FB-2 \| MIC 2 \| group 1 \| 71 horizontal \| 9.5 vertical \| 18 slack \| 98.5 total \| 100 pull |
|   | M-04 \| RED \| DSP-1 \| IN 4 + \| 3-pos screw plug \| FB-2 \| MIC 2 pin 2 \| XLR female, solder |

## Connection\_Data\_Submittal\_274116-02.pdf

[Open the file](inputs/Connection_Data_Submittal_274116-02.pdf) · PDF, 21 KB

```
--- page 1 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 1 of 8
Connection Data Submittal
Mesquite Flats Cotton Cooperative, Member Hall AV. Submittal 27 41 16-02. Reviewed 05/27/2026, no exceptions
taken.
Connector and terminal pages from the manufacturers' installation manuals, for the equipment on AV-501.
Programming, operation and rack mounting pages are left out.
Page
Tag
Make and model
Covers
2
DSP-1
Corvane DX-128
Audio inputs, control inputs, GPI
2
VC-1
Corvane RW-1
Wall volume control
3
AMP-1
Stanridge CA-4250
70 V outputs
3
AMP-2
Stanridge LA-2300
8 ohm outputs
4
SW-1
Vellum VS-62T
HDBaseT ports
4
FB-1, WP-1, WP-2, LD-1
Vellum VT-1W, VR-1
HDBaseT transmitter plate, receiver
4
WP-2
Vellum AP-35
Stereo 3.5 mm jack insert
5
CP-1
Arbiter C4
Serial ports, relays
5
SCR-1
Dalecrest LVC-3
Screen low voltage control
6
PROJ-1
Lumera PX-70U
RS-232, HDBaseT, LAN
6
CAM-1
Orrin PTZ-20
SDI, LAN
7
A1-A6, B1-B6, C1-C4
Harrow CS-6T
Input, loop out, taps
7
SPK-L, SPK-R
Harrow HX-12
Input
8
WMR-1, ANT-A, ANT-B
Torvik DR-2, PA-1
Antenna ports
8
ALS-1, ANT-C
Audenn T-72, RA-72
Antenna port
8
FRM-1
Relay module by FA sub
Contact terminals

--- page 2 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 2 of 8
Corvane DX-128
Installation manual excerpt: rear panel connections. Project tag DSP-1.
Microphone and line inputs 1 to 12
Balanced, 3-terminal removable screw plugs, 3.5 mm pitch. Left to right as you face the rear panel:
IN 1
+
-
G
IN 2
+
-
G
IN 3
+
-
G
IN 4
+
-
G
Terminal + is the non-inverting input. G is shield and chassis ground. Phantom power (48 V) is set per input in
software and is measured from + and - to G. Wire range 16 to 28 AWG. Strip 1/4 in.
Control inputs 1 to 4
CTRL IN 1
G
IN
5V
CTRL IN 2
G
IN
5V
CTRL IN 3
G
IN
5V
0 to 5 V DC. For a remote potentiometer use 10 kilohm linear. 5V supplies the top of the potentiometer, IN reads the
wiper and G is the bottom. Voltage rises as the knob turns clockwise. Maximum 500 ft on 22 AWG.
General purpose inputs 1 to 8
GPI 1-4
1
2
3
4
G
GPI 5-8
5
6
7
8
G
Internal pull-up to 5 V. An input is active when it is closed to G. G is shared within each group of four. Use dry
contacts only. Not polarity sensitive at the contact.
Corvane RW-1
Installation manual excerpt: wall volume control. Project tag VC-1.
RW-1 rear
1
2
3
Terminal
Function
Connect to DX-128
1
Clockwise end of potentiometer
5V
2
Wiper
IN
3
Counterclockwise end of potentiometer
G
One-gang. 10 kilohm linear. No shield terminal.

--- page 3 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 3 of 8
Stanridge CA-4250
Installation manual excerpt: loudspeaker outputs. Project tag AMP-1.
Four channels, 250 W each, set per channel for 70 V, 100 V or low impedance. Ship setting is 70 V. Two 4-terminal
removable plugs, 5.08 mm pitch. Note that the second channel on each plug is in mirror order.
OUT A / B
A+
A-
B-
B+
OUT C / D
C+
C-
D-
D+
Item
Value
Wire range
12 to 24 AWG
Strip length
9/32 in. (7 mm)
Torque
4.5 in-lb
Maximum 70 V load per channel
250 W
Do not connect any output terminal to ground or to another channel.
Stanridge LA-2300
Installation manual excerpt: loudspeaker outputs. Project tag AMP-2.
Two channels, 300 W each at 8 ohms. Two 4-pole locking loudspeaker connectors (NL4 type), one per channel.
Connector
1+
1-
2+
2-
CH 1
Channel 1 +
Channel 1 -
Channel 2 +
Channel 2 -
CH 2
Channel 2 +
Channel 2 -
No connection
No connection
For one loudspeaker per connector use poles 1+ and 1- and leave 2+ and 2- open. Cable plug NL4FX type accepts
up to 10 AWG.

--- page 4 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 4 of 8
Vellum VS-62T
Installation manual excerpt: HDBaseT ports. Project tag SW-1.
HDBT IN 1 to 3 and HDBT OUT A and B are shielded RJ45. Maximum 330 ft at 1080p and 230 ft at 4K on Category
6A. Straight through, T568B at both ends. Ports carry PoH power to Vellum transmitters and receivers. Do not
connect to a network switch.
Port
Panel label
Connector
HDBT IN 1, 2, 3
HDBT IN
Shielded RJ45
HDMI IN 4, 5, 6
HDMI IN
HDMI type A
HDBT OUT A, B
HDBT OUT
Shielded RJ45
AUDIO OUT
L+ L- G R+ R- G
6-terminal screw plug
RS-232
TX RX G
3-terminal screw plug
Vellum VT-1W transmitter plate and VR-1 receiver
Installation manual excerpt: HDBaseT connection. Project tag FB-1, WP-1, WP-2 and LD-1.
One shielded RJ45 marked HDBT on the rear of each unit. Powered from the switcher. T568B straight through. The
plug body carries the cable shield. Minimum bend radius at the rear of the plate is 1-1/4 in.; allow for it in the box.
Vellum AP-35
Installation manual excerpt: stereo 3.5 mm jack insert. Project tag WP-2.
AP-35 rear
L
S
R
Passive. L is the plug tip, R is the ring and S is the sleeve. S is common to both channels and is isolated from the
plate. Terminals accept two 22 AWG conductors each.

--- page 5 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 5 of 8
Arbiter C4
Installation manual excerpt: serial ports and relays. Project tag CP-1.
COM 1 and COM 2
COM 1
G
RX
TX
CTS
RTS
COM 2
G
RX
TX
CTS
RTS
RS-232, 5-terminal removable screw plug, 3.5 mm pitch. Names are from the point of view of the C4: TX is data out of
the C4 and RX is data into the C4. CTS and RTS are used only with hardware handshaking. Maximum 150 ft at 9600
baud.
Relays 1 to 8
RLY 1
1A
1B
RLY 2
2A
2B
RLY 3
3A
3B
RLY 4
4A
4B
Normally open, isolated dry contacts, 24 V 1 A. Each relay has its own pair of terminals. There is no internal common.
Where a load needs a common, jumper one side of each relay at the plug.
Dalecrest LVC-3
Installation manual excerpt: screen low voltage control, wall switch input. Project tag SCR-1.
WALL SW
DN
STOP
UP
COM
Momentary dry contact closure from COM to UP, DN or STOP, 1/4 second minimum. Terminals source 12 V DC at
10 mA. Do not apply outside voltage. STOP is normally open. Wire 18 to 24 AWG, 250 ft maximum. No shield
terminal.

--- page 6 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 6 of 8
Lumera PX-70U
Installation manual excerpt: control and signal connections. Project tag PROJ-1.
RS-232
1
2
3
4
5
6
7
8
9
9-pin D-sub, female, looking at the projector
Pin
Name
Direction at projector
Note
1
NC
No connection
2
TXD
Out of projector
3
RXD
Into projector
4
NC
No connection
5
GND
Signal ground
6
NC
No connection
7
RTS
Joined to 8 inside projector
8
CTS
Joined to 7 inside projector
9
NC
No connection
9600 baud, 8 data bits, no parity, 1 stop bit, no handshaking. Use a male 9-pin plug on the cable. Connector shell is
chassis ground.
HDBaseT and LAN
HDBT: shielded RJ45, T568B. LAN: RJ45, 10/100, T568B. The two jacks are side by side and are marked HDBT
(blue) and LAN (black). Do not plug a network cable into HDBT.
Orrin PTZ-20
Installation manual excerpt: rear connections. Project tag CAM-1.
Connector
Type
Use
SDI OUT
BNC, 75 ohm
3G-SDI video, 250 ft maximum on RG-6
LAN
RJ45
Control and power, PoE+ (802.3at), T568B
DC IN
Barrel
Not used with PoE+

--- page 7 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 7 of 8
Harrow CS-6T
Installation manual excerpt: 6.5 in. ceiling loudspeaker with transformer. Project tag A1-A6, B1-B6, C1-C4.
One 4-terminal removable plug inside the back can cover. Left to right as you face the terminal:
CS-6T
1
2
3
4
Terminal
Function
Note
1
- OUT
Joined to 2 inside
2
- IN
3
+ IN
4
+ OUT
Joined to 3 inside
Wire 12 to 22 AWG. Strip 1/4 in. The loop stays closed if the plug is removed from the loudspeaker.
Tap switch (front baffle, behind grille)
Position
70 V
100 V
1
2 W
4 W
2
4 W
8 W
3
8 W
16 W
4
16 W
Do not use
5
8 ohm direct
8 ohm direct
Harrow HX-12
Installation manual excerpt: 12 in. two-way loudspeaker, 8 ohms. Project tag SPK-L and SPK-R.
Two-screw barrier strip under the rear cover, marked + (red) and - (black). Positive voltage on + moves the cone
outward. Number 8 spade or bare wire up to 10 AWG. 300 W program.

--- page 8 of 8 ---
Submittal 27 41 16-02   Mesquite Flats Cotton Cooperative, Member Hall AV
Page 8 of 8
Torvik DR-2 receiver and PA-1 antenna
Installation manual excerpt: antenna connections. Project tag WMR-1, ANT-A and ANT-B.
ANT A and ANT B are BNC, 50 ohm, with 12 V DC bias for active antennas. PA-1 has one BNC, 50 ohm. Use 50
ohm cable. Maximum loss between antenna and receiver is 6 dB. Keep the two antennas at least 4 ft apart.
Audenn T-72 transmitter and RA-72 remote antenna
Installation manual excerpt: antenna connection. Project tag ALS-1 and ANT-C.
Transmitter ANT and remote antenna are F type female, 75 ohm. Use RG-59 or RG-6 up to 100 ft. The shield of the
cable is part of the antenna system; do not ground it at the antenna.
Fire alarm relay module
Installation manual excerpt: contact terminals for AV mute. Project tag FRM-1.
AV MUTE
NC
C
NO
Form C dry contact, 30 V DC 2 A. Contact positions are shown with the fire alarm panel normal. The relay operates
on general alarm. Module, box and fire alarm loop wiring by the fire alarm subcontractor. AV contractor lands one pair
on this strip.
```

## MFCC\_AV\_Drawings\_Rev2.pdf

[Open the file](inputs/MFCC_AV_Drawings_Rev2.pdf) · PDF, 36 KB

```
--- page 1 of 5 ---
RIDGELINE
AV & ACOUSTICS
Lubbock, Texas
MESQUITE FLATS
COTTON COOPERATIVE
MEMBER HALL AV
4410 County Road 6300
Lubbock, TX
ISSUE
0
03/20/26
Permit
1
04/24/26
Addendum 1
2
05/29/26
Construction;
LD-1 relocated
Issued for construction.
Electrical sub: Double Mesa
Electric Co. (job 26-118)
DRAWN
R. Esposito
CHECKED
A. Gibson
PROJECT NO. RAV-2608
SCALE
NONE
GENERAL NOTES,
LEGEND & DEVICE
SCHEDULE
AV-001
GENERAL NOTES
1.
Work covers the Member Hall (100), Lobby (101) and AV Closet (110). All AV equipment is in rack R1 in the AV Closet unless shown
otherwise.
2.
The space above all ceilings is a return air plenum. All exposed cable shall be plenum rated (CMP). No splices in any run.
3.
Ceilings are lay-in tile at 10'-0" AFF in all rooms shown. The cable pathway (J-hooks at 4'-0" max. spacing) runs above the ceiling at
11'-0" AFF. Route cable only along the pathways shown on AV-101 and AV-102; do not cut diagonally across the ceiling.
4.
Use separate J-hooks on the pathway for: GROUP 1 - microphone and line level; GROUP 2 - category cable, coax and control;
GROUP 3 - loudspeaker. Keep Group 1 at least 12 in. from Group 3 on parallel runs.
5.
Mounting heights are to the center of the device above the finished HALL MAIN FLOOR, not above the platform.
6.
Drops in walls are in 1 in. EMT with bushing from box to above ceiling, by Division 26, straight up from the device to the pathway
elevation.
7.
Cable ID numbers are assigned by the installing contractor. Equipment ports shown on AV-501 are fixed; the DSP and control files
are already written to them.
8.
Category cable is terminated T568B at both ends. HDBaseT runs are point to point from switcher to field device, with no patch panel
and no couplers. Network runs land on patch panel PP-1.
9.
Ceiling loudspeakers are wired as 70 V loops, speaker to speaker, in the order numbered on AV-102. Set taps as shown there.
10. Interconnects inside rack R1 are shown light on AV-501 and are shop wired by the rack builder.
11. See AV-502 for wiring details. See the connection data submittal for terminal layouts of each item.
CABLE LEGEND
CODE
CABLE
JACKET
USED FOR
22-2S
22 AWG stranded twisted pair, foil shield and drain, red/black
CMP
Microphone and line level
C6A
Category 6A F/UTP, 23 AWG solid
CMP
HDBaseT video
C6
Category 6 U/UTP, 23 AWG solid
CMP
Network, PoE
22-4S
22 AWG stranded 4-conductor, overall foil shield and drain,
black/red/white/green
CMP
RS-232, screen control, volume
control
18-2
18 AWG stranded pair, unshielded, red/black
CMP
Fire alarm mute contact
8X
RG-8X coax, 50 ohm
CMP
Wireless microphone antennas
RG6
RG-6 coax, 75 ohm, 18 AWG solid copper center
CMP
SDI video, assistive listening
antenna
16-2
16 AWG stranded pair, red/black
CMP
70 V ceiling loudspeakers
12-2
12 AWG stranded pair, red/black
CMP
8 ohm main loudspeakers
ABBREVIATIONS
AFF above finished floor. ALS assistive listening system. COM serial port. DSP digital signal processor. FA fire alarm. GPI general purpose
input. HDBT HDBaseT. LV low voltage. PP patch panel. RLY relay. SDI serial digital interface. UTP unshielded twisted pair.
FIELD DEVICE SCHEDULE
TAG
DEVICE
HEIGHT AFF
ROUGH-IN
SHEET
FB-1
Lectern floor box, platform
See keynote 3
Box
AV-101
WP-1
Input plate, platform west wall
2'-0"
Box
AV-101
WP-2
Input plate, rear AV counter
3'-6"
Box
AV-101
PROJ-1
Projector, ceiling mount
9'-0"
Ceiling
AV-101
SCR-1
Motorized screen LV control box
10'-6"
Ceiling
AV-101
TP-1
Touch panel, north wall
4'-0"
Box
AV-101
CAM-1
PTZ camera, rear wall
7'-6"
Surface
AV-101
LD-1
Lobby display, 55 in. (box behind)
5'-6"
Box
AV-101
VC-1
Lobby volume control
4'-0"
Box
AV-101
ANT-A
Wireless mic antenna A
8'-0"
Surface
AV-101
ANT-B
Wireless mic antenna B
8'-0"
Surface
AV-101
ANT-C
Assistive listening antenna
9'-0"
Surface
AV-101
FRM-1
Fire alarm relay module (by FA sub)
5'-6"
Box
AV-101
SPK-L
Main loudspeaker, left
8'-6"
Surface
AV-102
SPK-R
Main loudspeaker, right
8'-6"
Surface
AV-102
A1 - A6
Ceiling loudspeaker, hall front zone
10'-0"
Ceiling
AV-102
B1 - B6
Ceiling loudspeaker, hall rear zone
10'-0"
Ceiling
AV-102
C1 - C4
Ceiling loudspeaker, lobby zone
10'-0"
Ceiling
AV-102
RACK EQUIPMENT SCHEDULE
TAG
RACK R1 EQUIPMENT
MAKE / MODEL
SW-1
Presentation switcher, HDBaseT in and out
Vellum VS-62T
DSP-1
12 x 8 audio processor
Corvane DX-128
AMP-1
4-channel 70 V amplifier
Stanridge CA-4250
AMP-2
2-channel amplifier, 8 ohm
Stanridge LA-2300
CP-1
Control processor
Arbiter C4
WMR-1
Dual wireless microphone receiver
Torvik DR-2
ALS-1
Assistive listening transmitter
Audenn T-72
ENC-1
Streaming encoder
Vellum EN-1
NSW-1
24-port PoE+ network switch
By owner
PP-1
24-port Cat 6 patch panel
Generic, T568B
PC-1
Rack PC
By owner
SHEET INDEX
SHEET
TITLE
AV-001
General notes, legend and device schedule
AV-101
Floor plan - AV devices and cable pathway
AV-102
Reflected ceiling plan - loudspeakers and pathway
AV-501
AV function block diagram
AV-502
Wiring details and rack elevation

--- page 2 of 5 ---
RIDGELINE
AV & ACOUSTICS
Lubbock, Texas
MESQUITE FLATS
COTTON COOPERATIVE
MEMBER HALL AV
4410 County Road 6300
Lubbock, TX
ISSUE
0
03/20/26
Permit
1
04/24/26
Addendum 1
2
05/29/26
Construction;
LD-1 relocated
Issued for construction.
Electrical sub: Double Mesa
Electric Co. (job 26-118)
DRAWN
R. Esposito
CHECKED
A. Gibson
PROJECT NO. RAV-2608
SCALE
3/16" = 1'-0"
FLOOR PLAN - AV
DEVICES & CABLE
PATHWAY
AV-101
MEMBER HALL
100
LOBBY
101
KITCHEN
108
STORAGE
109
AV CLOSET
110
CORRIDOR
111
PLATFORM +8"
R1
FB-1
WP-1
WP-2
PROJ-1
SCR-1
TP-1
CAM-1
LD-1
VC-1
ANT-A
ANT-B
ANT-C
FRM-1
SCREEN
2'-0"
8'-0"
2'-0"
8'-0"
6'-0"
8'-0"
6'-0"
8'-0"
6'-0"
4'-0"
2'-0"
22'-0"
2'-0"
60'-0"
24'-0"
28'-0"
7'-0"
2'-0"
3'-0"
7'-0"
5'-0"
10'-0"
2'-0"
8'-0"
4'-0"
13'-0"
3'-0"
12'-0"
1
1
2
3
4
5
KEYNOTES
Main J-hook pathway, 11'-0" AFF, 3'-0" off the north wall of the hall. Branches run square to the building lines as shown.
1
Rack R1. Cables drop into the top of the rack from the pathway directly above the rack.
2
1-1/4 in. EMT (by Division 26) down the north wall from the pathway, then level through the platform framing to FB-1. Allow 11'-0" vertical from pathway to platform
framing. Dry location. Solid line is conduit.
3
4 in. sleeve through hall east wall above ceiling, by Division 26, firestopped by AV contractor after the pull.
4
LD-1 shown in relocated position (Rev 2). Recessed box is behind the display.
5
0'
5'
10'
15'
20'
SCALE: 3/16" = 1'-0" (22x17 SHEET)
N
LEGEND
J-hook cable pathway above ceiling
Conduit in platform
AV device, see schedule on AV-001
Dimensions are to device and pathway centerlines.

--- page 3 of 5 ---
RIDGELINE
AV & ACOUSTICS
Lubbock, Texas
MESQUITE FLATS
COTTON COOPERATIVE
MEMBER HALL AV
4410 County Road 6300
Lubbock, TX
ISSUE
0
03/20/26
Permit
1
04/24/26
Addendum 1
2
05/29/26
Construction;
LD-1 relocated
Issued for construction.
Electrical sub: Double Mesa
Electric Co. (job 26-118)
DRAWN
R. Esposito
CHECKED
A. Gibson
PROJECT NO. RAV-2608
SCALE
3/16" = 1'-0"
REFLECTED CEILING
PLAN - LOUDSPEAKERS
& PATHWAY
AV-102
MEMBER HALL
100
LOBBY
101
KITCHEN
108
STORAGE
109
AV CLOSET
110
CORRIDOR
111
PLATFORM +8"
R1
A1
16 W
A2
16 W
A3
16 W
A4
16 W
A5
16 W
A6
16 W
B1
16 W
B2
16 W
B3
16 W
B4
16 W
B5
16 W
B6
16 W
C1
4 W
C2
4 W
C3
4 W
C4
4 W
SPK-L
SPK-R
2'-0"
10'-0"
12'-0"
12'-0"
12'-0"
12'-0"
6'-0"
12'-0"
6'-0"
9'-0"
11'-0"
11'-0"
6'-0"
3'-0"
7'-0"
5'-0"
12'-0"
16'-0"
9'-0"
3'-0"
LOUDSPEAKER NOTES
1.
Ceiling loudspeakers A1-A6, B1-B6 and C1-C4 are Harrow CS-6T on 70 V loops. Each loop runs from the rack to speaker 1 and then speaker to speaker in number
order. Last speaker in each loop has no outgoing cable.
2.
Solid green line is the loop between speakers, run in J-hooks at 11'-0" AFF, square to the building lines and straight from one speaker to the next.
3.
Number beside each speaker is the 70 V tap in watts.
4.
SPK-L and SPK-R are Harrow HX-12 at 8 ohms on wall brackets. Each has its own run from AMP-2. Center of cabinet 8'-6" AFF. Left and right are as seen from the
audience facing the screen.
5.
Devices other than loudspeakers are on AV-101.
0'
5'
10'
15'
20'
SCALE: 3/16" = 1'-0" (22x17 SHEET)
N
ZONE
QTY
TAP
LOAD
AMP-1
A
6
16 W
96 W
CH A
B
6
16 W
96 W
CH B
C
4
4 W
16 W
CH C

--- page 4 of 5 ---
RIDGELINE
AV & ACOUSTICS
Lubbock, Texas
MESQUITE FLATS
COTTON COOPERATIVE
MEMBER HALL AV
4410 County Road 6300
Lubbock, TX
ISSUE
0
03/20/26
Permit
1
04/24/26
Addendum 1
2
05/29/26
Construction;
LD-1 relocated
Issued for construction.
Electrical sub: Double Mesa
Electric Co. (job 26-118)
DRAWN
R. Esposito
CHECKED
A. Gibson
PROJECT NO. RAV-2608
SCALE
NONE
AV FUNCTION BLOCK
DIAGRAM
AV-501
RACK R1 - AV CLOSET 110
FB-1
Floor box, VT-1W inside
HDBT TX
MIC 1
MIC 2
DATA 1
WP-1
Wall plate, VT-1W
HDBT TX
MIC 1
MIC 2
WP-2
Rear counter, VT-1W
HDBT TX
LINE L
LINE R
VC-1
Corvane RW-1
REMOTE
FRM-1
FA relay module
CONTACT
ANT-A
Torvik paddle
ANT
ANT-B
Torvik paddle
ANT
CAM-1
PTZ camera
SDI OUT
LAN/PoE
SW-1
Vellum VS-62T
HDBT IN 1
HDBT IN 2
HDBT IN 3
HDMI IN 4
HDBT OUT A
HDBT OUT B
AUDIO OUT
RS-232
LAN
DSP-1
Corvane DX-128
IN 1
IN 2
IN 3
IN 4
IN 5
IN 6
IN 7
IN 8
IN 9
IN 10
IN 11
IN 12
CTRL IN 1
GPI 1
OUT 1
OUT 2
OUT 3
OUT 4
OUT 5
OUT 6
OUT 7
OUT 8
LAN
WMR-1
Torvik DR-2
ANT A
ANT B
OUT 1
OUT 2
ENC-1
Vellum EN-1
SDI IN
AUDIO IN
LAN
PP-1 / NSW-1
Patch panel ports, patched to switch
PP 1
PP 3
PP 5 (SPARE)
PP 6 (SPARE)
PP 2
PP 4
PC-1 (owner rack PC): HDMI to SW-1 IN 4, LAN to NSW-1
CP-1
Arbiter C4
COM 2
LAN
COM 1
RLY 1 UP
RLY 2 DOWN
RLY 3 STOP
AMP-1
Stanridge CA-4250, 70 V
IN A
IN B
IN C
IN D
CH A
CH B
CH C
CH D (SPARE)
AMP-2
Stanridge LA-2300
IN 1
IN 2
CH 1
CH 2
ALS-1
Audenn T-72
AUDIO IN
ANT
LD-1
Display with VR-1 receiver
HDBT RX
PROJ-1
Lumera PX-70U
HDBT
RS-232
LAN
SCR-1
Dalecrest LV control
WALL SW IN
TP-1
Arbiter 10 in. panel
LAN/PoE
ANT-C
ALS remote antenna
ANT
SPK-L
Harrow HX-12, 8 ohm
INPUT
SPK-R
Harrow HX-12, 8 ohm
INPUT
ZONE A - HALL FRONT, 6 x CS-6T
A1
A2
A3
A4
A5
A6
ZONE B - HALL REAR, 6 x CS-6T
B1
B2
B3
B4
B5
B6
ZONE C - LOBBY, 4 x CS-6T
C1
C2
C3
C4
C6A
C6A
C6A
22-2S
22-2S
22-2S
22-2S
22-2S
22-2S
22-4S
18-2
8X
8X
RG6
C6
C6
C6A
C6A
22-4S
22-4S
16-2
16-2
16-2
12-2
12-2
RG6
C6
C6
DSP-1 IN 9/10
CP-1 COM 2
NSW-1
PC-1
WMR-1 OUT 1
WMR-1 OUT 2
SW-1 AUDIO L
SW-1 AUDIO R
SPARE
SPARE
AMP-1 IN A
AMP-1 IN B
AMP-1 IN C
SPARE
AMP-2 IN 1
AMP-2 IN 2
ALS-1
ENC-1
NSW-1
DSP-1 IN 1
DSP-1 IN 2
DSP-1 OUT 8
NSW-1
SW-1 RS-232
NSW-1
DSP-1 OUT 1
DSP-1 OUT 2
DSP-1 OUT 3
SPARE
DSP-1 OUT 5
DSP-1 OUT 6
DSP-1 OUT 7
NOTES
1.
Red outline is a field device. Heavy colored lines are field cables; the tag on each
line is the cable code on AV-001.
2.
Boxed gray text is a rack interconnect, shop wired.
3.
FRM-1 closes a contact to GPI 1 on fire alarm; DSP-1 mutes all outputs on
closure.
4.
SCR-1 takes one cable carrying up, down and stop.
5.
LINE L and LINE R at WP-2 come from one stereo 3.5 mm jack.

--- page 5 of 5 ---
RIDGELINE
AV & ACOUSTICS
Lubbock, Texas
MESQUITE FLATS
COTTON COOPERATIVE
MEMBER HALL AV
4410 County Road 6300
Lubbock, TX
ISSUE
0
03/20/26
Permit
1
04/24/26
Addendum 1
2
05/29/26
Construction;
LD-1 relocated
Issued for construction.
Electrical sub: Double Mesa
Electric Co. (job 26-118)
DRAWN
R. Esposito
CHECKED
A. Gibson
PROJECT NO. RAV-2608
SCALE
NONE
WIRING DETAILS & RACK
ELEVATION
AV-502
1
MICROPHONE INPUT (FB-1, WP-1)
2
1
3
3-pin XLR female, on plate
(diagrammatic, see numbers on insert)
+
-
G
DSP-1 IN n
RED
BLACK
DRAIN
22-2S
Pin 2 is hot. Land the drain at both ends on microphone runs. Sleeve the drain at each end.
2
UNBALANCED SOURCE TO BALANCED INPUT (WP-2)
L or R
S (sleeve)
WP-2 plate
+
-
G
DSP-1 IN n
RED
BLACK
DRAIN
22-2S
Land the drain at the DSP end only. Cut it back and sleeve it at the plate. One cable for left, one for right; both black conductors
share the S terminal at the plate.
3
70 V LOUDSPEAKER LOOP
AMP-1
CH A / B / C
+
-
SPKR 1
+ IN
- IN
+ O
- O
SPKR 2
+ IN
- IN
+ O
- O
SPKR LAST
+ IN
- IN
+ O
- O
Red is + and black is - throughout. Keep polarity the same at every speaker. Loop out through the speaker's own terminals (+O, -O).
No wire nuts.
4
T568B, ALL CATEGORY CABLE
1
WHT/ORG
2
ORG
3
WHT/GRN
4
BLU
5
WHT/BLU
6
GRN
7
WHT/BRN
8
BRN
Both ends the same. C6A: bond the foil and drain to the shielded plug or jack at both ends.
TERMINATION NOTES
1.
8X runs: 50 ohm BNC compression plugs at both ends. RG6 for SDI: 75 ohm BNC compression plugs at both ends. RG6 for assistive listening: F compression plugs at both ends.
2.
C6A lands on shielded RJ45 plugs at the switcher and at the field transmitter, receiver or projector. C6 lands on PP-1 at the rack and on a Cat 6 jack in the box, or a plug where the device has no box (PROJ-1, CAM-1).
3.
RS-232, screen control and volume control conductors are not detailed here. Work them from the terminal layouts in the connection data submittal and the contractor's color standard.
4.
Microphone, line and control conductors land in removable screw plugs at the rack. Do not tin the conductors.
5.
Dress loudspeaker cable down one side of the rack and microphone, line, category and control cable down the other.
RACK R1 ELEVATION, 27 RU
BLANK / VENT
27
PP-1
26
NSW-1
25
CABLE MANAGER
24
WMR-1
23
ALS-1
22
VENT
21
CP-1
20
ENC-1
19
SW-1
18
17
VENT
16
DSP-1
15
DRAWER
14
13
PC-1
12
11
10
VENT
9
AMP-1
8
7
VENT
6
AMP-2
5
4
VENT
3
POWER
2
1
Front view. Field cables enter at the top.
```

## MFCC\_AV\_Plan\_Rev2.dxf

[Open the file](inputs/MFCC_AV_Plan_Rev2.dxf) · CAD drawing (DXF), 31 KB

```
Drawing with 110 objects on the layers 0, Defpoints, A-WALL, A-ROOM, A-PLATFORM, AV-PATH, AV-CONDUIT, AV-SPKR-LOOP, AV-DEVICE, AV-SPKR, AV-TEXT
Text in the drawing:
FB-1
WP-1
WP-2
PROJ-1
SCR-1
TP-1
CAM-1
LD-1
VC-1
ANT-A
ANT-B
ANT-C
FRM-1
SPK-L
SPK-R
A1
A2
A3
A4
A5
A6
B1
B2
B3
B4
B5
B6
C1
C2
C3
C4
R1
MEMBER HALL 100
LOBBY 101
KITCHEN 108
STORAGE 109
AV CLOSET 110
CORRIDOR 111
UNITS: INCHES, FULL SIZE.  PATHWAY AND DEVICES FROM AV-101 AND AV-102, REV 2, 05/29/26
```

## RFI\_AV-003\_answered.pdf

[Open the file](inputs/RFI_AV-003_answered.pdf) · PDF, 3 KB

```
REQUEST FOR INFORMATION
RFI no.
AV-003
Date sent
06/03/2026
Project
Mesquite Flats Cotton Cooperative, Member
Hall AV
Answer
needed
06/09/2026
From
Selam Day, Double Mesa Electric Co.
Job no.
26-118
To
Ronald Esposito, Ridgeline AV & Acoustics
Drawings
AV-101, AV-501, AV-502 (Rev 2)
Questions
1. Owner's facilities manager, Arthur Richardson, asked on the 06/02 walk for a spare network drop at the lectern and
another at the lobby display. The drawings show one data run at FB-1 and none at LD-1. Please confirm and give
patch panel ports.
2. Please confirm the LD-1 location on Rev 2 AV-101 (east wall of lobby) is final.
Response
1. Confirmed. Add one C6 run to FB-1 and one C6 run to LD-1. Land the FB-1 spare on PP-1 port 5 and the LD-1
spare on PP-1 port 6. At FB-1 use the second Cat 6 jack position in the box and mark it DATA 2. At LD-1 use a Cat 6
jack in the recessed box behind the display and mark it DATA 1. Route both with the other cables to the same device.
Leave both unpatched. The drawings will pick this up at record set.
2. Confirmed. Location on Rev 2 is final.
Answered by
Ronald Esposito
Date
06/08/2026
Change in
price
None. Within allowance per owner.
Change in
time
None
```

## Wire\_Shelf\_2026-06-08.csv

[Open the file](inputs/Wire_Shelf_2026-06-08.csv) · CSV table, 1 KB

| reel\_id | wire\_code | description | jacket | color | feet\_left | held\_for\_job | bin |
|---|---|---|---|---|---|---|---|
| W-0412 | 22-2S | 22/2 shld stranded | CMP | WHT | 410 |   | A2 |
| W-0388 | 22-2S | 22/2 shld stranded | CMP | WHT | 225 |   | A2 |
| W-0420 | 22-2S | 22/2 shld stranded | CMR | GRY | 870 |   | A2 |
| W-0431 | 22-4S | 22/4 OAS stranded | CMP | WHT | 340 |   | A3 |
| W-0299 | 18-2 | 18/2 unshld stranded | CMP | WHT | 120 |   | A3 |
| W-0405 | 18-2 | 18/2 FPLR solid | FPLR | RED | 640 |   | A3 |
| W-0440 | C6 | Cat 6 U/UTP | CMP | BLU | 610 |   | B1 |
| W-0441 | C6 | Cat 6 U/UTP | CMP | BLU | 1000 | 26-104 | B1 |
| W-0397 | C6 | Cat 6 U/UTP | CMR | BLU | 1000 |   | B1 |
| W-0436 | C6A | Cat 6A F/UTP | CMP | WHT | 310 |   | B2 |
| W-0351 | RG6 | RG-6 18AWG BC quad | CMP | WHT | 400 |   | C1 |
| W-0307 | RG6 | RG-6 CCS | CMR | BLK | 725 |   | C1 |
| W-0372 | 8X | RG-8X 50 ohm | CMP | WHT | 90 |   | C1 |
| W-0428 | 16-2 | 16/2 stranded | CMP | WHT | 380 |   | D1 |
| W-0415 | 16-2 | 16/2 stranded | CMR | GRY | 500 |   | D1 |
| W-0409 | 14-2 | 14/2 stranded | CMP | WHT | 215 |   | D1 |
| W-0433 | 12-2 | 12/2 stranded | CMP | WHT | 265 |   | D2 |
| W-0340 | 12-2 | 12/2 stranded direct burial | none | BLK | 150 |   | Yard |
