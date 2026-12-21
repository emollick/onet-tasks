# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ALCC\_Network\_Inventory\_Feb2027.xlsx

[Open the file](inputs/ALCC_Network_Inventory_Feb2027.xlsx) · Excel workbook, 12 KB

**Sheet: Spaces**

| Anacostia Landing Conference Center: spaces |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Checked 30 November 2026, network services. Outlet counts exclude the ceiling outlets used by the installed APs. |   |   |   |   |   |   |   |   |
| Space | Code | Level | Space type | Area sq ft | Closet | Installed APs | Live data outlets | Remarks |
| Potomac Hall | PH | 1 | Exhibit hall | 52000 | TR-1E / TR-1W | 22 | Floor box each booth | Aisles 100 to 300 cable to TR-1E, aisles 400 to 600 to TR-1W |
| Registration Concourse | RC | 1 | Public area | 11000 | TR-1C | 8 | 16 |   |
| Capitol Ballroom | CB | 1 | General session | 30000 | TR-1C | 22 | 16 | Sections A, B and C as one room. Fiber pocket at stage left and at control riser |
| Chesapeake Suite | CS | 1 | Meeting room | 5200 | TR-1C | 4 | 12 | Held by E-27-0208 and E-27-0209 in the week of 7 February |
| Level 2 Foyer | L2 | 2 | Public area | 6800 | TR-2N | 4 | 6 |   |
| Room 201 | 201 | 2 | Meeting room | 2400 | TR-2N | 2 | 8 |   |
| Room 202 | 202 | 2 | Meeting room | 2100 | TR-2N | 2 | 6 |   |
| Room 203 | 203 | 2 | Meeting room | 2600 | TR-2N | 2 | 8 |   |
| Room 204 | 204 | 2 | Meeting room | 2100 | TR-2N | 2 | 6 |   |
| Room 205 | 205 | 2 | Meeting room | 2100 | TR-2N | 2 | 6 |   |
| Room 206 | 206 | 2 | Meeting room | 2600 | TR-2S | 2 | 8 | Outlet 206-5 dead, retired 2025; not in the count |
| Room 207 | 207 | 2 | Meeting room | 2500 | TR-2S | 2 | 6 |   |
| Room 208 | 208 | 2 | Meeting room | 2500 | TR-2S | 2 | 6 |   |
| Rooms 209/210 | 209 | 2 | Meeting room | 3800 | TR-2S | 3 | 12 | Airwall open. Fiber pocket on east wall |
| Room 301 | 301 | 3 | Meeting room | 1400 | TR-3 | 1 | 6 |   |
| Room 302 | 302 | 3 | Meeting room | 1200 | TR-3 | 1 | 10 |   |
| Room 303 | 303 | 3 | Meeting room | 1200 | TR-3 | 1 | 6 | House storage until April 2027 |
| Room 305 | 305 | 3 | Meeting room | 1500 | TR-3 | 1 | 12 |   |
| Room 306 | 306 | 3 | Meeting room | 1300 | TR-3 | 1 | 12 |   |

**Sheet: Closets**

| Telecommunications closets: switch capacity |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| In-use figures are permanent house services, including installed APs. No other group in the week of 7 February uses closet ports except TR-1C, where theirs are already counted. |   |   |   |   |   |   |   |   |
| Copper ports are 1G PoE+. Each closet has 2 x 10G to the core unless noted. |   |   |   |   |   |   |   |   |
| Closet | Switches | Copper ports | Copper in use | PoE budget W | PoE allocated W | 10G SFP+ ports | SFP+ in use | Remarks |
| TR-1E | Access stack, 2 x 48 PoE+ | 96 | 61 | 1480 | 905 | 8 | 2 |   |
| TR-1W | Access stack, 2 x 48 PoE+ | 96 | 68 | 1480 | 870 | 8 | 4 |   |
| TR-1C | Access stack, 3 x 48 PoE+ | 144 | 118 | 2220 | 1610 | 16 | 8 | Core to this closet is 2 x 40G |
| TR-2N | Access stack, 2 x 48 PoE+ | 96 | 66 | 1480 | 1320 | 8 | 2 |   |
| TR-2S | Access stack, 1 x 48 PoE+ | 48 | 34 | 740 | 685 | 8 | 2 | One power supply; second PSU on order NS-PO-4471, due March |
| TR-3 | Access stack, 1 x 48 and 1 x 24 PoE+ | 72 | 42 | 1110 | 880 | 8 | 2 |   |

**Sheet: Internet**

| Event Internet pool: reservations held for other groups |   |   |   |   |
|---|---|---|---|---|
| Event pool: 2,500 Mbps in each direction. The hotel guest and back-of-house shares are separate and are not listed. |   |   |   |   |
| Circuits: two carriers, 10 Gbps ports, diverse entrances, automatic failover. Either one carries the full event pool. |   |   |   |   |
| Reservations are held for the whole of each day shown. |   |   |   |   |
| Job | Group | First day | Last day | Reserved Mbps |
| E-27-0196 | Mid-Atlantic Title Examiners | 2027-01-25 | 2027-01-28 | 400 |
| E-27-0204 | Kalorama Bar Review | 2027-02-01 | 2027-02-05 | 300 |
| E-27-0208 | Atlantic Credit Union Forum | 2027-02-07 | 2027-02-10 | 450 |
| E-27-0209 | Fenwick Street Securities, training day | 2027-02-10 | 2027-02-10 | 250 |
| E-27-0214 | Tri-State School Nutrition Directors | 2027-02-11 | 2027-02-13 | 350 |
| E-27-0220 | Potomac Valley Orchid Show | 2027-02-19 | 2027-02-21 | 100 |

**Sheet: VLAN and IP**

| Event VLAN and address register |   |   |   |   |   |
|---|---|---|---|---|---|
| VLANs | Block | Assigned to | Status | From | To |
| VLAN 10-99 | 10.40.0.0/16 | House and back of house | Permanent |   |   |
| DNS | 10.40.0.53 and 10.40.1.53 | House resolvers, also answer time (UDP 123). Reachable from all segments | Permanent |   |   |
| VLAN 180 | 10.41.8.0/22 | House IP phones | Permanent; event phones join this segment by default |   |   |
| VLAN 200-219 | 10.72.0.0/19 | Hotel guest Wi-Fi overflow | Permanent |   |   |
| VLAN 600-607 | 10.72.32.0/20 | E-27-0208 Atlantic Credit Union Forum | Event | 2027-02-07 | 2027-02-10 |
| VLAN 608-611 | 10.72.48.0/22 | E-27-0209 Fenwick Street Securities | Event | 2027-02-10 | 2027-02-10 |
| VLAN 612-617 | 10.72.52.0/22 | E-27-0214 Tri-State School Nutrition Directors | Event | 2027-02-11 | 2027-02-13 |
| VLAN 620-679 | 10.72.64.0/18 | Free | Event |   |   |
| VLAN 680-699 | 10.72.128.0/17 | Held for network services testing | Permanent |   |   |
| Public | 198.51.100.128/27 | Event public addresses. .129 gateway, .130 to .132 firewalls, .133 to .138 E-27-0208. Rest free | Event |   |   |

