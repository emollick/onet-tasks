# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF650\_fan\_control\_design.xlsx

[Open the file](output/CF650_fan_control_design.xlsx) · Excel workbook, 2.5 MB

**Sheet: Summary**

| CF650 fan speed control: design workbook |   |   |   |
|---|---|---|---|
| For fan\_ctl.c and fan\_ctl\_cal.h, written to fan\_ctl.h of 2026-06-02. Targets: VC-CF650-117 rev B. Results are simulated with the drive model from the June stand runs. |   |   |   |
| Every target in VC-CF650-117 is met in simulation. The least time in hand is 5.3 s, on the step down at 2900 rpm (7.7 s of 13). It is the first to go if a production drive is slower than the one tested (Step results). |   |   |   |
| Targets |   |   |   |
| Target | Limit | Result | Status |
| Settling, input 800 rpm, up / down | 22 s | 14.6 / 15.7 s | Met |
| Settling, input 1400 rpm, up / down | 18 s | 8.0 / 9.9 s | Met |
| Settling, input 1900 rpm, up / down | 15 s | 5.6 / 8.4 s | Met |
| Settling, input 2400 rpm, up / down | 13 s | 4.8 / 7.1 s | Met |
| Settling, input 2900 rpm, up / down | 13 s | 5.2 / 7.7 s | Met |
| Overshoot, all steps | 45 rpm max | highest 20 rpm | Met |
| Gain margin, 800 to 2900 rpm, both directions | 6 dB min | lowest 10.3 dB | Met |
| Phase margin, 800 to 2900 rpm, both directions | 50 deg min | lowest 65 deg | Met |
| Set-point slew | 200 up, 100 down, rpm/s | 200 up, 100 down | Met |
| Set-point slip heat at rest, up to 3220 rpm input | 3.0 kW | highest 2.99 kW | Met |
| Modes, faults, request rules | 28 checks | 28 pass | Met |
| Grade loop energy from the engine |   |   |   |
|   | New drive, kWh | Old clutch, kWh | Change |
| Engine brake off (costs fuel) | 0.9963 | 1.0127 | -0.0164 |
| Engine brake on (no fuel) | 0.4906 | 0.0201 | 0.4705 |
| On fuel the two are level; 1.6 % is too small to call a saving while the temperatures are the old truck's. The slip heat rule accounts for 0.15 kWh of the new drive's figure, because on the climb the requests fall mostly inside the no-rest range and the fan has to run at the top edge. |   |   |   |
| For the truck team on Thursday |   |   |   |
| 1. Input speed on engine brake. Norvane allows 3100 rpm at the drive continuously and 3400 for 60 s. With the 1.15 pulleys, 3100 is 2696 engine rpm. VC-CF650-117 expects up to 2800 (3220 at the drive) on grade, so a long descent above 2696 goes past the limit. The fan controller cannot prevent … |   |   |   |
| 2. Above 2900 rpm input everything is extrapolated, since the stand stops there. At 3220 the fully engaged fan is expected only about 47 rpm above the top of the slip heat range. A run at 3000 to 3220 rpm, or a figure from Norvane, would settle it. |   |   |   |
| 3. At 3220 rpm input the fan passes through 5.01 kW of slip heat for about a second each way. Norvane's short-time limit is 5.0 kW. Small, but worth a word with them along with item 1. |   |   |   |
| 4. One drive was tested, with cool stand air and a spot cooler on the 2900 run. If a drive has 15 % less response to duty, the 2900 rpm step down takes 13.5 s against 13; with longer lag and dead time as well, the 800 and 2900 steps down take 23.1 s against 22 and 16.8 s against 13. |   |   |   |
| Sheets |   |   |   |
| Drive model | Fit of the stand runs, design model, steady sweep |   |   |
| Gains and margins | Schedule, margins, how the loop is built |   |   |
| Slip heat | Edges of the no-rest range by input speed |   |   |
| Step results | Steps against targets, plots, drive spread |   |   |
| Modes and faults | Checks of every rule and fault |   |   |
| Grade loop | Energy, requests, modes, tracking, plots |   |   |
| Notes | Choices where the documents left room |   |   |
| Margin calc, Step data, Grade data | Working and traces |   |   |

**Sheet: Drive model**

| Drive model from the stand runs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fan speed follows duty through a dead time and a first-order lag toward the steady sweep value. All schedules run on fan input speed = 1.15 x engine rpm. |   |   |   |   |   |   |   |   |   |
| 1. Fit of each step run |   |   |   |   |   |   |   |   |   |
| Run | Input, rpm | Dead time, s | Lag, fan speeding up (52 to 37 %), s | Lag, fan slowing down (37 to 52 %), s | Fit error, rpm rms | Fan at 52 %, rpm | Fan at 37 %, rpm | Sweep at 52 %, rpm | Sweep at 37 %, rpm |
| S01 | 800 | 1.5052 | 10.2458 | 14.8291 | 3.2288 | 494.054 | 617.874 | 492.8 | 617.4 |
| S02 | 1400 | 1.2669 | 7.0218 | 10.334 | 3.2476 | 819.038 | 1052.07 | 821 | 1052.2 |
| S07 | 1400 | 1.1419 | 6.8711 | 10.4179 | 3.3251 | 819.811 | 1050.82 | 821 | 1052.2 |
| S03 | 1900 | 0.9953 | 5.5855 | 8.1111 | 3.2748 | 1081.23 | 1401.45 | 1079.4 | 1401 |
| S05 | 2400 | 0.817 | 4.5231 | 6.7295 | 3.2244 | 1331.75 | 1735.61 | 1332.8 | 1734.6 |
| S06 | 2900 | 0.703 | 3.8987 | 5.8441 | 3.2146 | 1581.87 | 2061.31 | 1580.4 | 2062.6 |
| S04 is not used (belt slipping from 31 s, re-run as S05). S07 repeats S02 two days later: lags within 3 %, steady speeds within 3 rpm, dead time 1.14 against 1.27 s, so no meaningful drift. The stand and sweep speeds at 52 and 37 % agree within 3 rpm. Sensor noise alone is about 3 rpm rms, so the … |   |   |   |   |   |   |   |   |   |
| 2. Model used for the design |   |   |   |   |   |   |   |   |   |
| Fan input, rpm | 800 | 1400 | 1900 | 2400 | 2900 | 3220 |   |   |   |
| Dead time, s | 1.51 | 1.21 | 1 | 0.82 | 0.7 | 0.64 |   |   |   |
| Lag, fan speeding up, s | 10.25 | 6.95 | 5.59 | 4.52 | 3.9 | 3.59 |   |   |   |
| Lag, fan slowing down, s | 14.83 | 10.37 | 8.11 | 6.73 | 5.84 | 5.4 |   |   |   |
| Steepest sweep slope, rpm per % duty | 8.8 | 16.2 | 22.4 | 27.6 | 33.6 | 37.6 |   |   |   |
| S02 and S07 are fitted together for 1400. The 3220 column is extrapolated: lags and dead time by the 2400 to 2900 power law, speeds in a straight line from 2400 and 2900. The stand stops at 2900, so 3220 is not tested. |   |   |   |   |   |   |   |   |   |
| 3. Steady sweep, fan rpm |   |   |   |   |   |   |   |   |   |
| Stand data as recorded, plus the 3220 column by extrapolation. The table in fan\_ctl\_cal.h uses 10 to 90 %: the lower of the 5 and 10 % readings as fully engaged, the higher of the 90 and 95 % readings as fully released. |   |   |   |   |   |   |   |   |   |
| Duty, % | Input 800 | Input 1400 | Input 1900 | Input 2400 | Input 2900 | Input 3220 |   |   |   |
| 5 | 767 | 1330 | 1787 | 2222 | 2641 | 2909 |   |   |   |
| 10 | 765 | 1329 | 1784 | 2221 | 2638 | 2905 |   |   |   |
| 15 | 754 | 1309 | 1755 | 2184 | 2597 | 2861 |   |   |   |
| 20 | 730 | 1263 | 1696 | 2107 | 2505 | 2760 |   |   |   |
| 25 | 702 | 1209 | 1621 | 2014 | 2389 | 2629 |   |   |   |
| 30 | 670 | 1147 | 1535 | 1908 | 2264 | 2492 |   |   |   |
| 35 | 631 | 1081 | 1441 | 1785 | 2123 | 2339 |   |   |   |
| 40 | 597 | 1009 | 1341 | 1659 | 1972 | 2172 |   |   |   |
| 45 | 553 | 928 | 1235 | 1525 | 1814 | 1999 |   |   |   |
| 50 | 510 | 853 | 1123 | 1388 | 1646 | 1811 |   |   |   |
| 55 | 467 | 773 | 1014 | 1250 | 1482 | 1630 |   |   |   |
| 60 | 428 | 694 | 904 | 1116 | 1321 | 1452 |   |   |   |
| 65 | 391 | 620 | 806 | 979 | 1170 | 1292 |   |   |   |
| 70 | 350 | 545 | 707 | 864 | 1017 | 1115 |   |   |   |
| 75 | 318 | 482 | 616 | 748 | 885 | 973 |   |   |   |
| 80 | 286 | 426 | 540 | 652 | 767 | 841 |   |   |   |
| 85 | 262 | 375 | 473 | 563 | 667 | 734 |   |   |   |
| 90 | 241 | 339 | 421 | 497 | 589 | 648 |   |   |   |
| 95 | 241 | 343 | 418 | 503 | 591 | 647 |   |   |   |
| 4. Model against every stand run used |   |   |   |   |   |   |   |   |   |
| The model here is the one in section 2 with the sweep map, run on the recorded duty and input speed. Nothing is refitted per run. |   |   |   |   |   |   |   |   |   |

**Sheet: Gains and margins**

