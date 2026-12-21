# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_Annex\_what\_does\_everyone\_need.eml

[Open the file](inputs/FW_Annex_what_does_everyone_need.eml) · email, 6 KB

```
From: Denise Black <dblack@deltaridgetox.com>
To: Adaeze Gomez <agomez@deltaridgetox.com>
Date: Fri, 14 Aug 2026 16:42:10 -0500
Subject: FW: Annex - what does everyone need?

Adaeze, the whole thread in one place, oldest first. Nothing cut.

Denise

------------------------------------------------------------
From: Denise Black
Sent: Tuesday, August 4, 2026 8:15 AM
To: Arthur Wheeler; Silvia Phillips; Vernon Rice; Janet Abebe; Julia Stewart
Cc: Adaeze Gomez

Morning all. Adaeze is going to work out how the Annex and Main become one site as far as doors, cameras and alarms go. Please tell her what you need from it, and what you would like if there is money. Short is fine.

------------------------------------------------------------
From: Silvia Phillips
Sent: Wednesday, August 5, 2026 10:02 AM

For custody I need the following.

1. From the day the first specimen comes into the Annex, every way in from outside, Accessioning and the vault are on card, in the same log as Main, with the card people carry in Main. Not a second card. If a door does not open from outside at all I do not need a reader on it, but I need to know if it opens.

2. The vault takes two people to enter. I need a record of who went in and who came out, each time. I would like the door to stay locked on the inside until they card out. Then nobody can leave without a record.

3. The doors marked as specimen areas, both buildings, go to encrypted cards. The assessors told us in the spring that the old proximity cards can be copied at a key kiosk, and they want the wiring from reader to controller protected too. They will look at this on October 19. The other doors can wait.

4. Video of specimen areas kept as long as our longest live contract asks. The rest, 30 days is plenty. When a specimen-area door opens I want to get from the record to the clip without hunting.

5. When the fire alarm goes and we all stand in the parking lot, the vault must not be standing open. It opened at Mr. Novak's test in July and I did not enjoy that.

6. I have walked the rooms and need two more views: the south bench in Accessioning and the second aisle in the vault. Adaeze has them on her list.

Janet has my list of who may enter the vault. It is six people and will stay six.

------------------------------------------------------------
From: Julia Stewart
Sent: Wednesday, August 5, 2026 1:37 PM

The five freezers arrive the week of September 14 and I fill them from October 5. Please make sure someone is called if one warms up at night. The ones in Main are already on the alarm. At the moment I let myself into the Annex with one of the old cards that were in the drawer.

------------------------------------------------------------
From: Vernon Rice
Sent: Thursday, August 6, 2026 4:20 PM

Scan of both networks attached to Adaeze's folder.

There are four free fiber strands between the buildings, and I can give security its own network across them. Corvane and Halden both run in our server room and can serve the Annex from here.

Annex cameras: I would keep them. They are four years old, the picture is good and they speak ONVIF, so Halden will take them. LookNorth is a house label. Somebody asked me about the federal rule on Chinese cameras, so I checked with Janet. The rule is about what you buy with grant money. We are not buying these, they came with the building, and nothing in the Annex is charged to the grant. The VA work is done in Main in any case. I would put them on the closed network with no internet and be done. Money saved for other things.

I have not had time to update Halden or Corvane since 2023. Servers are fine, both on Server 2019.

------------------------------------------------------------
From: Arthur Wheeler
Sent: Friday, August 7, 2026 7:48 AM

I would like us to be on the newest version of everything while the walls are open, and to see the same readers on every door in both buildings. A visitor kiosk in the Main lobby would make a good impression on the assessors. And a licence plate camera at the lot, after the catalytic converter business in March. I know it will not all fit. Adaeze, tell me straight.

------------------------------------------------------------
From: Janet Abebe
Sent: Monday, August 10, 2026 11:30 AM

Roster, the vault list and the contract register are in the folder. The roster has a second page for people from outside who are approved to hold a card.

The Keystep account is still in MedArk's name and paid through Wednesday, September 30. Their office manager gave me the administrator login at closing and has been very nice about it. They have asked us not to renew in their name.

VA's contract specialist wrote to say the option letter will come in mid-October and reminded us to keep our representations current in SAM.

------------------------------------------------------------
From: Christopher Vasquez, St. Francis Systems
Sent: Wednesday, August 12, 2026 5:55 PM

Proposal and data sheets are in your folder. A few things from the site walk.

Fire release: once the Annex is on Corvane you do not need separate wiring. The fire relay stays on the input it is on now and Corvane unlocks the group. Cleaner, and it is all on one screen.

If the new controllers come late, I have a stopgap for the vault. There are three open ports on the second CV-8 in your server room. I can run the two vault readers back on the old copper in the conduit. With the run inside the building it is about 430 feet, under the 500 the sheet allows, and it costs you a few hours.

We swap doors between ports in an enclosure as part of commissioning, so do not worry about which door is on which board today.

I need your list by August 26 to hold the crew.
```

## St\_Francis\_Systems\_proposal\_SF-2608-31.pdf

[Open the file](inputs/St_Francis_Systems_proposal_SF-2608-31.pdf) · PDF, 14 KB

```
--- page 1 of 4 ---
St. Francis Systems Integration  |  Proposal SF-2608-31
Page 1
St. Francis Systems Integration
Door, camera and alarm systems  |  Jonesboro, Arkansas
Proposal SF-2608-31    12 August 2026    Good for 45 days
For: Delta Ridge Toxicology Laboratory, Attn. Adaeze Gomez
Adaeze, thank you for the two days on site. Below are two complete ways to join the buildings, then our unit prices
so you can build your own mix. We are glad to install whatever list you settle on at these prices.
Option 1. One platform
Main moves to Corvane 8.1, the newest release, and the Annex comes onto it. We take out the five Keystep boards
and put in two CV-8 controllers, change the old CV-4L in Main for a CV-4, and put encrypted readers on every Main
door plus one inside the vault. The Annex cameras, recorder and door station are good units and stay in place;
Halden picks them up over ONVIF. The Main alarm panel is extended to the Annex over your fiber. The kiosk and
licence plate reader Mr. Wheeler asked about are included.
Code
Item
Qty
Material $
Hours
Extended $
A-02
Upgrade Corvane 7.2 to 8.1, licence conversion included
1
6,900
20
9,000
A-03
Corvane door licence
3
375
0
375
A-06
CV-8 eight-door controller, installed and commissioned
2
7,920
28
10,860
A-05
CV-4 four-door controller, installed and commissioned
1
2,480
10
3,530
A-08
CR-60 encrypted reader on existing or short new cable
18
5,850
45
10,575
A-10
Dual-technology cards (125 kHz + encrypted smart), pack of 25
4
920
0
920
A-11
Reader configuration kit: your own site key, OSDP enabled, all smart
readers
1
140
4
560
D-01
Door release push-button with timer, at door
3
264
6
894
V-04
New camera cable run
2
370
6
1,000
V-01
Norrland N3-D4 dome on existing cable
2
1,130
4
1,550
V-06
Halden device licence
10
1,750
0
1,750
V-08
Upgrade Halden 2023 R3 to 2025 R2
1
2,400
12
3,660
V-09
Corvane/Halden plug-in, licence and setup
1
1,950
8
2,790
V-11
External 12-bay storage shelf, 96 TB raw
1
8,400
8
9,240
I-04
B-IPX network expander, extends a B128 to another building
1
690
6
1,320
I-05
Reconnect an existing alarm device, change end-of-line resistor, test
12
48
6
678
I-06
Corvane driver for Brightline panels, licence and setup
1
1,250
8
2,090
I-07
Firmware update, B128
1
0
2
210
G-01
Visitor check-in kiosk for lobby
1
2,800
10
3,850
V-13
Licence plate camera and reader software
1
3,650
12
4,910
G-02
Project management, commissioning, training and record documents
2
0
48
5,040
Total
74,802
Option 2. Bridge
Both door systems stay. A cloud connector copies cardholders from Corvane to Keystep. Cameras join Halden over
ONVIF as in Option 1. Lowest first cost. Adds $3,180 a year for the connector and $1,900 a year for a Keystep
account in your own name.

--- page 2 of 4 ---
St. Francis Systems Integration  |  Proposal SF-2608-31
Page 2
Code
Item
Qty
Material $
Hours
Extended $
A-01
Upgrade Corvane 7.2 to any current 7.x release (licence covered by
your support agreement)
1
0
12
1,260
A-12
Keystep-to-Corvane cloud connector (plus $3,180 a year
subscription)
1
1,800
10
2,850
A-10
Dual-technology cards (125 kHz + encrypted smart), pack of 25
2
460
0
460
V-04
New camera cable run
2
370
6
1,000
V-01
Norrland N3-D4 dome on existing cable
2
1,130
4
1,550
V-06
Halden device licence
10
1,750
0
1,750
V-07
Upgrade Halden 2023 R3 to 2024 R2 (covered by your support
agreement)
1
0
8
840
V-09
Corvane/Halden plug-in, licence and setup
1
1,950
8
2,790
V-10
Recorder disk kit: four 8 TB drives in the four empty bays, array
expanded in place
1
2,900
4
3,320
I-04
B-IPX network expander, extends a B128 to another building
1
690
6
1,320
I-05
Reconnect an existing alarm device, change end-of-line resistor, test
12
48
6
678
I-06
Corvane driver for Brightline panels, licence and setup
1
1,250
8
2,090
I-07
Firmware update, B128
1
0
2
210
G-02
Project management, commissioning, training and record documents
1
0
24
2,520
Total
22,638

--- page 3 of 4 ---
St. Francis Systems Integration  |  Proposal SF-2608-31
Page 3
Unit prices
Labor is $105 an hour and covers installation, programming and testing. Price of an item = material + hours x $105.
A dash in the last column means nothing to order. Weeks run from the day after your Board decides.
Code
Item
Unit
Material $
Hours
Weeks from
order
A-01
Upgrade Corvane 7.2 to any current 7.x release (licence covered
by your support agreement)
lot
0
12
1
A-02
Upgrade Corvane 7.2 to 8.1, licence conversion included
lot
6,900
20
2
A-03
Corvane door licence
door
125
0
1
A-04
Load Corvane firmware on an existing MR-52-O board, configure
and commission
board
0
3
-
A-05
CV-4 four-door controller, installed and commissioned
each
2,480
10
9
A-06
CV-8 eight-door controller, installed and commissioned
each
3,960
14
9
A-07
MR-52-O board, new
each
1,190
5
14
A-08
CR-60 encrypted reader on existing or short new cable
each
325
2.5
3
A-09
Move an existing door to another controller in the same room
door
0
2
-
A-10
Dual-technology cards (125 kHz + encrypted smart), pack of 25
pack
230
0
3
A-11
Reader configuration kit: your own site key, OSDP enabled, all
smart readers
lot
140
4
2
A-12
Keystep-to-Corvane cloud connector (plus $3,180 a year
subscription)
lot
1,800
10
2
D-01
Door release push-button with timer, at door
each
88
2
1
D-02
Wire fire alarm relay to lock power supply; joint test with fire alarm
contractor
lot
240
4
1
D-03
Change strike action, reset and test door
door
0
1
-
D-04
Remove magnetic lock and reader, patch frame
door
0
2
-
D-05
Rekey lock cylinder
each
38
0.5
1
D-06
Local sounder at door
each
65
1
1
V-01
Norrland N3-D4 dome on existing cable
each
565
2
4
V-02
Norrland N3-B4 bullet on existing cable
each
645
2
4
V-03
Norrland N3-M4 multi-lens on existing cable
each
1,480
3
4
V-04
New camera cable run
each
185
3
1
V-05
Install a camera you already own on existing cable
each
0
2
-
V-06
Halden device licence
each
175
0
1
V-07
Upgrade Halden 2023 R3 to 2024 R2 (covered by your support
agreement)
lot
0
8
1
V-08
Upgrade Halden 2023 R3 to 2025 R2
lot
2,400
12
1
V-09
Corvane/Halden plug-in, licence and setup
lot
1,950
8
1
V-10
Recorder disk kit: four 8 TB drives in the four empty bays, array
expanded in place
lot
2,900
4
2
V-11
External 12-bay storage shelf, 96 TB raw
each
8,400
8
5
V-12
Norrland N-DS2 video door station
each
1,390
4
3
V-13
Licence plate camera and reader software
lot
3,650
12
5
N-01
NL-24P-370 network switch, 24 ports, 370 W PoE
each
1,480
3
2
I-01
Brightline B32 panel with keypad
each
1,240
14
2

--- page 4 of 4 ---
St. Francis Systems Integration  |  Proposal SF-2608-31
Page 4
Code
Item
Unit
Material $
Hours
Weeks from
order
I-02
Dual-path (internet and cellular) communicator for B32
each
410
2
2
I-03
B-EX8 eight-point expander
each
145
2
2
I-04
B-IPX network expander, extends a B128 to another building
each
690
6
2
I-05
Reconnect an existing alarm device, change end-of-line resistor,
test
device
4
0.5
-
I-06
Corvane driver for Brightline panels, licence and setup
lot
1,250
8
1
I-07
Firmware update, B128
lot
0
2
-
I-08
Freezer alarm contact wired to panel
freezer
40
1.5
1
G-01
Visitor check-in kiosk for lobby
each
2,800
10
4
G-02
Project management, commissioning, training and record
documents
lot
0
24
-
Notes
1. Controllers are slow this year. CV-4 and CV-8 are nine weeks from the factory and the new MR-52-O boards
fourteen. We have none on the shelf and have already asked other dealers.
2. Camera replacements other than those listed under an option are not included. Fire alarm work other than D-02
is by your fire alarm contractor. No ceiling work above 12 ft.
3. We can put two technicians on the job from 27 August and keep them there through October.
4. Terms: 40 percent with order, balance on completion. Twelve months on parts and labor.
Christopher Vasquez, Systems Engineer
```

