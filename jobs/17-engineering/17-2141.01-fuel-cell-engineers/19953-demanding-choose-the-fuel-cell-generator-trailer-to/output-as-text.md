# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DP-100Z\_concept\_evaluation.xlsx

[Open the file](output/DP-100Z_concept_evaluation.xlsx) · Excel workbook, 93 KB

**Sheet: Summary**

| DP-100Z concept evaluation for Gate 2, March 19, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Evaluation of three fuel cell trailers against the DP-125 diesel. Change numbers on Inputs; this page follows. |   |   |   |   |   |   |   |
| Recommendation |   |   |   |   |   |   |   |
| Build Concept C, the Cuyahoga CP-4 propane solid oxide trailer, for the Long-term desk only. Take fuel offer P-1. Sign one deviation: waive the 60-minute ready gate (G2) and judge cost (G6) on that desk alone. Keep Events and Contractor on diesel for now. |   |   |   |   |   |   |   |
| Does it hold with the inputs now set? | Yes: only G2 is missed |   |   |   |   |   |   |
|   | DP-125 diesel | A hydrogen | B methanol | C propane | DP-125, Long-term | C, Long-term only | Where it comes from |
| Fuel offer assumed | diesel | H-3 | M-1 | P-1 | diesel | P-1 | Inputs |
| Net power, new, 43 °C, kW | 100 | 101.501 | 105.432 | 117.942 | 100 | 117.942 | Power |
| Net power, end of stack life, 43 °C, kW |   | 84.5315 | 93.6473 | 102.701 |   | 102.701 | Power. Gate: 100 |
| Cost, \$/kWh | 0.5821 | 1.1055 | 0.9897 | 0.9382 | 0.5065 | 0.6428 | Cost\_GHG |
| Cost, times DP-125 |   | 1.8993 | 1.7004 | 1.6118 |   | 1.269 | Gate: 1.35 or less |
| Greenhouse gas, kg CO2e/kWh | 1.2118 | 1.0528 | 1.0502 | 0.6869 | 1.1231 | 0.6205 | Cost\_GHG, well to receptacle |
| Greenhouse gas against DP-125 |   | -0.1312 | -0.1334 | -0.4332 |   | -0.4475 | Gate: -35% or lower |
| Stack life on Long-term rent, years |   | 3.4612 | 1.6202 | 3.992 |   | 3.992 | Cost\_GHG |
| Gates missed (of 7) |   | 3 | 3 | 2 |   | 1 | Gates |
| Columns B to E are the whole program fleet: all three desks in today's proportions, 60 trailers a year. Columns F and G are the Long-term desk alone, about 24 trailers a year. Green meets the gate, red misses it. |   |   |   |   |   |   |   |
| Cost build-up, \$/kWh | DP-125 diesel | A hydrogen | B methanol | C propane | DP-125, Long-term | C, Long-term only |   |
| Unit | 0.0737 | 0.2958 | 0.2899 | 0.4461 | 0.0461 | 0.3139 |   |
| Stack or engine exchanges | 0.0437 | 0.046 | 0.1354 | 0.1667 | 0.0373 | 0.0537 |   |
| Service | 0.058 | 0.0511 | 0.078 | 0.0896 | 0.0464 | 0.0622 |   |
| Fuel | 0.4066 | 0.7126 | 0.4864 | 0.2358 | 0.3768 | 0.213 |   |
| Cost gate, \$/kWh | 0.7858 | 0.7858 | 0.7858 | 0.7858 | 0.6838 | 0.6838 |   |
| Where to look | Sheet |   |   |   |   |   |   |
| Change prices, stack life, factors | Inputs |   |   |   |   |   |   |
| Trailer parts lists | BOM |   |   |   |   |   |   |
| Days, moves and loads by desk | Duty, LoadBins |   |   |   |   |   |   |
| Why hydrogen is not zero | FuelCarbon |   |   |   |   |   |   |
| Hot-day and end-of-life power | Power |   |   |   |   |   |   |
| Full cost and greenhouse gas build-up | Cost\_GHG |   |   |   |   |   |   |
| All six fuel offers, by desk | Offers |   |   |   |   |   |   |
| What would change the answer | Sensitivity |   |   |   |   |   |   |
| Comparison with scorecard v1 | Scorecard |   |   |   |   |   |   |
| How it was done, and checks | Method |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs: change the yellow cells |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything else in the workbook recalculates. Yellow = number from the folder or an assumption you can change. All money is 2026 US\$. |   |   |   |   |   |
| Costing rules and gates (PRD-041 rev C) |   |   |   |   |   |
| Real discount rate | 0.08 |   |   |   | PRD section 5 |
| Service life | 10 | years |   |   | PRD section 5 |
| Capital recovery factor | 0.149 | per year |   |   | Worked out |
| Cost limit, times DP-125 | 1.35 | x |   |   | G6 |
| Greenhouse gas cut required | 0.35 |   |   |   | G5 |
| Net power required | 100 | kW AC |   |   | G1 |
| Hottest ambient | 43 | °C |   |   | G1 |
| Program |   |   |   |   |   |
| Units built per year, all desks | 60 | per year |   |   | PRD section 2 |
| Years of production in service at end of 2030 | 3 | years |   |   | PRD section 2 |
| Events desk: DP-125 units today | 96 | units |   |   | Rental register, Fleet sheet |
| Contractor desk: DP-125 units today | 148 | units |   |   | Rental register, Fleet sheet |
| Long-term desk: DP-125 units today | 168 | units |   |   | Rental register, Fleet sheet |
| Events desk: share of new builds | 0.233 |   |   |   | Same proportion as fleet (register, Fleet sheet) |
| Contractor desk: share of new builds | 0.3592 |   |   |   | Same proportion as fleet (register, Fleet sheet) |
| Long-term desk: share of new builds | 0.4078 |   |   |   | Same proportion as fleet (register, Fleet sheet) |
| How to read vendor quantity prices (1 or 2) | 1 | 1 or 2 |   |   | 1 = interpolate between quoted quantities on a log scale.  2 = strict price break: pay the 10-a-year price until 50 a year, then the 50 price until 250. |
| Load adjustment | 1 | x |   |   | 1.00 = as logged. Try 0.90 or 1.10 to test the small logger sample. |
| DP-125 diesel (sheet FS-125 issue 7) |   |   |   |   |   |
| New trailer | 92000 | \$ |   |   |   |
| Diesel, delivered | 4.05 | \$/gal |   |   | 2026 budget |
| DEF | 3.6 | \$/gal |   |   |   |
| DEF use | 0.04 | of diesel volume |   |   |   |
| Oil and filter service | 780 | \$ |   |   |   |
| every | 500 | run hours |   |   |   |
| DPF clean and belts | 1150 | \$ |   |   |   |
| every | 3000 | run hours |   |   |   |
| Engine exchange | 27500 | \$ |   |   |   |
| every | 15000 | run hours |   |   | Shop record, 61 engines |
| Fuel offers (Terry Wilson packet, first quarter 2026) |   |   |   |   |   |
| Offer | Price, \$ | Offered per year | Unit | CO2e override, kg/unit | Note |
| H-1 Trenton Channel, by-product hydrogen | 8.4 | 255500 | kg |   | 700 kg/day firm. Price includes pod swap. |
| H-2 Straits, electrolytic hydrogen | 12.9 | 1095000 | kg |   | Up to 3,000 kg/day. 70% take-or-pay after year 2. |
| H-3 Great Lakes Cryogenic, liquid hydrogen | 11.6 | 3650000 | kg |   | Up to 10,000 kg/day. Fuel surcharge reviewed yearly. |
| M-1 Saginaw Bay, natural-gas methanol | 2.18 | no limit | gal neat |   | No volume limit. Price is for neat methanol; blending is extra. |
| M-2 Saginaw Bay, biogenic methanol | 5.35 | 380000 | gal neat |   | 380,000 gal/yr total, fixed through 2031. |
| P-1 Thumb Area Propane Co-op, HD-5 | 2.42 | no limit | gal |   | No volume limit. Supplier budget range next five winters \$2.10 to \$3.20. |
| CO2e override: leave blank to use the figure built up on FuelCarbon. Type a number (for example a supplier claim of 0) to see its effect. |   |   |   |   |   |
| Blending methanol to 60/40 premix | 0.24 | \$/gal premix |   |   | Water included |
| Offer used for Concept A (1 = H-1, 2 = H-2, 3 = H-3) | 3 |   |   |   | H-3 is the only hydrogen offer big enough for 180 trailers (see Offers) |
| Offer used for Concept B (1 = M-1, 2 = M-2) | 1 |   |   |   | M-2 covers only a small part of the fleet (see Offers) |
| Emission factors (Rouge Bend 2026 issue, well to tank plus combustion) |   |   |   |   |   |
| Diesel | 12.5 | kg CO2e/gal |   |   | Upstream + combustion |
| Propane, HD-5 | 7.05 | kg CO2e/gal |   |   | Upstream + combustion |
| Natural gas | 65.9 | kg CO2e/MMBtu HHV |   |   | Upstream + combustion |
| Methanol, natural-gas based | 5.57 | kg CO2e/gal neat |   |   | Upstream + combustion |
| Methanol, biogenic | 1.35 | kg CO2e/gal neat |   |   | Upstream + combustion |
| Hydrogen, steam methane reforming, at plant gate | 10.6 | kg CO2e/kg |   |   |   |
| Compressed hydrogen haul, under 30 miles | 0.35 | kg CO2e/kg |   |   |   |
| Liquid hydrogen haul, about 250 miles | 0.75 | kg CO2e/kg |   |   |   |
| Grid electricity, annual average | 0.463 | kg CO2e/kWh |   |   |   |
| Grid electricity, non-baseload | 0.712 | kg CO2e/kWh |   |   |   |
| Grid factor used for hydrogen (1 = average, 2 = non-baseload) | 1 |   |   |   | 1 is the kinder choice for hydrogen. A large new load would arguably be served by non-baseload plant, which is dirtier. |
| Grid factor in use | 0.463 | kg CO2e/kWh |   |   |   |
| Liquefaction electricity | 12.5 | kWh/kg |   |   | Process energy sheet; supplier gives none |
| Compression, H-1 | 3.4 | kWh/kg |   |   | Offer letter |
| Electrolysis plus compression, H-2 | 60 | kWh/kg |   |   | Offer letter |

