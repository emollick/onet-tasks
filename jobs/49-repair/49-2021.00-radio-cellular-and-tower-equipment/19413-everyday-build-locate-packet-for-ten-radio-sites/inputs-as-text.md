# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-07\_site\_locate\_packet.docx

[Open the file](inputs/FS-07_site_locate_packet.docx) · Word document, 38 KB

#### Site locate packet

A locate packet goes out with the truck for every site the crew has not worked before. The crew should be able to reach the gate and find the tower without calling the office.

##### 1. What goes in the packet

Map file (.kmz), loaded on the crew tablets:

- One folder per day, sites in driving order.

- Two pins per site, named by site number: “SV-00 GATE” and “SV-00 TOWER”. The gate pin is where the lane leaves the public road.

- One line per site showing the way in from the last Interstate, US or state highway to the gate.

- No lock combinations and no phone numbers. The tablets leave our hands too often.

Printed packet (.pdf, letter size):

- Cover page for each day: overview map with the yard, the stops and the roads driven, and a run table with leg miles, drive minutes, arrival and departure for each stop, and the day’s totals.

- One page per site: site number and name; county; section, township and range; 911 address, or “none” with the road and nearest crossroads; structure and height; gate and tower positions; turn-by-turn directions from the last highway, with compass direction, miles and road surface for each leg; roads to stay off; access notes (entrance, lane, lock, contact, hours, hazards); and a site map covering about two miles each way, with road names, gate, tower and the way in.

- Under “roads to stay off”, list every Level B or C road, closed bridge, and bridge posted below truck weight within 1½ miles of the gate.

##### 2. Positions

- WGS84 throughout. Give decimal degrees to five places, and degrees-minutes-seconds to a tenth.

- Treat NAD83 as WGS84. Convert NAD27 first. In central Iowa that moves a point about 60 ft west; latitude hardly changes.

- Check every tower position against the access notes before it is released.

##### 3. Roads the truck may use

Truck 4 (bucket truck) runs at 28,400 lb loaded. Route it as a straight truck.

- No Level B or Level C roads from 15 November to 15 April.

- No bridge posted below the truck’s running weight, and no closed bridge.

- These apply to the whole run, not just the way in to the gate.

##### 4. Planning the day

- Leave the yard at 7:00 am and be back by 4:30 pm.

- Allow 60 minutes at each site, and 30 minutes for lunch after the third stop.

- Use the planning speeds in the road layer. Choose the order with the least total driving that meets any site hours.

##### 5. Map layers

The layers are WGS84 GeoJSON, cut from our map project for Boone and Story counties plus the main highways down to the yard. Road lines are generalized: good enough to route and to place a gate, not to survey from. Minor streets inside Ames, Boone and Nevada are left out.

| Layer or field            | Meaning                                                                                                                                              |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| roads: NAME, ROUTE        | Road name for addressing, and highway or county route number if it has one                                                                           |
| roads: SERV_LVL           | A = maintained all year. B = minimum maintenance, dirt, not plowed. C = gated, adjoining owners only                                                 |
| roads: SURFACE, PLAN_MPH  | Surface, and planning speed for the truck                                                                                                            |
| roads: ADDR_FROM, ADDR_TO | 911 address range, from the first point of the line to the last. Numbers run evenly along the segment                                                |
| roads: geometry           | Each line is one segment between junctions. Two roads connect only where segments share an end point, so Interstate 35 connects at interchanges only |
| plss_sections             | Section, township and range polygons                                                                                                                 |
| places_and_water          | Towns, our yard, rivers and creeks                                                                                                                   |
| posted_bridges.csv        | County bridges posted or closed as of 2 February 2026. Limit is tons for a straight truck                                                            |

## SVC\_schedule1\_RTK\_sites.xlsx

[Open the file](inputs/SVC_schedule1_RTK_sites.xlsx) · Excel workbook, 7 KB

**Sheet: RTK sites**

