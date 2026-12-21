# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EDP-400\_Rev\_F\_HP-400\_Engineering\_Data.pdf

[Open the file](inputs/EDP-400_Rev_F_HP-400_Engineering_Data.pdf) · PDF, 132 KB

```
--- page 1 of 3 ---
Frankford Signal & Intercom Company
EDP-400 Rev. F
Page 1
HP-400 Help Point Platform: Engineering Data
Frankford Signal & Intercom Company, Philadelphia, PA
EDP-400, revision F, June 12, 2026. Prepared by Otis Webb, Test Laboratory
1. Platform
HP-400 is the company's hands-free help point for transit and campus use. The base unit has two pushbuttons,
SIP audio, and an 802.3at Class 4 powered-device front end. Camera, window heater, hearing loop, beacon and
high-efficiency loudspeaker are catalog options. Each has been fitted to HP-400 and measured separately; no
order to date has used all of them together.
All modules run from the 12 V bus. Main board firmware 4.2 switches the heater, beacon, lamps and loop driver
from separate outputs. At present the heater follows its own thermostat and firmware takes no action on it.
2. Power measurements
Loads at the 12 V bus are the highest of three units, at 12.0 V and 23 °C, except the heater, which was
measured at −20 °C. Averages are over 60 s. Pulses from the beacon and amplifier are held up by the bus
capacitors and do not appear at the input.
Table 1. Module loads at the 12 V bus, W
Module
Standby
Call
Main board MB-4 (processor, codec, Ethernet)
3.1
3.6
Audio amplifier (idle; call figure from Table 3)
0.2
Table 3
Beacon BL-2 (steady in standby, flashing in call)
1.4
3.9
Button and faceplate lamps
0.5
0.5
Camera CM-3, infrared lamps off
2.8
2.8
Camera CM-3, infrared lamps on
4.4
4.4
Hearing-loop driver AL-1
0.2
2.9
Window heater HT-2, on
8.5
8.5
The heater thermostat closes below +5 °C. From 0 °C down, with the infrared lamps on, it stays closed all the
time. The infrared lamps run whenever ambient light is below 10 lux.

--- page 2 of 3 ---
Frankford Signal & Intercom Company
EDP-400 Rev. F
Page 2
Table 2. PoE front end and converter efficiency, 48 V input
12 V bus load, W
5
10
15
20
30
Efficiency, %
80.0
85.0
87.0
88.0
88.0
Power at the unit's Ethernet input is bus load divided by efficiency. On an 802.3at source the front end is limited
to 25.5 W. On an 802.3af source it is limited to 12.95 W. Above the limit the source may disconnect the port and
the unit restarts.
3. Audio measurements
Speech test signal, LAeq at 1 m on axis, hemi-anechoic room, unit in wall panel. Amplifier power is the average at
the 12 V bus.
Table 3. Speech level and amplifier power with standard loudspeaker SP-1
Volume setting
Level at 1 m, dBA
Amplifier load, W
4
79
0.9
5
82
1.4
6
85
2.1
7
88
3.5
8
91
6.4
Setting 8 is the maximum. With loudspeaker SP-4 the level is 5 dB higher at every setting, for the same amplifier
load. Speech transmission index in quiet: 0.74 with SP-1 and 0.76 with SP-4. Hearing loop AL-1: 440 mA/m at
0.4 m.
4. Window heater test
Unit with CM-3 and HT-2, soaked at −20 °C, 85% relative humidity, heater on, then heater switched off with the
rest of the unit running (chamber test CT-1187, May 2026, three runs).
Frost was first seen on the camera image 24, 26 and 27 minutes after switch-off. After 15 minutes off, the
window took 19 minutes with the heater on to return to its starting temperature.

--- page 3 of 3 ---
Frankford Signal & Intercom Company
EDP-400 Rev. F
Page 3
5. Camera CM-3 stream profiles
Profile
Resolution
Frames per second
Maximum bit rate, Mb/s
P1
1920 x 1080
15
4.0
P2
1920 x 1080
10
2.8
P3
1280 x 720
15
1.9
P4
1280 x 720
10
1.3
One stream is sent at a time. A separate profile can be set for standby and for calls, and the call profile replaces
the standby profile when a call starts. Call audio adds 0.1 Mb/s.
6. Failure rates
Telcordia SR-332, 25 °C, ground fixed environment. Failure rates are in failures per 109 hours. All modules are
in series. SP-4 has the same rate as SP-1, which is included in the base unit.
Assembly
Failure rate
HP-400 base unit
8,900
CM-3
2,100
HT-2
350
AL-1
600
BL-2
750
7. Status against common customer requirements
Subject
HP-400 status
Reference
Temperature
Base unit −40 to +60 °C; CM-3 −30 to +55 °C; AL-1, BL-2, HT-2 and SP-4
−40 to +60 °C
CT-1042, CT-1166
Enclosure
IP66, IK10. CM-3 window is rated the same
TR-2209, TR-2514
Size
Standard faceplate 9.8 x 13.6 in; depth behind panel 3.6 in with all options
Drawing 400-0010 D
Safety
UL 62368-1 listed. CM-3, AL-1, BL-2, HT-2 and SP-4 are in the listing
File review 3/2026
EMC
FCC Part 15 Class A, base unit and each option singly. Retest needed with
all options fitted
TR-2231, TR-2520
Network
SIP (RFC 3261), 802.1X, SNMPv3, HTTPS configuration, volume setting
by network
Firmware 4.2
Controls
Two piezo pushbuttons, raised letter and Grade 2 braille label set
Drawing 400-0031 B
```