**Sheet: Loan Stock**

| Loan equipment, week of 7 February 2027 |   |   |   |   |
|---|---|---|---|---|
| Item | Description | Owned | Committed that week | Remarks |
| NS-AP-L | Loan access point, Wi-Fi 6E, with floor stand | 16 | 6 | PoE+, class 4 |
| NS-SW24 | Loan switch, 24 x 1G PoE+, 4 x 10G SFP+, 370 W | 6 | 2 |   |
| NS-SW48 | Loan switch, 48 x 1G PoE+, 4 x 10G SFP+, 740 W | 5 | 1 |   |
| NS-INJ | Single-port PoE+ injector, 30 W | 12 | 2 |   |
| NS-FIB30 | Fiber patch, 30 m, duplex LC with optics | 24 | 4 | Two per loan switch |

## Harrow\_Point\_Exam\_Site\_Requirements.pdf

[Open the file](inputs/Harrow_Point_Exam_Site_Requirements.pdf) · PDF, 4 KB

```
Harrow Point Assessment
Exam site network requirements: Certified Port Engineer examination
Item
Detail
Client
National Council of Port and Terminal Engineers
Sitting
HP-CPE-2702, Friday 12 February 2027, 08:00 to 12:30
Room
Rooms 209/210 combined, Anacostia Landing Conference Center
Candidates
72
Technical check
Thursday 11 February 2027, 17:00 to 19:00
Contact
Priya Robertson, Examination Delivery Manager,
probertson@harrowpoint-assessment.com
Issued
2 December 2026
1. Equipment we bring
Device
Quantity
Connection
Candidate laptop
72
Wired, 1 drop each
Proctor workstation
2
Wired, 1 drop each
Exam cache appliance
1
Wired, 1 drop, fixed address
Incident report printer
1
Wired, 1 drop
2. Network
• All devices are wired. We do not use Wi-Fi in the exam room.
• One network for the exam devices only, separate from every other user of the building.
• Automatic addressing (DHCP). Please reserve one fixed address for the cache appliance and tell us what it
is.
• The devices must reach each other. Candidate laptops load the exam from the cache appliance.
• No sign-in page, no proxy and no inspection of encrypted traffic on this network.
• Outbound only, to the hosts in section 4. Nothing inbound.
3. Internet
Reserve 1.0 Mbps down and 0.3 Mbps up for each candidate seat. This covers the proctor workstations, the
cache appliance and the printer. The same figure applies to the technical check, when we run all 72 laptops
together. Round-trip delay to our data center should be under 100 ms.
4. Allowed destinations
Host
Port
Use
deliver.harrowpoint-assessment.com
TCP 443
Exam delivery
proctor.harrowpoint-assessment.com
TCP 443
Proctor console
time.harrowpoint-assessment.com
UDP 123
Time
House DNS resolvers
UDP and TCP 53
Name lookup
5. Timing
Drops live by 16:30 on Thursday 11 February. Equipment is removed by 14:00 on Friday 12 February. No
network changes in the building that could affect the room during the sitting, please.
```

## NCPTE\_2026\_WiFi\_Usage\_Export.xlsx

[Open the file](inputs/NCPTE_2026_WiFi_Usage_Export.xlsx) · Excel workbook, 48 KB

**Sheet: About**

| NCPTE 2026 Winter Technical Meeting: Wi-Fi usage export |   |
|---|---|
| Venue | Bienville Convention Center, Mobile, Alabama |
| Dates | 10 to 13 February 2026 |
| Badged attendance | 2031 |
| Readings | 15-minute averages, 07:00 to 19:30 each day, stamped with the start of the interval. Times are local. |
| Devices | Associated clients on all network names in the area |
| Down / Up | Mbps to and from the Internet for Wi-Fi clients in the area |
| Headcounts | Door scans and beam counters. The figure is the fullest the room reached. |
| Access points | Wi-Fi 6E, no per-device speed limit was applied |
| Supplied by | Bienville Convention Center technology office, 4 March 2026, to Dmitri Fisher, NCPTE Information Systems |

**Sheet: Headcounts**

