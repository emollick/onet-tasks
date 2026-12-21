# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Equipment\_and\_Instrument\_List\_RevB.xlsx

[Open the file](inputs/Equipment_and_Instrument_List_RevB.xlsx) · Excel workbook, 11 KB

**Sheet: Equipment**

| EQUIPMENT LIST |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Project 26-0417  Post Road GWTS   Rev B   2026-08-28   Prepared: V. Rios   Checked: D. Andrews |   |   |   |   |   |   |   |
| Tag | Description | Size / capacity | HP | Power | Starter / control | Contacts available to PLC (dry) | Remarks |
| P-101 | EW-1 submersible well pump | 14 gpm | 1 | 480/3/60 | FVNR starter, HOA, MCC-1 | RUN aux NO (closed = running); OL aux NC (opens on overload trip); HOA aux NO (closed = in AUTO) | Throttled by hand valve at wellhead |
| P-102 | EW-2 submersible well pump | 18 gpm | 1.5 | 480/3/60 | FVNR starter, HOA, MCC-1 | RUN aux NO (closed = running); OL aux NC (opens on overload trip); HOA aux NO (closed = in AUTO) | Throttled by hand valve at wellhead |
| P-103 | EW-3 submersible well pump | 10 gpm | 1 | 480/3/60 | FVNR starter, HOA, MCC-1 | RUN aux NO (closed = running); OL aux NC (opens on overload trip); HOA aux NO (closed = in AUTO) | Throttled by hand valve at wellhead |
| T-201 | Equalization tank | 8 ft 0 in ID x 8 ft 0 in sidewall, FRP |   |   |   |   | Flat bottom, overflow invert 7 ft 6 in above floor |
| P-201A | Transfer pump A | 60 gpm @ 65 ft TDH | 2 | 480/3/60 | FVNR starter, HOA, MCC-1 | RUN aux NO (closed = running); OL aux NC (opens on overload trip); HOA aux NO (closed = in AUTO) | Constant speed |
| P-201B | Transfer pump B | 60 gpm @ 65 ft TDH | 2 | 480/3/60 | FVNR starter, HOA, MCC-1 | RUN aux NO (closed = running); OL aux NC (opens on overload trip); HOA aux NO (closed = in AUTO) | Constant speed |
| BF-201A/B | Duplex bag filter housing, 25 micron | 75 gpm, 150 psig |   |   |   |   | Manual changeover. Bag differential limits: see design basis |
| AS-301 | Low-profile tray air stripper | Tamarack TLP-4-600 |   |   |   |   | See vendor data TLP-4-600 |
| B-301 | Stripper blower | 600 cfm @ 24 in w.c. | 7.5 | 480/3/60 | FVNR starter, HOA, MCC-1 | RUN aux NO (closed = running); OL aux NC (opens on overload trip); HOA aux NO (closed = in AUTO) | Max 4 starts per hour |
| P-301 | Stripper discharge pump | 75 gpm @ 70 ft TDH at 60 Hz | 3 | 480/3/60 | VFD, HOA, 4-20 mA speed reference | RUN relay NO (closed = running); FAULT relay NC (opens on drive fault); HOA aux NO (closed = in AUTO) | Min speed 30 Hz. 4-20 mA = 0-60 Hz |
| H-401 | Off-gas duct heater | 6 kW, SCR |   | 480/3/60 | Contactor + SCR, 4-20 mA = 0-100 % output | Contactor aux NO (closed = contactor in) | Coil wired through FSL-401 and TSHH-401. Blower to run 5 min after heater off |
| C-401 | Vapor-phase carbon vessel | 1,000 lb, 8 in connections |   |   |   |   | Off-gas 50 % RH or less at inlet; keep under 100 degF |
| C-501A/B | Liquid-phase carbon vessels | 1,000 lb each, 75 psig rated |   |   |   |   | Lead/lag, manual valves |
| EF-901 | Building exhaust fan | 1,200 cfm | 0.5 | 120/1/60 | Starter in panel, HOA | RUN current switch NO (closed = running); HOA aux NO (closed = in AUTO) | Fed ahead of MCR-900. No separate overload contact |
| UH-901 | Electric unit heater | 10 kW |   | 480/3/60 | Own thermostat | none | Not connected to PLC |
| HT-101 | Well line heat trace | 3 circuits |   | 277/1/60 | Own controller HTC-101 | See XA-101 | Not connected to PLC except XA-101 |

**Sheet: Instruments**