| Skunk Valley Cooperative - RTK correction network |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Schedule 1 to asset sale: sites transferred to Section Line Radio &amp; Guidance, Inc., effective 1 Feb 2026.   Prepared by B. Weber, 28 Jan 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Site name | Status | Function | County | Structure | Str. ht (ft) | Antenna ht (ft) | ASR no. | Location as recorded | Datum | Source of location | 911 address | Site host | Agreement | Last visit |
| SV-01 | Boxholm Elevator | Active | Base + rptr | Boone | Grain leg | 172 | 168 |   | 331 130th St, Boxholm | n/a | 911 address of elevator | 331 130th St, Boxholm | Skunk Valley Cooperative, Boxholm | Reserved in sale | 2025-03-12 |
| SV-02 | Pilot Mound East | Active | Repeater | Boone | Guyed tower | 240 | 195 | 1294417 | 42-08-46.0 N  93-59-15.8 W | NAD83 | FCC ASR record | none assigned | Emma Lindqvist | L-0417 | 2025-03-12 |
| SV-03 | Ogden South | Active | Base + rptr | Boone | Guyed tower | 160 | 155 |   | 430 ft N and 330 ft W of SE cor. Sec. 14-T83N-R28W | n/a | Lease exhibit A | none assigned | Shirley Day | L-0388 | 2025-03-13 |
| SV-04 | Luther West | Active | Repeater | Boone | Self-support tower | 120 | 118 |   | N41 57.295'  W93 50.152' | WGS84 | Handheld GPS at tower base, 2017 | none assigned | Luther Grain &amp; Feed | L-0421 | 2024-04-02 |
| SV-05 | Madrid North | Active | Base | Boone | Self-support tower | 100 | 98 |   | 15N  429759 E  4638207 N | NAD83 | Agronomy dept. GIS | none assigned | Hopkirk Farms, Inc. | L-0430 | 2025-03-13 |
| SV-06 | Gilbert Northeast | Active | Base + rptr | Story | Guyed tower | 190 | 185 |   | 42-08-08 N  93-37-33 W | NAD27 | Base station license, 1991 | none assigned | Walter Arnold | L-0206 | 2025-03-19 |
| SV-07 | Roland South | Active | Repeater | Story | Guyed tower (leased space) | 300 | 210 | 1287052 | 42-08-01.4 N  93-29-15.9 W | NAD83 | FCC ASR record | 15240 610th Ave, Roland | Bear Creek Tower Co. | L-0455 | 2025-03-19 |
| SV-08 | McCallsburg Elevator | Active | Base + rptr | Story | Grain leg | 185 | 181 |   | 66240 130th St, McCallsburg | n/a | 911 address of elevator | 66240 130th St, McCallsburg | Skunk Valley Cooperative, McCallsburg | Reserved in sale | 2025-03-20 |
| SV-09 | Colo South | Active | Base | Story | Self-support tower | 80 | 78 |   | 41.95641, -93.28845 | WGS84 | Phone pin at tower base, 2022 | none assigned | East Story Seed Co. | L-0462 | 2025-03-20 |
| SV-10 | Cambridge East | Active | Repeater | Story | Guyed tower | 180 | 176 |   | 41-54-01.2 N  93-31-28.6 W | NAD83 | Survey stake sheet, 2014 | none assigned | Donna Butler | L-0440 | 2024-04-03 |
| SV-11 | Zearing | Retired 2021 | Repeater | Story | Pole | 60 | 58 |   | removed, not in sale |   |   |   |   | ended | 2021-10-05 |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heights are above ground. ASR only where the structure is registered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Locations are copied from whatever record we hold for each site; see Source and Datum. Radio and antenna serial numbers are in Schedule 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gates, lanes and locks are in the site access book. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## SVC\_site\_access\_book.pdf

[Open the file](inputs/SVC_site_access_book.pdf) · PDF, 38 KB