| Room headcounts, February 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Date | Start | End | Area | Space type | Use | Headcount |
| 2026-02-10 | 12:00 | 17:30 | Main Foyer | Public area | Registration | 200 |
| 2026-02-10 | 13:00 | 16:30 | MR 1 | Meeting room | Workshop | 80 |
| 2026-02-10 | 13:00 | 16:30 | MR 2 | Meeting room | Workshop | 66 |
| 2026-02-10 | 13:00 | 16:30 | MR 3 | Meeting room | Workshop | 104 |
| 2026-02-10 | 17:30 | 19:30 | Exhibit Hall D | Exhibit hall | Reception | 910 |
| 2026-02-11 | 07:00 | 08:30 | Main Foyer | Public area | Registration | 215 |
| 2026-02-11 | 08:30 | 10:15 | Grand Hall | General session | Opening session | 1450 |
| 2026-02-11 | 08:30 | 17:30 | Main Foyer | Public area | Registration | 75 |
| 2026-02-11 | 10:15 | 11:00 | Exhibit Hall D | Exhibit hall | Coffee | 1120 |
| 2026-02-11 | 11:00 | 12:15 | MR 1 | Meeting room | Technical session | 118 |
| 2026-02-11 | 11:00 | 12:15 | MR 2 | Meeting room | Technical session | 90 |
| 2026-02-11 | 11:00 | 12:15 | MR 3 | Meeting room | Technical session | 142 |
| 2026-02-11 | 11:00 | 12:15 | MR 4 | Meeting room | Technical session | 75 |
| 2026-02-11 | 11:00 | 12:15 | MR 5 | Meeting room | Technical session | 131 |
| 2026-02-11 | 12:15 | 13:45 | Exhibit Hall D | Exhibit hall | Lunch | 1310 |
| 2026-02-11 | 13:45 | 15:00 | MR 1 | Meeting room | Technical session | 125 |
| 2026-02-11 | 13:45 | 15:00 | MR 2 | Meeting room | Technical session | 84 |
| 2026-02-11 | 13:45 | 15:00 | MR 3 | Meeting room | Technical session | 138 |
| 2026-02-11 | 13:45 | 15:00 | MR 4 | Meeting room | Technical session | 70 |
| 2026-02-11 | 13:45 | 15:00 | MR 5 | Meeting room | Technical session | 120 |
| 2026-02-11 | 15:00 | 15:45 | Exhibit Hall D | Exhibit hall | Coffee | 980 |
| 2026-02-11 | 15:45 | 17:00 | MR 1 | Meeting room | Technical session | 101 |
| 2026-02-11 | 15:45 | 17:00 | MR 2 | Meeting room | Technical session | 72 |
| 2026-02-11 | 15:45 | 17:00 | MR 3 | Meeting room | Technical session | 127 |
| 2026-02-11 | 15:45 | 17:00 | MR 4 | Meeting room | Technical session | 66 |
| 2026-02-11 | 15:45 | 17:00 | MR 5 | Meeting room | Technical session | 110 |
| 2026-02-12 | 07:30 | 16:30 | Main Foyer | Public area | Registration | 60 |
| 2026-02-12 | 08:30 | 10:00 | Grand Hall | General session | General session | 1265 |
| 2026-02-12 | 10:00 | 10:45 | Exhibit Hall D | Exhibit hall | Coffee | 1060 |
| 2026-02-12 | 10:45 | 12:00 | MR 1 | Meeting room | Technical session | 112 |
| 2026-02-12 | 10:45 | 12:00 | MR 2 | Meeting room | Technical session | 85 |
| 2026-02-12 | 10:45 | 12:00 | MR 3 | Meeting room | Technical session | 136 |
| 2026-02-12 | 10:45 | 12:00 | MR 4 | Meeting room | Technical session | 70 |
| 2026-02-12 | 10:45 | 12:00 | MR 5 | Meeting room | Technical session | 122 |
| 2026-02-12 | 12:00 | 13:30 | Exhibit Hall D | Exhibit hall | Lunch | 1200 |
| 2026-02-12 | 13:30 | 14:45 | MR 1 | Meeting room | Technical session | 108 |
| 2026-02-12 | 13:30 | 14:45 | MR 2 | Meeting room | Technical session | 80 |
| 2026-02-12 | 13:30 | 14:45 | MR 3 | Meeting room | Technical session | 133 |
| 2026-02-12 | 13:30 | 14:45 | MR 4 | Meeting room | Technical session | 74 |
| 2026-02-12 | 13:30 | 14:45 | MR 5 | Meeting room | Technical session | 117 |
| 2026-02-13 | 07:30 | 12:00 | Main Foyer | Public area | Registration | 35 |
| 2026-02-13 | 08:30 | 09:45 | MR 1 | Meeting room | Technical session | 92 |
| 2026-02-13 | 08:30 | 09:45 | MR 2 | Meeting room | Technical session | 61 |
| 2026-02-13 | 08:30 | 09:45 | MR 3 | Meeting room | Technical session | 108 |
| 2026-02-13 | 08:30 | 09:45 | MR 4 | Meeting room | Technical session | 58 |
| 2026-02-13 | 08:30 | 09:45 | MR 5 | Meeting room | Technical session | 97 |
| 2026-02-13 | 10:15 | 11:45 | Grand Hall | General session | Closing session | 890 |

**Sheet: Readings**

| Wi-Fi readings by area |   |   |   |   |
|---|---|---|---|---|
| Interval start | Area | Devices | Down Mbps | Up Mbps |
| 2026-02-10 07:00 | Grand Hall | 16 | 1.9 | 0.4 |
| 2026-02-10 07:00 | Exhibit Hall D | 76 | 3.8 | 2.5 |
| 2026-02-10 07:00 | Main Foyer | 26 | 3.5 | 0.4 |
| 2026-02-10 07:00 | MR 1 | 2 | 0.2 | 0.1 |
| 2026-02-10 07:00 | MR 2 | 2 | 0.3 | 0.1 |
| 2026-02-10 07:00 | MR 3 | 2 | 0.4 | 0.1 |
| 2026-02-10 07:00 | MR 4 | 3 | 0.5 | 0.1 |
| 2026-02-10 07:00 | MR 5 | 4 | 0.7 | 0.2 |
| 2026-02-10 07:15 | Grand Hall | 29 | 3.5 | 0.5 |
| 2026-02-10 07:15 | Exhibit Hall D | 110 | 5.2 | 1.6 |
| 2026-02-10 07:15 | Main Foyer | 35 | 2.8 | 1.5 |
| 2026-02-10 07:15 | MR 1 | 4 | 0.9 | 0.2 |
| 2026-02-10 07:15 | MR 2 | 2 | 0.2 | 0.1 |
| 2026-02-10 07:15 | MR 3 | 3 | 0.4 | 0.1 |
| 2026-02-10 07:15 | MR 4 | 4 | 0.5 | 0.1 |
| 2026-02-10 07:15 | MR 5 | 2 | 0.2 | 0.1 |
| 2026-02-10 07:30 | Grand Hall | 21 | 1.2 | 0.6 |
| 2026-02-10 07:30 | Exhibit Hall D | 56 | 7.4 | 1.3 |
| 2026-02-10 07:30 | Main Foyer | 30 | 4.7 | 0.5 |
| 2026-02-10 07:30 | MR 1 | 4 | 0.4 | 0.1 |
| 2026-02-10 07:30 | MR 2 | 2 | 0.3 | 0.1 |
| 2026-02-10 07:30 | MR 3 | 4 | 0.7 | 0.2 |
| 2026-02-10 07:30 | MR 4 | 2 | 0.4 | 0.1 |
| 2026-02-10 07:30 | MR 5 | 2 | 0.4 | 0.1 |
| 2026-02-10 07:45 | Grand Hall | 29 | 2.7 | 0.9 |
| 2026-02-10 07:45 | Exhibit Hall D | 109 | 4.5 | 2.9 |
| 2026-02-10 07:45 | Main Foyer | 34 | 7.9 | 0.6 |
| 2026-02-10 07:45 | MR 1 | 3 | 0.6 | 0.1 |
| 2026-02-10 07:45 | MR 2 | 3 | 0.6 | 0.1 |
| 2026-02-10 07:45 | MR 3 | 3 | 0.6 | 0.1 |
| 2026-02-10 07:45 | MR 4 | 3 | 0.5 | 0.1 |
| 2026-02-10 07:45 | MR 5 | 2 | 0.2 | 0.1 |
| 2026-02-10 08:00 | Grand Hall | 21 | 2 | 0.4 |
| 2026-02-10 08:00 | Exhibit Hall D | 71 | 6.4 | 1.6 |
| 2026-02-10 08:00 | Main Foyer | 35 | 5 | 1.4 |
| 2026-02-10 08:00 | MR 1 | 2 | 0.2 | 0.1 |
| 2026-02-10 08:00 | MR 2 | 3 | 0.5 | 0.1 |
| 2026-02-10 08:00 | MR 3 | 2 | 0.3 | 0 |
| 2026-02-10 08:00 | MR 4 | 3 | 0.2 | 0.1 |
| 2026-02-10 08:00 | MR 5 | 2 | 0.2 | 0.1 |
| 2026-02-10 08:15 | Grand Hall | 15 | 1.3 | 0.4 |
| 2026-02-10 08:15 | Exhibit Hall D | 56 | 4 | 1.7 |
| 2026-02-10 08:15 | Main Foyer | 27 | 3.9 | 0.7 |
| 2026-02-10 08:15 | MR 1 | 3 | 0.2 | 0.1 |
| 2026-02-10 08:15 | MR 2 | 4 | 0.3 | 0.2 |
| 2026-02-10 08:15 | MR 3 | 2 | 0.4 | 0 |
| 2026-02-10 08:15 | MR 4 | 3 | 0.6 | 0.2 |
| 2026-02-10 08:15 | MR 5 | 3 | 0.6 | 0.1 |
| 2026-02-10 08:30 | Grand Hall | 25 | 3.9 | 1 |
| 2026-02-10 08:30 | Exhibit Hall D | 105 | 9.3 | 1.4 |
| 2026-02-10 08:30 | Main Foyer | 35 | 5.2 | 1.3 |
| 2026-02-10 08:30 | MR 1 | 3 | 0.6 | 0.1 |
| 2026-02-10 08:30 | MR 2 | 2 | 0.3 | 0.1 |
| 2026-02-10 08:30 | MR 3 | 2 | 0.3 | 0.1 |
| 2026-02-10 08:30 | MR 4 | 4 | 0.7 | 0.1 |
| 2026-02-10 08:30 | MR 5 | 4 | 0.7 | 0.2 |
| 2026-02-10 08:45 | Grand Hall | 30 | 2.7 | 0.6 |
| 2026-02-10 08:45 | Exhibit Hall D | 86 | 8.2 | 1.7 |

