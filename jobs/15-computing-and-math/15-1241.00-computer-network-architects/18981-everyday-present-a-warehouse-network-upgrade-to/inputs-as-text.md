# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Howell\_install\_sequence.eml

[Open the file](inputs/Howell_install_sequence.eml) · email, 2 KB

```
From: Jorge Howell <jhowell@northelmsignal.com>
To: Network Design <design@northelmsignal.com>
Cc: Brenda Ortega <bortega@northelmsignal.com>, Adaeze Rojas <arojas@northelmsignal.com>
Date: Mon, 17 Aug 2026 16:22:00 -0400
Subject: 26-0417 Sandy Ridge - install sequence for your deck

Here is how I'd run it. Durations are the same for A and B except where noted. I have not put dates on the Sundays. Use the first ones Russell's calendar allows.

Start: signed order by Friday, Sept 4. I have the crew held from that date.

Equipment: 4 weeks. In our shop Friday, Oct 2.
Bench setup and burn-in: the week of Oct 5-9. Nothing goes on the wall before that is done.
Bores, fiber, AP cabling, closet circuits: weekdays, Sept 14 to Oct 9. No downtime. New cable goes in next to the old.

Sunday 1 - MDF. Core, firewall, office switch. Old closets get hung off the new core the same day. In B the IDF-2 core and second firewall go in too. Whole site is off the network 3 hours, 7 to 10 am.

Sunday 2 - Dock, cooler, gate, one after another starting at 7. Dock 2 hours, cooler 2 hours, gate 1 hour. Everybody else stays up.

Sunday 3 - Freezer, then Building B, starting at 7. Freezer 3 hours (cold suits, slow going), Building B 2 hours. Everybody else stays up.

Order is fixed, and I want at least a week between them. Wi-Fi in each area changes over with its closet.

Option B only:
The fiber carrier quotes 60 to 75 days from order. Plan on 75. We would place it the day they sign. Until it is in and tested they are still on the one cable line, so be straight with them about that. The failover test is a 2-hour Sunday visit, 7 to 9 am, short blips across the whole site while we pull things and watch them come back. That counts as a change as far as Russell is concerned.

If the signature slips past Sept 4 I lose the week and we will not finish all three Sundays ahead of his holiday freeze. I would not start a cutover we can't finish, so it would go to January.

Walk survey for Wi-Fi is the Wednesday after Sunday 3. It's one guy with a laptop, no downtime, and Russell has OK'd it.

Jorge Howell
Project Manager
North Elm Signal & Data, Inc.
336-555-0142 x14
```

## NorthElm\_slide\_template.pptx

[Open the file](inputs/NorthElm_slide_template.pptx) · PowerPoint slides, 47 KB

**Slide 1**

Presentation title

Customer name  
Date

---

**Slide 2**

Slide title

Text 18 pt or larger. Labels in drawings 12 pt or larger.  
Colors are in the theme. Navy and orange first.  
Footer: job number and customer name. Turn on slide numbers.  
Any slide with a price carries the price date and how long it is good for.

## SRCS\_Sunday\_calendar.docx

[Open the file](inputs/SRCS_Sunday_calendar.docx) · Word document, 37 KB

Russell Knight, Warehouse Manager. August 17, 2026

Normal hours: Mon-Fri 4:00 am to 11:00 pm, Sat 5:00 am to 2:00 pm. Closed Sundays unless listed. Network work that takes anything down has to be on an open Sunday, between 6:00 am and 4:00 pm. We load for Monday after that.