## EP-07\_Rev\_5\_Feasibility\_Assessment.docx

[Open the file](inputs/EP-07_Rev_5_Feasibility_Assessment.docx) · Word document, 38 KB

Effective January 12, 2026. Owner: Patrick Stevens, Vice President, Engineering

#### 1. Purpose

A feasibility assessment is made before the company bids on any order that needs engineering work. The Bid Review Board uses it to decide whether to bid, and Sales uses it to write the technical response and the list of exceptions.

#### 2. Contents

The assessment is a short engineering report, normally four to seven pages, with the calculation workbook attached. It covers:

- the conclusion, as one of the three in section 5, and the product configuration it applies to

- status against each customer requirement

- the engineering calculations that decide the result

- cost, price and margin

- schedule

- exceptions, conditions and open risks

#### 3. Engineering rules

- Power at a PoE-powered unit: calculated worst case no more than 90 percent of the IEEE 802.3 limit at the powered device. The 10 percent is for unit spread and aging.

- Audio level, UPS runtime, network load and MTBF: compare the calculated value directly with the customer's figure. These already carry the customer's own margin.

- Use measured data from the current engineering data package where it exists.

#### 4. Cost rules

- Material: use the price break at or below the order quantity. Add 5 percent for scrap and inbound freight. The same 5 percent applies to bought-in station equipment.

- Labor and engineering: use current burdened rates.

- Warranty reserve: 2.5 percent of the cost of units and station equipment.

- Engineering work: recover in full on the order. Add 10 percent contingency to the total of hours, purchases and fees.

- Gross margin: at least 30 percent of selling price. The Board does not bid below this without the President's approval.

- Delivery is by the customer's carrier contract unless stated otherwise and is not costed.

#### 5. Conclusions

| **Conclusion**           | **Meaning**                                                                                                                          |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Feasible                 | All requirements are met by the stated configuration within cost and schedule rules.                                                 |
| Feasible with conditions | Requirements are met only if named conditions are accepted by the customer or approved inside the company. Each condition is stated. |
| Not feasible             | One or more requirements cannot be met and no workable alternative is known.                                                         |

#### 6. Schedule and material

Show the engineering tasks, customer review time and production against each contract date. Material bought before the customer accepts the first article is at the company's risk. State its value and the dates by which it must be ordered. Finance approves the commitment before the bid is signed.

#### 7. Distribution

Bid Review Board: Vice President, Engineering; Director of Finance; Director of Operations; Account Manager. File in the opportunity folder.

## HP-400\_LDTA\_Cost\_and\_Schedule\_Data.xlsx

[Open the file](inputs/HP-400_LDTA_Cost_and_Schedule_Data.xlsx) · Excel workbook, 16 KB

**Sheet: HP-400 BOM**

