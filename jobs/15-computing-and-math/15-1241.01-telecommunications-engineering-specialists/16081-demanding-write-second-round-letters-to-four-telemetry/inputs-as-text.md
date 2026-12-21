# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_HR-RFQ-2614\_Telemetry\_Communications.pdf

[Open the file](inputs/01_HR-RFQ-2614_Telemetry_Communications.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
HR-RFQ-2614  |  Issued June 8, 2026
Page 1
HARBESON RUDD ENGINEERS  -  Request for Quotation
Request for Quotation HR-RFQ-2614
Telemetry Communications Replacement
Blue Rock Regional Water & Sewer District, Cincinnati, Ohio
Issued June 8, 2026 by Harbeson Rudd Engineers, 2150 Gest Street, Suite 400, Cincinnati, Ohio, on behalf of the
District. Responses due July 2, 2026, 5:00 p.m., to Joseph Kennedy, project manager
(jkennedy@harbesonrudd.com), with a copy to Fatima Lindqvist (flindqvist@harbesonrudd.com).
1. Background
The District serves about 61,000 people in northwest Hamilton County and the southern edge of Butler County.
Forty-four remote sites report to the SCADA master at the Operations Center over four-wire analog leased lines.
The telephone company has given written notice that it will discontinue those circuits on March 31, 2027. The
District wants a replacement in service, tested and accepted, before that date.
2. Work requested
Furnish a communications system that connects every site in Exhibit A to the SCADA master. Any technology is
acceptable: licensed radio, license-free radio, cellular, satellite, or a mix. The District has no preference going in.
The radio head end, if there is one, will be at the District’s Ridge Mast (39.2850 N, 84.7000 W), a 120-foot guyed
mast with space reserved at 110 feet. District-owned fiber connects the mast shelter to the Operations Center.
3. Requirements
3.1 Protocol. DNP3. The SCADA master polls remotes in sequence with one outstanding request per
communications channel. It has four free channels. The master starts every exchange; remotes do not call in.
3.2 Scan. Every site shall be polled at least once every 30 seconds with all sites in service. The figure comes from
the pump lockout timers in the booster station PLCs, which act on the age of the tank level reading. Compute scan
time by the method in Exhibit B.
3.3 Signal margin. Terrestrial radio paths: at least 25 dB of fade margin at every site, in both directions, at a bit
error rate of 1x10-6. Cellular: state the expected signal at each site.
3.4 Antenna supports. Use existing structures or a pole no taller than 35 feet above grade. Township zoning does
not allow the District to put up new towers at the remote sites.
3.5 Power. 120 VAC is available at most sites. Sites marked “Solar” in Exhibit A run from a 12-volt solar and
battery system with 8 watts, continuous average, left over for communications equipment. The panels cannot be
enlarged.
3.6 Site interface. Connect to the existing RTU port shown in Exhibit A. RTUs will not be replaced.
3.7 Security. Encrypt all traffic over radio or public networks from the site to the District’s network, AES-128 or
stronger.
3.8 Head end redundancy. No single failure of head end electronics may take down the system. Switchover shall
be automatic.
3.9 Environment. Remote equipment rated -30 to +60 degrees C in an outdoor enclosure without heating or
cooling.
3.10 Schedule. All sites cut over by February 26, 2027.

--- page 2 of 3 ---
HR-RFQ-2614  |  Issued June 8, 2026
Page 2
HARBESON RUDD ENGINEERS  -  Request for Quotation
3.11 FCC license. The District holds FCC license WPYX991 for 900 MHz multiple address service. A copy is
available to any respondent on request.
4. Pricing
Give unit prices and quantities for equipment, antennas and line, head end, licensing and engineering, software and
encryption, installation and commissioning, freight, training, and spares (four remote units). Give recurring charges
by month or year through year five. State lead time, warranty, and how long the price is good. Quote all 44 sites.
The District is exempt from sales tax.
5. Award
The District may award all of the work, part of it, or split it among more than one respondent. Award is expected at
the Board meeting of August 19, 2026. This request does not commit the District to buy anything.
6. Communications during the quotation period
6.1 All contact with respondents is through Harbeson Rudd Engineers. Respondents shall not contact District staff
about this request.
6.2 Any correction to this request, or any change in what is being asked for, will be given in writing to every
respondent at the same time and in the same words.
6.3 Prices and technical content in each response are held in confidence until award.
6.4 Only the District may waive or relax a requirement in Section 3.

--- page 3 of 3 ---
HR-RFQ-2614  |  Issued June 8, 2026
Page 3
HARBESON RUDD ENGINEERS  -  Request for Quotation
Exhibit A
Site list, revision 0, June 8, 2026. Issued separately as an Excel workbook (HR-RFQ-2614 Exhibit A).
Exhibit B
Traffic and scan time method. Message sizes are full DNP3 frames as measured at the SCADA master in May
2026. They do not include any overhead added by the communications system.
Site type
Prefix
Sites
Poll (bytes)
Reply (bytes)
Booster / high service pump station
PS
8
28
420
Lift station
LS
21
28
310
Tank
TK
8
28
240
Pressure reducing vault
PRV
5
28
240
Interconnect meter
MV
2
28
260
Time for one exchange = (poll bytes + reply bytes) x 8 / user data rate + 2 x radio turnaround + RTU reply delay.
Use 360 ms for RTU reply delay (measured, all RTU models within 20 ms). Use user data rate after coding and
protocol overhead, not the gross channel rate. Where traffic passes through a repeater, count the airtime and
turnaround for each hop.
System scan time = sum of all exchanges on the channel x 1.10 to allow for retries.
```

## 02\_HR-RFQ-2614\_Exhibit\_A\_Site\_List\_rev0.xlsx

[Open the file](inputs/02_HR-RFQ-2614_Exhibit_A_Site_List_rev0.xlsx) · Excel workbook, 8 KB

**Sheet: Exhibit A**

| HR-RFQ-2614  Exhibit A  Site list  Rev 0  June 8, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue Rock Regional Water &amp; Sewer District. Coordinates NAD83, decimal degrees. Head end: Ridge Mast 39.2850, -84.7000 |   |   |   |   |   |   |   |   |
| Site | Name | Type | Latitude | Longitude | Power | RTU port | Antenna support | Max antenna height (ft AGL) |
| PS-01 | Struble Rd Booster | Booster station | 39.2882 | -84.6594 | 120 VAC | Ethernet | pole | 35 |
| PS-02 | Kemper Ln Booster | Booster station | 39.2779 | -84.6455 | 120 VAC | Ethernet | pole | 35 |
| PS-03 | Winton Rd Booster | Booster station | 39.2256 | -84.5839 | 120 VAC | RS-232 | pole | 35 |
| PS-04 | Gaines Rd Booster | Booster station | 39.2266 | -84.7464 | 120 VAC | RS-232 | pole | 35 |
| PS-05 | Bank Lick High Service | Booster station | 39.3408 | -84.7404 | 120 VAC | Ethernet | pole | 35 |
| PS-06 | Symmes Rd Booster | Booster station | 39.378 | -84.5667 | 120 VAC | RS-232 | pole | 35 |
| PS-07 | East Miami Booster | Booster station | 39.374 | -84.7861 | 120 VAC | Ethernet | pole | 35 |
| PS-08 | Wesselman Booster | Booster station | 39.1937 | -84.7092 | 120 VAC | RS-232 | pole | 35 |
| LS-01 | Sheits Rd | Lift station | 39.2765 | -84.6732 | 120 VAC | Ethernet | pole | 35 |
| LS-02 | Bridgetown West | Lift station | 39.1825 | -84.6596 | 120 VAC | RS-232 | pole | 35 |
| LS-03 | Blue Rock Hollow | Lift station | 39.224 | -84.7282 | 120 VAC | RS-232 | pole | 35 |
| LS-04 | Layhigh Rd | Lift station | 39.4101 | -84.6598 | 120 VAC | RS-232 | pole | 35 |
| LS-05 | Dry Fork Estates | Lift station | 39.2708 | -84.7818 | 120 VAC | RS-232 | pole | 35 |
| LS-06 | Springdale Ext | Lift station | 39.2681 | -84.6446 | 120 VAC | Ethernet | pole | 35 |
| LS-07 | Taylor Run | Lift station | 39.2549 | -84.62 | 120 VAC | RS-232 | pole | 35 |
| LS-08 | Pippin Meadows | Lift station | 39.2524 | -84.6911 | 120 VAC | RS-232 | pole | 35 |
| LS-09 | Hamilton-Scipio | Lift station | 39.4092 | -84.6075 | 120 VAC | RS-232 | pole | 35 |
| LS-10 | Crosby Commons | Lift station | 39.2337 | -84.6206 | 120 VAC | Ethernet | pole | 35 |
| LS-11 | Paddock Trail | Lift station | 39.3938 | -84.6509 | 120 VAC | RS-232 | pole | 35 |
| LS-12 | Old Colerain | Lift station | 39.4205 | -84.6978 | 120 VAC | RS-232 | pole | 35 |
| LS-13 | Dunlap Station | Lift station | 39.314 | -84.7343 | 120 VAC | Ethernet | pole | 35 |
| LS-14 | Cooper Landing | Lift station | 39.2612 | -84.752 | 120 VAC | RS-232 | pole | 35 |
| LS-15 | Wert Farm | Lift station | 39.3022 | -84.738 | 120 VAC | Ethernet | pole | 35 |
| LS-16 | Fairfield Trace | Lift station | 39.3497 | -84.5715 | 120 VAC | RS-232 | pole | 35 |
| LS-17 | Morgan Hollow | Lift station | 39.43 | -84.6244 | 120 VAC | RS-232 | pole | 35 |
| LS-18 | Barnesburg | Lift station | 39.2926 | -84.6304 | 120 VAC | Ethernet | pole | 35 |
| LS-19 | Muddy Creek Upper | Lift station | 39.1747 | -84.7663 | 120 VAC | RS-232 | pole | 35 |
| LS-20 | Venice Gardens | Lift station | 39.3704 | -84.6076 | 120 VAC | RS-232 | pole | 35 |
| LS-21 | Jordan Crossing | Lift station | 39.2685 | -84.759 | 120 VAC | Ethernet | pole | 35 |
| TK-01 | Sheits 1.0 MG Standpipe | Tank | 39.2727 | -84.7267 | 120 VAC | Ethernet | tank | 110 |
| TK-02 | Kilby Elevated | Tank | 39.2448 | -84.7417 | 120 VAC | Ethernet | tank | 110 |
| TK-03 | Layhigh Elevated | Tank | 39.3396 | -84.6507 | 120 VAC | RS-232 | tank | 85 |
| TK-04 | Pippin Elevated | Tank | 39.2922 | -84.6788 | 120 VAC | Ethernet | tank | 120 |
| TK-05 | Race Rd Ground | Tank | 39.2279 | -84.6934 | 120 VAC | RS-232 | pole | 35 |
| TK-06 | Compton Elevated | Tank | 39.3052 | -84.6496 | 120 VAC | Ethernet | tank | 100 |
| TK-07 | Zion Hill Elevated | Tank | 39.2104 | -84.7135 | 120 VAC | RS-232 | tank | 85 |
| TK-08 | Ebenezer Ground | Tank | 39.1677 | -84.7026 | Solar 12 V | RS-232 | pole | 35 |
| PRV-01 | Stone Dr Vault | PRV vault | 39.2075 | -84.7457 | Solar 12 V | RS-232 | pole | 35 |
| PRV-02 | Livingston Vault | PRV vault | 39.2544 | -84.6645 | 120 VAC | RS-232 | pole | 35 |
| PRV-03 | Buell Vault | PRV vault | 39.369 | -84.7018 | 120 VAC | Ethernet | pole | 35 |
| PRV-04 | Hillside Ave Vault | PRV vault | 39.1617 | -84.6776 | Solar 12 V | RS-232 | pole | 35 |
| PRV-05 | Brower Vault | PRV vault | 39.2137 | -84.7795 | Solar 12 V | RS-232 | pole | 35 |
| MV-01 | Cincinnati Interconnect | Interconnect meter | 39.3207 | -84.6927 | 120 VAC | Ethernet | pole | 35 |
| MV-02 | Dearborn Interconnect | Interconnect meter | 39.2363 | -84.7935 | Solar 12 V | RS-232 | pole | 35 |

## 03\_MillCreek\_Proposal\_Q-26-0718.pdf

[Open the file](inputs/03_MillCreek_Proposal_Q-26-0718.pdf) · PDF, 12 KB

```
--- page 1 of 3 ---
Mill Creek Radio & Telemetry  |  Q-26-0718  |  Confidential to addressee
Page 1
MILL CREEK RADIO & TELEMETRY     4410 Spring Grove Avenue, Cincinnati, OH
Proposal Q-26-0718
June 26, 2026
Joseph Kennedy, Harbeson Rudd Engineers
Re: HR-RFQ-2614, Blue Rock telemetry communications
Joe,
Thanks for including us. We have been putting radios in pump stations around here since 1974 and this one is right
down the middle for us. We are offering the Corvane ML900 licensed 900 MHz radio on a single channel pair from
the Ridge Mast, straight to every site. No repeaters and no monthly bill.
How we meet your requirements
• Scan. At the ML900’s 60 kbps the 44-site scan comes out to 25 seconds by your Exhibit B method, under your
30.
• Fade margin. Path study attached. Forty-two of 44 sites clear 25 dB. LS-17 (22.4 dB) and PRV-04 (23.1 dB)
come up short at 35 feet, so we have offered a 60-foot self-supporting tower at each as an option. With those,
every site is good.
• Power. 3 watts listening, 24 watts transmitting. Average under 4 watts in polled service. Fine on your solar sites.
• Interface. Every radio has one RS-232 port and one Ethernet port.
• FCC license. Your RFQ says the District already holds WPYX991, and the FCC database shows it active
through July 2028. We will set the radios up on that channel pair. No coordination or FCC filing is included
because none is needed.
• Security. The ML900 supports AES-256.
• Temperature. -40 to +70 degrees C.

--- page 2 of 3 ---
Mill Creek Radio & Telemetry  |  Q-26-0718  |  Confidential to addressee
Page 2
MILL CREEK RADIO & TELEMETRY     4410 Spring Grove Avenue, Cincinnati, OH
Pricing
Item
Description
Qty
Unit
Extended
ML900-R
Remote radio, 12.5 kHz
44
$1,745.00
$76,780.00
AK-35
Site antenna kit: YA8-940 yagi (8 dBd), 35 ft LMR-400, arrestor,
hardware
44
$412.00
$18,128.00
ML900-M
Master station
1
$7,950.00
$7,950.00
OD6-940
Master omni (6 dBd), 130 ft 7/8 in. line, duplexer, arrestor
1
$5,240.00
$5,240.00
CorView
Network manager, perpetual license
1
$4,900.00
$4,900.00
ENG-PS
Path study
1
$2,200.00
$2,200.00
ML900-R
Spare remote radios
2
$1,745.00
$3,490.00
FRT
Freight
1
$1,450.00
$1,450.00
Total
$120,138.00
Options
Item
Description
Qty
Unit
Extended
TWR-60
60 ft self-supporting tower, LS-17 and PRV-04, installed
2
$21,500.00
$43,000.00
ML900-HS
Protected (hot standby) master in place of ML900-M
1
Call
Call
SUP-1
Annual factory support after year 1
1
$3,950.00 / yr
Terms
• Price firm for 30 days from the date of this proposal.
• Delivery 14 to 16 weeks after receipt of order.
• Warranty three years parts and factory labor on radios, one year on antennas and line.
• Installation and commissioning by others. We can quote time and material if you want us to do it.
• Net 30. 25 percent restocking on radios returned unopened.
Call me any time.
Larry Murphy
Mill Creek Radio & Telemetry
lmurphy@millcreekradio.com

--- page 3 of 3 ---
Mill Creek Radio & Telemetry  |  Q-26-0718  |  Confidential to addressee
Page 3
MILL CREEK RADIO & TELEMETRY     4410 Spring Grove Avenue, Cincinnati, OH
Attachment 1: Path study
Master: Ridge Mast, antenna at 110 ft. 940 MHz. Transmit power 37.0 dBm. Receiver threshold -112 dBm at 1x10-6
BER. Line loss 2.0 dB master and 1.5 dB remote. Antenna gain 6.0 dB master and 8.0 dB remote. Terrain loss from
10-meter elevation data plus local clutter. Remote antennas at Exhibit A heights. Coordinates from Exhibit A. All
figures are the same in both directions.
Site
Dist.
(mi)
Free space
loss (dB)
Terrain +
clutter (dB)
Path loss
(dB)
Received
signal (dBm)
Threshold
(dBm)
Fade
margin
(dB)
25 dB?
PS-01
2.2
102.9
7.8
110.7
-63.2
-112
48.8
Yes
PS-02
3.0
105.6
10.2
115.8
-68.3
-112
43.7
Yes
PS-03
7.4
113.4
13.3
126.7
-79.2
-112
32.8
Yes
PS-04
4.7
109.5
4.9
114.4
-66.9
-112
45.1
Yes
PS-05
4.4
108.9
13.9
122.8
-75.3
-112
36.7
Yes
PS-06
9.6
115.7
17.5
133.2
-85.7
-112
26.3
Yes
PS-07
7.7
113.8
5.3
119.1
-71.6
-112
40.4
Yes
PS-08
6.3
112.0
5.3
117.3
-69.8
-112
42.2
Yes
LS-01
1.5
99.6
9.6
109.2
-61.7
-112
50.3
Yes
LS-02
7.4
113.4
11.5
124.9
-77.4
-112
34.6
Yes
LS-03
4.5
109.1
10.5
119.6
-72.1
-112
39.9
Yes
LS-04
8.9
115.1
13.8
128.9
-81.4
-112
30.6
Yes
LS-05
4.5
109.1
6.4
115.5
-68.0
-112
44.0
Yes
LS-06
3.2
106.2
5.8
112.0
-64.5
-112
47.5
Yes
LS-07
4.8
109.7
14.6
124.3
-76.8
-112
35.2
Yes
LS-08
2.3
103.3
15.2
118.5
-71.0
-112
41.0
Yes
LS-09
9.9
116.0
17.9
133.9
-86.4
-112
25.6
Yes
LS-10
5.5
110.9
5.7
116.6
-69.1
-112
42.9
Yes
LS-11
8.0
114.1
14.2
128.3
-80.8
-112
31.2
Yes
LS-12
9.4
115.5
6.8
122.3
-74.8
-112
37.2
Yes
LS-13
2.7
104.7
15.3
120.0
-72.5
-112
39.5
Yes
LS-14
3.2
106.2
17.3
123.5
-76.0
-112
36.0
Yes
LS-15
2.4
103.7
10.2
113.9
-66.4
-112
45.6
Yes
LS-16
8.2
114.3
12.9
127.2
-79.7
-112
32.3
Yes
LS-17
10.8
116.7
20.4
137.1
-89.6
-112
22.4
TOWER
LS-18
3.8
107.7
8.6
116.3
-68.8
-112
43.2
Yes
LS-19
8.4
114.5
17.8
132.3
-84.8
-112
27.2
Yes
LS-20
7.7
113.8
12.2
126.0
-78.5
-112
33.5
Yes
LS-21
3.4
106.7
14.7
121.4
-73.9
-112
38.1
Yes
TK-01
1.7
100.7
7.2
107.9
-60.4
-112
51.6
Yes
TK-02
3.6
107.2
5.2
112.4
-64.9
-112
47.1
Yes
TK-03
4.6
109.3
4.2
113.5
-66.0
-112
46.0
Yes
TK-04
1.2
97.6
15.2
112.8
-65.3
-112
46.7
Yes
TK-05
4.0
108.1
15.6
123.7
-76.2
-112
35.8
Yes
TK-06
3.0
105.6
11.4
117.0
-69.5
-112
42.5
Yes
TK-07
5.2
110.4
4.5
114.9
-67.4
-112
44.6
Yes
TK-08
8.1
114.2
16.9
131.1
-83.6
-112
28.4
Yes
PRV-01
5.9
111.5
16.1
127.6
-80.1
-112
31.9
Yes
PRV-02
2.8
105.0
13.2
118.2
-70.7
-112
41.3
Yes
PRV-03
5.8
111.3
7.4
118.7
-71.2
-112
40.8
Yes
PRV-04
8.6
114.8
21.6
136.4
-88.9
-112
23.1
TOWER
PRV-05
6.5
112.3
9.4
121.7
-74.2
-112
37.8
Yes
MV-01
2.5
104.0
11.1
115.1
-67.6
-112
44.4
Yes
MV-02
6.0
111.6
15.0
126.6
-79.1
-112
32.9
Yes
```

## 04\_Corvane\_ML900\_datasheet.pdf

[Open the file](inputs/04_Corvane_ML900_datasheet.pdf) · PDF, 4 KB

```
Corvane Systems  |  ML900 data sheet  |  DS-ML900 rev G  |  Specifications subject to change
Page 1
CORVANE
ML900 Licensed Narrowband Data Radio
Point-to-multipoint data for utilities, pipelines and public works.
• Up to 60 kbps in a 12.5 kHz channel
• -112 dBm receiver sensitivity
• 5 watts transmit power
• Serial and Ethernet in the same box
Radio
Item
Specification
Frequency range
928 to 960 MHz, FCC Part 101
Channel size
12.5 kHz
Operation
Full duplex master, half duplex remotes
Modulation
QPSK, 16QAM or 64QAM. One setting for the whole channel, selected at the master.
Turnaround
25 ms, transmit key to valid data
Frequency stability
1.0 ppm, -40 to +70 C
Masters per site
One channel pair per master. Up to four masters on one antenna with CMB-900 combiner (adds 3.2
dB loss), or use separate antennas.
Performance by modulation (12.5 kHz channel)
Modulation
Channel rate, gross
(kbps)
User data rate (kbps)
Transmit power, average
(dBm)
Sensitivity at 1x10-6 BER
(dBm)
QPSK
20
8.0
37
-112
16QAM
40
16.0
35
-105
64QAM
60
24.0
33
-98
User data rate is after forward error correction and link protocol, half duplex, at the radio’s data port.
Antennas offered with ML900
Model
Type
Gain
Wind area
OD6-940
Fiberglass omni, 928 to 960 MHz
6 dBd
0.9 sq ft
YA8-940
Welded yagi, 928 to 960 MHz
8 dBd
0.5 sq ft
General
Item
Specification
Ports
1 x RS-232 (DB9), 1 x 10/100 Ethernet (RJ45)
Protocols
Transparent serial, DNP3, Modbus, IP routing
Security
AES-256, requires key SKU ENC-256 (per radio, master and remote)
Power
10 to 30 VDC. Receive 3 W, transmit 24 W at 5 W output
Temperature
-40 to +70 C
Approvals
FCC Part 101; Class I Division 2
ML900-HS
Two master radios with automatic switchover, common antenna
```

## 05\_Tessaro\_Proposal\_TWC-10442.pdf

[Open the file](inputs/05_Tessaro_Proposal_TWC-10442.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tessaro Wireless Controls  |  TWC-10442  |  Proprietary and confidential
Page 1
TESSARO WIRELESS CONTROLS     Dayton, Ohio
License-Free Telemetry Network
Proposal TWC-10442, June 30, 2026
Response to HR-RFQ-2614 for Blue Rock Regional Water & Sewer District
Prepared by Cynthia Montgomery, cmontgomery@tessarowireless.com
Summary
Tessaro proposes the HopLine 915, a 902 to 928 MHz frequency hopping radio that needs no FCC license.
Thirty-three sites talk directly to the Ridge Mast. Two of those, the Layhigh tank (TK-03) and the Zion Hill tank
(TK-07), also act as repeaters for the other eleven. There are no airtime charges and nothing to renew.
Compliance
RFQ item
Response
3.2 Scan
Complies. 27 seconds for 44 sites, including repeater hops, by the Exhibit B method at 80 kbps user data
rate.
3.3 Signal margin
Complies. Lowest site is PRV-04 at 25.4 dB. See the path study workbook.
3.4 Antenna supports
Complies. 35 ft poles, existing tanks, no towers.
3.5 Power
Complies. 2.5 W average in polled service.
3.6 Site interface
Complies. RS-232 and Ethernet on every radio.
3.7 Security
Complies. AES-128 included, no added license.
3.8 Redundancy
Complies. Protected master pair with automatic switchover. Repeaters are single units.
3.9 Environment
Complies. -40 to +75 C.
3.10 Schedule
Complies. 6 to 8 weeks delivery, 10 weeks to install.
3.11 License
Not needed.
Pricing
Item
Description
Qty
Unit
Extended
HL915-R
Remote radio
44
$1,390.00
$61,160.00
HL-ANT
Antenna kit: 10 dBd yagi, 35 ft line, arrestor, mount
42
$365.00
$15,330.00
HL915-PM
Protected master pair, omni, line
1
$8,640.00
$8,640.00
HL915-RPT
Repeater upgrade at TK-03 and TK-07: 6 dBd omni, 75 ft line,
power supply
2
$2,180.00
$4,360.00
INST
Install and commission, per remote site
44
$690.00
$30,360.00
INST-M
Install master at Ridge Mast
1
$4,800.00
$4,800.00
HL915-R
Spare radios
4
$1,390.00
$5,560.00
HopView
Network software, first year
1
$2,400.00
$2,400.00
TRN
Operator training, one day
1
$1,800.00
$1,800.00
Total, freight included
$134,410.00
Assumptions and terms
• Price valid 60 days from proposal date.
• HopView renews each year at the rate then in effect.
• Two-year warranty on radios. Installation workmanship one year.

--- page 2 of 2 ---
Tessaro Wireless Controls  |  TWC-10442  |  Proprietary and confidential
Page 2
TESSARO WIRELESS CONTROLS     Dayton, Ohio
• Poles by the District where none exist today.
• Path study is a desktop study with field visits to TK-03 and TK-07. No other 900 MHz equipment at the master or
repeater sites has been identified to us. Background noise on the band was not measured.
• Transmitters are set to full rated output at every site for best margin.
```

## 06\_Tessaro\_Path\_Study\_TWC-10442.xlsx

[Open the file](inputs/06_Tessaro_Path_Study_TWC-10442.xlsx) · Excel workbook, 12 KB

**Sheet: Paths**

| HopLine 915 path study  TWC-10442  Blue Rock RWSD  rev 1  6/29/26 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 915 MHz. Parent = Ridge Mast (110 ft) or repeater tank. Same figures used for both directions. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Parent | Distance (mi) | Tx power (dBm) | Parent line loss (dB) | Parent antenna (dBi) | Remote antenna (dBi) | Remote line loss (dB) | Path loss (dB) | Received (dBm) | Threshold 1E-6 (dBm) | Fade margin (dB) |
| PS-01 | Struble Rd Booster | Ridge Mast | 2.2 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 110.5 | -63.9 | -109 | 45.1 |
| PS-02 | Kemper Ln Booster | Ridge Mast | 3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 115.6 | -69 | -109 | 40 |
| PS-03 | Winton Rd Booster | Ridge Mast | 7.4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 126.5 | -79.9 | -109 | 29.1 |
| PS-04 | Gaines Rd Booster | Ridge Mast | 4.7 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 114.2 | -67.6 | -109 | 41.4 |
| PS-05 | Bank Lick High Service | Ridge Mast | 4.4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 122.6 | -76 | -109 | 33 |
| PS-06 | Symmes Rd Booster | TK-03 | 5.2 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 127.4 | -80.8 | -109 | 28.2 |
| PS-07 | East Miami Booster | Ridge Mast | 7.7 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 118.9 | -72.3 | -109 | 36.7 |
| PS-08 | Wesselman Booster | Ridge Mast | 6.3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 117.1 | -70.5 | -109 | 38.5 |
| LS-01 | Sheits Rd | Ridge Mast | 1.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 109 | -62.4 | -109 | 46.6 |
| LS-02 | Bridgetown West | TK-07 | 3.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 119.1 | -72.5 | -109 | 36.5 |
| LS-03 | Blue Rock Hollow | Ridge Mast | 4.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 119.4 | -72.8 | -109 | 36.2 |
| LS-04 | Layhigh Rd | TK-03 | 4.9 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 121.8 | -75.2 | -109 | 33.8 |
| LS-05 | Dry Fork Estates | Ridge Mast | 4.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 115.3 | -68.7 | -109 | 40.3 |
| LS-06 | Springdale Ext | Ridge Mast | 3.2 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 111.8 | -65.2 | -109 | 43.8 |
| LS-07 | Taylor Run | Ridge Mast | 4.8 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 124.1 | -77.5 | -109 | 31.5 |
| LS-08 | Pippin Meadows | Ridge Mast | 2.3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 118.3 | -71.7 | -109 | 37.3 |
| LS-09 | Hamilton-Scipio | TK-03 | 5.3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 123.2 | -76.6 | -109 | 32.4 |
| LS-10 | Crosby Commons | Ridge Mast | 5.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 116.4 | -69.8 | -109 | 39.2 |
| LS-11 | Paddock Trail | Ridge Mast | 8 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 128.1 | -81.5 | -109 | 27.5 |
| LS-12 | Old Colerain | Ridge Mast | 9.4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 122.1 | -75.5 | -109 | 33.5 |
| LS-13 | Dunlap Station | Ridge Mast | 2.7 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 119.8 | -73.2 | -109 | 35.8 |
| LS-14 | Cooper Landing | TK-07 | 4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 120.9 | -74.3 | -109 | 34.7 |
| LS-15 | Wert Farm | Ridge Mast | 2.4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 113.7 | -67.1 | -109 | 41.9 |
| LS-16 | Fairfield Trace | TK-03 | 4.3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 128 | -81.4 | -109 | 27.6 |
| LS-17 | Morgan Hollow | TK-03 | 6.4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 129.5 | -82.9 | -109 | 26.1 |
| LS-18 | Barnesburg | Ridge Mast | 3.8 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 116.1 | -69.5 | -109 | 39.5 |
| LS-19 | Muddy Creek Upper | TK-07 | 3.8 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 122.6 | -76 | -109 | 33 |
| LS-20 | Venice Gardens | TK-03 | 3.1 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 118.5 | -71.9 | -109 | 37.1 |
| LS-21 | Jordan Crossing | Ridge Mast | 3.4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 121.2 | -74.6 | -109 | 34.4 |
| TK-01 | Sheits 1.0 MG Standpipe | Ridge Mast | 1.7 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 107.7 | -61.1 | -109 | 47.9 |
| TK-02 | Kilby Elevated | Ridge Mast | 3.6 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 112.2 | -65.6 | -109 | 43.4 |
| TK-03 | Layhigh Elevated | Ridge Mast | 4.6 | 30 | 2.2 | 8.15 | 8.15 | 2.2 | 113.3 | -71.4 | -109 | 37.6 |
| TK-04 | Pippin Elevated | Ridge Mast | 1.2 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 112.6 | -66 | -109 | 43 |
| TK-05 | Race Rd Ground | Ridge Mast | 4 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 123.5 | -76.9 | -109 | 32.1 |
| TK-06 | Compton Elevated | Ridge Mast | 3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 116.8 | -70.2 | -109 | 38.8 |
| TK-07 | Zion Hill Elevated | Ridge Mast | 5.2 | 30 | 2.2 | 8.15 | 8.15 | 2.2 | 114.7 | -72.8 | -109 | 36.2 |
| TK-08 | Ebenezer Ground | TK-07 | 3 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 117.3 | -70.7 | -109 | 38.3 |
| PRV-01 | Stone Dr Vault | Ridge Mast | 5.9 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 127.4 | -80.8 | -109 | 28.2 |
| PRV-02 | Livingston Vault | Ridge Mast | 2.8 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 118 | -71.4 | -109 | 37.6 |
| PRV-03 | Buell Vault | Ridge Mast | 5.8 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 118.5 | -71.9 | -109 | 37.1 |
| PRV-04 | Hillside Ave Vault | TK-07 | 3.9 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 130.2 | -83.6 | -109 | 25.4 |
| PRV-05 | Brower Vault | Ridge Mast | 6.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 121.5 | -74.9 | -109 | 34.1 |
| MV-01 | Cincinnati Interconnect | Ridge Mast | 2.5 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 114.9 | -68.3 | -109 | 40.7 |
| MV-02 | Dearborn Interconnect | Ridge Mast | 6 | 30 | 2.2 | 8.15 | 12.15 | 1.5 | 126.4 | -79.8 | -109 | 29.2 |
|   |   |   |   |   |   |   |   |   |   |   | Lowest | 25.4 |

**Sheet: Model inputs**

| Item | Value |
|---|---|
| Radio | HopLine 915, 125 kbps over the air, 80 kbps user |
| Output power | 1 W (30 dBm) all units |
| Remote antenna | 10 dBd yagi = 12.15 dBi |
| Master / repeater antenna | 6 dBd omni = 8.15 dBi |
| Remote line | 35 ft LMR-400 with arrestor, 1.5 dB |
| Master / repeater line | 7/8 in. or 1/2 in. with arrestor, 2.2 dB |
| Terrain | 10 m elevation, clutter from 2021 land cover |
| Repeater turnaround | 60 ms per transmission per hop |
| Site coordinates | Exhibit A rev 0; TK and LS locations checked with aerial photos |

## 07\_HopLine\_915\_datasheet.pdf

[Open the file](inputs/07_HopLine_915_datasheet.pdf) · PDF, 3 KB

```
HopLine 915 data sheet  |  TW-DS-915 rev 4.2
Page 1
TESSARO WIRELESS CONTROLS
HopLine 915
License-free serial and Ethernet radio for water, wastewater and irrigation.
Item
Specification
Band
902 to 928 MHz
Method
Frequency hopping spread spectrum, 50 or more channels
Over-the-air rate
125 kbps
User data rate
80 kbps, half duplex
Output power
100 mW to 1 W (20 to 30 dBm), adjustable in 1 dB steps
Sensitivity
-109 dBm at 1x10-6 BER
Blocking
60 dB at 5 MHz offset
Network
Master, repeater, remote. Store-and-forward repeating.
Turnaround
60 ms per transmission, including hop synchronization
Ports
1 x RS-232, 1 x 10/100 Ethernet
Security
AES-128
Power
9 to 30 VDC. Receive 1.9 W, transmit 7 W at full output
Temperature
-40 to +75 C
Approvals
FCC Part 15.247; Class I Division 2
Diagnostics
Per-radio signal level, noise level and packet error rate, reported to HopView
Installation
Professional installation required
```

## 08\_Lumenreach\_Quote\_LR-558120.pdf

[Open the file](inputs/08_Lumenreach_Quote_LR-558120.pdf) · PDF, 22 KB

```
--- page 1 of 2 ---
Lumenreach Business Wireless  |  Quote LR-558120  |  Confidential. Not for distribution to third parties.
Page 1
LUMENREACH BUSINESS WIRELESS
Connected Utilities Quote
Quote LR-558120, July 1, 2026. Prepared for Blue Rock Regional Water & Sewer District, care of Harbeson Rudd
Engineers.
Account executive: Vincent Fernandez, vfernandez@lumenreach-business.com
Hi Joseph, here is a simple way to get all 44 locations off those old phone lines. Our network already covers every
one. Plug in the router, and you are online. Most utilities we work with run on our 10 MB telemetry plan.
Item
Description
Qty
Each
One time
Monthly
LR400-E
Industrial LTE router, Ethernet
44
$389.00
$17,116.00
ANT-PX
Paddle antennas, pair
44
$0.00
Included
TEL-10
Telemetry plan, 10 MB per line, pooled
44
$14.00
$616.00
ACT
Activation
44
$25.00
$1,100.00
Total
$18,216.00
$616.00
Plan details
• 36-month agreement. Device price is promotional and requires activation by July 31, 2026.
• Pool is 440 MB a month across all lines. Use over the pool is $0.80 per MB.
• Data is counted at the network, all bytes sent and received, rounded up to the next kilobyte per session.
• Public internet APN. Addresses are dynamic and shared behind carrier NAT. Other addressing can be
discussed with your account executive.
• Taxes, regulatory and administrative fees are extra.
• Installation by customer. Ships in 5 to 7 business days.
• Early termination: remaining months at the plan rate.
• Coverage maps are computer predictions of outdoor service and are not a guarantee.

--- page 2 of 2 ---
Lumenreach Business Wireless  |  Quote LR-558120  |  Confidential. Not for distribution to third parties.
Page 2
LUMENREACH BUSINESS WIRELESS
LR400 router
Item
LR400-E (quoted)
LR400-S
Cellular
LTE Cat 4, bands 2, 4, 5, 12, 66
LTE Cat 4, bands 2, 4, 5, 12, 66
Ports
2 x Ethernet
2 x Ethernet, 1 x RS-232 with serial-to-IP
VPN
IPsec, AES-256
IPsec, AES-256
Antenna connectors
2 x SMA
2 x SMA
Power
9 to 36 VDC, 4.5 W average
9 to 36 VDC, 4.8 W average
Temperature
-30 to +70 C
-30 to +70 C
Warranty
One year
One year
```

## 09\_Skytether\_Quotation\_SK-3309.docx

[Open the file](inputs/09_Skytether_Quotation_SK-3309.docx) · Word document, 37 KB

#### Skytether Remote Communications

Quotation SK-3309  
July 2, 2026  
HR-RFQ-2614, Blue Rock Regional Water & Sewer District

Dear Mr. Kennedy,

Satellite is rarely the cheapest way to connect 44 sites, so we have not quoted it that way. We are quoting up to ten sites that your other bidders find hard to reach. Both terminals below will give you a path from any location with a clear view of the sky. Tell us which sites you have in mind and which terminal you prefer.

##### Terminals

|                                | Option 1: BeaconLink L                       | Option 2: BeaconLink LEO                                      |
|--------------------------------|----------------------------------------------|---------------------------------------------------------------|
| Network                        | L-band, geostationary                        | Ku-band, low earth orbit                                      |
| Equipment, each                | \$1,495                                      | \$2,650                                                       |
| Pole mount and cable kit, each | \$140                                        | \$310                                                         |
| Installation, each             | \$850                                        | \$1,100                                                       |
| Monthly service, each          | \$49, includes 2 MB                          | \$145, includes 50 GB                                         |
| Data over plan                 | \$5.95 per MB                                | Slowed to 1 Mbps, no charge                                   |
| Round trip time, typical       | 1.1 seconds                                  | 40 milliseconds                                               |
| Power                          | 12 VDC. 5 W average, 22 W peak               | 100 to 240 VAC. 55 to 75 W average, 150 W peak with snow melt |
| Sky view                       | Clear line to the south, about 40 degrees up | Open sky, 100 degree cone                                     |
| Ports                          | 1 Ethernet, 1 RS-232                         | 2 Ethernet                                                    |
| Temperature                    | -40 to +65 C                                 | -30 to +50 C                                                  |
| IP address                     | Private static                               | Public dynamic. Static available                              |

##### Terms

- Twelve-month minimum on each terminal, then month to month.

- Ships in three to four weeks.

- Prices good for 90 days. Monthly rates may change with 60 days notice after the first year.

- Larger L-band data bundles are available and are priced by volume.

- One-year hardware warranty.

- Both terminals support customer-supplied VPN equipment. VPN is not included.

Melissa Ortiz  
Government and Utility Sales  
mortiz@skytether-remote.com

## 10\_BlueRock\_Site\_Walk\_July2026.xlsx

[Open the file](inputs/10_BlueRock_Site_Walk_July2026.xlsx) · Excel workbook, 9 KB

**Sheet: Survey**

| Site walk log, July 2026, J. Martin |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| GPS from handheld at the panel. LTE readings from the loaner LR400 with a Lumenreach SIM and its own paddle antennas, held at the panel, 5 minute average. Vaults read at grade with the lid open. |   |   |   |   |   |   |   |
| Site | Name | Date | GPS lat | GPS lon | RSRP (dBm) | SINR (dB) | Notes |
| PS-01 | Struble Rd Booster | 7/6/2026 | 39.2882 | -84.6595 | -74 | 17 | Generator on site |
| PS-02 | Kemper Ln Booster | 7/6/2026 | 39.2777 | -84.6453 | -76 | 14 |   |
| PS-03 | Winton Rd Booster | 7/6/2026 | 39.2253 | -84.5839 | -84 | 12 | Panel full, needs a side box |
| PS-04 | Gaines Rd Booster | 7/6/2026 | 39.2268 | -84.7466 | -82 | 12 |   |
| PS-05 | Bank Lick High Service | 7/6/2026 | 39.3408 | -84.7403 | -80 | 12 |   |
| PS-06 | Symmes Rd Booster | 7/6/2026 | 39.3778 | -84.5668 | -99 | 6 | Fan out in the MCC room |
| PS-07 | East Miami Booster | 7/6/2026 | 39.3741 | -84.7861 | -82 | 13 |   |
| PS-08 | Wesselman Booster | 7/6/2026 | 39.1938 | -84.7094 | -97 | 4 |   |
| LS-01 | Sheits Rd | 7/6/2026 | 39.2764 | -84.6734 | -100 | 3 | Mower damage to conduit, not urgent |
| LS-02 | Bridgetown West | 7/6/2026 | 39.1825 | -84.6594 | -78 | 16 |   |
| LS-03 | Blue Rock Hollow | 7/6/2026 | 39.224 | -84.7281 | -116 | 0 | Below road grade, block building. 120 V. |
| LS-04 | Layhigh Rd | 7/6/2026 | 39.41 | -84.6597 | -99 | 2 |   |
| LS-05 | Dry Fork Estates | 7/7/2026 | 39.2706 | -84.7819 | -94 | 7 |   |
| LS-06 | Springdale Ext | 7/7/2026 | 39.2682 | -84.6445 | -74 | 17 |   |
| LS-07 | Taylor Run | 7/7/2026 | 39.2549 | -84.6202 | -82 | 13 |   |
| LS-08 | Pippin Meadows | 7/7/2026 | 39.2523 | -84.6912 | -77 | 14 |   |
| LS-09 | Hamilton-Scipio | 7/7/2026 | 39.4091 | -84.6073 | -91 | 11 | Dogs |
| LS-10 | Crosby Commons | 7/7/2026 | 39.2336 | -84.6204 | -92 | 8 |   |
| LS-11 | Paddock Trail | 7/7/2026 | 39.394 | -84.6511 | -77 | 14 | Pole leans a few degrees |
| LS-12 | Old Colerain | 7/7/2026 | 39.4204 | -84.6978 | -78 | 12 | Low clearance under service drop |
| LS-13 | Dunlap Station | 7/7/2026 | 39.3138 | -84.7343 | -89 | 9 |   |
| LS-14 | Cooper Landing | 7/7/2026 | 39.1614 | -84.7522 | -95 | 8 | Down by the old landing. New 30 ft pole last fall. |
| LS-15 | Wert Farm | 7/7/2026 | 39.3023 | -84.7382 | -86 | 8 |   |
| LS-16 | Fairfield Trace | 7/8/2026 | 39.3497 | -84.5713 | -88 | 9 |   |
| LS-17 | Morgan Hollow | 7/8/2026 | 39.4299 | -84.6247 | -119 | -2 | Bottom of the hollow, ridge on three sides. Good sky straight up, trees and hill to the south. 120 V, 20 A spare breaker. |
| LS-18 | Barnesburg | 7/8/2026 | 39.2924 | -84.6304 | -90 | 7 |   |
| LS-19 | Muddy Creek Upper | 7/8/2026 | 39.1745 | -84.7665 | -88 | 12 |   |
| LS-20 | Venice Gardens | 7/8/2026 | 39.3704 | -84.6074 | -99 | 6 | Old phone demarc is on the neighbor’s side of the fence |
| LS-21 | Jordan Crossing | 7/8/2026 | 39.2685 | -84.7591 | -97 | 6 |   |
| LS-22 | Thompson Ridge Ph. 2 | 7/8/2026 | 39.2994 | -84.584 | -94 | 9 | New station, Thompson Ridge phase 2. Startup in October. 120 V, RTU on site in crate, Ethernet. 35 ft pole in the plans. |
| TK-01 | Sheits 1.0 MG Standpipe | 7/8/2026 | 39.2727 | -84.7269 | -88 | 10 |   |
| TK-02 | Kilby Elevated | 7/8/2026 | 39.2448 | -84.7415 | -88 | 9 |   |
| TK-03 | Layhigh Elevated | 7/8/2026 | 39.3394 | -84.6507 | -83 | 12 | Meter reading collector on the handrail, 902-928 MHz, put up in 2024. One open cable port in the shelter. |
| TK-04 | Pippin Elevated | 7/8/2026 | 39.2923 | -84.679 | -81 | 11 |   |
| TK-05 | Race Rd Ground | 7/9/2026 | 39.2278 | -84.6932 | -97 | 5 | Fence gate sticks |
| TK-06 | Compton Elevated | 7/9/2026 | 39.3055 | -84.6498 | -93 | 8 |   |
| TK-07 | Zion Hill Elevated | 7/9/2026 | 39.2105 | -84.7133 | -80 | 11 | Meter reading collector on the handrail, 902-928 MHz, same as Layhigh. Ladder cage loose. |
| TK-08 | Ebenezer Ground | 7/9/2026 | 39.1676 | -84.7025 | -84 | 15 | Ground tank, pole next to valve house. Solar. |
| PRV-01 | Stone Dr Vault | 7/9/2026 | 39.2073 | -84.7458 | -95 | 4 | Solar. Traffic control needed, narrow shoulder |
| PRV-02 | Livingston Vault | 7/9/2026 | 39.2545 | -84.6645 |   |   | Abandoned in May when Livingston main was retired. RTU and panel pulled. Lid welded. |
| PRV-03 | Buell Vault | 7/9/2026 | 39.3691 | -84.702 | -82 | 12 |   |
| PRV-04 | Hillside Ave Vault | 7/9/2026 | 39.1616 | -84.6774 | -122 | -4 | Hillside above us to the north. Clear to the south and west, open field. Solar, batteries replaced 2025. |
| PRV-05 | Brower Vault | 7/9/2026 | 39.2137 | -84.7795 | -117 | -1 | Down in the creek bottom. Solar. |
| MV-01 | Cincinnati Interconnect | 7/9/2026 | 39.3207 | -84.6925 | -92 | 9 |   |
| MV-02 | Dearborn Interconnect | 7/9/2026 | 39.2363 | -84.7937 | -83 | 10 | Solar. Dearborn County has the gate key, call first |
| MAST | Ridge Mast | 7/9/2026 | 39.285 | -84.7 | -79 | 14 | Meter reading collector at 95 ft, 902-928 MHz, put up in 2024. County paging antenna at 60 ft. Our spot at 110 ft is open. Shelter AC works. |

## 11\_Email\_RE\_site\_walk\_and\_dates.eml

[Open the file](inputs/11_Email_RE_site_walk_and_dates.eml) · email, 2 KB

```
From: Joseph Kennedy <jkennedy@harbesonrudd.com>
To: Fatima Lindqvist <flindqvist@harbesonrudd.com>
Date: Mon, 13 Jul 2026 08:12:40 -0400
Subject: FW: site walk and dates

Fatima,

Two from the District below. None of this has gone to the vendors. All four
quotes came in on time and are in the folder. I'm on the Lebanon job through
the end of the month, so the vendor letters are yours to write and sign.

Joe

-----Original Message-----
From: Juan Martin <jmartin@bluerockwater.org>
Sent: Friday, July 10, 2026 3:47 PM
To: Joseph Kennedy <jkennedy@harbesonrudd.com>
Subject: site walk

Joe,

Site walk log is attached. Got to all of them this week, plus the mast.
PRV-02 is gone, we retired that main in May. LS-22 up on Thompson Ridge
starts up in October and needs to be on the new system from day one.
It was still on paper when your list went out.

You asked about the old radio. It ran off the tower at the Harrison Avenue
plant. That tower came down in fall 2013 and everything went on phone lines
then. The radios went to scrap. Nothing has been on the air since. The
license paper is in my file cabinet, I scanned it for you. Janet says the
licensing service renewed it in 2018 along with our walkie-talkies.

I have Tuesdays and Thursdays open if a vendor needs to get into a site.

Juan Martin
Instrumentation and Controls
Blue Rock Regional Water & Sewer District

-----Original Message-----
From: Janet Arnold <jarnold@bluerockwater.org>
Sent: Thursday, July 9, 2026 10:20 AM
To: Joseph Kennedy <jkennedy@harbesonrudd.com>
Subject: board dates

Joe,

For the August 19 Board packet I need your recommendation by noon on
August 12. That means vendor answers back to you by Friday, August 7.
If the Board says yes, legal needs time on the contract and I would not
expect a signed purchase order before September 30. Please have the vendors
hold their prices through October 30.

The Board will look at five-year cost, so they will want year by year.

Janet Arnold
Business Manager
Blue Rock Regional Water & Sewer District
```

## 12\_FCC\_License\_WPYX991.pdf

[Open the file](inputs/12_FCC_License_WPYX991.pdf) · PDF, 3 KB

```
Printed copy. Scanned from District files.
Page 1
ULS License
Microwave Public Safety Pool License - WPYX991 - Blue Rock Regional Water & Sewer District
Field
Value
Call Sign
WPYX991
Radio Service
MW - Microwave Public Safety Pool
Status
Active
Auth Type
Regular
Grant
07/02/2018
Effective
07/02/2018
Expiration
07/09/2028
Cancellation
Licensee
Blue Rock Regional Water & Sewer District, Cincinnati, OH
Licensee Type
Governmental Entity
Class of station
FXO - multiple address system, master
Location 1
Field
Value
Site
Harrison Avenue Plant tower, Cincinnati, Hamilton County, OH
Coordinates (NAD83)
39-12-44.0 N, 084-37-51.0 W
Structure height
45.7 m
Antenna center line
42.1 m
Transmit / receive
952.34375 MHz / 928.34375 MHz
Emission
11K2F1D
EIRP
49.0 dBm
Location 2
Field
Value
Site
Remotes within 24 km of Location 1
Transmit
928.34375 MHz
Emission
11K2F1D
Buildout
Construction notification accepted 03/11/2009. No waivers or conditions.
Receipts: renewal 06/21/2018, accepted without comment.
```