```
--- page 1 of 3 ---
Skunk Valley Cooperative  |  RTK site access book  |  printed 28 Jan 2026
Page 1
RTK site access book
Skunk Valley Cooperative, Nevada, Iowa. Kept by Beverly Weber, network coordinator, 515-555-0110.
Road distances are from a truck odometer. Distances off the road were taped or paced. The date beside each site is when
the entry was last checked on the ground. Combinations were current on 28 January 2026.
SV-01 Boxholm Elevator checked 12 Mar 2025
Entrance
Scale entrance, north side of 130th St (E-18), 0.31 mi east of D Ave. This is the 911 address.
Lane and tower
Gravel drive. The leg stands 340 ft north and 110 ft west of the entrance. Radio cabinet is in the leg
boot shed.
Lock
No lock. Shed key hangs in the scale office.
Contact
Scale office, 515-555-0131. Sign in before climbing.
Watch for
Trucks queue on the drive in the morning. The leg can be locked out for us between 9:30 am and 1:30
pm only. Use their lockout board.
SV-02 Pilot Mound East checked 12 Mar 2025
Entrance
Pipe gate, east side of J Ave, 0.38 mi south of 140th St.
Lane and tower
Lane runs 610 ft east. Tower is 40 ft north of the end of the lane.
Lock
Combination 4471 on the chain. Close the gate, cattle in all winter.
Contact
Emma Lindqvist, landowner, 515-555-0142. Text the day before.
Watch for
J Ave south of 150th St is a dirt road and drifts shut. Guy anchors are in the pasture, unmarked.
SV-03 Ogden South checked 13 Mar 2025
Entrance
Field entrance, north side of 250th St, 330 ft west of F Ave.
Lane and tower
No built lane. Grass strip runs straight north 430 ft to the tower. Stay on the strip.
Lock
Padlock on the cabinet only, key tagged 12 on the network key ring.
Contact
Shirley Day, landowner, 515-555-0117. No call needed.
Watch for
Strip is soft once the frost goes out. If it is, park at the road and walk in. West guy anchor is in the
stubble.
SV-04 Luther West checked 2 Apr 2024
Entrance
West side of R Ave, 0.44 mi north of 280th St. Green mailbox post with no box.
Lane and tower
Rock lane, 380 ft straight west to the tower fence.
Lock
Combination 0926 on the fence gate.
Contact
Luther Grain & Feed office, 515-555-0158, weekdays.
Watch for
LP tank inside the fence. No smoking or hot work.

--- page 2 of 3 ---
Skunk Valley Cooperative  |  RTK site access book  |  printed 28 Jan 2026
Page 2
SV-05 Madrid North checked 13 Mar 2025
Entrance
North side of 320th St, 0.36 mi east of Q Ave, by the two grain bins.
Lane and tower
Farm lane runs 720 ft north past the machine shed. Tower is 60 ft east of the lane end.
Lock
Yard gate is open 6 am to 6 pm. Tower base is not fenced.
Contact
Hopkirk Farms office, 515-555-0163. Let them know the day.
Watch for
Dogs. Stay in the truck until somebody comes out. Overhead service drop crosses the lane at the
shed, 16 ft.
SV-06 Gilbert Northeast checked 19 Mar 2025
Entrance
South side of 150th St, 0.28 mi west of 540th Ave. Moved here in 2019; the old entrance at the fence
corner is plowed over.
Lane and tower
Lane runs 540 ft straight south to the tower.
Lock
Combination 3308 on the gate.
Contact
Walter Arnold, landowner, 515-555-0126. Call first, he may need to move equipment.
Watch for
Lane is low in the middle and holds ice.
SV-07 Roland South checked 19 Mar 2025
Entrance
Bear Creek Tower gate, west side of 610th Ave, 0.24 mi south of 150th St. Site number sign on the
gate.
Lane and tower
Rock road, 860 ft west. Tower is 50 ft north of the road end. Our cabinet is the small one on the south
side of the compound.
Lock
Multi-lock chain. Our link is stamped SVC, combination 5182.
Contact
Bear Creek Tower operations desk, 515-555-0174. Call in on arrival and again on leaving.
Watch for
Other tenants transmit from this tower. RF monitor needed above 200 ft. The bridge on 610th north
of 150th is posted.
SV-08 McCallsburg Elevator checked 20 Mar 2025
Entrance
South side of 130th St (E-18), 0.24 mi east of 660th Ave. This is the 911 address.
Lane and tower
Paved drive. The leg stands 420 ft south and 150 ft east of the entrance.
Lock
No lock. Ask for the roof key at the office.
Contact
Elevator office, 515-555-0139. Sign in.
Watch for
Leg can be locked out for us between 9:30 am and 1:30 pm only. Rail spur south of the leg is live.
SV-09 Colo South checked 20 Mar 2025
Entrance
East side of 710th Ave, 0.54 mi north of 280th St.
Lane and tower
Seed plant drive, 480 ft straight east. Tower stands at the east end of the drive beside the
warehouse.
Lock
Combination 7740 on the cabinet.
Contact
East Story Seed Co. front desk, 515-555-0185. Sign in.
Watch for
Forklift traffic across the drive. 270th St each side of 710th and 710th south of 280th are dirt.

--- page 3 of 3 ---
Skunk Valley Cooperative  |  RTK site access book  |  printed 28 Jan 2026
Page 3
SV-10 Cambridge East checked 3 Apr 2024
Entrance
West side of 590th Ave, 0.67 mi north of 320th St.
Lane and tower
Lane runs 300 ft west. Tower is 70 ft south of the lane end.
Lock
Combination 2615 on the gate.
Contact
Donna Butler, landowner, 515-555-0193. Text the day before.
Watch for
River bottom. Lane may be under water after a thaw. The bridge on 590th south of 320th is posted.
```

## places\_and\_water.geojson

[Open the file](inputs/places_and_water.geojson) · map data, 5 KB

