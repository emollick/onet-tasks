# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP-0431\_Rev0\_Hull247\_factory\_acceptance\_test\_procedure.docx

[Open the file](output/TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx) · Word document, 75 KB

**FACTORY ACCEPTANCE TEST PROCEDURE**

Two FB300M-HX generator sets, DG1 and DG2, Hull 247

| Document             | TP-0431 Rev 0                                                |
|----------------------|--------------------------------------------------------------|
| Job / set serials    | 26-1187 / DG1 26-1187-01, DG2 26-1187-02                     |
| Customer             | Ledge Harbor Shipbuilding Co., Sturgeon Bay, WI, PO 247-0563 |
| Vessel               | Hull 247, 140 ft passenger / vehicle ferry, ABS classed      |
| Test dates and place | Monday 26 to Friday 30 October 2026, Test Cell 2, Omaha      |

| **Role**        | **Name**                                | **Signature** | **Date** |
|-----------------|-----------------------------------------|---------------|----------|
| Prepared        |                                         |               |          |
| Checked         | L. Tesfaye                              |               |          |
| Quality         | A. Lane                                 |               |          |
| Approved, Buyer | L. Adams, Ledge Harbor Shipbuilding Co. |               |          |
| Approved, ABS   | C. Burton, ABS                          |               |          |

| **Rev** | **Date**    | **Change**                              |
|---------|-------------|-----------------------------------------|
| 0       | 13 Oct 2026 | First issue, for Buyer and ABS approval |

#### 1 Scope

Factory acceptance test of two 300 kW, 0.8 power factor, 480 V, 60 Hz, 1800 rpm ship service diesel generator sets before shipment, to section 4 of the purchase specification. Each set is tested alone, then both are tested in parallel. The alternator type test and high-potential test are covered by the maker's certificates (spec 1.2). Reverse power, overcurrent and undervoltage protection belongs to the ship's switchboard and is not tested here (spec 1.3).

#### 2 References

Purchase specification 247-312-01 Rev C, 14 Aug 2026 ("spec"). Data sheet DS-FB300M-HX Rev 3. Setpoint list SP-1187 Rev B. Test Cell 2 ratings and instruments, 28 Sep and 09 Oct 2026. L. Adams e-mail of 12 Oct 2026, points settled with ABS.

| **Set** | **Set serial** | **Engine serial** | **Alternator serial** | **Cell position** | **Set breaker** | **Analyzer** |
|---------|----------------|-------------------|-----------------------|-------------------|-----------------|--------------|
| DG1     | 26-1187-01     | BM127-440913      | HM4-77305             | A                 | TB-A            | PA-1         |
| DG2     | 26-1187-02     | BM127-440921      | HM4-77306             | B                 | TB-B            | PA-3         |

#### 3 Test conditions

**3.1 Conditions**

| **Condition**                     | **Value for this test**                                                                                                                               |
|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Rated load                        | 300 kW, 225 kVAR, 375 kVA, 451 A at 480 V, 0.8 pf lagging                                                                                             |
| Raw water, load runs (6.5 to 6.9) | 80 to 90 deg F at heat exchanger inlet. Loop set to 85 deg F. 75 gpm to the set, 15 to 40 psi                                                         |
| Raw water, all other tests        | 65 to 90 deg F, recorded. Loop stays at 85 deg F. With both sets running, 75 gpm to each, 150 gpm in all                                              |
| Air                               | As found, not heated. Record alternator air inlet, combustion air, barometer and RH with every full reading                                           |
| Fuel                              | ULSD No. 2 (ASTM D975 No. 2-D S15) from the day tank. 240 gal usable                                                                                  |
| Load                              | LB-1 resistive and LB-2 reactive on one master contactor. Power factor 0.78 to 0.82 unless stated otherwise                                           |
| Engine state for loading          | Jacket water 140 deg F or above before more than 75 kW. 160 deg F or above before any load step test                                                  |
| Set equipment                     | Own control panel, battery, heat exchangers and resilient mounts. Cell exhaust. Load share line between the panels (TB5-1 / TB5-2) connected all week |
| Overload                          | 110 percent for 1 hour only, and not again on that set for 12 hours                                                                                   |

