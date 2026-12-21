# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DCS1508\_donor\_data.xlsx

[Open the file](inputs/DCS1508_donor_data.xlsx) · Excel workbook, 9 KB

**Sheet: Donor**

| DCS 1508 donor locomotive |   |   |   |
|---|---|---|---|
| GP15-1, built 1977. Compiled D. Tidwell, Leland shop, 22 Sep 2026 |   |   |   |
| Item | Value | Unit | Source / remark |
| Wheel arrangement | B-B |   | 4 axles powered |
| Engine | 12-645E |   | 1,500 hp for traction at notch 8 |
| Traction motors | 4 x D77 |   | Rewound 2021 to 2023. Stay with the unit |
| Motor voltage at full output, unit at track speed | 560 | VDC | from load test 3 Jun 2024 |
| Motor hipot after rewind | 1500 | VDC | frame 4 position, others 1,800 |
| Gear ratio / wheel | 62:15 / 39.6 in. |   | new wheels 40 in. |
| Dynamic brake | none |   | not applied at build |
| Maximum speed on the subdivision | 25 | mph |   |
| Weight as weighed | 231680 | lb | scale ticket 88213, Leland track scale, 10 Sep 2026. 800 gal fuel aboard, sand full, water and oil full |
| Fuel tank capacity | 2400 | gal | 7.1 lb per gal |
| Equipment deck | 11.60 | m | clear length, see drawing MP-114-03 |
| Air temperature at roof intakes | 4 | °C above ambient | thermocouples on 1508 and 1511, yard speed, hood doors shut, 14 Aug 2026 |

**Sheet: Comes out**

| Weight coming out of 1508 |   |   |
|---|---|---|
| Deck stripped to the sill plate. Cab, trucks, motors, draft gear, air brake rack and sand stay. |   |   |
| Item | Weight, lb | Basis |
| Engine 12-645E, dry | 28300 | ACME lift cell |
| Main alternator and aux generator | 13900 | catalog |
| Cooling group: radiators, fans, piping | 7200 | catalog |
| Cooling water and lube oil | 4650 | 230 gal water, 243 gal oil |
| Fuel tank, empty | 5350 | 1511 tank on the lift cell |
| Fuel oil |   | as aboard |
| Mechanical air compressor | 2380 | catalog |
| Electrical cabinet and cabling | 4100 | estimate |
| Exhaust, air filter group, batteries, misc. | 3250 | estimate |
| Long hood doors and framing not reused | 2720 | estimate |

**Sheet: Motor amps**

| D77 tractive effort by motor current |   |
|---|---|
| 62:15 gearing, 40 in. wheel, per axle. From the 1977 operating curves, read by hand |   |
| Motor current, A | Tractive effort at rail, lbf per axle |
| 400 | 3600 |
| 500 | 5100 |
| 600 | 6700 |
| 700 | 8300 |
| 800 | 9900 |
| 900 | 11500 |
| 1000 | 13100 |
| 1100 | 14700 |
| 1200 | 16300 |
| 1300 | 17900 |

**Sheet: Aux loads**

| Auxiliary loads, repowered 1508 |   |   |   |
|---|---|---|---|
| Taken off the DC bus through the auxiliary inverters. Averages at the bus, hot day. Agreed at the 22 Sep walkdown |   |   |   |
| Load | Average kW | When on | How it runs on the diesel today |
| Controls, radios, PTC, event recorder | 3.2 | always | aux generator |
| Cab HVAC | 6 | always | aux generator |
| Battery conditioning unit | 7.5 | always | not fitted |
| Air compressor, electric | 5.5 | always (average of on and off) | engine shaft |
| Lights, ventilation and hydrogen sensing | 1 | always | aux generator |
| Traction motor blowers | 16 | throttle in notch 1 or above | engine gear train |
| Cooling module fans, HD60 | 3.6 | per running fuel cell module | not fitted |
| Cooling module fans, HD90 | 5.2 | per running fuel cell module | not fitted |

## DCS1508\_recorder\_2026-03-09\_to\_03-15.csv

