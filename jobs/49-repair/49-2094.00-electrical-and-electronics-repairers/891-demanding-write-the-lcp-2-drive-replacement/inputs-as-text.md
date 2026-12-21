# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fwd\_LCP-2\_drives\_reactors\_filter\_quote.eml

[Open the file](inputs/Fwd_LCP-2_drives_reactors_filter_quote.eml) · email, 1 KB

```
From: Danielle King <dking@quivirabasinaquarium.org>
To: Linh Davis <ldavis@quivirabasinaquarium.org>
Date: Thu, 08 Jan 2026 16:12:08 -0800
Subject: Fwd: LCP-2 drives, reactors and filter quote

Hi Linh,

Alejandra's answers below. The drives and fuses are all received (slip is in the job folder). If you need anything else for the 25th, tell me by the 21st and I can do a will-call run. PO 26-0117 has $2,300 left on it.

Danielle


---------- Forwarded message ----------
From: Alejandra Garza, Harborline Drives & Controls
Date: Thu, Jan 8, 2026 at 2:47 PM
Subject: RE: LCP-2 drives, reactors and filter quote

Danielle,

1. Line reactors. The VX50 does not need them to run and leaving them off does not affect the warranty. Plenty of customers pull them out on a changeover and gain the space. If you keep them, the 55 A units you have are fine.

2. Output filter. VXF-055 dV/dt filter, 55 A, NEMA 1, wall mount, $1,480 each. Built to order, 7 to 8 weeks from the date of the PO. I have none on the shelf and neither does the factory.

3. Standard panel hardware (fuse holders, terminal blocks, ferrules, lugs, cord) is on the shelf at our Kearny Mesa counter, same day.

4. Returns on the drives are accepted for 60 days if they have not been installed.

Thanks,
Alejandra Garza
Applications, Harborline Drives & Controls
```

## Halvorsen\_VX50\_Installation\_Manual\_revE.pdf

[Open the file](inputs/Halvorsen_VX50_Installation_Manual_revE.pdf) · PDF, 26 KB

