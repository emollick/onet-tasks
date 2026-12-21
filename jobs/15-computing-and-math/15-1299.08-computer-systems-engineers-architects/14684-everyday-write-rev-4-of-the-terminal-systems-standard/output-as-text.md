# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SIS-014\_Rev4\_Service\_Center\_Systems\_Standard.docx

[Open the file](output/SIS-014_Rev4_Service_Center_Systems_Standard.docx) · Word document, 46 KB

| **Document** | **Revision** | **Approved**                            | **Owner**                  |
|--------------|--------------|-----------------------------------------|----------------------------|
| SIS-014      | 4            | Pending. Standards Board, 20 March 2026 | Infrastructure Engineering |

| **Rev** | **Date**                    | **What changed**                                                                                                                                                                                                                                                                                                                |
|---------|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | 9 March 2009                | First issue.                                                                                                                                                                                                                                                                                                                    |
| 2       | 22 September 2014           | Added wireless. Frame relay removed.                                                                                                                                                                                                                                                                                            |
| 3       | 14 June 2019                | Site classes A, B and C. Edge host added for DockLink. MPLS on all sites.                                                                                                                                                                                                                                                       |
| 4       | 20 March 2026, for approval | Every breakbulk is Class A. Fiber internet replaces MPLS and every service center has a backup circuit. The dock scans for 8 hours with no circuit, up from 2. Edge hosts and gateways are paired at Class A and Class B. Clauses 4.4, 5.3 and 6.1 are rewritten so their 19 waivers are no longer needed. Source column added. |

#### 1 Purpose

This standard sets the minimum systems provision for every service center: rooms, power, circuits, network, edge computing, security and support. Terminal Operations and Facilities plan and budget from it.

#### 2 Scope

| **Clause** | **Requirement**                                                                                                                                     | **Source**       | **Verify** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|------------------|------------|
| 2.1        | This standard applies to every service center that Seven Mountains owns or leases.                                                                  | Rev 3            | I          |
| 2.2        | From 1 July 2026 it applies to every new service center, and to every refresh that starts after that date.                                          | OR-11            | I          |
| 2.3        | Corporate offices, the Milroy data center and tractor equipment are outside this standard.                                                          | Rev 3            | I          |
| 2.4        | Handhelds, tablets, phones, cameras and other end devices are outside this standard. The ports, power and circuit capacity they need are inside it. | Rev 3            | I          |
| 2.5        | Every service center shall meet this standard by 31 December 2029.                                                                                  | OR-11            | R          |
| 2.6        | Until it is accepted to Rev 4, an existing service center shall stay on Rev 3 and its open waivers. Clause 6.6 is the exception.                    | OR-11; Rev 3 2.2 | R          |
| 2.7        | Shamokin Dam closes on 30 June 2026 and is not covered.                                                                                             | OR-12            | I          |

"Shall" marks a requirement. "Should" marks advice. Each clause holds one requirement that can be checked. Verify codes: I inspection, T test on site, A analysis or calculation, R record or log.

Source codes: OR is a requirement in Terminal Operations memo TO-2026-011, 5 March 2026. F, S and P are constraints fixed on 24 February 2026 by Facilities, Information Security and Field Support. Rule is a numbered sizing rule in the February 2026 network planning data. Wireless survey, Traffic, Ports and PoE, Cellular test and Circuit offers are sheets in the same data. W is a Rev 3 waiver. "Rev 3" alone means the clause has not changed.

#### 3 Definitions and site classes

| **Term**          | **Meaning**                                                                                         |
|-------------------|-----------------------------------------------------------------------------------------------------|
| Breakbulk (BB)    | A service center that sorts freight between other service centers.                                  |
| End of line (EOL) | A service center that picks up and delivers only.                                                   |
| MDF               | Main equipment room, at the office end of the dock.                                                 |
| IDF               | Equipment cabinet on the dock wall, fed from the MDF.                                               |
| DockLink          | The dock scanning and load planning system.                                                         |
| Edge host         | The server at the service center that runs DockLink and holds scans until the data center has them. |
| Gateway           | The device that connects the service center to its circuits and encrypts traffic to Milroy.         |
| Planned count     | The 2027 door, device or seat count in the February 2026 service center profile.                    |
| Busy hour         | The hour with the most scans and traffic.                                                           |
| Window            | The weekly time for planned work, set in clause 10.2.                                               |
| Working week      | All hours outside the window.                                                                       |

| **Clause** | **Requirement**                                                                                   | **Source**    | **Verify** |
|------------|---------------------------------------------------------------------------------------------------|---------------|------------|
| 3.1        | A service center with 100 doors or more, and every breakbulk whatever its size, shall be Class A. | OR-1          | I          |
| 3.2        | An end of line service center with 40 to 99 doors shall be Class B.                               | OR-1          | I          |
| 3.3        | An end of line service center with fewer than 40 doors shall be Class C.                          | OR-1          | I          |
| 3.4        | The values in Appendix A shall be set by the most demanding service center in each class.         | Rev 3; Rule 8 | A          |
| 3.5        | The class shall be set from the planned door count for 2027.                                      | OR-1          | I          |

#### 4 Equipment rooms

[TABLE]

#### 5 Power

[TABLE]

#### 6 Wide area circuits

[TABLE]

#### 7 Local network and wireless

| **Clause** | **Requirement**                                                                                                                                           | **Source**             | **Verify** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|------------|
| 7.1        | The dock shall have at least one access point for every 10 doors, rounded up.                                                                             | OR-2; Wireless survey  | I          |
| 7.2        | Dock access points shall be mounted at 26 ft or higher.                                                                                                   | Rev 3                  | I          |
| 7.3        | Each MDF and IDF shall have switch ports for the planned device count plus 25% spare. The service center total shall be at least the value in Appendix A. | Rule 2; Rule 5; Rule 8 | I          |
| 7.4        | Access switches shall supply PoE to phones, cameras, access points and time clocks.                                                                       | Rev 3; Ports and PoE   | I          |
| 7.5        | Voice and DockLink traffic shall be marked and queued ahead of all other traffic.                                                                         | Rev 3                  | T          |
| 7.6        | Signal in the nose of a loaded 53 ft trailer at any door shall be -67 dBm or better at the busy hour.                                                     | OR-2; Wireless survey  | T          |
| 7.7        | The yard and gate shall have at least the number of access points in Appendix A.                                                                          | OR-10; Rule 4          | I          |
| 7.8        | A handheld shall complete a scan at the gate and anywhere trailers are parked in the yard.                                                                | OR-10                  | T          |
| 7.9        | Offices shall have at least one access point for every 30 seats, rounded up.                                                                              | Rule 3                 | I          |
| 7.10       | At Class A and Class B, one failed switch, gateway, edge host or access point shall not stop scanning on more than half the dock.                         | OR-5                   | T          |
| 7.11       | At Class A and Class B, every IDF, edge host and gateway shall connect to two switches.                                                                   | OR-5                   | I          |
| 7.12       | At Class A and Class B, neighboring dock access points shall connect to different switches.                                                               | OR-5                   | I          |
| 7.13       | Class A and Class B shall have two gateways. Class C shall have one.                                                                                      | OR-5; P-3              | I          |

#### 8 Edge computing

| **Clause** | **Requirement**                                                                                                                         | **Source**     | **Verify** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------|----------------|------------|
| 8.1        | Class A and Class B shall have two edge hosts. Class C shall have one.                                                                  | OR-5; P-2      | I          |
| 8.2        | DockLink shall keep scanning for at least 8 hours with no circuit.                                                                      | OR-3           | T          |
| 8.3        | Edge host disks shall be mirrored.                                                                                                      | Rev 3          | I          |
| 8.4        | The edge host shall answer a scan within 1 second, 95 times out of 100, at the busy hour, from the nose of a 53 ft trailer at any door. | OR-2           | T          |
| 8.5        | Edge host clocks shall be within 1 second of the data center clock.                                                                     | Rev 3          | R          |
| 8.6        | At Class A and Class B, when one edge host fails, the other shall have the dock scanning again within 5 minutes.                        | OR-5           | T          |
| 8.7        | Each edge host shall be able to carry every session in the service center, and at least the number in Appendix A.                       | Rule 7; Rule 8 | A          |
| 8.8        | A handheld shall beep only when the scan is stored on both the handheld and an edge host.                                               | OR-4; Rule 6   | T          |
| 8.9        | DockLink shall keep the last 24 hours of scans and photos on each handheld and tablet, and resend them when an edge host is replaced.   | OR-4; Rule 6   | T          |
| 8.10       | Sign-on, addressing, name lookup and anything else scanning needs shall work on site with no circuit.                                   | OR-3; S-2      | T          |

#### 9 Security

| **Clause** | **Requirement**                                                                                                                          | **Source**    | **Verify** |
|------------|------------------------------------------------------------------------------------------------------------------------------------------|---------------|------------|
| 9.1        | Dock devices, office, voice, cameras, kiosks and printers, and management shall be on six separate segments.                             | S-1           | I          |
| 9.2        | No service center system shall accept a connection that starts from the internet.                                                        | Rev 3; S-6    | T          |
| 9.3        | Edge host disks shall be encrypted.                                                                                                      | Rev 3; S-6    | I          |
| 9.4        | Administrator access shall use named accounts with multifactor authentication.                                                           | Rev 3; S-6    | I          |
| 9.5        | Every device on wireless or on an office port shall authenticate with 802.1X and a device certificate, except those named in clause 9.8. | S-2; W-21-009 | T          |
| 9.6        | Camera recordings shall be kept for 30 days.                                                                                             | S-4           | R          |
| 9.7        | Critical security patches shall be installed within 14 days of release.                                                                  | S-3           | R          |
| 9.8        | MAC authentication shall be accepted only from kiosks, printers, time clocks, cameras and dimensioners, and only into their own segment. | S-2; W-21-009 | T          |
| 9.9        | Traffic between segments shall be denied unless it is listed in the table below.                                                         | S-1           | T          |
| 9.10       | All other security patches shall be installed within 45 days of release.                                                                 | S-3           | R          |
| 9.11       | Security logs shall reach the Milroy log server within 5 minutes.                                                                        | S-5           | T          |
| 9.12       | With no circuit, security logs shall wait on site and follow when a circuit returns.                                                     | S-5           | T          |
| 9.13       | Camera recorders shall have room for every camera at 3 Mbps around the clock for 30 days, and at least the values in Appendix A.         | S-4; Rule 8   | A          |

**Segments and the traffic allowed between them (clauses 9.1 and 9.9)**

| **Segment**         | **Devices**                                                                                | **May open connections to**                   |
|---------------------|--------------------------------------------------------------------------------------------|-----------------------------------------------|
| Dock devices        | Handhelds, forklift tablets, edge hosts                                                    | Printers                                      |
| Office              | Workstations                                                                               | Printers                                      |
| Voice               | Phones                                                                                     | None                                          |
| Cameras             | Cameras, recorders                                                                         | None                                          |
| Kiosks and printers | Gate kiosks, printers, time clocks, dimensioners                                           | Edge hosts, from kiosks and dimensioners only |
| Management          | Management ports of switches, gateways, access points, edge hosts, recorders and UPS units | All segments                                  |

