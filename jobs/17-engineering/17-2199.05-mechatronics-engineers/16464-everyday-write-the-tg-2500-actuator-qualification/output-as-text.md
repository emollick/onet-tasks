# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QTR-26-02\_RevA\_TG-2500\_Qualification\_Report.docx

[Open the file](output/QTR-26-02_RevA_TG-2500_Qualification_Report.docx) · Word document, 869 KB

**Qualification Test Report: TG-2500 Electric Slide Gate Actuator, 24 VDC**

| **Report no.**           | QTR-26-02                                                                                                                             |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **Revision and date**    | Rev A, April 9, 2026                                                                                                                  |
| **Product and part no.** | TG-2500, top assembly 40-1150 Rev D                                                                                                   |
| **Test plan or spec**    | Test plan QTP-26-02 Rev B. Product specification 30-0088 Rev A.                                                                       |
| **Customer and PO**      | Frio Bend Water Control and Improvement District No. 3, PO FB-2291 (14 units)                                                         |
| **Test dates**           | February 3 to March 31, 2026                                                                                                          |
| **Result**               | **Qualified: top assembly 40-1150 Rev D** (with gearbox 40-1187 Rev C). Top assembly 40-1150 Rev C did not pass and is not qualified. |

Table 1. Requirements and worst-case results of record

**Signatures**

|                               | **Name and title**              | **Signature** | **Date** |
|-------------------------------|---------------------------------|---------------|----------|
| **Prepared by**               | Ethan Tran                      |               |          |
| **Reviewed by (Quality)**     | Roy Mendez, Quality             |               |          |
| **Approved by (Engineering)** | Alice Ford, Engineering Manager |               |          |

Table 2. Reference documents

**Revision history**

| **Rev** | **Date** | **Change**    |
|---------|----------|---------------|
| A       | 04/09/26 | First release |

Table 3. TG-2500 main data

#### 1 Summary

We tested three TG-2500 actuators, serial numbers TG-0101, TG-0102 and TG-0103, against the twelve requirements of test plan QTP-26-02 Rev B. **The design meets all twelve and is qualified, in one configuration only.**

[TABLE]

Table 4. Configuration of the units tested

**The design did not pass the first time.** In February, at −10 °C and rated thrust, two of the three units drew more motor current than the limit allows, and one of them shut itself off on overload 3.1 in into its second run. The gearbox grease was too stiff in the cold. We changed the grease, regreased all three units, and repeated the tests that the grease could affect. Every repeat passed. The highest cold current is now 6.19 A against a limit of 6.7 A. Section 7.1 gives the full account.

Three points to know before relying on this result:

- The static hold test (R7) was run before the grease change and was not repeated. Section 7.1 gives the reason.

- Water jet and endurance were each run on one unit, as the plan calls for.

- The smallest margin is at the overload trip: the highest peak was 3,425 lbf against a maximum of 3,500 lbf.

Table 1 compares each requirement with the worst result found on any unit in any valid run. Section 8 lists the limits of the evidence.

[TABLE]

Table 5. Tests by top assembly revision

\* Run before the grease change and carried over to Rev D (Section 7.1). Top assembly Rev C failed R8: cold current reached 6.93 A, and one run tripped.

#### 2 Scope and references

This report gives the results of the qualification tests that QTP-26-02 requires before the TG-2500 is released for production. It is also the submittal that Frio Bend Water Control and Improvement District No. 3 asked for before shipment of the 14 units on PO FB-2291. Table 2 lists the documents that apply.

| **Document**                | **Title or content**                                                          |
|-----------------------------|-------------------------------------------------------------------------------|
| QTP-26-02 Rev B, 01/23/26   | Qualification test plan. Source of requirements R1 to R12 and tests T1 to T7. |
| 30-0088 Rev A               | TG-2500 product specification                                                 |
| 40-1150 Rev C and Rev D     | Top assembly, TG-2500                                                         |
| 40-1187 Rev B and Rev C     | Gearbox assembly, 60:1 worm                                                   |
| 50-0231 Rev E               | Controller board, firmware 3.2.1                                              |
| ECN-0412, released 02/17/26 | Engineering change notice for the gearbox grease                              |
| TDR-26-03, closed 03/02/26  | Test discrepancy report: high current and overload trip at −10 °C             |
| TDR-26-04, closed 03/31/26  | Test discrepancy report: power failure during endurance                       |
| IEC 60529                   | Degrees of protection provided by enclosures (IP Code)                        |

Table 6. Test equipment

#### 3 Item tested

The TG-2500 raises and lowers a flat slide gate on a canal turnout, over as much as 24 in of travel, from a solar-charged 24 V battery. A motor drives a worm gearbox. The worm wheel turns a bronze nut, and the nut moves a threaded stem that is fixed to the gate and cannot rotate. One turn of the nut moves the gate 0.200 in.

The gearbox is filled with grease, so the motor has to push the gears through the grease as well as move the gate. That matters in Section 7.1. The controller measures motor current. If the current stays above 7.0 A for 0.25 s, the controller shuts the motor off and holds a fault until it is reset. This is the overload trip, and it protects the stem and gate if something jams.

An encoder on the nut sleeve reports stem position as a 4 to 20 mA signal. Table 3 gives the main data. Table 4 gives the revision of each unit as received and as retested. All three came from the January pilot lot (traveler 26-0117).

| **Item**            | **Value**                                                                 |
|---------------------|---------------------------------------------------------------------------|
| Rated thrust        | 2,500 lbf, raise and lower                                                |
| Travel              | 0 to 24 in (0 = gate closed)                                              |
| Stem and nut        | 1-1/4-5 Acme, single start, 0.200 in lead; 304 stainless stem, bronze nut |
| Gearbox             | 60:1 worm, grease filled                                                  |
| Motor               | 24 VDC brushed permanent magnet, 1/6 hp, 50% duty                         |
| Controller          | 50-0231, overload trip at 7.0 A with 0.25 s delay, latched fault          |
| Position output     | 4 to 20 mA; 4 mA = 0 in, 20 mA = 24 in                                    |
| Enclosure           | Cast aluminum, gasketed cover, IPX5                                       |
| Service temperature | −10 to +60 °C                                                             |

Table 7. Test sequence

[TABLE]

Table 8. T1 results at 2,500 lbf, three runs each

The only difference between Rev C and Rev D is the gearbox grease (ECN-0412). Gears, bearings, seals, fill quantity, trip setting and firmware are the same.

**Configuration qualified:** top assembly 40-1150 Rev D, with gearbox 40-1187 Rev C, controller board 50-0231 Rev E, firmware 3.2.1 and trip setting 7.0 A. Table 5 shows which revision each test was run on, and which result is the result of record.

| **Test**                | **40-1150 Rev C**                 | **40-1150 Rev D**                                  | **Result of record** |
|-------------------------|-----------------------------------|----------------------------------------------------|----------------------|
| T1 Speed and current    | All three units                   | All three units, and TG-0103 again after endurance | Rev D                |
| T2 Position output      | All three units                   | TG-0103 after endurance                            | Rev C, carried over  |
| T3 Overload trip        | All three units                   | All three units                                    | Rev D                |
| T4 Static hold          | All three units                   | Not run                                            | Rev C, carried over  |
| T5 Temperature extremes | All three units; failed at −10 °C | All three units                                    | Rev D                |
| T6 Water jet            | Not run                           | TG-0102                                            | Rev D                |
| T7 Endurance            | Not run                           | TG-0103                                            | Rev D                |

Table 9. T2 results, 30 readings per unit (02/05/26)

#### 4 Test equipment

Table 6 lists the equipment. Every instrument was in calibration on each day it was used. Load cell LC-07 was last used on 03/02/26 and its calibration was due on 03/03/26, so LC-09 replaced it before endurance began.

| **ID** | **Description**                 | **Accuracy**                        | **Last cal.** | **Cal. due** | **Used for**                             |
|--------|---------------------------------|-------------------------------------|---------------|--------------|------------------------------------------|
| LC-07  | Load cell, S-type, 5,000 lbf    | ±0.1% of full scale                 | 03/04/25      | 03/03/26     | T1, T3, T4, T5, 02/03 to 03/02/26        |
| LC-09  | Load cell, S-type, 5,000 lbf    | ±0.1% of full scale                 | 11/12/25      | 11/11/26     | T7 and T1 after endurance, from 03/04/26 |
| CS-04  | Current shunt, 50 A / 50 mV     | ±0.25% of reading                   | 08/19/25      | 08/18/26     | T1, T3, T5, T7                           |
| DAQ-03 | Data logger, 16-channel, 100 Hz | ±0.05% of full scale, clock ±50 ppm | 08/19/25      | 08/18/26     | T1, T3, T5, T7                           |
| LS-02  | Linear scale, 36 in, 0.001 in   | ±0.002 in                           | 10/06/25      | 10/05/26     | T1, T2, T5                               |
| DMM-11 | Digital multimeter, 5½ digit    | ±0.02% of reading on 20 mA range    | 06/23/25      | 06/22/26     | T1, T2, T5, T6                           |
| DI-05  | Dial indicator, 0.0005 in       | ±0.0005 in                          | 09/15/25      | 09/14/26     | T4, T7                                   |
| TC-12  | Thermocouple reader, type T     | ±0.5 °C                             | 07/08/25      | 07/07/26     | T5, T7, lab temp                         |
| FM-02  | Flow meter, 2 to 40 L/min       | ±2% of reading                      | 12/01/25      | 11/30/26     | T6                                       |
| IR-01  | Insulation tester, 250/500 VDC  | ±5% of reading                      | 06/23/25      | 06/22/26     | T6                                       |
| TB-01  | Insulated temperature box       | n/a, air temp by TC-12              | n/a           | n/a          | T5                                       |
| PS-06  | DC supply, 0 to 30 V, 20 A      | n/a, set by DMM-11                  | n/a           | n/a          | All powered tests                        |

Table 10. T3 results, five trips each way

#### 5 Sequence and conditions

Table 7 gives the tests in the order they were run. Where a test appears as “Repeat”, the repeat is the result of record.

