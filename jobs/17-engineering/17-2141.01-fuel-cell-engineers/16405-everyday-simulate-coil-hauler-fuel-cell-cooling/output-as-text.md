# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TC85\_core\_selection.pdf

[Open the file](output/TC85_core_selection.pdf) · PDF, 725 KB

```
--- page 1 of 2 ---
TC85 / SPM-80 hot-day cooling. Module data: SPM-80-ICD-004 Rev C. Truck data: TC85 cooling package Rev 3.
Page 1 of 2
TC85 hot-day cooling: buy the RC-2206
SPM-80 in the TC85 coil hauler, Nueces Bend duty cycle. For Monique Crawford, Turtle Creek Tractor Co.
Buy the RC-2206. On the 43 °C day with an end-of-life (EOL) module it delivers 99.0 % of the requested energy,
against your 98 % mark. The RC-2204 delivers 95.1 % and fails. Even with a new (BOL) module the RC-2204 only
reaches 98.1 %, so it would drop under the mark as the stack ages.
43 °C ambient, EOL module
RC-2204
RC-2206
Energy delivered (pass mark 98 %)
95.1 %   FAIL
99.0 %   PASS
Peak stack outlet
82.0 °C
81.0 °C
Time below requested power, of 2 h
26 min
11 min
Battery covers: energy / largest gap
4.1 kWh / 14 kW
0.8 kWh / 6 kW
Ambient limit, stack outlet at or under 80 °C all cycle
29.5 °C
37.5 °C
The RC-2206 still derates at 43 °C late in life. Above 37.5 °C ambient, an EOL module passes 80 °C on the long
loaded hauls and cuts power, to 72 kW at the lowest. That is inside your pass mark. With a new module it peaks at
79.8 °C at 43 °C and does not derate.
Load bank match: the core gives 90 % of the core maker figures on the truck
The factor is 0.90 (0.898 in the model). It comes from the two 80 kW holds, where the valve is fully open and the
fans are fixed at 70 %. With the published data the model reads 5 °C low there. With the factor, the mean error in all
seven steady holds is under 0.05 °C and the largest one-second error is 0.5 °C. Between holds the worst error is
1.8 °C, for a few seconds each time the valve opens onto a cold core (13:46 and 14:17).

--- page 2 of 2 ---
TC85 / SPM-80 hot-day cooling. Module data: SPM-80-ICD-004 Rev C. Truck data: TC85 cooling package Rev 3.
Page 2 of 2
43 °C ambient: both cores over the two-hour cycle
All eight cases
Case
Core
Module
Ambient
°C
Peak stack
outlet, °C
Peak
at, s
Below
request, s
Requested,
kWh
Delivered,
kWh
Delivered,
%
Lowest
limit, kW
Fans full,
% of time
1
RC-2204
BOL
35
78.7
4162
0
82.8
82.8
100.0
80.0
11
2
RC-2204
BOL
43
81.3
2620
887
82.8
81.2
98.1
69.4
32
3
RC-2204
EOL
35
81.0
1875
504
82.8
82.2
99.3
72.6
24
4
RC-2204
EOL
43
82.0
332
1574
82.8
78.8
95.1
63.9
35
5
RC-2206
BOL
35
75.5
4154
0
82.8
82.8
100.0
80.0
0
6
RC-2206
BOL
43
79.8
4162
0
82.8
82.8
100.0
80.0
15
7
RC-2206
EOL
35
77.6
4160
0
82.8
82.8
100.0
80.0
6
8
RC-2206
EOL
43
81.0
1867
631
82.8
82.0
99.0
71.9
27
How firm the pass is
The RC-2206 has not been run on the truck, so its 0.90 is carried over from the RC-2204. It keeps 98 % down to a
factor of 0.84, or with air at the core 7 °C above ambient instead of 5. It does not survive both: a factor of 0.85 with
6 °C gives 97.7 %. The RC-2204 fails even at the full published figures (97.5 %).
After the first RC-2206 is fitted, repeat the 80 kW hold with the fans at 70 %, and rerun the model with the new
factor. Keep the core face clean and the recirculation gaps sealed in service, since both eat the same margin.
```

## TC85\_SPM80\_results.xlsx

[Open the file](output/TC85_SPM80_results.xlsx) · Excel workbook, 6.7 MB

**Sheet: Summary**

| TC85 hot-day cooling, SPM-80: results |   |   |   |
|---|---|---|---|
| Buy the RC-2206. It meets the pass mark at 43 °C with an EOL module. The RC-2204 does not. |   |   |   |
|   | RC-2204 | RC-2206 | Where it comes from |
| Energy delivered, 43 °C, EOL, % | 95.0789 | 98.9994 | Cases sheet, cases 4 and 8 |
| Pass mark, 98 % at 43 °C, EOL | FAIL | PASS | Cases sheet |
| Peak stack outlet, 43 °C, EOL, °C | 82.0493 | 81.0414 | Cases sheet. Both cores pass 80 °C, so both derate |
| Lowest power limit, 43 °C, EOL, kW | 63.86 | 71.91 | Cases sheet |
| Energy delivered, 43 °C, BOL, % | 98.0696 | 100 | Cases sheet, cases 2 and 6 |
| Ambient limit, 80 °C stack outlet, EOL, °C | 29.5 | 37.5 | Ambient limits sheet, nearest 0.5 °C |
| Core heat rejection factor on core maker data | 0.898 | 0.898 | Fitted on the RC-2204, 80 kW load bank holds. Carried over to the RC-2206, not measured on it |
| What was assumed |   |   |   |
| Module data is SPM-80-ICD-004 Rev C. Truck data is TC85\_cooling\_package\_rev3.xlsx. Load bank unit (38 h on stack) is run on the BOL column. |   |   |   |
| Air on the core is ambient + 5 °C in all cases, as on the Loop sheet. The load bank log agrees: core face air ran 5.0 °C above bay air. |   |   |   |
| Stack outlet temperature is the stack and its 4 L of coolant as one mass (ICD section 2). Hoses are small cells in series, so cold coolant arrives late, as on the truck. |   |   |   |
| Core tables are read by straight lines. Below 20 L/min heat rejection falls in proportion to flow. Aluminum specific heat is taken as 0.90 kJ/(kg·K). |   |   |   |
| Pump flow is ICD Table 2 for both cores. External drop is 31 kPa (RC-2204) and 36 kPa (RC-2206), under the 45 kPa the pump holds. |   |   |   |
| In standby after the breaker trip the stack makes no heat and the pump runs at 60 L/min, as logged. |   |   |   |
| The request never moves faster than 3 kW/s up or 6 kW/s down, inside the module ramp limits, so only the derate can hold power back. |   |   |   |
| Battery shortfall is not added back to the request, as the Cases sheet asks. |   |   |   |
| The LT circuit (DC/DC converter, compressor motor) is not modeled. |   |   |   |
| Sheets |   |   |   |
| Load bank | Steady holds, hand check of the factor, overlay chart |   |   |
| Cases | The eight-case table |   |   |
| Ambient limits | Limits and the sweep behind them |   |   |
| Margin | Effect of a weaker core or hotter air |   |   |
| Load bank 1 s | Log and model, every second |   |   |
| Case 1 to Case 8 | 1-second traces |   |   |

**Sheet: Load bank**

| Load bank comparison, unit 003, RC-2204, BOL module |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Measured, model and error columns are formulas on the Load bank 1 s sheet. |   |   |   |   |   |   |   |   |   |
| Steady hold | Settled window, from | to | Measured stack outlet, °C | Model stack outlet, °C | Mean error, °C | Largest 1-second error, °C | Within 1 °C | Used to set factor | Mean error with factor 1.00, °C |
| 40 kW, fans auto | 13:50:00 | 13:52:59 | 69.3833 | 69.3948 | 0.0115 | 0.31 | YES | no | -0.3126 |
| 60 kW, fans auto | 13:55:00 | 14:02:59 | 71.5608 | 71.5722 | 0.0114 | 0.51 | YES | no | -0.5297 |
| 80 kW, fans 70 % manual (1) | 14:11:00 | 14:14:59 | 78.5763 | 78.5657 | -0.0105 | 0.47 | YES | yes | -5.0736 |
| 80 kW, fans 70 % manual (2) | 14:23:00 | 14:24:59 | 78.925 | 78.8878 | -0.0372 | 0.33 | YES | yes | -4.9978 |
| 50 kW, fans auto | 14:27:30 | 14:29:59 | 70.5093 | 70.5091 | -0.0002 | 0.41 | YES | no | -0.4808 |
| 70 kW, fans auto | 14:31:30 | 14:32:59 | 73.0933 | 73.0951 | 0.0018 | 0.31 | YES | no | -0.8467 |
| 60 kW, fans auto (repeat) | 14:37:30 | 14:39:59 | 71.6867 | 71.7003 | 0.0136 | 0.4 | YES | no | -0.5341 |
| Only the two 80 kW holds set the factor: valve fully open and fans fixed at 70 %. In the other holds the fan control makes up for a weaker core, so they barely move with the factor. |   |   |   |   |   |   |   |   |   |
| The 30 kW and 15 kW steps are left out of the table. Stack outlet was still moving when each ended. They are in the chart and the 1-second sheet. |   |   |   |   |   |   |   |   |   |
| Hand check of the factor, first 80 kW hold |   |   | Blue = input. Independent of the transient model. |   |   |   |   |   |   |
| Heat to HT coolant at 80 kW, BOL (ICD sections 3 and 4) | 82.2 | kW |   |   |   |   |   |   |   |
| Pump flow (ICD Table 2 at 347 A) | 175 | L/min |   |   |   |   |   |   |   |
| Share through core, valve full open | 97 | % |   |   |   |   |   |   |   |
| Measured stack outlet | 78.5763 | °C |   |   |   |   |   |   |   |
| Measured air on core face | 28.7975 | °C |   |   |   |   |   |   |   |
| Air flow at 70 % fan, RC-2204 | 2.715 | kg/s |   |   |   |   |   |   |   |
| Core maker heat at 169.75 L/min, 2.715 kg/s, 35 °C | 64.2 | kW |   |   |   |   |   |   |   |
| Core maker heat at the measured temperature difference | 91.3084 | kW |   |   |   |   |   |   |   |
| Factor = ICD heat / core maker heat | 0.9002 |   |   |   |   |   |   |   |   |
| Heat from logged flow and stack rise, for comparison | 82.1278 | kW |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Cases**

| Hot-day cases, Nueces Bend duty cycle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All figures are formulas on the Case 1 to Case 8 sheets. Pass mark: at least 98 % of requested energy at 43 °C ambient, EOL module. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Core | Module | Ambient, °C | Peak stack outlet, °C | Time of peak, s | Clock at peak | Time delivered below request, s | Time stack outlet above 80 °C, s | Energy requested, kWh | Energy delivered, kWh | Energy delivered, % | Battery covers, kWh | Largest gap, kW | Lowest power limit, kW | Time with fans at 100 %, % of cycle |
| 1 | RC-2204 | BOL | 35 | 78.7464 | 4162 | 07:21:22 | 0 | 0 | 82.8292 | 82.8292 | 100 | 0 | 0 | 80 | 10.5139 |
| 2 | RC-2204 | BOL | 43 | 81.3351 | 2620 | 06:55:40 | 887 | 1398 | 82.8292 | 81.2303 | 98.0696 | 1.5989 | 8.634 | 69.37 | 31.6944 |
| 3 | RC-2204 | EOL | 35 | 80.9505 | 1875 | 06:43:15 | 504 | 812 | 82.8292 | 82.2376 | 99.2858 | 0.5916 | 5.373 | 72.63 | 24.4444 |
| 4 | RC-2204 | EOL | 43 | 82.0493 | 332 | 06:17:32 | 1574 | 2001 | 82.8292 | 78.7531 | 95.0789 | 4.0761 | 14.136 | 63.86 | 35.2917 |
| 5 | RC-2206 | BOL | 35 | 75.493 | 4154 | 07:21:14 | 0 | 0 | 82.8292 | 82.8292 | 100 | 0 | 0 | 80 | 0 |
| 6 | RC-2206 | BOL | 43 | 79.7554 | 4162 | 07:21:22 | 0 | 0 | 82.8292 | 82.8292 | 100 | 0 | 0 | 80 | 15.375 |
| 7 | RC-2206 | EOL | 35 | 77.5607 | 4160 | 07:21:20 | 0 | 0 | 82.8292 | 82.8292 | 100 | 0 | 0 | 80 | 6.4306 |
| 8 | RC-2206 | EOL | 43 | 81.0414 | 1867 | 06:43:07 | 631 | 988 | 82.8292 | 82.0003 | 98.9994 | 0.8288 | 6.091 | 71.91 | 27.2778 |
| Where the module derates, stack outlet settles near the same value on every long loaded haul, so several peaks lie within 0.1 °C of each other. The time given is the highest one, by a few thousandths of a degree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ICD Table 1 allows 10 °C across the stack. In cases 3, 5 and 7 the model passes it for 3 to 7 s, at about 235 to 247 s, when the valve first opens and cold coolant comes back from the core (worst 11.4 °C, case 7). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The load bank log shows the same thing on the truck, for 10 s at 13:46:19 (worst 12.4 °C). At 43 °C ambient the model stays under 9 °C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Ambient limits**

