# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP-26-118\_Test\_Procedure.docx

[Open the file](output/TP-26-118_Test_Procedure.docx) · Word document, 417 KB

**MBV-200 manual balancing valve, NPS 2, drawing 48-2107 Rev E**

| Test request | TR-26-118, 11/05/2026               | Test window | 11/30 to 12/18/2026                                 |
|--------------|-------------------------------------|-------------|-----------------------------------------------------|
| Requested by | Hiroshi Larson, Product Engineering | Charge no.  | 26-4410-03                                          |
| Run by       | Dennis Fuller, Alexis Freeman       | Status      | For lab supervisor review, 11/12/2026               |
| Valves       | E2-001 to E2-006, heat code 26K4    | Planned     | 11/30 to 12/09/2026, then 7 working days in reserve |

|                               | **Name**       | **Signature** | **Date** |
|-------------------------------|----------------|---------------|----------|
| Prepared                      | Miguel Jordan  |               |          |
| Reviewed, lab supervisor      | Denise Hudson  |               |          |
| Approved, requesting engineer | Hiroshi Larson |               |          |

Do not start testing until all three have signed (LTS-014, 11.3).

**Contents**

[1 Purpose 2](#purpose)

[2 References 2](#references)

[3 Test articles 2](#test-articles)

[3.1 Which valve gets which test 2](#which-valve-gets-which-test)

[3.2 The valve 3](#the-valve)

[3.3 What the lab chose 4](#what-the-lab-chose)

[4 Equipment 4](#equipment)

[4.1 Rigs and fixtures 4](#rigs-and-fixtures)

[4.2 Instruments 5](#instruments)

[5 Setup 5](#setup)

[5.1 Pressures and relief settings 5](#pressures-and-relief-settings)

[5.2 HB-1, shell and seat 5](#hb-1-shell-and-seat)

[5.3 Loop 1 and Loop 2, flow 6](#loop-1-and-loop-2-flow)

[5.4 CR-2, torque and endurance 6](#cr-2-torque-and-endurance)

[5.5 HB-2, strength 6](#hb-2-strength)

[6 Procedure 7](#procedure)

[6.1 Rules for every test 7](#rules-for-every-test)

[6.2 Receiving check, all six valves (DS-1) 7](#receiving-check-all-six-valves-ds-1)

[6.3 Shell test, all six valves, HB-1 (DS-2) 7](#shell-test-all-six-valves-hb-1-ds-2)

[6.4 Seat test, all six valves, HB-1 (DS-3) 7](#seat-test-all-six-valves-hb-1-ds-3)

[6.5 Flow coefficient, E2-001, E2-002, E2-003, Loop 1 then Loop 2 (DS-4, DS-5) 8](#flow-coefficient-e2-001-e2-002-e2-003-loop-1-then-loop-2-ds-4-ds-5)

[6.6 Operating torque, E2-003, E2-001, E2-002, CR-2 (DS-6) 9](#operating-torque-e2-003-e2-001-e2-002-cr-2-ds-6)

[6.7 Memory stop, E2-003, Loop 2 (DS-7) 9](#memory-stop-e2-003-loop-2-ds-7)

[6.8 Endurance running, E2-001 and E2-002, CR-2 (DS-8.1) 10](#endurance-running-e2-001-and-e2-002-cr-2-ds-8.1)

[6.9 Endurance stops at 500, 1,000 and 1,500 cycles, CR-2 (DS-8.2 to DS-8.4) 10](#endurance-stops-at-500-1000-and-1500-cycles-cr-2-ds-8.2-to-ds-8.4)

[6.10 Repeat flow after endurance, E2-001 and E2-002, Loop 1 then Loop 2 (DS-9) 11](#repeat-flow-after-endurance-e2-001-and-e2-002-loop-1-then-loop-2-ds-9)

[6.11 Strength test, E2-006, HB-2 (DS-10) 11](#strength-test-e2-006-hb-2-ds-10)

[6.12 When testing is done 11](#when-testing-is-done)

[7 Acceptance 12](#acceptance)

[7.1 Limits 12](#limits)

[7.2 Checks on the data 12](#checks-on-the-data)

[8 Run order and time 13](#run-order-and-time)

[8.1 Day by day 13](#day-by-day)

[8.2 What to book 13](#what-to-book)

[8.3 What has to come before what 14](#what-has-to-come-before-what)

[9 Data sheets 14](#data-sheets)

#### Purpose

Since 2024 field service has had 14 complaints on Rev D valves in low-flow branches. Rev D passes most of its flow in the first two turns, so a small flow setting is hard to hold. On five returned valves the bonded seat disc had torn and the valve no longer shut off.

Rev E has a contoured plug, an O-ring seat seal, a coarser stem thread with longer travel (5 turns, was 4) and a new body casting with the downstream readout port moved. This work finds out whether Rev E can be released. Each test answers a question from the request:

Table 1. What each test answers

| **Question**                                                                             | **Answered by**                                                         | **Valves**                                    |
|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|-----------------------------------------------|
| 1\. Does the new body casting hold pressure with the margin required?                    | Shell test at 1.5 times, and strength test at 3 times, working pressure | All six; E2-006                               |
| 2\. Does the O-ring seat shut off, new and after service cycling?                        | Seat test when new and after 500, 1,000 and 1,500 cycles                | All six; E2-001, E2-002                       |
| 3\. Does the valve follow the predicted Cv curve at every half turn?                     | Flow coefficient, line taps                                             | E2-001, E2-002, E2-003                        |
| 4\. Is it still a drop-in for Rev D at full open?                                        | Full open Cv against the 2021 Rev D mean                                | E2-001, E2-002, E2-003                        |
| 5\. Are the readout ports consistent enough for one published port Cv table?             | Flow coefficient, readout ports                                         | E2-001, E2-002, E2-003                        |
| 6\. Is handwheel torque acceptable, and does the memory stop return to the same setting? | Operating torque; memory stop                                           | E2-001, E2-002, E2-003; memory stop on E2-003 |

#### References

| **Document**                                    | **What it was used for**                                                     |
|-------------------------------------------------|------------------------------------------------------------------------------|
| TR-26-118, Engineering Test Request, 11/05/2026 | Objectives, quantities, predicted Cv, limits beyond the drawing and standard |
| 48-2107 Rev E, 2 sheets, ECR-26-207, 09/30/2026 | Ratings, seating torque, torque limit, travel                                |
| LTS-014 Rev F, effective 02/17/2025             | Test methods, hold times, test pressure factors, time allowances             |
| TR-21-063, Rev D flow data, 07/2021             | Full open Cv baseline for Rev D                                              |
| Lab equipment list, as of 11/09/2026            | Rigs, instruments, ranges, calibration dates                                 |

The numbers you need from these are in this procedure. You do not need to open them to run the work.

#### Test articles

##### Which valve gets which test

All six valves are the same build, heat code 26K4. Work across each row from left to right.

Table 2. Serial numbers and tests, in order

| **Serial no.** | **Shell** | **Seat** | **Flow, 0.5 to 5.0 turns** | **Torque** | **Memory stop** | **Endurance, 1,500 cycles** | **Repeat flow** | **Strength** |
|----------------|-----------|----------|----------------------------|------------|-----------------|-----------------------------|-----------------|--------------|
| **E2-001**     | Yes       | Yes      | Yes                        | Yes        | \-              | Yes                         | Yes             | \-           |
| **E2-002**     | Yes       | Yes      | Yes                        | Yes        | \-              | Yes                         | Yes             | \-           |
| **E2-003**     | Yes       | Yes      | Yes                        | Yes        | Yes             | \-                          | \-              | \-           |
| **E2-004**     | Yes       | Yes      | \-                         | \-         | \-              | \-                          | \-              | \-           |
| **E2-005**     | Yes       | Yes      | \-                         | \-         | \-              | \-                          | \-              | \-           |
| **E2-006**     | Yes       | Yes      | \-                         | \-         | \-              | \-                          | \-              | Yes          |

E2-004 and E2-005 are held as spares after the seat test. Do not swap one in for a failed valve unless Hiroshi Larson agrees.

##### The valve

(picture: Section drawing of the MBV-200 valve with numbered parts and flow from left to right)

Figure 1. Section through the valve, shown closed (from 48-2107 Rev E, sheet 1). 1 body, 2 bonnet, 3 plug, 4 stem, 5 seat O-ring, 6 stem O-rings, 7 bonnet O-ring, 8 handwheel, 9 memory stop screw, 10 readout ports.

- **Direction.** Clockwise closes. Flow goes with the arrow on the body, so pressure is under the plug.

- **Travel.** Closed to full open is 5.0 turns. The drawing tolerance allows 4.9 to 5.1. Rev D opened only 4.0 turns, so do not go by older MBV-200 habits.

- **Reading the setting.** Read whole turns on the stem sleeve below the handwheel and tenths on the handwheel scale at the bonnet index. 2.5 turns reads 2 on the sleeve and 5 on the scale. In this procedure that is written “2 / 5”.

- **Memory stop.** The 3/32 hex screw in the center of the handwheel limits opening only. The valve must still close fully with it set.

(picture: Handwheel scale with ten numbered divisions per turn and index mark on the bonnet)

Figure 2. Handwheel scale from above (from 48-2107 Rev E, sheet 2). Each number is 0.1 turn.

##### What the lab chose

The request and the standard leave these to the lab. The reasons are here so they can be challenged at review.

Table 3. Lab choices

| **Choice**                                                            | **Why**                                                                                                                                                  |
|-----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **E2-001, E2-002, E2-003** for flow and torque                        | First three serial numbers. All six valves are the same build.                                                                                           |
| **E2-001 and E2-002** for endurance, both stations of CR-2 together   | 16.7 running hours for the pair instead of 33.3 one after the other.                                                                                     |
| **E2-003** for the memory stop                                        | It is the flow valve that does not go to endurance, so this test does not hold up CR-2 and no stop screw is set on a cycled valve.                       |
| **E2-006** for strength                                               | The valve is scrap afterward. This keeps all three flow-tested valves whole in case a Cv has to be rechecked.                                            |
| **Loop 1 up to 2.0 turns, Loop 2 from 2.5 turns**                     | 2.5 turns at 10 psid needs 48.7 gpm, more than FM-14 and Loop 1 can take. At 2.0 turns the 2.5 psid point is 16.1 gpm, below the 20 gpm floor for FM-21. |
| **FM-09 at 0.5 turn, FM-14 at 1.0 to 2.0 turns**                      | At 0.5 turn the first two points are under the 4 gpm floor for FM-14. At 1.0 turn the third point is over the top of FM-09.                              |
| **Memory stop on Loop 2**                                             | 34.4 gpm at 2.5 turns and 5 psid is in range, and Loop 2 is already set up that day.                                                                     |
| **Third point at 4.5 and 5.0 turns set by flow, 121.0 to 123.5 gpm**  | 10 psid would need 136 and 149 gpm. Loop 2 may not go over 95% of 130 gpm, which is 123.5. The lower end of the band is the lab’s.                       |
| **Shell test all six, then seat test all six**                        | One gauge and relief change instead of one per valve.                                                                                                    |
| **Seat tests at endurance stops on CR-2**                             | LTS-014 allows it, and the valves stay mounted.                                                                                                          |
| **200 to 210 psig** inlet for torque and endurance                    | LTS-014 gives no tolerance here. This is the same -0 / +5% as the pressure tests.                                                                        |
| **Transmitter zero within ±0.03 psid, handwheel within 1/4 division** | LTS-014 gives no number for either. 0.03 psid is about 0.6% on Cv at 2.5 psid.                                                                           |
| **Relief set points** in Section 5.1                                  | Above the test band so the relief does not weep, and under the 110% ceiling.                                                                             |

#### Equipment

##### Rigs and fixtures

| **ID**     | **What it is**                                                                                       | **Use in this job**                 |
|------------|------------------------------------------------------------------------------------------------------|-------------------------------------|
| **HB-1**   | Hydrostatic bench, hand pump, shielded, 0-600 psig, relief 50-700 psig                               | Shell and seat                      |
| **HB-2**   | Hydrostatic bench, air-driven pump, locked burst enclosure, 100-5,000 psig, relief 200-5,500 psig    | Strength                            |
| **Loop 1** | Small water loop, 45 gpm maximum, chiller 75 ± 5 °F, with test section TS-2A                         | Flow, 0.5 to 2.0 turns              |
| **Loop 2** | Medium water loop, 130 gpm maximum (do not exceed 123.5), chiller 75 ± 5 °F, with test section TS-2B | Flow, 2.5 to 5.0 turns; memory stop |
| **CR-2**   | Multi-turn endurance rig, 2 stations, 0-250 psig, 30 gpm at 200 psig                                 | Torque and endurance                |
| **RP-1**   | Readout port probe set, 2 probes with hoses and bleed valves                                         | DP-35 to the valve ports            |
| **FX-11**  | Blanking plug kit, NPS 2, with fill and vent valves                                                  | HB-1 and HB-2                       |
| **FX-18**  | 3/8 square drive adapter for MBV handwheels                                                          | TW-03 to the handwheel              |

Also have ready: 3/32 hex key, “VOID” stamp, reject tags, calculator with square root, NPS 2 elbow and short nipple.

##### Instruments

All are in calibration past the end of the test window (12/18/2026), and each expected reading falls in the part of the range LTS-014 allows.

Table 4. Instruments

| **ID**    | **Type**                            | **Range**    | **Used for**                             | **Expected reading**         | **Cal due** |
|-----------|-------------------------------------|--------------|------------------------------------------|------------------------------|-------------|
| **PG-12** | Pressure gauge                      | 0-600 psig   | Shell, HB-1                              | 450-472 psig (75-79%)        | 05/11/2027  |
| **PG-09** | Pressure gauge                      | 0-300 psig   | Seat, HB-1                               | 220-231 psig (73-77%)        | 06/22/2027  |
| **PG-15** | Pressure gauge                      | 0-1,500 psig | Strength, HB-2                           | 900-945 psig (60-63%)        | 02/18/2027  |
| **PT-11** | Pressure transducer                 | 0-300 psig   | CR-2 inlet, both stations                | 200-231 psig (67-77%)        | 08/03/2027  |
| **DP-32** | DP transmitter                      | 0-15 psid    | Line taps                                | 2.5-10 psid (17-67%)         | 07/15/2027  |
| **DP-35** | DP transmitter                      | 0-15 psid    | Readout ports                            | 2.5-12 psid (17-80%)         | 09/09/2027  |
| **FM-09** | Magnetic flowmeter                  | 0.3-8 gpm    | Loop 1, 0.5 turn                         | 2.5-5.1 gpm                  | 03/03/2027  |
| **FM-14** | Magnetic flowmeter                  | 2-40 gpm     | Loop 1, 1.0 to 2.0 turns                 | 5.4-32.3 gpm (4 minimum)     | 03/03/2027  |
| **FM-21** | Magnetic flowmeter                  | 15-200 gpm   | Loop 2                                   | 24.3-123.5 gpm (20 minimum)  | 03/04/2027  |
| **TW-03** | Torque wrench, dial, memory pointer | 0-75 in-lbf  | Seating and operating torque             | Up to 60 in-lbf (15 minimum) | 04/27/2027  |
| **TC-02** | RTD                                 | 32-212 °F    | Loop 1 water                             | 75 °F                        | 01/26/2027  |
| **TC-04** | RTD                                 | 32-212 °F    | Loop 2 water                             | 75 °F                        | 01/26/2027  |
| **TC-07** | RTD, handheld                       | 32-212 °F    | HB-1, HB-2, CR-2 water                   | 60-100 °F                    | 01/26/2027  |
| **SW-01** | Stopwatch                           | 0-10 hr      | Hold times                               | 1 to 3 min                   | 01/26/2027  |
| **DL-02** | Data logger                         | 4-20 mA      | Flow and both differentials, 1 reading/s | 30 readings a point          | 10/06/2027  |

**Do not use these two.** Both are still on the equipment list and look right for the job:

- **PG-07** (0-600 psig): calibration runs out 11/20/2026, before testing starts.

- **DP-33** (0-15 psid): calibration runs out 12/04/2026, before the repeat flow test on 12/09.

There is one TW-03, one DL-02 and one usable pair of 0-15 psid transmitters. Loop 1 and Loop 2 therefore cannot run at the same time, and TW-03 moves with the work.

#### Setup

##### Pressures and relief settings

Set and prove the relief valve at each rig **before a valve is mounted**. With the rig outlet blanked, raise the pressure slowly and read the gauge when the relief opens. Adjust until it opens inside the range below.

Table 5. Test pressures and relief settings, psig

| **Test**                    | **Rig** | **Read on** | **Aim for** | **Allowed** | **Hold** | **Set relief at** | **Must open between** |
|-----------------------------|---------|-------------|-------------|-------------|----------|-------------------|-----------------------|
| **Shell**                   | HB-1    | PG-12       | 460         | 450 - 472   | 3 min    | 485               | 475 - 495             |
| **Seat**                    | HB-1    | PG-09       | 225         | 220 - 231   | 2 min    | 237               | 233 - 242             |
| **Operating torque**        | CR-2    | PT-11       | 205         | 200 - 210   | \-       | 215               | 212 - 220             |
| **Endurance, valve closed** | CR-2    | PT-11       | 205         | 200 - 210   | \-       | 215               | 212 - 220             |
| **Seat, endurance stops**   | CR-2    | PT-11       | 225         | 220 - 231   | 2 min    | 237               | 233 - 242             |
| **Strength**                | HB-2    | PG-15       | 920         | 900 - 945   | 1 min    | 970               | 950 - 990             |

If the pressure falls below the allowed range during a hold, find out why, correct it at zero pressure, and start the hold again.

##### HB-1, shell and seat

1.  For the shell test, fit **PG-12** in the gauge port. Set the relief at **485 psig** and prove it opens between 475 and 495. Record it on DS-2.

2.  For the seat test, bleed to zero, change to **PG-09**, reset the relief to **237 psig** and prove it opens between 233 and 242. Record it on DS-3.

3.  Mount every valve with the **flow arrow pointing up**, so the inlet is the low end and air leaves at the outlet. Use an FX-11 kit: fill valve at the inlet and, for the shell test, vent valve at the outlet.

##### Loop 1 and Loop 2, flow

(picture: Piping diagram showing 48 inches of straight pipe upstream, 24 inches downstream, line taps to DP-32 and readout ports to DP-35)

Figure 3. Flow test piping, the same on both loops. Tap distances are from the valve ends.

4.  Fit the test section: **TS-2A in Loop 1, TS-2B in Loop 2**. Each gives 48 in. straight upstream and 24 in. downstream, with taps 4 in. upstream and 12 in. downstream of the valve ends.

5.  Connect **DP-32** to the line taps and **DP-35** to the readout ports through probe set RP-1. High side goes upstream on both.

6.  Wire the flowmeter, DP-32 and DP-35 to **DL-02** at **1 reading per second**. On Loop 1, change the logger input when you change from FM-09 to FM-14.

7.  On Loop 1 open only one meter leg: **FM-09** for 0.5 turn, **FM-14** for 1.0, 1.5 and 2.0 turns.

8.  Fill the loop, run it until no air shows, and let the chiller bring the water to **75 ± 5 °F**. Read TC-02 on Loop 1, TC-04 on Loop 2.

9.  Mount each valve with the arrow in the direction of flow and the handwheel up. Use the same position on both loops and for the repeat test.

##### CR-2, torque and endurance

10. With no valve mounted, set the relief at **215 psig**. On PT-11 it must open between 212 and 220.

11. Pipe each station so the supply comes in at the valve inlet and the outlet goes to the return.

12. For the seat tests the outlet has to be open, pointing up, and in view. If the station holds the valve level, fit an NPS 2 elbow and short nipple at the outlet, open end up, in place of the return line.

13. Program the drive: **20 rpm**, dwell **5 s** at each end, clutch **50 in-lbf**, travel from closed to that valve’s own full open reading on DS-1 (5.0 turns nominal).

##### HB-2, strength

14. Fit **PG-15** in view of the camera. Set the relief at **970 psig** and prove it opens between 950 and 990.

15. Check that the remote pump control, camera and door lock work before mounting the valve.

#### Procedure

##### Rules for every test

- Water only, 60 to 100 °F. Record the temperature on every data sheet.

- Safety glasses at all rigs. Stay behind the shield until pressure is holding.

- Never put pressure on a valve with air trapped in it. Never tighten a fitting under pressure. Bleed to zero and open the vent before you break any connection.

- Test the valves as received. Do not adjust, grease or retighten anything between tests. That includes the bonnet and the handwheel scale.

- **If a valve fails any limit, stop testing that valve.** Bleed down, tag it, fill in DS-11, and tell Denise Hudson and Hiroshi Larson. Nothing more is done to that valve until Hiroshi says so. Carry on with the others.

- Do not take any valve apart. Hiroshi wants a call before anything is cut open.

##### Receiving check, all six valves (DS-1)

1.  Find the serial number stamped on the inlet hex, **E2-001 to E2-006**. Check the body casting for heat code **26K4**, “MBV-200”, “300 WOG” and the flow arrow.

2.  With TW-03 and adapter FX-18, close the valve to **50 in-lbf** (45 to 55 allowed). The handwheel should read **0** within 1/4 division. Write down what it reads. If it is off by more, do not move the handwheel on the stem. Call Denise.

3.  Open the valve to its stop and write down the reading. It should be between **4.9 and 5.1 turns**. If it stops short, look at whether the memory stop screw has been left set. Backing that screw out is the one adjustment allowed here. Record it.

##### Shell test, all six valves, HB-1 (DS-2)

4.  Have HB-1 set up for the shell test (step 5.2.1: PG-12, relief 485 psig).

5.  Open the valve to **2.5 turns (2 / 5)**. Mount it arrow up with both ends blanked.

6.  Fill from the inlet with the top vent open until water runs out with no bubbles. Close the vent. Dry the outside of the valve.

7.  Raise to **225 psig**. Look over the body, bonnet joint, stem and readout ports.

8.  Raise to **460 psig** (450 to 472 allowed). Isolate the pump and start SW-01. Hold **3 minutes**.

9.  **Pass:** no visible leakage through the body, bonnet joint, stem seal or fittings, and no visible permanent deformation. If a blanking plug leaks, that is the rig and not the valve: bleed down, fix it, and start the hold again.

10. Bleed to zero, open the vent, remove the valve. Repeat for the next serial number.

##### Seat test, all six valves, HB-1 (DS-3)

11. Change HB-1 over to the seat test (step 5.2.2: PG-09, relief 237 psig).

12. Mount the valve arrow up, inlet blanked, **outlet open to the air**. Open it to 2.5 turns and fill from the inlet until water with no bubbles comes up to the outlet lip. This clears the air from under the plug.

13. Close the valve with TW-03 to **50 in-lbf**. Top up the outlet with water to the lip.

14. Raise the inlet to **225 psig** (220 to 231 allowed) and isolate the pump. Wait until the water at the lip is still and no bubbles rise from the bonnet space.

15. Start SW-01 and hold **2 minutes**. Watch the lip.

16. **Pass:** no visible leakage. With a soft seat, any rise or overflow at the lip is a failure.

17. Bleed to zero and remove the valve. E2-004 and E2-005 are now spares. E2-006 waits for strength.

##### Flow coefficient, E2-001, E2-002, E2-003, Loop 1 then Loop 2 (DS-4, DS-5)

Run all three valves on Loop 1, then all three on Loop 2. At each point you **set the line tap differential on DP-32 with the loop controls**. The flow in the table is only what to expect. Never move the handwheel to get a flow. The 5.0 turn setting means against the open stop, even if the scale reads a little under or over 5.0. Do steps 6.5.1 to 6.5.11 for each valve on each loop.

Table 6. Loop 1 points

| **Turns open** | **Sleeve / scale** | **Flow meter** | **Point** | **Line ΔP on DP-32, psid** | **Allowed, psid** | **Flow, gpm** | **Expect on DP-35, psid** |
|----------------|--------------------|----------------|-----------|----------------------------|-------------------|---------------|---------------------------|
| **0.5**        | 0 / 5              | FM-09          | 1         | **2.5**                    | 2.38 - 2.62       | 2.53          | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 3.58          | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 5.06          | 10.0 - 12.0               |
| **1.0**        | 1 / 0              | FM-14          | 1         | **2.5**                    | 2.38 - 2.62       | 5.38          | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 7.60          | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 10.8          | 10.0 - 12.0               |
| **1.5**        | 1 / 5              | FM-14          | 1         | **2.5**                    | 2.38 - 2.62       | 9.80          | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 13.9          | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 19.6          | 10.0 - 12.0               |
| **2.0**        | 2 / 0              | FM-14          | 1         | **2.5**                    | 2.38 - 2.62       | 16.1          | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 22.8          | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 32.3          | 10.0 - 12.0               |

If any Loop 1 reading falls outside **0.8 to 8 gpm on FM-09** or **4 to 40 gpm on FM-14**, do not take the point. Call Denise.

**Never go above 123.5 gpm on Loop 2.** At 4.5 and 5.0 turns the third point is set by flow: bring FM-21 to between 121.0 and 123.5 gpm and record whatever DP-32 reads. If any other setting reaches 123.5 gpm before 9.50 psid, take its third point the same way. If DP-32 reaches 10 psid first, take the point at 10 psid. Below 20 gpm on FM-21, do not take the point. Call Denise.

Table 7. Loop 2 points (FM-21)

| **Turns open** | **Sleeve / scale** | **Flow meter** | **Point** | **Line ΔP on DP-32, psid** | **Allowed, psid** | **Flow, gpm**     | **Expect on DP-35, psid** |
|----------------|--------------------|----------------|-----------|----------------------------|-------------------|-------------------|---------------------------|
| **2.5**        | 2 / 5              | FM-21          | 1         | **2.5**                    | 2.38 - 2.62       | 24.3              | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 34.4              | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 48.7              | 10.0 - 12.0               |
| **3.0**        | 3 / 0              | FM-21          | 1         | **2.5**                    | 2.38 - 2.62       | 34.5              | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 48.7              | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 68.9              | 10.0 - 12.0               |
| **3.5**        | 3 / 5              | FM-21          | 1         | **2.5**                    | 2.38 - 2.62       | 46.3              | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 65.5              | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 92.7              | 10.0 - 12.0               |
| **4.0**        | 4 / 0              | FM-21          | 1         | **2.5**                    | 2.38 - 2.62       | 58.5              | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 82.7              | 5.0 - 6.0                 |
|                |                    |                | 3         | **10**                     | 9.50 - 10.50      | 117.0             | 10.0 - 12.0               |
| **4.5**        | 4 / 5              | FM-21          | 1         | **2.5**                    | 2.38 - 2.62       | 68.0              | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 96.2              | 5.0 - 6.0                 |
|                |                    |                | 3         | **about 8.2**              | set by flow       | **121.0 - 123.5** | 8.2 - 9.9                 |
| **5.0**        | 5 / 0              | FM-21          | 1         | **2.5**                    | 2.38 - 2.62       | 74.3              | 2.5 - 3.0                 |
|                |                    |                | 2         | **5**                      | 4.75 - 5.25       | 105.1             | 5.0 - 6.0                 |
|                |                    |                | 3         | **about 6.9**              | set by flow       | **121.0 - 123.5** | 6.9 - 8.3                 |

18. Mount the valve in the test section and connect the DP-32 and DP-35 lines. Open the valve, fill, and bleed all four sensing lines until no air shows.

19. Stop the flow. Read both transmitters at no flow. Each must read **0 within ±0.03 psid**. Bleed again and re-zero if not. Record both.

20. Close the valve with TW-03 to **50 in-lbf** and record the handwheel reading.

21. From fully closed, open to the first setting in the table, line on line. If you go past the mark, close the valve and come up again.

22. Adjust the loop until DP-32 reads the first differential. Hold it steady for **60 seconds**.

23. Log flow, DP-32 and DP-35 for **30 seconds at 1 reading per second**. Write the three averages on the data sheet.

24. Without touching the handwheel, do the second and third points the same way.

25. Work out both coefficients for each point: **Cv = flow ÷ √(DP-32)** and **port Cv = flow ÷ √(DP-35)**. Average the three. If any one of the three is more than **2%** from its average, do the whole setting again from step 6.5.4.

26. Compare the average Cv with the limits on the data sheet. Out of limits is a failure.

27. Close the valve by hand to 0 and go to the next setting. Repeat steps 6.5.4 to 6.5.9.

28. After the last setting, stop the flow and read both zeros again. If either is off by more than **0.03 psid**, tell Denise before you remove the valve. Those points may have to be repeated.

29. When all three valves have been on both loops, fill in **DS-5**: Cv against prediction, port Cv against the three-valve average, and full open against Rev D. **Do this before endurance starts.** If anything is out of limits, call Hiroshi first, because cycling cannot be undone.

##### Operating torque, E2-003, E2-001, E2-002, CR-2 (DS-6)

Run **E2-003 first**, then take it off for the memory stop test. Then run E2-001 on station 1 and E2-002 on station 2 and leave them mounted for endurance. Do **one valve at a time**, with the other station shut off. At 0.5 turn a valve passes about 23 gpm at 200 psid, and the rig supplies 30.

30. Have CR-2 set up with the relief at 215 psig (step 5.4.1). Mount the valve, fill it, and flush with the valve open until no air shows. The drive is not connected.

31. Close the valve with TW-03 to **50 in-lbf**. Bring the inlet to **205 psig** (200 to 210 allowed) on PT-11, outlet open to the return. Wait **1 minute**.

32. Set the TW-03 pointer to zero. Turn counterclockwise, slow and steady, until the plug breaks loose. Record **(a) breakaway**.

33. Reset the pointer and keep opening to **0.5 turn (0 / 5)**. Record **(b) highest running torque, opening**. Check that PT-11 still reads at least 200 psig. Do not open past 0.5 turn: the rig cannot hold 200 psig much beyond it.

34. Reset the pointer and close. Read it just before the plug touches the seat, when the torque starts to climb. Record **(c) highest running torque, closing**.

35. Repeat steps 6.6.2 to 6.6.5 until you have **three strokes**.

36. **Pass:** the highest of the nine readings is **60 in-lbf or less**. TW-03 is only good down to 15 in-lbf, so write a lower reading as “under 15”.

37. If E2-001 or E2-002 passes but breaks loose at **more than 50 in-lbf**, tell Denise before endurance. The CR-2 clutch is set at 50 and may not open that valve.

##### Memory stop, E2-003, Loop 2 (DS-7)

38. Mount E2-003 in Loop 2, bleed and zero as in steps 6.5.1 and 6.5.2.

39. From fully closed, open to **2.5 turns (2 / 5)**. With the 3/32 hex key, turn the memory stop screw in until it just touches. Do not force it.

40. Set DP-32 to **5.0 psid** (4.75 to 5.25). Expect about **34.4 gpm** on FM-21. Hold steady 60 seconds, average 30 seconds. This is the **first reading**.

41. Close the valve with TW-03 to **50 in-lbf**. The scale should come back to its zero reading on DS-1. If the stop screw keeps the valve from closing, that is a failure.

42. Open gently until the stop is felt. Do not set the handwheel by eye, let the stop do it. Write down the scale reading. Set 5.0 psid again and take Cv as in step 6.7.3.

43. Repeat steps 6.7.4 and 6.7.5 until you have **five reopenings**.

44. **Pass:** each of the five Cv values is within **±3%** of the first reading. Check both zeros, remove the valve, and leave the stop as set.

##### Endurance running, E2-001 and E2-002, CR-2 (DS-8.1)

**1,500 cycles, in three blocks of 500.** One cycle is full open, closed, full open: 10 turns at 20 rpm plus two 5 s dwells, or 40 seconds. A block takes 5 hours 34 minutes, so one block and its stop fill a day. The rig does not run unattended, and does not run more than 7 hours in a day.

45. Check DS-5 and DS-6 are complete and within limits for both valves.

46. E2-001 is on station 1, E2-002 on station 2. Connect the drives and check the program from step 5.4.4: 20 rpm, 5 s dwell at each end, clutch 50 in-lbf. Set both counters to **0**.

47. With both valves closed, bring the inlet to **205 psig** (200 to 210). It drops as the valves open. That is normal. Read it only when the valves are closed.

48. Start both stations. Time the first 10 cycles with SW-01. They should take **6 min 40 s**. If they are more than 20 s off, stop and check speed, turns and dwell.

49. Every hour write down both counters, the inlet pressure with the valves closed, the water temperature and any leakage. Expect **90 cycles an hour**.

50. Stop the drive at once for outside leakage, a counter that has stopped moving, or a clutch that slips when the valve **opens**. At the closed end the clutch is meant to slip. The drawing allows up to 60 in-lbf to break loose and the clutch is set at 50, so a valve can be within limits and still stall the drive. **Do not turn the clutch up.** Call Denise.

51. Stop at **500, 1,000 and 1,500** cycles and do the checks in Section 6.9. Do not set the counters back to 0 between blocks.

##### Endurance stops at 500, 1,000 and 1,500 cycles, CR-2 (DS-8.2 to DS-8.4)

52. Stop the drive with both valves full open. Stop the pump and bleed to zero. Record both counters. Take the drives off the handwheels.

53. Close both valves with TW-03 to **50 in-lbf** and record the handwheel readings. A small shift from 0 is worth knowing about. Do not correct it.

54. With both stations shut off from the supply, set the relief at **237 psig** and prove it opens between 233 and 242.

55. **Seat test, E2-001.** Open the outlet to the air, end up (step 5.4.3), and fill it with water to the lip. Do not wipe or flush the seat first. Raise the inlet to **225 psig** (220 to 231), let the water settle, and hold **2 minutes**. **Pass:** no visible leakage.

56. Bleed to zero and reconnect the outlet to the return. Do the same for **E2-002**.

57. Set the relief back to **215 psig** and prove it opens between 212 and 220.

58. **Operating torque, E2-001, then E2-002,** one at a time with the other station shut off. Do three strokes each, steps 6.6.2 to 6.6.5. **Pass:** highest reading 60 in-lbf or less.

59. If both valves pass, reconnect the drives and run the next block. If one fails, stop that valve only and make the call. The other station can go on.

60. After the 1,500 stop, bleed down and take both valves to the flow loops.

##### Repeat flow after endurance, E2-001 and E2-002, Loop 1 then Loop 2 (DS-9)

61. Set up Loop 1, then Loop 2, with the same test sections, meters and transmitters as before. The comparison depends on it.

62. Copy each valve’s average Cv at 1.0, 2.5 and 5.0 turns from DS-4 to DS-9 and work out the ±5% limits.

63. Run steps 6.5.1 to 6.5.11 at these settings only. Set the handwheel by its scale as it stands, even if the zero has shifted.

Table 8. Repeat flow points

| **Turns open** | **Sleeve / scale** | **Loop and meter** | **Point** | **Line ΔP on DP-32, psid** | **Allowed, psid** | **Flow, gpm**     | **Expect on DP-35, psid** |

… (the rest is in the original file)