**3.2 Load settings, one set on the bus**

| **Load point**    | **Dial LB-1, kW** | **Dial LB-2, kVAR** | **LB-2 steps of 6.25** | **kVA** | **A per line** | **pf** | **Used in**                                              |
|-------------------|-------------------|---------------------|------------------------|---------|----------------|--------|----------------------------------------------------------|
| 0 %               | off               | off                 | \-                     | 0       | 0              | \-     | 6.5                                                      |
| 25 %              | **75**            | **56.25**           | 9                      | 93.8    | 113            | 0.80   | 6.6                                                      |
| 50 %              | **150**           | **112.5**           | 18                     | 188     | 226            | 0.80   | 6.6                                                      |
| 75 %              | **225**           | **168.75**          | 27                     | 281     | 338            | 0.80   | 6.6                                                      |
| 100 %             | **300**           | **225**             | 36                     | 375     | 451            | 0.80   | 6.7, 6.9                                                 |
| 110 %             | **330**           | **250**             | 40                     | 414     | 498            | 0.80   | 6.8                                                      |
| Step, 0 to 50 %   | **150**           | **112.5**           | 18                     | 188     | 226            | 0.80   | 6.13 a. First preselect, master on                       |
| Step, 50 to 100 % | **add 150**       | **add 112.5**       | 18                     | 375     | 451            | 0.80   | 6.13 b. Second preselect onto the first. Total 300 / 225 |
| Step, 100 % to 0  | **master off**    | **master off**      | \-                     | 0       | 0              | \-     | 6.13 c                                                   |
| Low power factor  | **85**            | **212.5**           | 34                     | 229     | 275            | 0.37   | 6.14. Master on, then off                                |

For 100 to 110 percent, add 30 kW and 25 kVAR on the second preselect with the set still carrying 300 kW. Do not unload. Switching the second preselect off again gives 300 / 225 for step 6.9.

**3.3 Load settings, both sets on the bus**

| **Combined load** | **Dial LB-1, kW** | **Dial LB-2, kVAR** | **LB-2 steps** | **Bus A** | **Each set, equal share**                                  | **Pass, kW each set** | **Pass, kVAR each set** |
|-------------------|-------------------|---------------------|----------------|-----------|------------------------------------------------------------|-----------------------|-------------------------|
| 20 %              | **120**           | **87.5**            | 14             | 179       | 60 kW, 43.75 kVAR, 89 A                                    | 15 to 105             | 21.25 to 66.25          |
| 50 %              | **300**           | **225**             | 36             | 451       | 150 kW, 112.5 kVAR, 226 A                                  | 105 to 195            | 90 to 135               |
| 75 %              | **450**           | **337.5**           | 54             | 677       | 225 kW, 168.75 kVAR, 338 A                                 | 180 to 270            | 146.25 to 191.25        |
| 100 %             | **600**           | **450**             | 72             | 902       | 300 kW, 225 kVAR, 451 A                                    | 255 to 345            | 202.5 to 247.5          |
| Synchronizing     | **75**            | **56.25**           | 9              | 113       | 37.5 kW, 28.1 kVAR, 56 A once shared                       | \-                    | \-                      |
| Transfer and trip | **300**           | **225**             | 36             | 451       | As 50 %. One set then carries all: 300 kW, 225 kVAR, 451 A | \-                    | \-                      |

Going up in 6.16, add 180 / 137.5, then 150 / 112.5, then 150 / 112.5. Pass bands are half the load with 45 kW (15 percent of 300) and 22.5 kVAR (10 percent of 225) either side. If the measured total is off the dialed total, work the bands from half the measured total.

**Trimming.** The dials are right at 480 V only. The banks follow voltage squared, so 485 V gives about 2 percent more load than dialed. Set the dial, read the analyzer, then trim to within 3 kW and 4 kVAR of the target with pf 0.78 to 0.82. Write the trimmed dials on RS-4 and use them for that set on Thursday.

#### 4 Instruments

All are in calibration through Friday 30 October. Check the sticker on the day of use. Voltage, current, power and frequency instruments are 0.5 percent of reading or better (spec 4.3).