| **Sunday**      | **What is going on**                                  | **Open for network work?** |
|-----------------|-------------------------------------------------------|----------------------------|
| Sep 6           | Labor Day weekend, building locked                    | No                         |
| Sep 13          | Closed                                                | Yes                        |
| Sep 20          | Freezer rack inspection, outside crew, all day        | No                         |
| Sep 27          | Quarter-end count, all areas                          | No                         |
| Oct 4           | Closed                                                | Yes                        |
| Oct 11          | Closed                                                | Yes                        |
| Oct 18          | Turkey inbound, dock and freezer running 5 am to 5 pm | No                         |
| Oct 25          | Closed                                                | Yes                        |
| Nov 1           | Closed                                                | Yes                        |
| Nov 8 to Dec 27 | Holiday season. See note                              | No                         |
| Jan 3           | Holiday season, last day                              | No                         |
| Jan 10          | Closed                                                | Yes                        |
| Jan 17          | Closed                                                | Yes                        |
| Jan 24          | Freezer defrost, all day                              | No                         |
| Jan 31          | Closed                                                | Yes                        |

Holiday season is Monday, November 2 through Sunday, January 3. No changes to anything the floor runs on, any day, no exceptions. Cable pulling, trenching and other work that does not take anything down is fine on weekdays before November 2. Check with me first for lift time in the freezer, two 4-hour blocks at most.

## SRCS\_design\_summary\_rev2.docx

[Open the file](inputs/SRCS_design_summary_rev2.docx) · Word document, 40 KB

Sandy Ridge Cold Storage, LLC, Sandy Ridge Road, Greensboro, NC  
Internal working document. Site survey July 14-15, 2026 (V. Castillo). Requirements meeting July 22 with Joan Lockhart, Russell Knight and Dylan Palmer. Drawings T-1 to T-3.

#### 1. The site

Main building, 118,000 sq ft: office (2 floors), 22-door dock, 34 F cooler, -10 F freezer. Building B, 46,000 sq ft dry storage, 240 ft east across the truck yard. Gate house at the road. 44 employees. Two shifts, 4:00 am to 11:00 pm weekdays. Pallets are picked and loaded by scanner against StockPoint, a hosted warehouse system (WMS). Phones are hosted too. With no internet, picking and truck check-in go to paper.

#### 2. What they have now

| **Closet** | **Serves**          | **Drops** | **Switch**                 | **Fed from**              |
|------------|---------------------|-----------|----------------------------|---------------------------|
| MDF        | Office, server room | 41        | HP 2910al-48G, 2012 (core) | \-                        |
| IDF-1      | Dock                | 27        | HP 2530-48G, 2014          | MDF                       |
| IDF-2      | Cooler              | 14        | HP 2530-48G, 2014          | IDF-1                     |
| IDF-3      | Freezer             | 17        | HP 2530-48G, 2014          | IDF-2                     |
| IDF-4      | Building B          | 22        | HP 2530-48G, 2014          | IDF-3, by yard conduit    |
| IDF-5      | Gate house          | 5         | 8-port PoE, 2016           | IDF-1, by roof radio link |

Closets hang one off the next. Any break takes down everything past it. One internet line, one firewall, one core switch, no battery in any closet outside the MDF. Everything is past end of support. PCs, scanners, phones, cameras, refrigeration controls and guest Wi-Fi share one network.

#### 3. Wi-Fi survey

Target is -67 dBm or better on 5 GHz at scanner height (5 ft), racks loaded. Today's figures were measured. New figures are from the survey model and will be checked with a walk survey after install.

| **Area**          | **APs today** | **APs new** | **Floor at target today** | **Floor at target, new design** |
|-------------------|---------------|-------------|---------------------------|---------------------------------|
| Office (2 floors) | 3             | 4           | 91%                       | 99%                             |
| Dock              | 3             | 8           | 72%                       | 98%                             |
| Cooler, 34 F      | 2             | 6           | 58%                       | 97%                             |
| Freezer, -10 F    | 2             | 8           | 31%                       | 96%                             |
| Building B        | 3             | 6           | 64%                       | 97%                             |
| Yard and gate     | 1             | 3           | 20%                       | 92%                             |
| Total APs         | 14            | 35          |                           |                                 |

APs in the cooler, freezer and yard are cold/outdoor rated (-40 F). Wi-Fi is the same in Options A and B.

#### 4. What both options include

- All switches, the firewall and all 14 APs replaced. 35 new APs on new Cat 6A.