| Gain schedule and stability margins |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PI on fan speed, scheduled on fan input speed. Margins use the steepest sweep slope, each direction's own lag, and one extra task period of delay. |   |   |   |   |   |   |
| Loop speed factor | 0.5 | crossover = factor / (dead time + sampling + extra delay + filter). Lower is calmer. |   |   |   |   |
| Fan speed filter, s | 0.3 | takes the 5 rpm sensor noise off the valve: duty ripple 0.4 points rms or less at every input speed |   |   |   |   |
| Extra delay, one task period, s | 0.1 | VC-CF650-117 section 1 |   |   |   |   |
| Sample and hold, half a task period, s | 0.05 |   |   |   |   |   |
| Schedule (as in fan\_ctl\_cal.h) |   |   |   |   |   |   |
| Fan input, rpm | 800 | 1400 | 1900 | 2400 | 2900 | 3220 |
| Engine, rpm | 695.652 | 1217.39 | 1652.17 | 2086.96 | 2521.74 | 2800 |
| Kp, % duty per rpm | 0.2971 | 0.1292 | 0.0861 | 0.0645 | 0.0505 | 0.0438 |
| Ki, % duty per rpm and s | 0.0241 | 0.0152 | 0.0128 | 0.0117 | 0.0106 | 0.01 |
| Integral time Kp/Ki, s | 12.3278 | 8.4888 | 6.7371 | 5.5175 | 4.7777 | 4.402 |
| Margins |   |   |   |   |   |   |
|   | 800 | 1400 | 1900 | 2400 | 2900 | 3220 |
| Gain margin, fan speeding up, dB | 10.3499 | 10.5136 | 10.639 | 10.8344 | 11.0035 | 11.1164 |
| Gain margin, fan slowing down, dB | 13.3083 | 13.6424 | 13.5053 | 13.8607 | 14.0415 | 14.1678 |
| Phase margin, fan speeding up, deg | 65.3864 | 66.7014 | 66.754 | 67.5355 | 67.9155 | 68.1386 |
| Phase margin, fan slowing down, deg | 65.9907 | 65.4134 | 64.9747 | 64.8326 | 64.7157 | 64.606 |
| Against 6 dB and 50 deg | Met | Met | Met | Met | Met | Met |
| Second check: exact sampled-data calculation |   |   |   |   |   |   |
|   | 800 | 1400 | 1900 | 2400 | 2900 | 3220 |
| Gain margin, speeding up, dB | 10.42 | 10.61 | 10.77 | 11.01 | 11.23 | 11.37 |
| Gain margin, slowing down, dB | 13.37 | 13.73 | 13.63 | 14.03 | 14.25 | 14.41 |
| Phase margin, speeding up, deg | 65.37 | 66.7 | 66.78 | 67.58 | 67.99 | 68.23 |
| Phase margin, slowing down, deg | 66.03 | 65.49 | 65.08 | 64.98 | 64.91 | 64.82 |
| Between the table points (700 to 3220 rpm in 20 rpm steps, gains, slope, lag and dead time all interpolated) the lowest margins are 9.5 dB at 1100 rpm and 63 deg at 1060 rpm. The 3220 column rests on extrapolated drive data. |   |   |   |   |   |   |
| How the loop is built |   |   |   |   |   |   |
| Kp sets the crossover for the faster (filling) direction, which has the highest loop gain. Ki uses the geometric mean of the two lags, so one gain set serves both directions and nothing switches on noise. |   |   |   |   |   |   |
| The drive is reverse acting: duty = base - Kp x (set-point - fan). The base is the integrator, carried as a duty and limited to 10 to 90 %, where the drive is fully engaged and fully released. |   |   |   |   |   |   |
| When input speed changes, the base is shifted by the change the steady sweep map calls for, so a gear change does not have to show up as a speed error first. |   |   |   |   |   |   |
| The integrator stops when duty is on its range or rate limit and the error would push it further in, and while a missing fan speed reading is only being held. |   |   |   |   |   |   |
| Below 800 rpm input (engine at 700 rpm idle is 805) the 800 gains hold. Above 3220 the last column holds. |   |   |   |   |   |   |

**Sheet: Slip heat**

| Slip heat limits |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Slip heat = C x Nfan^2 x (Nin - Nfan), Norvane IS-2207 section 4 |   |   |   |   |   |   |   |   |
| C, kW/rpm3 |   |   | 0 | Norvane |   |   |   |   |
| Limit, kW |   |   | 3 | Norvane, continuous |   |   |   |   |
| Margin above the top edge, rpm |   |   | 20 | chosen here; keeps ripple and input speed drift under the limit |   |   |   |   |
| Come-down margin below the bottom edge, rpm |   |   | 100 | VC-CF650-117 section 3 |   |   |   |   |
| Input speed where the limit first bites, rpm |   |   | 2713.97 | = 2360 engine rpm. Below this no fan speed reaches the limit. |   |   |   |   |
| Fan input, rpm | Engine, rpm | Bottom edge, rpm | Top edge, rpm | Set-point held at, rpm | Comes down below request, rpm | Fully engaged fan, rpm | Slip heat fully engaged, kW | Highest slip heat while passing, kW |
| 2720 | 2365.22 | 1726.66 | 1897.32 | 1917.32 | 1626.66 | 2487.88 | 1.4554 | 3.02 |
| 2750 | 2391.3 | 1616.1 | 2034.57 | 2054.57 | 1516.1 | 2512.9 | 1.5167 | 3.1211 |
| 2800 | 2434.78 | 1522.66 | 2172.57 | 2192.57 | 1422.66 | 2554.6 | 1.6223 | 3.2944 |
| 2850 | 2478.26 | 1459.26 | 2280.61 | 2300.61 | 1359.26 | 2596.3 | 1.7324 | 3.4741 |
| 2900 | 2521.74 | 1409.65 | 2374.95 | 2394.95 | 1309.65 | 2638 | 1.847 | 3.6602 |
| 2950 | 2565.22 | 1368.37 | 2461.04 | 2481.04 | 1268.37 | 2679.72 | 1.9661 | 3.8528 |
| 3000 | 2608.7 | 1332.79 | 2541.51 | 2561.51 | 1232.79 | 2721.44 | 2.0899 | 4.052 |
| 3050 | 2652.17 | 1301.4 | 2617.87 | 2637.87 | 1201.4 | 2763.16 | 2.2185 | 4.258 |
| 3100 | 2695.65 | 1273.26 | 2691.05 | 2711.05 | 1173.26 | 2804.88 | 2.352 | 4.4709 |
| 3150 | 2739.13 | 1247.73 | 2761.71 | 2781.71 | 1147.73 | 2846.59 | 2.4905 | 4.6907 |
| 3220 | 2800 | 1215.49 | 2857.24 | 2877.24 | 1115.49 | 2905 | 2.6929 | 5.0104 |
| fan\_ctl.c computes both edges from the input speed at every step with the same closed form as columns C and D, so there is no table to go stale. |   |   |   |   |   |   |   |   |
| Above 2900 rpm input the fully engaged fan speed is extrapolated. At 3220 it is only about 47 rpm above the top edge. If the real drive engages less than that, it would sit above 3.0 kW even at full fan and the controller could not prevent it. |   |   |   |   |   |   |   |   |
| At 3220 rpm input the highest slip heat on the way through is 5.01 kW, just over the 5.0 kW short-time limit. A full pass at 3220 takes the fan 20.6 s above 3.0 kW going up, 17.2 s coming down, with 1.6 s in total above 5.0 kW. |   |   |   |   |   |   |   |   |

**Sheet: Step results**

| Step results against the targets |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The compiled fan\_ctl.c runs against the drive model, with 5 rpm sensor noise. These are simulated; no truck or stand has run this code yet. |   |   |   |   |   |   |   |   |   |   |   |
| Fan input, rpm | Step | From, rpm | To, rpm | Settled, s | Limit, s | Time in hand, s | Overshoot, rpm | Limit, rpm | Result | Worst of 20 noise runs, s |   |
| 800 | fan speeds up | 400 | 650 | 14.6 | 22 | 7.4 | 0.3 | 45 | Met | 14.8 |   |
| 800 | fan slows down | 650 | 400 | 15.7 | 22 | 6.3 | 3.7 | 45 | Met | 16 |   |
| 1400 | fan speeds up | 600 | 900 | 8 | 18 | 10 | 3.8 | 45 | Met | 8.3 |   |
| 1400 | fan slows down | 900 | 600 | 9.9 | 18 | 8.1 | 20.2 | 45 | Met | 10.1 |   |
| 1900 | fan speeds up | 800 | 1100 | 5.6 | 15 | 9.4 | 5.2 | 45 | Met | 5.9 |   |
| 1900 | fan slows down | 1100 | 800 | 8.4 | 15 | 6.6 | 16.4 | 45 | Met | 8.5 |   |
| 2400 | fan speeds up | 1000 | 1300 | 4.8 | 13 | 8.2 | 5.5 | 45 | Met | 4.8 |   |
| 2400 | fan slows down | 1300 | 1000 | 7.1 | 13 | 5.9 | 18.6 | 45 | Met | 7.4 |   |
| 2900 | fan speeds up | 900 | 1200 | 5.2 | 13 | 7.8 | 5.4 | 45 | Met | 5.3 |   |
| 2900 | fan slows down | 1200 | 900 | 7.7 | 13 | 5.3 | 16.6 | 45 | Met | 7.8 |   |
| Time runs from the request step, set-point slew included. Settled = the sensor reading stays within 40 rpm. The request is stepped through the coolant input of the finished controller after a normal start and purge. |   |   |   |   |   |   |   |   |   |   |   |
| If the production drive differs from the one tested |   |   |   |   |   |   |   |   |   |   |   |
| Drive differs by |   | 800 up | 1400 up | 1900 up | 2400 up | 2900 up | 800 down | 1400 down | 1900 down | 2400 down | 2900 down |
| Limit, s |   | 22 | 18 | 15 | 13 | 13 | 22 | 18 | 15 | 13 | 13 |
| As tested |   | 14.6 | 8 | 5.6 | 4.8 | 5.2 | 15.7 | 9.9 | 8.4 | 7.1 | 7.7 |
| 15 % more response to duty |   | 13.6 | 6.8 | 4.8 | 4 | 3.9 | 12.8 | 8.4 | 7 | 6.1 | 6.1 |
| 15 % less response to duty |   | 15 | 11.9 | 8 | 6.8 | 10.5 | 19.8 | 13.7 | 10.7 | 9.2 | 13.5 |
| 25 % longer lag |   | 16 | 8.8 | 6.7 | 5.5 | 5.9 | 17.3 | 11.5 | 9.5 | 8.2 | 8.5 |
| 25 % shorter lag |   | 15 | 11.9 | 4.4 | 3.7 | 4.2 | 13.2 | 8.4 | 7 | 6.4 | 6.5 |
| 25 % longer dead time |   | 14.6 | 7.3 | 5.5 | 4.5 | 4.8 | 15.7 | 9.9 | 8.2 | 7 | 7.7 |
| Most lively mix of these |   | 15 | 11.9 | 4 | 3.5 | 3.3 | 10.7 | 6.8 | 5.8 | 5.4 | 5.4 |
| Most sluggish mix of these |   | 17 | 10.5 | 8.4 | 6.8 | 9.7 | 23.1 | 16.2 | 11.8 | 9.9 | 16.8 |
| Settling time in s; red = over the limit. Slowing down is the side with the least in hand. Overshoot stays within 36 rpm in every case. Only one drive was on the stand, so the spread of production drives is not known; these percentages are trial values. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Modes and faults**

