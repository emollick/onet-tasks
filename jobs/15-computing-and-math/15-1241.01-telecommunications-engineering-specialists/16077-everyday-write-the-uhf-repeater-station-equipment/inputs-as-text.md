# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NR-5500U\_bench\_and\_pilot\_results.xlsx

[Open the file](inputs/NR-5500U_bench_and_pilot_results.xlsx) · Excel workbook, 11 KB

**Sheet: Repeater bench**

| NR-5500U bench acceptance, Boise radio lab |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tested by R. Stevens, 04/06–04/10/2026. Unit A s/n 55U2-104417, unit B s/n 55U2-104423. 13.6 V DC, 23 °C, 451.2375 / 456.2375 MHz unless noted. |   |   |   |   |   |   |
| Test | Condition | Unit | Published | Unit A | Unit B | Result |
| RF output | Set 50 W | W | 50 | 49.2 | 49.6 | Pass |
| RF output | Set 40 W | W | 40 | 39.5 | 39.7 | Pass |
| RF output | Set 25 W | W | 25 | 24.7 | 24.9 | Pass |
| RF output | Set 10 W | W | 10 | 9.9 | 9.9 | Pass |
| Internal wattmeter vs. lab meter | Set 40 W | % | ±5 | -1.2 | 0.8 | Pass |
| Frequency error | After 1 h warm-up | ppm | ±0.5 | 0.11 | -0.08 | Pass |
| Frequency error | Chamber, 0 °C | ppm | ±0.5 | 0.19 | -0.17 | Pass |
| Frequency error | Chamber, +50 °C | ppm | ±0.5 | -0.22 | 0.2 | Pass |
| 4FSK FSK error | 40 W | % | 5 max | 1.9 | 2.1 | Pass |
| 4FSK magnitude error | 40 W | % | 1 max | 0.4 | 0.5 | Pass |
| Maximum deviation, analog | 12.5 kHz, 1 kHz tone | kHz | ±2.5 | 2.38 | 2.41 | Pass |
| FM hum and noise | 12.5 kHz | dB | −45 | -48 | -47 | Pass |
| TX audio distortion | 1 kHz, 60% deviation | % | 3 max | 1.2 | 1.4 | Pass |
| Adjacent channel power | 12.5 kHz | dB | −60 | -64 | -63 | Pass |
| Analog sensitivity | 12 dB SINAD | µV | 0.25 | 0.21 | 0.22 | Pass |
| Digital sensitivity | 5% BER | µV | 0.25 | 0.19 | 0.2 | Pass |
| Adjacent channel selectivity | 12.5 kHz, single tone | dB | 55 | 58 | 57 | Pass |
| Intermodulation rejection |   | dB | 82 | 83 | 83 | Pass |
| DC current, standby |   | A | 1.0 max | 0.88 | 0.92 | Pass |
| DC current, transmit | Set 25 W | A | 7.3 max | 6.8 | 7 | Pass |
| DC current, transmit | Set 40 W | A | 9.9 max | 9.3 | 9.5 | Pass |
| DC current, transmit | Set 50 W | A | 11.8 max | 11.2 | 11.4 | Pass |
| PA temperature | 40 W continuous, 4 h, 40 °C ambient | °C | 85 foldback | 66 | 64 | Pass |
| Foldback | Load set to 3.2:1 |   | Above 3:1 | Yes | Yes | Pass |
| NG-20 current | WAN up, 3 LAN ports | A | 0.7 max | 0.6 | 0.6 | Pass |

**Sheet: Duplexer sweep**

| Telwick DB-4560-6 sweep, three units |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tested 04/13/2026. Tuned to the pair shown. VNA calibrated the same day. |   |   |   |   |   |   |
| Unit s/n | Pair, TX / RX MHz | TX path loss, dB | RX path loss, dB | TX noise suppression at RX, dB | RX isolation at TX, dB | Worst VSWR |
| D6-20871 | 451.2375 / 456.2375 | 1.38 | 1.42 | 94 | 95 | 1.18:1 |
| D6-20874 | 452.1875 / 457.1875 | 1.41 | 1.36 | 93 | 94 | 1.16:1 |
| D6-20880 | 452.7625 / 457.7625 | 1.41 | 1.42 | 95 | 94 | 1.20:1 |

**Sheet: Emmett pilot**

| Pilot at Emmett Sawmill, 04/20–06/14/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run at a provisional 30 W. Unit B with DB-4560-6 s/n D6-20871. Weekly readings from the NOC poller. |   |   |   |   |   |   |   |   |
| Week starting | Fwd power, avg W | Refl power, max W | PA temp, max °C | DC bus, avg V | Room temp, max °C | TX time, peak hour | Calls carried | Remarks |
| 2026-04-20 | 29.5 | 0.3 | 49 | 13.6 | 21 | 0.33 | 22138 |   |
| 2026-04-27 | 29.4 | 0.3 | 50 | 13.6 | 21 | 0.34 | 25662 |   |
| 2026-05-04 | 29.6 | 0.3 | 50 | 13.6 | 22 | 0.35 | 23156 | AC out 41 min on 05/06, ran on battery, no call loss |
| 2026-05-11 | 29.8 | 0.3 | 52 | 13.6 | 22 | 0.34 | 22750 |   |
| 2026-05-18 | 29.5 | 0.4 | 53 | 13.6 | 23 | 0.44 | 26363 |   |
| 2026-05-25 | 29.5 | 0.3 | 53 | 13.6 | 23 | 0.34 | 25279 | Planer motor noise on RX traced to a drive, not the station |
| 2026-06-01 | 29.5 | 0.4 | 55 | 13.6 | 24 | 0.35 | 26088 |   |
| 2026-06-08 | 29.7 | 0.3 | 55 | 13.6 | 24 | 0.37 | 26306 | Pilot closed |

**Sheet: Accepted config**

