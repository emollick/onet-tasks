# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFD-IT-STD-014\_Warehouse\_Technology\_Rev6.docx

[Open the file](inputs/AFD-IT-STD-014_Warehouse_Technology_Rev6.docx) · Word document, 40 KB

#### Warehouse Technology Standard

| Document   | AFD-IT-STD-014, Rev 6                                                    |
|------------|--------------------------------------------------------------------------|
| Approved   | G. Sanders, Director, Warehouse Systems; S. Jordan, Director, Facilities |
| Applies to | All distribution buildings, new, leased or altered                       |
| Replaces   | Rev 5 (3/14/2023)                                                        |

#### 1. How to read this standard

**1.1** "Shall" is a requirement. Only the CIO can waive it, in writing, before equipment is ordered.

**1.2** "Should" is the expected practice. The Director, Warehouse Systems may approve a departure when the request states the saving and the effect on the floor.

**1.3** Quantities are rounded up to whole units at each step.

#### 2. Telecom spaces and cabling

**2.1** Horizontal cabling shall be Category 6A copper and shall meet ANSI/TIA-568 for the permanent link. Ethernet extenders, mid-span repeaters and daisy-chained switches shall not be used.

**2.2** For planning, the length of a permanent link is the sum of: the east-west distance plus the north-south distance between the telecom space and the drop, following the route in 2.4; the vertical run between the 30 ft tray and the 6 ft patch panel (24 ft); the vertical difference between the tray and the mounting height of the drop; and 25 ft of slack (15 ft at the telecom space, 10 ft at the drop).

**2.3** Each drop shall be home-run to the telecom space in use that gives the shortest planned length.

**2.4** Cable entering a freezer envelope shall pass through an approved penetration shown on the telecom plan. Measure from the telecom space to the penetration, then from the penetration to the drop.

**2.5** Buildings should use as few telecom spaces as coverage allows. Each space costs a cabinet, a UPS, a pair of fiber uplinks and a place someone has to maintain.

**2.6** Each telecom space other than the one holding the core shall have its own fiber trunk to the core. Every space shall have two 10 Gb/s uplinks, landed on different access switches. Trunk length is planned as in 2.2 with 24 ft of vertical and 15 ft of slack at each end.

**2.7** Equipment shall be kept within its published operating environment in every place it is installed, used or stored.

#### 3. Access switching and power

**3.1** Switches shall be sized for every drop on the schedule, whoever furnishes the device and whatever its phase. At turnover, 20% of the installed access ports in each telecom space should be unused.

**3.2** Wireless access points shall connect to multigigabit ports. Each access point uses one.

**3.3** Every access switch shall have two power supplies in redundant mode. PoE power reserved in a telecom space shall not exceed 80% of the redundant-mode PoE budget of the switches in that space.

**3.4** Each telecom space shall have a UPS that carries its access switches for at least 30 minutes. UPS load in watts is the PoE power reserved plus the base draw of each switch, divided by 0.90. Read runtime from the manufacturer's table at the next higher load. The core UPS is not available to access switches.

**3.5** A UPS shall be plugged into a dedicated receptacle of the type its plug requires. Adapters shall not be used.

**3.6** Switches in the same space are stacked with two stacking cables.

#### 4. Mobile and vehicle-mount devices

**4.1** Handhelds are pooled by model. Each pool shall hold one unit for every user signed on at the busiest moment of the week, including shift overlaps and unfilled positions.

**4.2** Every reach truck and counterbalance truck shall have its own vehicle-mount computer. Pallet jacks do not.

**4.3** A spare pool of 10% is held on site for each model. For devices used in a freezer the spare pool shall be held. For all other devices it should be held.

**4.4** A handheld leaves the cradle at the start of a shift and does not return until the end. Batteries and chargers shall be provided to support that. There is one cradle slot for every unit in the pool, spares included. Chargers for loose batteries are sized at one bay for every loose battery.

**4.5** Devices may be redeployed from another site if AFD owns them, they are in service and graded A or B, and they can run the current WMS client. Allow five business days from release by the old site for wiping, enrollment and testing. Redeployed vehicle-mount computers stay on the truck they are mounted on.

**4.6** The full device complement for a new building shall be on site two weeks before its first operating day, or, for a later wave, one week before that wave.

#### 5. Workstations and label printers

**5.1** Each workstation is one PC and one new 24 in. monitor. PCs shall run Windows 11 Pro. A PC may be redeployed under 4.5 if it meets Microsoft's published requirements for Windows 11 without a workaround. No spare PCs are bought for a building.

**5.2** Label printers shall be thermal transfer. Labels stay on product for up to nine months. One printer activation of the label software is needed for each printer.

#### 6. Licenses

**6.1** WMS sessions are sized on the whole company, since all sites draw on one pool. For each hour of the week take the highest count logged at each operating site, add the sessions the roster puts at any new site in that hour, and use the highest total. Add 5% headroom. The pool shall cover that figure on every day the sites are operating.

**6.2** Perpetual sessions should cover the highest steady-state demand of the year. Demand that is present in an ordinary week shall be perpetual. Term sessions may be used for a peak that lasts less than 90 days.

**6.3** Device licenses are counted on devices enrolled, spares included, not on users.

#### Revision notes

Rev 6: spare pool split between freezer and other devices (4.3). Term sessions allowed for short peaks (6.2). Added 3.5 after the Site A receptacle finding of 4/2025.

## BldgC\_Drop\_Schedule\_RevC.xlsx

[Open the file](inputs/BldgC_Drop_Schedule_RevC.xlsx) · Excel workbook, 15 KB

**Sheet: Drops**

