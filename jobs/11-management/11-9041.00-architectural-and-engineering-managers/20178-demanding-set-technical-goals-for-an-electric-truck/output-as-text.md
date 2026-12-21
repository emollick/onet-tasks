# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lakeline\_goals\_workbook.xlsx

[Open the file](output/Lakeline_goals_workbook.xlsx) · Excel workbook, 10.6 MB

**Sheet: Goals**

| Project Lakeline: technical goals and where each number comes from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Working behind the goals document of 24 March 2026. Start on Assumptions: yellow cells are yours to change. Orange text marks something we assumed. |   |   |   |   |   |   |
| No. | Measure | Goal | Our figure today | Where | Status | Note |
| 1 | Load with handler, 24 in center, to 158 in (lb) | 4850 | 4968.33 | Work | Supported | HR65L carries the same |
| 1 | Pallets per key-on hour on the dock course | 61.8 | 62.4 | Work | Supported | HR65L beside it: 61.8 |
| 2 | Shifts in 1,000 that hit the reserve, battery at end of life | 1 | 0.2394 | Log, Sites | Supported | 2025 workload, four plug-ins a shift |
| 2 | Full cycles in seven years, busiest truck | 3500 | 3163.24 | Life | Supported | Proven on the rig by 31 December 2029 |
| 3 | Service weight, ready to work (lb) | 10740 | 10739.1 | Modules | Supported | HR65L: 10,200. Moves +540 |
| 3 | Front axle with handler and 4,850 lb (lb) | 15000 | 14994.4 | Modules | Supported | HR65L: 14,456 |
| 4 | Breakdown hours per 1,000, fleet average | 12.2 | 9.9081 | Downtime | Supported | Needs parts on site |
| 4 | Breakdown hours per 1,000, trucks under 6,000 h | 6.2 | 5.8025 | Downtime | Supported | Pilot gate is 8.0 |
| 5 | Cycle noise at the operator's ear (dB(A)) | 73 | 76.6509 | Noise | Not yet shown | Mule 1 today. The quieter pump must lift at 78 or below |
| 6 | Coldest air (C) | -30 | -30 | Temperature | Supported | Needs a battery heater |
| 6 | Hottest air held for six days (C) | 36 | 36 | Temperature | Supported | Needs battery cooling |
| 7 | Days between last delivery and peak | 10 | 10 | Dates | Supported | All 45 by 11 May 2029 |
| 8 | Moment margin | 1.4 | 1.4 | Modules | Supported | Tilt table decides |
| Supported means the calculation or the mule test backs the number today. Nothing is proven on a finished truck yet. The goals document gives the test and the date for each. |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| Assumptions |   |   | Every input, with the live answers beside it |   |   |   |
| Modules |   |   | Why five modules: weight, floor, energy and life |   |   |   |
| Sites |   |   | Each site's power against its shifts |   |   |   |
| Work, Noise, Temperature, Downtime, Life, Dates |   |   | The working for each goal |   |   |   |
| WhatIf |   |   | Saved results with one assumption changed at a time |   |   |   |
| OpenPoints |   |   | What we assumed and where the records disagree |   |   |   |
| Log, WorkOrders |   |   | Ashbrook's 2025 records. Log replays every shift on the electric truck, live |   |   |   |

**Sheet: Assumptions**

| Assumptions and live answers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change any yellow cell. Every answer on the right, and every other sheet, follows. Press F9 if your Excel is set to manual calculation. |   |   |   |   |   |   |   |
| Assumption | Value | Unit | Where it comes from | Live answer | Now | As issued | Goal or limit |
| Truck |   |   |   | Shifts that hit the reserve, of 25,059 | 6 | 6 | At most 25 |
| Modules fitted | 5 | modules | Our choice. 2 to 8 possible (LM-1024 data sheet). See sheet Modules | Per 1,000 shifts | 0.2394 | 0.2394 | At most 1.00 |
| Mule setting (A to E) | C |   | MTR-0417 section 2. C is 10 mph and 105 ft/min loaded lift | 2025 shifts that fit on one charge | 0.8926 | 0.8926 | Information |
| Travel energy | 0.98 | kWh per mile | Follows the setting | Columbus peak: energy back per shift (kWh) | 40.96 | 40.96 | At least the next line |
| Lifting energy | 0.048 | kWh per cycle | Follows the setting | Columbus peak: average shift uses (kWh) | 35.8081 | 35.8081 |   |
| Steady load, key on | 0.65 | kW | Follows the setting | Busiest truck, full cycles in 7 years | 3163.24 | 3163.24 | At most 3,500 |
| Extra energy at -18 C | 0.08 |   | MTR-0417 section 3. Scaled in a straight line from 0% at 18 C | Service weight (lb) | 10739.1 | 10739.1 | At most 10,740 |
| Work compared with 2025 | 1 | x | ASSUMED. 1.00 is the 2025 shift log as it stands. 1.05 is 5% more miles, lifts and hours | Against the HR65L (lb) | 539.086 | 539.086 | +540 |
| Battery |   |   |   | Front axle, handler and 4,850 lb (lb) | 14994.4 | 14994.4 | At most 15,000 |
| Rated energy per module | 10.24 | kWh | LM-1024 data sheet | Trim plates (lb) | 124.086 | 124.086 | At most 420 |
| Battery capacity left | 0.8 | of rated | LM-1024 end of life. Enter 1.00 for a new battery | Moment margin | 1.4 | 1.4 | At least 1.40 |
| Charge the truck must keep | 0.1 | of capacity | Below this the truck cuts lift and limits travel (data sheet) | Load possible with the handler on (lb) | 4968.33 | 4968.33 | At least 4,850 |
| Charge slows above | 0.9 | of capacity | Data sheet | Work rate, pallets per key-on hour | 62.4 | 62.4 | At least 61.8 |
| Charging limit above that point | 0.2 | C | Data sheet | Goal truck, cycle noise (dB(A)) | 72.7787 | 72.7787 | At most 73 |
| Energy available with cells near 10 C | 0.95 | of 25 C | Data sheet. Applied to any shift with air below 10 C | Downtime, fleet average (h per 1,000 h) | 9.9081 | 9.9081 | At most 12.2 |
| Life in full cycles, cells 10 to 40 C | 3500 | cycles | Data sheet, to 80% of rated energy | Downtime, trucks under 6,000 h | 5.8025 | 5.8025 | At most 6.2 |
| Life multiplier, cells above 40 C on average | 0.5 | x | Data sheet | Days between last delivery and peak | 10 | 10 | At least 10 |
| Years in front-line work | 7 | years | A. Rogers, 27 February 2026, answer 4 |   |   |   |   |
| Charging in the shift |   |   |   |   |   |   |   |
| Break 1 | 10 | min | Site survey, Shifts and breaks |   |   |   |   |
| Lunch | 30 | min | Site survey, Shifts and breaks |   |   |   |   |
| Break 2 | 10 | min | Site survey, Shifts and breaks |   |   |   |   |
| Handover | 10 | min | Site survey, Shifts and breaks |   |   |   |   |
| Time lost at each plug-in | 3 | min | MTR-0417 section 4: 100 s to plug in, 80 s to unplug, trained technicians |   |   |   |   |
| Plug in at break 1? (1 yes, 0 no) | 1 |   | Our rule: plug in at every break |   |   |   |   |
| Plug in at lunch? | 1 |   | As above |   |   |   |   |
| Plug in at break 2? | 1 |   | As above |   |   |   |   |
| Plug in at handover? | 1 |   | As above |   |   |   |   |
| Charging minutes per shift | 48 | min | Worked out |   |   |   |   |
| Share of port power that reaches the cells | 0.97 |   | ASSUMED. Applies only where site power, not the battery, sets the rate |   |   |   |   |
| Heating or cooling draw while plugged in | 0.5 | kW | ASSUMED. Taken off site power first. The truck heats and cools its battery only when plugged in |   |   |   |   |
| Weight and floor |   |   |   |   |   |   |   |
| Allowance for heating, cooling and weight growth | 145 | lb | ASSUMED. Rev C has no line for heating or cooling. Placed in the battery bay, x = 27 in |   |   |   |   |
| Moment margin required | 1.4 | x | PS-26-011 screening rule |   |   |   |   |
| Trim pocket limit | 420 | lb | PS-26-011 and rev C |   |   |   |   |
| Lowest trailer floor plate, one axle | 15000 | lb | Site survey, Trailers: 48 ft shuttles, all eight sites, last in 2032 |   |   |   |   |
| Heaviest Ashbrook load | 4850 | lb | Site survey, Loads: double 24 oz sports drink. Also the highest reading in the 2025 log |   |   |   |   |
| Downtime |   |   |   |   |   |   |   |
| Charge port failure rate compared with HR50E | 2 | x | ASSUMED. HR50E sites that plug in more than twice a shift had over half the port failures. We plug in four times |   |   |   |   |
| Share of waiting for parts removed by stock on site | 0.8 |   | ASSUMED. The 2025 waits covered by the kit on sheet Downtime |   |   |   |   |
| Electric-only failure rate after 6,000 h compared with before | 1 | x | ASSUMED. Not known (C. Willis). 2.0 is the test we ran |   |   |   |   |