| Configuration accepted at close of pilot |   |   |   |
|---|---|---|---|
| Signed off 06/18/2026, R. Stevens and R. Castro. Same at every site unless marked “per site”. |   |   |   |
| Group | Setting | Value | Remark |
| Kit | Repeater | Norvane NR-5500U2-50D, 1 per station | DC input version |
| Kit | Gateway | Norvane NG-20 with NG-TP6 probe, 1 per station |   |
| Kit | Duplexer | Telwick DB-4560-6, 1 per station | Lab tuned to the site pair |
| Kit | Arrestor | Lodestar LP-UHF-NFF, 1 per station |   |
| Kit | Jumpers | Cabrillo CFJ12-NN-6, 6 ft, N male both ends, 2 per station | 0.15 dB each |
| Kit | Battery shelf | Granite Volt SK-5, 1 per station | Pilot used a borrowed battery and charger; models still to be chosen |
| Firmware | NR-5500U | R03.12.08 | Tested release |
| Firmware | NG-20 | 2.8.1 | Tested release |
| Mode | Digital | DMR Tier II conventional, single site, two-slot | No site linking in Phase 1 |
| Mode | Mixed (automatic analog/digital) | Off | It was tried in week 1; the pilot crew found it slow to key |
| Digital | Color code | Per site |   |
| Digital | Slot and talk group | Per site | Slot 1 production, slot 2 maintenance and yard |
| Digital | Repeater radio ID | Per site |   |
| Digital | Group call hang time | 3 s |   |
| Digital | Private call hang time | 4 s |   |
| Digital | Emergency call hang time | 5 s |   |
| Digital | Subscriber inactivity timer | 5 s | Repeater stops transmitting after this |
| Both | Transmit time-out timer | 120 s |   |
| Both | Call sign identification | Morse, every 15 min while active, 20 wpm | Call sign per site license |
| Both | High and low power levels | Both set to the site value | Stops a portable from changing the level |
| Analog | Use | Only where the license has no digital emission yet |   |
| Analog | Channel bandwidth | 12.5 kHz |   |
| Analog | CTCSS, encode and decode | 123.0 Hz |   |
| Analog | Tail (hang) time | 2 s |   |
| Management | SNMP | v3 only, 5-minute poll | Credentials are in the vault |
| Management | IP address | DHCP reservation | From the IP address team at cutover |
| Management | Clock | NTP through NG-20, UTC |   |
| Charger | Float | 13.62 V at 25 °C, −18 mV/°C | Sensor on battery negative post |
| Charger | Relays | AC fail to NG-20 input 1; LVD open to NG-20 input 2 |   |

## Norvane\_NR-5500U\_datasheet.pdf

[Open the file](inputs/Norvane_NR-5500U_datasheet.pdf) · PDF, 43 KB

```
--- page 1 of 4 ---
Norvane Communications  |  NR5500U-DS-06
Page 1
NR-5500U Digital Repeater
450–470 MHz  |  50 W  |  DMR Tier II and analog FM  |  Data sheet NR5500U-DS-06, January 2026
CH 01  TS1 TS2
norvane
NR-5500U
The NR-5500U is a 2U repeater for conventional DMR and analog FM systems. It carries two simultaneous talk paths in one 12.5
kHz channel, runs at full output without a duty-cycle limit, and reports its condition over Ethernet with SNMPv3.
Ordering
Part number
Description
NR-5500U2-50D
Repeater, 450–470 MHz, 50 W, DC input, N female TX, BNC RX
NR-5500U2-50A
Repeater, 450–470 MHz, 50 W, AC input with battery revert
NG-20
Site gateway, 1U (page 4)
General
Item
Value
Frequency range
450–470 MHz, transmit and receive
Channel capacity
64
Channel bandwidth
12.5 kHz (digital and analog); 6.25 kHz equivalent per talk path in DMR
Protocol
ETSI TS 102 361-1, -2, -3; AMBE+2 vocoder
Emission designators
7K60FXE (voice), 7K60FXD (data), 11K2F3E (analog)
FCC identifier
2AXNV-NR5500U2; 47 CFR Part 90
Frequency stability
±0.5 ppm, −30 to +60 °C, internal reference
Operating temperature
−30 to +60 °C (−22 to +140 °F)
Humidity
5 to 95%, non-condensing, at 50 °C
Altitude
Up to 15,000 ft
Size and weight
2U: 3.5 × 19 × 16.5 in. (H × W × D); 33 lb
Antenna connectors
TX: N female. RX: BNC female. 50 Ω
Cooling
Two front fans, temperature controlled; front to rear air flow

--- page 2 of 4 ---
Norvane Communications  |  NR5500U-DS-06
Page 2
Transmitter
Item
Published value
RF output
5 to 50 W, set in 1 W steps
Duty cycle
100% at rated output to +60 °C
Maximum deviation, analog 12.5 kHz
±2.5 kHz
4FSK modulation fidelity (DMR)
FSK error 5% or less; magnitude error 1% or less
Conducted and radiated emissions
−36 dBm below 1 GHz; −30 dBm above 1 GHz
Adjacent channel power, 12.5 kHz
−60 dB
FM hum and noise, 12.5 kHz
−45 dB
Audio distortion
3% or less
VSWR protection
Output folds back above 3:1
PA thermal protection
Foldback starts at 85 °C PA temperature; shutdown at 95 °C
Receiver
Item
Published value
Analog sensitivity, 12 dB SINAD
0.25 µV
Digital sensitivity, 5% BER
0.25 µV
Adjacent channel selectivity (TIA-603-E), 12.5 kHz
55 dB single tone
Intermodulation rejection
82 dB
Spurious response rejection
95 dB
Blocking
110 dB
Audio distortion
3% or less
DC power, 13.6 V nominal
Input range 10.8 to 15.6 V DC, negative ground. Figures are maximum current at 13.6 V. Use a 20 A supply-side fuse or breaker
and 8 AWG copper for runs up to 10 ft.
Condition
Current, A
Standby
1.0
Transmit, 10 W
4.8
Transmit, 25 W
7.3
Transmit, 40 W
9.9
Transmit, 50 W
11.8
Warranty and support
Five-year hardware warranty from shipment. Norvane supplies parts and repair for seven years after the last sale date of a
model. No last sale date has been announced for the NR-5500U. Firmware is supported for the current release and the one
before it.

--- page 3 of 4 ---
Norvane Communications  |  NR5500U-DS-06
Page 3
Alarm points
All points are sent as SNMPv3 traps and can be polled. Points with two thresholds send separate traps for each. Power
thresholds are entered in watts.
Alarm point
Object name
Thresholds
Range
Step
Factory default
TX forward power low
nrTxFwdLow
2
0 to 50 W
0.1 W
20 W / 10 W
TX reflected power high
nrTxReflHigh
2
0 to 15 W
0.1 W
5 W / 10 W
PA temperature high
nrPaTempHigh
2
40 to 90 °C
1 °C
75 / 85 °C
DC supply low
nrDcLow
2
10.8 to 14.0 V
0.1 V
12.0 / 11.0 V
DC supply high
nrDcHigh
1
13.8 to 15.6 V
0.1 V
15.0 V
Fan failed
nrFanFail
—
on / off
—
on
VSWR foldback active
nrVswrFold
—
on / off
—
on
Receiver reference
unlocked
nrRefUnlock
—
on / off
—
on
Forward and reflected power are measured by the internal directional coupler at the TX connector, with an accuracy of ±5% of
reading.
Interfaces
Connector
Use
Ethernet 1, RJ45
Network and management, 10/100/1000
Ethernet 2, RJ45
Local service
AUX, DB-25
4-wire audio, PTT, COR, 4 inputs, 4 relay outputs
DC IN
2-pole, 30 A
GND
M6 stud, rear panel
10 MHz IN
BNC, optional external reference

--- page 4 of 4 ---
Norvane Communications  |  NR5500U-DS-06
Page 4
NG-20 Site Gateway
Data sheet NG20-DS-03, September 2025. The NG-20 links one repeater site to the IP network, collects contact and analog
inputs, and reports them with the repeater alarms.
Item
Value
Network
1 × WAN and 4 × LAN, RJ45 10/100/1000; IPsec; SNMPv3
Contact inputs
6, dry contact
Temperature inputs
2, for probe NG-TP6 (6 ft, included)
DC supply
10 to 30 V; 0.7 A maximum at 13.6 V
Operating temperature
0 to +50 °C (32 to 122 °F)
Humidity
5 to 90%, non-condensing
Altitude
Up to 10,000 ft
Size and weight
1U: 1.75 × 19 × 9 in.; 4 lb
Warranty
Five years
NG-20 alarm points
Alarm point
Object name
Source
Commercial AC failed
ngDi1AcFail
Contact input 1
Battery disconnected (LVD open)
ngDi2LvdOpen
Contact input 2
Room temperature high
ngTemp1High
Temperature input 1, two thresholds, 1 °C steps
Room temperature low
ngTemp1Low
Temperature input 1, two thresholds, 1 °C steps
Device heartbeat
ngHeartbeat
Polled
Specifications are subject to change. Norvane Communications, Inc., Plano, Texas. © 2026
```

