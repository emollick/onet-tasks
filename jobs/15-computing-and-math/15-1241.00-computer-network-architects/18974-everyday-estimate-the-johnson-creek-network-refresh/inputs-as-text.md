# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NE-205\_Estimating\_Guide\_Rev6.docx

[Open the file](inputs/NE-205_Estimating_Guide_Rev6.docx) · Word document, 40 KB

Revision 6, 12 January 2026. Owner: Director, Network Engineering. Labor units come from actual hours on 41 community projects closed between 2021 and 2025.

#### 1. Estimate class and contingency

State the class on the estimate. Apply contingency once, to the sum of all material, labor and permit cost.

| Class | Basis                                               | Contingency |
|-------|-----------------------------------------------------|-------------|
| 1     | Concept only                                        | 25%         |
| 2     | Design approved, site not walked                    | 15%         |
| 3     | Design approved, site walked, current quote in hand | 10%         |

#### 2. Material allowances

| Item                                 | Allowance                                                                                                                                |
|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Horizontal cable, telecom room end   | Add 15 ft per cable to the route length (rack drop, termination and slack)                                                               |
| Horizontal cable, outlet end         | Add 12 ft per cable at wall outlets (WP, DO1, DO2), 10 ft at ceiling devices (WAP, CAM)                                                  |
| Horizontal cable, waste              | Add 10% to the installed length, then round up to full reels for each jacket color                                                       |
| Jacks and field plugs                | Add 5% for spoilage, then round up to full packs                                                                                         |
| J-hooks                              | Corridor run length divided by 5 ft, plus 2 hooks for each outlet location outside the apartments. No waste                              |
| Cords, plates, brackets, panels      | As counted, rounded up to full packs                                                                                                     |
| Riser fiber                          | Order length from the riser diagram                                                                                                      |
| Access points                        | One spare of each model for every 50 installed, or part of 50. Order a mount with each ceiling spare. Spares are not licensed until used |
| Switches and optics                  | No site spares. The regional depot holds them                                                                                            |
| Velcro, labels, pull line, fasteners | 3% of copper and fiber cabling materials. Do not itemize                                                                                 |

#### 3. Labor units: cabling contractor

Units are productive person-hours. Where the last column shows Yes, multiply by the condition factor in section 5.

| Code | Task                                                                     | Person-hours                            | Factor |
|------|--------------------------------------------------------------------------|-----------------------------------------|--------|
| C-01 | Mobilize, protect finishes, demobilize                                   | 24 per project                          |        |
| C-02 | Remove abandoned station cable                                           | 0.12 per cable                          |        |
| C-03 | Install J-hook                                                           | 0.10 each                               |        |
| C-04 | Install 4 in. fire-rated pathway device, opening included                | 2.0 each                                |        |
| C-05 | Pull Category 6A cable                                                   | 0.40 per 100 ft installed, before waste | Yes    |
| C-06 | Cut in new outlet box or bracket                                         | 0.30 each                               | Yes    |
| C-07 | Terminate outlet end, jack or plug, plate included                       | 0.20 per cable                          | Yes    |
| C-08 | Terminate and dress at patch panel                                       | 0.20 per cable                          |        |
| C-09 | Certify and label                                                        | 0.12 per cable                          |        |
| C-10 | Reseal existing sleeve                                                   | 0.15 each                               |        |
| C-11 | Pull riser fiber                                                         | 3.0 per run                             |        |
| C-12 | Fusion splice and dress                                                  | 0.20 per strand end                     |        |
| C-13 | Test fiber                                                               | 0.10 per strand                         |        |
| C-14 | Set rack with vertical managers, anchor and bond                         | 4.0 each                                |        |
| C-15 | Mount patch panel, fiber enclosure or UPS (horizontal managers included) | 0.75 each                               |        |
| C-16 | Mount wall-plate access point                                            | 0.25 each                               | Yes    |
| C-17 | Mount ceiling access point                                               | 0.50 each                               | Yes    |
| C-18 | Install and dress patch cords at telecom room                            | 0.05 per cord                           |        |

#### 4. Labor units: Larkmere staff

| Code | Task                                               | Hours                                   | Grade      |
|------|----------------------------------------------------|-----------------------------------------|------------|
| N-01 | Configure and stage core switch                    | 8.0 each                                | Engineer   |
| N-02 | Configure and stage access switch                  | 2.0 each                                | Engineer   |
| N-03 | Claim and provision access point (installed units) | 0.10 each                               | Engineer   |
| N-04 | Rack, power and patch switch on site               | 1.0 each                                | Technician |
| N-05 | Cutover, two engineers for 6 hours                 | 12 per telecom room                     | Engineer   |
| N-06 | Wireless validation survey and adjustment          | 6.0 per floor                           | Engineer   |
| N-07 | Remove and recycle old electronics                 | 3.0 per telecom room                    | Technician |
| N-08 | Site coordination with contractor                  | 4.0 per 5 contractor crew-days, or part | Technician |
| N-09 | As-built records                                   | 8 per project                           | Engineer   |

2026 loaded rates: Engineer \$94.00 per hour, Technician \$66.00 per hour. Exempt and shift staff are charged at the loaded rate at all hours.

#### 5. Condition factors

Each outlet location carries one code in the outlet schedule.