**Sheet: Modules**

| Goals 2 and 3: how many battery modules |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Weight sheet rev C, PS-26-011 and the Log sheet. Only one column passes every test. |   |   |   |   |   |   |   |   |   |
| Modules | 2 | 3 | 4 | 5 | 6 | 7 | 8 | HR65L | Notes |
| Weight and moment, ready to work, operator aboard, bare forks |   |   |   |   |   |   |   |   |   |
| Truck without battery or trim (lb) | 9020 | 9020 | 9020 | 9020 | 9020 | 9020 | 9020 |   |   |
| Battery (lb) | 580 | 870 | 1160 | 1450 | 1740 | 2030 | 2320 |   |   |
| Allowance, heating, cooling, growth (lb) | 145 | 145 | 145 | 145 | 145 | 145 | 145 |   |   |
| Moment before trim (lb-in) | 345474 | 353304 | 361134 | 368964 | 376794 | 384624 | 392454 |   |   |
| Moment needed (lb-in) | 377650 | 377650 | 377650 | 377650 | 377650 | 377650 | 377650 |   |   |
| Trim needed (lb) | 459.657 | 347.8 | 235.943 | 124.086 | 12.2286 | 0 | 0 |   |   |
| Does the trim fit the pocket? | NO | OK | OK | OK | OK | OK | OK |   |   |
| Service weight (lb) | 10204.7 | 10382.8 | 10560.9 | 10739.1 | 10917.2 | 11195 | 11485 | 10200 | HR65L: weigh ticket 88214 |
| Against the HR65L (lb) | 4.6571 | 182.8 | 360.943 | 539.086 | 717.229 | 995 | 1285 | 0 |   |
| Moment margin | 1.4 | 1.4 | 1.4 | 1.4 | 1.4 | 1.4259 | 1.4549 | 1.3998 |   |
| Front axle with handler and heaviest load |   |   |   |   |   |   |   |   |   |
| Front axle, bare forks (lb) | 4303.88 | 4482.02 | 4660.16 | 4838.3 | 5016.45 | 5185.25 | 5352.91 | 4300 |   |
| Front axle, handler and load (lb) | 14460 | 14638.1 | 14816.3 | 14994.4 | 15172.5 | 15341.3 | 15509 | 14456.1 |   |
| Under the lowest trailer plate by (lb) | 540.03 | 361.887 | 183.745 | 5.6018 | -172.541 | -341.344 | -509 | 543.906 |   |
| Passes the floor? | OK | OK | OK | OK | NO | NO | NO | OK |   |
| Energy, Columbus in peak (hardest site) |   |   |   |   |   |   |   |   |   |
| Usable on one charge (kWh) | 14.7456 | 22.1184 | 29.4912 | 36.864 | 44.2368 | 51.6096 | 58.9824 |   | At the battery capacity set on Assumptions |
| 2025 shifts that fit on one charge | 0 | 0.0057 | 0.3522 | 0.8926 | 0.9968 | 1 | 1 |   | All sites |
| Energy back in the breaks of one shift (kWh) | 16.384 | 24.576 | 32.768 | 40.96 | 46.172 | 46.172 | 46.172 |   |   |
| Average Columbus peak shift uses (kWh) | 35.8081 | 35.8081 | 35.8081 | 35.8081 | 35.8081 | 35.8081 | 35.8081 |   |   |
| Can it run round the clock? | NO | NO | NO | OK | OK | OK | OK |   |   |
| Battery life |   |   |   |   |   |   |   |   |   |
| Hardest-worked truck, full cycles in 7 years | 7908.1 | 5272.07 | 3954.05 | 3163.24 | 2636.03 | 2259.46 | 1977.03 |   | Repeats 2025 for seven years |
| Within rated life? | NO | NO | NO | OK | OK | OK | OK |   |   |
| All tests passed? | NO | NO | NO | OK | NO | NO | NO |   |   |
| Shifts in 25,059 that hit the reserve, end of life | 21888 | 9096 | 2408 | 6 | 0 | 0 | 0 |   | Saved results. Same calculation as the Log sheet, run once for each number of modules. Change Modules fitted on Assumptions to repeat one. |
| Chosen truck |   |   |   |   |   |   |   |   |   |
| Service weight (lb) | 10739.1 |   |   |   |   |   |   |   |   |
| Against the HR65L (lb) | 539.086 |   |   |   |   |   |   |   |   |
| Front axle, handler and load (lb) | 14994.4 |   |   |   |   |   |   |   |   |
| Trim (lb) | 124.086 |   |   |   |   |   |   |   |   |
| Moment margin | 1.4 |   |   |   |   |   |   |   |   |
| Item | Weight (lb) | x (in) | Moment (lb-in) |   |   |   |   |   |   |
| Frame and front plates | 1180 | 27 | 31860 |   |   |   |   |   |   |
| Overhead guard, cab floor, seat, operator at 200 lb | 640 | 33 | 21120 |   |   |   |   |   |   |
| Drive axle, HR-350 drive motor and reduction | 820 | 3 | 2460 |   |   |   |   |   |   |
| Drive wheels and tires | 310 | 0 | 0 |   |   |   |   |   |   |
| Steer axle, steer wheels and tires | 480 | 64 | 30720 |   |   |   |   |   |   |
| Mast, 189 in three-stage, with tilt cylinders | 1480 | -9 | -13320 |   |   |   |   |   |   |
| Carriage and bare forks | 480 | -20.5 | -9840 |   |   |   |   |   |   |
| Hydraulic tank, lift pump, pump motor, valves | 350 | 37 | 12950 |   |   |   |   |   |   |
| Inverter, DC/DC, controls, harness | 215 | 44 | 9460 |   |   |   |   |   |   |
| Charge port, hoses, covers, fluids | 165 | 46 | 7590 |   |   |   |   |   |   |
| Cast counterweight, concept pattern | 2900 | 80.31 | 232899 |   |   |   |   |   |   |
| Truck without battery or trim | 9020 | 36.1307 | 325899 |   |   |   |   |   |   |
| Module, each (lb) | 290 |   |   |   |   |   |   |   |   |
| Battery bay x (in) | 27 |   |   |   |   |   |   |   |   |
| Trim plates x (in) | 70 |   |   |   |   |   |   |   |   |
| Wheelbase (in) | 64 |   |   |   |   |   |   |   |   |
| HR65L, Cleveland plant scale, ticket 88214, 14 January 2026 |   |   |   |   |   |   |   |   |   |
| HR65L front axle, weighed (lb) | 4300 |   |   |   |   |   |   |   |   |
| HR65L rear axle, weighed (lb) | 5900 |   |   |   |   |   |   |   |   |
| HR65L wheelbase (in) | 64 |   |   |   |   |   |   |   |   |

**Sheet: Sites**

