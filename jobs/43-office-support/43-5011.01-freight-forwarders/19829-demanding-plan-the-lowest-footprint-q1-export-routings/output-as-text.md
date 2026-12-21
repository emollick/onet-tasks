# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q1-2027\_lowest\_footprint\_routing.xlsx

[Open the file](output/Q1-2027_lowest_footprint_routing.xlsx) · Excel workbook, 194 KB

**Sheet: Summary**

| Q1 2027 Houston exports: lowest-footprint routing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ticket GTL-48213. Well-to-wake CO2e, ISO 14083 / GLEC basis, 100-year GWP. Totals are live formulas back to the carriers’ own figures. |   |   |   |   |   |   |   |
|   | Today’s guide, t CO2e | Plan, t CO2e | Change, t | Change, % | Today’s guide, USD | Plan, USD | Change, USD |
| Ocean boxes (689 x 40HC) | 1707.03 | 1480.38 | -226.645 | -0.1328 | 2736990 | 2797550 | 60560 |
| Parts shipments (18) | 440.762 | 100.347 | -340.415 | -0.7723 | 216930 | 89522.1 | -127407 |
| Castellan shortfall charge | 0 | 0 | 0 |   | 58750 | 3750 | -55000 |
| TOTAL | 2147.79 | 1580.73 | -567.061 | -0.264 | 3,012,669.50 | 2,890,822.10 | -121847 |
| Against the \$2,954,000 ceiling |   |   |   |   | -58669.5 | 63177.9 |   |
| Ruth’s ceiling was set from today’s guide at Q1 rates plus parts air (\$2,953,920). That leaves out the \$58,750 Castellan would invoice for the missed minimum, so today’s guide is really over the ceiling. |   |   |   |   |   |   |   |
| By lane |   |   |   |   |   |   |   |
| Lane | Today, t CO2e | Plan, t CO2e | Change, t | Change, % | Today, USD | Plan, USD | Change, USD |
| Busan | 462.894 | 382.964 | -79.9303 | -0.1727 | 658570 | 683680 | 25110 |
| Singapore | 446.543 | 374.385 | -72.1579 | -0.1616 | 540580 | 566960 | 26380 |
| Sydney | 255.237 | 219.986 | -35.2513 | -0.1381 | 441180 | 464670 | 23490 |
| Santos | 140.941 | 140.941 | 0 | 0 | 281370 | 281370 | 0 |
| San Antonio | 78.2238 | 78.2238 | 0 | 0 | 180960 | 180960 | 0 |
| Duisburg DC | 180.035 | 175.067 | -4.9683 | -0.0276 | 396480 | 357920 | -38560 |
| Milan DC | 143.155 | 108.817 | -34.3376 | -0.2399 | 237850 | 261990 | 24140 |
| All boxes | 1707.03 | 1480.38 | -226.645 | -0.1328 | 2736990 | 2797550 | 60560 |
| What changes |   |   |   |   |   |   |   |
| Lane | Today |   |   | Plan |   |   | Boxes |
| Busan | Heavy boxes by LA rail, light by Norvane |   |   | Light by LA rail; heavy on Castellan CPX, rest Norvane |   |   | 157 |
| Singapore | Heavy by LA rail, light by Norvane via Cape |   |   | Light by LA rail; the rest on Castellan CPX |   |   | 122 |
| Sydney | Norvane NP1 |   |   | Castellan CPX; Norvane for 5 overflow boxes |   |   | 86 |
| Santos | Castellan CSA |   |   | No change |   |   | 83 |
| San Antonio | Norvane NW1 |   |   | No change |   |   | 58 |
| Duisburg DC | Castellan CNX, truck from Rotterdam |   |   | Castellan CNX and Rhine barge; Norvane NX2 overflow |   |   | 112 |
| Milan DC | Norvane to Genoa, truck |   |   | Castellan CNX to Rotterdam, rail |   |   | 71 |
| Parts | All 18 by belly air |   |   | 11 by LCL, 6 by freighter, 1 stays belly |   |   |   |
| Ground-rule checks |   |   |   |   |   |   |   |
| Rule | Result | Detail |   |   |   |   |   |
| Cost at or under \$2,954,000 | PASS | All-in: boxes, inland, parts, Castellan charge |   |   |   |   |   |
| Every box inside its day limit | PASS | Door to delivery from the routing sheet |   |   |   |   |   |
| Nothing through Suez or the Red Sea | PASS | SIN-4 (Castellan CSZ) not used |   |   |   |   |   |
| Every live box booked, in its own week | PASS | 689 boxes; 25 cancelled boxes left out |   |   |   |   |   |
| Weekly slots respected | PASS | 10 MP1, 14 CPX, 12 CNX, 10 CSA |   |   |   |   |   |
| Every part on site by its required date | PASS | AP-70449 lands on its required date exactly. See Parts. |   |   |   |   |   |
| Where to look |   |   |   |   |   |   |   |
| Desk: Weekly plan for the numbers, Booking list for the orders, Parts for the 18 shipments. |   |   |   |   |   |   |   |
| Tracing a figure: Carrier factors → Legs → CO2e per box → Booking list → here. Inputs sit on Assumptions. |   |   |   |   |   |   |   |
| Wording for the annual report and every assumption: Notes. |   |   |   |   |   |   |   |

**Sheet: CO2e per box**

| CO2e per 40HC for every routing option |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant gate to delivery point, at the lane’s average cargo weight. Green = used in the plan. Grey = outside Ruth’s ground rules. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Destination | Carrier | Service | Routing | Road kg | Rail / barge kg per t cargo | Avg cargo t | Terminals kg | Ocean kg | CO2e per box, kg | Rank in rules | Rate USD | Days | In rules? | Max days |
| BUS-1 | Busan | Meridian Pacific | MP1 | Rail Houston-Los Angeles, MP1 direct | 125.658 | 69.4876 | 11.8463 | 57 | 1384 | 2389.83 | 1 | 4690 | 34 | Yes | 45 |
| BUS-2 | Busan | Norvane | NP1 | All water via Panama, direct | 119.478 | 0 | 11.8463 | 38 | 2838.51 | 2995.99 | 3 | 3880 | 43 | Yes | 45 |
| BUS-3 | Busan | Castellan | CPX | All water via Panama, direct | 119.478 | 0 | 11.8463 | 38 | 2455.54 | 2613.02 | 2 | 4060 | 41 | Yes | 45 |
| SIN-1 | Singapore | Meridian Pacific | MP1 | Rail Houston-Los Angeles, MP1 direct | 125.658 | 69.4876 | 11.9247 | 57 | 2052 | 3063.28 | 1 | 5080 | 42 | Yes | 55 |
| SIN-2 | Singapore | Castellan | CPX | All water via Panama, direct | 119.478 | 0 | 11.9247 | 38 | 3077.07 | 3234.54 | 2 | 4420 | 52 | Yes | 55 |
| SIN-3 | Singapore | Norvane | NC4 | All water via Cape of Good Hope, direct | 119.478 | 0 | 11.9247 | 38 | 3587.05 | 3744.53 | 3 | 4010 | 50 | Yes | 55 |
| SIN-4 | Singapore | Castellan | CSZ | All water via Suez, direct | 119.478 | 0 | 11.9247 | 38 | 2571.3 | 2728.78 | - | 4150 | 46 | No: Suez bar | 55 |
| SYD-1 | Sydney | Meridian Pacific | MP1 | Rail Houston-Los Angeles, MP1 direct | 125.658 | 69.4876 | 9.8071 | 57 | 1721 | 2585.13 | 2 | 5960 | 36 | Yes | 48 |
| SYD-2 | Sydney | Castellan | CPX | All water via Panama, T/S Auckland | 119.478 | 0 | 9.8071 | 57 | 2356.2 | 2532.68 | 1 | 5420 | 44 | Yes | 48 |
| SYD-3 | Sydney | Norvane | NP1 | All water via Panama, T/S Tauranga | 119.478 | 0 | 9.8071 | 57 | 2791.4 | 2967.88 | 3 | 5130 | 47 | Yes | 48 |
| SSZ-1 | Santos | Castellan | CSA | Direct | 119.478 | 0 | 18.1197 | 38 | 1540.61 | 1698.09 | 1 | 3390 | 27 | Yes | 35 |
| SSZ-2 | Santos | Norvane | NS3 | T/S Cartagena | 119.478 | 0 | 18.1197 | 57 | 1873.97 | 2050.45 | 2 | 3180 | 33 | Yes | 35 |
| SSZ-3 | Santos | Castellan | CSB | Slow string, T/S Kingston | 119.478 | 0 | 18.1197 | 57 | 1345.3 | 1521.78 | - | 3140 | 41 | No: too slow | 35 |
| SAI-1 | San Antonio | Norvane | NW1 | Via Panama, direct | 119.478 | 0 | 7.892 | 38 | 1191.21 | 1348.69 | 1 | 3120 | 24 | Yes | 35 |
| SAI-2 | San Antonio | Castellan | CWS | Via Panama, T/S Callao | 119.478 | 0 | 7.892 | 57 | 1255.22 | 1431.7 | 2 | 3290 | 31 | Yes | 35 |
| DUI-1 | Duisburg DC | Castellan | CNX | Rotterdam, Rhine barge to Duisburg, truck to DC | 134.178 | 5.9625 | 11.5433 | 57 | 1234.73 | 1494.73 | 1 | 3260 | 30 | Yes | 32 |
| DUI-2 | Duisburg DC | Castellan | CNX | Rotterdam, truck to DC | 334.728 | 0 | 11.5433 | 38 | 1234.73 | 1607.46 | 2 | 3540 | 27 | Yes | 32 |
| DUI-3 | Duisburg DC | Norvane | NX2 | Rotterdam, Rhine barge to Duisburg, truck to DC | 134.178 | 5.9625 | 11.5433 | 57 | 1489.95 | 1749.96 | 3 | 3020 | 29 | Yes | 32 |
| DUI-4 | Duisburg DC | Norvane | NX2 | Rotterdam, truck to DC | 334.728 | 0 | 11.5433 | 38 | 1489.95 | 1862.68 | 4 | 3290 | 26 | Yes | 32 |
| MIL-1 | Milan DC | Norvane | NX5 | Genoa, truck to DC | 292.728 | 0 | 8.2981 | 38 | 1685.54 | 2016.27 | 3 | 3350 | 29 | Yes | 34 |
| MIL-2 | Milan DC | Castellan | CNX | Rotterdam, rail to Milan, truck to DC | 134.178 | 12.862 | 8.2981 | 57 | 1234.73 | 1532.64 | 1 | 3690 | 32 | Yes | 34 |
| MIL-3 | Milan DC | Norvane | NX2 | Rotterdam, rail to Milan, truck to DC | 134.178 | 12.862 | 8.2981 | 57 | 1489.95 | 1787.86 | 2 | 3470 | 31 | Yes | 34 |
| Heavy or light box: why the LA rail slots should carry the light freight |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rail emissions scale with cargo weight; vessel emissions per box do not. Today the guide rails the heavy compressors and coils and ships the light units all-water. kg CO2e per box at each family’s average weight: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Family | Ship-to | Avg cargo t | Boxes | What it is | Rail via LA (MP1) | Castellan Panama (CPX) | Norvane (NP1 / NC4) | Rail saves vs CPX | Rail saves vs Norvane |   |   |   |   |   |   |
| AH | Busan | 7.3864 | 42 | Air handlers | 2079.92 | 2613.02 | 2995.99 | 533.1 | 916.072 |   |   |   |   |   |   |
| CU | Busan | 7.4534 | 54 | Condensing units | 2084.58 | 2613.02 | 2995.99 | 528.44 | 911.412 |   |   |   |   |   |   |
| CP | Busan | 18.7624 | 34 | Compressors | 2870.41 | 2613.02 | 2995.99 | -257.395 | 125.577 |   |   |   |   |   |   |
| CL | Busan | 18.8604 | 27 | Coils, copper | 2877.22 | 2613.02 | 2995.99 | -264.206 | 118.766 |   |   |   |   |   |   |
| AH | Singapore | 7.5126 | 40 | Air handlers | 2756.69 | 3234.54 | 3744.53 | 477.854 | 987.836 |   |   |   |   |   |   |
| CU | Singapore | 7.6298 | 34 | Condensing units | 2764.83 | 3234.54 | 3744.53 | 469.712 | 979.694 |   |   |   |   |   |   |
| CP | Singapore | 18.5238 | 27 | Compressors | 3521.83 | 3234.54 | 3744.53 | -287.285 | 222.697 |   |   |   |   |   |   |
| CL | Singapore | 18.7978 | 21 | Coils, copper | 3540.87 | 3234.54 | 3744.53 | -306.325 | 203.658 |   |   |   |   |   |   |
| RT | Sydney | 9.8071 | 86 | Rooftop units | 2585.13 | 2532.68 | 2967.88 | -52.4568 | 382.745 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Weekly plan**