#### 10 Operation and support

| **Clause** | **Requirement**                                                                                                                                                                       | **Source**     | **Verify** |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|------------|
| 10.1       | Switches, gateways, edge hosts, UPS units and access points shall report to the Milroy operations desk.                                                                               | Rev 3          | T          |
| 10.2       | Planned work, software updates included, shall be done only in the window below.                                                                                                      | OR-8; W-24-019 | R          |
| 10.3       | Equipment shall be chosen from the approved infrastructure equipment list.                                                                                                            | Rev 3          | I          |
| 10.4       | A current site drawing and equipment record shall be kept in the asset system.                                                                                                        | Rev 3          | R          |
| 10.5       | Class A and Class B spares shall be held at Milroy and shipped overnight.                                                                                                             | P-3            | R          |
| 10.6       | Each Class C service center shall keep one configured switch, one configured gateway and one configured edge host on the shelf, each able to replace any unit of its kind in service. | P-2            | I          |
| 10.7       | Each Class C service center shall keep on the shelf one spare access point of each type it uses.                                                                                      | OR-5; P-1      | I          |
| 10.8       | At Class C, a failed switch, gateway, edge host or access point shall be replaced and working within 4 hours.                                                                         | OR-5           | T          |
| 10.9       | A dock lead shall be able to swap the switch, gateway or edge host using a one-page card kept with the spares.                                                                        | P-2            | T          |
| 10.10      | Unplanned time with more than half the dock unable to scan, in the working week, shall be no more than the hours in Appendix A in any year.                                           | OR-7           | R          |
| 10.11      | Every service center shall have its window every week.                                                                                                                                | OR-8           | R          |
| 10.12      | After planned work, dock scanning shall be tested before the window closes.                                                                                                           | OR-7; OR-8     | R          |

**Windows for planned work (clause 10.2)**

| **Function** | **Window opens** | **Window closes** |
|--------------|------------------|-------------------|
| Breakbulk    | Saturday 12:00   | Sunday 18:00      |
| End of line  | Saturday 08:00   | Sunday 20:00      |

#### 11 Acceptance

| **Clause** | **Requirement**                                                                                     | **Source** | **Verify** |
|------------|-----------------------------------------------------------------------------------------------------|------------|------------|
| 11.1       | A new or refreshed service center shall pass every clause marked I or T before it goes live.        | Rev 3      | R          |
| 11.2       | The acceptance record shall be signed by Field Support and the service center manager.              | Rev 3      | R          |
| 11.3       | A failed clause shall be fixed or waived before go-live.                                            | Rev 3      | R          |
| 11.4       | Busy-hour clauses shall be tested at the planned load, simulated where the dock is not yet working. | OR-2; OR-4 | T          |

#### 12 Waivers

| **Clause** | **Requirement**                                                                                                                                                 | **Source**                              | **Verify** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|------------|
| 12.1       | A waiver shall name the service center, the clause, the reason and the expiry date.                                                                             | Rev 3                                   | R          |
| 12.2       | The Director of Infrastructure Engineering shall approve every waiver.                                                                                          | Rev 3                                   | R          |
| 12.3       | No waiver shall run longer than three years without renewal.                                                                                                    | Rev 3                                   | R          |
| 12.4       | Despite clause 12.3, a Rev 3 waiver against clause 4.4, 5.3, 6.1 or 9.5 shall need no renewal. It closes when the service center is accepted to Rev 4.          | Waivers listed at 4.6, 5.3, 6.1 and 9.5 | R          |
| 12.5       | The two waivers against clause 7.2, at South Plainfield and Cheektowaga, shall carry over to Rev 4 until they expire, on 31 December 2026 and 31 December 2028. | W-23-014; W-25-022                      | R          |

#### Appendix A Minimum values by class

| **Measure**                            | **Clause**   | **Class A**                      | **Class B**              | **Class C**             | **Source**             |
|----------------------------------------|--------------|----------------------------------|--------------------------|-------------------------|------------------------|
| IDFs, by dock length (table below)     | 4.2          | 1 to 3                           | 1                        | 0 or 1                  | F-2                    |
| MDF power circuits                     | 5.1          | 2                                | 1                        | 1                       | F-1                    |
| MDF heat limit, BTU/h                  | 4.7          | 12,000                           | 6,000                    | 6,000                   | F-4                    |
| UPS runtime with no generator, minutes | 5.2          | 30                               | 30                       | 30                      | OR-6                   |
| UPS runtime with a generator, minutes  | 5.2          | 10                               | 10                       | 10                      | OR-6                   |
| Primary circuit, Mbps each way         | 6.2          | 100                              | 50                       | 25                      | Rule 1; Circuit offers |
| Backup circuit                         | 6.3, 6.7     | Second fiber, second cable entry | Cellular                 | Cellular                | OR-9; F-5              |
| Backup circuit, Mbps, slower direction | 6.8          | 50                               | 12                       | 6                       | Rule 1; Cellular test  |
| Move to backup within                  | 6.4          | 60 seconds                       | 60 seconds               | 5 minutes               | OR-9                   |
| Dock access points                     | 7.1          | 1 per 10 doors, up to 23         | 1 per 10 doors, up to 10 | 1 per 10 doors, up to 4 | Wireless survey        |
| Yard and gate access points            | 7.7          | 6                                | 4                        | 2                       | Rule 4                 |
| Wired switch ports                     | 7.3          | 292                              | 135                      | 68                      | Rule 2; Rule 8         |
| Gateways                               | 7.13         | 2                                | 2                        | 1, plus 1 spare         | OR-5; P-2              |
| Edge hosts                             | 8.1          | 2                                | 2                        | 1, plus 1 spare         | OR-5; P-2              |
| Sessions each edge host can carry      | 8.7          | 203                              | 85                       | 34                      | Rule 7; Rule 8         |
| Scanning with no circuit, hours        | 8.2          | 8                                | 8                        | 8                       | OR-3                   |
| Cameras recorded                       | 9.13         | 71                               | 34                       | 16                      | S-4; Rule 8            |
| Recording storage, TB                  | 9.13         | 70                               | 34                       | 16                      | S-4; Rule 8            |
| Lost scanning allowed, hours a year    | 10.10        | 4                                | 8                        | 24                      | OR-7                   |
| Spares                                 | 10.5 to 10.7 | Overnight from Milroy            | Overnight from Milroy    | On the shelf            | P-1 to P-3; OR-5       |

**IDFs by dock length (clause 4.2)**

| **Dock length**               | **IDFs** |
|-------------------------------|----------|
| Up to 235 ft                  | 0        |
| Over 235 ft, up to 705 ft     | 1        |
| Over 705 ft, up to 1,175 ft   | 2        |
| Over 1,175 ft, up to 1,645 ft | 3        |

#### Appendix B Service centers by class

| **Class** | **Count** | **Service centers**                                                                                                                        |
|-----------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------|
| A         | 15        | ASH\*, BEN, BTH, BUF, CAR\*, CRN\*, ELZ, ESY\*, GRV\*, HGR\*, LAN, MIL\*, MLR\*, RCH, SPL\*                                                |
| B         | 28        | ALB, ALT, BNG, CHS, CHW, DAY, ERI, FRD, GRB, HAR, LNC, MAN, NBG, NCH, NHV, NWC, RDG, ROA, ROC, SCR, TOL, UTC, VIN, WLM, WRC, WSP, YNG, YRK |
| C         | 21        | BEC, BRD, BTL, CLR, CMB, DOV, ELM, HAZ, JMT, KEE, LIM, LYN, MGT, MTV, PKB, PLT, SAL, STR, WEL, WTN, ZAN                                    |

\* Breakbulk. Its window is the breakbulk window in clause 10.2. The list holds the 64 service centers open in 2027. Source: OR-1, OR-12 and the February 2026 service center profile.

Changes from Rev 3: BTH, BUF, MIL and RCH move from Class B to Class A. MTV moves from B to C, and WLM from C to B. NCH (Class B) and BTL (Class C) are new. SMD closes.

## SIS-014\_Rev4\_Sizing\_Workbook.xlsx

[Open the file](output/SIS-014_Rev4_Sizing_Workbook.xlsx) · Excel workbook, 171 KB

**Sheet: Summary**

| SIS-014 Rev 4 sizing workbook |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Seven Mountains Freight System, Inc. Infrastructure Engineering. For the Standards Board, 20 March 2026. |   |   |   |   |   |   |   |
| Reference builds |   |   |   |   |   |   |   |
| Class | Terminals | Reference terminal | Build cost | Ceiling | Under by | Tightest terminal in the class, under by | All inside the ceiling? |
| A | 15 | Carlisle | 135270 | 159500 | 24230 | 13180 | OK |
| B | 28 | York | 61100 | 74000 | 12900 | 12900 | OK |
| C | 21 | Clearfield | 39930 | 44000 | 4070 | 4070 | OK |
| Values printed in Appendix A |   |   |   |   |   |   |   |
| Measure |   |   | Clause | Class A | Class B | Class C |   |
| IDFs, most needed |   |   | 4.2 | 3 | 1 | 1 |   |
| MDF power circuits |   |   | 5.1 | 2 | 1 | 1 |   |
| MDF heat limit, BTU/h |   |   | 4.7 | 12000 | 6000 | 6000 |   |
| UPS runtime with no generator, minutes |   |   | 5.2 | 30 | 30 | 30 |   |
| UPS runtime with a generator, minutes |   |   | 5.2 | 10 | 10 | 10 |   |
| Primary circuit, Mbps each way |   |   | 6.2 | 100 | 50 | 25 |   |
| Backup circuit, Mbps, slower direction |   |   | 6.8 | 50 | 12 | 6 |   |
| Dock access points, most needed |   |   | 7.1 | 23 | 10 | 4 |   |
| Yard access points |   |   | 7.7 | 6 | 4 | 2 |   |
| Wired switch ports |   |   | 7.3 | 292 | 135 | 68 |   |
| Gateways in service |   |   | 7.13 | 2 | 2 | 1 |   |
| Edge hosts in service |   |   | 8.1 | 2 | 2 | 1 |   |
| Sessions each edge host can carry |   |   | 8.7 | 203 | 85 | 34 |   |
| Scanning with no circuit, hours |   |   | 8.2 | 8 | 8 | 8 |   |
| Cameras recorded |   |   | 9.13 | 71 | 34 | 16 |   |
| Recording storage, TB |   |   | 9.13 | 70 | 34 | 16 |   |
| Lost scanning allowed, hours a year |   |   | 10.10 | 4 | 8 | 24 |   |
| Checks |   |   |   |   |   |   |   |
| Check |   |   | Result |   |   |   |   |
| 64 terminals, every code found in the profile |   |   | OK |   |   |   |   |
| Switch ports, all terminals |   |   | OK |   |   |   |   |
| Power circuit load, all terminals |   |   | OK |   |   |   |   |
| UPS runtime, all terminals |   |   | OK |   |   |   |   |
| MDF heat, all terminals |   |   | OK |   |   |   |   |
| PoE budget, all terminals |   |   | OK |   |   |   |   |
| Cost inside ceiling, all terminals |   |   | OK |   |   |   |   |
| Cable reach no more than 235 ft along the dock |   |   | OK |   |   |   |   |
| Waiting scans clear in 60 minutes, each class |   |   | OK |   |   |   |   |
| Class B and C backup rates inside the 14 Mbps cellular plan |   |   | OK |   |   |   |   |
| Equipment rated for the air where it sits |   |   | OK |   |   |   |   |
| Lost scanning inside OR-7, 2025 replayed |   |   | OK |   |   |   |   |
| Counts to act on |   |   |   |   |   |   |   |
| Count |   |   | Terminals |   |   |   |   |
| On MPLS today (contract ends 31 December 2026), Shamokin Dam left out |   |   | 56 |   |   |   |   |
| With no backup circuit today |   |   | 15 |   |   |   |   |
| Over the OR-7 limit in 2025, all hours counted |   |   | 19 |   |   |   |   |
| Class B and C terminals with no cellular test yet |   |   | 25 |   |   |   |   |
| Tested Class B terminals under the Class B backup rate |   |   | 0 |   |   |   |   |
| Tested Class C terminals under the Class C backup rate |   |   | 0 |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |
| Everything waiting (OR-4) means scans and photos. Dimensioner images also clear within 60 minutes if software distribution and camera viewing from Milroy are held until then (clause 6.12). |   |   |   |   |   |   |   |
| Working week (OR-7) means all hours outside the weekly windows in OR-8. |   |   |   |   |   |   |   |
| Four terminals move up to Class A: Bethlehem, Cheektowaga, Milton and Richfield. The builds give them the second MDF circuit, 12,000 BTU/h exhaust and second cable entry that F-1, F-4 and F-5 give Class A. |   |   |   |   |   |   |   |
| Class C shelf spares include one dock and one yard access point. P-2 does not list them, but OR-5 wants a failed access point back in 4 hours and P-1 says that takes a shelf spare. |   |   |   |   |   |   |   |
| Class values apply to every terminal in the class (sizing rule 8). IDFs and dock access points are the exception: they go by dock length and door count. |   |   |   |   |   |   |   |
| Prices run out on 30 September 2026. Builds ordered after that need repricing. |   |   |   |   |   |   |   |
| Blue text is an input. Black is a formula. Yellow marks a value carried into the standard or a cell you can change. |   |   |   |   |   |   |   |

