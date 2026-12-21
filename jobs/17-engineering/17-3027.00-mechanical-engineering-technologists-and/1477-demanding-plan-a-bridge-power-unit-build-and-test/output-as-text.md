# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0118-TP-01\_Factory\_Performance\_Test\_Procedure.docx

[Open the file](output/26-0118-TP-01_Factory_Performance_Test_Procedure.docx) · Word document, 115 KB

**Factory performance test procedure**

Hydraulic power unit HPU-1, Corsey Creek Bridge

| **Procedure**               | 26-0118-TP-01, Rev 0, February 13, 2026                                                                                                        |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Buyer and order**         | Tilghman Bridge & Marine, Inc., PO TBM-2291, Line 2                                                                                            |
| **Seller**                  | Curtis Creek Hydraulics, Inc., job 26-0118                                                                                                     |
| **Specification**           | Section 14 91 20 Rev 0, clause 3.8, as changed by Addenda 1 and 2                                                                              |
| **Place and planned dates** | Test Bay 2, Baltimore. Thursday April 23 (7:30 am to about 7:45 pm) and Friday April 24, 2026 (7:30 am to about 4:00 pm). April 27 in reserve. |
| **Witness**                 | Josiah Cook, P.E., Buyer's Engineer, both days. Witness point under PO condition 5(b).                                                         |

**What this needs from the Buyer's Engineer.** Approval of this procedure under PO condition 7. Tests 6, 7, 9, 10 and 12 and Annex A follow Requests 2 and 3 in our letter of February 13, 2026. If either request is refused, those tests will be rewritten and sent again before any testing.

| **Procedure approval** | **Name**          | **Signature** | **Date** |
|------------------------|-------------------|---------------|----------|
| Prepared for Seller    | Logan Lee         |               |          |
| Seller QA              | Jonathan Weaver   |               |          |
| Buyer's Engineer       | Josiah Cook, P.E. |               |          |

#### 1. Running order

| **Start** | **Test** | **What**                    | **Spec clause** | **Pumps and header**                  | **Expected total, A** |
|-----------|----------|-----------------------------|-----------------|---------------------------------------|-----------------------|
| Thu 7:30  | 1        | Ready to test               | 1.4, 2.3        | \-                                    | None                  |
| 8:30      | 2        | PV-1 shift and ramp         | 3.8d            | Both, under 500 psi                   | 63                    |
| 9:30      | 3        | Relief valve RV-1           | 3.8c            | A, 2,900 psi                          | 73                    |
| 10:45     | 4        | Delivery, each pump         | 3.8b            | A, then B, 2,500 psi                  | 65                    |
| 12:30     | 5        | Interlocks                  | 3.8f            | Both, under 500 psi                   | 63                    |
| 13:45     | 6        | Endurance, pump A, 4 h      | 3.8h            | A, 2,500 psi                          | 65                    |
| 18:00     | 7        | Noise                       | 3.8g            | A, then B, 2,500 psi; both, 1,000 psi | 65 / 75               |
| 19:30     | 8        | Precharge hold, 12 h        | 3.8e            | Off                                   | None                  |
| Fri 8:00  | 9        | Endurance, pump B, 4 h      | 3.8h            | B, 2,500 psi                          | 65                    |
| 12:15     | 10       | Both pumps together, 1 h    | 3.8h            | Both, 1,000 psi                       | 75                    |
| 13:30     | 11       | Compensators, final setting | 3.8a            | A, then B, 2,500 psi, no flow         | Under 65              |
| 14:15     | 12       | Both pumps on compensators  | 3.8a, 3.8h      | Both, 2,500 psi, part flow            | Stop at 75            |
| 14:45     | 13       | Fluid sample                | 3.8i            | Both, under 500 psi                   | 63                    |
| 15:15     | 14       | Close out and sign          | 3.10            | Off                                   | None                  |

The compensators are set last for a reason. A compensator set at 2,500 psi starts to cut the flow just below 2,500 psi. For the full-flow tests both are raised to 2,700 psi, so the pumps stay on full stroke at 2,500. Test 11 puts them at 2,500 and seals them, and nothing is touched afterwards.

#### 2. Limits that are never passed

| **Limit**                              | **Value**                                       | **If reached**                      |
|----------------------------------------|-------------------------------------------------|-------------------------------------|
| Total current at the bay panel, steady | 80 A                                            | Open LV-2. Stop the second pump.    |
| Header pressure                        | 2,950 psi working, 3,000 psi never (design)     | Open LV-2 and stop.                 |
| Oil temperature                        | Under 140 F in test; unit stops itself at 150 F | Reduce load, check the bay cooler.  |
| Pump case pressure                     | 50 psi                                          | Stop the pump.                      |
| Flow through LV-2                      | 70 gpm                                          | Open PV-1 to center, stop one pump. |
| One person at the stop button          | Whenever a pump turns                           | No one, no test.                    |

If a reading is outside its limit, stop, write it down, fix the cause, and repeat that test and any test the fix could have changed. Do not adjust and carry on without recording it.

#### 3. Instruments

| **Instrument**                                   | **Range**          | **Accuracy**                      | **Calibration due** | **Used for**                |
|--------------------------------------------------|--------------------|-----------------------------------|---------------------|-----------------------------|
| TG-07 pressure gauge                             | 0 to 5,000 psi     | 0.5%, or 25 psi                   | September 9, 2026   | Header, precharge           |
| TG-02 pressure gauge                             | 0 to 200 psi       | 0.5%, or 1 psi                    | July 14, 2026       | Pump case pressure          |
| FM-21 flow meter                                 | 5 to 80 gpm        | Per certificate: \_\_\_\_\_\_\_\_ | November 2026       | Delivery                    |
| SLM-3 sound level meter                          | Class 1            | Class 1                           | December 2026       | Noise                       |
| Clamp ammeter, ID \_\_\_\_\_\_\_\_               | 0 to 200 A or more | \_\_\_\_\_\_\_\_                  | \_\_\_\_\_\_\_\_    | Panel current               |
| Oil thermometer, ID \_\_\_\_\_\_\_\_             | To 200 F           | \_\_\_\_\_\_\_\_                  | \_\_\_\_\_\_\_\_    | Oil, heated pail            |
| Surface thermometer, ID \_\_\_\_\_\_\_\_         | 30 to 100 F        | \_\_\_\_\_\_\_\_                  | \_\_\_\_\_\_\_\_    | Accumulator shells          |
| Graduated can and stopwatch, ID \_\_\_\_\_\_\_\_ | 1 gal              | \_\_\_\_\_\_\_\_                  | \_\_\_\_\_\_\_\_    | Case drain, timed catch     |
| Unit's own PT-1, PT-2, LS-1 and panel trend      |                    | Compare only                      |                     | PV-1 ramps, return pressure |

Every blank is filled, and every calibration is in date, before Test 1 is signed. TG-07 can be 25 psi out, so each pressure test has an **aim** band 25 psi inside the **accept** band.

#### 4. Hook-up

(picture)

- Bay hoses, LV-2, cooler and FM-21 are drained of any earlier oil and filled with Verdemar HE 46 before they are joined to the unit. Not more than 2 percent other fluid (Addendum 2).

- Case drains L-403 and L-404: at each pump case port a bay hose with a three-way cock sends the drain to the tank or to the graduated can. TG-02 reads case pressure.

- The bay cooler runs with the unit's own cooler. Circulation pump P-2 and its fan stay on through every test with a pump turning.

- PV-1 shifted to A sends flow out of L-205, through the load loop, and back by L-206, L-301 and FR-1.

#### 5. Start-up settings, the day before (Wednesday April 22)

| **Step** | **Do**                                                                                                                                                                           | **Reading**                     | **Initial** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|-------------|
| 1        | Fluid sample from the tank counts 17/15/12 or cleaner. Lab report on Tuesday's fill sample is in: water 500 ppm or less, foreign fluid 2 percent or less. Level at working mark. | \_\_\_\_/\_\_\_\_/\_\_\_\_      |             |
| 2        | Pump cases filled with HE 46. Suction strainers and lines full. SV-1A and SV-1B shut and bled.                                                                                   |                                 |             |
| 3        | RV-1 backed out to its lowest setting. Compensators as received.                                                                                                                 |                                 |             |
| 4        | Crossover hose on L-205 and L-206. PV-1 to A. Jog each motor and check rotation. Start P-1A, then P-1B. Vent.                                                                    |                                 |             |
| 5        | Fit the load loop. One pump at a time, step RV-1 and the compensator up together, as Test 3 steps 2 and 3, to RV-1 at 2,900 psi.                                                 | RV-1: \_\_\_\_\_\_ psi          |             |
| 6        | Set both compensators to 2,700 psi (LV-2 shut).                                                                                                                                  | A: \_\_\_\_\_\_ B: \_\_\_\_\_\_ |             |
| 7        | Precharge both accumulators with dry nitrogen, oil side open to tank, to the table in Test 8. Leave overnight to settle.                                                         | A: \_\_\_\_\_\_ B: \_\_\_\_\_\_ |             |
| 8        | Refit the crossover hose for the morning.                                                                                                                                        |                                 |             |

#### Test 1. Ready to test

| **Clause** | Spec 1.4, 2.3 (Addendum 1 item 4), 3.5 to 3.7 |
|------------|-----------------------------------------------|
| **Set**    | Motors off. Panel live.                       |
| **Accept** | Every line is yes.                            |

1\. Check each line below and initial it.

| **Check**                                                                         | **Yes / no or reading**      | **Initial** |
|-----------------------------------------------------------------------------------|------------------------------|-------------|
| Hydrostatic test sheets signed by Buyer's Engineer                                |                              |             |
| Flushing report accepted: 17/15/12 on every run                                   |                              |             |
| Start-up fluid lab report: water 500 ppm or less, foreign fluid 2 percent or less | \_\_\_\_ ppm \_\_\_\_ %      |             |
| Panel point-to-point check signed. Stop button works                              |                              |             |
| Supply voltage at the panel, phase to phase                                       | \_\_\_\_ \_\_\_\_ \_\_\_\_ V |             |
| Motor nameplates: 50 hp, 460 V, 1,770 rpm, TEFC, 1.15 SF                          |                              |             |
| Motor space heaters: 120 V on with motors off, and off when motors run            | A: \_\_\_\_ A B: \_\_\_\_ A  |             |
| Instruments in section 3 in date; certificates on the table                       |                              |             |
| Oil level at working mark; oil temperature                                        | \_\_\_\_ F                   |             |
| RV-1 and compensator readings from section 5 entered                              |                              |             |
| SV-1A and SV-1B shut and bled; precharge standing since the evening before        |                              |             |

[TABLE]

#### Test 2. PV-1 shift and ramp

| **Clause**    | Spec 3.8d                                                                                                                             |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **Set**       | Crossover hose on. Both pumps running, about 62 gpm. Header is whatever the loop takes, under 500 psi. Compensators 2,700. SV-1 shut. |
| **Read with** | Panel trend of PV-1 command and spool feedback. Stopwatch as a cross-check.                                                           |
| **Accept**    | PV-1 shifts to A and to B on command. Every ramp 3.0 to 5.0 seconds.                                                                  |

1\. Start P-1A, then P-1B. Run until oil is above 90 F.

2\. Command center to A. Read the time from the command to full spool feedback. Command back to center.

3\. Do the same for B. Repeat the set three times.

4\. Stop. Take off the crossover hose, cap it, and fit the load loop.

| **Cycle** | **Center to A, s** | **A to center, s** | **Center to B, s** | **B to center, s** | **Header, psi** | **Oil, F** |
|-----------|--------------------|--------------------|--------------------|--------------------|-----------------|------------|
| 1         |                    |                    |                    |                    |                 |            |
| 2         |                    |                    |                    |                    |                 |            |
| 3         |                    |                    |                    |                    |                 |            |

[TABLE]

#### Test 3. Relief valve RV-1, proved by flow

| **Clause** | Spec 3.8c                                                                                                                                                                                           |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | P-1A only. PV-1 to A. LV-2 open. SV-1 shut. Oil 110 to 130 F.                                                                                                                                       |
| **Expect** | 64.7 A for the pump set, 72.5 A in all. 29.7 gpm. Motor is at its service factor limit, so no more than 3 minutes at a time. Oil rises about 3 F a minute, because this flow misses the bay cooler. |
| **Accept** | Header 2,850 to 2,950 psi in all three runs, with full pump flow through RV-1. Aim for 2,875 to 2,925.                                                                                              |

1\. Warm the oil at 2,500 psi on LV-2.

2\. Shut LV-2 slowly. The header stops at the compensator setting, about 2,700 psi, and the current drops.

3\. Turn compensator A up in small steps. The header follows until RV-1 opens, then stops rising. Give the compensator one more quarter turn, so the pump stays on full stroke. Keep the header at or under 2,950 psi.

4\. Open LV-2 until the header is 2,700 psi. Read FM-21 and the current: this is the full pump flow.

5\. Shut LV-2 again. FM-21 reads zero and the current stays near 73 A. The whole pump flow is now crossing RV-1. If the current drops well below 70 A, the pump has cut back and the reading does not count: go back to step 3.

6\. Read the header. Open LV-2. Do steps 4 and 5 three times.

7\. If needed adjust RV-1 and start again. Lock and seal RV-1.

8\. With LV-2 shut, turn compensator A back down to 2,700 psi. Stop.

| **Run** | **Flow at 2,700 psi, gpm** | **FM-21 with LV-2 shut** | **Total A, LV-2 shut** | **Header over RV-1, psi** | **PT-2 return, psi** | **Oil, F** |
|---------|----------------------------|--------------------------|------------------------|---------------------------|----------------------|------------|
| 1       |                            |                          |                        |                           |                      |            |
| 2       |                            |                          |                        |                           |                      |            |
| 3       |                            |                          |                        |                           |                      |            |

RV-1 seal number: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Compensator A back at: \_\_\_\_\_\_\_\_\_\_ psi

[TABLE]

#### Test 4. Delivery of each pump

| **Clause** | Spec 3.8b                                                                                                |
|------------|----------------------------------------------------------------------------------------------------------|
| **Set**    | One pump at a time. PV-1 to A. Compensators 2,700. LV-2 holds the header at 2,500 psi. Oil 110 to 130 F. |
| **Expect** | 30.0 gpm, 57.3 A for the set, 65.1 A in all, case drain 0.9 gpm (Remsen TR-5518).                        |
| **Accept** | Not less than 28.5 gpm in every reading, with the header at 2,500 psi or more (aim for 2,500 to 2,525).  |

1\. Run P-1A. Hold 2,500 psi for 5 minutes. Read three times, 2 minutes apart.

2\. Stop P-1A. Do the same with P-1B.

| **Pump and reading** | **Header, psi** | **Flow, gpm** | **Total, A** | **Case drain, gpm** | **Case, psi** | **Oil, F** |
|----------------------|-----------------|---------------|--------------|---------------------|---------------|------------|
| P-1A, 1              |                 |               |              |                     |               |            |
| P-1A, 2              |                 |               |              |                     |               |            |
| P-1A, 3              |                 |               |              |                     |               |            |
| P-1B, 1              |                 |               |              |                     |               |            |
| P-1B, 2              |                 |               |              |                     |               |            |
| P-1B, 3              |                 |               |              |                     |               |            |