| Boxes to book, by lane and sailing week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40HC. Week = week on board vessel or train. The order-by-order split is on the Booking list tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Routing | Carrier / service | W01 | W02 | W03 | W04 | W05 | W06 | W07 | W08 | W09 | W10 | W11 | W12 | W13 |
|   | Week commencing |   | 2027-01-04 | 2027-01-11 | 2027-01-18 | 2027-01-25 | 2027-02-01 | 2027-02-08 | 2027-02-15 | 2027-02-22 | 2027-03-01 | 2027-03-08 | 2027-03-15 | 2027-03-22 | 2027-03-29 |
| Busan | lane total |   | 9 | 11 | 14 | 10 | 14 | 14 | 15 | 12 | 12 | 10 | 12 | 10 | 14 |
| BUS-1 | Rail to LA, direct | Meridian MP1 | 4 | 6 | 7 | 6 | 10 | 6 | 7 | 7 | 7 | 5 | 7 | 6 | 10 |
| BUS-3 | Panama, direct | Castellan CPX | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 5 | 0 | 2 | 5 | 0 | 0 |
| BUS-2 | Panama, direct | Norvane NP1 | 2 | 3 | 7 | 3 | 4 | 8 | 8 | 0 | 5 | 3 | 0 | 4 | 4 |
| Singapore | lane total |   | 10 | 9 | 10 | 11 | 11 | 9 | 10 | 8 | 9 | 10 | 5 | 11 | 9 |
| SIN-1 | Rail to LA, direct | Meridian MP1 | 6 | 4 | 3 | 4 | 0 | 4 | 3 | 3 | 3 | 5 | 3 | 4 | 0 |
| SIN-2 | Panama, direct | Castellan CPX | 4 | 5 | 7 | 7 | 11 | 5 | 7 | 5 | 6 | 5 | 2 | 7 | 9 |
| Sydney | lane total |   | 7 | 7 | 7 | 6 | 3 | 11 | 9 | 4 | 9 | 7 | 4 | 7 | 5 |
| SYD-2 | Panama, T/S Auckland | Castellan CPX | 7 | 7 | 7 | 6 | 3 | 9 | 7 | 4 | 8 | 7 | 4 | 7 | 5 |
| SYD-3 | Panama, T/S Tauranga | Norvane NP1 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 1 | 0 | 0 | 0 | 0 |
| Santos | lane total |   | 7 | 5 | 7 | 5 | 8 | 4 | 8 | 7 | 8 | 7 | 8 | 4 | 5 |
| SSZ-1 | Direct | Castellan CSA | 7 | 5 | 7 | 5 | 8 | 4 | 8 | 7 | 8 | 7 | 8 | 4 | 5 |
| San Antonio | lane total |   | 4 | 4 | 5 | 4 | 5 | 4 | 7 | 4 | 5 | 3 | 4 | 5 | 4 |
| SAI-1 | Panama, direct | Norvane NW1 | 4 | 4 | 5 | 4 | 5 | 4 | 7 | 4 | 5 | 3 | 4 | 5 | 4 |
| Duisburg DC | lane total |   | 11 | 9 | 12 | 6 | 7 | 7 | 10 | 5 | 10 | 11 | 11 | 7 | 6 |
| DUI-1 | Rotterdam, Rhine barge | Castellan CNX | 7 | 8 | 6 | 6 | 6 | 5 | 8 | 5 | 8 | 6 | 9 | 3 | 5 |
| DUI-3 | Rotterdam, Rhine barge | Norvane NX2 | 4 | 1 | 6 | 0 | 1 | 2 | 2 | 0 | 2 | 5 | 2 | 4 | 1 |
| Milan DC | lane total |   | 5 | 4 | 6 | 6 | 6 | 7 | 4 | 4 | 4 | 6 | 3 | 9 | 7 |
| MIL-2 | Rotterdam, rail to Milan | Castellan CNX | 5 | 4 | 6 | 6 | 6 | 7 | 4 | 4 | 4 | 6 | 3 | 9 | 7 |
| All lanes |   |   | 53 | 49 | 61 | 48 | 54 | 56 | 63 | 44 | 57 | 54 | 47 | 53 | 50 |
| Forecast boxes (excl. cancelled) |   |   | 53 | 49 | 61 | 48 | 54 | 56 | 63 | 44 | 57 | 54 | 47 | 53 | 50 |
| Check |   |   | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| If an order cancels or a box drops out, refill the space in this order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  LA rail (10 a week): lightest Busan boxes first, then lightest Singapore boxes. Give a rail slot to a compressor or coil box only if it would otherwise go unused. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Castellan CPX (14 a week): Singapore first, then Sydney, then Busan. Each box moved off Norvane saves about 510, 435 and 385 kg. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Castellan CNX (12 a week): Milan first, then Duisburg. The carbon saving is the same; putting the overflow on Duisburg is \$20 a box cheaper. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Anything left goes Norvane: NP1 for Busan and Sydney, NC4 for Singapore, NX2 with barge for Duisburg. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Booking list**