| INSTRUMENT INDEX |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Project 26-0417  Post Road GWTS   Rev B   2026-08-28   Prepared: V. Rios   Checked: D. Andrews |   |   |   |   |   |   |   |   |   |
| Tag | Service | Type | Power / circuit | Signal | Calibrated range / setting | Contact action | P&amp;ID | Submittal | Remarks |
| LIT-101 | EW-1 well level | Submersible pressure transducer, vented | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-30 ft water above sensor | n/a | I-101 | 40 91 23-01 |   |
| LIT-102 | EW-2 well level | Submersible pressure transducer, vented | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-30 ft water above sensor | n/a | I-101 | 40 91 23-01 |   |
| LIT-103 | EW-3 well level | Submersible pressure transducer, vented | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-30 ft water above sensor | n/a | I-101 | 40 91 23-01 |   |
| FIT-101 | EW-1 flow | Mag meter, 1 in | 120 VAC, powered 4-20 mA output | 4-20 mA | 0-30 gpm | n/a | I-101 | 40 91 10-02 |   |
| FIT-102 | EW-2 flow | Mag meter, 1 in | 120 VAC, powered 4-20 mA output | 4-20 mA | 0-50 gpm | n/a | I-101 | 40 91 10-02 | Reused from Tank 7 pilot system, kept at its factory range |
| FIT-103 | EW-3 flow | Mag meter, 1 in | 120 VAC, powered 4-20 mA output | 4-20 mA | 0-30 gpm | n/a | I-101 | 40 91 10-02 |   |
| XA-101 | Well line heat trace status | Relay in HTC-101 | Dry contact | Discrete | n/a | Closed = healthy, opens on fault or loss of power | I-101 | 40 41 13-01 | Ground fault, low temperature or power loss |
| LIT-201 | T-201 level | Radar, top mounted | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-8 ft above tank floor | n/a | I-101 | 40 91 23-04 |   |
| LSHH-201 | T-201 high-high level | Float on stilling rod, height adjustable | Dry contact | Discrete | Set in field | Closed = healthy, opens on high level | I-101 | 40 91 23-06 | Independent of LIT-201 |
| PI-201 | P-201 discharge pressure | Gauge, 2-1/2 in | none | Local | 0-60 psig | n/a | I-101 | 40 91 19-01 | Local reading only |
| PDIT-201 | Bag filter differential | DP transmitter | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-30 psid | n/a | I-101 | 40 91 19-03 |   |
| PIT-301 | AS-301 sump air pressure | Low-range pressure transmitter | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-40 in w.c. | n/a | I-102 | 40 91 19-04 |   |
| PSLL-301 | AS-301 low-low air pressure | Pressure switch, adjustable 2-20 in w.c. | Dry contact | Discrete | Set in field | Open = low air pressure, closes on rising pressure | I-102 | By AS-301 vendor | Was PSL-301 on Rev A |
| LIT-301 | AS-301 sump level | DP transmitter, low side to air plenum | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-36 in above sump floor | n/a | I-102 | 40 91 23-05 |   |
| LSHH-301 | AS-301 sump high-high level | Float in external cage, height adjustable | Dry contact | Discrete | Set in field | Closed = healthy, opens on high level | I-102 | By AS-301 vendor | Independent of LIT-301 |
| FSL-401 | Off-gas duct airflow | Paddle / sail switch | Dry contact | Discrete | Fixed, 350 cfm | Open = low airflow, closes on airflow | I-102 | By H-401 vendor | Second pole wired in H-401 coil circuit |
| TSHH-401 | H-401 high limit | Capillary limit, manual reset at heater | Dry contact | Discrete | Fixed, 150 degF | Closed = healthy, opens on high temperature | I-102 | By H-401 vendor | Second pole wired in H-401 coil circuit |
| TIT-401 | Off-gas temp. after heater | RTD with transmitter | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-200 degF | n/a | I-102 | 40 91 16-01 | Controls H-401 |
| PIT-501 | C-501 inlet pressure | Pressure transmitter | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-60 psig | n/a | I-102 | 40 91 19-03 |   |
| FIT-501 | Discharge flow | Mag meter, 2 in | 120 VAC, powered 4-20 mA output | 4-20 mA | 0-100 gpm | n/a | I-102 | 40 91 10-02 | Meter of record for the sewer authorization. Totalize in PLC |
| AIT-501 | Discharge pH | pH sensor with transmitter | 120 VAC, powered 4-20 mA output | 4-20 mA | 0-14 pH | n/a | I-102 | 40 91 26-01 |   |
| AIT-901 | Building combustible gas | Infrared, methane calibrated | 24 VDC, 3-wire, powered 4-20 mA output | 4-20 mA | 0-100 % LEL | n/a | I-102 | 28 33 00-01 | Output drops to 2 mA on detector fault |
| TIT-901 | Building temperature | RTD with transmitter, wall mounted | 24 VDC, loop powered by PLC panel | 4-20 mA | 0-100 degF | n/a | I-102 | 40 91 16-01 |   |
| LSH-901 | Containment sump level | Float | Dry contact | Discrete | Fixed, 3 in above sump floor | Closed = healthy, opens on high level | I-102 | 40 91 23-06 | Also receives T-201 overflow |

**Sheet: Panel PLC-900**

