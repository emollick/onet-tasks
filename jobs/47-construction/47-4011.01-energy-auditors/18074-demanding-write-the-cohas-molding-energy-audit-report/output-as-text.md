# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPM\_audit\_workbook.xlsx

[Open the file](output/CPM_audit_workbook.xlsx) · Excel workbook, 535 KB

**Sheet: Guide**

| Cohas Precision Molding: audit workbook |   |
|---|---|
| PBC job 26-031. Goes with the final audit report. Replaces the measure workbook, rev 3, April 16, 2026. |   |
| How to follow a number |   |
| 1. Start at Report figures | Find the figure. The last column gives the cell it comes from. |
| 2. Go to that cell | It is a formula. Trace it back; every chain ends at a blue typed value on Inputs, Utility, Air log, Leak tags, Compressors, Weather, or a fixture or press count on an EEM sheet. |
| 3. Change a blue value | Everything downstream recalculates, including the checks at the foot of Summary. |
| Order of calculation |   |
| Compressed air | Air log gives the flow bins. Air system works EEM-1, then EEM-3, then EEM-2 on the same bins, so each takes credit only for what the one before it left. |
| Lighting and jackets | Savings are counted net of the gas that replaces their heat (Heating penalty). |
| Heat recovery | Uses the new compressor's power, production hours only, and the warehouse heat need after LED. |
| Dollars | kWh at \$0.1168. kW at \$14.20 a month for 12 months, only where every monthly peak drops. Gas at \$1.18 a therm. The 14.7 cent average is not used. |
| Incentive | Lower of \$0.20 per kWh and 35% of installed cost, measure by measure. Zero for leak repair, for gas, and for anything that pays back in under a year without it. |
| Sheets |   |
| Summary | Recommended project, what was left out, and checks |
| Report figures | Index of figures used in the report |
| Inputs | All shared inputs with sources |
| Utility, End use | Twelve months of bills and the end-use balance |
| Air log, Leak tags, Compressors, Weather | Source data |
| Air system | Compressed air model |
| EEM-1 to EEM-7 | One sheet for each measure |
| Heating penalty | Extra gas from EEM-6 and EEM-7 |
| Service limit | Presses 27 and 28 against the 1,150 kW limit |
| April to now | Steps from the April memo to this report |
| Sensitivity | How far savings can fall; what-if cases; Section 179D |
| Assumptions we made that are not in a quote, bill or log |   |
| Saturday air | 26 Saturdays of 5 hours, from the site interview and the March 14 log. |
| Jackets | 20% cut in barrel heater power. |
| Booster fan | 90% motor efficiency; adds to the monthly peak October to May. |
| Compressor choice by flow, option A | C-1 runs alone up to 455 acfm. Above that the HV-75 runs at 80 acfm or more and C-1 takes the rest. |
| Peak kW for compressors | Average production power. July peak was at 2:30 pm on a weekday, when flow runs about 3% above the average. |
| Color |   |
| Blue | Typed value |
| Black | Formula |

**Sheet: Summary**

| The recommended project |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Measures worked in the order shown, so nothing is counted twice. Prices are the per-kWh, demand and gas rates on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |
| No. | Measure | kWh/yr | Peak kW | Therms/yr | Savings (\$/yr) | Installed cost | Incentive | Net cost | Payback after incentive (yr) | Four-year rule |
| EEM-1 | Repair 41 air leaks | 56279.6 | 6.4246 | 0 | 7668.22 | 14850 | 0 | 14850 | 1.9366 | Yes |
| EEM-3 | Shut off air when plant is down, with sprinkler compressor | 169219 | 0 | 0 | 19764.8 | 14250 | 0 | 14250 | 0.721 | Yes |
| EEM-2 | 150 hp variable-speed compressor and sequencer | 370593 | 61.1623 | 0 | 53707.3 | 139800 | 48930 | 90870 | 1.6919 | Yes |
| EEM-6 | LED lighting: press hall, warehouse, tool room and QC | 343032 | 57.172 | -4789.63 | 44156.5 | 138300 | 48405 | 89895 | 2.0358 | Yes |
| EEM-4 | Compressor heat to warehouse | -4412.59 | 0 | 8791.06 | 9716.81 | 26500 | 0 | 26500 | 2.7272 | Yes |
| EEM-7 | Barrel jackets, 26 presses | 173070 | 28.845 | -1771.54 | 23039.3 | 46800 | 16380 | 30420 | 1.3204 | Yes |
|   | Recommended project | 1,107,781.01 | 153.604 | 2229.88 | 158053 | 380500 | 113715 | 266785 | 1.6879 | All pass |
|   | Savings as share of energy bill |   |   |   | 0.1721 |   |   |   |   |   |
|   | Electricity saved as share of billed kWh |   |   |   | 0.1875 |   |   |   |   |   |
|   | FY27 set-aside |   |   |   |   | 450000 |   |   |   |   |
|   | Left in the set-aside |   |   |   |   | 69500 |   |   |   |   |
|   | Net kW in winter, after the booster fan |   | 152.361 |   |   |   |   |   |   |   |
| Not recommended |   |   |   |   |   |   |   |   |   |   |
| EEM-5 | Winter free cooling, dry cooler, loop at 48 F | 105802 | 0 | 0 | 12357.6 | 96000 | 21160.3 | 74839.7 | 6.0562 | No |
| EEM-6 | Office lighting | 8112 | 3.12 | 0 | 1479.13 | 18700 | 1622.4 | 17077.6 | 11.5457 | No |
| EEM-6 | Exterior lighting | 14026.6 | 0 | 0 | 1638.31 | 11300 | 2805.32 | 8494.68 | 5.185 | No |
| EEM-2 | 75 hp compressor (option A), in place of the 150 hp | 281796 | 46.0052 | 0 | 40753 | 98600 | 34510 | 64090 | 1.5726 | Yes |
| Checks |   |   |   |   |   |   |   |   |   |   |
|   | Production hours in Weather match the input | OK |   |   |   |   |   |   |   |   |
|   | Flow bins cover all logged production hours | OK |   |   |   |   |   |   |   |   |
|   | Air model within 1% of logged production kW | OK |   |   |   |   |   |   |   |   |
|   | Air model within 1% of logged plant-down kW | OK |   |   |   |   |   |   |   |   |
|   | Demand ratchet does not bind | OK |   |   |   |   |   |   |   |   |
|   | New compressor can carry the highest logged flow | OK |   |   |   |   |   |   |   |   |
|   | Every recommended item meets the four-year rule | OK |   |   |   |   |   |   |   |   |
|   | Project is inside the set-aside | OK |   |   |   |   |   |   |   |   |
|   | Highest monthly bill kW equals the utility letter | OK |   |   |   |   |   |   |   |   |
| kWh claimed for the incentive |   |   |   |   |   |   |   |   |   |   |
| No. | Measure | kWh/yr |   |   | 85% of claim |   | Incentive |   |   |   |
| EEM-2 | 150 hp variable-speed compressor and sequencer | 370593 |   |   | 315004 |   | 48930 |   |   |   |
| EEM-6 | LED lighting: press hall, warehouse, tool room and QC | 343032 |   |   | 291577 |   | 48405 |   |   |   |
| EEM-7 | Barrel jackets, 26 presses | 173070 |   |   | 147110 |   | 16380 |   |   |   |
|   | Total | 886695 |   |   |   |   | 113715 |   |   |   |

**Sheet: Report figures**

