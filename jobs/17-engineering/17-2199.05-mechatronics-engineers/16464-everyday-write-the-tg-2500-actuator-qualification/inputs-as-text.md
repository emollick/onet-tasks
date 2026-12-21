# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-F-12\_RevD\_Report\_Form.docx

[Open the file](inputs/ENG-F-12_RevD_Report_Form.docx) · Word document, 39 KB

**\[Report title\]**

| **Report no.**           |                                                 |
|--------------------------|-------------------------------------------------|
| **Revision and date**    |                                                 |
| **Product and part no.** |                                                 |
| **Test plan or spec**    |                                                 |
| **Customer and PO**      |                                                 |
| **Test dates**           |                                                 |
| **Result**               | \[Qualified / Not qualified / For information\] |

**Signatures**

|                               | **Name and title** | **Signature** | **Date** |
|-------------------------------|--------------------|---------------|----------|
| **Prepared by**               |                    |               |          |
| **Reviewed by (Quality)**     |                    |               |          |
| **Approved by (Engineering)** |                    |               |          |

**Revision history**

| **Rev** | **Date** | **Change** |
|---------|----------|------------|
|         |          |            |

*\[Form notes, delete before release. First release is Rev A. Leave signatures and signature dates blank; they are signed at release. Body text Arial 10. Number all tables and figures and refer to each one in the text. US customary units, temperatures in °C. Issued copies go out as PDF; Quality files the Word file. Reports may go to customers, so write for an engineer who has never been in our shop.\]*

#### 1 Summary

*\[What was tested, the outcome, and anything the reader must know before relying on it. Half a page at most. Include the requirements and results table here or directly after.\]*

#### 2 Scope and references

*\[Purpose of the work. Plan, specs, drawings and TDRs by number and revision.\]*

#### 3 Item tested

*\[Short description of the item. Serial numbers and revision of each assembly, as received and as tested.\]*

#### 4 Test equipment

*\[ID, description, accuracy, calibration due date, where used.\]*

#### 5 Sequence and conditions

*\[Dates, units, order of tests, lab conditions, any departures from the plan.\]*

#### 6 Tests and results

*\[One subsection per test: setup, method, results table or plot, comparison with the limit.\]*

#### 7 Discrepancies and corrective action

*\[One subsection per TDR: what happened, cause, action, retest, status.\]*

#### 8 Discussion and conclusion

*\[Margins, trends, limits of the evidence. State plainly whether the requirement set is met and for which configuration.\]*

#### Appendix A Data

*\[Data tables needed to check the results. Name the source files for long logs.\]*

## Load\_Frame\_Setup.png

[Open the file](inputs/Load_Frame_Setup.png) · picture, 98 KB

Picture, 1506 x 721 pixels (98 KB).

## QTP-26-02\_RevB\_TG-2500\_Test\_Plan.docx

[Open the file](inputs/QTP-26-02_RevB_TG-2500_Test_Plan.docx) · Word document, 42 KB

**TG-2500 Electric Slide Gate Actuator, 24 VDC**

[TABLE]

| **Rev** | **Date** | **Change**                                                                                                               |
|---------|----------|--------------------------------------------------------------------------------------------------------------------------|
| A       | 12/18/25 | First release                                                                                                            |
| B       | 01/23/26 | Endurance load set to 1,500 lbf after field survey of gate loads. T3 to be run in both directions. Trip time added (R6). |

#### 1 Purpose

This plan sets out the tests that qualify the TG-2500 for production release. The TG-2500 raises and lowers flat slide gates on canal turnouts, up to 24 in of travel, from a solar-charged 24 V battery. The first production order is for Frio Bend Water Control and Improvement District No. 3 (14 units, their PO FB-2291). The district has asked for the qualification report as a submittal before shipment.

#### 2 References

| **Document**  | **Title**                                              |
|---------------|--------------------------------------------------------|
| 30-0088 Rev A | TG-2500 product specification                          |
| 40-1150       | Top assembly, TG-2500                                  |
| 40-1187       | Gearbox assembly, 60:1 worm                            |
| 50-0231 Rev E | Controller board, firmware 3.2.1                       |
| IEC 60529     | Degrees of protection provided by enclosures (IP Code) |
| ENG-F-12      | Engineering report form                                |
| ENG-F-14      | Test discrepancy report (TDR) form                     |

#### 3 Test article

The motor drives a worm gearbox. The worm wheel turns a bronze drive nut, which raises or lowers a non-rotating threaded stem fixed to the gate. An absolute multi-turn encoder on the drive nut sleeve gives stem position. The controller measures motor current and shuts the motor off when current stays above the trip setting, which protects the stem and gate from a jam.

Table 1. TG-2500 main data

| **Item**            | **Value**                                                                        |
|---------------------|----------------------------------------------------------------------------------|
| Rated thrust        | 2,500 lbf, raise and lower                                                       |
| Travel              | 0 to 24 in (0 = gate closed)                                                     |
| Stem and nut        | 1-1/4-5 Acme, single start, 0.200 in lead; 304 stainless stem, bronze nut        |
| Gearbox             | 60:1 worm, grease filled, self-locking with the stem                             |
| Motor               | 24 VDC brushed permanent magnet, 1/6 hp, 50% duty                                |
| Controller          | 50-0231, current-sensing overload trip set at 7.0 A, 0.25 s delay, latched fault |
| Position output     | 4 to 20 mA, 4 mA = 0 in, 20 mA = 24 in                                           |
| Enclosure           | Cast aluminum, gasketed cover, IPX5                                              |
| Service temperature | −10 to +60 °C                                                                    |

#### 4 Requirements

Every requirement below must be met by every unit tested and by every valid run, not by the average.

Table 2. Requirements and limits

[TABLE]

R8(c) keeps 0.3 A between running current and the 7.0 A trip setting. 5,000 cycles of 6 in stroke represents ten irrigation seasons at 500 gate moves a season.

#### 5 Units and sequence

Three units from the pilot lot: TG-0101, TG-0102 and TG-0103. Run the tests in number order.

| **Test**                            | **TG-0101** | **TG-0102** | **TG-0103** |
|-------------------------------------|-------------|-------------|-------------|
| T1 Speed and current vs thrust      | X           | X           | X           |
| T2 Position output                  | X           | X           | X           |
| T3 Overload trip                    | X           | X           | X           |
| T4 Static hold                      | X           | X           | X           |
| T5 Temperature extremes             | X           | X           | X           |
| T6 Water jet                        |             | X           |             |
| T7 Endurance, then repeat T1 and T2 |             |             | X           |

#### 6 General conditions

- Lab temperature 23 ±5 °C. Supply 24.0 ±0.1 VDC at the actuator terminals.

- Thrust within ±1% of setpoint or ±10 lbf, whichever is larger. During T7, ±50 lbf.

- Measuring equipment in calibration on the date of use.

- A run taken outside these conditions is void. Keep the reading, mark it void and rerun.

- Do not adjust a unit or replace parts during the program, except under a TDR.

#### 7 Test methods

