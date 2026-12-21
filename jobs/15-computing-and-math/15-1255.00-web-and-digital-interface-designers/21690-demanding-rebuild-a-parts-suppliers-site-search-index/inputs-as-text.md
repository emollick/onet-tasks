# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## counter-names.docx

[Open the file](inputs/counter-names.docx) · Word document, 37 KB

#### What they call it

Tammy asked me to write down what people say at the counter and on the phone and what they walk out with. Not in any order. P. Murray, Nov 5

| What they say                                                   | What it is                                                                                        |
|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Pop-off, pop valve, blow-off valve, relief, safety              | Safety valve or relief valve. All the same thing to them.                                         |
| Sight glass, site glass, water glass, gage glass, the tube      | Gauge glass                                                                                       |
| Pigtail, curly pipe, loop                                       | Siphon                                                                                            |
| Hisser, whistler, air valve, spitter                            | Radiator air vent                                                                                 |
| Bleeder, petcock, air key thing                                 | Bleeder. Sometimes they mean the key.                                                             |
| Cut-off, cutoff, LWCO, float box, "the thing that shuts it off" | Low water cut-off                                                                                 |
| Auto fill, auto feeder, uni-match                               | Water feeder. Hot water people say auto fill and mean the fill valve.                             |
| PRV                                                             | Plumbers mean the fill valve. Homeowners read it off the internet and mean the relief valve. Ask. |
| Pump, circ, recirculator, booster                               | Circulator                                                                                        |
| The red pump                                                    | C100, or parts for one                                                                            |
| Extrol, bladder tank, pressure tank, the propane-looking thing  | Diaphragm expansion tank                                                                          |
| Ceiling tank, joist tank, cushion tank                          | Steel compression tank                                                                            |
| Pressure switch, steam switch, the gray box with the screw      | Steam pressure control                                                                            |
| Ounce control, vapor control                                    | A408                                                                                              |
| Boiler thermostat, water temp control                           | Aquastat                                                                                          |
| Temp gauge, altitude gauge, boilermeter                         | Tridicator                                                                                        |
| Trap guts, innards, thermo disc, insert                         | Trap cage unit                                                                                    |
| Spud, tailpiece, nut and tail                                   | Half of a radiator union. Comes with the valve.                                                   |
| Internal wrench, spud key, step wrench                          | Spud wrench                                                                                       |
| Bleeder key, clock key, skate key                               | Radiator key                                                                                      |
| Thermocoupler, pilot sensor, thermo                             | Thermocouple                                                                                      |
| Millivolt generator, powerpile                                  | Thermopile                                                                                        |
| Igniter box, spark box                                          | Spark module                                                                                      |
| Motor for zone valve, actuator, power head                      | Zone valve head                                                                                   |
| 8-way, boiler soap                                              | Steam boiler cleaner                                                                              |
| Stop leak, liquid sealer, pepper                                | Boiler leak sealer                                                                                |
| Boiler dope, stove cement, fire clay                            | Furnace cement                                                                                    |
| Door rope, stove rope                                           | Rope gasket                                                                                       |
| Pipe wrap, lagging, jacket                                      | Pipe insulation                                                                                   |
| Knocking, hammering, clanking, banging                          | Water hammer. Send them to the guide before they buy anything.                                    |
| Surging, bouncing water, throwing water                         | Dirty boiler                                                                                      |
| Feet, shims, risers                                             | Pitch pads                                                                                        |
| Slant radiator valve                                            | Angle valve                                                                                       |
| TRV, "the Danish thing", numbered knob                          | Thermostatic radiator valve. Find out if it is one pipe.                                          |
| Furnace                                                         | They almost always mean the boiler, till they say filter.                                         |

Sizes: they say "inch and a quarter", "1 1/4", "1-1/4", "1.25". Vents they give you the number, "a number 4" or "#4". Pounds are "15 pound", "15#", "15 lb".

Old numbers: they read the tag out loud. It is hardly ever our number. It is the maker's number, and half the time the part is three models back.

## item-master-export.eml

[Open the file](inputs/item-master-export.eml) · email, 1 KB

```
From: Kathleen Rios <kathleen.rios@carondeletboiler.com>
To: Tammy Choi <tammy.choi@carondeletboiler.com>
Date: Fri, 06 Nov 2026 10:03:12 -0600
Subject: Item master export

Tammy,

Export attached (item-master.csv). It's the whole file because the report won't run any other way, so you get the fittings and shop supplies as well.

SUPERSEDED_BY is the number I reorder in place of the old one. If that one has been replaced too, you follow it along until you get to an active item. SS_CODE is D for replaced and N for nothing replaces it. STATUS is A active, S superseded, D dropped.

ALT_NOS is other makers' numbers and old catalog numbers for the same part, separated by semicolons. Those are good, I checked them in September.

WEB is Y if it has a page. The size and rating block on a product page comes from here, so if a size is wrong on the site tell me and I'll fix it at this end.

Kathleen Rios
Purchasing
```

## item-master.csv

[Open the file](inputs/item-master.csv) · CSV table, 31 KB