```
--- page 1 of 9 ---
Halvorsen VX50-IM-480-E
1
HALVORSEN
VX50 AC Drives, 20 to 75 hp, 480 V
Installation and Start-up Manual
Document VX50-IM-480-E, revision E, February 2025. Pages for frames R3 to R5, control board CB-2, firmware 3.1x.
WARNING. Only qualified electrical personnel may install, start up or service this drive. Hazardous voltage remains on
the DC bus after input power is removed. Wait 10 minutes, then measure DC+ to DC− and each to ground. Do not
touch power terminals until the reading is below 50 V DC. The motor terminals can be live when the drive is stopped
and powered.
Section
Contents
1
Identification and storage
2
Ratings and derating
3
Mechanical installation
4
Power wiring
5
Control wiring
6
Start-up
7
Parameters
8
Fault and warning messages

--- page 2 of 9 ---
Halvorsen VX50-IM-480-E
2
1 Identification and storage
1.1 Type code
Example: VX50-4052-N1
Part
Meaning
VX50
Product series
4
480 V class, 3-phase, 380 to 480 V ±10 %, 50/60 Hz
052
Rated output current, normal duty, A
N1
Enclosure: N1 = NEMA 1 with conduit box, 00 = open chassis
1.2 Serial number
The serial number has the form VX4-YYWW-nnnn. YY is the year and WW the week of manufacture. Example:
VX4-2310-0027 was built in week 10 of 2023.
1.3 Storage and DC bus capacitors
Store in the original packing at −25 to 65 °C, below 95 % RH, non-condensing. The oxide layer of the DC bus capacitors
degrades while the drive is without power. Storage time is counted from the date of manufacture, or from the last time the
drive was powered for one hour or more.
Time without power
Action before the drive is loaded
Up to 12 months
None
Over 12, up to 24 months
Apply rated mains voltage with no run command for 2 hours
Over 24, up to 36 months
Variable supply: 25, 50, 75, 100 % of rated voltage, 30 minutes each
Over 36 months
Contact Halvorsen service
2 Ratings and derating
2.1 Ratings, 480 V, normal duty (110 % for 60 s every 10 minutes)
Type
Frame
Motor hp
Output I2N A
Input I1 A, no line
reactor
Input I1 A, 3 % line
reactor or more
Heat loss W
VX50-4027
R3
20
27
33
25
480
VX50-4034
R3
25
34
41
32
590
VX50-4040
R3
30
40
49
38
690
VX50-4052
R4
40
52
62
49
860
VX50-4065
R4
50
65
78
61
1060
VX50-4077
R5
60
77
93
73
1240
VX50-4096
R5
75
96
116
91
1510
Frames R3 to R5 have no internal DC choke. Input currents are at 480 V, rated output current and a supply of 10 to 40
kA. I2N applies at 40 °C surrounding air and a carrier frequency up to 4 kHz.
2.2 Derating
Available continuous output current = I2N × kT × kC.
Surrounding air temperature
kT
Up to 40 °C (104 °F)
1.00
40 to 50 °C (104 to 122 °F)
Reduce 1 % for each 1 °C above 40 °C
Above 50 °C
Not permitted
Carrier frequency
2 kHz
4 kHz
6 kHz
8 kHz
12 kHz
kC
1.00
1.00
0.92
0.84
0.68

--- page 3 of 9 ---
Halvorsen VX50-IM-480-E
3
Surrounding air is the air entering the drive, inside the enclosure when the drive is panel mounted. If the drive reaches its
thermal limit it trips on F0009. Automatic carrier reduction (P10.02) lowers the carrier one step before the trip. It is not a
substitute for correct sizing.
3 Mechanical installation
3.1 Dimensions and weight
Frame
W in
H in
D in
Weight lb
Mounting screws
Hole pattern W x H in
R3
8.0
17.9
9.1
41
4 x 1/4-20
6.3 x 17.2
R4
8.7
21.3
10.6
57
4 x 1/4-20
7.1 x 20.6
R5
10.6
26.4
11.4
84
4 x 5/16-18
8.9 x 25.6
H does not include the NEMA 1 conduit box. Remove the conduit box when the drive is mounted inside another
enclosure. The top cover stays on.
3.2 Free space
Position
Minimum, all frames
Above the drive
4.0 in
Below the drive
4.0 in
Each side, to another drive, duct or wall
2.0 in
VX50
VX50
VX50
4.0 in
4.0 in
2.0
2.0
2.0
Figure 3-1. Free space inside an enclosure, measured to the nearest obstruction.
Mount vertically on a flat metal surface. Cover the drive while drilling. Metal chips inside the drive cause failure and void
the warranty. Measure surrounding air temperature with the enclosure door closed and all drives at load.

--- page 4 of 9 ---
Halvorsen VX50-IM-480-E
4
4 Power wiring
4.1 Supply system and the EMC and VAR screws
The drive is shipped with the internal EMC filter and the varistor circuit connected to ground through two metal screws
marked EMC and VAR, left of the L1 terminal behind the lower cover. The screws must suit the supply system.
Supply system
EMC screw
VAR screw
Solidly grounded wye (TN-S)
Leave in
Leave in
Corner grounded or midpoint grounded delta
Remove
Leave in
Ungrounded, or grounded through a resistance or impedance (IT)
Remove
Remove
Remove screws only with input power off and the DC bus discharged. Keep them in the bag provided.
CAUTION. With the screws in place on an IT system, a ground fault anywhere on that system can destroy the drive.
4.2 Branch circuit protection
The drive has no internal input fuses. Listed short-circuit ratings apply only with the protection below. Do not exceed the
stated size.
Type
Fuse class
Max. A
SCCR, 480 V
VX50-4027
J or T
50
100 kA
VX50-4034
J or T
60
100 kA
VX50-4040
J or T
60
100 kA
VX50-4052
J or T
80
100 kA
VX50-4065
J or T
100
100 kA
VX50-4077
J or T
125
100 kA
VX50-4096
J or T
150
100 kA
With any other protection the SCCR is 5 kA.
4.3 Conductors and terminals
Use copper conductors rated 75 °C or higher, sized to the NEC and local code.
Frame
L1 L2 L3 T1 T2 T3, DC+ DC−
Torque
PE
Torque
R3
10 to 4 AWG
22 lb-in
10 to 6 AWG
18 lb-in
R4
8 to 1 AWG
50 lb-in
10 to 4 AWG
26 lb-in
R5
4 to 2/0 AWG
130 lb-in
8 to 2 AWG
40 lb-in
L1, L2, L3 may be connected in any order. Never connect supply voltage to T1, T2, T3. Do not place power factor
capacitors or surge suppressors on the output.
4.4 Motor cable length
Maximum total conductor length from the drive output to the motor terminals, in feet, for frames R3 to R5 at 460 to 480 V.
Contactors in the run do not change the length.
Motor insulation
Output equipment
2 kHz
4 kHz
8 kHz
General purpose (NEMA MG 1 Part 30)
None
75
50
25
General purpose (NEMA MG 1 Part 30)
3 to 5 % load reactor at drive
200
150
80
General purpose (NEMA MG 1 Part 30)
dV/dt filter, VXF series
650
500
not permitted
Inverter duty (NEMA MG 1 Part 31)
None
400
300
150
Inverter duty (NEMA MG 1 Part 31)
3 to 5 % load reactor at drive
650
500
300

--- page 5 of 9 ---
Halvorsen VX50-IM-480-E
5
4.5 Insulation tests
Do not make voltage withstand or insulation resistance tests on the drive. Disconnect the motor cable from T1, T2, T3
before testing the motor or its cable.
5 Control wiring
5.1 Control terminals, board CB-2
Block
Term.
Name
Description
X1
1
S+
Supply for STO, 24 V DC
2
STO1
Safe torque off channel 1
3
STO2
Safe torque off channel 2
4
SGND
STO ground
X2
10
+24V
Auxiliary output, 24 V DC, 100 mA maximum in total
11
DCOM
Digital input common
12
DGND
Ground for +24V
13 to 18
DI1 to DI6
Digital inputs, 7 mA each at 24 V
X3
20
AI1
Analog input 1, V or mA by switch S1
21
AGND
Analog ground
22
AI2
Analog input 2, V or mA by switch S2
23
AGND
Analog ground
24
+10V
Reference, 10 mA maximum
25
AO1
Analog output 1, mA, 500 Ω maximum
26
AO2
Analog output 2, mA, 500 Ω maximum
27
AGND
Analog ground
28
SCR
Cable screen
X4
31
RO1C
Relay 1 common
32
RO1B
Relay 1 normally closed
33
RO1A
Relay 1 normally open
41
RO2C
Relay 2 common
42
RO2B
Relay 2 normally closed
43
RO2A
Relay 2 normally open
Relay contacts: 250 V AC / 30 V DC, 2 A. Terminals accept one conductor, 24 to 14 AWG, or two conductors up to 18
AWG in one twin ferrule. Strip 0.32 in. Torque 5 lb-in.
5.2 Digital inputs
Inputs DI1 to DI6 are optically isolated and share the common DCOM. All six have the same polarity, chosen by the wire
link at X2.

--- page 6 of 9 ---
Halvorsen VX50-IM-480-E
6
Source (PNP), factory setting
10  +24V
11  DCOM
12  DGND
13  DI1
14  DI2
link
Sink (NPN)
10  +24V
11  DCOM
12  DGND
13  DI1
14  DI2
link
Figure 5-1. Factory link 11-12: contacts switch +24V (10) to the inputs. Link 10-11: contacts switch DGND (12) to the inputs.
The +24V terminals of two or more drives must not be connected together. DGND terminals of several drives may be
connected together.
5.3 Auxiliary 24 V output
Terminal 10 supplies the digital inputs and small external loads. The 100 mA limit includes current drawn by the drive’s
own digital inputs. On overload the output folds back, all digital inputs read open and warning A0042 is shown.
5.4 Safe torque off
The drive is shipped with links 1-2 and 1-3 in place. Both channels must be closed for the drive to run. If STO is used,
remove the links and wire two contacts from S+. Use S+ only. Do not connect X1 to any external supply or to the
common of another drive. STO does not isolate the motor or the drive from the supply.
5.5 Analog signals
Switches S1 and S2 are beside X3. Factory position is V. Set to mA for a current signal, and set the matching parameter
(P04.01). With the switch in mA the input resistance is 100 Ω. Connect the cable screen at one end only.
5.6 Relay outputs
Relay functions are set with P07.01 and P07.02. All relays are released when the control board has no power.
6 Start-up
6.1 Before power is applied
[ ] Mounting and free space to section 3. Protective film and drilling covers removed.
[ ] Supply system checked and EMC and VAR screws set (4.1).
[ ] Fuses of the correct class and size (4.2). Terminals torqued.
[ ] Supply on L1, L2, L3 only. Motor on T1, T2, T3.
[ ] S1, S2 and the DI link set. STO links in place or STO circuit closed.
[ ] Capacitors reformed if required (1.3).
6.2 First power-up
Keep the run command off. The keypad is live about 20 seconds after power is applied. Parameters may also be loaded
from a keypad (menu COPY) or with the VX Tool by USB. The USB port powers the control board only, so parameters
can be set on the bench. COPY does not transfer group 09 or P01.01.
6.3 Motor data and identification run
Enter group 09 from the motor nameplate. Select an identification run with P09.09, then give a start command within 20
seconds.

--- page 7 of 9 ---
Halvorsen VX50-IM-480-E
7
P09.09
Type
Use
0
None
Scalar control only
1
Standstill, about 60 s
Motor connected to the load. Shaft may move slightly
2
Rotating, about 90 s, up to 48 Hz
Motor uncoupled from the load
The motor must be connected to T1, T2, T3. The run is cancelled with F0098 if an output contactor is open.
6.4 Direction of rotation
Start at 5 Hz and check the shaft. To change direction, stop, remove power, wait 10 minutes and exchange two motor
conductors at the drive output. Changing L1, L2, L3 has no effect on direction.
6.5 Automatic functions
With P01.05 = 1 or P08.01 above 0 the motor can start without warning. Fix a label at the motor.
7 Parameters
Default values are for the 480 V class. I2N is the rated output current of the drive.
No.
Name
Values
Default
Group 01 Start, stop, direction
P01.01
Control place
0 keypad, 1 terminals, 2 fieldbus
0
P01.02
Start command type
1 two-wire maintained, 2 three-wire
1
P01.03
Start method
0 from zero, 1 flying start
0
P01.04
Stop method
0 coast, 1 ramp
0
P01.05
Start command present at power-up or after a
reset
0 ignored until it is opened and closed again, 1 accepted
0
P01.06
Direction
0 forward only, 1 both
1
P01.07
Speed reference
0 keypad, 1 AI1, 2 AI2, 3 fieldbus
0
Group 02 Limits
P02.01
Minimum frequency
0 to 60 Hz
0.0
P02.02
Maximum frequency
10 to 120 Hz
60.0
P02.03
Output current limit
A
1.1 x I2N
P02.10
Skip band 1, lower limit
Hz, 0 = off
0.0
P02.11
Skip band 1, upper limit
Hz
0.0
P02.12
Skip band 2, lower limit
Hz, 0 = off
0.0
P02.13
Skip band 2, upper limit
Hz
0.0
Group 03 Digital inputs
P03.01
DI1 function
0 none, 1 start forward, 2 run enable (open = coast), 3
fault reset, 4 preset speed 1, 5 start reverse, 6 jog, 7
external fault
1
P03.02
DI2 function
As P03.01
5
P03.03
DI3 function
As P03.01
4
P03.04
DI4 function
As P03.01
0
P03.05
DI5 function
As P03.01
0
P03.06
DI6 function
As P03.01
0
P03.10
Preset speed 1. Replaces the selected
reference while active
Hz
10.0
Group 04 Analog inputs
P04.01
AI1 unit
0 V, 1 mA. Must match S1
0
P04.02
AI1 low signal
V or mA
0.0
P04.03
AI1 high signal
V or mA
10.0 / 20.0
P04.04
Frequency at AI1 low
Hz
0.0

--- page 8 of 9 ---
Halvorsen VX50-IM-480-E
8
No.
Name
Values
Default
P04.05
Frequency at AI1 high
Hz
= P02.02
P04.06
AI1 filter
s
0.1
P04.07
Action when AI1 is below P04.08
0 none, 1 fault F0081, 2 hold last speed, 3 run at P04.09
0
P04.08
AI1 supervision limit
V or mA
3.0
P04.09
Safe speed
Hz
0.0
Group 05 Ramps
P05.01
Acceleration time
s, from 0 to P02.02
20.0
P05.02
Deceleration time
s, from P02.02 to 0
20.0
P05.03
S-curve
s
0.0
Group 06 Analog outputs
P06.01
AO1 source
0 none, 1 output frequency, 2 output current, 3 power, 4
DC voltage
1
P06.02
AO1 range
0 = 0 to 20 mA, 1 = 4 to 20 mA
0
P06.03
AO1 value at 20 mA
Unit of source
= P02.02
P06.11
AO2 source
As P06.01
2
P06.12
AO2 range
As P06.02
0
P06.13
AO2 value at 20 mA
Unit of source
1.5 x I2N
Group 07 Relays
P07.01
RO1 operated (N.O. closed) when
0 never, 1 ready, 2 running, 3 fault active, 4 no fault active,
5 warning, 6 at speed
3
P07.02
RO2 operated (N.O. closed) when
As P07.01
2
Group 08 Protection
P08.01
Automatic reset, attempts
0 to 10, counted in 10 minutes
0
P08.02
Automatic reset, delay
s
3
P08.03
Automatic reset covers
Sum of 1 overcurrent, 2 overvoltage, 4 undervoltage, 8 AI
loss, 16 external fault
6
P08.05
Motor overload class
10, 20, 30
20
P08.06
Undervoltage ride-through
0 off, 1 on
0
P08.07
Input phase loss
0 warning, 1 fault
1
P08.08
Motor ground fault
0 warning, 1 fault
1
Group 09 Motor
P09.01
Motor nominal voltage
V
460
P09.02
Motor nominal current. Base for motor overload
A
I2N
P09.03
Motor nominal frequency
Hz
60.0
P09.04
Motor nominal speed
rpm
1750
P09.05
Motor nominal power
hp
by type
P09.06
Motor power factor
0 = estimated
0
P09.07
Control mode
0 scalar V/Hz, 1 sensorless vector
0
P09.08
V/Hz shape
0 linear, 1 squared
0
P09.09
Identification run
0 none, 1 standstill, 2 rotating
0
Group 10 System
P10.01
Carrier frequency
2, 4, 6, 8, 12 kHz
4
P10.02
Automatic carrier reduction
0 off, 1 on
1
P10.10
Parameter lock
0 open, 1 locked
0

--- page 9 of 9 ---
Halvorsen VX50-IM-480-E
9
8 Fault and warning messages
Code
Text
Usual cause
F0001
Overcurrent
Short ramp, stalled pump, motor or cable fault
F0002
DC overvoltage
Deceleration too fast
F0003
DC undervoltage
Supply dip, blown input fuse
F0009
Drive overtemperature
Surrounding air, blocked fan, carrier too high
F0022
Input phase loss
Blown fuse, open contact
F0024
Motor ground fault
Motor or cable insulation
F0035
Motor overload
Load, wrong P09.02
F0081
AI1 loss
Signal below P04.08
F0098
Identification run failed
No motor, output contactor open
A0042
24 V overload
More than 100 mA at X2:10
A0050
STO open
X1:2 or X1:3 open
A0061
Grounding screw
Screw setting changed, confirm on keypad
```

