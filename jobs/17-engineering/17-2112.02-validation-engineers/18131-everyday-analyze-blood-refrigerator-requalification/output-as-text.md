# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WIR-03\_requalification\_analysis.xlsx

[Open the file](output/WIR-03_requalification_analysis.xlsx) · Excel workbook, 814 KB

**Sheet: Summary**

| WIR-03 requalification: results against VP-2026-014 Rev 01 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Walk-in refrigerator WIR-03, red cell storage, Component Laboratory, Boston. Asset 10-22873. Tests run 04/29 to 05/07/2026. |   |   |   |   |   |   |   |   |   |
| Overall outcome |   | NOT QUALIFIED for return to service. 7 of 9 criteria met, 2 not met. |   |   |   |   |   |   |   |
| What failed |   | AC-2 and AC-3, on the cold side only. Air at L11 (right rack, rear, top, in line with the Unit B discharge) fell below 1.00 °C in 12 excursions in T1 and 36 in T2, each 5 to 10 min long. Every one came at the end of a compressor run with Unit B in lead. None occurred with Unit A in lead. |   |   |   |   |   |   |   |
| Probable cause |   | The Unit B return-air reading at the controller (RA\_B) is about 1.2 °C too high. The sensor was one of the parts replaced on 04/02. The controller stops Unit B when RA\_B shows 3.0 °C, but the return air is then really about 2.0 °C, and the shelf in front of the discharge is below 1.00 °C. See sheet … |   |   |   |   |   |   |   |
| No. | Applies to | Measured | Value | Unit | Limit | Where and when | Line result | Criterion | Worked on sheet |
| AC-1 | Loggers used in the study | Largest error in the post-study check, any of 0, 4, 8 °C | 0.14 | °C | within ±0.30 | VL-2110 at 8 °C | Met | MET | AC-1 Calibration |
| AC-2 | T1 air, L01-L14 | Lowest reading | 0.51 | °C | 1.00 or above | L11, 04/30 02:40 | Not met | NOT MET | Map T1, Excursions |
|   |   | Highest reading | 5.85 | °C | 6.00 or below, or permitted | L01, 04/29 21:20 | Met |   | Map T1 |
| AC-3 | T2 air, L01-L14 | Lowest reading | 0.47 | °C | 1.00 or above | L11, 05/06 10:10 | Not met | NOT MET | Map T2, Excursions |
|   |   | Highest reading. All readings above 6.00 were permitted warm excursions (6.4) | 7.45 | °C | 6.00 or below, or permitted | L01, 05/05 13:40 | Met |   | Map T2, Excursions |
| AC-4 | T2 product, P1-P4 | Lowest reading | 2.04 | °C | 1.00 or above | P3, 05/06 12:05 | Met | MET | Map T2 |
|   |   | Highest reading | 5.11 | °C | 6.00 or below | P1, 05/05 17:40 | Met |   | Map T2 |
| AC-5 | T2 air, L01-L14 | Highest location mean minus lowest | 0.9264 | °C | 2.00 or below | L01 minus L11 | Met | MET | Map T2 |
| AC-6 | T3 air, L01-L14 | (a) Longest recovery after door closing | 13 | min | 20 or below | L01 | Met | MET | Door T3 |
|   | T3 product, P1-P4 | (b) Lowest reading | 3.86 | °C | 1.00 or above | P4 | Met |   | Door T3 |
|   |   | (b) Highest reading | 5.92 | °C | 6.00 or below | P1 | Met |   | Door T3 |
| AC-7 | T4 product | Hold time from power off | 188 | min | 120 or above | P1 first above 6.00, 15:38 | Met | MET | Power T4 |
| AC-8 | T4 EMS alarm | Alarm ahead of first product above 6.00 | 78 | min | more than 0 | Alarm 14:20, product 15:38 | Met | MET | Power T4 |
| AC-9 | T2, TT-01 against P2 | Mean absolute difference | 0.113 | °C | 0.50 or below | Island middle, 577 pairs | Met | MET | AC-9 EMS |
| Values are corrected readings to two decimals, compared with the limit unrounded. Simulated product stayed within 1.00-6.00 °C in T2 and T3. Points for QA and the report are on Notes and trace. |   |   |   |   |   |   |   |   |   |
| Prepared by |   |   | Date |   |   |   |   |   |   |
| Checked by |   |   | Date |   |   |   |   |   |   |

**Sheet: Cause AC-2 AC-3**

| Probable cause of the AC-2 and AC-3 failures |   |   |   |   |   |
|---|---|---|---|---|---|
| Written so that each point can be checked at the unit. Values in the tables are live and trace to the sheet named beside them. |   |   |   |   |   |
| The failure |   |   |   |   |   |
| Where | L11 only: right rack, rear, top shelf, in line with the Unit B discharge. No other storage location went below 1.79 °C. The product bag beside it (P3) got no colder than 2.04 °C. |   |   |   |   |
| When | T1: 04/30 01:20 to 09:40. T2: 05/06 01:20 to 05/07 00:40. Both spans are inside Unit B's turn as lead (01:00 to 01:00). Each excursion starts between 5.5 min before and 1.5 min after Unit B cuts off. |   |   |   |   |
| Conditions | Unit B lead. Room empty or loaded, door closed or in use: it made no difference. All 48 Unit B runs that reached the normal cut-out took L11 below 1.00 °C. The other 3 were stopped early by a defrost. With Unit A in lead: 0 of 49 runs. |   |   |   |   |
| Probable cause |   |   |   |   |   |
| Cause | The controller's Unit B return-air input (RA\_B) reads about 1.2 °C high. The set points are right, but Unit B is working to a wrong temperature: when the panel shows 3.0 °C the return air is really about 2 °C. Unit B therefore runs on too long, the whole room settles about 1 °C colder than under … |   |   |   |   |
| How sure | That RA\_B reads high is well supported: 146 paired readings against a calibrated logger at the grille, with Unit A reading correctly over the same period. The data cannot show which part is at fault: the sensor, its wiring, or the sensor type or offset setting in the controller. The checks below … |   |   |   |   |
| Contributing | L11 also takes a colder stream than its opposite number. While its unit runs, L11 sits about 1.3 °C below the return air; L05, in front of Unit A, sits about 0.6 °C below. This is why the breach shows at L11 and nowhere else. It would not cause the failure on its own: with RA\_B reading true, L11 … |   |   |   |   |
| Evidence |   |   |   |   |   |
| Question | What the data shows | Unit A | Unit B | Unit | Source |
| Is the panel reading right? | Panel return air minus calibrated logger at the same grille, mean of all pairs | 0.013 | 1.1657 | °C | Return air |
| Does it depend on which unit is running? | Same, Unit A in lead | 0.0096 | 1.1647 | °C | Return air |
|   | Same, Unit B in lead | 0.017 | 1.1669 | °C | Return air |
|   | Same, after 4 h with both units and all fans off (T4, 16:30, one pair) | 0.13 | 1.37 | °C | Return air |
| Is it a fixed error? | Slope of panel against logger over the test range (1.00 = same error cold and warm) | 1.0015 | 1.002 |   | Return air |
| Are the set points being obeyed? | Unit's own panel reading when it cuts off (set 3.0) | 3 | 3 | °C | Compressor runs |
|   | Unit's own panel reading at cut-in, lowest (set 4.8) | 4.8 | 4.8 | °C | Compressor runs |
| How cold is the return air really? | Lowest logger reading at the grille per run, mean | 3.1749 | 2.0279 | °C | Compressor runs |
|   | RA\_A at the moment of cut-off. Unit A's sensor also sees the overcooling | 3 | 1.9167 | °C | Compressor runs |
| Is the whole room colder? | Mean of logger at Unit B grille (L16), T2, by lead unit | 3.9788 | 2.8446 | °C | Map T2 |
| How cold is the discharge side? | Lowest reading in front of the running unit per run, mean (L05 for A, L11 for B) | 2.5588 | 0.6587 | °C | Compressor runs |
|   | Air in front of the unit minus return air while running, mean | -0.6243 | -1.2832 | °C | Compressor runs |
| When does L11 fail? | L11 readings below 1.00, T1, by lead unit | 0 | 15 | readings | Map T1 |
|   | L11 readings below 1.00, T2, by lead unit | 0 | 43 | readings | Map T2 |
| Other causes considered |   |   |   |   |   |
| Possible cause | Why the data does not support it |   |   |   |   |
| Wrong Unit B set points | Checked at the panel on 04/28. The event log shows Unit B switching at 4.8 and 3.0 °C on its own reading every time. |   |   |   |   |
| Compressor running on (stuck contactor, valve) | Unit B stops when RA\_B reaches 3.0 °C. The stop signal comes at the wrong temperature; the compressor obeys it. |   |   |   |   |
| Real temperature difference between the grilles | L15 and L16 agree to 0.03 °C on average. Only the panel readings differ. |   |   |   |   |
| Faulty logger at L11 or L16 | VL-2117 (L11) and VL-2124 (L16) passed the post-study check, largest errors 0.03 and 0.03 °C. L11 reads normally with Unit A in lead. Its lowest reading is more than 0.30 °C below the limit. |   |   |   |   |
| Door use or defrost | The door stayed closed in T1 and L11 failed the same way. No cold excursion began during a defrost. |   |   |   |   |
| Loading pattern | The failure is the same empty (T1) and loaded (T2). |   |   |   |   |
| Checks at the unit (for Brandon and the contractor) |   |   |   |   |   |
| Check | How |   | What to expect if this finding is right |   |   |
| 1. Compare at the grille | Door closed, Unit B in lead. Hold a calibrated thermometer at the Unit B return-air sensor, let it settle, and read RA\_B on the panel. Repeat at Unit A. |   | RA\_B about 1.2 °C above the thermometer. RA\_A within about 0.2 °C. |   |   |
| 2. Ice bath | Take the Unit B sensor out of its mount and put it in stirred ice water with the thermometer. Read the panel. |   | Panel shows about +1.2 °C, not 0 °C. If it shows 0 °C, the sensor and input are good, and mounting or position is the problem. |   |   |
| 3. Swap the two sensors at the controller | If both are the same type, connect the Unit A sensor to the Unit B input and the Unit B sensor to the Unit A input. Put back after the test. |   | If the 1.2 °C moves with the sensor: sensor or its cable. If it stays on the Unit B input: controller input or its settings. |   |   |
| 4. Controller input settings | Compare sensor type and calibration offset for the two inputs. The 04/28 check covered the section 3 settings only, not these. |   | A difference between A and B, for example an offset left from the old sensor. |   |   |
| 5. Sensor and wiring | Check the fitted part against the part called for, and the terminals and any splice made on 04/02. |   | Wrong type, or a poor joint. If the sensor is a 2-wire Pt100, about 0.45 ohm of extra resistance reads 1.2 °C high. |   |   |
| 6. Unit B discharge | Compare louver direction, fan speed and discharge temperature with Unit A. |   | Unit B stream colder, faster or aimed lower at the top shelf than Unit A. |   |   |
| Raising the Unit B set points would hide the error, not correct it. The panel reading and the lag-assist trigger would still be wrong. |   |   |   |   |   |
| What to expect once RA\_B reads true (estimate) |   |   |   |   |   |
| This adds the mean RA\_B error to the Unit B readings in T2. It is a guide for planning the retest, not a result. |   |   |   |   |   |
| Item | Basis | T2 as measured | Estimate | Unit | Source |
| L11 lowest, Unit B lead | Lowest reading plus the RA\_B error. Limit 1.00 | 0.47 | 1.6357 | °C | Map T2, Return air |
| L01 around the 05/06 14:11 door opening | L01 at 05/06 14:10 | 3.23 | 4.3957 | °C | Corrected T2, row 390 |
|   | L01 at 05/06 14:15 | 5.54 | 6.7057 | °C | Corrected T2, row 391 |
|   | L01 at 05/06 14:20 | 6.81 | 7.9757 | °C | Corrected T2, row 392 |
|   | L01 at 05/06 14:25 | 5.25 | 6.4157 | °C | Corrected T2, row 393 |
|   | L01 at 05/06 14:30 | 3.95 | 5.1157 | °C | Corrected T2, row 394 |
| L01 at the end of the 05/06 15:00 defrost | L01 at 05/06 15:15 | 5.14 | 6.3057 | °C | Corrected T2, row 403 |
| Cold side: L11 should clear the limit with about 0.6 °C to spare. Warm side: the same door opening would have held L01 above 6.00 °C for about 15 min, and 15 min is the longest permitted. The defrost that followed could also have taken L01 just above 6.00 °C. Unit B overcooling hid this, so the … |   |   |   |   |   |

