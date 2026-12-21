# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SH4\_Analysis.xlsx

[Open the file](output/SH4_Analysis.xlsx) · Excel workbook, 165 KB

**Sheet: Clauses**

| Basis of Design, clause by clause |   |   |   |   |   |
|---|---|---|---|---|---|
| SAC-SH4-001 issue 3. Figures are live from the other sheets. |   |   |   |   |   |
| Clause | Subject | Rev B | Evidence | Rev C | Evidence |
| 3.1 | Payload and gross load | OK | all checks here on gross load | OK | same |
| 3.2 | Speed, acceleration | OK | 200 ft/min, 3.0 ft/s2 | OK | fastest 190 ft/min, largest rate 4.0 ft/s2 |
| 3.3 | S-curve | OK | 1.25 s | OK | 0.30 s |
| 3.4 | Cue times | FAIL | creep zone makes up cues late: TUR-38 about 34 s (sheet Protection). The formula time hides it | OK | times met. TUR-01, 04, 12 and 33 need the new 38 ft trim agreed |
| 3.5 | Trims | OK | as listed | OK | measured as before |
| 4.1 | Stop in 18.0 in on one brake | FAIL | B2 only: 57 in, B1 only: 29 in | OK | largest 17.9 in with either brake |
| 4.2 | Overspeed 115 % | FAIL | fixed at 230 ft/min for all cues | OK | follows the cue. P-140 backs it up |
| 4.3 | Overload | FAIL | timer does not restart between peaks, and cannot be reset | OK | output at 480 ms, largest normal peak 2,561 lb |
| 4.4 | Slack rope | OK | trips when the switch closes | OK | trips when the switch opens, or below 200 lb |
| 4.5 | Fail safe | FAIL | LS3 on 13-14: broken wire not seen. Drive-ready relay not used | OK | LS3 on 11-12, drive-ready relay trips |
| 4.6 | New GO after any stop | FAIL | reset returns to MOVE (line 239). Dead-man held again also restarts | OK | reset and STOP both end at rest, GO needed |
| 4.7 | Brakes hold until the drive does | FAIL | P-215 = 0, line 187 checks RUN only | OK | P-215 = 90 %, line waits for TQPROVEN |
| 4.8 | End of travel | FAIL | passes the soft limit by 0.23 ft from creep | OK | stops from actual speed inside the limit |
| 5.1 | Motor torque at 206 V | FAIL | steady 111%, peak 159% | OK | steady 95%, peak 137% |
| 5.2 | Braking power | FAIL | up to 14.7 kW against 10.14 kW | OK | up to 10.10 kW |
| 5.3 | Repeated duty | OK | average 1.37 kW of 2.0 | OK | average 1.21 kW of 2.0 |
| 6.1 | Log every scan | OK | 20 ms | OK | 20 ms |
| 6.2 | Logs kept | FAIL | overwritten after 60 s, nothing saves them | OPEN | program holds each move. Console panel must still be set to save it |
| 6.3 | Load trace shows the ropes | FAIL | 1 kHz amplifier at 50 samples/s folds shaft vibration into the trace | OK | 10 Hz setting. Coupling alignment still to be put right |

**Sheet: Cues Rev C**

| Rev C settings, every cue against every limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Speeds, rates and trims are those in SH4\_cues\_RevC.csv. Change a blue cell and the checks below follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S-curve time P-151 |   |   | 0.3 | s |   | B1 closing time |   |   | 50 | ms |   | B2 closing time |   |   | 50 |
| B2 on the DC side after the KB2 wiring change. Controller trip: brakes dropped at once, drive torque held 60 ms (program change C-09). "OK if agreed": trim differs from the list, stays above the 37.5 ft masking line, needs Shirley Fox. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Settings and results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Description | Dir | Start ft | End ft | Payload lb | Speed ft/min | Accel ft/s2 | Decel ft/s2 | Required s | Type | Gross lb | Travel ft | Cue time s | Time margin s | Motor rpm |
| Limit |   |   | 1 | 44 | 2000 | 200 | 4 | 4 | list |   |   |   | list | 0 | 2700 |
| BoD clause |   |   | 4.8 | 4.8 | 3.1 | 3.2 | 3.2 | 3.2 | 3.4 |   |   |   | 3.4 | 3.4 | App. D1 |
| at or below the limit, except: end trims inside the soft limits, time margin zero or more, lowest rope load above the limit, soft-limit gap at least the gap needed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TRV-03 | Act I garden wall, preset | UP | 4 | 43 | 1240 | 60 | 3 | 3 | none | no limit | 1580 | 39 | 39.6333 | - | 580.597 |
| TRV-07 | Act I garden wall in | DOWN | 43 | 6 | 1240 | 185 | 3 | 2.5 | 14 | longest | 1580 | 37 | 13.4306 | 0.5694 | 1790.17 |
| TRV-19 | Act I garden wall out | UP | 6 | 43 | 1240 | 190 | 3 | 3 | 13.5 | longest | 1580 | 37 | 13.0398 | 0.4602 | 1838.56 |
| TRV-31 | Act III ceiling in | DOWN | 43 | 3 | 1620 | 174.5 | 4 | 2.1 | 15.2 | longest | 1960 | 40 | 15.1096 | 0.0904 | 1688.57 |
| TRV-44 | Act III ceiling out | UP | 3 | 43 | 1620 | 190 | 3 | 3 | 14.5 | longest | 1960 | 40 | 13.9871 | 0.5129 | 1838.56 |
| TUR-01 | Act I palace front, preset | UP | 4 | 38 | 2000 | 60 | 2.5 | 2.5 | none | no limit | 2340 | 34 | 34.7 | - | 580.597 |
| TUR-04 | Act I palace front in | DOWN | 38 | 2 | 2000 | 146.5 | 4 | 2.35 | 16 | longest | 2340 | 36 | 15.8687 | 0.1313 | 1417.62 |
| TUR-12 | Act I palace front out | UP | 2 | 38 | 2000 | 165 | 2.5 | 2.5 | 15.2 | longest | 2340 | 36 | 14.4909 | 0.7091 | 1596.64 |
| TUR-21 | Act II riddle screen in | DOWN | 43 | 9 | 1880 | 155 | 4 | 2.2 | 14.5 | longest | 2220 | 34 | 14.3713 | 0.1287 | 1499.88 |
| TUR-26 | Act II riddle screen out | UP | 9 | 43 | 1880 | 180 | 3 | 3 | 13 | longest | 2220 | 34 | 12.6333 | 0.3667 | 1741.79 |
| TUR-33 | Act III palace front in | DOWN | 38 | 2 | 2000 | 132 | 2.5 | 2 | 18 | longest | 2340 | 36 | 17.6536 | 0.3464 | 1277.31 |
| TUR-38 | Act III palace front, slow rise | UP | 2 | 43 | 2000 | 84.4 | 2.5 | 2.5 | 30 | timed +/- 0.5 s | 2340 | 41 | 30.0096 | 0.4904 | 816.707 |
| MAG-05 | Act I star drop in | DOWN | 43 | 8 | 620 | 185 | 3 | 3 | 13 | longest | 960 | 35 | 12.6791 | 0.3209 | 1790.17 |
| MAG-11 | Act I star drop out | UP | 8 | 43 | 620 | 190 | 3 | 3 | 13 | longest | 960 | 35 | 12.4082 | 0.5918 | 1838.56 |
| MAG-14 | Act I star drop, float | DOWN | 43 | 12 | 620 | 42.3 | 1 | 1 | 45 | timed +/- 0.5 s | 960 | 31 | 44.9766 | 0.4766 | 409.321 |
| MAG-22 | Act II temple in | DOWN | 43 | 12 | 1450 | 183 | 3.5 | 2.2 | 11.8 | longest | 1790 | 31 | 11.5928 | 0.2072 | 1770.82 |
| MAG-30 | Act II temple out | UP | 12 | 43 | 1450 | 180 | 3 | 3 | 12 | longest | 1790 | 31 | 11.6333 | 0.3667 | 1741.79 |
| MAG-36 | Finale temple, slow rise | UP | 12 | 40 | 1450 | 28.4 | 1 | 1 | 60 | timed +/- 0.5 s | 1790 | 28 | 59.9283 | 0.4283 | 274.816 |
| B. Every cue against every limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Failed checks | Verdict | Trims and load as listed | Payload | Speed | Accel / decel | S-curve | Cue time | Stop, B1 only | Stop, B2 only | Stop, controller trip | Overspeed at 115 % | No overload trip in a normal move | No slack trip in a normal move | Torque proven above hung load |
| BoD clause |   |   | list | 3.1 | 3.2 | 3.2 | 3.3 | 3.4 | 4.1 | 4.1 | 4.1 | 4.2 | 4.3 | 4.4 | 4.7 |
| TRV-03 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| TRV-07 | 0 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| TRV-19 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| TRV-31 | 0 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| TRV-44 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| TUR-01 | 0 | OK | OK if agreed | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| TUR-04 | 0 | OK | OK if agreed | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| TUR-12 | 0 | OK | OK if agreed | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| TUR-21 | 0 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| TUR-26 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| TUR-33 | 0 | OK | OK if agreed | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| TUR-38 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| MAG-05 | 0 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| MAG-11 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| MAG-14 | 0 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| MAG-22 | 0 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| MAG-30 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| MAG-36 | 0 | OK | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | OK |
| All | 0 | OK | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail |

… (more columns in the original file)

**Sheet: Cues Rev B**

