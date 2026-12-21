# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ES-14\_dock\_door\_plans\_rev6.docx

[Open the file](inputs/ES-14_dock_door_plans_rev6.docx) · Word document, 39 KB

#### ES-14 Dock Door Plans, Breakbulk Terminals

##### 1. When this applies

Redo the door plan whenever a load plan adds or drops a load point, or changes the number of doors a load point needs. The aim of a door plan is the least forklift travel per night that meets the door rules in section 4.

##### 2. Freight data

- Use at least four weeks of dock moves from the terminal. Average over the nights worked.

- One row is one bill on one inbound trailer. HU is handling units (pallets, crates, drums on a skid). Every HU is one forklift trip.

- INB_TYPE: PD is a city pickup trailer, stripped at the P&D strip. LH is an inbound linehaul trailer, stripped at the linehaul strip.

- STAT: C is moved across the dock. V is a voided bill. H is headload, freight that stays on its trailer and goes back out with it. Only C counts as dock travel.

- Route each bill from DEST to its load point with the load plan being studied.

##### 3. Travel

- Distance between two doors is measured center to center, square to the building. For doors on the same side, take the difference in X and add 40 ft (20 ft out to the aisle and 20 ft back). For doors on opposite sides, take the difference in X and add 80 ft.

- Example: door 10 to door 15 is 60 + 40 = 100 ft. Door 10 to door 71, directly across, is 0 + 80 = 80 ft.

- Freight of one inbound type comes off all of that type's strip doors evenly. A load point with two doors takes half its freight at each.

- Forklifts run loaded out and empty back. Use 300 ft per minute both ways. Pick-up and set-down time does not change with the door plan, so leave it out. Report feet per night as round trip.

- To compare two plans, run the same freight through both, each with its own load plan and its own strip doors.

##### 4. Door rules

| Rule                  | Requirement                                                                                                                                                       |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1 Load points       | Each load point gets the number of doors shown in the load plan. Two-door load points use neighboring doors on the same side.                                     |
| 4.2 Strip groups      | P&D strip and linehaul strip are separate groups. Each is either one unbroken run of doors on one side, or two equal runs directly across from each other.        |
| 4.3 Trailer length    | 53' vans load only at doors that take a 53' van. 28' pups can load anywhere. City pickup trailers are pups. The linehaul strip takes both, so it needs 53' doors. |
| 4.4 Winter freight    | From 11/01 to 3/31, load points marked PFF load in the heated bay. Other loads, and strip, may use heated doors that are left over.                               |
| 4.5 Heavy load points | Two different load points that each average 45 HU or more a night do not sit in neighboring doors on the same side.                                               |
| 4.6 Reserved doors    | Reserved doors are not assigned. A reserved door breaks a run.                                                                                                    |
| 4.7 Open doors        | Leave at least two doors open for overflow. Any usable doors will do.                                                                                             |

##### 5. Revision history

- Rev 6, 03/17/2025. Heavy load point rule set at 45 HU (was 60).

- Rev 5, 10/02/2023. Forklift speed changed from 350 to 300 ft per minute after time study at CHI and MSP.

- Rev 4, 11/12/2021. Added headload status.

## MSP\_dock\_layout\_A-101.pdf