| Goal 2: each site against its shift log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Site survey, February 2026, with results from the Log sheet. Set column G to 0.5 to see a site without battery cooling, or 0.2 without heating. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | HR65L trucks | Shifts, peak | Power at each truck (kW) | Highest fork height (in) | Where trucks stand | Charging limit (C), 10-90% | Charge rate, main (kW) | Charge rate, top (kW) | Energy back per shift (kWh) | Average peak shift (kWh) | Heaviest shift (kWh) | Shifts in 2025 | Shifts that hit the reserve | Per 1,000 shifts |
| CLE | 6 | 2 | 40 | 158 | Indoors | 1 | 38.315 | 10.24 | 30.652 | 31.5743 | 42.6175 | 3262 | 0 | 0 |
| COL | 9 | 3 | 60 | 158 | Indoors, not cooled | 1 | 51.2 | 10.24 | 40.96 | 35.8081 | 50.261 | 5715 | 3 | 0.5249 |
| DUL | 4 | 2 | 30 | 112 | Outdoors, canopy | 1 | 28.615 | 10.24 | 22.892 | 31.1055 | 43.5401 | 2169 | 2 | 0.9221 |
| ERI | 3 | 1 | 20 | 112 | Indoors | 1 | 18.915 | 10.24 | 15.132 | 29.7849 | 40.1462 | 758 | 0 | 0 |
| GRB | 5 | 2 | 40 | 158 | Indoors | 1 | 38.315 | 10.24 | 30.652 | 30.7288 | 45.708 | 2722 | 0 | 0 |
| IND | 7 | 3 | 60 | 158 | Indoors, not cooled | 1 | 51.2 | 10.24 | 40.96 | 34.6652 | 50.809 | 4458 | 1 | 0.2243 |
| PIT | 6 | 2 | 40 | 135 | Indoors | 1 | 38.315 | 10.24 | 30.652 | 32.357 | 44.099 | 3250 | 0 | 0 |
| TOL | 5 | 2 | 40 | 158 | Indoors | 1 | 38.315 | 10.24 | 30.652 | 32.1047 | 48.163 | 2725 | 0 | 0 |
| All | 45 |   |   |   |   |   |   |   |   |   | 50.809 | 25059 | 6 | 0.2394 |
| Peak season, first day |   |   | 2025-05-19 |   |   |   |   |   |   |   |   |   |   |   |
| Peak season, last day |   |   | 2025-09-13 |   |   |   |   |   |   |   |   |   |   |   |
| Battery, rated (kWh) |   |   | 51.2 |   |   |   |   |   |   |   |   |   |   |   |
| Battery, at the capacity set (kWh) |   |   | 40.96 |   |   |   |   |   |   |   |   |   |   |   |
| Usable on one charge (kWh) |   |   | 36.864 |   |   |   |   |   |   |   |   |   |   |   |
| 2025 shifts that fit on one charge |   |   | 0.8926 |   |   |   |   |   |   |   |   |   |   |   |
| Same, with a new battery |   |   | 0.9988 |   |   |   |   |   |   |   |   |   |   |   |
| Columbus and Indianapolis run round the clock in peak, so the truck can only take back what four breaks give it. Columns J and K are that balance. The two-shift sites also recharge overnight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A third shift at a 40 kW site would not balance in peak: compare J and K for CLE, GRB, PIT and TOL. The goals hold for the shift patterns in the survey. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Work**

| Goal 1: lift and work rate |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Mule 1 against a running HR65L on the Ashbrook dock course. MTR-0417 sections 2 and 3. |   |   |   |   |   |   |   |
| Setting | Top speed (mph) | Loaded lift (ft/min) | Pallets per key-on hour | Travel (kWh/mile) | Lifting (kWh/cycle) | Steady (kW) | Against HR65L |
| A | 12.5 | 90 | 60.6 | 1.12 | 0.045 | 0.65 | -1.2 |
| B | 10 | 90 | 59.7 | 0.98 | 0.045 | 0.65 | -2.1 |
| C | 10 | 105 | 62.4 | 0.98 | 0.048 | 0.65 | 0.6 |
| D | 12.5 | 105 | 63.1 | 1.12 | 0.048 | 0.65 | 1.3 |
| E | 8 | 105 | 60.9 | 0.95 | 0.048 | 0.65 | -0.9 |
| HR65L | 12.5 | 106 | 61.8 |   |   |   |   |
| Chosen setting beats the HR65L by |   |   | 0.6 | pallets an hour. Runs of one truck repeat within 0.4. |   |   |   |
| Chosen setting, pallets an hour |   |   | 62.4 |   |   |   |   |
| Why 10 mph: what trucks did in 2025 (25,059 shifts) |   |   |   |   |   |   |   |
| Shifts with a top speed of 10.0 mph or less |   |   | 0.966 |   |   |   |   |
| Shifts with a top speed of 10.5 mph or less |   |   | 0.9976 |   |   |   |   |
| Highest top speed in the log (mph) |   |   | 11.3 |   |   |   |   |
| Average pallets per key-on hour, all sites |   |   | 58.3065 |   |   |   |   |
| Average pallets per shift |   |   | 328.789 |   |   |   |   |
| Load with the pallet handler on |   |   |   |   |   |   |   |
| Rated load, bare forks (lb) |   |   | 6500 | PS-26-011 |   |   |   |
| Load center (in) |   |   | 24 | PS-26-011 |   |   |   |
| Drive axle to carriage face (in) |   |   | 17.5 | PS-26-011 |   |   |   |
| Handler net weight (lb) |   |   | 1180 | PS-26-011 |   |   |   |
| Handler center of gravity ahead of face (in) |   |   | 9 | PS-26-011 |   |   |   |
| Handler moves the load forward (in) |   |   | 6.5 | PS-26-011 |   |   |   |
| Moment of the rated load (lb-in) |   |   | 269750 |   |   |   |   |
| Load the truck can carry with the handler on (lb) |   |   | 4968.33 | Same for HR65L and HR65E, because both are held to the same moment rule |   |   |   |
| Heaviest Ashbrook load (lb) |   |   | 4850 |   |   |   |   |
| Heaviest load in the 2025 log (lb) |   |   | 4850 |   |   |   |   |
| Highest fork height used at any site (in) |   |   | 158 | No rating is lost with height up to 189 in (PS-26-011) |   |   |   |

**Sheet: Noise**

| Goal 5: noise at the operator's ear |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| NV-2231, procedure TP-114, dB(A). Energy average over the published cycle. |   |   |   |   |   |   |   |
| Truck and mode | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Mean | Share of cycle |
| HR65L, lifting | 86.7 | 85.1 | 86.1 | 85.8 | 86.3 | 86 | 0.2 |
| HR65L, traveling | 83.8 | 83.9 | 84.6 | 84.2 | 83.5 | 84 | 0.5 |
| HR65L, standing | 71.7 | 71.5 | 71.9 | 72.1 | 72.8 | 72 | 0.3 |
| Mule, setting C, lifting | 83.4 | 83.6 | 82.1 | 83 | 82.9 | 83 |   |
| Mule, traveling | 71 | 71.1 | 70.9 | 70.7 | 71.3 | 71 |   |
| Mule, standing | 51.4 | 51.5 | 51.5 | 51.9 | 53.7 | 52 |   |
| Mule, lifting, pump run from outside the truck | 65.7 | 66.1 | 65.4 | 66.2 | 66.6 | 66 |   |
| Cycle figure | dB(A) | Against HR65L | Loudness, HR65L = 1 |   |   |   |   |
| HR65L, cycle | 83.2216 | 0 | 1 |   |   |   |   |
| Mule as it stands, 105 ft/min | 76.6509 | -6.5707 | 0.6342 |   |   |   |   |
| Mule at 90 ft/min (lifting 80 dB(A)) | 74.2065 | -9.0151 | 0.5353 |   |   |   |   |
| Mule with no pump noise at all | 68.536 | -14.6856 | 0.3613 |   |   |   |   |
| Goal truck, lifting at the limit below | 72.7787 | -10.4429 | 0.4849 |   |   |   |   |
| Goal, cycle figure (10 dB below the HR65L is half as loud) | 73 |   |   |   |   |   |   |
| Lifting limit we give the pump | 78 |   |   |   |   |   |   |
| Highest lifting level that still meets the goal | 78.3284 |   |   |   |   |   |   |
| Quieter than the mule lifts today by | 5 |   |   |   |   |   |   |
| Rule used: a drop of 10 dB is heard as half as loud. A drop of 3 dB halves the sound energy but is barely heard. |   |   |   |   |   |   |   |
| 90 ft/min is quieter but drops the work rate below the HR65L at 10 mph (sheet Work, setting B), so it is not used. |   |   |   |   |   |   |   |

**Sheet: Temperature**

