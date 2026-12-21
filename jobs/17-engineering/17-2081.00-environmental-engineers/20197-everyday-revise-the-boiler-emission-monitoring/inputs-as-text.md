# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Annual\_Plan\_Review\_2026-05-12.docx

[Open the file](inputs/Annual_Plan_Review_2026-05-12.docx) · Word document, 37 KB

**CEMS QA/QC Plan: annual review, 2026**

Document reviewed: KFES-MU-QAP-001, Rev. 4  
Reviewed by: Jerry Hamilton, CEMS Technician, with John Rose, Plant Manager  
Date: May 12, 2026  
To: Sophia Harrison

We compared Rev. 4 with how the plant runs today. Anything not listed is still correct. For the Boiler 2 equipment, use the Halvorsen commissioning report. Cylinders, audits and spare parts are in the workbook.

| **Plan section** | **What has changed**                                                                                                                                                                                                                                                      |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.3, App. E      | Josiah Adams retired on February 27, 2026. Jerry Hamilton is CEMS Technician from that date. Same telephone, 603-555-0149.                                                                                                                                                |
| 1.3, App. E      | There is no named backup now. The shift supervisor on duty is the backup. Control room telephone 603-555-0140, staffed at all hours.                                                                                                                                      |
| 1.3, App. E      | Arjun Le’s title is now Associate Director, EHS Compliance. Telephone unchanged.                                                                                                                                                                                          |
| 2.1, 2.2         | Boiler 1 equipment, spans and serial numbers are the same as Rev. 4. Response time checked again in February: 105 seconds.                                                                                                                                                |
| 3.1              | Boiler 1 daily check moved from 06:00 to 05:00 on April 15. Boiler 2 runs at 05:30.                                                                                                                                                                                       |
| 3.1, 4.2         | On Boiler 1 all calibration and audit gas goes in at the probe, upstream of the probe filter. This has always been the case. Rev. 4 just says “port”.                                                                                                                     |
| 3.3              | If drift is above the specification on two days in a row, we open a log entry and look for the cause, even if no adjustment is required. We would like this written into the plan.                                                                                        |
| 4.1              | Boiler 1 CGA for Q2 is planned for June 9, 2026. Nubanusit is booked for the Boiler 1 RATA on August 18, 2026.                                                                                                                                                            |
| 4.2              | Each audit point is run three times, alternating between point 1 and point 2.                                                                                                                                                                                             |
| 5                | Boiler 1 tasks and intervals are unchanged. Minimum stock for Boiler 1 parts is now lower. See the workbook.                                                                                                                                                              |
| 6.6              | The CEMS log has been electronic (StackLedger log module) since January 5, 2026. Audit forms, certificates and corrective action reports are scanned to the plant document system within five working days. Older paper binders stay in the shelter until five years old. |
| 6.6              | The DAHS database is now backed up every night to the University server. The weekly external drive backup has stopped.                                                                                                                                                    |
| 7, App. E        | Field service: Corvane for Boiler 1 (603-555-0181), Halvorsen for Boiler 2 (603-555-0190, 24 hours).                                                                                                                                                                      |
| 8                | Halvorsen course completed April 16 and 17 by Jerry Hamilton, John Rose and all four shift supervisors. Jerry completed the Corvane course in March 2023. Rev. 5 refresher will be held before the plan takes effect.                                                     |

Signed: J. Hamilton, 5/12/2026 J. Rose, 5/12/2026

## Boiler2\_CEMS\_Commissioning\_Report\_FS-26-0418.pdf

[Open the file](inputs/Boiler2_CEMS_Commissioning_Report_FS-26-0418.pdf) · PDF, 41 KB

```
--- page 1 of 3 ---
HALVORSEN INSTRUMENTS
Field Service, Northeast Region
Report FS-26-0418
May 1, 2026
Commissioning report FS-26-0418, Massabesic University Boiler 2
Page 1
Commissioning Report: Boiler 2 CEMS
Customer: Massabesic University, Central Utility Plant, Manchester, NH
Operator: Kelley Falls Energy Services, Inc. (John Rose, Plant Manager)
Prepared by: Jin Ward, Senior Field Service Engineer, 603-555-0194
1. Work completed
The Corvane 910/930/950 analyzers, probe, sample line and chiller on Boiler 2 were removed and replaced
with a Halvorsen HX-400 series extractive system between April 13 and April 16, 2026. The boiler was off line.
The seven-day drift test ran from April 20 to April 26 with the boiler on natural gas. Nubanusit Source Testing
performed the certification RATA on April 28. Plant staff performed the high range cylinder gas audit on April
29.
2. Analyzers
Parameter
Model
Principle
Range
Serial no.
Response,
95%*
NOx
HX-420
Chemiluminescence, heated
molybdenum NO2 converter
Dual: 0–100 and
0–200 ppm
HX420-25-1187
68 s
CO
HX-430
Gas filter correlation infrared
0–200 ppm
HX430-25-0932
74 s
O2
HX-450
Paramagnetic
0–25%
HX450-25-0611
61 s
* Measured with gas introduced at the probe, upscale and downscale, longer time shown. Both NOx ranges are the same.
3. Sample system
Heated probe HXP-12 with 2-micron sintered filter, serial HXP12-25-0340. Heated line, 85 ft, set at 320 °F.
Two-stage chiller set at 36 °F (alarm at 41 °F). Sample flow is 0.8 L/min to each analyzer. The PLC runs an
automatic probe blowback with instrument air every 4 hours for 60 seconds, and holds the readings for 3
minutes afterward while the sample recovers.
Calibration and audit gases enter at the probe, upstream of the filter, through one manifold. Gas therefore
passes through every part of the system that the stack sample passes through.
4. NOx range switching
The analyzer reports both ranges to the PLC all the time. The PLC records the low range on natural gas and the
high range on ULSD, using the fuel selector position. If the low range reading goes above 95 ppm on natural
gas, the PLC records the high range until the reading has stayed below 85 ppm for 5 minutes.
5. PLC and DAHS
StackLedger was upgraded from version 6.2 to 7.1 on April 15. The upgrade covers both boilers. Emission
equations and F factors were checked and did not change. Two status codes were added for Boiler 2: H (valid,
NOx high range in use; included in averages) and B (probe blowback and recovery; not included in averages).
The PLC holds 30 days of one-minute averages, as before.
6. Daily calibration sequence
Starts at 05:30. Boiler 1 starts at 05:00 so the two do not overlap. Each gas is held for 4 minutes and the last
minute is averaged.

--- page 2 of 3 ---
Commissioning report FS-26-0418, Massabesic University Boiler 2
Page 2
Step
Gas
Analyzers checked
1
Zero nitrogen
NOx low, NOx high, CO, O2 (zero level)
2
NOx 84.6 ppm
NOx low range (high level)
3
NOx 171 ppm / CO 168 ppm blend
NOx high range and CO (high level)
4
O2 20.9%
O2 (high level)
7. Seven-day drift test
Analyzer response minus cylinder value, read at the probe. Units are ppm, or percent O2 for oxygen. No
adjustments were made during the test.
Date
NOx low
zero
NOx low
high
NOx high
zero
NOx high
high
CO zero
CO high
O2 zero
O2 high
Apr 20
0.0
-0.5
+0.2
+2.0
+1.1
+1.1
0.0
-0.03
Apr 21
-0.2
-0.9
-0.8
-2.8
+0.7
-0.2
+0.04
-0.16
Apr 22
+0.1
0.0
+0.3
-0.4
+0.6
+1.9
+0.05
-0.23
Apr 23
-0.4
+1.1
+1.3
+0.8
-0.2
+2.3
+0.01
+0.02
Apr 24
+0.5
+0.1
-0.9
-1.0
+0.4
-1.6
+0.02
-0.06
Apr 25
+0.2
-0.4
+0.5
-0.5
-0.8
+1.0
+0.01
+0.02
Apr 26
-0.5
-0.4
+0.5
+0.4
-0.8
+2.4
+0.02
0.0
Largest
0.5
1.1
1.3
2.8
1.1
2.4
0.05
0.23
Allowed
2.5
2.5
5.0
5.0
10.0
10.0
0.5
0.5
All results are within the performance specifications.
8. Recommended maintenance, HX-400 series
Interval
Task
Limit or setting
Daily
Check alarms, sample flow, heated line and chiller
temperature
0.8 ± 0.1 L/min; 320 ± 15 °F; 34 to 39 °F
Weekly
Check blowback air supply and confirm blowback cycle in
PLC log
60 to 80 psig
Weekly
Check cylinder pressures; inspect condensate pump
150 psig minimum; no carryover
Monthly
Replace inline particulate filter; clean cabinet fan filters
Clean
Monthly
Check HX-420 ozone flow and reaction cell vacuum
75 to 90 mL/min; below 5 in. Hg absolute
Quarterly
NO2 converter efficiency test, HX-420
90% or more; plan replacement below 94%
Quarterly
System leak check with nitrogen at the probe
O2 reading 0.2% or less
Quarterly
Replace condensate pump tubing
No cracks or flattening
Semiannual
Replace probe filter and O-rings
HXP-12-F kit
Semiannual
Inspect PLC range switching: simulate 96 ppm and 84 ppm,
and ULSD selector
Switches at 95 ppm; returns below 85 ppm
after 5 min
Annual
Replace ozone scrubber and dryer, HX-420; rebuild sample
pump
Flow and vacuum restored
Annual
Replace infrared source, HX-430; clean optical bench
Reference signal 70% or more of new
Annual
Multi-point linearity check, all ranges
Within 2% of span
Every 2 years
Replace NO2 converter, HX-420
98% or more after replacement

--- page 3 of 3 ---
Commissioning report FS-26-0418, Massabesic University Boiler 2
Page 3
9. Spare parts delivered April 16, 2026
Part
Part no.
Quantity delivered
Recommended minimum
stock
Probe filter and O-ring kit
HXP-12-F
3
2
Inline particulate filter (pack of 10)
HX-4005
3
2
Condensate pump tubing set
HX-4012
4
2
Sample pump rebuild kit
HX-4020
1
1
Ozone scrubber and dryer kit
HX-4207
1
1
NO2 converter, molybdenum
HX-4210
1
1
Infrared source
HX-4303
1
1
Solenoid valve, calibration manifold
HX-4031
2
2
Blowback solenoid valve
HX-4033
1
1
10. Training
HX-400 operator and maintenance course, April 16 and 17, 2026: Jerry Hamilton, John Rose and four shift
supervisors. Field service is available 24 hours at 603-555-0190.
```

