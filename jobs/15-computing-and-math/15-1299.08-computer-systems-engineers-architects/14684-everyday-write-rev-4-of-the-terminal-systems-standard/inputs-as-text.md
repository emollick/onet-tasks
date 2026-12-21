# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Rev4\_constraints\_meeting\_2026-02-24.docx

[Open the file](inputs/Rev4_constraints_meeting_2026-02-24.docx) · Word document, 38 KB

#### SIS-014 Rev 4: constraints meeting

Tuesday 24 February 2026, 10:00 to 11:15, Milroy conference room 2  
Present: Patrick Li, Arjun Yazzie, Doris Rice (Facilities), Fatima Okafor (Information Security), Daniel Abernathy (Finance), Piotr Welch (Field Support)  
Notes: Layla George, document control. Checked by all present, 26 February.

The points below are fixed for Rev 4. Cite them by number.

##### Facilities, Doris Rice

| **No.** | **Point**                                                                                                                                                                                                         |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| F-1     | Each equipment room has one dedicated 120 V, 20 A circuit with a 5-20R receptacle. Class A MDFs have two. No 30 A or 208 V circuits will be added before 2030. Load limit is 80% of the breaker, continuous.      |
| F-2     | The MDF is at the office end of the dock at every terminal. IDFs go on the dock wall anywhere along the dock. Allow 60 ft of every dock cable run for rise, drop and routing. That comes out of the 295 ft limit. |
| F-3     | Docks are not heated or cooled and will not be. Logged range on the dock wall is 9 °F to 108 °F. MDF rooms hold 60 to 85 °F.                                                                                      |
| F-4     | MDF exhaust removes 12,000 BTU/h at Class A and 6,000 BTU/h at Class B and C.                                                                                                                                     |
| F-5     | Class A buildings have two separate cable entries from the street. Class B and C have one.                                                                                                                        |

##### Information Security, Fatima Okafor

| **No.** | **Point**                                                                                                                                                                                                |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S-1     | Six segments: dock devices, office, voice, cameras, kiosks and printers, management. Traffic between segments is denied unless listed.                                                                   |
| S-2     | 802.1X with device certificates on wireless and on office ports. Kiosks, printers, time clocks, cameras and dimensioners cannot do it. They may use MAC authentication, but only into their own segment. |
| S-3     | Critical patches within 14 days of release. All others within 45 days.                                                                                                                                   |
| S-4     | Camera recordings kept 30 days. Cameras record at 3 Mbps around the clock.                                                                                                                               |
| S-5     | Security logs reach the Milroy log server within 5 minutes. They wait on site and follow later if the circuit is down.                                                                                   |
| S-6     | All other Rev 3 security clauses stay.                                                                                                                                                                   |

##### Finance, Daniel Abernathy

| **No.** | **Point**                                                                                                                                                                                                                                                                           |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C-1     | Equipment ceiling per terminal: Class A \$110,000, Class B \$57,500, Class C \$44,000. Add \$16,500 for each IDF the dock length requires.                                                                                                                                          |
| C-2     | The ceiling covers racks, enclosures, switches, gateways, cellular adapters, edge hosts, camera recorders, access points, UPS units, batteries and on-site spares, at approved list prices. End devices, cabling, electrical work and monthly circuit charges are in other budgets. |

##### Field Support, Piotr Welch

| **No.** | **Point**                                                                                                                                                                          |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P-1     | Eleven technicians cover all terminals. The far Class C sites are up to 5 hours by road. Anything that has to be back inside 4 hours there has to be a spare already on the shelf. |
| P-2     | Each Class C site keeps one configured switch, one configured gateway and one configured edge host as spares. A dock lead has to be able to swap them from a one-page card.        |
| P-3     | Class A and B spares ship overnight from Milroy. None are kept on site.                                                                                                            |

## SIS-014\_Rev3\_Service\_Center\_Systems\_Standard.docx

[Open the file](inputs/SIS-014_Rev3_Service_Center_Systems_Standard.docx) · Word document, 41 KB

| **Document** | **Revision** | **Approved**                  | **Owner**                  |
|--------------|--------------|-------------------------------|----------------------------|
| SIS-014      | 3            | 14 June 2019, Standards Board | Infrastructure Engineering |

| **Rev** | **Date**          | **What changed**                                                          |
|---------|-------------------|---------------------------------------------------------------------------|
| 1       | 9 March 2009      | First issue.                                                              |
| 2       | 22 September 2014 | Added wireless. Frame relay removed.                                      |
| 3       | 14 June 2019      | Site classes A, B and C. Edge host added for DockLink. MPLS on all sites. |

#### 1 Purpose

This standard sets the minimum systems provision for every service center: rooms, power, circuits, network, edge computing, security and support. Terminal Operations and Facilities plan and budget from it.

#### 2 Scope

| **Clause** | **Requirement**                                                                                                                                     | **Verify** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 2.1        | This standard applies to every service center that Seven Mountains owns or leases.                                                                  | I          |
| 2.2        | It applies to new service centers from the effective date, and to existing ones at their next refresh.                                              | I          |
| 2.3        | Corporate offices, the Milroy data center and tractor equipment are outside this standard.                                                          | I          |
| 2.4        | Handhelds, tablets, phones, cameras and other end devices are outside this standard. The ports, power and circuit capacity they need are inside it. | I          |

