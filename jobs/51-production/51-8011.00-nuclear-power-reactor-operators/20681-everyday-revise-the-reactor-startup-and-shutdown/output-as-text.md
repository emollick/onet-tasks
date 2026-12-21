# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## APF-02A\_ROP-03\_Rev8.docx

[Open the file](output/APF-02A_ROP-03_Rev8.docx) · Word document, 46 KB

#### Part 1 – Identification

[TABLE]

#### Part 2 – Classification (AP-02 Section 6.0)

| **Does the revision…**                          | **Yes**       | **No**      |
|-------------------------------------------------|---------------|-------------|
| alter a limit, setting or acceptance criterion? | ☒             | ☐           |
| alter an action or the sequence of actions?     | ☒             | ☐           |
| alter a staffing or responsibility rule?        | ☒             | ☐           |
| implement a license amendment?                  | ☒             | ☐           |
| implement a design change?                      | ☒             | ☐           |
| **Overall classification**                      | ☒ Substantive | ☐ Editorial |

#### Part 3 – Description of Changes

[TABLE]

*Add rows as needed.*

#### Part 4 – Temporary Change Notices

| **TCN no.**  | **Status**         | **Disposition (incorporated / cancelled / expired)** | **New step(s), or reason**                                                                                                             |
|--------------|--------------------|------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| TCN-03-07-01 | Active             | Incorporated                                         | Steps 8.3.7.d and 8.4.5, and the flow column on Att. 2. Also carried into 8.5.2 (Part 3 item 16).                                      |
| TCN-03-07-02 | Expired 11/14/2025 | Expired. Not carried into Rev. 8.                    | It expired when WO 25-0417 closed. Recorder PR-1 now records Fuel Temp 2, so the 15-minute manual readings are not needed (AP-02 5.6). |

#### Part 5 – Comment Dispositions

[TABLE]

*Add rows as needed. Every open comment is listed.*

#### Part 6 – Biennial Review

| **No.** | **Review question**                                                  | **Yes** | **No** | **N/A** | **Remarks**                                                                                                                                                                                                                                          |
|---------|----------------------------------------------------------------------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Purpose and scope match how the procedure is used.                   | ☒       | ☐      | ☐       | Operation to 250 kW, no pulsing. No change needed.                                                                                                                                                                                                   |
| 2       | TS numbers, limits and definitions match the current or approved TS. | ☒       | ☐      | ☐       | Checked line by line against the Amendment 9 pages.                                                                                                                                                                                                  |
| 3       | Settings and equipment names match the installed equipment.          | ☒       | ☐      | ☐       | Settings checked against DCN 25-04 §3. The ARM-1 setting is from the RSO’s comment C-13; HP-07 itself was not checked.                                                                                                                               |
| 4       | Referenced documents are active and titles are correct.              | ☒       | ☐      | ☐       | Checked against the Controlled Document Index of 06/12/2026. ROP-02 and AOP-01 are also being revised (Part 7).                                                                                                                                      |
| 5       | Steps can be performed as written and are in the right order.        | ☒       | ☐      | ☐       | Desk review only. A walkthrough of Rev. 8 at the console with WRL-1 is recommended before it takes effect.                                                                                                                                           |
| 6       | Text and attachments agree with each other.                          | ☒       | ☐      | ☐       | One open point: Att. 1 D has no line for non-secured experiments in their most reactive state (TS 3.1.2(b)). Rev. 7 had none either. With current rod worths, SDM is at least \$1.10 before any such allowance, which leaves \$0.60 above the limit. |
| 7       | Cross-references are correct.                                        | ☒       | ☐      | ☐       | All step, section, table and attachment references checked after renumbering.                                                                                                                                                                        |
| 8       | Wording follows AP-02 Sections 2.0 to 4.0.                           | ☒       | ☐      | ☐       | Multi-action steps split. Notes and cautions contain no actions.                                                                                                                                                                                     |
| 9       | All active TCNs and open comments have been dispositioned.           | ☒       | ☐      | ☐       | 2 TCNs (Part 4) and 16 comments (Part 5).                                                                                                                                                                                                            |

#### Part 7 – Other Documents and Training Affected

[TABLE]

