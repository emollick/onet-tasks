# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LTR-26-0417\_Lab\_Test\_Report.docx

[Open the file](output/LTR-26-0417_Lab_Test_Report.docx) · Word document, 437 KB

| **Report no.**       | LTR-26-0417              | **Report date**  | 11/12/2026                        |
|----------------------|--------------------------|------------------|-----------------------------------|
| **Test request**     | TR-26-0417               | **Procedure**    | ETP-118 Rev D                     |
| **Part no. and rev** | 22-4170-03 Rev C         | **Program**      | B67 medium-duty diesel, 6.7 L     |
| **Part name**        | Water pump assembly      | **Requested by** | Nadia Kelley, Product Engineering |
| **Test dates**       | 09/03/2026 to 11/06/2026 | **Build lots**   | 26-231, 26-238                    |

#### 1. Result

**Does not meet TR-26-0417.** The request needs all six pumps inside every limit, and two are not. **DV-0214** completed 1,000.3 h but lost 6.2, 6.5 and 7.0 % of its head at 2000, 3000 and 4000 rpm (limit 5.0 %) and 3.6, 3.9 and 4.4 points of efficiency (limit 3.0). **DV-0211** was removed at 611.7 h with a leak rate of 0.305 g/h (limit 0.10) and 52.2 g total weep (limit 40). DV-0203, DV-0205, DV-0207 and DV-0216 met every requirement over 1,000.3 h. All six met the baseline requirements.

#### 2. Samples and test

Six pumps, three from each build lot, each compared with its own baseline. Lot 26-231: DV-0203, DV-0205, DV-0207. Lot 26-238: DV-0211, DV-0214, DV-0216. Five completed 1,000.3 h on DUR-4. DV-0211 was pulled at the 611.7 h stop on 10/12/2026 under ETP-118 5.3 and post-tested as removed on 10/14/2026 (2.2).

Performance was run on WPS-2 at 2000, 3000 and 4000 rpm, eight flows per speed from 25 to 145 % of rated and three 10 s scans per point, with 50/50 coolant at 90 °C and 100 kPa(g) at the inlet. Every scan used was inside the ETP-118 Table 1 tolerances. Durability ran the ETP-118 section 5 cycle, with weep bottles weighed at 24.2 h and then about every 100 h. All instruments were in calibration through the last run.

#### 3. Results

Each cell gives the value and its result against the limit. Head, power and efficiency are read at rated flow from the second-order fits, corrected to set speed and to coolant density at 90 °C. Unrounded values were compared with the limits. Means cover the five full-hours pumps only and have no limit of their own.

**Table 1. Baseline requirements, new pumps**

[TABLE]

**Table 2. After durability: head loss and efficiency loss from own baseline**

[TABLE]

**Table 3. After durability: leakage and bearing, and pump result**

[TABLE]

**DV-0211.** Its leak rate was 0.042 g/h in the interval to 398.0 h, 0.077 to 505.3 h and 0.305 to 611.7 h. Its other after-durability results are inside the limits at 611.7 h and do not stand for 1,000 h.

**DV-0216** came closest to the limits of the four that met them: 2.8 points efficiency loss at 4000 rpm against 3.0, 4.1 % head loss at 4000 rpm against 5.0, and 0.13 mm end play against 0.15.

**By lot,** all three pumps from 26-231 met every limit. One of three from 26-238 did.

**Table 4. Head and efficiency at rated flow, baseline to after durability**

[TABLE]

After-durability values for DV-0211 are at 611.7 h in all tables. Head against flow for each pump is plotted in Figure 1, attached.

#### 4. Void data and deviations

**Readings not used: 4 of 867 scans.** They stay in the raw data, marked void.

• **DV-0207 baseline, 4000 rpm, point 8, scans 1 to 3 (run 26-1189).** Makeup valve left shut and loop pressure fell. Inlet pressure averaged 31.6 kPa(g) against 100 ± 5. The loop was topped up and held 10 min, and the repeat, 8R, is used.

• **DV-0216 post, 3000 rpm, point 4, scan 2 (run 26-1390).** Flow meter signal dropped to zero. The connector was reseated. The point is the average of scans 1 and 3, both 254.3 L/min.

**Departures and conditions to note**

• **DV-0205 baseline, 3000 rpm, point 1 (run 26-1185).** The DAQ was restarted and the point retaken before export. The first reading is not in the export and the retake carries no R suffix, which departs from ETP-118 4.4. The retake is used.

• **Spindle tare.** The WPS-2 spindle bearing was replaced on 10/28/2026, after the DV-0211 post test and before the other five. Tares were 0.181 to 0.264 N·m before and 0.247 to 0.352 N·m after. Each run is reduced with its own tare.

• **Coolant.** The refractometer read 51 % glycol on 11/04/2026, against 50 % for the earlier runs. ETP-118 Table 2 density (50/50) is used without correction. We estimate the effect at about 0.1 point of head loss on the five November pumps and none on efficiency loss. No result changes.

• **Other log remarks, no readings affected.** DUR-4 drive belt retensioned at 302.4 h and coolant topped up 0.4 L at 801.2 h. Steady weep at the DV-0211 seal drain from the start of its post test. DV-0214 post, 4000 rpm, point 5 held 5 min longer before its scans.

#### 5. Records

Reduction workbook: TR-26-0417_Reduction_Workbook.xlsx. Raw data: WPS2_TR26-0417_baseline.csv, WPS2_TR26-0417_post-durability.csv and TR26-0417_stand_log.xlsx. All six pumps are held in the lab cage, rack C2, pending teardown.

|                 | **Name**           | **Signature** | **Date** |
|-----------------|--------------------|---------------|----------|
| **Prepared by** | Kevin Espinoza     |               |          |
| **Reviewed by** | Danielle Stewart   |               |          |
| **Approved by** | Vincent Montgomery |               |          |

**Figure 1. Corrected head against corrected flow, baseline and after durability.** Markers are the measured points, lines the second-order fits, vertical ticks rated flow. Head loss is at rated flow; red is over the 5.0 % limit.

(picture: Six plots, one per pump, of corrected head against corrected flow at 2000, 3000 and 4000 rpm, baseline and after durability. DV-0214 shows the largest drop.)

## TR-26-0417\_Reduction\_Workbook.xlsx

[Open the file](output/TR-26-0417_Reduction_Workbook.xlsx) · Excel workbook, 314 KB

**Sheet: Results**