| **ID**            | **Use**                                                                                                                            | **Accuracy** | **Cal due** |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------|--------------|-------------|
| PA-1              | DG1, position A: V, A, kW, kVAR, pf, Hz                                                                                            | 0.2 % rdg    | 03/18/2027  |
| PA-3              | DG2, position B: the same                                                                                                          | 0.2 % rdg    | 01/22/2027  |
| TR-1              | Load steps, trip test, overspeed trace: V rms and Hz, 4 channels per set                                                           | 0.5 % rdg    | 04/30/2027  |
| DL-1              | Six stator RTDs, bearing and air inlet RTDs, exhaust, jacket water, oil, manifold, fuel, combustion air and raw water temperatures | 1 deg F      | 02/11/2027  |
| IR-1              | Insulation resistance at 500 V DC                                                                                                  | 5 % rdg      | 05/06/2027  |
| OT-2              | Speed: starts, overspeed, check of panel tachometer                                                                                | 0.05 %       | 07/14/2027  |
| PG-1 / 2          | Lube oil pressure, DG1 / DG2                                                                                                       | 0.5 % FS     | 01/08/2027  |
| PG-3 / 4          | Raw water pressure, DG1 / DG2                                                                                                      | 0.5 % FS     | 01/08/2027  |
| HP-1              | Pressure at PT-101, PS-102 and PS-131                                                                                              | 0.25 % FS    | 01/08/2027  |
| PC-1              | RTD, type K and DC voltage signals                                                                                                 | 0.5 deg F    | 12/04/2026  |
| VM-1              | Vibration, mm/s rms, 2 to 1,000 Hz                                                                                                 | 3 %          | 12/15/2026  |
| WF-1 / 2          | Raw water flow, DG1 / DG2                                                                                                          | 1 % rdg      | 06/03/2027  |
| FM-1 / 2          | Fuel supply / return. One pair, piped to the set on load run                                                                       | 0.5 % rdg    | 06/03/2027  |
| MN-1              | Exhaust back pressure, combustion air restriction                                                                                  | 0.5 % FS     | 02/26/2027  |
| WS-1              | Barometer, cell temperature, RH                                                                                                    | \-           | 08/20/2027  |
| SW-2              | Start times and alarm delays                                                                                                       | 0.01 s       | 08/20/2027  |
| Continuity tester | X01 and X02 contacts open or closed. Indication only                                                                               | \-           | not needed  |

**Do not use** PA-2 (out of calibration 10/02/2026, at the lab) or OT-1 (due 10/16/2026, going to the lab).

#### 5 Before the first start

Monday 26 October. No engine is started on Monday: the cold insulation test must come before the first run and the first start must be cold.

5.1 Check serial numbers against section 2. Check guards, mounts, hoses and terminal torque marks.

5.2 Fill oil and coolant. Vent fuel and raw water. Check that PT-101, PS-102 and PS-131 can each be valved off and pumped with HP-1. Fit a test tee if not.

5.3 Connect power to TB-A and TB-B (both left open), raw water, fuel, exhaust, batteries and chargers, load share line (TB5-1 / TB5-2, both panels) and the remote stop jumper (TB3-11 / 12). Fit a test switch in the load share line at TB5-1 on each panel and in each remote stop jumper, worked from outside the yellow line. Put the OT-2 tape on and set up its stand.

5.4 Prove the Cell 2 door and desk E-stops. Each must drop the fuel solenoid on both positions and open TB-A and TB-B.

5.5 DG1 alarms, engine stopped (step 6.4).

**5.6 Set the evening before**

