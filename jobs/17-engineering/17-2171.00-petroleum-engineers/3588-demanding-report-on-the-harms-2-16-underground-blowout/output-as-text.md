# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harms\_2-16\_Calculations.xlsx

[Open the file](output/Harms_2-16_Calculations.xlsx) · Excel workbook, 729 KB

**Sheet: Index**

| Harms 2-16: calculation workbook |   |   |
|---|---|---|
| Supports the engineering report of August 21, 2026. Galloway GEL-26-041, Great Bend GB-26-0317. |   |   |
| Sheet | What it shows | Main result |
| Inputs | Every figure taken from the records, with its source, and every assumption |   |
| Trip | Hole fill, flow checks and reaction time on July 9 | True shortfall 12.0 bbl; total gas 21.5 bbl |
| Shoe\_Test | Strength of the rock at the casing shoe and the correct pressure limit | Leak-off 14.6 ppg; limit 964 psi, not 2,836 |
| ShutIn | Pressure climb, the moment the shoe broke, what followed | Broke Jul 9 23:01:40 at 957 psi |
| Pore\_Pressure | Actual pressure of the lower Morrow sand | About 12.6 ppg, against 14.2 claimed |
| Swab | Size of the suction from pulling pipe | 491 to 799 psi, against a margin of 178 |
| Kill | Whether the kill mud broke the shoe | Pumping began 156 min after the break |
| Options | Whether the pressure could have been managed; planning figures for the 3-16 | Shoe would have seen 13.5 ppg against 14.6 |
| TempNoise | Where the gas entered, travelled and left | Morrow to Red Fork, past the shoe |
| Cooling | Whether the flow stopped on July 13 | Expected 6 deg F excess if stopped; logged 15 |
| Dates | Start, end and length, under the policy meanings | Jul 9 23:01 to Jul 15 23:40, 144.6 hours |
| Annulus | Gauge outside the 7 in. casing | 180 psi, unchanged since July |
| Notice\_Check | Notice of loss compared with the record |   |
| EDR\_10s | Recorder data used by the calculations | Source data |
| LAS | Log data used by the calculations | Source data |
| Colors: blue figures are typed in from a record. Orange-filled figures are our assumptions. Yellow-filled figures are results used in the report. Everything else is a live formula. |   |   |
| Names: formulas use names (for example MW, ShoeTVD, MAASP) so they can be read. Formulas &gt; Name Manager lists where each one lives. |   |   |
| Units: ppg = pounds per gallon of mud; psi; bbl = 42 gallon barrel. Pressure at depth = 0.052 x ppg x vertical depth. Times are Central Daylight. |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Every value typed in from the records. Blue = from a record. Orange fill = our assumption. DDR = daily drilling report. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Well geometry |   |   |   |   |
| Shoe depth, measured | 10940 | ft |   | DDR 39 to 54, "Surveys"; shoe test report |
| Shoe depth, vertical | 10909 | ft |   | DDR 39 to 54, "Surveys"; shoe test report |
| Total depth, measured | 13060 | ft |   | DDR 42 |
| Total depth, vertical | 13022 | ft |   | DDR 39 to 54, "Surveys" |
| Lower Morrow sand top, measured | 12938 | ft | Driller's drilling break | DDR 41 |
| Lower Morrow sand base, measured | 12972 | ft |   | DDR 41 |
| Lower Morrow mid-point, measured | 12955 | ft | (top + base) / 2 |   |
| Lower Morrow mid-point, vertical | 12917.3 | ft | Straight-line interpolation between shoe and TD | Deviation is 2 to 2.5 deg (DDR surveys) |
| Red Fork sand top / base, measured | 10468 | ft | Base 10,502 ft | Drilling Program sec. 1 |
| Red Fork mid-point, vertical | 10455.3 | ft | 10,485 ft scaled by shoe TVD / MD |   |
| Bit depth when shut in | 7420 | ft |   | DDR 42; trip sheet; recorder |
| Open hole size | 6.125 | in |   | DDR 39 |
| 7 in. 29 lb/ft casing inside diameter | 6.184 | in | API size table. Matches kill sheet annulus 0.0216 bbl/ft | Standard casing dimension |
| Drill string |   |   |   |   |
| Drill pipe outside diameter | 4 | in | 4 in. 14.00 lb/ft S-135 XT39 | DDR 39 |
| Drill pipe inside diameter | 3.34 | in |   | DDR 39 |
| Drill pipe weight with tool joints | 15.9 | lb/ft |   | DDR 39 |
| Collar outside diameter | 4.75 | in | 12 collars, 2-1/4 in. bore | DDR 39 |
| Bottom-hole assembly length | 940 | ft |   | DDR 39 |
| Stand length | 94 | ft |   | Trip sheet |
| Displacement used on trip sheet | 0.0037 | bbl/ft |   | Trip sheet cell H6 |
| Weight of the 3-1/2 in. 9.50 lb/ft string laid down | 10.2 | lb/ft | Typical weight with tool joints; not in the records | Program sec. 5 names the string |
| Steel density | 65.5 | lb/gal | 490 lb/cu ft | Standard value |
| Mud, pump and surface readings |   |   |   |   |
| Mud weight during the trip | 12.9 | ppg |   | DDR 41, 42; trip sheet |
| Mud weight at shoe test | 10.2 | ppg |   | Shoe test report |
| Plastic viscosity | 24 | cP |   | DDR 42 |
| Yield point | 21 | lb/100 sq ft |   | DDR 42 |
| Pump output | 0.0707 | bbl/stroke |   | Kill sheet |
| Kill mud weight mixed | 14.7 | ppg |   | Kill sheet; DDR 42 |
| Drill pipe pressure used for kill sheet | 880 | psi |   | Kill sheet, 22:30 |
| Pressure limit posted at the choke | 2836 | psi |   | Shoe test report; kill sheet; Bergstrom interview |
| Gas and temperature |   |   |   |   |
| Gas gravity | 0.65 | air = 1 | Program calls this an estimate | Drilling Program sec. 1 |
| Gas compressibility factor z | 1.27 |   | Standing-Katz chart, 0.65 gravity, about 8,500 psi and 213 deg F | Our estimate |
| Surface temperature | 62 | deg F |   | Drilling Program sec. 1 |
| Temperature gradient | 1.17 | deg F/100 ft |   | Drilling Program sec. 1 |
| Hydrostatic constant | 0.052 | psi/ft/ppg | Same constant as the kill sheet and shoe test report | Field standard |
| Volume constant | 1029.4 |   | Capacity, bbl/ft = diameter squared (in) / 1029.4 | Field standard |

**Sheet: Trip**

