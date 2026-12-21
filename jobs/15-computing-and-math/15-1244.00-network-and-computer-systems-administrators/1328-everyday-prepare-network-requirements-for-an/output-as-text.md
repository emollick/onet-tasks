# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NCPTE\_2027\_Network\_Requirements\_Statement\_E-27-0211.xlsx

[Open the file](output/NCPTE_2027_Network_Requirements_Statement_E-27-0211.xlsx) · Excel workbook, 82 KB

**Sheet: Start Here**

| Network requirements statement |   |   |
|---|---|---|
| NCPTE 2027 Winter Technical Meeting, 9 to 12 February 2027, Anacostia Landing Conference Center, job E-27-0211 |   |   |
| In brief |   |   |
| One thing the building cannot provide: Internet capacity on Wednesday 10 February is 250 Mbps short. We propose a 500 Mbps raise and need your written acceptance by Wednesday 23 December 2026. See Decisions, item 1. |   |   |
| Everything else can be provided with the installed network and loan equipment from our stock: 8 access points, 6 switches and 2 power injectors. See Decisions, item 2. |   |   |
| The statement covers 17 spaces and 266 drops: 224 devices, 34 spares and 8 loan access points. |   |   |
| Quantities can change until Tuesday 26 January 2027. |   |   |
| Where to find your part |   |   |
| For | Drop Schedule: set this filter | Also look at |
| Mr. Cunningham, Palisade | Group: Production media and Production audio | Segments, VLANs 635 and 636. Fixed Addresses for the media block. Closets and Loan for the two ballroom switches. Decisions, item 9. |
| Ms. Robertson, Harrow Point | Group: Examination | Segments, VLAN 640. The cache appliance is 10.72.91.10. Closets and Loan, note on the examination closet. Decisions, items 6 and 10. |
| Ms. Crabtree, exhibits | Group: Exhibitors | Exhibitor Orders, one line per order with drop numbers and network. The NCPTE stand is under Location: Potomac Hall, booth 401. Decisions, items 3, 7 and 8. |
| Ms. Ray, registration systems | Group: Registration and Payments | Segments, VLANs 625 and 626. Fixed Addresses for the server and badge printers. Decisions, items 4, 5 and 6. |
| Ms. Price, Event Services | No filter | Decisions, items 1, 2 and 12. Closets and Loan. |
| Sheets |   |   |
| Decisions | What we propose, what we need, from whom and by when |   |
| Basis | Event, measured figures, design figures, sources and assumptions |   |
| Wi-Fi by Space | Headcount, devices, access points and network names |   |
| Drop Schedule | One line per drop |   |
| Drops by Space | Counts per space against live outlets |   |
| Segments | VLANs, subnets, gateways, address ranges and what each may reach |   |
| Fixed Addresses | Reserved and public addresses, device by device |   |
| Internet by Day | Demand, reservation and what is left; the proposal for Wednesday |   |
| Internet Workings | Wi-Fi by period and wired services by day |   |
| Closets and Loan | Ports, power and loan stock: needed against available |   |
| Exhibitor Orders | Every order line and what was built for it |   |
| Issued 11 December 2026 by Network Services, Calvert &amp; Rhodes Hotels and Conference Centers, to NS-014 Rev 6. |   |   |

**Sheet: Decisions**

| Decisions and confirmations needed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Items 1 and 2 need your decision. Items 3 to 12 are confirmations; the last column says what we do if we hear nothing. |   |   |   |   |   |   |
| Item | Subject | What we propose, and why | What we need | From | By | If we do not hear |
| 1 | Internet capacity, Wednesday 10 February | Your reservation for Wednesday is 2,050 Mbps. The building has 1,800 Mbps left that day, so it is 250 Mbps short. The other three days are within the pool.<br>We propose that the carrier raise the pool by one step of 500 Mbps for that day.<br>The alternative is a speed limit on the attendee network … | Your written acceptance of the 500 Mbps raise, or of the speed limit. The charge is not in the papers we hold; please ask Ms. Price for it before you accept. | Ms. Hunter | 2026-12-23 | We cannot order without your acceptance. The last day to order is Sunday 27 December (45 days before). After that only the speed limit is left. |
| 2 | Loan equipment | The rooms need more than is installed: 8 access points (ballroom 4; one each in 203, 206, 207, 208), 6 switches (ballroom 2, Rooms 209/210 2, Concourse 1, hall closet 1) and 2 power injectors. All are in stock. | Your acceptance, and floor plans that leave space for the access point stands and for the switches in the Concourse, ballroom and Rooms 209/210. If Event Services charges for loan equipment, Ms. Price will tell you. | Ms. Hunter | 2027-01-15 | We hold the equipment and plan on your acceptance. Without it, Wi-Fi in those rooms is below our standard and the Concourse, ballroom and exam room do not have enough outlets. |
| 3 | Final quantities | Quantities can change up to 14 days before your first access day. This includes late exhibitor orders. | Any change to version 3 of the program, the equipment list or the exhibitor orders. | Ms. Hunter, Ms. Crabtree | 2027-01-26 | We build this statement. Later changes are handled on site, if stock allows. |
| 4 | Card payment terminals | The four terminals have a network of their own, outbound only. | The host names and ports the bank requires. | Ms. Ray | 2027-01-15 | We allow outbound TCP 443 only. Terminals that need anything else will not work until we are told. |
| 5 | Badge scanners | The 22 handheld scanners are on staff Wi-Fi and reach the Internet only. They do not reach the registration server. | Whether the scanners must reach the registration server, and on which port. | Ms. Ray | 2027-01-15 | We keep the two networks apart. |
| 6 | Devices with fixed addresses | Addresses are on the Fixed Addresses sheet. | For each device, its hardware (MAC) address, or word that your team will type the address in: registration server and six badge printers (Ms. Ray); speaker ready file server (Ms. Hunter); exam cache appliance (Ms. Robertson). | Ms. Ray, Ms. Hunter, Ms. Robertson | 2027-01-26 | The address must be typed in at the device on the day. |
| 7 | Booths with more devices than drops | 33 of the 44 wired exhibitors list more devices than drops. Each drop connects one device unless the exhibitor brings a switch. Only one of the 33 (Tidemark Fender Systems) says it will. | Confirmation that the exhibitors know this, or orders for more drops. | Ms. Crabtree | 2027-01-26 | One drop per order as listed. We do not supply booth switches. |
| 8 | Exhibitor public addresses | Nine exhibitors ordered 11 public addresses, now assigned. | For each exhibitor, the ports to open inbound and from which addresses, if any. | Ms. Crabtree | 2027-01-26 | The addresses work outbound. Nothing is opened inbound. |
| 9 | Production layout | Encoder A is on the switch at the control riser and encoder B on the switch at stage left. We split the other devices between the two by likely position. | Corrections to the split, and whether the decoders in 204 and 205 can come out after Wednesday. | Mr. Cunningham | 2027-01-15 | We build the split in the Drop Schedule and leave the decoders in until Friday. |
| 10 | Wi-Fi in Rooms 209/210 | The examination uses no Wi-Fi and personal devices are collected at the door. We propose to broadcast no event Wi-Fi in that room, although your request was for all spaces. A badge scanner would have to be used outside the door. | Agreement to leave event Wi-Fi off there. | Ms. Hunter, Ms. Robertson | 2027-01-15 | We leave it off. |
| 11 | Level 2 Foyer | The program shows no activity there, only two signs. The installed Wi-Fi serves about 440 people. | Word of any coffee service, queue or gathering planned for the foyer, with numbers. | Ms. Hunter | 2027-01-26 | No change to the foyer. |
| 12 | Early access for cabling | Access starts at 06:00 on Tuesday 9 February. Rooms 305 and 306 are in use from 07:00 and the ballroom must be live by 08:00. One to two hours is too short to build and test 45 drops. | Access to the ballroom, the Concourse and Rooms 305 and 306 on Monday 8 February, if they are free. | Ms. Price, Ms. Hunter | 2027-01-15 | We start at 06:00 on Tuesday with the ballroom first. Rooms 305 and 306 may be late. |

**Sheet: Basis**