**Sheet: Excursions**

| Excursion list, T1 and T2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start = first corrected reading outside 1.00-6.00 °C. End = first reading back inside (protocol 6.3). Times EDT; controller times have had 1 h added. Readings are 5 min apart, so true lengths can differ by up to 5 min either way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Warm excursions: all during or just after a door opening in T2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Test | Position | Start | End | Length, min | Highest, °C | Readings above | Lead unit | Door opened | Door closed | Door open, min | Start after door closed, min | Permitted under 6.4? | What was going on |
| 1 | T2 | L01 | 2026-05-05 13:40 | 2026-05-05 13:50 | 10 | 7.45 | 2 | A | 2026-05-05 13:34 | 2026-05-05 13:38 | 4.3333 | 1.5 | Permitted | Door opening of 4 min 20 s. Two front top shelves, both sides of the door, warmed together. No defrost. Unit A compressor running. |
| 2 | T2 | L07 | 2026-05-05 13:40 | 2026-05-05 13:45 | 5 | 6.55 | 1 | A | 2026-05-05 13:34 | 2026-05-05 13:38 | 4.3333 | 1.5 | Permitted | Door opening of 4 min 20 s. Two front top shelves, both sides of the door, warmed together. No defrost. Unit A compressor running. |
| 3 | T2 | L01 | 2026-05-05 17:35 | 2026-05-05 17:40 | 5 | 7.26 | 1 | A | 2026-05-05 17:28 | 2026-05-05 17:31 | 3.5833 | 3.3333 | Permitted | Door opening of 3 min 35 s. Two front top shelves, both sides of the door, warmed together. No defrost. Unit A compressor running. |
| 4 | T2 | L07 | 2026-05-05 17:35 | 2026-05-05 17:40 | 5 | 6.66 | 1 | A | 2026-05-05 17:28 | 2026-05-05 17:31 | 3.5833 | 3.3333 | Permitted | Door opening of 3 min 35 s. Two front top shelves, both sides of the door, warmed together. No defrost. Unit A compressor running. |
| 5 | T2 | L01 | 2026-05-06 14:20 | 2026-05-06 14:25 | 5 | 6.81 | 1 | B | 2026-05-06 14:11 | 2026-05-06 14:16 | 4.8333 | 3.6667 | Permitted | Door opening of 4 min 50 s. Front top shelf beside the door only. No defrost. Unit B compressor running. |
| 6 | T2 | L01 | 2026-05-07 06:50 | 2026-05-07 06:55 | 5 | 6.74 | 1 | A | 2026-05-07 06:44 | 2026-05-07 06:48 | 3.8333 | 1.8333 | Permitted | Door opening of 3 min 50 s. Front top shelf beside the door only. No defrost. Unit A compressor running. |
| Cold excursions: none permitted. All at L11, all with Unit B in lead, all at the end of a compressor run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Test | Position | Start | End | Length, min | Lowest, °C | Readings below | Lead unit | Unit B on | Unit B cut-off | RA\_B panel at cut-off | RA\_A panel at cut-off | Last door opening before start | What was going on |
| 1 | T1 | L11 | 2026-04-30 01:20 | 2026-04-30 01:30 | 10 | 0.65 | 2 | B | 2026-04-30 01:00 | 2026-04-30 01:23 | 3 | 2 | 2026-04-29 09:05 | Compressor B running, 3.8 min before cut-off. Door closed. No defrost. |
| 2 | T1 | L11 | 2026-04-30 02:00 | 2026-04-30 02:05 | 5 | 0.65 | 1 | B | 2026-04-30 01:45 | 2026-04-30 02:01 | 3 | 2 | 2026-04-29 09:05 | Compressor B running, 1.5 min before cut-off. Door closed. No defrost. |
| 3 | T1 | L11 | 2026-04-30 02:40 | 2026-04-30 02:45 | 5 | 0.51 | 1 | B | 2026-04-30 02:24 | 2026-04-30 02:39 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B cut off 0.2 min earlier. Door closed. No defrost. |
| 4 | T1 | L11 | 2026-04-30 03:40 | 2026-04-30 03:45 | 5 | 0.59 | 1 | B | 2026-04-30 03:16 | 2026-04-30 03:40 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 0.7 min before cut-off. Door closed. No defrost. |
| 5 | T1 | L11 | 2026-04-30 04:20 | 2026-04-30 04:25 | 5 | 0.59 | 1 | B | 2026-04-30 04:05 | 2026-04-30 04:21 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 1.0 min before cut-off. Door closed. No defrost. |
| 6 | T1 | L11 | 2026-04-30 05:00 | 2026-04-30 05:05 | 5 | 0.75 | 1 | B | 2026-04-30 04:46 | 2026-04-30 05:02 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 2.0 min before cut-off. Door closed. No defrost. |
| 7 | T1 | L11 | 2026-04-30 05:40 | 2026-04-30 05:50 | 10 | 0.64 | 2 | B | 2026-04-30 05:28 | 2026-04-30 05:43 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 3.5 min before cut-off. Door closed. No defrost. |
| 8 | T1 | L11 | 2026-04-30 06:25 | 2026-04-30 06:30 | 5 | 0.51 | 1 | B | 2026-04-30 06:10 | 2026-04-30 06:25 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B at cut-off. Door closed. No defrost. |
| 9 | T1 | L11 | 2026-04-30 07:05 | 2026-04-30 07:10 | 5 | 0.65 | 1 | B | 2026-04-30 06:51 | 2026-04-30 07:06 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 1.2 min before cut-off. Door closed. No defrost. |
| 10 | T1 | L11 | 2026-04-30 07:45 | 2026-04-30 07:50 | 5 | 0.79 | 1 | B | 2026-04-30 07:32 | 2026-04-30 07:47 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 2.2 min before cut-off. Door closed. No defrost. |
| 11 | T1 | L11 | 2026-04-30 08:25 | 2026-04-30 08:35 | 10 | 0.88 | 2 | B | 2026-04-30 08:13 | 2026-04-30 08:28 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 3.0 min before cut-off. Door closed. No defrost. |
| 12 | T1 | L11 | 2026-04-30 09:35 | 2026-04-30 09:40 | 5 | 0.52 | 1 | B | 2026-04-30 09:16 | 2026-04-30 09:35 | 3 | 1.9 | 2026-04-29 09:05 | Compressor B running, 0.2 min before cut-off. Door closed. No defrost. |
| 13 | T2 | L11 | 2026-05-06 01:20 | 2026-05-06 01:25 | 5 | 0.66 | 1 | B | 2026-05-06 01:06 | 2026-05-06 01:21 | 3 | 1.9 | 2026-05-06 00:39 | Compressor B running, 1.5 min before cut-off. Door closed. No defrost. |
| 14 | T2 | L11 | 2026-05-06 01:55 | 2026-05-06 02:00 | 5 | 0.65 | 1 | B | 2026-05-06 01:41 | 2026-05-06 01:56 | 3 | 1.9 | 2026-05-06 00:39 | Compressor B running, 1.8 min before cut-off. Door closed. No defrost. |
| 15 | T2 | L11 | 2026-05-06 02:30 | 2026-05-06 02:40 | 10 | 0.79 | 2 | B | 2026-05-06 02:17 | 2026-05-06 02:32 | 3 | 1.9 | 2026-05-06 00:39 | Compressor B running, 2.8 min before cut-off. Door closed. No defrost. |
| 16 | T2 | L11 | 2026-05-06 03:40 | 2026-05-06 03:45 | 5 | 0.53 | 1 | B | 2026-05-06 03:19 | 2026-05-06 03:40 | 3 | 1.9 | 2026-05-06 00:39 | Compressor B running, 0.7 min before cut-off. Door closed. No defrost. |
| 17 | T2 | L11 | 2026-05-06 04:15 | 2026-05-06 04:20 | 5 | 0.73 | 1 | B | 2026-05-06 04:02 | 2026-05-06 04:16 | 3 | 1.9 | 2026-05-06 00:39 | Compressor B running, 1.8 min before cut-off. Door closed. No defrost. |
| 18 | T2 | L11 | 2026-05-06 04:50 | 2026-05-06 05:00 | 10 | 0.57 | 2 | B | 2026-05-06 04:38 | 2026-05-06 04:54 | 3 | 1.9 | 2026-05-06 04:39 | Compressor B running, 4.0 min before cut-off. Door closed. No defrost. |
| 19 | T2 | L11 | 2026-05-06 05:30 | 2026-05-06 05:35 | 5 | 0.58 | 1 | B | 2026-05-06 05:15 | 2026-05-06 05:29 | 3 | 1.9 | 2026-05-06 04:39 | Compressor B cut off 0.2 min earlier. Door closed. No defrost. |
| 20 | T2 | L11 | 2026-05-06 06:05 | 2026-05-06 06:10 | 5 | 0.55 | 1 | B | 2026-05-06 05:51 | 2026-05-06 06:05 | 3 | 1.9 | 2026-05-06 04:39 | Compressor B running, 0.2 min before cut-off. Door closed. No defrost. |
| 21 | T2 | L11 | 2026-05-06 06:40 | 2026-05-06 06:45 | 5 | 0.6 | 1 | B | 2026-05-06 06:26 | 2026-05-06 06:40 | 3 | 1.9 | 2026-05-06 04:39 | Compressor B running, 0.5 min before cut-off. Door closed. No defrost. |
| 22 | T2 | L11 | 2026-05-06 07:15 | 2026-05-06 07:20 | 5 | 0.68 | 1 | B | 2026-05-06 07:02 | 2026-05-06 07:15 | 3 | 2 | 2026-05-06 04:39 | Compressor B running, 0.8 min before cut-off. Door closed. No defrost. |
| 23 | T2 | L11 | 2026-05-06 07:50 | 2026-05-06 07:55 | 5 | 0.77 | 1 | B | 2026-05-06 07:38 | 2026-05-06 07:51 | 3 | 1.9 | 2026-05-06 04:39 | Compressor B running, 1.7 min before cut-off. Door closed. No defrost. |
| 24 | T2 | L11 | 2026-05-06 08:25 | 2026-05-06 08:35 | 10 | 0.82 | 2 | B | 2026-05-06 08:14 | 2026-05-06 08:28 | 3 | 1.9 | 2026-05-06 04:39 | Compressor B running, 3.2 min before cut-off. Door closed. No defrost. |
| 25 | T2 | L11 | 2026-05-06 09:35 | 2026-05-06 09:45 | 10 | 0.52 | 2 | B | 2026-05-06 09:19 | 2026-05-06 09:39 | 3 | 1.9 | 2026-05-06 09:27 | Compressor B running, 4.5 min before cut-off. Door opened briefly at 09:27; not a cause of cold air. No defrost. |
| 26 | T2 | L11 | 2026-05-06 10:10 | 2026-05-06 10:15 | 5 | 0.47 | 1 | B | 2026-05-06 09:55 | 2026-05-06 10:10 | 3 | 1.9 | 2026-05-06 09:51 | Compressor B running, 0.2 min before cut-off. Door closed. No defrost. |
| 27 | T2 | L11 | 2026-05-06 10:50 | 2026-05-06 10:55 | 5 | 0.61 | 1 | B | 2026-05-06 10:35 | 2026-05-06 10:49 | 3 | 1.9 | 2026-05-06 09:51 | Compressor B cut off 0.8 min earlier. Door closed. No defrost. |
| 28 | T2 | L11 | 2026-05-06 11:25 | 2026-05-06 11:30 | 5 | 0.66 | 1 | B | 2026-05-06 11:10 | 2026-05-06 11:26 | 3 | 1.9 | 2026-05-06 11:09 | Compressor B running, 1.3 min before cut-off. Door closed. No defrost. |
| 29 | T2 | L11 | 2026-05-06 12:00 | 2026-05-06 12:05 | 5 | 0.59 | 1 | B | 2026-05-06 11:45 | 2026-05-06 11:59 | 3 | 1.9 | 2026-05-06 11:39 | Compressor B cut off 0.8 min earlier. Door closed. No defrost. |
| 30 | T2 | L11 | 2026-05-06 12:35 | 2026-05-06 12:45 | 10 | 0.98 | 2 | B | 2026-05-06 12:24 | 2026-05-06 12:37 | 3 | 1.9 | 2026-05-06 11:39 | Compressor B running, 2.8 min before cut-off. Door closed. No defrost. |
| 31 | T2 | L11 | 2026-05-06 13:20 | 2026-05-06 13:25 | 5 | 0.55 | 1 | B | 2026-05-06 13:03 | 2026-05-06 13:19 | 3 | 1.9 | 2026-05-06 13:03 | Compressor B cut off 0.3 min earlier. Door closed. No defrost. |
| 32 | T2 | L11 | 2026-05-06 13:55 | 2026-05-06 14:00 | 5 | 0.87 | 1 | B | 2026-05-06 13:44 | 2026-05-06 13:57 | 3 | 1.9 | 2026-05-06 13:27 | Compressor B running, 2.5 min before cut-off. Door closed. No defrost. |
| 33 | T2 | L11 | 2026-05-06 14:35 | 2026-05-06 14:40 | 5 | 0.59 | 1 | B | 2026-05-06 14:14 | 2026-05-06 14:35 | 3 | 1.9 | 2026-05-06 14:11 | Compressor B running, 0.7 min before cut-off. Door closed. No defrost. |
| 34 | T2 | L11 | 2026-05-06 15:35 | 2026-05-06 15:45 | 10 | 0.52 | 2 | B | 2026-05-06 15:16 | 2026-05-06 15:40 | 3 | 1.9 | 2026-05-06 15:33 | Compressor B running, 5.0 min before cut-off. Door opened briefly at 15:33; not a cause of cold air. No defrost. |
| 35 | T2 | L11 | 2026-05-06 16:15 | 2026-05-06 16:25 | 10 | 0.53 | 2 | B | 2026-05-06 16:01 | 2026-05-06 16:20 | 3 | 1.9 | 2026-05-06 16:03 | Compressor B running, 5.5 min before cut-off. Door closed. No defrost. |
| 36 | T2 | L11 | 2026-05-06 16:55 | 2026-05-06 17:00 | 5 | 0.61 | 1 | B | 2026-05-06 16:42 | 2026-05-06 16:55 | 3 | 2 | 2026-05-06 16:27 | Compressor B running, 0.2 min before cut-off. Door closed. No defrost. |
| 37 | T2 | L11 | 2026-05-06 17:35 | 2026-05-06 17:40 | 5 | 0.85 | 1 | B | 2026-05-06 17:20 | 2026-05-06 17:33 | 3 | 1.9 | 2026-05-06 17:33 | Compressor B cut off 1.5 min earlier. Door opened briefly at 17:33; not a cause of cold air. No defrost. |
| 38 | T2 | L11 | 2026-05-06 18:05 | 2026-05-06 18:10 | 5 | 0.53 | 1 | B | 2026-05-06 17:51 | 2026-05-06 18:04 | 3 | 1.9 | 2026-05-06 17:39 | Compressor B cut off 0.2 min earlier. Door closed. No defrost. |
| 39 | T2 | L11 | 2026-05-06 18:45 | 2026-05-06 18:50 | 5 | 0.6 | 1 | B | 2026-05-06 18:31 | 2026-05-06 18:44 | 3 | 1.9 | 2026-05-06 17:39 | Compressor B cut off 0.3 min earlier. Door closed. No defrost. |
| 40 | T2 | L11 | 2026-05-06 19:25 | 2026-05-06 19:30 | 5 | 0.6 | 1 | B | 2026-05-06 19:11 | 2026-05-06 19:24 | 3 | 1.9 | 2026-05-06 17:39 | Compressor B cut off 0.5 min earlier. Door closed. No defrost. |
| 41 | T2 | L11 | 2026-05-06 20:05 | 2026-05-06 20:10 | 5 | 0.62 | 1 | B | 2026-05-06 19:51 | 2026-05-06 20:04 | 3 | 1.9 | 2026-05-06 17:39 | Compressor B cut off 0.8 min earlier. Door closed. No defrost. |
| 42 | T2 | L11 | 2026-05-06 20:45 | 2026-05-06 20:50 | 5 | 0.57 | 1 | B | 2026-05-06 20:31 | 2026-05-06 20:45 | 3 | 2 | 2026-05-06 20:33 | Compressor B running, 0.3 min before cut-off. Door closed. No defrost. |
| 43 | T2 | L11 | 2026-05-06 21:30 | 2026-05-06 21:35 | 5 | 0.96 | 1 | B | 2026-05-06 21:16 | 2026-05-06 21:32 | 3 | 1.9 | 2026-05-06 20:33 | Compressor B running, 2.7 min before cut-off. Door closed. No defrost. |
| 44 | T2 | L11 | 2026-05-06 22:10 | 2026-05-06 22:15 | 5 | 0.91 | 1 | B | 2026-05-06 21:59 | 2026-05-06 22:12 | 3 | 1.9 | 2026-05-06 20:33 | Compressor B running, 2.0 min before cut-off. Door closed. No defrost. |
| 45 | T2 | L11 | 2026-05-06 22:45 | 2026-05-06 22:50 | 5 | 0.81 | 1 | B | 2026-05-06 22:33 | 2026-05-06 22:46 | 3 | 2 | 2026-05-06 22:33 | Compressor B running, 1.5 min before cut-off. Door closed. No defrost. |
| 46 | T2 | L11 | 2026-05-06 23:25 | 2026-05-06 23:30 | 5 | 0.7 | 1 | B | 2026-05-06 23:13 | 2026-05-06 23:25 | 3 | 2 | 2026-05-06 22:33 | Compressor B running, 0.7 min before cut-off. Door closed. No defrost. |
| 47 | T2 | L11 | 2026-05-07 00:05 | 2026-05-07 00:10 | 5 | 0.66 | 1 | B | 2026-05-06 23:52 | 2026-05-07 00:05 | 3 | 2 | 2026-05-06 22:33 | Compressor B at cut-off. Door closed. No defrost. |
| 48 | T2 | L11 | 2026-05-07 00:35 | 2026-05-07 00:40 | 5 | 0.65 | 1 | B | 2026-05-07 00:23 | 2026-05-07 00:36 | 3 | 1.9 | 2026-05-07 00:09 | Compressor B running, 1.0 min before cut-off. Door closed. No defrost. |