##### T1 Speed and current vs thrust

Load frame, raise direction. Thrust setpoints 0, 625, 1,250, 1,875 and 2,500 lbf. Time 10.000 in of stem travel and log average motor current. Three runs at each setpoint.

##### T2 Position output

Horizontal bench, stem drag only. Stop at 2, 7, 12, 17 and 22 in on the way up, then at the same points on the way down. At each stop read the linear scale and the output in mA. Three round trips.

##### T3 Overload trip

Drive into a fixed stop at about 4.5 in/min. Log thrust and motor current at 100 Hz. Five trips in each direction. Confirm that the fault latches each time. Save one trace for the report.

##### T4 Static hold

Power off. Apply 3,125 ±25 lbf in the direction that lowers the gate. Hold for at least 60 min. Read stem movement on a dial indicator.

##### T5 Temperature extremes

Soak at least 4 h at +60 ±2 °C. Run two raise travels of 10.000 in at rated thrust. Gearbox housing within 2.5 °C of the soak temperature at the start of each run. Repeat at −10 ±2 °C.

##### T6 Water jet

IEC 60529 IPX5: 6.3 mm nozzle, 12.5 L/min ±5%, 2.5 to 3 m distance, at least 3 min, from all practical directions. Measure insulation resistance before and after. Open the covers and inspect.

##### T7 Endurance

5,000 cycles, one cycle being 6 in raise and 6 in lower, 1,500 lbf opposing travel both ways, 75 s dwell at each end. Log every cycle. Check stem nut backlash at the start and every 1,000 cycles. Interruptions are allowed if the unit is not adjusted; record them on a TDR. Afterward repeat T1 and T2.

#### 8 Working up the data

- Speed (in/min) = travel ÷ time × 60.

- Indicated position (in) = (mA − 4) ÷ 16 × 24. Position error = indicated position − scale reading.

- Hysteresis at a stop = difference between the mean error approaching upward and the mean error approaching downward, over the three round trips. Report the largest of the five stops.

- Current rise for R12 compares the three-run mean at 2,500 lbf after endurance with the last three-run mean on the same unit before endurance.

- Compare unrounded values with the limits. Report speed and current to 0.01, thrust to 1 lbf, position to 0.001 in and backlash to 0.0005 in.

#### 9 Discrepancies

If a unit misses a limit, open a TDR before anything is changed on the unit. The TDR disposition says what is changed and which tests are repeated. The report gives both the original and the repeat results. The repeat result is the result of record. The design is qualified when every requirement is met by the results of record and all TDRs are closed.

#### 10 Report

The report shall contain, as a minimum:

- The configuration tested, by assembly revision and serial number, and the configuration qualified

- Requirements against results, with the worst-case value found for each requirement and pass or fail

- Test sequence with dates, and the equipment list with calibration dates

- Setup, method and results for each test, by unit

- Plots: speed and current vs thrust; one overload trip trace; motor current and case temperature over the endurance run; backlash vs cycles

- Each discrepancy, its cause, the corrective action and the retest

- A clear statement of whether the design is qualified, and any limits on that statement

## T3\_trip\_trace\_TG-0103\_RevD\_raise3.csv

[Open the file](inputs/T3_trip_trace_TG-0103_RevD_raise3.csv) · CSV table, 16 KB

| # DAQ-03  file T3\_0103D\_R3  2026-02-20 14:22:07  100 Hz  TG-0103 Rev D  raise  trip 3 |   |   |   |
|---|---|---|---|
| # load cell LC-07  current shunt CS-04  fixture stop at 12 in |   |   |   |
| time\_s | motor\_current\_A | thrust\_lbf | motor\_enable |
| 0.00 | 1.182 | 1 | 1 |
| 0.01 | 1.178 | 0 | 1 |
| 0.02 | 1.188 | 3 | 1 |
| 0.03 | 1.181 | 0 | 1 |
| 0.04 | 1.174 | 0 | 1 |
| 0.05 | 1.184 | 3 | 1 |
| 0.06 | 1.196 | 5 | 1 |
| 0.07 | 1.191 | 0 | 1 |
| 0.08 | 1.172 | 0 | 1 |
| 0.09 | 1.165 | 0 | 1 |
| 0.10 | 1.173 | 4 | 1 |
| 0.11 | 1.180 | 1 | 1 |
| 0.12 | 1.152 | 0 | 1 |
| 0.13 | 1.177 | 2 | 1 |
| 0.14 | 1.165 | 1 | 1 |
| 0.15 | 1.171 | 0 | 1 |
| 0.16 | 1.173 | 0 | 1 |
| 0.17 | 1.176 | 2 | 1 |
| 0.18 | 1.185 | 1 | 1 |
| 0.19 | 1.193 | 1 | 1 |
| 0.20 | 1.178 | 3 | 1 |
| 0.21 | 1.196 | 3 | 1 |
| 0.22 | 1.172 | 2 | 1 |
| 0.23 | 1.184 | 1 | 1 |
| 0.24 | 1.191 | 0 | 1 |
| 0.25 | 1.181 | 0 | 1 |
| 0.26 | 1.171 | 2 | 1 |
| 0.27 | 1.169 | 1 | 1 |
| 0.28 | 1.175 | 1 | 1 |
| 0.29 | 1.183 | 2 | 1 |
| 0.30 | 1.168 | 0 | 1 |
| 0.31 | 1.177 | 1 | 1 |
| 0.32 | 1.178 | 0 | 1 |
| 0.33 | 1.186 | 0 | 1 |
| 0.34 | 1.183 | 2 | 1 |
| 0.35 | 1.184 | 0 | 1 |
| 0.36 | 1.172 | 4 | 1 |
| 0.37 | 1.178 | 2 | 1 |
| 0.38 | 1.189 | 3 | 1 |
| 0.39 | 1.198 | 0 | 1 |
| 0.40 | 1.165 | 0 | 1 |
| 0.41 | 1.198 | 0 | 1 |
| 0.42 | 1.196 | 1 | 1 |
| 0.43 | 1.189 | 0 | 1 |
| 0.44 | 1.183 | 2 | 1 |
| 0.45 | 1.176 | 0 | 1 |
| 0.46 | 1.197 | 0 | 1 |
| 0.47 | 1.204 | 2 | 1 |
| 0.48 | 1.202 | 3 | 1 |
| 0.49 | 1.196 | 0 | 1 |
| 0.50 | 1.184 | 1 | 1 |
| 0.51 | 1.166 | 0 | 1 |
| 0.52 | 1.180 | 1 | 1 |
| 0.53 | 1.188 | 0 | 1 |
| 0.54 | 1.165 | 0 | 1 |
| 0.55 | 1.185 | 3 | 1 |
| 0.56 | 1.185 | 0 | 1 |

… (843 more rows in the original file)

## T7\_endurance\_log\_TG-0103.csv

[Open the file](inputs/T7_endurance_log_TG-0103.csv) · CSV table, 307 KB