| Basis of the statement |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prepared to NS-014 Rev 6. Design figures come from your 2026 meeting in Mobile, as the standard requires, not from its planning table. |   |   |   |   |   |   |   |   |
| Event |   |   |   |   |   |   |   |   |
| Organizer | National Council of Port and Terminal Engineers |   |   |   |   |   |   |   |
| Dates | Tuesday 9 to Friday 12 February 2027 |   |   |   |   |   |   |   |
| Contractor access | From Tuesday 9 February, 06:00 |   |   |   |   |   |   |   |
| Load-out complete | Friday 12 February, 18:00 |   |   |   |   |   |   |   |
| Badged: attendees | 2150 |   |   |   |   |   |   |   |
| Badged: exhibitor personnel | 310 |   |   |   |   |   |   |   |
| Badged: staff and contractors | 45 |   |   |   |   |   |   |   |
| Badged: total | 2505 |   |   |   |   |   |   |   |
| Devices per person |   |   |   |   |   |   |   |   |
| Space type | Session in 2026 with the highest result | Highest devices | Headcount | Per person (2 decimals) | 2027 design: plus 10% |   |   |   |
| General session | Grand Hall, opening session, Wed 11 Feb | 2059 | 1450 | 1.42 | 1.562 |   |   |   |
| Exhibit hall | Exhibit Hall D, lunch, Thu 12 Feb | 1416 | 1200 | 1.18 | 1.298 |   |   |   |
| Public area | Main Foyer, registration, Tue 10 Feb | 180 | 200 | 0.9 | 0.99 |   |   |   |
| Meeting room | MR 1, technical session, Wed 11 Feb 13:45 | 205 | 125 | 1.64 | 1.804 |   |   |   |
| Mbps per device |   |   |   |   |   |   |   |   |
| Space type | Reading in 2026 with the most combined traffic | Devices | Mbps down | Mbps up | Down per device (2 decimals) | Up per device (2 decimals) | 2027 down: plus 20% | 2027 up: plus 20% |
| General session | Grand Hall, Wed 11 Feb 09:00 | 2008 | 483.4 | 121 | 0.24 | 0.06 | 0.288 | 0.072 |
| Exhibit hall | Exhibit Hall D, Thu 12 Feb 12:30 | 1381 | 277 | 69.3 | 0.2 | 0.05 | 0.24 | 0.06 |
| Public area | Main Foyer, Tue 10 Feb 12:30 | 176 | 61.8 | 12.4 | 0.35 | 0.07 | 0.42 | 0.084 |
| Meeting room | MR 1, Wed 11 Feb 14:15 | 200 | 62.2 | 16.1 | 0.31 | 0.08 | 0.372 | 0.096 |
| Growth is one year, February 2026 to February 2027. Your export counts devices on every network name, so staff and exhibitor Wi-Fi devices are already inside these figures. |   |   |   |   |   |   |   |   |
| Source documents |   |   |   |   |   |   |   |   |
| Program and equipment | NCPTE 2027 Program and Equipment, version 3, issued 9 December 2026 |   |   |   |   |   |   |   |
| Exhibitor orders | NCPTE 2027 Exhibitor Internet Orders, latest order 4 December 2026 |   |   |   |   |   |   |   |
| Wi-Fi measurements | NCPTE 2026 Wi-Fi Usage Export, Bienville Convention Center, 4 March 2026 |   |   |   |   |   |   |   |
| Production network | Palisade P-3318, J. Cunningham, 8 December 2026 (replaces the October list) |   |   |   |   |   |   |   |
| Examination | Harrow Point HP-CPE-2702 requirements, issued 2 December 2026 |   |   |   |   |   |   |   |
| Building | Conference center network inventory, checked 30 November 2026 |   |   |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |   |
| •  The program gives no headcount for the Level 2 Foyer. It is sized on floor area and adds nothing to the Internet figures, because the people who pass through it are already counted in the rooms. |   |   |   |   |   |   |   |   |
| •  Rooms 209/210 have no Wi-Fi demand: the program marks Wi-Fi as not needed, and the examination is fully wired. |   |   |   |   |   |   |   |   |
| •  Signs at the Registration Concourse and at booth 401 have their own power supplies, like those in the Level 2 Foyer. |   |   |   |   |   |   |   |   |
| •  Mr. Cunningham gives one period for all his drops, so the decoders in 204 and 205 stay connected from Tuesday to Friday, although the program shows overflow only on Wednesday. |   |   |   |   |   |   |   |   |
| •  Where the papers give no time for a drop to be live, we use the first program item in that space that needs it. |   |   |   |   |   |   |   |   |
| •  Loan access points and loan switches are our own equipment and are managed on the house network. They take no event addresses. |   |   |   |   |   |   |   |   |
| •  Spares are set to the segment shown. In the Capitol Ballroom and Rooms 209/210 they are left live; elsewhere network services turns one on when you call. |   |   |   |   |   |   |   |   |
| •  The inventory does not record a fiber outlet at the Registration Concourse. Our field team will check the fiber route from there to closet TR-1C before the event. |   |   |   |   |   |   |   |   |

**Sheet: Wi-Fi by Space**

| Wi-Fi by space |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each space is sized on its largest headcount of the event. Access points needed are the greater of one per 110 devices and one per 2,500 sq ft, each rounded up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Space | Code | Space type | Largest headcount | Session | Devices per person | Devices | Area sq ft | APs by devices | APs by area | APs needed | Installed | On loan | Network names broadcast | Notes |
| Potomac Hall | PH | Exhibit hall | 1700 | Lunch in exhibits, Wed 10 Feb 12:15 | 1.298 | 2207 | 52000 | 21 | 21 | 21 | 22 | 0 | NCPTE2027, NCPTE-Staff, NCPTE-Exhibitor |   |
| Registration Concourse | RC | Public area | 260 | Registration and badge collection, Wed 10 Feb 07:00 | 0.99 | 258 | 11000 | 3 | 5 | 5 | 8 | 0 | NCPTE2027, NCPTE-Staff |   |
| Capitol Ballroom | CB | General session | 1780 | Opening General Session, Wed 10 Feb 08:30 | 1.562 | 2781 | 30000 | 26 | 12 | 26 | 22 | 4 | NCPTE2027, NCPTE-Staff | Two on each ballroom loan switch. |
| Level 2 Foyer | L2 | Public area |   | None in the program | 0.99 | 0 | 6800 | 0 | 3 | 3 | 4 | 0 | NCPTE2027, NCPTE-Staff | Four installed access points serve up to 444 people at the design figure. Decisions, item 11. |
| Room 201 | 201 | Meeting room | 105 | Technical session A1, Wed 10 Feb 11:00 | 1.804 | 190 | 2400 | 2 | 1 | 2 | 2 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 202 | 202 | Meeting room | 90 | Technical session A2, Wed 10 Feb 11:00 | 1.804 | 163 | 2100 | 2 | 1 | 2 | 2 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 203 | 203 | Meeting room | 175 | Technical session A3, Wed 10 Feb 11:00 | 1.804 | 316 | 2600 | 3 | 2 | 3 | 2 | 1 | NCPTE2027, NCPTE-Staff | Powered from closet TR-2N. |
| Room 204 | 204 | Meeting room | 90 | Technical session B4, Wed 10 Feb 13:45 | 1.804 | 163 | 2100 | 2 | 1 | 2 | 2 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 205 | 205 | Meeting room | 85 | Technical session D5, Thu 11 Feb 10:45 | 1.804 | 154 | 2100 | 2 | 1 | 2 | 2 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 206 | 206 | Meeting room | 170 | Technical session D6, Thu 11 Feb 10:45 | 1.804 | 307 | 2600 | 3 | 2 | 3 | 2 | 1 | NCPTE2027, NCPTE-Staff | Powered through an injector: closet TR-2S is short of power. |
| Room 207 | 207 | Meeting room | 155 | Technical session B7, Wed 10 Feb 13:45 | 1.804 | 280 | 2500 | 3 | 1 | 3 | 2 | 1 | NCPTE2027, NCPTE-Staff | Powered through an injector: closet TR-2S is short of power. |
| Room 208 | 208 | Meeting room | 150 | Technical session B8, Wed 10 Feb 13:45 | 1.804 | 271 | 2500 | 3 | 1 | 3 | 2 | 1 | NCPTE2027, NCPTE-Staff | Powered from closet TR-2S. |
| Rooms 209/210 | 209 | Meeting room | 0 | Examination: Wi-Fi not needed | 1.804 | 0 | 3800 | 0 | 2 | 2 | 3 | 0 | None | We propose no event Wi-Fi in this room. Decisions, item 10. |
| Room 301 | 301 | Meeting room | 26 | Board of Directors, Tue 9 Feb 13:00 | 1.804 | 47 | 1400 | 1 | 1 | 1 | 1 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 302 | 302 | Meeting room | 18 | Press room, Wed 10 Feb 07:00 | 1.804 | 33 | 1200 | 1 | 1 | 1 | 1 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 305 | 305 | Meeting room | 22 | NCPTE staff office, Tue 9 Feb 07:00 | 1.804 | 40 | 1500 | 1 | 1 | 1 | 1 | 0 | NCPTE2027, NCPTE-Staff |   |
| Room 306 | 306 | Meeting room | 12 | Speaker ready room, Tue 9 Feb 07:00 | 1.804 | 22 | 1300 | 1 | 1 | 1 | 1 | 0 | NCPTE2027, NCPTE-Staff |   |
| Total loan access points |   |   |   |   |   |   |   |   |   |   |   | 8 |   |   |
| No space carries more than three of your network names; the limit is four. Attendee and exhibitor networks run with client isolation, so one guest device cannot see another. Each loan access point stands on a floor stand and needs a data drop, listed in the Drop Schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drop Schedule**

