# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_LVR-8\_Service\_Manual\_4520-900.pdf

[Open the file](inputs/Corvane_LVR-8_Service_Manual_4520-900.pdf) · PDF, 21 KB

```
--- page 1 of 8 ---
CORVANE RAIL SYSTEMS
LVR-8 Locomotive Video Recorder
Installation and Service Manual
Publication 4520-900, Revision F, August 2024
Applies to LVR-8 recorders, serial numbers 08-1000 and up, firmware 5.x
Section
Title
1
Description
2
Specifications
3
Connectors and internal circuits
4
Commissioning
5
Event codes and maintenance screen
6
Locating trouble
7
Service parts
WARNING. Locomotive battery circuits can hold 74 VDC or more with the engine shut down. Remove power at the
recorder breaker before disconnecting J1, J2 or J5. Work on cab roofs only under the railroad's own fall protection
and equipment protection rules.

--- page 2 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 2
1  Description
The LVR-8 records up to eight analog HD cameras, two cab microphones, eight 74 V digital inputs, GPS position and
a serial data stream from the locomotive event recorder. Recordings are kept on a removable drive pack. The
recorder supplies regulated 12 V to each camera from its own current-limited output.
The recorder runs whenever battery power is present at J1-A and J1-B and the wake input J1-C is high. When wake
goes low, it keeps recording for the shutdown delay, closes its files and turns itself off.
2  Specifications
Table 2-1. Specifications
Item
Value
Supply voltage, J1-A to J1-B
45 to 100 VDC. Undervoltage event below 45 V for more than 2 s
Supply current
0.75 A typical at 74 V, six cameras, IR on
Wake input, J1-C to J1-B
On above 35 V. Off below 15 V. Draws 2 mA at 74 V
Shutdown delay after wake off
30 minutes, fixed
Camera supply at J2
12.0 V +/- 0.3 V per channel, electronic limit 500 mA
Camera supply at camera plug
9.5 to 15 VDC. A camera restarts if supply stays below 9.0 V for about 10 s
Camera lead resistance
2.0 ohms maximum, total of +12 V and RTN legs
Camera current, 4520-104 exterior
130 to 155 mA
Camera current, 4520-105 cab interior
IR off 110 to 135 mA. IR on 310 to 350 mA
Video coax shield to carbody
1 megohm minimum, with the cable and J2 off the recorder
GPS antenna bias, J7
5.0 V +/- 0.25 V, current-limited at 100 mA
GPS antenna current
18 to 35 mA. Below 5 mA is reported open. Above 60 mA is reported short
GPS coax, center to shield
20 megohms minimum with both ends disconnected
Digital inputs
On above 35 V, off below 15 V, 3 mA at 74 V, measured input to its own COM
Event recorder link
RS-422 receive only, 9600 baud, 8-N-1. Terminated inside recorder, 120 ohms
Isolation
Supply, digital inputs and signal common are isolated from each other. Signal
common is tied to chassis at one point inside the recorder

--- page 3 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 3
3  Connectors and internal circuits
J1 POWER
J2 CAMERA POWER
J4 AUDIO
J5 DIGITAL INPUTS
J6 ER
J8 PANEL
CH1
CH2
CH3
CH4
CH5
CH6
CH7
CH8
J7
J9
REMOVABLE DRIVE PACK
Figure 3-1. LVR-8 connector panel
Table 3-1. Connector pins
Conn.
Pin
Signal
J1
A / B / C / D
+74 V in / 74 V negative / Wake / Chassis
J2
1, 3, 5, 7, 9, 11, 13, 15
+12 V to cameras 1 to 8
J2
2, 4, 6, 8, 10, 12, 14, 16
RTN from cameras 1 to 8 (signal common)
CH1 to CH8
BNC
Video in, 75 ohms. Shield is signal common
J4
1 HI, 2 LO, 3 SHLD / 4 HI, 5 LO, 6 SHLD
Microphone 1 / Microphone 2
J5
1 to 8
Digital inputs 1 to 8
J5
9
COM A, return for inputs 1 to 4
J5
10
COM B, return for inputs 5 to 8
J6
1 RX+, 2 RX-, 3 signal reference, 4 shield
Event recorder data
J7
TNC
GPS antenna, with bias
J8
1 +12 V, 2 RTN, 3 D+, 4 D-
Status panel
J9
TNC
Cellular antenna
INSIDE LVR-8
INPUT 1
24 K
OPTO LED
INPUT 2
24 K
OPTO LED
COM A
Inputs 3 and 4 join here also.
COM B serves inputs 5 to 8
in the same way.
Figure 3-2. Digital input circuit, typical
Each input LED conducts from its input pin to its group return. The returns are not tied to battery negative inside the
recorder. They must be brought to battery negative by the installation wiring.

--- page 4 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 4
4  Commissioning
4.1  Power cable kit 4520-101
The kit comes assembled, with a four-point terminal board, blocking diode D1 and the J1 cable. Terminal 1 is +74 V,
terminal 2 is negative, terminal 3 is wake to the recorder and terminal 4 is the wake source. A yellow shipping jumper
is fitted from terminal 1 to terminal 3 so the recorder can be bench tested without a wake source. Remove the
shipping jumper before placing the locomotive in service.
4.2  First power-up
1.  Close the recorder breaker. Check 45 to 100 VDC from J1-A to J1-B.
2.  Turn on the wake source. Status panel lights amber, then green within 90 seconds.
3.  Open the maintenance screen (Section 5.2). Check every camera current against Table 2-1.
4.  Cover each cab camera lens until its IR lamps come on. Recheck current and picture.
5.  Operate each digital input and watch it change on the screen.
6.  With the event recorder powered, check that the ER link shows OK and speed is displayed.
7.  Check GPS antenna current and lock. First lock outdoors can take 5 minutes.
4.3  Shutdown check
Turn off the wake source. Wake on the maintenance screen must change to OFF at once. The status panel turns
amber and the recorder shuts off 30 minutes later. A recorder that stays green has wake voltage at J1-C.
4.4  Camera and coax grounding
Camera housings are insulated from signal common. The coax shield is signal common. It is grounded once, inside
the recorder. A second ground anywhere along the coax lets locomotive ground current flow in the shield and puts
bars or rolling in the picture. Where coax passes through a bulkhead, use isolated feed-through kit 4520-117 and fit
both shoulder washers, one on each side of the panel.
4.5  Crimp contacts
Contacts are crimped, not soldered. After crimping, pull each wire with a steady 8 lb (size 20 contact) or 15 lb (size 16
contact). After seating a contact, pull lightly on the wire to confirm that it has locked.

--- page 5 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 5
5  Event codes and maintenance screen
5.1  Event codes
Events are stored with local time and can be exported as a CSV file. When a camera channel loses video more than
three times in ten minutes, single events are held back and one code 204 is written per hour with the count.
Table 5-1. Event codes
Code
Text
Meaning
See
101
POWER UP
Recorder started
-
102 / 103
WAKE ON / WAKE OFF
Wake input changed
6.2
104
SHUTDOWN
Normal shutdown at end of delay
6.2
110
INPUT UNDERVOLT
Supply below 45 V
6.2
201 / 202
CHn VIDEO LOSS / RESTORED
No video sync on channel / sync returned
6.3
203
CHn OVERCURRENT
Camera output in current limit
6.3
204
CHn REPEATED LOSS
Count of losses in the past hour
6.3
205 / 206
CHn IR ON / IR OFF
Camera current stepped up / down
6.3
231
CHn SYNC UNSTABLE
Sync present but disturbed by noise
6.4
301 / 302
GPS LOCK / NO LOCK
Position fix gained / lost
6.5
303 / 304 / 305
GPS ANT OPEN / SHORT /
NORMAL
Antenna current outside or back inside limits. Current in
mA is shown
6.5
310
ER LINK NO DATA
No signal on J6
6.6
312
ER LINK DATA ERROR
Signal present but cannot be read
6.6
313
ER LINK OK
Good messages received
-
401
DI 24H COUNT
Number of times each input turned on since the last count
6.7
501
STORAGE OK
Daily drive test passed
-
502
UPLOAD COMPLETE
Health file sent over cellular
-
510
DRIVE PACK CHANGED
New drive pack found at power-up
-
5.2  Maintenance screen
Connect a laptop to the front service port. The screen shows supply voltage, wake state, the voltage and current of
each camera output measured at J2, GPS antenna current, ER link state and the live state of all digital inputs.
Voltage shown for a camera is not the voltage at the camera.

--- page 6 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 6
6  Locating trouble
6.1  Before you start
Read the event file first. It shows when the trouble began and what else changed at that time. Group the symptoms:
inputs or cameras that fail together usually share a wire, a connector or a return. Measure under the same conditions
that cause the fault. Work from the installation drawing for the unit in hand.
6.2  Power and wake
Table 6-1
Symptom
Check
Good reading
If not good
Recorder dead
J1-A to J1-B
45 to 100 VDC
Trace feed back through terminal board to
breaker
Recorder dead, supply
good
J1-C to J1-B, wake source on
Battery voltage
Trace wake circuit. Check D1 polarity
(cathode at terminal 3)
Recorder does not shut
off
J1-C to J1-B, wake source off
Below 15 V
Unplug J1 and measure at terminal 3
again. If voltage goes away, replace
recorder. If it remains, it is coming from the
terminal board or wiring
Voltage at terminal 3 with
J1 off
Terminal 4 to terminal 2, wake
source off
0 V
Voltage at 4: source is not turning off. No
voltage at 4: terminal 3 is being fed from
somewhere other than the wake source
6.3  Loss of one camera
1.  Look at current on the maintenance screen. Zero: open lead or dead camera. At 500 mA: short in wiring or
camera. In limits: go on.
2.  If loss is at night or with IR on, cover the lens and wait for IR to come on. All voltage checks below are made with
IR on.
3.  Measure pin 1 to pin 2 at the camera plug, wire side, plug connected. It must be 9.5 V or more. A sound
installation reads 11.3 V or more.
4.  If low, measure the voltage drop along each leg, +12 V and RTN, from point to point. Total drop divided by
camera current is the lead resistance. Compare with Table 2-1. A single contact or lug should drop less than
0.05 V.
5.  If voltage at the plug is good and there is still no picture, swap video at the recorder with a good channel to
separate the coax and camera from the recorder input.
6.  Do not replace a camera until voltage at its plug has been proved good under load.
6.4  Bars, rolling picture or code 231
1.  Open the recorder breaker. Take the channel BNC and J2 off the recorder. If J2 is left on, the shield reads
grounded through the camera RTN lead.
2.  Measure coax shield to carbody. It must be 1 megohm or more.
3.  If low, disconnect the camera (plug and BNC). If the reading rises, the camera is grounded. If it stays low, the
ground is in the cable run.
4.  Break the run at each bulkhead or coupling and measure each length with its ends hanging free. If each length is
good, look at the hardware between them.
5.  If the shield is clear and bars remain, swap the channel at the recorder, then the camera.

--- page 7 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 7
6.5  GPS antenna short, open or no lock
1.  Read antenna current on the maintenance screen. Trouble that comes with rain should be measured while wet.
2.  Remove the cable from J7. Measure 5.0 V at J7, center to shell. If good, the recorder is good.
3.  Disconnect the surge arrestor. Measure each cable center to shield with both ends free. 20 megohms or more is
good. Anything lower means a damaged or wet cable: replace it. Do not try to dry out a wet coax.
4.  Measure the arrestor, center to body, both cables off: 20 megohms or more.
5.  If cables and arrestor are good, replace the antenna.
6.  Seal outdoor TNC joints with kit 4520-112: rubber tape first, then mastic, then vinyl tape, wrapped from the
bottom up.
6.6  Event recorder link
Table 6-2. Link voltage
Reading, J6-1 to J6-2, J6 connected, event
recorder on
Meaning
+1.5 to +4.0 VDC, steady or slightly jumping
Correct polarity. If code 312 remains, check that the event recorder is set
to 9600 baud, 8-N-1
Near 0 V
No drive. Open pair, shorted pair, or port turned off in event recorder.
Code 310
-1.5 to -4.0 VDC
Pair is reversed between the event recorder and the recorder. Code 312.
Ring out each wire end to end against the installation drawing and correct
it where it departs from the drawing
6.7  Digital inputs
1.  One input dead: operate the device and measure input pin to COM at J5. Below 35 V, trace the input wire.
2.  All of inputs 1 to 4, or all of 5 to 8, dead together: check the group return first.
3.  Measure the COM pin to battery negative with an input turned on. It must be less than 1 V. If the return is open,
the COM pin floats up to near the input voltage.
4.  With the recorder breaker open and J5 off, check the COM wire end to end. It must be less than 1 ohm.

--- page 8 of 8 ---
LVR-8 Installation and Service Manual
4520-900 Rev F
Page 8
7  Service parts
Table 7-1
Part no.
Description
Notes
4520-100
Recorder, LVR-8, less drive pack
4520-101
Power cable kit, with terminal board and D1
See 4.1
4520-103
Drive pack, 2 TB
4520-104
Camera, exterior
4520-105
Camera, cab interior, with IR
4520-106
Microphone, cab
4520-107
Status panel
4520-108
Antenna, GPS, roof mount, TNC
4520-109
Surge arrestor, GPS, TNC bulkhead
4520-110
Cable, LMR-195, TNC to TNC, 10 ft
Recorder to arrestor
4520-111
Cable, LMR-195, TNC to TNC, 8 ft, outdoor
Arrestor to antenna
4520-112
Weather seal kit, outdoor coax joints
Seals two joints
4520-115
Coax, RG-59, per foot
BNC ends 4520-116
4520-116
BNC connector, crimp, RG-59
Pack of 10
4520-117
Feed-through kit, isolated BNC bulkhead
Feed-through, two insulating shoulder
washers, nut
4520-131
Contact kit, size 16, pins and sockets
10 of each. Crimp for #16 to #20
4520-132
Contact kit, size 20, sockets, J5 / J6 / J8
Pack of 20. Crimp for #20 to #24
4520-133
Plug kit, J5, with backshell
4520-134
Extraction tool, size 20
4520-135
Extraction tool, size 16
Corvane Rail Systems, Service Parts. Order by part number and recorder serial number.
```