**Sheet: Terminals**

| Terminals: class and loads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each of the 64 terminals we run in 2027. Sizes shown are what each terminal needs by itself. The largest in each class feeds the Class values sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terminal |   |   |   |   |   |   | Class |   |   | Devices, 2027 plan |   |   |   |   |   |
| Code | City | State | Function | Doors 2027 | Dock length, ft | Gener-ator | Class | Rev 3 class | Change | Hand-helds | Forklift tablets | Office seats | IP phones | Printers | Cameras |
| ALB | Albany | NY | EOL | 82 | 508 | N | B | B |   | 49 | 21 | 31 | 37 | 11 | 30 |
| ALT | Duncansville | PA | EOL | 60 | 382 | N | B | B |   | 37 | 16 | 25 | 30 | 9 | 23 |
| ASH | Ashland | VA | BB | 118 | 728 | Y | A | A |   | 71 | 35 | 49 | 57 | 14 | 42 |
| BEC | Beckley | WV | EOL | 20 | 136 | N | C | C |   | 13 | 5 | 14 | 17 | 5 | 11 |
| BEN | Bensalem | PA | EOL | 112 | 690 | Y | A | A |   | 67 | 30 | 39 | 47 | 14 | 37 |
| BNG | Binghamton | NY | EOL | 40 | 260 | N | B | B |   | 24 | 11 | 19 | 23 | 7 | 16 |
| BRD | Bradford | PA | EOL | 22 | 280 | N | C | C |   | 14 | 6 | 14 | 17 | 5 | 12 |
| BTH | Bethlehem | PA | EOL | 104 | 646 | N | A | B | from B | 62 | 28 | 36 | 43 | 13 | 36 |
| BTL | Brattleboro | VT | EOL | 24 | 162 | N | C | new | new | 15 | 6 | 14 | 17 | 5 | 12 |
| BUF | Cheektowaga | NY | EOL | 100 | 616 | Y | A | B | from B | 59 | 26 | 36 | 43 | 12 | 34 |
| CAR | Carlisle | PA | BB | 222 | 1352 | Y | A | A |   | 130 | 67 | 83 | 96 | 24 | 71 |
| CHS | Chesapeake | VA | EOL | 66 | 416 | N | B | B |   | 39 | 18 | 27 | 32 | 9 | 25 |
| CHW | South Charleston | WV | EOL | 58 | 370 | N | B | B |   | 34 | 15 | 24 | 29 | 9 | 22 |
| CLR | Clearfield | PA | EOL | 36 | 232 | N | C | C |   | 22 | 10 | 18 | 22 | 6 | 16 |
| CMB | Cumberland | MD | EOL | 22 | 156 | N | C | C |   | 14 | 6 | 14 | 17 | 5 | 11 |
| CRN | Cranberry Twp | PA | BB | 146 | 894 | Y | A | A |   | 87 | 43 | 58 | 67 | 17 | 50 |
| DAY | Dayton | OH | EOL | 74 | 460 | N | B | B |   | 44 | 20 | 28 | 34 | 10 | 28 |
| DOV | Dover | DE | EOL | 28 | 192 | N | C | C |   | 18 | 7 | 15 | 18 | 6 | 13 |
| ELM | Horseheads | NY | EOL | 34 | 228 | N | C | C |   | 21 | 9 | 18 | 22 | 6 | 16 |
| ELZ | Elizabeth | NJ | EOL | 104 | 648 | Y | A | A |   | 61 | 28 | 38 | 45 | 13 | 36 |
| ERI | Erie | PA | EOL | 56 | 360 | N | B | B |   | 33 | 15 | 23 | 28 | 8 | 22 |
| ESY | East Syracuse | NY | BB | 132 | 810 | Y | A | A |   | 77 | 39 | 54 | 63 | 16 | 44 |
| FRD | Frederick | MD | EOL | 48 | 304 | N | B | B |   | 29 | 13 | 21 | 25 | 8 | 20 |
| GRB | Greensburg | PA | EOL | 44 | 280 | N | B | B |   | 27 | 11 | 20 | 24 | 7 | 19 |
| GRV | Grove City | OH | BB | 180 | 1102 | Y | A | A |   | 108 | 53 | 71 | 82 | 20 | 61 |
| HAR | Harrisonburg | VA | EOL | 50 | 316 | N | B | B |   | 30 | 13 | 22 | 26 | 8 | 20 |
| HAZ | Hazleton | PA | EOL | 30 | 200 | N | C | C |   | 19 | 8 | 16 | 20 | 6 | 14 |
| HGR | Hagerstown | MD | BB | 152 | 932 | Y | A | A |   | 87 | 46 | 61 | 71 | 17 | 51 |
| JMT | Falconer | NY | EOL | 26 | 176 | N | C | C |   | 17 | 7 | 15 | 18 | 5 | 12 |
| KEE | Keene | NH | EOL | 20 | 144 | N | C | C |   | 13 | 5 | 13 | 16 | 5 | 11 |
| LAN | Lansdowne | MD | EOL | 102 | 628 | Y | A | A |   | 61 | 26 | 37 | 44 | 13 | 35 |
| LIM | Lima | OH | EOL | 32 | 210 | N | C | C |   | 21 | 8 | 17 | 21 | 6 | 15 |
| LNC | Lancaster | PA | EOL | 52 | 328 | N | B | B |   | 30 | 14 | 22 | 27 | 8 | 21 |
| LYN | Lynchburg | VA | EOL | 26 | 178 | N | C | C |   | 16 | 7 | 15 | 18 | 5 | 12 |
| MAN | Manassas | VA | EOL | 52 | 334 | N | B | B |   | 30 | 14 | 23 | 28 | 8 | 20 |
| MGT | Morgantown | WV | EOL | 34 | 228 | N | C | C |   | 22 | 9 | 17 | 21 | 6 | 15 |
| MIL | Milton | PA | BB | 88 | 550 | Y | A | B | from B | 51 | 26 | 39 | 45 | 11 | 31 |
| MLR | Milroy | PA | BB | 164 | 1000 | Y | A | A |   | 97 | 49 | 64 | 74 | 19 | 56 |
| MTV | Montville | CT | EOL | 34 | 220 | N | C | B | from B | 21 | 9 | 18 | 22 | 6 | 15 |
| NBG | Newburgh | NY | EOL | 68 | 426 | N | B | B |   | 40 | 18 | 28 | 33 | 9 | 26 |
| NCH | Nicholasville | KY | EOL | 60 | 376 | N | B | new | new | 36 | 16 | 25 | 30 | 9 | 23 |
| NHV | North Haven | CT | EOL | 78 | 486 | N | B | B |   | 45 | 20 | 30 | 36 | 10 | 29 |
| NWC | New Castle | DE | EOL | 90 | 560 | N | B | B |   | 53 | 24 | 33 | 39 | 12 | 32 |
| PKB | Parkersburg | WV | EOL | 24 | 168 | N | C | C |   | 16 | 6 | 14 | 17 | 5 | 12 |
| PLT | Plattsburgh | NY | EOL | 26 | 172 | N | C | C |   | 17 | 7 | 15 | 18 | 5 | 13 |
| RCH | Richfield | OH | EOL | 108 | 664 | N | A | B | from B | 63 | 28 | 39 | 46 | 13 | 37 |
| RDG | Reading | PA | EOL | 70 | 436 | N | B | B |   | 41 | 18 | 28 | 34 | 10 | 26 |
| ROA | Roanoke | VA | EOL | 84 | 524 | N | B | B |   | 49 | 22 | 31 | 37 | 11 | 30 |
| ROC | Henrietta | NY | EOL | 72 | 452 | N | B | B |   | 42 | 19 | 28 | 34 | 10 | 27 |
| SAL | Salisbury | MD | EOL | 36 | 232 | N | C | C |   | 23 | 9 | 18 | 22 | 6 | 16 |
| SCR | Dunmore | PA | EOL | 76 | 478 | N | B | B |   | 45 | 20 | 29 | 35 | 10 | 27 |
| SPL | South Plainfield | NJ | BB | 140 | 856 | Y | A | A |   | 84 | 41 | 58 | 67 | 16 | 48 |
| STR | East Stroudsburg | PA | EOL | 18 | 132 | N | C | C |   | 12 | 5 | 12 | 15 | 5 | 10 |
| TOL | Toledo | OH | EOL | 80 | 504 | N | B | B |   | 47 | 20 | 30 | 36 | 11 | 28 |
| UTC | Utica | NY | EOL | 46 | 300 | N | B | B |   | 27 | 12 | 21 | 25 | 7 | 19 |
| VIN | Vineland | NJ | EOL | 42 | 272 | N | B | B |   | 26 | 11 | 19 | 23 | 7 | 18 |

… (12 more rows and more columns in the original file)

**Sheet: Class values**