[TABLE]

#### Test 5. Interlocks

| **Clause** | Spec 3.8f and 2.10                                                                                                                                                                                                   |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | Both pumps running. PV-1 to A, LV-2 open, header under 500 psi.                                                                                                                                                      |
| **Method** | LS-1 is taken out of the tank, its port covered, and stood in a clean pail of HE 46. The pail is lowered to make the level falls, and heated to make the temperatures. No oil is drained and the tank is not heated. |
| **Accept** | Each acts as listed, at its set point. Temperatures within 3 F of the set point (our limit).                                                                                                                         |

1\. Lower the level at LS-1 to the warning point, then to the stop point. Both pumps must stop.

2\. Restore the level. Restart both pumps.

3\. Stir and heat the pail slowly, about 2 F a minute at most. Note the temperature at the warning and at the stop. Both pumps must stop.

4\. Work each filter indicator with a hand test pump or its test device. Write down which was used.

5\. Refit LS-1 with its seal. Confirm the panel is clear.

| **Interlock**       | **Set point**     | **Acted at** | **Alarm shown** | **Both pumps stopped** | **OK** |
|---------------------|-------------------|--------------|-----------------|------------------------|--------|
| Low level warning   | Mark on drawing   |              |                 | Not required           |        |
| Low-low level stop  | Mark on drawing   |              |                 |                        |        |
| Temperature warning | 140 F             |              |                 | Not required           |        |
| Temperature stop    | 150 F             |              |                 |                        |        |
| FP-1 indicator      | \_\_\_\_\_\_ psid |              |                 | Not required           |        |
| FR-1 indicator      | \_\_\_\_\_\_ psid |              |                 | Not required           |        |
| FK-1 indicator      | \_\_\_\_\_\_ psid |              |                 | Not required           |        |

[TABLE]

#### Test 6. Endurance, pump A, four hours

| **Clause** | Spec 3.8h, under Request 2                                                                                                                                                                                                                                                                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | P-1A alone. PV-1 to A. LV-2 holds 2,500 psi. Compensator 2,700. SV-1 shut. Both coolers on.                                                                                                                                                                                                                             |
| **Expect** | 65.1 A. 30.0 gpm. About 134,000 BTU/h into the oil, against 164,000 of cooling.                                                                                                                                                                                                                                         |
| **Accept** | Full four hours without a stop. Header 2,450 to 2,550 psi. Flow 28.5 gpm or more. Total current 80 A or less. Oil under 140 F and steady, meaning not more than 2 F change in the last hour (our figure). Case drain in the last hour not more than 0.1 gpm above the 1 hour reading (our figure). No leaks, no alarms. |

1\. Bring P-1A to 2,500 psi. Start the clock when header, flow and current are in band.

2\. Log every 15 minutes. Trim LV-2 as the oil warms. Walk the unit for leaks at each reading.

3\. If the pump stops for any reason, the four hours start again.

| **Elapsed** | **Clock** | **Header, psi** | **Flow, gpm** | **Total, A** | **Oil, F** | **Case drain, gpm** | **Return, psi** | **Leaks, alarms** |
|-------------|-----------|-----------------|---------------|--------------|------------|---------------------|-----------------|-------------------|
| 0:00        |           |                 |               |              |            |                     |                 |                   |
| 0:15        |           |                 |               |              |            |                     |                 |                   |
| 0:30        |           |                 |               |              |            |                     |                 |                   |
| 0:45        |           |                 |               |              |            |                     |                 |                   |
| 1:00        |           |                 |               |              |            |                     |                 |                   |
| 1:15        |           |                 |               |              |            |                     |                 |                   |
| 1:30        |           |                 |               |              |            |                     |                 |                   |
| 1:45        |           |                 |               |              |            |                     |                 |                   |
| 2:00        |           |                 |               |              |            |                     |                 |                   |
| 2:15        |           |                 |               |              |            |                     |                 |                   |
| 2:30        |           |                 |               |              |            |                     |                 |                   |
| 2:45        |           |                 |               |              |            |                     |                 |                   |
| 3:00        |           |                 |               |              |            |                     |                 |                   |
| 3:15        |           |                 |               |              |            |                     |                 |                   |
| 3:30        |           |                 |               |              |            |                     |                 |                   |
| 3:45        |           |                 |               |              |            |                     |                 |                   |
| 4:00        |           |                 |               |              |            |                     |                 |                   |

[TABLE]

#### Test 7. Noise, after 6:00 pm

| **Clause** | Spec 3.8g as changed by Addendum 1, under Request 3                                                                                                                                                   |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | Bay doors shut, second shift told. Meter SLM-3 on A weighting, slow, 3 ft from the unit, four sides, at mid-height of the unit. LV-2 as far from the unit as the hoses allow.                         |
| **Expect** | 78 dBA for one pump set at 2,500 psi, and 81.0 dBA for two.                                                                                                                                           |
| **Accept** | Both pumps together (worked out) 82.0 dBA or less at every position. Background at least 10 dB below the pump readings; if not, wait and repeat. Confirmed by direct reading at the bridge (Annex A). |

1\. Everything off. Read background at all four positions.

2\. P-1A alone at 2,500 psi and full flow, with P-2 and fan on. Read all four positions.

3\. The same with P-1B alone.

4\. Both pumps at 1,000 psi. Read all four. This is for information.

5\. For each position work out both pumps together: **L = 10 x log10 (10^(A/10) + 10^(B/10))**. Quick check: equal readings add 3.0 to the higher; 1 dB apart 2.5; 2 dB 2.1; 3 dB 1.8; 4 dB 1.5; 5 dB 1.2.

| **Position** | **Background** | **P-1A alone** | **P-1B alone** | **Both, worked out** | **Both at 1,000 psi** | **82.0 or less?** |
|--------------|----------------|----------------|----------------|----------------------|-----------------------|-------------------|
| 1 Front      |                |                |                |                      |                       |                   |
| 2 Right      |                |                |                |                      |                       |                   |
| 3 Back       |                |                |                |                      |                       |                   |
| 4 Left       |                |                |                |                      |                       |                   |

Header during P-1A: \_\_\_\_\_\_\_\_ psi, \_\_\_\_\_\_\_\_ gpm P-1B: \_\_\_\_\_\_\_\_ psi, \_\_\_\_\_\_\_\_ gpm

[TABLE]

#### Test 8. Accumulator precharge, 12 hours

| **Clause** | Spec 3.8e and 2.5                                                                                                                                                            |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | All off. SV-1A and SV-1B shut to the header and bled to tank, as they have been since the day before.                                                                        |
| **Set to** | 1,600 psi at 70 F is: 1,563 at 58 F; 1,570 at 60; 1,576 at 62; 1,582 at 64; 1,588 at 66. (P = 1,614.7 x (T + 459.67) / 529.67 - 14.7.)                                       |
| **Accept** | First reading within 25 psi of the table. Corrected second reading not below the first by more than half of the smallest division on TG-07, which is all the gauge can show. |

1\. 7:30 pm Thursday: read gas pressure and shell temperature on both. Seal the charging valves.

2\. 7:30 am Friday: read again with the same gauge.

3\. Correct the second reading to the first temperature: **P = (P2 + 14.7) x (T1 + 459.67) / (T2 + 459.67) - 14.7**.

4\. Close the bleeds. Open SV-1A and SV-1B to the header and leave them open for Tests 9 to 13.

|        | **T1, F** | **P1, psi** | **Table, psi** | **T2, F** | **P2, psi** | **P2 corrected, psi** | **Loss, psi** |
|--------|-----------|-------------|----------------|-----------|-------------|-----------------------|---------------|
| ACC-1A |           |             |                |           |             |                       |               |
| ACC-1B |           |             |                |           |             |                       |               |

Smallest division on TG-07: \_\_\_\_\_\_\_\_ psi First reading at: \_\_\_\_\_\_\_\_ Second reading at: \_\_\_\_\_\_\_\_

[TABLE]

#### Test 9. Endurance, pump B, four hours

| **Clause** | Spec 3.8h, under Request 2                                                                                                                                                                                                                                                                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | P-1B alone. PV-1 to A. LV-2 holds 2,500 psi. Compensator 2,700. SV-1 open, accumulators in circuit. Both coolers on.                                                                                                                                                                                                    |
| **Expect** | 65.1 A. 30.0 gpm. About 134,000 BTU/h into the oil, against 164,000 of cooling.                                                                                                                                                                                                                                         |
| **Accept** | Full four hours without a stop. Header 2,450 to 2,550 psi. Flow 28.5 gpm or more. Total current 80 A or less. Oil under 140 F and steady, meaning not more than 2 F change in the last hour (our figure). Case drain in the last hour not more than 0.1 gpm above the 1 hour reading (our figure). No leaks, no alarms. |

1\. Bring P-1B to 2,500 psi. Start the clock when header, flow and current are in band.

2\. Log every 15 minutes. Trim LV-2 as the oil warms. Walk the unit for leaks at each reading.

3\. If the pump stops for any reason, the four hours start again.

| **Elapsed** | **Clock** | **Header, psi** | **Flow, gpm** | **Total, A** | **Oil, F** | **Case drain, gpm** | **Return, psi** | **Leaks, alarms** |
|-------------|-----------|-----------------|---------------|--------------|------------|---------------------|-----------------|-------------------|
| 0:00        |           |                 |               |              |            |                     |                 |                   |
| 0:15        |           |                 |               |              |            |                     |                 |                   |
| 0:30        |           |                 |               |              |            |                     |                 |                   |
| 0:45        |           |                 |               |              |            |                     |                 |                   |
| 1:00        |           |                 |               |              |            |                     |                 |                   |
| 1:15        |           |                 |               |              |            |                     |                 |                   |
| 1:30        |           |                 |               |              |            |                     |                 |                   |
| 1:45        |           |                 |               |              |            |                     |                 |                   |
| 2:00        |           |                 |               |              |            |                     |                 |                   |
| 2:15        |           |                 |               |              |            |                     |                 |                   |
| 2:30        |           |                 |               |              |            |                     |                 |                   |
| 2:45        |           |                 |               |              |            |                     |                 |                   |
| 3:00        |           |                 |               |              |            |                     |                 |                   |
| 3:15        |           |                 |               |              |            |                     |                 |                   |
| 3:30        |           |                 |               |              |            |                     |                 |                   |
| 3:45        |           |                 |               |              |            |                     |                 |                   |
| 4:00        |           |                 |               |              |            |                     |                 |                   |

[TABLE]

#### Test 10. Both pumps together, one hour

| **Clause** | Spec 3.8h, under Request 2                                                                                       |
|------------|------------------------------------------------------------------------------------------------------------------|
| **Set**    | Both pumps. PV-1 to A. LV-2 open before the second pump starts, then close to 1,000 psi. Compensators 2,700.     |
| **Expect** | About 62 gpm. 75.0 A. 1,250 psi would need 81.8 A, over the bay limit. 1,000 psi leaves 5 A in hand.             |
| **Accept** | 57 gpm or more (2 x 28.5). Total current 80 A or less. Oil under 140 F. No leaks, no alarms. Case drains steady. |

1\. Start P-1A, then P-1B, both unloaded. Raise to 1,000 psi while watching the ammeter.

2\. Hold one hour. Log every 15 minutes.

| **Elapsed** | **Clock** | **Header, psi** | **Flow, gpm** | **Total, A** | **Oil, F** | **Case A, gpm** | **Case B, gpm** | **Leaks, alarms** |
|-------------|-----------|-----------------|---------------|--------------|------------|-----------------|-----------------|-------------------|
| 0:00        |           |                 |               |              |            |                 |                 |                   |
| 0:15        |           |                 |               |              |            |                 |                 |                   |
| 0:30        |           |                 |               |              |            |                 |                 |                   |
| 0:45        |           |                 |               |              |            |                 |                 |                   |
| 1:00        |           |                 |               |              |            |                 |                 |                   |

[TABLE]

#### Test 11. Compensators, final setting

| **Clause** | Spec 3.8a                                                                    |
|------------|------------------------------------------------------------------------------|
| **Set**    | One pump at a time. PV-1 to A. LV-2 shut, so no flow. Do not touch RV-1.     |
| **Accept** | 2,450 to 2,550 psi in all three readings, each pump. Aim for 2,475 to 2,525. |

1\. Run P-1A. Shut LV-2 slowly. Turn the compensator down until the header holds 2,500 psi.

2\. Open LV-2, then shut it again. Read. Do this three times.

3\. Lock and seal. Stop P-1A. Do the same with P-1B.

| **Pump** | **Reading 1, psi** | **Reading 2, psi** | **Reading 3, psi** | **Seal number** |
|----------|--------------------|--------------------|--------------------|-----------------|
| P-1A     |                    |                    |                    |                 |
| P-1B     |                    |                    |                    |                 |

[TABLE]

#### Test 12. Both pumps on their compensators

| **Clause** | Spec 3.8a and 3.8h, under Request 2                                                                                                               |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **Set**    | Both pumps. PV-1 to A. Compensators as sealed in Test 11.                                                                                         |
| **Why**    | The bay cannot feed both pumps at 2,500 psi and full flow. It can at 2,500 psi and part flow. This shows the two holding rated pressure together. |
| **Note**   | Remsen gives no part-stroke current, so the ammeter sets the flow.                                                                                |
| **Accept** | Header steady between 2,450 and 2,550 psi. No hunting between the pumps. Total current 80 A or less.                                              |

1\. Start both with LV-2 open. Shut LV-2. If the total is over 75 A, stop.


… (the rest is in the original file)

## 26-0118\_Build\_and\_Test\_Plan.xlsx

[Open the file](output/26-0118_Build_and_Test_Plan.xlsx) · Excel workbook, 81 KB

**Sheet: Summary**