… (58 more rows in the original file)

**Sheet: BOM**

| Trailer builds, in-house items |   |   |   |   |   |
|---|---|---|---|---|---|
| Copied from inhouse\_BOM\_rev4. Prices do not move with quantity. Power units are priced on Inputs. |   |   |   |   |   |
| Concept A | Description | Qty | Unit \$ | Extended \$ | Remarks |
| A-02 | Tandem trailer, 21k GVWR, enclosure, fenders | 1 | 27600 | 27600 |   |
| A-03 | Hydrogen pod, Type IV, 64 kg usable, frame and manifold | 1 | 71500 | 71500 | One pod stays with the unit. Swaps come with the fuel offer. |
| A-04 | Battery, LFP, 60 kWh / 130 kW | 1 | 18900 | 18900 |   |
| A-05 | Inverter and 480/208 V output panel, 95.5% eff. | 1 | 15800 | 15800 | Same inverter on mule |
| A-06 | Radiator HX-118 twin fan, pumps, DI loop | 1 | 8700 | 8700 | Same core as the 2024 mule |
| A-07 | Hydrogen detection, purge, E-stop | 1 | 4100 | 4100 |   |
| A-08 | Controls, telematics | 1 | 3300 | 3300 |   |
| A-09 | Shop labor, h | 115 | 92 | 10580 |   |
|   | House items, total |   |   | 160480 |   |
| Concept B | Description | Qty | Unit \$ | Extended \$ | Remarks |
| B-02 | Tandem trailer, 17k GVWR, enclosure | 1 | 24800 | 24800 |   |
| B-03 | Premix tank, double wall, 1,250 L, stainless | 1 | 16900 | 16900 |   |
| B-04 | Battery, LFP, 90 kWh / 130 kW | 1 | 27300 | 27300 |   |
| B-05 | 480/208 V output panel | 1 | 7400 | 7400 | Inverter is in B-01 |
| B-06 | Tank heat, methanol vapor detection, vent stack | 1 | 6150 | 6150 |   |
| B-07 | Telematics | 1 | 1150 | 1150 |   |
| B-08 | Shop labor, h | 105 | 92 | 9660 |   |
|   | House items, total |   |   | 93360 |   |
| Concept C | Description | Qty | Unit \$ | Extended \$ | Remarks |
| C-02 | Tri-axle trailer, 24k GVWR, air-ride, enclosure | 1 | 38900 | 38900 | Air ride is vendor requirement |
| C-03 | Propane skid, 2 x 60 gal, liquid draw and vaporizer | 1 | 14600 | 14600 |   |
| C-04 | Battery, LFP, 120 kWh / 150 kW | 1 | 36400 | 36400 |   |
| C-05 | 480/208 V output panel | 1 | 7400 | 7400 | Inverter is in C-01 |
| C-06 | Exhaust stack, heat shield, guard | 1 | 8150 | 8150 |   |
| C-07 | Telematics | 1 | 1150 | 1150 |   |
| C-08 | Crane and rigging at build | 1 | 2200 | 2200 |   |
| C-09 | Shop labor, h | 139 | 92 | 12788 |   |
|   | House items, total |   |   | 121588 |   |

**Sheet: Duty**

| The work our trailers do |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Days and moves come from the rental register (every contract). Load shape comes from the 35 logged contracts, kept separate by desk. |   |   |   |   |   |   |   |   |
| Per unit per year | Events | Contractor | Long-term | Fleet mix |   |   |   |   |
| Total days on rent in 2025 | 15485 | 36036 | 49710 |   |   |   |   |   |
| Contracts started in 2025 (deliveries) | 3348 | 957 | 323 |   |   |   |   |   |
| Days on rent per unit | 161.302 | 243.487 | 295.893 | 245.706 |   |   |   |   |
| Deliveries per unit | 34.875 | 6.4662 | 1.9226 | 11.233 |   |   |   |   |
| Average load over all hours on rent, kW | 28.9759 | 18.3129 | 41.9239 |   |   |   |   |   |
| Share of hours on rent with the unit running | 0.6202 | 1 | 1 |   |   |   |   |   |
| kWh delivered per unit | 112173 | 107014 | 297720 | 185980 |   |   |   |   |
| Run hours per unit | 2400.92 | 5843.68 | 7101.43 | 5554.35 |   |   |   |   |
| Cold starts per unit (Concepts A and B) | 161.302 | 6.4662 | 1.9226 | 40.6917 |   |   |   |   |
| Share of new builds | 0.233 | 0.3592 | 0.4078 |   |   |   |   |   |
| Share of kWh delivered | 0.1405 | 0.2067 | 0.6528 |   |   |   |   |   |
| Events units are switched off overnight and restarted: the loggers show one start per day on rent. Contractor and Long-term units run day and night, so one start per delivery. |   |   |   |   |   |   |   |   |
| The loggers were fitted by convenience, not by plan. 71% of logged hours are Long-term, but Long-term is 49% of days on rent and 41% of units. Averaging the raw file would misstate the fleet, so each desk is weighted by its own register days and unit count. |   |   |   |   |   |   |   |   |
| Contracts already out on 1 January 2025 are not counted as 2025 deliveries. 196 of 33,312 logged hours are missing (cell link drops) and are treated as average hours. |   |   |   |   |   |   |   |   |
| Logged contract | Desk | Unit | Hours logged | Days on rent | Mean load, kW | Highest hour, kW | 1-min peak, kW | Hours off |
| RC-119294 | Events | 1204 | 48 | 2 | 28.13 | 55.1 | 72.3 | 18 |
| RC-120017 | Events | 1263 | 120 | 5 | 31.22 | 66.7 | 96.8 | 45 |
| RC-120725 | Events | 1242 | 216 | 9 | 32 | 62.5 | 93.9 | 81 |
| RC-120857 | Events | 1271 | 168 | 7 | 27.73 | 61.4 | 109.1 | 70 |
| RC-122324 | Events | 1202 | 120 | 5 | 23.63 | 45.6 | 99.7 | 40 |
| RC-122807 | Events | 1223 | 144 | 6 | 24.81 | 57.4 | 97.1 | 54 |
| RC-124168 | Events | 1217 | 72 | 3 | 31.24 | 61.3 | 95.4 | 27 |
| RC-124201 | Events | 1227 | 144 | 6 | 28.18 | 59.9 | 99.7 | 60 |
| RC-124741 | Events | 1266 | 48 | 2 | 29.81 | 64.5 | 82.6 | 20 |
| RC-125618 | Events | 1287 | 120 | 5 | 33.33 | 61.5 | 105.6 | 40 |
| RC-126166 | Events | 1202 | 72 | 3 | 28.17 | 57.9 | 90 | 27 |
| RC-126177 | Events | 1214 | 144 | 6 | 36.65 | 68.2 | 102.9 | 48 |
| RC-126358 | Events | 1293 | 168 | 7 | 24.64 | 48.4 | 120.5 | 63 |
| RC-126373 | Events | 1257 | 48 | 2 | 29.79 | 58.2 | 81.2 | 18 |
| RC-127383 | Events | 1202 | 48 | 2 | 23.04 | 46.4 | 59.4 | 20 |
| RC-127455 | Events | 1284 | 48 | 2 | 22.46 | 45.9 | 57.6 | 20 |
| RC-128125 | Events | 1268 | 144 | 6 | 30.41 | 64.1 | 85 | 60 |
| RC-118966 | Contractor | 1340 | 720 | 30 | 20.28 | 62.5 | 105.7 | 0 |
| RC-120590 | Contractor | 1411 | 1224 | 51 | 16.38 | 49.2 | 100.8 | 0 |
| RC-120772 | Contractor | 1325 | 432 | 18 | 19.5 | 52.7 | 95 | 0 |
| RC-120816 | Contractor | 1430 | 970 | 41 | 18.28 | 53 | 123.5 | 0 |
| RC-121825 | Contractor | 1346 | 502 | 21 | 19.57 | 57.4 | 96.6 | 0 |
| RC-122293 | Contractor | 1311 | 661 | 28 | 17.24 | 50.5 | 97.1 | 0 |
| RC-124782 | Contractor | 1414 | 840 | 35 | 17.6 | 49.6 | 104.8 | 0 |
| RC-126444 | Contractor | 1410 | 432 | 18 | 17.44 | 49 | 96.7 | 0 |
| RC-126567 | Contractor | 1368 | 716 | 30 | 18.88 | 49.2 | 98.3 | 0 |
| RC-127217 | Contractor | 1313 | 702 | 30 | 17.97 | 52.2 | 109.6 | 0 |
| RC-127709 | Contractor | 1377 | 642 | 27 | 20.41 | 53.7 | 109.9 | 0 |
| RC-119177 | Long-term | 1598 | 2056 | 86 | 45.76 | 69.6 | 123.5 | 0 |
| RC-119735 | Long-term | 1656 | 4937 | 208 | 43.33 | 62.9 | 123.5 | 0 |
| RC-120240 | Long-term | 1546 | 3214 | 135 | 43.46 | 62.9 | 123.5 | 0 |
| RC-120321 | Long-term | 1558 | 3998 | 167 | 39.41 | 58.6 | 114.7 | 0 |
| RC-120744 | Long-term | 1639 | 2326 | 98 | 38.21 | 56.3 | 112.4 | 0 |
| RC-120802 | Long-term | 1517 | 2703 | 113 | 40.66 | 64.1 | 117.6 | 0 |
| RC-122763 | Long-term | 1593 | 4169 | 174 | 42.48 | 65.3 | 118 | 0 |