“Shall” marks a requirement. “Should” marks advice. Each clause holds one requirement that can be checked. Verify codes: I inspection, T test on site, A analysis or calculation, R record or log.

#### 3 Definitions and site classes

| **Term**          | **Meaning**                                                                                         |
|-------------------|-----------------------------------------------------------------------------------------------------|
| Breakbulk (BB)    | A service center that sorts freight between other service centers.                                  |
| End of line (EOL) | A service center that picks up and delivers only.                                                   |
| MDF               | Main equipment room, at the office end of the dock.                                                 |
| IDF               | Equipment cabinet on the dock wall, fed from the MDF.                                               |
| DockLink          | The dock scanning and load planning system.                                                         |
| Edge host         | The server at the service center that runs DockLink and holds scans until the data center has them. |

| **Clause** | **Requirement**                                                                           | **Verify** |
|------------|-------------------------------------------------------------------------------------------|------------|
| 3.1        | A service center with more than 100 doors shall be Class A.                               | I          |
| 3.2        | A service center with 40 to 100 doors shall be Class B.                                   | I          |
| 3.3        | A service center with fewer than 40 doors shall be Class C.                               | I          |
| 3.4        | The values in Appendix A shall be set by the most demanding service center in each class. | A          |

#### 4 Equipment rooms

| **Clause** | **Requirement**                                                                        | **Verify** |
|------------|----------------------------------------------------------------------------------------|------------|
| 4.1        | Each service center shall have one MDF, locked, with no water lines overhead.          | I          |
| 4.2        | Each service center shall have one IDF for every 60 doors above the first 60.          | I          |
| 4.3        | No horizontal cable run shall be longer than 295 ft (90 m) from patch panel to outlet. | T          |
| 4.4        | Every MDF and IDF shall be held between 64 and 75 °F all year.                         | R          |
| 4.5        | Every rack, cabinet, switch port and cable shall be labelled to SIS-003.               | I          |

#### 5 Power

| **Clause** | **Requirement**                                                                                 | **Verify** |
|------------|-------------------------------------------------------------------------------------------------|------------|
| 5.1        | Each MDF and IDF shall have its own dedicated circuit.                                          | I          |
| 5.2        | The UPS shall carry the full room load for at least 15 minutes.                                 | T          |
| 5.3        | Every MDF and IDF shall have a 3,000 VA UPS on a 120 V, 30 A circuit with an L5-30R receptacle. | I          |
| 5.4        | UPS batteries shall be replaced at four years or at a failed self-test, whichever comes first.  | R          |
| 5.5        | Where the service center has a generator, every MDF and IDF circuit shall be on it.             | I          |

#### 6 Wide area circuits

| **Clause** | **Requirement**                                                                | **Verify** |
|------------|--------------------------------------------------------------------------------|------------|
| 6.1        | The primary circuit shall be MPLS from the corporate carrier.                  | I          |
| 6.2        | The primary circuit rate shall be at least the value in Appendix A.            | I          |
| 6.3        | Class A and Class B shall have a backup circuit of a different type.           | I          |
| 6.4        | Traffic shall move to the backup within 5 minutes of the primary failing.      | T          |
| 6.5        | All traffic between a service center and Milroy shall be encrypted to SIS-006. | I          |

#### 7 Local network and wireless

| **Clause** | **Requirement**                                                                   | **Verify** |
|------------|-----------------------------------------------------------------------------------|------------|
| 7.1        | The dock shall have at least one access point for every 15 doors.                 | I          |
| 7.2        | Dock access points shall be mounted at 26 ft or higher.                           | I          |
| 7.3        | Access switches shall have at least 20% of ports spare on the day of acceptance.  | I          |
| 7.4        | Access switches shall supply PoE to phones, cameras and access points.            | I          |
| 7.5        | Voice and DockLink traffic shall be marked and queued ahead of all other traffic. | T          |

#### 8 Edge computing

| **Clause** | **Requirement**                                                        | **Verify** |
|------------|------------------------------------------------------------------------|------------|
| 8.1        | Class A shall have two edge hosts. Class B and Class C shall have one. | I          |
| 8.2        | DockLink shall keep scanning for at least 2 hours with no circuit.     | T          |
| 8.3        | Edge host disks shall be mirrored.                                     | I          |
| 8.4        | The edge host shall answer a scan within 2 seconds.                    | T          |
| 8.5        | Edge host clocks shall be within 1 second of the data center clock.    | R          |

#### 9 Security

| **Clause** | **Requirement**                                                                   | **Verify** |
|------------|-----------------------------------------------------------------------------------|------------|
| 9.1        | Dock devices, office devices, voice and cameras shall be on separate segments.    | I          |
| 9.2        | No service center system shall accept a connection that starts from the internet. | T          |
| 9.3        | Edge host disks shall be encrypted.                                               | I          |
| 9.4        | Administrator access shall use named accounts with multifactor authentication.    | I          |
| 9.5        | Every device on a wired or wireless port shall authenticate with 802.1X.          | T          |
| 9.6        | Camera recordings shall be kept for 14 days.                                      | R          |
| 9.7        | Critical security patches shall be installed within 30 days of release.           | R          |