| # DAQ-03  T7 endurance  TG-0103 Rev D  6.0 in stroke  1500 lbf opposing  24.0 VDC  75 s dwell each end |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # Logger clock is CST for the whole run (not moved for daylight time) |   |   |   |   |   |   |   |   |   |
| # Peak currents are running peaks | first 0.5 s after start is masked |   |   |   |   |   |   |   |   |
| cycle | end\_time | raise\_time\_s | lower\_time\_s | peak\_raise\_A | peak\_lower\_A | mean\_thrust\_lbf | motor\_case\_C | lab\_C | fault\_code |
| 1 | 2026-03-04 10:16:56 | 73.7 | 73.3 | 4.02 | 4.10 | 1503 | 26.1 | 22.3 | 0 |
| 2 | 2026-03-04 10:21:54 | 74.4 | 73.4 | 4.14 | 4.05 | 1504 | 28.5 | 22.3 | 0 |
| 3 | 2026-03-04 10:26:51 | 74.5 | 72.8 | 4.09 | 3.98 | 1499 | 31.0 | 22.6 | 0 |
| 4 | 2026-03-04 10:31:49 | 74.2 | 73.5 | 4.11 | 4.09 | 1490 | 33.1 | 22.5 | 0 |
| 5 | 2026-03-04 10:36:46 | 74.0 | 73.4 | 4.08 | 4.08 | 1514 | 35.0 | 22.6 | 0 |
| 6 | 2026-03-04 10:41:43 | 73.5 | 73.4 | 4.08 | 4.01 | 1503 | 36.8 | 22.8 | 0 |
| 7 | 2026-03-04 10:46:40 | 74.1 | 72.7 | 4.11 | 4.02 | 1501 | 38.8 | 22.6 | 0 |
| 8 | 2026-03-04 10:51:38 | 74.5 | 72.9 | 4.11 | 4.07 | 1514 | 39.9 | 22.5 | 0 |
| 9 | 2026-03-04 10:56:35 | 73.7 | 73.2 | 4.13 | 4.05 | 1504 | 41.7 | 22.7 | 0 |
| 10 | 2026-03-04 11:01:32 | 74.0 | 73.3 | 4.04 | 4.07 | 1508 | 42.9 | 22.8 | 0 |
| 11 | 2026-03-04 11:06:29 | 74.0 | 73.1 | 4.14 | 4.04 | 1503 | 43.9 | 22.6 | 0 |
| 12 | 2026-03-04 11:11:26 | 74.4 | 72.6 | 4.12 | 3.94 | 1502 | 45.1 | 23.0 | 0 |
| 13 | 2026-03-04 11:16:23 | 74.1 | 73.2 | 4.08 | 4.03 | 1492 | 46.1 | 23.0 | 0 |
| 14 | 2026-03-04 11:21:20 | 73.8 | 73.4 | 4.02 | 4.02 | 1503 | 46.8 | 22.8 | 0 |
| 15 | 2026-03-04 11:26:18 | 74.2 | 73.3 | 4.06 | 4.04 | 1508 | 48.0 | 23.0 | 0 |
| 16 | 2026-03-04 11:31:16 | 74.3 | 73.9 | 4.10 | 4.07 | 1498 | 48.6 | 23.0 | 0 |
| 17 | 2026-03-04 11:36:14 | 74.5 | 73.7 | 4.11 | 4.04 | 1512 | 49.0 | 23.1 | 0 |
| 18 | 2026-03-04 11:41:12 | 73.8 | 73.3 | 4.06 | 3.98 | 1500 | 50.0 | 23.0 | 0 |
| 19 | 2026-03-04 11:46:09 | 74.3 | 73.5 | 4.04 | 4.03 | 1493 | 50.6 | 22.9 | 0 |
| 20 | 2026-03-04 11:51:07 | 74.2 | 73.3 | 4.08 | 4.06 | 1521 | 51.0 | 23.1 | 0 |
| 21 | 2026-03-04 11:56:04 | 74.2 | 73.2 | 4.07 | 4.09 | 1492 | 51.4 | 23.5 | 0 |
| 22 | 2026-03-04 12:01:02 | 73.7 | 73.8 | 4.05 | 4.04 | 1487 | 51.7 | 23.1 | 0 |
| 23 | 2026-03-04 12:05:59 | 73.8 | 73.3 | 4.07 | 4.06 | 1502 | 52.2 | 23.0 | 0 |
| 24 | 2026-03-04 12:10:55 | 73.5 | 73.1 | 4.08 | 3.92 | 1507 | 52.9 | 23.1 | 0 |
| 25 | 2026-03-04 12:15:53 | 73.6 | 73.6 | 4.08 | 4.05 | 1501 | 52.8 | 23.4 | 0 |
| 26 | 2026-03-04 12:20:49 | 73.6 | 73.1 | 4.11 | 3.98 | 1509 | 53.6 | 23.3 | 0 |
| 27 | 2026-03-04 12:25:47 | 74.2 | 73.3 | 4.11 | 3.99 | 1497 | 53.8 | 23.3 | 0 |
| 28 | 2026-03-04 12:30:44 | 74.0 | 73.2 | 4.10 | 4.00 | 1501 | 54.0 | 23.4 | 0 |
| 29 | 2026-03-04 12:35:42 | 74.2 | 73.6 | 4.11 | 4.03 | 1494 | 54.2 | 23.2 | 0 |
| 30 | 2026-03-04 12:40:39 | 74.1 | 73.0 | 4.05 | 3.98 | 1508 | 54.6 | 23.4 | 0 |
| 31 | 2026-03-04 12:45:36 | 73.7 | 73.3 | 4.09 | 4.03 | 1489 | 54.9 | 23.4 | 0 |
| 32 | 2026-03-04 12:50:33 | 73.8 | 73.5 | 4.08 | 4.00 | 1505 | 54.8 | 23.3 | 0 |
| 33 | 2026-03-04 12:55:31 | 74.1 | 73.4 | 4.05 | 4.04 | 1508 | 55.2 | 23.5 | 0 |
| 34 | 2026-03-04 13:00:28 | 73.8 | 73.3 | 4.05 | 3.99 | 1493 | 55.2 | 23.5 | 0 |
| 35 | 2026-03-04 13:05:25 | 74.0 | 73.3 | 4.07 | 4.03 | 1505 | 55.6 | 23.5 | 0 |
| 36 | 2026-03-04 13:10:22 | 73.9 | 73.0 | 4.08 | 4.00 | 1508 | 55.9 | 23.5 | 0 |
| 37 | 2026-03-04 13:15:19 | 74.3 | 73.2 | 4.10 | 4.03 | 1508 | 55.6 | 23.7 | 0 |
| 38 | 2026-03-04 13:20:16 | 73.9 | 73.1 | 4.04 | 4.01 | 1507 | 55.7 | 23.4 | 0 |
| 39 | 2026-03-04 13:25:14 | 74.2 | 73.7 | 4.08 | 4.08 | 1499 | 55.6 | 23.5 | 0 |
| 40 | 2026-03-04 13:30:11 | 73.6 | 73.0 | 4.06 | 3.98 | 1510 | 55.9 | 23.7 | 0 |
| 41 | 2026-03-04 13:35:08 | 73.6 | 73.1 | 4.06 | 3.98 | 1506 | 56.0 | 23.5 | 0 |
| 42 | 2026-03-04 13:40:05 | 74.1 | 73.1 | 4.08 | 3.99 | 1502 | 56.0 | 23.5 | 0 |
| 43 | 2026-03-04 13:45:02 | 74.6 | 73.0 | 4.09 | 3.97 | 1501 | 56.1 | 23.8 | 0 |
| 44 | 2026-03-04 13:49:59 | 74.1 | 72.8 | 4.06 | 3.97 | 1506 | 56.2 | 23.7 | 0 |
| 45 | 2026-03-04 13:54:57 | 74.3 | 73.1 | 4.04 | 3.94 | 1508 | 56.3 | 23.7 | 0 |
| 46 | 2026-03-04 13:59:55 | 74.3 | 73.7 | 4.08 | 3.96 | 1510 | 56.5 | 23.8 | 0 |
| 47 | 2026-03-04 14:04:52 | 73.9 | 73.2 | 4.09 | 4.02 | 1505 | 56.7 | 23.9 | 0 |
| 48 | 2026-03-04 14:09:50 | 74.4 | 73.6 | 4.12 | 4.06 | 1505 | 56.4 | 23.9 | 0 |
| 49 | 2026-03-04 14:14:47 | 73.8 | 73.2 | 4.07 | 4.00 | 1503 | 56.6 | 23.9 | 0 |
| 50 | 2026-03-04 14:19:44 | 74.2 | 72.9 | 4.12 | 4.00 | 1498 | 56.8 | 23.9 | 0 |
| 51 | 2026-03-04 14:24:41 | 73.9 | 73.1 | 4.05 | 4.03 | 1500 | 56.9 | 23.8 | 0 |
| 52 | 2026-03-04 14:29:38 | 73.6 | 73.2 | 4.05 | 3.98 | 1510 | 56.7 | 23.9 | 0 |
| 53 | 2026-03-04 14:34:35 | 74.1 | 73.2 | 4.06 | 3.99 | 1505 | 56.7 | 23.8 | 0 |
| 54 | 2026-03-04 14:39:32 | 73.8 | 72.9 | 4.03 | 3.98 | 1497 | 56.8 | 24.0 | 0 |
| 55 | 2026-03-04 14:44:29 | 73.7 | 73.4 | 4.07 | 4.00 | 1502 | 56.7 | 24.0 | 0 |
| 56 | 2026-03-04 14:49:26 | 73.6 | 73.4 | 4.05 | 3.97 | 1489 | 57.0 | 24.0 | 0 |

