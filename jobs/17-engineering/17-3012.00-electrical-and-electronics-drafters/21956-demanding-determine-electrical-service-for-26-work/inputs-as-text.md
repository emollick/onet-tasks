# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_ES-04\_service\_determination\_rev3.docx

[Open the file](inputs/01_ES-04_service_determination_rev3.docx) · Word document, 37 KB

#### ES-04 Service Determination for Electrical Work Requests

Plant Engineering, Electrical Drafting Group. Rev 3, January 2025. Owner: A. Watkins

##### 1. Purpose

Every electrical work request gets a line in a Service Determination Register before drafting opens a sheet or purchasing buys gear. The register fixes what kind of service the equipment needs and where it comes from. Drafting and the electrical crew work from it without going back to the requester.

##### 2. Service type codes

| **Code** | **Service**                                      |
|----------|--------------------------------------------------|
| L        | Lighting, normal                                 |
| R        | Receptacle / small appliance                     |
| P        | Power: motors, machinery, process heat, HVAC     |
| E        | Emergency                                        |
| S        | Standby                                          |
| C        | Control or signal, 50 V and under                |
| X        | Not electrical engineering work, route elsewhere |

One request can need more than one line if its loads take different services. Use one line per service.

##### 3. What each register line carries

- WR number, equipment tag, location

- Service type code

- Volts, phase, wires, and frequency required at the equipment

- Design load in amps and kVA, with the basis (nameplate, Code table, calculation)

- Minimum circuit ampacity, and breaker or fuse rating and poles

- Source panel and pole numbers, and any transformer with kVA and secondary voltage

- Disposition: RELEASE, RELEASE WITH CONDITION, HOLD, CLOSE or TRANSFER

- Condition or reason, in words the requester can follow

Pole numbers may be used once. If a pole is freed by other work in the same batch, say which work frees it.

##### 4. Panel and transformer loading

1.  Existing demand comes from the newest recorder download, highest phase, used the way the Code requires when load is added to an existing feeder.

2.  New load enters at nameplate or Code table full load current. Lighting, vehicle charging and resistance heat that run three hours or more enter at 125 percent. Add 25 percent of the largest new motor or drive on that panel.

3.  Equipment fed through a transformer counts at the current reflected to the primary.

4.  The limit is the lowest of the feeder breaker, the bus, and the nameplate of the transformer ahead of the panel. Load to 100 percent of that figure is accepted, nothing over it.

5.  A request on HOLD still has its load and poles reserved, unless it is moved to a later project.

6.  The generator is checked the same way, against its kW nameplate. Use 0.9 power factor for SDP where no better figure exists.

##### 5. Code basis

NFPA 70 as adopted in the Vermont Electrical Safety Rules, plus the listing and labeling instructions of the equipment.

## 02\_work\_request\_queue\_2026-04-13.xlsx

[Open the file](inputs/02_work_request_queue_2026-04-13.xlsx) · Excel workbook, 10 KB

**Sheet: Open WR**

| Malletts Bay Creameries, Inc. - Flynn Avenue Plant |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Work request queue, routing = Eng - Electrical, status = OPEN. Exported 04/13/2026 07:58 |   |   |   |   |   |   |   |   |   |   |   |   |
| WR No. | Entered | Requested by | Dept | Bldg / area | Grid | Equip. tag | Request description (as entered) | Feed / service asked for | Priority | Need by | Routing | Attachment |
| WR-26-0388 | 03/02/2026 | Gregory Mejia | Packaging Eng. | Bldg 2 Packaging Hall, Line 6 | J11 | F-6 | New 8-lane cup filler, Line 6. Replaces nothing, this is the added line. Needs power drop at the infeed end, machine has its own main disconnect. Vendor startup crew on site 5/18. | 480 V. DP-2A has a 100 A spare, use that | 1 | 05/15/2026 | Eng - Electrical | Att. 1 |
| WR-26-0391 | 03/03/2026 | Gregory Mejia | Packaging Eng. | Bldg 2 Packaging Hall, Line 6 | K12 | CP-3 | Case packer at end of Line 6. Used machine, bought at auction from a bakery in Ohio. Power drop. | 480 V 30 A, DP-2B | 2 | 06/01/2026 | Eng - Electrical | Att. 2 |
| WR-26-0394 | 03/05/2026 | Gregory Mejia | Packaging Eng. | Bldg 2 Packaging Hall, palletizing | L12 | PAL-2 | Palletizer from the closed Saint-Hyacinthe plant. It is a 600 V class machine so the regular 480 should be fine. Rigging already booked. | 480 V, DP-2B | 1 | 05/29/2026 | Eng - Electrical | Att. 3 |
| WR-26-0396 | 03/05/2026 | Gregory Mejia | Packaging Eng. | Bldg 2 Packaging Hall, multipack | H8 | ST-2 | Shrink tunnel for the 4-pack sleeves. Three phase heater. Closest three phase low voltage is RP-2 so run it from there. | 3 phase from RP-2 | 2 | 06/01/2026 | Eng - Electrical | Att. 4 |
| WR-26-0399 | 03/09/2026 | Anthony Roberts | Production | Bldg 2 Process Hall | E10 | H-4 | Homogenizer 4. Comes with drive cabinet, the drive is the only connection. Will run most of both shifts. | 480 V, DP-2B | 1 | 05/22/2026 | Eng - Electrical | Att. 5 |
| WR-26-0401 | 03/09/2026 | Anthony Roberts | Production | CIP room (Bldg 1 / 2 line) | D7 | CIP-2 | Second CIP heater skid, one connection at the skid panel. Wash cycles are back to back on sanitation nights, figure 4 to 5 hours of heat. | 480 V, DP-2B | 1 | 05/29/2026 | Eng - Electrical | Att. 6 |
| WR-26-0402 | 03/10/2026 | Anthony Roberts | Production | Bldg 2 Hardening room | F13 | BZ-2 | Evaporator set and defrost for Hardening Room 2. If we lose power we lose product, so this has to be on the generator. | Generator panel SDP | 1 | 06/08/2026 | Eng - Electrical | Att. 7 |
| WR-26-0404 | 03/11/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 1 Compressor room | B5 | AC-3 | New 50 HP air compressor. Keep AC-1 where it is and wired, I want it as the backup. AC-3 will be lead. Unit ships 5/4. | 480 V, DP-1A | 1 | 05/08/2026 | Eng - Electrical | Att. 8 |
| WR-26-0405 | 03/12/2026 | Aaron Santos | EHS | Bldg 1 Ammonia machinery room | B3 | EF-9, NDP-1 | From the PSM audit: (a) emergency exhaust fan EF-9, 5 HP, for the machinery room and (b) power for the ammonia detection panel NDP-1. Bucket 6D in MCC-1 is empty and is 30 ft from the fan so please use it. Detection panel can tap the receptacle circuit on the same wall. | (a) MCC-1 bucket 6D  (b) nearest receptacle | 1 | 05/15/2026 | Eng - Electrical | Att. 9 |
| WR-26-0407 | 03/13/2026 | Anthony Roberts | Production | Bldg 1 Compressor room | B5 | - | Need power for the new air compressor (60 HP?) before Line 6 starts, plant air is already marginal. | 480 V | 1 | 05/15/2026 | Eng - Electrical | - |
| WR-26-0409 | 03/16/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 1 Dry warehouse | E2 | LTG-W | Swap the 36 metal halide high bays for 36 LED, one for one, same hooks. Want them on 277 like Building 2. DP-1A is on that wall, take a lighting circuit out of it. LEDs deliver 5/11. | 277 V from DP-1A | 2 | 05/22/2026 | Eng - Electrical | Att. 10 |
| WR-26-0410 | 03/16/2026 | Anthony Roberts | Production | Bldg 2 Packaging mezzanine | J9 | LTG-M | Lights for the new mezzanine: 12 LED fixtures. 4 of the 12 are marked EM on the architect sketch, along the path to the stair, those have to come on when the power goes out. One switch at the top of the stair for all 12 please. | 277 V, LP-2L | 2 | 05/22/2026 | Eng - Electrical | Att. 10 |
| WR-26-0411 | 03/17/2026 | Aaron Santos | EHS | Bldg 2 Packaging corridor | H9 | EBU-1 to 4 | Four battery emergency light units in the packaging corridor (fire marshal walk-through item 6). Put them on their own circuit from RP-2 so that nobody shuts them off by accident. | 120 V dedicated circuit, RP-2 | 1 | 05/08/2026 | Eng - Electrical | Att. 10 |
| WR-26-0413 | 03/18/2026 | Emily Yang | R&amp;D and Quality | Bldg 2 QA lab | D12 | QF-1, INC-1/2 | Ultra-low freezer for the culture bank plus two incubators. Please put on the emergency panel ELP, it has plenty of room and the culture bank cannot be replaced. | Emergency panel ELP | 1 | 05/15/2026 | Eng - Electrical | Att. 11 |
| WR-26-0414 | 03/18/2026 | IT Service Desk | IT | Bldg 2 Network closet 2-N | D11 | UPS-N | New rack UPS, L6-30 receptacle. Needs emergency power, ELP is right outside the closet door. | Emergency panel ELP | 2 | 05/29/2026 | Eng - Electrical | Att. 11 |
| WR-26-0415 | 03/19/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 2 Network closet 2-N | D11 | AC-N | Ductless split for the network closet, closet is at 88 F now and IT is adding more. | 208 V, RP-2 | 2 | 05/29/2026 | Eng - Electrical | Att. 12 |
| WR-26-0416 | 03/20/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 1 Maintenance shop | G5 | - | Four 20 A, 120 V circuits for the four new work benches (one each: grinder plus vac, about 9 A running). PP-1B already has five 20 A singles marked spare, use four of those. | 120 V, PP-1B spares | 2 | 04/27/2026 | Eng - Electrical | - |
| WR-26-0417 | 03/20/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 1 Maintenance shop | G6 | W-2 | Receptacle for the TIG/stick welder. | 208 V 30 A from LP-1A | 3 | 05/15/2026 | Eng - Electrical | Att. 12 |
| WR-26-0419 | 03/23/2026 | Sara Vega | Plant Mgmt | Bldg 2 East parking lot | N10 | EV-1 to 4 | Four EV chargers for staff and visitors at the east wall. Would like them live for the board visit. | 208 V, RP-2 | 2 | 06/18/2026 | Eng - Electrical | Att. 13 |
| WR-26-0420 | 03/24/2026 | Sara Vega | Plant Mgmt | Bldg 2 Break room | F11 | - | Refit of break room: microwave 1,500 W, refrigerator 6 A, two vending machines 9 A each. All 120 V plug-in. | 120 V, RP-2 | 3 | 05/29/2026 | Eng - Electrical | - |
| WR-26-0421 | 03/25/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 2 RO room | F9 | P-14 | RO booster pump, motor can be wired for anything, pick one. New starter by us. | Any | 2 | 05/22/2026 | Eng - Electrical | Att. 12 |
| WR-26-0422 | 03/26/2026 | Anthony Roberts | Production | Bldg 2 Shipping dock | M8 | DD-4 to 6 | Operators for dock doors 4, 5, 6. | 120 V, RP-2 | 3 | 06/05/2026 | Eng - Electrical | Att. 12 |
| WR-26-0424 | 03/27/2026 | Michael Hamilton | Maintenance / Utilities | Bldg 1 roof, drains 3 and 4 | F4 | HT-3/4 | Heat cable on two roof drains and leaders, they froze solid in January. Thermostat on. | 208 V, LP-1A | 3 | 10/15/2026 | Eng - Electrical | Att. 12 |
| WR-26-0425 | 03/30/2026 | Emily Yang | R&amp;D and Quality | Bldg 2 Pilot kitchen | E12 | BF-1 | Combination batch pasteurizer / freezer from Bologna for the pilot kitchen. Vendor says it is a standard three phase machine. | 480 V, DP-2B | 1 | 06/15/2026 | Eng - Electrical | Att. 14 |
| WR-26-0426 | 03/31/2026 | IT Service Desk | IT | Bldg 2 Packaging Hall | J11 | - | Six Cat 6A drops for Line 6 HMI and camera. | - | 3 | 05/15/2026 | Eng - Electrical | - |
| WR-26-0427 | 04/02/2026 | Anthony Roberts | Production | Bldg 2 Process Hall, Line 4 | E9 | VI-4 | Power for the new valve island on Line 4, the fitter says it wants 24. | 24 V | 2 | 05/08/2026 | Eng - Electrical | Att. 12 |