## CEMS\_Cylinders\_Audits\_Parts.xlsx

[Open the file](inputs/CEMS_Cylinders_Audits_Parts.xlsx) · Excel workbook, 23 KB

**Sheet: Cylinders**

| Calibration and audit gas cylinders, Central Utility Plant |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Updated by J. Hamilton 5/12/2026. EPA Protocol gases except zero nitrogen. Supplier: Contoocook Specialty Gas. |   |   |   |   |   |   |   |   |   |   |   |
| Cylinder no. | Use | System | NOx, ppm | CO, ppm | O2, % | Balance | Certified | Expires | Pressure 5/11/2026, psig | Status | Remarks |
| CSG-72240 | Daily zero | Boiler 1 |   |   |   | N2 zero grade |   |   | 1150 | In service |   |
| CSG-58116 | Daily high | Boiler 1 | 405 | 402 |   | N2 | 2024-10-29 | 2027-10-29 | 640 | In service |   |
| CSG-38204 | Daily high | Boiler 1 |   |   | 20.9 | N2 | 2020-04-02 | 2028-04-02 | 710 | In service |   |
| CSG-44310 | CGA point 1 | Boiler 1 | 124 | 126 |   | N2 | 2023-09-14 | 2026-09-14 | 880 | In service | Shared with Boiler 2 until April 2026. Replacement on order, PO 26-1173, due July |
| CSG-53702 | CGA point 2 | Boiler 1 | 276 | 274 |   | N2 | 2024-05-08 | 2027-05-08 | 1020 | In service | Shared with Boiler 2 until April 2026 |
| CSG-39115 | CGA point 1 | Boilers 1 and 2 |   |   | 5.02 | N2 | 2021-08-09 | 2029-08-09 | 930 | In service |   |
| CSG-39118 | CGA point 2 | Boilers 1 and 2 |   |   | 10.04 | N2 | 2021-08-09 | 2029-08-09 | 905 | In service |   |
| CSG-72251 | Daily zero | Boiler 2 |   |   |   | N2 zero grade |   |   | 1870 | In service |   |
| CSG-66031 | Daily high, NOx low range | Boiler 2 | 84.6 |   |   | N2 | 2026-03-24 | 2029-03-24 | 1905 | In service |   |
| CSG-66034 | Daily high, NOx high range and CO | Boiler 2 | 171 | 168 |   | N2 | 2026-03-24 | 2029-03-24 | 1890 | In service |   |
| CSG-38207 | Daily high | Boiler 2 |   |   | 20.9 | N2 | 2020-04-02 | 2028-04-02 | 690 | In service |   |
| CSG-66040 | CGA point 1, NOx low range | Boiler 2 | 25.2 |   |   | N2 | 2026-03-25 | 2029-03-25 | 2000 | In service |   |
| CSG-66041 | CGA point 2, NOx low range | Boiler 2 | 55.3 |   |   | N2 | 2026-03-25 | 2029-03-25 | 2000 | In service |   |
| CSG-66045 | CGA point 1, NOx high range and CO | Boiler 2 | 50.4 | 50.1 |   | N2 | 2026-03-26 | 2029-03-26 | 1940 | In service | First used 4/29/2026 |
| CSG-66046 | CGA point 2, NOx high range and CO | Boiler 2 | 111 | 109 |   | N2 | 2026-03-26 | 2029-03-26 | 1935 | In service | First used 4/29/2026 |
| CSG-58119 | Daily high | Boiler 2 | 409 | 398 |   | N2 | 2024-10-29 | 2027-10-29 | 610 | Returned 4/22/2026 | Wrong range for new analyzers |
| CSG-40962 | CGA point 2 | Boilers 1 and 2 | 271 | 277 |   | N2 | 2021-05-06 | 2024-05-06 |   | Returned 5/14/2024 | Expired |
| CSG-41877 | Daily high | Boiler 1 | 408 | 399 |   | N2 | 2021-11-18 | 2024-11-18 |   | Returned 11/6/2024 |   |
| CSG-41880 | Daily high | Boiler 2 | 412 | 396 |   | N2 | 2021-11-18 | 2024-11-18 |   | Returned 11/6/2024 |   |

**Sheet: CGA log**