… (1,542 more rows in the original file)

## NCPTE\_2027\_Exhibitor\_Internet\_Orders.csv

[Open the file](inputs/NCPTE_2027_Exhibitor_Internet_Orders.csv) · CSV table, 5 KB

| Order No | Order Date | Booth | Exhibitor | Service | Drops | Devices | Public IPs | Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| EX-2001 | 2026-10-12 | 524 | Fairlead Wire Rope | WIRED-SH | 1 | 4 | 0 | Confirmed |   |
| EX-2002 | 2026-10-12 | 318 | BayGrid Shore Power | WIRED-SH | 1 | 2 | 0 | Confirmed | Drop to demo table, front left |
| EX-2003 | 2026-10-13 | 216 | Foreshore Planning | WIRED-SH | 1 | 2 | 0 | Confirmed |   |
| EX-2004 | 2026-10-14 | 626 | Bulkhead Composites | WIFI-EX | 0 | 3 | 0 | Confirmed |   |
| EX-2005 | 2026-10-19 | 405 | Harborline Crane Services | WIRED-SH | 1 | 3 | 0 | Superseded |   |
| EX-2006 | 2026-10-22 | 611 | Transom Vehicles | WIRED-SH | 1 | 1 | 0 | Confirmed | Drop to demo table, front left |
| EX-2007 | 2026-10-23 | 509 | Trident Rubber | WIFI-EX | 0 | 2 | 0 | Confirmed |   |
| EX-2008 | 2026-10-23 | 417 | Slipway Simulation | WIRED-D50 | 2 | 12 | 2 | Confirmed | Terminal simulator, cloud hosted |
| EX-2009 | 2026-10-26 | 419 | Shoal Creek Aggregates | WIRED-SH | 1 | 2 | 0 | Confirmed | Drop at back corner of booth |
| EX-2010 | 2026-10-26 | 512 | Breakwater Insurance Services | WIRED-D10 | 1 | 6 | 0 | Superseded |   |
| EX-2011 | 2026-10-27 | 503 | Northpier Automation | WIRED-D10 | 1 | 3 | 1 | Confirmed |   |
| EX-2012 | 2026-10-29 | 518 | Terrapin Geotechnical | WIRED-SH | 1 | 2 | 0 | Confirmed |   |
| EX-2013 | 2026-10-29 | 101 | Riverstage Forecasting | WIRED-SH | 1 | 1 | 0 | Confirmed |   |
| EX-2014 | 2026-10-29 | 316 | Portolan Mapping | WIRED-SH | 1 | 2 | 0 | Cancelled | Exhibitor withdrew |
| EX-2015 | 2026-10-29 | 630 | Container Yard Robotics | WIRED-SH | 1 | 2 | 0 | Confirmed |   |
| EX-2016 | 2026-11-02 | 309 | Saltmarsh Environmental | WIRED-SH | 1 | 2 | 0 | Superseded |   |
| EX-2017 | 2026-11-03 | 620 | Pilotage Data Services | WIRED-D10 | 1 | 4 | 1 | Confirmed |   |
| EX-2018 | 2026-11-03 | 408 | Gullwing Drones | WIRED-SH | 1 | 2 | 0 | Confirmed | Drop at back corner of booth |
| EX-2019 | 2026-11-04 | 514 | Chesa Conveyor Works | WIRED-SH | 1 | 3 | 0 | Confirmed |   |
| EX-2020 | 2026-11-04 | 628 | Outfall Monitoring Inc. | WIRED-SH | 1 | 4 | 0 | Confirmed | Drop to demo table, front left |
| EX-2021 | 2026-11-04 | 303 | Sandbar Instruments | WIRED-SH | 1 | 1 | 0 | Confirmed |   |
| EX-2022 | 2026-11-05 | 108 | Tidemark Fender Systems | WIRED-SH | 1 | 3 | 0 | Confirmed | Own switch |
| EX-2023 | 2026-11-05 | 604 | Bluefin Hose &amp; Coupling | WIRED-D10 | 1 | 2 | 0 | Cancelled | Exhibitor withdrew |
| EX-2024 | 2026-11-06 | 201 | Brightwater Dredging | WIRED-SH | 1 | 2 | 0 | Confirmed |   |
| EX-2025 | 2026-11-12 | 617 | Cutwater Lidar | WIRED-SH | 1 | 3 | 0 | Confirmed |   |
| EX-2026 | 2026-11-12 | 506 | Beacon Aids to Navigation | WIRED-SH | 1 | 2 | 0 | Confirmed |   |
| EX-2027 | 2026-11-13 | 623 | Lockhaven Hydraulics | WIRED-SH | 1 | 1 | 0 | Confirmed | Own switch |
| EX-2028 | 2026-11-13 | 306 | Draftline Survey | WIRED-D50 | 2 | 9 | 2 | Confirmed | Live remote-operation demonstration |
| EX-2029 | 2026-11-17 | 603 | Wharfstone Precast | WIRED-SH | 1 | 2 | 0 | Confirmed | Power ordered separately |
| EX-2030 | 2026-11-17 | 320 | Capstan Training Institute | WIRED-SH | 1 | 1 | 0 | Confirmed | Own switch |
| EX-2031 | 2026-11-18 | 206 | Ballast Point Pumps | WIRED-D10 | 1 | 3 | 1 | Confirmed |   |
| EX-2032 | 2026-11-19 | 411 | Ironclad Piling | WIFI-EX | 0 | 2 | 0 | Confirmed |   |
| EX-2033 | 2026-11-19 | 218 | Gantry Dynamics | WIRED-D10 | 1 | 4 | 0 | Confirmed |   |
| EX-2034 | 2026-11-19 | 414 | Hawser Logistics | WIRED-SH | 1 | 2 | 0 | Confirmed | Power ordered separately |
| EX-2035 | 2026-11-20 | 601 | Sextant Positioning | WIRED-SH | 1 | 1 | 0 | Confirmed | Own switch |
| EX-2036 | 2026-11-23 | 608 | Berthwise | WIRED-D50 | 2 | 10 | 1 | Confirmed | Remote crane cab demo, low latency |
| EX-2037 | 2026-11-23 | 315 | Windlass Power | WIRED-D10 | 1 | 2 | 1 | Confirmed |   |
| EX-2038 | 2026-11-23 | 209 | Ridgeport Rail Products | WIFI-EX | 0 | 4 | 0 | Confirmed |   |
| EX-2039 | 2026-11-24 | 501 | Coastal Datum Group | WIRED-SH | 2 | 2 | 0 | Confirmed | One drop each end of booth |
| EX-2040 | 2026-11-25 | 103 | Halyard Scales | WIFI-EX | 0 | 5 | 0 | Confirmed |   |
| EX-2041 | 2026-11-25 | 606 | Estuary Modeling Group | WIRED-SH | 1 | 4 | 0 | Confirmed |   |
| EX-2042 | 2026-11-25 | 614 | Keel &amp; Anchor Coatings | WIFI-EX | 0 | 2 | 0 | Confirmed |   |
| EX-2043 | 2026-11-27 | 119 | Osprey Marine Survey | WIRED-SH | 1 | 2 | 0 | Confirmed | Power ordered separately |
| EX-2044 | 2026-11-27 | 424 | Deepwell Sonar | WIRED-SH | 1 | 3 | 0 | Confirmed |   |
| EX-2045 | 2026-11-30 | 521 | Yardarm Terminal Systems | WIFI-EX | 0 | 4 | 0 | Confirmed |   |
| EX-2046 | 2026-12-01 | 422 | Mooring Analytics | WIRED-SH | 1 | 3 | 0 | Confirmed |   |
| EX-2047 | 2026-12-01 | 204 | Marlinspike Tools | WIRED-SH | 2 | 2 | 0 | Confirmed | One drop each end of booth |
| EX-2048 | 2026-12-02 | 301 | Pierhead Lighting | WIRED-SH | 1 | 3 | 0 | Confirmed |   |
| EX-2049 | 2026-12-02 | 312 | Delmar Bollard Company | WIRED-SH | 1 | 3 | 0 | Confirmed |   |
| EX-2050 | 2026-12-02 | 115 | Landfall Security Systems | WIRED-D25 | 2 | 6 | 1 | Confirmed | VPN back to head office |
| EX-2051 | 2026-12-03 | 112 | Quayside Software | WIRED-SH | 1 | 1 | 0 | Confirmed | Drop at back corner of booth |
| EX-2052 | 2026-12-03 | 213 | Pamlico Steel Fabricators | WIRED-SH | 1 | 1 | 0 | Confirmed | Power ordered separately |
| EX-2053 | 2026-12-03 | 105 | Seawall Engineering Partners | WIRED-SH | 1 | 1 | 0 | Confirmed | Drop to demo table, front left |
| EX-2054 | 2026-12-03 | 403 | Castine Corrosion Control | WIRED-SH | 1 | 2 | 0 | Confirmed |   |
| EX-2055 | 2026-12-04 | 405 | Harborline Crane Services | WIRED-D25 | 1 | 5 | 1 | Confirmed | Replaces EX-2005 |
| EX-2056 | 2026-12-04 | 512 | Breakwater Insurance Services | WIRED-D25 | 1 | 6 | 0 | Confirmed | Replaces EX-2010 |
| EX-2057 | 2026-12-04 | 309 | Saltmarsh Environmental | WIFI-EX | 0 | 5 | 0 | Confirmed | Replaces EX-2016 |

