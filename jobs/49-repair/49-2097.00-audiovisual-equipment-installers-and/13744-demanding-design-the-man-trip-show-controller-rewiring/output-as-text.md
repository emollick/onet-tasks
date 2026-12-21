# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Man-Trip\_CL-8\_Wiring\_Drawings.pdf

[Open the file](output/Man-Trip_CL-8_Wiring_Drawings.pdf) · PDF, 115 KB

```
--- page 1 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
Rack layout, index and general notes
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 1 OF 9
DRAWN ________
CHECKED ________
RACK LAYOUT, INDEX AND GENERAL NOTES
RAILS AND CONTROLLER, SEEN FROM THE WIRING SIDE (NOT TO SCALE)
RACK 1, the 3 RU opening left by the SM-16 and the space behind and below it
U1   CL-8 SHOW CONTROLLER
1 RU x 9.5 in. Same height in the rack as the SM-16. Rear panel: sheet 8
Keep it out of the rising heat of A1 and A2.
104 °F was measured here; the bank limits on
sheet 3 use that figure.
RAIL 1   power, fuses, relays
PE1 PE2 PE3 PE4
PS1
DR-120-24
24 V 5 A
PS2
DR-30-12
12 V 2 A
F1
2 A
F2
1 A
F3
2 A
F4
1 A
F5
2 A
F6
2 A
FR1
RL-4P24D
fire relay
FR2
RL-1M
inhibit
BR1
RL-1M
beacon
SR1
RL-2P24A
sign
Leave a gap each side of PS1 and PS2 for air. PE terminals clamp to the rail.
RAIL 2   terminal strip XT2, TB-G terminals 1 to 50
1
2
3
X1
4
5
C1
6
C2
7
8
9
10 11 12 13 14 15 16
0 V (7-16)
17 18 19
MAIN
20 21 22 23 24
CONTROL
25
PX1
26 27
WORK
28 29
LT3–
30 31 32 33
SAFE
34 35 36
COILS –
37 38
MAIN
39 40 41
LIGHTS
42 43 44
FIRE
45 46
AUD
47 48 49 50
SPARE
Side A is the upper row of clamps, for field cables. Side B is the lower row, for rack wiring. Every clamp is drawn on sheet 7.
24 VAC sits at the left end and audio at the right end. Keep their wires apart on the way to the CL-8.
Existing and staying: A1, A2, outlet strip, XT1, PL1, all field cables. Coming out: SM-16 and its cord, JP1, JP2.
SHEETS
Sheet
Title
Covers
1
Rack layout, index and notes
Where things sit, rules, symbols
2
Power, fuses and earth
Cords, PS1, PS2, F1-F6, 0 V, +24 V, +12 V
3
CL-8 sink outputs
W02-W11. Valves, lock, lights, fog, beacon
4
CL-8 inputs, inhibit and serial
W13-W20, W25
5
Fire alarm, house lights, fan, sign
W01, W12, W21
6
Audio
W22, W23, W24, A1 mute
7
Terminal strip XT2, every clamp
Wire from this
8
CL-8 plugs and relay sockets, every clamp
Wire from this
9
Settings, order of work and tests
Work through this on the night
WIRE COLOURS, NEW WIRE
Colour
Use
Red 18
+24 V DC
Orange 18
+12 V DC
Black 18
0 V
Blue 18
24 VAC from LP-2. Not for anything DC
White 22
CL-8 outputs and inputs, audio signal, A1 mute
Black 22
Audio ground, INH–, A1 mute ground
Green 18
Earth. Shelf has no green: strip the third IEC cord for it
DRAWING KEY
W04 RED
Existing conductor, cable number and colour
N32
New wire. Same number in the workbook. Label both ends
Terminal. XT2-35B means terminal 35, side B
Joined. Lines that cross without a dot are not joined
D1-D4
1N4004. The band is the + end, every time
NOTES
1.
XT2 is new. XT1 is the existing rack strip; only XT1-1 is used and its two wires
stay put.
2.
One wire per clamp, ferruled. The exceptions are marked 2 LEADS on sheets 7
and 8: crimp those in one twin ferrule.
3.
No fire alarm wire goes to the CL-8. W21 runs the coil of FR1. The INH terminals
get a contact of FR2 instead.
4.
CLA and CLB on the CL-8 stay empty. Each coil has its own diode. Tied to +24 V
they would join the fog remote and the 12 V lights to the 24 V bus, and could start
fog or part-hold FR1 whenever PS1 is off.
5.
Never land an output 2– or 1– on ground. The CL-8 drives both legs.
 
6.
The –V of PS1 and PS2 must be joined (N25, N26). The 12 V lights return through
the CL-8, so they do not work without it.
7.
Do not bond 0 V to earth anywhere else. It is already tied to the rack through the
A2 input sleeve (W23).
8.
PIR1 stays on +12 V; it is rated 16 V maximum. BM1 and BM2 move to +24 V so
the beacon starting cannot dip them.
9.
Not on the shelf list: a bracket for the half-width CL-8. Check what came in its box.
If nothing did, the empty SM-16 case bolted back in makes a 3 RU shelf.
10. Two rails at about 4 in. centres need about 8 in. of clear height on the rear rack
rails. The survey does not give it. Check before bench-building.

--- page 2 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
Power, fuses and earth
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 2 OF 9
DRAWN ________
CHECKED ________
POWER, FUSES AND EARTH
RACK OUTLET
STRIP
existing
LP-1 #14
PS1
DR-120-24
24 VDC 5 A
L
CORD 1 BLK
N
CORD 1 WHT
GRN
PE1
N01  GRN 18
EARTH
PS2
DR-30-12
12 VDC 2 A
L
CORD 2 BLK
N
CORD 2 WHT
GRN
PE2
N02  GRN 18
EARTH
rail
PE3
N03  GRN 18
CL-8 P1 EARTH
PE4
N04  GRN 18
Rack frame bolt
+V
N05  RED 18
+24 V MAIN  XT2-17 to 19
–V
XT2-17B
N06
F1  2 A
XT2-18B
N07
F2  1 A
XT2-19B
N08
F3  2 A
XT2-18A
N09
F4  1 A
N10
+24 V CONTROL
XT2-20 to 24
N11
21B
CL-8 P1 +24
N12
22B
CL-8 P5 CM1
N13
23B
CL-8 P6 CM2
N14
24B
BR1 A1, beacon relay coil (sheet 3)
W17, W18 BRN BM1 and BM2 supply, on 20A and 21A (sheet 4)
N15  RED 18
XT2-42B, fire alarm loop feed. Sheet 5
N16  RED 18
FR1-10. Out on FR1-6 to XT2-30, +24 V SAFE: ML1, SV1, SV2. Sheet 5
N18  RED 18
XT2-26B, work lights LT3A and LT3B. Sheet 3
+V
N19  ORG 18
+12 V MAIN  XT2-37, 38
XT2-37B
N20
F5  2 A
XT2-38B
N21
F6  2 A
N22  ORG 18
BR1-11, beacon relay contact. Sheet 3
N23  ORG 18
XT2-39B, +12 V LIGHTS (XT2-39 to 41): LT1, LT2, PIR1, and SGN through SR1
–V
N25
N26
0 V BUS
XT2-7 to 16
7B
8B
9B
N27
CL-8 P1 0V
10B
N28
CL-8 P2 0VA
11B
N29
CL-8 P3 0VB
12B
N30
FR1-13 coil –
13B
N31
FR2-A2 coil –
field returns on 7A-16A, 14B, 15B
(sheets 3, 4, 5 and 7)
Fuse
Size
Feeds
Load, A
F1
2 A
+24 V control: CL-8, inputs, beams, beacon relay coil
0.73
F2
1 A
Fire alarm loop, FR1 and FR2 coils
0.053
F3
2 A
+24 V SAFE through FR1: ML1, SV1, SV2
1.13
F4
1 A
Work lights LT3A, LT3B
0.46
F5
2 A
Beacon BL1
0.90
F6
2 A
+12 V: LT1, LT2, SGN, PIR1
0.82
NOTES
1.
PS1 carries 2.4 A of its 5 A with everything on. PS2 carries 1.72 A of its 2 A with
everything on, 1.37 A in the show.
2.
F1-F6 stay out until sheet 9, steps 8 and 10, call for them.
3.
PS1 and PS2 earth screw: the data sheet does not show one. If there is none, leave
N01 or N02 off; the rail is still earthed.

--- page 3 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
CL-8 sink outputs: valves, lock, lights, fog, beacon
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 3 OF 9
DRAWN ________
CHECKED ________
CL-8 SINK OUTPUTS: VALVES, LOCK, LIGHTS, FOG, BEACON
FIELD DEVICE
XT2 STRIP: side A is the field side, side B the rack side
CL-8  U1
P2, SINK BANK A
P3, SINK BANK B
SV1 shaker valve
24 VDC 10 W
W04 RED
XT2-32A
W04 BLK
XT2-35A
32B
D2
+24 V SAFE, bar XT2-30 to 33, from FR1-6 on N17
35B
N32  WHT 22
Q1
SV1 shaker
0.417 A
LT3A
Work lights, left rib
W08 RED
XT2-26A
W08 BLK
XT2-28A
LT3B
Work lights, right rib
W10 RED
XT2-27A
W10 BLK
XT2-29A
bar 26-27
N18  RED 18
+24 V from F4, on 26B
bar 28-29
N33  WHT 22
28B
Q2
LT3A + LT3B
0.463 A
LT1 cage light
12 VDC 4.2 W
W06 RED
XT2-39A
+12 V LIGHTS, bar XT2-39 to 41, from F6 on N23
W06 BLK
field wire straight onto the plug
Q3
LT1 cage light
0.350 A
BL1 beacon
12 VDC 10.8 W
W02 RED
W02 BLK
XT2-7A
BR1  RL-1M24D
14
11
N22  ORG 18
+12 V from F5
coil
A1 +
A2 –
N14
XT2-24B, +24 V
N34  WHT 22
Q4
beacon relay coil
0.016 A
ML1 gate lock
24 VDC 0.30 A
W03 RED
XT2-31A
W03 BLK
XT2-34A
31B
D1
+24 V SAFE, bar XT2-30 to 33, from FR1-6 on N17
34B
N35  WHT 22
Q5
ML1 gate lock
0.300 A
SV2 air blast
24 VDC 10 W
W05 RED
XT2-33A
W05 BLK
XT2-36A
33B
D3
+24 V SAFE, bar XT2-30 to 33, from FR1-6 on N17
36B
N36  WHT 22
Q6
SV2 air blast
0.417 A
LT2 cap lamps
12 VDC 3.6 W
W07 RED
XT2-40A
+12 V LIGHTS, bar XT2-39 to 41, from F6 on N23
W07 BLK
field wire straight onto the plug
Q7
LT2 cap lamps
0.300 A
FG1 fog machine
Remote, 15 VDC 5 mA
W11 RED
REM +
field wire straight onto the plug
Q8
FG1 fog
0.005 A
W11 BLK
REM –
XT2-9A
0 V bus
0VA
N28  BLK 18
XT2-10B, 0 V bus
0VB
N29  BLK 18
XT2-11B, 0 V bus
CLA
CLA: NO WIRE. See sheet 1, note 4
CLB
CLB: NO WIRE. See sheet 1, note 4
BANK LOAD CHECK
At 104 °F
Bank A
Bank B
Limit, guide Fig. 5
1.20 A
1.20 A
Show peak, 3:20
0.90 A
1.02 A
Both peaks are at the roof fall. Bank B does not reach its
limit until the closet is at 120 °F.
Never hold Q1, Q2, Q3 and Q4 on together from the
test page: that is 1.25 A on bank A. The show never
does it.
OLD OUTPUT TO NEW, BANK A
SM-16
CL-8
OUT6
Q1
OUT10 + OUT12
Q2
OUT8
Q3
OUT3
Q4
OLD OUTPUT TO NEW, BANK B
SM-16
CL-8
OUT5
Q5
OUT7
Q6
OUT9
Q7
OUT13
Q8
OUT1 + OUT14 = K1. OUT2 = K2. See sheet 5.
OUT4, 11, 15 and 16 were not in use.
W09 (canary, removed 2014): cut back, cap with
heat-shrink, label W09 SPARE. It lands nowhere.
NOTES
1.
Diode band goes to the + terminal: 31B, 32B, 33B. The plain end shares a twin ferrule with the N wire at 34B, 35B, 36B. A diode the wrong way round is a dead short.
2.
+24 V SAFE goes dead when the fire relay drops out, so the gate frees and both air valves shut whatever the CL-8 is doing.
3.
LT3A and LT3B were OUT10 and OUT12. Every cue in MT-07 moves them together, so they share Q2.

--- page 4 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
CL-8 inputs, inhibit and serial
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 4 OF 9
DRAWN ________
CHECKED ________
CL-8 INPUTS, INHIBIT AND SERIAL
CL-8  U1
FIELD DEVICE
SET TO
ACTIVE WHEN
P5
CM1
N12  RED 18
+24 V CONTROL  XT2-22B
START
green button, N.O.
W13 WHT
I1
START
W13 BLK
XT2-10A
0 V bus
N.O.
pressed
STOP
red mushroom, N.C.
W14 WHT
I2
STOP
W14 BLK
XT2-11A
0 V bus
N.C.
pressed (opens)
PX1 gate sensor
2-wire, 10-30 VDC
W15 BRN
XT2-25A
N37
25B
W15 BLU
XT2-12A
0 V bus
I3
PX1
N.O.
gate closed
R1 4.7K
R2 4.7K
XT2-24A
+24 V CONTROL
PIR1 occupancy
9-16 VDC, contact N.C.
opens for 3 s on motion
W16 WHT
I4
PIR1
N.C.
someone in the cage (contact opens)
W16 GRN
XT2-14A
0 V bus
W16 RED
XT2-41A
+12 V LIGHTS. Never +24 V
W16 BLK
XT2-13A
0 V bus
P6
CM2
N13  RED 18
+24 V CONTROL  XT2-23B
BM1 entry beam
NPN, 10-30 VDC
mode switch D.ON, leave it
W17 BLK
I5
BM1
N.O.
beam blocked
W17 BRN
XT2-20A
+24 V CONTROL (was +12 V)
W17 BLU
XT2-15A
0 V bus
BM2 exit beam
NPN, 10-30 VDC
mode switch D.ON, leave it
W18 BLK
I6
BM2
N.O.
beam blocked
W18 BRN
XT2-21A
+24 V CONTROL (was +12 V)
W18 BLU
XT2-16A
0 V bus
AP1 air pressure
85 psi, N.O.
W19 WHT
I7
AP1
W19 BLK
XT2-14B
0 V bus
N.O.
air at pressure
KEY1 enable key
N.O.
W20 WHT
I8
KEY1
W20 BLK
XT2-15B
0 V bus
N.O.
key on
P7 INHIBIT
INH+
N40  WHT 22
INH–
N41  BLK 22
FR2
11
14
N.O.
FR2 is held in while the fire panel is normal, so this
contact is closed and the show may run. It opens
on an alarm. Coil: sheet 5.
J3 on N.C. and SW1-1 ON (CLEAR).
W21 does not come to these terminals.
P9 SERIAL TO PROJECTOR
TX
W25 WHT
pin 2 RXD
RX
W25 GRN
pin 3 TXD
G
W25 BLK
pin 5 GND
PJ1 DB-9, existing
Set P9 to 19200, 8, N, 1.
Factory is 9600. The projector is already at 19200.
Cut the DB-9 off W25 at the rack end only.
NOTES
1.
All eight inputs switch to 0 V, as they did on the SM-16, so both commons go to +24 V. Current runs from CM through the input to the field contact.
2.
R1 and R2 are there for PX1. Alone, the CL-8 input passes 3.6 mA and the sensor needs 5; gate open, its 1.7 mA leak sits in the undefined band. With the pair across XT2-24A and
25A: 11 mA closed, input at 3 V and 0.4 mA open. Do not use one 1.0K: it would run at 0.33 W on a 1/4 W part.
3.
I1 to I8 filters stay at 20 ms.

--- page 5 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
Fire alarm, house lights, fan, sign
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 5 OF 9
DRAWN ________
CHECKED ________
FIRE ALARM, HOUSE LIGHTS, FAN, SIGN
A. FIRE ALARM LOOP, 24 VDC (shown with no power; panel normal holds FR1 and FR2 in)
+24 V
F2  1 A
N15  RED 18
XT2-42
W21 RED
FA-CR, by Gauley. Do not open
C
NC
W21 BLK
XT2-43, 44
N38
N39
FR1
14 +
13 –
FR2
A1 +
A2 –
D4
N30
N31
XT2-12B
XT2-13B
53 mA at 24 VDC through the Gauley contact (rated 1 A at 30 VDC). It opens on any alarm, on a broken
W21, or if PS1 or F2 fails. FR1 and FR2 drop out every time, with or without the CL-8.
FR2 contact 11-14 goes to CL-8 INH (sheet 4) so the show is also abandoned and does not pick up
again when the panel resets.
FR1 CONTACTS, RL-4P24D
Pole
COM
NC
NO
Panel normal, FR1 in
Alarm, FR1 out
1
9
1
(5)
K1 in the CL-8 decides
9-1 closes. House lights on
2
10
(2)
6
+24 V SAFE live
10-6 opens. Gate freed, SV1 and SV2
shut
3
11
3
(7)
A1 plays
11-3 closes. A1 muted, all four
channels
4
12
4
8
Shaker audio passes
A2 cut off from the CL-8 and
grounded
( ) = leave empty
B. LP-2 CONTROL CIRCUIT, 24 VAC (live whenever LP-2 is on, even with the rack unplugged)
X1
X2
W01 RED on XT2-1A. Bar XT2-1 to 3
W01 GRN on XT1-1 (not moved)
XT2-1B
N42  BLU 18
P4 K1 C
P4 K1 NC
CL-8 K1
N45  BLU 18
XT2-3A
N44  BLU 18
9
1
FR1 pole 1
N46  BLU 18
XT2-4, 5
W01 BLK, from 4A
C1
C1 HOUSE LIGHTS
in LP-2. On when K1 is off
N47  BLU 18  from 5B
SR1
13
14
N48  BLU 18
SR1 SIGN RELAY, 24 VAC coil
follows the house lights
XT2-2B
N43  BLU 18
P4 K2 C
P4 K2 NO
CL-8 K2
N49  BLU 18
XT2-6
W01 WHT, from 6A
C2
C2 DRIFT FAN
in LP-2. On when K2 is on
XT2-2A
PL1 lead 1, moved from TB1-1
PL1
PL1 lead 2, stays on XT1-1
RACK PILOT LAMP
K1 N.O., K2 N.C., FR1-5 and SR1-5, 8, 4, 12 stay empty.
C. SIGN, 12 VDC
+12 V LIGHTS
XT2-40B
N24  ORG 18
9
1
SR1
W12 RED
SGN
0.15 A
W12 BLK
XT2-8A
House dark: SR1 drops, sign lights. House up: sign out. Same as OUT14
in every cue, and in an alarm.
D. +24 V SAFE
+24 V
F3  2 A
N16
10
6
FR1 pole 2
N17
XT2-30A. Bar 30 to 33
31 ML1     32 SV1     33 SV2. Return side: sheet 3
E. WHAT EACH STATE DOES
House
Gate
Sound
Sign
Idle
on
free
off
off
Show, 2:00
off
locked
on
on
ALARM
ON
FREE
OFF
off
No rack power
ON
FREE
OFF
off
Why W21 does not go to INH
INH is read by software
It is not read for about 40 s at start-up, in PROGRAM mode, or during a show upload. Outputs then stay as they are.
As shipped it works backwards
Factory J3 (N.O.) stops the unit while the contact is closed, which is the panel-normal state.
As shipped it would hold, not release
Factory SW1-1 (HOLD) freezes the outputs: lights down, gate locked.
PAGING: with FR1 pole 3 on the A1 MUTE screws, the attendants' microphone is dead during an alarm and whenever PS1 is off.
On the SM-16 it stayed live. The trade was made so that A1 is silent for certain. The memo tells the museum.
24 VAC never goes through FA-CR, and no 24 VAC wire lands beyond XT2-6.

--- page 6 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
Audio
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 6 OF 9
DRAWN ________
CHECKED ________
AUDIO
CL-8  U1
P8 AUDIO
OUT 1 = LEFT = TRACK A
voice and effects
OUT 2 = RIGHT = TRACK B
28 Hz, shaker only
1+
1–
G
2+
2–
G
A1  CORVANE CX-4
W22 RED
+
W22 BLK
–
W22 DRN
G
CH1 LINE IN, balanced
Trim –8 dB (was –14)
SP1, SP2
cage
CH2 mic: –30 dB, leave it
SP3 to SP6
queue room, paging only
CH2 line trim: –20 dB, leave it
MUTE
G
mute screws (empty today)
FR1, shown dropped out (alarm)
11
3
pole 3 N.C.
N53  WHT 22
N54  BLK 22   twist
N50  WHT 22
8
N.O.
4 N.C.
12
pole 4
NO WIRE. Never ground 2–
N51  BLK 22
XT2-45
45B
N52  BLK 22
XT2-46B
bar 45-46
A2  CORVANE MX-1
RCA tip
W23 RED
RCA sleeve
W23 BLK + DRN, twisted together, on 45A
Gain 0 dB, full up
(was –12 dB)
TX1, TX2
cage floor
W24, QUEUE ROOM LOOP
Not used now. Leave its plug in A1 CH2. At the rack end twist RED, BLK and
DRN together, cap with heat-shrink and label W24 QUEUE ROOM LOOP,
SPARE. Tied together it cannot hum.
A repeating player with a line output can be put on this cable later without
touching anything else. A1 CH2 trim then needs setting for that player.
LEVELS
Path
SM-16 full scale
CL-8 full scale
Change
Was
Set to
Result
A1 CH1, balanced
3.88 V (+14 dBu)
2.00 V (+8.2 dBu)
–5.8 dB
–14 dB
–8 dB
+0.2 dB
A2, one leg
3.88 V (+14 dBu)
1.00 V (+2.2 dBu)
–11.8 dB
–12 dB
0 dB
+0.2 dB
Both end within a quarter of a decibel of today, which nobody can hear or feel.
NOTES
1.
CL-8 plays one stereo file at a time. Left and right are both taken by the cage, so nothing is left for track C.
2.
No idle file. It would come out of the cage speakers or the floor.
3.
Track B must never reach A1 and track A must never reach A2. Neither amp has a filter.
4.
A2 has no gain in hand. If the floor feels weak, check the file was not turned down.
NOTES
1.
Keep W22, W23 and N50 to N54 away from the blue 24 VAC wires.
2.
If the floor hums at idle, pull W25 off P9. If the hum stops, it is coming in
through the projector ground; report it.

--- page 7 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
Terminal strip XT2, every clamp
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 7 OF 9
DRAWN ________
CHECKED ________
TERMINAL STRIP XT2, EVERY CLAMP
SIDE A, FIELD
1
W01 RED
LP-2 T1-X1
N42
P4 K1 C
2
PL1 lead 1
pilot lamp, 24 VAC
N43
P4 K2 C
3
N44
FR1 9
empty
4
W01 BLK
LP-2 C1 coil A1
N45
P4 K1 NC
5
N46
FR1 1
N47
SR1 13
6
W01 WHT
LP-2 C2 coil A1
N49
P4 K2 NO
7
W02 BLK
BL1 beacon –
N25
PS1 –V
8
W12 BLK
SGN sign –
N26
PS2 –V
9
W11 BLK
FG1 fog machine REM –
N27
P1 0V
10
W13 BLK
START C
N28
P2 0VA
11
W14 BLK
STOP C
N29
P3 0VB
12
W15 BLU
PX1 gate prox –
N30
FR1 13
13
W16 BLK
PIR1 –
N31
FR2 A2
14
W16 GRN
PIR1 C
W19 BLK
AP1 air pressure C
15
W17 BLU
BM1 entry beam 0 V
W20 BLK
KEY1 show enable C
16
W18 BLU
BM2 exit beam 0 V
empty
17
N05
PS1 +V
N06
F1 LINE
18
N09
F4 LINE
N07
F2 LINE
19
empty
N08
F3 LINE
20
W17 BRN
BM1 entry beam +
N10
F1 LOAD
21
W18 BRN
BM2 exit beam +
N11
P1 +24
22
empty
N12
P5 CM1
23
empty
N13
P6 CM2
24
R1 + R2
one end
N14
BR1 A1
25
W15 BRN
PX1 gate prox +
R1 + R2
other end
N37
P5 I3
24 VAC X1
C1 HOUSE
0 V
+24 V MAIN
+24 V CONTROL
C2 FAN
PX1 / I3
SIDE B, RACK (labels above this line)
26
W08 RED
LT3A work lights L +
N18
F4 LOAD
27
W10 RED
LT3B work lights R +
empty
28
W08 BLK
LT3A work lights L –
N33
P2 Q2
29
W10 BLK
LT3B work lights R –
empty
30
N17
FR1 6
empty
31
W03 RED
ML1 gate lock +
D1
BAND end
32
W04 RED
SV1 shaker valve coil
D2
BAND end
33
W05 RED
SV2 air blast valve coil
D3
BAND end
34
W03 BLK
ML1 gate lock –
N35
P3 Q5
D1
plain end
35
W04 BLK
SV1 shaker valve coil
N32
P2 Q1
D2
plain end
36
W05 BLK
SV2 air blast valve coil
N36
P3 Q6
D3
plain end
37
N19
PS2 +V
N20
F5 LINE
38
empty
N21
F6 LINE
39
W06 RED
LT1 cage light +
N23
F6 LOAD
40
W07 RED
LT2 cap lamps +
N24
SR1 9
41
W16 RED
PIR1 +
empty
42
W21 RED
FA-CR C
N15
F2 LOAD
43
W21 BLK
FA-CR NC
N38
FR1 14
44
empty
N39
FR2 A1
45
W23 BLK + DRN
A2 RCA sleeve
N51
P8 G (2)
46
empty
N52
FR1 4
47
spare
48
spare
49
spare
50
spare
+24 V WORK LTS
WORK LTS –
+24 V SAFE
+12 V MAIN
+12 V LIGHTS
FIRE LOOP RETURN
AUDIO GND
ML1 –
SV1 –
SV2 –
FIRE LOOP FEED
SPARE
Heavy bar = jumper bar fitted. No bar across 3-4, 5-6, 6-7, 16-17, 19-20, 24-25, 25-26, 27-28, 29-30, 33-34, 38-39, 41-42, 42-43, 44-45.
Yellow = 2 LEADS in one twin ferrule (R1 + R2 at 24A and W23 BLK + DRN at 45A also share one). Black = existing cable, blue = new wire. N wires
show the far end.
Bars, 10-way: one whole for 7-16. Cut the rest: 5+4 / 3+3+2 / 3+2+2 / 2+2+2. Five bars used, one left. Cut ends clean so neighbours cannot touch.

--- page 8 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
CL-8 plugs and relay sockets, every clamp
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 8 OF 9
DRAWN ________
CHECKED ________
CL-8 PLUGS AND RELAY SOCKETS, EVERY CLAMP
CL-8 REAR PANEL, PLUGS FITTED. Each label shows the wire and where its other end goes
CL-8
P5 INPUTS
CM1
N12
XT2-22B
I1
W13 WHT
START N.O.
I2
W14 WHT
STOP N.C.
I3
N37
XT2-25B
I4
W16 WHT
PIR1 NC
P6 INPUTS
CM2
N13
XT2-23B
I5
W17 BLK
BM1 output
I6
W18 BLK
BM2 output
I7
W19 WHT
AP1 N.O.
I8
W20 WHT
KEY1 N.O.
P7 INH
INH+
N40
FR2-11
INH–
N41
FR2-14
J3
N.C.
P8 AUDIO
1+
W22 RED
A1 +
1–
W22 BLK
A1 –
G
W22 DRN
A1 G
2+
N50
FR1-8
2–
NO WIRE
G
N51
XT2-45B
P9 SERIAL
TX
W25 WHT
PJ1 DB-9 pin 2
RX
W25 GRN
PJ1 DB-9 pin 3
G
W25 BLK
PJ1 DB-9 pin 5
P1 POWER
+24
N11
XT2-21B
0V
N27
XT2-9B
EARTH
N03
PE3 B
P2 SINK A
CLA
NO WIRE
Q1
N32
XT2-35B
Q2
N33
XT2-28B
Q3
W06 BLK
LT1 –
Q4
N34
BR1-A2
0VA
N28
XT2-10B
P3 SINK B
CLB
NO WIRE
Q5
N35
XT2-34B
Q6
N36
XT2-36B
Q7
W07 BLK
LT2 –
Q8
W11 RED
FG1 REM +
0VB
N29
XT2-11B
P4 RELAYS
K1 NC
N45
XT2-4B
K1 C
N42
XT2-1B
K1 NO
NO WIRE
K2 NC
NO WIRE
K2 C
N43
XT2-2B
K2 NO
N49
XT2-6B
ETH
SW1
1
ON
2
OFF
3
OFF
4
OFF
RELAY SOCKETS, as numbered in the device data
FR1  RL-4P24D, FIRE RELAY
1
N46
XT2-5A
2
empty
3
N54
A1 G (mute)
4
N52
XT2-46B
NC
5
empty
6
N17
XT2-30A
7
empty
8
N50
P8 2+
NO
9
N44
XT2-3A
10
N16
F3 LOAD
11
N53
A1 MUTE
12
W23 RED
A2 RCA tip
COM
13 –
N30
XT2-12B
14 +
N38
XT2-43B
COIL
D4 goes across 13 and 14, band on 14. 2 LEADS in each clamp.
SR1  RL-2P24A, SIGN RELAY
1
W12 RED
SGN +
4
empty
NC
5
empty
8
empty
NO
9
N24
XT2-40B
12
empty
COM
13
N47
XT2-5B
14
N48
XT1-1
COIL
24 VAC coil, no polarity, no diode
FR2 RL-1M, INHIBIT
A1 +
N39
XT2-44B
A2 –
N31
XT2-13B
11
N40
P7 INH+
12
empty
14
N41
P7 INH–
BR1 RL-1M, BEACON
A1 +
N14
XT2-24B
A2 –
N34
P2 Q4
11
N22
F5 LOAD
12
empty
14
W02 RED
BL1 +
FUSES AND SUPPLIES, RAIL 1
Fuse
LINE
LOAD
F1
2 A
N06 XT2-17B
N10 XT2-20B
F2
1 A
N07 XT2-18B
N15 XT2-42B
F3
2 A
N08 XT2-19B
N16 FR1-10
F4
1 A
N09 XT2-18A
N18 XT2-26B
F5
2 A
N20 XT2-37B
N22 BR1-11
F6
2 A
N21 XT2-38B
N23 XT2-39B
Terminal
Wire
PS1
+V
N05 XT2-17A. Second +V empty
PS1
–V
N25 XT2-7B. Second –V empty
PS2
+V
N19 XT2-37A
PS2
–V
N26 XT2-8B
XT1-1 (existing strip): W01 GRN and PL1 lead 2 stay. Add N48 to SR1-14.
K1 and K2 carry 24 VAC. Do not swap the P4 plug with any other.

--- page 9 of 9 ---
MAN-TRIP EXHIBIT, KETTLE RUN MINE MUSEUM
Settings, order of work and tests
ELK CITY STAGE
Supersedes 99-114 E-2 and E-3 Rev C
DWG  MT-CL8
DATE  08-25-26
REV  0
SHEET 9 OF 9
DRAWN ________
CHECKED ________
SETTINGS, ORDER OF WORK AND TESTS
SETTINGS. Red = change
Item
As found
Set to
CL-8 J3
N.O.
N.C.
CL-8 SW1-1
OFF
ON (CLEAR)
CL-8 SW1-2, 3, 4
OFF
OFF
Inputs I2, I4
N.O.
N.C.
Inputs I1, I3, I5-I8
N.O.
N.O.
Input filters
20 ms
20 ms
Serial P9
9600 8-N-1
19200 8-N-1
Idle file
None
None
A1 CH1 trim
–14 dB
–8 dB
A2 gain
–12 dB
0 dB, full up
A1 CH2 trim
–20 dB
–20 dB
A1 CH2 mic level
–30 dB
–30 dB
PJ1 RS-232 speed
19200
19200
BM1, BM2 switch
D.ON
D.ON
ML1 strap
24 V
24 V
BEFORE THE NIGHT, ON THE BENCH
1.
Build both rails from sheets 7 and 8. Label both ends of every N
wire. Buzz out each one.
2.
Check D1-D4 on the meter diode range before any coil is
connected. Red lead on 34, 35 or 36 and black on 31, 32 or 33:
about 0.6 V. Swapped: open. Once a coil is landed this can no
longer be seen, and a reversed diode will blow the CL-8 output.
3.
Put a temporary link across XT2-42 and 43 to stand in for the
panel. Power up with F2 in: FR1 and FR2 pull in. Open the link:
both drop.
4.
With the CL-8 off: set J3 and SW1. Power it with P2, P3, P4
unplugged, then load the show file, input setup and serial setup
at 192.168.1.80.
5.
Take the link off. Pack: laptop, Ethernet lead, meter, work light,
spare fuses, these sheets.
ON THE NIGHT
1.
Photograph the SM-16 wiring. Check every label against the workbook.
2.
Isolate. Rack strip off at LP-1 #14. LP-2 breaker that feeds T1 off (number not on the
drawings): the house lights in 101, 102 and 103 go out. Unplug FG1. Shut and bleed the air
to SV1 and SV2. Meter TB1-1 to XT1-1: 0 VAC before you touch TB1.
3.
Leave the fire panel in service and leave the Gauley module shut. Lift W21 at the SM-16 end
only.
4.
Lift every wire. Take out the SM-16, its cord, JP1 and JP2. Cut the DB-9 off W25 at the rack
end. Cap W09, tie off W24.
5.
Fit the rails and CL-8. PE4 to the rack frame. Fuses out; P2, P3, P4 unplugged. Land all field
wires from sheets 7 and 8.
6.
Meter, no power. XT2-42 to 43: under 1 ohm. 42 to 7: 450 to 650 ohm, the relay coils. 17 to 7
and 37 to 7: not a short. 1 to 7: open. 31 to 34: about 81 ohm. 32 to 35 and 33 to 36: about
58 ohm.
7.
Set A1 CH1 trim and A2 gain right down. Plug in both cords, strip on. XT2-17 to 7: 24 V.
XT2-37 to 7: 12 V.
8.
Fit F2: FR1 and FR2 pull in. Fit F1 and F6: RUN flashes, then is steady after about 40 s. The
sign lights; that is right while LP-2 control is off.
9.
Set PROGRAM from the web page. Check all eight inputs on the I/O page with the list at
right.
10. Strip off. Plug in P2, P3, P4. Fit F3, F4 and F5. Air on, FG1 in, LP-2 control breaker on:
house lights up and PL1 lit with the rack still dead. Strip on, wait for steady RUN.
11. PROGRAM, nobody in the cage. One output at a time: Q1 to Q8, K1, K2, against the list at
right. Then K1 and Q7 on, and switch Q4: the beacon must start on PS2 with the cap lamps
and sign lit. Try it five times.
12. All outputs off. Back to RUN. Set A1 CH1 to –8 dB and A2 to 0 dB. Page through the
microphone. Run two full shows, one watched from inside the cage.
13. Do the fire tests F-A to F-D. If any one fails, the ride stays shut.
14. Photograph J3 and SW1 as set. Leave the key off and the ride closed until Gauley has
witnessed the test.
IF YOU RUN OUT OF NIGHT
Rails wired: pull both cords, leave the strip on for A1, and turn the LP-2 control breaker on. House
lights stay up, the gate is free, the sound is off. For the paging microphone, lift N53 off the A1
MUTE screw; put it back before any test. W01 not landed yet: put W01 RED and W01 BLK
together in one spare terminal and the house lights come up. The ride stays shut either way.
INPUT CHECK, I/O PAGE
In
Do this
ON goes to
OK
I1
Press START
ON
I2
Press STOP (twist to release)
OFF
I3
Close the gate. Open it again
ON / OFF
I4
Walk under PIR1
OFF, 3 s
I5
Hand in the entry beam
ON
I6
Hand in the exit beam
ON
I7
Air above 85 psi
ON
I8
Key on
ON
PX1 at the strip, +24 V
CONTROL to XT2-25:
gate open 5 V or less,
gate closed 18 V or
more.
OUTPUT CHECK
Out
ON does this
Old
OK
Q1
Shaker valve SV1
OUT6
Q2
Both work lights
OUT10, 12
Q3
Cage light
OUT8
Q4
Beacon turns
OUT3
Q5
Gate holds shut
OUT5
Q6
Air blast SV2
OUT7
Q7
Cap lamps
OUT9
Q8
Fog
OUT13
K1
House lights go OUT, sign comes on
OUT1, 14
K2
Drift fan
OUT2
FIRE TESTS. Opening fuse F2 does what an alarm does
Test
Must see
OK
F-A
Show running at about 2:00 (house dark, gate
locked, sound on). Open F2
House up, gate free, cage and floor
silent at once. Show ended
F-B
Close F2
Nothing restarts. Unit waits at cue 1 for
START
F-C
Link INH+ to INH– at P7 so the CL-8 cannot see it.
Start a show, open F2 at 2:00. Then press STOP
Same three things, although the CL-8
show keeps running. Proves the relays
do it alone
F-D
TAKE THE P7 LINK OFF. Close F2. Repeat F-A
As F-A
F-E
Gauley witnessed test, panel in alarm, show at about
2:00
As F-A. Ride may open after this
F-E is on the morning Gauley attends, not on the night.
```