| Cylinder gas audit log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pollutants in ppm, oxygen in % O2. Entries before 2/27/2026 by J. Adams. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Quarter | System | Analyzer | Range | Audit point | Cylinder no. | Certified value | Run 1 | Run 2 | Run 3 | Average | Accuracy, % | Criterion | Result | Remarks |
| 2024-05-21 | Q2 2024 | Boiler 1 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 122.8 | 122.1 | 122.1 | 122.333 | -1.3441 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 1 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 271.3 | 271.7 | 270.9 | 271.3 | -1.7029 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 1 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 127 | 126.8 | 127.6 | 127.133 | 0.8995 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 1 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 280.5 | 279.2 | 279 | 279.567 | 2.0316 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 1 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 5.08 | 5.04 | 5.1 | 5.0733 | 1.0624 | 15% | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 1 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 10.12 | 10.1 | 10.23 | 10.15 | 1.0956 | 15% | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 2 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 120.4 | 119.6 | 120.7 | 120.233 | -3.0376 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 2 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 266.6 | 263.6 | 265.2 | 265.133 | -3.9372 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 2 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 128.9 | 129.4 | 129.5 | 129.267 | 2.5926 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 2 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 280.8 | 282.1 | 283.7 | 282.2 | 2.9927 | greater of 15% or 5 ppm | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 2 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 4.93 | 4.96 | 4.94 | 4.9433 | -1.5272 | 15% | Pass |   |
| 2024-05-21 | Q2 2024 | Boiler 2 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 9.96 | 9.94 | 9.95 | 9.95 | -0.8964 | 15% | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 1 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 111.6 | 110.8 | 112.3 | 111.567 | -10.0269 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 1 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 249.1 | 247.3 | 248.3 | 248.233 | -10.0604 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 1 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 113 | 113.7 | 113.8 | 113.5 | -9.9206 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 1 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 247.4 | 247.2 | 248.5 | 247.7 | -9.5985 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 1 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 6.64 | 6.62 | 6.62 | 6.6267 | 32.0053 | 15% | FAIL | Air leak at chiller inlet fitting. Boiler 1 out of control from 10:42 on 11/13 to 13:15 on 11/14. See CAR 24-03 |
| 2024-11-13 | Q4 2024 | Boiler 1 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 10.99 | 11.1 | 11.15 | 11.08 | 10.3586 | 15% | Pass |   |
| 2024-11-14 | Q4 2024 | Boiler 1 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 121.8 | 121.8 | 121.3 | 121.633 | -1.9086 | greater of 15% or 5 ppm | Pass | Repeat audit after repair |
| 2024-11-14 | Q4 2024 | Boiler 1 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 272.6 | 271.7 | 272.7 | 272.333 | -1.3285 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-14 | Q4 2024 | Boiler 1 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 126.8 | 126.3 | 126.4 | 126.5 | 0.3968 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-14 | Q4 2024 | Boiler 1 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 277.1 | 277.9 | 277.7 | 277.567 | 1.3017 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-14 | Q4 2024 | Boiler 1 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 5.09 | 5.03 | 5.06 | 5.06 | 0.7968 | 15% | Pass |   |
| 2024-11-14 | Q4 2024 | Boiler 1 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 10.18 | 10.21 | 10.19 | 10.1933 | 1.5272 | 15% | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 2 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 117.5 | 117 | 116.6 | 117.033 | -5.6183 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 2 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 261.7 | 262.1 | 261.1 | 261.633 | -5.2053 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 2 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 129.5 | 130.5 | 129.4 | 129.8 | 3.0159 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 2 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 283 | 284.4 | 285.7 | 284.367 | 3.7835 | greater of 15% or 5 ppm | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 2 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 4.95 | 4.93 | 4.94 | 4.94 | -1.5936 | 15% | Pass |   |
| 2024-11-13 | Q4 2024 | Boiler 2 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 9.9 | 9.93 | 9.93 | 9.92 | -1.1952 | 15% | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 1 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 120.7 | 119.9 | 120.9 | 120.5 | -2.8226 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 1 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 267.6 | 268 | 269.5 | 268.367 | -2.7657 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 1 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 127.8 | 127.2 | 127.5 | 127.5 | 1.1905 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 1 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 275 | 276.6 | 276.6 | 276.067 | 0.7543 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 1 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 5.05 | 5.08 | 5.07 | 5.0667 | 0.9296 | 15% | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 1 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 10.05 | 10.09 | 10.08 | 10.0733 | 0.332 | 15% | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 2 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 117.1 | 116.5 | 115.8 | 116.467 | -6.0753 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 2 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 260.7 | 262.2 | 259.7 | 260.867 | -5.4831 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 2 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 130.9 | 131.6 | 132 | 131.5 | 4.3651 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 2 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 279.6 | 278.7 | 282.4 | 280.233 | 2.2749 | greater of 15% or 5 ppm | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 2 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 4.98 | 4.96 | 4.96 | 4.9667 | -1.0624 | 15% | Pass |   |
| 2025-02-19 | Q1 2025 | Boiler 2 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 9.94 | 9.99 | 9.95 | 9.96 | -0.7968 | 15% | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 1 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 122.3 | 121.7 | 121.1 | 121.7 | -1.8548 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 1 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 273.2 | 272.7 | 270.4 | 272.1 | -1.413 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 1 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 128.6 | 129.2 | 128.3 | 128.7 | 2.1429 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 1 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 278.8 | 276.6 | 278 | 277.8 | 1.3869 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 1 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 5.07 | 5.11 | 5.09 | 5.09 | 1.3944 | 15% | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 1 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 10.18 | 10.19 | 10.19 | 10.1867 | 1.4608 | 15% | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 2 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 115.3 | 115.1 | 114.3 | 114.9 | -7.3387 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 2 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 257.7 | 254.6 | 256 | 256.1 | -7.2101 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 2 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 130.6 | 130.8 | 130.4 | 130.6 | 3.6508 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 2 | CO | 0-500 ppm | 2 | CSG-53702 | 274 | 281.7 | 283.6 | 282.1 | 282.467 | 3.09 | greater of 15% or 5 ppm | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 2 | O2 | 0-25% | 1 | CSG-39115 | 5.02 | 4.92 | 4.93 | 4.97 | 4.94 | -1.5936 | 15% | Pass |   |
| 2025-05-20 | Q2 2025 | Boiler 2 | O2 | 0-25% | 2 | CSG-39118 | 10.04 | 9.79 | 9.98 | 9.88 | 9.8833 | -1.5604 | 15% | Pass |   |
| 2025-11-12 | Q4 2025 | Boiler 1 | NOx | 0-500 ppm | 1 | CSG-44310 | 124 | 121.4 | 120.8 | 120.7 | 120.967 | -2.4462 | greater of 15% or 5 ppm | Pass |   |
| 2025-11-12 | Q4 2025 | Boiler 1 | NOx | 0-500 ppm | 2 | CSG-53702 | 276 | 266.3 | 267.9 | 264.4 | 266.2 | -3.5507 | greater of 15% or 5 ppm | Pass |   |
| 2025-11-12 | Q4 2025 | Boiler 1 | CO | 0-500 ppm | 1 | CSG-44310 | 126 | 129.5 | 129.6 | 128.5 | 129.2 | 2.5397 | greater of 15% or 5 ppm | Pass |   |

… (23 more rows in the original file)

**Sheet: RATA log**