## 03\_WR\_attachments\_1-14.pdf

[Open the file](inputs/03_WR_attachments_1-14.pdf) · PDF, 15 KB

```
--- page 1 of 5 ---
Malletts Bay Creameries, Inc.  |  Work request attachments, equipment data
1
Attachment 1   F-6   Cup filler, Line 6
WR-26-0388.  Machine nameplate, from vendor approval drawing 6118-E-01 rev C
MFR
Ostergaard Filling Systems, Green Bay WI
MODEL / SERIAL
RotaCup 8-L / 6118
SUPPLY
480Y/277 V, 3 PH, 4 W + G, 60 Hz
FULL LOAD CURRENT
78 A
LARGEST MOTOR
10 HP, 14 A
SCCR
18 kA RMS SYM, 480Y/277 V MAX
OVERCURRENT DEVICE
Integral main disconnect, 125 A, no upstream device
supplied
DIAGRAM
6118-E
277 V L-N is used for the cup seal heaters and cabinet air conditioner.
Operates two shifts. Ship date 5/11.
Attachment 2   CP-3   Case packer
WR-26-0391.  Nameplate, copied from machine at receiving dock
MFR
Dorn & Pike Packaging Machinery
MODEL / SERIAL
CP-40E / 0927-114
YEAR
2009
SUPPLY
480 V, 3 PH, 60 Hz
FULL LOAD CURRENT
22 A
LARGEST MOTOR
5 HP, 7.6 A
SCCR
5 kA
MAX OVERCURRENT DEVICE
40 A
Control panel door label: UL 508A listed enclosure. No manual received with machine, builder out of business since 2016.
Attachment 3   PAL-2   Palletizer
WR-26-0394.  Plaque signaletique / nameplate, photographed at Saint-Hyacinthe
FABRICANT / MFR
Equipements Richelieu inc., Granby QC
MODELE / NO SERIE
PX-900 / 14-2207
ALIMENTATION / SUPPLY
575 V, 3 PH, 3 W, 60 Hz
COURANT / FLA
19 A
PLUS GROS MOTEUR / LARGEST MOTOR
7.5 HP, 9 A
SCCR / ICC
5 kA
CERTIFICATION
cUL / CSA C22.2 No. 14 panel
Three servo amplifiers fed at line voltage, input 525 to 600 V.
Field evaluation for US listing booked with lab, week of 5/18.

--- page 2 of 5 ---
Malletts Bay Creameries, Inc.  |  Work request attachments, equipment data
2
Attachment 4   ST-2   Shrink tunnel
WR-26-0396.  Catalogue sheet and nameplate
MFR
Tri-Lakes Thermal, Plattsburgh NY
MODEL
TL-2415
SUPPLY
240 V, 3 PH, 3 W, 60 Hz
HEATER
15 kW, delta, 36.1 A
CONVEYOR / FAN
Fed from internal supply, included above
SCCR
5 kA
SETPOINT
375 F at 40 ft/min
Process note: catalogue rate of 40 packs per minute with the 4-pack film requires full heater output.
Heater operates continuously during production.
Attachment 5   H-4   Homogenizer 4 and drive cabinet
WR-26-0399.  Drive cabinet data plate and drive manual extract (p. 22)
MACHINE MOTOR
50 HP, 460 V, 3 PH, 65 A
DRIVE CABINET SUPPLY
480 V, 3 PH, 3 W + G, 60 Hz
RATED INPUT CURRENT
61 A
RATED OUTPUT
50 HP normal duty, 65 A
SCCR
65 kA with factory-fitted Class J fuses
SUPPLY SYSTEM
TN, solidly grounded wye source. Not for IT or
corner-grounded systems: integral RFI filter is bonded
to ground and cannot be removed on this frame
Bypass not supplied.
Attachment 6   CIP-2   CIP heater skid
WR-26-0401.  Skid panel nameplate
MFR
Northern Sanitary Skids, Saint Albans VT
JOB
NSS-2611
SUPPLY
480 V, 3 PH, 3 W, 60 Hz
HEATERS
54 kW total, 65 A, three-wire delta
PUMP
3 HP, 4.8 A
MAIN BREAKER
100 A, 3 P, rated 480 V
SCCR
35 kA
CONTROL POWER
Internal 480-120 V transformer
Supply may be from a grounded or ungrounded source; ground-fault relay is internal.

--- page 3 of 5 ---
Malletts Bay Creameries, Inc.  |  Work request attachments, equipment data
3
Attachment 7   BZ-2   Evaporator set, Hardening Room 2
WR-26-0402.  Evaporator control panel nameplate. Coil is ammonia, liquid and suction from existing plant header.
SUPPLY
480 V, 3 PH, 60 Hz
FANS
6 at 1-1/2 HP, 3.0 A each
DEFROST HEATERS
27 kW, 32.5 A, 3 PH
SEQUENCE
Fans locked out during defrost (contactor interlock)
DEFROST
4 per day, 25 minutes
SCCR
35 kA
Coil load 22 TR at -35 F.
Attachment 8   AC-3   Air compressor
WR-26-0404.  Compressor data sheet
MFR / MODEL
Harwick Air, HS-50 rotary screw
MOTOR
50 HP, 460 V, 3 PH, 60 Hz
PACKAGE FLA
62 A
STARTER
Wye-delta, factory mounted
SUPPLY
460/480 V, 3 PH, 3 W
SCCR
25 kA
COOLING
Air
Existing AC-1, for reference: 40 HP, 460 V, 1994. AC-3 output 222 CFM, AC-1 output 170 CFM.
Attachment 9   EF-9 / NDP-1   Machinery room fan and detection panel
WR-26-0405.  PSM audit action 2026-11, equipment data
EF-9 MOTOR
5 HP, 460 V, 3 PH, TEFC, 7.6 A
EF-9 STARTER
FVNR size 1, to be bought with the fan
EF-9 DUTY
Runs on high ammonia level, and by hand switch outside
the door
NDP-1 SUPPLY
120 V, 1 PH, 60 Hz, 1.2 A, internal battery
NDP-1 OUTPUTS
Horn/strobe, EF-9 start, alarm to control room
Emergency shutdown pushbuttons ES-1 and ES-2 are existing. No changes to them in this scope.

--- page 4 of 5 ---
Malletts Bay Creameries, Inc.  |  Work request attachments, equipment data
4
Attachment 10   LTG   Lighting cut sheets
WR-26-0409, 0410, 0411.  Fixture schedule from distributor quote Q-88213
LTG-W HIGH BAY (36)
148 W, UNV 120-277 V, 50/60 Hz, 0-10 V dim, 22,000 lm
LTG-M LINEAR (12)
40 W, UNV 120-277 V, 50/60 Hz, 5,200 lm
EBU BATTERY UNIT (4)
Two-head LED, 120/277 V dual input, 4 W charging, 90
min lead-calcium battery, transfers on loss of input
LEAD TIME
LTG-W 5/11, LTG-M 5/4, EBU stock
No integral battery in LTG-W or LTG-M. 347-480 V driver is a special, 14 weeks.
Attachment 11   QF-1 / INC / UPS-N   QA lab and network closet equipment
WR-26-0413, 0414.  Data copied from quotes
QF-1 ULTRA-LOW FREEZER
208-230 V, 1 PH, 60 Hz, 12 A, NEMA 6-15P
INC-1, INC-2 INCUBATORS
120 V, 5 A each, NEMA 5-15P
UPS-N
208 V, 1 PH, 5,000 VA, 24 A input, NEMA L6-30P, 8 min
battery at full load
QF-1 hold time with door closed and no power: about 4 h to -60 C.
Attachment 12   Misc.   Small equipment
WR-26-0415, 0417, 0421, 0422, 0424, 0427.  Plates and cut sheets, combined
AC-N DUCTLESS SPLIT
208/230 V, 1 PH. MCA 14 A, MOCP 20 A
W-2 WELDER
230/460 V, 1 PH, 60 Hz. I1max 50 A at 230 V, duty cycle
40 %
P-14 RO BOOSTER
5 HP, 208-230/460 V, 3 PH, 60 Hz, 16.5-15.2/7.6 A
DD-4, 5, 6 DOOR OPERATORS
3/4 HP, 115 V, 1 PH, 13.8 A each
HT-3/4 HEAT CABLE
Self-regulating, 208-277 V, 120 ft total at 12 W/ft
VI-4 VALVE ISLAND
24 V DC, 3.2 A, mounts in Line 4 panel CP-4
CP-4 EXISTING DC SUPPLY
24 V DC, 20 A. Present load 11.4 A, one fused terminal
open
Attachment 13   EV-1 to 4   EV charging stations
WR-26-0419.  Cut sheet
MODEL
Larkspur L2-40, pedestal, single port
SUPPLY
208/240 V, 1 PH, 60 Hz
OUTPUT
40 A max each
BRANCH CIRCUIT
50 A, 2 pole, one per station
GROUP LIMIT
Listed load management. Installer sets a maximum total
current for the group, hardware locked. Minimum 6 A per
active station, others wait in queue
Quoted quantity: 4

--- page 5 of 5 ---
Malletts Bay Creameries, Inc.  |  Work request attachments, equipment data
5
Attachment 14   BF-1   Batch pasteurizer / freezer
WR-26-0425.  Targa dati / machine plate and installation sheet
COSTRUTTORE / MFR
Officine Gelmini S.r.l., Bologna
MODELLO / MODEL
Combi 60-HD
ALIMENTAZIONE / SUPPLY
400 V 3N~ 50/60 Hz + PE
CORRENTE / CURRENT
38 A
MOTORE PIU GRANDE / LARGEST MOTOR
7.5 kW, 14 A
Icc
6 kA
CIRCUITI 230 V
L-N: controls, agitator drive, wash heater
Voltage tolerance +/- 10 %. Batches 3.5 to 6 h.
NRTL field label by vendor before shipment.
```