## Phase1\_site\_data.xlsx

[Open the file](inputs/Phase1_site_data.xlsx) · Excel workbook, 7 KB

**Sheet: Phase 1 sites**

| UHF repeater replacement, Phase 1 site data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As-built from June 2026 site visits, R. Castro. Frequencies, power and emissions are on the FCC license extract, by call sign. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Mill | City | State | Call sign | Antenna model | Antenna height AGL, ft | Feedline | Installed line length, ft | Color code | Repeater radio ID | Slot 1 talk group | Slot 2 talk group | Repeater being replaced | Planned cutover | Remarks |
| R01 | Emmett Sawmill | Emmett | ID | WQLX482 | SV-450-6 | 80 | CF12-50 | 105 | 1 | 9001 | 1011 Sawmill production | 1012 Maintenance and yard | KR-100U-N | 2026-08-18 | Pilot site. Pilot repeater stays; reset from 30 W to the site value at cutover. |
| R02 | Council Stud Mill | Council | ID | WQLX485 | SV-450-3 | 65 | CF12-50 | 85 | 2 | 9002 | 1021 Stud line | 1022 Maintenance and yard | KR-100U-N | 2026-08-25 |   |
| R03 | Grangeville Sawmill | Grangeville | ID | WQNB917 | SV-450-6 | 100 | CF78-50 | 135 | 3 | 9003 | 1031 Sawmill production | 1032 Maintenance and yard | KR-100U-N | 2026-09-01 |   |
| R04 | Orofino Plywood | Orofino | ID | WQNB921 | SV-450-6 | 120 | CF78-50 | 165 | 4 | 9004 | 1041 Dryers and presses | 1042 Maintenance and yard | KR-100U-N | 2026-09-03 | Antenna is on the log-crane tower; crane lockout is needed for tower work. |
| R05 | St. Maries Plywood | St. Maries | ID | WQPT306 | SV-450-6 | 60 | CF12-50 | 80 | 5 | 9005 | 1051 Dryers and presses | 1052 Maintenance and yard | KR-100U-N | 2026-09-09 |   |
| R06 | Priest River Sawmill | Priest River | ID | WQPT311 | SV-450-6 | 90 | CF78-50 | 130 | 6 | 9006 | 1061 Sawmill production | 1062 Maintenance and yard | KR-100U-N | 2026-09-15 | North of Line A. |
| R07 | Colville Laminated Beam | Colville | WA | WQRD754 | SV-450-6 | 150 | CF78-50 | 210 | 7 | 9007 | 1071 Press and finger-joint | 1072 Maintenance and yard | KR-100U-N | 2026-09-22 | North of Line A. Depot site for north spares. |
| R08 | Omak Veneer | Omak | WA | WQRD758 | SV-450-3 | 70 | CF12-50 | 110 | 8 | 9008 | 1081 Lathe and dryers | 1082 Maintenance and yard | KR-100U-N | 2026-09-29 | North of Line A. |
| R09 | John Day Sawmill | John Day | OR | WQVH129 | SV-450-3 | 50 | CF12-50 | 75 | 9 | 9009 | 1091 Sawmill production | 1092 Maintenance and yard | KR-100U-N | 2026-10-06 | Line replaced 05/2026 after ice damage. |
| R10 | Lakeview Sawmill | Lakeview | OR | WQVH133 | SV-450-6 | 110 | CF78-50 | 150 | 10 | 9010 | 1101 Sawmill production | 1102 Maintenance and yard | KR-100U-N | 2026-10-13 | Digital emission not on license yet, see Ann Snyder’s note. |
| R11 | Heppner Stud Mill | Heppner | OR | WQVH140 | SV-450-3 | 60 | CF12-50 | 90 |   |   |   |   | KR-100U-N |   | Mill sold 03/2026. License canceled, equipment removed. Not in Phase 1 any more. |

## RE\_NR-5500\_station\_standard\_comments.eml

[Open the file](inputs/RE_NR-5500_station_standard_comments.eml) · email, 4 KB