| RATA log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All tests on natural gas by Nubanusit Source Testing, LLC. RM 7E, 10 and 3A. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Quarter | System | Parameter | Units | Runs used | Reference method mean | CEMS mean | Mean difference, d | Confidence coefficient, cc | RA, % of reference mean | Emission limit | Criterion applied | Result |
| 2024-08-20 | Q3 2024 | Boiler 1 | NOx | lb/MMBtu | 9 | 0.0812 | 0.0794 | 0.0018 | 0.0016 | 4.1872 | 0.1 | RA 20% of RM | Pass |
| 2024-08-20 | Q3 2024 | Boiler 1 | CO | ppmvd @ 3% O2 | 9 | 38.4 | 39.6 | -1.2 | 1.5 | 7.0313 | 200 | RA 5% of limit | Pass |
| 2024-08-20 | Q3 2024 | Boiler 1 | O2 | % O2 | 9 | 4.62 | 4.71 | -0.09 | 0.08 | 3.6797 |   | Mean difference 1.0% O2 | Pass |
| 2024-08-21 | Q3 2024 | Boiler 2 | NOx | lb/MMBtu | 9 | 0.0845 | 0.0809 | 0.0036 | 0.0019 | 6.5089 | 0.1 | RA 20% of RM | Pass |
| 2024-08-21 | Q3 2024 | Boiler 2 | CO | ppmvd @ 3% O2 | 9 | 41.2 | 42.9 | -1.7 | 1.7 | 8.2524 | 200 | RA 5% of limit | Pass |
| 2024-08-21 | Q3 2024 | Boiler 2 | O2 | % O2 | 9 | 4.38 | 4.29 | 0.09 | 0.09 | 4.1096 |   | Mean difference 1.0% O2 | Pass |
| 2025-08-19 | Q3 2025 | Boiler 1 | NOx | lb/MMBtu | 9 | 0.0806 | 0.0785 | 0.0021 | 0.0017 | 4.7146 | 0.1 | RA 20% of RM | Pass |
| 2025-08-19 | Q3 2025 | Boiler 1 | CO | ppmvd @ 3% O2 | 9 | 36.9 | 37.8 | -0.9 | 1.4 | 6.2331 | 200 | RA 5% of limit | Pass |
| 2025-08-19 | Q3 2025 | Boiler 1 | O2 | % O2 | 9 | 4.55 | 4.63 | -0.08 | 0.07 | 3.2967 |   | Mean difference 1.0% O2 | Pass |
| 2025-08-20 | Q3 2025 | Boiler 2 | NOx | lb/MMBtu | 9 | 0.0838 | 0.0771 | 0.0067 | 0.0021 | 10.5012 | 0.1 | RA 20% of RM | Pass |
| 2025-08-20 | Q3 2025 | Boiler 2 | CO | ppmvd @ 3% O2 | 9 | 43 | 45.1 | -2.1 | 1.9 | 9.3023 | 200 | RA 5% of limit | Pass |
| 2025-08-20 | Q3 2025 | Boiler 2 | O2 | % O2 | 9 | 4.41 | 4.3 | 0.11 | 0.1 | 4.7619 |   | Mean difference 1.0% O2 | Pass |
| 2026-04-28 | Q2 2026 | Boiler 2 | NOx | lb/MMBtu | 9 | 0.0292 | 0.0299 | -0.0007 | 0.0008 | 5.137 | 0.036 | RA 20% of RM | Pass |
| 2026-04-28 | Q2 2026 | Boiler 2 | CO | ppmvd @ 3% O2 | 9 | 21.4 | 22.3 | -0.9 | 1.1 | 9.3458 | 100 | \|d\| + \|cc\| 5 ppm (PS-4A) | Pass |
| 2026-04-28 | Q2 2026 | Boiler 2 | O2 | % O2 | 9 | 3.84 | 3.9 | -0.06 | 0.05 | 2.8646 |   | Mean difference 1.0% O2 | Pass |

**Sheet: Spare parts**

| CEMS spare parts on hand |   |   |   |   |   |
|---|---|---|---|---|---|
| Minimum stock for Boiler 1 was set again in April 2026 because these parts now serve one system. |   |   |   |   |   |
| Part | Part no. | Fits | On hand 5/11/2026 | Minimum stock | Remarks |
| Probe filter, ceramic, 2 micron | CV-1120 | Boiler 1 | 5 | 2 |   |
| Fine particulate filter, 47 mm (pack of 25) | CV-1135 | Boiler 1 | 2 | 1 |   |
| Peristaltic pump tubing set | CV-1208 | Boiler 1 | 6 | 2 |   |
| Sample pump rebuild kit | CV-1300 | Boiler 1 | 2 | 1 |   |
| Ozone scrubber, model 910 | CV-9107 | Boiler 1 | 1 | 1 |   |
| NO2 converter cartridge, model 910 | CV-9112 | Boiler 1 | 1 | 1 |   |
| Infrared source, model 930 | CV-9304 | Boiler 1 | 1 | 1 |   |
| Solenoid valve, calibration manifold | CV-1415 | Boiler 1 | 2 | 1 |   |
| Analyzer, model 910, s/n 910-17-0427 |   | Boiler 1 | 1 |   | Removed from Boiler 2 in April 2026. Kept for parts only |
| Analyzer, model 930, s/n 930-17-0321 |   | Boiler 1 | 1 |   | Removed from Boiler 2 in April 2026. Kept for parts only |
| Analyzer, model 950, s/n 950-17-0210 |   | Boiler 1 | 1 |   | Removed from Boiler 2 in April 2026. Kept for parts only |
| Probe filter and O-ring kit | HXP-12-F | Boiler 2 | 3 | 2 |   |
| Inline particulate filter (pack of 10) | HX-4005 | Boiler 2 | 3 | 2 |   |
| Condensate pump tubing set | HX-4012 | Boiler 2 | 4 | 2 |   |
| Sample pump rebuild kit | HX-4020 | Boiler 2 | 1 | 1 |   |
| Ozone scrubber and dryer kit | HX-4207 | Boiler 2 | 1 | 1 |   |
| NO2 converter, molybdenum | HX-4210 | Boiler 2 | 1 | 1 |   |
| Infrared source | HX-4303 | Boiler 2 | 1 | 1 |   |
| Solenoid valve, calibration manifold | HX-4031 | Boiler 2 | 2 | 2 |   |
| Blowback solenoid valve | HX-4033 | Boiler 2 | 1 | 1 |   |

## CEMS\_QAQC\_Plan\_Rev4\_2024-03-12.docx

[Open the file](inputs/CEMS_QAQC_Plan_Rev4_2024-03-12.docx) · Word document, 49 KB

**Continuous Emission Monitoring System**

**Quality Assurance / Quality Control Plan**

Boilers 1 and 2 (EU01 and EU02)

Central Utility Plant, Massabesic University

140 Candia Street, Manchester, New Hampshire 03109

Title V Operating Permit TV-0147

**Document KFES-MU-QAP-001, Revision 4**

March 12, 2024

Prepared for Massabesic University by

**Kelley Falls Energy Services, Inc.**

75 Bedford Street, Suite 400, Manchester, New Hampshire 03101

**Approvals**

| **Role**                                                                                  | **Name**        | **Signature**       | **Date**  |
|-------------------------------------------------------------------------------------------|-----------------|---------------------|-----------|
| Prepared by: Environmental Engineer, Kelley Falls Energy Services                         | Sophia Harrison | signed, S. Harrison | 3/11/2024 |
| Reviewed by: Plant Manager, Kelley Falls Energy Services                                  | John Rose       | signed, J. Rose     | 3/12/2024 |
| Approved by: Director, Environmental Compliance and Quality, Kelley Falls Energy Services | Peggy Boyd      | signed, P. Boyd     | 3/12/2024 |
| Accepted for the Owner: Director of Utilities and Energy, Massabesic University           | Carol Castro    | signed, C. Castro   | 3/12/2024 |

**Revision history**

| **Rev.** | **Date**   | **Description**                                                                                           | **Sections**            |
|----------|------------|-----------------------------------------------------------------------------------------------------------|-------------------------|
| 0        | 10/05/2009 | Initial issue with start-up of CEMS on Boilers 1 and 2                                                    | All                     |
| 1        | 02/17/2013 | DAHS replaced; calculation section rewritten                                                              | 2, 6                    |
| 2        | 06/30/2017 | Analyzers replaced on both boilers (Corvane 900 series). Operator changed to Kelley Falls Energy Services | All                     |
| 3        | 04/22/2021 | Annual review. Spare parts list updated; ULSD replaces No. 2 oil                                          | 2, 5, 6                 |
| 4        | 03/12/2024 | Annual review. Audit schedule, contacts and DAHS version updated                                          | 1, 2, 4, App. D, App. E |