## NCPTE\_2027\_Program\_and\_Equipment\_v3.xlsx

[Open the file](inputs/NCPTE_2027_Program_and_Equipment_v3.xlsx) · Excel workbook, 14 KB

**Sheet: Event**

| NCPTE 2027 Winter Technical Meeting: event information |   |
|---|---|
| Event | NCPTE 2027 Winter Technical Meeting |
| Organizer | National Council of Port and Terminal Engineers |
| Venue | Anacostia Landing Conference Center |
| Venue job number | E-27-0211 |
| Dates | Tuesday 9 February to Friday 12 February 2027 |
| Contractor access from | Tuesday 9 February 2027, 06:00 |
| Load-out complete | Friday 12 February 2027, 18:00 |
| Badged: attendees | 2150 |
| Badged: exhibitor personnel | 310 |
| Badged: NCPTE staff and contractors | 45 |
| Wi-Fi network names requested | NCPTE2027 - attendees, one password for the meeting, all spaces |
|   | NCPTE-Staff - staff laptops, scanners and tablets, all spaces |
|   | NCPTE-Exhibitor - exhibitors who ordered WIFI-EX, Potomac Hall only |
| Contacts |   |
| Meetings | Victoria Hunter, Director of Meetings |
| Exhibits | Lisa Crabtree, Exhibits Manager |
| Registration systems | Yuki Ray, Registration Systems Manager |
| Audio-visual production | Joe Cunningham, Palisade Event Production |
| Examination | Priya Robertson, Harrow Point Assessment |
| Version | 3, issued 9 December 2026 |

**Sheet: Program by Room**

