# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ETP-118\_RevD.pdf

[Open the file](inputs/ETP-118_RevD.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
DENSMORE ENGINE COOLING, INC.
ETP-118 Rev D
ETP-118 Rev D     Controlled copy on lab server
Page 1
Engine Water Pump: Durability and Before/After Performance Test
Procedure
ETP-118
Revision
D, effective 02/16/2026
Owner
Validation Lab, V. Montgomery
Applies to
Centrifugal engine water pumps for truck, bus and off-highway engines
1. Purpose
To find how much hydraulic performance a water pump loses over a fixed durability exposure, and to check seal
leakage and bearing condition over the same exposure.
2. Samples
2.1
Six production-intent pumps unless the test request says otherwise. Each pump is its own control: post-durability
results are compared with that pump's own baseline.
2.2
A pump removed before full hours is post-tested as removed and reported at the hours it completed. Keep it in
the individual results. Leave it out of the full-hours group means.
3. Sequence
3.1
Receipt and bearing checks. Baseline performance (section 4). Durability (section 5). Bearing checks.
Post-durability performance (section 4).
4. Performance test, stand WPS-2
4.1
Coolant 50/50 ethylene glycol and deionized water by volume. Hold the conditions in Table 1 for two minutes
before each point.
4.2
Run the set speeds on the test request. At each speed take eight flow points: 25, 50, 70, 85, 100, 115, 130 and
145 % of rated flow.
4.3
Record three 10 s scans per point. Read spindle tare torque at each set speed before the run and enter it in the
run log.
4.4
Void scans and points are noted in the run log with the reason. Void readings stay in the export and are not used
in the reduction. A repeated point carries the suffix R and replaces the original.
Table 1. Test conditions
Quantity
Set value
Tolerance, scan average
Pump speed
Per test request
± 1 %
Flow
Per 4.2
± 3 %
Coolant temperature at inlet
90 °C
± 2 °C
Inlet pressure, gauge
100 kPa
± 5 kPa
5. Durability, stand DUR-4
5.1
1,000 running hours, 30 minute cycle: 20 min at rated speed, 6 min at maximum speed, 4 min at idle speed.
Coolant at 105 °C, drive belt load per drawing.
5.2
Catch seal weep in a tared bottle at each pump. Weigh at 24 h and then at stops about 100 h apart. Record
actual hours.
5.3
If the leak rate over an interval exceeds the limit in Table 3, remove the pump at that stop.
6. Data reduction
6.1
Average the valid scans at each point. Reduce from the averages.
6.2
Take coolant density ρ at the measured inlet temperature from Table 2, linear between entries.
6.3
Pump total head, in meters, between the inlet tap (1) and the outlet tap (2), with v the mean velocity in the spool
bore at each tap and z the tap height. Use g = 9.807 m/s².
H = (p2 − p1) / (ρ g) + (v2² − v1²) / (2 g) + (z2 − z1)

--- page 2 of 2 ---
DENSMORE ENGINE COOLING, INC.
ETP-118 Rev D
ETP-118 Rev D     Controlled copy on lab server
Page 2
6.4
Shaft torque is indicated torque less spindle tare. Shaft power P is shaft torque times angular speed.
6.5
Correct every point from measured speed n to set speed ns, and power to coolant density at 90 °C.
Qc = Q (ns/n)      Hc = H (ns/n)²      Pc = P (ns/n)³ (ρ90/ρ)
6.6
For each pump, speed and condition, fit Hc and Pc against Qc by least squares, second order, all eight valid
points. Read H and P at rated flow from the fits.
6.7
Overall efficiency at rated flow, from the fitted values:
η = ρ90 g Q H / P
6.8
Head loss is the drop from baseline as a percentage of baseline. Efficiency loss is baseline less post, in
percentage points.
6.9
Leak rate is the weep mass gained in an interval divided by the running hours in that interval. Total weep is the
sum over all intervals, including the first.
6.10
Compare unrounded results with the limits.
Table 2. Density of 50/50 coolant
Temperature, °C
80
85
90
95
100
Density, kg/m³
1043.0
1039.5
1036.0
1032.5
1029.0
7. Limits
Minimum baseline head and maximum baseline shaft power are on the test request. The limits in Table 3 apply to every
pump. Head loss and efficiency loss apply at each set speed.
Table 3. After-durability limits
Quantity
Limit
Head loss at rated flow
5.0 % maximum
Efficiency loss at rated flow
3.0 points maximum
Leak rate, any interval after the 24 h reading
0.10 g/h maximum
Total weep
40 g maximum
Bearing end play, after
0.15 mm maximum
Hub face runout (TIR), after
0.20 mm maximum
8. Records
8.1
Reduction workbook: measured and corrected values for every point, the fits, the weep reduction, and for each
pump a plot of Hc against Qc with baseline and post curves at each set speed.
8.2
Lab test report on form LF-32. State the result for each pump against each limit, then the result for the test
request.
8.3
Head to 0.01 m, power to 0.001 kW, efficiency and all losses to 0.1, leak rate to 0.001 g/h, weep to 0.1 g.
Revision history
Rev
Date
Change
B
05/09/2022
Added weep bottle method, removed drip count
C
08/21/2024
Head replaces pressure rise as the reported quantity
D
02/16/2026
Added 2.2 for pumps removed early. Tare read at every run
```

## LF-32\_RevC\_Lab\_Test\_Report.docx

[Open the file](inputs/LF-32_RevC_Lab_Test_Report.docx) · Word document, 38 KB

| **Report no.**       | LTR- | **Report date**  |     |
|----------------------|------|------------------|-----|
| **Test request**     |      | **Procedure**    |     |
| **Part no. and rev** |      | **Program**      |     |
| **Part name**        |      | **Requested by** |     |
| **Test dates**       |      | **Build lots**   |     |

#### 1. Result

*\[Meets / does not meet the test request. One short paragraph with the reason.\]*

#### 2. Samples and test

*\[Samples, hours completed, stands, conditions.\]*

#### 3. Results

*\[Tables by pump against each limit. Baseline requirements first, then after-durability limits. Group means. Plots.\]*

#### 4. Void data and deviations

*\[Readings not used and why. Departures from the procedure. "None" if none.\]*

#### 5. Records

*\[Workbook, raw data files, sample location.\]*

|                 | **Name** | **Signature** | **Date** |
|-----------------|----------|---------------|----------|
| **Prepared by** |          |               |          |
| **Reviewed by** |          |               |          |
| **Approved by** |          |               |          |

## TR-26-0417.pdf

[Open the file](inputs/TR-26-0417.pdf) · PDF, 41 KB

```
DENSMORE ENGINE COOLING, INC.
TR-26-0417
Form LF-30 Rev F
Page 1
Laboratory Test Request
Request no.
TR-26-0417
Date opened
08/27/2026
Requested by
Nadia Kelley, Product Engineering
Charge no.
B67-DV-220
Program
B67 medium-duty diesel, 6.7 L
Report needed
11/12/2026
Part
Water pump assembly 22-4170-03 Rev C
Test type
Design validation (DV)
Procedure
ETP-118 Rev D
Priority
2
Purpose
Show that the production-intent pump for B67 holds its hydraulic performance and stays within leakage and bearing
limits over 1,000 h. Result goes in the DV file for the program.
Samples
Six pumps, three from each of two build lots.
Build lot
Serial numbers
26-231
DV-0203, DV-0205, DV-0207
26-238
DV-0211, DV-0214, DV-0216
Rated points and baseline requirements, drawing 22-4170-03 note 14
Set speed, rpm
Rated flow, L/min
Total head, m, minimum
Shaft power, kW, maximum
2000
200
5.40
0.400
3000
300
12.20
1.250
4000
400
21.60
2.900
50/50 coolant at 90 °C. The baseline requirements apply to new pumps only.
Acceptance
All six pumps meet the baseline requirements above and the limits in ETP-118 Table 3.
Deliverables
Lab test report on form LF-32 with reduction workbook. Hold all samples after test. Teardown will be requested
separately.
Approvals
Role
Name
Date
Requester
N. Kelley
08/27/2026
Validation Lab supervisor
D. Stewart
08/28/2026
Lab manager
V. Montgomery
08/31/2026
```

## TR26-0417\_stand\_log.xlsx

[Open the file](inputs/TR26-0417_stand_log.xlsx) · Excel workbook, 14 KB

**Sheet: Samples**

| Sample receipt and status |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TR-26-0417   Pump 22-4170-03 Rev C   Densmore Validation Lab |   |   |   |   |   |   |
| Sample | Build lot | Received | Durability station | Hours completed | Date off durability | Status |
| DV-0203 | 26-231 | 2026-09-02 | DUR-4 stn 1 | 1000.3 | 2026-10-30 | Completed |
| DV-0205 | 26-231 | 2026-09-02 | DUR-4 stn 2 | 1000.3 | 2026-10-30 | Completed |
| DV-0207 | 26-231 | 2026-09-02 | DUR-4 stn 3 | 1000.3 | 2026-10-30 | Completed |
| DV-0211 | 26-238 | 2026-09-02 | DUR-4 stn 4 | 611.7 | 2026-10-12 | Pulled at 611.7 h stop, seal weep over limit (KR). Station blanked off. Post test run as removed. |
| DV-0214 | 26-238 | 2026-09-02 | DUR-4 stn 5 | 1000.3 | 2026-10-30 | Completed |
| DV-0216 | 26-238 | 2026-09-02 | DUR-4 stn 6 | 1000.3 | 2026-10-30 | Completed |
| Serial numbers are the last four digits etched on the housing boss. All six held in the lab cage, rack C2, pending teardown. |   |   |   |   |   |   |

**Sheet: Stand WPS-2**

| Stand WPS-2 setup and instruments |   |   |   |
|---|---|---|---|
| TR-26-0417   Pump 22-4170-03 Rev C   Densmore Validation Lab |   |   |   |
| Item | Value | Unit | Note |
| Inlet spool bore at pressure tap | 52.5 | mm | Spool WPS2-IN-07 |
| Outlet spool bore at pressure tap | 40.9 | mm | Spool WPS2-OUT-04 |
| Outlet tap height above inlet tap | 215 | mm | Transducers flush mounted at tap centerlines |
| Pulley ratio | 1:1 |   | Direct drive through spindle and torque meter, no belt |
| Coolant | 50/50 | vol | Ethylene glycol / DI water, refractometer 50 % on 09/08, 50 % on 10/14, 51 % on 11/04 |
| Loop volume | 62 | L |   |
| Same spools used for baseline and post-durability runs. |   |   |   |
| Channel | Instrument / ID | Range | Cal due |
| N | Spindle encoder, EN-118 | 0-8000 rpm | 2027-03-12 |
| Q | Magnetic flow meter, FM-206 | 0-900 L/min | 2027-01-22 |
| P\_IN | Pressure transducer, PT-341 | 0-200 kPa(g) | 2027-02-05 |
| P\_OUT | Pressure transducer, PT-342 | 0-500 kPa(g) | 2027-02-05 |
| T\_IN | RTD, TE-077 | 0-150 degC | 2027-04-30 |
| TQ\_IND | Torque meter, TQ-053 | 0-20 N.m | 2026-12-18 |
| Weep bottles | Balance, BA-019 | 0-620 g | 2027-05-14 |
| End play / TIR | Dial indicator, DI-262 | 0-5 mm | 2027-06-08 |

**Sheet: Run log**

| WPS-2 run log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| TR-26-0417   Pump 22-4170-03 Rev C   Densmore Validation Lab |   |   |   |   |   |   |   |   |   |   |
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

**Sheet: Durability log**

| DUR-4 weep bottle readings |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TR-26-0417   Pump 22-4170-03 Rev C   Densmore Validation Lab |   |   |   |   |   |   |   |   |   |   |   |
|   | DV-0203 | DV-0205 | DV-0207 | DV-0211 | DV-0214 | DV-0216 |   |   |   |   |   |
| Bottle no. | W-11 | W-12 | W-13 | W-14 | W-15 | W-16 |   |   |   |   |   |
| Bottle empty, g | 84.31 | 83.96 | 84.52 | 84.07 | 83.88 | 84.4 |   |   |   |   |   |
| Bottle plus weep, g. Bottles emptied, dried and refitted at every stop. |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Date | Time | Total hours | DV-0203 | DV-0205 | DV-0207 | DV-0211 | DV-0214 | DV-0216 | Oper. | Remarks |
| 1 | 2026-09-15 | 08:40 | 24.2 | 85.12 | 84.96 | 85.18 | 84.91 | 84.94 | 85.37 | KR |   |
| 2 | 2026-09-18 | 14:00 | 100.6 | 85.51 | 85.55 | 85.45 | 85.52 | 85.78 | 85.73 | KA |   |
| 3 | 2026-09-23 | 09:10 | 199.1 | 85.63 | 85.73 | 85.6 | 86.42 | 86.58 | 86.38 | KR |   |
| 4 | 2026-09-28 | 08:30 | 302.4 | 85.61 | 85.92 | 85.81 | 86.95 | 86.26 | 86.31 | KR | Drive belt retensioned |
| 5 | 2026-10-02 | 09:00 | 398 | 85.76 | 85.73 | 85.64 | 88.05 | 86.76 | 86.66 | KA |   |
| 6 | 2026-10-07 | 08:45 | 505.3 | 85.79 | 86.28 | 86.03 | 92.31 | 87.12 | 86.79 | KR |   |
| 7 | 2026-10-12 | 09:15 | 611.7 | 86.08 | 86.13 | 85.94 | 116.49 | 87.1 | 87 | KR | DV-0211 pulled, see Samples |
| 8 | 2026-10-16 | 10:30 | 702.5 | 85.74 | 86.16 | 85.64 | - | 86.78 | 86.53 | KA |   |
| 9 | 2026-10-21 | 08:50 | 801.2 | 85.82 | 86.14 | 86.06 | - | 87.22 | 87.06 | KR | Coolant level topped 0.4 L |
| 10 | 2026-10-26 | 08:20 | 899.8 | 86.03 | 86.45 | 85.9 | - | 87.36 | 87.13 | KR |   |
| 11 | 2026-10-30 | 14:00 | 1000.3 | 86.03 | 86.51 | 86.2 | - | 87.64 | 87.39 | KA |   |
| Durability started 09/14/2026 07:50 at 0.0 h. Cycle per ETP-118 section 5. Hours are running hours from the stand hour meter. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dimensional**

| Bearing and hub checks, mm |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TR-26-0417   Pump 22-4170-03 Rev C   Densmore Validation Lab |   |   |   |   |   |   |   |
| Sample | End play before | End play after | Hub TIR before | Hub TIR after | Checked before | Checked after | Oper. |
| DV-0203 | 0.06 | 0.09 | 0.05 | 0.07 | 2026-09-03 | 2026-11-02 | KA |
| DV-0205 | 0.05 | 0.08 | 0.06 | 0.09 | 2026-09-03 | 2026-11-02 | KA |
| DV-0207 | 0.06 | 0.1 | 0.04 | 0.07 | 2026-09-03 | 2026-11-02 | KA |
| DV-0211 | 0.07 | 0.12 | 0.06 | 0.11 | 2026-09-03 | 2026-10-13 | KA |
| DV-0214 | 0.05 | 0.09 | 0.07 | 0.1 | 2026-09-03 | 2026-11-02 | KA |
| DV-0216 | 0.07 | 0.13 | 0.05 | 0.08 | 2026-09-03 | 2026-11-02 | KA |
| End play at 100 N push-pull. TIR on hub face at 40 mm radius. |   |   |   |   |   |   |   |

## WPS2\_TR26-0417\_baseline.csv

[Open the file](inputs/WPS2_TR26-0417_baseline.csv) · CSV table, 39 KB

| Stand | WPS-2 Water pump performance |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test request | TR-26-0417 |   |   |   |   |   |   |   |   |   |   |   |   |
| Export | BASELINE PERFORMANCE |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported | 09/10/2026 16:02 |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s average, 3 scans per point |   |   |   |   |   |   |   |   |   |   |   |   |
| Note | TQ\_IND is indicated torque at the spindle meter, tare not removed |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | SAMPLE | TIMESTAMP | N\_SET | PT | SCAN | Q\_SET | N | Q | P\_IN | P\_OUT | T\_IN | TQ\_IND | STATUS |
|   |   |   | rpm |   |   | L/min | rpm | L/min | kPa(g) | kPa(g) | degC | N.m |   |
| 26-1181 | DV-0203 | 09/08/2026 08:26:00 | 2000 | 1 | 1 | 50 | 2003.9 | 49.9 | 99.06 | 166.71 | 89.19 | 1.339 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:26:10 | 2000 | 1 | 2 | 50 | 2006.4 | 49.9 | 99.22 | 167.09 | 89.26 | 1.345 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:26:20 | 2000 | 1 | 3 | 50 | 2005.5 | 49.9 | 99.71 | 167.49 | 89.12 | 1.341 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:30:31 | 2000 | 2 | 1 | 100 | 2001.1 | 100.6 | 102.13 | 167.30 | 90.43 | 1.561 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:30:41 | 2000 | 2 | 2 | 100 | 2001.0 | 100.7 | 99.25 | 164.40 | 90.35 | 1.560 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:30:51 | 2000 | 2 | 3 | 100 | 1999.9 | 100.7 | 99.54 | 164.63 | 90.29 | 1.558 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:34:45 | 2000 | 3 | 1 | 140 | 2002.7 | 140.3 | 98.99 | 161.15 | 89.42 | 1.728 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:34:55 | 2000 | 3 | 2 | 140 | 2003.0 | 139.9 | 100.20 | 162.35 | 89.40 | 1.729 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:35:05 | 2000 | 3 | 3 | 140 | 2002.3 | 139.9 | 99.77 | 161.94 | 89.44 | 1.729 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:38:46 | 2000 | 4 | 1 | 170 | 2004.6 | 169.2 | 100.56 | 159.46 | 89.86 | 1.844 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:38:56 | 2000 | 4 | 2 | 170 | 2004.0 | 169.5 | 99.90 | 158.70 | 90.00 | 1.846 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:39:06 | 2000 | 4 | 3 | 170 | 2004.0 | 169.3 | 98.82 | 157.62 | 89.86 | 1.840 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:43:12 | 2000 | 5 | 1 | 200 | 2004.1 | 199.7 | 99.67 | 153.99 | 90.13 | 1.958 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:43:22 | 2000 | 5 | 2 | 200 | 2004.7 | 200.5 | 99.46 | 153.87 | 90.08 | 1.961 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:43:32 | 2000 | 5 | 3 | 200 | 2004.2 | 201.0 | 100.40 | 154.75 | 90.15 | 1.962 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:47:19 | 2000 | 6 | 1 | 230 | 2002.5 | 230.6 | 98.77 | 148.45 | 90.34 | 2.063 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:47:29 | 2000 | 6 | 2 | 230 | 2002.7 | 229.3 | 100.02 | 149.62 | 90.35 | 2.064 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:47:39 | 2000 | 6 | 3 | 230 | 2003.1 | 229.9 | 99.31 | 149.08 | 90.39 | 2.062 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:51:25 | 2000 | 7 | 1 | 260 | 2004.0 | 259.1 | 100.62 | 144.75 | 89.86 | 2.165 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:51:35 | 2000 | 7 | 2 | 260 | 2003.7 | 258.8 | 99.93 | 144.04 | 89.91 | 2.164 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:51:45 | 2000 | 7 | 3 | 260 | 2004.3 | 258.7 | 100.04 | 144.21 | 89.84 | 2.164 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:55:59 | 2000 | 8 | 1 | 290 | 2002.8 | 287.7 | 99.57 | 137.57 | 89.75 | 2.237 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:56:09 | 2000 | 8 | 2 | 290 | 2003.4 | 288.7 | 99.67 | 137.61 | 89.69 | 2.235 | OK |
| 26-1181 | DV-0203 | 09/08/2026 08:56:19 | 2000 | 8 | 3 | 290 | 2003.8 | 288.7 | 100.33 | 138.31 | 89.70 | 2.237 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:16:00 | 3000 | 1 | 1 | 75 | 3004.0 | 75.0 | 100.88 | 255.86 | 89.43 | 2.524 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:16:10 | 3000 | 1 | 2 | 75 | 3004.6 | 75.0 | 99.66 | 254.55 | 89.42 | 2.527 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:16:20 | 3000 | 1 | 3 | 75 | 3004.8 | 74.9 | 99.01 | 254.06 | 89.49 | 2.525 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:20:10 | 3000 | 2 | 1 | 150 | 3007.8 | 147.5 | 97.68 | 247.69 | 89.84 | 3.005 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:20:20 | 3000 | 2 | 2 | 150 | 3007.2 | 148.3 | 98.59 | 248.46 | 89.74 | 3.001 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:20:30 | 3000 | 2 | 3 | 150 | 3007.0 | 148.2 | 99.71 | 249.61 | 89.82 | 3.001 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:24:43 | 3000 | 3 | 1 | 210 | 3011.1 | 209.1 | 99.71 | 242.73 | 89.78 | 3.390 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:24:53 | 3000 | 3 | 2 | 210 | 3009.2 | 209.1 | 99.39 | 242.28 | 89.79 | 3.380 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:25:03 | 3000 | 3 | 3 | 210 | 3009.8 | 209.2 | 100.20 | 243.17 | 89.84 | 3.388 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:29:18 | 3000 | 4 | 1 | 255 | 3009.7 | 254.6 | 100.12 | 235.83 | 88.94 | 3.659 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:29:28 | 3000 | 4 | 2 | 255 | 3010.4 | 254.4 | 99.91 | 235.69 | 88.93 | 3.664 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:29:38 | 3000 | 4 | 3 | 255 | 3006.9 | 253.3 | 99.85 | 235.34 | 88.80 | 3.655 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:33:57 | 3000 | 5 | 1 | 300 | 3007.7 | 299.1 | 100.37 | 226.20 | 89.02 | 3.903 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:34:07 | 3000 | 5 | 2 | 300 | 3009.6 | 299.6 | 99.95 | 225.70 | 89.17 | 3.912 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:34:17 | 3000 | 5 | 3 | 300 | 3009.5 | 299.3 | 100.61 | 226.56 | 89.08 | 3.905 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:38:02 | 3000 | 6 | 1 | 345 | 3004.0 | 340.2 | 100.21 | 215.93 | 89.56 | 4.122 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:38:12 | 3000 | 6 | 2 | 345 | 3006.2 | 341.9 | 100.51 | 216.22 | 89.52 | 4.123 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:38:22 | 3000 | 6 | 3 | 345 | 3004.0 | 340.7 | 101.12 | 216.72 | 89.52 | 4.122 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:42:33 | 3000 | 7 | 1 | 390 | 2999.4 | 389.4 | 99.65 | 200.77 | 89.43 | 4.356 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:42:43 | 3000 | 7 | 2 | 390 | 3000.8 | 390.1 | 99.35 | 200.49 | 89.54 | 4.366 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:42:53 | 3000 | 7 | 3 | 390 | 3001.1 | 390.4 | 99.91 | 201.15 | 89.39 | 4.366 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:47:10 | 3000 | 8 | 1 | 435 | 3006.6 | 435.2 | 99.87 | 187.12 | 89.77 | 4.578 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:47:20 | 3000 | 8 | 2 | 435 | 3007.4 | 435.0 | 99.82 | 187.14 | 89.75 | 4.571 | OK |
| 26-1182 | DV-0203 | 09/08/2026 09:47:30 | 3000 | 8 | 3 | 435 | 3007.7 | 436.0 | 99.93 | 187.34 | 89.80 | 4.578 | OK |
| 26-1183 | DV-0203 | 09/08/2026 10:04:00 | 4000 | 1 | 1 | 100 | 4002.2 | 100.0 | 99.17 | 376.26 | 89.46 | 4.139 | OK |
| 26-1183 | DV-0203 | 09/08/2026 10:04:10 | 4000 | 1 | 2 | 100 | 3999.7 | 99.7 | 99.51 | 375.88 | 89.64 | 4.139 | OK |
| 26-1183 | DV-0203 | 09/08/2026 10:04:20 | 4000 | 1 | 3 | 100 | 4002.2 | 99.6 | 98.86 | 375.43 | 89.46 | 4.141 | OK |
| 26-1183 | DV-0203 | 09/08/2026 10:08:14 | 4000 | 2 | 1 | 200 | 4010.4 | 200.0 | 100.56 | 370.00 | 89.57 | 5.031 | OK |

… (384 more rows in the original file)

## WPS2\_TR26-0417\_post-durability.csv

[Open the file](inputs/WPS2_TR26-0417_post-durability.csv) · CSV table, 39 KB

| Stand | WPS-2 Water pump performance |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test request | TR-26-0417 |   |   |   |   |   |   |   |   |   |   |   |   |
| Export | POST-DURABILITY PERFORMANCE |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported | 11/06/2026 12:11 |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s average, 3 scans per point |   |   |   |   |   |   |   |   |   |   |   |   |
| Note | TQ\_IND is indicated torque at the spindle meter, tare not removed |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | SAMPLE | TIMESTAMP | N\_SET | PT | SCAN | Q\_SET | N | Q | P\_IN | P\_OUT | T\_IN | TQ\_IND | STATUS |
|   |   |   | rpm |   |   | L/min | rpm | L/min | kPa(g) | kPa(g) | degC | N.m |   |
| 26-1304 | DV-0211 | 10/14/2026 09:11:00 | 2000 | 1 | 1 | 50 | 1984.2 | 49.9 | 99.33 | 163.62 | 90.05 | 1.330 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:11:10 | 2000 | 1 | 2 | 50 | 1984.1 | 50.0 | 100.37 | 164.60 | 90.12 | 1.333 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:11:20 | 2000 | 1 | 3 | 50 | 1984.1 | 50.0 | 100.67 | 164.90 | 90.14 | 1.331 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:15:04 | 2000 | 2 | 1 | 100 | 1988.9 | 99.8 | 99.95 | 162.15 | 89.36 | 1.547 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:15:14 | 2000 | 2 | 2 | 100 | 1989.5 | 100.1 | 99.84 | 161.94 | 89.43 | 1.547 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:15:24 | 2000 | 2 | 3 | 100 | 1989.6 | 99.9 | 100.02 | 162.18 | 89.39 | 1.548 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:19:05 | 2000 | 3 | 1 | 140 | 1987.4 | 139.8 | 98.54 | 157.06 | 90.61 | 1.711 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:19:15 | 2000 | 3 | 2 | 140 | 1986.8 | 139.6 | 98.72 | 157.17 | 90.47 | 1.711 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:19:25 | 2000 | 3 | 3 | 140 | 1987.5 | 140.1 | 100.75 | 159.14 | 90.60 | 1.716 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:23:36 | 2000 | 4 | 1 | 170 | 1986.3 | 168.5 | 99.65 | 155.12 | 90.58 | 1.815 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:23:46 | 2000 | 4 | 2 | 170 | 1985.8 | 168.6 | 99.76 | 155.13 | 90.59 | 1.817 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:23:56 | 2000 | 4 | 3 | 170 | 1984.9 | 169.2 | 101.47 | 156.81 | 90.62 | 1.815 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:28:12 | 2000 | 5 | 1 | 200 | 1984.9 | 199.9 | 99.79 | 150.82 | 89.90 | 1.937 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:28:22 | 2000 | 5 | 2 | 200 | 1984.5 | 199.7 | 100.04 | 151.09 | 89.90 | 1.929 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:28:32 | 2000 | 5 | 3 | 200 | 1985.0 | 199.4 | 99.09 | 150.14 | 89.89 | 1.931 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:32:13 | 2000 | 6 | 1 | 230 | 1990.1 | 230.4 | 100.39 | 146.88 | 91.36 | 2.043 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:32:23 | 2000 | 6 | 2 | 230 | 1988.9 | 230.3 | 100.95 | 147.50 | 91.33 | 2.043 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:32:33 | 2000 | 6 | 3 | 230 | 1989.5 | 230.4 | 100.61 | 147.10 | 91.23 | 2.043 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:36:40 | 2000 | 7 | 1 | 260 | 1988.2 | 257.3 | 99.12 | 140.51 | 89.95 | 2.133 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:36:50 | 2000 | 7 | 2 | 260 | 1987.3 | 258.1 | 99.79 | 141.12 | 90.00 | 2.126 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:37:00 | 2000 | 7 | 3 | 260 | 1988.9 | 257.4 | 99.22 | 140.64 | 90.04 | 2.133 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:41:16 | 2000 | 8 | 1 | 290 | 1986.2 | 290.9 | 100.26 | 134.84 | 91.33 | 2.219 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:41:26 | 2000 | 8 | 2 | 290 | 1987.3 | 290.8 | 101.02 | 135.68 | 91.26 | 2.228 | OK |
| 26-1304 | DV-0211 | 10/14/2026 09:41:36 | 2000 | 8 | 3 | 290 | 1986.0 | 290.2 | 100.55 | 135.19 | 91.30 | 2.219 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:06:00 | 3000 | 1 | 1 | 75 | 2982.7 | 74.3 | 99.88 | 247.77 | 90.06 | 2.478 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:06:10 | 3000 | 1 | 2 | 75 | 2982.7 | 74.3 | 100.96 | 248.66 | 90.07 | 2.482 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:06:20 | 3000 | 1 | 3 | 75 | 2983.3 | 74.6 | 100.31 | 248.24 | 90.11 | 2.478 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:10:11 | 3000 | 2 | 1 | 150 | 2986.0 | 148.6 | 98.94 | 241.58 | 89.69 | 2.979 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:10:21 | 3000 | 2 | 2 | 150 | 2984.8 | 148.5 | 100.41 | 242.97 | 89.75 | 2.973 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:10:31 | 3000 | 2 | 3 | 150 | 2985.9 | 148.2 | 101.10 | 243.62 | 89.82 | 2.978 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:14:37 | 3000 | 3 | 1 | 210 | 2979.8 | 208.8 | 101.08 | 235.77 | 89.74 | 3.340 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:14:47 | 3000 | 3 | 2 | 210 | 2979.0 | 208.6 | 99.81 | 234.23 | 89.71 | 3.348 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:14:57 | 3000 | 3 | 3 | 210 | 2979.8 | 208.9 | 99.91 | 234.54 | 89.76 | 3.348 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:18:37 | 3000 | 4 | 1 | 255 | 2984.1 | 254.5 | 100.24 | 227.13 | 89.92 | 3.610 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:18:47 | 3000 | 4 | 2 | 255 | 2981.0 | 254.7 | 99.72 | 226.35 | 90.04 | 3.600 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:18:57 | 3000 | 4 | 3 | 255 | 2983.4 | 254.8 | 100.04 | 226.75 | 89.99 | 3.607 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:23:11 | 3000 | 5 | 1 | 300 | 2985.1 | 303.5 | 100.43 | 217.79 | 90.09 | 3.888 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:23:21 | 3000 | 5 | 2 | 300 | 2985.5 | 303.4 | 99.48 | 216.99 | 90.11 | 3.886 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:23:31 | 3000 | 5 | 3 | 300 | 2982.6 | 303.0 | 99.70 | 217.03 | 90.05 | 3.871 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:27:30 | 3000 | 6 | 1 | 345 | 2978.7 | 341.9 | 100.76 | 208.33 | 90.32 | 4.059 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:27:40 | 3000 | 6 | 2 | 345 | 2978.9 | 342.0 | 99.79 | 207.33 | 90.39 | 4.055 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:27:50 | 3000 | 6 | 3 | 345 | 2978.4 | 343.1 | 100.45 | 207.83 | 90.52 | 4.053 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:32:09 | 3000 | 7 | 1 | 390 | 2981.8 | 388.1 | 99.79 | 195.47 | 90.04 | 4.281 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:32:19 | 3000 | 7 | 2 | 390 | 2983.5 | 386.4 | 99.05 | 194.90 | 90.11 | 4.287 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:32:29 | 3000 | 7 | 3 | 390 | 2980.1 | 388.4 | 99.46 | 194.86 | 90.05 | 4.274 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:36:42 | 3000 | 8 | 1 | 435 | 2974.9 | 432.4 | 102.38 | 183.40 | 89.92 | 4.476 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:36:52 | 3000 | 8 | 2 | 435 | 2976.2 | 432.9 | 99.73 | 180.87 | 89.88 | 4.481 | OK |
| 26-1305 | DV-0211 | 10/14/2026 10:37:02 | 3000 | 8 | 3 | 435 | 2976.6 | 434.1 | 100.31 | 181.48 | 89.86 | 4.483 | OK |
| 26-1306 | DV-0211 | 10/14/2026 11:02:00 | 4000 | 1 | 1 | 100 | 3985.4 | 100.0 | 99.32 | 363.77 | 89.76 | 4.110 | OK |
| 26-1306 | DV-0211 | 10/14/2026 11:02:10 | 4000 | 1 | 2 | 100 | 3987.5 | 100.3 | 98.17 | 363.12 | 89.74 | 4.115 | OK |
| 26-1306 | DV-0211 | 10/14/2026 11:02:20 | 4000 | 1 | 3 | 100 | 3983.5 | 100.2 | 100.71 | 365.56 | 89.74 | 4.104 | OK |
| 26-1306 | DV-0211 | 10/14/2026 11:06:33 | 4000 | 2 | 1 | 200 | 3979.8 | 200.8 | 101.71 | 355.64 | 90.00 | 4.985 | OK |

… (381 more rows in the original file)