| **Evening**                 | **Set or check before leaving**                                                                                                                                                                                                                              | **Why**                                                                   | **Initials** |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|--------------|
| **Mon 26 Oct** for DG1      | **DG1 and DG2 120 V heater switches OFF and tagged.** Do not switch them on at rig-in. Off no later than 17:15 in any case. Log the time on RS-1. DG1 stays off until its six starts are done Tuesday. DG2 stays off until its six starts are done Wednesday | Cold start needs heater off 8 hours and jacket water at or below 80 deg F |              |
|                             | Both battery chargers ON. DG1 isolator is locked off at 07:00 Tuesday, before start 1                                                                                                                                                                        | Six starts with no charging                                               |              |
|                             | Raw water pump off, both position valves shut. Do not preheat the loop                                                                                                                                                                                       | 85 deg F water would warm a cold engine past 80                           |              |
|                             | DG1 regulator unplugged and tagged, IR-1 at the set                                                                                                                                                                                                          | Cold insulation is first job                                              |              |
|                             | FM-1 / 2 piped to position A and vented. OT-2, PC-1 and VM-1 batteries charged, HP-1 ready. DG1 sheets on the desk                                                                                                                                           |                                                                           |              |
|                             | **Day tank full** (filled 15:45, see 5.7)                                                                                                                                                                                                                    |                                                                           |              |
| **Tue 27 Oct** for DG2      | **DG2 heater switch still OFF**, tag in place. Position B raw water valve shut all day Tuesday                                                                                                                                                               | Cold start Wednesday                                                      |              |
|                             | DG2 charger ON. DG2 isolator is locked off at 07:00 Wednesday                                                                                                                                                                                                |                                                                           |              |
|                             | DG1 regulator and breakout refitted. DG1 heater and charger ON                                                                                                                                                                                               | DG1 warm for Thursday                                                     |              |
|                             | Raw water pump off, loop not preheated. DG2 regulator unplugged and tagged                                                                                                                                                                                   |                                                                           |              |
|                             | FM-1 / 2 moved to position B and vented. OT-2 and IR-1 at DG2                                                                                                                                                                                                | One meter pair only                                                       |              |
|                             | **Day tank full**. DG1 sheets signed and copied for L. Adams                                                                                                                                                                                                 |                                                                           |              |
| **Wed 28 Oct** for Thursday | **DG1 and DG2 heaters ON. Both chargers ON**                                                                                                                                                                                                                 | Both engines warm at 09:00                                                |              |
|                             | Both regulators refitted. Both raw water valves open. Load share line connected                                                                                                                                                                              |                                                                           |              |
|                             | TR-1 on both sets, 4 channels each. HP-1 and PC-1 leads at DG1. Trimmed dials from RS-4 copied to RS-5 and RS-6                                                                                                                                              |                                                                           |              |
|                             | **Day tank full**                                                                                                                                                                                                                                            |                                                                           |              |
|                             | On the table: RS-1 to RS-4 for both sets, calibration certificates, spec, SP-1187, this procedure                                                                                                                                                            | ABS record review                                                         |              |

**5.7 Day tank**

| **Fill**                   | **Tank at start** | **Expected use next day**                                                                            | **Left** |
|----------------------------|-------------------|------------------------------------------------------------------------------------------------------|----------|
| Mon 26 Oct, 15:45 to 16:15 | 240 gal usable    | DG1 load run 121 gal, starts, no load and droop about 6. Total 127 gal. With a 1 hour extension, 148 | 113 gal  |
| Tue 27 Oct, 15:35 to 16:05 | 240 gal usable    | DG2, the same 127 gal. With a 1 hour extension, 148                                                  | 113 gal  |
| Wed 28 Oct, 16:00 to 16:30 | 240 gal usable    | Both sets Thursday, about 90 gal. With an hour of repeats, 110                                       | 150 gal  |

All engines stopped while filling. Allow 30 minutes. The two load runs use 242 gal between them and the tank gives 240, so **DG2 must not start its load run on what DG1 left**. Do not start a load run with less than 200 gal usable.

#### 6 Test sequence

W = witness: goes ahead if the party has been told and is not there. H = hold: not accepted until witnessed. R = records reviewed. Shaded rows are ABS hold points.

**Each set alone. DG1 Tuesday, DG2 Wednesday**

[TABLE]

**Each set alone, for ABS. Thursday**

[TABLE]

**Both sets in parallel. Thursday**

[TABLE]

**After testing. Thursday**

[TABLE]

**Table 6A Alarm and shutdown method and limits**

