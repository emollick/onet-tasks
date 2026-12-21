# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carrow\_11GHz\_project\_mail.txt

[Open the file](inputs/Carrow_11GHz_project_mail.txt) · text, 10 KB

```
Exported from shared mailbox "netserv-projects", folder Carrow 11 GHz, 2026-07-06. 8 messages.

==============================================================================
From: Vincent Yazzie <vincent.yazzie@telverawireless.com>
To: Amy Okafor <amy.okafor@boyerridgecoop.com>
Date: Thu, 11 Jun 2026 10:22:41 -0500
Subject: Boyer Ridge PX-11: settings

Amy,

Here is the text file I normally send. It is what we used at Keel Creek last fall and it went in first try. Change the names and addresses.

Dunmore:
  set system name DUN-PX11
  set mgmt ip <ip> gateway <gw>
  set mgmt vlan 199
  set port traffic p1
  set radio bandwidth 40
  set radio tx-frequency 10815.000
  set radio acm min qpsk max 1024qam
  set ntp server <ntp>
  commit
  save

Carrow:
  set system name CAR-PX11
  set mgmt ip <ip> gateway <gw>
  set mgmt vlan 199
  set port traffic p1
  set radio bandwidth 40
  set radio tx-frequency 11305.000
  set radio acm min qpsk max 1024qam
  set ntp server <ntp>
  commit
  save

Keel Creek was on 3.8.1. You should put both of yours on 4.2.1 before they go up. There is a fix in there for the SFP port and one for DC input, and 3.x is out of support in October. Everything not in the file stays at default.

On the dish you will see about -37 dBm on this path per the design report. The crates are packed by site, so the low radio is with Dunmore and the high one with Carrow.

Vincent Yazzie
Applications Engineering, Telvera Wireless

==============================================================================
From: Cynthia Perry <cynthia.perry@boyerridgecoop.com>
To: Dwight Watkins <dwight.watkins@boyerridgecoop.com>; Amy Okafor <amy.okafor@boyerridgecoop.com>; Eric Weber <eric.weber@boyerridgecoop.com>
Date: Wed, 24 Jun 2026 08:05:10 -0500
Subject: Carrow train, week of July 20

All,

The 110-car corn shuttle for Carrow is confirmed. Railroad places it Tuesday July 21 at 18:00. Free time ends Wednesday July 22 at 18:00 and after that it costs us. Dwight plans to release by 17:00 Wednesday. He wants the legs turning from 16:00 Tuesday to blend ahead.

The bulk weigher and the grade certificates need the line to Dunmore from placement to release. I do not want to hear about a ticket that did not print.

There is no other train at Carrow until the second week of August.

Cynthia Perry
Vice President, Grain

==============================================================================
From: Dwight Watkins <dwight.watkins@boyerridgecoop.com>
To: Eric Weber <eric.weber@boyerridgecoop.com>; Amy Okafor <amy.okafor@boyerridgecoop.com>
Date: Thu, 25 Jun 2026 06:48:55 -0500
Subject: RE: Carrow train, week of July 20

Eric,

What I can give you that week:

Monday the 20th legs are locked out all day, starting 07:00. Tuesday locked out until 16:00, then they run until the train is released Wednesday. We need an hour after that to shut down and clean. Call it 18:00 Wednesday before anybody goes back in or up. Thursday the 23rd is clean-up, legs locked out all day. Friday 06:00 we are running again.

Scale is open 07:00 to 17:00 Monday to Friday. Agronomy is spraying fungicide, so their dispatch desk here starts at 04:30 every day through the first week of August, Saturday too. They use the phones and the dispatch program on the PC. Dispatch closes at 20:00.

Nights there is nobody here except during the train. I will come in Wednesday night if you need a body. My cell is 712-555-0174.

People here will ask me what to do when the phones act funny. Last winter they unplugged everything in the cabinet and plugged it back in and it took Eric half a day. Give me something I can put on the wall.

Dwight

==============================================================================
From: Lars Drummond <lars@drummondtower.com>
To: Eric Weber <eric.weber@boyerridgecoop.com>
Date: Fri, 26 Jun 2026 16:30:02 -0500
Subject: Carrow / Dunmore dish job - crew and method

Eric

We are good for July 20-23. Me and two climbers (crew A) all four days, 07:00 to 17:00, Monday to Thursday. Crew B is two men, Tuesday the 21st only. They finish something in Carroll Monday and go to Nebraska Wednesday. After Thursday my next open days are August 31 and on.

How I see the hours:
  Carrow, pull cable dish to cabinet or wherever you want it ....... 5 hrs
  Carrow, mount, dish and radio up and landed ...................... 4 hrs
  Carrow, ground, surge, terminate, dress .......................... 3 hrs
  Dunmore, everything including cable (crew B) ..................... 5 hrs
  Pointing, a man at each dish ..................................... 3 hrs
  Carrow, old dish and radio down to the ground .................... 2.5 hrs
First two at Carrow can go in either order. Same men do both.

Method at Carrow: hoist from the roof davit, tag line to the north side. For the ground we Cadweld the tail to the headhouse steel, two shots, and grind it clean first. Lasts forever. Same at Dunmore on the tower ring. Standoffs on the roof we shoot in with the powder gun.

We have inclinometer, compass, voltmeter, torque wrenches, and fiber scope. No laptop. One of yours needs to talk to the radios.

All of us are current on climb cert and had the Carrow orientation in 2024. Do we need it again?

Lars Drummond
Drummond Tower Service
712-555-0186

==============================================================================
From: Eric Weber <eric.weber@boyerridgecoop.com>
To: Amy Okafor <amy.okafor@boyerridgecoop.com>; Anthony Olson <anthony.olson@boyerridgecoop.com>
Date: Mon, 29 Jun 2026 13:11:37 -0500
Subject: Carrow kit and plan

Amy,

Everything from Telvera is in cage B at Dunmore and checked. Survey is on the share.

My plan for Carrow is injector in the box on the distributor floor next to the old one. 31 ft of cable, done by lunch, and it uses the converter and the fiber that are already there. If Donald does not like that I will put the injector in the MCC room. It is 312 ft from the dish, then the spare Cat 5e to the cabinet, 122. Both are under 328.

I can be at Carrow all week. Monday and Tuesday days with Lars, Wednesday night in the scale house. Whoever is at Dunmore does the core side. I need the steps written out, I do not do the core switch often and I have not touched a PX-11. Laptops with console cables are ready, two of them. iperf3 is on both.

I will take the old radio down to the warehouse after.

Eric
712-555-0151

==============================================================================
From: Anthony Olson <anthony.olson@boyerridgecoop.com>
To: Eric Weber <eric.weber@boyerridgecoop.com>; Amy Okafor <amy.okafor@boyerridgecoop.com>
Date: Tue, 30 Jun 2026 09:40:18 -0500
Subject: RE: Carrow kit and plan

I am on for the 22nd and can sit in Dunmore from 21:00 until it is done. I can do the core side from your steps as well as the call server.

Phones: 14 at Carrow, all on VLAN 120. When the line changes over they lose registration and come back by themselves in 2 to 3 minutes. On LTE the call server allows 4 calls at a time for Carrow. The fifth caller gets fast busy. Phones show a small triangle at the top right of the screen when they are on the backup, I set that up in 2023.

Email, cameras and the internet do not go over LTE. Scale tickets and the bulk weigher do. The dispatch program is in the VLAN 110 group so it does not either. Dispatch has a tablet with its own SIM.

We put LTE in at Schaller Road, Maple Bend and Carrow the same month. The failover at Carrow was last tried in November 2023, data only. I do not think anyone made a call on it.

Help desk is 712-555-0120, answered 24 hours, after hours it goes to whoever is on call.

Anthony Olson
Voice Systems Administrator

==============================================================================
From: Amy Okafor <amy.okafor@boyerridgecoop.com>
To: Carol Esposito <carol.esposito@boyerridgecoop.com>; Eric Weber <eric.weber@boyerridgecoop.com>; Anthony Olson <anthony.olson@boyerridgecoop.com>
Date: Thu, 2 Jul 2026 17:52:29 -0500
Subject: Carrow radio: where I got to before leave

Carol, all,

I am out from tomorrow until September 14 and will not be reading mail. Where the Carrow job stands:

- New switch ports are built on both switches, Dunmore Gi1/0/22 and Carrow Gi1/0/24, copied from the old radio ports so they behave the same. On the day it is just plugging in.
- VLAN 199 exists on the core for radio management, 10.41.99.0/28. Core is .1. I set aside .2 for the Dunmore radio and .3 for the Carrow radio, .10 and .11 for laptops. Not created on the Carrow switch yet. NTP is 10.1.10.20.
- VLAN 999 is free on both if you want one for test traffic. Not created.
- Captures of the running configs are from July 1. Nothing is planned on either switch before the job.
- When we swapped the old radio in March 2022 we had to go back. From the decision to phones and tickets working again took 35 minutes, same two switches. That is the only number we have.
- BPDU filter went on the radio ports in 2019 because the 5.8 radio choked on topology changes. 
- License is in the folder. Nobody has told the FCC anything yet, since nothing is built.

The MOP is not started. Number MOP-2026-031 is reserved in the register.

Amy

==============================================================================
From: Donald OBrien <donald.obrien@boyerridgecoop.com>
To: Carol Esposito <carol.esposito@boyerridgecoop.com>; Eric Weber <eric.weber@boyerridgecoop.com>
Date: Fri, 3 Jul 2026 08:15:00 -0500
Subject: Contractors at Carrow

Carol,

The current safety sheet for Carrow is attached to the job folder. I will do orientation myself Monday the 20th at 07:00. Everybody who has not had it since July 2025 sits through it, including Lars.

I am at Carrow Monday and Tuesday, in Des Moines Wednesday and Thursday. Phone is on, 712-555-0139. Dwight writes the permits.

Donald
```