#### Part 8 – Review and Approval

| **Role**                                                              | **Signature** | **Date** |
|-----------------------------------------------------------------------|---------------|----------|
| Originator                                                            |               |          |
| 10 CFR 50.59 screen no. \_\_\_\_\_\_\_\_\_\_\_\_ (Reactor Supervisor) |               |          |
| Reactor Supervisor                                                    |               |          |
| Radiation Safety Officer                                              |               |          |
| RSC Chair (substantive changes)                                       |               |          |
| Facility Director                                                     |               |          |
| Document Control – effective date / next review date                  |               |          |

## ROP-03\_Rev8.docx

[Open the file](output/ROP-03_Rev8.docx) · Word document, 49 KB

**ROP-03**

**REACTOR STARTUP, STEADY-STATE OPERATION AND SHUTDOWN**

Revision 8

|     | **Approval**                   | **Name**                             | **Signature** | **Date** |
|-----|--------------------------------|--------------------------------------|---------------|----------|
|     | Prepared by                    | J. Crabtree, Senior Reactor Operator |               |          |
|     | Reactor Supervisor             | L. Hayes                             |               |          |
|     | Reactor Safety Committee Chair | C. Yazzie                            |               |          |
|     | Facility Director              | A. Ward                              |               |          |

|     | **Use category** | **Procedure type**                  | **Review period** | **Next review due** |
|-----|------------------|-------------------------------------|-------------------|---------------------|
|     | Continuous Use   | Substantive – RSC approval required | 2 years           |                     |

#### 1.0 PURPOSE

1.1 This procedure gives the steps for starting up the Hamilton Ridge TRIGA Reactor (HRTR), operating it at steady-state power, and shutting it down and securing it.

#### 2.0 SCOPE

2.1 This procedure applies to all steady-state operation of the HRTR up to the licensed power of 250 kW (thermal). The HRTR is not licensed for pulsing.

2.2 This procedure does not cover the daily checkout (ROP-02), control rod calibration (ROP-05), thermal power calibration (ROP-06), fuel movement (ROP-07) or experiment handling (ROP-08).

#### 3.0 REFERENCES

3.1 Facility Operating License R-188 and Technical Specifications (TS), through Amendment 9

3.2 HRTR Safety Analysis Report, Chapters 4, 5 and 7

3.3 10 CFR 50.54(i) through (m)(1), Conditions of Licenses (operator staffing)

3.4 ROP-02, Daily Startup Checkout

3.5 ROP-05, Control Rod Calibration and Reactivity Measurements

3.6 ROP-06, Thermal Power Calibration

3.7 ROP-07, Fuel Handling and Inspection

3.8 ROP-08, Experiment and Radiography Operations

3.9 ROP-11, Console Logbook

3.10 AOP-01, Response to Abnormal Reactor Conditions

3.11 HP-07, Fixed Radiation Monitors: Operation and Alarm Settings

#### 4.0 DEFINITIONS

4.1 **Reactor Secured** (TS 1.0) – The reactor is secured when all of the following are met:

> a\. All control rods are fully inserted.
>
> b\. The console key switch is in the OFF position and the key is removed from the lock.
>
> c\. No work is in progress involving core fuel, core structure, installed control rods, or control rod drives unless the drives are physically decoupled from the control rods.

d\. No experiments are being moved or serviced that have, on movement, a reactivity worth exceeding the maximum value allowed for a single experiment, or \$1.00, whichever is smaller.

4.2 **Reactor Shutdown** (TS 1.0) – The reactor is subcritical by at least \$1.00 in the reference core condition, with the reactivity worth of all installed experiments included.

4.3 **Core Excess** (TS 3.1.3) – The reactivity available above critical, in the reference core condition, if all control rods were fully withdrawn.

4.4 **Shutdown Margin (SDM)** (TS 3.1.2) – The reactivity by which the reactor would be subcritical in the reference core condition with the most reactive control rod fully withdrawn and the other rods fully inserted, irradiation facilities and experiments in place, and all non-secured experiments in their most reactive state.

4.5 **Reference Critical Position** – Safety rod full out, Reg rod at 500, Shim rod at the position that holds the reactor just critical at 5 W. Rod positions are read in drive units, 000 (full in) to 1000 (full out).