## E-4471\_RevD\_LVR\_schematic.pdf

[Open the file](inputs/E-4471_RevD_LVR_schematic.pdf) · PDF, 33 KB

```
--- page 1 of 6 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
NOTES, EFFECTIVITY AND DEVICE LOCATIONS
ALL UNITS 2201-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
1 OF 6   D
GENERAL NOTES
1.  Locomotive battery circuit is 74 VDC nominal and floats. Battery negative is NOT carbody ground. Do not use carbody as a meter reference
     for 74 V readings, and do not tie any LVR wire to carbody except at GS-1.
2.  Recorder signal common (camera RTN, coax shields) is tied to chassis inside the recorder only. Keep every coax shield clear of carbody elsewhere.
3.  Open CB-41 before mating or unmating J1, J2 or J5.
4.  Wire numbers are marked at both ends. Suffix A or B is the same circuit after a terminal board or disconnect.
5.  TB1 with D1 is supplied as part of maker's power cable kit. Prepare per maker's manual, Section 4, before service.
6.  BH-1 (Group B) must be mounted with both insulating shoulder washers. Shell to carbody 1 megohm minimum.
7.  Wires #18 and smaller: crimp ring lugs at terminal boards, crimp contacts at connectors. No splices between points shown.
8.  Connector pins are numbered as seen from the wire side of the plug.
9.  Contact data, test limits and event codes: see maker's LVR-8 Installation and Service Manual 4520-900.
EFFECTIVITY
GROUP
UNITS
DIFFERENCES
GROUP A
2201 - 2210
Installed 2019. CJ-2 ceiling disconnect in CAM 5 and CAM 6 power. CAM 1 coax unbroken.
DI 1-8 share one return; COM A jumpered to COM B at J5. Sheets 3 and 5 (Detail A).
GROUP B
2211 - 2226
Installed 2022. No CJ-2. CAM 1 coax broken at bulkhead feed-through BH-1.
Separate COM A and COM B returns. Sheets 4 and 5 (Detail B).
SHEET INDEX
SHT
TITLE
1
Notes, effectivity, device locations
2
Power and wake, all units
3
Cameras, Group A
4
Cameras, Group B
5
Digital inputs. Detail A: Group A. Detail B: Group B
6
Event recorder data, GPS, status panel, microphones, cellular, all units
DEVICE LOCATIONS
REF
DEVICE
LOCATION
LVR-8
Recorder
Electrical cabinet, top shelf
CB-41
Breaker, LVR, 10 A 2-pole
Breaker panel, row 4
CB-7
Breaker, LOCAL CONTROL, 30 A
Breaker panel, row 1
TB1
4-pt board with D1 (part of power cable kit)
Electrical cabinet, left wall
TB3
12-pt, camera power
Electrical cabinet, right wall, upper
TB4
10-pt, digital inputs
Electrical cabinet, right wall, lower
TB5
8-pt, data and status panel
Electrical cabinet, right wall, lower
CJ-2
4-contact circular, size 16 crimp (Group A only)
Cab ceiling, behind center panel
BH-1
Isolated BNC feed-through (Group B only)
Short hood bulkhead, left of cab door
GA-1
GPS surge arrestor
Cab ceiling, at roof gland
A-7 / A-8
GPS / cellular antenna
Cab roof, centerline
P8
Event recorder plug, 19-contact circular, size 16 crimp
Event recorder, electrical cabinet, lower shelf
SP-1 / P9
LVR status panel
Control stand
GS-1
Ground stud
Electrical cabinet floor, at recorder
REVISIONS
REV
DATE
DESCRIPTION
BY
A
06/12/19
Original issue, units 2201-2210
M.G.
B
03/28/22
Added Group B, units 2211-2226. Added sheet 4.
D.D.
C
08/09/23
Status panel moved to TB5. Corrected CAM 3 / CAM 4 locations.
D.D.
D
10/22/25
Added note 6. GPS arrestor GA-1 shown. Trainline numbers added, sheet 5.
G.W.
ARRANGEMENT (NOT TO SCALE)
SHORT HOOD
CAB
ELECTRICAL
CABINET
LONG HOOD
CAM 1
BH-1 (B)
CAM 2
CAM 3/4
A-7/A-8, GA-1
CAM 5/6, CJ-2 (A)
LVR-8, TB1-TB5

--- page 2 of 6 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
POWER AND WAKE
ALL UNITS 2201-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
2 OF 6   D
74 VDC FEED AND WAKE CIRCUIT
LOCOMOTIVE
BATTERY / AUX GEN
74 VDC NOM.
+
-
CB-41 LVR 10 A
TB1
LVR-8 RECORDER
J1
LVR-1  #14 RED
LVR-1A  #14 RED
1
A
+74 VDC IN
LVR-2  #14 BLK
LVR-2A  #14 BLK
2
B
74 V NEGATIVE
CB-7 LOCAL CONTROL 30 A
LVR-3  #16 VIO
4
3
D1 1N5406
(ANODE AT TB1-4)
LVR-3A  #16 VIO
C
WAKE (+74 V = ON)
LVR-4  #12 GRN/YEL
D
CHASSIS
GS-1
LVR-50  #18 BLK
TO TB4-10, SHEET 5
NORMAL OPERATION
Wake is fed from the load side of CB-7 through D1. Recorder runs while J1-C is at battery potential.
With CB-7 open, J1-C falls to 0 V and the recorder shuts down when its internal timer expires (maker's manual 4.3).
D1 keeps the LVR wiring from back-feeding the local control circuit.
TB1 and D1 are furnished with the maker's power cable kit. See note 5, sheet 1.

--- page 3 of 6 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
CAMERAS, GROUP A
UNITS 2201-2210
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
3 OF 6   D
LVR-8 RECORDER
TB3
CAM 1
NOSE, FORWARD
4520-104, NO IR
BNC
P1
J2-1
CH1 +12 V
LVR-21  #18 RED
1
LVR-21A  #18 RED
1
J2-2
CH1 RTN
LVR-22  #18 BLK
2
LVR-22A  #18 BLK
2
CH1 VIDEO
BNC
W-11  RG-59
CAM 2
LONG HOOD, REAR
4520-104, NO IR
BNC
P2
J2-3
CH2 +12 V
LVR-23  #18 RED
3
LVR-23A  #18 RED
1
J2-4
CH2 RTN
LVR-24  #18 BLK
4
LVR-24A  #18 BLK
2
CH2 VIDEO
BNC
W-12  RG-59
CAM 3
CAB ROOF, LEFT SIDE
4520-104, NO IR
BNC
P3
J2-5
CH3 +12 V
LVR-25  #18 RED
5
LVR-25A  #18 RED
1
J2-6
CH3 RTN
LVR-26  #18 BLK
6
LVR-26A  #18 BLK
2
CH3 VIDEO
BNC
W-13  RG-59
CAM 4
CAB ROOF, RIGHT SIDE
4520-104, NO IR
BNC
P4
J2-7
CH4 +12 V
LVR-27  #18 RED
7
LVR-27A  #18 RED
1
J2-8
CH4 RTN
LVR-28  #18 BLK
8
LVR-28A  #18 BLK
2
CH4 VIDEO
BNC
W-14  RG-59
CAM 5
CAB INTERIOR, ENGINEER SIDE
4520-105, WITH IR
BNC
P5
J2-9
CH5 +12 V
LVR-29  #18 RED
9
A
LVR-29A  #18 RED
LVR-29B  #18 RED
1
J2-10
CH5 RTN
LVR-30  #18 BLK
10
B
LVR-30A  #18 BLK
LVR-30B  #18 BLK
2
CH5 VIDEO
BNC
W-15  RG-59
CAM 6
CAB INTERIOR, CONDUCTOR SIDE
4520-105, WITH IR
BNC
P6
J2-11
CH6 +12 V
LVR-31  #18 RED
11
C
LVR-31A  #18 RED
LVR-31B  #18 RED
1
J2-12
CH6 RTN
LVR-32  #18 BLK
12
D
LVR-32A  #18 BLK
LVR-32B  #18 BLK
2
CH6 VIDEO
BNC
W-16  RG-59
CJ-2 CAB CEILING
COAX W-15, W-16 NOT BROKEN AT CJ-2

--- page 4 of 6 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
CAMERAS, GROUP B
UNITS 2211-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
4 OF 6   D
LVR-8 RECORDER
TB3
CAM 1
NOSE, FORWARD
4520-104, NO IR
BNC
P1
J2-1
CH1 +12 V
LVR-21  #18 RED
1
LVR-21A  #18 RED
1
J2-2
CH1 RTN
LVR-22  #18 BLK
2
LVR-22A  #18 BLK
2
CH1 VIDEO
BNC
W-11A  RG-59
W-11B  RG-59
BH-1 ISOLATED FEED-THROUGH, SEE NOTE 6
CAM 2
LONG HOOD, REAR
4520-104, NO IR
BNC
P2
J2-3
CH2 +12 V
LVR-23  #18 RED
3
LVR-23A  #18 RED
1
J2-4
CH2 RTN
LVR-24  #18 BLK
4
LVR-24A  #18 BLK
2
CH2 VIDEO
BNC
W-12  RG-59
CAM 3
CAB ROOF, LEFT SIDE
4520-104, NO IR
BNC
P3
J2-5
CH3 +12 V
LVR-25  #18 RED
5
LVR-25A  #18 RED
1
J2-6
CH3 RTN
LVR-26  #18 BLK
6
LVR-26A  #18 BLK
2
CH3 VIDEO
BNC
W-13  RG-59
CAM 4
CAB ROOF, RIGHT SIDE
4520-104, NO IR
BNC
P4
J2-7
CH4 +12 V
LVR-27  #18 RED
7
LVR-27A  #18 RED
1
J2-8
CH4 RTN
LVR-28  #18 BLK
8
LVR-28A  #18 BLK
2
CH4 VIDEO
BNC
W-14  RG-59
CAM 5
CAB INTERIOR, ENGINEER SIDE
4520-105, WITH IR
BNC
P5
J2-9
CH5 +12 V
LVR-29  #18 RED
9
LVR-29A  #18 RED
1
J2-10
CH5 RTN
LVR-30  #18 BLK
10
LVR-30A  #18 BLK
2
CH5 VIDEO
BNC
W-15  RG-59
CAM 6
CAB INTERIOR, CONDUCTOR SIDE
4520-105, WITH IR
BNC
P6
J2-11
CH6 +12 V
LVR-31  #18 RED
11
LVR-31A  #18 RED
1
J2-12
CH6 RTN
LVR-32  #18 BLK
12
LVR-32A  #18 BLK
2
CH6 VIDEO
BNC
W-16  RG-59

--- page 5 of 6 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
DIGITAL INPUTS
DETAIL A: 2201-2210    DETAIL B: 2211-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
5 OF 6   D
DETAIL A:  GROUP A, UNITS 2201-2210
TB4
LVR-8 RECORDER
J5
PS-1 horn air switch
LVR-41  #18 GRY
1
LVR-41A  #20 GRY
1
DI 1 HORN
MV-B bell valve
LVR-42  #18 GRY
2
LVR-42A  #20 GRY
2
DI 2 BELL
HL-F ctrl
LVR-43  #18 GRY
3
LVR-43A  #20 GRY
3
DI 3 HEADLIGHT FRONT
HL-R ctrl
LVR-44  #18 GRY
4
LVR-44A  #20 GRY
4
DI 4 HEADLIGHT REAR
PCS interlock
LVR-45  #18 GRY
5
LVR-45A  #20 GRY
5
DI 5 PCS OPEN
Trainline 8
LVR-46  #18 GRY
6
LVR-46A  #20 GRY
6
DI 6 FORWARD
Trainline 9
LVR-47  #18 GRY
7
LVR-47A  #20 GRY
7
DI 7 REVERSE
Trainline 16
LVR-48  #18 GRY
8
LVR-48A  #20 GRY
8
DI 8 ENGINE RUN
TB1-2, SHEET 2
LVR-50  #18 BLK
10
LVR-50A  #20 BLK
10
COM B (DI 5-8)
9
9
COM A (DI 1-4)
JP-5
(IN J5 BACKSHELL)
SPARE
DETAIL B:  GROUP B, UNITS 2211-2226
TB4
LVR-8 RECORDER
J5
PS-1 horn air switch
LVR-41  #18 GRY
1
LVR-41A  #20 GRY
1
DI 1 HORN
MV-B bell valve
LVR-42  #18 GRY
2
LVR-42A  #20 GRY
2
DI 2 BELL
HL-F ctrl
LVR-43  #18 GRY
3
LVR-43A  #20 GRY
3
DI 3 HEADLIGHT FRONT
HL-R ctrl
LVR-44  #18 GRY
4
LVR-44A  #20 GRY
4
DI 4 HEADLIGHT REAR
PCS interlock
LVR-45  #18 GRY
5
LVR-45A  #20 GRY
5
DI 5 PCS OPEN
Trainline 8
LVR-46  #18 GRY
6
LVR-46A  #20 GRY
6
DI 6 FORWARD
Trainline 9
LVR-47  #18 GRY
7
LVR-47A  #20 GRY
7
DI 7 REVERSE
Trainline 16
LVR-48  #18 GRY
8
LVR-48A  #20 GRY
8
DI 8 ENGINE RUN
TB1-2, SHEET 2
LVR-50  #18 BLK
10
LVR-50A  #20 BLK
10
COM B (DI 5-8)
9
9
COM A (DI 1-4)
LVR-49A  #20 BLK
LK-4 LINK
ALL INPUTS +74 V WHEN ACTIVE. TYPICAL INPUT CIRCUIT: MAKER'S MANUAL FIG. 3-2.

--- page 6 of 6 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
EVENT RECORDER DATA, GPS, STATUS PANEL, AUDIO
ALL UNITS 2201-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
6 OF 6   D
EVENT RECORDER DATA LINK
EVENT RECORDER
P8
TB5
LVR-8
J6
7
DATA +
1
1
RX +
LVR-61  #20 WHT
LVR-61A  #20 WHT
8
DATA -
2
2
RX -
LVR-62  #20 BLU
LVR-62A  #20 BLU
5
SIG REF
3
3
SIG REF
LVR-63  #20 BLK
LVR-63A  #20 BLK
4
4
SHIELD
SHIELD
SHIELD
OPEN AT P8
TWISTED SHIELDED PAIR PLUS REFERENCE. ONE WAY, EVENT RECORDER TO LVR. SHIELD GROUNDED AT J6-4 ONLY.
GPS AND CELLULAR
LVR-8
J7
GPS
J9
CELL
W-7A
GA-1
W-7B
(ROOF RUN)
A-7 GPS
W-8
A-8 CELL
GA-1 BODY BONDS TO CAB ROOF. J7 SUPPLIES ANTENNA BIAS ON COAX CENTER. W-7A AND W-7B ARE LMR-195, TNC BOTH ENDS.
STATUS PANEL
LVR-8
J8
TB5
SP-1 STATUS PANEL
P9
1
+12 V
5
1
+12 V
LVR-71  #20 RED
LVR-71A  #20 RED
2
RTN
6
2
RTN
LVR-72  #20 BLK
LVR-72A  #20 BLK
3
D +
7
3
D +
LVR-73  #20 WHT
LVR-73A  #20 WHT
4
D -
8
4
D -
LVR-74  #20 GRN
LVR-74A  #20 GRN
CAB MICROPHONES
LVR-8
J4
MIC 1
ENGINEER SIDE
1
HI
W-21  #22 STP GRY
2
LO
3
SHIELD
MIC 2
CONDUCTOR SIDE
4
HI
W-22  #22 STP GRY
5
LO
6
SHIELD
MIC SHIELDS GROUNDED AT J4 ONLY.
```