| Where each number in the report comes from |   |   |   |   |
|---|---|---|---|---|
| The report quotes these values, rounded. Column D is live; column E is the cell it is read from. |   |   |   |   |
| Key | Report section | Figure | Value | Cell |
| kwhbill | 2 | Electricity billed, kWh | 5907900 | Utility!B17 |
| thbill | 2 | Gas billed, therms | 39578 | Utility!F17 |
| bill | 2 | Energy bill | 918342 | Utility!E19 |
| ebill | 2 | Electric bill | 869624 | Utility!E17 |
| gbill | 2 | Gas bill | 48718 | Utility!G17 |
| avg | 2 | Average cost per kWh | 0.1472 | Utility!E20 |
| demshare | 2 | Demand share of electric bill | 0.2034 | Utility!E22 |
| kwhsf | 2 | kWh per sq ft | 50.0669 | Utility!E24 |
| eu\_presses | 2 | Molding presses (motors and barrel heaters), kWh | 2880000 | 'End use'!B5 |
| eu\_air | 2 | Compressed air, kWh | 1,136,064.95 | 'End use'!B6 |
| eu\_chiller | 2 | Process chiller, kWh | 445880 | 'End use'!B7 |
| eu\_pumps | 2 | Chilled water pumps, kWh | 132000 | 'End use'!B8 |
| eu\_light | 2 | Lighting, kWh | 566879 | 'End use'!B9 |
| eu\_dryers | 2 | Resin dryers, grinders, conveyors, kWh | 434600 | 'End use'!B10 |
| eu\_vent | 2 | Ventilation, office cooling, unit heater fans, kWh | 249100 | 'End use'!B11 |
| eu\_na | 2 | Not assigned, kWh | 63376.3 | 'End use'!B12 |
| gu\_wh | 2 | Gas: Warehouse, therms | 17576.6 | 'End use'!B18 |
| gu\_ph | 2 | Gas: Press hall and tool room, therms | 16501.4 | 'End use'!B19 |
| gu\_off | 2 | Gas: Office, therms | 4600 | 'End use'!B20 |
| gu\_hw | 2 | Gas: Hot water, therms | 900 | 'End use'!B21 |
| m1\_kwh | 4 | EEM-1: kWh saved | 56279.6 | 'EEM-1 Leaks'!B9 |
| m1\_kw | 4 | EEM-1: peak kW saved | 6.4246 | 'EEM-1 Leaks'!B10 |
| m1\_th | 4 | EEM-1: therms saved | 0 | 'EEM-1 Leaks'!B11 |
| m1\_de | 4 | EEM-1: saved on kWh | 6573.46 | 'EEM-1 Leaks'!B12 |
| m1\_dd | 4 | EEM-1: saved on demand | 1094.75 | 'EEM-1 Leaks'!B13 |
| m1\_dg | 4 | EEM-1: saved on gas | 0 | 'EEM-1 Leaks'!B14 |
| m1\_usd | 4 | EEM-1: savings per year | 7668.22 | 'EEM-1 Leaks'!B15 |
| m1\_cost | 4 | EEM-1: installed cost | 14850 | 'EEM-1 Leaks'!B16 |
| m1\_inc | 4 | EEM-1: incentive | 0 | 'EEM-1 Leaks'!B17 |
| m1\_net | 4 | EEM-1: net cost | 14850 | 'EEM-1 Leaks'!B18 |
| m1\_pb0 | 4 | EEM-1: payback without incentive | 1.9366 | 'EEM-1 Leaks'!B19 |
| m1\_pb | 4 | EEM-1: payback after incentive | 1.9366 | 'EEM-1 Leaks'!B20 |
| m2\_kwh | 4 | EEM-2: kWh saved | 370593 | 'EEM-2 Compressor'!B5 |
| m2\_kw | 4 | EEM-2: peak kW saved | 61.1623 | 'EEM-2 Compressor'!B6 |
| m2\_th | 4 | EEM-2: therms saved | 0 | 'EEM-2 Compressor'!B7 |
| m2\_de | 4 | EEM-2: saved on kWh | 43285.3 | 'EEM-2 Compressor'!B8 |
| m2\_dd | 4 | EEM-2: saved on demand | 10422.1 | 'EEM-2 Compressor'!B9 |
| m2\_dg | 4 | EEM-2: saved on gas | 0 | 'EEM-2 Compressor'!B10 |
| m2\_usd | 4 | EEM-2: savings per year | 53707.3 | 'EEM-2 Compressor'!B11 |
| m2\_cost | 4 | EEM-2: installed cost | 139800 | 'EEM-2 Compressor'!B12 |
| m2\_inc | 4 | EEM-2: incentive | 48930 | 'EEM-2 Compressor'!B13 |
| m2\_net | 4 | EEM-2: net cost | 90870 | 'EEM-2 Compressor'!B14 |
| m2\_pb0 | 4 | EEM-2: payback without incentive | 2.603 | 'EEM-2 Compressor'!B15 |
| m2\_pb | 4 | EEM-2: payback after incentive | 1.6919 | 'EEM-2 Compressor'!B16 |
| m2A\_kwh | 4 | EEM-2, option A: kWh saved | 281796 | 'EEM-2 Compressor'!B21 |
| m2A\_kw | 4 | EEM-2, option A: peak kW saved | 46.0052 | 'EEM-2 Compressor'!B22 |
| m2A\_th | 4 | EEM-2, option A: therms saved | 0 | 'EEM-2 Compressor'!B23 |
| m2A\_de | 4 | EEM-2, option A: saved on kWh | 32913.7 | 'EEM-2 Compressor'!B24 |
| m2A\_dd | 4 | EEM-2, option A: saved on demand | 7839.28 | 'EEM-2 Compressor'!B25 |
| m2A\_dg | 4 | EEM-2, option A: saved on gas | 0 | 'EEM-2 Compressor'!B26 |
| m2A\_usd | 4 | EEM-2, option A: savings per year | 40753 | 'EEM-2 Compressor'!B27 |
| m2A\_cost | 4 | EEM-2, option A: installed cost | 98600 | 'EEM-2 Compressor'!B28 |
| m2A\_inc | 4 | EEM-2, option A: incentive | 34510 | 'EEM-2 Compressor'!B29 |
| m2A\_net | 4 | EEM-2, option A: net cost | 64090 | 'EEM-2 Compressor'!B30 |
| m2A\_pb0 | 4 | EEM-2, option A: payback without incentive | 2.4195 | 'EEM-2 Compressor'!B31 |
| m2A\_pb | 4 | EEM-2, option A: payback after incentive | 1.5726 | 'EEM-2 Compressor'!B32 |
| m3\_kwh | 4 | EEM-3: kWh saved | 169219 | 'EEM-3 Shutoff'!B8 |