| Drop schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per drop. Filter Location or Group from the arrows in row 4. Times are the first use on the first day and the last use on the last day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shown: | 266 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drop no. | Location | Position or booth | Device or service | Type | Group | Segment | VLAN | Address | PoE W | Power source | Closet | Connects to | First day | Last day | Live by |
| RC-001 | Registration Concourse |   | Self check-in kiosk 1 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-002 | Registration Concourse |   | Self check-in kiosk 2 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-003 | Registration Concourse |   | Self check-in kiosk 3 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-004 | Registration Concourse |   | Self check-in kiosk 4 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-005 | Registration Concourse |   | Self check-in kiosk 5 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-006 | Registration Concourse |   | Self check-in kiosk 6 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-007 | Registration Concourse |   | Self check-in kiosk 7 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-008 | Registration Concourse |   | Self check-in kiosk 8 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-009 | Registration Concourse |   | Self check-in kiosk 9 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-010 | Registration Concourse |   | Self check-in kiosk 10 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-011 | Registration Concourse |   | Self check-in kiosk 11 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-012 | Registration Concourse |   | Self check-in kiosk 12 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-013 | Registration Concourse |   | Counter PC 1 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-014 | Registration Concourse |   | Counter PC 2 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-015 | Registration Concourse |   | Counter PC 3 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-016 | Registration Concourse |   | Counter PC 4 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-017 | Registration Concourse |   | Counter PC 5 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-018 | Registration Concourse |   | Counter PC 6 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-019 | Registration Concourse |   | Counter PC 7 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-020 | Registration Concourse |   | Counter PC 8 | Device | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-021 | Registration Concourse |   | Badge printer 1 | Device | Registration | Registration | 625 | Fixed 10.72.89.3 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-022 | Registration Concourse |   | Badge printer 2 | Device | Registration | Registration | 625 | Fixed 10.72.89.4 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-023 | Registration Concourse |   | Badge printer 3 | Device | Registration | Registration | 625 | Fixed 10.72.89.5 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-024 | Registration Concourse |   | Badge printer 4 | Device | Registration | Registration | 625 | Fixed 10.72.89.6 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-025 | Registration Concourse |   | Badge printer 5 | Device | Registration | Registration | 625 | Fixed 10.72.89.7 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-026 | Registration Concourse |   | Badge printer 6 | Device | Registration | Registration | 625 | Fixed 10.72.89.8 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-027 | Registration Concourse |   | Registration print/cache server | Device | Registration | Registration | 625 | Fixed 10.72.89.2 |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-028 | Registration Concourse |   | Card payment terminal 1 | Device | Payments | Payments | 626 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-029 | Registration Concourse |   | Card payment terminal 2 | Device | Payments | Payments | 626 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-030 | Registration Concourse |   | Card payment terminal 3 | Device | Payments | Payments | 626 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-031 | Registration Concourse |   | Card payment terminal 4 | Device | Payments | Payments | 626 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-032 | Registration Concourse |   | House IP phone 1 | Device | House phone | House IP phones | 180 | House phone segment | 15.4 | Loan switch LS-RC | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-033 | Registration Concourse |   | House IP phone 2 | Device | House phone | House IP phones | 180 | House phone segment | 15.4 | Loan switch LS-RC | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-034 | Registration Concourse |   | Digital sign player 1 | Device | Signage | Signage | 627 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-035 | Registration Concourse |   | Digital sign player 2 | Device | Signage | Signage | 627 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-036 | Registration Concourse |   | Digital sign player 3 | Device | Signage | Signage | 627 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-037 | Registration Concourse |   | Spare | Spare | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-038 | Registration Concourse |   | Spare | Spare | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-039 | Registration Concourse |   | Spare | Spare | Registration | Registration | 625 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| RC-040 | Registration Concourse |   | Spare | Spare | Payments | Payments | 626 | DHCP |   |   | TR-1C | Loan switch LS-RC, in the space | 2027-02-09 | 2027-02-12 | 12:00 |
| CB-001 | Capitol Ballroom | Control riser | Streaming encoder A | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-002 | Capitol Ballroom | Stage left | Streaming encoder B | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-2, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-003 | Capitol Ballroom | Control riser | Show laptop 1 | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-004 | Capitol Ballroom | Control riser | Show laptop 2 | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-005 | Capitol Ballroom | Control riser | Show laptop 3 | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-006 | Capitol Ballroom | Control riser | Show laptop 4 | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-007 | Capitol Ballroom | Control riser | Media server | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-008 | Capitol Ballroom | Control riser | Video switcher | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-009 | Capitol Ballroom | Stage left | Robotic camera 1 | Device | Production media | Production media | 635 | Static, set by Palisade | 30 | Loan switch LS-CB-2 | TR-1C | Loan switch LS-CB-2, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-010 | Capitol Ballroom | Stage left | Robotic camera 2 | Device | Production media | Production media | 635 | Static, set by Palisade | 30 | Loan switch LS-CB-2 | TR-1C | Loan switch LS-CB-2, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-011 | Capitol Ballroom | Stage left | Robotic camera 3 | Device | Production media | Production media | 635 | Static, set by Palisade | 30 | Loan switch LS-CB-2 | TR-1C | Loan switch LS-CB-2, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-012 | Capitol Ballroom | Control riser | Caption laptop | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-013 | Capitol Ballroom | Stage left | Remote presenter PC 1 | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-2, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-014 | Capitol Ballroom | Stage left | Remote presenter PC 2 | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-2, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-015 | Capitol Ballroom | Control riser | Intercom base | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |
| CB-016 | Capitol Ballroom | Control riser | Engineer's laptop | Device | Production media | Production media | 635 | Static, set by Palisade |   |   | TR-1C | Loan switch LS-CB-1, in the room | 2027-02-09 | 2027-02-12 | 08:00 |

… (210 more rows and more columns in the original file)

**Sheet: Drops by Space**