| Program by room with expected headcount |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Headcounts are the number of people expected in the room at its fullest during the session. |   |   |   |   |   |   |   |
| Date | Start | End | Room | Session or use | Expected headcount | Wi-Fi needed | Notes |
| 2027-02-09 | 07:00 | 17:30 | Potomac Hall | Exhibitor move-in | 180 | Y | Booth services live from 12:00 |
| 2027-02-09 | 07:00 | 17:30 | Room 305 | NCPTE staff office | 22 | Y |   |
| 2027-02-09 | 07:00 | 17:30 | Room 306 | Speaker ready room | 12 | Y |   |
| 2027-02-09 | 09:00 | 12:00 | Room 201 | Pre-conference workshop | 95 | Y |   |
| 2027-02-09 | 09:00 | 12:00 | Room 202 | Pre-conference workshop | 70 | Y |   |
| 2027-02-09 | 09:00 | 12:00 | Room 203 | Pre-conference workshop | 120 | Y |   |
| 2027-02-09 | 12:00 | 17:30 | Registration Concourse | Registration and badge collection | 240 | Y |   |
| 2027-02-09 | 13:00 | 16:30 | Room 201 | Pre-conference workshop | 100 | Y |   |
| 2027-02-09 | 13:00 | 16:30 | Room 202 | Pre-conference workshop | 75 | Y |   |
| 2027-02-09 | 13:00 | 16:30 | Room 203 | Pre-conference workshop | 130 | Y |   |
| 2027-02-09 | 13:00 | 16:30 | Room 206 | Pre-conference workshop | 110 | Y |   |
| 2027-02-09 | 13:00 | 17:00 | Room 301 | Board of Directors | 26 | Y |   |
| 2027-02-09 | 15:00 | 17:00 | Capitol Ballroom | Rehearsal and stream test | 25 | Y |   |
| 2027-02-09 | 17:30 | 19:30 | Potomac Hall | Welcome reception and exhibit preview | 1150 | Y |   |
| 2027-02-10 | 07:00 | 10:15 | Potomac Hall | Exhibitors only, hall closed | 140 | Y |   |
| 2027-02-10 | 07:00 | 08:30 | Registration Concourse | Registration and badge collection | 260 | Y |   |
| 2027-02-10 | 07:00 | 17:30 | Room 302 | Press room | 18 | Y |   |
| 2027-02-10 | 07:00 | 17:30 | Room 305 | NCPTE staff office | 22 | Y |   |
| 2027-02-10 | 07:00 | 17:30 | Room 306 | Speaker ready room | 12 | Y |   |
| 2027-02-10 | 08:30 | 10:15 | Capitol Ballroom | Opening General Session | 1780 | Y | Streamed |
| 2027-02-10 | 08:30 | 17:30 | Registration Concourse | Registration and badge collection | 90 | Y |   |
| 2027-02-10 | 08:30 | 10:15 | Room 204 | General Session overflow | 80 | Y | Video feed from Ballroom |
| 2027-02-10 | 08:30 | 10:15 | Room 205 | General Session overflow | 80 | Y | Video feed from Ballroom |
| 2027-02-10 | 10:15 | 11:00 | Potomac Hall | Coffee in exhibits | 1450 | Y |   |
| 2027-02-10 | 11:00 | 12:15 | Potomac Hall | Exhibits open | 620 | Y |   |
| 2027-02-10 | 11:00 | 12:15 | Room 201 | Technical session A1 | 105 | Y | Hybrid: webinar |
| 2027-02-10 | 11:00 | 12:15 | Room 202 | Technical session A2 | 90 | Y |   |
| 2027-02-10 | 11:00 | 12:15 | Room 203 | Technical session A3 | 175 | Y | Hybrid: webinar |
| 2027-02-10 | 11:00 | 12:15 | Room 204 | Technical session A4 | 85 | Y |   |
| 2027-02-10 | 11:00 | 12:15 | Room 205 | Technical session A5 | 80 | Y |   |
| 2027-02-10 | 11:00 | 12:15 | Room 206 | Technical session A6 | 165 | Y | Hybrid: webinar |
| 2027-02-10 | 11:00 | 12:15 | Room 207 | Technical session A7 | 150 | Y |   |
| 2027-02-10 | 11:00 | 12:15 | Room 208 | Technical session A8 | 145 | Y |   |
| 2027-02-10 | 12:15 | 13:45 | Potomac Hall | Lunch in exhibits | 1700 | Y |   |
| 2027-02-10 | 12:15 | 13:45 | Room 301 | Standards Committee luncheon | 24 | Y |   |
| 2027-02-10 | 13:45 | 15:00 | Potomac Hall | Exhibits open | 540 | Y |   |
| 2027-02-10 | 13:45 | 15:00 | Room 201 | Technical session B1 | 100 | Y | Hybrid: webinar |
| 2027-02-10 | 13:45 | 15:00 | Room 202 | Technical session B2 | 80 | Y |   |
| 2027-02-10 | 13:45 | 15:00 | Room 203 | Technical session B3 | 170 | Y | Hybrid: webinar |
| 2027-02-10 | 13:45 | 15:00 | Room 204 | Technical session B4 | 90 | Y |   |
| 2027-02-10 | 13:45 | 15:00 | Room 205 | Technical session B5 | 75 | Y |   |
| 2027-02-10 | 13:45 | 15:00 | Room 206 | Technical session B6 | 160 | Y | Hybrid: webinar |
| 2027-02-10 | 13:45 | 15:00 | Room 207 | Technical session B7 | 155 | Y |   |
| 2027-02-10 | 13:45 | 15:00 | Room 208 | Technical session B8 | 150 | Y |   |
| 2027-02-10 | 15:00 | 15:45 | Potomac Hall | Coffee in exhibits | 1250 | Y |   |
| 2027-02-10 | 15:45 | 17:00 | Potomac Hall | Exhibits open | 410 | Y |   |
| 2027-02-10 | 15:45 | 17:00 | Room 201 | Technical session C1 | 95 | Y | Hybrid: webinar |
| 2027-02-10 | 15:45 | 17:00 | Room 202 | Technical session C2 | 70 | Y |   |
| 2027-02-10 | 15:45 | 17:00 | Room 203 | Technical session C3 | 160 | Y | Hybrid: webinar |
| 2027-02-10 | 15:45 | 17:00 | Room 204 | Technical session C4 | 80 | Y |   |
| 2027-02-10 | 15:45 | 17:00 | Room 205 | Technical session C5 | 70 | Y |   |
| 2027-02-10 | 15:45 | 17:00 | Room 206 | Technical session C6 | 150 | Y | Hybrid: webinar |
| 2027-02-10 | 15:45 | 17:00 | Room 207 | Technical session C7 | 140 | Y |   |
| 2027-02-10 | 15:45 | 17:00 | Room 208 | Technical session C8 | 135 | Y |   |
| 2027-02-11 | 07:00 | 17:30 | Room 302 | Press room | 18 | Y |   |
| 2027-02-11 | 07:00 | 17:30 | Room 305 | NCPTE staff office | 22 | Y |   |
| 2027-02-11 | 07:00 | 17:30 | Room 306 | Speaker ready room | 12 | Y |   |