## annex\_fire\_alarm\_inspection\_2026-07-14.pdf

[Open the file](inputs/annex_fire_alarm_inspection_2026-07-14.pdf) · PDF, 4 KB

```
Crowley Fire & Alarm Service  |  Report 26-1193
Page 1
Crowley Fire & Alarm Service
Fire alarm inspection and test report  |  Report 26-1193  |  Jonesboro, AR
Item
Entry
Premises
3112 Distributor Drive (Annex). One story, 6,400 sq ft, offices and storage, fully sprinklered
Owner's contact
D. Black, Delta Ridge Toxicology Laboratory
Date of test
14 July 2026, 8:10 am to 12:35 pm
Inspector
Alan Novak
Control panel
Firewatch FW-50, 2014. Own cellular communicator, owner's account at Midsouth Central Station since 1
July
Result
Passed, with 3 comments
Devices tested
Device
Qty
Tested
Result
Smoke detectors
11
11
Pass
Heat detector, mechanical room
1
1
Pass
Manual pull stations (B-01, B-02, B-12)
3
3
Pass
Sprinkler waterflow switch
1
1
Pass, 38 seconds
Valve tamper switches
2
2
Pass
Horn/strobes
14
14
Pass
Panel batteries, 24 V 12 Ah
1 set
Load test
Pass, dated 6/2024
Panel relay outputs
Relay
Used for
Note
R1
Air handler shutdown
Pass
R2
Door release
Dry contact, opens on alarm, holds until panel is reset. Pair runs to the IT closet and
lands on an input of door board MR-1. Programmed to all alarm conditions including
waterflow
R3
Spare
Not programmed
Door release test
Pull station at B-12 operated with doors B-01, B-04 and B-12 closed and locked. All three magnetic locks let go,
B-01 after 4 seconds, B-12 after 6, B-04 after 11. Repeated with the network cable to the door boards unplugged:
B-01 let go, B-04 and B-12 stayed locked until I plugged it back in. B-06 also unlocked on the first test.
Comments
1. Horn/strobe at receiving has a cracked lens. Replaced at no charge.
2. Door release works today but depends on the door system. I recommend that all card-controlled doors in the
Annex, vault included, be put on the fire alarm release so there is no question about anyone getting out.
3. Tell me before any change to the door system so the release can be tested again with the panel live. Two
working days' notice is enough.
Signed: Alan Novak, 14 July 2026
```

## board\_minute\_2026-07-21.pdf

[Open the file](inputs/board_minute_2026-07-21.pdf) · PDF, 4 KB

```
Delta Ridge Toxicology Laboratory, Inc.  |  2740 Distributor Drive, Jonesboro, AR
Page 1
Delta Ridge Toxicology Laboratory, Inc.
Extract from the minutes of the Board of Directors, regular meeting, Tuesday 21 July 2026
Item 6: Annex security systems
6.1   The purchase of 3112 Distributor Drive (the Annex) closed on 26 June. Ms. Black reported that the
building came with its own door, camera and alarm systems, left by the last occupant, MedArk Specialty
Infusion.
6.2   The Board wishes the Annex and the Main building to run as one secure site, with one card for each
person, one place to see doors, cameras and alarms, and records that will stand up to a client or a court.
6.3   Resolved, that up to $55,000 be spent from building reserves on joining the systems. Of this, $5,000 is to
be kept back and not planned against; it may be released by the President for things found once work begins.
Yearly charges are to be reported separately. Equipment and labor at the installer's prices; those prices include
sales tax.
6.4   The Board noted these dates:
Date
Event
Tue 25 August 2026
Board meets. Security recommendation to be decided. Orders can be placed the
next day.
Mon 5 October 2026
First specimens move into the Annex vault
Mon 19 and Tue 20 October 2026
Accreditation assessors on site, both buildings
6.5   Ms. Abebe read the security condition from the property and custody insurance renewal (Mid-Delta
Mutual, policy year from 1 July 2026, endorsement 14), recorded here in full:
"Each building in which specimens are stored shall have its own listed alarm control unit,
reporting to a listed central station by two independent paths. Loss of power or network in one
building shall not stop the alarm in another from reporting. Freezers holding specimens shall
report a temperature alarm to the central station at all hours."
6.6   Mr. Wheeler asked that the recommendation say plainly what would be left for a later year.
Recorded by J. Abebe. Approved as read.
```

## contract\_register.xlsx