## Man-Trip\_CL-8\_Wiring\_Workbook.xlsx

[Open the file](output/Man-Trip_CL-8_Wiring_Workbook.xlsx) · Excel workbook, 48 KB

**Sheet: Start here**

| Man-Trip: CL-8 in place of the SM-16 |   |
|---|---|
| Goes with drawing MT-CL8, 9 sheets, rev 0. Both were made from the same wire list. |   |
| Dylan | Existing wires, New wires, XT2 strip, Settings. Tick the Done column as you go. The drawings win if you ever find a difference; tell Kelly. |
| Samuel | Show channels, then Cues. The Cues sheet is MT-07 with every old output already turned into the new one. |
| Anyone checking the design | Checks. Loads, levels and sensor currents with the arithmetic live. |
| What changes, in short |   |
| 16 outputs become 10 | 12 were in use. The two work-light strings always switch together, so they share Q2. The sign always follows the house lights, so a relay does it from K1. |
| Fire alarm | W21 runs a hard-wired relay (FR1) that brings the house lights up, frees the gate and kills the sound by itself. It does not go to the CL-8 INH terminals. A second relay (FR2) tells the CL-8 to end the show. |
| Audio | The CL-8 plays one stereo file. Left is the cage (track A), right is the floor shaker (track B). Nothing is left for the queue room loop (track C), so it goes silent. |
| Levels | A1 CH1 trim goes from –14 to –8 dB. A2 gain goes from –12 to 0 dB. The CL-8 puts out less than the SM-16 did. |
| Paging microphone | Works as now, except that it is dead during a fire alarm and whenever the new 24 V supply is off. A1 can only be muted whole. |
| Assumptions and things to check before August 31 |   |
| Fixing the CL-8 | It is half a rack wide and no bracket is on the shelf list. Check its box. If there is none, the empty SM-16 case makes a shelf. |
| Room for two DIN rails | About 8 in. of clear height on the rear rack rails. The survey does not give it. |
| LP-2 breaker that feeds T1 | It is not numbered on 99-114. Find and label it. Turning it off puts out the house lights in rooms 101, 102 and 103. |
| Beacon start | BL1 reads 1.9 ohm cold, so for a moment it wants more than the 2 A supply can give. The old 3 A supply was in the same position and started it. Sheet 9, step 11 proves it. If there is a way in before the 31st, try it early with PS2 on W02. |
| Earth screw on PS1 and PS2 | Not shown in the data. If there is none, leave N01 and N02 off. |
| Show file timing | The audio files are listed as 6:05 long but start at 0:04, so they would run to 6:09. Cue 41 at 6:05 must stop the player. Samuel to confirm nothing is in the last 4 seconds. |
| Lengths of new wire | Estimates, with slack. Cut to suit. |