| ITEM\_NO | DESC | VENDOR | VENDOR\_PART | STATUS | SUPERSEDED\_BY | SS\_CODE | WEB | SIZE | CONN | RATING | VOLT | SERVICE | ALT\_NOS | LIST | NET\_COST |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AQ-1924 | AQUASTAT TRIPLE V1 | Ardmore | A24C | S | AQ-2124 | D | N |   |   |   |   |   |   |   | 0.00 |
| AQ-1948 | AQUASTAT HI LIMIT RELAY V1 | Ardmore | A48 | S | AQ-2048 | D | N |   |   |   |   |   |   |   | 0.00 |
| AQ-2006 | AQUASTAT STRAP-ON ARDMORE | Ardmore | A606 | A |   |   | Y | Strap-on | Pipe surface | 65 to 200 F | 120/24 V | Hot water | L606 | 74.50 | 32.78 |
| AQ-2048 | AQUASTAT HI LIMIT/RELAY ARDMORE | Ardmore | A148 | A |   |   | Y | 1/2 or 3/4 well | Immersion | 180 to 240 F | 120 V | Hot water | L148A | 196.00 | 84.28 |
| AQ-2124 | AQUASTAT TRIPLE ARDMORE | Ardmore | A124 | A |   |   | Y | 1/2 or 3/4 well | Immersion | High 180 to 240 F | 120 V | Hot water | L124C | 268.00 | 109.88 |
| AQ-2190 | WELL IMMERSION 1/2 X 3 ARDMORE | Ardmore | A190W | A |   |   | Y | 1/2 | MPT, 3 in. insertion |   |   |   | WL-12 | 23.70 | 10.90 |
| AS-7110 | SEP AIR 1 V1 | Bellrive | B110 | S | AS-7210 | D | N |   |   |   |   |   |   |   | 0.00 |
| AS-7210 | SEP AIR MICROBUBBLE 1 BELLRIVE | Bellrive | B210 | A |   |   | Y | 1 | Sweat | 150 psi, 240 F |   | Hot water | AR-1 | 104.00 | 44.72 |
| AS-7212 | SEP AIR MICROBUBBLE 1-1/4 BELLRIVE | Bellrive | B212 | A |   |   | Y | 1-1/4 | Sweat | 150 psi, 240 F |   | Hot water | AR-114 | 126.00 | 60.48 |
| AS-7312 | SCOOP AIR CI 1-1/4 BELLRIVE | Bellrive | B312 | A |   |   | Y | 1-1/4 | FPT | 125 psi |   | Hot water | SC-114 | 39.80 | 19.10 |
| AS-7407 | VLV PURGE BALL 3/4 BELLRIVE | Bellrive | B407 | A |   |   | Y | 3/4 | Sweat with hose drain | 150 psi |   | Hot water | PB-34 | 34.40 | 15.82 |
| BL-0075 | BLR GAS STM 75 MBH IN GRANDEL | Grandel | GS-75 | A |   |   | Y | 75,000 Btu/hr input | 2 in. supply | 195 sq ft EDR | 24 V | Steam | GS3 | 2940.00 | 1264.20 |
| BL-0120 | BLR GAS STM 100 MBH IN | Grandel | GS-100 | D |   | N | N |   |   |   |   |   |   |   | 0.00 |
| BL-0125 | BLR GAS STM 125 MBH IN GRANDEL | Grandel | GS-125 | A |   |   | Y | 125,000 Btu/hr input | 2 in. supply | 325 sq ft EDR | 24 V | Steam | GS4 | 3385.00 | 1489.40 |
| BL-0175 | BLR GAS STM 175 MBH IN GRANDEL | Grandel | GS-175 | A |   |   | Y | 175,000 Btu/hr input | 2-1/2 in. supply | 454 sq ft EDR | 24 V | Steam | GS5 | 3960.00 | 1900.80 |
| BL-2080 | BLR GAS HW 80 MBH IN GRANDEL | Grandel | GW-80 | A |   |   | Y | 80,000 Btu/hr input | 1-1/4 in. supply | 30 psi | 24 V | Hot water | GW3 | 2610.00 | 1252.80 |
| BL-2120 | BLR GAS HW 120 MBH IN GRANDEL | Grandel | GW-120 | A |   |   | Y | 120,000 Btu/hr input | 1-1/4 in. supply | 30 psi | 24 V | Hot water | GW4 | 2890.00 | 1271.60 |
| CH-4910 | CLEANER BLR STM QT V1 | Osage Boiler Chemical | OS-7 | S | CH-5010 | D | N |   |   |   |   |   |   |   | 0.00 |
| CH-5010 | CLEANER BLR STM QT OSAGE | Osage Boiler Chemical | OS-8 | A |   |   | Y | 1 qt | Treats up to 25 gal |   |   | Steam | S8W-Q | 18.60 | 8.00 |
| CH-5020 | TABS RUST INHIB STM 20CT OSAGE | Osage Boiler Chemical | OS-TAB | A |   |   | Y | 20 tablets | 1 tablet per 10 gal |   |   | Steam | TB-20 | 22.40 | 10.75 |
| CH-5110 | INHIBITOR HYDRONIC QT OSAGE | Osage Boiler Chemical | OS-HI | A |   |   | Y | 1 qt | Treats up to 50 gal |   |   | Hot water | HI-Q | 27.80 | 11.40 |
| CH-5120 | ANTIFREEZE PG INHIB 5 GAL OSAGE | Osage Boiler Chemical | OS-PG | A |   |   | Y | 5 gal | Use at 30 to 50 percent |   |   | Hot water | PG-5 | 118.00 | 51.92 |
| CH-5130 | SEALER LEAK BLR QT OSAGE | Osage Boiler Chemical | OS-LS | A |   |   | Y | 1 qt | Treats up to 30 gal |   |   |   | LS-Q | 34.20 | 14.71 |
| CH-5190 | STRIPS PH TEST 50CT OSAGE | Osage Boiler Chemical | OS-PH | A |   |   | Y | 50 strips | pH 4.5 to 10 |   |   |   | PH-50 | 13.90 | 6.39 |
| CP-0907 | CIRC 1/35HP CI | Corwith | C5 | S | CP-1007 | D | N |   |   |   |   |   |   |   | 0.00 |
| CP-0980 | CIRC 3-PC 1/12HP OIL | Corwith | CB-RED | S | CP-1080 | D | N |   |   |   |   |   |   |   | 0.00 |
| CP-1007 | CIRC 1/25HP CI V1 | Corwith | C7A | S | CP-1107 | D | Y |   |   |   |   |   |   |   | 0.00 |
| CP-1080 | CIRC 3-PC 1/12HP | Corwith | C100A | S | CP-1180 | D | N |   |   |   |   |   |   |   | 0.00 |
| CP-1107 | CIRC 1/25HP CI 115V CORWITH | Corwith | C7 | A |   |   | Y | Flanged | 2-bolt flange | 0 to 23 gpm, 11 ft head | 115 V | Hot water | 007-CI | 148.00 | 68.08 |
| CP-1107S | CIRC 1/25HP SS 115V CORWITH | Corwith | C7S | A |   |   | Y | Flanged | 2-bolt flange | 0 to 20 gpm, 10 ft head | 115 V | Domestic hot water | 007-SS | 279.00 | 122.76 |
| CP-1110 | CIRC 3 SPD CI 115V CORWITH | Corwith | C10 | A |   |   | Y | Flanged | 2-bolt flange | 0 to 17 gpm, 19 ft head | 115 V | Hot water | 015-3S | 164.00 | 72.16 |
| CP-1120 | CIRC ECM VAR SPD 115V CORWITH | Corwith | C20E | A |   |   | Y | Flanged | 2-bolt flange | 0 to 19 gpm, 19 ft head | 115 V | Hot water | VR20 | 239.00 | 114.72 |
| CP-1180 | CIRC 3-PC 1/12HP CI CORWITH | Corwith | C100 | A |   |   | Y | Flanged | 2-bolt flange | 0 to 33 gpm, 8 ft head | 115 V | Hot water | S-100 | 486.00 | 208.98 |
| CP-1850 | COUPLER SPRING V1 | Corwith | CK99 | S | CP-1950 | D | N |   |   |   |   |   |   |   | 0.00 |
| CP-1907 | FLANGE KIT CIRC 3/4 CORWITH | Corwith | CF34 | A |   |   | Y | 3/4 | FPT, pair with bolts and gaskets |   |   | Hot water | 110-251 | 16.80 | 8.06 |
| CP-1910 | FLANGE KIT CIRC 1 CORWITH | Corwith | CF1 | A |   |   | Y | 1 | FPT, pair with bolts and gaskets |   |   | Hot water | 110-252 | 17.60 | 7.57 |
| CP-1912 | FLANGE KIT CIRC 1-1/4 CORWITH | Corwith | CF114 | A |   |   | Y | 1-1/4 | FPT, pair with bolts and gaskets |   |   | Hot water | 110-253 | 19.20 | 7.87 |
| CP-1915 | FLANGE KIT CIRC 1-1/2 CORWITH | Corwith | CF112 | A |   |   | Y | 1-1/2 | FPT, pair with bolts and gaskets |   |   | Hot water | 110-254 | 22.90 | 9.39 |
| CP-1950 | COUPLER SPRING F/ 3-PC CIRC CORWITH | Corwith | CK100 | A |   |   | Y | Fits C100 | 1/2 in. shafts |   |   |   | 189-34 | 19.90 | 8.76 |
| CP-1955 | BRG ASSY F/ 3-PC CIRC CORWITH | Corwith | CB100 | A |   |   | Y | Fits C100 |   |   |   |   | 189-120 | 188.00 | 86.48 |
| CR-9419 | RAD CI 4 TUBE 19H PER SECT COMPTON | Compton Iron | CI419 | A |   |   | Y | 19 in. high, 4 tube | 1-1/4 tapped, bushed to suit | 1.6 sq ft EDR per section |   |   | S419 | 49.00 | 22.54 |
| CR-9425 | RAD CI 4 TUBE 25H PER SECT COMPTON | Compton Iron | CI425 | A |   |   | Y | 25 in. high, 4 tube | 1-1/4 tapped, bushed to suit | 2.0 sq ft EDR per section |   |   | S425 | 54.00 | 22.14 |
| CR-9625 | RAD CI 6 TUBE 25H PER SECT COMPTON | Compton Iron | CI625 | A |   |   | Y | 25 in. high, 6 tube | 1-1/4 tapped, bushed to suit | 3.0 sq ft EDR per section |   |   | S625 | 71.00 | 32.66 |
| CR-9710 | BASEBOARD CI 9H PER FT COMPTON | Compton Iron | CIB9 | A |   |   | Y | 9-7/8 in. high | 3/4 tapped | 3.4 sq ft EDR per foot |   |   | BB9 | 92.00 | 44.16 |
| FV-1005 | VLV PRESS REDUCING 1/2 BRS | Verrick | V100F | S | FV-1105 | D | N |   |   |   |   |   |   |   | 0.00 |
| FV-1105 | VLV PRESS REDUCING FILL 1/2 VERRICK | Verrick | V110 | A |   |   | Y | 1/2 | FPT | 10 to 25 psi, set at 12 |   | Hot water | N110-12;1156 | 52.30 | 22.49 |
| FV-1115 | VLV FILL/BACKFLOW COMBO 1/2 VERRICK | Verrick | V111 | A |   |   | Y | 1/2 | FPT | 10 to 25 psi, set at 12 |   | Hot water | N111-12 | 128.00 | 58.88 |
| FV-1205 | BACKFLOW PREV DUAL CK 1/2 VERRICK | Verrick | V90 | A |   |   | Y | 1/2 | FPT | 175 psi |   |   | 9D-12 | 74.90 | 30.71 |
| FV-1207 | BACKFLOW PREV DUAL CK 3/4 VERRICK | Verrick | V90-34 | A |   |   | Y | 3/4 | FPT | 175 psi |   |   | 9D-34 | 81.60 | 35.90 |
| GA-2930 | GAUGE STM 0-30# 3-1/2 GLASS LENS | Lindell Gauge | L2930 | S | GA-3030 | D | N |   |   |   |   |   |   |   | 0.00 |
| GA-3003 | GAUGE STM LO PRESS 0-3# LINDELL | Lindell Gauge | L3003 | A |   |   | Y | 1/4 | MPT bottom, 2-1/2 in. dial | 0 to 3 psi |   | Steam | G03-25 | 41.75 | 17.12 |
| GA-3030 | GAUGE STM 0-30# 3-1/2 DIAL LINDELL | Lindell Gauge | L3030 | A |   |   | Y | 1/4 | MPT bottom, 3-1/2 in. dial | 0 to 30 psi |   | Steam | G30-35 | 29.40 | 12.94 |
| GA-3032 | GAUGE COMPOUND 30VAC-30# LINDELL | Lindell Gauge | L3032 | A |   |   | Y | 1/4 | MPT bottom, 3-1/2 in. dial | 30 in. vacuum to 30 psi |   | Steam | GC-35 | 38.10 | 16.38 |
| GA-3075 | TRIDICATOR 0-75# V1 | Lindell Gauge | L3075 | S | GA-3175 | D | N |   |   |   |   |   |   |   | 0.00 |
| GA-3175 | TRIDICATOR 0-75# 70-320F LINDELL | Lindell Gauge | L3175 | A |   |   | Y | 1/4 | MPT back, 3-1/8 in. dial | 0 to 75 psi, 70 to 320 F |   | Hot water | TR-75 | 33.90 | 14.92 |
| GC-2060 | VLV GAS 24V 1/2X3/4 NAT | Norwin Controls | N200-NG | S | GC-3010 | D | N |   |   |   |   |   |   |   | 0.00 |
| GC-2070 | VLV GAS 24V 1/2X3/4 LP | Norwin Controls | N200-LP | S | GC-3010 | D | N |   |   |   |   |   |   |   | 0.00 |
| GC-2075 | THERMOPILE 750MV V1 | Norwin Controls | 1156 | S | GC-2275 | D | N |   |   |   |   |   |   |   | 0.00 |
| GC-2110 | MODULE SPARK IGN V1 | Norwin Controls | N761 | S | GC-3110 | D | N |   |   |   |   |   |   |   | 0.00 |