```
{"type":"FeatureCollection","name":"places_and_water","features":[
{"type":"Feature","properties":{"KIND":"Town","NAME":"Boone"},"geometry":{"type":"Point","coordinates":[-93.881197,42.060278]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Ogden"},"geometry":{"type":"Point","coordinates":[-94.027051,42.039337]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Madrid"},"geometry":{"type":"Point","coordinates":[-93.821755,41.87624]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Luther"},"geometry":{"type":"Point","coordinates":[-93.819827,41.967521]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Pilot Mound"},"geometry":{"type":"Point","coordinates":[-94.019206,42.160996]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Boxholm"},"geometry":{"type":"Point","coordinates":[-94.106675,42.171758]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Fraser"},"geometry":{"type":"Point","coordinates":[-93.969695,42.125423]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Beaver"},"geometry":{"type":"Point","coordinates":[-94.137837,42.03561]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Ames"},"geometry":{"type":"Point","coordinates":[-93.620656,42.026901]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Nevada"},"geometry":{"type":"Point","coordinates":[-93.451577,42.018194]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Story City"},"geometry":{"type":"Point","coordinates":[-93.59539,42.187036]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Roland"},"geometry":{"type":"Point","coordinates":[-93.502043,42.165973]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"McCallsburg"},"geometry":{"type":"Point","coordinates":[-93.391292,42.165249]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Zearing"},"geometry":{"type":"Point","coordinates":[-93.297948,42.160233]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Colo"},"geometry":{"type":"Point","coordinates":[-93.315397,42.018169]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Collins"},"geometry":{"type":"Point","coordinates":[-93.303939,41.903829]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Maxwell"},"geometry":{"type":"Point","coordinates":[-93.399061,41.889959]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Cambridge"},"geometry":{"type":"Point","coordinates":[-93.528375,41.894368]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Huxley"},"geometry":{"type":"Point","coordinates":[-93.601368,41.896483]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Slater"},"geometry":{"type":"Point","coordinates":[-93.678914,41.87756]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Kelley"},"geometry":{"type":"Point","coordinates":[-93.665303,41.950211]}},
{"type":"Feature","properties":{"KIND":"Town","NAME":"Gilbert"},"geometry":{"type":"Point","coordinates":[-93.649834,42.107377]}},
{"type":"Feature","properties":{"KIND":"Yard","NAME":"Section Line yard, 4631 NE 14th St, Des Moines"},"geometry":{"type":"Point","coordinates":[-93.60124,41.64439]}},
{"type":"Feature","properties":{"KIND":"Water","NAME":"Des Moines River"},"geometry":{"type":"LineString","coordinates":[[-93.95116,42.212398],[-93.966647,42.189169],[-93.962869,42.166019],[-93.971469,42.145802],[-93.962894,42.12541],[-93.943452,42.1023],[-93.949329,42.079154],[-93.925967,42.050194],[-93.920081,42.028435],[-93.886947,42.000825],[-93.888813,41.977661],[-93.881184,41.95735],[-93.89084,41.928379],[-93.908407,41.899498],[-93.900568,41.876324],[-93.881176,41.858842]]}},
{"type":"Feature","properties":{"KIND":"Water","NAME":"South Skunk River"},"geometry":{"type":"LineString","coordinates":[[-93.589576,42.212398],[-93.586662,42.186377],[-93.577916,42.160244],[-93.595401,42.129813],[-93.607119,42.097962],[-93.609048,42.07035],[-93.593415,42.04279],[-93.577875,42.01379],[-93.5643,41.983431],[-93.548726,41.954502],[-93.531282,41.925542],[-93.509934,41.896526],[-93.474837,41.883512],[-93.43795,41.871916],[-93.404896,41.858842]]}},
{"type":"Feature","properties":{"KIND":"Water","NAME":"Indian Creek"},"geometry":{"type":"LineString","coordinates":[[-93.457437,42.148654],[-93.437873,42.100835],[-93.420486,42.057372],[-93.418414,42.003838],[-93.414639,41.948761],[-93.408868,41.902333],[-93.416561,41.867565]]}},
{"type":"Feature","properties":{"KIND":"Water","NAME":"Beaver Creek"},"geometry":{"type":"LineString","coordinates":[[-94.098806,42.180558],[-94.085341,42.122538],[-94.079482,42.064677],[-94.056188,42.018254],[-94.039676,41.984964],[-94.022981,41.934121],[-93.99783,41.884904],[-93.984208,41.858842]]}},
{"type":"Feature","properties":{"KIND":"Water","NAME":"Ioway Creek"},"geometry":{"type":"LineString","coordinates":[[-93.748984,42.183423],[-93.731528,42.14291],[-93.694543,42.102308],[-93.655625,42.073388],[-93.628422,42.041451],[-93.585636,42.01524]]}}
]}
```

## plss\_sections.geojson

[Open the file](inputs/plss_sections.geojson) · map data, 310 KB