#### 10 Operation and support

| **Clause** | **Requirement**                                                                                         | **Verify** |
|------------|---------------------------------------------------------------------------------------------------------|------------|
| 10.1       | Switches, gateways, edge hosts, UPS units and access points shall report to the Milroy operations desk. | T          |
| 10.2       | Planned work shall be done between 06:00 and 12:00 on Sunday.                                           | R          |
| 10.3       | Equipment shall be chosen from the approved infrastructure equipment list.                              | I          |
| 10.4       | A current site drawing and equipment record shall be kept in the asset system.                          | R          |
| 10.5       | Edge hosts, switches and gateways shall be covered by next business day replacement.                    | R          |

#### 11 Acceptance

| **Clause** | **Requirement**                                                                              | **Verify** |
|------------|----------------------------------------------------------------------------------------------|------------|
| 11.1       | A new or refreshed service center shall pass every clause marked I or T before it goes live. | R          |
| 11.2       | The acceptance record shall be signed by Field Support and the service center manager.       | R          |
| 11.3       | A failed clause shall be fixed or waived before go-live.                                     | R          |

#### 12 Waivers

| **Clause** | **Requirement**                                                                     | **Verify** |
|------------|-------------------------------------------------------------------------------------|------------|
| 12.1       | A waiver shall name the service center, the clause, the reason and the expiry date. | R          |
| 12.2       | The Director of Infrastructure Engineering shall approve every waiver.              | R          |
| 12.3       | No waiver shall run longer than three years without renewal.                        | R          |

#### Appendix A Minimum values by class

| **Measure**                     | **Clause** | **Class A**             | **Class B**             | **Class C**    |
|---------------------------------|------------|-------------------------|-------------------------|----------------|
| IDFs                            | 4.2        | 1 per 60 doors above 60 | 1 per 60 doors above 60 | 0              |
| UPS runtime, minutes            | 5.2        | 15                      | 15                      | 15             |
| Primary circuit, Mbps           | 6.2        | 50                      | 20                      | 10             |
| Backup circuit                  | 6.3        | Broadband 100/20        | LTE                     | None           |
| Dock access points              | 7.1        | 1 per 15 doors          | 1 per 15 doors          | 1 per 15 doors |
| Wired switch ports              | 7.3        | 240                     | 96                      | 48             |
| Edge hosts                      | 8.1        | 2                       | 1                       | 1              |
| Scanning with no circuit, hours | 8.2        | 2                       | 2                       | 2              |

#### Appendix B Service centers by class

| **Class** | **Count** | **Service centers**                                                                                                                                       |
|-----------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| A         | 11        | ASH, BEN, CAR, CRN, ELZ, ESY, GRV, HGR, LAN, MLR, SPL                                                                                                     |
| B         | 31        | ALB, ALT, BNG, BTH, BUF, CHS, CHW, DAY, ERI, FRD, GRB, HAR, LNC, MAN, MIL, MTV, NBG, NHV, NWC, RCH, RDG, ROA, ROC, SCR, TOL, UTC, VIN, WRC, WSP, YNG, YRK |
| C         | 21        | BEC, BRD, CLR, CMB, DOV, ELM, HAZ, JMT, KEE, LIM, LYN, MGT, PKB, PLT, SAL, SMD, STR, WEL, WLM, WTN, ZAN                                                   |

## SIS-014\_Rev3\_waiver\_log.xlsx

[Open the file](inputs/SIS-014_Rev3_waiver_log.xlsx) · Excel workbook, 7 KB

**Sheet: Waivers**