| Drops by space |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counted from the Drop Schedule. Where the total is more than the live outlets, all of that room's event drops and loan access points go to loan switches in the room. |   |   |   |   |   |   |   |
| Space | Device drops | Spares | Loan access points | Total | Live outlets | Over outlets? | Where the drops connect |
| Potomac Hall, aisles 100-300 | 22 | 3 | 0 | 25 | Floor boxes | No | Closet TR-1E. Each booth has its own floor box |
| Potomac Hall, aisles 400-600 | 31 | 4 | 0 | 35 | Floor boxes | No | 28 exhibitor drops to closet TR-1W; the NCPTE stand and the spares to loan switch LS-1W in that closet |
| Registration Concourse | 36 | 4 | 0 | 40 | 16 | Yes: loan switch | Loan switch LS-RC in the space, two 10G uplinks to TR-1C |
| Capitol Ballroom | 20 | 2 | 4 | 26 | 16 | Yes: loan switch | Loan switches LS-CB-1 and LS-CB-2 in the room, two 10G uplinks each to TR-1C |
| Level 2 Foyer | 2 | 1 | 0 | 3 | 6 | No | Closet TR-2N |
| Room 201 | 2 | 1 | 0 | 3 | 8 | No | Closet TR-2N |
| Room 202 | 1 | 1 | 0 | 2 | 6 | No | Closet TR-2N |
| Room 203 | 2 | 1 | 1 | 4 | 8 | No | Closet TR-2N |
| Room 204 | 2 | 1 | 0 | 3 | 6 | No | Closet TR-2N |
| Room 205 | 2 | 1 | 0 | 3 | 6 | No | Closet TR-2N |
| Room 206 | 2 | 1 | 1 | 4 | 8 | No | Closet TR-2S |
| Room 207 | 1 | 1 | 1 | 3 | 6 | No | Closet TR-2S |
| Room 208 | 1 | 1 | 1 | 3 | 6 | No | Closet TR-2S |
| Rooms 209/210 | 76 | 8 | 0 | 84 | 12 | Yes: loan switch | Loan switches LS-209-1 and LS-209-2 in the room, two 10G uplinks each to TR-2S |
| Room 301 | 1 | 1 | 0 | 2 | 6 | No | Closet TR-3 |
| Room 302 | 6 | 1 | 0 | 7 | 10 | No | Closet TR-3 |
| Room 305 | 9 | 1 | 0 | 10 | 12 | No | Closet TR-3 |
| Room 306 | 8 | 1 | 0 | 9 | 12 | No | Closet TR-3 |
| Total | 224 | 34 | 8 | 266 |   |   |   |
| Spares are 10 percent of the device drops in the space, rounded up, with at least one. Potomac Hall is counted separately for each closet. Loan access points do not attract spares. |   |   |   |   |   |   |   |

**Sheet: Segments**

| Segments and addresses |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DNS on every segment: 10.40.0.53 and 10.40.1.53 (they also answer time, UDP 123). Addresses needed = devices plus 25 percent, rounded up, plus the gateway. |   |   |   |   |   |   |   |   |   |   |   |   |
| VLAN | Segment | Group | Connection | Devices | Addresses needed | Subnet | Usable | Gateway | Dynamic range (DHCP) | Reserved addresses | May reach | Notes |
| 620 | Attendee Wi-Fi, pool 1 of 3 | Attendees | Wi-Fi: NCPTE2027 | 4520 | 5649 | 10.72.64.0/21 | 2046 | 10.72.64.1 | 10.72.64.2 to 10.72.71.254 | None | Internet, outbound only. No other segment. | Client isolation on. All three subnets sit behind the one network name. |
| 621 | Attendee Wi-Fi, pool 2 of 3 | Attendees | Wi-Fi: NCPTE2027 | In pool 1 | In pool 1 | 10.72.72.0/21 | 2046 | 10.72.72.1 | 10.72.72.2 to 10.72.79.254 | None | Internet, outbound only. No other segment. | Client isolation on. All three subnets sit behind the one network name. |
| 622 | Attendee Wi-Fi, pool 3 of 3 | Attendees | Wi-Fi: NCPTE2027 | In pool 1 | In pool 1 | 10.72.80.0/21 | 2046 | 10.72.80.1 | 10.72.80.2 to 10.72.87.254 | None | Internet, outbound only. No other segment. | Client isolation on. All three subnets sit behind the one network name. |
| 623 | Staff Wi-Fi | Staff Wi-Fi | Wi-Fi: NCPTE-Staff | 49 | 63 | 10.72.88.0/25 | 126 | 10.72.88.1 | 10.72.88.2 to .126 | None | Internet, outbound only. The two staff printers in Room 305 (VLAN 628). | 18 laptops, 22 badge scanners, 9 tablets. 63 addresses do not fit a /26 (62), so /25. |
| 624 | Exhibitor Wi-Fi | Exhibitors | Wi-Fi: NCPTE-Exhibitor | 27 | 35 | 10.72.88.128/26 | 62 | 10.72.88.129 | 10.72.88.130 to .190 | None | Internet, outbound only. No other segment. | Eight WIFI-EX orders. Client isolation on. Potomac Hall only. |
| 625 | Registration | Registration | Wired | 27 | 35 | 10.72.89.0/26 | 62 | 10.72.89.1 | 10.72.89.11 to .62 | 10.72.89.2 to .10; seven in use, two free | Internet, outbound only. No other event segment. | Kiosks and counter PCs print through the server inside the segment. See item 5 on the Decisions sheet about badge scanners. |
| 626 | Payments | Payments | Wired | 4 | 6 | 10.72.89.64/28 | 14 | 10.72.89.65 | 10.72.89.66 to .78 | None | Internet, outbound only, to the bank's hosts. No route to or from any other event segment. | Card terminals only. Host list needed: Decisions, item 4. |
| 627 | Signage | Signage | Wired | 6 | 9 | 10.72.89.80/28 | 14 | 10.72.89.81 | 10.72.89.82 to .94 | None | Internet, outbound only. No other segment. |   |
| 628 | Staff wired | Staff | Wired | 8 | 11 | 10.72.89.96/28 | 14 | 10.72.89.97 | 10.72.89.100 to .110 | 10.72.89.98 and .99, printers | Internet, outbound only. Printers accept jobs from Staff Wi-Fi (VLAN 623). | Room 305 and the NCPTE stand, booth 401. |
| 629 | Press | Press | Wired | 6 | 9 | 10.72.89.112/28 | 14 | 10.72.89.113 | 10.72.89.114 to .126 | None | Internet, outbound only. No other segment. |   |
| 630 | Presentation | Presentation | Wired | 20 | 26 | 10.72.89.128/27 | 30 | 10.72.89.129 | 10.72.89.132 to .158 | 10.72.89.130 file server, .131 printer | Internet, outbound only. No other event segment. | Session room laptops reach the speaker ready file server inside the segment. The file server is blocked from the Internet. |
| 635 | Production media | Production media | Wired | 18 | 24 | 10.72.90.0/26 | 62 | 10.72.90.1 | None | 10.72.90.2 to .10 network services; 10.72.90.11 to .62 (52 addresses) for Palisade to assign | Internet, outbound only, including SRT on UDP 9000-9001. No inbound rules. No other event segment. | One VLAN for the ballroom and the decoders in 204 and 205, so NDI discovery (mDNS) works. Sized for the 40 usable addresses requested. No DHCP. |
| 636 | Production audio (Dante) | Production audio | Wired | 4 | 6 | 10.72.90.64/28 | 14 | 10.72.90.65 | 10.72.90.66 to .78 | None | No Internet. No route to or from any other event segment. | IGMP snooping with querier, DSCP-based QoS, Energy Efficient Ethernet off on its ports. |
| 640 | Examination | Examination | Wired | 76 | 96 | 10.72.91.0/25 | 126 | 10.72.91.1 | 10.72.91.11 to .126 | 10.72.91.10 cache appliance; .2 to .9 held | Outbound only to: deliver.harrowpoint-assessment.com TCP 443; proctor.harrowpoint-assessment.com TCP 443; time.harrowpoint-assessment.com UDP 123; house DNS UDP and TCP 53. No route to or from any other event segment. | Devices reach each other. No sign-in page, proxy or inspection of encrypted traffic. 72 Mbps down and 21.6 Mbps up held for it. |
| 650 | Exhibitor shared | Exhibitors | Wired | 70 | 89 | 10.72.92.0/25 | 126 | 10.72.92.1 | 10.72.92.2 to .126 | None | Internet, outbound only. No other segment. | Port isolation: one booth cannot see another. |
| 651 | Exhibitor dedicated: Landfall Security Systems | Exhibitors | Wired | 6 | 9 | 10.72.93.0/28 | 14 | 10.72.93.1 | 10.72.93.3 to .14 | 10.72.93.2, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 115, WIRED-D25 |
| 652 | Exhibitor dedicated: Ballast Point Pumps | Exhibitors | Wired | 3 | 5 | 10.72.93.16/28 | 14 | 10.72.93.17 | 10.72.93.19 to .30 | 10.72.93.18, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 206, WIRED-D10 |
| 653 | Exhibitor dedicated: Gantry Dynamics | Exhibitors | Wired | 4 | 6 | 10.72.93.32/28 | 14 | 10.72.93.33 | 10.72.93.34 to .46 | None | Internet. Outbound only. No other segment. | Booth 218, WIRED-D10 |
| 654 | Exhibitor dedicated: Draftline Survey | Exhibitors | Wired | 9 | 13 | 10.72.93.48/28 | 14 | 10.72.93.49 | 10.72.93.52 to .62 | 10.72.93.50 and 10.72.93.51, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 306, WIRED-D50 |
| 655 | Exhibitor dedicated: Windlass Power | Exhibitors | Wired | 2 | 4 | 10.72.93.64/28 | 14 | 10.72.93.65 | 10.72.93.67 to .78 | 10.72.93.66, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 315, WIRED-D10 |
| 656 | Exhibitor dedicated: Harborline Crane Services | Exhibitors | Wired | 5 | 8 | 10.72.93.80/28 | 14 | 10.72.93.81 | 10.72.93.83 to .94 | 10.72.93.82, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 405, WIRED-D25 |
| 657 | Exhibitor dedicated: Slipway Simulation | Exhibitors | Wired | 12 | 16 | 10.72.93.96/27 | 30 | 10.72.93.97 | 10.72.93.100 to .126 | 10.72.93.98 and 10.72.93.99, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 417, WIRED-D50 |
| 658 | Exhibitor dedicated: Northpier Automation | Exhibitors | Wired | 3 | 5 | 10.72.93.128/28 | 14 | 10.72.93.129 | 10.72.93.131 to .142 | 10.72.93.130, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 503, WIRED-D10 |
| 659 | Exhibitor dedicated: Breakwater Insurance Services | Exhibitors | Wired | 6 | 9 | 10.72.93.144/28 | 14 | 10.72.93.145 | 10.72.93.146 to .158 | None | Internet. Outbound only. No other segment. | Booth 512, WIRED-D25 |
| 660 | Exhibitor dedicated: Berthwise | Exhibitors | Wired | 10 | 14 | 10.72.93.160/28 | 14 | 10.72.93.161 | 10.72.93.163 to .174 | 10.72.93.162, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 608, WIRED-D50 |
| 661 | Exhibitor dedicated: Pilotage Data Services | Exhibitors | Wired | 4 | 6 | 10.72.93.176/28 | 14 | 10.72.93.177 | 10.72.93.179 to .190 | 10.72.93.178, translated to public | Internet. Inbound only to the public address, on ports the exhibitor lists. No other segment. | Booth 620, WIRED-D10 |
| 180 | House IP phones | House phone | Wired | 5 | None | 10.41.8.0/22 (house) |   | House | House | None | House telephone system | Permanent house segment. Event phones join it and need no event address. |
| House | House network management | Network services | Wired |   | None | House |   | House | House | None | House management only | Eight loan access points and six loan switches. Ours to set up. |
| Attendee pool: 2,505 badged x 1.804 devices per person x 1.25 = 5,649 addresses. No subnet may be larger than a /21, so three /21 subnets share the name NCPTE2027: 3 x 2,045 = 6,135 addresses after the gateways. |   |   |   |   |   |   |   |   |   |   |   |   |
| VLANs 620 to 661 and 10.72.64.0/18 come from the free block in our register. VLANs not listed here stay free for changes. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fixed Addresses**

