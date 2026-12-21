# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-118\_Design\_Basis\_RevB.pdf

[Open the file](inputs/26-118_Design_Basis_RevB.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
PBIE Job 26-118  |  Electrical Design Basis Rev B  |  October 6, 2026
Page 1
PLATTE BEND IRRIGATION & ELECTRIC, INC.
Electrical Design Basis, Job 26-118
Loup Fork Seed Company, Conditioning Plant, rooftop PV system. Revision B, October 6, 2026. Prepared by Hiroshi
Salazar, Project Engineer. Design review held October 5; review comments are incorporated.
1. Project data
Site
7115 W. Sand Draw Road, Grand Island, NE 68803 (rural Hall County)
Customer contact
Arthur Andrews, Plant Manager
Utility
Middle Platte Public Power District, application DG-2026-0037
Code
2023 NEC (NFPA 70); IEEE 1547-2018 for interconnection
System rating
176.32 kW DC STC / 136 kW AC, behind the customer meter, no storage
Design temperatures
Lowest expected ambient -26 °C; high ambient 35 °C for conductor correction
2. Array and inverter arrangement
All strings are 16 modules in series. String positions and IDs are on E-101 Rev B.
Tag
Model
Strings on MPPT A / B / C
/ D
Strings
Modules
kW DC
kW AC
DC home run
INV-1
Corvane CTX-50K-480
2 / 2 / 2 / 1
7
112
64.96
50
DC-1 via JB-1
INV-2
Corvane CTX-50K-480
2 / 2 / 2 / 1
7
112
64.96
50
DC-2 via JB-2
INV-3
Corvane CTX-36K-480
2 / 2 / 1
5
80
46.40
36
DC-3 via JB-3
Total
19
304
176.32
136
Strings land directly on the inverter DC inputs. There are no DC combiners and no string fuses: no MPPT has more
than two strings in parallel. Each inverter has one home-run conduit carrying all of its strings. The junction boxes are
pull-through boxes without splices.
3. Equipment list
Tag
Item
Qty
Description
-
PV module
304
Halvorsen Solar HS-580-M72, 580 W, monofacial
RSD
Rapid shutdown device
304
Halvorsen HRS-1, module level, one per module, listed PVRSS with the
CTX inverters. Transmitter is built into each inverter; loss of AC starts
shutdown.
INV-1, -2, -3
Inverters
3
Per section 2. Wall mounted, exterior east wall. Integral DC switch, DC
arc-fault and surge protection.
PVP-1
PV AC panelboard
1
480Y/277 V, 3 ph, 4 W, 250 A copper bus, main circuit breaker, 18
circuits, bolt-on breakers, 22 kAIC, NEMA 3R, 100% neutral. Exterior east
wall beside the inverters, all inverters within sight.
GW-1
Monitoring gateway
1
277 V, 0.5 A, in its own NEMA 4X box beside PVP-1, 20 A 1-pole breaker
M-2
PV production meter
1
Socket by PBIE, meter by District. See the District letter.
PV-DISC
PV system disconnect
1
Heavy-duty safety switch, non-fused, 600 V, 3-pole with solid neutral,
NEMA 3R, visible blades, lockable open. Exterior north wall.
MDP
Existing main
distribution panel
1 new
breaker
Square D I-Line, KA frame, 3-pole, plug-on, 22 kAIC at 480 V, suitable for
backfeed
4. AC arrangement
INV-1, INV-2 and INV-3 each feed a 3-pole breaker in PVP-1. One feeder runs from PVP-1 to M-2, then PV-DISC,
then a new breaker in the MDP. The new breaker goes in the blank space at the bottom of the MDP, at the opposite
end of the bus from the main. The load-side connection was accepted at the design review; show the busbar check on
the drawing.

--- page 2 of 2 ---
PBIE Job 26-118  |  Electrical Design Basis Rev B  |  October 6, 2026
Page 2
PVP-1 circuit
Use
1, 3, 5
INV-1
2, 4, 6
INV-2
7, 9, 11
INV-3
8
GW-1
10, 12 to 18
Space. Leave empty; no spare breakers in this panel.
PV-DISC is the PV system disconnecting means and also the rapid shutdown initiation device.
5. Design criteria
Voltage drop
DC: 2% maximum, longest string at Imp. AC: 2% maximum, inverter terminals to MDP, at rated output.
Terminations
75 °C at all AC equipment and at the inverters
Roof conduit
EMT on standoffs, 4 in. clear above the roof surface
Wiring
See PBIE-CAD-07 for conductor types, raceways and schedule format
Grounding
Equipment grounding conductor in every raceway. Existing service grounding electrode system stays as is.
Inverters are non-isolated; the DC system is not solidly grounded.
Inverter settings
IEEE 1547-2018 profile as stated in the District letter
6. To be fixed on E-601 and E-602
Breaker, disconnect, conductor and conduit sizes have not been fixed elsewhere. E-601 and E-602 are the record for
them, and purchasing will order from those sheets.
```

## 26-118\_E-101\_Array\_Layout\_RevB.pdf

[Open the file](inputs/26-118_E-101_Array_Layout_RevB.pdf) · PDF, 251 KB

1 drawn or scanned page (251 KB).

## 26-118\_Equipment\_Data\_Sheets.pdf

[Open the file](inputs/26-118_Equipment_Data_Sheets.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Manufacturer data, compiled for PBIE Job 26-118
Page 1
HALVORSEN SOLAR
HS-580-M72 Photovoltaic Module
Monocrystalline TOPCon, 144 half cells, monofacial, white backsheet. Document HS-DS-0580 Rev 4.
Electrical data at STC (1000 W/m², 25 °C cell, AM 1.5)
Rated maximum power, Pmax
580 W (0 / +5 W)
Open-circuit voltage, Voc
51.80 V
Voltage at maximum power, Vmp
43.10 V
Short-circuit current, Isc
14.20 A
Current at maximum power, Imp
13.46 A
Module efficiency
22.5%
Temperature data
Temperature coefficient of Voc
-0.25 %/°C
Temperature coefficient of Isc
+0.045 %/°C
Temperature coefficient of Pmax
-0.29 %/°C
Nominal operating cell temperature
43 ± 2 °C
Operating range
-40 to +85 °C
Ratings and construction
Maximum system voltage
1500 V DC (UL 61730)
Maximum series fuse rating
25 A
Dimensions
2278 x 1134 x 30 mm
Weight
27.8 kg
Leads
12 AWG (4 mm²) PV wire, 1400 mm, MC4-EVO2
connectors
Frame grounding
Four marked holes, UL 2703 compatible
Fire type
Type 1

--- page 2 of 2 ---
Manufacturer data, compiled for PBIE Job 26-118
Page 2
CORVANE POWER ELECTRONICS
CTX Series Three-Phase String Inverters, 480 V
Document CTX-480-DS Rev 7. Non-isolated, utility-interactive.
CTX-36K-480
CTX-50K-480
DC input
Maximum input voltage
1100 V
1100 V
MPPT operating range
200 to 1000 V
200 to 1000 V
Full-power MPPT range
550 to 850 V
550 to 850 V
Number of MPPTs
3 (A, B, C)
4 (A, B, C, D)
String inputs per MPPT
2
2
Maximum operating current per MPPT
40 A
40 A
Maximum short-circuit current per MPPT
50 A
50 A
Maximum array power
54 kW DC
75 kW DC
DC switch
Integral, load-break, 1100 V
Integral, load-break, 1100 V
AC output
Rated power / maximum apparent power
36 kW / 36 kVA
50 kW / 50 kVA
Nominal voltage
480Y/277 V, 3 ph, 4 W + PE
480Y/277 V, 3 ph, 4 W + PE
Maximum continuous output current
43.3 A
60.2 A
Maximum output fault current (1 cycle)
52 A rms
72 A rms
Maximum branch overcurrent protection
70 A
100 A
Power factor
0.8 leading to 0.8 lagging,
adjustable
0.8 leading to 0.8 lagging,
adjustable
Terminals
AC terminals
10 to 2 AWG Cu, 75 °C
8 to 1/0 AWG Cu, 75 °C
PE terminal
12 to 6 AWG Cu
12 to 4 AWG Cu
DC terminals
12 to 8 AWG Cu PV wire
12 to 8 AWG Cu PV wire
Protection and listing
Rapid shutdown
Built-in PLC transmitter
Built-in PLC transmitter
DC arc fault
Type 1, UL 1699B
Type 1, UL 1699B
Surge protection
Type 2, DC and AC
Type 2, DC and AC
Listing
UL 1741, UL 1741 Supplement B,
IEEE 1547-2018
UL 1741, UL 1741 Supplement B,
IEEE 1547-2018
Enclosure
NEMA 4X, -30 to +60 °C
NEMA 4X, -30 to +60 °C
Maximum CEC efficiency
98.4%
98.5%
The neutral conductor must be connected. Fuses are not required for one or two strings per MPPT when the module
series fuse rating is 25 A or more and Isc is 16 A or less.
```

## 26-118\_Field\_Survey\_2026-09-17.xlsx

[Open the file](inputs/26-118_Field_Survey_2026-09-17.xlsx) · Excel workbook, 13 KB

**Sheet: Service**

| Field Survey - Electrical Service |   |
|---|---|
| Job 26-118  Loup Fork Seed Company, 7115 W. Sand Draw Road   \|   Surveyed 09/17/2026 by T. Montgomery |   |
| Item | As found |
| Utility | Middle Platte Public Power District, padmount T-4471, 42 ft north of building |
| Service | 480Y/277 V, 3 ph, 4 W, underground |
| Service conductors | 2 sets, each 4 x 350 kcmil Cu THWN in 3 in. PVC Sch 40 |
| Revenue meter | M-1, No. 7731946, CTs 600:5 in CT cabinet, exterior north wall |
| Main distribution panel | MDP, Square D I-Line, in electrical room on the inside of the north wall |
| MDP nameplate | 480Y/277 V, 3 ph, 4 W, 800 A copper bus, NEMA 1, installed 2009 |
| Main breaker | 600 A, 3-pole, MA frame, 30 kAIC at 480 V. Mounted at TOP of the interior, top feed |
| MDP short-circuit rating | 18 kA sym. at 480 V, set by the FA breakers |
| Ground-fault protection | None on main |
| Neutral / ground | Main bonding jumper in MDP. Neutral bus full size with open lugs |
| Grounding electrode | 3/0 Cu to building steel, 6 AWG Cu to two ground rods outside north wall |
| Other sources on site | None. No generator, no storage. |

**Sheet: MDP schedule**

| Existing MDP - I-Line Panel Schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-118  Loup Fork Seed Company, 7115 W. Sand Draw Road   \|   Surveyed 09/17/2026 by T. Montgomery |   |   |   |   |   |   |   |   |   |   |   |
| Ckt | Side | Position from top | Load served | Frame | Poles | Trip A | AIR kA | kVA A | kVA B | kVA C | Remarks |
| 1 | Left | 1 | MCC-1 conditioning line | LA | 3 | 400 | 30 | 62 | 62 | 62 |   |
| 2 | Right | 1 | MCC-2 receiving and elevator legs | KA | 3 | 225 | 22 | 36 | 36 | 36 |   |
| 3 | Left | 2 | Dust collection | FA | 3 | 100 | 18 | 15 | 15 | 15 |   |
| 4 | Right | 2 | Bin aeration fans | FA | 3 | 100 | 18 | 18 | 18 | 18 | Seasonal, Sept to Dec |
| 5 | Left | 3 | Transformer T-1, 75 kVA, 480-208Y/120 V | KA | 3 | 125 | 22 | 22 | 20 | 19 | Feeds LP-2, offices and lab |
| 6 | Right | 3 | Panel LP-1, 277 V lighting | FA | 3 | 100 | 18 | 14.5 | 13 | 15.2 |   |
| 7 | Left | 4 | Air compressor, 25 hp | FA | 3 | 60 | 18 | 9.4 | 9.4 | 9.4 |   |
| 8 | Right | 4 | RTU-1 and RTU-2 | FA | 3 | 60 | 18 | 10.2 | 10.2 | 10.2 |   |
| 9 | Left | 5 | Spare | FA | 3 | 100 | 18 |   |   |   | Off, no load wires |
| 10 | Right | 5 | Blank, 15 in. of mounting space |   |   |   |   |   |   |   | Bottom of interior. Filler plates. |
| 11 | Left | 6 | Blank, 15 in. of mounting space |   |   |   |   |   |   |   | Bottom of interior. Filler plates. |
|   |   |   | Connected load, kVA per phase |   |   |   |   | 187.1 | 183.6 | 184.8 |   |
|   |   |   | Connected load, total kVA |   |   |   |   | 555.5 |   |   |   |
| Bus: 800 A. Main: 600 A 3-pole, top. Feed: District T-4471 through M-1. Circuit numbers are as marked on the cover card. A KA 3-pole breaker takes 4.5 in. of mounting height. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Runs**

| Measured AC Runs (one way, including drops and make-up) |   |   |   |   |
|---|---|---|---|---|
| Job 26-118  Loup Fork Seed Company, 7115 W. Sand Draw Road   \|   Surveyed 09/17/2026 by T. Montgomery |   |   |   |   |
| Tag | From | To | Length ft | Route |
| A-1 | INV-1 | PVP-1 | 8 | Exterior east wall |
| A-2 | INV-2 | PVP-1 | 12 | Exterior east wall |
| A-3 | INV-3 | PVP-1 | 16 | Exterior east wall |
| A-4 | PVP-1 | GW-1 | 4 | Exterior east wall |
| F-1 | PVP-1 | M-2 | 155 | North along east wall at 10 ft, around NE corner, west on north wall |
| F-2 | M-2 | PV-DISC | 4 | Exterior north wall |
| F-3 | PV-DISC | MDP | 18 | Through north wall, down into top of MDP gutter, to bottom of interior |
| String home-run lengths are on E-101. |   |   |   |   |

**Sheet: Field notes**

| Field Notes |   |
|---|---|
| Job 26-118  Loup Fork Seed Company, 7115 W. Sand Draw Road   \|   Surveyed 09/17/2026 by T. Montgomery |   |
| No. | Note |
| 1 | Building is a pre-engineered metal building, 120 x 264 ft, ridge runs east-west. Standing seam roof, 1:12. |
| 2 | PV-DISC location agreed on site with A. Andrews: exterior north wall, 6 ft east of revenue meter M-1, 5 ft to center of handle. No fence or gate. |
| 3 | M-2 socket goes 4 ft of conduit east of PV-DISC. |
| 4 | East wall is clear for 30 ft north of the dock door. Inverters and PVP-1 fit with 36 in. side clearance and 42 in. in front. |
| 5 | Gutter space in the MDP is good on the right side at the bottom. Put the PV breaker there. Left side is tight because of the dust collection conduits. |
| 6 | MDP cover card is current. Breakers checked against the card one by one. |
| 7 | Plant will allow a shutdown on a Saturday with 10 days notice. |

## MPPPD\_Letter\_DG-2026-0037.pdf

[Open the file](inputs/MPPPD_Letter_DG-2026-0037.pdf) · PDF, 4 KB

```
Middle Platte Public Power District  |  DG-2026-0037
Page 1
MIDDLE PLATTE PUBLIC POWER DISTRICT
Distributed Generation | P.O. Box 1180, Grand Island, NE 68802 | (308) 555-0177
October 2, 2026
Mr. Hiroshi Salazar
Platte Bend Irrigation & Electric, Inc.
2840 E. Elevator Spur, Grand Island, NE 68801
Re: Application DG-2026-0037, Loup Fork Seed Company, 7115 W. Sand Draw Road. Account 40-22718-03.
Dear Mr. Salazar:
The District has received the application for a 136 kW AC photovoltaic generator at this service. It will be handled
under Parallel Generation Schedule PG-2 (over 25 kW, up to 1,000 kW). The application is complete except for the
single-line diagram. Service data from our records and the requirements for the diagram follow.
Service data
Transformer
Padmount T-4471, 500 kVA, 12,470GrdY/7,200 V to 480Y/277 V, wye-grounded / wye-grounded,
5.75% Z
Available fault current
9,350 A symmetrical, three-phase, at the line terminals of the customer service equipment
Revenue meter (M-1)
No. 7731946, Form 9S, 480Y/277 V, with 600:5 A current transformers. Exterior north wall. The
District will reprogram it for bidirectional registration.
Peak demand, last 12 months
298 kW (November 2025)
Single-line diagram requirements (DG-4)
1. Customer name, service address, account number and application number.
2. District transformer, revenue meter and current transformers, with the data above, and the available fault current at the
service.
3. Service equipment: voltage, bus rating, main device rating.
4. Each inverter: manufacturer, model, rated kW, maximum output current, and UL 1741 listing. Total kW AC and total kW
DC. State the settings profile: IEEE 1547-2018, normal performance Category B, abnormal performance Category III.
5. Every overcurrent device, disconnect and panel between the PV array and the service, with volts, amperes and poles.
6. Conductor size, material and insulation, and conduit size, for every circuit between the array and the service. A schedule
keyed to the diagram is acceptable.
7. Equipment grounding and the service grounding electrode connection.
8. Production meter (M-2). Form 16S, self-contained, furnished by the District. The customer furnishes a 7-jaw socket with
lever bypass, 480Y/277 V, 3 ph, 4 W. Sockets are 200 A class up to 160 A of continuous generator output and 320 A
class from 160 A to 320 A.
9. Generator disconnect. Visible break, lockable open, outdoors, accessible to District personnel at all times and within 10
ft of the revenue meter. It must be on the service side of the production meter. Show its distance to the revenue meter.
10. Disconnect placard text: "PHOTOVOLTAIC GENERATOR DISCONNECT - UTILITY LOCKOUT POINT". Revenue
meter placard text: "CUSTOMER GENERATION ON SITE - PARALLEL SOURCE".
11. One PDF, legible when printed on 11 x 17. The diagram must carry the seal of a Nebraska professional engineer when
it is submitted.
We will complete the technical review within 15 business days of receiving the diagram. Please contact me with any
questions.
Sincerely,
Wanda Yoshida
Distributed Generation Coordinator
wyoshida@middleplatteppd.com
```

## PBIE-CAD-07\_Electrical\_Drawing\_Standard.docx

[Open the file](inputs/PBIE-CAD-07_Electrical_Drawing_Standard.docx) · Word document, 38 KB

#### PBIE-CAD-07 Electrical Drawing Standard

Solar & Power Systems Group. Rev 3, March 2026. Applies to single-line diagrams, panel schedules and conductor schedules.

##### 1. Sheets and files

- Sheet size ANSI D, 34 x 22 in. Start from PBIE_TB_ANSI-D.dxf. Schematic sheets are drawn 1:1 in model space; scale reads NONE.

- One DXF for each sheet, named job-sheet, for example 26-118-E601.dxf. R2013 or later.

- One combined PDF for the set, vector, black on white, full size. It must read clearly when printed half size on 11 x 17.

- Minimum text height 0.10 in., equipment tags 0.125 in., sheet headings 0.20 in. Title block captions are exempt.

- First issue for internal checking is Rev A. Leave the seal box empty.

##### 2. Layers

| Layer                            | Use                                     |
|----------------------------------|-----------------------------------------|
| E-SOLR-DC                        | PV DC circuits and strings              |
| E-SOLR-AC                        | PV AC circuits                          |
| E-SOLR-EQPM                      | New PV equipment                        |
| E-POWR-EXST                      | Existing customer equipment, light line |
| E-POWR-BUSS                      | Panel and switchboard bus               |
| E-UTIL                           | Utility-owned equipment                 |
| E-GRND                           | Grounding                               |
| E-ENCL                           | Enclosure and area outlines             |
| E-ANNO-TEXT, -TAGS, -SCHD, -TTLB | Notes, tags, schedules, title block     |

##### 3. Single-line diagrams

- Use the symbols in the title block file. Utility source at one end, PV array at the other, in order of power flow.

- Show every string with its ID. A string may be a single symbol marked with the module count.

- Show existing equipment light and new equipment heavy. Mark existing items (E) and new items (N). Existing MDP feeders are shown as labelled stubs.

- Every circuit carries a hexagon tag that matches the conductor schedule. Do not write wire sizes along the lines.

- Show enclosure type and location for each item of equipment, and the limit between roof, wall and electrical room.

- On PV jobs include a data block for each inverter (strings, maximum DC voltage at lowest temperature, operating voltage and current, maximum circuit current per string) and a list of required code placards with their text and location.

##### 4. Panel schedules

- Header: tag, location, voltage, phases, wires, bus, main, AIC rating, enclosure, mounting, feed. Mark new or existing.

- Circuits in pole order, odd left and even right, with breaker poles and trip, load or source served, and kVA per phase. For I-Line panels use the existing side and position numbering.

- A panel that receives a new source is reissued in full with the new device shown. List sources separately from connected load. Do not add them to the load total.

- Put the NEC 705.12 busbar check under each panel that carries a PV source.

##### 5. Conductor and raceway schedule

Columns: tag, from, to, one-way length, design current, overcurrent device, phase or string conductors, neutral, equipment ground, corrected ampacity, raceway and fill, voltage drop.

- AC conductors: copper THWN-2, 600 V. Full-size neutral, the same size as the phases. Neutral is not counted as current-carrying on PV feeders.

- DC string conductors: copper PV wire, 2 kV, 90 °C wet. Stock size is 10 AWG, 0.255 in. overall diameter. Equipment ground with the strings is 10 AWG THWN-2.

- Raceway: EMT with raintight fittings outdoors. Minimum 3/4 in., maximum fill 40%. No parallel sets below 400 A.

- Conductors are sized on 125% of continuous current at the 75 °C column, then checked at the 90 °C column after temperature and fill correction.

- Voltage drop uses NEC Chapter 9, Table 8 for DC and Table 9 for AC.

## PBIE\_TB\_ANSI-D.dxf

[Open the file](inputs/PBIE_TB_ANSI-D.dxf) · CAD drawing (DXF), 107 KB

```
Drawing with 45 objects on the layers 0, Defpoints, E-ANNO-TTLB, E-ANNO-TEXT, E-ANNO-TAGS, E-ANNO-SCHD, E-SOLR-DC, E-SOLR-AC, E-SOLR-EQPM, E-POWR-EXST, E-POWR-BUSS, E-GRND, E-UTIL, E-ENCL, E-ANNO-NPLT
Text in the drawing:
SYMBOL LIBRARY - OFF SHEET, DOES NOT PLOT
Symbols insert at top terminal, flow top to bottom. Drawn for 34 x 22 at 1:1. Set layer on insert.
PBIE-PVSTR
PV SOURCE CIRCUIT (STRING). INSERT AT OUTPUT.
PBIE-JBOX
JUNCTION BOX
PBIE-INV
INVERTER, UTILITY-INTERACTIVE
PBIE-DCSW
SWITCH, OPEN CONTACT (DC, OR INSIDE ANOTHER ENCLOSURE)
PBIE-NFDISC
DISCONNECT SWITCH, NON-FUSED, ENCLOSED
PBIE-FDISC
DISCONNECT SWITCH, FUSED, ENCLOSED
PBIE-CB
CIRCUIT BREAKER, MOLDED CASE
PBIE-MTR
METER, SELF-CONTAINED
PBIE-CTMTR
METER WITH CURRENT TRANSFORMERS
PBIE-XFMR
TRANSFORMER, TWO-WINDING
PBIE-GND
GROUND / GROUNDING ELECTRODE
PBIE-WYE
WYE, SOLIDLY GROUNDED
PBIE-CTAG
CONDUCTOR TAG - REFER TO CONDUCTOR SCHEDULE
PBIE-KEY
KEYNOTE
```