```
From: Ann Snyder <ann.snyder@bannockridgewood.com>
To: Ebony Lopez <ebony.lopez@bannockridgewood.com>
Cc: Carolyn Jones <carolyn.jones@bannockridgewood.com>, Roy Castro <roy.castro@bannockridgewood.com>, Luz Kealoha <luz.kealoha@bannockridgewood.com>, Matthew Alexander <matthew.alexander@bannockridgewood.com>
Date: Mon, 13 Jul 2026 08:22:00 -0600
Subject: RE: NR-5500 station standard - what do you need in it?

Ebony, licensing side:

- Nine of the ten Phase 1 licenses already carry the digital emissions. Lakeview (WQVH133) doesn't. The modification to add 7K60FXE and 7K60FXD went in on 06/22, FCC file number 0012104418, and it's pending. It changes the emissions and nothing else. Lakeview gets the new repeater on the planned date but runs analog until the grant posts, and I'll email Roy and Luz that day.
- Priest River, Colville and Omak are north of Line A. Power and antenna height there were coordinated with Canada, so any change means going through coordination again before the license mod.
- John Day and Lakeview expire 02/06/2028. I handle renewals.
- Any change to power, frequency, emission, antenna height or location comes to me first.

Ann Snyder
FCC Licensing Coordinator
Bannock Ridge Wood Products, Boise

-----Original Message-----
From: Matthew Alexander
Sent: Friday, July 10, 2026 2:12 PM
To: Ebony Lopez; Carolyn Jones; Roy Castro; Luz Kealoha; Ann Snyder
Subject: RE: NR-5500 station standard - what do you need in it?

From plant electrical:

1. I need the heat load, the rack units and the total weight, because the radio rooms share small wall-mount AC units. Rooms are held at 10 to 29 C.
2. Each radio room has one dedicated 120 V, 20 A circuit for the station. Nothing else goes on it.
3. Ground bar in every room was tested in June and they're all fine. Same bonding wording as 009 works for me.
4. Anyone going up a mast or tower needs the repeater keyed off and locked out, same as today, but use the correct distances for the new station. The old 4 ft figure was before my time.

Matthew Alexander
Plant Electrical and Safety

-----Original Message-----
From: Luz Kealoha
Sent: Friday, July 10, 2026 10:47 AM
To: Ebony Lopez; Carolyn Jones; Roy Castro; Matthew Alexander; Ann Snyder
Subject: RE: NR-5500 station standard - what do you need in it?

For the NOC: one alarm table with the object name next to each alarm, threshold and severity. We load straight from it, so I need watts for forward and reflected at every site, not dB or VSWR. The Norvane factory defaults would go off all day at the sites that run low power.

We poll every 5 minutes. Use ngHeartbeat for "station not reachable".

VSWR foldback and reference unlocked aren't in TS-000. Carolyn and I agreed on Major for both.

Luz Kealoha
NOC Lead

-----Original Message-----
From: Roy Castro
Sent: Thursday, July 9, 2026 4:31 PM
To: Ebony Lopez; Carolyn Jones; Luz Kealoha; Matthew Alexander; Ann Snyder
Subject: RE: NR-5500 station standard - what do you need in it?

Biggest thing for my crew: put the actual watts for each site in the table. 009 says "don't exceed the license" and everybody does the math their own way.

Other stuff:
- Install and programming steps are in my MOP-RF-044, out 08/07. Just point to it.
- Antennas and feedline stay where they are at all ten sites. New arrestor and jumpers everywhere.
- Spares, Carolyn ok'd this: depots at Emmett and Colville, each with one repeater, one duplexer, one charger and one NG-20. Emmett covers R01, R02, R03, R09, R10. Colville covers R04 to R08. Lab in Boise tunes a spare duplexer to the site's pair before it ships, 2 business days. No spare batteries on the shelf, they go bad sitting. We order when needed.

Roy Castro
Field Radio Supervisor

-----Original Message-----
From: Ebony Lopez
Sent: Wednesday, July 8, 2026 9:05 AM
To: Roy Castro; Luz Kealoha; Matthew Alexander; Ann Snyder
Cc: Carolyn Jones
Subject: NR-5500 station standard - what do you need in it?

All, I'm about to start the equipment standard for the new digital repeater station (NR-5500U, replacing the KR-100U at the Phase 1 mills). Please tell me what you need it to cover, and anything in TS-RF-009 that has caused you trouble.

Thanks,
Ebony Lopez
Telecommunications Engineering
```

## Station\_component\_cut\_sheets.pdf

[Open the file](inputs/Station_component_cut_sheets.pdf) · PDF, 120 KB