| Ambient limit of each core |   |   |   |   |
|---|---|---|---|---|
| Highest ambient where stack outlet stays at or under 80 °C for the whole Nueces Bend cycle, EOL module. Core factor 0.898 on both cores. |   |   |   |   |
| Core | Ambient limit, nearest 0.5 °C | Ambient limit, exact, °C | Same test, BOL module, exact, °C | 98 % energy met up to, EOL, exact, °C |
| RC-2204 | 29.5 | 29.67 | 36.37 | 38.31 |
| RC-2206 | 37.5 | 37.65 | 43.26 | 45.08 |
| The exact values come from a bisection in the model (to 0.01 °C). The sweep below shows the same crossings. |   |   |   |   |
| Sweep, EOL module |   |   |   |   |
| Ambient, °C | RC-2204 peak stack outlet, °C | RC-2204 energy delivered, % | RC-2206 peak stack outlet, °C | RC-2206 energy delivered, % |
| 25 | 76.633 | 100 | 74.648 | 100 |
| 25.5 | 76.784 | 100 | 74.756 | 100 |
| 26 | 76.936 | 100 | 74.866 | 100 |
| 26.5 | 77.215 | 100 | 74.98 | 100 |
| 27 | 77.634 | 100 | 75.095 | 100 |
| 27.5 | 78.066 | 100 | 75.212 | 100 |
| 28 | 78.505 | 100 | 75.33 | 100 |
| 28.5 | 78.948 | 100 | 75.45 | 100 |
| 29 | 79.395 | 100 | 75.572 | 100 |
| 29.5 | 79.845 | 100 | 75.695 | 100 |
| 30 | 80.296 | 100 | 75.821 | 100 |
| 30.5 | 80.37 | 99.986 | 75.947 | 100 |
| 31 | 80.43 | 99.957 | 76.076 | 100 |
| 31.5 | 80.494 | 99.921 | 76.206 | 100 |
| 32 | 80.559 | 99.868 | 76.339 | 100 |
| 32.5 | 80.624 | 99.793 | 76.473 | 100 |
| 33 | 80.689 | 99.708 | 76.608 | 100 |
| 33.5 | 80.754 | 99.617 | 76.746 | 100 |
| 34 | 80.819 | 99.519 | 76.89 | 100 |
| 34.5 | 80.885 | 99.412 | 77.122 | 100 |
| 35 | 80.95 | 99.286 | 77.561 | 100 |
| 35.5 | 81.016 | 99.141 | 78.012 | 100 |
| 36 | 81.082 | 98.977 | 78.469 | 100 |
| 36.5 | 81.148 | 98.794 | 78.929 | 100 |
| 37 | 81.215 | 98.594 | 79.392 | 100 |
| 37.5 | 81.282 | 98.378 | 79.857 | 100 |
| 38 | 81.35 | 98.151 | 80.302 | 99.999 |
| 38.5 | 81.418 | 97.912 | 80.369 | 99.979 |
| 39 | 81.487 | 97.661 | 80.439 | 99.944 |
| 39.5 | 81.557 | 97.4 | 80.514 | 99.891 |
| 40 | 81.627 | 97.125 | 80.589 | 99.808 |
| 40.5 | 81.697 | 96.831 | 80.664 | 99.712 |
| 41 | 81.767 | 96.524 | 80.739 | 99.605 |
| 41.5 | 81.837 | 96.189 | 80.814 | 99.488 |
| 42 | 81.907 | 95.84 | 80.89 | 99.351 |
| 42.5 | 81.978 | 95.472 | 80.965 | 99.186 |
| 43 | 82.049 | 95.079 | 81.041 | 98.999 |
| 43.5 | 82.121 | 94.671 | 81.118 | 98.789 |
| 44 | 82.193 | 94.247 | 81.194 | 98.56 |
| 44.5 | 82.265 | 93.811 | 81.271 | 98.309 |
| 45 | 82.337 | 93.357 | 81.35 | 98.042 |
| 45.5 | 82.408 | 92.894 | 81.429 | 97.759 |
| 46 | 82.479 | 92.42 | 81.509 | 97.463 |

(1 chart on this sheet)

**Sheet: Margin**

| How much margin the result has: 43 °C ambient, EOL module |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a model run. The factor for the RC-2206 is carried over from the RC-2204 and has not been measured. |   |   |   |   |   |   |   |   |   |   |
| What changed | Core heat rejection factor | Air rise ahead of core, °C | RC-2204 peak, °C | RC-2204 energy, % | RC-2204 time below request, s | RC-2204 pass mark | RC-2206 peak, °C | RC-2206 energy, % | RC-2206 time below request, s | RC-2206 pass mark |
| Base case | 0.898 | 5 | 82.05 | 95.08 | 1574 | FAIL | 81.04 | 99 | 631 | PASS |
| Core maker figures as published | 1 | 5 | 81.52 | 97.48 | 1023 | FAIL | 80.49 | 99.9 | 221 | PASS |
| Core 5 points better | 0.95 | 5 | 81.78 | 96.45 | 1285 | FAIL | 80.76 | 99.57 | 411 | PASS |
| Factor up by 0.02 (stack outlet reading 1 °C lower) | 0.918 | 5 | 81.94 | 95.64 | 1452 | FAIL | 80.93 | 99.25 | 544 | PASS |
| Factor down by 0.02 (stack outlet reading 1 °C higher) | 0.878 | 5 | 82.16 | 94.48 | 1652 | FAIL | 81.15 | 98.7 | 719 | PASS |
| Core 5 points worse | 0.85 | 5 | 82.31 | 93.58 | 1768 | FAIL | 81.31 | 98.2 | 858 | PASS |
| Core 10 points worse | 0.8 | 5 | 82.6 | 91.83 | 1883 | FAIL | 81.6 | 97.13 | 1104 | FAIL |
| Air 1 °C hotter | 0.898 | 6 | 82.19 | 94.25 | 1680 | FAIL | 81.19 | 98.56 | 759 | PASS |
| Air 2 °C hotter | 0.898 | 7 | 82.34 | 93.36 | 1813 | FAIL | 81.35 | 98.04 | 903 | PASS |
| Air 3 °C hotter | 0.898 | 8 | 82.49 | 92.43 | 1875 | FAIL | 81.51 | 97.47 | 1031 | FAIL |
| Core 5 points worse and air 1 °C hotter | 0.85 | 6 | 82.45 | 92.69 | 1848 | FAIL | 81.46 | 97.67 | 976 | FAIL |
| Core 5 points worse and air 2 °C hotter | 0.85 | 7 | 82.6 | 91.78 | 1905 | FAIL | 81.61 | 97.07 | 1134 | FAIL |
| The RC-2206 meets the 98 % mark down to a factor of 0.84, or with air up to 7 °C above ambient at the core, one at a time but not both. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Load bank 1 s**