[Open the file](inputs/DCS1508_recorder_2026-03-09_to_03-15.csv) · CSV table, 976 KB

| DATE | TIME | SPD\_MPH | THR | MA\_KW | IND\_BC | AMB\_F |
|---|---|---|---|---|---|---|
| 03/09/26 | 00:00:00 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:00:20 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:00:40 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:01:00 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:01:20 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:01:40 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:02:00 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:02:20 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:02:40 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:03:00 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:03:20 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:03:40 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:04:00 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:04:20 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:04:40 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:05:00 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:05:20 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:05:40 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:06:00 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:06:20 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:06:40 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:07:00 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:07:20 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:07:40 | 0.0 | 0 | 0 | 34 | 50 |
| 03/09/26 | 00:08:00 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:08:20 | 0.0 | 0 | 0 | 32 | 50 |
| 03/09/26 | 00:08:40 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:09:00 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:09:20 | 0.0 | 0 | 0 | 36 | 50 |
| 03/09/26 | 00:09:40 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:10:00 | 0.0 | 0 | 0 | 34 | 49 |
| 03/09/26 | 00:10:20 | 0.0 | 0 | 0 | 34 | 49 |
| 03/09/26 | 00:10:40 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:11:00 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:11:20 | 0.0 | 0 | 0 | 34 | 49 |
| 03/09/26 | 00:11:40 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:12:00 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:12:20 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:12:40 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:13:00 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:13:20 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:13:40 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:14:00 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:14:20 | 0.0 | 0 | 0 | 34 | 49 |
| 03/09/26 | 00:14:40 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:15:00 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:15:20 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:15:40 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:16:00 | 0.0 | 0 | 0 | 34 | 49 |
| 03/09/26 | 00:16:20 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:16:40 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:17:00 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:17:20 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:17:40 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:18:00 | 0.0 | 0 | 0 | 32 | 49 |
| 03/09/26 | 00:18:20 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:18:40 | 0.0 | 0 | 0 | 34 | 49 |
| 03/09/26 | 00:19:00 | 0.0 | 0 | 0 | 36 | 49 |
| 03/09/26 | 00:19:20 | 0.0 | 0 | 0 | 36 | 49 |

… (30,181 more rows in the original file)

## DCS1508\_recorder\_2026-09-14\_to\_09-20.csv

[Open the file](inputs/DCS1508_recorder_2026-09-14_to_09-20.csv) · CSV table, 980 KB

| DATE | TIME | SPD\_MPH | THR | MA\_KW | IND\_BC | AMB\_F |
|---|---|---|---|---|---|---|
| 09/14/26 | 00:00:00 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:00:20 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:00:40 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:01:00 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:01:20 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:01:40 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:02:00 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:02:20 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:02:40 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:03:00 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:03:20 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:03:40 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:04:00 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:04:20 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:04:40 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:05:00 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:05:20 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:05:40 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:06:00 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:06:20 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:06:40 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:07:00 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:07:20 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:07:40 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:08:00 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:08:20 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:08:40 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:09:00 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:09:20 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:09:40 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:10:00 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:10:20 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:10:40 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:11:00 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:11:20 | 0.0 | 0 | 0 | 36 | 77 |
| 09/14/26 | 00:11:40 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:12:00 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:12:20 | 0.0 | 0 | 0 | 34 | 77 |
| 09/14/26 | 00:12:40 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:13:00 | 0.0 | 0 | 0 | 32 | 77 |
| 09/14/26 | 00:13:20 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:13:40 | 0.0 | 0 | 0 | 34 | 76 |
| 09/14/26 | 00:14:00 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:14:20 | 0.0 | 0 | 0 | 32 | 76 |
| 09/14/26 | 00:14:40 | 0.0 | 0 | 0 | 32 | 76 |
| 09/14/26 | 00:15:00 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:15:20 | 0.0 | 0 | 0 | 34 | 76 |
| 09/14/26 | 00:15:40 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:16:00 | 0.0 | 0 | 0 | 32 | 76 |
| 09/14/26 | 00:16:20 | 0.0 | 0 | 0 | 32 | 76 |
| 09/14/26 | 00:16:40 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:17:00 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:17:20 | 0.0 | 0 | 0 | 34 | 76 |
| 09/14/26 | 00:17:40 | 0.0 | 0 | 0 | 36 | 76 |
| 09/14/26 | 00:18:00 | 0.0 | 0 | 0 | 32 | 76 |
| 09/14/26 | 00:18:20 | 0.0 | 0 | 0 | 32 | 76 |
| 09/14/26 | 00:18:40 | 0.0 | 0 | 0 | 34 | 76 |
| 09/14/26 | 00:19:00 | 0.0 | 0 | 0 | 34 | 76 |
| 09/14/26 | 00:19:20 | 0.0 | 0 | 0 | 34 | 76 |