## Harborline\_packing\_slip\_HD-58213.pdf

[Open the file](inputs/Harborline_packing_slip_HD-58213.pdf) · PDF, 2 KB

```
HARBORLINE DRIVES & CONTROLS
Kearny Mesa, San Diego, CA
PACKING SLIP
HD-58213
Ship date
12/02/2025
Customer PO
26-0117
Ship via
Our truck
Boxes / pallets
2 boxes, 1 pallet
Ship to
Quivira Basin Aquarium, Facilities shop
Attn: Danielle King, Purchasing
San Diego, CA
Ln
Ord
Shp
Part no.
Description
1
3
3
VX50-4052-N1
AC drive 40 hp 480 V 52 A, NEMA 1
S/N VX4-2446-0183
S/N VX4-2537-0611
S/N VX4-2537-0614
2
1
1
VX-KPD-C
Keypad, copy type, with 10 ft cable
3
12
12
JTD-80-ID
Fuse 80 A 600 V Class J time delay, box of 3 x 4
4
3
3
VX-LBL-AR
Label, automatic restart, 4 x 6
5
1
1
VX50-IM-480-E
Installation manual, printed
No back orders. Check shipment on receipt. Claims within 10 days.
Received by
D. King   12/02/25
Stored at shop, pallet bay 2. Count OK.
```

## LCP-1\_drive\_change\_time\_log\_2025-04.xlsx

[Open the file](inputs/LCP-1_drive_change_time_log_2025-04.xlsx) · Excel workbook, 6 KB

**Sheet: Time log**

| LCP-1 drive change, quarantine pools, night of 13 to 14 April 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Two drives, AF300-4052 to VX50-4052, same enclosure and layout as LCP-2. Crew of two working together, one task at a time. No pump running limits on this system. |   |   |   |   |   |
| Start | End | Minutes | Drive | Task | Remarks |
| 19:30 | 20:10 | 40 | Both | Lock out LCP-1, test dead | One 480 V feed, one 120 V |
| 20:10 | 20:55 | 45 | Both | Move upper wire duct, mask panel, vacuum |   |
| 20:55 | 21:30 | 35 | P-101 | Label wires, remove old drive |   |
| 21:30 | 22:10 | 40 | P-101 | Drill, tap, mount new drive | Two people on the lift |
| 22:10 | 22:25 | 15 | P-101 | Change fuse block |   |
| 22:25 | 22:50 | 25 | P-101 | Power terminations, torque |   |
| 22:50 | 23:35 | 45 | P-101 | Control terminations, ferrules | Slower than expected, new ferrules throughout |
| 23:35 | 23:50 | 15 | P-101 | Point-to-point check |   |
| 23:50 | 00:40 | 50 |   | Stopped. Step bit broke, trip to the shop for another | Not a job task |
| 00:40 | 01:10 | 30 | P-102 | Label wires, remove old drive |   |
| 01:10 | 01:40 | 30 | P-102 | Drill, tap, mount new drive |   |
| 01:40 | 01:55 | 15 | P-102 | Change fuse block |   |
| 01:55 | 02:20 | 25 | P-102 | Power terminations, torque |   |
| 02:20 | 03:00 | 40 | P-102 | Control terminations, ferrules |   |
| 03:00 | 03:15 | 15 | P-102 | Point-to-point check |   |
| 03:15 | 03:45 | 30 | Both | Pre-power inspection, megger motors, doors, locks off |   |
| 03:45 | 04:30 | 45 | P-101 | Power up, keypad copy, motor data, ID run, rotation, ramp to speed, auto | P-101 in auto at the end of this |
| 04:30 | 05:10 | 40 | P-102 | Power up, keypad copy, motor data, ID run, rotation, ramp to speed, auto |   |
| 05:10 | 05:40 | 30 | Both | Labels, photos, clean up |   |

## LCP-2\_AF300\_parameter\_upload\_2025-12-18.csv

[Open the file](inputs/LCP-2_AF300_parameter_upload_2025-12-18.csv) · CSV table, 1 KB

