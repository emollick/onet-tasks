# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ardmore\_FL-220\_Service\_Manual\_Issue5.pdf

[Open the file](inputs/Ardmore_FL-220_Service_Manual_Issue5.pdf) · PDF, 29 KB

```
--- page 1 of 11 ---
FL-220
FRONT-LOAD BILL CHANGER
Two hoppers, one bill validator
SERVICE AND PARTS MANUAL
Form 220-SM, Issue 5
September 2019
Covers FL-220 units with controller board 220-4100 and power distribution board 220-4200, serial numbers 220-19-0001
and up.
ARDMORE CHANGER CORPORATION
Change machines for laundries, car washes and arcades

--- page 2 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 2
CONTENTS
Section
Page
1
Safety and specifications
2
2
Location of parts
3
3
How a change cycle works
4
4
Display codes, buttons and tests
4
5
Switch and jumper settings
6
6
Wiring
7
7
Service procedures
10
8
Parts
11
SECTION 1. SAFETY AND SPECIFICATIONS
WARNING. Line voltage is present at S1, the line filter and PS1 whenever the cord is plugged in, even with S1 off. Unplug
the cord before replacing fuses, unplugging connectors or checking resistance. Replace fuses only with the same type and
rating.
Table 1. Specifications
Item
Specification
Supply
115 VAC, 60 Hz, 1.6 A, grounded outlet
Bills accepted
$1, $5, $10, $20 US, set by SW1
Coins
$0.25 as shipped; $1 coin by switch setting
Hopper capacity
800 quarters each ($200), H1 and H2 interchangeable
Payout rate
About 10 coins per second from each hopper
Low-coin level
About 80 quarters left in the hopper
Supplies
+24 VDC motors and validator; +12 VDC logic, sensors and lamps
Coin cup lamp LP1, out-of-service lamp LP2
No. 1815, 14 V, 0.20 A, miniature bayonet
Weight
118 lb without coin

--- page 3 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 3
SECTION 2. LOCATION OF PARTS
DOOR (inside view)
CABINET
BILL
VALIDATOR V1
LP2
OUT OF
SERVICE
COIN CUP
LP1  CUP LAMP
DOOR
CABLE
CN7
A2
CONTROLLER
A1
POWER DISTRIBUTION
PS1
POWER SUPPLY
H1
LEFT HOPPER
J21
H2
RIGHT HOPPER
J22
CASH BOX BELOW
Figure 2-1. Door and cabinet
H1 is the left hopper and H2 the right hopper, seen from the front. Each hopper slides on a base rail and is held by one
wing nut. Its 8-pin plug joins the cabinet harness at J21 (H1) or J22 (H2), below the hopper.
Two cables cross the hinge to the door. The lamp cable plugs in at CN7 and carries the out-of-service lamp and the coin
cup lamp. The validator cable runs separately from CN8.
Door switch S4 stops the hoppers when the door is open. Pull its plunger out to the service position to work with the door
open.

--- page 4 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 4
SECTION 3. HOW A CHANGE CYCLE WORKS
1.  At rest the controller enables the validator for the bills selected on SW1 and keeps the out-of-service lamp off.
2.  A bill is taken and stacked. The validator reports its value. The controller works out the number of coins due: 4, 20, 40
or 80 quarters.
3.  The controller picks a hopper according to SW1-5 and grounds its motor return (Q1 for H1, Q2 for H2). +24 V is always
present at the hopper motor, through F1 or F2.
4.  As each coin leaves the hopper it passes the optical coin sensor. The sensor output, which rests near +5 V, is pulled
below 0.5 V once for each coin. The controller counts these pulses at J5 and stops the motor when the count is
reached.
5.  If no pulse is seen for 5 seconds with the motor on, the controller stops the motor, shows a no-count code and takes
the unit out of service. Coins that left the hopper during that time were not counted.
6.  If the low-coin probe opens, the controller finishes the payout from that hopper and then changes to the other one.
When both are low the unit goes out of service.
The coin sensor needs +12 V to work. With no supply its output stays at rest, near +5 V, whatever passes through it.
SECTION 4. DISPLAY CODES, BUTTONS AND TESTS
Table 4-1. Display codes
Code
Meaning
First checks
--
Ready
11
Validator not answering
CN8, F6
12
Validator bill jam
Clear bill path
13
Stacker full
Empty stacker
21
H1 low on coin
Fill hopper. Probe at J21 pins 7 and 8
22
H2 low on coin
Fill hopper. Probe at J22 pins 7 and 8
20
Both hoppers low; unit out of service
Fill hoppers
23
H1 motor ran, no coins counted
See Table 4-2
24
H2 motor ran, no coins counted
See Table 4-2
25
Coin counted with motor off
Coin stuck in sensor; sensor output grounded
31
Door open
S4
41
Memory error
Replace A2
Table 4-2. No-count codes 23 and 24
What is seen
Where to look
Motor does not turn
F1 or F2; +24 V at hopper pin 1; motor return at pin 2; hopper
Motor turns, no coins leave
Hopper empty, coin jam, agitator
Motor turns, coins leave, not counted
Sensor +12 V at hopper pin 4 to pin 5; sensor lens dirty; count wire from pin 6
to A2 J5; sensor
Moves with the hopper when H1 and H2 are
exchanged
The hopper
Stays in the same position when H1 and H2 are
exchanged
Wiring, fuses or controller
Table 4-3. Buttons
Button
Use
S2 RESET
Codes 23, 24, 25 and 12 stay on until cleared. Hold S2 for 3 seconds after the fault is put right. The other
codes clear by themselves
S3 TEST
Press once: H1 pays 5 coins. Press again: H2 pays 5 coins. Press again: LP2 lights for 5 seconds. S4 must
be in the service position
S3 held 3 seconds
Shows total coins paid since last clear, H1 then H2

--- page 5 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 5
Table 4-4. Voltages
Point, meter on DC volts
Normal
Hopper pin 1 to pin 3
23 to 25 V at all times
Hopper pin 2 to pin 3
23 to 25 V motor off; under 1 V motor running
Hopper pin 4 to pin 5
11.5 to 12.6 V at all times
Hopper pin 6 to pin 5
4.5 to 5.1 V at rest; flickers down as coins pass (meter will not show each
pulse)
Across a good fuse, power on
0 V
Across a blown fuse, power on
The supply voltage for that fuse, if its load is connected
F3, F4, F5 supply side to 12 V common
11.5 to 12.6 V

--- page 6 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 6
SECTION 5. SWITCH AND JUMPER SETTINGS
SW1 is an 8-position switch on the A2 board. The controller reads SW1 and JP3 only when power comes on. Turn S1 off,
make the change, wait 10 seconds and turn S1 on.
Table 5-1. SW1
SW1
ON
OFF
Shipped
1
Accept $1
Refuse $1
ON
2
Accept $5
Refuse $5
ON
3
Accept $10
Refuse $10
ON
4
Accept $20
Refuse $20
ON
5
Hoppers take turns, one payout each
H1 pays until low, then H2
OFF
6
H1 holds $1 coin
H1 holds quarters
OFF
7
H2 holds $1 coin
H2 holds quarters
OFF
8
Validator test: bills are read and returned
Normal
OFF
SW1-5 ON. After each bill the controller uses the other hopper for the next one. If one hopper is low, all payouts come from
the other until it has been filled. Both hoppers must hold the same coin.
Table 5-2. Jumpers
Jumper
Both pins joined
Open (or on one pin)
Shipped
JP1
Serial port to printer
Serial port to audit tool
Open
JP2
Factory use
Normal
Open
JP3
H2 shut off. The unit runs on H1 only and ignores
SW1-5, SW1-7 and the H2 low-coin probe
Both hoppers in use
Open
With JP3 joined the unit goes out of service (code 20) when H1 is low. H2 may be left in place or taken out.

--- page 7 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 7
SECTION 6. WIRING
J1
from PS1
J2
24 V out
J3
12 V out
F1
3 A SLOW
F2
3 A SLOW
F3
1 A FAST
F4
1 A FAST
F5
2 A FAST
F6
2 A FAST
A1  POWER DISTRIBUTION BOARD  220-4200
In every holder the supply side is toward the top edge (J1).
Figure 6-1. Power distribution board A1
Table 6-1. Fuses
Fuse
Rating (5 x 20 mm, 250 V)
Supply
Output
Feeds
F1
3 A slow
+24 V
J2 pin 1
H1 motor
F2
3 A slow
+24 V
J2 pin 2
H2 motor
F3
1 A fast
+12 V
J3 pin 1
H1 coin sensor; out-of-service lamp LP2
F4
1 A fast
+12 V
J3 pin 3
H2 coin sensor; coin cup lamp LP1
F5
2 A fast
+12 V
J3 pin 2
Controller A2
F6
2 A fast
+24 V
J2 pin 3
Validator V1
J2 pin 4 is 24 V common. J3 pins 4, 5, 6 and 7 are 12 V common. Pin 1 is at the left end of every connector.
Table 6-2. Hopper receptacles
Pin
Use
J21 (H1) wire
J22 (H2) wire
1
Motor +24 V
51 RED
52 RED/YEL
2
Motor return, switched
53 BRN
54 BRN/YEL
3
Chassis ground
GRN/YEL
GRN/YEL
4
Sensor +12 V
63 ORG
64 ORG/BLK
5
Sensor common
67 BLK/WHT
68 BLK/WHT
6
Coin count out
73 VIO
74 VIO/YEL
7
Low-coin probe
75 GRY
76 GRY/YEL
8
Probe common
77 BLK
78 BLK
Table 6-3. CN7, door lamps (cabinet and door side)
Pin
Use
Wire
1
LP2 +12 V
61 ORG/WHT
2
LP2 return, switched by A2
66 WHT/ORG
3
LP1 +12 V
65 ORG/BLU
4
LP1 return
69 BLK/BLU

--- page 8 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 8
LINE CORD
115 VAC 60 Hz
GRN, door and cabinet studs
BLK
WHT
S1 5 A
POWER SW./BREAKER
LINE
FILTER
PS1
24 VDC 6 A
12 VDC 3 A
DC commons tied to
chassis here only
A1  POWER DISTRIBUTION
41 RED  +24 V
1
42 BLK  24 V common
2
43 ORG  +12 V
3
44 BLK/WHT  12 V common
4
J1
+24
F1  3 A
1
51 RED  H1 motor, Fig. 6-3
+24
F2  3 A
2
52 RED/YEL  H2 motor, Fig. 6-3
+24
F6  2 A
3
+12
F3  1 A
1
63 ORG  H1 sensor, LP2, Fig. 6-3
+12
F5  2 A
2
+12
F4  1 A
3
64 ORG/BLK  H2 sensor, LP1, Fig. 6-3
J2
J3
71 BLU
V1
BILL VALIDATOR
data: CN8
to A2 J6
COM
24 V common
4
J2
COM
12 V common
7
J3
(also J3-4, 5, 6)
72 BLK/BLU
A2  CONTROLLER
220-4100
62 YEL
1
J1
70 BLK/WHT
2
J1
J4, J5: Fig. 6-3
SW1, JP3: Section 5
S4 DOOR SWITCH
pull out = service
81, 82 GRY
J7
Figure 6-2. Power and logic

--- page 9 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 9
F1
F2
24 V COM
F3
F4
12 V COM
12 V COM
12 V COM
A1  POWER
DISTRIBUTION
220-4200
J2
J3
Q1
Q2
Q3
24 V COM
H1 count
H1 low
COM
H2 count
H2 low
COM
A2  CONTROLLER
220-4100
J4
J5
SP1
SP2
51 RED
51 RED
52 RED/YEL
52 RED/YEL
63 ORG
63 ORG
64 ORG/BLK
64 ORG/BLK
67 BLK/WHT
67 BLK/WHT
68 BLK/WHT
68 BLK/WHT
69 BLK/BLU
69 BLK/BLU
53 BRN
53 BRN
54 BRN/YEL
54 BRN/YEL
66 WHT/ORG
66 WHT/ORG
73 VIO
73 VIO
75 GRY
75 GRY
77 BLK
77 BLK
74 VIO/YEL
74 VIO/YEL
76 GRY/YEL
76 GRY/YEL
78 BLK
78 BLK
61 ORG/WHT
65 ORG/BLU
1
2
4
1
3
4
5
6
1
2
3
4
1
2
3
4
5
6
J21
H1  LEFT HOPPER
1
motor +24 V
2
motor return
3
chassis ground
4
sensor +12 V
5
sensor common
6
coin count out
7
low-coin probe
8
probe common
GRN/YEL
M
COIN SENSOR
(optical, open
collector)
J22
H2  RIGHT HOPPER
1
motor +24 V
2
motor return
3
chassis ground
4
sensor +12 V
5
sensor common
6
coin count out
7
low-coin probe
8
probe common
GRN/YEL
M
COIN SENSOR
(optical, open
collector)
CN7
door lamp connector, cabinet side of hinge
1
2
3
4
HINGE
LP2
OUT OF SERVICE
61 ORG/WHT
66 WHT/ORG
LP1
COIN CUP LAMP
65 ORG/BLU
69 BLK/BLU
NOTES
1. A dot is a connection. Lines that cross without a dot are not connected.
2. SP1 and SP2 are crimp splices in the cabinet harness, 4 in. from the A1 board.
3. Motor and sensor harness 20 AWG. Lamp wires 22 AWG.
4. J5 pins 1 and 4 each have 4.7k to +5 V on the A2 board. J4 pin 4 to A1 J2 pin 4, 55 BLK (not drawn).
Figure 6-3. Hoppers and door lamps

--- page 10 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 10
SECTION 7. SERVICE PROCEDURES
7.1 Taking out a hopper
1.  Turn S1 off and unplug the cord.
2.  Scoop out the coin. A full hopper weighs over 12 lb.
3.  Loosen the wing nut, slide the hopper forward and lift. Unplug the 8-pin connector.
4.  Refit in reverse. Seat the plug until both latches click.
7.2 Replacing a fuse
Unplug the cord. Take the fuse out and check it out of its holder: a good fuse reads under 1 ohm. A fuse that opens again
soon after it is replaced has a fault on its load. Find the fault first. Do not fit a higher rating.
7.3 Finding a short on a fused output
1.  Unplug the cord and take out the fuse.
2.  Unplug the loads on that output one at a time (Table 6-1 and Fig. 6-3).
3.  Measure from the load side of the fuse holder to common with each load off. The load whose removal makes the short
go away is the one at fault.
4.  Lamps read only a few ohms when cold. Take the lamp out of its socket before checking lamp wiring.
7.4 Door lamp cable
The cable (220-3307) runs from CN7 around the hinge to both lamp sockets and is replaced as one piece. It must lie in the
two hinge clips with enough slack for the door to open fully and must not pass between the door edge and the cabinet. With
the lamps out of their sockets there must be an open circuit between all four wires at the door half of CN7 and from each
wire to the door.
The unit can be run with CN7 unplugged. The coin cup lamp and the out-of-service lamp will not light. Codes and lock-out
work as normal.
Conductors that are crushed but not cut may be repaired by cutting out the damaged part and joining each wire with an
insulated crimp butt splice, splices staggered and covered with heat-shrink tubing, placed clear of the hinge clips.
7.5 Cleaning a coin sensor
Wipe both lenses with a dry cotton swab at each coin fill. Do not use solvent.
7.6 Checks before returning the unit to service
1.  Hold S2 for 3 seconds. The display must show two dashes.
2.  Press S3 once for each hopper. Count the coins: 5 from H1, then 5 from H2.
3.  Close the door. Put in one bill of each value accepted and count the coins: 4 for $1, 20 for $5, 40 for $10, 80 for $20.
4.  Put in a bill of any value switched off. It must come back.

--- page 11 of 11 ---
Ardmore FL-220
Form 220-SM Issue 5
Page 11
SECTION 8. PARTS
Table 8-1. Parts
Part no.
Description
Used
220-4100
Controller board A2
1
220-4200
Power distribution board A1
1
220-4310
Power supply PS1
1
220-5000
Hopper, complete with coin sensor
2
220-5012
Coin sensor, hopper
2
220-5020
Agitator disc, quarter
2
220-3301
Cabinet harness
1
220-3307
Door lamp cable, CN7 to LP1 and LP2, with sockets
1
220-3309
Validator cable
1
220-3315
Hinge clip, cable
2
220-6401
Fuse, 1 A fast, 5 x 20 mm (F3, F4)
2
220-6402
Fuse, 2 A fast, 5 x 20 mm (F5, F6)
2
220-6413
Fuse, 3 A slow, 5 x 20 mm (F1, F2)
2
220-6500
Lamp, No. 1815
2
220-7010
Bill validator V1
1
220-8002
Door switch S4
1
220-8110
Jumper, 2-pin
1
```