**Sheet: Existing wires**

| Every wire there now, and where it goes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 conductors from the August 18 survey, plus the rack jumpers. Red rows do not simply move across. |   |   |   |   |   |   |   |   |   |   |   |
| Line | Cable | Type | From (device) | Colour | Device terminal | SM-16 terminal now | New place | New terminal | Note | Drawing sheet | Done |
| 1 | W01 | 4C 18 | LP-2 lighting panel | RED | T1-X1 (24 VAC) | TB1-1 | Strip XT2 | 1A | 24 VAC, live from LP-2 until its control breaker is off | 5 |   |
| 2 | W01 | 4C 18 | LP-2 lighting panel | BLK | C1 coil A1 | TB1-3 | Strip XT2 | 4A |   | 5 |   |
| 3 | W01 | 4C 18 | LP-2 lighting panel | WHT | C2 coil A1 | TB1-5 | Strip XT2 | 6A |   | 5 |   |
| 4 | W01 | 4C 18 | LP-2 lighting panel | GRN | T1-X2, C1-A2, C2-A2 | XT1-1 | Existing strip XT1 | 1 | Do not move. New wire N48 joins it here | 5 |   |
| 5 | W02 | 2C 16 | BL1 beacon | RED | + | TB1-8 | Beacon relay BR1 | 14 | Straight onto the relay module | 3 |   |
| 6 | W02 | 2C 16 | BL1 beacon | BLK | – | TB3-25 | Strip XT2 | 7A |   | 3 |   |
| 7 | W03 | 2C 18 | ML1 gate lock | RED | + | TB3-1 | Strip XT2 | 31A | Fed through the fire relay. Diode D1 band end on 31B | 3 |   |
| 8 | W03 | 2C 18 | ML1 gate lock | BLK | – | TB2-1 | Strip XT2 | 34A |   | 3 |   |
| 9 | W04 | 2C 18 | SV1 shaker valve | RED | coil | TB3-2 | Strip XT2 | 32A | Fed through the fire relay. Diode D2 band end on 32B | 3 |   |
| 10 | W04 | 2C 18 | SV1 shaker valve | BLK | coil | TB2-2 | Strip XT2 | 35A |   | 3 |   |
| 11 | W05 | 2C 18 | SV2 air blast valve | RED | coil | TB3-3 | Strip XT2 | 33A | Fed through the fire relay. Diode D3 band end on 33B | 3 |   |
| 12 | W05 | 2C 18 | SV2 air blast valve | BLK | coil | TB2-3 | Strip XT2 | 36A |   | 3 |   |
| 13 | W06 | 2C 18 | LT1 cage light | RED | + | TB3-8 | Strip XT2 | 39A |   | 3 |   |
| 14 | W06 | 2C 18 | LT1 cage light | BLK | – | TB2-4 | CL-8 P2 | Q3 | Straight onto the CL-8 plug | 3 |   |
| 15 | W07 | 2C 18 | LT2 cap lamps | RED | + | TB3-9 | Strip XT2 | 40A |   | 3 |   |
| 16 | W07 | 2C 18 | LT2 cap lamps | BLK | – | TB2-5 | CL-8 P3 | Q7 | Straight onto the CL-8 plug | 3 |   |
| 17 | W08 | 2C 18 | LT3A work lights L | RED | + | TB3-4 | Strip XT2 | 26A |   | 3 |   |
| 18 | W08 | 2C 18 | LT3A work lights L | BLK | – | TB2-6 | Strip XT2 | 28A | Shares one output with LT3B | 3 |   |
| 19 | W09 | 2C 18 | CN1 canary solenoid | RED | coil | TB3-5 | Capped | – | Cut back, heat-shrink, label W09 SPARE. Far end is cut off in the ceiling | 3 |   |
| 20 | W09 | 2C 18 | CN1 canary solenoid | BLK | coil | TB2-7 | Capped | – | Same | 3 |   |
| 21 | W10 | 2C 18 | LT3B work lights R | RED | + | TB3-6 | Strip XT2 | 27A |   | 3 |   |
| 22 | W10 | 2C 18 | LT3B work lights R | BLK | – | TB2-8 | Strip XT2 | 29A | Shares one output with LT3A | 3 |   |
| 23 | W11 | 2C 22 | FG1 fog machine | RED | REM + | TB2-9 | CL-8 P3 | Q8 | REM +. Straight onto the CL-8 plug | 3 |   |
| 24 | W11 | 2C 22 | FG1 fog machine | BLK | REM – | TB3-15 | Strip XT2 | 9A | REM – | 3 |   |
| 25 | W12 | 2C 18 | SGN sign | RED | + | TB3-10 | Sign relay SR1 | 1 | Straight onto the relay socket | 5 |   |
| 26 | W12 | 2C 18 | SGN sign | BLK | – | TB2-10 | Strip XT2 | 8A | Goes to 0 V now, not to an output | 5 |   |
| 27 | W13 | 2C 22 | START | WHT | N.O. | TB4-1 | CL-8 P5 | I1 |   | 4 |   |
| 28 | W13 | 2C 22 | START | BLK | C | TB3-16 | Strip XT2 | 10A |   | 4 |   |
| 29 | W14 | 2C 22 | STOP | WHT | N.C. | TB4-2 | CL-8 P5 | I2 |   | 4 |   |
| 30 | W14 | 2C 22 | STOP | BLK | C | TB3-17 | Strip XT2 | 11A |   | 4 |   |
| 31 | W15 | 2C 22 | PX1 gate prox | BRN | + | TB4-3 | Strip XT2 | 25A | Shares the clamp with one end of R1 and R2 | 4 |   |
| 32 | W15 | 2C 22 | PX1 gate prox | BLU | – | TB3-18 | Strip XT2 | 12A |   | 4 |   |
| 33 | W16 | 4C 22 | PIR1 occupancy | RED | + | TB3-11 | Strip XT2 | 41A | +12 V only. Sensor is rated 9-16 V | 4 |   |
| 34 | W16 | 4C 22 | PIR1 occupancy | BLK | – | TB3-19 | Strip XT2 | 13A |   | 4 |   |
| 35 | W16 | 4C 22 | PIR1 occupancy | WHT | NC | TB4-4 | CL-8 P5 | I4 |   | 4 |   |
| 36 | W16 | 4C 22 | PIR1 occupancy | GRN | C | TB3-20 | Strip XT2 | 14A |   | 4 |   |
| 37 | W17 | 3C 22 | BM1 entry beam | BRN | + | TB3-12 | Strip XT2 | 20A | Moves from +12 V to +24 V. Beam is rated 10-30 V | 4 |   |
| 38 | W17 | 3C 22 | BM1 entry beam | BLU | 0 V | TB3-21 | Strip XT2 | 15A |   | 4 |   |
| 39 | W17 | 3C 22 | BM1 entry beam | BLK | output | TB4-5 | CL-8 P6 | I5 |   | 4 |   |
| 40 | W18 | 3C 22 | BM2 exit beam | BRN | + | TB3-13 | Strip XT2 | 21A | Moves from +12 V to +24 V. Beam is rated 10-30 V | 4 |   |
| 41 | W18 | 3C 22 | BM2 exit beam | BLU | 0 V | TB3-22 | Strip XT2 | 16A |   | 4 |   |
| 42 | W18 | 3C 22 | BM2 exit beam | BLK | output | TB4-6 | CL-8 P6 | I6 |   | 4 |   |
| 43 | W19 | 2C 22 | AP1 air pressure | WHT | N.O. | TB4-7 | CL-8 P6 | I7 |   | 4 |   |
| 44 | W19 | 2C 22 | AP1 air pressure | BLK | C | TB3-23 | Strip XT2 | 14B | Rack side of the strip | 4 |   |
| 45 | W20 | 2C 22 | KEY1 show enable | WHT | N.O. | TB4-8 | CL-8 P6 | I8 |   | 4 |   |
| 46 | W20 | 2C 22 | KEY1 show enable | BLK | C | TB3-24 | Strip XT2 | 15B | Rack side of the strip | 4 |   |
| 47 | W21 | 2C 16 red jacket | Fire alarm module FA-CR | RED | C | TB4-9 | Strip XT2 | 42A | NOT to the CL-8 INH terminals | 5 |   |
| 48 | W21 | 2C 16 red jacket | Fire alarm module FA-CR | BLK | NC | TB4-10 | Strip XT2 | 43A | NOT to the CL-8 INH terminals | 5 |   |
| 49 | W22 | 1 pr 22 shielded | A1 CH1 line in (rack) | RED | + | TB6-1 | CL-8 P8 | 1+ |   | 6 |   |
| 50 | W22 | 1 pr 22 shielded | A1 CH1 line in (rack) | BLK | – | TB6-2 | CL-8 P8 | 1– |   | 6 |   |
| 51 | W22 | 1 pr 22 shielded | A1 CH1 line in (rack) | DRN | G | TB6-3 | CL-8 P8 | G (1) |   | 6 |   |
| 52 | W23 | 1 pr 22 shielded | A2 input (rack) | RED | RCA tip | TB6-4 | Fire relay FR1 | 12 | Goes to the fire relay, not to the CL-8 | 6 |   |
| 53 | W23 | 1 pr 22 shielded | A2 input (rack) | BLK | RCA sleeve | TB6-5 | Strip XT2 | 45A | BLK and DRN together. Never to 2– | 6 |   |
| 54 | W23 | 1 pr 22 shielded | A2 input (rack) | DRN | RCA sleeve | TB6-6 | Strip XT2 | 45A | BLK and DRN together | 6 |   |
| 55 | W24 | 1 pr 22 shielded | A1 CH2 line in (rack) | RED | + | TB6-7 | Twisted together, capped | – | Twist RED, BLK and DRN together, heat-shrink, label W24 QUEUE ROOM LOOP, SPARE. Plug stays in A1 CH2 | 6 |   |
| 56 | W24 | 1 pr 22 shielded | A1 CH2 line in (rack) | BLK | – | TB6-8 | Twisted together, capped | – | Same | 6 |   |
| 57 | W24 | 1 pr 22 shielded | A1 CH2 line in (rack) | DRN | G | TB6-9 | Twisted together, capped | – | Same | 6 |   |

