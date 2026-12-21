# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_E7\_Body\_Builder\_Guide\_extract.pdf

[Open the file](inputs/Corvane_E7_Body_Builder_Guide_extract.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
CORVANE TRUCK
E7 Body Builder Guide, Edition 2026-03. Extract: sections 2, 4, 6 and 7
BBG-E7-2026-03
Extract page 1
Corvane E7 battery-electric cab-chassis
Model E7-186, wheelbase 186 in (4,724 mm), GVWR class 7. Items marked BB are limits. Exceeding a limit needs written
approval from Corvane Body Builder Support before the vehicle is completed.
2 Weights
ID
Limit for body builders
Value
BB-01
Gross vehicle weight
≤ 14,969 kg (33,000 lb)
BB-02
Front axle load, in any loading condition
≤ 5,443 kg (12,000 lb)
BB-03
Rear axle load, in any loading condition
≤ 9,526 kg (21,000 lb)
Weighed as delivered, with batteries, no operator: front axle 3,400 kg, rear axle 2,950 kg. Positions are measured
rearward from the front axle centreline.
4 Frame
ID
Limit for body builders
Value
BB-04
Holes in frame rails: web only, none in flanges. Distance from hole edge to the inside of
the flange
≥ 50 mm
Frame rails: 864 mm outside width, top of rail 1,020 mm above ground at design load. Do not weld to the rails.
6 Electrical
6.1 Low voltage
The chassis low-voltage system is 12 V nominal (11.5 to 14.5 V). There is no 24 V supply on this model.
ID
Limit for body builders
Value
BB-05
Total continuous load on the body builder 12 V feed, connector X41
≤ 80 A
6.2 High voltage
Item
Data
Traction battery
168 cells in series, 504 to 706 V in normal operation, 614 V nominal
Highest bus voltage, regenerative
braking with load dump
745 V for up to 100 ms
Auxiliary HV port X52
Bidirectional, port fuse 160 A
Pre-charge at X52
Accepts up to 1,000 µF of connected capacitance
Insulation monitor
In the chassis distribution unit, always active. Warning 600 kΩ, trip 353 kΩ (500 Ω/V at 706
V). Chassis without body equipment reads 1,500 kΩ or more. Thresholds are set by
Corvane calibration and cannot be changed by the body builder
ID
Limit for body builders
Value
BB-06
Continuous current at X52, either direction
≤ 125 A
6.3 Key-off behaviour
HV contactors open 10 s after key-off. X41 is switched off 30 s after key-off. The battery master switch on the left rail
isolates X41 at once. A longer hold can be ordered as calibration option K7, "Extended body power". It keeps the HV
contactors closed and X41 live for up to 300 s after key-off on a request from the body controller.
6.4 Data
Corvane powertrain CAN runs at 500 kbit/s. Body builders may not connect nodes to it. Signals for the body are passed
through the vehicle control unit (VCU) gateway to the body CAN at connector X43. Further gateway signals can be
requested from Corvane on form BB-G2. The bit rate at X43 can be set to 250 or 500 kbit/s.

--- page 2 of 2 ---
CORVANE TRUCK
E7 Body Builder Guide, Edition 2026-03. Extract: sections 2, 4, 6 and 7
BBG-E7-2026-03
Extract page 2
6.5 Crash signal
The airbag control unit of the E7 is fitted with a crash output on some build codes. Contact Body Builder Support with the
build code to confirm whether it is present and how it behaves.
7 Cooling
ID
Limit for body builders
Value
BB-07
Reduction in air flow through the chassis low-temperature (LT) radiator from equipment
fitted in front of or behind it
≤ 10 %
The chassis LT loop can supply coolant to body equipment at connector W12: up to 12 kW at 24 L/min, supply
temperature 52 °C at 40 °C ambient.
```

## EF-114\_RevD\_interface\_matrix\_and\_issues\_form.xlsx

[Open the file](inputs/EF-114_RevD_interface_matrix_and_issues_form.xlsx) · Excel workbook, 12 KB

**Sheet: Guide**

| EF-114 Interface compliance matrix and integration issues list |   |
|---|---|
| Islais Sweeper &amp; Body Works, Inc.   Form revision D, 3 March 2026 |   |
| How the form is used |   |
| Step | Rule |
| 1 | Matrix: one row for each numbered requirement in the source documents, in document order. Give the vehicle value as a number with its unit where there is one, and say where it comes from. |
| 2 | Margin is positive when the requirement is met and negative when it is missed. Leave it blank where the requirement is not a number. |
| 3 | Every NC or O row carries an issue number. Rows with the same cause share one issue. |
| 4 | Issues: one row for each issue. State the gap in numbers, the effect on the vehicle, a proposed resolution, and what the resolution does to other interfaces. |
| 5 | An issue stays open until the resolution is released on a drawing, a parts list or a calibration. |
| Status codes, matrix |   |
| Code | Meaning |
| C | Compliant with the present design |
| NC | Not compliant with the present design |
| O | Open. The vehicle value is not known yet |
| N/A | Does not apply to this vehicle |
| Severity, issues list |   |
| Class | Meaning |
| 1 | Safety or regulatory. The vehicle may not be powered or driven until it is closed |
| 2 | Rated output, durability or a supplier warranty is lost |
| 3 | Function or service is impaired, with a workaround |
| 4 | Minor, or a document correction |
| Owners |   |
| Name | Area |
| Marvin Choi | Packaging, structure, body, weights |
| Glenda Hicks | Cooling, air and exhaust paths |
| Julia Watkins | Hydrogen storage, supply and safety |
| Opal Perkins | Electrical, controls, CAN |
| Jacqueline Collins | Corvane chassis liaison and approvals |
| Ann Adams | Purchasing, contact with Stannard and other suppliers |
| Minh Scott | Fuel cell module, interface control |
| Gates, ZR7-FC |   |
| Gate | Date |
| Gate 2, integration review | 23 July 2026 |
| Gate 3, bay fabrication release | 28 August 2026 |
| Gate 4, first power-on | 16 November 2026 |
| Gate 5, release to customer trial | 1 March 2027 |

**Sheet: Matrix**

| Interface compliance matrix |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vehicle: |   |   |   | Document no.: |   |   |   | Revision / date: |   |   |   |   |
| Module: |   |   |   | Prepared by: |   |   |   | Source documents and revisions: |   |   |   |   |
| Line | Source | Req. ID | Interface | Requirement | Limit | Vehicle value | Unit | Where the vehicle value comes from | Margin | Status | Issue no. | Basis / calculation |

**Sheet: Issues**

| Integration issues list |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Vehicle: |   |   |   | Document no.: |   |   |   | Revision / date: |   |   |   |
| Module: |   |   |   | Prepared by: |   |   |   | Source documents and revisions: |   |   |   |
| Issue no. | Title | Req. IDs | Description, with the gap in numbers | Effect on the vehicle | Severity | Proposed resolution | Effect of the resolution on other interfaces | Owner | Support | Needed by (gate) | State |

## FS70-HD\_Installation\_Interface\_Requirements\_RevF.pdf

[Open the file](inputs/FS70-HD_Installation_Interface_Requirements_RevF.pdf) · PDF, 75 KB

```
--- page 1 of 5 ---
STANNARD FUEL CELL SYSTEMS
FS70-HD Installation Interface Requirements   |   7014-ICD-002 Rev F
© 2026 Stannard Fuel Cell Systems Ltd., Burnaby, BC. Issued to integrators under supply agreement.
Page 1
FS70-HD Fuel Cell Module
Installation Interface Requirements for vehicle integrators
Document
Revision
Issued
Applies to
7014-ICD-002
F
14 April 2026
FS70-HD, part no. 7014-100, serial 0220 and later
1 Scope and use
This document sets the conditions the vehicle has to provide at each interface of the FS70-HD module. Each requirement
carries an identifier (for example CLT-01). "Shall" denotes a condition of warranty. "Should" is advice. An installation that
does not meet a "shall" requirement may be put into service only with a written concession from Stannard Applications
Engineering, requested on form AE-12 before the module is first powered.
Values apply at the module connection flange or terminal unless stated. Pressures marked bar(g) are gauge. EOL means
end of life as defined in the supply agreement (20,000 operating hours); BOL means beginning of life.
2 Module data
Item
Value
Note
Rated net electrical output
70 kW continuous
At DC/DC output terminals, BOL to EOL
Minimum net output when running
8 kW
Below this the module goes to standby
Output converter
Boost DC/DC, integrated, non-isolated
450 to 750 V DC output
Envelope (L × W × H)
1,120 × 730 × 620 mm
Figure 1. Includes mounts, excludes mating
connectors
Mass
295 kg dry, 312 kg wet
Centre of gravity within 20 mm of envelope
centre
Maximum hydrogen consumption
1.55 g/s
EOL at rated output, purge included
Cathode air flow at rated output
90 g/s
EOL
Product water at rated output
up to 48 kg/h
Liquid and vapour, leaves with the cathode
exhaust
Heat to high-temperature coolant at rated
output
76 kW BOL, 93 kW EOL
Coolant pump, HT loop
Integrated
160 L/min against the external drop in
CLT-02
Ingress protection
Enclosure IP54, connectors IP67
Connectors mated
SIDE VIEW
1,120
620
DI cartridge / inlet screen access (top)
C1 air in
C5 HV out
C2 hydrogen in
C3/C4 HT coolant
C6 LV/CAN
C7 cathode exhaust
Connection end
END VIEW (connection end)
730
Four mounts, M12
Figure 1. Module envelope and connections. Dimensions in mm. Not to scale for connector detail.

--- page 2 of 5 ---
STANNARD FUEL CELL SYSTEMS
FS70-HD Installation Interface Requirements   |   7014-ICD-002 Rev F
© 2026 Stannard Fuel Cell Systems Ltd., Burnaby, BC. Issued to integrators under supply agreement.
Page 2
3 Mechanical installation (MEC)
Clearances are static values. They are measured from the bay structure to the module envelope as installed, at the
installed angle. Where resilient mounts are fitted, add 15 mm to every clearance in MEC-01 to MEC-04.
ID
Requirement
Limit
MEC-01
Clearance at the ends of the module shall be kept for connector withdrawal, hose
bend radius and cooling air.
≥ 200 mm at the connection end;
≥ 50 mm at the opposite end
MEC-02
Clearance at each long side shall be kept.
≥ 50 mm each side
MEC-03
Clearance above the module shall be kept for withdrawal of the deionising cartridge
and the compressor inlet screen.
≥ 250 mm
MEC-04
Clearance below the module shall be kept for drainage and cooling air.
≥ 40 mm
MEC-05
The four mounting faces shall be coplanar.
≤ 2.0 mm
MEC-06
Vibration at the module feet shall not exceed the limit in any axis.
≤ 1.2 g rms, 5 to 500 Hz
MEC-07
In operation the module shall not be pitched about its transverse axis beyond the
limit. The limit is measured from horizontal and includes the installed angle and the
road grade.
≤ 15.0°, either direction
MEC-08
In operation the module shall not be rolled about its long axis beyond the limit.
≤ 10.0°
MEC-09
The module shall be installed with the connection end low so that the cathode drains
to C7.
1.0° to 3.0°
Resilient mount kit 7014-220 (set of four) is available for installations that exceed MEC-06. With the FS70-HD the kit gives
a vertical natural frequency of 14 Hz and a lateral natural frequency of 11 Hz. The main forcing frequency in the vehicle
should be at least twice the mount frequency.
4 Cathode air supply (AIR)
Element 7014-310 has a restriction at 90 g/s of 0.8 kPa when new and 1.5 kPa at its change point. Its envelope is 420 mm
long by 330 mm diameter.
ID
Requirement
Limit
AIR-01
Total restriction from atmosphere to C1 at rated air flow, with the filter at its change
point, shall not exceed the limit.
≤ 3.0 kPa at 90 g/s
AIR-02
Air temperature at C1 shall not exceed the limit. Above 45 °C the module reduces
output by 2 % of rated output per °C. At 52 °C it shuts down.
≤ 45 °C
AIR-03
The filter shall remove particulate to the stated efficiency, ISO 12103-1 A2 dust.
≥ 99.9 %
AIR-04
The filter shall include a chemical adsorption stage for SO2, H2S, NOx, NH3 and
organic vapours. Loss of cell voltage from airborne contaminants is not covered by
warranty where this stage is missing.
Combined particulate and
adsorption element. Stannard
7014-310 or approved equal
AIR-05
The intake opening shall be placed clear of the ground and of any dust or exhaust
discharge on the vehicle.
≥ 1,500 mm above ground; ≥
1,000 mm from any discharge
AIR-06
Ducts and couplers between the filter and C1 shall be free of silicone and cleaned of
oil and swarf.
EPDM, PA, PP or stainless steel

--- page 3 of 5 ---
STANNARD FUEL CELL SYSTEMS
FS70-HD Installation Interface Requirements   |   7014-ICD-002 Rev F
© 2026 Stannard Fuel Cell Systems Ltd., Burnaby, BC. Issued to integrators under supply agreement.
Page 3
5 Hydrogen supply and safety (HYD)
ID
Requirement
Limit
HYD-01
Supply pressure at C2 shall stay within limits at every flow from zero to maximum.
8.0 to 12.0 bar(g)
HYD-02
The supply shall deliver the maximum flow.
≥ 1.55 g/s
HYD-03
A relief valve shall be fitted between the vehicle regulator and C2. Module proof
pressure at C2 is 20 bar(g).
Set pressure ≤ 16.0 bar(g)
HYD-04
Fuel shall meet SAE J2719 / ISO 14687 Grade D, with a filter upstream of C2.
Filter ≤ 10 µm
HYD-05
Gas temperature at C2 shall stay within limits, including at low tank pressure after
sustained high flow.
−10 to +60 °C
HYD-06
At least one hydrogen detector shall be fitted at the highest point of the space that
contains the module. It shall act on the vehicle hydrogen shut-off valve.
Alarm 1.0 % vol; shut-off 2.0 %
vol
HYD-07
The space that contains the module shall be naturally ventilated at high level and at
low level, each with the stated free area.
≥ 400 cm² high; ≥ 400 cm² low
6 Cathode exhaust and product water (EXH)
ID
Requirement
Limit
EXH-01
Back pressure at C7 at rated output shall not exceed the limit.
≤ 2.0 kPa
EXH-02
The exhaust line shall fall continuously from C7 to the outlet, with no point where
water can collect. The line carries liquid water at every load and drains by gravity
after shutdown.
Fall ≥ 2° along the whole length
EXH-03
The outlet shall be in open air, pointed away from persons, and clear of every air
intake on the vehicle.
≥ 1,000 mm from any air intake
EXH-04
Material shall resist deionised water at 80 °C.
316L stainless steel, PP or
EPDM
7 Cooling (CLT)
ID
Requirement
Limit
CLT-01
The vehicle shall reject the EOL heat load of the high-temperature (HT) loop at rated
output and maximum design ambient temperature, in every operating mode in which
rated output is used. Coolant leaves the module at up to 75 °C at 160 L/min and shall
be returned at 65 °C or below.
93 kW
CLT-02
Pressure drop of the external HT loop at 160 L/min shall not exceed the limit.
≤ 60 kPa
CLT-03
The HT loop shall be filled with low-conductivity 50/50 ethylene glycol coolant and
shall not exchange fluid with any other circuit. The module raises an alarm at 5
µS/cm.
≤ 5 µS/cm; separate circuit
CLT-04
Wetted parts of the HT loop shall be of permitted material. Copper, brass, zinc or
galvanised parts and carbon steel shall not be used.
316L, aluminium 3003/6061,
EPDM, PP, PA
CLT-05
Brazed aluminium heat exchangers in the HT loop shall be supplied with internal flux
residue removed.
Maker's low-ion cleaning option,
with certificate
CLT-06
The header tank minimum level shall be above the highest point of the module.
≥ 150 mm
CLT-07
A low-temperature (LT) loop shall cool the DC/DC converter and the air compressor.
8 kW at ≤ 55 °C supply and ≥ 20
L/min

--- page 4 of 5 ---
STANNARD FUEL CELL SYSTEMS
FS70-HD Installation Interface Requirements   |   7014-ICD-002 Rev F
© 2026 Stannard Fuel Cell Systems Ltd., Burnaby, BC. Issued to integrators under supply agreement.
Page 4
8 High-voltage DC output (HVE)
ID
Requirement
Limit
HVE-01
The bus voltage range of the vehicle in normal operation shall lie within the converter
output range.
450 to 750 V DC
HVE-02
Transient bus voltage at C5 shall not exceed the withstand value.
≤ 800 V, up to 500 ms
HVE-03
Every part of the output circuit (cable, connector, fuse, contactor, distribution port)
shall be rated for the continuous current of the module at rated output and lowest
normal bus voltage.
70 kW ÷ minimum bus voltage
HVE-04
The vehicle pre-charge circuit shall accept the input capacitance of the module.
900 µF
HVE-05
One insulation monitor only shall be active on the bus. Its trip threshold shall be set
so that the module does not cause a trip in normal service. With coolant at the 5
µS/cm alarm point the insulation resistance of the module can fall to 400 kΩ.
Trip threshold ≤ 250 kΩ
9 Low-voltage supply and hard-wired signals (LVC)
Repeated loss of the supply during the stop sequence leaves water in the stack and causes permanent loss of
performance. The module counts interrupted stops. More than 25 in one year ends the stack warranty.
ID
Requirement
Limit
LVC-01
The vehicle shall provide a 24 V nominal supply at C6.
18 to 32 V; 35 A continuous; 60
A for 10 s at start
LVC-02
The low-voltage supply shall stay on after a stop request while the module dries the
stack and closes its valves.
≥ 120 s; ≥ 240 s when ambient is
below 5 °C
LVC-03
The high-voltage bus shall stay connected for the same period. The module draws up
to 3 kW from the bus for the compressor.
As LVC-02
LVC-04
A hard-wired, normally closed emergency stop loop shall be connected.
Volt-free contact
LVC-05
A hard-wired crash signal shall be connected that closes the hydrogen valves and
opens the module contactors.
Within 100 ms of the event
10 Control communication (COM)
ID
Requirement
Limit
COM-01
The vehicle shall provide a CAN 2.0B bus with 29-bit identifiers at the module bit rate.
The bit rate is fixed.
500 kbit/s
COM-02
The module uses a fixed source address. No other node on the same bus shall use it.
Address 0xA5
COM-03
All messages in Table 10-1 shall be present on the bus to which the module is
connected.
Seven signals
COM-04
Cycle times shall not exceed Table 10-1. If the heartbeat is older than its limit the
module goes to standby.
Table 10-1
COM-05
The power demand shall not rise faster than the limit.
≤ 7 kW/s
COM-06
The vehicle shall be able to take the minimum net output at all times when the
module is running.
≥ 8 kW

--- page 5 of 5 ---
STANNARD FUEL CELL SYSTEMS
FS70-HD Installation Interface Requirements   |   7014-ICD-002 Rev F
© 2026 Stannard Fuel Cell Systems Ltd., Burnaby, BC. Issued to integrators under supply agreement.
Page 5
Table 10-1. Signals required from the vehicle
Signal
Content
Maximum cycle time
Run request
Start / stop command
100 ms
Power demand
Net power set point, kW
100 ms
Vehicle heartbeat
Rolling counter, 0 to 15
50 ms
Battery charge current limit
Present limit from the battery management system, A
100 ms
HV bus voltage
Measured at the battery, V
100 ms
Hydrogen supply permit
Tank valves open, no leak alarm
200 ms
Ambient temperature
°C
1,000 ms
11 Environment (ENV)
ID
Requirement
Limit
ENV-01
Ambient temperature in operation.
−20 to +45 °C
ENV-02
Air temperature in the space around the module.
≤ 55 °C
ENV-03
The module shall be shielded from direct water jets. High-pressure washing of the
module is not permitted.
No direct spray above 2 bar
ENV-04
Altitude for rated output.
≤ 1,500 m
12 Service access (SVC)
ID
Requirement
Limit
SVC-01
A service opening shall be provided on one long side of the module.
≥ 900 × 550 mm clear
SVC-02
It shall be possible to remove the module without disturbing the high-pressure
hydrogen storage. Removal is by vertical lift or by withdrawal through the side on a
fork adapter.
Vertical: clear space above the
module. Side: opening ≥ 1,180 ×
680 mm
13 Concessions and contact
Requests for concession are answered within 15 working days of receipt of form AE-12 with supporting data. Stannard will
not grant a concession against HYD-03, HYD-06, HYD-07 or LVC-05.
14 Revision record
Rev
Date
Change
D
8 Sep 2025
Table 10-1 heartbeat limit reduced from 100 ms to 50 ms
E
19 Jan 2026
LVC-02 low-temperature stop time added; interrupted stop counter introduced
F
14 Apr 2026
HVE-05 threshold revised; 7014-220 mount kit added
```

## Tamarack\_TX-1010\_radiator\_data\_sheet.pdf

[Open the file](inputs/Tamarack_TX-1010_radiator_data_sheet.pdf) · PDF, 127 KB

```
TAMARACK HEAT TRANSFER CO.
Performance data sheet    TX-1010-4R radiator    Quotation 26-1187    19 May 2026
Item
Data
Customer
Islais Sweeper & Body Works, Inc., San Francisco, CA
Part quoted
TX-1010-4R
Core
1,000 × 1,000 mm face, 4 row, tube and louvred fin, aluminium 3003
Construction
Controlled-atmosphere brazed. Standard product: internal flux residue not removed
Dry mass / coolant volume
41 kg / 9.5 L
Maximum working pressure
2.0 bar(g)
Options
-LI: low-ion internal rinse with certificate of conductivity. Lead time 10 weeks, adds $640 per unit
-6R: 6 row core, 58 kg, depth + 44 mm. Data on request
Specific heat rejection
Heat rejected divided by the difference between coolant temperature entering the radiator and air temperature entering the
core, in kW/K. 50/50 ethylene glycol. Air density 1.10 kg/m³. Clean core.
Core face velocity, m/s
2.0
3.0
4.0
5.0
6.0
Coolant 120 L/min
1.74
2.30
2.77
3.12
3.42
Coolant 160 L/min
1.80
2.42
2.95
3.35
3.70
Coolant 200 L/min
1.84
2.50
3.06
3.50
3.88
Coolant pressure drop through radiator
Coolant flow, L/min
120
160
200
Pressure drop, kPa
16
27
41
Tested to SAE J1994. Values for clean, undamaged fins. Tolerance on heat rejection ± 3 %.
```

## ZR7-FC-1002\_RevB\_FC\_bay\_layout.pdf

[Open the file](inputs/ZR7-FC-1002_RevB_FC_bay_layout.pdf) · PDF, 47 KB

```
VIEW A   LEFT SIDE ELEVATION, VEHICLE (scale 1:33)
Sweeper body, hopper and blower (ref.)
FC BAY
Cab
Water
tank (ref.)
Chassis LT radiator (front)
FC HT radiator TX-1010 (behind)
Hydrogen storage rack, 4 × Type III cylinders, 350 bar
Wheelbase 4,724
900
1,440
x = 0
VIEW B   SECTION ON BAY CENTRELINE, FROM LEFT (scale 1:13)
Underside of hydrogen storage rack
FS70-HD
module, 2.0° installed angle
connection end (rear) low
C1 air
C5 HV
C2 H2
C3/C4
C6
C7
70
1,141 overall, tilted
229
1,440 inside
885 inside
185 min
40 min
660 overall
80
Floor: open grating between rails, free area 2,900 cm². z = 1,020
Louvre 600 × 150,
55 % free area. Top edge
40 below bay roof
VIEW C   SECTION, LOOKING FORWARD (1:17)
FS70-HD
70
70
730
870 inside
Service door, left
side: 980 × 600 clear
Sill z = 1,080
LEFT
RIGHT
VIEW D   EXHAUST AND AIR INTAKE ROUTING, FROM LEFT (scale 1:14)
FC bay (rear)
Top of rail z = 1,020
Bottom of rail z = 760
C7
z = 780
z = 960, over water tank crossmember
z = 840
Water tank
crossmember
Outlet, x = 3,900, z = 450, right side, down and rearward
80 mm tube
Cathode air intake, left side
Blower air discharge, left side
900 clear
Opening centre x = 2,420, z = 1,250
NOTES
1. All dimensions in mm. x is measured rearward from the front axle, z from the ground at design load.
2. Module shown as envelope per 7014-ICD-002 Rev F, tilted 2.0°, rear end low. Gaps are the smallest values to the tilted envelope.
3. Module on four solid mounts, M12. Mounting plane coplanar within 1.5.
4. Bay subframe bolted to rail webs, 8 × M16. Nearest hole edge is 62 from the inside of the flange. No holes in flanges.
5. HT loop header tank on cab back, right side. Minimum level z = 1,895.
6. The bay roof is a fixed panel. The hydrogen rack stands on its own feet outside the bay walls.
ISLAIS SWEEPER & BODY WORKS, INC.   San Francisco, CA
FUEL CELL BAY LAYOUT, ZR-7 FC
Drawing no.
ZR7-FC-1002   Sheet 1 of 1
Revision
B   6 July 2026
Drawn
M. Choi
Status
Concept, for Gate 2 review
REV
DATE
CHANGE
A
11 May 2026
First issue
B
6 Jul 2026
Bay 40 longer, exhaust rerouted
```

## ZR7-FC-DS-01\_RevC\_vehicle\_interface\_data.xlsx

[Open the file](inputs/ZR7-FC-DS-01_RevC_vehicle_interface_data.xlsx) · Excel workbook, 17 KB

**Sheet: Index**

| ZR-7 FC vehicle interface data sheet |   |   |
|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |
| Tab | Content | Data owner |
| Design conditions | Climate, route and operating modes | Betty Ellis |
| Air and exhaust | Cathode air path, exhaust path | Glenda Hicks |
| Hydrogen | Supply from tank valve to module, detection | Julia Watkins |
| Cooling | HT loop and radiator installation | Glenda Hicks |
| Electrical and controls | HV, 12 V, hard-wired signals, module control | Opal Perkins |
| Weights | Masses and positions for axle loads | Marvin Choi |
| Materials | Parts in the coolant, air and exhaust paths | Marvin Choi |
| Open data | Items not yet known, with due dates | Minh Scott |
| Vehicle: ZR-7 FC vacuum street sweeper on Corvane E7-186 cab-chassis. Fuel cell module: Stannard FS70-HD, one per vehicle. |   |   |
| Geometry is on drawing ZR7-FC-1002 Rev B. Chassis data are in the Corvane body builder guide. Neither is repeated here. |   |   |

**Sheet: Design conditions**

| Design conditions |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Ref | Parameter | Value | Unit | Basis / note |
| D1 | Ambient temperature, maximum | 40 | °C | Set by the Fresno option. San Francisco alone would be 35 °C |
| D2 | Ambient temperature, minimum | -5 | °C | Night shift |
| D3 | Altitude, maximum | 650 | m |   |
| D4 | Road grade, maximum, forward travel up or down | 24.5 | % | Steepest swept block on the launch customer route list. Sweeping is uphill and downhill |
| D5 | Cross slope, maximum | 9 | % | Gutter running, including crown |
| D6 | Mode 1: sweeping | 8 | km/h | Blower and both brooms on. Rated fuel cell output is used |
| D7 | Mode 2: transport to dump site | 50 | km/h | Blower off. Rated fuel cell output is used |
| D8 | Hours per shift | 9.5 | h | One shift, night. Vehicle keyed off and left outdoors between shifts |

**Sheet: Air and exhaust**

| Cathode air and exhaust |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Ref | Parameter | Value | Unit | Basis / note |
| A1 | Pre-cleaner and rain cap, restriction at 90 g/s | 0.5 | kPa | Maker data, PC-210 |
| A2 | Filter element FE-8844, restriction at 90 g/s, new | 0.9 | kPa | Dry paper element, carried over from the diesel ZR-7 |
| A3 | Filter element FE-8844, restriction at 90 g/s, change point | 1.9 | kPa | Service indicator set to this value |
| A4 | Filter element FE-8844, efficiency on ISO 12103-1 A2 dust | 99.95 | % | Particulate only |
| A5 | Ducts, filter to module flange C1, restriction at 90 g/s | 0.85 | kPa | Calculated, 102 mm bore, three bends |
| A6 | Space for the filter housing |   |   | 450 mm long by 380 mm diameter, behind the cab, left side |
| A7 | Air temperature rise, ambient to module flange C1 |   |   | See layout walk notes, 8 July |
| X1 | Exhaust back pressure at C7, rated output | 1.4 | kPa | Calculated for the Rev B route, 80 mm tube, dry wall |

**Sheet: Hydrogen**

| Hydrogen supply |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Ref | Parameter | Value | Unit | Basis / note |
| H1 | Regulator outlet pressure | 10 | bar(g) | Tolerance ± 1.0 over flow range and tank pressure |
| H2 | Line loss, regulator to C2, at 1.55 g/s | 0.6 | bar | Includes filter at change point |
| H3 | Regulator flow capacity at 20 bar(g) tank pressure | 2.2 | g/s |   |
| H4 | Relief valve between regulator and C2, set pressure | 18 | bar(g) | RV-3, piped to the vent mast. Same part as on the 2024 CNG bodies |
| H5 | Filter upstream of C2, rating | 5 | µm | Coalescing, stainless housing |
| H6 | Fuel quality | Grade D |   | SAE J2719. Station certificate held for both fuelling sites |
| H7 | Hydrogen detectors | 2 | off | HD-1 at the top of the storage rack, HD-2 in the cab roof. Alarm 1.0 %, shut-off 2.0 %, both close the tank valves |
| H8 | Gas temperature at C2, low tank pressure, sustained 1.55 g/s | not known | °C | See Open data |
| H9 | Tank valve and line shut-off | Normally closed |   | Close on loss of the hydrogen supply permit |

**Sheet: Cooling**

| HT loop, installed |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Ref | Parameter | Value | Unit | Basis / note |
| C1 | Radiator | TX-1010-4R |   | One off, as quoted 26-1187. Behind the chassis LT radiator, drawn air |
| C2 | Coolant flow | 160 | L/min | Module pump |
| C3 | Face velocity at the HT core, mode 1, sweeping | 4 | m/s | Fans at 100 %, no useful ram air |
| C4 | Face velocity at the HT core, mode 2, 50 km/h | 5 | m/s | Fans at 100 % plus ram air |
| C5 | Air temperature rise through the chassis LT radiator | 5 | K | Both modes. Includes the 8 kW from the module LT loop |
| C6 | Air recirculation at the front face | 3 | K | Both modes. From the battery-electric ZR-7 |
| C7 | Pressure drop, hoses and fittings at 160 L/min | 18 | kPa |   |
| C8 | Pressure drop, three-way valve at 160 L/min | 8 | kPa |   |
| C9 | Radiator pressure drop |   |   | See maker data sheet |
| C10 | Cab heating | Teed |   | Cab heater core is teed into the HT loop for free heat. The cab circuit is filled by Corvane with standard OAT coolant, about 3,000 µS/cm |
| C11 | LT loop for the module | W12 |   | Fed from chassis connector W12 |
| C12 | Air temperature in the bay at 40 °C ambient, predicted | 52 | °C | Louvre and open floor as drawn |

**Sheet: Electrical and controls**

| Electrical and controls |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Ref | Parameter | Value | Unit | Basis / note |
| E1 | Module HV output | X52 |   | Connected direct to chassis port X52. No separate distribution box |
| E2 | HV cable, module to X52 | 50 mm² |   | Shielded, rated 190 A at 60 °C. Connectors rated 200 A |
| E3 | Insulation monitoring | Chassis |   | Chassis monitor only. Module monitor switched off |
| E4 | Module low-voltage supply | X41 |   | Wired direct from chassis connector X41 in the present scheme. No converter in the parts list |
| E5 | Other continuous load on X41 | 28 | A | Body controller, lights, valves, at 12 V |
| E6 | Key-off | Standard |   | Chassis ordered with standard key-off. Option K7 not ordered |
| E7 | Emergency stop | 3 stations |   | Cab and both rear corners. Hard-wired, normally closed, one spare volt-free contact on each |
| E8 | Crash signal | not known |   | See Open data |
| E9 | Body CAN bit rate, X43 | 250 | kbit/s | Set at chassis build. All body nodes are on this bus. Module connects here |
| E10 | Body CAN nodes able to run at 500 kbit/s | All but two |   | Broom joystick and water pump driver are 250 kbit/s only |
| E11 | Power demand slew rate, rising | 5 | kW/s | Body controller setting |
| E12 | Lowest electrical load while the module is running | 11 | kW | Pumps, fans, controls, cab |
| CAN messages are in ZR7-FC\_CAN\_message\_list.csv, 2 July 2026. |   |   |   |   |

**Sheet: Weights**

| Masses and positions |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Item | Mass, kg | x, mm from front axle | Present when | Basis |
| Corvane E7-186 cab-chassis with batteries | 6350 | 2195 | Always | Weighed by Corvane |
| Sweeper body, hopper, blower, brooms, water tank dry | 3150 | 3650 | Always | Weighed, battery-electric ZR-7 |
| Fuel cell module, wet | 312 | 1540 | Always | 7014-ICD-002 |
| HT radiator, fans, coolant, hoses | 145 | -700 | Always | CAD |
| Hydrogen storage rack, cylinders, gas | 610 | 1620 | Always | Supplier quote and CAD |
| Bay structure, floor, guards | 180 | 1620 | Always | CAD |
| Added HV and 12 V equipment | 95 | 1350 | Always | Estimate |
| Operator | 90 | 100 | Always in service | Standard |
| Spray water, full tank, 220 gal | 833 | 2780 | Start of shift | Full |
| Debris in hopper, design load | 2900 | 4950 | End of run | Hopper rating |
| Check both cases: tank full with hopper empty, and tank full with hopper at design load. Wheelbase 4,724 mm. |   |   |   |   |

**Sheet: Materials**

| Parts in fluid paths |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| Circuit | Part no. | Description | Material | Qty |
| HT coolant | TX-1010-4R | Radiator, 4 row | Aluminium 3003, CAB brazed | 1 |
| HT coolant | HS-3810-E | Hose, 38 mm, formed | EPDM, peroxide cured | 6 |
| HT coolant | VT-3W-038 | Three-way valve, 38 mm | PPS body, EPDM seals | 1 |
| HT coolant | VT-HTR-19 | Heater shut-off valve, 19 mm | Brass | 1 |
| HT coolant | NP-075-G | Pipe nipple, 3/4 in, heater tee | Carbon steel, galvanised | 2 |
| HT coolant | TK-HDR-08 | Header tank, 8 L | PP | 1 |
| HT coolant | TB-038-SS | Hard pipe, 38 mm | 316L stainless steel | 4 m |
| HT coolant | 7014-355 | Deionising cartridge, bypass | PP housing, supplied with module | 1 |
| Cathode air | FE-8844 | Filter element and housing | Paper, PP housing | 1 |
| Cathode air | DT-102-PA | Duct, 102 mm | PA12 | 3 |
| Cathode air | CP-102-E | Coupler, 102 mm | EPDM | 4 |
| Cathode exhaust | TB-080-SS | Exhaust tube, 80 mm | 316L stainless steel | 3 m |
| Cathode exhaust | CP-080-E | Coupler, 80 mm | EPDM | 3 |

**Sheet: Open data**

| Open data |   |   |   |   |
|---|---|---|---|---|
| ZR7-FC-DS-01 Rev C, 10 July 2026 |   |   |   |   |
| No. | Item | Who has it | Expected | Note |
| 1 | Gas temperature at C2 at low tank pressure and sustained high flow | Cylinder supplier, through Julia Watkins | 2026-07-31 | Blow-down calculation ordered 22 June |
| 2 | Crash output on our chassis build code | Corvane Body Builder Support, through Jacqueline Collins | 2026-07-29 | Build code sent 1 July |
| 3 | Loss of air flow through the chassis LT radiator with the HT radiator behind it | Glenda Hicks | 2026-08-05 | Air flow model running. Measured 12 % on the first mule with a thicker core, not valid for TX-1010 |

## ZR7-FC\_CAN\_message\_list.csv

[Open the file](inputs/ZR7-FC_CAN_message_list.csv) · CSV table, 5 KB

| Bus | Bit rate kbit/s | Message | CAN ID (29-bit) | PGN | Source address | Sending node | Cycle ms | Signal | Start bit | Length bit | Factor | Offset | Unit | Passed to Body bus (Y/N) | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Powertrain | 500 | BMS\_PackStatus | 0x18FF10F3 | 0xFF10 | 0xF3 | Battery management | 100 | PackVoltage | 0 | 16 | 0.1 | 0 | V | Y |   |
| Powertrain | 500 | BMS\_PackStatus | 0x18FF10F3 | 0xFF10 | 0xF3 | Battery management | 100 | PackCurrent | 16 | 16 | 0.1 | -1600 | A | Y |   |
| Powertrain | 500 | BMS\_PackStatus | 0x18FF10F3 | 0xFF10 | 0xF3 | Battery management | 100 | PackSOC | 32 | 8 | 0.4 | 0 | % | Y |   |
| Powertrain | 500 | BMS\_Limits | 0x18FF11F3 | 0xFF11 | 0xF3 | Battery management | 100 | ChargeCurrentLimit | 0 | 16 | 0.1 | 0 | A | N |   |
| Powertrain | 500 | BMS\_Limits | 0x18FF11F3 | 0xFF11 | 0xF3 | Battery management | 100 | DischargeCurrentLimit | 16 | 16 | 0.1 | 0 | A | N |   |
| Powertrain | 500 | BMS\_Temps | 0x18FF12F3 | 0xFF12 | 0xF3 | Battery management | 1000 | CellTempMax | 0 | 8 | 1 | -40 | °C | N |   |
| Powertrain | 500 | BMS\_Temps | 0x18FF12F3 | 0xFF12 | 0xF3 | Battery management | 1000 | CellTempMin | 8 | 8 | 1 | -40 | °C | N |   |
| Powertrain | 500 | BMS\_Insulation | 0x18FF14F3 | 0xFF14 | 0xF3 | Battery management | 1000 | InsulationResistance | 0 | 16 | 1 | 0 | kΩ | Y |   |
| Powertrain | 500 | BMS\_Insulation | 0x18FF14F3 | 0xFF14 | 0xF3 | Battery management | 1000 | InsulationTrip | 16 | 2 | 1 | 0 |   | Y |   |
| Powertrain | 500 | VCU\_Torque | 0x0CFF2027 | 0xFF20 | 0x27 | Vehicle control unit | 10 | TorqueDemand | 0 | 16 | 0.5 | -16000 | Nm | N |   |
| Powertrain | 500 | VCU\_Torque | 0x0CFF2027 | 0xFF20 | 0x27 | Vehicle control unit | 10 | RegenActive | 16 | 2 | 1 | 0 |   | N |   |
| Powertrain | 500 | VCU\_Contactors | 0x18FF2227 | 0xFF22 | 0x27 | Vehicle control unit | 100 | HVContactorState | 0 | 4 | 1 | 0 |   | Y |   |
| Powertrain | 500 | VCU\_Contactors | 0x18FF2227 | 0xFF22 | 0x27 | Vehicle control unit | 100 | KeyState | 4 | 4 | 1 | 0 |   | Y |   |
| Body | 250 | GW\_PackStatus | 0x18FF1027 | 0xFF10 | 0x27 | Vehicle control unit (gateway) | 100 | PackVoltage | 0 | 16 | 0.1 | 0 | V |   | HV bus voltage for module |
| Body | 250 | GW\_PackStatus | 0x18FF1027 | 0xFF10 | 0x27 | Vehicle control unit (gateway) | 100 | PackCurrent | 16 | 16 | 0.1 | -1600 | A |   |   |
| Body | 250 | GW\_PackStatus | 0x18FF1027 | 0xFF10 | 0x27 | Vehicle control unit (gateway) | 100 | PackSOC | 32 | 8 | 0.4 | 0 | % |   |   |
| Body | 250 | GW\_Insulation | 0x18FF1427 | 0xFF14 | 0x27 | Vehicle control unit (gateway) | 1000 | InsulationResistance | 0 | 16 | 1 | 0 | kΩ |   |   |
| Body | 250 | GW\_Insulation | 0x18FF1427 | 0xFF14 | 0x27 | Vehicle control unit (gateway) | 1000 | InsulationTrip | 16 | 2 | 1 | 0 |   |   |   |
| Body | 250 | GW\_Contactors | 0x18FF2227 | 0xFF22 | 0x27 | Vehicle control unit (gateway) | 100 | HVContactorState | 0 | 4 | 1 | 0 |   |   |   |
| Body | 250 | GW\_Contactors | 0x18FF2227 | 0xFF22 | 0x27 | Vehicle control unit (gateway) | 100 | KeyState | 4 | 4 | 1 | 0 |   |   |   |
| Body | 250 | GW\_Vehicle | 0x18FF2427 | 0xFF24 | 0x27 | Vehicle control unit (gateway) | 100 | VehicleSpeed | 0 | 16 | 0.00390625 | 0 | km/h |   |   |
| Body | 250 | GW\_Vehicle | 0x18FF2427 | 0xFF24 | 0x27 | Vehicle control unit (gateway) | 100 | ParkBrake | 16 | 2 | 1 | 0 |   |   |   |
| Body | 250 | GW\_Ambient | 0x18FEF527 | 0xFEF5 | 0x27 | Vehicle control unit (gateway) | 1000 | AmbientAirTemp | 24 | 16 | 0.03125 | -273 | °C |   | Ambient for module |
| Body | 250 | BC\_FCCommand | 0x18FF40A5 | 0xFF40 | 0xA5 | Body controller | 100 | FC\_RunRequest | 0 | 2 | 1 | 0 |   |   | To module, new |
| Body | 250 | BC\_FCCommand | 0x18FF40A5 | 0xFF40 | 0xA5 | Body controller | 100 | FC\_PowerDemand | 8 | 16 | 0.1 | 0 | kW |   | To module, new |
| Body | 250 | BC\_Heartbeat | 0x18FF41A5 | 0xFF41 | 0xA5 | Body controller | 100 | AliveCounter | 0 | 4 | 1 | 0 |   |   | To module and all body nodes |
| Body | 250 | BC\_H2Permit | 0x18FF42A5 | 0xFF42 | 0xA5 | Body controller | 200 | H2\_SupplyPermit | 0 | 2 | 1 | 0 |   |   | To module, new |
| Body | 250 | BC\_H2Permit | 0x18FF42A5 | 0xFF42 | 0xA5 | Body controller | 200 | H2\_LeakAlarm | 2 | 2 | 1 | 0 |   |   |   |
| Body | 250 | BC\_H2Permit | 0x18FF42A5 | 0xFF42 | 0xA5 | Body controller | 200 | H2\_TankPressure | 8 | 16 | 0.1 | 0 | bar |   |   |
| Body | 250 | BC\_Blower | 0x18FF50A5 | 0xFF50 | 0xA5 | Body controller | 100 | BlowerSpeedDemand | 0 | 16 | 0.125 | 0 | rpm |   |   |
| Body | 250 | BC\_Blower | 0x18FF50A5 | 0xFF50 | 0xA5 | Body controller | 100 | BlowerEnable | 16 | 2 | 1 | 0 |   |   |   |
| Body | 250 | BC\_Brooms | 0x18FF51A5 | 0xFF51 | 0xA5 | Body controller | 100 | BroomSpeedLeft | 0 | 8 | 1 | 0 | rpm |   |   |
| Body | 250 | BC\_Brooms | 0x18FF51A5 | 0xFF51 | 0xA5 | Body controller | 100 | BroomSpeedRight | 8 | 8 | 1 | 0 | rpm |   |   |
| Body | 250 | BC\_Brooms | 0x18FF51A5 | 0xFF51 | 0xA5 | Body controller | 100 | BroomDown | 16 | 2 | 1 | 0 |   |   |   |
| Body | 250 | BC\_Hopper | 0x18FF52A5 | 0xFF52 | 0xA5 | Body controller | 500 | HopperRaised | 0 | 2 | 1 | 0 |   |   |   |
| Body | 250 | BC\_Hopper | 0x18FF52A5 | 0xFF52 | 0xA5 | Body controller | 500 | HopperFill | 8 | 8 | 0.4 | 0 | % |   |   |
| Body | 250 | BC\_EStop | 0x0CFF53A5 | 0xFF53 | 0xA5 | Body controller | 50 | EStopStatus | 0 | 4 | 1 | 0 |   |   | Status only. Stop is hard-wired |
| Body | 250 | JS\_Broom | 0x18FF608E | 0xFF60 | 0x8E | Broom joystick | 50 | JoyX | 0 | 8 | 1 | -125 | % |   |   |
| Body | 250 | JS\_Broom | 0x18FF608E | 0xFF60 | 0x8E | Broom joystick | 50 | JoyY | 8 | 8 | 1 | -125 | % |   |   |
| Body | 250 | JS\_Broom | 0x18FF608E | 0xFF60 | 0x8E | Broom joystick | 50 | JoyButtons | 16 | 8 | 1 | 0 |   |   |   |
| Body | 250 | WP\_Status | 0x18FF6291 | 0xFF62 | 0x91 | Water pump driver | 500 | PumpPressure | 0 | 8 | 0.1 | 0 | bar |   |   |
| Body | 250 | WP\_Status | 0x18FF6291 | 0xFF62 | 0x91 | Water pump driver | 500 | WaterLevel | 8 | 8 | 0.4 | 0 | % |   |   |
| Body | 250 | CL\_Display | 0x18FF7017 | 0xFF70 | 0x17 | Body display | 250 | LampStatus | 0 | 16 | 1 | 0 |   |   |   |
| Body | 250 | CL\_Display | 0x18FF7017 | 0xFF70 | 0x17 | Body display | 250 | PageRequest | 16 | 8 | 1 | 0 |   |   |   |

## ZR7-FC\_layout\_walk\_notes\_2026-07-08.docx

[Open the file](inputs/ZR7-FC_layout_walk_notes_2026-07-08.docx) · Word document, 38 KB

#### ZR-7 FC layout walk, 8 July 2026

Held on the mule vehicle, Bay 3. The mule is the battery-electric ZR-7 with the bay subframe fitted and a ballasted mock-up of the FS70-HD, 312 kg, on solid mounts.

Present: Marvin Choi (notes), Minh Scott, Glenda Hicks, Opal Perkins, Julia Watkins

##### 1. Vibration at the module feet

Accelerometers at all four feet, 5 to 500 Hz. Highest foot shown. Vehicle sweeping on the Pier 80 test strip, blower at its working speed of 2,400 rpm.

| Axis            | g rms, blower on | g rms, blower off |
|-----------------|------------------|-------------------|
| x, fore and aft | 0.7              | 0.5               |
| y, lateral      | 0.8              | 0.6               |
| z, vertical     | 1.6              | 0.7               |

The z spectrum has one clear peak at 40 Hz, which is blower shaft speed. The blower sits on the same subframe.

##### 2. Air temperature at the intake

Thermocouple in the cathode duct at the module flange, fans at 100 %, blower on, vehicle at sweeping speed for 40 minutes. Ambient 19 °C, duct 27 °C. Rise 8 K. Glenda expects the same rise on a hot day. The warm air is radiator discharge that runs back along the left side below the cab floor. A second probe taped to the cab roof, left rear corner, read 20 °C.

##### 3. Dust

The blower discharge points at the intake when the hopper filter bags are worn. There was visible dust on the pre-cleaner after one shift. Filter FE-8844 is the diesel part. It has no carbon stage.

##### 4. Washing

Operators wash the vehicle at the end of each shift with a 1,500 psi lance, and they wash upward through the open floor of the bay to clear leaves from the rails. Marvin does not think that habit can be stopped. A wash shield or a closed floor would need drain holes and has to leave the low-level vent area.

##### 5. Shutdown

The yard rule is that drivers turn off the battery master switch as soon as they park. Opal noted that the fuel cell will still be drying itself at that moment. The same switch feeds connector X41.

##### 6. Getting the module out

Tried with the mock-up. The service door takes a person and a filter but not the module, which is 1,120 mm long. Going up means lifting the hydrogen rack off first. Julia does not want the high-pressure side opened for a module change. Making the left side panel removable over its full length looks possible to Marvin: the left wall carries no load from the rack.

##### 7. Exhaust

The Rev B route goes over the water tank crossmember. Below the crossmember there is 180 mm to the kerb strike line, so going under is not attractive. Marvin has room for a straight fall along the outside of the right rail if the battery cable tray moves 60 mm.

##### Actions

| No. | Action                                      | Who                | Date        |
|-----|---------------------------------------------|--------------------|-------------|
| 1   | Send vibration files to Stannard            | Minh Scott         | Done 9 July |
| 2   | Space claim for a wash shield under the bay | Marvin Choi        | 17 July     |
| 3   | Ask for cost of chassis option K7           | Jacqueline Collins | 17 July     |