… (30,181 more rows in the original file)

## Hydrogen\_supply\_terms\_Leland.docx

[Open the file](inputs/Hydrogen_supply_terms_Leland.docx) · Word document, 37 KB

#### Hydrogen supply at Leland: agreed terms

To: Abebe Simmons, Motive Power  
From: Abigail Powell, Fuel and Energy Procurement  
Date: 28 September 2026  
Supplier: Magnolia State Industrial Gases, term sheet MS-2291

Abebe, these are the terms I have agreed in principle. Signature waits on the capital committee.

| **Item**                                        | **Term**                                                                                                     |
|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| Supply                                          | Gaseous hydrogen by tube trailer, parked at the old sand house track, with supplier compressor and dispenser |
| Quality                                         | SAE J2719                                                                                                    |
| Delivered per trailer swap                      | 560 kg to the locomotive                                                                                     |
| Trailer swaps                                   | Two a week, Monday and Thursday, all year. Further swaps \$1,350 each with 72 hours notice                   |
| Fueling attendant                               | Supplied every second day, between 04:00 and 14:00. Further visits \$410 each with 72 hours notice           |
| Dispenser                                       | Fills to 35 MPa in the cylinders. No precooling                                                              |
| Average fill rate                               | 2.0 kg per minute                                                                                            |
| Gas temperature in the cylinders at end of fill | About 55 °C. Measured by the supplier on a rack like the HR-10 in Baton Rouge, July 2026                     |
| Hydrogen price                                  | \$9.40 per kg                                                                                                |
| Engine condition during filling                 | Fuel cells off, battery contactors may stay closed for hotel loads                                           |

The yardmaster will need the sand house track kept clear on fueling days. Fire Marshal visit is booked for 18 November.

Abigail

## Long\_lead\_budgetary\_quotes.xlsx

[Open the file](inputs/Long_lead_budgetary_quotes.xlsx) · Excel workbook, 7 KB

**Sheet: Sheet**

(empty)

**Sheet: Quotes**