| Corsey Creek Bridge HPU-1, job 26-0118: build and test plan |   |
|---|---|
| To Marilyn Diaz from Logan Lee. Rev 0, Friday February 13, 2026. PO TBM-2291. |   |
| Where we stand |   |
| Ship date | Wednesday, April 29, 2026. One working day ahead of April 30. |
| You are spending | \$7,905 of your \$8,000. \$95 left. |
| Where it goes | Locust Point flushing \$6,400. One Saturday for both welders \$900. Diffuser, gaskets and filter element for the new fluid \$440. Gauge calibration \$165. |
| Depends on | Josiah approving three changes by March 6. None costs him money or time. |
| What I decided, and why |   |
| Flush with Locust Point, not our rig | The 2 in return line needs about 88 gpm at 120 F to be turbulent. FR-60 gives 60. It also still holds AW 32, against a 2 percent limit, and cannot start until the bay frees April 21. On our rig we would ship May 8. |
| Heavier wall on two pilot tubes | L-401 and L-402 are 0.049 in wall. Our procedure starts at 1/16 in, so 14 butt joints have nothing covering them. We have 0.065 in tube in stock. Josiah must approve. A new procedure would cost \$1,650. |
| Keep Dmitri qualified | His TIG qualification lapses February 28: every log entry since August 28 is MIG. He makes one logged TIG weld by February 18. He is the only one who can butt-weld the small tube. |
| Saturday March 28 | Josiah is away April 13 to 17 and will not waive. Without it, the hydrostatic test ends on April 10 with no spare day. Miss that and we ship about May 7, \$10,500 late. |
| Test one pump at a time | Both pumps at full power draw 122.4 A. The bay allows 80, and its cooling is a third short. Each pump runs four hours alone at full rating, then both together at 1,000 psi. Full power for both is shown at the bridge, on its 200 A feed. Josiah must approve. |
| Noise after 6:00 pm | Daytime background in the bay is 80 to 83 dBA and the limit is now 82. |
| No air freight for PV-1 | April 21 works. \$1,850 would take us over your limit for one more day of float. |
| What could still hurt us |   |
| PV-1 later than April 22 | Every working day after that is a late day at \$1,500. Selam gets written confirmation by March 4. Air freight can be bought until March 6. |
| A bad weld or a late part in March | Manifold (March 20) to hydrostatic test has one spare day. Welders stay free for repairs on April 2 and 6. |
| Josiah says no | Tube wall: I need your yes to \$1,650 by March 2. Endurance: \$11,400 for a generator and cooler, order by April 7. Either takes us over \$8,000. The case is on the Costs sheet. |
| Noise margin is 1 dB | Two pumps at Remsen's 78 dBA add to 81.0 against 82. A pump reading over 79 fails us. No spare time for a fix. |
| Costs I could not price | Lab samples, motor space heaters (Addendum 1 asks for them, our parts list does not show them), possibly a clean fill filter and tube fittings. Only \$95 is left for them, so expect me back if any is real. The bridge load valve comes later. |
| Dates that matter |   |
| February 17 | Orders go out: five drums of HE 46, diffuser, filter element. Locust Point booked. Gauge TG-11 sent for calibration. |
| March 20 | Manifold lands; the critical run starts. Both witness notices go to Josiah (last days March 24 and April 9). |
| April 8 and 9 | Hydrostatic test, Josiah here. April 10 is the only spare. |
| April 13 and 14 | Flush on our floor while he is away. No witness needed. |
| April 23 and 24 | Factory performance test, Josiah here, including Thursday evening. April 27 is the spare. |
| What I need from you |   |
| Today | Sign the letter to Josiah. The test procedure goes with it. It commits us to a short full-power run at the bridge inside the three man-days already sold. |
| By March 2 and March 6 | Be reachable. Those are the days the tube wall and PV-1 fallbacks expire. |
| Behind this page: Schedule, Orders and notices, Who does what, Calendar, Requirements, Weld plan, Weld list, Hydro tests, Flushing, Parts list, Costs, Numbers. |   |

**Sheet: Schedule**

| Dated sequence, February 16 to the truck |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Working days are Monday to Friday; plant closed Friday April 3. Dates are formulas: change a blue date in the table at the foot and the Start and Finish columns move. Dates written in notes do not. |   |   |   |   |   |   |   |   |   |   |
| Step | Op | Work | Who | Where | Days | Start | Finish | Starts after | Hold or witness | What to watch, and what releases the next step |
| S1 | 010 | Frame: cut, fit and weld. WPS-01-GM-3, GMAW. | Dmitri Owens | Fab | 5 | 2026-02-16 | 2026-02-20 | Steel is in stock |   | Continuous welds. Visual examination of all welds by Jonathan before blasting. |
| S2 |   | Dmitri makes and logs one GTAW weld on stainless tube or pipe (a practice joint is enough). | Dmitri Owens, Jonathan Weaver | Fab | 1 | 2026-02-18 | 2026-02-18 | Nothing | HOLD 1 | His last GTAW entry is Aug 28, 2025. The Feb 9, 2026 entry in the log is GMAW and does not count. Six months run out Saturday Feb 28. Jonathan signs the usage log. Hard stop Friday Feb 27. If missed: coupon, \$340, 5 working days. |
| S3 | 020 | Frame: blast to SP 6, two-coat epoxy. | Omar, paint shop | Paint | 3 | 2026-02-23 | 2026-02-25 | S1 |   |   |
| S4 |   | Frame: paint cure. |   | Paint | 5 | 2026-02-26 | 2026-03-04 | S3 |   | Do not load the frame before this is done. The fluid data sheet accepts epoxy only when fully cured. |
| S5 | 030 | Reservoir: shear, form and tack. | Omar, fab shop | Fab | 3 | 2026-02-23 | 2026-02-25 | Plate received |   | Jonathan measures plate: spec minimum is 3/16 in (0.1875). Nothing below that is accepted. |
| S6 | 040 | Reservoir: weld out, seams and fittings. WPS-08-GT-2, argon purge. | Keith Olson | Fab | 6 | 2026-02-26 | 2026-03-05 | S5 |   | Use WPS-08-GT-2 (1/16 to 0.308 in), not GT-1. GT-1 starts at exactly 3/16 in, so plate a hair thin would be outside it. Weld in the two suction nozzles. |
| S7 | 050 | Reservoir: 24 h leak fill, pickle, passivate, dry. | Omar, fab shop; Jonathan | Fab | 2 | 2026-03-06 | 2026-03-09 | S6; FKM cover gaskets made | HOLD 2 | Jonathan releases the tank: all welds looked at, 24 h with no leak. This is our own check. The witnessed 24 h fill with the suction lines on is steps S13 and S14. |
| S8 | 060 | Mount reservoir, pumps and motors on frame. | Omar, assembly | Assembly | 2 | 2026-03-19 | 2026-03-20 | S4, S7, pumps received |   | Frame and tank are ready a week before the pumps. Check the motors have 120 V space heaters (Addendum 1 item 4). |
| S9 | 070 | Pipe: fit and tack everything in place. L-401 and L-402 in 0.065 in wall tube. | Keith Olson, Dmitri Owens, assembly | Assembly | 5 | 2026-03-23 | 2026-03-27 | S8, manifold received | HOLD 3 | Do not cut L-401 or L-402 until Josiah has approved Request 1 in writing. Tack to the same procedure as the final weld. |
| S10 | 080 | Pipe: weld out 85 joints, 59.0 h, two welders. First shift is a Saturday. | Keith Olson, Dmitri Owens | Fab | 4 | 2026-03-28 | 2026-04-01 | S9 | HOLD 4 | Before the first arc Jonathan checks both log entries and the Weld list sheet. Stamp and date every joint the same day. Dmitri makes the L-401 and L-402 butts last. |
| S11 | 090 | Pipe: radiograph 24 butts, penetrant 42 sockets, visual all 85. | Outside crew; Jonathan | Fab | 2 | 2026-04-02 | 2026-04-06 | S10 | HOLD 5 | Welders stay free for repairs. Have rejects from Thursday repaired and re-shot on Monday. No pickling until Jonathan has every report. |
| S12 | 100 | Pipe: pickle, passivate, rinse, dry, cap. | Omar, fab shop | Fab | 1 | 2026-04-07 | 2026-04-07 | S11 accepted |   | ASTM A380. Hand-clean L-101, L-102 and L-601 at this step: they are not in the flush. |
| S13 | 110 | Refit pipe; remove or plug every item marked OUT on the Hydro tests sheet. From 1:00 pm: start the 24 h suction fill (HT-5), then HT-4 and HT-3. | Omar, assembly; Jonathan records | Assembly | 1 | 2026-04-08 | 2026-04-08 | S12; TG-11 back; water report in hand | WITNESS A | Josiah must be here from 1:00 pm. Jonathan walks the in/out list before water goes in. |
| S14 | 110 | HT-2 and HT-1 in the morning. Close the 24 h suction fill at 1:00 pm. Then drain. | Omar, assembly; Jonathan records | Assembly | 1 | 2026-04-09 | 2026-04-09 | S13 | WITNESS A | Josiah signs all five test sheets. Copies go to him the same day. |
| S15 |   | Blow pipe and tank dry with dry nitrogen; oil-mist the manifold bores. Set the flushing jumpers. Also the reserve day for the hydrostatic test. | Omar, assembly; Jonathan | Assembly | 1 | 2026-04-10 | 2026-04-10 | S14 | HOLD 6 | Last day Josiah can witness before April 20. Under a cup of water left anywhere takes the oil past 500 ppm (Numbers sheet), so dry until a cold mirror at every open end stays clear. |
| S16 |   | Flush to the Flushing sheet, ten runs. Locust Point trailer, their HE 46. | Locust Point; Omar sets jumpers; Jonathan reads and logs | Assembly | 2 | 2026-04-13 | 2026-04-14 | S15 |   | No witness needed (PO condition 5). Kayla is on 4471. Day 1 samples report Tuesday morning, so a run that fails can be repeated that day. |
| S17 | 130 | Final assembly: valves, elements, instruments, TD-1S, panel, wiring, point-to-point check. | Omar, assembly and panel shop | Assembly | 4 | 2026-04-15 | 2026-04-20 | S16; flush report that morning | HOLD 7 | Jonathan accepts the flush (17/15/12, two samples 30 minutes apart, every run) before any cap comes off. Until the report lands, work on panel and wiring only. Keep mineral oil and mineral grease out: lube seals with HE 46. |
| S18 | 140 | Move to Test Bay 2. Drain the bay load loop, fill it and the tank with HE 46 through a clean 3 micron filter. Send a bottle to the lab that afternoon for water and foreign fluid. Run the circulation loop overnight. Receive PV-1. | Kayla Tesfaye; Omar for the move; Selam chases PV-1 | Test Bay 2 | 1 | 2026-04-21 | 2026-04-21 | S17; 4471 out of the bay |   | Do not fill with rig FR-60: it has AW 32 in it. The load panel, cooler and hoses may hold oil from 4471; keep what is left under 5 gallons. |
| S19 | 140 | Start-up: fit PV-1, vent, check rotation, first settings, precharge accumulators (test procedure section 5). | Kayla Tesfaye; panel electrician | Test Bay 2 | 1 | 2026-04-22 | 2026-04-22 | S18; PV-1 received | HOLD 8 | Before pumps turn: fluid sample from the tank counts 17/15/12 or better (same-day count) and looks free of other oil. New drums come at 20/18/15, so they must be filtered. Lab result on Tuesday's bottle is in: water 500 ppm, foreign fluid 2 percent, or less. |
| S20 | 150 | Factory performance test, 26-0118-TP-01. Day 1 runs 7:30 am to about 7:45 pm; noise after 6:00 pm. Day 2 runs 7:30 am to about 4:00 pm. | Kayla Tesfaye; Jonathan signs | Test Bay 2 | 2 | 2026-04-23 | 2026-04-24 | S19; procedure approved | WITNESS B | Josiah must be here both days, including Thursday evening. Monday April 27 is the reserve day. |
| S21 | 160 | Post-test sample result in. Drain, cap and tag, release precharge, preserve, crate. Load the records. | Omar, assembly; Jonathan for records | Assembly | 2 | 2026-04-27 | 2026-04-28 | S20 signed | HOLD 9 | Do not close the crate until Jonathan has the lab result (17/15/12, water, foreign fluid) and the full records set is in it. |
| S22 |   | Carrier collects. Get a signed receipt with the date and time. | Selam Stevens; Omar loads | Dock | 1 | 2026-04-29 | 2026-04-29 | S21 |   | FCA our plant: the clock stops when Tilghman's carrier signs. |
| Float: one working day between the hydrostatic test and Josiah's absence (April 10), and one working day between the carrier and April 30. Yellow rows carry a hold: work stops until Jonathan signs. Pink rows are Buyer witness points: work stops until Josiah is present. |   |   |   |   |   |   |   |   |   |   |
|   |   | Fixed dates this plan is built on | Date (change here) | Source |   |   |   |   |   |   |
|   |   | Plant holiday | 2026-04-03 | Omar, operations sheet |   |   |   |   |   |   |
|   |   | Work starts | 2026-02-16 | Omar, Feb 10 |   |   |   |   |   |   |
|   |   | Reservoir plate due | 2026-02-20 | BOM item 1 |   |   |   |   |   |   |
|   |   | Pumps and motors due | 2026-03-18 | BOM items 7, 9 |   |   |   |   |   |   |
|   |   | Manifold HM-1 due | 2026-03-20 | BOM item 13 |   |   |   |   |   |   |
|   |   | Accumulators due | 2026-03-24 | BOM item 18 |   |   |   |   |   |   |
|   |   | Saturday weld shift | 2026-03-28 | Omar, Feb 10: \$900 for the two welders |   |   |   |   |   |   |
|   |   | Control panel CP-1 due | 2026-04-08 | BOM item 33 |   |   |   |   |   |   |
|   |   | Josiah away from | 2026-04-13 | J. Cook, Feb 9 |   |   |   |   |   |   |
|   |   | Josiah away through | 2026-04-17 | J. Cook, Feb 9 |   |   |   |   |   |   |
|   |   | Locust Point first day | 2026-04-13 | Selam, Feb 10: any two days from April 13 |   |   |   |   |   |   |
|   |   | Valve PV-1 due | 2026-04-21 | BOM item 15 |   |   |   |   |   |   |
|   |   | Test Bay 2 opens to us | 2026-04-21 | Kayla, bookings |   |   |   |   |   |   |
|   |   | Last day to hand over without penalty | 2026-04-30 | PO condition 2 |   |   |   |   |   |   |

**Sheet: Orders and notices**