| # AF300 parameter read-out, LCP-2, 12/18/2025 13:22, W. Moretti |   |   |   |   |   |
|---|---|---|---|---|---|
| # Types: VFD-201 AF300-4052, VFD-202 AF300-4052, VFD-203 AF300-4065 |   |   |   |   |   |
| No | Name | Unit | VFD-201 | VFD-202 | VFD-203 |
| A01 | Run command source |   | 1 | 1 | 1 |
| A02 | Speed reference source |   | 1 | 1 | 1 |
| A03 | Base frequency | Hz | 60.0 | 60.0 | 60.0 |
| A04 | Base voltage | V | 460 | 460 | 460 |
| A05 | Acceleration time | s | 30.0 | 30.0 | 30.0 |
| A06 | Deceleration time | s | 45.0 | 45.0 | 45.0 |
| A07 | Lower speed limit | Hz | 30.0 | 30.0 | 30.0 |
| A08 | Upper speed limit | Hz | 57.0 | 57.0 | 58.0 |
| A09 | Stop mode |   | 1 | 1 | 1 |
| A10 | Reverse |   | 0 | 0 | 0 |
| A12 | AI low | mA | 4.00 | 4.00 | 4.00 |
| A13 | Frequency at AI low | Hz | 0.0 | 0.0 | 0.0 |
| A14 | AI high | mA | 20.00 | 20.00 | 20.00 |
| A15 | Frequency at AI high | Hz | 60.0 | 60.0 | 60.0 |
| A16 | AI below 3 mA |   | 2 | 2 | 2 |
| A17 | Speed when MS1 is closed | Hz | 50.0 | 50.0 | 50.0 |
| A18 | Speed on loss of AI | Hz | 48.0 | 48.0 | 45.0 |
| A20 | Electronic motor overload | % | 93 | 92 | 71 |
| A21 | Overload type |   | 0 | 0 | 1 |
| A22 | V/Hz curve |   | 2 | 2 | 2 |
| A23 | Torque boost | % | 2.0 | 2.0 | 2.0 |
| A30 | Skip frequency 1 center | Hz | 41.0 | 44.5 | 36.0 |
| A31 | Skip frequency 1 band | Hz | 2.0 | 1.5 | 1.0 |
| A32 | AO1 function |   | 1 | 2 | 1 |
| A33 | AO2 function |   | 2 | 1 | 2 |
| A40 | Auto restart attempts |   | 5 | 5 | 5 |
| A41 | Auto restart delay | s | 20 | 20 | 20 |
| A42 | Run at power-up |   | 1 | 1 | 1 |
| A43 | Speed search |   | 1 | 1 | 1 |
| A44 | Power loss ride-through |   | 1 | 1 | 1 |
| A50 | Carrier frequency | kHz | 8 | 8 | 8 |
| A60 | Parameter lock |   | 1 | 1 | 1 |

## LCP-2\_as-built\_E-201\_thru\_E-209.pdf

[Open the file](inputs/LCP-2_as-built_E-201_thru_E-209.pdf) · PDF, 49 KB