**Contents**

1 Introduction 3

2 System description 4

3 Calibration and calibration drift 5

4 Accuracy audits 5

5 Preventive maintenance 7

6 Data recording, calculation and reporting 7

7 Corrective action 9

8 Training and plan review 9

Appendix A Daily calibration drift record 10

Appendix B Cylinder gas audit record 11

Appendix C Corrective action report 12

Appendix D Calibration and audit gas cylinders in service 13

Appendix E Contacts 13

#### 1 Introduction

##### 1.1 Purpose and scope

This plan sets out the quality assurance and quality control (QA/QC) program for the continuous emission monitoring systems (CEMS) that measure nitrogen oxides (NOx), carbon monoxide (CO) and oxygen (O2) in the stacks of Boilers 1 and 2 at the Massabesic University Central Utility Plant. It covers the sample probes, sample transport and conditioning equipment, analyzers, calibration gas system and data acquisition and handling system (DAHS).

Quality control is the set of routine activities that keep the data good: daily calibration checks, adjustment and preventive maintenance. Quality assurance is the periodic, independent check that quality control is working: cylinder gas audits (CGA) and relative accuracy test audits (RATA).

##### 1.2 Regulatory basis

The plan is required by Title V Operating Permit TV-0147 and is written to meet:

- 40 CFR Part 60, Appendix F, Procedure 1, Quality Assurance Requirements for Gas Continuous Emission Monitoring Systems Used for Compliance Determination;

- 40 CFR Part 60, Appendix B, Performance Specifications 2 (NOx), 3 (O2) and 4 (CO);

- 40 CFR 60.13 and 40 CFR Part 60, Subpart Db; and

- New Hampshire Code of Administrative Rules Env-A 808, Continuous Emission Monitoring.

The CEMS is used to demonstrate continuous compliance with the limits in Table 1-1.

Table 1-1 Emission limits monitored by CEMS

| **Pollutant**        | **Natural gas**    | **ULSD**           | **Averaging period**                    |
|----------------------|--------------------|--------------------|-----------------------------------------|
| NOx, Boilers 1 and 2 | 0.10 lb/MMBtu      | 0.15 lb/MMBtu      | 30 boiler operating day rolling average |
| CO, Boilers 1 and 2  | 200 ppmvd at 3% O2 | 200 ppmvd at 3% O2 | 24-hour block average                   |

##### 1.3 Responsibilities

Table 1-2 Roles and responsibilities

| **Role**                                              | **Name**        | **Responsibilities**                                                                                                       |
|-------------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------------------------------------|
| Plant Manager (KFES)                                  | John Rose       | Overall operation of the CEMS. Provides staff, parts and outage time. Notified of every out-of-control period.             |
| CEMS Technician (KFES)                                | Josiah Adams    | Daily calibration review, adjustment, preventive maintenance, CGAs, cylinder control, CEMS log, corrective action reports. |
| Backup CEMS Technician (KFES)                         | Jerry Hamilton  | Covers the CEMS Technician’s duties during absence.                                                                        |
| Environmental Engineer (KFES)                         | Sophia Harrison | Maintains this plan. Reviews drift and audit results, schedules RATAs, prepares quarterly and semiannual reports.          |
| Director, Environmental Compliance and Quality (KFES) | Peggy Boyd      | Approves this plan. Independent review of audit results.                                                                   |
| Director of Utilities and Energy (University)         | Carol Castro    | Owner’s representative. Accepts this plan and signs submittals to the Department.                                          |
| EHS Compliance Specialist (University)                | Arjun Le        | Receives copies of reports and corrective action reports. Keeps the permit file.                                           |

##### 1.4 Document control

The Environmental Engineer holds the master copy. Controlled copies are kept in the CEMS shelter, the plant control room and the University permit file. The plan is reviewed at least once each calendar year and whenever monitoring equipment, permit conditions or staff change. Superseded copies are marked and kept for five years.

#### 2 System description

##### 2.1 Sources

Boilers 1 and 2 are water-tube boilers rated at 118 MMBtu/h each. Both fire natural gas as the primary fuel and ultra-low sulfur diesel (ULSD) as backup. Each boiler exhausts through its own stack and has its own dedicated extractive CEMS. The two systems are housed in a climate-controlled shelter at the base of the stacks and are identical.

##### 2.2 Analyzers

Table 2-1 Analyzers, Boilers 1 and 2

| **Parameter** | **Manufacturer and model** | **Principle**                    | **Span**      | **Serial no. Boiler 1** | **Serial no. Boiler 2** |
|---------------|----------------------------|----------------------------------|---------------|-------------------------|-------------------------|
| NOx           | Corvane Analytical 910     | Chemiluminescence, NO2 converter | 0–500 ppmvd   | 910-17-0426             | 910-17-0427             |
| CO            | Corvane Analytical 930     | Gas filter correlation infrared  | 0–500 ppmvd   | 930-17-0318             | 930-17-0321             |
| O2            | Corvane Analytical 950     | Paramagnetic                     | 0–25% O2, dry | 950-17-0209             | 950-17-0210             |

System response time to 95 percent of a step change, measured from the probe, is 105 seconds for both systems.

##### 2.3 Sample system

Each system draws sample through a heated stainless steel probe with a 2-micron ceramic filter, a heated line held at 250 °F and a two-stage thermoelectric chiller held at 39 °F or lower. Dry sample is delivered to the analyzers at 1.0 L/min each. Condensate is removed by peristaltic pump. The probes are manually back-purged with instrument air during monthly maintenance.

##### 2.4 Data acquisition and handling system

The DAHS is StackLedger version 6.2 running on a dedicated workstation in the control room, with a programmable logic controller (PLC) in the shelter. The PLC controls the calibration sequence, reads the analyzers every 10 seconds and holds 30 days of one-minute averages if the link to the workstation is lost.

#### 3 Calibration and calibration drift

##### 3.1 Daily calibration drift check

The calibration drift (CD) of every analyzer is checked automatically at 06:00 every day, including days when the boiler is not operating if the CEMS is energized. Calibration gas is introduced at the calibration gas port and held until the response is stable. Two levels are checked:

- Zero level: 0 to 20 percent of span. Zero-grade nitrogen is used.

- High level: 50 to 100 percent of span. Cylinders are ordered at about 80 percent of span.

The sequence for each system is zero (all analyzers), NOx and CO high level (blended cylinder), then O2 high level. The whole sequence takes about 15 minutes.

##### 3.2 Calculation of drift

For NOx and CO: CD = \|R − A\| ÷ S × 100

where CD is drift in percent of span, R is the analyzer response, A is the cylinder value and S is the span. For O2, drift is the absolute difference \|R − A\| in percent O2.

##### 3.3 Drift specifications and adjustment

Table 3-1 Calibration drift specifications

| **Parameter** | **Performance specification** | **Drift specification** | **Adjustment required above** | **Out-of-control limit, any one check** |
|---------------|-------------------------------|-------------------------|-------------------------------|-----------------------------------------|
| NOx           | PS-2                          | 2.5% of span            | 5% of span                    | 10% of span                             |
| CO            | PS-4                          | 5% of span              | 10% of span                   | 20% of span                             |
| O2            | PS-3                          | 0.5% O2                 | 1.0% O2                       | 2.0% O2                                 |

The technician reviews the results at the start of the day shift. An analyzer whose drift is above the specification but not above twice the specification is watched and may be adjusted at the technician’s discretion. An analyzer whose zero or high-level drift is above twice the specification must be adjusted and the check repeated. The as-found values are always recorded before any adjustment.

##### 3.4 Out-of-control condition

The CEMS is out of control if drift is more than four times the specification on any check, or more than twice the specification for five consecutive days, as described in Appendix F. The technician takes corrective action under Section 7 and repeats the drift check.