| Rev B as issued, the same checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Speeds, rates and trims are those in SH4\_cues\_RevB.csv. B2 is switched on the AC side only, as drawn on sheet 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S-curve time P-151 |   |   | 1.25 | s |   | B1 closing time |   |   | 50 | ms |   | B2 closing time |   |   | 230 |
| Overspeed is fixed at 230 ft/min (program line 69). The 4.0 ft creep zone (line 71) reaches past every trim closer than 4 ft to a soft limit. Cue times shown leave out the creep, see sheet Protection. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Settings and results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Description | Dir | Start ft | End ft | Payload lb | Speed ft/min | Accel ft/s2 | Decel ft/s2 | Required s | Type | Gross lb | Travel ft | Cue time s | Time margin s | Motor rpm |
| Limit |   |   | 1 | 44 | 2000 | 200 | 4 | 4 | list |   |   |   | list | 0 | 2700 |
| BoD clause |   |   | 4.8 | 4.8 | 3.1 | 3.2 | 3.2 | 3.2 | 3.4 |   |   |   | 3.4 | 3.4 | App. D1 |
| at or below the limit, except: end trims inside the soft limits, time margin zero or more, lowest rope load above the limit, soft-limit gap at least the gap needed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TRV-03 | Act I garden wall, preset | UP | 4 | 43 | 1240 | 60 | 3 | 3 | none | no limit | 1580 | 39 | 40.5833 | - | 580.597 |
| TRV-07 | Act I garden wall in | DOWN | 43 | 6 | 1240 | 200 | 3 | 3 | 14 | longest | 1580 | 37 | 13.4611 | 0.5389 | 1935.32 |
| TRV-19 | Act I garden wall out | UP | 6 | 43 | 1240 | 200 | 3 | 3 | 13.5 | longest | 1580 | 37 | 13.4611 | 0.0389 | 1935.32 |
| TRV-31 | Act III ceiling in | DOWN | 43 | 3 | 1620 | 200 | 3 | 3 | 15.2 | longest | 1960 | 40 | 14.3611 | 0.8389 | 1935.32 |
| TRV-44 | Act III ceiling out | UP | 3 | 43 | 1620 | 200 | 3 | 3 | 14.5 | longest | 1960 | 40 | 14.3611 | 0.1389 | 1935.32 |
| TUR-01 | Act I palace front, preset | UP | 4 | 43 | 2000 | 60 | 3 | 3 | none | no limit | 2340 | 39 | 40.5833 | - | 580.597 |
| TUR-04 | Act I palace front in | DOWN | 43 | 2 | 2000 | 200 | 3 | 3 | 16 | longest | 2340 | 41 | 14.6611 | 1.3389 | 1935.32 |
| TUR-12 | Act I palace front out | UP | 2 | 43 | 2000 | 200 | 3 | 3 | 15.2 | longest | 2340 | 41 | 14.6611 | 0.5389 | 1935.32 |
| TUR-21 | Act II riddle screen in | DOWN | 43 | 9 | 1880 | 200 | 3 | 3 | 14.5 | longest | 2220 | 34 | 12.5611 | 1.9389 | 1935.32 |
| TUR-26 | Act II riddle screen out | UP | 9 | 43 | 1880 | 200 | 3 | 3 | 13 | longest | 2220 | 34 | 12.5611 | 0.4389 | 1935.32 |
| TUR-33 | Act III palace front in | DOWN | 43 | 2 | 2000 | 200 | 3 | 3 | 18 | longest | 2340 | 41 | 14.6611 | 3.3389 | 1935.32 |
| TUR-38 | Act III palace front, slow rise | UP | 2 | 43 | 2000 | 87 | 3 | 3 | 30 | timed +/- 0.5 s | 2340 | 41 | 30.0092 | 0.4908 | 841.866 |
| MAG-05 | Act I star drop in | DOWN | 43 | 8 | 620 | 200 | 3 | 3 | 13 | longest | 960 | 35 | 12.8611 | 0.1389 | 1935.32 |
| MAG-11 | Act I star drop out | UP | 8 | 43 | 620 | 200 | 3 | 3 | 13 | longest | 960 | 35 | 12.8611 | 0.1389 | 1935.32 |
| MAG-14 | Act I star drop, float | DOWN | 43 | 12 | 620 | 42.7 | 3 | 3 | 45 | timed +/- 0.5 s | 960 | 31 | 45.0469 | 0.4531 | 413.192 |
| MAG-22 | Act II temple in | DOWN | 43 | 12 | 1450 | 200 | 3 | 3 | 11.8 | longest | 1790 | 31 | 11.6611 | 0.1389 | 1935.32 |
| MAG-30 | Act II temple out | UP | 12 | 43 | 1450 | 200 | 3 | 3 | 12 | longest | 1790 | 31 | 11.6611 | 0.3389 | 1935.32 |
| MAG-36 | Finale temple, slow rise | UP | 12 | 40 | 1450 | 28.7 | 3 | 3 | 60 | timed +/- 0.5 s | 1790 | 28 | 59.946 | 0.446 | 277.719 |
| B. Every cue against every limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Failed checks | Verdict | Trims and load as listed | Payload | Speed | Accel / decel | S-curve | Cue time (formula only, creep left out) | Stop, B1 only | Stop, B2 only | Stop, controller trip | Overspeed at 115 % | No overload trip in a normal move | No slack trip in a normal move | Torque proven above hung load |
| BoD clause |   |   | list | 3.1 | 3.2 | 3.2 | 3.3 | 3.4 | 4.1 | 4.1 | 4.1 | 4.2 | 4.3 | 4.4 | 4.7 |
| TRV-03 | 3 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | FAIL | OK | OK | FAIL |
| TRV-07 | 4 | FAIL | OK | OK | OK | OK | OK | OK | OK | FAIL | FAIL | OK | OK | OK | FAIL |
| TRV-19 | 2 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | FAIL |
| TRV-31 | 7 | FAIL | OK | OK | OK | OK | OK | OK | FAIL | FAIL | FAIL | OK | OK | OK | FAIL |
| TRV-44 | 2 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | FAIL |
| TUR-01 | 3 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | FAIL | OK | OK | FAIL |
| TUR-04 | 7 | FAIL | OK | OK | OK | OK | OK | OK | FAIL | FAIL | FAIL | OK | OK | OK | FAIL |
| TUR-12 | 4 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | FAIL |
| TUR-21 | 6 | FAIL | OK | OK | OK | OK | OK | OK | FAIL | FAIL | FAIL | OK | OK | OK | FAIL |
| TUR-26 | 4 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | FAIL |
| TUR-33 | 7 | FAIL | OK | OK | OK | OK | OK | OK | FAIL | FAIL | FAIL | OK | OK | OK | FAIL |
| TUR-38 | 3 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | FAIL | OK | OK | FAIL |
| MAG-05 | 3 | FAIL | OK | OK | OK | OK | OK | OK | OK | FAIL | FAIL | OK | OK | OK | FAIL |
| MAG-11 | 2 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | FAIL |
| MAG-14 | 3 | FAIL | OK | OK | OK | OK | OK | OK | OK | OK | FAIL | FAIL | OK | OK | FAIL |
| MAG-22 | 6 | FAIL | OK | OK | OK | OK | OK | OK | FAIL | FAIL | FAIL | OK | OK | OK | FAIL |
| MAG-30 | 2 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | OK | OK | OK | FAIL |
| MAG-36 | 2 | FAIL | OK | OK | OK | OK | OK | OK | - | - | - | FAIL | OK | OK | FAIL |
| All | 70 | FAIL | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 0 fail | 5 fail | 7 fail | 8 fail | 5 fail | 0 fail | 0 fail | 18 fail |

… (more columns in the original file)

**Sheet: Speed limits**

| How fast each load may go, and the shortest time each fast cue can take |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All limits used in full, nothing held back. Column K above column J means the cue cannot be met as listed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowering: largest speed that still stops in 18.0 in on one brake (B2 rewired), then the largest deceleration the chopper absorbs at that speed |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Gross lb | Travel ft | Load torque N m | Decel on one brake m/s2 | Free-fall accel m/s2 | Max speed, stop ft/min | Speed used ft/min | Max decel, chopper ft/s2 | Required s | Shortest time s | Margin s | Reading |
| TRV-07 | 1580 | 37 | 35.2334 | 1.8857 | 1.4842 | 200.314 | 200 | 2.3062 | 14 | 12.5394 | 1.4606 | can be met |
| TRV-31 | 1960 | 40 | 43.7073 | 1.4751 | 1.7764 | 174.968 | 174.968 | 2.1085 | 15.2 | 15.0728 | 0.1272 | can be met, almost nothing in hand |
| TUR-04 | 2340 | 41 | 52.1811 | 1.0923 | 2.0489 | 147.281 | 147.281 | 2.3914 | 16 | 17.8228 | -1.8228 | cannot be met as listed: 1.8 s late at best |
| TUR-21 | 2220 | 34 | 49.5052 | 1.2103 | 1.9649 | 156.347 | 156.347 | 2.2325 | 14.5 | 14.2572 | 0.2428 | can be met |
| TUR-33 | 2340 | 41 | 52.1811 | 1.0923 | 2.0489 | 147.281 | 147.281 | 2.3914 | 18 | 17.8228 | 0.1772 | can be met, almost nothing in hand |
| MAG-05 | 960 | 35 | 21.4076 | 2.6239 | 0.9587 | 238.605 | 200 | 4 | 13 | 11.6333 | 1.3667 | can be met |
| MAG-22 | 1790 | 31 | 39.9163 | 1.6552 | 1.6483 | 186.539 | 186.539 | 2.1481 | 11.8 | 11.3834 | 0.4166 | can be met |
| TUR-04 from 38 ft | 2340 | 36 | 52.1811 | 1.0923 | 2.0489 | 147.281 | 147.281 | 2.3914 | 16 | 15.7859 | 0.2141 | can be met |
| Highest start trim for TUR-04 that meets 16.0 s with every limit used in full |   |   |   |   |   |   |   | 38.5256 | ft |   |   |   |
| Lowest start trim that keeps the piece behind borders 3 and 4 |   |   |   |   |   |   |   | 37.5 | ft |   |   |   |
| Start trim chosen |   |   |   |   |   |   |   | 38 | ft, 6 in above the masking line |   |   |   |
| Hoisting: largest speed at 100 % of the torque the motor gives on the 206 V supply |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Gross lb | Travel ft | Torque needed N m | Max motor rpm |   | Max speed, motor ft/min | Speed used ft/min | Accel = decel ft/s2 | Required s | Time s | Margin s | Reading |
| TRV-19 | 1580 | 37 | 37.0878 | 2579.5 |   | 266.57 | 200 | 3 | 13.5 | 12.5111 | 0.9889 | can be met as listed |
| TRV-44 | 1960 | 40 | 46.0077 | 2079.39 |   | 214.888 | 200 | 3 | 14.5 | 13.4111 | 1.0889 | can be met as listed |
| TUR-12 | 2340 | 41 | 54.9275 | 1741.71 |   | 179.992 | 179.992 | 3 | 15.2 | 14.9672 | 0.2328 | can be met as listed |
| TUR-26 | 2220 | 34 | 52.1107 | 1835.86 |   | 189.721 | 189.721 | 3 | 13 | 12.1066 | 0.8934 | can be met as listed |
| MAG-11 | 960 | 35 | 22.5344 | 4245.42 |   | 438.73 | 200 | 3 | 13 | 11.9111 | 1.0889 | can be met as listed |
| MAG-30 | 1790 | 31 | 42.0172 | 2276.87 |   | 235.297 | 200 | 3 | 12 | 10.7111 | 1.2889 | can be met as listed |
| Any load at 60 ft/min and 2.50 ft/s2, for presets and strikes that the cue list does not yet cover |   |   |   |   |   |   |   |   |   |   |   |   |
| Gross lb | Stop on one brake in | Peak braking kW | Steady hoist use | Peak torque | Peak load lb | Result |   |   |   |   |   |   |
| 960 | 2.5461 | 2.266 | 0.3724 | 0.655 | 1051.01 | OK |   |   |   |   |   |   |
| 1790 | 3.6747 | 3.4181 | 0.6943 | 1.0019 | 1959.69 | OK |   |   |   |   |   |   |
| 1960 | 4.0451 | 3.6541 | 0.7602 | 1.073 | 2145.8 | OK |   |   |   |   |   |   |
| 2220 | 4.7878 | 4.015 | 0.8611 | 1.1817 | 2430.45 | OK |   |   |   |   |   |   |
| 2340 | 5.2342 | 4.1816 | 0.9076 | 1.2318 | 2561.82 | OK |   |   |   |   |   |   |

**Sheet: Stopping**

| Category 0 stop, lowering, one brake, step by step |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| BoD 4.1. Time from the stop device to full torque of the one brake that works. The load speeds up from the moment drive torque goes until the brake holds. |   |   |   |   |   |   |
| Step | Varick &amp; Dunne sheet "Stopping" | Rev B, B1 only | Rev B, B2 only as drawn | Rev C at 200 ft/min | Rev C, TUR-04 | Note |
| Gross load lb | 2340 | 2340 | 2340 | 2340 | 2340 |   |
| Speed ft/min | 200 | 200 | 200 | 200 | 146.5 |   |
| SC1 response ms | 28 | 48 | 48 | 48 | 48 | worst case has two task periods, theirs has one |
| Contactor drop-out ms | 20 | 20 | 20 | 20 | 20 |   |
| Brake closing ms | 50 | 50 | 230 | 50 | 50 | B2: rectifier 3-4 linked on sheet 3, so only the AC side is switched |
| Device to full brake torque ms | 98 | 118 | 298 | 118 | 118 |   |
| Brake torque at speed N m | 100 | 80 | 80 | 80 | 80 | Appendix D3: use 80 % |
| Load torque at the motor N m | 52.1811 | 52.1811 | 52.1811 | 52.1811 | 52.1811 | efficiency 1.0 |
| Total inertia kg m2 | 0.1277 | 0.1277 | 0.1277 | 0.1277 | 0.1277 |   |
| Load accelerates meanwhile m/s2 | 0 | 2.0489 | 2.0489 | 2.0489 | 2.0489 | drive torque is gone when SC1 opens, brake not yet on |
| Speed when the brake holds ft/min | 200 | 228.233 | 300.831 | 228.233 | 174.733 |   |
| Travel before brake torque in | 3.92 | 4.9176 | 14.4408 | 4.9176 | 3.655 |   |
| Deceleration on one brake m/s2 | 1.8776 | 1.0923 | 1.0923 | 1.0923 | 1.0923 |   |
| Braking travel in | 10.8223 | 24.2256 | 42.0886 | 24.2256 | 14.1993 |   |
| Stopping distance in | 14.7423 | 29.1432 | 56.5294 | 29.1432 | 17.8543 | limit 18.0 in |
| Result | OK | FAIL | FAIL | FAIL | OK |   |
| Column E shows that rewiring B2 alone does not cure the stop. The full load must also come down more slowly. |   |   |   |   |   |   |
| Controller trips (overspeed, overload, slack rope, brake, drive) are checked from the trip output on sheet "Cues Rev C", column Y. Detection time comes before that and is on sheet "Protection". |   |   |   |   |   |   |