| **Dates (2026)** | **Test**        | **Units** | **40-1150 rev** | **Note**                                                            |
|------------------|-----------------|-----------|-----------------|---------------------------------------------------------------------|
| 02/03 to 02/04   | T1              | All       | C               | Initial                                                             |
| 02/05            | T2              | All       | C               | Result of record                                                    |
| 02/06            | T3, T4          | All       | C               | T3 initial; T4 result of record                                     |
| 02/09 to 02/11   | T5 hot, +60 °C  | All       | C               | Initial; passed                                                     |
| 02/12 to 02/16   | T5 cold, −10 °C | All       | C               | Initial; **failed** on TG-0102 and TG-0103. TDR-26-03 opened 02/16. |
| 02/17 to 02/18   | None            | All       | C to D          | Cause found, ECN-0412 released, all three gearboxes regreased       |
| 02/19 to 02/20   | T1, T3          | All       | D               | Repeat; passed                                                      |
| 02/23 to 02/25   | T5 hot, +60 °C  | All       | D               | Repeat; passed                                                      |
| 02/26 to 03/02   | T5 cold, −10 °C | All       | D               | Repeat; passed. TDR-26-03 closed 03/02.                             |
| 03/03            | T6              | TG-0102   | D               | Passed                                                              |
| 03/04 to 03/26   | T7              | TG-0103   | D               | Passed. Power failure 03/11, TDR-26-04.                             |
| 03/27            | Backlash check  | TG-0103   | D               | Final check, 5,000 cycles                                           |
| 03/30 to 03/31   | T1, T2          | TG-0103   | D               | After endurance; passed                                             |

Table 11. T4 results, 40-1150 Rev C (02/06/26)

**Conditions.** The plan calls for a lab temperature of 23 ±5 °C and a supply of 24.0 ±0.1 VDC. The lab was at 21.6 to 23.2 °C during T1 and 19.4 to 25.0 °C during T7. The supply was 23.92 to 24.08 V in every T1 run. Thrust was within tolerance in every valid run. Lab temperature was not written down for T2, T3 and T4, and individual supply readings were not written down for T2, T3 and T5.

**Departures from a straight run through the plan:**

- One T1 run on TG-0102 was void. At the 1,875 lbf setpoint, run 2 was made at 1,622 lbf because the load regulator was set low. It was rerun as 2A. The void reading is kept in Appendix A and is not used.

- T1, T3 and T5 were repeated after the grease change. T2 and T4 were not (Section 7.1).

- Endurance was interrupted once by a power failure (Section 7.2). It also stopped for the backlash checks at 1,000, 2,000, 3,000 and 4,000 cycles. The unit sat for 8 to 62 hours at those stops, the longest over a weekend.

- All T7 times are from the logger clock, which stayed on Central Standard Time. From March 8 it read one hour behind local time.

#### 6 Tests and results

Figure 1 shows the load frame used for T1, T3, T4, T5 and T7. The actuator pulls or pushes its stem against an air cylinder that holds a constant load, and a load cell in line with the stem measures the thrust.

(picture: Block diagram of the load frame: TG-2500, stem, load cell, air cylinder, supply, current shunt, logger and multimeter)

Figure 1. Load frame setup for T1, T3, T4, T5 and T7 (P. Rice, 02/02/26). The load cell was LC-07 through 03/02/26 and LC-09 after that.

##### 6.1 T1: Speed and current vs thrust (R1, R2)

**Method.** Each unit raised its stem 10.000 in on the load frame while the logger timed it and averaged the motor current. There were three runs at each of five thrusts. Speed is travel divided by time, times 60.

**Result.** Pass. Table 8 gives the results at rated thrust, and Figure 2 shows all five thrusts for Rev D. The slowest run was 4.42 in/min (TG-0102, run 2), or about 5.4 minutes for a full 24 in of travel. The highest current was 5.89 A (TG-0102, run 2). The new grease lowered the average current at rated thrust by 0.14 to 0.18 A.

| **Unit** | **40-1150 rev**      | **Mean speed (in/min)** | **Slowest run (in/min)** | **Mean current (A)** | **Highest run (A)** | **4.0 in/min min., 6.5 A max.** |
|----------|----------------------|-------------------------|--------------------------|----------------------|---------------------|---------------------------------|
| TG-0101  | Rev C, initial       | 4.53                    | 4.52                     | 5.84                 | 5.86                | Pass                            |
| TG-0102  | Rev C, initial       | 4.41                    | 4.39                     | 6.01                 | 6.03                | Pass                            |
| TG-0103  | Rev C, initial       | 4.47                    | 4.46                     | 5.96                 | 5.97                | Pass                            |
| TG-0101  | **Rev D, of record** | 4.56                    | 4.55                     | 5.70                 | 5.73                | Pass                            |
| TG-0102  | **Rev D, of record** | 4.43                    | 4.42                     | 5.87                 | 5.89                | Pass                            |
| TG-0103  | **Rev D, of record** | 4.50                    | 4.47                     | 5.78                 | 5.80                | Pass                            |

Table 12. T5 results at 2,500 lbf, run 1 / run 2

(picture)

Figure 2. Speed and average motor current vs thrust, 40-1150 Rev D, mean of three runs (02/19 to 02/20/26)

##### 6.2 T2: Position output (R3, R4)

**Method.** On a horizontal bench with only stem drag as load, each unit stopped at 2, 7, 12, 17 and 22 in going up and at the same points coming down, for three round trips. At each stop we read the true position on a linear scale and the output in mA. Indicated position is (mA − 4) ÷ 16 × 24. Error is indicated position minus the scale reading. Hysteresis is the difference between the mean error arriving from below and the mean error arriving from above, so it shows how much the reading depends on the direction of approach.

**Result.** Pass (Table 9). The largest error was −0.071 in, on TG-0102 at the 2 in stop while lowering. The largest hysteresis was 0.014 in, on TG-0102 at 17 in. These results are from before the grease change and stand for Rev D (Section 7.1). TG-0103 was measured again as Rev D after endurance and also passed (Section 6.7).

| **Unit** | **Most negative error (in)** | **Most positive error (in)** | **Largest hysteresis (in)** | **At stop** | **Within ±0.120 in, 0.060 in max.** |
|----------|------------------------------|------------------------------|-----------------------------|-------------|-------------------------------------|
| TG-0101  | −0.014                       | +0.037                       | 0.012                       | 2 in        | Pass                                |
| TG-0102  | −0.071                       | +0.015                       | 0.014                       | 17 in       | Pass                                |
| TG-0103  | −0.021                       | +0.034                       | 0.012                       | 17 in       | Pass                                |

Table 13. T6 results, TG-0102 Rev D (03/03/26)

##### 6.3 T3: Overload trip (R5, R6)

**Method.** Each unit drove its stem into a fixed stop, five times in each direction, with thrust and current logged 100 times a second. This is the jammed-gate case. Trip time runs from the first sample at or above 7.0 A to motor shutoff.

**Result.** Pass (Table 10). Across 30 trips on Rev D, peak thrust was 3,280 to 3,425 lbf and the longest trip time was 0.31 s. The fault latched every time. Figure 3 shows one trip. Current passed 7.0 A at 6.18 s, the motor shut off at 6.44 s, and thrust peaked at 3,385 lbf as the motor coasted to a stop.

Peak thrust averaged 92 lbf more on Rev D than on Rev C. This was expected. The trip acts on motor current, and with less of that current spent stirring grease, more of it reaches the stem. It moves the trip closer to the 3,500 lbf maximum, which is why T3 was repeated.

| **Unit** | **40-1150 rev**      | **Peak thrust, raise (lbf)** | **Peak thrust, lower (lbf)** | **Longest trip time (s)** | **Fault latched** | **2,750 to 3,500 lbf, 0.50 s max.** |
|----------|----------------------|------------------------------|------------------------------|---------------------------|-------------------|-------------------------------------|
| TG-0101  | Rev C, initial       | 3,291 to 3,331               | 3,261 to 3,291               | 0.30                      | 10 of 10          | Pass                                |
| TG-0102  | Rev C, initial       | 3,203 to 3,248               | 3,179 to 3,212               | 0.30                      | 10 of 10          | Pass                                |
| TG-0103  | Rev C, initial       | 3,262 to 3,295               | 3,196 to 3,265               | 0.30                      | 10 of 10          | Pass                                |
| TG-0101  | **Rev D, of record** | 3,368 to 3,425               | 3,332 to 3,395               | 0.30                      | 10 of 10          | Pass                                |
| TG-0102  | **Rev D, of record** | 3,314 to 3,343               | 3,280 to 3,304               | 0.30                      | 10 of 10          | Pass                                |
| TG-0103  | **Rev D, of record** | 3,351 to 3,413               | 3,288 to 3,348               | 0.31                      | 10 of 10          | Pass                                |

Table 14. T7 endurance results, TG-0103 Rev D (03/04 to 03/26/26)

(picture)

Figure 3. Overload trip, TG-0103 Rev D, raise, trip 3 (02/20/26). The shaded band is the time over the trip setting.

##### 6.4 T4: Static hold (R7)

**Method.** With the power off, the load frame applied 125% of rated thrust in the direction that lowers the gate, for at least 60 minutes. A dial indicator on the stem, with 0.0005 in graduations, showed any movement.

**Result.** Pass (Table 11). The largest drift was 0.0025 in. The stem holds its position with the power off. These results are from Rev C units and stand for Rev D (Section 7.1).

| **Unit** | **Thrust (lbf)** | **Time held (min)** | **Indicator start (in)** | **Indicator end (in)** | **Drift (in)** | **0.010 in max.** |
|----------|------------------|---------------------|--------------------------|------------------------|----------------|-------------------|
| TG-0101  | 3,128            | 60                  | 0.0000                   | 0.0010                 | 0.0010         | Pass              |
| TG-0102  | 3,131            | 64                  | 0.0000                   | 0.0025                 | 0.0025         | Pass              |
| TG-0103  | 3,126            | 60                  | 0.0005                   | 0.0020                 | 0.0015         | Pass              |

Table 15. Stem nut backlash, TG-0103

##### 6.5 T5: Temperature extremes (R8)

**Method.** Each unit sat in an insulated box on the load frame for 4 hours at +60 °C, then raised its stem 10.000 in twice at rated thrust. The test was repeated at −10 °C. At the start of every run the gearbox housing was within the 2.5 °C the plan allows.

**Result.** Rev C failed at −10 °C. Rev D passed at both temperatures (Table 12). On Rev D the slowest run was 4.19 in/min (TG-0102, hot) and the highest current was 6.19 A (TG-0102, cold). Every run completed its travel with no trip. No grease was found at the seals or vent after the hot repeat. Section 7.1 covers the failure and the fix.

| **Unit** | **40-1150 rev**      | **+60 °C speed (in/min)** | **+60 °C current (A)** | **−10 °C speed (in/min)** | **−10 °C current (A)** | **No trip, 4.0 in/min min., 6.7 A max.** |
|----------|----------------------|---------------------------|------------------------|---------------------------|------------------------|------------------------------------------|
| TG-0101  | Rev C, initial       | 4.29 / 4.29               | 6.04 / 6.07            | 4.24 / 4.25               | 6.58 / 6.55            | Pass                                     |
| TG-0102  | Rev C, initial       | 4.17 / 4.17               | 6.17 / 6.21            | 4.10 / 4.10               | 6.88 / 6.84            | **Fail**                                 |
| TG-0103  | Rev C, initial       | 4.25 / 4.22               | 6.11 / 6.13            | 4.13 / trip               | 6.93 / trip            | **Fail**                                 |
| TG-0101  | **Rev D, of record** | 4.30 / 4.30               | 5.93 / 5.95            | 4.34 / 4.33               | 6.03 / 6.01            | Pass                                     |
| TG-0102  | **Rev D, of record** | 4.19 / 4.19               | 6.08 / 6.05            | 4.21 / 4.23               | 6.19 / 6.16            | Pass                                     |
| TG-0103  | **Rev D, of record** | 4.28 / 4.26               | 5.99 / 6.02            | 4.30 / 4.29               | 6.12 / 6.07            | Pass                                     |