| Fixed and public addresses |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Gateway and DNS for each address are on the Segments sheet. Public addresses are one-to-one translations. |   |   |   |   |   |   |   |   |
| Device | Group | VLAN | Address | Mask | Gateway | Public address | Location | Notes |
| Registration print/cache server | Registration | 625 | 10.72.89.2 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Badge printer 1 | Registration | 625 | 10.72.89.3 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Badge printer 2 | Registration | 625 | 10.72.89.4 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Badge printer 3 | Registration | 625 | 10.72.89.5 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Badge printer 4 | Registration | 625 | 10.72.89.6 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Badge printer 5 | Registration | 625 | 10.72.89.7 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Badge printer 6 | Registration | 625 | 10.72.89.8 | 255.255.255.192 | 10.72.89.1 | None | Registration Concourse | Requested fixed |
| Network printer 1, Room 305 | Staff | 628 | 10.72.89.98 | 255.255.255.240 | 10.72.89.97 | None | Room 305 | Added by us, so staff Wi-Fi can be allowed to it |
| Network printer 2, Room 305 | Staff | 628 | 10.72.89.99 | 255.255.255.240 | 10.72.89.97 | None | Room 305 | Added by us, so staff Wi-Fi can be allowed to it |
| Speaker ready file server | Presentation | 630 | 10.72.89.130 | 255.255.255.224 | 10.72.89.129 | None | Room 306 | Requested fixed |
| Network printer, Room 306 | Presentation | 630 | 10.72.89.131 | 255.255.255.224 | 10.72.89.129 | None | Room 306 | Added by us |
| Exam cache appliance | Examination | 640 | 10.72.91.10 | 255.255.255.128 | 10.72.91.1 | None | Rooms 209/210 | Requested fixed |
| Palisade media block: 10.72.90.11 to 10.72.90.62 | Production media | 635 | 52 addresses | 255.255.255.192 | 10.72.90.1 | None | Ballroom, 204, 205 | Static, assigned by Palisade. DNS 10.40.0.53 and 10.40.1.53 |
| Landfall Security Systems, booth 115 | Exhibitors | 651 | 10.72.93.2 | 255.255.255.240 | 10.72.93.1 | 198.51.100.139 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Ballast Point Pumps, booth 206 | Exhibitors | 652 | 10.72.93.18 | 255.255.255.240 | 10.72.93.17 | 198.51.100.140 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Draftline Survey, booth 306 | Exhibitors | 654 | 10.72.93.50 | 255.255.255.240 | 10.72.93.49 | 198.51.100.141 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Draftline Survey, booth 306 | Exhibitors | 654 | 10.72.93.51 | 255.255.255.240 | 10.72.93.49 | 198.51.100.142 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Windlass Power, booth 315 | Exhibitors | 655 | 10.72.93.66 | 255.255.255.240 | 10.72.93.65 | 198.51.100.143 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Harborline Crane Services, booth 405 | Exhibitors | 656 | 10.72.93.82 | 255.255.255.240 | 10.72.93.81 | 198.51.100.144 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Slipway Simulation, booth 417 | Exhibitors | 657 | 10.72.93.98 | 255.255.255.224 | 10.72.93.97 | 198.51.100.145 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Slipway Simulation, booth 417 | Exhibitors | 657 | 10.72.93.99 | 255.255.255.224 | 10.72.93.97 | 198.51.100.146 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Northpier Automation, booth 503 | Exhibitors | 658 | 10.72.93.130 | 255.255.255.240 | 10.72.93.129 | 198.51.100.147 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Berthwise, booth 608 | Exhibitors | 660 | 10.72.93.162 | 255.255.255.240 | 10.72.93.161 | 198.51.100.148 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Pilotage Data Services, booth 620 | Exhibitors | 661 | 10.72.93.178 | 255.255.255.240 | 10.72.93.177 | 198.51.100.149 | Potomac Hall | Exhibitor device. Inbound stays closed until we have the port list |
| Eleven public addresses are used, 198.51.100.139 to .149. Nine remain free, .150 to .158. |   |   |   |   |   |   |   |   |

**Sheet: Internet by Day**