| Dates to order, book, give notice or decide |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| "Last day" is worked back from the step that needs it. Act on the plan date; the last day has no slack in it. |   |   |   |   |   |   |
| No. | Action | Who | Plan date | Last day | Cost, \$ | Why this date |
| A1 | Sign and email the change letter with test procedure 26-0118-TP-01 to Josiah. | Marilyn signs; Logan sends | 2026-02-13 | 2026-02-13 | - | PO conditions 6 and 7. His 15 working days then end Friday March 6. |
| A2 | Change the open oil requisition from AW 32 to Verdemar HE 46 and order five drums. Store under cover. | Selam Stevens | 2026-02-17 | 2026-03-27 | - | 15 working days' lead, in the plant the day before the fill. Five drums (\$7,560) are already in the job cost under Change Order 1. |
| A3 | Order TD-1S return diffuser, 316L. | Selam Stevens | 2026-02-17 | 2026-03-16 | 285 | 20 working days' lead, needed at final assembly. |
| A4 | Order one K10-G glass-fiber element for FK-1. | Selam Stevens | 2026-02-17 | 2026-04-07 | 95 | 5 working days' lead, needed at final assembly. |
| A5 | Book Locust Point Fluid Services for April 13 and 14. Ask them to confirm in writing: trailer fluid certificate (HE 46 only, water under 500 ppm), flow meter certificate, relief settings on the Flushing sheet, two samples per run. | Selam Stevens | 2026-02-17 | 2026-03-13 | 6400 | Quote expires March 13. Their 10 working days' notice would otherwise allow March 27. Book now to hold the two days. |
| A6 | Send gauge TG-11 for calibration. | Kayla Tesfaye | 2026-02-17 | 2026-03-23 | 165 | It expires April 3, before the April 8 and 9 tests. It is the only gauge that suits 4,500 psi. 10 working days away. |
| A7 | Confirm with the supplier that both motors have 120 V space heaters, and that the 120 V circuit is in CP-1. | Selam Stevens; panel shop | 2026-02-17 | 2026-02-20 | - | Addendum 1 item 4. BOM Rev B does not mention them. Motors ship for March 18. |
| A8 | Ask Remsen to ship HM-1 with its proof-test cavity plugs left in. | Selam Stevens | 2026-02-17 | 2026-03-13 | - | We need cavity 1 plugged at 4,500 psi. |
| A9 | Dmitri's GTAW weld made and logged (step S2). | Dmitri Owens; Omar Williams; Jonathan Weaver | 2026-02-18 | 2026-02-27 | 0 | Six months from Aug 28, 2025 is Saturday February 28. |
| A10 | Issue BOM Rev C and weld list Rev B from this plan. Send Josiah the parts list with the fluid column (Parts list sheet). | Logan Lee | 2026-02-20 | 2026-03-06 | - | Spec 1.4 as amended by Addendum 2 item 2. |
| A11 | Check that the crib and catalog butt-weld fittings for L-401 and L-402 come in 0.065 in wall. Set aside 48 ft of 1/2 x 0.065 tube from the 140 ft in stock. | Omar Williams; Selam Stevens | 2026-02-20 | 2026-03-06 | - | Fittings are not itemized on the BOM. A 0.049 fitting on a 0.065 tube is a mismatch and brings the procedure gap back. |
| A12 | Get a price and turnaround for the two lab samples (cleanliness, water, foreign fluid): start-up and after the test. | Selam Stevens | 2026-02-20 | 2026-03-06 | - | Addendum 2 item 3. No price in hand. There is \$95 left under the \$8,000. |
| A13 | Make FKM clean-out gaskets. Scrap the Neoprene pair. | Omar Williams | 2026-02-25 | 2026-03-03 | 60 | 2 working days; needed for the reservoir fill. |
| A14 | Chase Josiah for an early answer on Request 1 (tube wall). If it is no, take the \$1,650 decision to Marilyn the same day. | Logan Lee; Marilyn decides | 2026-02-27 | 2026-03-02 | - | If it is no, or there is no answer, a new weld procedure (PQR, \$1,650, 20 working days) must be released March 2 to be ready March 30. That needs Marilyn: it takes us past \$8,000. |
| A15 | Get Aldmoor's written confirmation that PV-1 arrives by April 21. If they will not give it, take the air freight decision to Marilyn. | Selam Stevens; Marilyn decides | 2026-03-04 | 2026-03-06 | - | Air freight (\$1,850, lands April 14) must be accepted by March 6. Plan does not use it. If Aldmoor will not confirm, bring it to Marilyn that day. |
| A16 | Josiah's answers due on all three requests and the procedure. | Logan Lee | 2026-03-06 | 2026-03-06 | - | PO condition 6: 15 working days from February 13. |
| A17 | Tell Logan: (1) what oil is in load panel LV-2, the bay cooler and hoses, and how much stays in after draining; (2) which clean 3 micron transfer filter we will fill through; (3) IDs and calibration dates of the clamp meter, thermometer and low-range case drain catch. | Kayla Tesfaye | 2026-03-06 | 2026-04-01 | - | Not on sheet TB2-07. The 2 percent limit covers the bay loop as well as the unit. |
| A18 | Send Josiah the weld procedures and welder records, including Dmitri's updated log. | Jonathan Weaver | 2026-03-06 | 2026-03-20 | - | Spec 1.4 submittal, before pipe welding. |
| A28 | Find and price a load valve for 60 gpm at 2,500 psi, with hoses, to take to the bridge. | Kayla Tesfaye; Selam Stevens | 2026-03-06 | 2026-04-24 | - | The letter offers Josiah a short full-power run at the bridge. Cost falls at commissioning, after shipment, and is not priced yet. |
| A25 | Only if Josiah refuses Request 2: order the generator and cooler. | Marilyn Diaz decides | 2026-03-13 | 2026-04-07 | - | \$11,400 for the week, 10 working days' notice. See Costs sheet. Not in the plan. |
| A19 | Book the radiograph and penetrant crew for April 2 and April 6. | Jonathan Weaver | 2026-03-16 | 2026-03-26 | - | They want 5 working days. Already in the job cost. |
| A20 | Written notice to Josiah, hydrostatic test: April 8 from 1:00 pm and April 9, with April 10 in reserve. | Logan Lee | 2026-03-20 | 2026-03-24 | - | PO condition 5: at least 10 working days. Send when the pumps and manifold are in the building. |
| A21 | Written notice to Josiah, factory performance test: April 23 (into the evening) and 24, with April 27 in reserve. | Logan Lee | 2026-03-20 | 2026-04-09 | - | PO condition 5. Send with A20. He is away April 13 to 17. |
| A22 | Draw a sample of the test water and get the chloride result (50 ppm or less). | Jonathan Weaver | 2026-03-23 | 2026-04-07 | - | Spec 3.5b. Water for all five tests comes from the same tap. |
| A23 | Release the Saturday shift, March 28. | Logan Lee; Omar Williams | 2026-03-26 | 2026-03-27 | 900 | Tell Keith and Dmitri now that it is planned. Final go when tacking is on time. |
| A24 | Call off nitrogen: dry nitrogen for blowing down on April 9 and 10, precharge cylinders for April 22. | Selam Stevens | 2026-04-06 | 2026-04-07 | - | Ask for 2,640 psi cylinders. Two at 2,200 psi will not bring the second accumulator to 1,600 psi. |
| A29 | Email Josiah copies of records the day each is signed. Send the full set with the unit. | Jonathan Weaver | 2026-04-08 |   | - | PO condition 9. 10 percent of the price is held until records are accepted. |
| A26 | Give Tilghman's carrier the pickup date, Wednesday April 29, and the crate size and weight. Confirm again April 24. | Selam Stevens | 2026-04-13 | 2026-04-24 | - | Buyer's carrier. |
| A27 | Ask for Kayla's late evening on April 23 and tell second shift that bay doors stay shut. | Kayla Tesfaye; Omar Williams | 2026-04-21 | 2026-04-22 | 0 | A day's notice. No charge to the job. |

**Sheet: Who does what**

| Each person's list, in date order |   |   |   |   |   |
|---|---|---|---|---|---|
| Same rows as Schedule (S) and Orders and notices (A), sorted by name. Look up the number there for detail. |   |   |   |   |   |
| Omar Williams (shop, assembly, paint, panel) |   |   |   |   |   |
| No. | Start | Finish | Last day | Do this | Watch for |
| A7 | 2026-02-17 |   | 2026-02-20 | Confirm with the supplier that both motors have 120 V space heaters, and that the 120 V circuit is in CP-1. | Addendum 1 item 4. BOM Rev B does not mention them. Motors ship for March 18. |
| A9 | 2026-02-18 |   | 2026-02-27 | Dmitri's GTAW weld made and logged (step S2). | Six months from Aug 28, 2025 is Saturday February 28. |
| A11 | 2026-02-20 |   | 2026-03-06 | Check that the crib and catalog butt-weld fittings for L-401 and L-402 come in 0.065 in wall. Set aside 48 ft of 1/2 x 0.065 tube from the 140 ft in stock. | Fittings are not itemized on the BOM. A 0.049 fitting on a 0.065 tube is a mismatch and brings the procedure gap back. |
| S3 | 2026-02-23 | 2026-02-25 |   | Frame: blast to SP 6, two-coat epoxy. |   |
| S5 | 2026-02-23 | 2026-02-25 |   | Reservoir: shear, form and tack. | Jonathan measures plate: spec minimum is 3/16 in (0.1875). Nothing below that is accepted. |
| A13 | 2026-02-25 |   | 2026-03-03 | Make FKM clean-out gaskets. Scrap the Neoprene pair. | 2 working days; needed for the reservoir fill. |
| S7 | 2026-03-06 | 2026-03-09 |   | HOLD 2: Reservoir: 24 h leak fill, pickle, passivate, dry. | Jonathan releases the tank: all welds looked at, 24 h with no leak. This is our own check. The witnessed 24 h fill with the suction lines on is steps S13 and S14. |
| S8 | 2026-03-19 | 2026-03-20 |   | Mount reservoir, pumps and motors on frame. | Frame and tank are ready a week before the pumps. Check the motors have 120 V space heaters (Addendum 1 item 4). |
| S9 | 2026-03-23 | 2026-03-27 |   | HOLD 3: Pipe: fit and tack everything in place. L-401 and L-402 in 0.065 in wall tube. | Do not cut L-401 or L-402 until Josiah has approved Request 1 in writing. Tack to the same procedure as the final weld. |
| A23 | 2026-03-26 |   | 2026-03-27 | Release the Saturday shift, March 28. | Tell Keith and Dmitri now that it is planned. Final go when tacking is on time. |
| S12 | 2026-04-07 | 2026-04-07 |   | Pipe: pickle, passivate, rinse, dry, cap. | ASTM A380. Hand-clean L-101, L-102 and L-601 at this step: they are not in the flush. |
| S13 | 2026-04-08 | 2026-04-08 |   | WITNESS A: Refit pipe; remove or plug every item marked OUT on the Hydro tests sheet. From 1:00 pm: start the 24 h suction fill (HT-5), then HT-4 and HT-3. | Josiah must be here from 1:00 pm. Jonathan walks the in/out list before water goes in. |
| S14 | 2026-04-09 | 2026-04-09 |   | WITNESS A: HT-2 and HT-1 in the morning. Close the 24 h suction fill at 1:00 pm. Then drain. | Josiah signs all five test sheets. Copies go to him the same day. |
| S15 | 2026-04-10 | 2026-04-10 |   | HOLD 6: Blow pipe and tank dry with dry nitrogen; oil-mist the manifold bores. Set the flushing jumpers. Also the reserve day for the hydrostatic test. | Last day Josiah can witness before April 20. Under a cup of water left anywhere takes the oil past 500 ppm (Numbers sheet), so dry until a cold mirror at every open end stays clear. |
| S16 | 2026-04-13 | 2026-04-14 |   | Flush to the Flushing sheet, ten runs. Locust Point trailer, their HE 46. | No witness needed (PO condition 5). Kayla is on 4471. Day 1 samples report Tuesday morning, so a run that fails can be repeated that day. |
| S17 | 2026-04-15 | 2026-04-20 |   | HOLD 7: Final assembly: valves, elements, instruments, TD-1S, panel, wiring, point-to-point check. | Jonathan accepts the flush (17/15/12, two samples 30 minutes apart, every run) before any cap comes off. Until the report lands, work on panel and wiring only. Keep mineral oil and mineral grease out: lube seals with HE 46. |
| A27 | 2026-04-21 |   | 2026-04-22 | Ask for Kayla's late evening on April 23 and tell second shift that bay doors stay shut. | A day's notice. No charge to the job. |
| S18 | 2026-04-21 | 2026-04-21 |   | Move to Test Bay 2. Drain the bay load loop, fill it and the tank with HE 46 through a clean 3 micron filter. Send a bottle to the lab that afternoon for water and foreign fluid. Run the circulation loop overnight. Receive PV-1. | Do not fill with rig FR-60: it has AW 32 in it. The load panel, cooler and hoses may hold oil from 4471; keep what is left under 5 gallons. |
| S19 | 2026-04-22 | 2026-04-22 |   | HOLD 8: Start-up: fit PV-1, vent, check rotation, first settings, precharge accumulators (test procedure section 5). | Before pumps turn: fluid sample from the tank counts 17/15/12 or better (same-day count) and looks free of other oil. New drums come at 20/18/15, so they must be filtered. Lab result on Tuesday's bottle is in: water 500 ppm, foreign fluid 2 percent, or less. |
| S21 | 2026-04-27 | 2026-04-28 |   | HOLD 9: Post-test sample result in. Drain, cap and tag, release precharge, preserve, crate. Load the records. | Do not close the crate until Jonathan has the lab result (17/15/12, water, foreign fluid) and the full records set is in it. |
| S22 | 2026-04-29 | 2026-04-29 |   | Carrier collects. Get a signed receipt with the date and time. | FCA our plant: the clock stops when Tilghman's carrier signs. |
| Keith Olson, stamp 14 |   |   |   |   |   |
| No. | Start | Finish | Last day | Do this | Watch for |
| S6 | 2026-02-26 | 2026-03-05 |   | Reservoir: weld out, seams and fittings. WPS-08-GT-2, argon purge. | Use WPS-08-GT-2 (1/16 to 0.308 in), not GT-1. GT-1 starts at exactly 3/16 in, so plate a hair thin would be outside it. Weld in the two suction nozzles. |
| S9 | 2026-03-23 | 2026-03-27 |   | HOLD 3: Pipe: fit and tack everything in place. L-401 and L-402 in 0.065 in wall tube. | Do not cut L-401 or L-402 until Josiah has approved Request 1 in writing. Tack to the same procedure as the final weld. |
| S10 | 2026-03-28 | 2026-04-01 |   | HOLD 4: Pipe: weld out 85 joints, 59.0 h, two welders. First shift is a Saturday. | Before the first arc Jonathan checks both log entries and the Weld list sheet. Stamp and date every joint the same day. Dmitri makes the L-401 and L-402 butts last. |
| Dmitri Owens, stamp 22 |   |   |   |   |   |
| No. | Start | Finish | Last day | Do this | Watch for |
| S1 | 2026-02-16 | 2026-02-20 |   | Frame: cut, fit and weld. WPS-01-GM-3, GMAW. | Continuous welds. Visual examination of all welds by Jonathan before blasting. |
| A9 | 2026-02-18 |   | 2026-02-27 | Dmitri's GTAW weld made and logged (step S2). | Six months from Aug 28, 2025 is Saturday February 28. |
| S2 | 2026-02-18 | 2026-02-18 |   | HOLD 1: Dmitri makes and logs one GTAW weld on stainless tube or pipe (a practice joint is enough). | His last GTAW entry is Aug 28, 2025. The Feb 9, 2026 entry in the log is GMAW and does not count. Six months run out Saturday Feb 28. Jonathan signs the usage log. Hard stop Friday Feb 27. If missed: coupon, \$340, 5 working days. |
| S9 | 2026-03-23 | 2026-03-27 |   | HOLD 3: Pipe: fit and tack everything in place. L-401 and L-402 in 0.065 in wall tube. | Do not cut L-401 or L-402 until Josiah has approved Request 1 in writing. Tack to the same procedure as the final weld. |
| S10 | 2026-03-28 | 2026-04-01 |   | HOLD 4: Pipe: weld out 85 joints, 59.0 h, two welders. First shift is a Saturday. | Before the first arc Jonathan checks both log entries and the Weld list sheet. Stamp and date every joint the same day. Dmitri makes the L-401 and L-402 butts last. |
| Jonathan Weaver (QA: releases every hold) |   |   |   |   |   |
| No. | Start | Finish | Last day | Do this | Watch for |
| S1 | 2026-02-16 | 2026-02-20 |   | Frame: cut, fit and weld. WPS-01-GM-3, GMAW. | Continuous welds. Visual examination of all welds by Jonathan before blasting. |
| A9 | 2026-02-18 |   | 2026-02-27 | Dmitri's GTAW weld made and logged (step S2). | Six months from Aug 28, 2025 is Saturday February 28. |
| S2 | 2026-02-18 | 2026-02-18 |   | HOLD 1: Dmitri makes and logs one GTAW weld on stainless tube or pipe (a practice joint is enough). | His last GTAW entry is Aug 28, 2025. The Feb 9, 2026 entry in the log is GMAW and does not count. Six months run out Saturday Feb 28. Jonathan signs the usage log. Hard stop Friday Feb 27. If missed: coupon, \$340, 5 working days. |
| A18 | 2026-03-06 |   | 2026-03-20 | Send Josiah the weld procedures and welder records, including Dmitri's updated log. | Spec 1.4 submittal, before pipe welding. |
| S7 | 2026-03-06 | 2026-03-09 |   | HOLD 2: Reservoir: 24 h leak fill, pickle, passivate, dry. | Jonathan releases the tank: all welds looked at, 24 h with no leak. This is our own check. The witnessed 24 h fill with the suction lines on is steps S13 and S14. |
| A19 | 2026-03-16 |   | 2026-03-26 | Book the radiograph and penetrant crew for April 2 and April 6. | They want 5 working days. Already in the job cost. |
| A22 | 2026-03-23 |   | 2026-04-07 | Draw a sample of the test water and get the chloride result (50 ppm or less). | Spec 3.5b. Water for all five tests comes from the same tap. |
| S9 | 2026-03-23 | 2026-03-27 |   | HOLD 3: Pipe: fit and tack everything in place. L-401 and L-402 in 0.065 in wall tube. | Do not cut L-401 or L-402 until Josiah has approved Request 1 in writing. Tack to the same procedure as the final weld. |
| S10 | 2026-03-28 | 2026-04-01 |   | HOLD 4: Pipe: weld out 85 joints, 59.0 h, two welders. First shift is a Saturday. | Before the first arc Jonathan checks both log entries and the Weld list sheet. Stamp and date every joint the same day. Dmitri makes the L-401 and L-402 butts last. |
| S11 | 2026-04-02 | 2026-04-06 |   | HOLD 5: Pipe: radiograph 24 butts, penetrant 42 sockets, visual all 85. | Welders stay free for repairs. Have rejects from Thursday repaired and re-shot on Monday. No pickling until Jonathan has every report. |
| A29 | 2026-04-08 |   |   | Email Josiah copies of records the day each is signed. Send the full set with the unit. | PO condition 9. 10 percent of the price is held until records are accepted. |
| S13 | 2026-04-08 | 2026-04-08 |   | WITNESS A: Refit pipe; remove or plug every item marked OUT on the Hydro tests sheet. From 1:00 pm: start the 24 h suction fill (HT-5), then HT-4 and HT-3. | Josiah must be here from 1:00 pm. Jonathan walks the in/out list before water goes in. |
| S14 | 2026-04-09 | 2026-04-09 |   | WITNESS A: HT-2 and HT-1 in the morning. Close the 24 h suction fill at 1:00 pm. Then drain. | Josiah signs all five test sheets. Copies go to him the same day. |
| S15 | 2026-04-10 | 2026-04-10 |   | HOLD 6: Blow pipe and tank dry with dry nitrogen; oil-mist the manifold bores. Set the flushing jumpers. Also the reserve day for the hydrostatic test. | Last day Josiah can witness before April 20. Under a cup of water left anywhere takes the oil past 500 ppm (Numbers sheet), so dry until a cold mirror at every open end stays clear. |
| S16 | 2026-04-13 | 2026-04-14 |   | Flush to the Flushing sheet, ten runs. Locust Point trailer, their HE 46. | No witness needed (PO condition 5). Kayla is on 4471. Day 1 samples report Tuesday morning, so a run that fails can be repeated that day. |
| S17 | 2026-04-15 | 2026-04-20 |   | HOLD 7: Final assembly: valves, elements, instruments, TD-1S, panel, wiring, point-to-point check. | Jonathan accepts the flush (17/15/12, two samples 30 minutes apart, every run) before any cap comes off. Until the report lands, work on panel and wiring only. Keep mineral oil and mineral grease out: lube seals with HE 46. |
| S19 | 2026-04-22 | 2026-04-22 |   | HOLD 8: Start-up: fit PV-1, vent, check rotation, first settings, precharge accumulators (test procedure section 5). | Before pumps turn: fluid sample from the tank counts 17/15/12 or better (same-day count) and looks free of other oil. New drums come at 20/18/15, so they must be filtered. Lab result on Tuesday's bottle is in: water 500 ppm, foreign fluid 2 percent, or less. |
| S20 | 2026-04-23 | 2026-04-24 |   | WITNESS B: Factory performance test, 26-0118-TP-01. Day 1 runs 7:30 am to about 7:45 pm; noise after 6:00 pm. Day 2 runs 7:30 am to about 4:00 pm. | Josiah must be here both days, including Thursday evening. Monday April 27 is the reserve day. |
| S21 | 2026-04-27 | 2026-04-28 |   | HOLD 9: Post-test sample result in. Drain, cap and tag, release precharge, preserve, crate. Load the records. | Do not close the crate until Jonathan has the lab result (17/15/12, water, foreign fluid) and the full records set is in it. |
| Kayla Tesfaye (test bay) |   |   |   |   |   |
| No. | Start | Finish | Last day | Do this | Watch for |