4.6 **Reference Core Condition** (TS 1.0) – The condition of the core when it is at ambient temperature (cold) and the reactivity worth of xenon is negligible (less than \$0.30).

#### 5.0 STAFFING

5.1 Whenever the reactor is not secured, the following shall be met \[TS 6.1.3\]:

> a\. A licensed Reactor Operator (RO) or Senior Reactor Operator (SRO) is at the console.
>
> b\. A second person is at the facility who can shut down the reactor and carry out prescribed written instructions.

c\. An SRO is at the facility or on call, and can be reached and be at the facility within 30 minutes. On-call SROs are on the posted call list.

5.2 An SRO shall be present at the facility for \[TS 6.1.3\]:

> a\. the first startup and approach to power of the day;
>
> b\. recovery from an unplanned or unscheduled shutdown, or from an unplanned significant reduction in power;

c\. any relocation of fuel or a control rod within the core (ROP-07);

> d\. movement of any experiment with a reactivity worth greater than \$1.00.

5.3 A trainee may operate the controls only under the direct supervision of a licensed operator at the console.

#### 6.0 PRECAUTIONS AND LIMITATIONS

6.1 Steady-state power shall not exceed 250 kW \[TS 3.1.1\].

6.2 Core excess shall not exceed \$3.00 \[TS 3.1.3\]. SDM shall be at least \$0.50 \[TS 3.1.2\].

6.3 WRL-1, the Linear Channel, the Percent Power Channel and at least one Fuel Temperature Channel shall be operable before the reactor is started up \[TS 3.2.2\].

6.4 Reactor period shall not be shorter than 15 seconds (operating limit). A period of about 30 seconds is normal for raising power. WRL-1 blocks rod withdrawal at a period of 10 seconds and scrams the reactor at 3 seconds (Table 1).

6.5 Only one control rod shall be withdrawn at a time. An interlock prevents withdrawal of more than one rod \[TS 3.2.3\].

6.6 Pool water shall be kept within these limits during operation \[TS 3.3\]:

a\. bulk temperature no higher than 45 °C (113 °F);

> b\. level at least 16 ft above the top of the core;
>
> c\. conductivity no higher than 5 µS/cm, averaged over one month.

6.7 Pool temperature shall be recorded at intervals of no more than 1 hour while the reactor is operating. The reactor is operating whenever it is not secured or shut down, so this includes the approach to critical and power changes \[TS 4.3\].

6.8 The reactor room exhaust fan, CAM-1 and ARM-1 shall be in service whenever the reactor is not secured. The reactor room shall be at negative pressure to the surrounding areas whenever the reactor is operating \[TS 3.5, TS 3.7.1\]. Alarm settings are given in HP-07.

6.9 The operator at the console shall scram the reactor whenever its safe condition is in doubt. No permission is needed.

6.10 If a TS limit is exceeded, the reactor shall be shut down and the SRO notified at once.

6.11 Scram, interlock and alarm settings are listed in Table 1.

**Table 1 – Scram, Interlock and Alarm Settings**

|     | **Function**                                                                 | **Channel**              | **Setting**                                 | **TS limit**     | **TS** |
|-----|------------------------------------------------------------------------------|--------------------------|---------------------------------------------|------------------|--------|
|     | Scram – high power                                                           | Linear                   | 108% (270 kW)                               | 110% (275 kW)    | 3.2.3  |
|     | Scram – high power                                                           | Percent Power            | 108% (270 kW)                               | 110% (275 kW)    | 3.2.3  |
|     | Scram – high fuel temperature                                                | Fuel Temp 1, Fuel Temp 2 | 450 °C                                      | 500 °C           | 3.2.3  |
|     | Scram – loss of detector high voltage                                        | Linear, Percent Power    | On loss                                     | On loss          | 3.2.3  |
|     | Scram – short period (PERIOD TRIP)                                           | WRL-1                    | 3 seconds                                   | None             | –      |
|     | Scram – WRL-1 fault: loss of high voltage or self-test failure (NON-OPERATE) | WRL-1                    | On fault                                    | None             | –      |
|     | Scram – manual                                                               | Console pushbutton       | –                                           | Required         | 3.2.3  |
|     | Scram – magnet power                                                         | Console key switch       | Key to OFF                                  | Required         | 3.2.3  |
|     | Interlock – low source count; blocks rod withdrawal (SOURCE INTLK)           | WRL-1                    | 4 cps                                       | 2 cps minimum    | 3.2.3  |
|     | Interlock – short period; blocks rod withdrawal (PERIOD INHIBIT)             | WRL-1                    | 10 seconds                                  | None             | –      |
|     | Interlock – one rod at a time                                                | Rod drive control        | –                                           | Required         | 3.2.3  |
|     | Alarm – pool temperature high                                                | TI-1                     | 40 °C                                       | 45 °C            | 3.3    |
|     | Alarm – pool level low                                                       | LS-1                     | 6 in. below normal (17 ft 6 in. above core) | 16 ft above core | 3.3    |
|     | Alarm – area radiation high                                                  | ARM-1                    | 5 mR/h                                      | –                | 3.7.1  |