| PANEL DEVICES |   |   |   |   |
|---|---|---|---|---|
| Project 26-0417  Post Road GWTS   Rev B   2026-08-28   Prepared: V. Rios   Checked: D. Andrews |   |   |   |   |
| Tag | Description | PLC side | Contact / coil action | Remarks |
| HS-900 | Emergency stop pushbutton | Input | Closed = healthy, opens when pressed | Breaks MCR-900 coil. Second contact to PLC. Maintained, twist to release |
| HS-901 | System OFF / AUTO selector | Input | Closed = AUTO |   |
| PB-901 | Alarm reset pushbutton | Input | Closed = pressed | Panel door |
| PB-902 | Horn silence pushbutton | Input | Closed = pressed | Panel door |
| XS-901 | UPS-901 on battery | Input | Closed = on utility power, opens on battery | UPS-901 carries PLC, HMI, modem and instruments for 30 min |
| JS-901 | Incoming power monitor, 480 V | Input | Closed = healthy, opens on phase loss, low voltage or reversal |   |
| XL-901 | Alarm beacon, red, outside door | Output | Energize = on | 120 VAC |
| XH-901 | Alarm horn | Output | Energize = on | 120 VAC |
| XA-901 | Dialer contact | Output | Energized = no call-out alarm, de-energize to call | Hard-wired contact to site dialer. Alarm text goes by Ethernet |
| MCR-900 | Master control relay | Hard-wired | n/a | Drops coil power to all MCC-1 starters, the P-301 drive enable and the H-401 contactor. EF-901 is fed ahead of it. Not a PLC point |

## Gonzales\_Operations\_Requests\_2026-09-10.eml

[Open the file](inputs/Gonzales_Operations_Requests_2026-09-10.eml) · email, 2 KB

```
From: Noah Gonzales <ngonzales@kahiltnaenv.com>
To: Wanda Nguyen <wnguyen@kahiltnaenv.com>
Cc: Danielle Andrews <dandrews@kahiltnaenv.com>
Date: Thu, 10 Sep 2026 16:42:18 -0800
Subject: Post Road GWTS - what operations wants from the controls

Wanda,

You asked what I'd want different from the Tank 7 pilot system. My list:

1. Power bumps. We get three or four every winter. I don't want to drive out for those. Have it come back on its own, one motor at a time. Tank 7 started everything together and tripped the main.

2. Frozen well line. In January 2025 the EW-4 line at Tank 7 froze and the pump ran against it all weekend. If a well pump is running and the flow is under about 3 gpm, shut that well off and call me. Leave the other wells running. I want to look at it before it runs again.

3. Building heat. Same month the unit heater quit and the blower pulled the room down until the trays froze. Danielle has the 45 and 38 numbers in her design basis. Call me at 45, any hour. That's the one that gives me time to get there.

4. Bag changes. I'll put both transfer pumps in OFF at the starters and swap bags. Takes 15 minutes. Please don't latch anything or call the dialer because I did that. HMI message is fine.

5. Dialer. Tank 7 called me 41 times in one month and most of it was well pumps cycling. Call me if the system is down, or if it will be down soon. Dirty bags can call in the daytime.

6. After a leak or a gas alarm I want to be standing at the panel to reset it.

7. If one transfer pump fails, run on the other one and tell me in the daytime.

Heat trace fault can call in the daytime, October through April. The rest of the year just log it.

Noah

Noah Gonzales
Operations Supervisor, Remediation Systems
Kahiltna Environmental Group, Inc.
Anchorage, Alaska
```

## KEG-CS-410\_Controls\_Standard\_Rev3.pdf