```
--- page 1 of 3 ---
Compiled for Telecom Engineering file, May 2026
Page 1
TELWICK RF
DB-4560 Series UHF Duplexers, band-reject
Catalog page D-14, 2025. Rack-mount duplexers for repeaters with 5 MHz transmit/receive spacing. Factory or lab tuned to
the customer’s pair.
DB-4560-4
DB-4560-6
Cavities
4
6
Frequency range
450–470 MHz
450–470 MHz
TX–RX spacing
5 MHz
5 MHz
Insertion loss, TX and RX, maximum
1.2 dB
1.6 dB
TX noise suppression at RX frequency, minimum
75 dB
90 dB
RX isolation at TX frequency, minimum
75 dB
90 dB
Maximum power, continuous
150 W
100 W
VSWR, maximum
1.25:1
1.25:1
Temperature range
−30 to +60 °C
−30 to +60 °C
Humidity
95% non-condensing
95% non-condensing
Connectors
N female
N female
Rack height; weight
3U; 17 lb
4U; 24 lb
Warranty
3 years
3 years
The DB-4560-6 is recommended for digital repeaters. Do not retune in the field without a network analyzer.
Lodestar Surge Products
LP-UHF-NFF in-line coaxial arrestor
Item
Value
Frequency range
400–520 MHz
Insertion loss
0.1 dB
VSWR
1.1:1 or better
Maximum power
250 W continuous
Impulse
20 kA, 8/20 µs
Connectors
N female both ends, bulkhead mount
Temperature range
−40 to +85 °C

--- page 2 of 3 ---
Compiled for Telecom Engineering file, May 2026
Page 2
Sierra Vale Antenna Co.
SV-450 Series fiberglass omnidirectional base antennas
SV-450-3
SV-450-6
Frequency range
450–460 MHz
450–460 MHz
Gain
3.0 dBd (5.15 dBi)
6.0 dBd (8.15 dBi)
VSWR, maximum across range
1.5:1
1.5:1
Vertical beamwidth
32°
16°
Polarization
Vertical
Vertical
Maximum power
300 W
300 W
Lightning protection
DC ground
DC ground
Length; weight
5.1 ft; 9 lb
10.4 ft; 17 lb
Rated wind speed, no ice
150 mph
120 mph
Termination
N female
N female
Temperature range
−40 to +60 °C
−40 to +60 °C
CABRILLO CABLE
CF Series 50 Ω foam-dielectric feedline, corrugated copper
Attenuation in dB per 100 ft at 68 °F. Average power at 104 °F ambient.
Frequency, MHz
CF12-50 (1/2 in.) dB/100
ft
CF12-50 power, kW
CF78-50 (7/8 in.) dB/100
ft
CF78-50 power,
kW
150
0.84
1.95
0.46
4.45
220
1.03
1.59
0.56
3.62
450
1.50
1.09
0.82
2.46
512
1.61
1.02
0.88
2.28
700
1.91
0.86
1.05
1.91
900
2.19
0.75
1.21
1.65
CF12-50
CF78-50
Minimum bend radius, repeated
5 in.
10 in.
Velocity of propagation
88%
89%
Weight
0.15 lb/ft
0.33 lb/ft

--- page 3 of 3 ---
Compiled for Telecom Engineering file, May 2026
Page 3
Corliss Power Systems
CP-1200R rack chargers, 12 V class, with low-voltage disconnect
CP-1215R
CP-1225R
CP-1240R
Continuous DC output
15 A
25 A
40 A
Float voltage, adjustable
13.2–14.4 V
13.2–14.4 V
13.2–14.4 V
Factory float setting at 25 °C
13.6 V
13.6 V
13.6 V
Temperature compensation (sensor included)
0 to −30 mV/°C
0 to −30 mV/°C
0 to −30 mV/°C
Low-voltage disconnect, adjustable
10.5–11.8 V
10.5–11.8 V
10.5–11.8 V
Reconnect
12.8 V
12.8 V
12.8 V
Ripple on battery bus
Under 50 mV rms
Under 50 mV rms
Under 50 mV rms
AC input
90–264 V, 47–63 Hz
90–264 V, 47–63 Hz
90–264 V, 47–63 Hz
AC current at full output, 120 V
2.1 A
3.4 A
5.5 A
Efficiency
86%
88%
88%
Operating temperature
−20 to +50 °C
−20 to +50 °C
−20 to +50 °C
Humidity
95% non-condensing
95% non-condensing
95% non-condensing
Relays (form C)
AC fail; LVD open
AC fail; LVD open
AC fail; LVD open
Rack height; weight
1U; 9 lb
2U; 14 lb
2U; 18 lb
Safety listing
UL 62368-1
UL 62368-1
UL 62368-1
Warranty
3 years
3 years
3 years
Granite Volt Battery
GV12 front-terminal AGM batteries, 12 V, 6 cells
GV12-55
GV12-80
GV12-100
Nameplate capacity, 20 h to 1.75 V/cell, 25 °C
55 Ah
80 Ah
100 Ah
8-hour capacity to 1.75 V/cell, 25 °C
50 Ah
73 Ah
92 Ah
8-hour capacity to 1.80 V/cell, 25 °C
48 Ah
70 Ah
88 Ah
8-hour capacity to 1.85 V/cell, 25 °C
45 Ah
66 Ah
84 Ah
Weight
40 lb
55 lb
68 lb
Maximum charge current
14 A
20 A
25 A
Battery temperature
−10 °C
0 °C
10 °C
20 °C
25 °C
Capacity factor, 8-hour rate
0.70
0.81
0.90
0.97
1.00
Float at 2.27 V per cell at 25 °C, with compensation of −3 mV per cell per °C. No equalize charge is needed. Operating
temperature −20 to +50 °C; humidity up to 95% non-condensing. Design life is 10 years at 25 °C and is cut by half for each 10
°C above that. Sealed, valve regulated. Warranty 3 years.
Rack shelf kit SK-5: 19-inch steel shelf, 5U, 9 lb, holds one GV12 battery of any size.
```

## TS-000\_RevD\_Rules\_for\_Equipment\_Standards.docx

[Open the file](inputs/TS-000_RevD_Rules_for_Equipment_Standards.docx) · Word document, 42 KB

**TS-000**

**Rules for Telecom Equipment Standards**

| **Owner**            | Carolyn Jones, Manager, Telecommunications Engineering                                                   |
|----------------------|----------------------------------------------------------------------------------------------------------|
| **Approved by**      | Justin Cooper, Director, Infrastructure Services (chair, Technology Standards Board)                     |
| **Document control** | Sharon Hunter                                                                                            |
| **Effective**        | March 1, 2024. Standards issued before Rev D stay valid and are not reformatted until they are replaced. |

#### 1. What an equipment standard is

1.1 An equipment standard (TS-xx-nnn) says what we buy, what it must do, how it is set, and the limits it is held to in service. It is read by the field radio crew, the NOC, plant electrical and purchasing. One standard covers one station type.

1.2 An equipment standard does not contain installation steps or programming steps (those are MOPs), prices, passwords, SNMP community strings, or encryption keys.

#### 2. Numbering and status

2.1 Document control assigns the number. The first issue is Rev A. Until the Board signs, the status line reads “Rev A – DRAFT for Board review” and the effective date is left blank for document control.

2.2 When a standard replaces another one a site at a time, say so in the scope: which sites, from when, and what stays under the old standard meanwhile.

#### 3. Sections, in this order

| **Section**                         | **Contents**                                                                                                  |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Title block                         | Number, title, revision and status, owner, prepared by, approval line, what it replaces                       |
| 1 Scope                             | Station type, sites covered, what is outside it                                                               |
| 2 References                        | Our documents, manufacturer documents, FCC rules and industry standards the text relies on                    |
| 3 Approved equipment                | One table: item, manufacturer, model or part number, quantity per station, approved firmware where it applies |
| 4 Technical specifications          | RF and modulation; DC power and battery; mechanical; environmental; heat load                                 |
| 5 Operating standards               | Radio settings common to all sites; power setting rule; alarm points, thresholds and severity                 |
| 6 Acceptance and maintenance limits | One table with both limits, the place each one is measured, and the interval                                  |
| 7 Regulatory and safety             | Licensing conditions, station identification, RF exposure distances, electrical                               |
| 8 Spares and support                | What is held, where, and the manufacturer’s support term                                                      |
| 9 Revision history                  |                                                                                                               |
| Appendix A Site settings            | One row per site: every value that differs from site to site, ready to be set                                 |
| Appendix B Calculations             | Inputs and results, with one site worked through in full                                                      |