## Corliss\_3508\_Service\_Manual\_RevD.pdf

[Open the file](inputs/Corliss_3508_Service_Manual_RevD.pdf) · PDF, 45 KB

```
--- page 1 of 12 ---
CORLISS VENDING EQUIPMENT CO.
MODEL 3508
GLASSFRONT MERCHANDISER
5 trays, 8 columns. Snack and laundry-supply versions
SERVICE MANUAL
Form 3508-SM, Revision D
June 2017
Covers serial numbers 3508-01001 and up. The tray motor harness was changed at serial number 3508-04500. Use the
wiring figure that matches the serial number on the plate inside the door, upper hinge side.
Keep this manual with the machine.

--- page 2 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 2
CONTENTS
Section
Page
1
Safety and specifications
2
2
Location of components
3
3
Service mode, motor test, display messages
4
4
How the tray motors are driven
5
5
Wiring
6
6
Removal, repair and adjustment
10
7
Troubleshooting
11
8
Service parts
12
SECTION 1. SAFETY AND SPECIFICATIONS
WARNING. 115 VAC is present at the line cord, CB1 and the primary of T1 whenever the machine is plugged in. Pull the
plug before removing the harness cover, unplugging or plugging any board connector, or making any resistance check.
Voltage checks in Section 4 are on 24 V circuits only; keep clear of T1.
CAUTION. Unplugging P4 or P5 with power on will damage U9 and the row drivers.
Table 1-1. Specifications
Item
Specification
Supply
115 VAC, 60 Hz, 2.5 A, grounded outlet
Control / motor supply (VM)
24 VDC regulated on controller board, 23.0 to 25.0 V at TP2
Tray motor
24 VDC gearmotor with home cam switch, 90 to 160 mA running. One part number for all
positions
Motor winding
90 to 130 ohms between motor leads, diode excluded
Selections
36 as shipped in laundry-supply version (trays A-D 8 each, tray E 4 wide)
MDB
24 VDC nominal, Level 2 or 3 coin mechanism, Level 1 bill acceptor
Weight
590 lb empty

--- page 3 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 3
SECTION 2. LOCATION OF COMPONENTS
TRAY A
TRAY B
TRAY C
TRAY D
TRAY E  (wide)
DELIVERY BIN
DISPLAY
KEYPAD
BILL
COIN
FRONT, DOOR CLOSED
CABINET, DOOR OPEN, TRAYS OUT
BACK WALL
JA
JB
JC
JD
JE
CN1
HARNESS COVER 3508-1180
(4 screws, 1/4 in. hex)
Figure 2-1. Cabinet
The controller board is on the inside of the door behind a hinged cover (one thumbscrew). The tray motor harness leaves
P4 and P5, crosses at the hinge, and joins the cabinet harness at CN1 on the right-hand wall. From CN1 it runs up or down
the right rear corner behind the harness cover to the five tray receptacles, JA through JE. Each tray carries a 12-pin plug at
its right rear corner that enters the receptacle when the tray is pushed home.
Trays are lettered A to E from top to bottom. Columns are numbered 1 to 8 from left to right. On a wide tray only the
odd-numbered motors are fitted, and each turns two spirals through a coupler.
The door switch S1 is at the top of the opening, latch side. With the door open S1 removes VM from the tray motors. Pull
the plunger out to the service position to run motors with the door open. It resets when the door is closed.

--- page 4 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 4
SECTION 3. SERVICE MODE, MOTOR TEST, DISPLAY MESSAGES
3.1 Entering service mode
Open the door, pull S1 to the service position, and press the black SERVICE button on the controller cover. The display
shows SERVICE. Enter a function number from the keypad. Press CLR to leave a function. Press SERVICE again, or
leave the keypad alone for 90 seconds, to return to sales.
Table 3-1. Service functions
Key
Function
What it does
1
Set price
By selection, tray or whole machine
2
Sales counters
Cash, coin and bill totals; vends by selection
3
Error list
Shows stored errors, newest first. Hold CLR 3 seconds to erase
4
Coin mechanism
Pay out / fill tubes
5
Motor test
5 then # runs every motor in order, A1 first. 5 then a selection (for example 5 B 2) runs that
motor only
6
Motor recount
Finds the motors now fitted and stores that as the machine setup. Shows the number stored
7
Display and lighting test
8
Time and date
3.2 Motor test
During the test the controller turns on the row for the tray and, about 0.2 second later, the column for the motor. If it sees no
motor current it holds both on for 1 second, records NO MTR and goes on to the next selection. If it sees current it runs the
motor one full turn and stops it at home.
At the end the display shows the motors found against the number stored, for example "36 OF 36". A motor that turns but
does not find home is counted as found.
NOTE. Do not use function 6 to clear a NO MTR message. Recount removes the missing selections from the setup and the
machine will then treat them as not fitted. Use it only after a tray has been changed from standard to wide or back.
3.3 Sales after an error
A selection with a stored NO MTR, JAM or NO HOME error is taken out of sale and shows SOLD OUT. It is returned to
sale when it passes function 5, or when the error is erased in function 3.
3.4 Display messages
Table 3-2. Display messages
Message
Meaning
NO MTR (sel.)
Less than 20 mA drawn when the row and column for this selection were turned on. Motor, its wiring or a
driver is open
JAM (sel.)
Motor drew more than 450 mA for 2 seconds. Product or spiral is bound
NO HOME (sel.)
Motor ran for 8 seconds and the home signal was not seen. Cam switch in the motor is not opening, or
the motor is stalled below jam current
LO VM
Motor supply under 19 V at TP2. Check F3, T1
DOOR
Door open, S1 not in service position
EXACT CHANGE
Coin tubes low. Normal
COIN ERR / BILL ERR
No reply on the MDB from this device. Check P2, F2
SETUP
Memory was cleared. Prices and motor count must be entered again

--- page 5 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 5
SECTION 4. HOW THE TRAY MOTORS ARE DRIVEN
The 40 possible motor positions are wired as a matrix of 5 rows (trays) and 8 columns. Each motor is connected between
one row wire and one column wire. To run a motor the controller switches +24 V (VM) to its row through a row driver, Q1 to
Q5, and grounds its column through one section of U9. Only the motor where the live row and the grounded column meet
can run. A blocking diode on each motor stops current from finding its way back through the other motors.
Each column output also has a 10,000 ohm resistor on the board to VM, so a good column pin at P5 rests near 24 V and is
pulled down when the column is turned on.
Home. A cam in the gearmotor opens a switch for a moment once each turn, which puts a resistor in series with the motor.
The controller sees the short dip in motor current and stops the motor. The switch is sealed in the motor and is not serviced
separately. The home signal uses the same two wires as the motor; there is no separate home wire.
Table 4-1. Normal motor circuit voltages
Measure from TP1 (DC common) to
At rest
While that motor is being tested
TP2 (VM)
23 to 25 V
23 to 25 V
Row pin at P4
0 V
23 to 25 V
Column pin at P5
23 to 25 V
0.7 to 1.3 V
Row pin 1 at the tray receptacle
0 V
23 to 25 V
Column pin at the tray receptacle, tray plugged in
23 to 25 V
0.7 to 1.3 V
Fit the meter probe into the wire side of the connector alongside the terminal. Do not force a probe into the front of a tray
receptacle; a spread terminal will not grip the tray plug.
TRAYS A-D (8 selections)
ROW  pin 1
M
1
3
M
2
4
M
3
5
M
4
6
M
5
7
M
6
8
M
7
9
M
8
10
TRAY PLUG pin
TRAY E, WIDE (4 selections)
ROW  pin 1
M
1
3
M
3
5
M
5
7
M
7
9
TRAY PLUG pin
Figure 4-1. Wiring inside the trays

--- page 6 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 6
SECTION 5. WIRING
P1
24 VAC in
P2
MDB
P3
keypad / display
P6
door sw.
P4
rows (8)
P5
columns (10)
P7
LED strip
U9  ULN2803A
Q1
Q2
Q3
Q4
Q5
U1  CPU
F1
F2
F3
TP1 DC COM
TP2 VM
LED1 CPU run (blinks)
LED2 VM on
Pin 1 is at the left end of every connector.
Figure 5-1. Controller board 3508-4100
LINE CORD
115 VAC 60 Hz
BLK
WHT
CB1
5 A
GRN, cabinet stud
T1
115 / 24 VAC
100 VA
A1
CONTROLLER
21 YEL
1
22 YEL/BLK
3
P1
F1 5 A: 24 VAC in
F2 3 A: MDB
F3 3 A: motors (VM)
P6
25 GRY
1
26 GRY/BLK
2
S1 DOOR
pull out = service
P7
27 WHT
1
28 BLK
2
LED STRIP
24 VDC
P2
RED  +DC
1
BLK  DC return
2
GRN  master receive
4
WHT  master transmit
5
BLK/WHT  comm. common
6
COIN
MECH
+ BILL
ACCEPTOR
MDB pin 3: no connection
P3 keypad / display: ribbon
P4, P5 motors: see Fig. 5-3, 5-4
Figure 5-2. Power, door switch, lighting and MDB
Wire colors are given as body / stripe. WHT/BLU is a white wire with a blue stripe.

--- page 7 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 7
5.2 Connector tables, tray motor circuits
Table 5-1. Rows
Function
Driver
P4 pin
CN1 pin
Receptacle
Serials to 3508-04499
Serials 3508-04500 and
up
Row A
Q1
1
1
JA pin 1
1 BLK/BRN
31 RED/BRN
Row B
Q2
2
2
JB pin 1
2 BLK/ORG
32 RED/ORG
Row C
Q3
3
3
JC pin 1
3 BLK/YEL
33 RED/YEL
Row D
Q4
5
4
JD pin 1
4 BLK/GRN
34 RED/GRN
Row E
Q5
6
5
JE pin 1
5 BLK/BLU
35 RED/BLU
Table 5-2. Columns
Function
Driver
P5 pin
CN1 pin
Receptacle
Serials to 3508-04499
Serials 3508-04500 and
up
Column 1
U9 pin 18
1
8
JA to JE pin 3
11 BRN
41 WHT/BRN
Column 2
U9 pin 17
2
9
JA to JE pin 4
12 RED
42 WHT/RED
Column 3
U9 pin 16
3
10
JA to JE pin 5
13 ORG
43 WHT/ORG
Column 4
U9 pin 15
5
11
JA to JE pin 6
14 YEL
44 WHT/YEL
Column 5
U9 pin 14
6
12
JA to JE pin 7
15 GRN
45 WHT/GRN
Column 6
U9 pin 13
7
13
JA to JE pin 8
16 BLU
46 WHT/BLU
Column 7
U9 pin 12
8
14
JA to JE pin 9
17 VIO
47 WHT/VIO
Column 8
U9 pin 11
9
15
JA to JE pin 10
18 GRY
48 WHT/GRY
Receptacle pin 2 is a key plug. Pins 11 and 12 are not used.
Order of the column loop. Serials to 3508-04499: CN1, JA, JB, JC, JD, JE (harness enters at the top). Serials
3508-04500 and up: CN1, JE, JD, JC, JB, JA (harness enters at the bottom).
A column that is dead in every tray is open ahead of the first receptacle, or its driver section is bad. A column that is dead
in some trays and good in others has a break in the loop.

--- page 8 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 8
A1 CONTROLLER BOARD
3508-4100 (inside door)
ROW DRIVERS
+24 VM switched
COLUMN SINKS
U9  ULN2803A
P4
P5
CN1
15-pin
Q1
1
1 BLK/BRN
1
1
Q2
2
2 BLK/ORG
2
2
Q3
3
3 BLK/YEL
3
3
Q4
5
4 BLK/GRN
4
4
Q5
6
5 BLK/BLU
5
5
pin 18
1
11 BRN
8
11 BRN
11
11
11
11
pin 17
2
12 RED
9
12 RED
12
12
12
12
pin 16
3
13 ORG
10
13 ORG
13
13
13
13
pin 15
5
14 YEL
11
14 YEL
14
14
14
14
pin 14
6
15 GRN
12
15 GRN
15
15
15
15
pin 13
7
16 BLU
13
16 BLU
16
16
16
16
pin 12
8
17 VIO
14
17 VIO
17
17
17
17
pin 11
9
18 GRY
15
18 GRY
18
18
18
18
1
3
4
5
6
7
8
9
10
11
12
JA   TRAY A
1
3
4
5
6
7
8
9
10
11
12
JB   TRAY B
1
3
4
5
6
7
8
9
10
11
12
JC   TRAY C
1
3
4
5
6
7
8
9
10
11
12
JD   TRAY D
1
3
4
5
6
7
8
9
10
11
12
JE   TRAY E
C1
C2
C3
C4
C5
C6
C7
C8
NOTES
1. Pins are drawn in electrical order for clarity,
    not as they sit in the housing.
2. Solid black pin = key plug, no wire.
3. Column wires loop from tray receptacle to tray
    receptacle. At each loop point two wires share
    one double-crimp terminal. No soldered splices.
4. Row wires run direct from CN1 to own receptacle.
5. All harness wire 20 AWG stranded, 300 V.
6. No wire: CN1 pins 6, 7; P4 pins 4 (key), 7, 8;
    P5 pins 4 (key), 10.
Figure 5-3. Tray motor harness, serials 3508-01001 to 3508-04499

--- page 9 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 9
A1 CONTROLLER BOARD
3508-4100 (inside door)
ROW DRIVERS
+24 VM switched
COLUMN SINKS
U9  ULN2803A
P4
P5
CN1
15-pin
Q1
1
31 RED/BRN
1
31
Q2
2
32 RED/ORG
2
32
Q3
3
33 RED/YEL
3
33
Q4
5
34 RED/GRN
4
34
Q5
6
35 RED/BLU
5
35
pin 18
1
41 WHT/BRN
8
41 WHT/BRN
41
41
41
41
pin 17
2
42 WHT/RED
9
42 WHT/RED
42
42
42
42
pin 16
3
43 WHT/ORG
10
43 WHT/ORG
43
43
43
43
pin 15
5
44 WHT/YEL
11
44 WHT/YEL
44
44
44
44
pin 14
6
45 WHT/GRN
12
45 WHT/GRN
45
45
45
45
pin 13
7
46 WHT/BLU
13
46 WHT/BLU
46
46
46
46
pin 12
8
47 WHT/VIO
14
47 WHT/VIO
47
47
47
47
pin 11
9
48 WHT/GRY
15
48 WHT/GRY
48
48
48
48
1
3
4
5
6
7
8
9
10
11
12
JA   TRAY A
1
3
4
5
6
7
8
9
10
11
12
JB   TRAY B
1
3
4
5
6
7
8
9
10
11
12
JC   TRAY C
1
3
4
5
6
7
8
9
10
11
12
JD   TRAY D
1
3
4
5
6
7
8
9
10
11
12
JE   TRAY E
C1
C2
C3
C4
C5
C6
C7
C8
NOTES
1. Pins are drawn in electrical order for clarity,
    not as they sit in the housing.
2. Solid black pin = key plug, no wire.
3. Column wires loop from tray receptacle to tray
    receptacle. At each loop point two wires share
    one double-crimp terminal. No soldered splices.
4. Row wires run direct from CN1 to own receptacle.
5. All harness wire 20 AWG stranded, 300 V.
6. No wire: CN1 pins 6, 7; P4 pins 4 (key), 7, 8;
    P5 pins 4 (key), 10.
Figure 5-4. Tray motor harness, serials 3508-04500 and up

--- page 10 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 10
SECTION 6. REMOVAL, REPAIR AND ADJUSTMENT
6.1 Removing a tray
1.  Take the product off the tray. A loaded tray can weigh 45 lb.
2.  Lift the front of the tray about 1 in. to clear the roller stop and pull it straight out. The plug leaves the receptacle in the
last 2 in. of travel.
3.  When refitting, push the tray fully back until the front drops over the stop. If it does not drop, the plug is not home.
6.2 Changing a tray motor
1.  Pull the line cord. Remove the tray.
2.  Note the position of the spiral, then pull the spiral forward off the motor coupler.
3.  Unplug the two-wire motor connector from the tray harness. It is keyed.
4.  Press the two latches and push the motor back out of the tray rail.
5.  Fit the replacement the same way. Motors are shipped stopped at home. If a used motor is fitted, plug it in and run
function 5 for that selection before fitting the spiral, so that it stops at home.
6.  Fit the spiral with its front end pointing straight down (6 o'clock) with the motor at home.
7.  Refit the tray and run function 5 for that selection. Check the spiral stops within 1/4 turn of where it began, and that one
item drops for one turn.
6.3 Reaching the tray motor harness
1.  Pull the line cord. Remove trays as needed to clear the right rear corner.
2.  Take out the four 1/4 in. hex screws and lift off harness cover 3508-1180.
3.  Each receptacle is held by two spring ears. Squeeze them and push the receptacle out toward the corner to see the
wire side.
6.4 Harness repair
Receptacle terminals are 0.093 in. sockets. To take one out, use extraction tool 3508-9002 from the front and draw the wire
out of the back. Where two wires share a terminal use double-crimp terminal 3508-3322 and crimp both conductors and
both insulations. Do not solder crimp terminals and do not leave twisted splices behind the cover. A broken loop wire may
be replaced from terminal to terminal, or joined with one insulated crimp butt splice placed at least 2 in. from the receptacle.
Use 20 AWG stranded wire, 300 V. Tie the bundle so the tray plug cannot rub it.
After any harness repair, check with the cord pulled: less than 1 ohm from the P5 pin (P5 unplugged) to the same column
at every receptacle, and open circuit to the neighboring columns and to the cabinet. Remove all five trays from their
receptacles for this check.

--- page 11 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 11
SECTION 7. TROUBLESHOOTING
Table 7-1. Troubleshooting
Symptom
Likely cause
Check
No motors run
VM missing; S1; P4/P5 off; controller
LED2, TP2 voltage, F3. S1 in service position
All motors in one tray NO MTR
Tray not pushed home; row wire open; row
driver
Tray seating. Row voltage at P4 and at receptacle
pin 1
Same column NO MTR in every
tray
Column wire open between P5 and first
receptacle; U9 section
Column voltage at P5 (Table 4-1)
Same column NO MTR in some
trays
Column loop open
Find last good and first bad receptacle in loop
order
One selection NO MTR
Motor or its two-wire connector; tray harness
Exchange motor with a neighbor and see if the
fault moves
One selection NO HOME, motor
turns freely
Cam switch in motor
Exchange motor with a neighbor and see if the
fault moves. Replace motor
One selection JAM
Product too wide for spiral; spiral rubbing
Run empty. If it runs, change spiral pitch
Motor overruns, double vend
Motor not stopping at home; spiral end set
wrong
Function 5; para. 6.2
All motors turn slowly, LO VM
Low line voltage; T1
Line voltage at the outlet, 24 VAC at P1
Coins and bills both refused
MDB supply
F2; 24 V at P2 pins 1 and 2
Display dark
CB1, cord, F1
24 VAC at P1 pins 1 and 3
Two motors run at once
Shorted blocking diode; shorted U9 section
Unplug trays one at a time

--- page 12 of 12 ---
Corliss Model 3508
Form 3508-SM Rev. D
Page 12
SECTION 8. SERVICE PARTS
Table 8-1. Parts
Part no.
Description
Used
3508-4100
Controller board A1
1
3508-2210
Tray motor with diode and connector, all positions
36
3508-2214
Coupler, wide selection
4
3508-2230
Spiral, 12 count, 2-1/2 in.
as fitted
3508-2231
Spiral, 15 count, 2 in.
as fitted
3508-3301
Tray motor harness, cabinet side, serials to 04499
1
3508-3302
Tray motor harness, cabinet side, serials 04500 and up
1
3508-3310
Harness, board to CN1
1
3508-3320
Terminal, socket, 0.093 in., single, 18-22 AWG
as req.
3508-3322
Terminal, socket, 0.093 in., double crimp, 2 x 20 AWG
as req.
3508-3330
Receptacle housing, 12-pin
5
3508-9002
Extraction tool, 0.093 in. terminals
-
3508-1180
Harness cover
1
3508-5001
Door switch S1
1
3508-5105
Fuse, F2 / F3, 3 A slow, 5 x 20 mm
2
3508-5107
Fuse, F1, 5 A slow, 5 x 20 mm
1
3508-5200
Transformer T1
1
3508-6010
LED strip, 24 V
2
```