**Sheet: Curves**

| Vendor performance tables |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| As quoted. Straight-line interpolation between points. |   |   |   |   |   |   |   |   |   |   |
| DP-125: load, kW | 0 | 25 | 50 | 75 | 100 |   |   |   |   |   |
| Diesel, gal/h | 1.15 | 2.75 | 4.25 | 5.85 | 7.6 |   |   |   |   |   |
| B: net AC, kW | 0 | 10 | 25 | 50 | 75 | 105 |   |   |   |   |
| Premix, L/h (new stack) | 9 | 17.5 | 29.5 | 52.5 | 78 | 112 |   |   |   |   |
| C: net AC, kW | 0 | 10 | 25 | 40 | 50 | 75 | 100 | 118 |   |   |
| Fuel, MMBtu/h HHV (new) | 0.083 | 0.142 | 0.216 | 0.306 | 0.366 | 0.534 | 0.712 | 0.862 |   |   |
| A: current density, A/cm² | 0.05 | 0.1 | 0.2 | 0.4 | 0.6 | 0.8 | 1 | 1.2 | 1.4 | 1.5 |
| Module net DC, kW (new) | 5.3 | 11 | 21.7 | 41.6 | 59.9 | 76.6 | 91.8 | 105.4 | 116.9 | 121.7 |
| Heat to coolant, kW (new) | 2.7 | 5.7 | 12.3 | 26.6 | 42 | 58.4 | 75.8 | 94.2 | 114.3 | 125.2 |
| Hydrogen, kg/h | 0.28 | 0.55 | 1.1 | 2.21 | 3.31 | 4.42 | 5.52 | 6.63 | 7.73 | 8.29 |
| Amps per A/cm² (cell area) | 300 |   |   |   |   |   |   |   |   |   |
| Cells in series | 480 |   |   |   |   |   |   |   |   |   |
| A with aged stacks: the same hydrogen flow makes less power because cell voltage has dropped. Average voltage loss over ten years, by desk: |   |   |   |   |   |   |   |   |   |   |
| Net DC, kW: Events | 5.1078 | 10.6157 | 20.9314 | 40.0628 | 57.5942 | 73.5256 | 87.957 | 100.788 | 111.52 | 115.935 |
| Net DC, kW: Contractor | 5.0835 | 10.5671 | 20.8342 | 39.8684 | 57.3025 | 73.1367 | 87.4709 | 100.205 | 110.839 | 115.206 |
| Net DC, kW: Long-term | 5.0775 | 10.5549 | 20.8098 | 39.8197 | 57.2295 | 73.0393 | 87.3492 | 100.059 | 110.669 | 115.024 |

**Sheet: LoadBins**

