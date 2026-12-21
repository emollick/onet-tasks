# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Gate5\_closure\_gate\_model.xlsx

[Open the file](output/Gate5_closure_gate_model.xlsx) · Excel workbook, 383 KB

**Sheet: Compare**

| Gate 5 closure: weekday morning inbound, all scenarios side by side |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gate 5 closed 28 Sep - 11 Dec 2026. Method TP-24-02, counts of 12-14 May 2026. Change the yellow cells; every scenario and the two charts update. |   |   |   |   |   |   |   |   |   |   |   |   |
| Controls are at base values: results match the memo. |   |   |   |   |   |   |   |   |   |   |   |   |
| CONTROLS |   |   |   |   |   |   |   |   |   |   |   |   |
| Early start sign-up, share of eligible staff |   | 0.4 | of Program Office staff who now arrive 0630-0730 |   |   |   |   |   |   |   |   |   |
| Traffic change, every gate |   | 0 | type 5% for five percent more; added before the early start and the split |   |   |   |   |   |   |   |   |   |
|   | ID-check lanes staffed |   |   | Single check, veh/h per lane |   | Tandem check, veh/h per lane |   |   |   |   |   |   |
| Gate | 0500-0600 | 0600-0830 | 0830-0900 | From study | Type over | From study | Type over |   |   |   |   |   |
| Gate 1, Haskell Pike | 3 | 4 | 3 | 395 |   | 500 |   | Type-over cells: leave blank to use the study rate. |   |   |   |   |
| Gate 5, Soldiers Run Rd (today only) | 2 | 3 | 2 | 390 |   | n/a | n/a |   |   |   |   |   |
| Gate 7, Fenwick Ave (only when opened) | 0 | 2 | 0 | 360 |   | n/a | n/a |   | Lowest sign-up at which scenario 6 passes |   |   | 0.2 |
| Gate 9, Bear Swamp Rd | 2 | 3 | 2 | 385 |   | 485 |   |   | ... with 5% more traffic on top |   |   | 0.38 |
| Gate 14, Olive Chapel Rd | 1 | 2 | 1 | 375 |   | n/a | n/a |   | Most extra traffic scenario 6 holds |   |   | 0.055 |
|   |   | SCENARIOS |   |   |   |   |   |   | ALSO TESTED |   |   |   |
| Scenario | Limit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
|   |   | Today | Closed, nothing else done | Closed, tandem at Gate 1 | Closed, tandem at Gate 9 | Closed, Gate 7 open | Closed, early start | Gate 7 open + early start | Scenario 6 with 5% more traffic | Tandem at Gate 1 + early start | Tandem at Gate 9 + early start | Tandem at Gates 1 and 9 |
| Gate 5 closed |   | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Tandem checks at Gate 1, 0600-0830 |   | No | No | Yes | No | No | No | No | No | Yes | No | Yes |
| Tandem checks at Gate 9, 0600-0830 |   | No | No | No | Yes | No | No | No | No | No | Yes | Yes |
| Gate 7 open, 0600-0830 |   | No | No | No | No | Yes | No | Yes | Yes | No | No | No |
| Program Office early start |   | No | No | No | No | No | Yes | Yes | Yes | Yes | Yes | No |
| Extra traffic in this column only |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.05 | 0 | 0 | 0 |
| ANSWER |   |   |   |   |   |   |   |   |   |   |   |   |
| Extra Security Forces people per morning | 6 | 0 | 0 | 4 | 3 | 5 | 0 | 5 | 5 | 4 | 3 | 7 |
| Passes all three tests at every open gate? |   | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | PASS | PASS | FAIL | FAIL | PASS |
| Within the Security Forces limit? |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No |
| TEST 1: longest queue per lane, ft |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 1 | 1275 | 222.222 | 3062.21 | 429.926 | 3062.21 | 1863.1 | 1484.04 | 690.473 | 1188.09 | 0 | 1484.04 | 429.926 |
| Gate 9 | 1250 | 0 | 3483.63 | 3483.63 | 376.755 | 1740.89 | 1464.93 | 382.463 | 831.354 | 1464.93 | 0 | 376.755 |
| Gate 14 | 600 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gate 7 | 450 | - | - | - | - | 0 | - | 0 | 0 | - | - | - |
| Gate 5 | 900 | 0 | - | - | - | - | - | - | - | - | - | - |
| TEST 2: longest wait, minutes |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 1 | 10 | 1.0127 | 13.9544 | 1.5477 | 13.9544 | 8.4901 | 6.7627 | 3.1465 | 5.4141 | 0 | 6.7627 | 1.5477 |
| Gate 9 | 10 | 0 | 14.4774 | 14.4774 | 1.2429 | 7.2349 | 6.088 | 1.5895 | 3.455 | 6.088 | 0 | 1.2429 |
| Gate 14 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gate 7 | 10 | - | - | - | - | 0 | - | 0 | 0 | - | - | - |
| Gate 5 | 10 | 0 | - | - | - | - | - | - | - | - | - | - |
| TEST 3: vehicles still in the queue at 0830, all lanes |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gate 9 | 0 | 0 | 9.775 | 9.775 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gate 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gate 7 | 0 | - | - | - | - | 0 | - | 0 | 0 | - | - | - |
| Gate 5 | 0 | 0 | - | - | - | - | - | - | - | - | - | - |
| Queue gone by |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 1 |   | 0730 | 0830 | 0745 | 0830 | 0815 | 0815 | 0800 | 0815 | no queue | 0815 | 0745 |
| Gate 9 |   | no queue | 0845 | 0845 | 0745 | 0815 | 0815 | 0800 | 0815 | 0815 | no queue | 0745 |
| Gate 14 |   | no queue | no queue | no queue | no queue | no queue | no queue | no queue | no queue | no queue | no queue | no queue |
| Gate 7 |   | - | - | - | - | no queue | - | no queue | no queue | - | - | - |
| Gate 5 |   | no queue | - | - | - | - | - | - | - | - | - | - |
| All three tests, by gate |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 1 |   | PASS | FAIL | PASS | FAIL | FAIL | FAIL | PASS | PASS | PASS | FAIL | PASS |
| Gate 9 |   | PASS | FAIL | FAIL | PASS | FAIL | FAIL | PASS | PASS | FAIL | PASS | PASS |
| Gate 14 |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Gate 7 |   | - | - | - | - | PASS | - | PASS | PASS | - | - | - |
| Gate 5 |   | PASS | - | - | - | - | - | - | - | - | - | - |
| FOR LUIS: peak-hour arrivals, vehicles per hour |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 1 |   | 1507 | 1947.47 | 1947.47 | 1947.47 | 1799.07 | 1751.96 | 1625.19 | 1706.45 | 1751.96 | 1751.96 | 1947.47 |
| Gate 9 |   | 978 | 1426.68 | 1426.68 | 1426.68 | 1294.27 | 1272.19 | 1159.09 | 1217.04 | 1272.19 | 1272.19 | 1426.68 |
| Gate 14 |   | 522 | 672.185 | 672.185 | 672.185 | 625.747 | 626.704 | 586.582 | 615.911 | 626.704 | 626.704 | 672.185 |