… (219 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every typed-in number that drives a result, with its source. Blue is typed, black is a formula. Change a blue cell and everything downstream moves. |   |   |   |
| Input | Value | Unit | Source |
| Operating calendar |   |   |   |
| Production hours | 6000 | h/yr | 24 h, Monday to Friday, 250 days. Site notes, March 2; checked against the Weather sheet |
| Plant-down hours | 2760 | h/yr | Weekends, holidays, week of July 4 (8,760 less 6,000) |
| Saturdays a year with a mold change that needs air | 26 | days | Site notes: "every second Saturday or so" |
| Hours of air on those Saturdays | 5 | h | Site notes: 6 am to about 11 am. The log for March 14 shows the same five hours |
| Energy prices |   |   |   |
| Electricity, all per-kWh charges | 0.1168 | \$/kWh | Invoices. Supply 0.0915 (fixed to December 2027) plus delivery 0.0253 |
| Electricity, demand | 14.2 | \$/kW-month | Invoices. On-peak weekdays 7 am to 8 pm |
| Demand ratchet | 0.8 | share | Billing kW is at least this share of the highest on-peak kW in the previous 11 months |
| Gas, per therm | 1.18 | \$/therm | Invoices. Commodity plus delivery |
| Electric customer charge | 223.1 | \$/month | Invoices |
| Gas customer charge | 168 | \$/month | Invoices |
| Tests and limits |   |   |   |
| FY27 energy set-aside, before incentives | 450000 | \$ | J. Estrada email, May 8 |
| Payback limit for each item, after incentives | 4 | years | J. Estrada email, May 8 |
| Incentive, per first-year kWh saved | 0.2 | \$/kWh | Merrimack River Power terms, section 2 |
| Incentive, cap as share of installed cost | 0.35 | share | Merrimack River Power terms, section 2 |
| No incentive if payback without it is under | 1 | years | Merrimack River Power terms, section 3 |
| Electric service limit, any month | 1150 | kW | Utility letter, February 11, 2026 |
| Highest 30-minute demand, July 22, 2025, 2:30 pm | 1118 | kW | Utility letter, February 11, 2026 |
| Added peak for each new press, with dryers, chilled water and air | 120 | kW | R. Hawkins email, May 11 |
| Compressed air |   |   |   |
| C-1 and C-2, full-load power, each | 87 | kW | Derryfield data sheet; checked on site for ten minutes at full load |
| C-1 and C-2, full-load flow, each | 455 | acfm | Derryfield data sheet; checked on site |
| Share of full-load power drawn at zero flow (inlet modulation) | 0.7 | share | P. Lewis. Fits the March log in production and with the plant down (see Air system) |
| Plant-down flow found | 172 | acfm | March log, March 7, 8, 14 and 15. Nearly all leakage |
| Heating |   |   |   |
| Heat in one kWh | 3412 | Btu/kWh | Constant |
| Unit heater efficiency | 0.8 | share | Combustion tests on UH-3 and UH-9 (82%, 81%) less jacket loss |
| Warehouse heat loss | 14000 | Btu/h per F | A. Bishop. Fitted to winter gas |
| Warehouse heaters come on below | 55 | F outdoors | Site notes. Production or not |
| Press hall and tool room heaters come on in production below | 32 | F outdoors | Site notes |
| Share of compressor power recoverable as warm air | 0.75 | share | A. Bishop, EEM-4 sheet |
| Booster fan in the warehouse duct | 1.5 | hp | Merritt Sheet Metal quote 4471 |
| Booster fan input | 1.2433 | kW | 1.5 hp at 90% motor efficiency (our assumption) |
| Months a year the booster fan adds to the monthly peak | 8 | months | October to May (our assumption) |
| Process cooling |   |   |   |
| Process cooling load in production | 88 | tons | Flow and temperature rise. Steady |
| Chiller at or below 40 F outdoors | 0.72 | kW/ton | March log |
| Added per F above 40 F | 0.0096 | kW/ton | March log |
| Dry cooler fans and added pump | 12 | kW | Bow Mechanical quote |
| Dry cooler and plate exchanger approach | 10 | F | Bow Mechanical quote |
| Warmest loop supply the lens cell can take | 48 | F | A. Schultz interview, March 17. Presses 14, 15 and 16 |
| Loop supply today | 46 | F | Site notes |
| Barrel jackets |   |   |   |
| Cut in barrel heater power from jackets | 0.2 | share | P. Lewis. An estimate, not measured here; see Sensitivity |
| Quoted prices |   |   |   |
| Leak repair, 41 Class A tags | 14850 | \$ | Derryfield D26-0422, item 1 |
| Compressor option A, 75 hp variable speed | 98600 | \$ | Derryfield D26-0417, option A |
| Compressor option B, 150 hp variable speed | 139800 | \$ | Derryfield D26-0417, option B |
| Timer, header valve and override | 9400 | \$ | Derryfield D26-0422, item 2 |
| Air compressor for dry sprinkler SPK-2 | 4850 | \$ | Rimmon report RS-25-2207, recommendation 3 |
| Warehouse duct, fan and dampers | 26500 | \$ | Merritt Sheet Metal 4471 |
| Dry cooler package | 96000 | \$ | Bow Mechanical BMS-26-118 |
| Free-cooling coil bought with a new chiller, low | 38000 | \$ | Bow Mechanical BMS-26-118 |
| Free-cooling coil bought with a new chiller, high | 45000 | \$ | Bow Mechanical BMS-26-118 |
| Barrel jackets, 26 presses | 46800 | \$ | Thermal Wrap TW-9025 |

… (1 more rows in the original file)

**Sheet: Utility**

| Electric and gas, April 2025 to March 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the twelve invoices for each account. The right-hand columns show the demand bill with the recommended project in place. |   |   |   |   |   |   |   |   |   |   |
| Month | kWh | On-peak kW (metered) | Billing kW | Electric \$ | Therms | Gas \$ | Metered kW after project | Billing kW after project | Demand \$ saved | 80% ratchet floor (kW) |
| 2025-04-01 | 504900 | 1008 | 1008 | 73509 | 3817 | 4672.06 | 854.396 | 854.396 | 2181.18 | 771.517 |
| 2025-05-01 | 498200 | 1049 | 1049 | 73308.7 | 810 | 1123.8 | 895.396 | 895.396 | 2181.18 | 771.517 |
| 2025-06-01 | 484100 | 1096 | 1096 | 72329.2 | 570 | 840.6 | 942.396 | 942.396 | 2181.18 | 771.517 |
| 2025-07-01 | 472100 | 1118 | 1118 | 71240 | 125 | 315.5 | 964.396 | 964.396 | 2181.18 | 771.517 |
| 2025-08-01 | 513800 | 1109 | 1109 | 75982.7 | 249 | 461.82 | 955.396 | 955.396 | 2181.18 | 771.517 |
| 2025-09-01 | 504300 | 1081 | 1081 | 74475.5 | 426 | 670.68 | 927.396 | 927.396 | 2181.18 | 771.517 |
| 2025-10-01 | 530800 | 1031 | 1031 | 76860.7 | 1664 | 2131.52 | 877.396 | 877.396 | 2181.18 | 771.517 |
| 2025-11-01 | 430200 | 1002 | 1002 | 64698.9 | 3237 | 3987.66 | 848.396 | 848.396 | 2181.18 | 771.517 |
| 2025-12-01 | 510300 | 991 | 991 | 73898.3 | 6703 | 8077.54 | 837.396 | 837.396 | 2181.18 | 771.517 |
| 2026-01-01 | 507900 | 987 | 987 | 73561.2 | 7701 | 9255.18 | 833.396 | 833.396 | 2181.18 | 771.517 |
| 2026-02-01 | 460900 | 990 | 990 | 68114.2 | 7169 | 8627.42 | 836.396 | 836.396 | 2181.18 | 771.517 |
| 2026-03-01 | 490400 | 996 | 996 | 71645 | 7107 | 8554.26 | 842.396 | 842.396 | 2181.18 | 771.517 |
| Total | 5907900 |   |   | 869624 | 39578 | 48718 |   |   | 26174.1 |   |
| Electricity and gas together |   |   |   | 918342 |   |   |   |   |   |   |
| Average cost of electricity |   |   |   | 0.1472 | \$/kWh. Total dollars over total kWh. Includes demand and fixed charges that a kWh saved at night or on a weekend does not avoid |   |   |   |   |   |
| Highest monthly peak |   |   |   | 1118 |   |   |   |   |   |   |
| Demand share of electric bill |   |   |   | 0.2034 |   |   |   |   |   |   |
| Check: ratchet does not bind, so a steady kW cut saves 12 x \$14.20 |   |   |   |   |   |   |   |   | 0 | should be 0 |
| kWh per sq ft (118,000 sq ft) |   |   |   | 50.0669 |   |   |   |   |   |   |

**Sheet: End use**

| Annual end-use balance |   |   |   |
|---|---|---|---|
| Logged loads and run hours set against the billed year. From the field workbook; compressed air, lighting and warehouse heat are live. |   |   |   |
| Electricity | kWh | Share | Source |
| Molding presses (motors and barrel heaters) | 2880000 | 0.4875 | Clamp readings on 11 presses, scaled by tonnage and run hours |
| Compressed air | 1,136,064.95 | 0.1923 | March log |
| Process chiller | 445880 | 0.0755 | March log, extended by outdoor temperature |
| Chilled water pumps | 132000 | 0.0223 | Spot kW |
| Lighting | 566879 | 0.096 | Fixture count |
| Resin dryers, grinders, conveyors | 434600 | 0.0736 | Spot kW and interview |
| Ventilation, office cooling, unit heater fans | 249100 | 0.0422 | Nameplate and run hours |
| Not assigned | 63376.3 | 0.0107 |   |
| Billed | 5907900 | 1 |   |
| Gas | Therms | Share | Source |
| Warehouse unit heaters | 17576.6 | 0.4441 | Bin model, EEM-4 |
| Press hall and tool room unit heaters | 16501.4 | 0.4169 | By difference |
| Office rooftop units | 4600 | 0.1162 | Nameplate and degree days |
| Hot water | 900 | 0.0227 | Summer gas use |
| Billed | 39578 | 1 |   |

**Sheet: Air log**

| Five-minute log, March 2 to 15, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| True power on each compressor and the chiller, header flow after the dryer, header pressure and outdoor temperature. |   |   |   |   |   |   |   |   |
| Time | C-1 kW | C-2 kW | Header flow (acfm) | Header psig | Chiller kW | OAT (F) | Production (1/0) | C-1 + C-2 kW |
| 2026-03-02 | 77.8 | 78.6 | 595 | 113.8 | 66 | 21.5 | 1 | 156.4 |
| 2026-03-02 00:05 | 77 | 79.6 | 599 | 114.5 | 61.2 | 21.9 | 1 | 156.6 |
| 2026-03-02 00:10 | 77.4 | 78.2 | 594 | 114 | 63.7 | 20.7 | 1 | 155.6 |
| 2026-03-02 00:15 | 78.1 | 76.6 | 592 | 113.1 | 63.7 | 21.6 | 1 | 154.7 |
| 2026-03-02 00:20 | 78.4 | 77.9 | 598 | 111.7 | 63.2 | 22.1 | 1 | 156.3 |
| 2026-03-02 00:25 | 77.5 | 78.1 | 595 | 111.5 | 61.9 | 21 | 1 | 155.6 |
| 2026-03-02 00:30 | 76.4 | 78.2 | 591 | 112.8 | 66 | 20.9 | 1 | 154.6 |
| 2026-03-02 00:35 | 76.8 | 77.8 | 589 | 114.2 | 61.2 | 20 | 1 | 154.6 |
| 2026-03-02 00:40 | 77.3 | 77.5 | 596 | 112.3 | 64.5 | 20.3 | 1 | 154.8 |
| 2026-03-02 00:45 | 78 | 79 | 599 | 113.3 | 61.8 | 21 | 1 | 157 |
| 2026-03-02 00:50 | 77.4 | 78.6 | 599 | 115 | 61.8 | 21 | 1 | 156 |
| 2026-03-02 00:55 | 77.3 | 78.8 | 603 | 114 | 62.5 | 21.1 | 1 | 156.1 |
| 2026-03-02 01:00 | 77.7 | 78.4 | 607 | 114.3 | 64.5 | 19.9 | 1 | 156.1 |
| 2026-03-02 01:05 | 79.2 | 78.2 | 609 | 113.2 | 60.1 | 21.2 | 1 | 157.4 |
| 2026-03-02 01:10 | 78.4 | 79.6 | 629 | 112.6 | 65.3 | 20.1 | 1 | 158 |
| 2026-03-02 01:15 | 78.4 | 78.8 | 624 | 112.9 | 65.7 | 20.4 | 1 | 157.2 |
| 2026-03-02 01:20 | 77.8 | 78.6 | 610 | 113 | 66 | 19.3 | 1 | 156.4 |
| 2026-03-02 01:25 | 78.4 | 78.2 | 612 | 113.2 | 58.9 | 19.7 | 1 | 156.6 |
| 2026-03-02 01:30 | 79.4 | 77.5 | 611 | 112.3 | 65.2 | 19.9 | 1 | 156.9 |
| 2026-03-02 01:35 | 77.6 | 79.4 | 619 | 112.4 | 61.4 | 20.7 | 1 | 157 |
| 2026-03-02 01:40 | 79.1 | 79.9 | 632 | 111.3 | 62.4 | 18.9 | 1 | 159 |
| 2026-03-02 01:45 | 78.8 | 78.5 | 618 | 114 | 64.9 | 20 | 1 | 157.3 |
| 2026-03-02 01:50 | 77.8 | 78.1 | 611 | 112.3 | 60.1 | 19.5 | 1 | 155.9 |
| 2026-03-02 01:55 | 78.7 | 77.4 | 607 | 112.9 | 58.1 | 20.1 | 1 | 156.1 |
| 2026-03-02 02:00 | 79.2 | 78.5 | 597 | 113.2 | 60.5 | 19.3 | 1 | 157.7 |
| 2026-03-02 02:05 | 77.9 | 77.5 | 599 | 114.1 | 63.8 | 19.7 | 1 | 155.4 |
| 2026-03-02 02:10 | 79 | 78.4 | 601 | 112.8 | 63.8 | 20.2 | 1 | 157.4 |
| 2026-03-02 02:15 | 78.4 | 78.1 | 612 | 112.1 | 62.1 | 18.9 | 1 | 156.5 |
| 2026-03-02 02:20 | 78.8 | 78 | 615 | 112.3 | 61.4 | 18.9 | 1 | 156.8 |
| 2026-03-02 02:25 | 78.2 | 78.7 | 617 | 109.6 | 66.7 | 19.6 | 1 | 156.9 |
| 2026-03-02 02:30 | 78 | 77.9 | 611 | 113 | 64.2 | 19.2 | 1 | 155.9 |
| 2026-03-02 02:35 | 78.6 | 79.4 | 626 | 110.6 | 66.7 | 18.8 | 1 | 158 |
| 2026-03-02 02:40 | 79.3 | 78.9 | 621 | 113.2 | 64.6 | 19.2 | 1 | 158.2 |
| 2026-03-02 02:45 | 78.5 | 78.6 | 613 | 113.5 | 63.8 | 18.4 | 1 | 157.1 |
| 2026-03-02 02:50 | 79.4 | 78.4 | 617 | 113.6 | 63.6 | 19.1 | 1 | 157.8 |
| 2026-03-02 02:55 | 77.9 | 79.1 | 607 | 111.9 | 61.9 | 18.8 | 1 | 157 |
| 2026-03-02 03:00 | 78.1 | 78 | 587 | 112.4 | 61.1 | 19.2 | 1 | 156.1 |
| 2026-03-02 03:05 | 78.6 | 77.4 | 597 | 113 | 59.8 | 19 | 1 | 156 |
| 2026-03-02 03:10 | 78.9 | 77.9 | 596 | 112 | 63.3 | 17.9 | 1 | 156.8 |
| 2026-03-02 03:15 | 78.6 | 78.2 | 605 | 112.4 | 61.3 | 18.8 | 1 | 156.8 |
| 2026-03-02 03:20 | 80.2 | 78.8 | 611 | 114.4 | 62.2 | 19.5 | 1 | 159 |
| 2026-03-02 03:25 | 77.5 | 78.2 | 605 | 112.9 | 59.2 | 19.1 | 1 | 155.7 |
| 2026-03-02 03:30 | 77.9 | 78.4 | 616 | 113 | 67.1 | 18.7 | 1 | 156.3 |
| 2026-03-02 03:35 | 78.2 | 79.2 | 617 | 112.8 | 58.8 | 19.4 | 1 | 157.4 |
| 2026-03-02 03:40 | 79.9 | 78.7 | 637 | 112.6 | 62.8 | 19.6 | 1 | 158.6 |
| 2026-03-02 03:45 | 78.7 | 78.7 | 631 | 111 | 64 | 18.7 | 1 | 157.4 |
| 2026-03-02 03:50 | 78.9 | 77.4 | 629 | 113.3 | 62.2 | 18.9 | 1 | 156.3 |
| 2026-03-02 03:55 | 78.4 | 78.8 | 631 | 113.3 | 64.3 | 19.8 | 1 | 157.2 |
| 2026-03-02 04:00 | 79.7 | 78.1 | 619 | 112.1 | 63.6 | 18.8 | 1 | 157.8 |
| 2026-03-02 04:05 | 78.8 | 78.7 | 627 | 114.1 | 67.3 | 20 | 1 | 157.5 |
| 2026-03-02 04:10 | 78.7 | 79.3 | 619 | 114.8 | 59.2 | 19.6 | 1 | 158 |
| 2026-03-02 04:15 | 78.2 | 78.7 | 613 | 111.8 | 66 | 18 | 1 | 156.9 |
| 2026-03-02 04:20 | 79.2 | 77.9 | 605 | 112.3 | 64.2 | 19.6 | 1 | 157.1 |
| 2026-03-02 04:25 | 79.1 | 79 | 606 | 112.3 | 64.2 | 19.7 | 1 | 158.1 |
| 2026-03-02 04:30 | 78 | 79.4 | 603 | 115 | 65.2 | 19.7 | 1 | 157.4 |
| 2026-03-02 04:35 | 79.2 | 79.1 | 605 | 112.9 | 63.5 | 20.7 | 1 | 158.3 |
| 2026-03-02 04:40 | 79 | 78.6 | 607 | 112.4 | 65.7 | 19.7 | 1 | 157.6 |

… (3,975 more rows in the original file)

**Sheet: Leak tags**

| Ultrasonic leak survey, March 14 and 15, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| P. Lewis, plant down. Flow is estimated from the dB reading at 12 in. and line pressure. |   |   |   |   |   |   |
| Class A: can be fixed with the line running or on a weekend. Quoted. |   |   |   | 112 | 41 | acfm, tags |
| Class B: press must be down, locked out and guards pulled. Not quoted. |   |   |   | 37 | 16 | acfm, tags |
| All tags |   |   |   | 149 | 57 | acfm, tags |
| Plant-down flow by meter |   |   |   | 172 |   |   |
| Left after Class A repair, plant down |   |   |   | 60 |   | acfm |
| Tag | Location | Component | dB at 12 in. | Est. flow (acfm) | Class | Remark |
| L-001 | Press 25 | Drain valve stuck open | 61 | 4.5 | A |   |
| L-002 | Press 25 | Threaded union | 54 | 1.5 | A |   |
| L-003 | Press 25 | Cylinder rod seal | 51 | 1 | A |   |
| L-004 | Press 9 | FRL bowl seal | 49 | 1 | A |   |
| L-005 | Press 9 | Push-in fitting | 55 | 2 | A | Hose is perished, replace |
| L-006 | Compressor room | Threaded union | 47 | 0.5 | A |   |
| L-007 | Press 18 | FRL bowl seal | 56 | 2 | A |   |
| L-008 | Press 2 | FRL bowl seal | 58 | 2 | B | Under clamp end, behind guarding |
| L-009 | Dock | Quick coupler | 56 | 2 | A |   |
| L-010 | Press 5 | FRL bowl seal | 60 | 4 | A |   |
| L-011 | Press 12 | Air knife valve | 49 | 1 | A |   |
| L-012 | Press 5 | FRL bowl seal | 54 | 1.5 | B | Inside press enclosure |
| L-013 | Assembly bench | Regulator relief | 61 | 3.5 | A |   |
| L-014 | Press 21 | Regulator relief | 61 | 3.5 | B | Behind guarding |
| L-015 | Press 20 | Ball valve packing | 52 | 1 | B | Inside press enclosure |
| L-016 | Press 22 | FRL bowl seal | 65 | 4.5 | A |   |
| L-017 | Press 2 | Air knife valve | 49 | 1 | B | Under clamp end, behind guarding |
| L-018 | Press 21 | Hose barb | 54 | 1.5 | A |   |
| L-019 | Press 22 | Drain valve stuck open | 50 | 0.5 | A |   |
| L-020 | Press 14 | Threaded union | 53 | 1 | B | Inside press enclosure |
| L-021 | Press 20 | Solenoid exhaust port | 62 | 4.5 | A |   |
| L-022 | Press 17 | Push-in fitting | 60 | 2.5 | A |   |
| L-023 | Press 2 | FRL bowl seal | 48 | 0.5 | A |   |
| L-024 | Press 20 | Threaded union | 69 | 7.5 | B | Behind guarding |
| L-025 | Press 22 | FRL bowl seal | 54 | 2 | B | Under clamp end, behind guarding |
| L-026 | Press 11 | Threaded union | 54 | 1 | A |   |
| L-027 | Press 4 | Regulator relief | 52 | 1.5 | B | Behind guarding |
| L-028 | Press 22 | Hose barb | 64 | 7.5 | A |   |
| L-029 | Press 6 | Threaded union | 65 | 6.5 | A |   |
| L-030 | Compressor room | Drain valve stuck open | 57 | 2 | A | Tag zip-tied to drop |
| L-031 | Dock | Solenoid exhaust port | 57 | 2.5 | A |   |
| L-032 | Press 11 | Regulator relief | 48 | 0.5 | A |   |
| L-033 | Press 21 | Quick coupler | 53 | 1 | A |   |
| L-034 | Press 20 | Air knife valve | 56 | 2 | A |   |
| L-035 | Press 18 | FRL bowl seal | 58 | 2.5 | B | Inside press enclosure |
| L-036 | Press 8 | Regulator relief | 55 | 2 | B | Behind guarding |
| L-037 | Press 11 | Threaded union | 58 | 2 | B | Under clamp end, behind guarding |
| L-038 | Press 21 | Regulator relief | 61 | 4 | A |   |
| L-039 | Press 12 | Threaded union | 54 | 1.5 | A |   |
| L-040 | Press 21 | Push-in fitting | 47 | 0.5 | B | Inside press enclosure |
| L-041 | Press 6 | Ball valve packing | 65 | 5.5 | A | Audible from aisle |
| L-042 | Press 6 | Regulator relief | 60 | 3.5 | A |   |
| L-043 | Grinder room | Hose barb | 72 | 14 | A |   |
| L-044 | Press 16 | Ball valve packing | 59 | 3.5 | B | Behind guarding |
| L-045 | Press 19 | FRL bowl seal | 62 | 4 | A |   |
| L-046 | Press 7 | Hose barb | 63 | 3.5 | A |   |
| L-047 | Packing line | Push-in fitting | 61 | 3 | A |   |
| L-048 | Press 3 | FRL bowl seal | 55 | 1.5 | A |   |
| L-049 | Press 21 | Hose barb | 56 | 2 | A |   |
| L-050 | Press 11 | Hose barb | 57 | 2 | A |   |
| L-051 | Press 17 | Cylinder rod seal | 51 | 1.5 | A |   |
| L-052 | Press 1 | Ball valve packing | 63 | 4 | B | Behind guarding |

… (5 more rows in the original file)

**Sheet: Compressors**

| Compressor performance data |   |   |   |   |   |
|---|---|---|---|---|---|
| Derryfield proposal D26-0417. Package input power at 110 psig header, fan and drive losses included. Power between points is straight-line interpolation. |   |   |   |   |   |
| HV-75 (option A) |   |   | HV-150 (option B) |   |   |
| Flow (acfm) | Input (kW) | kW per 100 acfm | Flow (acfm) | Input (kW) | kW per 100 acfm |
| 80 | 20 | 25 | 165 | 36.5 | 22.1212 |
| 150 | 30.6 | 20.4 | 250 | 48.6 | 19.44 |
| 200 | 39 | 19.5 | 350 | 64 | 18.2857 |
| 250 | 48.2 | 19.28 | 450 | 80.6 | 17.9111 |
| 300 | 57.9 | 19.3 | 550 | 98.5 | 17.9091 |
| 350 | 69 | 19.7143 | 650 | 119 | 18.3077 |
|   |   |   | 705 | 132 | 18.7234 |
| First row for each machine is minimum speed. Last row is maximum speed. Below minimum speed the machine unloads and stops. |   |   |   |   |   |

**Sheet: Air system**

| Compressed air: one system, worked in order |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Leaks first, then the shutoff, then the new compressor. Each measure is credited only with what is left after the one before it. |   |   |   |   |   |   |   |   |   |   |   |   |
| How the existing compressors respond to flow |   |   |   |   |   |   |   |   |   |   |   |   |
| Power of one machine at zero flow |   |   |   | 60.9 | kW |   |   |   |   |   |   |   |
| Added power per acfm |   |   |   | 0.0574 | kW/acfm. On inlet modulation, less air saves little power |   |   |   |   |   |   |   |
| Class A leakage to be repaired |   |   |   | 112 | acfm, from Leak tags |   |   |   |   |   |   |   |
| Smallest flow the HV-75 can run at |   |   |   | 80 | acfm |   |   |   |   |   |   |   |
| Production hours by flow |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow bin (acfm) | From | To | Mean flow (acfm) | Share of time | Hours/yr | 1. As found (kW) | 2. Leaks fixed (kW) | Flow, leaks fixed (acfm) | 3. Option B: HV-150 (kW) | Option A: C-1 flow (acfm) | Option A: HV-75 flow (acfm) | Option A: total (kW) |
| 500 to 519 | 500 | 520 | 512.2 | 0.0017 | 10.4167 | 151.181 | 144.756 | 400.2 | 72.3332 | 400.2 | 0 | 83.8565 |
| 520 to 539 | 520 | 540 | 531 | 0.0049 | 29.1667 | 152.26 | 145.835 | 419 | 75.454 | 419 | 0 | 84.9349 |
| 540 to 559 | 540 | 560 | 552.472 | 0.0316 | 189.583 | 153.491 | 147.067 | 440.473 | 79.0184 | 440.473 | 0 | 86.1667 |
| 560 to 579 | 560 | 580 | 571.491 | 0.092 | 552.083 | 154.582 | 148.158 | 459.491 | 82.2988 | 379.491 | 80 | 102.669 |
| 580 to 599 | 580 | 600 | 590.731 | 0.2191 | 1314.58 | 155.686 | 149.261 | 478.731 | 85.7428 | 398.731 | 80 | 103.772 |
| 600 to 619 | 600 | 620 | 609.741 | 0.2875 | 1725 | 156.776 | 150.352 | 497.741 | 89.1457 | 417.741 | 80 | 104.863 |
| 620 to 639 | 620 | 640 | 628.932 | 0.2208 | 1325 | 157.877 | 151.453 | 516.932 | 92.5809 | 436.932 | 80 | 105.964 |
| 640 to 659 | 640 | 660 | 647.962 | 0.1094 | 656.25 | 158.969 | 152.544 | 535.962 | 95.9872 | 455 | 80.9619 | 107.146 |
| 660 to 679 | 660 | 680 | 665.609 | 0.0302 | 181.25 | 159.981 | 153.556 | 553.609 | 99.2399 | 455 | 98.6092 | 109.818 |
| 680 to 699 | 680 | 700 | 684 | 0.0028 | 16.6667 | 161.036 | 154.611 | 572 | 103.01 | 455 | 117 | 112.603 |
| Production, average |   |   | 610.007 | 1 | 6000 | 156.792 | 150.367 | 498.007 | 89.2047 | 420.293 | 77.7146 | 104.362 |
| Plant-down hours |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Flow (acfm) |   | Hours/yr | 1. As found (kW) | 2. Leaks fixed (kW) | Flow, leaks fixed (acfm) | 3. Option B: HV-150 (kW) |   |   | Option A: HV-75 (kW) |
| Air shut off |   |   | 172 |   | 2630 | 70.7664 | 64.3418 | 60 | 0 |   |   | 0 |
| Saturday mold changes, air on |   |   | 172 |   | 130 | 70.7664 | 64.3418 | 60 | 36.5 |   |   | 20 |
| On Saturdays the new machine is charged at its minimum-speed power, which is more than it needs for the remaining leaks and the mold crew. |   |   |   |   |   |   |   |   |   |   |   |   |
| Annual energy, stage by stage |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage |   |   |   |   | kWh/yr | Production kW |   |   |   |   |   |   |
| 1. As found |   |   |   |   | 1,136,064.95 | 156.792 |   |   |   |   |   |   |
| 2. After leak repair (EEM-1) |   |   |   |   | 1,079,785.32 | 150.367 |   |   |   |   |   |   |
| 3. After plant-down shutoff (EEM-3) |   |   |   |   | 910566 | 150.367 |   |   |   |   |   |   |
| 4. After option B, HV-150 (EEM-2) |   |   |   |   | 539973 | 89.2047 |   |   |   |   |   |   |
| or after option A, HV-75 |   |   |   |   | 628771 | 104.362 |   |   |   |   |   |   |
| Checks against the March log |   |   |   |   |   |   |   |   |   |   |   |   |
| Production kW, log |   |   |   |   | 156.784 |   |   |   |   |   |   |   |
| Production kW, this model |   |   |   |   | 156.792 |   |   |   |   |   |   |   |
| Plant-down kW, log |   |   |   |   | 70.7641 |   |   |   |   |   |   |   |
| Plant-down kW, this model |   |   |   |   | 70.7664 |   |   |   |   |   |   |   |
| Plant-down flow, log (acfm) |   |   |   |   | 171.994 |   |   |   |   |   |   |   |
| Highest production flow, log (acfm) |   |   |   |   | 693 |   |   |   |   |   |   |   |
| Highest production flow after leak repair (acfm) |   |   |   |   | 581 |   |   |   |   |   |   |   |
| Largest flow, HV-150 (acfm) |   |   |   |   | 705 |   |   |   |   |   |   |   |
| Share of production time below 535 acfm after repair (C-1 455 + HV-75 minimum 80) |   |   |   |   | 0.9049 |   |   |   |   |   |   |   |

**Sheet: EEM-1 Leaks**

| EEM-1  Repair compressed air leaks |   |   |   |
|---|---|---|---|
| Class A tags only. Credited at what the present compressors save when flow drops. |   |   |   |
| Leakage repaired | 112 | acfm | 41 Class A tags |
| Power saved per acfm, present machines | 0.0574 | kW/acfm | April used 0.1912 (full-load average). Inlet modulation gives less than a third of that |
| After the new compressor, one acfm is worth | 0.179 | kW/acfm | HV-150 between 450 and 550 acfm. The gain from this is credited to EEM-2 |
| Result |   |   |   |
| kWh saved | 56279.6 | kWh/yr |   |
| Peak kW saved | 6.4246 | kW, every month |   |
| Gas saved (minus is extra gas) | 0 | therms/yr |   |
| Saved on kWh | 6573.46 | \$/yr |   |
| Saved on demand | 1094.75 | \$/yr, 12 months |   |
| Saved on gas | 0 | \$/yr |   |
| Total savings | 7668.22 | \$/yr |   |
| Installed cost | 14850 | \$ |   |
| Incentive | 0 | \$ | Leak repair does not qualify (utility terms, section 3) |
| Net cost | 14850 | \$ |   |
| Payback without incentive | 1.9366 | years |   |
| Payback after incentive | 1.9366 | years |   |
| Meets the four-year rule? | Yes |   |   |
| Class B leaks, for later |   |   |   |
| Class B leakage | 37 | acfm |   |
| Worth, once the HV-150 is running | 6.623 | kW |   |
|   | 5769.96 | \$/yr |   |

**Sheet: EEM-2 Compressor**

| EEM-2  Variable-speed compressor and sequencer |   |   |   |
|---|---|---|---|
| Option B, the 150 hp machine, is recommended. Option A is shown on the same basis. Both start from leaks fixed and air off when the plant is down. |   |   |   |
| Option B: HV-150 carries the plant, C-1 and C-2 on standby |   |   | C-2 airend exchange (\$21,000 within about 8,000 hours of regular service) is put off by either option and is not counted |
| kWh saved | 370593 | kWh/yr |   |
| Peak kW saved | 61.1623 | kW, every month |   |
| Gas saved (minus is extra gas) | 0 | therms/yr |   |
| Saved on kWh | 43285.3 | \$/yr |   |
| Saved on demand | 10422.1 | \$/yr, 12 months |   |
| Saved on gas | 0 | \$/yr |   |
| Total savings | 53707.3 | \$/yr |   |
| Installed cost | 139800 | \$ |   |
| Incentive | 48930 | \$ |   |
| Net cost | 90870 | \$ |   |
| Payback without incentive | 2.603 | years |   |
| Payback after incentive | 1.6919 | years |   |
| Meets the four-year rule? | Yes |   |   |
| Option A: HV-75 replaces C-2, C-1 stays |   |   |   |
| kWh saved | 281796 | kWh/yr |   |
| Peak kW saved | 46.0052 | kW, every month |   |
| Gas saved (minus is extra gas) | 0 | therms/yr |   |
| Saved on kWh | 32913.7 | \$/yr |   |
| Saved on demand | 7839.28 | \$/yr, 12 months |   |
| Saved on gas | 0 | \$/yr |   |
| Total savings | 40753 | \$/yr |   |
| Installed cost | 98600 | \$ |   |
| Incentive | 34510 | \$ |   |
| Net cost | 64090 | \$ |   |
| Payback without incentive | 2.4195 | years |   |
| Payback after incentive | 1.5726 | years |   |
| Meets the four-year rule? | Yes |   |   |
| What the extra money buys |   |   |   |
| Extra net cost, B over A | 26780 |   |   |
| Extra savings, B over A | 12954.3 | \$/yr |   |
| Payback on the extra | 2.0673 | years |   |
| Extra peak relief | 15.1571 | kW |   |

… (10 more sheets in the original file: EEM-3 Shutoff, EEM-4 Heat recovery, EEM-5 Free cooling, EEM-6 Lighting, EEM-7 Jackets, Heating penalty, Service limit, April to now, Sensitivity, Weather)

## CPM\_final\_audit\_report.docx

[Open the file](output/CPM_final_audit_report.docx) · Word document, 756 KB

Piscataquog Balance & Commissioning, Inc.

Energy Services Group, 55 South Commercial Street, Manchester, NH

Final Energy Audit Report

Cohas Precision Molding, Inc.

1180 East Industrial Park Drive, Manchester, NH

| **For**         |                                                                    |
|-----------------|--------------------------------------------------------------------|
| Joan Estrada    | Chief Financial Officer, and the capital committee                 |
| Robert Hawkins  | Plant Engineering Manager                                          |
| Graciela Harvey | Merrimack River Power, Business Custom Retrofit (incentive review) |

Table 1. April and now, by measure

May 26, 2026

PBC job 26-031. Goes with CPM_audit_workbook.xlsx. Replaces the interim memo of April 17, 2026.

#### Summary

**We recommend that the committee approve six energy projects at \$380,500.** They will save about \$158,100 a year, 17% of the energy bill. Merrimack River Power should pay back \$113,715 in incentives, which leaves a net cost of \$266,785 and a payback of 1.7 years. Each project meets your four-year rule. The total is \$69,500 under the \$450,000 set-aside.

| **Project**                         | **Installed cost** | **Incentive** | **Savings a year** | **Payback, years** |
|-------------------------------------|--------------------|---------------|--------------------|--------------------|
| Repair 41 compressed air leaks      | \$14,850           | \$0           | \$7,700            | 1.9                |
| Shut off air when the plant is down | \$14,250           | \$0           | \$19,800           | 0.7                |
| 150 hp variable-speed compressor    | \$139,800          | \$48,930      | \$53,700           | 1.7                |
| LED lighting, plant areas           | \$138,300          | \$48,405      | \$44,200           | 2.0                |
| Compressor heat to the warehouse    | \$26,500           | \$0           | \$9,700            | 2.7                |
| Insulating jackets on press barrels | \$46,800           | \$16,380      | \$23,000           | 1.3                |
| **Total**                           | **\$380,500**      | **\$113,715** | **\$158,100**      | **1.7**            |

Table 2. Energy prices used in this report

**What changed in the April list.** Out: winter free cooling (\$96,000), because the lens cell cannot run on the warmer water it depends on; it would take 6.1 years to pay back. Also out: office and exterior lighting (\$30,000), at 11.5 and 5.2 years. The compressor is now the 150 hp model, \$41,200 more than the 75 hp model in April. It saves more once the leaks are fixed, and it leaves a full backup.

**The savings figure in your minutes should change from \$229,900 to \$158,100.** April priced every kWh at the average cost of electricity, counted some compressed air savings more than once, and included free cooling. This report corrects all three.

**The \$260,000 electric service upgrade is needed if presses 27 and 28 both go in.** Together they need 208 kW of relief at the summer peak. These projects give 154 kW, so the plant would be 54 kW over the utility's limit. One press fits; two do not. The utility needs 40 weeks, so an agreement signed the day after the committee meets is ready on March 17, 2027.

**The Section 179D tax deduction should not be counted.** Congress ended it for work that begins after June 30, 2026, and no order can go out before October 1. It is not in any figure here.

**What we ask the committee to do on June 9**

1.  Approve \$380,500 from the FY27 energy set-aside, with orders to follow on October 1, after the utility approves the incentives in writing.

2.  Take the FY27 service upgrade (\$260,000) off hold and let Robert Hawkins sign the utility agreement in June.

3.  Record \$158,100 a year in place of the April figure.

One safety condition goes with the vote: air must not be shut off on weekends until the dry sprinkler system has its own air compressor. The \$4,850 for it is in the total.

**Contents**

[**Summary 2**](#summary)

[**1. Your questions, and what changed since April 4**](#your-questions-and-what-changed-since-april)

> [Questions from Joan Estrada, May 8 4](#questions-from-joan-estrada-may-8)
>
> [Questions from Robert Hawkins, May 11 4](#questions-from-robert-hawkins-may-11)
>
> [What changed since April, and why 4](#what-changed-since-april-and-why)

[**2. The plant and how it uses energy 6**](#the-plant-and-how-it-uses-energy)

> [What you use and what you pay 6](#what-you-use-and-what-you-pay)
>
> [Where it goes 7](#where-it-goes)

[**3. How we worked out the savings 8**](#how-we-worked-out-the-savings)

[**4. The seven measures 9**](#the-seven-measures)

> [EEM-1. Repair compressed air leaks 9](#eem-1.-repair-compressed-air-leaks)
>
> [EEM-2. Variable-speed compressor and sequencer 9](#eem-2.-variable-speed-compressor-and-sequencer)
>
> [EEM-3. Shut off air when the plant is down 11](#eem-3.-shut-off-air-when-the-plant-is-down)
>
> [EEM-4. Compressor heat to the warehouse 11](#eem-4.-compressor-heat-to-the-warehouse)
>
> [EEM-5. Winter free cooling 12](#eem-5.-winter-free-cooling)
>
> [EEM-6. LED lighting 12](#eem-6.-led-lighting)
>
> [EEM-7. Insulating jackets on press barrels 13](#eem-7.-insulating-jackets-on-press-barrels)

[**5. The project as a whole 13**](#the-project-as-a-whole)

> [Cost and budget 13](#cost-and-budget)
>
> [How far off could we be? 14](#how-far-off-could-we-be)

[**6. Electric service and presses 27 and 28 14**](#electric-service-and-presses-27-and-28)

> [Why the April total is not the answer 15](#why-the-april-total-is-not-the-answer)
>
> [What to do, and by when 15](#what-to-do-and-by-when)

[**7. What to do next 16**](#what-to-do-next)

[**8. Checking the savings 17**](#checking-the-savings)

[**Appendix A. Main inputs and assumptions 18**](#appendix-a.-main-inputs-and-assumptions)

[**Appendix B. Using the workbook 18**](#appendix-b.-using-the-workbook)

[**Appendix C. Abbreviations 19**](#appendix-c.-abbreviations)

#### 1. Your questions, and what changed since April

##### Questions from Joan Estrada, May 8

| **Question**                                                                   | **Answer**                                                                                                                                                                                                                                                                                                                                                        |
|--------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **The April list adds up to \$464,100 and we have \$450,000. What comes out?** | Free cooling and the office and exterior lights come out. The compressor gets larger, and the air shutoff gains a sprinkler compressor. The new total is \$380,500 before incentives. Sections 4 and 5.                                                                                                                                                           |
| **Does each item pay back in four years or less after incentives?**            | Yes, all six. The longest is compressor heat to the warehouse at 2.7 years. Free cooling, office lighting and exterior lighting fail, so we left them out.                                                                                                                                                                                                        |
| **No purchase orders before October 1, 2026.**                                 | The plan works with that. The compressor quote runs out on Saturday, October 3, so that order must go out on October 1 or 2, or Derryfield must extend the price in writing. The service upgrade is a separate item and should be signed earlier. Section 7.                                                                                                      |
| **The committee has \$229,900 a year in mind.**                                | Please replace it with \$158,100. The steps from one to the other are in Figure 1.                                                                                                                                                                                                                                                                                |
| **Can we count on the \$68,440 under Section 179D?**                           | No. The July 2025 federal tax act ended the deduction for property whose construction begins after June 30, 2026. Your orders start on October 1. Even when it was available, it was a deduction and not a credit: at the 21% corporate rate it was worth at most \$14,400 in tax. The lighting meets your rule without it. Please have your tax adviser confirm. |

Table 3. Recommendations

##### Questions from Robert Hawkins, May 11

| **Question**                                                        | **Answer**                                                                                                                                                                                                                                                                                                |
|---------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Do the April figures cover the 208 kW for presses 27 and 28?**    | No. Please tell your GM. The projects take 154 kW off the July peak, and you need 208. With both presses the July peak would be about 1,204 kW against a limit of 1,150. The April total included 51 kW from free cooling, which only runs in winter, and counted compressed air relief twice. Section 6. |
| **Is the \$260,000 upgrade needed?**                                | Yes, for both presses. With the projects done, one press fits without it. Sign in June to have it ready in March.                                                                                                                                                                                         |
| **Maintenance likes the smaller compressor because C-2 goes away.** | We recommend the larger one. After the leaks are fixed, the smaller machine would spend about 90% of production time at flows where it and C-1 do not work well together. It also leaves no full backup. C-2 does stay on the floor, but as a standby that rarely runs. Section 4, EEM-2.                 |

Table 4. The two compressor options, both after leak repair and air shutoff

##### What changed since April, and why

The April memo gave a first pass with each measure worked by itself. This report works them as one project. Savings fall from \$229,900 to \$158,100 a year, and payback moves from 1.4 to 1.7 years. It is still a strong project.

Figure 1. Annual savings, from the April memo to this report

(picture: Waterfall chart from \$229,900 in April to \$158,100 in this report)

- **Prices.** April valued every kWh at 14.7 cents, the average of the whole bill. A kWh saved avoids 11.68 cents. The rest of the bill is demand, which falls only when the monthly peak falls, and fixed charges. This takes off \$17,500.

- **Compressed air counted once.** Three April measures claimed some of the same energy. We now work them in order: leaks, then shutoff, then compressor. Only the 41 leaks that can be reached are counted, not all 57. This takes off \$33,800.

- **A better compressor.** The 150 hp machine saves more than the 75 hp machine once the leaks are fixed. This adds \$13,000.

- **Less waste heat.** An efficient compressor gives off less heat, and none on weekends, so less can go to the warehouse. This takes off \$6,900.

- **Free cooling, office and exterior lights out.** They fail the four-year rule. This takes off \$15,800 and \$3,100.

- **Heat from lights and barrels.** Both help warm the building in winter. When they use less, the gas heaters make up part of it. This takes off \$7,700.

|       | **Measure**       | **April savings** | **Now**       | **April cost** | **Now**       | **Why the cost moved** |
|-------|-------------------|-------------------|---------------|----------------|---------------|------------------------|
| EEM-1 | Leak repair       | \$36,700          | \$7,700       | \$18,500       | \$14,850      | Firm quote for 41 tags |
| EEM-2 | Compressor        | \$48,700          | \$53,700      | \$98,600       | \$139,800     | 150 hp, not 75 hp      |
| EEM-3 | Air shutoff       | \$28,700          | \$19,800      | \$9,400        | \$14,250      | Sprinkler compressor   |
| EEM-4 | Heat to warehouse | \$16,600          | \$9,700       | \$26,500       | \$26,500      |                        |
| EEM-5 | Free cooling      | \$19,900          | Not now       | \$96,000       | \$0           | Fails the rule         |
| EEM-6 | LED lighting      | \$53,800          | \$44,200      | \$168,300      | \$138,300     | Plant areas only       |
| EEM-7 | Barrel jackets    | \$25,500          | \$23,000      | \$46,800       | \$46,800      |                        |
|       | **Total**         | **\$229,900**     | **\$158,100** | **\$464,100**  | **\$380,500** |                        |

Table 5. Free cooling with a \$96,000 dry cooler

#### 2. The plant and how it uses energy

Cohas Precision Molding makes medical closures, electrical housings and optical lenses on 26 injection molding presses. The building is one story and 118,000 square feet: press hall 62,000, warehouse 38,000, tool room and QC 9,000, office 9,000. It dates from 1978, with a warehouse addition in 1996. About 140 people work three shifts. The plant runs 24 hours a day from Monday through Friday, 250 days a year. That is 6,000 production hours and 2,760 hours when it is down.

Figure 2. Floor plan. The compressor room shares a wall with the warehouse

(picture: Sketch floor plan of the plant with presses, compressor room and warehouse)

##### What you use and what you pay

From April 2025 to March 2026 the plant used 5,907,900 kWh and 39,578 therms, and paid \$918,342: \$869,624 for electricity and \$48,718 for gas.

Figure 3. Electricity, peak demand and gas by month

(picture: Three bar charts of monthly kWh, peak kW and therms)

- **Electricity use is steady** through the year because it follows the presses, not the weather.

- **Peak demand rises in summer.** The highest was 1,118 kW on July 22, 2025 at 2:30 pm, close to the 1,150 kW limit on the electric service.

- **Gas use is almost all winter heating.**

| **Charge**           | **Price**              | **What saves it**                                                                                                                               |
|----------------------|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Electricity, per kWh | \$0.1168               | Any kWh saved, at any hour. \$0.0915 supply, fixed to December 2027, plus \$0.0253 delivery                                                     |
| Electricity, demand  | \$14.20 per kW a month | A lower highest half hour, weekdays 7 am to 8 pm, in every month. Billed at no less than 80% of the highest such peak in the previous 11 months |
| Gas                  | \$1.18 per therm       | Any therm saved                                                                                                                                 |

Table 6. LED lighting by area

##### Where it goes

Figure 4. Electricity and gas by use

(picture: Bar charts of electricity and gas by end use)

**Molding presses** use about half of the electricity, in motors and barrel heaters. None of the 26 presses has insulation on its barrels.

**Compressed air** is next at 19%. Two 100 hp fixed-speed machines from 2009 and 2013 share the load, and neither ever fully loads. They average 157 kW in production for 610 acfm of air. Their controls throttle the inlet, so a machine making no air still draws 70% of full power. When the plant is down, C-1 stays on at 71 kW to feed leaks.

Figure 5. Compressors and air flow, March 9 to 15, 2026

(picture: Chart of compressor power and air flow for one week)

**Lighting** is 10%. Most of the plant is still metal halide. **The process chiller** is 8%. It holds a steady 88 tons in production, with water at 46 F all year. One loop feeds every press, including the lens cell at presses 14, 15 and 16, where the water goes straight into the mold plates.

**Gas** goes mostly to unit heaters. The warehouse heaters start when it is about 55 F outdoors. In the press hall and tool room, heat from presses and lights carries the space in production until about 32 F. There is no mechanical cooling in these areas.

#### 3. How we worked out the savings

The field work was done on March 2, March 14 to 15 and March 17, 2026. Compressor power, air flow, chiller power and outdoor temperature were logged every five minutes from March 2 to 15. Five rules apply to every figure:

- **One project, worked in order.** Leaks first, then the air shutoff, then the new compressor. Each measure gets credit only for what the one before it left. Heat recovery is worked last, on the compressor and lights as they will be.

- **What the bill will show.** kWh at \$0.1168. Demand at \$14.20 a month for 12 months, and only for kW that comes off every monthly peak. Gas at \$1.18.

- **Heat counted both ways.** Efficient lights and insulated barrels warm the building less. The heaters will burn about 6,600 more therms a year to make it up, and we take that \$7,700 off the savings.

- **Incentive by the utility's terms.** The lower of \$0.20 per first-year kWh and 35% of installed cost, measure by measure. Nothing for leak repair, for gas savings, or for anything that pays back within a year without help.

- **Payback is simple payback.** Installed cost less incentive, divided by yearly savings. Costs are the contractors' written quotes.

The model of the compressors agrees with the March log within 1%, in production and with the plant down. The workbook has the log, the weather file, the bills and every formula. Its Report figures sheet lists the figures used here with the cell each one comes from. Savings are rounded to the nearest \$100.

#### 4. The seven measures

|       | **Measure**                         | **Recommendation**                                | **Payback, years** |
|-------|-------------------------------------|---------------------------------------------------|--------------------|
| EEM-1 | Repair compressed air leaks         | Do it. 41 tags now, 16 later                      | 1.9                |
| EEM-2 | Variable-speed compressor           | Do it, with the 150 hp machine                    | 1.7                |
| EEM-3 | Shut off air when the plant is down | Do it, after the sprinkler system has its own air | 0.7                |
| EEM-4 | Compressor heat to the warehouse    | Do it, after the new compressor                   | 2.7                |
| EEM-5 | Winter free cooling                 | Not now. Put it in the FY28 chiller               | 6.1                |
| EEM-6 | LED lighting                        | Do the plant areas. Leave office and exterior     | 2.0                |
| EEM-7 | Insulating jackets on press barrels | Do it                                             | 1.3                |

Table 7. The recommended project, in working order

##### EEM-1. Repair compressed air leaks

| **Installed cost** | **Incentive** | **Net cost** | **Savings a year** | **Payback** | **kWh a year** | **Peak kW** | **Therms** |
|--------------------|---------------|--------------|--------------------|-------------|----------------|-------------|------------|
| \$14,850           | \$0           | \$14,850     | \$7,700            | 1.9 yr      | 56,300         | 6.4         | 0          |

Table 8. Margin against the four-year rule

**Recommendation: repair the 41 leaks that can be reached without stopping a press.** We tagged 57 leaks that add up to 149 acfm. The meter showed 172 acfm with the plant down, so the tags account for most of it. The 41 Class A tags are 112 acfm. The other 16, at 37 acfm, are inside press guarding and need the press locked out. They are not in the quote.

**Savings.** Less air saves little on the present machines: 0.057 kW for each acfm, not the 0.191 we used in April. The repair takes 6.4 kW off the compressors in every hour of the year. Fixing leaks first is still right. It lowers average production flow from 610 to 498 acfm, and the new compressor turns that into real savings, which are counted under EEM-2.

**To watch.** Ask Derryfield for the closed tag list and recheck. Leaks come back, so tag and fix them twice a year. No incentive applies, because the utility treats leak repair as maintenance.

**Later.** Have the 16 Class B leaks priced for a July shutdown. Once the new compressor is running they are worth about \$5,800 a year.

##### EEM-2. Variable-speed compressor and sequencer

| **Installed cost** | **Incentive** | **Net cost** | **Savings a year** | **Payback** | **kWh a year** | **Peak kW** | **Therms** |
|--------------------|---------------|--------------|--------------------|-------------|----------------|-------------|------------|
| \$139,800          | \$48,930      | \$90,870     | \$53,700           | 1.7 yr      | 370,600        | 61.2        | 0          |

Table 9. Relief needed and relief available

**Recommendation: buy Derryfield option B, the 150 hp machine, and not the 75 hp machine in the April memo.** It carries the whole plant. C-1 and C-2 stay connected as standby.

**Why the larger machine.** With the 75 hp machine, C-1 carries the first 455 acfm and the new one makes up the rest, but it cannot run below 80 acfm. The pair works well only above 535 acfm. That suited the plant as we found it, at 610 acfm. After leak repair the plant needs about 498 acfm, and 90% of production hours fall below 535. C-1 would go back to throttling, which is the waste we are trying to remove.

Figure 6. Compressor power at each air flow, and the hours spent there

(picture: Line chart of compressor power by flow for three arrangements with histogram of flow before and after leak repair)

|                                          | **A: 75 hp, replaces C-2**           | **B: 150 hp, C-1 and C-2 standby** |
|------------------------------------------|--------------------------------------|------------------------------------|
| Average power in production, leaks fixed | 104 kW                               | 89 kW                              |
| Savings a year                           | \$40,800                             | \$53,700                           |
| Peak demand relief                       | 46 kW                                | 61 kW                              |
| Installed cost                           | \$98,600                             | \$139,800                          |
| Incentive                                | \$34,510                             | \$48,930                           |
| Payback                                  | 1.6 years                            | 1.7 years                          |
| If the new machine fails                 | C-1 alone gives 455 acfm. Not enough | C-1 and C-2 carry the plant        |

Table 10. Peak relief, April and now

Option B costs \$26,780 more after incentives and saves \$13,000 more each year, so the extra money pays back in 2.1 years. It also gives 15 kW more relief on your service.

**Savings.** The compressors draw 150.4 kW in production after the leaks are fixed. The new machine draws 89.2 kW. The difference is 61.2 kW for 6,000 hours, plus a little on mold-change Saturdays.

**Room to grow.** The highest flow in the March log was 693 acfm, before any leak repair. The new machine gives up to 705. After repair the highest would be about 581, which leaves room for presses 27 and 28. Steady pressure should also help the robots that fault when the header sags at shift change.

**To watch.** Derryfield needs a clear floor area of 10 by 12 feet and a new 200 A feeder from MCC-1, which has two spaces. Robert should confirm both before the order. Set the sequencer so that C-1 and C-2 start only when the new machine cannot hold pressure. The \$21,000 airend exchange due on C-2 is put off while it is on standby. We have not counted that.

##### EEM-3. Shut off air when the plant is down

| **Installed cost** | **Incentive** | **Net cost** | **Savings a year** | **Payback** | **kWh a year** | **Peak kW** | **Therms** |
|--------------------|---------------|--------------|--------------------|-------------|----------------|-------------|------------|
| \$14,250           | \$0           | \$14,250     | \$19,800           | 0.7 yr      | 169,200        | 0.0         | 0          |

Table 11. Actions

**Recommendation: do it, but only after the dry sprinkler system has its own air compressor.** The cost is \$9,400 for the timer, header valve and override, plus \$4,850 for the sprinkler compressor.

**Why the sprinkler matters.** The dry pipe system that protects the loading dock, trailer bay and north storage is held closed by plant air. A half-inch line leaves the compressor room behind C-2 and feeds it. The October 2025 inspection measured a loss of 3 psi in two hours with that supply shut. From 38 psi, the low air alarm would sound in about five hours and the valve would trip in about twelve, filling pipes in unheated space with water.

Figure 7. Dry sprinkler pressure on a weekend with air off and no compressor of its own

(picture: Line chart of sprinkler air pressure falling from 38 psi to the 20 psi trip point in 12 hours)

Rimmon offered this compressor in October for \$4,850. The reply then was that plant air is never off. With this measure it will be. Have Rimmon install it on an unswitched circuit, test it, and sign off in writing before the timer is turned on. Tell your insurer.

**Savings.** With the leaks fixed, C-1 draws 64.3 kW when the plant is down. Air can be off for 2,630 of the 2,760 hours. We left out 130 hours for the mold crew, who use air from about 6 to 11 am on every second Saturday. These are off-peak hours, so nothing is saved on demand. The measure pays for itself within a year, so it earns no incentive.

**To watch.** The quoted override holds for two hours. Ask for six, so that the mold crew is not cut off. Before the first shutoff, walk the plant on a weekend and look for anything else that needs air.

##### EEM-4. Compressor heat to the warehouse

| **Installed cost** | **Incentive** | **Net cost** | **Savings a year** | **Payback** | **kWh a year** | **Peak kW** | **Therms** |
|--------------------|---------------|--------------|--------------------|-------------|----------------|-------------|------------|
| \$26,500           | \$0           | \$26,500     | \$9,700            | 2.7 yr      | −4,400         | 0.0         | 8,800      |

Table 12. Quotes and how long they hold

**Recommendation: do it, after the new compressor is in.** The compressor room is hot and vents its heat outdoors. The warehouse is on the other side of the wall and burns gas to stay at 62 F. An insulated duct, fan, thermostat and damper will send the heat through in winter and outdoors in summer.

**Savings.** April used the heat from today's two machines, around the clock. The new machine averages 89.2 kW, 75% of which can be recovered as warm air, and it is off on weekends. That gives 8,800 therms a year, down from 14,100. We took off the booster fan's power. The LED lights in the warehouse give off less heat, so the duct has a little more work to do, and that is counted.

**To watch.** This is the recommended item with the least room for error: it would still meet four years if savings fell by about 32%. Do not connect the duct before the new compressor is set, because its position decides the plenum. The quote includes a fire damper at the wall. If the town asks for a structural review of the opening, that is extra.

##### EEM-5. Winter free cooling

| **Loop water in winter** | **Chiller off below** | **Hours a year** | **Savings a year** | **Net cost** | **Payback** |
|--------------------------|-----------------------|------------------|--------------------|--------------|-------------|
| 55 F, as in April        | 45 F outdoors         | 2,613            | \$15,800           | \$68,999     | 4.4 yr      |
| 48 F, lens cell limit    | 38 F outdoors         | 2,060            | \$12,400           | \$74,840     | 6.1 yr      |
| 46 F, as today           | 36 F outdoors         | 1,828            | \$11,000           | \$77,223     | 7.0 yr      |

Table 13. Measures in the incentive application

**Recommendation: do not buy the dry cooler.** The April figures raised the cooling water from 46 F to 55 F in winter. One loop feeds every press, and the lens cell cannot take water above 48 F. In August 2024 the loop drifted to 52 F for two days and the lens run was scrapped for haze. That process is validated to a customer's specification, and lenses are about 18% of sales.

At 48 F the dry cooler could carry the load only below 38 F outdoors, and the project would take 6.1 years to pay back. Priced correctly, it misses your four-year rule even at 55 F. It also gives no relief at the summer peak.

**Do this instead.** Ask for a built-in free cooling coil when you replace the chiller in FY28. Bow Mechanical puts the extra at \$38,000 to \$45,000. On the same savings it would pay back in about 2.0 to 2.4 years. That is a guide only: price it again when you write the specification, before the October 2027 order. If the lens cell had its own small chiller, the main loop could run warmer and save more. Nobody has priced that yet.

##### EEM-6. LED lighting

| **Installed cost** | **Incentive** | **Net cost** | **Savings a year** | **Payback** | **kWh a year** | **Peak kW** | **Therms** |
|--------------------|---------------|--------------|--------------------|-------------|----------------|-------------|------------|
| \$138,300          | \$48,405      | \$89,895     | \$44,200           | 2.0 yr      | 343,000        | 57.2        | −4,800     |

**Recommendation: change the 232 fixtures in the press hall, warehouse, tool room and QC. Leave the office and exterior as they are.** The quote prices each area, so we tested each one against your rule.

| **Area**         | **Fixtures** | **Price** | **Incentive** | **Savings a year** | **Payback** | **Four-year rule** |
|------------------|--------------|-----------|---------------|--------------------|-------------|--------------------|
| Press hall       | 152          | \$93,900  | \$32,865      | \$30,200           | 2.0 yr      | Meets              |
| Warehouse        | 44           | \$27,300  | \$9,555       | \$9,800            | 1.8 yr      | Meets              |
| Tool room and QC | 36           | \$17,100  | \$5,985       | \$4,100            | 2.7 yr      | Meets              |
| Office           | 60           | \$18,700  | \$1,622       | \$1,500            | 11.5 yr     | Fails              |
| Exterior         | 14           | \$11,300  | \$2,805       | \$1,600            | 5.2 yr      | Fails              |

The office and exterior lights use less power and burn fewer hours, so they save less. Change them to LED as they fail.

**Savings.** Connected load falls by 57.2 kW for 6,000 hours a year. The heaters will burn 4,800 more therms in winter, and the savings are net of that \$5,700.

**To settle before ordering:**

- **Light levels.** We measured 38 to 55 footcandles in the press hall. Abigail Schultz wants 50 kept at the presses. Ask Uncanoonuc for a layout that shows it.

- **Color at QC.** The quoted fixtures are 5000 K. She wants no change in light color at the inspection benches. Match the present color there and have her approve a sample.

- **The 40 T5HO fixtures in the press hall.** They are newer and save less. At the average press hall price of \$618 each, they alone would take about 4.7 years. We kept them because the quote prices the hall as one area, and one type of light is simpler to run. Ask for a separate price. At about \$540 each or less they meet the rule by themselves.

##### EEM-7. Insulating jackets on press barrels

| **Installed cost** | **Incentive** | **Net cost** | **Savings a year** | **Payback** | **kWh a year** | **Peak kW** | **Therms** |
|--------------------|---------------|--------------|--------------------|-------------|----------------|-------------|------------|
| \$46,800           | \$16,380      | \$30,420     | \$23,000           | 1.3 yr      | 173,100        | 28.8        | −1,800     |

**Recommendation: fit all 26 presses.** The heated barrels are bare. Removable jackets keep the heat in. The outside stays under 130 F with barrels at 450 F, which is also safer to work near.

**Savings.** We logged heater duty on presses 4, 11 and 19. Barrel heaters across the plant average about 144 kW in production. We expect jackets to cut that by 20%, or 28.8 kW. The savings are net of the winter heat the barrels no longer give the press hall.

**To watch.** The 20% is our estimate and was not measured at your plant. At 10% the payback would be 2.6 years, still inside the rule. Process engineering liked the set tried on press 11 in 2022, as long as thermocouples stay reachable. The quote keeps those openings clear. That set was lost in a move, so label each jacket by press.

#### 5. The project as a whole

|       | **Project**       | **kWh a year** | **Peak kW** | **Therms** | **Savings a year** | **Installed cost** | **Incentive** | **Net cost**  | **Years** |
|-------|-------------------|----------------|-------------|------------|--------------------|--------------------|---------------|---------------|-----------|
| EEM-1 | Leak repair       | 56,300         | 6.4         | 0          | \$7,700            | \$14,850           | \$0           | \$14,850      | 1.9       |
| EEM-3 | Air shutoff       | 169,200        | 0.0         | 0          | \$19,800           | \$14,250           | \$0           | \$14,250      | 0.7       |
| EEM-2 | 150 hp compressor | 370,600        | 61.2        | 0          | \$53,700           | \$139,800          | \$48,930      | \$90,870      | 1.7       |
| EEM-6 | LED, plant areas  | 343,000        | 57.2        | −4,800     | \$44,200           | \$138,300          | \$48,405      | \$89,895      | 2.0       |
| EEM-4 | Heat to warehouse | −4,400         | 0.0         | 8,800      | \$9,700            | \$26,500           | \$0           | \$26,500      | 2.7       |
| EEM-7 | Barrel jackets    | 173,100        | 28.8        | −1,800     | \$23,000           | \$46,800           | \$16,380      | \$30,420      | 1.3       |
|       | **Total**         | **1,107,800**  | **153.6**   | **2,200**  | **\$158,100**      | **\$380,500**      | **\$113,715** | **\$266,785** | **1.7**   |

A minus sign means the measure uses more: the duct fan uses electricity, and lights and jackets cause some extra gas use.

##### Cost and budget

Installed cost is \$380,500, which is \$69,500 less than the set-aside. You pay all of it before any incentive arrives. The utility pays within 60 days of its visit after installation. Derryfield asks for 30% with the compressor order, 60% on delivery and 10% at startup.

The prices are written quotes with no contingency added. **We suggest that the committee hold the \$69,500 until the work is finished, and not assign it to other work.** Costs that are not in the quotes: a structural review of the warehouse wall if the town asks, any change to the light fixtures at QC, and the metering in Section 8.

##### How far off could we be?

The table shows how far each measure's savings could fall before it missed four years.

| **Project**                         | **Savings a year** | **Payback, years** | **Savings could fall by** |
|-------------------------------------|--------------------|--------------------|---------------------------|
| Repair 41 compressed air leaks      | \$7,700            | 1.9                | 52%                       |
| Shut off air when the plant is down | \$19,800           | 0.7                | 82%                       |
| 150 hp variable-speed compressor    | \$53,700           | 1.7                | 58%                       |
| LED lighting, plant areas           | \$44,200           | 2.0                | 49%                       |
| Compressor heat to the warehouse    | \$9,700            | 2.7                | 32%                       |
| Insulating jackets on press barrels | \$23,000           | 1.3                | 67%                       |
| **Whole project**                   | **\$158,100**      | **1.7**            | **58%**                   |

- **Everything saves 25% less, and the incentive is cut to match.** The project saves \$118,500 and pays back in 2.5 years.

- **Only half of the quoted leakage is sealed.** Leak repair pays back in 3.9 years. Flow per tag is estimated from sound, so this is the least certain of the air figures.

- **Only 50% of compressor power reaches the warehouse, not 75%.** The duct pays back in 3.9 years.

- **The heaters start earlier in the season than we assumed,** because the press hall has less heat of its own. Lighting and jackets together would save \$1,800 a year less.

Not counted: the C-2 overhaul put off, steadier air pressure for the robots, and a lower header pressure. Presses need 90 psig and the header will run at 110, so it may be possible to turn it down later.

#### 6. Electric service and presses 27 and 28

**The projects do not give enough relief for both presses. The \$260,000 upgrade is needed.** If you install only one press, it is not. The upgrade serves production growth and is not an energy project, so its cost is not in our payback figures.

| **At the July peak**                     | **kW** |
|------------------------------------------|--------|
| Highest demand, July 22, 2025 at 2:30 pm | 1,118  |
| Two new presses at 120 kW each           | \+ 240 |
| Service limit                            | 1,150  |
| Relief needed                            | 208    |
| Relief from the six projects             | 154    |
| **Short by**                             | **54** |

Figure 8. Monthly peaks after the projects, with two new presses added

(picture: Stacked bars of monthly peak with projects and two presses against the 1,150 kW limit; June to September exceed it)

With both presses, the plant would be over the limit from June through September. The limit applies in any month. With one press, the July peak would be about 1,084 kW, which leaves 66 kW of room.

##### Why the April total is not the answer

| **Measure**    | **April kW** | **July peak now** | **Reason**                                                                  |
|----------------|--------------|-------------------|-----------------------------------------------------------------------------|

… (the rest is in the original file)