| Hours on rent by load, and fuel burned at each load |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Logger hours sorted into 1 kW bins for each desk. Fuel is worked out at the average load of each bin, then weighted by hours. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: shares add to |   | 1 | 1 | 1 |   |   |   |   |   |   |   |   |
| Average load, kW |   | 28.9759 | 18.3129 | 41.9239 |   |   |   |   |   |   |   |   |
| Share running |   | 0.6202 | 1 | 1 |   |   |   |   |   |   |   |   |
| A: share of hours below 12 kW net DC |   | 0 | 0.2297 | 0 |   |   |   |   |   |   |   |   |
| Load bin, kW | Mean load, kW | Events, share of hours | Contractor, share | Long-term, share | Running? | DP-125 diesel, gal/h | B premix, L/h (new) | C fuel, MMBtu/h (new) | A module net DC, kW | A hydrogen kg/h, Events | A hydrogen kg/h, Contractor | A hydrogen kg/h, Long-term |
| Off | 0 | 0.3798 | 0 | 0 | 0 | 0 | 0 | 0.083 | 0 | 0 | 0 | 0 |
| 8 to 9 | 8.5133 | 0 | 0.0747 | 0 | 1 | 1.6949 | 16.2363 | 0.1332 | 10.5145 | 0.545 | 0.5474 | 0.548 |
| 9 to 10 | 9.4964 | 0 | 0.155 | 0 | 1 | 1.7578 | 17.0719 | 0.139 | 11.5439 | 0.5995 | 0.6023 | 0.603 |
| 10 to 11 | 10.4337 | 0 | 0.169 | 0 | 1 | 1.8178 | 17.847 | 0.1441 | 12.5253 | 0.6518 | 0.6549 | 0.6557 |
| 11 to 12 | 11.4295 | 0 | 0.1405 | 0 | 1 | 1.8815 | 18.6436 | 0.1491 | 13.5681 | 0.7074 | 0.7108 | 0.7116 |
| 12 to 13 | 12.4137 | 0 | 0.0816 | 0 | 1 | 1.9445 | 19.431 | 0.1539 | 14.5986 | 0.7624 | 0.766 | 0.7669 |
| 13 to 14 | 13.3681 | 0 | 0.0344 | 0 | 1 | 2.0056 | 20.1945 | 0.1586 | 15.598 | 0.8156 | 0.8195 | 0.8205 |
| 14 to 15 | 14.2874 | 0 | 0.0121 | 0 | 1 | 2.0644 | 20.9299 | 0.1632 | 16.5606 | 0.867 | 0.8711 | 0.8721 |
| 15 to 16 | 15.1857 | 0 | 0.0027 | 0 | 1 | 2.1219 | 21.6486 | 0.1676 | 17.5013 | 0.9171 | 0.9215 | 0.9226 |
| 16 to 17 | 16.2135 | 0 | 0.0066 | 0 | 1 | 2.1877 | 22.4708 | 0.1727 | 18.5775 | 0.9745 | 0.9791 | 0.9803 |
| 17 to 18 | 17.2875 | 0 | 0.001 | 0 | 1 | 2.2564 | 23.33 | 0.178 | 19.7021 | 1.0345 | 1.0394 | 1.0406 |
| 18 to 19 | 18.5412 | 0 | 0.0022 | 0 | 1 | 2.3366 | 24.333 | 0.1841 | 21.0149 | 1.1048 | 1.1105 | 1.112 |
| 19 to 20 | 19.3619 | 0 | 0.0027 | 0 | 1 | 2.3892 | 24.9895 | 0.1882 | 21.8742 | 1.1547 | 1.1607 | 1.1622 |
| 20 to 21 | 20.5607 | 0 | 0.0036 | 0 | 1 | 2.4659 | 25.9486 | 0.1941 | 23.1295 | 1.2275 | 1.2339 | 1.2354 |
| 21 to 22 | 21.4316 | 0 | 0.0052 | 0.0007 | 1 | 2.5216 | 26.6453 | 0.1984 | 24.0415 | 1.2804 | 1.287 | 1.2887 |
| 22 to 23 | 22.4526 | 0 | 0.0052 | 0.0007 | 1 | 2.587 | 27.4621 | 0.2034 | 25.1106 | 1.3425 | 1.3494 | 1.3511 |
| 23 to 24 | 23.4889 | 0.0005 | 0.005 | 0.001 | 1 | 2.6533 | 28.2911 | 0.2085 | 26.1957 | 1.4054 | 1.4127 | 1.4145 |
| 24 to 25 | 24.4386 | 0.0011 | 0.0085 | 0.0019 | 1 | 2.7141 | 29.0509 | 0.2132 | 27.1902 | 1.4631 | 1.4707 | 1.4726 |
| 25 to 26 | 25.4629 | 0.0011 | 0.0096 | 0.0028 | 1 | 2.7778 | 29.9259 | 0.2188 | 28.2627 | 1.5254 | 1.5332 | 1.5352 |
| 26 to 27 | 26.4587 | 0.0027 | 0.012 | 0.0036 | 1 | 2.8375 | 30.842 | 0.2248 | 29.3054 | 1.5859 | 1.594 | 1.5961 |
| 27 to 28 | 27.4687 | 0.0032 | 0.0128 | 0.0053 | 1 | 2.8981 | 31.7712 | 0.2308 | 30.363 | 1.6472 | 1.6557 | 1.6578 |
| 28 to 29 | 28.4936 | 0.0048 | 0.0134 | 0.0077 | 1 | 2.9596 | 32.7141 | 0.237 | 31.4362 | 1.7095 | 1.7183 | 1.7205 |
| 29 to 30 | 29.4412 | 0.0059 | 0.0139 | 0.0097 | 1 | 3.0165 | 33.5859 | 0.2426 | 32.4285 | 1.7671 | 1.7761 | 1.7784 |
| 30 to 31 | 30.4642 | 0.0059 | 0.0176 | 0.0144 | 1 | 3.0779 | 34.5271 | 0.2488 | 33.4997 | 1.8292 | 1.8386 | 1.841 |
| 31 to 32 | 31.4637 | 0.0064 | 0.0171 | 0.0179 | 1 | 3.1378 | 35.4466 | 0.2548 | 34.5463 | 1.8899 | 1.8996 | 1.9021 |
| 32 to 33 | 32.4658 | 0.0085 | 0.0175 | 0.0215 | 1 | 3.1979 | 36.3685 | 0.2608 | 35.5956 | 1.9508 | 1.9608 | 1.9634 |
| 33 to 34 | 33.4667 | 0.0128 | 0.0203 | 0.0281 | 1 | 3.258 | 37.2894 | 0.2668 | 36.6437 | 2.0116 | 2.0219 | 2.0246 |
| 34 to 35 | 34.4554 | 0.0139 | 0.0187 | 0.0352 | 1 | 3.3173 | 38.199 | 0.2727 | 37.679 | 2.0717 | 2.0823 | 2.085 |
| 35 to 36 | 35.4589 | 0.0128 | 0.015 | 0.0381 | 1 | 3.3775 | 39.1222 | 0.2788 | 38.7297 | 2.1327 | 2.1436 | 2.1464 |
| 36 to 37 | 36.4665 | 0.015 | 0.0145 | 0.046 | 1 | 3.438 | 40.0492 | 0.2848 | 39.7848 | 2.1939 | 2.2051 | 2.208 |
| 37 to 38 | 37.4496 | 0.0134 | 0.0143 | 0.0492 | 1 | 3.497 | 40.9536 | 0.2907 | 40.8142 | 2.2572 | 2.2697 | 2.2728 |
| 38 to 39 | 38.4488 | 0.016 | 0.013 | 0.0523 | 1 | 3.5569 | 41.8729 | 0.2967 | 41.8605 | 2.3228 | 2.3357 | 2.3389 |
| 39 to 40 | 39.4383 | 0.0182 | 0.0116 | 0.0541 | 1 | 3.6163 | 42.7832 | 0.3026 | 42.8966 | 2.3878 | 2.4011 | 2.4044 |
| 40 to 41 | 40.4508 | 0.0251 | 0.0114 | 0.0576 | 1 | 3.677 | 43.7147 | 0.3087 | 43.9569 | 2.4543 | 2.468 | 2.4714 |
| 41 to 42 | 41.4582 | 0.0192 | 0.0096 | 0.0565 | 1 | 3.7375 | 44.6415 | 0.3147 | 45.0117 | 2.5205 | 2.5345 | 2.538 |
| 42 to 43 | 42.4521 | 0.0315 | 0.0087 | 0.0561 | 1 | 3.7971 | 45.5559 | 0.3207 | 46.0525 | 2.5858 | 2.6002 | 2.6038 |
| 43 to 44 | 43.4606 | 0.0256 | 0.0073 | 0.0583 | 1 | 3.8576 | 46.4838 | 0.3268 | 47.1085 | 2.6521 | 2.6668 | 2.6705 |
| 44 to 45 | 44.4411 | 0.0203 | 0.0052 | 0.054 | 1 | 3.9165 | 47.3858 | 0.3326 | 48.1352 | 2.7165 | 2.7316 | 2.7354 |
| 45 to 46 | 45.4491 | 0.0299 | 0.0055 | 0.051 | 1 | 3.9769 | 48.3132 | 0.3387 | 49.1907 | 2.7827 | 2.7982 | 2.8021 |
| 46 to 47 | 46.4406 | 0.0219 | 0.0042 | 0.0476 | 1 | 4.0364 | 49.2254 | 0.3446 | 50.2289 | 2.8479 | 2.8637 | 2.8677 |
| 47 to 48 | 47.4429 | 0.0262 | 0.0028 | 0.0429 | 1 | 4.0966 | 50.1475 | 0.3507 | 51.2784 | 2.9137 | 2.9299 | 2.934 |
| 48 to 49 | 48.4369 | 0.0251 | 0.002 | 0.0383 | 1 | 4.1562 | 51.0619 | 0.3566 | 52.3193 | 2.979 | 2.9956 | 2.9998 |
| 49 to 50 | 49.4408 | 0.0155 | 0.0033 | 0.0319 | 1 | 4.2164 | 51.9855 | 0.3626 | 53.3705 | 3.045 | 3.0619 | 3.0662 |
| 50 to 51 | 50.4433 | 0.024 | 0.0013 | 0.0257 | 1 | 4.2784 | 52.9522 | 0.369 | 54.4202 | 3.1109 | 3.1281 | 3.1325 |
| 51 to 52 | 51.4267 | 0.0203 | 0.002 | 0.022 | 1 | 4.3413 | 53.9552 | 0.3756 | 55.4499 | 3.1755 | 3.1931 | 3.1976 |
| 52 to 53 | 52.429 | 0.023 | 0.001 | 0.0174 | 1 | 4.4055 | 54.9776 | 0.3823 | 56.4995 | 3.2413 | 3.2593 | 3.2639 |
| 53 to 54 | 53.4241 | 0.0198 | 0.0011 | 0.0145 | 1 | 4.4691 | 55.9926 | 0.389 | 57.5415 | 3.3067 | 3.3267 | 3.3319 |
| 54 to 55 | 54.4279 | 0.0235 | 0.0004 | 0.0107 | 1 | 4.5334 | 57.0165 | 0.3958 | 58.5926 | 3.3796 | 3.4004 | 3.4057 |
| 55 to 56 | 55.4333 | 0.0235 | 0.0009 | 0.0079 | 1 | 4.5977 | 58.042 | 0.4025 | 59.6453 | 3.4529 | 3.4742 | 3.4796 |
| 56 to 57 | 56.4465 | 0.0219 | 0.0009 | 0.0059 | 1 | 4.6626 | 59.0754 | 0.4093 | 60.7063 | 3.5268 | 3.5486 | 3.5541 |
| 57 to 58 | 57.4613 | 0.0144 | 0.0003 | 0.0038 | 1 | 4.7275 | 60.1105 | 0.4161 | 61.7689 | 3.6009 | 3.6231 | 3.6287 |
| 58 to 59 | 58.4681 | 0.0139 | 0.0003 | 0.0028 | 1 | 4.792 | 61.1375 | 0.4229 | 62.8231 | 3.6743 | 3.697 | 3.7027 |
| 59 to 60 | 59.442 | 0.0166 | 0.0001 | 0.0016 | 1 | 4.8543 | 62.1308 | 0.4295 | 63.8429 | 3.7454 | 3.7685 | 3.7743 |

… (10 more rows in the original file)

**Sheet: FuelCarbon**

| Greenhouse gas of each fuel, well to trailer |   |   |   |   |
|---|---|---|---|---|
| What we count, and what the supplier says. kg CO2e per unit of fuel delivered. |   |   |   |   |
| Hydrogen, kg CO2e per kg | H-1 by-product | H-2 electrolytic | H-3 liquid | Reason |
| Natural gas that replaces it in the No. 3 boiler | 8.3093 | 0 | 0 | H-1 is burned for steam today. Sell it to us and Trenton burns natural gas instead, by its own letter. Matched on LHV, as boiler flue loss is similar. |
| Making it: reforming at plant gate | 0 | 0 | 10.6 | H-3 is made from natural gas. |
| Making it: grid electricity (electrolysis, compression) | 1.5742 | 27.78 | 0 | H-2 draws Detroit grid power round the clock. Texas and Oklahoma certificates do not change the power plants that serve Fort Street. |
| Liquefaction | 0 | 0 | 5.7875 | Supplier gives no figure; planning value used. Michigan factor used although the liquefier is in Ontario (see below). |
| Haulage | 0.35 | 0.35 | 0.75 | H-2 is under five miles; the under-30-mile factor is slightly high for it. |
| Built-up total | 10.2335 | 28.13 | 17.1375 |   |
| Used in the evaluation | 10.2335 | 28.13 | 17.1375 |   |
| Supplier says | 0 | 0 | not declared |   |
| Total on annual-average grid | 10.2335 | 28.13 | 17.1375 |   |
| Total on non-baseload grid | 11.0801 | 43.07 | 20.25 |   |
| Highest figure at which Concept A meets the 35% gate, program fleet | 12.8217 |   |   |   |
| Grid factor at the H-3 liquefier that would just meet it, kg CO2e/kWh |   |   | 0.1177 | Ontario power is cleaner than Michigan power, and our factor sheet has no Ontario figure. If Great Lakes can document a figure below this, H-3 would meet G5. It would still fail power and cost. |
| Other fuels, kg CO2e per gal | Diesel | M-1 neat | M-2 neat | P-1 propane |
| Built-up total | 12.5 | 5.57 | 1.35 | 7.05 |
| Used in the evaluation | 12.5 | 5.57 | 1.35 | 7.05 |