| Building C - network drop schedule, Rev C |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Coordinates in feet from the SW building corner (x east, y north). Mount height in feet above finished floor. Issued 12/19/2025, W. Castillo. Read with TC-101. |   |   |   |   |   |   |   |   |   |
| Drop ID | Device | Area | Grid | X (ft) | Y (ft) | Mount ht (ft) | Required by | Furnished by | Remarks |
| C-AP-001 | Wireless AP | Freezer | D-2 | 30 | 90 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-002 | Wireless AP | Freezer | D-3 | 85 | 90 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-003 | Wireless AP | Freezer | D-4 | 140 | 90 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-004 | Wireless AP | Freezer | D-5 | 195 | 90 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-005 | Wireless AP | Freezer | E-2 | 30 | 148 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-006 | Wireless AP | Freezer | E-3 | 85 | 148 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-007 | Wireless AP | Freezer | E-4 | 140 | 148 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-008 | Wireless AP | Freezer | E-5 | 195 | 148 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-009 | Wireless AP | Freezer | G-2 | 30 | 205 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-010 | Wireless AP | Freezer | G-3 | 85 | 205 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-011 | Wireless AP | Freezer | G-4 | 140 | 205 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-012 | Wireless AP | Freezer | G-5 | 195 | 205 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-013 | Wireless AP | Freezer | J-2 | 30 | 255 | 28 | Wave 1 | IT - Bldg C request | Ice cream room |
| C-AP-014 | Wireless AP | Freezer | J-3 | 85 | 255 | 28 | Wave 1 | IT - Bldg C request | Ice cream room |
| C-AP-015 | Wireless AP | Freezer | J-4 | 140 | 255 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-016 | Wireless AP | Freezer | J-5 | 195 | 255 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-017 | Wireless AP | Freezer | K-2 | 30 | 310 | 28 | Wave 1 | IT - Bldg C request | Ice cream room |
| C-AP-018 | Wireless AP | Freezer | K-3 | 85 | 310 | 28 | Wave 1 | IT - Bldg C request | Ice cream room |
| C-AP-019 | Wireless AP | Freezer | K-4 | 140 | 310 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-020 | Wireless AP | Freezer | K-5 | 195 | 310 | 28 | Wave 1 | IT - Bldg C request | Suspended from insulated ceiling panel |
| C-AP-021 | Wireless AP | Cooler | D-7 | 250 | 90 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-022 | Wireless AP | Cooler | D-8 | 310 | 90 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-023 | Wireless AP | Cooler | F-7 | 250 | 158 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-024 | Wireless AP | Cooler | F-8 | 310 | 158 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-025 | Wireless AP | Cooler | H-7 | 250 | 235 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-026 | Wireless AP | Cooler | H-8 | 310 | 235 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-027 | Wireless AP | Cooler | K-7 | 250 | 305 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-028 | Wireless AP | Cooler | K-8 | 310 | 305 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-029 | Wireless AP | Dock | B-2 | 35 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-030 | Wireless AP | Dock | B-3 | 100 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-031 | Wireless AP | Dock | B-5 | 165 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-032 | Wireless AP | Dock | B-6 | 230 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-033 | Wireless AP | Dock | B-8 | 295 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-034 | Wireless AP | Dock | B-9 | 360 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-035 | Wireless AP | Dock | B-10 | 415 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-036 | Wireless AP | Dock | B-11 | 468 | 30 | 20 | Wave 1 | IT - Bldg C request | Between doors, below header |
| C-AP-037 | Wireless AP | Dry | F-9 | 370 | 175 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-038 | Wireless AP | Dry | F-11 | 430 | 175 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-039 | Wireless AP | Dry | F-12 | 495 | 175 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-040 | Wireless AP | Dry | H-9 | 370 | 235 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-041 | Wireless AP | Dry | H-11 | 430 | 235 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-042 | Wireless AP | Dry | H-12 | 495 | 235 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-043 | Wireless AP | Dry | K-9 | 370 | 295 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-044 | Wireless AP | Dry | K-11 | 430 | 295 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-045 | Wireless AP | Dry | K-12 | 495 | 295 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-046 | Wireless AP | Dry | D-9 | 370 | 100 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-047 | Wireless AP | Dry | D-10 | 415 | 100 | 28 | Wave 1 | IT - Bldg C request |   |
| C-AP-048 | Wireless AP | Office | C-11 | 465 | 85 | 9 | Wave 1 | IT - Bldg C request |   |
| C-AP-049 | Wireless AP | Office | D-12 | 515 | 110 | 9 | Wave 1 | IT - Bldg C request |   |
| C-WS-001 | Workstation | Dock | B-2 | 25 | 50 | 4 | Wave 1 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-002 | Workstation | Dock | B-2 | 65 | 50 | 4 | Wave 2 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-003 | Workstation | Dock | B-3 | 105 | 50 | 4 | Wave 1 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-004 | Workstation | Dock | B-4 | 145 | 50 | 4 | Wave 2 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-005 | Workstation | Dock | B-5 | 185 | 50 | 4 | Wave 1 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-006 | Workstation | Dock | B-6 | 225 | 50 | 4 | Wave 2 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-007 | Workstation | Dock | B-7 | 265 | 50 | 4 | Wave 1 | IT - Bldg C request | Dock podium, sit-stand |
| C-WS-008 | Workstation | Dock | B-8 | 305 | 50 | 4 | Wave 1 | IT - Bldg C request | Dock podium, sit-stand |

… (96 more rows in the original file)

**Sheet: Telecom spaces**

| Building C - spaces that could take network equipment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From Facilities walk-through 12/11/2025 (S. Jordan). TR-1 is fixed. The others are candidates. Coordinates are the point where tray enters the space. |   |   |   |   |   |   |   |   |
| Space | Description | X (ft) | Y (ft) | Size | Rack | 120 V receptacles (dedicated circuits) | Climate | Notes |
| TR-1 | IT room, front office | 470 | 120 | 10 ft x 12 ft | Existing 2-post rack, 22U open | 2x L5-30R, 2x 5-20R | Split system, 68-74 F | Core switches land here. Card reader. |
| TR-2 | Dock office mezzanine | 120 | 52 | 8 ft x 10 ft | Existing 2-post rack, 30U open | 1x L5-30R, 2x 5-20R | Split system, 68-76 F | Former shipping office of prior tenant. Keyed. |
| TR-3 | Refrigeration engine room | 180 | 346 | 95 ft x 22 ft lean-to; 40 ft clear wall | None, wall space for cabinet or rack | 4x 5-20R, generator-backed | Continuous exhaust, 55-95 F | NH3 compressors, receiver and controls. Staffed 06:00-06:30. |
| TR-4 | Battery charging room | 505 | 30 | 30 ft x 40 ft | None, wall space for cabinet | 6x 5-20R, 208 V available | Exhaust fan, 50-95 F | 14 lift truck chargers, watering station, eyewash. |
| TR-5 | North electrical vestibule | 60 | 344 | 10 ft x 8 ft | None, wall will take a 12U cabinet, nothing larger | 2x 5-20R | Ventilated only, logged 41-101 F Jul-Dec 2025 | Outside freezer north wall. Keyed. |
| TR-6 | QC office | 345 | 200 | 12 ft x 14 ft | None, one clear wall for a 12U cabinet | 2x 5-20R | Fed from cooler air handler with reheat, 64-72 F | On cooler / dry wall. Keyed. |
| TR-7 | Driver check-in | 20 | 28 | 12 ft x 16 ft | None, space for a 12U cabinet above counter | 1x 5-20R | Wall unit, 66-80 F | Window to driver lobby. |

## BldgC\_Opening\_Roster\_and\_Trucks\_v6.xlsx

[Open the file](inputs/BldgC_Opening_Roster_and_Trucks_v6.xlsx) · Excel workbook, 23 KB

**Sheet: Roster**