| Class values that feed Appendix A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Largest need in each class, measure by measure (sizing rule 8), then rounded up to what we specify. The yellow cells are the values printed in Appendix A of SIS-014 Rev 4. Set by: "CLR +2" means Clearfield and two others tie. |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Clause | Class A |   |   | Class B |   |   | Class C |   |   | Basis | Rev 3 values, A / B / C |
|   |   | Need | Set by | Appendix A | Need | Set by | Appendix A | Need | Set by | Appendix A |   |   |
| IDFs, most needed | 4.2 | 3 | CAR | 3 | 1 | ALB +27 | 1 | 1 | BRD +1 | 1 | By dock length, so each terminal gets its own count (C-1). F-2. | 1 per 60 doors above 60 / same / 0 |
| MDF power circuits | 5.1 |   |   | 2 |   |   | 1 |   |   | 1 | F-1. Each IDF has one. | not stated |
| MDF heat limit, BTU/h | 4.7 |   |   | 12000 |   |   | 6000 |   |   | 6000 | F-4 | not stated |
| UPS runtime with no generator, minutes | 5.2 |   |   | 30 |   |   | 30 |   |   | 30 | OR-6 | 15 / 15 / 15 |
| UPS runtime with a generator, minutes | 5.2 |   |   | 10 |   |   | 10 |   |   | 10 | OR-6 | 15 / 15 / 15 |
| Primary circuit, Mbps each way | 6.2 | 78.1029 | CAR | 100 | 37.6243 | YRK | 50 | 23.7986 | CLR | 25 | Busy-hour load at 70% (rule 1), next rate on offer | 50 / 20 / 10 |
| Backup circuit, Mbps, slower direction | 6.8 | 26.9029 | CAR | 50 | 11.9529 | YRK | 12 | 5.2486 | CLR | 6 | Class A: next fiber rate on offer. Class B and C: cellular, measured on site. Plan on 14 Mbps. | 100/20 broadband / LTE / none |
| Dock access points, most needed | 7.1 | 23 | CAR | 23 | 10 | YRK | 10 | 4 | CLR +6 | 4 | 1 per 10 doors, so each terminal gets its own count. OR-2, wireless survey. | 1 per 15 doors |
| Yard access points | 7.7 | 6 | ASH +14 | 6 | 4 | ALB +27 | 4 | 2 | BEC +20 | 2 | OR-10, rule 4 | not stated |
| Wired switch ports | 7.3 | 292 | CAR | 292 | 135 | YRK | 135 | 68 | CLR +2 | 68 | 2027 device count plus 25% (rule 2) | 240 / 96 / 48 |
| Gateways in service | 7.13 |   |   | 2 |   |   | 2 |   |   | 1 | OR-5, P-2, P-3 | not stated |
| Edge hosts in service | 8.1 |   |   | 2 |   |   | 2 |   |   | 1 | OR-5, P-2 | 2 / 1 / 1 |
| Sessions each edge host can carry | 8.7 | 203 | CAR | 203 | 85 | YRK | 85 | 34 | CLR +1 | 34 | Rule 7 | not stated |
| Scanning with no circuit, hours | 8.2 |   |   | 8 |   |   | 8 |   |   | 8 | OR-3. See Outages sheet. | 2 / 2 / 2 |
| Cameras recorded | 9.13 | 71 | CAR | 71 | 34 | YRK | 34 | 16 | CLR +2 | 16 | S-4 | not stated |
| Recording storage, TB | 9.13 | 69.012 | CAR | 70 | 33.048 | YRK | 34 | 15.552 | CLR +2 | 16 | 3 Mbps for 30 days each (S-4) | 14 days kept |
| Lost scanning allowed, hours a year | 10.10 |   |   | 4 |   |   | 8 |   |   | 24 | OR-7 | not stated |
| Does the class value cover what OR-4 needs? |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   | Class A |   |   | Class B |   |   | Class C |   |   | How it is worked out |   |
| 1. Scans and photos, everything else running | 6.11 | 0.5921 | OK |   | 0.5477 | OK |   | 0.682 | OK |   | Busiest terminal: (busy-hour load + scans and photos waiting) ÷ class rate. Stays inside 70%. |   |
| 2. Dimensioner images too, with software distribution and camera viewing held | 6.12 | 0.8681 | OK |   | 0.6517 | OK |   | 0.89 | OK |   | Same, plus images waiting. Must be under 100%. |   |
| Terminals in each class (Appendix B) |   |   |   |   |   |   |   |   |   |   |   |   |
| Count |   | 15 |   |   | 28 |   |   | 21 |   |   | OK: 64 terminals |   |

**Sheet: Reference builds**

| Reference builds, priced against the ceilings |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The three reference builds are for the most demanding terminal in each class. Two more test the corners. Type any terminal code in row 5 to see its build. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | What it is | Where it goes | Unit price | Class A reference |   | Class B reference |   | Class C reference |   | Corner check: Class C with an IDF |   | Corner check: Class A, no generator |   |
|   | Terminal code |   |   | CAR | Carlisle | YRK | York | CLR | Clearfield | WTN | Watertown | RCH | Richfield |
|   |   |   |   | Qty | Cost, USD | Qty | Cost, USD | Qty | Cost, USD | Qty | Cost, USD | Qty | Cost, USD |
| SW-48P | 48-port access switch | MDF, Class A and B | 4150 | 4 | 16600 | 2 | 8300 | 0 | 0 | 0 | 0 | 6 | 24900 |
| SW-24P | 24-port access switch | Each IDF: two at Class A and B, one at Class C. Class C MDF and one shelf spare | 2480 | 6 | 14880 | 2 | 4960 | 4 | 9920 | 4 | 9920 | 2 | 4960 |
| SW-24F | 10G core switch | MDF, Class A, as a pair | 6800 | 2 | 13600 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 13600 |
| GW-200 | Gateway, 200 Mbps encrypted | MDF: a pair at Class A and B. Class C: one, plus one shelf spare | 1450 | 2 | 2900 | 2 | 2900 | 2 | 2900 | 2 | 2900 | 2 | 2900 |
| CELL-5G | Cellular adapter | Roof, Class B and C backup | 980 | 0 | 0 | 1 | 980 | 1 | 980 | 1 | 980 | 0 | 0 |
| EH-S | Edge host, 120 sessions | MDF: a pair at Class B. Class C: one, plus one shelf spare | 4600 | 0 | 0 | 2 | 9200 | 2 | 9200 | 2 | 9200 | 0 | 0 |
| EH-M | Edge host, 300 sessions | MDF, Class A, as a pair | 9800 | 2 | 19600 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 19600 |
| NV-32 | Recorder, 32 cameras, 36 TB | MDF | 3400 | 1 | 3400 | 0 | 0 | 1 | 3400 | 1 | 3400 | 1 | 3400 |
| NV-64 | Recorder, 64 cameras, 72 TB | MDF | 6200 | 1 | 6200 | 1 | 6200 | 0 | 0 | 0 | 0 | 1 | 6200 |
| AP-D | Dock and office access point | Dock and office. One shelf spare at Class C | 890 | 26 | 23140 | 12 | 10680 | 6 | 5340 | 5 | 4450 | 13 | 11570 |
| AP-Y | Yard access point | Yard and gate. One shelf spare at Class C | 1420 | 6 | 8520 | 4 | 5680 | 3 | 4260 | 3 | 4260 | 6 | 8520 |
| UPS-2200 | UPS, 1,980 W, 5-20P plug | One per power circuit | 1890 | 5 | 9450 | 2 | 3780 | 1 | 1890 | 2 | 3780 | 3 | 5670 |
| BAT-2200 | Battery module | As needed for the runtime | 940 | 2 | 1880 | 3 | 2820 | 1 | 940 | 1 | 940 | 5 | 4700 |
| ENC-D | Heated dock enclosure | Each IDF | 3900 | 3 | 11700 | 1 | 3900 | 0 | 0 | 1 | 3900 | 1 | 3900 |
| RK-24 | 24U rack | MDF, Class C | 1100 | 0 | 0 | 0 | 0 | 1 | 1100 | 1 | 1100 | 0 | 0 |
| RK-42 | 42U rack | MDF, Class A and B | 1700 | 2 | 3400 | 1 | 1700 | 0 | 0 | 0 | 0 | 2 | 3400 |
| Build cost |   |   |   |   | 135270 |   | 61100 |   | 39930 |   | 44830 |   | 113320 |
| Ceiling for the class (C-1) |   |   |   |   | 110000 |   | 57500 |   | 44000 |   | 44000 |   | 110000 |
| IDF allowance (C-1) |   |   |   |   | 49500 |   | 16500 |   | 0 |   | 16500 |   | 16500 |
| Ceiling for this terminal |   |   |   |   | 159500 |   | 74000 |   | 44000 |   | 60500 |   | 126500 |
| Under the ceiling by |   |   |   |   | 24230 |   | 12900 |   | 4070 |   | 15670 |   | 13180 |
| Inside the ceiling? |   |   |   |   | OK |   | OK |   | OK |   | OK |   | OK |
| Does the build meet the standard? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   | Limit or need comes from |   | Has | Needs / limit | Has | Needs / limit | Has | Needs / limit | Has | Needs / limit | Has | Needs / limit |
| Switch ports in service |   | Class value, 7.3 | at least | 336 | 292 | 144 | 135 | 72 | 68 | 72 | 68 | 336 | 292 |
| Switch ports in the MDF |   | Own need, 7.3 | at least | 192 | 181 | 96 | 95 | 72 | 68 | 48 | 40 | 288 | 105 |
| Switch ports in each IDF |   | Own need, 7.3 | at least | 48 | 37 | 48 | 41 | 0 | 0 | 24 | 15 | 48 | 46 |
| Load on the busiest MDF circuit, W |   | F-1, 5.6 | at most | 1356.09 | 1920 | 1339.97 | 1920 | 1000.4 | 1920 | 665.933 | 1920 | 1319.98 | 1920 |
| Load on an IDF circuit with heater, W |   | F-1, 5.6 | at most | 1067.63 | 1920 | 1124.93 | 1920 | 0 | 1920 | 739.867 | 1920 | 1201.93 | 1920 |
| MDF UPS runtime, minutes |   | OR-6, 5.2 | at least | 22 | 10 | 42 | 30 | 33 | 30 | 55 | 30 | 42 | 30 |
| IDF UPS runtime, minutes |   | OR-6, 5.2 | at least | 18 | 10 | 55 | 30 | none | none | 42 | 30 | 55 | 30 |
| MDF heat, BTU/h |   | F-4, 4.7 | at most | 8412.68 | 12000 | 4571.97 | 6000 | 3413.36 | 6000 | 2272.16 | 6000 | 8188.69 | 12000 |
| Sessions on one edge host |   | Class value, 8.7 | at least | 300 | 203 | 120 | 85 | 120 | 34 | 120 | 34 | 300 | 203 |
| Cameras the recorders take |   | Class value, 9.13 | at least | 96 | 71 | 64 | 34 | 32 | 16 | 32 | 16 | 96 | 71 |
| Recording storage, TB |   | S-4, 9.13 | at least | 108 | 69.012 | 72 | 33.048 | 36 | 15.552 | 36 | 15.552 | 108 | 69.012 |
| Gateway encrypted rate, Mbps |   | 6.2 | at least | 200 | 100 | 200 | 50 | 200 | 25 | 200 | 25 | 200 | 100 |
| Which terminal is most demanding? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class-leading measures, of 9 |   |   |   | 9 | class best 9 | 9 | class best 9 | 7 | class best 7 | 1 | class best 7 | 0 | class best 9 |
| Clearfield and Salisbury need the same equipment. Clearfield has the larger circuit load. Watertown and Bradford are the only Class C docks long enough to need an IDF, so Watertown is built as a corner check. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Richfield and Bethlehem are the only Class A terminals with no generator, so they need 30 minutes of runtime instead of 10. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not priced: fiber optics for uplinks and circuit hand-offs, which are not on the approved list. Cabling, electrical work and monthly circuit charges are in other budgets (C-2). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All PoE power is counted as MDF heat, although most of it is given off at the devices. UPS charging current is not in the approved list data and is not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Build check**