**Sheet: Power**

| What each concept really puts out at the receptacle |   |   |   |   |   |
|---|---|---|---|---|---|
| Net kW at 480 V, continuous. The gate asks for 100 kW at any ambient to 43 °C at any point in stack life. |   |   |   |   |   |
| Concept A: radiator capacity |   |   |   |   |   |
| Heat rejected per °C between coolant and air, kW/°C | 2.9231 |   |   |   |   |
| Capacity at the hottest ambient, kW | 108.154 | Coolant is held to 80 °C by the module, so on a hot day there is less room to shed heat. |   |   |   |
| A: voltage lost per cell, mV | 0 | 16 | 32 | 48 | 64 |
| Share of stack life used | 0 | 0.25 | 0.5 | 0.75 | 1 |
| 43 | 101.501 | 96.9732 | 92.6442 | 88.5008 | 84.5315 |
| 35 | 109.443 | 106.142 | 102.633 | 98.1775 | 93.8958 |
| 25 | 109.443 | 106.142 | 102.842 | 99.5416 | 96.2411 |
| -20 | 109.443 | 106.142 | 102.842 | 99.5416 | 96.2411 |
| Current is also capped at 450 A for life, so an aged A cannot reach 100 kW even on a cold day. A bigger radiator alone does not cure it. |   |   |   |   |   |
| A: voltage loss at which full current no longer gives 100 kW, any ambient, mV | 45.7776 | With any radiator, stacks would have to be changed at about this point. |   |   |   |
| Concepts B and C: net AC, kW | New | Half life | End of life | Loss at which it drops to 100 kW |   |
| B: gross falls, balance of plant does not | 105.432 | 99.5396 | 93.6473 | 0.0461 |   |
| C: same arithmetic | 117.942 | 110.322 | 102.701 | 0.1413 |   |
| Both vendors state no heat derate to 45 °C, and both fix maximum stack current for life. |   |   |   |   |   |
| When each falls below 100 kW at 43 °C | A | B | C |   |   |
| Loss allowed (A and B mV per cell, C share) | 5.3037 | 27.6562 | 0.1413 |   |   |
| End-of-life loss | 64 | 60 | 0.12 |   |   |
| Months on Long-term rent to reach it | 3.442 | 8.9615 | never, stack is exchanged first |   |   |
| 24 hours at 40 kW on fuel carried (G3) | New | End of life | On board | Unit |   |
| A: hydrogen | 55.7591 | 61.9773 | 64 | kg |   |
| B: premix | 1039.2 | 1154.67 | 1250 | L |   |
| C: propane | 80.2623 | 91.2072 | 96 | gal |   |
| C: the 11-hour warm-up burns another 26 gal first, so plan a top-up or a set tank on delivery day. |   |   |   |   |   |
| Working: Concept A heat to coolant and net DC with aged stacks (lost voltage becomes heat) |   |   |   |   |   |
| A/cm² | Heat, new | 16 mV | 32 mV | 48 mV | End of life |
| 0.05 | 2.7 | 2.8152 | 2.9304 | 3.0456 | 3.1608 |
| 0.1 | 5.7 | 5.9304 | 6.1608 | 6.3912 | 6.6216 |
| 0.2 | 12.3 | 12.7608 | 13.2216 | 13.6824 | 14.1432 |
| 0.4 | 26.6 | 27.5216 | 28.4432 | 29.3648 | 30.2864 |
| 0.6 | 42 | 43.3824 | 44.7648 | 46.1472 | 47.5296 |
| 0.8 | 58.4 | 60.2432 | 62.0864 | 63.9296 | 65.7728 |
| 1 | 75.8 | 78.104 | 80.408 | 82.712 | 85.016 |
| 1.2 | 94.2 | 96.9648 | 99.7296 | 102.494 | 105.259 |
| 1.4 | 114.3 | 117.526 | 120.751 | 123.977 | 127.202 |
| 1.5 | 125.2 | 128.656 | 132.112 | 135.568 | 139.024 |
| A/cm² | Net DC, new | 16 mV | 32 mV | 48 mV | End of life |
| 0.05 | 5.3 | 5.1848 | 5.0696 | 4.9544 | 4.8392 |
| 0.1 | 11 | 10.7696 | 10.5392 | 10.3088 | 10.0784 |
| 0.2 | 21.7 | 21.2392 | 20.7784 | 20.3176 | 19.8568 |
| 0.4 | 41.6 | 40.6784 | 39.7568 | 38.8352 | 37.9136 |
| 0.6 | 59.9 | 58.5176 | 57.1352 | 55.7528 | 54.3704 |
| 0.8 | 76.6 | 74.7568 | 72.9136 | 71.0704 | 69.2272 |
| 1 | 91.8 | 89.496 | 87.192 | 84.888 | 82.584 |
| 1.2 | 105.4 | 102.635 | 99.8704 | 97.1056 | 94.3408 |
| 1.4 | 116.9 | 113.674 | 110.449 | 107.223 | 103.998 |
| 1.5 | 121.7 | 118.244 | 114.788 | 111.332 | 107.876 |
| Hydrogen, kg/h |   |   |   |   |   |
| 0.05 | 0.28 |   |   |   |   |
| 0.1 | 0.55 |   |   |   |   |
| 0.2 | 1.1 |   |   |   |   |
| 0.4 | 2.21 |   |   |   |   |
| 0.6 | 3.31 |   |   |   |   |
| 0.8 | 4.42 |   |   |   |   |
| 1 | 5.52 |   |   |   |   |
| 1.2 | 6.63 |   |   |   |   |
| 1.4 | 7.73 |   |   |   |   |
| 1.5 | 8.29 |   |   |   |   |

**Sheet: Cost\_GHG**