… (11 more rows in the original file)

**Sheet: Map T1**

| T1 empty chamber: location statistics |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 04/29/2026 10:00 to 04/30/2026 10:00, 5 min interval, door closed. Unit A lead to 01:00, then Unit B. |   |   |   |   |   |   |   |   |   |   |
| Corrected readings, °C. Formulas read 'Corrected T1' rows 22 to 310. |   |   |   |   |   |   |   |   |   |   |
| Position | Description | Type | Minimum | Time of minimum | Maximum | Time of maximum | Mean | Readings | Below 1.00 | Above 6.00 |
| L01 | Left rack, front (door end), top | Air, storage | 2.62 | 2026-04-30 05:05 | 5.85 | 2026-04-29 21:20 | 4.0705 | 289 | 0 | 0 |
| L02 | Left rack, front (door end), bottom | Air, storage | 2.26 | 2026-04-30 02:05 | 5.33 | 2026-04-29 21:20 | 3.627 | 289 | 0 | 0 |
| L03 | Left rack, middle, top | Air, storage | 2.46 | 2026-04-30 05:05 | 5.8 | 2026-04-29 21:20 | 3.8768 | 289 | 0 | 0 |
| L04 | Left rack, middle, bottom | Air, storage | 2.2 | 2026-04-30 04:25 | 5.17 | 2026-04-29 21:20 | 3.5444 | 289 | 0 | 0 |
| L05 | Left rack, rear, top; in line with Unit A discharge | Air, storage | 2.05 | 2026-04-30 05:45 | 5.55 | 2026-04-29 21:20 | 3.4342 | 289 | 0 | 0 |
| L06 | Left rack, rear, bottom | Air, storage | 2.04 | 2026-04-30 05:05 | 5.03 | 2026-04-29 21:20 | 3.3311 | 289 | 0 | 0 |
| L07 | Right rack, front, top | Air, storage | 2.48 | 2026-04-30 05:05 | 5.72 | 2026-04-29 21:20 | 3.9872 | 289 | 0 | 0 |
| L08 | Right rack, front, bottom | Air, storage | 2.19 | 2026-04-30 05:05 | 5.2 | 2026-04-29 21:20 | 3.5891 | 289 | 0 | 0 |
| L09 | Right rack, middle, top | Air, storage | 2.2 | 2026-04-30 05:45 | 5.65 | 2026-04-29 21:20 | 3.8407 | 289 | 0 | 0 |
| L10 | Right rack, middle, bottom | Air, storage | 2.14 | 2026-04-30 07:10 | 5.07 | 2026-04-29 21:20 | 3.5155 | 289 | 0 | 0 |
| L11 | Right rack, rear, top; in line with Unit B discharge | Air, storage | 0.51 | 2026-04-30 02:40 | 5.42 | 2026-04-29 21:20 | 3.3546 | 289 | 15 | 0 |
| L12 | Right rack, rear, bottom | Air, storage | 1.79 | 2026-04-30 08:30 | 4.97 | 2026-04-29 21:20 | 3.3041 | 289 | 0 | 0 |
| L13 | Island, top | Air, storage | 2.28 | 2026-04-30 05:05 | 5.59 | 2026-04-29 21:20 | 3.7771 | 289 | 0 | 0 |
| L14 | Island, bottom | Air, storage | 2.16 | 2026-04-30 05:50 | 5.08 | 2026-04-29 21:20 | 3.497 | 289 | 0 | 0 |
| L15 | Unit A return grille (reference only) | Reference | 1.96 | 2026-04-30 05:45 | 5.37 | 2026-04-29 21:20 | 3.5452 | 289 | no limit | no limit |
| L16 | Unit B return grille (reference only) | Reference | 1.91 | 2026-04-30 01:25 | 5.24 | 2026-04-29 21:20 | 3.5171 | 289 | no limit | no limit |
| Warmest and coldest storage locations (L01-L14) |   |   |   |   |   |   |   |   |   |   |
| Measure | Position and description |   | Value, °C | Time |   |   |   |   |   |   |
| Warmest by mean | L01: Left rack, front (door end), top |   | 4.0705 | whole test |   |   |   |   |   |   |
| Warmest single reading | L01: Left rack, front (door end), top |   | 5.85 | 2026-04-29 21:20 |   |   |   |   |   |   |
| Coldest by mean | L12: Right rack, rear, bottom |   | 3.3041 | whole test |   |   |   |   |   |   |
| Coldest single reading | L11: Right rack, rear, top; in line with Unit B discharge |   | 0.51 | 2026-04-30 02:40 |   |   |   |   |   |   |
| Highest mean minus lowest mean | Storage air, L01-L14. No limit in T1 |   | 0.7664 | °C |   |   |   |   |   |   |
| The same readings split by lead unit |   |   |   |   |   |   |   |   |   |   |
| Position | Description |   | A lead: min | A lead: mean | A lead: max | B lead: min | B lead: mean | B lead: max | Below 1.00, A lead | Below 1.00, B lead |
| L01 | Left rack, front (door end), top |   | 3.7 | 4.4581 | 5.85 | 2.62 | 3.4305 | 5.02 | 0 | 0 |
| L02 | Left rack, front (door end), bottom |   | 3.36 | 4.0111 | 5.33 | 2.26 | 2.9926 | 4.54 | 0 | 0 |
| L03 | Left rack, middle, top |   | 3.41 | 4.2402 | 5.8 | 2.46 | 3.2766 | 4.87 | 0 | 0 |
| L04 | Left rack, middle, bottom |   | 3.32 | 3.9251 | 5.17 | 2.2 | 2.9157 | 4.4 | 0 | 0 |
| L05 | Left rack, rear, top; in line with Unit A discharge |   | 2.33 | 3.7224 | 5.55 | 2.05 | 2.9583 | 4.61 | 0 | 0 |
| L06 | Left rack, rear, bottom |   | 3.04 | 3.6936 | 5.03 | 2.04 | 2.7324 | 4.21 | 0 | 0 |
| L07 | Right rack, front, top |   | 3.65 | 4.3922 | 5.72 | 2.48 | 3.3183 | 5.01 | 0 | 0 |
| L08 | Right rack, front, bottom |   | 3.35 | 3.9858 | 5.2 | 2.19 | 2.9341 | 4.48 | 0 | 0 |
| L09 | Right rack, middle, top |   | 3.54 | 4.2731 | 5.65 | 2.2 | 3.1267 | 4.93 | 0 | 0 |
| L10 | Right rack, middle, bottom |   | 3.36 | 3.9203 | 5.07 | 2.14 | 2.8471 | 4.37 | 0 | 0 |
| L11 | Right rack, rear, top; in line with Unit B discharge |   | 3.16 | 3.9777 | 5.42 | 0.51 | 2.3258 | 4.85 | 0 | 15 |
| L12 | Right rack, rear, bottom |   | 3.13 | 3.7365 | 4.97 | 1.79 | 2.5901 | 4.19 | 0 | 0 |
| L13 | Island, top |   | 3.46 | 4.173 | 5.59 | 2.28 | 3.1233 | 4.86 | 0 | 0 |
| L14 | Island, bottom |   | 3.29 | 3.8866 | 5.08 | 2.16 | 2.8538 | 4.38 | 0 | 0 |
| L15 | Unit A return grille (reference only) |   | 3.04 | 3.9382 | 5.37 | 1.96 | 2.8961 | 4.59 | no limit | no limit |
| L16 | Unit B return grille (reference only) |   | 3.06 | 3.9071 | 5.24 | 1.91 | 2.873 | 4.6 | no limit | no limit |
| Readings with this lead |   |   | 180 |   |   | 109 |   |   |   |   |