| Building C opening roster - positions by shift |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site C opening plan v6, K. Hunter, 1/7/2026. "Works in" lists every area the position enters in a normal shift (FZ freezer, CL cooler, DK dock, DR dry, ALL every area). End times earlier than start times are next day. Wave 2 positions are in addition to Wave 1. |   |   |   |   |   |   |   |   |   |
| Position | Department | Role | Works in | Start | End | Work days | First day at C | Wave | Status |
| C0001 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0002 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0003 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0004 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0005 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0006 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0007 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0008 | Administration | Site administration | Office | 08:00 | 17:00 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0009 | Facilities | Maintenance mechanic | ALL | 06:00 | 14:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0010 | Facilities | Maintenance mechanic | ALL | 06:00 | 14:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0011 | Facilities | Maintenance mechanic | ALL | 14:00 | 22:30 | Sun-Thu | 5/18/2026 | Wave 1 | Offer accepted |
| C0012 | Facilities | Maintenance mechanic | ALL | 06:00 | 14:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0013 | Facilities | Maintenance mechanic | ALL | 14:00 | 22:30 | Sun-Thu | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0014 | Facilities | Refrigeration operator | Engine room | 06:00 | 14:30 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0015 | Facilities | Refrigeration operator | Engine room | 06:00 | 14:30 | Tue-Sat | 5/18/2026 | Wave 1 | Offer accepted |
| C0016 | Facilities | Refrigeration operator | Engine room | 22:00 | 06:30 | Sun-Thu | 5/18/2026 | Wave 1 | Filled |
| C0017 | Facilities | Refrigeration operator | Engine room | 14:00 | 22:30 | Sun-Thu | 5/18/2026 | Wave 1 | Filled |
| C0018 | Food safety | QA technician | CL/FZ | 06:00 | 14:30 | Mon-Fri | 5/18/2026 | Wave 1 | Open req |
| C0019 | Food safety | QA technician | CL/DK | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0020 | Food safety | QA technician | CL/DK | 14:00 | 22:30 | Sun-Thu | 5/18/2026 | Wave 1 | Offer accepted |
| C0021 | Food safety | QA technician | CL/FZ | 06:00 | 14:30 | Mon-Fri | 6/29/2026 | Wave 2 | Open req |
| C0022 | Inbound | Putaway lead | ALL | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0023 | Inbound | Putaway lead | ALL | 14:00 | 22:30 | Sun-Thu | 5/18/2026 | Wave 1 | Filled |
| C0024 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0025 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0026 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0027 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0028 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0029 | Inbound | Receiver | DK/FZ | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0030 | Inbound | Receiver | DK/FZ | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Open req |
| C0031 | Inbound | Receiver | DK | 04:00 | 12:30 | Tue-Sat | 5/18/2026 | Wave 1 | Filled |
| C0032 | Inbound | Receiver | DK | 04:00 | 12:30 | Tue-Sat | 5/18/2026 | Wave 1 | Open req |
| C0033 | Inbound | Receiver | DK | 12:00 | 20:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0034 | Inbound | Receiver | DK | 12:00 | 20:30 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0035 | Inbound | Receiver | DK | 12:00 | 20:30 | Mon-Fri | 5/18/2026 | Wave 1 | Open req |
| C0036 | Inbound | Receiver | DK/FZ | 12:00 | 20:30 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0037 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0038 | Inbound | Receiver | DK | 04:00 | 12:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0039 | Inbound | Receiver | DK/FZ | 04:00 | 12:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0040 | Inbound | Receiver | DK/FZ | 04:00 | 12:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0041 | Inbound | Receiver | DK/FZ | 04:00 | 12:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0042 | Inbound | Receiver | DK | 12:00 | 20:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0043 | Inbound | Receiver | DK/FZ | 12:00 | 20:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0044 | Inbound | Receiver | DK/FZ | 12:00 | 20:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0045 | Inbound | Receiving clerk | DK office | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0046 | Inbound | Receiving clerk | DK office | 04:00 | 12:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0047 | Inbound | Receiving clerk | DK office | 12:00 | 20:30 | Mon-Fri | 5/18/2026 | Wave 1 | Offer accepted |
| C0048 | Inbound | Receiving clerk | DK office | 04:00 | 12:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0049 | Inbound | Receiving clerk | DK office | 12:00 | 20:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0050 | Inventory control | Inventory control | ALL | 06:00 | 14:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0051 | Inventory control | Inventory control | ALL | 06:00 | 14:30 | Mon-Fri | 5/18/2026 | Wave 1 | Filled |
| C0052 | Inventory control | Inventory control | ALL | 06:00 | 14:30 | Tue-Sat | 5/18/2026 | Wave 1 | Filled |
| C0053 | Inventory control | Inventory control | ALL | 22:00 | 06:30 | Sun-Thu | 5/18/2026 | Wave 1 | Filled |
| C0054 | Inventory control | Inventory control | DR/CL | 14:00 | 22:30 | Sun-Thu | 5/18/2026 | Wave 1 | Filled |
| C0055 | Inventory control | Inventory control | DR/CL | 14:00 | 22:30 | Sun-Thu | 5/18/2026 | Wave 1 | Filled |
| C0056 | Inventory control | Inventory control | ALL | 06:00 | 14:30 | Mon-Fri | 6/29/2026 | Wave 2 | Transfer from Site B |
| C0057 | Inventory control | Inventory control | ALL | 06:00 | 14:30 | Tue-Sat | 6/29/2026 | Wave 2 | Transfer from Site B |

… (233 more rows in the original file)

**Sheet: Role equipment**

| What each role signs on to |   |   |   |   |
|---|---|---|---|---|
| D. Scott, 1/6/2026. WMS sessions are per person. A person signed on to a handheld and a desktop holds two. |   |   |   |   |
| Role | Handheld | Vehicle-mount computer | Desktop | WMS sessions |
| Cooler selector | Yes |   |   | 1 |
| Counterbalance operator |   | Yes |   | 1 |
| Freezer selector | Yes |   |   | 1 |
| Grocery selector | Yes |   |   | 1 |
| Inventory control | Yes |   |   | 1 |
| Loader | Yes |   |   | 1 |
| Maintenance mechanic |   |   |   | 0 |
| Putaway lead | Yes |   | Yes | 2 |
| QA technician | Yes |   |   | 1 |
| Reach truck operator |   | Yes |   | 1 |
| Receiver | Yes |   |   | 1 |
| Receiving clerk |   |   | Yes | 1 |
| Refrigeration operator |   |   |   | 0 |
| Replenishment | Yes |   |   | 1 |
| Sanitation |   |   |   | 0 |
| Shift supervisor | Yes |   | Yes | 2 |
| Shipping clerk |   |   | Yes | 1 |
| Site administration |   |   | Yes | 1 |

**Sheet: Lift trucks**

| Building C lift truck plan |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| K. Hunter, 1/7/2026. "Mounted now" is the asset tag of the computer on the truck today. |   |   |   |   |   |   |   |
| Unit | Class | Model | Battery (V) | Works in | Arrives | From | Mounted now |
| LT-3102 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3104 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3107 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3109 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3112 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3113 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3114 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3115 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3116 | Reach truck | Harlow RR-35F | 36 | FZ | Wave 1 | New lease |   |
| LT-3117 | Counterbalance | Harlow C-50E | 48 | DK/FZ | Wave 1 | New lease |   |
| LT-3120 | Counterbalance | Harlow C-50E | 48 | DK/FZ | Wave 1 | New lease |   |
| LT-3121 | Reach truck | Harlow RR-35 | 36 | CL | Wave 1 | New lease |   |
| LT-3122 | Reach truck | Harlow RR-35 | 36 | CL | Wave 1 | New lease |   |
| LT-3123 | Reach truck | Harlow RR-35 | 36 | CL | Wave 1 | New lease |   |
| LT-3124 | Reach truck | Harlow RR-35 | 36 | CL | Wave 1 | New lease |   |
| LT-3125 | Reach truck | Harlow RR-35 | 36 | DR | Wave 1 | Site A surplus |   |
| LT-3126 | Reach truck | Harlow RR-35 | 36 | DR | Wave 1 | Site A surplus |   |
| LT-3129 | Reach truck | Harlow RR-35 | 36 | DR | Wave 1 | Site A surplus |   |
| LT-3130 | Reach truck | Harlow RR-35 | 36 | DR | Wave 1 | Site A surplus |   |
| LT-3131 | Counterbalance | Harlow C-50E | 48 | DK | Wave 1 | New lease |   |
| LT-3132 | Counterbalance | Harlow C-50E | 48 | DK | Wave 1 | New lease |   |
| LT-3135 | Counterbalance | Harlow C-50E | 48 | DK | Wave 1 | New lease |   |
| LT-3138 | Counterbalance | Ostmark E80-60 | 80 | DK | Wave 1 | Site A surplus |   |
| LT-3139 | Counterbalance | Ostmark E80-60 | 80 | DK | Wave 1 | Site A surplus |   |
| LT-3141 | Rider pallet jack | Harlow PE-60 | 24 | FZ/DK | Wave 1 | Site A surplus |   |
| LT-3144 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | New lease |   |
| LT-3145 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | Site A surplus |   |
| LT-3146 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | New lease |   |
| LT-3148 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | Site A surplus |   |
| LT-3151 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | Site A surplus |   |
| LT-3152 | Rider pallet jack | Harlow PE-60 | 24 | FZ/DK | Wave 1 | New lease |   |
| LT-3153 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | New lease |   |
| LT-3155 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | Site A surplus |   |
| LT-3156 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | Site A surplus |   |
| LT-3157 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | New lease |   |
| LT-3158 | Rider pallet jack | Harlow PE-60 | 24 | FZ/DK | Wave 1 | New lease |   |
| LT-3160 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | New lease |   |
| LT-3161 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | New lease |   |
| LT-3162 | Rider pallet jack | Harlow PE-60 | 24 | FZ/DK | Wave 1 | Site A surplus |   |
| LT-3163 | Rider pallet jack | Harlow PE-60 | 24 | FZ/DK | Wave 1 | New lease |   |
| LT-3164 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | Site A surplus |   |
| LT-3165 | Rider pallet jack | Harlow PE-60 | 24 | FZ/DK | Wave 1 | Site A surplus |   |
| LT-3166 | Rider pallet jack | Harlow PE-60 | 24 | CL/DK | Wave 1 | Site A surplus |   |
| LT-3168 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | New lease |   |
| LT-3169 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | New lease |   |
| LT-3170 | Rider pallet jack | Harlow PE-60 | 24 | DR/DK | Wave 1 | Site A surplus |   |
| LT-3171 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20552 |
| LT-3172 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20556 |
| LT-3173 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20560 |
| LT-3174 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20566 |
| LT-3177 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20569 |
| LT-3178 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20574 |
| LT-3179 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20575 |
| LT-3181 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20581 |
| LT-3183 | Reach truck | Harlow RR-30F | 36 | FZ | Wave 2 | Site B | AFD-20585 |
| LT-3184 | Counterbalance | Harlow C-40E | 48 | DK/FZ | Wave 2 | Site B | AFD-20590 |
| LT-3185 | Counterbalance | Harlow C-40E | 48 | DK/FZ | Wave 2 | Site B | AFD-20593 |