#### 4. Writing rules

4.1 “Shall” is a requirement, “should” is a recommendation, “may” is a permission. One requirement to a numbered clause. A limit has a number, a unit and a place where it is measured.

4.2 Every value in a specification or limit table carries a source code: M = manufacturer’s published value, B = our bench or pilot result, L = FCC license, R = rule in this document, C = calculated in Appendix B.

4.3 Units: RF power in watts; receive levels in dBm with µV beside them; antenna gain in dBd; temperature in °C with °F beside it in the environmental table; line lengths in feet.

#### 5. Engineering rules

##### 5.1 Published value or bench value

Publish the manufacturer’s guaranteed value as the specification. Use our bench average for settings, loads and loss calculations.

##### 5.2 Repeater output setting

Each repeater is set to the highest whole watt that meets all three of these:

- calculated ERP is not above the licensed ERP;

- repeater output is not above the licensed output power;

- repeater output is not above 80% of the manufacturer’s rated output.

##### 5.3 Losses between repeater and antenna

Count the duplexer (bench average), two jumpers at 0.15 dB each, the lightning arrestor (published value), and the feedline (installed length at the published 450 MHz attenuation, which keeps the ERP result on the safe side for 450–470 MHz). Connector loss is already in these figures.

##### 5.4 Alarm thresholds

| **Point**                                 | **Minor**                                               | **Major**                                               | **Critical**                            |
|-------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|-----------------------------------------|
| Forward power low                         | 1.0 dB below the site setting                           | 3.0 dB below the site setting                           | —                                       |
| Reflected power high, at repeater TX port | Reflected power equal to VSWR 1.5:1 at the site setting | Reflected power equal to VSWR 2.0:1 at the site setting | —                                       |
| PA temperature high                       | 15 °C below start of thermal foldback                   | 5 °C below start of thermal foldback                    | —                                       |
| DC bus low                                | 2.10 V per cell                                         | 1.95 V per cell                                         | Low-voltage disconnect, 1.85 V per cell |
| DC bus high                               | —                                                       | 2.40 V per cell                                         | —                                       |
| Commercial AC failed                      | On loss                                                 | —                                                       | —                                       |
| Room temperature                          | Within 5 °C of either end of the equipment envelope     | At either end of the equipment envelope                 | —                                       |
| Fan failed                                | —                                                       | On failure                                              | —                                       |
| Station not reachable                     | —                                                       | —                                                       | Two missed polls                        |

Power thresholds are stated in watts to one decimal. Severity drives response: Critical, call out at once, day or night; Major, on site within 4 hours during mill operating hours; Minor, next business day.

##### 5.5 DC power and battery

Size once for the station type, at the 80% output cap, so that every site takes the same kit.

- Design load: repeater at 50% transmit and 50% standby, plus auxiliary equipment, at the 13.6 V bus.

- Autonomy: 8 hours, with a lowest battery temperature of 10 °C.

- Required capacity: load (Ah) × 1.25 for aging × 1.10 design margin ÷ the maker’s temperature factor. Compare with the maker’s 8-hour capacity to 1.85 V per cell, and take the smallest model that meets it.

- Charger: output not less than the load at 100% transmit plus a recharge current of 10% of the battery’s nameplate capacity.

##### 5.6 Environmental envelope

The station envelope is the range in which every item in the rack is inside its own published limits. Name the item that sets each end.

##### 5.7 Heat load

Worst case at 100% transmit at the output cap, battery on float: AC input (DC load ÷ charger efficiency) less the RF that leaves the rack at the duplexer antenna port. Give W and BTU/h.

##### 5.8 Acceptance and maintenance limits

| **Measurement**                      | **Acceptance (new or repaired)**   | **Maintenance (in service)**            |
|--------------------------------------|------------------------------------|-----------------------------------------|
| Repeater output power                | 0 to −0.5 dB from the site setting | 0 to −1.0 dB from the site setting      |
| Transmit frequency error             | Half the published stability       | Published stability                     |
| Receiver sensitivity                 | Published value or better          | Not more than 2 dB worse than published |
| VSWR at repeater TX port             | 1.3:1                              | 1.5:1                                   |
| Float voltage, temperature-corrected | ±0.1 V                             | ±0.2 V                                  |
| Battery capacity, 8-hour rate        | 100% of published                  | Replace below 80% of published          |

State frequency error in ppm and in Hz for the frequencies in use. State sensitivity at the repeater RX port, and also at the duplexer antenna port by adding the duplexer receive loss. The interval for all of these is 12 months, except the battery capacity test, which is done at acceptance, at year 3, and each year after that. The upper side of output power is zero because the setting already sits at a license or design limit.

##### 5.9 RF exposure distances

Give one occupational and one general-population distance for the standard, worked for the highest calculated ERP in Appendix A: main beam, 100% duty, OET Bulletin 65 far-field equation, no ground-reflection factor (tower and mast mounts). Use the 47 CFR 1.1310 limits at the lowest transmit frequency in use.

#### 6. Revision history

| **Rev** | **Date**   | **Change**                                                               | **By**     |
|---------|------------|--------------------------------------------------------------------------|------------|
| A       | 05/2009    | First issue                                                              | R. Stevens |
| B       | 11/2012    | Narrowband wording                                                       | R. Stevens |
| C       | 08/2018    | Alarm severities aligned with NOC; MOPs split out                        | C. Jones   |
| D       | 03/01/2024 | Source codes; site settings moved into Appendix A; whole-watt power rule | C. Jones   |

## TS-RF-009\_RevC\_UHF\_Analog\_Repeater\_Station.docx

[Open the file](inputs/TS-RF-009_RevC_UHF_Analog_Repeater_Station.docx) · Word document, 40 KB

**TS-RF-009**

**UHF Analog Repeater Station, 100 W**