| Goal 6: battery temperature, cold and hot |   |   |   |
|---|---|---|---|
| MTR-0417 sections 5 and 6, and the LM-1024 charging table. |   |   |   |
| Cold: a truck left outdoors and unplugged |   |   |   |
| Heat lost by the bare battery, five modules | 5.5 | W per C | MTR-0417 section 5. No heater, no insulation |
| Cooling time constant | 30.0561 | hours | From the 24 h reading: 20 C to -0.9 C in -18 C air |
| Check: 12 h reading, predicted | 7.4912 | C | Measured 7.5 C |
| Coldest shift average in the 2025 log | -23 | C | Duluth, 14 January 2025. Colder than this at 5 a.m. (A. Rogers) |
| Design air temperature, cold | -30 | C | ASSUMED. Seven below the log, and as cold as our cold room goes |
| Cell temperature when unplugged | 15 | C | ASSUMED. What the heater holds on charge |
| Saturday 22:00 to Monday 06:00 | 32 | hours | Site survey, Duluth |
| Cells on Monday morning if left unplugged | -14.4822 | C | Below 0 C the battery cannot be charged at all |
| After one 8 h night unplugged | 4.4839 | C | 0 to 10 C: charging falls to a fifth |
| Cells after a 2 h work spell | 12.103 | C | Stays above 10 C, so each break can charge at full rate |
| Heater power to hold the cells at 15 C | 247.5 | W | No insulation. Less than 1% of the 30 kW at each Duluth position |
| Energy to bring cells from Monday morning back to 10 C | 4.0471 | kWh | Plus losses while it warms |
| Hot: three shifts a day, charging at every break |   |   |   |
| Cells above air, five modules, air around the case only | 12 | C | MTR-0417 section 6: 45 C cells in 33 C air |
| Hottest shift average in the 2025 log | 36 | C | Columbus, 25 July 2025. Survey also says 36 C |
| Cells at that air temperature, no cooling | 48 | C | Above 45 C the battery cannot be charged |
| Hottest three-day average, Columbus 2025 | 31.2 | C | From the log (saved value) |
| Cells at the three-day average, no cooling | 43.2 | C | Above 40 C charging is halved and battery life is halved |
| Heat to remove | 66 | W | Steady average in three-shift work |
| Rise allowed at the hot limit, cells at 40 C | 4 | C |   |
| Cooling needed compared with bare case | 3 | x | Sets the size of the cooling on mule 2 |
| Other sites also go cold |   |   |   |
| CLE: coldest shift average at the truck aisle | -12 | C | Survey says trucks stand at 12 C or warmer. The log has the aisle below freezing at every indoor site. Both can be true: parked warm, working cold. |
| COL: coldest shift average at the truck aisle | -4 | C |   |
| DUL: coldest shift average, outdoors | -23 | C |   |
| ERI: coldest shift average at the truck aisle | -10 | C |   |
| GRB: coldest shift average at the truck aisle | -13 | C |   |
| IND: coldest shift average at the truck aisle | -5 | C |   |
| PIT: coldest shift average at the truck aisle | -13 | C |   |
| TOL: coldest shift average at the truck aisle | -11 | C |   |

**Sheet: Downtime**

| Goal 4: unplanned downtime |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Breakdown hours per 1,000 key-on hours. Ashbrook 2025 records and the HR50E fleet (C. Willis, 13 February 2026). |   |   |   |   |   |   |   |   |   |
|   | All trucks, all ages |   |   |   |   | Trucks under 6,000 h |   |   |   |
| System on the LPG truck | Carries over to electric? | Breakdowns | Down (h) | Waiting for parts (h) | Down per 1,000 h | Breakdowns | Down (h) | Waiting for parts (h) | Down per 1,000 h |
| Engine and fuel | 0 | 102 | 942.6 | 477.2 | 6.6706 | 16 | 110.3 | 42.7 | 2.9857 |
| Cooling and exhaust | 0 | 30 | 302.5 | 172.1 | 2.1407 | 3 | 21.8 | 9.6 | 0.5901 |
| Transmission | 0 | 33 | 326.1 | 167.2 | 2.3077 | 7 | 60.1 | 22.7 | 1.6269 |
| Electrical | 1 | 27 | 251.3 | 142.1 | 1.7784 | 2 | 11.8 | 7.7 | 0.3194 |
| Hydraulics | 1 | 81 | 838.8 | 457.8 | 5.936 | 11 | 108.3 | 64.3 | 2.9316 |
| Mast and carriage | 1 | 27 | 267.4 | 124.2 | 1.8923 | 3 | 32.8 | 20 | 0.8879 |
| Pallet handler | 1 | 37 | 338.7 | 178.1 | 2.3969 | 8 | 106.2 | 70.4 | 2.8748 |
| Brakes and steering | 1 | 26 | 187 | 61 | 1.3234 | 1 | 3.4 | 0 | 0.092 |
| LPG total, breakdowns only |   | 363 | 3454.4 | 1779.7 | 24.4461 | 51 | 454.7 | 237.4 | 12.3084 |
| Of Electrical: alternator, not on the electric truck |   | 7 | 88.1 | 61.6 | 0.6235 | 1 | 9.6 | 7.6 | 0.2599 |
| Key-on hours |   |   | 141307 |   |   |   | 36942.2 |   |   |
| Damage from impact (not in the goal) |   | 104 | 978.6 |   | 6.9253 |   |   |   |   |
| HR50E electric-only systems | Multiplier | Breakdowns | Down (h) | Waiting for parts (h) | Down per 1,000 h |   |   |   |   |
| Battery, contactors, controls | 1 | 44 | 496 | 322 | 1.2277 |   |   |   |   |
| Charge port, cable, charger link | 2 | 68 | 381 | 176 | 1.8861 |   |   |   |   |
| Drive and pump inverters, motors | 1 | 29 | 305 | 201 | 0.755 |   |   |   |   |
| DC/DC and high-voltage harness | 1 | 17 | 129 | 74 | 0.3193 |   |   |   |   |
| Total, with multipliers |   | 226 | 1692 | 949 | 4.1881 |   |   |   |   |
| Key-on hours, 118 trucks, none past 6,000 h |   |   | 404000 |   |   |   |   |   |   |
| Electric truck, projected (h per 1,000 key-on h) | All ages | Under 6,000 h |   |   |   |   |   |   |   |
| Systems it shares with the LPG truck | 12.7035 | 6.8458 |   |   |   |   |   |   |   |
| Electric-only systems | 4.1881 | 4.1881 |   |   |   |   |   |   |   |
| Projected, parts ordered as today | 16.8917 | 11.0339 |   |   |   |   |   |   |   |
| Of that, waiting for parts | 8.7294 | 6.5393 |   |   |   |   |   |   |   |
| Removed by parts held on site | -6.9836 | -5.2315 |   |   |   |   |   |   |   |
| Projected, parts on site | 9.9081 | 5.8025 |   |   |   |   |   |   |   |
| LPG in 2025 | 24.4461 | 12.3084 |   |   |   |   |   |   |   |
| Half of it: the goal | 12.223 | 6.1542 |   |   |   |   |   |   |   |
| Projected cut | 0.5947 | 0.5286 |   |   |   |   |   |   |   |
| Cut without parts on site | 0.309 | 0.1035 |   |   |   |   |   |   |   |
| Share of parts waiting that must go to just reach the goal | 0.5348 | 0.7462 |   |   |   |   |   |   |   |
| Counting damage as well: 2025 total, goal total, cut | 31.3714 | 19.1484 | 0.3896 |   |   |   |   |   |   |
| What the pilot can and cannot prove |   |   |   |   |   |   |   |   |   |
| Pilot key-on hours | 18000 | Program plan rev 2 |   |   |   |   |   |   |   |
| Breakdowns expected, electric truck under 6,000 h | 21.7632 | Shared systems plus electric-only |   |   |   |   |   |   |   |
| Spread of down hours, standard deviation over mean | 0.85 | 2025 breakdowns |   |   |   |   |   |   |   |
| Uncertainty in the pilot rate, one standard error | 0.2813 | Breakdowns taken as random and independent |   |   |   |   |   |   |   |
| Pilot reading, low end (5%) | 3.1171 | If the truck truly runs at the projected rate |   |   |   |   |   |   |   |
| Pilot reading, high end (95%) | 8.4878 |   |   |   |   |   |   |   |   |
| Pilot gate, h per 1,000 h | 8 | Our choice |   |   |   |   |   |   |   |
| Chance a truck on projection passes | 0.9109 |   |   |   |   |   |   |   |   |
| Chance a truck no better than the LPG passes | 0.0918 | LPG trucks under 6,000 h |   |   |   |   |   |   |   |
| First full year, 45 trucks: one standard error | 0.1004 | About 141,000 key-on hours |   |   |   |   |   |   |   |
| What the parts kit must cover: 2025 waiting hours on systems that carry over |   |   |   |   |   |   |   |   |   |
| Fault | Breakdowns | Waiting for parts (h) | Share of waiting | Running total |   |   |   |   |   |
| O-ring leak at pump port | 15 | 113.4 | 0.1258 | 0.1258 |   |   |   |   |   |
| Handler hose worn through | 8 | 101.8 | 0.1129 | 0.2387 |   |   |   |   |   |
| Lift pump noisy, low flow | 20 | 95.2 | 0.1056 | 0.3443 |   |   |   |   |   |
| Lift hose burst at mast | 16 | 77.3 | 0.0857 | 0.43 |   |   |   |   |   |
| Side-shift bushing seized | 9 | 69.1 | 0.0766 | 0.5067 |   |   |   |   |   |
| Single/double cylinder drifting | 11 | 52.3 | 0.058 | 0.5647 |   |   |   |   |   |
| Parking brake will not hold | 10 | 48 | 0.0532 | 0.6179 |   |   |   |   |   |
| Fork positioner pin sheared | 9 | 46.8 | 0.0519 | 0.6698 |   |   |   |   |   |
| Dash dead, connector corroded | 7 | 44.8 | 0.0497 | 0.7195 |   |   |   |   |   |
| Handler will not spread | 8 | 42.3 | 0.0469 | 0.7664 |   |   |   |   |   |
| Tilt cylinder seal leaking | 13 | 39.1 | 0.0434 | 0.8098 |   |   |   |   |   |