… (10 more rows in the original file)

**Sheet: New wires**

| Every new wire |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Label both ends with the N number. Lengths are estimates with slack. |   |   |   |   |   |   |   |   |   |   |
| Wire | From | Terminal | To | Terminal | AWG | Colour | Length, ft | Circuit | Drawing sheet | Done |
| N01 | Earth terminal PE1 | B | 24 V supply PS1 | EARTH | 18 | Green | 1 | Earth | 2 |   |
| N02 | Earth terminal PE2 | B | 12 V supply PS2 | EARTH | 18 | Green | 1 | Earth | 2 |   |
| N03 | Earth terminal PE3 | B | CL-8 P1 | EARTH | 18 | Green | 3 | Earth | 2 |   |
| N04 | Earth terminal PE4 | B | Rack frame | frame bolt | 18 | Green | 2 | Earth | 2 |   |
| N05 | 24 V supply PS1 | +V | Strip XT2 | 17A | 18 | Red | 2 | +24 V supply | 2 |   |
| N06 | Strip XT2 | 17B | Fuse F1 | LINE | 18 | Red | 2 | +24 V supply | 2 |   |
| N07 | Strip XT2 | 18B | Fuse F2 | LINE | 18 | Red | 2 | +24 V supply | 2 |   |
| N08 | Strip XT2 | 19B | Fuse F3 | LINE | 18 | Red | 2 | +24 V supply | 2 |   |
| N09 | Strip XT2 | 18A | Fuse F4 | LINE | 18 | Red | 2 | +24 V supply | 2 |   |
| N10 | Fuse F1 | LOAD | Strip XT2 | 20B | 18 | Red | 2 | +24 V control | 2 |   |
| N11 | Strip XT2 | 21B | CL-8 P1 | +24 | 18 | Red | 3 | +24 V control | 2 |   |
| N12 | Strip XT2 | 22B | CL-8 P5 | CM1 | 18 | Red | 3 | +24 V control, input common | 4 |   |
| N13 | Strip XT2 | 23B | CL-8 P6 | CM2 | 18 | Red | 3 | +24 V control, input common | 4 |   |
| N14 | Strip XT2 | 24B | Beacon relay BR1 | A1 | 18 | Red | 2 | +24 V control, beacon relay coil | 3 |   |
| N15 | Fuse F2 | LOAD | Strip XT2 | 42B | 18 | Red | 2 | Fire alarm loop feed | 5 |   |
| N16 | Fuse F3 | LOAD | Fire relay FR1 | 10 | 18 | Red | 1 | +24 V to fire relay contact | 5 |   |
| N17 | Fire relay FR1 | 6 | Strip XT2 | 30A | 18 | Red | 2 | +24 V SAFE, dead in alarm | 5 |   |
| N18 | Fuse F4 | LOAD | Strip XT2 | 26B | 18 | Red | 2 | +24 V work lights | 3 |   |
| N19 | 12 V supply PS2 | +V | Strip XT2 | 37A | 18 | Orange | 2 | +12 V supply | 2 |   |
| N20 | Strip XT2 | 37B | Fuse F5 | LINE | 18 | Orange | 2 | +12 V supply | 2 |   |
| N21 | Strip XT2 | 38B | Fuse F6 | LINE | 18 | Orange | 2 | +12 V supply | 2 |   |
| N22 | Fuse F5 | LOAD | Beacon relay BR1 | 11 | 18 | Orange | 1 | +12 V beacon | 3 |   |
| N23 | Fuse F6 | LOAD | Strip XT2 | 39B | 18 | Orange | 2 | +12 V lights, sign, PIR1 | 2 |   |
| N24 | Strip XT2 | 40B | Sign relay SR1 | 9 | 18 | Orange | 2 | +12 V sign | 5 |   |
| N25 | 24 V supply PS1 | –V | Strip XT2 | 7B | 18 | Black | 2 | 0 V | 2 |   |
| N26 | 12 V supply PS2 | –V | Strip XT2 | 8B | 18 | Black | 2 | 0 V. Joins the two supplies | 2 |   |
| N27 | Strip XT2 | 9B | CL-8 P1 | 0V | 18 | Black | 3 | 0 V | 2 |   |
| N28 | Strip XT2 | 10B | CL-8 P2 | 0VA | 18 | Black | 3 | 0 V, bank A return | 3 |   |
| N29 | Strip XT2 | 11B | CL-8 P3 | 0VB | 18 | Black | 3 | 0 V, bank B return | 3 |   |
| N30 | Strip XT2 | 12B | Fire relay FR1 | 13 | 18 | Black | 2 | 0 V, fire relay coil – | 5 |   |
| N31 | Strip XT2 | 13B | Inhibit relay FR2 | A2 | 18 | Black | 2 | 0 V, inhibit relay coil – | 5 |   |
| N32 | CL-8 P2 | Q1 | Strip XT2 | 35B | 22 | White | 3 | SV1 shaker valve | 3 |   |
| N33 | CL-8 P2 | Q2 | Strip XT2 | 28B | 22 | White | 3 | LT3A and LT3B work lights | 3 |   |
| N34 | CL-8 P2 | Q4 | Beacon relay BR1 | A2 | 22 | White | 3 | Beacon relay coil – | 3 |   |
| N35 | CL-8 P3 | Q5 | Strip XT2 | 34B | 22 | White | 3 | ML1 gate lock | 3 |   |
| N36 | CL-8 P3 | Q6 | Strip XT2 | 36B | 22 | White | 3 | SV2 air blast valve | 3 |   |
| N37 | Strip XT2 | 25B | CL-8 P5 | I3 | 22 | White | 3 | PX1 gate sensor | 4 |   |
| N38 | Strip XT2 | 43B | Fire relay FR1 | 14 | 18 | Red | 2 | Fire alarm loop return, fire relay coil + | 5 |   |
| N39 | Strip XT2 | 44B | Inhibit relay FR2 | A1 | 18 | Red | 2 | Fire alarm loop return, inhibit relay coil + | 5 |   |
| N40 | Inhibit relay FR2 | 11 | CL-8 P7 | INH+ | 22 | White | 3 | Inhibit | 4 |   |
| N41 | Inhibit relay FR2 | 14 | CL-8 P7 | INH– | 22 | Black | 3 | Inhibit | 4 |   |
| N42 | Strip XT2 | 1B | CL-8 P4 | K1 C | 18 | Blue | 3 | 24 VAC X1 | 5 |   |
| N43 | Strip XT2 | 2B | CL-8 P4 | K2 C | 18 | Blue | 3 | 24 VAC X1 | 5 |   |
| N44 | Strip XT2 | 3A | Fire relay FR1 | 9 | 18 | Blue | 2 | 24 VAC X1 | 5 |   |
| N45 | Strip XT2 | 4B | CL-8 P4 | K1 NC | 18 | Blue | 3 | 24 VAC to C1 house lights | 5 |   |
| N46 | Strip XT2 | 5A | Fire relay FR1 | 1 | 18 | Blue | 2 | 24 VAC to C1 house lights | 5 |   |
| N47 | Strip XT2 | 5B | Sign relay SR1 | 13 | 18 | Blue | 2 | 24 VAC to sign relay coil | 5 |   |
| N48 | Existing strip XT1 | 1 | Sign relay SR1 | 14 | 18 | Blue | 2 | 24 VAC X2 to sign relay coil | 5 |   |
| N49 | Strip XT2 | 6B | CL-8 P4 | K2 NO | 18 | Blue | 3 | 24 VAC to C2 drift fan | 5 |   |
| N50 | CL-8 P8 | 2+ | Fire relay FR1 | 8 | 22 | White | 3 | Shaker audio | 6 |   |
| N51 | CL-8 P8 | G (2) | Strip XT2 | 45B | 22 | Black | 3 | Audio ground. Twist with N50 | 6 |   |
| N52 | Strip XT2 | 46B | Fire relay FR1 | 4 | 22 | Black | 2 | Audio ground | 6 |   |
| N53 | Fire relay FR1 | 11 | Amplifier A1 | MUTE | 22 | White | 4 | A1 mute | 6 |   |
| N54 | Fire relay FR1 | 3 | Amplifier A1 | G (mute) | 22 | Black | 4 | A1 mute. Twist with N53 | 6 |   |
| AC cords, from the shelf |   |   |   |   |   |   |   |   |   |   |
| Cord | From | Terminal | To | Terminal | AWG | Colour | Length, ft | Circuit | Drawing sheet | Done |
| CORD 1 | Rack outlet strip | L | 24 V supply PS1 | L | 18 | Black | as supplied | 120 VAC | 2 |   |