| Budgetary quotes, long-lead items, unit 1508 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| S. Cook, Purchasing. Tensas Motive Power quote Q-26-0417 dated 1 Oct 2026, valid 90 days. Each price is for one, freight in. |   |   |   |   |   |   |
| Part no. | Description | Unit price, USD | Deck length, m | Weight each, lb | Lead time, weeks | Remark |
| TMP-HD60 | Fuel cell module 60 kW with roof cooling module | 212000 | 0.65 | 1740 | 30 | cooling module included, one per fuel cell module |
| TMP-HD90 | Fuel cell module 90 kW with roof cooling module | 274000 | 0.85 | 2310 | 32 | cooling module included, one per fuel cell module |
| TMP-BC120 | Boost converter for HD60, one per module | 38000 | 0 | 210 | 24 | mounts inside the HD60 cabinet |
| TMP-BC180 | Boost converter for HD90, one per module | 56000 | 0 | 290 | 24 | mounts inside the HD90 cabinet |
| LFP-240 | LFP string, 161.3 kWh | 88000 |   | 2980 | 26 | cabinet takes 1 or 2 strings, 0.85 m either way |
| LFP-300 | LFP string, 201.6 kWh | 112000 |   | 3700 | 28 | cabinet takes 1 or 2 strings, 1.05 m either way |
| NMC-208 | NMC string, 193.0 kWh | 118000 |   | 2700 | 22 | cabinet takes 1 or 2 strings, 0.85 m either way |
| LTO-320 | LTO string, 66.0 kWh | 96000 |   | 2100 | 36 | cabinet takes 1 to 3 strings, 0.85 m for any number |
| TC-800 | Traction chopper set, 4 axles | 104000 | 0.6 | 1900 | 26 |   |
| TC-1100 | Traction chopper set, 4 axles | 186000 | 0.8 | 2450 | 30 |   |
| TC-1100H | Traction chopper set, 4 axles, high voltage | 268000 | 1.05 | 3350 | 38 |   |
| HR-10 | Hydrogen storage rack, 10 cylinders | 74000 | 0.98 | 3180 | 34 | weight empty |
| AUX-1 | Auxiliary bay: inverters, air compressor, blowers, 24 V | 118000 | 1 | 3900 | 20 | one needed whatever the architecture |
| BKH-1 | Gas-tight bulkhead, vent stack and gas detection | 46000 | 0.3 | 640 | 16 | one needed whatever the architecture |
| (shop) | Cable, piping, mounts, hood framing | 0 | 0 | 6800 | 0 | shop budget, not long-lead. Weight is an allowance |

## MP-114-03\_deck\_drawing.pdf

[Open the file](inputs/MP-114-03_deck_drawing.pdf) · PDF, 28 KB

```
EQUIPMENT ZONE
clear, full hood width
under-deck tank space, see note 3
11.60 m
3.60 m
8.90 m truck centers
15.50 m over end plates
CAB
REAR
SIDE ELEVATION, 1508 AFTER STRIP-OUT
Not to scale. Dimensions govern.
NOTES
1. Cabinets stand across the deck at full hood width, end to end. No side-by-side placing.
2. Doors open sideways. No length allowance needed between cabinets.
3. Under-deck tank space is for ballast only. No hydrogen or battery below the sill.
4. Any order along the deck is acceptable if the bulkhead BKH-1 stands between batteries and hydrogen.
5. Roof above the equipment zone is open for fans and vents. Clearance Plate C.
DEER CREEK RAIL GROUP
Motive Power, Leland, Mississippi
DRAWING
MP-114-03  rev B
TITLE
Equipment deck, unit 1508
DRAWN
D. Tidwell   18 Sep 2026
CHECKED
J. Matthews   21 Sep 2026
```

## MP-114\_Design\_Basis\_RevC.docx

[Open the file](inputs/MP-114_Design_Basis_RevC.docx) · Word document, 38 KB

#### Design Basis MP-114, Unit 1508 Hydrogen Hybrid Repower

Deer Creek Rail Group, Motive Power Department, Leland, Mississippi  
Revision C, 24 September 2026. Prepared by J. Matthews, approved by H. Stone, Vice President Mechanical

##### 1. Purpose

Unit 1508, a GP15-1, will have its diesel engine replaced by hydrogen fuel cells and a battery. It will be the first of up to six. This document sets what the finished unit must do. It does not choose the equipment.

1508 works out of Leland on the Delta Subdivision. It has the two port transfers and the yard job and is the only unit assigned.

##### 2. Requirements

