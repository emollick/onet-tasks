# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACT-2604\_design\_calcs.xlsx

[Open the file](output/ACT-2604_design_calcs.xlsx) · Excel workbook, 78 KB

**Sheet: Summary**

| Emerald Hills Custom Meats: evacuated tube preheat, design calculations |   |   |   |
|---|---|---|---|
| Alkali Creek Thermal, Billings, MT. Job ACT-2604. January 2026. Rev 0, issued for pricing. For Pryor Gap Mechanical, job 25-118. |   |   |   |
| GAS SAVED PER YEAR | 1574.7 | therms | Delivered solar heat / 80% heater efficiency, on 2025 water use |
| The load and the output |   |   |   |
| Hot water used in 2025 | 370360 | gal | Log, counted across the September 10 meter swap |
| Heat in that water | 273.181 | MMBtu |   |
| Solar heat delivered | 125.976 | MMBtu | Month by month on Load and output |
| Share of the heating load | 0.4611 |   |   |
| Highest month, share of load | 0.9636 |   | July. The array never makes more than the plant uses |
| What was selected |   |   |   |
| Collectors, HP-30 | 15 |   | 3 banks of 5 in series, 45°, true south. The July load could use 15.6 |
| Row pitch | 20.5 | ft | 20'-6" front feet to front feet |
| Standoffs | 48 |   | 8 per rail, 6 rails, every joist |
| Solar loop flow | 11.7 | gpm | 3.9 gpm per bank |
| Solar loop pump P-2 | SP-36 |   | High-speed curve, against the head on Solar loop |
| Storage pump P-3 | BP-17 |   |   |
| Heat exchanger HX-1 | DW-100 |   | Double wall, 100,000 Btu/h |
| Storage | 1000 | gal | Two ST-500 in series |
| Cold fill / precharge | 33 / 30 | psi | At the mech room gauge |
| Relief valve RV-1 | 100 | psi | RV-100S |
| Solar expansion tank ET-1 | 53 | gal | SX-53 with SB-9 buffer, sized for the whole array boiled dry |
| Potable expansion tank ET-2 | 80 | gal | PX-80, precharge 60 psi |
| Mixing valve MV-1 | MV-125 |   | Set 140 °F |
| Night cooling | ON |   | On, because a July weekend passes the 180 °F tank limit |
| July Sunday evening tank temperature, unchecked | 197.574 | °F | Limit 180 °F |
| Checks |   |   |   |
| Top of header above membrane, in | 71.5 | OK | Limit 72 in (Lockhart item 3). Half an inch to spare |
| Average dead load, psf | 3.2376 | OK | Limit 4.0 psf (item 4) |
| Heaviest standoff, upper bound, lb | 195.592 | OK | Limit 300 lb (item 5) |
| Clearances and shading, checks passed | 17 | OK | All on Array and roof |
| Highest solar loop velocity, ft/s | 2.9867 | OK | Limit 4 ft/s |
| Boil-off ET-1 can take, gal | 29.3016 | OK | Needed acceptance is on Pressure and expansion |
| Storage, gal per ft² of aperture | 2.1885 | OK | Minimum 2.0 |
| Tank corner-to-corner, in | 106.471 | OK | Headroom 110 in |
| Parts short of stock | 0 | OK | January 5, 2026 count |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = typed input with its source. Everything else in this workbook calculates from here and from the 2025 log. A few part numbers' data are typed, also in blue, on the sheet that uses them. |   |   |   |
| Plant (Jose Romero survey, January 8, 2026, and Pedro's log) |   |   |   |
| Heater setpoint | 140 | °F | Site survey; log Notes tab |
| Heater thermal efficiency | 0.8 |   | Site survey, nameplate, WH-1 and WH-2 |
| Peak draw | 24 | gpm | Site survey, four wash stations, timed off the meter |
| Cold feed pressure after RPZ and PRV | 60 | psi | Site survey |
| Heater inlet rating | 160 | °F | Site survey |
| Roof penetration to pump station, one way | 28 | ft | Site survey, includes drop and offsets |
| Solar heat exchanger to far tank, one way | 22 | ft | Site survey |
| Solar tanks to cold feed tie-in, one way | 26 | ft | Site survey |
| Pressure gauge above mech room floor | 4 | ft | Site survey |
| Top of membrane above mech room floor | 16.5 | ft | Site survey; R-1 note 5 |
| Mech room headroom | 110 | in | Site survey, 9'-2" under sprinkler main |
| Double door clear width | 54 | in | Site survey, 4'-6" |
| Double door height | 84 | in | Site survey, 7'-0" |
| Open floor, length along north wall | 192 | in | Site survey, 16'-0" |
| Open floor, depth | 72 | in | Site survey, 6'-0" |
| Structural limits (Lockhart letter, January 9, 2026) |   |   |   |
| Top of collectors above membrane, max | 72 | in | Item 3 |
| Average dead load over array field, max | 4 | psf | Item 4 |
| Dead load at any one standoff, max | 300 | lb | Item 5 |
| Pipe support load, max | 10 | lb/ft | Item 6 |
| Drift strip south of Grid A, nothing in it | 144 | in | Item 2 |
| Collector, Corvane HP-30 (TDS-HP30-US Rev. F) |   |   |   |
| η0 | 0.687 |   | Aperture basis |
| a1 | 1.505 | W/m²K |   |
| a2 | 0.0111 | W/m²K² |   |
| Aperture area | 2.83 | m² |   |
| Tubes per collector | 30 |   |   |
| Series limit, tubes per bank | 150 |   |   |
| Nominal flow | 0.026 | gpm/tube |   |
| Header flow, max | 5 | gpm |   |
| Fluid volume per collector | 0.42 | gal |   |
| Max working pressure | 116 | psi |   |
| Weight, dry | 209 | lb |   |
| Collector gross width | 86.5 | in |   |
| Pitch in series | 90 | in | Close-coupled, with HP-EXF |
| Tilt frame weight | 41 | lb | HP-FR45 |
| FR45 depth front to back | 56 | in |   |
| FR45 low end to top of header | 59.5 | in |   |
| FR30 low end to top of header | 44 | in | Below the 45° minimum for year-round jobs. 8 on hand. |
| FR60 low end to top of header | 71 | in |   |
| Header loss at 3 gpm, per collector | 0.46 | ft |   |
| Header loss at 4 gpm, per collector | 0.8 | ft |   |
| Design desk rules (notes Rev. 7) |   |   |   |
| Delivered-heat factor | 0.85 |   | Section 1. Pipe, tank and ordinary weekend losses |
| Mean fluid temperature for monthly work | 50 | °C | Section 1, 122 °F |
| Membrane to low end of collectors, min | 12 | in | Section 2; also Lockhart snow basis |
| Clear of roof edges | 72 | in | Section 2 |
| Clear of roof equipment and hatches | 36 | in | Section 2 |
| Rail past last standoff, max | 18 | in | Section 2 |
| Solar loop velocity, max | 4 | ft/s | Section 3 |
| Fittings multiplier on pipe length | 1.5 |   | Section 3 |
| Check valve, meters and separator | 3 | ft | Section 3 |
| Pump head margin | 0.1 |   | Section 3 |
| Cold fill above static | 25 | psi | Section 4 |
| Precharge below fill | 3 | psi | Section 4 |
| Glycol specific gravity | 1.04 |   | Section 4 |
| Max pressure, fraction of relief setting | 0.9 |   | Sections 4 and 5 |

… (16 more rows in the original file)

**Sheet: 2025 log**

| Pedro's 2025 hot water log, with gallons assigned to the month they were drawn |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are the log as received. J to L are added. Readings are before the shift, so the gallons drawn on a day are the NEXT reading minus that day's reading. Register x10 gallons. |   |   |   |   |   |   |   |   |   |   |   |
| Meter swapped September 10: the old meter closed at 55320 and the new one started at 0, so the step across the swap counts as zero. May 14 was not read; May 13 runs to May 15. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Time | Initials | Hot °F at wash sta. 1 | Cold feed °F | HW meter (x10 gal) | Pre-op OK? | Remarks | Month | Next reading | Gallons to next reading |
| 2025-01-02 | Thu | 05:10 | PO | 139 | 42 | 31877 | Y | first day back | 1 | 32012 | 1350 |
| 2025-01-03 | Fri | 05:10 | IH | 139 | 42 | 32012 | Y |   | 1 | 32158 | 1460 |
| 2025-01-06 | Mon | 05:35 | PO | 139 | 42 | 32158 | Y |   | 1 | 32275 | 1170 |
| 2025-01-07 | Tue | 05:40 | PO | 138 | 43 | 32275 | Y |   | 1 | 32423 | 1480 |
| 2025-01-08 | Wed | 05:15 | BW | 140 | 42 | 32423 | Y |   | 1 | 32560 | 1370 |
| 2025-01-09 | Thu | 05:20 | BW | 141 | 43 | 32560 | Y |   | 1 | 32683 | 1230 |
| 2025-01-10 | Fri | 05:30 | PO | 140 | 42 | 32683 | Y |   | 1 | 32819 | 1360 |
| 2025-01-13 | Mon | 05:20 | IH | 140 | 42 | 32819 | Y |   | 1 | 32956 | 1370 |
| 2025-01-14 | Tue | 05:40 | PO | 139 | 43 | 32956 | Y |   | 1 | 33093 | 1370 |
| 2025-01-15 | Wed | 05:35 | PO | 140 | 42 | 33093 | Y |   | 1 | 33234 | 1410 |
| 2025-01-16 | Thu | 05:25 | IH | 139 | 42 | 33234 | Y |   | 1 | 33380 | 1460 |
| 2025-01-17 | Fri | 05:20 | PO | 139 | 41 | 33380 | Y |   | 1 | 33534 | 1540 |
| 2025-01-20 | Mon | 05:15 | PO | 141 | 42 | 33534 | Y |   | 1 | 33665 | 1310 |
| 2025-01-21 | Tue | 05:10 | PO | 138 | 42 | 33665 | Y |   | 1 | 33813 | 1480 |
| 2025-01-22 | Wed | 05:35 | PO | 139 | 42 | 33813 | Y |   | 1 | 33938 | 1250 |
| 2025-01-23 | Thu | 05:40 | PO | 140 | 42 | 33938 | Y |   | 1 | 34060 | 1220 |
| 2025-01-24 | Fri | 05:25 | PO | 138 | 43 | 34060 | Y |   | 1 | 34214 | 1540 |
| 2025-01-27 | Mon | 05:20 | IH | 138 | 43 | 34214 | Y |   | 1 | 34340 | 1260 |
| 2025-01-28 | Tue | 05:30 | PO | 140 | 42 | 34340 | Y |   | 1 | 34487 | 1470 |
| 2025-01-29 | Wed | 05:30 | BW | 139 | 41 | 34487 | Y |   | 1 | 34632 | 1450 |
| 2025-01-30 | Thu | 05:40 | PO | 141 | 43 | 34632 | Y |   | 1 | 34763 | 1310 |
| 2025-01-31 | Fri | 05:35 | BW | 140 | 42 | 34763 | Y |   | 1 | 34909 | 1460 |
| 2025-02-03 | Mon | 05:20 | PO | 139 | 41 | 34909 | Y |   | 2 | 35026 | 1170 |
| 2025-02-04 | Tue | 05:30 | PO | 141 | 41 | 35026 | Y |   | 2 | 35156 | 1300 |
| 2025-02-05 | Wed | 05:30 | PO | 139 | 40 | 35156 | Y |   | 2 | 35287 | 1310 |
| 2025-02-06 | Thu | 05:30 | PO | 141 | 41 | 35287 | Y |   | 2 | 35416 | 1290 |
| 2025-02-07 | Fri | 05:20 | IH | 140 | 41 | 35416 | Y |   | 2 | 35570 | 1540 |
| 2025-02-10 | Mon | 05:30 | BW | 139 | 42 | 35570 | Y |   | 2 | 35685 | 1150 |
| 2025-02-11 | Tue | 05:20 | BW | 142 | 41 | 35685 | Y |   | 2 | 35828 | 1430 |
| 2025-02-12 | Wed | 05:30 | BW | 139 | 41 | 35828 | Y | -19 outside, cooler dock hose froze | 2 | 35963 | 1350 |
| 2025-02-13 | Thu | 05:10 | BW | 141 | 41 | 35963 | Y |   | 2 | 36108 | 1450 |
| 2025-02-14 | Fri | 05:35 | PO | 139 | 41 | 36108 | Y |   | 2 | 36255 | 1470 |
| 2025-02-17 | Mon | 05:25 | PO | 139 | 41 | 36255 | Y |   | 2 | 36375 | 1200 |
| 2025-02-18 | Tue | 05:10 | PO | 139 | 41 | 36375 | Y |   | 2 | 36502 | 1270 |
| 2025-02-19 | Wed | 05:20 | PO | 139 | 41 | 36502 | Y |   | 2 | 36634 | 1320 |
| 2025-02-20 | Thu | 05:25 | PO | 139 | 41 | 36634 | Y |   | 2 | 36772 | 1380 |
| 2025-02-21 | Fri | 05:20 | PO | 142 | 41 | 36772 | Y |   | 2 | 36912 | 1400 |
| 2025-02-24 | Mon | 05:15 | PO | 140 | 41 | 36912 | Y |   | 2 | 37040 | 1280 |
| 2025-02-25 | Tue | 05:20 | IH | 140 | 41 | 37040 | Y |   | 2 | 37181 | 1410 |
| 2025-02-26 | Wed | 05:15 | PO | 141 | 41 | 37181 | Y |   | 2 | 37302 | 1210 |
| 2025-02-27 | Thu | 05:25 | PO | 141 | 41 | 37302 | Y |   | 2 | 37423 | 1210 |
| 2025-02-28 | Fri | 05:10 | PO | 141 | 41 | 37423 | Y |   | 2 | 37571 | 1480 |
| 2025-03-03 | Mon | 05:30 | BW | 139 | 42 | 37571 | Y |   | 3 | 37709 | 1380 |
| 2025-03-04 | Tue | 05:30 | PO | 141 | 44 | 37709 | Y |   | 3 | 37842 | 1330 |
| 2025-03-05 | Wed | 05:25 | PO | 140 | 43 | 37842 | Y |   | 3 | 37983 | 1410 |
| 2025-03-06 | Thu | 05:35 | BW | 139 | 43 | 37983 | Y |   | 3 | 38106 | 1230 |
| 2025-03-07 | Fri | 05:40 | PO | 140 | 43 | 38106 | Y |   | 3 | 38255 | 1490 |
| 2025-03-10 | Mon | 05:40 | BW | 142 | 44 | 38255 | Y |   | 3 | 38393 | 1380 |
| 2025-03-11 | Tue | 05:20 | PO | 138 | 42 | 38393 | Y |   | 3 | 38537 | 1440 |
| 2025-03-12 | Wed | 05:25 | PO | 142 | 44 | 38537 | Y |   | 3 | 38670 | 1330 |
| 2025-03-13 | Thu | 05:15 | PO | 140 | 44 | 38670 | Y |   | 3 | 38814 | 1440 |
| 2025-03-14 | Fri | 05:10 | IH | 138 | 43 | 38814 | Y |   | 3 | 38957 | 1430 |
| 2025-03-17 | Mon | 05:20 | PO | 142 | 43 | 38957 | Y |   | 3 | 39071 | 1140 |
| 2025-03-18 | Tue | 05:30 | PO | 140 | 43 | 39071 | Y |   | 3 | 39203 | 1320 |
| 2025-03-19 | Wed | 05:20 | PO | 141 | 44 | 39203 | Y |   | 3 | 39344 | 1410 |
| 2025-03-20 | Thu | 05:25 | PO | 127 | 43 | 39344 | N - held start 40 min | htr 2 pilot out, relit | 3 | 39477 | 1330 |

… (205 more rows in the original file)

**Sheet: Pipe and pump data**

| Pipe, pump and climate data |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from ACT\_stock\_and\_design\_data.xlsx |   |   |   |   |   |   |   |
| Type L copper, 50% propylene glycol at 120 °F: head loss, ft per 100 ft |   |   |   |   |   |   |   |
| Size | ID, in | gal per ft | 4 gpm | 8 gpm | 12 gpm | 16 gpm | lb per ft, empty |
| 3/4" | 0.785 | 0.0251 | 5.5 | 18.3 | 37.2 | 61.8 | 0.455 |
| 1" | 1.025 | 0.0429 | 1.6 | 5.1 | 10.4 | 17.3 | 0.655 |
| 1-1/4" | 1.265 | 0.0653 | 0.6 | 1.9 | 3.8 | 6.4 | 0.884 |
| 1-1/2" | 1.505 | 0.0924 | 0.3 | 0.8 | 1.7 | 2.8 | 1.14 |
| Type L copper, water at 100 °F: head loss, ft per 100 ft |   |   |   |   |   |   |   |
| Size | ID, in | gal per ft | 4 gpm | 8 gpm | 12 gpm | 16 gpm |   |
| 3/4" | 0.785 | 0.0251 | 4.2 | 14.3 | 29.5 | 49.5 |   |
| 1" | 1.025 | 0.0429 | 1.2 | 4 | 8.2 | 13.7 |   |
| 1-1/4" | 1.265 | 0.0653 | 0.4 | 1.5 | 3 | 5 |   |
| 1-1/2" | 1.505 | 0.0924 | 0.2 | 0.6 | 1.3 | 2.2 |   |
| Pump curves, high speed: head in ft |   |   |   |   |   |   |   |
| Model | 0 gpm | 4 gpm | 8 gpm | 12 gpm | 16 gpm | 20 gpm |   |
| SP-18 | 20 | 19.4 | 18.2 | 16 | 12.8 | 8.5 |   |
| SP-36 | 40 | 39.4 | 38.2 | 36 | 32.5 | 27.5 |   |
| SP-52 | 58 | 57.5 | 56 | 53.5 | 50 | 45 |   |
| BP-08 | 10 | 9.6 | 8.8 | 7.2 | 4.9 | 2 |   |
| BP-17 | 20 | 19.5 | 18.4 | 16.6 | 13.7 | 9.5 |   |
| BP-30 | 33 | 32.5 | 31.4 | 29.5 | 26.5 | 22 |   |
| Climate, Billings MT: kWh/m² per average day, facing true south |   |   |   |   |   |   |   |
| Month | Days | Horizontal | 30° tilt | 45° tilt | 60° tilt | Collection h/day | Daytime ambient °F |
| Jan | 31 | 1.7 | 2.9 | 3.2 | 3.4 | 6.5 | 29 |
| Feb | 28 | 2.6 | 3.8 | 4.2 | 4.3 | 7.5 | 33 |
| Mar | 31 | 3.9 | 4.9 | 5.2 | 5 | 8.5 | 42 |
| Apr | 30 | 4.9 | 5.6 | 5.4 | 4.9 | 9.5 | 52 |
| May | 31 | 5.9 | 6.1 | 5.7 | 4.9 | 10 | 61 |
| Jun | 30 | 6.7 | 6.5 | 5.9 | 4.9 | 10.5 | 71 |
| Jul | 31 | 7 | 7.1 | 6.5 | 5.5 | 10.5 | 81 |
| Aug | 31 | 6 | 6.6 | 6.4 | 5.7 | 10 | 80 |
| Sep | 30 | 4.5 | 5.6 | 5.8 | 5.6 | 9 | 69 |
| Oct | 31 | 3 | 4.3 | 4.8 | 4.9 | 8 | 54 |
| Nov | 30 | 1.9 | 3.1 | 3.5 | 3.7 | 7 | 40 |
| Dec | 31 | 1.4 | 2.5 | 2.9 | 3.1 | 6 | 30 |
| Copper weights are standard Type L values, used for roof dead load only. |   |   |   |   |   |   |   |

**Sheet: Load and output**

| Load, collector count and month-by-month output |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Load = gallons x 8.33 x (setpoint - measured cold feed), over calendar days. Delivered = aperture x H x η x 0.85, never more than the load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Gallons used (log) | Cold feed °F | Load, MMBtu | Load, Btu/day | H, kWh/m² day | G, W/m² | Ta, °C | η | Per collector, Btu/day | Array delivers, MMBtu | % of load | Collectors the load can use | Gas the load takes now, therms | Gas saved, therms |
| Jan | 31 | 30320 | 42.1818 | 24.7055 | 796952 | 3.2 | 492.308 | -1.6667 | 0.4689 | 12314.9 | 5.7264 | 0.2318 | 64.7145 | 308.819 | 71.5803 |
| Feb | 28 | 26620 | 41 | 21.9527 | 784026 | 4.2 | 560 | 0.5556 | 0.5057 | 17431.7 | 7.3213 | 0.3335 | 44.977 | 274.409 | 91.5164 |
| Mar | 31 | 27860 | 43.1429 | 22.478 | 725097 | 5.2 | 611.765 | 5.5556 | 0.5418 | 23125.6 | 10.7534 | 0.4784 | 31.3548 | 280.975 | 134.417 |
| Apr | 30 | 30040 | 46.9091 | 23.2944 | 776481 | 5.4 | 568.421 | 11.1111 | 0.5545 | 24577 | 11.0596 | 0.4748 | 31.5938 | 291.18 | 138.246 |
| May | 31 | 29310 | 53.0952 | 21.218 | 684452 | 5.7 | 570 | 16.1111 | 0.5752 | 26908.7 | 12.5126 | 0.5897 | 25.436 | 265.225 | 156.407 |
| Jun | 30 | 28070 | 57.9524 | 19.1846 | 639488 | 5.9 | 561.905 | 21.6667 | 0.5953 | 28826.1 | 12.9718 | 0.6762 | 22.1843 | 239.808 | 162.147 |
| Jul | 31 | 24980 | 63 | 16.0224 | 516852 | 6.5 | 619.048 | 27.2222 | 0.6223 | 33201.7 | 15.4388 | 0.9636 | 15.5671 | 200.28 | 192.985 |
| Aug | 31 | 26880 | 64.8571 | 16.8253 | 542751 | 6.4 | 640 | 26.6667 | 0.6227 | 32710.1 | 15.2102 | 0.904 | 16.5927 | 210.316 | 190.128 |
| Sep | 30 | 30830 | 60.9524 | 20.3005 | 676684 | 5.8 | 644.444 | 20.5556 | 0.6033 | 28720.8 | 12.9244 | 0.6367 | 23.5608 | 253.757 | 161.554 |
| Oct | 31 | 41530 | 55 | 29.4053 | 948559 | 4.8 | 600 | 12.2222 | 0.5658 | 22292.9 | 10.3662 | 0.3525 | 42.5499 | 367.567 | 129.577 |
| Nov | 30 | 40090 | 47.8261 | 30.7815 | 1,026,048.35 | 3.5 | 500 | 4.4444 | 0.5038 | 14473.2 | 6.5129 | 0.2116 | 70.8932 | 384.768 | 81.4116 |
| Dec | 31 | 33830 | 44.1429 | 27.0129 | 871384 | 2.9 | 483.333 | -1.1111 | 0.4679 | 11136.4 | 5.1784 | 0.1917 | 78.2468 | 337.661 | 64.7301 |
| Year | 365 | 370360 |   | 273.181 | 748442 |   |   |   |   |   | 125.976 | 0.4611 | 15.5671 | 3414.76 | 1574.7 |
| The year's column N is the lowest month. Cold feed is the average of the readings in the month. Gas now is the metered load over heater efficiency; it leaves out standby and recirc losses. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Collector count: largest array in equal series banks that stays under the load every month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Banks | Collectors per bank | Collectors | Tubes per bank | Within limits? |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 5 | 5 | 150 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 5 | 10 | 150 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 5 | 15 | 150 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 3 | 12 | 90 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 3 | 15 | 90 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 2 | 12 | 60 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 2 | 14 | 60 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 1 | 8 | 30 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Collectors | 15 |   |   | July sets it. Next size up (16 collectors, 4 banks of 4) would deliver more than July uses: |   |   |   |   |   |   |   | 1.0278 |   |   |   |
| Banks | 3 |   |   | Fewest banks that reach the largest count. 15 is also 5 banks of 3, but that is two more banks. |   |   |   |   |   |   |   |   |   |   |   |
| Per bank | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Array and roof**

| Array and roof checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Positions are inches east of Grid 2 or north of Grid D. They match sheet ST-1 and the DXF. |   |   |   |   |   |   |   |
| Tilt and height |   |   |   |   |   |   |   |
| Frame | Tilt, ° | Low end to top, in | Top above membrane, in | Limit, in | Tilt at least 45°? | Height OK? | Use? |
| HP-FR30 | 30 | 44 | 56 | 72 | No | Yes | No |
| HP-FR45 | 45 | 59.5 | 71.5 | 72 | Yes | Yes | USE |
| HP-FR60 | 60 | 71 | 83 | 72 | Yes | No | No |
| Top of rail has to be 12 in above the membrane (12-1/2 in at most). A strut rail sitting on top of a 12 in post would put the headers over 6'-0". |   |   |   |   |   |   |   |
| Sun on December 21 at 10:00 and 14:00 solar time |   |   |   |   |   |   |   |
| Declination | -23.45 | ° | Winter solstice |   |   |   |   |
| Hour angle | 30 | ° | 2 h either side of noon |   |   |   |   |
| Solar altitude | 15.5812 | ° |   |   |   |   |   |
| Solar azimuth off south | 28.4378 | ° |   |   |   |   |   |
| Tangent of profile angle | 0.3171 |   | Altitude as seen square to the rows |   |   |   |   |
| Clear gap needed behind a row | 187.629 | in | Top of header to low end of next row, both rows on the same plane |   |   |   |   |
| Row pitch needed | 243.629 | in |   |   |   |   |   |
| Row positions |   |   |   |   |   |   |   |
| Row 1 front feet, north of Grid D | 76 | in | 6'-4". Design choice |   |   |   |   |
| Row pitch used | 246 | in | 20'-6". Design choice |   |   |   |   |
| First standoff joist, east of Grid 2 | 60 | in | Joists at 5'-0" o.c., lined up with the grids (R-1 note 3) |   |   |   |   |
| Joist spacing | 60 | in | R-1 note 3 |   |   |   |   |
| Standoffs per rail | 8 |   | One on every joist, none skipped |   |   |   |   |
| Collector row length | 446.5 | in | 37'-2 1/2" |   |   |   |   |
| Row west end, east of Grid 2 | 46.75 | in | Centered on the standoffs. 3'-10 3/4" |   |   |   |   |
| Rail length | 447 | in | 37'-3", one RL-20 stick plus 17'-3" |   |   |   |   |
| Rail past last standoff | 13.5 | in | Limit 18 in |   |   |   |   |
| Row | Front rail, N of D, in | Back rail, N of D, in | Front, ft | Back, ft |   |   |   |
| 1 | 76 | 132 | 6.3333 | 11 |   |   |   |
| 2 | 322 | 378 | 26.8333 | 31.5 |   |   |   |
| 3 | 568 | 624 | 47.3333 | 52 |   |   |   |
| Clearance and shading checks, all in inches |   |   |   |   |   |   |   |
| Check | Have | Need or limit | Result |   |   |   |   |
| Row pitch against shading | 246 | 243.629 | OK |   |   |   |   |
| Row 1 to south roof edge | 76 | 72 | OK |   |   |   |   |
| Row 3 back to drift strip line (Grid A less 12'-0") | 96 | 0 | OK |   |   |   |   |
| Row west end to Grid 2 | 46.75 | 0 | OK |   |   |   |   |
| Row east end to Grid 4 | 106.75 | 0 | OK |   |   |   |   |
| Row 1 east end to roof hatch, west side | 46.75 | 36 | OK |   |   |   |   |
| Row 2 front to VTR-1 | 77.8 | 36 | OK |   |   |   |   |
| Row 2 back to EF-1, south side | 54 | 36 | OK |   |   |   |   |
| Row 3 front to EF-1, north side | 100 | 36 | OK |   |   |   |   |
| Row 3 back to VTR-2 | 43.8 | 36 | OK |   |   |   |   |
| EF-1 shadow (36 in high) to Row 3 low end | 100 | 75.6823 | OK |   |   |   |   |
| VTR-1 shadow (24 in high) to Row 2 low end | 77.8 | 37.8411 | OK |   |   |   |   |
| Hatch guardrail shadow (42 in high) to Row 2 low end | 178 | 94.6029 | OK |   |   |   |   |
| South parapet shadow (18 in high) to Row 1 low end | 67.96 | 18.9206 | OK |   |   |   |   |
| RTU-1 east side to row, sideways reach of shadow at 14:00 | 130.75 | 81.9715 | OK |   |   |   |   |
| RTU-2 west side to row, sideways reach of shadow at 10:00 | 202.75 | 81.9715 | OK |   |   |   |   |
| Rail past last standoff | 13.5 | 18 | OK |   |   |   |   |
| Roof piping (routes on ST-1) |   |   |   |   |   |   |   |
| Run | Pipe size | Flow, gpm | Length, ft | Volume, gal | Weight full, lb | PB-01 blocks |   |
| Supply main, sleeve to west trunk to Row 3 tee | 1-1/4" | 11.7 | 45.9167 | 2.9984 | 112.482 | 9 |   |
| Supply, Row 3 tee to Row 2 tee | 1" | 7.8 | 20.5 | 0.8794 | 41.5464 | 4 |   |
| Supply, Row 2 tee to Row 1 | 3/4" | 3.9 | 20.5 | 0.5145 | 34.2851 | 5 |   |
| Supply risers to three headers | 3/4" | 3.9 | 21.3125 | 0.5349 | 35.644 | 0 |   |
| Return drops from three headers | 3/4" | 3.9 | 17.3125 | 0.4345 | 28.9542 | 0 |   |
| Return, Row 1 to Row 2 tee | 3/4" | 3.9 | 20.5 | 0.5145 | 34.2851 | 5 |   |
| Return, Row 2 tee to Row 3 tee | 1" | 7.8 | 20.5 | 0.8794 | 41.5464 | 4 |   |
| Return, Row 3 tee to sleeve | 1-1/4" | 11.7 | 4.9167 | 0.3211 | 12.0444 | 0 |   |
| Total |   |   | 171.458 | 7.0769 | 340.788 | 27 |   |

… (12 more rows in the original file)

**Sheet: Solar loop**

| Solar loop: flow, pipe and pump P-2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Head path is the longest one, through Row 1. |   |   |   |   |   |   |   |
| Flow per bank | 3.9 | gpm | All tubes in the bank x 0.026. Header limit 5.0 gpm |   |   |   |   |
| Total solar loop flow | 11.7 | gpm | Set at BV-1 to BV-3, read at FM-1 |   |   |   |   |
| Pipe sizes: 1-1/4 in is the smallest that stays at or under 4 ft/s on the full flow |   |   |   |   |   |   |   |
| Full loop flow in | Velocity, ft/s | Limit, ft/s | OK? |   |   |   |   |
| 3/4" | 7.756 | 4 | Too small |   |   |   |   |
| 1" | 4.5491 | 4 | Too small |   |   |   |   |
| 1-1/4" | 2.9867 | 4 | OK |   |   |   |   |
| Head loss, longest path, 50% glycol at 120 °F |   |   |   |   |   |   |   |
| Segment | Size | Flow, gpm | Length, ft | Velocity, ft/s | Loss, ft per 100 ft | Loss, ft | Velocity OK? |
| Mech room, sleeve to pump station, both ways | 1-1/4" | 11.7 | 56 | 2.9867 | 3.639 | 2.0379 | OK |
| Roof mains at full flow | 1-1/4" | 11.7 | 50.8333 | 2.9867 | 3.639 | 1.8498 | OK |
| Roof mains serving two banks | 1" | 7.8 | 41 | 3.0328 | 4.8886 | 2.0043 | OK |
| Row 1 branch, with riser and drop | 3/4" | 3.9 | 53.875 | 2.5853 | 5.2637 | 2.8358 | OK |
| Pipe, with fittings | 13.0918 | ft | x 1.5 |   |   |   |   |
| Collectors in series | 3.83 | ft | Data sheet, between 3 and 4 gpm |   |   |   |   |
| DW-100, primary side | 6.9 | ft | Stock list at 12 gpm, used as listed |   |   |   |   |
| Check valve, meters, separator | 3 | ft |   |   |   |   |   |
| Total head | 26.8218 | ft |   |   |   |   |   |
| Pump must make | 29.504 | ft | Head plus 10% |   |   |   |   |
| Pump P-2: smallest stock pump that makes design flow at that head |   |   |   |   |   |   |   |
| Model | Head at design flow, ft | Needed, ft | OK? |   |   |   |   |
| SP-18 | 16.165 | 29.504 | No |   |   |   |   |
| SP-36 | 36.165 | 29.504 | OK |   |   |   |   |
| SP-52 | 53.6875 | 29.504 | OK |   |   |   |   |
| Selected | SP-36 |   | Trim to the design flow at the balancing valves, or on a lower speed |   |   |   |   |
| Balancing |   |   |   |   |   |   |   |
| Extra loss Row 3 valve takes up against Row 1 | 6.2437 | ft | Direct return. Reverse return would add about 41 ft of 1-1/4 in on the roof and 2.7 gal to boil off |   |   |   |   |
| Solar loop volume |   |   |   |   |   |   |   |
| Mech room pipe | 3.6568 | gal | 56 ft of 1-1/4 in |   |   |   |   |
| Roof pipe | 7.0769 | gal |   |   |   |   |   |
| Collectors | 6.3 | gal |   |   |   |   |   |
| DW-100 primary | 0.8 | gal | Stock list |   |   |   |   |
| SB-9 buffer | 9 | gal | Stock list. Counted in full |   |   |   |   |
| Loop volume | 26.8337 | gal |   |   |   |   |   |

**Sheet: Pressure and expansion**

| Solar loop pressure and expansion |   |   |   |
|---|---|---|---|
| Sized so a stopped, boiling array pushes all its glycol into ET-1 without lifting RV-1. |   |   |   |
| Pressure settings, at the mech room gauge |   |   |   |
| Static height, gauge to top header | 18.4583 | ft | Membrane 16.5 ft + top of header - gauge height |
| Static pressure | 8.3186 | psi | SG 1.04 |
| Cold fill pressure | 33 | psi | Static + 25 psi, to the nearest psi |
| ET-1 precharge | 30 | psi | 3 psi under fill |
| Lowest-rated part in the loop | 116 | psi | HP-30 116, SX tank 125, SB-9 150, DW-100 150 |
| Relief valve setting | 100 | psi | Highest stock setting not above that: RV-75S, RV-100S, RV-125S |
| Maximum pressure for sizing | 90 | psi | 90% of relief setting |
| Expansion tank ET-1 |   |   |   |
| Acceptance needed | 17.6663 | gal | 1.1 x (10% of loop + all collectors + all roof pipe) |
| Tank volume needed | 31.9543 | gal | Local atmosphere 13.1 psi |
| Tank selected | 53 | gal | Next stock size up: SX-26, SX-53, SX-79 |
| Acceptance the selected tank has | 29.3016 | gal | Boil-off it can take before maximum pressure |
| Gauge pressure with the array boiled off | 56.0493 | psi | Same formula turned around. RV-1 stays shut |
| SB-9 buffer needed? | Yes |   | Over 10 collectors. ET-1 diaphragm is good to 210 °F |
| Array and roof pipe contents | 13.3769 | gal | CC-15 catch container holds 15 gal |
| Glycol to order from stock |   |   |   |
| Sitting in ET-1 when cold | 3.449 | gal | From fill pressure over precharge |
| Total with top-up allowance | 33.311 | gal |   |
| PG50-5 pails | 7 |   | 5 gal each |

**Sheet: Storage and HX**

| Storage, heat exchanger, pump P-3 and potable side |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Storage |   |   |   |   |   |   |
| Aperture, whole array | 456.928 | ft² |   |   |   |   |
| Storage needed | 913.855 | gal | 2.0 gal per ft² |   |   |   |
| Tank | Gallons | Diameter, in | Height, in | On hand | Tanks for the volume (max 2) | Result |
| ST-250 | 250 | 36 | 86 | 2 | 4 | No: 4 needed, 2 possible |
| ST-400 | 400 | 44 | 90 | 3 | 3 | No: 3 needed, 2 possible |
| ST-500 | 500 | 50 | 94 | 2 | 2 | OK |
| ST-750 | 750 | 58 | 112 | 1 | 2 | No: 2 needed, 1 possible |
| ST-1000 | 1000 | 64 | 120 | 1 | 1 | No: 120 in, over headroom |
| Selected | ST-500 |   | Two, piped in series |   |   |   |
| Storage installed | 1000 | gal |   |   |   |   |
| Corner-to-corner when stood up | 106.471 | in | Headroom is 110 in. Stand them up away from the sprinkler main drops |   |   |   |
| Wall length used on open floor | 154 | in | T-2, T-1, then ET-2 with ET-1 in front of it, 6 in gaps. 192 in there, balance for the pump station |   |   |   |
| Floor load under a full tank | 359.359 | psf | 4,900 lb on a 50 in circle, 6 in slab on grade |   |   |   |
| Heat exchanger HX-1 |   |   |   |   |   |   |
| Output per collector at G = 1000, Tm - Ta = 40 K | 1723.58 | W | Data sheet table says 1724 W |   |   |   |
| Duty, whole array | 88216.6 | Btu/h |   |   |   |   |
| Selected, double wall only | DW-100 |   | SW-100 is single wall, not for potable water |   |   |   |
| Temperature change across each side at duty | 15.0798 | °F | Water side |   |   |   |
| Storage pump P-3, water at 100 °F, same flow as the solar loop |   |   |   |   |   |   |
| Size | Velocity, ft/s | Loss, ft per 100 ft | At or under 4 ft/s? |   |   |   |
| 3/4" | 7.756 | 28.1958 | Too fast |   |   |   |
| 1" | 4.5491 | 7.8406 | Too fast |   |   |   |
| 1-1/4" | 2.9867 | 2.8729 | OK |   |   |   |
| 1-1/2" | 2.1101 | 1.2387 | OK |   |   |   |
| Pipe, HX-1 to far tank and back, with fittings | 1.8961 | ft | 44 ft of 1-1/4 in |   |   |   |
| DW-100, secondary side | 5.8 | ft | Stock list at 12 gpm |   |   |   |
| Check valve and meter | 3 | ft | Same method as the solar loop |   |   |   |
| Pump must make | 11.7657 | ft | Head plus 10% |   |   |   |
| Model | Head at design flow, ft | Needed, ft | OK? |   |   |   |
| BP-08 | 7.32 | 11.7657 | No |   |   |   |
| BP-17 | 16.735 | 11.7657 | OK |   |   |   |
| BP-30 | 29.6425 | 11.7657 | OK |   |   |   |
| Selected | BP-17 |   | Throttle to the design flow at FM-2 |   |   |   |
| Potable expansion ET-2 (closed system behind the RPZ) |   |   |   |   |   |   |
| Growth to take up | 30 | gal | 3.0% of new storage, coldest feed month to 180 °F |   |   |   |
| Maximum pressure | 135 | psi | 90% of T&amp;P setting |   |   |   |
| Tank volume needed | 59.24 | gal | Precharge at supply pressure, 60 psi |   |   |   |
| Tank selected | 80 | gal | PX-35, PX-53, PX-80. Adds to the existing 8 gal tank, which stays |   |   |   |
| Water pressure after a full heat-up, no draw | 103.86 | psi | What the wash stations could see on a Monday morning |   |   |   |
| Mixing valve MV-1 and tie-in pipe |   |   |   |   |   |   |
| Smallest valve that passes peak draw at 10 psi | MV-125 |   | 17, 28 and 45 gpm. Set at 140 °F, ahead of WH-1 and WH-2 |   |   |   |
| Loss through it at peak draw | 7.3469 | psi |   |   |   |   |
| Loss in 1-1/2 in tie-in pipe at peak draw | 1.5609 | psi | 52 ft. Loss table run out from 16 to 24 gpm |   |   |   |
| Pressure left for the plant at peak draw | 51.0922 | psi | At the heater inlet, from 60 psi. Tanks add very little |   |   |   |

**Sheet: Weekend**

| Weekend with no draw |   |   |   |   |
|---|---|---|---|---|
| Saturday starts at cold feed + 15 °F. Two average days of delivered heat go in and nothing comes out. |   |   |   |   |
| July |   |   |   |   |
| Tank temperature, Saturday morning | 78 | °F |   |   |
| Rise over two days | 119.574 | °F |   |   |
| Tank temperature, Sunday evening, if nothing stopped it | 197.574 | °F |   |   |
| Night cooling | ON |   | Tank limit 180 °F |   |
| Average July days of heat to reach the limit | 1.7061 | days | Pumps stop at 180 °F some time Sunday |   |
| Heat to dump Saturday night to stay under the limit | 146.39 | kBtu |   |   |
| When the tanks reach 180 °F both pumps stop and the array boils dry into SB-9 and ET-1. ET-1 is sized for all of it (Pressure and expansion sheet), |   |   |   |   |
| so the loop does not depend on night cooling. Heat pipe collectors carry heat up to the header and very little back down, so count night cooling as a help only. |   |   |   |   |
| After sunset the header cools and the glycol runs back. The loop restarts by itself once the tanks are below 180 °F and the collector is under 250 °F. |   |   |   |   |
| Same test, every month |   |   |   |   |
| Month | Start, °F | Two-day rise, °F | Sunday evening, °F | Over 180 °F? |
| Jan | 57.1818 | 44.3514 | 101.533 | No |
| Feb | 56 | 62.7792 | 118.779 | No |
| Mar | 58.1429 | 83.2853 | 141.428 | No |
| Apr | 61.9091 | 88.5126 | 150.422 | No |
| May | 68.0952 | 96.9102 | 165.005 | No |
| Jun | 72.9524 | 103.816 | 176.768 | No |
| Jul | 78 | 119.574 | 197.574 | Yes |
| Aug | 79.8571 | 117.804 | 197.661 | Yes |
| Sep | 75.9524 | 103.436 | 179.389 | No |
| Oct | 70 | 80.2864 | 150.286 | No |
| Nov | 62.8261 | 52.1242 | 114.95 | No |
| Dec | 59.1429 | 40.1069 | 99.2498 | No |

**Sheet: Parts and stock**

| Parts used against the January 5, 2026 stock count |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Part no. | Description | Qty | On hand | Left | OK? | Where |
| HP-30 | Corvane HP-30 evacuated tube collector, 30 tube | 15 | 24 | 9 | OK | C-1 to C-15 |
| HP-FR45 | Tilt frame 45°, one per collector | 15 | 22 | 7 | OK | Same count as collectors |
| HP-EXF | Expansion fitting, series, 1 in | 12 | 40 | 28 | OK | Between each pair in a bank |
| RL-20 | Galvanized strut rail, 20 ft stick, with splice plate | 12 | 30 | 18 | OK | Two sticks per rail |
| SO-12 | Standoff post, 12 in, flashing boot, rail clamp | 48 | 80 | 32 | OK | Every joist |
| PB-01 | Rubber block support with strut and clamps | 27 | 60 | 33 | OK | Roof pipe, about 6 ft apart |
| ST-500 | Glass lined storage tank, 500 gal | 2 | 2 | 0 | OK | T-1, T-2. Uses the last two |
| DW-100 | Double wall vented plate, 316 SS | 1 | 3 | 2 | OK | HX-1 |
| SP-36 | Solar loop circulator, cast iron, 230 °F, 120 V | 1 | 2 | 1 | OK | P-2 |
| BP-17 | Potable circulator, lead free bronze, 120 V | 1 | 3 | 2 | OK | P-3 |
| SX-53 | Solar expansion tank, ASME, glycol rated, 53 gal | 1 | 2 | 1 | OK | ET-1 |
| SB-9 | Temperature buffer ahead of expansion tank, 9 gal | 1 | 2 | 1 | OK | BT-1 |
| PX-80 | Potable expansion tank, ASME, 80 gal | 1 | 1 | 0 | OK | ET-2. Uses the only one |
| RV-100S | Solar pressure relief, 320 °F, 3/4 in, set 100 psi | 1 | 4 | 3 | OK | RV-1 |
| TP-150 | T&amp;P relief, 150 psi / 210 °F, 3/4 in | 2 | 8 | 6 | OK | TP-1, TP-2 |
| BV-07 | Balancing valve with sight flow meter, 1.5 to 7 gpm, 3/4 in | 3 | 9 | 6 | OK | BV-1 to BV-3, on the bank outlets |
| FM-20 | Inline flow meter, 4 to 20 gpm, 1-1/4 in | 2 | 3 | 1 | OK | FM-1, FM-2. FM-2 is on potable water: confirm lead free |
| CV-125 | Spring check, metal seat, 1-1/4 in | 2 | 6 | 4 | OK | CV-1, CV-2. CV-2 is on potable water: confirm lead free |
| AS-125 | Air separator with shutoff, 1-1/4 in | 1 | 3 | 2 | OK | AS-1 |
| AV-38 | Manual solar air vent with shutoff, 3/8 in | 3 | 15 | 12 | OK | AV-1 to AV-3 |
| FD-34 | Fill and flush valve set, 3/4 in hose | 1 | 6 | 5 | OK | FD-1 |
| PG-160 | Pressure gauge 0 to 160 psi and dial thermometer 30 to 300 °F | 5 | 10 | 5 | OK | PG-1 to PG-5. PG-3 to PG-5 are on potable water: confirm lead free |
| MV-125 | Thermostatic mixing valve, 1-1/4 in, ASSE 1017, 90 to 150 °F | 1 | 2 | 1 | OK | MV-1 |
| CT-4 | Differential controller, 4 sensor, 2 relay, BTU metering, night cooling | 1 | 4 | 3 | OK | TC-1, with S1 to S4 |
| PG50-5 | Propylene glycol 50% premix, inhibited, 5 gal pail | 7 | 18 | 11 | OK | Pails |
| CC-15 | Relief catch container, 15 gal, vented, steel | 1 | 3 | 2 | OK | CC-1 |
| EP-Q | EPDM pipe insulation, 1 in wall, 300 °F, aluminum jacket, 6 ft | 57 | 90 | 33 | OK | 6 ft pieces, all new pipe, 5% waste |
| Not on our shelf: by Pryor Gap Mechanical |   |   |   |   |   |   |
| Type L copper, brazed, solar loop and storage loop: 1-1/4 in, 1 in and 3/4 in. 1-1/2 in for the cold feed tie-in. Lengths below. |   |   |   |   |   |   |
| 1-1/2 in ball valves V-1, V-2, V-3 and 1-1/4 in isolation valves V-4 to V-7, lead free on potable. |   |   |   |   |   |   |
| Unions, tees, hangers, relief and T&amp;P discharge piping, electrical. |   |   |   |   |   |   |
| Size | Run | ft |   |   |   |   |
| 1-1/4" | Solar loop, roof and mech room | 106.833 |   |   |   |   |
| 1-1/4" | Storage loop, potable | 44 |   |   |   |   |
| 1" | Solar loop, roof | 41 |   |   |   |   |
| 3/4" | Solar loop, roof, with risers and drops | 79.625 |   |   |   |   |
| 1-1/2" | Cold feed tie-in, both ways, potable | 52 |   |   |   |   |
| Measured lengths, no allowance for waste. |   |   |   |   |   |   |

## ACT-2604\_drawings\_ST-1\_ST-2.pdf

[Open the file](output/ACT-2604_drawings_ST-1_ST-2.pdf) · PDF, 1.7 MB

2 drawn or scanned pages (1,764 KB).

## ACT-2604\_ST-1\_roof\_layout.dxf

[Open the file](output/ACT-2604_ST-1_roof_layout.dxf) · CAD drawing (DXF), 285 KB

```
Drawing with 1,083 objects on the layers 0, Defpoints, S-GRID, S-JOIST, S-GIRDER, A-ROOF-EDGE, A-PARAPET, M-ROOF-EQPT, P-ROOF, P-PIPE-PEN, A-ADJ-BLDG, A-ANNO, A-DIMS, A-TITLE, ST-COLLECTOR, ST-TUBES, ST-RAIL, ST-STANDOFF, ST-PIPE-COLD, ST-PIPE-HOT, ST-PIPE-POT, ST-PIPE-SUPPORT, ST-VALVE, ST-LIMIT, ST-TEXT, ST-DIMS, ST-TITLE, ST-EQPT, ST-EXIST, ST-CTRL, ST-VPORT, ST-TABLE
Text in the drawing:
1
2
3
4
5
D
C
B
A
COOLER BUILDING (ROOF 8'-0" HIGHER THAN PROCESSING BLDG)
RTU-1
10'-0" x 7'-0" x 60" HIGH
RTU-2
10'-0" x 7'-0" x 60" HIGH
CU-1 / CU-2
COOLER CONDENSERS
12'-0" x 4'-0" x 48" HIGH
EF-1
CUT ROOM EXHAUST
3'-0" SQ CURB, 36" HIGH
ROOF HATCH
3'-0" x 4'-0"
GUARDRAIL
TO 42"
VTR-1
4" VENT, 24" HIGH
VTR-2
3" VENT, 24" HIGH
RD-1
RD-2
RD-3
RD-4
PIPE PENETRATION
2 SLEEVES, DOWN TO MECH ROOM
NOTES
1. PLAN NORTH = TRUE NORTH (CHECKED ON SITE).
2. WHITE TPO ROOF, 2022. LEVEL DECK. CRICKETS AT
    DRAINS ONLY, TREAT FIELD AS LEVEL.
3. BAR JOISTS RUN NORTH-SOUTH AT 5'-0" O.C., LINED
    UP WITH GRIDS 1 TO 5. SHOWN DASHED.
4. PARAPET 18" HIGH ON SOUTH, EAST AND WEST.
    COOLER BUILDING WALL ON NORTH.
5. TOP OF MEMBRANE IS 16'-6" ABOVE MECH ROOM
    FLOOR.
6. ALL EQUIPMENT HEIGHTS ARE ABOVE MEMBRANE.
7. NOTHING ELSE SHADES THE ROOF. OPEN LOT SOUTH.
LOCATIONS OFF GRID 1 / GRID D (TO CENTER)
ITEM
EAST OF 1
NORTH OF D
RTU-1
13'-0"
33'-6"
RTU-2
88'-0"
33'-6"
CU-1/CU-2
88'-0"
54'-0"
EF-1
45'-6"
37'-6"
ROOF HATCH
71'-6"
10'-0"
VTR-1
52'-0"
20'-0"
VTR-2
38'-0"
56'-0"
RD-1
12'-6"
16'-0"
RD-2
62'-6"
20'-0"
RD-3
12'-6"
56'-0"
RD-4
87'-6"
65'-0"
PIPE PEN.
70'-0"
54'-0"
N
PRYOR GAP MECHANICAL
LOCKWOOD, MONTANA

EMERALD HILLS CUSTOM MEATS
PROCESSING BUILDING
EXISTING ROOF PLAN

FIELD MEASURED: J. ROMERO   1/8/2026
PGM JOB 25-118     SHEET: R-1     REV 0
SCALE: 1" = 10'-0" ON 11x17     UNITS: INCHES
DRIFT STRIP, 12'-0" FROM GRID A: NO COLLECTORS, STANDOFFS OR PIPE
NO COLLECTORS IN THIS BAY
(MEAT RAIL BELOW)
NO COLLECTORS IN THIS BAY
(MEAT RAIL BELOW)
6'-0" ROOF EDGE CLEARANCE
3'-0" CLEAR
3'-0" CLEAR
C-1
C-2
C-3
C-4
C-5
1
2
3
4
5
6
7
8
ROW 1: BANK 1
5 x HP-30 AT 45°, TRUE SOUTH
C-6
C-7
C-8
C-9
C-10
1
2
3
4
5
6
7
8
ROW 2: BANK 2
5 x HP-30 AT 45°, TRUE SOUTH
C-11
C-12
C-13
C-14
C-15
1
2
3
4
5
6
7
8
ROW 3: BANK 3
5 x HP-30 AT 45°, TRUE SOUTH
1-1/4" COLD MAIN TO ARRAY
1" COLD
3/4" COLD
1" HOT
3/4" HOT
AV-1, BV-1
AV-2, BV-2
AV-3, BV-3, S1
1-1/4" HOT
COLD
COLD MAIN
1'-10" E OF GRID 2
ARRAY, PIPING AND DIMENSIONS ON ST- LAYERS: ALKALI CREEK THERMAL, ACT-2604, SHEET ST-1, REV 0, 1/13/2026
```