```
--- page 1 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
SINGLE-LINE DIAGRAM
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-201
SDG&E 12 kV
T-4  1000 kVA  3Ø  60 Hz
12 kV DELTA - 480Y/277 V    Z = 5.75 %
NGR-4
55.4 OHM
5 A CONT.
GFR-4 ALARM ONLY
1200 AF / 1200 AT
MCC-4   480 V  3Ø  3W + G   1200 A BUS   65 kA BRACING      AVAILABLE FAULT AT BUS 22.0 kA SYM
1B
30 AT
EF-12
DECK EXHAUST
2D
60 AT
P-210
BACKWASH
2F
30 AT
OZ-2
OZONE SKID
5B
175 AT
3F
70 AT
4C
SPARE
6A
50 AT
HX-2 / CT-2
COOLING
DS-OZ2, 30 A NF, AT SKID
SKID HAS OWN 120 V CPT
3 #2/0 + #6 G, 2" C
55 FT
LCP-2
AVAIL. FAULT 19.4 kA SYM
DS-1 200 A NF
VFD-201
40 HP
DS-201
FB-1
LR-1
LDR-1
P-201
40 HP
VFD-202
40 HP
DS-202
FB-2
LR-2
LDR-2
P-202
40 HP
VFD-203
50 HP
DS-203
FB-3
LR-3
3 #6 + #10 G
BYP-203  (MCC-4 UNIT 3F)
M3 BYPASS
OL-3
M2 DRIVE
P-203
40 HP
UPS-P1
120 V PANEL, CONTROL RM
CKT 4   PLC-2 CABINET
CKT 6   LCP-2 TB1
CKT 8   SPARE
2 #12 + G
SEE E-203
NOTES
1. ALL LCP-2 BRANCH AND MOTOR CONDUCTORS #6 AWG THHN/THWN-2 CU, U.N.O.
2. MOTORS P-201, P-202 LEAVE LCP-2 DIRECT. P-203 VIA BYP-203.
3. LCP-2 ENCLOSURE NEMA 12, 60 x 72 x 16, FAN/FILTER.
4. NGR-4 INSTALLED WITH T-4 REPLACEMENT, 08/2016. MCC-4 HAS NO NEUTRAL BUS.
5. MOTOR AND CABLE DATA: SEE FIELD SURVEY.

--- page 2 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
LCP-2 480 V POWER
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-202
FROM MCC-4 UNIT 5B  (3 #2/0, 1L1 1L2 1L3)
1L1
1L2
1L3
DS-1  200 A NON-FUSED, DOOR OPERATED
2L1
2L2
2L3
PDB-1  POWER DIST. BLOCK 380 A
2011
201F1
2012
201F2
2013
201F3
DS-201
100 A NF
FB-1  100 A
600 V, CLASS R
FRS-R-100
LR-1
3 % LINE REACTOR
55 A
L1
T1
L2
T2
L3
T3
VFD-201
AF300-4052
40 HP  52 A
2014
1
2015
2
2016
3
LDR-1
5 % LOAD REACTOR
55 A
TB5
P-201
40 HP
2021
202F1
2022
202F2
2023
202F3
DS-202
100 A NF
FB-2  100 A
600 V, CLASS R
FRS-R-100
LR-2
3 % LINE REACTOR
55 A
L1
T1
L2
T2
L3
T3
VFD-202
AF300-4052
40 HP  52 A
2024
4
2025
5
2026
6
LDR-2
5 % LOAD REACTOR
55 A
TB5
P-202
40 HP
2031
203F1
2032
203F2
2033
203F3
DS-203
100 A NF
FB-3  100 A
600 V, CLASS R
FRS-R-100
LR-3
3 % LINE REACTOR
55 A
L1
T1
L2
T2
L3
T3
VFD-203
AF300-4065
50 HP  65 A
2034
7
2035
8
2036
9
TB5
TO BYP-203, MCC-4 UNIT 3F
SEE E-207
FU-4, FU-5  5 A CC
CPT-1
1 kVA 480/120
SEE E-203
NOTES
1. DS-1, DS-201, 202, 203 HANDLES ARE
   PADLOCKABLE IN OFF.
2. #6 THHN THROUGHOUT BELOW PDB-1.
   ALL POWER LUGS LISTED 75 C.
3. NO LOAD REACTOR ON VFD-203.
4. VFD-203 CHANGED FROM 4052 TO
   4065 IN 2018 (4052 NOT IN STOCK).
5. ARC FLASH LABEL: SEE SP-07 APP. A.

--- page 3 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
120 V CONTROL AND 24 VDC DISTRIBUTION
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-203
480 V FROM FU-4, FU-5 (E-202)
CPT-1
1 kVA  480 / 120
FU-6 10 A
1X
1N
301
TB1-3
ES-1
LCP-2 DOOR
TB1-4
ES-2
PUMP PIT
TB1-5
CR-ES
120 VAC
1X1
1X2
9-5: E-204    10-6: E-205    11-7: E-206    12-8: E-207
302
PL-20
CONTROL ON
303
TS-1
CLOSE 95 F
FAN-1
FILTER FAN
304
HM-1
HOUR METER
FROM UPS-P1 CKT 6 (CONTROL RM)  120 V
TB1-1
TB1-2
U1
U2
PANEL LIGHT LT-1
GFCI RECEPT. REC-1
PS-1
24 VDC  5.0 A
120 VAC IN
P24
0V
TB2-1
TB2-2
FU-7
2 A
TB2-3
FIT-210  FLOW TRANSMITTER
311
FU-8
1 A
TB2-4
PT-201 / 202 / 203 LOOPS
312
FU-9
1 A
TB2-5
AIT-210  ORP ANALYZER I/O
313
FU-10
1 A
TB2-7
LIT-210  SUMP LEVEL XMTR
314
FU-11
1 A
TB2-8
HMI-2  DOOR DISPLAY
315
FU-12
2 A
TB2-9
SPARE
316
NOTES
1. E-STOPS SHOWN IN RELEASED (NORMAL) POSITION.
2. PS-1 0V IS NOT BONDED TO WIRE 2400.
3. PUMP DRIVE CONTROL: E-204, E-205, E-206.
4. TERMINAL SCHEDULE AND BILL OF MATERIAL: E-209.

--- page 4 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
VFD-201 CONTROL
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-204
2400
VFD-201
AF300-4052
POWER: E-202
1  RUN
2  ENABLE
3  RESET
4  MS1
5  COM
6  +24V
HS-201 HAND
2110
HS-201 AUTO
PLC-2 O:3/0
RUN CMD P-201
CR-ES
9-5
2111
PLC-2 O:3/4
FAULT RESET
2112
HS-201 HAND
2ND BLOCK
2113
2400
2114
TB2-14
JB-210:1
JB-210:2
TB2-15
2115
CR-LL
9-5: E-207
LSLL-210  SUMP LO-LO FLOAT
CLOSED WHEN LEVEL NORMAL
JB-210:5
JB-210:6
SPARE POLE
PL-21
SUMP LEVEL OK
TB2-16
FSL-210
RETURN MAIN, CLOSED ON FLOW
TB2-17
2116
CR-OZ
9-5: E-207
PLC-2 CABINET (CONTROL RM)
7  AI+
2120
TB3-2
AO O:5.0 (+)
8  AI COM
2121
TB3-3
AO COM
9  AO1
2122
TB3-4
AI I:4.0 (+)  SPEED
10  AO2
2123
TB3-5
AI I:4.1 (+)  AMPS
11  AO COM
2124
TB3-6
AI COM
12  R1A
2130
TB3-7
DI I:2/0  DRIVE OK
13  R1B
N/C
14  R1C
2401
TB3-1
+24 V FIELD
15  R2A
2131
TB3-8
DI I:2/1  RUNNING
16  R2C
2401
SHLD, GND AT PLC END
R1, R2 SHOWN DE-ENERGIZED. R1A-R1C N.O., R1B-R1C N.C.
NOTES
1. 2400 AND 2401 ARE COMMON TO ALL THREE DRIVES. ROUTING: E-209.
2. ALL FIELD CONTACTS DRY. #16 MTW CONTROL, #18 TSP ANALOG.
3. PLC-2 I/O RANGES: SEE PLC-2 I/O LIST.

--- page 5 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
VFD-202 CONTROL
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-205
2400
VFD-202
AF300-4052
POWER: E-202
1  RUN
2  ENABLE
3  RESET
4  MS1
5  COM
6  +24V
HS-202 HAND
2210
HS-202 AUTO
PLC-2 O:3/1
RUN CMD P-202
CR-ES
10-6
2211
PLC-2 O:3/5
FAULT RESET
2212
HS-202 HAND
2ND BLOCK
2213
2400
N/C
PLC-2 CABINET (CONTROL RM)
7  AI+
2220
TB3-12
AO O:5.1 (+)
8  AI COM
2221
TB3-13
AO COM
9  AO1
2222
TB3-14
AI I:4.2 (+)  SPEED
10  AO2
2223
TB3-15
AI I:4.3 (+)  AMPS
11  AO COM
2224
TB3-16
AI COM
12  R1A
2230
TB3-17
DI I:2/2  DRIVE OK
13  R1B
N/C
14  R1C
2401
TB3-1
+24 V FIELD
15  R2A
2231
TB3-18
DI I:2/3  RUNNING
16  R2C
2401
SHLD, GND AT PLC END
R1, R2 SHOWN DE-ENERGIZED. R1A-R1C N.O., R1B-R1C N.C.
NOTES
1. 2400 AND 2401 ARE COMMON TO ALL THREE DRIVES. ROUTING: E-209.
2. ALL FIELD CONTACTS DRY. #16 MTW CONTROL, #18 TSP ANALOG.
3. PLC-2 I/O RANGES: SEE PLC-2 I/O LIST.

--- page 6 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
VFD-203 CONTROL
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-206
2400
VFD-203
AF300-4065
POWER: E-202
1  RUN
2  ENABLE
3  RESET
4  MS1
5  COM
6  +24V
HS-203 HAND
2310
HS-203 AUTO
PLC-2 O:3/2
RUN CMD P-203
CR-ES
11-7
2311
2317
TB4-9
M2 AUX
BYP-203, E-207
TB4-10
PLC-2 O:3/6
FAULT RESET
2312
HS-203 HAND
2ND BLOCK
2313
2400
N/C
PLC-2 CABINET (CONTROL RM)
7  AI+
2320
TB3-22
AO O:5.2 (+)
8  AI COM
2321
TB3-23
AO COM
9  AO1
2322
TB3-24
AI I:4.4 (+)  SPEED
10  AO2
2323
TB3-25
AI I:4.5 (+)  AMPS
11  AO COM
2324
TB3-26
AI COM
12  R1A
2330
TB3-27
DI I:2/4  DRIVE OK
13  R1B
N/C
14  R1C
2401
TB3-1
+24 V FIELD
15  R2A
2331
TB3-28
DI I:2/5  RUNNING
16  R2C
2401
SHLD, GND AT PLC END
R1, R2 SHOWN DE-ENERGIZED. R1A-R1C N.O., R1B-R1C N.C.
NOTES
1. 2400 AND 2401 ARE COMMON TO ALL THREE DRIVES. ROUTING: E-209.
2. ALL FIELD CONTACTS DRY. #16 MTW CONTROL, #18 TSP ANALOG.
3. PLC-2 I/O RANGES: SEE PLC-2 I/O LIST.
4. MOTOR LEADS TO BYP-203, E-207.

--- page 7 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
BYP-203 AND OZONE INTERLOCK
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-207
MCC-4 BUS
FROM VFD-203 (E-202)
3L1
3L2
3L3
CB-3F
70 AT
M3
BYPASS
OL-3
SET 46 A
2034
2035
2036
M2
DRIVE
M2 LINE LUGS
P-203
40 HP
MECH. INTERLOCK
MCC-4 UNIT 3F ("BYP-203")
3X
3N
CPT-3F 480/120 150 VA
FU-31
3 A
TB3F-1
341
TB4-7
CR-ES
12-8
CR-LL
9-5
TB4-8
342
TB3F-2
SS-203
BYPASS
M2
M3
OL-3
IN LCP-2
SS-203
DRIVE
M3
M2
M3
PL-31
ON BYPASS
321
322
323
M2 AUXILIARY CONTACT TO LCP-2
TB4-9
M2 AUX
TB4-10
2317
2311   SEE E-206
OZONE SKID OZ-2 (120 V FROM SKID CPT-OZ, VIA DS-OZ2)
OZ-L
OZ-N
OZ1
TB4-11
CR-OZ
9-5
TB4-12
OZ2
K-GEN
O3 GENERATOR ENABLE
IN LCP-2
NOTES
1. SS-203 IS 3-POSITION, MAINTAINED: DRIVE - OFF - BYPASS. STOP PUMP BEFORE TURNING.
2. BYPASS ADDED 2012. FULL-VOLTAGE START, 60 HZ.
3. WIRES 341, 342, 2317, 2311 AND 2034-2036 RUN IN 1-1/2" C BETWEEN UNIT 3F AND LCP-2.
4. CB-3F HANDLE IS PADLOCKABLE AND INTERLOCKED WITH UNIT DOOR.
5. CONTACTS SHOWN DE-ENERGIZED, SS-203 OFF.

--- page 8 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
LCP-2 BACK PANEL LAYOUT
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-208
WD-2
WD-3
WD-5
WD-1
WD-4
DS-1
PDB-1
DS-201
FB-1
DS-202
FB-2
DS-203
FB-3
CPT-1
PS-1
VFD-201
10.0 W x 20.0 H x 10.2 D
VFD-202
10.0 W x 20.0 H x 10.2 D
VFD-203
10.0 W x 20.0 H x 10.2 D
LR-1
6.8 x 9.0
LR-2
6.8 x 9.0
LR-3
6.8 x 9.0
LDR-1
6.8 x 9.0
LDR-2
6.8 x 9.0
TB1 / TB2
TB3 / TB4
TB5
CR-ES/LL/OZ
36.0
4.0
4.0
28.0
1.5 TYP
3.0
54.0
66.0
NOTES
1. SCALE: NONE. DIMENSIONS IN INCHES. MEASURED 06/2022.
2. 36.0 IS CLEAR BETWEEN DUCTS WD-1 AND WD-4.
3. 28.0 IS CLEAR BETWEEN DUCTS WD-2 AND WD-3.
4. BACK PANEL 12 GA. STEEL, DRILLED AND TAPPED. USABLE DEPTH 14.5.
5. DUCT HEIGHT 2.5 (WD-5: 2.0). DUCTS FASTENED WITH 10-32 SCREWS.
6. ALL REACTORS PANEL MOUNTED BELOW WD-3.
7. FILTER FAN LOWER LEFT DOOR, EXHAUST GRILLE UPPER RIGHT DOOR.

--- page 9 of 9 ---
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
QUIVIRA BASIN AQUARIUM
Facilities Engineering, San Diego, CA
LSS-2 KELP CANYON RECIRC
LOCAL CONTROL PANEL LCP-2
TERMINALS, WIRE ROUTING, BILL OF MATERIAL
Drawn: WM   Orig: ERD 03/2009   AS-BUILT
File: LCP2-ASB
REV D
06/14/2022
E-209
TERMINAL SCHEDULE (USED POINTS)
TERM
WIRE
TO / SERVICE
TB1-1, 2
U1, U2
UPS-P1 CKT 6
TB1-3, 4, 5
1X, 1X1, 1X2
E-STOP STRING
TB2-1
P24
PS-1 +
TB2-2
0V
PS-1 -   (4 JUMPERED POINTS, 1 OPEN)
TB2-3 ... 8
FUSED 24 VDC LOADS, E-203
TB2-9
FU-12 SPARE
TB2-14
2114
VFD-201:6 / JB-210:1
TB2-15
2115
JB-210:2 / CR-LL:14, PL-21
TB2-16
2114
JUMPER FROM TB2-14 / FSL-210
TB2-17
2116
FSL-210 / CR-OZ:14
TB2-20
2400
CONTROL COMMON (4 JUMPERED POINTS)
TB2-21 ... 28
SPARE
TB3-1
2401
PLC-2 +24 V FIELD
TB3-2 ... 8
21xx
VFD-201 / PLC-2
TB3-12 ... 18
22xx
VFD-202 / PLC-2
TB3-22 ... 28
23xx
VFD-203 / PLC-2
TB4-1 ... 6
SPARE
TB4-7
341
BYP-203 TB3F-1 / CR-ES:12
TB4-8
342
CR-LL:5 / BYP-203 TB3F-2
TB4-9
2317
CR-ES:7 / BYP-203 M2 AUX
TB4-10
2311
BYP-203 M2 AUX / VFD-203:2
TB4-11
OZ1
OZ-2 SKID / CR-OZ:9
TB4-12
OZ2
CR-OZ:5 / OZ-2 SKID
TB5-1, 2, 3
2014-2016
P-201
TB5-4, 5, 6
2024-2026
P-202
TB5-7, 8, 9
2034-2036
BYP-203 M2 LINE LUGS
BILL OF MATERIAL
ITEM
QTY
DESCRIPTION
DS-1
1
DISC. SWITCH 200 A 3P NON-FUSED, FLANGE HANDLE
DS-201..203
3
DISC. SWITCH 100 A 3P NON-FUSED, DOOR HANDLE
FB-1..3
3
FUSE BLOCK 3P 100 A 600 V CLASS R, W/ REJECTION CLIPS
FU-1..3
9
FUSE FRS-R-100, 600 V, CLASS RK5 TIME DELAY
LR-1..3
3
REACTOR 3PH 55 A 3 % OPEN TYPE
LDR-1, 2
2
REACTOR 3PH 55 A 5 % OPEN TYPE
VFD-201, 202
2
OSTRANDER AF300-4052, 40 HP 480 V
VFD-203
1
OSTRANDER AF300-4065, 50 HP 480 V
PS-1
1
POWER SUPPLY 120 VAC / 24 VDC 5.0 A
CPT-1
1
CONTROL XFMR 480/120 1 kVA
CR-ES
1
RELAY 4PDT 120 VAC COIL, 10 A CONTACTS
CR-LL, CR-OZ
2
RELAY 4PDT 24 VDC COIL 62 mA, 10 A CONTACTS
PL-21
1
PILOT LIGHT LED 24 VDC 22 mA, GREEN
PL-20
1
PILOT LIGHT LED 120 VAC, WHITE
HS-201..203
3
SEL. SWITCH 3 POS HAND-OFF-AUTO, 2 NO HAND + 1 NO AUTO
LSLL-210
1
FLOAT SWITCH 2 POLE NO, 5 A 120/240 VAC
FSL-210
1
FLOW SWITCH PADDLE SPDT
TB1-TB4
LOT
TERMINAL BLOCK 22-10 AWG, 600 V, JUMPERABLE
TB5
9
TERMINAL BLOCK 14-2 AWG, 600 V
COMMON WIRE ROUTING (TERMINAL TO TERMINAL, #16 MTW)
2400
TB2-20
VFD-201:5
VFD-202:5
VFD-203:5
HS-203 / CR-ES
PLC O:3 COM
CR-LL:13, CR-OZ:13 AND PL-21 RETURN TO TB2-20 ON ONE 2400 CONDUCTOR.   HS-201, HS-202 COMMONS JUMPERED AT HS-203.
2401
TB3-1
VFD-201:14
VFD-201:16
VFD-202:14
VFD-202:16
VFD-203:14
VFD-203:16
REVISIONS
REV
DATE
DESCRIPTION
A
03/2009
ORIGINAL ISSUE, ERD
B
10/2012
ADDED BYP-203, M2 AUX, TB4-7 TO 10
C
11/2018
VFD-203 NOW AF300-4065
D
06/2022
P-203 MOTOR, LAYOUT MEASURED, TB SCHEDULE
```