| HP-400 base unit: costed bill of material |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BOM 400-0001 rev H. Standard costs updated July 6, 2026. Prices are for a build of at least 25, 50 or 100 sets. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part no. | Description | Qty per unit | Price each, 25 sets | Price each, 50 sets | Price each, 100 sets | Extended, 25 | Extended, 50 | Extended, 100 | Lead time, weeks | Notes |
| 1 | 100-4401 | PCB assembly, main board MB-4 (processor module, codec, Ethernet PHY) | 1 | 214 | 198.5 | 187 | 214 | 198.5 | 187 | 12 | Processor module: maker's supply statement to 2036 |
| 2 | 100-4412 | PCB assembly, 802.3at PD front end and 12 V converter | 1 | 61.4 | 56.8 | 53.1 | 61.4 | 56.8 | 53.1 | 10 |   |
| 3 | 100-4420 | PCB assembly, audio amplifier, class D | 1 | 27.9 | 25.6 | 23.8 | 27.9 | 25.6 | 23.8 | 8 |   |
| 4 | 100-4433 | PCB assembly, button and lamp board | 1 | 18.3 | 16.9 | 15.7 | 18.3 | 16.9 | 15.7 | 6 |   |
| 5 | 210-1107 | Faceplate, 316 stainless, laser cut and formed, LDTA opening | 1 | 96 | 84 | 77.5 | 96 | 84 | 77.5 | 5 | Price from N4 quote Q-26-311 |
| 6 | 210-1112 | Enclosure, 5052 aluminum, welded, powder coat | 1 | 78.5 | 71.2 | 66 | 78.5 | 71.2 | 66 | 6 |   |
| 7 | 210-1120 | Bracket set, internal | 1 | 14.2 | 12.6 | 11.4 | 14.2 | 12.6 | 11.4 | 4 |   |
| 8 | 220-0309 | Gasket, silicone, die cut | 1 | 6.1 | 5.35 | 4.9 | 6.1 | 5.35 | 4.9 | 4 |   |
| 9 | 220-0315 | Vent, pressure equalizing, M12 | 1 | 3.85 | 3.6 | 3.35 | 3.85 | 3.6 | 3.35 | 3 |   |
| 10 | 230-0041 | Pushbutton, piezo, stainless, red EMERGENCY | 1 | 38.6 | 36.4 | 34.75 | 38.6 | 36.4 | 34.75 | 8 |   |
| 11 | 230-0042 | Pushbutton, piezo, stainless, INFORMATION | 1 | 34.9 | 32.8 | 31.3 | 34.9 | 32.8 | 31.3 | 8 |   |
| 12 | 230-0058 | Label set, raised letter and Grade 2 braille | 1 | 11.75 | 9.9 | 8.8 | 11.75 | 9.9 | 8.8 | 3 |   |
| 13 | 240-0204 | Microphone, electret, with acoustic mesh | 2 | 4.35 | 4.1 | 3.85 | 8.7 | 8.2 | 7.7 | 6 |   |
| 14 | SP-1 | Loudspeaker, 3 in, 8 ohm, sealed back, standard | 1 | 17.8 | 16.4 | 15.2 | 17.8 | 16.4 | 15.2 | 6 | Replaced by SP-4 when that option is fitted |
| 15 | 240-0230 | Speaker grille and hydrophobic membrane | 1 | 7.25 | 6.7 | 6.2 | 7.25 | 6.7 | 6.2 | 4 |   |
| 16 | 250-0117 | Surge protector, Ethernet with PoE, board mount | 1 | 22.4 | 20.95 | 19.6 | 22.4 | 20.95 | 19.6 | 5 |   |
| 17 | 250-0122 | RJ-45 coupler, sealed, panel | 1 | 9.8 | 9.15 | 8.6 | 9.8 | 9.15 | 8.6 | 3 |   |
| 18 | 260-0071 | Tamper switch, plunger | 1 | 3.1 | 2.9 | 2.7 | 3.1 | 2.9 | 2.7 | 2 |   |
| 19 | 260-0088 | Harness set, internal | 1 | 31.6 | 28.4 | 26.1 | 31.6 | 28.4 | 26.1 | 5 |   |
| 20 | 260-0090 | Harness, handset | 0 | 12.4 | 11.6 | 10.9 | 0 | 0 | 0 | 5 | Not fitted on hands-free version |
| 21 | 300-0012 | Hardware kit, tamper-resistant fasteners | 1 | 8.95 | 8.1 | 7.45 | 8.95 | 8.1 | 7.45 | 2 |   |
| 22 | 300-0027 | Conformal coating and potting, per unit | 1 | 5.6 | 5.1 | 4.8 | 5.6 | 5.1 | 4.8 | 2 |   |
| 23 | 310-0006 | Packaging and installation leaflet | 1 | 9.4 | 8.6 | 7.9 | 9.4 | 8.6 | 7.9 | 2 |   |
|   |   | Material, base unit |   |   |   |   | 730.1 | 668.15 | 623.85 |   |   |