Table 16. TG-0103 before and after endurance

##### 6.6 T6: Water jet (R9)

**Method.** TG-0102 was sprayed from all sides and the top to IEC 60529 IPX5, with the cover torqued per drawing and the cord grips plugged. The covers were then opened for inspection.

**Result.** Pass (Table 13). No water got past the gasket. After the test the unit ran full travel both ways with no fault.

| **Item**                         | **Plan or limit** | **Recorded**                                                     |
|----------------------------------|-------------------|------------------------------------------------------------------|
| Nozzle                           | 6.3 mm            | 6.3 mm                                                           |
| Flow rate                        | 12.5 L/min ±5%    | 12.6 L/min                                                       |
| Distance                         | 2.5 to 3 m        | 2.8 m                                                            |
| Duration                         | At least 3 min    | 4 min                                                            |
| Water / air temperature          | Not specified     | 19 °C / 22 °C                                                    |
| Electronics compartment          | No water          | Dry; indicator paper unchanged                                   |
| Gearbox, vent side               | No water          | Dry                                                              |
| Cover gasket                     | Not specified     | Two drops on the outer lip, outside the gasket; none inside      |
| Insulation resistance at 250 VDC | 5 Mohm or more    | 85 Mohm before, 68 Mohm after                                    |
| Function check                   | Works after test  | Full travel up and down, no fault; 4.00 mA closed, 20.01 mA open |

Table 17. Average motor current at −10 °C and 2,500 lbf, before and after the grease change

##### 6.7 T7: Endurance (R10, R11, R12)

**Method.** TG-0103 ran 5,000 cycles, each 6 in up and 6 in down against 1,500 lbf, with a 75 s rest at each end. The plan takes this as ten irrigation seasons at 500 gate moves a season. We measured backlash, the free play between stem and nut, at the start and every 1,000 cycles. T1 and T2 were then repeated.

**Endurance, R10.** Pass (Table 14, Figure 4). There was no failure, fault code, adjustment or part replacement. Peak running current fell over the first several hundred cycles as the unit ran in, then rose slowly, by about 0.14 A from its lowest level to the end. It never came near the 7.0 A trip setting. Motor case temperature leveled off about 33 °C above the lab air and returned to the same level after each stop.

| **Item**                                | **Result**                            | **Limit**                |
|-----------------------------------------|---------------------------------------|--------------------------|
| Cycles completed                        | 5,000                                 | 5,000                    |
| Fault codes                             | None in 5,000 cycles                  | None                     |
| Highest motor case temperature          | 58.1 °C, cycle 3,376 (lab at 25.0 °C) | 90 °C                    |
| Largest rise of motor case over lab air | 34.5 °C                               | None set                 |
| Highest peak running current            | 4.20 A raise, 4.16 A lower            | None set (trip at 7.0 A) |
| Mean thrust per cycle                   | 1,481 to 1,525 lbf                    | 1,500 ±50 lbf            |

Table 18. T1 readings, runs 1 / 2 / 3, raise, 10.000 in of travel

(picture: Peak running motor current and motor case temperature over the endurance run, TG-0103 Rev D. Each dot is the peak of one stroke; the first 0.5 s after start is not counted. The case cooled at each stop.)

Figure 4. Peak running motor current and motor case temperature over the endurance run, TG-0103 Rev D. Each dot is the peak of one stroke; the first 0.5 s after start is not counted. The case cooled at each stop.

**Backlash, R11.** Pass (Table 15, Figure 5). Backlash grew from 0.0060 to 0.0130 in, against a limit of 0.020 in. Growth was close to even, about 0.0014 in per 1,000 cycles. Bronze fines from the nut appeared in the stem grease from 2,000 cycles on. The stem was not scored and the gearbox did not leak.

| **Cycles completed** | **Date** | **Backlash (in)** | **Visual, as logged**                                                    |
|----------------------|----------|-------------------|--------------------------------------------------------------------------|
| 0                    | 03/04/26 | 0.0060            | New stem nut, stem greased                                               |
| 1,000                | 03/09/26 | 0.0075            | OK                                                                       |
| 2,000                | 03/13/26 | 0.0090            | OK, some bronze color in stem grease                                     |
| 3,000                | 03/17/26 | 0.0105            | OK                                                                       |
| 4,000                | 03/23/26 | 0.0115            | OK                                                                       |
| 5,000                | 03/27/26 | 0.0130            | OK, bronze fines in stem grease, no scoring on stem, no leaks at gearbox |

Table 19. T2 readings, round trips 1 / 2 / 3. Hysteresis for each stop is on its raise row.

(picture: Stem nut backlash vs cycles, TG-0103 Rev D)

Figure 5. Stem nut backlash vs cycles, TG-0103 Rev D

**Performance after endurance, R12.** Pass (Table 16). R1 to R4 are still met. Mean current at rated thrust rose 4.8% over the last measurement before endurance, which was made on 02/20/26 after the grease change. Hysteresis grew by 0.008 in, close to the 0.007 in growth in backlash, as you would expect from a worn nut.

| **Measure**                          | **Before** | **After** | **Limit**     | **Result**  |
|--------------------------------------|------------|-----------|---------------|-------------|
| Slowest run at 2,500 lbf (in/min)    | 4.47       | 4.44      | 4.0 min.      | Pass        |
| Highest run current at 2,500 lbf (A) | 5.80       | 6.08      | 6.5 max.      | Pass        |
| Largest position error (in)          | +0.034     | +0.037    | ±0.120        | Pass        |
| Largest hysteresis (in)              | 0.012      | 0.019     | 0.060 max.    | Pass        |
| Mean current at 2,500 lbf (A)        | 5.78       | 6.06      | 15% rise max. | Pass, +4.8% |

Table 20. T3 readings, trips 1 to 5. The fault latched on all 60 trips.

Before: speed and current 02/20/26 (Rev D), position 02/05/26 (Rev C). After: 03/30 and 03/31/26 (Rev D).

#### 7 Discrepancies and corrective action

Two test discrepancy reports (TDRs) were opened. Both are closed. The first led to the design change. The second was a power failure and did not involve the unit.

##### 7.1 TDR-26-03: High current and overload trip at −10 °C

**What happened.** The hot tests on February 9 to 11 gave no trouble. The cold tests at −10 °C and 2,500 lbf, on units as first built (Rev C), did.

- February 12: TG-0101 passed, but at 6.58 and 6.55 A against a limit of 6.7 A.

- February 13: TG-0102 completed both runs but was over the limit, at 6.88 and 6.84 A.

- February 16: TG-0103 was run unchanged, so that all three units were seen cold before anything was altered. It drew 6.93 A on run 1. On run 2 it tripped on overload after 3.1 in of travel. We stopped the test and opened the TDR.

Speed stayed above 4.0 in/min on every completed run, and nothing was damaged. A trip like this in service would leave a gate stopped partway on a cold morning with no jam present.

**Cause.** On February 17 we opened the gearbox of TG-0103 while it was still cold. The grease was stiff and the input shaft was noticeably heavier to turn by hand than at room temperature. The motor, run by itself at −10 °C, drew normal current, and the stem and nut were normal. That left the gearbox grease: an NLGI 2 lithium complex with a mineral oil base. Stirring it took 0.5 to 0.8 A more at −10 °C than at +60 °C on the same units. The trip itself worked as designed. Running current was so close to 7.0 A that normal ripple held it over the setting for the 0.25 s delay.

**What we changed.** ECN-0412, released February 17, changed the gearbox grease to an NLGI 1 synthetic (PAO base) rated to −40 °C. It is a softer grade, and its oil stays thinner in the cold. Nothing else changed: same parts, fill quantity, trip setting and firmware. The gearbox went from Rev B to Rev C and the top assembly from Rev C to Rev D. All three gearboxes were cleaned out and regreased on February 18. The same gears, bearings and seals went back in.

**What we repeated.** T1, T3 and T5, hot and cold, on all three units. Speed and current depend directly on gearbox drag. So does trip thrust, because the trip acts on motor current. T6 and T7 had not started and were run on Rev D only.

**What we did not repeat.** T2 and T4. The position encoder sits on the nut sleeve, after the gearbox, so grease drag does not affect its reading. The single-start Acme stem holds the load by itself and does not need the gearbox to do it. The February 5 and 6 results therefore stand for Rev D. For T2 there is also direct evidence: TG-0103 passed it as Rev D after endurance. T4 has no Rev D measurement.

**Retest.** Every repeat passed. Table 17 and Figure 6 compare the cold runs before and after. The best check on the cause is the gap between cold and hot current on the same unit. It fell from 0.51 to 0.81 A with the old grease to 0.08 to 0.11 A with the new one. The highest cold current, 6.19 A, is 0.51 A under the limit and 0.81 A under the trip setting. The price of the change is a higher trip thrust, which is still within limits (Section 6.3).

| **Unit** | **Rev C run 1 (A)** | **Rev C run 2 (A)** | **Rev C cold minus hot (A)** | **Rev D run 1 (A)** | **Rev D run 2 (A)** | **Rev D cold minus hot (A)** |
|----------|---------------------|---------------------|------------------------------|---------------------|---------------------|------------------------------|
| TG-0101  | 6.58                | 6.55                | 0.51                         | 6.03                | 6.01                | 0.08                         |
| TG-0102  | 6.88                | 6.84                | 0.67                         | 6.19                | 6.16                | 0.11                         |
| TG-0103  | 6.93                | Trip at 3.1 in      | 0.81                         | 6.12                | 6.07                | 0.09                         |

Table 21. T5 readings, 4 h soak, raise, 10.000 in of travel

Shaded cells are over the 6.7 A limit or ended in a trip. “Cold minus hot” compares the averages of the completed runs at −10 °C and +60 °C.

(picture: Average motor current at −10 °C and 2,500 lbf, before and after the grease change)

Figure 6. Average motor current at −10 °C and 2,500 lbf, before and after the grease change

**Status.** Closed March 2, 2026.

##### 7.2 TDR-26-04: Power failure during endurance

**What happened.** A thunderstorm cut building power at 02:14 (logger clock) on March 11. The bench supply, air compressor and logger went down. TG-0103 had completed 1,501 cycles.

**Cause.** A utility outage, not related to the unit.

