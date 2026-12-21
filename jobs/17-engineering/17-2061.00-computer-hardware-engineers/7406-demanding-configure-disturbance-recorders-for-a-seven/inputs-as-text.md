# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR7\_Configuration\_Guide\_RevH.pdf

[Open the file](inputs/DR7_Configuration_Guide_RevH.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
7100-CG Rev H
Page 1
DR7 Disturbance Recorder
Configuration Guide
Document 7100-CG, Revision H, October 2025. Malletts Bay Instruments, Inc., Burlington, Vermont.
This guide gives the rules for building a DR7 to order. It covers hardware only. Settings are in the DR7
User Manual.
1. How a DR7 goes together
A recorder is one main chassis with a processor, a storage volume, input cards and any time,
communication or link modules it needs. One or two remote acquisition chassis can be added by fiber.
They carry input cards only. To the user, a main chassis and its remotes are one recorder with one
address.
Part
Slots
Height
Notes
DR7-C6
6
4U
Slot 1 is for the processor. Any other module fits any other slot.
DR7-C12
12
8U
As C6.
DR7-R5
5
3U
Analog and status cards in any slot. Takes its time and its platform security
from the main chassis. Up to 2 km of multimode fiber. Needs one port of a
DR7-RL2 in the main chassis.
Every plug-in module takes one slot. The supplies are part of the chassis and take no slots. Supplies
accept 48 to 250 Vdc.
2. Processors
Part
Sampling throughput,
samples/s
Phasor (PMU) output
Platform
DR7-P3
184,320
No
Standard. Password login, signed
firmware images.
DR7-P5
368,640
Yes, one stream, up to 40
phasors, P or M class
Standard, as P3.
DR7-P5S
368,640
As P5
Secure. Discrete TPM 2.0 root of trust,
measured boot, per-user accounts with
roles, RADIUS and LDAP, syslog.
Throughput used is the number of assigned analog inputs, main plus remote, times the sampling rate. All
inputs of a recorder run at the same rate, either 3,840 or 7,680 samples/s. Status inputs do not count.
The processor panel has two copper Ethernet ports (10/100BASE-T) and one IRIG-B input. None of them
takes a slot.
3. Analog inputs
An analog card has twelve 24-bit inputs in four banks of three. A bank is all voltage or all current, as the
table shows. Put the three phases of one voltage or current set in one bank so that they share a converter.
Single quantities, such as residual currents, may share a bank with each other in any mix. They may not
share a bank with a three-phase set. Unassigned inputs are not sampled or stored.

--- page 2 of 3 ---
7100-CG Rev H
Page 2
Part
Voltage banks
Current banks
DR7-AC12
0
4
DR7-AV12
4
0
DR7-AM12
2
2
AC12 and AM12 are for 5 A secondaries. AC12-1 is the 1 A version.
Computed channels. The processor can make up to 48 computed channels as a sum or difference of
sampled inputs on the same recorder, including inputs on a remote. Computed channels trigger and
appear in FR and DDR records like any input. They do not use throughput and are not written to the
continuous record.
4. Status inputs
A status card has 32 inputs. The wetting voltage is fixed by the part number (-125, -048 or -024) and is the
same for the whole card. Time tags are good to 0.1 ms relative to the recorder clock.
5. Storage
A recorder has one storage volume. It is a single storage module, or two identical modules run as a
mirrored pair. Modules cannot be added together to make a larger volume. All storage modules are
self-encrypting. Suffixes -F2 and -F3 are two drive families with the same fit and capacity. See the Product
Security register for certificates.
Capacities are decimal (1 GB = 109 bytes). Plan on 90 percent of the label capacity as usable. Set aside
120 GB of that for the system, SER, FR and DDR. That allowance covers 30 days in any record format and
at either sampling rate. The rest is for the continuous record.
The continuous record is written as COMTRADE files in the data file type chosen at setup: ASCII,
BINARY, BINARY32 or FLOAT32. Only assigned inputs are written.
Table 5-1. Continuous record, GB per day, BINARY files, 32 status inputs
Analog inputs
3,840 samples/s
7,680 samples/s
12
11.9
23.9
18
15.9
31.9
24
19.9
39.8
30
23.9
47.8
36
27.9
55.7
42
31.9
63.7
48
35.8
71.7

--- page 3 of 3 ---
7100-CG Rev H
Page 3
6. Time
Source
Time tag error at the recorder
Hardware
IRIG-B, DC level shift (B00x)
1 microsecond
Processor panel input
IRIG-B, amplitude modulated, 1 kHz carrier
(B12x)
0.5 ms
Processor panel input
GNSS
0.1 microsecond
DR7-TS-GNSS, one slot, antenna
included
None (free running)
Drifts up to 0.9 s per day
-
The time tag error applies to samples, status changes and phasors alike.
7. Communication
Part
Use
(processor panel)
Copper Ethernet to a station switch or router
DR7-NM-FX
Fiber Ethernet, 100BASE-FX
DR7-NM-V35
Synchronous serial circuit (DDS or DS0) to a V.35 CSU/DSU. Carries IP.
DR7-NM-LTE-H, DR7-NM-LTE-T
LTE cellular, private APN supported, 5 Mbit/s or better uplink in normal
coverage
A recorder needs one connection to the outside. The stream and file downloads can share it.
Table 7-1. C37.118.2 data frame and line rate, 16-bit integer, 60 frames/s, one status word
Phasors
Frame, bytes
Rate with UDP and IPv4 headers, kbit/s
4
40
32.6
8
56
40.3
12
72
48.0
16
88
55.7
20
104
63.4
24
120
71.0
28
136
78.7
32
152
86.4
8. Remote link
DR7-RL2 takes one slot in the main chassis and serves one or two DR7-R5. Samples from remotes are
aligned to the main clock to within 1 microsecond.
9. Revision notes
Rev H: added AM12, -F3 storage and NM-LTE-T. Rev G: P5S released. Rev F: withdrew the DR7-P1
processor.
```

## DR7\_Cost\_File\_2026-Q1.xlsx

[Open the file](inputs/DR7_Cost_File_2026-Q1.xlsx) · Excel workbook, 7 KB

**Sheet: Standard cost**

| DR7 cost file, 2026 Q1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fully burdened standard cost, USD. Frozen 5 January 2026, E. Flores. INTERNAL - do not send outside MBI. |   |   |   |   |   |   |
| Part number | Description | Std cost (USD) | On hand (2 Feb) | Lead time (weeks) | Source | Notes |
| DR7-C6 | Main chassis, 6 slot, 4U, dual supply, filler plates | 1480 | 11 | 6 | MBI |   |
| DR7-C12 | Main chassis, 12 slot, 8U, dual supply, filler plates | 2360 | 6 | 8 | MBI |   |
| DR7-R5 | Remote acquisition chassis, 5 slot, 3U, fiber port built in | 1690 | 4 | 8 | MBI |   |
| DR7-P3 | Processor, standard | 2150 | 9 | 10 | MBI |   |
| DR7-P5 | Processor, performance | 3900 | 5 | 12 | MBI |   |
| DR7-P5S | Processor, performance, secure platform | 5250 | 3 | 14 | MBI | Per-unit key injection, Arjun's bench |
| DR7-AC12 | Analog card, 12 current inputs, 5 A | 1240 | 22 | 9 | MBI |   |
| DR7-AC12-1 | Analog card, 12 current inputs, 1 A | 1240 | 3 | 9 | MBI | Export jobs mostly |
| DR7-AV12 | Analog card, 12 voltage inputs | 980 | 17 | 9 | MBI |   |
| DR7-AM12 | Analog card, 6 voltage + 6 current (5 A) | 1120 | 14 | 9 | MBI | Std cost reset Jan 2026 |
| DR7-DI32-125 | Status card, 32 inputs, 125 Vdc | 560 | 26 | 6 | MBI |   |
| DR7-DI32-048 | Status card, 32 inputs, 48 Vdc | 590 | 5 | 6 | MBI |   |
| DR7-DI32-024 | Status card, 32 inputs, 24 Vdc | 590 | 2 | 6 | MBI |   |
| DR7-ST480-F2 | Encrypted storage, 480 GB | 620 | 19 | 4 | Trailhead Memory TM-E2 | Old drive family, good stock |
| DR7-ST960-F2 | Encrypted storage, 960 GB | 890 | 24 | 4 | Trailhead Memory TM-E2 | Old drive family, good stock |
| DR7-ST1920-F2 | Encrypted storage, 1,920 GB | 1390 | 16 | 4 | Trailhead Memory TM-E2 | Old drive family, good stock |
| DR7-ST3840-F2 | Encrypted storage, 3,840 GB | 2400 | 2 | 8 | Trailhead Memory TM-E2 |   |
| DR7-ST480-F3 | Encrypted storage, 480 GB | 890 | 0 | 16 | Trailhead Memory TM-E3 |   |
| DR7-ST960-F3 | Encrypted storage, 960 GB | 1270 | 4 | 16 | Trailhead Memory TM-E3 |   |
| DR7-ST1920-F3 | Encrypted storage, 1,920 GB | 1980 | 0 | 18 | Trailhead Memory TM-E3 |   |
| DR7-ST3840-F3 | Encrypted storage, 3,840 GB | 3420 | 0 | 22 | Trailhead Memory TM-E3 | MOQ 1 |
| DR7-TS-GNSS | GNSS time module with antenna, 100 ft cable, surge arrestor | 1460 | 7 | 10 | MBI |   |
| DR7-NM-FX | Fiber Ethernet module, 100BASE-FX | 460 | 8 | 8 | MBI |   |
| DR7-NM-V35 | Synchronous serial module, V.35, to 2.048 Mbit/s | 540 | 6 | 8 | MBI |   |
| DR7-NM-LTE-H | LTE cellular module, Cat 4 | 690 | 14 | 6 | MBI carrier, Huawei ME909s-821 radio | 14 on the shelf since the 2021 order |
| DR7-NM-LTE-T | LTE cellular module, Cat 4 | 1180 | 2 | 12 | MBI carrier, Telit LE910C4 radio |   |
| DR7-RL2 | Remote link module, two fiber ports | 620 | 5 | 8 | MBI |   |
| LAB-REC | Assembly, wiring, burn-in and calibration, per main chassis | 1150 |   |   | MBI | Add once per recorder |
| LAB-REM | Assembly, wiring, burn-in and calibration, per remote chassis | 450 |   |   | MBI | Add once per DR7-R5 |

## DR7\_Crypto\_Cert\_Register.csv

[Open the file](inputs/DR7_Crypto_Cert_Register.csv) · CSV table, 2 KB

| Register updated 30 Jan 2026 - A. Little, Product Security |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| MBI part | Crypto module | Vendor | Standard | Level | CMVP cert | Validated | CMVP status 30 Jan 2026 | Used for | Remarks |
| DR7-ST480-F2 | TM-E2 SED controller fw 3.10 | Trailhead Memory | FIPS 140-2 | 2 | 4417 | 2022-08-23 | Active | Data at rest | AES-256 XTS |
| DR7-ST960-F2 | TM-E2 SED controller fw 3.10 | Trailhead Memory | FIPS 140-2 | 2 | 4417 | 2022-08-23 | Active | Data at rest | AES-256 XTS |
| DR7-ST1920-F2 | TM-E2 SED controller fw 3.10 | Trailhead Memory | FIPS 140-2 | 2 | 4417 | 2022-08-23 | Active | Data at rest | AES-256 XTS |
| DR7-ST3840-F2 | TM-E2 SED controller fw 3.10 | Trailhead Memory | FIPS 140-2 | 2 | 4417 | 2022-08-23 | Active | Data at rest | AES-256 XTS |
| DR7-ST480-F3 | TM-E3 SED controller fw 1.04 | Trailhead Memory | FIPS 140-3 | 2 | 5088 | 2025-09-16 | Active | Data at rest | AES-256 XTS; same mechanical outline as TM-E2 |
| DR7-ST960-F3 | TM-E3 SED controller fw 1.04 | Trailhead Memory | FIPS 140-3 | 2 | 5088 | 2025-09-16 | Active | Data at rest | AES-256 XTS; same mechanical outline as TM-E2 |
| DR7-ST1920-F3 | TM-E3 SED controller fw 1.04 | Trailhead Memory | FIPS 140-3 | 2 | 5088 | 2025-09-16 | Active | Data at rest | AES-256 XTS; same mechanical outline as TM-E2 |
| DR7-ST3840-F3 | TM-E3 SED controller fw 1.04 | Trailhead Memory | FIPS 140-3 | 2 | 5088 | 2025-09-16 | Active | Data at rest | AES-256 XTS; same mechanical outline as TM-E2 |
| DR7-P3 | CoreCrypt 3.2 | MBI | FIPS 140-3 | 1 | 4962 | 2025-03-11 | Active | TLS / SSH |   |
| DR7-P5 | CoreCrypt 3.2 | MBI | FIPS 140-3 | 1 | 4962 | 2025-03-11 | Active | TLS / SSH |   |
| DR7-P5S | CoreCrypt 3.2 | MBI | FIPS 140-3 | 1 | 4962 | 2025-03-11 | Active | TLS / SSH | P5S also holds keys in a discrete TPM 2.0 |

## GKTC\_RFP\_26-014.pdf

[Open the file](inputs/GKTC_RFP_26-014.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
GKTC RFP 26-014
Page 1
Granite & Kingdom Transmission Cooperative
41 Railroad Street, St. Johnsbury, Vermont
Request for Proposals 26-014
Disturbance Monitoring Recorders, Seven Stations
Item
Date or contact
Issued
14 January 2026
Questions close
Friday 20 February 2026, 4:00 pm. Answers go to all offerors.
Proposals due
Friday 6 March 2026, 2:00 pm
Intended award
24 April 2026
Contracting officer
Marcus Esposito, m.esposito@gktransco.org
Technical contact
Emeka Wheeler, P.E., System Protection, e.wheeler@gktransco.org (questions through the
contracting officer)
1. Purpose
GKTC is replacing the disturbance recorders at the seven stations in Attachment A. The new recorders give GKTC
the sequence of events recording (SER), fault recording (FR) and dynamic disturbance recording (DDR) data it must
hold under NERC Reliability Standard PRC-002, and feed synchrophasor data to the control center from selected
stations.
The offeror supplies configured, tested recorders and a set of spares. GKTC installs them. Attachments: A, Station
Schedule; B, Site Survey; C, System Map.
2. Funding and price
2.1 This project is paid for in part by a U.S. Department of Energy financial assistance award to GKTC
(DE-GD0000947). The award is subject to 2 CFR Part 200. The successful offeror shall furnish nothing that GKTC
would be prohibited from buying with award funds.
2.2 DOE has granted a Build America, Buy America waiver for the recorders. No domestic content certificate is
needed.
2.3 The total firm price shall not exceed $245,000. That figure covers the recorders, spares, factory acceptance test,
freight, documentation and training. A proposal above it will be rejected.
3. Recording and reporting requirements
3.1 Scope of monitoring. At each station the recorder shall monitor the buses marked as identified in Attachment A,
and every element connected at those buses for which PRC-002 Requirement R3 calls for fault recording current
data. GKTC is not buying monitoring of other elements. A transformer is monitored on one winding only, at the CT
location given in Attachment A.
3.2 Quantities, voltage. Phase-to-neutral voltage of each phase of each identified bus.
3.3 Quantities, current. Each phase current, and the residual or neutral current, of each monitored element. Where
Attachment A shows two CT sets for an element, the recorder shall take in both sets. GKTC will not parallel them. A
single residual circuit is available at the recorder terminal blocks for every 230 kV and 345 kV line terminal,
including those with two CT sets.
3.4 Status. Every Class A contact in Attachment A, time-tagged to 1 ms or better.

--- page 2 of 3 ---
GKTC RFP 26-014
Page 2
3.5 Records. FR records, DDR records and a continuous waveform record (CWR) shall be kept on the recorder and
be retrievable as follows.
Record
Rate
Retention
Format
SER
On change of state
30 days
ASCII comma-separated values
FR
64 samples per cycle (3,840
samples/s) minimum
30 days
IEEE C37.111-2013, data file type FLOAT32; files
named to IEEE C37.232
DDR
60 records/s
30 days
As FR
CWR
64 samples per cycle minimum. All
connected analog inputs and all
connected status inputs.
14 calendar days
Stored as COMTRADE files, IEEE C37.111-2013, data
file type FLOAT32. Conversion on export is not
accepted. Files are not to be compressed.
3.6 Synchrophasors. Where Attachment A requires it, the recorder shall send one data stream to the control center in
IEEE C37.118.2 format at 60 frames per second, by UDP over IP (IPv4), on the station's circuit to the control center.
Measurement performance shall meet IEEE C37.118.1 at the recorder terminals. The stream carries:
   (a) for each identified bus at 200 kV and above, the voltage phasors VA, VB, VC and V1;
   (b) for each line terminal at 200 kV and above, the current phasors IA, IB, IC and I1;
   (c) frequency and rate of change of frequency;
   (d) one 16-bit digital status word, and no analog words.
Phasors, frequency and rate of change of frequency shall be in floating-point format.
3.7 Time. All records shall be synchronized to within 2 ms of UTC.
4. Security requirements
4.1 All stored records shall be encrypted at rest at every station by a cryptographic module validated to FIPS 140. The
validation shall be on the CMVP active list on the delivery date of the lot. Modules on the historical list are not
accepted.
4.2 Any station that meets a Medium Impact criterion of NERC CIP-002 Attachment 1 on the delivery date shall be
furnished with: (a) a secure platform, meaning a hardware root of trust, measured boot, and individually authenticated
users with role-based access; and (b) mirrored storage, so that the loss of one storage module loses no records.
4.3 GKTC's ratings from its last periodic review are in Attachment A. No listed station is rated on account of
generation, an IROL, a nuclear plant interface, a remedial action scheme, load shedding or control center functions.
4.4 A cellular connection through GKTC's private APN may be used in place of the existing circuit at a station that
does not meet a Medium Impact criterion. It shall not be used at a station that does.
4.5 CT, voltage and status wiring shall not be run between control houses. Fiber may be used where Attachment B
shows it.
5. Desirable features
Each feature below earns the points shown for each station where it is offered in full. There is no credit for part of a
feature at a station.
Ref
Feature
Stations
Points per
station
D1
FR and CWR at 128 samples per cycle (7,680 samples/s) on all analog
inputs at the station
MOL, HBK, STG
4
D2
Residual current of every 230 kV and 345 kV line terminal recorded
from a directly connected input
MOL, HBK, STG, BNF,
GLD
2

--- page 3 of 3 ---
GKTC RFP 26-014
Page 3
Ref
Feature
Stations
Points per
station
D3
All Class B contacts in Attachment A monitored, in addition to Class A
All seven
1
D4
Synchrophasor output to 3.6 at stations where Attachment A does not
require it
HBK, GLD
5
D5
Mirrored storage where 4.2 does not require it
Any station where 4.2 does
not apply
3
6. Spares
One spare shall be furnished for each part number of plug-in module used anywhere in the offer: processor, storage,
analog, status, time, communication and link modules. One of each covers all seven stations. Chassis are not spared.
Spares ship with Lot 2.
7. Delivery
Lot
Stations
Delivery date
1
STG, BNF, VIC, LUN
5 October 2026
2
MOL, HBK, GLD, and all spares
16 November 2026
GKTC has no warehouse space. Lots will not be accepted before their delivery dates.
8. Evaluation
8.1 Proposals are first checked against Sections 2, 3, 4, 6 and 7. A proposal that takes exception to any of those
sections is set aside.
8.2 The remaining proposals are ranked by total points under Section 5. Price under the ceiling earns no credit. Ties
go to the lower price.
8.3 The award will be a firm fixed price. The configuration in the proposal becomes part of the contract.
9. Proposal contents
A configuration for each station showing every module by slot and what is wired to it; calculations for storage and for
communication loading; a list of the cryptographic modules offered with certificate numbers; a table of Section 5
features offered by station; and a price.
```

## GKTC\_RFP\_26-014\_Addendum\_1.pdf

[Open the file](inputs/GKTC_RFP_26-014_Addendum_1.pdf) · PDF, 4 KB

```
GKTC RFP 26-014, Addendum 1
Page 1
Granite & Kingdom Transmission Cooperative
RFP 26-014, Addendum 1
Issued 9 February 2026 by Marcus Esposito, Contracting Officer. This addendum is part of the RFP. Acknowledge it
in your proposal. Dates in the RFP do not change.
Part 1. Change to scope
Line 3521, Hollow Brook to Moose Ledge, 345 kV, 23.4 miles, is under construction. Energization is planned for 14
August 2026. It was left out of the RFP in error. The recorders shall cover it as if it were listed in Attachment A.
At Hollow Brook the line enters a new Bay 3 with breakers 31 and 32. The current circuits of the two breakers are
paralleled in the yard and arrive as one set of three. At Moose Ledge the line takes the equipped spare position.
Additional contacts are below. Wetting is 125 Vdc at both stations.
Station
Device
Contact
Class
HBK
31
Breaker position 52a
A
HBK
32
Breaker position 52a
A
HBK
31
Breaker failure lockout 86BF
B
HBK
32
Breaker failure lockout 86BF
B
HBK
31
Trip coil 1 monitor
B
HBK
32
Trip coil 1 monitor
B
HBK
3521
Primary relay trip 21P
A
HBK
3521
Secondary relay trip 21S
A
HBK
3521
Pilot channel alarm
B
MOL
3521
Primary relay trip 21P (345 kV control house)
A
MOL
3521
Secondary relay trip 21S (345 kV control house)
A
MOL
3521
Pilot channel alarm (345 kV control house)
B
Part 2. Questions and answers
Q1. May we offer a recorder that stores 16-bit COMTRADE files and converts them when they are downloaded?
A1. No. See 3.5. Our analysis software reads the files in place.
Q2. The 115 V control power at some stations is not mentioned. What is the recorder supply?
A2. Station battery at every station, as given in Attachment B. Two feeds are available.
Q3. Do spares have to include chassis or fiber patch leads?
A3. No. See Section 6.
Q4. Will GKTC accept an alternate with fewer phasors at Barnet Falls, or 30 frames per second?
A4. No. The control center application needs the full set at 60 frames per second from every station that sends.
Q5. Can a higher capacity circuit be ordered at Barnet Falls or Guildhall before delivery?
A5. No. The carrier has no facilities. Offerors may use 4.4.
Q6. Does the residual current have to be a separate input?
A6. PRC-002 governs. See also feature D2.
Q7. Is one recorder per station required?
A7. No. Offer what you think best, but records from one station shall be available from one address.
```

## GKTC\_RFP\_26-014\_Att\_A\_Station\_Schedule.xlsx

[Open the file](inputs/GKTC_RFP_26-014_Att_A_Station_Schedule.xlsx) · Excel workbook, 24 KB

**Sheet: Stations**

| RFP 26-014 Attachment A - Station Schedule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev 1, 12 January 2026. Issued with the RFP. Site conditions are in Attachment B. |   |   |   |   |   |   |   |   |
| Station | Name | Location | Voltage (kV) | CIP-002 impact rating | Rating reviewed | Synchrophasor output required (RFP 3.6) | Control houses | Delivery lot |
| MOL | Moose Ledge | Concord, VT | 345/115 | Medium | 2024-11-18 | Yes | 2 | Lot 2 |
| HBK | Hollow Brook | Lunenburg, VT | 345/115 | Low | 2024-11-18 | No | 1 | Lot 2 |
| STG | Stannard Gap | Walden, VT | 345/115 | Low | 2024-11-18 | Yes | 1 | Lot 1 |
| BNF | Barnet Falls | Barnet, VT | 230/115 | Low | 2024-11-18 | Yes | 1 | Lot 1 |
| GLD | Guildhall | Guildhall, VT | 230/115 | Low | 2024-11-18 | No | 2 | Lot 2 |
| VIC | Victory | Victory, VT | 115/34.5 | Low | 2024-11-18 | No | 1 | Lot 1 |
| LUN | Lunenburg Road | Lunenburg, VT | 115/12.47 | Low | 2024-11-18 | No | 1 | Lot 1 |

**Sheet: Buses**

| Buses |   |   |   |   |   |
|---|---|---|---|---|---|
| Buses marked Yes were identified under PRC-002 R1 in the 2024 study. |   |   |   |   |   |
| Station | Bus | kV | Identified bus (PRC-002 R1) | Voltage source | Secondary terminates in |
| MOL | 345-A | 345 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | 345 kV control house |
| MOL | 345-B | 345 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | 345 kV control house |
| MOL | 115-1 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | 115 kV control house |
| MOL | 115-2 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | 115 kV control house |
| MOL | 34.5-1 | 34.5 | No | PT, not offered | 115 kV control house |
| HBK | 345-1 | 345 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| HBK | 345-2 | 345 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| HBK | 115-1 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| HBK | 12.5-1 | 12.47 | No | PT, not offered | Control house |
| STG | 345-1 | 345 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| STG | 345-2 | 345 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| STG | 115-1 | 115 | No | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| BNF | 230-N | 230 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| BNF | 230-S | 230 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| BNF | 115-1 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| BNF | 46-1 | 46 | No | PT, not offered | Control house |
| GLD | 230-1 | 230 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | 230 kV control house |
| GLD | 115-1 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | 115 kV control house |
| GLD | 34.5-1 | 34.5 | No | PT, not offered | 115 kV control house |
| VIC | 115-1 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| VIC | 115-2 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| VIC | 34.5-1 | 34.5 | No | PT, not offered | Control house |
| LUN | 115-1 | 115 | Yes | 3-ph PT/CCVT secondary, 115 V L-L, wye | Control house |
| LUN | 12.5-1 | 12.47 | No | PT, not offered | Control house |

**Sheet: Elements**

| Elements connected at each station |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| CT secondaries listed are those that can be brought to the recorder terminal blocks. Residual circuits: see RFP 3.3. |   |   |   |   |   |   |   |   |   |
| Station | Element | Type | kV | Bus or position | Remote terminal | CT sec. | CT circuits available | CT secondary terminates in | Notes |
| MOL | 3410 | Transmission line | 345 | Bay 1 | Stannard Gap (STG) | 5 A | 1 set of 3 (paralleled) | 345 kV control house | Double-circuit tower with 3411 |
| MOL | 3411 | Transmission line | 345 | Bay 1 | Stannard Gap (STG) | 5 A | 1 set of 3 (paralleled) | 345 kV control house | Double-circuit tower with 3410 |
| MOL | 3420 | Transmission line | 345 | Bay 2 | Deerfield Notch (Tri-River Electric) | 5 A | 1 set of 3 (paralleled) | 345 kV control house |   |
| MOL | 3430 | Transmission line | 345 | Bay 3 | Upper Ammo (White Hills Power) | 5 A | 1 set of 3 (paralleled) | 345 kV control house |   |
| MOL | T1 | Transformer | 345/115 | Bay 2 | - | 5 A | 1 set of 3 (paralleled) | 345 kV control house | 448 MVA auto; CTs on 345 kV side |
| MOL | T2 | Transformer | 345/115 | Bay 3 | - | 5 A | 1 set of 3 (paralleled) | 345 kV control house | 448 MVA auto; CTs on 345 kV side |
| MOL | Bay 4 | Spare position | 345 | Bay 4, breakers 45 and 46 | - | 5 A | 1 set of 3 (paralleled) | 345 kV control house | Equipped position, no line; CTs paralleled and shorted at TB-14 |
| MOL | R1 | Shunt reactor | 345 | Bay 1, on 3410 | - | 5 A | 1 set of 3 (paralleled) | 345 kV control house | 50 MVAR |
| MOL | K101 | Transmission line | 115 | 115-1 | Granby | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| MOL | K102 | Transmission line | 115 | 115-1 | Victory (VIC) | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| MOL | K103 | Transmission line | 115 | 115-2 | East Haven | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| MOL | K104 | Transmission line | 115 | 115-2 | Lunenburg Road (LUN) | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| MOL | T3 | Transformer | 115/34.5 | 115-2 | - | 5 A | 1 set of 3 (paralleled) | 115 kV control house | 30 MVA |
| MOL | C1 | Capacitor bank | 115 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | 115 kV control house | 36 MVAR |
| MOL | BT-12 | Bus tie | 115 | 115-1 to 115-2 | - | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| MOL | 34G1 | Distribution feeder | 34.5 | 34.5-1 | Concord village | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| MOL | 34G2 | Distribution feeder | 34.5 | 34.5-1 | Kirby | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| HBK | 3470 | Transmission line | 345 | Bay 1 | Crescent Range (White Hills Power) | 5 A | 2 sets of 3 (one per breaker) | Control house | Breaker CTs brought in separately, not paralleled |
| HBK | 3480 | Transmission line | 345 | Bay 2 | Pontook (Tri-River Electric) | 5 A | 2 sets of 3 (one per breaker) | Control house | Breaker CTs brought in separately, not paralleled |
| HBK | T1 | Transformer | 345/115 | Bay 2 | - | 5 A | 1 set of 3 (paralleled) | Control house | 300 MVA auto; CTs on 345 kV side |
| HBK | H201 | Transmission line | 115 | 115-1 | Guildhall (GLD) | 5 A | 1 set of 3 (paralleled) | Control house |   |
| HBK | H202 | Transmission line | 115 | 115-1 | Gilman Mill | 5 A | 1 set of 3 (paralleled) | Control house |   |
| HBK | H203 | Transmission line | 115 | 115-1 | Dalton | 5 A | 1 set of 3 (paralleled) | Control house |   |
| HBK | T2 | Transformer | 115/12.47 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | Control house | 12 MVA |
| HBK | 12H1 | Distribution feeder | 12.47 | 12.5-1 | Lunenburg village | 5 A | 1 set of 3 (paralleled) | Control house |   |
| STG | 3410 | Transmission line | 345 | Bay 1 | Moose Ledge (MOL) | 5 A | 1 set of 3 (paralleled) | Control house | Double-circuit tower with 3411 |
| STG | 3411 | Transmission line | 345 | Bay 2 | Moose Ledge (MOL) | 5 A | 1 set of 3 (paralleled) | Control house | Double-circuit tower with 3410 |
| STG | 3450 | Transmission line | 345 | Bay 3 | Orange Heights (Central Vermont Grid) | 5 A | 1 set of 3 (paralleled) | Control house |   |
| STG | T1 | Transformer | 345/115 | Bay 3 | - | 5 A | 1 set of 3 (paralleled) | Control house | 300 MVA auto; CTs on 345 kV side |
| STG | S301 | Transmission line | 115 | 115-1 | Hardwick Lake | 5 A | 1 set of 3 (paralleled) | Control house |   |
| STG | S302 | Transmission line | 115 | 115-1 | Danville | 5 A | 1 set of 3 (paralleled) | Control house |   |
| STG | S303 | Transmission line | 115 | 115-1 | Cabot Plains | 5 A | 1 set of 3 (paralleled) | Control house |   |
| STG | C1 | Capacitor bank | 115 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | Control house | 24 MVAR |
| BNF | 2301 | Transmission line | 230 | 230-N | Monroe Dam (Tri-River Electric) | 5 A | 1 set of 3 (paralleled) | Control house |   |
| BNF | 2302 | Transmission line | 230 | 230-S | Guildhall (GLD) | 5 A | 1 set of 3 (paralleled) | Control house |   |
| BNF | T1 | Transformer | 230/115 | 230-N | - | 5 A | 1 set of 3 (paralleled) | Control house | 150 MVA auto; CTs on 230 kV side |
| BNF | T2 | Transformer | 230/115 | 230-S | - | 5 A | 1 set of 3 (paralleled) | Control house | 150 MVA auto; CTs on 230 kV side |
| BNF | B401 | Transmission line | 115 | 115-1 | Ryegate | 5 A | 1 set of 3 (paralleled) | Control house |   |
| BNF | B402 | Transmission line | 115 | 115-1 | McIndoe | 5 A | 1 set of 3 (paralleled) | Control house |   |
| BNF | T3 | Transformer | 115/46 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | Control house | 25 MVA |
| BNF | 230-BT | Bus tie | 230 | 230-N to 230-S | - | 5 A | 1 set of 3 (paralleled) | Control house |   |
| BNF | 46B1 | Distribution feeder | 46 | 46-1 | Barnet Center | 5 A | 1 set of 3 (paralleled) | Control house |   |
| GLD | 2302 | Transmission line | 230 | 230-1 | Barnet Falls (BNF) | 5 A | 1 set of 3 (paralleled) | 230 kV control house |   |
| GLD | 2303 | Transmission line | 230 | 230-1 | Northumberland (White Hills Power) | 5 A | 1 set of 3 (paralleled) | 230 kV control house |   |
| GLD | T1 | Transformer | 230/115 | 230-1 | - | 5 A | 1 set of 3 (paralleled) | 230 kV control house | 150 MVA auto; CTs on 230 kV side |
| GLD | H201 | Transmission line | 115 | 115-1 | Hollow Brook (HBK) | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| GLD | G501 | Transmission line | 115 | 115-1 | Maidstone | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| GLD | G502 | Transmission line | 115 | 115-1 | Granby | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| GLD | G503 | Transmission line | 115 | 115-1 | Stratford Bog | 5 A | 1 set of 3 (paralleled) | 115 kV control house |   |
| GLD | T2 | Transformer | 115/34.5 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | 115 kV control house | 20 MVA |
| GLD | C1 | Capacitor bank | 115 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | 115 kV control house | 18 MVAR |
| VIC | K102 | Transmission line | 115 | 115-1 | Moose Ledge (MOL) | 5 A | 1 set of 3 (paralleled) | Control house |   |
| VIC | V601 | Transmission line | 115 | 115-1 | Burke Hollow | 5 A | 1 set of 3 (paralleled) | Control house |   |
| VIC | V602 | Transmission line | 115 | 115-1 | Granby | 5 A | 1 set of 3 (paralleled) | Control house |   |
| VIC | V603 | Transmission line | 115 | 115-2 | Gallup Mills | 5 A | 1 set of 3 (paralleled) | Control house |   |
| VIC | V604 | Transmission line | 115 | 115-2 | Kirby Mtn | 5 A | 1 set of 3 (paralleled) | Control house |   |
| VIC | T1 | Transformer | 115/34.5 | 115-1 | - | 5 A | 1 set of 3 (paralleled) | Control house | 20 MVA |

… (8 more rows in the original file)

**Sheet: Status contacts**

| Status contacts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Class A = required. Class B = desirable (RFP Section 5). Class C = listed for information, not part of this procurement. |   |   |   |   |   |   |
| Station | Control house | Device | Contact | Class | Terminals | Wetting |
| MOL | 345 kV control house | 11 | Breaker position 52a | A | TB21-1/2 | 125 Vdc |
| MOL | 345 kV control house | 11 | Breaker failure lockout 86BF | B | TB21-3/4 | 125 Vdc |
| MOL | 345 kV control house | 11 | Trip coil 1 monitor | B | TB21-5/6 | 125 Vdc |
| MOL | 345 kV control house | 12 | Breaker position 52a | A | TB21-7/8 | 125 Vdc |
| MOL | 345 kV control house | 12 | Breaker failure lockout 86BF | B | TB21-9/10 | 125 Vdc |
| MOL | 345 kV control house | 12 | Trip coil 1 monitor | B | TB21-11/12 | 125 Vdc |
| MOL | 345 kV control house | 13 | Breaker position 52a | A | TB21-13/14 | 125 Vdc |
| MOL | 345 kV control house | 13 | Breaker failure lockout 86BF | B | TB21-15/16 | 125 Vdc |
| MOL | 345 kV control house | 13 | Trip coil 1 monitor | B | TB21-17/18 | 125 Vdc |
| MOL | 345 kV control house | 21 | Breaker position 52a | A | TB21-19/20 | 125 Vdc |
| MOL | 345 kV control house | 21 | Breaker failure lockout 86BF | B | TB21-21/22 | 125 Vdc |
| MOL | 345 kV control house | 21 | Trip coil 1 monitor | B | TB21-23/24 | 125 Vdc |
| MOL | 345 kV control house | 22 | Breaker position 52a | A | TB21-25/26 | 125 Vdc |
| MOL | 345 kV control house | 22 | Breaker failure lockout 86BF | B | TB21-27/28 | 125 Vdc |
| MOL | 345 kV control house | 22 | Trip coil 1 monitor | B | TB21-29/30 | 125 Vdc |
| MOL | 345 kV control house | 23 | Breaker position 52a | A | TB21-31/32 | 125 Vdc |
| MOL | 345 kV control house | 23 | Breaker failure lockout 86BF | B | TB21-33/34 | 125 Vdc |
| MOL | 345 kV control house | 23 | Trip coil 1 monitor | B | TB21-35/36 | 125 Vdc |
| MOL | 345 kV control house | 31 | Breaker position 52a | A | TB21-37/38 | 125 Vdc |
| MOL | 345 kV control house | 31 | Breaker failure lockout 86BF | B | TB21-39/40 | 125 Vdc |
| MOL | 345 kV control house | 31 | Trip coil 1 monitor | B | TB21-41/42 | 125 Vdc |
| MOL | 345 kV control house | 32 | Breaker position 52a | A | TB21-43/44 | 125 Vdc |
| MOL | 345 kV control house | 32 | Breaker failure lockout 86BF | B | TB21-45/46 | 125 Vdc |
| MOL | 345 kV control house | 32 | Trip coil 1 monitor | B | TB21-47/48 | 125 Vdc |
| MOL | 345 kV control house | 33 | Breaker position 52a | A | TB22-1/2 | 125 Vdc |
| MOL | 345 kV control house | 33 | Breaker failure lockout 86BF | B | TB22-3/4 | 125 Vdc |
| MOL | 345 kV control house | 33 | Trip coil 1 monitor | B | TB22-5/6 | 125 Vdc |
| MOL | 345 kV control house | 45 | Breaker position 52a | A | TB22-7/8 | 125 Vdc |
| MOL | 345 kV control house | 45 | Breaker failure lockout 86BF | B | TB22-9/10 | 125 Vdc |
| MOL | 345 kV control house | 45 | Trip coil 1 monitor | B | TB22-11/12 | 125 Vdc |
| MOL | 345 kV control house | 46 | Breaker position 52a | A | TB22-13/14 | 125 Vdc |
| MOL | 345 kV control house | 46 | Breaker failure lockout 86BF | B | TB22-15/16 | 125 Vdc |
| MOL | 345 kV control house | 46 | Trip coil 1 monitor | B | TB22-17/18 | 125 Vdc |
| MOL | 115 kV control house | K101 | Breaker position 52a | A | TB41-1/2 | 125 Vdc |
| MOL | 115 kV control house | K101 | Breaker failure lockout 86BF | B | TB41-3/4 | 125 Vdc |
| MOL | 115 kV control house | K101 | Trip coil 1 monitor | B | TB41-5/6 | 125 Vdc |
| MOL | 115 kV control house | K102 | Breaker position 52a | A | TB41-7/8 | 125 Vdc |
| MOL | 115 kV control house | K102 | Breaker failure lockout 86BF | B | TB41-9/10 | 125 Vdc |
| MOL | 115 kV control house | K102 | Trip coil 1 monitor | B | TB41-11/12 | 125 Vdc |
| MOL | 115 kV control house | K103 | Breaker position 52a | A | TB41-13/14 | 125 Vdc |
| MOL | 115 kV control house | K103 | Breaker failure lockout 86BF | B | TB41-15/16 | 125 Vdc |
| MOL | 115 kV control house | K103 | Trip coil 1 monitor | B | TB41-17/18 | 125 Vdc |
| MOL | 115 kV control house | K104 | Breaker position 52a | A | TB41-19/20 | 125 Vdc |
| MOL | 115 kV control house | K104 | Breaker failure lockout 86BF | B | TB41-21/22 | 125 Vdc |
| MOL | 115 kV control house | K104 | Trip coil 1 monitor | B | TB41-23/24 | 125 Vdc |
| MOL | 115 kV control house | BT12 | Breaker position 52a | A | TB41-25/26 | 125 Vdc |
| MOL | 115 kV control house | BT12 | Breaker failure lockout 86BF | B | TB41-27/28 | 125 Vdc |
| MOL | 115 kV control house | BT12 | Trip coil 1 monitor | B | TB41-29/30 | 125 Vdc |
| MOL | 115 kV control house | T1L | Breaker position 52a | A | TB41-31/32 | 125 Vdc |
| MOL | 115 kV control house | T1L | Breaker failure lockout 86BF | B | TB41-33/34 | 125 Vdc |
| MOL | 115 kV control house | T1L | Trip coil 1 monitor | B | TB41-35/36 | 125 Vdc |
| MOL | 115 kV control house | T2L | Breaker position 52a | A | TB41-37/38 | 125 Vdc |
| MOL | 115 kV control house | T2L | Breaker failure lockout 86BF | B | TB41-39/40 | 125 Vdc |
| MOL | 115 kV control house | T2L | Trip coil 1 monitor | B | TB41-41/42 | 125 Vdc |
| MOL | 345 kV control house | 3410 | Primary relay trip 21P | A | TB22-19/20 | 125 Vdc |
| MOL | 345 kV control house | 3410 | Secondary relay trip 21S | A | TB22-21/22 | 125 Vdc |
| MOL | 345 kV control house | 3410 | Pilot channel alarm | B | TB22-23/24 | 125 Vdc |

… (309 more rows in the original file)

## GKTC\_RFP\_26-014\_Att\_B\_Site\_Survey.docx

[Open the file](inputs/GKTC_RFP_26-014_Att_B_Site_Survey.docx) · Word document, 38 KB

#### RFP 26-014 Attachment B: Site Survey

Walkdowns by E. Wheeler and relay crew, 6 October to 14 November 2025. Station battery voltage is also the wetting voltage for status contacts. Rack space is what is free in one 19-inch rack for the recorder, after the old recorder is removed. All control houses are heated and have air conditioning. No station has PTP.

##### Moose Ledge (MOL), walked 6 and 7 October

| Control houses            | 345 kV house and 115 kV house, 910 ft apart by cable trench                           |
|---------------------------|---------------------------------------------------------------------------------------|
| Battery                   | 125 Vdc in each house                                                                 |
| Free rack space           | 345 kV house 16U; 115 kV house 10U                                                    |
| Circuit to control center | Station router in 345 kV house, copper Ethernet port free, 10 Mbit/s on company fiber |

Two dark multimode pairs run between the houses (installed 2017, tested at 1.1 dB). They are reserved for this project.

The station clock is in the 345 kV house. It is GNSS disciplined and has B002 and B122 outputs. One of each is free. There is no clock in the 115 kV house.

The equipped position in Bay 4 has its CTs landed and shorted at TB-14 in the 345 kV house. Breakers 45 and 46 are in service as a tie between the main buses.

##### Hollow Brook (HBK), walked 9 October

| Control houses            | One                                                                   |
|---------------------------|-----------------------------------------------------------------------|
| Battery                   | 125 Vdc                                                               |
| Free rack space           | 12U                                                                   |
| Circuit to control center | Station router, copper Ethernet port free, 10 Mbit/s on company fiber |

Station clock replaced in 2023. Outputs are B002 on four BNCs, two of them free, and B122 on two BNCs, both free.

Grading for a new bay was in progress on the north side on the day of the visit. The control house has room for it and no extension is planned.

##### Stannard Gap (STG), walked 21 October

| Control houses            | One                                                                   |
|---------------------------|-----------------------------------------------------------------------|
| Battery                   | 125 Vdc                                                               |
| Free rack space           | 12U                                                                   |
| Circuit to control center | Station router, copper Ethernet port free, 10 Mbit/s on company fiber |

The clock is from 2009. Its two B002 outputs feed the primary and secondary line relays on daisy chains and the crew measured both at the bottom of the allowed level. Protection will not allow anything else on them. One B122 output is free and reads correctly on the old recorder.

Good sky view from the east parapet. Cable run to the rack is about 70 ft.

##### Barnet Falls (BNF), walked 22 October

| Control houses            | One                                                                                |
|---------------------------|------------------------------------------------------------------------------------|
| Battery                   | 125 Vdc                                                                            |
| Free rack space           | 10U                                                                                |
| Circuit to control center | One leased DS0, 64 kbit/s clear channel, V.35 at the CSU/DSU. No router, no fiber. |

The clock has a B002 output free.

The crew ran a carrier test while on site. Cellular is usable: LTE at -84 dBm inside the control house, better outside. The old recorder is polled once a week on the DS0.

##### Guildhall (GLD), walked 4 November

| Control houses            | 230 kV house and 115 kV house, 640 ft apart                                                             |
|---------------------------|---------------------------------------------------------------------------------------------------------|
| Battery                   | 125 Vdc in each house                                                                                   |
| Free rack space           | 230 kV house 10U; 115 kV house 5U                                                                       |
| Circuit to control center | One leased DS0, 64 kbit/s clear channel, V.35, in the 230 kV house. No router, no fiber to the outside. |

One spare multimode pair between the houses is available for the recorder.

There is no station clock in either house. Relays free-run and are set by hand. The 230 kV house roof has a clear view and an unused mast with a ground lead, about 60 ft of cable from the rack.

LTE at -91 dBm in the 230 kV house.

##### Victory (VIC), walked 6 November

| Control houses            | One                                                                      |
|---------------------------|--------------------------------------------------------------------------|
| Battery                   | 125 Vdc                                                                  |
| Free rack space           | 9U                                                                       |
| Circuit to control center | Station router, copper Ethernet port free, 2 Mbit/s on company microwave |

The clock has a B122 output free. All B002 outputs are in use.

Snow on the access road by the time we left. The gate lock is seized and needs replacing.

##### Lunenburg Road (LUN), walked 14 November

| Control houses            | One, 1961 building                                                       |
|---------------------------|--------------------------------------------------------------------------|
| Battery                   | 48 Vdc, with no 125 Vdc source on site                                   |
| Free rack space           | 4U. The rest of the rack holds carrier sets that stay.                   |
| Circuit to control center | Station router, copper Ethernet port free, 2 Mbit/s on company microwave |

The clock has a B122 output free and no B002 output.

No room for a second rack. The door clearance is 28 inches.

## GKTC\_RFP\_26-014\_Att\_C\_System\_Map.pdf

[Open the file](inputs/GKTC_RFP_26-014_Att_C_System_Map.pdf) · PDF, 36 KB

```
3410
3411
3420
3430
3450
3470
3480
2301
2302
2303
K102
K104
H201
345 kV
230 kV
115 kV (between RFP stations only)
GKTC station in RFP 26-014
Neighboring utility station
GKTC drawing SM-004 Rev 11. Not to scale. Other 115 kV and lower lines not shown.
RFP 26-014 Attachment C: System Map, lines in service at 31 March 2025
Moose Ledge (MOL)
Hollow Brook (HBK)
Stannard Gap (STG)
Barnet Falls (BNF)
Guildhall (GLD)
Victory (VIC)
Lunenburg
Road (LUN)
Orange Heights
(Central Vermont Grid)
Deerfield Notch
(Tri-River Electric)
Upper Ammo
(White Hills Power)
Crescent Range
(White Hills Power)
Pontook
(Tri-River Electric)
Monroe Dam
(Tri-River Electric)
Northumberland
(White Hills Power)
```

## RE\_GKTC\_bid\_numbers.eml

[Open the file](inputs/RE_GKTC_bid_numbers.eml) · email, 2 KB

```
From: Elizabeth Flores <e.flores@mallettsbayinst.com>
To: Yolanda Burke <y.burke@mallettsbayinst.com>
Cc: Omar Herrera <o.herrera@mallettsbayinst.com>, Harold Hunter <h.hunter@mallettsbayinst.com>
Date: Fri, 13 Feb 2026 16:42:07 -0500
Subject: RE: RE: GKTC bid - numbers

Yolanda,

Here is what finance will sign for GKTC. Assume we price at their ceiling, since they give nothing for coming in under.

Off the top, as a percentage of price:
  Gross margin      34.0%   (board floor for fixed-price jobs, no exceptions this year)
  Commission         1.5%
  Warranty reserve   2.5%

Job costs, fixed whatever the configuration:
  Project engineering   152 h at $94/h
  Factory acceptance    $5,600
  Freight, two lots     $3,650
  Docs and training     $3,752

What is left is for hardware: chassis, modules, spares, and the LAB lines in the cost file, all at standard cost. Use the Q1 file. Material in stock is carried at the same standard, so using stock does not change the number.

I don't want to see it go over. If it has to, it goes to the board and they next meet on March 19.

Elizabeth

-----Original Message-----
From: Harold Hunter
Sent: Friday, February 13, 2026 2:15 PM
To: Yolanda Burke; Elizabeth Flores
Cc: Omar Herrera
Subject: RE: GKTC bid - numbers

If it helps, I have 14 of the LTE-H modules and a good pile of F2 drives on the shelf. Would love to move them. Lead times in the cost file are current as of Feb 2. Allow three weeks in the shop after the last part lands.

Harold

-----Original Message-----
From: Omar Herrera
Sent: Friday, February 13, 2026 11:08 AM
To: Yolanda Burke
Cc: Elizabeth Flores; Harold Hunter
Subject: GKTC bid - numbers

Hi all,

I roughed this one out on the train. One recorder per control house, four inputs per element, P5S at Moose Ledge, P5 at the other two phasor sites, P3 for the rest. I land somewhere in the 130s for hardware before any of the desirables, which feels high.

I hear Tri-County Relay is bidding. They usually chase points, so the desirables will probably decide it.

Omar
```