| SIS-014 Rev 3 waiver log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by Infrastructure Engineering. Last entry 8 December 2025. |   |   |   |   |   |   |   |   |
| Waiver | Granted | Terminal | Rev 3 clause | Reason and what was allowed | Asked by | Approved by | Status | Expires |
| W-19-001 | 2019-08-19 | HAR | 5.3 | Electrical room has no capacity for a 30 A circuit. Use a 2,200 VA UPS on the existing 20 A circuit. | P. Welch | P. Li | Open | 2026-12-31 |
| W-19-002 | 2019-11-04 | WEL | 6.1 | Carrier has no MPLS at this address. Use fiber internet with a VPN. | P. Welch | P. Li | Open | 2026-12-31 |
| W-20-003 | 2020-02-24 | WTN | 4.4 | IDF is on the open dock. No way to cool or heat it. Reached 11 °F in January. | A. Yazzie | P. Li | Open | 2026-12-31 |
| W-20-004 | 2020-06-15 | MTV | 5.3 | Landlord refuses a new 30 A circuit. | P. Welch | P. Li | Open | 2026-12-31 |
| W-20-005 | 2020-09-08 | BEC | 6.1 | MPLS build quoted at 14 months. Use fiber internet with a VPN. | P. Welch | P. Li | Open | 2026-12-31 |
| W-21-006 | 2021-01-25 | RDG | 5.3 | No 30 A receptacle in the MDF. 20 A only. | A. Yazzie | P. Li | Open | 2026-12-31 |
| W-21-007 | 2021-04-12 | NBG | 6.1 | Carrier withdrew the MPLS quote. Use fiber internet with a VPN. | P. Welch | P. Li | Open | 2026-12-31 |
| W-21-008 | 2021-07-19 | YRK | 4.4 | IDF on the dock reached 104 °F. Facilities cannot add cooling. | P. Welch | P. Li | Open | 2026-12-31 |
| W-21-009 | 2021-10-11 | ELZ | 9.5 | Gate kiosk maker does not support 802.1X. MAC authentication into the kiosk segment. | A. Yazzie | P. Li | Open | 2026-12-31 |
| W-22-010 | 2022-03-07 | FRD | 5.3 | Leased building, 20 A circuits only. | P. Welch | P. Li | Open | 2026-12-31 |
| W-22-011 | 2022-05-16 | JMT | 6.1 | No MPLS at this address. Use fiber internet with a VPN. | P. Welch | P. Li | Open | 2026-12-31 |
| W-22-012 | 2022-08-22 | CAR | 4.4 | Dock IDFs 2 and 3 outside the range in summer and winter. | A. Yazzie | P. Li | Open | 2026-12-31 |
| W-22-013 | 2022-11-14 | DOV | 5.3 | Landlord refuses a new 30 A circuit. | P. Welch | P. Li | Open | 2026-12-31 |
| W-23-014 | 2023-02-06 | SPL | 7.2 | Access points mounted at 22 ft. Roof steel is too low for 26 ft. | P. Welch | P. Li | Open | 2026-12-31 |
| W-23-015 | 2023-06-26 | HAR | 6.1 | MPLS repair times too long. Moved to fiber internet with a VPN. | A. Yazzie | P. Li | Open | 2026-12-31 |
| W-23-016 | 2023-09-18 | KEE | 5.3 | 20 A circuits only. | P. Welch | P. Li | Open | 2026-12-31 |
| W-24-017 | 2024-01-29 | ESY | 4.4 | Dock IDF fell to 9 °F. Switch shut down twice. | P. Welch | P. Li | Open | 2027-12-31 |
| W-24-018 | 2024-04-15 | WSP | 5.3 | Electrical upgrade quoted at \$18,400. Keep the 20 A circuit. | A. Yazzie | P. Li | Open | 2027-12-31 |
| W-24-019 | 2024-08-05 | HGR | 10.2 | Maintenance window moved to Saturday 14:00 for peak season. | P. Welch | P. Li | Closed | 2024-12-31 |
| W-25-020 | 2025-02-17 | MTV | 6.1 | MPLS order refused, contract ending. Use fiber internet with a VPN. | P. Welch | P. Li | Open | 2028-12-31 |
| W-25-021 | 2025-05-12 | MGT | 5.3 | Landlord refuses a new 30 A circuit. | A. Yazzie | P. Li | Open | 2028-12-31 |
| W-25-022 | 2025-09-22 | BUF | 7.2 | Access points mounted at 20 ft under a low canopy. | P. Welch | P. Li | Open | 2028-12-31 |
| W-25-023 | 2025-12-08 | LNC | 4.4 | Dock IDF reached 106 °F in July. Same request as York. | P. Welch | P. Li | Open | 2028-12-31 |

## Terminal\_Operations\_requirements\_2026.pdf

[Open the file](inputs/Terminal_Operations_requirements_2026.pdf) · PDF, 4 KB

```
Seven Mountains Freight System, Inc.
Terminal Operations requirements for service center systems
From: Latoya Weber, Vice President, Terminal Operations
To: Patrick Li, Director, Infrastructure Engineering
Date: 5 March 2026
Reference: TO-2026-011, for SIS-014 Rev 4
These are the requirements for all 64 terminals we will run in 2027. They were agreed with the regional
operations directors on 3 March.
No.
Requirement
OR-1
Keep three classes. Class A is 100 doors or more, and every breakbulk whatever its size. Class B
is 40 to 99 doors. Class C is under 40. Use the 2027 door count.
OR-2
A scan gets its answer within 1 second, 95 times out of 100, at the busy hour. That includes the
nose of a 53 ft trailer at any door.
OR-3
The dock keeps scanning with no circuit for long enough to ride out 19 of every 20 circuit outages
we had in 2025. Count every circuit outage in the incident log and assume the backup did not
come up. One figure for all classes, in whole hours.
OR-4
Once a handheld beeps, that scan is never lost, whatever single device fails. When the circuit
comes back, everything waiting reaches Milroy within 60 minutes.
OR-5
At Class A and B, one failed switch, gateway, edge host or access point never stops scanning on
more than half the dock. If an edge host fails, the dock is scanning again within 5 minutes. At Class
C, any of these is replaced and working within 4 hours.
OR-6
When utility power fails, equipment rooms stay up for 30 minutes at terminals with no generator,
and for 10 minutes at terminals that have one. Dock lights are out by then, so longer buys us
nothing.
OR-7
Unplanned time with more than half the dock unable to scan, per terminal per year, during the
working week: no more than 4 hours at Class A, 8 at Class B and 24 at Class C.
OR-8
Planned work happens only in these windows. Breakbulks: Saturday 12:00 to Sunday 18:00. End
of line: Saturday 08:00 to Sunday 20:00. Every terminal gets a window every week.
OR-9
Every terminal has a backup circuit. Traffic moves to it within 60 seconds at Class A and B and
within 5 minutes at Class C. Scanning, forklift tablets, phones, gate kiosks and dimensioner
readings run on it. Dimensioner images can wait.
OR-10
Scanning works in the yard and at the gate, not only on the dock.
OR-11
Rev 4 applies from 1 July 2026 to new terminals and to each refresh that starts after that date.
Every terminal meets it by 31 December 2029.
OR-12
Shamokin Dam closes on 30 June. Leave it out.
Signed: Latoya Weber, 5 March 2026
```