| Modes, faults and request rules |   |   |   |   |
|---|---|---|---|---|
| Checks run on the compiled fan\_ctl.c with the drive model. 117 = VC-CF650-117 rev B, r3 = request curves r3, IS = Norvane IS-2207 rev 4. |   |   |   |   |
| Source | Case | Expected | Result | Check |
| 117 s4 | Engine 0 then 400 rpm (cranking) | Off, duty 0 | mode OFF, duty 0 % | Pass |
| 117 s4, IS s3 | Engine passes 500 rpm after Off | Purge 45 s, 95 % | purge 45.0 s, 95 % reached after 4.5 s, then CLOSED\_LOOP | Pass |
| 117 s4 | Purge, coolant reads 100 C at 20 s | Purge ends at once | purge 20.0 s | Pass |
| 117 s4 | Purge, intake manifold reads 75 C at 20 s | Purge ends at once | purge 20.0 s | Pass |
| 117 s4 | Purge, coolant signal fails at 20 s | Full fan request 2 s later | purge 21.9 s, then source DEFAULT, duty 10 % | Pass |
| 117 s4, IS s1 | Engine stops from running | Off at once, duty to 0 % no faster than 20 %/s | mode OFF in the same step, duty 0 % after 1.9 s | Pass |
| 117 s4 | Engine speed lost for 10 s | Failsafe 5 % after 2 s, back 5 s after signal returns | failsafe from 2.0 s to 14.9 s, duty 5 %, then CLOSED\_LOOP | Pass |
| 117 s4 | Engine speed missing at key-on, then engine starts | Failsafe, then the purge that is still owed | OFF &gt; FAILSAFE &gt; PURGE &gt; CLOSED\_LOOP | Pass |
| 117 s4 | Fan speed lost 30 s at input 1900, request 1100 (drive 8 % off the map) | Open loop after 2 s, duty from sweep; back 5 s after return; jump 5 points max | open loop 2.0 to 34.9 s; duty 51.1 % (sweep 51.1 %); change 2.0 and 0.1 points per step | Pass |
| 117 s4 | Fan speed drops out for 1.9 s | Last good value kept, no mode change | mode CLOSED\_LOOP throughout, fan within 2 rpm | Pass |
| 117 s4 | Coolant lost for 10 s at input 1900 | Full fan request after 2 s, ends 5 s after return | request 1784 rpm (reach 1784) from 2.0 to 14.9 s, source DEFAULT | Pass |
| 117 s4 | Intake manifold lost | Request 1900 rpm after 2 s | request 1900 rpm, source DEFAULT; unchanged before 2 s | Pass |
| 117 s4 | Trans oil lost | Request 1600 rpm after 2 s | request 1600 rpm, source DEFAULT; unchanged before 2 s | Pass |
| 117 s4 | A/C pressure lost, compressor on | Request 1200 rpm after 2 s | request 1200 rpm, source DEFAULT; unchanged before 2 s | Pass |
| 117 s4 | A/C pressure lost, compressor off | No request after 2 s | request 0 rpm, source NONE; unchanged before 2 s | Pass |
| 117 s4 | Retarder lost while assisting | No request after 2 s | request 0 rpm, source NONE; unchanged before 2 s | Pass |
| r3 Rules | Retarder 75 % for 1.5 s, 50, 60 % from 3 s, 41, 39 % for 4.5 s, 45, then 20 % from 26 s | On at 5 s, off at 31 s, single period | on 5.0 s, off 31.0 s, unbroken | Pass |
| r3 Rules | Coolant 88 to 107 C and back, 1 C steps | Rising curve, then the same curve 2 C lower | largest difference 0.0 rpm | Pass |
| r3 Rules | Coolant rising to 97 C then flipping by one count every step | Request does not move | request spread 0 rpm at 1100 | Pass |
| r3 Rules | Coolant falling to 97 C then flipping by one count every step | Request does not move | request spread 0 rpm at 1500 | Pass |
| r3 Rules | A/C pressure 1400 to 2300 kPa and back | Rising curve, then 100 kPa lower | largest difference 0.0 rpm | Pass |
| r3 Rules | Compressor off, pressure 2300 kPa | No A/C request | request 0 | Pass |
| r3 Rules | No request, input 1900 | Drive released | duty 90 %, fan 421 rpm, set-point 421 | Pass |
| 117 s3 | Request swept 600 to 2650 rpm and back, 50 rpm steps, at 7 input speeds 2720 to 3220 | Set-point rests at or below 3.0 kW; top edge inside the range; down only at bottom edge - 100 | 588 rest points, highest 2.99 kW, all on the rule | Pass |
| IS s4 | Full span up and down at input 3220 | Passing through: under 60 s above 3.0 kW | 20.6 s up, 17.2 s down, peak 5.01 kW | Pass |
| 117 s2 | Coolant 85 to 106 to 85 C at input 1900 | Set-point +200 / -100 rpm/s at most | +200 / -100 rpm/s, rests at 1784 (reach 1784) | Pass |
| 117 s2 | 90 s at a request above reach (input 1400), then request drops | Duty leaves the limit at once, no overshoot beyond 45 rpm | duty moves 0.0 s after the drop, set-point arrives at 4.3 s, settled 12.3 s, undershoot 2 rpm | Pass |
| 117 s2 | Fan reading stuck low 60 s so duty sits at its limit, then released | Recovers without a long one-sided overshoot | duty at limit 10 %, settled 19.6 s after release | Pass |
| Also run: 4 million steps of random inputs, with not-a-number, infinity and nonsense values whenever an ok flag was false. Output stayed finite, duty stayed at 0 or between 5 and 95 %, and never moved more than 2 points per step apart from the 0 to 5 % step at the bottom. Memory and arithmetic … |   |   |   |   |
| Compile: gcc 13.3 and clang 18.1 as C99 with -Wall -Wextra -Wpedantic -Wdouble-promotion -Wconversion -Wshadow, warnings treated as errors: clean, no double precision. Not compiled with the CEC2 target compiler. |   |   |   |   |

**Sheet: Grade loop**

| Grade loop of 4 June, new controller |   |   |   |   |   |
|---|---|---|---|---|---|
| Recorded temperatures go in as they are. They came from the old clutch truck, so this shows requests, modes, tracking and a first look at energy, not what the temperatures would do. |   |   |   |   |   |
| Fan pulley ratio | 1.15 |   |   |   |   |
| Log step, s | 0.1 |   |   |   |   |
| Energy taken from the engine |   |   |   |   |   |
|   | New drive, kWh | Old clutch, kWh | New - old, kWh | New - old, % |   |
| Engine brake off (costs fuel) | 0.9963 | 1.0127 | -0.0164 | -0.0162 |   |
| Engine brake on (retarder above 0, no fuel) | 0.4906 | 0.0201 | 0.4705 | no fuel |   |
| Whole loop | 1.4869 | 1.0328 | 0.4541 | 0.4396 |   |
| Where the fuel-side energy goes |   |   |   |   |   |
| Part of the loop | New drive, kWh | Old clutch, kWh | New - old, kWh | New - old, % |   |
| Start, purge, idle, 0 to 75 s | 0.003 | 0.0008 | 0.0022 | 2.8844 |   |
| Stop and go, 75 to 240 s | 0.0213 | 0.012 | 0.0093 | 0.7774 |   |
| Climb, 240 to 480 s | 0.884 | 0.968 | -0.084 | -0.0868 |   |
| Top of grade, 480 s to engine brake | 0.0337 | 0.0184 | 0.0154 | 0.8369 |   |
| After engine brake, to 900 s | 0.0542 | 0.0136 | 0.0407 | 2.9972 |   |
| Sum (equals the fuel line above) | 0.9963 | 1.0127 | -0.0164 | -0.0162 |   |
| Reading the numbers |   |   |   |   |   |
| On fuel the two are level. On the climb the new drive runs steadily near 2200 to 2300 rpm at 13 to 15 kW, where the old clutch cycles between about 500 and 2750 rpm with peaks of 22 kW. |   |   |   |   |   |
| The slip heat rule costs 0.15 kWh of the 1.00. The intake manifold asks for 1900 to 2200 rpm on the climb, nearly always inside the slip heat range, so the set-point goes to the top edge. Without the rule the same loop would take 0.845 kWh, but it would leave the drive above 3.0 kW for minutes. |   |   |   |   |   |
| The engine brake assist adds about 0.47 kWh of fuel-free load, and the run-down after the brake comes off adds about 0.03 kWh on the fuel side. |   |   |   |   |   |
| With the lag on fan speed instead of on the fan/input ratio (see Notes) the new drive gives 1.001 and 0.491 kWh, so the model choice moves the result by under 1 %. The gap to the old clutch is only 1.6 % and the temperatures are the old truck's, so please do not quote it as a saving. |   |   |   |   |   |
| Requests, modes and tracking |   |   |   |   |   |
| Winning request | Time, s | Share | Mode | Time, s | Share |
| NONE | 83.5 | 0.0928 | OFF | 6.5 | 0.0072 |
| COOLANT | 0 | 0 | PURGE | 45 | 0.05 |
| IMT | 311.5 | 0.3461 | CLOSED\_LOOP | 848.5 | 0.9428 |
| TRANS\_OIL | 0 | 0 | OPEN\_LOOP | 0 | 0 |
| AC | 389 | 0.4322 | FAILSAFE | 0 | 0 |
| RETARDER | 116 | 0.1289 |   |   |   |
| Fan - set-point on the climb, 275 to 479 s, rpm rms | 10.8908 |   |   |   |   |
| Largest set-point slip heat on the climb, kW | 2.9827 |   |   |   |   |
| Largest fan slip heat in the loop, kW | 3.4153 |   |   |   |   |
| Time with fan slip heat above 3.0 kW, whole loop, s | 21.8 |   |   |   |   |
| of which on the climb after 275 s, s | 8.8 |   |   |   |   |
| Largest fan slip heat on the climb after 275 s, kW | 3.0289 |   |   |   |   |
| Highest fan input speed in the loop, rpm | 2855.34 |   |   |   |   |
| The long stretches above 3.0 kW are the two passes up through the range. On the climb the set-point itself stays below 3.0 kW; noise and input speed drift take the fan over it for a step or two at a time, by up to 0.03 kW. The trans oil and coolant never win in this loop. |   |   |   |   |   |
| Whole loop |   |   |   |   |   |
| Climb, 235 to 500 s |   |   |   |   |   |