[Open the file](inputs/KEG-CS-410_Controls_Standard_Rev3.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
KEG-CS-410 Rev 3
Page 1
KEG-CS-410: Controls for Packaged Treatment Systems
Kahiltna Environmental Group, Inc.   Controls Group   Revision 3, effective 2025-11-03   Owner: W. Nguyen
1. Scope
1.1  This standard covers PLC-controlled treatment skids and buildings of up to about 150 I/O points. It sets the
content and layout of the controls design package that goes to the panel builder and the PLC programmer.
1.2  The package is an I/O list, a setpoint and alarm schedule, a cause and effect matrix, and a control narrative.
The first three go in one workbook.
2. Controller and I/O modules
2.1  Use the Allen-Bradley CompactLogix 5380 family, processor 5069-L320ER (up to 16 local I/O modules).
Standard modules:
Type
Module
Points
Use
DI
5069-IB16
16
24 VDC sinking inputs
DO
5069-OW16
16
Relay outputs, with interposing relays for 120 VAC coils
AI
5069-IF8
8
4-20 mA, 2-wire or 4-wire
AO
5069-OF4
4
4-20 mA
2.2  Install spare points of every type equal to at least 20 percent of the points used of that type. Spares are wired
to terminals.
2.3  Slot order from the processor: all DI modules, then DO, AI, AO. Slots count from 1. Points and channels
count from 0.
2.4  Where a type has more than one module, put the A and B units of a duplex pair on different modules.
3. I/O list
3.1  One row per hard-wired point, spares included. Columns: item number, PLC tag, device tag, description, I/O
type, slot, point, signal, range and units (analog), state when energized or closed, P&ID sheet, remarks.
3.2  PLC tags are the device tag without the hyphen, an underscore, and a suffix: _CMD run or enable command,
_RUN running or closed status, _OK contact that is closed when healthy (overload, fault, high float, emergency
stop, power), _ON switch that closes when the condition is met (air pressure, airflow), _AUTO selector in auto,
_PB pushbutton, _PV analog input, _OUT analog output. Example: P101_RUN.
4. Signals and failure
4.1  Wire alarm and trip contacts so that a broken wire or lost power looks like the alarm.
4.2  An analog input below 3.6 mA or above 21.0 mA is a lost signal. Every lost signal alarms.
4.3  Where an analog input drives a trip or a pump, a lost signal also causes the action that the instrument
protects against. Where it only indicates or totals, alarm only. Show the result for each instrument in the cause
and effect matrix.
5. Setpoint and alarm schedule
5.1  One row per control setpoint, alarm and trip. Columns: tag, function, value, units, mA equivalent (4-20 mA
inputs), direction, time delay, deadband or reset value, alarm priority, latched or self-clearing, basis. Include
setpoints of field-set switches, marked as such.
5.2  Basis means the source document and, where a value was worked out, the calculation. Put calculations on
their own sheet so they can be checked.

--- page 2 of 3 ---
KEG-CS-410 Rev 3
Page 2
5.3  Use these time delays unless the process calls for something else:
Function
Delay
Analog high or low alarm
10 s
Analog trip (level, pressure, temperature)
5 s
Float switch
3 s
Air pressure or airflow switch, after start-up bypass
5 s
Motor fail to start or fail to stop (command and run status disagree)
5 s
Low flow with pump running
60 s
Lost analog signal
2 s
Combustible gas alarm and trip
None
Emergency stop, overload, drive fault
None
6. Alarm priority
Priority
Meaning
Call-out
1
Treatment is stopped or a person, the building or a permit limit is at risk
Dialer, any hour
2
Equipment or process needs attention within a day or so; treatment
continues or can ride through
Dialer, 0700 to 1900 only
3
For information or the weekly visit
None. HMI and log only
6.1  Normal cycling is not an alarm. Do not alarm on pumps stopping and starting on their own level controls.
6.2  Hold back alarms that only follow from another trip, and alarms on equipment that is not supposed to be
running.
7. Interlocks, latching and reset
7.1  These are hard-wired as well as programmed: emergency stop, motor overload, electric heater high limit and
airflow. They work in HAND and in AUTO. All other interlocks are in the PLC and act in AUTO only.
7.2  Latch a trip when someone must look at the equipment before it runs again. Latched trips clear with the reset
pushbutton at the panel after the cause has cleared. There is no remote reset.
7.3  Let a trip clear by itself when the process can safely correct it.
7.4  A motor that fails to start, or trips on overload, latches out until reset.
8. Power failure and restart
8.1  The PLC, HMI and modem stay up on the UPS. On loss of 480 V power, drop all run commands.
8.2  When the power monitor has been healthy for 60 seconds, restart in the normal start order with at least 10
seconds between motor starts. Trips that were latched before the power failure stay latched.

--- page 3 of 3 ---
KEG-CS-410 Rev 3
Page 3
9. Cause and effect matrix
9.1  Causes are rows, effects are columns. One row for each trip, interlock and lost signal. Columns for every
motor, the heater, beacon, horn and dialer. Give setpoint, delay, latch and priority on the row.
9.2  Codes:
Code
Meaning
S
Stop, or hold off
D
Stop after a run-on delay (state the delay in the notes)
R
Run
A
Alarm device on
blank
No direct effect
9.3  Show direct effects only. If a pump stops later because a tank filled, that belongs on the row for the tank
level.
10. Control narrative
10.1  Written for the programmer, in Word. It covers: system overview, operating modes (OFF, AUTO, and HAND
at each starter), start-up order, normal operation of each unit and loop, trips, shut-down order, power failure and
restart, lost signals, totals, and HMI needs.
10.2  For each PID loop state the process variable, setpoint, output, direct or reverse action, output limits,
behavior on start and stop, and starting tuning values or how they are to be found.
10.3  Refer to setpoints by tag and value, and keep the values the same in the narrative and the workbook.
```

## PID\_I-101\_I-102\_RevB.pdf

[Open the file](inputs/PID_I-101_I-102_RevB.pdf) · PDF, 16 KB

```
--- page 1 of 2 ---
KAHILTNA ENVIRONMENTAL GROUP, INC.  -  ANCHORAGE, ALASKA
FORMER POST ROAD BULK FUEL TERMINAL - GROUNDWATER TREATMENT SYSTEM
PIPING & INSTRUMENTATION DIAGRAM - WELLS, EQUALIZATION, FILTRATION
PROJECT NO.
26-0417
DESIGNED / CHECKED
D. ANDREWS / V. RIOS
DATE
2026-08-28
SCALE
NONE
DRAWING
I-101
SHEET / REV
1 OF 2  /  B
REV
DATE
DESCRIPTION
A
2026-07-31
60% REVIEW
B
2026-08-28
ISSUED FOR CONTROLS DESIGN
WL
P
P-101
14 GPM
DET
A
EW-1
AI
LIT
101
M
AI
FIT
101
THROTTLE
1-1/2" GW
WL
P
P-102
18 GPM
DET
A
EW-2
AI
LIT
102
M
AI
FIT
102
THROTTLE
1-1/2" GW
WL
P
P-103
10 GPM
DET
A
EW-3
AI
LIT
103
M
AI
FIT
103
THROTTLE
1-1/2" GW
3" GW
DI
XA
101
HEAT TRACE CONTROLLER
(WELL LINES, NOTE 5)
T-201
EQUALIZATION TANK
8'-0" ID x 8'-0" SIDEWALL
FRP, VENTED
VENT
AI
LIT
201
DI
LSHH
201
OVERFLOW TO
CONTAINMENT SUMP
INV 7'-6"
3"
P-201A
60 GPM @ 65 FT
2 HP
DET
A
P-201B
60 GPM @ 65 FT
2 HP
DET
A
PI
201
LOCAL
BF-201A
BF-201B
AI
PDIT
201
TO AS-301
I-102
BAG FILTERS, ONE ON LINE / ONE STANDBY
MANUAL CHANGEOVER
NOTES
1. SETPOINTS ARE NOT SHOWN ON THIS DRAWING. SEE CONTROLS SETPOINT SCHEDULE (BY CONTROLS GROUP).
2. DESIGN WELL FIELD FLOW 42 GPM (14 + 18 + 10). WELL THROTTLE VALVES ARE MANUAL AND SET AT START-UP.
3. ALL VALVES ARE MANUAL. THERE ARE NO ACTUATED VALVES IN THIS SYSTEM.
4. STARTER AND DRIVE SIGNALS: SEE DETAILS A TO D ON I-102 AND THE EQUIPMENT LIST.
5. HEAT TRACE ON WELL HEADS AND BURIED WELL LINES IS RUN BY ITS OWN CONTROLLER AND FEED. PLC SEES THE STATUS CONTACT ONLY.
6. SHARED DISPLAY, ALARM AND LOGIC FUNCTIONS ARE IN PLC-900 AND ARE NOT SHOWN AS SEPARATE BUBBLES.
LEGEND
LIT
201
FIELD INSTRUMENT
AI
HARD-WIRED SIGNAL TO / FROM PLC-900
DET
A
MOTOR CONTROL DETAIL, I-102
GATE / BALL
GLOBE
CHECK
M
MAGNETIC FLOW METER
ELECTRICAL SIGNAL

--- page 2 of 2 ---
KAHILTNA ENVIRONMENTAL GROUP, INC.  -  ANCHORAGE, ALASKA
FORMER POST ROAD BULK FUEL TERMINAL - GROUNDWATER TREATMENT SYSTEM
PIPING & INSTRUMENTATION DIAGRAM - AIR STRIPPING, OFF-GAS, CARBON, BUILDING
PROJECT NO.
26-0417
DESIGNED / CHECKED
D. ANDREWS / V. RIOS
DATE
2026-08-28
SCALE
NONE
DRAWING
I-102
SHEET / REV
2 OF 2  /  B
REV
DATE
DESCRIPTION
A
2026-07-31
60% REVIEW
B
2026-08-28
ISSUED FOR CONTROLS DESIGN
FROM BAG FILTERS
I-101
2-1/2" GW
AS-301
4-TRAY AIR STRIPPER
SUMP
ROOM
AIR
B-301
600 CFM, 7.5 HP
DET
A
AI
PIT
301
DI
PSLL
301
AI
LIT
301
DI
LSHH
301
8" OFF-GAS
DEMISTER
DI
FSL
401
H-401
6 KW DUCT HEATER, SCR
DET
C
AI
TIT
401
DI
TSHH
401
C-401
VAPOR CARBON
1,000 LB
TO ATMOSPHERE
P-301
75 GPM @ 70 FT
3 HP, VFD
DET
B
AI
PIT
501
C-501A
LIQUID CARBON
1,000 LB
LEAD
C-501B
LIQUID CARBON
1,000 LB
LAG
M
AI
FIT
501
AI
AIT
501
pH
SAMPLE
TO SANITARY SEWER
MH AT POST ROAD
2-1/2" TW
TREATMENT BUILDING AND PANEL PLC-900
AI
AIT
901
COMBUSTIBLE GAS, % LEL
(NEAR FLOOR AT AS-301)
AI
TIT
901
ROOM TEMPERATURE
DI
LSH
901
CONTAINMENT (FLOOR) SUMP LEVEL
EF-901
1,200 CFM, 1/2 HP
DET
D
EXHAUST FAN (NOTE 4)
PANEL DEVICES
HS-900  EMERGENCY STOP (DI)
HS-901  SYSTEM OFF / AUTO (DI)
PB-901  ALARM RESET (DI)
PB-902  HORN SILENCE (DI)
XS-901  UPS ON BATTERY (DI)
JS-901  INCOMING POWER MONITOR (DI)
XL-901  ALARM BEACON (DO)
XH-901  ALARM HORN (DO)
XA-901  DIALER CONTACT (DO)
MOTOR AND HEATER CONTROL DETAILS (SIGNALS AT PLC-900)
DET
A
FULL-VOLTAGE STARTER
P-101/102/103, P-201A/B, B-301
DO  RUN COMMAND
DI  RUNNING
DI  OVERLOAD
DI  HOA IN AUTO
DET
B
VARIABLE FREQUENCY DRIVE
P-301
DO  RUN COMMAND
AO  SPEED REFERENCE
DI  RUNNING
DI  DRIVE FAULT
DI  HOA IN AUTO
DET
C
DUCT HEATER
H-401
DO  HEATER ENABLE
AO  SCR OUTPUT
DI  CONTACTOR CLOSED
(FSL, TSHH SHOWN ABOVE)
DET
D
FAN STARTER
EF-901
DO  RUN COMMAND
DI  RUNNING
DI  HOA IN AUTO
NOTES
1. SETPOINTS ARE NOT SHOWN ON THIS DRAWING. SEE CONTROLS SETPOINT SCHEDULE (BY CONTROLS GROUP).
2. LIT-301 LOW SIDE IS PIPED TO THE STRIPPER AIR PLENUM SO THAT IT READS TRUE LEVEL WITH THE BLOWER RUNNING.
3. FSL-401 AND TSHH-401 ARE ALSO WIRED IN SERIES WITH THE H-401 CONTACTOR COIL.
4. EF-901 IS FED AHEAD OF MASTER CONTROL RELAY MCR-900 AND KEEPS RUNNING THROUGH AN EMERGENCY STOP.
5. UNIT HEATER UH-901 RUNS FROM ITS OWN THERMOSTAT AND IS NOT CONNECTED TO PLC-900.
6. C-501A/B LEAD AND LAG POSITIONS ARE CHANGED BY MANUAL VALVES (NOT ALL SHOWN).
```

## Process\_Design\_Basis\_RevB.docx

[Open the file](inputs/Process_Design_Basis_RevB.docx) · Word document, 40 KB

#### Process Design Basis: Post Road Groundwater Treatment System

| **Item**    | **Detail**                                                |
|-------------|-----------------------------------------------------------|
| Project     | 26-0417, Former Post Road Bulk Fuel Terminal, Anchorage   |
| Revision    | Rev B, 2026-08-28, issued for controls design             |
| Prepared by | Danielle Andrews, P.E., Process Engineering               |
| Reviewed by | Vernon Rios, P.E., Electrical; Selam Mendez, Hydrogeology |
| Drawings    | P&ID I-101 and I-102, Rev B                               |

#### 1. Purpose and process

The system pumps petroleum-contaminated groundwater from three wells, removes the volatile compounds, and discharges the treated water to the sanitary sewer under a discharge authorization. It runs around the clock and is unattended except for one operator visit a week. Planned start-up is the week of January 11, 2027.

Water from EW-1, EW-2 and EW-3 is collected in equalization tank T-201. One of two transfer pumps moves it in batches through a bag filter to air stripper AS-301. P-301 draws treated water from the stripper sump and sends it through two liquid-phase carbon vessels in series to the sewer. Stripper off-gas is reheated and passes through vapor-phase carbon to atmosphere.

#### 2. Flows and water quality

| **Parameter**     | **Influent design**                     | **Discharge limit**         | **How it is checked** |
|-------------------|-----------------------------------------|-----------------------------|-----------------------|
| Flow, well field  | 42 gpm (14 + 18 + 10)                   | 72,000 gal per calendar day | FIT-501 total         |
| Flow, rate        | 60 gpm transfer batch                   | 70 gpm, one-minute average  | FIT-501               |
| pH                | 6.6 to 7.1 (7.4 to 7.8 after stripping) | 6.0 to 9.0                  | AIT-501, continuous   |
| Benzene           | 850 ug/L                                | 50 ug/L                     | Monthly sample        |
| Total BTEX        | 6,200 ug/L                              | 750 ug/L                    | Monthly sample        |
| GRO               | 14 mg/L                                 | Report                      | Monthly sample        |
| Iron, total       | 3.1 mg/L                                | Report                      | Quarterly sample      |
| Water temperature | 38 to 45 degF                           | Below 140 degF              | Weekly, by hand       |

The limits are from sewer discharge authorization DA-26-031. A pH excursion lasting longer than 5 minutes must be reported, so the discharge needs to stop before then. The daily volume counts from midnight to midnight. If the day's limit is reached, discharge stops until the next day.

#### 3. Process requirements by unit

##### 3.1 Wells and equalization tank T-201

- Well pumps are constant speed and cycle on well level. Stop, restart and sensor depths are in the well settings workbook from Selam Mendez.

- T-201 is a flat-bottom vertical tank, 8 ft 0 in inside diameter with an 8 ft 0 in sidewall. The overflow invert is 7 ft 6 in above the tank floor. All levels are measured from the tank floor.

- If treatment stops for any reason, the wells keep pumping until T-201 is full and then hold. They restart without help when there is room again.

- LSHH-201 backs up the level transmitter. Set it so that at least 10 minutes of full well field flow still fits between the float and the overflow.

- Do not run the transfer pumps with less than 1.0 ft in the tank. Below that they draw air.

##### 3.2 Transfer pumps and bag filters

- P-201A and P-201B are one duty and one standby, swapped every cycle. The standby takes over if the duty pump fails.

- The stripper should see no more than two batch starts an hour at any well field flow from zero to 42 gpm. This sets the smallest working band in T-201. Use the 60 gpm pump rate.

- Bags are changed at 12 psid. The bags can rupture above 20 psid, so stop the transfer pumps at 18 psid. A bag change takes about 15 minutes with the transfer pumps off.

##### 3.3 Air stripper AS-301 and blower B-301

- Vendor data for the TLP-4-600 governs air pressure settings, start and stop order, and sump levels.

- The blower runs the whole time the system is in AUTO, including between batches.

- No water goes onto the trays, and none leaves the sump, unless blower air is proven.

- P-301 holds the sump at a steady level by changing speed, so that carbon and the discharge meter see an even flow. Keep P-301 from ever pushing the discharge over 70 gpm.

- When the blower stops, the water on the trays falls into the sump. The high-high float must be low enough to leave room for all of it.

##### 3.4 Off-gas heater H-401 and vapor carbon C-401

- Off-gas leaves the stripper saturated at the water temperature, up to 45 degF. Reheat it so the gas entering C-401 is at 50 percent relative humidity or less.

- Work out the temperature for 50 percent and add 5 degF for control swing. That is the TIT-401 setpoint.

- C-401 loses capacity when warm. Alarm at 100 degF.

- The heater may only be on with blower running and duct airflow proven. Run the blower for 5 minutes after the heater goes off whenever the blower is able and allowed to run.

- Loss of the heater does not stop treatment. The carbon can take damp gas for a few days.

##### 3.5 Liquid carbon C-501A/B and discharge

- Clean pressure drop through both vessels at 60 gpm is about 11 psi. Inlet pressure of 25 psig means the lead vessel needs a backwash or change.

- Stop P-301 at 40 psig at the vessel inlet.

#### 4. Building and safety

- Combustible gas in the building, from the site safety plan: at 10 percent LEL, alarm and start exhaust fan EF-901. At 25 percent LEL, stop all process equipment including the blower and heater, at once and without any run-on, and keep the fan running.

- Containment sump float LSH-901 means a leak or a tank overflow. Stop every pump that moves water. The blower may keep running.

- Building temperature: the unit heater is set at 55 degF. Alarm at 45 degF. At 38 degF stop the wells, transfer pumps, heater and blower, since the blower pulls room air and speeds up freezing.

- Area classification and intrinsically safe barriers are covered in the electrical design (V. Rios).

#### 5. Operation

- The operator must be able to leave the system in AUTO for a week at a time.

- The system comes back by itself after a power failure. It does not come back by itself after a leak, high gas, an emergency stop or a frozen building.

- Flow totals for each well and for the discharge are kept by day and since start-up.

## Tamarack\_TLP-4-600\_Operating\_Data.pdf

[Open the file](inputs/Tamarack_TLP-4-600_Operating_Data.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TLP-4-600-OM  Section 4  Rev F
Page 1
TAMARACK AIR STRIPPING SYSTEMS
Model TLP-4-600 low-profile tray air stripper
Installation and operating data, extract for controls design. Document TLP-4-600-OM, Section 4. Serial no.
TL-26-1187 (KEG P.O. 26-0417-009)
4.1 Ratings
Item
Value
Water flow, per unit
10 to 75 gpm
Air flow
600 cfm (minimum 500 cfm)
Number of trays
4
Water held on each tray in operation
16 gal
Sump, inside plan
36 in x 60 in, vertical walls
Blower
600 cfm at 24 in w.c., 7.5 HP, no more than 4 starts per hour
4.2 Sump levels
TRAYS 1-4
AIR INLET
30 in   air inlet invert
5 in   top of outlet nozzle
0 in   sump floor (datum)
SUMP, 36 in x 60 in inside
30 in
Figure 4-1. Sump elevations. All levels are measured from the sump floor.
Keep at least 1 in of water over the top of the outlet nozzle while the discharge pump runs. With less, plenum air
blows into the pump suction.
Standing water must stay at least 2 in below the air inlet invert at all times, including after the trays have drained.
Water in the air inlet will reach the blower.
The trays are perforated and hold water only while air is flowing. When the blower stops, all the water on the trays
drains to the sump in under a minute.

--- page 2 of 2 ---
TLP-4-600-OM  Section 4  Rev F
Page 2
4.3 Sump air pressure
Condition
Pressure, in w.c.
Action
Blower running, trays dry
9 to 10
Normal before water is admitted
Blower running, 40 to 60 gpm, 5 min after water on
17 to 21
Normal
Below 14 with water on for more than 5 min
Low
Check damper, blower belt, tray seals
Above 26
High
Trays fouled with iron. Clean at next visit
Above 30
High-high
Stop water. Blower is near its limit and air flow
is under 500 cfm
Below 6
Low-low
No useful air flow. Stop water within 10 seconds
Set the low-low pressure switch to open at 6 in w.c. falling. It will close again at about 7.5 in w.c. rising.
4.4 Start and stop order
Start. (1) Make sure the sump is below the high-high float. (2) Start the blower. (3) Wait until the low-low pressure
switch has been closed for 2 minutes. (4) Admit water.
Stop. (1) Stop water. (2) Keep the blower running for at least 10 minutes to strip the water left on the trays. (3)
Pump the sump down while the blower is still running. (4) Stop the blower.
Loss of air. Stop water at once. Water that has drained from the trays after a loss of air is only partly treated.
```

## Well\_Pump\_and\_Sensor\_Settings.xlsx

[Open the file](inputs/Well_Pump_and_Sensor_Settings.xlsx) · Excel workbook, 7 KB

**Sheet: Pump settings**

| EXTRACTION WELL PUMP AND SENSOR SETTINGS |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Project 26-0417   Prepared: S. Mendez, hydrogeologist   2026-08-12 |   |   |   |   |   |   |   |   |   |
| Well | Total depth | Screen interval | Static water level 2026-07-14 | Design rate (gpm) | Expected pumping level at design rate | Lowest allowed pumping level (stop pump) | Recovery level (restart pump) | Level sensor depth | Pump intake depth |
| EW-1 | 55 | 32-52 | 18.4 | 14 | 32.6 | 36 | 31 | 42 | 44 |
| EW-2 | 60 | 36-56 | 19.7 | 18 | 38.4 | 41.5 | 36.5 | 48 | 50 |
| EW-3 | 50 | 28-48 | 17.2 | 10 | 28.9 | 32 | 28 | 37.5 | 39.5 |
| All depths are feet below top of casing (ft btoc). Rates from the July 2026 step tests, next sheet. |   |   |   |   |   |   |   |   |   |
| Stop and restart levels keep the plume captured without drawing the smear zone down further than it was in 2025. |   |   |   |   |   |   |   |   |   |
| Pump maker: keep at least 5 ft of water over the pump intake at all times, and at least 10 minutes between a stop and the next start. |   |   |   |   |   |   |   |   |   |
| Level sensors hang on their own cable and read feet of water above the sensor. |   |   |   |   |   |   |   |   |   |

**Sheet: Step tests**

| STEP TEST SUMMARY |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Project 26-0417   Field: S. Mendez |   |   |   |   |   |   |   |   |
| Well | Date | Step | Rate (gpm) | Duration (min) | Static (ft btoc) | Level at end of step (ft btoc) | Drawdown (ft) | Specific capacity (gpm/ft) |
| EW-1 | 2026-07-14 | 1 | 7 | 60 | 18.4 | 24.9 | 6.5 | 1.08 |
| EW-1 | 2026-07-14 | 2 | 11 | 60 | 18.4 | 29.1 | 10.7 | 1.03 |
| EW-1 | 2026-07-14 | 3 | 14 | 60 | 18.4 | 32.6 | 14.2 | 0.99 |
| EW-2 | 2026-07-15 | 1 | 9 | 60 | 19.7 | 28.4 | 8.7 | 1.03 |
| EW-2 | 2026-07-15 | 2 | 14 | 60 | 19.7 | 33.8 | 14.1 | 0.99 |
| EW-2 | 2026-07-15 | 3 | 18 | 60 | 19.7 | 38.4 | 18.7 | 0.96 |
| EW-3 | 2026-07-16 | 1 | 5 | 60 | 17.2 | 22.8 | 5.6 | 0.89 |
| EW-3 | 2026-07-16 | 2 | 8 | 60 | 17.2 | 26.4 | 9.2 | 0.87 |
| EW-3 | 2026-07-16 | 3 | 10 | 60 | 17.2 | 28.9 | 11.7 | 0.85 |