… (47 more rows in the original file)

**Sheet: Equipment**

| Equipment to be connected |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities are the number of devices. Production equipment, exhibitor orders and the examination are in their own documents. |   |   |   |   |   |   |   |
| Location | Equipment | Qty | Connection | Group | First day | Last day | Notes |
| Registration Concourse | Self check-in kiosk | 12 | Wired | Registration | 2027-02-09 | 2027-02-12 | Touch-screen PC |
| Registration Concourse | Counter PC | 8 | Wired | Registration | 2027-02-09 | 2027-02-12 |   |
| Registration Concourse | Badge printer | 6 | Wired | Registration | 2027-02-09 | 2027-02-12 | Fixed address please |
| Registration Concourse | Registration print/cache server | 1 | Wired | Registration | 2027-02-09 | 2027-02-12 | Fixed address please; kiosks and counter PCs print through it |
| Registration Concourse | Card payment terminal | 4 | Wired | Payments | 2027-02-09 | 2027-02-12 | Bank-supplied, outbound only; must not share with anything else |
| Registration Concourse | House IP phone | 2 | Wired | House phone | 2027-02-09 | 2027-02-12 | Powered from the network |
| Registration Concourse | Digital sign player | 3 | Wired | Signage | 2027-02-09 | 2027-02-12 |   |
| Level 2 Foyer | Digital sign player | 2 | Wired | Signage | 2027-02-09 | 2027-02-12 | Own power supplies |
| Potomac Hall | NCPTE stand PC, booth 401 | 2 | Wired | Staff | 2027-02-09 | 2027-02-11 |   |
| Potomac Hall | Digital sign player, booth 401 | 1 | Wired | Signage | 2027-02-09 | 2027-02-11 |   |
| Room 201 | Presentation laptop | 1 | Wired | Presentation | 2027-02-09 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 202 | Presentation laptop | 1 | Wired | Presentation | 2027-02-09 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 203 | Presentation laptop | 1 | Wired | Presentation | 2027-02-09 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 204 | Presentation laptop | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 205 | Presentation laptop | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 206 | Presentation laptop | 1 | Wired | Presentation | 2027-02-09 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 207 | Presentation laptop | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 208 | Presentation laptop | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Pulls slides from the speaker ready server |
| Room 201 | Webinar host PC | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Video meeting service, 1080p both ways |
| Room 203 | Webinar host PC | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Video meeting service, 1080p both ways |
| Room 206 | Webinar host PC | 1 | Wired | Presentation | 2027-02-10 | 2027-02-12 | Video meeting service, 1080p both ways |
| Room 301 | Video conference unit | 1 | Wired | Presentation | 2027-02-09 | 2027-02-10 | Treat as a webinar host PC |
| Room 302 | Press workstation | 6 | Wired | Press | 2027-02-10 | 2027-02-11 |   |
| Room 305 | Staff desktop PC | 4 | Wired | Staff | 2027-02-09 | 2027-02-12 |   |
| Room 305 | Network printer | 2 | Wired | Staff | 2027-02-09 | 2027-02-12 |   |
| Room 305 | House IP phone | 3 | Wired | House phone | 2027-02-09 | 2027-02-12 | Powered from the network |
| Room 306 | Speaker ready PC | 6 | Wired | Presentation | 2027-02-09 | 2027-02-12 |   |
| Room 306 | Speaker ready file server | 1 | Wired | Presentation | 2027-02-09 | 2027-02-12 | Fixed address please; local use only |
| Room 306 | Network printer | 1 | Wired | Presentation | 2027-02-09 | 2027-02-12 |   |
| Various | Staff laptop | 18 | Wi-Fi | Staff Wi-Fi | 2027-02-09 | 2027-02-12 | NCPTE-Staff |
| Various | Badge scanner, handheld | 22 | Wi-Fi | Staff Wi-Fi | 2027-02-09 | 2027-02-12 | NCPTE-Staff; all session rooms and hall doors |
| Various | Tablet | 9 | Wi-Fi | Staff Wi-Fi | 2027-02-09 | 2027-02-12 | NCPTE-Staff |

## NS-014\_Event\_Network\_Requirements\_Standard\_Rev6.docx

[Open the file](inputs/NS-014_Event_Network_Requirements_Standard_Rev6.docx) · Word document, 41 KB

| **Document** | **NS-014 Rev 6**                                         |
|--------------|----------------------------------------------------------|
| Owner        | Dwight Goldberg, Director, Network Services              |
| Applies to   | Conference centers and hotel event space, all properties |
| Replaces     | Rev 5, March 2025                                        |

#### 1. Purpose

**1.1** This standard sets how Network Services turns a client’s event information into a statement of network requirements. The statement goes to the client and to Event Services, and the field team builds from it.

**1.2** Figures from the client take precedence over the planning figures here. Where the client has measured figures from its own event within the last 24 months, use those for Wi-Fi.

#### 2. Wi-Fi demand

**2.1** Work by space type: general session, exhibit hall, public area, meeting room. Every room on Levels 2 and 3 is a meeting room.

**2.2** Devices per person. For each measured session, divide the highest device count by the headcount. Use the highest result in each space type.

**2.3** Mbps per device. For each space type take the single reading with the highest combined throughput (down plus up) and divide its down and its up figure by the devices in that reading. Keep the two directions apart.

**2.4** Round devices per person and Mbps per device to two decimals. Then, for each year between the measured event and the new one, add 10 percent to devices per person and 20 percent to Mbps per device.

**2.5** If there are no measured figures, use Table 1. These already include growth.

| **Table 1. Space type** | **Devices per person** | **Mbps down per device** | **Mbps up per device** |
|-------------------------|------------------------|--------------------------|------------------------|
| General session         | 1.5                    | 0.25                     | 0.08                   |
| Exhibit hall            | 1.2                    | 0.25                     | 0.08                   |
| Public area             | 1.0                    | 0.40                     | 0.10                   |
| Meeting room            | 1.7                    | 0.35                     | 0.10                   |

#### 3. Access points

**3.1** Size each space on its largest headcount of the event. Provide the greater of one access point per 110 devices and one per 2,500 square feet, each rounded up.

**3.2** Where the installed access points are fewer than that, make up the difference with loan access points. Each one takes a live data outlet in the space and a PoE+ port.

**3.3** Broadcast no more than four network names in any space. Attendee and exhibitor networks run with client isolation.

#### 4. Wired drops