**Sheet: Options**

| HP-400 options |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prices are for a build of at least 25, 50 or 100 sets. Assembly hours are added to the base unit hours. |   |   |   |   |   |   |   |   |
| Part no. | Description | Qty per unit | Price each, 25 sets | Price each, 50 sets | Price each, 100 sets | Lead time, weeks | Added assembly, hours | Notes |
| CM-3 | Camera module, 1080p, infrared, with window | 1 | 176 | 164.5 | 155 | 16 | 0.5 | Maker's supply statement to December 2031 |
| HT-2 | Window heater and thermostat | 1 | 29.8 | 27.4 | 25.5 | 7 | 0.3 |   |
| AL-1 | Hearing-loop driver and loop, faceplate mount | 1 | 58.7 | 54.2 | 50.6 | 9 | 0.3 |   |
| BL-2 | Beacon, blue LED, steady/flash | 1 | 66.5 | 61 | 57.3 | 8 | 0.2 |   |
| SP-4 | Loudspeaker, high efficiency, 4 in, 8 ohm, sealed back | 1 | 47.2 | 43.6 | 40.9 | 8 | 0 | Replaces item 14 (SP-1); fits the same studs |

**Sheet: Station equipment**

| Bought-in station equipment |   |   |   |
|---|---|---|---|
| Distributor quote KD-70418, July 8, 2026, valid 90 days. Price each, any quantity. |   |   |   |
| Part no. | Description | Price each | Lead time, weeks |
| MI-4 | Midspan injector, 4 port, 802.3at, 30 W on every port, 1U | 248 | 4 |
| MI-8 | Midspan injector, 8 port, 802.3at, 30 W on every port, 1U | 412 | 4 |
| EBM-480 | External battery module for LDTA's UPS, adds 480 Wh usable, 2U | 365 | 6 |

**Sheet: Labor**

| Production labor and rate |   |   |
|---|---|---|
| Fully burdened rates, fiscal 2027. |   |   |
| Operation | Hours per unit | Rate, \$ per hour |
| Assembly, HP-400 base unit | 3.8 | 62 |
| Final test and burn-in | 1.2 | 74 |
| Assembly of options | See Options | 62 |
| Assembly cell capacity open to this order: 6 finished units per week, from Jack Ortiz, July 9, 2026. |   |   |
| Finished units ship in the week they are completed. |   |   |

**Sheet: Engineering**

| Engineering work to adapt HP-400 for LDTA |   |   |   |   |   |
|---|---|---|---|---|---|
| Estimate of July 10, 2026. Engineering rate \$112.00 per hour, fully burdened. The options in EDP-400 are assumed fitted. |   |   |   |   |   |
| Task | Description | Hours | Purchases and lab fees, \$ | Duration, weeks | Starts after |
| N1 | System engineering; requirements verification plan | 56 | 0 | 2 | — |
| N2 | Firmware: load management (heater, lamps and audio priority) | 110 | 0 | 6 | N1 |
| N3 | Firmware: camera profiles; LDTA SIP server and recorder integration | 150 | 0 | 7 | N1 |
| N4 | Faceplate and bracket changes to LDTA opening | 64 | 1850 | 5 | N1 |
| N5 | Prototype build (3 units) and integration test | 58 | 3900 | 2 | N2, N3, N4 |
| N6 | Environmental and EMC retest with options fitted | 36 | 16800 | 4 | N5 |
| N7 | First-article build, inspection and documents | 48 | 0 | 2 | N6 |
| Tasks with no link between them can run at the same time. |   |   |   |   |   |
| N5 purchases are parts for three prototypes, which are in engineering stock or on short lead. N6 includes outside laboratory fees. |   |   |   |   |   |
| The first article comes from N7. It is one of the three prototypes, refitted to the final drawings, and needs no further parts. |   |   |   |   |   |

## LDTA\_RFP\_26-018\_Att\_C\_Technical\_Requirements.pdf