**Action.** The run restarted at 08:05 the same morning and the count continued from 1,501. The cycle in progress was not counted. The plan allows interruptions if the unit is not adjusted. TG-0103 was not opened, adjusted or moved by hand, and its position output read the same before and after, with no re-homing.

**Result.** The run reached 5,000 cycles on March 26 with no fault codes, and the repeats of T1 and T2 passed. No requirement was missed.

**Status.** Closed March 31, 2026.

#### 8 Discussion and conclusion

**The TG-2500 is qualified to QTP-26-02 Rev B as top assembly 40-1150 Rev D.** All twelve requirements are met by the results of record, and both TDRs are closed. Top assembly 40-1150 Rev C failed requirement R8 at −10 °C and is not qualified.

**Margins.** The tightest are:

- Overload trip thrust: 3,425 lbf against a maximum of 3,500 lbf, a margin of 75 lbf or 2%.

- Speed at +60 °C: 4.19 in/min against a minimum of 4.0, a margin of 5%.

- Current at −10 °C: 6.19 A against a maximum of 6.7 A, a margin of 8%.

**Trends.** Over 5,000 cycles, current at rated thrust rose 4.8% and backlash used 65% of its limit. If backlash kept growing at the same rate, it would reach 0.020 in at about 10,000 cycles. That is a projection from one unit, not a test result.

**Limits of the evidence.** The qualification covers the conditions tested. The points below were outside the plan or rest on limited data:

- **Revision and grease.** The result applies to the Rev D gearbox grease only. The original grease failed, so the gearbox should not be refilled with any other grease.

- **Static hold.** Tested on Rev C and carried over by engineering reasoning, not repeated on Rev D or after endurance.

- **Sample size.** Three units for T1 to T5, one for water jet, one for endurance.

- **Endurance load.** Run at 1,500 lbf, which the plan sets from a field survey of gate loads, and over a 6 in stroke. It does not show life at the full 2,500 lbf.

- **Repeated cycling in heat.** Endurance was run in the lab, at no more than 25 °C. At +60 °C we ran two raises per unit. The 34.5 °C motor case rise seen in the lab, added to +60 °C, would give about 95 °C, above the 90 °C limit used in T7. Back-to-back cycling for hours in extreme heat has not been tested.

- **Temperature.** Nothing was tested below −10 °C or above +60 °C. The grease is rated to −40 °C, but the actuator is not qualified below −10 °C. The overload trip was tested at lab temperature only.

- **Supply voltage.** All tests used a 24.0 V supply. Speed and current at a low or high battery voltage were not measured.

- **Water.** IPX5 covers water jets. It does not cover submersion or dust. The cord grips were plugged, so the seal around field wiring depends on the installation.

- **Direction.** The plan calls for speed and current at rated thrust in the raise direction only. In endurance, at 1,500 lbf, lowering was slightly faster than raising and drew slightly less current.

- **Position output.** Accuracy was measured with stem drag only, not under gate load.

#### Appendix A Data


… (the rest is in the original file)

## QTR-26-02\_RevA\_TG-2500\_Qualification\_Report.pdf

[Open the file](output/QTR-26-02_RevA_TG-2500_Qualification_Report.pdf) · PDF, 1.5 MB

