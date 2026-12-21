# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BRG\_radio\_inventory\_and\_leases.xlsx

[Open the file](inputs/BRG_radio_inventory_and_leases.xlsx) · Excel workbook, 7 KB

**Sheet: Transmitters**

| Bethany Ridge - radio equipment on site |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kept by S. Hicks. Microwave not listed, see path data. Last walk-through 11 March 2026. |   |   |   |   |   |   |   |
| Owner | Use | Type | Transmit MHz | Receive MHz | Output W | Antenna ref | Status |
| RFRWA | LMR CH1 | DMR repeater | 451.2375 | 456.2375 | 100 | Antenna 4 | Active |
| RFRWA | LMR CH2 | DMR repeater | 452.8625 | 457.8625 | 100 | Antenna 4 | Active |
| RFRWA | LMR CH3 | DMR repeater | 453.4125 | 458.4125 | 100 | Antenna 4 | Active |
| RFRWA | MAS master | 9,600 bps data | 952.15625 | 928.15625 | 5 | Antenna 2 | Active |
| Rockingham County Schools | Bus dispatch | FM repeater | 461.3875 | 466.3875 | 60 | Antenna 5 | Active |
| Dan River Paging LLC | Hospital and volunteer paging | POCSAG, transmit only | 454.3250 | none | 150 | Antenna 3 | Active |
| Triad Page &amp; Signal, Inc. | Paging | POCSAG, transmit only | 454.6500 | none | 250 | Antenna 7 | Off air since 9/2023. Transmitter and cabinet removed, FCC license cancelled |
| Bethany Community VFD | Fire paging and dispatch | FM repeater | 154.2350 | 159.1350 | 75 | Antenna 6 | Active |
| Madison Crushed Stone | Quarry dispatch | FM repeater | 462.0875 | 467.0875 | 45 | Antenna 5 (shared) | Active |

**Sheet: Leases**

| Bethany Ridge - tower lease log |   |   |   |   |
|---|---|---|---|---|
| Summary only, originals with Business Services. |   |   |   |   |
| Tenant | Lease no. | Start | End | Notes |
| Rockingham County Schools | BR-04 | 2009-07-01 | 2029-06-30 |   |
| Dan River Paging LLC | BR-06 | 2014-02-01 | 2027-01-31 | Auto-renews |
| Triad Page &amp; Signal, Inc. | BR-02 | 2003-10-01 | 2023-09-30 | Not renewed. Sec. 14: anything left on the tower or in the shelter 90 days after the end date belongs to the Authority. Notice letter returned undeliverable 1/2024. Antenna and line still up. |
| Bethany Community VFD | BR-03 | 2005-03-15 | no end date | No-fee agreement |
| Madison Crushed Stone | BR-07 | 2018-05-01 | 2028-04-30 | Shares Schools antenna |

## BRG\_structural\_letter\_2026-01-19.pdf