| Code | Condition                                           | Factor |
|------|-----------------------------------------------------|--------|
| A    | Lay-in ceiling, staff area, corridor or vacant unit | 1.00   |
| B    | Hard gypsum ceiling with access panels              | 1.35   |
| C    | Occupied apartment                                  | 1.25   |

#### 6. Crew, duration and contractor cost

- The standard crew is three: one lead and two technicians.

- In an occupied community, plan on 6 productive hours per person per day. The rest of the day goes to travel, sign-in, setup and cleanup.

- Crew-days are total productive hours divided by 18, rounded up once for the whole project.

- The contractor bills 8 hours per person for each crew-day. Price labor on billed hours, not on productive hours.

- For each cutover night, carry one contractor technician on standby for 6 hours at the after-hours rate.

#### 7. Calendar allowances

- Lead times run from the purchase order date.

- Switch staging takes 5 working days in the Portland lab after the switches arrive.

- Allow 2 working days after the contractor finishes to review certification results. Cutovers follow.

- One telecom room is cut over per night.

- Validation survey: one floor per working day, after the last cutover.

- Old equipment removal and as-built records: 3 working days after the survey.

#### 8. What an estimate contains

- Summary: cost by category, contingency, total rounded to the nearest \$100, estimate class, expiry of the quote it rests on.

- Bill of materials: part number, description, quantity, unit price, extended price, and how the quantity was reached.

- Labor: hours and cost by task, contractor and staff shown separately.

- Schedule: crew-days, dates and the items that drive them.

- Assumptions and exclusions.

## NET-26-014\_Design\_Package\_RevB.pdf

[Open the file](inputs/NET-26-014_Design_Package_RevB.pdf) · PDF, 27 KB