… (25 more rows in the original file)

## CER-2026-011\_Approval.pdf

[Open the file](inputs/CER-2026-011_Approval.pdf) · PDF, 3 KB

```
Arlanza Foodservice Distributors, Inc.   CER-2026-011
Page 1
Capital Expenditure Request: notice of approval
CER number
CER-2026-011
Project
Building C technology: mobile devices, network access layer, workstations, printing and licenses
Sponsor
Jeremy Robertson, Vice President, Operations
Requested by
Graciela Sanders, Director, Warehouse Systems
Approved
1/8/2026, Andrea Crawford, Chief Financial Officer
Not to exceed
$957,500.00
Commit by
June 30, 2026 (end of FY26)
What the amount covers
All hardware, software, licenses and first-year subscriptions and maintenance needed to open Building C through Wave 2,
including Riverside sales tax of 8.75% on taxable items. Prices from quotation Q26-0117. No contingency is held outside
the amount.
What it does not cover
Cabling labor, patch panels and patch cords (CER-2025-088). Core switches, core optics for other buildings and the core
UPS (PO 44718). Cameras, door controllers and scales (Facilities). Phones (telephony contract). Time clocks (payroll
project). Devices and printers for the value-add room, which will be requested for Phase 2. Label stock and other
consumables. The 10GBASE-SR optics at both ends of the Building C access uplinks are in this CER.
Conditions
1. Commitments may not exceed the approved amount. A request to raise it goes to the Finance Committee, which next
meets on March 17, 2026.
2. Costs that fall after June 30, 2026 for renewals and short-term licenses are carried in the Warehouse Systems
operating budget for the year they fall in, if they are identified now.
3. Equipment is bought, not leased, unless the term is under 90 days.
A. Crawford     1/8/2026
Chief Financial Officer
```

## CajonPass\_Price\_Book\_Q26-0117.xlsx

[Open the file](inputs/CajonPass_Price_Book_Q26-0117.xlsx) · Excel workbook, 9 KB

**Sheet: Price book**

| Cajon Pass Technology Supply - quotation Q26-0117 for Arlanza Foodservice Distributors |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Dated 1/9/2026, firm through 2/13/2026. Delivered prices in USD, sales tax not included. "Taxable" follows California rules for goods shipped to Riverside (8.75%). Lead time is weeks from purchase order to our receiving dock, 0 = same week by email. |   |   |   |   |   |   |   |
| SKU | Description | Category | Unit | Unit price | Lead time (wk) | Taxable | Note |
| TX80-CS | Corvane TX80-CS handheld, freezer variant, incl. 1x BT-80C battery | Mobile and vehicle-mount | ea | 2640 | 10 | Yes |   |
| TX80 | Corvane TX80 handheld, standard, incl. 1x BT-80 battery | Mobile and vehicle-mount | ea | 1690 | 6 | Yes |   |
| BT-80C | Battery, cold-rated, TX60-CS / TX80-CS | Mobile and vehicle-mount | ea | 92 | 4 | Yes |   |
| BT-80 | Battery, standard, TX60 / TX80 | Mobile and vehicle-mount | ea | 74 | 4 | Yes |   |
| CR5-80 | 5-slot charging cradle, TX60 / TX80 all variants, incl. power supply | Mobile and vehicle-mount | ea | 620 | 4 | Yes |   |
| BC8-80 | 8-bay battery charger, BT-80 / BT-80C, incl. power supply | Mobile and vehicle-mount | ea | 540 | 4 | Yes |   |
| TC-80PT | Powered truck cradle for TX60 / TX80 all variants, 10-60 VDC, RAM-type arm | Mobile and vehicle-mount | ea | 215 | 3 | Yes |   |
| VX12-CS | Corvane VX12-CS vehicle-mount computer, freezer variant, Windows 11 IoT | Mobile and vehicle-mount | ea | 4850 | 18 | Yes |   |
| VX12 | Corvane VX12 vehicle-mount computer, standard, Windows 11 IoT | Mobile and vehicle-mount | ea | 3190 | 8 | Yes |   |
| MK-VX12 | VX12 mounting and power kit, all truck types, 10-60 VDC | Mobile and vehicle-mount | ea | 285 | 4 | Yes |   |
| DC80-24 | DC-DC converter, 80 V truck battery to 24 V, 250 W | Mobile and vehicle-mount | ea | 165 | 3 | Yes |   |
| RENT-VX12CS | Rental, VX12-CS with mount, per unit per month, 2-month minimum | Mobile and vehicle-mount | unit-month | 310 | 2 | Yes | Subject to pool availability, 15 units max |
| HN-6848MX | Halden 6848MX switch, 48 access ports, 4x SFP+, 1x 1100 W PSU | Network | ea | 9850 | 8 | Yes |   |
| HN-6824MX | Halden 6824MX switch, 24 access ports, 4x SFP+, 1x 715 W PSU | Network | ea | 6240 | 8 | Yes |   |
| PSU-1100 | Second / spare PSU, 1100 W, 6848MX | Network | ea | 890 | 8 | Yes |   |
| PSU-715 | Second / spare PSU, 715 W, 6824MX | Network | ea | 590 | 8 | Yes |   |
| STK-1M | Stacking cable, 1 m, 6800 series | Network | ea | 120 | 2 | Yes |   |
| SUB-6848 | Switch management subscription, 1 yr, 6848MX | Network | ea | 310 | 0 | No |   |
| SUB-6824 | Switch management subscription, 1 yr, 6824MX | Network | ea | 210 | 0 | No |   |
| SFP-10G-SR | Transceiver 10GBASE-SR, LC duplex, multimode | Network | ea | 185 | 2 | Yes |   |
| SFP-10G-LR | Transceiver 10GBASE-LR, LC duplex, single-mode | Network | ea | 395 | 2 | Yes |   |
| AP-635E | Halden AP-635E access point, incl. mount | Network | ea | 1090 | 4 | Yes |   |
| AP-675X | Halden AP-675X access point, low temperature, incl. mount | Network | ea | 1960 | 4 | Yes |   |
| ENC-635H | Heated enclosure kit for AP-635E | Network | ea | 610 | 10 | Yes |   |
| SUB-AP | AP management subscription, 1 yr, per AP | Network | ea | 118 | 0 | No |   |
| OM4-300 | Pre-terminated trunk, OM4, 12-strand, LC, 300 ft, plenum | Fiber, racks and power | ea | 610 | 3 | Yes |   |
| OM4-600 | Pre-terminated trunk, OM4, 12-strand, LC, 600 ft, plenum | Fiber, racks and power | ea | 980 | 3 | Yes |   |
| OM4-800 | Pre-terminated trunk, OM4, 12-strand, LC, 800 ft, plenum | Fiber, racks and power | ea | 1240 | 3 | Yes |   |
| OS2-600 | Pre-terminated trunk, OS2 single-mode, 12-strand, LC, 600 ft, plenum | Fiber, racks and power | ea | 1015 | 5 | Yes |   |
| OS2-800 | Pre-terminated trunk, OS2 single-mode, 12-strand, LC, 800 ft, plenum | Fiber, racks and power | ea | 1290 | 5 | Yes |   |
| CAB-12W | Wall cabinet, 12U, locking, fan and filter kit | Fiber, racks and power | ea | 1140 | 4 | Yes |   |
| RACK-2P | 2-post open rack, 45U, floor mount | Fiber, racks and power | ea | 420 | 2 | Yes |   |
| UPS-1500 | Tarrow UPS-1500RT, 2U, 120 V, NEMA 5-15P | Fiber, racks and power | ea | 1480 | 3 | Yes |   |
| UPS-3000 | Tarrow UPS-3000RT, 2U, 120 V, NEMA L5-30P | Fiber, racks and power | ea | 2690 | 3 | Yes |   |
| EBM-1500 | Extended battery module, 2U, UPS-1500RT | Fiber, racks and power | ea | 620 | 3 | Yes |   |
| EBM-3000 | Extended battery module, 2U, UPS-3000RT | Fiber, racks and power | ea | 1050 | 3 | Yes |   |
| PC-SFF-11 | Small form factor PC, i5, 16 GB, 512 GB, Windows 11 Pro, keyboard, mouse | Workstations and printing | ea | 985 | 3 | Yes |   |
| MON-24 | Monitor, 24 in. | Workstations and printing | ea | 165 | 2 | Yes |   |
| LP-4TT | Label printer, 4 in. thermal transfer, 300 dpi, Ethernet | Workstations and printing | ea | 1590 | 3 | Yes |   |
| LP-4DT | Label printer, 4 in. direct thermal, 203 dpi, Ethernet | Workstations and printing | ea | 1080 | 3 | Yes |   |
| SW-WMS-P | Stockwright WMS concurrent session, perpetual (sold in 10s) | Software and licenses | session | 1380 | 1 | No |   |
| SW-WMS-M | Stockwright annual maintenance on new perpetual sessions, 18% of license | Software and licenses | session | 248.4 | 1 | No |   |
| SW-WMS-T | Stockwright WMS concurrent session, 90-day term (sold in 5s) | Software and licenses | session | 215 | 1 | No |   |
| SW-TE | HostBridge terminal emulation client, per device | Software and licenses | device | 168 | 1 | No |   |
| SW-MDM | FieldGate MDM, per enrolled device, annual | Software and licenses | device | 54 | 1 | No |   |
| SW-LBL10 | Labelry Enterprise, 10-printer activation pack, perpetual | Software and licenses | pack | 2850 | 1 | No |   |