```
{"type":"FeatureCollection","name":"plss_sections","features":[
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":6,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 6-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.16498,42.209513],[-94.165117,42.194952],[-94.145667,42.194928],[-94.14544,42.209402],[-94.16498,42.209513]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":7,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 7-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165117,42.194952],[-94.164973,42.180448],[-94.145539,42.180476],[-94.145667,42.194928],[-94.165117,42.194952]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":18,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 18-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164973,42.180448],[-94.165143,42.166002],[-94.145622,42.16603],[-94.145539,42.180476],[-94.164973,42.180448]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":19,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 19-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165143,42.166002],[-94.164841,42.151551],[-94.145481,42.151636],[-94.145622,42.16603],[-94.165143,42.166002]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":30,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 30-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164841,42.151551],[-94.165122,42.137053],[-94.145438,42.137141],[-94.145481,42.151636],[-94.164841,42.151551]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":31,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 31-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165122,42.137053],[-94.165036,42.122521],[-94.14543,42.122629],[-94.145438,42.137141],[-94.165122,42.137053]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":6,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 6-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165036,42.122521],[-94.164921,42.107987],[-94.145697,42.107991],[-94.14543,42.122629],[-94.165036,42.122521]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":7,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 7-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164921,42.107987],[-94.164868,42.093546],[-94.145428,42.093466],[-94.145697,42.107991],[-94.164921,42.107987]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":18,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 18-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164868,42.093546],[-94.165073,42.079037],[-94.145666,42.078993],[-94.145428,42.093466],[-94.164868,42.093546]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":19,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 19-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165073,42.079037],[-94.165143,42.064721],[-94.145619,42.064657],[-94.145666,42.078993],[-94.165073,42.079037]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":30,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 30-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165143,42.064721],[-94.164834,42.050193],[-94.145441,42.050122],[-94.145619,42.064657],[-94.165143,42.064721]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":31,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 31-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164834,42.050193],[-94.165113,42.035722],[-94.145574,42.035557],[-94.145441,42.050122],[-94.164834,42.050193]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":6,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 6-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165113,42.035722],[-94.164873,42.02111],[-94.145612,42.021078],[-94.145574,42.035557],[-94.165113,42.035722]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":7,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 7-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164873,42.02111],[-94.164981,42.006558],[-94.145561,42.0067],[-94.145612,42.021078],[-94.164873,42.02111]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":18,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 18-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164981,42.006558],[-94.165008,41.992162],[-94.145432,41.992238],[-94.145561,42.0067],[-94.164981,42.006558]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":19,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 19-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165008,41.992162],[-94.165078,41.97777],[-94.145581,41.977651],[-94.145432,41.992238],[-94.165008,41.992162]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":30,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 30-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165078,41.97777],[-94.165076,41.963227],[-94.145611,41.963071],[-94.145581,41.977651],[-94.165078,41.97777]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":31,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 31-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165076,41.963227],[-94.165043,41.948603],[-94.145714,41.948742],[-94.145611,41.963071],[-94.165076,41.963227]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":6,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 6-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165043,41.948603],[-94.165026,41.934181],[-94.145443,41.934165],[-94.145714,41.948742],[-94.165043,41.948603]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":7,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 7-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165026,41.934181],[-94.165092,41.919756],[-94.145708,41.919826],[-94.145443,41.934165],[-94.165026,41.934181]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":18,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 18-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165092,41.919756],[-94.164938,41.905104],[-94.145538,41.905292],[-94.145708,41.919826],[-94.165092,41.919756]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":19,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 19-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164938,41.905104],[-94.165013,41.89082],[-94.145729,41.890821],[-94.145538,41.905292],[-94.164938,41.905104]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":30,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 30-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.165013,41.89082],[-94.164845,41.87619],[-94.145689,41.876212],[-94.145729,41.890821],[-94.165013,41.89082]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":31,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 31-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.164845,41.87619],[-94.165031,41.861846],[-94.14564,41.861686],[-94.145689,41.876212],[-94.164845,41.87619]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":5,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 5-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.14544,42.209402],[-94.145667,42.194928],[-94.125953,42.195055],[-94.126048,42.209402],[-94.14544,42.209402]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":8,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 8-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145667,42.194928],[-94.145539,42.180476],[-94.126242,42.180595],[-94.125953,42.195055],[-94.145667,42.194928]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":17,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 17-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145539,42.180476],[-94.145622,42.16603],[-94.126238,42.166117],[-94.126242,42.180595],[-94.145539,42.180476]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":20,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 20-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145622,42.16603],[-94.145481,42.151636],[-94.126005,42.151534],[-94.126238,42.166117],[-94.145622,42.16603]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":29,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 29-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145481,42.151636],[-94.145438,42.137141],[-94.125951,42.137074],[-94.126005,42.151534],[-94.145481,42.151636]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":32,"TWP":"T85N","RNG":"R28W","LABEL":"Sec 32-T85N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145438,42.137141],[-94.14543,42.122629],[-94.126175,42.122628],[-94.125951,42.137074],[-94.145438,42.137141]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":5,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 5-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.14543,42.122629],[-94.145697,42.107991],[-94.126108,42.108109],[-94.126175,42.122628],[-94.14543,42.122629]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":8,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 8-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145697,42.107991],[-94.145428,42.093466],[-94.126116,42.093676],[-94.126108,42.108109],[-94.145697,42.107991]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":17,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 17-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145428,42.093466],[-94.145666,42.078993],[-94.126017,42.0791],[-94.126116,42.093676],[-94.145428,42.093466]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":20,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 20-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145666,42.078993],[-94.145619,42.064657],[-94.126142,42.064688],[-94.126017,42.0791],[-94.145666,42.078993]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":29,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 29-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145619,42.064657],[-94.145441,42.050122],[-94.126277,42.050202],[-94.126142,42.064688],[-94.145619,42.064657]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":32,"TWP":"T84N","RNG":"R28W","LABEL":"Sec 32-T84N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145441,42.050122],[-94.145574,42.035557],[-94.126232,42.03569],[-94.126277,42.050202],[-94.145441,42.050122]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":5,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 5-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145574,42.035557],[-94.145612,42.021078],[-94.126034,42.021155],[-94.126232,42.03569],[-94.145574,42.035557]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":8,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 8-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145612,42.021078],[-94.145561,42.0067],[-94.126125,42.006743],[-94.126034,42.021155],[-94.145612,42.021078]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":17,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 17-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145561,42.0067],[-94.145432,41.992238],[-94.126032,41.992034],[-94.126125,42.006743],[-94.145561,42.0067]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":20,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 20-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145432,41.992238],[-94.145581,41.977651],[-94.126267,41.977599],[-94.126032,41.992034],[-94.145432,41.992238]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":29,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 29-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145581,41.977651],[-94.145611,41.963071],[-94.126051,41.963242],[-94.126267,41.977599],[-94.145581,41.977651]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":32,"TWP":"T83N","RNG":"R28W","LABEL":"Sec 32-T83N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145611,41.963071],[-94.145714,41.948742],[-94.126141,41.948695],[-94.126051,41.963242],[-94.145611,41.963071]]]}},
{"type":"Feature","properties":{"COUNTY":"Boone","SEC":5,"TWP":"T82N","RNG":"R28W","LABEL":"Sec 5-T82N-R28W"},"geometry":{"type":"Polygon","coordinates":[[[-94.145714,41.948742],[-94.145443,41.934165],[-94.126043,41.934318],[-94.126141,41.948695],[-94.145714,41.948742]]]}},

… (the rest is in the original file)
```

