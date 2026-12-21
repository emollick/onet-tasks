# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-02\_Marquez\_crew\_times\_bench\_test.eml

[Open the file](inputs/2026-07-02_Marquez_crew_times_bench_test.eml) · email, 3 KB

```
From: Kathleen Marquez <kmarquez@linecreektelemetry.com>
To: Systems Engineering <systems@linecreektelemetry.com>
Cc: Andre Ivanova <aivanova@linecreektelemetry.com>, Luis Hill <lhill@linecreektelemetry.com>, George Kim <gkim@linecreektelemetry.com>
Date: Thu, 02 Jul 2026 16:42:10 -0500
Subject: 26-014 Fishing River: crew, times and bench test notes

Hello,

Here is everything I have for scheduling the Fishing River job.

MATERIAL AND CREW
- Servers, switch, firewall, UPS and rack: here and tested. Go to the plant Tuesday 14 July.
- Radios, antennas, cable, arrestors: 13 radios (11 plus 2 spares) arrive Wednesday 15 July.
- Luis and George mount and wire the new radios, masts and antennas at S01, S03, S05, S07, S08, S09, S10 and S11 from Thursday 16 to Tuesday 21 July. New radios go next to the old ones and get their own power. Nothing on the old system is unplugged.
- The tower crew is Ozark Tower Service. They are ours for Wednesday 22 July (Ridge Tower AP, done by early afternoon) and Thursday 23 July (Elm Grove Standpipe in the morning, Foxtail Tower in the afternoon). They cannot come sooner and daylight only. They are not coming back for the changeovers, and nobody needs to climb for those.
- For the changeovers themselves: Luis and George in the field, Andre at the plant on the host. That is everyone. Each of them has a truck and a phone with coverage at every site. Nobody else from the office will be on site.

HOW LONG THINGS TAKE (Luis and George agreed these)
- Move one site, M12 controller: 50 min. C30 controller: 60 min, includes the power cycle. Two people at two sites can work at the same time.
- Prove the level exchange and pump call for a pair of sites, once both ends are over: 25 min. Pumps are back in automatic after that.
- Point checks: 1 min per point, and Andre can only do one site at a time. Pumps stay in automatic during point checks.
- Going back to the old system, from the decision to pumps working from the old host: 45 min for the Elm Grove pair or the Foxtail pair. 75 min for the Ridge group (S01, S02, S07). 45 min for Ridge Tower S02 alone. 30 min for any one of S08 to S11. Driving is extra if they have left the site.

Andre's notes from the bench test are below. The District witnessed it and signed on 19 June.

Regards,
Kathleen Marquez
Project Coordinator
Line Creek Telemetry, LLC

--- from Andre, 19 June ---
Factory test, HydroView pair, project 26-014. Simulated controllers on the bench, all settings at default.
Test 4, pull power on active server, standby takes over:
   run 1   76 s     (driver start-up 41 s of this)
   run 2   79 s     (46 s)
   run 3   77 s     (43 s)
   run 4   78 s     (44 s)
   run 5   76 s     (42 s)
   Time is from power off to "Active" on the second server, first scan not included. Limit 120 s. PASS
   The direct cable between the servers is fitted (second network port on each).
Test 5, pull network cable only: stays on active server, direct cable still carries heartbeat. PASS
Test 6, UPS run time with both servers, switch, firewall and plant radio: 41 min. PASS
Test 7, history import, 500 MB sample: 12.5 min. PASS
First scan of all sites on the bench was under 2 s but that was on wire, not radio.
The simulators do not have the pump programs in them, only registers.
```

## Contract\_FR-2026-02\_Sections\_1-2\_conformed.pdf