| Booking list: which order goes on which routing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per booking; 6 forecast lines are split between carriers (marked Split), so 424 lines make 430 rows. Filter by week or pick. Cancelled lines are excluded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fcst line | Sail week | Week commencing | Sales order | Plant | Destination | Description | Status | Boxes | VGM lb per box | Cargo t per box | Option today | Today kg CO2e | PICK | Carrier | Service |
| 33138 | W01 | 2027-01-04 | 4572265651 | Hockley 2 | Busan | Air handlers, floor loaded | FCST | 1 | 25370 | 7.6076 | BUS-2 | 2995.99 | BUS-1 | Meridian Pacific | MP1 |
| 33140 | W01 | 2027-01-04 | 4565799328 | Hockley 2 | Busan | Air handlers, floor loaded | FIRM | 2 | 24490 | 7.2085 | BUS-2 | 5991.98 | BUS-1 | Meridian Pacific | MP1 |
| 33145 | W01 | 2027-01-04 | 4574700029 | Hockley 2 | Busan | Air handlers, floor loaded | FIRM | 1 | 24920 | 7.4035 | BUS-2 | 2995.99 | BUS-1 | Meridian Pacific | MP1 |
| 33142 | W01 | 2027-01-04 | 4553726695 | Hockley 3 | Busan | Scroll compressors, returnable racks | FCST | 2 | 50270 | 18.9021 | BUS-1 | 5760.24 | BUS-2 | Norvane | NP1 |
| 33130 | W01 | 2027-01-04 | 4562341080 | Hockley 3 | Busan | Scroll compressors, returnable racks | FCST | 1 | 51420 | 19.4237 | BUS-1 | 2916.37 | BUS-3 | Castellan | CPX |
| 33153 | W01 | 2027-01-04 | 4522498300 | Hockley 3 | Busan | Coil slabs and copper kits, racked | FIRM | 2 | 49270 | 18.4485 | BUS-1 | 5697.2 | BUS-3 | Castellan | CPX |
| 33118 | W01 | 2027-01-04 | 4516467611 | Hockley 2 | Singapore | Air handlers, floor loaded | FCST | 1 | 24670 | 7.2901 | SIN-3 | 3744.53 | SIN-1 | Meridian Pacific | MP1 |
| 33125 | W01 | 2027-01-04 | 4539356575 | Hockley 2 | Singapore | Air handlers, floor loaded | FIRM | 3 | 24560 | 7.2402 | SIN-3 | 11233.6 | SIN-1 | Meridian Pacific | MP1 |
| 33150 | W01 | 2027-01-04 | 4580423899 | Hockley 2 | Singapore | Air handlers, floor loaded | FCST | 2 | 25280 | 7.5668 | SIN-3 | 7489.05 | SIN-1 | Meridian Pacific | MP1 |
| 33113 | W01 | 2027-01-04 | 4514583896 | Hockley 3 | Singapore | Scroll compressors, returnable racks | FCST | 2 | 49300 | 18.4621 | SIN-1 | 7035.09 | SIN-2 | Castellan | CPX |
| 33129 | W01 | 2027-01-04 | 4598747837 | Hockley 3 | Singapore | Coil slabs and copper kits, racked | FIRM | 2 | 51310 | 19.3738 | SIN-1 | 7161.8 | SIN-2 | Castellan | CPX |
| 33111 | W01 | 2027-01-04 | 4583464604 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FIRM | 1 | 30140 | 9.7713 | SYD-3 | 2967.88 | SYD-2 | Castellan | CPX |
| 33122 | W01 | 2027-01-04 | 4527332847 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FCST | 1 | 30580 | 9.9709 | SYD-3 | 2967.88 | SYD-2 | Castellan | CPX |
| 33131 | W01 | 2027-01-04 | 4567090084 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FCST | 1 | 30570 | 9.9663 | SYD-3 | 2967.88 | SYD-2 | Castellan | CPX |
| 33137 | W01 | 2027-01-04 | 4533447159 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FCST | 3 | 30230 | 9.8121 | SYD-3 | 8903.63 | SYD-2 | Castellan | CPX |
| 33147 | W01 | 2027-01-04 | 4526120303 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FCST | 1 | 30890 | 10.1115 | SYD-3 | 2967.88 | SYD-2 | Castellan | CPX |
| 33120 | W01 | 2027-01-04 | 4596013797 | Hockley 3 | Santos | Scroll compressors, returnable racks | FCST | 2 | 47940 | 17.8452 | SSZ-1 | 3396.18 | SSZ-1 | Castellan | CSA |
| 33134 | W01 | 2027-01-04 | 4565577787 | Hockley 3 | Santos | Scroll compressors, returnable racks | FCST | 2 | 46540 | 17.2102 | SSZ-1 | 3396.18 | SSZ-1 | Castellan | CSA |
| 33152 | W01 | 2027-01-04 | 4541049233 | Hockley 3 | Santos | Scroll compressors, returnable racks | FIRM | 3 | 49720 | 18.6526 | SSZ-1 | 5094.27 | SSZ-1 | Castellan | CSA |
| 33121 | W01 | 2027-01-04 | 4574940010 | Hockley 1 | San Antonio | Condensing units 2-5T | FIRM | 2 | 26590 | 8.161 | SAI-1 | 2697.37 | SAI-1 | Norvane | NW1 |
| 33136 | W01 | 2027-01-04 | 4535125395 | Hockley 1 | San Antonio | Condensing units 2-5T | FIRM | 2 | 26030 | 7.907 | SAI-1 | 2697.37 | SAI-1 | Norvane | NW1 |
| 33110 | W01 | 2027-01-04 | 4541316553 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 2 | 33830 | 11.445 | DUI-2 | 3214.92 | DUI-1 | Castellan | CNX |
| 33114 | W01 | 2027-01-04 | 4596869801 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FCST | 2 | 33080 | 11.1048 | DUI-2 | 3214.92 | DUI-1 | Castellan | CNX |
| 33155 | W01 | 2027-01-04 | 4596661596 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FCST | 3 | 33310 | 11.2092 | DUI-2 | 4822.37 | DUI-1 | Castellan | CNX |
| 33106 | W01 | 2027-01-04 | 4593663689 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 1 | 34580 | 11.7852 | DUI-2 | 1607.46 | DUI-3 | Norvane | NX2 |
| 33115 | W01 | 2027-01-04 | 4516071552 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 2 | 34330 | 11.6718 | DUI-2 | 3214.92 | DUI-3 | Norvane | NX2 |
| 33135 | W01 | 2027-01-04 | 4561430266 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 1 | 32680 | 10.9234 | DUI-2 | 1607.46 | DUI-3 | Norvane | NX2 |
| 33107 | W01 | 2027-01-04 | 4571581409 | Hockley 1 | Milan DC | Monobloc heat pumps, palletised | FCST | 1 | 27060 | 8.3742 | MIL-1 | 2016.27 | MIL-2 | Castellan | CNX |
| 33128 | W01 | 2027-01-04 | 4528484701 | Hockley 1 | Milan DC | Monobloc heat pumps, palletised | FIRM | 1 | 26140 | 7.9569 | MIL-1 | 2016.27 | MIL-2 | Castellan | CNX |
| 33141 | W01 | 2027-01-04 | 4572773682 | Hockley 1 | Milan DC | Monobloc heat pumps, palletised | FCST | 3 | 27240 | 8.4559 | MIL-1 | 6048.8 | MIL-2 | Castellan | CNX |
| 33156 | W02 | 2027-01-11 | 4581593823 | Hockley 1 | Busan | Condensing units 3-5T | FCST | 1 | 24670 | 7.2901 | BUS-2 | 2995.99 | BUS-1 | Meridian Pacific | MP1 |
| 33171 | W02 | 2027-01-11 | 4531771545 | Hockley 2 | Busan | Air handlers, floor loaded | FCST | 2 | 24990 | 7.4353 | BUS-2 | 5991.98 | BUS-1 | Meridian Pacific | MP1 |
| 33175 | W02 | 2027-01-11 | 4548329736 | Hockley 1 | Busan | Condensing units 3-5T | FCST | 3 | 24280 | 7.1132 | BUS-2 | 8987.97 | BUS-1 | Meridian Pacific | MP1 |
| 33157 | W02 | 2027-01-11 | 4588166830 | Hockley 3 | Busan | Scroll compressors, returnable racks | FCST | 3 | 50780 | 19.1334 | BUS-1 | 8688.58 | BUS-2 | Norvane | NP1 |
| 33159 | W02 | 2027-01-11 | 4562784615 | Hockley 3 | Busan | Scroll compressors, returnable racks | FIRM | 2 | 48820 | 18.2444 | BUS-1 | 5668.83 | BUS-3 | Castellan | CPX |
| 33169 | W02 | 2027-01-11 | 4551663837 | Hockley 2 | Singapore | Air handlers, floor loaded | FIRM | 1 | 25210 | 7.5351 | SIN-3 | 3744.53 | SIN-1 | Meridian Pacific | MP1 |
| 33172 | W02 | 2027-01-11 | 4549633400 | Hockley 2 | Singapore | Air handlers, floor loaded | FIRM | 2 | 24790 | 7.3446 | SIN-3 | 7489.05 | SIN-1 | Meridian Pacific | MP1 |
| 33192 | W02 | 2027-01-11 | 4559391658 | Hockley 1 | Singapore | Condensing units 2-4T | FIRM | 1 | 25360 | 7.6031 | SIN-3 | 3744.53 | SIN-1 | Meridian Pacific | MP1 |
| 33165 | W02 | 2027-01-11 | 4578284809 | Hockley 3 | Singapore | Coil slabs and copper kits, racked | FCST | 3 | 48850 | 18.258 | SIN-1 | 10510.1 | SIN-2 | Castellan | CPX |
| 33178 | W02 | 2027-01-11 | 4535326502 | Hockley 1 | Singapore | Condensing units 2-4T | FCST | 1 | 25660 | 7.7392 | SIN-3 | 3744.53 | SIN-2 | Castellan | CPX |
| 33181 | W02 | 2027-01-11 | 4566727512 | Hockley 3 | Singapore | Scroll compressors, returnable racks | FCST | 1 | 48820 | 18.2444 | SIN-1 | 3502.42 | SIN-2 | Castellan | CPX |
| 33167 | W02 | 2027-01-11 | 4562239125 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FIRM | 3 | 30040 | 9.7259 | SYD-3 | 8903.63 | SYD-2 | Castellan | CPX |
| 33176 | W02 | 2027-01-11 | 4527985812 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FIRM | 1 | 29960 | 9.6896 | SYD-3 | 2967.88 | SYD-2 | Castellan | CPX |
| 33191 | W02 | 2027-01-11 | 4560272241 | Hockley 2 | Sydney | Packaged rooftop units 6-12T | FIRM | 3 | 31120 | 10.2158 | SYD-3 | 8903.63 | SYD-2 | Castellan | CPX |
| 33170 | W02 | 2027-01-11 | 4589553785 | Hockley 3 | Santos | Scroll compressors, returnable racks | FIRM | 1 | 47290 | 17.5504 | SSZ-1 | 1698.09 | SSZ-1 | Castellan | CSA |
| 33183 | W02 | 2027-01-11 | 4579281900 | Hockley 3 | Santos | Scroll compressors, returnable racks | FCST | 2 | 47690 | 17.7318 | SSZ-1 | 3396.18 | SSZ-1 | Castellan | CSA |
| 33184 | W02 | 2027-01-11 | 4534108605 | Hockley 3 | Santos | Scroll compressors, returnable racks | FIRM | 1 | 46980 | 17.4098 | SSZ-1 | 1698.09 | SSZ-1 | Castellan | CSA |
| 33187 | W02 | 2027-01-11 | 4525662869 | Hockley 3 | Santos | Scroll compressors, returnable racks | FIRM | 1 | 50010 | 18.7842 | SSZ-1 | 1698.09 | SSZ-1 | Castellan | CSA |
| 33158 | W02 | 2027-01-11 | 4586857008 | Hockley 1 | San Antonio | Condensing units 2-5T | FCST | 1 | 25800 | 7.8027 | SAI-1 | 1348.69 | SAI-1 | Norvane | NW1 |
| 33182 | W02 | 2027-01-11 | 4582124991 | Hockley 1 | San Antonio | Condensing units 2-5T | FIRM | 3 | 25190 | 7.526 | SAI-1 | 4046.06 | SAI-1 | Norvane | NW1 |
| 33164 | W02 | 2027-01-11 | 4596442492 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 2 | 35080 | 12.012 | DUI-2 | 3214.92 | DUI-1 | Castellan | CNX |
| 33166 | W02 | 2027-01-11 | 4521480544 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 1 | 33390 | 11.2454 | DUI-2 | 1607.46 | DUI-1 | Castellan | CNX |
| 33168 | W02 | 2027-01-11 | 4583482912 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FIRM | 3 | 34940 | 11.9485 | DUI-2 | 4822.37 | DUI-1 | Castellan | CNX |
| 33185 | W02 | 2027-01-11 | 4582356296 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FCST | 2 | 34330 | 11.6718 | DUI-2 | 3214.92 | DUI-1 | Castellan | CNX |
| 33186 | W02 | 2027-01-11 | 4532003385 | Hockley 1 | Duisburg DC | Split heat pumps, palletised | FCST | 1 | 33150 | 11.1366 | DUI-2 | 1607.46 | DUI-3 | Norvane | NX2 |
| 33161 | W02 | 2027-01-11 | 4582340799 | Hockley 1 | Milan DC | Monobloc heat pumps, palletised | FIRM | 2 | 27140 | 8.4105 | MIL-1 | 4032.53 | MIL-2 | Castellan | CNX |
| 33190 | W02 | 2027-01-11 | 4599617544 | Hockley 1 | Milan DC | Monobloc heat pumps, palletised | FIRM | 1 | 27130 | 8.406 | MIL-1 | 2016.27 | MIL-2 | Castellan | CNX |