**Sheet: Motor**

| Motor torque on the supply at SH-4 |   |   |   |   |
|---|---|---|---|---|
| BoD 5.1. The drive cannot put out more than the mains voltage, so a 230 V motor on 206 V runs out of voltage, and then of torque, below its rated speed. |   |   |   |   |
| Step | Rev B as calculated, 230 V | Rev B on 206 V | TUR-12, Rev C | Note |
| Supply V | 230 | 206 | 206 |   |
| Speed ft/min | 200 | 200 | 165 |   |
| Acceleration ft/s2 | 3 | 3 | 2.5 |   |
| Motor speed rpm | 1935.32 | 1935.32 | 1596.64 |   |
| Full torque up to rpm | 1765 | 1580.83 | 1580.83 | P-102 / P-104 stay at 230 V / 60 Hz, the nameplate ratio |
| Output frequency at that point Hz | 60 | 53.7391 | 53.7391 |   |
| Torque available N m | 55.1916 | 49.4325 | 59.9182 |   |
| Torque needed, steady hoisting 2,340 lb N m | 54.9275 | 54.9275 | 54.9275 |   |
| Steady use of torque | 0.9952 | 1.1112 | 0.9167 | limit 100 % |
| Torque needed while accelerating N m | 78.4715 | 78.4715 | 74.5475 |   |
| Peak use of torque | 1.4218 | 1.5874 | 1.2442 | limit 150 % |
| Largest speed for 2,340 lb ft/min | 200.962 | 179.992 | 179.992 |   |
| Result | OK | FAIL | OK |   |
| Line reactor LR1 and the motor cable take a little more voltage than this sheet allows for. Check at the load test: 36.0 A or less in steady hoisting on TUR-38, TUR-12 and TUR-26. |   |   |   |   |

**Sheet: Braking power**

| Braking power and resistor duty |   |   |   |   |
|---|---|---|---|---|
| BoD 5.2 and 5.3. The worst moment is the start of deceleration at full speed, with the load and the rotating parts both giving power back. |   |   |   |   |
| Step | Varick &amp; Dunne sheet "Regeneration" | Rev B, full load | Rev C, TUR-04 | Note |
| Gross load lb | 2340 | 2340 | 2340 |   |
| Speed ft/min | 200 | 200 | 146.5 |   |
| Deceleration ft/s2 | 0 | 3 | 2.35 | left out of their sheet |
| Power from the load, steady kW | 10.0466 | 10.0466 | 7.3591 |   |
| Added by slowing the load kW | 0 | 0.9368 | 0.5375 |   |
| Added by the rotating parts kW | 0 | 3.7336 | 2.1423 |   |
| Peak braking power kW | 10.0466 | 14.717 | 10.039 |   |
| Chopper and resistor can absorb kW | 10.14 | 10.14 | 10.14 |   |
| Use | 0.9908 | 1.4514 | 0.99 |   |
| Result | OK | FAIL: drive trips F07 | OK |   |
| Resistor duty, heaviest lowering cue every 90 s (query Q2) |   |   |   |   |
| Travel ft | 36 | 41 |   | left TUR-04 from 38 ft, right from 43 ft |
| Energy returned per cue kJ | 108.503 | 123.573 |   |   |
| Average over 90 s kW | 1.2056 | 1.373 |   |   |
| Continuous rating kW | 2 | 2 |   |   |
| Use of continuous rating | 0.6028 | 0.6865 |   |   |
| Short-time rating, 20 s kW | 12 | 12 |   | above the chopper peak, so the peak is covered |
| Quick stop (P-153) and default deceleration (P-152) at the fastest speed of each lowering cue |   |   |   |   |
| Cue | Speed ft/min | Peak kW at 4.00 ft/s2 (Rev B P-153) | Peak kW at 2.10 ft/s2 (Rev C) | Result Rev C |
| TRV-07 | 185 | 11.6597 | 9.1019 | OK |
| TRV-31 | 174.5 | 12.5984 | 10.1017 | OK |
| TUR-04 | 146.5 | 11.9205 | 9.7539 | OK |
| TUR-21 | 155 | 12.1633 | 9.8945 | OK |
| TUR-33 | 132 | 10.7407 | 8.7885 | OK |
| MAG-05 | 185 | 8.8913 | 6.4789 | OK |
| MAG-22 | 183 | 12.4612 | 9.8823 | OK |

**Sheet: Vibration**

| What the 0.81 Hz signal is |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Runs T1 to T5 of May 19, read from sheet "Test data". A true rope bounce keeps its frequency when the speed changes. This signal does not. |   |   |   |   |   |   |
| Run | T1 | T2 | T3 | T4 | T5 | Note |
| Speed, constant part ft/min | 159.991 | 139.993 | 109.999 | 60.0017 | -159.984 |   |
| Motor shaft frequency Hz | 25.8029 | 22.5776 | 17.7403 | 9.6769 | 25.8018 | one cycle per motor turn |
| Where that appears at 25 samples/s Hz | 0.8029 | 2.4224 | 7.2597 | 9.6769 | 0.8018 | 25 - 25.80 gives 0.80 Hz at 160 ft/min |
| Strongest line found in the log Hz | 0.804 | 2.42 | 7.259 | 9.677 | 0.805 | from the spectrum of the constant-speed part |
| Difference Hz | 0.0011 | 0.0024 | 0.0007 | 0.0001 | 0.0032 | the rule holds for all five runs |
| Amplitude at the shaft frequency lb | 27.5619 | 26.9876 | 27.0086 | 26.8396 | 27.0791 | same at every speed: geometry, such as a coupling out of line |
| Amplitude at 0.81 Hz lb | 27.5546 | 0.4098 | 0.2928 | 0.1791 | 27.0213 | only where the speed is 160 ft/min |
| Bounce after the stop Hz | 5.18 | 5.24 | 5.03 | 5.21 | 5.15 | true rope bounce, from the 1.5 s after rest |
| True bounce of the load on its ropes: f = sqrt(k g / W) / (2 pi), k = 2,000 lb / 0.375 in |   |   |   |   |   |   |
| Gross load lb | 960 | 1580 | 1840 | 1960 | 2340 | Note |
| Bounce frequency Hz | 7.371 | 5.7456 | 5.3242 | 5.1586 | 4.7212 | 5.3 Hz at 1,840 lb agrees with about 5.2 Hz in the log |
| Period s | 0.1357 | 0.174 | 0.1878 | 0.1938 | 0.2118 | shorter than 0.30 s at every load |
| Share of the ramp force left as bounce, S-curve 0.30 s | 0.0887 | 0.1409 | 0.1901 | 0.2034 | 0.217 |   |
| Same, S-curve 1.25 s | 0.0215 | 0.024 | 0.0423 | 0.0487 | 0.0164 |   |
| Bounce left after a 2.5 ft/s2 ramp, 0.30 s, in | 0.0012 | 0.0032 | 0.0051 | 0.0058 | 0.0074 | about the thickness of a sheet of paper |
| Amplifier LA-4, switch SW2. Share of a signal that passes, 2-pole filter: 1 / sqrt(1 + (f/fc)^4) |   |   |   |   |   |   |
| Setting | Cut-off Hz | Motor turn at fastest Rev C cue | Bounce at 2,340 lb | Step time ms | Overload output at ms | Reading |
| Frequency Hz |   | 30.6426 | 4.7212 |   |   | overload time: step + 5 ms input + 20 ms scan + 400 ms + 20 ms scan. Limit 500 ms |
| SW2-1 OFF, SW2-2 OFF (Rev B) | 1000 | 1 | 1 | 0.35 | 445.35 | shaft vibration passes whole and folds down into the load trace |
| SW2-1 ON, SW2-2 OFF | 100 | 0.9956 | 1 | 3.5 | 448.5 | same fault |
| SW2-1 OFF, SW2-2 ON (Rev C) | 10 | 0.1059 | 0.976 | 35 | 480 | shaft vibration cut, bounce kept, trip in time |
| SW2-1 ON, SW2-2 ON | 1 | 0.0011 | 0.0448 | 350 | 795 | bounce lost, overload trip too late |

**Sheet: Protection**

| Protection timing and end of travel |   |   |   |
|---|---|---|---|
| BoD 4.2, 4.3, 4.7, 4.8. Hand checks behind the program changes. |   |   |   |
| End of travel, Rev B: creep at 20 ft/min starts 4.0 ft before the soft limit (program lines 70, 71, 210 to 215) |   |   |   |
| Step | Rev B, TUR-38 | Rev C speed of TUR-04 with the Rev B zone | Note |
| Programmed speed ft/s | 1.45 | 2.4417 |   |
| Acceleration ft/s2 | 3 | 4 |   |
| Deceleration ft/s2 | 3 | 2.35 |   |
| S-curve s | 1.25 | 0.3 |   |
| Travel ft | 41 | 36 |   |
| Part of the travel inside the zone ft | 3 | 3 |   |
| Creep speed ft/s | 0.3333 | 0.3333 |   |
| Start ramp: time s | 1.7333 | 0.9104 |   |
| Full speed: time s | 25.3402 | 13.0602 |   |
| Ramp to creep: time s | 1.6222 | 1.1972 |   |
| Stop ramp: time s | 1.3611 | 0.4418 |   |
| Creep: time s | 3.98 | 3.7959 |   |
| Cue time with the creep s | 34.0369 | 19.4055 | TUR-38 needs 30.0 +/- 0.5, TUR-04 needs 16.0 |
| Travel past the soft limit when stopped from creep ft | 0.2269 | 0.0736 | command goes to zero only at the limit. BoD 4.8 allows none |
| Overload (program lines 129 to 135) |   |   |   |
| Trip output after the load passes 2,574 lb, Rev C ms | 480 |   | limit 500 ms |
| Peak rope load, 2,340 lb hoisted at 4.0 ft/s2 lb | 2630.92 |   | would trip, so full-load cues use 2.5 ft/s2 or less |
| Peak rope load in Rev C, all cues lb | 2561.28 |   | limit 2,574 lb |
| Torque needed to hold 2,340 lb, % of rated | 0.8622 |   | P-215 set to 90 %. Program factor 0.03685 % per lb |
| Torque factor, % of rated per lb | 0.0368 |   | constant cTQ\_PCT\_LB |
| Torque to hold the lightest load, 960 lb, % of rated | 0.3537 |   | preset, word 6 |
| Overspeed |   |   |   |
| Rev B trip for MAG-36 (28.7 ft/min), times the cue speed | 8.0139 |   | limit 1.15 |
| P-131 maximum speed rpm | 1936 |   |   |
| P-140 in Rev B, times P-131 | 1.1674 |   | limit 1.15 |
| P-140 in Rev C, times P-131 | 1.1493 |   | limit 1.15 |
| Encoder (query Q1) |   |   |   |
| Channel A or B at 200 ft/min kHz | 66.0591 |   | card limit 100 kHz is per channel |
| Count rate x4 kHz | 264.236 |   | not what the card limit refers to |
| Channel at the drive overspeed trip, 2,225 rpm kHz | 75.9467 |   |   |
| TUR-04: start delay after GO |   |   |   |
| GO to first movement, estimated s | 0.35 |   | simulation, drive assumed to prove torque in 0.1 s. Measure at commissioning |
| Cue time from first movement s | 15.8687 |   |   |
| From the gong to at trim s | 16.2187 |   | list: 16 s |
| Height above trim 16.0 s after the gong in | 0.164 |   | last part of the S-curve |

**Sheet: Program test**