… (12 more rows in the original file)

**Sheet: Life**

| Goal 2: battery life, truck by truck |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each truck repeats its 2025 work for seven years. A truck stays at its site (A. Rogers). |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Plug-ins in 7 years, busiest truck |   | 18116 |   |   |   |
| Most full cycles in 7 years |   |   | 3163.24 |   |   |   |   |   |   |   |
| Life if cells ran above 40 C |   |   | 1750 |   | Trucks past a 40 C+ life |   | 42 |   |   |   |
| Trucks past rated life |   |   | 0 |   | Most energy in a year (kWh) |   | 23136.8 |   |   |   |
| Truck | Site | Meter h, 1 Jan 2025 | Key-on h, 2025 | Shifts, 2025 | Energy, 2025 (kWh) | Full cycles a year | Full cycles in 7 years | Within rated life? | Capacity left, year 7 | Key-on h below 6,000 |
| L4101 | CLE | 2763 | 2878.77 | 548 | 15285.9 | 298.552 | 2089.87 | OK | 0.8806 | 2878.77 |
| L4102 | CLE | 6675 | 2928.78 | 539 | 15937 | 311.269 | 2178.89 | OK | 0.8755 | 0 |
| L4103 | CLE | 14137 | 2930.93 | 541 | 15869.6 | 309.954 | 2169.68 | OK | 0.876 | 0 |
| L4104 | CLE | 2940 | 2971.78 | 535 | 16376.4 | 319.852 | 2238.96 | OK | 0.8721 | 2971.78 |
| L4105 | CLE | 17284 | 3028.11 | 546 | 16634.3 | 324.889 | 2274.22 | OK | 0.87 | 0 |
| L4106 | CLE | 16376 | 3113.51 | 553 | 17284.4 | 337.586 | 2363.1 | OK | 0.865 | 0 |
| L4107 | COL | 3101 | 3775.02 | 638 | 21519.7 | 420.307 | 2942.15 | OK | 0.8319 | 2899 |
| L4108 | COL | 14979 | 3694.02 | 627 | 20987.2 | 409.906 | 2869.34 | OK | 0.836 | 0 |
| L4109 | COL | 8809 | 3924.2 | 634 | 23136.8 | 451.892 | 3163.24 | OK | 0.8192 | 0 |
| L4110 | COL | 7864 | 3621.7 | 637 | 20090.1 | 392.385 | 2746.69 | OK | 0.843 | 0 |
| L4111 | COL | 16823 | 3804.82 | 647 | 21540.7 | 420.716 | 2945.01 | OK | 0.8317 | 0 |
| L4112 | COL | 12911 | 3890.3 | 639 | 22562.8 | 440.679 | 3084.75 | OK | 0.8237 | 0 |
| L4113 | COL | 611 | 3845.85 | 633 | 22231.5 | 434.21 | 3039.47 | OK | 0.8263 | 3845.85 |
| L4114 | COL | 3965 | 3865.5 | 631 | 22659.2 | 442.563 | 3097.94 | OK | 0.823 | 2035 |
| L4115 | COL | 1586 | 3661.73 | 629 | 20577.6 | 401.906 | 2813.34 | OK | 0.8392 | 3661.73 |
| L4116 | DUL | 9311 | 3105.94 | 546 | 17609.4 | 343.934 | 2407.54 | OK | 0.8624 | 0 |
| L4117 | DUL | 19452 | 2706.53 | 529 | 14414.5 | 281.534 | 1970.74 | OK | 0.8874 | 0 |
| L4118 | DUL | 7516 | 3122.5 | 552 | 17606 | 343.867 | 2407.07 | OK | 0.8625 | 0 |
| L4119 | DUL | 15136 | 2769.71 | 542 | 14852.3 | 290.084 | 2030.59 | OK | 0.884 | 0 |
| L4120 | ERI | 11064 | 1355.05 | 251 | 7338.66 | 143.333 | 1003.33 | OK | 0.9427 | 0 |
| L4121 | ERI | 6990 | 1219.11 | 249 | 6290.61 | 122.864 | 860.045 | OK | 0.9509 | 0 |
| L4122 | ERI | 1276 | 1398.65 | 258 | 7565.69 | 147.767 | 1034.37 | OK | 0.9409 | 1398.65 |
| L4123 | GRB | 1837 | 2928.8 | 549 | 15834.8 | 309.274 | 2164.92 | OK | 0.8763 | 2928.8 |
| L4124 | GRB | 7207 | 3163.9 | 546 | 17981.7 | 351.206 | 2458.44 | OK | 0.8595 | 0 |
| L4125 | GRB | 2310 | 2816.25 | 541 | 15044.9 | 293.846 | 2056.93 | OK | 0.8825 | 2816.25 |
| L4126 | GRB | 4224 | 2843.76 | 547 | 15124.5 | 295.401 | 2067.81 | OK | 0.8818 | 1776 |
| L4127 | GRB | 12421 | 2815.18 | 539 | 14993.1 | 292.834 | 2049.84 | OK | 0.8829 | 0 |
| L4128 | IND | 4894 | 3712.83 | 634 | 20931.3 | 408.814 | 2861.7 | OK | 0.8365 | 1106 |
| L4129 | IND | 8390 | 3711.83 | 639 | 20880.8 | 407.829 | 2854.8 | OK | 0.8369 | 0 |
| L4130 | IND | 15667 | 3749.11 | 623 | 21630.7 | 422.474 | 2957.32 | OK | 0.831 | 0 |
| L4131 | IND | 13301 | 3928.86 | 643 | 22869.1 | 446.661 | 3126.63 | OK | 0.8213 | 0 |
| L4132 | IND | 14461 | 3620.69 | 643 | 20033.4 | 391.277 | 2738.94 | OK | 0.8435 | 0 |
| L4133 | IND | 10412 | 3641.54 | 639 | 20274.3 | 395.983 | 2771.88 | OK | 0.8416 | 0 |
| L4134 | IND | 9978 | 3709.97 | 637 | 20898.1 | 408.166 | 2857.17 | OK | 0.8367 | 0 |
| L4135 | PIT | 2116 | 3129.16 | 541 | 17630.3 | 344.342 | 2410.39 | OK | 0.8623 | 3129.16 |
| L4136 | PIT | 13704 | 2950.86 | 532 | 16235 | 317.09 | 2219.63 | OK | 0.8732 | 0 |
| L4137 | PIT | 939 | 2924.26 | 553 | 15594 | 304.57 | 2131.99 | OK | 0.8782 | 2924.26 |
| L4138 | PIT | 3429 | 2812.29 | 537 | 14841 | 289.863 | 2029.04 | OK | 0.8841 | 2571 |
| L4139 | PIT | 7042 | 3043.71 | 545 | 16690.8 | 325.993 | 2281.95 | OK | 0.8696 | 0 |
| L4140 | PIT | 12827 | 3148.26 | 542 | 17732.8 | 346.344 | 2424.41 | OK | 0.8615 | 0 |
| L4141 | TOL | 9770 | 3215.42 | 557 | 18101 | 353.535 | 2474.75 | OK | 0.8586 | 0 |
| L4142 | TOL | 10150 | 2717.05 | 527 | 14322.4 | 279.734 | 1958.14 | OK | 0.8881 | 0 |
| L4143 | TOL | 17939 | 2952.9 | 555 | 15825.4 | 309.09 | 2163.63 | OK | 0.8764 | 0 |
| L4144 | TOL | 18832 | 2977.35 | 540 | 16267.1 | 317.716 | 2224.01 | OK | 0.8729 | 0 |
| L4145 | TOL | 8140 | 3180.5 | 546 | 17986 | 351.289 | 2459.02 | OK | 0.8595 | 0 |
| Total |   |   | 141307 | 25059 |   |   |   |   |   | 36942.2 |

**Sheet: Dates**