… (199 more rows and more columns in the original file)

## price-sheets.eml

[Open the file](inputs/price-sheets.eml) · email, 1 KB

```
From: Chidi Bowman <chidi.bowman@carondeletboiler.com>
To: Tammy Choi <tammy.choi@carondeletboiler.com>
Cc: Margaret Crawford <margaret.crawford@carondeletboiler.com>
Date: Thu, 05 Nov 2026 16:20:41 -0600
Subject: Price sheets in the search box

Tammy,

When the search gets redone, can the price sheets be in it? I get six or eight calls a week from account holders who know the sheet is on the site and can't find it. They type "verrick price list" or "hollis net sheet" or just "price sheet". A few of them type a part number and the word net.

There is one for each brand plus the Tower Grove one. I'd like them to come up by brand and by part number if that can be done. The passwords stay as they are. New ones go up the first week of January.

Chidi Bowman
Trade accounts
314-555-0147
```

## redirects.csv

[Open the file](inputs/redirects.csv) · CSV table, 1 KB

| from | to | code | added |
|---|---|---|---|
| /product/lw-6100/ | /product/lw-8024/ | 301 | 2023-01-09 |
| /product/lw-7524/ | /product/lw-8024/ | 301 | 2025-01-14 |
| /product/lw-7512/ | /product/lw-8012/ | 301 | 2025-01-14 |
| /product/cp-1007/ | /product/cp-1107/ | 301 | 2023-05-30 |
| /product/pc-1304/ | /product/pc-1404/ | 301 | 2022-02-11 |
| /product/zv-5907/ | /product/zv-6007/ | 301 | 2024-04-03 |
| /product/gc-2070/ | /product/gc-3010/ | 301 | 2024-10-15 |
| /product/gc-2060/ | /product/gc-3010/ | 301 | 2024-10-15 |
| /parts-old/ | /parts/ | 301 | 2022-03-30 |
| /news/holiday-hours-2023/ | /news/winter-hours-2024/ | 301 | 2024-10-31 |
| /guides/pressure-settings/ | /guides/set-steam-pressure/ | 301 | 2023-11-20 |
| /guides/glass-measuring-sheet/ | /guides/measure-gauge-glass/ | 301 | 2024-02-27 |
| /returns/ | /policies/ | 301 | 2022-01-18 |
| /hours/ | /contact-hours/ | 301 | 2022-01-18 |

## search-index.js

[Open the file](inputs/search-index.js) · JavaScript code, 129 KB