## 04\_panel\_schedules.xlsx

[Open the file](inputs/04_panel_schedules.xlsx) · Excel workbook, 23 KB

**Sheet: DP-1A**

| PANEL DP-1A |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 480 V, 3 PH, 3 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 400 A bus, fed from 400 A breaker in SWBD-1 |   |   |   |   |   |   |   |
| Location |   | Bldg 1, grid D6 |   |   |   |   |   |   |   |
| Revised |   | 11/2024 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | Amps | Amps | Trip/P | Load served | Ph | Ckt |
| 1 | A | AIR COMPRESSOR AC-1 (40 HP) | 90/3 | 52 | 52 | 90/3 | AIR COMPRESSOR AC-2 (40 HP) | A | 2 |
| 3 | B | " |   | 52 | 52 |   | " | B | 4 |
| 5 | C | " |   | 52 | 52 |   | " | C | 6 |
| 7 | A | TANKER RECEIVING PUMPS | 60/3 | 34 | 40 | 70/3 | TRUCK WASH PUMP | A | 8 |
| 9 | B | " |   | 34 | 40 |   | " | B | 10 |
| 11 | C | " |   | 34 | 40 |   | " | C | 12 |
| 13 | A | CLARIFIER | 50/3 | 27 | 24 | 40/3 | RAW SILO AGITATORS 1-4 | A | 14 |
| 15 | B | " |   | 27 | 24 |   | " | B | 16 |
| 17 | C | " |   | 27 | 24 |   | " | C | 18 |
| 19 | A | BOILER FEED PUMPS | 40/3 | 21 | 27 | 50/3 | BOILER FORCED DRAFT FAN | A | 20 |
| 21 | B | " |   | 21 | 27 |   | " | B | 22 |
| 23 | C | " |   | 21 | 27 |   | " | C | 24 |
| 25 | A | WASTEWATER LIFT PUMPS | 30/3 | 14 |   |   | SPACE | A | 26 |
| 27 | B | " |   | 14 |   |   | SPACE | B | 28 |
| 29 | C | " |   | 14 |   |   | SPACE | C | 30 |
| 31 | A | SPACE |   |   | 0 | 30/3 | SURGE ARRESTER | A | 32 |
| 33 | B | SPACE |   |   | 0 |   | " | B | 34 |
| 35 | C | SPACE |   |   | 0 |   | " | C | 36 |
| 37 | A | WHEY TRANSFER PUMP | 30/3 | 11 |   |   | SPACE | A | 38 |
| 39 | B | " |   | 11 |   |   | SPACE | B | 40 |
| 41 | C | " |   | 11 |   |   | SPACE | C | 42 |

**Sheet: DP-2A**

| PANEL DP-2A |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 480Y/277 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 600 A bus, fed from 600 A breaker in SWBD-2 |   |   |   |   |   |   |   |
| Location |   | Bldg 2 Process Hall, grid F10 |   |   |   |   |   |   |   |
| Revised |   | 08/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | Amps | Amps | Trip/P | Load served | Ph | Ckt |
| 1 | A | HTST PASTEURIZER | 100/3 | 78 | 52 | 70/3 | LINE 3 FILLER | A | 2 |
| 3 | B | " |   | 78 | 52 |   | " | B | 4 |
| 5 | C | " |   | 78 | 52 |   | " | C | 6 |
| 7 | A | GLYCOL CHILLER GC-1 (PROCESS) | 200/3 | 118 | 77 | 125/3 | HOMOGENIZER H-2 | A | 8 |
| 9 | B | " |   | 118 | 77 |   | " | B | 10 |
| 11 | C | " |   | 118 | 77 |   | " | C | 12 |
| 13 | A | MIX TANK AGITATORS | 40/3 | 24 | 0 | 100/3 | SPARE | A | 14 |
| 15 | B | " |   | 24 | 0 |   | " | B | 16 |
| 17 | C | " |   | 24 | 0 |   | " | C | 18 |
| 19 | A | SPACE |   |   |   |   | SPACE | A | 20 |
| 21 | B | SPACE |   |   |   |   | SPACE | B | 22 |
| 23 | C | SPACE |   |   |   |   | SPACE | C | 24 |
| 25 | A | SEPARATORS 1, 2 | 80/3 | 55 | 27 | 40/3 | CONVEYORS, LINES 1-4 | A | 26 |
| 27 | B | " |   | 55 | 27 |   | " | B | 28 |
| 29 | C | " |   | 55 | 27 |   | " | C | 30 |
| 31 | A | SPACE |   |   | 18 | 30/3 | LINE 5 WRAPPER | A | 32 |
| 33 | B | SPACE |   |   | 18 |   | " | B | 34 |
| 35 | C | SPACE |   |   | 18 |   | " | C | 36 |
| 37 | A | SPACE |   |   | 0 | 30/3 | SURGE ARRESTER | A | 38 |
| 39 | B | SPACE |   |   | 0 |   | " | B | 40 |
| 41 | C | SPACE |   |   | 0 |   | " | C | 42 |

**Sheet: DP-2B**