[Open the file](inputs/LDTA_RFP_26-018_Att_C_Technical_Requirements.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
LDTA RFP 26-018
Attachment C: Technical Requirements
Page 1
Attachment C: Technical Requirements
Passenger Help Point Replacement, RFP 26-018
Lower Delaware Transit Authority (LDTA), Communications Engineering
Issued June 29, 2026. Contact: Teresa Rahman, Communications Systems Manager, trahman@ldtransit.org
C.1 Scope
LDTA will replace the analog help points at its 14 stations with 58 networked units that provide two-way audio,
video and a visible beacon. The supplier furnishes equipment only. LDTA's own forces will install it. Order
quantity is 58 units for installation and 6 spares, 64 in all.
The present help points are powered from the central office over copper pairs and will be removed. They place
no load on station network or UPS equipment.
C.2 Existing station infrastructure
New units shall use the network switches, uninterruptible power supplies (UPS) and cable already in place.
LDTA surveyed every location in March and April 2026; results are in the station survey workbook issued with
this RFP. Station switches will not be replaced under this contract.
C.3 Power
No.
Requirement
P-1
Each unit shall be powered only by Power over Ethernet to IEEE 802.3at (Type 2) or 802.3af (Type 1), over a
single cable run. Power drawn at the unit shall not exceed the limit for the type in any operating condition.
P-2
LDTA reserves 30 W of switch PoE budget for every Class 4 port, whatever the unit actually draws. Total reserved
power at a station shall not exceed the switch PoE budget.
P-3
Where the station switch is Type 1, or has too little PoE budget left, the supplier may furnish rack-mounted
midspan injectors for the station communications room. An injector uses one free data port on the switch for each
help point and is fed from the station UPS.
P-4
With all help points added, the station UPS shall carry the communications room for at least 90 minutes after loss
of utility power. The calculation shall assume a winter night at the E-1 minimum temperature, one help point in a
call for the whole period and all others in standby. The supplier may furnish external battery modules, no more
than two per station.
C.4 Environment
No.
Requirement
E-1
Operating temperature −20 °C to +45 °C at all locations. Subway stations and mezzanines are unheated and are
to be treated the same as outdoor locations.
E-2
Enclosure IP66 and IK10.
E-3
The camera window shall be heated so that it stays clear of frost and condensation in standby and throughout a
call. The design call length is 15 minutes.

--- page 2 of 3 ---
LDTA RFP 26-018
Attachment C: Technical Requirements
Page 2
C.5 Audio
No.
Requirement
A-1
Speech level from the unit, measured as LAeq on axis at 1 m, shall be at least 10 dB above the surveyed ambient
LAeq at each location.
A-2
Speech level shall not exceed 100 dBA at 1 m. Level shall be adjustable for each unit over the network.
A-3
Speech transmission index of at least 0.60 in quiet conditions.
A-4
Hearing loop field strength of at least 400 mA/m at 0.4 m in front of the faceplate during a call.
C.6 Video and network
No.
Requirement
V-1
Integral color camera with infrared illumination. The camera shall run at all times, day and night.
V-2
Call stream: at least 1920 x 1080 at 15 frames per second.
V-3
Recording stream when not in a call: at least 1280 x 720 at 10 frames per second, sent continuously to the LDTA
recorder at the control center.
N-1
Station WAN links shall not be loaded above 70 percent of rated speed. Use the surveyed peak load, plus all help
points with one in a call and the others recording.
N-2
SIP call control; 802.1X authentication; remote configuration and fault reporting.
C.7 Physical and visual
No.
Requirement
B-1
Blue beacon visible at all times: steady in standby, flashing during a call. The beacon shall keep working
throughout a call.
M-1
Faceplate to suit the existing LDTA opening, 10.5 in wide by 15.0 in high, with 4.0 in clear depth behind the panel.
M-2
Separate EMERGENCY and INFORMATION pushbuttons with raised letters and Grade 2 braille.
C.8 Safety, reliability and support
No.
Requirement
S-1
UL 62368-1 listing; FCC Part 15 Class A.
S-2
Calculated MTBF of at least 75,000 hours for the complete unit at 25 °C.
S-3
Replacement parts available for seven years after final delivery.
C.9 Delivery
No.
Requirement
D-1
First article with test report: no later than 18 weeks after notice to proceed. LDTA will take three weeks to review it.
The first article is in addition to the 64 units and stays with the supplier.
D-2
At least 20 units delivered no later than 26 weeks after notice to proceed.
D-3
All 64 units delivered no later than 34 weeks after notice to proceed.
Notice to proceed is expected October 5, 2026.

--- page 3 of 3 ---
LDTA RFP 26-018
Attachment C: Technical Requirements
Page 3
C.10 Price limit
LDTA has $278,000 for this contract. The limit covers the 64 units, any injectors and battery modules,
engineering and testing. Proposals above it will not be considered. Freight is on LDTA's carrier account.
Installation and cabling are outside the limit.
C.11 Cable runs and exceptions
Cabling is outside this contract. If a surveyed run cannot support the proposed unit, the supplier shall name the
location and state what is needed. LDTA will correct the run under its own cabling contract before installation,
and the order quantity will not change. Switch, UPS and network loads shall be figured on the full number of help
points at each station.
Exceptions to this attachment shall be listed by requirement number. LDTA will consider exceptions that come
with a workable alternative. Proposals are due August 14, 2026.
```

## LDTA\_Station\_Survey\_Issue\_2.xlsx

[Open the file](inputs/LDTA_Station_Survey_Issue_2.xlsx) · Excel workbook, 15 KB

**Sheet: Stations**

| LDTA station communications rooms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Survey March 16 to April 24, 2026. Issue 2, May 22, 2026. One switch and one UPS at each station. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Station | Type | Help points | Switch | PoE standard | Switch ports | Switch PoE budget, W | 30 W ports in use | 15.4 W ports in use | 7 W ports in use | PoE reserved now, W | Free ports | UPS usable energy, Wh | UPS load now, W | WAN link, Mb/s |
| ASH | Ashmead Street | Elevated | 4 | A | 802.3at Type 2 | 24 | 370 | 0 | 13 | 2 | 214.2 | 9 | 1010 | 318 | 100 |
| BOO | Boone Avenue | Elevated | 3 | A | 802.3at Type 2 | 24 | 370 | 2 | 9 | 0 | 198.6 | 11 | 935 | 296 | 50 |
| CAN | Canal Road | At grade | 4 | B | 802.3af Type 1 | 24 | 195 | 0 | 4 | 4 | 89.6 | 12 | 905 | 262 | 50 |
| DIV | Division Street | Subway | 6 | A | 802.3at Type 2 | 24 | 370 | 1 | 15 | 0 | 261 | 7 | 1080 | 402 | 50 |
| EAS | Eastlack | At grade | 3 | A | 802.3at Type 2 | 24 | 370 | 2 | 8 | 0 | 183.2 | 13 | 890 | 271 | 50 |
| FER | Ferris Junction | At grade | 5 | A | 802.3at Type 2 | 24 | 370 | 0 | 16 | 0 | 246.4 | 8 | 1225 | 355 | 100 |
| GRA | Grantley Road | Elevated | 4 | B | 802.3af Type 1 | 24 | 195 | 0 | 5 | 4 | 105 | 11 | 1140 | 240 | 50 |
| HOL | Holme Street | Subway | 5 | A | 802.3at Type 2 | 24 | 370 | 0 | 13 | 1 | 207.2 | 9 | 690 | 388 | 100 |
| IRW | Iron Works | At grade | 2 | B | 802.3af Type 1 | 24 | 195 | 0 | 5 | 0 | 77 | 15 | 760 | 214 | 50 |
| KER | Kerlin Avenue | Elevated | 4 | A | 802.3at Type 2 | 24 | 370 | 2 | 11 | 0 | 229.4 | 10 | 970 | 331 | 50 |
| LIN | Linden Terminal | Subway | 8 | C | 802.3at Type 2 | 48 | 740 | 2 | 20 | 8 | 424 | 14 | 1120 | 612 | 100 |
| MIL | Mill Creek Road | At grade | 3 | A | 802.3at Type 2 | 24 | 370 | 1 | 10 | 1 | 191 | 12 | 1005 | 283 | 50 |
| NOR | Norris Landing | At grade | 3 | A | 802.3at Type 2 | 24 | 370 | 1 | 9 | 1 | 175.6 | 13 | 440 | 268 | 50 |
| ORC | Orchard Park | Elevated | 4 | A | 802.3at Type 2 | 24 | 370 | 1 | 12 | 1 | 221.8 | 10 | 1120 | 307 | 50 |
|   | Total |   | 58 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Locations**

| Help point locations |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cable length by TDR from the communications room patch panel. Ambient is L\_Aeq over 15 minutes in the weekday peak, 1.5 m above floor. |   |   |   |   |   |   |   |
| Location | Station | Position | Mounting | Cable | Cable length, ft | Ambient L\_Aeq, dBA | Remarks |
| HP-ASH-01 | Ashmead Street | Inbound platform, north end | Wall | Cat 5e | 262 | 77 |   |
| HP-ASH-02 | Ashmead Street | Inbound platform, stair head | Wall | Cat 5e | 148 | 76 |   |
| HP-ASH-03 | Ashmead Street | Outbound platform, north end | Pedestal | Cat 5e | 287 | 79 | Pedestal base corroded; LDTA to replace |
| HP-ASH-04 | Ashmead Street | Outbound platform, elevator | Wall | Cat 6 | 171 | 75 |   |
| HP-BOO-01 | Boone Avenue | Inbound platform, mid | Wall | Cat 5e | 194 | 78 |   |
| HP-BOO-02 | Boone Avenue | Outbound platform, mid | Wall | Cat 5e | 233 | 80 | Adjacent to expressway |
| HP-BOO-03 | Boone Avenue | Street entrance | Pedestal | Cat 5e | 96 | 74 |   |
| HP-CAN-01 | Canal Road | Platform, east end | Pedestal | Cat 5e | 241 | 72 |   |
| HP-CAN-02 | Canal Road | Platform, west end | Pedestal | Cat 5e | 356 | 71 | TDR repeated 4/9, same result |
| HP-CAN-03 | Canal Road | Parking lot, row C | Pedestal | Cat 3, 3-pair | 310 | 66 | Former analog phone pair, direct burial |
| HP-CAN-04 | Canal Road | Ticket machine shelter | Wall | Cat 5e | 118 | 68 |   |
| HP-DIV-01 | Division Street | Mezzanine, fare line | Wall | Cat 6 | 88 | 76 |   |
| HP-DIV-02 | Division Street | Inbound platform, north end | Wall | Cat 6 | 274 | 81 |   |
| HP-DIV-03 | Division Street | Inbound platform, south end | Wall | Cat 6 | 226 | 82 |   |
| HP-DIV-04 | Division Street | Outbound platform, north end | Wall | Cat 6 | 291 | 81 |   |
| HP-DIV-05 | Division Street | Outbound platform, south end | Wall | Cat 6 | 248 | 82 |   |
| HP-DIV-06 | Division Street | Elevator lobby | Wall | Cat 6 | 132 | 73 |   |
| HP-EAS-01 | Eastlack | Inbound platform, shelter | Wall | Cat 5e | 167 | 70 |   |
| HP-EAS-02 | Eastlack | Outbound platform, shelter | Wall | Cat 5e | 209 | 71 |   |
| HP-EAS-03 | Eastlack | Bus loop | Pedestal | Cat 5e | 298 | 75 |   |
| HP-FER-01 | Ferris Junction | Platform 1, east end | Pedestal | Cat 5e | 252 | 77 |   |
| HP-FER-02 | Ferris Junction | Platform 1, west end | Pedestal | Cat 5e | 341 | 76 | Splice box at approx. 190 ft |
| HP-FER-03 | Ferris Junction | Platform 2, east end | Pedestal | Cat 5e | 279 | 78 |   |
| HP-FER-04 | Ferris Junction | Platform 2, west end | Pedestal | Cat 5e | 316 | 79 |   |
| HP-FER-05 | Ferris Junction | Underpass | Wall | Cat 6 | 143 | 74 |   |
| HP-GRA-01 | Grantley Road | Inbound platform, stair head | Wall | Cat 5e | 158 | 77 |   |
| HP-GRA-02 | Grantley Road | Inbound platform, south end | Wall | Cat 5e | 284 | 78 |   |
| HP-GRA-03 | Grantley Road | Outbound platform, stair head | Wall | Cat 5e | 186 | 77 |   |
| HP-GRA-04 | Grantley Road | Outbound platform, south end | Wall | Cat 5e | 307 | 79 |   |
| HP-HOL-01 | Holme Street | Mezzanine, fare line | Wall | Cat 5e | 102 | 75 |   |
| HP-HOL-02 | Holme Street | Inbound platform, north end | Wall | Cat 5e | 238 | 80 |   |
| HP-HOL-03 | Holme Street | Inbound platform, south end | Wall | Cat 5e | 269 | 81 |   |
| HP-HOL-04 | Holme Street | Outbound platform, north end | Wall | Cat 5e | 255 | 80 |   |
| HP-HOL-05 | Holme Street | Outbound platform, south end | Wall | Cat 5e | 293 | 82 | Curve squeal; reading includes 2 trains |
| HP-IRW-01 | Iron Works | Platform, mid | Wall | Cat 5e | 137 | 73 |   |
| HP-IRW-02 | Iron Works | Parking lot, row A | Pedestal | Cat 3, 3-pair | 265 | 67 | Former analog phone pair |
| HP-KER-01 | Kerlin Avenue | Inbound platform, mid | Wall | Cat 5e | 176 | 76 |   |
| HP-KER-02 | Kerlin Avenue | Outbound platform, mid | Wall | Cat 5e | 218 | 78 |   |
| HP-KER-03 | Kerlin Avenue | Outbound platform, west end | Wall | Cat 5e | 302 | 80 |   |
| HP-KER-04 | Kerlin Avenue | Street entrance | Pedestal | Cat 5e | 111 | 74 |   |
| HP-LIN-01 | Linden Terminal | Main concourse, information desk | Wall | Cat 6 | 124 | 72 |   |
| HP-LIN-02 | Linden Terminal | Main concourse, east doors | Wall | Cat 6 | 208 | 73 |   |
| HP-LIN-03 | Linden Terminal | Track 1 platform, mid | Wall | Cat 6 | 183 | 79 |   |
| HP-LIN-04 | Linden Terminal | Track 1 platform, south end | Wall | Cat 6 | 312 | 81 |   |
| HP-LIN-05 | Linden Terminal | Track 2 platform, mid | Wall | Cat 6 | 197 | 79 |   |
| HP-LIN-06 | Linden Terminal | Track 2 platform, south end | Wall | Cat 6 | 322 | 82 |   |
| HP-LIN-07 | Linden Terminal | Bus bay 4 | Pedestal | Cat 5e | 402 | 78 | Run goes via old baggage room |
| HP-LIN-08 | Linden Terminal | Elevator lobby | Wall | Cat 6 | 149 | 70 |   |
| HP-MIL-01 | Mill Creek Road | Inbound platform | Wall | Cat 5e | 154 | 71 |   |
| HP-MIL-02 | Mill Creek Road | Outbound platform | Wall | Cat 5e | 201 | 72 |   |
| HP-MIL-03 | Mill Creek Road | Parking lot, kiosk | Pedestal | Cat 5e | 289 | 67 |   |
| HP-NOR-01 | Norris Landing | Platform, north end | Pedestal | Cat 5e | 223 | 69 |   |
| HP-NOR-02 | Norris Landing | Platform, south end | Pedestal | Cat 5e | 246 | 70 |   |
| HP-NOR-03 | Norris Landing | Ferry walkway | Pedestal | Cat 5e | 318 | 73 |   |
| HP-ORC-01 | Orchard Park | Inbound platform, mid | Wall | Cat 6 | 162 | 75 |   |
| HP-ORC-02 | Orchard Park | Outbound platform, mid | Wall | Cat 6 | 191 | 76 |   |
| HP-ORC-03 | Orchard Park | Outbound platform, east end | Wall | Cat 6 | 277 | 78 |   |

… (1 more rows in the original file)

**Sheet: Notes**

- Survey notes
- 1. Switch types. A: 24 ports, 802.3at, 370 W PoE budget. B: 24 ports, 802.3af, 195 W PoE budget. C: 48 ports, 802.3at, 740 W PoE budget.
- 2. All switches supply 53 V at the port. Switch power supply efficiency is 88 percent, including PoE output. For midspan injectors use 85 percent.
- 3. PoE reserved is by class: 30 W, 15.4 W or 7 W for each port, as set in the switch. Ports in use with no PoE device are not shown, so ports may not add up to the switch size.
- 4. UPS at every station is the LDTA standard rack unit, 1500 VA / 1350 W. Usable energy is from the April 2026 discharge tests and already allows for inverter loss and battery age. Runtime in hours is usable energy divided by load.
- 5. UPS load now is the metered load with existing PoE devices running.
- 6. For cable loss use 12.5 ohm DC loop resistance per 100 m (328 ft) for all Cat 5e and Cat 6 runs.
- 7. WAN peak load is the highest 5-minute average in the four weeks ending April 24, 2026.
- 8. Norris Landing: UPS batteries are from 2019. Replacement is not funded in the current fiscal year.
- 9. Two parking lot units (HP-CAN-03, HP-IRW-02) are still on buried analog telephone cable.
- Surveyed by LDTA Communications Engineering. Questions: Teresa Rahman, trahman@ldtransit.org