| **No.** | **Requirement**                                                                                                                                                             |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Meet the harvest duty, week after week, with the unit working as it does today. The recorder downloads show the load.                                                       |
| R2      | Meet R1 in any ambient up to 105 °F. Treat 105 °F as steady for 24 hours.                                                                                                   |
| R3      | Meet R1 on any day up to the scheduled replacement of the fuel cell stacks and the battery.                                                                                 |
| R4      | All energy comes from hydrogen. There is no charging from the grid. The Leland yard service is 75 kVA and is committed.                                                     |
| R5      | Full notch 8 output, as recorded, available at any point in the duty.                                                                                                       |
| R6      | With any one fuel cell module or any one battery string out of service, finish the job in progress, up to 8 hours, with at least 75 percent of peak DC bus power available. |
| R7      | Battery life of 8 years. Stacks are changed at the four-year shopping and not before.                                                                                       |
| R8      | Starting tractive effort 60,000 lbf at 25 percent adhesion. Continuous tractive effort 46,000 lbf. D77 motors stay.                                                         |
| R9      | Weight on rail not over 248,000 lb, set by the Deer Creek trestle at MP 4.7.                                                                                                |
| R10     | Equipment goes in the 11.60 m zone on drawing MP-114-03. Bulkhead BKH-1 between batteries and hydrogen. No hydrogen or battery under the deck.                              |
| R11     | 48 hours between fuelings, all year.                                                                                                                                        |
| R12     | Long-lead equipment not over \$2,050,000 at the quoted prices.                                                                                                              |
| R13     | One common DC bus. Battery strings connect directly to it. Fuel cell modules connect through boost converters.                                                              |

##### 3. Season

Harvest duty applies while the harvest bulletin is in force. The quiet duty applies the rest of the year. The Superintendent, Delta Subdivision, confirms the dates.

##### 4. Changes to this document

A requirement is changed only by a deviation signed by the Vice President Mechanical. A deviation request names the requirement, the value proposed, when it applies, what it costs and what else was tried.

##### 5. Revision record

| **Rev** | **Date**    | **Change**                                                    |
|---------|-------------|---------------------------------------------------------------|
| A       | 11 Jun 2026 | First issue                                                   |
| B       | 30 Jul 2026 | R9 reduced from 263,000 lb after bridge inspection. R13 added |
| C       | 24 Sep 2026 | R6 added. R12 raised from \$1,900,000                         |

## RE\_harvest\_pattern\_for\_1508.eml

[Open the file](inputs/RE_harvest_pattern_for_1508.eml) · email, 2 KB

```
From: Keith Dubois <kdubois@deercreekrail.com>
To: Abebe Simmons <asimmons@deercreekrail.com>
Cc: Julie Matthews <jmatthews@deercreekrail.com>, <>
Date: Wed, 30 Sep 2026 06:12:44 -0500
Subject: RE: harvest pattern for 1508

Abebe,

Answers in order.

1. Season. First corn to the last of the beans. This year we went to the
harvest bulletin Monday Aug 3 and it comes off Sunday Oct 25, so 12 weeks. Same
the last three years give or take a few days. Rest of the year looks like the
March week Julie has, Tuesday and Thursday transfers and a yard job.

2. Days. In harvest the elevators load seven days a week and we run both
transfers every one of them. The port doesn't hold cars for us.

3. The week Julie pulled, Sept 14. That was a decent week, tonnage about what we
always see. The 16th we had two inches of rain, elevators shut and both
transfers were annulled, Y-101 did some shoving on the rip track and went home.
Can't remember another one this season.

4. Where it sits. L-311 is normally back in by half past three, and nobody
touches the engine till Y-101 at 7. It also sits from when Y-101 ties up around
2:30 until L-310 goes on duty at 4. Those are the only times you can have it.
Away from Leland there is nowhere to do anything to it.

5. Second unit. I do not have one to give you in harvest. If 1508 dies on L-310
I have 23 loads of beans across the 82 crossing.

On your other question, the crews want the same pull they have now when they get
out on the main and come out of the 10 mph slow. They will not baby it because a
gauge says the battery is low.

Keith Dubois
Superintendent, Delta Subdivision
Deer Creek Rail Group

> -----Original Message-----
> From: Abebe Simmons
> Sent: Tuesday, September 29, 2026 3:40 PM
> To: Keith Dubois
> Cc: Julie Matthews
> Subject: harvest pattern for 1508
>
> Keith, five things so I can size this right. (1) how long is harvest really,
> (2) how many days a week do the transfers run, (3) was Sept 14 to 20 a normal
> week, (4) when is the engine standing at Leland long enough to fuel, and
> (5) is there a spare unit.
>
> Thanks
> Abebe
```

## Recorder\_channel\_notes.txt

[Open the file](inputs/Recorder_channel_notes.txt) · text, 1 KB

