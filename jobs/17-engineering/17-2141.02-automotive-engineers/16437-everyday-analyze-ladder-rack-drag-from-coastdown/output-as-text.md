# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PC-25-031\_coastdown\_report.pdf

[Open the file](output/PC-25-031_coastdown_report.pdf) · PDF, 393 KB

```
--- page 1 of 5 ---
Padden Creek Vehicle Engineering. Coastdown test report, PC-25-031
Page 1
Coastdown test report: E-Transit roof racks
Padden Creek Vehicle Engineering, Bellingham, WA. January 2026.
For Tenmile Rack & Upfit, Ferndale, WA: Abigail Garza and Vincent Peters.
Test plan PC-25-031. Tested October 18, 2025, south of Warden, WA. Run-by-run data: PC-25-031_coastdown_workbook.xlsx.
1. The two answers
Does the LR-300 meet the target? Yes.
The LR-300 adds 0.87 ft² of drag area to the bare van. The LR-200 adds 2.70 ft². The LR-300 therefore adds 32% of
what the LR-200 adds, against a limit of 50%. Allowing for the scatter in the test, the share could be anywhere
from 24% to 40% (95% confidence). All of that is under the limit.
Figure 1. Drag area each rack adds. The black bars show the 95% confidence interval.
For the tooling order: drag is not a reason to hold it. The result belongs to the whole prototype as tested: foil
crossbars, bar tops 6.75 in above the roof (LR-200: 9.5 in), and the 5 in full-width front deflector. We did not test
those parts separately, so we cannot say how much the foil bar does alone. If the production rack changes the bar
section, the height or the deflector, or sells the deflector as an option, this result no longer covers it.
How many miles does each rack cost at a steady 65 mph, empty?
At a steady 65 mph, rack empty
Range
Miles lost (calculated)
Number to print
Bare van
119 miles
LR-200
107 miles
12.5 ± 1.2
about 12 miles
LR-300
114 miles
4.9 ± 1.4
about 5 miles
The LR-200 works out at 12.49 miles, right between 12 and 13. We recommend 12: that is where it rounds, and
the lower figure avoids overstating what the LR-300 saves. Print whole miles with “about”; the test does not
support a decimal.
Suggested wording for the product sheet
Range cost at a steady 65 mph, rack empty: LR-200 about 12 miles, LR-300 about 5 miles.
Calculated from coastdown tests of one 2023 Ford E-Transit 350 cargo van, medium roof, 68 kWh usable
battery, October 2025. Full charge to empty, level dry road, no wind, 68 °F, air pressure 29.00 inHg, 0.8 kW
accessory load, van at 6,420 lb before the rack. LR-300 tested as a prototype. Speed, weather, load, heating and
A/C, and ladders on the rack will change the figure.

--- page 2 of 5 ---
Padden Creek Vehicle Engineering. Coastdown test report, PC-25-031
Page 2
Three of the printed conditions need care
• Empty means an empty rack, not an empty van. The van was weighed with the driver, the logger operator
and ballast on board. A van 500 lb lighter would lose about 13 miles with the LR-200 and 5 with the LR-300.
• The battery. A van with a bigger battery goes farther and loses more miles to the same rack. As a share of
range at 65 mph, the loss is about 10% for the LR-200 and 4% for the LR-300.
• No ladders. Both racks were tested empty. We have no figure for either one loaded.
2. How a coastdown works
The driver gets the van to about 73 mph, shifts to neutral and lets it roll down to 15 mph without braking. Nothing
is pushing the van, so how fast it slows, times its weight, gives the force holding it back. That force is the road
load. It has two parts:
• F0, in pounds, is mostly tire and bearing drag. It stays about the same at any speed and rises with weight.
• F2, in pounds per mph squared, is air drag. It grows with the square of speed. Divide out the air density and
you get CdA, the drag area. CdA depends on the shape and size of the van and rack, so it is the fair way to
compare racks.
Figure 2. Left: one pair of runs as logged. The van slows sooner going north, into the wind; averaging the two directions cancels that.
Right: the result for each roof.
Put simply, at 65 mph the bare van needs 244 lb of push. The LR-200 adds 29 lb and the LR-300 adds 11 lb.
3. Method and inputs
We followed section 6 of the plan, which takes the general approach of SAE J1263: a two-term fit to each run
from 70 to 15 mph, north and south runs averaged, the remaining wind term taken out, then F2 corrected for air
density and F0 for temperature. Effective weight is the scale weight plus 213 lb for the wheels, motor and gears
that keep turning.
Range is usable battery energy divided by energy per mile, with the inputs the plan sets: 68 kWh usable (Ford,
2023 model year), 0.87 battery-to-wheels efficiency and 0.8 kW accessory load (our dyno work on this van,
PC-25-014).

--- page 3 of 5 ---
Padden Creek Vehicle Engineering. Coastdown test report, PC-25-031
Page 3
4. Results
Everything here is at reference conditions: 68 °F, 29.00 inHg, dry air, level road, no wind. The ± is a 95%
confidence interval from the scatter between good pairs. Each roof is at the weight it had on the scale.
Each roof
Bare
LR-200
LR-300
Weight on the scale (lb)
6,420
6,580
6,520
Good pairs
9
5
5
F0 (lbf)
65.3 ± 0.5
66.7 ± 0.7
67.0 ± 0.8
F2 (lbf/mph²)
0.0423 ± 0.0004
0.0489 ± 0.0005
0.0445 ± 0.0005
CdA (ft²)
17.38 ± 0.18
20.08 ± 0.20
18.25 ± 0.21
CdA (m²)
1.615 ± 0.017
1.866 ± 0.019
1.696 ± 0.020
Road load at 55 mph (lbf)
193.3 ± 1.7
214.7 ± 1.7
201.4 ± 2.2
Road load at 65 mph (lbf)
244.2 ± 2.2
273.4 ± 2.2
254.8 ± 2.8
Road load at 70 mph (lbf)
272.7 ± 2.5
306.4 ± 2.5
284.8 ± 3.1
Battery energy at 55 mph (Wh/mi)
456 ± 4
505 ± 4
475 ± 5
Battery energy at 65 mph (Wh/mi)
570 ± 5
637 ± 5
595 ± 6
Battery energy at 70 mph (Wh/mi)
635 ± 6
712 ± 6
662 ± 7
Range at 55 mph (miles)
149.0 ± 1.2
134.6 ± 1.0
143.2 ± 1.5
Range at 65 mph (miles)
119.2 ± 1.0
106.7 ± 0.8
114.4 ± 1.2
Range at 70 mph (miles)
107.1 ± 1.0
95.5 ± 0.8
102.7 ± 1.1
What each rack adds
LR-200
LR-300
Saved by LR-300
Added CdA (ft²)
2.70 ± 0.24
0.87 ± 0.25
1.83 ± 0.25
Added CdA (m²)
0.251 ± 0.022
0.081 ± 0.023
0.170 ± 0.023
Added road load at 55 mph (lbf)
21.3 ± 2.1
8.1 ± 2.4
13.2 ± 2.3
Added road load at 65 mph (lbf)
29.2 ± 2.7
10.6 ± 3.1
18.6 ± 3.0
Added road load at 70 mph (lbf)
33.6 ± 3.1
12.1 ± 3.5
21.6 ± 3.4
Added energy at 55 mph (Wh/mi)
49 ± 5
18 ± 6
30 ± 5
Added energy at 65 mph (Wh/mi)
67 ± 6
24 ± 7
42 ± 7
Added energy at 70 mph (Wh/mi)
77 ± 7
28 ± 8
49 ± 8
Range lost at 55 mph (miles)
14.4 ± 1.4
5.8 ± 1.7
8.6 ± 1.6
Range lost at 65 mph (miles)
12.5 ± 1.2
4.9 ± 1.4
7.6 ± 1.3
Range lost at 70 mph (miles)
11.6 ± 1.1
4.5 ± 1.3
7.1 ± 1.2
Shaded rows carry the two answers on page 1.
The miles lost go down as speed goes up, which looks backward. The rack costs more energy per mile at 70 mph,
but the van covers fewer miles on a charge, so there are fewer miles for the rack to take. As a share of range, the
LR-200 takes 9.6% at 55 mph and 10.8% at 70 mph.

--- page 4 of 5 ---
Padden Creek Vehicle Engineering. Coastdown test report, PC-25-031
Page 4
5. Which runs were used
Jerry and Brittany logged 41 runs. Thirty-eight are used. Every roof has at least the five good pairs the plan asks
for; each rack has exactly five.
Set
Roof
Runs
Pairs driven
Pairs used
Air temp, runs used
(°F)
Average wind, runs
used (mph)
1
Bare, morning
1 to 10
5
5
46 to 48
2.4 to 3.3
2
LR-200
11 to 22
6
5
53 to 57
4.0 to 5.3
3
LR-300
23 to 33
5
5
59 to 61
3.9 to 5.0
4
Bare, afternoon
34 to 41
4
4
62
3.3 to 4.2
• Pair 9, LR-200 (runs 17 and 18): not used. The log marks both runs ok, but a windy spell had come up. Average
wind was 10.5 and 11.7 mph (limit 10), gusts reached 13.8 and 15.6 mph (limit 12.3), and crosswind was 7.1
and 6.7 mph (limit 5). Putting it back in would change little: the LR-300 share would go from 32% to 31%, and
the LR-200 loss from 12.5 to 12.6 miles.
• Run 28, LR-300: not used. Jerry braked for a pickup at about 45 mph. Run 29 repeated it straight away, as the
plan allows, so pair 14 is runs 27 and 29.
Figure 3. Wind at mid-course, with each pair shaded.
Figure 4. Drag area from each pair. Lines are the mean for each roof and bands are the 95% confidence interval. Both bare sets share
one mean.

--- page 5 of 5 ---
Padden Creek Vehicle Engineering. Coastdown test report, PC-25-031
Page 5
6. How far to trust it
• No drift over the day. From morning to afternoon the bare van changed by 0.09 ft² in CdA and 1.4 lbf in road
load at 65 mph. Both are well inside the scatter (± 0.59 ft² and ± 5.9 lbf), even though the air warmed from 46
to 62 °F.
• The choice of pairs changes little. Using only the morning or only the afternoon bare runs, the LR-300 share
stays at 31% to 33%. Miles lost stay at 12.1 to 12.8 for the LR-200 and 4.5 to 5.2 for the LR-300.
• The method changes little. We tried three other speed windows, and a second method that puts the wind and
road grade directly into the equation. The LR-300 share came out at 31% to 33% each time, and the LR-200 loss
at 12.4 to 12.7 miles.
• It is one van, one prototype and one day. The ± tells you how well this test repeats. It does not cover
differences between vans, or between the prototype and production racks. We suggest a short repeat on a
production LR-300 before you drop “tested as a prototype” from the sheet.
• Some driveline drag may be counted twice. The motor and gears turn in neutral, so the road load includes
some driveline drag that the 0.87 efficiency may also cover. If so, all three ranges are slightly low. An overlap of
5 lbf would add 2 to 3 miles to each range and half a mile or less to each loss.
• Crosswind is not corrected. The rack runs saw about 2 mph of crosswind and the bare runs about 1 mph. Pair
9, at about 7 mph, read only 0.4 ft² high, so at 2 mph the effect should be small.
7. How the miles lost change with conditions
These are calculated from the results above, changing one thing at a time. They were not tested separately.
At 65 mph unless noted
Range, bare (miles)
LR-200 loses (miles)
LR-300 loses (miles)
Reference
119
12.5
4.9
55 mph
149
14.4
5.8
70 mph
107
11.6
4.5
40 °F air, accessory load unchanged
110
11.4
4.5
90 °F air, accessory load unchanged
126
13.3
5.2
About 5,000 ft elevation (25.0 inHg)
132
13.4
5.3
Steady 10 mph headwind
96
10.7
4.1
Steady 10 mph tailwind
150
14.5
5.9
1,000 lb more load
115
11.6
4.5
500 lb less than tested
122
13.0
5.0
Heating or A/C drawing 2 kW more (example)
113
11.3
4.4
Cold weather also cuts what the battery can deliver. That is not in the 40 °F row because we have no data for it.
Across all these cases the LR-200 costs 11 to 15 miles and the LR-300 costs 4 to 6.
```