… (38 more rows in the original file)

**Sheet: Calendar**

| Calendar view |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filled from the Schedule dates. Blue = work. Red = Josiah must be present. Light grey = weekend or holiday. Dark grey = Josiah away. Green = Test Bay 2 is ours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | February |   |   |   |   |   |   |   |   |   |   |   |   | March |
|   |   | 2026-02-16 | 2026-02-17 | 2026-02-18 | 2026-02-19 | 2026-02-20 | 2026-02-21 | 2026-02-22 | 2026-02-23 | 2026-02-24 | 2026-02-25 | 2026-02-26 | 2026-02-27 | 2026-02-28 | 2026-03-01 |
| S1 | Frame weld |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S2 | Dmitri logs a GTAW weld |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S3 | Frame blast and paint |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S4 | Paint cure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S5 | Reservoir form and tack |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S6 | Reservoir weld out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S7 | Reservoir leak fill, pickle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S8 | Mount tank, pumps, motors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S9 | Pipe fit and tack |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S10 | Pipe weld out (Sat Mar 28 first) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S11 | RT, PT, VT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S12 | Pickle and passivate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S13 | Hydro day 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S14 | Hydro day 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S15 | Dry out; reserve hydro day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S16 | Flush (Locust Point) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S17 | Final assembly |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S18 | Bay set-up and fill |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S19 | Start-up with PV-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S20 | Factory performance test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S21 | Drain, preserve, crate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S22 | Carrier |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Josiah away (April 13 to 17) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Test Bay 2 ours (from April 21) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Requirements**

| Requirements, where each comes from, how we meet it and how we prove it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A1 and A2 are the Specification addenda. Order of precedence: PO, then addenda (latest first), then Specification (PO condition 1). |   |   |   |   |   |   |
| No. | Requirement | Source | How we meet it | Proof and record | Who | Step |
| Delivery and contract |   |   |   |   |   |   |
| R1 | Crated and handed to Buyer's carrier at our plant by Thursday April 30, 2026. \$1,500 a day after that, up to \$21,840. | PO 2, 3 | Carrier booked for April 29. One working day in hand. | Carrier's signed and dated receipt | Selam | S22 |
| R2 | Written notice of hydrostatic and performance tests at least 10 working days ahead. Do not pass either without Josiah. | PO 5; J. Cook, Feb 9 (no waivers) | Both notices go March 20. Tests set for April 8 and 9 and April 23 and 24, clear of his absence. | Notice emails; his signature on test sheets | Logan | S13, S20 |
| R3 | Any departure approved in writing before the work, in one letter. | PO 6 | Three requests in the February 13 letter. L-401/L-402 tube is not cut until approved. | Signed approval | Logan | S9 |
| R4 | Performance test procedure approved, submitted with or before any request touching the tests. | PO 7; Spec 1.4 | 26-0118-TP-01 goes with the letter. | Approved copy | Logan | A1 |
| R5 | Submit weld procedures, welder records, hydrostatic sheets, flushing report, parts list with fluid compatibility. | Spec 1.4; A2 item 2 | Parts list February 20, weld records March 6, test records the day they are signed. | Transmittal emails | Jonathan, Logan | A10, A18 |
| R6 | Originals with the unit; copies by email the same day. Weld map with stamps, examination, hydrostatic, flushing, calibration, test sheets, as-built schematic. | PO 9; Spec 3.10 | Jonathan keeps one records file from day one. Crate stays open until it is complete. | Records checklist. 10 percent of \$228,040 (\$22,804) is held until accepted. | Jonathan | S21 |
| Product |   |   |   |   |   |   |
| R7 | Two pumps, 30 gpm each at 2,500 psi; pressure circuit designed for 3,000 psi. | Spec 2.1, 2.3 | Remsen APV-65, report TR-5518: 30.0 gpm at 2,500 psi. Flooded suction. | Delivery test, TP-01 Test 4 | Kayla | S20 |
| R8 | Motors 50 hp, 460 V, 1,770 rpm, TEFC, 1.15 SF, soft starters, with 120 V space heaters. | Spec 2.3; A1 item 4 | Heaters are not on BOM Rev B. Selam confirms with the supplier by February 20; panel shop adds the 120 V circuit. | Nameplate photo; heater check, TP-01 Test 1 | Selam | A7 |
| R9 | Reservoir 240 gal, 304L, 3/16 in minimum, seal welded, two clean-outs, baffle, return diffuser, no coating. | Spec 2.2 | Made here. Diffuser changed to 316L and gaskets to FKM for the new fluid. Plate measured on receipt. | Plate certificate and thickness check; leak fill record | Omar, Jonathan | S5 to S7 |
| R10 | Ductile iron manifold, PV-1 on ISO 4401-08, RV-1 at 2,900 psi. | Spec 2.4 | As BOM. | TP-01 Tests 2 and 3 | Kayla | S20 |
| R11 | Two 10 gal ASME stamped accumulators, dry nitrogen, 1,600 psi at 70 F. | Spec 2.5 | As BOM. Precharge corrected for bay temperature: about 1,576 psi at 62 F (Numbers sheet). | U-1 data reports; TP-01 Test 8 | Kayla | S19, S20 |
| R12 | Pressure, return and circulation filters with indicators. | Spec 2.6; A2 | FK-1 paper element changed to glass fiber. | TP-01 Test 5 | Kayla | S20 |
| R13 | Separate circulation loop; cooler 24,000 BTU/h at 140 F oil, 95 F air. | Spec 2.7 | Wendell AC-24, as BOM. | Maker's data sheet in records; runs through every endurance test | Selam | S20 |
| R14 | Pipe and tube sizes, walls and materials as Table 1. | Spec 2.8a | As Table 1, except 0.065 in wall on L-401 and L-402. Needs approval: Request 1. | Approved letter; as-built line list | Logan | S9 |
| R15 | All shop joints welded, butt or socket as the weld list. | Spec 2.8b | Joint types are not changed. | Weld map | Jonathan | S10 |
| R16 | Fluid: HEES synthetic ester VG 46, Verdemar HE 46. Not more than 2 percent other fluid in the unit or used in its piping. Water 500 ppm or less. | A2 item 1 (replaces Spec 2.9) | Flush with a trailer that has held only HE 46. FR-60 is not used. Pipe dried after hydro. Bay load loop drained. Fill through a clean filter. | Trailer fluid certificate; start-up and post-test lab results | Kayla, Jonathan | S15 to S20 |
| R17 | Every wetted part suits that fluid. | A2 item 2; HE 46 data sheet | Three parts changed (TD-1, GK-1, FK-1 element). NBR is fine to 175 F; the unit stops at 150 F. | Parts list sheet, fluid column | Logan | A10 |
| R18 | Header and return transducers, level and temperature switches. Stop both pumps on low-low level and at 150 F. | Spec 2.10 | As BOM and panel drawing. | TP-01 Test 5 | Kayla | S20 |
| Fabrication |   |   |   |   |   |   |
| R19 | Frame: carbon steel, continuous welds, SP 6 blast, two-coat epoxy. | Spec 3.1 | As operations 010 and 020, with full 5 day cure. | Visual and paint record | Omar | S1 to S4 |
| R20 | Stainless by GTAW with argon purge; procedures and welders qualified to ASME IX and in force the day of the weld, for that joint. | Spec 3.2 | Joint by joint on the Weld list sheet. Dmitri's GTAW renewed before February 28. Wall change closes the 0.049 in gap. | Updated log; procedure and welder records; weld map | Jonathan | S2, S10 |
| R21 | Visual examination of all welds. 100 percent radiography of butts in 3,000 psi lines. Penetrant on all sockets. | Spec 3.3; A1 item 1 | 85 visual, 24 radiograph (L-201 to L-206 and L-401), 42 penetrant. | Crew's reports by joint number | Jonathan | S11 |
| R22 | Pickle and passivate to ASTM A380 after welding and examination; rinse, dry, cap. | Spec 3.4 | Step S12, only after all reports are accepted. | Process sheet | Omar | S12 |
| Hydrostatic test |   |   |   |   |   |   |
| R23 | All Table 1 piping except suction at 1.5 x design pressure, at least 30 min after steady. No leak, no pressure loss. | Spec 3.5a | Four circuits: 4,500, 300, 225 and 112.5 psi. Gauges chosen for each; set a little high so gauge error cannot leave us short. | Test sheets HT-1 to HT-4, chart for HT-1; Josiah signs | Omar, Jonathan | S13, S14 |
| R24 | Potable water, 50 ppm chloride or less. | Spec 3.5b | Sample March 23. Cart tank flushed clean first. | Lab result attached to test sheets | Jonathan | A22 |
| R25 | Suction lines with the reservoir: fill to top of covers, 24 h. | Spec 3.5c | HT-5, 1:00 pm April 8 to 1:00 pm April 9, inside Josiah's visit. | Test sheet HT-5 | Omar, Jonathan | S13, S14 |
| R26 | Protect equipment not suited to the test pressure. | Spec 3.5d | Item by item list on the Hydro tests sheet. | Signed in/out checklist | Jonathan | S13 |
| Flushing |   |   |   |   |   |   |
| R27 | Flush all Table 1 piping except suction and gauge lines, with the specified fluid. Those two by hand. | Spec 3.6a; A2 | Ten runs on the Flushing sheet. L-101, L-102, L-601 hand-cleaned at S12. | Flushing report; hand-clean sign-off | Omar, Jonathan | S12, S16 |
| R28 | Turbulent: Reynolds number 4,000 or more in every line. | Spec 3.6b | Flow set line by line. L-301 governs: it needs about 88 gpm at 120 F. Our rig stops at 60. | Flow and temperature log, each run | Jonathan | S16 |
| R29 | Fluid 100 to 120 F during flushing. | Spec 3.6c | Held at 114 to 119 F. No deviation needed. | Same log | Jonathan | S16 |
| R30 | Two samples 30 min apart, both 17/15/12. | Spec 3.6d; A1 item 2 | Two samples each run. Report next morning. | Locust Point lab report. No witness needed (PO 5). | Jonathan | S16, S17 |
| R31 | Fit valves, elements and instruments after the flush is accepted. Keep openings capped. | Spec 3.7 | RV-1, PV-1, elements, PT, PG and LS wait for Hold 7. Check valves and SV-1 blocks are built into the lines as fittings and stay in; we read 3.7 as not covering them. | Hold 7 signature | Omar | S17 |
| Factory performance test (TP-01) |   |   |   |   |   |   |
| R32 | Compensators 2,500 psi, plus or minus 50, each pump. | Spec 3.8a | Set and proved last, so nothing disturbs the final setting. | Test 11 | Kayla | S20 |
| R33 | Each pump 28.5 gpm or more at 2,500 psi. | Spec 3.8b | One pump at a time: 65.1 A, under the 80 A bay limit. | Test 4 | Kayla | S20 |
| R34 | RV-1 2,900 psi, plus or minus 50, proved by flow through it. | Spec 3.8c | One pump, compensator raised for the test, full flow over RV-1: 72.5 A. | Test 3 | Kayla | S20 |
| R35 | PV-1 shifts both ways; ramp 3 to 5 s each way. | Spec 3.8d | Crossover hose at the bulkhead. | Test 2 | Kayla | S20 |
| R36 | No measurable precharge loss in 12 h. | Spec 3.8e | 7:30 pm April 23 to 7:30 am April 24, corrected for temperature. | Test 8 | Kayla | S20 |
| R37 | Low level warning, low-low stop, 140 F warning, 150 F stop, each filter indicator. | Spec 3.8f | LS-1 tested in a pail of heated HE 46 with both pumps unloaded. | Test 5 | Kayla | S20 |
| R38 | 82 dBA or less at 3 ft, four sides, both pumps at rated pressure. | Spec 3.8g; A1 item 3 | Bay cannot run both at rated pressure and flow. Each alone, added by the decibel sum, after 6:00 pm. Needs approval: Request 3. Expected 81.0 dBA. | Test 7, then bridge check | Kayla | S20 |
| R39 | Both pumps at rated flow and pressure, 4 continuous hours; oil steady below 140 F; no leaks, alarms or rising case drain. | Spec 3.8h | 122.4 A needed, 80 A available. Each pump 4 h alone at full rating, both together 1 h at 1,000 psi, and full power at the bridge. Needs approval: Request 2. | Tests 6, 9, 10, 12, then bridge check | Kayla | S20 |
| R40 | Sample after endurance: 17/15/12. Report water and foreign fluid. | Spec 3.8i; A1 item 2; A2 item 3 | Two bottles, one lab, next-morning result. | Test 13 and lab report | Kayla | S20, S21 |
| Shipment and after |   |   |   |   |   |   |
| R41 | Drain, cap and tag, release precharge, crate for 90 days outdoors. | Spec 3.9 | Drain to clean HE 46 drums. Desiccant in crate. | Shipping checklist | Omar | S21 |
| R42 | Three man-days of commissioning help at the bridge, feeds live, 200 A. | PO line 4 | The both-pumps checks in Requests 2 and 3 are done in this visit. | TP-01 Annex A | Kayla | After shipment |
| Yellow rows depend on Josiah's written approval. |   |   |   |   |   |   |