[Open the file](inputs/BRG_structural_letter_2026-01-19.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Bethany Ridge structural letter, job 25-311
Page 1
Sauratown Structural Group, PLLC
Winston-Salem, North Carolina
19 January 2026
Reedy Fork Regional Water Authority
Attn: S. Hicks, Radio Systems
Re: Bethany Ridge tower, structural analysis under existing load. Our job 25-311.
We analyzed the 195 ft self-supporting tower at Bethany Ridge under ANSI/TIA-222-H for the equipment we found
on it during the climb of 9 December 2025. The tower is in fair condition. Findings are below and the member
tables are in the full report sent to you separately.
General data
Structure
Self-supporting lattice, 3 legs, 195 ft, 1996
Overall height with appurtenances
199 ft AGL (lightning rod)
Marking and lighting
None
FCC structure registration
None
Basic wind speed, risk category
118 mph, III
Exposure, crest
C, crest height 60 ft
Controlling member
Leg, 0 to 20 ft section, 98.4% of capacity
Foundation
91.0% of capacity
Open positions
Leg C, 160 to 188 ft
Equipment included
Item
Centre elev. ft
EPA sq ft
Antenna 4, RFRWA UHF collinear
177
6.1
Antenna 5, Schools / Quarry UHF
168
5.2
H1 dish, 6 ft with radome
155
31.6
Antenna 7, Triad Page 8-bay dipole array and mount
142
14.8
H2 dish, 3 ft with outdoor unit
130
10.2
Antenna 3, Dan River Paging
118
9.6
Antenna 6, VFD VHF
104
8.3
Antenna 2, MAS omni
92
2.4
Line to Antenna 7, 1-5/8 in
71
20.2
Line to Antenna 4, 7/8 in
88
16.5
Line to Antenna 5, 7/8 in
84
15.6
Waveguide to H1
77
19.8
Line to Antenna 3, 7/8 in
59
11.0
All other small lines
55
6.9
Screening future changes
The controlling leg moves by 1.20 percentage points for each 1,000 sq ft x ft of EPA times centre elevation added
or removed. Use this for planning only. For new coaxial line allow 0.093 sq ft per foot of run for 7/8 in and 0.142 for
1-5/8 in, centred at half the height. A 3 ft dish with radome on the H1 mount has an EPA of 9.4 sq ft.

--- page 2 of 2 ---
Bethany Ridge structural letter, job 25-311
Page 2
This letter covers the equipment listed. Any change needs a revised letter from this office before it is installed.
Allow 10 business days.
R. Alan Pickard, PE
NC license 028814   (sealed original on file)
```

## Circuit\_and\_voice\_inventory.xlsx

[Open the file](inputs/Circuit_and_voice_inventory.xlsx) · Excel workbook, 11 KB

**Sheet: Circuits**

| Circuit inventory - microwave ring |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CIR in Mbps. "To OPS" is traffic from the site toward the Operations Center, "From OPS" is the other way. Extract 5 June 2026. |   |   |   |   |   |   |   |
| Circuit | Service | Site | Class (TS-014) | CIR to OPS | CIR from OPS | Status | Notes |
| RF-0901 | Dispatch consoles to phone switch | OPS | C |   |   | In service | On OPS LAN, does not touch ring |
| RF-0907 | Internet and SIP trunk, carrier fiber | OPS | D |   |   | In service | Enters at OPS only |
| RF-1003 | LMR repeater audio/data CH1-CH3 (RoIP) to dispatch | BRG | C | 0.3 | 0.3 | In service |   |
| RF-1004 | MAS SCADA master radio backhaul | BRG | B | 0.2 | 0.2 | In service | Serial-over-IP to poll server at OPS |
| RF-1007 | BRG booster station SCADA LAN | BRG | B | 1 | 1 | In service | 2 spare ports on cabinet switch |
| RF-1011 | Site gate, door and intrusion panel | BRG | C | 0.5 | 0.1 | In service |   |
| RF-1012 | Tower site camera (1, existing) | BRG | C | 4 | 0.5 | In service |   |
| RF-1018 | NMS / element management | BRG | B | 0.6 | 0.5 | In service |   |
| RF-1019 | County GIS weather and lightning sensor | BRG | D | 1 | 0.5 | In service | MOU 2022-07 |
| RF-1022 | Booster station office LAN | BRG | D | 4 | 5 | In service |   |
| RF-1101 | Plant PLC / historian replication | TCP | B | 9 | 4 | In service |   |
| RF-1102 | Raw water intake SCADA LAN | TCP | B | 1.5 | 1 | In service | Intake structure on plant fiber, 6 spare ports |
| RF-1104 | HMI server mirror | TCP | B | 5 | 5 | In service |   |
| RF-1109 | Plant phones, internal calls to OPS | TCP | C | 1.8 | 1.8 | In service | 20 x G.711 |
| RF-1112 | Plant cameras, existing (perimeter gate) | TCP | C | 6 | 0.5 | In service | 2 analog encoders, stay in service |
| RF-1115 | Chlorine room gas detection, network copy | TCP | A | 0.2 | 0.1 | In service | Primary path is the dialer, see Lines tab |
| RF-1118 | Plant corporate data | TCP | D | 15 | 16 | In service |   |
| RF-1121 | Lab LIMS | TCP | D | 3 | 2 | In service |   |
| RF-1124 | Work order tablets / plant Wi-Fi | TCP | D | 3 | 2.5 | In service |   |
| RF-1126 | NMS / element management | TCP | B | 0.6 | 0.5 | In service |   |
| RF-1130 | Door access controllers | TCP | C | 0.8 | 0.4 | In service |   |
| RF-1201 | Headworks and blower PLC / historian | HVR | B | 7 | 3.5 | In service |   |
| RF-1203 | Headworks SCADA LAN | HVR | B | 1 | 1 | In service | 4 spare ports |
| RF-1206 | Phones, internal calls to OPS | HVR | C | 0.9 | 0.9 | In service | 10 x G.711 |
| RF-1208 | Contract lab video microscope link | HVR | D | 8 | 1 | Disconnected 2025-11-14 | Lab contract ended. CIR not yet pulled from shaper |
| RF-1210 | Corporate data | HVR | D | 9 | 6 | In service |   |
| RF-1213 | Influent camera (1, existing) | HVR | C | 4 | 0.5 | In service |   |
| RF-1215 | Work order tablets / Wi-Fi | HVR | D | 1.5 | 2.3 | In service |   |
| RF-1217 | NMS / element management | HVR | B | 0.6 | 0.5 | In service |   |
| RF-1219 | Door access controllers | HVR | C | 0.4 | 0.5 | In service |   |
| RF-1301 | Tank level, altitude valve and mixer SCADA LAN | CLX | B | 1 | 1 | In service | 3 spare ports |
| RF-1304 | Pressure zone 4 PLC / historian | CLX | B | 2 | 1 | In service |   |
| RF-1306 | Tank site camera (1, existing) | CLX | C | 4 | 0.5 | In service |   |
| RF-1309 | NMS / element management | CLX | B | 0.6 | 0.5 | In service |   |
| RF-1311 | South crew room data and phones | CLX | D | 2.2 | 3.1 | In service |   |
| RF-1313 | Gate and hatch intrusion | CLX | A | 0.5 | 0.3 | In service |   |
| Nothing is currently provisioned in Class E. |   |   |   |   |   |   |   |

**Sheet: TCP lines**

| Analog and PRI service, Troublesome Creek WTP |   |   |   |   |   |
|---|---|---|---|---|---|
| Carrier account 336-555-0140 and sub-accounts. Wall field in filter building electrical room. Walked down 12 May 2026 by K. Williams. |   |   |   |   |   |
| Line | Number | Type | Lands on | Tag at the block | Calls on last bill |
| PRI-1 | 336-555-0140 to 0159 | ISDN PRI, 23B+D | TCP voice gateway, slot 1 | Main plant, DID block | 1,212 |
| A1 | 336-555-0161 | POTS | 66 block pr 3 | LAB FAX | 38 |
| A2 | 336-555-0162 | POTS | 66 block pr 4 | GEN VENDOR MODEM (unit replaced 2024, nothing connected) | 0 |
| A3 | 336-555-0163 | POTS | 66 block pr 7 | FILTER BLDG ELEV | 0 |
| A4 | 336-555-0164 | POTS | RJ31X, pr 9 | FACP 1 | 0 (toll-free not itemized) |
| A5 | 336-555-0165 | POTS | RJ31X, pr 10 | FACP 2 | 0 (toll-free not itemized) |
| A6 | 336-555-0166 | POTS | 66 block pr 12 | CL2 DIALER | 6 |
| A7 | 336-555-0167 | POTS | TCP voice gateway, FXO 0 | GW EMERG | 0 |
| Elevator is the 3-stop passenger car, filter building. FACP is the conventional panel in the filter building lobby, dialer-type communicator. |   |   |   |   |   |

**Sheet: Dial plan**

| Phone switch dial plan, all sites on the OPS cluster |   |   |   |   |   |
|---|---|---|---|---|---|
| Switch installed August 2021, software 14.2. Exported 2 June 2026. |   |   |   |   |   |
| Site partition | Pattern dialed | Strips | Sends to | Route | Comment |
| OPS-PT | 9.1\[2-9\]XX\[2-9\]XXXXXX | 9 | 1+10 digits | RL-OPS-SIP | Long distance |
| OPS-PT | 9.\[2-9\]XX\[2-9\]XXXXXX | 9 | 10 digits | RL-OPS-SIP | Local 10 digit |
| OPS-PT | 9.911 | 9 | 911 | RL-OPS-SIP | Emergency |
| OPS-PT | \[4-6\]XXX | none | 4 digits | On-net | Extensions, all sites |
| TCP-PT | 9.1\[2-9\]XX\[2-9\]XXXXXX | 9 | 1+10 digits | RL-TCP-PRI | Long distance |
| TCP-PT | 9.\[2-9\]XX\[2-9\]XXXXXX | 9 | 10 digits | RL-TCP-PRI | Local 10 digit |
| TCP-PT | 9.911 | 9 | 911 | RL-TCP-FXO | Emergency, gateway FXO 0 |
| HVR-PT | uses OPS-PT |   |   | RL-OPS-SIP |   |
| CLX-PT | uses OPS-PT |   |   | RL-OPS-SIP |   |
| Emergency call notification (screen pop / email): not configured. |   |   |   |   |   |

**Sheet: Location table**

| Emergency location records held by SIP carrier |   |   |   |   |
|---|---|---|---|---|
| One record per number block sent out RL-OPS-SIP. |   |   |   |   |
| Extensions | Site | Number sent | Address on record | Last verified |
| 4000-4399 | OPS | 336-555-0100 | 2750 Cone Mill Access Rd, Greensboro, NC 27405 | 2021-08-19 |
| 5000-5079 | HVR | 336-555-0100 | 2750 Cone Mill Access Rd, Greensboro, NC 27405 | 2021-08-19 |
| 6000-6019 | CLX | 336-555-0100 | 2750 Cone Mill Access Rd, Greensboro, NC 27405 | 2021-08-19 |
| 4400-4479 | TCP | (none, local gateway) | (none) |   |

## Coordinator\_letter\_26-05518.pdf

[Open the file](inputs/Coordinator_letter_26-05518.pdf) · PDF, 3 KB

```
Coordination request 26-05518
Page 1
Old Dominion Spectrum Services
Public safety and industrial/business frequency coordination, Roanoke, Virginia
27 May 2026
Samuel Hicks, Radio Systems Engineer
Reedy Fork Regional Water Authority
Request 26-05518: one additional UHF repeater pair, Bethany Ridge, Rockingham County, NC
Samuel,
We searched 450 to 470 MHz for one 12.5 kHz pair at 36.3050 N, 79.8500 W, 300 W ERP, emission 7K60FXE
and 7K60FXD. Three pairs pass. They are in our order of preference.
Pair
Base transmit
MHz
Base receive
MHz
Nearest co-channel
Nearest adjacent
channel
Contour result
A
453.7375
458.7375
102 mi, Fayetteville NC
57 mi, Durham NC
Clear by 7.4 dB
B
453.1500
458.1500
92 mi, Charlotte NC
46 mi, Siler City NC
Clear by 5.9 dB
C
453.0625
458.0625
69 mi, Cary NC
32 mi, Danville VA
Clear by 2.3 dB
The study covers co-channel and adjacent-channel service and interference contours for incumbents in the
licensing database as of 26 May. All three are eligible for governmental users. Any of them can be licensed at the
full 300 W ERP.
We are holding all three until 31 July 2026. Tell us which one you want and we will certify it and file your
modification the same week. If antenna height or location changes from what you sent us (184 ft base, 195 ft
centre), let us know before we certify. A lower antenna at the same spot does not need a new search.
Renee Baptiste
Coordination Desk
```

## ECR\_packet\_2026-06-18.pdf

[Open the file](inputs/ECR_packet_2026-06-18.pdf) · PDF, 21 KB

```
--- page 1 of 10 ---
RFRWA change requests for 18 June 2026
Page 1
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-021
Title
Run the whole ring at 256QAM
Requested by
Dmitri Dominguez, Network Engineer
Submitted
12 May 2026
Site / system
Microwave ring, all five hops
Wanted by
14 July 2026, before peak season
What I want changed
Lock all five hops at 256QAM with ACM turned off. Today they run ACM with the top step set to 64QAM.
Throughput goes from 135 to 183 Mbps per hop with no new hardware and no truck rolls. I can push it from the
NMS.
Why
Patricia's cameras and Steven's backups both need room on the ring and 64QAM will not give it to them. I want
ACM off so the capacity figure is one number people can plan on.
What I checked
Going from 64QAM to 256QAM moves the receiver threshold from -76 to -70 dBm on the 11 GHz radios and from
-76.5 to -70.5 on H1, so every hop gives up 6 dB. Using the path calculations:
Hop
RSL dBm
Margin at 64QAM
Margin at 256QAM
Minimum
Result
H1
-39.1
37.4
31.4
31.0
OK
H2
-42.5
33.5
27.5
25.0
OK
H3
-40.5
35.5
29.5
28.5
OK
H4
-40.7
35.3
29.3
26.5
OK
H5
-41.9
34.1
28.1
26.0
OK
Channel width stays 30 MHz so the emission designator does not change. License already lists modulations up to
1024QAM.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 2 of 10 ---
RFRWA change requests for 18 June 2026
Page 2
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-022
Title
Fourth UHF repeater channel at Bethany Ridge
Requested by
Samuel Hicks, Radio Systems Engineer
Submitted
29 May 2026
Site / system
LMR, BRG
Wanted by
27 July 2026, start of the US 220 main replacement
What I want changed
Add CH4 at BRG: one 100 W DMR repeater, same model as CH1 to CH3, with its own duplexer, antenna and line.
Frequency pair 453.7375 / 458.7375 MHz, the coordinator's first choice (their letter is in the folder).
Item
Detail
Antenna
Fiberglass collinear, 21.4 ft long, 8.2 dBd, 5.6 sq ft EPA with mount
Mounting
Leg C, base of antenna at 184 ft AGL so it clears everything else up there
Line
7/8 inch foam, 184 ft up the tower
Repeater
45 W idle, 420 W at full transmit, -48 V DC
Audio/data
Spare port on RoIP gateway, 0.1 Mbps each way
Why
CH2 ran 71% occupied in the busy hour in April. The US 220 job puts two more crews and an inspector on the air
for nine months. All three channels are already two-slot DMR, so there is no more to squeeze out of what we have.
The three-port combiner on Antenna 4 is full.
What I checked
Co-channel and adjacent channel: done by the coordinator, pair A is clean. Power: the repeater idles at 45 W,
which is nothing on that plant. Tower: needs some room, so I have put in ECR-26-030 to go with this one.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 3 of 10 ---
RFRWA change requests for 18 June 2026
Page 3
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-023
Title
High-power outdoor units on H5
Requested by
Terry Hussain, Field Communications Technician
Submitted
2 June 2026
Site / system
Microwave hop H5, CLX to OPS
Wanted by
As soon as parts land, 3 weeks
What I want changed
Replace both standard 11 GHz outdoor units on H5 with the high-power version. Same frequency, same dishes,
same channel. Adds 6 dB to transmit at both ends.
Why
H5 has been in low-signal alarm this spring. CLX reads about -51.6 and OPS about -51.4. The path calculation
says it should be near -42. In the 29 April and 1 June storms it dropped off 64QAM.
What I checked
Both ends are low by the same amount, so it is not one bad receiver. I swapped the OPS unit for the spare on 27
May and the number did not move, so the standard unit just does not have enough push for this path.
With +6 dB the margin at 64QAM goes from about 25 to about 31 dB against the 26 dB minimum. Dmitri says that
would leave it over the line at 128QAM too. Two hours per end from a lift at OPS and the handrail at CLX.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 4 of 10 ---
RFRWA change requests for 18 June 2026
Page 4
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-024
Title
Plant camera expansion over the ring
Requested by
Patricia Hollis, Security and Facilities Manager
Submitted
20 May 2026
Site / system
CCTV, TCP and HVR to OPS
Wanted by
30 September 2026
What I want changed
Put 24 new cameras on the ring and record all of them at the Operations Center.
Site
Cameras
Main stream, each
Total main
TCP
16
4.0 Mbps
64 Mbps
HVR
8
4.0 Mbps
32 Mbps
Total
24
96 Mbps to OPS
Please reserve 96 Mbps so the recording never drops frames. Return traffic is under 1 Mbps and already covered
by door access.
Why
The federal risk assessment we finished in February listed unwatched chemical storage at TCP and the HVR
digester area as our two biggest gaps. We need 30 days of full-resolution recording. Dispatch at OPS has to see
all 24 on the wall and be able to pull up any four at full resolution.
What I checked
Cameras are bought: H.265, main stream 4.0 Mbps plus a second stream we can set to 0.5 Mbps, which the wall
software can use. Two 12-bay recorders are also here, still boxed, each good for 40 cameras at 30 days. Both
plants have conditioned rack space and switch ports. Dmitri says that 256QAM gives me the room.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 5 of 10 ---
RFRWA change requests for 18 June 2026
Page 5
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-025
Title
Nine new RTUs on the MAS channel
Requested by
Mei Lynch, SCADA Engineer
Submitted
3 June 2026
Site / system
900 MHz MAS radio, master at BRG
Wanted by
First three 8 July, the rest September and October
What I want changed
Add nine stations to the existing 25 on the MAS channel. Each has the new standard pump panel, 240 holding
registers, read every cycle.
Station
County
Commissioning
Pisgah Church BPS
Guilford
July 8
Lake Jeanette LS
Guilford
July 8
Stokesdale meter vault
Guilford
July 9
Oak Ridge tank
Guilford
September
Summerfield BPS
Guilford
September
Ellisboro BPS
Rockingham
September
Madison interconnect
Rockingham
October
Whitsett LS
Guilford
October
Sedalia tank
Guilford
October
Why
Three stations go live with the pump contracts in July. The rest follow. All nine have been radio surveyed and
come in above -88 dBm.
What I checked
The master takes 64 addresses and we use 25. Cycle time today works out to 12.5 seconds from the poll list. One
read of 240 registers takes 0.80 s, so nine add 7.2 s and the cycle becomes 19.7 s. The limit is 20.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 6 of 10 ---
RFRWA change requests for 18 June 2026
Page 6
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-026
Title
Nightly backup copy to Troublesome Creek
Requested by
Steven Cook, IT Systems Manager
Submitted
26 May 2026
Site / system
Ring, OPS to TCP
Wanted by
1 August 2026
What I want changed
Give IT a 100 Mbps circuit from OPS to TCP, reserved around the clock, for the second copy of the backups. The
disk array is already racked at TCP.
Why
Our insurer wants a copy in another building. Today it goes by courier on drives every Friday.
What I checked
The nightly change set averages 210 GB and has not gone past 225 in six months. We run 22:00 to 05:00. Data
flows OPS to TCP, only acknowledgments come back. The software has its own throttle and resumes where it left
off if the line drops. 100 reserved means I never have to think about it, and it is there if we need to restore.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 7 of 10 ---
RFRWA change requests for 18 June 2026
Page 7
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-027
Title
Drop the carrier voice lines at Troublesome Creek
Requested by
Kayla Ford, Business Services Manager
Submitted
18 May 2026
Site / system
Voice, TCP
Wanted by
30 June 2026, end of billing term
What I want changed
Cancel the PRI and all seven analog lines at TCP. Port the 20 main numbers to the SIP trunk at OPS and put the
plant on the same dial plan as HVR and CLX. Dmitri figures 2.2 Mbps each way on the ring for 23 calls.
Why
TCP is the last site with its own carrier bill. The other two went over to the OPS trunk in 2021 and nobody has
complained.
What I checked
I went line by line through the last bill. Five of the seven analog lines made no calls at all. One is the lab fax, which
the lab says can go to email. One made six calls to the same number, which looks like a modem. The carrier
needs a disconnect list by 24 June or we roll to another year.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 8 of 10 ---
RFRWA change requests for 18 June 2026
Page 8
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-028
Title
Take out battery string B at Bethany Ridge
Requested by
Keisha Williams, Field Technician, Power
Submitted
5 May 2026
Site / system
DC power, BRG
Wanted by
Next site visit
What I want changed
Remove string B at BRG and run on string A. Do not replace B.
Why
B tested at 74% in April and one block is swelling. I do not want it in the rack through another summer. A is in good
shape at 92%.
What I checked
Telecom load is under 700 W. The rating table has one string carrying 700 W for about 14 hours. The longest
power outage at BRG in five years was 5 hours 40 minutes.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 9 of 10 ---
RFRWA change requests for 18 June 2026
Page 9
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-029
Title
Second power supply and B feed for the HVR radio
Requested by
Keisha Williams, Field Technician, Power
Submitted
5 May 2026
Site / system
DC power, HVR
Wanted by
25 June 2026
What I want changed
Fit the second hot-swap power supply in the shared H3/H4 indoor unit and feed it from breaker B-2 (10 A, spare).
Supply and cable are in stock. Adds 7 W.
Why
One breaker trip at HVR drops both H3 and H4 today.
What I checked
Unit is rated for insertion while running. The A supply stays live the whole time. The unit draws about 2.5 A. HVR
has a generator.
Reviewer
Recommendation
Board date
Signed
18 June 2026

--- page 10 of 10 ---
RFRWA change requests for 18 June 2026
Page 10
Reedy Fork Regional Water Authority
Engineering Change Request   ECR-26-030
Title
Swap the 6 ft H1 dish at Bethany Ridge for a 3 ft
Requested by
Samuel Hicks, Radio Systems Engineer
Submitted
29 May 2026
Site / system
Tower, BRG
Wanted by
Same climb as ECR-26-022
What I want changed
Replace the BRG end of H1 (6 ft, 155 ft up) with a standard 3 ft dish on the same mount. OPS end stays 6 ft.
Why
The 6 ft is the biggest thing on that tower and the last structural letter left almost no room. This makes the space
for the CH4 antenna.
What I checked
The 3 ft dish has 6.0 dB less gain. H1 margin at 64QAM goes from 37.4 to 31.4 dB. Minimum is 31.0, so it passes.
By the numbers in the structural letter the swap works: (31.6 - 9.4) x 155 = 3,441 sq ft x ft off, against 2,664 for my
antenna and line.
Reviewer
Recommendation
Board date
Signed
18 June 2026
```

## FCC\_license\_extracts.txt

[Open the file](inputs/FCC_license_extracts.txt) · text, 3 KB

```
RFRWA - FCC LICENSE EXTRACTS                          pulled 2026-04-06  S. Hicks
Reference copy. Official record is the licensing database.
LICENSEE: REEDY FORK REGIONAL WATER AUTHORITY         FRN 00XXXXXXXX (on file)

=======================================================================
MICROWAVE      Radio service MW     Grant 2021-12-08    Expires 2031-12-08
=======================================================================
Call sign  Station  Path         Freq MHz    Emission  Pol  Antenna        Beam  Max EIRP
                                                           ft  gain dBi   deg   dBm
---------  -------  -----------  ---------  --------  ---  -------------  ----  --------
WRRF411    OPS      H1 to BRG      6226.89  30M0D7W   V    6 ft  38.8      1.8   67.5
WRRF412    BRG      H1 to OPS      5974.85  30M0D7W   V    6 ft  38.8      1.8   66.4
WRRF412    BRG      H2 to TCP     11245.00  30M0D7W   H    3 ft  37.8      2.1   63.3
WRRF413    TCP      H2 to BRG     10755.00  30M0D7W   H    3 ft  37.8      2.1   63.3
WRRF413    TCP      H3 to HVR     10955.00  30M0D7W   V    4 ft  40.4      1.6   65.9
WRRF414    HVR      H3 to TCP     11445.00  30M0D7W   V    3 ft  37.8      2.1   63.3
WRRF414    HVR      H4 to CLX     11325.00  30M0D7W   H    3 ft  37.8      2.1   63.3
WRRF415    CLX      H4 to HVR     10835.00  30M0D7W   H    4 ft  40.4      1.6   65.9
WRRF415    CLX      H5 to OPS     11115.00  30M0D7W   V    3 ft  37.8      2.1   63.3
WRRF411    OPS      H5 to CLX     11605.00  30M0D7W   V    3 ft  37.8      2.1   63.3

Digital modulation listed, all paths: QPSK through 1024QAM, adaptive.
Antenna structure registration: none, all stations.
Special conditions: none.

=======================================================================
LAND MOBILE
=======================================================================
Call sign WRKD208   Radio service IG   Grant 2022-03-30   Expires 2032-03-30
  Loc 1  Bethany Ridge, Rockingham Co, NC   36-18-18.0 N  079-51-00.0 W
         Ground elev 962 ft   Structure 195 ft   Overall 199 ft   ASR: none
         FB2  451.23750   ERP 300 W   7K60FXE 7K60FXD   Ant ht 177 ft
         FB2  452.86250   ERP 300 W   7K60FXE 7K60FXD   Ant ht 177 ft
  Loc 2  Mobiles 160, countywide Guilford, Rockingham, Alamance, Randolph
         MO   456.23750  457.86250   45 W

Call sign WRKD209   Radio service PW   Grant 2022-03-30   Expires 2032-03-30
  Loc 1  Bethany Ridge (as above)
         FB2  453.41250   ERP 300 W   7K60FXE 7K60FXD   Ant ht 177 ft
  Loc 2  Mobiles 160       MO   458.41250   45 W

=======================================================================
MULTIPLE ADDRESS SYSTEM   Call sign WRNM631   Radio service MS
=======================================================================
  Master   Bethany Ridge   TX 952.15625   RX 928.15625   11K2F2D   ERP 25 W
  Remotes  any number within 45 mi of master
```

## MAS\_poll\_list.xlsx

[Open the file](inputs/MAS_poll_list.xlsx) · Excel workbook, 7 KB

**Sheet: Poll list**

| MAS channel poll list, 952.15625 / 928.15625 MHz |   |   |   |   |   |
|---|---|---|---|---|---|
| Modbus RTU over 9,600 bps radio, 10 bits per character. One master at BRG, one poll at a time. Function code 3 reads. Retry % is May 2026. |   |   |   |   |   |
| RTU | Station | County | Registers read | Transactions per cycle | Retry % |
| RTU-01 | Lees Chapel Rd BPS | Guilford | 64 | 1 | 2 |
| RTU-02 | Hines Mill tank | Guilford | 40 | 1 | 1 |
| RTU-03 | Climax Road tank (CLX) | Guilford | 180 | 2 | 2 |
| RTU-04 | Osceola PRV vault | Guilford | 16 | 1 | 3 |
| RTU-05 | Reedy Fork LS 2 | Guilford | 48 | 1 | 4 |
| RTU-06 | Reedy Fork LS 4 | Guilford | 48 | 1 | 11 |
| RTU-07 | Haw Reclamation headworks (HVR) | Guilford | 220 | 2 | 2 |
| RTU-08 | Bethany BPS | Rockingham | 96 | 1 | 3 |
| RTU-09 | Monroeton meter vault | Rockingham | 16 | 1 | 2 |
| RTU-10 | Grooms Rd LS | Rockingham | 56 | 1 | 6 |
| RTU-11 | Raw water intake (TCP) | Rockingham | 200 | 2 | 2 |
| RTU-12 | Summit Ave LS | Guilford | 52 | 1 | 2 |
| RTU-13 | McLeansville tank | Guilford | 40 | 1 | 1 |
| RTU-14 | Gibsonville interconnect | Guilford | 32 | 1 | 3 |
| RTU-15 | Burlington Rd LS | Guilford | 60 | 1 | 2 |
| RTU-16 | Pleasant Garden BPS | Guilford | 90 | 1 | 4 |
| RTU-17 | Hagan Stone PRV | Guilford | 12 | 1 | 9 |
| RTU-18 | Bethany Ridge booster (BRG) | Rockingham | 170 | 2 | 1 |
| RTU-19 | Brown Summit tank | Guilford | 44 | 1 | 2 |
| RTU-20 | Brown Summit LS | Guilford | 56 | 1 | 5 |
| RTU-21 | Midway meter vault | Rockingham | 16 | 1 | 3 |
| RTU-22 | Wentworth interconnect | Rockingham | 30 | 1 | 8 |
| RTU-23 | Huffine Mill LS | Guilford | 48 | 1 | 2 |
| RTU-24 | Alamance Church BPS | Guilford | 88 | 1 | 3 |
| RTU-25 | Forest Oaks tank | Guilford | 40 | 1 | 1 |

**Sheet: Timing**

| Time for one transaction |   |
|---|---|
| Measured on service monitor 9 Feb 2026. Same for every RTU on the channel. |   |
| Component | Milliseconds |
| Master key-up and data sync | 45 |
| Request, 8 characters | 8 x 10 bits at 9,600 bps |
| RTU processing | 150 |
| Remote key-up and data sync | 45 |
| Reply, 5 characters + 2 per register | at 9,600 bps |
| Remote unkey | 20 |
| Gap before next poll | 30 |

## NMS\_ring\_daily\_2026-01-01\_to\_2026-06-09.csv

[Open the file](inputs/NMS_ring_daily_2026-01-01_to_2026-06-09.csv) · CSV table, 80 KB

| date | hop | rx\_site | far\_end\_tx\_dbm | rsl\_median\_dbm | rsl\_max\_dbm | rsl\_min\_dbm | lowest\_rx\_modulation | es | ses | uas |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-01 | H1 | BRG | 27 | -39.3 | -38.9 | -44.1 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H1 | OPS | 27 | -38.9 | -38.2 | -43.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H2 | TCP | 22 | -42.9 | -42.0 | -43.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H2 | BRG | 22 | -42.6 | -41.9 | -43.6 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H3 | HVR | 22 | -41.1 | -40.4 | -44.1 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H3 | TCP | 22 | -40.9 | -40.5 | -44.7 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H4 | CLX | 22 | -40.6 | -40.3 | -41.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H4 | HVR | 22 | -41.0 | -40.5 | -41.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H5 | OPS | 22 | -42.1 | -41.5 | -44.7 | 64QAM | 0 | 0 | 0 |
| 2026-01-01 | H5 | CLX | 22 | -42.3 | -41.6 | -45.0 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H1 | BRG | 27 | -39.2 | -38.6 | -40.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H1 | OPS | 27 | -38.8 | -38.2 | -40.1 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H2 | TCP | 22 | -42.5 | -41.7 | -46.0 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H2 | BRG | 22 | -42.4 | -41.8 | -45.5 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H3 | HVR | 22 | -40.9 | -40.4 | -42.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H3 | TCP | 22 | -41.3 | -40.6 | -43.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H4 | CLX | 22 | -40.5 | -40.0 | -41.6 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H4 | HVR | 22 | -41.0 | -40.2 | -41.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H5 | OPS | 22 | -42.1 | -41.7 | -42.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-02 | H5 | CLX | 22 | -42.2 | -41.4 | -43.3 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H1 | BRG | 27 | -39.5 | -39.0 | -41.7 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H1 | OPS | 27 | -39.1 | -38.3 | -41.0 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H2 | TCP | 22 | -42.5 | -41.8 | -44.2 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H2 | BRG | 22 | -42.4 | -41.8 | -44.6 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H3 | HVR | 22 | -40.9 | -40.1 | -44.5 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H3 | TCP | 22 | -40.9 | -40.5 | -44.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H4 | CLX | 22 | -40.8 | -40.4 | -43.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H4 | HVR | 22 | -41.3 | -40.5 | -43.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H5 | OPS | 22 | -42.0 | -41.1 | -43.3 | 64QAM | 0 | 0 | 0 |
| 2026-01-03 | H5 | CLX | 22 | -42.2 | -41.9 | -43.0 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H1 | BRG | 27 | -38.9 | -38.4 | -39.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H1 | OPS | 27 | -38.8 | -38.2 | -40.1 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H2 | TCP | 22 | -42.8 | -42.1 | -57.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H2 | BRG | 22 | -42.5 | -42.2 | -56.5 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H3 | HVR | 22 | -41.3 | -40.8 | -49.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H3 | TCP | 22 | -40.8 | -40.3 | -48.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H4 | CLX | 22 | -40.4 | -39.5 | -54.0 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H4 | HVR | 22 | -40.7 | -40.3 | -54.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H5 | OPS | 22 | -42.0 | -41.5 | -58.7 | 64QAM | 0 | 0 | 0 |
| 2026-01-04 | H5 | CLX | 22 | -42.2 | -41.4 | -59.2 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H1 | BRG | 27 | -39.1 | -38.4 | -40.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H1 | OPS | 27 | -38.9 | -38.2 | -40.5 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H2 | TCP | 22 | -42.7 | -42.1 | -45.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H2 | BRG | 22 | -42.6 | -41.8 | -45.5 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H3 | HVR | 22 | -40.9 | -40.1 | -42.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H3 | TCP | 22 | -40.8 | -40.4 | -42.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H4 | CLX | 22 | -40.6 | -40.0 | -42.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H4 | HVR | 22 | -40.9 | -40.4 | -42.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H5 | OPS | 22 | -42.0 | -41.6 | -43.5 | 64QAM | 0 | 0 | 0 |
| 2026-01-05 | H5 | CLX | 22 | -42.4 | -41.8 | -43.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H1 | BRG | 27 | -39.5 | -38.6 | -40.6 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H1 | OPS | 27 | -38.9 | -38.5 | -40.2 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H2 | TCP | 22 | -42.7 | -42.3 | -44.6 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H2 | BRG | 22 | -42.4 | -41.7 | -43.7 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H3 | HVR | 22 | -40.8 | -40.4 | -43.9 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H3 | TCP | 22 | -40.9 | -40.1 | -43.3 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H4 | CLX | 22 | -40.4 | -39.8 | -42.4 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H4 | HVR | 22 | -40.9 | -40.0 | -42.8 | 64QAM | 0 | 0 | 0 |
| 2026-01-06 | H5 | OPS | 22 | -42.1 | -41.8 | -43.5 | 64QAM | 0 | 0 | 0 |

… (1,521 more rows in the original file)

## Ring\_path\_data.xlsx

[Open the file](inputs/Ring_path_data.xlsx) · Excel workbook, 9 KB

**Sheet: Sites**

| RFRWA microwave ring - sites |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ring order OPS - BRG - TCP - HVR - CLX - OPS. All circuits home to OPS. |   |   |   |   |   |   |
| Site | Name | County | Latitude | Longitude | Structure | Standby generator |
| OPS | Operations Center, Greensboro | Guilford | 36.085 | -79.77 | 90 ft monopole behind warehouse | Yes, diesel |
| BRG | Bethany Ridge tower | Rockingham | 36.305 | -79.85 | 195 ft self-support, 1996 | No |
| TCP | Troublesome Creek WTP | Rockingham | 36.29 | -79.66 | Filter building roof mast | Yes, diesel (plant) |
| HVR | Haw Reclamation Facility | Guilford | 36.14 | -79.565 | 80 ft monopole | Yes, diesel (plant) |
| CLX | Climax Road tank | Guilford | 35.985 | -79.64 | Elevated tank, dishes on handrail. H4 dish on east rail, H5 dish on northwest rail | Yes, natural gas |

**Sheet: Hops**

| Hop data and path calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Path study by Catawba Path Engineering, job 21-0417, Sept 2021. As-built 02/2022. Receive level is per direction and the same both ways. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hop | End A | End B | Band | Path km | Centre freq MHz (A to B) | Channel MHz | Antenna A | Gain A dBi | Antenna B | Gain B dBi | Line loss A dB | Line loss B dB | Atmospheric and misc loss dB | Tx power at 64QAM dBm | Calculated RSL at 64QAM dBm |
| H1 | OPS | BRG | 6 GHz (L6) | 25.5 | 6226.89 | 30 | 6 ft | 38.8 | 6 ft | 38.8 | 2.3 | 3.4 | 1.5 | 27 | -39.1 |
| H2 | BRG | TCP | 11 GHz | 17.1 | 11245 | 30 | 3 ft | 37.8 | 3 ft | 37.8 | 0.5 | 0.5 | 1 | 22 | -42.5 |
| H3 | TCP | HVR | 11 GHz | 18.7 | 10955 | 30 | 4 ft | 40.4 | 3 ft | 37.8 | 0.5 | 0.5 | 1 | 22 | -40.5 |
| H4 | HVR | CLX | 11 GHz | 18.5 | 11325 | 30 | 3 ft | 37.8 | 4 ft | 40.4 | 0.5 | 0.5 | 1 | 22 | -40.7 |
| H5 | CLX | OPS | 11 GHz | 16.1 | 11115 | 30 | 3 ft | 37.8 | 3 ft | 37.8 | 0.5 | 0.5 | 1 | 22 | -41.9 |
| Ring protection: G.8032 v2. RPL owner is TCP. H3 (TCP-HVR) is the blocked link when the ring is whole. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| H1 is waveguide-fed with indoor radios at both ends. H2 to H5 have outdoor radios mounted at the dish. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard 3 ft dish at 6.2 GHz, same manufacturer: 32.8 dBi. 6 ft: 38.8 dBi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Radio table**

| Radio performance, 30 MHz channel |   |   |   |   |
|---|---|---|---|---|
| From manufacturer data sheet rev H. Throughput is layer 2, 512-byte frames, each direction. Radios are full duplex. |   |   |   |   |
| Radio | Modulation | Throughput Mbps | Max Tx power dBm | Rx threshold at BER 1E-6 dBm |
| 6 GHz indoor radio | QPSK | 40 | 31 | -90 |
| 6 GHz indoor radio | 16QAM | 84 | 29 | -83.5 |
| 6 GHz indoor radio | 32QAM | 108 | 28 | -80 |
| 6 GHz indoor radio | 64QAM | 135 | 27 | -76.5 |
| 6 GHz indoor radio | 128QAM | 160 | 26 | -73.5 |
| 6 GHz indoor radio | 256QAM | 183 | 25 | -70.5 |
| 6 GHz indoor radio | 512QAM | 204 | 23 | -67.5 |
| 11 GHz outdoor radio | QPSK | 40 | 26 | -89.5 |
| 11 GHz outdoor radio | 16QAM | 84 | 24 | -83 |
| 11 GHz outdoor radio | 32QAM | 108 | 23 | -79.5 |
| 11 GHz outdoor radio | 64QAM | 135 | 22 | -76 |
| 11 GHz outdoor radio | 128QAM | 160 | 21 | -73 |
| 11 GHz outdoor radio | 256QAM | 183 | 20 | -70 |
| 11 GHz outdoor radio | 512QAM | 204 | 18 | -67 |
| ACM is licensed and fitted on every radio. Current NMS setting on all hops: ACM on, top modulation 64QAM, floor QPSK. |   |   |   |   |
| High-power 11 GHz outdoor unit (HP option): add 6 dB to Tx power at every modulation. Thresholds unchanged. |   |   |   |   |

## Site\_DC\_power.xlsx

[Open the file](inputs/Site_DC_power.xlsx) · Excel workbook, 9 KB

**Sheet: BRG load**

| Bethany Ridge -48 V DC load |   |   |   |   |   |
|---|---|---|---|---|---|
| Clamp and shunt readings 21 April 2026, K. Williams. Rack 2 has one empty battery shelf position with breaker. |   |   |   |   |   |
| Item | Qty | Draw each, idle or steady W | Draw each, transmitting W | Breaker | Remarks |
| 6 GHz indoor radio, H1 | 1 | 62 |   | A-1 15A |   |
| 11 GHz radio, H2 (indoor + outdoor unit) | 1 | 58 |   | A-2 15A |   |
| Ring switch | 1 | 48 |   | A-3 10A |   |
| MAS master radio, 900 MHz | 1 | 35 |   | A-5 10A | Figure is at its normal polling duty |
| UHF repeater 100 W, CH1 to CH3 | 3 | 45 | 420 | B-1 to B-3 25A | Transmit figure at full RF output |
| RoIP gateway | 1 | 12 |   | B-5 5A | 4 ports, 3 used |
| Site monitor, camera, door panel | 1 | 10 |   | B-6 5A |   |
| Rectifiers: 3 x 1,000 W, N+1. Shelter has no generator and no inlet. |   |   |   |   |   |

**Sheet: HVR load**

| Haw Reclamation telecom room -48 V DC load |   |   |   |   |   |
|---|---|---|---|---|---|
| Readings 23 April 2026, K. Williams. |   |   |   |   |   |
| Item | Qty | Draw each, idle or steady W | Draw each, transmitting W | Breaker | Remarks |
| 11 GHz radios, H3 and H4 (shared indoor unit) | 1 | 118 |   | A-1 15A | Second power supply slot empty, hot-swap |
| Ring switch | 1 | 48 |   | A-3 10A |   |
| Plant LAN core switch | 1 | 210 |   | A-4 20A |   |
| Phone gateway | 1 | 46 |   | A-6 10A |   |
| Site monitor, door panel | 1 | 10 |   | A-8 5A |   |
| Panel B breakers B-2, B-4, B-5 are spare, 10 A. Panels A and B are fed by separate cables from the plant bus. |   |   |   |   |   |
| Rectifiers: 3 x 1,000 W, N+1. |   |   |   |   |   |

**Sheet: Battery tests**

| Battery discharge tests, spring 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Constant-power discharge to 1.75 V per cell, corrected to 77 F. Percent of published capacity. Every string is model 12FT190, 48 V nominal. |   |   |   |   |   |   |
| Site | String | In service | Test date | Result % | Technician | Remarks |
| OPS | A | 2022-03 | 2026-04-14 | 97 | T. Hussain |   |
| OPS | B | 2022-03 | 2026-04-14 | 96 | T. Hussain |   |
| BRG | A | 2021-11 | 2026-04-21 | 92 | K. Williams |   |
| BRG | B | 2018-06 | 2026-04-21 | 74 | K. Williams | Block 3 jar swollen slightly |
| TCP | A | 2023-05 | 2026-04-22 | 98 | K. Williams |   |
| HVR | A | 2022-09 | 2026-04-23 | 96 | K. Williams |   |
| CLX | A | 2020-10 | 2026-04-28 | 89 | T. Hussain |   |

**Sheet: Battery ratings**

| 12FT190 front-terminal VRLA, 48 V string |   |
|---|---|
| Published constant-power ratings to 1.75 V per cell at 77 F, watts per string, new. |   |
| Hours | Watts per string |
| 4 | 1980 |
| 5 | 1660 |
| 8 | 1145 |
| 10 | 950 |
| 12 | 815 |
| 16 | 633 |
| 20 | 520 |
| 24 | 440 |
| 36 | 305 |

## Site\_access\_log\_2026.csv

[Open the file](inputs/Site_access_log_2026.csv) · CSV table, 6 KB

| date | site | in | out | name | company | purpose |
|---|---|---|---|---|---|---|
| 2026-01-05 | BRG | 09:20 | 10:10 | S. Hicks | RFRWA | Monthly shelter inspection |
| 2026-01-06 | HVR | 08:50 | 09:25 | S. Hicks | RFRWA | Blower VFD noise check on LAN |
| 2026-01-13 | HVR | 09:40 | 10:45 | S. Hicks | RFRWA | Monthly inspection |
| 2026-01-14 | HVR | 11:05 | 13:10 | K. Williams | RFRWA | Generator monthly run |
| 2026-01-16 | HVR | 10:50 | 11:25 | S. Hicks | RFRWA | Blower VFD noise check on LAN |
| 2026-01-19 | BRG | 14:20 | 17:45 | S. Hicks | RFRWA | CH2 repeater PA alarm, reset |
| 2026-01-20 | OPS | 14:50 | 15:25 | K. Williams | RFRWA | Rectifier check |
| 2026-01-21 | CLX | 13:40 | 14:45 | K. Williams | RFRWA | Hatch switch replaced |
| 2026-01-22 | OPS | 10:50 | 12:45 | S. Hicks | RFRWA | Generator monthly run |
| 2026-01-26 | HVR | 09:20 | 12:25 | K. Williams | RFRWA | Monthly inspection |
| 2026-01-27 | BRG | 09:20 | 11:10 | T. Hussain | RFRWA | CH2 repeater PA alarm, reset |
| 2026-01-29 | HVR | 11:05 | 13:10 | K. Williams | RFRWA | Monthly inspection |
| 2026-01-30 | OPS | 07:40 | 08:25 | S. Hicks | RFRWA | Generator monthly run |
| 2026-02-02 | HVR | 13:40 | 16:10 | T. Hussain | RFRWA | Blower VFD noise check on LAN |
| 2026-02-06 | HVR | 11:20 | 14:45 | K. Williams | RFRWA | Generator monthly run |
| 2026-02-09 | OPS | 09:00 | 15:20 | Guilford Mechanical | contractor | Rooftop unit 2 compressor, warehouse |
| 2026-02-09 | TCP | 10:50 | 12:25 | K. Williams | RFRWA | PLC panel 3 comm card |
| 2026-02-11 | TCP | 11:40 | 13:45 | K. Williams | RFRWA | Roof drain cleaning near mast, no climb |
| 2026-02-13 | TCP | 09:40 | 11:45 | T. Hussain | RFRWA | Ring switch firmware |
| 2026-02-17 | HVR | 13:40 | 14:25 | K. Williams | RFRWA | Monthly inspection |
| 2026-02-23 | BRG | 11:50 | 14:45 | S. Hicks | RFRWA | CH2 repeater PA alarm, reset |
| 2026-02-24 | TCP | 13:05 | 14:45 | S. Hicks | RFRWA | Ring switch firmware |
| 2026-02-25 | CLX | 09:50 | 10:25 | T. Hussain | RFRWA | Hatch switch replaced |
| 2026-02-26 | CLX | 11:20 | 14:10 | S. Hicks | RFRWA | Mixer motor megger |
| 2026-03-02 | OPS | 13:40 | 15:45 | K. Williams | RFRWA | UPS filter |
| 2026-03-03 | BRG | 13:50 | 14:25 | K. Williams | RFRWA | HVAC filter and drain |
| 2026-03-04 | BRG | 13:50 | 16:45 | T. Hussain | RFRWA | CH2 repeater PA alarm, reset |
| 2026-03-05 | BRG | 14:50 | 15:25 | T. Hussain | RFRWA | Mowing, contractor escorted |
| 2026-03-10 | BRG | 10:50 | 13:10 | K. Williams | RFRWA | Monthly shelter inspection |
| 2026-03-11 | BRG | 10:10 | 13:40 | S. Hicks | RFRWA | Radio inventory walk-through |
| 2026-03-11 | HVR | 12:05 | 15:45 | K. Williams | RFRWA | Generator monthly run |
| 2026-03-13 | HVR | 09:20 | 12:10 | T. Hussain | RFRWA | Door panel battery |
| 2026-03-16 | CLX | 07:15 | 16:30 | J. Pruitt + 3 | Carolina Tank Coatings | Overcoat prep. Pressure wash, hang containment and rigging, north half of handrail and catwalk |
| 2026-03-16 | TCP | 10:40 | 11:25 | S. Hicks | RFRWA | PLC panel 3 comm card |
| 2026-03-17 | CLX | 07:10 | 17:05 | J. Pruitt + 3 | Carolina Tank Coatings | Containment tarps up northwest side, spot blast and prime |
| 2026-03-18 | BRG | 14:20 | 16:25 | K. Williams | RFRWA | Gate lock replaced |
| 2026-03-18 | CLX | 07:20 | 16:50 | J. Pruitt + 3 | Carolina Tank Coatings | Finish coat north half, spray |
| 2026-03-19 | BRG | 09:40 | 12:45 | S. Hicks | RFRWA | Monthly shelter inspection |
| 2026-03-19 | CLX | 08:00 | 12:15 | J. Pruitt + 2 | Carolina Tank Coatings | Strike rigging, clean up |
| 2026-03-23 | BRG | 09:05 | 10:45 | K. Williams | RFRWA | HVAC filter and drain |
| 2026-03-24 | BRG | 09:40 | 10:25 | S. Hicks | RFRWA | HVAC filter and drain |
| 2026-03-25 | BRG | 08:20 | 10:45 | S. Hicks | RFRWA | Mowing, contractor escorted |
| 2026-03-27 | HVR | 08:20 | 11:25 | S. Hicks | RFRWA | Monthly inspection |
| 2026-03-31 | BRG | 12:40 | 14:45 | T. Hussain | RFRWA | Monthly shelter inspection |
| 2026-04-01 | OPS | 09:20 | 10:25 | T. Hussain | RFRWA | UPS filter |
| 2026-04-02 | OPS | 13:05 | 14:25 | T. Hussain | RFRWA | Swap failed fan, core switch |
| 2026-04-03 | TCP | 12:05 | 14:25 | T. Hussain | RFRWA | Ring switch firmware |
| 2026-04-06 | BRG | 07:40 | 10:25 | S. Hicks | RFRWA | HVAC filter and drain |
| 2026-04-07 | BRG | 13:05 | 14:10 | K. Williams | RFRWA | Gate lock replaced |
| 2026-04-08 | CLX | 13:05 | 16:10 | K. Williams | RFRWA | Altitude valve service |
| 2026-04-09 | BRG | 11:05 | 13:10 | S. Hicks | RFRWA | Mowing, contractor escorted |
| 2026-04-13 | OPS | 13:50 | 14:10 | S. Hicks | RFRWA | UPS filter |
| 2026-04-14 | HVR | 14:05 | 16:45 | K. Williams | RFRWA | Blower VFD noise check on LAN |
| 2026-04-14 | OPS | 08:15 | 15:30 | T. Hussain | RFRWA | Battery discharge test A and B |
| 2026-04-15 | CLX | 10:05 | 12:45 | T. Hussain | RFRWA | Altitude valve service |
| 2026-04-17 | HVR | 10:20 | 13:25 | S. Hicks | RFRWA | Blower VFD noise check on LAN |
| 2026-04-21 | BRG | 08:30 | 15:45 | K. Williams | RFRWA | Battery discharge test A and B |
| 2026-04-22 | TCP | 08:20 | 13:50 | K. Williams | RFRWA | Battery discharge test |
| 2026-04-23 | HVR | 08:10 | 14:05 | K. Williams | RFRWA | Battery discharge test, load readings |

… (25 more rows in the original file)

## TS-014\_rev4\_design\_criteria.docx

[Open the file](inputs/TS-014_rev4_design_criteria.docx) · Word document, 38 KB

#### TS-014 Communications design criteria and change review

Reedy Fork Regional Water Authority. Revision 4, 3 November 2025. Owner: Telecommunications and Controls Manager.

##### 1 Use

1.1 This standard covers the microwave ring, land mobile radio, SCADA radio, site power, towers and voice at the five ring sites.

1.2 It sets Authority requirements. It does not repeat outside codes, license terms or manufacturer limits, which also apply.

##### 2 Change requests

2.1 Anyone may submit an Engineering Change Request. The reviewer recommends and the Communications Change Board decides. The Board is the Director of Operations, the Chief Engineer, the Water Treatment Superintendent and the Finance Director.

2.2 Recommendations are: Approve, Approve with changes, Defer, or Reject. A recommendation to approve with changes or to defer names each condition, who closes it, and what shows it is closed.

2.3 The reviewer shows the combined load on the ring, site power and towers of everything recommended at the same meeting.

2.4 Corrective maintenance that returns equipment to its as-built condition does not need Board approval. Tell the Telecommunications and Controls Manager.

##### 3 Service classes

| Class | Use                                  | Ring treatment                                             |
|-------|--------------------------------------|------------------------------------------------------------|
| A     | Life safety and regulatory           | CIR                                                        |
| B     | Water and wastewater process control | CIR                                                        |
| C     | Dispatch, operations voice, security | CIR                                                        |
| D     | Business systems                     | CIR                                                        |
| E     | Anything that can wait               | No CIR. Shaped, carried in whatever is left, dropped first |

3.1 When requests compete for the same resource, Class A is served first, then B, C and D.

##### 4 Ring capacity

4.1 With any one hop down, every remaining hop must carry the CIR of every circuit then routed over it.

4.2 Total CIR on a hop, in either direction, may not exceed 80% of hop throughput at the committed modulation.

4.3 The committed modulation of a hop is the highest step at which it meets section 5. ACM may run above it. Only Class E may depend on the steps above it.

##### 5 Microwave hops

5.1 Fade margin is receive level less receiver threshold, both at the modulation being claimed. Use the in-service monthly median receive level where the hop exists.

5.2 Fade margin must not be less than the minimum listed for the hop in the path data.

5.3 After antenna, feedline or radio work, receive level must hold within 2 dB of the path calculation for seven days before new traffic depends on the hop.

##### 6 Site power

6.1 Batteries must carry the site for 8 hours where there is a standby generator and 24 hours where there is none.

6.2 Use average load in watts. Figure base repeaters at 30% transmit duty. Use battery capacity as last tested, all strings in service.

##### 7 Towers

7.1 Nothing is added to or changed on a tower without a letter from the structural engineer of record covering that change.

7.2 Where any member is at 95% or more, the sum of EPA times centre elevation may not go up.

##### 8 SCADA radio

8.1 A full poll cycle, retries included, may not exceed 20 seconds on a channel that carries pump or tank control.

8.2 Figure retries by increasing each station's time by its retry percentage. For a new station use 4%.

##### 9 When work may be done

9.1 Work that takes a ring hop down is done Tuesday, Wednesday or Thursday, 22:00 to 04:00, one hop per night.

9.2 From 15 July to 15 September no planned work may interrupt a ring hop, a land mobile channel or SCADA polling.

9.3 Corrective maintenance may be done at any time with the duty operator's agreement.

##### Revision history

Rev 2, 6/2021, ring project. Rev 3, 2/2023, SCADA poll limit. Rev 4, 11/2025, tower rule 7.2 and service classes.