… (27 more rows in the original file)

**Sheet: Parts**

| Every part, against the shelf list |   |   |   |   |   |
|---|---|---|---|---|---|
| Nothing here has to be bought. |   |   |   |   |   |
| Part | Description | On shelf | Used | Left | Where |
| CL-8 | Show controller, with all plugs | 1 | 1 | 0 | U1 |
| DR-120-24 | DIN supply 24 VDC 5 A | 1 | 1 | 0 | PS1 |
| DR-30-12 | DIN supply 12 VDC 2 A | 1 | 1 | 0 | PS2 |
| RL-4P24D | Relay 4PDT 24 VDC, with socket | 1 | 1 | 0 | FR1, fire relay |
| RL-1M24D | Relay module SPDT 24 VDC | 2 | 2 | 0 | FR2 (tells the CL-8 to stop) and BR1 (beacon) |
| RL-2P24A | Relay DPDT 24 VAC, with socket | 1 | 1 | 0 | SR1, sign |
| RL-2P120A | Relay DPDT 120 VAC, no sockets | 2 | 0 | 2 | Not used |
| 1N4004 | Diode | 12 | 4 | 8 | D1 to D4 |
| R 1.0K | Resistor 1/4 W | 10 | 0 | 10 | Not used. One alone across PX1 would overheat |
| R 4.7K | Resistor 1/4 W | 6 | 2 | 4 | R1, R2 at the gate sensor input |
| R 10K | Resistor 1/4 W | 10 | 0 | 10 | Not used |
| R 100K | Resistor 1/4 W | 10 | 0 | 10 | Not used |
| TB-F | DIN fuse terminal | 6 | 6 | 0 | F1 to F6 |
| Fuse 1 A | 5 x 20 mm | 5 | 2 | 3 | F2, F4 |
| Fuse 2 A | 5 x 20 mm | 5 | 4 | 1 | F1, F3, F5, F6. One spare only |
| Fuse 3 A | 5 x 20 mm | 5 | 0 | 5 | Do not use in place of 2 A |
| Fuse 5 A | 5 x 20 mm | 5 | 0 | 5 | Do not use |
| TB-G | DIN feed-through terminal | 50 | 50 | 0 | XT2-1 to 46 wired, 47 to 50 fitted as spares |
| TB-PE | DIN ground terminal | 4 | 4 | 0 | PE1 to PE4 |
| Jumper bars | 10 way, can be cut | 6 | 5 | 1 | XT2. Cut list on sheet 7 |
| DIN rail | 35 mm, 19 in. | 2 | 2 | 0 | Rail 1, Rail 2 |
| IEC / pigtail cords | 18 AWG, bare ends | 3 | 3 | 0 | Two feed PS1 and PS2. The third is stripped for its green wire; use cord offcuts if it runs short |
| RCA plugs | Solder type | 2 | 0 | 2 | Not used. W23 already has its plug |
| Hookup wire needed, ft |   |   |   |   |   |
| Colour | AWG | Needed |   |   |   |
| Red | 18 | 34 |   |   |   |
| Black | 18 | 17 |   |   |   |
| Orange | 18 | 11 |   |   |   |
| Blue | 18 | 20 |   |   |   |
| White | 22 | 28 |   |   |   |
| Black | 22 | 12 |   |   |   |
| Green | 18 | 7 |   |   |   |
| Ferrules, heat-shrink, labels | Plenty on the shelf. Twin ferrules are needed for XT2-24A, 25A, 34B, 35B, 36B, 45A and FR1-13, 14 |   |   |   |   |