| TR-26-0417  B67 water pump DV, pump 22-4170-03 Rev C: results against every limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reduced to ETP-118 Rev D sections 6 and 8. Report LTR-26-0417. Results compare unrounded values with the limits; displayed digits follow ETP-118 8.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test request result | DOES NOT MEET the test request: 4 of 6 pumps meet every requirement |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Limit | DV-0203 |   | DV-0205 |   | DV-0207 |   | DV-0211 |   | DV-0214 |   | DV-0216 |   | Mean, full-hours pumps |
| Build lot |   | 26-231 |   | 26-231 |   | 26-231 |   | 26-238 |   | 26-238 |   | 26-238 |   |   |
| Hours completed |   | 1000.3 |   | 1000.3 |   | 1000.3 |   | 611.7 |   | 1000.3 |   | 1000.3 |   |   |
| In full-hours means (1 = yes) |   | 1 |   | 1 |   | 1 |   | 0 |   | 1 |   | 1 |   | 5 |
| Baseline requirements, TR-26-0417 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Head at rated, 2000 rpm, m | 5.4 | 5.766 | Pass | 5.6675 | Pass | 5.7195 | Pass | 5.637 | Pass | 5.6791 | Pass | 5.7304 | Pass | 5.7125 |
| Head at rated, 3000 rpm, m | 12.2 | 12.9709 | Pass | 12.7729 | Pass | 12.8651 | Pass | 12.6603 | Pass | 12.7949 | Pass | 12.8799 | Pass | 12.8567 |
| Head at rated, 4000 rpm, m | 21.6 | 23.054 | Pass | 22.696 | Pass | 22.882 | Pass | 22.4933 | Pass | 22.7346 | Pass | 22.9378 | Pass | 22.8609 |
| Shaft power at rated, 2000 rpm, kW | 0.4 | 0.3709 | Pass | 0.3678 | Pass | 0.3717 | Pass | 0.3678 | Pass | 0.3698 | Pass | 0.3696 | Pass | 0.37 |
| Shaft power at rated, 3000 rpm, kW | 1.25 | 1.1548 | Pass | 1.1416 | Pass | 1.1595 | Pass | 1.1452 | Pass | 1.1518 | Pass | 1.1493 | Pass | 1.1514 |
| Shaft power at rated, 4000 rpm, kW | 2.9 | 2.655 | Pass | 2.6248 | Pass | 2.6661 | Pass | 2.6293 | Pass | 2.6474 | Pass | 2.638 | Pass | 2.6462 |
| After-durability limits, ETP-118 Table 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Head loss, 2000 rpm, % | 5 | 1.7725 | Pass | 2.4207 | Pass | 3.3795 | Pass | 1.6294 | Pass | 6.166 | FAIL | 3.6923 | Pass | 3.4862 |
| Head loss, 3000 rpm, % | 5 | 1.6411 | Pass | 2.7578 | Pass | 3.3248 | Pass | 1.6007 | Pass | 6.4683 | FAIL | 3.7578 | Pass | 3.5899 |
| Head loss, 4000 rpm, % | 5 | 1.996 | Pass | 2.7386 | Pass | 3.6285 | Pass | 1.57 | Pass | 6.9613 | FAIL | 4.1157 | Pass | 3.888 |
| Efficiency loss, 2000 rpm, points | 3 | 1.2157 | Pass | 1.4461 | Pass | 2.2773 | Pass | 1.1566 | Pass | 3.6074 | FAIL | 2.0859 | Pass | 2.1265 |
| Efficiency loss, 3000 rpm, points | 3 | 1.1703 | Pass | 1.7107 | Pass | 2.2209 | Pass | 1.2134 | Pass | 3.9474 | FAIL | 2.3066 | Pass | 2.2712 |
| Efficiency loss, 4000 rpm, points | 3 | 1.4224 | Pass | 1.7996 | Pass | 2.4757 | Pass | 1.243 | Pass | 4.3586 | FAIL | 2.7616 | Pass | 2.5636 |
| Leak rate, highest after 24 h, g/h | 0.1 | 0.0174 | Pass | 0.0254 | Pass | 0.0167 | Pass | 0.3047 | FAIL | 0.0374 | Pass | 0.0298 | Pass | 0.0253 |
| Total weep, g | 40 | 15.71 | Pass | 22 | Pass | 13.73 | Pass | 52.16 | FAIL | 30.86 | Pass | 23.95 | Pass | 21.25 |
| Bearing end play, after, mm | 0.15 | 0.09 | Pass | 0.08 | Pass | 0.1 | Pass | 0.12 | Pass | 0.09 | Pass | 0.13 | Pass | 0.098 |
| Hub face runout (TIR), after, mm | 0.2 | 0.07 | Pass | 0.09 | Pass | 0.07 | Pass | 0.11 | Pass | 0.1 | Pass | 0.08 | Pass | 0.082 |
| Pump result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits not met, of 16 |   | 0 |   | 0 |   | 0 |   | 2 |   | 6 |   | 0 |   |   |
| Baseline requirements |   | Meets |   | Meets |   | Meets |   | Meets |   | Meets |   | Meets |   |   |
| After-durability limits |   | Meets |   | Meets |   | Meets |   | Not met |   | Not met |   | Meets |   |   |
| Pump result |   | MEETS |   | MEETS |   | MEETS |   | NOT MET |   | NOT MET |   | MEETS |   |   |
| Pumps meeting every requirement | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DV-0211 was removed at the 611.7 h stop for leak rate (ETP-118 5.3) and post-tested as removed. Its after-durability results are at 611.7 h, not 1,000 h, and it is left out of the means (2.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The limits apply to every pump. The means are for information and carry no pass or fail. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs | constants, density table, limits, samples |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RunLog | run log with spindle tares |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raw\_Baseline, Raw\_Post | both WPS-2 exports, row for line, with Use flag |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Voids | readings left out, and data checks |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Points | measured and corrected values, 288 points |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fits | second-order fits and rated-flow values |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Losses | head and efficiency loss, group means |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weep, Bearing | leak rate, total weep, end play, runout |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plots, PlotData | Hc against Qc for each pump |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue text = entered or imported value. Black text = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: constants, limits and samples |   |   |   |   |
|---|---|---|---|---|
| Blue = entered from the source named beside it. Black = formula. Change an input here and every result follows. |   |   |   |   |
| Stand WPS-2 and constants |   |   |   |   |
| Quantity | Value | Unit | Source |   |
| Inlet spool bore at pressure tap | 52.5 | mm | Stand log, Stand WPS-2 B5 |   |
| Outlet spool bore at pressure tap | 40.9 | mm | Stand log, Stand WPS-2 B6 |   |
| Outlet tap height above inlet tap, z2 - z1 | 215 | mm | Stand log, Stand WPS-2 B7 |   |
| Gravity, g | 9.807 | m/s² | ETP-118 6.3 |   |
| Inlet bore area | 0.0022 | m² | calculated |   |
| Outlet bore area | 0.0013 | m² | calculated |   |
| Tap height difference | 0.215 | m | calculated |   |
| Density at 90 °C, ρ90 | 1036 | kg/m³ | Table 2 below |   |
| Density of 50/50 coolant, ETP-118 Table 2 |   |   |   |   |
| Temperature, °C | Density, kg/m³ |   |   |   |
| 80 | 1043 |   |   |   |
| 85 | 1039.5 |   |   |   |
| 90 | 1036 |   |   |   |
| 95 | 1032.5 |   |   |   |
| 100 | 1029 |   |   |   |
| Rated points and baseline requirements, TR-26-0417 (drawing 22-4170-03 note 14) |   |   |   |   |
| Set speed, rpm | Rated flow, L/min | Head, m, minimum | Shaft power, kW, maximum |   |
| 2000 | 200 | 5.4 | 0.4 |   |
| 3000 | 300 | 12.2 | 1.25 |   |
| 4000 | 400 | 21.6 | 2.9 |   |
| After-durability limits, ETP-118 Table 3 |   |   |   |   |
| Quantity | Maximum | Unit |   |   |
| Head loss at rated flow | 5 | % |   |   |
| Efficiency loss at rated flow | 3 | points |   |   |
| Leak rate, any interval after the 24 h reading | 0.1 | g/h |   |   |
| Total weep | 40 | g |   |   |
| Bearing end play, after | 0.15 | mm |   |   |
| Hub face runout (TIR), after | 0.2 | mm |   |   |
| Test condition tolerances, ETP-118 Table 1 |   |   |   |   |
| Quantity | Set value | Tolerance, ± | Unit |   |
| Pump speed | per request | 1 | % |   |
| Flow | per 4.2 | 3 | % |   |
| Coolant temperature at inlet | 90 | 2 | °C |   |
| Inlet pressure, gauge | 100 | 5 | kPa |   |
| Samples, stand log sheet Samples |   |   |   |   |
| Sample | Build lot | Hours completed | In full-hours means? (1 = yes) | Status in stand log |
| DV-0203 | 26-231 | 1000.3 | 1 | Completed |
| DV-0205 | 26-231 | 1000.3 | 1 | Completed |
| DV-0207 | 26-231 | 1000.3 | 1 | Completed |
| DV-0211 | 26-238 | 611.7 | 0 | Pulled at 611.7 h stop, seal weep over limit (KR). Station blanked off. Post test run as removed. |
| DV-0214 | 26-238 | 1000.3 | 1 | Completed |
| DV-0216 | 26-238 | 1000.3 | 1 | Completed |
| Full hours = 1,000 h (ETP-118 5.1). ETP-118 2.2 leaves a pump removed early out of the full-hours group means. |   |   |   |   |

**Sheet: RunLog**

| WPS-2 run log, copied from the stand log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Spindle tare in column H is the value used for every point of that run (ETP-118 4.3, 6.4). |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | Sample | Condition | Hours on pump | Set speed, rpm | Spindle tare, N.m | Room, °C | Oper. | Remarks |
| 26-1181 | 2026-09-08 | 08:20 | DV-0203 | Baseline | 0 | 2000 | 0.182 | 21.4 | KR | First run on new coolant fill. |
| 26-1182 | 2026-09-08 | 09:10 | DV-0203 | Baseline | 0 | 3000 | 0.216 | 21.7 | KR |   |
| 26-1183 | 2026-09-08 | 09:58 | DV-0203 | Baseline | 0 | 4000 | 0.257 | 22 | KR |   |
| 26-1184 | 2026-09-08 | 12:35 | DV-0205 | Baseline | 0 | 2000 | 0.184 | 21.7 | KR |   |
| 26-1185 | 2026-09-08 | 13:24 | DV-0205 | Baseline | 0 | 3000 | 0.219 | 22 | KR | Restarted DAQ after pt 1, pt 1 retaken before export. |
| 26-1186 | 2026-09-08 | 14:18 | DV-0205 | Baseline | 0 | 4000 | 0.259 | 22.3 | KR |   |
| 26-1187 | 2026-09-09 | 07:55 | DV-0207 | Baseline | 0 | 2000 | 0.181 | 22 | KR |   |
| 26-1188 | 2026-09-09 | 08:49 | DV-0207 | Baseline | 0 | 3000 | 0.215 | 22.3 | KR |   |
| 26-1189 | 2026-09-09 | 09:39 | DV-0207 | Baseline | 0 | 4000 | 0.255 | 22.6 | KR | Pt 8 void. Makeup valve left shut, loop pressure fell away and P\_IN was down near 30 kPa. Topped up, held 10 min, repeated as 8R. Use 8R. |
| 26-1190 | 2026-09-09 | 12:20 | DV-0211 | Baseline | 0 | 2000 | 0.183 | 22.3 | KR |   |
| 26-1191 | 2026-09-09 | 13:14 | DV-0211 | Baseline | 0 | 3000 | 0.218 | 22.6 | KR |   |
| 26-1192 | 2026-09-09 | 14:06 | DV-0211 | Baseline | 0 | 4000 | 0.26 | 22.9 | KR |   |
| 26-1193 | 2026-09-10 | 08:10 | DV-0214 | Baseline | 0 | 2000 | 0.185 | 22.6 | KA |   |
| 26-1194 | 2026-09-10 | 09:04 | DV-0214 | Baseline | 0 | 3000 | 0.22 | 22.9 | KA |   |
| 26-1195 | 2026-09-10 | 09:59 | DV-0214 | Baseline | 0 | 4000 | 0.261 | 23.2 | KA |   |
| 26-1196 | 2026-09-10 | 12:45 | DV-0216 | Baseline | 0 | 2000 | 0.182 | 22.9 | KA |   |
| 26-1197 | 2026-09-10 | 13:34 | DV-0216 | Baseline | 0 | 3000 | 0.217 | 23.2 | KA |   |
| 26-1198 | 2026-09-10 | 14:26 | DV-0216 | Baseline | 0 | 4000 | 0.258 | 23.5 | KA |   |
| 26-1304 | 2026-10-14 | 09:05 | DV-0211 | Post | 611.7 | 2000 | 0.186 | 20.8 | KR | Steady weep at seal drain from start of run. |
| 26-1305 | 2026-10-14 | 10:00 | DV-0211 | Post | 611.7 | 3000 | 0.222 | 21.1 | KR |   |
| 26-1306 | 2026-10-14 | 10:56 | DV-0211 | Post | 611.7 | 4000 | 0.264 | 21.4 | KR |   |
| 26-1377 | 2026-11-04 | 08:15 | DV-0203 | Post | 1000.3 | 2000 | 0.253 | 20.2 | KA | Tares up from October. Spindle bearing replaced 10/28, ran in 4 h before tare. |
| 26-1378 | 2026-11-04 | 09:04 | DV-0203 | Post | 1000.3 | 3000 | 0.301 | 20.5 | KA |   |
| 26-1379 | 2026-11-04 | 09:58 | DV-0203 | Post | 1000.3 | 4000 | 0.352 | 20.8 | KA |   |
| 26-1380 | 2026-11-04 | 12:30 | DV-0205 | Post | 1000.3 | 2000 | 0.251 | 20.4 | KA |   |
| 26-1381 | 2026-11-04 | 13:23 | DV-0205 | Post | 1000.3 | 3000 | 0.298 | 20.7 | KA |   |
| 26-1382 | 2026-11-04 | 14:13 | DV-0205 | Post | 1000.3 | 4000 | 0.349 | 21 | KA |   |
| 26-1383 | 2026-11-05 | 08:05 | DV-0207 | Post | 1000.3 | 2000 | 0.249 | 20.6 | KR |   |
| 26-1384 | 2026-11-05 | 08:57 | DV-0207 | Post | 1000.3 | 3000 | 0.297 | 20.9 | KR |   |
| 26-1385 | 2026-11-05 | 09:49 | DV-0207 | Post | 1000.3 | 4000 | 0.347 | 21.2 | KR |   |
| 26-1386 | 2026-11-05 | 12:25 | DV-0214 | Post | 1000.3 | 2000 | 0.248 | 20.8 | KR |   |
| 26-1387 | 2026-11-05 | 13:19 | DV-0214 | Post | 1000.3 | 3000 | 0.295 | 21.1 | KR |   |
| 26-1388 | 2026-11-05 | 14:08 | DV-0214 | Post | 1000.3 | 4000 | 0.345 | 21.4 | KR | Pt 5 held 5 min longer before the scans, reading steady. |
| 26-1389 | 2026-11-06 | 08:30 | DV-0216 | Post | 1000.3 | 2000 | 0.247 | 21 | KR |   |
| 26-1390 | 2026-11-06 | 09:25 | DV-0216 | Post | 1000.3 | 3000 | 0.294 | 21.3 | KR | Pt 4 scan 2 void, flow meter signal dropped to zero. Connector reseated on FM-206. Scans 1 and 3 good. |
| 26-1391 | 2026-11-06 | 10:17 | DV-0216 | Post | 1000.3 | 4000 | 0.344 | 21.6 | KR |   |
| Tare read at set speed, spindle coupled to blank hub, stand warm, before each run.   KR = K. Rose   KA = K. Alvarez |   |   |   |   |   |   |   |   |   |   |

**Sheet: Raw\_Baseline**

| Stand | WPS-2 Water pump performance |   |   |   |   |   | Row numbers match the line numbers in the CSV export. Columns A to N are the export unchanged. O and P are formulas. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test request | TR-26-0417 |   |   |   |   |   | Use = 0 where the scan is on the Voids sheet (shaded). |   |   |   |   |   |   |   |   |
| Export | BASELINE PERFORMANCE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported | 09/10/2026 16:02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s average, 3 scans per point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Note | TQ\_IND is indicated torque at the spindle meter, tare not removed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | SAMPLE | TIMESTAMP | N\_SET | PT | SCAN | Q\_SET | N | Q | P\_IN | P\_OUT | T\_IN | TQ\_IND | STATUS | Use | Within Table 1 |
|   |   |   | rpm |   |   | L/min | rpm | L/min | kPa(g) | kPa(g) | degC | N.m |   | 1 / 0 | this scan |
| 26-1181 | DV-0203 | 2026-09-08 08:26 | 2000 | 1 | 1 | 50 | 2003.9 | 49.9 | 99.06 | 166.71 | 89.19 | 1.339 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:26 | 2000 | 1 | 2 | 50 | 2006.4 | 49.9 | 99.22 | 167.09 | 89.26 | 1.345 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:26 | 2000 | 1 | 3 | 50 | 2005.5 | 49.9 | 99.71 | 167.49 | 89.12 | 1.341 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:30 | 2000 | 2 | 1 | 100 | 2001.1 | 100.6 | 102.13 | 167.3 | 90.43 | 1.561 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:30 | 2000 | 2 | 2 | 100 | 2001 | 100.7 | 99.25 | 164.4 | 90.35 | 1.56 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:30 | 2000 | 2 | 3 | 100 | 1999.9 | 100.7 | 99.54 | 164.63 | 90.29 | 1.558 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:34 | 2000 | 3 | 1 | 140 | 2002.7 | 140.3 | 98.99 | 161.15 | 89.42 | 1.728 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:34 | 2000 | 3 | 2 | 140 | 2003 | 139.9 | 100.2 | 162.35 | 89.4 | 1.729 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:35 | 2000 | 3 | 3 | 140 | 2002.3 | 139.9 | 99.77 | 161.94 | 89.44 | 1.729 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:38 | 2000 | 4 | 1 | 170 | 2004.6 | 169.2 | 100.56 | 159.46 | 89.86 | 1.844 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:38 | 2000 | 4 | 2 | 170 | 2004 | 169.5 | 99.9 | 158.7 | 90 | 1.846 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:39 | 2000 | 4 | 3 | 170 | 2004 | 169.3 | 98.82 | 157.62 | 89.86 | 1.84 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:43 | 2000 | 5 | 1 | 200 | 2004.1 | 199.7 | 99.67 | 153.99 | 90.13 | 1.958 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:43 | 2000 | 5 | 2 | 200 | 2004.7 | 200.5 | 99.46 | 153.87 | 90.08 | 1.961 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:43 | 2000 | 5 | 3 | 200 | 2004.2 | 201 | 100.4 | 154.75 | 90.15 | 1.962 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:47 | 2000 | 6 | 1 | 230 | 2002.5 | 230.6 | 98.77 | 148.45 | 90.34 | 2.063 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:47 | 2000 | 6 | 2 | 230 | 2002.7 | 229.3 | 100.02 | 149.62 | 90.35 | 2.064 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:47 | 2000 | 6 | 3 | 230 | 2003.1 | 229.9 | 99.31 | 149.08 | 90.39 | 2.062 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:51 | 2000 | 7 | 1 | 260 | 2004 | 259.1 | 100.62 | 144.75 | 89.86 | 2.165 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:51 | 2000 | 7 | 2 | 260 | 2003.7 | 258.8 | 99.93 | 144.04 | 89.91 | 2.164 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:51 | 2000 | 7 | 3 | 260 | 2004.3 | 258.7 | 100.04 | 144.21 | 89.84 | 2.164 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:55 | 2000 | 8 | 1 | 290 | 2002.8 | 287.7 | 99.57 | 137.57 | 89.75 | 2.237 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:56 | 2000 | 8 | 2 | 290 | 2003.4 | 288.7 | 99.67 | 137.61 | 89.69 | 2.235 | OK | 1 | yes |
| 26-1181 | DV-0203 | 2026-09-08 08:56 | 2000 | 8 | 3 | 290 | 2003.8 | 288.7 | 100.33 | 138.31 | 89.7 | 2.237 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:16 | 3000 | 1 | 1 | 75 | 3004 | 75 | 100.88 | 255.86 | 89.43 | 2.524 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:16 | 3000 | 1 | 2 | 75 | 3004.6 | 75 | 99.66 | 254.55 | 89.42 | 2.527 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:16 | 3000 | 1 | 3 | 75 | 3004.8 | 74.9 | 99.01 | 254.06 | 89.49 | 2.525 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:20 | 3000 | 2 | 1 | 150 | 3007.8 | 147.5 | 97.68 | 247.69 | 89.84 | 3.005 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:20 | 3000 | 2 | 2 | 150 | 3007.2 | 148.3 | 98.59 | 248.46 | 89.74 | 3.001 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:20 | 3000 | 2 | 3 | 150 | 3007 | 148.2 | 99.71 | 249.61 | 89.82 | 3.001 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:24 | 3000 | 3 | 1 | 210 | 3011.1 | 209.1 | 99.71 | 242.73 | 89.78 | 3.39 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:24 | 3000 | 3 | 2 | 210 | 3009.2 | 209.1 | 99.39 | 242.28 | 89.79 | 3.38 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:25 | 3000 | 3 | 3 | 210 | 3009.8 | 209.2 | 100.2 | 243.17 | 89.84 | 3.388 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:29 | 3000 | 4 | 1 | 255 | 3009.7 | 254.6 | 100.12 | 235.83 | 88.94 | 3.659 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:29 | 3000 | 4 | 2 | 255 | 3010.4 | 254.4 | 99.91 | 235.69 | 88.93 | 3.664 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:29 | 3000 | 4 | 3 | 255 | 3006.9 | 253.3 | 99.85 | 235.34 | 88.8 | 3.655 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:33 | 3000 | 5 | 1 | 300 | 3007.7 | 299.1 | 100.37 | 226.2 | 89.02 | 3.903 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:34 | 3000 | 5 | 2 | 300 | 3009.6 | 299.6 | 99.95 | 225.7 | 89.17 | 3.912 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:34 | 3000 | 5 | 3 | 300 | 3009.5 | 299.3 | 100.61 | 226.56 | 89.08 | 3.905 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:38 | 3000 | 6 | 1 | 345 | 3004 | 340.2 | 100.21 | 215.93 | 89.56 | 4.122 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:38 | 3000 | 6 | 2 | 345 | 3006.2 | 341.9 | 100.51 | 216.22 | 89.52 | 4.123 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:38 | 3000 | 6 | 3 | 345 | 3004 | 340.7 | 101.12 | 216.72 | 89.52 | 4.122 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:42 | 3000 | 7 | 1 | 390 | 2999.4 | 389.4 | 99.65 | 200.77 | 89.43 | 4.356 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:42 | 3000 | 7 | 2 | 390 | 3000.8 | 390.1 | 99.35 | 200.49 | 89.54 | 4.366 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:42 | 3000 | 7 | 3 | 390 | 3001.1 | 390.4 | 99.91 | 201.15 | 89.39 | 4.366 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:47 | 3000 | 8 | 1 | 435 | 3006.6 | 435.2 | 99.87 | 187.12 | 89.77 | 4.578 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:47 | 3000 | 8 | 2 | 435 | 3007.4 | 435 | 99.82 | 187.14 | 89.75 | 4.571 | OK | 1 | yes |
| 26-1182 | DV-0203 | 2026-09-08 09:47 | 3000 | 8 | 3 | 435 | 3007.7 | 436 | 99.93 | 187.34 | 89.8 | 4.578 | OK | 1 | yes |
| 26-1183 | DV-0203 | 2026-09-08 10:04 | 4000 | 1 | 1 | 100 | 4002.2 | 100 | 99.17 | 376.26 | 89.46 | 4.139 | OK | 1 | yes |
| 26-1183 | DV-0203 | 2026-09-08 10:04 | 4000 | 1 | 2 | 100 | 3999.7 | 99.7 | 99.51 | 375.88 | 89.64 | 4.139 | OK | 1 | yes |
| 26-1183 | DV-0203 | 2026-09-08 10:04 | 4000 | 1 | 3 | 100 | 4002.2 | 99.6 | 98.86 | 375.43 | 89.46 | 4.141 | OK | 1 | yes |
| 26-1183 | DV-0203 | 2026-09-08 10:08 | 4000 | 2 | 1 | 200 | 4010.4 | 200 | 100.56 | 370 | 89.57 | 5.031 | OK | 1 | yes |

… (383 more rows in the original file)

**Sheet: Raw\_Post**

| Stand | WPS-2 Water pump performance |   |   |   |   |   | Row numbers match the line numbers in the CSV export. Columns A to N are the export unchanged. O and P are formulas. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test request | TR-26-0417 |   |   |   |   |   | Use = 0 where the scan is on the Voids sheet (shaded). |   |   |   |   |   |   |   |   |
| Export | POST-DURABILITY PERFORMANCE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported | 11/06/2026 12:11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s average, 3 scans per point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Note | TQ\_IND is indicated torque at the spindle meter, tare not removed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | SAMPLE | TIMESTAMP | N\_SET | PT | SCAN | Q\_SET | N | Q | P\_IN | P\_OUT | T\_IN | TQ\_IND | STATUS | Use | Within Table 1 |
|   |   |   | rpm |   |   | L/min | rpm | L/min | kPa(g) | kPa(g) | degC | N.m |   | 1 / 0 | this scan |
| 26-1304 | DV-0211 | 2026-10-14 09:11 | 2000 | 1 | 1 | 50 | 1984.2 | 49.9 | 99.33 | 163.62 | 90.05 | 1.33 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:11 | 2000 | 1 | 2 | 50 | 1984.1 | 50 | 100.37 | 164.6 | 90.12 | 1.333 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:11 | 2000 | 1 | 3 | 50 | 1984.1 | 50 | 100.67 | 164.9 | 90.14 | 1.331 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:15 | 2000 | 2 | 1 | 100 | 1988.9 | 99.8 | 99.95 | 162.15 | 89.36 | 1.547 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:15 | 2000 | 2 | 2 | 100 | 1989.5 | 100.1 | 99.84 | 161.94 | 89.43 | 1.547 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:15 | 2000 | 2 | 3 | 100 | 1989.6 | 99.9 | 100.02 | 162.18 | 89.39 | 1.548 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:19 | 2000 | 3 | 1 | 140 | 1987.4 | 139.8 | 98.54 | 157.06 | 90.61 | 1.711 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:19 | 2000 | 3 | 2 | 140 | 1986.8 | 139.6 | 98.72 | 157.17 | 90.47 | 1.711 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:19 | 2000 | 3 | 3 | 140 | 1987.5 | 140.1 | 100.75 | 159.14 | 90.6 | 1.716 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:23 | 2000 | 4 | 1 | 170 | 1986.3 | 168.5 | 99.65 | 155.12 | 90.58 | 1.815 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:23 | 2000 | 4 | 2 | 170 | 1985.8 | 168.6 | 99.76 | 155.13 | 90.59 | 1.817 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:23 | 2000 | 4 | 3 | 170 | 1984.9 | 169.2 | 101.47 | 156.81 | 90.62 | 1.815 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:28 | 2000 | 5 | 1 | 200 | 1984.9 | 199.9 | 99.79 | 150.82 | 89.9 | 1.937 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:28 | 2000 | 5 | 2 | 200 | 1984.5 | 199.7 | 100.04 | 151.09 | 89.9 | 1.929 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:28 | 2000 | 5 | 3 | 200 | 1985 | 199.4 | 99.09 | 150.14 | 89.89 | 1.931 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:32 | 2000 | 6 | 1 | 230 | 1990.1 | 230.4 | 100.39 | 146.88 | 91.36 | 2.043 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:32 | 2000 | 6 | 2 | 230 | 1988.9 | 230.3 | 100.95 | 147.5 | 91.33 | 2.043 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:32 | 2000 | 6 | 3 | 230 | 1989.5 | 230.4 | 100.61 | 147.1 | 91.23 | 2.043 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:36 | 2000 | 7 | 1 | 260 | 1988.2 | 257.3 | 99.12 | 140.51 | 89.95 | 2.133 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:36 | 2000 | 7 | 2 | 260 | 1987.3 | 258.1 | 99.79 | 141.12 | 90 | 2.126 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:37 | 2000 | 7 | 3 | 260 | 1988.9 | 257.4 | 99.22 | 140.64 | 90.04 | 2.133 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:41 | 2000 | 8 | 1 | 290 | 1986.2 | 290.9 | 100.26 | 134.84 | 91.33 | 2.219 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:41 | 2000 | 8 | 2 | 290 | 1987.3 | 290.8 | 101.02 | 135.68 | 91.26 | 2.228 | OK | 1 | yes |
| 26-1304 | DV-0211 | 2026-10-14 09:41 | 2000 | 8 | 3 | 290 | 1986 | 290.2 | 100.55 | 135.19 | 91.3 | 2.219 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:06 | 3000 | 1 | 1 | 75 | 2982.7 | 74.3 | 99.88 | 247.77 | 90.06 | 2.478 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:06 | 3000 | 1 | 2 | 75 | 2982.7 | 74.3 | 100.96 | 248.66 | 90.07 | 2.482 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:06 | 3000 | 1 | 3 | 75 | 2983.3 | 74.6 | 100.31 | 248.24 | 90.11 | 2.478 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:10 | 3000 | 2 | 1 | 150 | 2986 | 148.6 | 98.94 | 241.58 | 89.69 | 2.979 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:10 | 3000 | 2 | 2 | 150 | 2984.8 | 148.5 | 100.41 | 242.97 | 89.75 | 2.973 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:10 | 3000 | 2 | 3 | 150 | 2985.9 | 148.2 | 101.1 | 243.62 | 89.82 | 2.978 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:14 | 3000 | 3 | 1 | 210 | 2979.8 | 208.8 | 101.08 | 235.77 | 89.74 | 3.34 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:14 | 3000 | 3 | 2 | 210 | 2979 | 208.6 | 99.81 | 234.23 | 89.71 | 3.348 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:14 | 3000 | 3 | 3 | 210 | 2979.8 | 208.9 | 99.91 | 234.54 | 89.76 | 3.348 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:18 | 3000 | 4 | 1 | 255 | 2984.1 | 254.5 | 100.24 | 227.13 | 89.92 | 3.61 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:18 | 3000 | 4 | 2 | 255 | 2981 | 254.7 | 99.72 | 226.35 | 90.04 | 3.6 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:18 | 3000 | 4 | 3 | 255 | 2983.4 | 254.8 | 100.04 | 226.75 | 89.99 | 3.607 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:23 | 3000 | 5 | 1 | 300 | 2985.1 | 303.5 | 100.43 | 217.79 | 90.09 | 3.888 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:23 | 3000 | 5 | 2 | 300 | 2985.5 | 303.4 | 99.48 | 216.99 | 90.11 | 3.886 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:23 | 3000 | 5 | 3 | 300 | 2982.6 | 303 | 99.7 | 217.03 | 90.05 | 3.871 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:27 | 3000 | 6 | 1 | 345 | 2978.7 | 341.9 | 100.76 | 208.33 | 90.32 | 4.059 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:27 | 3000 | 6 | 2 | 345 | 2978.9 | 342 | 99.79 | 207.33 | 90.39 | 4.055 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:27 | 3000 | 6 | 3 | 345 | 2978.4 | 343.1 | 100.45 | 207.83 | 90.52 | 4.053 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:32 | 3000 | 7 | 1 | 390 | 2981.8 | 388.1 | 99.79 | 195.47 | 90.04 | 4.281 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:32 | 3000 | 7 | 2 | 390 | 2983.5 | 386.4 | 99.05 | 194.9 | 90.11 | 4.287 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:32 | 3000 | 7 | 3 | 390 | 2980.1 | 388.4 | 99.46 | 194.86 | 90.05 | 4.274 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:36 | 3000 | 8 | 1 | 435 | 2974.9 | 432.4 | 102.38 | 183.4 | 89.92 | 4.476 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:36 | 3000 | 8 | 2 | 435 | 2976.2 | 432.9 | 99.73 | 180.87 | 89.88 | 4.481 | OK | 1 | yes |
| 26-1305 | DV-0211 | 2026-10-14 10:37 | 3000 | 8 | 3 | 435 | 2976.6 | 434.1 | 100.31 | 181.48 | 89.86 | 4.483 | OK | 1 | yes |
| 26-1306 | DV-0211 | 2026-10-14 11:02 | 4000 | 1 | 1 | 100 | 3985.4 | 100 | 99.32 | 363.77 | 89.76 | 4.11 | OK | 1 | yes |
| 26-1306 | DV-0211 | 2026-10-14 11:02 | 4000 | 1 | 2 | 100 | 3987.5 | 100.3 | 98.17 | 363.12 | 89.74 | 4.115 | OK | 1 | yes |
| 26-1306 | DV-0211 | 2026-10-14 11:02 | 4000 | 1 | 3 | 100 | 3983.5 | 100.2 | 100.71 | 365.56 | 89.74 | 4.104 | OK | 1 | yes |
| 26-1306 | DV-0211 | 2026-10-14 11:06 | 4000 | 2 | 1 | 200 | 3979.8 | 200.8 | 101.71 | 355.64 | 90 | 4.985 | OK | 1 | yes |

… (380 more rows in the original file)

**Sheet: Voids**

| Readings left out, and data checks |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each void scan in the run log is listed here. The Use column in the raw sheets looks up this list. Void readings stay in the raw sheets. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Sample | Condition | Set speed | Pt | Scan | N, rpm | Q, L/min | P\_IN, kPa | TQ\_IND, N.m | Stand status | Reason, from the run log | What was used instead |
| 26-1189 | DV-0207 | Baseline | 4000 | 8 | 1 | 4001.4 | 581.4 | 31.25 | 7.32 | PIN-LO | Makeup valve left shut, loop pressure fell away, P\_IN near 30 kPa (KR). | Repeated point 8R, scans 1 to 3 |
| 26-1189 | DV-0207 | Baseline | 4000 | 8 | 2 | 4005.5 | 581.1 | 32.04 | 7.32 | PIN-LO | Makeup valve left shut, loop pressure fell away, P\_IN near 30 kPa (KR). | Repeated point 8R, scans 1 to 3 |
| 26-1189 | DV-0207 | Baseline | 4000 | 8 | 3 | 4003.2 | 581.3 | 31.64 | 7.316 | PIN-LO | Makeup valve left shut, loop pressure fell away, P\_IN near 30 kPa (KR). | Repeated point 8R, scans 1 to 3 |
| 26-1390 | DV-0216 | Post | 3000 | 4 | 2 | 2981.4 | 0 | 99.65 | 3.679 | FM-LO | Flow meter signal dropped to zero, connector reseated on FM-206 (KR). | Average of scans 1 and 3 |
| Also logged: run 26-1185 (DV-0205 baseline, 3000 rpm). DAQ restarted after pt 1 and pt 1 retaken before export. The first reading is not in the export and the retake is not marked R. The retake is used. |   |   |   |   |   |   |   |   |   |   |   |   |
| Data checks |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   |   |   | Value | Expected | OK? |   |   |   |   |   |
| Scans in both exports |   |   |   |   | 867 | 867 | OK |   |   |   |   |   |
| Scans left out |   |   |   |   | 4 | 4 | OK |   |   |   |   |   |
| Scans used in Points |   |   |   |   | 863 | 863 | OK |   |   |   |   |   |
| Scans where Use disagrees with the stand status |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |
| Used scans outside Table 1 |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |
| Point averages outside Table 1 |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |
| Points reduced |   |   |   |   | 288 | 288 | OK |   |   |   |   |   |
| Fits with other than eight points |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |
| Runs whose sample differs from the run log |   |   |   |   | 0 | 0 | OK |   |   |   |   |   |
| Lowest R² of the 72 fits |   |   |   |   | 0.9998 |   |   |   |   |   |   |   |

**Sheet: Points**

| Measured and corrected values for every point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row averages the three raw scans named in column G, using only scans with Use = 1, then reduces from the averages. To trace a point, follow the row left to right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Run | Condition | Set speed ns | Pt | Q set | Raw rows | Scans used | N | Q | P\_IN | P\_OUT | T\_IN | TQ\_IND | Within Table 1 | Tare |
|   |   |   | rpm |   | L/min | sheet:rows |   | rpm | L/min | kPa(g) | kPa(g) | °C | N.m |   | N.m |
|   |   |   |   |   | ETP 4.2 |   | ETP 6.1 | ETP 6.1 | ETP 6.1 | ETP 6.1 | ETP 6.1 | ETP 6.1 | ETP 6.1 | ETP 4.1 | ETP 6.4 |
| DV-0203 | 26-1181 | Baseline | 2000 | 1 | 50 | Raw\_Baseline:10-12 | 3 | 2005.27 | 49.9 | 99.33 | 167.097 | 89.19 | 1.3417 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 2 | 100 | Raw\_Baseline:13-15 | 3 | 2000.67 | 100.667 | 100.307 | 165.443 | 90.3567 | 1.5597 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 3 | 140 | Raw\_Baseline:16-18 | 3 | 2002.67 | 140.033 | 99.6533 | 161.813 | 89.42 | 1.7287 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 4 | 170 | Raw\_Baseline:19-21 | 3 | 2004.2 | 169.333 | 99.76 | 158.593 | 89.9067 | 1.8433 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 5 | 200 | Raw\_Baseline:22-24 | 3 | 2004.33 | 200.4 | 99.8433 | 154.203 | 90.12 | 1.9603 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 6 | 230 | Raw\_Baseline:25-27 | 3 | 2002.77 | 229.933 | 99.3667 | 149.05 | 90.36 | 2.063 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 7 | 260 | Raw\_Baseline:28-30 | 3 | 2004 | 258.867 | 100.197 | 144.333 | 89.87 | 2.1643 | yes | 0.182 |
| DV-0203 | 26-1181 | Baseline | 2000 | 8 | 290 | Raw\_Baseline:31-33 | 3 | 2003.33 | 288.367 | 99.8567 | 137.83 | 89.7133 | 2.2363 | yes | 0.182 |
| DV-0203 | 26-1182 | Baseline | 3000 | 1 | 75 | Raw\_Baseline:34-36 | 3 | 3004.47 | 74.9667 | 99.85 | 254.823 | 89.4467 | 2.5253 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 2 | 150 | Raw\_Baseline:37-39 | 3 | 3007.33 | 148 | 98.66 | 248.587 | 89.8 | 3.0023 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 3 | 210 | Raw\_Baseline:40-42 | 3 | 3010.03 | 209.133 | 99.7667 | 242.727 | 89.8033 | 3.386 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 4 | 255 | Raw\_Baseline:43-45 | 3 | 3009 | 254.1 | 99.96 | 235.62 | 88.89 | 3.6593 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 5 | 300 | Raw\_Baseline:46-48 | 3 | 3008.93 | 299.333 | 100.31 | 226.153 | 89.09 | 3.9067 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 6 | 345 | Raw\_Baseline:49-51 | 3 | 3004.73 | 340.933 | 100.613 | 216.29 | 89.5333 | 4.1223 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 7 | 390 | Raw\_Baseline:52-54 | 3 | 3000.43 | 389.967 | 99.6367 | 200.803 | 89.4533 | 4.3627 | yes | 0.216 |
| DV-0203 | 26-1182 | Baseline | 3000 | 8 | 435 | Raw\_Baseline:55-57 | 3 | 3007.23 | 435.4 | 99.8733 | 187.2 | 89.7733 | 4.5757 | yes | 0.216 |
| DV-0203 | 26-1183 | Baseline | 4000 | 1 | 100 | Raw\_Baseline:58-60 | 3 | 4001.37 | 99.7667 | 99.18 | 375.857 | 89.52 | 4.1397 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 2 | 200 | Raw\_Baseline:61-63 | 3 | 4010.27 | 199.7 | 100.147 | 369.42 | 89.5633 | 5.0363 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 3 | 280 | Raw\_Baseline:64-66 | 3 | 4003.93 | 280.6 | 100.45 | 354.507 | 89.8233 | 5.709 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 4 | 340 | Raw\_Baseline:67-69 | 3 | 4008.53 | 340.267 | 100.543 | 342.283 | 89.3333 | 6.179 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 5 | 400 | Raw\_Baseline:70-72 | 3 | 4008.37 | 402.667 | 100.813 | 324.497 | 90.17 | 6.646 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 6 | 460 | Raw\_Baseline:73-75 | 3 | 4007.8 | 460.633 | 100.29 | 305.473 | 89.5933 | 7.0213 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 7 | 520 | Raw\_Baseline:76-78 | 3 | 4006.6 | 518.533 | 99.3233 | 281.853 | 89.8567 | 7.4103 | yes | 0.257 |
| DV-0203 | 26-1183 | Baseline | 4000 | 8 | 580 | Raw\_Baseline:79-81 | 3 | 4008.13 | 581.3 | 99.6267 | 256.42 | 89.6333 | 7.7727 | yes | 0.257 |
| DV-0203 | 26-1377 | Post | 2000 | 1 | 50 | Raw\_Post:82-84 | 3 | 1986.03 | 49.6333 | 100.413 | 165.903 | 90.2867 | 1.4007 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 2 | 100 | Raw\_Post:85-87 | 3 | 1985.87 | 99.7333 | 100.097 | 163.213 | 90.45 | 1.623 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 3 | 140 | Raw\_Post:88-90 | 3 | 1987.33 | 139.967 | 99.88 | 159.713 | 89.79 | 1.79 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 4 | 170 | Raw\_Post:91-93 | 3 | 1988.63 | 170.533 | 99.5633 | 156.107 | 90.55 | 1.9083 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 5 | 200 | Raw\_Post:94-96 | 3 | 1985.6 | 199.9 | 100.18 | 152.46 | 89.59 | 2.0173 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 6 | 230 | Raw\_Post:97-99 | 3 | 1986.33 | 229.533 | 99.8533 | 147.303 | 89.83 | 2.1153 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 7 | 260 | Raw\_Post:100-102 | 3 | 1988.03 | 257.9 | 100.1 | 142.567 | 90.06 | 2.2067 | yes | 0.253 |
| DV-0203 | 26-1377 | Post | 2000 | 8 | 290 | Raw\_Post:103-105 | 3 | 1988.77 | 291.6 | 100.297 | 135.833 | 89.82 | 2.316 | yes | 0.253 |
| DV-0203 | 26-1378 | Post | 3000 | 1 | 75 | Raw\_Post:106-108 | 3 | 2980.07 | 75.2333 | 99.4467 | 250.23 | 90.6333 | 2.583 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 2 | 150 | Raw\_Post:109-111 | 3 | 2979.87 | 148.867 | 99.7667 | 245.32 | 89.96 | 3.073 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 3 | 210 | Raw\_Post:112-114 | 3 | 2984.97 | 211.3 | 99.1333 | 237.047 | 89.3733 | 3.461 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 4 | 255 | Raw\_Post:115-117 | 3 | 2981.7 | 257.267 | 99.5467 | 229.1 | 90.1867 | 3.7243 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 5 | 300 | Raw\_Post:118-120 | 3 | 2979.33 | 299.567 | 100.103 | 220.693 | 90.4133 | 3.953 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 6 | 345 | Raw\_Post:121-123 | 3 | 2983.43 | 344.333 | 100.11 | 210.313 | 90.0133 | 4.1883 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 7 | 390 | Raw\_Post:124-126 | 3 | 2978.63 | 392.4 | 98.61 | 194.903 | 90.3333 | 4.408 | yes | 0.301 |
| DV-0203 | 26-1378 | Post | 3000 | 8 | 435 | Raw\_Post:127-129 | 3 | 2978.17 | 435.9 | 100.39 | 183.027 | 90.49 | 4.6003 | yes | 0.301 |
| DV-0203 | 26-1379 | Post | 4000 | 1 | 100 | Raw\_Post:130-132 | 3 | 3972.63 | 99.9667 | 99.9167 | 369.06 | 90.3433 | 4.2073 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 2 | 200 | Raw\_Post:133-135 | 3 | 3972.3 | 200.133 | 99.1433 | 357.65 | 90.4067 | 5.0893 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 3 | 280 | Raw\_Post:136-138 | 3 | 3974.63 | 280.5 | 99.3533 | 344.827 | 89.5633 | 5.778 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 4 | 340 | Raw\_Post:139-141 | 3 | 3974.13 | 338.467 | 100.64 | 332.683 | 90.4433 | 6.1967 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 5 | 400 | Raw\_Post:142-144 | 3 | 3971 | 401.2 | 101.373 | 316.27 | 90.6733 | 6.6683 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 6 | 460 | Raw\_Post:145-147 | 3 | 3973.87 | 463.967 | 99.9667 | 294.933 | 89.4233 | 7.0603 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 7 | 520 | Raw\_Post:148-150 | 3 | 3976.87 | 513.367 | 99.8933 | 275.91 | 89.8567 | 7.4247 | yes | 0.352 |
| DV-0203 | 26-1379 | Post | 4000 | 8 | 580 | Raw\_Post:151-153 | 3 | 3980.2 | 581.2 | 100.727 | 249.4 | 89.5867 | 7.8333 | yes | 0.352 |
| DV-0205 | 26-1184 | Baseline | 2000 | 1 | 50 | Raw\_Baseline:82-84 | 3 | 2005.4 | 50.4 | 99.96 | 166.78 | 89.7633 | 1.3443 | yes | 0.184 |
| DV-0205 | 26-1184 | Baseline | 2000 | 2 | 100 | Raw\_Baseline:85-87 | 3 | 2006.43 | 100 | 100.163 | 164.79 | 89.77 | 1.5623 | yes | 0.184 |
| DV-0205 | 26-1184 | Baseline | 2000 | 3 | 140 | Raw\_Baseline:88-90 | 3 | 2005.37 | 139.967 | 100.047 | 161.083 | 90.4967 | 1.728 | yes | 0.184 |
| DV-0205 | 26-1184 | Baseline | 2000 | 4 | 170 | Raw\_Baseline:91-93 | 3 | 2003.23 | 168.933 | 100.073 | 157.987 | 89.5633 | 1.834 | yes | 0.184 |
| DV-0205 | 26-1184 | Baseline | 2000 | 5 | 200 | Raw\_Baseline:94-96 | 3 | 2002.53 | 199.233 | 100.357 | 153.9 | 89.21 | 1.9393 | yes | 0.184 |
| DV-0205 | 26-1184 | Baseline | 2000 | 6 | 230 | Raw\_Baseline:97-99 | 3 | 2004.6 | 229.1 | 100.237 | 149.153 | 90.3 | 2.0473 | yes | 0.184 |
| DV-0205 | 26-1184 | Baseline | 2000 | 7 | 260 | Raw\_Baseline:100-102 | 3 | 2002.13 | 259.3 | 100.09 | 143.23 | 89.27 | 2.134 | yes | 0.184 |

… (233 more rows and more columns in the original file)

**Sheet: Fits**

| Second-order least-squares fits against Qc, and values at rated flow (ETP-118 6.6, 6.7) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hc = a2 Qc² + a1 Qc + a0 and Pc = b2 Qc² + b1 Qc + b0, all eight valid points. Each fit reads the eight rows of Points named in column D. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Condition | Set speed | Points rows | Points in fit | a2 | a1 | a0 | R², head | b2 | b1 | b0 | R², power | Rated flow Q | Head H at rated | Shaft power P at rated |
|   |   | rpm |   |   | m/(L/min)² | m/(L/min) | m |   | kW/(L/min)² | kW/(L/min) | kW |   | L/min | m | kW |
| DV-0203 | Baseline | 2000 | 7-14 | 8 | -0 | 0.0018 | 6.8612 | 0.9999 | -0 | 0.0011 | 0.1899 | 0.9998 | 200 | 5.766 | 0.3709 |
| DV-0203 | Baseline | 3000 | 15-22 | 8 | -0 | 0.0027 | 15.4337 | 0.9999 | -0 | 0.0023 | 0.5552 | 0.9999 | 300 | 12.9709 | 1.1548 |
| DV-0203 | Baseline | 4000 | 23-30 | 8 | -0 | 0.0031 | 27.5378 | 0.9999 | -0 | 0.0042 | 1.216 | 0.9999 | 400 | 23.054 | 2.655 |
| DV-0203 | Post | 2000 | 31-38 | 8 | -0 | 0.0012 | 6.7965 | 1 | -0 | 0.001 | 0.1935 | 0.9999 | 200 | 5.6638 | 0.373 |
| DV-0203 | Post | 3000 | 39-46 | 8 | -0 | 0.0014 | 15.3916 | 1 | -0 | 0.0024 | 0.5548 | 1 | 300 | 12.758 | 1.1596 |
| DV-0203 | Post | 4000 | 47-54 | 8 | -0 | 0.0021 | 27.2425 | 0.9999 | -0 | 0.0042 | 1.2305 | 0.9998 | 400 | 22.5938 | 2.6665 |
| DV-0205 | Baseline | 2000 | 55-62 | 8 | -0 | 0.0014 | 6.7849 | 0.9999 | -0 | 0.001 | 0.1915 | 0.9999 | 200 | 5.6675 | 0.3678 |
| DV-0205 | Baseline | 3000 | 63-70 | 8 | -0 | 0.0024 | 15.2501 | 1 | -0 | 0.0023 | 0.546 | 1 | 300 | 12.7729 | 1.1416 |
| DV-0205 | Baseline | 4000 | 71-78 | 8 | -0 | 0.0032 | 27.0667 | 0.9999 | -0 | 0.0042 | 1.2065 | 1 | 400 | 22.696 | 2.6248 |
| DV-0205 | Post | 2000 | 79-86 | 8 | -0 | 0.0012 | 6.6382 | 0.9998 | -0 | 0.0011 | 0.1909 | 0.9999 | 200 | 5.5303 | 0.3692 |
| DV-0205 | Post | 3000 | 87-94 | 8 | -0 | 0.0013 | 15.0209 | 0.9999 | -0 | 0.0023 | 0.5468 | 1 | 300 | 12.4207 | 1.1445 |
| DV-0205 | Post | 4000 | 95-102 | 8 | -0 | 0.0024 | 26.5303 | 0.9999 | -0 | 0.0041 | 1.2159 | 1 | 400 | 22.0745 | 2.6338 |
| DV-0207 | Baseline | 2000 | 103-110 | 8 | -0 | 0.0013 | 6.8576 | 0.9999 | -0 | 0.001 | 0.1947 | 0.9999 | 200 | 5.7195 | 0.3717 |
| DV-0207 | Baseline | 3000 | 111-118 | 8 | -0 | 0.0024 | 15.3426 | 0.9999 | -0 | 0.0024 | 0.5525 | 1 | 300 | 12.8651 | 1.1595 |
| DV-0207 | Baseline | 4000 | 119-126 | 8 | -0 | 0.0031 | 27.3837 | 0.9999 | -0 | 0.0042 | 1.2172 | 1 | 400 | 22.882 | 2.6661 |
| DV-0207 | Post | 2000 | 127-134 | 8 | -0 | 0.0008 | 6.6855 | 0.9999 | -0 | 0.0011 | 0.1952 | 0.9998 | 200 | 5.5262 | 0.3756 |
| DV-0207 | Post | 3000 | 135-142 | 8 | -0 | 0.0016 | 14.988 | 0.9999 | -0 | 0.0024 | 0.553 | 0.9999 | 300 | 12.4374 | 1.1669 |
| DV-0207 | Post | 4000 | 143-150 | 8 | -0 | 0.0015 | 26.7245 | 1 | -0 | 0.0042 | 1.2368 | 0.9999 | 400 | 22.0517 | 2.6836 |
| DV-0211 | Baseline | 2000 | 151-158 | 8 | -0 | 0.0016 | 6.7302 | 0.9999 | -0 | 0.001 | 0.1911 | 1 | 200 | 5.637 | 0.3678 |
| DV-0211 | Baseline | 3000 | 159-166 | 8 | -0 | 0.0018 | 15.2149 | 0.9999 | -0 | 0.0023 | 0.545 | 1 | 300 | 12.6603 | 1.1452 |
| DV-0211 | Baseline | 4000 | 167-174 | 8 | -0 | 0.0021 | 27.0421 | 0.9998 | -0 | 0.0041 | 1.2167 | 1 | 400 | 22.4933 | 2.6293 |
| DV-0211 | Post | 2000 | 175-182 | 8 | -0 | 0.0009 | 6.6973 | 0.9999 | -0 | 0.001 | 0.1936 | 0.9999 | 200 | 5.5452 | 0.3701 |
| DV-0211 | Post | 3000 | 183-190 | 8 | -0 | 0.0011 | 15.0659 | 0.9999 | -0 | 0.0024 | 0.5474 | 0.9999 | 300 | 12.4577 | 1.1517 |
| DV-0211 | Post | 4000 | 191-198 | 8 | -0 | 0.0023 | 26.6001 | 0.9999 | -0 | 0.0041 | 1.2231 | 1 | 400 | 22.1401 | 2.6448 |
| DV-0214 | Baseline | 2000 | 199-206 | 8 | -0 | 0.0013 | 6.8121 | 1 | -0 | 0.001 | 0.1913 | 1 | 200 | 5.6791 | 0.3698 |
| DV-0214 | Baseline | 3000 | 207-214 | 8 | -0 | 0.0028 | 15.2208 | 1 | -0 | 0.0024 | 0.5469 | 1 | 300 | 12.7949 | 1.1518 |
| DV-0214 | Baseline | 4000 | 215-222 | 8 | -0 | 0.0033 | 27.0939 | 0.9999 | -0 | 0.0041 | 1.224 | 1 | 400 | 22.7346 | 2.6474 |
| DV-0214 | Post | 2000 | 223-230 | 8 | -0 | 0.0008 | 6.4681 | 0.9999 | -0 | 0.0011 | 0.1902 | 0.9998 | 200 | 5.329 | 0.3728 |
| DV-0214 | Post | 3000 | 231-238 | 8 | -0 | 0.0016 | 14.4529 | 0.9999 | -0 | 0.0024 | 0.5443 | 0.9999 | 300 | 11.9673 | 1.1583 |
| DV-0214 | Post | 4000 | 239-246 | 8 | -0 | 0.0017 | 25.6511 | 1 | -0 | 0.0042 | 1.2206 | 1 | 400 | 21.152 | 2.6626 |
| DV-0216 | Baseline | 2000 | 247-254 | 8 | -0 | 0.0015 | 6.8513 | 0.9999 | -0 | 0.0011 | 0.1908 | 1 | 200 | 5.7304 | 0.3696 |
| DV-0216 | Baseline | 3000 | 255-262 | 8 | -0 | 0.0018 | 15.4659 | 0.9999 | -0 | 0.0023 | 0.5472 | 0.9999 | 300 | 12.8799 | 1.1493 |
| DV-0216 | Baseline | 4000 | 263-270 | 8 | -0 | 0.003 | 27.4228 | 0.9999 | -0 | 0.0041 | 1.2195 | 1 | 400 | 22.9378 | 2.638 |
| DV-0216 | Post | 2000 | 271-278 | 8 | -0 | 0.001 | 6.6685 | 0.9999 | -0 | 0.001 | 0.1934 | 0.9998 | 200 | 5.5188 | 0.3707 |
| DV-0216 | Post | 3000 | 279-286 | 8 | -0 | 0.0014 | 14.9684 | 0.9999 | -0 | 0.0023 | 0.5558 | 0.9999 | 300 | 12.3959 | 1.1528 |
| DV-0216 | Post | 4000 | 287-294 | 8 | -0 | 0.0021 | 26.5216 | 1 | -0 | 0.0042 | 1.2234 | 0.9999 | 400 | 21.9937 | 2.6538 |

… (more columns in the original file)

**Sheet: Losses**

| Baseline to post-durability change at rated flow (ETP-118 6.8) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Comparisons use the unrounded values. DV-0211 was post-tested at 611.7 h and is not in the means. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Set speed | In means? | Baseline head | Baseline power | Baseline η | Post head | Post power | Post η | Head loss | Result | Efficiency loss | Result | Power change |
|   | rpm | 1 = yes | m | kW | % | m | kW | % | % | limit 5.0 | points | limit 3.0 | %, for information |
| DV-0203 | 2000 | 1 | 5.766 | 0.3709 | 52.6438 | 5.6638 | 0.373 | 51.428 | 1.7725 | Pass | 1.2157 | Pass | 0.5496 |
| DV-0203 | 3000 | 1 | 12.9709 | 1.1548 | 57.059 | 12.758 | 1.1596 | 55.8887 | 1.6411 | Pass | 1.1703 | Pass | 0.4185 |
| DV-0203 | 4000 | 1 | 23.054 | 2.655 | 58.8148 | 22.5938 | 2.6665 | 57.3924 | 1.996 | Pass | 1.4224 | Pass | 0.4329 |
| DV-0205 | 2000 | 1 | 5.6675 | 0.3678 | 52.1808 | 5.5303 | 0.3692 | 50.7347 | 2.4207 | Pass | 1.4461 | Pass | 0.3607 |
| DV-0205 | 3000 | 1 | 12.7729 | 1.1416 | 56.8409 | 12.4207 | 1.1445 | 55.1303 | 2.7578 | Pass | 1.7107 | Pass | 0.2595 |
| DV-0205 | 4000 | 1 | 22.696 | 2.6248 | 58.5677 | 22.0745 | 2.6338 | 56.7681 | 2.7386 | Pass | 1.7996 | Pass | 0.3446 |
| DV-0207 | 2000 | 1 | 5.7195 | 0.3717 | 52.1116 | 5.5262 | 0.3756 | 49.8343 | 3.3795 | Pass | 2.2773 | Pass | 1.0358 |
| DV-0207 | 3000 | 1 | 12.8651 | 1.1595 | 56.3649 | 12.4374 | 1.1669 | 54.144 | 3.3248 | Pass | 2.2209 | Pass | 0.6406 |
| DV-0207 | 4000 | 1 | 22.882 | 2.6661 | 58.1335 | 22.0517 | 2.6836 | 55.6579 | 3.6285 | Pass | 2.4757 | Pass | 0.6581 |
| DV-0211 | 2000 | 0 | 5.637 | 0.3678 | 51.9025 | 5.5452 | 0.3701 | 50.7459 | 1.6294 | Pass | 1.1566 | Pass | 0.6127 |
| DV-0211 | 3000 | 0 | 12.6603 | 1.1452 | 56.1615 | 12.4577 | 1.1517 | 54.948 | 1.6007 | Pass | 1.2134 | Pass | 0.5723 |
| DV-0211 | 4000 | 0 | 22.4933 | 2.6293 | 57.9445 | 22.1401 | 2.6448 | 56.7015 | 1.57 | Pass | 1.243 | Pass | 0.5878 |
| DV-0214 | 2000 | 1 | 5.6791 | 0.3698 | 52.017 | 5.329 | 0.3728 | 48.4095 | 6.166 | FAIL | 3.6074 | FAIL | 0.8265 |
| DV-0214 | 3000 | 1 | 12.7949 | 1.1518 | 56.432 | 11.9673 | 1.1583 | 52.4846 | 6.4683 | FAIL | 3.9474 | FAIL | 0.5664 |
| DV-0214 | 4000 | 1 | 22.7346 | 2.6474 | 58.1661 | 21.152 | 2.6626 | 53.8075 | 6.9613 | FAIL | 4.3586 | FAIL | 0.5753 |
| DV-0216 | 2000 | 1 | 5.7304 | 0.3696 | 52.5015 | 5.5188 | 0.3707 | 50.4156 | 3.6923 | Pass | 2.0859 | Pass | 0.2924 |
| DV-0216 | 3000 | 1 | 12.8799 | 1.1493 | 56.931 | 12.3959 | 1.1528 | 54.6244 | 3.7578 | Pass | 2.3066 | Pass | 0.3062 |
| DV-0216 | 4000 | 1 | 22.9378 | 2.638 | 58.8964 | 21.9937 | 2.6538 | 56.1348 | 4.1157 | Pass | 2.7616 | Pass | 0.6013 |
| Group means, full-hours pumps only (ETP-118 2.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean | 2000 | 5 | 5.7125 | 0.37 | 52.2909 | 5.5136 | 0.3722 | 50.1644 | 3.4862 |   | 2.1265 |   | 0.613 |
| Mean | 3000 | 5 | 12.8567 | 1.1514 | 56.7256 | 12.3958 | 1.1564 | 54.4544 | 3.5899 |   | 2.2712 |   | 0.4382 |
| Mean | 4000 | 5 | 22.8609 | 2.6462 | 58.5157 | 21.9732 | 2.6601 | 55.9521 | 3.888 |   | 2.5636 |   | 0.5225 |
| Column C in the mean rows is the number of pumps averaged. Loss means are the mean of the individual losses. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weep**

| Seal weep reduction (ETP-118 6.9) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bottles were emptied, dried and refitted at every stop, so the gain in an interval is gross mass less that bottle's empty mass. |   |   |   |   |   |   |   |   |   |   |   |
| Gross mass, bottle plus weep, g |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Date | Total hours | Interval, h | DV-0203 | DV-0205 | DV-0207 | DV-0211 | DV-0214 | DV-0216 | Oper. | Remarks |
| Bottle empty, g |   |   |   | 84.31 | 83.96 | 84.52 | 84.07 | 83.88 | 84.4 |   |   |
| 1 | 2026-09-15 | 24.2 | 24.2 | 85.12 | 84.96 | 85.18 | 84.91 | 84.94 | 85.37 | KR |   |
| 2 | 2026-09-18 | 100.6 | 76.4 | 85.51 | 85.55 | 85.45 | 85.52 | 85.78 | 85.73 | KA |   |
| 3 | 2026-09-23 | 199.1 | 98.5 | 85.63 | 85.73 | 85.6 | 86.42 | 86.58 | 86.38 | KR |   |
| 4 | 2026-09-28 | 302.4 | 103.3 | 85.61 | 85.92 | 85.81 | 86.95 | 86.26 | 86.31 | KR | Drive belt retensioned |
| 5 | 2026-10-02 | 398 | 95.6 | 85.76 | 85.73 | 85.64 | 88.05 | 86.76 | 86.66 | KA |   |
| 6 | 2026-10-07 | 505.3 | 107.3 | 85.79 | 86.28 | 86.03 | 92.31 | 87.12 | 86.79 | KR |   |
| 7 | 2026-10-12 | 611.7 | 106.4 | 86.08 | 86.13 | 85.94 | 116.49 | 87.1 | 87 | KR | DV-0211 pulled, see Samples |
| 8 | 2026-10-16 | 702.5 | 90.8 | 85.74 | 86.16 | 85.64 | - | 86.78 | 86.53 | KA |   |
| 9 | 2026-10-21 | 801.2 | 98.7 | 85.82 | 86.14 | 86.06 | - | 87.22 | 87.06 | KR | Coolant level topped 0.4 L |
| 10 | 2026-10-26 | 899.8 | 98.6 | 86.03 | 86.45 | 85.9 | - | 87.36 | 87.13 | KR |   |
| 11 | 2026-10-30 | 1000.3 | 100.5 | 86.03 | 86.51 | 86.2 | - | 87.64 | 87.39 | KA |   |
| Weep gained in the interval, g |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Date | Total hours | Interval, h | DV-0203 | DV-0205 | DV-0207 | DV-0211 | DV-0214 | DV-0216 |   |   |
| 1 | 2026-09-15 | 24.2 | 24.2 | 0.81 | 1 | 0.66 | 0.84 | 1.06 | 0.97 |   |   |
| 2 | 2026-09-18 | 100.6 | 76.4 | 1.2 | 1.59 | 0.93 | 1.45 | 1.9 | 1.33 |   |   |
| 3 | 2026-09-23 | 199.1 | 98.5 | 1.32 | 1.77 | 1.08 | 2.35 | 2.7 | 1.98 |   |   |
| 4 | 2026-09-28 | 302.4 | 103.3 | 1.3 | 1.96 | 1.29 | 2.88 | 2.38 | 1.91 |   |   |
| 5 | 2026-10-02 | 398 | 95.6 | 1.45 | 1.77 | 1.12 | 3.98 | 2.88 | 2.26 |   |   |
| 6 | 2026-10-07 | 505.3 | 107.3 | 1.48 | 2.32 | 1.51 | 8.24 | 3.24 | 2.39 |   |   |
| 7 | 2026-10-12 | 611.7 | 106.4 | 1.77 | 2.17 | 1.42 | 32.42 | 3.22 | 2.6 |   |   |
| 8 | 2026-10-16 | 702.5 | 90.8 | 1.43 | 2.2 | 1.12 |   | 2.9 | 2.13 |   |   |
| 9 | 2026-10-21 | 801.2 | 98.7 | 1.51 | 2.18 | 1.54 |   | 3.34 | 2.66 |   |   |
| 10 | 2026-10-26 | 899.8 | 98.6 | 1.72 | 2.49 | 1.38 |   | 3.48 | 2.73 |   |   |
| 11 | 2026-10-30 | 1000.3 | 100.5 | 1.72 | 2.55 | 1.68 |   | 3.76 | 2.99 |   |   |
| Leak rate over the interval, g/h |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Date | Total hours | Interval, h | DV-0203 | DV-0205 | DV-0207 | DV-0211 | DV-0214 | DV-0216 |   |   |
| 1 | 2026-09-15 | 24.2 | 24.2 | 0.0335 | 0.0413 | 0.0273 | 0.0347 | 0.0438 | 0.0401 | first 24 h, not compared with the rate limit |   |
| 2 | 2026-09-18 | 100.6 | 76.4 | 0.0157 | 0.0208 | 0.0122 | 0.019 | 0.0249 | 0.0174 |   |   |
| 3 | 2026-09-23 | 199.1 | 98.5 | 0.0134 | 0.018 | 0.011 | 0.0239 | 0.0274 | 0.0201 |   |   |
| 4 | 2026-09-28 | 302.4 | 103.3 | 0.0126 | 0.019 | 0.0125 | 0.0279 | 0.023 | 0.0185 |   |   |
| 5 | 2026-10-02 | 398 | 95.6 | 0.0152 | 0.0185 | 0.0117 | 0.0416 | 0.0301 | 0.0236 |   |   |
| 6 | 2026-10-07 | 505.3 | 107.3 | 0.0138 | 0.0216 | 0.0141 | 0.0768 | 0.0302 | 0.0223 |   |   |
| 7 | 2026-10-12 | 611.7 | 106.4 | 0.0166 | 0.0204 | 0.0133 | 0.3047 | 0.0303 | 0.0244 |   |   |
| 8 | 2026-10-16 | 702.5 | 90.8 | 0.0157 | 0.0242 | 0.0123 |   | 0.0319 | 0.0235 |   |   |
| 9 | 2026-10-21 | 801.2 | 98.7 | 0.0153 | 0.0221 | 0.0156 |   | 0.0338 | 0.027 |   |   |
| 10 | 2026-10-26 | 899.8 | 98.6 | 0.0174 | 0.0253 | 0.014 |   | 0.0353 | 0.0277 |   |   |
| 11 | 2026-10-30 | 1000.3 | 100.5 | 0.0171 | 0.0254 | 0.0167 |   | 0.0374 | 0.0298 |   |   |
| Result |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Limit |   |   | DV-0203 | DV-0205 | DV-0207 | DV-0211 | DV-0214 | DV-0216 |   |   |
| Highest rate after 24 h, g/h | 0.1 |   |   | 0.0174 | 0.0254 | 0.0167 | 0.3047 | 0.0374 | 0.0298 |   |   |
| At stop, h |   |   |   | 899.8 | 1000.3 | 1000.3 | 611.7 | 1000.3 | 1000.3 |   |   |
| Leak rate result |   |   |   | Pass | Pass | Pass | FAIL | Pass | Pass |   |   |
| Total weep, g | 40 |   |   | 15.71 | 22 | 13.73 | 52.16 | 30.86 | 23.95 |   |   |
| Total weep result |   |   |   | Pass | Pass | Pass | FAIL | Pass | Pass |   |   |
| Hours covered |   |   |   | 1000.3 | 1000.3 | 1000.3 | 611.7 | 1000.3 | 1000.3 |   |   |
| Total weep is rounded at the sixth decimal only to clear floating-point residue. Masses are read to 0.01 g, so nothing is lost. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bearing**

| Bearing end play and hub runout, mm |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From stand log sheet Dimensional. Only the after readings have limits. |   |   |   |   |   |   |   |   |   |   |
| Sample | End play before | End play after | Change | Result, limit 0.15 | Hub TIR before | Hub TIR after | Change | Result, limit 0.20 | Checked before | Checked after |
| DV-0203 | 0.06 | 0.09 | 0.03 | Pass | 0.05 | 0.07 | 0.02 | Pass | 2026-09-03 | 2026-11-02 |
| DV-0205 | 0.05 | 0.08 | 0.03 | Pass | 0.06 | 0.09 | 0.03 | Pass | 2026-09-03 | 2026-11-02 |
| DV-0207 | 0.06 | 0.1 | 0.04 | Pass | 0.04 | 0.07 | 0.03 | Pass | 2026-09-03 | 2026-11-02 |
| DV-0211 | 0.07 | 0.12 | 0.05 | Pass | 0.06 | 0.11 | 0.05 | Pass | 2026-09-03 | 2026-10-13 |
| DV-0214 | 0.05 | 0.09 | 0.04 | Pass | 0.07 | 0.1 | 0.03 | Pass | 2026-09-03 | 2026-11-02 |
| DV-0216 | 0.07 | 0.13 | 0.06 | Pass | 0.05 | 0.08 | 0.03 | Pass | 2026-09-03 | 2026-11-02 |
| End play at 100 N push-pull. TIR on hub face at 40 mm radius. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Plots**

- Corrected head Hc against corrected flow Qc, baseline and post-durability
- Markers are the eight points at each set speed. Lines are the second-order fits. DV-0211 post curve is at 611.7 h; all other post curves are at 1,000.3 h.

(6 charts on this sheet)

… (1 more sheets in the original file: PlotData)