| PANEL DP-2B |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 480Y/277 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 400 A bus, MLO, fed from 400 A breaker in SWBD-2 |   |   |   |   |   |   |   |
| Location |   | Bldg 2 Packaging Hall, grid K10 |   |   |   |   |   |   |   |
| Revised |   | 08/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | Amps | Amps | Trip/P | Load served | Ph | Ckt |
| 1 | A | RTU-4 PACKAGING HALL (CLG, GAS HEAT) | 70/3 | 46 | 46 | 70/3 | RTU-5 PACKAGING HALL (CLG, GAS HEAT) | A | 2 |
| 3 | B | " |   | 46 | 46 |   | " | B | 4 |
| 5 | C | " |   | 46 | 46 |   | " | C | 6 |
| 7 | A | LINE 1 PACKER | 50/3 | 38 | 38 | 50/3 | LINE 2 PACKER | A | 8 |
| 9 | B | " |   | 38 | 38 |   | " | B | 10 |
| 11 | C | " |   | 38 | 38 |   | " | C | 12 |
| 13 | A | SPIRAL FREEZER FANS | 70/3 | 52 | 44 | 60/3 | HOT WATER BOOSTER | A | 14 |
| 15 | B | " |   | 52 | 44 |   | " | B | 16 |
| 17 | C | " |   | 52 | 44 |   | " | C | 18 |
| 19 | A | DOCK LEVELERS 1-6 | 30/3 | 18 | 16 | 30/3 | PACKAGING CONVEYORS | A | 20 |
| 21 | B | " |   | 18 | 16 |   | " | B | 22 |
| 23 | C | " |   | 18 | 16 |   | " | C | 24 |
| 25 | A | SPACE |   |   |   |   | SPACE | A | 26 |
| 27 | B | SPACE |   |   |   |   | SPACE | B | 28 |
| 29 | C | SPACE |   |   |   |   | SPACE | C | 30 |
| 31 | A | SPACE |   |   |   |   | SPACE | A | 32 |
| 33 | B | SPACE |   |   |   |   | SPACE | B | 34 |
| 35 | C | SPACE |   |   |   |   | SPACE | C | 36 |
| 37 | A | SPACE |   |   |   |   | SPACE | A | 38 |
| 39 | B | SPACE |   |   |   |   | SPACE | B | 40 |
| 41 | C | SPACE |   |   |   |   | SPACE | C | 42 |

**Sheet: LP-1A**

| PANEL LP-1A |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 208Y/120 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 225 A bus, 225 A main, fed from T-1L |   |   |   |   |   |   |   |
| Location |   | Bldg 1, grid D5 |   |   |   |   |   |   |   |
| Revised |   | 03/2019 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | VA | VA | Trip/P | Load served | Ph | Ckt |
| 1 | A | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 1400 | 20/1 | LTG - RECEIVING | A | 2 |
| 3 | B | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 1400 | 20/1 | LTG - RECEIVING | B | 4 |
| 5 | C | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 1400 | 20/1 | LTG - RECEIVING | C | 6 |
| 7 | A | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 1100 | 20/1 | LTG - MACHINERY RM | A | 8 |
| 9 | B | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 1100 | 20/1 | LTG - BOILER RM | B | 10 |
| 11 | C | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 1100 | 20/1 | LTG - SHOP | C | 12 |
| 13 | A | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 2000 | 25/3 | TRUCK WASH WTR HTR 6 KW | A | 14 |
| 15 | B | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 2000 |   | " | B | 16 |
| 17 | C | DRY WHSE HIGH BAYS, 4 x 400 W MH | 20/1 | 1832 | 2000 |   | " | C | 18 |
| 19 | A | UNIT HEATER UH-1 10 KW | 40/3 | 3333 | 900 | 20/1 | RECEPT - RECEIVING OFFICE | A | 20 |
| 21 | B | " |   | 3333 | 360 | 20/1 | RECEPT - LAB SINK | B | 22 |
| 23 | C | " |   | 3333 | 540 | 20/1 | RECEPT - SHOP OFFICE | C | 24 |
| 25 | A | UNIT HEATER UH-2 10 KW | 40/3 | 3333 | 700 | 20/1 | DOOR OPER 1 | A | 26 |
| 27 | B | " |   | 3333 | 700 | 20/1 | DOOR OPER 2 | B | 28 |
| 29 | C | " |   | 3333 | 700 | 20/1 | DOOR OPER 3 | C | 30 |
| 31 | A | WATER HEATER 9 KW | 35/3 | 3000 | 2500 | 35/3 | AIR DRYER | A | 32 |
| 33 | B | " |   | 3000 | 2500 |   | " | B | 34 |
| 35 | C | " |   | 3000 | 2500 |   | " | C | 36 |
| 37 | A | RECEPT - WAREHOUSE | 20/1 | 720 |   |   | SPACE | A | 38 |
| 39 | B | RECEPT - MACHINERY RM WALL | 20/1 | 540 | 0 | 20/1 | SPARE | B | 40 |
| 41 | C | BOILER CONTROLS | 20/1 | 600 | 180 | 20/1 | RECEPT - ROOF | C | 42 |

**Sheet: PP-1B**

| PANEL PP-1B |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 240/120 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 225 A bus, 200 A main, fed from T-1H |   |   |   |   |   |   |   |
| Location |   | Bldg 1 Maintenance shop, grid G6 |   |   |   |   |   |   |   |
| Revised |   | 06/2019 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | Amps | Amps | Trip/P | Load served | Ph | Ckt |
| 1 | A | VERTICAL MILL 7-1/2 HP | 50/3 | 22 | 5 | 20/1 | RECEPT - TOOL CRIB | A | 2 |
| 3 | B | " |   | 22 | 0 | 20/1 | SPARE | B | 4 |
| 5 | C | " |   | 22 | 4 | 20/1 | RECEPT - PARTS RM | C | 6 |
| 7 | A | LATHE 5 HP | 30/3 | 15.2 | 8 | 20/1 | RECEPT - BATTERY CHGR | A | 8 |
| 9 | B | " |   | 15.2 | 0 | 20/1 | SPARE | B | 10 |
| 11 | C | " |   | 15.2 | 4 | 20/1 | RECEPT - COMPRESSOR RM | C | 12 |
| 13 | A | SHOP HOIST 3 HP | 20/3 | 9.6 | 5 | 20/1 | RECEPT - SHOP OFFICE | A | 14 |
| 15 | B | " |   | 9.6 | 0 | 20/1 | SPARE | B | 16 |
| 17 | C | " |   | 9.6 | 5 | 20/1 | RECEPT - SHOP OFFICE | C | 18 |
| 19 | A | PARTS WASHER 12 KW | 40/3 | 28.9 | 9.6 | 20/3 | SHOP EXHAUST FAN 3 HP | A | 20 |
| 21 | B | " |   | 28.9 | 9.6 |   | " | B | 22 |
| 23 | C | " |   | 28.9 | 9.6 |   | " | C | 24 |
| 25 | A | BAND SAW 2 HP | 15/3 | 6.8 | 3 | 20/1 | RECEPT - LOCKERS | A | 26 |
| 27 | B | " |   | 6.8 | 0 | 20/1 | SPARE | B | 28 |
| 29 | C | " |   | 6.8 | 3 | 20/1 | RECEPT - LOCKERS | C | 30 |
| 31 | A | SPACE |   |   | 6.8 | 15/3 | PIPE THREADER 2 HP | A | 32 |
| 33 | B | SPACE |   |   | 6.8 |   | " | B | 34 |
| 35 | C | SPACE |   |   | 6.8 |   | " | C | 36 |
| 37 | A | RECEPT - SHOP NORTH | 20/1 | 6 |   |   | SPACE | A | 38 |
| 39 | B | SPARE | 20/1 | 0 |   |   | SPACE | B | 40 |
| 41 | C | RECEPT - SHOP SOUTH | 20/1 | 6 | 2 | 20/1 | RECEPT - EXTERIOR | C | 42 |

**Sheet: RP-2**

| PANEL RP-2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 208Y/120 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 400 A bus, 350 A main, fed from T-2R |   |   |   |   |   |   |   |
| Location |   | Bldg 2, grid G10 |   |   |   |   |   |   |   |
| Revised |   | 01/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | VA | VA | Trip/P | Load served | Ph | Ckt |
| 1 | A | CU-1 OFFICE CONDENSING UNIT | 35/3 | 2520 | 5000 | 60/3 | QA LAB AUTOCLAVE 15 KW | A | 2 |
| 3 | B | " |   | 2520 | 5000 |   | " | B | 4 |
| 5 | C | " |   | 2520 | 5000 |   | " | C | 6 |
| 7 | A | CAFETERIA DISHWASHER 18 KW | 70/3 | 6000 | 4100 | 50/3 | LABEL ROOM PRINT LINE | A | 8 |
| 9 | B | " |   | 6000 | 4100 |   | " | B | 10 |
| 11 | C | " |   | 6000 | 4100 |   | " | C | 12 |
| 13 | A | RECEPT - OFFICES | 20/1 | 1100 | 0 | 20/1 | DOOR OPER 4 (OLD, REMOVED) | A | 14 |
| 15 | B | RECEPT - OFFICES | 20/1 | 1300 | 720 | 20/1 | RECEPT - PKG HALL | B | 16 |
| 17 | C | RECEPT - OFFICES | 20/1 | 1100 | 720 | 20/1 | RECEPT - PKG HALL | C | 18 |
| 19 | A | RECEPT - QA LAB | 20/1 | 900 | 720 | 20/1 | RECEPT - PKG HALL | A | 20 |
| 21 | B | RECEPT - QA LAB | 20/1 | 1250 | 850 | 20/1 | VFD ROOM FAN | B | 22 |
| 23 | C | RECEPT - QA LAB | 20/1 | 900 | 720 | 20/1 | RECEPT - DOCK | C | 24 |
| 25 | A | COPIERS | 20/1 | 1200 | 720 | 20/1 | RECEPT - DOCK | A | 26 |
| 27 | B | COFFEE / BREAK RM | 20/1 | 1500 | 500 | 20/1 | DOCK SCALE | B | 28 |
| 29 | C | SPACE |   |   |   |   | SPACE | C | 30 |
| 31 | A | LAB OVEN 12 KW | 45/3 | 4000 |   |   | SPACE | A | 32 |
| 33 | B | " |   | 4000 |   |   | SPACE | B | 34 |
| 35 | C | " |   | 4000 |   |   | SPACE | C | 36 |
| 37 | A | SIGN LTG | 20/1 | 600 |   |   | SPACE | A | 38 |
| 39 | B | RECEPT - MEZZ STAIR | 20/1 | 360 |   |   | SPACE | B | 40 |
| 41 | C | PA / CLOCKS | 20/1 | 300 |   |   | SPACE | C | 42 |