#### 4 Accuracy audits

##### 4.1 Audit schedule

The accuracy of each CEMS is audited once every calendar quarter. A RATA is done at least once every four calendar quarters. CGAs are done in the other three. Successive quarterly audits are at least two months apart.

Table 4-1 Accuracy audit schedule

| **Calendar quarter** | **Boiler 1**         | **Boiler 2**         |
|----------------------|----------------------|----------------------|
| Q1 2024              | CGA (done 2/21/2024) | CGA (done 2/21/2024) |
| Q2 2024              | CGA                  | CGA                  |
| Q3 2024              | RATA                 | RATA                 |
| Q4 2024              | CGA                  | CGA                  |
| Q1 2025              | CGA                  | CGA                  |

##### 4.2 Cylinder gas audit

The CEMS is challenged with audit gas at two points in the measurement range. Audit gases are introduced at the calibration gas port.

Table 4-2 CGA audit points

| **Parameter** | **Audit point 1** | **Audit point 2** |
|---------------|-------------------|-------------------|
| NOx, CO       | 20 to 30% of span | 50 to 60% of span |
| O2            | 4 to 6% O2        | 8 to 12% O2       |

The CEMS is operated in its normal sampling mode with all conditioning equipment in service. A separate cylinder is used for each audit point and the gas is not diluted. Each reading is taken after the response is stable. Accuracy is calculated as:

A = (Cm − Ca) ÷ Ca × 100

where Cm is the average CEMS response and Ca is the certified cylinder value. The result is acceptable when A is within ±15 percent. Results are recorded on the form in Appendix B.

##### 4.3 Relative accuracy test audit

An independent stack testing firm performs the RATA. At least nine valid sets of paired data, each at least 21 minutes long, are collected while the boiler is above 50 percent of maximum load. EPA Reference Methods 7E (NOx), 10 (CO) and 3A (O2) are used. Relative accuracy (RA) is calculated with the equations in Performance Specification 2.

Table 4-3 RATA acceptance criteria

| **Parameter** | **Units**      | **Criterion**                                                                                                                             |
|---------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| NOx           | lb/MMBtu       | RA no greater than 20% of the mean reference method value, or 10% of the emission limit when average emissions are below 50% of the limit |
| CO            | ppmvd at 3% O2 | RA no greater than 10% of the mean reference method value, or 5% of the emission limit                                                    |
| O2            | % O2, dry      | Mean difference no greater than 1.0% O2, or RA no greater than 20% of the mean reference method value                                     |

The Environmental Engineer notifies the Department at least 30 days before each RATA.

##### 4.4 Gases

High-level and audit gases are EPA Traceability Protocol gases with a certificate on file. Audit cylinders are not used for daily checks. A cylinder is taken out of service when its certification expires or its pressure falls below 150 psig. Cylinders in service are listed in Appendix D.

#### 5 Preventive maintenance

Table 5-1 applies to both systems. Completed work is entered in the CEMS log with the date, the technician’s initials and as-found and as-left readings.

Table 5-1 Preventive maintenance schedule, Boilers 1 and 2

| **Frequency** | **Task**                                                       | **Expected condition**                               |
|---------------|----------------------------------------------------------------|------------------------------------------------------|
| Daily         | Review calibration results and analyzer alarms                 | No active alarms                                     |
| Daily         | Check sample flow, heated line and chiller temperature         | 1.0 L/min each analyzer; 250 ± 15 °F; 39 °F or lower |
| Weekly        | Record cylinder pressures and regulator settings               | Above 150 psig; 20 psig delivery                     |
| Weekly        | Check condensate pumps and drains                              | No water carryover                                   |
| Monthly       | Back-purge probe; inspect and clean cabinet fan filters        | Sample vacuum below 8 in. Hg                         |
| Monthly       | Change fine particulate filter ahead of analyzers              | Clean                                                |
| Quarterly     | Replace probe filter; leak-check sample system                 | Less than 0.2% O2 on nitrogen at the probe           |
| Quarterly     | Replace peristaltic pump tubing                                | No cracks or flattening                              |
| Semiannual    | NO2 converter efficiency test, model 910                       | At least 90%                                         |
| Annual        | Rebuild sample pump; replace ozone scrubber, model 910         | Flow and vacuum restored                             |
| Annual        | Replace infrared source and correlation wheel motor, model 930 | Signal ratio within manual limits                    |
| Annual        | Multi-point linearity check after annual service               | Within 2% of span at each point                      |

Table 5-2 Critical spare parts, Boilers 1 and 2

| **Part**                                    | **Part no.** | **Minimum stock** |
|---------------------------------------------|--------------|-------------------|
| Probe filter, ceramic, 2 micron             | CV-1120      | 4                 |
| Fine particulate filter, 47 mm (pack of 25) | CV-1135      | 2                 |
| Peristaltic pump tubing set                 | CV-1208      | 4                 |
| Sample pump rebuild kit                     | CV-1300      | 2                 |
| Ozone scrubber, model 910                   | CV-9107      | 1                 |
| NO2 converter cartridge, model 910          | CV-9112      | 1                 |
| Infrared source, model 930                  | CV-9304      | 1                 |
| Solenoid valve, calibration manifold        | CV-1415      | 2                 |

#### 6 Data recording, calculation and reporting

##### 6.1 Valid data

A valid hourly average needs at least one valid data point in each 15-minute quadrant of the hour in which the boiler operates. During hours with calibration, quality assurance or maintenance, at least two valid data points separated by at least 15 minutes are enough. Readings taken during calibration, purge or maintenance are not used.

##### 6.2 Emission calculations

NOx is converted to the units of the limit for each hour:

E = 1.194 × 10⁻⁷ × C × Fd × 20.9 ÷ (20.9 − %O2)

where E is in lb/MMBtu, C is NOx in ppmvd and Fd is 8,710 dscf/MMBtu for natural gas or 9,190 dscf/MMBtu for ULSD. CO is corrected to 3 percent O2:

CO at 3% O2 = CO measured × 17.9 ÷ (20.9 − %O2)

##### 6.3 Data availability

Valid hourly averages are obtained for at least 90 percent of boiler operating hours in each calendar quarter. For NOx, Subpart Db also requires data for at least 75 percent of the operating hours in a boiler operating day, in at least 22 of 30 successive boiler operating days.

##### 6.4 Data status codes

Table 6-1 DAHS status codes

| **Code** | **Meaning**                      | **Used in averages** |
|----------|----------------------------------|----------------------|
| V        | Valid                            | Yes                  |
| C        | Calibration or audit in progress | No                   |
| M        | Maintenance                      | No                   |
| F        | Analyzer or sample system fault  | No                   |
| O        | Out of control                   | No                   |
| D        | Boiler down                      | No                   |

##### 6.5 Reports

- Quarterly report to the New Hampshire Department of Environmental Services (NHDES), Air Resources Division, within 30 days after the end of each calendar quarter. It includes excess emissions, CEMS downtime and the data assessment report (DAR) required by Procedure 1, Section 7.

- Semiannual Subpart Db report within 30 days after the end of each six-month period.

The DAR lists the monitors by manufacturer, model and serial number, the audit results with cylinder values and CEMS responses, every out-of-control period and the corrective action taken.

##### 6.6 Records

Calibration records, audit results, cylinder certificates, the CEMS log, corrective action reports and one-minute data are kept for five years. Paper records are filed in binders in the CEMS shelter. The DAHS database is backed up weekly to an external drive.

#### 7 Corrective action

Corrective action starts when an analyzer alarm, failed drift check, failed audit or obvious data fault is found. The technician:

1.  flags the affected data in the DAHS and enters the time in the CEMS log;

