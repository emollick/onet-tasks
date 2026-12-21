# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BMB-26117\_HVAC\_Load\_Calc\_and\_Unit\_List.xlsx

[Open the file](output/BMB-26117_HVAC_Load_Calc_and_Unit_List.xlsx) · Excel workbook, 595 KB

**Sheet: Unit List**

| BMB-26117  Elmwood Crossing Academy new wing: HVAC unit list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRELIMINARY. For review and seal by Thomas Williamson, P.E. Building set to Setting B (grid line 1 at the parking lot end). Yellow cells are typed choices; everything else is live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Room(s) served | Model to order | Nominal tons | Heater, kW at 240 V | Fresh air option | Outside air set at, cfm | Design hour | Cooling load, total | Unit cooling, total | Cooling load, sensible | Unit cooling, sensible | Total as % of load | Heat loss | Heater output at 208 V | Volts / phase |
| HP-1 | 101 | WH36-C | 3 | 9 | ERV | 401 | Aug 3 pm | 30450.7 | 32419.9 | 23363.4 | 25960.1 | 1.0647 | 16376 | 23051.6 | 208 / 3 |
| HP-2 | 102 | WH36-C | 3 | 9 | ERV | 421 | Aug 12 pm | 30986.2 | 33421.6 | 23841.4 | 26050.7 | 1.0786 | 17079.4 | 23051.6 | 208 / 3 |
| HP-3 | 103 | WH36-C | 3 | 6 | ERV | 411 | Aug 3 pm | 28625.7 | 32444.1 | 21448.8 | 26004.9 | 1.1334 | 13858.7 | 15367.7 | 208 / 3 |
| HP-4 | 104 | WH36-C | 3 | 6 | ERV | 421 | Aug 11 am | 30517 | 33980.3 | 23380.7 | 26038.8 | 1.1135 | 14973.5 | 15367.7 | 208 / 3 |
| HP-5 | 105 | WH24-C | 2 | 6 | FAD | 171 | Aug 3 pm | 18867.8 | 22276 | 14337.2 | 18478.9 | 1.1806 | 14561.1 | 15367.7 | 208 / 3 |
| HP-6 | 107 | WH36-C | 3 | 6 | ERV | 311 | Aug 3 pm | 26202.2 | 32223.6 | 20676.2 | 25610.1 | 1.2298 | 11907.8 | 15367.7 | 208 / 3 |
| HP-7 | 108, 106, 100 | WH48-C | 4 | 15 | FAD | 270 | Aug 3 pm | 39545.8 | 43389.5 | 33284.2 | 35717.5 | 1.0972 | 34922.9 | 38419.3 | 208 / 3 |
| TOTAL |   |   | 21 | 57 |   | 2406 |   | 205195 |   |   |   |   | 123679 | 145993 |   |
| Building totals and limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cooling, whole building at its single worst hour, Btu/h |   |   |   |   | 202285 |   | August 3 pm. About 16.9 tons. Not the same as the sum of the unit peaks, which come at different hours. |   |   |   |   |   |   |   |   |
| Cooling, sum of the seven unit peaks, Btu/h |   |   |   |   | 205195 |   | For unit sizing only |   |   |   |   |   |   |   |   |
| Heat loss, whole building, Btu/h |   |   |   |   | 123679 |   | At 20 F outside, 70 F inside |   |   |   |   |   |   |   |   |
| HVAC amps, sum of nameplate MCA |   |   |   |   | 307 |   | Limit 320 A (Wells). 13 A to spare. |   |   |   |   |   |   |   |   |
| Equipment cost |   |   |   |   | 75310 |   | Allowance \$71,500. \$3,810 over. |   |   |   |   |   |   |   |   |
| Restroom make-up air, cfm over exhaust |   |   |   |   | 21 |   | Must not be negative. Both fans run whenever the building is in use. |   |   |   |   |   |   |   |   |
| FAD = fresh air damper. ERV = energy recovery ventilator, which passes most of the heat and moisture between the air going out and the air coming in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set HP-7 fresh air at 270 cfm, not its 123 cfm code minimum: it and HP-5 feed the restroom exhaust fans. Run HP-5 and HP-7 dampers on the same clock as the fans (7:30 to 5:45). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heater order numbers: 6 kW = EH06-C, 9 kW = EH09-C, 15 kW = EH15-C. Every unit is a wall-mount heat pump with hot gas reheat and a humidistat as standard. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drawn: D. Martinez (per Rev C title block)      Checked: \_\_\_\_\_\_\_\_\_\_\_\_\_\_      Engineer review and seal: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ (pending) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Electrician**

| HVAC unit list for Wells Electric |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For Jeffrey Wells. 208Y/120 V, 3 phase, 4 wire service. Nameplate MCA from Tannehill form WH-ED-26, heater and ventilator included, one circuit per unit. |   |   |   |   |   |   |   |   |
| Unit | Room(s) | Model | Volts / phase / Hz | Heater, kW at 240 V | Heater, kW at 208 V | Nameplate MCA, A | Phases used | Location |
| HP-1 | 101 | WH36-C | 208/230 - 3 - 60 | 9 | 6.76 | 46 | A, B, C | Plan north wall, between grids 1 and 2 (faces Marlee Ave.) |
| HP-2 | 102 | WH36-C | 208/230 - 3 - 60 | 9 | 6.76 | 46 | A, B, C | Plan west wall (faces parking lot end) |
| HP-3 | 103 | WH36-C | 208/230 - 3 - 60 | 6 | 4.5067 | 37 | A, B, C | Plan north wall, between grids 4 and 5 (faces Marlee Ave.) |
| HP-4 | 104 | WH36-C | 208/230 - 3 - 60 | 6 | 4.5067 | 37 | A, B, C | Plan south wall, between grids 4 and 5 (faces playground) |
| HP-5 | 105 | WH24-C | 208/230 - 3 - 60 | 6 | 4.5067 | 33 | A, B, C | Plan north wall, between grids 7 and 8 (faces Marlee Ave.) |
| HP-6 | 107 | WH36-C | 208/230 - 3 - 60 | 6 | 4.5067 | 37 | A, B, C | Plan east wall, room 107 (faces gym end) |
| HP-7 | 108, 106, 100 | WH48-C | 208/230 - 3 - 60 | 15 | 11.2667 | 71 | A, B, C | Plan east wall, room 108 (faces gym end) |
| TOTAL |   |   |   |   |   | 307 |   |   |
| Limit |   |   |   |   |   | 320 |   |   |
| To spare |   |   |   |   |   | 13 | OK |   |
| •  All seven are three phase, so each loads A, B and C evenly. No load shedding or interlocks are assumed. |   |   |   |   |   |   |   |   |
| •  Nameplate MCA is the same at 208 and 230 volts, and the heater and compressor can run together. |   |   |   |   |   |   |   |   |
| •  Maximum breaker size is not in the manufacturer's data sheet we have. Take it from the unit nameplates. |   |   |   |   |   |   |   |   |
| •  Preliminary until the engineer's review. Please do not buy wire or breakers from this yet. |   |   |   |   |   |   |   |   |
| •  The two old portable units (single phase, 83 A each) are not in this list and are not going on the building. |   |   |   |   |   |   |   |   |