**Sheet: Settings**

| Every jumper, switch, input setting and level |   |   |   |   |   |
|---|---|---|---|---|---|
| Red rows change. The rest are listed so nobody has to wonder. |   |   |   |   |   |
| Where | Item | As found | Set to | Why | Done |
| CL-8 | J3, INH sense | N.O. | N.C. | FR2 holds the contact closed while the panel is normal. Open = stop, so a broken wire also stops the show |   |
| CL-8 | SW1-1, INH action | OFF (HOLD) | ON (CLEAR) | HOLD would freeze the outputs and pick the show up again afterwards |   |
| CL-8 | SW1-2, mode at power-up | OFF (RUN) | OFF (RUN) | In PROGRAM the unit does not read INH |   |
| CL-8 | SW1-3, auto start | OFF | OFF | Waits for START |   |
| CL-8 | SW1-4, reserved | OFF | OFF |   |   |
| CL-8 setup | I1 START | N.O. | N.O. | Was IN1, SW3-1 OFF |   |
| CL-8 setup | I2 STOP | N.O. | N.C. | Was IN2, SW3-2 ON. The button opens when pressed |   |
| CL-8 setup | I3 PX1 | N.O. | N.O. | Was IN3, SW3-3 OFF |   |
| CL-8 setup | I4 PIR1 | N.O. | N.C. | Was IN4, SW3-4 ON. The contact opens on motion |   |
| CL-8 setup | I5 BM1 | N.O. | N.O. | Was IN5, SW3-5 OFF |   |
| CL-8 setup | I6 BM2 | N.O. | N.O. | Was IN6, SW3-6 OFF |   |
| CL-8 setup | I7 AP1 | N.O. | N.O. | Was IN7, SW3-7 OFF |   |
| CL-8 setup | I8 KEY1 | N.O. | N.O. | Was IN8, SW3-8 OFF |   |
| CL-8 setup | Filter, all inputs | 20 ms | 20 ms |   |   |
| CL-8 setup | Serial P9 | 9600, 8, N, 1 | 19200, 8, N, 1 | SM-16 SW2 was set for 19200, and so is the projector |   |
| CL-8 setup | Idle file | None | None | An idle file would play in the cage or the floor |   |
| CL-8 | CLA, CLB | Empty | Empty | Each coil has its own diode. See drawing sheet 1, note 4 |   |
| A1 | CH1 trim (cage) | –14 dB | –8 dB | CL-8 is 5.8 dB lower at full scale than the SM-16 |   |
| A1 | CH2 trim (queue line) | –20 dB | –20 dB | Not used now. Left for a later player |   |
| A1 | CH2 mic level | –30 dB | –30 dB | Attendants' paging. Leave alone |   |
| A1 | CH3, CH4 | Not used | Not used |   |   |
| A1 | MUTE and G screws | Empty | N53, N54 to FR1 | Fire relay mutes the whole amplifier |   |
| A2 | Gain (floor shaker) | –12 dB | 0 dB, full up | One leg of the CL-8 is 11.8 dB lower than the SM-16. There is no more gain to find here |   |
| Projector PJ1 | RS-232 speed | 19200 | 19200 | Not touched |   |
| BM1, BM2 | Mode switch | D.ON | D.ON | Not touched |   |
| ML1 | Voltage strap | 24 V | 24 V | Not touched |   |
| SM-16 | SW2, SW3 | 19200 8-N-1; 2 and 4 ON | Gone | For the record |   |

**Sheet: Show channels**