[Open the file](inputs/contract_register.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| Contract register |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by J. Abebe. Specimens from all live contracts are stored together, not by client. |   |   |   |   |   |   |   |   |
| Ref | Client | Type | Start | End / next decision | Work | Keep video of specimen areas, days | Keep access records | Notes |
| DR-101 | Arkansas community supervision program | State prime | 7/1/2024 | 6/30/2027 | Screening and confirmation, 5 judicial districts | 120 | 2 years | Specimens kept 12 months after report. |
| DR-104 | Dept. of Veterans Affairs, Network Contracting Office 16 (36C25624D0071) | Federal prime | 11/1/2024 | 10/31/2026, then 3 one-year options | Workforce and program testing, mid-South facilities | 90 | 2 years | Commercial services. Clauses by reference: 52.203-19, 52.204-10, 52.204-13, 52.204-21, 52.204-23, 52.204-25, 52.209-6, 52.212-4, 52.222-50, 52.232-33. Option 2 letter expected mid-October. |
| DR-108 | Craighead-area school districts pool | Local prime | 8/1/2025 | 7/31/2027 | Student activity testing | 30 | 1 year |   |
| DR-109 | Delta Opioid Surveillance Project, via state university | Federal grant subaward | 10/1/2025 | 9/30/2027 | De-identified confirmation data | 0 | - | Purchases over \$5,000 charged to the award need prior approval. Nothing for the Annex is charged here. |
| DR-112 | Tri-State Poultry Processors | Commercial | 3/1/2023 | Evergreen | Pre-hire and random | 60 | 1 year |   |
| DR-113 | St. Francis Basin Trucking Pool | Commercial | 1/15/2024 | 1/14/2027 | Driver testing | 90 | 2 years | Split specimens held separately. |
| DR-115 | Regional hospital reference work | Commercial | 5/1/2025 | 4/30/2028 | Confirmation only | 90 | 1 year |   |
| DR-088 | Correctional health vendor | Commercial | 2/1/2021 | Ended 1/31/2025 | Intake testing | 180 | 3 years | Closed. Final records transfer done 4/2025. |
| DR-118 | Family court panel, 2nd district | Local prime | 1/1/2026 | 12/31/2027 | Court-ordered testing | 90 | 2 years | Chain-of-custody witness fee schedule attached to award. |
| DR-120 | Rice mill employers' group | Commercial | 4/1/2026 | 3/31/2028 | Pre-hire | 30 | 1 year |   |
| DR-121 | Coroners' reference panel (6 counties) | Local prime | 6/1/2026 | 5/31/2028 | Post-mortem confirmation | 90 | 2 years | Some specimens held 24 months. Will move to Annex vault. |

## corvane\_cardholders\_main\_2026-08-10.csv

[Open the file](inputs/corvane_cardholders_main_2026-08-10.csv) · CSV table, 4 KB

| CardNumber | FacilityCode | Holder | Title | AccessLevel | Status | LastUsed |
|---|---|---|---|---|---|---|
| 4001 | 112 | EMP 1002 | President and Laboratory Director | ALL DOORS 24X7 | Active | 2026-08-10 |
| 4003 | 112 | EMP 1004 | Chief Operating Officer | ALL DOORS 24X7 | Active | 2026-08-08 |
| 4004 | 112 | EMP 1005 | Deputy Laboratory Director | ALL DOORS 24X7 | Active | 2026-08-08 |
| 4007 | 112 | EMP 1007 | Quality and Custody Manager | ALL DOORS 24X7 | Active | 2026-08-10 |
| 4008 | 112 | EMP 1009 | Certifying Scientist | LAB GENERAL | Active | 2026-08-07 |
| 4009 | 112 | EMP 1010 | Certifying Scientist | LAB GENERAL | Active | 2026-08-10 |
| 4010 | 112 | EMP 1011 | IT Administrator | ALL DOORS 24X7 | Active | 2026-08-09 |
| 4011 | 112 | EMP 1013 | Contracts and HR Administrator | ADMIN | Active | 2026-08-09 |
| 4014 | 112 | EMP 1014 | Accounts Specialist | ADMIN | Active | 2026-08-10 |
| 4016 | 112 | EMP 1016 | Specimen Storage Lead | ALL DOORS 24X7 | Active | 2026-08-10 |
| 4017 | 112 | EMP 1018 | Custody Technician II | ALL DOORS 24X7 | Active | 2026-08-10 |
| 4024 | 112 | EMP 1019 | Custody Technician II | CUSTODY AREAS | Active | 2026-08-07 |
| 4025 | 112 | EMP 1021 | LC-MS Analyst | LAB GENERAL | Active | 2026-08-07 |
| 4026 | 112 | EMP 1022 | LC-MS Analyst | LAB GENERAL | Active | 2026-08-09 |
| 4027 | 112 | EMP 1024 | Extraction Chemist | LAB GENERAL | Active | 2026-08-09 |
| 4028 | 112 | EMP 1025 | Extraction Chemist | LAB GENERAL | Active | 2026-08-07 |
| 4030 | 112 | EMP 1027 | Quality Deputy | ALL DOORS 24X7 | Active | 2026-08-09 |
| 4033 | 112 | EMP 1028 | Screening Analyst | LAB GENERAL | Active | 2026-08-09 |
| 4035 | 112 | EMP 1030 | Screening Analyst | LAB GENERAL | Active | 2026-08-07 |
| 4036 | 112 | EMP 1031 | Screening Analyst | LAB GENERAL | Active | 2026-08-07 |
| 4037 | 112 | EMP 1033 | Custody Technician I | CUSTODY AREAS | Active | 2026-08-10 |
| 4038 | 112 | EMP 1034 | Custody Technician I | CUSTODY AREAS | Active | 2026-08-07 |
| 4041 | 112 | EMP 1036 | Client Services Rep | ADMIN | Active | 2026-08-07 |
| 4044 | 112 | EMP 1037 | Client Services Rep | ADMIN | Active | 2026-08-09 |
| 4048 | 112 | EMP 1038 | Security and Facilities Specialist | ALL DOORS 24X7 | Active | 2026-08-10 |
| 4049 | 112 | EMP 1040 | Facilities Technician | ALL DOORS 24X7 | Active | 2026-08-08 |
| 4050 | 112 | EMP 1041 | Accessioner | CUSTODY AREAS | Active | 2026-08-08 |
| 4051 | 112 | EMP 1042 | Accessioner | CUSTODY AREAS | Active | 2026-08-10 |
| 4052 | 112 | EMP 1044 | LC-MS Analyst | LAB GENERAL | Active | 2026-08-09 |
| 4053 | 112 | EMP 1046 | Extraction Chemist | LAB GENERAL | Active | 2026-08-09 |
| 4054 | 112 | EMP 1047 | Accessioner (evening) | CUSTODY AREAS | Active | 2026-08-07 |
| 4059 | 112 | EMP 1049 | Screening Analyst | LAB GENERAL | Active | 2026-08-10 |
| 4060 | 112 | EMP 1050 | Standards Chemist | LAB + RECORDS | Active | 2026-08-10 |
| 4061 | 112 | EMP 1052 | Client Services Rep | ADMIN | Active | 2026-08-09 |
| 4062 | 112 | EMP 1053 | Extraction Technician | LAB GENERAL | Active | 2026-08-09 |
| 4066 | 112 | EMP 1055 | Courier Driver | CUSTODY AREAS | Active | 2026-08-07 |
| 4071 | 112 | EMP 1042 | Accessioner | CUSTODY AREAS | Active | 2026-02-19 |
| 4073 | 112 | EMP 1012 | Accounts Manager | ALL DOORS 24X7 | Active | 2026-04-06 |
| 4076 | 112 | EMP 1029 | Screening Analyst | LAB GENERAL | Active | 2026-06-09 |
| 4078 | 112 | EMP 1043 | Accessioner | CUSTODY AREAS | Active | 2026-03-19 |
| 4081 | 112 | NON-EMP C-02 | Cleaning crew lead, Ridge Commercial Cleaning | ALL DOORS 24X7 | Active | 2026-07-23 |
| 4084 | 112 | NON-EMP C-05 | Cleaning crew, Ridge Commercial Cleaning | ESCORTED | Active | 2026-07-17 |
| 4085 | 112 | NON-EMP C-07 | Route courier, Tri-Rivers Medical Courier | RECEIVING | Active | 2026-08-06 |
| 4088 | 112 | NON-EMP C-08 | Route courier (relief), Tri-Rivers Medical Courier | RECEIVING | Active | 2026-08-06 |
| 4091 | 112 | NON-EMP C-11 | HVAC technician, Cash River Mechanical | ESCORTED | Active | 2026-08-05 |
| 4098 | 112 | NON-EMP C-12 | Instrument service engineer, Analytical Field Service Co. | ESCORTED | Active | 2026-07-28 |
| 4099 | 112 | NON-EMP C-09 | Project electrician | ESCORTED | Active | 2025-11-06 |
| 4102 | 112 | EMP 1026 | - | CUSTODY AREAS | Disabled | 2024-06-04 |
| 4106 | 112 | EMP 1001 | - | CUSTODY AREAS | Disabled | 2023-09-20 |
| 4108 | 112 | EMP 1015 | - | CUSTODY AREAS | Disabled | 2023-03-31 |
| 4109 | 112 | EMP 1006 | - | CUSTODY AREAS | Disabled | 2023-01-28 |
| 4113 | 112 | EMP 1045 | - | CUSTODY AREAS | Disabled | 2025-01-10 |
| 4115 | 112 | EMP 1045 | - | ADMIN | Disabled | 2024-10-05 |
| 4116 | 112 | EMP 1032 | - | LAB GENERAL | Disabled | 2024-01-17 |
| 4117 | 112 | EMP 1048 | - | LAB GENERAL | Disabled | 2024-05-22 |
| 4119 | 112 | EMP 1035 | - | LAB GENERAL | Disabled | 2024-11-24 |
| 4120 | 112 | EMP 1035 | - | CUSTODY AREAS | Disabled | 2024-09-07 |
| 4122 | 112 | EMP 1032 | - | ADMIN | Disabled | 2023-01-30 |
| 4125 | 112 | EMP 1026 | - | LAB GENERAL | Disabled | 2023-06-04 |

… (7 more rows in the original file)

## floor\_and\_site\_plans.pdf

[Open the file](inputs/floor_and_site_plans.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
DISTRIBUTOR DRIVE
MAIN
2740 Distributor Dr.
14,200 sq ft, one story
Server room
ANNEX
3112 Distributor Dr.
6,400 sq ft
IT closet
Underground conduit, 310 ft from server room to IT closet
6-strand OM3 fiber, and old 22 AWG copper
Parking, 42 spaces
Parking, 18 spaces
Open ground and storm ditch
N
100 ft
Delta Ridge Toxicology Laboratory   |   Site plan
Sheet 1 of 2   Drawn A. Gomez 8/11/2026

--- page 2 of 2 ---
ADMINISTRATION SUITE
LOBBY
TRAINING ROOM
RECEIVING
ACCESSIONING
SPECIMEN VAULT
(5 freezers, east wall)
IT
CLOSET
REST-
ROOMS
MECHANICAL
CORRIDOR
Overhead
door
Blue: door with card reader today      Grey: no reader      Red dot: camera today      Red ring: view asked for, no camera yet
20 ft
N
B-01
B-02
B-03
B-04
B-05
B-06
B-08
B-09
B-10
B-12
B-07
B-11
B-13
AC-01
AC-02
AC-03
AC-04
AC-05
AC-06
AC-07
AC-08
AC-09
AC-10
AC-11
AC-12
AC-13
Delta Ridge Toxicology Laboratory   |   Annex floor plan
Sheet 2 of 2   Drawn A. Gomez 8/11/2026
```

## keystep\_users\_annex\_2026-08-10.csv

[Open the file](inputs/keystep_users_annex_2026-08-10.csv) · CSV table, 7 KB

| UserRef | Company | JobTitle | State | CredentialNo | Group | LastSeen |
|---|---|---|---|---|---|---|
| MSI-971-42 | MedArk Specialty Infusion | Compounding Technician | Active | 20368 | Pharmacy Core | 2025-09-05 |
| MSI-803-50 | MedArk Specialty Infusion | Billing Specialist | Active | 20281 | Staff 24/7 | 2025-08-12 |
| MSI-188-40 | MedArk Specialty Infusion | Nurse Liaison | Active | 20386 | Pharmacy Core | 2025-09-11 |
| DRT-1038 | Delta Ridge Toxicology | Security and Facilities Specialist | Active | 4119 | Staff 24/7 | 2026-08-08 |
| MSI-876-61 | MedArk Specialty Infusion | Warehouse | Suspended | 20196 | Staff 24/7 | 2024-05-21 |
| MSI-199-57 | MedArk Specialty Infusion | Compounding Technician | Active | 20232 | Narcotics | 2026-05-07 |
| MSI-561-20 | MedArk Specialty Infusion | Intake Coordinator | Active | 20209 | Narcotics | 2025-12-12 |
| DRT-1004 | Delta Ridge Toxicology | Chief Operating Officer | Active | 20363 | Staff 24/7 | 2026-07-13 |
| MSI-657-45 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20185 | Staff 24/7 | 2025-09-23 |
| MSI-106-32 | MedArk Specialty Infusion | Delivery Driver | Active | 20357 | Pharmacy Core | 2025-10-31 |
| DRT-1040 | Delta Ridge Toxicology | Facilities Technician | Active | 20267 | Staff 24/7 | 2026-07-29 |
| MSI-835-35 | MedArk Specialty Infusion | Pharmacist | Active | 20142 | Staff 24/7 | 2025-11-12 |
| MSI-873-28 | MedArk Specialty Infusion | Intake Coordinator | Active | 20118 | Staff 24/7 | 2026-03-02 |
| MSI-569-46 | MedArk Specialty Infusion | Delivery Driver | Active | 20306 | Pharmacy Core | 2026-02-19 |
| MSI-443-38 | MedArk Specialty Infusion | Compounding Technician | Active | 20364 | Office Hours | 2025-07-13 |
| MSI-434-33 | MedArk Specialty Infusion | Nurse Liaison | Active | 4032 | Staff 24/7 | 2026-02-21 |
| MSI-745-26 | MedArk Specialty Infusion | Pharmacy Manager | Active | 20288 | Staff 24/7 | 2025-07-10 |
| MSI-246-15 | MedArk Specialty Infusion | Nurse Liaison | Active | 20275 | Narcotics | 2025-10-13 |
| MSI-466-60 | MedArk Specialty Infusion | Warehouse | Suspended | 4130 | Staff 24/7 | 2024-08-16 |
| DRT-1041 | Delta Ridge Toxicology | Accessioner | Active | 20207 | Staff 24/7 | 2026-07-22 |
| MSI-388-02 | MedArk Specialty Infusion | Warehouse | Active | 20167 | Staff 24/7 | 2025-12-22 |
| MSI-839-31 | MedArk Specialty Infusion | Delivery Driver | Active | 4117 | Staff 24/7 | 2025-08-09 |
| MSI-134-05 | MedArk Specialty Infusion | Pharmacist | Active | 20138 | Narcotics | 2026-05-22 |
| MSI-424-18 | MedArk Specialty Infusion | Nurse Liaison | Active | 4128 | Pharmacy Core | 2026-06-05 |
| DRT-1002 | Delta Ridge Toxicology | President and Laboratory Director | Active | 20120 | Staff 24/7 | 2026-07-14 |
| MSI-378-29 | MedArk Specialty Infusion | Warehouse | Active | 20366 | Office Hours | 2025-08-15 |
| MSI-450-36 | MedArk Specialty Infusion | Pharmacy Manager | Active | 20240 | Narcotics | 2026-06-11 |
| MSI-484-53 | MedArk Specialty Infusion | Delivery Driver | Active | 20415 | Staff 24/7 | 2025-09-23 |
| MSI-686-09 | MedArk Specialty Infusion | Pharmacist | Active | 20295 | Narcotics | 2025-08-31 |
| MSI-805-39 | MedArk Specialty Infusion | Intake Coordinator | Active | 20352 | Office Hours | 2025-07-08 |
| MSI-323-37 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20117 | Staff 24/7 | 2025-09-26 |
| MSI-512-59 | MedArk Specialty Infusion | Pharmacist | Suspended | 4146 | Staff 24/7 | 2024-07-22 |
| MSI-898-14 | MedArk Specialty Infusion | Intake Coordinator | Active | 20105 | Pharmacy Core | 2026-01-22 |
| MSI-241-03 | MedArk Specialty Infusion | Intake Coordinator | Active | 20367 | Office Hours | 2026-04-15 |
| MSI-428-22 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20242 | Office Hours | 2026-06-04 |
| MSI-672-00 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20204 | Staff 24/7 | 2026-05-21 |
| MSI-848-06 | MedArk Specialty Infusion | Billing Specialist | Active | 20137 | Staff 24/7 | 2025-11-06 |
| MSI-874-30 | MedArk Specialty Infusion | Compounding Technician | Active | 20214 | Staff 24/7 | 2025-11-27 |
| MSI-828-19 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20241 | Staff 24/7 | 2026-04-29 |
| MSI-309-54 | MedArk Specialty Infusion | Pharmacy Manager | Active | 4139 | Office Hours | 2025-08-29 |
| MSI-704-04 | MedArk Specialty Infusion | Pharmacist | Active | 20343 | Pharmacy Core | 2026-01-17 |
| MSI-977-55 | MedArk Specialty Infusion | Compounding Technician | Active | 4161 | Pharmacy Core | 2026-03-25 |
| MSI-715-13 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20217 | Staff 24/7 | 2025-10-14 |
| MSI-172-62 | MedArk Specialty Infusion | Intake Coordinator | Suspended | 4010 | Staff 24/7 | 2024-06-11 |
| MSI-845-11 | MedArk Specialty Infusion | Warehouse | Active | 20397 | Narcotics | 2025-11-12 |
| MSI-302-27 | MedArk Specialty Infusion | Nurse Liaison | Active | 20231 | Staff 24/7 | 2026-06-20 |
| MSI-794-23 | MedArk Specialty Infusion | Billing Specialist | Active | 20258 | Office Hours | 2026-06-16 |
| MSI-719-44 | MedArk Specialty Infusion | Delivery Driver | Active | 4012 | Office Hours | 2025-12-02 |
| MSI-499-34 | MedArk Specialty Infusion | Pharmacy Technician | Active | 20374 | Pharmacy Core | 2026-02-11 |
| DRT-C-02 | Delta Ridge Toxicology | Contractor | Active | 4105 | Office Hours | 2026-07-27 |
| MSI-186-08 | MedArk Specialty Infusion | Intake Coordinator | Active | 20313 | Staff 24/7 | 2025-10-13 |
| MSI-343-25 | MedArk Specialty Infusion | Compounding Technician | Active | 20159 | Narcotics | 2026-05-01 |
| MSI-738-52 | MedArk Specialty Infusion | Billing Specialist | Active | 20371 | Narcotics | 2026-06-14 |
| DRT-1018 | Delta Ridge Toxicology | Custody Technician II | Active | 20396 | Staff 24/7 | 2026-08-09 |
| MSI-232-49 | MedArk Specialty Infusion | Pharmacist | Active | 4040 | Staff 24/7 | 2026-06-19 |
| MSI-423-56 | MedArk Specialty Infusion | Warehouse | Active | 20199 | Staff 24/7 | 2026-03-18 |
| MSI-584-47 | MedArk Specialty Infusion | Intake Coordinator | Active | 4112 | Narcotics | 2025-09-30 |
| MSI-659-07 | MedArk Specialty Infusion | Warehouse | Active | 20166 | Pharmacy Core | 2025-12-27 |
| MSI-545-58 | MedArk Specialty Infusion | Delivery Driver | Suspended | 20164 | Staff 24/7 | 2025-03-26 |

… (15 more rows in the original file)

## network\_scan\_2026-08-06.csv

[Open the file](inputs/network_scan_2026-08-06.csv) · CSV table, 6 KB

| IP | MAC | MAC vendor | Hostname | Open TCP ports |
|---|---|---|---|---|
| 10.10.10.1 | 00:1B:17:05:32:84 | Palo Alto Networks | fw-main | 443 |
| 10.10.10.10 | 18:66:DA:80:8D:AE | Dell Inc. | dc01 | 135;445;3389 |
| 10.10.10.11 | 18:66:DA:D4:33:E3 | Dell Inc. | corvane-srv | 135;445;3389 |
| 10.10.10.12 | 18:66:DA:27:17:C5 | Dell Inc. | lims-app | 135;445;3389 |
| 10.10.10.13 | 18:66:DA:51:C5:F1 | Dell Inc. | lims-db | 135;445;3389 |
| 10.10.10.14 | 18:66:DA:56:FD:1D | Dell Inc. | files01 | 135;445;3389 |
| 10.10.10.20 | D0:94:66:DB:FD:D7 | Dell Inc. | halden-rec1 | 80;443;7563 |
| 10.10.20.20 | D0:94:66:CC:9F:BB | Dell Inc. | drt-ws101 | 135;445 |
| 10.10.20.23 | F8:B1:56:92:F7:8A | Dell Inc. | drt-ws102 | 135;445 |
| 10.10.20.26 | F8:B1:56:91:97:0D | Dell Inc. | drt-ws103 | 135;445 |
| 10.10.20.29 | 18:66:DA:7D:15:50 | Dell Inc. | drt-ws104 | 135;445 |
| 10.10.20.32 | D0:94:66:C7:1B:A1 | Dell Inc. | drt-ws105 | 135;445 |
| 10.10.20.35 | F8:B1:56:CB:19:A3 | Dell Inc. | drt-ws106 | 135;445 |
| 10.10.20.38 | 18:66:DA:72:DB:F4 | Dell Inc. | drt-ws107 | 135;445 |
| 10.10.20.41 | D0:94:66:7C:17:32 | Dell Inc. | drt-ws108 | 135;445 |
| 10.10.20.44 | F8:B1:56:EF:49:7D | Dell Inc. | drt-ws109 | 135;445 |
| 10.10.20.47 | F8:B1:56:3A:19:D5 | Dell Inc. | drt-ws110 | 135;445 |
| 10.10.20.50 | D0:94:66:3C:68:1A | Dell Inc. | drt-ws111 | 135;445 |
| 10.10.20.53 | D0:94:66:4F:3F:BA | Dell Inc. | drt-ws112 | 135;445 |
| 10.10.20.56 | D0:94:66:47:D5:E9 | Dell Inc. | drt-ws113 | 135;445 |
| 10.10.20.59 | F8:B1:56:86:D6:BA | Dell Inc. | drt-ws114 | 135;445 |
| 10.10.20.62 | F8:B1:56:46:94:41 | Dell Inc. | drt-ws115 | 135;445 |
| 10.10.20.65 | 18:66:DA:F6:3A:9E | Dell Inc. | drt-ws116 | 135;445 |
| 10.10.20.68 | F8:B1:56:B7:8C:8B | Dell Inc. | drt-ws117 | 135;445 |
| 10.10.20.71 | F8:B1:56:61:8E:7A | Dell Inc. | drt-ws118 | 135;445 |
| 10.10.20.74 | 18:66:DA:7F:64:14 | Dell Inc. | drt-ws119 | 135;445 |
| 10.10.20.77 | F8:B1:56:1F:04:8A | Dell Inc. | drt-ws120 | 135;445 |
| 10.10.20.80 | D0:94:66:D9:0D:13 | Dell Inc. | drt-ws121 | 135;445 |
| 10.10.20.83 | 18:66:DA:71:8E:25 | Dell Inc. | drt-ws122 | 135;445 |
| 10.10.20.86 | 18:66:DA:52:78:BF | Dell Inc. | drt-ws123 | 135;445 |
| 10.10.20.89 | D0:94:66:F5:B5:6B | Dell Inc. | drt-ws124 | 135;445 |
| 10.10.20.92 | D0:94:66:AF:FD:44 | Dell Inc. | drt-ws125 | 135;445 |
| 10.10.20.95 | 18:66:DA:3D:E5:6D | Dell Inc. | drt-ws126 | 135;445 |
| 10.10.20.200 | 3C:D9:2B:E3:D9:84 | Hewlett Packard | prn-front | 80;9100 |
| 10.10.20.201 | 3C:D9:2B:C7:4D:BC | Hewlett Packard | prn-lab | 80;9100 |
| 10.10.20.202 | 3C:D9:2B:4E:A6:94 | Hewlett Packard | prn-qa | 80;9100 |
| 10.10.20.210 | 00:07:4D:5E:DA:BD | Zebra Technologies Inc. | lbl-access1 | 9100 |
| 10.10.20.211 | 00:07:4D:31:EC:A5 | Zebra Technologies Inc. | lbl-access2 | 9100 |
| 10.10.20.5 | F0:9F:C2:28:2A:DD | Ubiquiti Inc | ap-main1 | 22 |
| 10.10.20.6 | F0:9F:C2:F8:ED:99 | Ubiquiti Inc | ap-main2 | 22 |
| 10.10.20.7 | F0:9F:C2:04:26:9E | Ubiquiti Inc | ap-main3 | 22 |
| 10.10.40.31 | 00:1D:9C:6D:29:9B | Corvane Systems Inc. | cv8-1 | 3001 |
| 10.10.40.32 | 00:1D:9C:FD:A7:90 | Corvane Systems Inc. | cv8-2 | 3001 |
| 10.10.40.33 | 00:1D:9C:49:70:B7 | Corvane Systems Inc. | cv4l-1 | 3001 |
| 10.10.40.40 | 00:21:6A:A7:BB:3C | Brightline Controls | b128 | 7700 |
| 10.10.30.11 | 7C:B1:5E:A5:E1:8E | Norrland Imaging AB | mc-01 | 80;554 |
| 10.10.30.12 | 7C:B1:5E:E0:9C:EA | Norrland Imaging AB | mc-02 | 80;554 |
| 10.10.30.13 | 7C:B1:5E:A2:71:CC | Norrland Imaging AB | mc-03 | 80;554 |
| 10.10.30.14 | 7C:B1:5E:7F:2B:B9 | Norrland Imaging AB | mc-04 | 80;554 |
| 10.10.30.15 | 7C:B1:5E:BB:0C:BA | Norrland Imaging AB | mc-05 | 80;554 |
| 10.10.30.16 | 7C:B1:5E:CA:C6:63 | Norrland Imaging AB | mc-06 | 80;554 |
| 10.10.30.17 | 7C:B1:5E:BC:C7:4F | Norrland Imaging AB | mc-07 | 80;554 |
| 10.10.30.18 | 7C:B1:5E:5A:5A:2D | Norrland Imaging AB | mc-08 | 80;554 |
| 10.10.30.19 | 7C:B1:5E:E8:90:0B | Norrland Imaging AB | mc-09 | 80;554 |
| 10.10.30.20 | 7C:B1:5E:71:1D:51 | Norrland Imaging AB | mc-10 | 80;554 |
| 10.10.30.21 | 7C:B1:5E:97:0B:D8 | Norrland Imaging AB | mc-11 | 80;554 |
| 10.10.30.22 | 7C:B1:5E:20:9C:2B | Norrland Imaging AB | mc-12 | 80;554 |
| 10.10.30.23 | 7C:B1:5E:AB:29:8C | Norrland Imaging AB | mc-13 | 80;554 |
| 10.10.30.24 | 44:19:B6:35:A0:2B | Hangzhou Hikvision Digital Technology Co.,Ltd. | mc-14 | 80;554;8000 |

… (34 more rows in the original file)

## product\_data\_packet\_2026-08-12.pdf

[Open the file](inputs/product_data_packet_2026-08-12.pdf) · PDF, 13 KB

```
--- page 1 of 4 ---
Delta Ridge product data  |  12 August 2026
Page 1
Product data for Delta Ridge, Main and Annex
Put together by C. Vasquez, St. Francis Systems Integration, 12 August 2026, from manufacturers' sheets and
manuals. Only the pages that bear on what you have, or on what is in our price list.
Part
Contents
1
Corvane Access: release table and upgrade notes
2
Corvane Access: administrator's manual, extracts
3
Door controllers: CV-8, CV-4, CV-4L, MR-52
4
Readers and cards
5
Lock power supply LPS-10
6
Brightline alarm panels and parts
7
Halden video software and recorder
8
Cameras, door station, network switches
9
Keystep hosted service
1. Corvane Access: releases
7.2
7.6
7.8
7.9 LTS
8.0
8.1
CV-8, firmware follows server
Yes
Yes
Yes
Yes
Yes
Yes
CV-4
No
Yes
Yes
Yes
Yes
Yes
CV-4L
Yes
Yes
Yes
Yes
No
No
MR-52-O open boards
No
Yes
Yes
Yes
Yes
Yes
OSDP Secure Channel readers (CV-8, CV-4,
MR-52-O)
No
Yes
Yes
Yes
Yes
Yes
Two-person entry on CV-8, CV-4
Yes
Yes
Yes
Yes
Yes
Yes
Two-person entry and entry/exit reader pairs on
MR-52-O
-
No
Yes
Yes
Yes
Yes
Halden plug-in
None
4.3
4.3
4.3
5.1
5.1
Brightline driver
None
2.x
2.x
2.x
3.x
3.x
Security fixes until
Mar 2026
Dec 2026
June 2027
Dec 2029
Dec 2026
Current
Upgrade path. 7.2 must go to 7.6 first, then to the target release. Each step takes a database backup, about two
hours of server time and a firmware push to every controller; doors run from controller memory meanwhile. There is no
downgrade from 8.x to 7.x.
Server. Windows Server 2019 or later, 16 GB memory. Delta Ridge's server meets this for all releases shown.
8.0 note. Controllers with the first-generation processor are dropped. They show as offline after upgrade and their
doors stay in their last state until power is lost.
Halden plug-in. Version 4.3 needs Halden 2024 R1 or 2024 R2. Version 5.1 needs Halden 2025 R1 or later. The
plug-in links door events to the clip from a chosen camera, and shows both in one window.
2. Corvane Access: administrator's manual, extracts
4.2 Card records. The card number is the key to a card record. The server checks the facility code at the reader
format but does not store it as part of the key, so two live cards cannot share a number even when their facility codes
differ. A person may hold more than one card.
4.6 Importing cardholders. Records can be imported from a CSV file. Imported people are active on arrival unless
the Status column says otherwise.

--- page 2 of 4 ---
Delta Ridge product data  |  12 August 2026
Page 2
5.1 Access levels. An access level is a list of doors with a schedule for each. A person may hold up to eight levels
and gets the sum of them.
5.3 Built-in levels. Two levels come with the system and cannot be edited. NO DOORS gives nothing. ALL DOORS
24X7 gives every door on the server at all times, and takes in each new door as it is added.
5.7 Two-person entry. With this option on, the door unlocks only when two different people who both hold the door
present cards within 15 seconds.
6.4 Entry and exit readers. A door may have a reader on each side. The exit reader records who leaves. If the door
opens from inside with no exit read in the last 10 seconds, the server logs EXIT WITHOUT CARD, and can sound an
output and call up a camera. Whether the door can be opened from inside without a card depends on the lock fitted.
6.9 Anti-passback. A person who has not carded out can be refused the next entry. Soft mode logs it; hard mode
refuses.
7.2 Input-triggered unlock. An input can unlock a group of doors. Doors on the same controller as the input act at
once. Doors on other controllers act through the server and need it to be online.
8.5 Door licences. One licence per controlled door. A door with entry and exit readers counts once.
3. Door controllers
Model
Doors and readers
Reader wiring
Notes
CV-8
8 reader ports, 8 lock relays, 24 inputs
Wiegand or OSDP, set per
port
Network connection. 100,000 cards in
memory
CV-4
4 reader ports, 4 lock relays, 12 inputs
Wiegand or OSDP, set per
port
Same processor as CV-8
CV-4L
4 reader ports, 4 lock relays, 8 inputs
Wiegand only
First-generation processor, sold 2009 to
2015
MR-52
2 reader ports, 4 relays, 8 inputs. Network
version
Wiegand or OSDP, set per
port
Made by Meridian Boardworks for many
door system brands
All models. One reader per reader port. A door with a reader on each side takes two ports. On MR-52 both ports of a
door with two readers must be on the same board. Doors keep working from memory if the network is down.
MR-52 part number suffix. -O: open firmware loader. The board takes signed firmware from any Meridian partner
and can be moved from one host system to another. Loading new firmware clears the board; the old host cannot then
see it. -K: keyed to one host at the factory. The loader accepts only that host's firmware. The key cannot be changed
in the field or by the factory.
Reader cable. Wiegand: 18 to 22 AWG shielded, 500 ft at most. OSDP (RS-485): 4,000 ft at most, daisy chain or
single run.
Host on the MR-52-O. Corvane 7.6 or later. Entry/exit pairs and two-person entry from 7.8.
4. Readers and cards
Model
Reads
Output
Where you have it
CR-20
125 kHz proximity, 26-bit
Wiegand
All 17 Main doors
KR-40
Encrypted smart card. 125 kHz proximity can be
switched on by configuration card; off today
Wiegand or OSDP Secure
Channel, set by configuration
card. Wiegand today
10 Annex doors
CR-60
Encrypted smart card only
OSDP Secure Channel
In price list
Dual-technology
card
125 kHz 26-bit chip and encrypted smart chip in one
card, numbered alike. Number range chosen at order
-
In price list
Keys. KR-40 readers as found hold Keystep's card key. The reader configuration kit loads a key that belongs to the
site and turns on OSDP. After that, old Keystep cards no longer read.

--- page 3 of 4 ---
Delta Ridge product data  |  12 August 2026
Page 3
5. Lock power supply LPS-10 (Annex IT closet)
24 V DC, 10 A, with 12 Ah battery set. Eight lock outputs, each with its own control input from a door controller relay.
Present load with all Annex locks energized is 3.1 A.
Feature
Detail
FAI terminals
Normally closed, supervised input from a fire alarm relay. When it opens, the supply cuts power itself to
every output whose jumper is set to FAI. Power returns when the input closes
Output jumpers
Set one by one: FAI (drops on fire alarm) or HOLD (ignores fire alarm)
As found
FAI terminals bridged with a wire link. Jumpers 1 (B-01), 4 (B-04) and 8 (B-12) on FAI; all others on HOLD
Door push-button
Terminals on outputs 1 to 8 for a normally closed release button in series with the lock
Strike data, as fitted in the Annex. ES-700 series, 24 V DC, 0.25 A. Action selectable in the field by moving one
screw. Fail-secure: locked without power. Fail-safe: unlocked without power. Fire rated to 3 hours in the fail-secure
position only.
6. Brightline alarm panels
Part
Detail
B128
128 points, 8 areas. Driver needs firmware 3.1 or later; update is free
B32
8 points on board, expandable to 32. 4 areas. Own battery, 24 hours. Same driver as B128
Dual-path communicator
Internet and LTE cellular, both supervised by the central station
B-EX8
Adds 8 points to a B32 or B128
B-IPX
Adds 16 points to a B128 in another building over the network. The B128 does all alarm processing. If the
link fails the B128 reports B-IPX MISSING
End-of-line resistor
1 k on all points
Point types
Burglary instant, burglary delayed, 24-hour, 24-hour supervisory (for freezers, water and the like)
Corvane driver. Shows points and areas in Corvane. A valid card can disarm a chosen area, with a two-person door
only after the second card. An area can be armed from Corvane.
Sentry S32 (Annex, as found). Discontinued 2019. No driver for Corvane. Communicator module SC-3G, with phone
line.
7. Halden video
Release
Windows Server
Camera support
Plug-in
2023 R3 (yours)
2016 or later
All Norrland series; ONVIF Profile S and T
None for Corvane 7.6
and later
2024 R1, 2024 R2
2019 or later
All Norrland series; ONVIF Profile S and T
4.3
2025 R1, 2025 R2
2019 or later
Norrland N3 and later; ONVIF Profile T. N2 series no
longer supported
5.1
Licences. One device licence per IP address, whatever the number of lenses.
Retention. Set camera by camera. Recording can be continuous or on motion. Delta Ridge records continuously and
wants to keep doing so.
HR-12 recorder. Up to 12 drives of one size in a single RAID 6 set. A set can be expanded in place, without loss of
recordings, by adding drives. 400 Mbps in. Plan to leave at least 10 percent free.

--- page 4 of 4 ---
Delta Ridge product data  |  12 August 2026
Page 4
8. Cameras, door station, switches
Model
PoE class
Most it draws, W
Mbps at your settings (H.265, 15 fps,
continuous)
N3-D4 dome, 4 MP
3
8.9
2.8
N3-B4 bullet, 4 MP, heater and infrared
4
17.5
3.0
N3-M4 multi-lens, 4 x 4 MP
4
24.0
8.0 for all four lenses
N-DS2 video door station
3
9.0
Calls only; not recorded by default
N-DS2 calls any Halden workstation, has a relay for the door, and connects by network cable.
Switch
Ports
PoE budget
NL-24P-190
24, 802.3at
190 W
NL-24P-370
24, 802.3at
370 W
NL-48P-740
48, 802.3at
740 W
9. Keystep hosted service
Doors are managed only from Keystep's website. When an account ends, the boards go on from memory for 72 hours
and then refuse all cards. Locks stay as the last schedule left them. Rules that involve more than one board run in the
hosted service.
Corvane connector. Copies people and cards from Corvane to Keystep every 15 minutes. Door events stay in
Keystep; they are not sent to Corvane.
```

## staff\_roster\_2026-08-14.xlsx

[Open the file](inputs/staff_roster_2026-08-14.xlsx) · Excel workbook, 8 KB

**Sheet: Employees**

| Employee roster |   |   |   |   |
|---|---|---|---|---|
| As of 14 August 2026. Names other than managers and leads left off at HR's request; use the employee number. |   |   |   |   |
| Emp. no. | Name | Title | Department | Status |
| 1002 | Arthur Wheeler | President and Laboratory Director | Management | Active |
| 1004 | Denise Black | Chief Operating Officer | Management | Active |
| 1005 | (on file with HR) | Deputy Laboratory Director | Management | Active |
| 1007 | Silvia Phillips | Quality and Custody Manager | Quality | Active |
| 1009 | (on file with HR) | Certifying Scientist | Confirmation | Active |
| 1010 | (on file with HR) | Certifying Scientist | Confirmation | Active |
| 1011 | Vernon Rice | IT Administrator | IT | Active |
| 1013 | Janet Abebe | Contracts and HR Administrator | Administration | Active |
| 1014 | (on file with HR) | Accounts Specialist | Administration | Active |
| 1016 | Julia Stewart | Specimen Storage Lead | Specimen Custody | Active |
| 1018 | (on file with HR) | Custody Technician II | Specimen Custody | Active |
| 1019 | (on file with HR) | Custody Technician II | Specimen Custody | Active |
| 1021 | (on file with HR) | LC-MS Analyst | Confirmation | Active |
| 1022 | (on file with HR) | LC-MS Analyst | Confirmation | Active |
| 1024 | (on file with HR) | Extraction Chemist | Extraction | Active |
| 1025 | (on file with HR) | Extraction Chemist | Extraction | Active |
| 1027 | (on file with HR) | Quality Deputy | Quality | Active |
| 1028 | (on file with HR) | Screening Analyst | Screening | Active |
| 1030 | (on file with HR) | Screening Analyst | Screening | Active |
| 1031 | (on file with HR) | Screening Analyst | Screening | Active |
| 1033 | (on file with HR) | Custody Technician I | Specimen Custody | Active |
| 1034 | (on file with HR) | Custody Technician I | Specimen Custody | Active |
| 1036 | (on file with HR) | Client Services Rep | Administration | Active |
| 1037 | (on file with HR) | Client Services Rep | Administration | Active |
| 1038 | Adaeze Gomez | Security and Facilities Specialist | Facilities | Active |
| 1040 | (on file with HR) | Facilities Technician | Facilities | Active |
| 1041 | (on file with HR) | Accessioner | Specimen Custody | Active |
| 1042 | (on file with HR) | Accessioner | Specimen Custody | Active |
| 1044 | (on file with HR) | LC-MS Analyst | Confirmation | Active |
| 1046 | (on file with HR) | Extraction Chemist | Extraction | Active |
| 1047 | (on file with HR) | Accessioner (evening) | Specimen Custody | Active |
| 1049 | (on file with HR) | Screening Analyst | Screening | Active |
| 1050 | (on file with HR) | Standards Chemist | Quality | Active |
| 1052 | (on file with HR) | Client Services Rep | Administration | Active |
| 1053 | (on file with HR) | Extraction Technician | Extraction | Active |
| 1055 | (on file with HR) | Courier Driver | Specimen Custody | Active |

**Sheet: Approved non-employees**

| Non-employees approved to hold a card |   |   |   |
|---|---|---|---|
| Approved by D. Black, July 2026. One person per line. |   |   |   |
| Ref | Role | Company | Terms |
| C-02 | Cleaning crew lead | Ridge Commercial Cleaning | Mon-Fri evenings, escorted in lab areas |
| C-05 | Cleaning crew | Ridge Commercial Cleaning | Mon-Fri evenings, escorted in lab areas |
| C-07 | Route courier | Tri-Rivers Medical Courier | Receiving only |
| C-08 | Route courier (relief) | Tri-Rivers Medical Courier | Receiving only |
| C-11 | HVAC technician | Cash River Mechanical | On call |
| C-12 | Instrument service engineer | Analytical Field Service Co. | Quarterly and on call |

**Sheet: Vault list**

| Annex specimen vault - people allowed in |   |   |
|---|---|---|
| Approved by S. Phillips 13 August 2026. Nobody else without her signature. |   |   |
| Emp. no. | Name | Title |
| 1007 | Silvia Phillips | Quality and Custody Manager |
| 1016 | Julia Stewart | Specimen Storage Lead |
| 1018 | (on file with HR) | Custody Technician II |
| 1019 | (on file with HR) | Custody Technician II |
| 1033 | (on file with HR) | Custody Technician I |
| 1034 | (on file with HR) | Custody Technician I |

## systems\_survey\_2026-08-11.xlsx

[Open the file](inputs/systems_survey_2026-08-11.xlsx) · Excel workbook, 16 KB

**Sheet: Doors**

| Door schedule - both buildings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Site walk 10-11 August 2026, A. Gomez and C. Vasquez. Controlled and uncontrolled doors in the Annex; controlled doors only in Main. |   |   |   |   |   |   |   |   |   |   |
| Door | Building | Location | Type / fire rating | Electric lock hardware | Lock action as found | Leaving the space | Reader as found | Controller | Port | Notes from walk |
| M-01 | Main | Front entrance | Aluminum storefront, single | Electrified lever | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 1 |   |
| M-02 | Main | Lobby to lab corridor | Hollow metal, 45 min | Electrified lever | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 2 |   |
| M-03 | Main | Staff entrance, east | Hollow metal, exterior | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 3 | Closer adjusted 3/2026 |
| M-04 | Main | Screening lab | Hollow metal, not rated | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 4 |   |
| M-05 | Main | Confirmation lab | Hollow metal, not rated | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 5 |   |
| M-06 | Main | Extraction lab | Hollow metal, 45 min | Electrified lever | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 6 |   |
| M-07 | Main | Reagent store | Hollow metal, 90 min | Electrified lever | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 7 |   |
| M-08 | Main | Administration corridor | Wood, not rated | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-1 | 8 |   |
| M-09 | Main | Records room | Wood, 20 min | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-2 | 1 |   |
| M-10 | Main | Server room | Hollow metal, not rated | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-2 | 2 | All Main controllers are on the north wall of this room |
| M-11 | Main | North staff exit | Hollow metal, exterior | Electrified exit device trim | Fail-secure | Push bar always free | CR-20 | CV8-2 | 3 |   |
| M-12 | Main | Quality office suite | Wood, not rated | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-2 | 4 |   |
| M-13 | Main | Break room to courtyard | Aluminum, exterior | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV8-2 | 5 | Ports 6, 7, 8 on this controller are empty |
| M-14 | Main | Receiving dock personnel door | Hollow metal, exterior | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV4L-1 | 1 |   |
| M-15 | Main | Accessioning | Hollow metal, not rated | Electric strike | Fail-secure | Lever always free from inside | CR-20 | CV4L-1 | 2 | Specimen area |
| M-16 | Main | Specimen storage | Hollow metal, 45 min | Electrified lever | Fail-secure | Lever always free from inside | CR-20 | CV4L-1 | 3 | Specimen area |
| M-17 | Main | Reference standards room | Hollow metal, 45 min | Electrified lever | Fail-secure | Lever always free from inside | CR-20 | CV4L-1 | 4 | Specimen area. DEA-registered standards in floor-anchored safe |
| B-01 | Annex | Front entrance, lobby | Aluminum storefront, pair | Two magnetic locks, 600 lb, 24 V DC | Fail-safe | Motion sensor above door releases lock. No push-button. | KR-40 | MR-1 | 1 | No latching hardware other than night deadbolt |
| B-02 | Annex | Staff entrance, west | Hollow metal, exterior | Electric strike | Fail-secure | Lever always free from inside | KR-40 | MR-1 | 2 |   |
| B-03 | Annex | Receiving dock personnel door | Hollow metal, exterior | Electric strike | Fail-secure | Lever always free from inside | KR-40 | MR-2 | 1 | Overhead dock door beside it is hand-chain, padlocked from inside |
| B-04 | Annex | Lobby to corridor | Wood, not rated | One magnetic lock, 600 lb, 24 V DC | Fail-safe | Motion sensor above door releases lock. No push-button. | KR-40 | MR-2 | 2 | Push/pull only, no latch |
| B-05 | Annex | Accessioning (was compounding) | Hollow metal, not rated | Electric strike | Fail-secure | Lever always free from inside | KR-40 | MR-3 | 1 | Specimen area from October |
| B-06 | Annex | Specimen vault (was narcotics room) | Hollow metal, 90 min, label intact | Electric strike, field-selectable action | Fail-safe | Storeroom lever, always free from inside | KR-40 | MR-3 | 2 | Specimen area from October. Closer good. Masonry to deck. Reader outside only |
| B-07 | Annex | Receiving to corridor | Hollow metal, not rated | None | - | Passage lever | None | - | - |   |
| B-08 | Annex | IT closet | Hollow metal, not rated | Electric strike | Fail-secure | Lever always free from inside | KR-40 | MR-4 | 1 | All five MR-52 boards are in one enclosure here; every door home-runs to it. Lock power supply LPS-10 beside it |
| B-09 | Annex | Administration suite | Wood, not rated | Electric strike | Fail-secure | Lever always free from inside | KR-40 | MR-4 | 2 |   |
| B-10 | Annex | Training room | Wood, not rated | Electric strike | Fail-secure | Lever always free from inside | KR-40 | MR-5 | 1 |   |
| B-11 | Annex | Restrooms | Wood | None | - | Push/pull | None | - | - |   |
| B-12 | Annex | Rear exit, east end of corridor | Hollow metal, exterior | One magnetic lock, 600 lb, 24 V DC | Fail-safe | Motion sensor above door releases lock. No push-button. | KR-40 | MR-5 | 2 | Door also has its original mechanical rim exit device (push bar), latches properly; pull handle and key cylinder outside. Magnet and reader were added by the last tenant in 2021 |
| B-13 | Annex | Mechanical room, outside door | Hollow metal, exterior | None | - | Lever | None | - | - | Keyed. No way through to the rest of the building |

**Sheet: Controllers**

| Access controllers |   |   |   |   |   |
|---|---|---|---|---|---|
| Main runs on Corvane 7.2 (server in Main server room, 24 door licences, 17 in use). Annex runs on Keystep, hosted. |   |   |   |   |   |
| Tag | Where | Part no. on label | What it is | Reader ports in use | Notes |
| CV8-1 | Main server room | CV-8 | 8-door network controller | 8 of 8 |   |
| CV8-2 | Main server room | CV-8 | 8-door network controller | 5 of 8 |   |
| CV4L-1 | Main server room | CV-4L | 4-door controller, 2013 | 4 of 4 |   |
| MR-1 | Annex IT closet | MR-52-O | 2-reader board | 2 of 2 | Label photographed |
| MR-2 | Annex IT closet | MR-52-K | 2-reader board | 2 of 2 | Label photographed |
| MR-3 | Annex IT closet | MR-52-O | 2-reader board | 2 of 2 | Label photographed |
| MR-4 | Annex IT closet | MR-52-K | 2-reader board | 2 of 2 | Label photographed |
| MR-5 | Annex IT closet | MR-52-O | 2-reader board | 2 of 2 | Label photographed |

**Sheet: Cameras**

| Cameras |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Main rates are the 7-day average from Halden, continuous recording. Annex records to its own LookNorth LN-N16 recorder in the IT closet (10.20.30.10). Specimen flag set by S. Phillips. |   |   |   |   |   |   |   |   |
| Tag | Building | View | Make and model on housing | Specimen area view | IP address | Measured Mbps | Installed | Cable run, ft |
| MC-01 | Main | Front walk and entrance | Norrland N3-B4 | N | 10.10.30.11 | 3.1 | 2023 | 201 |
| MC-02 | Main | Main lobby | Norrland N2-D3 | N | 10.10.30.12 | 2.2 | 2018 | 223 |
| MC-03 | Main | Parking lot, south | Norrland N3-B4 | N | 10.10.30.13 | 3.3 | 2023 | 124 |
| MC-04 | Main | Parking lot, east | Norrland N3-B4 | N | 10.10.30.14 | 3 | 2023 | 182 |
| MC-05 | Main | Staff entrance, east | Norrland N2-D3 | N | 10.10.30.15 | 2.4 | 2018 | 150 |
| MC-06 | Main | Administration corridor | Norrland N2-D3 | N | 10.10.30.16 | 1.9 | 2018 | 96 |
| MC-07 | Main | Lab corridor, west | Norrland N2-D3 | N | 10.10.30.17 | 2.3 | 2018 | 108 |
| MC-08 | Main | Lab corridor, east | Norrland N2-D3 | N | 10.10.30.18 | 2.2 | 2018 | 218 |
| MC-09 | Main | Records room | Norrland N3-D4 | N | 10.10.30.19 | 1.8 | 2023 | 63 |
| MC-10 | Main | Server room | Norrland N3-D4 | N | 10.10.30.20 | 1.6 | 2023 | 239 |
| MC-11 | Main | North exit | Norrland N2-D3 | N | 10.10.30.21 | 2.5 | 2018 | 210 |
| MC-12 | Main | Accessioning bench, north | Norrland N3-D4 | Y | 10.10.30.22 | 2.9 | 2023 | 92 |
| MC-13 | Main | Accessioning bench, south | Norrland N3-D4 | Y | 10.10.30.23 | 2.7 | 2023 | 116 |
| MC-14 | Main | Receiving dock, inside | Aurient AV-T4M turret | Y | 10.10.30.24 | 3.1 | Mar 2024 | 124 |
| MC-15 | Main | Specimen storage, aisle 1 | Norrland N2-D3 | Y | 10.10.30.25 | 2.6 | 2018 | 142 |
| MC-16 | Main | Specimen storage, aisle 2 | Norrland N2-D3 | Y | 10.10.30.26 | 2.8 | 2018 | 119 |
| MC-17 | Main | Reference standards room | Norrland N3-D4 | Y | 10.10.30.27 | 2.5 | 2023 | 95 |
| MC-18 | Main | Specimen corridor | Norrland N3-D4 | Y | 10.10.30.28 | 3 | 2023 | 92 |
| MC-19 | Main | Receiving dock, outside | Norrland N3-B4 | N | 10.10.30.29 | 3.2 | 2023 | 227 |
| MC-20 | Main | Courtyard door | Norrland N2-D3 | N | 10.10.30.30 | 2.1 | 2018 | 194 |
| MC-21 | Main | Reagent store | Norrland N3-D4 | N | 10.10.30.31 | 2 | 2023 | 153 |
| MC-22 | Main | Generator pad | Norrland N3-B4 | N | 10.10.30.32 | 2.9 | 2023 | 153 |
| AC-01 | Annex | Front entrance, outside | LookNorth LN-B4 bullet | N | 10.20.30.11 | not measured | 2022 | 212 |
| AC-02 | Annex | Lobby | LookNorth LN-D4 dome | N | 10.20.30.12 | not measured | 2022 | 118 |
| AC-03 | Annex | Staff entrance, outside | LookNorth LN-B4 bullet | N | 10.20.30.13 | not measured | 2022 | 231 |
| AC-04 | Annex | Dock, outside | LookNorth LN-B4 bullet | N | 10.20.30.14 | not measured | 2022 | 204 |
| AC-05 | Annex | Receiving, inside | LookNorth LN-D4 dome | Y | 10.20.30.15 | not measured | 2022 | 168 |
| AC-06 | Annex | Corridor, west end | LookNorth LN-D4 dome | N | 10.20.30.16 | not measured | 2022 | 142 |
| AC-07 | Annex | Corridor at vault door | LookNorth LN-D4 dome | Y | 10.20.30.17 | not measured | 2022 | 74 |
| AC-08 | Annex | Accessioning, north bench | LookNorth LN-D4 dome | Y | 10.20.30.18 | not measured | 2022 | 121 |
| AC-09 | Annex | Vault, aisle 1 | LookNorth LN-D4 dome | Y | 10.20.30.19 | not measured | 2022 | 88 |
| AC-10 | Annex | IT closet | LookNorth LN-D4 dome | N | 10.20.30.20 | not measured | 2022 | 26 |
| AC-11 | Annex | Parking lot (4-lens) | LookNorth LN-M4 multi-lens | N | 10.20.30.21 | not measured | 2022 | 287 |
| AC-12 | Annex | Accessioning, south bench | none yet - new view | Y | - | - | - | 133 |
| AC-13 | Annex | Vault, aisle 2 | none yet - new view | Y | - | - | - | 97 |

**Sheet: Recorder and network**

| Recorder, network and link |   |   |   |
|---|---|---|---|
| Item | Where | Model | Details |
| Video software | Main | Halden 2023 R3 | 25 device licences, 22 in use. Support agreement current to 6/30/2027. |
| Recorder | Main server room | Halden HR-12, 12 bays | 8 x 8 TB drives fitted, one RAID 6 set. 4 bays empty. All Main cameras kept 60 days today. |
| Main camera switch | Main server room | NL-48P-740 | 22 ports used by cameras, PoE load not a concern. |
| Annex camera switch | Annex IT closet | NL-24P-190 | 24 ports, 190 W PoE. V. Rice: this model reserves power per port by the device's PoE class when it links up, not by what the device draws, and will refuse a port once 190 W is reserved. No setting to change that. Only cameras and the door station go on it. |
| Annex recorder | Annex IT closet | LookNorth LN-N16 | Came with the building. Still recording. |
| Annex door station | B-01, outside | LookNorth LN-VTO2 | Video door station at front entrance. Rings a tablet in the old pharmacy office. |
| Link between buildings | Underground conduit, 310 ft | 6-strand OM3 fiber, 2 strands in use | Same conduit also has an old 22 AWG 6-conductor shielded cable, unused, ends coiled in both buildings. |
| Battery backup | Annex IT closet | 1500 VA UPS | Batteries dated 2/2025. |

**Sheet: Intrusion alarm**

| Intrusion alarm |   |   |   |
|---|---|---|---|
| Building | Item | What it is | Condition |
| Main | Panel | Brightline B128, firmware 2.9 | 61 of 128 points, 3 of 8 areas. Internet and cellular to Midsouth Central Station. Last test signal 08/10/2026. |
| Annex | Panel | Sentry S32 | Phone line plus 3G cellular module. Last test signal at Midsouth Central Station 06/30/2026. |
| Annex | Zone 1 | B-01 door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 2 | B-02 door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 3 | B-03 door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 4 | B-12 door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 5 | B-13 door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 6 | Overhead dock door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 7 | Lobby glass-break | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 8 | Corridor motion, west | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 9 | Corridor motion, east | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 10 | B-06 vault door contact | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 11 | Vault motion | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Zone 12 | IT closet motion | Normally closed, 2.2 k end-of-line resistor. Walk-tested at keypad 8/11, OK |
| Annex | Freezer 1 | Ultra-low freezer ULT-01 (arriving Sept.), going in B-06 | Dry alarm contact on the back. Not wired to anything yet |
| Annex | Freezer 2 | Ultra-low freezer ULT-02 (arriving Sept.), going in B-06 | Dry alarm contact on the back. Not wired to anything yet |
| Annex | Freezer 3 | Ultra-low freezer ULT-03 (arriving Sept.), going in B-06 | Dry alarm contact on the back. Not wired to anything yet |
| Annex | Freezer 4 | Ultra-low freezer ULT-04 (arriving Sept.), going in B-06 | Dry alarm contact on the back. Not wired to anything yet |
| Annex | Freezer 5 | Ultra-low freezer ULT-05 (arriving Sept.), going in B-06 | Dry alarm contact on the back. Not wired to anything yet |

**Sheet: Shelf stock**

| On the shelf in Main server room |   |   |
|---|---|---|
| Item | Qty | Condition |
| Norrland N3-D4 dome | 1 | New in box, bought Nov 2025 as a spare |
| CR-20 proximity reader | 2 | Used, working |
| Proximity cards, 26-bit | 17 | Blank, facility code 112, numbers 4164-4180 |
| Norrland N2-D3 dome | 1 | Dead, kept for bracket |