**Sheet: LP-2L**

| PANEL LP-2L |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 480Y/277 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 125 A bus, fed from 125 A breaker in SWBD-2 |   |   |   |   |   |   |   |
| Location |   | Bldg 2, grid G9 |   |   |   |   |   |   |   |
| Revised |   | 08/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | VA | VA | Trip/P | Load served | Ph | Ckt |
| 1 | A | PKG HALL LTG, NORTH | 20/1 | 3300 | 3300 | 20/1 | PKG HALL LTG, SOUTH | A | 2 |
| 3 | B | PROCESS HALL LTG, NORTH | 20/1 | 3100 | 3100 | 20/1 | PROCESS HALL LTG, SOUTH | B | 4 |
| 5 | C | SHIPPING DOCK LTG | 20/1 | 2600 | 2400 | 20/1 | HARDENING / COOLER LTG | C | 6 |
| 7 | A | PKG CORRIDOR LTG | 20/1 | 1250 | 2700 | 20/1 | OFFICE LTG | A | 8 |
| 9 | B | QA LAB LTG | 20/1 | 1500 | 1200 | 20/1 | RESTROOMS / LOCKERS LTG | B | 10 |
| 11 | C | EXTERIOR WALL PACKS | 20/1 | 900 | 1600 | 20/1 | PARKING POLES | C | 12 |
| 13 | A | SPARE | 20/1 | 0 | 0 | 20/1 | SPARE | A | 14 |
| 15 | B | SPARE | 20/1 | 0 |   |   | SPACE | B | 16 |
| 17 | C | SPACE |   |   |   |   | SPACE | C | 18 |
| 19 | A | SPACE |   |   |   |   | SPACE | A | 20 |
| 21 | B | SPACE |   |   |   |   | SPACE | B | 22 |
| 23 | C | SPACE |   |   |   |   | SPACE | C | 24 |

**Sheet: ELP**

| PANEL ELP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 208Y/120 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 100 A bus, 100 A main, fed from T-E through ATS-E |   |   |   |   |   |   |   |
| Location |   | Bldg 2 corridor, grid E11 |   |   |   |   |   |   |   |
| Revised |   | 08/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | VA | VA | Trip/P | Load served | Ph | Ckt |
| 1 | A | EGRESS LTG, PKG HALL | 20/1 | 960 | 960 | 20/1 | EGRESS LTG, PROCESS HALL | A | 2 |
| 3 | B | EGRESS LTG, OFFICES / STAIRS | 20/1 | 820 | 240 | 20/1 | EXIT SIGNS, BLDG 2 | B | 4 |
| 5 | C | EGRESS LTG, DOCK / COOLERS | 20/1 | 740 | 480 | 20/1 | EGRESS LTG, EXTERIOR DISCHARGE | C | 6 |
| 7 | A | FIRE ALARM CONTROL PANEL (RED, LOCKED) | 20/1 | 900 | 1100 | 20/1 | EGRESS LTG, BLDG 1 | A | 8 |
| 9 | B | SPACE |   |   |   |   | SPACE | B | 10 |
| 11 | C | SPACE |   |   |   |   | SPACE | C | 12 |
| 13 | A | SPACE |   |   |   |   | SPACE | A | 14 |
| 15 | B | SPACE |   |   |   |   | SPACE | B | 16 |
| 17 | C | SPACE |   |   |   |   | SPACE | C | 18 |
| 19 | A | SPACE |   |   |   |   | SPACE | A | 20 |
| 21 | B | SPACE |   |   |   |   | SPACE | B | 22 |
| 23 | C | SPACE |   |   |   |   | SPACE | C | 24 |
| 25 | A | SPACE |   |   |   |   | SPACE | A | 26 |
| 27 | B | SPACE |   |   |   |   | SPACE | B | 28 |
| 29 | C | SPACE |   |   |   |   | SPACE | C | 30 |

**Sheet: SDP**

| PANEL SDP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 480Y/277 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 225 A bus, fed from ATS-S, 225 A |   |   |   |   |   |   |   |
| Location |   | Bldg 2 Electrical room, grid E11 |   |   |   |   |   |   |   |
| Revised |   | 08/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | Amps | Amps | Trip/P | Load served | Ph | Ckt |
| 1 | A | COOLER 2 EVAPORATOR FANS | 40/3 | 24 | 38 | 60/3 | STARTER CULTURE ROOM AHU | A | 2 |
| 3 | B | " |   | 24 | 38 |   | " | B | 4 |
| 5 | C | " |   | 24 | 38 |   | " | C | 6 |
| 7 | A | PASTEURIZED SILO AGITATORS | 50/3 | 30 | 22 | 40/3 | STARTER TANK PUMPS | A | 8 |
| 9 | B | " |   | 30 | 22 |   | " | B | 10 |
| 11 | C | " |   | 30 | 22 |   | " | C | 12 |
| 13 | A | BOILER 2 PACKAGE | 40/3 | 21 | 24 | 45/3 | T-S, 30 KVA TO SRP | A | 14 |
| 15 | B | " |   | 21 | 24 |   | " | B | 16 |
| 17 | C | " |   | 21 | 24 |   | " | C | 18 |
| 19 | A | SPACE |   |   |   |   | SPACE | A | 20 |
| 21 | B | SPACE |   |   |   |   | SPACE | B | 22 |
| 23 | C | SPACE |   |   |   |   | SPACE | C | 24 |
| 25 | A | SPACE |   |   |   |   | SPACE | A | 26 |
| 27 | B | SPACE |   |   |   |   | SPACE | B | 28 |
| 29 | C | SPACE |   |   |   |   | SPACE | C | 30 |

**Sheet: SRP**

| PANEL SRP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service |   | 208Y/120 V, 3 PH, 4 W, 60 Hz |   |   |   |   |   |   |   |
| Bus / main |   | 100 A bus, 100 A main, fed from T-S |   |   |   |   |   |   |   |
| Location |   | Bldg 2 Electrical room, grid E11 |   |   |   |   |   |   |   |
| Revised |   | 08/2025 |   |   |   |   |   |   |   |
| Ckt | Ph | Load served | Trip/P | VA | VA | Trip/P | Load served | Ph | Ckt |
| 1 | A | COOLER CONTROLS | 20/1 | 900 | 720 | 20/1 | PHONE SYSTEM | A | 2 |
| 3 | B | TANK FARM PLC | 20/1 | 800 | 1400 | 20/1 | MAIN SERVER ROOM A | B | 4 |
| 5 | C | STARTER RM INSTRUMENTS | 20/1 | 900 | 1400 | 20/1 | MAIN SERVER ROOM B | C | 6 |
| 7 | A | QA LAB REFRIGERATORS | 20/1 | 850 | 600 | 20/1 | GATE / SECURITY | A | 8 |
| 9 | B | BOILER 2 CONTROLS | 20/1 | 500 | 900 | 20/1 | EXIST CULTURE FREEZER | B | 10 |
| 11 | C | SPACE |   |   |   |   | SPACE | C | 12 |
| 13 | A | SPACE |   |   |   |   | SPACE | A | 14 |
| 15 | B | SPACE |   |   |   |   | SPACE | B | 16 |
| 17 | C | SPACE |   |   |   |   | SPACE | C | 18 |
| 19 | A | SPACE |   |   |   |   | SPACE | A | 20 |
| 21 | B | SPACE |   |   |   |   | SPACE | B | 22 |
| 23 | C | SPACE |   |   |   |   | SPACE | C | 24 |

## 05\_load\_recorder\_2026-02-09\_to\_03-10.csv

[Open the file](inputs/05_load_recorder_2026-02-09_to_03-10.csv) · CSV table, 384 KB