## PC-25-031\_coastdown\_workbook.xlsx

[Open the file](output/PC-25-031_coastdown_workbook.xlsx) · Excel workbook, 339 KB

**Sheet: Answers**

| E-Transit rack coastdowns: answers and guide to this workbook |   |   |   |
|---|---|---|---|
| Plan PC-25-031. Tested October 18, 2025. All numbers are live formulas, starting from the curve fit of each run (blue values on the Runs sheet). |   |   |   |
| 1. Does the LR-300 meet the target (half the LR-200 added drag area, or less)? |   |   |   |
|   | LR-200 | LR-300 | Target |
| Added drag area, CdA (ft²) | 2.6986 | 0.8698 | 1.3493 |
| ± 95% (ft²) | 0.2366 | 0.2463 |   |
| LR-300 as a share of LR-200 |   | 0.3223 | 0.5 |
| 95% range on that share |   | 24% to 40% |   |
| Target met? |   | Yes |   |
| 2. Miles of range lost at a steady 65 mph, rack empty |   |   |   |
|   | LR-200 | LR-300 | Bare van |
| Range at 65 mph (miles) | 106.729 | 114.353 | 119.223 |
| Range lost (miles) | 12.4935 | 4.8693 |   |
| ± 95% (miles) | 1.1979 | 1.4077 |   |
| Number to print (miles) | 12 | 5 |   |
| LR-200 works out at 12.49, so it rounds to 12. |   |   |   |
| Conditions behind the printed numbers |   |   |   |
| 2023 Ford E-Transit 350 cargo, medium roof, 68 kWh usable battery, full to empty |   |   |   |
| Steady 65 mph, level dry road, no wind, 68 °F, 29.00 inHg |   |   |   |
| Van at 6,420 lb before the rack (driver, operator and ballast on board). Rack empty, no ladders |   |   |   |
| 0.8 kW accessory load. Calculated from coastdown tests of one van, October 18, 2025 |   |   |   |
| Where things are |   |   |   |
| Sheet | What it holds |   |   |
| Inputs | Weights, inertia, limits, reference conditions, range inputs |   |   |
| Runs | All 41 runs: log, weather, limit checks, used or not and why, fitted F0 and F2 |   |   |
| Pairs | The 20 pairs: averaging, wind, temperature and air density corrections, CdA |   |   |
| Results | Plan section 7 results for each roof and rack, with ±, and the target test |   |   |
| Conditions | How the miles lost change with speed, weather, load and battery |   |   |
| Checks | Morning to afternoon drift, other choices of pairs and method, weight and crosswind checks |   |   |
| Run weather | How the weather records were averaged for each run |   |   |
| Fit check | Pick a run and see measured speed against the fitted curve |   |   |
| Traces / Weather log | Logger speeds and weather station data |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |
|---|---|---|---|
| Blue = entered from the test plan, run log, scale tickets or physical constants. Black = calculated. |   |   |   |
| Scale weights (driver, logger operator and ballast on board) |   |   |   |
| Roof | Gross weight | Unit | Source |
| Bare | 6420 | lb | Ticket W-20871 |
| LR-200 | 6580 | lb | Ticket W-20874 |
| LR-300 | 6520 | lb | Ticket W-20879 |
| Rotating parts |   |   |   |
| Item | Value | Unit | Source |
| Wheel and tire inertia, each | 1.85 | kg·m² | Run log, sheet 2 (PC-25-014) |
| Number of wheels | 4 |   | Run log, sheet 2 |
| Motor, gears, half shafts, at the wheels | 4.1 | kg·m² | Run log, sheet 2 (PC-25-014). Still turns in N |
| Tire rolling radius | 0.345 | m | Run log, sheet 2 |
| Equivalent mass of rotating parts | 213.007 | lb | Inertia ÷ radius². Added to scale weight |
| Limits for a good pair (plan section 5) |   |   |   |
| Item | Limit | Unit | Source |
| Average wind speed, maximum | 10 | mph | Plan section 5 |
| Peak gust, maximum | 12.3 | mph | Plan section 5 |
| Average crosswind component, maximum | 5 | mph | Plan section 5 |
| Air temperature, minimum | 41 | °F | Plan section 5 |
| Air temperature, maximum | 95 | °F | Plan section 5 |
| Coast must run down to | 15 | mph | Plan section 5 |
| Reference conditions and correction (plan section 6) |   |   |   |
| Item | Value | Unit | Source |
| Reference temperature | 68 | °F | Plan section 6 |
| Reference pressure | 29 | inHg | Plan section 6 |
| F0 temperature coefficient | 0.0086 | per °C | Plan section 6 |
| Reference air density, dry | 1.167 | kg/m³ | Pressure ÷ (gas constant × absolute temperature) |
| Range inputs (plan section 7) |   |   |   |
| Item | Value | Unit | Source |
| Usable battery energy | 68 | kWh | Ford, 2023 model year |
| Battery-to-wheels efficiency, steady 55 to 70 mph | 0.87 |   | Dyno work on this van, PC-25-014, June 2025 |
| Accessory load | 0.8 | kW | Same |
| Target: LR-300 added CdA as a share of LR-200 added CdA, maximum | 0.5 |   | Plan section 1 |
| Constants |   |   |   |
| Item | Value | Unit | Source |
| Pound mass | 0.4536 | kg per lb | Standard value |
| Pound force | 4.4482 | N per lbf | Standard value |
| Mile per hour | 0.447 | m/s per mph | Standard value |
| Inch of mercury | 3386.39 | Pa per inHg | Standard value |
| Gas constant, dry air | 287.05 | J/(kg·K) | Standard value |
| Square foot | 0.0929 | m² per ft² | Standard value |
| Standard gravity | 9.8066 | m/s² | Standard value |
| Force per (lb × mph/s) | 0.0456 | lbf | Turns fitted slowing (mph per second) into pounds of force |
| Battery energy per lbf of road load | 2.2857 | Wh/mi per lbf | Road load × 1 mile ÷ efficiency |

**Sheet: Runs**