| Hole fill on the trip out, July 9 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rebuilds the driller's trip sheet using the displacement of the pipe actually in the hole. |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |   |   |   |   |   |   |
| Displacement check |   |   |   |   |   |   |   |   |   |   |
| Steel displacement of 4 in. pipe in use | 0.0058 | bbl/ft | 15.9 lb/ft / (65.5 lb/gal x 42 gal/bbl) | DDR 39 pipe weight |   |   |   |   |   |   |
| Independent check: fill on July 18 trip | 0.0057 | bbl/ft | 5.4 bbl per 10 stands / 940 ft | DDR 51: "hole took correct fill (5.4 bbl / 10 stds)" |   |   |   |   |   |   |
| Displacement of the 3-1/2 in. string laid down earlier | 0.0037 | bbl/ft | 10.2 lb/ft / (65.5 x 42) | Rounds to the 0.0037 on the sheet: the sheet was still set for the old pipe |   |   |   |   |   |   |
| Sheet figure as share of correct figure | 0.6402 |   | 0.0037 / correct displacement |   |   |   |   |   |   |   |
| Time (trip sheet) | Stands out | Bit depth, ft | Trip tank reading, bbl (trip sheet column D) | Recorder trip tank at same time, bbl (cross-check) | Sheet calc. cum. fill, bbl | Correct cum. fill, bbl | Actual cum. fill, bbl | Shortfall shown on sheet, bbl | True shortfall, bbl | Driller's remark |
| 12:25 | 0 | 13060 | 38 | 38 | 0 | 0 | 0 | 0 | 0 |   |
| 12:50 | 5 | 12590 | 37.1 | 37.1 | 1.739 | 2.7165 | 0.9 | 0.839 | 1.8165 | tight, worked 2 stds |
| 13:10 | 10 | 12120 | 36.1 | 36 | 3.478 | 5.4329 | 1.9 | 1.578 | 3.5329 | tight spots, 20-30k over |
| 13:29 | 15 | 11650 | 35 | 34.9 | 5.217 | 8.1494 | 3 | 2.217 | 5.1494 | hole clean |
| 13:49 | 20 | 11180 | 33.6 | 33.6 | 6.956 | 10.8659 | 4.4 | 2.556 | 6.4659 |   |
| 14:09 | 25 | 10710 | 31.9 | 31.8 | 8.695 | 13.5823 | 6.1 | 2.595 | 7.4823 | flow ck @ shoe 1400-1410, static |
| 14:27 | 30 | 10240 | 29.9 | 29.9 | 10.434 | 16.2988 | 8.1 | 2.334 | 8.1988 |   |
| 14:46 | 35 | 9770 | 27.8 | 27.8 | 12.173 | 19.0153 | 10.2 | 1.973 | 8.8153 |   |
| 15:09 | 40 | 9300 | 25.6 | 25.6 | 13.912 | 21.7317 | 12.4 | 1.512 | 9.3317 | chg slip dies @ std 36 |
| 15:28 | 45 | 8830 | 23.4 | 23.4 | 15.651 | 24.4482 | 14.6 | 1.051 | 9.8482 | catching up |
| 15:48 | 50 | 8360 | 21.3 | 21.2 | 17.39 | 27.1647 | 16.7 | 0.69 | 10.4647 |   |
| 16:07 | 55 | 7890 | 19.2 | 19.2 | 19.129 | 29.8811 | 18.8 | 0.329 | 11.0811 | hole taking good |
| 16:24 | 60 | 7420 | 17.4 | 17.5 | 20.868 | 32.5976 | 20.6 | 0.268 | 11.9976 | stop, svc top drive |
| Results |   |   |   |   |   |   |   |   |   |   |
| Shortfall after 5 stands, 12:50 | 1.8165 | bbl | Correct fill less actual fill |   |   |   |   |   |   |   |
| Shortfall after 15 stands, 13:29 | 5.1494 | bbl | Same |   |   |   |   |   |   |   |
| Shortfall on the driller's own sheet, 15 stands | 2.217 | bbl | Same, using 0.0037 | The warning was visible even on the wrong figure |   |   |   |   |   |   |
| Largest shortfall on the driller's own sheet | 2.595 | bbl | At 25 stands, near the shoe |   |   |   |   |   |   |   |
| Shortfall at 25 stands, near the shoe | 7.4823 | bbl |   |   |   |   |   |   |   |   |
| Correct total fill, 60 stands | 32.5976 | bbl | 60 x 94 ft x displacement |   |   |   |   |   |   |   |
| Actual total fill, 60 stands | 20.6 | bbl | 38.0 - 17.4 | Trip sheet; recorder agrees |   |   |   |   |   |   |
| Shortfall at 60 stands = gas already in the well | 11.9976 | bbl | Correct less actual |   |   |   |   |   |   |   |
| Trip tank when pipe stopped | 17.3934 | bbl | Average 16:27 to 16:37 | EDR\_10s |   |   |   |   |   |   |
| Trip tank after shut in | 26.8967 | bbl | Average 17:23 to 17:33 | EDR\_10s |   |   |   |   |   |   |
| Gain while standing at 7,420 ft | 9.5033 | bbl | After less before | Kill sheet and DDR 42 also say 9.5 |   |   |   |   |   |   |
| Total gas in the well at shut in | 21.5009 | bbl | Shortfall + gain | The kill sheet recorded only the 9.5 |   |   |   |   |   |   |
| Flow checks: how long was the pipe still? |   |   |   |   |   |   |   |   |   |   |
| On bottom: pumps off, bit still from 12:00 to | 2026-07-09 12:24 |   | Bit at 13,056 ft, trip tank flat at 38.0 | EDR\_10s. Supports the bottom flow check |   |   |   |   |   |   |
| At the shoe: bit arrives 10,898 ft | 2026-07-09 13:58 |   | First stand with bit inside casing | EDR\_10s |   |   |   |   |   |   |
| At the shoe: bit next moves | 2026-07-09 14:01 |   |   | EDR\_10s |   |   |   |   |   |   |
| Time still at the shoe | 3.6667 | min | A normal connection. Average still time per stand on this trip was about 3.3 min | Records claim a 10-minute check, 14:00 to 14:10 |   |   |   |   |   |   |
| Bit depth at 14:00 | 10898 | ft |   | EDR\_10s |   |   |   |   |   |   |
| Bit depth at 14:10 | 10616 | ft | Three more stands were pulled in that ten minutes | EDR\_10s |   |   |   |   |   |   |
| Flow while standing at 7,420 ft |   |   |   |   |   |   |   |   |   |   |
| Trip tank first reads clearly above 17.4 bbl | 2026-07-09 16:42 |   | 1-minute average passes 17.5 and keeps rising | EDR\_10s |   |   |   |   |   |   |
| 1-minute average at that time | 17.5167 | bbl |   | EDR\_10s |   |   |   |   |   |   |
| Gain reaches 1 bbl | 2026-07-09 16:51 |   | 1-minute average passes 18.4 | EDR\_10s |   |   |   |   |   |   |
| 1-minute average at that time | 18.4333 | bbl |   | EDR\_10s |   |   |   |   |   |   |
| Flow seen by crew | 17:05 |   |   | DDR 42; trip sheet |   |   |   |   |   |   |
| Rams closed | 17:22 |   |   | DDR 42; trip sheet; recorder |   |   |   |   |   |   |
| First sign to shut in | 40 | min |   |   |   |   |   |   |   |   |
| Seen to shut in | 17 | min |   | Santos interview: "five or ten minutes", then "a bit longer" |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Shoe\_Test**

| Casing shoe test, June 25 |   |   |   |   |
|---|---|---|---|---|
| Where the rock at the shoe starts to leak, and what surface pressure that allows with the mud in use on July 9. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Shoe strength |   |   |   |   |
| Leak-off pressure (last point on the straight line) | 2496 | psi | Rise per 0.25 bbl is about 210 psi to 3.0 bbl, then falls to 92, 76, 58 ... | Shoe test report; table below |
| Peak pressure recorded | 2836 | psi | Rock was already breaking. This is what was posted | Shoe test report |
| Shoe strength at leak-off | 14.6 | ppg | 10.2 + leak-off / (0.052 x 10,909) |   |
| Shoe strength as reported | 15.1994 | ppg | 10.2 + 2,836 / (0.052 x 10,909) | Rounds to the 15.2 on the report |
| Pressure 10 minutes after the pump stopped | 13.8068 | ppg | 10.2 + 2,046 / (0.052 x 10,909) | Pressure at which the fracture stops taking fluid |
| Casing pressure limit with 12.9 ppg mud in the hole |   |   |   |   |
| Correct limit | 964.376 | psi | (14.6 - 12.9) x 0.052 x 10,909 | Mud must match the mud in the hole |
| Limit if the peak is used | 1304.38 | psi | (15.2 - 12.9) x 0.052 x 10,909 | Still far below 2,836 |
| Posted limit / correct limit | 2.9408 | times | 2,836 / correct limit |   |
| Repaired shoe, July 20 test | 13.993 | ppg | 12.9 + 620 / (0.052 x 10,909) | DDR 53; held 10 min, not taken to leak-off |
| Volume pumped, bbl | Pressure, psi | Rise, psi | Straight-line pressure, psi (fit to 0.25 to 3.0 bbl) | Actual less line, psi |
| 0 | 0 |   | -3.4091 | 3.4091 |
| 0.25 | 191 | 191 | 205.077 | -14.0769 |
| 0.5 | 418 | 227 | 413.563 | 4.4371 |
| 0.75 | 624 | 206 | 622.049 | 1.951 |
| 1 | 838 | 214 | 830.535 | 7.465 |
| 1.25 | 1039 | 201 | 1039.02 | -0.021 |
| 1.5 | 1253 | 214 | 1247.51 | 5.493 |
| 1.75 | 1455 | 202 | 1455.99 | -0.993 |
| 2 | 1668 | 213 | 1664.48 | 3.521 |
| 2.25 | 1871 | 203 | 1872.96 | -1.965 |
| 2.5 | 2082 | 211 | 2081.45 | 0.549 |
| 2.75 | 2286 | 204 | 2289.94 | -3.9371 |
| 3 | 2496 | 210 | 2498.42 | -2.4231 |
| 3.25 | 2588 | 92 | 2706.91 | -118.909 |
| 3.5 | 2664 | 76 | 2915.4 | -251.395 |
| 3.75 | 2722 | 58 | 3123.88 | -401.881 |
| 4 | 2768 | 46 | 3332.37 | -564.367 |
| 4.25 | 2802 | 34 | 3540.85 | -738.853 |
| 4.5 | 2824 | 22 | 3749.34 | -925.339 |
| 4.75 | 2836 | 12 | 3957.83 | -1121.83 |
| Minutes after pump stopped | Pressure, psi | EMW, ppg |   |   |
| 0 | 2631 | 14.838 |   |   |
| 1 | 2388 | 14.4097 |   |   |
| 2 | 2270 | 14.2016 |   |   |
| 3 | 2198 | 14.0747 |   |   |
| 4 | 2151 | 13.9919 |   |   |
| 5 | 2118 | 13.9337 |   |   |
| 7 | 2080 | 13.8667 |   |   |
| 10 | 2046 | 13.8068 |   |   |