| Rev C program run against a model of the hoist |   |   |   |
|---|---|---|---|
| The text of SH4\_HoistCtl\_RevC.st and of Rev B was run scan by scan (20 ms) against a model of the drive, brakes, SC1 and load. Results are typed in, not live. This is a desk test, not a compile on the PX-3. |   |   |   |
| Test | Rev B | Rev C | BoD |
| All 18 cues, normal run | seven up cues late, see below | all end at trim, none trips, none meets the slowdown | 3.4, 4.8 |
| E-stop in TUR-04 at full speed, B1 failed, worst-case times | 56.4 in | 17.9 in | 4.1 |
| E-stop in TUR-04 at full speed, B2 failed, worst-case times | 29.0 in | 17.9 in | 4.1 |
| Controller trip in TUR-04, one brake, from the trip output | - | 16.8 in | 4.1 |
| Fault cleared and RESET pressed, no GO | runs on by itself | stays at rest, finishes the cue on a new GO | 4.6 |
| Dead-man released for 0.4 s and held again, no GO | runs on by itself | ramps down, stays at rest | 4.6 |
| Load 2,940 lb from mid travel | trips | trips 0.40 s after the filtered signal passes | 4.3 |
| Two 0.1 s load peaks, 0.5 s apart | trips (nuisance) | no trip | 4.3 |
| Slack switch operates | trips | trips | 4.4 |
| Slack switch wire broken | no trip | trips | 4.5 |
| MAG-36 runs 8 ft/min too fast | no trip | trips | 4.2 |
| Drive-ready relay lost in mid travel | no trip | trips, brakes set | 4.5 |
| Drive never proves torque | brakes released | brakes stay set, fault after 2 s | 4.7 |
| Positioner misses the trim, 60 to 200 ft/min, up | rest at 44.11 to 44.13 ft | rest at 43.2 to 43.9 ft | 4.8 |
| Positioner misses the trim, 147 ft/min, down | rest at 0.85 ft | rest at 1.2 ft or higher | 4.8 |
| E-stop in TUR-04, both brakes working at full torque | - | 6.3 in | 4.1 |
| End trim entered outside the soft limits | accepted | refused | 4.8 |
| Log after MAG-36 | overwritten in 60 s | 3,000 samples held for saving | 6.2 |
| Cue time to rest in the simulation, s |   |   |   |
| Cue | Rev B | Rev C | Required |
| TRV-03 | 44.7 | 39.5 | none |
| TRV-07 | 13.3 | 13.3 | 14 |
| TRV-19 | 14.1 | 12.9 | 13.5 |
| TRV-31 | 15 | 15 | 15.2 |
| TRV-44 | 15 | 13.9 | 14.5 |
| TUR-01 | 44.7 | 34.6 | none |
| TUR-04 | 15.3 | 15.7 | 16 |
| TUR-12 | 15.3 | 14.4 | 15.2 |
| TUR-21 | 12.4 | 14.2 | 14.5 |
| TUR-26 | 13.2 | 12.5 | 13 |
| TUR-33 | 15.3 | 17.5 | 18 |
| TUR-38 | 33.8 | 29.9 | 30 |
| MAG-05 | 12.7 | 12.6 | 13 |
| MAG-11 | 13.5 | 12.3 | 13 |
| MAG-14 | 44.4 | 44.8 | 45 |
| MAG-22 | 11.5 | 11.5 | 11.8 |
| MAG-30 | 12.3 | 11.5 | 12 |
| MAG-36 | 59.2 | 59.7 | 60 |
| MAG-14 and MAG-36, Rev B: at 3.0 ft/s2 these slow moves reach speed before the 1.25 s S-curve has run out, so the model is quicker than the drive manual formula (45.0 s and 59.9 s). They are not counted as Rev B faults. |   |   |   |

**Sheet: Changes**

| Every change from Rev B to Rev C |   |   |   |   |
|---|---|---|---|---|
| Parameters, cues, program and wiring. |   |   |   |   |
| Item | Name | Rev B | Rev C | Reason |
| Drive parameters, SH4\_params\_RevC.csv |   |   |   |   |
| P-003 | Parameter set name | SH4\_REVB | SH4\_REVC | identifies the set |
| P-014 | Stop mode | 1 | 0 | a trip must remove torque at once (category 0), not ramp. Operator STOP still ramps by speed command |
| P-140 | Drive overspeed trip | 2260 | 2225 | Rev B is 116.8 % of P-131. BoD 4.2 allows 115 % |
| P-150 | Default acceleration | 3 | 2.5 | full load at 3.0 ft/s2 comes close to the overload trip |
| P-151 | S-curve time | 1.25 | 0.3 | 0.81 Hz is not a hoist mode. BoD 3.3 minimum is enough |
| P-152 | Default deceleration | 3 | 2.1 | largest rate the chopper absorbs on every lowering cue |
| P-153 | Quick-stop deceleration | 4 | 2.1 | 4.00 would overload the chopper on every full-speed lowering with 1,580 lb gross or more |
| P-215 | Brake release torque threshold | 0 | 90 | brakes must hold until the drive does. 2,340 lb needs 86.2 % |
| P-216 | Torque preset source | 0 | 1 | drive starts with the torque of the load in the cue |
| P-330 | Notch filter enable | 1 | 0 | a notch at 0.81 Hz sits inside the speed loop and only softens it (Appendix D) |
| P-331 | Notch filter centre frequency | 0.81 | 50 | default |
| P-332 | Notch filter depth | 20 | 12 | default |
| P-333 | Notch filter Q | 1 | 2 | default |
| P-211 | Brake close time | 50 | 50 | value unchanged. Remark added: true for B2 only after the wiring change |
| Cue file, SH4\_cues\_RevC.csv. Speed ft/min / acceleration / deceleration ft/s2. Times are recalculated for all 18 cues |   |   |   |   |
| TRV-07 | Act I garden wall in | 200.0 / 3.00 / 3.00 | 185.0 / 3.00 / 2.50 | stop distance and chopper power |
| TRV-19 | Act I garden wall out | 200.0 / 3.00 / 3.00 | 190.0 / 3.00 / 3.00 | slower where the time allows |
| TRV-31 | Act III ceiling in | 200.0 / 3.00 / 3.00 | 174.5 / 4.00 / 2.10 | stop distance and chopper power |
| TRV-44 | Act III ceiling out | 200.0 / 3.00 / 3.00 | 190.0 / 3.00 / 3.00 | slower where the time allows |
| TUR-01 | Act I palace front, preset | 60.0 / 3.00 / 3.00 | 60.0 / 2.50 / 2.50 | end trim 43.00 to 38.00 ft. brings the piece to the new TUR-04 start. Also used for the Act III re-hang |
| TUR-04 | Act I palace front in | 200.0 / 3.00 / 3.00 | 146.5 / 4.00 / 2.35 | start trim 43.00 to 38.00 ft. 43 ft cannot be met within the stop limit |
| TUR-12 | Act I palace front out | 200.0 / 3.00 / 3.00 | 165.0 / 2.50 / 2.50 | end trim 43.00 to 38.00 ft. leaves the piece where TUR-04 and TUR-33 can start again |
| TUR-21 | Act II riddle screen in | 200.0 / 3.00 / 3.00 | 155.0 / 4.00 / 2.20 | stop distance and chopper power |
| TUR-26 | Act II riddle screen out | 200.0 / 3.00 / 3.00 | 180.0 / 3.00 / 3.00 | motor torque at 206 V |
| TUR-33 | Act III palace front in | 200.0 / 3.00 / 3.00 | 132.0 / 2.50 / 2.00 | start trim 43.00 to 38.00 ft. same out trim for the piece |
| TUR-38 | Act III palace front, slow rise | 87.0 / 3.00 / 3.00 | 84.4 / 2.50 / 2.50 | retimed for the 0.30 s S-curve |
| MAG-05 | Act I star drop in | 200.0 / 3.00 / 3.00 | 185.0 / 3.00 / 3.00 | stop distance and chopper power |
| MAG-11 | Act I star drop out | 200.0 / 3.00 / 3.00 | 190.0 / 3.00 / 3.00 | slower where the time allows |
| MAG-14 | Act I star drop, float | 42.7 / 3.00 / 3.00 | 42.3 / 1.00 / 1.00 | retimed for the 0.30 s S-curve |
| MAG-22 | Act II temple in | 200.0 / 3.00 / 3.00 | 183.0 / 3.50 / 2.20 | stop distance and chopper power |
| MAG-30 | Act II temple out | 200.0 / 3.00 / 3.00 | 180.0 / 3.00 / 3.00 | slower where the time allows |
| MAG-36 | Finale temple, slow rise | 28.7 / 3.00 / 3.00 | 28.4 / 1.00 / 1.00 | retimed for the 0.30 s S-curve |
| Program, SH4\_HoistCtl\_RevC.st. Marked (\* C-nn \*) at every line touched |   |   |   |   |
| C-01 | Rev B lines 35, 138 |   |   | slack switch healthy = 1, trips on an open wire |
| C-02 | Rev B lines 130 to 132 |   |   | overload timer restarts when the load falls back |
| C-03 | Rev B lines 69, 144 |   |   | overspeed at 115 % of the running cue |
| C-04 | Rev B lines 157 to 158 |   |   | drive-ready relay lost while running is a trip |
| C-05 | Rev B lines 186 to 189, 253 to 255 |   |   | brakes open only on torque proven, preset sent, 2 s time-out |
| C-06 | Rev B lines 85, 163, 181, 229, 239 |   |   | reset goes to IDLE, new GO finishes the cue |
| C-07 | Rev B lines 197 to 201 |   |   | STOP and dead-man latched |
| C-08 | Rev B lines 70 to 71, 210 to 215 |   |   | end-of-travel stop from actual speed. End trims outside the soft limits are refused |
| C-09 | Rev B lines 246 |   |   | drive enable held 60 ms on a controller trip, so torque goes when the brake contactors open |
| C-10 | Rev B lines 222 to 224 |   |   | brake-set timer always starts from zero |
| C-11 | Rev B lines 99 to 102, 120 to 126 |   |   | log of each move held for saving |
| Wiring and settings |   |   |   |   |
| Sheet 3 | KB2 pole 5-6 and rectifier G2 3-4 | link 3-4 | KB2 5-6 | B2 closes in 50 ms, not 230 ms |
| Sheet 5 | LS3 to X1-7, moved in JB-4 | 13-14 | 11-12 | open wire trips |
| Sheet 6, IO row 29 | LA-4 switch SW2-2 | OFF (1 kHz) | ON (10 Hz) | load trace shows the ropes |

**Sheet: Cue list**

| Stage management cue list of June 29, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Typed in from "SH-4 cue requirements, 2026-27 season". The trims, loads and times every check is made against. |   |   |   |   |   |   |
| Cue | Start ft | End ft | Payload lb | Time s | Type | Rev C trim change proposed |
| TRV-03 | 4 | 43 | 1240 | none | no limit |   |
| TRV-07 | 43 | 6 | 1240 | 14 | longest |   |
| TRV-19 | 6 | 43 | 1240 | 13.5 | longest |   |
| TRV-31 | 43 | 3 | 1620 | 15.2 | longest |   |
| TRV-44 | 3 | 43 | 1620 | 14.5 | longest |   |
| TUR-01 | 4 | 43 | 2000 | none | no limit | end 38.0 ft |
| TUR-04 | 43 | 2 | 2000 | 16 | longest | start 38.0 ft |
| TUR-12 | 2 | 43 | 2000 | 15.2 | longest | end 38.0 ft |
| TUR-21 | 43 | 9 | 1880 | 14.5 | longest |   |
| TUR-26 | 9 | 43 | 1880 | 13 | longest |   |
| TUR-33 | 43 | 2 | 2000 | 18 | longest | start 38.0 ft |
| TUR-38 | 2 | 43 | 2000 | 30 | timed +/- 0.5 s |   |
| MAG-05 | 43 | 8 | 620 | 13 | longest |   |
| MAG-11 | 8 | 43 | 620 | 13 | longest |   |
| MAG-14 | 43 | 12 | 620 | 45 | timed +/- 0.5 s |   |
| MAG-22 | 43 | 12 | 1450 | 11.8 | longest |   |
| MAG-30 | 12 | 43 | 1450 | 12 | longest |   |
| MAG-36 | 12 | 40 | 1450 | 60 | timed +/- 0.5 s |   |

… (2 more sheets in the original file: Inputs, Test data)

## SH4\_cues\_RevC.csv

[Open the file](output/SH4_cues_RevC.csv) · CSV table, 1 KB