[Open the file](inputs/MSP_dock_layout_A-101.pdf) · PDF, 5 KB

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
FORKLIFT AISLE C.L.
FORKLIFT AISLE C.L.
HEATED BAY
Doors 1-8 and 73-80
PLASTIC CURTAIN
YARD
RAMP
OS&D
CAGE
BATT.
CHG.
COMP-
ACTOR
Apron 70 ft. 28' pups only.
Doors 35-40
Apron 70 ft, rail spur. 28' pups.
Doors 41-46
NORTH APRON 130 ft. 53' vans.
SOUTH APRON 130 ft. 53' vans.
480'-0"  (40 doors at 12'-0" centers each side)
96'-0"
72'-0"
80'-0"
N
NOTES
1. First door center is 6'-0" from the inside face of the west wall, then every 12'-0".
2. Doors run 1 to 40 west to east on the north side and 41 to 80 east to west on the south side.
3. Door 41 is directly across from door 40, and door 80 is directly across from door 1.
4. Shaded doors (24, 40, 57, 80) are reserved and take no trailer.
5. Aisle center lines are 20'-0" in from each dock face.
6. Columns at 48'-0" on the building center line.
HALVORSEN MOTOR FREIGHT, INC.  -  FACILITIES
MSP Breakbulk Terminal, Minneapolis MN  -  Dock Layout
Drawing: A-101   Rev D
Scale: 1 in = 32.7 ft
Date: 05/06/2024
Sheet 1 of 1
```

## MSP\_dock\_moves\_0914-1009.csv

[Open the file](inputs/MSP_dock_moves_0914-1009.csv) · CSV table, 481 KB

| SHIFT\_DT | PRO | INB\_TRLR | INB\_TYPE | ORIG | DEST | HU | WGT\_LB | HAZMAT | STAT |
|---|---|---|---|---|---|---|---|---|---|
| 09/14/2026 | 418203120 | P28088 | PD | MSP | WIL | 3 | 2851 |   | C |
| 09/14/2026 | 418203139 | L53877 | LH | STL | RHI | 6 | 5129 |   | H |
| 09/14/2026 | 418203142 | P28378 | PD | MSP | FOD | 2 | 812 |   | C |
| 09/14/2026 | 418203144 | P28764 | PD | MSP | SUX | 4 | 3123 |   | C |
| 09/14/2026 | 418203147 | P28098 | PD | MSP | PIT | 3 | 1468 |   | C |
| 09/14/2026 | 418203154 | P28474 | PD | MSP | STL | 1 | 977 |   | C |
| 09/14/2026 | 418203155 | P28134 | PD | MSP | DET | 2 | 746 |   | C |
| 09/14/2026 | 418203162 | P28422 | PD | MSP | OMA | 1 | 332 |   | C |
| 09/14/2026 | 418203173 | L53243 | LH | GRB | OMA | 1 | 923 |   | C |
| 09/14/2026 | 418203184 | P28520 | PD | MSP | MCW | 5 | 882 |   | C |
| 09/14/2026 | 418203191 | P28384 | PD | MSP | GRR | 3 | 1640 |   | C |
| 09/14/2026 | 418203192 | P28041 | PD | MSP | RST | 3 | 1672 |   | C |
| 09/14/2026 | 418203193 | L53877 | LH | STL | DET | 2 | 1250 |   | H |
| 09/14/2026 | 418203196 | P28501 | PD | MSP | RHI | 2 | 895 |   | C |
| 09/14/2026 | 418203198 | P28053 | PD | MSP | ATL | 1 | 969 |   | C |
| 09/14/2026 | 418203199 | P28041 | PD | MSP | ATL | 4 | 2102 |   | C |
| 09/14/2026 | 418203218 | P28864 | PD | MSP | MKT | 2 | 840 | Y | C |
| 09/14/2026 | 418203237 | L53711 | LH | DLH | CHI | 5 | 969 |   | H |
| 09/14/2026 | 418203244 | P28400 | PD | MSP | NSH | 3 | 2182 |   | C |
| 09/14/2026 | 418203251 | L53016 | LH | OMA | CTE | 1 | 395 |   | C |
| 09/14/2026 | 418203252 | P28400 | PD | MSP | HIB | 1 | 731 |   | C |
| 09/14/2026 | 418203254 | P28858 | PD | MSP | MEM | 5 | 3394 |   | C |
| 09/14/2026 | 418203257 | P28078 | PD | MSP | FSD | 1 | 566 |   | C |
| 09/14/2026 | 418203260 | P28474 | PD | MSP | FOD | 1 | 995 |   | C |
| 09/14/2026 | 418203271 | P28807 | PD | MSP | FSD | 4 | 2062 |   | C |
| 09/14/2026 | 418203274 | P28637 | PD | MSP | GRB | 1 | 581 |   | C |
| 09/14/2026 | 418203285 | P28422 | PD | MSP | GFK | 1 | 1300 |   | C |
| 09/14/2026 | 418203304 | L53973 | LH | LSE | CTN | 1 | 835 |   | C |
| 09/14/2026 | 418203306 | L53258 | LH | STC | SDF | 1 | 1107 |   | C |
| 09/14/2026 | 418203313 | L53559 | LH | MKE | CTN | 3 | 1369 |   | C |
| 09/14/2026 | 418203315 | P28781 | PD | MSP | IND | 10 | 8217 |   | C |
| 09/14/2026 | 418203326 | P28864 | PD | MSP | MKE | 1 | 639 |   | C |
| 09/14/2026 | 418203345 | P28741 | PD | MSP | GRR | 6 | 5135 |   | C |
| 09/14/2026 | 418203348 | P28053 | PD | MSP | RST | 1 | 663 |   | C |
| 09/14/2026 | 418203367 | P28187 | PD | MSP | TOL | 10 | 5010 |   | C |
| 09/14/2026 | 418203368 | P28741 | PD | MSP | MKE | 1 | 937 |   | C |
| 09/14/2026 | 418203370 | P28933 | PD | MSP | ALO | 3 | 1132 |   | C |
| 09/14/2026 | 418203371 | L53096 | LH | CHI | FSD | 3 | 1793 |   | C |
| 09/14/2026 | 418203378 | P28451 | PD | MSP | PIA | 1 | 462 |   | C |
| 09/14/2026 | 418203381 | P28639 | PD | MSP | CID | 1 | 633 | Y | C |
| 09/14/2026 | 418203383 | L53016 | LH | OMA | RAP | 3 | 1066 |   | C |
| 09/14/2026 | 418203394 | P28244 | PD | MSP | MAD | 1 | 776 |   | C |
| 09/14/2026 | 418203395 | L53243 | LH | GRB | CHI | 1 | 681 |   | C |
| 09/14/2026 | 418203398 | P28637 | PD | MSP | CTN | 5 | 2071 |   | C |
| 09/14/2026 | 418203400 | P28933 | PD | MSP | GRR | 2 | 1515 |   | C |
| 09/14/2026 | 418203401 | P28741 | PD | MSP | DVN | 7 | 6175 |   | C |
| 09/14/2026 | 418203420 | P28310 | PD | MSP | ATL | 4 | 2229 |   | C |
| 09/14/2026 | 418203423 | P28113 | PD | MSP | DET | 1 | 632 |   | C |
| 09/14/2026 | 418203434 | P28544 | PD | MSP | YYZ | 1 | 574 |   | C |
| 09/14/2026 | 418203441 | P28648 | PD | MSP | ATL | 1 | 396 |   | C |
| 09/14/2026 | 418203452 | P28113 | PD | MSP | STL | 3 | 1267 |   | C |
| 09/14/2026 | 418203455 | P28559 | PD | MSP | FAR | 3 | 1609 |   | C |
| 09/14/2026 | 418203462 | L53096 | LH | CHI | CTW | 6 | 3679 |   | C |
| 09/14/2026 | 418203464 | P28906 | PD | MSP | CHI | 8 | 2764 |   | C |
| 09/14/2026 | 418203475 | P28384 | PD | MSP | CHI | 1 | 1072 |   | C |
| 09/14/2026 | 418203486 | P28331 | PD | MSP | DAL | 3 | 889 |   | C |
| 09/14/2026 | 418203487 | P28704 | PD | MSP | RAP | 1 | 677 |   | C |
| 09/14/2026 | 418203494 | P28781 | PD | MSP | ATL | 4 | 3979 |   | C |
| 09/14/2026 | 418203495 | P28218 | PD | MSP | CHI | 1 | 596 |   | C |

… (9,869 more rows in the original file)

## MSP\_door\_master.xlsx

[Open the file](inputs/MSP_door_master.xlsx) · Excel workbook, 9 KB

**Sheet: Doors**

| MSP breakbulk terminal - door master |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Facilities, as of 10/09/2026. X = feet from inside face of west wall to door center. Y = 80 at north dock face, 0 at south dock face. |   |   |   |   |   |   |   |   |   |
| Door | Side | X (ft) | Y (ft) | Leveler | Longest trailer | Heated bay | Status | Assigned now | Remarks |
| 1 | North | 6 | 80 | Mechanical | 53' van | Yes | In service | BIL |   |
| 2 | North | 18 | 80 | Mechanical | 53' van | Yes | In service | RAP |   |
| 3 | North | 30 | 80 | Hydraulic | 53' van | Yes | In service | MOT |   |
| 4 | North | 42 | 80 | Air bag | 53' van | Yes | In service | BIS |   |
| 5 | North | 54 | 80 | Hydraulic | 53' van | Yes | In service | FAR | Seal replaced 8/26 |
| 6 | North | 66 | 80 | Hydraulic | 53' van | Yes | In service | FAR |   |
| 7 | North | 78 | 80 | Hydraulic | 53' van | Yes | In service | GFK |   |
| 8 | North | 90 | 80 | Hydraulic | 53' van | Yes | In service | DLH |   |
| 9 | North | 102 | 80 | Mechanical | 53' van |   | In service | STC |   |
| 10 | North | 114 | 80 | Air bag | 53' van |   | In service | AXN |   |
| 11 | North | 126 | 80 | Hydraulic | 53' van |   | In service | BJI |   |
| 12 | North | 138 | 80 | Air bag | 53' van |   | In service | MKT | Seal replaced 8/26 |
| 13 | North | 150 | 80 | Hydraulic | 53' van |   | In service | RST |   |
| 14 | North | 162 | 80 | Hydraulic | 53' van |   | In service | FSD |   |
| 15 | North | 174 | 80 | Hydraulic | 53' van |   | In service | ABR |   |
| 16 | North | 186 | 80 | Hydraulic | 53' van |   | In service | SUX |   |
| 17 | North | 198 | 80 | Air bag | 53' van |   | In service | OMA |   |
| 18 | North | 210 | 80 | Mechanical | 53' van |   | In service | OMA |   |
| 19 | North | 222 | 80 | Hydraulic | 53' van |   | In service | LNK |   |
| 20 | North | 234 | 80 | Air bag | 53' van |   | In service | MCW |   |
| 21 | North | 246 | 80 | Hydraulic | 53' van |   | In service | DSM |   |
| 22 | North | 258 | 80 | Hydraulic | 53' van |   | In service | DSM |   |
| 23 | North | 270 | 80 | Hydraulic | 53' van |   | In service | ALO |   |
| 24 | North | 282 | 80 |   | 53' van |   | Reserved | Dock ramp (yard forklifts) | Ramp, no trailer |
| 25 | North | 294 | 80 | Air bag | 53' van |   | In service | P&amp;D STRIP |   |
| 26 | North | 306 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 27 | North | 318 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 28 | North | 330 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 29 | North | 342 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 30 | North | 354 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 31 | North | 366 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP | Bumper replaced 6/26 |
| 32 | North | 378 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 33 | North | 390 | 80 | Hydraulic | 53' van |   | In service | P&amp;D STRIP |   |
| 34 | North | 402 | 80 | Mechanical | 53' van |   | In service | P&amp;D STRIP |   |
| 35 | North | 414 | 80 | Mechanical | 28' pup |   | In service | P&amp;D STRIP |   |
| 36 | North | 426 | 80 | Hydraulic | 28' pup |   | In service | P&amp;D STRIP |   |
| 37 | North | 438 | 80 | Hydraulic | 28' pup |   | In service | RFD |   |
| 38 | North | 450 | 80 | Hydraulic | 28' pup |   | In service | EAU |   |
| 39 | North | 462 | 80 | Hydraulic | 28' pup |   | In service | LSE |   |
| 40 | North | 474 | 80 |   | 28' pup |   | Reserved | OS&amp;D cage | OS&amp;D cage in front of door |
| 41 | South | 474 | 0 | Air bag | 28' pup |   | In service | AUW |   |
| 42 | South | 462 | 0 | Mechanical | 28' pup |   | In service | OPEN |   |
| 43 | South | 450 | 0 | Hydraulic | 28' pup |   | In service | CTN |   |
| 44 | South | 438 | 0 | Mechanical | 28' pup |   | In service | CTE |   |
| 45 | South | 426 | 0 | Air bag | 28' pup |   | In service | CTS |   |
| 46 | South | 414 | 0 | Hydraulic | 28' pup |   | In service | CTS | Light arm out, WO 88214 |
| 47 | South | 402 | 0 | Hydraulic | 53' van |   | In service | CTW |   |
| 48 | South | 390 | 0 | Mechanical | 53' van |   | In service | CTW |   |
| 49 | South | 378 | 0 | Hydraulic | 53' van |   | In service | CID |   |
| 50 | South | 366 | 0 | Mechanical | 53' van |   | In service | GRB |   |
| 51 | South | 354 | 0 | Mechanical | 53' van |   | In service | MAD |   |
| 52 | South | 342 | 0 | Hydraulic | 53' van |   | In service | CHI |   |
| 53 | South | 330 | 0 | Mechanical | 53' van |   | In service | CHI |   |
| 54 | South | 318 | 0 | Hydraulic | 53' van |   | In service | MKE |   |
| 55 | South | 306 | 0 | Mechanical | 53' van |   | In service | MKE |   |
| 56 | South | 294 | 0 | Mechanical | 53' van |   | In service | MKC |   |
| 57 | South | 282 | 0 |   | 53' van |   | Reserved | Battery charging | Battery charging across door |

… (23 more rows in the original file)

## MSP\_load\_plan\_LP-2026-11.xlsx

[Open the file](inputs/MSP_load_plan_LP-2026-11.xlsx) · Excel workbook, 11 KB

**Sheet: Load points 11-02**

| Halvorsen Motor Freight - Linehaul Planning |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| MSP outbound load plan LP-2026-11, effective Mon 11/02/2026. Issued 10/08/2026, E. Herrera. Replaces LP-2026-05. |   |   |   |   |   |   |   |   |
| Load pt | Name | Type | Equipment | Trailers / night | Doors | Winter freight | Cut | Notes |
| CTE | City east | City | 28' pup | 2 | 1 |   | 05:30 |   |
| CTN | City north | City | 28' pup | 3 | 1 |   | 05:30 |   |
| CTS | City south | City | 28' pup | 4 | 2 |   | 05:30 | Peddle pups, out the gate in the morning. |
| CTW | City west | City | 28' pup | 3 | 2 |   | 05:30 |   |
| ABR | Aberdeen | Direct | 28' pup | 1 | 1 |   | 23:45 | Takes WAT. |
| ALO | Waterloo | Direct | 28' pup | 2 | 1 |   | 00:45 | Takes MCW. |
| AUW | Wausau | Direct | 28' pup | 1 | 1 |   | 01:00 |   |
| BIL | Billings | Direct | 53' van | 1 | 1 | PFF | 21:30 |   |
| BIS | Bismarck | Direct | 53' van | 1 | 1 | PFF | 22:45 |   |
| BJI | Bemidji | Direct | 28' pup | 1 | 1 |   | 00:45 | Takes BRD and WIL, stop-off both. |
| CHI | Chicago | Direct | 53' van | 3 | 2 |   | 23:15 | Third van drops after first cut. |
| CID | Cedar Rapids | Direct | 28' pup | 2 | 1 |   | 00:00 |   |
| CMH | Columbus | Direct | 53' van | 1 | 1 |   | 21:30 | New direct. Was loading via IND. |
| DEN | Denver | Direct | 53' van | 1 | 1 |   | 21:30 | New direct. Was loading via OMA. |
| DET | Detroit | Direct | 53' van | 1 | 1 |   | 21:30 |   |
| DLH | Duluth | Direct | 53' van | 2 | 1 | PFF | 01:30 |   |
| DSM | Des Moines | Direct | 53' van | 2 | 2 |   | 00:30 |   |
| DVN | Davenport | Direct | 53' van | 1 | 1 |   | 23:30 | Takes PIA. |
| EAU | Eau Claire | Direct | 28' pup | 2 | 1 |   | 02:15 |   |
| FAR | Fargo | Direct | 53' van | 2 | 2 | PFF | 00:45 |   |
| FSD | Sioux Falls | Direct | 53' van | 1 | 1 |   | 00:45 |   |
| GFK | Grand Forks | Direct | 28' pup | 1 | 1 | PFF | 23:30 |   |
| GRB | Green Bay | Direct | 53' van | 1 | 1 |   | 00:15 |   |
| GRR | Grand Rapids | Direct | 53' van | 1 | 1 |   | 21:45 |   |
| IND | Indianapolis | Direct | 53' van | 2 | 1 |   | 22:00 | Takes FTW. CMH and CVG come off. |
| LNK | Lincoln | Direct | 28' pup | 1 | 1 |   | 23:15 |   |
| LSE | La Crosse | Direct | 28' pup | 1 | 1 |   | 01:45 |   |
| MAD | Madison | Direct | 53' van | 1 | 1 |   | 00:15 |   |
| MEM | Memphis | Direct | 53' van | 1 | 1 |   | 21:30 | New direct. Was loading via STL. |
| MKC | Kansas City | Direct | 53' van | 2 | 2 |   | 23:00 | Picks up ICT. Now two doors. |
| MKE | Milwaukee | Direct | 53' van | 2 | 2 |   | 23:45 |   |
| MKT | Mankato | Direct | 28' pup | 2 | 1 |   | 02:30 |   |
| MOT | Minot | Direct | 28' pup | 1 | 1 | PFF | 22:15 |   |
| OMA | Omaha | Direct | 53' van | 2 | 2 |   | 23:30 | DEN and ICT come off, GRI comes on. |
| RAP | Rapid City | Direct | 28' pup | 1 | 1 | PFF | 21:45 |   |
| RFD | Rockford | Direct | 28' pup | 1 | 1 |   | 23:30 |   |
| RST | Rochester | Direct | 53' van | 1 | 1 |   | 02:15 |   |
| STC | St Cloud | Direct | 28' pup | 2 | 1 |   | 02:30 | Takes AXN. |
| STL | St Louis | Direct | 53' van | 1 | 1 |   | 22:30 | MEM comes off. Back to one door. |
| SUX | Sioux City | Direct | 28' pup | 1 | 1 |   | 00:15 |   |
| TOL | Toledo/Cleveland | Direct | 53' van | 1 | 1 |   | 21:45 |   |
| DAL | Dallas (Caddo) | Interline | 53' van | 1 | 1 |   | 22:00 | Caddo picks up at our door. |
| INE | Interline East | Interline | 53' van | 1 | 1 |   | 22:30 |   |
| INS | Interline South | Interline | 53' van | 1 | 1 |   | 22:30 |   |
| INW | Interline West | Interline | 53' van | 1 | 1 |   | 22:30 |   |
| Total |   |   |   | 67 | 53 |   |   |   |
| Doors = doors the load needs open at the same time. PFF = protect from freezing, 11/01 to 3/31. |   |   |   |   |   |   |   |   |

**Sheet: Routing**

| Final terminal to load point |   |   |   |   |
|---|---|---|---|---|
| DEST on the bill loads to the load point shown. Covers every DEST code MSP handles, old codes included. |   |   |   |   |
| DEST | Terminal | Load pt now (LP-2026-05) | Load pt 11/02 (LP-2026-11) | Change |
| ABR | Aberdeen SD | ABR | ABR |   |
| ALO | Waterloo IA | ALO | ALO |   |
| ATL | Atlanta GA (interline) | INS | INS |   |
| ATW | Appleton WI | GRB | GRB |   |
| AUW | Wausau WI | AUW | AUW |   |
| AXN | Alexandria MN | AXN | STC | Yes |
| BIL | Billings MT | BIL | BIL |   |
| BIS | Bismarck ND | BIS | BIS |   |
| BJI | Bemidji MN | BJI | BJI |   |
| BRD | Brainerd MN | STC | BJI | Yes |
| CHI | Chicago IL | CHI | CHI |   |
| CID | Cedar Rapids IA | CID | CID |   |
| CLE | Cleveland OH | TOL | TOL |   |
| CMH | Columbus OH | IND | CMH | Yes |
| CTE | Mpls/St Paul city - east | CTE | CTE |   |
| CTN | Mpls/St Paul city - north | CTN | CTN |   |
| CTS | Mpls/St Paul city - south | CTS | CTS |   |
| CTW | Mpls/St Paul city - west | CTW | CTW |   |
| CVG | Cincinnati OH | IND | CMH | Yes |
| DAL | Dallas TX (Caddo Motor Lines) | DAL | DAL |   |
| DEN | Denver CO | OMA | DEN | Yes |
| DET | Detroit MI | DET | DET |   |
| DIK | Dickinson ND | BIS | BIS |   |
| DLH | Duluth MN | DLH | DLH |   |
| DSM | Des Moines IA | DSM | DSM |   |
| DVN | Davenport IA | DVN | DVN |   |
| EAU | Eau Claire WI | EAU | EAU |   |
| FAR | Fargo ND | FAR | FAR |   |
| FOD | Fort Dodge IA | DSM | DSM |   |
| FSD | Sioux Falls SD | FSD | FSD |   |
| FTW | Fort Wayne IN | FTW | IND | Yes |
| GFK | Grand Forks ND | GFK | GFK |   |
| GRB | Green Bay WI | GRB | GRB |   |
| GRI | Grand Island NE | LNK | OMA | Yes |
| GRR | Grand Rapids MI | GRR | GRR |   |
| GYY | Gary IN | CHI | CHI |   |
| HAR | Harrisburg PA (interline) | INE | INE |   |
| HIB | Hibbing MN | DLH | DLH |   |
| ICT | Wichita KS | OMA | MKC | Yes |
| IND | Indianapolis IN | IND | IND |   |
| JMS | Jamestown ND | FAR | FAR |   |
| LNK | Lincoln NE | LNK | LNK |   |
| LSE | La Crosse WI | LSE | LSE |   |
| MAD | Madison WI | MAD | MAD |   |
| MCW | Mason City IA | MCW | ALO | Yes |
| MEM | Memphis TN | STL | MEM | Yes |
| MKC | Kansas City MO | MKC | MKC |   |
| MKE | Milwaukee WI | MKE | MKE |   |
| MKT | Mankato MN | MKT | MKT |   |
| MML | Marshall MN | MKT | MKT |   |
| MOT | Minot ND | MOT | MOT |   |
| NSH | Nashville TN (interline) | INS | INS |   |
| OMA | Omaha NE | OMA | OMA |   |
| PIA | Peoria IL | PIA | DVN | Yes |
| PIT | Pittsburgh PA (interline) | INE | INE |   |
| RAC | Racine WI | MKE | MKE |   |
| RAP | Rapid City SD | RAP | RAP |   |

… (15 more rows in the original file)
