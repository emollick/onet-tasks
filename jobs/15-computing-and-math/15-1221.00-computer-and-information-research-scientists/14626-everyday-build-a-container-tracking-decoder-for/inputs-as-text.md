# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B4\_tag\_data\_notes.docx

[Open the file](inputs/B4_tag_data_notes.docx) · Word document, 38 KB

#### Building 4 tag data: notes for Applied Research

Hector Anderson, Ramp & Hub Systems. Rev 3, Friday July 10, 2026.

##### How the readings are made

Each cool container carries a BLE tag. Fifteen gateways listen. The aggregator averages what each gateway heard from a tag over 15 seconds and writes one row per tag per window, stamped with the time the window starts. GW columns are RSSI in whole dBm. Blank means that gateway did not hear the tag in that window; the gateways drop anything weaker than -92 dBm. If no gateway hears a tag, there is no row at all. That happens mostly on the ramp, behind aircraft and loaders. All times are local.

Reads are noisy. A parked container moves 5 to 10 dB over a few minutes as tugs and people pass, and a loaded ULD beside the tag can hold a gateway down for a minute or so. Tags differ from one another by a dB or two. Both coolers have insulated metal panel walls.

##### Files

| File                               | What it is                                                                                                                                                                             |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| site_config.json                   | Zones with their rectangles and typical stay, door openings between zones, gateway positions. Same content as the drawing. A container can only change zones through a listed opening. |
| B4_zone_plan.pdf                   | Drawing K7-B4-110 Rev C, zones, openings and gateways to scale.                                                                                                                        |
| survey_jun23-24.csv                | Stationary survey. A tag on a dolly at 8 marked spots in each of the 13 zones, 5 minutes a spot.                                                                                       |
| runs_rssi.csv                      | 12 runs with a real container and tug, June 30 to July 2. Same layout as the night file plus run_id.                                                                                   |
| runs_truth.csv                     | Where each run really was. Sean Hart rode along and scanned at every opening. "band" is the cooler assigned for that run.                                                              |
| night_2026-07-08.csv               | Full night shift, July 8 1800 to July 9 0600, the 17 containers on the cool-chain manifest plus the reference tag.                                                                     |
| coolchain_manifest_2026-07-08.xlsx | Tunde Russell's manifest with tag, ULD, assigned cooler and limit.                                                                                                                     |

##### Things to know about the night file

- GW13 (COL cooler) was down for a firmware restart from 01:12:00 to 02:03:00 on July 9. Its column is blank for every tag in that stretch. That is the gateway being off, not the tags being out of range. We log these restarts, so on future nights my team can give the program the gateway and the times in whatever form you pick.

- The aggregator sometimes writes the same row twice when it retries. Exact duplicates can be dropped.

- BT-0001 is the reference tag, strapped to a column on the build-up floor at x 115, y 20. It never moves. It is not freight and does not belong in the visit log.

- One container was re-tagged during the shift. See the manifest remarks. It is one container and one clock.

##### What the dashboard does today

For each window it finds the gateway with the strongest reading and shows that gateway's home zone. Ties go to the lower gateway number. There is no memory from one window to the next, which is why containers appear to jump between zones.

##### Out-of-cooler clock

From cool-chain procedure CC-14: the clock covers a container's whole time on site, first row to last row. Every minute not in the assigned cooler counts. The ante-room counts as out. Where rows are missing, the container is taken to be in the zone of the last row before the gap until the next row. The last row counts for 15 seconds.

##### Bar for changing the dashboard

Agreed with Tunde Russell on June 18, measured on the 12 runs: correct zone in at least 90% of windows overall, and out-of-cooler minutes within 3 minutes of the truth on every run. A window is scored against the zone the container was in at the window start time.

##### Visit log layout

CSV, one row per continuous stay in a zone, sorted by ULD then enter time. Columns: uld, tag_id, zone, enter_ts, exit_ts, minutes. Times as YYYY-MM-DD HH:MM:SS. exit_ts equals the next enter_ts for that container. The re-tagged container carries the tag in use when the stay began.

## B4\_zone\_plan.pdf

[Open the file](inputs/B4_zone_plan.pdf) · PDF, 5 KB

```
D1
D2
D3
D4
D5
D6
D7
D8
D9
D10
D11
D12
D13
D14
RMW
Ramp West (apron, outdoor)
RME
Ramp East (apron, outdoor)
BKD
Breakdown floor
ETV
ETV rack and
transfer lane
BLD
Build-up floor
AIW
Main aisle West
AIE
Main aisle East
DKW
Truck docks West (1-6)
CUS
Customs
exam cage
CRT
CRT cooler
15-25 C
ANT
Cooler
ante-room
COL
COL cooler
2-8 C
DKE
Truck docks East (7-12)
GW01
GW02
GW03
GW04
GW05
GW06
GW07
GW08
GW09
GW10
GW11
GW12
GW13
GW14
GW15
0
45
60
82
92
115
150
-30
0
28
38
70
0
55
75
80
150
N
0
10
20
30
40
50
metres
LEGEND
Opening between zones
BLE gateway
Insulated panel wall
Outdoor zone limit (paint)
KISHWAUKEE AIR CARGO, INC.
RFD Hub, Building 4, Rockford, Illinois
ZONE AND BLE GATEWAY PLAN
Dwg K7-B4-110     Rev C     19 JUN 2026     Sheet 1 of 1
Scale 1:500 at 11 x 17     Drawn: P. Cruz     Checked: H. Anderson
Coordinates in metres from SW inside corner of building. Rev C: GW14 moved to ante-room centre before the June survey.
```

## coolchain\_manifest\_2026-07-08.xlsx