```
--- page 1 of 5 ---
LARKMERE
SENIOR LIVING
Network Engineering
Portland, Oregon
PROJECT NET-26-014
Network and Wi-Fi Refresh
Larkmere at Johnson Creek
Assisted living, 3 stories, 70 units
SE Portland, Oregon
REV   DATE         ISSUE
A
30 JAN 26
Design review
B
27 FEB 26
Approved design
GENERAL NOTES
Legend and abbreviations
Scale: None
Drawn: A. Olson
Approved: K. Gutierrez
T-001
LARKMERE AT JOHNSON CREEK  -  NETWORK AND WI-FI REFRESH
Approved design, Revision B, 27 February 2026
SCOPE OF DESIGN
Replace the building data network: new Category 6A horizontal cabling to every location on sheets T-101 to
T-103, new singlemode riser, new core and access switching, new Wi-Fi throughout (one wall-plate access
point in each apartment, ceiling access points in common areas and corridors), and new UPS in each telecom
room. Existing cameras, wall phones, time clock and nurse call head-end stay and are re-connected to the new
network.
GENERAL NOTES
1.
Horizontal cable is Category 6A U/UTP, four-pair, plenum rated (CMP). The ceiling space is a return-air plenum
on all floors. White jacket for access points (WP and A), blue jacket for everything else.
2.
Each WP, A and C location: one cable, terminated at the device end in a field plug (MPTL). Each DO2: two cables
on jacks in a 2-port faceplate. Each DO1: one cable on a jack in a stainless wall-phone plate.
3.
All cables terminate on jacks in unloaded 48-port panels at the telecom room (TR) that serves the floor. One 2U
horizontal manager is installed for each patch panel.
4.
All installed cables are patched to the access switches at turnover: one 5 ft patch cord per cable. Furnish one
10 ft work-area cord per DO2 location.
5.
Access point boxes in apartments: reuse the existing single-gang box and existing 1 in. sleeve through the
corridor wall. Other wall outlets: box condition (existing or new cut-in) is in the outlet schedule.
6.
Corridor pathway is 4 in. plenum-rated J-hooks at no more than 5 ft on center, along the lines shown on the
plans. Runs are the same on all three floors.
7.
Where cables leave each telecom room, install two 4 in. fire-rated pathway devices in the 1-hour wall. Reseal
every apartment sleeve and every riser sleeve that is used.
8.
Riser is 12-strand OS2 singlemode, plenum rated, fusion spliced to pigtails in LC splice cassettes at both ends.
All strands are terminated. See T-501.
9.
Every access switch has two power supplies. The two access switches in each telecom room are stacked in a ring
(two stack cables).
10.
All access points and switches, core included, carry a 3-year cloud management license.
11.
Certify all copper to Category 6A (permanent link or MPTL, as terminated). Test all fiber strands end to end
with a light source and power meter.
12.
Existing TR grounding busbars are reused. Dedicated L5-30 receptacles for the UPS are already in place in all
three telecom rooms.
13.
Refer to outlet schedule NET-26-014 Rev B for the route length of each cable and the ceiling and access
condition at each location.
LEGEND
W
WP    Wall-plate access point, apartment, 1 cable
A
A      Ceiling access point, 1 cable
2
DO2  Data outlet, 2 cables
1
DO1  Single outlet, wall phone, clock or kiosk, 1 cable
C
C      Existing camera, ceiling or soffit, 1 cable
J-hook pathway above corridor ceiling
ABBREVIATIONS
A/V
Audio/visual
BAS
Building automation system
CMP
Communications plenum cable
IDF
Intermediate distribution frame
MDF
Main distribution frame
MPTL
Modular plug terminated link
OFNP
Optical fiber, nonconductive, plenum
TR
Telecom room
(E) / (N)
Existing / new
SHEET INDEX
T-001
General notes and legend
T-101
First floor plan
T-102
Second floor plan
T-103
Third floor plan
T-501
Riser, uplinks and rack elevations

--- page 2 of 5 ---
LARKMERE
SENIOR LIVING
Network Engineering
Portland, Oregon
PROJECT NET-26-014
Network and Wi-Fi Refresh
Larkmere at Johnson Creek
Assisted living, 3 stories, 70 units
SE Portland, Oregon
REV   DATE         ISSUE
A
30 JAN 26
Design review
B
27 FEB 26
Approved design
FIRST FLOOR PLAN
Telecom device layout
Scale: 1 in. = 30 ft (11 x 17)
Drawn: A. Olson
Approved: K. Gutierrez
T-101
STAIR
ELEC
ELEV
RESTROOMS
VEST. / MAIL
FILE ROOM
MDF-1
101
LOBBY / RECEPTION
102
DINING ROOM
105
EXECUTIVE DIRECTOR
107
BUSINESS OFFICE
108
KITCHEN
109
ADMISSIONS
111
APT
112
APT
113
APT
114
APT
115
APT
116
APT
117
ACTIVITY ROOM
118
CHAPEL
119
WELLNESS CLINIC
120
THERAPY
121
SALON
122
STAFF LOUNGE
123
MAINTENANCE
124
TRAINING ROOM
125
APT
126
APT
127
APT
128
APT
129
APT
130
APT
131
APT
132
APT
2
-1
2
-2
A -3
C
-4
A -1
A -2
2
-3
2
-4
2
-1
2
-2
2
-1
2
-2
2
-3
A -4
A -1
2
-2
1
-3
C
-4
2
-1
2
-2
W -1
W -1
W -1
W -1
W -1
W -1
A -1
2
-2
2
-3
2
-1
2
-1
2
-2
2
-3
A -4
2
-1
2
-2
A -3
2
-1
2
-1
1
-2
2
-1
2
-1
2
-2
A -3
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
A
1C-1
A
1C-2
A
1C-3
A
1C-4
C
1C-5
C
1C-6
C
1C-7
C
1C-8
60'-0"
192'-0"  (8 bays at 24'-0")
60'-0"
192'-0"  (8 bays at 24'-0")
PLAN NOTES
1.
Device labels are the last part of the outlet ID. Example: -2 in
room 105 is outlet 105-2. Corridor devices carry the full ID.
2.
J-hook pathway, east run: 240 ft from the telecom room to the east
stair. South run: 220 ft from the corridor tee to the south stair.
3.
All devices on this floor home-run to MDF-1.
4.
Main entry and dock door cameras are on the soffit. Run above the
lobby and kitchen ceilings.
5.
No outdoor telecom work in this project.
LEGEND
W
Wall-plate access point (1 cable)
A
Ceiling access point (1 cable)
2
Data outlet (2 cables)
1
Single outlet (1 cable)
C
Existing camera (1 cable)
N
0
30
60 ft

--- page 3 of 5 ---
LARKMERE
SENIOR LIVING
Network Engineering
Portland, Oregon
PROJECT NET-26-014
Network and Wi-Fi Refresh
Larkmere at Johnson Creek
Assisted living, 3 stories, 70 units
SE Portland, Oregon
REV   DATE         ISSUE
A
30 JAN 26
Design review
B
27 FEB 26
Approved design
SECOND FLOOR PLAN
Telecom device layout
Scale: 1 in. = 30 ft (11 x 17)
Drawn: A. Olson
Approved: K. Gutierrez
T-102
STAIR
ELEC
ELEV
RESTROOMS
STORAGE
LINEN
IDF-2
201
MED ROOM
202
CARE STATION
217
LOUNGE
218
RESIDENT LAUNDRY
203
APT
204
APT
205
APT
206
APT
207
APT
208
APT
209
APT
210
APT
211
APT
212
APT
213
APT
214
APT
215
APT
216
APT
219
APT
220
APT
221
APT
222
APT
223
APT
224
APT
225
APT
226
APT
227
APT
228
APT
229
APT
230
APT
231
APT
232
APT
2
-1
2
-1
2
-2
2
-3
A -4
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
A -1
2
-2
1
-1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
A
2C-1
A
2C-2
A
2C-3
A
2C-4
C
2C-5
C
2C-6
C
2C-7
60'-0"
192'-0"  (8 bays at 24'-0")
60'-0"
192'-0"  (8 bays at 24'-0")
PLAN NOTES
1.
Device labels are the last part of the outlet ID. Example: -2 in
room 202 is outlet 202-2. Corridor devices carry the full ID.
2.
J-hook pathway, east run: 240 ft from the telecom room to the east
stair. South run: 220 ft from the corridor tee to the south stair.
3.
All devices on this floor home-run to IDF-2.
4.
Apartment 204 is the model unit and is vacant.
5.
No outdoor telecom work in this project.
LEGEND
W
Wall-plate access point (1 cable)
A
Ceiling access point (1 cable)
2
Data outlet (2 cables)
1
Single outlet (1 cable)
C
Existing camera (1 cable)
N
0
30
60 ft

--- page 4 of 5 ---
LARKMERE
SENIOR LIVING
Network Engineering
Portland, Oregon
PROJECT NET-26-014
Network and Wi-Fi Refresh
Larkmere at Johnson Creek
Assisted living, 3 stories, 70 units
SE Portland, Oregon
REV   DATE         ISSUE
A
30 JAN 26
Design review
B
27 FEB 26
Approved design
THIRD FLOOR PLAN
Telecom device layout
Scale: 1 in. = 30 ft (11 x 17)
Drawn: A. Olson
Approved: K. Gutierrez
T-103
STAIR
ELEC
ELEV
RESTROOMS
STORAGE
LINEN
IDF-3
301
MED ROOM
302
CARE STATION
317
LIBRARY
318
STORAGE
303
APT
304
APT
305
APT
306
APT
307
APT
308
APT
309
APT
310
APT
311
APT
312
APT
313
APT
314
APT
315
APT
316
APT
319
APT
320
APT
321
APT
322
APT
323
APT
324
APT
325
APT
326
APT
327
APT
328
APT
329
APT
330
APT
331
APT
332
APT
2
-1
2
-1
2
-2
2
-3
A -4
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
A -1
2
-2
2
-3
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
W -1
A
3C-1
A
3C-2
A
3C-3
A
3C-4
C
3C-5
C
3C-6
C
3C-7
60'-0"
192'-0"  (8 bays at 24'-0")
60'-0"
192'-0"  (8 bays at 24'-0")
PLAN NOTES
1.
Device labels are the last part of the outlet ID. Example: -2 in
room 302 is outlet 302-2. Corridor devices carry the full ID.
2.
J-hook pathway, east run: 240 ft from the telecom room to the east
stair. South run: 220 ft from the corridor tee to the south stair.
3.
All devices on this floor home-run to IDF-3.
4.
Room 318 is resident storage. No devices.
5.
No outdoor telecom work in this project.
LEGEND
W
Wall-plate access point (1 cable)
A
Ceiling access point (1 cable)
2
Data outlet (2 cables)
1
Single outlet (1 cable)
C
Existing camera (1 cable)
N
0
30
60 ft

--- page 5 of 5 ---
LARKMERE
SENIOR LIVING
Network Engineering
Portland, Oregon
PROJECT NET-26-014
Network and Wi-Fi Refresh
Larkmere at Johnson Creek
Assisted living, 3 stories, 70 units
SE Portland, Oregon
REV   DATE         ISSUE
A
30 JAN 26
Design review
B
27 FEB 26
Approved design
RISER AND RACKS
Riser, uplinks, elevations
Scale: None
Drawn: A. Olson
Approved: K. Gutierrez
T-501
RISER DIAGRAM
IDF-3
Third floor
IDF-2
Second floor
MDF-1
First floor
F-01  12-str OS2
MDF-1 to IDF-2, order 75 ft
F-02  12-str OS2
MDF-1 to IDF-3, order 90 ft
1.
Order lengths include vertical rise, rack entry and 15 ft of slack at each
end.
2.
Two (E) 4 in. riser sleeves at each floor slab (second and third floors). Use
both at each slab, then reseal: 4 sleeves in all.
UPLINK DIAGRAM
IDF-2 access stack
2 x A548MP
IDF-3 access stack
2 x A548MP
Core A
MDF-1
Core B
MDF-1
MDF-1 access stack
2 x A548MP
10G over OS2 fiber (one LR transceiver and one 2 m LC patch cord at each end)
10G direct-attach cable, 3 m, inside MDF-1
(E) WAN routers stay in the MDF-1 rack and connect to both cores with (E) copper cords.
RACK ELEVATIONS
(front; new equipment shaded; not all rack units shown)
MDF-1   (E) 4-post rack
(E) WAN routers
Fiber enclosure, 2 cassettes
48-port patch panel
Horizontal manager
48-port patch panel
Horizontal manager
48-port patch panel
Horizontal manager
Access switch A548MP
Access switch A548MP
Core switch A
Core switch B
open
UPS 3 kVA
IDF-2   (N) 4-post rack, 2 (N) vertical managers
Fiber enclosure, 1 cassette
48-port patch panel
Horizontal manager
48-port patch panel
Horizontal manager
Access switch A548MP
Access switch A548MP
open
UPS 3 kVA
IDF-3   (N) 4-post rack, 2 (N) vertical managers
Fiber enclosure, 1 cassette
48-port patch panel
Horizontal manager
48-port patch panel
Horizontal manager
Access switch A548MP
Access switch A548MP
open
UPS 3 kVA
MAJOR EQUIPMENT BY ROOM
Item
MDF-1
IDF-2
IDF-3
Core switch C9024X
2
-
-
Access switch A548MP
2
2
2
UPS, 3 kVA
1
1
1
Fiber enclosure, 1U
1
1
1
LC splice cassette, 12 fiber
2
1
1
Patch panel, 48-port, 2U
3
2
2
Horizontal manager, 2U
3
2
2
Rack, 4-post, 45U
(E)
1
1
Vertical manager, 45U
(E)
2
2
Pathway device, 4 in.
2
2
2
1. (E) wall cabinets in IDF-2 and IDF-3 stay in
service until cutover. New racks stand beside
them.
2. Optics, stack cables, cords and second power
supplies are not listed here. See T-001 and the
uplink diagram.
```