**Sheet: Weld plan**

| Who welds which joints, and why they are allowed to |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limits from ASME Section IX. Joint-by-joint assignment is on the next sheet. |   |   |   |   |   |   |   |
| 1. What each weld procedure covers (QW-451) |   |   |   |   |   |   |   |
| Procedure | Process | Coupon wall, in | Groove min, in | Groove max, in | Fillets |   | Use here |
| WPS-01-GM-3 | GMAW | 0.375 | 0.0625 | 0.75 | All sizes |   | Frame |
| WPS-08-GT-1 | GTAW | 0.5 | 0.1875 | 1 | All sizes |   | Not used on this job: its floor is exactly the reservoir plate thickness |
| WPS-08-GT-2 | GTAW | 0.154 | 0.0625 | 0.308 | All sizes |   | Reservoir and all pipe and tube |
| Rule: coupon 1/16 to 3/8 in covers 1/16 in to 2T. Coupon over 3/8 and under 3/4 in covers 3/16 in to 2T. Groove coupons cover fillets (so sockets) in any thickness and diameter. The gap: L-401 and L-402 are 0.049 in wall in Table 1, under the 1/16 in (0.0625) floor. Their 14 butt joints have no … |   |   |   |   |   |   |   |
| 2. What each welder covers (QW-452) |   |   |   |   |   |   |   |
| Welder | Stamp | Coupon OD, in | Coupon weld, in | Groove min OD, in | Groove max weld, in | Last GTAW in log | In force |
| Keith Olson, GTAW | 14 | 2.375 | 0.218 | 1 | 0.436 | 2026-02-06 | To Aug 6, 2026 on this entry; renewed each time he welds |
| Dmitri Owens, GTAW | 22 | 0.5 | 0.065 | 0.5 | 0.13 | 2025-08-28 | Lapses Feb 28, 2026 unless he makes a GTAW weld first (step S2) |
| Six months from last GTAW entry |   |   |   |   |   | 2026-02-28 | Dmitri. Welding GMAW on frames does not extend GTAW (QW-322). |
| Rules: coupon OD under 1 in covers that OD and up; 1 to 2-7/8 in covers 1 in OD and up. Weld thickness up to twice the coupon. Passing a groove test also covers fillets in any size. So only Keith can butt-weld walls over 0.130 in, and only Dmitri can butt-weld tube under 1 in OD. Either can make … |   |   |   |   |   |   |   |
| 3. Assignment and hours |   |   |   |   |   |   |   |
| Lines | Welder | Butts | Sockets | Hours | Radiographs | Penetrant | Reason |
| L-101 | Keith Olson | 1 | 0 | 1 | 0 | 0 | Wall 0.120: either could; kept with the heavy pipe |
| L-102 | Keith Olson | 1 | 0 | 1 | 0 | 0 | As L-101 |
| L-201 | Keith Olson | 3 | 0 | 3 | 3 | 0 | Wall 0.250 in or more: Keith only |
| L-202 | Keith Olson | 3 | 0 | 3 | 3 | 0 | Wall 0.250 in or more: Keith only |
| L-203 | Keith Olson | 3 | 0 | 3.9 | 3 | 0 | Wall 0.250 in or more: Keith only |
| L-204 | Keith Olson | 2 | 0 | 2 | 2 | 0 | Wall 0.250 in or more: Keith only |
| L-205 | Keith Olson | 2 | 0 | 2.2 | 2 | 0 | Wall 0.250 in or more: Keith only |
| L-206 | Keith Olson | 2 | 0 | 2.2 | 2 | 0 | Wall 0.250 in or more: Keith only |
| L-301 | Keith Olson | 3 | 0 | 3.6 | 0 | 0 | Wall 0.154 in: over Dmitri's 0.130 |
| L-401 | Dmitri Owens | 9 | 8 | 10.3 | 9 | 8 | Butts are 1/2 in OD: Dmitri only. Wall 0.065 if Request 1 is approved |
| L-402 | Dmitri Owens | 5 | 6 | 6.5 | 0 | 6 | As L-401 |
| L-403 | Dmitri Owens | 3 | 5 | 4.6 | 0 | 5 | Butts are 3/4 in OD: Dmitri only |
| L-404 | Dmitri Owens | 3 | 5 | 4.6 | 0 | 5 | As L-403 |
| L-501 | Dmitri Owens | 3 | 0 | 2.1 | 0 | 0 | 1 in OD, 0.065 in: either could; given to Dmitri to level the hours |
| L-601 | Keith Olson | 0 | 18 | 9 | 0 | 18 | All sockets: either could; given to Keith. If Keith runs late, move some to Dmitri. |
| All lines |   | 43 | 42 | 59 | 24 | 42 | 85 joints |
| Keith |   | 20 | 18 | 30.9 |   |   | Shifts at 8.0 h: 3.86 |
| Dmitri |   | 23 | 24 | 28.1 |   |   | Shifts at 8.0 h: 3.51 |
| Shifts to book |   |   |   | 4 |   |   | Sat March 28, Mon 30, Tue 31, Wed April 1 |
| 4. Closing the 0.049 in gap: options |   |   |   |   |   |   |   |
| Option | Cost, \$ | Time | Approval |   |   |   | Verdict |
| Use 1/2 x 0.065 in tube on L-401, L-402 | 0 | None: 140 ft in stock, 48 ft needed | Yes, clause 2.8a |   |   |   | Chosen. Same tube as L-601. Bore 0.370 for 0.402 in. Wall stress at 4,500 psi falls from 23.0 to 17.3 ksi against 25 ksi yield. |
| New PQR on 0.049 in tube | 1650 | 20 working days | None |   |   |   | Works, but takes the job past \$8,000. Fallback if Josiah says no, released by March 2. |
| Change the 14 butts to sockets | 0 | Redraw | Yes, clause 2.8b |   |   |   | Needs approval too, and leaves more crevices in the pilot lines. |
| 5. Frame and reservoir (separate weld lists) |   |   |   |   |   |   |   |
| Frame: Dmitri, GMAW, WPS-01-GM-3. His GMAW test (3/8 in plate, May 18, 2023) and log (Feb 9, 2026) are in force. Reservoir: Keith, GTAW, WPS-08-GT-2. His pipe coupon covers plate; weld limit 0.436 in against 3/16 in plate. |   |   |   |   |   |   |   |

**Sheet: Weld list**

| Weld list with welder, procedure and examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Checks in columns I to L are live formulas against the limits on the Weld plan sheet. L-401 and L-402 walls shown at 0.065 in, subject to Request 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | Line | Type | Size | OD, in | Wall, in | Where | Hours | Welder stamp | Procedure | Procedure covers it | Welder covers it | Examine (all get visual) | Stamp as welded | Date welded |
| W-001 | L-101 | BW | 3 in NPS Sch 10S | 3.5 | 0.12 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-002 | L-102 | BW | 3 in NPS Sch 10S | 3.5 | 0.12 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-003 | L-201 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-004 | L-201 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-005 | L-201 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-006 | L-202 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-007 | L-202 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Flange neck | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-008 | L-202 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-009 | L-203 | BW | 1-1/2 in NPS Sch 160 | 1.9 | 0.281 | Pipe, elbow, tee | 1.3 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-010 | L-203 | BW | 1-1/2 in NPS Sch 160 | 1.9 | 0.281 | Pipe, elbow, tee | 1.3 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-011 | L-203 | BW | 1-1/2 in NPS Sch 160 | 1.9 | 0.281 | Pipe, elbow, tee | 1.3 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-012 | L-204 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-013 | L-204 | BW | 1 in NPS Sch 160 | 1.315 | 0.25 | Pipe, elbow, tee | 1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-014 | L-205 | BW | 1-1/4 in NPS Sch 160 | 1.66 | 0.25 | Flange neck | 1.1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-015 | L-205 | BW | 1-1/4 in NPS Sch 160 | 1.66 | 0.25 | Pipe, elbow, tee | 1.1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-016 | L-206 | BW | 1-1/4 in NPS Sch 160 | 1.66 | 0.25 | Pipe, elbow, tee | 1.1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-017 | L-206 | BW | 1-1/4 in NPS Sch 160 | 1.66 | 0.25 | Pipe, elbow, tee | 1.1 | 14 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-018 | L-301 | BW | 2 in NPS Sch 40 | 2.375 | 0.154 | Pipe, elbow, tee | 1.2 | 14 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-019 | L-301 | BW | 2 in NPS Sch 40 | 2.375 | 0.154 | Pipe, elbow, tee | 1.2 | 14 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-020 | L-301 | BW | 2 in NPS Sch 40 | 2.375 | 0.154 | Pipe, elbow, tee | 1.2 | 14 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-021 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Socket adapter | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-022 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-023 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-024 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-025 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-026 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-027 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-028 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Flange neck | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-029 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-030 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-031 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-032 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-033 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-034 | L-401 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-035 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Flange neck | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-036 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-037 | L-401 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | RT |   |   |
| W-038 | L-402 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-039 | L-402 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-040 | L-402 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-041 | L-402 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-042 | L-402 | BW | 1/2 in OD tube | 0.5 | 0.065 | Flange neck | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-043 | L-402 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-044 | L-402 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-045 | L-402 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-046 | L-402 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-047 | L-402 | SW | 1/2 in OD tube | 0.5 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-048 | L-402 | BW | 1/2 in OD tube | 0.5 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-049 | L-403 | SW | 3/4 in OD tube | 0.75 | 0.065 | Socket adapter | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-050 | L-403 | SW | 3/4 in OD tube | 0.75 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-051 | L-403 | SW | 3/4 in OD tube | 0.75 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-052 | L-403 | BW | 3/4 in OD tube | 0.75 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-053 | L-403 | SW | 3/4 in OD tube | 0.75 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-054 | L-403 | SW | 3/4 in OD tube | 0.75 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |
| W-055 | L-403 | BW | 3/4 in OD tube | 0.75 | 0.065 | Pipe, elbow, tee | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-056 | L-403 | BW | 3/4 in OD tube | 0.75 | 0.065 | Flange neck | 0.7 | 22 | WPS-08-GT-2 | Yes | Yes | VT only |   |   |
| W-057 | L-404 | SW | 3/4 in OD tube | 0.75 | 0.065 | Tube to socket | 0.5 | 22 | WPS-08-GT-2 | Yes | Yes | PT |   |   |

… (29 more rows in the original file)

**Sheet: Hydro tests**