**Sheet: Map T2**

| T2 loaded, routine use: location statistics |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 05/05/2026 08:00 to 05/07/2026 08:00, 5 min interval. Unit A lead to 05/06 01:00, Unit B to 05/07 01:00, then Unit A. |   |   |   |   |   |   |   |   |   |   |
| Corrected readings, °C. Formulas read 'Corrected T2' rows 28 to 604. |   |   |   |   |   |   |   |   |   |   |
| Position | Description | Type | Minimum | Time of minimum | Maximum | Time of maximum | Mean | Readings | Below 1.00 | Above 6.00 |
| L01 | Left rack, front (door end), top | Air, storage | 2.62 | 2026-05-06 02:35 | 7.45 | 2026-05-05 13:40 | 4.0957 | 577 | 0 | 5 |
| L02 | Left rack, front (door end), bottom | Air, storage | 2.27 | 2026-05-06 10:15 | 5.9 | 2026-05-05 17:35 | 3.5916 | 577 | 0 | 0 |
| L03 | Left rack, middle, top | Air, storage | 2.43 | 2026-05-06 02:35 | 5.72 | 2026-05-05 17:35 | 3.825 | 577 | 0 | 0 |
| L04 | Left rack, middle, bottom | Air, storage | 2.26 | 2026-05-06 18:10 | 4.96 | 2026-05-05 15:15 | 3.4611 | 577 | 0 | 0 |
| L05 | Left rack, rear, top; in line with Unit A discharge | Air, storage | 2.08 | 2026-05-06 04:55 | 5.55 | 2026-05-05 15:15 | 3.384 | 577 | 0 | 0 |
| L06 | Left rack, rear, bottom | Air, storage | 2.07 | 2026-05-06 02:35 | 4.83 | 2026-05-05 15:15 | 3.2331 | 577 | 0 | 0 |
| L07 | Right rack, front, top | Air, storage | 2.48 | 2026-05-06 12:40 | 6.66 | 2026-05-05 17:35 | 3.9614 | 577 | 0 | 2 |
| L08 | Right rack, front, bottom | Air, storage | 2.18 | 2026-05-06 02:35 | 5.58 | 2026-05-05 17:35 | 3.5224 | 577 | 0 | 0 |
| L09 | Right rack, middle, top | Air, storage | 2.21 | 2026-05-06 02:35 | 5.68 | 2026-05-05 17:35 | 3.7479 | 577 | 0 | 0 |
| L10 | Right rack, middle, bottom | Air, storage | 2.13 | 2026-05-06 02:35 | 4.93 | 2026-05-05 17:35 | 3.4111 | 577 | 0 | 0 |
| L11 | Right rack, rear, top; in line with Unit B discharge | Air, storage | 0.47 | 2026-05-06 10:10 | 5.19 | 2026-05-05 15:15 | 3.1692 | 577 | 43 | 0 |
| L12 | Right rack, rear, bottom | Air, storage | 1.81 | 2026-05-06 04:20 | 4.73 | 2026-05-05 15:20 | 3.1765 | 577 | 0 | 0 |
| L13 | Island, top | Air, storage | 2.31 | 2026-05-06 12:40 | 5.84 | 2026-05-05 17:35 | 3.7196 | 577 | 0 | 0 |
| L14 | Island, bottom | Air, storage | 2.18 | 2026-05-06 02:00 | 5.01 | 2026-05-05 17:35 | 3.4144 | 577 | 0 | 0 |
| L15 | Unit A return grille (reference only) | Reference | 1.96 | 2026-05-06 20:05 | 5.2 | 2026-05-05 15:15 | 3.4442 | 577 | no limit | no limit |
| L16 | Unit B return grille (reference only) | Reference | 1.93 | 2026-05-06 10:50 | 5.12 | 2026-05-05 15:15 | 3.4127 | 577 | no limit | no limit |
| P1 | Simulated product, left rack front top, next to L01 | Product | 3.15 | 2026-05-06 08:40 | 5.11 | 2026-05-05 17:40 | 4.0459 | 577 | 0 | 0 |
| P2 | Simulated product, island middle, next to TT-01 | Product | 2.87 | 2026-05-06 08:35 | 4.56 | 2026-05-05 15:20 | 3.6711 | 577 | 0 | 0 |
| P3 | Simulated product, right rack rear top, next to L11 | Product | 2.04 | 2026-05-06 12:05 | 4.34 | 2026-05-05 15:25 | 3.2275 | 577 | 0 | 0 |
| P4 | Simulated product, left rack rear bottom, next to L06 | Product | 2.56 | 2026-05-06 07:30 | 4 | 2026-05-07 06:45 | 3.2422 | 577 | 0 | 0 |
| Warmest and coldest storage locations (L01-L14) |   |   |   |   |   |   |   |   |   |   |
| Measure | Position and description |   | Value, °C | Time |   |   |   |   |   |   |
| Warmest by mean | L01: Left rack, front (door end), top |   | 4.0957 | whole test |   |   |   |   |   |   |
| Warmest single reading | L01: Left rack, front (door end), top |   | 7.45 | 2026-05-05 13:40 |   |   |   |   |   |   |
| Coldest by mean | L11: Right rack, rear, top; in line with Unit B discharge |   | 3.1692 | whole test |   |   |   |   |   |   |
| Coldest single reading | L11: Right rack, rear, top; in line with Unit B discharge |   | 0.47 | 2026-05-06 10:10 |   |   |   |   |   |   |
| Highest mean minus lowest mean | Storage air, L01-L14. AC-5 limit 2.00 |   | 0.9264 | °C |   |   |   |   |   |   |
| The same readings split by lead unit |   |   |   |   |   |   |   |   |   |   |
| Position | Description |   | A lead: min | A lead: mean | A lead: max | B lead: min | B lead: mean | B lead: max | Below 1.00, A lead | Below 1.00, B lead |
| L01 | Left rack, front (door end), top |   | 3.76 | 4.689 | 7.45 | 2.62 | 3.5002 | 6.81 | 0 | 0 |
| L02 | Left rack, front (door end), bottom |   | 3.29 | 4.1687 | 5.9 | 2.27 | 3.0124 | 5.16 | 0 | 0 |
| L03 | Left rack, middle, top |   | 3.45 | 4.3729 | 5.72 | 2.43 | 3.2752 | 5.04 | 0 | 0 |
| L04 | Left rack, middle, bottom |   | 3.2 | 4.0153 | 4.96 | 2.26 | 2.9049 | 4.32 | 0 | 0 |
| L05 | Left rack, rear, top; in line with Unit A discharge |   | 2.41 | 3.8408 | 5.55 | 2.08 | 2.9257 | 4.66 | 0 | 0 |
| L06 | Left rack, rear, bottom |   | 3 | 3.7717 | 4.83 | 2.07 | 2.6926 | 4.1 | 0 | 0 |
| L07 | Right rack, front, top |   | 3.71 | 4.568 | 6.66 | 2.48 | 3.3527 | 5.94 | 0 | 0 |
| L08 | Right rack, front, bottom |   | 3.26 | 4.1068 | 5.58 | 2.18 | 2.9361 | 4.71 | 0 | 0 |
| L09 | Right rack, middle, top |   | 3.54 | 4.3794 | 5.68 | 2.21 | 3.1142 | 5.01 | 0 | 0 |
| L10 | Right rack, middle, bottom |   | 3.18 | 4.0013 | 4.93 | 2.13 | 2.8188 | 4.25 | 0 | 0 |
| L11 | Right rack, rear, top; in line with Unit B discharge |   | 3.19 | 4.0483 | 5.19 | 0.47 | 2.2871 | 4.9 | 0 | 43 |
| L12 | Right rack, rear, bottom |   | 2.95 | 3.801 | 4.73 | 1.81 | 2.5499 | 4.15 | 0 | 0 |
| L13 | Island, top |   | 3.47 | 4.3073 | 5.84 | 2.31 | 3.1299 | 5.02 | 0 | 0 |
| L14 | Island, bottom |   | 3.17 | 3.9869 | 5.01 | 2.18 | 2.84 | 4.24 | 0 | 0 |
| L15 | Unit A return grille (reference only) |   | 3.07 | 4.0113 | 5.2 | 1.96 | 2.8751 | 4.55 | no limit | no limit |
| L16 | Unit B return grille (reference only) |   | 3.04 | 3.9788 | 5.12 | 1.93 | 2.8446 | 4.61 | no limit | no limit |
| P1 | Simulated product, left rack front top, next to L01 |   | 3.39 | 4.5945 | 5.11 | 3.15 | 3.4953 | 4.54 | 0 | 0 |
| P2 | Simulated product, island middle, next to TT-01 |   | 3.01 | 4.2164 | 4.56 | 2.87 | 3.124 | 4.23 | 0 | 0 |
| P3 | Simulated product, right rack rear top, next to L11 |   | 2.4 | 4.0402 | 4.34 | 2.04 | 2.4121 | 4.05 | 0 | 0 |
| P4 | Simulated product, left rack rear bottom, next to L06 |   | 2.64 | 3.7334 | 4 | 2.56 | 2.7494 | 3.69 | 0 | 0 |
| Readings with this lead |   |   | 289 |   |   | 288 |   |   |   |   |