## approved\_equipment\_2026Q1.xlsx

[Open the file](inputs/approved_equipment_2026Q1.xlsx) · Excel workbook, 8 KB

**Sheet: Approved list**

| Approved infrastructure equipment, Q1 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Valid 1 January to 30 September 2026. Contract prices, delivered. |   |   |   |   |   |   |   |
| Switch input power = base load + 1.1 x PoE delivered. Enclosure heater runs from the same circuit but not from the UPS. |   |   |   |   |   |   |   |
| Item | Type | Description | Capacity | Base load, W | Power | Operating temp, °F | Price, USD |
| SW-48P | Access switch | 48 x 1G PoE+, 4 x 10G uplink | 740 W PoE budget | 92 | 120 V | 32 to 113 | 4150 |
| SW-24P | Access switch | 24 x 1G PoE+, 4 x 10G uplink | 370 W PoE budget | 58 | 120 V | 32 to 113 | 2480 |
| SW-12X | Access switch, hardened | 12 x 1G PoE+, 2 x 10G uplink | 240 W PoE budget | 40 | 120 V | -40 to 158 | 3900 |
| SW-24F | Core switch | 24 x 10G SFP+ | No PoE | 140 | 120 V | 32 to 113 | 6800 |
| GW-200 | WAN gateway | Two circuits plus cellular | 200 Mbps encrypted | 38 | 120 V | 32 to 104 | 1450 |
| GW-500 | WAN gateway | Two circuits plus cellular | 500 Mbps encrypted | 62 | 120 V | 32 to 104 | 3200 |
| CELL-5G | Cellular adapter | 5G/LTE with roof antenna |   | 14 | PoE or 12 V | -22 to 140 | 980 |
| EH-S | Edge host | 16 core, 64 GB, 2 x 960 GB mirrored | 120 sessions | 165 | 120 V | 41 to 95 | 4600 |
| EH-M | Edge host | 32 core, 128 GB, 2 x 1.92 TB mirrored | 300 sessions | 290 | 120 V | 41 to 95 | 9800 |
| NV-32 | Camera recorder | 36 TB usable | 32 cameras | 110 | 120 V | 41 to 95 | 3400 |
| NV-64 | Camera recorder | 72 TB usable | 64 cameras | 190 | 120 V | 41 to 95 | 6200 |
| AP-D | Access point, dock or office | Wi-Fi 6E, 5 GHz and 6 GHz |   |   | PoE | -4 to 122 | 890 |
| AP-Y | Access point, yard | Wi-Fi 6E, weatherproof |   |   | PoE | -40 to 149 | 1420 |
| UPS-2200 | UPS | 1,980 W output, 2U | Plug 5-20P |   | 120 V | 32 to 104 | 1890 |
| UPS-3000 | UPS | 2,700 W output, 2U | Plug L5-30P |   | 120 V | 32 to 104 | 2350 |
| BAT-2200 | Battery module for UPS-2200 | Up to two per UPS |   |   |   | 32 to 104 | 940 |
| ENC-D | Dock enclosure | NEMA 12, 24U, fan and 500 W heater | Holds 40 to 100 °F inside |   | 120 V | -20 to 115 | 3900 |
| RK-24 | Rack, 24U | MDF |   |   |   |   | 1100 |
| RK-42 | Rack, 42U | MDF |   |   |   |   | 1700 |

**Sheet: UPS-2200 runtime**

| UPS-2200 runtime at 77 °F |   |   |   |
|---|---|---|---|
| Maker's figures, batteries at end of service life. Use the next load up, or interpolate. |   |   |   |
| Load, W | UPS alone, min | With 1 battery module, min | With 2 battery modules, min |
| 400 | 42 | 120 | 205 |
| 800 | 18 | 55 | 98 |
| 1200 | 10 | 33 | 60 |
| 1600 | 6 | 22 | 42 |
| 1980 | 4 | 16 | 31 |

## network\_planning\_data\_2026-02.xlsx

[Open the file](inputs/network_planning_data_2026-02.xlsx) · Excel workbook, 12 KB

**Sheet: Traffic**