| Load bank run, unit 003, 5 November 2026: log and model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Model inputs: logged net power and core face air, plus logged fan % where fan\_mode = MAN. In AUTO the model runs the truck fan control itself. Blank log rows (13:58:43 to 13:58:48) stay blank. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Net power, log, kW | Air on core, log, °C | Stack outlet, log, °C | Stack outlet, model, °C | Error, °C | Stack outlet, model, factor 1.00, °C | Stack inlet, log, °C | Stack inlet, model, °C | Core outlet, log, °C | Core outlet, model, °C | Fan, log, % | Fan, model, % | Stack current, log, A | Stack current, model, A |
| 0 | 13:40:00 | 11.9 | 21.9 | 22.1 | 22.1 | 0 | 22.1 | 21.5 | 22.1 | 21.9 | 22.1 | 0 | 0 | 43.1 | 42.2 |
| 1 | 13:40:01 | 16.4 | 21.9 | 21.9 | 22.18 | 0.28 | 22.18 | 21.6 | 22.1 | 21.8 | 22.1 | 0 | 0 | 57.6 | 58.2 |
| 2 | 13:40:02 | 20 | 22 | 22.1 | 22.29 | 0.19 | 22.29 | 21.8 | 22.1 | 21.8 | 22.1 | 0 | 0 | 72.1 | 71.3 |
| 3 | 13:40:03 | 19.9 | 22.2 | 22.1 | 22.42 | 0.32 | 22.42 | 21.9 | 22.1 | 21.8 | 22.1 | 0 | 0 | 71.2 | 71 |
| 4 | 13:40:04 | 20 | 22.1 | 22.3 | 22.55 | 0.25 | 22.55 | 22 | 22.1 | 21.9 | 22.1 | 0 | 0 | 71.9 | 71.3 |
| 5 | 13:40:05 | 19.9 | 22.2 | 22.5 | 22.67 | 0.17 | 22.67 | 22.1 | 22.1 | 21.8 | 22.1 | 0 | 0 | 71.6 | 71 |
| 6 | 13:40:06 | 19.8 | 22.4 | 22.5 | 22.78 | 0.28 | 22.78 | 21.8 | 22.1 | 21.9 | 22.1 | 0 | 0 | 71.6 | 70.6 |
| 7 | 13:40:07 | 19.8 | 22.2 | 22.8 | 22.89 | 0.09 | 22.89 | 21.6 | 22.11 | 21.9 | 22.1 | 0 | 0 | 71.8 | 70.6 |
| 8 | 13:40:08 | 20.2 | 22.3 | 22.9 | 22.99 | 0.09 | 22.99 | 22.1 | 22.12 | 21.7 | 22.1 | 0 | 0 | 71.6 | 72.1 |
| 9 | 13:40:09 | 20.1 | 22.5 | 23 | 23.1 | 0.1 | 23.1 | 22.2 | 22.15 | 21.9 | 22.1 | 0 | 0 | 70.5 | 71.7 |
| 10 | 13:40:10 | 20 | 22.6 | 23.1 | 23.19 | 0.09 | 23.19 | 22 | 22.19 | 21.9 | 22.1 | 0 | 0 | 70.3 | 71.3 |
| 11 | 13:40:11 | 19.9 | 22.6 | 23.2 | 23.29 | 0.09 | 23.29 | 22.2 | 22.24 | 21.5 | 22.1 | 0 | 0 | 71.5 | 71 |
| 12 | 13:40:12 | 20.3 | 22.7 | 23.2 | 23.38 | 0.18 | 23.38 | 22.3 | 22.31 | 21.7 | 22.1 | 0 | 0 | 71.4 | 72.5 |
| 13 | 13:40:13 | 20 | 22.4 | 23.4 | 23.48 | 0.08 | 23.48 | 22.4 | 22.4 | 21.9 | 22.1 | 0 | 0 | 72 | 71.3 |
| 14 | 13:40:14 | 20 | 22.6 | 23.7 | 23.57 | -0.13 | 23.57 | 22.4 | 22.49 | 22 | 22.1 | 0 | 0 | 72.3 | 71.3 |
| 15 | 13:40:15 | 20 | 22.7 | 23.7 | 23.66 | -0.04 | 23.66 | 22.7 | 22.58 | 21.8 | 22.1 | 0 | 0 | 71.3 | 71.3 |
| 16 | 13:40:16 | 20 | 22.9 | 24.1 | 23.76 | -0.34 | 23.76 | 22.7 | 22.69 | 21.9 | 22.1 | 0 | 0 | 71.5 | 71.3 |
| 17 | 13:40:17 | 19.9 | 23 | 23.9 | 23.85 | -0.05 | 23.85 | 22.7 | 22.79 | 21.7 | 22.1 | 0 | 0 | 72.3 | 71 |
| 18 | 13:40:18 | 19.7 | 23 | 24 | 23.94 | -0.06 | 23.94 | 22.8 | 22.89 | 21.8 | 22.1 | 0 | 0 | 71.1 | 70.2 |
| 19 | 13:40:19 | 19.7 | 23 | 24 | 24.04 | 0.04 | 24.04 | 23 | 22.99 | 21.9 | 22.1 | 0 | 0 | 72.5 | 70.2 |
| 20 | 13:40:20 | 20.1 | 23.1 | 24.3 | 24.13 | -0.17 | 24.13 | 23.1 | 23.09 | 21.8 | 22.1 | 0 | 0 | 71.8 | 71.7 |
| 21 | 13:40:21 | 20 | 23.1 | 24.4 | 24.22 | -0.18 | 24.22 | 23.2 | 23.19 | 21.9 | 22.1 | 0 | 0 | 71.7 | 71.3 |
| 22 | 13:40:22 | 20 | 23.1 | 24.7 | 24.32 | -0.38 | 24.32 | 23.5 | 23.29 | 21.6 | 22.1 | 0 | 0 | 72 | 71.3 |
| 23 | 13:40:23 | 20.1 | 23.3 | 24.6 | 24.41 | -0.19 | 24.41 | 23.2 | 23.39 | 21.9 | 22.1 | 0 | 0 | 71.5 | 71.7 |
| 24 | 13:40:24 | 19.9 | 23.3 | 24.5 | 24.51 | 0.01 | 24.51 | 23.4 | 23.48 | 21.8 | 22.1 | 0 | 0 | 72.3 | 71 |
| 25 | 13:40:25 | 19.9 | 23.4 | 24.7 | 24.61 | -0.09 | 24.61 | 23.7 | 23.58 | 21.8 | 22.1 | 0 | 0 | 71.4 | 71 |
| 26 | 13:40:26 | 20.2 | 23.2 | 25 | 24.7 | -0.3 | 24.7 | 23.6 | 23.67 | 21.8 | 22.1 | 0 | 0 | 71.9 | 72.1 |
| 27 | 13:40:27 | 20 | 23.4 | 25 | 24.8 | -0.2 | 24.8 | 23.8 | 23.77 | 21.7 | 22.1 | 0 | 0 | 71.3 | 71.3 |
| 28 | 13:40:28 | 20 | 23.3 | 24.9 | 24.89 | -0.01 | 24.89 | 24 | 23.86 | 22.1 | 22.1 | 0 | 0 | 72.2 | 71.3 |
| 29 | 13:40:29 | 20.2 | 23.5 | 24.9 | 24.99 | 0.09 | 24.99 | 23.9 | 23.96 | 21.9 | 22.1 | 0 | 0 | 71.1 | 72.1 |
| 30 | 13:40:30 | 20 | 23.3 | 25.2 | 25.08 | -0.12 | 25.08 | 24.2 | 24.05 | 21.8 | 22.1 | 0 | 0 | 72.3 | 71.3 |
| 31 | 13:40:31 | 19.8 | 23.4 | 25.3 | 25.18 | -0.12 | 25.18 | 24.2 | 24.14 | 21.7 | 22.1 | 0 | 0 | 72.1 | 70.6 |
| 32 | 13:40:32 | 20.1 | 23.6 | 25.4 | 25.27 | -0.13 | 25.27 | 24.3 | 24.24 | 21.8 | 22.1 | 0 | 0 | 71.8 | 71.7 |
| 33 | 13:40:33 | 20 | 23.5 | 25.6 | 25.37 | -0.23 | 25.37 | 24.2 | 24.33 | 21.9 | 22.1 | 0 | 0 | 72.1 | 71.3 |
| 34 | 13:40:34 | 19.7 | 23.6 | 25.6 | 25.46 | -0.14 | 25.46 | 24.7 | 24.43 | 21.9 | 22.1 | 0 | 0 | 72.2 | 70.2 |
| 35 | 13:40:35 | 19.9 | 23.6 | 25.6 | 25.56 | -0.04 | 25.56 | 24.6 | 24.52 | 21.9 | 22.1 | 0 | 0 | 71.4 | 71 |
| 36 | 13:40:36 | 19.9 | 23.7 | 25.8 | 25.65 | -0.15 | 25.65 | 25 | 24.62 | 21.8 | 22.1 | 0 | 0 | 71.6 | 71 |
| 37 | 13:40:37 | 19.9 | 23.7 | 25.9 | 25.74 | -0.16 | 25.74 | 24.7 | 24.71 | 21.8 | 22.1 | 0 | 0 | 71.9 | 71 |
| 38 | 13:40:38 | 20.1 | 23.7 | 25.8 | 25.84 | 0.04 | 25.84 | 25 | 24.81 | 21.7 | 22.1 | 0 | 0 | 71.5 | 71.7 |
| 39 | 13:40:39 | 20.1 | 23.8 | 25.9 | 25.93 | 0.03 | 25.93 | 25 | 24.9 | 21.9 | 22.1 | 0 | 0 | 70.4 | 71.7 |
| 40 | 13:40:40 | 20 | 23.8 | 26.3 | 26.03 | -0.27 | 26.03 | 25.1 | 25 | 21.8 | 22.1 | 0 | 0 | 70.8 | 71.3 |
| 41 | 13:40:41 | 20.3 | 23.9 | 26.3 | 26.13 | -0.17 | 26.13 | 25 | 25.09 | 21.9 | 22.1 | 0 | 0 | 72.3 | 72.5 |
| 42 | 13:40:42 | 19.9 | 23.9 | 26.3 | 26.22 | -0.08 | 26.22 | 25.2 | 25.19 | 21.8 | 22.1 | 0 | 0 | 71.8 | 71 |
| 43 | 13:40:43 | 20 | 23.9 | 26.4 | 26.32 | -0.08 | 26.32 | 25.3 | 25.28 | 21.8 | 22.1 | 0 | 0 | 72 | 71.3 |
| 44 | 13:40:44 | 20.1 | 24.1 | 26.2 | 26.41 | 0.21 | 26.41 | 25.4 | 25.38 | 21.7 | 22.1 | 0 | 0 | 70.7 | 71.7 |
| 45 | 13:40:45 | 20.2 | 23.9 | 26.4 | 26.51 | 0.11 | 26.51 | 25.6 | 25.47 | 21.8 | 22.1 | 0 | 0 | 71.4 | 72.1 |
| 46 | 13:40:46 | 20.1 | 24.1 | 26.6 | 26.6 | 0 | 26.6 | 25.4 | 25.57 | 21.8 | 22.1 | 0 | 0 | 71.8 | 71.7 |
| 47 | 13:40:47 | 20.1 | 24 | 26.6 | 26.7 | 0.1 | 26.7 | 25.8 | 25.66 | 21.9 | 22.1 | 0 | 0 | 71.9 | 71.7 |
| 48 | 13:40:48 | 19.9 | 24.2 | 26.9 | 26.8 | -0.1 | 26.8 | 25.8 | 25.76 | 22 | 22.1 | 0 | 0 | 71.9 | 71 |
| 49 | 13:40:49 | 19.9 | 24.2 | 26.9 | 26.89 | -0.01 | 26.89 | 25.9 | 25.85 | 22.1 | 22.1 | 0 | 0 | 71.8 | 71 |
| 50 | 13:40:50 | 20 | 24.2 | 27.1 | 26.98 | -0.12 | 26.98 | 26 | 25.95 | 22.1 | 22.1 | 0 | 0 | 71.5 | 71.3 |
| 51 | 13:40:51 | 20.1 | 24.5 | 27.2 | 27.08 | -0.12 | 27.08 | 26.2 | 26.04 | 21.7 | 22.1 | 0 | 0 | 71.8 | 71.7 |
| 52 | 13:40:52 | 20.1 | 24.4 | 27.3 | 27.17 | -0.13 | 27.17 | 26.1 | 26.14 | 21.7 | 22.1 | 0 | 0 | 71.6 | 71.7 |
| 53 | 13:40:53 | 19.8 | 24.3 | 27.5 | 27.27 | -0.23 | 27.27 | 26.5 | 26.23 | 21.9 | 22.1 | 0 | 0 | 71.2 | 70.6 |
| 54 | 13:40:54 | 20.1 | 24.5 | 27.5 | 27.36 | -0.14 | 27.36 | 26.4 | 26.33 | 21.9 | 22.1 | 0 | 0 | 72.2 | 71.7 |
| 55 | 13:40:55 | 20 | 24.4 | 27.5 | 27.46 | -0.04 | 27.46 | 26.6 | 26.43 | 22 | 22.1 | 0 | 0 | 71.1 | 71.3 |
| 56 | 13:40:56 | 19.9 | 24.5 | 27.6 | 27.55 | -0.05 | 27.55 | 26.8 | 26.52 | 21.6 | 22.1 | 0 | 0 | 71.6 | 71 |

… (3,723 more rows and more columns in the original file)

**Sheet: Case 1**

| Case 1: RC-2204, BOL module, 35 °C ambient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Temperatures, valve and fan are at the start of each second. Powers, heats, current and flow are 1-second averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Duty state | Request, kW | Power limit, kW | Delivered, kW | Stack current, A | Heat to coolant, kW | Pump flow, L/min | Stack outlet, °C | Stack outlet, 5 s filter, °C | Stack inlet, °C | Core outlet, °C | Air on core, °C | Flow through core, % | Fan, % |
| 0 | 06:12:00 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 35 | 35 | 35 | 35 | 40 | 0 | 0 |
| 1 | 06:12:01 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 35.0538 | 35.0046 | 35 | 35 | 40 | 0 | 0 |
| 2 | 06:12:02 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 35.1055 | 35.0181 | 35 | 35 | 40 | 0 | 0 |
| 3 | 06:12:03 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.1551 | 35.0383 | 35 | 35 | 40 | 0 | 0 |
| 4 | 06:12:04 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.2062 | 35.0641 | 35 | 35 | 40 | 0 | 0 |
| 5 | 06:12:05 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.2552 | 35.0943 | 35 | 35 | 40 | 0 | 0 |
| 6 | 06:12:06 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.3024 | 35.1278 | 35 | 35 | 40 | 0 | 0 |
| 7 | 06:12:07 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.3478 | 35.1636 | 35 | 35 | 40 | 0 | 0 |
| 8 | 06:12:08 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.3915 | 35.2011 | 35.01 | 35 | 40 | 0 | 0 |
| 9 | 06:12:09 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.4336 | 35.2395 | 35.01 | 35 | 40 | 0 | 0 |
| 10 | 06:12:10 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.4744 | 35.2785 | 35.02 | 35 | 40 | 0 | 0 |
| 11 | 06:12:11 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.5142 | 35.3178 | 35.04 | 35 | 40 | 0 | 0 |
| 12 | 06:12:12 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.553 | 35.357 | 35.06 | 35 | 40 | 0 | 0 |
| 13 | 06:12:13 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.5912 | 35.3961 | 35.08 | 35 | 40 | 0 | 0 |
| 14 | 06:12:14 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.6289 | 35.435 | 35.11 | 35 | 40 | 0 | 0 |
| 15 | 06:12:15 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.6664 | 35.4737 | 35.14 | 35 | 40 | 0 | 0 |
| 16 | 06:12:16 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.7038 | 35.5122 | 35.18 | 35 | 40 | 0 | 0 |
| 17 | 06:12:17 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.7413 | 35.5504 | 35.22 | 35 | 40 | 0 | 0 |
| 18 | 06:12:18 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.7788 | 35.5885 | 35.26 | 35 | 40 | 0 | 0 |
| 19 | 06:12:19 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.8165 | 35.6266 | 35.3 | 35 | 40 | 0 | 0 |
| 20 | 06:12:20 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.8543 | 35.6645 | 35.34 | 35 | 40 | 0 | 0 |
| 21 | 06:12:21 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.8922 | 35.7025 | 35.39 | 35 | 40 | 0 | 0 |
| 22 | 06:12:22 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 35.9303 | 35.7404 | 35.43 | 35 | 40 | 0 | 0 |
| 23 | 06:12:23 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 35.9719 | 35.7787 | 35.47 | 35 | 40 | 0 | 0 |
| 24 | 06:12:24 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.0134 | 35.8176 | 35.51 | 35 | 40 | 0 | 0 |
| 25 | 06:12:25 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.0549 | 35.857 | 35.55 | 35 | 40 | 0 | 0 |
| 26 | 06:12:26 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.0963 | 35.8967 | 35.59 | 35 | 40 | 0 | 0 |
| 27 | 06:12:27 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.1376 | 35.9367 | 35.63 | 35 | 40 | 0 | 0 |
| 28 | 06:12:28 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.1788 | 35.977 | 35.66 | 35 | 40 | 0 | 0 |
| 29 | 06:12:29 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.2199 | 36.0174 | 35.7 | 35 | 40 | 0 | 0 |
| 30 | 06:12:30 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.2609 | 36.058 | 35.74 | 35 | 40 | 0 | 0 |
| 31 | 06:12:31 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.3018 | 36.0986 | 35.78 | 35 | 40 | 0 | 0 |
| 32 | 06:12:32 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.3426 | 36.1392 | 35.82 | 35 | 40 | 0 | 0 |
| 33 | 06:12:33 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.3833 | 36.1799 | 35.86 | 35 | 40 | 0 | 0 |
| 34 | 06:12:34 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.424 | 36.2206 | 35.9 | 35 | 40 | 0 | 0 |
| 35 | 06:12:35 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.4646 | 36.2613 | 35.94 | 35 | 40 | 0 | 0 |
| 36 | 06:12:36 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.5052 | 36.3019 | 35.98 | 35 | 40 | 0 | 0 |
| 37 | 06:12:37 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.5457 | 36.3426 | 36.02 | 35 | 40 | 0 | 0 |
| 38 | 06:12:38 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.5863 | 36.3832 | 36.06 | 35 | 40 | 0 | 0 |
| 39 | 06:12:39 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.6268 | 36.4238 | 36.1 | 35 | 40 | 0 | 0 |
| 40 | 06:12:40 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.6674 | 36.4644 | 36.14 | 35 | 40 | 0 | 0 |
| 41 | 06:12:41 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.708 | 36.505 | 36.18 | 35 | 40 | 0 | 0 |
| 42 | 06:12:42 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.7486 | 36.5456 | 36.22 | 35 | 40 | 0 | 0 |
| 43 | 06:12:43 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.7891 | 36.5862 | 36.26 | 35 | 40 | 0 | 0 |
| 44 | 06:12:44 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.8297 | 36.6268 | 36.3 | 35 | 40 | 0 | 0 |
| 45 | 06:12:45 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.8704 | 36.6674 | 36.34 | 35 | 40 | 0 | 0 |
| 46 | 06:12:46 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.911 | 36.708 | 36.38 | 35 | 40 | 0 | 0 |
| 47 | 06:12:47 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.9516 | 36.7486 | 36.42 | 35 | 40 | 0 | 0 |
| 48 | 06:12:48 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.9922 | 36.7892 | 36.46 | 35 | 40 | 0 | 0 |
| 49 | 06:12:49 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.0328 | 36.8298 | 36.5 | 35 | 40 | 0 | 0 |
| 50 | 06:12:50 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.0735 | 36.8704 | 36.55 | 35 | 40 | 0 | 0 |
| 51 | 06:12:51 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.1141 | 36.911 | 36.59 | 35 | 40 | 0 | 0 |
| 52 | 06:12:52 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.1547 | 36.9516 | 36.63 | 35 | 40 | 0 | 0 |
| 53 | 06:12:53 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.1953 | 36.9922 | 36.67 | 35 | 40 | 0 | 0 |
| 54 | 06:12:54 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.2359 | 37.0329 | 36.71 | 35 | 40 | 0 | 0 |
| 55 | 06:12:55 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.2766 | 37.0735 | 36.75 | 35 | 40 | 0 | 0 |
| 56 | 06:12:56 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.3172 | 37.1141 | 36.79 | 35 | 40 | 0 | 0 |