**Sheet: Door T3**

| T3 door open: results for AC-6 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 05/07/2026. Door open 10:15, closed 10:25, followed to 11:30. 1 min interval. Corrected readings, °C, from 'Corrected T3-T4' rows 40 to 115. |   |   |   |   |   |   |   |   |   |
| Unit A was lead for all of T3 and lag assist did not start, so this is recovery on Unit A alone. Unit B has not been tested on recovery. |   |   |   |   |   |   |   |   |   |
| AC-6(a): recovery at each storage location |   |   |   |   |   |   |   |   |   |
| Position | Description | At door opening | Highest | Time of highest | Minutes above 6.00 | First of ten readings ≤ 6.00 | Recovery, min from closing | Limit, min | Result |
| L01 | Left rack, front (door end), top | 5.13 | 10.8 | 2026-05-07 10:26 | 20 | 2026-05-07 10:38 | 13 | 20 | Met |
| L02 | Left rack, front (door end), bottom | 4.66 | 8.12 | 2026-05-07 10:26 | 16 | 2026-05-07 10:36 | 11 | 20 | Met |
| L03 | Left rack, middle, top | 4.99 | 7.32 | 2026-05-07 10:26 | 14 | 2026-05-07 10:34 | 9 | 20 | Met |
| L04 | Left rack, middle, bottom | 4.55 | 6.01 | 2026-05-07 10:28 | 1 | 2026-05-07 10:29 | 4 | 20 | Met |
| L05 | Left rack, rear, top; in line with Unit A discharge | 4.66 | 4.98 | 2026-05-07 10:26 | 0 | 2026-05-07 10:25 | 0 | 20 | Met |
| L06 | Left rack, rear, bottom | 4.36 | 5.09 | 2026-05-07 10:28 | 0 | 2026-05-07 10:25 | 0 | 20 | Met |
| L07 | Right rack, front, top | 5.05 | 9.34 | 2026-05-07 10:26 | 19 | 2026-05-07 10:37 | 12 | 20 | Met |
| L08 | Right rack, front, bottom | 4.6 | 7.32 | 2026-05-07 10:26 | 13 | 2026-05-07 10:34 | 9 | 20 | Met |
| L09 | Right rack, middle, top | 4.91 | 7.18 | 2026-05-07 10:26 | 13 | 2026-05-07 10:34 | 9 | 20 | Met |
| L10 | Right rack, middle, bottom | 4.52 | 5.84 | 2026-05-07 10:28 | 0 | 2026-05-07 10:25 | 0 | 20 | Met |
| L11 | Right rack, rear, top; in line with Unit B discharge | 4.68 | 5.75 | 2026-05-07 10:26 | 0 | 2026-05-07 10:25 | 0 | 20 | Met |
| L12 | Right rack, rear, bottom | 4.35 | 5.27 | 2026-05-07 10:28 | 0 | 2026-05-07 10:25 | 0 | 20 | Met |
| L13 | Island, top | 4.87 | 7.64 | 2026-05-07 10:26 | 14 | 2026-05-07 10:34 | 9 | 20 | Met |
| L14 | Island, bottom | 4.5 | 6.28 | 2026-05-07 10:27 | 6 | 2026-05-07 10:31 | 6 | 20 | Met |
| Longest | L01 |   |   |   |   |   | 13 | 20 | Met |
| A recovery of 0 min means the air there was already at or below 6.00 °C when the door closed and stayed there. L04 touched 6.01 at 10:28, so its run of ten starts at 10:29. |   |   |   |   |   |   |   |   |   |
| AC-6(b): simulated product, door opening to end of test |   |   |   |   |   |   |   |   |   |
| Position | Description | At door opening | Lowest | Highest | Time of highest | Below 1.00 | Above 6.00 |   | Result |
| P1 | Simulated product, left rack front top, next to L01 | 4.8 | 4.73 | 5.92 | 2026-05-07 10:36 | 0 | 0 |   | Met |
| P2 | Simulated product, island middle, next to TT-01 | 4.41 | 4.4 | 5.12 | 2026-05-07 10:34 | 0 | 0 |   | Met |
| P3 | Simulated product, right rack rear top, next to L11 | 4.3 | 4.23 | 4.63 | 2026-05-07 10:37 | 0 | 0 |   | Met |
| P4 | Simulated product, left rack rear bottom, next to L06 | 3.93 | 3.86 | 4.24 | 2026-05-07 10:36 | 0 | 0 |   | Met |
| Lowest and highest |   |   | 3.86 | 5.92 | P1 |   |   |   | Met |
| AC-6 | MET |   |   |   |   |   |   |   |   |