```
window.SEARCH_INDEX = {
"version": 3,
"built": "2026-01-12",
"config": {"weights": {"title": 10, "keywords": 6, "summary": 3, "body": 1}, "stop": ["a", "about", "above", "after", "all", "am", "an", "and", "any", "are", "as", "at", "be", "been", "before", "below", "but", "by", "can", "do", "does", "down", "for", "from", "had", "has", "have", "he", "her", "here", "hot", "how", "i", "if", "in", "into", "is", "it", "its", "just", "me", "more", "most", "my", "no", "not", "now", "of", "off", "on", "once", "only", "or", "other", "our", "out", "over", "own", "same", "she", "should", "so", "some", "such", "than", "that", "the", "their", "them", "then", "there", "these", "they", "this", "those", "through", "to", "too", "under", "until", "up", "very", "was", "we", "were", "what", "when", "where", "which", "while", "who", "why", "will", "with", "you", "your"], "rewrites": [], "synonyms": {}, "pins": {"hours": ["p1231"]}},
"records": [
{"id": "p1216", "url": "/guides/pressure-settings/", "type": "guide", "title": "Pressure settings", "summary": "Set the cut-in at 2 and the cut-out at 5 pounds for most houses. ...", "keywords": "", "body": "Set the cut-in at 2 and the cut-out at 5 pounds for most houses. If the far rooms are slow, go up a pound at a time.", "codes": [], "boost": 1},
{"id": "p1220", "url": "/guides/glass-measuring-sheet/", "type": "guide", "title": "Glass measuring sheet", "summary": "Print this, fill in the length of your gauge glass and fax it to ...", "keywords": "", "body": "Print this, fill in the length of your gauge glass and fax it to the counter.", "codes": [], "boost": 1},
{"id": "p322", "url": "/parts-old/", "type": "page", "title": "Parts list (old layout)", "summary": "Vents. Valves. Traps. Controls. Pumps. Tanks. Radiators. This list moved. See the new parts ...", "keywords": "", "body": "Vents. Valves. Traps. Controls. Pumps. Tanks. Radiators. This list moved. See the new parts page.", "codes": [], "boost": 1},
{"id": "p317", "url": "/sample-page/", "type": "page", "title": "Sample Page", "summary": "This is an example page. It's different from a blog post because it will ...", "keywords": "", "body": "This is an example page. It's different from a blog post because it will stay in one place and will show up in your site navigation.", "codes": [], "boost": 1},
{"id": "p1082", "url": "/product/test-product/", "type": "product", "title": "TEST DO NOT BUY safety valve", "summary": "test test checking checkout safety valve 3/4 Shipping. Orders in by 2 pm ship ...", "keywords": "", "body": "test test checking checkout safety valve 3/4 Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty. Not sure? Call the counter at 314-555-0142, Monday to Friday 7:00 to 4:30, or bring the old", "codes": [], "boost": 1},
{"id": "p206", "url": "/parts/", "type": "page", "title": "Parts", "summary": "Everything on this page is on the shelf in St. Louis unless it says ...", "keywords": "", "body": "Everything on this page is on the shelf in St. Louis unless it says otherwise. Pick a group, or type the number off your old part into the search box.", "codes": [], "boost": 1},
{"id": "p203", "url": "/", "type": "page", "title": "Home", "summary": "Steam and hot water heating parts for old St. Louis houses, churches and schools. ...", "keywords": "", "body": "Steam and hot water heating parts for old St. Louis houses, churches and schools. Counter open Monday to Friday. Type a part number in the search box, or start with the parts list or the how-to guides.", "codes": [], "boost": 1},
{"id": "p211", "url": "/guides/", "type": "page", "title": "How-to guides", "summary": "Short guides written by the people at the counter. Steam first, hot water after ...", "keywords": "", "body": "Short guides written by the people at the counter. Steam first, hot water after that, and the ones that apply to both at the end.", "codes": [], "boost": 1},
{"id": "p294", "url": "/a-z/", "type": "page", "title": "A-Z", "summary": " ...", "keywords": "", "body": "", "codes": [], "boost": 1},
{"id": "p1080", "url": "/product/th-7005/", "type": "product", "title": "TSTAT PROG 5-2 DAY ARDMORE", "summary": "No longer available. Five-two day programmable thermostat for two-wire heating. The seven-day AT5 took ...", "keywords": "", "body": "No longer available. Five-two day programmable thermostat for two-wire heating. The seven-day AT5 took its place. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty. Not sure? Call the counter at 314-555-0142, Monday", "codes": [], "boost": 1},
{"id": "p1072", "url": "/product/zv-5907/", "type": "product", "title": "VLV ZONE 2W 3/4 SWT V1 ARDMORE", "summary": "Sold out. Two-way zone valve with an end switch. Shipping. Orders in by 2 ...", "keywords": "", "body": "Sold out. Two-way zone valve with an end switch. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty. Not sure? Call the counter at 314-555-0142, Monday to Friday 7:00 to 4:30, or bring", "codes": [], "boost": 1},
{"id": "p1068", "url": "/product/pc-1304/", "type": "product", "title": "CTRL PRESS STM MERCURY ARDMORE", "summary": "Sold out. Operating control for a steam boiler with a mercury switch. We take ...", "keywords": "", "body": "Sold out. Operating control for a steam boiler with a mercury switch. We take old ones for recycling. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty. Not sure? Call the counter at", "codes": [], "boost": 1},
{"id": "p1064", "url": "/product/cp-1007/", "type": "product", "title": "CIRC 1/25HP CI V1 CORWITH", "summary": "Sold out. Wet-rotor pump for one zone or a small house. Shipping. Orders in ...", "keywords": "", "body": "Sold out. Wet-rotor pump for one zone or a small house. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty. Not sure? Call the counter at 314-555-0142, Monday to Friday 7:00 to 4:30,", "codes": [], "boost": 1},
{"id": "p484", "url": "/product/vh-3012/", "type": "product", "title": "VENT COIN OP 1/8 TAMM", "summary": "Opened with a dime or a small screwdriver. Common on baseboard elbows. Lets trapped ...", "keywords": "", "body": "Opened with a dime or a small screwdriver. Common on baseboard elbows. Lets trapped air out of a hot water system so the water can circulate. Close off the fill and let the pressure down before you change one. Do not use on steam radiators. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts", "codes": [], "boost": 1},
{"id": "p274", "url": "/privacy/", "type": "page", "title": "Privacy", "summary": "We keep your name, address and order history so we can fill orders and ...", "keywords": "", "body": "We keep your name, address and order history so we can fill orders and answer questions about them. We don't sell any of it. The site counts searches and page visits.", "codes": [], "boost": 1},
{"id": "p279", "url": "/terms/", "type": "page", "title": "Terms of sale", "summary": "Prices may change without notice. Gas, electrical and pressure parts should be installed by ...", "keywords": "", "body": "Prices may change without notice. Gas, electrical and pressure parts should be installed by a qualified person. Missouri law applies.", "codes": [], "boost": 1},
{"id": "p572", "url": "/product/sv-1507/", "type": "product", "title": "VLV SFTY STM 3/4 15# VERRICK", "summary": "Covers most single-family boilers. Pops wide open at its set pressure and stays open ...", "keywords": "", "body": "Covers most single-family boilers. Pops wide open at its set pressure and stays open until the pressure drops. Mount it upright on the boiler with no shutoff between, and pipe the discharge to within six inches of the floor. The capacity on the tag must be at least the boiler's output. Not for hot water boilers. A hot water boiler needs a relief valve set to match its own rating.", "codes": [], "boost": 1},
{"id": "p795", "url": "/product/cp-1907/", "type": "product", "title": "FLANGE KIT CIRC 3/4 CORWITH", "summary": "Pair of flanges, bolts, nuts and gaskets. Moves water round a closed heating system. ...", "keywords": "", "body": "Pair of flanges, bolts, nuts and gaskets. Moves water round a closed heating system. Set it with the shaft level, whichever way the pipe runs. Cast iron pumps are for closed heating systems and must not carry drinking water. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt.", "codes": [], "boost": 1},
{"id": "p846", "url": "/product/zv-6103/", "type": "product", "title": "RELAY PUMP 3 ZONE ARDMORE", "summary": "Runs three pumps from three thermostats, with a priority zone for an indirect tank. ...", "keywords": "", "body": "Runs three pumps from three thermostats, with a priority zone for an indirect tank. Wire it with 18 gauge thermostat cable and leave a service loop. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year", "codes": [], "boost": 1},
{"id": "p718", "url": "/product/aq-2124/", "type": "product", "title": "AQUASTAT TRIPLE ARDMORE", "summary": "High limit, low limit and circulator control for boilers with a tankless coil. Opens ...", "keywords": "", "body": "High limit, low limit and circulator control for boilers with a tankless coil. Opens or closes a circuit by water temperature. Not for steam pressure. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's", "codes": [], "boost": 1},
{"id": "p676", "url": "/product/lw-9120/", "type": "product", "title": "FEEDER WATER AUTO 120V M&D", "summary": "Line-voltage version of the feeder with the same gallon counter. Breaks the burner circuit ...", "keywords": "", "body": "Line-voltage version of the feeder with the same gallon counter. Breaks the burner circuit when water drops below a safe level. Test it on the first day of every heating season. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once", "codes": [], "boost": 1},
{"id": "p955", "url": "/product/cr-9425/", "type": "product", "title": "RAD CI 4 TUBE 25H PER SECT COMPTON", "summary": "The everyday slim-tube radiator. New castings, tapped for steam or hot water, primed and ...", "keywords": "", "body": "The everyday slim-tube radiator. New castings, tapped for steam or hot water, primed and ready for paint. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty. Not sure? Call the counter at 314-555-0142,", "codes": [], "boost": 1},
{"id": "p333", "url": "/parts/radiator-valves/", "type": "category", "title": "Radiator valves", "summary": "Supply valves, union elbows and thermostatic valves. Measure the pipe, not the nut. ...", "keywords": "", "body": "Supply valves, union elbows and thermostatic valves. Measure the pipe, not the nut.", "codes": [], "boost": 1},
{"id": "p435", "url": "/parts/pipe-insulation/", "type": "category", "title": "Pipe insulation and boiler repair", "summary": "Fiberglass pipe cover for steam and hot water mains, and cement and rope for ...", "keywords": "", "body": "Fiberglass pipe cover for steam and hot water mains, and cement and rope for boiler doors and flue joints.", "codes": [], "boost": 1},
{"id": "p367", "url": "/parts/aquastats/", "type": "category", "title": "Aquastats and wells", "summary": "Temperature controls for hot water boilers, circulators and zones. ...", "keywords": "", "body": "Temperature controls for hot water boilers, circulators and zones.", "codes": [], "boost": 1},
{"id": "p391", "url": "/parts/expansion-tanks/", "type": "category", "title": "Expansion tanks", "summary": "Diaphragm tanks and old-style steel compression tanks for hot water heating. ...", "keywords": "", "body": "Diaphragm tanks and old-style steel compression tanks for hot water heating.", "codes": [], "boost": 1},
{"id": "p380", "url": "/parts/circulators/", "type": "category", "title": "Circulators, flanges and pump parts", "summary": "Hot water circulating pumps, flange kits and the parts that keep an old three-piece ...", "keywords": "", "body": "Hot water circulating pumps, flange kits and the parts that keep an old three-piece pump running.", "codes": [], "boost": 1},
{"id": "p388", "url": "/parts/zone-valves/", "type": "category", "title": "Zone valves, relays and transformers", "summary": "Zone valves, replacement power heads, pump relays and the transformers that run them. ...", "keywords": "", "body": "Zone valves, replacement power heads, pump relays and the transformers that run them.", "codes": [], "boost": 1},
{"id": "p399", "url": "/parts/air-separators/", "type": "category", "title": "Air separators and purge valves", "summary": "Parts that take air out of hot water piping and keep it out. ...", "keywords": "", "body": "Parts that take air out of hot water piping and keep it out.", "codes": [], "boost": 1},
{"id": "p926", "url": "/product/gc-3020/", "type": "product", "title": "VLV GAS IID 24V 3/4 NAT NORWIN", "summary": "For boilers with an intermittent pilot and a spark module. Turn the gas off ...", "keywords": "", "body": "For boilers with an intermittent pilot and a spark module. Turn the gas off at the cock and check every joint you open with soap solution. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year", "codes": [], "boost": 1},
{"id": "p604", "url": "/product/rl-3008/", "type": "product", "title": "VLV RELIEF HW 3/4 30# FXF VERRICK", "summary": "Same valve with a female inlet. Opens when the boiler pressure climbs past its ...", "keywords": "", "body": "Same valve with a female inlet. Opens when the boiler pressure climbs past its setting. If yours drips every time the boiler runs, look at the expansion tank before you blame the valve. Pipe the discharge to within six inches of the floor. Never fit one to a steam boiler. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250", "codes": [], "boost": 1},
{"id": "p344", "url": "/parts/steam-safety-valves/", "type": "category", "title": "Steam safety valves", "summary": "Fifteen-pound safety valves for low-pressure steam boilers. Match or beat the output on the ...", "keywords": "", "body": "Fifteen-pound safety valves for low-pressure steam boilers. Match or beat the output on the boiler plate.", "codes": [], "boost": 1},
{"id": "p402", "url": "/parts/fill-valves/", "type": "category", "title": "Pressure reducing (fill) valves and backflow preventers", "summary": "Valves that fill a hot water boiler from the house supply and hold the ...", "keywords": "", "body": "Valves that fill a hot water boiler from the house supply and hold the cold pressure, and the backflow preventers that go with them.", "codes": [], "boost": 1},
{"id": "p369", "url": "/parts/boiler-gauges/", "type": "category", "title": "Boiler gauges", "summary": "Steam pressure gauges, low-pressure gauges and combination temperature and pressure gauges. ...", "keywords": "", "body": "Steam pressure gauges, low-pressure gauges and combination temperature and pressure gauges.", "codes": [], "boost": 1},
{"id": "p411", "url": "/parts/cast-iron-radiators/", "type": "category", "title": "Cast iron radiators and baseboard", "summary": "New cast iron radiators and baseboard, made to order in four to six weeks, ...", "keywords": "", "body": "New cast iron radiators and baseboard, made to order in four to six weeks, and small stock sizes at the counter.", "codes": [], "boost": 1},
{"id": "p331", "url": "/parts/main-vents/", "type": "category", "title": "Main vents for steam", "summary": "Big vents that go at the end of the steam main. Vent the main ...", "keywords": "", "body": "Big vents that go at the end of the steam main. Vent the main first and the radiators fill evenly and quietly.", "codes": [], "boost": 1},
{"id": "p701", "url": "/product/pc-1451/", "type": "product", "title": "SIPHON PIGTAIL BRS 1/4 X 180 LINDELL", "summary": "Brass loop that won't rust shut. Straight pattern. Cuts the burner off when steam ...", "keywords": "", "body": "Brass loop that won't rust shut. Straight pattern. Cuts the burner off when steam reaches the setting. House systems want to run at 2 psi or less. Mount it on a siphon with water in the loop. Hot water boilers use an aquastat, not this. Shipping. Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270. Returns. Unopened parts", "codes": [], "boost": 1},
{"id": "p338", "url": "/parts/steam-traps/", "type": "category", "title": "Steam traps and repair elements", "summary": "Thermostatic and float traps for two-pipe steam, and the cage units that fix an ...", "keywords": "", "body": "Thermostatic and float traps for two-pipe steam, and the cage units that fix an old trap without taking the body off the pipe.", "codes": [], "boost": 1},
{"id": "p403", "url": "/parts/gas-controls/", "type": "category", "title": "Gas valves, pilots and ignition", "summary": "Gas valves, thermocouples, pilot parts and spark modules for boilers. Gas work should be ...", "keywords": "", "body": "Gas valves, thermocouples, pilot parts and spark modules for boilers. Gas work should be done by somebody trained to do it and tested for leaks.", "codes": [], "boost": 1},
{"id": "p357", "url": "/parts/low-water-cut-offs/", "type": "category", "title": "Low water cut-offs and water feeders", "summary": "Controls that shut the burner off when the boiler runs low on water, the ...", "keywords": "", "body": "Controls that shut the burner off when the boiler runs low on water, the feeders that work with them, and parts for both.", "codes": [], "boost": 1},

… (the rest is in the original file)
```