| Runs: all 41, with limit checks and fitted road load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per run in the order driven. Shaded rows are not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From the run log |   |   |   |   |   |   |   | From the logger |   |   |   |   | Weather over the coast |   |   |
| Run | Pair | Set | Roof | Dir | Time into N | Log: OK? | Log: notes | Brake switch on (samples) | Lowest speed (mph) | Fit start, 70 mph | Fit end, 15 mph | Coast time (s) | Avg wind (mph) | Peak gust (mph) | Avg crosswind (mph) |
| 1 | 1 | 1 | Bare | N | 08:12 | ok | Warmed up 30 min at 55-60 before first run | 0 | 9.86 | 08:12 | 08:14 | 115 | 2.4638 | 3.2 | -0.7928 |
| 2 | 1 | 1 | Bare | S | 08:16 | ok |   | 0 | 10.4 | 08:16 | 08:18 | 116 | 3.0424 | 3.7 | -1.3691 |
| 3 | 2 | 1 | Bare | N | 08:21 | ok |   | 0 | 11.24 | 08:21 | 08:23 | 116.4 | 2.4684 | 3.2 | -1.0451 |
| 4 | 2 | 1 | Bare | S | 08:25 | ok |   | 0 | 10.56 | 08:25 | 08:27 | 115.8 | 2.7472 | 3.5 | -1.4111 |
| 5 | 3 | 1 | Bare | N | 08:30 | ok |   | 0 | 9.79 | 08:30 | 08:32 | 118.2 | 2.4039 | 3.1 | -1.0697 |
| 6 | 3 | 1 | Bare | S | 08:34 | ok |   | 0 | 11.43 | 08:34 | 08:36 | 118.6 | 2.7752 | 4.2 | -1.0533 |
| 7 | 4 | 1 | Bare | N | 08:38 | ok |   | 0 | 10.18 | 08:38 | 08:40 | 116 | 2.9752 | 3.8 | -0.9334 |
| 8 | 4 | 1 | Bare | S | 08:43 | ok |   | 0 | 10.76 | 08:43 | 08:45 | 118.4 | 3.0296 | 3.6 | -1.0779 |
| 9 | 5 | 1 | Bare | N | 08:47 | ok |   | 0 | 9.35 | 08:47 | 08:49 | 114.4 | 3.3322 | 4.3 | -0.7443 |
| 10 | 5 | 1 | Bare | S | 08:51 | ok |   | 0 | 11.32 | 08:51 | 08:53 | 119.2 | 3.296 | 4.3 | -0.7129 |
| 11 | 6 | 2 | LR-200 | N | 10:14 | ok | LR-200 on. 15 mi warm-up after the swap | 0 | 11.35 | 10:14 | 10:16 | 108.8 | 4.0721 | 5.1 | -1.7015 |
| 12 | 6 | 2 | LR-200 | S | 10:18 | ok |   | 0 | 10.9 | 10:19 | 10:20 | 116.6 | 4.5523 | 5.8 | -2.1989 |
| 13 | 7 | 2 | LR-200 | N | 10:22 | ok |   | 0 | 10.34 | 10:22 | 10:24 | 109.8 | 4.2393 | 5.4 | -2.0946 |
| 14 | 7 | 2 | LR-200 | S | 10:26 | ok |   | 0 | 11.04 | 10:26 | 10:28 | 118.4 | 4.1265 | 4.9 | -2.2848 |
| 15 | 8 | 2 | LR-200 | N | 10:31 | ok |   | 0 | 11.48 | 10:31 | 10:33 | 109.4 | 4.0314 | 5.3 | -2.1475 |
| 16 | 8 | 2 | LR-200 | S | 10:35 | ok | Breeze coming up | 0 | 10.05 | 10:35 | 10:37 | 117.8 | 4.28 | 5.3 | -2.3215 |
| 17 | 9 | 2 | LR-200 | N | 10:40 | ok | Windy, grass laying over on the shoulder | 0 | 9.9 | 10:40 | 10:42 | 98.6 | 10.4834 | 13.8 | -7.1039 |
| 18 | 9 | 2 | LR-200 | S | 10:44 | ok | Still windy. Waited for it to lay down before going again | 0 | 10.02 | 10:44 | 10:46 | 131 | 11.6913 | 15.6 | -6.6635 |
| 19 | 10 | 2 | LR-200 | N | 11:18 | ok |   | 0 | 11.47 | 11:18 | 11:20 | 107.8 | 5.3 | 6.7 | -2.7329 |
| 20 | 10 | 2 | LR-200 | S | 11:22 | ok |   | 0 | 11.23 | 11:22 | 11:24 | 119 | 4.6306 | 6.1 | -2.225 |
| 21 | 11 | 2 | LR-200 | N | 11:26 | ok |   | 0 | 10.63 | 11:26 | 11:28 | 111 | 4.2 | 5.3 | -2.6853 |
| 22 | 11 | 2 | LR-200 | S | 11:30 | ok |   | 0 | 9.69 | 11:30 | 11:32 | 119.6 | 5.1962 | 6.5 | -3.1402 |
| 23 | 12 | 3 | LR-300 | N | 12:31 | ok | LR-200 off, LR-300 on. 15 mi warm-up | 0 | 10.11 | 12:31 | 12:33 | 114.2 | 4.9525 | 5.9 | -2.0945 |
| 24 | 12 | 3 | LR-300 | S | 12:35 | ok |   | 0 | 9.49 | 12:35 | 12:37 | 124.8 | 4.4603 | 5.5 | -1.8732 |
| 25 | 13 | 3 | LR-300 | N | 12:39 | ok |   | 0 | 10.28 | 12:39 | 12:41 | 114.4 | 4.8916 | 6 | -1.8671 |
| 26 | 13 | 3 | LR-300 | S | 12:43 | ok |   | 0 | 9.88 | 12:43 | 12:45 | 125.6 | 4.1959 | 6.4 | -1.9064 |
| 27 | 14 | 3 | LR-300 | N | 12:48 | ok |   | 0 | 11.44 | 12:48 | 12:50 | 116 | 4.0924 | 5.2 | -1.7713 |
| 28 | 14 | 3 | LR-300 | S | 12:52 | NO | Pickup pulled out at the farm gate, Jerry braked at about 45. No good, run again | 22 | 20.64 | 12:52 |   |   | 4.3929 | 6.2 | -1.5755 |
| 29 | 14 | 3 | LR-300 | S | 12:55 | ok | Repeat of run 28 | 0 | 9.55 | 12:55 | 12:57 | 125 | 4.364 | 5.7 | -2.2367 |
| 30 | 15 | 3 | LR-300 | N | 12:59 | ok |   | 0 | 9.44 | 12:59 | 13:01 | 115.2 | 4.6354 | 5.9 | -2.7216 |
| 31 | 15 | 3 | LR-300 | S | 13:03 | ok |   | 0 | 11.11 | 13:03 | 13:05 | 121.8 | 3.8691 | 5 | -2.2081 |
| 32 | 16 | 3 | LR-300 | N | 13:08 | ok |   | 0 | 10.51 | 13:08 | 13:10 | 118 | 3.8803 | 5.2 | -2.1791 |
| 33 | 16 | 3 | LR-300 | S | 13:12 | ok |   | 0 | 9.94 | 13:12 | 13:14 | 124.6 | 4.3714 | 5.6 | -2.2031 |
| 34 | 17 | 4 | Bare | N | 14:24 | ok | Bare again. 15 mi warm-up | 0 | 9.67 | 14:24 | 14:26 | 119.4 | 3.9087 | 5.7 | -0.7458 |
| 35 | 17 | 4 | Bare | S | 14:28 | ok |   | 0 | 11.15 | 14:29 | 14:31 | 129.2 | 3.8384 | 4.7 | -0.9359 |
| 36 | 18 | 4 | Bare | N | 14:33 | ok |   | 0 | 9.67 | 14:33 | 14:35 | 117.2 | 3.9892 | 5.1 | -0.5212 |
| 37 | 18 | 4 | Bare | S | 14:37 | ok |   | 0 | 10.06 | 14:37 | 14:39 | 125.4 | 3.3144 | 4.4 | -0.92 |
| 38 | 19 | 4 | Bare | N | 14:41 | ok |   | 0 | 10.43 | 14:41 | 14:43 | 121.6 | 3.3697 | 4.5 | -1.2232 |
| 39 | 19 | 4 | Bare | S | 14:45 | ok |   | 0 | 11.24 | 14:45 | 14:47 | 127.2 | 4.0371 | 5 | -1.314 |
| 40 | 20 | 4 | Bare | N | 14:49 | ok |   | 0 | 11.12 | 14:49 | 14:51 | 119.4 | 4.1809 | 5.2 | -1.8557 |
| 41 | 20 | 4 | Bare | S | 14:53 | ok |   | 0 | 9.94 | 14:54 | 14:56 | 125.6 | 3.4172 | 4.7 | -1.4784 |
| The fit: speed against time from 70 to 15 mph is matched by least squares to the exact solution of dv/dt = −(a0 + a2·v²), all 5 Hz samples, done in Python (scipy). a0, a2 and the start speed are pasted in blue; everything after them is a live formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run 28 is not fitted: the brake was applied at about 45 mph. It was repeated straight away as run 29, which the plan allows, so pair 14 is runs 27 and 29. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pairs**

| Pairs: averaged and corrected to reference conditions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per north/south pair. Shaded row is not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair |   |   |   |   |   | Average of the two runs, wind removed |   |   |   |   | Correction factors |   |   |   | At reference conditions |
| Pair | Set | Roof | North run | South run | Used in results | Mean F0 as run (lbf) | Mean F2 as run (lbf/mph²) | Mean w² (mph²) | Wind left in F0: F2·w² (lbf) | F0 less wind (lbf) | Air temp (°F) | Pressure (inHg) | F0 temperature factor | Air density (kg/m³) | F0 at reference (lbf) |
| 1 | 1 | Bare | 1 | 2 | Yes | 73.8041 | 0.0441 | 6.3913 | 0.2822 | 73.5219 | 45.8002 | 28.8447 | 0.8939 | 1.2118 | 65.7238 |
| 2 | 1 | Bare | 3 | 4 | Yes | 73.0023 | 0.0442 | 5.2669 | 0.2328 | 72.7695 | 46.2 | 28.8493 | 0.8958 | 1.211 | 65.1902 |
| 3 | 1 | Bare | 5 | 6 | Yes | 71.2207 | 0.0436 | 5.6088 | 0.2444 | 70.9763 | 46.6011 | 28.85 | 0.8978 | 1.2101 | 63.7198 |
| 4 | 1 | Bare | 7 | 8 | Yes | 72.5935 | 0.0434 | 7.9743 | 0.3459 | 72.2476 | 47.1726 | 28.8525 | 0.9005 | 1.2088 | 65.0583 |
| 5 | 1 | Bare | 9 | 10 | Yes | 73.0443 | 0.0437 | 10.426 | 0.4554 | 72.5889 | 47.6395 | 28.85 | 0.9027 | 1.2076 | 65.5276 |
| 6 | 2 | LR-200 | 11 | 12 | Yes | 73.4819 | 0.0497 | 14.7673 | 0.7335 | 72.7485 | 52.907 | 28.8525 | 0.9279 | 1.1953 | 67.5025 |
| 7 | 2 | LR-200 | 13 | 14 | Yes | 71.7486 | 0.0499 | 12.6666 | 0.6319 | 71.1167 | 53.3955 | 28.8553 | 0.9302 | 1.1943 | 66.1544 |
| 8 | 2 | LR-200 | 15 | 16 | Yes | 72.1538 | 0.0501 | 12.2596 | 0.6143 | 71.5395 | 53.8781 | 28.8485 | 0.9325 | 1.1929 | 66.7126 |
| 9 | 2 | LR-200 | 17 | 18 | No | 72.4245 | 0.0509 | 75.7051 | 3.8533 | 68.5712 | 54.1818 | 28.845 | 0.934 | 1.192 | 64.0441 |
| 10 | 2 | LR-200 | 19 | 20 | Yes | 71.979 | 0.0504 | 18.4752 | 0.9308 | 71.0482 | 56.0705 | 28.83 | 0.943 | 1.187 | 66.9987 |
| 11 | 2 | LR-200 | 21 | 22 | Yes | 70.8043 | 0.0495 | 13.744 | 0.681 | 70.1233 | 56.461 | 28.8323 | 0.9449 | 1.1862 | 66.2574 |
| 12 | 3 | LR-300 | 23 | 24 | Yes | 70.7351 | 0.045 | 18.2604 | 0.8224 | 69.9127 | 59.1019 | 28.81 | 0.9575 | 1.1793 | 66.9405 |
| 13 | 3 | LR-300 | 25 | 26 | Yes | 70.9359 | 0.0446 | 17.1872 | 0.7661 | 70.1698 | 59.4405 | 28.8077 | 0.9591 | 1.1784 | 67.3002 |
| 14 | 3 | LR-300 | 27 | 29 | Yes | 69.4887 | 0.0449 | 13.7881 | 0.6187 | 68.8699 | 59.8564 | 28.8026 | 0.9611 | 1.1773 | 66.1903 |
| 15 | 3 | LR-300 | 30 | 31 | Yes | 71.1056 | 0.0454 | 12.0592 | 0.548 | 70.5576 | 60.126 | 28.8 | 0.9624 | 1.1766 | 67.9032 |
| 16 | 3 | LR-300 | 32 | 33 | Yes | 69.5028 | 0.0443 | 12.2626 | 0.5436 | 68.9592 | 60.4197 | 28.8 | 0.9638 | 1.1759 | 66.4617 |
| 17 | 4 | Bare | 34 | 35 | Yes | 67.7037 | 0.0419 | 14.2812 | 0.5985 | 67.1052 | 62.1637 | 28.78 | 0.9721 | 1.1711 | 65.234 |
| 18 | 4 | Bare | 36 | 37 | Yes | 68.3684 | 0.0437 | 12.8275 | 0.5604 | 67.8081 | 62.2 | 28.7774 | 0.9723 | 1.171 | 65.929 |
| 19 | 4 | Bare | 38 | 39 | Yes | 67.8138 | 0.0419 | 12.1947 | 0.5113 | 67.3025 | 62.1212 | 28.7776 | 0.9719 | 1.1711 | 65.4122 |
| 20 | 4 | Bare | 40 | 41 | Yes | 68.1749 | 0.0429 | 11.7572 | 0.5042 | 67.6707 | 62.0771 | 28.7725 | 0.9717 | 1.171 | 65.7557 |
| Averaging a north run with a south run cancels the 0.1% road grade and the first-order push of the wind. What is left of the wind, F2·w², is then taken out of F0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Results**