| Hydrostatic tests: settings, and what is in or out |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Spec 3.5. Witness A: Josiah present. Assembly area, cart HC-3, potable water with 50 ppm chloride or less. April 8 and 9, April 10 in reserve. |   |   |   |   |   |   |   |   |   |
| 1. Settings |   |   |   |   |   |   |   |   |   |
| Test | Lines | Design, psi | Test (1.5 x), psi | Hold between, psi | Gauge | Gauge range, psi | Range / test (want 1.5 to 4) | Gauge error, psi | Notes |
| HT-1 | L-201, L-202, L-203, L-204, L-205, L-206, L-401, L-601 | 3000 | 4500 | 4,550 to 4,650 | TG-11 | 10000 | 2.2222 | 50 | Chart recorder CR-01 on the cart side. TG-07 (5,000) is only 1.1 x: do not use it. |
| HT-2 | L-301 | 200 | 300 | 303 to 315 | TG-04 | 600 | 2 | 3 | CR-01 cannot resolve tests 2 to 4 (1 percent is 100 psi). Write readings every 5 min. |
| HT-3 | L-501 | 150 | 225 | 228 to 240 | TG-04 | 600 | 2.6667 | 3 |   |
| HT-4 | L-402, L-403, L-404 | 75 | 112.5 | 114 to 120 | TG-02 | 200 | 1.7778 | 1 | Lines disconnected at both ends and jumpered into one string. |
| HT-5 | L-101, L-102 with reservoir | Vented | Full to top of covers | 24 h | Eye and level mark |   |   |   | Start 1:00 pm April 8, end 1:00 pm April 9. No drop, no wet joint. This is the spec 3.5c test. |
| Hold: at least 30 minutes after the pressure has steadied. No leak and no pressure loss. The band starts above 1.5 x by the gauge error, so the true pressure is never under 1.5 x. Gauge range rule (1.5 to 4 times test pressure) is taken from ASME VIII UG-102 as our shop rule. Water cools or warms … |   |   |   |   |   |   |   |   |   |
| 2. In or out, item by item |   |   |   |   |   |   |   |   |   |
| Item | Where | Max working, psi | Proof or limit, psi | Test pressure, psi | In or out | Enough? | Test | Put in its place | Why |
| Pumps P-1A, P-1B | Outlets, L-201/L-202 | 4000 | 4000 | 4500 | OUT | No | HT-1 | Cart connects to pump end of H-1A, H-1B | 4,000 psi is an intermittent maximum. |
| Hoses H-1A, H-1B | L-201, L-202 | 4000 | 8000 | 4500 | IN | Yes | HT-1 |   | Over working pressure but well inside the maker's 8,000 psi proof. |
| Check valves CV-1A, CV-1B | L-201/L-203 | 5000 | 7500 | 4500 | IN | Yes | HT-1 |   | Pressurize from the pump side so both sides see pressure. |
| FP-1 housing | L-203 | 5000 | 7500 | 4500 | IN | Yes | HT-1 | Element left out | Element goes in after the flush. |
| Manifold HM-1 | P, A, B passages | 5000 | 7500 | 4500 | IN | Yes | HT-1 | Maker's plugs stay in the cavities |   |
| Relief RV-1 | HM-1 cavity 1 | Opens at setting | 3500 | 4500 | OUT | No | HT-1 | Cavity plug | It would open at or below 3,500 psi. |
| Valve PV-1 | HM-1 top face | 5000 | 5000 | 4500 | OUT | Yes | HT-1 | BP-08: P, A and B joined, T blanked | Not here until April 21. T port is only good for 1,000 psi. |
| Plate BP-08 | HM-1 top face | 6000 | 6000 | 4500 | IN | Yes | HT-1 |   | Check it is bare steel, not zinc plated. |
| SV-1A, SV-1B blocks | L-204 | 5000 | 7500 | 4500 | IN | Yes | HT-1 | Open, outlets plugged |   |
| Accumulators ACC-1A, 1B | L-204 | 3000 | 3900 | 4500 | OUT | No | HT-1 | Plugs at SV-1 outlets | MAWP 3,000 psi. Stamped vessels, already tested by the maker. |
| Transducer PT-1 | L-601 | 3000 | 4000 | 4500 | OUT | No | HT-1 | Plug |   |
| Gauges PG-1 to PG-4 | L-601 | 3000 | 3000 | 4500 | OUT | No | HT-1 | Plugs; TG-11 at one port | Dial ends at 3,000 psi. |
| Port and flange O-rings | All | 5000 | 5000 | 4500 | IN | Yes | HT-1 |   |   |
| FR-1 return filter | L-301 | 200 | 250 | 300 | OUT | No | HT-2 | Spool | Housing limit 250 psi. |
| Transducer PT-2 | L-301 | 300 | 450 | 300 | OUT | Yes | HT-2 | Plug; TG-04 here | It would survive, but instruments go in after the flush (Spec 3.7). |
| Diffuser TD-1S, tank | L-301 end | Vented | Vented | 300 | OUT | - | HT-2 | Blind flange at tank nozzle |   |
| Pump P-2 | L-501 | 250 | 250 | 225 | OUT | Yes | HT-3 | Plug at outlet; inlet side capped | Outlet would stand it. Inlet and shaft seal are good for 30 psi only. |
| FK-1 filter | L-501 | 150 | 200 | 225 | OUT | No | HT-3 | Jumper |   |
| HX-1 cooler | L-501 | 150 | 200 | 225 | OUT | No | HT-3 | Jumper | Maker leak tested at 200 psi. |
| Pump cases | L-403, L-404 | 50 | 50 | 112.5 | OUT | No | HT-4 | Plugs at case ports | Shaft seal limit 50 psi. |
| PV-1 drain port | L-402 | - | - | 112.5 | OUT | - | HT-4 | Line disconnected |   |
| LS-1, BR-1, strainers | Tank | Vented | Vented | Head only | OUT | - | HT-5 | Plugs | Keep water out of breather and switch. |
| FKM cover gaskets | Tank | Vented | Vented | Head only | IN | - | HT-5 |   | The real gaskets, tested in place. |
| "Enough?" compares the maker's proof or limit with the test pressure. Three items say Yes but are still OUT: PV-1 (not delivered, T port 1,000 psi), PT-2 (instrument) and P-2 (30 psi seal). Reservoir itself sees only HT-5. |   |   |   |   |   |   |   |   |   |
| 3. Running order |   |   |   |   |   |   |   |   |   |
| •  April 8 morning: Omar refits pipe. Jonathan checks every OUT item against section 2 and signs. Blank the pump ends of L-101 and L-102. Flush the HC-3 tank and hoses clean: no oil film. |   |   |   |   |   |   |   |   |   |
| •  April 8, 1:00 pm, Josiah present: fill reservoir to the top of the covers, mark the level, start HT-5. |   |   |   |   |   |   |   |   |   |
| •  April 8, about 2:00 pm: HT-4 (114 to 120 psi), then HT-3 (228 to 240 psi). |   |   |   |   |   |   |   |   |   |
| •  April 8, after Josiah signs HT-4: our own extra check on L-402 alone, 600 psi for 10 minutes on TG-09 (0 to 1,000 psi). The flush pushes about 360 psi through this small line, so we want it proved above the trailer relief first. Tube is good for over 4,000 psi; nothing else is connected. |   |   |   |   |   |   |   |   |   |
| •  April 9, 8:00 am: HT-2 (303 to 315 psi). Then HT-1: cart teed to both H-1 hose ends, vent at the bulkhead and the gauge lines until no air. Raise in steps to 2,250, 3,400 and 4,550 psi. Limit the cart air so it stalls below 4,700 psi. Read TG-11 on the header side and CR-01 on the cart side. |   |   |   |   |   |   |   |   |   |
| •  After HT-1: release the header from the bulkhead vent first. The check valves trap pressure there; zero at the cart does not mean zero in the header. |   |   |   |   |   |   |   |   |   |
| •  April 9, 1:00 pm: close HT-5. Drain all. Start drying at once; the manifold is ductile iron and will rust. |   |   |   |   |   |   |   |   |   |
| •  A leak at a weld: drain, repair by the same welder, repeat the examination and the pickle on that joint, and repeat the test. Use April 10. |   |   |   |   |   |   |   |   |   |
| 4. Wall stress at test pressure (P x OD / 2t), against 25,000 psi yield for 304L and 316L |   |   |   |   |   |   |   |   |   |
| Line | Size | OD, in | Wall, in | Test, psi | Stress, psi | Percent of yield |   |   |   |
| L-201, 202, 204 | 1 in Sch 160 | 1.315 | 0.25 | 4500 | 11835 | 0.4734 |   |   |   |
| L-203 | 1-1/2 in Sch 160 | 1.9 | 0.281 | 4500 | 15213.5 | 0.6085 |   |   |   |
| L-205, 206 | 1-1/4 in Sch 160 | 1.66 | 0.25 | 4500 | 14940 | 0.5976 |   |   |   |
| L-401, Table 1 | 1/2 x 0.049 | 0.5 | 0.049 | 4500 | 22959.2 | 0.9184 |   |   |   |
| L-401, proposed | 1/2 x 0.065 | 0.5 | 0.065 | 4500 | 17307.7 | 0.6923 |   |   |   |
| L-601 | 1/2 x 0.065 | 0.5 | 0.065 | 4500 | 17307.7 | 0.6923 |   |   |   |

**Sheet: Flushing**

| Flushing settings, line by line |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spec 3.6 with Addendum 1 (17/15/12) and Addendum 2 (HE 46). Locust Point trailer on our assembly floor, April 13 and 14. No witness. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Fluid and limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Viscosity at 104 F, cSt |   |   | 46 | From Verdemar data sheet |   |   |   |   |   |   |   |   |   |
| Viscosity at 212 F, cSt |   |   | 9.3 | From Verdemar data sheet |   |   |   |   |   |   |   |   |   |
| Slope B (ASTM D341) |   |   | 2.9231 | loglog(v+0.7) = A - B log(T, K) |   |   |   |   |   |   |   |   |   |
| Constant A |   |   | 7.5179 |   |   |   |   |   |   |   |   |   |   |
| Coldest running temp, F |   |   | 114 | Shop limit. Spec window is 100 to 120 F |   |   |   |   |   |   |   |   |   |
| Target temp, F |   |   | 117 | Stop at 119 F so control swing stays under 120 |   |   |   |   |   |   |   |   |   |
| Viscosity at coldest, cSt |   |   | 37.8191 |   |   |   |   |   |   |   |   |   |   |
| Viscosity at target, cSt |   |   | 35.7488 |   |   |   |   |   |   |   |   |   |   |
| Viscosity at 120 F, cSt |   |   | 33.8283 |   |   |   |   |   |   |   |   |   |   |
| Reynolds number = 3,162 x gpm / (inside diameter in inches x viscosity in cSt). Flow needed = 4,000 x diameter x viscosity / 3,162. Pressure drop = (0.316 / Re^0.25 x L/D + K) x velocity head, K being an allowance for bends and fittings; it is an estimate for setting the trailer relief. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Settings by line |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Run | Inside dia., in | Length, ft | Flow needed at coldest, gpm | SET FLOW, gpm | Re at coldest | Re 4,000 or more? | Passes down to, F | Velocity, ft/s | K allowed | Pressure drop, psi (120 F) | FR-60 at 60 gpm, 120 F: Re | Notes |
| L-201 | 1 | 0.815 | 5 | 38.9912 | 70 | 7181.11 | Yes | 85.9126 | 43.0502 | 2.7 | 57.934 | 6881.37 |   |
| L-202 | 2 | 0.815 | 5 | 38.9912 | 70 | 7181.11 | Yes | 85.9126 | 43.0502 | 2.7 | 57.934 | 6881.37 |   |
| L-203 | 1 and 2 | 1.338 | 6 | 64.0126 | 70 | 4374.14 | Yes | 109.352 | 15.9727 | 3.5 | 8.5562 | 4191.57 | Flow enters from each pump side in turn, so both legs see 70 gpm |
| L-204 | 4A, 4B | 0.815 | 3 | 38.9912 | 45 | 4616.43 | Yes | 106.617 | 27.6751 | 2.7 | 20.1781 | 6881.37 | To SV-1A outlet, then SV-1B outlet |
| L-205 | 1 and 2 | 1.16 | 7 | 55.4967 | 70 | 5045.35 | Yes | 102.215 | 21.2507 | 2.7 | 14.6169 | 4834.76 |   |
| L-206 | 3 | 1.16 | 7 | 55.4967 | 110 | 7928.4 | Yes | 81.6511 | 33.394 | 2.7 | 34.188 | 4834.76 |   |
| L-301 | 3 | 2.067 | 8 | 98.8893 | 110 | 4449.42 | Yes | 108.481 | 10.5173 | 3.5 | 3.518 | 2713.27 | Governs the job |
| L-401 | 5 | 0.37 | 14 | 17.7015 | 18 | 4067.45 | Yes | 113.12 | 53.7107 | 8 | 445.373 | 15157.6 | Bore with 0.065 in wall |
| L-402 | 6 | 0.37 | 12 | 17.7015 | 18 | 4067.45 | Yes | 113.12 | 53.7107 | 5.5 | 358.02 | 15157.6 | On its own, both ends open. Not in series with L-401 |
| L-403 | 7 | 0.62 | 9 | 29.662 | 31 | 4180.43 | Yes | 111.689 | 32.9435 | 4.5 | 73.3896 | 9045.68 |   |
| L-404 | 8 | 0.62 | 9 | 29.662 | 31 | 4180.43 | Yes | 111.689 | 32.9435 | 4.5 | 73.3896 | 9045.68 |   |
| L-501 | 9 | 0.87 | 11 | 41.6225 | 45 | 4324.58 | Yes | 109.937 | 24.2866 | 4.5 | 36.6416 | 6446.35 | FK-1, HX-1 and P-2 jumpered |
| L-101, L-102 | Hand |   |   |   |   |   |   |   |   |   |   |   | Clean by hand (Spec 3.6a), at S12 |
| L-601 | Hand |   |   |   |   |   |   |   |   |   |   |   | Clean by hand (Spec 3.6a), at S12 |
| 3. Runs, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Flow, gpm | Trailer relief, psi | Day | Path |   |   |   |   |   |   |   |   | Set-up |
| 1 | 70 | 250 | Mon | In at H-1A, CV-1A, L-203, HM-1, L-205, out at bulkhead |   |   |   |   |   |   |   |   | BP-08: P to A |
| 2 | 70 | 250 | Mon | In at H-1B, CV-1B, L-203, HM-1, L-205, out at bulkhead |   |   |   |   |   |   |   |   | Same jumpers; H-1A end plugged |
| 3 | 110 | 150 | Mon | In at L-206 bulkhead, HM-1, L-301, out at tank nozzle |   |   |   |   |   |   |   |   | BP-08: B to T. FR-1 spool in |
| 4A, 4B | 45 | 250 | Mon | In at H-1B, L-203, L-204, out at SV-1A, then SV-1B |   |   |   |   |   |   |   |   | A and B blanked |
| 5 | 18 | 550 | Tue | In at H-1B, L-203, L-401, out at PV-1 pilot end |   |   |   |   |   |   |   |   | Expect about 450 psi. P, A, B blanked |
| 6 | 18 | 450 | Tue | L-402 end to end |   |   |   |   |   |   |   |   | Expect about 360 psi. Both ends disconnected; line proved at 600 psi on April 8 |
| 7 | 31 | 110 | Tue | L-403 end to end |   |   |   |   |   |   |   |   | Pump case disconnected. Relief kept under the 113 psi test pressure |
| 8 | 31 | 110 | Tue | L-404 end to end |   |   |   |   |   |   |   |   | As run 7 |
| 9 | 45 | 110 | Tue | L-501 end to end |   |   |   |   |   |   |   |   | Then rinse HX-1 separately, 10 min at 12 gpm, under 100 psi |
| Each run: heat to 117 F, hold flow for 30 minutes, take sample 1, wait 30 minutes, take sample 2. Both must be ISO 4406 17/15/12. Allow 1.5 h a run with the change-over, 7.5 h for five runs each day. Log flow, temperature and pressure every 10 minutes. If flow or temperature falls out of band, … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Why not our rig FR-60 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question |   |   | Number | Working |   |   |   |   |   |   |   |   |   |
| Flow L-301 needs at 120 F, the hottest the spec allows, gpm |   |   | 88.4543 | Rig gives 60 gpm |   |   |   |   |   |   |   |   |   |
| Re in L-301 on our rig at 120 F |   |   | 2713.27 | Not turbulent by the spec. It would need oil near 143 F, over the 120 F limit, so a deviation |   |   |   |   |   |   |   |   |   |
| Foreign oil after draining and one refill with HE 46 |   |   | 0.0889 | 8 gal of AW 32 left in 90 gal. Limit is 2 percent |   |   |   |   |   |   |   |   |   |
| After a second drain and refill |   |   | 0.0079 | Passes, but takes two fills of 82 gal = 164 gal = 3 drums |   |   |   |   |   |   |   |   |   |
| Cost of those drums, \$ |   |   | 4536 | Ours: Change Order 1 covers only the first five |   |   |   |   |   |   |   |   |   |
| Ship date on our rig |   |   | 2026-05-08 | Rig runs only in Test Bay 2, from April 21: 4 days to change over and flush, then assembly 4, start-up 1, test 2, crate 2, carrier |   |   |   |   |   |   |   |   |   |
| Late charge, \$ |   |   | 12000 | At \$1,500 a calendar day |   |   |   |   |   |   |   |   |   |