## NET-26-014\_Outlet\_Schedule\_RevB.xlsx

[Open the file](inputs/NET-26-014_Outlet_Schedule_RevB.xlsx) · Excel workbook, 14 KB

**Sheet: Outlet Schedule**

| NET-26-014  Outlet schedule, Revision B |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Larkmere at Johnson Creek. Issued 27 February 2026 with design package Rev B. |   |   |   |   |   |   |   |   |   |   |
| Route length is the measured path from the rack to the point above the outlet, in feet, for one cable. It does not include drops or slack. |   |   |   |   |   |   |   |   |   |   |
| Outlet ID | Floor | Room | Room name | Type | Cables | Telecom room | Route length (ft) | Condition code | Box | Remarks |
| 101-1 | 1 | 101 | Lobby / Reception | DO2 | 2 | MDF-1 | 81 | B | NEW | Reception desk |
| 101-2 | 1 | 101 | Lobby / Reception | DO2 | 2 | MDF-1 | 88 | B | NEW | Reception desk |
| 101-3 | 1 | 101 | Lobby / Reception | WAP | 1 | MDF-1 | 88 | B | n/a |   |
| 101-4 | 1 | 101 | Lobby / Reception | CAM | 1 | MDF-1 | 117 | B | n/a | Main entry; existing camera |
| 102-1 | 1 | 102 | Dining Room | WAP | 1 | MDF-1 | 81 | B | n/a |   |
| 102-2 | 1 | 102 | Dining Room | WAP | 1 | MDF-1 | 121 | B | n/a |   |
| 102-3 | 1 | 102 | Dining Room | DO2 | 2 | MDF-1 | 80 | B | NEW | POS |
| 102-4 | 1 | 102 | Dining Room | DO2 | 2 | MDF-1 | 143 | B | NEW | POS |
| 105-1 | 1 | 105 | Executive Director | DO2 | 2 | MDF-1 | 128 | A | EX |   |
| 105-2 | 1 | 105 | Executive Director | DO2 | 2 | MDF-1 | 141 | A | NEW |   |
| 107-1 | 1 | 107 | Business Office | DO2 | 2 | MDF-1 | 152 | A | EX |   |
| 107-2 | 1 | 107 | Business Office | DO2 | 2 | MDF-1 | 160 | A | EX | Copier |
| 107-3 | 1 | 107 | Business Office | DO2 | 2 | MDF-1 | 168 | A | NEW |   |
| 107-4 | 1 | 107 | Business Office | WAP | 1 | MDF-1 | 147 | A | n/a |   |
| 108-1 | 1 | 108 | Kitchen | WAP | 1 | MDF-1 | 157 | A | n/a |   |
| 108-2 | 1 | 108 | Kitchen | DO2 | 2 | MDF-1 | 154 | A | NEW | Chef office |
| 108-3 | 1 | 108 | Kitchen | DO1 | 1 | MDF-1 | 161 | A | EX | Wall phone |
| 108-4 | 1 | 108 | Kitchen | CAM | 1 | MDF-1 | 193 | A | n/a | Dock door; existing camera |
| 109-1 | 1 | 109 | Admissions | DO2 | 2 | MDF-1 | 176 | A | EX |   |
| 109-2 | 1 | 109 | Admissions | DO2 | 2 | MDF-1 | 189 | A | EX |   |
| 111-1 | 1 | 111 | Apartment | WP | 1 | MDF-1 | 207 | C | EX |   |
| 112-1 | 1 | 112 | Apartment | WP | 1 | MDF-1 | 207 | C | EX |   |
| 113-1 | 1 | 113 | Apartment | WP | 1 | MDF-1 | 231 | C | EX |   |
| 114-1 | 1 | 114 | Apartment | WP | 1 | MDF-1 | 231 | C | EX |   |
| 115-1 | 1 | 115 | Apartment | WP | 1 | MDF-1 | 255 | C | EX |   |
| 116-1 | 1 | 116 | Apartment | WP | 1 | MDF-1 | 255 | C | EX |   |
| 117-1 | 1 | 117 | Activity Room | WAP | 1 | MDF-1 | 79 | B | n/a |   |
| 117-2 | 1 | 117 | Activity Room | DO2 | 2 | MDF-1 | 81 | B | NEW | TV wall |
| 117-3 | 1 | 117 | Activity Room | DO2 | 2 | MDF-1 | 95 | B | NEW |   |
| 118-1 | 1 | 118 | Chapel | DO2 | 2 | MDF-1 | 88 | B | NEW | A/V cabinet |
| 119-1 | 1 | 119 | Wellness Clinic | DO2 | 2 | MDF-1 | 102 | A | EX |   |
| 119-2 | 1 | 119 | Wellness Clinic | DO2 | 2 | MDF-1 | 111 | A | EX |   |
| 119-3 | 1 | 119 | Wellness Clinic | DO2 | 2 | MDF-1 | 119 | A | NEW | Exam |
| 119-4 | 1 | 119 | Wellness Clinic | WAP | 1 | MDF-1 | 99 | A | n/a |   |
| 120-1 | 1 | 120 | Therapy | DO2 | 2 | MDF-1 | 104 | A | EX |   |
| 120-2 | 1 | 120 | Therapy | DO2 | 2 | MDF-1 | 118 | A | NEW |   |
| 120-3 | 1 | 120 | Therapy | WAP | 1 | MDF-1 | 99 | A | n/a |   |
| 121-1 | 1 | 121 | Salon | DO2 | 2 | MDF-1 | 135 | A | NEW |   |
| 122-1 | 1 | 122 | Staff Lounge | DO2 | 2 | MDF-1 | 130 | A | EX |   |
| 122-2 | 1 | 122 | Staff Lounge | DO1 | 1 | MDF-1 | 125 | A | EX | Time clock |
| 123-1 | 1 | 123 | Maintenance | DO2 | 2 | MDF-1 | 159 | A | EX | BAS workstation |
| 124-1 | 1 | 124 | Training Room | DO2 | 2 | MDF-1 | 152 | A | NEW |   |
| 124-2 | 1 | 124 | Training Room | DO2 | 2 | MDF-1 | 166 | A | NEW |   |
| 124-3 | 1 | 124 | Training Room | WAP | 1 | MDF-1 | 147 | A | n/a |   |
| 125-1 | 1 | 125 | Apartment | WP | 1 | MDF-1 | 183 | C | EX |   |
| 126-1 | 1 | 126 | Apartment | WP | 1 | MDF-1 | 183 | C | EX |   |
| 127-1 | 1 | 127 | Apartment | WP | 1 | MDF-1 | 207 | C | EX |   |
| 128-1 | 1 | 128 | Apartment | WP | 1 | MDF-1 | 207 | C | EX |   |
| 129-1 | 1 | 129 | Apartment | WP | 1 | MDF-1 | 231 | C | EX |   |
| 130-1 | 1 | 130 | Apartment | WP | 1 | MDF-1 | 231 | C | EX |   |
| 131-1 | 1 | 131 | Apartment | WP | 1 | MDF-1 | 255 | C | EX |   |
| 132-1 | 1 | 132 | Apartment | WP | 1 | MDF-1 | 255 | C | EX |   |
| 1C-1 | 1 | 1C | Corridor | WAP | 1 | MDF-1 | 98 | A | n/a |   |
| 1C-2 | 1 | 1C | Corridor | WAP | 1 | MDF-1 | 194 | A | n/a |   |
| 1C-3 | 1 | 1C | Corridor | WAP | 1 | MDF-1 | 98 | A | n/a |   |
| 1C-4 | 1 | 1C | Corridor | WAP | 1 | MDF-1 | 194 | A | n/a |   |