| Results at reference conditions: 68 °F, 29.00 inHg, dry air, level road, no wind |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Mean of good pairs for each roof. ± is the 95% confidence interval from pair-to-pair scatter. |   |   |   |   |   |   |   |   |   |
| 1. Each roof |   |   |   |   |   |   |   |   |   |
|   | Bare | ± 95% | LR-200 | ± 95% | LR-300 | ± 95% | SE Bare | SE LR-200 | SE LR-300 |
| Good pairs | 9 |   | 5 |   | 5 |   |   |   |   |
| t value for 95% | 2.306 |   | 2.7764 |   | 2.7764 |   |   |   |   |
| F0 (lbf) | 65.2834 | 0.5023 | 66.7251 | 0.6868 | 66.9592 | 0.8436 | 0.2178 | 0.2474 | 0.3038 |
| F2 (lbf/mph²) | 0.0423 | 0.0004 | 0.0489 | 0.0005 | 0.0445 | 0.0005 | 0.0002 | 0.0002 | 0.0002 |
| CdA (ft²) | 17.3827 | 0.1826 | 20.0812 | 0.2019 | 18.2524 | 0.2141 | 0.0792 | 0.0727 | 0.0771 |
| CdA (m²) | 1.6149 | 0.017 | 1.8656 | 0.0188 | 1.6957 | 0.0199 | 0.0074 | 0.0068 | 0.0072 |
| Road load at 55 mph (lbf) | 193.35 | 1.6601 | 214.673 | 1.6516 | 201.434 | 2.1887 | 0.7199 | 0.5949 | 0.7883 |
| Road load at 65 mph (lbf) | 244.153 | 2.1799 | 273.363 | 2.202 | 254.779 | 2.7906 | 0.9453 | 0.7931 | 1.0051 |
| Road load at 70 mph (lbf) | 272.73 | 2.4749 | 306.377 | 2.5196 | 284.785 | 3.1333 | 1.0732 | 0.9075 | 1.1285 |
| Battery energy at 55 mph (Wh/mi) | 456.479 | 3.7944 | 505.218 | 3.775 | 474.956 | 5.0027 | 1.6455 | 1.3596 | 1.8018 |
| Battery energy at 65 mph (Wh/mi) | 570.361 | 4.9825 | 637.126 | 5.0331 | 594.648 | 6.3785 | 2.1607 | 1.8128 | 2.2974 |
| Battery energy at 70 mph (Wh/mi) | 634.799 | 5.6568 | 711.705 | 5.7589 | 662.354 | 7.1618 | 2.4531 | 2.0742 | 2.5795 |
| Range at 55 mph (miles) | 148.966 | 1.2383 | 134.595 | 1.0057 | 143.171 | 1.508 | 0.537 | 0.3622 | 0.5431 |
| Range at 65 mph (miles) | 119.223 | 1.0415 | 106.729 | 0.8431 | 114.353 | 1.2266 | 0.4516 | 0.3037 | 0.4418 |
| Range at 70 mph (miles) | 107.121 | 0.9546 | 95.5453 | 0.7731 | 102.664 | 1.1101 | 0.4139 | 0.2785 | 0.3998 |
| Power at the wheels at 65 mph (hp) | 42.3199 |   | 47.383 |   | 44.1616 |   |   |   |   |
| 2. What each rack adds over the bare van |   |   |   |   |   |   |   |   |   |
|   | LR-200 | ± 95% | LR-300 | ± 95% | LR-200 less LR-300 | ± 95% | df LR-200 | df LR-300 | df difference |
| Added CdA (ft²) | 2.6986 | 0.2366 | 0.8698 | 0.2463 | 1.8288 | 0.2507 | 11 | 10 | 7 |
| Added CdA (m²) | 0.2507 | 0.022 | 0.0808 | 0.0229 | 0.1699 | 0.0233 | 11 | 10 | 7 |
| Added F0 (lbf) | 1.4417 | 0.7456 | 1.6758 | 0.8621 | -0.2341 | 0.9265 | 9 | 8 | 7 |
| Added road load at 55 mph (lbf) | 21.3234 | 2.0554 | 8.0837 | 2.415 | 13.2397 | 2.3352 | 11 | 9 | 7 |
| Added road load at 65 mph (lbf) | 29.2104 | 2.7159 | 10.6257 | 3.0744 | 18.5847 | 3.0275 | 11 | 10 | 7 |
| Added road load at 70 mph (lbf) | 33.6468 | 3.0934 | 12.0556 | 3.4701 | 21.5912 | 3.4243 | 11 | 10 | 7 |
| Added energy at 55 mph (Wh/mi) | 48.7383 | 4.698 | 18.4767 | 5.5199 | 30.2616 | 5.3376 | 11 | 9 | 7 |
| Added energy at 65 mph (Wh/mi) | 66.7653 | 6.2077 | 24.2868 | 7.0271 | 42.4785 | 6.9199 | 11 | 10 | 7 |
| Added energy at 70 mph (Wh/mi) | 76.9055 | 7.0705 | 27.5551 | 7.9314 | 49.3505 | 7.8269 | 11 | 10 | 7 |
| Range lost at 55 mph (miles) | 14.3708 | 1.4256 | 5.7951 | 1.7018 | 8.5757 | 1.5975 | 11 | 10 | 6 |
| Range lost at 65 mph (miles) | 12.4935 | 1.1979 | 4.8693 | 1.4077 | 7.6242 | 1.2677 | 11 | 10 | 7 |
| Range lost at 70 mph (miles) | 11.5753 | 1.098 | 4.4564 | 1.2823 | 7.1189 | 1.1521 | 11 | 10 | 7 |
| Range lost at 65 mph, share of bare-van range | 0.1048 |   | 0.0408 |   | 0.0639 |   |   |   |   |
| 3. The target: LR-300 adds no more than half the CdA the LR-200 adds |   |   |   |   |   |   |   |   |   |
|   | Value | ± 95% | Low end | High end |   |   |   |   |   |
| LR-300 added CdA ÷ LR-200 added CdA | 0.3223 | 0.08 | 0.2423 | 0.4023 |   |   |   |   |   |
| Half of LR-200 added CdA, less LR-300 added CdA (ft²) | 0.4795 | 0.2095 | 0.2701 | 0.689 |   |   |   |   |   |
| Target met? | Yes |   |   |   |   |   |   |   |   |
| SE = standard error of the mean. df = degrees of freedom for a difference of two means (Welch), rounded down. |   |   |   |   |   |   |   |   |   |
| The ± covers repeatability on this van on this day. It does not cover the battery, efficiency and accessory inputs, which the plan fixes; see Conditions for how much each matters. |   |   |   |   |   |   |   |   |   |
| The LR-300 and LR-200 differences share the same bare-van mean, and the ratio ± allows for that. |   |   |   |   |   |   |   |   |   |

**Sheet: Conditions**