| Circuit traffic per unit at the busy hour |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Larger of the two directions, 95th percentile. Measured 26 Jan to 6 Feb 2026. Size with the planning value. |   |   |   |   |   |   |
| Device or flow | Carlisle kbps | York kbps | Clearfield kbps | Planning value kbps | Must run on backup | Note |
| Dock handheld | 41 | 39 | 38 | 40 | Yes | Scan traffic plus app overhead |
| Forklift tablet | 118 | 121 | 112 | 120 | Yes | Load plan and map refresh |
| Office workstation | 304 | 288 | 296 | 300 | No | Includes virtual desktop sessions |
| IP phone | 28 | 26 | 25 | 27 | Yes | G.711, about 30% of phones on a call at the busy hour |
| Dimensioner, with images | 1520 | 1460 |   | 1500 | No | On backup the images wait. Allow 100 kbps each for the dimensions alone |
| Gate kiosk | 910 | 880 | 870 | 900 | Yes | Driver video call and paperwork images |
| Label or document printer | 31 | 27 | 29 | 30 | No |   |
| Time clock | 5 | 5 | 4 | 5 | No |   |
| Camera viewing from Milroy, per site | 2000 | 2000 | 2000 | 2000 | No | One stream per site. Recordings stay on site |
| Software distribution, per site | 4000 | 4000 | 4000 | 4000 | No | Capped at this rate by the server |

**Sheet: Ports and PoE**

| Ports and PoE per device |   |   |   |
|---|---|---|---|
| PoE figures are planning draws at the switch port. |   |   |   |
| Device | Wired ports each | PoE draw, W each | Note |
| IP phone | 1 | 5 | Workstation plugs into the phone, so a seat uses one port, not two |
| Camera | 1 | 11 | 3 Mbps continuous to the site recorder |
| Dock or office access point | 1 | 22 |   |
| Yard access point | 1 | 25 |   |
| Time clock | 1 | 8 |   |
| Label or document printer | 1 | 0 | Mains powered |
| Dimensioner | 1 | 0 | Mains powered, own small UPS |
| Gate kiosk | 1 | 0 | Mains powered, own small UPS |
| Dock handheld | 0 | 0 | Wi-Fi |
| Forklift tablet | 0 | 0 | Wi-Fi, truck battery |

**Sheet: Wireless survey**

| Wireless survey, 9 to 13 February 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Read in the nose of a loaded 53 ft trailer at the busy hour. Planning target is -67 dBm or better. |   |   |   |   |   |
| Terminal | Dock | Access point spacing | Signal in trailer nose, dBm (5 GHz, worst 5%) | Scans answered inside 1 second, % | Note |
| Carlisle | 2 sided | 1 per 15 doors | -76 | 88.4 | Rev 3 spacing |
| Carlisle | 2 sided | 1 per 12 doors | -71 | 93.1 |   |
| Carlisle | 2 sided | 1 per 10 doors | -66 | 97.6 |   |
| York | 2 sided | 1 per 15 doors | -77 | 86.9 | Rev 3 spacing |
| York | 2 sided | 1 per 10 doors | -65 | 98.1 |   |
| Watertown | 1 sided | 1 per 15 doors | -75 | 90.2 | Rev 3 spacing |
| Watertown | 1 sided | 1 per 10 doors | -66 | 97.2 |   |

**Sheet: Cellular test**

| Cellular test, roof antenna, January 2026 |   |   |
|---|---|---|
| Plan on 14 Mbps where cellular is the backup. That is the 10th percentile of the slower direction. |   |   |
| Terminal | Uplink Mbps | Downlink Mbps |
| Beckley | 14.3 | 43.4 |
| Binghamton | 29.5 | 64.5 |
| Bradford | 9.8 | 19.9 |
| Clearfield | 15 | 46.2 |
| Cumberland | 19.1 | 34.5 |
| Dayton | 41.3 | 101.5 |
| Duncansville | 24.6 | 64.1 |
| Dunmore | 44.9 | 121.2 |
| Erie | 33.8 | 62.9 |
| Frederick | 38.7 | 105.9 |
| Greensburg | 26.3 | 65.8 |
| Harrisonburg | 22 | 68.9 |
| Keene | 17.5 | 28.9 |
| Lancaster | 57.1 | 189.7 |
| Lima | 36 | 68.8 |
| New Castle | 66.4 | 203.5 |
| Plattsburgh | 16.2 | 40.7 |
| Reading | 52.6 | 163.3 |
| Roanoke | 31.2 | 60.2 |
| Utica | 27.9 | 60.8 |
| Watertown | 13.9 | 24.4 |
| Wellsboro | 13.1 | 39.3 |
| Williamsport | 21.4 | 54.8 |
| York | 48.2 | 94.9 |

**Sheet: Circuit offers**

| Circuits we can order in 2026 |   |   |   |
|---|---|---|---|
| Rates quoted by three carriers, February 2026. The MPLS contract ends 31 December 2026 and will not be renewed. |   |   |   |
| Service | Rate Mbps, both directions | Available at | Round trip to Milroy data center, ms |
| Fiber internet, dedicated | 10 | All terminals, from at least two carriers | under 45 |
| Fiber internet, dedicated | 25 | All terminals, from at least two carriers | under 45 |
| Fiber internet, dedicated | 50 | All terminals, from at least two carriers | under 45 |
| Fiber internet, dedicated | 100 | All terminals, from at least two carriers | under 45 |
| Fiber internet, dedicated | 200 | All terminals, from at least two carriers | under 45 |
| Fiber internet, dedicated | 500 | All terminals, from at least two carriers | under 45 |

**Sheet: Rules**