| Build check: every terminal, built to its class values, against its ceiling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same rules as the reference builds, applied to all 64 terminals. Quantities include Class C shelf spares. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terminal |   |   |   |   |   |   |   | Quantities |   |   |   |   |   |   |   |
| Code | Class | Gener-ator | IDFs | Runtime needed, min | Class ports | Class sessions | Class cameras | SW-48P in MDF | SW-24P in Class C MDF | SW-24P, all | SW-24F | GW-200 | CELL-5G | EH-S | EH-M |
| ALB | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| ALT | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| ASH | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| BEC | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| BEN | A | Y | 1 | 10 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| BNG | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| BRD | C | N | 1 | 30 | 68 | 34 | 16 | 0 | 2 | 4 | 0 | 2 | 1 | 2 | 0 |
| BTH | A | N | 1 | 30 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| BTL | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| BUF | A | Y | 1 | 10 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| CAR | A | Y | 3 | 10 | 292 | 203 | 71 | 4 | 0 | 6 | 2 | 2 | 0 | 0 | 2 |
| CHS | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| CHW | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| CLR | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| CMB | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| CRN | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| DAY | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| DOV | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| ELM | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| ELZ | A | Y | 1 | 10 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| ERI | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| ESY | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| FRD | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| GRB | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| GRV | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| HAR | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| HAZ | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| HGR | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| JMT | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| KEE | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| LAN | A | Y | 1 | 10 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| LIM | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| LNC | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| LYN | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| MAN | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| MGT | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| MIL | A | Y | 1 | 10 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| MLR | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| MTV | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| NBG | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| NCH | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| NHV | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| NWC | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| PKB | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| PLT | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| RCH | A | N | 1 | 30 | 292 | 203 | 71 | 6 | 0 | 2 | 2 | 2 | 0 | 0 | 2 |
| RDG | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| ROA | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| ROC | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| SAL | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| SCR | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| SPL | A | Y | 2 | 10 | 292 | 203 | 71 | 5 | 0 | 4 | 2 | 2 | 0 | 0 | 2 |
| STR | C | N | 0 | 30 | 68 | 34 | 16 | 0 | 3 | 4 | 0 | 2 | 1 | 2 | 0 |
| TOL | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| UTC | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |
| VIN | B | N | 1 | 30 | 135 | 85 | 34 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 0 |

… (8 more rows and more columns in the original file)

**Sheet: Outages**

| Outages: hours with no circuit (OR-3) and lost scanning (OR-7) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| How long the dock must scan with no circuit |   |   |   |   |   |   |   |
| Circuit outages in 2025 | 80 | Every CKT line in the incident log, whether or not the backup came up |   |   |   |   |   |
| Outages to ride out (19 of every 20) | 76 | OR-3 |   |   |   |   |   |
| Length of that outage, minutes | 446 | Outages sorted from shortest to longest |   |   |   |   |   |
| Same, hours | 7.4333 |   |   |   |   |   |   |
| Hours to hold, all classes | 8 | Whole hours, one figure for all classes |   |   |   |   |   |
| Outages this rides out | 76 |   |   |   |   |   |   |
| Share ridden out | 0.95 |   |   |   |   |   |   |
| Longest outage in 2025, hours | 23.1833 | Elizabeth, 23 July. Its backup carried the site. |   |   |   |   |   |
| Hours of lost scanning per terminal, 2025 incidents replayed |   |   |   |   |   |   |   |
| Replay rules. Circuit: lost only past the hours above, and only where the 2025 backup did not carry the site. Access point, gateway: none. Switch: none at Class A and B, up to 4 hours at Class C. |   |   |   |   |   |   |   |
| Edge host: 5 minutes at Class A and B, up to 4 hours at Class C. Utility power: past the UPS runtime, none with a generator. Tripped breaker: past the UPS runtime. DockLink faults: counted in full. |   |   |   |   |   |   |   |
| All hours are counted, not only the working week, so both columns are on the high side. One year of incidents is a small sample: this shows the design removes the 2025 causes. It is not a forecast. |   |   |   |   |   |   |   |
| Terminal | City | Class | 2025 as it happened | With Rev 4 | Limit, OR-7 | 2025 over the limit? | Rev 4 inside the limit? |
| ALB | Albany | B | 0.4667 | 0 | 8 |   | OK |
| ALT | Duncansville | B | 4.55 | 0 | 8 |   | OK |
| ASH | Ashland | A | 9.2667 | 0 | 4 | over | OK |
| BEC | Beckley | C | 0 | 0 | 24 |   | OK |
| BEN | Bensalem | A | 0 | 0 | 4 |   | OK |
| BNG | Binghamton | B | 18.5833 | 0 | 8 | over | OK |
| BRD | Bradford | C | 21.15 | 0 | 24 |   | OK |
| BTH | Bethlehem | A | 22.0833 | 0.0833 | 4 | over | OK |
| BTL | Brattleboro | C | 0 | 0 | 24 |   | OK |
| BUF | Cheektowaga | A | 0.4333 | 0.4333 | 4 |   | OK |
| CAR | Carlisle | A | 0 | 0.0833 | 4 |   | OK |
| CHS | Chesapeake | B | 0 | 0 | 8 |   | OK |
| CHW | South Charleston | B | 1.3 | 0.8 | 8 |   | OK |
| CLR | Clearfield | C | 24.65 | 12.8 | 24 | over | OK |
| CMB | Cumberland | C | 5.2667 | 0 | 24 |   | OK |
| CRN | Cranberry Twp | A | 0 | 0 | 4 |   | OK |
| DAY | Dayton | B | 22.7833 | 2.0833 | 8 | over | OK |
| DOV | Dover | C | 0.3 | 0 | 24 |   | OK |
| ELM | Horseheads | C | 0 | 0 | 24 |   | OK |
| ELZ | Elizabeth | A | 0 | 0 | 4 |   | OK |
| ERI | Erie | B | 1.9333 | 1.2 | 8 |   | OK |
| ESY | East Syracuse | A | 2.1833 | 0.0333 | 4 |   | OK |
| FRD | Frederick | B | 1.6667 | 0.6667 | 8 |   | OK |
| GRB | Greensburg | B | 0 | 0 | 8 |   | OK |
| GRV | Grove City | A | 0.7333 | 0.7333 | 4 |   | OK |
| HAR | Harrisonburg | B | 12.95 | 1.6333 | 8 | over | OK |
| HAZ | Hazleton | C | 0 | 0 | 24 |   | OK |
| HGR | Hagerstown | A | 0 | 0 | 4 |   | OK |
| JMT | Falconer | C | 5.9667 | 0 | 24 |   | OK |
| KEE | Keene | C | 3.05 | 0 | 24 |   | OK |
| LAN | Lansdowne | A | 38.25 | 0 | 4 | over | OK |
| LIM | Lima | C | 20.45 | 7.8167 | 24 |   | OK |
| LNC | Lancaster | B | 10.0833 | 0 | 8 | over | OK |
| LYN | Lynchburg | C | 11.75 | 0 | 24 |   | OK |
| MAN | Manassas | B | 0.2833 | 0 | 8 |   | OK |
| MGT | Morgantown | C | 3.2167 | 0.5667 | 24 |   | OK |
| MIL | Milton | A | 30.8667 | 0.0833 | 4 | over | OK |
| MLR | Milroy | A | 15.05 | 3.25 | 4 | over | OK |
| MTV | Montville | C | 8.6667 | 4 | 24 |   | OK |
| NBG | Newburgh | B | 22.45 | 0.0833 | 8 | over | OK |
| NCH | Nicholasville | B | 0 | 0 | 8 |   | OK |
| NHV | North Haven | B | 1.85 | 1.85 | 8 |   | OK |
| NWC | New Castle | B | 9.45 | 0.0833 | 8 | over | OK |
| PKB | Parkersburg | C | 1.0833 | 0.5833 | 24 |   | OK |
| PLT | Plattsburgh | C | 1.3333 | 0.8333 | 24 |   | OK |

… (19 more rows in the original file)

**Sheet: Planning**