#### 7.0 PREREQUISITES

7.1 ROP-02, Daily Startup Checkout, has been completed and signed today.

7.2 Staffing meets Section 5.0.

7.3 All experiments installed in the reactor are approved and listed on the run sheet (ROP-08).

7.4 No maintenance is open and no tags are hung that prevent operation.

7.5 The cause of any unplanned shutdown since the last run has been resolved and an SRO has authorized restart (Section 8.7).

#### 8.0 PROCEDURE

##### 8.1 Preparation for Startup

8.1.1 **ENTER** the date, run number and operator names on Attachment 1.

8.1.2 **VERIFY** that the neutron source is in its core position.

8.1.3 **VERIFY** that the Safety, Shim and Reg rods are full in (DOWN lights lit, positions at 000).

8.1.4 **VERIFY** that WRL-1 is energized.

8.1.5 **VERIFY** that WRL-1 reads at least 4 cps (interlock setting; the TS minimum is 2 cps) and the SOURCE INTLK light is off \[TS 3.2.3\].

8.1.6 **PLACE** the Linear Channel range switch on the 10 W range.

8.1.7 **VERIFY** that the reactor room exhaust fan, CAM-1 and ARM-1 are in service \[TS 3.5, TS 3.7.1\].

8.1.8 **RECORD** the channel, pool and fuel temperature readings on Attachment 1.

***NOTE***

On the morning after a full day at 250 kW, leftover xenon can put the critical Shim position \$0.20 to \$0.25 above the estimate. This is expected. The \$0.30 criterion in step 8.2.8 is not changed by it.

8.1.9 **RECORD** the estimated critical Shim position on Attachment 1, using the last Reference Critical Position.

8.1.10 **TURN** the console key switch to ON.

***NOTE***

WRL-1 trips latch. The console scram will not clear until WRL-1 has been reset.

8.1.11 **PRESS** the TRIP RESET pushbutton on the WRL-1 drawer.

8.1.12 **PRESS** the console SCRAM RESET pushbutton.

8.1.13 **VERIFY** that all scram lights are off, including PERIOD TRIP and NON-OPERATE on the WRL-1 drawer.

8.1.14 **ANNOUNCE** the startup over the facility intercom.

##### 8.2 Approach to Critical

***NOTE***

Below about 20 cps the WRL-1 period display is jumpy. It is not usable until about 30 seconds after rod motion.

8.2.1 **WITHDRAW** the Safety rod to full out (1000).

8.2.2 **VERIFY** that the WRL-1 count rate levels off.

8.2.3 **WITHDRAW** the Reg rod to 500.

8.2.4 **VERIFY** that the WRL-1 count rate levels off.

8.2.5 **WITHDRAW** the Shim rod in steps of no more than 100 units.

8.2.6 **WAIT** for the WRL-1 count rate to level off after each Shim rod step, including the smaller steps in step 8.2.7.

8.2.7 ***WHEN*** the Shim rod is within 100 units of the estimated critical position, ***THEN*** **WITHDRAW** it in steps of no more than 25 units.

***CAUTION***

A critical position far from the estimate can mean an unplanned reactivity change.