[Open the file](inputs/coolchain_manifest_2026-07-08.xlsx) · Excel workbook, 7 KB

**Sheet: Cool-chain 08JUL**

| Cool-Chain Desk - Container Manifest, night of Wed 08 JUL 2026 (1800-0600) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Limit = max total minutes out of the assigned cooler while on site, from shipper lane agreement. COL = 2-8 C, CRT = 15-25 C. |   |   |   |   |   |   |   |   |   |   |
| Line | Tag | ULD | AWB | Shipper | Commodity | Assigned cooler | Limit (min) | Inbound | Outbound | Remarks |
| 1 | BT-0417 | RKN10296K7 | 971-70016531 | Delmar Biologics | Insulin pens | COL | 90 | K7 248 | Truck, dock 9 |   |
| 2 | BT-0419 | RKN10965K7 | 971-17960725 | Northfield Vaccines | Influenza vaccine, prefilled | COL | 90 | K7 267 | Truck, dock 12 |   |
| 3 | BT-0420 | RKN10328K7 | 971-11591300 | Pell &amp; Hadley Pharma | Tablets, bulk | CRT | 120 | K7 233 | Truck, dock 11 | Customs exam on arrival |
| 4 | BT-0424 | RAP10687K7 | 971-76009780 | Aldine Therapeutics | mAb drug substance | COL | 90 | Truck, dock 3 | K7 333 |   |
| 5 | BT-0425 | RAP10942K7 | 971-46124680 | Ostrander Generics | Capsules | CRT | 120 | Truck, dock 4 | K7 351 |   |
| 6 | BT-0428 / BT-0452 | RAP10215K7 | 971-47034234 | Delmar Biologics | Insulin vials | COL | 60 | Truck, dock 7 | K7 362 | Tag battery died 2336. Re-tagged BT-0452 at 2339, same container. |
| 7 | BT-0429 | RKN10613K7 | 971-58920643 | Corvane Labs | Reagent kits | COL | 90 | K7 266 | Truck, dock 8 |   |
| 8 | BT-0431 | RKN10867K7 | 971-76732611 | Pell &amp; Hadley Pharma | Inhalers | CRT | 120 | K7 250 | Truck, dock 10 |   |
| 9 | BT-0433 | RKN10360K7 | 971-99207463 | Northfield Vaccines | Tdap vaccine | COL | 120 | Truck, dock 6 | K7 366 | Customs exam on arrival |
| 10 | BT-0434 | RAP10418K7 | 971-97124635 | Ostrander Generics | Oral solution | CRT | 120 | Truck, dock 8 | K7 354 |   |
| 11 | BT-0437 | RKN10427K7 | 971-69027663 | Aldine Therapeutics | Infusion biologic | COL | 60 | K7 239 | Truck, dock 11 | Pulled to build-up for load change, returned to cooler |
| 12 | BT-0438 | RKN10558K7 | 971-62828393 | Brightwell Clinical | Trial kits, placebo | CRT | 120 | K7 220 | Truck, dock 2 |   |
| 13 | BT-0440 | RKN10977K7 | 971-49404596 | Brightwell Clinical | Trial kits, arm B | COL | 60 | Truck, dock 12 | K7 340 |   |
| 14 | BT-0441 | RAP10290K7 | 971-61496993 | Pell &amp; Hadley Pharma | Tablets, blister | CRT | 90 | K7 252 | Truck, dock 8 | Outbound truck late |
| 15 | BT-0443 | RAP10824K7 | 971-63988875 | Corvane Labs | Enzyme concentrate | COL | 60 | K7 225 | Truck, dock 8 |   |
| 16 | BT-0446 | RAP10972K7 | 971-91222003 | Ostrander Generics | Topical cream | CRT | 90 | Truck, dock 4 | K7 342 |   |
| 17 | BT-0447 | RKN10772K7 | 971-52411273 | Aldine Therapeutics | mAb drug substance | COL | 60 | K7 217 | Truck, dock 11 |   |

## night\_2026-07-08.csv

[Open the file](inputs/night_2026-07-08.csv) · CSV table, 1.3 MB