```
DCS 1508  EVENT RECORDER DOWNLOADS - CHANNEL NOTES
J. Matthews, Motive Power Reliability        25 Sep 2026

Files
  DCS1508_recorder_2026-09-14_to_09-20.csv    harvest week, Mon-Sun
  DCS1508_recorder_2026-03-09_to_03-15.csv    quiet week, Mon-Sun
  30,240 rows each, one row per 20 s, local time, no gaps.

Channels
  DATE, TIME   start of the 20 s interval
  SPD_MPH      axle generator, averaged over the interval
  THR          throttle handle, 0 = idle, 1-8 = notch. Highest notch seen in the
               interval, so a quick notch-up shows before the kW catches up.
  MA_KW        main alternator volts x amps at the rectifier output, averaged
               over the interval
  IND_BC       independent brake cylinder, psi, end of interval
  AMB_F        ambient, deg F, from the yard office station at Leland

Sensor checks
  Alternator current shunt checked against clamp meter 9 Sep, within 1.2 percent.
  Wheel diameter entered 39.6 in. after the August truing.
  1508 was the only unit on these jobs both weeks. No second unit in consist.

Unit was shut down under AESS most of Sunday 15 March. THR and MA_KW read zero.
1508 was built without dynamic brake, so there is no DB channel.

Job symbols, for matching the pulls to the clock
  L-311   Leland to Greenville port and return, on duty 00:01
  Y-101   Leland yard, on duty 07:00
  L-310   Leland to Greenville port and return, on duty 16:00
```

## Tensas\_Concept\_Proposal\_CP-26-031.pdf

[Open the file](inputs/Tensas_Concept_Proposal_CP-26-031.pdf) · PDF, 30 KB

```
--- page 1 of 2 ---
CP-26-031
Page 1
Concept Proposal: Hydrogen Hybrid Repower of DCS 1508
Tensas Motive Power Systems, Monroe, Louisiana. Prepared for Deer Creek Rail Group by Guadalupe Friedman,
Applications Engineering. Reference CP-26-031, 1 October 2026.
1. Summary
We propose a hybrid in which fuel cells carry the average load and the battery carries the peaks. Two HD60 modules
and four NMC-208 strings replace the 12-645E and its alternator. Six storage racks give more than the two-day fueling
interval Deer Creek asked for. All major equipment fits the 11.60 m deck.
2. Basis of sizing
Step
Figure
Basis
Average traction load
57.4 kW
Deer Creek recorder file, 14 to 20 September 2026
Less braking energy recovered, 15 percent
48.8 kW
typical of switching hybrids
Installed fuel cell power
120 kW
2 x HD60, 2.5 times the average
Highest recorded alternator output
1,096 kW
recorder file
Less fuel cell power
976 kW
carried by the battery
Battery discharge capability
1,390 kW
4 x NMC-208 at 50 percent state of charge and above
Battery energy, usable
618 kWh
772 kWh x 80 percent
Hydrogen use per day
70 kg
48.8 kW x 24 h at 50 percent
Hydrogen carried
295 kg
6 x HR-10
Time between fuelings
4 days
295 / 70
3. Equipment list and price
Part no.
Quantity
Deck length, m
Price, USD
TMP-HD60
2
1.30
424,000
TMP-BC120
2
in cabinet
76,000
NMC-208
4
1.70
472,000
TC-800
1
0.60
104,000
HR-10
6
5.88
444,000
AUX-1
1
1.00
118,000
BKH-1
1
0.30
46,000
Total
10.78
1,684,000

--- page 2 of 2 ---
CP-26-031
Page 2
4. Why this arrangement
NMC gives the most energy for its weight, so the battery is the lightest we can offer. The weight saved over the diesel is
about 20 tons and cuts rolling resistance. Two fuel cell modules keep first cost and hydrogen plumbing down. The
HD60 can run up to its full rating at any time the battery needs charge.
5. Other equipment
HD90 modules, LFP and LTO strings, and TC-1100 chopper sets are covered by the same quotation and can be
substituted. Tensas will supply any combination from the data book on the quoted terms. Equipment not in the data
book would need a new quotation and at least 14 months.
Guadalupe Friedman, Applications Engineering
```