## E-4471\_wire\_run\_list.xlsx

[Open the file](inputs/E-4471_wire_run_list.xlsx) · Excel workbook, 10 KB

**Sheet: E-4471 Wire List**

| ALAFIA &amp; GULF RAILWAY CO.   LVR-8 WIRE RUN LIST, GP40-3 2200 CLASS |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Goes with E-4471 Rev D. Group A = units 2201-2210. Group B = units 2211-2226. ALL = both groups. |   |   |   |   |   |   |   |   |
| Wire / Cable | From | To | AWG / Type | Color | Function | Group | Sheet | Length, ft |
| LVR-1 | CB-41 load (+) | TB1-1 | 14 | RED | +74 V feed | ALL | 2 | 14 |
| LVR-2 | CB-41 load (-) | TB1-2 | 14 | BLK | Battery negative | ALL | 2 | 14 |
| LVR-1A | TB1-1 | J1-A | 14 | RED | +74 V feed | ALL | 2 | 4 |
| LVR-2A | TB1-2 | J1-B | 14 | BLK | Battery negative | ALL | 2 | 4 |
| LVR-3 | CB-7 load (+) | TB1-4 | 16 | VIO | Wake source, Local Control | ALL | 2 | 16 |
| LVR-3A | TB1-3 | J1-C | 16 | VIO | Wake to recorder | ALL | 2 | 4 |
| LVR-4 | J1-D | GS-1 | 12 | GRN/YEL | Chassis ground | ALL | 2 | 3 |
| D1 | TB1-4 (anode) | TB1-3 (cathode) | - | - | Blocking diode 1N5406, on TB1 | ALL | 2 | - |
| LVR-21 | J2-1 | TB3-1 | 18 | RED | CAM 1 +12 V | ALL | 3/4 | 12 |
| LVR-21A | TB3-1 | P1-1 | 18 | RED | CAM 1 +12 V | ALL | 3/4 | 22 |
| LVR-22 | J2-2 | TB3-2 | 18 | BLK | CAM 1 RTN | ALL | 3/4 | 12 |
| LVR-22A | TB3-2 | P1-2 | 18 | BLK | CAM 1 RTN | ALL | 3/4 | 22 |
| LVR-23 | J2-3 | TB3-3 | 18 | RED | CAM 2 +12 V | ALL | 3/4 | 12 |
| LVR-23A | TB3-3 | P2-1 | 18 | RED | CAM 2 +12 V | ALL | 3/4 | 58 |
| LVR-24 | J2-4 | TB3-4 | 18 | BLK | CAM 2 RTN | ALL | 3/4 | 12 |
| LVR-24A | TB3-4 | P2-2 | 18 | BLK | CAM 2 RTN | ALL | 3/4 | 58 |
| LVR-25 | J2-5 | TB3-5 | 18 | RED | CAM 3 +12 V | ALL | 3/4 | 12 |
| LVR-25A | TB3-5 | P3-1 | 18 | RED | CAM 3 +12 V | ALL | 3/4 | 16 |
| LVR-26 | J2-6 | TB3-6 | 18 | BLK | CAM 3 RTN | ALL | 3/4 | 12 |
| LVR-26A | TB3-6 | P3-2 | 18 | BLK | CAM 3 RTN | ALL | 3/4 | 16 |
| LVR-27 | J2-7 | TB3-7 | 18 | RED | CAM 4 +12 V | ALL | 3/4 | 12 |
| LVR-27A | TB3-7 | P4-1 | 18 | RED | CAM 4 +12 V | ALL | 3/4 | 16 |
| LVR-28 | J2-8 | TB3-8 | 18 | BLK | CAM 4 RTN | ALL | 3/4 | 12 |
| LVR-28A | TB3-8 | P4-2 | 18 | BLK | CAM 4 RTN | ALL | 3/4 | 16 |
| LVR-29 | J2-9 | TB3-9 | 18 | RED | CAM 5 +12 V | ALL | 3/4 | 12 |
| LVR-29A | TB3-9 | CJ-2 A | 18 | RED | CAM 5 +12 V | A | 3 | 18 |
| LVR-29B | CJ-2 A | P5-1 | 18 | RED | CAM 5 +12 V | A | 3 | 6 |
| LVR-29A | TB3-9 | P5-1 | 18 | RED | CAM 5 +12 V | B | 4 | 24 |
| LVR-30 | J2-10 | TB3-10 | 18 | BLK | CAM 5 RTN | ALL | 3/4 | 12 |
| LVR-30A | TB3-10 | CJ-2 B | 18 | BLK | CAM 5 RTN | A | 3 | 18 |
| LVR-30B | CJ-2 B | P5-2 | 18 | BLK | CAM 5 RTN | A | 3 | 6 |
| LVR-30A | TB3-10 | P5-2 | 18 | BLK | CAM 5 RTN | B | 4 | 24 |
| LVR-31 | J2-11 | TB3-11 | 18 | RED | CAM 6 +12 V | ALL | 3/4 | 12 |
| LVR-31A | TB3-11 | CJ-2 C | 18 | RED | CAM 6 +12 V | A | 3 | 14 |
| LVR-31B | CJ-2 C | P6-1 | 18 | RED | CAM 6 +12 V | A | 3 | 6 |
| LVR-31A | TB3-11 | P6-1 | 18 | RED | CAM 6 +12 V | B | 4 | 20 |
| LVR-32 | J2-12 | TB3-12 | 18 | BLK | CAM 6 RTN | ALL | 3/4 | 12 |
| LVR-32A | TB3-12 | CJ-2 D | 18 | BLK | CAM 6 RTN | A | 3 | 14 |
| LVR-32B | CJ-2 D | P6-2 | 18 | BLK | CAM 6 RTN | A | 3 | 6 |
| LVR-32A | TB3-12 | P6-2 | 18 | BLK | CAM 6 RTN | B | 4 | 20 |
| W-11 | CH1 BNC | CAM 1 BNC | RG-59 | BLK | CAM 1 video | A | 3 | 34 |
| W-11A | CH1 BNC | BH-1 (cab side) | RG-59 | BLK | CAM 1 video | B | 4 | 26 |
| W-11B | BH-1 (nose side) | CAM 1 BNC | RG-59 | BLK | CAM 1 video | B | 4 | 8 |
| W-12 | CH2 BNC | CAM 2 BNC | RG-59 | BLK | CAM 2 video | ALL | 3/4 | 70 |
| W-13 | CH3 BNC | CAM 3 BNC | RG-59 | BLK | CAM 3 video | ALL | 3/4 | 28 |
| W-14 | CH4 BNC | CAM 4 BNC | RG-59 | BLK | CAM 4 video | ALL | 3/4 | 28 |
| W-15 | CH5 BNC | CAM 5 BNC | RG-59 | BLK | CAM 5 video | ALL | 3/4 | 36 |
| W-16 | CH6 BNC | CAM 6 BNC | RG-59 | BLK | CAM 6 video | ALL | 3/4 | 32 |
| LVR-41 | PS-1 horn air switch | TB4-1 | 18 | GRY | DI 1 HORN | ALL | 5 | 20 |
| LVR-41A | TB4-1 | J5-1 | 20 | GRY | DI 1 HORN | ALL | 5 | 8 |
| LVR-42 | MV-B bell valve | TB4-2 | 18 | GRY | DI 2 BELL | ALL | 5 | 20 |
| LVR-42A | TB4-2 | J5-2 | 20 | GRY | DI 2 BELL | ALL | 5 | 8 |
| LVR-43 | HL-F ctrl | TB4-3 | 18 | GRY | DI 3 HEADLIGHT FRONT | ALL | 5 | 20 |
| LVR-43A | TB4-3 | J5-3 | 20 | GRY | DI 3 HEADLIGHT FRONT | ALL | 5 | 8 |
| LVR-44 | HL-R ctrl | TB4-4 | 18 | GRY | DI 4 HEADLIGHT REAR | ALL | 5 | 20 |
| LVR-44A | TB4-4 | J5-4 | 20 | GRY | DI 4 HEADLIGHT REAR | ALL | 5 | 8 |
| LVR-45 | PCS interlock | TB4-5 | 18 | GRY | DI 5 PCS OPEN | ALL | 5 | 20 |