**Sheet: Parts list**

| Changes to the parts list, and fluid check of every item |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Takes BOM Rev B (January 22, written before Addendum 2) to Rev C. The second table is the submittal required by Spec 1.4 as amended. |   |   |   |   |   |   |
| 1. Changes |   |   |   |   |   |   |
| Item | Tag | From (Rev B) | To (Rev C) | Why | Cost, \$ | Order by |
| 2 | TD-1 | Return diffuser, carbon steel, zinc plated | TD-1S, 316L, Hadley. Same bolt pattern | HE 46 is not suitable with zinc | 285 | 2026-03-16 |
| 3 | GK-1 | Cover gaskets, Neoprene | FKM, made in house | Neoprene is not suitable; FKM is | 60 | 2026-03-03 |
| 24 | FK-1 | 10 micron paper element | K10-G, 10 micron glass fiber | Cellulose media is not suitable | 95 | 2026-04-07 |
| 34 | OIL | 5 drums Calloway AW 32. Requisition open | 5 drums Verdemar HE 46. Cancel the AW 32 requisition | Addendum 2 item 1. Paid for by Change Order 1 | 0 | 2026-03-27 |
| 26 | SS-T | 1/2 x 0.049 in 316L, 60 ft, for L-401, L-402 | Not used: return to stock. SUBJECT TO REQUEST 1 | No procedure for butts under 1/16 in wall | 0 | 2026-03-06 |
| 27 | SS-T | 1/2 x 0.065 in 316L, 140 ft, for L-601 (22 ft) | Same stock, now also L-401 (14 ft) and L-402 (12 ft): 48 ft. SUBJECT TO REQUEST 1 | As above. Butt fittings to match 0.065 in wall | 0 | 2026-03-06 |
| 9 | M-1A/1B | Motor, no mention of heaters | Add: TEFC, with 120 V space heaters | Addendum 1 item 4. Price unknown if not already included | Open | 2026-02-20 |
| 33 | CP-1 | Panel | Add: 120 V heater circuit, on when motors are off | Addendum 1 item 4 | Open | 2026-02-20 |
| 13 | HM-1 | Bought finished | Add: ship with proof-test cavity plugs | Needed for the hydrostatic test | 0 | 2026-03-13 |
| Not changed, on purpose: FKM seal kits for the pumps (\$640) and PV-1 (\$410). Nitrile suits HE 46 to 175 F and this unit stops at 150 F. The kits would add 25 and 30 working days to the two deliveries we can least afford to move. |   |   |   |   |   |   |
| 2. Every item against the fluid (Verdemar PD-461 materials table) |   |   |   |   |   |   |
| Item | Tag | Description | Wetted material (Rev C) | Fluid check | Suits |   |
| 1 | T-1 | Reservoir | 304L, no coating | Stainless listed suitable | Yes |   |
| 2 | TD-1S | Return diffuser | 316L | Changed from zinc plate | Yes |   |
| 3 | GK-1 | Cover gaskets | FKM | Changed from Neoprene | Yes |   |
| 4 | SS-1A/1B | Suction strainers | Stainless mesh | Listed suitable | Yes |   |
| 5 | BR-1 | Breather | Nylon | Air side, not wetted by fluid. Nylon is not in the maker's table | n/a |   |
| 6 | LS-1 | Level and temperature switch | 316, NBR | NBR to 175 F; stop is at 150 F | Yes |   |
| 7 | P-1A/1B | Main pumps | Ductile iron, NBR | Remsen's own test was run on HEES 46 | Yes |   |
| 10 | H-1A/1B | Outlet hoses | NBR tube | To 175 F | Yes |   |
| 11 | CV-1A/1B | Check valves | Steel, FKM | Look for zinc plate on wetted faces | Yes, check |   |
| 12 | FP-1 | Pressure filter | Ductile iron, NBR, glass fiber |   | Yes |   |
| 13 | HM-1 | Manifold | Ductile iron | Maker to ship without zinc-plated plugs inside | Yes |   |
| 14 | RV-1 | Relief cartridge | Steel, NBR | Look for zinc plate on wetted faces | Yes, check |   |
| 15 | PV-1 | Directional valve | Ductile iron, NBR |   | Yes |   |
| 16 | BP-08 | Test plates | Steel | Shop tool: bare steel only | Yes, check |   |
| 17 | SV-1A/1B | Accumulator blocks | Steel, FKM | Look for zinc plate on wetted faces | Yes, check |   |
| 18 | ACC-1A/1B | Accumulators | Steel, NBR bladder |   | Yes |   |
| 19 | PT-1, PT-2 | Transducers (items 19, 20) | 316 |   | Yes |   |
| 21 | PG-1 to 4 | Panel gauges | 316 tube |   | Yes |   |
| 22 | FR-1 | Return filter | Aluminum, NBR, glass fiber |   | Yes |   |
| 23 | P-2 | Circulation pump | Cast iron, NBR | Ductile iron is listed, cast iron is not by name; same family | Yes |   |
| 24 | FK-1 | Circulation filter | Steel, NBR, glass fiber | Changed from paper | Yes |   |
| 25 | HX-1 | Cooler | Aluminum, brazed |   | Yes |   |
| 26 | SS-T, SS-P | Tube and pipe (items 26 to 29) | 304L, 316L |   | Yes |   |
| 30 | SEAL | Port and flange O-rings | NBR, 90 duro | To 175 F | Yes |   |
| 32 | PNT | Frame paint | Two-part epoxy | Suitable when fully cured; outside only | Yes |   |
| 34 | OIL | Fluid | Verdemar HE 46 | The approved product | Yes |   |
| "Check": Rev B says only "steel". Jonathan looks at each in stock and records it on the parts list before February 20. |   |   |   |   |   |   |

**Sheet: Costs**

| What we are committing, against \$8,000 |   |   |   |   |
|---|---|---|---|---|
| Prices from Selam's February 10 quotes. |   |   |   |   |
| Committed in this plan | Qty | Unit, \$ | Total, \$ | Why |
| Locust Point flushing, two days with lab report | 1 | 6400 | 6400 | Only way to reach Re 4,000 in L-301 inside 120 F, stay under 2 percent mineral oil, and flush before April 21. |
| TD-1S diffuser, 316L | 1 | 285 | 285 | Zinc plate does not suit the new fluid. |
| FKM cover gaskets | 1 | 60 | 60 | Neoprene does not suit the new fluid. |
| K10-G glass-fiber element | 1 | 95 | 95 | Paper does not suit the new fluid. |
| TG-11 calibration | 1 | 165 | 165 | Expires April 3, five days before we need it. |
| Saturday March 28, both welders | 1 | 900 | 900 | Puts the hydrostatic test on April 8 and 9 instead of April 9 and 10. Gives one spare day before Josiah leaves, and April 10 for drying. A miss moves him to April 20. |
| Total committed |   |   | 7905 |   |
| Limit |   |   | 8000 | Marilyn, February 10 |
| Left |   |   | 95 | If the open prices below come to more than this, I come back to you before spending. |
| Already in the job cost, not counted |   |   |   |   |
| Verdemar HE 46, five drums | 5 | 1512 | 7560 | Job cost; Change Order 1 (\$3,940) pays the difference from AW 32. Enough: see Numbers section 5. |
| Radiograph and penetrant crew, steel, crate |   |   | - | Selam, February 10. |
| Open, no price in hand |   |   |   |   |
| Item |   |   | Last day | What it depends on |
| Lab work: cleanliness, water and foreign fluid, two samples |   |   | 2026-03-06 | Selam to price by February 20. |
| Motor space heaters, if the motors were ordered without them |   |   | 2026-02-20 | Selam to ask by February 17. |
| Clean 3 micron transfer filter for filling |   |   | 2026-04-01 | If Kayla has none that has stayed off mineral oil. Ask Locust Point first; they are here April 14. |
| Butt fittings in 0.065 in wall |   |   | 2026-03-06 | Only if stock is 0.049 in. |
| Load valve for the bridge |   |   | 2026-04-24 | Spent at commissioning, after shipment. |
| Looked at and not bought |   |   |   |   |
| Option |   |   | Cost, \$ | Reason |
| Air freight for PV-1 (April 14 instead of 21) |   |   | 1850 | Would raise the total to \$9,755. Buys one more day of float at the end. PV-1 on April 21 already gives an April 29 truck, and Selam trusts the date. We can take delivery on April 22 and still load April 30. |
| New PQR for 0.049 in tube |   |   | 1650 | Would raise the total to \$9,555. The 0.065 in tube costs nothing. Fallback if Josiah refuses, decide March 2. |

… (the rest is in the original file)

## Letter\_to\_J\_Cook\_Change\_Requests\_26-0118.docx

[Open the file](output/Letter_to_J_Cook_Change_Requests_26-0118.docx) · Word document, 40 KB

**Curtis Creek Hydraulics, Inc.**

1840 Pennington Avenue, Baltimore, Maryland 21226

February 13, 2026

Josiah Cook, P.E., Buyer's Engineer  
Tilghman Bridge & Marine, Inc.  
410 Commerce Drive, Easton, Maryland 21601  
By email: jcook@tilghmanbridge.com

**PO TBM-2291, HPU-1, Corsey Creek Bridge (our job 26-0118)  
Request for approval of three changes, PO condition 6**

Dear Josiah,

We ask for your written approval of three changes to Section 14 91 20. One is to the wall of two small tubes. Two are to the factory performance test, because our test bay cannot supply or cool both pumps at full power. None of them changes the price or the April 30 delivery.

Our factory performance test procedure, 26-0118-TP-01 Rev 0, is enclosed for your approval under condition 7. It is written as if Requests 2 and 3 are approved.

By condition 6 your answer is due by Friday, March 6. **If you can answer Request 1 by Friday, February 27, please do.** If it is refused, we have to start a new weld procedure by March 2 to hold the schedule.

##### Request 1. Heavier wall on pilot lines L-401 and L-402

| **Clause**             | 2.8a and Table 1: 1/2 in OD x 0.049 in wall, A269 TP316L.                                                                                                                                                                                                                                    |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Proposed**           | 1/2 in OD x 0.065 in wall, A269 TP316L, on both lines. Same material, outside diameter, routing, joint types and design pressures. Inside diameter becomes 0.370 in, from 0.402.                                                                                                             |
| **Reason**             | Our qualified stainless pipe and tube procedure covers butt welds from 1/16 in (0.0625) to 0.308 in wall. At 0.049 in, the 14 butt welds in these lines fall outside it, and clause 3.2 would not be met. At 0.065 in they are inside it. It is the tube Table 1 already calls for on L-601. |
| **Effect on the unit** | Stronger: hoop stress at the 4,500 psi test falls from about 23,000 to 17,300 psi. For the same flow, pressure loss in these two lines rises by roughly 40 to 50 percent. They are short (14 and 12 ft) and carry only pilot flow.                                                           |
| **Price and delivery** | No change to either.                                                                                                                                                                                                                                                                         |
| **Needed before**      | Tube is cut on Monday, March 23.                                                                                                                                                                                                                                                             |

##### Request 2. Endurance test, one pump at a time

[TABLE]

##### Request 3. Noise, worked out from each pump alone

| **Clause**                | 3.8g, as changed by Addendum 1: not more than 82 dBA at 3 ft, four sides, both pumps running at rated pressure. Proposed under clause 1.5.                                                                                                                                                                |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Proposed**              | Measure each pump alone at 30 gpm and 2,500 psi, with the circulation pump and cooler fan on, at all four positions. Add the two readings at each position: L = 10 log10 (10^(A/10) + 10^(B/10)). The sum must be 82 dBA or less. Both pumps at 1,000 psi are also read, for information. This is Test 7. |
| **Reason**                | The same power limit as Request 2. We will measure after 6:00 pm, when the bay background is 60 to 61 dBA. In the day it is 80 to 83 dBA, too loud to test against 82.                                                                                                                                    |
| **What it shows**         | The sound of both pumps at full load, by the standard sum for two separate sources. The pump maker measured 78 dBA for one set, which gives 81.0 dBA for two.                                                                                                                                             |
| **What it does not show** | A direct reading with both pumps at full load. We will take that at the bridge during run (d) of Request 2, at 3 ft on four sides where the room allows. The same 82 dBA limit applies.                                                                                                                   |
| **Price and delivery**    | No change to either.                                                                                                                                                                                                                                                                                      |
| **Needed before**         | The performance test, planned for April 23 and 24. The noise test is on the evening of April 23.                                                                                                                                                                                                          |

**Your dates.** We plan the hydrostatic test for April 8 (from 1:00 pm) and April 9, and the performance test for April 23 and 24. Both are clear of April 13 to 17. Formal notice under condition 5 will follow separately.

Please mark your answers below and return a signed copy. Logan Lee can answer questions: llee@curtiscreekhydraulics.com.

Sincerely,

Marilyn Diaz  
Engineering Manager, Curtis Creek Hydraulics, Inc.

Enclosure: Factory performance test procedure 26-0118-TP-01 Rev 0

##### Buyer's Engineer's answer

| **Item**                | **Approved** | **Approved as noted** | **Not approved** | **Notes** |
|-------------------------|--------------|-----------------------|------------------|-----------|
| Request 1, tube wall    | ☐            | ☐                     | ☐                |           |
| Request 2, endurance    | ☐            | ☐                     | ☐                |           |
| Request 3, noise        | ☐            | ☐                     | ☐                |           |
| Procedure 26-0118-TP-01 | ☐            | ☐                     | ☐                |           |

Josiah Cook, P.E. Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