| ts | tag\_id | GW01 | GW02 | GW03 | GW04 | GW05 | GW06 | GW07 | GW08 | GW09 | GW10 | GW11 | GW12 | GW13 | GW14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-08 18:00:00 | BT-0001 |   |   |   |   |   | -74 | -77 | -91 | -82 |   |   |   |   |   |
| 2026-07-08 18:00:15 | BT-0001 |   |   |   |   |   | -74 | -79 | -92 | -77 |   |   |   |   |   |
| 2026-07-08 18:00:30 | BT-0001 |   |   |   |   |   | -75 | -71 |   | -78 |   |   |   |   |   |
| 2026-07-08 18:00:45 | BT-0001 |   |   |   |   |   | -78 | -73 | -88 | -76 |   |   |   |   |   |
| 2026-07-08 18:01:00 | BT-0001 |   |   |   |   |   | -85 | -74 | -92 | -74 |   |   |   |   |   |
| 2026-07-08 18:01:15 | BT-0001 |   |   |   | -92 |   | -78 | -77 |   | -80 |   |   |   |   |   |
| 2026-07-08 18:01:30 | BT-0001 |   |   |   |   |   | -78 | -78 |   | -78 |   |   |   |   |   |
| 2026-07-08 18:01:45 | BT-0001 |   |   |   |   |   | -76 | -79 |   | -85 |   |   |   |   |   |
| 2026-07-08 18:02:00 | BT-0001 |   |   |   |   |   | -81 | -74 | -89 | -80 |   |   |   |   |   |
| 2026-07-08 18:02:15 | BT-0001 |   |   |   |   |   | -77 | -72 |   | -86 |   |   |   |   |   |
| 2026-07-08 18:02:30 | BT-0001 |   |   |   |   |   | -80 | -74 | -92 | -79 |   |   |   |   |   |
| 2026-07-08 18:02:45 | BT-0001 |   |   |   |   |   | -75 | -71 |   | -80 |   |   |   |   | -92 |
| 2026-07-08 18:03:00 | BT-0001 |   | -90 |   |   |   | -79 | -80 |   | -84 |   |   |   |   |   |
| 2026-07-08 18:03:15 | BT-0001 |   | -88 |   |   |   | -75 | -83 |   | -80 |   |   |   |   |   |
| 2026-07-08 18:03:30 | BT-0001 |   | -87 |   |   |   | -78 | -84 | -90 | -81 |   |   |   |   | -92 |
| 2026-07-08 18:03:45 | BT-0001 |   | -90 |   |   |   | -78 | -84 | -84 | -77 |   |   |   |   |   |
| 2026-07-08 18:04:00 | BT-0001 |   | -83 |   |   |   |   | -84 | -89 | -79 |   |   |   |   | -91 |
| 2026-07-08 18:04:15 | BT-0001 |   | -86 |   |   |   | -79 | -82 | -89 | -76 |   |   |   |   |   |
| 2026-07-08 18:04:30 | BT-0001 |   | -87 |   |   |   | -72 | -80 | -92 | -84 |   |   |   |   | -88 |
| 2026-07-08 18:04:45 | BT-0001 |   | -82 |   |   |   | -73 | -82 |   | -87 |   |   |   |   | -89 |
| 2026-07-08 18:05:00 | BT-0001 |   | -85 |   |   |   | -74 | -80 | -92 | -85 |   |   |   |   | -92 |
| 2026-07-08 18:05:15 | BT-0001 |   | -78 |   |   |   | -76 | -85 |   | -78 |   |   |   |   |   |
| 2026-07-08 18:05:30 | BT-0001 |   | -81 |   |   |   | -74 | -81 |   | -74 |   |   |   |   |   |
| 2026-07-08 18:05:45 | BT-0001 |   | -79 |   |   |   | -71 | -88 | -92 | -80 |   |   |   |   |   |
| 2026-07-08 18:06:00 | BT-0001 |   | -81 |   |   |   | -70 | -82 |   | -81 |   |   |   |   |   |
| 2026-07-08 18:06:15 | BT-0001 |   | -87 |   |   |   | -78 | -83 |   | -80 |   |   |   |   |   |
| 2026-07-08 18:06:30 | BT-0001 |   | -84 |   |   |   | -67 | -84 |   | -79 |   |   |   |   |   |
| 2026-07-08 18:06:45 | BT-0001 |   | -92 |   |   | -91 | -72 | -83 |   | -84 |   |   |   |   |   |
| 2026-07-08 18:07:00 | BT-0001 |   | -92 |   |   |   | -73 | -75 |   | -83 |   |   |   |   |   |
| 2026-07-08 18:07:15 | BT-0001 |   | -90 |   |   |   | -68 | -74 |   | -79 |   |   |   |   |   |
| 2026-07-08 18:07:30 | BT-0001 |   | -87 |   |   |   | -66 | -70 |   | -80 |   |   |   |   |   |
| 2026-07-08 18:07:45 | BT-0001 |   | -83 |   |   |   | -69 | -76 |   | -82 |   |   |   |   |   |
| 2026-07-08 18:08:00 | BT-0001 |   | -88 |   |   |   | -77 | -73 |   | -82 |   |   |   |   |   |
| 2026-07-08 18:08:15 | BT-0001 |   | -85 |   |   |   | -77 | -69 |   | -82 |   |   |   |   |   |
| 2026-07-08 18:08:30 | BT-0001 |   | -90 |   |   |   | -77 | -68 |   | -80 |   |   |   |   |   |
| 2026-07-08 18:08:45 | BT-0001 |   | -92 |   |   |   | -75 | -74 | -91 | -71 |   |   |   |   |   |
| 2026-07-08 18:09:00 | BT-0001 |   | -88 |   |   | -89 | -74 | -77 |   | -78 |   |   |   |   |   |
| 2026-07-08 18:09:15 | BT-0001 |   | -83 |   |   |   | -76 | -77 |   | -77 |   |   |   |   |   |
| 2026-07-08 18:09:30 | BT-0001 |   | -82 |   |   |   | -77 | -74 |   | -71 |   |   |   |   |   |
| 2026-07-08 18:09:45 | BT-0001 |   | -84 |   |   |   | -87 | -78 |   | -76 |   |   |   |   |   |
| 2026-07-08 18:10:00 | BT-0001 |   | -84 |   |   |   |   |   |   | -73 |   |   |   |   |   |
| 2026-07-08 18:10:15 | BT-0001 |   | -81 |   |   |   | -81 | -85 |   | -71 |   |   |   |   |   |
| 2026-07-08 18:10:30 | BT-0001 |   | -86 |   |   |   | -80 | -80 |   | -73 |   |   |   |   |   |
| 2026-07-08 18:10:45 | BT-0001 |   | -91 |   |   |   | -76 | -87 |   | -68 |   |   |   |   |   |
| 2026-07-08 18:11:00 | BT-0001 |   |   |   |   |   | -77 | -86 |   | -72 |   |   |   |   |   |
| 2026-07-08 18:11:15 | BT-0001 |   | -91 |   |   |   | -85 | -81 | -89 | -78 |   |   |   |   |   |
| 2026-07-08 18:11:30 | BT-0001 |   | -88 |   |   |   | -76 | -79 |   | -73 |   |   |   |   |   |
| 2026-07-08 18:11:45 | BT-0001 |   | -81 |   |   |   |   | -78 |   | -85 |   |   |   |   |   |
| 2026-07-08 18:12:00 | BT-0001 |   | -88 |   |   | -92 | -80 | -79 | -88 | -81 |   |   |   |   |   |
| 2026-07-08 18:12:15 | BT-0001 |   | -90 |   |   | -90 | -79 | -78 | -90 | -79 |   |   |   |   |   |
| 2026-07-08 18:12:15 | BT-0417 | -87 | -89 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-07-08 18:12:30 | BT-0001 |   | -88 |   |   |   | -79 | -79 |   | -70 |   |   |   |   |   |
| 2026-07-08 18:12:30 | BT-0417 | -85 | -85 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-07-08 18:12:45 | BT-0001 |   |   |   |   |   | -78 | -78 |   | -79 |   |   |   |   |   |
| 2026-07-08 18:12:45 | BT-0417 | -83 | -87 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-07-08 18:13:00 | BT-0001 |   |   |   |   |   | -81 | -82 |   | -77 |   |   |   |   |   |
| 2026-07-08 18:13:00 | BT-0417 | -86 | -85 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-07-08 18:13:15 | BT-0001 |   |   |   |   |   | -78 | -79 |   | -74 |   |   |   |   |   |
| 2026-07-08 18:13:15 | BT-0417 | -87 | -88 |   |   |   |   |   |   |   |   |   |   |   |   |