## search-log.csv

[Open the file](inputs/search-log.csv) · CSV table, 25 KB

| query | source | searches | no\_full\_match | clicks | most\_clicked | last\_seen |
|---|---|---|---|---|---|---|
| radiator air vent | web | 412 | 0 | 263 | /parts/radiator-air-vents/ | 2026-10-16 |
| radiator valve | web | 377 | 0 | 187 | /parts/radiator-valves/ | 2026-09-13 |
| hours | web | 318 | 0 | 30 | /news/winter-hours-2025/ | 2026-10-22 |
| air vent | web | 288 | 0 | 170 | /parts/radiator-air-vents/ | 2026-09-16 |
| sight glass | web | 264 | 264 | 147 | /parts/gauge-glass/ | 2026-09-27 |
| radiator vent | web | 241 | 0 | 137 | /parts/radiator-air-vents/ | 2026-10-18 |
| radiator covers | web | 236 | 0 | 123 | /faq/ | 2026-10-15 |
| expansion tank | web | 233 | 0 | 157 | /parts/expansion-tanks/ | 2026-10-23 |
| circulator pump | web | 226 | 0 | 126 | /parts/circulators/ | 2026-09-18 |
| boiler | web | 217 | 0 | 88 | /parts/boilers/ | 2026-10-06 |
| test | kiosk | 212 | 0 | 18 | /product/test-product/ | 2026-10-02 |
| safety valve | web | 203 | 0 | 114 | /parts/steam-safety-valves/ | 2026-10-17 |
| steam trap | web | 198 | 0 | 114 | /parts/steam-traps/ | 2026-10-26 |
| thermocouple | web | 191 | 0 | 112 | /product/gc-2224/ | 2026-10-28 |
| low water cutoff | web | 187 | 187 | 96 | /parts/low-water-cut-offs/ | 2026-10-01 |
| cast iron radiator | web | 186 | 0 | 99 | /parts/cast-iron-radiators/ | 2026-09-04 |
| no heat | web | 184 | 0 | 8 | /guides/zone-valve-trouble/ | 2026-10-19 |
| pop off valve | web | 176 | 0 | 17 | /product/sv-1507/ | 2026-10-23 |
| radiator key | web | 167 | 0 | 110 | /product/vh-3020/ | 2026-10-03 |
| thermostat | web | 161 | 0 | 100 | /parts/thermostats/ | 2026-10-24 |
| circulator | web | 158 | 0 | 85 | /parts/circulators/ | 2026-10-24 |
| steam boiler | web | 152 | 0 | 69 | /parts/boilers/ | 2026-10-16 |
| pump | web | 149 | 0 | 85 | /parts/circulators/ | 2026-10-28 |
| zone valve | web | 147 | 0 | 86 | /parts/zone-valves/ | 2026-09-23 |
| how to bleed a radiator | web | 143 | 0 | 17 | /product/vh-3040/ | 2026-10-11 |
| boiler relief valve | web | 142 | 0 | 81 | /parts/relief-valves/ | 2026-10-20 |
| aquastat | web | 139 | 0 | 87 | /parts/aquastats/ | 2026-09-14 |
| gas valve | web | 134 | 0 | 67 | /parts/gas-controls/ | 2026-10-12 |
| low water cut off | web | 133 | 0 | 68 | /parts/low-water-cut-offs/ | 2026-09-24 |
| steam vent | web | 131 | 0 | 67 | /parts/radiator-air-vents/ | 2026-10-28 |
| saturday hours | web | 122 | 0 | 10 | /news/holiday-hours-2023/ | 2026-10-23 |
| pigtail | web | 121 | 0 | 8 | /product/pc-1451/ | 2026-10-12 |
| steam radiator vent | web | 119 | 0 | 63 | /parts/radiator-air-vents/ | 2026-10-03 |
| 30 psi relief valve | web | 118 | 118 | 60 | /product/rl-3007/ | 2026-09-12 |
| gauge glass | web | 117 | 0 | 64 | /parts/gauge-glass/ | 2026-09-20 |
| banging pipes | web | 112 | 0 | 16 | /product/st-5107/ | 2026-10-04 |
| returns | web | 109 | 0 | 49 | /policies/ | 2026-10-14 |
| lwco | web | 104 | 0 | 6 | /product/lw-8024/ | 2026-09-16 |
| steam relief valve | web | 97 | 0 | 9 | /product/rl-3008/ | 2026-10-06 |
| bleed radiator | web | 97 | 0 | 4 | /product/vh-3040/ | 2026-09-24 |
| store hours | web | 94 | 94 | 4 | /news/holiday-hours-2023/ | 2026-10-14 |
| boiler pump | web | 93 | 0 | 11 | /product/aq-2048/ | 2026-09-26 |
| bleeder | web | 93 | 0 | 49 | /parts/bleeders/ | 2026-09-07 |
| radiator cover | web | 91 | 0 | 52 | /faq/ | 2026-10-01 |
| pop-off | web | 91 | 0 | 7 | /product/sv-1507/ | 2026-09-22 |
| safety valve | kiosk | 88 | 0 | 9 | /product/test-product/ | 2026-10-22 |
| hot water boiler | web | 88 | 0 | 32 | /parts/boilers/ | 2026-10-16 |
| bleeder valve | web | 88 | 88 | 29 | /parts/bleeders/ | 2026-09-17 |
| m67 | web | 88 | 0 | 10 | /product/lw-6795/ | 2026-10-06 |
| return policy | web | 87 | 87 | 41 | /policies/ | 2026-09-16 |
| water hammer | web | 86 | 0 | 49 | /guides/banging-pipes/ | 2026-10-08 |
| trv | web | 84 | 0 | 51 | /product/rd-4320/ | 2026-10-24 |
| boiler gauge | web | 84 | 0 | 56 | /parts/boiler-gauges/ | 2026-10-14 |
| pressure control | web | 83 | 0 | 50 | /parts/pressure-controls/ | 2026-10-24 |
| water feeder | web | 79 | 0 | 39 | /parts/low-water-cut-offs/ | 2026-10-23 |
| radiator cold | web | 77 | 0 | 48 | /guides/radiator-cold-one-pipe/ | 2026-10-15 |
| steam gauge | web | 76 | 0 | 39 | /product/ga-3030/ | 2026-10-06 |
| gauge glass | kiosk | 74 | 0 | 11 | /parts/gauge-glass/ | 2026-10-10 |
| adjustable radiator vent | web | 74 | 0 | 11 | /guides/choose-vent-size/ | 2026-10-28 |