| Sizing rules for Rev 4 |   |
|---|---|
| A. Yazzie, 27 Feb 2026 |   |
| No. | Rule |
| 1 | Busy-hour load stays at or below 70% of the circuit rate, primary and backup. The other 30% is the growth allowance, so do not add more. |
| 2 | 25% spare switch ports on top of the 2027 device count. Uplinks, hosts, gateways and recorders come out of the spare. |
| 3 | Office access points: one per 30 seats, rounded up. |
| 4 | Yard access points: Class A 6, Class B 4, Class C 2. |
| 5 | Dock and yard access points, cameras and dimensioners run to the nearest room, shared out by dock length. Everything else lands in the MDF. |
| 6 | Scan record: 2 KB. Photo: 400 KB, taken on 12% of scans. Both wait on the edge host while the circuit is down. Handhelds and tablets also keep their own copy of the last 24 hours and resend it when a host is replaced. |
| 7 | Every handheld, tablet, dimensioner and kiosk holds one session on the edge host. Either host of a pair has to carry the full site. |
| 8 | Class values are set by the most demanding terminal in the class, measure by measure. Same as Rev 3. |

## service\_center\_profile\_2026-02.xlsx

[Open the file](inputs/service_center_profile_2026-02.xlsx) · Excel workbook, 14 KB

**Sheet: Terminals**

| Service center profile, February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Device, seat and scan counts are the 2027 plan, not today's counts. BB = breakbulk, EOL = end of line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: Terminal Operations planning, 20 Feb 2026. Doors today and circuits from the site survey, Jan 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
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

… (9 more rows and more columns in the original file)

## terminal\_incidents\_2025.csv

[Open the file](inputs/terminal_incidents_2025.csv) · CSV table, 17 KB