| How the miles lost move when conditions change |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row changes one thing from the reference case. Calculated from the measured F0 and F2, not separately tested. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Speed (mph) | Air temp (°F) | Pressure (inHg) | Headwind (mph) | Added load (lb) | Accessory (kW) | Battery (kWh) | Efficiency | F0 factor, temperature | Density ratio | Range bare (mi) | Range LR-200 (mi) | Range LR-300 (mi) | Lost LR-200 (mi) | Lost LR-300 (mi) |
| Reference: steady 65 mph | 65 | 68 | 29 | 0 | 0 | 0.8 | 68 | 0.87 | 1 | 1 | 119.223 | 106.729 | 114.353 | 12.4935 | 4.8693 |
| 55 mph | 55 | 68 | 29 | 0 | 0 | 0.8 | 68 | 0.87 | 1 | 1 | 148.966 | 134.595 | 143.171 | 14.3708 | 5.7951 |
| 70 mph | 70 | 68 | 29 | 0 | 0 | 0.8 | 68 | 0.87 | 1 | 1 | 107.121 | 95.5453 | 102.664 | 11.5753 | 4.4564 |
| 40 °F air, same accessory load | 65 | 40 | 29 | 0 | 0 | 0.8 | 68 | 0.87 | 1.1544 | 1.056 | 110.333 | 98.96 | 105.863 | 11.3731 | 4.4702 |
| 90 °F air, same accessory load | 65 | 90 | 29 | 0 | 0 | 0.8 | 68 | 0.87 | 0.9049 | 0.96 | 125.971 | 112.636 | 120.801 | 13.3358 | 5.1703 |
| Higher ground: 25.0 inHg, about 5,000 ft | 65 | 68 | 25 | 0 | 0 | 0.8 | 68 | 0.87 | 1 | 0.8621 | 132.304 | 118.885 | 127 | 13.4184 | 5.304 |
| Steady 10 mph headwind | 65 | 68 | 29 | 10 | 0 | 0.8 | 68 | 0.87 | 1 | 1 | 96.34 | 85.6822 | 92.2786 | 10.6578 | 4.0614 |
| Steady 10 mph tailwind | 65 | 68 | 29 | -10 | 0 | 0.8 | 68 | 0.87 | 1 | 1 | 149.7 | 135.194 | 143.849 | 14.5058 | 5.8512 |
| 1,000 lb more load | 65 | 68 | 29 | 0 | 1000 | 0.8 | 68 | 0.87 | 1 | 1 | 114.555 | 102.983 | 110.011 | 11.5718 | 4.5438 |
| 500 lb less than tested | 65 | 68 | 29 | 0 | -500 | 0.8 | 68 | 0.87 | 1 | 1 | 121.703 | 108.707 | 116.656 | 12.9959 | 5.0466 |
| Heating or A/C drawing 2 kW more | 65 | 68 | 29 | 0 | 0 | 2.8 | 68 | 0.87 | 1 | 1 | 113.12 | 101.812 | 108.728 | 11.3079 | 4.3928 |
| Battery down to 60 kWh | 65 | 68 | 29 | 0 | 0 | 0.8 | 60 | 0.87 | 1 | 1 | 105.197 | 94.1729 | 100.9 | 11.0237 | 4.2965 |
| Efficiency 0.85, not 0.87 | 65 | 68 | 29 | 0 | 0 | 0.8 | 68 | 0.85 | 1 | 1 | 116.54 | 104.322 | 111.778 | 12.2178 | 4.762 |
| 40 °F and heating drawing 2 kW more | 65 | 40 | 29 | 0 | 0 | 2.8 | 68 | 0.87 | 1.1544 | 1.056 | 105.087 | 94.7186 | 101.024 | 10.368 | 4.063 |
| Yellow = the input changed from reference. Load is assumed to change F0 in proportion to weight. Cold also cuts usable battery energy; that is not included because we have no data for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 2 kW extra for heating or A/C is an illustration, not a measurement on this van. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ladders on the rack are not covered by any row. Neither rack was tested loaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Checks**

| Checks on the result |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 1. Drift over the day: bare van morning (set 1) against afternoon (set 4) |   |   |   |   |   |   |
|   | Set 1 morning | Set 4 afternoon | Change | ± 95% | Inside ±? |   |
| F0 (lbf) | 65.0439 | 65.5827 | 0.5388 | 0.9909 | Yes |   |
| CdA (ft²) | 17.3439 | 17.4312 | 0.0873 | 0.5874 | Yes |   |
| Road load at 65 mph (lbf) | 243.514 | 244.951 | 1.437 | 5.9055 | Yes |   |
| 2. Does the choice of pairs matter? |   |   |   |   |   |   |
| Pairs used | Added CdA LR-200 (ft²) | Added CdA LR-300 (ft²) | Ratio | Lost at 65 mph LR-200 (mi) | Lost at 65 mph LR-300 (mi) | Comment |
| As reported | 2.6986 | 0.8698 | 0.3223 | 12.4935 | 4.8693 |   |
| Windy pair 9 put back in | 2.7618 | 0.8698 | 0.3149 | 12.5714 | 4.8693 | Not valid under the plan. Shown for size only |
| Bare van from set 1 only | 2.7374 | 0.9086 | 0.3319 | 12.7994 | 5.1753 |   |
| Bare van from set 4 only | 2.6501 | 0.8213 | 0.3099 | 12.1133 | 4.4891 |   |
| Without pair 10 (first after the 31 min wind hold) | 2.6343 | 0.8698 | 0.3302 | 12.2134 | 4.8693 | Tires could have cooled while parked. No sign that they did |
| 3. Does the method matter? (good pairs only; worked separately in Python, values pasted) |   |   |   |   |   |   |
| Method | Added CdA LR-200 (ft²) | Added CdA LR-300 (ft²) | Ratio | Lost at 65 mph LR-200 (mi) | Lost at 65 mph LR-300 (mi) | Comment |
| Fit window 65 to 20 mph | 2.7205 | 0.8611 | 0.3165 | 12.509 | 4.8359 |   |
| Fit window 70 to 25 mph | 2.7908 | 0.8667 | 0.3105 | 12.6427 | 4.8338 |   |
| Fit window 60 to 15 mph | 2.6507 | 0.8705 | 0.3284 | 12.3641 | 4.8779 |   |
| Both runs of a pair fitted together, with grade and minute-by-minute wind in the equation | 2.751 | 0.9108 | 0.3311 | 12.7311 | 4.8627 | Grade comes out at 0.10% down to the north. The plan says about 0.1% |
| 4. Do the scale weights explain the change in F0? |   |   |   |   |   |   |
|   | LR-200 | LR-300 |   |   |   |   |
| Added weight on the scale (lb) | 160 | 100 |   |   |   |   |
| Catalog rack weight (lb) | 158 | 104 |   |   |   |   |
| F0 rise expected from added weight (lbf) | 1.627 | 1.0169 |   |   |   |   |
| F0 rise measured (lbf) | 1.4417 | 1.6758 |   |   |   |   |
| ± 95% on the measured rise (lbf) | 0.7456 | 0.8621 |   |   |   |   |
| 5. Crosswind |   |   |   |   |   |   |
| Average crosswind over good runs (mph) | Bare | LR-200 | LR-300 |   |   |   |
| Size, either side | 1.0669 | 2.3532 | 2.1061 |   |   |   |
| The rack sets saw about 1 mph more crosswind than the bare sets. The plan makes no correction. Even pair 9, at about 7 mph crosswind, gives a CdA only 0.4 ft² above the good LR-200 pairs, so at 2 mph the effect is small. |   |   |   |   |   |   |

**Sheet: Run weather**