… (373 more rows and more columns in the original file)

**Sheet: Parts**

| Parts shipments: call on each of the 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick = lowest-CO2e routing that still arrives by the required date. LCL days count from the next Thursday CFS cut-off; air days from the ready date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ship ref | Dest | Contents | Gross kg | Charge-able kg | Ready | Required on site | LCL cut-off (Thu) | Reason | Today | Today kg CO2e | LCL arrives | Slack days | Freighter arrives | Slack days | Belly arrives |
| AP-70411 | Sydney | ECM motors, blower wheels | 2140 | 2690 | 2027-01-05 | 2027-03-19 | 2027-01-07 | STD AIR | SYD-A1 | 25370.8 | 2027-02-23 | 24 | 2027-01-12 | 66 | 2027-01-09 |
| AP-70418 | Singapore | Inverter drive boards, 40 cs | 1480 | 1930 | 2027-01-07 | 2027-01-15 | 2027-01-07 | LINE DOWN | SIN-A1 | 22081.2 | 2027-03-04 | -48 | 2027-01-13 | 2 | 2027-01-11 |
| AP-70423 | Sydney | Contactors, capacitors, relays | 1890 | 2240 | 2027-01-11 | 2027-03-24 | 2027-01-14 | STD AIR | SYD-A1 | 22406.9 | 2027-03-02 | 22 | 2027-01-18 | 65 | 2027-01-15 |
| AP-70430 | Singapore | Expansion valves, driers | 2650 | 3180 | 2027-01-13 | 2027-04-02 | 2027-01-14 | STOCK | SIN-A1 | 39537.3 | 2027-03-11 | 22 | 2027-01-19 | 73 | 2027-01-17 |
| AP-70436 | Sydney | Compressor crankcase heaters | 1220 | 1610 | 2027-01-15 | 2027-01-20 | 2027-01-21 | LINE DOWN | SYD-A1 | 14463.7 | 2027-03-09 | -48 | 2027-01-22 | -2 | 2027-01-19 |
| AP-70442 | Singapore | Fan blades, guards | 1760 | 2350 | 2027-01-20 | 2027-03-22 | 2027-01-21 | STD AIR | SIN-A1 | 26258.7 | 2027-03-18 | 4 | 2027-01-26 | 55 | 2027-01-24 |
| AP-70449 | Sydney | Coil coating kits (non-DG), brackets | 2310 | 2780 | 2027-01-22 | 2027-03-16 | 2027-01-28 | STD AIR | SYD-A1 | 27386.2 | 2027-03-16 | 0 | 2027-01-29 | 46 | 2027-01-26 |
| AP-70455 | Singapore | Control modules | 940 | 1220 | 2027-01-27 | 2027-02-08 | 2027-01-28 | WARRANTY | SIN-A1 | 14024.5 | 2027-03-25 | -45 | 2027-02-02 | 6 | 2027-01-31 |
| AP-70461 | Sydney | Thermostats, wire harness | 1980 | 2470 | 2027-02-01 | 2027-04-12 | 2027-02-04 | STOCK | SYD-A1 | 23473.9 | 2027-03-23 | 20 | 2027-02-08 | 63 | 2027-02-05 |
| AP-70468 | Sydney | Reversing valves | 2060 | 2390 | 2027-02-03 | 2027-02-17 | 2027-02-04 | WARRANTY | SYD-A1 | 24422.3 | 2027-03-23 | -34 | 2027-02-10 | 7 | 2027-02-07 |
| AP-70474 | Singapore | Blower assemblies | 2420 | 3010 | 2027-02-08 | 2027-04-23 | 2027-02-11 | STD AIR | SIN-A1 | 36105.8 | 2027-04-08 | 15 | 2027-02-14 | 68 | 2027-02-12 |
| AP-70480 | Singapore | Scroll compressors, 22 ea | 1640 | 2080 | 2027-02-12 | 2027-02-24 | 2027-02-18 | LINE DOWN | SIN-A1 | 24468.4 | 2027-04-15 | -50 | 2027-02-18 | 6 | 2027-02-16 |
| AP-70487 | Sydney | Filter racks, plenums | 1570 | 2110 | 2027-02-17 | 2027-04-10 | 2027-02-18 | STOCK | SYD-A1 | 18613.1 | 2027-04-06 | 4 | 2027-02-24 | 45 | 2027-02-21 |
| AP-70495 | Sydney | Motors, mounts | 2280 | 2700 | 2027-02-22 | 2027-05-07 | 2027-02-25 | STD AIR | SYD-A1 | 27030.5 | 2027-04-13 | 24 | 2027-03-01 | 67 | 2027-02-26 |
| AP-70502 | Singapore | Drain pans, coil ends | 1830 | 2260 | 2027-03-01 | 2027-05-21 | 2027-03-04 | STD AIR | SIN-A1 | 27303.1 | 2027-04-29 | 22 | 2027-03-07 | 75 | 2027-03-05 |
| AP-70509 | Sydney | Inverter drive boards | 1340 | 1760 | 2027-03-05 | 2027-03-17 | 2027-03-11 | WARRANTY | SYD-A1 | 15886.4 | 2027-04-27 | -41 | 2027-03-12 | 5 | 2027-03-09 |
| AP-70516 | Singapore | Line sets, fittings | 2090 | 2640 | 2027-03-10 | 2027-05-28 | 2027-03-11 | STOCK | SIN-A1 | 31182.2 | 2027-05-06 | 22 | 2027-03-16 | 73 | 2027-03-14 |
| AP-70522 | Sydney | Condenser fan motors | 1750 | 2200 | 2027-03-16 | 2027-03-29 | 2027-03-18 | LINE DOWN | SYD-A1 | 20747.1 | 2027-05-04 | -36 | 2027-03-23 | 6 | 2027-03-20 |
| Total |   |   | 33350 | 41620 |   |   |   |   |   | 440762 |   |   |   |   |   |
| Parts routings: CO2e per tonne and rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emissions run on gross kg, cost on chargeable kg. Non-CO2 effects of flying are not in the library factors, so the air figures are on the low side. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Dest | Routing | USD per chargeable kg | Days | Legs, kg CO2e per t | Terminals, kg per t | Total kg CO2e per t |   |   |   |   |   |   |   |   |
| SYD-A1 | SYD | Belly, IAH-LAX-SYD | 5.1 | 4 | 11855.5 | 0 | 11855.5 |   |   |   |   |   |   |   |   |
| SYD-A2 | SYD | Truck to DFW, freighter DFW-HNL-SYD | 5.45 | 7 | 8433.35 | 0 | 8433.35 |   |   |   |   |   |   |   |   |
| SYD-LCL | SYD | LCL, Panama, T/S Auckland | 0.58 | 47 | 155.235 | 5.7 | 160.935 |   |   |   |   |   |   |   |   |
| SIN-A1 | SIN | Belly, IAH-FRA-SIN | 5.35 | 4 | 14919.7 | 0 | 14919.7 |   |   |   |   |   |   |   |   |
| SIN-A2 | SIN | Freighter IAH-ANC-ICN-SIN | 5.7 | 6 | 9441.07 | 0 | 9441.07 |   |   |   |   |   |   |   |   |
| SIN-LCL | SIN | LCL, Panama, direct | 0.61 | 56 | 197.321 | 3.8 | 201.121 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Space &amp; contract**

| Weekly space used and Castellan minimum quantity |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plan boxes against guaranteed slots per sailing, and the MQC position at 31 March 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Service (guaranteed per sailing) | Slots | W01 | W02 | W03 | W04 | W05 | W06 | W07 | W08 | W09 | W10 | W11 | W12 | W13 | Boxes |
| Meridian MP1, LA rail included | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 130 |
| Castellan CPX, Asia / Oceania | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 11 | 14 | 14 | 179 |
| Castellan CNX, North Europe | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 9 | 12 | 12 | 12 | 12 | 12 | 153 |
| Castellan CSA, East Coast S. America | 10 | 7 | 5 | 7 | 5 | 8 | 4 | 8 | 7 | 8 | 7 | 8 | 4 | 5 | 83 |
| Within the guarantee every week? |   | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok | ok |   |
| Norvane has open space on every string (Vikram, 12 Oct; Norvane, 2 Oct), so it has no row. CSZ is barred (Suez), CSB is over the Santos day limit, CWS is not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Castellan minimum quantity, contract CSL-26-0417 (ends 31 March 2027) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Today’s guide | Plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum, boxes | 1650 | 1650 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lifted Apr to Sep: 1,626 TEU ÷ 2 | 813 | 813 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Q4 bookings | 407 | 407 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Needed in Q1 | 430 | 430 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Castellan boxes in Q1 | 195 | 415 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shortfall, boxes | 235 | 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shortfall charge, USD | 58750 | 3750 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The scorecard counts liftings in TEU. Read as boxes it would look as if the minimum is already met; it is not. Closing the last 15 boxes would mean moving San Antonio freight from Norvane to Castellan CWS: \$80 a box cheaper after the charge, but 83 kg more CO2e each. We left them where they emit … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Today’s guide uses Castellan only for Duisburg and Santos. Every box that drops out of a Castellan booking after approval adds \$250 to the charge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Norvane**