**Sheet: Notes**

| Basis, judgment calls and questions for the engineer |   |   |
|---|---|---|
| What was assumed, what was decided, and what Mr. Williamson should look at first. |   |   |
|   | STATUS |   |
|   | Preliminary | Not reviewed or sealed. Mr. Williamson is out until November 23 and reviews after that. Do not release an order from this before his review. |
|   | Standard used | DS-07 Rev 4 and its Dallas tables; drawings Rev C, 10/29/2026. No safety factor added. |
|   | FOR THE ENGINEER TO LOOK AT FIRST |   |
| 1 | Steel stud wall, R-6.0 effective | DS-07 asks for framing to be included but has no steel stud value. ASHRAE 90.1 Appendix A gives R-6.0 effective for R-13 batts at 16" o.c., so U is 0.064. Taking the batts at face value would give 0.044. |
| 2 | Restroom make-up air | The two fans pull 420 cfm all occupied hours. ERVs are balanced and do not help. HP-5 (171) and HP-7 (270) have dampers and bring in 441. HP-7 cannot do it alone, because at 420 cfm its heat loss passes the 15 kW heater at 208 volts. HP-5's damper has to stay open to 5:45 after room 105 empties, … |
| 3 | Air path through the hallway | Room 105's 171 cfm reaches the restrooms through the transfer grilles and hallway 100. The mechanical code limits using a corridor to carry air and has an exception for toilet room make-up tied to how much outside air the corridor is supplied directly. Please confirm the split of HP-7's supply … |
| 4 | Ventilation rates | IMC Table 403.3.1.1 values were entered from the published table, which is not in the job folder: classroom age 9 plus and computer lab 10 cfm per person plus 0.12 per sq ft; office 5 plus 0.06; corridor 0.06. Please confirm against the adopted edition. |
| 5 | 3D printers in 107 | Figured as a computer lab. If the reviewer wants dedicated exhaust for the four printers, room 107's air balance changes. |
| 6 | HP-4 heater margin | 6 kW gives about 3% more than the heat loss at 208 volts. 9 kW would add \$75 and 9 amps (316 total). |
| 7 | Humidity rule | Checked two ways: the 131 gr/lb peak dew point day with the fullest headcount, and every in-use hour in the tables with the room at 55%. Full latent capacity is counted because the units have hot gas reheat and a humidistat. |
|   | JUDGMENT CALLS |   |
| 1 | July not counted | The wing is closed June and July. The July column is in the workbook with a 0 or 1 switch on Inputs. Turning it on changes no unit size. |
| 2 | May and early June | The wing is open until May 28, but DS-07 has no May table. August to October is what the standard provides. |
| 3 | Hours | School day headcount is used from 8 am through 3 pm, and after-care at 4 pm and 5 pm. Rooms 101, 103, 105 and 107 are empty at 4 and 5 pm, with people, lights and equipment out and the building shell still counted. |
| 4 | After-care headcount | Rooms 102 and 104 hold 30 people in after-care, more than in class, so their outside air is set for 30. |
| 5 | Office headcount | Five people until 5:45, although only one may be there late. |
| 6 | Outside air settings | Code minimum rounded up to the next whole cfm, except HP-7, which is set for the restroom fans. |
| 7 | Smallest size that passes | DS-07 says take the smaller. HP-6 would have fit a WH30 on load, but that cabinet is limited to 300 cfm and the room needs 311. |
| 8 | Lock-out of after-hours rooms | "Equipment off" at 3:45 is read as the plugged-in items. The wall units keep running on their thermostats. |
| 9 | Location names | In Setting B plan north faces Marlee Avenue (west), plan south faces the playground (east), plan west is the parking lot end (south), plan east is the gym end (north). |
|   | NOT KNOWN YET |   |
| 1 | Delivery time | The quote does not give a lead time for the units. Purchasing should get it before the board picks an order date. |
| 2 | Maximum breaker size | Not in the Tannehill sheet. From the nameplate. |
| 3 | Quote expiry | Prices are firm through January 15, 2027. |

**Sheet: Heat Gain**

| Heat gain at each unit's design hour, by part (Btu/h) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Setting B, with the ventilation option chosen on Unit List. Hour by hour working is on HG Setting B. |   |   |   |   |   |   |   |   |
| Part | HP-1 | HP-2 | HP-3 | HP-4 | HP-5 | HP-6 | HP-7 | Building worst hour |
| Design hour | Aug 3 pm | Aug 12 pm | Aug 3 pm | Aug 11 am | Aug 3 pm | Aug 3 pm | Aug 3 pm | Aug 3 pm |
| Ventilation option | ERV | ERV | ERV | ERV | FAD | ERV | FAD | as listed |
| Column in HG Setting B (working) | 18 | 15 | 18 | 14 | 18 | 18 | 18 | 18 |
| Roof | 1787.23 | 1202.32 | 1787.23 | 877.369 | 1191.49 | 1191.49 | 4085.11 | 13617 |
| Floor | 868.016 | 694.413 | 868.016 | 590.251 | 578.678 | 578.678 | 1984.04 | 6613.46 |
| Walls | 1299.87 | 1169.97 | 596.927 | 596.351 | 397.951 | 866.581 | 1443.92 | 6293.47 |
| Sun through glass | 3375 | 5709.38 | 2430 | 6890.62 | 1620 | 1935 | 3402 | 17644.5 |
| Glass and door conduction | 1512 | 1323 | 1134 | 1124.55 | 756 | 1134 | 3255 | 11098.5 |
| Infiltration, sensible | 518.4 | 414.72 | 291.6 | 198.288 | 194.4 | 421.2 | 745.2 | 2980.8 |
| People, sensible | 5920 | 5710 | 6130 | 5920 | 1970 | 4870 | 1250 | 31770 |
| Lights | 2062.37 | 2062.37 | 2062.37 | 2062.37 | 1374.91 | 1374.91 | 4713.98 | 15713.3 |
| Equipment | 2659.8 | 2659.8 | 2659.8 | 2659.8 | 1636.8 | 5967.5 | 5115 | 23358.5 |
| Outside air, sensible | 3360.7 | 2895.4 | 3488.9 | 2461.09 | 4617 | 2336.89 | 7290 | 28332 |
| SENSIBLE TOTAL | 23363.4 | 23841.4 | 21448.8 | 23380.7 | 14337.2 | 20676.2 | 33284.2 | 157422 |
| Infiltration, latent | 339.456 | 339.456 | 190.944 | 190.944 | 127.296 | 275.808 | 487.968 | 1951.87 |
| People, latent | 3980 | 3840 | 4120 | 3980 | 1380 | 3280 | 1000 | 21580 |
| Outside air, latent | 2767.81 | 2965.4 | 2865.9 | 2965.4 | 3023.28 | 1970.11 | 4773.6 | 21331.5 |
| LATENT TOTAL | 7087.27 | 7144.86 | 7176.84 | 7136.35 | 4530.58 | 5525.91 | 6261.57 | 44863.4 |
| TOTAL HEAT GAIN | 30450.7 | 30986.2 | 28625.7 | 30517 | 18867.8 | 26202.2 | 39545.8 | 202285 |
| Sum of the seven unit peaks |   |   |   |   |   |   |   | 205195 |
| Building worst hour, tons |   |   |   |   |   |   |   | 16.8571 |
| Check against the hourly sheet | OK | OK | OK | OK | OK | OK | OK | OK |
| Entering air and capacity at the design hour |   |   |   |   |   |   |   |   |
| Air reaching the coil, dry bulb F | 77.7059 | 77.3312 | 77.8091 | 76.9816 | 80.3438 | 76.8816 | 79.2188 |   |
| Air reaching the coil, wet bulb F | 64.2998 | 64.2272 | 64.3603 | 64.1105 | 65.5868 | 63.8091 | 64.9808 |   |
| Unit total capacity, Btu/h | 32419.9 | 33421.6 | 32444.1 | 33980.3 | 22276 | 32223.6 | 43389.5 |   |
| Unit sensible capacity, Btu/h | 25960.1 | 26050.7 | 26004.9 | 26038.8 | 18478.9 | 25610.1 | 35717.5 |   |
| Moisture load at 55% RH, peak dew point day, Btu/h | 11031.1 | 11819.5 | 11056.7 | 11482.5 | 8529.38 | 8376.5 | 12939.7 |   |
| Unit moisture capacity on that day, Btu/h | 12802.5 | 12936 | 12868.8 | 12936 | 9406.99 | 12244.8 | 17782.1 |   |