## E911\_location\_tables\_2026-06.xlsx

[Open the file](inputs/E911_location_tables_2026-06.xlsx) · Excel workbook, 9 KB

**Sheet: ERL**

| ERL | Location | Dispatchable address | Detail sent | County PSAP | Callback number | Address validated |
|---|---|---|---|---|---|---|
| ERL-001 | Dunmore main office | 1200 Elevator Road, Dunmore, IA | Office building | Crawford County | 712-555-0202 | 2026-02-11 |
| ERL-002 | Dunmore feed mill | 1240 Elevator Road, Dunmore, IA | Mill control room | Crawford County | 712-555-0204 | 2026-03-12 |
| ERL-003 | Dunmore agronomy | 1310 Elevator Road, Dunmore, IA | Agronomy office | Crawford County | 712-555-0206 | 2026-04-13 |
| ERL-004 | Dunmore truck shop | 1322 Elevator Road, Dunmore, IA | Shop office | Crawford County | 712-555-0208 | 2026-01-14 |
| ERL-005 | Schaller Road elevator | 4410 Schaller Road, Wexcombe, IA | Scale house | Sac County | 712-555-0210 | 2026-02-15 |
| ERL-006 | Deloit Junction elevator | 2085 M Avenue, Rudd Station, IA | Scale house | Crawford County | 712-555-0212 | 2026-03-16 |
| ERL-007 | Arthur Road elevator | 1177 Arthur Road, Pell Grove, IA | Scale house | Ida County | 712-555-0214 | 2026-04-17 |
| ERL-008 | Boyer Siding | 508 Depot Street, Boyer Siding, IA | Office | Crawford County | 712-555-0216 | 2026-01-18 |
| ERL-009 | Keel Creek agronomy | 3316 Highway 39, Keel Creek, IA | Agronomy office | Crawford County | 712-555-0218 | 2026-02-19 |
| ERL-010 | Maple Bend elevator | 29104 310th Street, Maple Bend, IA | Scale house | Ida County | 712-555-0220 | 2026-03-20 |
| ERL-011 | Ostrander elevator | 77 Railroad Street, Ostrander, IA | Scale house | Sac County | 712-555-0222 | 2026-04-21 |
| ERL-012 | Ostrander feed store | 12 Main Street, Ostrander, IA | Store | Sac County | 712-555-0224 | 2026-01-22 |
| ERL-013 | Vail Corner fertilizer | 1904 350th Street, Vail Corner, IA | Plant office | Crawford County | 712-555-0226 | 2026-02-23 |
| ERL-014 | Carrow elevator | 31874 Osage Avenue, Carrow, IA | Scale house | Ida County | 712-555-0228 | 2026-03-24 |
| ERL-015 | Nolan Station elevator | 640 Grain Street, Nolan Station, IA | Scale house | Monona County | 712-555-0230 | 2026-04-25 |
| ERL-016 | Soldier Creek agronomy | 21450 Larpenteur Road, Soldier Creek, IA | Agronomy office | Monona County | 712-555-0232 | 2026-01-26 |
| ERL-017 | Tamarack seed plant | 905 Industrial Drive, Tamarack, IA | Plant office | Carroll County | 712-555-0234 | 2026-02-10 |
| ERL-018 | Tamarack fuel and propane | 911 Industrial Drive, Tamarack, IA | Bulk office | Carroll County | 712-555-0236 | 2026-03-11 |
| ERL-019 | Halstrom elevator | 1633 Quail Avenue, Halstrom, IA | Scale house | Carroll County | 712-555-0238 | 2026-04-12 |
| ERL-020 | Wexcombe feed store | 218 Second Street, Wexcombe, IA | Store | Sac County | 712-555-0240 | 2026-01-13 |

**Sheet: Subnets**

| Source address seen by call server | ERL | Use | Entered | By |
|---|---|---|---|---|
| 10.1.20.0/24 | ERL-001 | Main office phones | 2019-04-02 | AO |
| 10.1.21.0/24 | ERL-002 | Feed mill phones | 2019-04-02 | AO |
| 10.1.22.0/24 | ERL-003 | Agronomy phones | 2019-04-02 | AO |
| 10.1.23.0/24 | ERL-004 | Truck shop phones | 2019-04-02 | AO |
| 10.12.20.0/24 | ERL-005 | Schaller Road phones | 2019-04-08 | AO |
| 10.14.20.0/24 | ERL-006 | Deloit Junction phones | 2019-04-09 | AO |
| 10.18.20.0/24 | ERL-007 | Arthur Road phones | 2019-04-10 | AO |
| 10.21.20.0/24 | ERL-008 | Boyer Siding phones | 2019-04-11 | AO |
| 10.24.20.0/24 | ERL-009 | Keel Creek phones | 2019-04-12 | AO |
| 10.27.20.0/24 | ERL-010 | Maple Bend phones | 2019-04-13 | AO |
| 10.31.20.0/24 | ERL-011 | Ostrander phones | 2019-04-14 | AO |
| 10.32.20.0/24 | ERL-012 | Ostrander store phones | 2019-04-15 | AO |
| 10.36.20.0/24 | ERL-013 | Vail Corner phones | 2019-04-16 | AO |
| 10.41.20.0/24 | ERL-014 | Carrow phones | 2019-04-17 | AO |
| 10.44.20.0/24 | ERL-015 | Nolan Station phones | 2019-04-18 | AO |
| 10.47.20.0/24 | ERL-016 | Soldier Creek phones | 2019-04-19 | AO |
| 10.52.20.0/24 | ERL-017 | Tamarack seed phones | 2019-04-20 | AO |
| 10.53.20.0/24 | ERL-018 | Tamarack fuel phones | 2019-04-21 | AO |
| 10.58.20.0/24 | ERL-019 | Halstrom phones | 2019-04-22 | AO |
| 10.61.20.0/24 | ERL-020 | Wexcombe store phones | 2019-04-23 | AO |
| 10.99.0.0/16 | ERL-001 | VPN and tunnel pool (staff laptops, softphones) | 2020-03-23 | AO |
| 10.99.3.2/32 | ERL-005 | Schaller Road LTE router | 2023-11-08 | AOl |
| 10.99.5.2/32 | ERL-010 | Maple Bend LTE router | 2024-02-15 | AOl |
| 0.0.0.0/0 | ERL-001 | Default | 2019-04-02 | AO |