| **Tag** | **Function**                        | **How**                                                                                                                                                                   | **Setpoint**       | **Accept**                                                                   | **Delay s** |
|---------|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|------------------------------------------------------------------------------|-------------|
| S04     | Emergency stop, local               | Press PB-1. Try a restart before reset: it must not crank                                                                                                                 | Contact open       | Stops at once, stays latched                                                 | 0           |
| S05     | Emergency stop, remote              | Open the test switch in the jumper at TB3-11 / 12. Close after                                                                                                            | Contact open       | Stops at once                                                                | 0           |
| S01     | Low-low lube oil pressure           | HP-1 on PS-102. Start at 60 psi, bleed down slowly. PG shows true oil pressure                                                                                            | 30 psi falling     | 28 to 32 psi                                                                 | 2           |
| S02     | High-high jacket water temperature  | PC-1 as RTD in place of TE-112. Raise from 190                                                                                                                            | 215 deg F rising   | 213 to 217 deg F                                                             | 3           |
| S03     | Overspeed, by actual speed          | Breaker open, no load, all persons outside the yellow line. Panel overspeed function, 10 rpm per second. Read OT-2 on its stand and the TR-1 trace (2,050 rpm is 68.3 Hz) | 2,050 rpm rising   | 2,030 to 2,070 rpm. **Stop by hand at 2,070.** Latched, resets at panel only | 0           |
| A01     | Low lube oil pressure               | Running. HP-1 on PT-101. Bleed down from 60 psi                                                                                                                           | 45 psi falling     | 43 to 47 psi                                                                 | 5           |
| A04     | Low raw water pressure              | Running. HP-1 on PS-131. Bleed down from 20 psi. Raw water stays on                                                                                                       | 8 psi falling      | 7 to 9 psi                                                                   | 10          |
| A09     | Start failure                       | Fuel solenoid unplugged. Start on auto, 60 s rest between attempts                                                                                                        | 3 attempts of 10 s | Alarm after third, fourth locked out                                         | \-          |
| A02     | High jacket water temperature       | PC-1 in place of TE-111                                                                                                                                                   | 205 deg F rising   | 203 to 207 deg F                                                             | 3           |
| A03     | High lube oil temperature           | PC-1 in place of TE-103                                                                                                                                                   | 235 deg F rising   | 233 to 237 deg F                                                             | 3           |
| A05     | Low coolant level                   | Move float LS-113 by hand                                                                                                                                                 | Switch open        | Alarm                                                                        | 5           |
| A06     | High exhaust temperature            | PC-1 as type K in place of TE-141                                                                                                                                         | 1,050 deg F rising | 1,045 to 1,055 deg F                                                         | 5           |
| A07     | Fuel leak, jacketed lines           | Move float LS-151 by hand                                                                                                                                                 | Switch open        | Alarm                                                                        | 2           |
| A08     | Low start battery voltage           | PC-1 as DC source at the panel battery input. Lower from 24 V                                                                                                             | 22.0 V falling     | 21.7 to 22.3 V                                                               | 60          |
| A10     | High stator winding temperature     | PC-1 in place of TE-201 to 206, one at a time                                                                                                                             | 155 deg C rising   | 153 to 157 deg C, all six                                                    | 3           |
| A11     | High alternator bearing temperature | PC-1 in place of TE-207                                                                                                                                                   | 194 deg F rising   | 192 to 196 deg F                                                             | 3           |
| A12     | Sensor or wire break                | Open PT-101 and each RTD loop in turn: TE-103, 111, 112, 201 to 206, 207                                                                                                  | Open loop          | Alarm on every loop                                                          | 5           |
| X01     | Summary alarm output                | Continuity tester at TB4-1 / 2 during every A item                                                                                                                        | Closed, opens      | Opens on every A item                                                        | \-          |
| X02     | Summary shutdown output             | Continuity tester at TB4-3 / 4 during every S item                                                                                                                        | Closed, opens      | Opens on every S item                                                        | \-          |

Delay accepted within 1 s of the listed value, 3 s for A08. A01 and S01 are blocked below 1,650 rpm and A04 when stopped, so all three need the engine at speed. Hook up HP-1 and PC-1 with the engine stopped, then work them from outside the yellow line on a hose and leads.

**Table 6B Load run limits**