| Malletts Bay Creameries - Flynn Ave | Feeder load survey | 7 recorders, 3 CTs each |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interval | 15 min average, amps | Panels left as found, plant on normal two-shift schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Installed by | J. Ramos | Downloaded 03/11/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Timestamp | DP-1A IA | DP-1A IB | DP-1A IC | DP-2A IA | DP-2A IB | DP-2A IC | DP-2B IA | DP-2B IB | DP-2B IC | LP-1A IA | LP-1A IB | LP-1A IC | PP-1B IA | PP-1B IB | PP-1B IC |
| 2026-02-09 00:00 | 123.2 | 136.6 | 131.6 | 187.5 | 171.2 | 173.9 | 71.5 | 70.4 | 77.9 | 117.9 | 109.0 | 109.1 | 10.9 | 11.2 | 11.7 |
| 2026-02-09 00:15 | 125.0 | 138.7 | 132.7 | 183.6 | 167.1 | 171.0 | 75.0 | 73.3 | 80.9 | 119.7 | 110.9 | 110.8 | 10.3 | 10.9 | 11.5 |
| 2026-02-09 00:30 | 120.9 | 134.4 | 128.3 | 185.4 | 169.6 | 172.2 | 73.1 | 72.4 | 79.5 | 115.7 | 107.2 | 107.1 | 9.6 | 10.8 | 11.6 |
| 2026-02-09 00:45 | 125.4 | 138.9 | 133.3 | 186.8 | 170.0 | 173.0 | 69.7 | 68.9 | 75.6 | 115.9 | 108.3 | 108.0 | 10.5 | 10.9 | 11.5 |
| 2026-02-09 01:00 | 125.0 | 139.5 | 132.8 | 194.0 | 176.5 | 180.6 | 69.7 | 68.3 | 75.2 | 116.8 | 108.0 | 107.9 | 10.7 | 10.6 | 11.8 |
| 2026-02-09 01:15 | 122.2 | 135.8 | 130.2 | 189.0 | 171.8 | 176.0 | 72.7 | 71.1 | 78.8 | 113.0 | 104.1 | 104.8 | 11.0 | 11.2 | 12.0 |
| 2026-02-09 01:30 | 128.0 | 142.4 | 136.2 | 187.4 | 170.3 | 174.0 | 71.2 | 69.1 | 77.1 | 106.9 | 100.2 | 98.2 | 10.7 | 10.1 | 11.8 |
| 2026-02-09 01:45 | 120.4 | 133.0 | 127.4 | 186.1 | 168.9 | 172.7 | 70.1 | 68.6 | 76.5 | 111.3 | 103.2 | 102.7 | 10.2 | 10.6 | 11.6 |
| 2026-02-09 02:00 | 120.4 | 133.2 | 127.5 | 188.8 | 171.9 | 174.9 | 74.5 | 72.8 | 80.6 | 112.4 | 104.0 | 104.0 | 10.8 | 11.4 | 11.9 |
| 2026-02-09 02:15 | 124.2 | 137.8 | 131.5 | 190.3 | 173.8 | 177.0 | 70.1 | 67.7 | 75.3 | 115.5 | 107.5 | 106.9 | 11.5 | 10.5 | 11.7 |
| 2026-02-09 02:30 | 125.0 | 139.4 | 133.2 | 196.4 | 178.5 | 181.8 | 68.8 | 67.1 | 74.3 | 120.4 | 112.5 | 111.5 | 10.4 | 11.0 | 11.8 |
| 2026-02-09 02:45 | 123.9 | 137.6 | 131.9 | 198.3 | 180.7 | 183.8 | 67.8 | 65.8 | 72.9 | 118.7 | 109.3 | 109.4 | 12.2 | 11.3 | 12.4 |
| 2026-02-09 03:00 | 122.7 | 135.3 | 129.4 | 197.0 | 179.3 | 182.4 | 73.0 | 71.7 | 78.8 | 118.4 | 109.9 | 109.7 | 11.4 | 11.7 | 12.6 |
| 2026-02-09 03:15 | 115.8 | 127.2 | 121.9 | 196.1 | 177.5 | 181.9 | 69.5 | 68.1 | 75.9 | 120.0 | 111.1 | 111.1 | 10.4 | 11.8 | 12.2 |
| 2026-02-09 03:30 | 119.3 | 132.8 | 127.0 | 199.4 | 182.1 | 185.4 | 70.1 | 69.0 | 75.9 | 116.0 | 107.4 | 106.3 | 10.6 | 10.5 | 11.9 |
| 2026-02-09 03:45 | 118.8 | 131.8 | 126.4 | 195.2 | 177.5 | 181.5 | 69.1 | 67.6 | 75.1 | 113.7 | 105.9 | 105.4 | 10.2 | 10.8 | 11.3 |
| 2026-02-09 04:00 | 117.2 | 130.2 | 124.7 | 203.6 | 185.0 | 188.8 | 69.7 | 67.6 | 74.9 | 110.5 | 103.0 | 101.6 | 10.6 | 11.0 | 11.6 |
| 2026-02-09 04:15 | 114.4 | 127.2 | 121.7 | 203.5 | 185.1 | 189.0 | 68.0 | 66.8 | 73.6 | 109.6 | 101.7 | 101.1 | 10.2 | 10.8 | 11.6 |
| 2026-02-09 04:30 | 116.0 | 128.3 | 123.2 | 199.5 | 181.2 | 184.7 | 68.0 | 67.0 | 73.5 | 113.7 | 105.9 | 105.1 | 11.2 | 10.7 | 12.1 |
| 2026-02-09 04:45 | 119.6 | 132.8 | 126.9 | 191.1 | 174.1 | 177.4 | 70.5 | 69.7 | 76.4 | 118.6 | 110.1 | 109.6 | 11.1 | 12.0 | 12.3 |
| 2026-02-09 05:00 | 166.8 | 185.8 | 177.8 | 316.9 | 287.6 | 293.7 | 115.8 | 114.3 | 126.0 | 145.3 | 134.9 | 133.7 | 10.9 | 11.1 | 12.0 |
| 2026-02-09 05:15 | 171.3 | 190.4 | 181.7 | 304.6 | 277.4 | 282.5 | 120.3 | 118.3 | 130.5 | 151.7 | 141.4 | 140.2 | 11.0 | 11.3 | 11.5 |
| 2026-02-09 05:30 | 176.6 | 196.2 | 187.5 | 301.1 | 273.8 | 278.8 | 129.4 | 126.0 | 139.0 | 151.7 | 141.6 | 140.3 | 10.3 | 11.0 | 11.9 |
| 2026-02-09 05:45 | 170.7 | 190.3 | 182.4 | 291.4 | 265.5 | 270.6 | 132.1 | 128.6 | 142.8 | 157.8 | 146.4 | 145.5 | 10.3 | 10.6 | 11.7 |
| 2026-02-09 06:00 | 161.1 | 178.5 | 170.5 | 301.6 | 275.2 | 279.7 | 132.7 | 130.0 | 143.6 | 151.0 | 139.9 | 139.9 | 24.7 | 26.0 | 27.3 |
| 2026-02-09 06:15 | 168.7 | 187.6 | 179.4 | 293.3 | 267.6 | 272.2 | 130.8 | 128.5 | 141.9 | 148.7 | 138.1 | 137.7 | 23.8 | 25.5 | 26.7 |
| 2026-02-09 06:30 | 178.2 | 197.8 | 189.4 | 292.4 | 266.6 | 271.4 | 127.6 | 125.4 | 138.4 | 150.8 | 140.6 | 139.8 | 25.0 | 25.4 | 27.1 |
| 2026-02-09 06:45 | 179.3 | 199.6 | 190.7 | 298.8 | 272.1 | 277.5 | 128.4 | 126.2 | 139.6 | 146.7 | 136.4 | 135.6 | 23.1 | 23.8 | 26.2 |
| 2026-02-09 07:00 | 180.0 | 200.2 | 191.6 | 281.1 | 256.1 | 261.3 | 122.3 | 119.6 | 132.3 | 153.7 | 143.3 | 141.8 | 62.8 | 65.0 | 70.2 |
| 2026-02-09 07:15 | 185.2 | 206.3 | 197.2 | 283.5 | 258.0 | 262.2 | 124.4 | 122.1 | 134.6 | 149.9 | 139.9 | 138.5 | 62.0 | 63.4 | 68.3 |
| 2026-02-09 07:30 | 184.4 | 204.6 | 195.7 | 282.1 | 257.0 | 261.4 | 123.7 | 120.7 | 134.1 | 150.1 | 139.0 | 139.0 | 64.4 | 65.3 | 70.6 |
| 2026-02-09 07:45 | 183.3 | 203.5 | 195.0 | 284.5 | 259.8 | 263.8 | 117.7 | 115.3 | 127.1 | 150.5 | 140.3 | 138.7 | 63.9 | 64.8 | 70.6 |
| 2026-02-09 08:00 | 182.7 | 202.5 | 193.7 | 285.4 | 259.9 | 265.0 | 121.2 | 118.0 | 130.5 | 145.1 | 135.1 | 134.5 | 62.6 | 64.0 | 68.8 |
| 2026-02-09 08:15 | 171.9 | 190.6 | 182.0 | 288.7 | 262.9 | 267.5 | 118.9 | 115.9 | 128.2 | 143.4 | 133.5 | 132.3 | 63.6 | 64.7 | 70.1 |
| 2026-02-09 08:30 | 165.2 | 183.2 | 174.9 | 302.6 | 275.6 | 281.1 | 121.1 | 119.0 | 131.5 | 143.8 | 133.9 | 132.7 | 65.1 | 66.1 | 71.8 |
| 2026-02-09 08:45 | 167.4 | 186.8 | 178.9 | 307.2 | 279.1 | 285.1 | 122.0 | 118.9 | 131.3 | 142.2 | 132.0 | 132.0 | 63.0 | 64.2 | 69.3 |
| 2026-02-09 09:00 | 171.5 | 189.5 | 181.4 | 305.9 | 278.5 | 283.5 | 124.2 | 121.9 | 134.3 | 139.8 | 130.0 | 129.4 | 66.2 | 67.9 | 73.2 |
| 2026-02-09 09:15 | 174.5 | 193.2 | 185.1 | 299.3 | 272.4 | 277.3 | 121.2 | 118.8 | 131.6 | 138.7 | 128.9 | 128.4 | 65.4 | 67.0 | 72.2 |
| 2026-02-09 09:30 | 163.3 | 181.2 | 172.6 | 302.3 | 275.2 | 280.6 | 124.6 | 122.0 | 134.8 | 138.3 | 129.1 | 126.9 | 63.2 | 65.1 | 69.7 |
| 2026-02-09 09:45 | 170.7 | 190.1 | 182.3 | 293.3 | 267.1 | 271.6 | 124.7 | 121.9 | 134.8 | 135.2 | 126.0 | 125.3 | 62.9 | 64.5 | 70.1 |
| 2026-02-09 10:00 | 176.9 | 195.8 | 187.4 | 300.6 | 273.2 | 279.0 | 121.2 | 119.1 | 131.5 | 131.5 | 122.3 | 121.3 | 66.0 | 66.3 | 72.2 |
| 2026-02-09 10:15 | 178.1 | 198.0 | 189.6 | 312.9 | 284.2 | 290.7 | 123.6 | 121.2 | 133.7 | 136.1 | 126.4 | 126.1 | 66.2 | 67.3 | 72.9 |
| 2026-02-09 10:30 | 178.6 | 198.4 | 189.0 | 315.6 | 287.2 | 293.2 | 122.4 | 119.9 | 132.5 | 135.2 | 126.5 | 125.4 | 65.0 | 66.8 | 72.2 |
| 2026-02-09 10:45 | 177.9 | 197.9 | 189.6 | 315.7 | 287.1 | 293.4 | 122.0 | 119.7 | 132.2 | 133.5 | 124.1 | 123.7 | 63.5 | 64.9 | 69.9 |
| 2026-02-09 11:00 | 172.6 | 191.8 | 183.1 | 301.6 | 274.3 | 279.8 | 123.7 | 120.7 | 133.8 | 138.3 | 128.9 | 128.0 | 64.7 | 66.7 | 71.6 |
| 2026-02-09 11:15 | 175.2 | 194.4 | 186.9 | 302.0 | 274.6 | 280.9 | 116.7 | 114.1 | 126.1 | 138.5 | 128.7 | 127.7 | 64.2 | 66.0 | 71.5 |
| 2026-02-09 11:30 | 182.8 | 202.8 | 193.8 | 312.6 | 284.0 | 290.3 | 117.6 | 114.8 | 127.6 | 138.8 | 129.1 | 128.2 | 63.3 | 65.7 | 70.5 |
| 2026-02-09 11:45 | 180.5 | 200.2 | 192.2 | 316.8 | 287.8 | 294.3 | 116.7 | 114.5 | 126.5 | 138.9 | 129.6 | 128.1 | 50.8 | 51.9 | 55.7 |
| 2026-02-09 12:00 | 175.7 | 195.1 | 187.2 | 317.3 | 288.5 | 294.2 | 120.1 | 117.0 | 130.2 | 135.6 | 126.3 | 125.3 | 49.8 | 51.9 | 55.0 |
| 2026-02-09 12:15 | 178.5 | 198.4 | 190.0 | 318.8 | 289.7 | 295.7 | 121.3 | 117.9 | 130.7 | 134.2 | 124.9 | 123.8 | 50.4 | 51.2 | 55.3 |
| 2026-02-09 12:30 | 175.2 | 194.2 | 186.0 | 323.0 | 294.0 | 300.0 | 119.2 | 117.1 | 129.0 | 134.7 | 124.5 | 124.4 | 63.6 | 64.5 | 70.0 |
| 2026-02-09 12:45 | 174.5 | 194.3 | 185.6 | 317.2 | 288.7 | 294.3 | 117.6 | 115.4 | 127.6 | 140.5 | 130.5 | 130.1 | 66.3 | 69.2 | 73.7 |
| 2026-02-09 13:00 | 173.3 | 192.9 | 184.4 | 305.2 | 277.5 | 283.1 | 114.2 | 111.0 | 122.8 | 139.9 | 130.2 | 129.3 | 65.1 | 67.6 | 72.9 |
| 2026-02-09 13:15 | 173.3 | 192.7 | 184.9 | 302.7 | 275.9 | 280.7 | 112.0 | 110.4 | 121.5 | 146.0 | 135.1 | 135.1 | 69.4 | 72.0 | 77.0 |
| 2026-02-09 13:30 | 173.3 | 191.6 | 183.2 | 296.6 | 269.5 | 275.4 | 111.0 | 108.5 | 120.2 | 147.5 | 137.1 | 136.3 | 68.6 | 70.1 | 75.5 |
| 2026-02-09 13:45 | 173.0 | 192.1 | 184.1 | 306.0 | 278.7 | 283.2 | 111.2 | 108.2 | 119.5 | 153.9 | 142.9 | 141.6 | 66.5 | 67.8 | 73.4 |