| Norvane’s two offers, and the scrubber trade-off |   |   |   |   |   |
|---|---|---|---|---|---|
| LNG string NX2, ECO Delivery, and what it would cost to keep our boxes off scrubber ships. |   |   |   |   |   |
| 1. NX2, the LNG string, against Castellan CNX to Rotterdam |   |   |   |   |   |
|   | NX2 (LNG) | CNX (HSFO) | NX2 vs CNX |   |   |
| As each carrier prints it, g per TEU-km | 31.6 | 57.4 | -0.4495 |   |   |
| On one basis: WTW CO2e, 70% full | 69.2647 | 57.4 | 0.2067 |   |   |
| Per box, Duisburg by barge, kg | 1749.96 | 1494.73 | 0.1707 |   |   |
| Per box, Milan by rail, kg | 1787.86 | 1532.64 | 0.1665 |   |   |
| NX2 if no methane escaped at all, g per TEU-km | 60.5469 | 57.4 | 0.0548 |   |   |
| Norvane’s claim: NX2 vs its VLSFO fleet (41.6 g) | 31.6 | 41.6 | -0.2404 |   |   |
| The same comparison, well-to-wake CO2e | 69.2647 | 70.8292 | -0.0221 |   |   |
| Reading: the 24% is real for CO2 at the funnel. Add upstream gas and methane slip and it is about 2%. Castellan’s string simply emits less per box-km, scrubbers or not. NX2 loses to CNX even with zero methane slip, so the answer does not hang on the slip figure. |   |   |   |   |   |
| 2. ECO Delivery on the Norvane boxes that remain in the plan |   |   |   |   |   |
| Option | Boxes in plan | Vessel kg per box | Certified cut, t | Fee, USD | USD per t certified |
| SAI-1 (San Antonio) | 58 | 1191.21 | 58.0357 | 22330 | 384.763 |
| BUS-2 (Busan) | 51 | 2838.51 | 121.602 | 19635 | 161.47 |
| DUI-3 (Duisburg DC) | 30 | 1489.95 | 37.5468 | 11550 | 307.616 |
| SYD-3 (Sydney) | 5 | 2791.4 | 11.7239 | 1925 | 164.195 |
| All Norvane boxes | 144 |   | 228.908 | 55440 | 242.193 |
| None of this is in our totals. The fuel is burned somewhere in Norvane’s fleet, not necessarily under our boxes, so the corporate basis (ISO 14083, physical emissions of the actual shipment) cannot count it. It can only be disclosed on a separate line. It would fit under the ceiling if Ruth wants … |   |   |   |   |   |
| 3. Keeping our boxes off scrubber ships (all five CNX ships run HSFO with open-loop scrubbers) |   |   |   |   |   |
| Move all CNX boxes to NX2, same barge and rail | Boxes | CO2e, t | Freight, USD | Castellan charge, USD | Net USD |
| Duisburg DUI-1 to DUI-3 | 82 | 20.9282 | -19680 | 20500 | 820 |
| Milan MIL-2 to MIL-3 | 71 | 18.1208 | -15620 | 17750 | 2130 |
| Total | 153 | 39.049 | -35300 | 38250 | 2950 |
| CNX boxes, today’s guide | 112 |   |   |   |   |
| CNX boxes, plan | 153 |   |   |   |   |
| Rough washwater estimate (order of magnitude, not for quoting outside) |   |   |   |   |   |
| Fuel burned, g per TEU-km: CNX intensity ÷ 3.7 g CO2e per g HSFO | 15.5135 |   |   |   |   |
| Engine energy, kWh per TEU-km, at 175 g fuel per kWh | 0.0886 |   |   |   |   |
| Open-loop washwater, t per MWh (IMO reference flow) | 45 |   |   |   |   |
| Washwater per box Houston to Rotterdam, t | 85.8114 |   |   |   |   |
| Extra boxes on scrubber ships vs today | 41 |   |   |   |   |

**Sheet: Carrier factors**

| Putting the three carriers on one basis |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Target basis: g CO2e per TEU-km, well-to-wake, 70% vessel utilisation, over distance actually sailed. |   |   |   |   |   |   |   |   |   |   |
| 1. Well-to-wake multiplier for Norvane’s tank-to-wake CO2 figures |   |   |   |   |   |   |   |   |   |   |
| Fuel | Multiplier | How it is built (per kg of fuel) | CO2 | CH4 + N2O as CO2e | Upstream | WTW total |   |   |   |   |
| VLSFO | 1.1918 | (combustion CO2 + CH4 + N2O + upstream) ÷ combustion CO2 | 3.114 | 0.0506 | 0.5467 | 3.7114 |   |   |   |   |
| LNG | 1.5343 | Same, with 1.7% of the fuel leaving unburned as methane | 2.7033 | 0.5361 | 0.9083 | 4.1477 |   |   |   |   |
| 2. Castellan and Norvane services |   |   |   |   |   |   |   |   |   |   |
| Service | Carrier | Trade | As reported, g per TEU-km | Reported as | Fuel | Utilisation in figure | WTW multiplier | Common basis, g CO2e per TEU-km | Used by options | Comment |
| CNX | Castellan | US Gulf - North Europe | 57.4 | WTW CO2e | HSFO | 0.7 | 1 | 57.4 | DUI-1/2, MIL-2 | H1 2026, already on the common basis |
| CPX | Castellan | US Gulf - Asia/Oceania via Panama | 59.8 | WTW CO2e | VLSFO | 0.7 | 1 | 59.8 | BUS-3, SIN-2, SYD-2 | H1 2026, already on the common basis |
| CSZ | Castellan | US Gulf - Asia via Suez | 51.2 | WTW CO2e | n/a | 0.7 | 1 | 51.2 | SIN-4 (barred) | H1 2026, already on the common basis |
| CSA | Castellan | US Gulf - East Coast South America | 66 | WTW CO2e | VLSFO | 0.7 | 1 | 66 | SSZ-1 | H1 2026, already on the common basis |
| CSB | Castellan | US Gulf - ECSA slow string | 55.8 | WTW CO2e | VLSFO | 0.7 | 1 | 55.8 | SSZ-3 (too slow) | H1 2026, already on the common basis |
| CWS | Castellan | US Gulf - West Coast South America | 69.5 | WTW CO2e | VLSFO | 0.7 | 1 | 69.5 | SAI-2 | H1 2026, already on the common basis |
| NX2 | Norvane | US Gulf - North Europe | 31.6 | TTW CO2 | LNG | 1 | 1.5343 | 69.2647 | DUI-3/4, MIL-3 | Grossed up for empty slots and upstream |
| NX5 | Norvane | US Gulf - Mediterranean | 41.8 | TTW CO2 | VLSFO | 1 | 1.1918 | 71.1697 | MIL-1 | Grossed up for empty slots and upstream |
| NP1 | Norvane | US Gulf - Asia/Oceania via Panama | 40.6 | TTW CO2 | VLSFO | 1 | 1.1918 | 69.1265 | BUS-2, SYD-3 | Grossed up for empty slots and upstream |
| NC4 | Norvane | US Gulf - South East Asia via Cape | 37.9 | TTW CO2 | VLSFO | 1 | 1.1918 | 64.5295 | SIN-3 | Grossed up for empty slots and upstream |
| NS3 | Norvane | US Gulf - East Coast South America | 43.5 | TTW CO2 | VLSFO | 1 | 1.1918 | 74.0641 | SSZ-2 | Grossed up for empty slots and upstream |
| NW1 | Norvane | US Gulf - West Coast South America | 39.2 | TTW CO2 | VLSFO | 1 | 1.1918 | 66.7429 | SAI-1 | Grossed up for empty slots and upstream |
| 3. Meridian Pacific (reports kg per box; used as reported) |   |   |   |   |   |   |   |   |   |   |
| Lane | Service | Calculator query | kg CO2e per 40HC, ocean only | Average km sailed | Port table, nm | Sailed ÷ port table | g per TEU-km (check) |   |   |   |
| KRPUS | MP1 | 880414, 40HC row, WTW, 70%, GLEC v3 | 1384 | 11142 | 5230 | 1.1503 | 62.1073 |   |   |   |
| SGSIN | MP1 | 880416, 40HC row, WTW, 70%, GLEC v3 | 2052 | 16784 | 7880 | 1.1501 | 61.1296 |   |   |   |
| AUSYD | MP1 | 880418, 40HC row, WTW, 70%, GLEC v3 | 1721 | 13868 | 6510 | 1.1502 | 62.0493 |   |   |   |
| Why this matters: side by side as printed, Norvane’s figures (31.6 to 43.5) look 32 to 45% better than Castellan’s (51.2 to 69.5). They leave out upstream fuel, methane and empty slots. Once all three are on one basis, the order reverses on every lane the two carriers share except the west coast of … |   |   |   |   |   |   |   |   |   |   |

**Sheet: Legs**

