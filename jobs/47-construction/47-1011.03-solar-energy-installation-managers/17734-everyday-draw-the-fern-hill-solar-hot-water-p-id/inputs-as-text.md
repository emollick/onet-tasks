# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Design\_Basis\_Rev1.pdf

[Open the file](inputs/26-0417_Design_Basis_Rev1.pdf) · PDF, 90 KB

```
--- page 1 of 3 ---
Kenduskeag Energy  |  Renewable Systems Division  |  Job 26-0417
Design Basis: Solar Domestic Hot Water
Job
26-0417 Fern Hill Terrace Solar DHW
Site
Fern Hill Terrace Apartments, 41 Fern Hill Lane, Bangor, ME 04401. 62 units, senior housing, 
three stories plus basement
Owner
Fern Hill Housing Associates (Charlotte Payne, facilities)
Owner's engineer
Tidewater Hall Engineers (Gregory Alexander, P.E.)
Prepared by
Miguel Choi, design engineer
1. What the system does
Roof collectors preheat domestic water for the two existing gas water heaters, WH-1 and WH-2, which stay in 
service and finish the heating. A closed propylene glycol loop carries heat to a double-wall plate exchanger in 
the basement boiler room. Potable water is pumped between the exchanger and two storage tanks. Cold 
water passes through the tanks on its way to the heaters. Nothing in this job changes the heaters themselves 
or the building distribution.
2. Sizing
Item
Value
Basis
Hot water use
1,550 gal/day at 120°F
Owner meter, Feb to Aug 2026
Collector area
640 ft² gross
16 flat plates, 4 ft x 10 ft
Array arrangement
4 banks of 4 in parallel: SC-1 to SC-4
SC-1 is nearest the pipe chase, SC-4 farthest
Glycol flow
19.2 gpm total
1.2 gpm per collector
Storage
1,000 gal
Two 500 gal tanks, 1.56 gal/ft²
Potable flow at exchanger
18 gpm total
Shared equally by T-1 and T-2
Exchanger duty
150 MBH
Peak, about 16°F change each side
3. Glycol loop

Fluid: 50% propylene glycol by volume, inhibited, premixed. Use specific gravity 1.04. Not connected to the 
building water supply. Charged from a portable cart through a fill and purge station in the boiler room.

Banks are piped reverse return: SC-1 is first on the supply header and first on the return header. No 
balancing valves on the roof.

Each bank must be able to be isolated, drained and vented with the other three running. Any part of the 
array that can be valved off keeps its own pressure relief.

Roof vents are manual, with a shutoff under each. The only automatic vent is in the boiler room on the air 
separator, AS-101, in the hot line ahead of the exchanger.

P-1 sits in the cool line leaving the exchanger. Expansion tank XT-101 and the loop relief valve connect on 
the suction side of P-1, with no shutoff between the loop and either one.

The loop must not thermosiphon at night.

Strainer ST-101 protects the glycol side of the exchanger. BL-101 is used at startup to set and read total 
flow.
Design Basis Rev 1, 30 Sep 2026, M. Choi

--- page 2 of 3 ---
Kenduskeag Energy  |  Renewable Systems Division  |  Job 26-0417

Boiler room relief discharges to the glycol collection drum, not to the floor drain. Roof relief valves 
discharge 6 in. above the membrane.

Cold fill pressure at the boiler room gauge = static head of glycol from the gauge to the top of the 
collectors + 25 psi, rounded up to the next whole psi. Expansion tank precharge = fill pressure less 3 psi. 
The height comes from the site walk. Static head (psi) = height (ft) x 0.433 x specific gravity.
4. Potable storage loop

P-2 draws from the lower ports of both tanks, through the exchanger, and back to the mid-height ports. 
Counterflow to the glycol. P-2 is ahead of the exchanger.

T-1 and T-2 are in parallel, reverse return, both for the exchanger loop and for the domestic water passing 
through. Either tank can be taken out of service and drained with the other running.

Each tank has its own T&P relief, 150 psi / 210°F, piped full size to the floor drain.

New potable expansion tank XT-201 on the cold feed to the tanks. It stays connected to whichever tanks 
are in service.

ST-201 protects the potable side of the exchanger.
5. Connection to the existing domestic system

Three-valve bypass at the cold feed, so the building runs on the existing heaters alone while the solar side 
is shut down.

Water in the tanks can reach 160°F. New master mixing valve MV-301 (ASSE 1017) goes in the hot header 
after the heaters. The heaters are reset from 120°F to 140°F and MV-301 delivers 120°F.

Cold water for MV-301 is taken ahead of the solar tanks.

Recirculation return goes to both the heater inlet and the cold port of MV-301, with a balancing valve, BL-
301, in the branch to MV-301. Recirculated water must not get back into the storage tanks, in normal 
running or on bypass. Cold, preheated and recirculated water must not cross between these lines in the 
wrong direction.

Existing expansion tank ET-1 stays where it is to protect the heaters.
6. Pipe sizing
Type L copper throughout. In the glycol and exchanger loops, size each segment from the flow it carries:
Segment flow, gpm
Size
up to 5
1"
over 5 to 15
1-1/4"
over 15 to 25
1-1/2"
over 25 to 45
2"
Domestic water through the tanks, bypass, hot header and all three ports of MV-301: 2", to match existing. 
Recirculation branches: 1", to match existing. Reduce at equipment connections as needed. Insulation: 1-1/2" 
elastomeric with aluminum jacket on the roof, 1-1/2" fiberglass indoors.
Design Basis Rev 1, 30 Sep 2026, M. Choi

--- page 3 of 3 ---
Kenduskeag Energy  |  Renewable Systems Division  |  Job 26-0417
7. Controls
One solar control panel, SCP-1, in the boiler room. Points and tag numbers are on the Control Points tab of the 
equipment workbook.
No.
Condition
Action
1
TE-101 is 14°F or more above TE-201
Start P-1
2
TE-101 is 4°F or less above TE-201
Stop P-1 and P-2
3
P-1 running and TE-102 is 5°F or more above TE-201
Start P-2
4
P-1 running and TE-102 below 40°F
Run P-2, to keep the potable side of HX-1 from 
freezing
5
TE-202 reaches 160°F
Stop P-1 and P-2. Release at 155°F
6
TE-101 above 230°F
Hold P-1 off. Release below 220°F
7
PT-101 below 30 psi
Alarm UA-101, low glycol pressure. Stop P-1
8
TE-301 above 130°F for 2 minutes
Alarm UA-101, tempered water high
8. Relief settings
Location
Setting
Note
Glycol relief, each bank and boiler room
125 psi
All glycol components rated 150 psi or 
more
T-1 and T-2 T&P
150 psi / 210°F
Tank working pressure 150 psi
City pressure at the boiler room
62 psi static
Reading from owner, July 2026
Revision history
Rev
Date
Change
0
21 Aug 2026
First issue
1
30 Sep 2026
Roof heat-dump radiator HD-1 removed, summer load does not need it. Tanks changed 
from one 1,000 gal to two 500 gal to fit the basement areaway door. Low glycol pressure 
alarm added
Design Basis Rev 1, 30 Sep 2026, M. Choi
```