| Weather averaged over each coast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One-minute records are stamped at the END of the minute. Averages are weighted by the seconds of each minute that fall inside the 70 to 15 mph coast. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Coast start (s of day) | Coast end (s of day) | First minute (row in log) | Seconds in minute 1 | Seconds in minute 2 | Seconds in minute 3 | Seconds in minute 4 | Minutes touched | Avg wind (mph) | Peak gust (mph) | Avg crosswind (mph) | Avg wind from north (mph) | Air temp (°F) | Pressure (inHg) |
| 1 | 29543.4 | 29658.4 | 33 | 36.6 | 60 | 18.4 | 0 | 3 | 2.4638 | 3.2 | -0.7928 | 2.3294 | 45.7522 | 28.8484 |
| 2 | 29809.2 | 29925.2 | 37 | 10.8 | 60 | 45.2 | 0 | 3 | 3.0424 | 3.7 | -1.3691 | 2.7123 | 45.8483 | 28.8409 |
| 3 | 30080.2 | 30196.6 | 42 | 39.8 | 60 | 16.6 | 0 | 3 | 2.4684 | 3.2 | -1.0451 | 2.2352 | 46.1 | 28.8486 |
| 4 | 30338.2 | 30454 | 46 | 21.8 | 60 | 34 | 0 | 3 | 2.7472 | 3.5 | -1.4111 | 2.3532 | 46.3 | 28.85 |
| 5 | 30604.6 | 30722.8 | 51 | 55.4 | 60 | 2.8 | 0 | 3 | 2.4039 | 3.1 | -1.0697 | 2.1526 | 46.4531 | 28.85 |
| 6 | 30869.8 | 30988.4 | 55 | 30.2 | 60 | 28.4 | 0 | 3 | 2.7752 | 4.2 | -1.0533 | 2.5659 | 46.7491 | 28.85 |
| 7 | 31126.4 | 31242.4 | 59 | 13.6 | 60 | 42.4 | 0 | 3 | 2.9752 | 3.8 | -0.9334 | 2.8245 | 47.0648 | 28.85 |
| 8 | 31405 | 31523.4 | 64 | 35 | 60 | 23.4 | 0 | 3 | 3.0296 | 3.6 | -1.0779 | 2.8233 | 47.2804 | 28.8551 |
| 9 | 31661.6 | 31776 | 68 | 18.4 | 60 | 36 | 0 | 3 | 3.3322 | 4.3 | -0.7443 | 3.2411 | 47.579 | 28.85 |
| 10 | 31919 | 32038.2 | 72 | 1 | 60 | 58.2 | 0 | 3 | 3.296 | 4.3 | -0.7129 | 3.2168 | 47.7 | 28.85 |
| 11 | 36883.2 | 36992 | 155 | 16.8 | 60 | 32 | 0 | 3 | 4.0721 | 5.1 | -1.7015 | 3.6975 | 52.814 | 28.85 |
| 12 | 37140.8 | 37257.4 | 160 | 59.2 | 57.4 | 0 | 0 | 2 | 4.5523 | 5.8 | -2.1989 | 3.9828 | 53 | 28.8551 |
| 13 | 37377.2 | 37487 | 163 | 2.8 | 60 | 47 | 0 | 3 | 4.2393 | 5.4 | -2.0946 | 3.6792 | 53.3521 | 28.8555 |
| 14 | 37614.6 | 37733 | 167 | 5.4 | 60 | 53 | 0 | 3 | 4.1265 | 4.9 | -2.2848 | 3.4346 | 53.4389 | 28.8551 |
| 15 | 37887.8 | 37997.2 | 172 | 32.2 | 60 | 17.2 | 0 | 3 | 4.0314 | 5.3 | -2.1475 | 3.4084 | 53.7157 | 28.8471 |
| 16 | 38156.6 | 38274.4 | 176 | 3.4 | 60 | 54.4 | 0 | 3 | 4.28 | 5.3 | -2.3215 | 3.5919 | 54.0404 | 28.85 |
| 17 | 38439.2 | 38537.8 | 181 | 20.8 | 60 | 17.8 | 0 | 3 | 10.4834 | 13.8 | -7.1039 | 7.7 | 54.1 | 28.85 |
| 18 | 38687.8 | 38818.8 | 185 | 12.2 | 60 | 58.8 | 0 | 3 | 11.6913 | 15.6 | -6.6635 | 9.5979 | 54.2635 | 28.84 |
| 19 | 40692.2 | 40800 | 219 | 47.8 | 60 | 0 | 0 | 2 | 5.3 | 6.7 | -2.7329 | 4.5297 | 56.0113 | 28.83 |
| 20 | 40956.4 | 41075.4 | 223 | 23.6 | 60 | 35.4 | 0 | 3 | 4.6306 | 6.1 | -2.225 | 4.0537 | 56.1297 | 28.83 |
| 21 | 41200.4 | 41311.4 | 227 | 19.6 | 60 | 31.4 | 0 | 3 | 4.2 | 5.3 | -2.6853 | 3.2255 | 56.3258 | 28.83 |
| 22 | 41455.4 | 41575 | 231 | 4.6 | 60 | 55 | 0 | 3 | 5.1962 | 6.5 | -3.1402 | 4.1333 | 56.5962 | 28.8346 |
| 23 | 45068 | 45182.2 | 292 | 52 | 60 | 2.2 | 0 | 3 | 4.9525 | 5.9 | -2.0945 | 4.4878 | 59.0039 | 28.81 |
| 24 | 45332.8 | 45457.6 | 296 | 27.2 | 60 | 37.6 | 0 | 3 | 4.4603 | 5.5 | -1.8732 | 4.0473 | 59.2 | 28.81 |
| 25 | 45592.4 | 45706.8 | 300 | 7.6 | 60 | 46.8 | 0 | 3 | 4.8916 | 6 | -1.8671 | 4.5194 | 59.3818 | 28.81 |
| 26 | 45833.4 | 45959 | 304 | 6.6 | 60 | 59 | 0 | 3 | 4.1959 | 6.4 | -1.9064 | 3.7349 | 59.4992 | 28.8053 |
| 27 | 46100.2 | 46216.2 | 309 | 39.8 | 60 | 16.2 | 0 | 3 | 4.0924 | 5.2 | -1.7713 | 3.6891 | 59.7 | 28.8052 |
| 28 | 46365 | 46407 | 313 | 15 | 27 | 0 | 0 | 2 | 4.3929 | 6.2 | -1.5755 | 4.0992 | 59.8 | 28.8036 |
| 29 | 46508 | 46633 | 316 | 52 | 60 | 13 | 0 | 3 | 4.364 | 5.7 | -2.2367 | 3.7372 | 60.0128 | 28.8 |
| 30 | 46778.4 | 46893.6 | 320 | 21.6 | 60 | 33.6 | 0 | 3 | 4.6354 | 5.9 | -2.7216 | 3.7449 | 60.0521 | 28.8 |
| 31 | 47015.8 | 47137.6 | 324 | 24.2 | 60 | 37.6 | 0 | 3 | 3.8691 | 5 | -2.2081 | 3.1771 | 60.2 | 28.8 |
| 32 | 47285.6 | 47403.6 | 329 | 54.4 | 60 | 3.6 | 0 | 3 | 3.8803 | 5.2 | -2.1791 | 3.2089 | 60.3125 | 28.8 |
| 33 | 47546.6 | 47671.2 | 333 | 33.4 | 60 | 31.2 | 0 | 3 | 4.3714 | 5.6 | -2.2031 | 3.772 | 60.5268 | 28.8 |
| 34 | 51873.2 | 51992.6 | 405 | 26.8 | 60 | 32.6 | 0 | 3 | 3.9087 | 5.7 | -0.7458 | 3.8369 | 62.1273 | 28.78 |
| 35 | 52141.2 | 52270.4 | 410 | 58.8 | 60 | 10.4 | 0 | 3 | 3.8384 | 4.7 | -0.9359 | 3.7203 | 62.2 | 28.7801 |
| 36 | 52404.2 | 52521.4 | 414 | 35.8 | 60 | 21.4 | 0 | 3 | 3.9892 | 5.1 | -0.5212 | 3.9405 | 62.2 | 28.78 |
| 37 | 52642.4 | 52767.8 | 418 | 37.6 | 60 | 27.8 | 0 | 3 | 3.3144 | 4.4 | -0.92 | 3.1824 | 62.2 | 28.7748 |
| 38 | 52888 | 53009.6 | 422 | 32 | 60 | 29.6 | 0 | 3 | 3.3697 | 4.5 | -1.2232 | 3.1381 | 62.0526 | 28.78 |
| 39 | 53139.8 | 53267 | 426 | 20.2 | 60 | 47 | 0 | 3 | 4.0371 | 5 | -1.314 | 3.8134 | 62.1898 | 28.7753 |
| 40 | 53396.4 | 53515.8 | 430 | 3.6 | 60 | 55.8 | 0 | 3 | 4.1809 | 5.2 | -1.8557 | 3.7457 | 62.0965 | 28.775 |
| 41 | 53641.2 | 53766.8 | 435 | 58.8 | 60 | 6.8 | 0 | 3 | 3.4172 | 4.7 | -1.4784 | 3.0796 | 62.0576 | 28.77 |
| Run 28 is averaged over the part recorded, for completeness only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fit check**

| Fit check: measured speed against the fitted curve |   |   |   |
|---|---|---|---|
| Type any run number (1 to 41, except 28) in the yellow cell. The chart and residuals update. |   |   |   |
| Run number | 11 |   |   |
| Roof | LR-200 |   |   |
| Direction | N |   |   |
| Start speed, a0, a2 | 69.8871 | 0.2353 | 0.0002 |
| Fit start (s after N) | 3.2 |   |   |
| Fit end (s after N) | 112 |   |   |
| Fit error, rms (mph) | 0.0354 |   |   |
| t after N (s) | Measured (mph) | Fitted (mph) | Difference (mph) |
| 0 | #N/A | #N/A |   |
| 0.2 | #N/A | #N/A |   |
| 0.4 | #N/A | #N/A |   |
| 0.6 | #N/A | #N/A |   |
| 0.8 | #N/A | #N/A |   |
| 1 | #N/A | #N/A |   |
| 1.2 | #N/A | #N/A |   |
| 1.4 | #N/A | #N/A |   |
| 1.6 | #N/A | #N/A |   |
| 1.8 | #N/A | #N/A |   |
| 2 | #N/A | #N/A |   |
| 2.2 | #N/A | #N/A |   |
| 2.4 | #N/A | #N/A |   |
| 2.6 | #N/A | #N/A |   |
| 2.8 | #N/A | #N/A |   |
| 3 | #N/A | #N/A |   |
| 3.2 | 69.88 | 69.8871 | -0.0071 |
| 3.4 | 69.7 | 69.6687 | 0.0313 |
| 3.6 | 69.5 | 69.4513 | 0.0487 |
| 3.8 | 69.22 | 69.235 | -0.015 |
| 4 | 69.02 | 69.0197 | 0.0003 |
| 4.2 | 68.82 | 68.8055 | 0.0145 |
| 4.4 | 68.54 | 68.5923 | -0.0523 |
| 4.6 | 68.33 | 68.3801 | -0.0501 |
| 4.8 | 68.12 | 68.169 | -0.049 |
| 5 | 67.95 | 67.9589 | -0.0089 |
| 5.2 | 67.74 | 67.7497 | -0.0097 |
| 5.4 | 67.56 | 67.5416 | 0.0184 |
| 5.6 | 67.38 | 67.3345 | 0.0455 |
| 5.8 | 67.14 | 67.1283 | 0.0117 |
| 6 | 66.89 | 66.9231 | -0.0331 |
| 6.2 | 66.71 | 66.7189 | -0.0089 |
| 6.4 | 66.51 | 66.5156 | -0.0056 |
| 6.6 | 66.28 | 66.3133 | -0.0333 |
| 6.8 | 66.04 | 66.1119 | -0.0719 |
| 7 | 65.86 | 65.9114 | -0.0514 |
| 7.2 | 65.68 | 65.7119 | -0.0319 |
| 7.4 | 65.53 | 65.5133 | 0.0167 |
| 7.6 | 65.31 | 65.3156 | -0.0056 |
| 7.8 | 65.16 | 65.1189 | 0.0411 |
| 8 | 64.9 | 64.923 | -0.023 |
| 8.2 | 64.73 | 64.728 | 0.002 |
| 8.4 | 64.55 | 64.5339 | 0.0161 |
| 8.6 | 64.39 | 64.3407 | 0.0493 |
| 8.8 | 64.12 | 64.1483 | -0.0283 |
| 9 | 63.93 | 63.9569 | -0.0269 |
| 9.2 | 63.74 | 63.7662 | -0.0262 |
| 9.4 | 63.64 | 63.5765 | 0.0635 |
| 9.6 | 63.35 | 63.3876 | -0.0376 |
| 9.8 | 63.23 | 63.1995 | 0.0305 |

… (723 more rows in the original file)

(2 charts on this sheet)

**Sheet: Traces**