… (26,016 more rows and more columns in the original file)

## runs\_rssi.csv

[Open the file](inputs/runs_rssi.csv) · CSV table, 111 KB

| run\_id | ts | tag\_id | GW01 | GW02 | GW03 | GW04 | GW05 | GW06 | GW07 | GW08 | GW09 | GW10 | GW11 | GW12 | GW13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 2026-06-30 08:20:00 | BT-0411 | -86 | -89 | -87 | -87 |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:20:15 | BT-0411 | -87 |   | -84 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:20:30 | BT-0411 | -87 |   | -87 | -92 |   |   |   | -91 |   |   |   |   |   |
| R01 | 2026-06-30 08:20:45 | BT-0411 | -85 |   | -91 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:21:00 | BT-0411 | -81 |   | -92 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:21:15 | BT-0411 | -81 |   | -88 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:21:30 | BT-0411 | -87 | -92 | -88 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:21:45 | BT-0411 | -86 |   | -91 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:22:00 | BT-0411 | -85 |   |   |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:22:15 | BT-0411 | -85 | -92 | -90 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:22:30 | BT-0411 | -90 |   | -88 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:22:45 | BT-0411 | -88 |   | -89 |   |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:23:00 | BT-0411 | -87 |   | -90 | -89 |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:23:15 | BT-0411 | -87 |   | -88 | -85 |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:23:30 | BT-0411 | -85 |   | -86 | -87 |   |   |   |   |   |   |   |   |   |
| R01 | 2026-06-30 08:23:45 | BT-0411 | -75 |   | -80 | -82 |   |   |   | -90 |   |   |   |   |   |
| R01 | 2026-06-30 08:24:00 | BT-0411 | -79 |   | -76 | -70 | -82 |   |   | -83 |   |   |   |   |   |
| R01 | 2026-06-30 08:24:15 | BT-0411 |   |   | -60 | -76 | -91 | -86 |   | -78 |   |   |   |   |   |
| R01 | 2026-06-30 08:24:30 | BT-0411 |   |   | -73 | -77 | -92 |   |   | -76 | -88 | -85 |   |   |   |
| R01 | 2026-06-30 08:24:45 | BT-0411 |   |   | -67 | -82 |   |   |   | -74 |   | -90 |   |   |   |
| R01 | 2026-06-30 08:25:00 | BT-0411 |   |   | -70 | -83 |   |   |   | -77 |   | -91 |   |   |   |
| R01 | 2026-06-30 08:25:15 | BT-0411 |   |   | -77 | -81 |   |   |   | -74 |   |   |   |   |   |
| R01 | 2026-06-30 08:25:30 | BT-0411 |   |   | -78 | -86 |   |   |   | -74 |   |   |   |   |   |
| R01 | 2026-06-30 08:25:45 | BT-0411 |   |   | -85 | -90 |   |   |   | -75 |   |   |   |   |   |
| R01 | 2026-06-30 08:26:00 | BT-0411 |   |   | -82 | -84 | -91 |   |   | -81 |   |   |   |   |   |
| R01 | 2026-06-30 08:26:15 | BT-0411 |   |   | -80 | -85 |   |   |   | -74 |   |   |   |   |   |
| R01 | 2026-06-30 08:26:30 | BT-0411 |   |   | -77 | -85 |   |   |   | -78 |   |   |   |   |   |
| R01 | 2026-06-30 08:26:45 | BT-0411 |   |   | -73 | -81 |   |   |   | -72 |   |   |   |   |   |
| R01 | 2026-06-30 08:27:00 | BT-0411 |   |   | -75 | -88 |   |   |   | -79 | -92 | -92 |   |   |   |
| R01 | 2026-06-30 08:27:15 | BT-0411 |   |   | -72 | -83 |   |   |   | -84 |   |   |   |   |   |
| R01 | 2026-06-30 08:27:30 | BT-0411 |   |   | -74 |   |   |   |   | -78 |   | -91 |   |   |   |
| R01 | 2026-06-30 08:27:45 | BT-0411 |   |   | -66 | -85 |   |   |   | -83 |   |   |   |   |   |
| R01 | 2026-06-30 08:28:00 | BT-0411 |   |   | -71 | -87 | -89 |   |   | -80 |   |   |   |   |   |
| R01 | 2026-06-30 08:28:15 | BT-0411 |   |   | -72 |   |   |   |   | -81 |   |   |   |   |   |
| R01 | 2026-06-30 08:28:30 | BT-0411 |   |   | -62 |   | -88 |   |   | -77 |   |   |   |   |   |
| R01 | 2026-06-30 08:28:45 | BT-0411 |   |   | -68 | -85 | -90 |   |   | -78 | -92 |   |   |   |   |
| R01 | 2026-06-30 08:29:00 | BT-0411 | -87 |   | -63 | -88 |   |   |   | -83 |   |   |   |   |   |
| R01 | 2026-06-30 08:29:15 | BT-0411 | -89 |   | -74 | -87 |   |   |   | -80 |   | -91 |   |   |   |
| R01 | 2026-06-30 08:29:30 | BT-0411 |   |   | -74 | -88 |   |   |   | -84 |   | -91 |   |   |   |
| R01 | 2026-06-30 08:29:45 | BT-0411 |   |   | -71 | -89 | -91 |   |   | -71 |   | -88 | -90 |   |   |
| R01 | 2026-06-30 08:30:00 | BT-0411 |   |   | -72 | -79 |   |   |   | -64 |   | -86 | -85 |   |   |
| R01 | 2026-06-30 08:30:15 | BT-0411 |   |   | -83 | -84 | -91 |   |   | -59 | -90 | -86 | -82 |   |   |
| R01 | 2026-06-30 08:30:30 | BT-0411 |   |   | -87 | -89 | -86 |   |   | -71 | -90 | -85 | -79 |   |   |
| R01 | 2026-06-30 08:30:45 | BT-0411 |   |   | -86 |   | -82 |   |   | -84 | -82 | -88 |   |   |   |
| R01 | 2026-06-30 08:31:00 | BT-0411 |   |   | -92 |   | -84 | -92 | -92 | -84 | -90 |   |   |   |   |
| R01 | 2026-06-30 08:31:15 | BT-0411 |   |   |   |   | -79 |   |   | -86 | -90 |   |   |   |   |
| R01 | 2026-06-30 08:31:30 | BT-0411 |   |   |   |   | -83 |   |   | -85 |   |   |   |   |   |
| R01 | 2026-06-30 08:31:45 | BT-0411 |   |   | -91 |   |   | -92 |   | -86 | -87 |   |   |   |   |
| R01 | 2026-06-30 08:32:00 | BT-0411 |   |   |   |   |   | -87 |   |   | -92 |   |   |   | -87 |
| R01 | 2026-06-30 08:32:15 | BT-0411 |   |   |   |   |   | -78 |   |   | -90 |   |   | -92 | -91 |
| R01 | 2026-06-30 08:32:30 | BT-0411 |   |   |   |   |   | -92 |   |   |   |   |   | -92 | -86 |
| R01 | 2026-06-30 08:32:45 | BT-0411 |   |   |   |   |   |   |   |   |   |   |   |   | -92 |
| R01 | 2026-06-30 08:33:00 | BT-0411 |   |   |   |   |   |   |   |   |   |   |   |   | -75 |
| R01 | 2026-06-30 08:33:15 | BT-0411 |   |   |   |   |   | -92 |   |   |   |   |   |   | -70 |
| R01 | 2026-06-30 08:33:30 | BT-0411 |   |   |   |   |   | -88 |   |   | -88 |   |   |   | -70 |
| R01 | 2026-06-30 08:33:45 | BT-0411 |   |   |   |   |   |   |   |   | -89 |   |   |   | -70 |
| R01 | 2026-06-30 08:34:00 | BT-0411 |   |   |   |   |   |   |   |   | -86 |   |   |   | -76 |
| R01 | 2026-06-30 08:34:15 | BT-0411 |   |   |   |   |   |   |   |   | -89 |   |   |   | -75 |
| R01 | 2026-06-30 08:34:30 | BT-0411 |   |   |   |   |   | -91 |   |   | -88 |   |   |   | -73 |