| **Status**      | Rev C – Issued                         |
|-----------------|----------------------------------------|
| **Owner**       | Telecommunications Engineering         |
| **Prepared by** | Roger Stevens                          |
| **Approved by** | Technology Standards Board, 05/09/2019 |
| **Replaces**    | TS-RF-009 Rev B (12/2012)              |

#### 1. Scope

1.1 This standard covers the UHF (450–470 MHz) single-channel analog repeater station used for mill and yard two-way radio.

1.2 It applies to all mills and distribution yards with a company-owned repeater. It does not cover leased tower sites, control stations, portables or mobiles.

#### 2. References

- TS-000, Rules for Telecom Equipment Standards

- MOP-RF-017, Analog Repeater Installation and Turn-up

- Kestrel Radio, KR-100U Series Service Manual, 68-2207 Rev G

- 47 CFR Part 90, Subparts I and K; 47 CFR 1.1310

- ANSI/TIA-603-E, Land Mobile FM or PM Communications Equipment – Measurement and Performance Standards

- Motorola R56, Standards and Guidelines for Communication Sites

#### 3. Approved equipment

| **Item**                                  | **Manufacturer** | **Model**                                  | **Qty** |
|-------------------------------------------|------------------|--------------------------------------------|---------|
| Repeater, 25–100 W                        | Kestrel Radio    | KR-100U-N                                  | 1       |
| Duplexer, 4-cavity notch                  | Telwick RF       | DB-4560-4                                  | 1       |
| Power supply, 13.8 V 35 A, battery revert | Kestrel Radio    | KPS-35BR                                   | 1       |
| Battery, 12 V flooded, group 31           | Any listed       | —                                          | 2       |
| Arrestor                                  | Lodestar         | LP-UHF-NFF                                 | 1       |
| Antenna, omni                             | Sierra Vale      | SV-450-3 or SV-450-6, per site license     | 1       |
| Feedline, foam, 50 Ω                      | Cabrillo Cable   | CF12-50 up to 125 ft; CF78-50 above 125 ft | 1 run   |

#### 4. Technical specifications

| **Parameter**              | **Requirement**                                   |
|----------------------------|---------------------------------------------------|
| Frequency range            | 450–470 MHz, transmit low, receive 5 MHz above    |
| Channel bandwidth          | 12.5 kHz, emission 11K2F3E                        |
| Rated output               | 100 W, adjustable from 25 W                       |
| Duty cycle                 | Continuous at 60 W or less                        |
| Frequency stability        | ±1.5 ppm, −30 to +60 °C                           |
| Maximum deviation          | ±2.5 kHz                                          |
| Receiver sensitivity       | 0.35 µV for 12 dB SINAD                           |
| Adjacent channel rejection | 70 dB at 12.5 kHz                                 |
| FM hum and noise           | −40 dB                                            |
| Audio distortion           | Under 3% at 1 kHz, 60% of maximum deviation       |
| DC supply                  | 13.8 V ±10%, 24 A at 100 W                        |
| Operating temperature      | 0 to +50 °C (32 to 122 °F)                        |
| Rack space                 | 11U, repeater and supply; batteries on floor tray |

#### 5. Operating standards

5.1 Output power shall be set so that the site license is not exceeded.

5.2 Each repeater shall use the CTCSS tone assigned to the site. The default is 123.0 Hz.

5.3 The repeater shall send the station call sign in Morse code at intervals of 15 minutes or less while in use.

5.4 The time-out timer shall be 180 seconds. Hang time shall be 2 seconds.

5.5 The repeater’s summary alarm relay shall be wired to the site alarm panel. It closes on loss of output power, high VSWR, or battery revert.

| **Alarm input** | **Meaning**         | **Severity** |
|-----------------|---------------------|--------------|
| RPT-SUM         | Repeater summary    | Major        |
| RPT-BATT        | Repeater on battery | Minor        |

#### 6. Acceptance and maintenance limits

| **Measurement**                   | **Acceptance**     | **Maintenance**    | **Interval** |
|-----------------------------------|--------------------|--------------------|--------------|
| Output power                      | ±0.5 dB of setting | ±1.0 dB of setting | 12 months    |
| Frequency error                   | ±0.75 ppm          | ±1.5 ppm           | 12 months    |
| Deviation, voice peak             | ±2.5 kHz max       | ±2.5 kHz max       | 12 months    |
| Sensitivity, 12 dB SINAD          | 0.35 µV            | 0.45 µV            | 12 months    |
| VSWR at TX port                   | 1.3:1              | 1.5:1              | 12 months    |
| Battery electrolyte and terminals | Visual             | Visual             | Quarterly    |

#### 7. Regulatory and safety

7.1 A copy of the current station license shall be kept in the radio room.

7.2 Power, frequency, antenna height and location shall not be changed without a license modification. Contact the FCC licensing coordinator first.

7.3 The transmitter shall be keyed off and tagged before anyone works within 4 feet of the antenna.

7.4 The station shall be bonded to the radio room ground bar. Site grounding shall follow R56 and NEC Articles 250 and 810.

#### 8. Spares and support

8.1 One spare repeater is kept at the Boise radio lab.

8.2 Kestrel Radio ended sale of the KR-100U on 12/31/2021 and ends parts support on 12/31/2026. (Note added by document control, 02/2022.)

#### 9. Revision history

| **Rev** | **Date**   | **Change**                                                        | **By**     |
|---------|------------|-------------------------------------------------------------------|------------|
| A       | 03/2011    | First issue                                                       | R. Stevens |
| B       | 12/2012    | 12.5 kHz narrowbanding; emission 11K2F3E                          | R. Stevens |
| C       | 05/13/2019 | Removed installation steps (now MOP-RF-017); duplexer part number | R. Stevens |

## ULS\_license\_extract\_2026-07-06.csv

[Open the file](inputs/ULS_license_extract_2026-07-06.csv) · CSV table, 7 KB