8.2.8 ***IF*** the reactor goes critical with the Shim rod more than \$0.30 from the estimate, or is not critical by \$0.30 past it, ***THEN***:

a\. **STOP** withdrawing the Shim rod.

b\. **INSERT** the Shim rod to 000.

c\. **NOTIFY** the SRO before going on.

8.2.9 ***WHEN*** power rises steadily on a constant positive period with no rod motion, ***THEN*** **DECLARE** the reactor critical.

8.2.10 **ENTER** the time critical in the console logbook.

8.2.11 **ADJUST** the Shim rod, with the Reg rod at 500, to hold power level at 5 W on the Linear Channel.

8.2.12 **RECORD** the critical rod positions, pool temperature and time on Attachment 1.

8.2.13 **CALCULATE** core excess and SDM on Attachment 1, using the rod curves and the current rod worth record (ROP-05).

8.2.14 **VERIFY** that core excess is no more than \$3.00 \[TS 3.1.3\] and SDM is at least \$0.50 \[TS 3.1.2\].

##### 8.3 Raising Power

8.3.1 **OBTAIN** the SRO’s permission to raise power (first startup of the day).

8.3.2 **ANNOUNCE** the power level to be reached over the facility intercom.

***NOTE***

The PERIOD INHIBIT light comes on and rod withdrawal is blocked at a period of 10 seconds. The block clears on its own when the period is longer than 10 seconds.

8.3.3 **WITHDRAW** the Shim or Reg rod to set a period of about 30 seconds, and no shorter than 15 seconds.

8.3.4 **CHANGE** the Linear Channel range as power rises to keep the reading between 10% and 90% of scale.

8.3.5 **LEVEL** power at 1 kW.

8.3.6 **VERIFY** that WRL-1 and the Linear Channel agree within 20% of the Linear reading (at 1 kW, WRL-1 reads 0.32% to 0.48%).

8.3.7 ***IF*** the level on the run sheet is above 100 kW, ***THEN***:

a\. **RAISE** power to 100 kW.

b\. **HOLD** power at 100 kW for 5 minutes.

c\. **VERIFY** that the Linear and Percent Power Channels agree within 5% of full power (12.5 kW).

d\. ***BEFORE*** raising power above 100 kW, **VERIFY** that primary pump P-1 is running and primary flow on FI-1 is at least 120 gpm.

e\. **RAISE** power to the level on the run sheet, not to exceed 250 kW \[TS 3.1.1\].

8.3.8 ***IF*** the level on the run sheet is 100 kW or less, ***THEN***:

a\. **RAISE** power to the level on the run sheet.

b\. **VERIFY** that the Linear and Percent Power Channels agree within 5% of full power (12.5 kW).

8.3.9 **SET** the automatic power control demand to the level on the run sheet.

8.3.10 **PLACE** the mode switch in AUTO.

8.3.11 **RECORD** the time at power and the first set of readings on Attachment 2.

##### 8.4 Steady-State Operation

8.4.1 **MAINTAIN** power at the level on the run sheet, not to exceed 250 kW \[TS 3.1.1\].

8.4.2 **RECORD** the readings on Attachment 2 at intervals of no more than 1 hour \[TS 4.3\].

8.4.3 ***IF*** pool temperature reaches 40 °C (alarm setting), ***THEN***:

a\. **REDUCE** power.

b\. **NOTIFY** the SRO.

8.4.4 ***IF*** pool temperature cannot be kept below 45 °C (TS limit), ***THEN*** **SHUT DOWN** the reactor per Section 8.6 \[TS 3.3\].

8.4.5 ***IF*** primary flow on FI-1 falls below 120 gpm while power is above 100 kW, ***THEN***:

a\. **REDUCE** power to 100 kW or less.

b\. **NOTIFY** the SRO.

8.4.6 ***IF*** the Linear and Percent Power Channels differ by more than 5% of full power, ***THEN***:

a\. **CONTROL** power on the higher reading.

b\. **NOTIFY** the SRO (ROP-06).

8.4.7 ***BEFORE*** any experiment is moved, **VERIFY** that the move is allowed by the run sheet and ROP-08.

8.4.8 ***IF*** an abnormal condition occurs, ***THEN*** **GO TO** AOP-01.