2.  diagnoses the fault, starting with the calibration gas supply, sample flow and leaks, then the analyzer;

3.  repairs or replaces the faulty part;

4.  repeats the drift check, or the audit if an audit failed; and

5.  completes the form in Appendix C within two working days and sends it to the Plant Manager, Environmental Engineer and University EHS.

If the fault cannot be fixed with parts on site, the technician calls Corvane Analytical field service. The Plant Manager is told at once of any out-of-control period and the Department is notified if the CEMS is expected to be down for more than 24 hours.

#### 8 Training and plan review

The CEMS Technician and backup complete the manufacturer’s analyzer course and annual refresher training on this plan. Training records are kept by the Plant Manager. The annual plan review compares this document with the equipment in service, the permit, the audit results of the past year and the CEMS log. Changes are listed in the revision history.

#### Appendix A Daily calibration drift record

One form per boiler per day. Attach the DAHS calibration printout.

| Boiler: | Date: | Time: | Technician: |
|---------|-------|-------|-------------|

| **Analyzer** | **Level** | **Cylinder no.** | **Cylinder value (A)** | **Response (R)** | **Drift** | **Specification** | **Adjust above** | **Pass / adjust / out of control** |
|--------------|-----------|------------------|------------------------|------------------|-----------|-------------------|------------------|------------------------------------|
| NOx          | Zero      |                  |                        |                  |           | 2.5% span         | 5% span          |                                    |
| NOx          | High      |                  |                        |                  |           | 2.5% span         | 5% span          |                                    |
| CO           | Zero      |                  |                        |                  |           | 5% span           | 10% span         |                                    |
| CO           | High      |                  |                        |                  |           | 5% span           | 10% span         |                                    |
| O2           | Zero      |                  |                        |                  |           | 0.5% O2           | 1.0% O2          |                                    |
| O2           | High      |                  |                        |                  |           | 0.5% O2           | 1.0% O2          |                                    |

| As-left check after adjustment (time and results): |
|----------------------------------------------------|
| Comments:                                          |
| Reviewed by: Date:                                 |

#### Appendix B Cylinder gas audit record

One form per boiler per audit. NOx and CO span 500 ppm. Attach cylinder certificates.

| Boiler: | Quarter: | Date: | Auditor: |
|---------|----------|-------|----------|

| **Analyzer** | **Audit point** | **Cylinder no.** | **Expires** | **Certified value (Ca)** | **Run 1** | **Run 2** | **Run 3** | **Average (Cm)** | **A, %** | **Pass ±15%** |
|--------------|-----------------|------------------|-------------|--------------------------|-----------|-----------|-----------|------------------|----------|---------------|
| NOx          | 1: 20–30% span  |                  |             |                          |           |           |           |                  |          |               |
| NOx          | 2: 50–60% span  |                  |             |                          |           |           |           |                  |          |               |
| CO           | 1: 20–30% span  |                  |             |                          |           |           |           |                  |          |               |
| CO           | 2: 50–60% span  |                  |             |                          |           |           |           |                  |          |               |
| O2           | 1: 4–6% O2      |                  |             |                          |           |           |           |                  |          |               |
| O2           | 2: 8–12% O2     |                  |             |                          |           |           |           |                  |          |               |

| Start time: End time: |
|-----------------------|
| Comments:             |
| Reviewed by: Date:    |

#### Appendix C Corrective action report

| Report no.:                               | Boiler / analyzer:       |
|-------------------------------------------|--------------------------|
| Date and time found:                      | Found by:                |
| Trigger (alarm, drift, CGA, RATA, other): | Out of control? Yes / No |
| Date and time returned to service:        | Hours of data lost:      |

| Description of problem:                 |
|-----------------------------------------|
| Cause:                                  |
| Corrective action taken and parts used: |
| Follow-up check and results:            |
| Action to prevent recurrence:           |

| CEMS Technician / date: | Plant Manager / date: | Environmental Engineer / date: |
|-------------------------|-----------------------|--------------------------------|

#### Appendix D Calibration and audit gas cylinders in service

As of March 1, 2024. Balance gas is nitrogen. O2 audit cylinders are shared by both systems.

| **Use**     | **System**      | **Contents**             | **Cylinder no.** | **Expires** |
|-------------|-----------------|--------------------------|------------------|-------------|
| Daily zero  | Boiler 1        | N2, zero grade           | CSG-70118        | n/a         |
| Daily zero  | Boiler 2        | N2, zero grade           | CSG-70121        | n/a         |
| Daily high  | Boiler 1        | NOx 408 ppm / CO 399 ppm | CSG-41877        | 11/18/2024  |
| Daily high  | Boiler 2        | NOx 412 ppm / CO 396 ppm | CSG-41880        | 11/18/2024  |
| Daily high  | Boiler 1        | O2 20.9%                 | CSG-38204        | 04/02/2028  |
| Daily high  | Boiler 2        | O2 20.9%                 | CSG-38207        | 04/02/2028  |
| CGA point 1 | Boilers 1 and 2 | NOx 124 ppm / CO 126 ppm | CSG-44310        | 09/14/2026  |
| CGA point 2 | Boilers 1 and 2 | NOx 271 ppm / CO 277 ppm | CSG-40962        | 05/06/2024  |
| CGA point 1 | Boilers 1 and 2 | O2 5.02%                 | CSG-39115        | 08/09/2029  |
| CGA point 2 | Boilers 1 and 2 | O2 10.04%                | CSG-39118        | 08/09/2029  |

#### Appendix E Contacts

| **Contact**                                                | **Organization**              | **Telephone** | **Email**                       |
|------------------------------------------------------------|-------------------------------|---------------|---------------------------------|
| John Rose, Plant Manager                                   | Kelley Falls Energy Services  | 603-555-0142  | jrose@kelleyfallsenergy.com     |
| Josiah Adams, CEMS Technician                              | Kelley Falls Energy Services  | 603-555-0147  | jadams@kelleyfallsenergy.com    |
| Jerry Hamilton, Backup CEMS Technician                     | Kelley Falls Energy Services  | 603-555-0149  | jhamilton@kelleyfallsenergy.com |
| Sophia Harrison, Environmental Engineer                    | Kelley Falls Energy Services  | 603-555-0163  | sharrison@kelleyfallsenergy.com |
| Peggy Boyd, Director, Environmental Compliance and Quality | Kelley Falls Energy Services  | 603-555-0160  | pboyd@kelleyfallsenergy.com     |
| Carol Castro, Director of Utilities and Energy             | Massabesic University         | 603-555-0110  |                                 |
| Arjun Le, EHS Compliance Specialist                        | Massabesic University         | 603-555-0118  |                                 |
| Field service                                              | Corvane Analytical            | 603-555-0181  |                                 |
| Stack testing                                              | Nubanusit Source Testing, LLC | 603-555-0176  |                                 |
| Cylinder gas supply                                        | Contoocook Specialty Gas      | 603-555-0133  |                                 |
| Compliance Bureau                                          | NHDES Air Resources Division  | 603-555-0125  |                                 |

## NHDES\_Letter\_2026-05-08.pdf

[Open the file](inputs/NHDES_Letter_2026-05-08.pdf) · PDF, 67 KB