## 26-0417\_Equipment\_Schedule\_Rev1.xlsx

[Open the file](inputs/26-0417_Equipment_Schedule_Rev1.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment**

| EQUIPMENT SCHEDULE |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Job 26-0417 Fern Hill Terrace Solar DHW. Rev 1, 30 Sep 2026, MC |   |   |   |   |   |   |   |   |   |
| Item | Tag | Qty | Description | Make / model | Data | Connections | Submittal | Status | Remarks |
| 1 | SC-1 to SC-4 | 16 | Flat plate collector, 4 x 10, selective surface | Northlight NL-410S | 40 ft² gross, 1.3 gal, 160 psi max, stagnation 365°F | 1" headers, four corners | SUB-001 | Approved | 4 per bank, internal headers coupled with unions |
| 2 | HX-1 | 1 | Plate heat exchanger, double wall, vented | Tarrin DW-60 | 150 MBH, 300 psi | 1-1/4" x 4 | SUB-002 | Approved | Stainless, potable rated |
| 3 | P-1 | 1 | Glycol pump, ECM | Halvorsen EC 40-32 | 19.2 gpm at 28 ft, 1/2 hp, 120/1/60 | 1-1/2" flanged | SUB-003 | Approved | Cast iron, 230°F continuous |
| 4 | P-2 | 1 | Potable pump, ECM, stainless | Halvorsen ECS 32-20 | 18 gpm at 14 ft, 1/6 hp, 120/1/60 | 1-1/4" flanged | SUB-003 | Approved | Isolation flanges by shop |
| 5 | T-1, T-2 | 2 | Storage tank, glass lined, vertical | Brandt &amp; Lowe SV-500 | 500 gal each, 150 psi, 180°F max, 48" dia. x 80" high | See Tank Ports tab | SUB-004 | Approved | Field insulated and jacketed |
| 6 | XT-101 | 1 | Expansion tank, solar rated, diaphragm | Corwell SX-80 | 80 gal, 150 psi | 1" | SUB-005 | Approved | Set precharge before filling |
| 7 | XT-201 | 1 | Expansion tank, potable, diaphragm | Corwell PX-60 | 60 gal, 150 psi | 1-1/4" | SUB-005 | Approved | Precharge 62 psi |
| 8 | AS-101 | 1 | Air separator with automatic vent | Corwell AV-150 | 150 psi, 270°F | 1-1/2" | SUB-006 | Approved | Vent has its own shutoff |
| 9 | MV-301 | 1 | Master mixing valve, ASSE 1017 | Redmond TM-200 | 2 to 60 gpm, set 120°F | 2" hot, cold, mixed | SUB-007 | Approved | No built-in checks or strainers |
| 10 | BL-101 | 1 | Balancing valve with flow gauge, glycol | Corwell FS-150 | 8 to 30 gpm, set 19.2 | 1-1/2" | SUB-006 | Approved |   |
| 11 | BL-301 | 1 | Balancing valve with flow gauge, potable | Corwell FS-100P | 1 to 10 gpm, set at startup | 1" | SUB-007 | Approved | Lead free |
| 12 | ST-101 | 1 | Y-strainer, bronze, 20 mesh | Corwell Y-150 | Blowdown valve and cap | 1-1/2" | SUB-006 | Approved |   |
| 13 | ST-201 | 1 | Y-strainer, lead free, 20 mesh | Corwell Y-150LF | Blowdown valve and cap | 1-1/2" | SUB-006 | Approved |   |
| 14 | RV, number on P&amp;ID | 5 | Relief valve, glycol | Corwell R-125S | 125 psi, 350°F solar rated | 3/4" x 3/4" | SUB-008 | Approved |   |
| 15 | RV, number on P&amp;ID | 2 | T&amp;P relief valve | Corwell TP-150 | 150 psi / 210°F | 1" x 1" | SUB-008 | Approved | One for each tank |
| 16 | SCP-1 | 1 | Solar control panel | Lumeris DX-8 | 6 analog in, 4 relay out, Modbus |   | SUB-009 | Approved | See Control Points tab |
| 17 | EM-201 | 1 | Energy meter, inline, with FE and matched TE pair | Lumeris EM-150 | 1-1/2" ultrasonic flow element, potable | 1-1/2" | SUB-009 | Approved | FE in the cooler line, 10 diameters straight ahead of it |
| 18 | HD-1 | 0 | Roof heat-dump radiator |   |   |   |   | DELETED Rev 1 | Not used |
| 19 | (number on P&amp;ID) | per P&amp;ID | Ball, check and drain valves, manual vents | Shop stock | 150 psi or better. Glycol valves 250°F, potable valves lead free. Checks spring type | Line size. Drains 3/4" |   | Hold | S. Lewis to order from released valve schedule |
| 20 | (number on P&amp;ID) | per P&amp;ID | Thermometers and pressure gauges | Shop stock | TI 30 to 240°F with well. PI 0 to 160 psi with gauge cock | 1/2" well, 1/4" gauge |   | Hold | Same |

**Sheet: Tank Ports**

| TANK PORTS, T-1 AND T-2 (BOTH THE SAME) |   |   |   |
|---|---|---|---|
| Job 26-0417 Fern Hill Terrace Solar DHW. Rev 1, 30 Sep 2026, MC |   |   |   |
| Port | Height above base | Size | Use |
| N1 | 6 in. | 2" | Cold water in |
| N2 | 10 in. | 1-1/4" | To exchanger |
| N3 | 46 in. | 1-1/4" | From exchanger |
| N4 | Top center | 2" | Preheated water out |
| N5 | Top, 6 in. off center | 1" | T&amp;P relief |
| N6 | Bottom | 1-1/4" | Drain |
| N7 | 12 in. | 3/4" | Lower sensor well |
| N8 | 62 in. | 3/4" | Upper sensor well |
| N9 | 40 in. | 3/4" | Spare, plug |

**Sheet: Control Points**

| CONTROL POINTS |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-0417 Fern Hill Terrace Solar DHW. Rev 1, 30 Sep 2026, MC |   |   |   |   |   |
| Tag | Point | Signal | Lands on | Location | Remarks |
| TE-101 | Collector outlet temperature | 10k thermistor, high temp | SCP-1 AI-1 | Outlet header of SC-4, on the collector side of the bank shutoff | Well, 1/2" |
| TE-102 | Glycol entering exchanger | 10k thermistor | SCP-1 AI-2 | Hot glycol line at HX-1 | Well |
| PT-101 | Glycol pressure | 4-20 mA, 0 to 150 psi | SCP-1 AI-3 | At XT-101 connection | Beside the fill gauge |
| TE-201 | Storage bottom temperature | 10k thermistor | SCP-1 AI-4 | T-1 port N7 |   |
| TE-202 | Storage top temperature | 10k thermistor | SCP-1 AI-5 | T-2 port N8 |   |
| TE-301 | Tempered water to building | 10k thermistor | SCP-1 AI-6 | MV-301 outlet | Well, at least 2 ft after the valve |
| P-1 | Glycol pump | Relay, 120 V | SCP-1 RO-1 |   |   |
| P-2 | Potable pump | Relay, 120 V | SCP-1 RO-2 |   |   |
| UA-101 | Common alarm, horn and light | Relay, 24 V | SCP-1 RO-3 | Outside boiler room door |   |
| FE-201 | Potable flow at exchanger | Ultrasonic, pulse | EM-201 | Line from tanks to HX-1 |   |
| TE-203 | Potable entering exchanger | Pt500, matched pair | EM-201 | Line from tanks to HX-1 | Pair with TE-204 |
| TE-204 | Potable leaving exchanger | Pt500, matched pair | EM-201 | Line from HX-1 to tanks | Pair with TE-203 |
| EM-201 | Energy meter | Modbus RTU | SCP-1 COM-1 | Beside SCP-1 | Owner reads Btu total monthly |

## 26-0417\_Site\_Walk\_2026-10-07.docx

[Open the file](inputs/26-0417_Site_Walk_2026-10-07.docx) · Word document, 229 KB

Wed 10/7/2026, 8:30 to 11:15. Me, Josiah Carter, Charlotte Payne for the owner. 38°F, dry.

#### Boiler room (basement)

- Existing domestic hot water piping is on the sketch, last page. All 2" copper except the recirc, which is 1" copper. Valve tags on the sketch are the brass tags hanging there now.

- 62 psi static on the city side, gauge at BFP-1. Pressure stayed put with CP-1 on and off.

- Two gas heaters, WH-1 and WH-2, 100 gal, 199 MBH each, 2017. Both set to 120. Each has its own T&P to the floor. ET-1 checked with a gauge, holding air at 60 psi, fine to leave.

- Recirc pump CP-1 runs all the time, 8 gpm on the nameplate. Dial thermometer on the return read 111. There is a check valve right after the pump, no tag.

- No mixing valve in the building now.

- Charlotte keeps a boiler room log that goes by the existing valve tags.

#### Tie-ins

Blue tape on the pipe with the TP number. In flow order on each line:

| **Point** | **Where**                                                                           | **For**                               |
|-----------|-------------------------------------------------------------------------------------|---------------------------------------|
| TP-3      | 2" cold, 18" after GV-1                                                             | Cold to mixing valve                  |
| TP-1      | 2" cold, 3 ft after TP-3                                                            | Cold feed to solar tanks              |
| TP-2      | 2" cold, 60" after TP-1. The pipe between stays as the bypass                       | Preheated water back from solar tanks |
| TP-4      | 2" hot header, after both heaters and the dial thermometer                          | Hot to mixing valve                   |
| TP-5      | 2" hot header, 6 ft after TP-4, ahead of GV-7. Pipe between TP-4 and TP-5 comes out | Tempered water to building            |
| TP-6      | 1" recirc, after the check, ahead of where it tees into the cold header             | Recirc branch to mixing valve         |

30" of clear straight pipe from TP-2 to the recirc tee if a valve has to go in there. ET-1 and both heaters are after the recirc tee.

#### Chase and roof

- Chase is in the NE corner, 6" x 18" clear, basement to roof. Room for two insulated 1-1/2" lines and a sensor conduit.

- Height from where the glycol gauge will go (4 ft off the boiler room floor) to the top of the collectors: 46 ft. Laser up the chase plus rack height.

- Four racks running east to west. SC-1 is the first one off the chase, SC-4 is the farthest, about 70 ft out.

- Collectors drain to the low inlet corner. Outlet is the high opposite corner.

- EPDM roof, 2019. Roof drain is 4 ft south of SC-2, so that bank's relief discharge should point north.

#### Other

- Floor drain FD-1 is fine for potable water. Charlotte was clear that no glycol goes in it.

- SCP-1 goes on the plywood panel by the door, 120 V circuit 14 is spare.

- Areaway door to the basement is 54" clear.

#### Sketch: existing domestic hot water piping

(picture)

## KEC-ENG-07\_PID\_Standard\_Rev4.pdf

[Open the file](inputs/KEC-ENG-07_PID_Standard_Rev4.pdf) · PDF, 75 KB

```
--- page 1 of 2 ---
Kenduskeag Energy  |  Engineering Standard KEC-ENG-07
Piping and Instrumentation Diagrams
Applies to solar thermal, hydronic and fuel-system P&IDs from all branches. The P&ID is the controlling 
document for what is connected to what, valve takeoff, valve tags, startup and later service.
1. Sheets

ANSI D, 34 x 22, drawn at 1:1 on template KEC-TB-D. Field crews print it at 11 x 17, so no text under 0.12 
in.

Diagrammatic, not to scale. Normal flow left to right where practical. Roof at the top of the sheet, boiler 
room below, separated by a labeled boundary.

First sheet is the diagram. Second sheet carries the valve schedule, instrument schedule, line list, setpoints 
and notes.

Use the template symbol blocks and layers. Delete the symbol library before issue and put a legend of the 
symbols used on the first sheet.

Break lines at crossings. Arrow on every line, and at every branch where direction is not obvious.
2. Equipment and existing items

Equipment tags come from the job equipment schedule. Show the tag and the one or two figures a crew 
needs: gpm and head, gallons, MBH, set pressure.

Existing items to remain are drawn light on layer P-EXIST and keep the tags they have in the field, followed 
by (E). Do not renumber them.

Tie-in points are numbered on the site walk and shown with the TP diamond.
3. Series
Series
System
100
Glycol loop
200
Solar storage and exchanger loop, potable
300
Domestic water connections
4. Line numbers
SIZE-SERVICE-NUMBER, for example 2"-CW-305. A new number wherever size or service changes.
Service
Meaning
Series
GS
Glycol supply, to collectors
100
GR
Glycol return, from collectors
100
PS
Potable, tanks to exchanger
200
PR
Potable, exchanger to tanks
200
PW
Preheated water, tanks to heaters
200
CW
Domestic cold water
300
HW
Domestic hot water, heaters to mixing valve
300
TW
Tempered hot water to building
300
RC
Recirculation return
300
KEC-ENG-07 Rev 4, March 2025. Controlled by K. Kim, document control

--- page 2 of 2 ---
Kenduskeag Energy  |  Engineering Standard KEC-ENG-07
Service
Meaning
Series
D
Drain or relief discharge
As system served
5. Valve and specialty tags
CODE-NUMBER, numbered in flow order within each series. Every new valve gets its own tag; the shop 
engraves one brass tag for each. Where the equipment schedule has already assigned a tag, use it.
Code
Item
Code
Item
BV
Ball valve
AV
Air vent
CK
Check valve
ST
Strainer
RV
Relief valve, or T&P
AS
Air separator
BL
Balancing valve
XT
Expansion tank
DV
Drain, fill or purge valve
MV
Mixing valve
Normal position goes beside the symbol and in the schedule: NO, NC or LO. LO is locked or handle-removed 
open, used for any valve that could cut a heat source off from its expansion tank while it is running.
6. Instruments

ISA-5.1 letters in the bubble: TE temperature element, TI thermometer, PI pressure gauge, PT pressure 
transmitter, FE flow element, UA common alarm. Field bubble plain, panel bubble with a center line.

Control tags come from the job points list. Local gauges are numbered on the P&ID and must not repeat a 
number already used for the same letters.

Dashed signal line from each control point to the panel or meter it lands on. A lettered connector may be 
used for long runs.
7. Schedules on the second sheet
Schedule
Columns
Valves and specialties
Tag, size, type, service, location, normal position, setting, line number
Instruments
Tag, type, range or sensor type, location, signal to, line number
Lines
Line number, size, service, from, to, design flow, insulation
Setpoints and charge
Pump starts and stops, limits, alarms, relief settings, fluid, fill pressure, expansion tank 
precharge
8. Revisions and issue

Letters (A, B, C) while in review, numbers from 0 once released for construction. First review issue is Rev A, 
"Issued for review".

Drawn by: initials. Checked: leave open until someone else has checked it.

File name: job number, sheet number, revision, for example 25-0388_M-601_RevA. A PDF holding all 
sheets may use the first sheet number.
KEC-ENG-07 Rev 4, March 2025. Controlled by K. Kim, document control
```

## KEC-TB-D\_PID\_template.dxf

[Open the file](inputs/KEC-TB-D_PID_template.dxf) · CAD drawing (DXF), 122 KB

```
Drawing with 96 objects on the layers 0, Defpoints, G-BORDER, G-TEXT, G-BNDY, P-GLYC-SUPP, P-GLYC-RETN, P-PREHEAT, P-DOM-COLD, P-DOM-HOT, P-DOM-RECIRC, P-DRAIN, P-EXIST, M-EQPT, P-VALVE, I-INST, I-SIGNAL, G-TAG, G-LEGEND
Text in the drawing:
SYMBOL LIBRARY (blocks; keep outside border)
Ball valve, normally open
V-BALL-NO
Ball valve, normally closed
V-BALL-NC
Gate valve
V-GATE
Check valve (flow left to right)
V-CHECK
Pressure relief, or T&P relief
V-RELIEF
Balancing valve with flow gauge
V-BALANCE
Drain / fill valve, hose end and cap
V-DRAIN
Thermostatic mixing valve
V-MIX
Air vent, manual
AV-MANUAL
Air vent, automatic
AV-AUTO
Y-strainer
STRAINER
Union
UNION
Thermowell
THERMOWELL
Flow direction
FLOW-ARROW
Tie-in point
TIE-IN
Instrument, field mounted
INST-FIELD
Instrument, panel mounted
INST-PANEL
Pump
PUMP
Backflow preventer, RPZ
BFP-RPZ
Air separator
AIR-SEP
Expansion tank
TANK-EXPANSION
Plate heat exchanger
HX-PLATE
Flat plate collector
COLLECTOR
Water heater
WATER-HEATER
Storage tank
TANK-STORAGE
LINE TYPES
GS glycol to collectors
GR glycol from collectors
PS, PR, PW solar heated potable
CW domestic cold
HW, TW domestic hot
RC recirculation
D drains and relief discharge
Existing pipe, valves, equipment to remain
Control and signal wiring
```

## RE\_Fern\_Hill\_design\_basis\_comments.eml

[Open the file](inputs/RE_Fern_Hill_design_basis_comments.eml) · email, 2 KB

```
From: Miguel Choi <mchoi@kenduskeagenergy.com>
To: Logan Espinoza <lespinoza@kenduskeagenergy.com>
Cc: Julie Yazzie <jyazzie@kenduskeagenergy.com>
Date: Fri, 09 Oct 2026 15:47:12 -0400
Subject: FW: Fern Hill Terrace solar - comments on design basis Rev 1

Logan,

Gregory's comments below. I'm fine with all six and told him so. They go on
the P&ID; no need for a Rev 2 of the design basis.

Miguel

-----Original Message-----
From: Gregory Alexander <galexander@tidewaterhall.com>
To: Miguel Choi <mchoi@kenduskeagenergy.com>
Cc: Charlotte Payne <cpayne@fernhillhousing.org>
Subject: Fern Hill Terrace solar - comments on design basis Rev 1
Date: Thu, 8 Oct 2026 11:20:33 -0400

Miguel,

I have read Rev 1 with Charlotte. No objection to the concept. Please pick
these up on the P&ID:

1. Show the normal position of every valve, and state in a note which valves
   to open and close to put the building on bypass, by tag. Charlotte will
   frame a copy for the boiler room and the night staff need to be able to
   follow it.
2. Thermometers at all four connections of the heat exchanger, and one on the
   tempered water leaving the mixing valve.
3. Pressure gauge on each side of both new pumps, and one at the glycol fill
   station. Mark the cold fill pressure next to that one.
4. Energy meter on the potable side of the exchanger, so nobody has to correct
   for glycol.
5. A shutoff on each side of both pumps, and on all four connections of the
   exchanger, so they can be pulled without draining the loops.
6. Existing valves keep their tags. The boiler room log uses them.

I can turn the review around in a week from when I get the sheets.

Regards,
Gregory Alexander, P.E.
Tidewater Hall Engineers
Bangor, Maine
```