**Sheet: Notes**

| Choices and assumptions |   |
|---|---|
| Where the documents left room or pulled against each other, this is what the code does. |   |
| Subject | What was done and why |
| Purge length | 45 s is counted from the moment the engine passes 500 rpm. Norvane's 20 %/s limit means duty needs 4.5 s to reach 95 %, so 95 % is held for 40.5 s. To hold the full 45 s at 95 %, set CAL\_T\_PURGE to 49.5 s. |
| Off | Mode goes to OFF and the integrator clears in the same step. Duty runs down to 0 at 20 %/s (4.5 s at most) instead of dropping, again because of the Norvane rate limit. |
| Duty rate | One limiter covers every mode, 2 points per step. The 5 point jump is used only between 0 and 5 %, where the card reads an open coil. |
| Duty range | Closed and open loop use 10 to 90 %. Nothing happens outside 12 to 90 %, and staying near the edge shortens the way back. Full fan = 10 %, released = 90 %, purge = 95 %, failsafe = 5 %. |
| Slew against reach | When input speed falls quickly the highest reachable fan speed can drop faster than 100 rpm/s. The set-point then follows the reachable speed ("never asks for a fan speed the drive cannot reach"). The same holds for the lowest speed when input rises. |
| Slip heat margin | Inside the range the set-point goes 20 rpm above the exact top edge. On the edge itself, ripple and drift put the fan above 3.0 kW about half the time on the climb. |
| Full fan | Reported in fan\_req\_rpm as the highest speed reachable at the present input speed, as in the r3 Rules tab. A curve asking for more than that still shows as the winning request. |
| fan\_sp\_rpm | 0 in OFF, PURGE and FAILSAFE, where no set-point is in use. |
| Signal timing | 2 s and 5 s are 20 and 50 task periods in a row. One good reading restarts the 2 s count, one bad reading restarts the 5 s count. |
| Intake manifold lost during purge | Purge runs on. VC-CF650-117 ends it only for lost coolant. |
| Engine speed missing at key-on | Goes to FAILSAFE after 2 s. When the signal returns, the purge still owed is done. A purge broken off by failsafe starts again. |
| Back from open loop | The integrator is set so the duty carries on from where it is. After purge or failsafe the loop starts at the measured fan speed with the duty from the steady map. |
| Input speed below 800 rpm | Fan/input ratio of the 800 rpm sweep column is kept; 800 gains hold. |
| Drive model with changing input speed | The lag acts on the fan/input ratio, so the fan moves with the engine while the fluid level changes slowly. At steady input this is the same as the stand fit. Putting the lag on fan speed itself gives fan speeds above input speed after a quick engine slow-down, which the drive cannot do by itself. |
| Grade loop | The log has no ok flags, so all signals are taken as good. Before the start the drive is taken as fully engaged (fluid drained back). Old clutch energy uses its recorded fan speed and the same C. |
| What has been tested | One drive (EFD660-B-0117) at 24 to 27 C stand air. Run S06 at 2900 rpm had a spot cooler on the housing. A hotter housing under the hood will change the lags and the fully engaged speed; worth a short stand or truck check before the gains are frozen. |

**Sheet: Margin calc**

| Margin calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live working behind Gains and margins. Crossover frequencies are found by repeated substitution, left to right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Input, rpm | Direction | Slope, rpm/% | Dead time, s | Lag, s | Kp | Ti, s | Filter, s | Total delay, s | gain w1 | gain w2 | gain w3 | gain w4 | gain w5 | gain w6 | gain w7 |
| 800 | Speeding up | 8.8 | 1.51 | 10.25 | 0.2971 | 12.3278 | 0.3 | 1.66 | 0.2551 | 0.2493 | 0.2491 | 0.2491 | 0.2491 | 0.2491 | 0.2491 |
| 800 | Slowing down | 8.8 | 1.51 | 14.83 | 0.2971 | 12.3278 | 0.3 | 1.66 | 0.1763 | 0.181 | 0.1808 | 0.1808 | 0.1808 | 0.1808 | 0.1808 |
| 1400 | Speeding up | 16.2 | 1.21 | 6.95 | 0.1292 | 8.4888 | 0.3 | 1.36 | 0.3012 | 0.2906 | 0.2901 | 0.2901 | 0.2901 | 0.2901 | 0.2901 |
| 1400 | Slowing down | 16.2 | 1.21 | 10.37 | 0.1292 | 8.4888 | 0.3 | 1.36 | 0.2018 | 0.2105 | 0.2099 | 0.2099 | 0.2099 | 0.2099 | 0.2099 |
| 1900 | Speeding up | 22.4 | 1 | 5.59 | 0.0861 | 6.7371 | 0.3 | 1.15 | 0.345 | 0.3317 | 0.331 | 0.331 | 0.331 | 0.331 | 0.331 |
| 1900 | Slowing down | 22.4 | 1 | 8.11 | 0.0861 | 6.7371 | 0.3 | 1.15 | 0.2378 | 0.2482 | 0.2475 | 0.2475 | 0.2475 | 0.2475 | 0.2475 |
| 2400 | Speeding up | 27.6 | 0.82 | 4.52 | 0.0645 | 5.5175 | 0.3 | 0.97 | 0.3938 | 0.3754 | 0.3744 | 0.3744 | 0.3744 | 0.3744 | 0.3744 |
| 2400 | Slowing down | 27.6 | 0.82 | 6.73 | 0.0645 | 5.5175 | 0.3 | 0.97 | 0.2645 | 0.2787 | 0.2775 | 0.2776 | 0.2776 | 0.2776 | 0.2776 |
| 2900 | Speeding up | 33.6 | 0.7 | 3.9 | 0.0505 | 4.7777 | 0.3 | 0.85 | 0.4351 | 0.4124 | 0.4112 | 0.4111 | 0.4111 | 0.4111 | 0.4111 |
| 2900 | Slowing down | 33.6 | 0.7 | 5.84 | 0.0505 | 4.7777 | 0.3 | 0.85 | 0.2905 | 0.3073 | 0.3058 | 0.3059 | 0.3059 | 0.3059 | 0.3059 |
| 3220 | Speeding up | 37.6 | 0.64 | 3.59 | 0.0438 | 4.402 | 0.3 | 0.79 | 0.4587 | 0.4335 | 0.4321 | 0.432 | 0.432 | 0.432 | 0.432 |
| 3220 | Slowing down | 37.6 | 0.64 | 5.4 | 0.0438 | 4.402 | 0.3 | 0.79 | 0.305 | 0.3237 | 0.3219 | 0.3221 | 0.322 | 0.322 | 0.322 |

… (more columns in the original file)

**Sheet: Step data**