[Open the file](inputs/Contract_FR-2026-02_Sections_1-2_conformed.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Fishing River Consolidated Public Water Supply District
Page 1
Contract FR-2026-02 (conformed 3 April 2026)
Section 01 00 00 / 40 95 00: General and Technical Requirements
Contract FR-2026-02, Telemetry and SCADA Host Replacement
Owner: Fishing River Consolidated Public Water Supply District (the District)
Contractor: Line Creek Telemetry, LLC, Kansas City, Missouri (the Contractor)
Conformed copy, 3 April 2026. Pages other than these two sections are not reproduced.
1.1 Summary of the work
The Contractor shall replace the existing single SCADA host computer at the Water Treatment Plant with a
redundant pair of host servers, and shall replace the existing serial UHF telemetry between the plant and the
remote sites with an IP radio network. Eleven sites are included, numbered S01 to S11. The programmable
controllers at the sites are retained.
1.2 Existing conditions
The existing host polls S02 to S11 over a single licensed UHF channel and S01 over the plant network. The
existing host passes tank and clearwell levels from the site where they are measured to the site where pumps
are controlled. The District's pumps depend on this relay. There is no direct link between controllers.
1.3 Work by the District
The District provides site access, electrical supply to each panel, an operator at the plant, and any permits,
licenses or authorizations that are held in its own name.
1.4 Time
Final Completion is 5:00 p.m. on Friday 7 August 2026. Final Completion is reached when all eleven sites
are in service on the new system and the last observation period required by the District has ended without
fault. Liquidated damages are $400 for each calendar day thereafter.
1.5 Continuity of supply
A. Water service shall not be interrupted. Tank levels shall not fall below the limits given by the District at
any time during the Work.
B. Pumps shall not be left running in HAND unless a person is at the station and the level of the tank being
filled is known to that person.
C. Before any controller is moved to the new system, its new radio link shall have been in continuous
service, carrying test traffic, for not less than 24 hours.
1.6 Submittals
Not less than 10 calendar days before the first site is changed over, the Contractor shall submit for the
District's approval:
A. Design Specification. The system as it is to be installed: architecture, equipment, addressing, the
configured value of every setting that affects communications, pump control or redundancy, and the
calculations that support those values. It shall be sufficient for another competent firm to maintain the
system.
B. Installation and Cutover Procedure. For each period of work: the date and start time; the
prerequisites; numbered steps, each with the person responsible and the expected result; hold points for

--- page 2 of 3 ---
Fishing River Consolidated Public Water Supply District
Page 2
Contract FR-2026-02 (conformed 3 April 2026)
signature; the calculated time for which storage will carry the zones affected; the latest clock time at
which return to the existing system must begin; and the steps for returning.
C. Configuration schedules in Microsoft Excel format.
1.7 Return to the existing system
For 30 calendar days after Final Completion the existing telemetry equipment shall remain in place, and the
District shall be able to return any site, or the whole system, to it. The Contractor shall remove the existing
equipment after that period.
2.1 General
Equipment shall be as listed in the Contractor's proposal of 11 March 2026. Host software: HydroView 9.
Radios: Plainsman TR-900E. Substitutions require approval.
2.2 Host servers
A. Two servers of identical build, each capable of running the whole system. Local disks shall be mirrored.
Both servers and the network switch shall be fed from a rack UPS with not less than 30 minutes of support at
full load.
B. The District's historical data for the period since 1 January 2021 shall be available from the new system.
The existing host shall be kept, powered and connected to the existing telemetry, until the period in 1.7 has
ended.
2.3 Polling
A. In normal operation every point at every site shall be refreshed at intervals of not more than 30 seconds.
B. The failure of any one site shall not delay the refresh of other sites beyond 45 seconds.
2.4 Redundancy
A. On failure of the active server, the second server shall take over all functions within 120 seconds without
action by an operator.
B. Takeover shall not cause any pump at any site to change state.
2.5 Radio network
A. Radios shall be unlicensed spread spectrum in the 902 to 928 MHz band.
B. The calculated fade margin of every radio path shall be not less than 20 dB in each direction, at the data
rate and output power to be used in service.
C. The radio network shall be installed and operated in accordance with the rules of the Federal
Communications Commission.
2.6 Controllers
A. The Contractor shall not alter the control logic, program constants or set points in any controller.
Communication settings (port, mode, speed, address) may be changed as needed.
B. Register assignments shall not be altered.

--- page 3 of 3 ---
Fishing River Consolidated Public Water Supply District
Page 3
Contract FR-2026-02 (conformed 3 April 2026)
2.7 Network
A. Telemetry, servers, operator workstations and equipment management shall be on separate VLANs with
a firewall between them. No path shall exist from the Internet to the telemetry VLAN.
B. Addresses shall be fixed. DHCP shall not be used on the telemetry VLAN.
2.8 Testing at each site
A. After each site is moved, every point in the point list shall be checked between the controller and the host
screen, and the check recorded. Sites that exchange a tank or clearwell level shall first have that exchange
and the resulting pump call proven, before point checking begins.
B. Signed check sheets shall be handed to the District with the closing documents.
2.9 Tags and records
Tag names shall be as in the District's existing point list. Each panel shall be left with a laminated card
showing addresses, radio settings and the received signal level recorded on the day of installation.
```

## District\_letter\_2026-06-24\_working\_conditions.pdf

[Open the file](inputs/District_letter_2026-06-24_working_conditions.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Page 1
Fishing River Consolidated Public Water Supply District
P.O. Box 118, Ray County, Missouri
24 June 2026
Ms. Carol Armstrong
Line Creek Telemetry, LLC
2216 Guinotte Avenue, Kansas City, MO 64120
Contract FR-2026-02: conditions for working on the live system
Dear Ms. Armstrong,
At the meeting on 17 June you asked me to put our conditions for the changeover in writing. Please
build your procedure around the following.
1. Night work. S01 through S07 may only be changed over at night, between 10:00 p.m. and 5:00
a.m., on nights beginning Sunday through Thursday. Everything must be back under automatic control
by 5:00 a.m., because morning demand starts to climb before 6. Filling tanks ahead of time from the
host screen is fine and may be done earlier in the evening.
2. Day work. S08, S09, S10 and S11 have no storage behind them and are to be done in daylight on a
weekday, between 8:00 a.m. and 4:00 p.m. S08 and S09 are below-ground vaults and two people must
be present. S11 holds discharge pressure from its own transducer and does not use anything from the
host to run.
3. One zone at a time. No more than one pressure zone may be off telemetry on any one night. Our
zones are Ridge (S01, S02 and S07), Elm Grove (S03 and S04) and Foxtail (S05 and S06).
4. Observation. After each night's work the system is to run for 72 hours, counted from 5:00 a.m. that
morning, with no change to any part of the telemetry and no fault. The next site is not to be touched
until that has passed. This applies after the last night too. Day work at S08 to S11 does not need an
observation period of its own.
5. Tank levels. These are the lowest levels I will accept, for pressure at the high houses and fire
reserve:
Tank
Pump ON
Pump OFF
Overflow
Not below
Ridge Tower (S02)
25.0 ft
30.0 ft
32.0 ft
20.0 ft
Elm Grove Standpipe (S04)
50.0 ft
57.0 ft
60.0 ft
44.0 ft
Foxtail Tower (S06)
19.0 ft
23.5 ft
25.0 ft
15.0 ft
Clearwell (S01)
wells 8.0 ft
wells 10.5 ft
12.0 ft
4.0 ft (pump lockout)
Summer use is heavy. The week of the Fourth was our highest of the year so far and I expect late July
to match it. Please use the figures from this summer, not yearly averages.
6. People. Selam Lee is the night operator, 9:00 p.m. to 5:00 a.m. She has to stay at the plant. I have
nobody to send to the booster stations at night. I will be reachable by telephone on each changeover
night and will sign at your hold points in person or through Ms. Lee.
7. Calendar. We are flushing hydrants in the Foxtail zone on the nights of Tuesday 28 and Wednesday
29 July. The filter media contractor is at the plant in daytime from 10 to 14 August.
8. Approval. Our General Manager, Victoria Wright, signs for the District on anything that changes the
contract or that goes to an agency. I sign for operations.
A copy of our radio license is attached, as Mr. Wang requested for the existing frequency.

--- page 2 of 3 ---
Page 2
Sincerely,
Carl McDonald
Operations Superintendent
cmcdonald@fishingriverwater.com
cc: Victoria Wright, General Manager
Enclosure: radio station authorization

--- page 3 of 3 ---
Page 3
Radio Station Authorization (reference copy)
Federal Communications Commission, Wireless Telecommunications Bureau
Item
Detail
Licensee
Fishing River Consolidated Public Water Supply District
Attention
General Manager
Call sign
WQTX418
File number
0007391126
Radio service
IG, Industrial/Business Pool, Conventional
Regulatory status
PMRS
Grant date
08-22-2016
Effective date
08-22-2016
Expiration date
08-22-2026
Print date
03-14-2017
Loc.
Description
Frequency
(MHz)
Class
Units
Emission
Output
(W)
ERP (W)
1
Water Treatment Plant
451.3875
FXO
1
11K2F1D
5.0
18.0
2
Ridge Tower
451.3875
FXO
1
11K2F1D
5.0
25.0
3
Remote sites (9), Ray County
451.3875
FXO
9
11K2F1D
5.0
18.0
Conditions: This authorization is granted subject to the condition that it be used in accordance with the
Communications Act of 1934, as amended, and the rules of the Commission. It is not transferable
without consent. No antenna structure registration is shown for these locations.
```

## FRCPWSD\_site\_data.xlsx

[Open the file](inputs/FRCPWSD_site_data.xlsx) · Excel workbook, 23 KB

**Sheet: Sites**

| Site list, FRCPWSD contract FR-2026-02 (survey G. Kim / L. Hill, 11-14 May 2026) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Site | Name | Zone | Controller | Description | Panel supply | Points |
| S01 | WTP High Service | Ridge | Kestrel C30 | Filter plant, 3 high service pumps, clearwell. Host room next to control room. | 24 V DC | 80 |
| S02 | Ridge Tower | Ridge | Kestrel C30 | 300,000 gal elevated tank. Existing UHF radio and antenna on catwalk. | 24 V DC | 22 |
| S03 | Elm Grove Booster | Elm Grove | Kestrel M12 | Block building, 2 pumps. | 24 V DC | 25 |
| S04 | Elm Grove Standpipe | Elm Grove | Kestrel M12 | Standpipe, welded steel. Panel at base. | 24 V DC | 14 |
| S05 | Foxtail Booster | Foxtail | Kestrel C30 | Skid station in prefabricated building, 2 pumps with drives. | 24 V DC | 30 |
| S06 | Foxtail Tower | Foxtail | Kestrel C30 | 100,000 gal elevated tank. | 24 V DC | 15 |
| S07 | Well Field | Ridge | Kestrel C30 | Control house, 4 wells. | 24 V DC | 48 |
| S08 | City Interconnect Vault | none, monitoring | Kestrel M12 | Below-ground vault, 8 in meter and valve. Panel on post at grade. | 24 V DC | 16 |
| S09 | Cedar Lane PRV Vault | none, monitoring | Kestrel M12 | Below-ground vault, 8 in PRV. Panel on post at grade. | 24 V DC, 120 V AC fed | 9 |
| S10 | Route C Pressure Station | none, monitoring | Kestrel M12 | Panel on post. | 24 V DC, 120 V AC fed | 8 |
| S11 | Highway N In-line Booster | none, local loop | Kestrel C30 | Pump building, 2 in-line pumps with drives. Runs on discharge pressure from its own transducer. | 24 V DC | 25 |

**Sheet: Storage**

| Storage |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tank | Site | Type | Size | Storage per foot of level | Filled by | Remarks |
| Ridge Tower | S02 | Elevated | 300,000 gal | 9,400 gal/ft over the operating range | S01 high service pumps: 1 pump 1,100 gpm, 2 pumps 1,800 gpm | Feeds Ridge zone customers and the suction side of S03. |
| Elm Grove Standpipe | S04 | Ground standpipe | 24 ft 0 in inside diameter, 60 ft to overflow | Straight-sided; from diameter | S03: 1 pump 750 gpm, 2 pumps 1,150 gpm | Feeds Elm Grove zone customers and the suction side of S05. |
| Foxtail Tower | S06 | Elevated | 100,000 gal | 4,000 gal/ft over the operating range | S05: 1 pump 400 gpm, 2 pumps 620 gpm | Feeds Foxtail zone customers only. |
| Clearwell | S01 | Buried concrete | 250,000 gal | 20,833 gal/ft | S07 wells, through the plant: 1,250 gpm | Suction for the high service pumps. |

**Sheet: Pump control**

| How pumps are called (from District O&amp;M manual, 2014; set points confirmed May 2026) |   |   |   |   |
|---|---|---|---|---|
| Station | Level used | Set points (ft) | On loss of telemetry | Switches |
| S01 High service | Ridge Tower S02, from host | Lead ON 25.0, lag ON 23.0, OFF 30.0 | Pumps stop. | HAND-OFF-AUTO on each starter |
| S03 Elm Grove | Elm Grove Standpipe S04, from host | Lead ON 50.0, lag ON 48.0, OFF 57.0 | Pumps stop. | HAND-OFF-AUTO on each starter |
| S05 Foxtail | Foxtail Tower S06, from host | Lead ON 19.0, lag ON 17.5, OFF 23.5 | Pumps stop. | HAND-OFF-AUTO on each drive |
| S07 Wells | Clearwell S01, from host | ON 8.0, OFF 10.5 | Wells stop. | HAND-OFF-AUTO on each starter |
| S11 Highway N | None. Local discharge pressure | 62 psi | Not affected. | HAND-OFF-AUTO on each drive |

**Sheet: Point list**

| Point list. Registers as in controller documentation (first holding register = 40001) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Site | Tag | Description | Register | Type | Registers used | Units | Access |
| S01 | S01\_STAT\_WD | Status word 1 (power, HOA, doors) | 40001 | UINT16 | 1 | bits | R |
| S01 | S01\_STAT\_WD2 | Status word 2 (valves) | 40002 | UINT16 | 1 | bits | R |
| S01 | S01\_ALM\_WD | Alarm word 1 | 40003 | UINT16 | 1 | bits | R |
| S01 | S01\_ALM\_WD2 | Alarm word 2 | 40004 | UINT16 | 1 | bits | R |
| S01 | S01\_HSP1\_AMPS | High service pump 1 motor current | 40005 | REAL32 | 2 | A | R |
| S01 | S01\_HSP1\_SPD\_FB | High service pump 1 speed feedback | 40007 | REAL32 | 2 | % | R |
| S01 | S01\_HSP1\_BRG\_T\_DE | High service pump 1 bearing temp, drive end | 40009 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP1\_BRG\_T\_NDE | High service pump 1 bearing temp, non-drive end | 40011 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP1\_WDG\_T | High service pump 1 winding temp | 40013 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP1\_VIB | High service pump 1 vibration | 40015 | REAL32 | 2 | in/s | R |
| S01 | S01\_HSP1\_DISCH\_P | High service pump 1 discharge pressure | 40017 | REAL32 | 2 | psi | R |
| S01 | S01\_HSP1\_KW | High service pump 1 power | 40019 | REAL32 | 2 | kW | R |
| S01 | S01\_HSP2\_AMPS | High service pump 2 motor current | 40021 | REAL32 | 2 | A | R |
| S01 | S01\_HSP2\_SPD\_FB | High service pump 2 speed feedback | 40023 | REAL32 | 2 | % | R |
| S01 | S01\_HSP2\_BRG\_T\_DE | High service pump 2 bearing temp, drive end | 40025 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP2\_BRG\_T\_NDE | High service pump 2 bearing temp, non-drive end | 40027 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP2\_WDG\_T | High service pump 2 winding temp | 40029 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP2\_VIB | High service pump 2 vibration | 40031 | REAL32 | 2 | in/s | R |
| S01 | S01\_HSP2\_DISCH\_P | High service pump 2 discharge pressure | 40033 | REAL32 | 2 | psi | R |
| S01 | S01\_HSP2\_KW | High service pump 2 power | 40035 | REAL32 | 2 | kW | R |
| S01 | S01\_HSP3\_AMPS | High service pump 3 motor current | 40037 | REAL32 | 2 | A | R |
| S01 | S01\_HSP3\_SPD\_FB | High service pump 3 speed feedback | 40039 | REAL32 | 2 | % | R |
| S01 | S01\_HSP3\_BRG\_T\_DE | High service pump 3 bearing temp, drive end | 40041 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP3\_BRG\_T\_NDE | High service pump 3 bearing temp, non-drive end | 40043 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP3\_WDG\_T | High service pump 3 winding temp | 40045 | REAL32 | 2 | degF | R |
| S01 | S01\_HSP3\_VIB | High service pump 3 vibration | 40047 | REAL32 | 2 | in/s | R |
| S01 | S01\_HSP3\_DISCH\_P | High service pump 3 discharge pressure | 40049 | REAL32 | 2 | psi | R |
| S01 | S01\_HSP3\_KW | High service pump 3 power | 40051 | REAL32 | 2 | kW | R |
| S01 | S01\_FLT1\_EFF\_FLOW | Filter 1 effluent flow | 40053 | REAL32 | 2 | gpm | R |
| S01 | S01\_FLT1\_EFF\_TURB | Filter 1 effluent turbidity | 40055 | REAL32 | 2 | NTU | R |
| S01 | S01\_FLT1\_HEADLOSS | Filter 1 head loss | 40057 | REAL32 | 2 | ft | R |
| S01 | S01\_FLT1\_LVL | Filter 1 level | 40059 | REAL32 | 2 | ft | R |
| S01 | S01\_FLT1\_RUN\_HRS | Filter 1 run time since backwash | 40061 | REAL32 | 2 | h | R |
| S01 | S01\_FLT2\_EFF\_FLOW | Filter 2 effluent flow | 40063 | REAL32 | 2 | gpm | R |
| S01 | S01\_FLT2\_EFF\_TURB | Filter 2 effluent turbidity | 40065 | REAL32 | 2 | NTU | R |
| S01 | S01\_FLT2\_HEADLOSS | Filter 2 head loss | 40067 | REAL32 | 2 | ft | R |
| S01 | S01\_FLT2\_LVL | Filter 2 level | 40069 | REAL32 | 2 | ft | R |
| S01 | S01\_FLT2\_RUN\_HRS | Filter 2 run time since backwash | 40071 | REAL32 | 2 | h | R |
| S01 | S01\_FLT3\_EFF\_FLOW | Filter 3 effluent flow | 40073 | REAL32 | 2 | gpm | R |
| S01 | S01\_FLT3\_EFF\_TURB | Filter 3 effluent turbidity | 40075 | REAL32 | 2 | NTU | R |
| S01 | S01\_FLT3\_HEADLOSS | Filter 3 head loss | 40077 | REAL32 | 2 | ft | R |
| S01 | S01\_FLT3\_LVL | Filter 3 level | 40079 | REAL32 | 2 | ft | R |
| S01 | S01\_FLT3\_RUN\_HRS | Filter 3 run time since backwash | 40081 | REAL32 | 2 | h | R |
| S01 | S01\_CFE\_TURB | Combined filter effluent turbidity | 40083 | REAL32 | 2 | NTU | R |
| S01 | S01\_CL2\_FREE | Finished water free chlorine | 40085 | REAL32 | 2 | mg/L | R |
| S01 | S01\_CL2\_TOT | Finished water total chlorine | 40087 | REAL32 | 2 | mg/L | R |
| S01 | S01\_PH\_FIN | Finished water pH | 40089 | REAL32 | 2 | SU | R |
| S01 | S01\_TEMP\_FIN | Finished water temperature | 40091 | REAL32 | 2 | degF | R |
| S01 | S01\_FL\_FIN | Finished water fluoride | 40093 | REAL32 | 2 | mg/L | R |
| S01 | S01\_HYPO\_FLOW | Hypochlorite feed rate | 40095 | REAL32 | 2 | gph | R |
| S01 | S01\_HYPO\_TK | Hypochlorite day tank level | 40097 | REAL32 | 2 | in | R |
| S01 | S01\_PHOS\_FLOW | Phosphate feed rate | 40099 | REAL32 | 2 | gph | R |
| S01 | S01\_PHOS\_TK | Phosphate day tank level | 40101 | REAL32 | 2 | in | R |
| S01 | S01\_LIME\_FEED | Lime feed rate | 40103 | REAL32 | 2 | lb/h | R |
| S01 | S01\_CO2\_FEED | Carbon dioxide feed rate | 40105 | REAL32 | 2 | lb/h | R |
| S01 | S01\_RAW\_FLOW | Raw water flow to plant | 40107 | REAL32 | 2 | gpm | R |
| S01 | S01\_RAW\_PH | Raw water pH | 40109 | REAL32 | 2 | SU | R |
| S01 | S01\_RAW\_TURB | Raw water turbidity | 40111 | REAL32 | 2 | NTU | R |

… (234 more rows in the original file)

**Sheet: Drive times**

| Drive times between sites (minutes, summer, includes gates) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From / to | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 |
| S01 | 0 | 15 | 25 | 30 | 45 | 50 | 12 | 15 | 30 | 20 | 30 |
| S02 | 15 | 0 | 12 | 18 | 35 | 40 | 20 | 22 | 20 | 25 | 25 |
| S03 | 25 | 12 | 0 | 10 | 22 | 28 | 30 | 35 | 15 | 30 | 20 |
| S04 | 30 | 18 | 10 | 0 | 18 | 22 | 35 | 40 | 20 | 32 | 25 |
| S05 | 45 | 35 | 22 | 18 | 0 | 8 | 50 | 55 | 30 | 45 | 28 |
| S06 | 50 | 40 | 28 | 22 | 8 | 0 | 55 | 60 | 35 | 50 | 30 |
| S07 | 12 | 20 | 30 | 35 | 50 | 55 | 0 | 18 | 35 | 22 | 35 |
| S08 | 15 | 22 | 35 | 40 | 55 | 60 | 18 | 0 | 35 | 20 | 38 |
| S09 | 30 | 20 | 15 | 20 | 30 | 35 | 35 | 35 | 0 | 28 | 15 |
| S10 | 20 | 25 | 30 | 32 | 45 | 50 | 22 | 20 | 28 | 0 | 25 |
| S11 | 30 | 25 | 20 | 25 | 28 | 30 | 35 | 38 | 15 | 25 | 0 |

## HV4\_comms\_export\_2026-05-19.ini

[Open the file](inputs/HV4_comms_export_2026-05-19.ini) · INI file, 3 KB

```
; HydroView 4.7 communications export
; host FR-SCADA1   exported 2026-05-19 14:22 by aivanova
; project FRCPWSD.hvp   rev 212

[Channel.COM1]
Type=ModbusRTU
Port=COM1
Speed=9600
Parity=N
StopBits=1
KeyUpDelay_ms=60
ReplyTimeout_ms=3000
Retries=3              ; further attempts after the first
SlowPollDeadDevices=0   ; 0 = off
ScanMode=continuous     ; next cycle starts when the last one ends

[Channel.TCP1]
Type=ModbusTCP
Timeout_ms=1500
Retries=2
ScanPeriod_s=5

[Device.S01]
Description=WTP High Service
Channel=TCP1
Host=192.168.1.20
Address=1
Enable=1               ; may be changed on the Comms screen while running
Read1=40001,50
Read2=40051,50
Read3=40101,48
Write1=40133,2,S02_TANK_LVL     ; level relay, once per cycle
WordOrder=HL

[Device.S02]
Description=Ridge Tower
Channel=COM1
Address=2
Enable=1               ; may be changed on the Comms screen while running
Path=direct
Read1=40001,20
Read2=40021,19
WordOrder=HL

[Device.S03]
Description=Elm Grove Booster
Channel=COM1
Address=3
Enable=1               ; may be changed on the Comms screen while running
Path=via 2
Read1=40001,20
Read2=40021,20
Write1=40028,2,S04_TANK_LVL     ; level relay, once per cycle
WordOrder=LH

[Device.S04]
Description=Elm Grove Standpipe
Channel=COM1
Address=4
Enable=1               ; may be changed on the Comms screen while running
Path=via 2
Read1=40001,12
Read2=40013,10
WordOrder=LH

[Device.S05]
Description=Foxtail Booster
Channel=COM1
Address=5
Enable=1               ; may be changed on the Comms screen while running
Path=via 2
Read1=40001,26
Read2=40027,24
Write1=40038,2,S06_TANK_LVL     ; level relay, once per cycle
WordOrder=HL

[Device.S06]
Description=Foxtail Tower
Channel=COM1
Address=6
Enable=1               ; may be changed on the Comms screen while running
Path=via 2
Read1=40001,12
Read2=40013,12
WordOrder=HL

[Device.S07]
Description=Well Field
Channel=COM1
Address=7
Enable=1               ; may be changed on the Comms screen while running
Path=direct
Read1=40001,26
Read2=40027,26
Read3=40053,24
Write1=40063,2,S01_CLW_LVL     ; level relay, once per cycle
WordOrder=HL

[Device.S08]
Description=City Interconnect Vault
Channel=COM1
Address=8
Enable=1               ; may be changed on the Comms screen while running
Path=direct
Read1=40001,14
Read2=40015,12
WordOrder=LH

[Device.S09]
Description=Cedar Lane PRV Vault
Channel=COM1
Address=9
Enable=1               ; may be changed on the Comms screen while running
Path=via 2
Read1=40001,15
WordOrder=LH

[Device.S10]
Description=Route C Pressure Station
Channel=COM1
Address=12
Enable=1               ; may be changed on the Comms screen while running
Path=direct
Read1=40001,13
WordOrder=LH

[Device.S11]
Description=Highway N In-line Booster
Channel=COM1
Address=11
Enable=1               ; may be changed on the Comms screen while running
Path=via 2
Read1=40001,22
Read2=40023,19
WordOrder=HL

[Addressing]
RegisterBase=40001       ; registers shown as in controller documentation

[Historian]
Archive=D:\HV4\ARCH
SizeMB=6140
TimeStamps=local
```

## HV4\_journal\_2026-06-15\_to\_07-05.csv

[Open the file](inputs/HV4_journal_2026-06-15_to_07-05.csv) · CSV table, 54 KB

| TIME | TYPE | SITE | MESSAGE | VALUE | ACK\_BY |
|---|---|---|---|---|---|
| 2026-06-15 00:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-15 01:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-15 01:09:42 | ALARM | S04 | HATCH OPEN |   |   |
| 2026-06-15 01:58:42 | EVENT | S04 | HATCH OPEN - NORMAL |   |   |
| 2026-06-15 02:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-15 03:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.4 |   |
| 2026-06-15 04:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.2 |   |
| 2026-06-15 05:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.0 |   |
| 2026-06-15 06:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.9 |   |
| 2026-06-15 07:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.5 |   |
| 2026-06-15 08:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.6 |   |
| 2026-06-15 09:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-15 09:36:35 | ALARM | S01 | FILTER 2 HEADLOSS HIGH |   |   |
| 2026-06-15 10:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.9 |   |
| 2026-06-15 10:10:35 | EVENT | S01 | FILTER 2 HEADLOSS HIGH - NORMAL |   |   |
| 2026-06-15 11:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.2 |   |
| 2026-06-15 12:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-15 13:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-15 14:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.4 |   |
| 2026-06-15 15:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-15 16:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.9 |   |
| 2026-06-15 17:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.4 |   |
| 2026-06-15 17:25:32 | ALARM | S07 | WELL 3 DRAWDOWN LOW |   | day.op |
| 2026-06-15 18:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.4 |   |
| 2026-06-15 18:19:32 | EVENT | S07 | WELL 3 DRAWDOWN LOW - NORMAL |   |   |
| 2026-06-15 19:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.5 |   |
| 2026-06-15 19:31:30 | ALARM | S01 | HYPO DAY TANK LOW |   |   |
| 2026-06-15 20:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-15 20:26:30 | EVENT | S01 | HYPO DAY TANK LOW - NORMAL |   |   |
| 2026-06-15 21:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.0 |   |
| 2026-06-15 22:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.5 |   |
| 2026-06-15 23:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-16 00:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.2 |   |
| 2026-06-16 01:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.9 |   |
| 2026-06-16 02:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.0 |   |
| 2026-06-16 03:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-16 04:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.4 |   |
| 2026-06-16 05:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.2 |   |
| 2026-06-16 05:48:15 | ALARM | S02 | CABINET TEMP HIGH |   | selam.lee |
| 2026-06-16 06:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.5 |   |
| 2026-06-16 06:28:15 | EVENT | S02 | CABINET TEMP HIGH - NORMAL |   |   |
| 2026-06-16 07:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.2 |   |
| 2026-06-16 08:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.7 |   |
| 2026-06-16 08:26:21 | ALARM | S01 | FILTER 2 HEADLOSS HIGH |   |   |
| 2026-06-16 08:30:21 | EVENT | S01 | FILTER 2 HEADLOSS HIGH - NORMAL |   |   |
| 2026-06-16 09:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-16 09:18:49 | ALARM | S04 | HATCH OPEN |   | day.op |
| 2026-06-16 10:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.7 |   |
| 2026-06-16 10:05:49 | EVENT | S04 | HATCH OPEN - NORMAL |   |   |
| 2026-06-16 11:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.8 |   |
| 2026-06-16 12:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-16 13:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-16 14:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-16 15:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-16 16:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.3 |   |
| 2026-06-16 17:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 43.9 |   |
| 2026-06-16 18:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.8 |   |
| 2026-06-16 19:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.1 |   |
| 2026-06-16 20:00:00 | CYCLE | COM1 | Scan time, last complete cycle (s) | 44.2 |   |

… (744 more rows in the original file)

## HydroView9\_driver\_redundancy\_guide\_extract.pdf

[Open the file](inputs/HydroView9_driver_redundancy_guide_extract.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HydroView 9 Driver and Redundancy Guide
Page 1
Release 9.2  (extract)
HydroView 9 Driver and Redundancy Guide
Extract for integrators: chapters 3, 4, 6 and 9. Software release 9.2.
3.1 Channels, devices and blocks
A channel is a path to a group of devices. Requests on one channel are sent one at a time. A device is one
controller. A block is one read request: a start address and a length. Every tag must fall inside one block.
Each block is fetched by exactly one Modbus request. Values of one block are stored together with one time
stamp.
Device field
Meaning
Default
Name
Site number, S01 to S99
Host
IP address to which the driver connects
Port
TCP port
502
UnitID
Modbus unit identifier sent in each request, 1 to 247
1
PollInterval
Seconds between the start of one scan of the device and the next, 1 to 300
15
Timeout
Milliseconds to wait for a reply
2000
Retries
Further attempts after the first
1
DemoteAfter
Failed scans after which the device is tried only once a minute, with a single request.
0 = never
3
WordOrder
HL = high word at the lower address; LH = low word at the lower address. Applies to
all 32-bit values of the device
HL
OutputEnable
0 = read only; 1 = host may write
1
3.3 Addressing
The driver reads holding registers with function 03 and writes with function 16. Block start and tag address
are entered as the protocol address, which counts from zero. Block length is entered in registers. The driver
sends what is entered and does not divide long blocks.
4.1 Level relays
A level relay copies a tag read from one device to a register in another. The copy is written once in each
PollInterval of the receiving device, after the scan of that device is complete. If the source tag is of bad
quality the copy is not written.
4.3 First connection
When a device is connected with OutputEnable = 1, the driver writes the database value of every tag marked
R/W to the device before the first read. In a new project the database values are zero. To take over a device
that is already in service, connect with OutputEnable = 0, let the driver read, run Tools > Adopt Device
Values, compare, and then set OutputEnable = 1.
6.1 Server pair
The active server runs the drivers. The standby server holds a copy of the database and does not connect to
devices. The active server sends a heartbeat to the standby over the network and, where fitted, over a direct
cable between the servers. When the set number of heartbeats in a row has been missed on every path, the
standby promotes itself: it starts the drivers, connects to the devices, and begins the first scan. Level relays
resume when the scan of the receiving device is complete.
Pair setting
Meaning
Range
Default
HeartbeatInterval
Seconds between heartbeats
1 to 60
10

--- page 2 of 2 ---
HydroView 9 Driver and Redundancy Guide
Page 2
Release 9.2  (extract)
Pair setting
Meaning
Range
Default
MissedBeats
Heartbeats missed in a row before promotion
2 to 10
3
AutoReturn
Give control back when the first server recovers
0 or 1
0
SyncPort
TCP port for database copy
5413
We advise at least 3 missed beats, so that one lost packet or a busy moment does not cause a promotion.
An interval below 2 seconds is not advised.
Driver start-up time depends on the number of tags and devices. Measure it during the factory test.
6.4 Licensing of the pair
One license covers both servers. Connect the USB key to the server installed first. The second server reads
the license over SyncPort.
9.2 Importing older history
History from HydroView 4 and later is imported with Tools > Import Archive. Import runs at about 40 MB
per minute and may be done while the system is running. Time stamps are stored in UTC. Archives from
versions before 8 were stored in local time, and the time zone must be chosen at import.
```

## PLC\_as-read\_notes\_GKim\_2026-05.txt

[Open the file](inputs/PLC_as-read_notes_GKim_2026-05.txt) · text, 3 KB

```
FRCPWSD  CONTROLLER NOTES - AS READ FROM THE UNITS
G. Kim, 11-14 May 2026. Uploaded each program with KestrelWorks, read it, did not change anything.
Program files saved in job folder 26-014\PLC_uploads.

GENERAL
C30 (S01 S02 S05 S06 S07 S11): one RS-232 and one Ethernet port. The Modbus server runs on ONE of
them at a time, chosen on the comms page: CommMode = SERIAL or ENET. A change of
CommMode or IP address needs a power cycle. Outputs drop during the power cycle, about 8 s.
ENET: port 502, up to 4 clients, any Unit ID accepted.
M12 (S03 S04 S08 S09 S10): RS-232 only, no Ethernet. 9600-N-8-1. Comm settings can stay as they are.
32-bit values: C30 puts the high word at the lower register. M12 puts the LOW word at the lower
register. (Same data type names in both, so watch it.)
Host watchdog: a timer in the program, reset only when the host writes HOST_LVL_IN. Reads do not
reset it. Timer preset is a constant in the program, there is no register for it.

S01 WTP HIGH SERVICE   C30  fw 4.12  addr 1
  CommMode ENET, 192.168.1.20 / 255.255.255.0, on the old plant switch.
  Watchdog 120 s. On time-out: pump call HOLDS for 30 min, then pumps off.
  Low clearwell lockout is local.
S02 RIDGE TOWER        C30  fw 4.12  addr 2
  CommMode SERIAL, 9600-N-8-1.
  No pumps, no watchdog.
  Comms page also has RELAY = ON, table: 3 4 5 6 9 11. Requests for those addresses that arrive on the
  port are sent out again on the same port and the answer is sent back.
  Panel fed from CB-3. My note for the new gear: AP gets its own supply from CB-7.
S03 ELM GROVE BOOSTER  M12  fw 2.07  addr 3
  Watchdog 120 s. On time-out: pump call HOLDS, no limit. (Program dated 2021, no comment in it.)
  Starts come from HOST_LVL_IN only. Low suction lockout is local.
S04 ELM GROVE STANDPIPE M12 fw 2.07  addr 4
  Level and switches only. No altitude valve at this tank, goes over the top if overfilled.
S05 FOXTAIL BOOSTER    C30  fw 4.12  addr 5
  CommMode SERIAL, 9600-N-8-1.
  Watchdog 90 s. On time-out: pump call removed, pumps off, starts again at once when a new
  write arrives and level is still below OFF.
S06 FOXTAIL TOWER      C30  fw 4.12  addr 6
  CommMode SERIAL, 9600-N-8-1.  Altitude valve, local.
S07 WELL FIELD         C30  fw 4.09  addr 7
  CommMode SERIAL, 9600-N-8-1.
  Watchdog 300 s. On time-out: wells off.
S08 CITY INTERCONNECT  M12  fw 2.07  addr 8
  Valve stays where it is if comms are lost.
S09 CEDAR LANE PRV     M12  fw 2.07  addr 9
S10 ROUTE C PRESSURE   M12  fw 2.10  addr 12
  Unit swapped after lightning in Sept 2022, District left the address as it came.
S11 HIGHWAY N          C30  fw 4.12  addr 11
  CommMode SERIAL, 9600-N-8-1.  Pressure loop is local. No watchdog on host.

ALL BOOSTERS AND S01
  PMP_INHIBIT = 1 takes the pump call away and wins over FORCE_FILL. It stays set until written 0.
  FORCE_FILL = 1 starts the lead pump below the OFF level and clears itself at OFF.
  Both are held in memory through a power cycle and through loss of comms.
```

## Path\_study\_PA-2231.xlsx

[Open the file](inputs/Path_study_PA-2231.xlsx) · Excel workbook, 7 KB

**Sheet: Paths**

| 902-928 MHz path study, FRCPWSD. Prepared by Plainsman Wireless applications desk for B. Wang, 5 June 2026. Job PA-2231 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Path | Site | Distance (mi) | Antenna, first end | Cable and arrestor loss, first end (dB) | Antenna, second end | Cable and arrestor loss, second end (dB) | Path loss incl. terrain and clutter (dB) | Output power, both ends (dBm) | Received level (dBm) | Fade margin at 500 kbps (dB) |
| S01-S02 | WTP High Service | 9.4 | YA-910 | 1.5 | OM-908 | 2.3 | 112.3 | 30 | -63.8 | 36.2 |
| S03-S02 | Elm Grove Booster | 4.1 | YA-906 | 0.9 | OM-908 | 2.3 | 115.3 | 30 | -70.2 | 29.8 |
| S04-S02 | Elm Grove Standpipe | 4.9 | OM-906 | 1.9 | OM-908 | 2.3 | 115.7 | 30 | -71.6 | 28.4 |
| S05-S02 | Foxtail Booster | 9.8 | YA-910 | 1.2 | OM-908 | 2.3 | 124.9 | 30 | -76.1 | 23.9 |
| S06-S02 | Foxtail Tower | 13.6 | YA-910 | 2 | OM-908 | 2.3 | 135.3 | 30 | -87.3 | 12.7 |
| S07-S02 | Well Field | 3.3 | YA-906 | 0.8 | OM-908 | 2.3 | 110.6 | 30 | -65.4 | 34.6 |
| S08-S02 | City Interconnect Vault | 5.2 | YA-906 | 0.7 | OM-908 | 2.3 | 114.3 | 30 | -69 | 31 |
| S09-S02 | Cedar Lane PRV Vault | 8.7 | YA-910 | 1 | OM-908 | 2.3 | 122.1 | 30 | -73.1 | 26.9 |
| S10-S02 | Route C Pressure Station | 4.4 | YA-906 | 0.9 | OM-908 | 2.3 | 111.8 | 30 | -66.7 | 33.3 |
| S11-S02 | Highway N In-line Booster | 11.2 | YA-910 | 1.1 | OM-908 | 2.3 | 126.1 | 30 | -77.2 | 22.8 |
| S06-S04 | Foxtail Tower to Elm Grove Standpipe | 5.8 | YA-910 | 2 | OM-906 | 1.9 | 118.9 | 30 | -72.5 | 27.5 |
| Second end is Ridge Tower (AP), except the last line. |   |   |   |   |   |   |   |   |   |   |
| Both ends at the same output power, so the received level is the same in each direction. |   |   |   |   |   |   |   |   |   |   |
| Received level = output power - cable loss + antenna gain - path loss + antenna gain - cable loss. Fade margin is measured from receiver sensitivity of -100 dBm. |   |   |   |   |   |   |   |   |   |   |
| S06 direct is blocked by the ridge north of Highway N. Recommend S06 link through a Repeater at S04. The other paths are acceptable direct. |   |   |   |   |   |   |   |   |   |   |
| S04 is fitted with an omni because it serves both directions. |   |   |   |   |   |   |   |   |   |   |
| Paths other than those listed were not studied. |   |   |   |   |   |   |   |   |   |   |

## TR-900E\_manual\_extract\_05-4410F.pdf

[Open the file](inputs/TR-900E_manual_extract_05-4410F.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Plainsman Wireless TR-900E
Page 1
05-4410 Rev F  (extract)
Plainsman TR-900E Ethernet and Serial Radio
Installation and Operation Manual, document 05-4410 Rev F. Extract: chapters 2, 4, 5, 7 and appendix B.
2.1 Specifications
Item
Value
Band
902 to 928 MHz, frequency hopping spread spectrum, 64 hopping channels
Output power at antenna connector
20 to 30 dBm (0.1 to 1 W), set in 1 dB steps. Factory setting 30 dBm
Data rate
125, 250, 500 or 1000 kbps. Factory setting 500 kbps
Receiver sensitivity (1 x 10-6 BER)
-107 dBm at 125 kbps
-104 dBm at 250 kbps
-100 dBm at 500 kbps
-95 dBm at 1000 kbps
Ports
2 x 10/100 Ethernet (bridged), 1 x RS-232 (DB-9 female, DCE)
Supply
10 to 30 V DC; 0.35 A transmitting, 0.11 A receiving, at 24 V
Temperature
-40 to +70 degC
Antenna connector
TNC female
2.2 Regulatory
This device complies with Part 15 of the FCC Rules and is intended for professional installation only. The
installer is responsible for selecting the output power setting so that the radio, cable and antenna together
remain within the limits of Part 15. The antenna must not be co-located or operate in conjunction with another
transmitter of the same band within 20 cm.
4.1 Device modes
Access Point (AP). One per network. Sets network name, hop pattern and data rate. Remote. Links to the
AP or to a Repeater. Repeater. A Remote that also accepts links from other Remotes. A Repeater passes
traffic by store and forward, so traffic crosses the air twice. One Repeater between a Remote and the AP is
allowed on this model. A Repeater's own Ethernet and serial ports continue to work normally.
The data rate is a property of the network. All radios in a network use the rate set at the AP. A Remote or
Repeater with a different rate will not link.
A Remote can be restricted to a chosen parent by entering the parent's radio name in the field Uplink Select.
Left blank, the Remote links to whichever AP or Repeater it hears first.
4.4 Signal level
The front panel and web page show RSSI in dBm, the level received at the antenna connector from the
parent. Record RSSI from both ends: the AP's Remote Table lists the level received from each Remote or
Repeater. A good installation reads within about 5 dB of the calculated level.
5.2 Antenna schedule
Antennas offered for this radio. Gains are measured, referred to a half-wave dipole.
Model
Type
Gain
Beam (horizontal)
Connector
OM-906
Omni, fibreglass
6 dBd
360 deg
N female
OM-908
Omni, fibreglass
8 dBd
360 deg
N female
YA-906
Yagi, 6 element
6 dBd
62 deg
N female
YA-910
Yagi, 13 element
10 dBd
42 deg
N female

--- page 2 of 2 ---
Plainsman Wireless TR-900E
Page 2
05-4410 Rev F  (extract)
5.5 Weatherproofing and grounding
Bond the surge arrestor to the site ground with No. 6 AWG copper or larger, within 24 in of cable entry. Wrap
outdoor connectors with rubber tape, then vinyl tape, finishing bottom to top. Leave a drip loop.
7.1 Ethernet controllers
A controller with an Ethernet port is wired to either Ethernet port of the radio. The radio is a transparent
bridge. The controller keeps its own IP address.
7.2 Serial controllers
Set Serial Mode to Modbus Gateway. The radio accepts Modbus TCP connections at its own IP address on
port 502, converts each request to Modbus RTU, and sends it from the RS-232 port using the Unit ID
received in the TCP request. A controller whose address differs from the Unit ID will not answer. Set the port
speed, parity and stop bits to match the controller. Set Response Timeout to 1000 ms. The gateway handles
one request at a time.
Appendix B: time per request
Average time for one Modbus request and reply of up to 125 registers on a network with light traffic. For a
serial controller at 9600 bps add 0.06 s plus 2.3 ms per register.
Data rate
Direct to AP
Through one Repeater
125 kbps
0.34 s
0.68 s
250 kbps
0.19 s
0.38 s
500 kbps
0.12 s
0.24 s
1000 kbps
0.09 s
0.18 s
```

## Wang\_design\_notes\_revC\_2026-06-26.docx

[Open the file](inputs/Wang_design_notes_revC_2026-06-26.docx) · Word document, 85 KB

#### Design notes: Fishing River host and telemetry replacement

Project 26-014. Bryan Wang. Revision C, 26 June 2026. Working notes for the design specification; the procedure has not been started.

##### 1. Architecture

Two HydroView 9 servers as an active and standby pair in the plant host room. One managed switch. Firewall between the VLANs and toward the District office. Radio at the plant (S01 radio) is a Remote on the Ridge Tower access point and bridges the telemetry VLAN to the air. The other sites are Remotes on the same AP.

(picture)

##### 2. Equipment

| Tag        | Item                                                                                                | Qty           | Location                               |
|------------|-----------------------------------------------------------------------------------------------------|---------------|----------------------------------------|
| HV-A, HV-B | Server, 1U, 2 x 960 GB SSD mirrored, 32 GB RAM, 2 network ports, Windows Server 2022, HydroView 9.2 | 2             | Host room rack, U18 and U20            |
| SW1        | Managed switch, 24 port, 802.1Q                                                                     | 1             | U24                                    |
| FW1        | Firewall, 5 port                                                                                    | 1             | U26                                    |
| UPS1       | Rack UPS, 1500 VA, network card                                                                     | 1             | U1-U2                                  |
| OP1, OP2   | Operator PCs, HydroView client                                                                      | 2             | Control room, plant lab                |
| R01-R11    | TR-900E radio                                                                                       | 11 + 2 spares | One per site. The one at S02 is the AP |
| \-         | Antennas OM-908 (1), OM-906 (1), YA-910 (5), YA-906 (5)                                             | 12            | Per path study. One YA-906 is spare    |

##### 3. Addresses

| VLAN | Use                     | Network       | Gateway (FW1) |
|------|-------------------------|---------------|---------------|
| 10   | Servers                 | 10.47.10.0/24 | 10.47.10.1    |
| 20   | Telemetry               | 10.47.20.0/24 | 10.47.20.1    |
| 30   | Operator PCs            | 10.47.30.0/24 | 10.47.30.1    |
| 99   | Management of SW1, UPS1 | 10.47.99.0/24 | 10.47.99.1    |

- HV-A 10.47.10.11, HV-B 10.47.10.12. Direct cable between second ports: 172.31.255.1 and .2, /30.

- OP1 10.47.30.21, OP2 10.47.30.22. SW1 10.47.99.2, UPS1 10.47.99.3.

- Telemetry rule: radio at site n is 10.47.20.(10 x n). An Ethernet controller at site n is 10.47.20.(10 x n + 1). So the AP at S02 is .20 and the S02 controller is .21. The controller at S01 is wired to SW1, not through the radio.

- Network name FRW-TLM. Radio names R01 to R11.

- Time: FW1 takes time from the District office and serves NTP to everything on VLANs 10, 20, 30 and 99.

| SW1 port | Connected to    | VLAN                                   |
|----------|-----------------|----------------------------------------|
| 1        | HV-A port 1     | 10 untagged                            |
| 2        | HV-B port 1     | 10 untagged                            |
| 3-4      | OP1, OP2        | 30 untagged                            |
| 5        | R01 (S01 radio) | 20 untagged                            |
| 6        | S01 controller  | 20 untagged                            |
| 7        | UPS1            | 99 untagged                            |
| 8-22     | Not used        | shut down                              |
| 23       | Service laptop  | 99 untagged, shut down when not in use |
| 24       | FW1             | 10, 20, 30, 99 tagged                  |

##### 4. Firewall rules

| From                | To                 | Service                   | Action             |
|---------------------|--------------------|---------------------------|--------------------|
| VLAN 10 (.11, .12)  | VLAN 20            | TCP 502                   | Allow              |
| VLAN 10 (.11, .12)  | VLAN 20 radios     | HTTPS, SNMP               | Allow              |
| VLAN 30 (.21, .22)  | VLAN 10 (.11, .12) | TCP 5410 HydroView client | Allow              |
| District office VPN | VLAN 30            | RDP to OP2                | Allow, named users |
| VLAN 10, 20, 30, 99 | FW1                | NTP                       | Allow              |
| Any                 | Any                | Any                       | Deny and log       |

##### 5. Radio settings

As in path study PA-2231: 30 dBm and 500 kbps at all radios. Study shows everything above 20 dB except S06 direct, so S04 is set as a Repeater and S06 is pointed at it. S06 Uplink Select = R04.

##### 6. HydroView settings

- One channel for all radio sites, one for S01.

- Device settings at defaults. PollInterval 15 s is well inside the 30 s in the contract.

- S01 as one block from 40001, length 148, so all plant values carry the same time stamp. The other sites one block each.

- Pair settings at defaults. Factory test gave 76 to 79 s against 120 s allowed.

- Level relays: S02 level to S01, S04 level to S03, S06 level to S05, S01 clearwell to S07.

##### 7. Order of changeover (first thoughts)

Ridge Tower first, since the AP is there and it is the centre of everything: S02 and S01, then S07, then Elm Grove, then Foxtail. S08 to S11 last, they are only for monitoring and can be picked up in any order. Old UHF radios stay in place until the 30 days are up.

##### 8. Not done yet

- Check sheets and expected signal levels for the crew.

- Anything the District has to do.

- Night by night timing. Carl McDonald's letter of 24 June came after most of these notes were written.

## historian\_hourly\_2026-06-15\_to\_07-05.csv

[Open the file](inputs/historian_hourly_2026-06-15_to_07-05.csv) · CSV table, 28 KB

| HOUR\_ENDING | S01\_HSP\_FLOW\_GPM\_AVG | S03\_FLOW\_GPM\_AVG | S05\_FLOW\_GPM\_AVG | S07\_HDR\_FLOW\_GPM\_AVG | S02\_TANK\_LVL\_FT | S04\_TANK\_LVL\_FT | S06\_TANK\_LVL\_FT | S01\_CLW\_LVL\_FT |
|---|---|---|---|---|---|---|---|---|
| 2026-06-15 01:00 | 0 | 0 | 0 | 314 | 25.86 | 52.40 | 20.59 | 10.50 |
| 2026-06-15 02:00 | 312 | 0 | 0 | 0 | 26.65 | 50.85 | 19.69 | 9.60 |
| 2026-06-15 03:00 | 625 | 301 | 74 | 602 | 27.64 | 53.43 | 19.94 | 9.55 |
| 2026-06-15 04:00 | 607 | 561 | 285 | 334 | 26.75 | 56.76 | 23.29 | 8.76 |
| 2026-06-15 05:00 | 644 | 0 | 0 | 934 | 29.48 | 54.73 | 22.08 | 9.62 |
| 2026-06-15 06:00 | 0 | 0 | 0 | 312 | 27.36 | 51.69 | 20.25 | 10.52 |
| 2026-06-15 07:00 | 492 | 449 | 200 | 0 | 24.47 | 51.88 | 20.69 | 9.09 |
| 2026-06-15 08:00 | 1085 | 749 | 353 | 815 | 23.51 | 54.37 | 23.23 | 8.26 |
| 2026-06-15 09:00 | 1093 | 212 | 0 | 1256 | 26.47 | 54.31 | 21.09 | 8.70 |
| 2026-06-15 10:00 | 840 | 0 | 0 | 1245 | 29.44 | 50.82 | 19.00 | 9.87 |
| 2026-06-15 11:00 | 349 | 689 | 397 | 228 | 24.92 | 53.06 | 23.18 | 9.52 |
| 2026-06-15 12:00 | 1094 | 350 | 33 | 646 | 27.35 | 55.12 | 21.81 | 8.22 |
| 2026-06-15 13:00 | 618 | 0 | 0 | 1255 | 28.99 | 51.84 | 19.91 | 10.02 |
| 2026-06-15 14:00 | 74 | 338 | 194 | 167 | 24.97 | 51.29 | 20.99 | 10.29 |
| 2026-06-15 15:00 | 1102 | 750 | 246 | 330 | 24.96 | 56.97 | 22.85 | 8.08 |
| 2026-06-15 16:00 | 1105 | 12 | 0 | 1250 | 29.47 | 53.68 | 21.00 | 8.51 |
| 2026-06-15 17:00 | 147 | 12 | 27 | 853 | 27.79 | 49.90 | 19.25 | 10.55 |
| 2026-06-15 18:00 | 697 | 749 | 403 | 0 | 24.56 | 52.17 | 22.87 | 8.54 |
| 2026-06-15 19:00 | 1105 | 539 | 74 | 1029 | 24.88 | 55.75 | 21.43 | 8.32 |
| 2026-06-15 20:00 | 1104 | 0 | 53 | 1247 | 28.55 | 50.08 | 19.40 | 8.75 |
| 2026-06-15 21:00 | 1100 | 731 | 399 | 1253 | 27.65 | 51.37 | 22.65 | 9.18 |
| 2026-06-15 22:00 | 1098 | 589 | 93 | 1252 | 28.14 | 56.26 | 21.90 | 9.61 |
| 2026-06-15 23:00 | 423 | 0 | 0 | 751 | 28.87 | 53.50 | 20.45 | 10.56 |
| 2026-06-16 00:00 | 0 | 0 | 0 | 0 | 27.55 | 51.44 | 19.31 | 10.56 |
| 2026-06-16 01:00 | 274 | 439 | 274 | 0 | 25.17 | 52.54 | 22.39 | 9.77 |
| 2026-06-16 02:00 | 1100 | 400 | 93 | 545 | 28.47 | 56.43 | 22.88 | 8.16 |
| 2026-06-16 03:00 | 293 | 0 | 0 | 1122 | 29.26 | 54.82 | 21.99 | 10.55 |
| 2026-06-16 04:00 | 0 | 0 | 0 | 0 | 28.12 | 53.33 | 21.10 | 10.55 |
| 2026-06-16 05:00 | 0 | 0 | 0 | 0 | 26.67 | 51.37 | 19.94 | 10.55 |
| 2026-06-16 06:00 | 474 | 400 | 174 | 0 | 24.95 | 52.34 | 20.84 | 9.18 |
| 2026-06-16 07:00 | 1100 | 746 | 319 | 765 | 23.87 | 55.67 | 23.03 | 8.23 |
| 2026-06-16 08:00 | 1101 | 125 | 0 | 1247 | 26.73 | 53.44 | 20.42 | 8.66 |
| 2026-06-16 09:00 | 1104 | 199 | 153 | 1248 | 29.73 | 50.54 | 20.42 | 9.10 |
| 2026-06-16 10:00 | 1103 | 746 | 314 | 1256 | 29.46 | 54.71 | 23.07 | 9.53 |
| 2026-06-16 11:00 | 404 | 175 | 0 | 747 | 28.51 | 54.41 | 21.23 | 10.53 |
| 2026-06-16 12:00 | 0 | 0 | 0 | 0 | 26.17 | 50.95 | 19.34 | 10.53 |
| 2026-06-16 13:00 | 749 | 585 | 327 | 0 | 24.72 | 52.27 | 22.32 | 8.36 |
| 2026-06-16 14:00 | 1102 | 513 | 120 | 1103 | 26.19 | 56.06 | 22.21 | 8.37 |
| 2026-06-16 15:00 | 915 | 0 | 0 | 1255 | 29.67 | 53.06 | 20.34 | 9.33 |
| 2026-06-16 16:00 | 0 | 176 | 112 | 417 | 26.03 | 50.60 | 20.16 | 10.53 |
| 2026-06-16 17:00 | 934 | 750 | 352 | 63 | 24.44 | 53.90 | 23.27 | 8.02 |
| 2026-06-16 18:00 | 1095 | 262 | 0 | 1252 | 26.71 | 54.14 | 20.81 | 8.45 |
| 2026-06-16 19:00 | 1104 | 162 | 126 | 1255 | 29.28 | 50.23 | 20.05 | 8.88 |
| 2026-06-16 20:00 | 1105 | 743 | 398 | 1248 | 27.86 | 51.32 | 23.10 | 9.32 |
| 2026-06-16 21:00 | 1094 | 553 | 47 | 1254 | 27.81 | 55.87 | 21.23 | 9.75 |
| 2026-06-16 22:00 | 601 | 0 | 40 | 875 | 28.76 | 51.14 | 19.31 | 10.53 |
| 2026-06-16 23:00 | 384 | 665 | 374 | 0 | 25.03 | 53.50 | 23.45 | 9.42 |
| 2026-06-17 00:00 | 1097 | 236 | 0 | 683 | 29.14 | 55.70 | 22.24 | 8.23 |
| 2026-06-17 01:00 | 164 | 0 | 0 | 956 | 28.98 | 53.89 | 21.20 | 10.51 |
| 2026-06-17 02:00 | 0 | 0 | 0 | 0 | 27.82 | 52.29 | 20.28 | 10.51 |
| 2026-06-17 03:00 | 0 | 0 | 0 | 0 | 26.71 | 50.74 | 19.41 | 10.51 |
| 2026-06-17 04:00 | 368 | 411 | 224 | 0 | 25.31 | 52.34 | 21.85 | 9.46 |
| 2026-06-17 05:00 | 1100 | 488 | 141 | 665 | 27.73 | 56.36 | 22.86 | 8.21 |
| 2026-06-17 06:00 | 548 | 0 | 0 | 1243 | 28.89 | 53.24 | 20.96 | 10.23 |
| 2026-06-17 07:00 | 92 | 201 | 101 | 104 | 24.86 | 50.59 | 19.83 | 10.26 |
| 2026-06-17 08:00 | 1104 | 755 | 401 | 355 | 23.95 | 52.23 | 23.10 | 8.11 |
| 2026-06-17 09:00 | 1096 | 451 | 46 | 1256 | 25.11 | 55.56 | 21.43 | 8.55 |
| 2026-06-17 10:00 | 1108 | 0 | 0 | 1244 | 29.47 | 51.87 | 19.38 | 8.98 |
| 2026-06-17 11:00 | 184 | 516 | 326 | 667 | 24.90 | 51.81 | 22.20 | 10.37 |

… (445 more rows in the original file)