… (7,143 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Case 2**

| Case 2: RC-2204, BOL module, 43 °C ambient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Temperatures, valve and fan are at the start of each second. Powers, heats, current and flow are 1-second averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Duty state | Request, kW | Power limit, kW | Delivered, kW | Stack current, A | Heat to coolant, kW | Pump flow, L/min | Stack outlet, °C | Stack outlet, 5 s filter, °C | Stack inlet, °C | Core outlet, °C | Air on core, °C | Flow through core, % | Fan, % |
| 0 | 06:12:00 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 43 | 43 | 43 | 43 | 48 | 0 | 0 |
| 1 | 06:12:01 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 43.0538 | 43.0046 | 43 | 43 | 48 | 0 | 0 |
| 2 | 06:12:02 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 43.1055 | 43.0181 | 43 | 43 | 48 | 0 | 0 |
| 3 | 06:12:03 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.1551 | 43.0383 | 43 | 43 | 48 | 0 | 0 |
| 4 | 06:12:04 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.2062 | 43.0641 | 43 | 43 | 48 | 0 | 0 |
| 5 | 06:12:05 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.2552 | 43.0943 | 43 | 43 | 48 | 0 | 0 |
| 6 | 06:12:06 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.3024 | 43.1278 | 43 | 43 | 48 | 0 | 0 |
| 7 | 06:12:07 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.3478 | 43.1636 | 43 | 43 | 48 | 0 | 0 |
| 8 | 06:12:08 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.3915 | 43.2011 | 43.01 | 43 | 48 | 0 | 0 |
| 9 | 06:12:09 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.4336 | 43.2395 | 43.01 | 43 | 48 | 0 | 0 |
| 10 | 06:12:10 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.4744 | 43.2785 | 43.02 | 43 | 48 | 0 | 0 |
| 11 | 06:12:11 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.5142 | 43.3178 | 43.04 | 43 | 48 | 0 | 0 |
| 12 | 06:12:12 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.553 | 43.357 | 43.06 | 43 | 48 | 0 | 0 |
| 13 | 06:12:13 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.5912 | 43.3961 | 43.08 | 43 | 48 | 0 | 0 |
| 14 | 06:12:14 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.6289 | 43.435 | 43.11 | 43 | 48 | 0 | 0 |
| 15 | 06:12:15 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.6664 | 43.4737 | 43.14 | 43 | 48 | 0 | 0 |
| 16 | 06:12:16 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.7038 | 43.5122 | 43.18 | 43 | 48 | 0 | 0 |
| 17 | 06:12:17 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.7413 | 43.5504 | 43.22 | 43 | 48 | 0 | 0 |
| 18 | 06:12:18 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.7788 | 43.5885 | 43.26 | 43 | 48 | 0 | 0 |
| 19 | 06:12:19 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.8165 | 43.6266 | 43.3 | 43 | 48 | 0 | 0 |
| 20 | 06:12:20 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.8543 | 43.6645 | 43.34 | 43 | 48 | 0 | 0 |
| 21 | 06:12:21 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.8922 | 43.7025 | 43.39 | 43 | 48 | 0 | 0 |
| 22 | 06:12:22 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 43.9303 | 43.7404 | 43.43 | 43 | 48 | 0 | 0 |
| 23 | 06:12:23 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 43.9719 | 43.7787 | 43.47 | 43 | 48 | 0 | 0 |
| 24 | 06:12:24 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.0134 | 43.8176 | 43.51 | 43 | 48 | 0 | 0 |
| 25 | 06:12:25 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.0549 | 43.857 | 43.55 | 43 | 48 | 0 | 0 |
| 26 | 06:12:26 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.0963 | 43.8967 | 43.59 | 43 | 48 | 0 | 0 |
| 27 | 06:12:27 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.1376 | 43.9367 | 43.63 | 43 | 48 | 0 | 0 |
| 28 | 06:12:28 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.1788 | 43.977 | 43.66 | 43 | 48 | 0 | 0 |
| 29 | 06:12:29 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.2199 | 44.0174 | 43.7 | 43 | 48 | 0 | 0 |
| 30 | 06:12:30 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.2609 | 44.058 | 43.74 | 43 | 48 | 0 | 0 |
| 31 | 06:12:31 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.3018 | 44.0986 | 43.78 | 43 | 48 | 0 | 0 |
| 32 | 06:12:32 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.3426 | 44.1392 | 43.82 | 43 | 48 | 0 | 0 |
| 33 | 06:12:33 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.3833 | 44.1799 | 43.86 | 43 | 48 | 0 | 0 |
| 34 | 06:12:34 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.424 | 44.2206 | 43.9 | 43 | 48 | 0 | 0 |
| 35 | 06:12:35 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.4646 | 44.2613 | 43.94 | 43 | 48 | 0 | 0 |
| 36 | 06:12:36 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.5052 | 44.3019 | 43.98 | 43 | 48 | 0 | 0 |
| 37 | 06:12:37 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.5457 | 44.3426 | 44.02 | 43 | 48 | 0 | 0 |
| 38 | 06:12:38 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.5863 | 44.3832 | 44.06 | 43 | 48 | 0 | 0 |
| 39 | 06:12:39 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.6268 | 44.4238 | 44.1 | 43 | 48 | 0 | 0 |
| 40 | 06:12:40 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.6674 | 44.4644 | 44.14 | 43 | 48 | 0 | 0 |
| 41 | 06:12:41 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.708 | 44.505 | 44.18 | 43 | 48 | 0 | 0 |
| 42 | 06:12:42 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.7486 | 44.5456 | 44.22 | 43 | 48 | 0 | 0 |
| 43 | 06:12:43 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.7891 | 44.5862 | 44.26 | 43 | 48 | 0 | 0 |
| 44 | 06:12:44 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.8297 | 44.6268 | 44.3 | 43 | 48 | 0 | 0 |
| 45 | 06:12:45 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.8704 | 44.6674 | 44.34 | 43 | 48 | 0 | 0 |
| 46 | 06:12:46 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.911 | 44.708 | 44.38 | 43 | 48 | 0 | 0 |
| 47 | 06:12:47 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.9516 | 44.7486 | 44.42 | 43 | 48 | 0 | 0 |
| 48 | 06:12:48 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.9922 | 44.7892 | 44.46 | 43 | 48 | 0 | 0 |
| 49 | 06:12:49 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.0328 | 44.8298 | 44.5 | 43 | 48 | 0 | 0 |
| 50 | 06:12:50 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.0735 | 44.8704 | 44.55 | 43 | 48 | 0 | 0 |
| 51 | 06:12:51 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.1141 | 44.911 | 44.59 | 43 | 48 | 0 | 0 |
| 52 | 06:12:52 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.1547 | 44.9516 | 44.63 | 43 | 48 | 0 | 0 |
| 53 | 06:12:53 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.1953 | 44.9922 | 44.67 | 43 | 48 | 0 | 0 |
| 54 | 06:12:54 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.2359 | 45.0329 | 44.71 | 43 | 48 | 0 | 0 |
| 55 | 06:12:55 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.2766 | 45.0735 | 44.75 | 43 | 48 | 0 | 0 |
| 56 | 06:12:56 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.3172 | 45.1141 | 44.79 | 43 | 48 | 0 | 0 |

… (7,143 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Case 3**

| Case 3: RC-2204, EOL module, 35 °C ambient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Temperatures, valve and fan are at the start of each second. Powers, heats, current and flow are 1-second averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Duty state | Request, kW | Power limit, kW | Delivered, kW | Stack current, A | Heat to coolant, kW | Pump flow, L/min | Stack outlet, °C | Stack outlet, 5 s filter, °C | Stack inlet, °C | Core outlet, °C | Air on core, °C | Flow through core, % | Fan, % |
| 0 | 06:12:00 | LOAD WAIT | 8 | 80 | 8 | 29.2 | 5.29 | 60 | 35 | 35 | 35 | 35 | 40 | 0 | 0 |
| 1 | 06:12:01 | LOAD WAIT | 8 | 80 | 8 | 29.2 | 5.29 | 60 | 35.056 | 35.0048 | 35 | 35 | 40 | 0 | 0 |
| 2 | 06:12:02 | LOAD WAIT | 8 | 80 | 8 | 29.2 | 5.29 | 60 | 35.1099 | 35.0188 | 35 | 35 | 40 | 0 | 0 |
| 3 | 06:12:03 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.1617 | 35.0399 | 35 | 35 | 40 | 0 | 0 |
| 4 | 06:12:04 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.2149 | 35.0668 | 35 | 35 | 40 | 0 | 0 |
| 5 | 06:12:05 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.2661 | 35.0983 | 35 | 35 | 40 | 0 | 0 |
| 6 | 06:12:06 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.3153 | 35.1332 | 35 | 35 | 40 | 0 | 0 |
| 7 | 06:12:07 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.3626 | 35.1706 | 35 | 35 | 40 | 0 | 0 |
| 8 | 06:12:08 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.4082 | 35.2096 | 35.01 | 35 | 40 | 0 | 0 |
| 9 | 06:12:09 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.4521 | 35.2497 | 35.01 | 35 | 40 | 0 | 0 |
| 10 | 06:12:10 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.4947 | 35.2904 | 35.02 | 35 | 40 | 0 | 0 |
| 11 | 06:12:11 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.5361 | 35.3313 | 35.04 | 35 | 40 | 0 | 0 |
| 12 | 06:12:12 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.5766 | 35.3722 | 35.06 | 35 | 40 | 0 | 0 |
| 13 | 06:12:13 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.6164 | 35.413 | 35.08 | 35 | 40 | 0 | 0 |
| 14 | 06:12:14 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.6558 | 35.4536 | 35.12 | 35 | 40 | 0 | 0 |
| 15 | 06:12:15 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.6949 | 35.4939 | 35.15 | 35 | 40 | 0 | 0 |
| 16 | 06:12:16 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.734 | 35.534 | 35.19 | 35 | 40 | 0 | 0 |
| 17 | 06:12:17 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.773 | 35.5739 | 35.23 | 35 | 40 | 0 | 0 |
| 18 | 06:12:18 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.8121 | 35.6137 | 35.27 | 35 | 40 | 0 | 0 |
| 19 | 06:12:19 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.8514 | 35.6533 | 35.31 | 35 | 40 | 0 | 0 |
| 20 | 06:12:20 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.8908 | 35.6929 | 35.36 | 35 | 40 | 0 | 0 |
| 21 | 06:12:21 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 35.9304 | 35.7325 | 35.4 | 35 | 40 | 0 | 0 |
| 22 | 06:12:22 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 35.9701 | 35.7721 | 35.44 | 35 | 40 | 0 | 0 |
| 23 | 06:12:23 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.0135 | 35.812 | 35.49 | 35 | 40 | 0 | 0 |
| 24 | 06:12:24 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.0569 | 35.8526 | 35.53 | 35 | 40 | 0 | 0 |
| 25 | 06:12:25 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.1002 | 35.8937 | 35.57 | 35 | 40 | 0 | 0 |
| 26 | 06:12:26 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.1434 | 35.9351 | 35.61 | 35 | 40 | 0 | 0 |
| 27 | 06:12:27 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.1865 | 35.9769 | 35.65 | 35 | 40 | 0 | 0 |
| 28 | 06:12:28 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.2295 | 36.0189 | 35.69 | 35 | 40 | 0 | 0 |
| 29 | 06:12:29 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.2724 | 36.0611 | 35.73 | 35 | 40 | 0 | 0 |
| 30 | 06:12:30 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.3152 | 36.1034 | 35.77 | 35 | 40 | 0 | 0 |
| 31 | 06:12:31 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.3579 | 36.1458 | 35.81 | 35 | 40 | 0 | 0 |
| 32 | 06:12:32 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.4005 | 36.1883 | 35.85 | 35 | 40 | 0 | 0 |
| 33 | 06:12:33 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.443 | 36.2307 | 35.89 | 35 | 40 | 0 | 0 |
| 34 | 06:12:34 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.4854 | 36.2732 | 35.93 | 35 | 40 | 0 | 0 |
| 35 | 06:12:35 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.5278 | 36.3156 | 35.98 | 35 | 40 | 0 | 0 |
| 36 | 06:12:36 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.5702 | 36.358 | 36.02 | 35 | 40 | 0 | 0 |
| 37 | 06:12:37 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.6125 | 36.4005 | 36.06 | 35 | 40 | 0 | 0 |
| 38 | 06:12:38 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.6548 | 36.4429 | 36.1 | 35 | 40 | 0 | 0 |
| 39 | 06:12:39 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.6972 | 36.4853 | 36.14 | 35 | 40 | 0 | 0 |
| 40 | 06:12:40 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.7395 | 36.5276 | 36.19 | 35 | 40 | 0 | 0 |
| 41 | 06:12:41 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.7818 | 36.57 | 36.23 | 35 | 40 | 0 | 0 |
| 42 | 06:12:42 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.8242 | 36.6124 | 36.27 | 35 | 40 | 0 | 0 |
| 43 | 06:12:43 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.8666 | 36.6547 | 36.31 | 35 | 40 | 0 | 0 |
| 44 | 06:12:44 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.9089 | 36.6971 | 36.36 | 35 | 40 | 0 | 0 |
| 45 | 06:12:45 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.9513 | 36.7395 | 36.4 | 35 | 40 | 0 | 0 |
| 46 | 06:12:46 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 36.9937 | 36.7818 | 36.44 | 35 | 40 | 0 | 0 |
| 47 | 06:12:47 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.0361 | 36.8242 | 36.49 | 35 | 40 | 0 | 0 |
| 48 | 06:12:48 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.0785 | 36.8666 | 36.53 | 35 | 40 | 0 | 0 |
| 49 | 06:12:49 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.1209 | 36.909 | 36.57 | 35 | 40 | 0 | 0 |
| 50 | 06:12:50 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.1633 | 36.9513 | 36.61 | 35 | 40 | 0 | 0 |
| 51 | 06:12:51 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.2057 | 36.9937 | 36.65 | 35 | 40 | 0 | 0 |
| 52 | 06:12:52 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.2481 | 37.0361 | 36.7 | 35 | 40 | 0 | 0 |
| 53 | 06:12:53 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.2905 | 37.0785 | 36.74 | 35 | 40 | 0 | 0 |
| 54 | 06:12:54 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.3329 | 37.1209 | 36.78 | 35 | 40 | 0 | 0 |
| 55 | 06:12:55 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.3753 | 37.1633 | 36.82 | 35 | 40 | 0 | 0 |
| 56 | 06:12:56 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 37.4177 | 37.2057 | 36.87 | 35 | 40 | 0 | 0 |

… (7,143 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Case 4**

| Case 4: RC-2204, EOL module, 43 °C ambient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Temperatures, valve and fan are at the start of each second. Powers, heats, current and flow are 1-second averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Duty state | Request, kW | Power limit, kW | Delivered, kW | Stack current, A | Heat to coolant, kW | Pump flow, L/min | Stack outlet, °C | Stack outlet, 5 s filter, °C | Stack inlet, °C | Core outlet, °C | Air on core, °C | Flow through core, % | Fan, % |
| 0 | 06:12:00 | LOAD WAIT | 8 | 80 | 8 | 29.2 | 5.29 | 60 | 43 | 43 | 43 | 43 | 48 | 0 | 0 |
| 1 | 06:12:01 | LOAD WAIT | 8 | 80 | 8 | 29.2 | 5.29 | 60 | 43.056 | 43.0048 | 43 | 43 | 48 | 0 | 0 |
| 2 | 06:12:02 | LOAD WAIT | 8 | 80 | 8 | 29.2 | 5.29 | 60 | 43.1099 | 43.0188 | 43 | 43 | 48 | 0 | 0 |
| 3 | 06:12:03 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.1617 | 43.0399 | 43 | 43 | 48 | 0 | 0 |
| 4 | 06:12:04 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.2149 | 43.0668 | 43 | 43 | 48 | 0 | 0 |
| 5 | 06:12:05 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.2661 | 43.0983 | 43 | 43 | 48 | 0 | 0 |
| 6 | 06:12:06 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.3153 | 43.1332 | 43 | 43 | 48 | 0 | 0 |
| 7 | 06:12:07 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.3626 | 43.1706 | 43 | 43 | 48 | 0 | 0 |
| 8 | 06:12:08 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.4082 | 43.2096 | 43.01 | 43 | 48 | 0 | 0 |
| 9 | 06:12:09 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.4521 | 43.2497 | 43.01 | 43 | 48 | 0 | 0 |
| 10 | 06:12:10 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.4947 | 43.2904 | 43.02 | 43 | 48 | 0 | 0 |
| 11 | 06:12:11 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.5361 | 43.3313 | 43.04 | 43 | 48 | 0 | 0 |
| 12 | 06:12:12 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.5766 | 43.3722 | 43.06 | 43 | 48 | 0 | 0 |
| 13 | 06:12:13 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.6164 | 43.413 | 43.08 | 43 | 48 | 0 | 0 |
| 14 | 06:12:14 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.6558 | 43.4536 | 43.12 | 43 | 48 | 0 | 0 |
| 15 | 06:12:15 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.6949 | 43.4939 | 43.15 | 43 | 48 | 0 | 0 |
| 16 | 06:12:16 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.734 | 43.534 | 43.19 | 43 | 48 | 0 | 0 |
| 17 | 06:12:17 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.773 | 43.5739 | 43.23 | 43 | 48 | 0 | 0 |
| 18 | 06:12:18 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.8121 | 43.6137 | 43.27 | 43 | 48 | 0 | 0 |
| 19 | 06:12:19 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.8514 | 43.6533 | 43.31 | 43 | 48 | 0 | 0 |
| 20 | 06:12:20 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.8908 | 43.6929 | 43.36 | 43 | 48 | 0 | 0 |
| 21 | 06:12:21 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.9 | 5.62 | 60 | 43.9304 | 43.7325 | 43.4 | 43 | 48 | 0 | 0 |
| 22 | 06:12:22 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 43.9701 | 43.7721 | 43.44 | 43 | 48 | 0 | 0 |
| 23 | 06:12:23 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.0135 | 43.812 | 43.49 | 43 | 48 | 0 | 0 |
| 24 | 06:12:24 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.0569 | 43.8526 | 43.53 | 43 | 48 | 0 | 0 |
| 25 | 06:12:25 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.1002 | 43.8937 | 43.57 | 43 | 48 | 0 | 0 |
| 26 | 06:12:26 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.1434 | 43.9351 | 43.61 | 43 | 48 | 0 | 0 |
| 27 | 06:12:27 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.1865 | 43.9769 | 43.65 | 43 | 48 | 0 | 0 |
| 28 | 06:12:28 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.2295 | 44.0189 | 43.69 | 43 | 48 | 0 | 0 |
| 29 | 06:12:29 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.2724 | 44.0611 | 43.73 | 43 | 48 | 0 | 0 |
| 30 | 06:12:30 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.3152 | 44.1034 | 43.77 | 43 | 48 | 0 | 0 |
| 31 | 06:12:31 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.3579 | 44.1458 | 43.81 | 43 | 48 | 0 | 0 |
| 32 | 06:12:32 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.4005 | 44.1883 | 43.85 | 43 | 48 | 0 | 0 |
| 33 | 06:12:33 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.443 | 44.2307 | 43.89 | 43 | 48 | 0 | 0 |
| 34 | 06:12:34 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.4854 | 44.2732 | 43.93 | 43 | 48 | 0 | 0 |
| 35 | 06:12:35 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.5278 | 44.3156 | 43.98 | 43 | 48 | 0 | 0 |
| 36 | 06:12:36 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.5702 | 44.358 | 44.02 | 43 | 48 | 0 | 0 |
| 37 | 06:12:37 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.6125 | 44.4005 | 44.06 | 43 | 48 | 0 | 0 |
| 38 | 06:12:38 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.6548 | 44.4429 | 44.1 | 43 | 48 | 0 | 0 |
| 39 | 06:12:39 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.6972 | 44.4853 | 44.14 | 43 | 48 | 0 | 0 |
| 40 | 06:12:40 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.7395 | 44.5276 | 44.19 | 43 | 48 | 0 | 0 |
| 41 | 06:12:41 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.7818 | 44.57 | 44.23 | 43 | 48 | 0 | 0 |
| 42 | 06:12:42 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.8242 | 44.6124 | 44.27 | 43 | 48 | 0 | 0 |
| 43 | 06:12:43 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.8666 | 44.6547 | 44.31 | 43 | 48 | 0 | 0 |
| 44 | 06:12:44 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.9089 | 44.6971 | 44.36 | 43 | 48 | 0 | 0 |
| 45 | 06:12:45 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.9513 | 44.7395 | 44.4 | 43 | 48 | 0 | 0 |
| 46 | 06:12:46 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 44.9937 | 44.7818 | 44.44 | 43 | 48 | 0 | 0 |
| 47 | 06:12:47 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.0361 | 44.8242 | 44.49 | 43 | 48 | 0 | 0 |
| 48 | 06:12:48 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.0785 | 44.8666 | 44.53 | 43 | 48 | 0 | 0 |
| 49 | 06:12:49 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.1209 | 44.909 | 44.57 | 43 | 48 | 0 | 0 |
| 50 | 06:12:50 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.1633 | 44.9513 | 44.61 | 43 | 48 | 0 | 0 |
| 51 | 06:12:51 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.2057 | 44.9937 | 44.65 | 43 | 48 | 0 | 0 |
| 52 | 06:12:52 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.2481 | 45.0361 | 44.7 | 43 | 48 | 0 | 0 |
| 53 | 06:12:53 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.2905 | 45.0785 | 44.74 | 43 | 48 | 0 | 0 |
| 54 | 06:12:54 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.3329 | 45.1209 | 44.78 | 43 | 48 | 0 | 0 |
| 55 | 06:12:55 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.3753 | 45.1633 | 44.82 | 43 | 48 | 0 | 0 |
| 56 | 06:12:56 | LOAD WAIT | 9 | 80 | 9 | 32.7 | 5.95 | 60 | 45.4177 | 45.2057 | 44.87 | 43 | 48 | 0 | 0 |

… (7,143 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Case 5**

| Case 5: RC-2206, BOL module, 35 °C ambient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Temperatures, valve and fan are at the start of each second. Powers, heats, current and flow are 1-second averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Duty state | Request, kW | Power limit, kW | Delivered, kW | Stack current, A | Heat to coolant, kW | Pump flow, L/min | Stack outlet, °C | Stack outlet, 5 s filter, °C | Stack inlet, °C | Core outlet, °C | Air on core, °C | Flow through core, % | Fan, % |
| 0 | 06:12:00 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 35 | 35 | 35 | 35 | 40 | 0 | 0 |
| 1 | 06:12:01 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 35.0538 | 35.0046 | 35 | 35 | 40 | 0 | 0 |
| 2 | 06:12:02 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 35.1055 | 35.0181 | 35 | 35 | 40 | 0 | 0 |
| 3 | 06:12:03 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.1551 | 35.0383 | 35 | 35 | 40 | 0 | 0 |
| 4 | 06:12:04 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.2062 | 35.0641 | 35 | 35 | 40 | 0 | 0 |
| 5 | 06:12:05 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.2552 | 35.0943 | 35 | 35 | 40 | 0 | 0 |
| 6 | 06:12:06 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.3024 | 35.1278 | 35 | 35 | 40 | 0 | 0 |
| 7 | 06:12:07 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.3478 | 35.1636 | 35 | 35 | 40 | 0 | 0 |
| 8 | 06:12:08 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.3915 | 35.2011 | 35.01 | 35 | 40 | 0 | 0 |
| 9 | 06:12:09 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.4336 | 35.2395 | 35.01 | 35 | 40 | 0 | 0 |
| 10 | 06:12:10 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.4744 | 35.2785 | 35.02 | 35 | 40 | 0 | 0 |
| 11 | 06:12:11 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.5142 | 35.3178 | 35.04 | 35 | 40 | 0 | 0 |
| 12 | 06:12:12 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.553 | 35.357 | 35.06 | 35 | 40 | 0 | 0 |
| 13 | 06:12:13 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.5912 | 35.3961 | 35.08 | 35 | 40 | 0 | 0 |
| 14 | 06:12:14 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.6289 | 35.435 | 35.11 | 35 | 40 | 0 | 0 |
| 15 | 06:12:15 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.6664 | 35.4737 | 35.14 | 35 | 40 | 0 | 0 |
| 16 | 06:12:16 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.7038 | 35.5122 | 35.18 | 35 | 40 | 0 | 0 |
| 17 | 06:12:17 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.7413 | 35.5504 | 35.22 | 35 | 40 | 0 | 0 |
| 18 | 06:12:18 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.7788 | 35.5885 | 35.26 | 35 | 40 | 0 | 0 |
| 19 | 06:12:19 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.8165 | 35.6266 | 35.3 | 35 | 40 | 0 | 0 |
| 20 | 06:12:20 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.8543 | 35.6645 | 35.34 | 35 | 40 | 0 | 0 |
| 21 | 06:12:21 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 35.8922 | 35.7025 | 35.39 | 35 | 40 | 0 | 0 |
| 22 | 06:12:22 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 35.9303 | 35.7404 | 35.43 | 35 | 40 | 0 | 0 |
| 23 | 06:12:23 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 35.9719 | 35.7787 | 35.47 | 35 | 40 | 0 | 0 |
| 24 | 06:12:24 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.0134 | 35.8176 | 35.51 | 35 | 40 | 0 | 0 |
| 25 | 06:12:25 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.0549 | 35.857 | 35.55 | 35 | 40 | 0 | 0 |
| 26 | 06:12:26 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.0963 | 35.8967 | 35.59 | 35 | 40 | 0 | 0 |
| 27 | 06:12:27 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.1376 | 35.9367 | 35.63 | 35 | 40 | 0 | 0 |
| 28 | 06:12:28 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.1788 | 35.977 | 35.66 | 35 | 40 | 0 | 0 |
| 29 | 06:12:29 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.2199 | 36.0174 | 35.7 | 35 | 40 | 0 | 0 |
| 30 | 06:12:30 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.2609 | 36.058 | 35.74 | 35 | 40 | 0 | 0 |
| 31 | 06:12:31 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.3018 | 36.0986 | 35.78 | 35 | 40 | 0 | 0 |
| 32 | 06:12:32 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.3426 | 36.1392 | 35.82 | 35 | 40 | 0 | 0 |
| 33 | 06:12:33 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.3833 | 36.1799 | 35.86 | 35 | 40 | 0 | 0 |
| 34 | 06:12:34 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.424 | 36.2206 | 35.9 | 35 | 40 | 0 | 0 |
| 35 | 06:12:35 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.4646 | 36.2613 | 35.94 | 35 | 40 | 0 | 0 |
| 36 | 06:12:36 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.5052 | 36.3019 | 35.98 | 35 | 40 | 0 | 0 |
| 37 | 06:12:37 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.5457 | 36.3426 | 36.02 | 35 | 40 | 0 | 0 |
| 38 | 06:12:38 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.5863 | 36.3832 | 36.06 | 35 | 40 | 0 | 0 |
| 39 | 06:12:39 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.6268 | 36.4238 | 36.1 | 35 | 40 | 0 | 0 |
| 40 | 06:12:40 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.6674 | 36.4644 | 36.14 | 35 | 40 | 0 | 0 |
| 41 | 06:12:41 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.708 | 36.505 | 36.18 | 35 | 40 | 0 | 0 |
| 42 | 06:12:42 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.7486 | 36.5456 | 36.22 | 35 | 40 | 0 | 0 |
| 43 | 06:12:43 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.7891 | 36.5862 | 36.26 | 35 | 40 | 0 | 0 |
| 44 | 06:12:44 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.8297 | 36.6268 | 36.3 | 35 | 40 | 0 | 0 |
| 45 | 06:12:45 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.8704 | 36.6674 | 36.34 | 35 | 40 | 0 | 0 |
| 46 | 06:12:46 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.911 | 36.708 | 36.38 | 35 | 40 | 0 | 0 |
| 47 | 06:12:47 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.9516 | 36.7486 | 36.42 | 35 | 40 | 0 | 0 |
| 48 | 06:12:48 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 36.9922 | 36.7892 | 36.46 | 35 | 40 | 0 | 0 |
| 49 | 06:12:49 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.0328 | 36.8298 | 36.5 | 35 | 40 | 0 | 0 |
| 50 | 06:12:50 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.0735 | 36.8704 | 36.55 | 35 | 40 | 0 | 0 |
| 51 | 06:12:51 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.1141 | 36.911 | 36.59 | 35 | 40 | 0 | 0 |
| 52 | 06:12:52 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.1547 | 36.9516 | 36.63 | 35 | 40 | 0 | 0 |
| 53 | 06:12:53 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.1953 | 36.9922 | 36.67 | 35 | 40 | 0 | 0 |
| 54 | 06:12:54 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.2359 | 37.0329 | 36.71 | 35 | 40 | 0 | 0 |
| 55 | 06:12:55 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.2766 | 37.0735 | 36.75 | 35 | 40 | 0 | 0 |
| 56 | 06:12:56 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 37.3172 | 37.1141 | 36.79 | 35 | 40 | 0 | 0 |

… (7,143 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Case 6**

| Case 6: RC-2206, BOL module, 43 °C ambient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core heat rejection factor 0.898. Temperatures, valve and fan are at the start of each second. Powers, heats, current and flow are 1-second averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Clock | Duty state | Request, kW | Power limit, kW | Delivered, kW | Stack current, A | Heat to coolant, kW | Pump flow, L/min | Stack outlet, °C | Stack outlet, 5 s filter, °C | Stack inlet, °C | Core outlet, °C | Air on core, °C | Flow through core, % | Fan, % |
| 0 | 06:12:00 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 43 | 43 | 43 | 43 | 48 | 0 | 0 |
| 1 | 06:12:01 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 43.0538 | 43.0046 | 43 | 43 | 48 | 0 | 0 |
| 2 | 06:12:02 | LOAD WAIT | 8 | 80 | 8 | 28.7 | 5.07 | 60 | 43.1055 | 43.0181 | 43 | 43 | 48 | 0 | 0 |
| 3 | 06:12:03 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.1551 | 43.0383 | 43 | 43 | 48 | 0 | 0 |
| 4 | 06:12:04 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.2062 | 43.0641 | 43 | 43 | 48 | 0 | 0 |
| 5 | 06:12:05 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.2552 | 43.0943 | 43 | 43 | 48 | 0 | 0 |
| 6 | 06:12:06 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.3024 | 43.1278 | 43 | 43 | 48 | 0 | 0 |
| 7 | 06:12:07 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.3478 | 43.1636 | 43 | 43 | 48 | 0 | 0 |
| 8 | 06:12:08 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.3915 | 43.2011 | 43.01 | 43 | 48 | 0 | 0 |
| 9 | 06:12:09 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.4336 | 43.2395 | 43.01 | 43 | 48 | 0 | 0 |
| 10 | 06:12:10 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.4744 | 43.2785 | 43.02 | 43 | 48 | 0 | 0 |
| 11 | 06:12:11 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.5142 | 43.3178 | 43.04 | 43 | 48 | 0 | 0 |
| 12 | 06:12:12 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.553 | 43.357 | 43.06 | 43 | 48 | 0 | 0 |
| 13 | 06:12:13 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.5912 | 43.3961 | 43.08 | 43 | 48 | 0 | 0 |
| 14 | 06:12:14 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.6289 | 43.435 | 43.11 | 43 | 48 | 0 | 0 |
| 15 | 06:12:15 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.6664 | 43.4737 | 43.14 | 43 | 48 | 0 | 0 |
| 16 | 06:12:16 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.7038 | 43.5122 | 43.18 | 43 | 48 | 0 | 0 |
| 17 | 06:12:17 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.7413 | 43.5504 | 43.22 | 43 | 48 | 0 | 0 |
| 18 | 06:12:18 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.7788 | 43.5885 | 43.26 | 43 | 48 | 0 | 0 |
| 19 | 06:12:19 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.8165 | 43.6266 | 43.3 | 43 | 48 | 0 | 0 |
| 20 | 06:12:20 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.8543 | 43.6645 | 43.34 | 43 | 48 | 0 | 0 |
| 21 | 06:12:21 | LOAD WAIT | 8.5 | 80 | 8.5 | 30.4 | 5.39 | 60 | 43.8922 | 43.7025 | 43.39 | 43 | 48 | 0 | 0 |
| 22 | 06:12:22 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 43.9303 | 43.7404 | 43.43 | 43 | 48 | 0 | 0 |
| 23 | 06:12:23 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 43.9719 | 43.7787 | 43.47 | 43 | 48 | 0 | 0 |
| 24 | 06:12:24 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.0134 | 43.8176 | 43.51 | 43 | 48 | 0 | 0 |
| 25 | 06:12:25 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.0549 | 43.857 | 43.55 | 43 | 48 | 0 | 0 |
| 26 | 06:12:26 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.0963 | 43.8967 | 43.59 | 43 | 48 | 0 | 0 |
| 27 | 06:12:27 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.1376 | 43.9367 | 43.63 | 43 | 48 | 0 | 0 |
| 28 | 06:12:28 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.1788 | 43.977 | 43.66 | 43 | 48 | 0 | 0 |
| 29 | 06:12:29 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.2199 | 44.0174 | 43.7 | 43 | 48 | 0 | 0 |
| 30 | 06:12:30 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.2609 | 44.058 | 43.74 | 43 | 48 | 0 | 0 |
| 31 | 06:12:31 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.3018 | 44.0986 | 43.78 | 43 | 48 | 0 | 0 |
| 32 | 06:12:32 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.3426 | 44.1392 | 43.82 | 43 | 48 | 0 | 0 |
| 33 | 06:12:33 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.3833 | 44.1799 | 43.86 | 43 | 48 | 0 | 0 |
| 34 | 06:12:34 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.424 | 44.2206 | 43.9 | 43 | 48 | 0 | 0 |
| 35 | 06:12:35 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.4646 | 44.2613 | 43.94 | 43 | 48 | 0 | 0 |
| 36 | 06:12:36 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.5052 | 44.3019 | 43.98 | 43 | 48 | 0 | 0 |
| 37 | 06:12:37 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.5457 | 44.3426 | 44.02 | 43 | 48 | 0 | 0 |
| 38 | 06:12:38 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.5863 | 44.3832 | 44.06 | 43 | 48 | 0 | 0 |
| 39 | 06:12:39 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.6268 | 44.4238 | 44.1 | 43 | 48 | 0 | 0 |
| 40 | 06:12:40 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.6674 | 44.4644 | 44.14 | 43 | 48 | 0 | 0 |
| 41 | 06:12:41 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.708 | 44.505 | 44.18 | 43 | 48 | 0 | 0 |
| 42 | 06:12:42 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.7486 | 44.5456 | 44.22 | 43 | 48 | 0 | 0 |
| 43 | 06:12:43 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.7891 | 44.5862 | 44.26 | 43 | 48 | 0 | 0 |
| 44 | 06:12:44 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.8297 | 44.6268 | 44.3 | 43 | 48 | 0 | 0 |
| 45 | 06:12:45 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.8704 | 44.6674 | 44.34 | 43 | 48 | 0 | 0 |
| 46 | 06:12:46 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.911 | 44.708 | 44.38 | 43 | 48 | 0 | 0 |
| 47 | 06:12:47 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.9516 | 44.7486 | 44.42 | 43 | 48 | 0 | 0 |
| 48 | 06:12:48 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 44.9922 | 44.7892 | 44.46 | 43 | 48 | 0 | 0 |
| 49 | 06:12:49 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.0328 | 44.8298 | 44.5 | 43 | 48 | 0 | 0 |
| 50 | 06:12:50 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.0735 | 44.8704 | 44.55 | 43 | 48 | 0 | 0 |
| 51 | 06:12:51 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.1141 | 44.911 | 44.59 | 43 | 48 | 0 | 0 |
| 52 | 06:12:52 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.1547 | 44.9516 | 44.63 | 43 | 48 | 0 | 0 |
| 53 | 06:12:53 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.1953 | 44.9922 | 44.67 | 43 | 48 | 0 | 0 |
| 54 | 06:12:54 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.2359 | 45.0329 | 44.71 | 43 | 48 | 0 | 0 |
| 55 | 06:12:55 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.2766 | 45.0735 | 44.75 | 43 | 48 | 0 | 0 |
| 56 | 06:12:56 | LOAD WAIT | 9 | 80 | 9 | 32.1 | 5.7 | 60 | 45.3172 | 45.1141 | 44.79 | 43 | 48 | 0 | 0 |

… (7,143 more rows and more columns in the original file)

(1 chart on this sheet)

… (2 more sheets in the original file: Case 7, Case 8)

## TC85\_SPM80\_thermal\_model.py

[Open the file](output/TC85_SPM80_thermal_model.py) · Python code, 27 KB

```
#!/usr/bin/env python3
"""
TC85 / SPM-80 high-temperature coolant loop: transient thermal model
====================================================================

Needs Python 3.8 or later and openpyxl (pip install openpyxl). Nothing else.

RUN IT
    python3 TC85_SPM80_thermal_model.py --inputs <folder with the Turtle Creek files> --out <folder for results>

    Both default to ./inputs and ./model_output. It reads these three files exactly as Turtle Creek issued them:
        TC85_cooling_package_rev3.xlsx
        TC85-003_loadbank_2026-11-05.csv
        TC85_duty_cycle_NuecesBend.csv
    A full run takes under a minute on a desktop PC. It writes CSV files and prints the same summary to the screen.

    Other uses
        --factor 0.85        skip the fit and use this core heat rejection factor for both cores
        --skip-limits        skip the ambient limit search (the slowest step)
        --air-rise 8         override the air temperature rise ahead of the core, degC
        --cases-only 4 8     run only these case numbers

WHAT IS IN IT
    Everything about the truck (volumes, masses, valve, cores, fans, fan control, cases) is read from the workbook.
    Everything about the module (below, "SPM-80 DATA") is typed in from SPM-80-ICD-004 Rev C, because that is a PDF.

    Loop, in flow order (drawing TC85-5510 Rev B):
        stack + charge air cooler + 4 L coolant   one mass, at stack outlet temperature (ICD section 2)
        hot leg                                   5.5 L, 5 cells in series, so it delays as well as mixes
        thermostat valve                          wax follows the end of the hot leg, first-order lag;
                                                  core share = 97 % x (wax - 62)/(72 - 62), limited to 0..97 %
        core                                      4 cells in series, each with a quarter of the coolant and metal
        bypass + core return                      mixed by flow
        cold leg                                  7.5 L, 5 cells in series

    Core heat rejection
        table Q at (core coolant flow, air flow), straight-line both ways, x factor x (coolant in - air in)/35.
        Below 20 L/min the 20 L/min row is scaled down in proportion to flow, to zero at zero flow.
        Each cell gives up heat in proportion to its own temperature above the air; the conductance is set
        so that the steady total is exactly the table value above.

    Power
        stack current is solved from net power with ICD Table 2 (exact on the straight-line segments).
        delivered = lower of request and derate limit; the derate acts on stack outlet through a 5 s filter.
        The module's ramp limits (10 kW/s up, 25 kW/s down, ICD Table 1) are checked against the duty cycle, not
        simulated: the Nueces Bend request never moves faster than 3 kW/s up or 6 kW/s down.

    Output samples: temperatures, valve and fan are the values at the start of each second. Powers, heats, flow and
    current are averages over that second, so that summing the column gives the energy.
"""
import argparse
import csv
import math
import os
import re
import sys

try:
    import openpyxl
except ImportError:
    sys.exit("This model needs openpyxl to read the cooling package workbook:  pip install openpyxl")

WORKBOOK = "TC85_cooling_package_rev3.xlsx"
LOADBANK = "TC85-003_loadbank_2026-11-05.csv"
DUTY = "TC85_duty_cycle_NuecesBend.csv"

# ---------------------------------------------------------------------------------------------------------------
# SPM-80 DATA, from SPM-80-ICD-004 Rev C
# ---------------------------------------------------------------------------------------------------------------
#  I, A   BOL mV  EOL mV  comp kW  other kW  pump L/min
ICD_TABLE_2 = [
    (0,   935, 915, 0.4,  0.6, 60),
    (20,  816, 805, 0.4,  0.6, 60),
    (40,  791, 778, 0.5,  0.6, 60),
    (80,  762, 746, 0.8,  0.7, 75),
    (120, 741, 721, 1.3,  0.7, 90),
    (160, 723, 701, 2.0,  0.8, 105),
    (200, 707, 681, 2.8,  0.8, 120),
    (240, 691, 663, 3.8,  0.9, 135),
    (280, 676, 645, 4.9,  1.0, 150),
    (320, 662, 628, 6.2,  1.1, 165),
    (360, 647, 610, 7.7,  1.2, 180),
    (400, 632, 592, 9.4,  1.3, 190),
    (440, 617, 574, 11.3, 1.4, 200),
    (480, 601, 554, 13.4, 1.5, 200),
]
N_CELLS = 400
V_LHV = 1.253               # V per cell
HEAT_TO_COOLANT = 0.93      # share of stack heat
CAC_SHARE = 0.65            # share of compressor power into the HT coolant
DCDC_EFF = 0.975
RATED_KW = 80.0
RHO = 1.04                  # kg/L
CP = 3.53                   # kJ/(kg K)
MODULE_COOLANT_L = 4.0
MODULE_DRY_KJ_K = 78.0
RAMP_UP, RAMP_DOWN = 10.0, 25.0   # kW/s
DERATE_START, DERATE_END, DERATE_FLOOR_KW, TRIP = 80.0, 86.0, 32.0, 90.0   # degC, degC, kW, degC
DERATE_TAU = 5.0            # s

# ---------------------------------------------------------------------------------------------------------------
# MODEL SETTINGS
# ---------------------------------------------------------------------------------------------------------------
DT = 0.1                    # s, integration step
CP_AL = 0.90                # kJ/(kg K), aluminum core metal
N_HOT, N_COLD, N_CORE = 5, 5, 4
TABLE_ITD = 35.0            # degC, core tables

# Steady holds in the load bank run: (label, hold start s, hold end s, settled window start s, used for the fit?)
# The window starts once the logged outlet has levelled. Only the 80 kW holds have the valve fully open and a fixed fan,
# so only they say anything about the core. In the others the fan control makes up for a weak core.
HOLDS = [
    ("40 kW, fans auto",            304,  780,  600, False),
    ("60 kW, fans auto",            784, 1380,  900, False),
    ("80 kW, fans 70 % manual (1)", 1390, 2100, 1860, True),
    ("80 kW, fans 70 % manual (2)", 2215, 2700, 2580, True),
    ("50 kW, fans auto",           2703, 3000, 2850, False),
    ("70 kW, fans auto",           3004, 3180, 3090, False),
    ("60 kW, fans auto (repeat)",  3367, 3600, 3450, False),
]


def lerp_table(xs, ys, x):
    """Straight-line interpolation, held flat outside the table."""
    if x <= xs[0]:
        return ys[0]
    for i in range(1, len(xs)):
        if x <= xs[i]:
            return ys[i-1] + (ys[i] - ys[i-1]) * (x - xs[i-1]) / (xs[i] - xs[i-1])
    return ys[-1]


# ---------------------------------------------------------------------------------------------------------------
# Module: net power -> current, heat, pump flow
# ---------------------------------------------------------------------------------------------------------------
class Module:
    def __init__(self, condition):
        col = {"BOL": 1, "EOL": 2}[condition]
        self.I = [float(r[0]) for r in ICD_TABLE_2]
        self.V = [r[col] / 1000.0 for r in ICD_TABLE_2]
        self.C = [r[3] for r in ICD_TABLE_2]
        self.O = [r[4] for r in ICD_TABLE_2]
        self.F = [float(r[5]) for r in ICD_TABLE_2]
        self.P = [DCDC_EFF * (i * v * N_CELLS / 1000.0 - c - o)
                  for i, v, c, o in zip(self.I, self.V, self.C, self.O)]
        self._last = None

    def at(self, p_net):
        """Return current A, cell voltage V, heat to HT coolant kW, pump flow L/min."""
        if self._last and self._last[0] == p_net:
            return self._last[1]
        if p_net > self.P[-1]:
            raise ValueError("net power %.1f kW is beyond ICD Table 2" % p_net)
        k = 1
        while p_net > self.P[k]:
            k += 1
        dI = self.I[k] - self.I[k-1]
        sv = (self.V[k] - self.V[k-1]) / dI
        sa = ((self.C[k] + self.O[k]) - (self.C[k-1] + self.O[k-1])) / dI
        # within the segment, x = I - I0:  0.4 (I0+x)(V0+sv x) - A0 - sa x = P/eff
        n = N_CELLS / 1000.0
        a = n * sv
        b = n * (self.V[k-1] + self.I[k-1] * sv) - sa
        c = n * self.I[k-1] * self.V[k-1] - self.C[k-1] - self.O[k-1] - p_net / DCDC_EFF
        x = -2.0 * c / (b + math.sqrt(max(b * b - 4.0 * a * c, 0.0)))
        x = min(max(x, 0.0), dI)
        f = x / dI
        i = self.I[k-1] + x
        v = self.V[k-1] + sv * x
        comp = self.C[k-1] + f * (self.C[k] - self.C[k-1])
        flow = self.F[k-1] + f * (self.F[k] - self.F[k-1])
        q = HEAT_TO_COOLANT * i * N_CELLS * (V_LHV - v) / 1000.0 + CAC_SHARE * comp
        self._last = (p_net, (i, v, q, flow))
        return self._last[1]


def derate_limit(t_filtered):
    if t_filtered <= DERATE_START:
        return RATED_KW
    if t_filtered >= DERATE_END:
        return DERATE_FLOOR_KW
    return RATED_KW + (DERATE_FLOOR_KW - RATED_KW) * (t_filtered - DERATE_START) / (DERATE_END - DERATE_START)


# ---------------------------------------------------------------------------------------------------------------
# Truck: read the workbook as issued
# ---------------------------------------------------------------------------------------------------------------
class Truck:
    def __init__(self, path):
        wb = openpyxl.load_workbook(path, data_only=True)
        loop = {}
        for row in wb["Loop"].iter_rows(min_row=5, values_only=True):
            if row[0] and isinstance(row[1], (int, float)):
                loop[row[0].strip()] = float(row[1])

        def find(text):
            hit = [v for k, v in loop.items() if text.lower() in k.lower()]
            if len(hit) != 1:
                raise ValueError("Loop sheet: expected one row containing '%s', found %d" % (text, len(hit)))
            return hit[0]
        self.hot_L = find("hot leg")
        self.cold_L = find("cold leg")
        self.tv_open = find("start to open")
        self.tv_full = find("valve, full open")
        self.tv_max = find("Flow through core at full open") / 100.0
        self.tv_tau = find("wax lag")
        self.air_rise = find("Air temperature rise")
        self.cores = {}
        fans = wb["Fans"]
        fan_rows = [r for r in fans.iter_rows(min_row=5, max_row=12, max_col=3, values_only=True)
                    if isinstance(r[0], (int, float))]
        heads = [str(c.value) for c in fans[4]]
        for name in ("RC-2204", "RC-2206"):
            ws = wb[name]
            air = [float(c.value) for c in ws[6][1:] if c.value is not None]
            flow, q = [], []
            for r in ws.iter_rows(min_row=7, values_only=True):
                if isinstance(r[0], (int, float)):
                    flow.append(float(r[0]))
                    q.append([float(x) for x in r[1:1 + len(air)]])
            j = [k for k, h in enumerate(heads) if name in h][0]
            self.cores[name] = dict(air=air, flow=flow, q=q,
                                    coolant_L=find("Coolant in core " + name), dry_kg=find("Dry mass core " + name),
                                    fan_pct=[float(r[0]) for r in fan_rows], fan_air=[float(r[j]) for r in fan_rows],
                                    dp_kpa=find("pressure drop with " + name))
        # Fan control settings are written as text on the sheet. Pull the numbers out of the sentences.
        txt = {str(r[0]).strip(): str(r[1]) for r in fans.iter_rows(min_row=13, values_only=True) if r[0] and r[1]}

        def nums(key):
            return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", txt[key])]
        self.fan_on, self.fan_min = nums("Fans switch on")[:2]
        _, t0, self.fan_max, self.fan_full = nums("Ramp")[:4]
        assert t0 == self.fan_on
        self.fan_off = nums("Fans switch off")[0]
        self.fan_slew = nums("Slew limit")[0]
        self.cases = []
        for r in wb["Cases"].iter_rows(min_row=5, values_only=True):
            if isinstance(r[0], (int, float)) and r[1] in self.cores:
                self.cases.append((int(r[0]), r[1], r[2], float(r[3])))

    def echo(self):
        print("Read from %s:" % WORKBOOK)
        print("  hot leg %.1f L, cold leg %.1f L, valve %g to %g degC, %.0f %% core flow at full open, wax lag %g s, "
              "air rise %g degC" % (self.hot_L, self.cold_L, self.tv_open, self.tv_full, 100 * self.tv_max,
                                    self.tv_tau, self.air_rise))
        print("  fans: on above %g degC at %g %%, ramp to %g %% at %g degC, off below %g degC, slew %g %%/s" %
              (self.fan_on, self.fan_min, self.fan_max, self.fan_full, self.fan_off, self.fan_slew))
        for n, c in self.cores.items():
            print("  %s: %.1f L, %.1f kg, %.2f kg/s air at 100 %% fan, external drop %.0f kPa (pump flow holds to 45 kPa)"
                  % (n, c["coolant_L"], c["dry_kg"], c["fan_air"][-1], c["dp_kpa"]))


class Core:
    """Core heat rejection table with straight-line interpolation, times one factor."""
    def __init__(self, d, factor):
        self.d, self.factor = d, factor
        self._air = None

    def table_kw(self, flow, air):
        """Core maker's kW at 35 degC inlet difference, before the factor."""
        if air != self._air:                       # collapse the table to one column for this air flow
            self._air = air
            self._col = [lerp_table(self.d["air"], row, air) for row in self.d["q"]]
        fl = self.d["flow"]
        if flow < fl[0]:
            return self._col[0] * flow / fl[0]
        return lerp_table(fl, self._col, flow)

    def kw_per_K(self, flow, air):
        return self.factor * self.table_kw(flow, air) / TABLE_ITD


# ---------------------------------------------------------------------------------------------------------------
# Time march
# ---------------------------------------------------------------------------------------------------------------
TRACE = ["time_s", "request_kW", "limit_kW", "delivered_kW", "stack_A", "pump_Lpm", "heat_to_coolant_kW",
         "T_stk_out_C", "T_stk_out_filt_C", "T_stk_in_C", "T_core_out_C", "T_air_core_C",
         "valve_core_share_pct", "fan_pct", "core_heat_kW"]


def simulate(truck, core_name, condition, factor, request_kw, air_in, t_start,
             manual_fan=None, standby=None, derate=True):
    """
    request_kw : net power request, one value per second
    air_in     : air temperature on the core face, one value per second or a single number
    manual_fan : per-second fan % where the fans are in manual, None where automatic
    standby    : per-second True where the module is in standby (no load, no heat, pump at minimum)
    """
    mod = Module(condition)
    cd = truck.cores[core_name]
    core = Core(cd, factor)
    rc = RHO * CP
    C_stk = MODULE_DRY_KJ_K + MODULE_COOLANT_L * rc
    C_hot = truck.hot_L * rc / N_HOT
    C_cold = truck.cold_L * rc / N_COLD
    C_core = (cd["coolant_L"] * rc + cd["dry_kg"] * CP_AL) / N_CORE

    Ts = t_start
    hot, cold, cor = [t_start] * N_HOT, [t_start] * N_COLD, [t_start] * N_CORE
    wax = tf = t_start
    fan, fan_on, tripped = 0.0, False, False
    sub = int(round(1.0 / DT))
    rows = []
    for k, req in enumerate(request_kw):
        ta = air_in[k] if isinstance(air_in, (list, tuple)) else air_in
        man = manual_fan[k] if manual_fan else None
        stby = standby[k] if standby else False
        snap = (Ts, tf, cold[-1], cor[-1], ta,
                100.0 * truck.tv_max * min(max((wax - truck.tv_open) / (truck.tv_full - truck.tv_open), 0.0), 1.0), fan)
        a_lim = a_p = a_i = a_f = a_q = a_qc = 0.0
        for _ in range(sub):
            # module controller
            if tf >= TRIP and derate:
                tripped = True
            lim = 0.0 if tripped else (derate_limit(tf) if derate else RATED_KW)
            p = 0.0 if stby else min(req, lim)
            if stby or tripped:
                cur, q, flow = 0.0, 0.0, mod.F[0]
            else:
                cur, _v, q, flow = mod.at(p)
            # fans
            if man is not None:
                fan = man
                fan_on = fan_on or Ts > truck.fan_on
            else:
                if Ts > truck.fan_on:
                    fan_on = True
                elif Ts < truck.fan_off:
                    fan_on = False
                cmd = 0.0
                if fan_on:
                    cmd = truck.fan_min + (truck.fan_max - truck.fan_min) * (Ts - truck.fan_on) / (truck.fan_full - truck.fan_on)
                    cmd = min(max(cmd, truck.fan_min), truck.fan_max)
                fan = min(max(cmd, fan - truck.fan_slew * DT), fan + truck.fan_slew * DT)
            air = lerp_table(cd["fan_pct"], cd["fan_air"], fan)
            # valve
            share = truck.tv_max * min(max((wax - truck.tv_open) / (truck.tv_full - truck.tv_open), 0.0), 1.0)
            mc = flow / 60.0 * rc                 # kW/K, whole loop
            mc_c = mc * share                     # kW/K, through the core
            # core
            qc = 0.0
            t_in_core = hot[-1]
            new_cor = cor
            if mc_c > 1e-9:
                eff = core.kw_per_K(flow * share, air) / mc_c
                ua = mc_c * ((1.0 - eff) ** (-1.0 / N_CORE) - 1.0)
                new_cor, up = [], t_in_core
                for t in cor:
                    qi = ua * (t - ta)
                    qc += qi
                    new_cor.append(t + DT * (mc_c * (up - t) - qi) / C_core)
                    up = t
            t_mix = share * cor[-1] + (1.0 - share) * t_in_core
            # march
            wax += DT * (t_in_core - wax) / truck.tv_tau
            tf += DT * (Ts - tf) / DERATE_TAU
            new_hot, up = [], Ts
            for t in hot:
                new_hot.append(t + DT * mc * (up - t) / C_hot)
                up = t
            new_cold, up = [], t_mix
            for t in cold:
                new_cold.append(t + DT * mc * (up - t) / C_cold)
                up = t
            Ts += DT * (q + mc * (cold[-1] - Ts)) / C_stk
            hot, cold, cor = new_hot, new_cold, new_cor
            a_lim += lim; a_p += p; a_i += cur; a_f += flow; a_q += q; a_qc += qc
        rows.append((k, req, a_lim / sub, a_p / sub, a_i / sub, a_f / sub, a_q / sub,
                     snap[0], snap[1], snap[2], snap[3], snap[4], snap[5], snap[6], a_qc / sub))
    return rows


# ---------------------------------------------------------------------------------------------------------------
# Input logs
# ---------------------------------------------------------------------------------------------------------------
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(line for line in f if line.strip() and not line.startswith("#")))


def read_loadbank(path):
    """Blank logger rows take the last good row for the model inputs. They stay blank in the comparison."""
    rows, last, n_blank = read_csv(path), None, 0
    for r in rows:
        r["blank"] = r["net_kW"].strip() == ""
        if r["blank"]:
            n_blank += 1
            src = last
        else:
            src = last = r
        r["in_kW"] = float(src["net_kW"])
        r["in_air"] = float(src["T_air_core_C"])
        r["in_man"] = float(src["fan_pct"]) if src["fan_mode"] == "MAN" else None
        r["in_stby"] = src["mode"] == "STBY"
    return rows, n_blank


def replay(truck, lb, factor):
    """Load bank run. Logged net power and core face air go in; fans follow the truck control in AUTO, the log in MAN."""
    return simulate(truck, "RC-2204", "BOL", factor, [r["in_kW"] for r in lb], [r["in_air"] for r in lb],
                    float(lb[0]["T_stk_out_C"]), manual_fan=[r["in_man"] for r in lb],
                    standby=[r["in_stby"] for r in lb])


def hold_stats(lb, sim):
    out = []
    iT = TRACE.index("T_stk_out_C")
    for label, t0, t1, w0, fit in HOLDS:
        pts = [(float(lb[t]["T_stk_out_C"]), sim[t][iT]) for t in range(w0, t1) if not lb[t]["blank"]]
        e = [s - m for m, s in pts]
        out.append(dict(hold=label, window_start_s=w0, window_end_s=t1 - 1, start_clock=lb[w0]["clock"],
                        end_clock=lb[t1 - 1]["clock"],
                        measured_C=sum(m for m, _ in pts) / len(pts), model_C=sum(s for _, s in pts) / len(pts),
                        mean_error_C=sum(e) / len(e), worst_error_C=max(e, key=abs), used_for_fit=fit))
    return out


def fit_factor(truck, lb):
    """One factor that brings the mean error over the two 80 kW holds to zero (secant search)."""
    def err(f):
        h = [x for x in hold_stats(lb, replay(truck, lb, f)) if x["used_for_fit"]]
        return sum(x["mean_error_C"] for x in h) / len(h)
    f0, f1 = 0.95, 0.85
    e0, e1 = err(f0), err(f1)
    for _ in range(6):
        f2 = f1 - e1 * (f1 - f0) / (e1 - e0)
        f0, e0, f1, e1 = f1, e1, f2, err(f2)
        if abs(e1) < 0.002:
            break
    return f1


# ---------------------------------------------------------------------------------------------------------------
# Cases
# ---------------------------------------------------------------------------------------------------------------
def run_case(truck, duty_kw, core, cond, ambient, factor):
    return simulate(truck, core, cond, factor, duty_kw, ambient + truck.air_rise, ambient)


def summarize(rows):
    c = {n: i for i, n in enumerate(TRACE)}
    iT = c["T_stk_out_C"]
    peak = max(r[iT] for r in rows)
    t_peak = next(r[0] for r in rows if round(r[iT], 4) == round(peak, 4))
    req = sum(r[c["request_kW"]] for r in rows) / 3600.0
    dlv = sum(r[c["delivered_kW"]] for r in rows) / 3600.0
    return dict(peak_T_stk_out_C=peak, peak_time_s=t_peak,
                time_below_request_s=sum(1 for r in rows if r[c["request_kW"]] - r[c["delivered_kW"]] > 0.005),
                energy_requested_kWh=req, energy_delivered_kWh=dlv, delivered_pct=100.0 * dlv / req,
                lowest_limit_kW=min(r[c["limit_kW"]] for r in rows),
                fan_100_pct_of_time=100.0 * sum(1 for r in rows if r[c["fan_pct"]] >= 99.95) / len(rows),
                max_stack_rise_C=max(r[c["T_stk_out_C"]] - r[c["T_stk_in_C"]] for r in rows))


def ambient_limit(truck, duty_kw, core, factor, cond="EOL", test=None):
    """Highest ambient that passes the test. Default test: stack outlet at or under 80 degC all cycle. To 0.01 degC."""
    test = test or (lambda s: s["peak_T_stk_out_C"] <= DERATE_START)
    lo, hi = 15.0, 60.0
    while hi - lo > 0.01:
        mid = 0.5 * (lo + hi)
        if test(summarize(run_case(truck, duty_kw, core, cond, mid, factor))):
            lo = mid
        else:
            hi = mid
    return lo


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([("%.4f" % x).rstrip("0").rstrip(".") if isinstance(x, float) else x for x in r])


def main():
    ap = argparse.ArgumentParser(description="TC85 / SPM-80 HT coolant loop model")
    ap.add_argument("--inputs", default="inputs")
    ap.add_argument("--out", default="model_output")
    ap.add_argument("--factor", type=float, help="core heat rejection factor (default: fit to the load bank run)")
    ap.add_argument("--air-rise", type=float, help="air temperature rise ahead of the core, degC (default: workbook)")
    ap.add_argument("--cases-only", type=int, nargs="+", help="case numbers to run")
    ap.add_argument("--skip-limits", action="store_true")
    a = ap.parse_args()
    for n in (WORKBOOK, LOADBANK, DUTY):
        if not os.path.exists(os.path.join(a.inputs, n)):
            sys.exit("Cannot find %s in %s. Use --inputs to point at the folder." % (n, os.path.abspath(a.inputs)))
    os.makedirs(a.out, exist_ok=True)
    truck = Truck(os.path.join(a.inputs, WORKBOOK))
    if a.air_rise is not None:
        truck.air_rise = a.air_rise
    truck.echo()

    lb, n_blank = read_loadbank(os.path.join(a.inputs, LOADBANK))
    print("\nLoad bank: %d rows, %d blank logger rows filled with the last good value" % (len(lb), n_blank))
    factor = a.factor if a.factor is not None else round(fit_factor(truck, lb), 3)
    print("Core heat rejection factor: %.3f (%s)" % (factor, "given" if a.factor is not None else "fitted to the 80 kW holds"))
    sim = replay(truck, lb, factor)
    holds = hold_stats(lb, sim)
    print("  %-30s %9s %9s %9s %9s" % ("steady hold", "measured", "model", "mean err", "worst 1 s"))
    for h in holds:
        print("  %-30s %9.2f %9.2f %+9.2f %+9.2f" % (h["hold"], h["measured_C"], h["model_C"], h["mean_error_C"], h["worst_error_C"]))
    write_csv(os.path.join(a.out, "loadbank_holds.csv"), list(holds[0]), [list(h.values()) for h in holds])
    c = {n: i for i, n in enumerate(TRACE)}
    pairs = ["T_stk_out_C", "T_stk_in_C", "T_core_out_C", "fan_pct", "stack_A", "pump_Lpm"]
    write_csv(os.path.join(a.out, "loadbank_replay.csv"),
              ["time_s", "clock", "net_kW_log", "T_air_core_log"] + [x for p in pairs for x in (p + "_log", p + "_model")],
              [[int(r["time_s"]), r["clock"], r["net_kW"], r["T_air_core_C"]] + [x for p in pairs for x in (r[p], s[c[p]])]
               for r, s in zip(lb, sim)])

    duty = read_csv(os.path.join(a.inputs, DUTY))
    duty_kw = [float(r["module_req_kW"]) for r in duty]
    print("\nDuty cycle: %d s, %.2f kWh requested" % (len(duty_kw), sum(duty_kw) / 3600.0))
    steps = [b - x for x, b in zip(duty_kw, duty_kw[1:])]
    print("  fastest request change %.1f kW/s up, %.1f kW/s down (module can do %g and %g)%s" %
          (max(steps), -min(steps), RAMP_UP, RAMP_DOWN,
           "" if max(steps) <= RAMP_UP and -min(steps) <= RAMP_DOWN else "  WARNING: ramp limit is not modeled"))
    print("  case core     cond amb   peak C   at s   s below  deliv kWh      %   low limit  fan100 %")
    summ = []
    for n, core, cond, amb in truck.cases:
        if a.cases_only and n not in a.cases_only:
            continue
        rows = run_case(truck, duty_kw, core, cond, amb, factor)
        s = summarize(rows)
        summ.append([n, core, cond, amb] + list(s.values()))
        print("  %3d  %s  %s %4.0f  %7.2f %6d  %7d  %9.2f  %6.2f  %8.1f  %8.1f" % (
            n, core, cond, amb, s["peak_T_stk_out_C"], s["peak_time_s"], s["time_below_request_s"],
            s["energy_delivered_kWh"], s["delivered_pct"], s["lowest_limit_kW"], s["fan_100_pct_of_time"]))
        write_csv(os.path.join(a.out, "case_%d_trace.csv" % n), ["clock", "op_state"] + TRACE,
                  [[d["clock"], d["op_state"]] + list(r) for d, r in zip(duty, rows)])
    write_csv(os.path.join(a.out, "case_summary.csv"),
              ["case", "core", "condition", "ambient_C"] + list(s), summ)

    if not a.skip_limits:
        print("\nAmbient limits, EOL module, whole duty cycle")
        out = []
        for core in truck.cores:
            t80 = ambient_limit(truck, duty_kw, core, factor)
            e98 = ambient_limit(truck, duty_kw, core, factor, test=lambda s: s["delivered_pct"] >= 98.0)
            out.append([core, t80, round(t80 * 2) / 2, e98])
            print("  %s: stack outlet stays at or under 80 degC up to %.2f degC ambient (nearest 0.5: %.1f). "
                  "98 %% energy is met up to %.2f degC" % (core, t80, round(t80 * 2) / 2, e98))
        write_csv(os.path.join(a.out, "ambient_limits.csv"),
                  ["core", "limit_80C_exact", "limit_80C_nearest_0.5", "limit_98pct_energy_exact"], out)
    print("\nFiles written to %s" % os.path.abspath(a.out))


if __name__ == "__main__":
    main()
```