| # SH-4 cue file;VD-2614;Rev C;2026-07-16;CL |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cue | Description | Dir | StartTrim\_ft | EndTrim\_ft | Payload\_lb | Vel\_fpm | Acc\_fps2 | Dec\_fps2 | CalcTime\_s |
| TRV-03 | Act I garden wall, preset | UP | 4.00 | 43.00 | 1240 | 60.0 | 3.00 | 3.00 | 39.6 |
| TRV-07 | Act I garden wall in | DOWN | 43.00 | 6.00 | 1240 | 185.0 | 3.00 | 2.50 | 13.4 |
| TRV-19 | Act I garden wall out | UP | 6.00 | 43.00 | 1240 | 190.0 | 3.00 | 3.00 | 13.0 |
| TRV-31 | Act III ceiling in | DOWN | 43.00 | 3.00 | 1620 | 174.5 | 4.00 | 2.10 | 15.1 |
| TRV-44 | Act III ceiling out | UP | 3.00 | 43.00 | 1620 | 190.0 | 3.00 | 3.00 | 14.0 |
| TUR-01 | Act I palace front, preset | UP | 4.00 | 38.00 | 2000 | 60.0 | 2.50 | 2.50 | 34.7 |
| TUR-04 | Act I palace front in | DOWN | 38.00 | 2.00 | 2000 | 146.5 | 4.00 | 2.35 | 15.9 |
| TUR-12 | Act I palace front out | UP | 2.00 | 38.00 | 2000 | 165.0 | 2.50 | 2.50 | 14.5 |
| TUR-21 | Act II riddle screen in | DOWN | 43.00 | 9.00 | 1880 | 155.0 | 4.00 | 2.20 | 14.4 |
| TUR-26 | Act II riddle screen out | UP | 9.00 | 43.00 | 1880 | 180.0 | 3.00 | 3.00 | 12.6 |
| TUR-33 | Act III palace front in | DOWN | 38.00 | 2.00 | 2000 | 132.0 | 2.50 | 2.00 | 17.7 |
| TUR-38 | Act III palace front, slow rise | UP | 2.00 | 43.00 | 2000 | 84.4 | 2.50 | 2.50 | 30.0 |
| MAG-05 | Act I star drop in | DOWN | 43.00 | 8.00 | 620 | 185.0 | 3.00 | 3.00 | 12.7 |
| MAG-11 | Act I star drop out | UP | 8.00 | 43.00 | 620 | 190.0 | 3.00 | 3.00 | 12.4 |
| MAG-14 | Act I star drop, float | DOWN | 43.00 | 12.00 | 620 | 42.3 | 1.00 | 1.00 | 45.0 |
| MAG-22 | Act II temple in | DOWN | 43.00 | 12.00 | 1450 | 183.0 | 3.50 | 2.20 | 11.6 |
| MAG-30 | Act II temple out | UP | 12.00 | 43.00 | 1450 | 180.0 | 3.00 | 3.00 | 11.6 |
| MAG-36 | Finale temple, slow rise | UP | 12.00 | 40.00 | 1450 | 28.4 | 1.00 | 1.00 | 59.9 |

## SH4\_Design\_Analysis.docx

[Open the file](output/SH4_Design_Analysis.docx) · Word document, 112 KB

**To:** Donna Haddad **From:** Carmen Lindqvist **Date:** July 16, 2026  
**Copies:** Glenda Stewart; Varick & Dunne Motion Systems (Hassan Edwards, Kevin Austin)  
**Checked against:** Basis of Design SAC-SH4-001 issue 3 (BoD), cue list of June 29, test runs of May 19, site check, July 9

#### 1 Can we release?

**Do not release Revision B. Release the panel on Friday, July 17, as Revision C, on the four terms below.** Every correction uses parts already in the panel or on the hoist. The August 3 installation date stands and the basis of design stays as issued.

As issued, Revision B would not be safe with the heavy scenery. With one brake failed, the palace front would need 29 or 57 in to stop, depending on which brake, against a limit of 18 in. The motor cannot lift it at the planned speed on our 208 V supply. The drive would trip as it slows on the way down. And after a fault, pressing RESET would set the hoist moving again without a GO.

One cue cannot be met as listed. **TUR-04, palace front in, would take at least 17.8 s from 43'-0" and the list allows 16.0 s.** I recommend starting it from 38'-0". That is still hidden behind the borders, and the cue then takes 15.9 s.

**Terms of release**

1.  The panel shop rewires brake contactor KB2 (section 5) and shows that it works before the panel leaves the shop.

2.  Varick & Dunne accept the Revision C changes in writing by Friday. Before August 3 they compile the program on the PX-3 and set the console panel to save the load log.

3.  Shirley Fox agrees the 38'-0" trim and reissues the cue list. This does not hold up the panel. It does hold up loading the cue file.

4.  Nothing hangs on SH-4 until the work in junction box JB-4 is done, and no scenery until the checks in section 7 have passed at the August 19 load test.

#### 2 What has to change, and why

Lines are those of SH4_HoistCtl_RevB.st. "C-nn" is the mark at each change in the Revision C program. Calculations are in SH4_Analysis.xlsx.

| **What is wrong in Revision B**                                                                                                                                                                                                                                                                                                             | **Where**                                 | **Change in Revision C**                                                                                         |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| **Brake B2 closes late.** Its rectifier is switched on the AC side only: 230 ms, not the 50 ms in the report. Pole 5-6 of KB2 is drawn but not connected. BoD 4.1.                                                                                                                                                                          | Sheet 3, G2 terminals 3-4                 | Wire KB2 5-6 into G2 3-4, as on B1.                                                                              |
| **The stop calculation is too kind.** It leaves out one safety controller task (20 ms), takes 100 % brake torque where the maker says 80 %, and ignores the load speeding up before the brake bites. Corrected at 200 ft/min: 29.1 in on B1, 56.5 in on B2. With B2 rewired it is still 29.1 in, so heavy loads must come down more slowly. | Calcs, sheet "Stopping"; report section 4 | Lowering speed set by load: 146.5 ft/min for the palace front. Longest stop in any cue: 17.9 in on either brake. |
| **The motor is short of voltage.** The supply is 206 to 210 V and the motor is wound for 230 V, so full torque ends at 1,581 rpm, not 1,765. At 200 ft/min the full load needs 111 % steady and 159 % peak. Limits are 100 % and 150 %. BoD 5.1.                                                                                            | Calcs, "Hoisting" B7; report section 3    | TUR-12 at 165 and TUR-26 at 180 ft/min. Highest use 95 % steady, 137 % peak. P-102 and P-104 stay at nameplate.  |
| **Braking power is understated.** The report leaves out slowing the load and the rotating parts. The peak is 14.7 kW and the chopper takes 10.14 kW. The drive trips (F07) on six of the eight lowering cues. BoD 5.2.                                                                                                                      | Calcs, "Regeneration"; P-152, P-153       | Decelerations of 2.00 to 2.50 ft/s2 on the heavy cues, peak 10.10 kW. P-152 and P-153 to 2.10.                   |
| **The 0.81 Hz "rope bounce" does not exist** (section 4). The slow S-curve and the notch filter cure nothing. The filter makes the hoist less steady.                                                                                                                                                                                       | P-151, P-330 to P-333; report section 5   | P-151 to 0.30 s. P-330 off. P-331 to P-333 to default.                                                           |
| **Brakes open before the drive holds the load.** The program waits only for RUN, and the torque proof is set to zero. BoD 4.7.                                                                                                                                                                                                              | Line 187; P-215, P-216                    | Waits for TQPROVEN. P-215 = 90 % (full load needs 86.2 %), P-216 = 1. C-05.                                      |
| **The hoist restarts by itself** after a RESET, and also if the dead-man is let go and held again during a stop. BoD 4.6.                                                                                                                                                                                                                   | Lines 163, 239; 197 to 202                | Both end at rest. A new GO finishes the cue. C-06, C-07.                                                         |
| **A broken slack-rope wire goes unnoticed.** The switch is wired to the contact that closes on slack. The I/O list says the opposite. BoD 4.5.                                                                                                                                                                                              | Sheet 5, X1-7; I/O list %IX0.6; line 138  | Use contact 11-12, input healthy at 1. The I/O list is right. C-01.                                              |
| **Overspeed trips at 230 ft/min for every cue.** That is eight times the speed of MAG-36. BoD 4.2.                                                                                                                                                                                                                                          | Lines 69, 144; P-140                      | 115 % of the cue that is running. P-140 to 2225 rpm. C-03.                                                       |
| **The overload timer never restarts.** Two brief peaks trip it, and it then cannot be reset. BoD 4.3.                                                                                                                                                                                                                                       | Lines 130 to 132                          | Timer restarts when the load falls back. C-02.                                                                   |
| **The end-of-travel zone is fixed at 4 ft.** Out trims at 43'-0" lie inside it, so the hoist creeps into them. TUR-38 takes about 34 s instead of 30, and in simulation all six fast cues out are late. A move that does reach the limit runs 0.23 ft past it. BoD 3.4, 4.8.                                                                | Lines 70, 71, 210 to 215                  | Stop point worked out from the actual speed. C-08.                                                               |
| **A trip ramps the drive down** where category 0 requires power off and brakes on. A drive that drops out without reporting a fault is not noticed.                                                                                                                                                                                         | P-014; lines 157, 158, 246                | P-014 to 0. Torque goes as the brake contactors open, 60 ms. Drive-ready relay trips. C-04, C-09.                |
| **Load logs are lost after 60 s.** Nothing saves them. BoD 6.2.                                                                                                                                                                                                                                                                             | Lines 99 to 102, 120 to 126               | The last 60 s of each move is held in memory for the console panel to save. C-11.                                |

One more program fix: the brake-set timer now always starts from zero (C-10). All 13 parameter changes are listed in table A, and the settings of every cue in table B, at the end.

#### 3 Cues affected

All 18 cues pass every limit in Revision C, once the trim below is agreed. Trims, times and GO points not shown here stay as listed. All speeds except the two presets have been reset, and the three timed cues have been retimed to 30.0, 45.0 and 59.9 s.

| **Cue**                             | **Cue list**            | **Revision C**              | **Why**                                                                   |
|-------------------------------------|-------------------------|-----------------------------|---------------------------------------------------------------------------|
| **TUR-04** palace front in          | 43'-0" to 2'-0", 16.0 s | **38'-0"** to 2'-0", 15.9 s | 17.8 s is the best possible from 43'-0" within the stop limit: 1.8 s late |
| **TUR-01** preset                   | ends 43'-0"             | ends **38'-0"**             | leaves the piece where TUR-04 starts. Used again for the Act III re-hang  |
| **TUR-12** palace front out         | ends 43'-0", 15.2 s     | ends **38'-0"**, 14.5 s     | so TUR-04 and TUR-33 can be repeated straight away in rehearsal           |
| **TUR-33** palace front in, Act III | starts 43'-0", 18.0 s   | starts **38'-0"**, 17.7 s   | the re-hung piece goes to the same trim                                   |
| TRV-31, TUR-21, MAG-22              | 15.2, 14.5, 11.8 s      | 15.1, 14.4, 11.6 s          | met, with 0.09, 0.13 and 0.21 s in hand. Time these at commissioning      |

Borders 3 and 4 hide everything above 37'-6", so at 38'-0" the piece has 6 in to spare. It clears the 30'-0" height of the other scenery by 8 ft. TUR-04 would meet its time from any start up to 38'-6", but with nothing in hand.

**For Shirley to decide or know**

- If she cannot accept 38'-0", TUR-04 runs in 17.9 s and the chorus entry has to move 2 s. I do not recommend any faster setting.

- The 15.9 s runs from first movement, as the BoD defines it. The brakes need about 0.3 s after GO, so 16 s after the gong the piece is within an inch of its trim and almost at rest.

- TUR-38 still ends at 43'-0", because it is in view and timed. To repeat TUR-33 after it, the crew must lower the piece and run TUR-01.

- The list has no cue to bring up the ceiling, riddle screen, star drop or temple from 4'-0", and none to lower any piece for a strike. The program moves only by cue. Please add them at 60 ft/min and 2.50 ft/s2, which passes every limit at any load.

#### 4 What the test runs show