| Step data, 10 Hz |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Traces behind Step results. rpm and % duty; time from the request step. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | 800 up set-point | 800 up fan | 800 up duty | 800 down set-point | 800 down fan | 800 down duty | 1400 up set-point | 1400 up fan | 1400 up duty | 1400 down set-point | 1400 down fan | 1400 down duty | 1900 up set-point | 1900 up fan | 1900 up duty |
| 0 | 420 | 401.8 | 62.12 | 640 | 641.7 | 34.54 | 620 | 602 | 64.49 | 890 | 894.6 | 48.01 | 820 | 802.1 | 63.69 |
| 0.1 | 440 | 404.7 | 60.12 | 630 | 647.6 | 36.54 | 640 | 604.9 | 62.49 | 880 | 900.4 | 49.42 | 840 | 805 | 62 |
| 0.2 | 460 | 396.9 | 58.12 | 620 | 643.9 | 38.54 | 660 | 597.2 | 60.49 | 870 | 896.7 | 50.69 | 860 | 797.2 | 60.09 |
| 0.3 | 480 | 400.7 | 56.12 | 610 | 641.7 | 40.54 | 680 | 600.9 | 58.49 | 860 | 894.5 | 51.93 | 880 | 801 | 58.27 |
| 0.4 | 500 | 395.7 | 54.12 | 600 | 645.4 | 42.54 | 700 | 595.9 | 56.49 | 850 | 898.2 | 53.32 | 900 | 796 | 56.31 |
| 0.5 | 520 | 396.3 | 52.12 | 590 | 644.4 | 44.54 | 720 | 596.5 | 54.49 | 840 | 897.2 | 54.7 | 920 | 796.5 | 54.37 |
| 0.6 | 540 | 401.6 | 50.12 | 580 | 648.5 | 46.54 | 740 | 601.8 | 52.49 | 830 | 901.3 | 56.22 | 940 | 801.9 | 52.53 |
| 0.7 | 560 | 402.9 | 48.12 | 570 | 644.7 | 48.54 | 760 | 603.1 | 50.49 | 820 | 897.4 | 57.6 | 960 | 803.2 | 50.68 |
| 0.8 | 580 | 401 | 46.12 | 560 | 645.4 | 50.54 | 780 | 601.2 | 48.49 | 810 | 898.1 | 59.03 | 980 | 801.3 | 48.75 |
| 0.9 | 600 | 400.4 | 44.12 | 550 | 649 | 52.54 | 800 | 600.6 | 46.49 | 800 | 901.7 | 60.59 | 1000 | 800.7 | 46.77 |
| 1 | 620 | 402.5 | 42.12 | 540 | 648.6 | 54.54 | 820 | 602.8 | 44.49 | 790 | 901.2 | 62.12 | 1020 | 802.8 | 44.81 |
| 1.1 | 640 | 404.2 | 40.12 | 530 | 643.5 | 56.54 | 840 | 604.4 | 42.49 | 780 | 896.1 | 63.48 | 1040 | 805 | 42.87 |
| 1.2 | 650 | 403.9 | 38.12 | 520 | 647.7 | 58.54 | 860 | 604.1 | 40.49 | 770 | 900.3 | 65.02 | 1060 | 805.8 | 40.9 |
| 1.3 | 650 | 402.7 | 36.12 | 510 | 651.2 | 60.54 | 880 | 603.3 | 38.49 | 760 | 903.6 | 66.67 | 1080 | 806.5 | 39.25 |
| 1.4 | 650 | 399 | 34.12 | 500 | 651 | 62.54 | 900 | 600.3 | 36.49 | 750 | 903.1 | 68.28 | 1100 | 805.2 | 37.55 |
| 1.5 | 650 | 402.3 | 32.12 | 490 | 650.4 | 64.54 | 900 | 604.8 | 34.49 | 740 | 901.9 | 69.85 | 1100 | 811.7 | 37.34 |
| 1.6 | 650 | 397.1 | 30.12 | 480 | 644.7 | 66.54 | 900 | 601.1 | 32.49 | 730 | 895.6 | 71.22 | 1100 | 810.2 | 37.05 |
| 1.7 | 650 | 404 | 28.12 | 470 | 651.3 | 68.54 | 900 | 609.8 | 30.49 | 720 | 901.4 | 72.84 | 1100 | 821.5 | 36.99 |
| 1.8 | 650 | 398.2 | 26.12 | 460 | 643.4 | 70.54 | 900 | 606 | 28.49 | 710 | 892.7 | 74.18 | 1100 | 820.4 | 36.83 |
| 1.9 | 650 | 405.7 | 24.12 | 450 | 645.1 | 72.54 | 900 | 615.9 | 28.14 | 700 | 893.4 | 75.61 | 1100 | 833.2 | 36.9 |
| 2 | 650 | 399.7 | 22.12 | 440 | 641.8 | 74.54 | 900 | 612.4 | 27.86 | 690 | 889 | 76.95 | 1100 | 832.9 | 36.86 |
| 2.1 | 650 | 400.1 | 20.12 | 430 | 645.7 | 76.54 | 900 | 615.8 | 27.64 | 680 | 891.7 | 78.46 | 1100 | 839.7 | 36.9 |
| 2.2 | 650 | 401.9 | 18.12 | 420 | 646.6 | 78.54 | 900 | 620.5 | 27.53 | 670 | 891.3 | 80 | 1100 | 848.2 | 37.03 |
| 2.3 | 650 | 404.5 | 16.12 | 410 | 645.4 | 80.54 | 900 | 626.5 | 27.53 | 660 | 888.8 | 81.5 | 1100 | 858.1 | 37.26 |
| 2.4 | 650 | 403 | 14.12 | 400 | 637.7 | 82.54 | 900 | 628.5 | 27.5 | 650 | 879.7 | 82.75 | 1100 | 864.1 | 37.49 |
| 2.5 | 650 | 405.1 | 12.12 | 400 | 646.4 | 84.54 | 900 | 634.3 | 27.56 | 640 | 886.9 | 84.34 | 1100 | 874 | 37.8 |
| 2.6 | 650 | 413 | 10.12 | 400 | 638.5 | 86.54 | 900 | 646.1 | 27.89 | 630 | 877.5 | 85.67 | 1100 | 889.4 | 38.3 |
| 2.7 | 650 | 415.3 | 10 | 400 | 641.6 | 88.54 | 900 | 652.5 | 28.25 | 620 | 878.9 | 87.13 | 1100 | 899 | 38.81 |
| 2.8 | 650 | 409.4 | 10 | 400 | 642.1 | 90 | 900 | 651 | 28.38 | 610 | 877.6 | 88.63 | 1100 | 900.2 | 39.16 |
| 2.9 | 650 | 414.3 | 10 | 400 | 639.3 | 90 | 900 | 660.4 | 28.68 | 600 | 872.8 | 89.61 | 1100 | 912 | 39.62 |
| 3 | 650 | 416.2 | 10 | 400 | 635.2 | 90 | 900 | 667 | 29.04 | 600 | 866.8 | 89.6 | 1100 | 920.5 | 40.08 |
| 3.1 | 650 | 422.6 | 10 | 400 | 633.7 | 90 | 900 | 678.2 | 29.58 | 600 | 863.4 | 89.59 | 1100 | 933.1 | 40.65 |
| 3.2 | 650 | 423.3 | 10 | 400 | 628.1 | 90 | 900 | 683.6 | 30.08 | 600 | 855.7 | 89.43 | 1100 | 939.8 | 41.17 |
| 3.3 | 650 | 423.3 | 10 | 400 | 628.6 | 90 | 900 | 688.1 | 30.52 | 600 | 854.3 | 89.36 | 1100 | 945.5 | 41.64 |
| 3.4 | 650 | 429.7 | 10 | 400 | 631.2 | 90 | 900 | 698.8 | 31.12 | 600 | 854.8 | 89.42 | 1100 | 957.3 | 42.19 |
| 3.5 | 650 | 430.6 | 10 | 400 | 627.8 | 90 | 900 | 703.9 | 31.66 | 600 | 849.3 | 89.38 | 1100 | 963.2 | 42.69 |
| 3.6 | 650 | 429.5 | 10 | 400 | 625.6 | 90 | 900 | 706.7 | 32.08 | 600 | 844.9 | 89.3 | 1100 | 966.7 | 43.1 |
| 3.7 | 650 | 438.2 | 10 | 400 | 623.6 | 90 | 900 | 719.2 | 32.73 | 600 | 840.8 | 89.2 | 1100 | 979.8 | 43.65 |
| 3.8 | 650 | 437.8 | 10 | 400 | 618.1 | 90 | 900 | 722.6 | 33.26 | 600 | 833.1 | 88.97 | 1100 | 983.4 | 44.1 |
| 3.9 | 650 | 445.1 | 10 | 400 | 622.2 | 90 | 900 | 733.2 | 33.94 | 600 | 835 | 88.95 | 1100 | 994.2 | 44.64 |
| 4 | 650 | 445.9 | 10 | 400 | 613.4 | 90 | 900 | 737.3 | 34.52 | 600 | 824.1 | 88.66 | 1100 | 998.4 | 45.1 |
| 4.1 | 650 | 443.8 | 10 | 400 | 609.6 | 90 | 900 | 738.3 | 34.92 | 600 | 818 | 88.33 | 1100 | 999.3 | 45.43 |
| 4.2 | 650 | 452.9 | 10 | 400 | 612 | 90 | 900 | 750.4 | 35.56 | 600 | 818.2 | 88.18 | 1100 | 1011.1 | 45.91 |
| 4.3 | 650 | 454.2 | 10 | 400 | 604.6 | 90 | 900 | 754.5 | 36.11 | 600 | 808.7 | 87.83 | 1100 | 1014.8 | 46.32 |
| 4.4 | 650 | 456.9 | 10 | 400 | 610.2 | 90 | 900 | 759.8 | 36.65 | 600 | 812.2 | 87.76 | 1100 | 1019.6 | 46.7 |
| 4.5 | 650 | 458.7 | 10 | 400 | 603.7 | 90 | 900 | 764.2 | 37.14 | 600 | 803.8 | 87.52 | 1100 | 1023.3 | 47.05 |
| 4.6 | 650 | 464.1 | 10 | 400 | 596.7 | 90 | 900 | 772 | 37.71 | 600 | 794.8 | 87.12 | 1100 | 1030.3 | 47.43 |
| 4.7 | 650 | 461 | 10 | 400 | 593.4 | 90 | 900 | 771.1 | 38.06 | 600 | 789.5 | 86.72 | 1100 | 1028.7 | 47.66 |
| 4.8 | 650 | 468.3 | 10 | 400 | 596.7 | 90 | 900 | 780.6 | 38.58 | 600 | 790.9 | 86.54 | 1100 | 1037.2 | 48 |
| 4.9 | 650 | 475.5 | 10 | 400 | 588.8 | 90 | 900 | 789.7 | 39.23 | 600 | 781 | 86.16 | 1100 | 1045.4 | 48.41 |
| 5 | 650 | 471.1 | 10 | 400 | 586.5 | 90 | 900 | 787.1 | 39.59 | 600 | 776.9 | 85.8 | 1100 | 1041.6 | 48.62 |
| 5.1 | 650 | 473.2 | 10 | 400 | 587.7 | 90 | 900 | 790.9 | 39.94 | 600 | 776.3 | 85.59 | 1100 | 1044.3 | 48.82 |
| 5.2 | 650 | 478.7 | 10.04 | 400 | 585.8 | 90 | 900 | 798 | 40.39 | 600 | 772.5 | 85.37 | 1100 | 1050.2 | 49.08 |
| 5.3 | 650 | 482.6 | 10.54 | 400 | 587.2 | 90 | 900 | 803.2 | 40.86 | 600 | 772.3 | 85.26 | 1100 | 1054.2 | 49.34 |
| 5.4 | 650 | 483.9 | 10.92 | 400 | 577.9 | 89.89 | 900 | 805.7 | 41.26 | 600 | 761.3 | 84.88 | 1100 | 1055.4 | 49.55 |
| 5.5 | 650 | 487.7 | 11.39 | 400 | 583 | 89.56 | 900 | 810.6 | 41.68 | 600 | 764.7 | 84.78 | 1100 | 1059 | 49.78 |
| 5.6 | 650 | 492.3 | 11.99 | 400 | 576.1 | 89.25 | 900 | 816.2 | 42.14 | 600 | 756.1 | 84.48 | 1100 | 1063.2 | 50.02 |

… (393 more rows and more columns in the original file)

**Sheet: Grade data**

| Grade loop data, 10 Hz |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: 4 June log as recorded. Middle: output of fan\_ctl.c and the drive model. Right: formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, s | Engine, rpm | Coolant, C | Intake man., C | Trans oil, C | A/C head, kPa | Comp. on | Retarder, % | Fan, old clutch, rpm | Request, rpm | Set-point, rpm | Fan, new drive, rpm | Duty, % | Source | Mode | Fan input, rpm |
| 0 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.1 | 0 | 86 | 47 | 84 | 905 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.2 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.3 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.4 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.5 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.6 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.7 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.8 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 0.9 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1 | 0 | 86 | 47 | 84 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.1 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.2 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.3 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.4 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.5 | 0 | 86 | 47 | 84 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.6 | 0 | 86 | 47 | 84 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.7 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.8 | 0 | 86 | 47 | 84 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 1.9 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.1 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.2 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.3 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.4 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.5 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.6 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.7 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.8 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 2.9 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.1 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.2 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.3 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.4 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.5 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.6 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.7 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.8 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 3.9 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.1 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.2 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.3 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.4 | 0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.5 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.6 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.7 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.8 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 4.9 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5 | 0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5.1 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5.2 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5.3 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5.4 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5.5 | 0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |
| 5.6 | 0 | 86 | 47 | 83.8 | 880 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NONE | OFF | 0 |