… (20 more rows in the original file)

(2 charts on this sheet)

**Sheet: Read me**

| Gate 5 closure model: read me |   |
|---|---|
| In the meeting |   |
| Change things on Compare | Yellow cells: sign-up, traffic, lanes staffed, rates (type-over columns), and the Yes/No switches in each scenario column. Row 3 turns amber when anything is off its base value. |
| Put it back | Base values are on Inputs from row 38. Easiest is to close without saving. |
| Sheets |   |
| Compare | All scenarios side by side: the three tests by gate, people needed, peak-hour arrivals for the off-base signals, delay, and two queue charts. |
| Inputs | Parameters, gates, processing rates worked up from the timed runs, base values. |
| Arrivals, Split | Averaged counts and the early start shift; where Gate 5 drivers go. |
| Run\_0 to Run\_6 | One sheet per scenario, same layout: results on top, 15-minute working below. |
| Run\_6\_plus5, Run\_A to C | Scenario 6 with 5% more traffic; the other two combinations inside six people; tandem at both gates (seven people). |
| Margins | Lowest sign-up that passes, with traffic as counted and 5% higher, and the most extra traffic scenario 6 holds. |
| Checks | Model against the May queue log, vehicles in = vehicles out, every combination of measures with its head count. |
| Counts data, Study data | Source data as received. |
| Method |   |
| TP-24-02, followed as written | 15-minute deterministic queue, 0500-0900, starting empty. Displaced Gate 5 drivers split by drive time with factor 0.16. Drivers at other gates stay put. No adjustment for waits. |
| Assumptions to know about |   |
| Early start | Sign-up applies equally at every gate, to Program Office drivers now arriving 0630-0730. They are moved 60 minutes earlier first, then Gate 5's drivers are split. Those who move to 0530-0600 arrive before Gate 7 opens, so they go to Gates 1, 9 and 14. |
| Traffic change | Applied to every bin at every gate before the early start and the split. |
| Gate 14 count | The Wed 13 May tube was cut. Bins from 0815 use the Tuesday and Thursday averages. |
| Queue at 0830 | Test 3 is read strictly: the modeled queue at 0830 must be zero. |
| Head count | Tandem needs one extra checker per staffed peak lane; Gate 7 needs its checkers plus three fixed posts. Changing peak lanes changes the head count. |
| Peak hour | Each gate's own highest 60 minutes of arrivals, so start times can differ. The early start moves it 15 minutes later at Gates 1 and 9. |
| Limits |   |
| Use it to compare measures | It does not predict the queue on a given day (TP-24-02 s.7). A queue of a few vehicles will show up at gates the model calls clear. |
| Not covered | Afternoon outbound, off-base signals, trucks at Gate 16. |

**Sheet: Inputs**

| Inputs and parameters |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells can be changed. Lanes, rates, sign-up and traffic are changed on Compare, not here; this sheet picks them up. |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Value | Source |   |   |   |   |   |   |   |   |   |
| Drive-time factor in the gate split, per minute | 0.16 | TP-24-02 s.3 |   |   |   |   |   |   |   |   |   |
| Queue length per vehicle, ft | 25 | TP-24-02 s.5 |   |   |   |   |   |   |   |   |   |
| Longest wait allowed, min | 10 | WG notes 6 Aug, test 2 |   |   |   |   |   |   |   |   |   |
| Queue must be gone by | 830 | WG notes 6 Aug, test 3 |   |   |   |   |   |   |   |   |   |
| Extra Security Forces people available per morning | 6 | WG notes 6 Aug, G. Perez |   |   |   |   |   |   |   |   |   |
| Gate 7 posts besides the checkers (overwatch, barrier, supervisor) | 3 | WG notes 6 Aug, table 3 |   |   |   |   |   |   |   |   |   |
| Early start applies to arrivals from | 630 | WG notes 6 Aug, B. Dean |   |   |   |   |   |   |   |   |   |
| Early start applies to arrivals before | 730 | WG notes 6 Aug, B. Dean |   |   |   |   |   |   |   |   |   |
| Peak staffing starts | 600 | Lane staffing, June 2026 |   |   |   |   |   |   |   |   |   |
| Peak staffing ends | 830 | Lane staffing, June 2026 |   |   |   |   |   |   |   |   |   |
| Processing rates rounded to nearest, veh/h per lane | 5 | TP-24-02 s.2 |   |   |   |   |   |   |   |   |   |
| Gates as used in the model |   |   |   |   |   |   |   |   |   |   |   |
| Gate | Lanes staffed 0500-0600 | Lanes staffed 0600-0830 | Lanes staffed 0830-0900 | Single check, veh/h per lane | Tandem check, veh/h per lane | Inbound queue lanes | Storage per lane, ft | Lanes built | Program Office share of arrivals 0630-0730 |   |   |
| 1 | 3 | 4 | 3 | 395 | 500 | 3 | 1275 | 4 | 0.24 |   |   |
| 5 | 2 | 3 | 2 | 390 | not possible | 2 | 900 | 3 | 0.34 |   |   |
| 7 | 0 | 2 | 0 | 360 | not possible | 1 | 450 | 2 | - |   |   |
| 9 | 2 | 3 | 2 | 385 | 485 | 2 | 1250 | 3 | 0.27 |   |   |
| 14 | 1 | 2 | 1 | 375 | not possible | 2 | 600 | 2 | 0.12 |   |   |
| Queue lanes, storage, lanes built: Gate inventory rev. 2 Jul 2026. Program Office share: badge data, 12-14 May 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Processing rate from the study (TP-24-02 s.2: total vehicles / total minutes x 60, rounded to nearest 5) |   |   |   |   |   |   |   |   |   |   |   |
| Gate and check | Gate | Check | Minutes timed | Vehicles | Pooled rate, veh/h | Rounded rate, veh/h |   |   |   |   |   |
| Gate 1, single check | 1 | Single | 124 | 816 | 394.839 | 395 |   |   |   |   |   |
| Gate 1, tandem check | 1 | Tandem | 80 | 667 | 500.25 | 500 |   |   |   |   |   |
| Gate 5, single check | 5 | Single | 90 | 585 | 390 | 390 |   |   |   |   |   |
| Gate 7, single check | 7 | Single | 72 | 432 | 360 | 360 |   |   |   |   |   |
| Gate 9, single check | 9 | Single | 92 | 590 | 384.783 | 385 |   |   |   |   |   |
| Gate 9, tandem check | 9 | Tandem | 99 | 800 | 484.849 | 485 |   |   |   |   |   |
| Gate 14, single check | 14 | Single | 60 | 375 | 375 | 375 |   |   |   |   |   |
| Base values of the controls (to reset Compare after the meeting) |   |   |   |   |   |   |   |   |   |   |   |
| Early start sign-up | 0.4 |   |   |   |   |   |   |   |   |   |   |
| Traffic change, every gate | 0 |   |   |   |   |   |   |   |   |   |   |
| Lanes staffed | 0500-0600 | 0600-0830 | 0830-0900 |   |   |   |   |   |   |   |   |
| 1 | 3 | 4 | 3 |   |   |   |   |   |   |   |   |
| 5 | 2 | 3 | 2 |   |   |   |   |   |   |   |   |
| 7 | 0 | 2 | 0 |   |   |   |   |   |   |   |   |
| 9 | 2 | 3 | 2 |   |   |   |   |   |   |   |   |
| 14 | 1 | 2 | 1 |   |   |   |   |   |   |   |   |
| Rate type-over cells on Compare: blank |   |   |   |   |   |   |   |   |   |   |   |
| Scenario switches on Compare, left to right: | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 6 at +5% | Combo A | Combo B | Combo C |
| Gate 5 closed | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Tandem at Gate 1 | No | No | Yes | No | No | No | No | No | Yes | No | Yes |
| Tandem at Gate 9 | No | No | No | Yes | No | No | No | No | No | Yes | Yes |
| Gate 7 open | No | No | No | No | Yes | No | Yes | Yes | No | No | No |
| Program Office early start | No | No | No | No | No | Yes | Yes | Yes | Yes | Yes | No |