(1 chart on this sheet)

**Sheet: ShutIn**

| Shut-in pressures, July 9 to 10 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What the two gauges did between closing the rams and the failed kill. |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |   |   |   |   |
| Pressure climb before the break |   |   |   |   |   |   |   |   |
| Rate of climb, drill pipe | 142.905 | psi/hr | Straight-line fit, 17:58 to 23:01:30, 10-second data | EDR\_10s |   |   |   |   |
| Rate of climb, casing | 142.903 | psi/hr | Same | EDR\_10s |   |   |   |   |
| Goodness of fit (R squared) | 0.9998 |   | 1.000 = perfect straight line | A reservoir build-up flattens with time. This did not |   |   |   |   |
| hourly rate 18:00 to 19:00 | 136.466 | psi/hr | No slowing | EDR\_10s |   |   |   |   |
| hourly rate 19:00 to 20:00 | 149.113 | psi/hr | No slowing | EDR\_10s |   |   |   |   |
| hourly rate 20:00 to 21:00 | 137.065 | psi/hr | No slowing | EDR\_10s |   |   |   |   |
| hourly rate 21:00 to 22:00 | 149.659 | psi/hr | No slowing | EDR\_10s |   |   |   |   |
| hourly rate 22:00 to 23:00 | 136.072 | psi/hr | No slowing | EDR\_10s |   |   |   |   |
| Implied gas rise | 213.036 | ft/hr | Rate of climb / mud gradient | Closed well, gas rising through mud |   |   |   |   |
| Drill pipe pressure projected back to 17:22 | 146.16 | psi | Same straight line read at shut-in time | Removes the effect of rising gas |   |   |   |   |
| Drill pipe reading at 17:35 | 177.857 | psi | 1-minute average | EDR\_10s; DDR 42 gives 178 |   |   |   |   |
| Drill pipe reading at 22:30 | 878.429 | psi | 1-minute average | EDR\_10s; DDR 42 and kill sheet give 880 |   |   |   |   |
| Forecast of reaching the correct limit, made at 18:30 | 2026-07-09 23:17 |   | Line through 17:50 to 18:30 casing readings carried to the correct limit | The break was foreseeable from the gauge by 18:30 |   |   |   |   |
| The break |   |   |   |   |   |   |   |   |
| Highest casing pressure | 959 | psi | Maximum, 17:22 to 02:30 | EDR\_10s |   |   |   |   |
| Last steady reading before the drop | 957 | psi |   | EDR\_10s, 23:01:40 |   |   |   |   |
| Time of that reading | 2026-07-09 23:01 |   | Pressure falls at every 10-second reading afterwards | EDR\_10s |   |   |   |   |
| Casing pressure 1 minute later | 866 | psi |   | EDR\_10s |   |   |   |   |
| Casing pressure at 23:15 | 518 | psi | 1-minute average | EDR\_10s |   |   |   |   |
| Trip tank change over the drop | -0.0194 | bbl | After less before | Nothing came out at surface |   |   |   |   |
| Pump strokes during the drop | 0 |   | Pumps were off | EDR\_10s |   |   |   |   |
| Pressure at the shoe at the break | 8274.76 | psi | Casing pressure + 12.9 ppg mud to 10,909 ft | Assumes no gas above the shoe yet (see below) |   |   |   |   |
| Same, as mud weight | 14.587 | ppg |   | Compare with leak-off on Shoe\_Test |   |   |   |   |
| Difference from leak-off | -0.013 | ppg |   |   |   |   |   |   |
| Pressure at the shoe after the drop | 13.8131 | ppg | 12.9 + 23:15 casing pressure / (0.052 x 10,909) | Compare with 10-minute shut-down value on Shoe\_Test |   |   |   |   |
| Top of gas at 23:01, if it started on bottom | 11176 | ft | Base of sand less gas height less rise since 17:22 | Below the shoe, so the assumption holds. If gas had passed the shoe, each 100 ft of it would lower the figure above by 0.1 ppg |   |   |   |   |
| After the break |   |   |   |   |   |   |   |   |
| Casing pressure, average 23:30 to 01:37 | 514.018 | psi | Never rebuilt. A resealed fracture would have climbed again at the earlier rate | EDR\_10s |   |   |   |   |
| Casing pressure, highest 23:15 to 01:37 | 554 | psi |   | EDR\_10s |   |   |   |   |
| What it would have reached by 01:37 if resealed | 856.208 | psi | 23:15 value + climb rate x 2.37 hr |   |   |   |   |   |
|   |   |   |   |   | 5-min time | Drill pipe, psi | Casing, psi | Correct limit, psi |
|   |   |   |   |   | 2026-07-09 17:00 | 0 | 0 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:05 | 0 | 0 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:10 | 0 | 0 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:15 | 0 | 0 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:20 | 0 | 0 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:25 | 114 | 119 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:30 | 160 | 169 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:35 | 178 | 180 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:40 | 192 | 198 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:45 | 201 | 209 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:50 | 217 | 222 | 964.376 |
|   |   |   |   |   | 2026-07-09 17:55 | 227 | 230 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:00 | 238 | 244 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:05 | 252 | 257 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:10 | 259 | 266 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:15 | 270 | 279 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:20 | 282 | 289 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:25 | 297 | 301 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:30 | 303 | 311 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:35 | 317 | 324 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:40 | 329 | 335 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:45 | 341 | 346 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:50 | 354 | 357 | 964.376 |
|   |   |   |   |   | 2026-07-09 18:55 | 364 | 369 | 964.376 |
|   |   |   |   |   | 2026-07-09 19:00 | 377 | 377 | 964.376 |

… (90 more rows in the original file)

(1 chart on this sheet)

**Sheet: Pore\_Pressure**

| Lower Morrow pressure |   |   |   |   |
|---|---|---|---|---|
| Was the sand abnormally pressured? Estimates set against the 14.2 ppg in the notice of loss. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Building blocks |   |   |   |   |
| Mud pressure at the sand, hole full | 8664.96 | psi | 0.052 x 12.9 x vertical depth |   |
| Gas density at the sand | 17.4498 | lb/cu ft | 2.70 x gravity x P / (z x T) | 8,500 psi assumed for P |
| Gas gradient | 0.1212 | psi/ft |   |   |
| Open hole capacity, no pipe | 0.0364 | bbl/ft | 6.125 squared / 1029.4 | Bit was at 7,420 ft, so there was no pipe beside the gas |
| Height of gas at shut in | 589.968 | ft | 21.5 bbl / capacity |   |
| Estimate A: from the shut-in pressure |   |   |   |   |
| Mud pressure lost to gas | 324.258 | psi | Gas height x (mud gradient less gas gradient) |   |
| Morrow pressure, A | 8486.86 | psi | Pressure at shut-in time + mud column - gas loss |   |
| Morrow pressure, A | 12.6349 | ppg |   |   |
| Estimate B: from when the well began to flow |   |   |   |   |
| Morrow pressure, B | 8484.02 | psi | Well sat still with 12 bbl of gas in it, then began to flow. At that moment sand pressure = well pressure | Trip |
| Morrow pressure, B | 12.6306 | ppg |   |   |
| Limits from no-flow periods |   |   |   |   |
| Pumps off 14 min with the bit in the sand, no flow | 12.9 | ppg | Sand pressure cannot exceed the mud | DDR 41, 19:55 July 8; recorder 19:53:10 to 20:07:20 |
| Pumps off 25 min, no flow | 12.9 | ppg | Same | DDR 41, 04:00 July 9; recorder |
| Flow check on bottom 20 min, no flow | 12.9 | ppg | Same | DDR 42, 12:00 July 9; recorder |
| Sidetrack drilled through the sand, no trouble | 13 | ppg | Same, about 90 ft away | Sims interview. Sidetrack daily reports not in our file |
| Offset wells |   |   |   |   |
| Well | Pressure, psi | Depth TVD, ft | Mud-weight equivalent, ppg = psi / (0.052 x TVD) | Source: Drilling Program sec. 2 |
| Harms 1-16 | 8384 | 12902 | 12.4966 | Formation tester 2023, 0.4 mi W |
| Lueck 3-21 | 8562 | 12960 | 12.7048 | 72 hr shut-in 2019, 0.9 mi S |
| Boyd Trust 1-15 | 8502 | 12874 | 12.7 | DST 2017, 1.0 mi E |
| Pyeatt 2-17 | 8274 | 12831 | 12.4009 | Formation tester 2021, 1.4 mi W |
| Kephart 1-9 (1.1 mi N) was drilled with 13.6 ppg mud in 2011, but no pressure was measured. A mud weight is a choice, not a measurement, so it is not used here. |   |   |   |   |
| Offset range, low | 12.4009 | ppg |   |   |
| Offset range, high | 12.7048 | ppg |   |   |
| The 14.2 ppg in the notice |   |   |   |   |
| Kill sheet result repeated | 14.1996 | ppg | 12.9 + 880 / (0.052 x 13,022) | Kill sheet. Valid only with the bit on bottom, pipe full, and before gas rises |
| How far short 12.9 ppg mud would have been, if 14.2 were right | 872.928 | psi | (14.2 - 12.9) x 0.052 x depth | The sand would have flowed as soon as it was drilled. It did not, three times |
| How far short 13.0 ppg sidetrack mud would have been | 805.758 | psi | (14.2 - 13.0) x 0.052 x depth |   |
| Actual margin of mud over sand pressure, estimate A | 178.098 | psi |   |   |
| Same, as mud weight | 0.2651 | ppg |   |   |
| Sensitivity of estimate A, ppg (gas volume across, shut-in pressure down) |   |   |   |   |
| Shut-in pressure, psi | 18 bbl | 21.5 bbl (used) | 25 bbl |   |
| 146.16 | 12.7135 | 12.6349 | 12.5563 |   |
| 177.857 | 12.7606 | 12.682 | 12.6035 |   |