## Larry notes 3-11.docx

[Open the file](inputs/Larry%20notes%203-11.docx) · Word document, 38 KB

**Spring Garden store, what I found Weds 3/11**

Larry K. Hassan talked me through on the phone which plugs and pin numbers to put the meter on. Red lead on the pin, black lead where it says.

**1. CHANGER**

Plate: Ardmore FL-220, serial 220-19-0347. Switched off at the wall since Sat 3/7 except while I was testing.

- Code 24 showing, out of service light on. Hold the reset and it goes to two dashes, then does it again the next time the right hopper pays.

- Sat the left hopper was down low (code 21) so it was paying from the right. Customer put in a \$5 and got 49 quarters, then it quit. I tried a \$1 and it dumped a big pile too.

- Test button: left one pays 5 and stops. Right one runs about 5 seconds, coins pouring out, then code 24.

- Swapped the two hoppers left for right. The good one does it on the right side and the "bad" one counts fine on the left. Put them back where they were. Cleaned the little lenses on both.

- Light over the coin cup is out too. Put a new 1815 bulb in, still nothing. It had been flickering for a week or so before.

- Cable that goes to the lights on the door is mashed flat at the hinge, bottom clip is missing and it has been getting shut in the door. Left it alone.

- Have not pulled any fuses. Did not know which was which.