## LCP-2\_field\_survey\_2025-12-18.docx

[Open the file](inputs/LCP-2_field_survey_2025-12-18.docx) · Word document, 38 KB

#### LCP-2 field survey for the drive change

William Moretti, Electronics and Controls. Walked down 15 to 18 December 2025. LCP-2 was locked out for 20 minutes on each of the 15th, 16th and 17th, all the no-pump time LSS would give me, to read wire numbers and landings. Everything else was done with the door shut. Drive settings were read out on the 18th, see the upload file.

##### Motors

| **Nameplate**                 | **P-201**       | **P-202**     | **P-203**                   |
|-------------------------------|-----------------|---------------|-----------------------------|
| Make, year                    | US Motors, 1999 | Baldor, 2003  | Baldor, 2022                |
| hp / volts / Hz               | 40 / 460 / 60   | 40 / 460 / 60 | 40 / 460 / 60               |
| FLA                           | 48.5 A          | 47.8 A        | 46.0 A                      |
| rpm                           | 1775            | 1770          | 1780                        |
| Power factor                  | 0.84            | 0.85          | 0.86                        |
| Service factor                | 1.15            | 1.15          | 1.15 (1.0 on inverter)      |
| Design, insulation class      | B, F            | B, F          | B, F                        |
| Other marking on plate        | none            | none          | INVERTER DUTY, MG 1 PART 31 |
| Running amps at drive, 17 Dec | 39.2 at 54 Hz   | 38.6 at 54 Hz | standby, not read           |
| Highest logged, last 12 mo.   | 42.7 at 57 Hz   | 41.9 at 57 Hz | 41.0 at 58 Hz               |

##### Cable, pulled with a footage wheel and checked against the conduit

| **Run**                            | **Length, terminal to terminal** | **Conductors**            |
|------------------------------------|----------------------------------|---------------------------|
| VFD-201 to P-201                   | 165 ft                           | 3 \#6 THWN-2, \#10 G, RMC |
| VFD-202 to P-202                   | 138 ft                           | 3 \#6 THWN-2, \#10 G, RMC |
| VFD-203 to BYP-203 (MCC-4 unit 3F) | 48 ft                            | 3 \#6 THWN-2, \#10 G, RMC |
| BYP-203 to P-203                   | 112 ft                           | 3 \#6 THWN-2, \#10 G, RMC |