| Leg-by-leg build-up |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every leg from Vikram’s sheet, converted to km and multiplied by its factor. Feeds CO2e per box and Parts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Leg | Mode | From | To | Distance | Unit | Km in table | Service | Adjusted km | Factor | Factor unit | kg per box | kg per tonne |
| BUS-1 | 1 | Truck | Hockley plant | UP Englewood ramp, Houston | 37 | mi | 59.5457 |   | 59.5457 | 1.28 | kg per box-km | 76.2185 | 0 |
| BUS-1 | 2 | Rail | UP Englewood ramp, Houston | Los Angeles ramp | 1648 | mi | 2652.2 |   | 2652.2 | 0.0262 | kg per t-km | 0 | 69.4876 |
| BUS-1 | 3 | Truck | Los Angeles ramp | Port of Los Angeles | 24 | mi | 38.6243 |   | 38.6243 | 1.28 | kg per box-km | 49.439 | 0 |
| BUS-1 | 4 | Ocean | USLAX Los Angeles | KRPUS Busan | 5230 | nm | 9685.96 | MP1 | 11142 | 62.1073 | g per TEU-km | 1384 | 0 |
| BUS-2 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| BUS-2 | 2 | Ocean | USHOU Houston | KRPUS Busan | 9640 | nm | 17853.3 | NP1 | 20531.3 | 69.1265 | g per TEU-km | 2838.51 | 0 |
| BUS-3 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| BUS-3 | 2 | Ocean | USHOU Houston | KRPUS Busan | 9640 | nm | 17853.3 | CPX | 20531.3 | 59.8 | g per TEU-km | 2455.54 | 0 |
| SIN-1 | 1 | Truck | Hockley plant | UP Englewood ramp, Houston | 37 | mi | 59.5457 |   | 59.5457 | 1.28 | kg per box-km | 76.2185 | 0 |
| SIN-1 | 2 | Rail | UP Englewood ramp, Houston | Los Angeles ramp | 1648 | mi | 2652.2 |   | 2652.2 | 0.0262 | kg per t-km | 0 | 69.4876 |
| SIN-1 | 3 | Truck | Los Angeles ramp | Port of Los Angeles | 24 | mi | 38.6243 |   | 38.6243 | 1.28 | kg per box-km | 49.439 | 0 |
| SIN-1 | 4 | Ocean | USLAX Los Angeles | SGSIN Singapore | 7880 | nm | 14593.8 | MP1 | 16784 | 61.1296 | g per TEU-km | 2052 | 0 |
| SIN-2 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SIN-2 | 2 | Ocean | USHOU Houston | SGSIN Singapore | 12080 | nm | 22372.2 | CPX | 25728 | 59.8 | g per TEU-km | 3077.07 | 0 |
| SIN-3 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SIN-3 | 2 | Ocean | USHOU Houston | SGSIN Singapore | 13050 | nm | 24168.6 | NC4 | 27793.9 | 64.5295 | g per TEU-km | 3587.05 | 0 |
| SIN-4 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SIN-4 | 2 | Ocean | USHOU Houston | SGSIN Singapore | 11790 | nm | 21835.1 | CSZ | 25110.3 | 51.2 | g per TEU-km | 2571.3 | 0 |
| SYD-1 | 1 | Truck | Hockley plant | UP Englewood ramp, Houston | 37 | mi | 59.5457 |   | 59.5457 | 1.28 | kg per box-km | 76.2185 | 0 |
| SYD-1 | 2 | Rail | UP Englewood ramp, Houston | Los Angeles ramp | 1648 | mi | 2652.2 |   | 2652.2 | 0.0262 | kg per t-km | 0 | 69.4876 |
| SYD-1 | 3 | Truck | Los Angeles ramp | Port of Los Angeles | 24 | mi | 38.6243 |   | 38.6243 | 1.28 | kg per box-km | 49.439 | 0 |
| SYD-1 | 4 | Ocean | USLAX Los Angeles | AUSYD Sydney | 6510 | nm | 12056.5 | MP1 | 13868 | 62.0493 | g per TEU-km | 1721 | 0 |
| SYD-2 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SYD-2 | 2 | Ocean | USHOU Houston | NZAKL Auckland | 7960 | nm | 14741.9 | CPX | 16953.2 | 59.8 | g per TEU-km | 2027.6 | 0 |
| SYD-2 | 3 | Ocean | NZAKL Auckland | AUSYD Sydney | 1290 | nm | 2389.08 | CPX | 2747.44 | 59.8 | g per TEU-km | 328.594 | 0 |
| SYD-3 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SYD-3 | 2 | Ocean | USHOU Houston | NZTRG Tauranga | 7960 | nm | 14741.9 | NP1 | 16953.2 | 69.1265 | g per TEU-km | 2343.83 | 0 |
| SYD-3 | 3 | Ocean | NZTRG Tauranga | AUSYD Sydney | 1520 | nm | 2815.04 | NP1 | 3237.3 | 69.1265 | g per TEU-km | 447.566 | 0 |
| SSZ-1 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SSZ-1 | 2 | Ocean | USHOU Houston | BRSSZ Santos | 5480 | nm | 10149 | CSA | 11671.3 | 66 | g per TEU-km | 1540.61 | 0 |
| SSZ-2 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SSZ-2 | 2 | Ocean | USHOU Houston | COCTG Cartagena | 1520 | nm | 2815.04 | NS3 | 3237.3 | 74.0641 | g per TEU-km | 479.535 | 0 |
| SSZ-2 | 3 | Ocean | COCTG Cartagena | BRSSZ Santos | 4420 | nm | 8185.84 | NS3 | 9413.72 | 74.0641 | g per TEU-km | 1394.44 | 0 |
| SSZ-3 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SSZ-3 | 2 | Ocean | USHOU Houston | JMKIN Kingston | 1290 | nm | 2389.08 | CSB | 2747.44 | 55.8 | g per TEU-km | 306.615 | 0 |
| SSZ-3 | 3 | Ocean | JMKIN Kingston | BRSSZ Santos | 4370 | nm | 8093.24 | CSB | 9307.23 | 55.8 | g per TEU-km | 1038.69 | 0 |
| SAI-1 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SAI-1 | 2 | Ocean | USHOU Houston | CLSAI San Antonio | 4190 | nm | 7759.88 | NW1 | 8923.86 | 66.7429 | g per TEU-km | 1191.21 | 0 |
| SAI-2 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| SAI-2 | 2 | Ocean | USHOU Houston | PECLL Callao | 2930 | nm | 5426.36 | CWS | 6240.31 | 69.5 | g per TEU-km | 867.404 | 0 |
| SAI-2 | 3 | Ocean | PECLL Callao | CLSAI San Antonio | 1310 | nm | 2426.12 | CWS | 2790.04 | 69.5 | g per TEU-km | 387.815 | 0 |
| DUI-1 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| DUI-1 | 2 | Ocean | USHOU Houston | NLRTM Rotterdam | 5050 | nm | 9352.6 | CNX | 10755.5 | 57.4 | g per TEU-km | 1234.73 | 0 |
| DUI-1 | 3 | Barge | Rotterdam | Duisburg DeCeTe | 225 | km | 225 |   | 225 | 0.0265 | kg per t-km | 0 | 5.9625 |
| DUI-1 | 4 | Truck | Duisburg DeCeTe | Duisburg DC | 14 | km | 14 |   | 14 | 1.05 | kg per box-km | 14.7 | 0 |
| DUI-2 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| DUI-2 | 2 | Ocean | USHOU Houston | NLRTM Rotterdam | 5050 | nm | 9352.6 | CNX | 10755.5 | 57.4 | g per TEU-km | 1234.73 | 0 |
| DUI-2 | 3 | Truck | Rotterdam | Duisburg DC | 205 | km | 205 |   | 205 | 1.05 | kg per box-km | 215.25 | 0 |
| DUI-3 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| DUI-3 | 2 | Ocean | USHOU Houston | NLRTM Rotterdam | 5050 | nm | 9352.6 | NX2 | 10755.5 | 69.2647 | g per TEU-km | 1489.95 | 0 |
| DUI-3 | 3 | Barge | Rotterdam | Duisburg DeCeTe | 225 | km | 225 |   | 225 | 0.0265 | kg per t-km | 0 | 5.9625 |
| DUI-3 | 4 | Truck | Duisburg DeCeTe | Duisburg DC | 14 | km | 14 |   | 14 | 1.05 | kg per box-km | 14.7 | 0 |
| DUI-4 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| DUI-4 | 2 | Ocean | USHOU Houston | NLRTM Rotterdam | 5050 | nm | 9352.6 | NX2 | 10755.5 | 69.2647 | g per TEU-km | 1489.95 | 0 |
| DUI-4 | 3 | Truck | Rotterdam | Duisburg DC | 205 | km | 205 |   | 205 | 1.05 | kg per box-km | 215.25 | 0 |
| MIL-1 | 1 | Truck | Hockley plant | Barbours Cut, Houston | 58 | mi | 93.342 |   | 93.342 | 1.28 | kg per box-km | 119.478 | 0 |
| MIL-1 | 2 | Ocean | USHOU Houston | ITGOA Genoa | 5560 | nm | 10297.1 | NX5 | 11841.7 | 71.1697 | g per TEU-km | 1685.54 | 0 |

… (33 more rows in the original file)