- New single-mode fiber from the MDF straight to every closet, 10 Gb/s. No closet feeds another.

- Gate house on buried fiber. Radio link removed.

- One access switch per closet, one 48-port spare on the shelf. Swap is about the same work as today.

- Battery (UPS) in every closet and the MDF, 60 minutes at design load, and a dedicated circuit for each of the five closets.

- Six separate networks: office, scanners, phones, cameras, refrigeration controls, guest. Guests reach the internet only. Refrigeration controls are closed to everything but two named PCs and the refrigeration contractor's login.

- Monitoring from our shop. We see a failed link or switch when it happens.

#### 5. The two options

##### Option A: star

One core switch and one firewall in the MDF. One fiber to each closet. The cable internet line stays as the only line. The fiber to Building B goes in the existing yard conduit.

##### Option B: star with a second path

Everything in A, plus a second core switch and second firewall in IDF-2, 340 ft from the MDF. Each pair runs as one, with both sides working. The office, dock, cooler, freezer and Building B switches each connect to both cores over separate routes. Building B's second fiber goes in a new bore on the north side of the yard. A second internet line, 200/200 fiber from Carolina Crossroads Fiber, enters from the north at IDF-2. It shares no cable, pole line or building entrance with Triad Cable. Gate house is on one fiber to the MDF core in both options; a second bore to it was priced out as not worth it for five drops.

#### 6. Fiber links

| **Link**       | **Length (ft)** | **Route**                               | **Option** |
|----------------|-----------------|-----------------------------------------|------------|
| MDF to IDF-1   | 280             | Dock ceiling                            | A, B       |
| MDF to IDF-2   | 340             | West wall, cooler                       | A, B       |
| MDF to IDF-3   | 560             | Dock ceiling, east wall                 | A, B       |
| MDF to IDF-4   | 700             | Dock ceiling, existing yard conduit     | A, B       |
| MDF to IDF-5   | 540             | New gate bore                           | A, B       |
| IDF-2 to IDF-1 | 260             | Cooler/freezer wall                     | B          |
| IDF-2 to IDF-3 | 450             | North wall                              | B          |
| IDF-2 to IDF-4 | 830             | North wall, new north bore              | B          |
| IDF-2 to MDF   | 340             | Dock ceiling (away from the west route) | B          |

Lengths include 50 ft of slack. Total 2,420 ft for A, 4,300 ft for B. The two core switches are tied together over both MDF to IDF-2 routes.

#### 7. What happens when something fails

| **What fails**           | **Option A**                               | **Option B**                                                                                                          |
|--------------------------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Internet 1 (Triad Cable) | Whole site off until the carrier fixes it  | Moves to Internet 2 in about 30 seconds. Calls in progress drop and can be redialed. Scanners reconnect by themselves |
| Firewall                 | Whole site off until replaced or restarted | Other firewall takes over in under 10 seconds                                                                         |
| MDF core switch          | Whole site off until restarted or swapped  | IDF-2 core carries on in under 10 seconds. Gate house is off until the MDF core is back                               |
| Fiber to one closet      | That closet's area off until repaired      | Second path takes over in under 1 second (gate house: off until repaired)                                             |
| A closet's access switch | That closet's area off until swapped       | Same as A                                                                                                             |
| Power to one closet      | 60 minutes on battery                      | 60 minutes on battery                                                                                                 |

#### 8. What neither option fixes

- StockPoint going down on its own end.

- Loss of utility power longer than the batteries. The generator carries refrigeration only, not lights, dock or network.

- A failed access switch, which takes its own area down until the spare is in.

## SRCS\_drawings\_T1-T3.pdf