**Sheet: Arrivals**

| Today's arrivals, and who moves with the early start |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: average of the three count days, bin by bin. Right: change in arrivals if 100% of eligible Program Office drivers signed up; the runs multiply it by the sign-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Average arrivals per 15 min, today |   |   |   | Days in the average |   |   |   |   | Change if 100% sign up |   |   |   |
| Bin start | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Early start bin? | Gate 1 | Gate 5 | Gate 9 | Gate 14 |
| 500 | 36 | 27 | 32.3333 | 20.3333 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 515 | 53.3333 | 38 | 47.3333 | 30 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 530 | 80.6667 | 54 | 65.6667 | 44 | 3 | 3 | 3 | 3 | 0 | 77.6 | 81.26 | 58.86 | 14.16 |
| 545 | 115.667 | 80 | 93.6667 | 59.3333 | 3 | 3 | 3 | 3 | 0 | 96.08 | 92.3667 | 68.76 | 16.12 |
| 600 | 167.333 | 116.667 | 124 | 75.3333 | 3 | 3 | 3 | 3 | 0 | 99.92 | 96.1067 | 71.19 | 16.88 |
| 615 | 226.667 | 175 | 168.333 | 95.6667 | 3 | 3 | 3 | 3 | 0 | 88.08 | 83.64 | 65.25 | 15.48 |
| 630 | 323.333 | 239 | 218 | 118 | 3 | 3 | 3 | 3 | 1 | -77.6 | -81.26 | -58.86 | -14.16 |
| 645 | 400.333 | 271.667 | 254.667 | 134.333 | 3 | 3 | 3 | 3 | 1 | -96.08 | -92.3667 | -68.76 | -16.12 |
| 700 | 416.333 | 282.667 | 263.667 | 140.667 | 3 | 3 | 3 | 3 | 1 | -99.92 | -96.1067 | -71.19 | -16.88 |
| 715 | 367 | 246 | 241.667 | 129 | 3 | 3 | 3 | 3 | 1 | -88.08 | -83.64 | -65.25 | -15.48 |
| 730 | 305.667 | 196.333 | 211 | 112.333 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 745 | 241.667 | 158 | 178 | 93.6667 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 800 | 190.667 | 124 | 143.667 | 76.3333 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 815 | 150.333 | 98.6667 | 111.333 | 64.5 | 3 | 3 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| 830 | 125.333 | 83 | 90 | 51.5 | 3 | 3 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| 845 | 101.333 | 65.6667 | 72 | 41.5 | 3 | 3 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| Total | 3301.67 | 2255.67 | 2315.33 | 1286.5 |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Drivers who move arrive 60 minutes (four bins) earlier at the gate they use today, keeping their place in the hour: 0630 goes to 0530 (TP-24-02 s.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Program Office drivers now arriving 0630-0730, all gates |   |   |   |   |   | 1041.75 |   |   |   |   |   |   |   |
| Of these, move at the sign-up on Compare |   |   |   |   |   | 416.701 |   |   |   |   |   |   |   |

**Sheet: Split**

| Where Gate 5 drivers go |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P(gate) = exp(-0.16 x minutes) / sum over open gates, by home area, weighted by the home area's share of Gate 5 vehicles (TP-24-02 s.3). Waits at the gates are not in the split. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gate 5 users, badge scans Wed 13 May |   |   | Drive time to base core, min |   |   |   | Share if Gate 7 is closed |   |   | Share if Gate 7 is open |   |   |   |
| Home area | Vehicles | Weight | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 |
| Kettering / Oakwood | 412 | 0.1848 | 24 | 23 | 27 | 33 | 0.5389 | 0.3334 | 0.1277 | 0.3301 | 0.3874 | 0.2043 | 0.0782 |
| Centerville / Washington Twp | 386 | 0.1731 | 31 | 30 | 30 | 40 | 0.4149 | 0.4868 | 0.0983 | 0.279 | 0.3274 | 0.3274 | 0.0661 |
| Miamisburg / West Carrollton | 358 | 0.1605 | 27 | 25 | 22 | 36 | 0.2888 | 0.6428 | 0.0684 | 0.2066 | 0.2846 | 0.4599 | 0.049 |
| Springboro / Franklin | 241 | 0.1081 | 37 | 35 | 31 | 46 | 0.2598 | 0.6786 | 0.0616 | 0.1914 | 0.2635 | 0.4998 | 0.0453 |
| Dayton - downtown and east | 274 | 0.1229 | 17 | 17 | 24 | 24 | 0.6051 | 0.1974 | 0.1974 | 0.377 | 0.377 | 0.123 | 0.123 |
| Beavercreek / Xenia | 213 | 0.0955 | 32 | 32 | 38 | 40 | 0.6021 | 0.2305 | 0.1674 | 0.3758 | 0.3758 | 0.1439 | 0.1045 |
| Huber Heights / Vandalia | 118 | 0.0529 | 30 | 32 | 39 | 32 | 0.5094 | 0.1207 | 0.3699 | 0.3719 | 0.27 | 0.0881 | 0.27 |
| Germantown / Farmersville | 146 | 0.0655 | 30 | 28 | 18 | 33 | 0.1185 | 0.8082 | 0.0733 | 0.1019 | 0.1403 | 0.6948 | 0.063 |
| Trotwood / Englewood | 82 | 0.0368 | 21 | 23 | 28 | 17 | 0.3103 | 0.1012 | 0.5885 | 0.2532 | 0.1839 | 0.0826 | 0.4803 |
| Total / weighted split | 2230 | 1 |   |   |   |   | 0.4238 | 0.4317 | 0.1445 | 0.281 | 0.3149 | 0.3043 | 0.0998 |
| In bins when Gate 7 is not open, the left split applies even in scenarios where it opens later in the morning. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Run\_0**

| Run: 0 - Today |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | No |   |   |   |   |   | Longest queue, vehicles |   |   |   | 26.6667 | 0 | - | 0 | 0 |
| Tandem at Gate 1 | No |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 222.222 | 0 | - | 0 | 0 |
| Tandem at Gate 9 | No |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | 900 | - | 1250 | 600 |
| Gate 7 open | No |   |   |   |   |   | Longest wait, min |   |   |   | 1.0127 | 0 | - | 0 | 0 |
| Sign-up used | 0 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | 0 | - | 0 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0730 | no queue | - | no queue | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | Yes | Yes | - | Yes | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | Yes | Yes | - | Yes | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | Yes | - | Yes | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | PASS | PASS | - | PASS | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1507 | 1039.33 | - | 978 | 522 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 630 | 630 | - | 630 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 3301.67 | 2255.67 | - | 2315.33 | 1286.5 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 8 | 0 | - | 0 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0 | 0 | 0 | 0 | 36 | 27 | 0 | 32.3333 | 20.3333 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0 | 0 | 0 | 0 | 53.3333 | 38 | 0 | 47.3333 | 30 |
| 530 | 545 | 1 | 80.6667 | 54 | 65.6667 | 44 | 0 | 0 | 0 | 0 | 80.6667 | 54 | 0 | 65.6667 | 44 |
| 545 | 600 | 1 | 115.667 | 80 | 93.6667 | 59.3333 | 0 | 0 | 0 | 0 | 115.667 | 80 | 0 | 93.6667 | 59.3333 |
| 600 | 615 | 2 | 167.333 | 116.667 | 124 | 75.3333 | 0 | 0 | 0 | 0 | 167.333 | 116.667 | 0 | 124 | 75.3333 |
| 615 | 630 | 2 | 226.667 | 175 | 168.333 | 95.6667 | 0 | 0 | 0 | 0 | 226.667 | 175 | 0 | 168.333 | 95.6667 |
| 630 | 645 | 2 | 323.333 | 239 | 218 | 118 | 0 | 0 | 0 | 0 | 323.333 | 239 | 0 | 218 | 118 |
| 645 | 700 | 2 | 400.333 | 271.667 | 254.667 | 134.333 | 0 | 0 | 0 | 0 | 400.333 | 271.667 | 0 | 254.667 | 134.333 |
| 700 | 715 | 2 | 416.333 | 282.667 | 263.667 | 140.667 | 0 | 0 | 0 | 0 | 416.333 | 282.667 | 0 | 263.667 | 140.667 |
| 715 | 730 | 2 | 367 | 246 | 241.667 | 129 | 0 | 0 | 0 | 0 | 367 | 246 | 0 | 241.667 | 129 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0 | 0 | 0 | 0 | 305.667 | 196.333 | 0 | 211 | 112.333 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0 | 0 | 0 | 0 | 241.667 | 158 | 0 | 178 | 93.6667 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0 | 0 | 0 | 0 | 190.667 | 124 | 0 | 143.667 | 76.3333 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0 | 0 | 0 | 0 | 150.333 | 98.6667 | 0 | 111.333 | 64.5 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0 | 0 | 0 | 0 | 125.333 | 83 | 0 | 90 | 51.5 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0 | 0 | 0 | 0 | 101.333 | 65.6667 | 0 | 72 | 41.5 |

… (more columns in the original file)

**Sheet: Run\_1**

| Run: 1 - Closed, nothing else done |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | Yes |   |   |   |   |   | Longest queue, vehicles |   |   |   | 367.466 | - | - | 278.69 | 0 |
| Tandem at Gate 1 | No |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 3062.21 | - | - | 3483.63 | 0 |
| Tandem at Gate 9 | No |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | - | - | 1250 | 600 |
| Gate 7 open | No |   |   |   |   |   | Longest wait, min |   |   |   | 13.9544 | - | - | 14.4774 | 0 |
| Sign-up used | 0 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | - | - | 9.775 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0830 | - | - | 0845 | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | No | - | - | No | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | No | - | - | No | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | - | - | No | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | FAIL | - | - | FAIL | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1947.47 | - | - | 1426.68 | 672.185 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 630 | - | - | 630 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 4257.61 | - | - | 3289.11 | 1612.45 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 399.467 | - | - | 325.378 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 47.4425 | 0 | 0 | 43.9893 | 24.2349 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0.4238 | 0 | 0.4317 | 0.1445 | 69.4376 | 0 | 0 | 63.738 | 35.491 |
| 530 | 545 | 1 | 80.6667 | 54 | 65.6667 | 44 | 0.4238 | 0 | 0.4317 | 0.1445 | 103.552 | 0 | 0 | 88.9786 | 51.8031 |
| 545 | 600 | 1 | 115.667 | 80 | 93.6667 | 59.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 149.57 | 0 | 0 | 128.203 | 70.8934 |
| 600 | 615 | 2 | 167.333 | 116.667 | 124 | 75.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 216.776 | 0 | 0 | 174.365 | 92.1918 |
| 615 | 630 | 2 | 226.667 | 175 | 168.333 | 95.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 300.831 | 0 | 0 | 243.881 | 120.954 |
| 630 | 645 | 2 | 323.333 | 239 | 218 | 118 | 0.4238 | 0 | 0.4317 | 0.1445 | 424.621 | 0 | 0 | 321.177 | 152.536 |
| 645 | 700 | 2 | 400.333 | 271.667 | 254.667 | 134.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 515.465 | 0 | 0 | 371.946 | 173.589 |
| 700 | 715 | 2 | 416.333 | 282.667 | 263.667 | 140.667 | 0.4238 | 0 | 0.4317 | 0.1445 | 536.126 | 0 | 0 | 385.695 | 181.512 |
| 715 | 730 | 2 | 367 | 246 | 241.667 | 129 | 0.4238 | 0 | 0.4317 | 0.1445 | 471.254 | 0 | 0 | 347.865 | 164.547 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 388.872 | 0 | 0 | 295.758 | 140.704 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 308.627 | 0 | 0 | 246.209 | 116.498 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 243.217 | 0 | 0 | 197.198 | 94.2515 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 192.148 | 0 | 0 | 153.928 | 78.7574 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 160.508 | 0 | 0 | 125.831 | 63.4936 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 129.163 | 0 | 0 | 100.349 | 50.9889 |

… (more columns in the original file)

**Sheet: Run\_2**

| Run: 2 - Closed, tandem at Gate 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | Yes |   |   |   |   |   | Longest queue, vehicles |   |   |   | 51.5911 | - | - | 278.69 | 0 |
| Tandem at Gate 1 | Yes |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 429.926 | - | - | 3483.63 | 0 |
| Tandem at Gate 9 | No |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | - | - | 1250 | 600 |
| Gate 7 open | No |   |   |   |   |   | Longest wait, min |   |   |   | 1.5477 | - | - | 14.4774 | 0 |
| Sign-up used | 0 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | - | - | 9.775 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0745 | - | - | 0845 | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | Yes | - | - | No | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | Yes | - | - | No | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | - | - | No | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | PASS | - | - | FAIL | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1947.47 | - | - | 1426.68 | 672.185 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 630 | - | - | 630 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 4257.61 | - | - | 3289.11 | 1612.45 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 22.4752 | - | - | 325.378 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 47.4425 | 0 | 0 | 43.9893 | 24.2349 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0.4238 | 0 | 0.4317 | 0.1445 | 69.4376 | 0 | 0 | 63.738 | 35.491 |
| 530 | 545 | 1 | 80.6667 | 54 | 65.6667 | 44 | 0.4238 | 0 | 0.4317 | 0.1445 | 103.552 | 0 | 0 | 88.9786 | 51.8031 |
| 545 | 600 | 1 | 115.667 | 80 | 93.6667 | 59.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 149.57 | 0 | 0 | 128.203 | 70.8934 |
| 600 | 615 | 2 | 167.333 | 116.667 | 124 | 75.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 216.776 | 0 | 0 | 174.365 | 92.1918 |
| 615 | 630 | 2 | 226.667 | 175 | 168.333 | 95.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 300.831 | 0 | 0 | 243.881 | 120.954 |
| 630 | 645 | 2 | 323.333 | 239 | 218 | 118 | 0.4238 | 0 | 0.4317 | 0.1445 | 424.621 | 0 | 0 | 321.177 | 152.536 |
| 645 | 700 | 2 | 400.333 | 271.667 | 254.667 | 134.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 515.465 | 0 | 0 | 371.946 | 173.589 |
| 700 | 715 | 2 | 416.333 | 282.667 | 263.667 | 140.667 | 0.4238 | 0 | 0.4317 | 0.1445 | 536.126 | 0 | 0 | 385.695 | 181.512 |
| 715 | 730 | 2 | 367 | 246 | 241.667 | 129 | 0.4238 | 0 | 0.4317 | 0.1445 | 471.254 | 0 | 0 | 347.865 | 164.547 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 388.872 | 0 | 0 | 295.758 | 140.704 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 308.627 | 0 | 0 | 246.209 | 116.498 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 243.217 | 0 | 0 | 197.198 | 94.2515 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 192.148 | 0 | 0 | 153.928 | 78.7574 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 160.508 | 0 | 0 | 125.831 | 63.4936 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 129.163 | 0 | 0 | 100.349 | 50.9889 |

… (more columns in the original file)

**Sheet: Run\_3**

| Run: 3 - Closed, tandem at Gate 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | Yes |   |   |   |   |   | Longest queue, vehicles |   |   |   | 367.466 | - | - | 30.1404 | 0 |
| Tandem at Gate 1 | No |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 3062.21 | - | - | 376.755 | 0 |
| Tandem at Gate 9 | Yes |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | - | - | 1250 | 600 |
| Gate 7 open | No |   |   |   |   |   | Longest wait, min |   |   |   | 13.9544 | - | - | 1.2429 | 0 |
| Sign-up used | 0 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | - | - | 0 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0830 | - | - | 0745 | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | No | - | - | Yes | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | No | - | - | Yes | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | - | - | Yes | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | FAIL | - | - | PASS | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1947.47 | - | - | 1426.68 | 672.185 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 630 | - | - | 630 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 4257.61 | - | - | 3289.11 | 1612.45 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 399.467 | - | - | 13.148 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 47.4425 | 0 | 0 | 43.9893 | 24.2349 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0.4238 | 0 | 0.4317 | 0.1445 | 69.4376 | 0 | 0 | 63.738 | 35.491 |
| 530 | 545 | 1 | 80.6667 | 54 | 65.6667 | 44 | 0.4238 | 0 | 0.4317 | 0.1445 | 103.552 | 0 | 0 | 88.9786 | 51.8031 |
| 545 | 600 | 1 | 115.667 | 80 | 93.6667 | 59.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 149.57 | 0 | 0 | 128.203 | 70.8934 |
| 600 | 615 | 2 | 167.333 | 116.667 | 124 | 75.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 216.776 | 0 | 0 | 174.365 | 92.1918 |
| 615 | 630 | 2 | 226.667 | 175 | 168.333 | 95.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 300.831 | 0 | 0 | 243.881 | 120.954 |
| 630 | 645 | 2 | 323.333 | 239 | 218 | 118 | 0.4238 | 0 | 0.4317 | 0.1445 | 424.621 | 0 | 0 | 321.177 | 152.536 |
| 645 | 700 | 2 | 400.333 | 271.667 | 254.667 | 134.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 515.465 | 0 | 0 | 371.946 | 173.589 |
| 700 | 715 | 2 | 416.333 | 282.667 | 263.667 | 140.667 | 0.4238 | 0 | 0.4317 | 0.1445 | 536.126 | 0 | 0 | 385.695 | 181.512 |
| 715 | 730 | 2 | 367 | 246 | 241.667 | 129 | 0.4238 | 0 | 0.4317 | 0.1445 | 471.254 | 0 | 0 | 347.865 | 164.547 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 388.872 | 0 | 0 | 295.758 | 140.704 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 308.627 | 0 | 0 | 246.209 | 116.498 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 243.217 | 0 | 0 | 197.198 | 94.2515 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 192.148 | 0 | 0 | 153.928 | 78.7574 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 160.508 | 0 | 0 | 125.831 | 63.4936 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 129.163 | 0 | 0 | 100.349 | 50.9889 |

… (more columns in the original file)

**Sheet: Run\_4**

| Run: 4 - Closed, Gate 7 open |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | Yes |   |   |   |   |   | Longest queue, vehicles |   |   |   | 223.572 | - | 0 | 139.271 | 0 |
| Tandem at Gate 1 | No |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 1863.1 | - | 0 | 1740.89 | 0 |
| Tandem at Gate 9 | No |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | - | 450 | 1250 | 600 |
| Gate 7 open | Yes |   |   |   |   |   | Longest wait, min |   |   |   | 8.4901 | - | 0 | 7.2349 | 0 |
| Sign-up used | 0 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | - | 0 | 0 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0815 | - | no queue | 0815 | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | No | - | Yes | No | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | Yes | - | Yes | Yes | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | - | Yes | Yes | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | FAIL | - | PASS | FAIL | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1799.07 | - | 327.247 | 1294.27 | 625.747 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 630 | - | 630 | 630 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 3985.18 | - | 600.758 | 3046.03 | 1527.2 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 189.395 | - | 0 | 120.793 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 47.4425 | 0 | 0 | 43.9893 | 24.2349 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0.4238 | 0 | 0.4317 | 0.1445 | 69.4376 | 0 | 0 | 63.738 | 35.491 |
| 530 | 545 | 1 | 80.6667 | 54 | 65.6667 | 44 | 0.4238 | 0 | 0.4317 | 0.1445 | 103.552 | 0 | 0 | 88.9786 | 51.8031 |
| 545 | 600 | 1 | 115.667 | 80 | 93.6667 | 59.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 149.57 | 0 | 0 | 128.203 | 70.8934 |
| 600 | 615 | 2 | 167.333 | 116.667 | 124 | 75.3333 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 200.118 | 0 | 36.734 | 159.502 | 86.9791 |
| 615 | 630 | 2 | 226.667 | 175 | 168.333 | 95.6667 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 275.844 | 0 | 55.101 | 221.586 | 113.135 |
| 630 | 645 | 2 | 323.333 | 239 | 218 | 118 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 390.496 | 0 | 75.2522 | 290.728 | 141.857 |
| 645 | 700 | 2 | 400.333 | 271.667 | 254.667 | 134.333 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 476.675 | 0 | 85.5377 | 337.335 | 161.451 |
| 700 | 715 | 2 | 416.333 | 282.667 | 263.667 | 140.667 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 495.767 | 0 | 89.0012 | 349.683 | 168.883 |
| 715 | 730 | 2 | 367 | 246 | 241.667 | 129 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 436.13 | 0 | 77.4562 | 316.525 | 153.556 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 360.839 | 0 | 61.818 | 270.745 | 131.931 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 286.067 | 0 | 49.7483 | 226.08 | 109.438 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 225.512 | 0 | 39.043 | 181.4 | 88.7111 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 178.06 | 0 | 31.0665 | 141.358 | 74.349 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 160.508 | 0 | 0 | 125.831 | 63.4936 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 129.163 | 0 | 0 | 100.349 | 50.9889 |

… (more columns in the original file)

**Sheet: Run\_5**

| Run: 5 - Closed, early start |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | Yes |   |   |   |   |   | Longest queue, vehicles |   |   |   | 178.085 | - | - | 117.195 | 0 |
| Tandem at Gate 1 | No |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 1484.04 | - | - | 1464.93 | 0 |
| Tandem at Gate 9 | No |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | - | - | 1250 | 600 |
| Gate 7 open | No |   |   |   |   |   | Longest wait, min |   |   |   | 6.7627 | - | - | 6.088 | 0 |
| Sign-up used | 0.4 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | - | - | 0 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0815 | - | - | 0815 | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | No | - | - | No | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | Yes | - | - | Yes | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | - | - | Yes | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | FAIL | - | - | FAIL | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1751.96 | - | - | 1272.19 | 626.704 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 645 | - | - | 645 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 4257.61 | - | - | 3289.11 | 1612.45 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 163.31 | - | - | 108.348 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 47.4425 | 0 | 0 | 43.9893 | 24.2349 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0.4238 | 0 | 0.4317 | 0.1445 | 69.4376 | 0 | 0 | 63.738 | 35.491 |
| 530 | 545 | 1 | 111.707 | 86.504 | 89.2107 | 49.664 | 0.4238 | 0 | 0.4317 | 0.1445 | 148.367 | 0 | 0 | 126.555 | 62.1639 |
| 545 | 600 | 1 | 154.099 | 116.947 | 121.171 | 65.7813 | 0.4238 | 0 | 0.4317 | 0.1445 | 203.66 | 0 | 0 | 171.657 | 82.6803 |
| 600 | 615 | 2 | 207.301 | 155.109 | 152.476 | 82.0853 | 0.4238 | 0 | 0.4317 | 0.1445 | 273.036 | 0 | 0 | 219.437 | 104.499 |
| 615 | 630 | 2 | 261.899 | 208.456 | 194.433 | 101.859 | 0.4238 | 0 | 0.4317 | 0.1445 | 350.242 | 0 | 0 | 284.424 | 131.981 |
| 630 | 645 | 2 | 292.293 | 206.496 | 194.456 | 112.336 | 0.4238 | 0 | 0.4317 | 0.1445 | 379.806 | 0 | 0 | 283.601 | 142.175 |
| 645 | 700 | 2 | 361.901 | 234.72 | 227.163 | 127.885 | 0.4238 | 0 | 0.4317 | 0.1445 | 461.375 | 0 | 0 | 328.492 | 161.803 |
| 700 | 715 | 2 | 376.365 | 244.224 | 235.191 | 133.915 | 0.4238 | 0 | 0.4317 | 0.1445 | 479.867 | 0 | 0 | 340.623 | 169.205 |
| 715 | 730 | 2 | 331.768 | 212.544 | 215.567 | 122.808 | 0.4238 | 0 | 0.4317 | 0.1445 | 421.843 | 0 | 0 | 307.322 | 153.521 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0.4238 | 0 | 0.4317 | 0.1445 | 388.872 | 0 | 0 | 295.758 | 140.704 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0.4238 | 0 | 0.4317 | 0.1445 | 308.627 | 0 | 0 | 246.209 | 116.498 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 243.217 | 0 | 0 | 197.198 | 94.2515 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 192.148 | 0 | 0 | 153.928 | 78.7574 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 160.508 | 0 | 0 | 125.831 | 63.4936 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 129.163 | 0 | 0 | 100.349 | 50.9889 |

… (more columns in the original file)

**Sheet: Run\_6**

| Run: 6 - Gate 7 open + early start |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is calculated. Change switches and controls on Compare. Results by gate on top, the 15-minute working below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Result |   |   |   | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| Gate 5 closed | Yes |   |   |   |   |   | Longest queue, vehicles |   |   |   | 82.8568 | - | 0 | 30.597 | 0 |
| Tandem at Gate 1 | No |   |   |   |   |   | Longest queue per lane, ft |   |   |   | 690.473 | - | 0 | 382.463 | 0 |
| Tandem at Gate 9 | No |   |   |   |   |   | Storage per lane, ft |   |   |   | 1275 | - | 450 | 1250 | 600 |
| Gate 7 open | Yes |   |   |   |   |   | Longest wait, min |   |   |   | 3.1465 | - | 0 | 1.5895 | 0 |
| Sign-up used | 0.4 |   |   |   |   |   | Vehicles in queue at 0830 |   |   |   | 0 | - | 0 | 0 | 0 |
| Traffic change used | 0 |   |   |   |   |   | Queue gone by |   |   |   | 0800 | - | no queue | 0800 | no queue |
|   |   |   |   |   |   |   | Queue stays on base |   |   |   | Yes | - | Yes | Yes | Yes |
|   |   |   |   |   |   |   | Wait within limit |   |   |   | Yes | - | Yes | Yes | Yes |
|   |   |   |   |   |   |   | Gone by 0830 |   |   |   | Yes | - | Yes | Yes | Yes |
|   |   |   |   |   |   |   | Gate passes |   |   |   | PASS | - | PASS | PASS | PASS |
|   |   |   |   |   |   |   | Peak-hour arrivals, veh/h |   |   |   | 1625.19 | - | 282.742 | 1159.09 | 586.582 |
|   |   |   |   |   |   |   | Peak hour starts |   |   |   | 645 | - | 630 | 645 | 630 |
|   |   |   |   |   |   |   | Arrivals 0500-0900 |   |   |   | 3995.1 | - | 578.891 | 3054.88 | 1530.3 |
|   |   |   |   |   |   |   | Total delay, veh-h |   |   |   | 60.0656 | - | 0 | 16.6532 | 0 |
| 15-minute bin |   |   | Arrivals at the gate used today, after early start |   |   |   | Split of Gate 5 drivers |   |   |   | Arrivals at each gate, veh |   |   |   |   |
| Start | End | Staffing period | Gate 1 | Gate 5 | Gate 9 | Gate 14 | Gate 1 | Gate 7 | Gate 9 | Gate 14 | Gate 1 | Gate 5 | Gate 7 | Gate 9 | Gate 14 |
| 500 | 515 | 1 | 36 | 27 | 32.3333 | 20.3333 | 0.4238 | 0 | 0.4317 | 0.1445 | 47.4425 | 0 | 0 | 43.9893 | 24.2349 |
| 515 | 530 | 1 | 53.3333 | 38 | 47.3333 | 30 | 0.4238 | 0 | 0.4317 | 0.1445 | 69.4376 | 0 | 0 | 63.738 | 35.491 |
| 530 | 545 | 1 | 111.707 | 86.504 | 89.2107 | 49.664 | 0.4238 | 0 | 0.4317 | 0.1445 | 148.367 | 0 | 0 | 126.555 | 62.1639 |
| 545 | 600 | 1 | 154.099 | 116.947 | 121.171 | 65.7813 | 0.4238 | 0 | 0.4317 | 0.1445 | 203.66 | 0 | 0 | 171.657 | 82.6803 |
| 600 | 615 | 2 | 207.301 | 155.109 | 152.476 | 82.0853 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 250.889 | 0 | 48.8381 | 199.676 | 97.5685 |
| 615 | 630 | 2 | 261.899 | 208.456 | 194.433 | 101.859 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 320.478 | 0 | 65.635 | 257.867 | 122.667 |
| 630 | 645 | 2 | 292.293 | 206.496 | 194.456 | 112.336 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 350.322 | 0 | 65.0179 | 257.293 | 132.949 |
| 645 | 700 | 2 | 361.901 | 234.72 | 227.163 | 127.885 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 427.861 | 0 | 73.9046 | 298.589 | 151.315 |
| 700 | 715 | 2 | 376.365 | 244.224 | 235.191 | 133.915 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 444.996 | 0 | 76.897 | 309.509 | 158.293 |
| 715 | 730 | 2 | 331.768 | 212.544 | 215.567 | 122.808 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 391.496 | 0 | 66.9222 | 280.244 | 144.024 |
| 730 | 745 | 2 | 305.667 | 196.333 | 211 | 112.333 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 360.839 | 0 | 61.818 | 270.745 | 131.931 |
| 745 | 800 | 2 | 241.667 | 158 | 178 | 93.6667 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 286.067 | 0 | 49.7483 | 226.08 | 109.438 |
| 800 | 815 | 2 | 190.667 | 124 | 143.667 | 76.3333 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 225.512 | 0 | 39.043 | 181.4 | 88.7111 |
| 815 | 830 | 2 | 150.333 | 98.6667 | 111.333 | 64.5 | 0.281 | 0.3149 | 0.3043 | 0.0998 | 178.06 | 0 | 31.0665 | 141.358 | 74.349 |
| 830 | 845 | 3 | 125.333 | 83 | 90 | 51.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 160.508 | 0 | 0 | 125.831 | 63.4936 |
| 845 | 900 | 3 | 101.333 | 65.6667 | 72 | 41.5 | 0.4238 | 0 | 0.4317 | 0.1445 | 129.163 | 0 | 0 | 100.349 | 50.9889 |

… (more columns in the original file)

… (9 more sheets in the original file: Run\_6\_plus5, Run\_A, Run\_B, Run\_C, Queue by time, Margins, Checks, Counts data, Study data)

## Gate5\_closure\_memo.docx

[Open the file](output/Gate5_closure_memo.docx) · Word document, 250 KB

**MEMORANDUM**

**To:** Gate 5 Closure Working Group

**From:** Transportation & Pavements Section, Engineering Flight

**Date:** 14 August 2026, for the 18 August meeting

**Subject: Gate 5 closure: open Gate 7 and run the Program Office early start**

#### Recommendation

While Gate 5 is closed (28 September to 11 December), open Gate 7 every weekday from 0600 to 0830, and start the duty day at 0630 for Program Office staff who sign up (40% of those eligible have said they will). **This takes five extra Security Forces people each morning:** two checkers, an overwatch, a barrier operator and a supervisor.

It needs both parts. No other option within Gabriel's limit of six keeps the queue off the public road, the wait under 10 minutes and the queue gone by 0830 at every open gate.

What we need from you:

- **Gabriel, by 21 August:** commit the five for Gate 7. Could you find seven if the early start falls short? (See Margin.)

- **Beatriz, by 4 September:** the final sign-up list. The plan depends on it.

- **Stephanie, by 11 September:** tell drivers Gate 7 opens at 0600, not before. Early starters who arrive sooner must use Gate 1, 9 or 14.

#### What each option does

With Gate 5 closed and nothing else done, its 2,260 morning drivers go mostly to Gates 1 and 9. Both queues back up to more than twice the room they have. Tandem checks at one gate fix that gate and leave the other failing. Gate 7 alone, or the early start alone, helps both gates but not enough.

| **Option**                                    | **Extra people** | **Gate 1 queue, ft** | **Gate 1 wait, min** | **Gate 9 queue, ft** | **Gate 9 wait, min** | **Queues gone by** | **Passes all?** |
|-----------------------------------------------|------------------|----------------------|----------------------|----------------------|----------------------|--------------------|-----------------|
| **Limit**                                     | **6**            | **1,275**            | **10**               | **1,250**            | **10**               | **0830**           |                 |
| 0 Today                                       | 0                | 222                  | 1.0                  | 0                    | 0.0                  | 0730               | Yes             |
| 1 Closed, nothing else done                   | 0                | **3,062**            | **14.0**             | **3,484**            | **14.5**             | **0845**           | **No**          |
| 2 Closed, tandem at Gate 1                    | 4                | 430                  | 1.5                  | **3,484**            | **14.5**             | **0845**           | **No**          |
| 3 Closed, tandem at Gate 9                    | 3                | **3,062**            | **14.0**             | 377                  | 1.2                  | 0830               | **No**          |
| 4 Closed, Gate 7 open                         | 5                | **1,863**            | 8.5                  | **1,741**            | 7.2                  | 0815               | **No**          |
| 5 Closed, early start at 40% sign-up          | 0                | **1,484**            | 6.8                  | **1,465**            | 6.1                  | 0815               | **No**          |
| **6 Gate 7 open + early start (recommended)** | **5**            | **690**              | **3.1**              | **382**              | **1.6**              | **0800**           | **Yes**         |
| Option 6 with 5% more traffic                 | 5                | 1,188                | 5.4                  | 831                  | 3.5                  | 0815               | Yes             |
| Fallback: tandem at Gates 1 and 9             | **7**            | 430                  | 1.5                  | 377                  | 1.2                  | 0745               | Yes             |

Red = over a limit. Queue is the longest per lane, measured back from the ID check; its limit is the room before the public road. Gates 7 and 14 show no queue in any row.

**Queue per lane through the morning.** Only option 6 stays under the line at both gates within six people.

(picture: Two line charts of queue length per lane by time of day at Gate 1 and Gate 9 for options 0 to 6, against the room available. Only option 6 and today stay under the line at both gates.)

#### Margin

- **5% more traffic at every gate: it holds, narrowly.** The Gate 1 queue reaches 1,188 ft of the 1,275 ft available and the wait is about 5 minutes. At about 6% more, the queue reaches Haskell Pike.

- **Sign-up: it needs at least 20%.** That is about 210 of the 1,040 Program Office drivers who now arrive between 0630 and 0730. Below that, the Gate 1 queue reaches Haskell Pike. With 5% more traffic it needs 38%, about 400 drivers, so the expected 40% leaves almost nothing to spare.

We suggest settling this on 4 September, when the list is final:

- **38% or more:** go ahead as planned.

- **20% to 37%:** go ahead, but there is less than 5% to spare for busier mornings. Keep recruiting.

- **Under 20%:** use the fallback, tandem checks at both Gates 1 and 9, in place of Gate 7. It takes seven people, needs no sign-up, and also holds with 5% more traffic. Gabriel, are the Gate 5 checkers (three at the peak) already counted in your six? If not, the seventh could come from there.

#### What to keep in mind

The model is good for choosing between options, not for predicting a given day. It assumes Gate 5 drivers pick a new gate by drive time, without knowing the waits, and that drivers at other gates stay put. For today it gives a longest queue of 27 vehicles at Gate 1, against 20 seen in May, and every gate is within the 10-vehicle tolerance in our method. The Gate 7 rate comes from one exercise in March; the gate has not run daily since 2019. The afternoon and the off-base signals are not covered.

**Luis:** peak-hour arrivals with option 6 are 1,625 at Gate 1 (1,507 today), 1,159 at Gate 9 (978), 587 at Gate 14 (522) and 283 at Gate 7 (closed today). The Gate 7 traffic comes in on Fenwick Ave, which meets Haskell Pike, so please include it in your runs. Every other option is in the model, on the Compare sheet.