| Channel list for the show file |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Old output to new output, inputs, audio and serial. |   |   |   |   |   |   |
| Outputs |   |   |   |   |   |   |
| CL-8 | Was on SM-16 | Device | ON means | Load, A | Plug | Note |
| K1 | OUT1 and OUT14 | House lights and SGN | House lights OUT, sign ON | relay | P4 | Same sense as OUT1. The sign follows by relay; do not program it |
| K2 | OUT2 | Drift fan | Fan runs | relay | P4 |   |
| Q1 | OUT6 | SV1 floor shaker valve | Valve open | 0.4167 | P2, bank A |   |
| Q2 | OUT10 and OUT12 | LT3A and LT3B work lights | Both lit | 0.4625 | P2, bank A | One output now. All MT-07 cues move the pair together |
| Q3 | OUT8 | LT1 cage light | Lit | 0.35 | P2, bank A |   |
| Q4 | OUT3 | BL1 methane beacon | Beacon turns | 0.016 | P2, bank A | Through relay BR1. 0.90 A is on the relay, not the output |
| Q5 | OUT5 | ML1 gate lock | Gate LOCKED | 0.3 | P3, bank B | Cannot lock during an alarm whatever the program says |
| Q6 | OUT7 | SV2 air blast valve | Valve open | 0.4167 | P3, bank B |   |
| Q7 | OUT9 | LT2 cap lamps | Lit | 0.3 | P3, bank B |   |
| Q8 | OUT13 | FG1 fog | Fog runs | 0.005 | P3, bank B |   |
| None | OUT4, 11, 15, 16 |   | Not in use on MT-07 |   |   | OUT11 was the canary, removed 2014 |
| Inputs |   |   |   |   |   |   |
| CL-8 | Was on SM-16 | Device | Active means | Set to | Plug | Note |
| I1 | IN1 | START | Pressed | N.O. | P5 |   |
| I2 | IN2 | STOP | Pressed | N.C. | P5 | Opens when pressed |
| I3 | IN3 | PX1 gate sensor | Gate closed | N.O. | P5 |   |
| I4 | IN4 | PIR1 occupancy | Someone in the cage | N.C. | P5 | Opens for 3 s on motion |
| I5 | IN5 | BM1 entry beam | Entry beam blocked | N.O. | P6 |   |
| I6 | IN6 | BM2 exit beam | Exit beam blocked | N.O. | P6 |   |
| I7 | IN7 | AP1 air pressure | Air at pressure | N.O. | P6 |   |
| I8 | IN8 | KEY1 | Show enabled | N.O. | P6 |   |
| Audio and serial |   |   |   |   |   |   |
| CL-8 | Was on SM-16 | Goes to | Content | Level | Plug | Note |
| OUT 1, left | Track A | A1 CH1, cage speakers | MANTRIP\_A.WAV: voices, machinery, alarm, roof fall | A1 CH1 –8 dB | P8 | Both mono files go into one 48 kHz stereo WAV, A left and B right, starting on the same sample |
| OUT 2, right | Track B | A2, floor shakers | MANTRIP\_B.WAV: 28 Hz only | A2 0 dB | P8 | Do not normalise, limit or mix either file. The amplifier settings assume the levels as they are |
| None | Track C | Nothing | MANTRIP\_C.WAV: queue room loop | – | – | Not used. The CL-8 plays one file at a time and both sides are taken. Do not set it as the idle file |
| P9 | J1 | PJ1 projector | Same commands as MT-07 | 19200, 8, N, 1 | P9 |   |
| Rules for the program |   |   |   |   |   |   |
| 1 | START (I1) is accepted only when I8, I7 and I3 are active, I4 has been active in the last 30 s, and I5 and I6 are not active. |   |   |   |   |   |
| 2 | STOP (I2) at any time: all outputs off, audio stopped, shutter closed, then cue 1. |   |   |   |   |   |
| 3 | I3 lost during the show: same as STOP. |   |   |   |   |   |
| 4 | I6 must be clear for 5 s after cue 41 before a new START is accepted. |   |   |   |   |   |
| 5 | Fire alarm: nothing to program. FR1 does the work and SW1-1 (CLEAR) ends the show and returns the unit to cue 1. |   |   |   |   |   |
| 6 | Cue 1 must set Q2 and Q3 ON and send SHUTTER CLOSED every time it is entered: at power-up, after STOP, and after an alarm. The guide does not say whether CLEAR sends anything on P9, so the shutter command belongs in cue 1. |   |   |   |   |   |
| 7 | Cue 41 must stop the player. The files are listed at 6:05 and start at 0:04, so they would otherwise run 4 s past the end of the show. |   |   |   |   |   |
| 8 | The two beam and occupancy timers (rules 1 and 4) must be in the show file; the CL-8 guide does not describe a built-in one. |   |   |   |   |   |
| 9 | Never upload a file or use PROGRAM mode with visitors in the ride. The show task is stopped and the outputs stay as they are. |   |   |   |   |   |

**Sheet: Cues**

| MT-07 turned into CL-8 outputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = on, 0 = off, and it holds until changed. Yellow = changes at this cue. Last two columns are the bank currents at that moment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Show time | Trigger | Old outputs (MT-07) | CL-8 outputs to change | K1 | K2 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | CL-8 audio |
| 1 | PRE | Idle / reset | OUT8 ON, OUT10 ON, OUT12 ON | Q3 ON, Q2 ON | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | None. The queue room loop is not used |
| 2 | 0:00 | START button, conditions met | OUT5 ON | Q5 ON | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |   |
| 3 | 0:04 | Timeline |   |   | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | START the stereo show file |
| 4 | 0:12 | Timeline | OUT1 ON, OUT14 ON | K1 ON | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |   |
| 5 | 0:20 | Timeline | OUT10 OFF, OUT12 OFF | Q2 OFF | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |   |
| 6 | 0:30 | Timeline | OUT2 ON | K2 ON | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |   |
| 7 | 0:41 | Timeline | OUT9 ON | Q7 ON | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 8 | 0:48 | Timeline | OUT6 ON | Q1 ON | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 9 | 0:55 | Timeline | OUT7 ON | Q6 ON | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |   |
| 10 | 0:58 | Timeline | OUT7 OFF | Q6 OFF | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 11 | 1:10 | Timeline | OUT8 OFF | Q3 OFF | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |   |
| 12 | 1:16 | Timeline | OUT7 ON | Q6 ON | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |   |
| 13 | 1:18 | Timeline | OUT7 OFF | Q6 OFF | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |   |
| 14 | 1:40 | Timeline | OUT6 OFF | Q1 OFF | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |   |
| 15 | 1:44 | Timeline | OUT8 ON | Q3 ON | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 16 | 1:50 | Timeline | OUT10 ON, OUT12 ON | Q2 ON | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 17 | 2:10 | Timeline | OUT8 OFF | Q3 OFF | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 |   |
| 18 | 2:40 | Timeline | OUT13 ON | Q8 ON | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |   |
| 19 | 2:52 | Timeline | OUT13 OFF | Q8 OFF | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 |   |
| 20 | 3:05 | Timeline | OUT3 ON | Q4 ON | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |   |
| 21 | 3:18 | Timeline | OUT13 ON | Q8 ON | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |   |
| 22 | 3:20 | Timeline | OUT6 ON, OUT7 ON | Q1 ON, Q6 ON | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 23 | 3:24 | Timeline | OUT10 OFF, OUT12 OFF | Q2 OFF | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 24 | 3:25 | Timeline | OUT10 ON, OUT12 ON | Q2 ON | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 25 | 3:27 | Timeline | OUT10 OFF, OUT12 OFF | Q2 OFF | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 26 | 3:28 | Timeline | OUT10 ON, OUT12 ON | Q2 ON | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 27 | 3:31 | Timeline | OUT9 OFF | Q7 OFF | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |   |
| 28 | 3:34 | Timeline | OUT6 OFF, OUT10 OFF, OUT12 OFF | Q1 OFF, Q2 OFF | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |   |
| 29 | 3:36 | Timeline | OUT7 OFF | Q6 OFF | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |   |
| 30 | 3:40 | Timeline | OUT13 OFF | Q8 OFF | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |   |
| 31 | 4:05 | Timeline | OUT3 OFF | Q4 OFF | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |   |
| 32 | 4:09 | Timeline | OUT9 ON | Q7 ON | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |   |
| 33 | 4:30 | Timeline | OUT8 ON | Q3 ON | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 34 | 4:40 | Timeline | OUT6 ON | Q1 ON | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 35 | 5:05 | Timeline | OUT7 ON | Q6 ON | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |   |
| 36 | 5:08 | Timeline | OUT7 OFF | Q6 OFF | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 37 | 5:20 | Timeline | OUT6 OFF | Q1 OFF | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 38 | 5:30 | Timeline | OUT1 OFF, OUT14 OFF | K1 OFF | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |   |
| 39 | 5:34 | Timeline | OUT2 OFF, OUT5 OFF | K2 OFF, Q5 OFF | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |   |
| 40 | 5:40 | Timeline | OUT9 OFF | Q7 OFF | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |   |
| 41 | 6:05 | Timeline | OUT10 ON, OUT12 ON | Q2 ON | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | STOP the player |

… (more columns in the original file)

**Sheet: XT2 strip**