##### Panel

- Air temperature in LCP-2 at the drive inlets, door shut, all three drives loaded: 46 °C on 9 September 2025 (hot week, pump room at 34 °C). On 17 December it was 33 °C. Filter was clean both times.

- Duct and device spacing taped again. E-208 is right.

- PS-1 load, clamp on the output: 1.9 A.

- Panel door is hard to close over the keypad of VFD-203. Not a problem for the new ones.

- There is space for one pair of people at the open panel and no more.

##### Wiring checked against the drawings

I read the landing of every wire on the three drives. They match E-202 and E-204 to E-206, with these exceptions. I have not had time to mark up the drawings.

- VFD-202: wire 2222 is on terminal 10 and wire 2223 is on terminal 9. Speed and amps read correctly on the HMI.

- VFD-203: wire 2036 is on T1 and 2034 is on T3. 2035 is on T2. P-203 turns the right way on the drive and on bypass.

- VFD-203: \#10 ground lug was loose. Tightened.

##### Around the panel

- Float junction box JB-210 is on the pump room wall about 12 ft from MCC-4 unit 3F. The float is a two-pole unit. I tested both poles during the outage on the 17th, both open when the float drops.

- OZ-2 skid, with its disconnect DS-OZ2, is at the east end of the pump room. UPS-P1 is in the control room, lockable breakers.

- Quarterly bypass test, 20 November: P-201 in auto, P-203 on bypass for 30 minutes, 43.6 A with HV-203D set for 24 psi.

- Getting P-203 over to bypass with any wiring work in unit 3F, and the same coming back, I would allow 1 h 15 min each way.

- The shop has a 480 V, 3-phase, 30 A fused test outlet. The new drives are on the pallet by the bench, not opened except to read serial numbers.

## LSS-2\_operating\_limits\_issue4.docx

[Open the file](inputs/LSS-2_operating_limits_issue4.docx) · Word document, 37 KB

#### LSS-2 Kelp Canyon: operating limits for planned work

Prepared by Joyce Taylor (Curator of Fishes) and Virginia Nguyen (Life Support Systems). Issue 4, 9 January 2026. Exhibit volume 310,000 gal, 56 °F, about 480 animals including 2 giant sea bass, 14 leopard sharks and the sardine school.

##### Flow

| **Condition**                               | **Limit**                                                                                                                 |
|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Normal                                      | Two pumps, 2,300 gpm, third pump on standby                                                                               |
| One pump                                    | At least 1,050 gpm. No more than 9 hours in one stretch, from the second pump stopping to a second pump running again     |
| After a one-pump period longer than 2 hours | 36 hours on two pumps before the next one                                                                                 |
| No pump                                     | 20 minutes, once in any 24 hours. Surge aeration on before the flow stops                                                 |
| Single pump on bypass (P-203)               | Throttle HV-203D to hold 22 psi or more on PI-203. This keeps the motor under nameplate current and gives about 1,150 gpm |

##### Sump

No pump runs without a working automatic sump lo-lo trip. In 2016 a pump ran on with the trip jumpered and the exhibit lost 14 inches overnight. A person watching the level does not replace the trip.

##### Ozone

- Stop the OZ-2 generator at the skid panel, then keep two pumps running for 30 minutes before going to one pump.

- Ozone may be off for up to 48 hours.

- Restart after 60 minutes of steady two-pump flow. LSS does the restart.

##### Animals

- No feeding from noon on the day of the work.

- An LSS operator is on site for the whole of any one-pump period and reads dissolved oxygen every 30 minutes. Call Joyce below 85 % saturation. Below 80 %, a second pump must be started.

- Surge aeration stays on from one hour before until two pumps have run for two hours.

##### Calendar, week of 25 January 2026

| **Night**               | **Pump room available** | **Event**                                 |
|-------------------------|-------------------------|-------------------------------------------|
| Sun 25 Jan              | 19:00 to 07:00          | None                                      |
| Mon 26 Jan              | 19:00 to 07:00          | None                                      |
| Tue 27 Jan              | 19:00 to 07:00          | None                                      |
| Wed 28 Jan              | No                      | Night at the Reef sleepover, Kelp theater |
| Thu 29 Jan              | No                      | Donor dinner, Kelp theater                |
| Fri 30 Jan to Sun 1 Feb | No                      | Winter late hours, open to 22:00          |

The Kelp theater shares a wall with the pump room. We had complaints of a whine in 2017, before the drives were set up the way they are now.

## Ostrander\_AF300\_User\_Guide\_pages.pdf