| Internet by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mbps. Wi-Fi is the busiest period of the day, taken separately for each direction. Wired is every service in use that day at its full rate. The same figure is reserved in both directions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Busiest Wi-Fi period, down | Wi-Fi down | Wired down | Total down | Busiest Wi-Fi period, up | Wi-Fi up | Wired up | Total up | Larger total / 0.80 | Reservation, next 50 up | Event pool | Held for other groups | Left for NCPTE | Remaining after NCPTE | Result |
| 2027-02-09 | 15:00 to 16:30 | 485.879 | 577 | 1062.88 | 15:00 to 16:30 | 119.051 | 455 | 574.051 | 1328.6 | 1350 | 2500 | 450 | 2050 | 700 | Within pool |
| 2027-02-10 | 08:30 to 10:15 | 1024.05 | 612 | 1636.05 | 08:30 to 10:15 | 255.288 | 480 | 735.288 | 2045.06 | 2050 | 2500 | 700 | 1800 | -250 | Short by 250 |
| 2027-02-11 | 10:45 to 12:00 | 889.409 | 679 | 1568.41 | 10:45 to 12:00 | 226.428 | 496.6 | 723.028 | 1960.51 | 2000 | 2500 | 350 | 2150 | 150 | Within pool |
| 2027-02-12 | 10:15 to 11:45 | 540.603 | 209 | 749.603 | 08:30 to 09:45 | 135.812 | 143.1 | 278.912 | 937.004 | 950 | 2500 | 350 | 2150 | 1200 | Within pool |
| Wednesday 10 February: what we propose |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raise the event pool by one carrier step of 500 Mbps for Wednesday 10 February. With the raise: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day |   | Raise | Event pool | Held for other groups | Left for NCPTE | Reserved | Remaining |   |   |   |   |   |   |   |   |
| 2027-02-10 | With the raise | 500 | 3000 | 700 | 2300 | 2050 | 250 |   |   |   |   |   |   |   |   |
| The alternative: a speed limit on the attendee network |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Without the raise, total demand must stay at or below 1,440 Mbps (80 percent of 1,800). Three periods are over that. The last column is the average each Wi-Fi device could have. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period |   | Wi-Fi down, design | Devices | Room left for Wi-Fi | Mbps down per device |   |   |   |   |   |   |   |   |   |   |
| 08:30 to 10:15 | Wed 10 Feb | 1024.05 | 3434 | 828 | 0.2411 |   |   |   |   |   |   |   |   |   |   |
| 11:00 to 12:15 | Wed 10 Feb | 933.193 | 2783 | 828 | 0.2975 |   |   |   |   |   |   |   |   |   |   |
| 13:45 to 15:00 | Wed 10 Feb | 898.206 | 2652 | 828 | 0.3122 |   |   |   |   |   |   |   |   |   |   |
| A limit of 0.24 Mbps down per device is the only setting these figures show to be safe in all three periods. It would carry mail and text but not video or large files, so we do not recommend it. A higher limit would trim the peaks, but we could not promise it would be enough. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thursday 11 February is within the pool with 150 Mbps to spare. Late additions on that day should be agreed with us before they are promised to anyone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Internet Workings**

| Internet workings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| How the Wi-Fi and wired figures on Internet by Day are built. |   |   |   |   |   |   |   |   |   |   |
| Wi-Fi demand = headcount x devices per person x Mbps per device, summed over every occupied space. Rooms where Wi-Fi is not needed are left out. |   |   |   |   |   |   |   |   |   |   |
| Wi-Fi by period |   |   |   |   |   |   |   |   |   |   |
| Day | Period | Ballroom | Exhibit hall | Concourse | Meeting rooms | Devices | Mbps down | Mbps up | Busiest down | Busiest up |
| 2027-02-09 | 07:00 to 09:00 | 0 | 180 | 0 | 34 | 295 | 78.8906 | 19.9067 |   |   |
| 2027-02-09 | 09:00 to 12:00 | 0 | 180 | 0 | 319 | 810 | 270.151 | 69.2641 |   |   |
| 2027-02-09 | 12:00 to 13:00 | 0 | 180 | 240 | 34 | 533 | 178.683 | 39.8651 |   |   |
| 2027-02-09 | 13:00 to 15:00 | 0 | 180 | 240 | 475 | 1329 | 474.632 | 116.239 |   |   |
| 2027-02-09 | 15:00 to 16:30 | 25 | 180 | 240 | 475 | 1368 | 485.879 | 119.051 | Yes | Yes |
| 2027-02-09 | 16:30 to 17:00 | 25 | 180 | 240 | 60 | 619 | 207.377 | 47.1794 |   |   |
| 2027-02-09 | 17:00 to 17:30 | 0 | 180 | 240 | 34 | 533 | 178.683 | 39.8651 |   |   |
| 2027-02-09 | 17:30 to 19:30 | 0 | 1150 | 0 | 0 | 1493 | 358.248 | 89.562 |   |   |
| 2027-02-10 | 07:00 to 08:30 | 0 | 140 | 260 | 52 | 533 | 186.617 | 41.5304 |   |   |
| 2027-02-10 | 08:30 to 10:15 | 1780 | 140 | 90 | 212 | 3434 | 1024.05 | 255.288 | Yes | Yes |
| 2027-02-10 | 10:15 to 11:00 | 0 | 1450 | 90 | 52 | 2066 | 524.023 | 129.416 |   |   |
| 2027-02-10 | 11:00 to 12:15 | 0 | 620 | 90 | 1047 | 2783 | 933.193 | 237.094 |   |   |
| 2027-02-10 | 12:15 to 13:45 | 0 | 1700 | 90 | 76 | 2433 | 618.009 | 153.042 |   |   |
| 2027-02-10 | 13:45 to 15:00 | 0 | 540 | 90 | 1032 | 2652 | 898.206 | 228.266 |   |   |
| 2027-02-10 | 15:00 to 15:45 | 0 | 1250 | 90 | 52 | 1806 | 461.719 | 113.84 |   |   |
| 2027-02-10 | 15:45 to 17:00 | 0 | 410 | 90 | 952 | 2339 | 804.021 | 204.286 |   |   |
| 2027-02-10 | 17:00 to 17:30 | 0 | 0 | 90 | 52 | 183 | 72.3186 | 16.49 |   |   |
| 2027-02-11 | 07:00 to 07:30 | 0 | 0 | 0 | 52 | 94 | 34.8966 | 9.0056 |   |   |
| 2027-02-11 | 07:30 to 08:30 | 0 | 120 | 70 | 52 | 319 | 101.385 | 24.1724 |   |   |
| 2027-02-11 | 08:30 to 10:00 | 1540 | 120 | 70 | 52 | 2725 | 794.163 | 197.367 |   |   |
| 2027-02-11 | 10:00 to 10:45 | 0 | 1300 | 70 | 52 | 1851 | 468.979 | 116.071 |   |   |
| 2027-02-11 | 10:45 to 12:00 | 0 | 560 | 70 | 1022 | 2640 | 889.409 | 226.428 | Yes | Yes |
| 2027-02-11 | 12:00 to 13:30 | 0 | 1580 | 70 | 52 | 2214 | 556.204 | 137.877 |   |   |
| 2027-02-11 | 13:30 to 14:45 | 0 | 480 | 70 | 977 | 2455 | 834.289 | 212.404 |   |   |
| 2027-02-11 | 14:45 to 15:00 | 0 | 480 | 70 | 52 | 787 | 213.532 | 52.2092 |   |   |
| 2027-02-11 | 15:00 to 15:15 | 0 | 160 | 70 | 52 | 371 | 113.846 | 27.2876 |   |   |
| 2027-02-11 | 15:15 to 16:30 | 0 | 160 | 70 | 907 | 1914 | 687.626 | 175.36 |   |   |
| 2027-02-11 | 16:30 to 17:30 | 0 | 160 | 0 | 52 | 302 | 84.7398 | 21.4664 |   |   |
| 2027-02-11 | 17:30 to 18:30 | 0 | 160 | 0 | 0 | 208 | 49.8432 | 12.4608 |   |   |
| 2027-02-11 | 18:30 to 20:00 | 920 | 160 | 0 | 0 | 1645 | 463.711 | 115.928 |   |   |
| 2027-02-11 | 20:00 to 21:30 | 920 | 0 | 0 | 0 | 1438 | 413.868 | 103.467 |   |   |
| 2027-02-12 | 07:00 to 07:30 | 0 | 0 | 0 | 30 | 55 | 20.1326 | 5.1955 |   |   |
| 2027-02-12 | 07:30 to 08:30 | 0 | 0 | 40 | 30 | 94 | 36.7646 | 8.5219 |   |   |
| 2027-02-12 | 08:30 to 09:45 | 0 | 0 | 40 | 765 | 1420 | 530.014 | 135.812 |   | Yes |
| 2027-02-12 | 09:45 to 10:15 | 0 | 0 | 40 | 30 | 94 | 36.7646 | 8.5219 |   |   |
| 2027-02-12 | 10:15 to 11:45 | 1120 | 0 | 40 | 30 | 1844 | 540.603 | 134.482 | Yes |   |
| 2027-02-12 | 11:45 to 12:00 | 0 | 0 | 40 | 30 | 94 | 36.7646 | 8.5219 |   |   |
| 2027-02-12 | 12:00 to 13:00 | 0 | 0 | 0 | 30 | 55 | 20.1326 | 5.1955 |   |   |
| Wired services by day |   |   |   |   |   |   |   |   |   |   |
| Service | Mbps down each | Mbps up each | In use Tue 9 Feb | In use Wed 10 Feb | In use Thu 11 Feb | In use Fri 12 Feb | Source of the rate |   |   |   |
| Registration kiosks and counter PCs | 2 | 1 | 20 | 20 | 20 | 20 | Table 2 |   |   |   |
| Badge printers, card terminals and print/cache server | 0.1 | 0.1 | 11 | 11 | 11 | 11 | Table 2 |   |   |   |
| House IP phones | 0.1 | 0.1 | 5 | 5 | 5 | 5 | Table 2 |   |   |   |
| Digital sign players | 4 | 0.5 | 6 | 6 | 6 | 5 | Table 2 |   |   |   |
| NCPTE stand PCs, booth 401 | 2 | 1 | 2 | 2 | 2 | 0 | Table 2 |   |   |   |
| Staff desktop PCs, Room 305 | 2 | 1 | 4 | 4 | 4 | 4 | Table 2 |   |   |   |
| Presentation laptops | 2 | 1 | 4 | 8 | 8 | 8 | Table 2 |   |   |   |
| Speaker ready PCs | 2 | 1 | 6 | 6 | 6 | 6 | Table 2 |   |   |   |
| Press workstations | 2 | 1 | 0 | 6 | 6 | 0 | Table 2 |   |   |   |
| Office and speaker ready printers, file server | 0.1 | 0.1 | 4 | 4 | 4 | 4 | Table 2 |   |   |   |
| Webinar host PCs and Room 301 video unit | 5 | 5 | 1 | 4 | 3 | 3 | Table 2 |   |   |   |
| Encoder streams, two per encoder | 0 | 12 | 4 | 4 | 4 | 4 | Palisade |   |   |   |
| Remote presenter PCs | 6 | 6 | 2 | 2 | 2 | 2 | Palisade |   |   |   |
| Captions | 2 | 2 | 1 | 1 | 1 | 1 | Palisade |   |   |   |
| Rest of the media network, one figure | 10 | 2 | 1 | 1 | 1 | 1 | Palisade |   |   |   |