**Sheet: Heat Loss**

| Heat loss by part (Btu/h), 70 F inside and 20 F outside |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| DS-07 section 6. Electric heat alone carries the whole loss, compressor locked out, at the 208 volts Wells Electric measured. |   |   |   |   |   |   |   |   |
| Part | HP-1 | HP-2 | HP-3 | HP-4 | HP-5 | HP-6 | HP-7 | Building |
| ENVELOPE |   |   |   |   |   |   |   |   |
| Exterior walls | 1587.71 | 1544.49 | 806.658 | 648.207 | 537.772 | 1318.82 | 2176.7 | 8620.36 |
| Windows | 3024 | 3307.5 | 2268 | 3307.5 | 1512 | 2268 | 3276 | 18963 |
| Entrance doors | 0 | 0 | 0 | 0 | 0 | 0 | 3234 | 3234 |
| Roof | 1624.76 | 1624.76 | 1624.76 | 1624.76 | 1083.17 | 1083.17 | 3713.73 | 12379.1 |
| Floor over vented crawl | 1736.03 | 1736.03 | 1736.03 | 1736.03 | 1157.36 | 1157.36 | 3968.08 | 13226.9 |
| 1. Envelope | 7972.5 | 8212.79 | 6435.45 | 7316.5 | 4290.3 | 5827.35 | 16368.5 | 56423.4 |
| 2. Infiltration | 2764.8 | 2764.8 | 1555.2 | 1555.2 | 1036.8 | 2246.4 | 3974.4 | 15897.6 |
| 3. Outside air, no recovery (FAD) | 21654 | 22734 | 22194 | 22734 | 9234 | 16794 | 14580 | 129924 |
| Recovered by the wheel if ERV | -16015.3 | -16632.2 | -16325.9 | -16632.2 | -7294.86 | -12959.9 | -11430.7 | -97291.1 |
| 3. Outside air, with the option chosen | 5638.7 | 6101.81 | 5868.09 | 6101.81 | 9234 | 3834.07 | 14580 | 51358.5 |
| HEAT LOSS, option chosen | 16376 | 17079.4 | 13858.7 | 14973.5 | 14561.1 | 11907.8 | 34922.9 | 123679 |
| Total if FAD | 32391.3 | 33711.6 | 30184.6 | 31605.7 | 14561.1 | 24867.7 | 34922.9 | 202245 |
| Total if ERV | 16376 | 17079.4 | 13858.7 | 14973.5 | 7266.24 | 11907.8 | 23492.2 | 104954 |
| Ventilation option | ERV | ERV | ERV | ERV | FAD | ERV | FAD |   |
| Heater, kW at 240 volts | 9 | 9 | 6 | 6 | 6 | 6 | 15 | 57 |
| Heater output at 208 volts, Btu/h | 23051.6 | 23051.6 | 15367.7 | 15367.7 | 15367.7 | 15367.7 | 38419.3 | 145993 |
| Output as a share of the loss | 1.4076 | 1.3497 | 1.1089 | 1.0263 | 1.0554 | 1.2906 | 1.1001 |   |
| Carries the whole loss? | OK | OK | OK | OK | OK | OK | OK |   |
| A heater on 208 volts gives 75% of its 240 volt rating: (208/240) squared. At the catalog 240 volt figure a 6 kW heater would look big enough for HP-1 and HP-2; at 208 volts it is not. |   |   |   |   |   |   |   |   |
| HP-4 is the closest, at about 3% over its loss. At the low end of Jeffrey's reading (207 volts) the 6 kW heater still covers it. Going to 9 kW there would cost \$75 and 9 amps, and the building would still be under 320. |   |   |   |   |   |   |   |   |

**Sheet: Cost &amp; Options**