… (90 more rows in the original file)

**Sheet: Codes**

| Column | Code | Meaning |
|---|---|---|
| Type | WP | Wall-plate access point in an apartment |
| Type | WAP | Ceiling access point |
| Type | DO2 | Data outlet, two cables |
| Type | DO1 | Single outlet, one cable (wall phone, time clock, kiosk) |
| Type | CAM | Existing camera, re-cabled |
| Condition | A | Lay-in ceiling, staff area, corridor or vacant unit |
| Condition | B | Hard gypsum ceiling with access panels |
| Condition | C | Occupied apartment |
| Box | EX | Existing single-gang box, reuse |
| Box | NEW | New cut-in bracket needed |
| Box | n/a | Ceiling or soffit device, no box |

## Northway\_Quote\_Q-88314.xlsx

[Open the file](inputs/Northway_Quote_Q-88314.xlsx) · Excel workbook, 9 KB

**Sheet: Quote Q-88314**

| NORTHWAY DATACOM SUPPLY |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quote | Q-88314 |   |   |   |   |   |   |
| Date | 2026-03-04 |   |   |   |   |   |   |
| Valid through | 2026-04-30 |   |   |   |   |   |   |
| Customer | Larkmere Senior Living, account 40177 |   |   |   |   |   |   |
| Attention | Kathryn Gutierrez, Network Engineering |   |   |   |   |   |   |
| Ship to | Larkmere at Johnson Creek, SE Portland, OR (active equipment to the Larkmere Network Lab, Portland) |   |   |   |   |   |   |
| Project | NET-26-014 |   |   |   |   |   |   |
| Prepared by | Astrid Snyder, National Accounts |   |   |   |   |   |   |
| Unit prices for estimating. Quantities to be set by the customer at order. |   |   |   |   |   |   |   |
| Part number | Manufacturer | Description | Unit | Units per pack | Net price (USD) | Lead time | Notes |
| A. COPPER CABLING |   |   |   |   |   |   |   |
| CV-6AP-BL-1K | Corvane | Cable, Cat6A U/UTP, 4-pair, 23 AWG, plenum (CMP), blue, 1,000 ft reel | RL | 1000 | 548 | 2 wk |   |
| CV-6AP-WH-1K | Corvane | Cable, Cat6A U/UTP, 4-pair, 23 AWG, plenum (CMP), white, 1,000 ft reel | RL | 1000 | 548 | 2 wk |   |
| CV-6AR-BL-1K | Corvane | Cable, Cat6A U/UTP, 4-pair, 23 AWG, riser (CMR), blue, 1,000 ft reel | RL | 1000 | 412 | 2 wk |   |
| CV-6P-BL-1K | Corvane | Cable, Cat6 UTP, 4-pair, 23 AWG, plenum (CMP), blue, 1,000 ft box | BX | 1000 | 371 | In stock |   |
| CV-J6A-BL-24 | Corvane | Jack, Cat6A RJ45 tool-less, blue, 24/pk | PK | 24 | 259.2 | In stock | Fits all Corvane panels and plates |
| CV-P6A-FT-10 | Corvane | Plug, Cat6A field-terminable (MPTL), 10/pk | PK | 10 | 139.5 | In stock |   |
| CV-PP48-2U | Corvane | Patch panel, 48-port, unloaded, 2U, flat | EA | 1 | 68.4 | In stock | Jacks ordered separately |
| CV-PP24-1U | Corvane | Patch panel, 24-port, unloaded, 1U, flat | EA | 1 | 41.75 | In stock | Jacks ordered separately |
| CV-FP1-SS-WP | Corvane | Wall-phone plate, stainless, 1-port, with mounting studs | EA | 1 | 7.85 | In stock |   |
| CV-FP2-WH-10 | Corvane | Faceplate, single-gang, 2-port, white, 10/pk | PK | 10 | 18.6 | In stock |   |
| CV-LVB-1G-10 | Corvane | Low-voltage mounting bracket, single-gang, cut-in, 10/pk | PK | 10 | 22.9 | In stock |   |
| CV-PC6A-05-BL | Corvane | Patch cord, Cat6A, 28 AWG, 5 ft, blue | EA | 1 | 7.35 | In stock |   |
| CV-PC6A-10-BL | Corvane | Patch cord, Cat6A, 28 AWG, 10 ft, blue | EA | 1 | 9.8 | In stock |   |
| CV-HM2U | Corvane | Horizontal cable manager, 2U, with cover | EA | 1 | 46.2 | In stock |   |
| B. FIBER |   |   |   |   |   |   |   |
| BL-OS2P-12 | Brightlane | Fiber cable, 12-strand OS2 singlemode, tight-buffered, plenum (OFNP) | FT | 1 | 1.32 | 1 wk | Cut to length, 50 ft minimum per cut |
| BL-OM4P-12 | Brightlane | Fiber cable, 12-strand OM4 multimode, tight-buffered, plenum (OFNP) | FT | 1 | 1.88 | 1 wk | Cut to length, 50 ft minimum per cut |
| BL-ENC-1U | Brightlane | Rack-mount fiber enclosure, 1U, holds 3 cassettes | EA | 1 | 164 | 1 wk |   |
| BL-SC12-LCS | Brightlane | Splice cassette, 12-fiber, LC/UPC OS2, with pigtails and sleeves | EA | 1 | 118.5 | 1 wk |   |
| BL-SC12-LCM | Brightlane | Splice cassette, 12-fiber, LC/UPC OM4, with pigtails and sleeves | EA | 1 | 124 | 1 wk |   |
| BL-LCD-S-2M | Brightlane | Fiber patch cord, LC-LC duplex, OS2, 2 m | EA | 1 | 14.6 | In stock |   |
| C. PATHWAY, RACK AND POWER |   |   |   |   |   |   |   |
| RH-JH4-25 | Redhawk | J-hook, 4 in., plenum-rated, with beam/rod clip, 25/bx | BX | 25 | 143.75 | In stock |   |
| RH-JH2-25 | Redhawk | J-hook, 2 in., plenum-rated, with beam/rod clip, 25/bx | BX | 25 | 81.25 | In stock |   |
| SG-FRP-4 | Stangard | Fire-rated cable pathway device, 4 in. square, with plates | EA | 1 | 238 | 1 wk | UL-listed system, 1- and 2-hr walls |
| SG-PUT-STK | Stangard | Firestop putty, stick | EA | 1 | 19.4 | In stock | Allow one stick per 10 sleeves |
| RH-R4-45U | Redhawk | Rack, 4-post open frame, 45U, black, with bonding kit | EA | 1 | 512 | 2 wk |   |
| RH-VM-45U | Redhawk | Vertical cable manager, 6 in., 45U, single | EA | 1 | 236 | 2 wk |   |
| VO-3KRT | Voltane | UPS, 3 kVA rack/tower, 120 V L5-30P, 3U, with network card | EA | 1 | 2385 | 2 wk | Includes rail kit |
| D. ACTIVE EQUIPMENT (Larkmere national agreement NA-2291 pricing) |   |   |   |   |   |   |   |
| HN-C9024X | Halden | Core switch, 24 x 10G SFP+, dual power supplies | EA | 1 | 11460 | 6 wk | Ships with both power supplies |
| HN-A548MP | Halden | Access switch, 48-port multigig PoE++, 4 x 10G SFP+ | EA | 1 | 6280 | 6 wk | Ships with one power supply and one stack cable |
| HN-PS1100 | Halden | Power supply, 1,100 W AC, for A548MP | EA | 1 | 845 | 6 wk |   |
| HN-STK-1M | Halden | Stack cable, 1 m, spare | EA | 1 | 165 | 2 wk |   |
| HN-SFP10-LR | Halden | Transceiver, 10GBASE-LR SFP+, LC, singlemode | EA | 1 | 412 | 2 wk |   |
| HN-SFP10-SR | Halden | Transceiver, 10GBASE-SR SFP+, LC, multimode | EA | 1 | 268 | 2 wk |   |
| HN-DAC10-3M | Halden | Direct-attach cable, 10G SFP+, 3 m | EA | 1 | 72 | 2 wk |   |
| HN-W635 | Halden | Access point, wall-plate, Wi-Fi 6E, 4-port | EA | 1 | 342 | 4 wk | Single-gang bracket included |
| HN-AP655 | Halden | Access point, ceiling, Wi-Fi 6E, tri-radio | EA | 1 | 868 | 4 wk | Order mount separately |
| HN-MNT-U | Halden | Mount, AP655, universal (T-bar or hard-lid) | EA | 1 | 24 | In stock |   |
| HN-LIC-AP-3Y | Halden | License, cloud management, per access point, 3-year | EA | 1 | 158 | E-delivery |   |
| HN-LIC-SW-3Y | Halden | License, cloud management, per switch, 3-year | EA | 1 | 612 | E-delivery | Core and access |
| Terms |   |   |   |   |   |   |   |
| Net 30. Sold in full packs, reels and boxes only. Unopened packs may be returned within 60 days. |   |   |   |   |   |   |   |
| Standard ground freight to Oregon is included on orders over \$10,000. |   |   |   |   |   |   |   |
| Oregon has no sales tax. None is charged. |   |   |   |   |   |   |   |
| Lead time is in calendar weeks from receipt of purchase order. "In stock" ships from the Portland branch within 3 business days. |   |   |   |   |   |   |   |