… (425 more rows in the original file)

## search-notes.txt

[Open the file](inputs/search-notes.txt) · text, 3 KB

```
SEARCH NOTES                                         J. Soto, 2025-01-30, last touched 2026-01-12

Three files do the search:
  site-search.js    the engine. Web site and counter kiosk both load it. Leave it alone.
  search.html       the results page. Same.
  search-index.js   the data. One statement: window.SEARCH_INDEX = { ... };

Put all three and site.css in one folder and open search.html in a browser. It runs from the
folder, no server. search.html?q=gauge+glass works too. The engine also loads in node.

Publishing: search-index.js is a plain file at https://www.carondeletboiler.com/search-index.js.
The kiosk picks up the new one overnight.

SIZE
  Keep search-index.js under 150,000 bytes. The host doesn't compress .js, the kiosk is an old
  tablet, and half our customers are on a phone in a basement.

TOP LEVEL
  version   3
  built     YYYY-MM-DD
  config    see below
  records   array

RECORD
  id         your choice, unique
  url        root-relative, trailing slash on pages (/product/va-1040/). PDFs use their own path.
  type       product, category, guide, page, document, notice or news. Sets the label on the result.
  title      shown as the link
  summary    shown under the link
  keywords   not shown. String or array.
  body       not shown. String or array.
  codes      array of part numbers. Punctuation and case don't matter. When one hits, the result
             says "Matched part number: ..." and shows it as you typed it here.
  boost      multiplier, 1 if left out

CONFIG
  weights    title 10, keywords 6, summary 3, body 1 unless you change them
  stop       words to ignore in a query
  rewrites   [["find","replace"], ...] Plain text, not patterns. Run top to bottom on the query
             AND on every record before anything is split into words. A space goes on each side of
             the replacement.
  synonyms   {"what they type": ["what to also look for", ...]} One way only. Keys can be up to
             four words, and so can the values. The longest key wins.
  pins       {"query": ["id","id"]} puts those records on top for that exact query. 25 at most.
             The engine ignores the rest.

HOW IT MATCHES
  1. Accents, fancy quotes and fraction characters are turned into plain ones. Lower case.
  2. Rewrites.
  3. Split on anything that isn't a letter or digit. One-character words are thrown away.
     A final s comes off. Nothing cleverer than that.
  4. Every word left in the query has to be somewhere in the record, or a synonym for it does.
     A word scores once, at the best field it's found in. Repeating it does nothing.
     The last word typed can match the start of a longer word, for half.
  5. If nothing has every word, it shows the closest pages and says so.
  6. Part numbers are checked separately against codes, the whole query first and then each
     word of it. Three characters minimum, and there has to be a digit. An exact hit goes above
     everything else. Four characters or more will match the start of a code.
  7. Ties go in the order the records are in the file.

The index on the site now came out of the WordPress plugin: title, then the first 70 words.
I never got round to the rest of it.
```

## search.html

[Open the file](inputs/search.html) · web page, 3 KB

```
Search - Carondelet Boiler & Radiator Supply 

 Skip to main content 
  
   Carondelet Boiler & Radiator Supply  Steam and hot water heating parts since 1938  
    
      Parts 

      How-to guides 

      A–Z index 

      Contact and hours 

      Trade accounts 

   Search parts and guides

     Part number, name or problem 
     
     Search 

  7318 South Broadway, St. Louis, MO 63111 · 314-555-0142 · counter@carondeletboiler.com
```

## site-export.xml