| Logger speed (mph), 5 Hz, from shift to neutral |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns are run numbers. Time is seconds after the shift to N. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| t (s) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 0 | 73.2 | 73.07 | 72.27 | 72.95 | 73.66 | 72.5 | 73.34 | 73.59 | 72.66 | 72.79 | 73.58 | 72.73 | 73.41 | 73.6 | 72.92 |
| 0.2 | 73.02 | 72.83 | 72.07 | 72.78 | 73.45 | 72.47 | 73.21 | 73.44 | 72.49 | 72.64 | 73.34 | 72.53 | 73.2 | 73.34 | 72.69 |
| 0.4 | 72.74 | 72.72 | 71.88 | 72.61 | 73.22 | 72.23 | 72.9 | 73.25 | 72.26 | 72.36 | 73.12 | 72.33 | 72.93 | 73.13 | 72.52 |
| 0.6 | 72.58 | 72.47 | 71.69 | 72.41 | 73.05 | 71.98 | 72.77 | 73.07 | 72.07 | 72.16 | 72.87 | 72.1 | 72.79 | 72.97 | 72.22 |
| 0.8 | 72.43 | 72.2 | 71.49 | 72.19 | 72.74 | 71.82 | 72.54 | 72.85 | 71.84 | 72.02 | 72.71 | 71.87 | 72.53 | 72.68 | 72.02 |
| 1 | 72.2 | 72.08 | 71.31 | 72.03 | 72.61 | 71.63 | 72.35 | 72.68 | 71.71 | 71.8 | 72.43 | 71.69 | 72.28 | 72.56 | 71.78 |
| 1.2 | 71.97 | 71.85 | 70.96 | 71.73 | 72.41 | 71.5 | 72.11 | 72.45 | 71.4 | 71.61 | 72.21 | 71.51 | 72.02 | 72.34 | 71.52 |
| 1.4 | 71.77 | 71.65 | 70.84 | 71.6 | 72.19 | 71.28 | 71.97 | 72.22 | 71.18 | 71.41 | 71.94 | 71.28 | 71.83 | 72.04 | 71.35 |
| 1.6 | 71.51 | 71.52 | 70.64 | 71.42 | 71.99 | 71.09 | 71.78 | 72.08 | 71.04 | 71.23 | 71.75 | 71.05 | 71.56 | 71.88 | 71.1 |
| 1.8 | 71.35 | 71.27 | 70.44 | 71.17 | 71.81 | 70.86 | 71.44 | 71.87 | 70.76 | 70.99 | 71.53 | 70.83 | 71.35 | 71.67 | 70.87 |
| 2 | 71.17 | 71.12 | 70.25 | 71.04 | 71.62 | 70.71 | 71.35 | 71.67 | 70.56 | 70.86 | 71.2 | 70.66 | 71.1 | 71.48 | 70.65 |
| 2.2 | 70.96 | 70.89 | 70 | 70.82 | 71.44 | 70.46 | 71.16 | 71.47 | 70.37 | 70.63 | 71.05 | 70.48 | 70.86 | 71.32 | 70.39 |
| 2.4 | 70.68 | 70.72 | 69.86 | 70.65 | 71.14 | 70.34 | 70.91 | 71.28 | 70.22 | 70.5 | 70.76 | 70.26 | 70.65 | 71.16 | 70.26 |
| 2.6 | 70.57 | 70.52 | 69.64 | 70.47 | 70.9 | 70.16 | 70.71 | 71.12 | 69.98 | 70.28 | 70.56 | 70.06 | 70.44 | 70.93 | 70.02 |
| 2.8 | 70.32 | 70.33 | 69.42 | 70.28 | 70.77 | 69.93 | 70.55 | 70.94 | 69.89 | 70.07 | 70.38 | 69.88 | 70.25 | 70.69 | 69.73 |
| 3 | 70.17 | 70.12 | 69.23 | 70.08 | 70.6 | 69.75 | 70.29 | 70.79 | 69.58 | 69.87 | 70.12 | 69.62 | 70.09 | 70.57 | 69.59 |
| 3.2 | 70.05 | 69.95 | 69.08 | 69.92 | 70.43 | 69.59 | 70.08 | 70.53 | 69.39 | 69.78 | 69.88 | 69.45 | 69.76 | 70.31 | 69.38 |
| 3.4 | 69.84 | 69.83 | 68.86 | 69.66 | 70.16 | 69.39 | 69.88 | 70.35 | 69.21 | 69.59 | 69.7 | 69.25 | 69.58 | 70.14 | 69.11 |
| 3.6 | 69.62 | 69.57 | 68.71 | 69.54 | 69.94 | 69.27 | 69.61 | 70.18 | 68.95 | 69.41 | 69.5 | 69.1 | 69.39 | 69.92 | 68.96 |
| 3.8 | 69.34 | 69.39 | 68.4 | 69.32 | 69.82 | 69 | 69.54 | 70.01 | 68.82 | 69.24 | 69.22 | 68.95 | 69.18 | 69.75 | 68.69 |
| 4 | 69.23 | 69.23 | 68.25 | 69.18 | 69.57 | 68.86 | 69.33 | 69.78 | 68.64 | 69.07 | 69.02 | 68.71 | 69 | 69.61 | 68.44 |
| 4.2 | 68.99 | 69.04 | 68.09 | 68.98 | 69.39 | 68.75 | 69.14 | 69.67 | 68.43 | 68.89 | 68.82 | 68.49 | 68.75 | 69.34 | 68.27 |
| 4.4 | 68.8 | 68.87 | 67.91 | 68.85 | 69.2 | 68.49 | 68.94 | 69.43 | 68.22 | 68.65 | 68.54 | 68.3 | 68.55 | 69.16 | 68.08 |
| 4.6 | 68.62 | 68.68 | 67.72 | 68.62 | 68.99 | 68.37 | 68.76 | 69.22 | 68.02 | 68.54 | 68.33 | 68.14 | 68.31 | 68.96 | 67.9 |
| 4.8 | 68.43 | 68.5 | 67.53 | 68.38 | 68.8 | 68.22 | 68.58 | 69.11 | 67.77 | 68.3 | 68.12 | 67.91 | 68.17 | 68.83 | 67.65 |
| 5 | 68.2 | 68.25 | 67.29 | 68.22 | 68.59 | 67.99 | 68.37 | 68.91 | 67.63 | 68.15 | 67.95 | 67.68 | 67.86 | 68.57 | 67.44 |
| 5.2 | 68.03 | 68.15 | 67.17 | 68.14 | 68.41 | 67.81 | 68.21 | 68.73 | 67.46 | 67.98 | 67.74 | 67.6 | 67.69 | 68.39 | 67.23 |
| 5.4 | 67.88 | 67.9 | 66.93 | 67.89 | 68.19 | 67.64 | 67.96 | 68.58 | 67.29 | 67.8 | 67.56 | 67.3 | 67.48 | 68.24 | 67.03 |
| 5.6 | 67.64 | 67.77 | 66.83 | 67.72 | 68.03 | 67.46 | 67.81 | 68.4 | 67.03 | 67.59 | 67.38 | 67.21 | 67.24 | 68.06 | 66.87 |
| 5.8 | 67.53 | 67.63 | 66.65 | 67.54 | 67.89 | 67.21 | 67.66 | 68.16 | 66.91 | 67.46 | 67.14 | 66.97 | 67.05 | 67.8 | 66.63 |
| 6 | 67.23 | 67.41 | 66.38 | 67.37 | 67.74 | 67.12 | 67.4 | 68.06 | 66.67 | 67.25 | 66.89 | 66.77 | 66.87 | 67.68 | 66.46 |
| 6.2 | 67.05 | 67.22 | 66.23 | 67.17 | 67.49 | 66.93 | 67.2 | 67.87 | 66.49 | 67.11 | 66.71 | 66.63 | 66.69 | 67.55 | 66.25 |
| 6.4 | 66.95 | 67.04 | 66.09 | 66.98 | 67.29 | 66.72 | 67.08 | 67.68 | 66.33 | 66.94 | 66.51 | 66.52 | 66.48 | 67.35 | 66.06 |
| 6.6 | 66.79 | 66.91 | 65.87 | 66.84 | 67.14 | 66.58 | 66.82 | 67.5 | 66.13 | 66.7 | 66.28 | 66.31 | 66.32 | 67.1 | 65.86 |
| 6.8 | 66.48 | 66.73 | 65.71 | 66.62 | 66.9 | 66.45 | 66.7 | 67.38 | 65.94 | 66.62 | 66.04 | 66.05 | 66.04 | 66.9 | 65.66 |
| 7 | 66.37 | 66.52 | 65.47 | 66.48 | 66.72 | 66.24 | 66.49 | 67.2 | 65.74 | 66.46 | 65.86 | 65.91 | 65.93 | 66.78 | 65.45 |
| 7.2 | 66.2 | 66.31 | 65.25 | 66.26 | 66.52 | 66.1 | 66.27 | 66.98 | 65.56 | 66.26 | 65.68 | 65.71 | 65.71 | 66.55 | 65.23 |
| 7.4 | 66.02 | 66.13 | 65.18 | 66.14 | 66.32 | 65.89 | 66.18 | 66.78 | 65.38 | 66.09 | 65.53 | 65.52 | 65.55 | 66.33 | 65.03 |
| 7.6 | 65.79 | 66.02 | 64.97 | 65.91 | 66.27 | 65.8 | 66.01 | 66.67 | 65.22 | 65.93 | 65.31 | 65.4 | 65.32 | 66.21 | 64.88 |
| 7.8 | 65.64 | 65.84 | 64.84 | 65.69 | 66.05 | 65.59 | 65.77 | 66.5 | 65.03 | 65.73 | 65.16 | 65.14 | 65.09 | 66.04 | 64.62 |
| 8 | 65.53 | 65.68 | 64.6 | 65.63 | 65.82 | 65.47 | 65.59 | 66.31 | 64.9 | 65.56 | 64.9 | 65.06 | 64.94 | 65.85 | 64.47 |
| 8.2 | 65.3 | 65.47 | 64.48 | 65.34 | 65.65 | 65.31 | 65.45 | 66.11 | 64.74 | 65.44 | 64.73 | 64.84 | 64.76 | 65.7 | 64.28 |
| 8.4 | 65.1 | 65.31 | 64.28 | 65.28 | 65.51 | 65.08 | 65.22 | 65.91 | 64.5 | 65.19 | 64.55 | 64.64 | 64.54 | 65.55 | 64.13 |
| 8.6 | 65.02 | 65.19 | 64.08 | 65.08 | 65.3 | 64.92 | 65.07 | 65.74 | 64.3 | 65.14 | 64.39 | 64.55 | 64.35 | 65.35 | 63.92 |
| 8.8 | 64.83 | 64.97 | 63.99 | 64.94 | 65.11 | 64.74 | 64.87 | 65.69 | 64.19 | 64.94 | 64.12 | 64.3 | 64.11 | 65.14 | 63.75 |
| 9 | 64.57 | 64.73 | 63.78 | 64.82 | 64.95 | 64.57 | 64.7 | 65.5 | 63.95 | 64.82 | 63.93 | 64.24 | 63.89 | 64.92 | 63.51 |
| 9.2 | 64.39 | 64.68 | 63.56 | 64.58 | 64.8 | 64.43 | 64.54 | 65.37 | 63.76 | 64.63 | 63.74 | 64 | 63.79 | 64.85 | 63.42 |
| 9.4 | 64.22 | 64.45 | 63.46 | 64.44 | 64.6 | 64.31 | 64.4 | 65.15 | 63.63 | 64.5 | 63.64 | 63.82 | 63.54 | 64.61 | 63.19 |
| 9.6 | 64.05 | 64.32 | 63.25 | 64.31 | 64.38 | 64.13 | 64.23 | 64.97 | 63.48 | 64.26 | 63.35 | 63.66 | 63.36 | 64.42 | 62.98 |
| 9.8 | 63.88 | 64.12 | 63 | 64.1 | 64.26 | 63.97 | 64 | 64.81 | 63.3 | 64.19 | 63.23 | 63.51 | 63.15 | 64.28 | 62.84 |
| 10 | 63.7 | 63.94 | 62.84 | 63.91 | 64.06 | 63.73 | 63.83 | 64.65 | 63.19 | 64.01 | 62.97 | 63.33 | 63.03 | 64.15 | 62.62 |
| 10.2 | 63.54 | 63.85 | 62.66 | 63.77 | 63.88 | 63.64 | 63.69 | 64.48 | 62.96 | 63.83 | 62.75 | 63.14 | 62.83 | 63.93 | 62.47 |
| 10.4 | 63.42 | 63.7 | 62.53 | 63.6 | 63.72 | 63.49 | 63.45 | 64.31 | 62.75 | 63.71 | 62.62 | 63.02 | 62.65 | 63.8 | 62.21 |
| 10.6 | 63.18 | 63.44 | 62.41 | 63.43 | 63.59 | 63.29 | 63.3 | 64.15 | 62.53 | 63.58 | 62.47 | 62.78 | 62.44 | 63.6 | 62.08 |
| 10.8 | 63.04 | 63.32 | 62.25 | 63.31 | 63.46 | 63.13 | 63.15 | 64.02 | 62.4 | 63.39 | 62.26 | 62.65 | 62.3 | 63.53 | 61.95 |
| 11 | 62.93 | 63.19 | 61.96 | 63.14 | 63.26 | 62.97 | 62.94 | 63.82 | 62.25 | 63.16 | 62.15 | 62.51 | 62.1 | 63.28 | 61.75 |
| 11.2 | 62.67 | 62.97 | 61.84 | 62.95 | 63.1 | 62.82 | 62.87 | 63.72 | 62.1 | 63.09 | 61.93 | 62.33 | 61.91 | 63.17 | 61.55 |