## Datasheet\_Extracts\_Q26-0117.pdf

[Open the file](inputs/Datasheet_Extracts_Q26-0117.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Cajon Pass Technology Supply   Datasheet extracts for Q26-0117
Page 1
Datasheet extracts, quotation Q26-0117
Compiled by Cajon Pass Technology Supply from manufacturer datasheets, 1/9/2026. Specifications are the
manufacturers'.
1. Corvane handhelds, current models
TX80
TX80-CS
Display and scanner
4.3 in. touch; 1D/2D imager, 3 in. to 70 ft
4.3 in. touch, glove mode; 1D/2D imager, 3 in. to 70
ft
OS / memory
Android 14 / 6 GB
Android 14 / 6 GB
Operating temperature
-22 to 122 F
-22 to 122 F
Humidity
5 to 95%, non-condensing
5 to 95%, condensing
Heaters
None
Imager window, display and dock contacts
Battery (one included)
BT-80, 7000 mAh
BT-80C, 7000 mAh, low-temperature cells
Typical runtime per battery
12 h at 70 F; 9.5 h at 34 F; 4 h at -10 F
11.5 h at 70 F; 9.5 h at 34 F; 5.5 h at -10 F; 4.5 h at
-20 F
Battery change
Hot swap, 60 s
Hot swap, 60 s
Charging
4.5 h, 32 to 104 F
4.5 h, 32 to 104 F
Wi-Fi
6E
6E
Accessories
CR5-80, BC8-80, TC-80PT
CR5-80, BC8-80, TC-80PT
2. Corvane handhelds, earlier models
Model
Shipped
Shipped with
Latest OS from Corvane
Memory
Notes
TX40, TX40-CS
2016-2019
Android 8.1
Android 10
2 or 4 GB
End of service 6/30/2024
TX60
2020-2023
Android 10
Android 13 (4 GB units). 3 GB
units stay on Android 10
3 or 4 GB
Shares BT-80, CR5-80, BC8-80,
TC-80PT
TX60-CS
2020-2023
Android 10
Android 13
4 GB
Shares BT-80C, CR5-80, BC8-80,
TC-80PT. Heated as TX80-CS
In every Corvane family the suffix -CS marks the cold storage variant.
3. Corvane vehicle-mount computers
VX12
VX12-CS
VX10 / VX10-CS (2019-2022)
Display
12.1 in. resistive touch
12.1 in. resistive touch, heated
10.4 in.; heated on -CS
Processor / memory
Core i3-1215UE / 8 GB
Core i3-1215UE / 8 GB
Atom x7-E3950 / 4 GB
Operating system
Windows 11 IoT Enterprise
Windows 11 IoT Enterprise
Windows 10 as ordered
Operating temperature
-22 to 122 F
-22 to 122 F
-22 to 122 F
Humidity
10 to 90%, non-condensing
10 to 95%, condensing
Non-condensing; -CS condensing
Internal heaters
None
Display, SSD, connectors
-CS only
Input power
10 to 60 VDC
10 to 60 VDC, 180 W with heaters
on
10 to 60 VDC
Mounting kit
MK-VX12
MK-VX12
Own kit

--- page 2 of 3 ---
Cajon Pass Technology Supply   Datasheet extracts for Q26-0117
Page 2
4. Halden 6800 series access switches
6848MX
6824MX
Multigigabit ports (1/2.5/5G), IEEE 802.3bt
12
8
Gigabit ports, IEEE 802.3at
36
16
Uplinks
4x SFP+ (1/10G)
4x SFP+ (1/10G)
Power supply as shipped
1x 1100 W
1x 715 W
PoE budget, one supply
740 W
370 W
PoE budget, two supplies, combined mode
1,440 W
740 W
PoE budget, two supplies, redundant mode
740 W
370 W
Base draw, no PoE
180 W
120 W
Operating temperature
23 to 113 F
23 to 113 F
Height
1U
1U
Stacking
Up to 8, either model, two cables
per switch pair
Same
PoE power is reserved per port when the device links, according to the IEEE class it presents. It is not reduced when the
device draws less.
5. Halden access points
AP-635E
AP-675X
AP-635E in ENC-635H enclosure
Radios
Wi-Fi 6E, tri-band
Wi-Fi 6E, tri-band
Wi-Fi 6E, tri-band
Operating temperature
-4 to 122 F
-40 to 149 F
-40 to 122 F
Housing
IP54
IP67, condensing
NEMA 4X, thermostat heater
Ethernet
1x 2.5G
1x 2.5G
1x 2.5G
PoE class
Class 4
Class 6
Class 6
Power at device, typical / max
17 W / 25.5 W
29 W / 51 W
34 W / 51 W
6. Other powered devices on the Building C schedule
Device
PoE class
Power at device, typical / max
IP camera, fixed dome
Class 3
7 W / 12.95 W
IP camera, heated
Class 4
16 W / 25.5 W
IP phone
Class 2
3 W / 6.49 W
Time clock
Class 3
9 W / 12.95 W
Door controller, floor scale terminal, label printer, workstation
Not PoE
7. Transceivers and trunks
Part
Description
SFP-10G-SR
10GBASE-SR, 850 nm, LC duplex, multimode
SFP-10G-LR
10GBASE-LR, 1310 nm, LC duplex, single-mode
OM4-300 / -600 / -800
12 strands, 50/125 laser-optimized multimode, LC duplex both ends, factory tested
OS2-600 / -800
12 strands, 9/125 single-mode, LC duplex both ends, factory tested

--- page 3 of 3 ---
Cajon Pass Technology Supply   Datasheet extracts for Q26-0117
Page 3
8. Tarrow UPS
UPS-1500RT
UPS-3000RT
Capacity
1500 VA / 1350 W
3000 VA / 2700 W
Plug
NEMA 5-15P
NEMA L5-30P
Height
2U, plus 2U per battery module
2U, plus 2U per battery module
Operating temperature
32 to 104 F
32 to 104 F
Extended battery module
EBM-1500, up to 2
EBM-3000, up to 2
Battery
Sealed lead-acid. Design life 5 years at 77 F;
halves for each 15 F above
Same
UPS-1500RT runtime in minutes by load
Load
400 W
600 W
800 W
1,000 W
1,200 W
No module
24
14
9
6
4
1 module
88
57
41
32
25
2 modules
155
101
73
57
46
UPS-3000RT runtime in minutes by load
Load
800 W
1,200 W
1,600 W
2,000 W
2,400 W
No module
23
14
9
6
4
1 module
74
48
34
26
20
2 modules
128
83
60
46
37
9. Cabinet
CAB-12W: 12U usable, 24 in. deep, thermostat fan with filter. Contractor patch panels take 1U for every 24 drops. A fiber
tray takes 1U.
```

## Device\_Register\_2026-01-05.csv

[Open the file](inputs/Device_Register_2026-01-05.csv) · CSV table, 67 KB

| asset\_tag | serial | class | model | cpu | memory\_gb | os | site | ownership | lease\_end | condition\_grade | status | mdm\_enrolled | purchase\_date | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AFD-20106 | C860288595 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | A | In service | Y | 2022-05-06 |   |
| AFD-20107 | C447502961 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2021-01-27 |   |
| AFD-20111 | C641096569 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | B | In service | Y | 2022-01-15 |   |
| AFD-20115 | C334319035 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-06-05 |   |
| AFD-20121 | C324089113 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | B | In service | Y | 2021-11-17 |   |
| AFD-20127 | C275658957 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-10-12 |   |
| AFD-20133 | C122059086 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2022-01-20 |   |
| AFD-20135 | C568274078 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2021-01-03 |   |
| AFD-20141 | C995508369 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-06-06 |   |
| AFD-20147 | C880292785 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2021-09-10 |   |
| AFD-20151 | C782590562 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | B | In service | Y | 2021-03-02 |   |
| AFD-20155 | C560350277 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | A | In service | Y | 2022-09-18 |   |
| AFD-20160 | C378060848 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-02-07 |   |
| AFD-20161 | C831253132 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2022-02-01 |   |
| AFD-20164 | C737378363 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2021-02-20 |   |
| AFD-20167 | C238441859 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-03-22 |   |
| AFD-20173 | C688530524 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | B | In service | Y | 2021-09-18 |   |
| AFD-20175 | C662243806 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2022-09-05 |   |
| AFD-20179 | C199288980 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-06-01 |   |
| AFD-20183 | C636642753 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2021-05-08 |   |
| AFD-20185 | C971035547 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2022-02-12 |   |
| AFD-20191 | C932986730 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2022-12-18 |   |
| AFD-20192 | C877726056 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | A | In service | Y | 2021-12-01 |   |
| AFD-20198 | C633237808 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | A | In service | Y | 2022-11-23 |   |
| AFD-20204 | C751910435 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | A | In service | Y | 2021-04-05 |   |
| AFD-20206 | C967174983 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2021-09-15 |   |
| AFD-20207 | C423826735 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2021-01-21 |   |
| AFD-20212 | C498803354 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | A | In service | Y | 2022-08-25 |   |
| AFD-20217 | C848966577 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | B | In service | Y | 2022-03-23 |   |
| AFD-20222 | C675816443 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | B | In service | Y | 2022-04-22 |   |
| AFD-20224 | C613903503 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | B | In service | Y | 2022-02-13 |   |
| AFD-20230 | C750701817 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | C | In service | Y | 2022-05-16 |   |
| AFD-20235 | C927149265 | Handheld | TX60-CS |   | 4 | Android 10 | B | Owned |   | C | In service | Y | 2021-01-23 |   |
| AFD-20237 | C824060661 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | C | In service | Y | 2021-12-27 |   |
| AFD-20239 | C421856650 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | D | In service | Y | 2021-05-11 | Cracked window |
| AFD-20242 | C273248469 | Handheld | TX60-CS |   | 4 | Android 11 | B | Owned |   | D | In service | Y | 2022-05-12 | Cracked window |
| AFD-20244 | C598912160 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | A | In service | Y | 2022-05-24 |   |
| AFD-20250 | C451903889 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | B | In service | Y | 2021-10-05 |   |
| AFD-20254 | C954232022 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | B | In service | Y | 2021-08-07 |   |
| AFD-20257 | C671198535 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | B | In service | Y | 2022-06-11 |   |
| AFD-20258 | C775047608 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | A | In service | Y | 2021-04-26 |   |
| AFD-20260 | C347044744 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | A | In service | Y | 2022-06-03 |   |
| AFD-20266 | C192510417 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | A | In service | Y | 2021-11-16 |   |
| AFD-20272 | C569984504 | Handheld | TX60-CS |   | 4 | Android 11 | B | Leased | 2026-06-30 | A | In service | Y | 2022-06-17 |   |
| AFD-20278 | C740437582 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2018-11-14 |   |
| AFD-20284 | C768914761 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | B | In service | Y | 2017-03-16 |   |
| AFD-20288 | C598303290 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2018-03-15 |   |
| AFD-20293 | C675259353 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | B | In service | Y | 2018-08-20 |   |
| AFD-20297 | C825598609 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2017-08-07 |   |
| AFD-20301 | C509091810 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | B | In service | Y | 2017-07-11 |   |
| AFD-20303 | C688196516 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2017-07-18 |   |
| AFD-20305 | C243707094 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2017-04-25 |   |
| AFD-20308 | C146648114 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2017-04-02 |   |
| AFD-20313 | C329096650 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2017-09-25 |   |
| AFD-20317 | C611389447 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2018-06-27 |   |
| AFD-20320 | C413824216 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | B | In service | Y | 2017-01-21 |   |
| AFD-20322 | C982639288 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | A | In service | Y | 2017-04-26 |   |
| AFD-20329 | C465229742 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | B | In service | Y | 2018-03-23 |   |
| AFD-20335 | C945283218 | Handheld | TX40-CS |   | 4 | Android 8.1 | B | Owned |   | B | In service | Y | 2018-11-16 |   |

… (657 more rows in the original file)

## FW\_Building\_C\_open\_items.eml

[Open the file](inputs/FW_Building_C_open_items.eml) · email, 5 KB

```
From: Graciela Sanders <gsanders@arlanzafoodservice.com>
To: Hiroshi Howell <hhowell@arlanzafoodservice.com>
Date: Tue, 13 Jan 2026 07:52:10 -0800
Subject: FW: RE: RE: Building C - open items before we order

Hiroshi,

The whole thread, so you have it first hand. Dates in here are the dates.

G.

-----------------------------------------------
From: Jacqueline Abernathy
Sent: Monday, January 12, 2026 4:36 PM
To: Graciela Sanders; Kwame Hunter; Winona Castillo
Cc: Svetlana Jordan; Deepa Scott
Subject: RE: RE: Building C - open items before we order

Purchase orders go out Friday, January 30. Count lead times from that date. Cajon Pass will not expedite the VX12-CS at any price, the factory is sold out, and 18 weeks is what they will sign to. Everything else in the book they are comfortable with. The 10-week items are factory configured and they will not shorten those either.

Rental units are theirs, not the factory's. They have a pool of 15 and will hold them for us until February 6.

Jacqueline Abernathy
Procurement

-----------------------------------------------
From: Kwame Hunter
Sent: Monday, January 12, 2026 2:10 PM
To: Graciela Sanders; Winona Castillo
Cc: Svetlana Jordan; Deepa Scott; Jacqueline Abernathy
Subject: RE: RE: Building C - open items before we order

Opening sequence, final from my side:

- Wave 1 first operating day is Monday, May 18.
- Site B works its normal schedule through its last shift on Friday, June 12. We are running product down there and I need every scanner and truck they have until that shift ends. Then B is closed.
- Wave 2 is Monday, June 29. Those are the B people plus new hires, and the B trucks come over with them.

The handover overlaps between shifts are in the labor agreement. I can't move them for equipment.

Count the open reqs in the roster. They will be filled by May.

The label printers and monitors at B are junk, leave them out of it.

On closets, Winona showed me a version with one at the dock office and one in the engine room and nothing else. That gets every drop, and it saves me giving up the QC office wall and the vestibule. I'd like to go that way. Svetlana's people keep that room spotless and it is the only one on the generator.

Kwame

-----------------------------------------------
From: Svetlana Jordan
Sent: Monday, January 12, 2026 11:25 AM
To: Graciela Sanders; Winona Castillo; Kwame Hunter
Cc: Deepa Scott
Subject: RE: Building C - open items before we order

Refrigeration schedule. Pull-down of the freezer starts Monday, March 30. Anything that hangs from the ceiling panels in there has to be up, cabled and sealed before that, because the panel contractor will not cut or anchor into a cold envelope and after pull-down nobody is on lifts in there. The cabling crew needs the access points for the freezer on site by Monday, March 9 to make it.

Design temperatures: freezer -10 F, ice cream room -20 F, cooler 34 F, dock 38 F. People and trucks go back and forth between the freezer and the dock all shift. The doors are fast but it is August in Riverside half the year.

P1, P2 and P3 are the only penetrations the panel warranty allows. There will not be a fourth.

I have no objection to any of the rooms on my list for wall space or receptacles. I was only asked about those two things.

Svetlana Jordan
Facilities

-----------------------------------------------
From: Winona Castillo
Sent: Friday, January 9, 2026 3:48 PM
To: Graciela Sanders; Svetlana Jordan; Kwame Hunter
Cc: Deepa Scott
Subject: RE: Building C - open items before we order

AP count and positions are final, they come from the predictive survey. I have left the AP model open on the schedule.

The core pair (PO 44718) takes 10GBASE-SR and has 24 SFP+ cages free. The optics for both ends of our uplinks are ours to buy.

The old tenant's fiber from TR-1 to the dock office is still in the tray. I had it tested before Christmas and all 12 strands pass for loss and continuity, so there may be a trunk we don't have to buy. Your call.

Winona Castillo
Network Engineering

-----------------------------------------------
From: Deepa Scott
Sent: Friday, January 9, 2026 1:15 PM
To: Graciela Sanders
Cc: Winona Castillo
Subject: Building C - open items before we order

Session log and license position are in the folder. Two things about the log. On Saturday, November 22, from 02:00 to 04:59, Site A shows around 300 sessions. Those were hung sessions after a patch, not people, so leave those three hours out. The stretch from Monday, November 17 to Tuesday, November 25 is the Thanksgiving build. It is the busiest we get all year and it is real.

Opening C does not change the work at Site A.

Deepa Scott
WMS Administration
```

## License\_Position\_2025-12-31.pdf

[Open the file](inputs/License_Position_2025-12-31.pdf) · PDF, 4 KB

```
AFD Warehouse Systems   License position 12/31/2025
Page 1
License position, December 31, 2025
Arlanza Foodservice Distributors, Inc. Prepared by D. Scott, WMS Administrator, 1/6/2026
Product
Publisher
Metric
Owned
In use 12/31/2025
Term
Stockwright WMS 5.2
Stockwright
Systems
Peak concurrent
session, company-wide
270 perpetual
See hourly log
Maintenance
paid to
9/30/2026
HostBridge terminal
emulation
HostBridge
Device installed
380
371
Perpetual
FieldGate MDM
FieldGate
Device enrolled
625
583 (A 453, B 130)
Annual, renews
4/1
Labelry Enterprise
Labelry
Printer activated
100
93 (A 88, B 5)
Perpetual
Halden device
management
Halden Networks
Device
Bought with each
device, runs from
its own start date
Annual
Metric notes from the agreements
Stockwright WMS. A session is one sign-on from any client: handheld, vehicle-mount or desktop. The server counts
sessions at all sites together. When the pool is exhausted the next sign-on is refused. There is no grace allowance.
Additional perpetual sessions are sold in blocks of 10, 90-day term sessions in blocks of 5. Term sessions start on the
date chosen on the order and add to the pool for 90 days. They are not restricted to a site.
FieldGate MDM. A license is used from enrollment until the device is removed from the console. Handhelds and
vehicle-mount computers are both enrolled. Additional licenses can be bought one at a time and run to the next 4/1
renewal plus one year.
Labelry. An activation moves to another printer when the first is deactivated. Additional activations are sold in packs of 10.
HostBridge. Needed only for green-screen sessions to WMS 4.x. Sites on the WMS 5.2 native client do not open any.
Session log
File wms_sessions_hourly_2025-11-03_to_2025-12-14.csv. One row per site per hour. Peak is the highest count in the
hour. The log is kept for 42 days, so there is nothing older. Sites A and B were both on 5.2 throughout.
```

## Stockwright\_WMS\_5.2\_Client\_Requirements.pdf

[Open the file](inputs/Stockwright_WMS_5.2_Client_Requirements.pdf) · PDF, 3 KB

```
Stockwright Systems   SW-52-CR-07   November 2025
Page 1
Stockwright WMS 5.2
Client requirements and deployment notes
Document SW-52-CR-07, November 2025
1. Android client
Item
Requirement
Android version
11 or later. A device that shipped with an earlier version is supported once the manufacturer's upgrade
to 11 or later has been applied
Memory
4 GB or more
Google Mobile Services
Required
Scanner
Internal imager through the manufacturer's intent interface
Management
Any MDM able to push a signed APK and a configuration file
2. Windows client
Item
Requirement
Windows version
Any 64-bit edition for which Microsoft is still issuing security updates in its regular monthly release on
the date of installation. Devices that get updates only through a paid or enrolled extension program are
not supported
Memory
4 GB or more
Display
1024 x 768 or larger
3. Browser client
Office functions run in current Edge or Chrome. A browser sign-on uses a session in the same way as any other client.
4. Network
The client holds a persistent connection. Plan for at least -67 dBm at the device and two access points in view at every
working location. Sessions survive a loss of up to 20 seconds. After that the user signs on again and the first session is
released within five minutes.
5. Terminal emulation
The 5.2 native client replaces the terminal screens used with 4.x. Emulation software is not needed for a site installed on
5.2.
6. Vehicle-mount use
The Android client has a vehicle layout for handhelds in powered truck cradles, with large buttons and audible prompts. It
carries every function of the Windows vehicle client. Select it in the device profile.
7. Printing
Labels are rendered by the customer's label software. Network printers on TCP 9100. One print queue per printer.
```

## TC-101\_BldgC\_Telecom\_Plan\_RevC.pdf

[Open the file](inputs/TC-101_BldgC_Telecom_Plan_RevC.pdf) · PDF, 15 KB

```
1
0'
2
45'
3
90'
4
135'
5
180'
6
225'
7
270'
8
315'
9
360'
10
405'
11
450'
12
495'
13
540'
A
0'
B
34'
C
68'
D
102'
E
136'
F
170'
G
204'
H
238'
J
272'
K
306'
L
340'
FREEZER
-10 F
ICE CREAM RM  -20 F
COOLER
34 F
DRY STORAGE
REFRIGERATED DOCK  38 F   (36 doors, south wall)
BATTERY CHARGING
FRONT OFFICE
REFRIGERATION ENGINE ROOM (NH3)
ELEC. VEST.
VALUE-ADD (PH. 2)
EX. 12-STR MMF 62.5/125 (2004), TR-1 TO TR-2, 455 FT, IN TRAY
AP-001
AP-002
AP-003
AP-004
AP-005
AP-006
AP-007
AP-008
AP-009
AP-010
AP-011
AP-012
AP-013
AP-014
AP-015
AP-016
AP-017
AP-018
AP-019
AP-020
AP-021
AP-022
AP-023
AP-024
AP-025
AP-026
AP-027
AP-028
AP-029
AP-030
AP-031
AP-032
AP-033
AP-034
AP-035
AP-036
AP-037
AP-038
AP-039
AP-040
AP-041
AP-042
AP-043
AP-044
AP-045
AP-046
AP-047
AP-048
AP-049
TR-1
TR-2
TR-3
TR-4
TR-5
TR-6
TR-7
P1  x=120' y=60'
P2  x=180' y=340'
P3  x=70' y=340'
Wireless AP
Camera
Workstation
Label printer
IP phone
Time clock
Door controller
Floor scale
Approved freezer envelope penetration
Telecom space (TR-1 fixed, others candidate)
ARLANZA FOODSERVICE DISTRIBUTORS, INC.
Building C, 6150 Sycamore Canyon Blvd, Riverside, CA
TELECOM PLAN, LEVEL 1
TC-101  REV C
12/19/2025   DRAWN WC   CHECKED SJ
1. Origin at SW building corner. 540 ft x 340 ft.  Grid 45 ft x 34 ft.   2. Main tray at 30 ft AFF throughout, outside the freezer envelope except at P1, P2, P3.   3. Coordinates govern over scaled dimensions. See drop schedule Rev C for heights and dates.   4. Not all drops are labeled for clarity.
```

## wms\_sessions\_hourly\_2025-11-03\_to\_2025-12-14.csv

[Open the file](inputs/wms_sessions_hourly_2025-11-03_to_2025-12-14.csv) · CSV table, 64 KB

| date | hour\_start | site | peak\_concurrent\_sessions | avg\_concurrent\_sessions | avg\_response\_ms |
|---|---|---|---|---|---|
| 2025-11-03 | 00:00 | A | 116 | 104.3 | 191 |
| 2025-11-03 | 00:00 | B | 77 | 64.8 | 250 |
| 2025-11-03 | 01:00 | A | 107 | 93.4 | 184 |
| 2025-11-03 | 01:00 | B | 80 | 71.4 | 270 |
| 2025-11-03 | 02:00 | A | 96 | 84.2 | 254 |
| 2025-11-03 | 02:00 | B | 71 | 59.9 | 198 |
| 2025-11-03 | 03:00 | A | 87 | 75.8 | 267 |
| 2025-11-03 | 03:00 | B | 58 | 51.5 | 255 |
| 2025-11-03 | 04:00 | A | 118 | 106.6 | 264 |
| 2025-11-03 | 04:00 | B | 54 | 49.7 | 268 |
| 2025-11-03 | 05:00 | A | 124 | 108.3 | 208 |
| 2025-11-03 | 05:00 | B | 50 | 45.6 | 261 |
| 2025-11-03 | 06:00 | A | 148 | 128.2 | 297 |
| 2025-11-03 | 06:00 | B | 45 | 41.3 | 223 |
| 2025-11-03 | 07:00 | A | 161 | 141.4 | 206 |
| 2025-11-03 | 07:00 | B | 54 | 47.5 | 178 |
| 2025-11-03 | 08:00 | A | 163 | 147.1 | 228 |
| 2025-11-03 | 08:00 | B | 52 | 44.5 | 172 |
| 2025-11-03 | 09:00 | A | 168 | 148.8 | 259 |
| 2025-11-03 | 09:00 | B | 52 | 46.5 | 257 |
| 2025-11-03 | 10:00 | A | 171 | 154.3 | 194 |
| 2025-11-03 | 10:00 | B | 48 | 41.8 | 219 |
| 2025-11-03 | 11:00 | A | 173 | 157.1 | 200 |
| 2025-11-03 | 11:00 | B | 46 | 41.3 | 235 |
| 2025-11-03 | 12:00 | A | 161 | 146.2 | 207 |
| 2025-11-03 | 12:00 | B | 50 | 43.5 | 265 |
| 2025-11-03 | 13:00 | A | 162 | 146.5 | 256 |
| 2025-11-03 | 13:00 | B | 45 | 39.5 | 267 |
| 2025-11-03 | 14:00 | A | 166 | 145.2 | 284 |
| 2025-11-03 | 14:00 | B | 60 | 51.0 | 179 |
| 2025-11-03 | 15:00 | A | 150 | 129.3 | 216 |
| 2025-11-03 | 15:00 | B | 67 | 56.6 | 171 |
| 2025-11-03 | 16:00 | A | 128 | 116.4 | 192 |
| 2025-11-03 | 16:00 | B | 63 | 52.3 | 260 |
| 2025-11-03 | 17:00 | A | 115 | 97.3 | 219 |
| 2025-11-03 | 17:00 | B | 65 | 54.2 | 279 |
| 2025-11-03 | 18:00 | A | 126 | 110.1 | 281 |
| 2025-11-03 | 18:00 | B | 72 | 65.4 | 198 |
| 2025-11-03 | 19:00 | A | 130 | 114.1 | 240 |
| 2025-11-03 | 19:00 | B | 74 | 62.4 | 188 |
| 2025-11-03 | 20:00 | A | 128 | 115.9 | 192 |
| 2025-11-03 | 20:00 | B | 81 | 69.7 | 185 |
| 2025-11-03 | 21:00 | A | 114 | 101.6 | 181 |
| 2025-11-03 | 21:00 | B | 86 | 74.8 | 204 |
| 2025-11-03 | 22:00 | A | 116 | 102.9 | 291 |
| 2025-11-03 | 22:00 | B | 88 | 75.3 | 263 |
| 2025-11-03 | 23:00 | A | 119 | 99.7 | 213 |
| 2025-11-03 | 23:00 | B | 86 | 74.9 | 216 |
| 2025-11-04 | 00:00 | A | 115 | 103.6 | 291 |
| 2025-11-04 | 00:00 | B | 77 | 69.4 | 235 |
| 2025-11-04 | 01:00 | A | 107 | 96.4 | 215 |
| 2025-11-04 | 01:00 | B | 79 | 70.0 | 210 |
| 2025-11-04 | 02:00 | A | 98 | 84.1 | 200 |
| 2025-11-04 | 02:00 | B | 67 | 57.5 | 263 |
| 2025-11-04 | 03:00 | A | 87 | 73.6 | 213 |
| 2025-11-04 | 03:00 | B | 58 | 51.6 | 253 |
| 2025-11-04 | 04:00 | A | 116 | 96.9 | 281 |
| 2025-11-04 | 04:00 | B | 52 | 44.9 | 219 |
| 2025-11-04 | 05:00 | A | 129 | 119.0 | 295 |

… (1,957 more rows in the original file)