**4.1** Provide one drop per wired device, or per drop ordered by an exhibitor. Add spares of 10 percent of the drops in the space, rounded up, with at least one. Count Potomac Hall separately for each closet. Loan access points do not attract spares.

**4.2** Number drops by space code and three digits, for example CB-001. Spares and loan access points are numbered too.

**4.3** Where drops and loan access points together exceed the live outlets in a room, put loan switches in the room and connect all of that room’s event drops and loan access points to them. Each loan switch takes two 10G fiber uplinks to the closet and no copper ports. This does not apply to Potomac Hall booths, which have their own floor boxes.

**4.4** In all other spaces each drop and each loan access point takes one copper port in the closet.

**4.5** Allocate PoE by class: 15.4 W for class 3 (house IP phones are class 3) and 30 W for class 4.

#### 5. Segments and addresses

**5.1** Separate devices by the group they belong to. Payment terminals, examinations and audio networks each have a segment of their own, with no route to other event segments. Every exhibitor with dedicated service has its own segment. Shared-service exhibitors use one segment with port isolation.

**5.2** Size the attendee network on everyone badged, multiplied by the highest devices-per-person figure of any space type (growth included), plus 25 percent for address turnover. No event subnet is larger than a /21. Above that, pool several /21 subnets behind the one network name.

**5.3** For other segments allow 25 percent over the number of devices, rounded up, plus the gateway, and use the next subnet size that holds it. The smallest subnet is a /28. House IP phones join the house phone segment and need no event addresses.

**5.4** Assign VLANs and private addresses from the free range in the register. The gateway is the first usable address in the subnet. Public addresses are given by one-to-one translation from the event public block.

#### 6. Internet

**6.1** For each day find the period in which Wi-Fi demand across all occupied spaces is greatest, taking each direction separately. People counted in a room where Wi-Fi is not needed are left out.

**6.2** Add every wired service in use that day at its full rate, whatever the hour. Use Table 2 where the client gives no figure. Traffic that stays inside the building is not counted. Spare drops carry nothing.

| **Table 2. Wired device**                                            | **Mbps down** | **Mbps up** |
|----------------------------------------------------------------------|---------------|-------------|
| PC, laptop, kiosk or workstation                                     | 2.0           | 1.0         |
| Webinar or video conference host                                     | 5.0           | 5.0         |
| Digital sign player                                                  | 4.0           | 0.5         |
| Printer, card terminal, telephone, server or appliance for local use | 0.1           | 0.1         |
| Exhibitor shared service (WIRED-SH), per drop                        | 5.0           | 2.0         |
| Exhibitor dedicated service (WIRED-D10, D25, D50), per order         | 10, 25, 50    | 10, 25, 50  |

**6.3** Exhibitor services are counted on every day the hall is occupied, including move-in and move-out.

**6.4** Reserve the same figure in both directions. Divide the larger direction by 0.80 and round up to the next 50 Mbps. Compare each day’s figure with what is left of the event Internet pool.

#### 7. Where the building falls short

**7.1** Closet copper ports: add a loan switch in the closet, on two 10G uplinks. Closet PoE: use injectors or a loan switch. Check loan stock for the week.

**7.2** Internet pool: the carrier will raise the pool in steps of 500 Mbps. The order must be placed at least 45 calendar days before the first day it is needed and only after the client accepts in writing. The alternative is a per-device speed limit on the attendee network for the hours concerned, which the client must also accept.

#### 8. The requirements statement

**8.1** One workbook, containing:

- the basis: event, dates, measured figures and design figures used;

- Wi-Fi by space: largest headcount, devices, access points needed, installed and on loan, and network names;

- the drop schedule, one line per drop: number, location, device, segment, PoE, where it connects, first and last day;

- segments and addresses: VLAN, subnet, gateway, dynamic range, reserved addresses, and what each segment may reach;

- Internet by day: Wi-Fi, wired, total, reservation and pool remaining;

- closets and loan equipment: needed against available, with the remedy for any shortfall;

- decisions and confirmations needed from the client, each with a date.

**8.2** The client may change quantities up to 14 calendar days before its first access day. Later changes are handled on site, subject to stock.

## Palisade\_Production\_Network\_Needs\_P-3318.eml

[Open the file](inputs/Palisade_Production_Network_Needs_P-3318.eml) · email, 3 KB

```
From: Joe Cunningham <jcunningham@palisade-production.com>
To: Victoria Hunter <vhunter@ncpte-meetings.org>
Cc: Christine Price <cprice@calvertrhodes-hotels.com>
Date: Tue, 08 Dec 2026 15:42:10 -0500
Subject: NCPTE 2027 - production network needs, Capitol Ballroom (our job P-3318)

Victoria,

Here is the network list for the general sessions. It replaces the one I sent in October.

CAPITOL BALLROOM, wired, all gigabit copper

  Media network
   2   streaming encoders, A and B
   4   show laptops (graphics and playback)
   1   media server
   1   video switcher
   3   robotic cameras, PoE+ (class 4)
   1   caption laptop
   2   remote presenter PCs
   1   intercom base
   1   engineer's laptop

  Audio network (Dante), kept apart from the media network
   1   console
   2   stage boxes
   1   recording PC

ROOMS 204 and 205, wired

   1   video decoder in each room, PoE (class 3), on the media network

Lighting runs on its own switches and needs nothing from the house.

INTERNET

Both encoders run the whole time. Each one sends a 12 Mbps stream to the primary ingest and the same again to the backup ingest. That is four streams leaving the building at once. SRT, UDP 9000-9001 outbound, no inbound rules.
Remote presenter PCs: 6 Mbps each way, per PC.
Captions: 2 Mbps each way.
Everything else on the media network together: 10 down, 2 up.
The audio network does not need the Internet at all.

INSIDE THE BUILDING

The overflow feed is NDI, about 150 Mbps per decoder, unicast from the switcher to 204 and 205. The cameras are NDI too, about 20 Mbps each, and stay in the ballroom.
NDI discovery is mDNS, so please keep every media device in one VLAN, including the two decoders upstairs.
Dante needs multicast handled properly (IGMP snooping with a querier), DSCP-based QoS and Energy Efficient Ethernet off on its ports.

ADDRESSES

We set static addresses on the media network. Please give me a block with at least 40 usable, the gateway, and DNS. No DHCP needed on our part of it.
Dante can be DHCP.

TWO REQUESTS

Encoder A and encoder B on different switches, please, so one failure does not take the stream down.
Drops live by 08:00 on Tuesday 9 February. Stream test is that afternoon at full rate. We stream the general sessions on Wednesday, Thursday and Friday, and strike at 14:00 on Friday.

Regards,
Joe Cunningham
Technical Director, Palisade Event Production
Hyattsville, Maryland
```