| Planning values and constraints |   |   |   |   |
|---|---|---|---|---|
| Blue = input copied from a source file or a stated assumption. Every formula in the workbook reads these cells by name. |   |   |   |   |
| Circuit traffic at the busy hour |   |   |   |   |
| Value | Amount | Unit | Source | Name in formulas |
| Dock handheld | 40 | kbps | Arjun Yazzie, Traffic sheet | K\_HH |
| Forklift tablet | 120 | kbps | Arjun Yazzie, Traffic sheet | K\_TAB |
| Office workstation | 300 | kbps | Arjun Yazzie, Traffic sheet | K\_SEAT |
| IP phone | 27 | kbps | Arjun Yazzie, Traffic sheet | K\_PH |
| Dimensioner, with images | 1500 | kbps | Arjun Yazzie, Traffic sheet | K\_DIM |
| Dimensioner on backup, readings only | 100 | kbps | Arjun Yazzie, Traffic sheet | K\_DIMB |
| Gate kiosk | 900 | kbps | Arjun Yazzie, Traffic sheet | K\_KIO |
| Label or document printer | 30 | kbps | Arjun Yazzie, Traffic sheet | K\_PRN |
| Time clock | 5 | kbps | Arjun Yazzie, Traffic sheet | K\_CLK |
| Camera viewing from Milroy, per site | 2000 | kbps | Arjun Yazzie, Traffic sheet | K\_VIEW |
| Software distribution, per site | 4000 | kbps | Arjun Yazzie, Traffic sheet | K\_SW |
| PoE draw at the switch port |   |   |   |   |
| Value | Amount | Unit | Source | Name in formulas |
| IP phone | 5 | W | Arjun Yazzie, Ports and PoE sheet | E\_PH |
| Camera | 11 | W | Arjun Yazzie, Ports and PoE sheet | E\_CAM |
| Dock or office access point | 22 | W | Arjun Yazzie, Ports and PoE sheet | E\_AP |
| Yard access point | 25 | W | Arjun Yazzie, Ports and PoE sheet | E\_APY |
| Time clock | 8 | W | Arjun Yazzie, Ports and PoE sheet | E\_CLK |
| Sizing rules |   |   |   |   |
| Value | Amount | Unit | Source | Name in formulas |
| Highest busy-hour share of circuit rate | 0.7 | share | Arjun Yazzie, sizing rule 1 | LOADMAX |
| Spare switch ports on the 2027 device count | 0.25 | share | Arjun Yazzie, sizing rule 2 | SPARE |
| Office seats per access point | 30 | seats | Arjun Yazzie, sizing rule 3 | SEATS\_AP |
| Yard access points, Class A | 6 | each | Arjun Yazzie, sizing rule 4 | YARD\_A |
| Yard access points, Class B | 4 | each | Arjun Yazzie, sizing rule 4 | YARD\_B |
| Yard access points, Class C | 2 | each | Arjun Yazzie, sizing rule 4 | YARD\_C |
| Scan record | 2 | KB | Arjun Yazzie, sizing rule 6 | SCAN\_KB |
| Photo | 400 | KB | Arjun Yazzie, sizing rule 6 | PHOTO\_KB |
| Scans with a photo | 0.12 | share | Arjun Yazzie, sizing rule 6 | PHOTO\_SH |
| Doors per dock access point | 10 | doors | Arjun Yazzie, wireless survey: 1 per 10 is the only spacing that met -67 dBm and 95% at all three terminals | DOORS\_AP |
| Cellular planning rate | 14 | Mbps | Arjun Yazzie, Cellular test sheet | CELL\_PLAN |
| Terminal Operations requirements |   |   |   |   |
| Value | Amount | Unit | Source | Name in formulas |
| Class A, doors or more | 100 | doors | OR-1 | DOORS\_A |
| Class B, doors or more | 40 | doors | OR-1 | DOORS\_B |
| Circuit outages to ride out | 0.95 | share | OR-3 | OUT\_SH |
| Time to clear everything waiting | 60 | min | OR-4 | CATCH\_MIN |
| Edge host takeover, Class A and B | 5 | min | OR-5 | HOST\_MIN |
| Replacement, Class C | 4 | hours | OR-5 | SWAP\_H |
| UPS runtime, no generator | 30 | min | OR-6 | RUN\_N |
| UPS runtime, with generator | 10 | min | OR-6 | RUN\_Y |
| Lost scanning per year, Class A | 4 | hours | OR-7 | DOWN\_A |
| Lost scanning per year, Class B | 8 | hours | OR-7 | DOWN\_B |
| Lost scanning per year, Class C | 24 | hours | OR-7 | DOWN\_C |
| February 24 constraints |   |   |   |   |
| Value | Amount | Unit | Source | Name in formulas |
| Circuit | 20 | A | F-1 | AMPS |
| Voltage | 120 | V | F-1 | VOLTS |
| Continuous load limit | 0.8 | share of breaker | F-1 | CONT |
| Load limit per circuit | 1920 | W | F-1 | W\_CCT |
| MDF circuits, Class A | 2 | each | F-1 | CCT\_A |
| MDF circuits, Class B and C | 1 | each | F-1 | CCT\_BC |
| Cable limit | 295 | ft | F-2 | CABLE |
| Allowance for rise, drop and routing | 60 | ft | F-2 | ALLOW |
| Reach along the dock from a room | 235 | ft | F-2 | REACH |
| MDF exhaust, Class A | 12000 | BTU/h | F-4 | BTU\_A |

… (72 more rows in the original file)

**Sheet: Prices**

| Approved infrastructure equipment, Q1 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from approved\_equipment\_2026Q1.xlsx. Prices are valid 1 January to 30 September 2026, delivered. The last four columns check each item used against the air where it sits. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Type | Description | Capacity | Base load, W | Power | Operating temp, °F | Price, USD | Rated low, °F | Rated high, °F | Where it sits | Air low, °F | Air high, °F | Fits the air? |
| SW-48P | Access switch | 48 x 1G PoE+, 4 x 10G uplink | 740 W PoE budget | 92 | 120 V | 32 to 113 | 4150 | 32 | 113 | MDF | 60 | 85 | OK |
| SW-24P | Access switch | 24 x 1G PoE+, 4 x 10G uplink | 370 W PoE budget | 58 | 120 V | 32 to 113 | 2480 | 32 | 113 | IDF enclosure | 40 | 100 | OK |
| SW-12X | Access switch, hardened | 12 x 1G PoE+, 2 x 10G uplink | 240 W PoE budget | 40 | 120 V | -40 to 158 | 3900 | -40 | 158 | Not used |   |   |   |
| SW-24F | Core switch | 24 x 10G SFP+ | No PoE | 140 | 120 V | 32 to 113 | 6800 | 32 | 113 | MDF | 60 | 85 | OK |
| GW-200 | WAN gateway | Two circuits plus cellular | 200 Mbps encrypted | 38 | 120 V | 32 to 104 | 1450 | 32 | 104 | MDF | 60 | 85 | OK |
| GW-500 | WAN gateway | Two circuits plus cellular | 500 Mbps encrypted | 62 | 120 V | 32 to 104 | 3200 | 32 | 104 | Not used |   |   |   |
| CELL-5G | Cellular adapter | 5G/LTE with roof antenna |   | 14 | PoE or 12 V | -22 to 140 | 980 | -22 | 140 | MDF | 60 | 85 | OK |
| EH-S | Edge host | 16 core, 64 GB, 2 x 960 GB mirrored | 120 sessions | 165 | 120 V | 41 to 95 | 4600 | 41 | 95 | MDF | 60 | 85 | OK |
| EH-M | Edge host | 32 core, 128 GB, 2 x 1.92 TB mirrored | 300 sessions | 290 | 120 V | 41 to 95 | 9800 | 41 | 95 | MDF | 60 | 85 | OK |
| NV-32 | Camera recorder | 36 TB usable | 32 cameras | 110 | 120 V | 41 to 95 | 3400 | 41 | 95 | MDF | 60 | 85 | OK |
| NV-64 | Camera recorder | 72 TB usable | 64 cameras | 190 | 120 V | 41 to 95 | 6200 | 41 | 95 | MDF | 60 | 85 | OK |
| AP-D | Access point, dock or office | Wi-Fi 6E, 5 GHz and 6 GHz |   |   | PoE | -4 to 122 | 890 | -4 | 122 | Dock | 9 | 108 | OK |
| AP-Y | Access point, yard | Wi-Fi 6E, weatherproof |   |   | PoE | -40 to 149 | 1420 | -40 | 149 | Yard. No logged range; rated to -40 °F |   |   |   |
| UPS-2200 | UPS | 1,980 W output, 2U | Plug 5-20P |   | 120 V | 32 to 104 | 1890 | 32 | 104 | IDF enclosure | 40 | 100 | OK |
| UPS-3000 | UPS | 2,700 W output, 2U | Plug L5-30P |   | 120 V | 32 to 104 | 2350 | 32 | 104 | Not used |   |   |   |
| BAT-2200 | Battery module for UPS-2200 | Up to two per UPS |   |   |   | 32 to 104 | 940 | 32 | 104 | IDF enclosure | 40 | 100 | OK |
| ENC-D | Dock enclosure | NEMA 12, 24U, fan and 500 W heater | Holds 40 to 100 °F inside |   | 120 V | -20 to 115 | 3900 | -20 | 115 | Dock | 9 | 108 | OK |
| RK-24 | Rack, 24U | MDF |   |   |   |   | 1100 |   |   | MDF, no limit listed |   |   |   |
| RK-42 | Rack, 42U | MDF |   |   |   |   | 1700 |   |   | MDF, no limit listed |   |   |   |
| UPS-2200 runtime, minutes, batteries at end of service life, 77 °F |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, W | UPS alone | 1 module | 2 modules |   |   |   |   |   |   |   |   |   |   |
| 400 | 42 | 120 | 205 |   |   |   |   |   |   |   |   |   |   |
| 800 | 18 | 55 | 98 |   |   |   |   |   |   |   |   |   |   |
| 1200 | 10 | 33 | 60 |   |   |   |   |   |   |   |   |   |   |
| 1600 | 6 | 22 | 42 |   |   |   |   |   |   |   |   |   |   |
| 1980 | 4 | 16 | 31 |   |   |   |   |   |   |   |   |   |   |
| Formulas use the next load up, as the maker allows. The enclosure can fall to 40 °F inside, where batteries give less than at 77 °F. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Profile**