| Terminal strip XT2, both sides of every terminal |   |   |   |   |   |
|---|---|---|---|---|---|
| Side A = field, side B = rack. Same content as drawing sheet 7. |   |   |   |   |   |
| Terminal | Net | Side A | Side B | Bar | Device or far end |
| 1 | 24 VAC X1 | W01 RED | N42 | 1-3 | LP-2 lighting panel, T1-X1 (24 VAC); N42 to CL-8 P4 K1 C |
| 2 | 24 VAC X1 | PL1 lead 1 | N43 | 1-3 | pilot lamp; N43 to CL-8 P4 K2 C |
| 3 | 24 VAC X1 | N44 | empty | 1-3 | N44 to Fire relay FR1 9 |
| 4 | C1 HOUSE | W01 BLK | N45 | 4-5 | LP-2 lighting panel, C1 coil A1; N45 to CL-8 P4 K1 NC |
| 5 | C1 HOUSE | N46 | N47 | 4-5 | N46 to Fire relay FR1 1; N47 to Sign relay SR1 13 |
| 6 | C2 FAN | W01 WHT | N49 |   | LP-2 lighting panel, C2 coil A1; N49 to CL-8 P4 K2 NO |
| 7 | 0 V | W02 BLK | N25 | 7-16 | BL1 beacon, –; N25 to 24 V supply PS1 –V |
| 8 | 0 V | W12 BLK | N26 | 7-16 | SGN sign, –; N26 to 12 V supply PS2 –V |
| 9 | 0 V | W11 BLK | N27 | 7-16 | FG1 fog machine, REM –; N27 to CL-8 P1 0V |
| 10 | 0 V | W13 BLK | N28 | 7-16 | START, C; N28 to CL-8 P2 0VA |
| 11 | 0 V | W14 BLK | N29 | 7-16 | STOP, C; N29 to CL-8 P3 0VB |
| 12 | 0 V | W15 BLU | N30 | 7-16 | PX1 gate prox, –; N30 to Fire relay FR1 13 |
| 13 | 0 V | W16 BLK | N31 | 7-16 | PIR1 occupancy, –; N31 to Inhibit relay FR2 A2 |
| 14 | 0 V | W16 GRN | W19 BLK | 7-16 | PIR1 occupancy, C; AP1 air pressure, C |
| 15 | 0 V | W17 BLU | W20 BLK | 7-16 | BM1 entry beam, 0 V; KEY1 show enable, C |
| 16 | 0 V | W18 BLU | empty | 7-16 | BM2 exit beam, 0 V |
| 17 | +24 V MAIN | N05 | N06 | 17-19 | N05 to 24 V supply PS1 +V; N06 to Fuse F1 LINE |
| 18 | +24 V MAIN | N09 | N07 | 17-19 | N09 to Fuse F4 LINE; N07 to Fuse F2 LINE |
| 19 | +24 V MAIN | empty | N08 | 17-19 | N08 to Fuse F3 LINE |
| 20 | +24 V CONTROL | W17 BRN | N10 | 20-24 | BM1 entry beam, +; N10 to Fuse F1 LOAD |
| 21 | +24 V CONTROL | W18 BRN | N11 | 20-24 | BM2 exit beam, +; N11 to CL-8 P1 +24 |
| 22 | +24 V CONTROL | empty | N12 | 20-24 | N12 to CL-8 P5 CM1 |
| 23 | +24 V CONTROL | empty | N13 | 20-24 | N13 to CL-8 P6 CM2 |
| 24 | +24 V CONTROL | R1 + R2 | N14 | 20-24 | N14 to Beacon relay BR1 A1 |
| 25 | PX1 / I3 | W15 BRN + R1 + R2 | N37 |   | PX1 gate prox, +; N37 to CL-8 P5 I3 |
| 26 | +24 V WORK LTS | W08 RED | N18 | 26-27 | LT3A work lights L, +; N18 to Fuse F4 LOAD |
| 27 | +24 V WORK LTS | W10 RED | empty | 26-27 | LT3B work lights R, + |
| 28 | WORK LTS – | W08 BLK | N33 | 28-29 | LT3A work lights L, –; N33 to CL-8 P2 Q2 |
| 29 | WORK LTS – | W10 BLK | empty | 28-29 | LT3B work lights R, – |
| 30 | +24 V SAFE | N17 | empty | 30-33 | N17 to Fire relay FR1 6 |
| 31 | +24 V SAFE | W03 RED | D1 BAND end | 30-33 | ML1 gate lock, + |
| 32 | +24 V SAFE | W04 RED | D2 BAND end | 30-33 | SV1 shaker valve, coil |
| 33 | +24 V SAFE | W05 RED | D3 BAND end | 30-33 | SV2 air blast valve, coil |
| 34 | ML1 – | W03 BLK | N35 + D1 plain end |   | ML1 gate lock, –; N35 to CL-8 P3 Q5 |
| 35 | SV1 – | W04 BLK | N32 + D2 plain end |   | SV1 shaker valve, coil; N32 to CL-8 P2 Q1 |
| 36 | SV2 – | W05 BLK | N36 + D3 plain end |   | SV2 air blast valve, coil; N36 to CL-8 P3 Q6 |
| 37 | +12 V MAIN | N19 | N20 | 37-38 | N19 to 12 V supply PS2 +V; N20 to Fuse F5 LINE |
| 38 | +12 V MAIN | empty | N21 | 37-38 | N21 to Fuse F6 LINE |
| 39 | +12 V LIGHTS | W06 RED | N23 | 39-41 | LT1 cage light, +; N23 to Fuse F6 LOAD |
| 40 | +12 V LIGHTS | W07 RED | N24 | 39-41 | LT2 cap lamps, +; N24 to Sign relay SR1 9 |
| 41 | +12 V LIGHTS | W16 RED | empty | 39-41 | PIR1 occupancy, + |
| 42 | FIRE LOOP FEED | W21 RED | N15 |   | Fire alarm module FA-CR, C; N15 to Fuse F2 LOAD |
| 43 | FIRE LOOP RETURN | W21 BLK | N38 | 43-44 | Fire alarm module FA-CR, NC; N38 to Fire relay FR1 14 |
| 44 | FIRE LOOP RETURN | empty | N39 | 43-44 | N39 to Inhibit relay FR2 A1 |
| 45 | AUDIO GND | W23 BLK + W23 DRN | N51 | 45-46 | A2 input (rack), RCA sleeve; A2 input (rack), RCA sleeve; N51 to CL-8 P8 G (2) |
| 46 | AUDIO GND | empty | N52 | 45-46 | N52 to Fire relay FR1 4 |
| 47 | Spare | empty | empty |   |   |
| 48 | Spare | empty | empty |   |   |
| 49 | Spare | empty | empty |   |   |
| 50 | Spare | empty | empty |   |   |

**Sheet: Checks**

| The arithmetic behind the drawings |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. Change one and the rest follows. |   |   |   |   |
| 1. CL-8 bank current (guide Figure 5) |   |   |   |   |
|   | Bank A | Bank B |   | Note |
| Closet temperature, °F | 104 | 104 |   | Survey, Aug 18, door shut, SM-16 dead |
| Limit at that temperature, A | 1.2 | 1.2 |   | 1.5 A to 25 °C, then straight down to 0.9 A at 55 °C |
| Highest at any cue, A | 0.8952 | 1.0217 |   | Both during the roof fall, 3:20 to 3:34 |
| Result | OK | OK |   |   |
| Closet temperature at which the limit is reached, °F | 131 | 120 |   | The unit itself is rated to 131 °F |
| Every output in the bank on at once, A | 1.2452 | 1.0217 |   | Never happens in the show. Bank A would be over at 104 °F, so test one output at a time |
| Largest single output, A | 0.4625 | 0.4167 |   | Limit 0.5 A each |
| 2. Power supplies |   |   |   |   |
|   | PS1, 24 V | PS2, 12 V |   | Note |
| CL-8 | 0.6 | 0 |   |   |
| FR1 and FR2 coils | 0.053 | 0 |   | All of this goes through the Gauley contact, rated 1 A |
| Input commons and PX1 resistors | 0.05 | 0 |   | 8 inputs at about 4.8 mA, plus R1 and R2 |
| BM1, BM2 | 0.06 | 0 |   |   |
| BR1 coil | 0.016 | 0 |   |   |
| ML1, SV1, SV2 | 1.1333 | 0 |   |   |
| LT3A, LT3B | 0.4625 | 0 |   |   |
| BL1 beacon | 0 | 0.9 |   |   |
| LT1 | 0 | 0.35 |   | Off whenever the beacon is on |
| LT2 | 0 | 0.3 |   |   |
| SGN | 0 | 0.15 |   |   |
| PIR1 | 0 | 0.02 |   |   |
| Everything on at once, A | 2.3748 | 1.72 |   |   |
| Rating, A | 5 | 2 |   |   |
| Result | OK | OK |   |   |
| 3. Audio levels |   |   |   |   |
|   | A1 CH1, cage | A2, floor |   | Note |
| SM-16 full scale, V | 3.882 | 3.882 |   | +14 dBu, floating transformer |
| CL-8 full scale, V | 2 | 1 |   | A1 takes both legs. A2 takes one leg to ground |
| Change, dB | -5.7605 | -11.7811 |   |   |
| Setting as found, dB | -14 | -12 |   |   |
| Setting that would match exactly, dB | -8.2395 | -0.2189 |   |   |
| Setting to use, dB | -8 | 0 |   | A1 moves in 2 dB steps. A2 stops at 0 |
| Difference from today, dB | 0.2395 | 0.2189 |   | Under 1 dB cannot be heard or felt |
| 4. Gate sensor PX1 into input I3 |   |   |   |   |
|   | CL-8 alone | With R1, R2 | Needed | Note |
| Resistance across the input, ohm | none | 2350 |   | Two 4.7K side by side |
| Gate closed: sensor current, mA | 3.5745 | 11.234 | 5 or more | Sensor takes up to 6 V |
| Gate closed: input current, mA | 3.5745 | 3.5745 | 3.0 or more |   |
| Gate open: voltage at the input, V | 9.19 | 3.0633 | 5 or less | Sensor leaks up to 1.7 mA |
| Gate open: input current, mA | 1.7 | 0.3965 | 1.0 or less | CL-8 alone: not defined. The gate could read closed when it is open |
| Heat in each resistor, W |   | 0.0768 | 0.25 or less | Taking 5 V as the sensor drop |

## Man-Trip\_Memo\_to\_Yolanda\_Edwards.docx

[Open the file](output/Man-Trip_Memo_to_Yolanda_Edwards.docx) · Word document, 38 KB

#### Memo: Man-Trip controller replacement

**To:** Yolanda Edwards, Kettle Run Mine Museum **From:** Kelly Salazar, Elk City Stage **Date:** August 25, 2026

The new controller can run the Man-Trip using only parts we already have, with nothing touched outside the closet. The ride in the cage will look, sound and feel the way it does now. Visitors will notice one change: the queue room will lose its background sound. The ride cannot reopen until Gauley Fire has watched an alarm test, so that visit has to be booked by tomorrow, Wednesday, August 26.

##### What will be different

- **The queue room goes quiet.** The picks, water and distant voices will stop. The old controller played three soundtracks at once. The new one plays two, and the cage needs both: one for the voices and effects, one for the shaking floor. Nothing on the shelf can play a third. Attendants can still page. We are leaving the cable in place and labeled, so a small repeating player could bring the sound back when there is money for one.

- **The paging microphone will go dead during a fire alarm.** Today it stays live. Attendants should plan to call people out by voice.

- **Start-up takes about a minute.** After the power comes on, attendants should wait for the drift work lights before starting a show.

##### Why the fire alarm is not a straight swap

The sales rep said the fire alarm wires go straight onto the new controller. We are not doing that. The controller only checks those terminals when its software is running, and as shipped it would freeze the ride with the lights down and the gate locked. Instead, the alarm will work a relay that brings up the house lights, frees the gate and cuts the sound by itself, even if the controller has locked up or is off. Those are the three things the fire marshal holds you to, and the old controller did them in the same direct way.

##### What I need you to line up

| **By Wed., Aug. 26**       | Ask Kimberly Gordon at Gauley to witness a test on the morning of Tuesday, September 1. She needs three business days: Thursday, Friday and Monday. Tell her that her contact will now switch a relay at 24 volts DC, about 0.05 amp, and that the paging microphone will mute in an alarm.                                                                                                                                       |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Before Mon., Aug. 31**   | If you can, let Dylan in for a short look. He needs to measure the space in the rack and find the LP-2 breaker that feeds the lighting controls.                                                                                                                                                                                                                                                                                  |
| **Mon., Aug. 31, night**   | Keep everyone else out of the queue room, cage and drift, cleaners included. The house lights there will be off for part of the night. Dylan needs the closet, the compressor room with panel LP-2, the console key, and the compressor, projector and fog machine ready to run. Please also lend him one person for the testing, to ride the show and watch the gate while he is in the closet. The fire panel stays in service. |
| **Tue., Sept. 1, morning** | The test puts the fire panel into alarm, so do it before opening. Warn your staff, and ask Kimberly who will tell the monitoring desk. Keep the ride shut until the test has passed.                                                                                                                                                                                                                                              |

If Dylan runs out of night or the test has to move, the ride stays shut with the house lights on and the gate free. Wednesday to Friday of that week are still ahead of the Labor Day weekend, but Kimberly would have to agree to a new day.