```
--- page 1 of 2 ---
The State of New Hampshire
Department of Environmental Services
Air Resources Division
29 Hazen Drive, PO Box 95, Concord, New Hampshire 03302-0095
May 8, 2026
Carol Castro
Director of Utilities and Energy
Massabesic University
140 Candia Street
Manchester, NH 03109
Re: Boiler 2 (EU02) CEMS replacement and QA/QC Plan, Revision 4
Title V Operating Permit TV-0147, Conditions C.4 and C.9
Dear Ms. Castro:
The Department has completed its review of the University’s February 6, 2026 request to replace the
continuous emission monitoring system on Boiler 2, and of the field certification results submitted on May
4, 2026. The replacement is approved on the conditions below. The final certification test report remains
due 60 days after the test date.
The Department also reviewed the CEMS QA/QC Plan on file (KFES-MU-QAP-001, Revision 4, March
12, 2024). The plan describes the two systems as identical. This is no longer the case, and the plan must be
revised. Please submit Revision 5 by June 12, 2026, with a written response to each comment in Part B.
Part A. Conditions of approval
A1.  Span values for the Boiler 2 CEMS are approved as follows. Boiler 1 span values do not change.
Parameter
Range
Fuel
Span value
Performance
specification
NOx
Low
Natural gas
100 ppmvd
PS-2
NOx
High
ULSD, and any reading above the low
range
200 ppmvd
PS-2
CO
Single
Both
200 ppmvd
PS-4A
O2
Single
Both
25% O2, dry
PS-3
The NOx spans were set from expected concentrations after the 2025 low-NOx burner retrofit, as 40
CFR 60.48b(e)(2)(ii) allows.
A2.  Calibration drift shall be checked on both NOx ranges every day, whichever fuel is fired.
A3.  The RATA for Boiler 2 may be done on natural gas only, on the low NOx range. The high NOx range
shall be audited by cylinder gas audit in every calendar quarter in which the boiler operates, including
the quarter of the RATA.
A4.  For quality assurance, each NOx range is treated as a separate monitor. An out-of-control condition
on one range does not invalidate data from the other.
A5.  The April 28, 2026 certification RATA is accepted as the Boiler 2 accuracy audit for the second
quarter of 2026. The next Boiler 2 RATA is due no later than the second quarter of 2027.

--- page 2 of 2 ---
Carol Castro, Massabesic University
May 8, 2026     Page 2
Part B. Comments on QA/QC Plan Revision 4
B1.  Sections 1 and 2. Update the emission limits, system description and analyzer inventory. Describe the
Boiler 2 system separately, including range switching.
B2.  Section 3.3. Drift specifications are given in percent of span only. State the specification, the level
requiring adjustment and the out-of-control limit in ppm or percent O2 for each analyzer and range
on each boiler.
B3.  Section 3.4. Define when an out-of-control period begins and ends, for drift and for failed accuracy
audits, in accordance with Procedure 1, Sections 4.3 and 5.2. State how data from the period are
treated.
B4.  Section 4.2. State the audit gas concentration windows in ppm or percent O2 for each analyzer and
range. State the number of challenges at each audit point and where the gas is introduced. The
acceptance criterion is incomplete for pollutant monitors. Show the allowable difference, in
measured units, for the audit cylinders in service.
B5.  Section 4.1. The audit schedule ends with the first quarter of 2025. Extend it through the second
quarter of 2027 for both boilers and show audits already completed in 2026.
B6.  Section 4.3. Update the RATA acceptance criteria for the Boiler 2 performance specifications.
B7.  Section 5. Provide a preventive maintenance schedule and critical spare parts list specific to Boiler 2.
B8.  Section 7. The plan does not state what is done when excessive audit inaccuracy occurs in two
consecutive quarters. Add the action required by Procedure 1, Section 3.
B9.  Appendices A, B and D. The forms and cylinder list must match the spans and ranges of each boiler.
Questions may be directed to me at 603-555-0125.
Sincerely,
Amanda Clark
Amanda Clark
CEMS Program Engineer, Compliance Bureau
Air Resources Division
cc: Arjun Le, Massabesic University EHS
```

## Permit\_TV-0147\_Excerpt.pdf

[Open the file](inputs/Permit_TV-0147_Excerpt.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
Massabesic University
Title V Operating Permit TV-0147
Amended October 17, 2025
Page 11 of 34
Section B. Emission Units
ID
Emission unit
Installed
Maximum heat
input
Fuels
EU01
Boiler 1, water-tube
2009
118 MMBtu/h
Natural gas; ULSD
(backup)
EU02
Boiler 2, water-tube. Low-NOx burner with
flue gas recirculation installed September
2025
2009
118 MMBtu/h
Natural gas; ULSD
(backup)
EU03
Emergency generator, 1,250 kW
2009
12.1 MMBtu/h
ULSD
Section C. Operating and Monitoring Conditions
Table C-1. Emission limits monitored by CEMS
Unit
Pollutant
Natural gas
ULSD
Averaging period
EU01
NOx
0.10 lb/MMBtu
0.15 lb/MMBtu
30 boiler operating day rolling
average
EU01
CO
200 ppmvd at 3% O2
200 ppmvd at 3% O2
24-hour block average
EU02
NOx
0.036 lb/MMBtu
0.10 lb/MMBtu
30 boiler operating day rolling
average
EU02
CO
100 ppmvd at 3% O2
100 ppmvd at 3% O2
24-hour block average
C.1   EU01 and EU02 shall comply with the limits in Table C-1 at all times except as provided in 40 CFR Part
60. EU01 and EU02 are subject to 40 CFR Part 60, Subpart Db.
C.2   On any boiler operating day when both fuels are fired, the NOx limit is prorated by heat input from each
fuel.
C.3   The Permittee shall install, calibrate, maintain and operate a CEMS on each of EU01 and EU02 for NOx,
CO and O2. The CEMS are used to determine continuous compliance with Table C-1.
C.4   Each CEMS shall meet 40 CFR Part 60, Appendix B, Performance Specification 2 for NOx, 3 for O2, and
4 or 4A, as applicable, for CO. Span values and any change of analyzer, range or sampling location
require written approval from the Department.
C.5   Each CEMS shall complete at least one cycle of sampling, analysis and data recording in every 15-minute
period. Hourly averages shall be computed as required by 40 CFR 60.13(h).
C.6   Valid hourly averages shall be obtained for at least 90 percent of boiler operating hours in each calendar
quarter. NOx data shall also meet the minimum data requirement of 40 CFR 60.48b(f).
C.7   Calibration drift shall be checked at least once daily at zero and high level. Out-of-control periods are
determined by 40 CFR Part 60, Appendix F, Procedure 1.
C.8   The accuracy of each CEMS shall be audited every calendar quarter in accordance with Procedure 1. A
relative accuracy test audit shall be conducted at least once every four calendar quarters. The
Department shall be given 30 days’ written notice of each relative accuracy test audit.
C.9   The Permittee shall keep a written CEMS QA/QC Plan that meets Procedure 1, Section 3 and Env-A 808.
The plan shall be reviewed each calendar year and revised when equipment, spans or procedures
change. Revisions shall be submitted to the Department.
C.10   The plan shall contain, at a minimum, step-by-step procedures for:

--- page 2 of 2 ---
Massabesic University
Title V Operating Permit TV-0147
Amended October 17, 2025
Page 12 of 34
(a)  calibration of the CEMS;
(b)  calibration drift determination and adjustment;
(c)  preventive maintenance, including a spare parts inventory;
(d)  data recording, calculations and reporting;
(e)  accuracy audits, including sampling and analysis methods; and
(f)  corrective action for a malfunctioning CEMS.
Section D. Recordkeeping and Reporting
D.1   All CEMS data, calibration and audit records, maintenance logs and certificates shall be kept for at least
five years and made available on request.
D.2   A CEMS report shall be submitted within 30 days after the end of each calendar quarter. It shall include
excess emissions, monitor downtime, percentage data availability and the data assessment report
required by Procedure 1, Section 7.
D.3   Reports required by 40 CFR 60.49b shall be submitted semiannually within 30 days after the end of each
six-month period.
D.4   The Department shall be notified by the next business day when a CEMS is expected to be out of service
for more than 24 consecutive hours while the boiler operates.
```