… (2,825 more rows and more columns in the original file)

## 06\_E-001\_one-line\_rev7.pdf

[Open the file](inputs/06_E-001_one-line_rev7.pdf) · PDF, 6 KB

```
MALLETTS BAY CREAMERIES, INC.
Flynn Avenue Plant, Burlington VT
ONE-LINE, NORMAL AND STANDBY POWER
DWG E-001    REV 7    12/2025    SCALE NONE
12.47 kV UTILITY
T-1
1000 kVA, 5.75 %Z
12.47 kV - 480 V
delta - delta, 3 W
UNGROUNDED, GND DETECTOR GD-1
1968. Max demand 12 mo: 561 kW
12.47 kV UTILITY
T-2
1500 kVA, 5.75 %Z
12.47 kV - 480Y/277 V
delta - wye, 4 W
SOLIDLY GROUNDED
1997. Max demand 12 mo: 811 kW
SWBD-1
480 V, 3 PH, 3 W, 1600 A (Bldg 1)
SWBD-2
480Y/277 V, 3 PH, 4 W, 2000 A (Bldg 2)
600 A
MCC-1
480 V 3 W
Refrigeration
Bucket 6D spare
400 A
DP-1A
480 V 3 W
400 A
125 A
T-1L
75 kVA
480 - 208Y/120 V
LP-1A
208Y/120 V 4 W
125 A
T-1H
75 kVA
480 - 240/120 V
3 PH 4 W delta
PP-1B
240/120 V 3 PH 4 W
ES-1, ES-2
NH3 E-STOP PB
ES-1/2 shunt trip MCC-1 feeder
breaker. All of MCC-1 drops.
600 A
DP-2A
480Y/277 V 4 W
600 A
400 A
DP-2B
480Y/277 V 4 W
400 A
125 A
LP-2L
480Y/277 V 4 W
Lighting
175 A
T-2R
112.5 kVA
480 - 208Y/120 V
RP-2
208Y/120 V 4 W
60 A
225 A
Cubicle 9: space for one
225 A frame, bolt-in. SWBD-2
bus must be dead to fit it.
ATS-E
60 A
N
E
ATS-S
225 A
N
E
G-1
GEN
150 kW / 187.5 kVA
natural gas, 0.8 PF
480Y/277 V, 4 W
2019
225 A
GENERATOR DISTRIBUTION
T-E
30 kVA
480 - 208Y/120 V
ELP
208Y/120 V, 100 A
Emergency
SDP
480Y/277 V, 225 A
Optional standby
T-S
30 kVA
480 - 208Y/120 V
SRP
208Y/120 V, 100 A
Optional standby
SHORT-CIRCUIT STUDY SUMMARY (3 PH BOLTED, RMS SYM), STUDY 23-118, NOV 2023
BUS
VOLTS
kA
BUS
VOLTS
kA
SWBD-1
480
22.4
SWBD-2
480
33.6
MCC-1
480
20.9
DP-2A
480
26.1
DP-1A
480
17.8
DP-2B
480
11.9
LP-1A
208
4.7
LP-2L
480
14.2
PP-1B
240
4.1
RP-2
208
6.9
SDP
480
15.2
ELP
208
2.6
SRP
208
2.5
NOTES
1. DP-2B is fed by 410 ft of 2 sets 3/0 from SWBD-2.
2. Transformer taps at nominal. Dry types 480 V primary, 150 C rise.
3. ATS-E serves Article 700 loads, ATS-S serves Article 702 loads. G-1 starts on loss of SWBD-2 normal.
4. Ammonia compressors C-1 to C-4, condenser and pumps are on MCC-1 only. MCC-1 has no standby source.
5. SWBD-1 has no spare breakers and no spaces.
6. SWBD-2 main bus outage is by plant shutdown only.
REVISIONS
7   12/2025   SWBD-2 cubicle 9 cleared, old T-2W removed
6   01/2024   Study 23-118 values added
5   08/2021   DP-2B feeder replaced
4   10/2019   G-1, ATS-E, ATS-S, SDP, SRP, ELP added
3   05/1997   Building 2 addition, T-2 and SWBD-2
```