| Goal 7 and the date each goal is known |   |   |   |
|---|---|---|---|
| Program plan revision 2, 4 March 2026. |   |   |   |
| Milestone | Date | Days to peak 2029 | What it fixes |
| Goals adopted | 2026-03-31 | 1147 | Goals frozen |
| Module aging rig starts | 2026-06-01 | 1085 | ASSUMED first day. Plan says June 2026 |
| Mule 2 ready | 2026-11-02 | 931 | Trial battery bays, heating, cooling, charging |
| Concept freeze | 2027-04-30 | 752 | Modules, bay, counterweight pattern, pump type |
| Design freeze | 2027-12-17 | 521 | Tooling ordered the same week |
| Four prototypes ready | 2028-03-06 | 441 | First trucks at true weight |
| Pilot starts | 2028-06-05 | 350 | Eight trucks: Columbus 4, Duluth 2, Cleveland 2 |
| Pilot ends | 2029-01-26 | 115 |   |
| Release for production | 2029-02-09 | 101 | Steering group decides |
| First production trucks | 2029-04-16 | 35 |   |
| All 45 delivered | 2029-05-11 | 10 |   |
| Peak 2029 starts | 2029-05-21 | 0 | Monday before Memorial Day |
| Slack between last delivery and peak (days) | 10 |   |   |
| Pilot end to release (days) | 14 |   |   |
| Tooling order to first weighed truck (days) | 80 |   |   |
| Battery aging rig |   |   |   |
| Full cycles a year on the rig | 900 |   | Program plan, Test resources |
| Cycles on the rig at release | 2424.64 |   | Of 3,500 rated |
| Capacity the rig module must still have then | 0.8614 |   | Straight line from 100% new to 80% at 3,500 cycles |
| Date the rig passes the busiest truck's 7-year total | 2029-12-05 17:57 |   |   |
| Date the rig reaches 3,500 | 2030-04-21 10:00 |   |   |
| Busiest truck, cycles a year | 451.892 |   | The rig runs at about twice the rate of any truck, so it stays ahead of the fleet |
| Pedestrian warning distance at 10 mph |   |   |   |
| Speed (mph) | 10 |   |   |
| Time to react (s) | 1 |   | ASSUMED |
| Braking (g) | 0.25 |   | ASSUMED. No brake test is in the folder |
| Distance to stop (ft) | 28.0276 |   | Goal 8 uses 30 ft |
| When each goal is known |   |   |   |
| Goal and test | First read | Verdict | How it fits the plan |
| 1 Same job: dock course, full lift | 2026-12-18 | 2028-04-28 | Mule 2 with five modules, then four prototypes from 6 March 2028 |
| 2 Power: every shift worked | 2027-07-30 | 2029-01-26 | Mule 2 at Columbus in July, battery held to 80%. Then the pilot |
| 2 Power: battery life | 2029-02-09 | 2029-12-31 | Aging rig. At release it is at about 2,400 cycles |
| 3 Weight: scale and axle plates | 2027-12-17 | 2028-03-31 | Weighed parts at design freeze, then four prototypes on the scale |
| 4 Downtime | 2029-01-26 | 2030-05-31 | Pilot gate, then 12 months of the full fleet from 11 May 2029 |
| 5 Noise: TP-114 | 2027-04-30 | 2028-04-28 | Quieter pump on mule 2 by concept freeze, then prototypes |
| 6 Cold | 2027-02-26 | 2029-01-26 | Cold room in January 2027, Duluth in February, then the pilot winter |
| 6 Hot | 2027-07-30 | 2029-01-26 | Hot bay opens May 2027, Columbus in July, then the pilot summer of 2028 |
| 7 In time for peak | 2029-02-09 | 2029-05-11 | Release, then last delivery |
| 8 Safety | 2027-04-30 | 2028-05-26 | Tilt table, listing and warning trial, before the first pilot truck works on 5 June 2028 |
| Mule 2 is one truck. Its calendar |   |   |   |
| 2 Nov to 18 Dec 2026 |   |   | Cleveland: work rate, energy and charging with five modules |
| January 2027 |   |   | Cold room at -30 C |
| February 2027 |   |   | Duluth, outdoors |
| March 2027 |   |   | Pittsburgh: pedestrian warning trial |
| April 2027 |   |   | Noise bay with the quieter pump, then concept freeze on the 30th |
| May and June 2027 |   |   | Hot bay at 36 C |
| July 2027 |   |   | Columbus: three shifts, Ashbrook operators, plug-ins timed |

**Sheet: WhatIf**

| What happens if an assumption is wrong |   |   |   |   |
|---|---|---|---|---|
| Saved results: end-of-life battery unless stated. Each line is one change on the Assumptions or Sites sheet; make the same change there to repeat it. |   |   |   |   |
| Change | Shifts that hit the reserve, of 25,059 | Per 1,000 shifts | Columbus and Indianapolis share | What it tells us |
| As issued | 6 | 0.2394 | 0.6667 | Six shifts in a year, with every battery at 80% |
| New battery | 0 | 0 | 0 |   |
| 4 minutes lost at each plug-in, not 3 | 138 | 5.507 | 0.9275 | Plug-in time is the most sensitive number we have |
| 5 minutes lost at each plug-in | 1241 | 49.5231 | 0.9589 | The plug has to be where the truck parks |
| Lunch and handover only (two plug-ins) | 4039 | 161.18 | 0.9054 | Fewer plug-ins would spare the charge port, but three-shift work fails |
| Skip break 1 | 961 | 38.3495 | 0.9334 | All four breaks are needed at the three-shift sites |
| 12.5 mph (setting D) | 97 | 3.8709 | 0.732 | Costs energy for speed the sites do not allow |
| 4 modules | 2408 | 96.0932 | 0.9655 | Fails at Columbus and Indianapolis |
| 6 modules | 0 | 0 | 0 | Works, but breaks the trailer plate |
| No battery cooling: charging at 0.5C in Columbus and Indianapolis all year | 4130 | 164.811 | 0.9995 | Overstated for winter. Shows why cooling is fitted |
| No battery heating at Duluth: charging at 0.2C all year | 980 | 39.1077 | 0.0041 | Overstated for summer. Shows why heating is fitted |
| 5% more work than 2025 | 39 | 1.5563 | 0.641 | Above the goal of 1 in 1,000, at end of life |
| 5% more work, new battery | 11 | 0.439 | 1 | Within the goal |
| 10% more work than 2025 | 277 | 11.0539 | 0.8051 | Busiest trucks would need rotating |
| A shift "hits the reserve" when the battery reaches 10%. The truck then cuts lift and limits travel; it does not stop dead. |   |   |   |   |

**Sheet: OpenPoints**

| What we assumed, and where the records disagree |   |   |   |
|---|---|---|---|
| No. | Point | What we did | What would change the answer |
| 1 | Survey says indoor trucks stand at 12 C or warmer. The log has the aisle as low as -13 C at sites other than Duluth. | Took both as true: parked warm, working cold. Heating goes on every truck, and cold-battery limits apply to every shift below 10 C. | Nothing. The goal covers either reading. |
| 2 | 82 of 25,059 outdoor or aisle temperatures are blank. | Filled with the same site and day, or the day before. Filled cells are gray in Log. | Changes energy by less than 1% on those shifts. |
| 3 | The log has no line for a truck that was down or parked all shift. | Treated the truck as plugged in for that time. | Nothing at the three-shift sites in peak, where trucks rarely miss a shift. |
| 4 | The 3 minutes per plug-in was set by trained technicians with the plug at the truck. | Made it a goal for Ashbrook operators, to be timed at Columbus in July 2027. | See WhatIf. At 4 minutes the aged truck misses the goal. |
| 5 | Plug-in time comes out of the paid break. | Amy Rogers reports operators will do it. We ask Ashbrook to confirm it in writing. | If it comes out of working time, 12 minutes a shift is about 3% of the work. |
| 6 | Energy figures are from mule 1, whose weight was not representative. | Used as they stand. | Mule 2 repeats them by December 2026. |
| 7 | Rev C has no line for heating or cooling hardware. | Allowed 145 lb with growth, in the battery bay. | Above 145 lb the loaded front axle passes 15,000 lb. |
| 8 | Axle loads use a 200 lb operator, as rev C does, and a level truck, as the trailer plate does. | Kept the same basis for both trucks. | Each extra 100 lb of operator adds about 48 lb to the front axle, on either truck. |
| 9 | Hoses are said to be held on site, but hose jobs waited 179 h for parts in 2025. | Counted the waits as recorded. The parts kit includes hoses. | None. |
| 10 | No HR50E truck has passed 6,000 h. | Used its failure rate at all ages. Tested at double the rate after 6,000 h. | Set cell "after 6,000 h" to 2.0: the fleet average lands on the goal with nothing spare. |
| 11 | More than half of HR50E charge port failures came from sites that plug in more than twice a shift. Their share of hours is not given. | Doubled the port failure rate. | Set the multiplier on Assumptions. |
| 12 | The break agreement ends 30 June 2030. The trucks work to 2036. | Assumed the same breaks for seven years. | Shorter breaks at Columbus or Indianapolis in peak break goal 2. |
| 13 | 2025 workload is repeated for seven years. | No growth assumed. | See WhatIf, 5% and 10% more work. |
| 14 | The hot bay opens in May 2027, after concept freeze on 30 April. | Module count is fixed on weight and energy. Cooling is proven by 30 July 2027, before design freeze. | If cooling needs over 145 lb, the weight goal fails and comes back to the steering group. |
| 15 | Battery aging tests finish after the trucks are delivered. | Set a capacity check at release and a final date of 31 December 2029. | See Dates. |
| 16 | No quieter pump has been measured. | Held the goal. The mule with its pump run from outside is 14.7 dB quieter than the HR65L, so the pump is the whole gap. | Known at concept freeze. |
| 17 | The log gives shift averages, not the hottest hour. | Set 36 C held for six days as the test. The hottest three-day average in 2025 was 31.2 C. | None expected. The battery takes about 30 h to follow the air. |