**Sheet: Notes**

- Location tables for the hosted call server, 911 routing. Owner: Anthony Olson.
- The call server looks at the source address of the phone's registration and takes the longest match in "Subnets". The ERL found is what the 911 center receives.
- Changes are live about 5 minutes after "Publish". Changes are made by Anthony Olson on two working days' notice.
- Test a phone with 933. The carrier's recording reads back the callback number and the address on file. It does not reach the 911 center.
- Audit of 2026-02-18: all ERL addresses validated. Table "Subnets" not in the scope of the audit.

## EHS-CAR-07\_site\_safety\_sheet.pdf

[Open the file](inputs/EHS-CAR-07_site_safety_sheet.pdf) · PDF, 4 KB

```
EHS-CAR-07 rev. 2026-03-09  |  Uncontrolled when printed
Page 1
BOYER RIDGE COOPERATIVE – ENVIRONMENTAL, HEALTH & SAFETY
Carrow Elevator: Site Safety Sheet for Contractors
EHS-CAR-07, revised March 9, 2026. Owner: Donald OBrien, Director of EHS. Location manager: Dwight Watkins.
1. Site
Carrow Elevator, 31874 Osage Avenue, Carrow, Iowa (Ida County). Concrete headhouse and annex, 2.9 million
bushels. Upright licensed storage, rail loadout on the north siding, dry fertilizer shed and scale house to the south.
Gate code is issued at orientation.
2. Area classification
Summary of drawing E-004 rev 5 (2023). Material: corn and soybean dust, Group G.
Area
Classification
Notes
Boot pit, tunnel, work floor
Class II, Division 1
Reclaim conveyors and leg boots
Headhouse shaft and manlift
Class II, Division 2
Doors normally closed
Distributor floor and scale floor (upper
headhouse)
Class II, Division 1
Open spouts and leg heads
Headhouse roof, outdoors
Unclassified
Except within 5 ft of the two leg vents and the roof
hatch: Division 2
North face of headhouse, outdoors
Unclassified
MCC room (ground level, south side)
Unclassified
Separate building entry. Pressurized, loss-of-pressure
alarm
Scale house and office
Unclassified
120 ft from headhouse
3. Rules for contractors
1. All contractors attend site orientation (90 minutes) before starting. Orientation is at 07:00 on the first day. It is
good for 12 months.
2. Sign in and out at the scale house every day. The location manager must know who is on the roof.
3. No contractor is to be inside the headhouse or on the headhouse roof while any bucket leg is running. The
location manager locks out the legs and hangs the tag. Contractors add their own lock.
4. The manlift is for employees only. Contractors use the outside ladder with the cable-type climbing device. 100
percent tie-off above 4 ft on the roof.
5. No climbing in sustained wind above 25 mph or gusts above 30 mph, or within 30 minutes of thunder. No
climbing after dark.
6. Work permits are issued by the location manager on the day and are not transferable. Permits used at this site:
roof access, hot work, bin entry, confined space, lockout, crane and lift. The contractor asks for the permits its work
needs.
7. No smoking on site. Phones and tablets are not used inside the headhouse unless rated for the area.
8. Keep the rail siding clear. Blue flag rules belong to the railroad.
9. Housekeeping: clean up metal shavings, wire ends and packing the same day.
4. Emergency
Call 911. Say “Carrow Elevator, 31874 Osage Avenue, Carrow, Ida County”. Send someone to the gate on Osage.
Muster point is the flagpole at the scale house. Nearest hospital is in Ida Grove. EHS on call: 712-555-0139.
```

## FCC\_license\_WRRD417-418\_ref\_copy.pdf