… (32 more rows in the original file)

## Khoury\_email\_2026-03-15.eml

[Open the file](inputs/Khoury_email_2026-03-15.eml) · email, 2 KB

```
From: Miguel Khoury <mkhoury@alafiagulfrail.com>
To: Debra Reid <dreid@alafiagulfrail.com>
Date: Sun, 15 Mar 2026 17:22:08 -0400
Subject: LVR trouble 2207 2214 2219, readings

Debra, and whoever ends up with this,

Readings are in the spreadsheet, one tab per unit. Event files came off each recorder Sunday afternoon.

2207
CAM 5 is fine all day and goes out after dark. CAM 6 next to it never quits. If I put my hat over CAM 5 the IR comes on and it does the same thing in daylight. I did not go into the ceiling, I ran a long lead from the cabinet to the camera plug instead. I figure the camera is bad.
Speed has been dashes since the event recorder was changed on the 10th. Wires look right at TB5. I rang it out from the plug but did not open up the P8 backshell.

2214
Horn, bell and both headlights do not record. Everything else on that plug does. I changed the horn air switch on Thursday, no help. The drive pack was swapped on the 7th and the J5 cable was pulled over to one side to get at it, if that matters. I back-probed J5 but did not take it apart.
GPS goes away when it rains. I put a new antenna on Thursday. It was good for two days, then it rained Saturday and out it went. Good thing it rained, I got readings wet.

2219
CAM 1 has bars rolling through it any time the engine is running. The sheet metal guys had the short hood apart on the 26th for the door frame, it was clean before that. Probably jarred the camera.
This one also never shuts off. I opened Local Control and came back 55 minutes later and the panel was still green. It got a new power cable kit on the 5th. TB1 is wired the way the kit came, with our LVR wires landed by number.

My list for the van would be one CAM 5, one CAM 1, another GPS antenna and a recorder for 2219. If you think different tell me. Everything is back together and all three are on track 2. I have a meter with long leads, crimpers for 16 and 20 contacts, ring lugs, heat shrink and #18 and #20 wire here. No extraction tools and no coax anything.

I'm on 6 to 2 all week.

Miguel Khoury
Electrician, Mulberry
```