… (10 more rows in the original file)

**Sheet: Closets and Loan**

| Closets and loan equipment |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Needed against available, with the remedy for each shortfall. |   |   |   |   |   |   |   |   |   |   |   |
| Closet copper ports and power |   |   |   |   |   |   |   |   |   |   |   |
| Closet | Copper ports | In use by the house | Free | Needed for NCPTE | Short | PoE budget W | PoE in use W | PoE free W | PoE needed W | PoE short W | Remedy |
| TR-1E | 96 | 61 | 35 | 25 | 0 | 1480 | 905 | 575 | 0 | 0 | None needed. |
| TR-1W | 96 | 68 | 28 | 35 | 7 | 1480 | 870 | 610 | 0 | 0 | Loan switch LS-1W (NS-SW24) in the closet on two 10G uplinks. It takes the three NCPTE stand drops and the four spares; the 28 exhibitor drops use the 28 free ports. |
| TR-1C | 144 | 118 | 26 | 0 | 0 | 2220 | 1610 | 610 | 0 | 0 | None needed. The Concourse and the ballroom connect through loan switches, which also power their phones, cameras and access points. |
| TR-2N | 96 | 66 | 30 | 18 | 0 | 1480 | 1320 | 160 | 60.8 | 0 | None needed. |
| TR-2S | 48 | 34 | 14 | 10 | 0 | 740 | 685 | 55 | 90 | 35 | Two PoE+ injectors (NS-INJ), for the loan access points in Rooms 206 and 207. Room 208 then takes 30 W of the 55 W free. |
| TR-3 | 72 | 42 | 30 | 28 | 0 | 1110 | 880 | 230 | 46.2 | 0 | None needed. Two ports stay free. |
| Closet 10G fiber ports |   |   |   |   |   |   |   |   |   |   |   |
| Closet | SFP+ ports | In use | Free | Needed for NCPTE | Left | Loan switches connected |   |   |   |   |   |
| TR-1W | 8 | 4 | 4 | 2 | 2 | LS-1W |   |   |   |   |   |
| TR-1C | 16 | 8 | 8 | 6 | 2 | LS-RC, LS-CB-1, LS-CB-2 |   |   |   |   |   |
| TR-2S | 8 | 2 | 6 | 4 | 2 | LS-209-1, LS-209-2 |   |   |   |   |   |
| Loan switches |   |   |   |   |   |   |   |   |   |   |   |
| Switch | Model | Copper ports | Ports used | Ports left | PoE budget W | PoE needed W | Uplink closet | Where it stands |   |   |   |
| LS-RC | NS-SW48 | 48 | 40 | 8 | 740 | 30.8 | TR-1C | Registration Concourse |   |   |   |
| LS-CB-1 | NS-SW24 | 24 | 15 | 9 | 370 | 60 | TR-1C | Capitol Ballroom, control riser. Encoder A |   |   |   |
| LS-CB-2 | NS-SW24 | 24 | 11 | 13 | 370 | 150 | TR-1C | Capitol Ballroom, stage left. Encoder B and the cameras |   |   |   |
| LS-209-1 | NS-SW48 | 48 | 42 | 6 | 740 | 0 | TR-2S | Rooms 209/210, candidates 1 to 36 |   |   |   |
| LS-209-2 | NS-SW48 | 48 | 42 | 6 | 740 | 0 | TR-2S | Rooms 209/210, candidates 37 to 72 |   |   |   |
| LS-1W | NS-SW24 | 24 | 7 | 17 | 370 | 0 | TR-1W | In closet TR-1W |   |   |   |
| Loan stock, week of 7 February 2027 |   |   |   |   |   |   |   |   |   |   |   |
| Item | Owned | Committed elsewhere | Available | Needed for NCPTE | Left | Description |   |   |   |   |   |
| NS-AP-L | 16 | 6 | 10 | 8 | 2 | Loan access point, Wi-Fi 6E, floor stand, 30 W |   |   |   |   |   |
| NS-SW24 | 6 | 2 | 4 | 3 | 1 | Loan switch, 24 ports, 370 W |   |   |   |   |   |
| NS-SW48 | 5 | 1 | 4 | 3 | 1 | Loan switch, 48 ports, 740 W |   |   |   |   |   |
| NS-INJ | 12 | 2 | 10 | 2 | 8 | PoE+ injector, one port, 30 W |   |   |   |   |   |
| NS-FIB30 | 24 | 4 | 20 | 12 | 8 | Fiber patch, 30 m, with optics. Two per loan switch |   |   |   |   |   |
| Notes for the field team |   |   |   |   |   |   |   |   |   |   |   |
| •  Examination risk: TR-2S runs on one power supply until the second arrives in March. If it fails during the sitting, Rooms 209/210 lose their network. We will hold the one uncommitted 48-port loan switch, already configured, beside that closet from Thursday 16:30 to Friday 14:00. |   |   |   |   |   |   |   |   |   |   |   |
| •  No network changes in the building from Friday 12 February 07:00 until the examination room is released. Ballroom strike starts at 14:00. |   |   |   |   |   |   |   |   |   |   |   |
| •  Take the two uplinks of LS-CB-1 and of LS-CB-2 to different members of the TR-1C stack, so that one switch failure leaves one encoder on air. |   |   |   |   |   |   |   |   |   |   |   |
| •  LS-CB-1, LS-CB-2 and the TR-1C stack: IGMP snooping with a querier, DSCP-based QoS, and Energy Efficient Ethernet off on the audio ports. |   |   |   |   |   |   |   |   |   |   |   |
| •  Carry the media VLAN (635) to TR-2N for the decoders in 204 and 205. Expect about 300 Mbps of NDI on that uplink. |   |   |   |   |   |   |   |   |   |   |   |
| •  Survey the fiber route from the Registration Concourse to TR-1C: the inventory lists no fiber pocket there. The stock patches are 30 m. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Exhibitor Orders**