| Cost against the \$71,500 allowance, and the alternatives tried |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prices from quote TCP-118842 (firm through 01/15/2027). Tested with the same load calculation. |   |   |   |   |   |   |   |   |
| Option |   |   |   | Amps | Amps OK? | What happens | Cost | Over / (under) allowance |
| 1. RECOMMENDED: Setting B, as on the Unit List |   |   |   | 307 | OK | Meets every rule. Over the allowance. | 75310 | 3810 |
| 2. Setting A, same rules |   |   |   | 320 | OK | Meets the rules, costs more, no amps left. | 78480 | 6980 |
| 3. Setting B, computer lab (HP-6) on a fresh air damper |   |   |   | 338 | OVER | Cheapest mix in which every unit passes on its own. Still over the allowance, and over 320 amps. | 73550 | 2050 |
| 4. Setting B, fresh air damper on every unit |   |   |   | 456 | OVER | Fits the money. Classrooms reach 58 to 59% humidity on the muggiest days, over the 55% limit, and it needs a new transformer. | 69800 | -1700 |
| 5. Setting B, office unit (HP-7) one size down |   |   |   | 304 | OK | Saves a little, still over. Office and hallway unit too small on hot afternoons. | 74450 | 2950 |
| Why nothing fits: option 3 already uses the cheapest passing unit at every spot, and it is still over \$71,500. (With room 107's damper helping the restrooms, HP-7 could also drop to 123 cfm and a WH42; that comes to \$72,690 and 335 amps, still over on both.) Anything under the allowance has to fail … |   |   |   |   |   |   |   |   |
| 1. RECOMMENDED: Setting B, as on the Unit List |   |   |   |   |   |   |   |   |
| Unit | Room(s) | Option | Model | Heater, kW | MCA, A | DS-07 checks | Price |   |
| HP-1 | 101 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-2 | 102 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-3 | 103 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-4 | 104 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-5 | 105 | FAD | WH24 | 6 | 33 | PASS | 7480 |   |
| HP-6 | 107 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-7 | 108, 106, 100 | FAD | WH48 | 15 | 71 | PASS | 10530 |   |
| Total |   |   |   |   | 307 | 7 of 7 units pass | 75310 |   |
| 2. Setting A, same rules |   |   |   |   |   |   |   |   |
| Unit | Room(s) | Option | Model | Heater, kW | MCA, A | DS-07 checks | Price |   |
| HP-1 | 101 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-2 | 102 | ERV | WH42 | 9 | 50 | PASS | 12285 |   |
| HP-3 | 103 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-4 | 104 | ERV | WH42 | 6 | 41 | PASS | 12210 |   |
| HP-5 | 105 | FAD | WH24 | 6 | 33 | PASS | 7480 |   |
| HP-6 | 107 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-7 | 108, 106, 100 | FAD | WH60 | 15 | 76 | PASS | 12140 |   |
| Total |   |   |   |   | 320 | 7 of 7 units pass | 78480 |   |
| 3. Setting B, computer lab (HP-6) on a fresh air damper |   |   |   |   |   |   |   |   |
| Unit | Room(s) | Option | Model | Heater, kW | MCA, A | DS-07 checks | Price |   |
| HP-1 | 101 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-2 | 102 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-3 | 103 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-4 | 104 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-5 | 105 | FAD | WH24 | 6 | 33 | PASS | 7480 |   |
| HP-6 | 107 | FAD | WH42 | 15 | 68 | PASS | 9670 |   |
| HP-7 | 108, 106, 100 | FAD | WH48 | 15 | 71 | PASS | 10530 |   |
| Total |   |   |   |   | 338 | 7 of 7 units pass | 73550 |   |
| 4. Setting B, fresh air damper on every unit |   |   |   |   |   |   |   |   |
| Unit | Room(s) | Option | Model | Heater, kW | MCA, A | DS-07 checks | Price |   |
| HP-1 | 101 | FAD | WH48 | 15 | 71 | FAIL: humidity | 10530 |   |
| HP-2 | 102 | FAD | WH48 | 15 | 71 | FAIL: humidity | 10530 |   |
| HP-3 | 103 | FAD | WH48 | 15 | 71 | FAIL: humidity | 10530 |   |
| HP-4 | 104 | FAD | WH48 | 15 | 71 | FAIL: humidity | 10530 |   |
| HP-5 | 105 | FAD | WH24 | 6 | 33 | PASS | 7480 |   |
| HP-6 | 107 | FAD | WH42 | 15 | 68 | PASS | 9670 |   |
| HP-7 | 108, 106, 100 | FAD | WH48 | 15 | 71 | PASS | 10530 |   |
| Total |   |   |   |   | 456 | 3 of 7 units pass | 69800 |   |
| 5. Setting B, office unit (HP-7) one size down |   |   |   |   |   |   |   |   |
| Unit | Room(s) | Option | Model | Heater, kW | MCA, A | DS-07 checks | Price |   |
| HP-1 | 101 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-2 | 102 | ERV | WH36 | 9 | 46 | PASS | 11505 |   |
| HP-3 | 103 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-4 | 104 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-5 | 105 | FAD | WH24 | 6 | 33 | PASS | 7480 |   |
| HP-6 | 107 | ERV | WH36 | 6 | 37 | PASS | 11430 |   |
| HP-7 | 108, 106, 100 | FAD | WH42 | 15 | 68 | FAIL: total sensible | 9670 |   |
| Total |   |   |   |   | 304 | 6 of 7 units pass | 74450 |   |

**Sheet: Setting A vs B**

| Which way round: the same building both ways |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Smallest passing unit for each spot under each setting, same fresh air settings and ventilation options. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | SETTING A: grid line 1 at the gym end |   |   |   |   | SETTING B: grid line 1 at the parking lot end |   |   |   |   |
| Unit | Room(s) | Option | Peak cooling | Smallest unit that passes | Heater, kW | MCA, A | Price | Peak cooling | Smallest unit that passes | Heater, kW | MCA, A | Price |
| HP-1 | 101 | ERV | 29209.8 | WH36 | 9 | 46 | 11505 | 30450.7 | WH36 | 9 | 46 | 11505 |
| HP-2 | 102 | ERV | 35102.7 | WH42 | 9 | 50 | 12285 | 30986.2 | WH36 | 9 | 46 | 11505 |
| HP-3 | 103 | ERV | 28514.5 | WH36 | 6 | 37 | 11430 | 28625.7 | WH36 | 6 | 37 | 11430 |
| HP-4 | 104 | ERV | 34198.6 | WH42 | 6 | 41 | 12210 | 30517 | WH36 | 6 | 37 | 11430 |
| HP-5 | 105 | FAD | 18335.4 | WH24 | 6 | 33 | 7480 | 18867.8 | WH24 | 6 | 33 | 7480 |
| HP-6 | 107 | ERV | 26530.2 | WH36 | 6 | 37 | 11430 | 26202.2 | WH36 | 6 | 37 | 11430 |
| HP-7 | 108, 106, 100 | FAD | 42525 | WH60 | 15 | 76 | 12140 | 39545.8 | WH48 | 15 | 71 | 10530 |
| TOTAL |   |   | 214416 |   |   | 320 | 78480 | 205195 |   |   | 307 | 75310 |
| Setting B saves |   |   | 3170 | 13 | 9220.84 |   |   |   |   |   |   |   |
| •  True north on SP-1 points to the gym end, not up the sheet. Plan north on A1.1 is therefore west in Setting B and east in Setting A. |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Rooms 102 and 104 have the biggest windows (three W1 each) and after-care until 5:45. In Setting A those windows face west into the late sun, and both rooms go up a size. |   |   |   |   |   |   |   |   |   |   |   |   |
| •  In Setting B they face east. Their sun is over before the hot part of the day. Rooms 101 and 103 take the west side instead, and they are empty after 3:45. |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Setting A also pushes HP-7 to the 5 ton size and uses all of the 320 amps. Crane day, piers and price of setting are the same both ways (Raul Martin, 11/02/2026). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Old Portables**

| Can the two old portable units go anywhere on this building? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sticker read from the owner's photo. Each of the seven spots is tested. |   |   |   |   |   |   |   |   |   |   |   |
| What the sticker says |   |   |   |   |   |   |   |   |   |   |   |
| Model | WA421-A10 (cooling only, electric heat) |   |   |   | Cooling at 95 F, Btu/h |   |   | 40000 |   |   |   |
| Made | 03/2008 |   |   |   | Heater, kW at 240 V |   |   | 10 |   |   |   |
| Power | 208/230 V, single phase |   |   |   | MCA, amps each |   |   | 83 |   |   |   |
| Refrigerant | R-22 |   |   |   | Supply air, cfm (assumed 400 per ton) |   |   | 1333 |   |   |   |
| Outside air | Fixed hood, 15% maximum |   |   |   | Most outside air, cfm |   |   | 199.95 |   |   |   |
|   |   |   |   |   | Heater at 208 V, Btu/h |   |   | 25612.9 |   |   |   |
| Spot | Room(s) | Outside air needed, cfm | Enough outside air? | Cooling load (no recovery) | Cooling is what share? | 100 to 125%? | Heat loss (no recovery) | Enough heat? | Total amps if one is swapped in here | 320 A or less? | Usable? |
| HP-1 | 101 | 401 | FAIL | 42238.8 | 0.947 | FAIL | 32391.3 | FAIL | 344 | OVER | NO |
| HP-2 | 102 | 421 | FAIL | 42689.8 | 0.937 | FAIL | 33711.6 | FAIL | 344 | OVER | NO |
| HP-3 | 103 | 411 | FAIL | 40634.4 | 0.9844 | FAIL | 30184.6 | FAIL | 353 | OVER | NO |
| HP-4 | 104 | 421 | FAIL | 41525.7 | 0.9633 | FAIL | 31605.7 | FAIL | 353 | OVER | NO |
| HP-5 | 105 | 171 | OK | 18867.8 | 2.12 | FAIL | 14561.1 | OK | 357 | OVER | NO |
| HP-6 | 107 | 311 | FAIL | 35790.6 | 1.1176 | OK | 24867.7 | OK | 353 | OVER | NO |
| HP-7 | 108, 106, 100 | 270 | FAIL | 39545.8 | 1.0115 | OK | 34922.9 | FAIL | 319 | OK | NO |
| •  The answer is no at all seven spots. Every spot fails at least two of the tests above. |   |   |   |   |   |   |   |   |   |   |   |
| •  Four more reasons apply everywhere: the sticker shows no dehumidifier or reheat, so the 55% humidity rule cannot be shown to be met; the units are single phase and Jeffrey Wells asked for three phase spread evenly; they run on R-22, which is no longer made or imported in the U.S., so a leak … |   |   |   |   |   |   |   |   |   |   |   |
| •  The cooling share uses the sticker's 95 F rating. At the 100 F design day it would be lower. |   |   |   |   |   |   |   |   |   |   |   |
| •  They cooled the old portables because those rooms did not have this building's outside air, humidity or power limits. They can stay in service there, be kept for parts, or be sold. Only a certified technician may open or drain the R-22. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Design conditions and rules |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Each shows where it came from. |   |   |   |
| DESIGN CONDITIONS | Value | Unit | Source |
| Indoor, cooling, dry bulb | 75 | F | DS-07 hourly tables, Design Summary |
| Indoor moisture at 50% RH | 65 | gr/lb | DS-07 Design Summary |
| Indoor moisture at the 55% RH limit | 72 | gr/lb | DS-07 Design Summary |
| Indoor, heating | 70 | F | DS-07 Design Summary |
| Outdoor, heating | 20 | F | DS-07 Design Summary |
| Dehumidification, outdoor dry bulb | 82 | F | DS-07 Design Summary, peak dew point |
| Dehumidification, outdoor moisture | 131 | gr/lb | DS-07 Design Summary, peak dew point |
| LOAD RULES | Value | Unit | Source |
| Sensible air factor | 1.08 | Btu/h | DS-07 section 4 |
| Latent air factor | 0.68 | Btu/h | DS-07 section 4 |
| Btu per watt-hour | 3.41 |   | DS-07 section 4 (also used for the electric heaters) |
| Infiltration, summer | 0.03 | cfm/sf | DS-07 section 4, per sq ft gross exterior wall |
| Infiltration, winter | 0.08 | cfm/sf | DS-07 section 6, per sq ft gross exterior wall |
| Student, sensible | 210 | Btu/h | DS-07 section 4 |
| Student, latent | 140 | Btu/h | DS-07 section 4 |
| Adult, sensible | 250 | Btu/h | DS-07 section 4 |
| Adult, latent | 200 | Btu/h | DS-07 section 4 |
| Lighting, connected | 0.6 | W/sf | A5.1 general note 1, all areas |
| POWER AND MONEY | Value | Unit | Source |
| Heater rated voltage | 240 | V | WH-ED-26 page 4: "Electric heater kW is rated at 240 volts" |
| Voltage at the building | 208 | V | Wells letter 11/05/2026 (207 to 209 V measured) |
| HVAC amps available, sum of nameplate MCA | 320 | A | Wells letter 11/05/2026, 80% of 400 A |
| HVAC equipment allowance | 71500 | \$ | Signed contract, per price sheet row 23 |
| Capacity, least share of load | 1 |   | DS-07 section 7 |
| Capacity, most share of load | 1.25 |   | DS-07 section 7 |
| MONTHS THE WING IS IN USE (1 = counted, 0 = shown but not counted) | Value | Unit | Source |
| July | 0 |   | Room list: "No summer program, the wing is closed June and July." Set to 1 to test it; no unit peaks in July. |
| August | 1 |   | First student day Aug 11, 2027 |
| September | 1 |   | In session |
| October | 1 |   | In session |

**Sheet: Rooms &amp; Fresh Air**

| Rooms, headcounts, equipment, outside air and exhaust balance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Headcounts and equipment: Tiffany Diaz, 11/04/2026. Areas: A1.1 Rev C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Use | Unit | Length, ft | Width, ft | Area, sf | Students, school day | Adults, school day | Students, after-care | Adults, after-care | Equipment, W | Most people | IMC cfm per person | IMC cfm per sf | Code minimum, cfm | IMC Table 403.3.1.1 line |
| 101 | Homeroom / English | HP-1 | 36 | 28 | 1008 | 27 | 1 | 0 | 0 | 780 | 28 | 10 | 0.12 | 400.96 | Classroom, age 9 plus |
| 102 | Homeroom / Math, after-care | HP-2 | 36 | 28 | 1008 | 26 | 1 | 28 | 2 | 780 | 30 | 10 | 0.12 | 420.96 | Classroom, age 9 plus |
| 103 | Homeroom / Science (no wet lab) | HP-3 | 36 | 28 | 1008 | 28 | 1 | 0 | 0 | 780 | 29 | 10 | 0.12 | 410.96 | Classroom, age 9 plus |
| 104 | Homeroom / Soc. Studies, after-care | HP-4 | 36 | 28 | 1008 | 27 | 1 | 28 | 2 | 780 | 30 | 10 | 0.12 | 420.96 | Classroom, age 9 plus |
| 105 | Resource room | HP-5 | 24 | 28 | 672 | 7 | 2 | 0 | 0 | 480 | 9 | 10 | 0.12 | 170.64 | Classroom, age 9 plus |
| 107 | Computer lab / makers | HP-6 | 24 | 28 | 672 | 22 | 1 | 0 | 0 | 1750 | 23 | 10 | 0.12 | 310.64 | Computer lab |
| 108 | Office and teacher workroom | HP-7 | 24 | 28 | 672 | 0 | 5 | 0 | 5 | 1500 | 5 | 5 | 0.06 | 65.32 | Office space |
| 106 | Restrooms | HP-7 | 24 | 28 | 672 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Exhaust only |
| 100 | Hallway | HP-7 | 120 | 8 | 960 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.06 | 57.6 | Corridor |
| Total |   |   |   |   | 7680 |   |   |   |   | 6850 |   |   |   | 2258.04 |   |
| Headcount is the owner's written cap, adults included, at the fuller of school day and after-care. The office is counted at 5 people until 5:45. IMC rates are from the code book table, not from the job folder. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By unit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Rooms | Area, sf | Students, school | Adults, school | Students, after-care | Adults, after-care | Equip-ment, W | Code min, cfm | SET AT, cfm | Option (Unit List) | Damper open to 5:45? 1 = yes | ERV cool, sensible | ERV cool, latent | ERV heat, sensible | Gross ext. wall, sf |
| HP-1 | 101 | 1008 | 27 | 1 | 0 | 0 | 780 | 400.96 | 401 | ERV | 0 | 0.6896 | 0.6096 | 0.7396 | 640 |
| HP-2 | 102 | 1008 | 26 | 1 | 28 | 2 | 780 | 420.96 | 421 | ERV | 0 | 0.6816 | 0.6016 | 0.7316 | 640 |
| HP-3 | 103 | 1008 | 28 | 1 | 0 | 0 | 780 | 410.96 | 411 | ERV | 0 | 0.6856 | 0.6056 | 0.7356 | 360 |
| HP-4 | 104 | 1008 | 27 | 1 | 28 | 2 | 780 | 420.96 | 421 | ERV | 0 | 0.6816 | 0.6016 | 0.7316 | 360 |
| HP-5 | 105 | 672 | 7 | 2 | 0 | 0 | 480 | 170.64 | 171 | FAD | 1 | 0.74 | 0.66 | 0.79 | 240 |
| HP-6 | 107 | 672 | 22 | 1 | 0 | 0 | 1750 | 310.64 | 311 | ERV | 0 | 0.7217 | 0.6417 | 0.7717 | 520 |
| HP-7 | 108, 106, 100 | 2304 | 0 | 5 | 0 | 5 | 1500 | 122.92 | 270 | FAD | 0 | 0.734 | 0.654 | 0.784 | 920 |
| Exhaust and make-up air balance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | School day, cfm | After-care, cfm |   |   |   |   |   |   |   |   |   |   |   |   |
| Restroom exhaust |   | 420 | 420 | EF-1 and EF-2, 210 cfm each, run all occupied hours (A5.1). 3 fixtures x 70 cfm checks. |   |   |   |   |   |   |   |   |   |   |   |
| Fresh air from units with a damper (FAD) |   | 441 | 441 | An ERV blows out as much as it brings in, so it gives the restroom fans nothing. Only FAD air counts here. |   |   |   |   |   |   |   |   |   |   |   |
| Net (plus = building pushes out) |   | 21 | 21 | HP-7 needs 123 cfm by code. It is set at 270 so that, with HP-5 at 171, the total covers the 420 cfm with about 5% to spare. |   |   |   |   |   |   |   |   |   |   |   |
| Make-up air covered? |   | OK | OK | HP-5's damper must stay on the exhaust fan clock to 5:45, even though 105 empties at 3:45. HP-7 alone cannot do it: at 420 cfm its heat loss passes the largest heater. |   |   |   |   |   |   |   |   |   |   |   |
| HP-7 heat loss if it carried all 420 cfm, Btu/h |   |   | 43022.9 | against 38,419 from the 15 kW heater at 208 volts |   |   |   |   |   |   |   |   |   |   |   |
| Plugged-in equipment (owner list, running watts) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Item | Qty | Watts each | Total watts |   |   |   |   |   |   |   |   |   |   |   |
| 101 | Interactive panel | 1 | 280 | 280 |   |   |   |   |   |   |   |   |   |   |   |
| 101 | Teacher computer | 1 | 60 | 60 |   |   |   |   |   |   |   |   |   |   |   |
| 101 | Document camera | 1 | 20 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| 101 | Laptop cart, charging | 1 | 420 | 420 |   |   |   |   |   |   |   |   |   |   |   |
| 102 | Interactive panel | 1 | 280 | 280 |   |   |   |   |   |   |   |   |   |   |   |
| 102 | Teacher computer | 1 | 60 | 60 |   |   |   |   |   |   |   |   |   |   |   |
| 102 | Document camera | 1 | 20 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| 102 | Laptop cart, charging | 1 | 420 | 420 |   |   |   |   |   |   |   |   |   |   |   |
| 103 | Interactive panel | 1 | 280 | 280 |   |   |   |   |   |   |   |   |   |   |   |
| 103 | Teacher computer | 1 | 60 | 60 |   |   |   |   |   |   |   |   |   |   |   |
| 103 | Document camera | 1 | 20 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| 103 | Laptop cart, charging | 1 | 420 | 420 |   |   |   |   |   |   |   |   |   |   |   |
| 104 | Interactive panel | 1 | 280 | 280 |   |   |   |   |   |   |   |   |   |   |   |
| 104 | Teacher computer | 1 | 60 | 60 |   |   |   |   |   |   |   |   |   |   |   |
| 104 | Document camera | 1 | 20 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| 104 | Laptop cart, charging | 1 | 420 | 420 |   |   |   |   |   |   |   |   |   |   |   |
| 105 | Interactive panel | 1 | 280 | 280 |   |   |   |   |   |   |   |   |   |   |   |
| 105 | Desktop computer | 2 | 60 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| 105 | Mini fridge | 1 | 80 | 80 |   |   |   |   |   |   |   |   |   |   |   |
| 107 | Laptops | 22 | 35 | 770 |   |   |   |   |   |   |   |   |   |   |   |
| 107 | 3D printer | 4 | 150 | 600 |   |   |   |   |   |   |   |   |   |   |   |
| 107 | Interactive panel | 1 | 280 | 280 |   |   |   |   |   |   |   |   |   |   |   |
| 107 | Network switch | 1 | 100 | 100 |   |   |   |   |   |   |   |   |   |   |   |
| 108 | Copier | 1 | 600 | 600 |   |   |   |   |   |   |   |   |   |   |   |
| 108 | Computer and monitor | 5 | 90 | 450 |   |   |   |   |   |   |   |   |   |   |   |
| 108 | Refrigerator | 1 | 150 | 150 |   |   |   |   |   |   |   |   |   |   |   |
| 108 | Coffee maker, averaged | 1 | 200 | 200 |   |   |   |   |   |   |   |   |   |   |   |
| 108 | Network rack | 1 | 100 | 100 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: U-Factors**

| U-factors from the sections on A5.1 |   |   |   |
|---|---|---|---|
| R-values from DS-07 section 3 unless noted. One U-factor for summer and winter. |   |   |   |
| EXTERIOR WALL (A5.1 detail 1) | R-value |   | Source |
| Outside air film | 0.17 |   | DS-07 |
| Fiber cement siding with wrap, 5/16" | 0.15 |   | DS-07 |
| Rigid polyiso, continuous, outside of studs | 7.5 |   | A5.1 detail 1 |
| Gypsum sheathing, 5/8" | 0.56 |   | DS-07 |
| R-13 batts between 3-1/2" steel studs at 16" o.c., effective | 6 |   | Steel studs short-circuit the batts. ASHRAE 90.1 Appendix A effective value for R-13 in a 3-1/2" steel stud cavity at 16" o.c. is R-6.0, not R-13. DS-07 section 3 asks for framing to be included but does not tabulate steel; this figure is from the standard and is for the engineer to confirm. |
| Gypsum board, 5/8" | 0.56 |   | DS-07 |
| Inside air film, wall | 0.68 |   | DS-07 |
| Total R | 15.62 |   |   |
| U-factor, wall | 0.064 |   | Cross-check: 90.1 Appendix A lists U-0.064 for this assembly (R-13 + R-7.5 c.i.). |
| ROOF (A5.1 detail 2) | R-value |   | Source |
| Outside air film | 0.17 |   | DS-07 |
| TPO membrane | 0.24 |   | DS-07 |
| Polyiso, two layers, all above deck, continuous | 30 |   | A5.1 detail 2 |
| Steel deck | 0 |   | DS-07 |
| Inside air film, underside of roof | 0.61 |   | DS-07 |
| Total R | 31.02 |   |   |
| U-factor, roof | 0.0322 |   | Insulation is above the joists and continuous, so no framing correction. Lay-in ceiling and space above not counted (DS-07). |
| FLOOR (A5.1 detail 3), two paths | At batts | At joists | Source |
| Inside air film, floor | 0.92 | 0.92 | DS-07 |
| Luxury vinyl tile | 0.05 | 0.05 | DS-07 |
| Plywood, 3/4" | 0.94 | 0.94 | DS-07 |
| R-30 batts / 2x10 joist, 9-1/4" at R-1.25 per inch | 30 | 11.5625 | A5.1 detail 3; DS-07 softwood |
| Belly board, 1/2" | 0.5 | 0.5 | DS-07 |
| Outside air film | 0.17 | 0.17 | DS-07 (vented crawl space is treated as outdoors) |
| Total R | 32.58 | 14.1425 |   |
| Share of area | 0.9062 | 0.0938 | 1-1/2" joist every 16", as drawn |
| U-factor, floor | 0.0344 |   |   |
| GLASS AND GLAZED DOORS (A5.1 schedules) | U | SHGC | Source |
| Windows W1, W2, W3 | 0.42 | 0.25 | Window schedule, NFRC whole-window values |
| Entrance doors D1 | 0.77 | 0.25 | Door schedule; figured as glass per DS-07 section 4 |

**Sheet: Areas**

| Exterior wall, glass and door areas by unit and plan face |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lengths A1.1, 10'-0" height A2.1, unit sizes A5.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit sizes, sq ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark | Width, ft | Height, ft | Area, sf |   | Wall height, ft |   | 10 |   |   |   |   |   |   |
| W1 | 7.5 | 7 | 52.5 |   |   |   |   |   |   |   |   |   |   |
| W2 | 6 | 6 | 36 |   |   |   |   |   |   |   |   |   |   |
| W3 | 3 | 2 | 6 |   |   |   |   |   |   |   |   |   |   |
| D1 | 6 | 7 | 42 |   |   |   |   |   |   |   |   |   |   |
| True direction of each plan face (SP-1: true north points to the gym end of the site) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan face | Setting A | Setting B |   |   |   |   |   |   |   |   |   |   |   |
| N | E | W |   | Setting A: grid line 1 (plan west) at the gym, true north, end. Plan south, with the big W1 glass, faces west. |   |   |   |   |   |   |   |   |   |
| S | W | E |   | Setting B: grid line 1 at the parking lot, true south, end. Plan south faces east, toward the playground. |   |   |   |   |   |   |   |   |   |
| W | N | S |   |   |   |   |   |   |   |   |   |   |   |
| E | S | N |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Plan face | Length, ft | Gross, sf | Rooms | W1 | W2 | W3 | D1 | Glass, sf | Door, sf | Net wall, sf | True, Setting A | True, Setting B |
| HP-1 | N | 36 | 360 | 101 | 0 | 3 | 0 | 0 | 108 | 0 | 252 | E | W |
| HP-1 | W | 28 | 280 | 101 | 0 | 1 | 0 | 0 | 36 | 0 | 244 | N | S |
| HP-2 | S | 36 | 360 | 102 | 3 | 0 | 0 | 0 | 157.5 | 0 | 202.5 | W | E |
| HP-2 | W | 28 | 280 | 102 | 0 | 0 | 0 | 0 | 0 | 0 | 280 | N | S |
| HP-3 | N | 36 | 360 | 103 | 0 | 3 | 0 | 0 | 108 | 0 | 252 | E | W |
| HP-4 | S | 36 | 360 | 104 | 3 | 0 | 0 | 0 | 157.5 | 0 | 202.5 | W | E |
| HP-5 | N | 24 | 240 | 105 | 0 | 2 | 0 | 0 | 72 | 0 | 168 | E | W |
| HP-6 | N | 24 | 240 | 107 | 0 | 2 | 0 | 0 | 72 | 0 | 168 | E | W |
| HP-6 | E | 28 | 280 | 107 | 0 | 1 | 0 | 0 | 36 | 0 | 244 | S | N |
| HP-7 | S | 48 | 480 | 106, 108 | 0 | 2 | 2 | 0 | 84 | 0 | 396 | W | E |
| HP-7 | E | 36 | 360 | 108, 100 | 0 | 2 | 0 | 1 | 72 | 42 | 246 | S | N |
| HP-7 | W | 8 | 80 | 100 | 0 | 0 | 0 | 1 | 0 | 42 | 38 | N | S |
| Total |   | 368 | 3680 |   | 6 | 16 | 2 | 2 | 903 | 84 | 2693 |   |   |
| Schedule |   | 368 | perimeter |   | 6 | 16 | 2 | 2 | OK | counts match the A5.1 schedules and the plan perimeter |   |   |   |

… (8 more sheets in the original file: HG Setting B, HG Setting A, Trials B, Trials A, Hourly Check, DS-07 Tables, Unit Data, Psychrometrics)

## Elmwood\_Crossing\_Board\_Letter\_HVAC.pdf

[Open the file](output/Elmwood_Crossing_Board_Letter_HVAC.pdf) · PDF, 56 KB

```
--- page 1 of 2 ---
BACHMAN MODULAR BUILDINGS, INC.
Dallas, Texas
Preliminary, pending engineer’s review and seal. Job BMB-26117.
Page 1 of 2
For the board packet of Friday, November 20, 2026
The Board, Elmwood Crossing Academy
2140 Marlee Avenue, Dallas, Texas
Re: Heating and cooling for the new wing (our job BMB-26117)
Dear Board members,
Layla asked us which heating and cooling units to buy, which way the building should face, whether your two old
units can be reused, and whether it all fits in the $71,500 allowance. Our answers are below. They are preliminary.
Our consulting engineer, Thomas Williamson, P.E., returns November 23 and must review and seal the calculations
before anything is ordered.
The short answers
• Buy seven new heat pumps for $75,310. That is $3,810 over the allowance. We recommend approving the extra.
• Face the building with “grid line 1” toward the parking lot. It costs nothing and saves $3,170 on equipment.
• Do not put the two old portable units on this building.
• The power is enough. The seven units add up to 307 amps. Your electrician, Jeffrey Wells, has 320 for them.
What to buy
Spot
Serves
Model
Cooling
size
Heater
inside
Fresh air device
Outside
air, cfm
Amps
Price
HP-1
Room 101
WH36-C
3 ton
9 kW
Ventilator (ERV)
401
46
$11,505
HP-2
Room 102 (after-care)
WH36-C
3 ton
9 kW
Ventilator (ERV)
421
46
$11,505
HP-3
Room 103
WH36-C
3 ton
6 kW
Ventilator (ERV)
411
37
$11,430
HP-4
Room 104 (after-care)
WH36-C
3 ton
6 kW
Ventilator (ERV)
421
37
$11,430
HP-5
Room 105, resource
WH24-C
2 ton
6 kW
Damper (FAD)
171
33
$7,480
HP-6
Room 107, computer lab
WH36-C
3 ton
6 kW
Ventilator (ERV)
311
37
$11,430
HP-7
Office, restrooms, hallway
WH48-C
4 ton
15 kW
Damper (FAD)
270
71
$10,530
Total
307
$75,310
A “ton” is a measure of cooling. A typical classroom here needs three. “Cfm” is cubic feet of outside air per minute,
set by the building code from your own enrollment caps and the size of each room.
On a hot late-August afternoon, the whole wing needs about 202,000 Btu per hour of cooling, or 17 tons. When it is
20 degrees outside, it loses about 124,000 Btu per hour. The electric heaters can hold every room at 70 degrees then,
even if the heat pumps themselves quit.
The fresh air devices. Every unit brings in outside air, and in Dallas that air is hot and damp. A ventilator (ERV) uses
the stale air going out to cool and dry the fresh air coming in, which is why five rooms get one. A damper (FAD) is a
simple motorized opening. The office and resource room units get dampers for a reason: the restroom fans push 420
cfm out of the building, and a ventilator cannot replace that air because it sends out as much as it brings in. Those
two dampers together bring in enough to make it up.
The two old units
They cooled the old portables well, and they can keep doing that. This building asks for more. They bring in roughly
200 cfm of outside air, and six of the seven spots need 270 or more. At the seventh, the resource room, they are
twice the size needed, so they would run in short bursts and leave the room damp. They also draw 83 amps each,
date from 2008, and use a refrigerant (R-22) that is no longer made or imported in the U.S. Keep them in service,
hold them for parts, or sell them.

--- page 2 of 2 ---
Preliminary, pending engineer’s review and seal. Job BMB-26117.
Page 2 of 2
Which way the building faces
Rooms 102 and 104 have the biggest windows (gold in
the drawing), and they are the two rooms that stay full
for after-care until 5:45.
With grid line 1 toward the parking lot, those windows
face the playground. They get the morning sun and are
out of direct sun during the hottest part of the day.
Rooms 101 and 103 take the afternoon sun instead,
and they are empty after 3:45.
Turned the other way, three of the seven units would
have to be bigger. The total would be $78,480, and all
320 amps would be used.
PLAYGROUND (east, morning sun)
MARLEE AVENUE (west, afternoon sun)
101
103
105
107
102
after-care
104
after-care
Restrooms
Office
Hallway
HP-1
HP-3
HP-5
HP-4
HP-6
HP-2
HP-7
GRID
LINE 1
Parking lot
(south)
Gym
(north)
Why it is over, and what we would do
We looked for a version that fits and could not find one we would stand behind. A plain damper on every unit comes
to $69,800, under the allowance, but it has two problems:
• On the muggiest days four classrooms would reach 58 to 59 percent humidity. Our limit is 55 percent, which
protects the floors and keeps rooms from feeling clammy.
• It needs 456 amps. Jeffrey says going past 320 means a new utility transformer: about $48,000, paid by the school,
and 34 to 40 weeks. You would miss the August opening.
Even the cheapest mix that keeps every room within limits costs $72,690, and it also needs too much power. So if
something has to give, we would let it be the allowance: $3,810 now, at the quoted prices with no markup. We
would not trim the fresh air, the humidity control or the heaters, and the windows and insulation are already settled.
What we need from you
1. A yes on the direction (grid line 1 toward the parking lot), in time to draw the piers. The pier crew is booked for
the week of January 11.
2. A yes on the extra $3,810. The quoted prices hold through January 15, 2027. We would order after Mr.
Williamson’s review and before that date.
The sizes rest on the enrollment caps and after-care numbers Tiffany Diaz sent on November 4, and on the wing
being closed in June and July. If either may change, please tell us before the order goes in. If the engineer’s review
changes a unit or the price, we will write to you again.
Sincerely,
Dakota Martinez
Bachman Modular Buildings, Inc., Dallas, Texas
cc: Layla Pena, Jessica Butler
```