… (2 more sheets in the original file: Log, WorkOrders)

## Lakeline\_technical\_goals.docx

[Open the file](output/Lakeline_technical_goals.docx) · Word document, 103 KB

For the joint steering group, 31 March 2026. Issued 24 March 2026.  
From Samantha Bergstrom, Engineering Manager, Electric Counterbalance, Halvorsen-Reed. To Leticia Alvarez, Director of Fleet Engineering, Ashbrook.

#### The decision

An electric truck can take over from the HR65L at all eight sites before the summer 2029 peak. **Please adopt the eight goals below.**

Two lines of the outline have to move. The truck cannot work every shift on one charge, so it will also charge during breaks. It will weigh 540 lb more than the LPG truck. The other five lines hold, and goal 8 covers safety.

| **Goal**                        | **The number**                                                                                                                       | **We know by**                          | **Outline**              |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|--------------------------|
| **1. Same job**                 | Lifts 4,850 lb to 158 in with the pallet handler on. Moves at least 61.8 pallets per key-on hour.                                    | 28 Apr 2028                             | Holds                    |
| **2. Never short of power**     | At most 1 shift in 1,000 runs the battery down to its 10% reserve, with a plug-in at all four breaks. One battery lasts seven years. | 26 Jan 2029. Battery life: 31 Dec 2029  | **Moves**                |
| **3. Weight**                   | At most 10,740 lb. At most 15,000 lb on the front axle with handler and full load.                                                   | 31 Mar 2028                             | **Moves**, up 540 lb     |
| **4. Half the downtime**        | At most 12.2 hours lost to breakdowns per 1,000 key-on hours. The 2025 figure is 24.4. While trucks are new, at most 6.2.            | 31 May 2030 for new trucks, then yearly | Holds                    |
| **5. Half as loud**             | 73 dB(A) at the operator's ear. The LPG truck is 83.                                                                                 | 28 Apr 2028                             | Holds, but not yet shown |
| **6. Every site, every season** | Works from -30 C to 36 C. All 45 trucks are built the same.                                                                          | 26 Jan 2029                             | Holds                    |
| **7. Before the peak**          | 45 trucks working at eight sites by 11 May 2029.                                                                                     | 11 May 2029                             | Holds, 10 days to spare  |
| **8. Safe**                     | Passes the tilt table. Tops out at 10 mph. Warns people at 30 ft.                                                                    | 26 May 2028                             | Holds                    |

Three things to know before you vote:

- **Goals 2 and 4 depend on Ashbrook.** Operators must plug in at every break, and parts must be held at the sites. The full list is under "What we need from Ashbrook".

- **Goal 5 needs a quieter lift pump than the one we have tested.** We will know by 30 April 2027 whether we have it.

- **Goal 3 has no room left in it.** Our estimate with every allowance used is 14,994 lb against a limit of 15,000 lb.

#### Why five battery modules

The battery comes in modules of 10.24 kWh. More modules mean longer running and more weight. We replayed all 25,059 shifts in Ashbrook's 2025 log with each size of battery, worn to the end of its life. **Five is the only number that works.**

(picture)

Axle figures include 145 lb for battery heating, cooling and weight growth. A shift runs short when the battery reaches its 10% reserve and the truck slows itself down.

With four modules, about one shift in ten runs short, nearly all at Columbus and Indianapolis. The batteries in the hardest-worked trucks there would also wear out before seven years. With six, even with nothing added for heating or cooling, the loaded front axle passes the 15,000 lb floor plate on your older 48 ft shuttle trailers. Those run at all eight sites until 2032, and a truck may meet any trailer on any shift.

#### The two lines that move

|                        | **One charge, one shift**                                                                                                                                                          | **No heavier than the LPG truck**                                                                                   |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| **What changes**       | One charge plus a plug-in at both breaks, lunch and handover.                                                                                                                      | The truck weighs up to 10,740 lb. The LPG truck weighs 10,200 lb.                                                   |
| **By how much**        | 48 minutes of charging a shift, inside the 60 minutes when trucks already stand. No working time is used. With an old battery, up to 1 shift in 1,000 may still have to slow down. | 540 lb, or 5.3%. Of that, 450 lb is the battery and its balance, and 90 lb is what heating, cooling and growth add. |
| **Why**                | Covering every 2025 shift on one charge takes seven modules when the battery is old. That is 341 lb over the trailer plate.                                                        | Even three modules, the fewest that balance the truck, make it heavier than the HR65L. Three cannot do the work.    |
| **What Ashbrook gets** | No battery rooms and no swaps. Columbus and Indianapolis can run three shifts. One battery should last the seven years you keep a truck.                                           | Those same gains, and a loaded truck still within the plate of every trailer you run.                               |

#### The goals

##### Goal 1. The same job

| **Number**       | 4,850 lb at a 24 in load center, pallet handler on, to 158 in. At least 61.8 pallets per key-on hour on our copy of an Ashbrook dock.                                                    |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Applies when** | Top speed 10 mph, loaded lift 105 ft/min, battery above its 10% reserve.                                                                                                                 |
| **Met when**     | Four prototypes make the lift, and average 61.8 or better over nine runs by three operators with an HR65L running beside them. In the pilot, they match the LPG trucks at the same site. |
| **We know by**   | First read 18 December 2026 on our second test truck (mule 2). Verdict 28 April 2028.                                                                                                    |

The 4,850 lb is your heaviest load, and 158 in is your highest stack. Our first test truck moved 62.4 pallets an hour against 61.8 for the HR65L.

**The truck will do 10 mph, not the 12.5 the operators asked for.** Your yard limit is 10, and in 97% of 2025 shifts no truck went faster. At 12.5 mph, the truck uses 14% more energy per mile and goal 2 fails.

##### Goal 2. Never short of power

| **Number**       | At most 1 shift in 1,000 reaches the 10% reserve. One battery lasts seven years of front-line work.                                                                                                                                  |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Applies when** | 2025 workload, and the shifts and site power in Amy's survey. Battery worn to 80% of its first capacity. Plugged in at all four breaks, losing no more than 3 minutes each time. One full charge a week, held two hours.             |
| **Met when**     | Pilot: no more than 3 of about 3,000 shifts reach the reserve, with two Columbus trucks limited to 80% battery. Life: a module on our test rig passes 3,163 full cycles, the most any truck would use in seven years, with 80% left. |
| **We know by**   | First read 30 July 2027, at Columbus. Verdict 26 January 2029. Battery life 31 December 2029.                                                                                                                                        |

On the 2025 log, 6 shifts in 25,059 reach the reserve with old batteries and none with new ones. **Plug-in time matters most.** Our technicians lost 3 minutes each time. At 4 minutes, 138 shifts run short and the goal is missed, so we will time Ashbrook operators at Columbus before the design is frozen.

There is little room for growth. With 5% more work, an old battery runs short in 1.6 shifts per 1,000. A new one still meets the goal. The battery-life test ends after the trucks arrive, but the rig ages modules twice as fast as your busiest truck, so we would see trouble first. At release the module must still hold 86%.

##### Goal 3. Weight

| **Number**       | At most 10,740 lb ready to work. At most 15,000 lb on the front axle with the handler and 4,850 lb. |
|------------------|-----------------------------------------------------------------------------------------------------|
| **Applies when** | 200 lb operator aboard, truck level. Service weight is on bare forks.                               |
| **Met when**     | All four prototypes pass on the scale.                                                              |
| **We know by**   | First read 17 December 2027, from part weights. Verdict 31 March 2028.                              |