## posted\_bridges.csv

[Open the file](inputs/posted_bridges.csv) · CSV table, 2 KB

| BRIDGE\_NO | COUNTY | ROAD | FEATURE\_CROSSED | LAT | LON | STATUS | LIMIT\_TONS\_STRAIGHT\_TRUCK | SEG\_ID |
|---|---|---|---|---|---|---|---|---|
| 72180 | Boone | 120th St | Beaver Creek | 42.180558 | -94.098806 | Posted | 12 | 0800050 |
| 72310 | Boone | 120th St | Ioway Creek | 42.180540 | -93.747712 | Posted | 12 | 0800066 |
| 72460 | Boone | W Ave | Ioway Creek | 42.156435 | -93.737292 | Posted | 3 | 0801073 |
| 72600 | Boone | 150th St | Beaver Creek | 42.136954 | -94.088615 | Posted | 3 | 0800119 |
| 72680 | Boone | F Ave | Beaver Creek | 42.041371 | -94.067738 | Posted | 8 | 0800657 |
| 72830 | Boone | 250th St | Beaver Creek | 41.992207 | -94.043329 | Posted | 10 | 0800322 |
| 72920 | Boone | R Ave | Unnamed creek | 41.958882 | -93.834439 | Posted | 20 | 0800907 |
| 73040 | Boone | 280th St | Beaver Creek | 41.948672 | -94.027940 | Closed |   | 0800390 |
| 73140 | Boone | 290th St | Beaver Creek | 41.934121 | -94.022981 | Posted | 20 | 0800413 |
| 73180 | Boone | 300th St | Beaver Creek | 41.919674 | -94.015569 | Posted | 5 | 0800435 |
| 312120 | Story | 110th St | South Skunk River | 42.195062 | -93.587580 | Closed |   | 8501154 |
| 312160 | Story | 610th Ave | Branch Indian Creek | 42.145810 | -93.484662 | Posted | 10 | 8501877 |
| 312310 | Story | 150th St | South Skunk River | 42.137030 | -93.591154 | Posted | 23 | 8501250 |
| 312380 | Story | 150th St | Indian Creek | 42.137014 | -93.452649 | Posted | 12 | 8501257 |
| 312530 | Story | 160th St | South Skunk River | 42.122591 | -93.598167 | Posted | 8 | 8501274 |
| 312600 | Story | 170th St | Indian Creek | 42.108069 | -93.440812 | Posted | 3 | 8501306 |
| 312720 | Story | 500th Ave | Ioway Creek | 42.106613 | -93.698458 | Closed |   | 8501665 |
| 312750 | Story | 520th Ave | Ioway Creek | 42.076301 | -93.659548 | Posted | 10 | 8501713 |
| 312800 | Story | 200th St | Ioway Creek | 42.064674 | -93.648141 | Posted | 10 | 8501368 |
| 312870 | Story | 220th St | Indian Creek | 42.035613 | -93.419771 | Posted | 10 | 8501413 |
| 312920 | Story | 250th St | South Skunk River | 41.992125 | -93.568311 | Posted | 5 | 8501448 |
| 312980 | Story | 310th St | Indian Creek | 41.905235 | -93.409228 | Posted | 8 | 8501596 |
| 313060 | Story | 320th St | South Skunk River | 41.890737 | -93.494453 | Posted | 12 | 8501614 |
| 313150 | Story | 590th Ave | Branch S. Skunk River | 41.887140 | -93.523543 | Posted | 12 | 8501848 |
| 313310 | Story | 340th St | South Skunk River | 41.861730 | -93.412186 | Closed |   | 8501648 |

## roads\_boone\_story.geojson

[Open the file](inputs/roads_boone_story.geojson) · map data, 697 KB

