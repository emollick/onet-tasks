# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Electric\_bus\_battery\_workbook.xlsx

[Open the file](output/Electric_bus_battery_workbook.xlsx) · Excel workbook, 536 KB

**Sheet: Summary**

| Electric bus batteries: bus by bus |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Measured March 2026. Numbers on this sheet are linked to the sheets behind it. Blue = typed in from the source files; black = calculated. |   |   |   |   |   |   |   |   |   |   |
| Bus | Dashboard % | True capacity % | True Ah at 25 °C | Under 80%? | What's really going on | Claim? | Last safe day to claim | What we do | Block from May 4 | Left at pull-in, 95 °F |
| E01 | 0.85 | 0.8819 | 308.663 | No | Healthy. Dashboard a little low. | Nothing to claim | 2026-05-20 | Nothing beyond the 100% limit. | 303 | 0.2033 |
| E02 | 0.77 | 0.8692 | 304.207 | No | Healthy. Dashboard estimate drifted after the 80% limit went in. Range loss is the limit plus a gauge that falls about 13% too fast. | Do not send | 2026-06-03 | Re-learn the dashboard before May 4. | 304 | 0.1924 |
| E03 | 0.76 | 0.7585 | 265.469 | Yes | One weak cell group (47, module 5) stops the whole pack early. Cause of the reduced-power trips. | SEND | 2026-07-18 | Claim by Apr 30. Pack out Jun 22. Light block until then. | 309 | 0.2526 |
| E04 | 0.78 | 0.7756 | 271.45 | Yes | Module 2 from E11 is out of step with the rest. The cells are good. Cause of the low-cell warnings. | Do not send | 2026-08-11 | Equalize Apr 17 to 27, then retest. | 308 | 0.2083 |
| E05 | 0.86 | 0.8891 | 311.173 | No | Battery healthy. Right rear brake has dragged since the Feb 6 cable job; 13-14% more traction energy. Pad nearly gone. | Nothing to claim | 2026-10-07 | Pull now. Fix brake. | 305 | 0.2086 |
| E06 | 0.79 | 0.8164 | 285.738 | No | Above 80%, but the closest to it. March test was on a cold pack and on D4, which reads low. | Do not send now | 2026-09-19 | Warm retest June or July. Last safe claim day Sep 19. | 307 | 0.2454 |
| E07 | 0.84 | 0.7745 | 271.068 | Yes | Worn below 80% across the pack. Replacement current sensor over-reads about 7% and hides it. It does not use more energy than the others. | SEND FIRST | 2026-05-06 | Claim by Apr 22. Fix sensor scaling. Pack out May 11. If needed, spare for 307-309 until then. | Spare to May 8 | - |
| E08 | 0.79 | 0.8946 | 313.099 | No | Healthy. Second-best pack we have. Dashboard estimate drifted. | Do not send | 2026-10-14 | Re-learn the dashboard before May 4. | 301 | 0.2167 |
| E09 | 0.83 | 0.8628 | 301.99 | No | Healthy. Tested on D4, so its meter figure is low; the bus figure is right. | Nothing to claim | 2026-11-04 | Nothing beyond the 100% limit. | 306 | 0.2238 |
| E10 | 0.93 | 0.9423 | 329.819 | No | Healthy. Best pack, newest bus. | Nothing to claim | 2027-08-14 | Keep for 302. | 302 | 0.1814 |
| Where to find things |   |   |   |   |   |   |   |   |   |   |
| Inputs |   | Constants, guide tables, fleet list |   |   |   |   |   |   |   |   |
| Capacity |   | March check worked out for each bus, and the close calls |   |   |   |   |   |   |   |   |
| Cells |   | Why E03 and E04 stop early; E04 equalizing time |   |   |   |   |   |   |   |   |
| Meters |   | Bus against dispenser: D4 and E07 |   |   |   |   |   |   |   |   |
| Energy |   | kWh per mile; E05 before and after the brake job |   |   |   |   |   |   |   |   |
| Blocks |   | Every bus on every block at 95 °F, assignments, cover |   |   |   |   |   |   |   |   |
| Claims |   | Who, when, what goes in the package |   |   |   |   |   |   |   |   |
| Shop plan |   | Jobs in order |   |   |   |   |   |   |   |   |
| Data\_… |   | Source rows the formulas read |   |   |   |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |   |   |   |
| 1. Plan is written as of Wednesday, April 15, 2026. E05 is assumed not to have had brake work since the Mar 19 PM; none is in the work orders. |   |   |   |   |   |   |   |   |   |   |
| 2. Buses start each block at 100%. Pack at 35 °C on a 95 °F day. Traction use on a hot day is the same per mile as January to March; heat only adds A/C. |   |   |   |   |   |   |   |   |   |   |
| 3. A/C at 4.2 kW for every key-on hour. Mornings will be cooler, so real days should come out a little better. |   |   |   |   |   |   |   |   |   |   |
| 4. E03, E06 and E07 are planned at March capacity. If the E03 weak group keeps falling at the pace since September, it would still clear block 309 in June. |   |   |   |   |   |   |   |   |   |   |
| 5. Norvane takes the full 10 and 25 working days. A few days each for removal and refit. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every constant used in the workbook, with the file it came from. Change a blue cell and the rest recalculates. |   |   |   |   |   |   |   |   |   |   |   |
| Constant | Value | Unit | Source |   |   |   |   |   |   |   |   |
| Rated capacity | 350 | Ah | Warranty 3.1 |   |   |   |   |   |   |   |   |
| Capacity Defect limit | 0.8 | of rated | Warranty 3.3 |   |   |   |   |   |   |   |   |
| Minimum capacity after Norvane repair | 0.85 | of rated | Warranty 3.5 |   |   |   |   |   |   |   |   |
| Average pack discharge voltage | 386 | V | SG-350 sec. 2 (25 to 40 °C) |   |   |   |   |   |   |   |   |
| Capacity factor on a 95 °F (35 °C) day | 1.01 | x | SG-350 Table 5 at 35 °C |   |   |   |   |   |   |   |   |
| Reserve at pull-in | 0.15 | of full | Latoya, planning notes |   |   |   |   |   |   |   |   |
| Planning temperature | 95 | °F | Latoya, planning notes |   |   |   |   |   |   |   |   |
| A/C load at planning temperature | 4.2 | kW | E25 data sheet HVAC table (use a temperature listed there) |   |   |   |   |   |   |   |   |
| 12 V (DC-DC) load | 0.8976 | kW | Average of all trips, trip file |   |   |   |   |   |   |   |   |
| Equalizing (bleed) current | 0.2 | A | SG-350 6.1 |   |   |   |   |   |   |   |   |
| Time lost plugging and unplugging at layover | 5 | min | Assumed |   |   |   |   |   |   |   |   |
| Norvane inspection charge if no defect found | 6200 | \$ | Warranty 5.4, plus freight both ways |   |   |   |   |   |   |   |   |
| Rental cutaway | 410 | \$/day | Latoya, planning notes |   |   |   |   |   |   |   |   |
| Brake pad replacement thickness | 3 | mm | E25 data sheet |   |   |   |   |   |   |   |   |
| Tables |   |   |   |   |   |   |   |   |   |   |   |
| SG-350 Table 5: mean pack temp °C | -10 | 0 | 5 | 10 | 15 | 20 | 25 | 35 | 45 |   |   |
| Fraction of 25 °C capacity | 0.75 | 0.86 | 0.905 | 0.94 | 0.965 | 0.985 | 1 | 1.01 | 1.01 |   |   |
| DS-E25 HVAC: outside air °F | 25 | 35 | 45 | 55 | 65 | 75 | 85 | 95 | 105 |   |   |
| Average HVAC kW | 7.4 | 5.8 | 3.6 | 1.5 | 0.3 | 1.2 | 2.8 | 4.2 | 5.4 |   |   |
| SG-350 Table 3: SOC % | 0 | 2 | 5 | 8 | 10 | 12 | 15 | 20 | 30 | 40 | 50 |
| Rested group V | 2.9 | 3.02 | 3.11 | 3.16 | 3.185 | 3.2 | 3.216 | 3.24 | 3.278 | 3.29 | 3.293 |
| (Table 3 continues to 100%; only the low end, where voltage is a good guide to charge, is used here.) |   |   |   |   |   |   |   |   |   |   |   |
| Fleet (fleet\_status\_2026-04-10.xlsx and September work orders) |   |   |   |   |   |   |   |   |   |   |   |
| Bus | Pack serial | In service | Warranty end per tracker | Odometer Apr 10 | Dashboard SOH % | Sept 2025 check, Ah | Sept pack °C |   |   |   |   |
| E01 | NES350-21A1187 | 2021-05-21 | 2026-05-21 | 78412 | 85 | 311 | 24 |   |   |   |   |
| E02 | NES350-21B1210 | 2021-06-04 | 2026-06-04 | 80155 | 77 | 307 | 24 |   |   |   |   |
| E03 | NES350-21C1233 | 2021-07-19 | 2026-07-19 | 79021 | 76 | 283 | 25 |   |   |   |   |
| E04 | NES350-21D1256 | 2021-08-12 | 2026-08-12 | 74390 | 78 | 318 | 25 |   |   |   |   |
| E05 | NES350-21E1279 | 2021-10-08 | 2026-10-08 | 71844 | 86 | 313 | 24 |   |   |   |   |
| E06 | NES350-21F1302 | 2021-09-20 | 2026-09-20 | 76230 | 79 | 287 | 24 |   |   |   |   |
| E07 | NES350-21G1325 | 2021-05-07 | 2026-05-07 | 81907 | 84 | 282 | 24 |   |   |   |   |
| E08 | NES350-21H1348 | 2021-10-15 | 2026-10-15 | 69655 | 79 | 316 | 24 |   |   |   |   |
| E09 | NES350-21J1371 | 2021-11-05 | 2026-11-05 | 70218 | 83 | 304 | 25 |   |   |   |   |
| E10 | NES350-22K0342 | 2022-08-15 | 2027-08-15 | 55871 | 93 | 333 | 24 |   |   |   |   |

**Sheet: Capacity**

