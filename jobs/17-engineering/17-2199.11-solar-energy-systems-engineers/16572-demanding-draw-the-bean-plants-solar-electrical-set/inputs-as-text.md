# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Climate\_design\_data\_KBFF.csv

[Open the file](inputs/Climate_design_data_KBFF.csv) · CSV table, 1 KB

| WRC Engineering climate design data |   |   |   |
|---|---|---|---|
| Station | Western Nebraska Regional Airport, Scottsbluff (KBFF), WMO 725660 |   |   |
| Elevation | 3957 | ft |   |
| Prepared | 2025-01-14 | for all Morrill / Scotts Bluff County work |   |
| Parameter | Value | Unit | Note |
| Heating dry bulb 99.6 % | -21.9 | deg C | annual |
| Heating dry bulb 99 % | -18.6 | deg C | annual |
| Extreme annual minimum dry bulb - mean | -26.8 | deg C | mean of yearly lows |
| Extreme annual minimum dry bulb - standard deviation | 4.4 | deg C |   |
| Extreme minimum dry bulb 5-year return | -30.0 | deg C |   |
| Extreme minimum dry bulb 10-year return | -32.5 | deg C |   |
| Extreme minimum dry bulb 20-year return | -35.0 | deg C |   |
| Extreme minimum dry bulb 50-year return | -38.2 | deg C |   |
| Record low | -41.1 | deg C | -42 F, Feb 1989 |
| Mean January low | -10.4 | deg C |   |
| Cooling dry bulb 0.4 % | 35.3 | deg C | annual |
| Cooling dry bulb 1 % | 33.6 | deg C | annual |
| Cooling dry bulb 2 % | 31.9 | deg C | annual |
| Extreme annual maximum dry bulb - mean | 39.2 | deg C |   |
| Record high | 42.8 | deg C |   |
| Soil temperature at 36 in. summer peak | 19 | deg C |   |
| Frost depth for footings | 42 | in. | county |

## Halden\_HP-62-US\_datasheet\_and\_manual\_extract.pdf