| Cost and greenhouse gas, per unit per year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Left: each desk and the program fleet, at the price for the full program quantity. Right: what a desk-only build would cost, at that desk's own smaller quantity. |   |   |   |   |   |   |   |   |
| DP-125 diesel | Events | Contractor | Long-term | Program fleet | Events only | Contractor only | Long-term only | Notes |
| kWh delivered | 112173 | 107014 | 297720 | 185980 | 112173 | 107014 | 297720 | From Duty |
| Run hours | 2400.92 | 5843.68 | 7101.43 | 5554.35 | 2400.92 | 5843.68 | 7101.43 |   |
| Exchange interval, years | 6.2476 | 2.5669 | 2.1123 |   | 6.2476 | 2.5669 | 2.1123 |   |
| Exchange interval, hours | 15000 | 15000 | 15000 |   | 15000 | 15000 | 15000 |   |
| Exchanges in the service life | 1 | 3 | 4 |   | 1 | 3 | 4 | None is bought at year ten |
| Present value of one exchange series | 0.6183 | 2.0472 | 2.7084 |   | 0.6183 | 2.0472 | 2.7084 | Each exchange discounted to the year it happens |
| Diesel, gal/yr | 9753.03 | 13498.5 | 26750.3 | 18029.4 | 9753.03 | 13498.5 | 26750.3 |   |
| Unit, \$/yr | 13710.7 | 13710.7 | 13710.7 | 13710.7 | 13710.7 | 13710.7 | 13710.7 | Power unit plus trailer, annualized |
| Exchanges, \$/yr | 2533.88 | 8390.12 | 11099.7 | 8130.45 | 2533.88 | 8390.12 | 11099.7 |   |
| Service, \$/yr | 4665.79 | 11356.2 | 13800.4 | 10794 | 4665.79 | 11356.2 | 13800.4 |   |
| Fuel, \$/yr | 40904.2 | 56612.6 | 112191 | 75615.4 | 40904.2 | 56612.6 | 112191 |   |
| Total, \$/yr | 61814.6 | 90069.6 | 150802 | 108251 | 61814.6 | 90069.6 | 150802 |   |
| Levelized cost, \$/kWh | 0.5511 | 0.8417 | 0.5065 | 0.5821 | 0.5511 | 0.8417 | 0.5065 |   |
| Greenhouse gas, kg CO2e/yr | 121913 | 168731 | 334379 | 225368 | 121913 | 168731 | 334379 |   |
| Greenhouse gas, kg CO2e/kWh | 1.0868 | 1.5767 | 1.1231 | 1.2118 | 1.0868 | 1.5767 | 1.1231 |   |
| Concept A, hydrogen PEM | Events | Contractor | Long-term | Program fleet | Events only | Contractor only | Long-term only | Notes |
| kWh delivered | 112173 | 107014 | 297720 | 185980 | 112173 | 107014 | 297720 | From Duty |
| Run hours | 2400.92 | 5843.68 | 7101.43 | 5554.35 | 2400.92 | 5843.68 | 7101.43 |   |
| Wear per year | 8.5006 | 23.4717 | 18.4906 |   | 8.5006 | 23.4717 | 18.4906 | Vendor loss rates applied to our hours, starts and moves |
| Exchange interval, years | 7.5289 | 2.7267 | 3.4612 |   | 7.5289 | 2.7267 | 3.4612 |   |
| Exchange interval, hours | 18076.2 | 15933.9 | 24579.6 |   | 18076.2 | 15933.9 | 24579.6 |   |
| Exchanges in the service life | 1 | 3 | 2 |   | 1 | 3 | 2 | None is bought at year ten |
| Present value of one exchange series | 0.5602 | 2.0008 | 1.3531 |   | 0.5602 | 2.0008 | 1.3531 | Each exchange discounted to the year it happens |
| Average loss carried over the service life | 26.6878 | 30.0633 | 30.9084 |   | 26.6878 | 30.0633 | 30.9084 | Sets the extra fuel an aged stack burns |
| Hydrogen, kg/yr | 6908.6 | 6577.38 | 18276.5 | 11425.1 | 6908.6 | 6577.38 | 18276.5 |   |
| Unit, \$/yr | 55008.4 | 55008.4 | 55008.4 | 55008.4 | 62028.2 | 59790.2 | 59160.1 | Power unit plus trailer, annualized |
| Exchanges, \$/yr | 3423.05 | 12225.2 | 8267.93 | 8560.58 | 3423.05 | 12225.2 | 8267.93 |   |
| Service, \$/yr | 9500 | 9500 | 9500 | 9500 | 9500 | 9500 | 9500 |   |
| Fuel, \$/yr | 80139.7 | 76297.6 | 212007 | 132531 | 80139.7 | 76297.6 | 212007 |   |
| Total, \$/yr | 148071 | 153031 | 284784 | 205600 | 155091 | 157813 | 288935 |   |
| Levelized cost, \$/kWh | 1.32 | 1.43 | 0.9565 | 1.1055 | 1.3826 | 1.4747 | 0.9705 |   |
| Greenhouse gas, kg CO2e/yr | 118396 | 112720 | 313214 | 195797 | 118396 | 112720 | 313214 |   |
| Greenhouse gas, kg CO2e/kWh | 1.0555 | 1.0533 | 1.052 | 1.0528 | 1.0555 | 1.0533 | 1.052 |   |
| Cost, times DP-125 | 2.3954 | 1.699 | 1.8885 | 1.8993 | 2.509 | 1.7521 | 1.916 | Gate limit 1.35 |
| Greenhouse gas against DP-125 | -0.0288 | -0.332 | -0.0633 | -0.1312 | -0.0288 | -0.332 | -0.0633 | Gate needs -35% or lower |
| Concept B, methanol | Events | Contractor | Long-term | Program fleet | Events only | Contractor only | Long-term only | Notes |
| kWh delivered | 112173 | 107014 | 297720 | 185980 | 112173 | 107014 | 297720 | From Duty |
| Run hours | 2400.92 | 5843.68 | 7101.43 | 5554.35 | 2400.92 | 5843.68 | 7101.43 |   |
| Wear per year | 21.3564 | 30.7428 | 37.0332 |   | 21.3564 | 30.7428 | 37.0332 | Vendor loss rates applied to our hours, starts and moves |
| Exchange interval, years | 2.8095 | 1.9517 | 1.6202 |   | 2.8095 | 1.9517 | 1.6202 |   |
| Exchange interval, hours | 6745.29 | 11405 | 11505.5 |   | 6745.29 | 11405 | 11505.5 |   |
| Exchanges in the service life | 3 | 5 | 6 |   | 3 | 5 | 6 | None is bought at year ten |
| Present value of one exchange series | 1.9772 | 3.2585 | 3.9666 |   | 1.9772 | 3.2585 | 3.9666 | Each exchange discounted to the year it happens |
| Average loss carried over the service life | 27.9226 | 29.3649 | 29.3072 |   | 27.9226 | 29.3649 | 29.3072 | Sets the extra fuel an aged stack burns |
| Neat methanol, gal/yr | 20225.4 | 23889.1 | 53391.3 | 35065.4 | 20225.4 | 23889.1 | 53391.3 |   |
| Unit, \$/yr | 53919.1 | 53919.1 | 53919.1 | 53919.1 | 63781.4 | 60623.6 | 59737.3 | Power unit plus trailer, annualized |
| Exchanges, \$/yr | 15322.6 | 25252.2 | 30739.3 | 25176 | 15322.6 | 25252.2 | 30739.3 |   |
| Service, \$/yr | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 |   |
| Fuel, \$/yr | 52181.4 | 61633.8 | 137750 | 90468.8 | 52181.4 | 61633.8 | 137750 |   |
| Total, \$/yr | 135923 | 155305 | 236908 | 184064 | 145785 | 162009 | 242726 |   |
| Levelized cost, \$/kWh | 1.2117 | 1.4513 | 0.7957 | 0.9897 | 1.2996 | 1.5139 | 0.8153 |   |
| Greenhouse gas, kg CO2e/yr | 112655 | 133062 | 297390 | 195314 | 112655 | 133062 | 297390 |   |
| Greenhouse gas, kg CO2e/kWh | 1.0043 | 1.2434 | 0.9989 | 1.0502 | 1.0043 | 1.2434 | 0.9989 |   |
| Cost, times DP-125 | 2.1989 | 1.7243 | 1.571 | 1.7004 | 2.3584 | 1.7987 | 1.6096 | Gate limit 1.35 |
| Greenhouse gas against DP-125 | -0.0759 | -0.2114 | -0.1106 | -0.1334 | -0.0759 | -0.2114 | -0.1106 | Gate needs -35% or lower |
| Concept C, propane solid oxide | Events | Contractor | Long-term | Program fleet | Events only | Contractor only | Long-term only | Notes |
| kWh delivered | 112173 | 107014 | 297720 | 185980 | 112173 | 107014 | 297720 | From Duty |

… (23 more rows in the original file)

**Sheet: Offers**

| Six fuel offers against the work |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each offer tested on the whole program and on each desk alone, at the trailer count in service at the end of 2030. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Program fleet |   |   | Events only |   |   | Contractor only |   |   | Long-term only |   |   |
| Offer | Cost, times DP-125 | GHG against DP-125 | Offer covers | Cost, times DP-125 | GHG against DP-125 | Offer covers | Cost, times DP-125 | GHG against DP-125 | Offer covers | Cost, times DP-125 | GHG against DP-125 | Offer covers |
| Trailers in service, end of 2030 |   |   | 180 |   |   | 41.9417 |   |   | 64.6602 |   |   | 73.3981 |
| H-1 by-product hydrogen (Concept A) | 1.5616 | -0.4812 | 0.1242 | 2.1513 | -0.4201 | 0.8818 | 1.5184 | -0.6011 | 0.6008 | 1.5282 | -0.4407 | 0.1905 |
| H-2 electrolytic hydrogen (Concept A) | 2.0365 | 0.4261 | 0.5325 | 2.6543 | 0.5941 | 3.779 | 1.8471 | 0.0965 | 2.5747 | 2.0735 | 0.5375 | 0.8163 |
| H-3 liquid hydrogen (Concept A) | 1.8993 | -0.1312 | 1.7748 | 2.509 | -0.0288 | 12.5967 | 1.7521 | -0.332 | 8.5823 | 1.916 | -0.0633 | 2.7209 |
| M-1 natural-gas methanol (Concept B) | 1.7004 | -0.1334 | no limit | 2.3584 | -0.0759 | no limit | 1.7987 | -0.2114 | no limit | 1.6096 | -0.1106 | no limit |
| M-2 biogenic methanol (Concept B) | 2.7272 | -0.79 | 0.0602 | 3.3956 | -0.776 | 0.448 | 2.6395 | -0.8089 | 0.246 | 2.7319 | -0.7844 | 0.097 |
| P-1 propane (Concept C) | 1.6118 | -0.4332 | no limit | 3.4641 | -0.3003 | no limit | 1.835 | -0.463 | no limit | 1.269 | -0.4475 | no limit |
| Green meets the gate (or the offer covers the need). Red does not. At the original inputs, only P-1 on the Long-term desk is green three times. |   |   |   |   |   |   |   |   |   |   |   |   |
| Hydrogen for the whole program, end of 2030 | Value | Unit |   |   |   |   |   |   |   |   |   |   |
| Demand, 180 trailers | 2,056,512.80 | kg/yr |   |   |   |   |   |   |   |   |   |   |
| Demand per day, average | 5634.28 | kg/day |   |   |   |   |   |   |   |   |   |   |
| H-1 and H-2 together cover | 0.6567 |   |   |   |   |   |   |   |   |   |   |   |
| H-1 first, H-3 for the rest: kg CO2e/kg | 16.2798 |   |   |   |   |   |   |   |   |   |   |   |
| greenhouse gas against DP-125 | -0.1747 |   |   |   |   |   |   |   |   |   |   |   |
| Methanol: share that must be M-2 to meet G5 | Value | Unit |   |   |   |   |   |   |   |   |   |   |
| Share of M-2 needed | 0.33 |   |   |   |   |   |   |   |   |   |   |   |
| Share available to 180 trailers | 0.0602 |   |   |   |   |   |   |   |   |   |   |   |
| Price at which a fuel would meet the cost gate | Program fleet | Own best desk | Offered |   |   |   |   |   |   |   |   |   |
| A: hydrogen, \$/kg | 6.3955 | 6.9299 | 8.4 | Lowest of three offers. Best desk is Long-term. |   |   |   |   |   |   |   |   |
| B: neat methanol, \$/gal | 1.0984 | 1.4469 | 2.18 | Before blending charge. Best desk is Long-term. |   |   |   |   |   |   |   |   |
| C: propane, \$/gal | 0.8561 | 2.886 | 2.42 | Best desk is Long-term. This is the ceiling to write into P-1. |   |   |   |   |   |   |   |   |
| P-1 volumes if C goes to Long-term only | Value | Unit |   |   |   |   |   |   |   |   |   |   |
| Propane per trailer | 26202.6 | gal/yr |   |   |   |   |   |   |   |   |   |   |
| Per day on rent | 88.5545 | gal/day | Above 60 gal/day, so the co-op sets a site tank free. |   |   |   |   |   |   |   |   |   |
| First year of trailers, on a full year of rent | 641074 | gal/yr |   |   |   |   |   |   |   |   |   |   |
| All Long-term trailers in service at end of 2030 | 1,923,223.20 | gal/yr |   |   |   |   |   |   |   |   |   |   |
| Events niche: hydrogen trailers on H-1 only | Value | Unit |   |   |   |   |   |   |   |   |   |   |
| Premium over the cost gate | 0.4416 | \$/kWh | What festivals would have to pay on top before A meets the cost gate. It would still miss the power gate. |   |   |   |   |   |   |   |   |   |
| per trailer | 49533.8 | \$/yr |   |   |   |   |   |   |   |   |   |   |