```
--- page 1 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Engineering Report
Qualification Test Report: TG-2500 Electric Slide Gate Actuator, 24 VDC
Report no.
QTR-26-02
Revision and date
Rev A, April 9, 2026
Product and part no.
TG-2500, top assembly 40-1150 Rev D
Test plan or spec
Test plan QTP-26-02 Rev B. Product specification 30-0088 Rev A.
Customer and PO
Frio Bend Water Control and Improvement District No. 3, PO FB-2291 (14 units)
Test dates
February 3 to March 31, 2026
Result
Qualified: top assembly 40-1150 Rev D (with gearbox 40-1187 Rev C). Top 
assembly 40-1150 Rev C did not pass and is not qualified.
Signatures
Name and title
Signature
Date
Prepared by
Ethan Tran
Reviewed by (Quality)
Roy Mendez, Quality
Approved by 
(Engineering)
Alice Ford, Engineering Manager
Revision history
Rev
Date
Change
A
04/09/26
First release
Form ENG-F-12 Rev D
Page 1 of 17

--- page 2 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
1  Summary
We tested three TG-2500 actuators, serial numbers TG-0101, TG-0102 and TG-0103, against the twelve 
requirements of test plan QTP-26-02 Rev B. The design meets all twelve and is qualified, in one 
configuration only.
Revision for PO FB-2291: top assembly 40-1150 Rev D, with gearbox 40-1187 Rev C, controller 
board 50-0231 Rev E, firmware 3.2.1 and the overload trip set at 7.0 A.
Watch the letters: Rev C is the current gearbox, but it is also the old top assembly. A top assembly at 
Rev C has the original gearbox grease and is not qualified.
The design did not pass the first time. In February, at −10 °C and rated thrust, two of the three units 
drew more motor current than the limit allows, and one of them shut itself off on overload 3.1 in into its 
second run. The gearbox grease was too stiff in the cold. We changed the grease, regreased all three 
units, and repeated the tests that the grease could affect. Every repeat passed. The highest cold current 
is now 6.19 A against a limit of 6.7 A. Section 7.1 gives the full account.
Three points to know before relying on this result:

The static hold test (R7) was run before the grease change and was not repeated. Section 7.1 gives 
the reason.

Water jet and endurance were each run on one unit, as the plan calls for.

The smallest margin is at the overload trip: the highest peak was 3,425 lbf against a maximum of 
3,500 lbf.
Table 1 compares each requirement with the worst result found on any unit in any valid run. Section 8 
lists the limits of the evidence.
Table 1. Requirements and worst-case results of record
No.
Requirement
Limit
Worst result of record
Top 
assy
Section
Result
R1
Speed at 2,500 lbf, lab 
temperature
4.0 in/min or faster
4.42 in/min (TG-0102)
Rev D
6.1
Pass
R2
Average current at 2,500 
lbf, lab temperature
6.5 A or less
5.89 A (TG-0102)
Rev D
6.1
Pass
R3
Position output error
Within ±0.120 in
−0.071 in (TG-0102)
Rev C*
6.2
Pass
R4
Position output hysteresis
0.060 in or less
0.014 in (TG-0102)
Rev C*
6.2
Pass
R5
Peak thrust at overload 
trip, both directions
2,750 to 3,500 lbf
Lowest 3,280 lbf (TG-0102), 
highest 3,425 lbf (TG-0101)
Rev D
6.3
Pass
R6
Time from trip setting to 
motor shutoff
0.50 s or less
0.31 s (TG-0103)
Rev D
6.3
Pass
R7
Stem drift, power off, 
3,125 lbf for 60 min
0.010 in or less
0.0025 in (TG-0102)
Rev C*
6.4
Pass
R8
Rated thrust at −10 °C 
and +60 °C
(a) No overload trip
(b) 4.0 in/min or faster
(c) 6.7 A or less
(a) No trips
(b) 4.19 in/min (TG-0102, hot)
(c) 6.19 A (TG-0102, cold)
Rev D
6.5
Pass
R9
Water jet, IPX5
No water inside; 5 Mohm 
or more; works after
No water inside; 68 Mohm after; 
full travel, no fault (TG-0102)
Rev D
6.6
Pass
R10
Endurance, 5,000 cycles 
at 1,500 lbf
No failure, trip, adjustment 
or part replacement; motor 
case 90 °C or less
5,000 cycles, none of these; motor 
case 58.1 °C (TG-0103)
Rev D
6.7
Pass
R11
Stem nut backlash after 
5,000 cycles
0.020 in or less
0.0130 in (TG-0103)
Rev D
6.7
Pass
R12
Performance after 
endurance
R1 to R4 still met; current 
rise 15% or less
4.44 in/min; 6.08 A; error +0.037 
in; hysteresis 0.019 in; current rise 
4.8% (TG-0103)
Rev D
6.7
Pass
* Run before the grease change and carried over to Rev D (Section 7.1). Top assembly Rev C failed R8: cold current 
reached 6.93 A, and one run tripped.
Form ENG-F-12 Rev D
Page 2 of 17

--- page 3 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
2  Scope and references
This report gives the results of the qualification tests that QTP-26-02 requires before the TG-2500 is 
released for production. It is also the submittal that Frio Bend Water Control and Improvement District No. 
3 asked for before shipment of the 14 units on PO FB-2291. Table 2 lists the documents that apply.
Table 2. Reference documents
Document
Title or content
QTP-26-02 Rev B, 01/23/26
Qualification test plan. Source of requirements R1 to R12 and tests T1 
to T7.
30-0088 Rev A
TG-2500 product specification
40-1150 Rev C and Rev D
Top assembly, TG-2500
40-1187 Rev B and Rev C
Gearbox assembly, 60:1 worm
50-0231 Rev E
Controller board, firmware 3.2.1
ECN-0412, released 02/17/26
Engineering change notice for the gearbox grease
TDR-26-03, closed 03/02/26
Test discrepancy report: high current and overload trip at −10 °C
TDR-26-04, closed 03/31/26
Test discrepancy report: power failure during endurance
IEC 60529
Degrees of protection provided by enclosures (IP Code)
3  Item tested
The TG-2500 raises and lowers a flat slide gate on a canal turnout, over as much as 24 in of travel, from 
a solar-charged 24 V battery. A motor drives a worm gearbox. The worm wheel turns a bronze nut, and 
the nut moves a threaded stem that is fixed to the gate and cannot rotate. One turn of the nut moves the 
gate 0.200 in.
The gearbox is filled with grease, so the motor has to push the gears through the grease as well as move 
the gate. That matters in Section 7.1. The controller measures motor current. If the current stays above 
7.0 A for 0.25 s, the controller shuts the motor off and holds a fault until it is reset. This is the overload 
trip, and it protects the stem and gate if something jams.
An encoder on the nut sleeve reports stem position as a 4 to 20 mA signal. Table 3 gives the main data. 
Table 4 gives the revision of each unit as received and as retested. All three came from the January pilot 
lot (traveler 26-0117).
Table 3. TG-2500 main data
Item
Value
Rated thrust
2,500 lbf, raise and lower
Travel
0 to 24 in (0 = gate closed)
Stem and nut
1-1/4-5 Acme, single start, 0.200 in lead; 304 stainless stem, bronze nut
Gearbox
60:1 worm, grease filled
Motor
24 VDC brushed permanent magnet, 1/6 hp, 50% duty
Controller
50-0231, overload trip at 7.0 A with 0.25 s delay, latched fault
Position output
4 to 20 mA; 4 mA = 0 in, 20 mA = 24 in
Enclosure
Cast aluminum, gasketed cover, IPX5
Service temperature
−10 to +60 °C
Table 4. Configuration of the units tested
Serial no.
As received 02/02/26
Top assembly / gearbox
After regreasing 02/18/26
Top assembly / gearbox
Controller 
board
Firmware
TG-0101
40-1150 Rev C / 40-1187 Rev B
40-1150 Rev D / 40-1187 Rev C
50-0231 Rev E
3.2.1
TG-0102
40-1150 Rev C / 40-1187 Rev B
40-1150 Rev D / 40-1187 Rev C
50-0231 Rev E
3.2.1
TG-0103
40-1150 Rev C / 40-1187 Rev B
40-1150 Rev D / 40-1187 Rev C
50-0231 Rev E
3.2.1
Form ENG-F-12 Rev D
Page 3 of 17

--- page 4 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
The only difference between Rev C and Rev D is the gearbox grease (ECN-0412). Gears, bearings, 
seals, fill quantity, trip setting and firmware are the same.
Configuration qualified: top assembly 40-1150 Rev D, with gearbox 40-1187 Rev C, controller board 
50-0231 Rev E, firmware 3.2.1 and trip setting 7.0 A. Table 5 shows which revision each test was run on, 
and which result is the result of record.
Table 5. Tests by top assembly revision
Test
40-1150 Rev C
40-1150 Rev D
Result of record
T1 Speed and current
All three units
All three units, and TG-0103 
again after endurance
Rev D
T2 Position output
All three units
TG-0103 after endurance
Rev C, carried over
T3 Overload trip
All three units
All three units
Rev D
T4 Static hold
All three units
Not run
Rev C, carried over
T5 Temperature extremes
All three units; failed at −10 °C
All three units
Rev D
T6 Water jet
Not run
TG-0102
Rev D
T7 Endurance
Not run
TG-0103
Rev D
4  Test equipment
Table 6 lists the equipment. Every instrument was in calibration on each day it was used. Load cell LC-07 
was last used on 03/02/26 and its calibration was due on 03/03/26, so LC-09 replaced it before 
endurance began.
Table 6. Test equipment
ID
Description
Accuracy
Last cal.
Cal. due
Used for
LC-07
Load cell, S-type, 5,000 lbf
±0.1% of full scale
03/04/25
03/03/26
T1, T3, T4, T5, 02/03 to 
03/02/26
LC-09
Load cell, S-type, 5,000 lbf
±0.1% of full scale
11/12/25
11/11/26
T7 and T1 after 
endurance, from 03/04/26
CS-04
Current shunt, 50 A / 50 mV
±0.25% of reading
08/19/25
08/18/26
T1, T3, T5, T7
DAQ-03
Data logger, 16-channel, 
100 Hz
±0.05% of full scale, clock 
±50 ppm
08/19/25
08/18/26
T1, T3, T5, T7
LS-02
Linear scale, 36 in, 0.001 in
±0.002 in
10/06/25
10/05/26
T1, T2, T5
DMM-11
Digital multimeter, 5½ digit
±0.02% of reading on 20 
mA range
06/23/25
06/22/26
T1, T2, T5, T6
DI-05
Dial indicator, 0.0005 in
±0.0005 in
09/15/25
09/14/26
T4, T7
TC-12
Thermocouple reader, type 
T
±0.5 °C
07/08/25
07/07/26
T5, T7, lab temp
FM-02
Flow meter, 2 to 40 L/min
±2% of reading
12/01/25
11/30/26
T6
IR-01
Insulation tester, 250/500 
VDC
±5% of reading
06/23/25
06/22/26
T6
TB-01
Insulated temperature box
n/a, air temp by TC-12
n/a
n/a
T5
PS-06
DC supply, 0 to 30 V, 20 A
n/a, set by DMM-11
n/a
n/a
All powered tests
5  Sequence and conditions
Table 7 gives the tests in the order they were run. Where a test appears as “Repeat”, the repeat is the 
result of record.
Form ENG-F-12 Rev D
Page 4 of 17

--- page 5 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Table 7. Test sequence
Dates (2026)
Test
Units
40-1150 
rev
Note
02/03 to 02/04
T1
All
C
Initial
02/05
T2
All
C
Result of record
02/06
T3, T4
All
C
T3 initial; T4 result of record
02/09 to 02/11
T5 hot, +60 °C
All
C
Initial; passed
02/12 to 02/16
T5 cold, −10 °C
All
C
Initial; failed on TG-0102 and TG-0103. TDR-
26-03 opened 02/16.
02/17 to 02/18
None
All
C to D
Cause found, ECN-0412 released, all three 
gearboxes regreased
02/19 to 02/20
T1, T3
All
D
Repeat; passed
02/23 to 02/25
T5 hot, +60 °C
All
D
Repeat; passed
02/26 to 03/02
T5 cold, −10 °C
All
D
Repeat; passed. TDR-26-03 closed 03/02.
03/03
T6
TG-0102
D
Passed
03/04 to 03/26
T7
TG-0103
D
Passed. Power failure 03/11, TDR-26-04.
03/27
Backlash check
TG-0103
D
Final check, 5,000 cycles
03/30 to 03/31
T1, T2
TG-0103
D
After endurance; passed
Conditions. The plan calls for a lab temperature of 23 ±5 °C and a supply of 24.0 ±0.1 VDC. The lab was 
at 21.6 to 23.2 °C during T1 and 19.4 to 25.0 °C during T7. The supply was 23.92 to 24.08 V in every T1 
run. Thrust was within tolerance in every valid run. Lab temperature was not written down for T2, T3 and 
T4, and individual supply readings were not written down for T2, T3 and T5.
Departures from a straight run through the plan:

One T1 run on TG-0102 was void. At the 1,875 lbf setpoint, run 2 was made at 1,622 lbf because the 
load regulator was set low. It was rerun as 2A. The void reading is kept in Appendix A and is not 
used.

T1, T3 and T5 were repeated after the grease change. T2 and T4 were not (Section 7.1).

Endurance was interrupted once by a power failure (Section 7.2). It also stopped for the backlash 
checks at 1,000, 2,000, 3,000 and 4,000 cycles. The unit sat for 8 to 62 hours at those stops, the 
longest over a weekend.

All T7 times are from the logger clock, which stayed on Central Standard Time. From March 8 it read 
one hour behind local time.
6  Tests and results
Figure 1 shows the load frame used for T1, T3, T4, T5 and T7. The actuator pulls or pushes its stem 
against an air cylinder that holds a constant load, and a load cell in line with the stem measures the 
thrust.
Form ENG-F-12 Rev D
Page 5 of 17

--- page 6 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Figure 1. Load frame setup for T1, T3, T4, T5 and T7 (P. Rice, 02/02/26). The load cell was LC-07 through 
03/02/26 and LC-09 after that.
6.1  T1: Speed and current vs thrust (R1, R2)
Method. Each unit raised its stem 10.000 in on the load frame while the logger timed it and averaged the 
motor current. There were three runs at each of five thrusts. Speed is travel divided by time, times 60.
Result. Pass. Table 8 gives the results at rated thrust, and Figure 2 shows all five thrusts for Rev D. The 
slowest run was 4.42 in/min (TG-0102, run 2), or about 5.4 minutes for a full 24 in of travel. The highest 
current was 5.89 A (TG-0102, run 2). The new grease lowered the average current at rated thrust by 0.14 
to 0.18 A.
Table 8. T1 results at 2,500 lbf, three runs each
Unit
40-1150 rev
Mean speed 
(in/min)
Slowest run 
(in/min)
Mean 
current (A)
Highest 
run (A)
4.0 in/min 
min., 6.5 A 
max.
TG-0101
Rev C, initial
4.53
4.52
5.84
5.86
Pass
TG-0102
Rev C, initial
4.41
4.39
6.01
6.03
Pass
TG-0103
Rev C, initial
4.47
4.46
5.96
5.97
Pass
TG-0101
Rev D, of record
4.56
4.55
5.70
5.73
Pass
TG-0102
Rev D, of record
4.43
4.42
5.87
5.89
Pass
TG-0103
Rev D, of record
4.50
4.47
5.78
5.80
Pass
Form ENG-F-12 Rev D
Page 6 of 17

--- page 7 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Figure 2. Speed and average motor current vs thrust, 40-1150 Rev D, mean of three runs (02/19 to 02/20/26)
6.2  T2: Position output (R3, R4)
Method. On a horizontal bench with only stem drag as load, each unit stopped at 2, 7, 12, 17 and 22 in 
going up and at the same points coming down, for three round trips. At each stop we read the true 
position on a linear scale and the output in mA. Indicated position is (mA − 4) ÷ 16 × 24. Error is indicated 
position minus the scale reading. Hysteresis is the difference between the mean error arriving from below 
and the mean error arriving from above, so it shows how much the reading depends on the direction of 
approach.
Result. Pass (Table 9). The largest error was −0.071 in, on TG-0102 at the 2 in stop while lowering. The 
largest hysteresis was 0.014 in, on TG-0102 at 17 in. These results are from before the grease change 
and stand for Rev D (Section 7.1). TG-0103 was measured again as Rev D after endurance and also 
passed (Section 6.7).
Table 9. T2 results, 30 readings per unit (02/05/26)
Unit
Most negative 
error (in)
Most positive 
error (in)
Largest 
hysteresis (in)
At stop
Within ±0.120 in, 
0.060 in max.
TG-0101
−0.014
+0.037
0.012
2 in
Pass
TG-0102
−0.071
+0.015
0.014
17 in
Pass
TG-0103
−0.021
+0.034
0.012
17 in
Pass
6.3  T3: Overload trip (R5, R6)
Method. Each unit drove its stem into a fixed stop, five times in each direction, with thrust and current 
logged 100 times a second. This is the jammed-gate case. Trip time runs from the first sample at or 
above 7.0 A to motor shutoff.
Result. Pass (Table 10). Across 30 trips on Rev D, peak thrust was 3,280 to 3,425 lbf and the longest trip 
time was 0.31 s. The fault latched every time. Figure 3 shows one trip. Current passed 7.0 A at 6.18 s, 
the motor shut off at 6.44 s, and thrust peaked at 3,385 lbf as the motor coasted to a stop.
Peak thrust averaged 92 lbf more on Rev D than on Rev C. This was expected. The trip acts on motor 
current, and with less of that current spent stirring grease, more of it reaches the stem. It moves the trip 
closer to the 3,500 lbf maximum, which is why T3 was repeated.
Form ENG-F-12 Rev D
Page 7 of 17

--- page 8 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Table 10. T3 results, five trips each way
Unit
40-1150 rev
Peak thrust, 
raise (lbf)
Peak thrust, 
lower (lbf)
Longest 
trip time 
(s)
Fault 
latched
2,750 to 3,500 
lbf, 0.50 s 
max.
TG-0101
Rev C, initial
3,291 to 3,331
3,261 to 3,291
0.30
10 of 10
Pass
TG-0102
Rev C, initial
3,203 to 3,248
3,179 to 3,212
0.30
10 of 10
Pass
TG-0103
Rev C, initial
3,262 to 3,295
3,196 to 3,265
0.30
10 of 10
Pass
TG-0101
Rev D, of record
3,368 to 3,425
3,332 to 3,395
0.30
10 of 10
Pass
TG-0102
Rev D, of record
3,314 to 3,343
3,280 to 3,304
0.30
10 of 10
Pass
TG-0103
Rev D, of record
3,351 to 3,413
3,288 to 3,348
0.31
10 of 10
Pass
Figure 3. Overload trip, TG-0103 Rev D, raise, trip 3 (02/20/26). The shaded band is the time over the trip 
setting.
6.4  T4: Static hold (R7)
Method. With the power off, the load frame applied 125% of rated thrust in the direction that lowers the 
gate, for at least 60 minutes. A dial indicator on the stem, with 0.0005 in graduations, showed any 
movement.
Result. Pass (Table 11). The largest drift was 0.0025 in. The stem holds its position with the power off. 
These results are from Rev C units and stand for Rev D (Section 7.1).
Table 11. T4 results, 40-1150 Rev C (02/06/26)
Unit
Thrust (lbf)
Time held 
(min)
Indicator start 
(in)
Indicator end 
(in)
Drift (in)
0.010 in 
max.
TG-0101
3,128
60
0.0000
0.0010
0.0010
Pass
TG-0102
3,131
64
0.0000
0.0025
0.0025
Pass
TG-0103
3,126
60
0.0005
0.0020
0.0015
Pass
Form ENG-F-12 Rev D
Page 8 of 17

--- page 9 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
6.5  T5: Temperature extremes (R8)
Method. Each unit sat in an insulated box on the load frame for 4 hours at +60 °C, then raised its stem 
10.000 in twice at rated thrust. The test was repeated at −10 °C. At the start of every run the gearbox 
housing was within the 2.5 °C the plan allows.
Result. Rev C failed at −10 °C. Rev D passed at both temperatures (Table 12). On Rev D the slowest run 
was 4.19 in/min (TG-0102, hot) and the highest current was 6.19 A (TG-0102, cold). Every run completed 
its travel with no trip. No grease was found at the seals or vent after the hot repeat. Section 7.1 covers the 
failure and the fix.
Table 12. T5 results at 2,500 lbf, run 1 / run 2
Unit
40-1150 rev
+60 °C 
speed 
(in/min)
+60 °C 
current (A)
−10 °C 
speed 
(in/min)
−10 °C 
current (A)
No trip, 4.0 
in/min min., 
6.7 A max.
TG-0101
Rev C, initial
4.29 / 4.29
6.04 / 6.07
4.24 / 4.25
6.58 / 6.55
Pass
TG-0102
Rev C, initial
4.17 / 4.17
6.17 / 6.21
4.10 / 4.10
6.88 / 6.84
Fail
TG-0103
Rev C, initial
4.25 / 4.22
6.11 / 6.13
4.13 / trip
6.93 / trip
Fail
TG-0101
Rev D, of record
4.30 / 4.30
5.93 / 5.95
4.34 / 4.33
6.03 / 6.01
Pass
TG-0102
Rev D, of record
4.19 / 4.19
6.08 / 6.05
4.21 / 4.23
6.19 / 6.16
Pass
TG-0103
Rev D, of record
4.28 / 4.26
5.99 / 6.02
4.30 / 4.29
6.12 / 6.07
Pass
6.6  T6: Water jet (R9)
Method. TG-0102 was sprayed from all sides and the top to IEC 60529 IPX5, with the cover torqued per 
drawing and the cord grips plugged. The covers were then opened for inspection.
Result. Pass (Table 13). No water got past the gasket. After the test the unit ran full travel both ways with 
no fault.
Table 13. T6 results, TG-0102 Rev D (03/03/26)
Item
Plan or limit
Recorded
Nozzle
6.3 mm
6.3 mm
Flow rate
12.5 L/min ±5%
12.6 L/min
Distance
2.5 to 3 m
2.8 m
Duration
At least 3 min
4 min
Water / air temperature
Not specified
19 °C / 22 °C
Electronics compartment
No water
Dry; indicator paper unchanged
Gearbox, vent side
No water
Dry
Cover gasket
Not specified
Two drops on the outer lip, outside the gasket; none 
inside
Insulation resistance at 250 VDC
5 Mohm or more
85 Mohm before, 68 Mohm after
Function check
Works after test
Full travel up and down, no fault; 4.00 mA closed, 
20.01 mA open
6.7  T7: Endurance (R10, R11, R12)
Method. TG-0103 ran 5,000 cycles, each 6 in up and 6 in down against 1,500 lbf, with a 75 s rest at each 
end. The plan takes this as ten irrigation seasons at 500 gate moves a season. We measured backlash, 
the free play between stem and nut, at the start and every 1,000 cycles. T1 and T2 were then repeated.
Endurance, R10. Pass (Table 14, Figure 4). There was no failure, fault code, adjustment or part 
replacement. Peak running current fell over the first several hundred cycles as the unit ran in, then rose 
slowly, by about 0.14 A from its lowest level to the end. It never came near the 7.0 A trip setting. Motor 
Form ENG-F-12 Rev D
Page 9 of 17

--- page 10 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
case temperature leveled off about 33 °C above the lab air and returned to the same level after each 
stop.
Table 14. T7 endurance results, TG-0103 Rev D (03/04 to 03/26/26)
Item
Result
Limit
Cycles completed
5,000
5,000
Fault codes
None in 5,000 cycles
None
Highest motor case temperature
58.1 °C, cycle 3,376 (lab at 25.0 °C)
90 °C
Largest rise of motor case over lab air
34.5 °C
None set
Highest peak running current
4.20 A raise, 4.16 A lower
None set (trip at 7.0 A)
Mean thrust per cycle
1,481 to 1,525 lbf
1,500 ±50 lbf
Figure 4. Peak running motor current and motor case temperature over the endurance run, TG-0103 Rev D. 
Each dot is the peak of one stroke; the first 0.5 s after start is not counted. The case cooled at each stop.
Backlash, R11. Pass (Table 15, Figure 5). Backlash grew from 0.0060 to 0.0130 in, against a limit of 
0.020 in. Growth was close to even, about 0.0014 in per 1,000 cycles. Bronze fines from the nut 
appeared in the stem grease from 2,000 cycles on. The stem was not scored and the gearbox did not 
leak.
Form ENG-F-12 Rev D
Page 10 of 17

--- page 11 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Table 15. Stem nut backlash, TG-0103
Cycles completed
Date
Backlash (in)
Visual, as logged
0
03/04/26
0.0060
New stem nut, stem greased
1,000
03/09/26
0.0075
OK
2,000
03/13/26
0.0090
OK, some bronze color in stem grease
3,000
03/17/26
0.0105
OK
4,000
03/23/26
0.0115
OK
5,000
03/27/26
0.0130
OK, bronze fines in stem grease, no scoring on stem, no 
leaks at gearbox
Figure 5. Stem nut backlash vs cycles, TG-0103 Rev D
Performance after endurance, R12. Pass (Table 16). R1 to R4 are still met. Mean current at rated thrust 
rose 4.8% over the last measurement before endurance, which was made on 02/20/26 after the grease 
change. Hysteresis grew by 0.008 in, close to the 0.007 in growth in backlash, as you would expect from 
a worn nut.
Table 16. TG-0103 before and after endurance
Measure
Before
After
Limit
Result
Slowest run at 2,500 lbf (in/min)
4.47
4.44
4.0 min.
Pass
Highest run current at 2,500 lbf (A)
5.80
6.08
6.5 max.
Pass
Largest position error (in)
+0.034
+0.037
±0.120
Pass
Largest hysteresis (in)
0.012
0.019
0.060 max.
Pass
Mean current at 2,500 lbf (A)
5.78
6.06
15% rise max.
Pass, +4.8%
Before: speed and current 02/20/26 (Rev D), position 02/05/26 (Rev C). After: 03/30 and 03/31/26 (Rev D).
7  Discrepancies and corrective action
Two test discrepancy reports (TDRs) were opened. Both are closed. The first led to the design change. 
The second was a power failure and did not involve the unit.
7.1  TDR-26-03: High current and overload trip at −10 °C
What happened. The hot tests on February 9 to 11 gave no trouble. The cold tests at −10 °C and 2,500 
lbf, on units as first built (Rev C), did.

February 12: TG-0101 passed, but at 6.58 and 6.55 A against a limit of 6.7 A.

February 13: TG-0102 completed both runs but was over the limit, at 6.88 and 6.84 A.
Form ENG-F-12 Rev D
Page 11 of 17

--- page 12 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A

February 16: TG-0103 was run unchanged, so that all three units were seen cold before anything was 
altered. It drew 6.93 A on run 1. On run 2 it tripped on overload after 3.1 in of travel. We stopped the 
test and opened the TDR.
Speed stayed above 4.0 in/min on every completed run, and nothing was damaged. A trip like this in 
service would leave a gate stopped partway on a cold morning with no jam present.
Cause. On February 17 we opened the gearbox of TG-0103 while it was still cold. The grease was stiff 
and the input shaft was noticeably heavier to turn by hand than at room temperature. The motor, run by 
itself at −10 °C, drew normal current, and the stem and nut were normal. That left the gearbox grease: an 
NLGI 2 lithium complex with a mineral oil base. Stirring it took 0.5 to 0.8 A more at −10 °C than at +60 °C 
on the same units. The trip itself worked as designed. Running current was so close to 7.0 A that normal 
ripple held it over the setting for the 0.25 s delay.
What we changed. ECN-0412, released February 17, changed the gearbox grease to an NLGI 1 
synthetic (PAO base) rated to −40 °C. It is a softer grade, and its oil stays thinner in the cold. Nothing else 
changed: same parts, fill quantity, trip setting and firmware. The gearbox went from Rev B to Rev C and 
the top assembly from Rev C to Rev D. All three gearboxes were cleaned out and regreased on February 
18. The same gears, bearings and seals went back in.
What we repeated. T1, T3 and T5, hot and cold, on all three units. Speed and current depend directly on 
gearbox drag. So does trip thrust, because the trip acts on motor current. T6 and T7 had not started and 
were run on Rev D only.
What we did not repeat. T2 and T4. The position encoder sits on the nut sleeve, after the gearbox, so 
grease drag does not affect its reading. The single-start Acme stem holds the load by itself and does not 
need the gearbox to do it. The February 5 and 6 results therefore stand for Rev D. For T2 there is also 
direct evidence: TG-0103 passed it as Rev D after endurance. T4 has no Rev D measurement.
Retest. Every repeat passed. Table 17 and Figure 6 compare the cold runs before and after. The best 
check on the cause is the gap between cold and hot current on the same unit. It fell from 0.51 to 0.81 A 
with the old grease to 0.08 to 0.11 A with the new one. The highest cold current, 6.19 A, is 0.51 A under 
the limit and 0.81 A under the trip setting. The price of the change is a higher trip thrust, which is still 
within limits (Section 6.3).
Table 17. Average motor current at −10 °C and 2,500 lbf, before and after the grease change
Unit
Rev C run 1 
(A)
Rev C run 2 
(A)
Rev C cold 
minus hot (A)
Rev D run 1 
(A)
Rev D run 2 
(A)
Rev D cold 
minus hot 
(A)
TG-0101
6.58
6.55
0.51
6.03
6.01
0.08
TG-0102
6.88
6.84
0.67
6.19
6.16
0.11
TG-0103
6.93
Trip at 3.1 in
0.81
6.12
6.07
0.09
Shaded cells are over the 6.7 A limit or ended in a trip. “Cold minus hot” compares the averages of the completed runs at 
−10 °C and +60 °C.
Form ENG-F-12 Rev D
Page 12 of 17

--- page 13 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Figure 6. Average motor current at −10 °C and 2,500 lbf, before and after the grease change
Status. Closed March 2, 2026.
7.2  TDR-26-04: Power failure during endurance
What happened. A thunderstorm cut building power at 02:14 (logger clock) on March 11. The bench 
supply, air compressor and logger went down. TG-0103 had completed 1,501 cycles.
Cause. A utility outage, not related to the unit.
Action. The run restarted at 08:05 the same morning and the count continued from 1,501. The cycle in 
progress was not counted. The plan allows interruptions if the unit is not adjusted. TG-0103 was not 
opened, adjusted or moved by hand, and its position output read the same before and after, with no re-
homing.
Result. The run reached 5,000 cycles on March 26 with no fault codes, and the repeats of T1 and T2 
passed. No requirement was missed.
Status. Closed March 31, 2026.
8  Discussion and conclusion
The TG-2500 is qualified to QTP-26-02 Rev B as top assembly 40-1150 Rev D. All twelve 
requirements are met by the results of record, and both TDRs are closed. Top assembly 40-1150 Rev C 
failed requirement R8 at −10 °C and is not qualified.
Margins. The tightest are:

Overload trip thrust: 3,425 lbf against a maximum of 3,500 lbf, a margin of 75 lbf or 2%.

Speed at +60 °C: 4.19 in/min against a minimum of 4.0, a margin of 5%.

Current at −10 °C: 6.19 A against a maximum of 6.7 A, a margin of 8%.
Trends. Over 5,000 cycles, current at rated thrust rose 4.8% and backlash used 65% of its limit. If 
backlash kept growing at the same rate, it would reach 0.020 in at about 10,000 cycles. That is a 
projection from one unit, not a test result.
Form ENG-F-12 Rev D
Page 13 of 17

--- page 14 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Limits of the evidence. The qualification covers the conditions tested. The points below were outside the 
plan or rest on limited data:

Revision and grease. The result applies to the Rev D gearbox grease only. The original grease 
failed, so the gearbox should not be refilled with any other grease.

Static hold. Tested on Rev C and carried over by engineering reasoning, not repeated on Rev D or 
after endurance.

Sample size. Three units for T1 to T5, one for water jet, one for endurance.

Endurance load. Run at 1,500 lbf, which the plan sets from a field survey of gate loads, and over a 6 
in stroke. It does not show life at the full 2,500 lbf.

Repeated cycling in heat. Endurance was run in the lab, at no more than 25 °C. At +60 °C we ran 
two raises per unit. The 34.5 °C motor case rise seen in the lab, added to +60 °C, would give about 
95 °C, above the 90 °C limit used in T7. Back-to-back cycling for hours in extreme heat has not been 
tested.

Temperature. Nothing was tested below −10 °C or above +60 °C. The grease is rated to −40 °C, but 
the actuator is not qualified below −10 °C. The overload trip was tested at lab temperature only.

Supply voltage. All tests used a 24.0 V supply. Speed and current at a low or high battery voltage 
were not measured.

Water. IPX5 covers water jets. It does not cover submersion or dust. The cord grips were plugged, so 
the seal around field wiring depends on the installation.

Direction. The plan calls for speed and current at rated thrust in the raise direction only. In 
endurance, at 1,500 lbf, lowering was slightly faster than raising and drew slightly less current.

Position output. Accuracy was measured with stem drag only, not under gate load.
Form ENG-F-12 Rev D
Page 14 of 17

--- page 15 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Appendix A  Data
Table 18, Table 19, Table 20 and Table 21 hold the readings from T1, T2, T3 and T5, with speeds and 
errors worked out. The T4 and T6 readings are complete in Table 11 and Table 13. Table 22 summarizes 
the endurance log, and Table 23 names the source files. Limits were checked against unrounded values.
Table 18. T1 readings, runs 1 / 2 / 3, raise, 10.000 in of travel
Unit
40-1150 rev
Setpoint 
(lbf)
Thrust (lbf)
Time (s)
Current (A)
Mean 
speed 
(in/min)
Mean 
current 
(A)
TG-0101
Rev C, initial
0
0 / 0 / 0
110.8 / 111.3 / 111.5
1.30 / 1.25 / 1.28
5.40
1.28
TG-0101
Rev C, initial
625
630 / 621 / 624
116.5 / 116.0 / 116.1
2.46 / 2.45 / 2.44
5.16
2.45
TG-0101
Rev C, initial
1,250
1,249 / 1,242 / 1,249
121.3 / 121.6 / 121.3
3.57 / 3.55 / 3.60
4.94
3.57
TG-0101
Rev C, initial
1,875
1,885 / 1,878 / 1,878
127.0 / 126.8 / 126.5
4.71 / 4.77 / 4.74
4.73
4.74
TG-0101
Rev C, initial
2,500
2,495 / 2,506 / 2,497
132.8 / 132.0 / 132.3
5.85 / 5.81 / 5.86
4.53
5.84
TG-0102
Rev C, initial
0
0 / 0 / 0
114.6 / 114.3 / 114.1
1.44 / 1.43 / 1.41
5.25
1.43
TG-0102
Rev C, initial
625
626 / 621 / 630
118.4 / 119.3 / 118.9
2.58 / 2.56 / 2.50
5.05
2.55
TG-0102
Rev C, initial
1,250
1,253 / 1,256 / 1,250
124.9 / 124.5 / 124.5
3.74 / 3.72 / 3.77
4.81
3.74
TG-0102
Rev C, initial
1,875†
1,876 / 1,873 / 1,875
130.8 / 129.8 / 130.3
4.90 / 4.87 / 4.89
4.60
4.89
TG-0102
Rev C, initial
2,500
2,489 / 2,498 / 2,495
136.6 / 136.0 / 135.9
6.03 / 6.02 / 5.97
4.41
6.01
TG-0103
Rev C, initial
0
0 / 0 / 0
112.4 / 112.7 / 112.2
1.36 / 1.38 / 1.39
5.34
1.38
TG-0103
Rev C, initial
625
629 / 624 / 618
116.8 / 116.7 / 117.1
2.50 / 2.47 / 2.46
5.13
2.48
TG-0103
Rev C, initial
1,250
1,251 / 1,250 / 1,252
122.7 / 122.7 / 122.8
3.68 / 3.66 / 3.65
4.89
3.66
TG-0103
Rev C, initial
1,875
1,872 / 1,873 / 1,877
128.8 / 127.7 / 127.3
4.82 / 4.81 / 4.76
4.69
4.80
TG-0103
Rev C, initial
2,500
2,510 / 2,502 / 2,501
134.5 / 133.9 / 134.5
5.96 / 5.97 / 5.94
4.47
5.96
TG-0101
Rev D, repeat
0
0 / 0 / 0
110.4 / 110.9 / 110.8
1.10 / 1.14 / 1.17
5.42
1.14
TG-0101
Rev D, repeat
625
629 / 629 / 628
116.1 / 116.4 / 115.6
2.28 / 2.30 / 2.29
5.17
2.29
TG-0101
Rev D, repeat
1,250
1,250 / 1,254 / 1,247
120.1 / 120.9 / 121.0
3.42 / 3.41 / 3.44
4.97
3.42
TG-0101
Rev D, repeat
1,875
1,876 / 1,877 / 1,878
126.4 / 125.7 / 126.4
4.56 / 4.54 / 4.60
4.76
4.57
TG-0101
Rev D, repeat
2,500
2,515 / 2,487 / 2,502
131.4 / 131.2 / 132.0
5.71 / 5.66 / 5.73
4.56
5.70
TG-0102
Rev D, repeat
0
0 / 0 / 0
114.0 / 113.8 / 113.7
1.29 / 1.24 / 1.21
5.27
1.25
TG-0102
Rev D, repeat
625
622 / 622 / 629
118.5 / 118.1 / 118.0
2.41 / 2.41 / 2.37
5.08
2.40
TG-0102
Rev D, repeat
1,250
1,248 / 1,247 / 1,252
123.4 / 122.9 / 124.0
3.52 / 3.52 / 3.60
4.86
3.55
TG-0102
Rev D, repeat
1,875
1,870 / 1,876 / 1,872
129.5 / 129.5 / 129.8
4.67 / 4.72 / 4.73
4.63
4.71
TG-0102
Rev D, repeat
2,500
2,509 / 2,498 / 2,519
135.5 / 135.7 / 135.5
5.84 / 5.89 / 5.87
4.43
5.87
TG-0103
Rev D, repeat
0
0 / 0 / 0
112.4 / 112.4 / 112.0
1.26 / 1.20 / 1.12
5.34
1.19
TG-0103
Rev D, repeat
625
626 / 622 / 624
115.7 / 116.5 / 116.9
2.36 / 2.33 / 2.35
5.16
2.35
TG-0103
Rev D, repeat
1,250
1,256 / 1,246 / 1,243
122.1 / 121.8 / 121.1
3.52 / 3.48 / 3.47
4.93
3.49
TG-0103
Rev D, repeat
1,875
1,876 / 1,878 / 1,874
127.2 / 126.8 / 126.6
4.65 / 4.61 / 4.58
4.73
4.61
TG-0103
Rev D, repeat
2,500
2,494 / 2,501 / 2,502
133.5 / 134.1 / 132.3
5.78 / 5.80 / 5.75
4.50
5.78
TG-0103
Rev D, after T7
0
0 / 0 / 0
113.1 / 112.5 / 112.5
1.32 / 1.31 / 1.27
5.32
1.30
TG-0103
Rev D, after T7
625
628 / 627 / 632
117.0 / 117.2 / 117.1
2.51 / 2.51 / 2.50
5.12
2.51
TG-0103
Rev D, after T7
1,250
1,250 / 1,252 / 1,252
122.4 / 122.8 / 122.5
3.63 / 3.72 / 3.65
4.90
3.67
TG-0103
Rev D, after T7
1,875
1,879 / 1,876 / 1,866
128.9 / 128.6 / 128.5
4.88 / 4.88 / 4.85
4.66
4.87
TG-0103
Rev D, after T7
2,500
2,507 / 2,490 / 2,502
135.1 / 134.4 / 135.0
6.08 / 6.04 / 6.05
4.45
6.06
† Runs 1 / 2A / 3. Run 2 is void: thrust 1,622 lbf, time 127.7 s, current 4.40 A. Regulator set low.
Table 19. T2 readings, round trips 1 / 2 / 3. Hysteresis for each stop is on its raise row.
Approach
Stop 
(in)
Scale (in)
Output (mA)
Error (in)
Mean error 
(in)
Hyst. 
(in)
TG-0101, 40-1150 Rev C, 02/05/26
Raise
2
2.008 / 2.006 / 1.997
5.362 / 5.360 / 5.356
+0.035 / +0.034 / +0.037
+0.035
0.012
Raise
7
6.995 / 6.997 / 6.996
8.680 / 8.679 / 8.683
+0.025 / +0.022 / +0.029
+0.025
0.009
Raise
12
11.999 / 11.995 / 12.001
12.011 / 12.008 / 12.011
+0.018 / +0.017 / +0.016
+0.017
0.009
Raise
17
16.997 / 17.002 / 16.997
15.339 / 15.341 / 15.337
+0.012 / +0.010 / +0.009
+0.010
0.012
Raise
22
22.008 / 22.006 / 22.001
18.671 / 18.670 / 18.668
−0.002 / −0.001 / +0.001
−0.001
0.012
Lower
2
2.004 / 1.994 / 1.995
5.353 / 5.343 / 5.346
+0.026 / +0.021 / +0.024
+0.023
–
Lower
7
6.999 / 7.001 / 6.997
8.676 / 8.678 / 8.676
+0.015 / +0.016 / +0.017
+0.016
–
Lower
12
12.012 / 12.002 / 12.001
12.010 / 12.009 / 12.006
+0.003 / +0.012 / +0.008
+0.008
–
Lower
17
17.002 / 16.999 / 16.998
15.334 / 15.332 / 15.330
−0.001 / −0.001 / −0.003
−0.002
–
Lower
22
21.992 / 22.003 / 22.013
18.654 / 18.661 / 18.666
−0.011 / −0.012 / −0.014
−0.012
–
Form ENG-F-12 Rev D
Page 15 of 17

--- page 16 of 17 ---
Salado Gate & Controls, Inc.
QTR-26-02  Rev A
Approach
Stop 
(in)
Scale (in)
Output (mA)
Error (in)
Mean error 
(in)
Hyst. 
(in)
TG-0102, 40-1150 Rev C, 02/05/26
Raise
2
2.007 / 1.997 / 1.997
5.301 / 5.295 / 5.294
−0.056 / −0.055 / −0.056
−0.055
0.012
Raise
7
7.009 / 7.010 / 6.996
8.645 / 8.646 / 8.636
−0.042 / −0.041 / −0.042
−0.042
0.009
Raise
12
11.995 / 12.000 / 12.013
11.982 / 11.985 / 11.995
−0.022 / −0.023 / −0.021
−0.022
0.013
Raise
17
16.995 / 16.999 / 16.997
15.328 / 15.330 / 15.329
−0.003 / −0.004 / −0.004
−0.004
0.014
Raise
22
22.001 / 22.005 / 22.004
18.676 / 18.678 / 18.679
+0.013 / +0.012 / +0.015
+0.013
0.011
Lower
2
2.001 / 2.001 / 1.997
5.287 / 5.290 / 5.287
−0.071 / −0.066 / −0.067
−0.068
–
Lower
7
7.010 / 7.004 / 7.004
8.638 / 8.636 / 8.637
−0.053 / −0.050 / −0.049
−0.051
–
Lower
12
11.998 / 11.992 / 11.998
11.975 / 11.972 / 11.976
−0.036 / −0.034 / −0.034
−0.035
–
Lower
17
17.003 / 17.000 / 17.003
15.324 / 15.322 / 15.323
−0.017 / −0.017 / −0.019
−0.018
–
Lower
22
22.001 / 21.996 / 21.994
18.669 / 18.665 / 18.665
+0.003 / +0.002 / +0.004
+0.003
–
TG-0103, 40-1150 Rev C, 02/05/26
Raise
2
1.994 / 2.004 / 1.996
5.323 / 5.330 / 5.324
−0.010 / −0.009 / −0.010
−0.010
0.010
Raise
7
7.006 / 7.006 / 7.011
8.672 / 8.669 / 8.673
+0.002 / −0.003 / −0.002
−0.001
0.009
Raise
12
12.013 / 11.999 / 11.997
12.016 / 12.008 / 12.004
+0.011 / +0.013 / +0.009
+0.011
0.011
Raise
17
16.999 / 16.983 / 16.996
15.347 / 15.336 / 15.345
+0.022 / +0.021 / +0.022
+0.021
0.012
Raise
22
21.994 / 21.997 / 22.000
18.685 / 18.685 / 18.688
+0.034 / +0.031 / +0.032
+0.032
0.010
Lower
2
1.997 / 1.998 / 1.997
5.319 / 5.318 / 5.319
−0.019 / −0.021 / −0.019
−0.019
–
Lower
7
7.002 / 7.006 / 6.999
8.661 / 8.664 / 8.660
−0.011 / −0.010 / −0.009
−0.010
–
Lower
12
11.995 / 12.000 / 11.998
11.998 / 12.000 / 11.998
+0.002 / 0.000 / −0.001
0.000
–
Lower
17
17.006 / 16.992 / 17.007
15.344 / 15.336 / 15.343
+0.010 / +0.012 / +0.008
+0.010
–
Lower
22
21.997 / 21.993 / 21.998
18.682 / 18.675 / 18.679
+0.026 / +0.020 / +0.021
+0.022
–
TG-0103, 40-1150 Rev D after endurance, 03/31/26
Raise
2
1.999 / 1.999 / 2.003
5.326 / 5.325 / 5.326
−0.010 / −0.012 / −0.014
−0.012
0.014
Raise
7
7.000 / 6.996 / 6.999
8.668 / 8.668 / 8.667
+0.002 / +0.006 / +0.002
+0.003
0.019
Raise
12
11.997 / 11.999 / 11.993
12.006 / 12.008 / 12.002
+0.012 / +0.013 / +0.010
+0.012
0.015
Raise
17
16.997 / 17.001 / 16.991
15.348 / 15.352 / 15.344
+0.025 / +0.027 / +0.025
+0.026
0.018
Raise
22
21.993 / 21.998 / 22.009
18.686 / 18.690 / 18.695
+0.036 / +0.037 / +0.034
+0.036
0.019
Lower
2
1.995 / 1.995 / 2.008
5.313 / 5.314 / 5.321
−0.026 / −0.024 / −0.027
−0.025
–
Lower
7
6.995 / 7.002 / 6.988
8.652 / 8.658 / 8.648
−0.017 / −0.015 / −0.016
−0.016
–
Lower
12
12.001 / 12.003 / 11.990
11.997 / 12.000 / 11.992
−0.006 / −0.003 / −0.002
−0.004
–
Lower
17
17.005 / 17.002 / 16.994
15.342 / 15.339 / 15.335
+0.008 / +0.007 / +0.009
+0.008
–
Lower
22
21.988 / 22.005 / 22.001
18.670 / 18.680 / 18.680
+0.017 / +0.015 / +0.019
+0.017
–
Table 20. T3 readings, trips 1 to 5. The fault latched on all 60 trips.
Unit
40-1150 rev
Direction
Peak thrust (lbf)
Time over setting (s)
TG-0101
Rev C, initial
Raise
3,291 / 3,331 / 3,302 / 3,294 / 3,324
0.26 / 0.30 / 0.28 / 0.29 / 0.28
TG-0101
Rev C, initial
Lower
3,276 / 3,269 / 3,271 / 3,291 / 3,261
0.29 / 0.26 / 0.28 / 0.27 / 0.27
TG-0102
Rev C, initial
Raise
3,203 / 3,229 / 3,233 / 3,248 / 3,230
0.28 / 0.28 / 0.30 / 0.28 / 0.26
TG-0102
Rev C, initial
Lower
3,195 / 3,212 / 3,202 / 3,179 / 3,182
0.27 / 0.29 / 0.29 / 0.30 / 0.27
TG-0103
Rev C, initial
Raise
3,280 / 3,278 / 3,295 / 3,262 / 3,267
0.25 / 0.29 / 0.28 / 0.28 / 0.29
TG-0103
Rev C, initial
Lower
3,263 / 3,248 / 3,239 / 3,196 / 3,265
0.27 / 0.29 / 0.27 / 0.28 / 0.30
TG-0101
Rev D, repeat
Raise
3,410 / 3,391 / 3,425 / 3,394 / 3,368
0.28 / 0.26 / 0.28 / 0.26 / 0.29
TG-0101
Rev D, repeat
Lower
3,332 / 3,379 / 3,380 / 3,395 / 3,378
0.28 / 0.30 / 0.28 / 0.27 / 0.30
TG-0102
Rev D, repeat
Raise
3,318 / 3,342 / 3,343 / 3,330 / 3,314
0.26 / 0.29 / 0.29 / 0.28 / 0.30
TG-0102
Rev D, repeat
Lower
3,284 / 3,300 / 3,285 / 3,304 / 3,280
0.27 / 0.27 / 0.29 / 0.25 / 0.27
TG-0103
Rev D, repeat
Raise
3,351 / 3,413 / 3,385 / 3,367 / 3,359
0.30 / 0.28 / 0.26 / 0.27 / 0.29
TG-0103
Rev D, repeat
Lower
3,306 / 3,311 / 3,290 / 3,288 / 3,348
0.31 / 0.30 / 0.29 / 0.29 / 0.26
Table 21. T5 readings, 4 h soak, raise, 10.000 in of travel
Date
Unit
40-1150 rev
Test
Run
Box air 
(°C)
Housing at 
start (°C)
Thrust 
(lbf)
Time 
(s)
Speed 
(in/min)
Current 
(A)
Trip?
02/09
TG-0101
Rev C, initial
Hot
1
60.1
59.2
2,503
139.8
4.29
6.04
No
02/09
TG-0101
Rev C, initial
Hot
2
59.7
59.9
2,498
139.8
4.29
6.07
No
02/10
TG-0102
Rev C, initial
Hot
1
60.1
59.5
2,490
143.8
4.17
6.17
No
02/10
TG-0102
Rev C, initial
Hot
2
60.4
60.5
2,498
144.0
4.17
6.21
No
02/11
TG-0103
Rev C, initial
Hot
1
60.6
58.9

… (the rest is in the original file)
```