[Open the file](inputs/Halden_HP-62-US_datasheet_and_manual_extract.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Halden Power Conversion, Inc.  |  DS-HP62US-07 / IM-HP62US Rev. E
Page 1
HALDEN HP-62-US
Three-phase string inverter, 62.5 kVA  |  Data sheet DS-HP62US-07 and extracts from Installation Manual
IM-HP62US Rev. E
1. Data sheet
DC input
HP-62-US
Maximum system voltage
1000 V DC (inverter will not start above 1000 V; exceeding 1000 V voids
warranty)
MPPT range at full power
550 – 800 V
Operating range / start voltage
200 – 1000 V / 250 V
MPP trackers / inputs per tracker
6 (A to F) / 2
Maximum operating current per tracker
30 A
Maximum short-circuit current per tracker (Isc × 1.25)
40 A
Maximum recommended array power
94 kW DC STC
DC disconnect
Integrated, lockable, all inputs, 1000 V
Topology
Transformerless; functionally grounded array
DC arc-fault and ground-fault protection
Integrated (UL 1699B, UL 1741)
AC output
HP-62-US
Rated power / apparent power
62.5 kW / 62.5 kVA, continuous to 45 °C
Nominal voltage
480Y/277 V, 3-phase, 4-wire + ground
Maximum continuous output current
75.2 A
Maximum output fault current
96 A rms, 3 cycles
Maximum output overcurrent protection
125 A
Power factor range
0.8 leading to 0.8 lagging
Peak / CEC efficiency
98.6 % / 98.2 %
AC disconnect
Not included
General
Enclosure / temperature / altitude
Type 4X / −40 to 60 °C / 3000 m without derating
Size and weight
29 × 28 × 11 in. / 168 lb
Listings
UL 1741 incl. SB, IEEE 1547-2018, UL 1699B, CSA C22.2 No. 107.1
Communications
Modbus TCP, RS-485

--- page 2 of 2 ---
Halden Power Conversion, Inc.  |  DS-HP62US-07 / IM-HP62US Rev. E
Page 2
2. Extract, IM-HP62US section 5: DC connection
5.1  Trackers A to F are independent. Strings connected to the same tracker must have the same number of modules,
the same orientation, and the same shading through the day. Differences between trackers are allowed.
5.2  Two strings may be paralleled on one tracker without string fuses if the module maximum series fuse rating is 25
A or more. Do not use Y-connectors to add a third string.
5.3  Trackers may be left unused. Cap unused inputs and set the tracker to OFF in the commissioning menu.
5.4  Connectors: Type 4 compatible, 14 to 8 AWG, one conductor each.
3. Extract, IM-HP62US section 6: AC connection
6.1  Terminals L1, L2, L3, N and PE. Cu or Al, 8 AWG to 1/0 AWG, 75 °C, 150 lb-in. The neutral is used for voltage
reference only and carries less than 0.5 A. It must be connected.
6.2  Permitted connection to the grid:
Grid at inverter terminals
Permitted
480Y/277 V wye, solidly grounded neutral, neutral brought to inverter
Yes
480 V wye without neutral at inverter
No
480 V wye, resistance grounded
No
480 V delta, ungrounded
No
480 V delta, corner grounded or center-tap grounded
No
Any other voltage
No
The phase-to-ground voltage at each terminal must stay between 244 V and 305 V. Connection to a grid that is not
permitted will damage the line filter and is not covered by warranty. Where the site service is not permitted, an
isolation transformer supplied by others may be used. It must provide a solidly grounded wye to the inverters and be
rated for at least the sum of the inverter apparent power ratings. Autotransformers are not acceptable.
6.3  Each inverter requires its own overcurrent device and a disconnecting means within sight or lockable.
4. Extract, IM-HP62US section 9: Grid support functions
Function
Factory profile "IEEE1547-CatB"
Over-voltage 2 / over-voltage 1
120 % in 0.16 s / 110 % in 2 s
Under-voltage 1 / under-voltage 2
70 % in 10 s / 45 % in 0.16 s
Volt-var
Enabled. Dead band 98 to 102 %; 44 % absorbing at 108 %
Volt-watt
Enabled. Output limited from 100 % at 106 % of nominal, falling to 20 % at
110 %
Anti-islanding
Always active
Voltage measurement
At inverter AC terminals
All voltages as percent of 480 V line to line. Halden Power Conversion, Inc. Specifications apply to units with serial numbers beginning HU6.
```

## Meridian\_MH-545-72BF\_datasheet.pdf

[Open the file](inputs/Meridian_MH-545-72BF_datasheet.pdf) · PDF, 4 KB

```
Meridian Helio Modules  |  MH-DS-72BF-R4
Page 1
MERIDIAN HELIO   MH-545-72BF
144 half-cell bifacial mono PERC module, 545 W  |  Data sheet MH-DS-72BF-R4, US version
Electrical data
STC front only
BNPI (front 1000, rear 135 W/m²)
NMOT
Maximum power Pmax (W)
545
596
408
Voltage at Pmax Vmp (V)
41.80
41.75
38.95
Current at Pmax Imp (A)
13.04
14.28
10.48
Open-circuit voltage Voc (V)
49.65
49.75
46.90
Short-circuit current Isc (A)
13.92
15.24
11.22
Module efficiency
21.1 %
Other sizes in this series (for reference)
Model
Pmax
Vmp
Imp
Voc
Isc
MH-535-72BF
535
41.48
12.90
49.35
13.78
MH-540-72BF
540
41.64
12.97
49.50
13.85
MH-545-72BF
545
41.80
13.04
49.65
13.92
MH-550-72BF
550
41.96
13.11
49.80
14.00
Temperature ratings
Parameter
Value
NMOT
43 ± 2 °C
Temperature coefficient of Pmax
−0.35 % / °C
Temperature coefficient of Voc
−0.27 % / °C
Temperature coefficient of Vmp
−0.35 % / °C
Temperature coefficient of Isc
+0.048 % / °C
Limits and mechanical data
Item
Value
Maximum system voltage
1500 V DC (UL)
Maximum series fuse rating
30 A
Operating temperature
−40 to +85 °C
Bifaciality
70 ± 5 %
Dimensions / weight
2278 × 1134 × 35 mm / 70.5 lb
Output cable
12 AWG (4 mm²) PV wire, 1400 mm, Type 4 compatible connector
Certification
UL 61730, IEC 61215
Grounding
Frame, 8 marked holes, or listed racking bond clips
Tolerance of Voc and Isc ± 3 %. Ratings on the module label for use in circuit calculations on sites with rear-side exposure are the BNPI values.
Pallet label for shipment to Camp Clarke Bean Co.: 19 pallets, 31 pcs per pallet (589 pcs, incl. 13 spare).
```

## PCPPD\_PG-2026-014\_conditional\_approval\_2026-07-02.pdf

[Open the file](inputs/PCPPD_PG-2026-014_conditional_approval_2026-07-02.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PCPPD Form ENG-31  |  PG-2026-014  |  TL-5192
Page 1
PUMPKIN CREEK PUBLIC POWER DISTRICT
Engineering Department  |  1140 Railroad Avenue, Bridgeport, Nebraska 69336
July 2, 2026
Camp Clarke Bean Co.
Attn: Brandon Day, Plant Manager
8820 County Road 81, Bridgeport, NE 69336
Re: Parallel Generation Application PG-2026-014 – conditional approval
Account 30-4471-02, Meter 88 20417, Transformer location TL-5192
Brandon,
We finished the review of your application for a customer-owned solar facility at the plant. The District will approve
parallel operation of inverter-based generation with a total nameplate of 250 kVA AC (four 62.5 kVA inverters),
provided the conditions in Attachment A are met and the drawings in Attachment B are received and accepted. This
size is above the 25 kW net metering limit, so the account will be handled under a Parallel Generation and Purchase
Agreement. Rates and the agreement itself are coming to you separately from Member Accounts.
Our review used the application form and a description of the project. If the point of connection, the number of
inverters, or any equipment between our meter and the inverters is different from what was on the application, show it
on the one-line and point it out when you send the drawings. That does not restart the review as long as the
nameplate stays at or under 250 kVA.
Existing service at TL-5192
Item
Record
Service
480 V, three-phase, three-wire, metered at 480 V
Transformer bank
3 × 167 kVA single-phase pole-mounted, 7200/12470Y primary; 480 V secondary. Set 1981, units
replaced 2009.
Available fault current
26,800 A rms symmetrical, three-phase, at the customer gutter. Use this value for equipment ratings.
Assumes infinite primary and no motor contribution.
Metering
CT metering in District CT cabinet, outside north wall. District seal.
Number of services
One service per premises. The District will not set a second service or change the secondary voltage
or configuration of this bank for this project. The existing plant motors and switchboard depend on it.
Please send the drawing set to me by Friday, August 7, 2026 so we can hold a place on the fall witness-test
calendar. Service outages for tie-in work need ten working days of notice and are done Tuesday through Thursday.
Thanks,
Helen Rodriguez, P.E.
Distribution Engineer

--- page 2 of 2 ---
PCPPD Form ENG-31  |  PG-2026-014  |  TL-5192
Page 2
Attachment A – Conditions for parallel generation, 100 kVA to 1,000 kVA
A1.  Inverters shall be listed to UL 1741 Supplement SB and set to IEEE 1547-2018 Category B (voltage) and
Category III (ride-through) default settings. Volt-var and volt-watt functions shall be enabled at default settings.
Settings will be checked at the witness test.
A2.  The customer shall provide a utility disconnect: gang-operated, visible blade gap, lockable open, rated for the
voltage and current, and located outdoors within 10 feet of the District meter, accessible at all hours. A molded-case
circuit breaker, drawout breaker or inverter switch does not meet this condition. The disconnect may also serve as a
code-required disconnect if it is listed for that use.
A3.  The District will furnish a production meter and current transformers for all generation over 100 kVA. The
customer shall furnish and install the production CT cabinet and meter socket. Locate production metering on the
generation side of the utility disconnect and on the District side of any transformer the customer installs, so that
customer transformer losses are on the customer's side.
A4.  No customer conductor, tap, lug or device is permitted inside the District CT cabinet or on the line side of the
District CTs. Customer connections begin at the load terminals in the customer's own equipment.
A5.  The generating facility shall not be a source of ground current to the District's system or to the existing 480 V
service. Any customer transformer between the service and the generation shall present an ungrounded winding to
the service.
A6.  Placards: at the meter and at the utility disconnect, a permanent placard reading "PARALLEL GENERATION ON
SITE" with a diagram showing the location of every disconnect. Engraved or etched, not adhesive film.
A7.  The facility shall cease to energize the District's system within two seconds of loss of utility voltage. This will be
demonstrated by opening the utility disconnect at the witness test.
Attachment B – Drawings to be submitted
B1.  Single-line diagram from the District transformer to the PV modules, showing the existing service equipment,
point of connection, both meters, every disconnect and overcurrent device with its voltage, ampere and interrupting
rating, all transformers with kVA, voltages, winding connections, impedance and tap setting, and how each winding
and system is grounded.
B2.  PV source circuit (string) diagram with module and inverter data and maximum system voltage.
B3.  Panel schedules for any new panelboard.
B4.  Conductor and raceway schedule with lengths and calculated voltage drop.
B5.  Wording and location of placards and labels.
The State Electrical Division inspector will ask for the same set. One PDF set is enough for both of us.
```

## PCPPD\_demand\_history\_30-4471-02.csv

[Open the file](inputs/PCPPD_demand_history_30-4471-02.csv) · CSV table, 1 KB

| account | meter | billing\_month | peak\_kW\_15min | pf\_at\_peak | peak\_time | energy\_kWh |
|---|---|---|---|---|---|---|
| 30-4471-02 | 88 20417 | 2025-07 | 118.0 | 0.84 | 2025-07-22 10:15 | 28640 |
| 30-4471-02 | 88 20417 | 2025-08 | 131.5 | 0.84 | 2025-08-26 14:00 | 30110 |
| 30-4471-02 | 88 20417 | 2025-09 | 402.2 | 0.83 | 2025-09-24 16:30 | 118900 |
| 30-4471-02 | 88 20417 | 2025-10 | 438.0 | 0.83 | 2025-10-08 15:45 | 152470 |
| 30-4471-02 | 88 20417 | 2025-11 | 421.6 | 0.83 | 2025-11-05 11:30 | 139820 |
| 30-4471-02 | 88 20417 | 2025-12 | 296.4 | 0.84 | 2025-12-02 10:00 | 88240 |
| 30-4471-02 | 88 20417 | 2026-01 | 214.8 | 0.85 | 2026-01-14 13:15 | 61300 |
| 30-4471-02 | 88 20417 | 2026-02 | 206.1 | 0.85 | 2026-02-11 09:45 | 57980 |
| 30-4471-02 | 88 20417 | 2026-03 | 188.7 | 0.85 | 2026-03-10 10:30 | 52210 |
| 30-4471-02 | 88 20417 | 2026-04 | 162.3 | 0.84 | 2026-04-15 13:00 | 43160 |
| 30-4471-02 | 88 20417 | 2026-05 | 140.9 | 0.84 | 2026-05-12 11:15 | 35790 |
| 30-4471-02 | 88 20417 | 2026-06 | 226.4 | 0.84 | 2026-06-18 13:45 | 31020 |

## Prairie\_array\_layout\_L-1\_Rev2.dxf

[Open the file](inputs/Prairie_array_layout_L-1_Rev2.dxf) · CAD drawing (DXF), 205 KB

```
Drawing with 715 objects on the layers 0, Defpoints, MODULE, TABLE, PILE, TEXT, TRENCH, PAD, INVERTER, FENCE, DIM, RAIL, TITLE
Text in the drawing:
R1-T1
R1-T2
R1-T3
R1-T4
INV-1
ROW 1
R2-T1
R2-T2
R2-T3
R2-T4
INV-2
ROW 2
R3-T1
R3-T2
R3-T3
R3-T4
INV-3
ROW 3
R4-T1
R4-T2
R4-T3
R4-T4
INV-4
ROW 4
EQUIPMENT PAD 16 x 12 FT
RAIL SPUR (NP&W)
NORTH MOUTH OF SLEEVES, BY OTHERS
TRENCH, PAD TO SLEEVES, 428 LF ALONG CENTERLINE
190'
138'
100'
FENCE
SLIDE GATE
N
PRAIRIE RACKING SYSTEMS - ARRAY LAYOUT CC-0226, SHEET L-1, REV 2, 11 MAY 2026
DRAWN BY: ALEJANDRA GREEN      UNITS: FEET      PLAN VIEW, NORTH UP, MODULES FACE SOUTH

1. FIXED TILT 30 DEG, TWO MODULES HIGH IN PORTRAIT. 16 TABLES, EACH 2 x 18 = 36 MODULES. 4 TABLES PER ROW.
2. 576 MODULES MERIDIAN MH-545-72BF. 144 PER ROW.
3. ROW PITCH 24 FT. ON DEC 21 THE LOWER COURSE OF ROWS 2, 3 AND 4 IS PARTLY SHADED BY THE ROW IN FRONT
    BEFORE 9:40 AM AND AFTER 2:20 PM SOLAR TIME. THE UPPER COURSE STAYS CLEAR.
4. STRINGS SHOWN ON THE PROPOSAL: 1 TABLE COURSE = 1 STRING OF 18. VOC CHECKED AT -10 C (MEAN JANUARY LOW).
    RACKING IS NOT AFFECTED BY STRING LENGTH. WIRE MANAGEMENT CLIPS RUN THE FULL LENGTH OF EACH ROW.
    JUMPERS BETWEEN TABLES IN THE SAME ROW ARE ACCEPTABLE.
5. INVERTERS ON POSTS AT THE EAST END OF EACH ROW. ROW LENGTH, FIRST TO LAST MODULE: 280 FT.
6. CONDUCTOR LENGTH, INVERTER TO PAD (ONE WAY, INCLUDING RISES AND TAILS):
       INV-1  58 FT     INV-2  82 FT     INV-3  106 FT     INV-4  130 FT
7. TABLES BONDED WITH LISTED CLIPS. EACH ROW IS ELECTRICALLY CONTINUOUS. PILES ARE DRIVEN GALVANIZED STEEL.
```

## Proposal\_CC-0226\_sketch\_RevA.pdf

[Open the file](inputs/Proposal_CC-0226_sketch_RevA.pdf) · PDF, 3 KB

```
WILDCAT RIDGE COOPERATIVE
Energy & Electric Division  |  Bridgeport, Nebraska
Camp Clarke Bean Co. - 314 kW ground-mount solar
Proposal CC-0226, electrical sketch, Rev A, 24 Feb 2026. Not for construction.
ARRAY ROW 1
8 strings of 18
INVERTER 1
Halden 62.5 kW
100 A
ARRAY ROW 2
8 strings of 18
INVERTER 2
Halden 62.5 kW
100 A
ARRAY ROW 3
8 strings of 18
INVERTER 3
Halden 62.5 kW
100 A
ARRAY ROW 4
8 strings of 18
INVERTER 4
Halden 62.5 kW
100 A
SOLAR PANEL
480/277 V
400 A bus
underground, 600 ft +/-
PLANT MAIN BOARD
480/277 V 3PH 4W
800 A main
SPARE SWITCH
400 A
M
PCPPD
Basis of proposal
1.  576 Meridian MH-545-72BF modules, 32 strings of 18, four table rows (313.9 kW DC).
2.  Four Halden HP-62-US string inverters, 250 kW AC. DC/AC 1.26.
3.  Solar panel at the array. Feeder in trench to the plant, using the sleeves under the rail spur.
4.  Feeder lands on the spare 400 A fused switch in the plant main board. No new service equipment.
5.  Customer has asked for a receptacle, light, monitoring power and gate operator power at the array pad.
6.  Modules, inverters and racking purchased by Camp Clarke Bean Co. under PO 5581 and delivered April 2026.
7.  Electrical balance of system quoted from this sketch. Engineering to prepare construction drawings.
Prepared by Brittany Armstrong, Energy Sales
Sketch only. Final design by WRC Engineering.
```

## RE\_Spur\_crossing\_sleeves\_MP\_14-2.eml

[Open the file](inputs/RE_Spur_crossing_sleeves_MP_14-2.eml) · email, 2 KB

```
From: Kathleen Hawkins <khawkins@npwrail.com>
To: Matthew Alexander <matthew.alexander@wildcatridgecoop.com>
Cc: Wanda Fowler <wanda.fowler@wildcatridgecoop.com>
Date: Tue, 23 Jun 2026 09:12:40 -0600
Subject: RE: Spur crossing sleeves, MP 14.2

Matthew,

I pulled the file for the Camp Clarke spur. When we rebuilt the crossing in
October 2019 the contractor put these under the track for the plant's future
use, license agreement NPW-2019-077:

  - two 3 inch PVC, Schedule 80, 46 ft, empty, capped both ends
  - one 1-1/4 inch PVC, Schedule 40, 46 ft, empty, capped both ends

You are fine to use all three for electric and communication wires up to
600 V. You don't need anything else from us as long as you pull through what
is there and stay off the ballast. A new bore or open cut is a different
story. That needs a new license and flagging, and we are not scheduling
crossing work on that line until the 2028 season.

Please send a copy of whatever sheet shows the crossing for our file.

Kathleen Hawkins
Real Estate and Utility Crossings
Nebraska Panhandle & Western Railroad

> On Jun 19, 2026, at 4:40 PM, Matthew Alexander wrote:
>
> Kathleen, I found two 3" stubs and a small one on the south side of the spur
> by the truck scale. Brandon thinks they go all the way under. Can you tell
> me what they are and whether we can use them for the solar feeder? If they
> don't work out could we bore another one?
>
> Matthew Alexander
> WRC Energy & Electric
```

## Site\_survey\_WO26-1187.xlsx

[Open the file](inputs/Site_survey_WO26-1187.xlsx) · Excel workbook, 54 KB

**Sheet: General**

| SITE SURVEY - Camp Clarke Bean Co., 8820 County Road 81, Bridgeport NE |   |
|---|---|
| Item | Notes |
| Date / tech | Thu June 18, 2026. Matthew Alexander, WRC Energy &amp; Electric. WO 26-1187 |
| Met with | Brandon Day (plant manager) |
| Job | Proposal CC-0226, 314 kW DC ground mount north of rail spur |
| Plant | Dry bean receiving, cleaning, color sorting, bagging. Built 1974, addition 1996. Slow in summer, cleaning line runs 2 or 3 days a week. Receiving starts about Labor Day, flat out through Thanksgiving. |
| Service | From PPD pole bank at NW corner, riser, CT cabinet, then our gutter on the outside of the north wall. 3 sets of 400 kcmil AL XHHW-2 from CT cabinet thru gutter to main board. Gutter belongs to the plant, lid is bolted, not sealed. |
| Main board (MSB) | Fused switch board just inside the north wall, 5 ft from the gutter. Nameplate: 480 V 3 PH 3 W, 800 A bus, 42 kA bracing, mfd 1974. Good shape, dry, clean. |
| Gutter | 12 x 12 x 72 in. vertical. Pulled the lid. Room for tap connectors, about 4 ft of straight cable in there. Heavy bare copper from the middle conductor to the gutter wall and down to a ground rod and the water line. |
| Wall space | 5 ft 6 in clear wall to the right of gutter. Meter to middle of clear space about 7 ft. After that dock door 2 and the dust collector footing. No room on this wall or the slab for anything that sits on a pad. |
| Array field | Fence, no obstructions. Sandy loam, trenching easy to 36 in. See Prairie layout for pad spot. |

**Sheet: Readings**

| Voltage and current readings - Fluke 376, line side of MSB main switch |   |   |
|---|---|---|
| Voltage (V) |   |   |
| Reading | 7:10 am, plant idle | 1:40 pm, cleaning line running |
| A - B | 496.8 | 489.1 |
| B - C | 495.9 | 488.4 |
| C - A | 497.4 | 489.6 |
| A - cabinet | 496.5 | 488.9 |
| B - cabinet | 0.3 | 0.4 |
| C - cabinet | 495.7 | 488.2 |
| Current (A) |   |   |
| Phase | 7:10 am | 1:40 pm |
| A | 31 | 268 |
| B | 29 | 274 |
| C | 30 | 265 |
| Tech notes |   |   |
| # | Note |   |
| 1 | B phase checks dead to cabinet both times. Meter checked OK on a known source before and after. Motors running fine. |   |
| 2 | MSB main is an 800 A bolted pressure switch. Class L 800 A fuses in A and C. Middle pole has a solid copper bar where the fuse should go. Same thing in feeder switches 2 and 5, which are the two I opened. Probably somebody out of fuses years ago. Need to quote Brandon three fuses. |   |
| 3 | Center conductor has white tape at the main, other two have brown and yellow. |   |
| 4 | Voltage runs high at this end of the PPD line. Brandon says the sorter drives have tripped on high voltage on Sundays. |   |

**Sheet: MSB directory**

| Main board feeder switches (all 3-pole fusible, 600 V) |   |   |   |   |
|---|---|---|---|---|
| Sw | Serves | Switch A | Fuse A | Notes |
| 1 | Receiving leg and pit conveyors | 200 | 200 |   |
| 2 | Cleaning line MCC-1 | 200 | 200 | Opened |
| 3 | Gravity tables and destoner MCC-2 | 200 | 150 |   |
| 4 | Color sorters and air dryers | 200 | 125 | Drives |
| 5 | Dust collection | 200 | 150 | Opened |
| 6 | 75 kVA transformer, office and lights | 100 | 100 | 480 - 208Y/120 |
| 7 | Air compressors | 100 | 90 |   |
| 8 | Spare | 400 | none | Empty, clean, mid board. Brandon wants solar to land here. |
| Main |   | 800 | 800 | Bolted pressure switch, top of board |

**Sheet: Route**

| Trench route, south end |   |   |   |   |
|---|---|---|---|---|
| Leg | From | To | Length ft | Notes |
| 1 | Clear wall space right of gutter | South mouth of sleeves at spur | 132 | Along edge of scale approach. 30 in. deep |
| 2 | South mouth of sleeves | North mouth of sleeves | 46 | Existing sleeves under spur. See railroad email |
| 3 | North mouth of sleeves | Array equipment pad | see layout | From Prairie layout drawing |
| 4 | Vertical rises, sweeps and conductor tails, both ends together |   | 44 | Add to conductor length |

**Sheet: Pad extras**

| Loads Brandon asked for at the array pad, all 120 V |   |   |   |
|---|---|---|---|
| Load | Amps at 120 V | Volts | Notes |
| GFCI receptacle, weatherproof | 12 | 120 | General tools. 20 A circuit |
| LED floods, 2 x 60 W, switch at pad | 1 | 120 |   |
| Monitoring cabinet (data logger, cell modem, switch, heater) | 3.2 | 120 | Runs all the time |
| Slide gate operator | 7.8 | 120 | 1/2 hp, gate is 30 ft from pad |
| Spare |   |   | Two spares please |

**Sheet: Wall sketch**

- North wall sketch, M. Alexander, June 18, 2026

## WRC\_Standard\_E-12\_drawings.docx

[Open the file](inputs/WRC_Standard_E-12_drawings.docx) · Word document, 38 KB

#### Wildcat Ridge Cooperative

Energy & Electric Division. Standard E-12: Drawings for customer solar and generation projects  
Revision 6, January 12, 2026. Owner: Linda Wilson, Engineering Manager

##### 1. Code basis

NFPA 70-2023 (NEC), as adopted by the Nebraska State Electrical Division, and the written requirements of the serving power district. State the code edition on the first sheet.

##### 2. Drawing set

A commercial PV set has these sheets as a minimum. Split a sheet if it gets crowded.

| Sheet | Title                               | Content                                                                                                                        |
|-------|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| E-001 | Cover and notes                     | Project data, sheet index, legend, general notes, placard and label schedule with wording and location                         |
| E-601 | Single-line diagram                 | Utility transformer to modules. Every device with voltage, ampere and interrupting rating. Grounding and bonding shown         |
| E-602 | PV string and DC connection diagram | Each row and table, each string numbered, start and end of each string, inverter and tracker it lands on, max and min voltage  |
| E-603 | Panel and equipment schedules       | New panelboards, existing board used for connection, equipment schedule with ratings                                           |
| E-604 | Conductor and raceway schedule      | Tag, from, to, size, material, insulation, neutral, ground, raceway, length, design amps, ampacity, voltage drop, raceway fill |

##### 3. CAD

- D size, 34 x 22 in., drawn at 1:1 in inches in model space with the division title block (WRC_titleblock_D.dxf). DXF, R2013 or later. One file per sheet, or one file with a layout per sheet.

- Minimum text height 0.10 in. on the D sheet. The set also has to read on 11 x 17.

- Layers: E-POWR-NEW (color 1), E-POWR-EXST (8), E-GRND (3), E-DC (5), E-EQPT (7), E-TEXT (7), E-ANNO-TAGS (2), E-TABL (7), G-TTLB (7). Existing equipment is drawn light, new equipment heavy.

- Use IEEE 315 / ANSI Y32.2 symbols. Utility at the top or left.

- Every conductor run has a tag, and the tag matches the conductor schedule. Device names match on all sheets.

##### 4. Design limits

- AC voltage drop or rise at inverter rated output: 2.0 % maximum from the AC combiner panel to the point of connection, and 1.0 % maximum from any inverter to the combiner panel. Do not count transformer regulation in these two limits.

- DC voltage drop: 1.5 % maximum at STC.

- Conductors in raceway: XHHW-2. Terminations at 75 °C. Aluminum is our normal choice for 100 A and over underground. Copper is fine for equipment grounds and short runs.

- Underground raceway is PVC. Feeder raceways in parallel hold the same conductors.

- Do not field-splice a string across rows. Trench and home run lengths on the drawing are one-way conductor lengths.

##### 5. Issue

- Issue sets for power district review as Rev 0, "ISSUED FOR UTILITY AND STATE REVIEW". Leave the engineer seal block empty. Linda Wilson reviews and seals.

- Where a drawing differs from the sales proposal, the customer gets a short plain-language note with cost and schedule effect from current purchasing quotes.

## WRC\_stock\_and\_quotes\_CC-0226.xlsx

[Open the file](inputs/WRC_stock_and_quotes_CC-0226.xlsx) · Excel workbook, 10 KB

**Sheet: Transformers**

| WRC PURCHASING - stock and quotes for CC-0226. T. Munoz, July 15, 2026. Prices good 30 days. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 480 V dry type, NEMA 3R, 60 Hz, aluminum windings, 150 C rise, electrostatic shield |   |   |   |   |   |   |   |   |   |
| Item | kVA | 480 V winding | Other winding | %Z | Full-load loss W | Taps (on 480 V delta winding) | Lugs | Lead | Price |
| TX-225 | 225 | 480 V delta | 480Y/277 wye, X0 brought out | 4.6 | 3600 | 2 at +2.5 %, 4 at -2.5 % | (2) 3/0-500 per pole | In yard | \$11,900 |
| TX-300 | 300 | 480 V delta | 480Y/277 wye, X0 brought out | 4.2 | 4350 | 2 at +2.5 %, 4 at -2.5 % | (2) 3/0-500 per pole | 9 weeks from order | \$18,650 |
| TX-300L | 300 | 480 V delta | 208Y/120 wye | 5.1 | 4700 | 2 at +2.5 %, 4 at -2.5 % | (4) 3/0-500 per pole | 2 weeks | \$14,200 |
| TX-300A | 300 | 480 V autotransformer, wye | 480Y/277 | 2 | 1900 | None | (2) 3/0-500 per pole | 3 weeks | \$9,700 |
| TX-500 | 500 | 480 V delta | 480Y/277 wye, X0 brought out | 5 | 6400 | 2 at +2.5 %, 4 at -2.5 % | (3) 3/0-600 per pole | 14 weeks from order | \$27,300 |
| Item | kVA | Primary | Secondary | Contents |   |   |   | Lead | Price |
| MPZ-5 | 5 | 480 V 1-phase 2-wire | 120/240 V 1-phase 3-wire | Mini power center, 3R: 480 V primary breaker 15 A, secondary main 25 A, 8 spaces 1-pole |   |   |   | In stock | \$1,480 |
| MPZ-10 | 10 | 480 V 1-phase 2-wire | 120/240 V 1-phase 3-wire | Mini power center, 3R: 480 V primary breaker 30 A, secondary main 50 A, 12 spaces |   |   |   | In stock | \$1,960 |

**Sheet: Switches and breakers**

| Disconnects and enclosed breakers, NEMA 3R |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Item | Description | Poles | Amps | Voltage rating | Interrupting / withstand | Suitable as service equipment | Visible blades | Lead | Price |
| SW-400F | Heavy duty fusible switch, Class J or R clips, lugs (2) 1/0-500 | 3 | 400 | 600 V AC | 200 kA with Class J or RK1 fuses | Yes, with ground and neutral kits | Yes | In stock | \$3,280 |
| SW-400N | Heavy duty non-fusible switch, lugs (2) 1/0-500 | 3 | 400 | 600 V AC | 200 kA when fused upstream | Yes, with kits | Yes | In stock | \$2,310 |
| SW-400G | General duty fusible switch | 3 | 400 | 240 V AC | 100 kA with Class R fuses | Yes | Yes | In stock | \$1,640 |
| CB-400Y | Enclosed molded case breaker | 3 | 400 | 480Y/277 V AC | 35 kA | Yes, with kits | No | In stock | \$3,150 |
| CB-400D | Enclosed molded case breaker | 3 | 400 | 480 V AC | 65 kA | Yes, with kits | No | 5 weeks | \$5,420 |
| FU-400J | Class J time delay fuse | 1 | 400 | 600 V AC | 200 kA |   |   | In stock | \$118 ea |
| SL-400J | Solid link, Class J, 400 A frame | 1 | 400 | 600 V AC |   |   |   | In stock | \$64 ea |
| GK/NK-400 | Equipment ground kit / insulated neutral kit for SW-400 |   | 400 | 600 V AC |   |   |   | In stock | \$210 |
| CTC-400 | CT cabinet 400 A with landing pads, 600 V, 3-wire or 4-wire, plus meter socket |   | 400 | 600 V AC | Per upstream fuse |   |   | 3 weeks | \$2,240 |

**Sheet: Panels**

| 480Y/277 V panelboards, NEMA 3R, 3-phase 4-wire |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item | Description | Bus A | Main | SCCR | Circuits | Lead | Price |
| PB-400M | Panelboard, copper bus | 400 | 400 A 3P main breaker, bottom or top | 25 kA | 18 | 3 weeks | \$4,150 |
| PB-400L | Panelboard, copper bus | 400 | Main lugs only | 25 kA | 18 | 2 weeks | \$2,700 |
| PB-600M | Panelboard, copper bus | 600 | 400 A or 600 A 3P main breaker, bottom or top | 25 kA | 30 | 4 weeks | \$5,980 |
| PB-800M | Panelboard, copper bus | 800 | 400, 600 or 800 A 3P main breaker | 35 kA | 30 | 10 weeks | \$9,900 |
| Branch breakers for the panels above (bolt on, 480Y/277 V, 25 kA, suitable for backfeed) |   |   |   |   |   |   |   |
| Item | Poles | Amps available |   |   |   | Lead | Price |
| BR-2P | 2 | 15, 20, 30, 40, 60 |   |   |   | In stock | \$190 |
| BR-3P | 3 | 15, 20, 30, 60, 80, 90, 100, 110, 125 |   |   |   | In stock | \$410 |

**Sheet: Wire**

| Wire, July 15, 2026 |   |   |   |
|---|---|---|---|
| Size | AL XHHW-2 \$/ft | CU XHHW-2 \$/ft | Stock |
| 10 AWG PV wire, 2 kV |   | 0.62 | 12,000 ft |
| 8 AWG |   | 0.88 | yes |
| 6 AWG | 0.36 | 1.31 | yes |
| 4 AWG | 0.52 | 2.02 | yes |
| 3 AWG |   | 2.55 | yes |
| 2 AWG | 0.71 | 3.18 | yes |
| 1 AWG | 0.94 | 4.05 | yes |
| 1/0 | 1.1 | 5.02 | yes |
| 2/0 | 1.31 | 6.3 | yes |
| 3/0 | 1.58 | 7.9 | yes |
| 4/0 | 1.82 | 9.96 | yes |
| 250 kcmil | 2.2 | 11.8 | yes |
| 300 kcmil | 2.74 | 14.1 | yes |
| 350 kcmil | 2.98 | 16.4 | yes |
| 400 kcmil | 3.52 | 18.9 | 1 week |
| 500 kcmil | 4.31 | 23.3 | yes |
| 600 kcmil | 5.4 | 28.1 | 2 weeks |
| 750 kcmil | 6.62 | 35 | 2 weeks |

## WRC\_titleblock\_D.dxf

[Open the file](inputs/WRC_titleblock_D.dxf) · CAD drawing (DXF), 62 KB

```
Drawing with 48 objects on the layers 0, Defpoints, E-POWR-NEW, E-POWR-EXST, E-GRND, E-DC, E-EQPT, E-TEXT, E-ANNO-TAGS, E-TABL, G-TTLB
Text in the drawing:

WILDCAT RIDGE
COOPERATIVE
Energy & Electric Division, Bridgeport, NE
ENGINEER SEAL
CUSTOMER
<CUSTOMER>
<SITE ADDRESS>
PROJECT
<PROJECT NAME>
<POWER DISTRICT APPLICATION NO.>
REVISIONS   NO. / DATE / DESCRIPTION / BY
ISSUE
<ISSUE STATUS>
DRAWN / CHECKED / DATE
<DRAWN>
<CHECKED>
<DATE>
JOB NO.
<JOB NO.>
SHEET TITLE
<TITLE LINE 1>
<TITLE LINE 2>
SHEET
<E-000>
<SHEET> OF <TOTAL>
```