## Tensas\_Product\_Data\_Book\_TMP-DB-07.pdf

[Open the file](inputs/Tensas_Product_Data_Book_TMP-DB-07.pdf) · PDF, 88 KB

```
--- page 1 of 4 ---
TMP-DB-07 issue 4
Page 1
Product Data Book
Tensas Motive Power Systems, Monroe, Louisiana. Publication TMP-DB-07, issue 4, August 2026. Issued with
quotation Q-26-0417.
1. Fuel cell modules HD60 and HD90
PEM modules for rail and off-highway service, supplied in a deck cabinet with air system, recirculation, coolant pump
and one roof cooling module. Net power is after the air compressor, recirculation blower and coolant pump. Cooling
module fans are on the customer supply. The boost converter is ordered separately.
HD60
Item
Value
Rated net power, new, at rated current
60 kW
Stack voltage, open circuit, new, warm
322 VDC
Stack voltage, new, at rated current
219 VDC
Minimum continuous net power
12 kW
Net power ramp, up / down
6 / 12 kW per s
Coolant temperature at stack outlet
70 °C maximum. The module trims net power to hold it
Operating life of stack
20,000 h, counted whenever the module is running
End of life condition
53 kW net at rated current
Starts and stops over stack life
6,000
Roof cooling module
CM60. Rejects 66 kW with 70 °C coolant in and 35 °C air on. One per
module
Dry weight with cooling module
1,740 lb
Stack
current, A
New: stack
V
Net kW
Net eff., %
LHV
Heat to
coolant, kW
End of life:
stack V
Net kW
Net eff., %
LHV
Heat to
coolant, kW
31
283
7.7
57.7
4.5
275
7.4
55.9
4.7
52
276
13.0
58.6
7.5
267
12.5
56.6
8.0
84
268
20.5
57.7
12.5
258
19.6
55.3
13.3
115
260
27.4
56.2
17.9
249
26.1
53.5
19.1
146
254
33.9
54.6
23.7
240
31.9
51.4
25.5
178
247
39.8
52.9
29.9
232
37.2
49.3
32.4
209
241
45.3
51.1
36.6
224
41.8
47.2
39.8
240
234
50.3
49.3
43.7
216
45.9
45.1
47.7
272
228
54.8
47.6
51.2
208
49.4
42.9
56.1
313
219
60.0
45.1
61.9
197
53.2
40.0
68.2

--- page 2 of 4 ---
TMP-DB-07 issue 4
Page 2
HD90
Item
Value
Rated net power, new, at rated current
90 kW
Stack voltage, open circuit, new, warm
809 VDC
Stack voltage, new, at rated current
551 VDC
Minimum continuous net power
18 kW
Net power ramp, up / down
9 / 18 kW per s
Coolant temperature at stack outlet
70 °C maximum. The module trims net power to hold it
Operating life of stack
20,000 h, counted whenever the module is running
End of life condition
80 kW net at rated current
Starts and stops over stack life
6,000
Roof cooling module
CM90. Rejects 98 kW with 70 °C coolant in and 35 °C air on. One per
module
Dry weight with cooling module
2,310 lb
Stack
current, A
New: stack
V
Net kW
Net eff., %
LHV
Heat to
coolant, kW
End of life:
stack V
Net kW
Net eff., %
LHV
Heat to
coolant, kW
19
711
11.4
57.2
6.8
692
11.0
55.4
7.2
31
694
19.4
58.3
11.4
672
18.7
56.3
12.0
50
673
30.6
57.6
18.7
648
29.3
55.2
19.9
68
655
41.0
56.1
26.8
626
39.0
53.4
28.7
87
638
50.7
54.5
35.5
604
47.8
51.4
38.2
106
621
59.6
52.8
44.9
584
55.7
49.3
48.6
124
605
67.9
51.1
54.8
564
62.7
47.2
59.6
143
589
75.4
49.4
65.4
543
68.9
45.1
71.5
162
573
82.2
47.6
76.7
523
74.1
43.0
84.1
187
551
90.0
45.2
92.7
496
79.8
40.0
102.2

--- page 3 of 4 ---
TMP-DB-07 issue 4
Page 3
2. Boost converters BC120 and BC180
Four-phase interleaved boost, non-isolated, one per fuel cell module. Liquid cooled on the module loop, heat load
included in the module figures. The converter sets fuel cell current on command from the energy management
controller.
BC120 for HD60
BC180 for HD90
Input voltage, operating
150 to 450 VDC
300 to 850 VDC
Output voltage, operating
550 to 1,150 VDC
550 to 1,150 VDC
Continuous power
75 kW
115 kW
Efficiency, 30 to 100 percent load
97.5 percent
97.5 percent
Output contactor and fuse
included
included
Reverse current
blocked by output diodes
blocked by output diodes
3. Traction chopper sets
Four independent single-quadrant buck choppers, one per axle, with wheel slip control, for DC series traction motors.
TC-800
TC-1100
TC-1100H
DC bus input range, operating
600 to 900 VDC
600 to 900 VDC
750 to 1,200 VDC
Overvoltage trip
920 VDC
920 VDC
1,230 VDC
Motor current per axle, continuous
800 A
1,050 A
1,050 A
Motor current per axle, 2 minutes
1,000 A
1,300 A
1,300 A
Input power, set of four
1,250 kW
1,400 kW
1,400 kW
Efficiency, bus to motor terminals, cabling
included
97 percent
97 percent
97 percent
4. Hydrogen storage rack HR-10
Item
Value
Cylinders
10 Type IV, 205 L water volume each
Nominal working pressure
35 MPa at 15 °C
Nominal hydrogen capacity
49.2 kg per rack at nominal working pressure
Lowest pressure for supply to fuel cell modules
2.0 MPa
Cylinder temperature limits
-40 to 85 °C
Thermally activated relief
each cylinder, piped to roof vent
Deck length / weight empty
0.98 m / 3,180 lb

--- page 4 of 4 ---
TMP-DB-07 issue 4
Page 4
5. Battery strings
Liquid-conditioned strings with string BMS, contactors, precharge and fuse. Strings connect directly to a common DC
bus. Any number in parallel up to ten.
LFP-240
LFP-300
NMC-208
LTO-320
Cells in series
240
300
208
320
Rated energy
161.3 kWh
201.6 kWh
193.0 kWh
66.0 kWh
String voltage, minimum to maximum
672 to 864 V
840 to 1,080 V
624 to 863 V
576 to 864 V
String voltage, nominal
768 V
960 V
759 V
736 V
State of charge limits enforced by BMS
10 to 90 %
10 to 90 %
10 to 90 %
10 to 95 %
Energy efficiency, charge and discharge
95 %
95 %
95 %
95 %
Weight
2,980 lb
3,700 lb
2,700 lb
2,100 lb
Strings per cabinet
2
2
2
3
Discharge limit by state of charge, new string at 25 to 35 °C, kW per string
State of charge
LFP-240
LFP-300
NMC-208
LTO-320
10 %
81
101
116
185
20 %
140
175
193
231
30 %
195
244
270
264
40 %
231
288
328
264
50 %
250
312
347
264
70 %
260
325
367
264
90 %
265
331
367
264
The BMS enforces this limit on a 10 second average and opens the string if it is exceeded. There is no short-time
overload above it. State of charge is of the capacity the string has at the time. Charge limit is 0.8 of the discharge limit
up to 80 % state of charge and tapers to 0.2 at the upper limit.
Cycle life to end of life, 25 to 35 °C
Depth of discharge
LFP-240
LFP-300
NMC-208
LTO-320
20 %
26,000
26,000
5,000
60,000
40 %
12,500
12,500
2,400
38,000
60 %
8,000
8,000
1,500
27,000
80 %
5,800
5,800
1,100
20,000
End of life for every string is 80 % of rated energy. At that point resistance has risen and the discharge limit is 85 % of
the table above.
```