**Sheet: Swab**

| Suction from pulling the pipe |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Standard steady-state estimate of swab pressure at the recorded pipe speed. An order-of-magnitude check, not a measurement. |   |   |   |   |   |   |   |
| Item | Value | Unit | Basis |   |   |   |   |
| Pull speed, peak, first stand | 1.88 | ft/s | Recorder bit depth 12:25:00 to 12:25:30 |   |   |   |   |
| Same | 112.8 | ft/min |   |   |   |   |   |
| Power-law n | 0.6163 |   | From PV 24 and YP 21 |   |   |   |   |
| Power-law K | 0.9638 | lb/100 sq ft |   |   |   |   |   |
| Section | Length, ft | Hole ID, in | Pipe OD, in | Mud speed, ft/s | Bingham loss, psi | Power-law loss, psi | Basis: mud speed = (0.45 + OD^2/(ID^2-OD^2)) x pipe speed |
| Collars in open hole | 360 | 6.125 | 4.75 | 3.6827 | 44.3205 | 37.0896 | 360 ft = 12 collars x 30 ft (assumed joint length) |
| Heavyweight in open hole | 580 | 6.125 | 4 | 2.2441 | 35.5764 | 21.7879 |   |
| Drill pipe in open hole | 1180 | 6.125 | 4 | 2.2441 | 72.3796 | 44.327 |   |
| Drill pipe in casing | 10940 | 6.184 | 4 | 2.1984 | 646.974 | 388.221 |   |
| Total suction, Bingham | 799.251 | psi |   |   |   |   |   |
| Total suction, power law | 491.426 | psi |   |   |   |   |   |
| Margin available | 178.098 | psi |   |   |   |   |   |
| Both estimates are roughly three to four times the margin or more, and neither includes the tight hole from 12,960 to 12,500 ft (20,000 to 35,000 lb overpull, DDR 42), which would add to the suction. Steady-state methods tend to overstate, so we rely on the direct evidence, the missing 12 bbl, and … |   |   |   |   |   |   |   |

**Sheet: Kill**

| Did the kill mud break the shoe? |   |   |   |   |
|---|---|---|---|---|
| Tests the statement in the notice that the shoe broke at 02:05 on July 10 because 14.7 ppg mud was being circulated. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Timing |   |   |   |   |
| Kill pumping starts | 2026-07-10 01:38 |   | First non-zero pump strokes | EDR\_10s |
| Shoe break to start of pumping | 156.333 | min |   | Break came first |
| Pumped by 02:05 | 65.1265 | bbl | Sum of strokes/min x 0.0707 / 6 readings per min | EDR\_10s |
| Drill string volume, surface to bit | 75.6939 | bbl | Drill pipe + heavyweight (2-9/16 in. bore assumed) + collars | Kill sheet used 80 bbl (drill pipe bore all the way) |
| Kill mud still inside the pipe at 02:05? | Yes |   | Pumped volume less than string volume | No kill mud had reached the annulus, let alone the shoe |
| Total pumped | 100.806 | bbl | Same | DDR 42 gives 101 |
| Fall in active pits while pumping | 100.985 | bbl | Before less after | Equal to volume pumped: nothing came back from the first stroke |
| Highest casing pressure while pumping | 540 | psi |   | Well below the 957 psi at the break |
| Was 14.7 ppg needed? |   |   |   |   |
| Mud weight to balance the sand, estimate A | 12.6349 | ppg |   | Pore\_Pressure |
| Mud already in the hole | 12.9 | ppg | Already heavier than the sand needed |   |
| Barite to raise 440 bbl from 12.9 to 14.7 ppg | 573.517 | sacks | 1470 x (W2-W1)/(35-W2) lb/bbl | DDR 42: 240 + 1,100 - 765 left = 575 used |
| Barite on location at start of shift | 240 | sacks | Program sec. 4 calls for 800 below 12,000 ft | DDR 41. July 7 load cancelled (DDR 40) |
| Wait for barite, shut in to truck | 5.9667 | hours | 17:22 to 23:20 | DDR 42 |

**Sheet: Options**

| What could have been done, and lessons for the 3-16 |   |   |   |   |
|---|---|---|---|---|
| Checks that holding bottom pressure constant while gas rose (bleeding mud through the choke) was within the strength of the shoe. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Bleeding mud to let the gas expand (volumetric method) |   |   |   |   |
| Safety margin held over sand pressure | 150 | psi | Typical working margin | Our assumption |
| Expansion of gas from bottom to shoe | 1.15 | times | Rounded up from the pressure ratio two rows below | Our assumption, conservative |
| Pressure at shoe when gas top arrives | 7662.56 | psi | Bottom pressure less mud and gas between sand and shoe | Worst moment for the shoe |
| Pressure ratio, bottom to shoe | 1.1272 | times | Check on the expansion assumption |   |
| Same, as mud weight | 13.5078 | ppg |   |   |
| Room below shoe strength | 619.577 | psi |   |   |
| Mud to bleed by the time gas reaches the shoe | 3.2251 | bbl | Volume of expansion |   |
| Room in the trip tank | 23.1033 | bbl | 50 bbl tank less 26.9 |   |
| Time casing pressure passed 100 psi below the correct limit | 2026-07-09 22:21 |   | Straight-line fit of casing pressure, 17:58 to 23:01:30 | EDR\_10s |
| Time to strip back to bottom, as later done | 14.25 | hours | 7,420 to 13,020 ft | DDR 44. Too long on its own, so bleeding had to come first |
| Red Fork pressure near the 2-16: ceiling for planning the 3-16 |   |   |   |   |
| Pressure if fully charged from the Morrow | 8188.51 | psi | Morrow pressure less the weight of a gas column | Upper limit at the wellbore. Actual charge unknown |
| Same, as mud weight | 15.0614 | ppg |   | The rock would break first, so about 14 to 14.6 is the practical ceiling |
| Original Red Fork expectation | 7.5 to 8.0 | ppg |   | Drilling Program sec. 1 |
| Only stated mud weight near that depth | 10.2 | ppg | To drill out 7 in. The program gives no weight for the 8-3/4 in. hole | Drilling Program sec. 4 |
| Kick size a 14.6 ppg shoe can stand with 12.9 ppg mud (3-16, same casing plan) |   |   |   |   |
| Sand at 12.9 ppg (swab only) | 36.6736 | bbl | Allowable gas height x open-hole annulus beside 4 in. pipe | Simplified: gas at the shoe, no expansion credit, gauge hole, no safety factor |
| Sand 0.5 ppg above the mud | 23.9017 | bbl | Allowable gas height x open-hole annulus beside 4 in. pipe | Simplified: gas at the shoe, no expansion credit, gauge hole, no safety factor |

**Sheet: TempNoise**