… (1,939 more rows and more columns in the original file)

## runs\_truth.csv

[Open the file](inputs/runs_truth.csv) · CSV table, 6 KB

| run\_id | band | seq | zone | enter\_ts | exit\_ts |
|---|---|---|---|---|---|
| R01 | COL | 1 | RMW | 2026-06-30 08:20:00 | 2026-06-30 08:23:58 |
| R01 | COL | 2 | BKD | 2026-06-30 08:23:58 | 2026-06-30 08:30:05 |
| R01 | COL | 3 | AIW | 2026-06-30 08:30:05 | 2026-06-30 08:30:57 |
| R01 | COL | 4 | AIE | 2026-06-30 08:30:57 | 2026-06-30 08:31:52 |
| R01 | COL | 5 | ANT | 2026-06-30 08:31:52 | 2026-06-30 08:32:52 |
| R01 | COL | 6 | COL | 2026-06-30 08:32:52 | 2026-06-30 08:46:50 |
| R01 | COL | 7 | ANT | 2026-06-30 08:46:50 | 2026-06-30 08:47:57 |
| R01 | COL | 8 | AIE | 2026-06-30 08:47:57 | 2026-06-30 08:48:57 |
| R01 | COL | 9 | DKE | 2026-06-30 08:48:57 | 2026-06-30 08:55:44 |
| R02 | CRT | 1 | DKW | 2026-06-30 10:05:00 | 2026-06-30 10:10:55 |
| R02 | CRT | 2 | AIW | 2026-06-30 10:10:55 | 2026-06-30 10:11:57 |
| R02 | CRT | 3 | AIE | 2026-06-30 10:11:57 | 2026-06-30 10:12:40 |
| R02 | CRT | 4 | ANT | 2026-06-30 10:12:40 | 2026-06-30 10:13:45 |
| R02 | CRT | 5 | CRT | 2026-06-30 10:13:45 | 2026-06-30 10:29:16 |
| R02 | CRT | 6 | ANT | 2026-06-30 10:29:16 | 2026-06-30 10:30:20 |
| R02 | CRT | 7 | AIE | 2026-06-30 10:30:20 | 2026-06-30 10:31:11 |
| R02 | CRT | 8 | BLD | 2026-06-30 10:31:11 | 2026-06-30 10:39:56 |
| R02 | CRT | 9 | RME | 2026-06-30 10:39:56 | 2026-06-30 10:44:23 |
| R03 | COL | 1 | RME | 2026-06-30 13:15:00 | 2026-06-30 13:20:32 |
| R03 | COL | 2 | BLD | 2026-06-30 13:20:32 | 2026-06-30 13:26:35 |
| R03 | COL | 3 | AIE | 2026-06-30 13:26:35 | 2026-06-30 13:27:22 |
| R03 | COL | 4 | ANT | 2026-06-30 13:27:22 | 2026-06-30 13:29:29 |
| R03 | COL | 5 | COL | 2026-06-30 13:29:29 | 2026-06-30 13:45:03 |
| R03 | COL | 6 | ANT | 2026-06-30 13:45:03 | 2026-06-30 13:46:40 |
| R03 | COL | 7 | AIE | 2026-06-30 13:46:40 | 2026-06-30 13:47:23 |
| R03 | COL | 8 | BLD | 2026-06-30 13:47:23 | 2026-06-30 13:52:14 |
| R03 | COL | 9 | RME | 2026-06-30 13:52:14 | 2026-06-30 13:55:41 |
| R04 | CRT | 1 | RMW | 2026-06-30 15:00:00 | 2026-06-30 15:03:02 |
| R04 | CRT | 2 | BKD | 2026-06-30 15:03:02 | 2026-06-30 15:07:43 |
| R04 | CRT | 3 | AIW | 2026-06-30 15:07:43 | 2026-06-30 15:08:31 |
| R04 | CRT | 4 | CUS | 2026-06-30 15:08:31 | 2026-06-30 15:18:25 |
| R04 | CRT | 5 | AIW | 2026-06-30 15:18:25 | 2026-06-30 15:19:15 |
| R04 | CRT | 6 | AIE | 2026-06-30 15:19:15 | 2026-06-30 15:20:07 |
| R04 | CRT | 7 | ANT | 2026-06-30 15:20:07 | 2026-06-30 15:21:10 |
| R04 | CRT | 8 | CRT | 2026-06-30 15:21:10 | 2026-06-30 15:35:17 |
| R04 | CRT | 9 | ANT | 2026-06-30 15:35:17 | 2026-06-30 15:36:23 |
| R04 | CRT | 10 | AIE | 2026-06-30 15:36:23 | 2026-06-30 15:37:15 |
| R04 | CRT | 11 | DKE | 2026-06-30 15:37:15 | 2026-06-30 15:42:16 |
| R05 | COL | 1 | DKE | 2026-07-01 08:30:00 | 2026-07-01 08:35:18 |
| R05 | COL | 2 | AIE | 2026-07-01 08:35:18 | 2026-07-01 08:36:11 |
| R05 | COL | 3 | ANT | 2026-07-01 08:36:11 | 2026-07-01 08:37:30 |
| R05 | COL | 4 | COL | 2026-07-01 08:37:30 | 2026-07-01 08:55:55 |
| R05 | COL | 5 | ANT | 2026-07-01 08:55:55 | 2026-07-01 08:57:03 |
| R05 | COL | 6 | AIE | 2026-07-01 08:57:03 | 2026-07-01 08:58:07 |
| R05 | COL | 7 | BLD | 2026-07-01 08:58:07 | 2026-07-01 09:03:13 |
| R05 | COL | 8 | ETV | 2026-07-01 09:03:13 | 2026-07-01 09:09:25 |
| R05 | COL | 9 | BLD | 2026-07-01 09:09:25 | 2026-07-01 09:13:23 |
| R06 | CRT | 1 | RME | 2026-07-01 10:20:00 | 2026-07-01 10:23:03 |
| R06 | CRT | 2 | RMW | 2026-07-01 10:23:03 | 2026-07-01 10:26:04 |
| R06 | CRT | 3 | BKD | 2026-07-01 10:26:04 | 2026-07-01 10:32:56 |
| R06 | CRT | 4 | AIW | 2026-07-01 10:32:56 | 2026-07-01 10:34:04 |
| R06 | CRT | 5 | AIE | 2026-07-01 10:34:04 | 2026-07-01 10:35:00 |
| R06 | CRT | 6 | ANT | 2026-07-01 10:35:00 | 2026-07-01 10:36:02 |
| R06 | CRT | 7 | CRT | 2026-07-01 10:36:02 | 2026-07-01 10:51:07 |
| R06 | CRT | 8 | ANT | 2026-07-01 10:51:07 | 2026-07-01 10:52:36 |
| R06 | CRT | 9 | AIE | 2026-07-01 10:52:36 | 2026-07-01 10:53:19 |
| R06 | CRT | 10 | AIW | 2026-07-01 10:53:19 | 2026-07-01 10:54:17 |
| R06 | CRT | 11 | DKW | 2026-07-01 10:54:17 | 2026-07-01 10:59:43 |
| R07 | COL | 1 | DKW | 2026-07-01 13:10:00 | 2026-07-01 13:14:05 |