**Sheet: Power T4**

| T4 power failure: results for AC-7 and AC-8 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 05/07/2026. Both breakers off 12:30, on 16:30, door taped shut. 1 min interval. Corrected readings, °C, from 'Corrected T3-T4' rows 175 to 415. |   |   |   |   |   |   |   |
| AC-7: hold time |   |   |   |   |   |   |   |
| Position | Description | At power off | After 120 min | Highest | Time of highest | First reading above 6.00 | Hold time, min |
| P1 | Simulated product, left rack front top, next to L01 | 4.66 | 5.63 | 6.21 | 2026-05-07 16:28 | 2026-05-07 15:38 | 188 |
| P2 | Simulated product, island middle, next to TT-01 | 4.3 | 5.37 | 5.93 | 2026-05-07 16:30 | not reached | more than 240 |
| P3 | Simulated product, right rack rear top, next to L11 | 4.16 | 5.21 | 5.81 | 2026-05-07 16:28 | not reached | more than 240 |
| P4 | Simulated product, left rack rear bottom, next to L06 | 3.88 | 4.61 | 5.23 | 2026-05-07 16:22 | not reached | more than 240 |
| First product above 6.00 | P1 |   |   |   |   | 2026-05-07 15:38 | 188 |
| AC-7 limit: at least |   |   |   |   |   |   | 120 |
| AC-7 |   |   |   |   |   |   | MET |
| AC-8: EMS high alarm before product exceeds 6.00 °C |   |   |   |   |   |   |   |
| Item | Detail | Value |   |   |   |   |   |
| EMS high alarm raised | First HIGH ALARM record for TT-01 after 12:30 | 2026-05-07 14:20 |   |   |   |   |   |
| TT-01 at that time, °C | EMS export | 5.5 |   |   |   |   |   |
| Highest product at that time, °C | P1-P4, same minute | 5.52 |   |   |   |   |   |
| First product above 6.00 | From the table above | 2026-05-07 15:38 |   |   |   |   |   |
| Warning time, min | Alarm to first product above 6.00 | 78 |   |   |   |   |   |
| Power off to alarm, min |   | 110 |   |   |   |   |   |
| AC-8 |   | MET |   |   |   |   |   |
| For information: after power came back |   |   |   |   |   |   |   |
| P1 highest, °C | 16:30 to end of file, 17:30 | 6.23 |   |   |   |   |   |
| P1 last reading above 6.00 | Same period | 2026-05-07 16:43 |   |   |   |   |   |
| Unit A had been lead and the room was at normal Unit A temperatures when power was removed. The last cut-out was 12:26:50. |   |   |   |   |   |   |   |

**Sheet: Charts**

- Main temperature traces
- Corrected readings. Each chart can be copied into the report. Every series reads from the corrected or raw data sheets.
- Chart 1. Grey lines are the other eleven storage locations. L11 drops below 1.00 °C at the end of every Unit B run that reaches cut-out. It never does under Unit A.
- Chart 2. Grey lines are the other eleven storage locations. The peaks above 6.00 °C are the six permitted door excursions at L01 and L07.
- Chart 3. All product stayed within limits. Every bag averaged 1.0 to 1.6 °C colder with Unit B in lead.
- Chart 4. The panel line stays about 1.2 °C above the logger at the same grille. Unit B stops when the panel shows 3.0 °C; the air is then near 2 °C and L11 is below 1.00 °C.
- Chart 5. On Unit A the panel and the logger agree, and the shelf in front of the discharge stays above 2 °C.

… (1 more rows in the original file)

(8 charts on this sheet)

**Sheet: Notes and trace**

| Notes and trace |   |   |   |
|---|---|---|---|
| Following one number from raw to result: the lowest T2 reading |   |   |   |
| Step | Where | Value | What it is |
| 1. Raw reading | Raw T2, cell L342 (line 342 of WIR-03\_T2\_loaded.csv) | 0.59 | Logger VL-2117, 05/06/2026 10:10 |
| 2. Position | Setup, row 57 | L11 | VL-2117 was at L11 |
| 3. Correction | AC-1 Calibration, cell J16 | -0.12 | Reference 4.01 minus reading 4.13, pre-study at 4 °C |
| 4. Corrected reading | Corrected T2, cell O342 | 0.47 | Step 1 plus step 3. Same row number as the raw sheet |
| 5. Location minimum | Map T2, cell D16 | 0.47 | Lowest of the 577 readings at L11 |
| 6. Coldest location | Map T2, cell D32 | 0.47 | Lowest of L01 to L14 |
| 7. Result | Summary, cell D13 | 0.47 | Compared with 1.00 °C |
| Points for QA and the report |   |   |   |
| Unit B not tested in T3 | Unit A was lead on 05/07 from 01:00, so door-open recovery was shown on Unit A only. The protocol does not ask for both units. Worth deciding before the retest whether T3 should be run on Unit B as well. |   |   |
| What to repeat | Once RA\_B is corrected, the Unit B results in T1 and T2 no longer describe the refrigerator. At the least, T1 and T2 need a full Unit B turn repeated. How much to repeat is for Validation and QA to decide. |   |   |
| EMS does not see this fault | TT-01 is on the island. It never read below 2.9 °C while L11 was at 0.47 °C, so the 1.5 °C low alarm could not have warned of it. |   |   |
| Logger VL-2107 (L04 in T1) | It showed low battery after the T1 download. The battery was changed before the 05/08 check, which it passed (largest error 0.06 °C). It is counted here as meeting AC-1. The check does not strictly cover its condition during T1. L04 plays no part in either failure. |   |   |
| Margin in T1 with Unit A | L01 reached 5.85 °C after the 04/29 21:00 defrost with the door closed. Within limits, with 0.15 °C to spare. |   |   |
| Controller clock | Still reads 1 h behind local time (left as found 04/28). Anyone reading the controller log beside EMS data needs to add 1 h. |   |   |
| No RA readings during T4 | The controller was on UPS but wrote no STATUS records between 12:30 and 16:30. The "power off" comparison rests on the one record at 16:30. |   |   |
| How the data was treated |   |   |   |
| Test windows | Start and end times from the execution log, both included: 289, 577, 76 and 241 readings. No readings are missing or repeated in any logger file. |   |   |
| Corrections | One correction per logger, from the pre-study check at 4 °C (protocol 6.2). Post-study values are used for AC-1 only. ROUND(…, 2) is used because raw readings and corrections both have two decimals; it removes computer rounding noise and changes no value. |   |   |
| Controller times | 1 h added to every controller time. Four events in the execution log confirm it (Setup). Without it, no warm excursion lines up with its door opening. |   |   |
| L04 | VL-2107 in T1, VL-2131 from T2 on, each with its own correction. |   |   |
| Warm excursion start | Taken as the first reading above 6.00 °C, as the protocol defines it. |   |   |
| Lead at 01:00 | A reading at exactly 01:00 is counted with the unit taking over. |   |   |
| AC-6 recovery | Counted from the 10:25 closing to the first of ten readings at or below 6.00 °C, read at 1 min steps. |   |   |
| AC-8 | Uses the alarm state in the EMS export, which is recorded every 5 min. |   |   |
| What is on each sheet |   |   |   |
| Summary | Result for each criterion and overall outcome |   |   |
| Cause AC-2 AC-3 | Failure, probable cause, evidence, checks at the unit |   |   |
| Excursions | 6 warm and 48 cold excursions with conditions |   |   |
| Map T1 | Empty chamber statistics, warmest and coldest |   |   |
| Map T2 | Loaded statistics, warmest and coldest, AC-5 spread |   |   |
| Door T3 | AC-6 |   |   |
| Power T4 | AC-7 and AC-8 |   |   |
| Charts | Eight charts |   |   |
| AC-1 Calibration | Corrections and post-study check |   |   |
| AC-9 EMS | TT-01 against P2 |   |   |
| Return air | Panel readings against loggers at the grilles |   |   |
| Compressor runs | Every lead compressor run in T1 and T2 |   |   |
| T3 working | Ten-consecutive test, minute by minute |   |   |
| Setup | Times, limits, clock offset, placement, lead unit |   |   |
| Corrected T1 | Corrected data |   |   |
| Corrected T2 | Corrected data |   |   |
| Corrected T3-T4 | Corrected data |   |   |
| Raw T1 | As exported |   |   |
| Raw T2 | As exported |   |   |
| Raw T3-T4 | As exported |   |   |
| Raw events | As exported, plus local time and lead unit |   |   |
| Raw EMS | As exported |   |   |

**Sheet: AC-1 Calibration**