| call\_sign | licensee | radio\_service | status | grant\_date | expiration\_date | loc\_no | loc\_type | city | county | state | latitude | longitude | ground\_elev\_m | antenna\_height\_agl\_m | station\_class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WQLX482 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 03/14/2020 | 03/14/2030 | 1 | Fixed | EMMETT | GEM | ID | 43.8735 | -116.4993 | 725 | 24.4 | FB2 |
| WQLX482 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 03/14/2020 | 03/14/2030 | 2 | Area, 32 km around loc 1 | EMMETT | GEM | ID |   |   |   |   | MO |
| WQLX482 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 03/14/2020 | 03/14/2030 | 2 | Area, 32 km around loc 1 | EMMETT | GEM | ID |   |   |   |   | MO |
| WQLX485 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 03/14/2020 | 03/14/2030 | 1 | Fixed | COUNCIL | ADAMS | ID | 44.7299 | -116.4382 | 897 | 19.8 | FB2 |
| WQLX485 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 03/14/2020 | 03/14/2030 | 2 | Area, 32 km around loc 1 | COUNCIL | ADAMS | ID |   |   |   |   | MO |
| WQLX485 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 03/14/2020 | 03/14/2030 | 2 | Area, 32 km around loc 1 | COUNCIL | ADAMS | ID |   |   |   |   | MO |
| WQNB917 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 11/02/2021 | 11/02/2031 | 1 | Fixed | GRANGEVILLE | IDAHO | ID | 45.9266 | -116.1222 | 1036 | 30.5 | FB2 |
| WQNB917 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 11/02/2021 | 11/02/2031 | 2 | Area, 32 km around loc 1 | GRANGEVILLE | IDAHO | ID |   |   |   |   | MO |
| WQNB917 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 11/02/2021 | 11/02/2031 | 2 | Area, 32 km around loc 1 | GRANGEVILLE | IDAHO | ID |   |   |   |   | MO |
| WQNB921 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 11/02/2021 | 11/02/2031 | 1 | Fixed | OROFINO | CLEARWATER | ID | 46.4794 | -116.2551 | 318 | 36.6 | FB2 |
| WQNB921 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 11/02/2021 | 11/02/2031 | 2 | Area, 32 km around loc 1 | OROFINO | CLEARWATER | ID |   |   |   |   | MO |
| WQNB921 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 11/02/2021 | 11/02/2031 | 2 | Area, 32 km around loc 1 | OROFINO | CLEARWATER | ID |   |   |   |   | MO |
| WQPT306 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 05/19/2022 | 05/19/2032 | 1 | Fixed | ST. MARIES | BENEWAH | ID | 47.3144 | -116.5627 | 667 | 18.3 | FB2 |
| WQPT306 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 05/19/2022 | 05/19/2032 | 2 | Area, 32 km around loc 1 | ST. MARIES | BENEWAH | ID |   |   |   |   | MO |
| WQPT306 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 05/19/2022 | 05/19/2032 | 2 | Area, 32 km around loc 1 | ST. MARIES | BENEWAH | ID |   |   |   |   | MO |
| WQPT311 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 05/19/2022 | 05/19/2032 | 1 | Fixed | PRIEST RIVER | BONNER | ID | 48.1810 | -116.9116 | 646 | 27.4 | FB2 |
| WQPT311 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 05/19/2022 | 05/19/2032 | 2 | Area, 32 km around loc 1 | PRIEST RIVER | BONNER | ID |   |   |   |   | MO |
| WQPT311 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 05/19/2022 | 05/19/2032 | 2 | Area, 32 km around loc 1 | PRIEST RIVER | BONNER | ID |   |   |   |   | MO |
| WQRD754 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 08/23/2023 | 08/23/2033 | 1 | Fixed | COLVILLE | STEVENS | WA | 48.5466 | -117.9055 | 493 | 45.7 | FB2 |
| WQRD754 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 08/23/2023 | 08/23/2033 | 2 | Area, 32 km around loc 1 | COLVILLE | STEVENS | WA |   |   |   |   | MO |
| WQRD754 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 08/23/2023 | 08/23/2033 | 2 | Area, 32 km around loc 1 | COLVILLE | STEVENS | WA |   |   |   |   | MO |
| WQRD758 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 08/23/2023 | 08/23/2033 | 1 | Fixed | OMAK | OKANOGAN | WA | 48.4110 | -119.5276 | 262 | 21.3 | FB2 |
| WQRD758 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 08/23/2023 | 08/23/2033 | 2 | Area, 32 km around loc 1 | OMAK | OKANOGAN | WA |   |   |   |   | MO |
| WQRD758 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 08/23/2023 | 08/23/2033 | 2 | Area, 32 km around loc 1 | OMAK | OKANOGAN | WA |   |   |   |   | MO |
| WQVH129 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 02/06/2018 | 02/06/2028 | 1 | Fixed | JOHN DAY | GRANT | OR | 44.4160 | -118.9530 | 944 | 15.2 | FB2 |
| WQVH129 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 02/06/2018 | 02/06/2028 | 2 | Area, 32 km around loc 1 | JOHN DAY | GRANT | OR |   |   |   |   | MO |
| WQVH129 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 02/06/2018 | 02/06/2028 | 2 | Area, 32 km around loc 1 | JOHN DAY | GRANT | OR |   |   |   |   | MO |
| WQVH133 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 02/06/2018 | 02/06/2028 | 1 | Fixed | LAKEVIEW | LAKE | OR | 42.1888 | -120.3458 | 1455 | 33.5 | FB2 |
| WQVH133 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 02/06/2018 | 02/06/2028 | 2 | Area, 32 km around loc 1 | LAKEVIEW | LAKE | OR |   |   |   |   | MO |
| WQVH133 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 02/06/2018 | 02/06/2028 | 2 | Area, 32 km around loc 1 | LAKEVIEW | LAKE | OR |   |   |   |   | MO |
| WQVH140 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Canceled | 02/06/2018 | 02/06/2028 | 1 | Fixed | HEPPNER | MORROW | OR | 45.3532 | -119.5578 | 612 | 18.3 | FB2 |
| WQZK604 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 06/10/2019 | 06/10/2029 | 1 | Fixed | NAMPA | CANYON | ID | 43.5788 | -116.5594 | 767 | 21.3 | FB2 |
| WQZK604 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 06/10/2019 | 06/10/2029 | 2 | Area, 32 km around loc 1 | NAMPA | CANYON | ID |   |   |   |   | MO |
| WQZK611 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 06/10/2019 | 06/10/2029 | 1 | Fixed | BOISE | ADA | ID | 43.6135 | -116.2035 | 824 | 30.5 | FB2 |
| WQZK611 | BANNOCK RIDGE WOOD PRODUCTS INC | IG | Active | 06/10/2019 | 06/10/2029 | 2 | Area, 32 km around loc 1 | BOISE | ADA | ID |   |   |   |   | MO |

… (more columns in the original file)