The HR65L puts 14,456 lb on its front axle with the same load. The new truck may put up to 544 lb more. We order tooling 80 days before we can weigh a complete truck, so **we will not release the tooling order if the part weights add up to more than 15,000 lb on the front axle.** If they do, we shorten the mast first. It reaches 189 in, and no site lifts above 158.

##### Goal 4. Half the downtime

| **Number**       | At most 12.2 hours lost to breakdowns per 1,000 key-on hours across the fleet. While trucks are under 6,000 hours, at most 6.2.                                               |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Applies when** | Counted as Ashbrook counts now: waiting for a technician, waiting for parts, and hands-on time. Impact damage is left out. A parts kit is held at every site.                 |
| **Met when**     | Twelve months of all 45 trucks come in at 6.2 or less. Before that, the pilot must come in at 8.0 or less for the trucks to be released.                                      |
| **We know by**   | Pilot gate 26 January 2029. Verdict for new trucks 31 May 2030. The 12.2 is checked every year after that, and the fleet reaches the age of today's LPG trucks in about 2032. |

New trucks break down less whatever drives them. Your LPG trucks under 6,000 hours lost 12.3 hours, so new electric trucks are held to half of that. The pilot is too short to prove 6.2, because we expect only about 22 breakdowns. The 8.0 gate is there to catch a truck that is no better than the LPG.

Dropping the engine, cooling system and transmission is not enough. With parts ordered as they are today, electric trucks would cut downtime by about 31%. Waiting for parts was half of all breakdown hours in 2025. **A kit on site that removes 80% of that wait takes us to about 9.9 hours.** For new trucks, the estimate is 5.8.

Two cautions. If you count impact damage too, the total falls 39%, from 31.4 to 19.1 hours. And none of our electric trucks has passed 6,000 hours. If their electrical faults double after that, we only just reach 12.2.

##### Goal 5. Half as loud

| **Number**       | 73 dB(A) at the operator's ear. The HR65L measures 83.2. People hear a 10 dB drop as half as loud.             |
|------------------|----------------------------------------------------------------------------------------------------------------|
| **Applies when** | Our published noise cycle (TP-114), lifting at 105 ft/min, with battery cooling and the warning sound running. |
| **Met when**     | The average of five runs on a prototype is 73 or less.                                                         |
| **We know by**   | First read 30 April 2027, when we choose the pump. Verdict 28 April 2028.                                      |

The first test truck measured 76.7. The lift pump is the whole gap: with the pump run from outside the truck, the figure was 68.5. The pump must lift at 78 dB(A) or less, and today's lifts at 83. Lifting more slowly would help the noise but fail goal 1, so we are changing the pump. If it falls short, I will bring the measured figure to Zachary and Gary by 30 April 2027.

##### Goal 6. Every site, every season

| **Number**       | Full work from -30 C outdoors to 36 C at the truck aisle, with the battery kept between 10 C and 40 C. One build for all 45 trucks.                                           |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Applies when** | Plugged in whenever parked. Heating and cooling run from the charger.                                                                                                         |
| **Met when**     | Cold: two shifts' work after a night on charge at -30 C. Hot: six days of three-shift work at 36 C with the battery at 40 C or below. Then no temperature stops in the pilot. |
| **We know by**   | Cold first read 26 February 2027, at Duluth. Hot first read 30 July 2027, at Columbus. Verdict 26 January 2029.                                                               |

**Every truck gets a battery heater and battery cooling.** At -30 C, a truck left unplugged at Duluth from Saturday night would start Monday with its battery at about -14 C, and it cannot charge below freezing. About 250 watts keeps it warm. At 36 C without cooling, the battery would reach 48 C, and it cannot charge above 45. The coldest shift in the log averaged -23 C, and Amy warns that early mornings are colder. The truck aisles at Green Bay and Pittsburgh also fell to -13 C, so this is not a Duluth special.

##### Goal 7. Before the summer 2029 peak

| **Number**       | 45 trucks working at eight sites by 11 May 2029. Peak starts 21 May.           |
|------------------|--------------------------------------------------------------------------------|
| **Applies when** | Goals frozen on 31 March 2026. All 45 charging positions live by 2 April 2029. |
| **Met when**     | The last truck is signed off at its site.                                      |
| **We know by**   | Release decision 9 February 2029. Verdict 11 May 2029.                         |

Ten days is all the slack there is. We will deliver Columbus and Indianapolis first, because they run three shifts in peak.

##### Goal 8. Safe

| **Number**       | Holds at least 1.40 times the tipping moment of its rated load, as the HR65L does. Top speed 10 mph. A person behind a three-high stack notices the truck at 30 ft or more. |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Applies when** | Rated load 6,500 lb on bare forks, and the handler load in goal 1.                                                                                                          |
| **Met when**     | It passes the tilt table with and without the handler, and is listed to UL 583 with a UL 2580 battery. In the warning trial, 19 passes in 20 are noticed at 30 ft.          |
| **We know by**   | Warning trial at Pittsburgh in March 2027. Verdict 26 May 2028, before any pilot truck works.                                                                               |

The outline does not mention pedestrians. The electric truck is 13 dB quieter when traveling, your people share every aisle with trucks, and Pittsburgh has had two near misses since September. Every truck will have a warning light and sound. We estimate 28 ft to stop from 10 mph, using assumed braking figures that we will check on the prototypes.

#### What we need from Ashbrook

| **What**                                                                                                                                                                                                                                                                          | **By**                                  | **For goal** |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|--------------|
| **Time the breaks.** At Columbus and Indianapolis, log how long trucks really stand at each break during the 2026 peak.                                                                                                                                                           | 15 Sep 2026                             | 2            |
| **Agree the plug-ins in writing with the operators' side:** both breaks, lunch and handover, inside the break. The present agreement ends 30 June 2030 and the trucks work to 2036. The next one must keep those four stops at Columbus and Indianapolis in peak.                 | 30 Apr 2027                             | 2            |
| **Fit charging positions where trucks park now,** at the power in the survey. No new electrical service is needed. Fit one at Duluth by 1 February 2027 and one at Columbus by 1 July 2027 for trials. Fit eight by 15 May 2028 for the pilot: Columbus 4, Duluth 2, Cleveland 2. | All 45 by 2 Apr 2029                    | 2, 6, 7      |
| **Keep positions live day and night, weekends included,** and trucks plugged in whenever parked. At Duluth, a cold battery will not charge.                                                                                                                                       | From first use                          | 2, 6         |
| **Give each site a parts store and a named owner.** We supply the parts list. Hoses are already held on site, yet hose repairs waited 179 hours for parts in 2025.                                                                                                                | Pilot sites 15 May 2028, all 2 Apr 2029 | 4            |
| **Inspect the floors of the 146 older 48 ft shuttles.** Confirm each still carries its 15,000 lb plate and take out any that does not.                                                                                                                                            | 31 Mar 2028                             | 3            |
| **Host mule 2** at Duluth in February, Pittsburgh in March and Columbus in July.                                                                                                                                                                                                  | 2027                                    | 2, 6, 8      |
| **Tell operators the truck tops out at 10 mph,** and keep enforcing 10 in the yard and 8 indoors.                                                                                                                                                                                 | Before the pilot                        | 1, 8         |
| **Ask us before adding a third shift** anywhere but Columbus and Indianapolis. The 40 kW sites could not keep up in peak.                                                                                                                                                         | Ongoing                                 | 2            |
| **Keep each LPG truck** until its replacement has worked ten shifts.                                                                                                                                                                                                              | Apr to May 2029                         | 7            |

#### What could still go wrong

| **Risk**                                      | **When we find out**                         | **What we do**                                                               |
|-----------------------------------------------|----------------------------------------------|------------------------------------------------------------------------------|
| The quieter pump is not quiet enough          | 30 Apr 2027                                  | Goal 5 goes back to Zachary and Gary with the measured figure. Goal 1 stays. |
| Operators need more than 3 minutes to plug in | 30 Jul 2027                                  | We redesign the plug and cable before design freeze on 17 December 2027.     |
| Heating, cooling and growth exceed 145 lb     | 17 Dec 2027                                  | We hold the tooling order and take weight out of the mast.                   |
| Electrical faults climb after 6,000 hours     | From late 2029, on the Columbus pilot trucks | We report the trend at each review and add the failing parts to the kit.     |

#### What we assumed

The assumptions that matter most: the 2025 workload repeats for seven years; breaks stay as they are after June 2030; plugging in comes out of break time; a site parts kit removes 80% of the wait for parts; and four plug-ins a shift double the charge port failures seen on our HR50E trucks. The heating and cooling weight is an allowance, because nobody has designed the parts yet. The workbook lists all 17, with the cells where Amy can change them.

After 31 March, any change to a goal goes to Zachary Perez and Gary Weber.