[Open the file](inputs/FCC_license_WRRD417-418_ref_copy.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
WRRD 417 / WRRD 418  -  Reference copy, Network Services file 2025-02
Page 1
REFERENCE COPY
Microwave Industrial/Business Pool  |  Radio Service Code MG  |  Point-to-point
Licensee
Boyer Ridge Cooperative
Call sign (station 1)
WRRD 417
Attn
Carol Esposito, Director of Network Services
Call sign (station 2)
WRRD 418
Address
1200 Elevator Road, Dunmore, IA
File number
0011478260
Grant date
02-14-2025
Expiration date
02-14-2035
Effective date
02-14-2025
Print date
03-03-2025
1. Station locations
Loc.
Station
Latitude
(NAD83)
Longitude
(NAD83)
Ground elev.
AMSL
Support structure
Antenna
height AGL
001
WRRD 417 - Dunmore office
tower, Crawford County
42-08-31.4 N
095-27-12.6 W
424.3 m (1,392
ft)
Self-supporting
lattice tower, 36.6
m (120 ft)
32.9 m (108
ft)
002
WRRD 418 - Carrow
elevator headhouse, Ida
County
42-14-59.8 N
095-32-53.0 W
386.5 m (1,268
ft)
Building (grain
elevator
headhouse)
57.3 m (188
ft)
2. Transmit paths
Path 1
Path 2
Transmit location
001 WRRD 417
002 WRRD 418
Receive location
002 WRRD 418
001 WRRD 417
Transmit frequency (MHz)
11305.00000
10815.00000
Tolerance (%)
0.0005
0.0005
Emission designator
40M0D7W
40M0D7W
Maximum EIRP (dBm)
56.0
56.0
Transmit polarization
V
V
Transmit antenna
Telvera HP3-11, 0.9 m (3 ft), Cat. A
Telvera HP3-11, 0.9 m (3 ft), Cat. A
Transmit antenna gain (dBi)
38.3
38.3
Antenna half-power beamwidth (deg)
2.1
2.1
Azimuth to receive site (deg, true)
326.9
146.9
Elevation angle (deg)
-0.1
0.0
Receive antenna
HP3-11, 38.3 dBi, 188 ft AGL
HP3-11, 38.3 dBi, 108 ft AGL
Modulations coordinated
QPSK, 16/64/256/1024 QAM (adaptive)
QPSK, 16/64/256/1024 QAM (adaptive)
Path length 14.30 km (8.89 mi). Maximum EIRP shown applies to every modulation listed.
3. Construction
Call sign
Construction period
Construction deadline
Notification of construction on file
WRRD 417
18 months
08-14-2026
None
WRRD 418
18 months
08-14-2026
None
4. Conditions
Pursuant to Section 309(h) of the Communications Act of 1934, as amended, this license does not vest in the
licensee any right to operate the station nor any right in the use of the frequencies designated in the license beyond

--- page 2 of 2 ---
WRRD 417 / WRRD 418  -  Reference copy, Network Services file 2025-02
Page 2
the term thereof nor in any other manner than authorized herein. This license is subject to the right of use or control
conferred by Section 706 of the Act.
Frequency plan coordinated under Section 101.103. Prior coordination notice PCN-24-118830 (revised 11-22-2024)
– no objections outstanding. Supersedes notice PCN-24-117905 dated 10-04-2024.
This copy is kept by Network Services for use in the field. It is not an official FCC document. The authorization of record is held in the
Universal Licensing System.
```

## PL-61873\_packing\_list\_received.xlsx

[Open the file](inputs/PL-61873_packing_list_received.xlsx) · Excel workbook, 7 KB

**Sheet: Received**

| Telvera Wireless - Packing list PL-61873 |   |   |   |   |   |
|---|---|---|---|---|---|
| Order BRC-PO 26-1174. Shipped 2026-06-22. Received 2026-06-26, E. Weber, Dunmore warehouse |   |   |   |   |   |
| Crate | Line | Part | Description | Qty | Serial / note |
| 1 DUNMORE | 1 | PX11-L | ODU, 11 GHz, hw rev C, blue label | 1 | T611L-20417, label sw 3.8.1 |
| 1 DUNMORE | 2 | HP3-11 | Antenna 3 ft shrouded with radome and pipe mount | 1 | H3-88213 |
| 1 DUNMORE | 3 | INJ-90 | PoE injector 90 W, 802.3bt | 1 | IJ-40772 |
| 1 DUNMORE | 4 | SPD-E | Surge protector, Ethernet PoE, outdoor | 2 |   |
| 1 DUNMORE | 5 | GK-6 | Ground kit, 6 AWG x 5 ft, two-hole compression lug 3/8 in., 1 in. centers | 3 |   |
| 2 CARROW | 6 | PX11-H | ODU, 11 GHz, hw rev C, orange label | 1 | T611H-20388, label sw 3.2.4 (repair pool unit) |
| 2 CARROW | 7 | HP3-11 | Antenna 3 ft shrouded with radome and pipe mount | 1 | H3-88219 |
| 2 CARROW | 8 | INJ-90 | PoE injector 90 W, 802.3bt | 1 | IJ-40779 |
| 2 CARROW | 9 | SPD-E | Surge protector, Ethernet PoE, outdoor | 2 |   |
| 2 CARROW | 10 | GK-6 | Ground kit, 6 AWG x 5 ft, two-hole compression lug 3/8 in., 1 in. centers | 3 |   |
| 3 COMMON | 11 | CAT6A-OSP | Cat 6A F/UTP outdoor, shielded connectors (30), reel | 1 | 1000 ft |
| 3 COMMON | 12 | HYB-18-500 | Hybrid cable 2 x 18 AWG + 2 fiber OS2, 500 ft, terminated LC / tails | 1 | From returned order 25-0987, reel tag HY-5521, test sheet attached |
| 3 COMMON | 13 | PS-120 | DC supply 47-56 V, 120 W, rack shelf | 1 | PS-11906, from order 25-0987 |
| 3 COMMON | 14 | SPD-D | Surge protector, DC two-pole with fiber pass-through | 2 | From order 25-0987 |
| 3 COMMON | 15 | SFP-LX | SFP 1000BASE-LX, LC duplex, 1310 nm, -40 to +85 C | 3 |   |
| 3 COMMON | 16 | BK-11 | Bench kit: WR-90 to SMA adaptor (2), SMA cable 3 ft (3), fixed attenuator 30 dB 2 W 18 GHz (3) | 1 | On loan, return to Telvera |
| 3 COMMON | 17 | CG-M25 | Cable glands and blank caps, kit | 4 |   |
| 3 COMMON | 18 | LC-LC-SM-3 | Patch cord OS2 LC duplex, 3 m | 2 |   |
| 3 COMMON | 19 | WP-KIT | Weatherproofing tape kit, butyl and vinyl | 4 |   |
| 3 COMMON | 20 | HG-HYB | Hoisting grip for HYB-18 | 2 |   |
| 3 COMMON | 21 | UV-TIE | Stainless and UV ties, standoff clamps, bag | 6 |   |
| Checked against order. No shortages. No damage. All crates in warehouse cage B. EW 6/26 |   |   |   |   |   |

## PX-11\_release\_notes\_4.2.1.txt

[Open the file](inputs/PX-11_release_notes_4.2.1.txt) · text, 3 KB

```
TELVERA WIRELESS
PX-11 SOFTWARE RELEASE NOTES                                   Document 451-11028-421
Release 4.2.1                                                  22 May 2026
================================================================================

1. FILES
   px11-4.2.1.tvi        118,402,048 bytes
   px11-3.6.5.tvi         96,731,136 bytes   (step release, see 3)
   SHA-256 values are on the download page and inside each .tvi.sig file.
   "show image" prints the value the unit has calculated. Compare before "boot".

2. WHAT IS NEW IN 4.2.1
   - 1024QAM at 40 MHz on PX11-H units of hardware revision C.
   - "commit confirmed" accepted from the web page.
   - RSSI voltage filtered (0.5 s) for steadier reading with a hand meter.

3. UPGRADE PATHS
   Running release           Path to 4.2.1
   -----------------------   ---------------------------------------------------
   4.0.0 - 4.2.0             direct
   3.6.5 - 3.8.x             direct
   3.0.0 - 3.6.4             load 3.6.5, boot, then load 4.2.1
   2.x                       return to factory

   A unit below 3.6.5 that is given a 4.x image rejects it with error E-41 and
   stays on the old release. The rejected image occupies the standby bank until
   "clear image standby".
   Each load and boot takes about 12 minutes. The unit carries no traffic during
   the boot. Do not remove power while the status light flashes red/green.

4. CONFIGURATION
   4.x uses a new configuration database. A unit that moves from 3.x to 4.x starts
   with factory defaults, transmit muted. Text files saved from 3.x can be pasted
   into 4.x, with these points:
     - Commands that are in the file are accepted if they are in the 4.x guide.
     - Commands that are not in the file take the 4.x default.

   4.1 Defaults that changed between 3.8 and 4.x

       Parameter              3.8 default         4.x default
       --------------------   -----------------   ---------------------------
       radio tx-power         fixed 15.0          auto
       radio atpc             off                 on target -50
       bridge l2cp-stp        forward             discard
       bridge mtu             1600                9600
       port traffic           p1                  p1
       web http               on                  off (https only)
       snmp                   v2c public ro       off

5. COMPATIBILITY
   Both ends of a link must run the same major release. A 3.x unit and a 4.x unit
   do not form a link (CFG-MISM).

6. CORRECTED IN THIS RELEASE
   PX-7702   SFP port P2 stops passing traffic after 9 to 14 days when the
             partner is set to speed nonegotiate.
   PX-7815   Unit on DC input restarts at the change of ACM state when the input is
             near the lower limit.
   PX-7840   ES counter counted twice in 15-minute history.
   PX-7861   VRRP and HSRP hello packets delayed up to 4 s at 100 % port load.

7. OPEN PROBLEMS
   PX-7733   "show radio status" shows the far-end level as 0 for up to 60 s after
             the link comes up. Wait for the second reading.
   PX-7902   With "align on", the web page shows modulation "QPSK (max)". Display
             only.
   PX-7915   After "commit confirmed", the event log shows UTC, not local time.

8. RETURN TO AN EARLIER RELEASE
   4.2.1 to 3.8.x: "boot standby", then factory reset. The 4.x configuration is
   not readable by 3.x.
================================================================================
```

## SS-2026-08\_site\_survey.docx

[Open the file](inputs/SS-2026-08_site_survey.docx) · Word document, 75 KB

#### Site survey: Dunmore and Carrow, 11 GHz radio

Surveyed May 26 (Dunmore) and May 27, 2026 (Carrow). Weather clear, wind 8 to 12 mph. Lengths by laser and wheel.

##### 1. Carrow elevator

Mast is on the northeast corner of the headhouse roof. Existing 2 ft dish for the 5.8 GHz radio is on the lower half. Top of the mast is clear for the new dish. Clear view to Dunmore, sighted with binoculars. Can see the tower obstruction paint. No trees within a mile and a half that come near the line.

(picture)

Outside route, red on the sketch. Measured point to point along the route.

| **Seg.** | **From - to**                     | **Length (ft)** | **Notes**                                                        |
|----------|-----------------------------------|-----------------|------------------------------------------------------------------|
| 1        | Mast to roof edge junction box    | 24              | Open run on roof, needs standoffs                                |
| 2        | Roof edge to grade, north face    | 181             | Empty 1 1/4 in. rigid conduit, pull string in place, blown clean |
| 3        | Grade to MCC room wall            | 107             | Covered surface tray along foundation                            |
|          | To MCC room                       | 312             |                                                                  |
| 4        | MCC room wall to scale house wall | 104             | Messenger wire, 16 ft clearance over the truck lane              |
| 5        | Scale house wall to cabinet       | 14              | Entry sleeve with spare space                                    |
|          | MCC room to scale house cabinet   | 118             |                                                                  |

Inside route, dashed on the sketch: mast to roof hatch to the box on the distributor floor, 31 ft. The box has been there since 2014. NEMA 12, 20 x 16 in. It holds the injector for the 5.8 radio, a 5-port switch and a media converter, 120 V from lighting panel LP-H circuit 9. From there two strands of 62.5 multimode go to the scale house. There is room in the box for another injector.

MCC room is clean, air conditioned, 120 V outlet free. There is a spare Cat 5e from MCC to the scale house cabinet, 122 ft, installed 2016. I put the tester on it: passes gigabit.

Scale house cabinet: 42 in. wall cabinet, 9U free. Switch CAR-ACC-01, LTE router CAR-RTR-LTE, 1500 VA UPS at 22 percent load, two free outlets. Temperature 74 F. Ground bar in the cabinet, 6 AWG to the building service ground at the meter, checked with clamp tester. Wall space for a coil about 3 ft square next to the cabinet.

Grounding on the roof: headhouse steel and the lightning protection ring (2/0 copper) at the mast base. Existing ground bar on the ring, 3 ft from the mast, with four unused two-hole positions, 3/8 in. studs on 1 in. centers. The 5.8 radio has no surge protection at either end.

| **Carrow reading**                    | **Value**                                                                      |
|---------------------------------------|--------------------------------------------------------------------------------|
| True bearing to Dunmore, from license | 146.9 deg                                                                      |
| Compass, sighting Dunmore tower       | 145 deg                                                                        |
| Declination used (July 2026)          | 1.8 deg East                                                                   |
| Existing 5.8 GHz radio, receive level | -58 dBm, channel noisy since a WISP put a sector on the Pell Grove water tower |

##### 2. Dunmore office tower

Self-supporting tower, 120 ft, behind the office. New dish goes on the northwest leg at 108 ft. Existing 5.8 dish at 96 ft on the same leg stays clear of it. Tower loading was covered by the tower maker in March (both dishes, no limit on time).

| **Seg.** | **From - to**                   | **Length (ft)** | **Notes**                       |
|----------|---------------------------------|-----------------|---------------------------------|
| 1        | Dish to tower base              | 108             | Cable ladder, northwest leg     |
| 2        | Tower base to building entry    | 22              | Ice bridge                      |
| 3        | Entry to rack 2 in network room | 9               | Entry panel with copper bus bar |
|          | Total                           | 139             |                                 |

Rack 2: switch DUN-CORE-01, 48 ports and both power supplies good. UPS and generator. 120 V outlet free for an injector. Bus bar at the entry panel bonds to the tower ring. Tower bus bar at 100 ft and at the base.

Office area, not a dust location. Compass to Carrow 325 deg.

##### 3. Access

Dunmore to Carrow by road is 11.4 miles, 18 minutes. Cell coverage on the Carrow roof is good. It is poor in the scale house except at the south window.

## Structural\_letter\_Carrow\_mast\_25-0419.pdf

[Open the file](inputs/Structural_letter_Carrow_mast_25-0419.pdf) · PDF, 3 KB

```
Loess Ridge Structural, P.C.  Project 25-0419
Page 1
LOESS RIDGE STRUCTURAL, P.C.
Consulting structural engineers – agricultural and industrial
Project 25-0419  |  May 19, 2026
Boyer Ridge Cooperative
Attn: Carol Esposito, Director of Network Services
1200 Elevator Road, Dunmore, Iowa
Re: Carrow elevator, headhouse antenna mast – replacement of microwave antenna
We have reviewed the existing antenna mast on the northeast corner of the Carrow headhouse roof (4-inch
standard pipe, 9 ft exposed, two-point connection to headhouse steel, installed 2014) for the antenna change
described in your email of May 4.
1. Conclusions
The mast and its connections are adequate for one parabolic antenna with radome up to 3 ft in diameter, with one
outdoor radio unit, at the top position (188 ft above grade). Design wind is per ASCE 7-16, Risk Category II,
Exposure C.
The mast is not adequate at design wind for the existing 2 ft antenna and the new 3 ft antenna together. The
controlling element is the lower wall connection. The existing antenna is at the lower position, 30 inches below the
new one.
2. Temporary condition
We have no objection to both antennas being on the mast during the changeover, subject to all of the following:
a. The period with both antennas on the mast does not exceed 72 consecutive hours. The period starts when the
second antenna is landed on the mast.
b. The National Weather Service forecast for the period shows no gust above 45 mph. If the forecast changes, one
of the two antennas is to be taken down before the wind arrives.
c. No ice, banner, hoist or personnel anchor is attached to the mast in this period.
This temporary allowance is an engineering judgement based on reduced wind during construction (ASCE 37). It
cannot be extended by the Owner. No other location on the headhouse was reviewed.
3. Connections
New antenna pipe clamps are to be installed to the antenna maker’s torque. Check the four existing 5/8-inch mast
anchor bolts for tightness (90 ft-lb) before loading the mast. No new holes in the mast pipe or in the headhouse ring
beam.
Engineer of record: seal and signature on original, P.E. Iowa
```

## TEL-STD-014\_Methods\_of\_Procedure.docx

[Open the file](inputs/TEL-STD-014_Methods_of_Procedure.docx) · Word document, 39 KB

#### TEL-STD-014 Methods of Procedure

##### 1. Purpose and scope

1.1 A method of procedure (MOP) is written for any planned work on the voice, data or radio network that can interrupt service at a location, or that puts contractors on a structure. It covers installation, software, configuration, cutover and turn-over to the location.

1.2 A MOP is an instruction, not a report. It is written so that a qualified technician who was not at the planning meetings can carry it out at night without calling the author.

##### 2. Content

2.1 Page 1 carries the MOP number, title, locations, dates, revision, author, the people with a role and how to reach them, and signature lines for the Director of Network Services and the location manager.

2.2 A page headed "Decisions and deviations" follows page 1. It lists each thing the Director is asked to decide or approve, each departure from this standard, and the reason, in one or two sentences each. Background analysis does not belong in the steps.

2.3 Prerequisites: each with an owner and a date. Work does not start with an open prerequisite.

2.4 A timeline for all days, with hold points.

2.5 Steps are numbered without repeats through the whole document. Each step is one action. Each step names who does it and where, gives the exact command, setting or part, and states the result to expect as a value. "Verify OK" is not a result.

2.6 Software and configuration: final values for each device, by device. No fill-in variables and no "similar for the other end".

2.7 Backout: written as steps, for each stage of the work from which a backout would be different.

2.8 Figures where a figure saves words.

##### 3. Change windows

3.1 Work that can interrupt service at an elevator, mill or agronomy location is done between 22:00 and 04:00, Sunday night through Thursday night.

3.2 No change window is opened at a location while a unit train is on the siding or being loaded.

3.3 The location is in full service by 04:00, on the new system or on the old one. The latest time to begin a backout is 04:00 less twice the backout time proven on the same system.

3.4 A go/no-go call is held 30 minutes before the window. The location manager or a delegate takes part.

##### 4. Acceptance of a new transmission path

4.1 A new radio, fiber or leased path carries test traffic only, for 24 consecutive hours, before production traffic is moved to it. Limits: not more than 10 errored seconds, no unavailable seconds, throughput of at least 200 Mbps in each direction, round-trip delay not above 5 ms.

4.2 For a radio path, the receive level is recorded at both ends against the calculated value before the 24 hours start.

4.3 After cutover, voice, scale ticketing, location PCs, cameras and the backup path are tested from the location.

##### 5. Retaining the old path

5.1 The replaced path stays installed, powered and ready for return to service for 7 days after cutover.

##### 6. Location instructions

6.1 When the work changes what location staff see or do, a location card is issued. One side of one letter page, large enough to read on a wall, plain words, no part numbers unless the reader must find the part. It says what normal looks like, what to do when it is not, what not to touch, and who to call.

##### 7. Test and turn-up record

7.1 A workbook goes with the MOP. It has one line for each reading or test the MOP calls for, with the step number, the target, the limits, a space for the reading, and a result that is calculated from the reading. The completed workbook is the as-built record.

##### 8. Deviations

8.1 The Director may approve a deviation from sections 2 to 7. Limits set by a license, an engineer of record, EHS or a code are not open to deviation under this standard.

##### Revision history

| **Rev** | **Date**   | **Change**                                         |
|---------|------------|----------------------------------------------------|
| 4       | 2021-02-08 | Added unit train rule (3.2)                        |
| 5       | 2023-10-30 | Backout time rule (3.3) after Schaller Road outage |
| 6       | 2026-01-12 | Location card and workbook made mandatory          |

## Telvera\_PD-24-3306\_path\_design.pdf

[Open the file](inputs/Telvera_PD-24-3306_path_design.pdf) · PDF, 80 KB

```
Telvera Wireless  PD-24-3306 Rev A
Page 1
TELVERA WIRELESS
Path Design Report
Customer: Boyer Ridge Cooperative  |  Link: Dunmore office tower to Carrow elevator  |  Report PD-24-3306, Rev
A, 4 October 2024
Prepared by Vincent Yazzie, Applications Engineering
Link data
Parameter
Dunmore
Carrow
Radio
PX-11, 40 MHz channel
PX-11, 40 MHz channel
Transmit frequency
10815 MHz
11305 MHz
Polarization
V
V
Antenna
HP4-11, 4 ft, 40.7 dBi
HP3-11, 3 ft, 38.3 dBi
Antenna centerline
108 ft AGL
188 ft AGL
Transmit power at 256QAM
21.0 dBm
21.0 dBm
EIRP
61.7 dBm
59.3 dBm
Feeder loss
0 dB (direct mount)
0 dB (direct mount)
Path result
Value
Path length
14.30 km / 8.89 mi
Free-space loss at 11.06 GHz
136.4 dB
Atmospheric absorption
0.2 dB
Receive level, 256QAM, clear air
-36.6 dBm (both directions)
Receiver threshold, 256QAM, 1E-6
-67.5 dBm
Flat fade margin, 256QAM
30.9 dB
Rain region
Crane D2 / ITU-R K
Annual two-way availability, 256QAM
99.993 %
Annual two-way availability, QPSK
99.999 %
Notes
1. Path profile from 10 m terrain data. Clearance is 0.6 F1 plus 40 ft clutter at k = 4/3. Field check of tree lines by the
customer.
2. Frequencies are as proposed in PCN-24-117905 and depend on completion of coordination.
3. Absorption and free-space loss do not change with antenna size.
```

## Telvera\_PX-11\_install\_guide\_extract.pdf

[Open the file](inputs/Telvera_PX-11_install_guide_extract.pdf) · PDF, 13 KB

```
--- page 1 of 4 ---
Telvera Wireless 450-11028-04  |  PX-11 Installation and Configuration Guide, extract
Page 1
TELVERA WIRELESS
PX-11 All-Outdoor Microwave Radio
Installation and Configuration Guide – extract for field staff (Chapters 2 to 8)
Document 450-11028-04, software 3.8 and 4.x, January 2026
2. Product description
The PX-11 is a full-outdoor, full-duplex point-to-point radio for 10.7 to 11.7 GHz. Radio, modem and Ethernet switch
are in one outdoor unit (ODU) that mounts directly on the back of an HP-series antenna. There is no indoor unit. A
link needs one ODU that transmits in the low half of the band and one that transmits in the high half. The duplexer is
fixed at the factory and cannot be changed in the field.
Model
Transmits (MHz)
Receives (MHz)
Label color
PX11-L
10700 - 11185
11215 - 11700
Blue
PX11-H
11215 - 11700
10700 - 11185
Orange
2.1 Radio data, 40 MHz channel
Modulation
Ethernet capacity (Mbps)
Receiver threshold 1E-6 (dBm)
Rated transmit power (dBm)
QPSK
56
-87.5
25.0
16QAM
118
-80.5
24.0
64QAM
196
-74.0
23.0
256QAM
278
-67.5
21.0
1024QAM
342
-61.0
19.0
Transmit power is adjustable from 0.0 dBm to the rated value in steps of 0.5 dB. Transmit power accuracy ±1.0 dB.
Receive level indication accuracy ±2.0 dB. Receive level for normal operation: -20 dBm maximum. Receive level
without damage: 0 dBm maximum.
2.2 Electrical and environmental data
Item
Value
Power consumption, typical
42 W
Power consumption, maximum (cold start, de-icing heater on)
65 W
DC input range at the ODU terminals
40.5 to 57.6 V DC, floating input, reverse-polarity protected
PoE input (port P1)
IEEE 802.3bt Type 4, four-pair
Operating temperature
-40 to +55 C
Weight, ODU
4.9 kg (10.8 lb)
Ingress protection
IP67 with all glands and caps fitted
Equipment location rating
ODU and accessories: ordinary (non-hazardous) locations
2.3 Ports
Port
Use
P1
RJ-45, 100/1000BASE-T. PoE input. Traffic and management.
P2
SFP cage, 1000BASE-X. Traffic and management. No power.
DC
Two-pole terminal block, 12 to 20 AWG. May be used instead of PoE.
RSSI
BNC under cap, DC voltage for antenna alignment
3. Planning the installation

--- page 2 of 4 ---
Telvera Wireless 450-11028-04  |  PX-11 Installation and Configuration Guide, extract
Page 2
3.1 Power and data options
Option
Cable
Limit
Parts
A. PoE
Shielded outdoor Cat 6A to P1
100 m (328 ft)
INJ-90 injector, surge protector
at each end (SPD-E)
B. DC and fiber
HYB-18 hybrid cable: 2 x 18 AWG copper, 2
fibers OS2 single-mode. DC to terminal
block, fiber to P2
500 m fiber; DC limited by
voltage at the ODU
terminals
PS-120 supply, SFP-LX at each
end, surge protector at each end
(SPD-D)
C. PoE power, fiber
data
Both cables
As A and B
Not recommended for new
installations
HYB-18 is supplied in factory-terminated lengths of 250 ft and 500 ft: LC duplex connectors and stripped DC tails at
both ends, pulling grip at one end. The cable cannot be shortened in the field without fusion splicing equipment.
Store surplus cable in a figure-eight coil indoors, 12 in. minimum loop. Minimum bend radius 6 in. under load.
Maximum pulling tension 180 lb.
The INJ-90 and PS-120 are for indoor use in ordinary locations. The INJ-90 passes data through. The PS-120
output is isolated and adjustable from 47.0 to 56.0 V DC by front potentiometer, with test jacks. Factory setting is
48.0 V. Output rating 120 W. Regulation is better than 1 percent from no load to full load.
3.2 Site grounding
Connect the ODU ground stud to the site grounding system with 6 AWG or larger copper. Connect each surge
protector to the same grounding system at the point where it is installed. Use listed connectors. Follow the National
Electrical Code and local practice.
4. Mechanical installation
4.1 Antenna
The HP3-11 is a 3 ft shrouded antenna with radome, gain 38.3 dBi at mid-band, half-power beamwidth 2.1 degrees,
weight 41 lb. It fits pipe from 2 3/8 to 4 1/2 in. outside diameter.
1. Assemble the mount to the reflector on the ground. Fit the feed for the required polarization. The arrow on the
hub points up for vertical polarization and to the side for horizontal.
2. Hoist with two slings and a tag line. Land the mount on the pipe and tighten the pipe clamps hand-tight plus half a
turn.
3. Set azimuth roughly by compass and elevation by inclinometer. Elevation adjustment range is -15 to +15
degrees. One turn of the fine-adjustment rod moves the antenna about 0.3 degree in azimuth and 0.35 degree in
elevation.
4. After alignment, torque pipe-clamp nuts to 35 ft-lb and azimuth and elevation lock bolts to 25 ft-lb. Fit the side
strut.
4.2 ODU
1. Check that the O-ring is in the flange groove and lightly greased. Remove the protective film from the flange.
2. Turn the ODU so that the arrow on its flange matches the arrow on the antenna hub.
3. Seat the ODU and close the four latches evenly. The ODU mounts without additional loss. Antenna gains in our
documents are given at the ODU flange.
4. Connect ground first, then data, then power. Fit glands and caps to every port, used or not.
4.3 Torque values
Fastener
Torque
Antenna pipe clamp, M12
35 ft-lb

--- page 3 of 4 ---
Telvera Wireless 450-11028-04  |  PX-11 Installation and Configuration Guide, extract
Page 3
Fastener
Torque
Azimuth and elevation lock, M10
25 ft-lb
ODU ground stud, M6
5 ft-lb
DC terminal screws
7 in-lb
Cable gland, body / cap
4 ft-lb / 3 ft-lb
5. First power-up and configuration
A new ODU, or one that has been reset, starts with transmit muted. Default management address 192.168.10.1/24,
untagged, on P1 and P2. Default login is on the rating plate and must be changed at first login. Configuration is by
SSH or by the web page. Changes take effect on commit. A change that is not followed by save is lost at restart.
With commit confirmed 10 the previous configuration returns after 10 minutes unless commit is entered again.
5.1 Command summary
Command
Meaning
set system name NAME
Up to 16 characters
set mgmt ip A.B.C.D/LEN gateway A.B.C.D
Management address
set mgmt vlan N | untagged
Management VLAN on the traffic port
set port traffic p1 | p2
Port that carries traffic and management. The other port is then local
management only
set radio bandwidth 20 | 40 | 80
Channel bandwidth, MHz
set radio tx-frequency MHZ
Receive frequency follows at 490 MHz spacing: above for PX11-L, below for
PX11-H
set radio acm min MOD max MOD
Adaptive modulation range
set radio tx-power auto | fixed DBM
auto: rated power for the modulation in use. fixed: the same power at every
modulation, limited by the rated value
set radio atpc on target DBM | off
Automatic transmit power control. Adjusts the far transmitter to hold the local
receive level at the target. Default target -50 dBm
set radio mute on | off
Transmitter mute
set bridge l2cp-stp discard | forward
Handling of spanning tree frames (01-80-C2-00-00-00 and PVST+)
set bridge mtu N
Up to 9600
set ntp server A.B.C.D
Time source
align on | off
Alignment mode. Holds QPSK. Ends after 120 minutes or on align off.
Transmit power follows the tx-power setting
test ber start DURATION
Internal test pattern over the radio path. Interrupts traffic
commit | commit confirmed MIN | save
See above
show radio status
Local and far-end receive level, modulation, transmit power, errored seconds
show radio history 24h
15-minute records of minimum and maximum level, ES, SES, unavailable
seconds
show version | show alarms | show port
Status
5.2 Parameters that must agree at both ends
Software major version, bandwidth, ACM range, ATPC on or off, encryption on or off. Frequencies must be a pair.
6. Bench check
The link can be checked indoors before it goes up. Remove the ODUs from their antennas, fit the WR-90 to SMA
adaptors and connect the two units through fixed attenuators with the SMA cable. Keep the receive level inside the
limits in section 2.1. Run the link for at least one hour and look at show radio status and show alarms at both

--- page 4 of 4 ---
Telvera Wireless 450-11028-04  |  PX-11 Installation and Configuration Guide, extract
Page 4
ends.
7. Antenna alignment
1. Both antennas are to be roughly on azimuth, with both ODUs powered, configured and unmuted. Enter align
on at both ends.
2. Connect a digital voltmeter to the RSSI connector. The voltage rises with receive level (table below).
3. Move the antenna slowly in azimuth to find the peak. Repeat in elevation. Lock lightly.
4. Repeat at the other end while the first end is not moved. Work alternately until no improvement is found.
5. Tighten to the torque in section 4.3 and watch that the voltage does not drop.
6. Enter align off at both ends and fit the RSSI cap.
Receive level (dBm)
-20
-30
-40
-50
-60
-70
-80
-90
RSSI voltage (V DC)
2.00
1.75
1.50
1.25
1.00
0.75
0.50
0.25
The voltage is linear between the points shown.
8. Putting into service
Compare the receive level with the path design. Clear the counters with clear counters. Record the values in
the site log. Status light on the ODU: green steady – link up; green flashing – alignment mode; amber – link up with
alarm or reduced modulation; red – no link; off – no power.
8.1 Alarms
Alarm
Meaning
Action
RX-LOW
Level below -65 dBm
Check alignment, obstruction, far-end power
RX-HIGH
Level above -20 dBm
Reduce far-end power
VIN-LOW
Supply at terminals below 42 V
Check supply and cable. Unit restarts below 40.5 V
CFG-MISM
Ends do not agree
See section 5.2
ACM-DOWN
Modulation below the maximum
Normal in heavy rain. Check level if it stays
SFP-LOS
No light on P2
Check fiber, polarity of the pair, far switch port
```

## running\_configs\_2026-07-01.txt

[Open the file](inputs/running_configs_2026-07-01.txt) · text, 11 KB

```
################################################################################
# Capture: network services jump host, A. Okafor, 2026-07-01 15:12-15:31 CDT
# Devices: DUN-CORE-01, CAR-ACC-01, CAR-RTR-LTE   (secrets removed)
################################################################################

DUN-CORE-01#show running-config
Building configuration...
!
version 17.9
service timestamps log datetime msec localtime show-timezone
hostname DUN-CORE-01
!
clock timezone CST -6 0
clock summer-time CDT recurring
ip routing
fhrp version vrrp v3
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
vlan 10
 name OFFICE-DATA
vlan 12
 name OFFICE-VOICE
vlan 14
 name FEEDMILL-CTRL
vlan 110
 name CAR-DATA
vlan 120
 name CAR-VOICE
vlan 130
 name CAR-SCALE
vlan 150
 name WEX-DATA
vlan 152
 name WEX-VOICE
vlan 199
 name PX11-MGMT
!
interface GigabitEthernet1/0/1
 description SRV call-gw-a
 switchport access vlan 12
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description SRV scale-ticket-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description FW-A inside
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description Feed mill fiber - MILL-ACC-01
 switchport trunk allowed vlan 10,12,14
 switchport mode trunk
!
interface GigabitEthernet1/0/19
 description WEXCOMBE fiber (carrier EPL)
 switchport trunk allowed vlan 150,152
 switchport mode trunk
!
interface GigabitEthernet1/0/21
 description CARROW 5.8G RADIO (old, TVR-58 unit A)
 switchport trunk allowed vlan 110,120,130
 switchport mode trunk
 spanning-tree portfast trunk
 spanning-tree bpdufilter enable
!
interface GigabitEthernet1/0/22
 description CARROW 11G RADIO PX-11 (prestaged AOk 6/18)
 switchport trunk allowed vlan 110,120,130
 switchport mode trunk
 spanning-tree portfast trunk
 spanning-tree bpdufilter enable
!
interface GigabitEthernet1/0/23
 description spare
 shutdown
!
interface Vlan10
 ip address 10.1.10.2 255.255.255.0
!
interface Vlan12
 ip address 10.1.20.1 255.255.255.0
!
interface Vlan110
 description CARROW data
 ip address 10.41.10.2 255.255.255.0
 ip helper-address 10.1.10.20
 vrrp 110 address-family ipv4
  priority 110
  address 10.41.10.1 primary
  exit-vrrp
!
interface Vlan120
 description CARROW voice
 ip address 10.41.20.2 255.255.255.0
 ip helper-address 10.1.10.20
 vrrp 120 address-family ipv4
  priority 110
  address 10.41.20.1 primary
  exit-vrrp
!
interface Vlan130
 description CARROW scale and loadout
 ip address 10.41.30.2 255.255.255.0
 vrrp 130 address-family ipv4
  priority 110
  address 10.41.30.1 primary
  exit-vrrp
!
interface Vlan199
 description PX-11 radio management
 ip address 10.41.99.1 255.255.255.240
!
ip route 0.0.0.0 0.0.0.0 10.1.10.1
ip route 10.99.0.0 255.255.0.0 10.1.10.1
!
ntp server 10.1.10.20
end

DUN-CORE-01#show interfaces status | include Gi1/0/(17|19|21|22|23)
Gi1/0/17  Feed mill fiber -  connected    trunk      a-full a-1000 1000BaseLX SFP
Gi1/0/19  WEXCOMBE fiber (ca connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/21  CARROW 5.8G RADIO  connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/22  CARROW 11G RADIO P notconnect   trunk        auto   auto 10/100/1000BaseTX
Gi1/0/23  spare              disabled     1            auto   auto 10/100/1000BaseTX

DUN-CORE-01#show spanning-tree vlan 120

VLAN0120
  Spanning tree enabled protocol rstp
  Root ID    Priority    4216
             Address     7c21.0d4e.9a00
             This bridge is the root
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/21            Desg FWD 4         128.21   P2p Edge

DUN-CORE-01#show vrrp brief
Vl110   110 IPv4 110   3570  Y  MASTER  10.41.10.2(local)  10.41.10.1
Vl120   120 IPv4 110   3570  Y  MASTER  10.41.20.2(local)  10.41.20.1
Vl130   130 IPv4 110   3570  Y  MASTER  10.41.30.2(local)  10.41.30.1

================================================================================

CAR-ACC-01#show running-config
Building configuration...
!
version 17.9
hostname CAR-ACC-01
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
vlan 110
 name CAR-DATA
vlan 120
 name CAR-VOICE
vlan 130
 name CAR-SCALE
!
interface GigabitEthernet1/0/1
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description Agronomy dispatch PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description Agronomy dispatch PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description PC+phone
 switchport access vlan 110
 switchport mode access
 switchport voice vlan 120
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description CAM gate
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description CAM probe
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description CAM rail loadout
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description Truck scale indicator + ticket printer sw
 switchport access vlan 130
 switchport mode access
!
interface GigabitEthernet1/0/21
 description Rail bulk weigher HMI
 switchport access vlan 130
 switchport mode access
!
interface GigabitEthernet1/0/22
 description CAR-RTR-LTE Gi0/0/0
 switchport trunk allowed vlan 110,120,130
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/23
 description TO DUNMORE 5.8G RADIO (old) via media converter
 switchport trunk allowed vlan 110,120,130
 switchport mode trunk
 spanning-tree portfast trunk
 spanning-tree bpdufilter enable
!
interface GigabitEthernet1/0/24
 description TO DUNMORE 11G RADIO PX-11 (prestaged AOk 6/18)
 switchport trunk allowed vlan 110,120,130
 switchport mode trunk
 spanning-tree portfast trunk
 spanning-tree bpdufilter enable
!
interface GigabitEthernet1/1/1
!
interface GigabitEthernet1/1/2
!
interface GigabitEthernet1/1/3
!
interface GigabitEthernet1/1/4
!
interface Vlan110
 ip address 10.41.10.5 255.255.255.0
!
ip default-gateway 10.41.10.1
end

CAR-ACC-01#show version | include Model|uptime
CAR-ACC-01 uptime is 41 weeks, 2 days, 6 hours
Model Number                       : C9200L-24P-4G

CAR-ACC-01#show spanning-tree root
                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0110         32878 3c13.cc70.1b80         0    2   20  15
VLAN0120         32888 3c13.cc70.1b80         0    2   20  15
VLAN0130         32898 3c13.cc70.1b80         0    2   20  15

CAR-ACC-01#show power inline | include Available|370|Gi1/0/24
Available:370.0(w)  Used:131.5(w)  Remaining:238.5(w)

================================================================================

CAR-RTR-LTE#show running-config
Building configuration...
!
version 17.9
hostname CAR-RTR-LTE
!
fhrp version vrrp v3
!
interface GigabitEthernet0/0/0
 description CAR-ACC-01 Gi1/0/22
 no ip address
!
interface GigabitEthernet0/0/0.110
 encapsulation dot1Q 110
 ip address 10.41.10.3 255.255.255.0
 vrrp 110 address-family ipv4
  priority 90
  address 10.41.10.1 primary
  exit-vrrp
!
interface GigabitEthernet0/0/0.120
 encapsulation dot1Q 120
 ip address 10.41.20.3 255.255.255.0
 ip nat inside
 vrrp 120 address-family ipv4
  priority 90
  address 10.41.20.1 primary
  exit-vrrp
!
interface GigabitEthernet0/0/0.130
 encapsulation dot1Q 130
 ip address 10.41.30.3 255.255.255.0
 ip nat inside
 vrrp 130 address-family ipv4
  priority 90
  address 10.41.30.1 primary
  exit-vrrp
!
interface Cellular0/1/0
 description carrier private APN
 ip address negotiated
 ip access-group NO-INBOUND in
!
interface Tunnel100
 description IPsec to Dunmore FW-A
 ip address 10.99.8.2 255.255.255.252
 ip nat outside
 ip mtu 1390
 ip tcp adjust-mss 1350
 ip access-group LTE-ALLOW out
 tunnel source Cellular0/1/0
 tunnel mode ipsec ipv4
 tunnel destination 203.0.113.18
 tunnel protection ipsec profile BRC-LTE
!
! NAT so replies from Dunmore come back by the tunnel. Core still has the
! 10.41.x SVIs up when the radio is down.  AOk 2023-11
ip nat inside source list NAT-LTE interface Tunnel100 overload
!
ip route 0.0.0.0 0.0.0.0 Tunnel100
ip route 203.0.113.18 255.255.255.255 Cellular0/1/0
!
ip access-list standard NAT-LTE
 10 permit 10.41.20.0 0.0.0.255
 20 permit 10.41.30.0 0.0.0.255
!
ip access-list extended LTE-ALLOW
 20 permit ip host 10.99.8.2 10.1.10.0 0.0.0.255
 30 permit ip host 10.99.8.2 10.1.20.0 0.0.0.255
 90 deny ip any any log
!
end

CAR-RTR-LTE#show vrrp brief
Gi0/0/0.110  110 IPv4  90   3648  Y  BACKUP  10.41.10.2  10.41.10.1
Gi0/0/0.120  120 IPv4  90   3648  Y  BACKUP  10.41.20.2  10.41.20.1
Gi0/0/0.130  130 IPv4  90   3648  Y  BACKUP  10.41.30.2  10.41.30.1

CAR-RTR-LTE#show cellular 0/1/0 radio | include RSRP|RSRQ|SNR
LTE RSRP = -97 dBm
LTE RSRQ = -10 dB
LTE SNR = 9.4 dB

CAR-RTR-LTE#show interface Tunnel100 | include line|rate
Tunnel100 is up, line protocol is up
  5 minute input rate 0 bits/sec, 0 packets/sec
  5 minute output rate 0 bits/sec, 0 packets/sec
```