[Open the file](inputs/Ostrander_AF300_User_Guide_pages.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ostrander AF3-UG-07
1
OSTRANDER AF300 Series
User guide, document AF3-UG-07, 2006. Pages 4-2 to 4-6 and 6-1 to 6-5 only.
4 Control terminals
No.
Name
Description
1
RUN
Run when connected to COM
2
ENABLE
Connect to COM to permit running. Open = output off, motor coasts
3
RESET
Momentary connection to COM resets a fault
4
MS1
Connected to COM: speed A17 replaces the analog reference
5
COM
Common for terminals 1 to 4 and for +24V
6
+24V
Auxiliary supply, 24 V DC, 300 mA maximum
7
AI+
4 to 20 mA input, 250 Ω
8
AI COM
Analog input common
9
AO1
Analog output 1. Function: A32
10
AO2
Analog output 2. Function: A33
11
AO COM
Analog output common
12
R1A
Relay 1 N.O.
13
R1B
Relay 1 N.C.
14
R1C
Relay 1 common
15
R2A
Relay 2 N.O.
16
R2C
Relay 2 common
The four inputs have internal pull-ups. No external supply is needed. COM terminals of several drives may be connected
together.
Relay 1 is fixed. It is energized when the drive is powered and has no fault. It releases on a fault or on loss of power.
Relay 2 is fixed. It is energized while the output is on.
4.4 Analog output scaling
A32 / A33
Signal
4 mA
20 mA (fixed)
1
Output frequency
0 Hz
120 % of base frequency A03
2
Output current
0 A
200 % of rated drive output current
3
DC bus voltage
0 V
1000 V
4.5 Rated output current
Type
hp
Output A
AF300-4040
30
40
AF300-4052
40
52
AF300-4065
50
65
AF300-4077
60
77

--- page 2 of 2 ---
Ostrander AF3-UG-07
2
6 Parameter reference
No.
Name
Values and units
A01
Run command source
0 keypad, 1 terminals
A02
Speed reference source
0 keypad, 1 AI
A03
Base frequency
Hz
A04
Base voltage
V
A05
Acceleration time
s, from 0 to base frequency A03
A06
Deceleration time
s, from base frequency A03 to 0
A07
Lower speed limit
Hz
A08
Upper speed limit
Hz
A09
Stop mode
0 coast, 1 ramp
A10
Reverse
0 disabled, 1 enabled
A12
AI low
mA
A13
Frequency at AI low
Hz
A14
AI high
mA
A15
Frequency at AI high
Hz
A16
AI below 3 mA
0 trip E17, 1 hold last speed, 2 run at A18
A17
Speed when MS1 is closed
Hz
A18
Speed on loss of AI
Hz
A20
Electronic motor overload
% of rated drive output current
A21
Overload type
0 standard motor, 1 inverter motor
A22
V/Hz curve
0 constant torque, 1 high start, 2 variable torque (squared)
A23
Torque boost
%
A30
Skip frequency 1, center
Hz, 0 = off
A31
Skip frequency 1, band
Hz, applied above and below the center
A32
AO1 function
See 4.4
A33
AO2 function
See 4.4
A40
Auto restart, attempts
0 to 10. Covers overvoltage, undervoltage and overcurrent
A41
Auto restart, delay
s
A42
Run at power-up
0 RUN must be opened and closed, 1 start at once if RUN is closed
A43
Speed search
0 off, 1 catch a spinning motor
A44
Power loss ride-through
0 off, 1 on
A50
Carrier frequency
kHz, 1 to 12. Reduce output current 2 % per kHz above 8
A60
Parameter lock
0 open, 1 locked
```

## PLC-2\_IO\_list\_LSS-2.xlsx

[Open the file](inputs/PLC-2_IO_list_LSS-2.xlsx) · Excel workbook, 8 KB

**Sheet: LSS-2 pumps**

| PLC-2 I/O list, LSS-2 recirculation pumps |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Exported from the PLC project, rev 14, 3 October 2025 |   |   |   |   |   |   |   |   |
| Address | Tag | Type | Signal | Raw / state | Engineering range | Wire | LCP-2 terminal | Use in program |
| O:3/0 | P201\_RUN\_CMD | DO relay | Dry contact, maintained | 1 = run |   | 2110 (via HS) |   |   |
| O:3/4 | P201\_RESET | DO relay | Dry contact, 1 s pulse | 1 = reset |   | 2112 |   |   |
| I:2/0 | P201\_DRIVE\_OK | DI 24 V | From drive relay | 1 = OK, 0 = failed |   | 2130 | TB3-7 | 0 for 2 s: alarm, start standby pump |
| I:2/1 | P201\_RUNNING | DI 24 V | From drive relay | 1 = running |   | 2131 | TB3-8 | Run confirm, hour count |
| O:5.0 | P201\_SPD\_REF | AO | 4 to 20 mA, sourced by PLC | 0 to 100 % | 0.0 to 60.0 Hz | 2120, 2121 | TB3-2, 3 | Flow PID output |
| I:4.0 | P201\_SPD\_FB | AI | 4 to 20 mA | 4 to 20 mA | 0.0 to 72.0 Hz | 2122, 2124 | TB3-4, 6 | HMI, deviation alarm 3 Hz for 30 s |
| I:4.1 | P201\_AMPS | AI | 4 to 20 mA | 4 to 20 mA | 0.0 to 104.0 A | 2123, 2124 | TB3-5, 6 | HMI, trend |
| O:3/1 | P202\_RUN\_CMD | DO relay | Dry contact, maintained | 1 = run |   | 2210 (via HS) |   |   |
| O:3/5 | P202\_RESET | DO relay | Dry contact, 1 s pulse | 1 = reset |   | 2212 |   |   |
| I:2/2 | P202\_DRIVE\_OK | DI 24 V | From drive relay | 1 = OK, 0 = failed |   | 2230 | TB3-17 | 0 for 2 s: alarm, start standby pump |
| I:2/3 | P202\_RUNNING | DI 24 V | From drive relay | 1 = running |   | 2231 | TB3-18 | Run confirm, hour count |
| O:5.1 | P202\_SPD\_REF | AO | 4 to 20 mA, sourced by PLC | 0 to 100 % | 0.0 to 60.0 Hz | 2220, 2221 | TB3-12, 13 | Flow PID output |
| I:4.2 | P202\_SPD\_FB | AI | 4 to 20 mA | 4 to 20 mA | 0.0 to 72.0 Hz | 2222, 2224 | TB3-14, 16 | HMI, deviation alarm 3 Hz for 30 s |
| I:4.3 | P202\_AMPS | AI | 4 to 20 mA | 4 to 20 mA | 0.0 to 104.0 A | 2223, 2224 | TB3-15, 16 | HMI, trend |
| O:3/2 | P203\_RUN\_CMD | DO relay | Dry contact, maintained | 1 = run |   | 2310 (via HS) |   |   |
| O:3/6 | P203\_RESET | DO relay | Dry contact, 1 s pulse | 1 = reset |   | 2312 |   |   |
| I:2/4 | P203\_DRIVE\_OK | DI 24 V | From drive relay | 1 = OK, 0 = failed |   | 2330 | TB3-27 | 0 for 2 s: alarm, start standby pump |
| I:2/5 | P203\_RUNNING | DI 24 V | From drive relay | 1 = running |   | 2331 | TB3-28 | Run confirm, hour count |
| O:5.2 | P203\_SPD\_REF | AO | 4 to 20 mA, sourced by PLC | 0 to 100 % | 0.0 to 60.0 Hz | 2320, 2321 | TB3-22, 23 | Flow PID output |
| I:4.4 | P203\_SPD\_FB | AI | 4 to 20 mA | 4 to 20 mA | 0.0 to 72.0 Hz | 2322, 2324 | TB3-24, 26 | HMI, deviation alarm 3 Hz for 30 s |
| I:4.5 | P203\_AMPS | AI | 4 to 20 mA | 4 to 20 mA | 0.0 to 130.0 A | 2323, 2324 | TB3-25, 26 | HMI, trend |

**Sheet: LSS-2 other**

| PLC-2 I/O list, LSS-2 instruments |   |   |   |   |
|---|---|---|---|---|
| Exported from the PLC project, rev 14, 3 October 2025 |   |   |   |   |
| Address | Tag | Type | Range | Alarm / action |
| I:6.0 | FIT210\_FLOW | AI | 0 to 3000 gpm | Low 1,900 (two pumps), 1,050 (one pump) |
| I:6.1 | PT201\_PRESS | AI | 0 to 60 psi |   |
| I:6.2 | PT202\_PRESS | AI | 0 to 60 psi |   |
| I:6.3 | PT203\_PRESS | AI | 0 to 60 psi |   |
| I:6.4 | LIT210\_LEVEL | AI | 0 to 96 in | Low 30 in: alarm. Lo-lo 22 in: RUN\_CMD off, all pumps |
| I:6.5 | AIT210\_ORP | AI | 0 to 1000 mV | High 420 mV: ozone off |
| I:2/8 | LCP2\_24V\_OK | DI 24 V | 1 = OK | Alarm |

## SP-07\_electrical\_work\_and\_lockout\_rev5.docx

[Open the file](inputs/SP-07_electrical_work_and_lockout_rev5.docx) · Word document, 37 KB

#### SP-07 Electrical work and lockout

Quivira Basin Aquarium safety procedure. Owner: Michelle Garrett, Safety Officer. Revision 5, 2 June 2025. Meets Cal/OSHA Title 8 sections 3314 and 2320 and follows NFPA 70E.

##### 1 Rules

1.  No work on or near exposed conductors at 50 V or more unless they are de-energized, locked, tagged and tested dead. Testing for voltage is the only exception.

2.  An enclosure is one work zone. Every conductor in it at 50 V or more must be dead before work starts inside, whatever circuit it belongs to.

3.  MCC units are separate zones. A unit may be worked on with the MCC bus live when its own breaker is locked off, the shutters are in place, and every other supply to the unit is locked off.

4.  One lock and one tag for each worker on each isolation point. Nobody works under another person’s lock.

5.  The job sheet lists every source by its isolation point, with the voltage and what it feeds. "See drawing" is not enough.

6.  Test sequence: prove the tester on a known source, test each phase to phase and each conductor to ground, prove the tester again. Test all terminal strips in the enclosure, not just the incoming lugs.

7.  Two qualified persons for anything over 120 V.

8.  Lifted wires, jumpers and temporary wiring go in the temporary change log (form SP-07C) with a numbered tag at each end, and are signed off when removed.

9.  Restoring power: count tools, remove grounds and temporary wiring, close doors, clear people, remove locks, tell the LSS operator.

##### 2 Group jobs and shift change

If a job runs over a shift change or stops for more than one shift, the panel is either returned to a safe operating condition or left locked out with the status written on the door. The next crew re-tests before touching anything.

##### Appendix A Arc flash labels, MCC-4 area (study of 2023)

| **Equipment** | **Incident energy at 18 in** | **Boundary** | **PPE category**  |
|---------------|------------------------------|--------------|-------------------|
| MCC-4 main    | Above 40 cal/cm²             | n/a          | No energized work |
| MCC-4 units   | 6.1 cal/cm²                  | 4 ft 2 in    | 2                 |
| LCP-2         | 5.4 cal/cm²                  | 3 ft 10 in   | 2                 |
| UPS-P1        | Under 1.2 cal/cm²            | n/a          | Gloves, glasses   |
| OZ-2 skid     | 3.0 cal/cm²                  | 2 ft 8 in    | 1                 |