## LVR\_2207\_events\_0225-0315.csv

[Open the file](inputs/LVR_2207_events_0225-0315.csv) · CSV table, 26 KB

| UNIT | RECORDER\_SN | LOCAL\_DATE | LOCAL\_TIME | CODE | EVENT |
|---|---|---|---|---|---|
| 2207 | 08-1143 | 02/25/2026 | 04:50:22 | 101 | POWER UP V=74.1 |
| 2207 | 08-1143 | 02/25/2026 | 04:50:23 | 102 | WAKE ON |
| 2207 | 08-1143 | 02/25/2026 | 04:51:36 | 501 | STORAGE OK |
| 2207 | 08-1143 | 02/25/2026 | 04:51:57 | 313 | ER LINK OK |
| 2207 | 08-1143 | 02/25/2026 | 04:53:00 | 401 | DI COUNT 24H HORN=86 BELL=23 HL\_F=11 HL\_R=7 PCS=0 FWD=41 REV=57 RUN=6 |
| 2207 | 08-1143 | 02/25/2026 | 04:54:10 | 205 | CH6 IR ON 336 mA |
| 2207 | 08-1143 | 02/25/2026 | 04:54:34 | 301 | GPS LOCK SATS=11 |
| 2207 | 08-1143 | 02/25/2026 | 04:54:37 | 205 | CH5 IR ON 332 mA |
| 2207 | 08-1143 | 02/25/2026 | 05:41:12 | 502 | UPLOAD COMPLETE 374 KB |
| 2207 | 08-1143 | 02/25/2026 | 06:45:05 | 206 | CH6 IR OFF 120 mA |
| 2207 | 08-1143 | 02/25/2026 | 06:48:08 | 206 | CH5 IR OFF 121 mA |
| 2207 | 08-1143 | 02/25/2026 | 18:42:16 | 205 | CH6 IR ON 333 mA |
| 2207 | 08-1143 | 02/25/2026 | 18:42:29 | 205 | CH5 IR ON 328 mA |
| 2207 | 08-1143 | 02/25/2026 | 22:55:30 | 103 | WAKE OFF |
| 2207 | 08-1143 | 02/25/2026 | 23:25:30 | 104 | SHUTDOWN |
| 2207 | 08-1143 | 02/26/2026 | 04:04:49 | 101 | POWER UP V=74.0 |
| 2207 | 08-1143 | 02/26/2026 | 04:04:50 | 102 | WAKE ON |
| 2207 | 08-1143 | 02/26/2026 | 04:06:05 | 501 | STORAGE OK |
| 2207 | 08-1143 | 02/26/2026 | 04:06:24 | 313 | ER LINK OK |
| 2207 | 08-1143 | 02/26/2026 | 04:07:00 | 401 | DI COUNT 24H HORN=69 BELL=27 HL\_F=12 HL\_R=12 PCS=1 FWD=60 REV=47 RUN=7 |
| 2207 | 08-1143 | 02/26/2026 | 04:08:04 | 205 | CH5 IR ON 328 mA |
| 2207 | 08-1143 | 02/26/2026 | 04:08:04 | 301 | GPS LOCK SATS=8 |
| 2207 | 08-1143 | 02/26/2026 | 04:08:37 | 205 | CH6 IR ON 334 mA |
| 2207 | 08-1143 | 02/26/2026 | 06:42:59 | 502 | UPLOAD COMPLETE 243 KB |
| 2207 | 08-1143 | 02/26/2026 | 06:44:04 | 206 | CH5 IR OFF 120 mA |
| 2207 | 08-1143 | 02/26/2026 | 06:44:52 | 206 | CH6 IR OFF 120 mA |
| 2207 | 08-1143 | 02/26/2026 | 14:48:01 | 302 | GPS NO LOCK |
| 2207 | 08-1143 | 02/26/2026 | 14:52:42 | 301 | GPS LOCK SATS=9 |
| 2207 | 08-1143 | 02/26/2026 | 18:43:05 | 205 | CH5 IR ON 335 mA |
| 2207 | 08-1143 | 02/26/2026 | 18:43:11 | 205 | CH6 IR ON 336 mA |
| 2207 | 08-1143 | 02/26/2026 | 23:12:12 | 103 | WAKE OFF |
| 2207 | 08-1143 | 02/26/2026 | 23:42:12 | 104 | SHUTDOWN |
| 2207 | 08-1143 | 02/27/2026 | 04:28:16 | 101 | POWER UP V=73.9 |
| 2207 | 08-1143 | 02/27/2026 | 04:28:17 | 102 | WAKE ON |
| 2207 | 08-1143 | 02/27/2026 | 04:29:34 | 501 | STORAGE OK |
| 2207 | 08-1143 | 02/27/2026 | 04:29:51 | 313 | ER LINK OK |
| 2207 | 08-1143 | 02/27/2026 | 04:30:06 | 301 | GPS LOCK SATS=12 |
| 2207 | 08-1143 | 02/27/2026 | 04:31:00 | 401 | DI COUNT 24H HORN=147 BELL=27 HL\_F=10 HL\_R=14 PCS=2 FWD=66 REV=50 RUN=4 |
| 2207 | 08-1143 | 02/27/2026 | 04:32:06 | 205 | CH5 IR ON 332 mA |
| 2207 | 08-1143 | 02/27/2026 | 04:32:13 | 205 | CH6 IR ON 336 mA |
| 2207 | 08-1143 | 02/27/2026 | 05:09:15 | 502 | UPLOAD COMPLETE 359 KB |
| 2207 | 08-1143 | 02/27/2026 | 06:45:29 | 206 | CH5 IR OFF 124 mA |
| 2207 | 08-1143 | 02/27/2026 | 06:45:38 | 206 | CH6 IR OFF 124 mA |
| 2207 | 08-1143 | 02/27/2026 | 18:43:20 | 205 | CH5 IR ON 337 mA |
| 2207 | 08-1143 | 02/27/2026 | 18:43:20 | 205 | CH6 IR ON 333 mA |
| 2207 | 08-1143 | 02/27/2026 | 23:02:09 | 103 | WAKE OFF |
| 2207 | 08-1143 | 02/27/2026 | 23:32:09 | 104 | SHUTDOWN |
| 2207 | 08-1143 | 02/28/2026 | 04:34:18 | 101 | POWER UP V=74.0 |
| 2207 | 08-1143 | 02/28/2026 | 04:34:19 | 102 | WAKE ON |
| 2207 | 08-1143 | 02/28/2026 | 04:35:38 | 501 | STORAGE OK |
| 2207 | 08-1143 | 02/28/2026 | 04:35:53 | 313 | ER LINK OK |
| 2207 | 08-1143 | 02/28/2026 | 04:37:00 | 401 | DI COUNT 24H HORN=159 BELL=18 HL\_F=16 HL\_R=12 PCS=0 FWD=29 REV=47 RUN=7 |
| 2207 | 08-1143 | 02/28/2026 | 04:37:14 | 301 | GPS LOCK SATS=11 |
| 2207 | 08-1143 | 02/28/2026 | 04:38:01 | 205 | CH6 IR ON 330 mA |
| 2207 | 08-1143 | 02/28/2026 | 04:38:19 | 205 | CH5 IR ON 333 mA |
| 2207 | 08-1143 | 02/28/2026 | 05:21:43 | 502 | UPLOAD COMPLETE 251 KB |
| 2207 | 08-1143 | 02/28/2026 | 06:42:44 | 206 | CH6 IR OFF 124 mA |
| 2207 | 08-1143 | 02/28/2026 | 06:43:26 | 206 | CH5 IR OFF 124 mA |
| 2207 | 08-1143 | 02/28/2026 | 18:43:55 | 205 | CH5 IR ON 334 mA |