| Exhibitor orders |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 57 order lines, by booth: 52 confirmed and built, 3 superseded and 2 cancelled, not built. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Booth | Exhibitor | Service | Drops | Devices | Public IPs | Status | Drop numbers | Segment | VLAN | Subnet | Closet | Remarks |
| EX-2013 | 101 | Riverstage Forecasting | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-001 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E |   |
| EX-2040 | 103 | Halyard Scales | WIFI-EX | 0 | 5 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2053 | 105 | Seawall Engineering Partners | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-002 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Drop to demo table, front left |
| EX-2022 | 108 | Tidemark Fender Systems | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-003 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Own switch |
| EX-2051 | 112 | Quayside Software | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-004 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Drop at back corner of booth |
| EX-2050 | 115 | Landfall Security Systems | WIRED-D25 | 2 | 6 | 1 | Confirmed | PH-005, PH-006 | Exhibitor dedicated | 651 | 10.72.93.0/28 | TR-1E | VPN back to head office |
| EX-2043 | 119 | Osprey Marine Survey | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-007 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Power ordered separately |
| EX-2024 | 201 | Brightwater Dredging | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-008 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E |   |
| EX-2047 | 204 | Marlinspike Tools | WIRED-SH | 2 | 2 | 0 | Confirmed | PH-009, PH-010 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | One drop each end of booth |
| EX-2031 | 206 | Ballast Point Pumps | WIRED-D10 | 1 | 3 | 1 | Confirmed | PH-011 | Exhibitor dedicated | 652 | 10.72.93.16/28 | TR-1E |   |
| EX-2038 | 209 | Ridgeport Rail Products | WIFI-EX | 0 | 4 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2052 | 213 | Pamlico Steel Fabricators | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-012 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Power ordered separately |
| EX-2003 | 216 | Foreshore Planning | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-013 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E |   |
| EX-2033 | 218 | Gantry Dynamics | WIRED-D10 | 1 | 4 | 0 | Confirmed | PH-014 | Exhibitor dedicated | 653 | 10.72.93.32/28 | TR-1E |   |
| EX-2048 | 301 | Pierhead Lighting | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-015 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E |   |
| EX-2021 | 303 | Sandbar Instruments | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-016 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E |   |
| EX-2028 | 306 | Draftline Survey | WIRED-D50 | 2 | 9 | 2 | Confirmed | PH-017, PH-018 | Exhibitor dedicated | 654 | 10.72.93.48/28 | TR-1E | Live remote-operation demonstration |
| EX-2016 | 309 | Saltmarsh Environmental | WIRED-SH | 1 | 2 | 0 | Superseded | Not built |   |   |   |   | Replaced by EX-2057 |
| EX-2057 | 309 | Saltmarsh Environmental | WIFI-EX | 0 | 5 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   | Replaces EX-2016 |
| EX-2049 | 312 | Delmar Bollard Company | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-019 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E |   |
| EX-2037 | 315 | Windlass Power | WIRED-D10 | 1 | 2 | 1 | Confirmed | PH-020 | Exhibitor dedicated | 655 | 10.72.93.64/28 | TR-1E |   |
| EX-2014 | 316 | Portolan Mapping | WIRED-SH | 1 | 2 | 0 | Cancelled | Not built |   |   |   |   | Exhibitor withdrew |
| EX-2002 | 318 | BayGrid Shore Power | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-021 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Drop to demo table, front left |
| EX-2030 | 320 | Capstan Training Institute | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-022 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1E | Own switch |
| EX-2054 | 403 | Castine Corrosion Control | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-026 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2005 | 405 | Harborline Crane Services | WIRED-SH | 1 | 3 | 0 | Superseded | Not built |   |   |   |   | Replaced by EX-2055 |
| EX-2055 | 405 | Harborline Crane Services | WIRED-D25 | 1 | 5 | 1 | Confirmed | PH-027 | Exhibitor dedicated | 656 | 10.72.93.80/28 | TR-1W | Replaces EX-2005 |
| EX-2018 | 408 | Gullwing Drones | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-028 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Drop at back corner of booth |
| EX-2032 | 411 | Ironclad Piling | WIFI-EX | 0 | 2 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2034 | 414 | Hawser Logistics | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-029 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Power ordered separately |
| EX-2008 | 417 | Slipway Simulation | WIRED-D50 | 2 | 12 | 2 | Confirmed | PH-030, PH-031 | Exhibitor dedicated | 657 | 10.72.93.96/27 | TR-1W | Terminal simulator, cloud hosted |
| EX-2009 | 419 | Shoal Creek Aggregates | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-032 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Drop at back corner of booth |
| EX-2046 | 422 | Mooring Analytics | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-033 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2044 | 424 | Deepwell Sonar | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-034 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2039 | 501 | Coastal Datum Group | WIRED-SH | 2 | 2 | 0 | Confirmed | PH-035, PH-036 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | One drop each end of booth |
| EX-2011 | 503 | Northpier Automation | WIRED-D10 | 1 | 3 | 1 | Confirmed | PH-037 | Exhibitor dedicated | 658 | 10.72.93.128/28 | TR-1W |   |
| EX-2026 | 506 | Beacon Aids to Navigation | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-038 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2007 | 509 | Trident Rubber | WIFI-EX | 0 | 2 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2010 | 512 | Breakwater Insurance Services | WIRED-D10 | 1 | 6 | 0 | Superseded | Not built |   |   |   |   | Replaced by EX-2056 |
| EX-2056 | 512 | Breakwater Insurance Services | WIRED-D25 | 1 | 6 | 0 | Confirmed | PH-039 | Exhibitor dedicated | 659 | 10.72.93.144/28 | TR-1W | Replaces EX-2010 |
| EX-2019 | 514 | Chesa Conveyor Works | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-040 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2012 | 518 | Terrapin Geotechnical | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-041 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2045 | 521 | Yardarm Terminal Systems | WIFI-EX | 0 | 4 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2001 | 524 | Fairlead Wire Rope | WIRED-SH | 1 | 4 | 0 | Confirmed | PH-042 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2035 | 601 | Sextant Positioning | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-043 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Own switch |
| EX-2029 | 603 | Wharfstone Precast | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-044 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Power ordered separately |
| EX-2023 | 604 | Bluefin Hose &amp; Coupling | WIRED-D10 | 1 | 2 | 0 | Cancelled | Not built |   |   |   |   | Exhibitor withdrew |
| EX-2041 | 606 | Estuary Modeling Group | WIRED-SH | 1 | 4 | 0 | Confirmed | PH-045 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2036 | 608 | Berthwise | WIRED-D50 | 2 | 10 | 1 | Confirmed | PH-046, PH-047 | Exhibitor dedicated | 660 | 10.72.93.160/28 | TR-1W | Remote crane cab demo, low latency |
| EX-2006 | 611 | Transom Vehicles | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-048 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Drop to demo table, front left |
| EX-2042 | 614 | Keel &amp; Anchor Coatings | WIFI-EX | 0 | 2 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2025 | 617 | Cutwater Lidar | WIRED-SH | 1 | 3 | 0 | Confirmed | PH-049 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |
| EX-2017 | 620 | Pilotage Data Services | WIRED-D10 | 1 | 4 | 1 | Confirmed | PH-050 | Exhibitor dedicated | 661 | 10.72.93.176/28 | TR-1W |   |
| EX-2027 | 623 | Lockhaven Hydraulics | WIRED-SH | 1 | 1 | 0 | Confirmed | PH-051 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Own switch |
| EX-2004 | 626 | Bulkhead Composites | WIFI-EX | 0 | 3 | 0 | Confirmed | Wi-Fi only | Exhibitor Wi-Fi | 624 | 10.72.88.128/26 |   |   |
| EX-2020 | 628 | Outfall Monitoring Inc. | WIRED-SH | 1 | 4 | 0 | Confirmed | PH-052 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W | Drop to demo table, front left |
| EX-2015 | 630 | Container Yard Robotics | WIRED-SH | 1 | 2 | 0 | Confirmed | PH-053 | Exhibitor shared | 650 | 10.72.92.0/25 | TR-1W |   |

… (1 more rows in the original file)