… (8,943 more rows and more columns in the original file)

## fan\_ctl.c

[Open the file](output/fan_ctl.c) · C file, 17 KB

```
/*----------------------------------------------------------------------------
 * fan_ctl.c   Fan speed control, electronic viscous fan drive
 * CF650 / Norvane EFD-660                    Module FCTL, chassis ECU (CEC2)
 *
 * Interface: fan_ctl.h (2026-06-02). Calibration: fan_ctl_cal.h.
 * Behavior:  VC-CF650-117 rev B, request curves r3, Norvane IS-2207 rev 4.
 *
 * One step:
 *   1 signals   hold the last good value, declare lost after 2 s, back after 5 s
 *   2 mode      off / purge / closed loop / open loop / failsafe
 *   3 request   five requests, highest wins, substitutes for lost signals
 *   4 set-point stay out of the slip heat range, reach limits, slew
 *   5 duty      PI on fan speed, or steady map, then one rate limiter for all
 *
 * The drive is reverse acting: more duty = slower fan.
 *--------------------------------------------------------------------------*/
#include <math.h>
#include <stdbool.h>
#include <stdint.h>

#include "fan_ctl.h"
#include "fan_ctl_cal.h"

/*---- Types and state ------------------------------------------------------*/

typedef struct
{
    float    val;           /* last good value                               */
    uint16_t bad_ticks;     /* consecutive steps with ok false               */
    uint16_t good_ticks;    /* consecutive steps with ok true while lost     */
    bool     lost;
} Signal_t;

typedef struct
{
    Signal_t eng;
    Signal_t coolant;
    Signal_t imt;
    Signal_t trans;
    Signal_t ac;
    Signal_t ret;
    Signal_t fan;

    float    coolant_h;     /* readings after the rising/falling rule        */
    float    imt_h;
    float    trans_h;
    float    ac_h;

    float    fan_filt_rpm;  /* fan speed for the loop, sensor noise taken off */

    uint16_t ret_on_ticks;
    uint16_t ret_off_ticks;
    bool     ret_full_fan;

    FanCtl_Mode_t mode;
    uint16_t purge_ticks;
    bool     purge_due;     /* engine has been off, purge not finished       */

    float    sp_rpm;
    bool     slip_above;    /* request has been above the slip heat range    */

    float    base_duty;     /* integrator, carried as a duty                 */
    float    nin_prev_rpm;
    float    duty_pct;      /* last output                                   */
} FanCtl_State_t;

static FanCtl_State_t S;

/*---- Small helpers --------------------------------------------------------*/

static float clampf(float x, float lo, float hi)
{
    return fminf(fmaxf(x, lo), hi);
}

/* Move from 'from' toward 'to' by at most up / down. */
static float slewf(float from, float to, float up, float down)
{
    return clampf(to, from - down, from + up);
}

/* Straight line between points, end values held. x[] ascending. */
static float interp1(const float x[], const float y[], uint16_t n, float xq)
{
    uint16_t i = 1u;

    if (xq <= x[0])      { return y[0]; }
    if (xq >= x[n - 1u]) { return y[n - 1u]; }
    while (xq > x[i])    { i++; }
    return y[i - 1u] + ((y[i] - y[i - 1u]) * ((xq - x[i - 1u]) / (x[i] - x[i - 1u])));
}

static void signal_init(Signal_t *s, float val)
{
    s->val        = val;
    s->bad_ticks  = 0u;
    s->good_ticks = 0u;
    s->lost       = false;
}

/* val is read only when ok is true; otherwise it is not defined. */
static void signal_update(Signal_t *s, float val, bool ok)
{
    if (ok)
    {
        s->val       = val;
        s->bad_ticks = 0u;
        if (s->lost)
        {
            s->good_ticks++;
            if (s->good_ticks >= CAL_T_BACK)
            {
                s->lost       = false;
                s->good_ticks = 0u;
            }
        }
    }
    else
    {
        s->good_ticks = 0u;
        if (s->bad_ticks < CAL_T_LOST) { s->bad_ticks++; }
        if (s->bad_ticks >= CAL_T_LOST) { s->lost = true; }
    }
}

/* Rising / falling rule. The returned value follows a rising reading exactly
 * and a falling one 'width' higher, which is the same as moving the curve
 * 'width' lower. In between it stays put, so one-count flips do nothing. */
static float hyst(float held, float reading, float width)
{
    return clampf(held, reading, reading + width);
}

/* Light first-order filter, so sensor noise does not work the valve. Starts
 * afresh on the first reading after a loss. While a reading is only being held
 * the filter holds too. */
static void fan_filter_update(void)
{
    if (S.fan.bad_ticks == 0u)
    {
        if (S.fan.lost) { S.fan_filt_rpm = S.fan.val; }
        else
        {
            S.fan_filt_rpm += (FAN_CTL_DT_S / (CAL_T_FAN_FILT_S + FAN_CTL_DT_S))
                            * (S.fan.val - S.fan_filt_rpm);
        }
    }
}

/*---- Drive steady map -----------------------------------------------------*/

/* Steady fan speed in one duty row at this input speed. Below the first
 * column the slip ratio of that column is kept. */
static float map_row(uint16_t row, float nin)
{
    if (nin < CAL_NIN_RPM[0])
    {
        return CAL_MAP_FAN_RPM[row][0] * (nin / CAL_NIN_RPM[0]);
    }
    return interp1(CAL_NIN_RPM, CAL_MAP_FAN_RPM[row], CAL_N_NIN, nin);
}

static float reach_max(float nin) { return map_row(0u, nin); }
static float reach_min(float nin) { return map_row(CAL_N_DUTY - 1u, nin); }

/* Duty that gives this steady fan speed at this input speed. */
static float map_duty(float fan, float nin)
{
    uint16_t i;
    float    n_hi = map_row(0u, nin);          /* speed at the lower duty */

    if (fan >= n_hi) { return CAL_MAP_DUTY[0]; }
    for (i = 1u; i < CAL_N_DUTY; i++)
    {
        const float n_lo = map_row(i, nin);
        if (fan >= n_lo)
        {
            return CAL_MAP_DUTY[i - 1u]
                 + ((CAL_MAP_DUTY[i] - CAL_MAP_DUTY[i - 1u]) * ((n_hi - fan) / (n_hi - n_lo)));
        }
        n_hi = n_lo;
    }
    return CAL_MAP_DUTY[CAL_N_DUTY - 1u];
}

/*---- Slip heat range ------------------------------------------------------*/

/* Fan speeds where C*N^2*(Nin-N) equals the limit: the two positive roots of
 * N^3 - Nin*N^2 + K = 0 with K = limit/C, in closed form. Returns false when
 * the limit cannot be reached at this input speed. */
static bool slip_range(float nin, float *bottom, float *top)
{
    const float third_turn = 2.0943951f;       /* 2*pi/3, rad */
    const float k  = CAL_SLIP_LIMIT_KW / CAL_SLIP_C_KW_RPM3;
    const float n3 = nin / 3.0f;
    float c;
    float phi;

    if ((4.0f * n3 * n3 * n3) <= k) { return false; }   /* peak, at N = 2/3 Nin */

    c       = 1.0f - (k / (2.0f * n3 * n3 * n3));
    phi     = acosf(clampf(c, -1.0f, 1.0f)) / 3.0f;
    *top    = n3 * (1.0f + (2.0f * cosf(phi)));
    *bottom = n3 * (1.0f + (2.0f * cosf(phi - third_turn)));
    return true;
}

/*---- 2 Mode ---------------------------------------------------------------*/

static FanCtl_Mode_t next_mode(void)
{
    const FanCtl_Mode_t run = S.fan.lost ? FAN_MODE_OPEN_LOOP : FAN_MODE_CLOSED_LOOP;
    FanCtl_Mode_t m = S.mode;

    if (S.eng.lost) { return FAN_MODE_FAILSAFE; }

    if (S.eng.val < CAL_ENG_OFF_RPM)
    {
        S.purge_due = true;
        return FAN_MODE_OFF;
    }

    if (m == FAN_MODE_FAILSAFE)
    {
        /* Engine speed is back. A purge still owed starts from Off. */
        m = S.purge_due ? FAN_MODE_OFF : run;
    }

    if (m == FAN_MODE_OFF)
    {
        if (S.eng.val < CAL_ENG_RUN_RPM) { return FAN_MODE_OFF; }
        m = FAN_MODE_PURGE;
        S.purge_ticks = 0u;
    }

    if (m == FAN_MODE_PURGE)
    {
        const bool hot = (S.coolant.val >= CAL_PURGE_END_COOLANT_C)
                      || ((!S.imt.lost) && (S.imt.val >= CAL_PURGE_END_IMT_C));

        if ((S.purge_ticks < CAL_T_PURGE) && (!hot) && (!S.coolant.lost))
        {
            S.purge_ticks++;
            return FAN_MODE_PURGE;
        }
        S.purge_due = false;
    }

    return run;
}

/*---- 3 Request ------------------------------------------------------------*/

static void retarder_update(void)
{
    if (S.ret.lost)
    {
        S.ret_on_ticks  = 0u;
        S.ret_off_ticks = 0u;
        S.ret_full_fan  = false;
        return;
    }

    if (S.ret.val >= CAL_RET_ON_PCT)
    {
        if (S.ret_on_ticks < CAL_T_RET_ON) { S.ret_on_ticks++; }
    }
    else
    {
        S.ret_on_ticks = 0u;
    }

    if (S.ret.val < CAL_RET_OFF_PCT)
    {
        if (S.ret_off_ticks < CAL_T_RET_OFF) { S.ret_off_ticks++; }
    }
    else
    {
        S.ret_off_ticks = 0u;
    }

    if (S.ret_on_ticks >= CAL_T_RET_ON)        { S.ret_full_fan = true; }
    else if (S.ret_off_ticks >= CAL_T_RET_OFF) { S.ret_full_fan = false; }
    else                                       { /* keep */ }
}

static void take_higher(float rpm, FanCtl_Source_t src, float *req, FanCtl_Source_t *win)
{
    if (rpm > *req)
    {
        *req = rpm;
        *win = src;
    }
}

static float winning_request(float full_rpm, bool comp_on, FanCtl_Source_t *win)
{
    float req = 0.0f;

    *win = FAN_SRC_NONE;

    S.coolant_h = hyst(S.coolant_h, S.coolant.val, CAL_HYST_TEMP_C);
    S.imt_h     = hyst(S.imt_h,     S.imt.val,     CAL_HYST_TEMP_C);
    S.trans_h   = hyst(S.trans_h,   S.trans.val,   CAL_HYST_TEMP_C);
    S.ac_h      = hyst(S.ac_h,      S.ac.val,      CAL_HYST_AC_KPA);
    retarder_update();

    if (S.coolant.lost) { take_higher(full_rpm, FAN_SRC_DEFAULT, &req, win); }
    else { take_higher(interp1(CAL_COOLANT_C, CAL_COOLANT_RPM, CAL_N_COOLANT, S.coolant_h),
                       FAN_SRC_COOLANT, &req, win); }

    if (S.imt.lost) { take_higher(CAL_SUB_IMT_RPM, FAN_SRC_DEFAULT, &req, win); }
    else { take_higher(interp1(CAL_IMT_C, CAL_IMT_RPM, CAL_N_IMT, S.imt_h),
                       FAN_SRC_IMT, &req, win); }

    if (S.trans.lost) { take_higher(CAL_SUB_TRANS_RPM, FAN_SRC_DEFAULT, &req, win); }
    else { take_higher(interp1(CAL_TRANS_C, CAL_TRANS_RPM, CAL_N_TRANS, S.trans_h),
                       FAN_SRC_TRANS_OIL, &req, win); }

    if (comp_on)
    {
        if (S.ac.lost) { take_higher(CAL_SUB_AC_RPM, FAN_SRC_DEFAULT, &req, win); }
        else { take_higher(interp1(CAL_AC_KPA, CAL_AC_RPM, CAL_N_AC, S.ac_h),
                           FAN_SRC_AC, &req, win); }
    }

    if (S.ret_full_fan) { take_higher(full_rpm, FAN_SRC_RETARDER, &req, win); }

    return req;
}

/*---- 4 Set-point ----------------------------------------------------------*/

/* Where the set-point should come to rest for this request. */
static float rest_target(float req, float nin, float rmin, float rmax)
{
    float target = req;
    float bottom;
    float top;

    if (slip_range(nin, &bottom, &top))
    {
        if (req > bottom)                                 { S.slip_above = true; }
        else if (req <= (bottom - CAL_SLIP_RELEASE_RPM))  { S.slip_above = false; }
        else                                              { /* keep */ }

        if (S.slip_above) { target = fmaxf(req, top + CAL_SLIP_TOP_MARGIN_RPM); }
    }
    else
    {
        S.slip_above = false;
    }

    return clampf(target, rmin, rmax);
}

/*---- 5 Duty ---------------------------------------------------------------*/

static float closed_loop_duty(float sp, float nin)
{
    const float kp  = interp1(CAL_NIN_RPM, CAL_KP, CAL_N_NIN, nin);
    const float ki  = interp1(CAL_NIN_RPM, CAL_KI, CAL_N_NIN, nin);
    const float err = sp - S.fan_filt_rpm;
    const float dut = CAL_DUTY_RATE * FAN_CTL_DT_S;
    float step;
    float raw;
    float lo;
    float hi;

    /* Input speed moved: shift the duty by what the steady map says is needed
     * to keep this fan speed, without waiting for the error to build. */
    S.base_duty += map_duty(sp, nin) - map_duty(sp, S.nin_prev_rpm);

    /* Integrate, unless the reading is only being held, or the duty is at a
     * range or rate limit and this step would push it further in. */
    step = (S.fan.bad_ticks == 0u) ? (-ki * err * FAN_CTL_DT_S) : 0.0f;
    raw  = (S.base_duty + step) - (kp * err);
    hi   = fminf(CAL_DUTY_RELEASED, S.duty_pct + dut);
    lo   = fmaxf(CAL_DUTY_ENGAGED,  S.duty_pct - dut);
    if (((raw > hi) && (step > 0.0f)) || ((raw < lo) && (step < 0.0f))) { step = 0.0f; }

    S.base_duty = clampf(S.base_duty + step, CAL_DUTY_ENGAGED, CAL_DUTY_RELEASED);
    return clampf(S.base_duty - (kp * err), CAL_DUTY_ENGAGED, CAL_DUTY_RELEASED);
}

/* The one place the output moves. Never faster than the valve allows. The only
 * jumps are between 0 and 5 %, because the card reads an open coil there. */
static float limit_duty(float want)
{
    const float step = CAL_DUTY_RATE * FAN_CTL_DT_S;
    float duty;

    if (want >= CAL_DUTY_MIN)
    {
        duty = (S.duty_pct < CAL_DUTY_MIN) ? CAL_DUTY_MIN
                                           : slewf(S.duty_pct, want, step, step);
    }
    else
    {
        duty = (S.duty_pct <= CAL_DUTY_MIN) ? CAL_DUTY_OFF
                                            : fmaxf(CAL_DUTY_MIN, S.duty_pct - step);
    }
    return duty;
}

/*---- Public ---------------------------------------------------------------*/

void FanCtl_Init(void)
{
    signal_init(&S.eng,     0.0f);
    signal_init(&S.coolant, CAL_INIT_TEMP_C);
    signal_init(&S.imt,     CAL_INIT_TEMP_C);
    signal_init(&S.trans,   CAL_INIT_TEMP_C);
    signal_init(&S.ac,      CAL_INIT_AC_KPA);
    signal_init(&S.ret,     0.0f);
    signal_init(&S.fan,     0.0f);

    S.coolant_h = CAL_INIT_TEMP_C;
    S.imt_h     = CAL_INIT_TEMP_C;
    S.trans_h   = CAL_INIT_TEMP_C;
    S.ac_h      = CAL_INIT_AC_KPA;

    S.fan_filt_rpm = 0.0f;

    S.ret_on_ticks  = 0u;
    S.ret_off_ticks = 0u;
    S.ret_full_fan  = false;

    S.mode        = FAN_MODE_OFF;
    S.purge_ticks = 0u;
    S.purge_due   = true;

    S.sp_rpm       = 0.0f;
    S.slip_above   = false;
    S.base_duty    = 0.0f;
    S.nin_prev_rpm = 0.0f;
    S.duty_pct     = CAL_DUTY_OFF;
}

void FanCtl_Step(const FanCtl_In_t *in, FanCtl_Out_t *out)
{
    const FanCtl_Mode_t mode_prev = S.mode;
    FanCtl_Source_t source;
    float nin;
    float rmin;
    float rmax;
    float req;
    float want;

    /* 1 signals */
    signal_update(&S.eng,     in->eng_rpm,      in->eng_rpm_ok);
    signal_update(&S.coolant, in->coolant_C,    in->coolant_ok);
    signal_update(&S.imt,     in->imt_C,        in->imt_ok);
    signal_update(&S.trans,   in->trans_oil_C,  in->trans_oil_ok);
    signal_update(&S.ac,      in->ac_head_kPa,  in->ac_head_ok);
    signal_update(&S.ret,     in->retarder_pct, in->retarder_ok);
    signal_update(&S.fan,     in->fan_rpm,      in->fan_rpm_ok);
    fan_filter_update();

    nin  = CAL_PULLEY_RATIO * S.eng.val;
    rmin = reach_min(nin);
    rmax = reach_max(nin);

    /* 2 mode */
    S.mode = next_mode();

    /* 3 request */
    req = winning_request(rmax, in->ac_comp_on, &source);

    if ((S.mode == FAN_MODE_CLOSED_LOOP) || (S.mode == FAN_MODE_OPEN_LOOP))
    {
        const bool entering = (mode_prev != FAN_MODE_CLOSED_LOOP)
                           && (mode_prev != FAN_MODE_OPEN_LOOP);
        float target;

        /* 4 set-point */
        if (entering)
        {
            /* Start from where the fan is. Without a reading: pumped out
             * after a purge, fully engaged after failsafe. */
            if (!S.fan.lost)                          { S.sp_rpm = S.fan_filt_rpm; }
            else if (mode_prev == FAN_MODE_FAILSAFE)  { S.sp_rpm = rmax; }
            else                                      { S.sp_rpm = rmin; }
            S.sp_rpm       = clampf(S.sp_rpm, rmin, rmax);
            S.slip_above   = false;
            S.base_duty    = map_duty(S.sp_rpm, nin);
            S.nin_prev_rpm = nin;
        }

        target   = rest_target(req, nin, rmin, rmax);
        S.sp_rpm = slewf(S.sp_rpm, target, CAL_SP_UP_RPM_S * FAN_CTL_DT_S,
                                           CAL_SP_DOWN_RPM_S * FAN_CTL_DT_S);
        /* Reach comes before slew when input speed moves the limits. */
        S.sp_rpm = clampf(S.sp_rpm, rmin, rmax);

        /* 5 duty */
        if ((target <= rmin) && (S.sp_rpm <= (rmin + CAL_SP_END_BAND_RPM)))
        {
            want        = CAL_DUTY_RELEASED;      /* no request: drive released */
            S.base_duty = want;
        }
        else if ((target >= rmax) && (S.sp_rpm >= (rmax - CAL_SP_END_BAND_RPM)))
        {
            want        = CAL_DUTY_ENGAGED;       /* full fan */
            S.base_duty = want;
        }
        else if (S.mode == FAN_MODE_OPEN_LOOP)
        {
            want        = map_duty(S.sp_rpm, nin);
            S.base_duty = want;
        }
        else
        {
            if (mode_prev == FAN_MODE_OPEN_LOOP)
            {
                /* Feedback is back: set the integrator so the duty carries on
                 * from its present value. */
                S.base_duty = S.duty_pct
                            + (interp1(CAL_NIN_RPM, CAL_KP, CAL_N_NIN, nin)
                               * (S.sp_rpm - S.fan_filt_rpm));
            }
            want = closed_loop_duty(S.sp_rpm, nin);
        }
        S.nin_prev_rpm = nin;
    }
    else
    {
        S.sp_rpm     = 0.0f;                      /* no set-point in use */
        S.slip_above = false;
        S.base_duty  = 0.0f;                      /* integrator cleared */
        if (S.mode == FAN_MODE_PURGE)         { want = CAL_DUTY_PURGE; }
        else if (S.mode == FAN_MODE_FAILSAFE) { want = CAL_DUTY_FAILSAFE; }
        else                                  { want = CAL_DUTY_OFF; }
    }

    S.duty_pct = limit_duty(want);

    out->duty_pct    = S.duty_pct;
    out->fan_req_rpm = req;
    out->fan_sp_rpm  = S.sp_rpm;
    out->source      = source;
    out->mode        = S.mode;
}
```