## 07\_E-101\_plan\_panels\_and\_requests.pdf

[Open the file](inputs/07_E-101_plan_panels_and_requests.pdf) · PDF, 7 KB

```
MALLETTS BAY CREAMERIES, INC.
Flynn Avenue Plant, Burlington VT
KEY PLAN: PANELS AND OPEN REQUESTS
DWG E-101    REV 2    04/10/2026    SCALE NTS
1
2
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
13
14
A
B
C
D
E
F
G
H
I
J
K
L
M
AMMONIA MACHINERY ROOM
COMPRESSOR / BOILER ROOM
DRY WAREHOUSE / RECEIVING
CIP ROOM
MAINTENANCE SHOP
PROCESS HALL
QA LAB / ELEC / PILOT
BREAK / OFFICES
HARDENING
PACKAGING HALL
SHIPPING DOCK
BUILDING 1 (1968)
BUILDING 2 (1997)
DP-1A
LP-1A
PP-1B
DP-2A
DP-2B
RP-2
LP-2L
ELP
SDP/SRP
MCC-1
F-6
0388
CP-3
0391
PAL-2
0394
ST-2
0396
H-4
0399
CIP-2
0401
BZ-2
0402
AC-3
0404, 0407
EF-9, NDP-1
0405
LTG-W
0409
LTG-M
0410
EBU-1 to 4
0411
QF-1, INC-1/2
0413
AC-N, UPS-N
0414, 0415
BENCHES
0416
W-2
0417
EV-1 to 4
0419
BREAK ROOM
0420
P-14
0421
DD-4 to 6
0422
HT-3/4
0424
BF-1
0425
DATA
0426
VI-4
0427
SYMBOLS
existing panel
open request, last four digits of WR No.
Column bays are 30 ft east-west and 20 ft north-south. Locations approximate, from WR grid references.
```

## 08\_site\_walk\_notes\_2026-04-09.docx

[Open the file](inputs/08_site_walk_notes_2026-04-09.docx) · Word document, 37 KB

#### Site walk, open electrical WRs

J. Ramos, electrical foreman. Walked 4/8 and 4/9/2026. Covers opened by me and Dave, meter is the Fluke 87, cal due 9/26.

##### Panels

| **Panel** | **L-L volts (AB / BC / CA)** | **L-N volts (A / B / C)** | **What I saw**                                                                                                                          |
|-----------|------------------------------|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| DP-1A     | 483 / 481 / 484              | no neutral                | Three 3-pole spaces, 26-28-30, 31-33-35, 38-40-42. All good.                                                                            |
| DP-2A     | 482 / 482 / 481              | 278 / 278 / 277           | Spare 100/3 at 14-16-18 is a good breaker. 31-33-35 shows as space but the stabs are burned, do not use. 19, 20 and 37 spaces are fine. |
| DP-2B     | 479 / 478 / 479              | 277 / 276 / 276           | Plenty of space on the bottom half.                                                                                                     |
| LP-1A     | 208 / 207 / 208              | 120 / 120 / 121           | One space (38) and the spare at 40. Otherwise full.                                                                                     |
| PP-1B     | 242 / 241 / 242              | 121 / 209 / 121           | Space at 31-33-35 and at 38-40. The five 20 A spares were set in 2019 when the shop was going to be rewired, never had wire on them.    |
| RP-2      | 208 / 208 / 207              | 120 / 120 / 120           | 29, 30, 32, 34, 36, 38, 40, 42 open. 14 was the old door operator, wire is pulled out, breaker is fine to reuse.                        |
| LP-2L     | 481 / 481 / 480              | 278 / 277 / 277           | OK                                                                                                                                      |
| ELP       | 208 / 208 / 208              | 120 / 120 / 120           | 8 circuits in a 30 circuit can.                                                                                                         |
| SDP, SRP  | 480, 208                     | 277, 120                  | OK. SRP has 11 through 24 open.                                                                                                         |

##### Other

- AC-1 was loaded the whole time the recorders were on. Clamped it at 47 A each phase. It is at DP-1A 1-3-5 and starts from its own pressure switch.

- Dry warehouse metal halides: 4 fixtures per circuit, LP-1A 1 through 17 odd, nine circuits. They burn around the clock including when the recorder was on. Ballasts pull 458 W each. Wire to the first fixture in each circuit is \#12 and in good shape. Fixture rows are 12 long, three rows.

- Machinery room: ES-1 is at the north door, ES-2 at the compressor room door. Tested with refrigeration on 2/4, MCC-1 went dark like it should. LP-1A and DP-1A stayed up.

- Packaging corridor normal lights are on LP-2L 7, through a wall switch at the hall door. Nothing else lights that corridor.

- CIP-2 pad is about 50 ft of pipe from DP-1A and about 270 ft from DP-2B.

- ST-2 spot is about 90 ft from PP-1B through the existing sleeve at column 7.

- SWBD-2 cubicle 9: bus is there, needs the breaker kit. No way to do it live and I will not ask anybody to.

- Line 4 panel CP-4 is about 15 ft from where the valve island goes.

- No room at MCC-1 other than bucket 6D.

## 09\_priorities\_thread\_2026-04-10.eml

[Open the file](inputs/09_priorities_thread_2026-04-10.eml) · email, 3 KB

```
From: Sara Vega <svega@mallettsbaycreameries.com>
To: Ashley Watkins <awatkins@mallettsbaycreameries.com>
Cc: Anthony Roberts <aroberts@mallettsbaycreameries.com>, Gregory Mejia <gmejia@mallettsbaycreameries.com>, Emily Yang <eyang@mallettsbaycreameries.com>, Michael Hamilton <mhamilton@mallettsbaycreameries.com>, Aaron Santos <asantos@mallettsbaycreameries.com>
Date: Fri, 10 Apr 2026 16:52:00 -0400
Subject: RE: RE: Electrical WRs - what matters when

Ashley,

Thanks all. From my side:

Line 6 (filler, and the air to run it) and the homogenizer come first, those are sold volume. CIP-2 is in our written response to the state inspection and the date we gave them is June 1. The ammonia items are an audit finding with a May date. After that, the hardening room before the hot weather, and the palletizer.

Annual shutdown is confirmed, Saturday August 8 through Sunday August 16. There is no plant-wide outage before that and I will not approve one. Next after that is the week between Christmas and New Year.

Chargers: I would love to have them for the board on June 18, but not at the expense of anything that makes product.

Sara

Sara Vega
Plant Manager, Flynn Avenue
Malletts Bay Creameries, Inc.

-----Original Message-----
From: Emily Yang
Sent: Friday, April 10, 2026 2:15 PM
To: Ashley Watkins; Anthony Roberts; Gregory Mejia; Michael Hamilton; Aaron Santos
Cc: Sara Vega
Subject: RE: Electrical WRs - what matters when

QA freezer is the one I lose sleep over. The old one alarms twice a week.

Pilot kitchen: marketing pushed the gelato trial, first batch is now the week of September 14. I put June 15 on the WR so we would have the summer to play with the machine. It is still a priority 1 for me.

Emily

-----Original Message-----
From: Gregory Mejia
Sent: Friday, April 10, 2026 11:40 AM
To: Ashley Watkins; Anthony Roberts; Michael Hamilton; Emily Yang; Aaron Santos
Cc: Sara Vega
Subject: RE: Electrical WRs - what matters when

Palletizer: we had two back injuries on hand stacking since January, Aaron can give you the numbers. I need it by end of May.
Case packer: we can hand pack Line 6 for a few weeks if it comes to that, two extra people per shift.
Shrink tunnel: the 4-pack contract is for 40 packs a minute starting June 8. Slower does not work, the customer has a chargeback clause.

Greg

-----Original Message-----
From: Anthony Roberts
Sent: Friday, April 10, 2026 9:05 AM
To: Ashley Watkins; Gregory Mejia; Michael Hamilton; Emily Yang; Aaron Santos
Cc: Sara Vega
Subject: RE: Electrical WRs - what matters when

Please do not forget the air compressor. I entered one for it as well because I did not see Mike's. Plant runs short of air at 2 shifts now, with Line 6 we need the new one and cannot wait for the old one to die.
I do not need both running, the new one carries us with Line 6.

Anthony

-----Original Message-----
From: Ashley Watkins
Sent: Friday, April 10, 2026 8:31 AM
To: Anthony Roberts; Gregory Mejia; Michael Hamilton; Emily Yang; Aaron Santos
Cc: Sara Vega
Subject: Electrical WRs - what matters when

All, I have 26 open requests with your names on them and nearly everything is a 1 or a 2. Tell me what is real. Dates and why, please.

Ashley
```