The 0.81 Hz signal in run T1 is a false reading made by the logger. At 160 ft/min the motor shaft turns 25.8 times a second. The logger took 25 readings a second, so one wobble per turn shows up at 0.8 Hz. The other runs prove it: at 140, 110 and 60 ft/min the signal sits at 2.42, 7.26 and 9.68 Hz, exactly where shaft speed puts it. A rope bounce would not move. From the 3/8 in drop Malia Brown measured, the real bounce is 4.7 Hz at full load and 5.3 Hz at the test load. The log shows about 5.2 Hz after each stop.

(picture)

Figure 1. Strongest signal in each test run (red) against hoist speed.

Two things follow. The load trace must be filtered, or it will show motor vibration instead of what the ropes carry (BoD 6.3): set amplifier LA-4 to 10 Hz (sheet 6). That cuts the vibration to about a tenth, keeps the bounce, and still trips an overload in 480 ms (limit 500). And the ±27 lb wobble itself is real. It is the same size at every speed, which points to the motor coupling fitted in March with a straightedge. It should be aligned with the laser kit before the load test.

##### Answers to the open queries in the report, section 9

**Q1, encoder. No, keep the 2048 ppr encoder.** The card limit of 100 kHz applies to channel A or B, which runs at 66 kHz at 200 ft/min. The 264 kHz is the count after x4 and does not matter.

**Q2, resistor. No, keep the 2.0 kW resistor.** TUR-04 every 90 s averages 1.2 kW, and the resistor may take 12 kW for 20 s. The real limit is the 10.14 kW peak of the chopper. A resistor of higher wattage would not change that. Slower deceleration does.

**Q3, S-curve. Withdrawn. Stage management has nothing to accept.** P-151 goes to 0.30 s, the BoD 3.3 minimum. The bounce left over is under 0.01 in.

#### 5 Wiring instructions

**Panel shop: KB2 to rectifier G2 (sheet 3). Before the panel ships.**

1.  Open and lock Q1 and the bench supply. Prove the brake circuit dead at Q4.

2.  At rectifier G2, remove the link between terminals 3 and 4.

3.  Run 14 AWG from KB2 terminal 5 to G2 terminal 3, and from KB2 terminal 6 to G2 terminal 4. Ferrule and mark both ends. Change nothing on KB2 1-2 and 3-4, or on G2 1-2 and 5-6. The pole is rated 5 A at 110 V dc and the coil is 96 V.

4.  Dead test with a meter across G2 3-4: open with KB2 released, closed with KB2 pressed in by hand. Repeat on G1. Both must behave the same.

5.  Live test with a brake coil or equal load on G2 5-6: drop KB1 and KB2 from SC1 and record both coil currents. B2 must fall as fast as B1. Send us the trace, and mark up sheet 3.

**House electricians: junction box JB-4 (sheets 5 and 6). During installation, supply locked off.**

1.  Slack-rope switch LS3: move the core that goes on to X1-7 from the 13/14 terminal to the 11/12 terminal. Leave the common on +24 V. With Revision C loaded, X1-7 must read 24 V with the ropes tight, and 0 V with the lever moved or the wire pulled.

2.  Amplifier LA-4: set SW2-1 OFF, SW2-2 ON (10 Hz). Check zero and the 1,500 lb reading again with the test weights.

The LS3 move and the Revision C program go together. With only one of them in place the hoist trips on slack rope and will not run. The safety controller project SH4_SAFE needs no change.

#### 6 Who has to agree to what

| **Who**                        | **Agrees to**                                                                                                                                                                                                                                  | **By**                                                           |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| Donna Haddad, Glenda Stewart   | Release of the panel as Revision C on the four terms                                                                                                                                                                                           | Fri July 17                                                      |
| Hassan Edwards, Varick & Dunne | KB2 rewiring and test. The three Revision C files as designer of record. Drive word 6 (torque preset) and console saving of the log on nLogSeq. Reissue of report sections 3 to 9, the calculations, sheets 3, 5 and 6, and I/O list row %IW64 | Rewiring and files Fri July 17. Software and papers before Aug 3 |
| Shirley Fox                    | 38'-0" trim in TUR-01, 04, 12 and 33. Added preset and strike cues. Reissued list                                                                                                                                                              | Before the cue file is loaded, at latest Aug 18                  |
| Dennis Gilbert, Malia Brown    | LS3 and LA-4 changes, laser alignment of the coupling                                                                                                                                                                                          | Aug 3 to 18                                                      |

#### 7 Checks before scenery hangs, and what I could not confirm

- **Program.** I ran the Revision C text against a computer model of the hoist: all 18 cues, emergency stops and faults. It has not been compiled on the PX-3 or run on the real drive.

- **Torque proof.** The appendix does not say how P-215 and P-216 work together. Try the lightest load (star drop, 960 lb) and the heaviest with the brakes watched. If TQPROVEN does not come at the light load, set P-216 to 0.

- **Stopping.** At the load test, stop 2,340 lb from 146.5 ft/min and 1,960 lb from 174.5 ft/min on each brake alone, with the other held released, and work up from half speed. Limit 18.0 in. The margin is about 0.1 in with every worst case added up, so a normal stop should be shorter. With both brakes working it is about 6 in.

- **Motor current.** 36 A or less in steady hoisting in TUR-38, TUR-12 and TUR-26. My figures use 206 V at the panel and leave out the small drop in the line reactor and cable.

- **For Varick & Dunne to confirm.** The drive-ready relay stays closed while the drive runs. The drive still gives 54 A at 8 kHz switching (P-721).

##### Table A Drive parameters changed, SH4_params_RevC.csv

| **Param** | **Name**                | **Rev B** | **Rev C**  | **Param** | **Name**                       | **Rev B** | **Rev C** |
|-----------|-------------------------|-----------|------------|-----------|--------------------------------|-----------|-----------|
| P-003     | Parameter set name      | SH4_REVB  | SH4_REVC   | P-215     | Brake release torque threshold | 0         | 90 %      |
| P-014     | Stop mode               | 1         | 0          | P-216     | Torque preset source           | 0         | 1         |
| P-140     | Drive overspeed trip    | 2260      | 2225 rpm   | P-330     | Notch filter enable            | 1         | 0         |
| P-150     | Default acceleration    | 3.00      | 2.50 ft/s2 | P-331     | Notch filter centre frequency  | 0.81      | 50.0 Hz   |
| P-151     | S-curve time            | 1.25      | 0.30 s     | P-332     | Notch filter depth             | 20        | 12 dB     |
| P-152     | Default deceleration    | 3.00      | 2.10 ft/s2 | P-333     | Notch filter Q                 | 1.0       | 2.0       |
| P-153     | Quick-stop deceleration | 4.00      | 2.10 ft/s2 |           |                                |           |           |

##### Table B Every cue in Revision C, SH4_cues_RevC.csv

| **Cue** | **Dir** | **Trims ft** | **Gross lb** | **Speed ft/min** | **Accel / decel ft/s2** | **Time s** | **List s** | **Stop on one brake in** | **Peak braking kW** | **Steady motor torque** |
|---------|---------|--------------|--------------|------------------|-------------------------|------------|------------|--------------------------|---------------------|-------------------------|
| TRV-03  | up      | 4 to 43      | 1580         | 60.0             | 3.00 / 3.00             | 39.6       | none       | \-                       | \-                  | 61 %                    |
| TRV-07  | down    | 43 to 6      | 1580         | 185.0            | 3.00 / 2.50             | 13.4       | 14.0       | 15.9                     | 9.6                 | \-                      |
| TRV-19  | up      | 6 to 43      | 1580         | 190.0            | 3.00 / 3.00             | 13.0       | 13.5       | \-                       | \-                  | 71 %                    |
| TRV-31  | down    | 43 to 3      | 1960         | 174.5            | 4.00 / 2.10             | 15.1       | 15.2       | 17.9                     | 10.1                | \-                      |
| TRV-44  | up      | 3 to 43      | 1960         | 190.0            | 3.00 / 3.00             | 14.0       | 14.5       | \-                       | \-                  | 88 %                    |
| TUR-01  | up      | 4 to **38**  | 2340         | 60.0             | 2.50 / 2.50             | 34.7       | none       | \-                       | \-                  | 91 %                    |
| TUR-04  | down    | **38** to 2  | 2340         | 146.5            | 4.00 / 2.35             | 15.9       | 16.0       | 17.9                     | 10.0                | \-                      |
| TUR-12  | up      | 2 to **38**  | 2340         | 165.0            | 2.50 / 2.50             | 14.5       | 15.2       | \-                       | \-                  | 92 %                    |
| TUR-21  | down    | 43 to 9      | 2220         | 155.0            | 4.00 / 2.20             | 14.4       | 14.5       | 17.8                     | 10.0                | \-                      |
| TUR-26  | up      | 9 to 43      | 2220         | 180.0            | 3.00 / 3.00             | 12.6       | 13.0       | \-                       | \-                  | 95 %                    |
| TUR-33  | down    | **38** to 2  | 2340         | 132.0            | 2.50 / 2.00             | 17.7       | 18.0       | 15.3                     | 8.7                 | \-                      |
| TUR-38  | up      | 2 to 43      | 2340         | 84.4             | 2.50 / 2.50             | 30.0       | 30.0 ±0.5  | \-                       | \-                  | 91 %                    |
| MAG-05  | down    | 43 to 8      | 960          | 185.0            | 3.00 / 3.00             | 12.7       | 13.0       | 12.1                     | 7.6                 | \-                      |
| MAG-11  | up      | 8 to 43      | 960          | 190.0            | 3.00 / 3.00             | 12.4       | 13.0       | \-                       | \-                  | 43 %                    |
| MAG-14  | down    | 43 to 12     | 960          | 42.3             | 1.00 / 1.00             | 45.0       | 45.0 ±0.5  | 1.7                      | 1.2                 | \-                      |
| MAG-22  | down    | 43 to 12     | 1790         | 183.0            | 3.50 / 2.20             | 11.6       | 11.8       | 17.5                     | 10.0                | \-                      |
| MAG-30  | up      | 12 to 43     | 1790         | 180.0            | 3.00 / 3.00             | 11.6       | 12.0       | \-                       | \-                  | 76 %                    |
| MAG-36  | up      | 12 to 40     | 1790         | 28.4             | 1.00 / 1.00             | 59.9       | 60.0 ±0.5  | \-                       | \-                  | 69 %                    |

Limits: stop 18.0 in, braking 10.14 kW, steady motor torque 100 %. The other limits are in SH4_Analysis.xlsx, sheet "Cues Rev C".

## SH4\_HoistCtl\_RevC.st

[Open the file](output/SH4_HoistCtl_RevC.st) · PLC code, 17 KB