… (61 more rows in the original file)

## site\_config.json

[Open the file](inputs/site_config.json) · JSON data, 3 KB

```
{
 "site": "RFD Hub - Building 4",
 "rev": "C",
 "rev_date": "2026-06-19",
 "units": "metres; origin at SW inside corner of building; x east, y north",
 "window_s": 15,
 "zones": [
  {"code": "RMW", "name": "Ramp West (apron, outdoor)", "rect": [0, -30, 75, 0], "typical_stay_min": 12},
  {"code": "RME", "name": "Ramp East (apron, outdoor)", "rect": [75, -30, 150, 0], "typical_stay_min": 12},
  {"code": "BKD", "name": "Breakdown floor", "rect": [0, 0, 55, 28], "typical_stay_min": 15},
  {"code": "ETV", "name": "ETV rack and transfer lane", "rect": [55, 0, 80, 28], "typical_stay_min": 8},
  {"code": "BLD", "name": "Build-up floor", "rect": [80, 0, 150, 28], "typical_stay_min": 20},
  {"code": "AIW", "name": "Main aisle West", "rect": [0, 28, 75, 38], "typical_stay_min": 1.5},
  {"code": "AIE", "name": "Main aisle East", "rect": [75, 28, 150, 38], "typical_stay_min": 1.5},
  {"code": "DKW", "name": "Truck docks West (1-6)", "rect": [0, 38, 45, 70], "typical_stay_min": 15},
  {"code": "CUS", "name": "Customs exam cage", "rect": [45, 38, 60, 70], "typical_stay_min": 20},
  {"code": "CRT", "name": "CRT cooler (15-25 C)", "rect": [60, 38, 82, 70], "typical_stay_min": 150},
  {"code": "ANT", "name": "Cooler ante-room", "rect": [82, 38, 92, 70], "typical_stay_min": 2},
  {"code": "COL", "name": "COL cooler (2-8 C)", "rect": [92, 38, 115, 70], "typical_stay_min": 150},
  {"code": "DKE", "name": "Truck docks East (7-12)", "rect": [115, 38, 150, 70], "typical_stay_min": 15}
 ],
 "openings": [
  {"id": "D1", "zones": ["RMW", "RME"], "x": 75, "y": -15},
  {"id": "D2", "zones": ["RMW", "BKD"], "x": 20, "y": 0},
  {"id": "D3", "zones": ["RME", "BLD"], "x": 115, "y": 0},
  {"id": "D4", "zones": ["BKD", "ETV"], "x": 55, "y": 14},
  {"id": "D5", "zones": ["ETV", "BLD"], "x": 80, "y": 14},
  {"id": "D6", "zones": ["BKD", "AIW"], "x": 30, "y": 28},
  {"id": "D7", "zones": ["BLD", "AIE"], "x": 110, "y": 28},
  {"id": "D8", "zones": ["AIW", "AIE"], "x": 75, "y": 33},
  {"id": "D9", "zones": ["DKW", "AIW"], "x": 22, "y": 38},
  {"id": "D10", "zones": ["CUS", "AIW"], "x": 52, "y": 38},
  {"id": "D11", "zones": ["ANT", "AIE"], "x": 87, "y": 38},
  {"id": "D12", "zones": ["ANT", "CRT"], "x": 82, "y": 54},
  {"id": "D13", "zones": ["ANT", "COL"], "x": 92, "y": 54},
  {"id": "D14", "zones": ["DKE", "AIE"], "x": 132, "y": 38}
 ],
 "gateways": [
  {"id": "GW01", "home_zone": "RMW", "x": 38, "y": -2, "height_m": 5},
  {"id": "GW02", "home_zone": "RME", "x": 112, "y": -2, "height_m": 5},
  {"id": "GW03", "home_zone": "BKD", "x": 12, "y": 14, "height_m": 6},
  {"id": "GW04", "home_zone": "BKD", "x": 42, "y": 14, "height_m": 6},
  {"id": "GW05", "home_zone": "ETV", "x": 67, "y": 14, "height_m": 9},
  {"id": "GW06", "home_zone": "BLD", "x": 96, "y": 14, "height_m": 6},
  {"id": "GW07", "home_zone": "BLD", "x": 134, "y": 14, "height_m": 6},
  {"id": "GW08", "home_zone": "AIW", "x": 38, "y": 34, "height_m": 5},
  {"id": "GW09", "home_zone": "AIE", "x": 104, "y": 34, "height_m": 5},
  {"id": "GW10", "home_zone": "DKW", "x": 22, "y": 56, "height_m": 5},
  {"id": "GW11", "home_zone": "CUS", "x": 52, "y": 56, "height_m": 4},
  {"id": "GW12", "home_zone": "CRT", "x": 70, "y": 62, "height_m": 4},
  {"id": "GW13", "home_zone": "COL", "x": 105, "y": 62, "height_m": 4},
  {"id": "GW14", "home_zone": "ANT", "x": 87, "y": 52, "height_m": 4},
  {"id": "GW15", "home_zone": "DKE", "x": 132, "y": 56, "height_m": 5}
 ]
}
```