## Site\_Walk\_Notes\_2026-02-19.docx

[Open the file](inputs/Site_Walk_Notes_2026-02-19.docx) · Word document, 38 KB

| Item      | Detail                                                                      |
|-----------|-----------------------------------------------------------------------------|
| Date      | Thursday, 19 February 2026, 9:30 to 13:00                                   |
| Walked by | Gerald Marquez (Field Services), Jack Tucker (Tabor Communications Cabling) |
| Met with  | Donna Singh, Executive Director; Sandra Sorensen, Maintenance               |
| Notes by  | Gerald Marquez                                                              |

#### Access and hours

- Contractor on the floors Monday to Friday, 9:00 to 16:30. Quiet hours and meals rule out earlier or later work. No weekends.

- Donna will hand over up to 6 occupied apartments per day, with 48 hours’ notice to each family. 69 apartments are occupied. Unit 204 is the model and can be done any day.

- Each apartment is to be entered on one day only. Pull, terminate, reseal and hang the access point in the same visit.

- No contractor on site on Friday, 8 May (Mother’s Day tea) or Monday, 25 May (Memorial Day).

- Cutovers on Tuesday, Wednesday or Thursday nights only, 22:00 to 04:00. The night nurse needs the nurse call console checked before we leave.

- Staff escort for apartments comes from the community at no charge to the project.