## fan\_ctl\_cal.h

[Open the file](output/fan_ctl_cal.h) · H file, 8 KB

```
/*----------------------------------------------------------------------------
 * fan_ctl_cal.h   Calibration for fan_ctl.c, CF650 / Norvane EFD-660
 *
 * Every table, gain, limit and time used by fan_ctl.c is here.
 * Included by fan_ctl.c only.
 *
 * Sources
 *   [117]   VC-CF650-117 rev B, targets and behavior
 *   [IS]    Norvane IS-2207 rev 4, EFD-660 interface sheet
 *   [R3]    CF650 fan speed request curves r3, incl. Rules tab
 *   [STAND] EFD660_stand_tests.xlsx and EFD660_step_runs.csv, June 2026
 *   [WB]    CF650_fan_control_design.xlsx, where the derivations are
 *--------------------------------------------------------------------------*/
#ifndef FAN_CTL_CAL_H
#define FAN_CTL_CAL_H

#include <stdint.h>
#include "fan_ctl.h"

/* seconds to whole task periods */
#define CAL_TICKS(s)              ((uint16_t)(((s) / FAN_CTL_DT_S) + 0.5f))

/*---- Installation ---------------------------------------------------------*/
#define CAL_PULLEY_RATIO          (1.15f)     /* fan input rpm / engine rpm [117] */

/*---- Engine state and purge [117] sec 4, [IS] sec 3 -----------------------*/
#define CAL_ENG_OFF_RPM           (300.0f)    /* below: Off                       */
#define CAL_ENG_RUN_RPM           (500.0f)    /* passed after Off: purge          */
#define CAL_T_PURGE               CAL_TICKS(45.0f)   /* counted from purge start  */
#define CAL_PURGE_END_COOLANT_C   (100.0f)    /* at or above: end purge early     */
#define CAL_PURGE_END_IMT_C       (75.0f)

/*---- Signal loss [117] sec 4 ----------------------------------------------*/
#define CAL_T_LOST                CAL_TICKS(2.0f)    /* ok false this long: lost  */
#define CAL_T_BACK                CAL_TICKS(5.0f)    /* ok true this long: back   */
#define CAL_SUB_IMT_RPM           (1900.0f)   /* substitute requests              */
#define CAL_SUB_TRANS_RPM         (1600.0f)
#define CAL_SUB_AC_RPM            (1200.0f)   /* only while compressor is on      */

/* Held value before a signal has ever been good. All are below the first
 * curve point, so they ask for no fan. They last CAL_T_LOST at most.         */
#define CAL_INIT_TEMP_C           (20.0f)
#define CAL_INIT_AC_KPA           (0.0f)

/*---- Duty, percent on-time. More duty = slower fan [IS] sec 1 -------------*/
#define CAL_DUTY_OFF              (0.0f)      /* engine stopped only              */
#define CAL_DUTY_MIN              (5.0f)      /* below this the card reads open   */
#define CAL_DUTY_PURGE            (95.0f)
#define CAL_DUTY_FAILSAFE         (5.0f)
#define CAL_DUTY_ENGAGED          (10.0f)     /* 12 % and below: fully engaged    */
#define CAL_DUTY_RELEASED         (90.0f)     /* 90 % and above: fully released   */
#define CAL_DUTY_RATE             (20.0f)     /* percent per second, max          */

/*---- Set-point [117] sec 2 ------------------------------------------------*/
#define CAL_SP_UP_RPM_S           (200.0f)
#define CAL_SP_DOWN_RPM_S         (100.0f)
#define CAL_SP_END_BAND_RPM       (30.0f)     /* this close to a reach limit that
                                               * is also the target: hold the end
                                               * duty instead of looping          */

/*---- Slip heat [IS] sec 4, [117] sec 3 ------------------------------------*/
#define CAL_SLIP_LIMIT_KW         (3.0f)      /* continuous                       */
#define CAL_SLIP_C_KW_RPM3        (1.013e-9f)
#define CAL_SLIP_TOP_MARGIN_RPM   (20.0f)     /* sit this far above the top edge,
                                               * so loop ripple and input speed
                                               * drift stay under the limit      */
#define CAL_SLIP_RELEASE_RPM      (100.0f)    /* come down when request is this
                                               * far below the bottom edge        */

/*---- Request curves [R3] ---------------------------------------------------
 * Straight line between points, end values held. 0 = no request.             */
#define CAL_HYST_TEMP_C           (2.0f)      /* falling curve sits this much lower */
#define CAL_HYST_AC_KPA           (100.0f)

#define CAL_N_COOLANT             (6u)
static const float CAL_COOLANT_C[CAL_N_COOLANT]   =
    {   92.0f,   94.0f,   97.0f,  100.0f,  103.0f,  106.0f };
static const float CAL_COOLANT_RPM[CAL_N_COOLANT] =
    {    0.0f,  600.0f, 1100.0f, 1700.0f, 2200.0f, 2650.0f };

#define CAL_N_IMT                 (5u)
static const float CAL_IMT_C[CAL_N_IMT]           =
    {   60.0f,   64.0f,   70.0f,   76.0f,   82.0f };
static const float CAL_IMT_RPM[CAL_N_IMT]         =
    {    0.0f,  600.0f, 1200.0f, 1900.0f, 2500.0f };

#define CAL_N_TRANS               (4u)
static const float CAL_TRANS_C[CAL_N_TRANS]       =
    {  108.0f,  112.0f,  118.0f,  124.0f };
static const float CAL_TRANS_RPM[CAL_N_TRANS]     =
    {    0.0f,  800.0f, 1600.0f, 2300.0f };

#define CAL_N_AC                  (4u)
static const float CAL_AC_KPA[CAL_N_AC]           =
    { 1450.0f, 1700.0f, 2000.0f, 2300.0f };
static const float CAL_AC_RPM[CAL_N_AC]           =
    {    0.0f,  600.0f, 1200.0f, 1600.0f };

/*---- Engine brake assist [R3] Rules ---------------------------------------*/
#define CAL_RET_ON_PCT            (60.0f)     /* at or above for CAL_T_RET_ON     */
#define CAL_RET_OFF_PCT           (40.0f)     /* below for CAL_T_RET_OFF          */
#define CAL_T_RET_ON              CAL_TICKS(2.0f)
#define CAL_T_RET_OFF             CAL_TICKS(5.0f)

/*---- Drive steady map and loop gains ---------------------------------------
 * Both are scheduled on FAN INPUT speed = CAL_PULLEY_RATIO x engine rpm.
 * Last column (3220 rpm) is extrapolated: the stand stops at 2900.           */
#define CAL_N_NIN                 (6u)
static const float CAL_NIN_RPM[CAL_N_NIN] =
    {  800.0f, 1400.0f, 1900.0f, 2400.0f, 2900.0f, 3220.0f };

/* Steady fan speed, rpm [STAND]. First row is the fully engaged drive (the
 * lower of the 5 and 10 % readings), last row the fully released drive (the
 * higher of the 90 and 95 % readings), so both ends are truly reachable.     */
#define CAL_N_DUTY                (17u)
static const float CAL_MAP_DUTY[CAL_N_DUTY] =
    { 10.0f, 15.0f, 20.0f, 25.0f, 30.0f, 35.0f, 40.0f, 45.0f, 50.0f,
      55.0f, 60.0f, 65.0f, 70.0f, 75.0f, 80.0f, 85.0f, 90.0f };
static const float CAL_MAP_FAN_RPM[CAL_N_DUTY][CAL_N_NIN] =
{
    {  765.0f, 1329.0f, 1784.0f, 2221.0f, 2638.0f, 2905.0f },   /* 10 % */
    {  754.0f, 1309.0f, 1755.0f, 2184.0f, 2597.0f, 2861.0f },   /* 15 % */
    {  730.0f, 1263.0f, 1696.0f, 2107.0f, 2505.0f, 2760.0f },   /* 20 % */
    {  702.0f, 1209.0f, 1621.0f, 2014.0f, 2389.0f, 2629.0f },   /* 25 % */
    {  670.0f, 1147.0f, 1535.0f, 1908.0f, 2264.0f, 2492.0f },   /* 30 % */
    {  631.0f, 1081.0f, 1441.0f, 1785.0f, 2123.0f, 2339.0f },   /* 35 % */
    {  597.0f, 1009.0f, 1341.0f, 1659.0f, 1972.0f, 2172.0f },   /* 40 % */
    {  553.0f,  928.0f, 1235.0f, 1525.0f, 1814.0f, 1999.0f },   /* 45 % */
    {  510.0f,  853.0f, 1123.0f, 1388.0f, 1646.0f, 1811.0f },   /* 50 % */
    {  467.0f,  773.0f, 1014.0f, 1250.0f, 1482.0f, 1630.0f },   /* 55 % */
    {  428.0f,  694.0f,  904.0f, 1116.0f, 1321.0f, 1452.0f },   /* 60 % */
    {  391.0f,  620.0f,  806.0f,  979.0f, 1170.0f, 1292.0f },   /* 65 % */
    {  350.0f,  545.0f,  707.0f,  864.0f, 1017.0f, 1115.0f },   /* 70 % */
    {  318.0f,  482.0f,  616.0f,  748.0f,  885.0f,  973.0f },   /* 75 % */
    {  286.0f,  426.0f,  540.0f,  652.0f,  767.0f,  841.0f },   /* 80 % */
    {  262.0f,  375.0f,  473.0f,  563.0f,  667.0f,  734.0f },   /* 85 % */
    {  241.0f,  343.0f,  421.0f,  503.0f,  591.0f,  648.0f }    /* 90 % */
};

/* Filter on measured fan speed, s. Counted in the margins.                   */
#define CAL_T_FAN_FILT_S          (0.3f)

/* PI gains, magnitudes. The drive is reverse acting; fan_ctl.c applies the
 * sign. Derivation and margins: [WB] Gains and margins.                      */
static const float CAL_KP[CAL_N_NIN] =            /* % duty per rpm           */
    {  0.2971f,  0.1292f,  0.0861f,  0.0645f,  0.0505f,  0.0438f };
static const float CAL_KI[CAL_N_NIN] =            /* % duty per rpm and s     */
    { 0.02410f, 0.01522f, 0.01278f, 0.01169f, 0.01057f, 0.00995f };

#endif /* FAN_CTL_CAL_H */
```
