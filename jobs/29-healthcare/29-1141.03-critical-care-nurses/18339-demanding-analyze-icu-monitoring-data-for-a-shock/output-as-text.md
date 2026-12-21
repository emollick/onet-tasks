# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SC-26-114\_compiled\_data\_set.xlsx

[Open the file](output/SC-26-114_compiled_data_set.xlsx) · Excel workbook, 134 KB

**Sheet: Read me**

| Case SC-26-114: compiled monitoring data, referring ICU, October 30 to November 1, 2026 |   |
|---|---|
| Prepared under CS-014 rev. 3 for the Regional Shock Conference, December 17, 2026. De-identified. |   |
| What this shows |   |
|   | S1 to S8: one steady low-output, high-filling-pressure state. No evidence of a shunt. TD CO and Fick CO agree within 4%. |
|   | At 02:40 on 11/01 PA saturation jumped and arterial pressure fell together. From S9, lung flow is about twice body flow (Qp:Qs 1.9 rising to 2.4). Body flow fell; it did not recover. |
| Sheets |   |
| Data set | One row per set: charted and reported measurements, matched gases, support, and the basis for every difference. |
| Calculations | All calculated values, live, with the departure for S9 to S12 and the same formulas without it. |
| Charted vs reported | Side by side. |
| Reading log | Twelve points where the reading differs from the chart, with the evidence. Start here when preparing for questions. |
| Inputs | Height, weight, VO2, level correction and other constants. Change them here. |
| Blood gases | Every patient sample with site, draw time, clock correction and matched set. |
| CO injections | Each injection, the 10% rule, the accepted mean. |
| Wedge readings | a wave, v wave and reported PAOP for each strip. |
| Shunt checks | How the shunt result moves when each assumption is changed. |
| Labs and cultures | Laboratory trend, final cultures. |
| Hourly support | Norepinephrine, dobutamine, urine, temperature. |
| Trend 5-min | All monitor records with true elapsed hours and level-corrected pressures. |
| Colors |   |
| Blue text | Entered from the record. |
| Black text | Formula or label. |
| Yellow fill | Reported value differs from the chart, or a correction applies. |
| Orange fill | Affected by the left-to-right shunt (S9 to S12), or an RA port sample. |
| Grey fill | No value can be supported, or sample not used. |
| Departures from CS-014 (section 5) |   |
| Fick CO, S6, S9-S12 | Mixed venous value is the RA port sample. In S9 to S12 the PA sample contains shunted blood. In S6 the PA sample was drawn through a wedged catheter. |
| CI, SVR, CPO, S9-S12 | Use the Fick CO (body flow). TD CO measures lung flow when there is a left-to-right shunt. PVR still uses TD CO. |
| MAP, PAP, CVP, S5, S6 | Monitor numerics less 8 mmHg for transducer level. |
| PAOP | CS-014 does not say where on the trace to read. Read on the a wave at end-expiration in every set. |
| Added | RA port saturation, PA minus RA step, Qp:Qs and v wave peak are not in CS-014. |
| Abbreviations |   |
|   | a wave, v wave: atrial contraction and filling waves on the wedge trace. CPO cardiac power output. CVP central venous pressure. Fick CO: output from oxygen uptake and saturations. HFNC high-flow nasal cannula. PAC pulmonary artery catheter. PAOP wedge pressure. PAPi pulmonary artery pulsatility … |

**Sheet: Data set**

| Case SC-26-114: compiled data set, hemodynamic sets S1 to S12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per set (CS-014 section 2). Blue = entered from the record. Black = live formula. Yellow = reported value differs from chart. Grey = no value can be supported; reason in the last column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set |   |   |   |   |   | Pressures as charted (monitor) |   |   |   |   | Pressures reported |   |   |   |   |
| Set | Date | Time | Clock | Hours from S1 | HR | MAP | PAS | PAD | CVP | Cuff MAP | Level correction | MAP | PAS | PAD | CVP |
|   |   | local | UTC offset | h, live | /min | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg |
| S1 | 2026-10-30 | 20:00 | -4 | 0 | 106 | 64 | 48 | 27 | 13 | 65 | 0 | 64 | 48 | 27 | 13 |
| S2 | 2026-10-31 | 00:00 | -4 | 4 | 103 | 65 | 47 | 26 | 13 | 67 | 0 | 65 | 47 | 26 | 13 |
| S3 | 2026-10-31 | 04:00 | -4 | 8 | 101 | 66 | 46 | 25 | 12 | 67 | 0 | 66 | 46 | 25 | 12 |
| S4 | 2026-10-31 | 08:00 | -4 | 12 | 98 | 67 | 43 | 23 | 12 | 65 | 0 | 67 | 43 | 23 | 12 |
| S5 | 2026-10-31 | 12:00 | -4 | 16 | 97 | 74 | 49 | 30 | 20 | 67 | 8 | 66 | 41 | 22 | 12 |
| S6 | 2026-10-31 | 16:00 | -4 | 20 | 96 | 75 | 50 | 31 | 21 | 69 | 8 | 67 | 42 | 23 | 13 |
| S7 | 2026-10-31 | 20:00 | -4 | 24 | 97 | 65 | 41 | 21 | 11 | 66 | 0 | 65 | 41 | 21 | 11 |
| S8 | 2026-11-01 | 00:00 | -4 | 28 | 98 | 65 | 40 | 21 | 11 | 64 | 0 | 65 | 40 | 21 | 11 |
| S9 | 2026-11-01 | 04:00 | -5 | 33 | 121 | 60 | 54 | 27 | 15 | 61 | 0 | 60 | 54 | 27 | 15 |
| S10 | 2026-11-01 | 08:00 | -5 | 37 | 122 | 62 | 56 | 28 | 16 | 63 | 0 | 62 | 56 | 28 | 16 |
| S11 | 2026-11-01 | 12:00 | -5 | 41 | 120 | 63 | 57 | 28 | 17 | 64 | 0 | 63 | 57 | 28 | 17 |
| S12 | 2026-11-01 | 16:00 | -5 | 45 | 124 | 61 | 58 | 29 | 18 | 61 | 0 | 61 | 58 | 29 | 18 |
| HR, pressures and continuous SvO2: five-minute monitor trend at the set time; all match the flowsheet profile. PA sat for S9 to S12 (orange) is the PA sample as drawn; it is arterialized by the shunt and is not a mixed venous value. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RA port samples were drawn only with S1, S4, S6 and S9 to S12. Grey cells in those columns mean no sample was drawn. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CVP was not recorded on the strips, so an inspiratory-dip error in the S4 to S8 CVP cannot be checked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Calculations**