| Service center profile, February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from service\_center\_profile\_2026-02.xlsx. Device, seat and scan counts are the 2027 plan. Shamokin Dam (SMD) stays in this source list only; OR-12 leaves it out of Rev 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | City | State | Function | Rev 3 class | Doors today | Doors 2027 | Dock length ft (2027) | Own / lease | Year opened | Generator | Handhelds in use, peak shift | Forklift tablets | Office seats | IP phones | Label and document printers |
| ALB | Albany | NY | EOL | B | 82 | 82 | 508 | Own | 1983 | N | 49 | 21 | 31 | 37 | 11 |
| ALT | Duncansville | PA | EOL | B | 60 | 60 | 382 | Own | 1967 | N | 37 | 16 | 25 | 30 | 9 |
| ASH | Ashland | VA | BB | A | 118 | 118 | 728 | Own | 1994 | Y | 71 | 35 | 49 | 57 | 14 |
| BEC | Beckley | WV | EOL | C | 20 | 20 | 136 | Own | 1991 | N | 13 | 5 | 14 | 17 | 5 |
| BEN | Bensalem | PA | EOL | A | 112 | 112 | 690 | Own | 2005 | Y | 67 | 30 | 39 | 47 | 14 |
| BNG | Binghamton | NY | EOL | B | 40 | 40 | 260 | Own | 1984 | N | 24 | 11 | 19 | 23 | 7 |
| BRD | Bradford | PA | EOL | C | 22 | 22 | 280 | Own | 1993 | N | 14 | 6 | 14 | 17 | 5 |
| BTH | Bethlehem | PA | EOL | B | 92 | 104 | 646 | Lease | 1971 | N | 62 | 28 | 36 | 43 | 13 |
| BTL | Brattleboro | VT | EOL |   | 0 | 24 | 162 | Lease | 2026 | N | 15 | 6 | 14 | 17 | 5 |
| BUF | Cheektowaga | NY | EOL | B | 100 | 100 | 616 | Own | 1997 | Y | 59 | 26 | 36 | 43 | 12 |
| CAR | Carlisle | PA | BB | A | 214 | 222 | 1352 | Own | 1980 | Y | 130 | 67 | 83 | 96 | 24 |
| CHS | Chesapeake | VA | EOL | B | 66 | 66 | 416 | Own | 1984 | N | 39 | 18 | 27 | 32 | 9 |
| CHW | South Charleston | WV | EOL | B | 58 | 58 | 370 | Own | 1965 | N | 34 | 15 | 24 | 29 | 9 |
| CLR | Clearfield | PA | EOL | C | 36 | 36 | 232 | Own | 1964 | N | 22 | 10 | 18 | 22 | 6 |
| CMB | Cumberland | MD | EOL | C | 22 | 22 | 156 | Own | 2007 | N | 14 | 6 | 14 | 17 | 5 |
| CRN | Cranberry Twp | PA | BB | A | 146 | 146 | 894 | Own | 2009 | Y | 87 | 43 | 58 | 67 | 17 |
| DAY | Dayton | OH | EOL | B | 74 | 74 | 460 | Own | 2001 | N | 44 | 20 | 28 | 34 | 10 |
| DOV | Dover | DE | EOL | C | 28 | 28 | 192 | Lease | 1977 | N | 18 | 7 | 15 | 18 | 6 |
| ELM | Horseheads | NY | EOL | C | 34 | 34 | 228 | Own | 1993 | N | 21 | 9 | 18 | 22 | 6 |
| ELZ | Elizabeth | NJ | EOL | A | 104 | 104 | 648 | Lease | 1974 | Y | 61 | 28 | 38 | 45 | 13 |
| ERI | Erie | PA | EOL | B | 56 | 56 | 360 | Own | 1978 | N | 33 | 15 | 23 | 28 | 8 |
| ESY | East Syracuse | NY | BB | A | 132 | 132 | 810 | Own | 1970 | Y | 77 | 39 | 54 | 63 | 16 |
| FRD | Frederick | MD | EOL | B | 44 | 48 | 304 | Lease | 1983 | N | 29 | 13 | 21 | 25 | 8 |
| GRB | Greensburg | PA | EOL | B | 44 | 44 | 280 | Own | 1991 | N | 27 | 11 | 20 | 24 | 7 |
| GRV | Grove City | OH | BB | A | 180 | 180 | 1102 | Own | 1995 | Y | 108 | 53 | 71 | 82 | 20 |
| HAR | Harrisonburg | VA | EOL | B | 50 | 50 | 316 | Own | 1968 | N | 30 | 13 | 22 | 26 | 8 |
| HAZ | Hazleton | PA | EOL | C | 30 | 30 | 200 | Own | 1981 | N | 19 | 8 | 16 | 20 | 6 |
| HGR | Hagerstown | MD | BB | A | 152 | 152 | 932 | Own | 2002 | Y | 87 | 46 | 61 | 71 | 17 |
| JMT | Falconer | NY | EOL | C | 26 | 26 | 176 | Own | 1994 | N | 17 | 7 | 15 | 18 | 5 |
| KEE | Keene | NH | EOL | C | 20 | 20 | 144 | Lease | 1990 | N | 13 | 5 | 13 | 16 | 5 |
| LAN | Lansdowne | MD | EOL | A | 102 | 102 | 628 | Own | 2007 | Y | 61 | 26 | 37 | 44 | 13 |
| LIM | Lima | OH | EOL | C | 32 | 32 | 210 | Own | 2002 | N | 21 | 8 | 17 | 21 | 6 |
| LNC | Lancaster | PA | EOL | B | 52 | 52 | 328 | Own | 2001 | N | 30 | 14 | 22 | 27 | 8 |
| LYN | Lynchburg | VA | EOL | C | 26 | 26 | 178 | Own | 1992 | N | 16 | 7 | 15 | 18 | 5 |
| MAN | Manassas | VA | EOL | B | 52 | 52 | 334 | Lease | 2003 | N | 30 | 14 | 23 | 28 | 8 |
| MGT | Morgantown | WV | EOL | C | 34 | 34 | 228 | Lease | 1967 | N | 22 | 9 | 17 | 21 | 6 |
| MIL | Milton | PA | BB | B | 88 | 88 | 550 | Own | 1975 | Y | 51 | 26 | 39 | 45 | 11 |
| MLR | Milroy | PA | BB | A | 164 | 164 | 1000 | Own | 1979 | Y | 97 | 49 | 64 | 74 | 19 |
| MTV | Montville | CT | EOL | B | 42 | 34 | 220 | Lease | 1974 | N | 21 | 9 | 18 | 22 | 6 |
| NBG | Newburgh | NY | EOL | B | 68 | 68 | 426 | Lease | 1999 | N | 40 | 18 | 28 | 33 | 9 |
| NCH | Nicholasville | KY | EOL |   | 0 | 60 | 376 | Lease | 2026 | N | 36 | 16 | 25 | 30 | 9 |
| NHV | North Haven | CT | EOL | B | 78 | 78 | 486 | Lease | 1991 | N | 45 | 20 | 30 | 36 | 10 |
| NWC | New Castle | DE | EOL | B | 90 | 90 | 560 | Lease | 2008 | N | 53 | 24 | 33 | 39 | 12 |
| PKB | Parkersburg | WV | EOL | C | 24 | 24 | 168 | Own | 1999 | N | 16 | 6 | 14 | 17 | 5 |
| PLT | Plattsburgh | NY | EOL | C | 26 | 26 | 172 | Own | 1965 | N | 17 | 7 | 15 | 18 | 5 |
| RCH | Richfield | OH | EOL | B | 96 | 108 | 664 | Own | 2015 | N | 63 | 28 | 39 | 46 | 13 |
| RDG | Reading | PA | EOL | B | 70 | 70 | 436 | Own | 2007 | N | 41 | 18 | 28 | 34 | 10 |
| ROA | Roanoke | VA | EOL | B | 84 | 84 | 524 | Own | 1965 | N | 49 | 22 | 31 | 37 | 11 |
| ROC | Henrietta | NY | EOL | B | 72 | 72 | 452 | Own | 1994 | N | 42 | 19 | 28 | 34 | 10 |
| SAL | Salisbury | MD | EOL | C | 36 | 36 | 232 | Own | 2012 | N | 23 | 9 | 18 | 22 | 6 |
| SCR | Dunmore | PA | EOL | B | 76 | 76 | 478 | Own | 1980 | N | 45 | 20 | 29 | 35 | 10 |
| SMD | Shamokin Dam | PA | EOL | C | 18 | 0 |   | Lease | 1994 | N |   |   |   |   |   |
| SPL | South Plainfield | NJ | BB | A | 128 | 140 | 856 | Lease | 1975 | Y | 84 | 41 | 58 | 67 | 16 |
| STR | East Stroudsburg | PA | EOL | C | 18 | 18 | 132 | Lease | 1964 | N | 12 | 5 | 12 | 15 | 5 |
| TOL | Toledo | OH | EOL | B | 80 | 80 | 504 | Own | 1978 | N | 47 | 20 | 30 | 36 | 11 |
| UTC | Utica | NY | EOL | B | 46 | 46 | 300 | Own | 2007 | N | 27 | 12 | 21 | 25 | 7 |
| VIN | Vineland | NJ | EOL | B | 42 | 42 | 272 | Own | 1977 | N | 26 | 11 | 19 | 23 | 7 |

… (8 more rows and more columns in the original file)

**Sheet: Incidents**