```
{"type":"FeatureCollection","name":"roads_boone_story","features":[
{"type":"Feature","properties":{"SEG_ID":"0800001","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":0,"ADDR_TO":100,"MILES":1.003},"geometry":{"type":"LineString","coordinates":[[-94.16498,42.209513],[-94.14544,42.209402]]}},
{"type":"Feature","properties":{"SEG_ID":"0800002","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":100,"ADDR_TO":200,"MILES":0.995},"geometry":{"type":"LineString","coordinates":[[-94.14544,42.209402],[-94.126048,42.209402]]}},
{"type":"Feature","properties":{"SEG_ID":"0800003","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":200,"ADDR_TO":300,"MILES":0.991},"geometry":{"type":"LineString","coordinates":[[-94.126048,42.209402],[-94.106729,42.20963]]}},
{"type":"Feature","properties":{"SEG_ID":"0800004","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":300,"ADDR_TO":400,"MILES":0.996},"geometry":{"type":"LineString","coordinates":[[-94.106729,42.20963],[-94.087321,42.209597]]}},
{"type":"Feature","properties":{"SEG_ID":"0800005","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":400,"ADDR_TO":500,"MILES":0.995},"geometry":{"type":"LineString","coordinates":[[-94.087321,42.209597],[-94.06792,42.209569]]}},
{"type":"Feature","properties":{"SEG_ID":"0800006","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Earth","SERV_LVL":"B","PLAN_MPH":15,"ADDR_FROM":500,"ADDR_TO":600,"MILES":1.006},"geometry":{"type":"LineString","coordinates":[[-94.06792,42.209569],[-94.048315,42.209611]]}},
{"type":"Feature","properties":{"SEG_ID":"0800007","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":600,"ADDR_TO":700,"MILES":0.994},"geometry":{"type":"LineString","coordinates":[[-94.048315,42.209611],[-94.028943,42.209473]]}},
{"type":"Feature","properties":{"SEG_ID":"0800008","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":700,"ADDR_TO":800,"MILES":1.003},"geometry":{"type":"LineString","coordinates":[[-94.028943,42.209473],[-94.009399,42.209574]]}},
{"type":"Feature","properties":{"SEG_ID":"0800009","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":800,"ADDR_TO":900,"MILES":1.0},"geometry":{"type":"LineString","coordinates":[[-94.009399,42.209574],[-93.989902,42.209535]]}},
{"type":"Feature","properties":{"SEG_ID":"0800010","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":900,"ADDR_TO":1000,"MILES":0.983},"geometry":{"type":"LineString","coordinates":[[-93.989902,42.209535],[-93.970742,42.209589]]}},
{"type":"Feature","properties":{"SEG_ID":"0800011","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1100,"ADDR_TO":1200,"MILES":0.991},"geometry":{"type":"LineString","coordinates":[[-93.951154,42.209598],[-93.931839,42.209437]]}},
{"type":"Feature","properties":{"SEG_ID":"0800012","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1200,"ADDR_TO":1300,"MILES":1.001},"geometry":{"type":"LineString","coordinates":[[-93.931839,42.209437],[-93.912331,42.20953]]}},
{"type":"Feature","properties":{"SEG_ID":"0800013","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1300,"ADDR_TO":1400,"MILES":0.994},"geometry":{"type":"LineString","coordinates":[[-93.912331,42.20953],[-93.892953,42.209513]]}},
{"type":"Feature","properties":{"SEG_ID":"0800014","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1400,"ADDR_TO":1500,"MILES":1.007},"geometry":{"type":"LineString","coordinates":[[-93.892953,42.209513],[-93.873332,42.209581]]}},
{"type":"Feature","properties":{"SEG_ID":"0800015","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1500,"ADDR_TO":1600,"MILES":0.998},"geometry":{"type":"LineString","coordinates":[[-93.873332,42.209581],[-93.853877,42.209525]]}},
{"type":"Feature","properties":{"SEG_ID":"0800016","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1600,"ADDR_TO":1700,"MILES":0.996},"geometry":{"type":"LineString","coordinates":[[-93.853877,42.209525],[-93.834468,42.209589]]}},
{"type":"Feature","properties":{"SEG_ID":"0800017","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Earth","SERV_LVL":"B","PLAN_MPH":15,"ADDR_FROM":1700,"ADDR_TO":1800,"MILES":1.0},"geometry":{"type":"LineString","coordinates":[[-93.834468,42.209589],[-93.814981,42.209478]]}},
{"type":"Feature","properties":{"SEG_ID":"0800018","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1800,"ADDR_TO":1900,"MILES":0.984},"geometry":{"type":"LineString","coordinates":[[-93.814981,42.209478],[-93.7958,42.209513]]}},
{"type":"Feature","properties":{"SEG_ID":"0800019","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1900,"ADDR_TO":2000,"MILES":1.011},"geometry":{"type":"LineString","coordinates":[[-93.7958,42.209513],[-93.776089,42.209425]]}},
{"type":"Feature","properties":{"SEG_ID":"0800020","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":2000,"ADDR_TO":2100,"MILES":0.983},"geometry":{"type":"LineString","coordinates":[[-93.776089,42.209425],[-93.756926,42.209372]]}},
{"type":"Feature","properties":{"SEG_ID":"0800021","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":2100,"ADDR_TO":2200,"MILES":1.01},"geometry":{"type":"LineString","coordinates":[[-93.756926,42.209372],[-93.737247,42.209527]]}},
{"type":"Feature","properties":{"SEG_ID":"0800022","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":2200,"ADDR_TO":2300,"MILES":0.99},"geometry":{"type":"LineString","coordinates":[[-93.737247,42.209527],[-93.71795,42.209379]]}},
{"type":"Feature","properties":{"SEG_ID":"0800023","COUNTY":"Boone","NAME":"100th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":2300,"ADDR_TO":2400,"MILES":0.992},"geometry":{"type":"LineString","coordinates":[[-93.71795,42.209379],[-93.698609,42.209539]]}},
{"type":"Feature","properties":{"SEG_ID":"0800024","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":0,"ADDR_TO":100,"MILES":0.998},"geometry":{"type":"LineString","coordinates":[[-94.165117,42.194952],[-94.145667,42.194928]]}},
{"type":"Feature","properties":{"SEG_ID":"0800025","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":100,"ADDR_TO":200,"MILES":1.012},"geometry":{"type":"LineString","coordinates":[[-94.145667,42.194928],[-94.125953,42.195055]]}},
{"type":"Feature","properties":{"SEG_ID":"0800026","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":200,"ADDR_TO":300,"MILES":0.982},"geometry":{"type":"LineString","coordinates":[[-94.125953,42.195055],[-94.106811,42.19503]]}},
{"type":"Feature","properties":{"SEG_ID":"0800027","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":300,"ADDR_TO":400,"MILES":0.997},"geometry":{"type":"LineString","coordinates":[[-94.106811,42.19503],[-94.087384,42.195012]]}},
{"type":"Feature","properties":{"SEG_ID":"0800028","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":400,"ADDR_TO":500,"MILES":1.008},"geometry":{"type":"LineString","coordinates":[[-94.087384,42.195012],[-94.067745,42.194951]]}},
{"type":"Feature","properties":{"SEG_ID":"0800029","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":500,"ADDR_TO":600,"MILES":0.99},"geometry":{"type":"LineString","coordinates":[[-94.067745,42.194951],[-94.048448,42.194996]]}},
{"type":"Feature","properties":{"SEG_ID":"0800030","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":600,"ADDR_TO":700,"MILES":1.01},"geometry":{"type":"LineString","coordinates":[[-94.048448,42.194996],[-94.028767,42.195093]]}},
{"type":"Feature","properties":{"SEG_ID":"0800031","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":700,"ADDR_TO":800,"MILES":0.982},"geometry":{"type":"LineString","coordinates":[[-94.028767,42.195093],[-94.009641,42.195061]]}},
{"type":"Feature","properties":{"SEG_ID":"0800032","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":800,"ADDR_TO":900,"MILES":1.006},"geometry":{"type":"LineString","coordinates":[[-94.009641,42.195061],[-93.990043,42.19491]]}},
{"type":"Feature","properties":{"SEG_ID":"0800033","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Earth","SERV_LVL":"B","PLAN_MPH":15,"ADDR_FROM":900,"ADDR_TO":1000,"MILES":1.002},"geometry":{"type":"LineString","coordinates":[[-93.990043,42.19491],[-93.970522,42.194888]]}},
{"type":"Feature","properties":{"SEG_ID":"0800034","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1100,"ADDR_TO":1200,"MILES":0.986},"geometry":{"type":"LineString","coordinates":[[-93.951074,42.195082],[-93.931871,42.194952]]}},
{"type":"Feature","properties":{"SEG_ID":"0800035","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1200,"ADDR_TO":1300,"MILES":1.007},"geometry":{"type":"LineString","coordinates":[[-93.931871,42.194952],[-93.912246,42.194995]]}},
{"type":"Feature","properties":{"SEG_ID":"0800036","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1300,"ADDR_TO":1400,"MILES":0.995},"geometry":{"type":"LineString","coordinates":[[-93.912246,42.194995],[-93.892859,42.195135]]}},
{"type":"Feature","properties":{"SEG_ID":"0800037","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1400,"ADDR_TO":1500,"MILES":1.0},"geometry":{"type":"LineString","coordinates":[[-93.892859,42.195135],[-93.873369,42.195]]}},
{"type":"Feature","properties":{"SEG_ID":"0800038","COUNTY":"Boone","NAME":"110th St","ROUTE":null,"CLASS":"County local","SURFACE":"Gravel","SERV_LVL":"A","PLAN_MPH":35,"ADDR_FROM":1500,"ADDR_TO":1600,"MILES":0.997},"geometry":{"type":"LineString","coordinates":[[-93.873369,42.195],[-93.853943,42.194975]]}},

… (the rest is in the original file)
```