| Calculated values (all live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CS-014 section 4 formulas. Departure for S9 to S12: a left-to-right shunt separates lung flow from body flow, so body (systemic) values use the Fick CO with the RA port sample as mixed venous. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set |   | Flow |   |   |   |   |   | Indexed |   | Pressure and resistance |   |   |   |   | Shunt |
| Set | Hours | TD CO (lung flow in S9-S12) | Mixed venous source | Mixed venous sat used | Fick CO | Systemic flow used | Source of systemic flow | CI by TD | Systemic CI | Mean PAP | SVR (systemic flow) | PVR (TD CO) | PAPi | CPO (systemic flow) | PA minus RA step |
|   | h | L/min |   | % | L/min | L/min |   | L/min/m2 | L/min/m2 | mmHg | dyn.s.cm-5 | dyn.s.cm-5 | ratio | W | % points |
| S1 | 0 | 3.35 | PA | 54.2 | 3.2791 | 3.35 | TD | 1.9151 | 1.9151 | 34 | 1217.91 | 238.806 | 1.6154 | 0.4754 | 1.2 |
| S2 | 4 | 3.4 | No sample |   |   | 3.4 | TD | 1.9437 | 1.9437 | 33 | 1223.53 | 235.294 | 1.6154 | 0.49 |   |
| S3 | 8 | 3.5 | PA | 56 | 3.5886 | 3.5 | TD | 2.0008 | 2.0008 | 32 | 1234.29 |   | 1.75 | 0.5122 |   |
| S4 | 12 | 3.7 | PA | 56.3 | 3.7461 | 3.7 | TD | 2.1151 | 2.1151 | 29.6667 | 1189.19 | 187.387 | 1.6667 | 0.5497 | 0.9 |
| S5 | 16 | 3.725 | No sample |   |   | 3.725 | TD | 2.1294 | 2.1294 | 28.3333 | 1159.73 | 178.971 | 1.5833 | 0.5451 |   |
| S6 | 20 | 3.8 | RA port | 55 | 3.6852 | 3.8 | TD | 2.1723 | 2.1723 | 29.3333 | 1136.84 | 196.491 | 1.4615 | 0.5645 |   |
| S7 | 24 | 3.7667 | PA | 55.8 | 3.7936 | 3.7667 | TD | 2.1533 | 2.1533 | 27.6667 | 1146.9 | 184.071 | 1.8182 | 0.5429 |   |
| S8 | 28 | 3.7 | PA | 55 | 3.7824 | 3.7 | TD | 2.1151 | 2.1151 | 27.3333 | 1167.57 | 180.18 | 1.7273 | 0.5333 |   |
| S9 | 33 | 6.1 | RA port | 46.4 | 3.1941 | 3.1941 | Fick, RA port | 3.4871 | 1.8259 | 36 | 1127.08 | 157.377 | 1.8 | 0.4249 | 23.4 |
| S10 | 37 | 6.525 | RA port | 44.1 | 3.0825 | 3.0825 | Fick, RA port | 3.7301 | 1.7621 | 37.3333 | 1193.85 | 151.213 | 1.75 | 0.4238 | 27.2 |
| S11 | 41 | 6.575 | RA port | 41.3 | 3.0051 | 3.0051 | Fick, RA port | 3.7587 | 1.7179 | 37.6667 | 1224.56 | 154.119 | 1.7059 | 0.4198 | 29.7 |
| S12 | 45 | 6.975 | RA port | 39 | 2.9225 | 2.9225 | Fick, RA port | 3.9873 | 1.6707 | 38.6667 | 1177.08 | 145.281 | 1.6111 | 0.3953 | 32.8 |
| S1 to S8: TD CO and Fick CO agree within 4%, so the assumed VO2 is a fair fit for this patient and the two methods can be compared. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S9 to S12: TD CO is 1.9 to 2.4 times the Fick CO. The ratio matches Qp:Qs from saturations alone (column Q), which uses neither the assumed VO2 nor the TD CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column R: Fick CO with the PA sample also reads about 6 to 7 L/min in S9 to S12. It agrees with TD because both measure lung flow. That agreement does not confirm systemic output. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Qp:Qs = (SaO2 - RA sat) / (pulmonary venous sat - PA sat), with pulmonary venous sat taken as equal to SaO2. Other assumptions are tested on the Shunt checks sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grey = input missing or rejected; the reason is in the Data set sheet, last column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Charted vs reported**

| Charted and reported values side by side |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chart = flowsheet hemodynamic profile as printed. Rep. = this compilation (live). Yellow = differs by more than rounding. Grey = no value supported. Basis is in the Data set sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | MAP |   | CVP |   | PAOP |   | CO (systemic) |   | CI (systemic) |   | SVR |   | PVR |   | PAPi |
| Set | Chart | Rep. | Chart | Rep. | Chart | Rep. | Chart | Rep. | Chart | Rep. | Chart | Rep. | Chart | Rep. | Chart |
|   | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg | L/min | L/min | L/min/m2 | L/min/m2 | dyn.s.cm-5 | dyn.s.cm-5 | dyn.s.cm-5 | dyn.s.cm-5 | ratio |
| S1 | 64 | 64 | 13 | 13 | 25 | 24 | 3.3 | 3.35 | 1.9 | 1.9151 | 1218 | 1217.91 | 215 | 238.806 | 1.62 |
| S2 | 65 | 65 | 13 | 13 | 24 | 23 | 3.6 | 3.4 | 2 | 1.9437 | 1169 | 1223.53 | 202 | 235.294 | 1.62 |
| S3 | 66 | 66 | 12 | 12 | 41 |   | 3.5 | 3.5 | 2 | 2.0008 | 1234 | 1234.29 | -206 |   | 1.75 |
| S4 | 67 | 67 | 12 | 12 | 16 | 21 | 3.7 | 3.7 | 2.1 | 2.1151 | 1189 | 1189.19 | 295 | 187.387 | 1.67 |
| S5 | 74 | 66 | 20 | 12 | 23 | 20 | 3.7 | 3.725 | 2.1 | 2.1294 | 1160 | 1159.73 | 286 | 178.971 | 0.95 |
| S6 | 75 | 67 | 21 | 13 | 23 | 20 | 3.6 | 3.8 | 2 | 2.1723 | 1207 | 1136.84 | 320 | 196.491 | 0.9 |
| S7 | 65 | 65 | 11 | 11 | 14 | 19 | 3.8 | 3.7667 | 2.2 | 2.1533 | 1147 | 1146.9 | 290 | 184.071 | 1.82 |
| S8 | 65 | 65 | 11 | 11 | 14 | 19 | 3.7 | 3.7 | 2.1 | 2.1151 | 1168 | 1167.57 | 288 | 180.18 | 1.73 |
| S9 | 60 | 60 | 15 | 15 | 30 | 24 | 6.1 | 3.1941 | 3.5 | 1.8259 | 590 | 1127.08 | 79 | 157.377 | 1.8 |
| S10 | 62 | 62 | 16 | 16 | 32 | 25 | 6.3 | 3.0825 | 3.6 | 1.7621 | 588 | 1193.85 | 68 | 151.213 | 1.75 |
| S11 | 63 | 63 | 17 | 17 | 32 | 25 | 6.6 | 3.0051 | 3.8 | 1.7179 | 560 | 1224.56 | 69 | 154.119 | 1.71 |
| S12 | 61 | 61 | 18 | 18 | 33 | 26 | 7 | 2.9225 | 4 | 1.6707 | 493 | 1177.08 | 65 | 145.281 | 1.61 |
| S9 to S12 charted CO and CI are arithmetically right for thermodilution. They differ here because the reported columns give flow to the body. Lung flow is in Calculations, columns C and I. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Reading log**

| Reading log: what was changed, and how it can be defended |   |   |   |   |
|---|---|---|---|---|
| Each item lists the chart entry, what this compilation does with it, and the evidence in the record. |   |   |   |   |
| No. | Sets | In the chart | In this compilation | Evidence in the record |
| 1 | S9-S12 | CO 6.1 to 7.0, CI 3.5 to 4.0, SVR 493 to 590, CPO 0.81 to 0.94, SvO2 70 to 72. | TD CO kept as lung flow. Systemic CI, SVR and CPO recalculated from Fick CO with the RA port sample. PA sat is not reported as mixed venous. | Four RA/PA sample pairs after the event: PA 23, 27, 30 and 33 points above RA. Before it: 1 point (S1, S4). Qp:Qs from saturations matches TD CO / Fick CO. |
| 2 | S5, S6 | MAP 74, 75; CVP 20, 21; PAP 49/30, 50/31; auto PAOP 23, 23; PAPi 0.95, 0.90. | 8 mmHg taken off every pressure. PAPi recalculated: 1.58 and 1.46. | All pressures step up together at 10:35 (move to a new surface) and step back down together at 19:15 (6 to 10 mmHg, MAP 7 to 8), when the holder was found 11 cm low (equal to 8 mmHg). Cuff MAP did not move: monitor minus cuff MAP is 8.1 inside the window, 0.0 outside. |
| 3 | S3 | PAOP 41, PVR -206. | PAOP and PVR left blank. | Strip has no a or v waves and climbs from 28 to 47. A wedge above mean PAP (32) is not possible. |
| 4 | S4-S8 | Auto PAOP 16, 23, 23, 14, 14. | End-expiratory readings 21, 20, 20, 19, 19 (S5 and S6 level-corrected). | The monitor averages the whole breath. She was breathing on her own with deep inspiratory dips. |
| 5 | S9-S12 | Auto PAOP 30, 32, 32, 33. | 24, 25, 25, 26, with v wave peaks 43, 45, 45, 47 listed separately. | Giant v waves and ventilator breaths are averaged into the auto value. |
| 6 | S6 | PA sample 16:03 (sO2 95.7). | Rejected. Fick CO uses the RA port sample of 16:24 (55.0). | Balloon up until 16:07. pCO2 29 and pO2 86 are not venous. Module refused the calibration. Continuous SvO2 was 56. |
| 7 | S2, S6, S10 | CO averaged over all injections. | Injections 4.2, 2.7 and 5.2 excluded. | Outside 10% of the median (CS-014 section 3.3). |
| 8 | S9-S12 gases | Analyzer times after 2:00 a.m. on 11/01 run 1 h ahead. | Matched on the unit clock. 1 h subtracted from analyzer times. | Clocks went back at 2:00 a.m. on 11/01. The monitor and flowsheet show 01:00 twice; the analyzer does not. With the correction every sample reaches the analyzer 3 to 6 min after the draw. Without it, the 07:01 PA sample looks like an 08:00 sample and the RA samples fall at the wrong set. |
| 9 | S9-S12 hours |   | S9 is 33 h from S1, not 32. Departure (18:00) is 47 h. | Same clock change. |
| 10 | All venous gases | Analyzer prints VEN for both PA and RA port samples. | Site taken from the flowsheet specimen log (yellow = PA, blue = RA port). | Read without the site, the post-event VEN results alternate between about 70 and about 40. |
| 11 | S5 | First arterial sample failed. | Redraw (Seq 8819) used. | Analyzer aspiration error at 12:06; respiratory record notes the redraw. |
| 12 | S2, S5 | No venous sample. | SvO2 and Fick CO left blank. | Continuous SvO2 (55 and 56) is listed for trend only. |

**Sheet: Inputs**

| Inputs and constants used by the calculations |   |   |   |
|---|---|---|---|
| Blue = entered from the record. Change a value here and the whole workbook recalculates. |   |   |   |
| Item | Value | Units | Source / note |
| Height | 162 | cm | Flowsheet 10/30 19:25 |
| Weight | 68 | kg | Flowsheet 10/30 19:25 (bed scale) |
| BSA | 1.7493 | m2 | CS-014 section 4 |
| VO2 index (assumed) | 125 | mL/min/m2 | CS-014 section 4. VO2 was not measured. |
| VO2 (assumed) | 218.661 | mL/min | CS-014 section 4 |
| Transducer holder below axis | 11 | cm | Flowsheet 10/31 19:15 (laser level) |
| cm of water per mmHg | 1.36 | cmH2O/mmHg | Conversion |
| Level correction | 8 | mmHg | Subtracted from MAP, PAP, CVP and PAOP in S5 and S6. Check: the monitor minus cuff MAP gap averages 8.1 mmHg inside the window and 0.0 outside it. |
| TD acceptance band | 0.1 | fraction of median | CS-014 section 3.3 |
| Analyzer clock ahead after 2:00 a.m. 11/01 | 1 | h | Daylight saving time ended 11/01/2026 at 2:00 a.m. Monitor and flowsheet went back 1 h; the analyzer did not. |

**Sheet: Blood gases**

| Blood gases: every patient sample, matched to its set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The analyzer does not record the sampling site (it prints only ART or VEN). Site and draw time come from the flowsheet specimen log, matched in order. 10 quality-control runs omitted. Grey = not used. Orange = right atrial (RA) port. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Analyzer record |   |   | Matching |   |   |   |   |   | Results |   |   |   |   |   |   |
| Seq | Analyzed (analyzer clock) | Type | Drawn (unit clock) | Analyzed (unit clock) | Lag | Sampling site | Set | Used | FiO2 | pH | pCO2 | pO2 | HCO3 | BE | Hgb |
|   |   |   | flowsheet | live | min, live | flowsheet |   |   |   |   | mmHg | mmHg | mmol/L | mmol/L | g/dL |
| 8806 | 2026-10-30 20:14 | ART | 2026-10-30 20:10 | 2026-10-30 20:14 | 4.8167 | A-line | S1 | Yes | 0.6 | 7.29 | 38 | 96 | 18.1 | -7.4 | 11.6 |
| 8807 | 2026-10-30 20:18 | VEN | 2026-10-30 20:14 | 2026-10-30 20:18 | 4.2333 | PAC yellow = PA | S1 | Yes | 0.6 | 7.25 | 46 | 31 | 19.9 | -6.2 | 11.6 |
| 8808 | 2026-10-30 20:25 | VEN | 2026-10-30 20:21 | 2026-10-30 20:25 | 4.5167 | PAC blue = RA port | S1 | Yes | 0.6 | 7.25 | 46 | 30 | 19.9 | -6.2 | 11.5 |
| 8809 | 2026-10-31 00:08 | ART | 2026-10-31 00:05 | 2026-10-31 00:08 | 3.8167 | A-line | S2 | Yes | 0.6 | 7.33 | 37 | 92 | 19.3 | -5.7 | 11.4 |
| 8810 | 2026-10-31 04:07 | ART | 2026-10-31 04:04 | 2026-10-31 04:07 | 3.3 | A-line | S3 | Yes | 0.5 | 7.36 | 38 | 88 | 21.2 | -3.5 | 11.2 |
| 8811 | 2026-10-31 04:13 | VEN | 2026-10-31 04:09 | 2026-10-31 04:13 | 4.7833 | PAC yellow = PA | S3 | Yes | 0.5 | 7.32 | 45 | 31 | 22.9 | -2.5 | 11.2 |
| 8814 | 2026-10-31 06:50 | ART | 2026-10-31 06:45 | 2026-10-31 06:50 | 5.05 | A-line |   | No | 0.5 | 7.38 | 38 | 84 | 22.2 | -2.3 | 11.1 |
| 8815 | 2026-10-31 08:11 | ART | 2026-10-31 08:06 | 2026-10-31 08:11 | 5.6833 | A-line | S4 | Yes | 0.5 | 7.4 | 36 | 80 | 22.1 | -2.2 | 11 |
| 8816 | 2026-10-31 08:16 | VEN | 2026-10-31 08:11 | 2026-10-31 08:16 | 5.4667 | PAC yellow = PA | S4 | Yes | 0.5 | 7.36 | 43 | 31 | 24 | -0.9 | 11 |
| 8817 | 2026-10-31 08:20 | VEN | 2026-10-31 08:17 | 2026-10-31 08:20 | 3.0833 | PAC blue = RA port | S4 | Yes | 0.5 | 7.36 | 43 | 31 | 24 | -0.9 | 11 |
| 8818 | 2026-10-31 12:06 | ART | 2026-10-31 12:05 | 2026-10-31 12:06 | 1.35 | A-line | S5 | No |   |   |   |   |   |   |   |
| 8819 | 2026-10-31 12:10 | ART | 2026-10-31 12:05 | 2026-10-31 12:10 | 5.6833 | A-line | S5 | Yes | 0.5 | 7.41 | 36 | 79 | 22.6 | -1.6 | 10.9 |
| 8820 | 2026-10-31 16:08 | VEN | 2026-10-31 16:03 | 2026-10-31 16:08 | 5.2 | PAC yellow = PA | S6 | No | 0.5 | 7.47 | 29 | 86 | 20.9 | -2.3 | 10.8 |
| 8821 | 2026-10-31 16:12 | ART | 2026-10-31 16:09 | 2026-10-31 16:12 | 3.4 | A-line | S6 | Yes | 0.5 | 7.42 | 36 | 81 | 23.1 | -0.9 | 10.8 |
| 8822 | 2026-10-31 16:28 | VEN | 2026-10-31 16:24 | 2026-10-31 16:28 | 4.9167 | PAC blue = RA port | S6 | Yes | 0.5 | 7.38 | 43 | 30 | 25.2 | 0.4 | 10.8 |
| 8825 | 2026-10-31 20:08 | ART | 2026-10-31 20:05 | 2026-10-31 20:08 | 3.1 | A-line | S7 | Yes | 0.5 | 7.43 | 36 | 80 | 23.6 | -0.3 | 10.7 |
| 8826 | 2026-10-31 20:13 | VEN | 2026-10-31 20:10 | 2026-10-31 20:13 | 3.95 | PAC yellow = PA | S7 | Yes | 0.5 | 7.39 | 42 | 31 | 25.1 | 0.6 | 10.7 |
| 8827 | 2026-11-01 00:09 | ART | 2026-11-01 00:05 | 2026-11-01 00:09 | 4.1 | A-line | S8 | Yes | 0.5 | 7.42 | 36 | 78 | 23.1 | -0.9 | 10.6 |
| 8828 | 2026-11-01 00:15 | VEN | 2026-11-01 00:10 | 2026-11-01 00:15 | 5.5333 | PAC yellow = PA | S8 | Yes | 0.5 | 7.38 | 43 | 31 | 25.2 | 0.4 | 10.6 |
| 8829 | 2026-11-01 03:57 | ART | 2026-11-01 02:52 | 2026-11-01 02:57 | 5.95 | A-line |   | No | 0.8 | 7.27 | 49 | 54 | 22.3 | -3.8 | 10.5 |
| 8830 | 2026-11-01 05:13 | ART | 2026-11-01 04:10 | 2026-11-01 04:13 | 3.4167 | A-line | S9 | Yes | 1 | 7.29 | 44 | 84 | 20.9 | -4.7 | 10.3 |
| 8833 | 2026-11-01 06:03 | VEN | 2026-11-01 04:58 | 2026-11-01 05:03 | 5.7167 | PAC yellow = PA | S9 | Yes | 0.7 | 7.25 | 49 | 40 | 21.2 | -5 | 10.3 |
| 8834 | 2026-11-01 07:03 | VEN | 2026-11-01 06:00 | 2026-11-01 06:03 | 3.4333 | PAC blue = RA port | S9 | Yes | 0.7 | 7.22 | 54 | 28 | 21.9 | -4.8 | 10.3 |
| 8835 | 2026-11-01 08:04 | VEN | 2026-11-01 07:01 | 2026-11-01 07:04 | 3.5833 | PAC yellow = PA | S10 | Yes | 0.7 | 7.25 | 49 | 41 | 21.2 | -5 | 10.2 |
| 8836 | 2026-11-01 09:07 | VEN | 2026-11-01 08:02 | 2026-11-01 08:07 | 5.05 | PAC blue = RA port | S10 | Yes | 0.7 | 7.22 | 55 | 27 | 22.3 | -4.5 | 10.2 |
| 8837 | 2026-11-01 09:09 | ART | 2026-11-01 08:06 | 2026-11-01 08:09 | 3.7167 | A-line | S10 | Yes | 0.7 | 7.29 | 42 | 82 | 20 | -5.6 | 10.2 |
| 8838 | 2026-11-01 13:08 | ART | 2026-11-01 12:05 | 2026-11-01 12:08 | 3.2167 | A-line | S11 | Yes | 0.7 | 7.27 | 42 | 78 | 19.1 | -6.7 | 10 |
| 8839 | 2026-11-01 13:14 | VEN | 2026-11-01 12:09 | 2026-11-01 12:14 | 5.1 | PAC yellow = PA | S11 | Yes | 0.7 | 7.24 | 48 | 41 | 20.3 | -6 | 10 |
| 8840 | 2026-11-01 14:11 | VEN | 2026-11-01 13:06 | 2026-11-01 13:11 | 5.2 | PAC blue = RA port | S11 | Yes | 0.8 | 7.19 | 56 | 26 | 21.2 | -5.9 | 10 |
| 8841 | 2026-11-01 17:11 | VEN | 2026-11-01 16:06 | 2026-11-01 16:11 | 5.7833 | PAC blue = RA port | S12 | Yes | 0.8 | 7.17 | 57 | 25 | 20.6 | -6.7 | 9.9 |
| 8842 | 2026-11-01 17:15 | ART | 2026-11-01 16:10 | 2026-11-01 16:15 | 5.7667 | A-line | S12 | Yes | 0.8 | 7.26 | 41 | 77 | 18.2 | -7.7 | 9.9 |
| 8845 | 2026-11-01 18:10 | VEN | 2026-11-01 17:05 | 2026-11-01 17:10 | 5.9333 | PAC yellow = PA | S12 | Yes | 0.8 | 7.22 | 47 | 42 | 19 | -7.5 | 9.9 |

… (more columns in the original file)

**Sheet: CO injections**

| Thermodilution cardiac output (TD CO): accepted injections |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CS-014 section 3.3: mean of the injections within 10% of the median, at least three. Yellow = injection excluded. |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Injections from flowsheet |   |   |   |   | Selection (live) |   |   |   |   |   | Chart |
| Set | Inj 1 | Inj 2 | Inj 3 | Inj 4 | Inj 5 | Median | Low limit | High limit | Injections | Accepted | TD CO reported | TD CO charted (all averaged) |
|   | L/min | L/min | L/min | L/min | L/min | L/min | L/min | L/min | n | n | L/min | L/min |
| S1 | 3.2 | 3.4 | 3.3 | 3.5 |   | 3.35 | 3.015 | 3.685 | 4 | 4 | 3.35 | 3.3 |
| S2 | 3.4 | 3.3 | 4.2 | 3.5 | 3.4 | 3.4 | 3.06 | 3.74 | 5 | 4 | 3.4 | 3.6 |
| S3 | 3.5 | 3.6 | 3.4 |   |   | 3.5 | 3.15 | 3.85 | 3 | 3 | 3.5 | 3.5 |
| S4 | 3.7 | 3.6 | 3.8 |   |   | 3.7 | 3.33 | 4.07 | 3 | 3 | 3.7 | 3.7 |
| S5 | 3.7 | 3.8 | 3.6 | 3.8 |   | 3.75 | 3.375 | 4.125 | 4 | 4 | 3.725 | 3.7 |
| S6 | 3.9 | 3.8 | 2.7 | 3.7 | 3.8 | 3.8 | 3.42 | 4.18 | 5 | 4 | 3.8 | 3.6 |
| S7 | 3.8 | 3.7 | 3.8 |   |   | 3.8 | 3.42 | 4.18 | 3 | 3 | 3.7667 | 3.8 |
| S8 | 3.7 | 3.6 | 3.7 | 3.8 |   | 3.7 | 3.33 | 4.07 | 4 | 4 | 3.7 | 3.7 |
| S9 | 6 | 6.3 | 6.1 | 5.9 | 6.2 | 6.1 | 5.49 | 6.71 | 5 | 5 | 6.1 | 6.1 |
| S10 | 6.5 | 6.6 | 5.2 | 6.4 | 6.6 | 6.5 | 5.85 | 7.15 | 5 | 4 | 6.525 | 6.3 |
| S11 | 6.7 | 6.5 | 6.6 | 6.5 |   | 6.55 | 5.895 | 7.205 | 4 | 4 | 6.575 | 6.6 |
| S12 | 7 | 6.8 | 7.1 | 7 |   | 7 | 6.3 | 7.7 | 4 | 4 | 6.975 | 7 |
| S9 to S12: the injections agree with each other, so the number is repeatable. With a left-to-right shunt it is flow through the lungs, not flow to the body. See Calculations. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wedge readings**

| Pulmonary artery occlusion pressure (PAOP): compiler readings from the recorded strips |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method: a wave at end-expiration, midpoint of its peak and trough, over several breaths. Levels were measured off the strip image; reading uncertainty about 1 mmHg. |   |   |   |   |   |   |   |   |   |   |   |   |
| Strip |   |   | End-expiratory waveform |   |   |   | PAOP |   |   |   |   | Comment |
| Set | Recorder no. | Breathing | a wave peak | a wave trough | v wave peak | Mean of whole cycle | Monitor auto (charted) | Strip reading | Level correction | PAOP reported | v peak at level | Comment |
|   |   |   | mmHg | mmHg | mmHg | mmHg | mmHg | mmHg, live | mmHg | mmHg, live | mmHg, live |   |
| S1 | 2207 | Ventilator | 25.9 | 21.6 | 26.6 | 23.5 | 25 | 24 | 0 | 24 | 27 | Clean wedge. End-expiration = flat airway pressure between breaths. |
| S2 | 2210 | Ventilator | 24.9 | 20.5 | 25.6 | 22.5 | 24 | 23 | 0 | 23 | 26 | Clean wedge. End-expiration = flat airway pressure between breaths. |
| S3 | 2213 | Ventilator |   |   |   |   | 41 |   | 0 |   |   | NOT A WEDGE. After inflation the trace loses its a and v waves and climbs steadily from 28 to 47: over-wedged (balloon against the vessel wall). Radiograph that morning showed the tip distal; catheter then pulled back 2 cm. Left blank. |
| S4 | 2216 | Spontaneous, HFNC | 23 | 18.5 | 23.6 | 20.2 | 16 | 21 | 0 | 21 | 24 | Wedge dips to 8 to 10 with each inspiration; the monitor averaged those dips in. |
| S5 | 2219 | Spontaneous, HFNC | 30 | 25.6 | 30.6 | 27.3 | 23 | 28 | 8 | 20 | 23 | Same inspiratory dips. Transducer 11 cm low, so strip reading is 8 high. |
| S6 | 2222 | Spontaneous, HFNC | 30.1 | 25.6 | 30.6 | 27.4 | 23 | 28 | 8 | 20 | 23 | Same inspiratory dips. Transducer 11 cm low, so strip reading is 8 high. |
| S7 | 2225 | Spontaneous, HFNC | 21 | 16.5 | 21.6 | 18.3 | 14 | 19 | 0 | 19 | 22 | Transducer back at axis. Dips to 5 to 8 on inspiration; monitor average 14 is too low. |
| S8 | 2228 | Spontaneous, HFNC | 21 | 16.5 | 21.6 | 18.2 | 14 | 19 | 0 | 19 | 22 | Dips to 5 to 8 on inspiration; monitor average 14 is too low. |
| S9 | 2231 | Ventilator | 26.2 | 22 | 42.6 | 27.7 | 30 | 24 | 0 | 24 | 43 | NEW giant v waves, peak after the T wave. Monitor averaged the v waves and ventilator breaths into its 30. |
| S10 | 2234 | Ventilator | 27.3 | 23.1 | 45.4 | 29.6 | 32 | 25 | 0 | 25 | 45 | Giant v waves persist. |
| S11 | 2237 | Ventilator | 27.3 | 23.1 | 44.5 | 28.8 | 32 | 25 | 0 | 25 | 45 | Giant v waves persist. |
| S12 | 2240 | Ventilator | 28.2 | 24.1 | 47.3 | 30.7 | 33 | 26 | 0 | 26 | 47 | Giant v waves persist. |
| Why the a wave: with a giant v wave the whole-cycle mean overstates left ventricular filling pressure. The same method is used for all sets so the trend is like for like. |   |   |   |   |   |   |   |   |   |   |   |   |
| Column G is the alternative reading. Using it would raise S9 to S12 by 4 to 5 mmHg and lower the others by 0 to 1. No conclusion in the report changes. |   |   |   |   |   |   |   |   |   |   |   |   |
| Pressures are not corrected for PEEP (8, 8, 5 in S1 to S3; 10 in S9 to S12). |   |   |   |   |   |   |   |   |   |   |   |   |
| S1 to S8 show small a and v waves of similar height. The v wave of 43 to 47 first appears in S9. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Shunt checks**

| How far the shunt result depends on its assumptions (live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block changes one assumption and leaves the rest as in Calculations. Post-event sets only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Base case |   |   | No assumed VO2 |   | Pulmonary venous sat |   | PA sat at RA draw time |   | Mixed venous = RA port + 5 |   | VO2 25% off |   |   |   |
| Set | Qp:Qs from saturations | TD CO / Fick CO | Systemic CI | TD CO / Qp:Qs | Systemic CI | Qp:Qs if 98% | Qp:Qs if 100% | Continuous PA SvO2 then | Qp:Qs | Qp:Qs | Systemic CI | CI if VO2 -25% | CI if VO2 +25% | SVR if VO2 -25% | SVR if VO2 +25% |
|   | ratio | ratio | L/min/m2 | L/min | L/min/m2 | ratio | ratio | % | ratio | ratio | L/min/m2 | L/min/m2 | L/min/m2 | dyn.s.cm-5 | dyn.s.cm-5 |
| S9 | 1.8931 | 1.9098 | 1.8259 | 3.2222 | 1.842 | 1.7589 | 1.6424 | 71 | 1.984 | 1.7023 | 2.0306 | 1.3695 | 2.2824 | 1502.78 | 901.665 |
| S10 | 2.1012 | 2.1168 | 1.7621 | 3.1053 | 1.7752 | 1.9438 | 1.8084 | 71 | 2.076 | 1.8988 | 1.95 | 1.3216 | 2.2027 | 1591.8 | 955.079 |
| S11 | 2.2073 | 2.1879 | 1.7179 | 2.9787 | 1.7028 | 2.0111 | 1.8724 | 71 | 2.2073 | 2.0041 | 1.8922 | 1.2884 | 2.1474 | 1632.75 | 979.652 |
| S12 | 2.3898 | 2.3867 | 1.6707 | 2.9186 | 1.6685 | 2.1527 | 2 | 71 | 2.3115 | 2.178 | 1.8332 | 1.253 | 2.0883 | 1569.44 | 941.666 |
| Every version keeps lung flow at least 1.6 times body flow, and systemic CI at or below 2.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pulmonary venous blood was not sampled after the event. The rejected 16:03 sample on 10/31 (wedged, sO2 95.7) against SaO2 96.0 supports taking pulmonary venous sat as equal to SaO2, on that day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RA port samples are undiluted: Hgb matches the paired PA and arterial samples (Blood gases sheet). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The RA and PA samples of each post-event pair were drawn 57 to 62 min apart. Continuous PA SvO2 stayed 67 to 74 throughout, so timing does not explain the step (columns I and J). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Labs and cultures**

| Laboratory trend and cultures |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| After the event WBC rose from 12.6 to 18.4; procalcitonin went from 0.22 to 0.38 and 0.41. Final cultures grew no pathogen. |   |   |   |   |   |   |   |   |
| Test | Units | Reference | 2026-10-30 19:30 | 2026-10-31 04:30 | 2026-10-31 16:30 | 2026-11-01 04:30 | 2026-11-01 10:00 | 2026-11-01 16:30 |
| WBC | K/uL | 4.0-11.0 | 14.2 | 12.9 | 12.6 | 18.4 | 18.9 | 19.6 |
| Neutrophils % | % | 40-70 | 82 | 79 | 78 | 86 | 87 | 88 |
| Bands % | % | 0-5 | 2 | 1 | 1 | 3 | 3 | 4 |
| Procalcitonin | ng/mL | &lt;0.10 |   | 0.22 |   | 0.38 |   | 0.41 |
| Hemoglobin | g/dL | 12.0-16.0 | 11.7 | 11.2 | 10.8 | 10.4 | 10.2 | 9.8 |
| Platelets | K/uL | 150-400 | 231 | 214 | 205 | 198 | 187 | 171 |
| Creatinine | mg/dL | 0.5-1.1 | 1.3 | 1.2 | 1.2 | 1.5 | 1.9 | 2.4 |
| BUN | mg/dL | 7-20 | 24 | 25 | 26 | 31 | 36 | 43 |
| Potassium | mmol/L | 3.5-5.1 | 4.4 | 4.1 | 3.7 | 4.5 | 4.8 | 5.2 |
| CO2, total | mmol/L | 22-29 | 19 | 22 | 25 | 20 | 19 | 17 |
| AST | U/L | 10-35 | 212 | 188 |   | 171 |   | 264 |
| ALT | U/L | 7-35 | 61 | 58 |   | 66 |   | 148 |
| Bilirubin, total | mg/dL | 0.2-1.2 | 0.7 | 0.8 |   | 1 |   | 1.6 |
| INR |   | 0.9-1.1 | 1.1 | 1.1 |   | 1.3 |   | 1.6 |
| Troponin I, high sens. | ng/L | &lt;15 | 48210 | 39650 | 28120 | 24890 | 23740 | 21960 |
| NT-proBNP | pg/mL | &lt;300 | 9840 |   |   | 14600 |   |   |
| Culture | Collected | Final | Result |   |   |   |   |   |
| Blood culture x2, peripheral | 2026-11-01 10:05 | Final 11/06/2026 | No growth at 5 days |   |   |   |   |   |
| Tracheal aspirate | 2026-11-01 10:10 | Final 11/04/2026 | Gram stain: few WBC, no organisms seen. Culture: scant normal respiratory flora |   |   |   |   |   |
| Urine, catheter | 2026-11-01 10:12 | Final 11/03/2026 | No growth |   |   |   |   |   |
| Antibiotics were started in the same 10:05 flowsheet entry as the cultures; the record does not show which came first. |   |   |   |   |   |   |   |   |

**Sheet: Hourly support**

| Hourly support, temperature and urine output |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Flowsheet. The two 01:00 rows on 11/01 are the repeated hour when the clock went back. |   |   |   |   |   |   |
| Hour (local) | UTC offset | Hours from S1 | Norepinephrine mcg/kg/min | Dobutamine mcg/kg/min | Urine mL | Blood temp C |
| 2026-10-30 19:00 | -4 | -1 | 0.14 | 0 | 25 |   |
| 2026-10-30 20:00 | -4 | 0 | 0.14 | 0 | 30 | 36.6 |
| 2026-10-30 21:00 | -4 | 1 | 0.14 | 3 | 30 | 36.6 |
| 2026-10-30 22:00 | -4 | 2 | 0.14 | 3 | 35 | 36.8 |
| 2026-10-30 23:00 | -4 | 3 | 0.14 | 3 | 30 | 36.7 |
| 2026-10-31 | -4 | 4 | 0.14 | 3 | 35 | 36.8 |
| 2026-10-31 01:00 | -4 | 5 | 0.14 | 5 | 35 | 36.9 |
| 2026-10-31 02:00 | -4 | 6 | 0.12 | 5 | 40 | 36.9 |
| 2026-10-31 03:00 | -4 | 7 | 0.12 | 5 | 40 | 37 |
| 2026-10-31 04:00 | -4 | 8 | 0.12 | 5 | 35 | 37 |
| 2026-10-31 05:00 | -4 | 9 | 0.12 | 5 | 40 | 37.1 |
| 2026-10-31 06:00 | -4 | 10 | 0.1 | 5 | 45 | 37.1 |
| 2026-10-31 07:00 | -4 | 11 | 0.1 | 5 | 45 | 37 |
| 2026-10-31 08:00 | -4 | 12 | 0.1 | 5 | 40 | 37.1 |
| 2026-10-31 09:00 | -4 | 13 | 0.08 | 5 | 45 | 37.1 |
| 2026-10-31 10:00 | -4 | 14 | 0.08 | 5 | 40 | 37.2 |
| 2026-10-31 11:00 | -4 | 15 | 0.04 | 5 | 45 | 37.1 |
| 2026-10-31 12:00 | -4 | 16 | 0.04 | 5 | 40 | 37.1 |
| 2026-10-31 13:00 | -4 | 17 | 0.04 | 5 | 110 | 37.1 |
| 2026-10-31 14:00 | -4 | 18 | 0.03 | 5 | 135 | 37.1 |
| 2026-10-31 15:00 | -4 | 19 | 0.03 | 5 | 90 | 37.2 |
| 2026-10-31 16:00 | -4 | 20 | 0.03 | 5 | 60 | 37.2 |
| 2026-10-31 17:00 | -4 | 21 | 0.03 | 5 | 50 | 37.3 |
| 2026-10-31 18:00 | -4 | 22 | 0.03 | 5 | 45 | 37.3 |
| 2026-10-31 19:00 | -4 | 23 | 0.03 | 5 | 40 | 37.2 |
| 2026-10-31 20:00 | -4 | 24 | 0.07 | 5 | 45 | 37.2 |
| 2026-10-31 21:00 | -4 | 25 | 0.07 | 5 | 40 | 37.3 |
| 2026-10-31 22:00 | -4 | 26 | 0.07 | 5 | 40 | 37.3 |
| 2026-10-31 23:00 | -4 | 27 | 0.07 | 5 | 35 | 37.4 |
| 2026-11-01 | -4 | 28 | 0.07 | 5 | 35 | 37.4 |
| 2026-11-01 01:00 | -4 | 29 | 0.07 | 5 | 35 | 37.5 |
| 2026-11-01 01:00 | -5 | 30 | 0.07 | 5 | 35 | 37.6 |
| 2026-11-01 02:00 | -5 | 31 | 0.07 | 5 | 30 | 37.6 |
| 2026-11-01 03:00 | -5 | 32 | 0.16 | 7.5 | 15 | 37.7 |
| 2026-11-01 04:00 | -5 | 33 | 0.16 | 7.5 | 15 | 37.8 |
| 2026-11-01 05:00 | -5 | 34 | 0.18 | 7.5 | 15 | 37.9 |
| 2026-11-01 06:00 | -5 | 35 | 0.18 | 7.5 | 10 | 38 |
| 2026-11-01 07:00 | -5 | 36 | 0.18 | 7.5 | 10 | 38.1 |
| 2026-11-01 08:00 | -5 | 37 | 0.2 | 7.5 | 10 | 38.1 |
| 2026-11-01 09:00 | -5 | 38 | 0.2 | 5 | 10 | 38.2 |
| 2026-11-01 10:00 | -5 | 39 | 0.2 | 5 | 5 | 38.2 |
| 2026-11-01 11:00 | -5 | 40 | 0.24 | 5 | 10 | 38.1 |
| 2026-11-01 12:00 | -5 | 41 | 0.24 | 5 | 5 | 38.2 |
| 2026-11-01 13:00 | -5 | 42 | 0.24 | 5 | 5 | 38.2 |
| 2026-11-01 14:00 | -5 | 43 | 0.24 | 2.5 | 5 | 38 |
| 2026-11-01 15:00 | -5 | 44 | 0.28 | 2.5 | 0 | 38 |
| 2026-11-01 16:00 | -5 | 45 | 0.28 | 2.5 | 5 | 38 |
| 2026-11-01 17:00 | -5 | 46 | 0.28 | 2.5 | 0 | 38 |
| 2026-11-01 18:00 | -5 | 47 | 0.28 | 2.5 |   | 38 |
| Dobutamine changes (nursing notes): 3 at 20:30 on 10/30; 5 at 00:20 on 10/31; 7.5 at 02:20, 5 at 08:40 and 2.5 at 13:15 on 11/01. |   |   |   |   |   |   |

… (1 more sheets in the original file: Trend 5-min)

## SC-26-114\_conference\_report.docx

[Open the file](output/SC-26-114_conference_report.docx) · Word document, 424 KB

Regional Shock Conference, December 17, 2026. Referring ICU, October 30 to November 1, 2026. Compiled from monitor, strip, blood gas, laboratory and chart records.

A 67-year-old woman had an anterior ST-elevation infarction, with symptoms from the evening of October 28. On October 30 she received a stent to the left anterior descending artery. Echo that day: LVEF 25 to 30%, normal right ventricle, mild mitral regurgitation, intact septum. Twelve hemodynamic sets (S1 to S12) were taken from 20:00 that evening to 16:00 on November 1. She left at 18:00.

#### Answers to the committee

**1. State.** S1 to S8 show steady low-output shock with high filling pressures. In S9 to S12 output to the body was still low (index 1.8 falling to 1.7 L/min/m²), while about twice that flow went through the lungs. The charted index of 3.5 to 4.0 and systemic vascular resistance (SVR) of 493 to 590 come from lung flow. They do not show a recovered output or a low resistance.

**2. Timing.** The picture changed abruptly between the 02:35 and 02:40 monitor records on November 1, 31.7 hours after S1.

**3. Mechanism.** The data best support a new left-to-right shunt, most likely through a ventricular septal rupture. Confidence that there was a shunt is high. That it was through the ventricular septum is probable but was not imaged.

(picture: Three-panel trend, S1 to S12. Pulmonary artery saturation jumps from about 55% to 70% at 02:40 on November 1 while right atrial port saturation falls to 46% and then 39%. Thermodilution index rises to 3.5 to 4.0; body flow index falls to 1.8 to 1.7. Mean arterial pressure drops at the same moment.)

**Figure.** Top: orange line is the continuous catheter reading; markers are blood samples. Middle: thermodilution measures flow through the lungs. Fick uses oxygen uptake and the saturation of blood returning from the body, so it measures body flow. Before the event the two agreed within 4% in all six sets where both could be calculated. Bottom: mean arterial pressure (MAP). Clocks went back one hour at 2:00 a.m. on November 1, so S8 to S9 is five hours.

#### 1. Hemodynamic state, set by set (Table 1)

**S1 to S8: steady low output, high filling pressure.** Body index was 1.9 to 2.2 and end-expiratory wedge pressure 19 to 24 mmHg. Lactate cleared from 4.8 to 2.0 mmol/L. There was no evidence of a shunt.

**S9 to S12: a left-to-right shunt with low body flow.** Thermodilution output doubled, but saturation at the right atrial (RA) port fell from 55% to 46% and then 39%. Body index fell to 1.7, lactate rose to 6.2 and urine output fell to 0 to 15 mL/h.

**Two apparent changes on October 31 came from the measurement, not the patient.** From 10:35 to 19:15 the pressure transducers sat 11 cm too low, so every pressure read 8 mmHg high. The charted central venous pressure of 20 to 21 was really 12 to 13, and its later “drop” was the re-leveling. Cuff pressures did not shift. The charted wedge of 14 in S7 and S8 averaged in deep inspiratory dips; at end-expiration it was 19.

**Table 1.** Reported values, with the charted wedge and SVR for comparison

| **Set**                                                                                               | **Time** | **MAP** | **CVP** | **PA pressure** | **Wedge read** | **Wedge chart** | **PA sat %** | **RA port sat %** | **Lung index** | **Body index** | **SVR** | **SVR chart** | **CPO W** | **Lactate** | **Norepi / dobut** |
|-------------------------------------------------------------------------------------------------------|----------|---------|---------|-----------------|----------------|-----------------|--------------|-------------------|----------------|----------------|---------|---------------|-----------|-------------|--------------------|
| **October 30, 20:00 to November 1, 00:00: low output, high filling pressure, no evidence of a shunt** |          |         |         |                 |                |                 |              |                   |                |                |         |               |           |             |                    |
| **S1**                                                                                                | 20:00    | 64      | 13      | 48/27           | 24             | 25              | 54           | 53                | 1.9            | **1.9**        | 1,218   | 1,218         | 0.48      | 4.8         | 0.14 / 0           |
| **S2**                                                                                                | 00:00    | 65      | 13      | 47/26           | 23             | 24              | –            | –                 | 1.9            | **1.9**        | 1,224   | 1,169         | 0.49      | 3.9         | 0.14 / 3           |
| **S3**                                                                                                | 04:00    | 66      | 12      | 46/25           | a              | 41              | 56           | –                 | 2.0            | **2.0**        | 1,234   | 1,234         | 0.51      | 3.1         | 0.12 / 5           |
| **S4**                                                                                                | 08:00    | 67      | 12      | 43/23           | 21             | 16              | 56           | 55                | 2.1            | **2.1**        | 1,189   | 1,189         | 0.55      | 2.5         | 0.10 / 5           |
| **S5**                                                                                                | 12:00    | 66†     | 12†     | 41/22†          | 20†            | 23              | –            | –                 | 2.1            | **2.1**        | 1,160   | 1,160         | 0.55      | 2.2         | 0.04 / 5           |
| **S6**                                                                                                | 16:00    | 67†     | 13†     | 42/23†          | 20†            | 23              | b            | 55                | 2.2            | **2.2**        | 1,137   | 1,207         | 0.56      | 2.1         | 0.03 / 5           |
| **S7**                                                                                                | 20:00    | 65      | 11      | 41/21           | 19             | 14              | 56           | –                 | 2.2            | **2.2**        | 1,147   | 1,147         | 0.54      | 2.0         | 0.07 / 5           |
| **S8**                                                                                                | 00:00    | 65      | 11      | 40/21           | 19             | 14              | 55           | –                 | 2.1            | **2.1**        | 1,168   | 1,168         | 0.53      | 2.0         | 0.07 / 5           |
| **November 1, 04:00 to 16:00: left-to-right shunt, low and falling body flow, rising lactate**        |          |         |         |                 |                |                 |              |                   |                |                |         |               |           |             |                    |
| **S9**                                                                                                | 04:00    | 60      | 15      | 54/27           | 24 (v 43)      | 30              | 70           | 46                | 3.5            | **1.8**        | 1,127   | 590           | 0.42      | 4.1         | 0.16 / 7.5         |
| **S10**                                                                                               | 08:00    | 62      | 16      | 56/28           | 25 (v 45)      | 32              | 71           | 44                | 3.7            | **1.8**        | 1,194   | 588           | 0.42      | 4.7         | 0.20 / 7.5         |
| **S11**                                                                                               | 12:00    | 63      | 17      | 57/28           | 25 (v 45)      | 32              | 71           | 41                | 3.8            | **1.7**        | 1,225   | 560           | 0.42      | 5.4         | 0.24 / 5           |
| **S12**                                                                                               | 16:00    | 61      | 18      | 58/29           | 26 (v 47)      | 33              | 72           | 39                | 4.0            | **1.7**        | 1,177   | 493           | 0.40      | 6.2         | 0.28 / 2.5         |

Pressures mmHg; indices L/min/m²; SVR dyn·s·cm⁻⁵ from body flow; lactate mmol/L; drugs mcg/kg/min. CVP central venous pressure; PA pulmonary artery; RA right atrial; v, v wave peak; CPO cardiac power output (body flow). † Less 8 mmHg for transducer level. a: no valid wedge; balloon over-wedged. b: sample rejected; balloon was inflated and it held capillary blood (96%). –: no sample drawn.

**How values were read.** Wedge: a wave at end-expiration, from the strips. Thermodilution: injections within 10% of the median. Fick: assumed oxygen uptake; returning blood sampled from the PA before the event, and from the RA port in S6 and S9 to S12.

#### 2. When the picture changed

| **November 1 (after clock change)** | **02:30** | **02:35** | **02:40** | **02:45** | **02:50** | **03:00** |
|-------------------------------------|-----------|-----------|-----------|-----------|-----------|-----------|
| PA saturation, %                    | 57        | 56        | **61**    | 67        | 68        | 70        |
| MAP, mmHg                           | 64        | 64        | **56**    | 51        | 52        | 53        |
| PA systolic pressure, mmHg          | 42        | 43        | **46**    | 50        | 51        | 52        |
| Heart rate, /min                    | 105       | 106       | **114**   | 118       | 119       | 122       |

PA saturation had stayed between 52 and 58% in every earlier record. Sudden dyspnea was charted at 02:42, pink frothy secretions at 03:10. Five-minute records cannot time it more closely, and cannot exclude a small defect before 02:35. The last checks before the event were normal: RA port 55% against PA 56% at 16:24 on October 31, and thermodilution equal to Fick at midnight. The first sample pair after it (PA 04:58, RA port 06:00) showed the gap.

#### 3. Mechanism on November 1, and how sure one can be

| **Mechanism**                                   | **What fits**                                                                                                                                                                                                                                                                                                                                                                                        | **What does not fit, or is missing**                                                                                                                                          |
|-------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Ventricular septal rupture** (best supported) | PA blood carried 23, 27, 30 and 33 points more oxygen saturation than RA port blood; the gap was 1 point on October 30 and 31. Lung-to-body flow ratio was 1.9, 2.1, 2.2 and 2.4 from saturations alone, and the same from thermodilution over Fick. New giant v waves, pulmonary edema, and a louder murmur at the left sternal border and apex. Just over three days after infarct symptoms began. | No color Doppler after the event. The limited echo at 09:15 had poor windows, did not assess the valves and did not comment on the septum. No right ventricular blood sample. |
| Acute severe mitral regurgitation               | Giant v waves, edema, murmur.                                                                                                                                                                                                                                                                                                                                                                        | Alone, does not explain the saturation gap with matching doubled lung flow. May coexist.                                                                                      |
| Response to dobutamine (raised to 7.5 at 02:20) | Came 20 minutes before the change.                                                                                                                                                                                                                                                                                                                                                                   | MAP fell as PA saturation rose; RA saturation fell. Lung flow kept rising as the dose was cut to 2.5.                                                                         |
| Septic or vasodilatory shock                    | Temperature 38.0 to 38.2, white count 18.4 to 19.6, rising norepinephrine.                                                                                                                                                                                                                                                                                                                           | Does not explain the gap. SVR from body flow was 1,130 to 1,230, as before. Hands and feet cool. Procalcitonin 0.38 to 0.41. Final cultures grew no pathogen.                 |

**High confidence: a shunt.** Four sample pairs show it, and thermodilution, a separate method, gives the same flow ratio. Changing each assumption in turn kept the flow ratio between 1.6 and 2.4. **Probable: the ventricular septum.** The samples place the shunt between the RA port and the PA, not at an exact site. The septum is inferred from the infarct, the murmur and the intact septum on October 30.

**What the data cannot settle:** the site and size of the defect; whether acute mitral regurgitation was also present; whether infection or vasodilation contributed, since norepinephrine was rising; and exact body flow, because oxygen uptake was assumed (125 mL/min/m²), not measured. An error of 25% would put the body index anywhere from 1.3 to 2.3. The receiving center’s findings were not seen.
