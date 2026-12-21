# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carlin\_factor\_and\_method\_sheet\_2026-1.pdf

[Open the file](inputs/Carlin_factor_and_method_sheet_2026-1.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Carbon Desk factor and method sheet 2026-1
Page 1
Transport emission factors and method
Carlin Marine & Freight, Carbon Desk. Issue 2026-1, effective 2 February 2026. Replaces 2025-2. Contact: Yasmin
Black
1. Method
We follow ISO 14083 and the GLEC Framework. All factors are well-to-wake or well-to-wheel (fuel production plus
combustion), in CO2 equivalent.
Leg
Calculation
Ocean
Distance (km) x 1.15 x TEU x factor. Sea distances in our files are shortest distance. The 1.15 is the
standard allowance for distance actually sailed. Ocean factors go by TEU, so cargo weight does not
enter.
Truck, rail, barge
Distance (km) x cargo weight (metric tonnes) x factor. No distance allowance. Cargo weight includes
packaging and pallets but not the container or trailer.
Terminals
Flat amount per box each time it passes through a terminal (section 4). In and out together count once.
Empty running and returning the empty box are already in the factors. A 20 ft box is 1 TEU and a 40 ft box is 2.
Convert at 1 nm = 1.852 km, 1 mi = 1.609 km, 1 lb = 0.4536 kg.
Two routings within 3% of each other should be treated as equal. The factors are not good enough to separate
them.
"Carrier" in the data column means the factor comes from that operator's own 2024 or 2025 fuel and activity data.
"Default" means an industry average. Terminal amounts are all default.
2. Ocean factors, g CO2e per TEU-km
Code
Carrier
Trade lane
Dry
Reefer
Data
NLL-GNE
Norrland Line
US Gulf - N. Europe / UK
83
158
Carrier
MAC-GNE
Meridian Atlantic Container
US Gulf - N. Europe / UK
70
137
Carrier
MAC-ENE
Meridian Atlantic Container
US East Coast - N. Europe / UK
74
143
Carrier
NLL-KNE
Norrland Line
Caribbean hub - N. Europe / UK
69
134
Carrier
PCL-GAS
Pacific Crown Line
US Gulf - NE Asia via Panama
67
131
Carrier
PCL-PAS
Pacific Crown Line
Panama hub - NE Asia
62
122
Carrier
PCL-WAS
Pacific Crown Line
US West Coast - NE Asia
59
117
Carrier
ORP-GOC
Oriel Pacific
US Gulf - Oceania via Panama
91
169
Carrier
ORP-POC
Oriel Pacific
Panama hub - Oceania
88
164
Carrier
ORP-WOC
Oriel Pacific
US West Coast - Oceania
86
160
Carrier
CGL-GCA
Caribe Gulf Line
US Gulf - Central America
141
236
Default
IST-GCA
Istmo Marine
US Gulf - Central America
127
219
Carrier
CGL-GMX
Caribe Gulf Line
US Gulf - E. Mexico
146
241
Default
IST-RLY
Istmo Marine
US Gulf - Caribbean / Panama relay
118
208
Carrier

--- page 2 of 2 ---
Carbon Desk factor and method sheet 2026-1
Page 2
3. Inland factors, g CO2e per tonne-km
Code
Mode
g CO2e per
t-km
Data
Note
RD-DRAY
Truck, US port and ramp drayage
104
Carrier
Carlin Trucking fleet fuel records,
2025
RD-US
Truck, US/Canada long haul
79
Carrier
Carlin Trucking fleet fuel records,
2025
RD-CA
Truck, Canada ramp drayage
104
Default
RD-MX
Truck, Mexico
93
Default
RD-HN
Truck, Central America
118
Default
RD-EU
Truck, EU
82
Default
RD-UK
Truck, UK
88
Default
RD-AU
Truck, Australia
96
Default
RL-NA
Intermodal rail, US/Canada
19.5
Default
Diesel
RL-MX
Intermodal rail, Mexico
22
Default
Diesel
RL-EU
Intermodal rail, EU
10.5
Default
Mostly electric
RL-UK
Intermodal rail, UK
27
Default
Diesel
BG-US
Container on barge, Lower Mississippi
21.5
Carrier
Pelican River Shuttle fuel records,
2025
BG-EU
Container barge, Rhine and Dutch canals
29
Default
4. Terminals, kg CO2e per box per pass
Code
Terminal
kg CO2e
MT
Marine container terminal
19
BD
Barge dock
13
RR
Intermodal rail ramp
10
5. Not covered
Warehousing, packaging, and air pollutants such as SOx, NOx and particulates. Say so if a customer report might
be read as covering them.
```

## Carlin\_route\_options\_RO-26-0417.xlsx

[Open the file](inputs/Carlin_route_options_RO-26-0417.xlsx) · Excel workbook, 16 KB

**Sheet: Options**

| Carlin Marine &amp; Freight - Ocean &amp; Intermodal Desk |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Routing options for Prairie Ronde Foods, file ref RO-26-0417, pulled 13 Apr 2026 (D. Wagner) |   |   |   |   |   |   |   |   |
| Lane | Option | Routing | Current route | Equipment | TEU per box | Status | Departures | Remarks |
| PR-01 | A | Houston direct, truck to DC | Yes | 20' DV | 1 | Active | Weekly |   |
| PR-01 | B | New Orleans direct, truck to DC |   | 20' DV | 1 | Active | Weekly |   |
| PR-01 | C | New Orleans direct, barge to Tilburg |   | 20' DV | 1 | Active | Weekly |   |
| PR-01 | D | Barge to New Orleans, barge to Tilburg |   | 20' DV | 1 | Active | Weekly |   |
| PR-01 | E | Rail to Savannah, truck to DC |   | 20' DV | 1 | Active | Weekly |   |
| PR-01 | F | Mobile direct, truck to DC |   | 20' DV | 1 | Suspended | - | MAC pulled the Mobile call in February, no return date. Cannot be booked. |
| PR-02 | A | Houston direct, truck from Antwerp | Yes | 20' DV | 1 | Active | Weekly |   |
| PR-02 | B | Houston direct, rail from Antwerp |   | 20' DV | 1 | Active | Weekly |   |
| PR-02 | C | New Orleans direct, rail from Antwerp |   | 20' DV | 1 | Active | Weekly |   |
| PR-02 | D | Barge to New Orleans, rail from Antwerp |   | 20' DV | 1 | Active | Weekly |   |
| PR-02 | E | New Orleans direct, Rhine barge from Rotterdam |   | 20' DV | 1 | Active | Weekly | Barge days are for normal water on the Rhine. |
| PR-03 | A | Houston direct, truck to DC | Yes | 40' HC | 2 | Active | Weekly |   |
| PR-03 | B | Houston direct, rail to Daventry |   | 40' HC | 2 | Active | Weekly |   |
| PR-03 | C | New Orleans via Kingston, rail to Daventry |   | 40' HC | 2 | Active | Weekly | Relay at Kingston. |
| PR-03 | D | New Orleans direct, rail to Daventry |   | 40' HC | 2 | From Jun 2026 | Weekly | London Gateway added to MAC Gulf-Europe string, first sailing 12 Jun 2026. |
| PR-03 | E | Barge to New Orleans, direct, rail to Daventry |   | 40' HC | 2 | From Jun 2026 | Weekly | Same string as D. First sailing 12 Jun 2026. |
| PR-04 | A | Houston all-water via Panama | Yes | 40' HC | 2 | Active | Weekly |   |
| PR-04 | B | New Orleans via Manzanillo, all-water |   | 40' HC | 2 | Active | Weekly | Relay at Manzanillo. |
| PR-04 | C | Rail to Los Angeles, then ocean |   | 40' HC | 2 | Active | 2 / week |   |
| PR-04 | D | Truck to Los Angeles, then ocean |   | 40' HC | 2 | Active | 2 / week |   |
| PR-05 | A | Rail to Los Angeles, then ocean | Yes | 40' HC | 2 | Active | Weekly |   |
| PR-05 | B | Houston all-water via Panama |   | 40' HC | 2 | Active | Every 10 days |   |
| PR-05 | C | New Orleans via Manzanillo, all-water |   | 40' HC | 2 | Active | Weekly | Relay at Manzanillo. |
| PR-06 | A | Gulfport direct | Yes | 20' DV | 1 | Active | 2 / week |   |
| PR-06 | B | New Orleans direct |   | 20' DV | 1 | Active | Weekly |   |
| PR-06 | C | Barge to New Orleans, direct |   | 20' DV | 1 | Active | Weekly |   |
| PR-06 | D | Houston direct |   | 20' DV | 1 | Active | Weekly |   |
| PR-07 | A | Truck via Laredo | Yes | 53' dry van | n/a | Active | Daily |   |
| PR-07 | B | Rail from Houston via Laredo |   | 53' domestic container | n/a | Active | 3 / week | 53' domestic container, same payload as the van. |
| PR-07 | C | Houston-Altamira by sea, truck to Monterrey |   | 40' HC | 2 | Active | Weekly | Same 42,500 lb, loaded in a 40' HC. |
| PR-08 | A | Truck via Detroit | Yes | 53' dry van | n/a | Active | Daily |   |
| PR-08 | B | Rail from New Orleans |   | 53' domestic container | n/a | Active | 5 / week | 53' domestic container, same payload as the van. |
| PR-08 | C | Rail from Memphis |   | 53' domestic container | n/a | Active | Daily | 53' domestic container, same payload as the van. |

**Sheet: Legs**

| Lane | Option | Leg | Mode | From | To | Distance | Unit | Carrier / operator | Factor code | Terminal at end of leg | Wait before departure, days | Transit, days |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PR-01 | A | 1 | Truck | Crowley mill | Houston (Bayport) | 199 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-01 | A | 2 | Ocean | Houston (Bayport) | Rotterdam (Maasvlakte) | 5060 | nm | Norrland Line | NLL-GNE | MT | 4 | 19 |
| PR-01 | A | 3 | Truck | Rotterdam (Maasvlakte) | Tilburg DC | 112 | km | Agent haulage | RD-EU | - | 2 | 1 |
| PR-01 | B | 1 | Truck | Crowley mill | New Orleans (Napoleon Ave) | 159 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-01 | B | 2 | Ocean | New Orleans (Napoleon Ave) | Rotterdam (Maasvlakte) | 4885 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 20 |
| PR-01 | B | 3 | Truck | Rotterdam (Maasvlakte) | Tilburg DC | 112 | km | Agent haulage | RD-EU | - | 2 | 1 |
| PR-01 | C | 1 | Truck | Crowley mill | New Orleans (Napoleon Ave) | 159 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-01 | C | 2 | Ocean | New Orleans (Napoleon Ave) | Rotterdam (Maasvlakte) | 4885 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 20 |
| PR-01 | C | 3 | Barge | Rotterdam (Maasvlakte) | Tilburg barge terminal | 118 | km | Inland operator, via carrier | BG-EU | BD | 2 | 1 |
| PR-01 | C | 4 | Truck | Tilburg barge terminal | Tilburg DC | 7 | km | Agent haulage | RD-EU | - | 1 | 1 |
| PR-01 | D | 1 | Truck | Crowley mill | Port Allen barge dock | 78 | mi | Carlin Trucking | RD-DRAY | BD | 0 | 1 |
| PR-01 | D | 2 | Barge | Port Allen barge dock | New Orleans (Napoleon Ave) | 130 | mi | Pelican River Shuttle | BG-US | MT | 2 | 1 |
| PR-01 | D | 3 | Ocean | New Orleans (Napoleon Ave) | Rotterdam (Maasvlakte) | 4885 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 20 |
| PR-01 | D | 4 | Barge | Rotterdam (Maasvlakte) | Tilburg barge terminal | 118 | km | Inland operator, via carrier | BG-EU | BD | 2 | 1 |
| PR-01 | D | 5 | Truck | Tilburg barge terminal | Tilburg DC | 7 | km | Agent haulage | RD-EU | - | 1 | 1 |
| PR-01 | E | 1 | Truck | Crowley mill | New Orleans rail ramp | 155 | mi | Carlin Trucking | RD-DRAY | RR | 0 | 1 |
| PR-01 | E | 2 | Rail | New Orleans rail ramp | Savannah (Garden City) | 682 | mi | Class I intermodal | RL-NA | MT | 2 | 4 |
| PR-01 | E | 3 | Ocean | Savannah (Garden City) | Rotterdam (Maasvlakte) | 3960 | nm | Meridian Atlantic Container | MAC-ENE | MT | 3 | 13 |
| PR-01 | E | 4 | Truck | Rotterdam (Maasvlakte) | Tilburg DC | 112 | km | Agent haulage | RD-EU | - | 2 | 1 |
| PR-01 | F | 1 | Truck | Crowley mill | Mobile (Choctaw Point) | 284 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-01 | F | 2 | Ocean | Mobile (Choctaw Point) | Rotterdam (Maasvlakte) | 4830 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 19 |
| PR-01 | F | 3 | Truck | Rotterdam (Maasvlakte) | Tilburg DC | 112 | km | Agent haulage | RD-EU | - | 2 | 1 |
| PR-02 | A | 1 | Truck | Crowley mill | Houston (Bayport) | 199 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-02 | A | 2 | Ocean | Houston (Bayport) | Antwerp | 5025 | nm | Norrland Line | NLL-GNE | MT | 4 | 18 |
| PR-02 | A | 3 | Truck | Antwerp | Mannheim DC | 405 | km | Agent haulage | RD-EU | - | 2 | 1 |
| PR-02 | B | 1 | Truck | Crowley mill | Houston (Bayport) | 199 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-02 | B | 2 | Ocean | Houston (Bayport) | Antwerp | 5025 | nm | Norrland Line | NLL-GNE | MT | 4 | 18 |
| PR-02 | B | 3 | Rail | Antwerp | Mannheim terminal | 446 | km | Rail shuttle, via carrier | RL-EU | RR | 3 | 2 |
| PR-02 | B | 4 | Truck | Mannheim terminal | Mannheim DC | 12 | km | Agent haulage | RD-EU | - | 1 | 1 |
| PR-02 | C | 1 | Truck | Crowley mill | New Orleans (Napoleon Ave) | 159 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-02 | C | 2 | Ocean | New Orleans (Napoleon Ave) | Antwerp | 4850 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 21 |
| PR-02 | C | 3 | Rail | Antwerp | Mannheim terminal | 446 | km | Rail shuttle, via carrier | RL-EU | RR | 3 | 2 |
| PR-02 | C | 4 | Truck | Mannheim terminal | Mannheim DC | 12 | km | Agent haulage | RD-EU | - | 1 | 1 |
| PR-02 | D | 1 | Truck | Crowley mill | Port Allen barge dock | 78 | mi | Carlin Trucking | RD-DRAY | BD | 0 | 1 |
| PR-02 | D | 2 | Barge | Port Allen barge dock | New Orleans (Napoleon Ave) | 130 | mi | Pelican River Shuttle | BG-US | MT | 2 | 1 |
| PR-02 | D | 3 | Ocean | New Orleans (Napoleon Ave) | Antwerp | 4850 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 21 |
| PR-02 | D | 4 | Rail | Antwerp | Mannheim terminal | 446 | km | Rail shuttle, via carrier | RL-EU | RR | 3 | 2 |
| PR-02 | D | 5 | Truck | Mannheim terminal | Mannheim DC | 12 | km | Agent haulage | RD-EU | - | 1 | 1 |
| PR-02 | E | 1 | Truck | Crowley mill | New Orleans (Napoleon Ave) | 159 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-02 | E | 2 | Ocean | New Orleans (Napoleon Ave) | Rotterdam (Maasvlakte) | 4885 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 20 |
| PR-02 | E | 3 | Barge | Rotterdam (Maasvlakte) | Mannheim terminal | 605 | km | Inland operator, via carrier | BG-EU | BD | 3 | 4 |
| PR-02 | E | 4 | Truck | Mannheim terminal | Mannheim DC | 12 | km | Agent haulage | RD-EU | - | 1 | 1 |
| PR-03 | A | 1 | Truck | New Iberia plant | Houston (Bayport) | 246 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-03 | A | 2 | Ocean | Houston (Bayport) | London Gateway | 4980 | nm | Norrland Line | NLL-GNE | MT | 4 | 17 |
| PR-03 | A | 3 | Truck | London Gateway | Daventry DC | 104 | mi | Agent haulage | RD-UK | - | 2 | 1 |
| PR-03 | B | 1 | Truck | New Iberia plant | Houston (Bayport) | 246 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-03 | B | 2 | Ocean | Houston (Bayport) | London Gateway | 4980 | nm | Norrland Line | NLL-GNE | MT | 4 | 17 |
| PR-03 | B | 3 | Rail | London Gateway | Daventry rail terminal | 112 | mi | Rail shuttle, via carrier | RL-UK | RR | 3 | 1 |
| PR-03 | B | 4 | Truck | Daventry rail terminal | Daventry DC | 2 | mi | Agent haulage | RD-UK | - | 1 | 0 |
| PR-03 | C | 1 | Truck | New Iberia plant | New Orleans (Napoleon Ave) | 130 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-03 | C | 2 | Ocean | New Orleans (Napoleon Ave) | Kingston, JM | 1135 | nm | Istmo Marine | IST-RLY | MT | 3 | 4 |
| PR-03 | C | 3 | Ocean | Kingston, JM | London Gateway | 4195 | nm | Norrland Line | NLL-KNE | MT | 6 | 13 |
| PR-03 | C | 4 | Rail | London Gateway | Daventry rail terminal | 112 | mi | Rail shuttle, via carrier | RL-UK | RR | 3 | 1 |
| PR-03 | C | 5 | Truck | Daventry rail terminal | Daventry DC | 2 | mi | Agent haulage | RD-UK | - | 1 | 0 |
| PR-03 | D | 1 | Truck | New Iberia plant | New Orleans (Napoleon Ave) | 130 | mi | Carlin Trucking | RD-DRAY | MT | 0 | 1 |
| PR-03 | D | 2 | Ocean | New Orleans (Napoleon Ave) | London Gateway | 4810 | nm | Meridian Atlantic Container | MAC-GNE | MT | 4 | 22 |
| PR-03 | D | 3 | Rail | London Gateway | Daventry rail terminal | 112 | mi | Rail shuttle, via carrier | RL-UK | RR | 3 | 1 |
| PR-03 | D | 4 | Truck | Daventry rail terminal | Daventry DC | 2 | mi | Agent haulage | RD-UK | - | 1 | 0 |
| PR-03 | E | 1 | Truck | New Iberia plant | Port Allen barge dock | 74 | mi | Carlin Trucking | RD-DRAY | BD | 0 | 1 |

… (54 more rows in the original file)

**Sheet: Codes**

| Code | Meaning |
|---|---|
| nm | Nautical miles. Ocean legs are shortest sea distance between the two ports, canal included where used. |
| mi | Statute miles. US road legs are practical truck miles, river and rail legs are operating miles. |
| km | Kilometres, same basis as mi. |
| MT | Marine container terminal (load port, relay port or discharge port) |
| BD | Barge dock |
| RR | Intermodal rail ramp |
| - | No terminal. Delivery, or the box stays on the truck or train across the border. |
| Factor code | Matches the Carbon Desk factor and method sheet, issue 2026-1 |
| Days | Averages for the last two quarters. New services use the published schedule. Wait is time at the terminal before that leg departs. Door to delivery point = all waits plus all transits. |

## Hallam\_Thorne\_transport\_emissions\_request.pdf

[Open the file](inputs/Hallam_Thorne_transport_emissions_request.pdf) · PDF, 3 KB

```
SR/TE/2026/118
Page 1
Hallam & Thorne Grocers
Supplier Responsibility, Daventry, United Kingdom
27 March 2026
Our ref: SR/TE/2026/118
Kayla Tucker
Supply Chain Manager, Prairie Ronde Foods
Crowley, Louisiana, USA
Supplier transport emissions request 2026
Dear Kayla,
We are asking every supplier who arranges its own freight to show how its goods travel and
what it plans to do to bring transport emissions down. Please cover all the outbound lanes you
control, not only ours.
For each lane, please give us:
•
the current route and at least one alternative you looked at
•
emissions per container or truckload for each, in kg CO2e, well-to-wake
•
emissions per tonne of cargo for the current and the planned route
•
annual emissions at your forecast volume, now and planned
•
the route you intend to use, and from when
Please also name the calculation standard, and tell us what share of your planned total rests on
data from the carriers themselves and what share on industry defaults.
There is no set form. A spreadsheet with a short covering document is fine. We would like to
have it by Friday 8 May 2026.
Kind regards,
Wanda Wood
Supplier Responsibility Manager
```

## PRF\_outbound\_lanes\_FY27.xlsx

[Open the file](inputs/PRF_outbound_lanes_FY27.xlsx) · Excel workbook, 7 KB

**Sheet: Lanes**

| Prairie Ronde Foods - outbound lanes we book (DAP / CPT / CFR) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fiscal year runs July to June. FY27 = Jul 2026 - Jun 2027. Updated 6 Apr 2026, K. Tucker |   |   |   |   |   |   |   |   |   |   |   |   |
| Lane | Ships from | Delivers to | Terms | Product | Equipment | Avg cargo weight per box, lb (product + packaging + pallets) | FY25 actual boxes | FY26 estimate boxes | FY27 plan boxes | Max days, door to delivery point | How it moves now | Comments |
| PR-01 | Crowley, LA (rice mill) | Tilburg, NL | DAP | Milled long grain rice, 25 kg bags | 20' DV | 43000 | 271 | 288 | 312 | 38 | Truck to Houston, ship to Rotterdam, truck to DC | Two buyers share this DC. Time is easy here, they carry a lot of stock. |
| PR-02 | Crowley, LA (rice mill) | Mannheim, DE | DAP | Parboiled rice, 25 kg bags | 20' DV | 43000 | 108 | 121 | 130 | 34 | Truck to Houston, ship to Antwerp, truck to DC | Was 40 days until last fall. New contract says 34. |
| PR-03 | New Iberia, LA (sauce plant) | Daventry, UK | DAP | Hot sauce, glass, cartoned | 40' HC | 42000 | 181 | 174 | 186 | 36 | Truck to Houston, ship to London Gateway, truck to DC | Hallam &amp; Thorne. Biggest sauce account overseas. |
| PR-04 | New Iberia, LA (sauce plant) | Yokohama, JP (port) | CFR | Hot sauce, glass, cartoned | 40' HC | 42000 | 102 | 97 | 94 | 40 | Truck to Houston, all-water through Panama | Our days stop at the port, buyer takes it from there. |
| PR-05 | New Iberia, LA (sauce plant) | Sydney, AU | DAP | Hot sauce + dry seasonings | 40' HC | 39500 | 44 | 51 | 58 | 50 | Truck to Houston, rail to Los Angeles, ship to Sydney, truck to DC | Started FY25. Slow mover, no rush on it. |
| PR-06 | Crowley, LA (rice mill) | San Pedro Sula, HN | DAP | Milled long grain rice, 50 kg bags | 20' DV | 43000 | 239 | 247 | 260 | 12 | Truck to Gulfport, ship to Puerto Cortes, truck to DC | 12 is firm. They run lean and we got burned in January. |
| PR-07 | Crowley, LA (rice mill) | Monterrey, MX | DAP | Milled long grain rice, 50 lb bags | 53' dry van | 42500 | 305 | 322 | 340 | 9 | Truck the whole way through Laredo | Not all that time sensitive, we just always trucked it. |
| PR-08 | New Iberia, LA (sauce plant) | Mississauga, ON | DAP | Hot sauce + dry seasonings | 53' dry van | 42500 | 126 | 139 | 148 | 9 | Truck the whole way through Detroit | DC books appointments a week out. |
| "Box" = one ocean container, or one 53 ft truckload on PR-07 and PR-08. |   |   |   |   |   |   |   |   |   |   |   |   |
| Weights are averages off FY26 bills of lading. No container or trailer weight in them. |   |   |   |   |   |   |   |   |   |   |   |   |
| Max days = average door-to-delivery-point days we can live with, counting time sitting at terminals. |   |   |   |   |   |   |   |   |   |   |   |   |

## Wagner\_route\_options\_note.eml

[Open the file](inputs/Wagner_route_options_note.eml) · email, 2 KB

```
From: Dmitri Wagner <dmitri.wagner@carlinmarinefreight.com>
To: Eric Le <eric.le@carlinmarinefreight.com>
Cc: Pedro Harris <pedro.harris@carlinmarinefreight.com>
Date: Mon, 13 Apr 2026 11:52:08 -0500
Subject: Prairie Ronde route options, RO-26-0417

Eric,

Options for Prairie Ronde are in the job folder (RO-26-0417), 8 lanes. One tab lists the routings, the next has every leg with distance, days and factor code. Option A is always what they do today. Codes match Yasmin's 2026-1 sheet.

A few things that don't fit in a cell:

- Port Allen barge: two departures a week, and the 2 day wait already covers that. We hold 20 boxes a week for this customer if they want them. In high water, roughly February to May, a tow can slip to the next departure, so allow 3 or 4 extra days in those months.
- Mobile is dead for now. MAC pulled the call in February. I left it on PR-01 because Kayla asked about it last year.
- MAC's London Gateway call is confirmed, first sailing 12 June. Days for it are off the published schedule, we have no history yet.
- Rhine: August to October can run low. Barges load light or wait, and 4 days to Mannheim can turn into 7 or 8.
- Laredo rail: the days include customs clearing on the train. Pedro says it has held steady since last summer.
- Gulfport, Puerto Cortes and San Pedro Sula: nothing odd.

All of it except Mobile can be running by 1 July if they tell us by the end of May. No rates in there. They're going out to bid in June and Tuan has that.

Dmitri

Dmitri Wagner
Ocean & Intermodal Desk
Carlin Marine & Freight, Lafayette, LA
```