**Sheet: Gates**

| Gate check |   |   |   |   |   |
|---|---|---|---|---|---|
| The PRD judges gates on the program fleet (all three desks). The last column is the recommended limit on use: Long-term desk only. |   |   |   |   |   |
| Gate | A hydrogen, program fleet | B methanol, program fleet | C propane, program fleet | C propane, Long-term only | Basis |
| G1 Power: 100 kW at 43 °C, any age | 84.5315 | 93.6473 | 102.701 | 102.701 | Concept A when new: see Power. Lowest figure governs. |
|   | MISSES | MISSES | meets | meets |   |
| G2 Ready time: 60 min | 3 | 50 | 680 | 680 | C: 11 h vendor warm-up plus 20 min set-up. Long-term desk books 1 to 3 weeks ahead. |
|   | meets | meets | MISSES | MISSES |   |
| G3 Runtime: 24 h at 40 kW | 24.7832 | 25.9815 | 25.2612 | 25.2612 | C is close, and warm-up fuel comes on top. |
|   | meets | meets | meets | meets |   |
| G4 Weight: 21,000 lb | 17900 | 15600 | 20300 | 20300 | BOM rev 4 shipping weights, fueled |
|   | meets | meets | meets | meets |   |
| G5 Greenhouse gas: 35% cut | -0.1312 | -0.1334 | -0.4332 | -0.4475 | On the fuel that can supply the fleet (H-3, M-1, P-1) |
|   | MISSES | MISSES | meets | meets |   |
| G6 Cost: 1.35 times DP-125 | 1.8993 | 1.7004 | 1.6118 | 1.269 | Same work, same desk mix |
|   | MISSES | MISSES | MISSES | meets |   |
| G7 Noise: 65 dBA at 7 m | 63 | 62 | 58 | 58 | BOM rev 4 |
|   | meets | meets | meets | meets |   |
| Gates missed | 3 | 3 | 2 | 1 |   |
| Recommended deviation |   |   |   |   |   |
| G2 is waived for C, and G6 is met only if C is kept to the Long-term desk. Both follow from the same limit on use, so one signed deviation should name both. |   |   |   |   |   |
| Does the recommendation still hold with the inputs now set? |   |   |   | Yes: only G2 is missed |   |

**Sheet: Sensitivity**

| Concept C on the Long-term desk: what moves the answer |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every row is live. Columns B to I are the settings for that case; they follow Inputs unless the case changes them. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | CP-4 price, \$ | Propane, \$/gal | Diesel, \$/gal | Wear, times vendor rate | Trips and service cycles/yr | Fuel burn, times quote | Stack exchange, \$ | Even wear? (1 = yes) | Stack life, years | Exchanges | Propane, gal/yr | Cost, times DP-125 | GHG against DP-125 |
| Base case | 505504 | 2.42 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.269 | -0.4475 |
| CP-4 at the 50-a-year price | 448000 | 2.42 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.2122 | -0.4475 |
| CP-4 at the 10-a-year price | 588000 | 2.42 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.3505 | -0.4475 |
| Propane at \$2.10 (low end of co-op range) | 505504 | 2.1 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.2134 | -0.4475 |
| Propane at \$3.20 (high end of co-op range) | 505504 | 3.2 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.4046 | -0.4475 |
| Diesel at \$3.50 | 505504 | 2.42 | 3.5 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.4062 | -0.4475 |
| Diesel at \$4.60 | 505504 | 2.42 | 4.6 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.1562 | -0.4475 |
| Stacks wear 1.25 times as fast | 505504 | 2.42 | 4.05 | 1.25 | 3 | 1 | 84000 | 0 | 3.1936 | 3 | 26307.9 | 1.3203 | -0.4453 |
| Stacks wear 1.5 times as fast | 505504 | 2.42 | 4.05 | 1.5 | 3 | 1 | 84000 | 0 | 2.6613 | 3 | 26287.1 | 1.3322 | -0.4458 |
| Stacks wear 1.75 times as fast | 505504 | 2.42 | 4.05 | 1.75 | 3 | 1 | 84000 | 0 | 2.2811 | 4 | 26278.7 | 1.3826 | -0.4459 |
| Stacks wear twice as fast | 505504 | 2.42 | 4.05 | 2 | 3 | 1 | 84000 | 0 | 1.996 | 5 | 26365.4 | 1.4339 | -0.4441 |
| Ten trips a year instead of three | 505504 | 2.42 | 4.05 | 1 | 10 | 1 | 84000 | 0 | 2.5231 | 3 | 26535.8 | 1.3399 | -0.4405 |
| Fuel burn 10% worse than quoted | 505504 | 2.42 | 4.05 | 1 | 3 | 1.1 | 84000 | 0 | 3.992 | 2 | 28810.1 | 1.3148 | -0.3926 |
| Stack exchange costs 50% more | 505504 | 2.42 | 4.05 | 1 | 3 | 1 | 126000 | 0 | 3.992 | 2 | 26202.6 | 1.322 | -0.4475 |
| Charge stack wear evenly, not by exchange date | 505504 | 2.42 | 4.05 | 1 | 3 | 1 | 84000 | 1 | 3.992 | 2 | 26202.6 | 1.3026 | -0.4475 |
| Poor pair: 10-a-year price and \$3.20 propane | 588000 | 3.2 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.4861 | -0.4475 |
| Poor pair: 1.5 times wear and \$2.80 propane | 505504 | 2.8 | 4.05 | 1.5 | 3 | 1 | 84000 | 0 | 2.6613 | 3 | 26287.1 | 1.3984 | -0.4458 |
| Good pair: 50-a-year price and \$2.10 propane | 448000 | 2.1 | 4.05 | 1 | 3 | 1 | 84000 | 0 | 3.992 | 2 | 26202.6 | 1.1566 | -0.4475 |
| Break-even, others at base | Limit | Today | Unit |   |   |   |   |   |   |   |   |   |   |
| Highest CP-4 price that meets the cost gate | 587444 | 505504 | \$ |   |   |   |   |   |   |   |   |   |   |
| Highest propane price | 2.886 | 2.42 | \$/gal |   |   |   |   |   |   |   |   |   |   |
| Highest propane price if CP-4 costs the 50-a-year price | 3.2131 | 2.42 | \$/gal |   |   |   |   |   |   |   |   |   |   |
| Lowest diesel price | 3.7119 | 4.05 | \$/gal |   |   |   |   |   |   |   |   |   |   |
| If C replaces Long-term diesels and the other desks stay diesel | Value | Unit |   |   |   |   |   |   |   |   |   |   |   |
| CP-4 trailers a year | 24.466 | units |   |   |   |   |   |   |   |   |   |   |   |
| In service at end of 2030 | 73.3981 | units |   |   |   |   |   |   |   |   |   |   |   |
| Purchase cost per C trailer | 627092 | \$ |   |   |   |   |   |   |   |   |   |   |   |
| Purchase cost per DP-125 | 92000 | \$ |   |   |   |   |   |   |   |   |   |   |   |
| Extra purchase cost a year | 13,091,580.57 | \$/yr |   |   |   |   |   |   |   |   |   |   |   |
| Extra whole-life cost per C trailer | 40569.2 | \$/yr |   |   |   |   |   |   |   |   |   |   |   |
| Extra whole-life cost, all C trailers at end of 2030 | 2,977,701.19 | \$/yr |   |   |   |   |   |   |   |   |   |   |   |
| Greenhouse gas saved per C trailer | 149.651 | tonnes/yr |   |   |   |   |   |   |   |   |   |   |   |
| Saved, all C trailers at end of 2030 | 10984.1 | tonnes/yr |   |   |   |   |   |   |   |   |   |   |   |
| Cost per tonne saved | 271.093 | \$/tonne |   |   |   |   |   |   |   |   |   |   |   |
| Cut across all 180 program trailers, others still diesel | -0.2708 | against all-diesel |   |   |   |   |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Scorecard, Method)