… (410 more rows in the original file)

## LVR\_2214\_events\_0225-0315.csv

[Open the file](inputs/LVR_2214_events_0225-0315.csv) · CSV table, 16 KB

| UNIT | RECORDER\_SN | LOCAL\_DATE | LOCAL\_TIME | CODE | EVENT |
|---|---|---|---|---|---|
| 2214 | 08-2207 | 02/25/2026 | 04:52:55 | 101 | POWER UP V=74.1 |
| 2214 | 08-2207 | 02/25/2026 | 04:52:56 | 102 | WAKE ON |
| 2214 | 08-2207 | 02/25/2026 | 04:54:17 | 501 | STORAGE OK |
| 2214 | 08-2207 | 02/25/2026 | 04:54:30 | 313 | ER LINK OK |
| 2214 | 08-2207 | 02/25/2026 | 04:55:00 | 401 | DI COUNT 24H HORN=151 BELL=26 HL\_F=13 HL\_R=12 PCS=0 FWD=41 REV=43 RUN=3 |
| 2214 | 08-2207 | 02/25/2026 | 04:56:20 | 205 | CH6 IR ON 331 mA |
| 2214 | 08-2207 | 02/25/2026 | 04:56:28 | 205 | CH5 IR ON 337 mA |
| 2214 | 08-2207 | 02/25/2026 | 04:57:03 | 301 | GPS LOCK SATS=11 |
| 2214 | 08-2207 | 02/25/2026 | 05:18:14 | 502 | UPLOAD COMPLETE 261 KB |
| 2214 | 08-2207 | 02/25/2026 | 06:45:13 | 206 | CH5 IR OFF 124 mA |
| 2214 | 08-2207 | 02/25/2026 | 06:47:21 | 206 | CH6 IR OFF 122 mA |
| 2214 | 08-2207 | 02/25/2026 | 18:42:31 | 205 | CH5 IR ON 332 mA |
| 2214 | 08-2207 | 02/25/2026 | 18:42:37 | 205 | CH6 IR ON 336 mA |
| 2214 | 08-2207 | 02/25/2026 | 20:57:36 | 103 | WAKE OFF |
| 2214 | 08-2207 | 02/25/2026 | 21:27:36 | 104 | SHUTDOWN |
| 2214 | 08-2207 | 02/26/2026 | 04:31:57 | 101 | POWER UP V=73.8 |
| 2214 | 08-2207 | 02/26/2026 | 04:31:58 | 102 | WAKE ON |
| 2214 | 08-2207 | 02/26/2026 | 04:33:07 | 501 | STORAGE OK |
| 2214 | 08-2207 | 02/26/2026 | 04:33:32 | 313 | ER LINK OK |
| 2214 | 08-2207 | 02/26/2026 | 04:33:59 | 301 | GPS LOCK SATS=8 |
| 2214 | 08-2207 | 02/26/2026 | 04:34:00 | 401 | DI COUNT 24H HORN=129 BELL=24 HL\_F=12 HL\_R=14 PCS=2 FWD=49 REV=57 RUN=9 |
| 2214 | 08-2207 | 02/26/2026 | 04:35:31 | 205 | CH5 IR ON 332 mA |
| 2214 | 08-2207 | 02/26/2026 | 04:35:33 | 205 | CH6 IR ON 333 mA |
| 2214 | 08-2207 | 02/26/2026 | 05:55:13 | 502 | UPLOAD COMPLETE 243 KB |
| 2214 | 08-2207 | 02/26/2026 | 06:44:40 | 206 | CH5 IR OFF 123 mA |
| 2214 | 08-2207 | 02/26/2026 | 06:44:41 | 206 | CH6 IR OFF 123 mA |
| 2214 | 08-2207 | 02/26/2026 | 18:43:08 | 205 | CH5 IR ON 337 mA |
| 2214 | 08-2207 | 02/26/2026 | 18:43:09 | 205 | CH6 IR ON 333 mA |
| 2214 | 08-2207 | 02/26/2026 | 20:13:50 | 103 | WAKE OFF |
| 2214 | 08-2207 | 02/26/2026 | 20:43:50 | 104 | SHUTDOWN |
| 2214 | 08-2207 | 02/27/2026 | 04:54:19 | 101 | POWER UP V=74.3 |
| 2214 | 08-2207 | 02/27/2026 | 04:54:20 | 102 | WAKE ON |
| 2214 | 08-2207 | 02/27/2026 | 04:55:21 | 501 | STORAGE OK |
| 2214 | 08-2207 | 02/27/2026 | 04:55:54 | 313 | ER LINK OK |
| 2214 | 08-2207 | 02/27/2026 | 04:56:34 | 301 | GPS LOCK SATS=9 |
| 2214 | 08-2207 | 02/27/2026 | 04:57:00 | 401 | DI COUNT 24H HORN=103 BELL=22 HL\_F=16 HL\_R=12 PCS=0 FWD=39 REV=68 RUN=5 |
| 2214 | 08-2207 | 02/27/2026 | 04:58:17 | 205 | CH6 IR ON 335 mA |
| 2214 | 08-2207 | 02/27/2026 | 04:58:40 | 205 | CH5 IR ON 328 mA |
| 2214 | 08-2207 | 02/27/2026 | 06:22:08 | 502 | UPLOAD COMPLETE 303 KB |
| 2214 | 08-2207 | 02/27/2026 | 06:44:42 | 206 | CH5 IR OFF 119 mA |
| 2214 | 08-2207 | 02/27/2026 | 06:45:39 | 206 | CH6 IR OFF 123 mA |
| 2214 | 08-2207 | 02/27/2026 | 18:43:17 | 205 | CH6 IR ON 328 mA |
| 2214 | 08-2207 | 02/27/2026 | 18:43:38 | 205 | CH5 IR ON 329 mA |
| 2214 | 08-2207 | 02/27/2026 | 20:38:26 | 103 | WAKE OFF |
| 2214 | 08-2207 | 02/27/2026 | 21:08:26 | 104 | SHUTDOWN |
| 2214 | 08-2207 | 02/28/2026 | 04:37:33 | 101 | POWER UP V=73.9 |
| 2214 | 08-2207 | 02/28/2026 | 04:37:34 | 102 | WAKE ON |
| 2214 | 08-2207 | 02/28/2026 | 04:38:57 | 501 | STORAGE OK |
| 2214 | 08-2207 | 02/28/2026 | 04:39:08 | 313 | ER LINK OK |
| 2214 | 08-2207 | 02/28/2026 | 04:40:00 | 401 | DI COUNT 24H HORN=66 BELL=38 HL\_F=8 HL\_R=6 PCS=0 FWD=62 REV=37 RUN=6 |
| 2214 | 08-2207 | 02/28/2026 | 04:41:11 | 205 | CH6 IR ON 334 mA |
| 2214 | 08-2207 | 02/28/2026 | 04:41:12 | 205 | CH5 IR ON 330 mA |
| 2214 | 08-2207 | 02/28/2026 | 04:41:24 | 301 | GPS LOCK SATS=10 |
| 2214 | 08-2207 | 02/28/2026 | 05:25:38 | 502 | UPLOAD COMPLETE 309 KB |
| 2214 | 08-2207 | 02/28/2026 | 06:43:33 | 206 | CH6 IR OFF 122 mA |
| 2214 | 08-2207 | 02/28/2026 | 06:44:31 | 206 | CH5 IR OFF 119 mA |
| 2214 | 08-2207 | 02/28/2026 | 18:43:53 | 205 | CH6 IR ON 332 mA |
| 2214 | 08-2207 | 02/28/2026 | 18:44:00 | 205 | CH5 IR ON 329 mA |
| 2214 | 08-2207 | 02/28/2026 | 21:11:00 | 103 | WAKE OFF |