**Sheet: Assumptions**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = typed in from a source document; change one and everything recalculates except the routing picks, which were set by an optimiser. |   |   |   |   |
| Ref | Input | Value | Unit | Source / why |
| DAF | Ocean distance adjustment, shortest track to distance sailed | 1.15 | multiplier | GLEC default +15% for sea. Meridian’s own average sailed distances come out at 1.15 times the port table on all three lanes we use (see Carrier factors). |
| UTN | Vessel utilisation applied to Norvane’s nominal-capacity figures | 0.7 | share of nominal TEU | Norvane divides by nominal capacity (as if every slot were full). Castellan and Meridian report at 70%, the Clean Cargo convention. |
| TEU | TEU per 40HC | 2 | TEU | Clean Cargo convention; Meridian’s 40HC figures are exactly twice its 20DC. |
| TARE | Container tare taken off VGM | 3900 | kg | Forecast “Read me”. ISO 14083 counts freight mass, not the box. Set to 0 to test gross weight. |
| LBKG | Pounds to kg | 0.4536 | kg per lb | Definition. Forecast VGM is in lb. |
| MIKM | Miles to km | 1.6093 | km per mi | Definition |
| NMKM | Nautical miles to km | 1.852 | km per nm | Definition |
| AIRD | Air distance adjustment, per flight leg | 95 | km | GLEC / ISO 14083: great circle + 95 km. Routing sheet gives great circle. |
| CH4 | Methane, 100-year GWP (fossil) | 29.8 | kg CO2e per kg | IPCC AR6 |
| N2O | Nitrous oxide, 100-year GWP | 273 | kg CO2e per kg | IPCC AR6 |
| VCO2 | VLSFO: CO2 from combustion | 3.114 | kg per kg fuel | FuelEU Maritime Reg. (EU) 2023/1805, Annex II, residual grades. NOT in library v7: Sharon to confirm. |
| VCH4 | VLSFO: CH4 | 0.0001 | kg per kg fuel | As above |
| VN2O | VLSFO: N2O | 0.0002 | kg per kg fuel | As above |
| VLHV | VLSFO: lower heating value | 40.5 | MJ per kg | As above |
| VWTT | VLSFO: upstream (well-to-tank) | 13.5 | g CO2e per MJ | As above |
| LCO2 | LNG: CO2 from combustion | 2.75 | kg per kg fuel | FuelEU Annex II. NOT in library v7: Sharon to confirm. |
| LN2O | LNG: N2O | 0.0001 | kg per kg fuel | As above |
| SLIP | LNG: methane slip, unburned share of fuel | 0.017 | share | FuelEU default for slow-speed Otto dual-fuel. Norvane lists WinGD 8X72DF, a low-pressure Otto engine. |
| LLHV | LNG: lower heating value | 49.1 | MJ per kg | FuelEU Annex II |
| LWTT | LNG: upstream (well-to-tank) | 18.5 | g CO2e per MJ | FuelEU Annex II |
| LS01 | Truck, US drayage | 1.28 | kg per box-km | Factor library v7, LS-01 |
| LS02 | Truck, EU haulage | 1.05 | kg per box-km | Factor library v7, LS-02 |
| LS03 | Truck, LTL / road feeder | 0.118 | kg per t-km | Factor library v7, LS-03 |
| LS10 | Rail, US intermodal | 0.0262 | kg per t-km | Factor library v7, LS-10 |
| LS11 | Rail, EU intermodal | 0.0118 | kg per t-km | Factor library v7, LS-11 |
| LS20 | Barge, Rhine | 0.0265 | kg per t-km | Factor library v7, LS-20 |
| HB01 | Ocean terminal, per call | 19 | kg per box | Factor library v7, HB-01 |
| HB02 | Rail or barge ramp, per lift | 9.5 | kg per box | Factor library v7, HB-02 |
| HB03 | LCL terminal and CFS, per call | 1.9 | kg per t | Factor library v7, HB-03 |
| AR01 | Air belly, under 3,700 km | 0.97 | kg per t-km | Factor library v7, AR-01 |
| AR02 | Air belly, long haul | 0.79 | kg per t-km | Factor library v7, AR-02 |
| AR03 | Air freighter, long haul | 0.58 | kg per t-km | Factor library v7, AR-03 |
| OC09 | Ocean LCL | 0.0071 | kg per t-km sailed | Factor library v7, OC-09 |
| CAP | Q1 freight ceiling | 2954000 | USD | Ruth White, RC-2026-31 |
| MQC | Castellan minimum quantity | 1650 | FEU | Contract summary CSL-26-0417 |
| PEN | Castellan shortfall charge | 250 | USD per FEU | Contract summary CSL-26-0417 |
| LIFT | Castellan liftings, Apr to Sep 2026 | 1626 | TEU (not boxes) | Castellan scorecard, Liftings tab. All 40HC, so 813 boxes. |
| Q4B | Castellan Q4 2026 bookings | 407 | 40HC | Vikram, 12 Oct 2026 |
| ECOF | ECO Delivery fee | 385 | USD per 40ft | Norvane statement, 2 Oct 2026 |
| ECOR | ECO Delivery certified reduction | 0.84 | share of vessel WTW | Norvane statement, 2 Oct 2026 |
| Today’s routing guide (who goes where now) |   |   |   |   |
|   | Ship-to \| family (lookup key) | Option today |   |   |
|   | KRPUS\|CP | BUS-1 |   |   |
|   | KRPUS\|CL | BUS-1 |   |   |
|   | KRPUS\|CU | BUS-2 |   |   |
|   | KRPUS\|AH | BUS-2 |   |   |
|   | SGSIN\|CP | SIN-1 |   |   |
|   | SGSIN\|CL | SIN-1 |   |   |
|   | SGSIN\|CU | SIN-3 |   |   |
|   | SGSIN\|AH | SIN-3 |   |   |
|   | AUSYD\|RT | SYD-3 |   |   |
|   | BRSSZ\|CP | SSZ-1 |   |   |
|   | CLSAI\|CU | SAI-1 |   |   |
|   | DEDUI\|HP | DUI-2 |   |   |
|   | ITMIL\|HP | MIL-1 |   |   |

**Sheet: Sensitivity &amp; Q2**

| How solid is the number, and what comes next |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Scenario values are pasted results. To reproduce one, change the cell named and read the Summary tab. |   |   |   |   |   |   |
| 1. The saving under different assumptions (same routing picks throughout) |   |   |   |   |   |   |
| Scenario | Cell to change | Today, t | Plan, t | Saving, t | Saving, % | What it tells us |
| Our basis |   | 2147.79 | 1580.73 | 567.061 | 0.264 | The number to quote |
| Norvane ships run 80% full, not 70% | Norvane utilisation = 0.80 | 2026.9 | 1546.7 | 480.2 | 0.2369 | Biggest swing. Norvane does not publish actual load; 70% is the standard convention. |
| Higher upstream emissions for VLSFO, 18 g/MJ instead of 13.5 | VLSFO upstream = 18 | 2195.3 | 1591.9 | 603.4 | 0.2749 | Saving rises. Our factor is the cautious one. |
| No methane slip on NX2 | LNG methane slip = 0 | 2147.8 | 1575.1 | 572.7 | 0.2666 | Castellan still beats NX2. |
| Methane slip 3.1% | LNG methane slip = 0.031 | 2147.8 | 1585.5 | 562.3 | 0.2618 | Only 30 boxes ride NX2, so it hardly matters. |
| Methane on a 20-year view | Methane GWP = 82.5 | 2148.5 | 1590.5 | 558 | 0.2597 | Not the corporate basis. NX2 becomes worse than VLSFO via Genoa. |
| No 15% added to sea distance | Ocean distance adjustment = 1.00 | 1987 | 1440.6 | 546.4 | 0.275 | Meridian’s km still include it, so this understates the rail lanes. |
| Rail and barge on gross weight, container included | Container tare = 0 | 2177.3 | 1622.1 | 555.2 | 0.255 | Costs the rail options a little; picks hold. |
| No 95 km added per flight leg | Air distance adjustment = 0 | 2142.5 | 1579.3 | 563.2 | 0.2629 | Negligible. |
| AP-70449 flies by freighter instead of LCL | (Parts tab) | 2147.8 | 1599.8 | 548 | 0.2551 | If Elijah cannot accept zero slack. |
| All three tight LCL shipments fly by freighter | (Parts tab) | 2147.8 | 1629.1 | 518.7 | 0.2415 | The most cautious parts call. |
| We re-ran the optimiser under each of the first nine scenarios. The best possible re-pick never beat these picks by more than 3 t, so the bookings hold even where the tonnage moves. |   |   |   |   |   |   |
| 2. Where a deeper Q2 cut would come from (Q1 volumes, against the plan) |   |   |   |   |   |   |
| Lever | Size, t a quarter | Freight, USD | What has to happen |   |   |   |
| Stop expediting: hold the urgent parts forward in Sydney and Singapore | up to 94 | -64800 | Seven shipments still fly and make 96 t between them, 6% of the plan. By LCL they would make 2 t. Drive boards, control modules, compressors, valves, motors and heaters are the parts to stock. |   |   |   |
| Mixed loads: light air handlers on top of heavy compressors | up to \~100, theoretical | n/a | Compressor and coil boxes leave about 30% of the cube empty. Perfect fill would need 135 boxes instead of 157 for Busan and 104 instead of 122 for Singapore. Needs the plants to test it; nobody has. |   |   |   |
| More slots: Meridian 10 to 15 a week and CPX 14 to 20 | 39.8 | 35470 | Clears all Norvane overflow to Busan and Sydney. CPX belongs in the new Castellan contract (current one ends 31 March); Meridian said to ask after peak. |   |   |   |
| Meridian to 15 alone | 34.3 | 38530 | The better of the two if only one is possible. |   |   |   |
| CPX to 20 alone | 18.6 | 8770 | Cheaper per tonne. |   |   |   |
| Santos on the slow string (CSB), limit raised from 35 to 41 days | 12.5 | -17750 | Cheaper and cleaner, six days over the current limit. Six slots a week. |   |   |   |
| CNX from 12 to 18 a week | 7.7 | 7200 | Clears the Duisburg overflow off NX2. More boxes on scrubber ships. |   |   |   |
| Singapore via Suez (CSZ), if Security lifts the bar | 53.7 | -17300 | For information only. CS-26-118 is a safety call and we are not asking to change it. |   |   |   |
| Electric drayage Hockley to port | part of \~80 | n/a | The plant-to-port truck leg is about 80 t a quarter. No electric option is in the sheet; ask for quotes. |   |   |   |
| These overlap, so they do not add up. Freight change leaves out any Castellan shortfall charge, since the next contract’s terms are open. |   |   |   |   |   |   |

**Sheet: Notes**