| AC-1: post-study logger check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings from logger\_cal\_VP-2026-014.xlsx. Correction = reference minus reading at 4 °C, pre-study (04/24). Error = post-study reading (05/08) + correction minus reference. All °C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Logger | Position | Source row | Pre ref 0 | Pre read 0 | Pre ref 4 | Pre read 4 | Pre ref 8 | Pre read 8 | Correction at 4 °C | Post ref 0 | Post read 0 | Post ref 4 | Post read 4 | Post ref 8 | Post read 8 |
| VL-2103 | L01 | 6 | 0.02 | 0.1 | 4.01 | 4.13 | 8 | 8.11 | -0.12 | 0.01 | 0.19 | 4 | 4.22 | 8.02 | 8.23 |
| VL-2104 | L02 | 7 | 0.02 | -0.08 | 4.01 | 3.93 | 8 | 7.92 | 0.08 | 0.01 | -0.05 | 4 | 3.95 | 8.02 | 7.97 |
| VL-2106 | L03 | 8 | 0.02 | 0.12 | 4.01 | 4.1 | 8 | 8.08 | -0.09 | 0.01 | 0.12 | 4 | 4.08 | 8.02 | 8.1 |
| VL-2107 | L04 (T1) | 9 | 0.02 | 0.15 | 4.01 | 4.14 | 8 | 8.15 | -0.13 | 0.01 | 0.08 | 4 | 4.08 | 8.02 | 8.12 |
| VL-2109 | L05 | 10 | 0.02 | -0.2 | 4.01 | 3.8 | 8 | 7.75 | 0.21 | 0.01 | -0.16 | 4 | 3.82 | 8.02 | 7.83 |
| VL-2110 | L06 | 11 | 0.02 | -0.2 | 4.01 | 3.82 | 8 | 7.8 | 0.19 | 0.01 | -0.08 | 4 | 3.9 | 8.02 | 7.97 |
| VL-2111 | L07 | 12 | 0.02 | 0.08 | 4.01 | 4.1 | 8 | 8.1 | -0.09 | 0.01 | 0.11 | 4 | 4.14 | 8.02 | 8.18 |
| VL-2112 | L08 | 13 | 0.02 | 0.18 | 4.01 | 4.17 | 8 | 8.19 | -0.16 | 0.01 | 0.17 | 4 | 4.16 | 8.02 | 8.21 |
| VL-2114 | L09 | 14 | 0.02 | 0.12 | 4.01 | 4.12 | 8 | 8.13 | -0.11 | 0.01 | 0.11 | 4 | 4.15 | 8.02 | 8.16 |
| VL-2115 | L10 | 15 | 0.02 | 0.16 | 4.01 | 4.18 | 8 | 8.19 | -0.17 | 0.01 | 0.14 | 4 | 4.13 | 8.02 | 8.17 |
| VL-2117 | L11 | 16 | 0.02 | 0.13 | 4.01 | 4.13 | 8 | 8.13 | -0.12 | 0.01 | 0.1 | 4 | 4.11 | 8.02 | 8.11 |
| VL-2118 | L12 | 17 | 0.02 | 0.22 | 4.01 | 4.22 | 8 | 8.23 | -0.21 | 0.01 | 0.21 | 4 | 4.21 | 8.02 | 8.26 |
| VL-2119 | L13 | 18 | 0.02 | 0.11 | 4.01 | 4.12 | 8 | 8.14 | -0.11 | 0.01 | 0.11 | 4 | 4.12 | 8.02 | 8.16 |
| VL-2121 | L14 | 19 | 0.02 | 0.06 | 4.01 | 4.05 | 8 | 8.03 | -0.04 | 0.01 | 0.11 | 4 | 4.11 | 8.02 | 8.13 |
| VL-2122 | L15 | 20 | 0.02 | 0 | 4.01 | 3.97 | 8 | 7.94 | 0.04 | 0.01 | -0.03 | 4 | 3.93 | 8.02 | 7.94 |
| VL-2124 | L16 | 21 | 0.02 | 0.09 | 4.01 | 4.07 | 8 | 8.07 | -0.06 | 0.01 | 0.04 | 4 | 4.05 | 8.02 | 8.06 |
| VL-2126 | P1 | 22 | 0.02 | 0.2 | 4.01 | 4.19 | 8 | 8.19 | -0.18 | 0.01 | 0.15 | 4 | 4.16 | 8.02 | 8.21 |
| VL-2127 | P2 | 23 | 0.02 | 0.19 | 4.01 | 4.19 | 8 | 8.19 | -0.18 | 0.01 | 0.18 | 4 | 4.18 | 8.02 | 8.22 |
| VL-2128 | P3 | 24 | 0.02 | 0 | 4.01 | 3.98 | 8 | 7.98 | 0.03 | 0.01 | 0.03 | 4 | 4.02 | 8.02 | 8 |
| VL-2129 | P4 | 25 | 0.02 | 0.23 | 4.01 | 4.21 | 8 | 8.19 | -0.2 | 0.01 | 0.23 | 4 | 4.19 | 8.02 | 8.21 |
| VL-2131 | L04 (T2-T4) | 26 | 0.02 | -0.14 | 4.01 | 3.86 | 8 | 7.84 | 0.15 | 0.01 | -0.13 | 4 | 3.87 | 8.02 | 7.87 |
| VL-2132 | not used | 27 | 0.02 | -0.16 | 4.01 | 3.81 | 8 | 7.79 | 0.2 | 0.01 | -0.17 | 4 | 3.8 | 8.02 | 7.79 |
| Loggers used in the study |   | 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside ±0.30 °C |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest error, °C |   | 0.14 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Logger |   | VL-2110 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At reference point, °C |   | 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AC-1 |   | MET |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VL-2107 had its battery changed on or after 04/30 and was checked on 05/08 with the new one. The check does not show its as-found condition on the old battery. See Notes and trace. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: AC-9 EMS**

| AC-9: EMS probe TT-01 against simulated product P2, T2 |   |   |   |   |
|---|---|---|---|---|
| Both at the island middle shelf. Paired at each 5 min time. TT-01 as exported (1 decimal), P2 corrected. °C. |   |   |   |   |
| Pairs | 577 |   |   |   |
| Mean absolute difference | 0.113 |   |   |   |
| Limit | 0.5 |   |   |   |
| Largest difference | 0.25 |   |   |   |
| Mean of TT-01 minus P2 | 0.1128 |   |   |   |
| AC-9 | MET |   |   |   |
| Date and time (EDT) | TT-01 | P2 corrected | Absolute difference | Times match |
| 2026-05-05 08:00 | 4.5 | 4.42 | 0.08 | Yes |
| 2026-05-05 08:05 | 4.5 | 4.46 | 0.04 | Yes |
| 2026-05-05 08:10 | 4.5 | 4.39 | 0.11 | Yes |
| 2026-05-05 08:15 | 4.4 | 4.29 | 0.11 | Yes |
| 2026-05-05 08:20 | 4.4 | 4.22 | 0.18 | Yes |
| 2026-05-05 08:25 | 4.3 | 4.17 | 0.13 | Yes |
| 2026-05-05 08:30 | 4.3 | 4.17 | 0.13 | Yes |
| 2026-05-05 08:35 | 4.3 | 4.23 | 0.07 | Yes |
| 2026-05-05 08:40 | 4.4 | 4.26 | 0.14 | Yes |
| 2026-05-05 08:45 | 4.5 | 4.33 | 0.17 | Yes |
| 2026-05-05 08:50 | 4.5 | 4.36 | 0.14 | Yes |
| 2026-05-05 08:55 | 4.4 | 4.23 | 0.17 | Yes |
| 2026-05-05 09:00 | 4.3 | 4.24 | 0.06 | Yes |
| 2026-05-05 09:05 | 4.3 | 4.11 | 0.19 | Yes |
| 2026-05-05 09:10 | 4.3 | 4.11 | 0.19 | Yes |
| 2026-05-05 09:15 | 4.3 | 4.18 | 0.12 | Yes |
| 2026-05-05 09:20 | 4.4 | 4.25 | 0.15 | Yes |
| 2026-05-05 09:25 | 4.3 | 4.25 | 0.05 | Yes |
| 2026-05-05 09:30 | 4.3 | 4.19 | 0.11 | Yes |
| 2026-05-05 09:35 | 4.2 | 4.16 | 0.04 | Yes |
| 2026-05-05 09:40 | 4.2 | 4.09 | 0.11 | Yes |
| 2026-05-05 09:45 | 4.2 | 4.07 | 0.13 | Yes |
| 2026-05-05 09:50 | 4.2 | 4.1 | 0.1 | Yes |
| 2026-05-05 09:55 | 4.3 | 4.12 | 0.18 | Yes |
| 2026-05-05 10:00 | 4.4 | 4.23 | 0.17 | Yes |
| 2026-05-05 10:05 | 4.3 | 4.31 | 0.01 | Yes |
| 2026-05-05 10:10 | 4.4 | 4.26 | 0.14 | Yes |
| 2026-05-05 10:15 | 4.4 | 4.2 | 0.2 | Yes |
| 2026-05-05 10:20 | 4.2 | 4.07 | 0.13 | Yes |
| 2026-05-05 10:25 | 4.1 | 4.12 | 0.02 | Yes |
| 2026-05-05 10:30 | 4.2 | 4.09 | 0.11 | Yes |
| 2026-05-05 10:35 | 4.2 | 4.16 | 0.04 | Yes |
| 2026-05-05 10:40 | 4.3 | 4.19 | 0.11 | Yes |
| 2026-05-05 10:45 | 4.4 | 4.27 | 0.13 | Yes |
| 2026-05-05 10:50 | 4.3 | 4.29 | 0.01 | Yes |
| 2026-05-05 10:55 | 4.3 | 4.24 | 0.06 | Yes |
| 2026-05-05 11:00 | 4.3 | 4.15 | 0.15 | Yes |
| 2026-05-05 11:05 | 4.2 | 4.12 | 0.08 | Yes |
| 2026-05-05 11:10 | 4.2 | 4.12 | 0.08 | Yes |
| 2026-05-05 11:15 | 4.2 | 4.12 | 0.08 | Yes |
| 2026-05-05 11:20 | 4.3 | 4.15 | 0.15 | Yes |
| 2026-05-05 11:25 | 4.3 | 4.18 | 0.12 | Yes |
| 2026-05-05 11:30 | 4.4 | 4.19 | 0.21 | Yes |
| 2026-05-05 11:35 | 4.4 | 4.26 | 0.14 | Yes |
| 2026-05-05 11:40 | 4.4 | 4.35 | 0.05 | Yes |
| 2026-05-05 11:45 | 4.5 | 4.35 | 0.15 | Yes |
| 2026-05-05 11:50 | 4.4 | 4.36 | 0.04 | Yes |
| 2026-05-05 11:55 | 4.4 | 4.27 | 0.13 | Yes |
| 2026-05-05 12:00 | 4.3 | 4.28 | 0.02 | Yes |
| 2026-05-05 12:05 | 4.3 | 4.17 | 0.13 | Yes |
| 2026-05-05 12:10 | 4.3 | 4.16 | 0.14 | Yes |

… (526 more rows in the original file)

**Sheet: Return air**