```
(* =====================================================================
   PROGRAM      : PRG_HoistCtl
   PROJECT      : VD-2614  Scenery Hoist SH-4 controls retrofit
   CLIENT       : Knickerbocker Opera Association, Stage Automation & Controls
   AUTHOR       : K. Austin, Varick & Dunne Motion Systems PLLC
   REVISION     : C   2026-07-16   Rev B corrected after owner's analysis.
                                   Every change is marked (* C-nn ... *)
                  B   2026-07-02   ISSUED FOR RELEASE TO PANEL SHOP
                  A   2026-06-05   issued for owner comment
   TASK         : MainTask, cyclic 20 ms
   LANGUAGE     : IEC 61131-3 Structured Text
   NOTES        : Position 0.00 ft = stage deck, positive up, bottom of piece.
                  E-stop, final limits and STO act through the safety
                  controller SC1. They are monitored here, not performed here.
   REV C CHANGES (BoD = SAC-SH4-001 issue 3)
     C-01  slack rope input now healthy = 1, LS3 contact 11-12   BoD 4.4, 4.5
     C-02  overload timer restarts when the load falls back      BoD 4.3
     C-03  overspeed at 115 % of the cue that is running         BoD 4.2
     C-04  drive-ready relay lost while running is a trip        BoD 4.5
     C-05  brakes open only after torque is proven, torque
           preset sent to the drive, 2 s time-out                BoD 4.7
     C-06  reset goes to IDLE. Motion needs a new GO             BoD 4.6
     C-07  STOP / dead-man is latched. Motion needs a new GO     BoD 4.6
     C-08  end-of-travel stop from actual speed, not fixed zone  BoD 4.8
     C-09  drive enable drops 60 ms after a trip, with KB1/KB2   BoD 4.1
     C-10  brake-set timer cannot carry over from a trip         BoD 4.7
     C-11  log of each move is held for saving                   BoD 6.2
   LOAD TOGETHER WITH : SH4_params_RevC.csv, SH4_cues_RevC.csv, LS3 moved to
                  contact 11-12 in JB-4. With LS3 still on 13-14 this program
                  trips on slack rope at once and the hoist will not run.
   ===================================================================== *)

TYPE ST_Cue : STRUCT
    sName    : STRING(8);
    rStart   : REAL;      (* ft        *)
    rEnd     : REAL;      (* ft        *)
    rPayload : REAL;      (* lb        *)
    rVel     : REAL;      (* ft/min    *)
    rAcc     : REAL;      (* ft/s2     *)
    rDec     : REAL;      (* ft/s2     *)
END_STRUCT
END_TYPE

PROGRAM PRG_HoistCtl
VAR_INPUT
    (* digital inputs, card DI-1, see IO list VD-2614-IO *)
    xEstopOK    AT %IX0.0 : BOOL;   (* SC1 monitor, 1 = chain healthy      *)
    xFinalUpOK  AT %IX0.1 : BOOL;   (* LS1 NC, 1 = not at final limit      *)
    xFinalDnOK  AT %IX0.2 : BOOL;   (* LS2 NC, 1 = not at final limit      *)
    xBrk1Open   AT %IX0.3 : BOOL;   (* B1 microswitch, 1 = released        *)
    xBrk2Open   AT %IX0.4 : BOOL;   (* B2 microswitch, 1 = released        *)
    xDrvReady   AT %IX0.5 : BOOL;   (* drive ready relay                   *)
    xSlackSw    AT %IX0.6 : BOOL;   (* C-01 LS3 NC 11-12, 1 = rope tight   *)
    xGoPB       AT %IX0.7 : BOOL;   (* console GO                          *)
    xStopPB     AT %IX1.0 : BOOL;   (* console STOP, NC, 1 = not pressed   *)
    xResetPB    AT %IX1.1 : BOOL;   (* console fault reset                 *)
    xEnableDM   AT %IX1.2 : BOOL;   (* operator dead-man, 1 = held         *)
    xPhaseOK    AT %IX1.3 : BOOL;   (* phase monitor                       *)
    xResTempOK  AT %IX1.4 : BOOL;   (* braking resistor thermostat, NC     *)
    (* analog and fieldbus *)
    iLoadRaw    AT %IW64  : INT;    (* AI-1 ch0, 4-20 mA = 0..27648        *)
    diDrumPos   AT %ID72  : DINT;   (* drum absolute encoder, counts       *)
    wDrvStatus  AT %IW80  : WORD;   (* drive status word                   *)
    iDrvSpeed   AT %IW82  : INT;    (* drive actual speed, rpm             *)
    stCueIn     : ST_Cue;           (* loaded from the cue file by HMI     *)
END_VAR

VAR_IN_OUT
    bCueLoaded  : BOOL;             (* set by HMI, cleared at end of cue   *)
END_VAR

VAR_OUTPUT
    xBrk1       AT %QX0.0 : BOOL;   (* to SC1 gate, KB1, 1 = release       *)
    xBrk2       AT %QX0.1 : BOOL;   (* to SC1 gate, KB2, 1 = release       *)
    xDrvRun     AT %QX0.2 : BOOL;
    xFaultLamp  AT %QX0.3 : BOOL;
    xMovingLamp AT %QX0.4 : BOOL;
    xAtTrim     AT %QX0.5 : BOOL;
    rDrvVel     : REAL;             (* fieldbus: speed limit, ft/min       *)
    rDrvTarget  : REAL;             (* fieldbus: target position, ft       *)
    rDrvAcc     : REAL;             (* fieldbus: accel, ft/s2              *)
    rDrvDec     : REAL;             (* fieldbus: decel, ft/s2              *)
    iDrvTqPre   : INT;              (* C-05 fieldbus word 6: torque preset,
                                       percent of rated torque (P-216 = 1) *)
    nLogSeq     : INT := 0;         (* C-11 +1 each time a log is held, HMI
                                       saves the held buffer on change     *)
    nLogHeld    : INT := 0;         (* C-11 buffer held, 0 or 1            *)
    nLogNext    : INT := 0;         (* C-11 index after the newest sample  *)
    nLogCount   : INT := 0;         (* C-11 valid samples, up to 3000      *)
END_VAR

VAR CONSTANT
    cVMAX        : REAL := 200.0;       (* ft/min                          *)
    cOVSPD_K     : REAL := 1.15;        (* C-03 times the programmed speed *)
    cTSCURVE     : REAL := 0.30;        (* C-08 s, must equal P-151        *)
    cTLAT        : REAL := 0.06;        (* C-08 s, scan + fieldbus + drive *)
    cEOT_MARG    : REAL := 0.05;        (* C-08 ft                         *)
    cDEC_DEF     : REAL := 2.10;        (* C-08 ft/s2, must equal P-152    *)
    cTSCAN       : REAL := 0.02;        (* C-08 s, MainTask                *)
    cBATTEN_LB   : REAL := 340.0;       (* C-05 lb, batten and rigging     *)
    cTQ_PCT_LB   : REAL := 0.03685;     (* C-05 % rated torque per lb gross*)
    cSOFT_HI     : REAL := 44.0;        (* ft                              *)
    cSOFT_LO     : REAL := 1.0;         (* ft                              *)
    cOVLD_LB     : REAL := 2574.0;      (* 110 % of 2340 lb gross          *)
    cSLACK_LB    : REAL := 200.0;       (* lb, batten alone is 340         *)
    cLOAD_SPAN   : REAL := 4000.0;      (* lb at 20 mA                     *)
    cFT_PER_CNT  : REAL := 0.000383495; (* 3.14159 ft / 8192 counts        *)
    cFPM_PER_RPM : REAL := 0.103342;    (* 3.14159 / 30.40                 *)
    cTRIM_TOL    : REAL := 0.02;        (* ft                              *)
END_VAR

VAR
    eState      : INT := 0;   (* 0 IDLE 10 READY 20 START 30 OPENBRK
                                 40 MOVE 50 SETBRK 60 ATTRIM 90 FAULT      *)
    bContinue   : BOOL;             (* C-06 cue stopped part way           *)
    bStopReq    : BOOL;             (* C-07 operator stop, latched         *)
    bEotStop    : BOOL;             (* C-08 end-of-travel stop, latched    *)
    bRunHold    : BOOL;             (* C-09                                *)
    stCue       : ST_Cue;
    rPos, rSpeed, rLoadLb : REAL;
    rDistToLim  : REAL;
    rVelCmd     : REAL;
    rVelProg    : REAL;             (* C-03 programmed speed, ft/min       *)
    rDecUse     : REAL;             (* C-08                                *)
    rSpdAbs, rSpdOld, rAccMeas, rVEff, rStopDist : REAL;   (* C-08         *)
    bUp         : BOOL;
    bPermit     : BOOL;
    bTrip       : BOOL;
    bFltOvld, bFltSlack, bFltOvspd, bFltBrake, bFltHW : BOOL;
    bFltTorque  : BOOL;             (* C-05                                *)
    bDrvRunning, bDrvTorqueProven, bDrvFault, bDrvZero : BOOL;
    trigGo, trigReset : R_TRIG;
    tmrOvld, tmrSlack, tmrOvspd, tmrBrkOpen, tmrBrkSet : TON;
    tmrProve, tmrRunOff, tmrLogEnd : TON;                  (* C-05 C-09 C-11 *)
    dwHomeOffset : DINT := 0;
    (* logger *)
    (* C-11 two buffers: one runs, one holds the last move. 60 s at 50 S/s   *)
    aLogLoad    : ARRAY[0..1, 0..2999] OF REAL;
    aLogPos     : ARRAY[0..1, 0..2999] OF REAL;
    aLogSpd     : ARRAY[0..1, 0..2999] OF REAL;
    nLog        : INT := 0;
    nBuf        : INT := 0;         (* C-11                                *)
    nLogFill    : INT := 0;         (* C-11                                *)
    bLogArm     : BOOL;             (* C-11                                *)
END_VAR

(* ---------------------------------------------------------------- 1. INPUT *)
rPos    := DINT_TO_REAL(diDrumPos - dwHomeOffset) * cFT_PER_CNT;
rSpeed  := INT_TO_REAL(iDrvSpeed) * cFPM_PER_RPM;
rLoadLb := INT_TO_REAL(iLoadRaw) / 27648.0 * cLOAD_SPAN;

(* C-08 measured acceleration, zero when slowing                             *)
rSpdAbs  := ABS(rSpeed);
rAccMeas := MAX(0.0, (rSpdAbs - rSpdOld) / 60.0 / cTSCAN);
rSpdOld  := rSpdAbs;

bDrvRunning      := wDrvStatus.2;
bDrvFault        := wDrvStatus.3;
bDrvZero         := wDrvStatus.8;
bDrvTorqueProven := wDrvStatus.9;

trigGo(CLK := xGoPB);
trigReset(CLK := xResetPB);

(* --------------------------------------------------------------- 2. LOGGER *)
(* one sample per scan, scaled value, oldest overwritten. LA-4 is set to 10 Hz *)
aLogLoad[nBuf, nLog] := rLoadLb;                           (* C-11           *)
aLogPos[nBuf, nLog]  := rPos;                              (* C-11           *)
aLogSpd[nBuf, nLog]  := rSpeed;                            (* C-11           *)
nLog := nLog + 1;
IF nLog > 2999 THEN
    nLog := 0;
END_IF
nLogFill := MIN(nLogFill + 1, 3000);                       (* C-11           *)

(* C-11 at the end of a move, or 2 s after a trip, hold this buffer for the
   HMI to save and carry on in the other one                                 *)
IF (eState >= 20) AND (eState <= 50) THEN
    bLogArm := TRUE;
END_IF
tmrLogEnd(IN := bLogArm AND (eState = 90), PT := T#2S);
IF bLogArm AND ((eState = 0) OR (eState = 10) OR (eState = 60) OR tmrLogEnd.Q) THEN
    nLogHeld  := nBuf;
    nLogNext  := nLog;
    nLogCount := nLogFill;
    nLogSeq   := (nLogSeq + 1) MOD 10000;
    nBuf      := 1 - nBuf;
    nLog      := 0;
    nLogFill  := 0;
    bLogArm   := FALSE;
END_IF

(* ---------------------------------------------------------- 3. PROTECTION  *)
(* 3.1 overload: above 110 % for 400 ms                                      *)
(* C-02 called every scan, so the timer restarts each time the load falls back *)
tmrOvld(IN := rLoadLb > cOVLD_LB, PT := T#400MS);
IF tmrOvld.Q THEN
    bFltOvld := TRUE;
END_IF

(* 3.2 slack rope: switch, or load below 200 lb, for 100 ms                  *)
(* C-01 contact 11-12 opens on slack. Broken wire or lost 24 V also trips    *)
tmrSlack(IN := NOT xSlackSw OR (rLoadLb < cSLACK_LB), PT := T#100MS);
IF tmrSlack.Q THEN
    bFltSlack := TRUE;
END_IF

(* 3.3 overspeed                                                             *)
(* C-03 115 % of the programmed speed of the move that is running            *)
IF (eState >= 20) AND (eState <= 50) THEN
    rVelProg := MIN(stCue.rVel, cVMAX);
ELSE
    rVelProg := cVMAX;
END_IF
tmrOvspd(IN := ABS(rSpeed) > cOVSPD_K * rVelProg, PT := T#40MS);
IF tmrOvspd.Q THEN
    bFltOvspd := TRUE;
END_IF

(* 3.4 brake feedback: both must report open within 300 ms of command        *)
tmrBrkOpen(IN := (xBrk1 AND NOT xBrk1Open) OR (xBrk2 AND NOT xBrk2Open),
           PT := T#300MS);
IF tmrBrkOpen.Q THEN
    bFltBrake := TRUE;
END_IF

(* C-05 3.4a drive must prove torque within 2 s                              *)
tmrProve(IN := (eState = 20), PT := T#2S);
IF tmrProve.Q THEN
    bFltTorque := TRUE;
END_IF

(* 3.5 hard-wired devices                                                    *)
bFltHW := NOT xEstopOK OR NOT xFinalUpOK OR NOT xFinalDnOK
          OR NOT xPhaseOK OR NOT xResTempOK OR bDrvFault
          OR (NOT xDrvReady AND (eState >= 20) AND (eState <= 50));  (* C-04 *)

bTrip := bFltOvld OR bFltSlack OR bFltOvspd OR bFltBrake OR bFltHW
         OR bFltTorque;                                    (* C-05           *)

IF bTrip AND eState <> 90 THEN
    IF (eState >= 20) AND (eState <= 50) THEN              (* C-06 C-09      *)
        bContinue := TRUE;
        bRunHold  := TRUE;
    END_IF
    eState  := 90;
END_IF

(* C-09 on a trip the brakes are dropped at once. SC1 needs up to 48 ms to open
   KB1 and KB2, so the drive keeps torque for 60 ms and the load does not fall
   free while the contactors wait. E-stop and final limits act through SC1.   *)
tmrRunOff(IN := (eState = 90), PT := T#60MS);
IF tmrRunOff.Q THEN
    bRunHold := FALSE;
END_IF

(* C-10 called every scan, always starts from zero when SETBRK is entered    *)
tmrBrkSet(IN := (eState = 50), PT := T#150MS);

bPermit := xDrvReady AND xEnableDM AND xStopPB AND bCueLoaded AND NOT bTrip;

(* --------------------------------------------------------- 4. SEQUENCE     *)
CASE eState OF

    0:  (* IDLE *)
        IF bPermit THEN
            IF (stCueIn.sName <> stCue.sName) OR (stCueIn.rStart <> stCue.rStart)
               OR (stCueIn.rEnd <> stCue.rEnd) THEN
                bContinue := FALSE;                        (* C-06 other cue *)
            END_IF
            stCue := stCueIn;
            eState := 10;
        END_IF

    10: (* READY, wait for GO at the start trim *)
        (* C-06 a cue stopped part way may be finished, with a new GO        *)
        IF NOT bPermit THEN
            eState := 0;
        ELSIF trigGo.Q AND ((ABS(rPos - stCue.rStart) < 0.10)
              OR (bContinue AND (rPos > MIN(stCue.rStart, stCue.rEnd))
                            AND (rPos < MAX(stCue.rStart, stCue.rEnd))))
              (* C-08 an end trim outside the soft limits is refused         *)
              AND (stCue.rEnd <= cSOFT_HI) AND (stCue.rEnd >= cSOFT_LO) THEN
            bUp := stCue.rEnd > rPos;
            bStopReq := FALSE;                             (* C-07           *)
            bEotStop := FALSE;                             (* C-08           *)
            eState := 20;
        END_IF

    20: (* START, enable drive at zero speed *)
        (* C-05 brakes stay set until the drive reports torque proven        *)
        IF NOT bPermit THEN
            eState := 0;
        ELSIF bDrvRunning AND bDrvTorqueProven THEN
            eState := 30;
        END_IF

    30: (* OPENBRK, release both brakes *)
        IF xBrk1Open AND xBrk2Open THEN
            eState := 40;
        END_IF

    40: (* MOVE *)
        IF NOT xEnableDM OR NOT xStopPB THEN
            bStopReq := TRUE;                              (* C-07           *)
        END_IF
        IF bStopReq OR bEotStop THEN                       (* C-07 C-08      *)
            rVelCmd := 0.0;                     (* ramp down on rDec       *)
            IF bDrvZero THEN
                bContinue := NOT bEotStop;                 (* C-06           *)
                eState := 50;
            END_IF
        ELSE
            rVelCmd := MIN(stCue.rVel, cVMAX);
            (* end of travel slowdown *)
            IF bUp THEN
                rDistToLim := cSOFT_HI - rPos;
            ELSE
                rDistToLim := rPos - cSOFT_LO;
            END_IF
            (* C-08 distance needed to stop from the actual speed, by the
               drive manual: v*(v/d + ts)/2, plus the delay and, if still
               accelerating, what is gained while the rate reverses          *)
            rDecUse := stCue.rDec;
            IF rDecUse <= 0.0 THEN
                rDecUse := cDEC_DEF;
            END_IF
            rVEff     := rSpdAbs / 60.0 + rAccMeas * (cTSCURVE / 2.0 + cTLAT);
            rStopDist := rVEff * (rVEff / rDecUse + cTSCURVE) / 2.0
                         + rVEff * (cTLAT + cTSCURVE * rAccMeas / rDecUse)
                         + cEOT_MARG;
            IF rDistToLim <= rStopDist THEN
                bEotStop := TRUE;
                rVelCmd  := 0.0;
            END_IF
            IF bDrvZero AND ABS(rPos - stCue.rEnd) < cTRIM_TOL THEN
                bContinue := FALSE;                        (* C-06           *)
                eState := 50;
            END_IF
        END_IF

    50: (* SETBRK, hold zero speed while the brakes set *)
        (* C-10 timer is called above, before the CASE                      *)
        IF tmrBrkSet.Q THEN
            eState := 60;
        END_IF

    60: (* ATTRIM *)
        IF NOT bContinue THEN              (* C-06 keep a part-run cue      *)
            bCueLoaded := FALSE;
        END_IF
        eState := 0;

    90: (* FAULT *)
        IF trigReset.Q THEN
            bFltOvld  := FALSE;
            bFltSlack := FALSE;
            bFltOvspd := FALSE;
            bFltBrake := FALSE;
            bFltTorque := FALSE;                           (* C-05           *)
            IF NOT bFltHW THEN
                eState := 0;                (* C-06 never back into motion   *)
            END_IF
        END_IF

END_CASE

(* ------------------------------------------------------------ 5. OUTPUTS   *)
xDrvRun     := ((eState >= 20) AND (eState <= 50))
               OR ((eState = 90) AND bRunHold);            (* C-09           *)
xBrk1       := (eState = 30) OR (eState = 40);
xBrk2       := (eState = 30) OR (eState = 40);
xFaultLamp  := (eState = 90);
xMovingLamp := (eState = 40);
xAtTrim     := ABS(rPos - stCue.rEnd) < cTRIM_TOL;

rDrvTarget  := stCue.rEnd;
rDrvAcc     := stCue.rAcc;
rDrvDec     := stCue.rDec;
(* C-05 torque that holds the hung load: gross lb * 0.03685 = % of rated     *)
iDrvTqPre   := REAL_TO_INT((stCue.rPayload + cBATTEN_LB) * cTQ_PCT_LB);
IF eState = 40 THEN
    rDrvVel := rVelCmd;
ELSE
    rDrvVel := 0.0;
END_IF

END_PROGRAM
```