#### Conditions found

- Ceilings are lay-in tile at 8 ft 6 in. in corridors and staff rooms. Lobby, dining, activity, chapel, lounge and library are gypsum with access panels. Codes are in the outlet schedule. Ladders are enough, no lift.

- Apartments each have one single-gang box at the TV wall with a clear stub to the ceiling and a 1 in. sleeve to the corridor. Opened 12 units across all floors and all 12 were usable.

- Each of the 70 apartments still has two dead Cat5e cables from the old phone system (140 in total), disconnected in 2019. These come out. The state fire marshal’s deputy has asked about them.

- Cat5e to staff and common areas is live and stays until after cutover. Maintenance will take it out later under a facilities work order, not this project.

- Old J-hooks are overloaded and will not be reused. Leave them for Maintenance.

- Riser sleeves have room. MDF-1 rack has the space shown in the design. UPS receptacles are in and tested.

- 2017 asbestos survey on file: none in the ceilings or corridor walls.

#### Storage and deliveries

- Sandra has a locked storage room on the first floor (near the dock) for cable, racks and access points.

- Dock hours 7:00 to 14:00. Switches go to the Portland lab first.

- Parking for two contractor vehicles behind the building. No charge.

#### Contractor

- Jack can give us a crew of three from Monday, 20 April, for as long as the job runs, if he has the purchase order by 30 March.