[Open the file](inputs/SRCS_drawings_T1-T3.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
NORTH ELM
SIGNAL & DATA, INC.
Greensboro, NC
336-555-0142
PROJECT
Network upgrade
CLIENT
Sandy Ridge Cold Storage, LLC
JOB NO.
26-0417
DATE
2026-08-12   REV 2
DRAWN
V. Castillo
SCALE
None
EXISTING NETWORK
(AS SURVEYED JUL 14-15)
T-1
EXISTING NETWORK, SCHEMATIC
INTERNET
Triad Cable coax 500/35
only line into the site
FIREWALL
SonicWall TZ 400
MDF  CORE SWITCH
HP ProCurve 2910al-48G (2012)
Office, server room
41 drops, 3 APs
280 ft
1 Gb MM
IDF-1  DOCK
HP 2530-48G PoE+ (2014)
27 drops, 3 APs
no UPS
260 ft
1 Gb MM
IDF-2  COOLER
HP 2530-48G PoE+ (2014)
14 drops, 2 APs
no UPS
270 ft
1 Gb MM
IDF-3  FREEZER
HP 2530-48G PoE+ (2014)
17 drops, 2 APs
no UPS
yard
1 Gb MM
IDF-4  BLDG B
HP 2530-48G PoE+ (2014)
22 drops, 3 APs
no UPS
5 GHz radio link, dock roof to gate house roof
IDF-5  GATE HOUSE
8-port PoE switch (2016)
5 drops, 1 AP
no UPS
NOTES
1.  Closets are fed one from the next. A closet that stops takes every closet to its right, and the gate if it is IDF-1, with it.
2.  All inter-building and closet fiber is 62.5/125 multimode (OM1), 2 strands lit at 1 Gb/s. Too long for 10 Gb/s. Not reused.
3.  14 APs, Aruba IAP-105 (802.11n). No current software.
4.  One flat network (192.168.1.0/24, extended to /22 in 2021): PCs, scanners, phones, 38 cameras, refrigeration controls and guest Wi-Fi.
5.  Phones are hosted VoIP. StockPoint WMS is hosted. Both need the internet line.
6.  All switches and the firewall are past the manufacturer's end of support.

--- page 2 of 3 ---
NORTH ELM
SIGNAL & DATA, INC.
Greensboro, NC
336-555-0142
PROJECT
Network upgrade
CLIENT
Sandy Ridge Cold Storage, LLC
JOB NO.
26-0417
DATE
2026-08-12   REV 2
DRAWN
V. Castillo
SCALE
1 in. = 72 ft (approx.)
SITE PLAN AND
FIBER ROUTES
T-2
SITE PLAN AND FIBER ROUTES
COOLER
34 F
FREEZER
-10 F
DOCK
doors 1-22
OFFICE
BUILDING B
dry storage
MDF
IDF-1
IDF-2
IDF-3
IDF-4
IDF-5 GATE HOUSE
EXISTING YARD CONDUIT, 240 ft
NEW NORTH BORE, 280 ft
NEW BORE, 420 ft
TRUCK YARD
SANDY RIDGE ROAD
Triad Cable enters from road at MDF
Carolina Crossroads Fiber enters from the north at IDF-2 (Option B)
LEGEND
New 12-strand single-mode from MDF. Options A and B.
Second-path 12-strand single-mode from IDF-2. Option B only.
Routes inside Main run at ceiling, shown offset for clarity.
Lengths per link are in the design summary, section 6.
Freezer is never crossed. Routes follow the dock or the north wall.

--- page 3 of 3 ---
NORTH ELM
SIGNAL & DATA, INC.
Greensboro, NC
336-555-0142
PROJECT
Network upgrade
CLIENT
Sandy Ridge Cold Storage, LLC
JOB NO.
26-0417
DATE
2026-08-12   REV 2
DRAWN
V. Castillo
SCALE
1 in. = 68 ft (approx.)
WI-FI ACCESS POINT
PLAN
T-3
WI-FI ACCESS POINTS, EXISTING AND NEW
COOLER
FREEZER
DOCK
OFFICE
BUILDING B
O01
O02
O03
O04
D01
D02
D03
D04
D05
D06
D07
D08
C01
C02
C03
C04
C05
C06
F01
F02
F03
F04
F05
F06
F07
F08
B01
B02
B03
B04
B05
B06
GATE HOUSE
Y01
Y02
Y03
LEGEND
New AP (35)
Existing AP, remove (14)
AREA
EXIST.
NEW
NEW AP TYPE
Office
3
4
AP-635, internal antenna
Dock
3
8
AP-654, directional antenna
Cooler
2
6
AP-577, cold rated
Freezer
2
8
AP-577, cold rated
Building B
3
6
AP-654, directional antenna
Yard and gate
1
3
AP-577, outdoor
Directional units aim down the aisles. O01-O02 second floor, O03-O04 first floor.
Y02 and Y03 are on the building walls facing the yard.
```

## SRCS\_outage\_log\_Aug25-Jul26.xlsx

[Open the file](inputs/SRCS_outage_log_Aug25-Jul26.xlsx) · Excel workbook, 10 KB

**Sheet: Outages**

| Network outages, Aug 2025 - Jul 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kept by Dylan Palmer. Only ones over 30 min. Areas: Office, Dock, Cooler, Freezer, Bldg B, Gate. |   |   |   |   |   |   |   |
| # | Date | Start | Min down | Areas down | Whole site? | What failed | Notes |
| 1 | 2025-08-21 | 05:40 | 95 | All | Y | Internet | Cable internet out. Triad Cable node down in our area. Nothing to do but wait. WMS and phones both gone. |
| 2 | 2025-09-17 | 13:20 | 50 | Dock, Cooler, Freezer, Bldg B, Gate | N | Power, IDF-1 | Breaker tripped, somebody had a pallet jack charger on the same circuit as the dock closet. No battery in there. Office was fine. |
| 3 | 2025-10-28 | 09:05 | 150 | Freezer, Bldg B | N | Switch, IDF-3 | Power supply in the freezer closet switch died. Swapped in the old one off the shelf. Bldg B runs through it so they were down too. |
| 4 | 2025-11-14 | 22:10 | 50 | All | Y | Internet | Triad Cable overnight maintenance started early. 2nd shift still loading. |
| 5 | 2025-12-09 | 06:15 | 220 | Bldg B | N | Fiber, yard | Fence contractor put an auger through the yard conduit between Main and Bldg B. NESD spliced it same day. |
| 6 | 2025-12-18 | 19:15 | 65 | Dock, Cooler, Freezer, Bldg B, Gate | N | Switch, IDF-1 | Dock closet switch locked up. Had to find the key, then pull the plug. Everything past it was down. |
| 7 | 2026-01-26 | 04:30 | 150 | All | Y | Utility power | Ice storm, Duke out. Whole site dark, refrigeration on generator, nobody working anyway. |
| 8 | 2026-02-18 | 10:40 | 105 | All | Y | Core switch, MDF | Main switch in server room hung. Power cycled twice before it came back. |
| 9 | 2026-03-12 | 14:00 | 45 | Gate | N | Radio link, gate | Wind moved the dish on the dock roof. Trucks checked in on paper. |
| 10 | 2026-04-07 | 07:50 | 90 | Cooler, Freezer, Bldg B | N | Fiber, IDF-1 to IDF-2 | Bad fiber connection at the cooler closet end. NESD re-terminated. |
| 11 | 2026-05-20 | 15:30 | 130 | All | Y | Internet | Triad Cable line cut by road crew on Sandy Ridge Rd. |
| 12 | 2026-06-16 | 08:30 | 80 | All | Y | Firewall, MDF | SonicWall froze after update. Rolled back. |
| 13 | 2026-07-09 | 11:10 | 50 | All | Y | WMS vendor | StockPoint (hosted WMS) down on their end, all their customers. Our network was up but scanners no good so counted it. |

**Sheet: Scanner tickets**

| Help tickets: scanner dropped or no signal |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Month | Office | Dock | Cooler | Freezer | Bldg B | Gate | Total |
| 2025-08-01 | 0 | 3 | 4 | 9 | 2 | 1 | 19 |
| 2025-09-01 | 1 | 2 | 3 | 8 | 3 | 2 | 19 |
| 2025-10-01 | 0 | 4 | 5 | 11 | 2 | 1 | 23 |
| 2025-11-01 | 0 | 5 | 6 | 14 | 4 | 2 | 31 |
| 2025-12-01 | 0 | 6 | 7 | 16 | 4 | 3 | 36 |
| 2026-01-01 | 0 | 3 | 4 | 10 | 2 | 2 | 21 |
| 2026-02-01 | 1 | 2 | 3 | 9 | 1 | 1 | 17 |
| 2026-03-01 | 0 | 3 | 4 | 9 | 2 | 2 | 20 |
| 2026-04-01 | 0 | 2 | 4 | 10 | 3 | 1 | 20 |
| 2026-05-01 | 0 | 3 | 5 | 11 | 2 | 1 | 22 |
| 2026-06-01 | 0 | 4 | 4 | 12 | 2 | 2 | 24 |
| 2026-07-01 | 0 | 3 | 5 | 12 | 3 | 1 | 24 |
| Total | 2 | 40 | 54 | 131 | 30 | 19 | 276 |

## SRCS\_pricing\_2026-08-14.xlsx

[Open the file](inputs/SRCS_pricing_2026-08-14.xlsx) · Excel workbook, 13 KB

**Sheet: Install price**

| North Elm Signal &amp; Data, Inc. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sandy Ridge Cold Storage, LLC   Job 26-0417   Network upgrade, Options A and B |   |   |   |   |   |   |   |
| Priced by A. Rojas, August 14, 2026. Customer prices, approved for release. Tax included. |   |   |   |   |   |   |   |
| Section | Item | Unit | Unit price | Qty A | Qty B | Option A | Option B |
| Equipment | Core switch, Aruba CX 6300M 24-port SFP+, dual power supply | ea | 9850 | 1 | 2 | 9850 | 19700 |
| Equipment | Access switch, Aruba CX 6200F 48-port PoE (5 in service, 1 spare on site) | ea | 4380 | 6 | 6 | 26280 | 26280 |
| Equipment | Gate house switch, Aruba CX 6200F 12-port PoE | ea | 1690 | 1 | 1 | 1690 | 1690 |
| Equipment | Firewall, FortiGate 90G | ea | 3940 | 1 | 2 | 3940 | 7880 |
| Equipment | 10G long-reach optic, SFP+ LR | ea | 165 | 10 | 22 | 1650 | 3630 |
| Equipment | 10G direct-attach cable, in rack | ea | 95 | 1 | 2 | 95 | 190 |
| Equipment | Indoor AP, Aruba AP-635 (office) | ea | 865 | 4 | 4 | 3460 | 3460 |
| Equipment | Indoor AP with directional antenna, Aruba AP-654 (dock, Bldg B) | ea | 1420 | 14 | 14 | 19880 | 19880 |
| Equipment | Cold/outdoor rated AP, Aruba AP-577 (cooler, freezer, yard) | ea | 1985 | 17 | 17 | 33745 | 33745 |
| Equipment | Rack UPS with extended battery, network card | ea | 2150 | 6 | 6 | 12900 | 12900 |
| Equipment | Extra battery pack and wall cabinet, IDF-2 | lot | 2230 | 0 | 1 | 0 | 2230 |
|   | Subtotal, equipment |   |   |   |   | 113490 | 131585 |
| Cabling and site work | Single-mode fiber, 12-strand, installed | ft | 4.1 | 2420 | 4300 | 9922 | 17630 |
| Cabling and site work | Fiber termination and test, both ends | cable | 420 | 5 | 9 | 2100 | 3780 |
| Cabling and site work | Directional bore with 2 in. conduit, gate house | ft | 19 | 420 | 420 | 7980 | 7980 |
| Cabling and site work | Directional bore with 2 in. conduit, north yard to Bldg B | ft | 19 | 0 | 280 | 0 | 5320 |
| Cabling and site work | Cat 6A cable drop to AP, tested | ea | 285 | 35 | 35 | 9975 | 9975 |
| Cabling and site work | Cooler/freezer wall penetrations, sealed and heat traced | lot | 2400 | 1 | 1 | 2400 | 2400 |
| Cabling and site work | Dedicated 20 A circuit per closet (licensed sub) | ea | 640 | 5 | 5 | 3200 | 3200 |
|   | Subtotal, cabling and site work |   |   |   |   | 35577 | 50285 |
| Labor | Engineering, configuration and bench staging | hr | 145 | 64 | 92 | 9280 | 13340 |
| Labor | Installation labor, weekday | hr | 95 | 150 | 186 | 14250 | 17670 |
| Labor | Sunday cutover window, crew of four | ea | 2850 | 3 | 3 | 8550 | 8550 |
| Labor | Sunday failover test, crew of two | ea | 1400 | 0 | 1 | 0 | 1400 |
| Labor | Project management | hr | 125 | 40 | 48 | 5000 | 6000 |
| Labor | Post-install Wi-Fi survey, as-built drawings, half-day training | lot | 3100 | 1 | 1 | 3100 | 3100 |
| Labor | Remove and recycle old equipment | lot | 1200 | 1 | 1 | 1200 | 1200 |
|   | Subtotal, labor |   |   |   |   | 41380 | 51260 |
|   | TOTAL INSTALLED PRICE |   |   |   |   | 190447 | 233130 |

**Sheet: Yearly cost**

| Yearly cost, as today and after each option |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Today's figures are from Sandy Ridge's bills and our invoices, Aug 2025 to Jul 2026. |   |   |   |   |   |   |   |   |   |
| Item | Billed per | Unit price | Times per year | Qty today | Qty A | Qty B | Today / yr | Option A / yr | Option B / yr |
| Internet 1: Triad Cable Business, 500/35 coax (existing) | month | 389 | 12 | 1 | 1 | 1 | 4668 | 4668 | 4668 |
| Internet 2: Carolina Crossroads Fiber, 200/200 dedicated, 36-month term | month | 640 | 12 | 0 | 0 | 1 | 0 | 0 | 7680 |
| Existing SonicWall subscription | year | 1150 | 1 | 1 | 0 | 0 | 1150 | 0 | 0 |
| FortiGate subscription and support, per firewall | year | 1480 | 1 | 0 | 1 | 2 | 0 | 1480 | 2960 |
| Core switch hardware support, next business day | year | 620 | 1 | 0 | 1 | 2 | 0 | 620 | 1240 |
| Cloud management, per switch in service | year | 145 | 1 | 0 | 7 | 8 | 0 | 1015 | 1160 |
| Cloud management, per AP | year | 110 | 1 | 0 | 35 | 35 | 0 | 3850 | 3850 |
| NESD monitoring and support plan | month | 575 | 12 | 0 | 1 | 1 | 0 | 6900 | 6900 |
| NESD time-and-material service calls (Aug 2025 to Jul 2026 actual) | year | 11640 | 1 | 1 | 0 | 0 | 11640 | 0 | 0 |
| TOTAL PER YEAR |   |   |   |   |   |   | 17458 | 18533 | 28458 |

**Sheet: Terms and notes**

| Terms and notes |   |
|---|---|
| 1. | Prices are good through September 14, 2026. |
| 2. | Payment: 40% with signed order, 40% on equipment delivery to our shop, 20% on acceptance. |
| 3. | Multi-year comparisons: use the install price plus flat yearly cost. No inflation, no financing, all lines for the full term. |
| 4. | Internet 2 is billed by the carrier direct to Sandy Ridge. Install charge waived on the 36-month term. |
| 5. | One-year workmanship warranty. Equipment carries the manufacturer's warranty. |
| 6. | Includes one spare 48-port switch kept on site, both options. |
| 7. | Not included: new computers, scanners, phones or cameras; patching of walls other than our own penetrations; rock in the bores (unit price \$46/ft if hit). |