| Terminal incidents, 2025, replayed against Rev 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First eight columns copied from terminal\_incidents\_2025.csv. The rest works out how long the dock would have stopped with Rev 4 in place. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Terminal | Cause | Description | Start | Restored | Backup carried site | Dock scanning stopped | Minutes | Class | Generator | Lost in 2025, min | Lost with Rev 4, min |
| INC041265 | ELZ | CKT | Primary circuit down, carrier equipment failed | 2025-01-04 08:33 | 2025-01-04 12:59 | Y | N | 266 | A | Y | 0 | 0 |
| INC041270 | ROC | HOST | Edge host memory fault | 2025-01-04 10:29 | 2025-01-04 17:40 |   | Y | 431 | B | N | 431 | 5 |
| INC041330 | CHW | APP | DockLink service stopped, restarted | 2025-01-06 10:35 | 2025-01-06 11:09 |   | Y | 34 | B | N | 34 | 34 |
| INC041348 | JMT | CKT | Primary circuit down, storm damage | 2025-01-07 15:55 | 2025-01-07 16:52 | none | N | 57 | C | N | 0 | 0 |
| INC041360 | SPL | PWR | Utility power lost, storm | 2025-01-08 08:08 | 2025-01-08 08:16 |   | N | 8 | A | Y | 0 | 0 |
| INC041366 | MGT | CKT | Primary circuit down, storm damage | 2025-01-09 19:21 | 2025-01-09 22:52 | Y | N | 211 | C | N | 0 | 0 |
| INC041386 | LIM | PWR | Utility power lost, crew work | 2025-01-11 23:48 | 2025-01-12 01:02 |   | Y | 74 | C | N | 74 | 44 |
| INC041418 | CHW | CKT | Primary circuit down, carrier fault | 2025-01-13 23:31 | 2025-01-14 00:30 | N | N | 59 | B | N | 0 | 0 |
| INC041431 | MIL | HOST | Edge host disk failed | 2025-01-17 08:19 | 2025-01-18 10:29 |   | Y | 1570 | A | Y | 1570 | 5 |
| INC041439 | BEN | CKT | Primary circuit down, fiber cut | 2025-01-19 09:27 | 2025-01-19 10:17 | Y | N | 50 | A | Y | 0 | 0 |
| INC041468 | WRC | SW | Dock IDF switch shut down, cold | 2025-01-19 20:42 | 2025-01-20 15:26 |   | Y | 1124 | B | N | 1124 | 0 |
| INC041505 | NWC | HOST | Edge host would not boot, replaced | 2025-01-22 09:47 | 2025-01-22 19:14 |   | Y | 567 | B | N | 567 | 5 |
| INC041513 | WRC | CKT | Primary circuit down, no cause given by carrier | 2025-01-23 15:29 | 2025-01-23 15:45 | Y | N | 16 | B | N | 0 | 0 |
| INC041542 | BTH | HOST | Edge host memory fault | 2025-01-26 07:29 | 2025-01-27 05:34 |   | Y | 1325 | A | N | 1325 | 5 |
| INC041545 | GRV | CKT | Primary circuit down, no cause given by carrier | 2025-01-28 20:23 | 2025-01-29 02:22 | Y | N | 359 | A | Y | 0 | 0 |
| INC041559 | RDG | CKT | Primary circuit down, fiber cut | 2025-01-28 23:46 | 2025-01-29 08:27 | Y | N | 521 | B | N | 0 | 0 |
| INC041605 | WLM | SW | Dock IDF switch shut down, cold | 2025-02-01 10:38 | 2025-02-02 00:06 |   | Y | 808 | B | N | 808 | 0 |
| INC041646 | RDG | CKT | Primary circuit down, fiber cut | 2025-02-05 02:32 | 2025-02-05 06:23 | N | Y | 231 | B | N | 231 | 0 |
| INC041666 | WRC | SW | Dock IDF switch shut down, cold | 2025-02-05 10:58 | 2025-02-05 21:52 |   | Y | 654 | B | N | 654 | 0 |
| INC041715 | ALT | CKT | Primary circuit down, storm damage | 2025-02-06 17:06 | 2025-02-06 21:39 | N | Y | 273 | B | N | 273 | 0 |
| INC041740 | CHS | CKT | Primary circuit down, carrier fault | 2025-02-09 21:26 | 2025-02-09 23:40 | Y | N | 134 | B | N | 0 | 0 |
| INC041750 | SCR | HOST | Edge host would not boot, replaced | 2025-02-11 10:28 | 2025-02-11 18:14 |   | Y | 466 | B | N | 466 | 5 |
| INC041773 | ZAN | PWR | Breaker tripped in electrical room | 2025-02-12 11:51 | 2025-02-12 12:04 |   | N | 13 | C | N | 0 | 0 |
| INC041798 | ERI | PWR | Breaker tripped in electrical room | 2025-02-14 06:55 | 2025-02-14 07:23 |   | Y | 28 | B | N | 28 | 0 |
| INC041854 | ROC | PWR | Breaker tripped in electrical room | 2025-02-14 22:45 | 2025-02-14 23:16 |   | Y | 31 | B | N | 31 | 1 |
| INC041912 | WLM | CKT | Primary circuit down, carrier equipment failed | 2025-02-16 12:59 | 2025-02-16 14:07 | none | N | 68 | B | N | 0 | 0 |
| INC041971 | LAN | GW | WAN gateway hung, restarted on site | 2025-02-18 10:57 | 2025-02-18 17:23 |   | Y | 386 | A | Y | 386 | 0 |
| INC041998 | ESY | CKT | Primary circuit down, carrier equipment failed | 2025-02-20 02:03 | 2025-02-20 04:14 | N | Y | 131 | A | Y | 131 | 0 |
| INC042034 | NHV | CKT | Primary circuit down, carrier equipment failed | 2025-02-22 23:37 | 2025-02-23 03:03 | Y | N | 206 | B | N | 0 | 0 |
| INC042046 | MGT | CKT | Primary circuit down, no cause given by carrier | 2025-02-24 04:37 | 2025-02-24 06:09 | Y | N | 92 | C | N | 0 | 0 |
| INC042087 | ESY | PWR | Breaker tripped in electrical room | 2025-03-01 08:39 | 2025-03-01 08:51 |   | N | 12 | A | Y | 0 | 2 |
| INC042110 | HAR | HOST | Edge host memory fault | 2025-03-05 02:43 | 2025-03-05 10:03 |   | Y | 440 | B | N | 440 | 5 |
| INC042159 | SAL | PWR | Utility power lost | 2025-03-05 06:30 | 2025-03-05 06:48 |   | Y | 18 | C | N | 18 | 0 |
| INC042182 | PKB | AP | Access point knocked off mount | 2025-03-05 13:50 | 2025-03-07 06:53 |   | N | 2463 | C | N | 0 | 0 |
| INC042243 | CHS | AP | Access point knocked off mount | 2025-03-11 16:52 | 2025-03-13 22:56 |   | N | 3244 | B | N | 0 | 0 |
| INC042247 | ZAN | CKT | Primary circuit down, no cause given by carrier | 2025-03-12 15:08 | 2025-03-12 15:26 | none | N | 18 | C | N | 0 | 0 |
| INC042277 | JMT | GW | WAN gateway failed, replaced | 2025-03-14 11:46 | 2025-03-14 17:44 |   | Y | 358 | C | N | 358 | 0 |
| INC042317 | WLM | CKT | Primary circuit down, storm damage | 2025-03-19 05:29 | 2025-03-19 06:45 | none | N | 76 | B | N | 0 | 0 |
| INC042363 | CLR | CKT | Primary circuit down, carrier fault | 2025-03-29 08:19 | 2025-03-29 08:43 | N | N | 24 | C | N | 0 | 0 |
| INC042414 | WRC | GW | WAN gateway hung, restarted on site | 2025-03-29 12:19 | 2025-03-29 21:00 |   | Y | 521 | B | N | 521 | 0 |
| INC042448 | RCH | APP | DockLink login errors after update | 2025-03-31 21:16 | 2025-03-31 23:09 |   | Y | 113 | A | N | 113 | 113 |
| INC042455 | WLM | CKT | Primary circuit down, carrier equipment failed | 2025-04-12 14:28 | 2025-04-12 18:03 | none | Y | 215 | B | N | 215 | 0 |
| INC042474 | DOV | CKT | Primary circuit down, carrier fault | 2025-04-14 05:24 | 2025-04-14 06:12 | none | N | 48 | C | N | 0 | 0 |
| INC042533 | ERI | PWR | Breaker tripped in electrical room | 2025-04-14 08:42 | 2025-04-14 08:58 |   | Y | 16 | B | N | 16 | 0 |
| INC042562 | YNG | SW | Access switch failed, replaced | 2025-04-15 05:24 | 2025-04-15 20:02 |   | Y | 878 | B | N | 878 | 0 |
| INC042570 | ZAN | AP | Access point dropping clients | 2025-04-15 14:48 | 2025-04-16 07:06 |   | N | 978 | C | N | 0 | 0 |
| INC042628 | ALB | PWR | Utility power lost | 2025-04-17 06:54 | 2025-04-17 07:22 |   | Y | 28 | B | N | 28 | 0 |
| INC042675 | ERI | CKT | Primary circuit down, carrier equipment failed | 2025-04-18 01:28 | 2025-04-18 06:37 | Y | N | 309 | B | N | 0 | 0 |
| INC042728 | LYN | GW | WAN gateway failed, replaced | 2025-04-19 13:38 | 2025-04-20 01:23 |   | Y | 705 | C | N | 705 | 0 |
| INC042781 | WSP | CKT | Primary circuit down, no cause given by carrier | 2025-04-21 02:52 | 2025-04-21 05:38 | Y | N | 166 | B | N | 0 | 0 |
| INC042802 | DAY | PWR | Utility power lost, storm | 2025-04-23 21:20 | 2025-04-23 23:50 |   | Y | 150 | B | N | 150 | 120 |
| INC042837 | MLR | HOST | Edge host disk failed | 2025-04-24 15:50 | 2025-04-25 11:55 |   | N | 1205 | A | Y | 0 | 5 |
| INC042858 | YNG | GW | WAN gateway failed, replaced | 2025-04-26 10:15 | 2025-04-27 01:51 |   | Y | 936 | B | N | 936 | 0 |
| INC042896 | DOV | PWR | Utility power lost | 2025-04-26 11:26 | 2025-04-26 11:44 |   | Y | 18 | C | N | 18 | 0 |
| INC042931 | CAR | HOST | Edge host disk failed | 2025-04-27 05:28 | 2025-04-27 19:41 |   | N | 853 | A | Y | 0 | 5 |
| INC042977 | WRC | AP | Access point dead, replaced | 2025-04-28 16:11 | 2025-04-29 12:22 |   | N | 1211 | B | N | 0 | 0 |
| INC042986 | PLT | CKT | Primary circuit down, carrier equipment failed | 2025-04-28 18:33 | 2025-04-28 19:14 | N | N | 41 | C | N | 0 | 0 |

… (133 more rows in the original file)

**Sheet: Trace**

| Trace: every requirement, constraint and waiver to its Rev 4 clause |   |   |   |
|---|---|---|---|
| The standard traces each clause to its source. This sheet runs the other way, to show nothing was left out. |   |   |   |
| Source | What it asks | Rev 4 clause | Shown in this workbook |
| OR-1 | Three classes, every breakbulk Class A, 2027 doors | 3.1 to 3.3, 3.5, Appendix B | Terminals |
| OR-2 | Answer in 1 second, 95 of 100, nose of trailer | 7.1, 7.6, 8.4, 11.4 | Planning, doors per dock access point |
| OR-3 | Scan with no circuit, 19 of 20 outages | 8.2, 8.10 | Outages, top |
| OR-4 | No scan lost; everything waiting reaches Milroy in 60 minutes | 6.11, 6.12, 8.8, 8.9, 11.4 | Class values, OR-4 check |
| OR-5 | Single failures; Class C replacement in 4 hours | 7.10 to 7.13, 8.1, 8.6, 10.7, 10.8 | Build check, Reference builds |
| OR-6 | 30 minutes with no generator, 10 with one | 5.2 | Build check, runtime |
| OR-7 | Lost scanning 4 / 8 / 24 hours a year | 5.7, 10.10, 10.12 | Outages, replay |
| OR-8 | Planned work windows | 6.13, 10.2, 10.11, 10.12 |   |
| OR-9 | Backup circuit everywhere, what it carries | 6.3, 6.4, 6.7 to 6.10, 6.13 | Terminals, backup circuit |
| OR-10 | Scanning in the yard and at the gate | 7.7, 7.8 | Terminals, yard APs |
| OR-11 | Effective 1 July 2026, all by 31 December 2029 | 2.2, 2.5, 2.6 |   |
| OR-12 | Shamokin Dam left out | 2.7, Appendix B | 64 rows on Terminals |
| F-1 | Circuits, receptacles, 80% load | 5.1, 5.3, 5.6, 5.7 | Build check, circuit load |
| F-2 | MDF place, 60 ft allowance | 4.2, 4.3 | Terminals, IDFs |
| F-3 | Dock and MDF temperatures | 4.4, 4.6, 4.8 | Prices, last four columns |
| F-4 | MDF exhaust | 4.7 | Build check, heat |
| F-5 | Cable entries | 6.7 |   |
| S-1 | Six segments, deny unless listed | 9.1, 9.9 |   |
| S-2 | 802.1X and MAC authentication | 8.10, 9.5, 9.8 |   |
| S-3 | Patching 14 and 45 days | 9.7, 9.10 |   |
| S-4 | Recordings 30 days at 3 Mbps | 9.6, 9.13 | Terminals, recording storage |
| S-5 | Logs in 5 minutes, or later | 9.11, 9.12 |   |
| S-6 | Other Rev 3 security clauses stay | 9.2, 9.3, 9.4 |   |
| C-1, C-2 | Equipment ceilings | Not a clause. Checked here | Reference builds, Build check |
| P-1 | Anything needed in 4 hours is on the shelf | 10.7 |   |
| P-2 | Class C spares and one-page card | 8.1, 10.6, 10.9 | Reference builds, Class C |
| P-3 | Class A and B spares ship overnight | 7.13, 10.5 |   |
| Rule 1 | 70% of circuit rate | 6.2, 6.8 | Terminals, rate needed |
| Rule 2 | 25% spare ports | 7.3 | Terminals, ports |
| Rule 3 | Office access points | 7.9 | Terminals, office APs |
| Rule 4 | Yard access points | 7.7 | Terminals, yard APs |
| Rule 5 | Nearest room | 4.2 (rooms), 7.3 (ports per room) | Terminals, ports |
| Rule 6 | Scan and photo sizes, 24-hour copy | 6.11, 8.8, 8.9 | Terminals, after an outage |
| Rule 7 | Sessions, either host carries all | 8.7 | Terminals, sessions |
| Rule 8 | Most demanding terminal sets the value | 3.4, 7.3, 8.7, 9.13 | Class values |
| Circuit offers | Fiber at every terminal; MPLS ends 31 December 2026 | 6.1, 6.6 | Class values, primary circuit |
| Waivers on 5.3 | 8: HAR, MTV, RDG, FRD, DOV, KEE, WSP, MGT | 5.3 rewritten: the existing 20 A circuit is now the standard |   |
| Waivers on 6.1 | 6: WEL, BEC, NBG, JMT, HAR, MTV | 6.1 rewritten: fiber internet is now the standard |   |
| Waivers on 4.4 | 5: WTN, YRK, CAR, ESY, LNC | 4.4 rewritten for MDFs, 4.6 new for the dock wall |   |
| Waivers on 7.2 | 2: SPL, BUF. Under three | 7.2 kept. Waivers carried in 12.5 |   |
| Waiver on 9.5 | 1: ELZ. Under three, but S-2 changes the clause | 9.5 and 9.8 |   |
| Waiver on 10.2 | 1: HGR, closed. Under three, but OR-8 changes the clause | 10.2 |   |