… (716 more rows and more columns in the original file)

**Sheet: Weather log**

| Weather station log, mid-course, 4 ft high |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from weather\_2025-10-18.csv. The last three columns are calculated. |   |   |   |   |   |   |   |   |   |
| Minute ending (PDT) | Seconds of day | Temp (°F) | RH (%) | Station pressure (inHg) | Wind avg (mph) | Wind gust (mph) | Wind from (° true) | From-north component (mph) | Crosswind component (mph) |
| 07:41 | 27660 | 44.4 | 78 | 28.84 | 2 | 2.4 | 342 | 1.9021 | -0.618 |
| 07:42 | 27720 | 44.4 | 78 | 28.84 | 2.2 | 2.8 | 339 | 2.0539 | -0.7884 |
| 07:43 | 27780 | 44.5 | 78 | 28.84 | 2.2 | 2.7 | 340 | 2.0673 | -0.7524 |
| 07:44 | 27840 | 44.5 | 78 | 28.84 | 2.1 | 2.6 | 339 | 1.9605 | -0.7526 |
| 07:45 | 27900 | 44.6 | 78 | 28.84 | 2.2 | 2.6 | 338 | 2.0398 | -0.8241 |
| 07:46 | 27960 | 44.6 | 77 | 28.84 | 2.3 | 2.7 | 341 | 2.1747 | -0.7488 |
| 07:47 | 28020 | 44.5 | 76 | 28.84 | 2.6 | 3.2 | 337 | 2.3933 | -1.0159 |
| 07:48 | 28080 | 44.7 | 76 | 28.84 | 2.6 | 3 | 335 | 2.3564 | -1.0988 |
| 07:49 | 28140 | 44.6 | 77 | 28.84 | 2.5 | 3.2 | 336 | 2.2839 | -1.0168 |
| 07:50 | 28200 | 44.6 | 78 | 28.84 | 2.1 | 2.6 | 340 | 1.9734 | -0.7182 |
| 07:51 | 28260 | 44.7 | 76 | 28.84 | 2.3 | 2.8 | 333 | 2.0493 | -1.0442 |
| 07:52 | 28320 | 44.6 | 76 | 28.84 | 2.2 | 2.8 | 337 | 2.0251 | -0.8596 |
| 07:53 | 28380 | 44.7 | 76 | 28.84 | 2.4 | 2.9 | 332 | 2.1191 | -1.1267 |
| 07:54 | 28440 | 44.9 | 76 | 28.84 | 2.6 | 3.1 | 336 | 2.3752 | -1.0575 |
| 07:55 | 28500 | 44.9 | 77 | 28.84 | 2.6 | 3.2 | 333 | 2.3166 | -1.1804 |
| 07:56 | 28560 | 44.9 | 77 | 28.84 | 2.4 | 2.9 | 334 | 2.1571 | -1.0521 |
| 07:57 | 28620 | 45 | 76 | 28.84 | 2.3 | 3 | 334 | 2.0672 | -1.0083 |
| 07:58 | 28680 | 45.1 | 76 | 28.84 | 2.3 | 2.9 | 332 | 2.0308 | -1.0798 |
| 07:59 | 28740 | 45.1 | 76 | 28.85 | 2.1 | 2.5 | 339 | 1.9605 | -0.7526 |
| 08:00 | 28800 | 45.1 | 76 | 28.84 | 2 | 2.4 | 343 | 1.9126 | -0.5847 |
| 08:01 | 28860 | 45.1 | 76 | 28.84 | 2.1 | 2.5 | 337 | 1.9331 | -0.8205 |
| 08:02 | 28920 | 45.2 | 77 | 28.85 | 2.2 | 2.7 | 336 | 2.0098 | -0.8948 |
| 08:03 | 28980 | 45.4 | 76 | 28.84 | 2.3 | 2.7 | 331 | 2.0116 | -1.1151 |
| 08:04 | 29040 | 45.1 | 75 | 28.84 | 2.5 | 3.1 | 331 | 2.1865 | -1.212 |
| 08:05 | 29100 | 45.4 | 75 | 28.85 | 2.7 | 3.1 | 332 | 2.384 | -1.2676 |
| 08:06 | 29160 | 45.6 | 75 | 28.84 | 2.4 | 3.3 | 334 | 2.1571 | -1.0521 |
| 08:07 | 29220 | 45.5 | 75 | 28.84 | 2.2 | 2.9 | 330 | 1.9053 | -1.1 |
| 08:08 | 29280 | 45.5 | 75 | 28.84 | 2.5 | 3.1 | 336 | 2.2839 | -1.0168 |
| 08:09 | 29340 | 45.6 | 75 | 28.84 | 2.3 | 3.1 | 334 | 2.0672 | -1.0083 |
| 08:10 | 29400 | 45.6 | 75 | 28.85 | 2.8 | 3.4 | 331 | 2.4489 | -1.3575 |
| 08:11 | 29460 | 45.7 | 75 | 28.85 | 2.5 | 3 | 332 | 2.2074 | -1.1737 |
| 08:12 | 29520 | 45.6 | 75 | 28.85 | 2.5 | 3 | 330 | 2.1651 | -1.25 |
| 08:13 | 29580 | 45.7 | 75 | 28.85 | 2.5 | 3.1 | 339 | 2.334 | -0.8959 |
| 08:14 | 29640 | 45.8 | 73 | 28.85 | 2.4 | 2.9 | 344 | 2.307 | -0.6615 |
| 08:15 | 29700 | 45.7 | 74 | 28.84 | 2.6 | 3.2 | 337 | 2.3933 | -1.0159 |
| 08:16 | 29760 | 45.8 | 74 | 28.84 | 2.7 | 3.3 | 334 | 2.4267 | -1.1836 |
| 08:17 | 29820 | 45.9 | 74 | 28.85 | 2.9 | 3.7 | 330 | 2.5115 | -1.45 |
| 08:18 | 29880 | 45.8 | 73 | 28.84 | 3.1 | 3.7 | 331 | 2.7113 | -1.5029 |
| 08:19 | 29940 | 45.9 | 75 | 28.84 | 3 | 3.5 | 337 | 2.7615 | -1.1722 |
| 08:20 | 30000 | 45.9 | 74 | 28.84 | 2.9 | 3.3 | 333 | 2.5839 | -1.3166 |
| 08:21 | 30060 | 46.1 | 73 | 28.85 | 2.5 | 3 | 329 | 2.1429 | -1.2876 |
| 08:22 | 30120 | 46.1 | 74 | 28.85 | 2.6 | 3.2 | 337 | 2.3933 | -1.0159 |
| 08:23 | 30180 | 46.1 | 74 | 28.85 | 2.4 | 3.2 | 334 | 2.1571 | -1.0521 |
| 08:24 | 30240 | 46.1 | 74 | 28.84 | 2.4 | 2.9 | 333 | 2.1384 | -1.0896 |
| 08:25 | 30300 | 46.3 | 73 | 28.85 | 2.3 | 2.8 | 335 | 2.0845 | -0.972 |
| 08:26 | 30360 | 46.3 | 73 | 28.85 | 2.4 | 3 | 333 | 2.1384 | -1.0896 |
| 08:27 | 30420 | 46.3 | 72 | 28.85 | 2.9 | 3.5 | 330 | 2.5115 | -1.45 |
| 08:28 | 30480 | 46.3 | 73 | 28.85 | 2.7 | 3.4 | 325 | 2.2117 | -1.5487 |
| 08:29 | 30540 | 46.5 | 73 | 28.85 | 2.8 | 3.4 | 325 | 2.2936 | -1.606 |
| 08:30 | 30600 | 46.4 | 73 | 28.85 | 2.8 | 3.3 | 324 | 2.2652 | -1.6458 |
| 08:31 | 30660 | 46.4 | 72 | 28.85 | 2.3 | 2.8 | 333 | 2.0493 | -1.0442 |
| 08:32 | 30720 | 46.5 | 73 | 28.85 | 2.5 | 3 | 334 | 2.247 | -1.0959 |
| 08:33 | 30780 | 46.5 | 73 | 28.85 | 2.4 | 3.1 | 335 | 2.1751 | -1.0143 |
| 08:34 | 30840 | 46.6 | 73 | 28.85 | 2.6 | 3.3 | 332 | 2.2957 | -1.2206 |
| 08:35 | 30900 | 46.6 | 72 | 28.85 | 3.1 | 4.2 | 336 | 2.832 | -1.2609 |
| 08:36 | 30960 | 46.8 | 72 | 28.85 | 2.6 | 3.2 | 337 | 2.3933 | -1.0159 |
| 08:37 | 31020 | 46.8 | 71 | 28.85 | 2.8 | 3.3 | 341 | 2.6475 | -0.9116 |

… (433 more rows in the original file)