- Tabor pulls the City of Portland limited energy permit under its own license.

## Tabor\_Rate\_Schedule\_2026.pdf

[Open the file](inputs/Tabor_Rate_Schedule_2026.pdf) · PDF, 3 KB

```
Tabor Communications Cabling, Inc.
Portland, Oregon. Limited energy electrical contractor.
Exhibit B: 2026 time and materials rates
Customer: Larkmere Senior Living. Master service agreement MSA 2023-117. Effective 1 January to 31
December 2026.
Classification
Straight time, per hour
After hours, per hour
Lead technician (LE license)
$121.50
$182.25
Technician (LE license)
$98.00
$147.00
Apprentice
$71.00
$106.50
Other charges
Rate
Service vehicle with hand tools and ladders
$85.00 per crew-day. Not charged for cutover standby.
Copper certification tester, fusion splicer, fiber
test set
Included in labor rates
City of Portland limited energy permit
At cost, no markup. For a three-story building of this
size, carry $640.00
Scissor lift
$310.00 per day, when ordered by customer
Materials bought by Tabor
Cost plus 12%. No markup on owner-furnished
materials
Disposal of removed cable
No charge. Tabor keeps the scrap value
Terms
1. Straight time is Monday to Friday, 6:00 to 18:00. Work outside these hours, or on a weekend or holiday, is
after hours.
2. Crew labor is billed as a full 8-hour day, shop to shop, for each person on each scheduled day.
3. After-hours calls have a 4-hour minimum.
4. Rates include wages, benefits, insurance and overhead.
5. Work is done by technicians who hold an Oregon limited energy license, or by apprentices under their
supervision.
Jack Tucker, Estimating and Project Management
Issued 15 December 2025
```