… (233 more rows in the original file)

## LVR\_2219\_events\_0225-0315.csv

[Open the file](inputs/LVR_2219_events_0225-0315.csv) · CSV table, 15 KB

| UNIT | RECORDER\_SN | LOCAL\_DATE | LOCAL\_TIME | CODE | EVENT |
|---|---|---|---|---|---|
| 2219 | 08-2212 | 02/25/2026 | 05:19:45 | 101 | POWER UP V=73.7 |
| 2219 | 08-2212 | 02/25/2026 | 05:19:46 | 102 | WAKE ON |
| 2219 | 08-2212 | 02/25/2026 | 05:20:52 | 501 | STORAGE OK |
| 2219 | 08-2212 | 02/25/2026 | 05:21:20 | 313 | ER LINK OK |
| 2219 | 08-2212 | 02/25/2026 | 05:22:00 | 401 | DI COUNT 24H HORN=164 BELL=44 HL\_F=13 HL\_R=8 PCS=2 FWD=38 REV=69 RUN=9 |
| 2219 | 08-2212 | 02/25/2026 | 05:22:49 | 301 | GPS LOCK SATS=8 |
| 2219 | 08-2212 | 02/25/2026 | 05:23:22 | 205 | CH5 IR ON 328 mA |
| 2219 | 08-2212 | 02/25/2026 | 05:23:24 | 205 | CH6 IR ON 336 mA |
| 2219 | 08-2212 | 02/25/2026 | 06:45:06 | 206 | CH6 IR OFF 119 mA |
| 2219 | 08-2212 | 02/25/2026 | 06:47:16 | 206 | CH5 IR OFF 119 mA |
| 2219 | 08-2212 | 02/25/2026 | 18:42:02 | 205 | CH6 IR ON 334 mA |
| 2219 | 08-2212 | 02/25/2026 | 18:42:11 | 205 | CH5 IR ON 335 mA |
| 2219 | 08-2212 | 02/25/2026 | 20:57:38 | 103 | WAKE OFF |
| 2219 | 08-2212 | 02/25/2026 | 21:27:38 | 104 | SHUTDOWN |
| 2219 | 08-2212 | 02/26/2026 | 05:46:57 | 101 | POWER UP V=74.2 |
| 2219 | 08-2212 | 02/26/2026 | 05:46:58 | 102 | WAKE ON |
| 2219 | 08-2212 | 02/26/2026 | 05:48:04 | 501 | STORAGE OK |
| 2219 | 08-2212 | 02/26/2026 | 05:48:32 | 313 | ER LINK OK |
| 2219 | 08-2212 | 02/26/2026 | 05:49:00 | 401 | DI COUNT 24H HORN=140 BELL=24 HL\_F=12 HL\_R=7 PCS=1 FWD=59 REV=30 RUN=3 |
| 2219 | 08-2212 | 02/26/2026 | 05:49:18 | 301 | GPS LOCK SATS=12 |
| 2219 | 08-2212 | 02/26/2026 | 05:50:12 | 205 | CH5 IR ON 329 mA |
| 2219 | 08-2212 | 02/26/2026 | 05:50:27 | 205 | CH6 IR ON 332 mA |
| 2219 | 08-2212 | 02/26/2026 | 06:45:29 | 206 | CH6 IR OFF 120 mA |
| 2219 | 08-2212 | 02/26/2026 | 06:47:12 | 206 | CH5 IR OFF 121 mA |
| 2219 | 08-2212 | 02/26/2026 | 18:42:58 | 205 | CH5 IR ON 331 mA |
| 2219 | 08-2212 | 02/26/2026 | 18:43:06 | 205 | CH6 IR ON 334 mA |
| 2219 | 08-2212 | 02/26/2026 | 19:11:46 | 103 | WAKE OFF |
| 2219 | 08-2212 | 02/26/2026 | 19:41:46 | 104 | SHUTDOWN |
| 2219 | 08-2212 | 02/27/2026 | 05:29:52 | 101 | POWER UP V=73.7 |
| 2219 | 08-2212 | 02/27/2026 | 05:29:53 | 102 | WAKE ON |
| 2219 | 08-2212 | 02/27/2026 | 05:31:07 | 501 | STORAGE OK |
| 2219 | 08-2212 | 02/27/2026 | 05:31:27 | 313 | ER LINK OK |
| 2219 | 08-2212 | 02/27/2026 | 05:32:00 | 401 | DI COUNT 24H HORN=129 BELL=27 HL\_F=9 HL\_R=16 PCS=0 FWD=28 REV=37 RUN=3 |
| 2219 | 08-2212 | 02/27/2026 | 05:33:16 | 205 | CH6 IR ON 333 mA |
| 2219 | 08-2212 | 02/27/2026 | 05:33:32 | 301 | GPS LOCK SATS=10 |
| 2219 | 08-2212 | 02/27/2026 | 05:33:38 | 205 | CH5 IR ON 336 mA |
| 2219 | 08-2212 | 02/27/2026 | 06:44:14 | 206 | CH6 IR OFF 121 mA |
| 2219 | 08-2212 | 02/27/2026 | 06:44:50 | 206 | CH5 IR OFF 121 mA |
| 2219 | 08-2212 | 02/27/2026 | 10:01:30 | 231 | CH1 SYNC UNSTABLE |
| 2219 | 08-2212 | 02/27/2026 | 10:30:03 | 231 | CH1 SYNC UNSTABLE |
| 2219 | 08-2212 | 02/27/2026 | 14:11:09 | 231 | CH1 SYNC UNSTABLE |
| 2219 | 08-2212 | 02/27/2026 | 17:48:57 | 231 | CH1 SYNC UNSTABLE |
| 2219 | 08-2212 | 02/27/2026 | 18:43:44 | 205 | CH6 IR ON 336 mA |
| 2219 | 08-2212 | 02/27/2026 | 18:43:52 | 205 | CH5 IR ON 329 mA |
| 2219 | 08-2212 | 02/27/2026 | 19:46:37 | 103 | WAKE OFF |
| 2219 | 08-2212 | 02/27/2026 | 20:16:37 | 104 | SHUTDOWN |
| 2219 | 08-2212 | 02/28/2026 | 05:46:13 | 101 | POWER UP V=74.1 |
| 2219 | 08-2212 | 02/28/2026 | 05:46:14 | 102 | WAKE ON |
| 2219 | 08-2212 | 02/28/2026 | 05:47:36 | 501 | STORAGE OK |
| 2219 | 08-2212 | 02/28/2026 | 05:47:48 | 313 | ER LINK OK |
| 2219 | 08-2212 | 02/28/2026 | 05:49:00 | 401 | DI COUNT 24H HORN=94 BELL=32 HL\_F=14 HL\_R=10 PCS=1 FWD=64 REV=26 RUN=3 |
| 2219 | 08-2212 | 02/28/2026 | 05:49:31 | 301 | GPS LOCK SATS=11 |
| 2219 | 08-2212 | 02/28/2026 | 05:50:01 | 205 | CH5 IR ON 336 mA |
| 2219 | 08-2212 | 02/28/2026 | 05:50:35 | 205 | CH6 IR ON 329 mA |
| 2219 | 08-2212 | 02/28/2026 | 06:43:27 | 206 | CH6 IR OFF 124 mA |
| 2219 | 08-2212 | 02/28/2026 | 06:44:35 | 206 | CH5 IR OFF 123 mA |
| 2219 | 08-2212 | 02/28/2026 | 09:16:27 | 231 | CH1 SYNC UNSTABLE |
| 2219 | 08-2212 | 02/28/2026 | 15:02:31 | 231 | CH1 SYNC UNSTABLE |
| 2219 | 08-2212 | 02/28/2026 | 15:16:27 | 231 | CH1 SYNC UNSTABLE |

… (201 more rows in the original file)

## Mulberry\_meter\_readings\_Mar14-15.xlsx

[Open the file](inputs/Mulberry_meter_readings_Mar14-15.xlsx) · Excel workbook, 11 KB

**Sheet: Unit 2207**