| Controller return-air readings against the calibrated loggers at the grilles |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every half-hour STATUS record in T1 and T2, paired with the logger reading at the same minute. L15 and L16 sit within 5 cm of the controller sensors. |   |   |   |   |   |   |   |   |   |   |   |
| Average difference, °C |   | Pairs |   | RA\_A minus L15 | RA\_B minus L16 | RA\_B minus RA\_A | L16 minus L15 |   |   |   |   |
| All pairs |   | 146 |   | 0.013 | 1.1657 | 1.1219 | -0.0308 |   |   |   |   |
| Unit A lead (Unit B idle) |   | 79 |   | 0.0096 | 1.1647 | 1.1241 | -0.031 |   |   |   |   |
| Unit B lead (Unit A idle) |   | 67 |   | 0.017 | 1.1669 | 1.1194 | -0.0304 |   |   |   |   |
| Lowest single difference |   |   |   | -0.22 | 0.82 |   |   |   |   |   |   |
| Highest single difference |   |   |   | 0.21 | 1.35 |   |   |   |   |   |   |
| Slope, panel against logger |   |   |   | 1.0015 | 1.002 |   |   |   |   |   |   |
| T4, 16:30: after 4 h with both units and fans off |   |   |   | 0.13 | 1.37 | 1.2 | -0.04 |   |   |   |   |
| A slope near 1.00 means the error is the same size cold and warm: a fixed offset, not a scale error. Single pairs scatter because the panel and loggers respond at slightly different speeds. |   |   |   |   |   |   |   |   |   |   |   |
| Paired records |   |   |   |   |   |   |   |   |   |   |   |
| Test | Time (EDT) | Event row | Lead | RA\_A panel | L15 logger | RA\_A minus L15 | RA\_B panel | L16 logger | RA\_B minus L16 | RA\_B minus RA\_A | L16 minus L15 |
| T1 | 2026-04-29 10:00 | 26 | A | 3.9 | 3.8 | 0.1 | 5 | 3.76 | 1.24 | 1.1 | -0.04 |
| T1 | 2026-04-29 10:30 | 28 | A | 3.2 | 3.33 | -0.13 | 4.3 | 3.3 | 1 | 1.1 | -0.03 |
| T1 | 2026-04-29 11:00 | 30 | A | 4.7 | 4.55 | 0.15 | 5.8 | 4.49 | 1.31 | 1.1 | -0.06 |
| T1 | 2026-04-29 11:30 | 33 | A | 4 | 3.88 | 0.12 | 5.1 | 3.84 | 1.26 | 1.1 | -0.04 |
| T1 | 2026-04-29 12:00 | 36 | A | 3.1 | 3.12 | -0.02 | 4.2 | 3.12 | 1.08 | 1.1 | 0 |
| T1 | 2026-04-29 12:30 | 38 | A | 4.6 | 4.61 | -0.01 | 5.7 | 4.57 | 1.13 | 1.1 | -0.04 |
| T1 | 2026-04-29 13:00 | 40 | A | 4.2 | 4.13 | 0.07 | 5.3 | 4.08 | 1.22 | 1.1 | -0.05 |
| T1 | 2026-04-29 13:30 | 43 | A | 3.4 | 3.31 | 0.09 | 4.5 | 3.31 | 1.19 | 1.1 | 0 |
| T1 | 2026-04-29 14:00 | 45 | A | 4.2 | 4.37 | -0.17 | 5.4 | 4.31 | 1.09 | 1.2 | -0.06 |
| T1 | 2026-04-29 14:30 | 47 | A | 4.3 | 4.18 | 0.12 | 5.4 | 4.18 | 1.22 | 1.1 | 0 |
| T1 | 2026-04-29 15:00 | 51 | A | 3.4 | 3.26 | 0.14 | 4.5 | 3.22 | 1.28 | 1.1 | -0.04 |
| T1 | 2026-04-29 15:30 | 54 | A | 3.4 | 3.51 | -0.11 | 4.5 | 3.5 | 1 | 1.1 | -0.01 |
| T1 | 2026-04-29 16:00 | 56 | A | 4.5 | 4.51 | -0.01 | 5.7 | 4.44 | 1.26 | 1.2 | -0.07 |
| T1 | 2026-04-29 16:30 | 59 | A | 3.7 | 3.67 | 0.03 | 4.9 | 3.61 | 1.29 | 1.2 | -0.06 |
| T1 | 2026-04-29 17:00 | 61 | A | 3.4 | 3.47 | -0.07 | 4.5 | 3.44 | 1.06 | 1.1 | -0.03 |
| T1 | 2026-04-29 17:30 | 63 | A | 4.6 | 4.46 | 0.14 | 5.7 | 4.48 | 1.22 | 1.1 | 0.02 |
| T1 | 2026-04-29 18:00 | 66 | A | 3.9 | 3.86 | 0.04 | 5.1 | 3.79 | 1.31 | 1.2 | -0.07 |
| T1 | 2026-04-29 18:30 | 69 | A | 3.1 | 3.17 | -0.07 | 4.2 | 3.17 | 1.03 | 1.1 | 0 |
| T1 | 2026-04-29 19:00 | 71 | A | 4.7 | 4.66 | 0.04 | 5.8 | 4.61 | 1.19 | 1.1 | -0.05 |
| T1 | 2026-04-29 19:30 | 73 | A | 4.2 | 3.99 | 0.21 | 5.3 | 4.03 | 1.27 | 1.1 | 0.04 |
| T1 | 2026-04-29 20:00 | 76 | A | 3.2 | 3.17 | 0.03 | 4.4 | 3.12 | 1.28 | 1.2 | -0.05 |
| T1 | 2026-04-29 20:30 | 78 | A | 4.6 | 4.66 | -0.06 | 5.7 | 4.59 | 1.11 | 1.1 | -0.07 |
| T1 | 2026-04-29 21:00 | 81 | A | 4.1 | 4.05 | 0.05 | 5.2 | 4.01 | 1.19 | 1.1 | -0.04 |
| T1 | 2026-04-29 21:30 | 84 | A | 3.9 | 3.99 | -0.09 | 5 | 3.95 | 1.05 | 1.1 | -0.04 |
| T1 | 2026-04-29 22:00 | 86 | A | 4.4 | 4.33 | 0.07 | 5.6 | 4.33 | 1.27 | 1.2 | 0 |
| T1 | 2026-04-29 22:30 | 89 | A | 3.7 | 3.65 | 0.05 | 4.9 | 3.58 | 1.32 | 1.2 | -0.07 |
| T1 | 2026-04-29 23:00 | 91 | A | 3.4 | 3.52 | -0.12 | 4.5 | 3.45 | 1.05 | 1.1 | -0.07 |
| T1 | 2026-04-29 23:30 | 93 | A | 4.6 | 4.53 | 0.07 | 5.7 | 4.49 | 1.21 | 1.1 | -0.04 |
| T1 | 2026-04-30 | 96 | A | 4 | 3.82 | 0.18 | 5.1 | 3.82 | 1.28 | 1.1 | 0 |
| T1 | 2026-04-30 00:30 | 98 | A | 3.2 | 3.33 | -0.13 | 4.3 | 3.25 | 1.05 | 1.1 | -0.08 |
| T1 | 2026-04-30 01:00 | 102 | B | 4.6 | 4.59 | 0.01 | 5.8 | 4.51 | 1.29 | 1.2 | -0.08 |
| T1 | 2026-04-30 01:30 | 104 | B | 2.5 | 2.39 | 0.11 | 3.6 | 2.29 | 1.31 | 1.1 | -0.1 |
| T1 | 2026-04-30 02:00 | 106 | B | 2.1 | 2.17 | -0.07 | 3.2 | 2.15 | 1.05 | 1.1 | -0.02 |
| T1 | 2026-04-30 02:30 | 109 | B | 3 | 3 | 0 | 4.1 | 3.02 | 1.08 | 1.1 | 0.02 |
| T1 | 2026-04-30 03:00 | 112 | B | 3.4 | 3.35 | 0.05 | 4.5 | 3.3 | 1.2 | 1.1 | -0.05 |
| T1 | 2026-04-30 03:30 | 115 | B | 3 | 3.1 | -0.1 | 4.1 | 3.09 | 1.01 | 1.1 | -0.01 |
| T1 | 2026-04-30 04:00 | 117 | B | 3.4 | 3.26 | 0.14 | 4.5 | 3.24 | 1.26 | 1.1 | -0.02 |
| T1 | 2026-04-30 04:30 | 120 | B | 2.7 | 2.51 | 0.19 | 3.8 | 2.49 | 1.31 | 1.1 | -0.02 |
| T1 | 2026-04-30 05:00 | 122 | B | 2.1 | 2.25 | -0.15 | 3.2 | 2.19 | 1.01 | 1.1 | -0.06 |
| T1 | 2026-04-30 05:30 | 125 | B | 3.4 | 3.41 | -0.01 | 4.5 | 3.52 | 0.98 | 1.1 | 0.11 |
| T1 | 2026-04-30 06:00 | 127 | B | 3.1 | 2.99 | 0.11 | 4.2 | 3 | 1.2 | 1.1 | 0.01 |
| T1 | 2026-04-30 06:30 | 130 | B | 2.3 | 2.22 | 0.08 | 3.4 | 2.17 | 1.23 | 1.1 | -0.05 |
| T1 | 2026-04-30 07:00 | 132 | B | 2.6 | 2.71 | -0.11 | 3.7 | 2.68 | 1.02 | 1.1 | -0.03 |
| T1 | 2026-04-30 07:30 | 134 | B | 3.5 | 3.38 | 0.12 | 4.6 | 3.38 | 1.22 | 1.1 | 0 |
| T1 | 2026-04-30 08:00 | 137 | B | 2.8 | 2.73 | 0.07 | 3.9 | 2.71 | 1.19 | 1.1 | -0.02 |
| T1 | 2026-04-30 08:30 | 140 | B | 2.1 | 2.01 | 0.09 | 3.2 | 1.97 | 1.23 | 1.1 | -0.04 |
| T1 | 2026-04-30 09:00 | 144 | B | 2.9 | 3.01 | -0.11 | 4.1 | 3.02 | 1.08 | 1.2 | 0.01 |

… (99 more rows in the original file)

… (11 more sheets in the original file: Compressor runs, T3 working, Setup, Corrected T1, Corrected T2, Corrected T3-T4, Raw T1, Raw T2, Raw T3-T4, Raw events, Raw EMS)