[Open the file](inputs/site-export.xml) · XML, 458 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!-- generator="WordPress/6.8.2" created="2026-11-09 08:12" -->
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel>
  <title>Carondelet Boiler &amp; Radiator Supply</title>
  <link>https://www.carondeletboiler.com</link>
  <description>Steam and hot water heating parts since 1938</description>
  <pubDate>Mon, 09 Nov 2026 08:12:00 +0000</pubDate>
  <language>en-US</language>
  <wp:wxr_version>1.2</wp:wxr_version>
  <wp:base_site_url>https://www.carondeletboiler.com</wp:base_site_url>
  <item>
    <title><![CDATA[Pressure settings]]></title>
    <link>https://www.carondeletboiler.com/guides/pressure-settings/</link>
    <pubDate>Tue, 12 Nov 2019 13:15:00 +0000</pubDate>
    <dc:creator><![CDATA[pedro.murray]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=1216</guid>
    <content:encoded><![CDATA[<p>Set the cut-in at 2 and the cut-out at 5 pounds for most houses. If the far rooms are slow, go up a pound at a time.</p>]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>1216</wp:post_id>
    <wp:post_date>2019-11-12 13:15:00</wp:post_date>
    <wp:post_name><![CDATA[pressure-settings]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>guide</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
  </item>
  <item>
    <title><![CDATA[Glass measuring sheet]]></title>
    <link>https://www.carondeletboiler.com/guides/glass-measuring-sheet/</link>
    <pubDate>Tue, 04 Feb 2020 15:38:00 +0000</pubDate>
    <dc:creator><![CDATA[pedro.murray]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=1220</guid>
    <content:encoded><![CDATA[<p>Print this, fill in the length of your gauge glass and fax it to the counter.</p>]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>1220</wp:post_id>
    <wp:post_date>2020-02-04 15:38:00</wp:post_date>
    <wp:post_name><![CDATA[glass-measuring-sheet]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>guide</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
  </item>
  <item>
    <title><![CDATA[Parts list (old layout)]]></title>
    <link>https://www.carondeletboiler.com/parts-old/</link>
    <pubDate>Tue, 09 Mar 2021 13:54:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=322</guid>
    <content:encoded><![CDATA[<p>Vents. Valves. Traps. Controls. Pumps. Tanks. Radiators. This list moved. See the new parts page.</p>]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>322</wp:post_id>
    <wp:post_date>2021-03-09 13:54:00</wp:post_date>
    <wp:post_name><![CDATA[parts-old]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>page</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
  </item>
  <item>
    <title><![CDATA[Sample Page]]></title>
    <link>https://www.carondeletboiler.com/sample-page/</link>
    <pubDate>Wed, 02 Jun 2021 11:21:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=317</guid>
    <content:encoded><![CDATA[<p>This is an example page. It's different from a blog post because it will stay in one place and will show up in your site navigation.</p>]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>317</wp:post_id>
    <wp:post_date>2021-06-02 11:21:00</wp:post_date>
    <wp:post_name><![CDATA[sample-page]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>page</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
  </item>
  <item>
    <title><![CDATA[TEST DO NOT BUY safety valve]]></title>
    <link>https://www.carondeletboiler.com/product/test-product/</link>
    <pubDate>Thu, 03 Jun 2021 11:51:00 +0000</pubDate>
    <dc:creator><![CDATA[kathleen.rios]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=1082</guid>
    <content:encoded><![CDATA[<p>test test checking checkout safety valve 3/4</p>
<div class="product-footer">
<p><strong>Shipping.</strong> Orders in by 2 pm ship the same day from our St. Louis warehouse. Free local delivery over $250 inside I-270.</p>
<p><strong>Returns.</strong> Unopened parts within 30 days with a receipt. Electrical and gas controls can't be returned once the box is open. One-year manufacturer's warranty.</p>
<p><strong>Not sure?</strong> Call the counter at 314-555-0142, Monday to Friday 7:00 to 4:30, or bring the old part in. Trade accounts get net pricing.</p>
<p class="prop65">WARNING: This product can expose you to chemicals including lead, which is known to the State of California to cause cancer.</p>
<ul class="related"><li><a href="/parts/gauge-glass/">Gauge glass</a></li><li><a href="/parts/steam-safety-valves/">Safety valves</a></li><li><a href="/parts/low-water-cut-offs/">Low water cut-offs</a></li><li><a href="/parts/radiator-air-vents/">Radiator air vents</a></li><li><a href="/parts/circulators/">Circulators</a></li><li><a href="/parts/expansion-tanks/">Expansion tanks</a></li></ul>
</div>]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>1082</wp:post_id>
    <wp:post_date>2021-06-03 11:51:00</wp:post_date>
    <wp:post_name><![CDATA[test-product]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>product</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:postmeta><wp:meta_key><![CDATA[_item_nos]]></wp:meta_key><wp:meta_value><![CDATA[TEST-1]]></wp:meta_value></wp:postmeta>
    <wp:postmeta><wp:meta_key><![CDATA[_price]]></wp:meta_key><wp:meta_value><![CDATA[1.00]]></wp:meta_value></wp:postmeta>
  </item>
  <item>
    <title><![CDATA[chili]]></title>
    <link>https://www.carondeletboiler.com/wp-content/uploads/2021/06/chili.jpg</link>
    <pubDate>Fri, 11 Jun 2021 15:22:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=1503</guid>
    <content:encoded><![CDATA[]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>1503</wp:post_id>
    <wp:post_date>2021-06-11 15:22:00</wp:post_date>
    <wp:post_name><![CDATA[chili.jpg]]></wp:post_name>
    <wp:status>inherit</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>attachment</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:attachment_url>https://www.carondeletboiler.com/wp-content/uploads/2021/06/chili.jpg</wp:attachment_url>
    <wp:post_mime_type>image/jpeg</wp:post_mime_type>
  </item>
  <item>
    <title><![CDATA[IMG_2217]]></title>
    <link>https://www.carondeletboiler.com/wp-content/uploads/2021/06/IMG_2217.jpg</link>
    <pubDate>Fri, 11 Jun 2021 15:39:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=1443</guid>
    <content:encoded><![CDATA[]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>1443</wp:post_id>
    <wp:post_date>2021-06-11 15:39:00</wp:post_date>
    <wp:post_name><![CDATA[IMG_2217.jpg]]></wp:post_name>
    <wp:status>inherit</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>attachment</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:attachment_url>https://www.carondeletboiler.com/wp-content/uploads/2021/06/IMG_2217.jpg</wp:attachment_url>
    <wp:post_mime_type>image/jpeg</wp:post_mime_type>
  </item>
  <item>
    <title><![CDATA[vents-lineup]]></title>
    <link>https://www.carondeletboiler.com/wp-content/uploads/2021/06/vents-lineup.jpg</link>
    <pubDate>Fri, 11 Jun 2021 15:54:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=1465</guid>
    <content:encoded><![CDATA[]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>1465</wp:post_id>
    <wp:post_date>2021-06-11 15:54:00</wp:post_date>
    <wp:post_name><![CDATA[vents-lineup.jpg]]></wp:post_name>
    <wp:status>inherit</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>attachment</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:attachment_url>https://www.carondeletboiler.com/wp-content/uploads/2021/06/vents-lineup.jpg</wp:attachment_url>
    <wp:post_mime_type>image/jpeg</wp:post_mime_type>
  </item>
  <item>
    <title><![CDATA[Thank you]]></title>
    <link>https://www.carondeletboiler.com/order-received/</link>
    <pubDate>Mon, 14 Jun 2021 12:38:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=313</guid>
    <content:encoded><![CDATA[<p>Thanks for your order. A confirmation is on its way. Will-call orders are ready in an hour, and shipped orders leave the same day if we had yours by 2 pm.</p>]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>313</wp:post_id>
    <wp:post_date>2021-06-14 12:38:00</wp:post_date>
    <wp:post_name><![CDATA[order-received]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>page</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:postmeta><wp:meta_key><![CDATA[_yoast_wpseo_meta-robots-noindex]]></wp:meta_key><wp:meta_value><![CDATA[1]]></wp:meta_value></wp:postmeta>
  </item>
  <item>
    <title><![CDATA[My account]]></title>
    <link>https://www.carondeletboiler.com/my-account/</link>
    <pubDate>Mon, 14 Jun 2021 12:03:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=312</guid>
    <content:encoded><![CDATA[[account_login]]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>312</wp:post_id>
    <wp:post_date>2021-06-14 12:03:00</wp:post_date>
    <wp:post_name><![CDATA[my-account]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>page</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:postmeta><wp:meta_key><![CDATA[_yoast_wpseo_meta-robots-noindex]]></wp:meta_key><wp:meta_value><![CDATA[1]]></wp:meta_value></wp:postmeta>
  </item>
  <item>
    <title><![CDATA[Cart]]></title>
    <link>https://www.carondeletboiler.com/cart/</link>
    <pubDate>Mon, 14 Jun 2021 15:08:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>
    <guid isPermaLink="false">https://www.carondeletboiler.com/?p=302</guid>
    <content:encoded><![CDATA[[cart]]]></content:encoded>
    <excerpt:encoded><![CDATA[]]></excerpt:encoded>
    <wp:post_id>302</wp:post_id>
    <wp:post_date>2021-06-14 15:08:00</wp:post_date>
    <wp:post_name><![CDATA[cart]]></wp:post_name>
    <wp:status>publish</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>page</wp:post_type>
    <wp:post_password><![CDATA[]]></wp:post_password>
    <wp:postmeta><wp:meta_key><![CDATA[_yoast_wpseo_meta-robots-noindex]]></wp:meta_key><wp:meta_value><![CDATA[1]]></wp:meta_value></wp:postmeta>
  </item>
  <item>
    <title><![CDATA[Parts]]></title>
    <link>https://www.carondeletboiler.com/parts/</link>
    <pubDate>Mon, 14 Jun 2021 14:00:00 +0000</pubDate>
    <dc:creator><![CDATA[jean.soto]]></dc:creator>

… (the rest is in the original file)
```

## site-search.js

[Open the file](inputs/site-search.js) · JavaScript code, 7 KB

```
/* site-search.js  -  Carondelet Boiler & Radiator Supply
 * J. Soto, rev 7, 2025-01-30
 * Runs the search box on the web site and on the counter kiosk.
 * Reads window.SEARCH_INDEX (search-index.js). Format is in search-notes.txt.
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.SiteSearch = factory();
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var FIELDS = ['title', 'keywords', 'summary', 'body'];
  var DEFAULT_WEIGHTS = { title: 10, keywords: 6, summary: 3, body: 1 };
  var MAX_PINS = 25;       // anything after the 25th pin is ignored
  var MAX_PHRASE = 4;      // longest synonym key, in words
  var MIN_WORD = 2;        // one-character words are thrown away

  function fold(s) {
    return String(s == null ? '' : s)
      .replace(/(\d)([¼-¾⅐-⅞])/g, '$1 $2')
      .normalize('NFKD').replace(/[̀-ͯ]/g, '')
      .replace(/⁄/g, '/')
      .replace(/[‘’′]/g, "'")
      .replace(/[“”″]/g, '"')
      .replace(/[‐-―]/g, '-')
      .toLowerCase();
  }

  function squash(s) { return fold(s).replace(/[^a-z0-9]/g, ''); }

  function stem(w) {        // takes off one final s, nothing cleverer
    return (w.length > 3 && /[^su]s$/.test(w)) ? w.slice(0, -1) : w;
  }

  function Engine(index) {
    var cfg = index.config || {};
    var rewrites = (cfg.rewrites || []).map(function (r) {
      return [fold(r[0]), ' ' + fold(r[1]) + ' '];
    });
    var weights = {};
    FIELDS.forEach(function (f) {
      weights[f] = (cfg.weights && cfg.weights[f] != null) ? cfg.weights[f] : DEFAULT_WEIGHTS[f];
    });

    function words(s) {
      s = fold(s);
      rewrites.forEach(function (r) { if (r[0]) s = s.split(r[0]).join(r[1]); });
      return s.replace(/'/g, '').split(/[^a-z0-9]+/)
        .filter(function (w) { return w.length >= MIN_WORD; }).map(stem);
    }

    var stop = {};
    (cfg.stop || []).forEach(function (w) { words(w).forEach(function (x) { stop[x] = true; }); });

    var syn = {};
    Object.keys(cfg.synonyms || {}).forEach(function (k) {
      var key = words(k).join(' ');
      if (!key) return;
      syn[key] = (syn[key] || []).concat(
        cfg.synonyms[k].map(words).filter(function (a) { return a.length; }));
    });

    var pins = {};
    Object.keys(cfg.pins || {}).slice(0, MAX_PINS).forEach(function (k) {
      pins[words(k).join(' ')] = cfg.pins[k];
    });

    var recs = (index.records || []).map(function (r, i) {
      var sets = {};
      FIELDS.forEach(function (f) {
        var t = Array.isArray(r[f]) ? r[f].join(' ') : r[f], o = Object.create(null);
        words(t).forEach(function (w) { o[w] = true; });
        sets[f] = o;
      });
      return { r: r, i: i, sets: sets, boost: r.boost == null ? 1 : r.boost,
               codes: (r.codes || []).map(function (c) { return [squash(c), c]; }) };
    });

    // best field weight for one word in one record; half marks for a word beginning
    function wordScore(rec, w, prefix) {
      var best = 0;
      FIELDS.forEach(function (f) {
        var set = rec.sets[f];
        if (set[w]) best = Math.max(best, weights[f]);
        else if (prefix) {
          for (var k in set) if (k.length > w.length && k.lastIndexOf(w, 0) === 0) {
            best = Math.max(best, weights[f] * 0.5); break;
          }
        }
      });
      return best;
    }

    // a run of words scores its average, and nothing if any word is missing
    function runScore(rec, run, prefix) {
      var sum = 0;
      for (var i = 0; i < run.length; i++) {
        var s = wordScore(rec, run[i], prefix && i === run.length - 1);
        if (!s) return 0;
        sum += s;
      }
      return sum / run.length;
    }

    function parse(q) {
      var w = words(q), groups = [], i = 0;
      while (i < w.length) {
        var n, key = null;
        for (n = Math.min(MAX_PHRASE, w.length - i); n > 0; n--) {
          if (syn[w.slice(i, i + n).join(' ')]) { key = w.slice(i, i + n).join(' '); break; }
        }
        if (key) { groups.push({ run: w.slice(i, i + n), alts: syn[key], last: i + n === w.length }); i += n; }
        else { if (!stop[w[i]]) groups.push({ run: [w[i]], alts: [], last: i === w.length - 1 }); i++; }
      }
      return groups;
    }

    function codeHit(rec, whole, parts) {
      var best = null;
      rec.codes.forEach(function (c) {
        var pts = 0;
        if (c[0].length < 3) return;
        if (c[0] === whole) pts = 1000;
        else if (parts.indexOf(c[0]) >= 0) pts = 900;
        else if (whole.length >= 4 && c[0].lastIndexOf(whole, 0) === 0) pts = 400;
        if (pts && (!best || pts > best.pts)) best = { pts: pts, code: c[1] };
      });
      return best;
    }

    // returns { mode: 'all' | 'some' | 'none', hits: [{record, score, code}] }
    function search(q) {
      var groups = parse(q), whole = squash(q), hasDigit = /\d/.test(whole);
      var parts = fold(q).split(/\s+/).map(squash)
        .filter(function (p) { return p.length >= 3 && /\d/.test(p); });
      var full = [], some = [];
      recs.forEach(function (rec) {
        var got = 0, sum = 0;
        groups.forEach(function (g) {
          var s = runScore(rec, g.run, g.last);
          g.alts.forEach(function (a) { s = Math.max(s, 0.8 * runScore(rec, a, false)); });
          if (s) { got++; sum += s; }
        });
        var code = (hasDigit && whole.length >= 3) ? codeHit(rec, whole, parts) : null;
        var hit = { record: rec.r, i: rec.i, got: got, code: code ? code.code : null,
                    score: rec.boost * sum + (code ? code.pts + 10 * rec.boost : 0) };
        if (code || (groups.length && got === groups.length)) full.push(hit);
        else if (got) some.push(hit);
      });
      function order(a, b) { return b.score - a.score || a.i - b.i; }
      var hits, mode;
      if (full.length) { hits = full.sort(order); mode = 'all'; }
      else if (some.length) {
        hits = some.sort(function (a, b) { return b.got - a.got || order(a, b); }); mode = 'some';
      } else { hits = []; mode = 'none'; }

      var pin = pins[words(q).join(' ')];
      if (pin) {
        var top = [];
        pin.forEach(function (id) {
          recs.forEach(function (rec) {
            if (rec.r.id === id) top.push({ record: rec.r, i: rec.i, score: 9999, code: null });
          });
        });
        hits = top.concat(hits.filter(function (h) { return pin.indexOf(h.record.id) < 0; }));
        if (top.length) mode = 'all';
      }
      return { mode: mode, hits: hits };
    }

    return { search: search, words: words, parse: parse, size: recs.length };
  }

  return { Engine: Engine };
}));
```

## site.css

[Open the file](inputs/site.css) · style sheet, 2 KB

```
/* site.css - Carondelet Boiler & Radiator Supply - shared by every page and the kiosk */
:root{--iron:#23282b;--ember:#a63a1e;--ember-dark:#7f2a14;--steam:#f3f1ec;--line:#cfcac0;--ink:#1d1f20;--muted:#5a5f62;--link:#1c4f78}
*{box-sizing:border-box}
html{font-size:100%}
body{margin:0;font:1rem/1.5 "Source Sans 3","Segoe UI",Arial,sans-serif;color:var(--ink);background:#fff}
a{color:var(--link)}
a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid #e0a100;outline-offset:2px}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:.5rem;background:#fff;padding:.5rem;z-index:5}
.masthead{background:var(--iron);color:#fff;border-bottom:5px solid var(--ember)}
.masthead .wrap{display:flex;flex-wrap:wrap;gap:.5rem 2rem;align-items:center;justify-content:space-between;padding-top:.9rem;padding-bottom:.9rem}
.brand{font:700 1.3rem/1.15 "Zilla Slab",Georgia,serif;color:#fff;text-decoration:none}
.brand small{display:block;font:400 .82rem/1.3 "Source Sans 3","Segoe UI",Arial,sans-serif;color:#d8d4ca}
.mainnav ul{list-style:none;display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin:0;padding:0}
.mainnav a{color:#fff}
.mainnav a[aria-current]{text-decoration-thickness:3px}
.wrap{max-width:66rem;margin:0 auto;padding:0 1rem}
main.wrap{padding-top:1.5rem;padding-bottom:3rem}
h1,h2,h3{font-family:"Zilla Slab",Georgia,serif;line-height:1.2}
h1{font-size:1.9rem;margin:.2rem 0 1rem}
.searchform{display:flex;gap:.5rem;max-width:40rem}
.searchform input{flex:1;min-width:0;font:inherit;padding:.6rem .7rem;border:2px solid var(--iron);border-radius:3px}
.btn{font:inherit;font-weight:600;background:var(--ember);color:#fff;border:0;border-radius:3px;padding:.6rem 1.1rem;cursor:pointer}
.btn:hover{background:var(--ember-dark)}
.status{color:var(--muted);margin:1rem 0 .5rem}
.results{list-style:none;margin:0;padding:0}
.results li{border-top:1px solid var(--line);padding:.9rem 0}
.results h2{font-size:1.12rem;margin:0}
.results p{margin:.2rem 0 0;max-width:46rem}
.kind{display:inline-block;font-size:.78rem;background:var(--steam);border:1px solid var(--line);border-radius:2px;padding:0 .4rem;margin-right:.4rem;color:var(--muted)}
.kind.notice{background:#fff3cd;border-color:#b98500;color:#5c4300}
.matched{font-size:.88rem;color:var(--muted)}
.sitefoot{background:var(--steam);border-top:1px solid var(--line);padding:1.2rem 0;font-size:.92rem}
@media (max-width:40rem){h1{font-size:1.5rem}}
@media print{.mainnav,.searchform,.skip{display:none}}
```