## DP-100Z\_Gate2\_memo.docx

[Open the file](output/DP-100Z_Gate2_memo.docx) · Word document, 117 KB

**MEMO**

**To:** Gate Committee (Jacqueline Hayes, chair)

**From:** Fuel Cell Engineering

**Copy:** Theresa Martinez, Beatriz Lockhart, Charlotte Vargas, Terry Wilson, Tim Webb

**For:** Gate 2, Thursday, March 19, 2026

**Re:** DP-100Z: which concept to build

#### Recommendation

**Build Concept C, the Cuyahoga propane solid oxide trailer, and use it on the Long-term desk only. Take fuel offer P-1. Sign one deviation: waive the 60-minute ready gate (G2), and judge cost (G6) on Long-term work alone.** Keep replacing Events and Contractor trailers with diesel for now.

On Long-term work, Concept C delivers power at \$0.64 per kWh against \$0.51 for diesel. That is 1.27 times, inside the 1.35 limit. It cuts greenhouse gas by 45%. The cost margin is thin and depends on a price Cuyahoga has not yet quoted. If the committee will not sign the deviation, our answer is none of them. A and B each miss three gates and should not be built.

[TABLE]

*Red misses the gate. "All desks" is the fleet the PRD tells us to judge: 60 trailers a year across the three desks, where diesel costs \$0.58 per kWh. A is shown on hydrogen offer H-3, B on methanol offer M-1 and C on propane offer P-1, because these are the offers that can supply the whole fleet.*

#### What each machine really does

**A, hydrogen.** The 120 kW rating is for new stacks at 25 °C, before our inverter. Tim's radiator test shows the trailer cannot shed enough heat on a 43 °C day: it gives 102 kW new and 85 kW worn. On Long-term rent it would drop below 100 kW in about three and a half months. A bigger radiator (about 8 weeks, new frame) fixes the heat but not the wear. Its hydrogen alone (offer H-3) costs \$0.71 per kWh, more than the diesel trailer costs in total.

**Hydrogen is not zero carbon.** Trenton (H-1) burns its hydrogen for steam today and would burn natural gas instead, so each kilogram we buy causes about 10 kg of CO2e. Straits (H-2) runs on Detroit grid power. Its Texas and Oklahoma certificates do not change that, and Concept A on H-2 would emit 43% more than diesel. H-1 could supply only 12% of the fleet and H-2 only 53%.

**B, methanol.** It falls to 94 kW as the stack wears and needs a new stack every 1.6 years on Long-term rent. Ordinary methanol saves 13%. Bio-methanol saves 79%, but the offer covers 6% of the fleet and costs 2.7 times diesel.

**C, propane.** It holds 103 kW at the end of stack life. It must cool for 18 hours before a move and warm for 11 hours after it, and each cycle wears the stack. Stacks last about four years on Long-term rent, where trailers move twice a year, but only 14 months on Events, where they move 35 times.

(picture)

*All six fuel offers, all desks unless marked. Hollow points are offers too small to supply the fleet.*

#### Where we differ from the scorecard

The February 26 scorecard put A first (4.60), then C (2.75) and B (2.50). We put C first, on one desk, and reject A and B. The scorecard was a first pass from vendor figures, with operating cost still to come. Four things changed:

- **Carbon:** it counted CO2 at the trailer. The gate counts from the well, which takes A from 0 to 1,053 g per kWh.

- **Power:** it used A's new-stack DC rating, not what reaches the receptacle.

- **Price:** it used the price for 250 units a year. We plan 60, or about 24 for Long-term alone.

- **Stack life:** it used the headline hours. This one counts against our own pick: C falls from 48,000 to about 28,000 hours.

It was right about readiness. That is why we limit C to one desk.

#### The gate that has to bend, and the terms

**G2, ready time.** The 60-minute rule came from an Events survey. Long-term deliveries are booked one to three weeks ahead, so the trailer can arrive a day early. **G6, cost,** must be named in the same deviation: C misses it across all desks (1.61) and meets it only because we limit where it goes. Terms:

1.  Long-term desk only: about 24 trailers a year, 73 by the end of 2030, not the 180 in the plan.

2.  On site and warming at least a day before the customer's load, with two clear days between rentals. Only 8 of 293 turnarounds last year were tighter.

3.  A standby diesel for any customer who cannot lose power. After a trip the trailer may need 11 hours to reheat. We have not costed this cover.

4.  A written Cuyahoga price for about 24 a year, no higher than \$587,000. They quoted \$588,000 at 10 a year and \$448,000 at 50. We assumed \$505,000 in between. At \$588,000 the cost gate is just missed (1.351). Ask also for longer stack cover: the warranty stops at 10 heat cycles, which we would reach in about two years.

5.  A propane price capped at or below \$2.88 a gallon.

**What this buys.** Each trailer costs about \$627,000 to purchase against \$92,000, or \$13 million more a year for 24. Over its life it costs about \$41,000 a year more than diesel and saves 150 tonnes a year, or \$271 a tonne. With the other desks on diesel, greenhouse gas across all 180 program trailers falls 27%, not the 35% the gate asks of each trailer.

#### Fuel: what Terry can tell the suppliers

**Accept P-1 (Thumb Area Propane, \$2.42 a gallon), subject to this gate.** Ask for a multi-year price with the \$2.88 cap, since the co-op's own range runs to \$3.20. Each trailer needs about 26,000 gallons a year, 89 a day on rent, which earns a free site tank. The total is about 640,000 gallons a year for the first 24 trailers and 1.9 million for 73. **Decline H-1, H-2, H-3, M-1 and M-2.** We should not repeat the zero-carbon claims for H-1 or H-2. Nor can C be sold as "zero-emission". For bids, its figure is 0.62 kg CO2e per kWh against 1.12 for diesel.

#### What would change our mind

| **If this happens**                                                                                                                      | **Then**                                                                                        |
|------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Cuyahoga will not go below \$587,000, or propane cannot be capped, or diesel falls below \$3.71 with propane unchanged                   | None. C no longer meets the cost gate.                                                          |
| Prototype stacks wear more than about 1.5 times as fast as quoted                                                                        | None. Cost passes 1.35.                                                                         |
| Hydrogen at \$6.40 per kg or less, at 12.8 kg CO2e per kg or less, for about 5,600 kg a day, and a Concept A that holds 100 kW when worn | Reopen A for all desks. The cheapest offer today is \$8.40.                                     |
| Festivals commit to paying about \$50,000 more per trailer per year                                                                      | Reopen A for Events on H-1, which could supply about 37 trailers. It still needs the power fix. |

#### What the prototype must prove before we order in quantity

| **Question**                                                     | **Pass mark (our proposal)**                                                                            |
|------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| Does the stack last? The maker has 1,150 hours on one full unit. | No more than 3.0% voltage loss after 3,000 hours hot and six heat cycles. The quote implies 2.25%.      |
| Does it survive the road? No vibration test yet.                 | Cuyahoga's own test passed (planned late 2026), then 500 towed miles with no new leaks or lost voltage. |
| Does it make the power?                                          | 118 kW new, in 43 °C air. That leaves 103 kW when worn.                                                 |
| Does it burn what they say?                                      | Within 5% of the quoted fuel at 25, 40, 50 and 75 kW.                                                   |
| Does it start and stay on?                                       | Warm in 11 hours without site power, and no more than one unplanned shutdown in the trial.              |
| Is it within weight and noise?                                   | Under 21,000 lb on our scale, with only 700 lb to spare, and 65 dBA at 7 m.                             |

**Timing is tight.** A CP-4 ordered after the gate arrives in mid-November 2026, so it goes on rent around January 2027. To build in January 2028 we must order by about May 10, 2027, if the 34-week lead time holds. That leaves four months of trial. If the marks are not met by then, hold the order. Cuyahoga's smallest quoted quantity is 10 a year, so we also need its price for a single unit before we commit the prototype budget.

#### Main assumptions

Loads come from 35 logged contracts, weighted by desk using the full 2025 rental register, because the loggers over-represent Long-term. Long-term rests on seven of them; loads 10% higher or lower do not change the result. Grid power is at the annual average, the kinder choice for hydrogen. H-3's Ontario liquefier is counted at Michigan grid carbon. A documented figure below 0.12 kg per kWh would let A meet the greenhouse gas gate, but not power or cost. The rest are in the workbook, **DP-100Z_concept_evaluation.xlsx**, Method sheet.