| ticket | terminal | cause | description | start | restored | backup\_carried\_site | dock\_scanning\_stopped |
|---|---|---|---|---|---|---|---|
| INC041265 | ELZ | CKT | Primary circuit down, carrier equipment failed | 2025-01-04 08:33 | 2025-01-04 12:59 | Y | N |
| INC041270 | ROC | HOST | Edge host memory fault | 2025-01-04 10:29 | 2025-01-04 17:40 |   | Y |
| INC041330 | CHW | APP | DockLink service stopped, restarted | 2025-01-06 10:35 | 2025-01-06 11:09 |   | Y |
| INC041348 | JMT | CKT | Primary circuit down, storm damage | 2025-01-07 15:55 | 2025-01-07 16:52 | none | N |
| INC041360 | SPL | PWR | Utility power lost, storm | 2025-01-08 08:08 | 2025-01-08 08:16 |   | N |
| INC041366 | MGT | CKT | Primary circuit down, storm damage | 2025-01-09 19:21 | 2025-01-09 22:52 | Y | N |
| INC041386 | LIM | PWR | Utility power lost, crew work | 2025-01-11 23:48 | 2025-01-12 01:02 |   | Y |
| INC041418 | CHW | CKT | Primary circuit down, carrier fault | 2025-01-13 23:31 | 2025-01-14 00:30 | N | N |
| INC041431 | MIL | HOST | Edge host disk failed | 2025-01-17 08:19 | 2025-01-18 10:29 |   | Y |
| INC041439 | BEN | CKT | Primary circuit down, fiber cut | 2025-01-19 09:27 | 2025-01-19 10:17 | Y | N |
| INC041468 | WRC | SW | Dock IDF switch shut down, cold | 2025-01-19 20:42 | 2025-01-20 15:26 |   | Y |
| INC041505 | NWC | HOST | Edge host would not boot, replaced | 2025-01-22 09:47 | 2025-01-22 19:14 |   | Y |
| INC041513 | WRC | CKT | Primary circuit down, no cause given by carrier | 2025-01-23 15:29 | 2025-01-23 15:45 | Y | N |
| INC041542 | BTH | HOST | Edge host memory fault | 2025-01-26 07:29 | 2025-01-27 05:34 |   | Y |
| INC041545 | GRV | CKT | Primary circuit down, no cause given by carrier | 2025-01-28 20:23 | 2025-01-29 02:22 | Y | N |
| INC041559 | RDG | CKT | Primary circuit down, fiber cut | 2025-01-28 23:46 | 2025-01-29 08:27 | Y | N |
| INC041605 | WLM | SW | Dock IDF switch shut down, cold | 2025-02-01 10:38 | 2025-02-02 00:06 |   | Y |
| INC041646 | RDG | CKT | Primary circuit down, fiber cut | 2025-02-05 02:32 | 2025-02-05 06:23 | N | Y |
| INC041666 | WRC | SW | Dock IDF switch shut down, cold | 2025-02-05 10:58 | 2025-02-05 21:52 |   | Y |
| INC041715 | ALT | CKT | Primary circuit down, storm damage | 2025-02-06 17:06 | 2025-02-06 21:39 | N | Y |
| INC041740 | CHS | CKT | Primary circuit down, carrier fault | 2025-02-09 21:26 | 2025-02-09 23:40 | Y | N |
| INC041750 | SCR | HOST | Edge host would not boot, replaced | 2025-02-11 10:28 | 2025-02-11 18:14 |   | Y |
| INC041773 | ZAN | PWR | Breaker tripped in electrical room | 2025-02-12 11:51 | 2025-02-12 12:04 |   | N |
| INC041798 | ERI | PWR | Breaker tripped in electrical room | 2025-02-14 06:55 | 2025-02-14 07:23 |   | Y |
| INC041854 | ROC | PWR | Breaker tripped in electrical room | 2025-02-14 22:45 | 2025-02-14 23:16 |   | Y |
| INC041912 | WLM | CKT | Primary circuit down, carrier equipment failed | 2025-02-16 12:59 | 2025-02-16 14:07 | none | N |
| INC041971 | LAN | GW | WAN gateway hung, restarted on site | 2025-02-18 10:57 | 2025-02-18 17:23 |   | Y |
| INC041998 | ESY | CKT | Primary circuit down, carrier equipment failed | 2025-02-20 02:03 | 2025-02-20 04:14 | N | Y |
| INC042034 | NHV | CKT | Primary circuit down, carrier equipment failed | 2025-02-22 23:37 | 2025-02-23 03:03 | Y | N |
| INC042046 | MGT | CKT | Primary circuit down, no cause given by carrier | 2025-02-24 04:37 | 2025-02-24 06:09 | Y | N |
| INC042087 | ESY | PWR | Breaker tripped in electrical room | 2025-03-01 08:39 | 2025-03-01 08:51 |   | N |
| INC042110 | HAR | HOST | Edge host memory fault | 2025-03-05 02:43 | 2025-03-05 10:03 |   | Y |
| INC042159 | SAL | PWR | Utility power lost | 2025-03-05 06:30 | 2025-03-05 06:48 |   | Y |
| INC042182 | PKB | AP | Access point knocked off mount | 2025-03-05 13:50 | 2025-03-07 06:53 |   | N |
| INC042243 | CHS | AP | Access point knocked off mount | 2025-03-11 16:52 | 2025-03-13 22:56 |   | N |
| INC042247 | ZAN | CKT | Primary circuit down, no cause given by carrier | 2025-03-12 15:08 | 2025-03-12 15:26 | none | N |
| INC042277 | JMT | GW | WAN gateway failed, replaced | 2025-03-14 11:46 | 2025-03-14 17:44 |   | Y |
| INC042317 | WLM | CKT | Primary circuit down, storm damage | 2025-03-19 05:29 | 2025-03-19 06:45 | none | N |
| INC042363 | CLR | CKT | Primary circuit down, carrier fault | 2025-03-29 08:19 | 2025-03-29 08:43 | N | N |
| INC042414 | WRC | GW | WAN gateway hung, restarted on site | 2025-03-29 12:19 | 2025-03-29 21:00 |   | Y |
| INC042448 | RCH | APP | DockLink login errors after update | 2025-03-31 21:16 | 2025-03-31 23:09 |   | Y |
| INC042455 | WLM | CKT | Primary circuit down, carrier equipment failed | 2025-04-12 14:28 | 2025-04-12 18:03 | none | Y |
| INC042474 | DOV | CKT | Primary circuit down, carrier fault | 2025-04-14 05:24 | 2025-04-14 06:12 | none | N |
| INC042533 | ERI | PWR | Breaker tripped in electrical room | 2025-04-14 08:42 | 2025-04-14 08:58 |   | Y |
| INC042562 | YNG | SW | Access switch failed, replaced | 2025-04-15 05:24 | 2025-04-15 20:02 |   | Y |
| INC042570 | ZAN | AP | Access point dropping clients | 2025-04-15 14:48 | 2025-04-16 07:06 |   | N |
| INC042628 | ALB | PWR | Utility power lost | 2025-04-17 06:54 | 2025-04-17 07:22 |   | Y |
| INC042675 | ERI | CKT | Primary circuit down, carrier equipment failed | 2025-04-18 01:28 | 2025-04-18 06:37 | Y | N |
| INC042728 | LYN | GW | WAN gateway failed, replaced | 2025-04-19 13:38 | 2025-04-20 01:23 |   | Y |
| INC042781 | WSP | CKT | Primary circuit down, no cause given by carrier | 2025-04-21 02:52 | 2025-04-21 05:38 | Y | N |
| INC042802 | DAY | PWR | Utility power lost, storm | 2025-04-23 21:20 | 2025-04-23 23:50 |   | Y |
| INC042837 | MLR | HOST | Edge host disk failed | 2025-04-24 15:50 | 2025-04-25 11:55 |   | N |
| INC042858 | YNG | GW | WAN gateway failed, replaced | 2025-04-26 10:15 | 2025-04-27 01:51 |   | Y |
| INC042896 | DOV | PWR | Utility power lost | 2025-04-26 11:26 | 2025-04-26 11:44 |   | Y |
| INC042931 | CAR | HOST | Edge host disk failed | 2025-04-27 05:28 | 2025-04-27 19:41 |   | N |
| INC042977 | WRC | AP | Access point dead, replaced | 2025-04-28 16:11 | 2025-04-29 12:22 |   | N |
| INC042986 | PLT | CKT | Primary circuit down, carrier equipment failed | 2025-04-28 18:33 | 2025-04-28 19:14 | N | N |
| INC043034 | MIL | CKT | Primary circuit down, no cause given by carrier | 2025-04-30 20:16 | 2025-05-01 00:58 | N | Y |
| INC043057 | MTV | PWR | Utility power lost | 2025-05-11 10:32 | 2025-05-11 10:44 |   | N |

… (131 more rows in the original file)