| METER READINGS, LVR SYSTEM, UNIT 2207 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Location: Mulberry service track     By: M. Khoury     Meter: Fluke 87V, AGR tool 3318, cal due 08/26 |   |   |   |   |   |   |   |   |   |
| Recorder s/n 08-1143     Print: E-4471 Rev D |   |   |   |   |   |   |   |   |   |
| Write-ups:  1. CAM 5 no picture at night     2. No speed on video since event recorder change |   |   |   |   |   |   |   |   |   |
| No. | Date | Time | Write-up | Condition | Black lead | Red lead | Units | Reading | Remarks |
| 1 | 03/14/26 | 14:10 | 1 | Engine idling, CB-41 and CB-7 closed | TB1-2 | TB1-1 | VDC | 74.1 |   |
| 2 | 03/14/26 | 14:12 | 1 | same | J1-B | J1-A | VDC | 74 | back-probed |
| 3 | 03/14/26 | 14:20 | 1 | Screen: CH5 supply, IR off | - | - | V | 12 | maint. screen |
| 4 | 03/14/26 | 14:20 | 1 | Screen: CH5 current, IR off | - | - | mA | 121 | maint. screen |
| 5 | 03/14/26 | 14:24 | 1 | Screen: CH5 current, lens covered, IR on | - | - | mA | 334 | maint. screen. Picture drops about 10 s later, comes back, drops again |
| 6 | 03/14/26 | 14:25 | 1 | Screen: CH5 supply, IR on | - | - | V | 12 | maint. screen |
| 7 | 03/14/26 | 14:27 | 1 | Screen: CH6 current, lens covered, IR on | - | - | mA | 331 | maint. screen. Picture stays up |
| 8 | 03/14/26 | 14:35 | 1 | IR off | TB3-10 | TB3-9 | VDC | 12 | on the camera-side lugs |
| 9 | 03/14/26 | 14:37 | 1 | IR on | TB3-10 | TB3-9 | VDC | 11.97 | on the camera-side lugs |
| 10 | 03/14/26 | 14:50 | 1 | IR off | P5-2 | P5-1 | VDC | 10.83 | wire side of plug, plug connected |
| 11 | 03/14/26 | 14:53 | 1 | IR on | P5-2 | P5-1 | VDC | 8.74 | wire side of plug. MIN hold |
| 12 | 03/14/26 | 14:58 | 1 | IR on. CAM 6 for comparison | P6-2 | P6-1 | VDC | 11.88 | wire side of plug |
| 13 | 03/14/26 | 15:10 | 1 | IR on. Long lead, + leg | P5-1 | TB3-9 | VDC | 3.19 | TB3 camera-side lug to P5 wire side |
| 14 | 03/14/26 | 15:14 | 1 | IR on. Long lead, RTN leg | TB3-10 | P5-2 | VDC | 0.03 | same way |
| 15 | 03/14/26 | 15:40 | 2 | Event recorder on, J6 connected | J6-2 | J6-1 | VDC | -2.4 | back-probed, jumps a little |
| 16 | 03/14/26 | 15:42 | 2 | same | TB5-2 | TB5-1 | VDC | -2.4 |   |
| 17 | 03/14/26 | 15:55 | 2 | CB-41 open, event recorder off, P8 and J6 unplugged | TB5-1 | P8-7 | ohms | OL | beeper, no tone |
| 18 | 03/14/26 | 15:56 | 2 | same | TB5-2 | P8-7 | ohms | 0.3 | tone |
| 19 | 03/14/26 | 15:57 | 2 | same | TB5-1 | P8-8 | ohms | 0.3 | tone |
| 20 | 03/14/26 | 15:58 | 2 | same | TB5-2 | P8-8 | ohms | OL | no tone |
| 21 | 03/14/26 | 15:59 | 2 | same | TB5-3 | P8-5 | ohms | 0.3 | tone |
| 22 | 03/14/26 | 16:03 | 2 | same | J6-1 | TB5-1 | ohms | 0.2 | tone. J6-2 to TB5-2 also 0.2 |
| 23 | 03/14/26 | 16:05 | 2 | Looked at TB5 | - | - | - | - | WHT / LVR-61 on TB5-1, BLU / LVR-62 on TB5-2. Tags match color |

**Sheet: Unit 2214**

| METER READINGS, LVR SYSTEM, UNIT 2214 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Location: Mulberry service track     By: M. Khoury     Meter: Fluke 87V, AGR tool 3318, cal due 08/26 |   |   |   |   |   |   |   |   |   |
| Recorder s/n 08-2207     Print: E-4471 Rev D |   |   |   |   |   |   |   |   |   |
| Write-ups:  1. Horn, bell and headlights not recording     2. GPS drops out in rain |   |   |   |   |   |   |   |   |   |
| No. | Date | Time | Write-up | Condition | Black lead | Red lead | Units | Reading | Remarks |
| 1 | 03/14/26 | 09:40 | 2 | Raining. Screen: GPS antenna current | - | - | mA | 77 | maint. screen, shows SHORT |
| 2 | 03/14/26 | 09:50 | 2 | Raining. Cable off J7 | J7 shell | J7 center | VDC | 5.02 |   |
| 3 | 03/14/26 | 10:05 | 2 | Wet. W-7A off at J7 and GA-1 | shield | center | Mohm | &gt;20 | both ends free |
| 4 | 03/14/26 | 10:12 | 2 | Wet. GA-1, both cables off | body | center | Mohm | &gt;20 |   |
| 5 | 03/14/26 | 10:30 | 2 | Wet. W-7B off at GA-1 and antenna | shield | center | ohms | 96 | both ends free. Was up there between showers |
| 6 | 03/14/26 | 11:15 | 1 | Engine idling, CB-41 and CB-7 closed | TB1-2 | TB1-1 | VDC | 74.2 |   |
| 7 | 03/14/26 | 11:20 | 1 | Horn blowing | TB1-2 | TB4-1 | VDC | 74 | reads 0 with horn off |
| 8 | 03/14/26 | 11:24 | 1 | Horn blowing | TB1-2 | J5-1 | VDC | 74 | back-probed, J5 connected |
| 9 | 03/14/26 | 11:26 | 1 | Horn blowing | J5-9 | J5-1 | VDC | 0.1 | back-probed. Screen shows HORN off |
| 10 | 03/14/26 | 11:30 | 1 | Front headlight on | TB1-2 | J5-3 | VDC | 73.9 | Screen shows HL FRONT off |
| 11 | 03/14/26 | 11:33 | 1 | Front headlight on | TB1-2 | J5-9 | VDC | 72.8 | back-probed at wire crimp end of contact |
| 12 | 03/14/26 | 11:36 | 1 | same | TB1-2 | TB4-9 | VDC | 0 |   |
| 13 | 03/14/26 | 11:37 | 1 | same | TB1-2 | TB4-10 | VDC | 0 |   |
| 14 | 03/14/26 | 11:38 | 1 | same | TB1-2 | J5-10 | VDC | 0 |   |
| 15 | 03/14/26 | 11:45 | 1 | Reverser forward | J5-10 | J5-6 | VDC | 73.9 | Screen shows FORWARD on |
| 16 | 03/15/26 | 13:10 | 2 | Dry, sunny. All cables back on. Screen: GPS antenna current | - | - | mA | 28 | maint. screen, shows NORMAL |

**Sheet: Unit 2219**

| METER READINGS, LVR SYSTEM, UNIT 2219 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Location: Mulberry service track     By: M. Khoury     Meter: Fluke 87V, AGR tool 3318, cal due 08/26 |   |   |   |   |   |   |   |   |   |
| Recorder s/n 08-2212     Print: E-4471 Rev D |   |   |   |   |   |   |   |   |   |
| Write-ups:  1. CAM 1 bars and rolling     2. LVR does not shut off |   |   |   |   |   |   |   |   |   |
| No. | Date | Time | Write-up | Condition | Black lead | Red lead | Units | Reading | Remarks |
| 1 | 03/15/26 | 09:05 | 2 | Engine down, CB-41 closed, CB-7 open since 08:15 | TB1-2 | TB1-1 | VDC | 66.1 | battery |
| 2 | 03/15/26 | 09:07 | 2 | same | TB1-2 | TB1-4 | VDC | 0 |   |
| 3 | 03/15/26 | 09:08 | 2 | same | TB1-2 | TB1-3 | VDC | 66.1 |   |
| 4 | 03/15/26 | 09:10 | 2 | same. Screen: Wake | - | - | - | ON | maint. screen. Panel still green at 09:10 |
| 5 | 03/15/26 | 09:16 | 2 | same, J1 unplugged (CB-41 opened to pull J1, closed again) | TB1-2 | TB1-3 | VDC | 66.1 |   |
| 6 | 03/15/26 | 09:17 | 2 | same | TB1-2 | TB1-4 | VDC | 0 |   |
| 7 | 03/15/26 | 09:50 | 1 | Engine idling. Screen: CH1 supply | - | - | V | 12 | maint. screen |
| 8 | 03/15/26 | 09:50 | 1 | Engine idling. Screen: CH1 current | - | - | mA | 141 | maint. screen |
| 9 | 03/15/26 | 09:58 | 1 | Engine idling | P1-2 | P1-1 | VDC | 11.96 | wire side of plug, plug connected |
| 10 | 03/15/26 | 10:20 | 1 | Engine down, CB-41 open. CH1 BNC and J2 off recorder | carbody | W-11A shield | ohms | 0.3 | at recorder end |
| 11 | 03/15/26 | 10:24 | 1 | same, CH2 BNC also off | carbody | W-12 shield | Mohm | &gt;20 | CAM 2 for comparison |
| 12 | 03/15/26 | 10:40 | 1 | same, P1 and BNC off CAM 1 | carbody | W-11A shield | ohms | 0.3 | no change |
| 13 | 03/15/26 | 10:55 | 1 | W-11A off BH-1, both ends free | carbody | W-11A shield | Mohm | &gt;20 |   |
| 14 | 03/15/26 | 11:02 | 1 | W-11B off BH-1, both ends free | carbody | W-11B shield | Mohm | &gt;20 |   |