| **Reading**                | **Read on**                                                      | **Expected at 100 %** | **Limit**                                                       | **Applies at**               |
|----------------------------|------------------------------------------------------------------|-----------------------|-----------------------------------------------------------------|------------------------------|
| Voltage                    | PA-1 / PA-3                                                      | 480 V                 | 468 to 492 V                                                    | 0 to 100 %. Record at 110 %  |
| Frequency                  | PA-1 / PA-3                                                      | 60.0 Hz               | 59.7 to 60.3 Hz                                                 | 0 to 100 %. Record at 110 %  |
| Power factor               | PA-1 / PA-3                                                      | 0.80                  | 0.78 to 0.82                                                    | 25 to 110 %                  |
| Winding temperature rise   | DL-1, hottest of six RTDs minus alternator air inlet, both deg C | \-                    | 105 deg C maximum, which is 150 deg C projected to 45 deg C air | 100 %. Record at other loads |
| Winding change, last hour  | DL-1, each RTD                                                   | \-                    | 2 deg C maximum                                                 | End of 100 %                 |
| Fuel, supply minus return  | FM-1 / 2                                                         | 20.5 gal/h            | 21.5 gal/h maximum, average over 100 % run                      | 100 %. Record others         |
| Vibration                  | VM-1, three axes                                                 | \-                    | 20.0 mm/s rms maximum                                           | 100 %                        |
| Lube oil pressure          | PG-1 / PG-2                                                      | 60 to 72 psi          | 50 psi minimum                                                  | 100 and 110 %                |
| Lube oil temperature       | DL-1                                                             | 205 to 220 deg F      | 230 deg F maximum                                               | 100 and 110 %                |
| Jacket water outlet        | DL-1                                                             | 180 to 192 deg F      | 200 deg F maximum                                               | 100 and 110 %                |
| Exhaust after turbo        | DL-1                                                             | 915 deg F             | 1,020 deg F maximum                                             | 100 and 110 %                |
| Intake manifold air        | DL-1                                                             | 115 to 130 deg F      | 145 deg F maximum                                               | 100 and 110 %                |
| Fuel supply temperature    | DL-1                                                             | 70 to 100 deg F       | 120 deg F maximum                                               | 100 and 110 %                |
| Exhaust back pressure      | MN-1                                                             | 10 to 20 in. H2O      | 27 in. H2O maximum                                              | 100 and 110 %                |
| Combustion air restriction | MN-1                                                             | 5 to 10 in. H2O       | 15 in. H2O maximum                                              | 100 and 110 %                |
| Alternator bearing         | DL-1                                                             | 130 to 160 deg F      | 185 deg F maximum                                               | 100 and 110 %                |
| Raw water at inlet         | DL-1, WF-1 / 2, PG-3 / 4                                         | 85 deg F, 75 gpm      | 80 to 90 deg F, 73 to 77 gpm, 15 to 40 psi                      | 0 to 110 %                   |

The limits above are passed before the panel alarms: jacket water 200 against 205, oil 230 against 235, exhaust 1,020 against 1,050, oil pressure 50 against 45. Read the instruments, do not wait for an alarm. Data sheet fuel at 25, 50, 75 and 110 percent: 6.2, 10.9, 15.6 and 22.8 gal/h.

**Table 6C Witness and hold points (spec 4.13)**

| **Spec** | **Test**                       | **Step**        | **Buyer**    | **ABS**    | **When**           |
|----------|--------------------------------|-----------------|--------------|------------|--------------------|
| 4.4      | Insulation, cold and hot       | 6.1, 6.11       | W DG2, R DG1 | R          | Wed (DG1 Tue)      |
| 4.5      | Starting                       | 6.2             | W DG2, R DG1 | R          | Wed (DG1 Tue)      |
| 4.6      | Alarms                         | 6.3, 6.4        | W DG2, R DG1 | R          | Wed (DG1 Tue)      |
| 4.6      | Shutdowns, including overspeed | 6.3 proof, 6.12 | W both       | **H both** | Thu 09:20 to 10:20 |
| 4.7      | Load run, overload, vibration  | 6.6 to 6.8      | W DG2, R DG1 | R          | Wed (DG1 Tue)      |
| 4.8      | Regulation and droop           | 6.5 to 6.9      | W DG2, R DG1 | R          | Wed (DG1 Tue)      |
| 4.9      | Load transients                | 6.13            | W both       | **H both** | Thu 10:35 to 11:25 |
| 4.10     | Low power factor load          | 6.14            | W both       | **H both** | Thu 10:35 to 11:25 |
| 4.11     | Parallel operation             | 6.15 to 6.18    | W            | **H**      | Thu 11:55 to 13:40 |
| 4.12     | Inspection                     | 6.20            | W both       | R          | Thu 14:20 to 15:05 |