… (4,944 more rows in the original file)

## TDR-26-03\_and\_TDR-26-04.pdf

[Open the file](inputs/TDR-26-03_and_TDR-26-04.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Form ENG-F-14 Rev B
Page 1 of 2
Salado Gate & Controls, Inc.
Test Discrepancy Report TDR-26-03
Opened
02/16/26, P. Rice
Status
CLOSED 03/02/26
Test
T5, −10 °C, QTP-26-02 Rev B
Requirement
R8 (a) and (c)
Units
TG-0101, -0102, -0103
Configuration
40-1150 Rev C, gearbox 40-1187 Rev
B
1. What happened
At −10 °C and 2,500 lbf, average motor current was over the 6.7 A limit on two of three units. TG-0102 read 6.88 and
6.84 A. TG-0103 read 6.93 A on run 1 and tripped on overload 3.1 in into run 2. TG-0101 passed at 6.58 and 6.55 A.
Speed was above 4.0 in/min on every completed run. Nothing was damaged.
2. Cause (P. Rodriguez, 02/17/26)
Gearbox grease too stiff at −10 °C. The grease on 40-1187 Rev B is an NLGI 2 lithium complex with a mineral oil base.
Churning drag in the worm gearbox adds about 0.5 to 0.8 A at −10 °C compared with the hot runs on the same units.
Checks on TG-0103 at −10 °C: input shaft heavy by hand with the grease in, motor alone normal, stem and nut normal.
The trip itself worked as designed. Current was close enough to the 7.0 A setting that normal ripple held it over for the
0.25 s delay.
3. Corrective action
ECN-0412, released 02/17/26. Gearbox grease changed to an NLGI 1 synthetic (PAO base) rated to −40 °C. No
change to parts, fill quantity, trip setting or firmware. Gearbox 40-1187 goes from Rev B to Rev C. Top assembly
40-1150 goes from Rev C to Rev D. All three units regreased 02/18/26 (W. Phillips).
4. Disposition and retest
Repeat on all three units: T1, T3, and T5 hot and cold.
T3 is included because the trip works on motor current. With less gearbox drag, more of the 7.0 A reaches the stem and
trip thrust goes up.
T2 and T4 are not repeated. The encoder sits on the drive nut sleeve after the gearbox, and the single-start Acme stem
is self-locking by itself. Neither depends on gearbox grease. Results from 02/05/26 and 02/06/26 stand for Rev D.
T6 and T7 to be run on Rev D units only.
5. Retest result
T1, T3 and T5 repeated 02/19/26 to 03/02/26. All within limits. Data in TG-2500_qual_data.xlsx, set "Repeat".
Role
Name
Signed
Date
Engineering
Paul Rodriguez
P. Rodriguez
03/02/26
Engineering Manager
Alice Ford
A. Ford
03/02/26
Quality, closed by
Roy Mendez
R. Mendez
03/02/26

--- page 2 of 2 ---
Form ENG-F-14 Rev B
Page 2 of 2
Salado Gate & Controls, Inc.
Test Discrepancy Report TDR-26-04
Opened
03/11/26, P. Rice
Status
CLOSED 03/31/26
Test
T7 endurance, QTP-26-02 Rev B
Requirement
R10 (no limit missed)
Unit
TG-0103
Configuration
40-1150 Rev D, gearbox 40-1187 Rev
C
1. What happened
Building power failed at 02:14 (logger clock) on 03/11/26 during a thunderstorm. The bench supply, air compressor and
logger went down. 1,501 cycles were complete. The run was restarted at 08:05 the same morning.
2. Cause
Utility outage. Not related to the unit. The cycle in progress was not counted.
3. Disposition
Count continues from 1,501. QTP-26-02 section 7 (T7) allows interruptions if the unit is not adjusted. TG-0103 was not
opened, adjusted or moved by hand. Its position output read the same before and after the outage, with no re-homing
needed.
4. Result
Run completed to 5,000 cycles on 03/26/26 with no fault codes. Post-endurance T1 and T2 completed 03/30/26 and
03/31/26.
Role
Name
Signed
Date
Engineering
Paul Rodriguez
P. Rodriguez
03/11/26
Engineering Manager
Alice Ford
A. Ford
03/11/26
Quality, closed by
Roy Mendez
R. Mendez
03/31/26
```

## TG-2500\_qual\_data.xlsx

[Open the file](inputs/TG-2500_qual_data.xlsx) · Excel workbook, 29 KB

**Sheet: Units**

| TG-2500 qualification units |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Test plan QTP-26-02 Rev B. All three built from the January pilot lot, traveler 26-0117. |   |   |   |   |   |   |   |   |
| Serial no. | Top assy 40-1150 as received | Gearbox 40-1187 as received | Top assy after ECN-0412 | Gearbox after ECN-0412 | Controller bd 50-0231 | Firmware | Regrease date | Tests run |
| TG-0101 | Rev C | Rev B | Rev D | Rev C | Rev E | 3.2.1 | 2026-02-18 | T1 T2 T3 T4 T5, repeat T1 T3 T5 |
| TG-0102 | Rev C | Rev B | Rev D | Rev C | Rev E | 3.2.1 | 2026-02-18 | T1 T2 T3 T4 T5, repeat T1 T3 T5, T6 |
| TG-0103 | Rev C | Rev B | Rev D | Rev C | Rev E | 3.2.1 | 2026-02-18 | T1 T2 T3 T4 T5, repeat T1 T3 T5, T7, post-T7 T1 T2 |

**Sheet: T1 Thrust-Speed**

| T1  Travel speed and motor current vs thrust |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Raise direction, timed over 10.000 in of stem travel (gate 7 to 17 in). Current is the average over the timed travel. |   |   |   |   |   |   |   |   |   |   |   |
| Config = top assembly 40-1150 revision. Speeds not worked out yet. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Unit | Config | Set | Thrust setpoint (lbf) | Thrust actual (lbf) | Run | Time for 10.000 in (s) | Avg motor current (A) | Supply at terminals (VDC) | Lab temp (°C) | Note |
| 2026-02-03 | TG-0101 | Rev C | Initial | 0 | 0 | 1 | 110.8 | 1.3 | 24.02 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 0 | 0 | 2 | 111.3 | 1.25 | 24.01 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 0 | 0 | 3 | 111.5 | 1.28 | 23.98 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 625 | 630 | 1 | 116.5 | 2.46 | 24.04 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 625 | 621 | 2 | 116 | 2.45 | 24.04 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 625 | 624 | 3 | 116.1 | 2.44 | 24.03 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 1250 | 1249 | 1 | 121.3 | 3.57 | 24.01 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 1250 | 1242 | 2 | 121.6 | 3.55 | 24 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 1250 | 1249 | 3 | 121.3 | 3.6 | 24.01 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 1875 | 1885 | 1 | 127 | 4.71 | 23.96 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 1875 | 1878 | 2 | 126.8 | 4.77 | 23.98 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 1875 | 1878 | 3 | 126.5 | 4.74 | 23.97 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 2500 | 2495 | 1 | 132.8 | 5.85 | 23.99 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 2500 | 2506 | 2 | 132 | 5.81 | 23.96 | 21.6 |   |
| 2026-02-03 | TG-0101 | Rev C | Initial | 2500 | 2497 | 3 | 132.3 | 5.86 | 23.96 | 21.6 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 0 | 0 | 1 | 114.6 | 1.44 | 24.01 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 0 | 0 | 2 | 114.3 | 1.43 | 23.96 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 0 | 0 | 3 | 114.1 | 1.41 | 23.98 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 625 | 626 | 1 | 118.4 | 2.58 | 24.01 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 625 | 621 | 2 | 119.3 | 2.56 | 23.99 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 625 | 630 | 3 | 118.9 | 2.5 | 24.01 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1250 | 1253 | 1 | 124.9 | 3.74 | 24.06 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1250 | 1256 | 2 | 124.5 | 3.72 | 24.02 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1250 | 1250 | 3 | 124.5 | 3.77 | 24.02 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1875 | 1876 | 1 | 130.8 | 4.9 | 23.96 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1875 | 1622 | 2 | 127.7 | 4.4 | 23.97 | 21.9 | VOID - regulator set low, thrust out of tolerance. Rerun as 2A. |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1875 | 1873 | 2A | 129.8 | 4.87 | 23.97 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 1875 | 1875 | 3 | 130.3 | 4.89 | 24.01 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 2500 | 2489 | 1 | 136.6 | 6.03 | 24.04 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 2500 | 2498 | 2 | 136 | 6.02 | 24 | 21.9 |   |
| 2026-02-03 | TG-0102 | Rev C | Initial | 2500 | 2495 | 3 | 135.9 | 5.97 | 23.98 | 21.9 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 0 | 0 | 1 | 112.4 | 1.36 | 23.96 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 0 | 0 | 2 | 112.7 | 1.38 | 24.01 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 0 | 0 | 3 | 112.2 | 1.39 | 24 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 625 | 629 | 1 | 116.8 | 2.5 | 24 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 625 | 624 | 2 | 116.7 | 2.47 | 24.01 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 625 | 618 | 3 | 117.1 | 2.46 | 24.03 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 1250 | 1251 | 1 | 122.7 | 3.68 | 24 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 1250 | 1250 | 2 | 122.7 | 3.66 | 24.07 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 1250 | 1252 | 3 | 122.8 | 3.65 | 23.98 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 1875 | 1872 | 1 | 128.8 | 4.82 | 24.03 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 1875 | 1873 | 2 | 127.7 | 4.81 | 24.01 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 1875 | 1877 | 3 | 127.3 | 4.76 | 23.97 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 2500 | 2510 | 1 | 134.5 | 5.96 | 24.05 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 2500 | 2502 | 2 | 133.9 | 5.97 | 24.03 | 22.4 |   |
| 2026-02-04 | TG-0103 | Rev C | Initial | 2500 | 2501 | 3 | 134.5 | 5.94 | 24.03 | 22.4 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 0 | 0 | 1 | 110.4 | 1.1 | 24.02 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 0 | 0 | 2 | 110.9 | 1.14 | 23.97 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 0 | 0 | 3 | 110.8 | 1.17 | 24.01 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 625 | 629 | 1 | 116.1 | 2.28 | 23.95 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 625 | 629 | 2 | 116.4 | 2.3 | 24.01 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 625 | 628 | 3 | 115.6 | 2.29 | 23.99 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 1250 | 1250 | 1 | 120.1 | 3.42 | 24.02 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 1250 | 1254 | 2 | 120.9 | 3.41 | 24.08 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 1250 | 1247 | 3 | 121 | 3.44 | 23.98 | 22.8 |   |
| 2026-02-19 | TG-0101 | Rev D | Repeat | 1875 | 1876 | 1 | 126.4 | 4.56 | 23.99 | 22.8 |   |

… (50 more rows in the original file)

**Sheet: T2 Position**

| T2  Position output accuracy |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Horizontal bench, stem drag only. Stem position read on linear scale LS-02 (0 = closed). Output read on DMM-11 into 250 ohm. |   |   |   |   |   |   |   |   |
| Config = top assembly 40-1150 revision. mA not converted. |   |   |   |   |   |   |   |   |
| Date | Unit | Config | Set | Run | Approach | Nominal stop (in) | Scale reading (in) | Position output (mA) |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Raise | 2 | 2.008 | 5.362 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Raise | 7 | 6.995 | 8.68 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Raise | 12 | 11.999 | 12.011 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Raise | 17 | 16.997 | 15.339 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Raise | 22 | 22.008 | 18.671 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Lower | 22 | 21.992 | 18.654 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Lower | 17 | 17.002 | 15.334 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Lower | 12 | 12.012 | 12.01 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Lower | 7 | 6.999 | 8.676 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 1 | Lower | 2 | 2.004 | 5.353 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Raise | 2 | 2.006 | 5.36 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Raise | 7 | 6.997 | 8.679 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Raise | 12 | 11.995 | 12.008 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Raise | 17 | 17.002 | 15.341 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Raise | 22 | 22.006 | 18.67 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Lower | 22 | 22.003 | 18.661 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Lower | 17 | 16.999 | 15.332 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Lower | 12 | 12.002 | 12.009 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Lower | 7 | 7.001 | 8.678 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 2 | Lower | 2 | 1.994 | 5.343 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Raise | 2 | 1.997 | 5.356 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Raise | 7 | 6.996 | 8.683 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Raise | 12 | 12.001 | 12.011 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Raise | 17 | 16.997 | 15.337 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Raise | 22 | 22.001 | 18.668 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Lower | 22 | 22.013 | 18.666 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Lower | 17 | 16.998 | 15.33 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Lower | 12 | 12.001 | 12.006 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Lower | 7 | 6.997 | 8.676 |
| 2026-02-05 | TG-0101 | Rev C | Initial | 3 | Lower | 2 | 1.995 | 5.346 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Raise | 2 | 2.007 | 5.301 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Raise | 7 | 7.009 | 8.645 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Raise | 12 | 11.995 | 11.982 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Raise | 17 | 16.995 | 15.328 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Raise | 22 | 22.001 | 18.676 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Lower | 22 | 22.001 | 18.669 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Lower | 17 | 17.003 | 15.324 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Lower | 12 | 11.998 | 11.975 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Lower | 7 | 7.01 | 8.638 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 1 | Lower | 2 | 2.001 | 5.287 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Raise | 2 | 1.997 | 5.295 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Raise | 7 | 7.01 | 8.646 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Raise | 12 | 12 | 11.985 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Raise | 17 | 16.999 | 15.33 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Raise | 22 | 22.005 | 18.678 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Lower | 22 | 21.996 | 18.665 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Lower | 17 | 17 | 15.322 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Lower | 12 | 11.992 | 11.972 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Lower | 7 | 7.004 | 8.636 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 2 | Lower | 2 | 2.001 | 5.29 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 3 | Raise | 2 | 1.997 | 5.294 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 3 | Raise | 7 | 6.996 | 8.636 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 3 | Raise | 12 | 12.013 | 11.995 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 3 | Raise | 17 | 16.997 | 15.329 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 3 | Raise | 22 | 22.004 | 18.679 |
| 2026-02-05 | TG-0102 | Rev C | Initial | 3 | Lower | 22 | 21.994 | 18.665 |

… (64 more rows in the original file)

**Sheet: T3 Overload**

| T3  Overload trip against fixed stop |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trip setting 7.0 A (factory default). Time = first sample at or above 7.0 A to motor enable off, from DAQ-03 at 100 Hz. |   |   |   |   |   |   |   |   |   |
| Date | Unit | Config | Set | Direction | Trip | Peak thrust (lbf) | Time over setting to shutoff (s) | Fault latched? | Note |
| 2026-02-06 | TG-0101 | Rev C | Initial | Raise | 1 | 3291 | 0.26 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Raise | 2 | 3331 | 0.3 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Raise | 3 | 3302 | 0.28 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Raise | 4 | 3294 | 0.29 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Raise | 5 | 3324 | 0.28 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Lower | 1 | 3276 | 0.29 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Lower | 2 | 3269 | 0.26 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Lower | 3 | 3271 | 0.28 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Lower | 4 | 3291 | 0.27 | Yes |   |
| 2026-02-06 | TG-0101 | Rev C | Initial | Lower | 5 | 3261 | 0.27 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Raise | 1 | 3203 | 0.28 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Raise | 2 | 3229 | 0.28 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Raise | 3 | 3233 | 0.3 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Raise | 4 | 3248 | 0.28 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Raise | 5 | 3230 | 0.26 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Lower | 1 | 3195 | 0.27 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Lower | 2 | 3212 | 0.29 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Lower | 3 | 3202 | 0.29 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Lower | 4 | 3179 | 0.3 | Yes |   |
| 2026-02-06 | TG-0102 | Rev C | Initial | Lower | 5 | 3182 | 0.27 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Raise | 1 | 3280 | 0.25 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Raise | 2 | 3278 | 0.29 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Raise | 3 | 3295 | 0.28 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Raise | 4 | 3262 | 0.28 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Raise | 5 | 3267 | 0.29 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Lower | 1 | 3263 | 0.27 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Lower | 2 | 3248 | 0.29 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Lower | 3 | 3239 | 0.27 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Lower | 4 | 3196 | 0.28 | Yes |   |
| 2026-02-06 | TG-0103 | Rev C | Initial | Lower | 5 | 3265 | 0.3 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Raise | 1 | 3410 | 0.28 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Raise | 2 | 3391 | 0.26 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Raise | 3 | 3425 | 0.28 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Raise | 4 | 3394 | 0.26 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Raise | 5 | 3368 | 0.29 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Lower | 1 | 3332 | 0.28 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Lower | 2 | 3379 | 0.3 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Lower | 3 | 3380 | 0.28 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Lower | 4 | 3395 | 0.27 | Yes |   |
| 2026-02-20 | TG-0101 | Rev D | Repeat | Lower | 5 | 3378 | 0.3 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Raise | 1 | 3318 | 0.26 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Raise | 2 | 3342 | 0.29 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Raise | 3 | 3343 | 0.29 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Raise | 4 | 3330 | 0.28 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Raise | 5 | 3314 | 0.3 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Lower | 1 | 3284 | 0.27 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Lower | 2 | 3300 | 0.27 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Lower | 3 | 3285 | 0.29 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Lower | 4 | 3304 | 0.25 | Yes |   |
| 2026-02-20 | TG-0102 | Rev D | Repeat | Lower | 5 | 3280 | 0.27 | Yes |   |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Raise | 1 | 3351 | 0.3 | Yes |   |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Raise | 2 | 3413 | 0.28 | Yes |   |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Raise | 3 | 3385 | 0.26 | Yes | trace saved: T3\_trip\_trace\_TG-0103\_RevD\_raise3.csv |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Raise | 4 | 3367 | 0.27 | Yes |   |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Raise | 5 | 3359 | 0.29 | Yes |   |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Lower | 1 | 3306 | 0.31 | Yes |   |
| 2026-02-20 | TG-0103 | Rev D | Repeat | Lower | 2 | 3311 | 0.3 | Yes |   |

… (3 more rows in the original file)

**Sheet: T4 Hold**

| T4  Static hold, power off |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Dial indicator DI-05 on stem, 0.0005 in graduations. |   |   |   |   |   |   |   |   |
| Date | Unit | Config | Thrust (lbf) | Start | End | Minutes | Indicator at start (in) | Indicator at end (in) |
| 2026-02-06 | TG-0101 | Rev C | 3128 | 09:05 | 10:05 | 60 | 0 | 0.001 |
| 2026-02-06 | TG-0102 | Rev C | 3131 | 10:30 | 11:34 | 64 | 0 | 0.0025 |
| 2026-02-06 | TG-0103 | Rev C | 3126 | 13:10 | 14:10 | 60 | 0.0005 | 0.002 |

**Sheet: T5 Temperature**

| T5  Operation at temperature extremes, rated thrust |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Insulated box TB-01 around actuator on the load frame, one unit at a time. Raise direction, 10.000 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Unit | Config | Set | Condition | Soak (h) | Box air (°C) | Gearbox housing at start (°C) | Thrust (lbf) | Run | Time for 10.000 in (s) | Avg motor current (A) | Overload trip? | Note |
| 2026-02-09 | TG-0101 | Rev C | Initial | Hot | 4 | 60.1 | 59.2 | 2503 | 1 | 139.8 | 6.04 | No |   |
| 2026-02-09 | TG-0101 | Rev C | Initial | Hot | 4 | 59.7 | 59.9 | 2498 | 2 | 139.8 | 6.07 | No |   |
| 2026-02-10 | TG-0102 | Rev C | Initial | Hot | 4 | 60.1 | 59.5 | 2490 | 1 | 143.8 | 6.17 | No |   |
| 2026-02-10 | TG-0102 | Rev C | Initial | Hot | 4 | 60.4 | 60.5 | 2498 | 2 | 144 | 6.21 | No |   |
| 2026-02-11 | TG-0103 | Rev C | Initial | Hot | 4 | 60.6 | 58.9 | 2496 | 1 | 141.2 | 6.11 | No |   |
| 2026-02-11 | TG-0103 | Rev C | Initial | Hot | 4 | 59.7 | 60.7 | 2487 | 2 | 142.1 | 6.13 | No |   |
| 2026-02-12 | TG-0101 | Rev C | Initial | Cold | 4 | -9.8 | -9.5 | 2508 | 1 | 141.6 | 6.58 | No |   |
| 2026-02-12 | TG-0101 | Rev C | Initial | Cold | 4 | -10 | -8.3 | 2497 | 2 | 141.3 | 6.55 | No |   |
| 2026-02-13 | TG-0102 | Rev C | Initial | Cold | 4 | -9.6 | -8.9 | 2498 | 1 | 146.3 | 6.88 | No |   |
| 2026-02-13 | TG-0102 | Rev C | Initial | Cold | 4 | -10 | -7.9 | 2504 | 2 | 146.4 | 6.84 | No |   |
| 2026-02-16 | TG-0103 | Rev C | Initial | Cold | 4 | -9.9 | -9.7 | 2496 | 1 | 145.3 | 6.93 | No |   |
| 2026-02-16 | TG-0103 | Rev C | Initial | Cold | 4 | -10.3 | -8.3 | 2496 | 2 |   |   | Yes | Overload trip at 3.1 in of travel. No time or average taken. |
| 2026-02-23 | TG-0101 | Rev D | Repeat | Hot | 4 | 59.4 | 59 | 2512 | 1 | 139.4 | 5.93 | No |   |
| 2026-02-23 | TG-0101 | Rev D | Repeat | Hot | 4 | 60.5 | 60.3 | 2503 | 2 | 139.5 | 5.95 | No |   |
| 2026-02-24 | TG-0102 | Rev D | Repeat | Hot | 4 | 60.3 | 59.7 | 2496 | 1 | 143.3 | 6.08 | No |   |
| 2026-02-24 | TG-0102 | Rev D | Repeat | Hot | 4 | 60.2 | 60.6 | 2507 | 2 | 143.1 | 6.05 | No |   |
| 2026-02-25 | TG-0103 | Rev D | Repeat | Hot | 4 | 60.7 | 59.3 | 2501 | 1 | 140.2 | 5.99 | No |   |
| 2026-02-25 | TG-0103 | Rev D | Repeat | Hot | 4 | 60.1 | 60.1 | 2503 | 2 | 140.7 | 6.02 | No |   |
| 2026-02-26 | TG-0101 | Rev D | Repeat | Cold | 4 | -10.3 | -9.5 | 2496 | 1 | 138.4 | 6.03 | No |   |
| 2026-02-26 | TG-0101 | Rev D | Repeat | Cold | 4 | -10.5 | -8.2 | 2512 | 2 | 138.5 | 6.01 | No |   |
| 2026-02-27 | TG-0102 | Rev D | Repeat | Cold | 4 | -9.3 | -9.8 | 2503 | 1 | 142.5 | 6.19 | No |   |
| 2026-02-27 | TG-0102 | Rev D | Repeat | Cold | 4 | -10.3 | -8.6 | 2497 | 2 | 142 | 6.16 | No |   |
| 2026-03-02 | TG-0103 | Rev D | Repeat | Cold | 4 | -9.6 | -9.3 | 2500 | 1 | 139.6 | 6.12 | No |   |
| 2026-03-02 | TG-0103 | Rev D | Repeat | Cold | 4 | -9.8 | -8.4 | 2502 | 2 | 139.9 | 6.07 | No |   |

**Sheet: T6 Water jet**

| T6  Water jet, IPX5 |   |
|---|---|
| TG-0102 (40-1150 Rev D), 03/03/26, cover torqued per drawing, cord grips plugged. |   |
| Item | Recorded |
| Nozzle | 6.3 mm IPX5 nozzle |
| Flow rate | 12.6 L/min (FM-02) |
| Distance | 2.8 m |
| Duration | 4 min, all sides and top |
| Water / air temp | 19 °C / 22 °C |
| Electronics compartment | Dry. Indicator paper no change. |
| Gearbox vent side | Dry |
| Cover gasket | Two drops on the outer lip, outboard of the gasket. None inboard. |
| Insulation resistance before, 250 VDC | 85 Mohm |
| Insulation resistance after, 250 VDC | 68 Mohm |
| Function check after | Full travel up and down, no fault, 4.00 mA closed / 20.01 mA open |

**Sheet: T7 Checks**

| T7  Stem nut backlash checks, TG-0103 |   |   |   |   |
|---|---|---|---|---|
| Axial push-pull on stem, 50 lbf each way, dial indicator DI-05. Cycle data is in the logger CSV. |   |   |   |   |
| Times are logger clock (CST). |   |   |   |   |
| Cycles completed | Date and time | Backlash (in) | Visual | By |
| 0 | 03/04/26 09:10 | 0.006 | New stem nut, stem greased | PR |
| 1000 | 03/09/26 08:10 | 0.0075 | OK | PR |
| 2000 | 03/13/26 08:10 | 0.009 | OK, some bronze color in stem grease | PR |
| 3000 | 03/17/26 08:10 | 0.0105 | OK | PR |
| 4000 | 03/23/26 08:10 | 0.0115 | OK | PR |
| 5000 | 03/27/26 08:10 | 0.013 | OK. Bronze fines in stem grease, no scoring on stem. No leaks at gearbox. | PR |

**Sheet: Equipment**

| Equipment used |   |   |   |   |   |
|---|---|---|---|---|---|
| From the cal log, checked by R. Mendez 04/01/26. |   |   |   |   |   |
| ID | Description | Accuracy | Last cal | Cal due | Used for |
| LC-07 | Load cell, S-type, 5,000 lbf | ±0.1% FS | 2025-03-04 | 2026-03-03 | T1, T3, T4, T5 (Feb 3 to Mar 2) |
| LC-09 | Load cell, S-type, 5,000 lbf | ±0.1% FS | 2025-11-12 | 2026-11-11 | T7 and post-T7 T1 (Mar 4 on) |
| CS-04 | Current shunt, 50 A / 50 mV | ±0.25% rdg | 2025-08-19 | 2026-08-18 | T1, T3, T5, T7 |
| DAQ-03 | Data logger, 16-channel, 100 Hz | ±0.05% FS, clock ±50 ppm | 2025-08-19 | 2026-08-18 | T1, T3, T5, T7 |
| LS-02 | Linear scale, 36 in, 0.001 in | ±0.002 in | 2025-10-06 | 2026-10-05 | T1, T2, T5 |
| DMM-11 | Digital multimeter, 5½ digit | ±0.02% rdg on 20 mA range | 2025-06-23 | 2026-06-22 | T1, T2, T5, T6 |
| DI-05 | Dial indicator, 0.0005 in | ±0.0005 in | 2025-09-15 | 2026-09-14 | T4, T7 |
| TC-12 | Thermocouple reader, type T | ±0.5 °C | 2025-07-08 | 2026-07-07 | T5, T7, lab temp |
| FM-02 | Flow meter, 2 to 40 L/min | ±2% rdg | 2025-12-01 | 2026-11-30 | T6 |
| IR-01 | Insulation tester, 250/500 VDC | ±5% rdg | 2025-06-23 | 2026-06-22 | T6 |
| TB-01 | Insulated temperature box | n/a, air temp by TC-12 | n/a | n/a | T5 |
| PS-06 | DC supply, 0 to 30 V, 20 A | n/a, set by DMM-11 | n/a | n/a | All powered tests |

## Test\_Log\_QTP-26-02.docx

[Open the file](inputs/Test_Log_QTP-26-02.docx) · Word document, 39 KB

#### Test Log: TG-2500 Qualification

QTP-26-02 Rev B. Test tech: Pedro Rice. Numbers are in TG-2500_qual_data.xlsx, this is just what happened and when.

| **Date**             | **Test**       | **Notes**                                                                                                                                                                                                     |
|----------------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 02/02/26             | All            | Received TG-0101, -0102, -0103 from pilot lot. Visual OK, nameplates OK. 40-1150 Rev C, gearbox 40-1187 Rev B, fw 3.2.1 on all three. Trip setting read back 7.0 A on all.                                    |
| 02/03/26             | T1             | Ran 0101 a.m., 0102 p.m. On 0102 at 1875 lbf run 2, I had the cylinder regulator low (1622 lbf). Voided, reran as 2A.                                                                                         |
| 02/04/26             | T1             | 0103 done.                                                                                                                                                                                                    |
| 02/05/26             | T2             | All three on horizontal bench.                                                                                                                                                                                |
| 02/06/26             | T3 / T4        | T3 all units, 5 each way, fault latched every time, resets fine. T4 after. 0102 ran 64 min because I was on the phone.                                                                                        |
| 02/09 to 02/11/26    | T5 hot         | One unit a day in the insulated box, 4 h soak. No trouble.                                                                                                                                                    |
| 02/12/26             | T5 cold        | 0101 at −10. Ran OK but current is up around 6.6 A. Limit 6.7.                                                                                                                                                |
| 02/13/26             | T5 cold        | 0102 over 6.7 A on both runs. Finished the travel. Told Alice and Paul, they want 0103 run cold as is before anything gets changed.                                                                           |
| 02/16/26             | T5 cold        | 0103 over on run 1, tripped on overload at 3.1 in on run 2. Stopped. Opened TDR-26-03.                                                                                                                        |
| 02/17/26             | TDR            | Paul and I pulled the gearbox cover on 0103 cold. Grease stiff, hand turning the input noticeably heavier than at room temp. Motor alone on the bench at −10 draws normal no-load current. Stem and nut fine. |
| 02/18/26             | TDR            | Willie cleaned out and regreased all three gearboxes per ECN-0412. Same gears, bearings and seals went back in. Units now 40-1150 Rev D.                                                                      |
| 02/19/26             | T1 repeat      | 0101 and 0102.                                                                                                                                                                                                |
| 02/20/26             | T1 / T3 repeat | 0103 T1 a.m. T3 all units p.m. Saved trace from 0103 raise trip 3 for the report.                                                                                                                             |
| 02/23 to 02/25/26    | T5 hot repeat  | 0101, 0102, 0103. OK. No grease at seals or vent.                                                                                                                                                             |
| 02/26/26 to 03/02/26 | T5 cold repeat | 0101 Thu, 0102 Fri, 0103 Mon. No trips. Current way down from before.                                                                                                                                         |
| 03/03/26             | T6             | 0102 water jet in the wash bay. 12.6 L/min, 2.8 m, 4 min. Two drops on outer lip of cover gasket, nothing inside. Function check OK. LC-07 pulled for cal (due today), LC-09 goes on the frame.               |
| 03/04/26             | T7 start       | 0103 on endurance, started 10:12. Backlash 0.0060 at zero cycles.                                                                                                                                             |
| 03/09/26             | T7             | 1,000 check. Logger is still on CST so it's an hour behind the wall clock, leaving it alone till the run is done.                                                                                             |
| 03/11/26             | T7             | Storm took out building power 02:14 logger time. Run stopped after cycle 1,501, came back 08:05. Unit not touched, position read the same before and after. TDR-26-04.                                        |
| 03/13/26             | T7             | 2,000 check.                                                                                                                                                                                                  |
| 03/17/26             | T7             | 3,000 check.                                                                                                                                                                                                  |
| 03/23/26             | T7             | 4,000 check. It got there Friday night and sat until this morning.                                                                                                                                            |
| 03/27/26             | T7 end         | 5,000 finished last night 19:29. Backlash 0.0130. Some bronze fines in the stem grease, stem not scored, no leaks, no faults in controller log. Let it cool.                                                  |
| 03/30/26             | T1 post        | 0103, LC-09.                                                                                                                                                                                                  |
| 03/31/26             | T2 post        | 0103\. All done.                                                                                                                                                                                              |
| 04/01/26             |                | Equipment list checked with Roy. Units tagged QUAL, shelf 4.                                                                                                                                                  |