## survey\_jun23-24.csv

[Open the file](inputs/survey_jun23-24.csv) · CSV table, 151 KB

| ts | tag\_id | zone | spot | x\_m | y\_m | GW01 | GW02 | GW03 | GW04 | GW05 | GW06 | GW07 | GW08 | GW09 | GW10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-23 08:10:00 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -84 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:10:15 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -82 |   | -85 |   |   |   |   |   |   |   |
| 2026-06-23 08:10:30 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -82 |   |   | -89 |   |   |   |   |   |   |
| 2026-06-23 08:10:45 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -81 |   | -89 | -92 |   |   |   | -91 |   |   |
| 2026-06-23 08:11:00 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -75 |   | -90 | -91 |   |   |   |   |   |   |
| 2026-06-23 08:11:15 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -78 |   | -89 |   |   |   |   |   |   |   |
| 2026-06-23 08:11:30 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -80 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:11:45 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -79 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:12:00 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -79 |   | -92 |   |   |   |   |   |   |   |
| 2026-06-23 08:12:15 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -80 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:12:30 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -83 |   | -92 |   |   |   |   |   |   |   |
| 2026-06-23 08:12:45 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -81 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:13:00 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -84 |   | -89 |   |   |   |   |   |   |   |
| 2026-06-23 08:13:15 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -83 |   | -92 |   |   |   |   | -89 |   |   |
| 2026-06-23 08:13:30 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -83 |   | -92 |   |   |   |   |   |   |   |
| 2026-06-23 08:13:45 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -87 |   |   |   |   |   |   | -90 |   |   |
| 2026-06-23 08:14:00 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -82 |   | -92 |   |   |   |   |   |   |   |
| 2026-06-23 08:14:15 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -86 |   | -92 |   |   |   |   |   |   |   |
| 2026-06-23 08:14:30 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -84 |   | -87 |   |   |   |   | -91 |   |   |
| 2026-06-23 08:14:45 | BT-0398 | RMW | RMW-1 | 15.0 | -22.5 | -86 |   | -89 |   |   |   |   |   |   |   |
| 2026-06-23 08:17:00 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -84 |   |   |   | -90 |   |   |   |   |   |
| 2026-06-23 08:17:15 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -79 |   |   |   | -86 |   |   |   |   |   |
| 2026-06-23 08:17:30 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -86 |   |   |   | -87 |   |   |   |   |   |
| 2026-06-23 08:17:45 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -88 |   |   |   | -92 |   |   |   |   |   |
| 2026-06-23 08:18:00 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -87 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:18:15 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -82 |   |   |   | -92 |   |   |   |   |   |
| 2026-06-23 08:18:30 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -87 |   |   |   | -91 |   |   |   |   |   |
| 2026-06-23 08:18:45 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -90 |   |   |   | -87 |   |   |   |   |   |
| 2026-06-23 08:19:00 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -87 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:19:15 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -90 |   |   | -92 |   |   |   |   |   |   |
| 2026-06-23 08:19:30 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 |   |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:19:45 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -87 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:20:00 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -82 |   |   |   | -88 |   |   |   |   |   |
| 2026-06-23 08:20:15 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -83 | -87 | -92 |   | -91 |   |   |   |   |   |
| 2026-06-23 08:20:30 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -80 |   |   |   | -91 |   |   |   |   |   |
| 2026-06-23 08:20:45 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -81 | -92 | -91 |   | -91 |   |   |   |   |   |
| 2026-06-23 08:21:00 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -82 | -92 |   |   | -91 |   |   |   |   |   |
| 2026-06-23 08:21:15 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -84 |   |   |   |   |   |   |   |   |   |
| 2026-06-23 08:21:30 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -86 |   |   |   | -90 |   |   |   |   |   |
| 2026-06-23 08:21:45 | BT-0399 | RMW | RMW-2 | 60.0 | -22.5 | -86 |   |   |   | -92 |   |   |   |   |   |
| 2026-06-23 08:25:00 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -66 |   | -84 | -81 |   |   |   |   |   |   |
| 2026-06-23 08:25:15 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -69 |   | -87 | -83 |   |   |   |   |   |   |
| 2026-06-23 08:25:30 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -66 |   | -86 | -88 |   |   |   |   |   |   |
| 2026-06-23 08:25:45 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -70 |   | -91 | -83 |   |   |   |   |   |   |
| 2026-06-23 08:26:00 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -67 |   |   |   |   |   |   | -90 |   |   |
| 2026-06-23 08:26:15 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -67 |   |   | -90 |   |   |   |   | -91 |   |
| 2026-06-23 08:26:30 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -67 |   |   | -88 |   |   |   |   |   |   |
| 2026-06-23 08:26:45 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -70 |   | -89 | -92 |   |   |   | -88 |   |   |
| 2026-06-23 08:27:00 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -71 |   |   |   |   |   |   | -87 |   |   |
| 2026-06-23 08:27:15 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -69 |   |   | -90 |   |   |   |   |   |   |
| 2026-06-23 08:27:30 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -69 |   |   | -90 |   |   |   |   |   |   |
| 2026-06-23 08:27:45 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -70 | -92 | -91 | -91 |   |   |   |   |   |   |
| 2026-06-23 08:28:00 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -74 |   |   |   |   |   |   | -90 |   |   |
| 2026-06-23 08:28:15 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -73 |   |   | -87 |   |   |   |   |   |   |
| 2026-06-23 08:28:30 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -69 |   | -91 | -82 |   |   |   |   |   |   |
| 2026-06-23 08:28:45 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -68 |   | -92 | -85 |   |   |   |   |   |   |
| 2026-06-23 08:29:00 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -71 | -91 | -89 | -86 |   |   |   |   |   |   |
| 2026-06-23 08:29:15 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -71 |   | -90 |   |   |   |   |   |   |   |
| 2026-06-23 08:29:30 | BT-0400 | RMW | RMW-3 | 37.5 | -15.0 | -71 |   | -92 | -86 |   |   | -89 |   |   |   |

… (2,021 more rows and more columns in the original file)