#### 7 Timetable, 26 to 30 October 2026

Shop hours are Monday to Thursday 07:00 to 17:30 and Friday 07:00 to 11:30. No running above 50 percent load before 07:30 or after 18:00. One set is worked at a time except in the parallel tests. Lunch is staggered during load runs.

**Monday 26 October, rig-in**

| **Time**       | **Step**   | **Work**                                                      | **Attending** |
|----------------|------------|---------------------------------------------------------------|---------------|
| 07:00 to 12:15 | \-         | Rig in through the north door. DG1 position A, DG2 position B | Crew          |
| 12:15 to 12:45 | \-         | Lunch                                                         | Crew          |
| 12:45 to 15:30 | 5.1 to 5.3 | Connect, fill and vent both sets. Fit instruments             | Crew          |
| 15:30 to 15:45 | 5.4        | Prove door and desk E-stops                                   | Crew          |
| 15:45 to 16:45 | 5.5, 6.4   | DG1 alarms, engine stopped. **Fill day tank 15:45 to 16:15**  | Crew          |
| 16:45 to 17:15 | 5.6        | Set for Tuesday. Both heaters off by 17:15                    | Crew          |

If Monday runs late, DG1 alarms go first on Tuesday. That uses the hour kept for an extension at 100 percent, so finish them on Monday if at all possible.

**Tuesday 27 October, DG1 (Buyer reviews sheets)**

| **Time**       | **Step**  | **Work**                                            | **Attending** |
|----------------|-----------|-----------------------------------------------------|---------------|
| 07:00 to 07:10 | \-        | Safety talk. DG1 charger isolator locked off        | Crew          |
| 07:10 to 07:30 | 6.1       | DG1 cold insulation, refit regulator                | Crew          |
| 07:30 to 07:55 | 6.2       | Six starts. Loop to 85 deg F after start 1          | Crew          |
| 07:55 to 08:35 | 6.3       | Shutdowns, crew proof. A01, A04, A09                | Crew          |
| 08:35 to 08:45 | 6.5       | No load, voltage range                              | Crew          |
| 08:45 to 10:15 | 6.6       | 25, 50 and 75 percent: start 08:45, 09:15 and 09:45 | Crew          |
| 10:15 to 14:15 | 6.7       | **100 percent**. Vibration about 12:15              | Crew          |
| 14:15 to 15:15 | 6.8       | **110 percent**                                     | Crew          |
| 15:15 to 15:30 | 6.9, 6.10 | Droop, cool down. Stop 15:30                        | Crew          |
| 15:30 to 15:45 | 6.11      | Hot insulation. **Fill day tank 15:35 to 16:05**    | Crew          |
| 15:45 to 16:30 | 6.4       | DG2 alarms, engine stopped, crew check              | Crew          |
| 16:30 to 17:00 | 5.6       | Set for Wednesday                                   | Crew          |

A 1 hour extension at 100 percent still fits: stop 16:30, hot insulation by 16:45, tank 16:35 to 17:05. The DG2 crew check then runs 16:45 to 17:30 while one man sets for Wednesday. One hour is the most the day can take.

**Wednesday 28 October, DG2**

| **Time**       | **Step**  | **Work**                                            | **Attending** |
|----------------|-----------|-----------------------------------------------------|---------------|
| 07:00 to 07:30 | \-        | Crew set-up. DG2 charger isolator locked off        | Crew          |
| 07:30 to 07:40 | \-        | L. Adams arrives 07:30. Safety talk                 | Buyer         |
| 07:40 to 07:55 | 6.1       | DG2 cold insulation, refit regulator                | Buyer W       |
| 07:55 to 08:20 | 6.2       | Six starts. Loop to 85 deg F after start 1          | Buyer W       |

… (the rest is in the original file)