Readings, power on, door switch pulled out:

| **Where**                      | **Left plug J21**      | **Right plug J22** |
|--------------------------------|------------------------|--------------------|
| pin 1 to pin 3                 | 24.2                   | 24.2               |
| pin 2 to pin 3, sitting        | 24.2                   | 24.2               |
| pin 2 to pin 3, running        | 0.6                    | 0.6                |
| pin 4 to pin 5                 | 12.1                   | 0.0                |
| pin 6 to pin 5, sitting        | 4.9                    | 4.9                |
| pin 6 to pin 5, coins going by | jumps around, 3 to 4.5 | 4.9, never moves   |

Little switches on the board now (SW1): 1, 2, 3, 4 ON. 5, 6, 7, 8 OFF. JP3 has its jumper hanging on one pin.

**2. GLASSFRONT**

Plate: Corliss 3508, serial 3508-06218. Trays A B C D regular, tray E is the wide one for the soap boxes (E1 E3 E5 E7).

Ran motor test 5 \# twice, same both times. End of test said 33 OF 36.

| **Tray** | **1** | **2** | **3**   | **4** | **5** | **6**  | **7** | **8** |
|----------|-------|-------|---------|-------|-------|--------|-------|-------|
| A        | ok    | ok    | ok      | ok    | ok    | NO MTR | ok    | ok    |
| B        | ok    | ok    | NO HOME | ok    | ok    | NO MTR | ok    | ok    |
| C        | ok    | ok    | ok      | ok    | ok    | NO MTR | ok    | ok    |
| D        | ok    | ok    | ok      | ok    | ok    | ok     | ok    | ok    |
| E        | ok    | \-    | ok      | \-    | ok    | \-     | ok    | \-    |