| Assumptions, method and wording |   |
|---|---|
| What we assumed, how the picks were made, and what can be said with the number. |   |
| Wording for the annual report |   |
| 1 | QUOTE THIS: “Our Q1 2027 export plan emits 567 tonnes CO2e (26%) less than the same freight would have under our previous routing guide, well-to-wake, on the ISO 14083 / GLEC basis.” Scope if asked: 689 containers and 18 parts shipments out of Houston. |
| 2 | CAN say: it is a planned saving, against our previous guide, for the same freight. 340 t comes from taking parts off belly air and 227 t from re-routing containers. |
| 3 | CANNOT say yet: “we cut” or “we reduced”. Nothing has sailed. After 31 March, recalculate both sides on boxes actually shipped, routings actually used and H1 2027 carrier data, then report it as achieved. |
| 4 | CANNOT compare with the 1,214 t for Q1 2026 in the spring deck. That is the TMS default: tank-to-wake CO2, flat factors, 10 t a box, 668 boxes. It is a different measure on a different volume, so there is no year-on-year claim here. |
| 5 | CANNOT add Norvane ECO Delivery certificates to this figure, or repeat Norvane’s “24% lower” for LNG as a full-footprint claim. |
| 6 | CANNOT call it total climate impact. Air factors leave out non-CO2 effects at altitude. |
| 7 | If the report covers calendar 2026, this belongs in the forward-looking section. Q1 2027 emissions fall in the 2027 inventory. |
| 8 | Before it goes to the assurance provider: Sharon to accept the fuel conversion factors we used for Norvane (next section, item 2). They are not in library v7. |
| 9 | Do not use the TMS dashboard to track this. On TMS default factors the boxes go from 870 t to 845 t, so most of the gain would not show. |
| Carbon method |   |
| 1 | Castellan: H1 2026 figures used as published (well-to-wake CO2e, 70% utilisation, distance sailed, verified). They supersede FY2025 from 1 July 2026. |
| 2 | Norvane: published as tank-to-wake CO2 over nominal capacity. Divided by 70% and multiplied by 1.19 (VLSFO) or 1.53 (LNG) to reach the same basis. Fuel factors are the FuelEU Maritime defaults with IPCC AR6 100-year warming values, entered from published references without live access; check them … |
| 3 | Meridian: calculator export, used as reported for the 40HC. Already well-to-wake at 70%. It is a calculator output, not an assured statement. |
| 4 | Ocean distances in the routing sheet are shortest track. Raised 15% to distance sailed for Castellan, Norvane and LCL. Meridian’s reported km already include it. |
| 5 | Cargo weight is VGM converted from lb, less 3,900 kg tare. Each forecast line is calculated at its own weight; CO2e per box shows the lane average. |
| 6 | Air distances are great circle plus 95 km per flight leg. IAH-LAX uses the medium-haul factor. Parts emissions use gross kg; parts cost uses chargeable kg. |
| 7 | Transhipment adds a third terminal call, as counted in the routing sheet. Road, rail and barge factors already include empty running. |
| Routing and commercial assumptions |   |
| 1 | Picks were set by an integer optimiser, week by week: lowest CO2e first, then lowest cost, then fewest split orders. It had every in-rules option for all 424 live lines. Because each week’s answer is the lowest possible, and the total is under the ceiling, spending more would not lower the … |
| 2 | 15 cancelled lines (25 boxes) are left out. FIRM and FCST are both planned: 278 firm, 411 forecast. |
| 3 | Barred or too slow: SIN-4 (Suez, CS-26-118) and SSZ-3 (41 days against 35). |
| 4 | Castellan liftings are in TEU, so 1,626 TEU is 813 boxes. With 407 in Q4 that leaves 430 to lift in Q1. The plan lifts 415, so \$3,750 is in our total. Today’s guide would lift 195 and owe \$58,750. |
| 5 | W13 sails 29 to 31 March, so it counts toward the Castellan minimum. Any W13 roll into April would not. |
| 6 | Guaranteed slots are treated as hard limits for Castellan and Meridian. Norvane is treated as open, per Vikram and Norvane. |
| 7 | “By the required date” includes the date itself. That matters for AP-70449 only. If it flies by freighter instead, the saving falls by 19 t to 548 t and the plan costs \$13,539 more. |
| 8 | Three LCL shipments (AP-70442, AP-70449, AP-70487) have less than a week of slack, so one missed weekly sailing makes them late. Flying all three by freighter would cut the saving by 48 t to 519 t and add \$35,776, still under the ceiling. |
| 9 | Today’s parts baseline is all 18 by belly air, as booked. |
| Other environmental effects of the plan |   |
| 1 | Scrubbers: all five Castellan CNX ships burn high-sulphur fuel with open-loop scrubbers, which wash exhaust sulphur, metals and PAHs into the sea. The plan puts 153 boxes on them, 41 more than today. Rough estimate: about 85 t of washwater per box per crossing (Norvane tab). Avoiding them costs 39 … |
| 2 | Methane: 30 Duisburg boxes ride NX2, whose engines leak unburned methane. Over 20 years methane weighs almost three times as much as on the 100-year basis. On that view NX2 is the worst of the North Europe and Mediterranean options. |
| 3 | Los Angeles: 130 boxes go by diesel train and truck into the LA port area, up from 109. That adds local exhaust in communities that already have a lot of it. |
| 4 | Panama: 293 boxes go through the canal, up from 240, mainly because Singapore moves off the Cape route. Each transit draws on Gatun Lake fresh water. |
| 5 | Shore power: one CNX ship (Castellan Ebro) and the Santos ships cannot plug in at berth. |

… (1 more sheets in the original file: Forecast rev C)

## Q1-2027\_routing\_memo\_Ruth\_White.docx

[Open the file](output/Q1-2027_routing_memo_Ruth_White.docx) · Word document, 39 KB

**To:** Ruth White, VP Global Logistics  
**From:** International Desk, with Sustainability Programs  
**Date:** 22 October 2026, for Routing Council 27 October (GTL-48213)

**We recommend the Council adopts the attached routing for January to March.** For the same 689 boxes and 18 parts shipments, it emits 26% less CO2e than today’s guide. It costs \$2,890,822, which is \$63,178 under your ceiling, and stays inside every ground rule.

|                            | **Today’s guide** | **Plan**        | **Change**     |
|----------------------------|-------------------|-----------------|----------------|
| Boxes, t CO2e              | 1,707             | 1,480           | −227           |
| Parts, t CO2e              | 441               | 100             | −340           |
| **Total, t CO2e**          | **2,148**         | **1,581**       | **−567**       |
| Freight, boxes and parts   | \$2,953,920       | \$2,887,072     | −\$66,847      |
| Castellan shortfall charge | \$58,750          | \$3,750         | −\$55,000      |
| **Total cost**             | **\$3,012,670**   | **\$2,890,822** | **−\$121,847** |

Your ceiling was built from today’s guide, but left out the \$58,750 we would owe Castellan for missing our contract minimum. The plan lifts 220 more boxes with them, which nearly clears it. (Tonnes are rounded separately.)

#### What we need from you

1.  **Approve the guide**, with a standing rule for parts: ocean LCL unless it misses the required date, then freighter, and passenger-flight belly only as a last resort.

2.  **Accept more boxes on scrubber ships to North Europe, or pay to avoid them.** We recommend accepting for Q1. Avoiding them adds 39 t CO2e and about \$3,000. Details below.

3.  **Accept tight dates on three LCL parts shipments.** AP-70449 to Sydney lands on its due date with no slack. If Elijah can have it ready one day early, on 21 January, it gains a week. AP-70442 and AP-70487 have four days. One missed sailing makes any of them late. Flying all three by freighter costs \$35,776 and cuts the saving to 519 t.

#### What changes

- **Parts (−340 t).** All 18 fly belly today. Eleven have time to go by sea, six can take a freighter, and one has to stay on belly.

- **Busan, Singapore, Sydney (−187 t).** Today we put heavy compressors and coils on the LA train and ship light units all-water. Rail emissions rise with weight and ship emissions per box do not, so we swap them. Castellan via Panama then takes as much of the rest as it has room for, ahead of Norvane.

- **Milan (−34 t).** Castellan to Rotterdam and rail, instead of Norvane to Genoa and truck.

- **Duisburg (−5 t, \$38,560 cheaper).** Rhine barge instead of truck.

- **Santos and San Antonio.** No change. They are already on the lowest option your rules allow.

More money would not cut further this quarter. The limit is weekly space at Meridian and Castellan.

#### Norvane’s two offers

**LNG ships: only as overflow.** Their “24% lower” counts only CO2 from the funnel. Add fuel production and leaked methane and it is about 2% against their own fleet. Per box to Duisburg, LNG emits 17% more than Castellan. We use it for 30 Duisburg boxes, in weeks when Castellan is full.

**ECO Delivery: no for Q1.** The biofuel may be burned on a different ship from the one carrying our box, so the certificate cannot count toward our footprint on your carbon basis. Covering our 144 Norvane boxes would cost \$55,440 for 229 t of certificates. If you want to support it, report it on a separate line and never net it off.

#### Environmental downsides

- **Scrubber discharge.** All five Castellan ships to North Europe burn high-sulphur fuel and wash the exhaust into the sea, roughly 85 tonnes of contaminated water per box per crossing by our estimate. We would have 153 boxes on them, up from 112.

- **Los Angeles and Panama.** 130 boxes go by diesel train and truck through LA, up from 109. 293 go through the Panama Canal, which uses fresh water, up from 240.

- **Methane.** The LNG ships we use for overflow leak some. It is in our numbers.

#### Where to look in Q2

- **Urgent parts, up to 94 t.** Seven shipments still fly. Stocking those parts in Sydney and Singapore removes the need.

- **Mixed loads, up to about 100 t in theory.** Compressor boxes leave about 30% of the space empty. Loading light units with them means fewer boxes. The plants need to test it.

- **More space, about 40 t for \$35,000.** Ask Castellan for 20 Asia slots a week in the new contract (this one ends 31 March), and Meridian for 15.

- **Santos, 13 t less and \$17,750 cheaper.** Needs your day limit raised from 35 to 41.

#### The number to quote

**“Our Q1 2027 export plan emits 567 tonnes CO2e (26%) less than the same freight would have under our previous routing guide, well-to-wake, on the ISO 14083 / GLEC basis.”**

**We can say** it is a planned saving for the same freight. **We can’t yet say** “we cut” or “we reduced”; recalculate on actual sailings after 31 March. If the report covers 2026, put this in the outlook section. We also can’t compare it with the 1,214 t shown for Q1 2026, which is a narrower measure on different volume.

The main uncertainty is how full Norvane’s ships run, which they don’t publish. We used the 70% industry standard; at 80% the saving is 480 t and the routing picks still hold. Sharon should also sign off the fuel factors we used to convert Norvane’s figures, which are not in our library, before this goes to assurance.