8.4.9 ***WHEN*** the console operator changes, ***THEN***:

a\. **REVIEW** the console logbook, Attachment 2 and open alarms with the relief.

b\. **LOG** the turnover.

##### 8.5 Changing Power Level

8.5.1 **PLACE** the mode switch in MANUAL.

8.5.2 ***BEFORE*** raising power above 100 kW, **VERIFY** that primary pump P-1 is running and primary flow on FI-1 is at least 120 gpm.

8.5.3 ***IF*** raising power, ***THEN*** **WITHDRAW** the Shim or Reg rod to set a period no shorter than 15 seconds.

8.5.4 ***BEFORE*** raising power above 100 kW for the first time since startup:

a\. **HOLD** power at 100 kW for 5 minutes.

b\. **VERIFY** that the Linear and Percent Power Channels agree within 5% of full power (12.5 kW).

8.5.5 ***IF*** lowering power, ***THEN*** **INSERT** the Shim or Reg rod.

8.5.6 **CHANGE** the Linear Channel range as needed to keep the reading between 10% and 90% of scale.

8.5.7 **SET** the automatic power control demand to the new level.

8.5.8 **PLACE** the mode switch in AUTO.

8.5.9 **RECORD** the time, the new power level and the reason in the console logbook.

##### 8.6 Normal Shutdown

8.6.1 **ANNOUNCE** the shutdown over the facility intercom.

8.6.2 **PLACE** the mode switch in MANUAL.

8.6.3 **INSERT** the rods to full in, in this order:

a\. Shim rod

b\. Reg rod

c\. Safety rod

8.6.4 **VERIFY** that all three DOWN lights are lit and power is falling on WRL-1.

8.6.5 **RECORD** the shutdown time in the console logbook and on Attachment 3.

8.6.6 **PLACE** the Linear Channel range switch on the 10 W range.

8.6.7 ***IF*** the reactor was above 100 kW, ***THEN*** **RUN** primary pump P-1 for at least 30 minutes after shutdown.

8.6.8 ***IF*** the reactor will not be restarted within the hour, ***THEN*** **GO TO** Section 8.8.

##### 8.7 Scram or Unplanned Shutdown

8.7.1 **VERIFY** that all three DOWN lights are lit and power is falling on WRL-1.

8.7.2 ***IF*** any rod is not full in, ***THEN***:

a\. **PRESS** the manual SCRAM pushbutton.

b\. **DRIVE IN** the rod.

c\. **GO TO** AOP-01.

8.7.3 **RECORD** the time and all lit scram and alarm lights, including those on the WRL-1 drawer, in the console logbook.

8.7.4 **RECORD** the Linear, Percent Power, WRL-1 and fuel temperature readings at the time of the scram from recorder PR-1.

8.7.5 **NOTIFY** the SRO.

8.7.6 **DETERMINE** the cause of the shutdown with the SRO.

8.7.7 The reactor shall not be restarted until the cause is known and resolved, an SRO has authorized the restart in the console logbook, and an SRO is present at the facility \[TS 6.1.3\].

8.7.8 ***WHEN*** restart is authorized, ***THEN*** **GO TO** Section 8.1.

8.7.9 ***IF*** the reactor will not be restarted within the hour, ***THEN*** **GO TO** Section 8.8.

##### 8.8 Securing the Reactor

8.8.1 **VERIFY** that all three DOWN lights are lit.

8.8.2 **TURN** the console key switch to OFF and remove the key.

8.8.3 **RETURN** the key to the key cabinet.

8.8.4 **VERIFY** that no work is in progress on core fuel, core structure, installed control rods or coupled rod drives.

8.8.5 **VERIFY** that no experiment is being moved or serviced that is worth more than the single-experiment limit or \$1.00, whichever is smaller \[TS 1.0\].

8.8.6 **LOG** “Reactor secured” with the time in the console logbook (ROP-11).

8.8.7 **COMPLETE** Attachment 3.

#### 9.0 RECORDS

9.1 Attachments 1, 2 and 3 are filed with the run sheet and kept for at least 5 years \[TS 6.8.1\].

#### 10.0 ATTACHMENTS