## SH4\_params\_RevC.csv

[Open the file](output/SH4_params_RevC.csv) · CSV table, 5 KB

| Param | Name | Value | Unit | Default | Remark |
|---|---|---|---|---|---|
| P-001 | Drive model code | K4-2-046-HD | - | - | read only |
| P-002 | Firmware | 3.18 | - | - | read only |
| P-003 | Parameter set name | SH4\_REVC | - | - | Rev C |
| P-004 | Access level | 3 | - | 1 |   |
| P-010 | Control mode | 4 | - | 0 | 0 V/Hz, 2 sensorless, 4 closed-loop vector |
| P-011 | Application macro | 7 | - | 0 | 7 hoist |
| P-012 | Start source | 2 | - | 0 | 2 fieldbus plus DI1 enable |
| P-013 | Speed reference source | 2 | - | 0 | 2 fieldbus |
| P-014 | Stop mode | 0 | - | 1 | 0 coast, 1 ramp. Rev B was 1. Category 0 trips. Operator STOP still ramps by speed command |
| P-015 | Positioner enable | 1 | - | 0 |   |
| P-020 | Mains supply voltage | 208 | V | 240 |   |
| P-021 | Mains phase-loss action | 1 | - | 1 | 1 trip |
| P-022 | Undervoltage trip | 250 | Vdc | 250 |   |
| P-101 | Motor rated power | 15.0 | hp | 15.0 | nameplate |
| P-102 | Motor rated voltage | 230 | V | 230 | nameplate, low-voltage connection |
| P-103 | Motor rated current | 36.0 | A | - | nameplate |
| P-104 | Motor rated frequency | 60.0 | Hz | 60.0 | nameplate |
| P-105 | Motor rated speed | 1765 | rpm | - | nameplate |
| P-106 | Motor power factor | 0.84 | - | - | nameplate |
| P-107 | Motor thermistor input | 1 | - | 0 | 1 PTC |
| P-108 | Motor thermal model | 1 | - | 1 |   |
| P-109 | Auto-tune result | 0 | - | 0 | run at commissioning |
| P-112 | Stator resistance | - | ohm | - | from auto-tune |
| P-113 | Magnetizing current | - | A | - | from auto-tune |
| P-120 | Torque limit, motoring | 150 | % | 150 |   |
| P-121 | Torque limit, generating | 150 | % | 150 |   |
| P-122 | Current limit | 54.0 | A | 69.0 | 150 % of P-103 |
| P-130 | Minimum speed | 0 | rpm | 0 |   |
| P-131 | Maximum speed | 1936 | rpm | 1800 | 200 ft/min |
| P-132 | Maximum output frequency | 70.0 | Hz | 60.0 |   |
| P-133 | Zero-speed threshold | 6 | rpm | 15 |   |
| P-134 | Zero-speed delay | 60 | ms | 0 |   |
| P-140 | Drive overspeed trip | 2225 | rpm | 2160 | 115 % of P-131. Rev B was 2260 (116.8 %) |
| P-141 | Speed deviation trip | 60 | rpm | 90 |   |
| P-142 | Speed deviation delay | 80 | ms | 200 |   |
| P-150 | Default acceleration | 2.50 | ft/s2 | 1.00 | used when cue value = 0. Rev B was 3.00 |
| P-151 | S-curve time | 0.30 | s | 0.10 | minimum of BoD 3.3. Rev B was 1.25. Program constant cTSCURVE must match |
| P-152 | Default deceleration | 2.10 | ft/s2 | 1.00 | used when cue value = 0. Rev B was 3.00. Chopper limit. Program constant cDEC\_DEF must match |
| P-153 | Quick-stop deceleration | 2.10 | ft/s2 | 4.00 | Rev B was 4.00. Chopper limit |
| P-154 | Jog speed | 15.0 | ft/min | 10.0 |   |
| P-155 | Jog acceleration | 1.00 | ft/s2 | 1.00 |   |
| P-160 | Gear ratio numerator | 3040 | - | 1 |   |
| P-161 | Gear ratio denominator | 100 | - | 1 |   |
| P-162 | Drum circumference | 3.1416 | ft | - | 12.00 in pitch diameter |
| P-163 | Position units | 1 | - | 0 | 1 ft |
| P-164 | Position loop gain | 8.0 | 1/s | 5.0 |   |
| P-165 | Position window | 0.02 | ft | 0.10 |   |
| P-166 | Following-error trip | 0.50 | ft | 1.00 |   |
| P-200 | Brake control mode | 2 | - | 1 | 2 external, by PLC |
| P-210 | Brake open time | 90 | ms | 100 | data sheet |
| P-211 | Brake close time | 50 | ms | 100 | data sheet, DC side. True for B2 only after KB2 5-6 is wired to G2 3-4 |
| P-215 | Brake release torque threshold | 90 | % | 0 | Rev B was 0. Largest hung load needs 86.2 % |
| P-216 | Torque preset source | 1 | - | 0 | 0 none, 1 fieldbus, 2 last stop. Rev B was 0. Word 6 = iDrvTqPre |
| P-230 | Encoder type | 1 | - | 0 | 1 incremental HTL |
| P-231 | Encoder pulses per rev | 2048 | ppr | 1024 |   |
| P-232 | Encoder loss detection | 1 | - | 1 |   |
| P-233 | Encoder direction | 0 | - | 0 |   |
| P-234 | Encoder input filter | 1 | us | 1 |   |
| P-300 | Speed loop proportional gain | 18.0 | - | 12.0 | to be trimmed at commissioning |

… (34 more rows in the original file)