| Temperature and noise logs, three runs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Averages over depth intervals, from the full log on sheet LAS. Excess = logged temperature less normal temperature at that depth. |   |   |   |   |   |   |   |   |   |   |
| Interval | From, ft | To, ft | Run 1 excess, deg F | Run 2 excess, deg F | Run 3 excess, deg F | Run 1 noise, mV | Run 2 noise, mV | Run 3 noise, mV | Run 2 / Run 1 noise | Reading |
| Above all flow (baseline) | 9800 | 10000 | 0.0058 | -0.0371 | -0.0932 | 14.7502 | 14.6045 | 13.9129 | 0.9901 | Normal temperature, background noise 14 mV |
| Cherokee gas sand | 10120 | 10148 | -0.1115 | -0.1084 | 0.0327 | 15.2828 | 16.0621 | 13.9552 | 1.051 | No flow into or out of this sand |
| Just above Red Fork | 10250 | 10400 | 0.461 | 1.0065 | 1.2763 | 24.1702 | 20.8993 | 14.1768 | 0.8647 | Small warming that grows run to run above Red Fork, silent by run 3. See report section 4 |
| Red Fork sand | 10468 | 10502 | 16.0357 | 14.3803 | 5.066 | 893.703 | 610.634 | 13.9771 | 0.6833 | Loudest point above the shoe. Heating stops here: the gas leaves here |
| Behind casing, shoe to Red Fork | 10550 | 10850 | 17.478 | 15.1596 | 5.0752 | 144.221 | 103.336 | 14.3216 | 0.7165 | Hot and noisy above the shoe: flow continues up past the shoe |
| Casing shoe | 10925 | 10955 | 16.7879 | 14.5102 | 4.8621 | 454.616 | 305.955 | 14.3032 | 0.673 | Noise peak where flow turns the corner at the shoe |
| Open hole, shoe to Morrow | 11100 | 12800 | 11.8139 | 10.26 | 3.4744 | 135.507 | 97.0646 | 14.2126 | 0.7163 | Steady noise along the hole |
| Lower Morrow sand | 12938 | 12972 | -4.0524 | -3.3575 | 0.0299 | 991.923 | 663.271 | 14.3829 | 0.6687 | Cooling from expanding gas, loudest point: the gas enters here |
| Noise peaks | From, ft | To, ft | Run 1 depth | Run 2 depth | Run 3 depth | Run 1 peak | Run 2 peak | Run 3 peak | Run 2 / Run 1 |   |
| Red Fork | 10400 | 10600 | 10486 | 10486 | 10582 | 1277.6 | 880.3 | 17 | 0.689 |   |
| Shoe | 10900 | 11000 | 10940 | 10940 | 10958 | 749.5 | 493.5 | 16.8 | 0.6584 |   |
| Lower Morrow | 12900 | 13000 | 12953 | 12953 | 12956 | 1535 | 1030.3 | 17.7 | 0.6712 |   |
| Run 1: July 12, 14:10 to 18:25. Run 2: July 14, 16:05 to 20:10. Run 3: July 17, 08:15 to 12:20. Source: LAS file header. Logged inside the drill string, so the tools cannot tell directly which side of the 7 in. casing the sound came from. The casing held 1,000 psi for 30 minutes on July 19 (DDR … |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Cooling**

| Had the flow stopped on July 13? |   |   |   |   |
|---|---|---|---|---|
| If the flow had stopped with the barite pill, the hole would already have cooled a long way by run 2. Run 3 shows how fast it cools once flow really stops. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Times (logging tool near 10,700 ft, mid-way between shoe and Red Fork) |   |   |   |   |
| Run 2 passes 10,700 ft | 2026-07-14 19:31 |   | Time at bottom less 2,300 ft at 60 ft/min | LAS header |
| Run 3 passes 10,700 ft | 2026-07-17 11:41 |   | Same | LAS header |
| Barite pill in place | 2026-07-13 11:10 |   |   | DDR 46 |
| Cement in place | 2026-07-15 23:40 |   |   | DDR 48 |
| Pill to run 2 | 32.3611 | hours |   |   |
| Cement to run 3 | 36.0278 | hours | Nearly the same waiting time |   |
| Direct comparison |   |   |   |   |
| Excess heat left at run 2, as share of run 1 | 0.8674 |   | Average 10,550 to 10,850 ft | TempNoise |
| Excess heat left at run 3, as share of run 2 | 0.3348 |   | Same | TempNoise |
| Excess expected at run 2 if flow had stopped with the pill | 5.8514 | deg F | Run 1 excess x run 3 share |   |
| Excess actually logged at run 2 | 15.1596 | deg F |   |   |
| Cross-check with heat conduction in rock (line-source solution) |   |   |   |   |
| Thermal diffusivity of rock | 0.04 | sq ft/hr | Typical for sand and shale | Our assumption |
| Hole radius | 0.2552 | ft |   |   |
| Share left at run 3 if flow stopped with the cement | 0.3045 |   | ln((tp+dt)/dt) / (ln(4 a tp / r^2) - 0.577) | Compare with the logged share two blocks up |
| Share left at run 2 if flow had stopped with the pill | 0.2694 |   | Same | Compare with the logged share at run 2 |
| Noise needs no such reasoning: a stopped flow makes no sound. Run 2 noise was about two-thirds to 70 percent of run 1 at every point of the path, three days after the break and 33 hours after the pill. Run 3 noise was background everywhere. |   |   |   |   |

**Sheet: Dates**

| Out of control, and back under control |   |   |   |   |
|---|---|---|---|---|
| The meanings used are those in Section II (a), (b) and (c) of the policy extract. |   |   |   |   |
| Item | Value | Unit | Formula in words / basis | Source or note |
| Out of control |   |   |   |   |
| Our finding | 2026-07-09 23:01 |   | Shoe breaks and flow between zones begins | ShutIn |
| Notice of loss | 2026-07-09 17:22 |   | Rams closed. Gas was in the bore but held by the preventers | Notice of loss |
| Our finding is later by | 5.6611 | hours |   |   |
| Under control |   |   |   |   |
| Gauges at zero | 2026-07-13 15:00 |   |   | DDR 46 |
| Run 2 reaches bottom, flow still heard | 2026-07-14 20:10 |   | Last direct proof of flow | LAS header; TempNoise |
| Annulus still losing 6 bbl/hr until | 2026-07-15 18:00 |   |   | DDR 48 |
| Heavy mud and cement pumping starts | 2026-07-15 20:30 |   | Earliest the flow could have stopped | DDR 48 |
| Cement in place: our finding | 2026-07-15 23:40 |   | Pump pressure had risen 700 psi over the last 60 bbl; annulus then rose to the flowline | DDR 48 |
| Annulus static and full | 2026-07-16 00:30 |   | Latest. No loss and no flow from here on | DDR 48, 49 |
| Run 3 reaches bottom, silent | 2026-07-17 12:20 |   | First direct proof of no flow | LAS header; TempNoise |
| Notice of loss | 2026-07-19 06:30 |   | Abandonment plug tested | Notice of loss; DDR 52 |
| Length of time out of control |   |   |   |   |
| Our finding | 144.639 | hours |   |   |
| Our finding | 6.0266 | days |   |   |
| Shortest, if it stopped at 20:30 | 141.472 | hours |   |   |
| Longest, if it stopped at 00:30 | 145.472 | hours |   |   |
| Notice of loss | 229.133 | hours |   |   |
| If July 13, 15:00 were used | 87.9722 | hours |   | Not supported by run 2 |

… (4 more sheets in the original file: Annulus, Notice\_Check, EDR\_10s, LAS)

## Harms\_2-16\_Engineering\_Report.docx

[Open the file](output/Harms_2-16_Engineering_Report.docx) · Word document, 767 KB

**Galloway Energy Loss Consultants**

Harms 2-16: what happened and why

**To** Anita Campbell, Claims Manager, Great Bend Energy Underwriters, Inc.  
**Copy** Jeanette Roberts, Great Bend Energy Underwriters, Inc.  
**From** Theresa Ryan, Galloway Energy Loss Consultants  
**Date** August 21, 2026  
**Re** Washita Draw Operating, LLC, Harms 2-16, Custer County, Oklahoma. Your GB-26-0317, our GEL-26-041

#### Summary for the committee

**What caused it?** The crew pulled the drill pipe out of the hole with no pumps running, and the suction drew gas into the bottom of the well. The check that should have caught this compared the mud going into the hole against figures for a smaller pipe, so a 12-barrel shortfall looked normal. The well was then closed in with the bit more than a mile off bottom. The trapped gas rose, and pressure climbed for five and a half hours without being relieved. The pressure limit posted on the rig was about three times too high. The rock at the bottom of the casing broke. The gas sand was not abnormally pressured, and the heavy mud mixed to kill the well did not break the rock. That mud was pumped later.

**When was it out of control?** From **11:01 p.m. on Thursday, July 9**, to **11:40 p.m. on Wednesday, July 15, 2026**: just over six days. We are sure of the first time to within a minute or two. We are confident of the second date. The time could be as early as 8:30 that evening or as late as 12:30 the next morning.

**Where did the gas come from, and where did it go?** It came from the lower Morrow sand, the well's target, at about 12,950 feet. It went up the hole, past the bottom of the casing at 10,940 feet, and on up behind the casing into the Red Fork, an older producing sand at about 10,485 feet.

**Could it have been stopped?** Yes. The best chance was in the first hour of pulling pipe, when the hole was already taking too little mud. The last was between 5:22 p.m., when the well was closed in, and 11:01 p.m., when the rock broke.

**What now?** Before the 3-16 spuds, Washita Draw needs to find out whether the Red Fork now holds high-pressure gas, correct its pipe-pulling checks and its pressure limit, and have a plan for gas that enters with the bit off bottom. On the 2-16, there is still gas pressure, about 180 psi, outside the casing. Nobody has explained it or tested the cement there. Both should be done before the well is completed.

#### 1. The well and the words

The rest of this report gives the evidence behind page one, in the order of your five questions. Times from here on use the 24-hour clock, Central Daylight Time, as on the rig recorder. Depths are measured along the hole. Every figure traces to a source and a formula: Appendix B lists the main ones, and the workbook, Harms_2-16_Calculations.xlsx, shows the working.

(picture: Cross-section of the well showing gas entering at the lower Morrow, passing the casing shoe and leaving at the Red Fork sand)

Figure 1. The well and the path the gas took, not to scale. The question mark is the unexplained pressure discussed in section 6.

| **Word**            | **Meaning here**                                                                                                                                      |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mud weight (ppg)    | Pounds per gallon. The weight of the mud column holds gas back. We also quote rock strength and gas pressure in ppg so they can be compared directly. |
| Shoe                | The bottom of the 7-inch casing, at 10,940 ft. The rock just below it is the weakest point in a closed-in well.                                       |
| Hole fill           | Mud added to replace the steel pulled out. If the hole takes less than the steel removed, something else has come in.                                 |
| Swabbing            | Suction below pipe being pulled upward, like a syringe plunger.                                                                                       |
| Trip tank           | The small measured tank used to fill the hole on a trip.                                                                                              |
| Underground blowout | Flow from one rock layer to another through the well, below ground, where closing the blowout preventers cannot stop it.                              |

#### 2. What caused it

**Gas was drawn in while the pipe was being pulled.** Before the trip the well was sound. The pumps were off and the pipe still from 12:00 to 12:25 on July 9, and nothing flowed. The crew then pulled 60 stands with no pumping, through tight hole from 12,960 to 12,500 ft that needed 20,000 to 35,000 lb of extra pull. The Morrow sand lies at the bottom of that interval. A standard estimate of the suction at the recorded speed is roughly 500 to 800 psi. The mud had only about 180 psi in hand over the sand. The estimate is rough, but the missing mud is direct evidence.

**The trip sheet hid it.** The sheet assumed the pipe displaces 0.0037 bbl per foot. That matches the 3-1/2 in. string the program says was to be laid down at the 7-inch casing point. The 4 in. pipe in the hole displaces 0.0058. The crew's own fill on the July 18 trip gives 0.0057. The driller told us he uses the same spreadsheet on every well and changes only the name and date. By 60 stands the hole should have taken 32.6 bbl. It took 20.6. **Twelve barrels of gas were already in the well when the sheet was signed off as within one barrel.** Even on the wrong figure, the sheet showed the hole 2.6 bbl short near the shoe.

(picture: Two charts: hole fill shortfall reaching 12 barrels, and trip tank gain of 9.5 barrels by 17:22)

Figure 2. Left: mud the hole should have taken, what the sheet expected, and what it took. Right: trip tank gain while the pipe stood still at 7,420 ft. Sources: trip sheet and rig recorder.

**The flow was slow to be seen.** The trip tank began to rise at about 16:42, while the crew serviced the top drive. Flow was seen at 17:05 and the well was closed in at 17:22, 40 minutes after the first sign. Another 9.5 bbl had come in, for a total of about 21.5 bbl. The kill sheet recorded only the 9.5. The blowout preventers held.

**Pressure then climbed until the rock broke.** From about 18:00 casing pressure rose in a straight line at 143 psi an hour. A sand feeding a closed well levels off. A steady climb is what gas does when it rises through mud in a closed well and cannot expand. The choke stayed shut. The company man told us he did not want to let more gas in, and that he decided to wait for barite rather than go back to bottom.

**The posted limit was wrong twice.** The crew was working to a maximum casing pressure of 2,836 psi. That was the peak of the June 25 shoe test, reached after the rock had begun to give way. The pressure stopped rising in a straight line at 2,496 psi, which puts the shoe's strength at 14.6 ppg, not 15.2 (Figure 4). The posted figure also applied only to the 10.2 ppg mud in the hole that day. With the 12.9 ppg mud in use on July 9, the limit was **964 psi**. At 23:01:40, with the pumps off, casing pressure reached **957 psi** and collapsed (Figure 3). That put 14.6 ppg on the shoe, the strength the test had shown.

(picture: Casing and drill pipe pressure climbing to 957 psi at 23:01 then collapsing to about 500 psi)

Figure 3. Shut-in pressures, July 9 to 10. The shoe broke 2 hours 36 minutes before any kill mud was pumped. Source: rig recorder, 10-second readings.

(picture: Shoe test pressure against volume, with leak-off at 2,496 psi and peak at 2,836 psi)

Figure 4. Casing shoe test, June 25. Source: shoe test report.

##### The pressure was not abnormal

The notice of loss says the Morrow proved to be at 14.2 ppg. That comes from the 880 psi drill pipe reading at 22:30. The method works only with the bit on bottom, and before the gas has begun to rise. Here the bit was 5,640 ft off bottom and the gas had been rising for five hours. The evidence points the other way:

- The sand stood open against 12.9 ppg mud with the pumps off for 14, 25 and 25 minutes on July 8 and 9. It did not flow. At 14.2 ppg the mud would have been about 870 psi too light, and the well would have flowed at once.

- Taking out the effect of the rising gas, the shut-in pressure gives a Morrow pressure of about **12.6 ppg**, or 8,490 psi. The point at which the well began to flow on its own gives the same figure. Allowing for error in the gas volume and gauge readings, the range is 12.5 to 12.8.

- Four nearby wells measured 12.4 to 12.7 ppg. A fifth, the Kephart 1-9, was drilled with 13.6 ppg mud, but its pressure was never measured.

- Washita Draw tells us the sidetrack went through the same sand, about 90 ft away, with 13.0 ppg mud and no trouble.

The mud already in the hole was heavy enough. The well needed the gas taken out, not heavier mud.

##### The kill mud did not break the shoe

Pumping began at 01:38 on July 10, 156 minutes after the break. By 02:05, the time given in the notice, 65 bbl had been pumped and the drill string holds at least 75. No kill mud had yet left the bit. The pits fell by 101 bbl while 101 bbl was pumped, so the well was losing everything from the first stroke. Pumping with the bit at 7,420 ft could not have controlled it by then. Appendix A compares the rest of the notice with the record.

##### From the break to the lost hole

| **Date**                | **What happened**                                                                                                                      |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| July 9, 23:01           | Shoe breaks. Underground flow begins                                                                                                   |
| July 10, 01:38 to 02:20 | 101 bbl of 14.7 ppg kill mud pumped. None returned                                                                                     |
| July 11                 | Pipe stripped back to 13,020 ft against pressure. It stuck there and could not be pulled free                                          |
| July 12                 | Log run 1: gas flowing from the Morrow, past the shoe, to the Red Fork                                                                 |
| July 13                 | 45 bbl of 18.5 ppg barite pill pumped at 10:20 to 11:10. Both gauges read zero by 15:00                                                |
| July 14                 | Log run 2: still flowing, somewhat less                                                                                                |
| July 15, 20:30 to 23:40 | 250 bbl of 13.4 ppg mud and 105 bbl of cement pumped. Flow stops                                                                       |
| July 17 to 19           | Log run 3 silent. Pipe cut loose at 11,120 ft, plug set and tested. The hole below 10,950 ft is abandoned and sidetracked from July 21 |

#### 3. When it was out of control, and when it was back

We used the meanings in Section II of the policy extract and nothing else in it. In short, a well is out of control only while there is continuous, uncontrollable flow, either above ground or from one layer to another, that closing the blowout preventers cannot stop. Gas held in the well by the preventers does not count. A well is under control when the flow stops, is stopped, or can be safely stopped, whichever comes first.

##### Out of control: July 9 at 23:01

At 17:22 the preventers closed and held, and flow stopped. That was a well with gas in it, not yet a well out of control as defined. At 23:01:40 the shoe broke and fluid began leaving the well underground. Casing pressure fell by 439 psi in 14 minutes with nothing coming out at surface. It never rebuilt, as it would have done had the break healed. The first log, on July 12, found gas flowing past that point. We are **very confident** of this, to within a minute or two.

##### Under control: July 15 at 23:40

There are three candidates: July 13, when both gauges read zero after the barite pill; July 15, when cement was pumped; and July 19, when the abandonment plug was tested. The three temperature and noise logs in Figure 5 decide it.

**July 13 is too early.** Run 2 was made on the evening of July 14, more than a day after the gauges went to zero, and the well was still flowing:

- Noise was still about 70 percent of run 1 all along the path, and at least six times background everywhere. Flow that has stopped makes no noise.

- The Morrow was still being chilled by expanding gas.

- The daily report put the remaining warmth down to "residual heat." It was not. Between the shoe and the Red Fork, 87 percent of the excess heat was still there 32 hours after the pill. After the cement, the well lost two-thirds of it in 36 hours. Had the flow stopped with the pill, run 2 should have read about 6°F above normal. It read 15°F.

- The annulus was drinking 5 to 7 bbl of mud an hour. That mud was going somewhere.

Zero on the gauges meant only that the mud column outweighed the pressure where the fluid was leaving, two miles down. It could not show whether gas was still crossing from one sand to the other. The pill slowed the flow. It did not stop it.

(picture: Three log panels by depth for runs 1, 2 and 3)

Figure 5. Temperature and noise logs. Left: temperature as logged. Center: temperature above normal for the depth. Right: noise. Runs 1 and 2 show the same flow from the Morrow, past the shoe, to the Red Fork. Run 3 is silent. Source: log data file.

**July 15 fits everything.** Until 18:00 that day the annulus was still losing 6 bbl an hour. From 20:30 the crew pumped 250 bbl of 13.4 ppg mud and then 105 bbl of cement through the bit. Pump pressure rose 700 psi over the last 60 bbl. The cement was in place at 23:40. The annulus then rose to the top by itself and from 00:30 stood full, with no loss and no flow, through all of July 16. Run 3, on July 17, was silent over its whole length.

**July 19 is too late.** By then the flow had been stopped for three days. The work in between was freeing and backing off pipe and setting the plug for the sidetrack.

| **Candidate**      | **What the record shows**                                                    | **Finding**           |
|--------------------|------------------------------------------------------------------------------|-----------------------|
| July 13, 15:00     | Gauges zero. Run 2, 29 hours later, still hears flow                         | Not under control     |
| **July 15, 23:40** | **Cement in place, losses stop, annulus fills and stays full. Run 3 silent** | **Under control**     |
| July 19, 06:30     | Plug tested. Nothing had flowed since July 15                                | Already under control |

That makes 144.6 hours, or 6.0 days. The notice of loss claims 229 hours. We are **highly confident of the date**. The time is our best estimate: the flow could have stopped at any point after pumping began at 20:30, and had certainly stopped by 00:30. We also asked whether the flow could have been safely stopped any sooner, since the definition turns on that too. The one earlier attempt, the pill, did not work, and the 13.4 ppg mud and the cementing crew were not ready until that evening. We found nothing to support an earlier time. The rig recorder file we hold ends at noon on July 10. The recorder data and cementing chart for July 15 would fix the minute.

#### 4. Where the gas came from and where it went

**Source: the lower Morrow sand, 12,938 to 12,972 ft.** Gas cools when it expands out of the rock. In runs 1 and 2 the well is about 5 to 6°F below normal at the sand, with the loudest noise of the whole log at 12,953 ft. No other sand shows this.

**Exit: the Red Fork sand, 10,468 to 10,502 ft.** The daily report for July 12 says gas was moving from the Morrow "to the shoe." The log shows it went further. Noise peaks at the shoe, where the flow turned the corner, then carries on up and peaks again at 10,486 ft in the Red Fork. Just above that, both noise and temperature fall away to normal. The Red Fork has produced since 1984 and is partly depleted, so it was an easy place for the gas to go. The thin Cherokee gas sand above it, at 10,120 ft, shows nothing.

**Route above the shoe: outside the 7-inch casing.** The log was run inside the pipe and cannot show this directly. But on July 19 the casing above 10,888 ft, which includes the Red Fork depth, held a 1,000 psi test for 30 minutes. It has no hole for the gas to use. That leaves the cemented space behind it. When that cement was placed on June 23, part of the returns was lost over the last 60 bbl, and no bond log was run to check it.

**What we cannot say is how much gas moved.** These logs show that gas flowed and where, not the rate. We have given no volume because nothing in the file supports one.

One small feature needs watching. Between about 10,250 and 10,400 ft, just above the Red Fork, the well warmed slightly from run to run, from 0.5 to 1.3°F above normal on average, even as everything below it cooled. It was silent by run 3. It may be nothing more than spreading heat. It may also mean a little gas worked its way higher behind the casing, which would fit the gauge pressure described in section 6.

#### 5. Where it could have been stopped

There were four points. The first and last matter most.

| **When**                                            | **What the record showed**                                                                                                                                                            | **What would have stopped it**                                                                                                                                      | **Would it have worked?**                                                                                                                                                              |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. July 9, 12:50 to 13:29.** First 5 to 15 stands | Hole short by 1.8 bbl after 5 stands and 5.1 bbl after 15. The sheet itself showed 0.8 and 2.2                                                                                        | Stop, run back to bottom, circulate the gas out. Pump while pulling through the tight hole                                                                          | **Almost certainly.** Small gas volume, bit near bottom, adequate mud. A few hours lost                                                                                                |
| **2. 13:58 to 14:13.** Bit at the shoe              | Hole short by about 7 bbl. The records claim a 10-minute flow check. The recorder shows the pipe still for 3.7 minutes, an ordinary connection, and three more stands pulled by 14:10 | A real flow check, and acting on the shortfall                                                                                                                      | **Likely,** if the shortfall was acted on. A flow check alone might have looked dead: the well stood still at 16:30 with 12 bbl of gas in it                                           |
| **3. 16:42 to 17:22.** Pipe standing at 7,420 ft    | Trip tank up 1 bbl by 16:51, 14 minutes before the flow was seen                                                                                                                      | A trip tank alarm and quicker closing                                                                                                                               | **Helpful, not enough.** Less gas in the well, but still 12 bbl and the bit off bottom                                                                                                 |
| **4. 17:22 to 23:01.** Well closed in               | Pressure climbing steadily. By 18:30 a straight line on the gauge pointed to the correct limit at about 23:15                                                                         | Bleed small amounts of mud through the choke to let the gas expand, hold bottom pressure steady, then work back to bottom and circulate it out with the mud on hand | **Probably.** The load on the shoe would have peaked near 13.5 ppg against its 14.6. Only about 3 bbl had to be bled before the gas reached the shoe. It takes care and a drilled crew |

With the right limit on the board, the crew would have seen casing pressure within 100 psi of it by about 22:20. Waiting for barite added to the loss. Mud heavy enough was already in the hole, but the kill sheet called for 14.7 ppg and there were only 240 sacks on location. The program calls for 800 below 12,000 ft, and a load had been cancelled on July 7. We see nothing the rig had on hand after 23:01 that would have stopped it.

#### 6. Before the 3-16 spuds, and what is left on the 2-16

The 3-16 is due to spud on September 14 with the same rig, the same casing plan and, Washita Draw expects, the same program. The 4-16 and 5-16 follow. The pressure forecast for the Morrow was right and should stand. The way the trip and the shut-in were handled needs to change, and so does one assumption about the rock: **the Red Fork may no longer be depleted near the 2-16.**

##### What Washita Draw needs to do

|     | **Action**                                                                                                                                                                                                                                                                                                            | **What Great Bend should ask to see**                                                                                                                                                                                                                        |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     | **Before spud**                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                              |
| 1   | **Find out what pressure the Red Fork now holds.** It took Morrow gas for six days, and the 3-16 will drill it in 8-3/4 in. hole before the 7-inch is set. Planned as 7.5 to 8.0 ppg, close to the 2-16 it could hold far more, up to the strength of the rock. The program gives no mud weight for that hole section | Shut-in pressures and production from the Red Fork wells in Sections 16 and 21, before and after July 9. Distance from the 2-16 to the 3-16. A revised program that treats the Red Fork as possibly high-pressure. If it is, the casing plan must change too |
| 2   | **Test the 2-16 as set out below.** It is the best evidence on both the Red Fork and the cement design                                                                                                                                                                                                                | Bond log and pressure test results, with interpretation                                                                                                                                                                                                      |
| 3   | **Rebuild the trip sheet for the pipe in the hole,** checked by a second person each time the string changes. Stop and check for flow if 1 bbl short. Go back to bottom if 2 bbl short                                                                                                                                | A completed sheet for each string, with the displacement worked out                                                                                                                                                                                          |
| 4   | **Change how pipe is pulled off bottom.** Set a speed limit from a swab calculation. Pump while pulling through the Morrow and any tight hole. Make a short trip and circulate before pulling out. Hold flow checks with the pipe still for a full 10 minutes                                                         | Revised program. Recorder plot of each flow check                                                                                                                                                                                                            |
| 5   | **Set the pressure limit from leak-off, not the peak,** and recalculate it at every mud weight change                                                                                                                                                                                                                 | Shoe test plot with leak-off marked; a limit table by mud weight                                                                                                                                                                                             |
| 6   | **Write and drill a procedure for gas with the bit off bottom:** bleeding through the choke, getting back to bottom, when a kill sheet is not valid, who makes the call. Keep the safety valve ready to stab. Set a 1 bbl trip tank alarm                                                                             | The procedure, and a record of both crews drilling it                                                                                                                                                                                                        |
|     | **Before drilling out the 7-inch casing**                                                                                                                                                                                                                                                                             |                                                                                                                                                                                                                                                              |
| 7   | **Prove the cement behind the 7-inch** across the Red Fork and above. Repair it if it is poor                                                                                                                                                                                                                         | Bond log, before drilling ahead                                                                                                                                                                                                                              |
|     | **Before drilling the Morrow**                                                                                                                                                                                                                                                                                        |                                                                                                                                                                                                                                                              |
| 8   | **Have the 800 sacks of barite on location,** as the program already requires                                                                                                                                                                                                                                         | Daily report entry below 12,000 ft                                                                                                                                                                                                                           |

If the Red Fork proves normal and the cement is good, the same casing plan is workable. A 14.6 ppg shoe with 12.9 ppg mud can stand a gas kick of roughly 24 to 37 bbl, before any safety factor.

##### What is left over on the 2-16

**Gas pressure outside the 7-inch casing.** The gauge on the space between the 7-inch and 9-5/8 in. casing read zero until the blowout. It was found at 35 psi the next day, climbed to 190 psi by July 15, and was still at about 180 psi in early August. Washita Draw thinks it is heat. We do not. When it was bled on July 10 gas came out, and it was back to 35 psi in 40 minutes. The well cooled by two-thirds between July 14 and 17 and the gauge did not fall. The pressure is steady and contained by the wellhead, so we do not count it as continued flow. But it is gas, and it has a source.

(picture: Gauge pressure rising from zero on July 9 to 190 psi on July 15 and steady near 180 psi to August 6)

Figure 6. Pressure between the 7 in. and 9-5/8 in. casing. Sources: daily reports 39 to 54 and Sims interview.

**Untested cement.** Gas traveled up behind the 7-inch casing for six days. Whether the July 15 cement reached and sealed that path is not known.

**What to do, before the well is completed:**

- Bleed the annulus in a controlled way and record how fast it rebuilds. Take a gas sample and compare it with Morrow and Red Fork gas.

- Run a cement bond log and a temperature and noise log inside the 7-inch, from the top of the liner to above 8,500 ft. The program puts the liner top at 10,640 ft. If it was set there, the Red Fork can still be logged through one string of casing. Repair the cement if it is poor.

- Hold off perforating or stimulating the Morrow until both results are in.

**The old hole itself is a low concern.** About 1,900 ft of pipe was left in it, from 11,120 to 13,020 ft. It was cemented, run 3 was silent, and the plug above it was tested.

#### 7. What we are not sure of

| **Question**                                              | **Where we stand**                                                                                                                    | **What would settle it**                                                            |
|-----------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Exact minute the flow stopped                             | Between 20:30 on July 15 and 00:30 on July 16. Best estimate 23:40                                                                    | Recorder data and cementing chart for July 15                                       |
| Exact Morrow pressure                                     | About 12.6 ppg. Very unlikely to be above 12.9                                                                                        | A pressure test in the sidetrack before completion, and the sidetrack daily reports |
| Flow check at the shoe                                    | The recorder shows no pause long enough. Two crew records say it was done. The toolpusher had it second-hand. We rely on the recorder | Nothing in the file. Statements from the floor crew might explain it                |
| How much gas went into the Red Fork, and its pressure now | Unknown                                                                                                                               | Red Fork pressures in nearby wells. A pressure reading in the 3-16                  |
| Source of the 180 psi                                     | Gas, not heat. Which sand it comes from is unknown                                                                                    | Gas sample, bleed and rebuild test, logs                                            |
| State of the cement behind the 7-inch                     | It let gas through from the shoe to the Red Fork. Now unknown                                                                         | Bond log                                                                            |
| Whether bleeding the well on July 9 would have worked     | Probably, on the numbers. It depends on the crew                                                                                      | Cannot be settled after the event                                                   |

The interview notes we used are Galloway's own and unsigned. We have not seen the sidetrack reports or anything written by Dry Creek Well Control. Where a recollection and the recorder differ, we have used the recorder.

This report deals with engineering only. It takes no position on coverage or cost.

Signed:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Theresa Ryan**

Galloway Energy Loss Consultants, Springfield

#### Appendix A. The notice of loss against the record

| **Notice of July 22 says**                                    | **The record shows**                                                                         | **Source**                                     |
|---------------------------------------------------------------|----------------------------------------------------------------------------------------------|------------------------------------------------|
| Out of control from 17:22 on July 9                           | Preventers closed and held at 17:22. Flow between layers began at 23:01                      | Recorder; daily report 42                      |
| Morrow abnormally pressured: 14.2 ppg, 9,615 psi              | About 12.6 ppg, 8,490 psi, in line with the offsets                                          | Daily reports 41, 42; recorder; program sec. 2 |
| Hole fill agreed with calculated displacement                 | The calculation was for smaller pipe. The hole was 12 bbl short                              | Trip sheet; daily reports 39, 51               |
| Flow checked on bottom and at the shoe                        | On bottom, yes. At the shoe the pipe was never still for more than 4 minutes                 | Recorder                                       |
| Shut in promptly when flow was seen                           | 17 minutes after it was seen, 40 after the first sign                                        | Recorder; daily report 42                      |
| Kill mud of 14.7 ppg was needed                               | 12.9 ppg already outweighed the sand                                                         | Workbook, Pore_Pressure                        |
| Shoe had tested to 15.2 ppg                                   | That was the peak. Leak-off was 14.6 ppg                                                     | Shoe test report                               |
| Shoe broke at 02:05 on July 10 while kill mud was circulating | Broke at 23:01 on July 9 with the pumps off. At 02:05 the kill mud was still inside the pipe | Recorder                                       |
| Flowed from the Morrow to the shoe                            | Flowed on past the shoe to the Red Fork                                                      | Logs, runs 1 and 2                             |
| Out of control until July 19, 06:30                           | Flow had stopped by 00:30 on July 16                                                         | Daily reports 48, 49; log run 3                |

#### Appendix B. Main numbers and where they come from

Constants follow the rig's own kill sheet: pressure (psi) = 0.052 × ppg × vertical depth (ft). Vertical depths are 10,909 ft at the shoe and 12,917 ft at the middle of the Morrow sand. The last column gives the workbook cell.

| **Number**                                           | **How we got it**                                                   | **Source**                                | **Workbook**      |
|------------------------------------------------------|---------------------------------------------------------------------|-------------------------------------------|-------------------|
| Pipe displacement 0.0058 bbl/ft                      | 15.9 lb/ft ÷ (65.5 lb/gal × 42)                                     | Daily report 39                           | Trip B7           |
| Hole 12.0 bbl short                                  | 60 × 94 × 0.00578 − (38.0 − 17.4)                                   | Trip sheet                                | Trip B35          |
| Gain 9.5 bbl                                         | 26.9 − 17.4                                                         | Recorder                                  | Trip B38          |
| Gas in well 21.5 bbl                                 | 12.0 + 9.5                                                          |                                           | Trip B39          |
| Shoe strength 14.6 ppg                               | 10.2 + 2,496 ÷ (0.052 × 10,909)                                     | Shoe test                                 | Shoe_Test B9      |
| Casing pressure limit 964 psi                        | (14.6 − 12.9) × 0.052 × 10,909                                      | Shoe test; daily report 42                | Shoe_Test B14     |
| Pressure climb 143 psi/hr                            | Straight-line fit, 17:58 to 23:01:30                                | Recorder                                  | ShutIn B7         |
| Shoe load at break 14.6 ppg                          | 12.9 + 957 ÷ (0.052 × 10,909). Assumes gas had not reached the shoe | Recorder                                  | ShutIn B30        |
| Shut-in pressure without gas rise 146 psi            | Same fit carried back to 17:22                                      | Recorder                                  | ShutIn B16        |
| Morrow pressure 8,490 psi, 12.6 ppg                  | 146 + 8,665 mud column − 324 for 590 ft of gas                      | Above; gas density from 0.65 gravity      | Pore_Pressure B15 |
| Same, second method 12.6 ppg                         | 8,665 − 181 for 12.0 bbl of gas, at the point flow began            | Trip sheet; recorder                      | Pore_Pressure B20 |

… (the rest is in the original file)