| Capacity check, each bus |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Charge from first group at 2.80 V to first group at 3.60 V, converted to 25 °C (warranty 3.2, SG-350 Table 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus | Check date | Dispenser | Session | Meter total, Ah | Aux draw, Ah | BMS into pack, Ah | Mean pack temp °C | Table 5 factor | BMS at 25 °C, Ah | BMS, % of 350 | BMS over-read (Meters) | D4 fix | Meter into pack, Ah | Meter at 25 °C, Ah | Meter, % of 350 |
| E01 | 2026-03-07 | D2 | S60803 | 307 | 6.7667 | 301.57 | 18.0048 | 0.977 | 308.663 | 0.8819 | 1 | 1 | 300.233 | 307.295 | 0.878 |
| E02 | 2026-03-08 | D3 | S60804 | 300.7 | 5.5544 | 294.769 | 15.9934 | 0.969 | 304.207 | 0.8692 | 1 | 1 | 295.146 | 304.596 | 0.8703 |
| E03 | 2026-03-14 | D2 | S60850 | 265.2 | 4.9398 | 262.273 | 20.9869 | 0.988 | 265.469 | 0.7585 | 1 | 1 | 260.26 | 263.432 | 0.7527 |
| E04 | 2026-03-21 | D3 | S60898 | 275.2 | 5.6873 | 269.007 | 22 | 0.991 | 271.45 | 0.7756 | 1 | 1 | 269.513 | 271.96 | 0.777 |
| E05 | 2026-03-01 | D1 | S60756 | 307.7 | 5.7353 | 302.787 | 17.0129 | 0.9731 | 311.173 | 0.8891 | 1 | 1 | 301.965 | 310.327 | 0.8866 |
| E06 | 2026-02-28 | D4 | S60755 | 262.3 | 6.8456 | 270.035 | 11.009 | 0.945 | 285.738 | 0.8164 | 1 | 1.0525 | 269.234 | 284.89 | 0.814 |
| E07 | 2026-03-15 | D1 | S60852 | 272.5 | 5.4977 | 287.486 | 20 | 0.985 | 291.864 | 0.8339 | 1.0728 | 1 | 267.002 | 271.068 | 0.7745 |
| E08 | 2026-03-01 | D3 | S60757 | 309.4 | 6.4711 | 302.135 | 14.9968 | 0.965 | 313.099 | 0.8946 | 1 | 1 | 302.929 | 313.921 | 0.8969 |
| E09 | 2026-03-14 | D4 | S60851 | 287.7 | 7.5001 | 296.274 | 19.018 | 0.9811 | 301.99 | 0.8628 | 1 | 1.0525 | 295.314 | 301.012 | 0.86 |
| E10 | 2026-03-22 | D2 | S60899 | 330 | 6.3283 | 324.884 | 20.012 | 0.985 | 329.819 | 0.9423 | 1 | 1 | 323.672 | 328.589 | 0.9388 |
| How to read it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Pack Ah and auxiliary Ah are summed from Matthew's 30-second log. The dispenser feeds both, so meter Ah less auxiliary Ah = what went into the pack. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Figure used: the BMS amp-hours, because nine of the ten sensors check out against three dispensers. E07 is the exception, so its figure comes from the D1 meter (±1%), which also meets the ±1.5% rule for claims. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. E06 was tested at about 11 °C after a night outside. A cold pack gives less. Converted to 25 °C it is above 80%. Taking the D4 meter as read would have put it under 80% (see below), and that would have been two errors in the same direction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Seven buses lost only 2 to 4 Ah since the September check. Three moved more: E03 (one weak group going downhill), E04 (module swapped in between) and E07. E07's September figure came from the old current sensor, which threw a fault three weeks later, so do not lean on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. All three below-80% results stand up to a 1% meter error. E06 stands above 80% with a 1% sensor error and a 1.5 °C temperature error together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checks on the close calls |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus | Case |   |   | Result % |   |   |   |   |   |   |   |   |   |   |   |
| E07 | Meter reads 1% low (best case for the pack) |   |   | 0.7824 |   |   |   |   |   |   |   |   |   |   |   |
| E07 | Second route: BMS Ah divided by its measured over-read |   |   | 0.7773 |   |   |   |   |   |   |   |   |   |   |   |
| E03 | D2 meter instead of BMS |   |   | 0.7527 |   |   |   |   |   |   |   |   |   |   |   |
| E06 | BMS reads 1% high and pack 1.5 °C warmer than logged |   |   | 0.8019 |   |   |   |   |   |   |   |   |   |   |   |
| E06 | D4 corrected |   |   | 0.814 |   |   |   |   |   |   |   |   |   |   |   |
| E06 | D4 meter as read, not corrected (wrong) |   |   | 0.7723 |   |   |   |   |   |   |   |   |   |   |   |
| E06 | No temperature conversion (wrong) |   |   | 0.7715 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cells**

| Cell groups: why each pack stopped where it did |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Compares the lowest and highest of the 120 groups at both ends of the March check. |   |   |   |   |   |   |   |   |   |   |
| Bus | Lowest rested V after discharge | …group | Second lowest | Median rested V | Highest V at charge end | …group | Second highest | Median V at charge end | Low group full first? | What the pattern says |
| E01 | 2.9 | 106 | 2.901 | 2.951 | 3.6 | 23 | 3.595 | 3.559 | no | Even. All groups fill and empty together |
| E02 | 2.9 | 81 | 2.901 | 2.952 | 3.6 | 81 | 3.595 | 3.5605 | no | Even. All groups fill and empty together |
| E03 | 2.9 | 47 | 3.19 | 3.2 | 3.6 | 47 | 3.57 | 3.509 | YES | One weak group (47, module 5): first empty AND first full |
| E04 | 2.9 | 41 | 2.901 | 2.9375 | 3.6 | 14 | 3.59 | 3.37 | no | Module 2 sits high: last empty, first full. Out of step, not worn out |
| E05 | 2.9 | 5 | 2.9 | 2.9595 | 3.6 | 80 | 3.596 | 3.557 | no | Even. All groups fill and empty together |
| E06 | 2.899 | 12 | 2.9 | 2.9625 | 3.6 | 12 | 3.596 | 3.563 | no | Even. All groups fill and empty together |
| E07 | 2.898 | 84 | 2.899 | 2.969 | 3.6 | 104 | 3.596 | 3.562 | no | Even. All groups fill and empty together |
| E08 | 2.898 | 23 | 2.899 | 2.9525 | 3.6 | 92 | 3.596 | 3.559 | no | Even. All groups fill and empty together |
| E09 | 2.9 | 4 | 2.901 | 2.9585 | 3.6 | 47 | 3.596 | 3.5505 | no | Even. All groups fill and empty together |
| E10 | 2.899 | 77 | 2.899 | 2.949 | 3.6 | 30 | 3.596 | 3.558 | no | Even. All groups fill and empty together |
| E03: group 47 is worn, the rest of the pack is not |   |   |   |   |   |   |   |   |   |   |
| Charge left in a typical group when group 47 is empty (Table 3) |   |   |   | 0.12 | Rested 3.200 V |   |   |   |   |   |
| Lowest group after the charge, rested (log) |   |   |   | 3.35 | V, 10 min into rest. About 98% full by Table 3 (3.345 V), so every other group is nearly full |   |   |   |   |   |
| Ah the other groups can hold at 25 °C, about |   |   |   | 308.685 | Taking them as 98% full at the end. That is about 87% of rated: only module 5 is short |   |   |   |   |   |
| Group 47 reaches both limits first, so equalizing cannot recover the shortfall. That makes it a Capacity Defect (warranty 3.3), not a maintenance condition (3.4). |   |   |   |   |   |   |   |   |   |   |
| E04: module 2 needs equalizing |   |   |   |   |   |   |   |   |   |   |
| Module 2 average rested V after discharge |   |   |   | 3.2036 | V |   |   |   |   |   |
| Module 2 charge left when the others are empty (Table 3) |   |   |   | 0.1268 |   |   |   |   |   |   |
| Other 110 groups, average charge left |   |   |   | 0.0061 |   |   |   |   |   |   |
| Module 2 capacity at 25 °C: the Ah charged ÷ the share it used |   |   |   | 310.85 | Ah |   |   |   |   |   |
| Other modules at 25 °C: Sept check (before the swap), less about 3 Ah fade |   |   |   | 315 | Ah |   |   |   |   |   |
| Expected pack capacity once equalized |   |   |   | 310.85 | Ah |   |   |   |   |   |
| … as % of rated |   |   |   | 0.8881 | Above 80%: no Capacity Defect |   |   |   |   |   |
| Charge to bleed out of module 2, low estimate (from the empty end) |   |   |   | 37.166 | Ah |   |   |   |   |   |
| Charge to bleed out, high estimate (room left in the others at the full end) |   |   |   | 41.2537 | Ah |   |   |   |   |   |
| Hours on the charger, low |   |   |   | 185.83 | h |   |   |   |   |   |
| Hours on the charger, high |   |   |   | 206.268 | h |   |   |   |   |   |
| Days plugged in without a break, high |   |   |   | 8.5945 | days. Plan 9 full days with the limit at 100% |   |   |   |   |   |
| Cause: module 2 came from E11 on Nov 17 (WO 25930) at a different state of charge. The 80% limit was set two weeks earlier. No group reaches 3.40 V at 80%, so apart from a few minutes at the March check the bleed circuit has not run since. In normal nightly service this would take a month or more. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Meters**

| Do the bus and the charger agree? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Overnight charges Jan 5 - Mar 27: energy the bus says it took (pack + auxiliaries) divided by dispenser meter energy. 1.00 = they agree. |   |   |   |   |   |   |
| A. Bus ÷ dispenser, average of overnight charges |   |   |   |   |   |   |
| Bus | D1 | D2 | D3 | D4 | Average on D1-D3 | Charges on D1-D3 |
| E01 | 1.0005 | 1.0033 | 0.9993 | 1.0526 | 1.0013 | 40 |
| E02 | 0.9978 | 1.0013 | 0.997 | 1.0496 | 0.9986 | 42 |
| E03 | 0.999 | 1.0038 | 0.9999 | 1.0531 | 1.0005 | 40 |
| E04 | 0.9993 | 0.9994 | 0.9975 | 1.0509 | 0.9988 | 36 |
| E05 | 1.0008 | 1.0057 | 1.0011 | 1.0561 | 1.0018 | 38 |
| E06 | 0.9988 | 1 | 1.0012 | 1.0512 | 1.0002 | 23 |
| E07 | 1.0731 | 1.0746 | 1.0712 | 1.1284 | 1.0728 | 41 |
| E08 | 0.9964 | 0.9976 | 0.9962 | 1.0493 | 0.9969 | 43 |
| E09 | 1.0005 | 1.0029 | 0.9988 | 1.0547 | 1.001 | 42 |
| E10 | 1.0013 | 1.0035 | 0.9976 | 1.0553 | 1.0007 | 40 |
| Nine buses | 0.9994 | 1.002 | 0.9987 | 1.0525 | 1 |   |
| (without E07) |   |   |   |   |   |   |
| B. What this shows |   |   |   |   |   |   |
| 1. D4 reads low. Every bus shows about 5% more on D4 than on the other three. The buses do not change when they move to D4, so the fault is the meter, not ten buses. It is outside its ±1% class. Two March checks (E06 and E09) were run on D4, so their meter totals are too low. |   |   |   |   |   |   |
| 2. E07 over-reads. On D1, D2 and D3 its own pack current sensor shows about 7% more than the meter; no other bus does. The sensor was replaced from stores on Oct 21, 2025 (WO 25912). The scaling lives in the BMS, not the sensor (SG-350 sec. 2), so the BMS is most likely still scaled for the old … |   |   |   |   |   |   |
| 3. The other nine bus sensors agree with D1-D3 within about 0.5%, so their BMS amp-hours can be trusted. |   |   |   |   |   |   |
| C. Corrections carried forward |   |   |   |   |   |   |
| D4 meter: multiply by |   | 1.0525 |   |   |   |   |
| E07 BMS: divide by |   | 1.0728 |   |   |   |   |
| Usual dispenser output, D1-D3 (kW) |   | 43.6913 |   |   |   |   |
| Share of meter energy that reaches the pack |   | 0.9874 |   |   |   |   |

**Sheet: Energy**

| What each bus uses on the road |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Traction kWh per mile from 522 bus-days, Jan 5 - Mar 27, after taking out heater/A/C and 12 V load. |   |   |   |   |   |   |   |   |   |   |
| A. Traction energy per mile (least squares, all buses except E05) |   |   |   |   |   |   |   |   |   |   |
| Σ local² | 563288 |   | Local streets, kWh/mi |   |   | 0.7811 |   |   |   |   |
| Σ local × fwy | 175189 |   | Freeway, kWh/mi |   |   | 1.0806 |   |   |   |   |
| Σ fwy² | 99122.4 |   |   |   |   |   |   |   |   |   |
| Σ local × kWh | 629322 |   |   |   |   |   |   |   |   |   |
| Σ fwy × kWh | 243962 |   |   |   |   |   |   |   |   |   |
| B. Each bus against the fleet |   |   |   |   |   |   |   |   |   |   |
| Bus | Bus-days | Miles | Dash kWh/mi | True kWh/mi | Traction kWh | Fleet model kWh | Actual ÷ model | Dash kWh per 1% SOC | Measured kWh per 1% | Dash reads ahead by |
| E01 | 54 | 2501.8 | 1.1934 | 1.1934 | 2152.6 | 2159.23 | 0.9969 | 1.1497 | 1.1914 | 0.0363 |
| E02 | 52 | 2376.7 | 1.1962 | 1.1962 | 2081 | 2067.65 | 1.0065 | 1.0414 | 1.1742 | 0.1276 |
| E03 | 53 | 2435.1 | 1.1828 | 1.1828 | 2125.2 | 2131.42 | 0.9971 | 1.0283 | 1.0247 | -0.0035 |
| E04 | 51 | 2402.5 | 1.1757 | 1.1757 | 2055 | 2055.94 | 0.9995 | 1.0547 | 1.0478 | -0.0066 |
| E05 | 52 | 2386.7 | 1.2827 | 1.2827 | 2252.8 | 2074.89 | 1.0857 | 1.164 | 1.2011 | 0.0319 |
| E06 | 52 | 2394.9 | 1.1759 | 1.1759 | 2042.5 | 2067.34 | 0.988 | 1.0687 | 1.1029 | 0.032 |
| E07 | 51 | 2348.5 | 1.2928 | 1.2051 | 2055.8 | 2045.65 | 1.005 | 1.0604 | 1.0463 | -0.0132 |
| E08 | 52 | 2459.5 | 1.1811 | 1.1811 | 2121.4 | 2107.8 | 1.0065 | 1.0679 | 1.2086 | 0.1317 |
| E09 | 52 | 2361.7 | 1.1895 | 1.1895 | 2026.4 | 2037.87 | 0.9944 | 1.1233 | 1.1657 | 0.0378 |
| E10 | 53 | 2465.4 | 1.1902 | 1.1902 | 2128.6 | 2117.65 | 1.0052 | 1.2582 | 1.2731 | 0.0118 |
| "Dash reads ahead": how much faster the dashboard percentage falls than the pack really empties. On E02 and E08 it falls about 13% too fast, which is what drivers have been seeing. With the limit at 80% the BMS has had no full charge followed by a deep discharge to re-learn from, and partial … |   |   |   |   |   |   |   |   |   |   |
| C. E05: when the extra use started |   |   |   |   |   |   |   |   |   |   |
| Window | From | To | Bus-days | Traction kWh | Fleet model kWh | Actual ÷ model |   |   |   |   |
| Before new tires | 2026-01-05 | 2026-01-22 | 12 | 487.2 | 482.673 | 1.0094 |   |   |   |   |
| After tires, before cable job | 2026-01-23 | 2026-02-05 | 9 | 352.2 | 349.329 | 1.0082 |   |   |   |   |
| After parking brake cable | 2026-02-06 | 2026-03-27 | 31 | 1413.4 | 1242.89 | 1.1372 |   |   |   |   |
| The jump comes after the Feb 6 parking brake job (WO 25983, "adjusted both sides"), not after the Jan 23 tires. The parking brake works on the rear calipers. Battery measured fine on Mar 1. |   |   |   |   |   |   |   |   |   |   |
| D. E05 right rear pad: miles left |   |   |   |   |   |   |   |   |   |   |
| Odometer at cable job, Feb 6 |   |   |   | 69702 | WO 25983 |   |   |   |   |   |
| Right rear pad then, mm (last measured Dec 10) |   |   |   | 11 | WO 25949 |   |   |   |   |   |
| Odometer at Mar 19 PM |   |   |   | 71096 | WO 26028 |   |   |   |   |   |
| Right rear pad Mar 19, mm (left was 10) |   |   |   | 6 | WO 26028 |   |   |   |   |   |
| Wear, mm per 1,000 mi |   |   |   | 3.5868 | Normal rear wear here is about 1 mm in six months |   |   |   |   |   |
| Odometer Apr 10 |   |   |   | 71844 | Fleet status |   |   |   |   |   |
| Estimated pad on Apr 10, mm |   |   |   | 3.3171 | Replace at 3 mm |   |   |   |   |   |
| Reaches 3 mm at odometer |   |   |   | 71932.4 | About two working days after Apr 10 |   |   |   |   |   |

**Sheet: Blocks**

| May 4 blocks on a 95 °F day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Percent of charge left at pull-in. The rule is 15% or more. |   |   |   |   |   |   |   |   |   |   |   |
| A. Energy each block needs at 95 °F, A/C on |   |   |   |   |   |   |   |   |   |   |   |
| Block | 301 | 302 | 303 | 304 | 305 | 306 | 307 | 308 | 309 |   |   |
| Local + deadhead mi | 48 | 36 | 44 | 26 | 58 | 22 | 52 | 30 | 40 |   |   |
| Freeway mi | 36 | 36 | 22 | 38 | 8 | 38 | 6 | 24 | 12 |   |   |
| Key-on h | 8 | 7.5 | 7.4 | 6.75 | 8.25 | 6.5 | 7.25 | 6.75 | 6.5 |   |   |
| Yard layover, min | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 |   |   |
| Traction kWh | 76.3974 | 67.0237 | 58.1441 | 61.3735 | 53.9514 | 58.2489 | 47.1033 | 49.3693 | 44.2133 |   |   |
| A/C + 12 V kWh | 40.7811 | 38.2323 | 37.7225 | 34.409 | 42.0555 | 33.1346 | 36.9578 | 34.409 | 33.1346 |   |   |
| Total kWh | 117.178 | 105.256 | 95.8666 | 95.7825 | 96.0068 | 91.3835 | 84.0611 | 83.7783 | 77.3479 |   |   |
| Midday charge credited, kWh | 21.571 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| Only block 301 takes credit for a midday charge: 35 min less plug time, at the rate our dispensers really deliver. Block 309 does not need its 20 minutes. |   |   |   |   |   |   |   |   |   |   |   |
| B. Left at pull-in, charged to 100% overnight |   |   |   |   |   |   |   |   |   |   |   |
| Bus and condition | 301 no charge | 301 + midday charge | 302 | 303 | 304 | 305 | 306 | 307 | 308 | 309 | Usable kWh |
| E01 | 0.0262 | 0.2055 | 0.1253 | 0.2033 | 0.204 | 0.2022 | 0.2406 | 0.3014 | 0.3038 | 0.3572 | 102.285 |
| E02 | 0.012 | 0.1939 | 0.1125 | 0.1917 | 0.1924 | 0.1905 | 0.2295 | 0.2912 | 0.2936 | 0.3478 | 100.808 |
| E03 | -0.1322 | 0.0762 | -0.017 | 0.0737 | 0.0745 | 0.0724 | 0.117 | 0.1878 | 0.1905 | 0.2526 | 87.9715 |
| E04 as it is today | -0.1073 | 0.0966 | 0.0054 | 0.0941 | 0.0949 | 0.0928 | 0.1365 | 0.2057 | 0.2083 | 0.2691 | 89.9533 |
| E04 after equalizing | 0.0331 | 0.2111 | 0.1315 | 0.2089 | 0.2096 | 0.2078 | 0.2459 | 0.3064 | 0.3087 | 0.3618 | 103.01 |
| E05 as it is today, brake dragging | -0.0523 | 0.1255 | 0.0566 | 0.144 | 0.1411 | 0.1476 | 0.1808 | 0.2538 | 0.2536 | 0.3124 | 103.117 |
| E05 after brake repair | 0.0341 | 0.2119 | 0.1324 | 0.2098 | 0.2105 | 0.2086 | 0.2467 | 0.3071 | 0.3094 | 0.3624 | 103.117 |
| E06 | -0.0519 | 0.1417 | 0.0551 | 0.1394 | 0.1402 | 0.1382 | 0.1797 | 0.2454 | 0.2479 | 0.3057 | 94.6881 |
| E07 | -0.1088 | 0.0953 | 0.004 | 0.0928 | 0.0936 | 0.0915 | 0.1353 | 0.2046 | 0.2072 | 0.2681 | 89.8269 |
| E08 | 0.04 | 0.2167 | 0.1377 | 0.2146 | 0.2153 | 0.2135 | 0.2514 | 0.3113 | 0.3137 | 0.3663 | 103.755 |
| E09 | 0.0047 | 0.1879 | 0.106 | 0.1857 | 0.1864 | 0.1845 | 0.2238 | 0.286 | 0.2884 | 0.343 | 100.074 |
| E10 | 0.0887 | 0.2565 | 0.1814 | 0.2544 | 0.2551 | 0.2533 | 0.2893 | 0.3463 | 0.3485 | 0.3985 | 109.296 |
| E03 or E07 after Norvane repair (85%) | -0.0103 | 0.1757 | 0.0925 | 0.1734 | 0.1742 | 0.1722 | 0.2121 | 0.2752 | 0.2777 | 0.3331 | 98.5858 |
| Red = under 15%. Yellow = passes with less than 4 points to spare. Green = passes. Below zero means the bus does not get home. E05 and E04 each have a row for now and a row for after the shop work. |   |   |   |   |   |   |   |   |   |   |   |
| C. The same, if we keep charging to 80% |   |   |   |   |   |   |   |   |   |   |   |
| Bus and condition | 301 no charge | 301 + midday charge | 302 | 303 | 304 | 305 | 306 | 307 | 308 | 309 | Usable kWh |
| E01 | -0.1738 | 0.0055 | -0.0747 | 0.0033 | 0.004 | 0.0022 | 0.0406 | 0.1014 | 0.1038 | 0.1572 | 78.2181 |
| E02 | -0.188 | -0.0061 | -0.0875 | -0.0083 | -0.0076 | -0.0095 | 0.0295 | 0.0912 | 0.0936 | 0.1478 | 77.0889 |
| E03 | -0.3322 | -0.1238 | -0.217 | -0.1263 | -0.1255 | -0.1276 | -0.083 | -0.0122 | -0.0095 | 0.0526 | 67.2723 |
| E04 as it is today | -0.3073 | -0.1034 | -0.1946 | -0.1059 | -0.1051 | -0.1072 | -0.0635 | 0.0057 | 0.0083 | 0.0691 | 68.7878 |
| E04 after equalizing | -0.1669 | 0.0111 | -0.0685 | 0.0089 | 0.0096 | 0.0078 | 0.0459 | 0.1064 | 0.1087 | 0.1618 | 78.7722 |
| E05 as it is today, brake dragging | -0.2523 | -0.0745 | -0.1434 | -0.056 | -0.0589 | -0.0524 | -0.0192 | 0.0538 | 0.0536 | 0.1124 | 78.8539 |
| E05 after brake repair | -0.1659 | 0.0119 | -0.0676 | 0.0098 | 0.0105 | 0.0086 | 0.0467 | 0.1071 | 0.1094 | 0.1624 | 78.8539 |
| E06 | -0.2519 | -0.0583 | -0.1449 | -0.0606 | -0.0598 | -0.0618 | -0.0203 | 0.0454 | 0.0479 | 0.1057 | 72.4085 |
| E07 | -0.3088 | -0.1047 | -0.196 | -0.1072 | -0.1064 | -0.1085 | -0.0647 | 0.0046 | 0.0072 | 0.0681 | 68.6911 |
| E08 | -0.16 | 0.0167 | -0.0623 | 0.0146 | 0.0153 | 0.0135 | 0.0514 | 0.1113 | 0.1137 | 0.1663 | 79.3421 |
| E09 | -0.1953 | -0.0121 | -0.094 | -0.0143 | -0.0136 | -0.0155 | 0.0238 | 0.086 | 0.0884 | 0.143 | 76.5269 |
| E10 | -0.1113 | 0.0565 | -0.0186 | 0.0544 | 0.0551 | 0.0533 | 0.0893 | 0.1463 | 0.1485 | 0.1985 | 83.5791 |
| E03 or E07 after Norvane repair (85%) | -0.2103 | -0.0243 | -0.1075 | -0.0266 | -0.0258 | -0.0278 | 0.0121 | 0.0752 | 0.0777 | 0.1331 | 75.3892 |
| At 80% only block 309 works, and only for five buses (E01, E04 once equalized, E05 once repaired, E08, E10). The 80% limit has to go before May 4. |   |   |   |   |   |   |   |   |   |   |   |
| D. Who runs what |   |   |   |   |   |   |   |   |   |   |   |
| Block | Bus from May 4 | Left at pull-in | If pack is 2% weaker and block takes 3% more | Passes 15%? | Condition |   |   |   |   |   |   |
| 301 | E08 | 0.2167 | 0.1714 | Yes | Must get at least 25 min on a charger at the layover (19 is the bare minimum) |   |   |   |   |   |   |
| 302 | E10 | 0.1814 | 0.1397 | Yes | Only bus that can do it. No slack: 14% if things run a little worse |   |   |   |   |   |   |
| 303 | E01 | 0.2033 | 0.1627 | Yes |   |   |   |   |   |   |   |
| 304 | E02 | 0.1924 | 0.1512 | Yes |   |   |   |   |   |   |   |
| 305 | E05 | 0.2086 | 0.1682 | Yes | Brake repair done and road-tested first |   |   |   |   |   |   |
| 306 | E09 | 0.2238 | 0.1842 | Yes |   |   |   |   |   |   |   |
| 307 | E06 | 0.2454 | 0.2069 | Yes |   |   |   |   |   |   |   |
| 308 | E04 | 0.2083 | 0.168 | Yes | Passes even before equalizing |   |   |   |   |   |   |
| 309 | E03 | 0.2526 | 0.2145 | Yes | E07 takes this block when E03 goes to Norvane |   |   |   |   |   |   |
| Spare, May 4 to 8 | E07 |   |   |   | Can cover 307, 308 or 309. If a bigger block needs cover, E04 moves up and E07 takes 308 |   |   |   |   |   |   |
| E. Block 301 and 302 limits |   |   |   |   |   |   |   |   |   |   |   |
| 301 on E08: least charging time needed to reach 15%, min |   |   |   | 18.6688 | min on the charger |   |   |   |   |   |   |
| 302 on E08 if E10 is down: A/C load it can stand, kW |   |   |   | 3.9999 | kW |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Claims**

| Warranty claims and dates |   |   |   |
|---|---|---|---|
| Dates run on formulas. Change a blue date and the rest moves. |   |   |   |
| A. Which packs |   |   |   |
| Bus and pack | Measured % | Last safe day | Decision and why |
| E01  NES350-21A1187 | 0.8819 | 2026-05-20 | Nothing to claim. Well above 80%. |
| E02  NES350-21B1210 | 0.8692 | 2026-06-03 | Do not send. Battery is fine; dashboard estimate is wrong. |
| E03  NES350-21C1233 | 0.7585 | 2026-07-18 | SEND. Group 47 in module 5 is worn. Equalizing cannot fix it. Norvane should replace module 5. |
| E04  NES350-21D1256 | 0.7756 | 2026-08-11 | Do not send. Under 80% only because module 2 is out of step. Warranty 3.4 calls that maintenance. Equalize, then retest. |
| E05  NES350-21E1279 | 0.8891 | 2026-10-07 | Nothing to claim. Battery is fine; the problem is the brake. |
| E06  NES350-21F1302 | 0.8164 | 2026-09-19 | Do not send now. Above 80% once the cold test is converted. Closest to the line, so retest warm on D1-D3 in June or July. |
| E07  NES350-21G1325 | 0.7745 | 2026-05-06 | SEND FIRST. Under 80% across the whole pack. Hidden because the replacement current sensor over-reads. Not on the dashboard list. |
| E08  NES350-21H1348 | 0.8946 | 2026-10-14 | Do not send. Battery is fine; dashboard estimate is wrong. |
| E09  NES350-21J1371 | 0.8628 | 2026-11-04 | Nothing to claim. Well above 80%. |
| E10  NES350-22K0342 | 0.9423 | 2027-08-14 | Nothing to claim. Well above 80%. |
| Last safe day is one day before the date in the tracker. The warranty says the period begins on the in-service date and runs five years, which can be read as ending the day before the anniversary. No bus is near 150,000 miles. |   |   |   |
| B. Dates |   |   |   |
| Step | E07 | E03 | Basis |
| Complete package received by Norvane (target) | 2026-04-22 | 2026-04-30 | Hand deliver to 2280 Arden Road, Hayward and get a dated receipt |
| Last safe day | 2026-05-06 | 2026-07-18 | From table A |
| Days in hand | 14 | 79 |   |
| Norvane answers by | 2026-05-06 | 2026-05-14 | 10 working days, warranty 5.2 |
| Pack must be released by (if they take the full 10 days) | 2026-08-04 | 2026-08-12 | 90 days from acceptance, warranty 5.3 |
| Planned release | 2026-05-11 | 2026-06-22 | One pack at a time. E03 goes when E07 is back |
| Pack back by | 2026-06-16 | 2026-07-28 | 25 working days, warranty 5.3 |
| Bus back in service (planned) | 2026-06-22 | 2026-08-03 | Allows a few days to refit and retest (assumed) |
| Weekdays with no spare | 28 | 29 | Holidays left out |
| Rental cutaway as the spare | 11480 | 11890 | \$410 a day, two weeks notice |
| Order rental by | 2026-04-27 | 2026-06-08 |   |
| Holidays used (assumed) |   |   |   |
| Memorial Day | 2026-05-25 |   |   |
| Juneteenth | 2026-06-19 |   |   |
| Independence Day, observed | 2026-07-03 |   |   |
| Labor Day | 2026-09-07 |   |   |
| Thanksgiving | 2026-11-26 |   |   |
| C. What the original list would have cost |   |   |   |
| Packs on the list that would not pass inspection | 4 |   | E02, E04, E06, E08 |
| Inspection charges, before freight | 24800 |   | And E07, which does qualify, would have run out in the first week of May |
| D. What goes in each package (warranty 5.1) |   |   |   |
| Item | E07 | E03 | Status |
| (a) Form W-12: serial, in-service date, odometer | To do | To do | Serial and in-service date are on the Inputs sheet. Read the odometer on the day |
| (b) Test record: Ah, mean temperature, group voltages at both ends | Have it | Have it | Mar 15 and Mar 14 logs, snapshots, and the Capacity sheet |
| (c) Ah from an instrument within ±1.5% | D1, S60852 | D2, S60850 | Dispenser DC meter, ±1%. Subtract the auxiliary Ah. For E07 do not quote the BMS figure as the result |
| (d) Pack service history, previous 12 months | GAP | GAP | Our folder starts Aug 6, 2025. Matthew needs to pull April to July 2025 or the package is not complete |
| Say up front | Sensor replaced Oct 21 | Sense connector reseated Dec 9 | E07: attach the Meters sheet so they know why the BMS and the meter differ. Owner-fitted parts do not void capacity cover (2.2) |

**Sheet: Shop plan**

| Shop plan, in order |   |   |   |   |   |
|---|---|---|---|---|---|
| Names are suggestions based on who did similar work in the work orders. |   |   |   |   |   |
| Order | Bus | When | What | Who (suggested) | Done when |
| 1 | E05 | Now, before it runs again | Pull it. Right rear brake is dragging since the Feb 6 cable job and the pad is about at its 3 mm limit. Check cable, caliper, rotor and hub for heat. Replace rear pads on both sides, free or replace the caliper, reset the parking brake. | D. Willis / D. McCoy | Wheels spin free, both rear hubs the same temperature after a road test, traction use back to fleet normal (about 1.2 kWh/mi overall in mild weather) |
| 2 | E07 | By Wed Apr 22 | Build and hand-deliver the claim. Start with the April to July 2025 service history. | M. Kim, W. Johnston | Dated receipt from Norvane |
| 3 | E04 | Fri evening Apr 17 to Mon Apr 27 | Limit to 100%, plug in and leave it. Use D4: the bad meter does not matter here. About 210 hours at the long end. Start only once E05 is back, since nine buses are needed every weekday. Latest start to make May 4: Thu evening, Apr 23. | M. Kim | Screen 14 under 60 mV at end of charge |
| 4 | E03 | By Thu Apr 30 | Build and deliver the claim, same checklist as E07. | M. Kim, W. Johnston | Dated receipt from Norvane |
| 5 | All | Start this week, all by Mon Apr 27 | Once Glenda agrees, charge limit back to 100% on every bus for weekday service. When a bus will sit the weekend, finish the charge Sunday night. | M. Kim | All ten reach the 3.60 V stop |
| 6 | E02, E08 | One each weekday evening, before May 4 | Re-learn the dashboard: full charge overnight, run the block, drain in the yard to below 10% with no charge in between, then recharge. Others after May 4 as time allows; E06 next. | M. Kim | Dashboard within 2 points of the Capacity sheet |
| 7 | D4 | Book this week | Voltary to recalibrate the meter. Until then do not use D4 for any test that goes to Norvane. | W. Johnston | Agrees with D1-D3 within 1% |
| 8 | E04 | Weekend of May 2, on D1-D3 | Full capacity check after equalizing. If it is still under 280 Ah at 25 °C, claim before Aug 11. | M. Kim | Result logged; expect about 310 Ah |
| 9 | E07 | Before May 11 | Check the stores current sensor part number against the pack. Load the right scaling in the BMS or fit the right sensor. Do not hold the claim for this. | M. Kim | BMS and D1-D3 agree within 1% |
| 10 | E07 | May 11 to Jun 19 | Pack to Norvane, refit, full check on return. | M. Kim | At least 297.5 Ah (85%) |
| 11 | E06 | June or July, pack near 25 °C, on D1-D3 | Warm retest. If under 280 Ah, claim before Sep 19. | M. Kim | Result logged |
| 12 | E03 | Jun 22 to Jul 31 | Pack to Norvane, refit, full check on return. | M. Kim | At least 297.5 Ah (85%) |
| 13 | All | From now on | A spare module must be brought to the same charge as the pack before it goes in, then the pack left on the charger at 100% to equalize. A replacement current sensor needs its scaling set in the BMS and a check against a dispenser. | M. Kim | Added to the job card |

**Sheet: Data\_Logs**

| Data: capacity check logs (all ten buses) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from capacity\_checks\_mar2026.xlsx. Last three columns are calculated: trapezoid between 30 s samples while charging. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus | Time | State | Pack V | Pack A | HV aux A | SOC % | Cell max V | Cell max ID | Cell min V | Cell min ID | T min °C | T max °C | Pack Ah step | Aux Ah step | Mean T °C |
| E01 | 2026-03-07 07:40 | REST | 354.2 | 0.1 | 0 | 5 | 3.017 | 24 | 2.898 | 106 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:40 | REST | 354.5 | 0 | 0 | 5 | 3.016 | 24 | 2.899 | 106 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:41 | REST | 354.3 | -0.2 | 0 | 5 | 3.018 | 24 | 2.898 | 106 | 15 | 18 | 0 | 0 | 16.5 |
| E01 | 2026-03-07 07:41 | REST | 354.2 | 0 | 0 | 5 | 3.017 | 24 | 2.899 | 23 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:42 | REST | 354.4 | 0.2 | 0 | 5 | 3.017 | 24 | 2.9 | 3 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:42 | REST | 354.3 | 0 | 0 | 5 | 3.016 | 24 | 2.899 | 23 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:43 | REST | 354.3 | 0 | 0 | 5 | 3.016 | 24 | 2.9 | 23 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:43 | REST | 354.3 | -0.2 | 0 | 5 | 3.018 | 24 | 2.899 | 106 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:44 | REST | 354.2 | 0.1 | 0 | 5 | 3.016 | 24 | 2.899 | 43 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:44 | REST | 354.3 | 0.2 | 0 | 5 | 3.017 | 24 | 2.899 | 43 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:45 | REST | 354.3 | 0 | 0 | 5 | 3.017 | 24 | 2.899 | 43 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:45 | REST | 354.4 | 0.2 | 0 | 5 | 3.017 | 24 | 2.899 | 3 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:46 | REST | 354.4 | 0 | 0 | 5 | 3.016 | 24 | 2.9 | 43 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:46 | REST | 354.2 | 0.1 | 0 | 5 | 3.017 | 24 | 2.898 | 23 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:47 | REST | 354.3 | -0.1 | 0 | 5 | 3.019 | 24 | 2.9 | 106 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:47 | REST | 354.3 | 0.1 | 0 | 5 | 3.017 | 24 | 2.899 | 43 | 15 | 18 | 0 | 0 | 16.5 |
| E01 | 2026-03-07 07:48 | REST | 354.3 | -0.3 | 0 | 5 | 3.017 | 24 | 2.898 | 106 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:48 | REST | 354.3 | -0.1 | 0 | 5 | 3.017 | 24 | 2.9 | 3 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:49 | REST | 354.2 | 0.2 | 0 | 5 | 3.017 | 24 | 2.9 | 3 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:49 | REST | 354.3 | -0.1 | 0 | 5 | 3.016 | 24 | 2.9 | 23 | 15 | 18 | 0 | 0 | 16.5 |
| E01 | 2026-03-07 07:50 | CHG | 355.4 | 117 | 2.77 | 5 | 3.026 | 24 | 2.908 | 23 | 15 | 17 | 0 | 0 | 16 |
| E01 | 2026-03-07 07:50 | CHG | 359.1 | 116.7 | 2.89 | 5.3 | 3.049 | 24 | 2.938 | 3 | 15 | 17 | 0.9738 | 0.0236 | 16 |
| E01 | 2026-03-07 07:51 | CHG | 362.6 | 117 | 2.79 | 5.7 | 3.066 | 24 | 2.967 | 3 | 15 | 17 | 0.9738 | 0.0237 | 16 |
| E01 | 2026-03-07 07:51 | CHG | 365.7 | 116.6 | 2.93 | 6 | 3.088 | 24 | 2.997 | 23 | 15 | 17 | 0.9733 | 0.0238 | 16 |
| E01 | 2026-03-07 07:52 | CHG | 367.5 | 117.3 | 2.78 | 6.3 | 3.098 | 24 | 3.016 | 43 | 15 | 17 | 0.9746 | 0.0238 | 16 |
| E01 | 2026-03-07 07:52 | CHG | 368.9 | 117 | 2.83 | 6.6 | 3.107 | 24 | 3.036 | 23 | 15 | 17 | 0.9762 | 0.0234 | 16 |
| E01 | 2026-03-07 07:53 | CHG | 370.3 | 117 | 2.8 | 7 | 3.118 | 24 | 3.057 | 106 | 15 | 17 | 0.975 | 0.0235 | 16 |
| E01 | 2026-03-07 07:53 | CHG | 371.4 | 116.9 | 2.82 | 7.3 | 3.126 | 24 | 3.067 | 43 | 15 | 18 | 0.9746 | 0.0234 | 16.5 |
| E01 | 2026-03-07 07:54 | CHG | 372.4 | 116.8 | 2.85 | 7.6 | 3.136 | 24 | 3.078 | 43 | 15 | 17 | 0.9738 | 0.0236 | 16 |
| E01 | 2026-03-07 07:54 | CHG | 373.6 | 116.6 | 2.84 | 7.9 | 3.144 | 24 | 3.088 | 3 | 15 | 18 | 0.9725 | 0.0237 | 16.5 |
| E01 | 2026-03-07 07:55 | CHG | 374.6 | 116.7 | 2.97 | 8.3 | 3.152 | 24 | 3.096 | 106 | 15 | 17 | 0.9721 | 0.0242 | 16 |
| E01 | 2026-03-07 07:55 | CHG | 375.9 | 116.7 | 2.86 | 8.6 | 3.159 | 24 | 3.106 | 3 | 15 | 17 | 0.9725 | 0.0243 | 16 |
| E01 | 2026-03-07 07:56 | CHG | 377 | 117.3 | 2.75 | 8.9 | 3.164 | 24 | 3.116 | 106 | 15 | 18 | 0.975 | 0.0234 | 16.5 |
| E01 | 2026-03-07 07:56 | CHG | 377.7 | 117 | 2.86 | 9.3 | 3.169 | 66 | 3.125 | 43 | 15 | 17 | 0.9762 | 0.0234 | 16 |
| E01 | 2026-03-07 07:57 | CHG | 378.8 | 116.6 | 2.88 | 9.6 | 3.175 | 24 | 3.134 | 106 | 15 | 17 | 0.9733 | 0.0239 | 16 |
| E01 | 2026-03-07 07:57 | CHG | 379.4 | 116.5 | 2.87 | 9.9 | 3.18 | 55 | 3.145 | 106 | 15 | 17 | 0.9712 | 0.024 | 16 |
| E01 | 2026-03-07 07:58 | CHG | 380.1 | 116.7 | 3 | 10.2 | 3.184 | 24 | 3.152 | 43 | 15 | 18 | 0.9717 | 0.0245 | 16.5 |
| E01 | 2026-03-07 07:58 | CHG | 380.7 | 117.2 | 2.9 | 10.6 | 3.19 | 24 | 3.156 | 68 | 15 | 17 | 0.9746 | 0.0246 | 16 |
| E01 | 2026-03-07 07:59 | CHG | 381.3 | 116.9 | 2.84 | 10.9 | 3.195 | 24 | 3.163 | 43 | 15 | 18 | 0.9754 | 0.0239 | 16.5 |
| E01 | 2026-03-07 07:59 | CHG | 382 | 116.7 | 2.85 | 11.2 | 3.201 | 24 | 3.17 | 106 | 15 | 18 | 0.9733 | 0.0237 | 16.5 |
| E01 | 2026-03-07 08:00 | CHG | 382.6 | 117.3 | 2.86 | 11.5 | 3.206 | 24 | 3.174 | 23 | 15 | 18 | 0.975 | 0.0238 | 16.5 |
| E01 | 2026-03-07 08:00 | CHG | 383.2 | 116.8 | 2.83 | 11.9 | 3.209 | 55 | 3.179 | 3 | 15 | 18 | 0.9754 | 0.0237 | 16.5 |
| E01 | 2026-03-07 08:01 | CHG | 383.8 | 117.1 | 2.83 | 12.2 | 3.215 | 24 | 3.185 | 106 | 15 | 18 | 0.9746 | 0.0236 | 16.5 |
| E01 | 2026-03-07 08:01 | CHG | 384.3 | 117 | 2.82 | 12.5 | 3.218 | 55 | 3.189 | 23 | 15 | 18 | 0.9754 | 0.0235 | 16.5 |
| E01 | 2026-03-07 08:02 | CHG | 385 | 117.3 | 2.88 | 12.9 | 3.221 | 24 | 3.195 | 23 | 15 | 18 | 0.9762 | 0.0238 | 16.5 |
| E01 | 2026-03-07 08:02 | CHG | 385.4 | 116.7 | 2.88 | 13.2 | 3.225 | 24 | 3.2 | 43 | 15 | 18 | 0.975 | 0.024 | 16.5 |
| E01 | 2026-03-07 08:03 | CHG | 385.9 | 116.9 | 2.85 | 13.5 | 3.227 | 24 | 3.205 | 106 | 15 | 18 | 0.9733 | 0.0239 | 16.5 |
| E01 | 2026-03-07 08:03 | CHG | 386.3 | 117.2 | 2.86 | 13.8 | 3.231 | 24 | 3.208 | 43 | 15 | 18 | 0.9754 | 0.0238 | 16.5 |
| E01 | 2026-03-07 08:04 | CHG | 386.7 | 117.1 | 2.84 | 14.2 | 3.232 | 31 | 3.212 | 68 | 15 | 18 | 0.9762 | 0.0238 | 16.5 |
| E01 | 2026-03-07 08:04 | CHG | 387.2 | 116.8 | 2.82 | 14.5 | 3.235 | 24 | 3.216 | 106 | 15 | 18 | 0.9746 | 0.0236 | 16.5 |
| E01 | 2026-03-07 08:05 | CHG | 387.4 | 116.9 | 2.78 | 14.8 | 3.238 | 35 | 3.22 | 106 | 15 | 18 | 0.9738 | 0.0233 | 16.5 |
| E01 | 2026-03-07 08:05 | CHG | 387.9 | 116.9 | 2.8 | 15.2 | 3.241 | 24 | 3.224 | 63 | 16 | 18 | 0.9742 | 0.0232 | 17 |
| E01 | 2026-03-07 08:06 | CHG | 388.1 | 117.3 | 2.77 | 15.5 | 3.242 | 31 | 3.226 | 106 | 15 | 18 | 0.9758 | 0.0232 | 16.5 |
| E01 | 2026-03-07 08:06 | CHG | 388.3 | 116.7 | 2.84 | 15.8 | 3.244 | 31 | 3.23 | 39 | 16 | 18 | 0.975 | 0.0234 | 17 |
| E01 | 2026-03-07 08:07 | CHG | 388.7 | 116.9 | 2.8 | 16.1 | 3.245 | 14 | 3.232 | 43 | 15 | 18 | 0.9733 | 0.0235 | 16.5 |
| E01 | 2026-03-07 08:07 | CHG | 388.8 | 117 | 2.75 | 16.5 | 3.248 | 24 | 3.235 | 48 | 15 | 18 | 0.9746 | 0.0231 | 16.5 |
| E01 | 2026-03-07 08:08 | CHG | 389.2 | 116.7 | 2.81 | 16.8 | 3.25 | 31 | 3.235 | 106 | 16 | 18 | 0.9738 | 0.0232 | 17 |

… (3,313 more rows in the original file)

**Sheet: Data\_Nights**

| Data: each bus-day joined to the charge that night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| trip\_energy\_2026Q1.csv joined to charger\_sessions\_2026Q1.csv on session number. Last three columns are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Bus | Block | Local mi | Freeway mi | Key-on h | Ambient °F | SOC out % | SOC in % | BMS net kWh | HVAC kWh | DC-DC kWh | Night session | Night BMS kWh | Night aux kWh | Dispenser |
| 2026-01-05 | E02 | 206 | 40.9 | 5.9 | 6.31 | 50 | 80 | 22 | 60.6 | 14.9 | 5.7 | S60421 | 61.9 | 0.79 | D4 |
| 2026-01-05 | E03 | 205 | 33 | 14 | 5.86 | 48 | 80 | 16 | 65.3 | 18.4 | 5.1 | S60415 | 66.7 | 0.83 | D3 |
| 2026-01-05 | E04 | 202 | 27.4 | 19.9 | 5.8 | 50 | 80 | 19 | 64.6 | 14.8 | 5.1 | S60416 | 65.7 | 0.81 | D1 |
| 2026-01-05 | E05 | 201 | 38.1 | 8.8 | 6.36 | 52 | 79 | 28 | 59.3 | 14.8 | 5.7 | S60413 | 60 | 0.78 | D4 |
| 2026-01-05 | E06 | 208 | 45.6 | 8.1 | 6.62 | 50 | 79 | 14 | 69.3 | 17.4 | 6.1 | S60418 | 70.8 | 0.9 | D3 |
| 2026-01-05 | E07 | 207 | 25.1 | 16.2 | 5.18 | 49 | 80 | 27 | 60.7 | 14.4 | 4.7 | S60420 | 61.7 | 0.7 | D2 |
| 2026-01-05 | E08 | 203 | 43.6 | 3.8 | 6.92 | 52 | 80 | 23 | 61.2 | 14.2 | 6.2 | S60419 | 62.7 | 0.81 | D1 |
| 2026-01-05 | E09 | 209 | 30.1 | 12.2 | 5.49 | 46 | 79 | 22 | 63.6 | 21.4 | 4.9 | S60414 | 64.4 | 0.81 | D2 |
| 2026-01-05 | E10 | 204 | 17.7 | 27.2 | 5.6 | 50 | 80 | 29 | 63.7 | 14.1 | 4.9 | S60417 | 64.8 | 0.88 | D4 |
| 2026-01-06 | E01 | 205 | 33.2 | 14.1 | 5.87 | 48 | 79 | 22 | 65.9 | 18.4 | 5.4 | S60429 | 67.1 | 0.86 | D1 |
| 2026-01-06 | E02 | 207 | 22.4 | 15.8 | 5.36 | 54 | 80 | 34 | 47.9 | 8.7 | 4.9 | S60424 | 48.7 | 0.62 | D3 |
| 2026-01-06 | E03 | 202 | 25.9 | 20.3 | 5.62 | 49 | 79 | 18 | 62.3 | 15.2 | 5 | S60430 | 62.8 | 0.82 | D4 |
| 2026-01-06 | E05 | 206 | 40.1 | 5.9 | 6.55 | 51 | 79 | 28 | 58.8 | 16.5 | 5.6 | S60426 | 59.8 | 0.77 | D4 |
| 2026-01-06 | E06 | 208 | 46 | 8.1 | 6.55 | 47 | 80 | 16 | 68.4 | 19.5 | 5.6 | S60427 | 69.6 | 0.88 | D3 |
| 2026-01-06 | E07 | 209 | 30.3 | 12.1 | 5.44 | 49 | 80 | 27 | 59.9 | 14.5 | 4.8 | S60423 | 61 | 0.72 | D4 |
| 2026-01-06 | E08 | 204 | 18.9 | 27.2 | 5.38 | 52 | 80 | 26 | 58.2 | 10.7 | 4.8 | S60425 | 59.1 | 0.75 | D1 |
| 2026-01-06 | E09 | 203 | 44.2 | 4.3 | 6.59 | 51 | 79 | 28 | 57.7 | 13.4 | 5.9 | S60422 | 58.7 | 0.77 | D2 |
| 2026-01-06 | E10 | 201 | 38.7 | 9 | 6.19 | 49 | 80 | 29 | 64.4 | 19.1 | 5.7 | S60428 | 65.1 | 0.8 | D2 |
| 2026-01-07 | E01 | 208 | 45.6 | 7.7 | 6.72 | 54 | 80 | 27 | 61.2 | 11.7 | 5.8 | S60434 | 62 | 0.81 | D4 |
| 2026-01-07 | E02 | 204 | 18.6 | 26.8 | 5.31 | 54 | 79 | 25 | 56 | 8.6 | 4.6 | S60439 | 56.9 | 0.74 | D2 |
| 2026-01-07 | E03 | 206 | 39.8 | 6.2 | 6.47 | 54 | 80 | 29 | 52.6 | 10.3 | 5.8 | S60437 | 53.5 | 0.7 | D1 |
| 2026-01-07 | E04 | 203 | 44.3 | 3.7 | 6.64 | 52 | 79 | 24 | 57.9 | 14 | 5.9 | S60438 | 59 | 0.73 | D4 |
| 2026-01-07 | E05 | 202 | 27.2 | 20.5 | 5.61 | 51 | 80 | 26 | 62.7 | 14.3 | 5 | S60435 | 63.9 | 0.78 | D3 |
| 2026-01-07 | E06 | 201 | 38.3 | 8.8 | 6 | 52 | 79 | 27 | 55.8 | 12.1 | 5.5 | S60432 | 56.8 | 0.71 | D3 |
| 2026-01-07 | E08 | 207 | 23.4 | 16 | 5.35 | 55 | 80 | 35 | 47.7 | 7.3 | 4.8 | S60436 | 48.5 | 0.6 | D2 |
| 2026-01-07 | E09 | 209 | 30.5 | 12.3 | 5.61 | 53 | 79 | 32 | 52.7 | 11 | 5.1 | S60431 | 53.5 | 0.69 | D2 |
| 2026-01-07 | E10 | 205 | 32.6 | 14.4 | 5.63 | 57 | 79 | 37 | 52.7 | 6.8 | 5.1 | S60433 | 54 | 0.75 | D1 |
| 2026-01-08 | E01 | 204 | 18.3 | 26.5 | 5.32 | 50 | 80 | 29 | 59 | 12.8 | 4.5 | S60441 | 60.3 | 0.77 | D2 |
| 2026-01-08 | E02 | 209 | 29.4 | 12.1 | 5.68 | 52 | 80 | 29 | 53 | 11.7 | 5 | S60447 | 53.9 | 0.69 | D3 |
| 2026-01-08 | E03 | 202 | 28.1 | 19.9 | 5.59 | 52 | 79 | 19 | 61.9 | 13.5 | 4.9 | S60442 | 63.3 | 0.84 | D1 |
| 2026-01-08 | E04 | 201 | 37.7 | 8.9 | 6.02 | 55 | 79 | 31 | 50.9 | 8.2 | 5.4 | S60443 | 52 | 0.68 | D3 |
| 2026-01-08 | E05 | 207 | 23.4 | 15.8 | 5.3 | 53 | 80 | 36 | 51.4 | 10.4 | 5 | S60448 | 52.4 | 0.67 | D2 |
| 2026-01-08 | E06 | 206 | 39.9 | 5.8 | 6.75 | 51 | 79 | 26 | 56.9 | 14.4 | 6.1 | S60446 | 58 | 0.78 | D1 |
| 2026-01-08 | E07 | 203 | 44.2 | 3.9 | 6.65 | 50 | 79 | 20 | 66.6 | 16.6 | 6 | S60444 | 67.8 | 0.79 | D2 |
| 2026-01-08 | E08 | 205 | 32.8 | 13.9 | 6.07 | 50 | 80 | 21 | 62.7 | 15.8 | 5.3 | S60440 | 63.8 | 0.85 | D4 |
| 2026-01-08 | E09 | 208 | 45.5 | 7.8 | 6.44 | 52 | 79 | 22 | 63.6 | 14.4 | 5.8 | S60445 | 64.6 | 0.87 | D4 |
| 2026-01-09 | E01 | 205 | 33.5 | 13.8 | 5.89 | 54 | 79 | 31 | 55.6 | 9.1 | 5.2 | S60456 | 56.5 | 0.73 | D1 |
| 2026-01-09 | E02 | 207 | 23.5 | 16 | 5.31 | 55 | 80 | 33 | 49.2 | 8.8 | 4.8 | S60453 | 50.4 | 0.64 | D4 |
| 2026-01-09 | E04 | 201 | 38 | 8.9 | 6.33 | 58 | 80 | 31 | 52.1 | 7.5 | 5.4 | S60449 | 52.8 | 0.68 | D4 |
| 2026-01-09 | E05 | 204 | 18 | 26.6 | 5.44 | 56 | 80 | 33 | 54.7 | 6.1 | 4.9 | S60450 | 55.5 | 0.68 | D1 |
| 2026-01-09 | E06 | 203 | 44.9 | 4.5 | 6.8 | 57 | 79 | 29 | 53 | 8.2 | 6.1 | S60457 | 53.7 | 0.69 | D4 |
| 2026-01-09 | E07 | 202 | 27.6 | 19.7 | 5.89 | 55 | 79 | 27 | 59.6 | 8.6 | 5.1 | S60454 | 60.7 | 0.71 | D2 |
| 2026-01-09 | E08 | 206 | 39.9 | 5.8 | 6.66 | 56 | 80 | 32 | 51.7 | 8.1 | 5.7 | S60452 | 52.6 | 0.69 | D2 |
| 2026-01-09 | E09 | 209 | 29.4 | 12 | 5.23 | 57 | 80 | 40 | 44.8 | 6.3 | 4.8 | S60451 | 45.3 | 0.62 | D3 |
| 2026-01-09 | E10 | 208 | 46.9 | 8 | 6.53 | 56 | 79 | 32 | 58.6 | 8.4 | 5.8 | S60455 | 59.7 | 0.77 | D3 |
| 2026-01-12 | E01 | 207 | 24.1 | 15.9 | 5.21 | 52 | 80 | 36 | 50.9 | 10.7 | 4.8 | S60458 | 51.8 | 0.6 | D4 |
| 2026-01-12 | E02 | 205 | 33.6 | 14.1 | 6.09 | 48 | 80 | 15 | 67.2 | 19.2 | 5.6 | S60464 | 68.4 | 0.87 | D2 |
| 2026-01-12 | E03 | 208 | 45.9 | 8.3 | 5.89 | 52 | 79 | 18 | 63.1 | 13 | 5.1 | S60461 | 64.2 | 0.84 | D1 |
| 2026-01-12 | E04 | 204 | 17.8 | 26.9 | 5.83 | 51 | 79 | 21 | 61.6 | 12.7 | 5.3 | S60459 | 62.7 | 0.89 | D2 |
| 2026-01-12 | E05 | 209 | 30.1 | 12.1 | 5.65 | 48 | 80 | 31 | 56.6 | 15.8 | 5.2 | S60465 | 57.5 | 0.72 | D3 |
| 2026-01-12 | E07 | 201 | 38.3 | 8.9 | 6.13 | 54 | 79 | 27 | 59.6 | 9.6 | 5.6 | S60463 | 60.8 | 0.69 | D1 |
| 2026-01-12 | E08 | 206 | 40.4 | 6.1 | 6.44 | 52 | 79 | 24 | 58.9 | 14.3 | 5.7 | S60462 | 60.1 | 0.76 | D4 |
| 2026-01-12 | E09 | 203 | 43.9 | 3.7 | 6.91 | 54 | 79 | 29 | 56.5 | 11.4 | 6.5 | S60466 | 57.7 | 0.78 | D4 |
| 2026-01-12 | E10 | 202 | 27.1 | 19.9 | 5.92 | 49 | 79 | 29 | 63.2 | 16.2 | 5.1 | S60460 | 64.4 | 0.85 | D3 |
| 2026-01-13 | E01 | 209 | 29.3 | 12.1 | 5.47 | 52 | 79 | 33 | 53.1 | 13.1 | 5 | S60467 | 53.9 | 0.68 | D2 |
| 2026-01-13 | E02 | 204 | 17.8 | 26.9 | 5.4 | 52 | 79 | 22 | 59.6 | 12.6 | 5 | S60473 | 60.6 | 0.72 | D3 |
| 2026-01-13 | E03 | 206 | 39.7 | 6 | 6.64 | 54 | 80 | 26 | 55.2 | 10.8 | 6.1 | S60469 | 55.9 | 0.69 | D4 |

… (465 more rows and more columns in the original file)

**Sheet: Data\_Cells**

| Data: cell group snapshots |   |   |   |   |
|---|---|---|---|---|
| Copied from cell\_snapshots\_mar2026.csv. |   |   |   |   |
| Bus | Module | Cell group | Rested V after discharge | V at charge end |
| E01 | 1 | 1 | 2.958 | 3.557 |
| E01 | 1 | 2 | 2.937 | 3.578 |
| E01 | 1 | 3 | 2.901 | 3.556 |
| E01 | 1 | 4 | 2.991 | 3.558 |
| E01 | 1 | 5 | 2.951 | 3.532 |
| E01 | 1 | 6 | 2.924 | 3.543 |
| E01 | 1 | 7 | 2.949 | 3.555 |
| E01 | 1 | 8 | 2.923 | 3.567 |
| E01 | 1 | 9 | 2.958 | 3.536 |
| E01 | 1 | 10 | 2.932 | 3.534 |
| E01 | 2 | 11 | 2.971 | 3.594 |
| E01 | 2 | 12 | 2.946 | 3.52 |
| E01 | 2 | 13 | 2.939 | 3.567 |
| E01 | 2 | 14 | 2.997 | 3.593 |
| E01 | 2 | 15 | 2.979 | 3.584 |
| E01 | 2 | 16 | 2.945 | 3.554 |
| E01 | 2 | 17 | 2.965 | 3.575 |
| E01 | 2 | 18 | 2.977 | 3.577 |
| E01 | 2 | 19 | 2.939 | 3.536 |
| E01 | 2 | 20 | 2.947 | 3.569 |
| E01 | 3 | 21 | 2.924 | 3.57 |
| E01 | 3 | 22 | 2.97 | 3.593 |
| E01 | 3 | 23 | 2.901 | 3.6 |
| E01 | 3 | 24 | 3.017 | 3.593 |
| E01 | 3 | 25 | 2.987 | 3.539 |
| E01 | 3 | 26 | 2.968 | 3.573 |
| E01 | 3 | 27 | 2.98 | 3.589 |
| E01 | 3 | 28 | 2.943 | 3.524 |
| E01 | 3 | 29 | 2.997 | 3.567 |
| E01 | 3 | 30 | 2.909 | 3.57 |
| E01 | 4 | 31 | 3.006 | 3.579 |
| E01 | 4 | 32 | 2.955 | 3.575 |
| E01 | 4 | 33 | 2.998 | 3.574 |
| E01 | 4 | 34 | 2.941 | 3.557 |
| E01 | 4 | 35 | 3.003 | 3.583 |
| E01 | 4 | 36 | 2.953 | 3.553 |
| E01 | 4 | 37 | 2.999 | 3.58 |
| E01 | 4 | 38 | 2.929 | 3.556 |
| E01 | 4 | 39 | 2.906 | 3.526 |
| E01 | 4 | 40 | 2.942 | 3.523 |
| E01 | 5 | 41 | 2.956 | 3.579 |
| E01 | 5 | 42 | 2.931 | 3.527 |
| E01 | 5 | 43 | 2.901 | 3.541 |
| E01 | 5 | 44 | 2.928 | 3.568 |
| E01 | 5 | 45 | 2.989 | 3.557 |
| E01 | 5 | 46 | 2.944 | 3.544 |
| E01 | 5 | 47 | 2.967 | 3.559 |
| E01 | 5 | 48 | 2.91 | 3.514 |
| E01 | 5 | 49 | 2.922 | 3.56 |
| E01 | 5 | 50 | 2.948 | 3.564 |
| E01 | 6 | 51 | 2.922 | 3.545 |
| E01 | 6 | 52 | 2.952 | 3.58 |
| E01 | 6 | 53 | 2.983 | 3.569 |
| E01 | 6 | 54 | 2.91 | 3.535 |
| E01 | 6 | 55 | 3.009 | 3.595 |
| E01 | 6 | 56 | 2.953 | 3.536 |
| E01 | 6 | 57 | 2.923 | 3.506 |

… (1,143 more rows in the original file)

## Memo\_electric\_bus\_batteries.docx

[Open the file](output/Memo_electric_bus_batteries.docx) · Word document, 41 KB

**Memo**

**To** Glenda Jenkins

**From** Fatima Stevens

**Cc** Dennis Hughes, Latoya Woods, Wei Johnston, Matthew Kim

**Date** April 15, 2026

**Subject** Electric bus batteries, warranty claims and the May 4 blocks

**Send two claims, not five: E07 first, then E03.** E07 is not on the dashboard list, but it is worn below the warranty line, and the last safe day for Norvane to have its claim is **May 6**. Of the five buses on the list, only E03 qualifies. The other four would likely be turned down, at \$6,200 each plus freight.

**Park E05 until its right rear brake is fixed.** Its battery is fine. The brake is dragging and the pad is about at its limit.

**All nine May 4 blocks can be covered on a 95 °F day**, but only if we go back to charging to 100%, block 301 gets its midday charge, and E10 is kept for block 302.

**I need two decisions from you:** approve charging to 100% now, and approve a rental cutaway as the spare while the two packs are at Norvane (about \$23,000 in total; the first order is due April 27).

#### What's going on with each bus

The warranty covers a pack that holds less than 80% of its rated charge. “Measured” is from Matthew’s March checks, corrected to the 77 °F the warranty calls for.

| **Bus** | **Dash** | **Measured** | **What’s really going on**                                                                                                                                                                            | **Claim?**           |
|---------|----------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| E01     | 85%      | 88%          | Healthy.                                                                                                                                                                                              | No                   |
| E02     | 77%      | 87%          | Healthy. The dashboard is wrong. The range drivers lost is the 80% charging limit, plus a gauge that drops about 13% too fast.                                                                        | No                   |
| E03     | 76%      | **76%**      | One weak cell group, in module 5, shuts the whole pack down early. That fits the reduced-power trips in January and April.                                                                            | **Yes, by April 30** |
| E04     | 78%      | **78%**      | The cells are good. The module we took from E11 in November is out of step with the rest, so the pack stops early. That is maintenance, which the warranty leaves out. Should come back to about 89%. | No, equalize it      |
| E05     | 86%      | 89%          | Healthy battery. The bus has used about 14% more energy to move since the February 6 parking brake cable job.                                                                                         | No, fix brake        |
| E06     | 79%      | 82%          | Passes, but it is the closest to the line. It was tested cold, on a charger that reads low; either one uncorrected makes it look like a fail.                                                         | Not now, retest      |
| E07     | 84%      | **77%**      | Worn across the whole pack. The current sensor we put in last October reads about 7% high, which hides it. It also makes the bus look like an energy hog, and it is not.                              | **Yes, by April 22** |
| E08     | 79%      | 89%          | Healthy, our second-best pack. The dashboard is wrong.                                                                                                                                                | No                   |
| E09     | 83%      | 86%          | Healthy.                                                                                                                                                                                              | No                   |
| E10     | 93%      | 94%          | Healthy, our best pack.                                                                                                                                                                               | No                   |

The dashboard health number is an estimate. It only corrects itself after a full charge followed by a deep discharge, and the 80% limit has kept that from happening since November.

#### The two claims

- **E07: at Norvane by Wednesday, April 22.** That leaves two weeks if they send something back. We should use the charger’s meter reading, not the bus’s own, and tell them about the sensor up front. The meter gives 271 Ah; the claim line is 280. Hand deliver it in Hayward and get a dated receipt.

- **E03: at Norvane by Thursday, April 30.** Its last safe day is July 18. The charger’s meter gives 263 Ah. Replacing module 5 should fix it.

- **One gap to close now.** Each claim needs 12 months of service history. Our folder starts August 6, 2025, so Matthew has to find April through July. Without it the claim is not complete, and the clock keeps running.

- **Send one pack at a time.** Norvane has each for 25 working days. E07 goes May 11 and the bus is back in service June 22. E03 goes June 22 and is back August 3. Both fit Norvane’s 90-day limit. We pay the labor to remove and refit.

#### What the shop does, in order

1.  **E05, now.** Free up the right rear brake, check the cable, caliper and rotor, and replace the rear pads. The pad went from 11 mm to 6 mm by March 19. At that rate it reached the 3 mm limit about two working days after April 10.

2.  **E07 claim,** starting with the missing service history.

3.  **E04, plugged in from Friday evening, April 17, to Monday, April 27.** Equalizing takes about 210 hours on the charger at 100%. It waits until E05 is back, because we need nine buses each weekday. The latest start is Thursday evening, April 23. Retest the weekend of May 2; if it still fails, we have until August 11 to claim.

4.  **All buses back to 100%** by April 27, and the **E03 claim** out by April 30.

5.  **E02 and E08: reset the dashboards** before May 4 with a full charge and a deep discharge. Until then, E02 could show about 8% at the end of a hot day when it really has 19%.

6.  **Charger D4:** get the meter recalibrated. It reads 5% low. It still charges fine, but do not use it for warranty tests.

7.  **E07’s sensor:** correct its setting before the pack leaves May 11. The claim does not wait for this.

8.  **E06: retest warm** in June or July. Its last safe claim day is September 19.

#### Who runs what from May 4

Every bus leaves at 100%. The last column is what is left at pull-in after a 95 °F day with the A/C on. Latoya’s minimum is 15%.

| **Block**               | **Bus** | **Left at pull-in** | **Notes**                                                                         |
|-------------------------|---------|---------------------|-----------------------------------------------------------------------------------|
| 301 North First / BART  | **E08** | 22%                 | Needs at least 25 minutes on a charger at the yard layover. Without it, 4%.       |
| 302 Edenvale            | **E10** | 18%                 | The only bus that can do it.                                                      |
| 303 Tasman / Great Mall | **E01** | 20%                 |                                                                                   |
| 304 Cottle              | **E02** | 19%                 |                                                                                   |
| 305 Downtown / SJSU     | **E05** | 21%                 | After the brake repair. With the brake dragging it misses, just under 15%.        |
| 306 Coyote Valley       | **E09** | 22%                 |                                                                                   |
| 307 Good Samaritan      | **E06** | 25%                 | E06 cannot do 301 to 305.                                                         |
| 308 Evergreen           | **E04** | 21%                 | Works even if equalizing runs late.                                               |
| 309 Airport lot         | **E03** | 25%                 | E07 takes over June 22, when E03’s pack goes out. E03 is the spare from August 3. |
| Spare, May 4 to 8       | **E07** |                     | Can do 307, 308 or 309. For a bigger block, E04 moves up and E07 takes 308.       |

#### What doesn’t work in the current plan, and what I’d do

- **The 80% charging limit.** On a hot day at 80%, five of the ten buses can do 309, the easiest block, and no bus can do any of the others. I’d end it. Stopping at 80% may slow wear somewhat, and nothing we have says by how much, but it also stops the packs from evening themselves out and lets the gauges drift. As a compromise, buses that sit all weekend can wait until Sunday night for the last of the charge. Overnight charging still fits after 6 PM, at about five hours across four chargers.

- **Block 301 depends on the layover.** Hold a charger for E08 every day. If it misses the charge, a different bus should take the afternoon. Anita should check what a midday charge of about 22 kWh does to the PG&E bill.

- **Block 302 has no electric backup at 95 °F.** If E10 is down, E08 can cover on days averaging up to about 93 °F. Cutting about three local miles would let E04, E05 and E08 all back it up, so I’d ask Latoya to look for that.

- **There is no spare while a pack is away.** That is 28 weekdays for E07 and 29 for E03. I’d rent a cutaway at \$410 a day. It can run any block, including 302. The alternative is to go without and risk a missed block when a bus breaks down.

#### What I assumed

E05 has had no brake work since March 19. Energy used per mile is the same in summer as it was this winter, with A/C added. Plugging in and unplugging at the layover takes five minutes. Norvane uses all the time it is allowed. “Last safe day” is one day before the date in our tracker, because the warranty can be read either way. The bus-by-bus numbers are in the workbook.