- C6 quit first that I noticed, so I put in the new motor we had on the shelf (3508-2210). No change. Then saw A6 and B6 were out too. New motor is still in C6. The old one is in the office drawer, looks fine.

- B3 just keeps going round and round then stops wherever. Before it went SOLD OUT people were getting two bags. Nothing jammed, spiral spins free with the tray empty.

- All trays pushed in till they dropped. Did not do the recount, book says not to.

Readings, power on, door switch pulled out, black lead on TP1:

| **Where**                                      | **Sitting** | **While it tests**                             |
|------------------------------------------------|-------------|------------------------------------------------|
| TP2                                            | 24.1        | 24.1                                           |
| Board plug P5 pin 7 (white w/ blue)            | 24.1        | testing C6: drops to 1.0, then back            |
| same pin                                       | 24.1        | testing D6: drops to 1.0, and D6 turns         |
| Tray C plug in the back, pin 1                 | 0           | testing C6: 24.0                               |
| Tray C plug in the back, pin 8 (white w/ blue) | 0           | testing C6: 23.4 the whole time, does not drop |

What I have: digital meter, crimper for insulated terminals and for open barrel pins, butt splices, heat shrink, zip ties, 20 and 22 ga. stranded hookup wire, nut drivers, soldering iron. No pin puller. No spare fuses.