10.1 Attachment 1, Startup Data Sheet

10.2 Attachment 2, Operating Readings

10.3 Attachment 3, Shutdown and Secure Checklist

#### 11.0 REVISION HISTORY

|     | **Rev.** | **Effective** | **Summary of change**                                                                                                                                                                                                                                       |
|-----|----------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     | 5        | 07/01/2020    | Biennial review. Added console turnover step. Editorial corrections.                                                                                                                                                                                        |
|     | 6        | 07/01/2022    | Biennial review. Revised estimated critical position criterion from \$0.50 to \$0.30. Added Attachment 3.                                                                                                                                                   |
|     | 7        | 07/01/2024    | Biennial review. Added exhaust fan, CAM-1 and ARM-1 to precautions and startup verification. Added steps 8.5.5 and 8.5.6. Updated rod worths to 01/2024 calibration.                                                                                        |
|     | 8        |               | Biennial review. Implemented License Amendment 9 and DCN 25-04 (WRL-1). Pool temperature limit lowered to 45 °C. Operating period limit changed from 10 to 15 seconds. Incorporated TCN-03-07-01 (primary flow check). Dispositioned comments C-01 to C-16. |

**ATTACHMENT 1 – STARTUP DATA SHEET**

| Date: \_\_\_\_\_\_\_\_\_\_\_\_ | Run no.: \_\_\_\_\_\_\_\_\_\_\_\_ | Console operator: \_\_\_\_\_\_\_\_\_\_\_\_ | SRO: \_\_\_\_\_\_\_\_\_\_\_\_ |
|--------------------------------|-----------------------------------|--------------------------------------------|-------------------------------|

**A. Readings before rod withdrawal (all rods full in)**

[TABLE]

**B. Critical data at 5 W**

| **Time critical** | **Safety** | **Reg** | **Shim** | **Pool temp (°C)** | **Difference from estimate (\$)** |
|-------------------|------------|---------|----------|--------------------|-----------------------------------|
|                   | 1000       | 500     |          |                    |                                   |

**C. Core excess (rod curves from ROP-05)**

[TABLE]

**D. Shutdown margin (rod worths from the current rod worth record, ROP-05)**

|     | **Rod worth record (no. and date)** | **Safety** | **Shim** | **Reg** | **Total rod worth** |
|-----|-------------------------------------|------------|----------|---------|---------------------|
|     |                                     | \$         | \$       | \$      | \$                  |

[TABLE]

Reviewed by SRO: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_

**ATTACHMENT 2 – OPERATING READINGS**

Record at intervals of no more than 1 hour while the reactor is operating \[TS 4.3\].

Date: \_\_\_\_\_\_\_\_\_\_\_\_ Run no.: \_\_\_\_\_\_\_\_\_\_\_\_

[TABLE]

Remarks: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**ATTACHMENT 3 – SHUTDOWN AND SECURE CHECKLIST**

|     | **No.** | **Item**                                                                                                                             | **Time / reading**                  | **Initials** |
|-----|---------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|--------------|
|     | 1       | Reactor shut down, all rods full in (DOWN lights lit)                                                                                |                                     |              |
|     | 2       | Linear Channel range switch on 10 W range                                                                                            |                                     |              |
|     | 3       | Primary pump P-1 run 30 minutes after shutdown (above 100 kW), then set per run sheet                                                |                                     |              |
|     | 4       | Console key switch OFF and key removed                                                                                               |                                     |              |
|     | 5       | Key returned to key cabinet                                                                                                          |                                     |              |
|     | 6       | No work in progress on core fuel, core structure, installed control rods or coupled rod drives                                       |                                     |              |
|     | 7       | No experiment being moved or serviced that is worth more than the single-experiment limit or \$1.00, whichever is smaller \[TS 1.0\] |                                     |              |
|     | 8       | Pool level and temperature at close of run                                                                                           | \_\_\_\_\_\_\_ ft \_\_\_\_\_\_\_ °C |              |
|     | 9       | Exhaust fan and CAM-1 left in service                                                                                                |                                     |              |
|     | 10      | “Reactor secured” entered in console logbook                                                                                         |                                     |              |

Console operator: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_ SRO review: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
