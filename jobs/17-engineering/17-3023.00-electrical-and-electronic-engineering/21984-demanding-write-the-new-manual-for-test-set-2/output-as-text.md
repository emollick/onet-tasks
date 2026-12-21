# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Patricia\_TS-2\_Decisions.docx

[Open the file](output/Note_to_Patricia_TS-2_Decisions.docx) · Word document, 40 KB

**Test Set 2: what to decide and what to get done**

**To:** Patricia Fields **From:** Test floor technician **Date:** January 12, 2026 **Re:** TM-02 Rev D

Rev D is ready for Ruth and Bruce. Checking it against the drawings and the event log turned up problems with units already tested, and some of them **cannot wait for Thursday**.

##### Before Thursday

1\. **Hold two units.** WT-25-422 (Leo Brick & Tile) ships **Wednesday 1/14**. WT-25-431 (Roanoke Die Cast) ships Friday 1/16. Their induced tests were held 18 seconds. They needed 40 and 30. The screen comes up at 18, which was right for the old MG set. Under QP-07 those tests do not count. Rerun the induced test only, full time, once Ruth agrees.

2\. **Tell Ruth today.** WT-25-409 (St. Joe Valley Packing) and WT-25-427 (Cedar Creek Grain) had the same short test and have **already shipped**. QP-07 says Quality hears the same day, and Ruth calls the customers.

3\. **Padlock the rear gate today, and no testing until it is on.** Opening it does not shut anything off, whatever the write-up says. It was opened for 12 seconds with the set live on 12/22 (WT-25-427, 721 volts) and again on 1/08 (WT-25-436, hipot at 34,000 volts). Gabriel goes in that way to hang the ground stick.

4\. **Tell Keith, Gabriel and Zach today:** front gate only, and breaker CB-1 no longer kills the hipot. Rev C, still at the console, says it does. Lockout now takes three breakers.

5\. **WT-25-436 (Grabill) ships Thursday 1/15 with its report open.** Have Zach correct the watts first (item 5 below).

##### To decide Thursday

|     | **Question**                                                                                                                                                                | **What I suggest**                                                                                                                                                                                                                            | **Who it touches**          |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| 1   | Who fixes the rear gate for good, and when?                                                                                                                                 | Do not wait for Sean. Put a switch like the front gate’s on it, wire it into the safety relay, and prove it with the set live. Move the ground stick hook next to the front gate. Padlock stays until then                                    | Jeremy, Zach, Gabriel       |
| 2   | Who is the second person on second shift?                                                                                                                                   | The book has always required two people for a live test, and Rev D keeps it. If there is nobody, no live tests on second shift                                                                                                                | Gabriel, you                |
| 3   | WT-26-005, Harlan, in the bay 1/22. The high-side hipot level is 52.5 kV. Ours stops at 50                                                                                  | Ask Harlan now: send it out for that one test, or report it “not performed” with the reason. Do not run 50 and call it passed                                                                                                                 | Harlan, Ruth, Linh          |
| 4   | WT-25-438, Kekionga, in the bay 1/19. No hipot possible on either winding, because the neutrals are tied together and to the tank inside                                    | Report “not performed” and tell Kekionga before it ships. Ask Ruth and Zach by Friday whether the standard wants a higher induced level for this type. The setup sheet uses the usual two times                                               | Kekionga, Ruth, Zach, Keith |
| 5   | Loss reports. The meters read load loss about 3 to 5% high because the correction on the calibration certificate was never applied. QP-07 allows 3%. No-load reads high too | **431 comes to 9.9 kW, not 10.2. The quote was 10.0, so it is inside, by about 100 W.** Zach’s arithmetic was right. He should rework 409, 422, 427 and 436 the same way. Ruth decides about reissuing                                        | Zach, Ruth, customers       |
| 6   | Program changes                                                                                                                                                             | Rear gate and fan failure should trip the set (they only show a message). Induced time should follow frequency. Green “grounded” light should go off during hipot. Hipot screen should show the real kV. Sequence write-up brought up to date | Jeremy, Sean                |

##### For Ruth, in writing: where the floor is not how QP-07 wants it

[TABLE]

- **Hipot levels ran 3 to 11% high,** because the screen reads low with a unit connected. They were full level for full time, so they count and should not be repeated. They still departed from the level, so Ruth should rule on it. The real kV are my estimates from the log and the 12/04 check. If anyone wrote down the console kilovoltmeter, use that.

- **Daily safety check.** Since 12/08 the log shows it on 12/15, 1/05 and 1/09 only. None on the five days a unit was tested.

##### The safety pages

I did not shorten them. The front gate does drop everything. The rear gate drops nothing. The ground switch looks after the main output but is not connected to the hipot, and the green OUTPUT GROUNDED light stays lit while the hipot is live. The ground stick is the only thing that makes it safe.

##### Before Ruth and Bruce sign

- **Ruth:** the dry-type hipot levels (12 kV and 4 kV new, 9 and 3 at 75%) and the reference temperatures (75, 85, 170 °C) are from the IEEE standards as I know them. The standards were not in the folder. Please check them against the shop’s copy before WT-26-002 on 1/21.

- **Bruce:** three rules are my judgment. Locking out the control circuit along with both power breakers, setting the hipot current limit at 1.25 times expected, and running WT-25-440 at 75% current because the set cannot reach full (QP-07 allows down to 50%, and the report has to say so).

- **When it goes in the binder:** padlock already on the rear gate, Rev C out the same day, and Keith, Gabriel and Zach read it and sign the sheet in front.

## TM-02\_Test\_Set\_2\_Manual\_RevD.docx

[Open the file](output/TM-02_Test_Set_2_Manual_RevD.docx) · Word document, 404 KB

**Document TM-02, Revision D.** January 12, 2026. Replaces Revision C, March 17, 2014. Written to PLC program V3.2 (downloaded 12/08/2025) and drawings E-201 to E-204 rev B.

###### Approval

Revision D is in force from the later of Ruth’s and Bruce’s dates. Take Revision C out of the binder the same day. Quality keeps one copy marked “superseded” (QP-07 section 8).

| **Name**              | **Signature** | **Date** |
|-----------------------|---------------|----------|
| Prepared by:          |               |          |
| Ruth Gilbert, Quality |               |          |
| Bruce Huang           |               |          |

###### Revisions

| **Rev** | **Date**   | **By** | **Change**                                                                      |
|---------|------------|--------|---------------------------------------------------------------------------------|
| A       | 08/1996    | BH     | First issue                                                                     |
| B       | 05/2005    | BH     | Hipot added, fed from load side of CB-1                                         |
| C       | 03/17/2014 | BH     | Log sheet revised. Induced procedure rewritten for 400 Hz MG set                |
| D       | 01/12/2026 |        | Whole manual rewritten for the 2025 rebuild (HC-2517). Changes are listed below |

###### Change list, Rev C to Rev D

| **Section**     | **What changed**                                                                                                                                                         |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2, 4, 5         | New equipment: motor-driven regulator REG-1, converter FC-1 in place of the MG set, 50 kV hipot HP-1, power analyzer PA-1, HMI. One table for volts and amps on each tap |
| 3.2 to 3.4      | New. What the gates, E-stops, lights and ground switch do and do not do. Rear gate rule. Ground stick GST-1                                                              |
| 3.5             | Lockout is now **three** breakers. CB-1 no longer kills the hipot                                                                                                        |
| 6               | Daily check now includes the rear gate and both E-stops                                                                                                                  |
| 7.1, 7.2        | Step tables. Correction for CT and PT phase angle added. Reduced-current load loss added                                                                                 |
| 7.3             | Set the level on the KVM-2 meter, not the HMI. How to pick the mA limit. Levels for serviced units (75%) and dry types added                                             |
| 7.4             | Hold time now follows frequency (30 s at 240 Hz). The old 18 s was for 400 Hz                                                                                            |
| 8, 9            | New. Recovery after a trip or E-stop. Alarm table E00 to E14                                                                                                             |
| 11              | Log sheets and PLC log go in the job file for 10 years, as QP-07 section 7 asks                                                                                          |
| Appendix A to E | Settings, meter corrections, January setup sheets, worked example, new log page                                                                                          |

###### Contents

[**1 Purpose 3**](#purpose)

[**2 Description 3**](#description)

[**3 Safety 4**](#safety)

> [3.1 Rules for every test 4](#rules-for-every-test)
>
> [3.2 What protects you and what does not 4](#what-protects-you-and-what-does-not)
>
> [3.3 The rear gate 4](#the-rear-gate)
>
> [3.4 Going in between tests on the same unit 4](#going-in-between-tests-on-the-same-unit)
>
> [3.5 Lockout 5](#lockout)
>
> [3.6 Grounding the unit 6](#grounding-the-unit)

[**4 Console and controls 6**](#console-and-controls)

> [4.1 Key switch SS-1 6](#key-switch-ss-1)
>
> [4.2 What has to be true before START works 6](#what-has-to-be-true-before-start-works)
>
> [4.3 HMI entries 6](#hmi-entries)

[**5 Volts and amps you can get 7**](#volts-and-amps-you-can-get)

[**6 Before the first test of the day 7**](#before-the-first-test-of-the-day)

[**7 The four tests 8**](#the-four-tests)

> [7.1 No-load loss and exciting current 9](#no-load-loss-and-exciting-current)
>
> [7.2 Load loss and impedance 10](#load-loss-and-impedance)
>
> [7.3 Applied potential 11](#applied-potential)
>
> [7.4 Induced potential 13](#induced-potential)

[**8 After a trip or an E-stop 14**](#after-a-trip-or-an-e-stop)

> [8.1 Getting going again 14](#getting-going-again)
>
> [8.2 Green light does not come on 14](#green-light-does-not-come-on)

[**9 Alarms 15**](#alarms)

[**10 Trouble 15**](#trouble)

[**11 Shutting down and records 16**](#shutting-down-and-records)

[**Appendix A Settings in force 16**](#appendix-a-settings-in-force)

[**Appendix B CT and PT correction 17**](#appendix-b-ct-and-pt-correction)

[**Appendix C Setup sheets, January 2026 18**](#appendix-c-setup-sheets-january-2026)

> [C.1 WT-25-438, Kekionga Plastics, 1500 kVA padmount 19](#c.1-wt-25-438-kekionga-plastics-1500-kva-padmount)
>
> [C.2 WT-25-440, Nine Mile Aggregates, 2500 kVA substation 20](#c.2-wt-25-440-nine-mile-aggregates-2500-kva-substation)
>
> [C.3 WT-26-002, Aboite Cold Storage, 750 kVA dry type 21](#c.3-wt-26-002-aboite-cold-storage-750-kva-dry-type)
>
> [C.4 WT-26-005, Harlan Mill Products, 1000 kVA substation 22](#c.4-wt-26-005-harlan-mill-products-1000-kva-substation)

[**Appendix D Worked example: WT-25-431 load loss 23**](#appendix-d-worked-example-wt-25-431-load-loss)

[**Appendix E Test Set 2 log page 25**](#appendix-e-test-set-2-log-page.-one-page-for-each-unit.-copy-before-use.)

[TABLE]

#### 1 Purpose

This manual covers Test Set 2 (TS-2) for no-load loss, load loss and impedance, applied potential and induced potential tests on three-phase distribution and small power transformers after repair. It is kept at the console. Anyone who runs the set is to have read it and signed the sheet in the front of the binder. If you have never run the set, read sections 3 to 8 before you touch the key.

QP-07 says which tests a unit gets and what counts as a pass. This manual says how to run them on this set.

**A word on names.** The set’s own output bushings are marked H1, H2, H3. So are the high-side bushings on the unit. Here, **“bus H1”** always means the set and **“unit H1”** always means the transformer.

#### 2 Description

| **Item**               | **What it is**                                                                                                |
|------------------------|---------------------------------------------------------------------------------------------------------------|
| REG-1 regulator        | 0 to 480 V, 240 A, 60 Hz, motor driven, 40 s end to end. Used for NO-LOAD and LOAD-LOSS                       |
| FC-1 converter         | 0 to 480 V, 120 A, 120 to 240 Hz. Used for INDUCED. Stores charge after it is switched off                    |
| T-1 output transformer | 480 V in. Taps A 600, B 1200, C 2400, D 4800 V on the link board. 300 kVA with fans, 225 without              |
| GS-1 ground switch     | Spring-closed. Grounds bus H1, H2, H3 only                                                                    |
| HP-1 hipot and VR-2    | Separate single-phase set, 50 kV, 150 mA. VR-2 is its motor-driven control, 40 s end to end. Used for APPLIED |
| PA-1 analyzer          | Volts, amps and watts for the three loss and induced modes. Not connected to the hipot                        |
| KVM-2 kilovoltmeter    | Reads the real voltage on the HP-1 terminal. Meter is on the console                                          |
| GST-1 ground stick     | 75 kV stick with resistor and 4/0 lead. The only ground for the hipot                                         |
| CP-2 panel             | PLC, safety relay SR-1 and its reset button PB-SR (on the door)                                               |

(picture: Plan of test bay 2: console and panels on the west side, front gate south, rear gate north, ground stick hook outside the fence at the north-east corner)

*Figure 1. The bay (from E-204 rev B, not to scale).*

#### 3 Safety

##### 3.1 Rules for every test

Voltages in this bay will kill.

- **Two people** for any energized test, one at the console and one watching the bay. No second person, no test.

- **Nobody in the bay unless the front gate is open.** An open front gate holds both main contactors out. Leave it open as long as anyone is inside.

- **Front gate only, in and out.** The rear gate is padlocked before the first START and stays that way. Section 3.3.

- Chain the aisle on the west side before starting. The person watching the bay also watches the rear gate.

- The high side of a unit fed from its low side is at full rated voltage on every bushing, and up to twice that on the induced test.

- Keep the unit and all leads inside the painted line, 5 ft from the fence.

- **No light is proof that anything is dead.** The stick on the terminal is the proof.

##### 3.2 What protects you and what does not

| **Device**                              | **What it does**                                                                | **What it does not do**                                                                                                              |
|-----------------------------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| E-stops ES-1 (console), ES-2 (bay wall) | Drop M1 and MHP at once, without the PLC                                        | Do not ground anything. Do not run the regulator or VR-2 back down                                                                   |
| Front gate                              | Same as an E-stop                                                               | Does not ground the hipot                                                                                                            |
| **Rear gate**                           | Shows E09 and lights amber                                                      | **Does not drop the set. Does not stop you starting it**                                                                             |
| GS-1 ground switch                      | Grounds the bus about 5 s after M1 opens. Falls closed if control power is lost | Does not ground the HP-1 terminal. Does not ground the open side of the unit. The PLC drives it, so it is a help and not a guarantee |
| Red light, HV ON                        | On when M1 or MHP is closed                                                     | Off does not mean grounded                                                                                                           |
| Green light, OUTPUT GROUNDED            | On when GS-1 is closed                                                          | **Is on all through an APPLIED test, with the hipot live.** It means the bus, never the hipot                                        |
| Amber light                             | On for any alarm                                                                | Does not mean the set has tripped. See section 9                                                                                     |

##### 3.3 The rear gate

[TABLE]

- Padlock the rear gate shut before the first START of the day. The person at the console keeps the key.

- Open it only to move a unit in or out, with the set locked out (section 3.5), or for the daily check (section 6). Padlock it again before power goes back on.

- If E09 or someone at the rear gate shows up during a test, **press the E-stop**. Do not wait for the set to do it.

- Do not cut through the bay to get the ground stick. Walk around the outside (Figure 1).

This section stays as it is until the gate is wired to SR-1, tested live, and this manual is revised.

##### 3.4 Going in between tests on the same unit

Lockout is not needed to swap leads between tests on the same unit if you do all of this, in order, every time. Changing the link board is different: that needs lockout.

1\. Red light off. Key to OFF. Take the key with you.

2\. After NO-LOAD, LOAD-LOSS or INDUCED, look for the green light. It should come on about 5 s after red goes off. If it does not, stay out and go to section 8.2. **After APPLIED the green light tells you nothing.**

3\. Take GST-1 off its hook, carry it around the **outside** of the fence, and open the front gate. Leave the gate open. E00 and E01 come up, which is right.

4\. Clamp the stick’s ground lead to the bay ground bar first.

5\. Touch with the stick before you touch by hand. After APPLIED: the HP-1 terminal first, then the winding that was tested. After the other tests: bus H1, H2, H3, then every bushing on the unit, high side and low side.

6\. Put a ground lead on each terminal you are going to handle. Leave the stick hanging on the HP-1 terminal until you are done.

7\. Going out: take every ground off and count them, hang the stick on its hook, clear the bay, close the front gate, press **PB-SR** on the CP-2 door. E00 and E01 clear.

##### 3.5 Lockout

Use this before changing links, working on the bus, opening the rear gate, or working behind any panel. **It takes three breakers now.**

(picture: One-line diagram showing the three lockout points: CB-1 feeds the regulator, converter and T-1; CB-2 feeds the hipot; LP-3 circuit 14 feeds controls)

*Figure 2. The three lockout points (from E-201 rev B).*

| **Lock**         | **Where** | **What it kills**                                                                |
|------------------|-----------|----------------------------------------------------------------------------------|
| **1 CB-1**       | DP-2      | REG-1, FC-1, T-1, the link board and the bus. **Not the hipot**                  |
| **2 CB-2**       | DP-2      | VR-2 and the HP-1 hipot                                                          |
| **3 Circuit 14** | LP-3      | CP-2, the drive motors and the GS-1 solenoid. With it off, GS-1 cannot be opened |

1\. Press STOP and let the source run down. Red light off. Key to OFF and take it out.

2\. Open CB-1 at DP-2. Lock and tag.

3\. Open CB-2 at DP-2. Lock and tag.

4\. Open LP-3 circuit 14. Lock and tag. The HMI and the stack lights go dark and GS-1 falls closed. **From here on the lights tell you nothing.**

5\. Press START. No horn, nothing moves.

6\. Go in by the front gate. Check for no voltage at bus H1, H2, H3 with the 5 kV detector, and at the HP-1 terminal and the unit’s high side with the 50 kV detector. Try each detector on a live source before and after.

7\. Put GST-1 on each terminal. Then put ground leads on bus H1, H2, H3 and on the HP-1 terminal. Leave them on until the work is finished.

8\. **Inside FC-1 only:** wait 10 minutes after CB-1 is open, then check DC+ to DC− is below 50 V before touching anything.

To restore: ground leads off and counted, everyone out, rear gate padlocked, front gate closed, then circuit 14, CB-2, CB-1. Press PB-SR. All HMI entries will need setting again.

##### 3.6 Grounding the unit

Tank and core go to the bay ground bar with 4/0 before anything else is connected, and come off last. Windings not under test are shorted on themselves and grounded for the applied test. Ground the low-side neutral X0 for no-load and induced. Leave nothing floating.

#### 4 Console and controls

##### 4.1 Key switch SS-1

| **Key** | **What you can do**                                                                         |
|---------|---------------------------------------------------------------------------------------------|
| OFF     | Nothing. Turning to OFF during a test runs the source down, same as STOP                    |
| SETUP   | Jog the regulator or VR-2 **down** with the LOWER button, contactor open. Used after a trip |
| RUN     | Test                                                                                        |

##### 4.2 What has to be true before START works

Key in RUN. Both E-stops out. Front gate closed and PB-SR pressed. No tripping alarm up (section 9). Link board tap same as HMI tap (not checked in APPLIED). Regulator at its lower limit for NO-LOAD and LOAD-LOSS, VR-2 at its lower limit for APPLIED. **START does not check the rear gate, the CT plug, or whether anyone is in the bay. You do.**

When you press START the horn sounds for **10 seconds**, then the contactor closes. STOP during the horn cancels it.

##### 4.3 HMI entries

Mode keys only work when the set is idle. **Every change of mode puts everything below except the tap and CT ratio back to its default**, even if you only looked at another mode and came back. Read them all again right before START.

| **Entry**            | **Used in** | **Comes up as**  | **Range**      | **What to put in**                                                                      |
|----------------------|-------------|------------------|----------------|-----------------------------------------------------------------------------------------|
| Tap A/B/C/D          | All         | Last used        |                | Same as the link board                                                                  |
| CT ratio             | NL, LL, IND | Last used        | 50, 150, 300   | Same as the CT plug. **Nothing checks this for you.** Wrong ratio, wrong amps and watts |
| Voltage limit (VSET) | NL, LL, IND | Full tap volts   | 0 to tap volts | NL, LL: a little above target, it blocks RAISE. IND: the test voltage itself            |
| Frequency            | IND         | 240 Hz           | 120 to 240     | 240, or lower with a longer hold                                                        |
| Hold time            | IND         | **18 s (wrong)** | 10 to 120      | **7200 ÷ Hz.** 30 s at 240                                                              |
| AUTO / MANUAL        | APPLIED     | AUTO             |                | **MANUAL**                                                                              |
| Test level           | APPLIED     | 0 kV             | 0 to 50        | Leave at 0. Only AUTO uses it                                                           |
| Hold time            | APPLIED     | 60 s             | 10 to 300      | 60                                                                                      |
| Current limit        | APPLIED     | 25 mA            | 5 to 150       | From section 7.3                                                                        |

The event log stamps every line with the job number and your initials. Check both are right before the first START.

#### 5 Volts and amps you can get

This is the one table. Amps are at the bus, per line.

[TABLE]

- The HMI shows **source** amps, on the 480 V side. Source amps = bus amps × tap volts ÷ 480. The regulator is good for 240 and trips at 252. The converter is good for 120 and trips at 126. Both after half a second.

- T-1 itself is good for more than either source on every tap (289, 144, 72, 36 A), so it is never the limit.

- **Picking a tap:** use the lowest tap with enough volts. One tap too high doubles the source amps. That is what tripped the set on WT-25-422 on 1/06: 104 A on Tap B needs 260 A from the regulator. The same test ran on Tap A at 130.

- **Picking a CT plug:** the smallest ratio that is above your amps and allowed on the tap.

#### 6 Before the first test of the day

Do this every day the set is used, before the first unit goes live. No unit connected. Takes about five minutes.

| **Step** | **Do this**                                                                                 | **You should see**                                                                                   |
|----------|---------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| 1        | Walk the bay: fence, both gates, ground bar, leads. GST-1 on its hook, lead and clamp good. | No damage, nobody inside                                                                             |
| 2        | Control power on, key OFF, **CB-1 and CB-2 still open**. Open the rear gate, then close it. | **E09 REAR GATE OPEN** and amber on, then both clear. No message means the switch is dead: tell Zach |
| 3        | **Padlock the rear gate.** Key to the person at the console.                                | Lock on                                                                                              |
| 4        | Close CB-1 and CB-2. Close the front gate. Press PB-SR on the CP-2 door.                    | E00 and E01 clear, green light on                                                                    |
| 5        | Key RUN. NO-LOAD, Tap A (link board and HMI), VSET 100. Press START.                        | Horn 10 s. Red on, green off                                                                         |
| 6        | Raise to 100 V. Press an E-stop: ES-1 one day, ES-2 the next.                               | Red off at once. Green on about 5 s later. E00 up                                                    |
| 7        | Recover: section 8.1.                                                                       | Green on, no alarms                                                                                  |
| 8        | START again, raise to 100 V. Have the second person open the **front** gate.                | Red off at once. Green on about 5 s later. E00 and E01 up                                            |
| 9        | Recover. Write the checks on the log page.                                                  | Set is ready                                                                                         |

If red does not go off at once in step 6 or 8, press the other E-stop, lock the set out, and do not use it.

#### 7 The four tests

Order is fixed by QP-07: bench tests, then no-load, load loss, applied, induced. The bench results are on the traveler, and you need the winding resistances and the capacitances from them.

(picture: Four connection sketches: A no-load and induced fed on the low side; B load loss fed on the high side with low side shorted; C applied to the high side; D applied to the low side)

*Figure 3. Connections. A unit with a common H0X0 bushing cannot have C or D done. See section 7.3.*

**The four tests side by side**, for a unit with a 480 V low side.

| **Test**  | **Feed**           | **Other side**         | **Source** | **Tap**   | **Run to**                        | **Believe this meter**                      |
|-----------|--------------------|------------------------|------------|-----------|-----------------------------------|---------------------------------------------|
| No-load   | Low side           | Open, live             | Regulator  | A         | 480 V, 60 Hz                      | PA-1, average-responding volts              |
| Load loss | High side          | Shorted                | Regulator  | Pick, 7.2 | Rated high-side amps              | PA-1, average of three amps                 |
| Applied   | Winding under test | Shorted, grounded      | Hipot      | None      | Level in 7.3, 60 s                | **KVM-2**, not the HMI                      |
| Induced   | Low side           | Open, live at up to 2× | Converter  | B         | 960 V (720 serviced), 7200 cycles | PA-1 volts, and HOLD_END seconds in the log |

##### 7.1 No-load loss and exciting current

Feed the low side at rated voltage, 60 Hz. High side open. Regulator REG-1. Volts below are for a 480 V low side.

| **Step** | **Do this**                                                                                                                                    | **You should see**                                                                       |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| 1        | Set grounded per 3.4 or locked out per 3.5. Tank and core to the ground bar. Connect as Figure 3A. Link board to **Tap A**. CT plug **150:5**. | Unit high side clear all round. It will be at full rated volts                           |
| 2        | Grounds off, bay clear, rear gate padlocked, front gate closed. Press PB-SR.                                                                   | E00 and E01 gone. Green on                                                               |
| 3        | Key RUN. Press NO-LOAD. Tap A, CT ratio 150, VSET **500**.                                                                                     | HMI tap agrees with the link board (no E10)                                              |
| 4        | Second person says clear. Press START.                                                                                                         | Horn 10 s, green off, red on. Volts near zero                                            |
| 5        | Raise to about 120 V and stop.                                                                                                                 | All three volts and all three amps read. If one is missing, STOP. Section 10             |
| 6        | Raise slowly. Set PA-1 to **average-responding** volts and stop at 480 line to line (277 line to neutral).                                     | **E07 PHASE UNBALANCE and the amber light will come on. That is normal here.** See below |
| 7        | Read average volts, then switch to rms and read rms volts, amps and watts on each phase. Write down oil temperature.                           | Amps near the expected percent of rated. Middle phase lower than the two outside ones    |
| 8        | If the traveler asks for 110%: set VSET to 540, raise to 528, and read again.                                                                  | Amps go up a lot more than 10%. Normal                                                   |
| 9        | Press STOP.                                                                                                                                    | Runs down in about 30 s or less. Red off, then green on about 5 s later                  |

**E07 on no-load is the unit, not the set.** The middle leg of a three-legged core has a shorter path and needs less current, so the phases are never equal. All five units since the rebuild showed it, at 0.25 to 0.38. It is a warning and does not trip. Call Zach if the event log shows UNBAL over about 0.5, or if the odd phase out is not the middle one.

**Working it up.**

1\. Rated low-side amps = kVA × 1000 ÷ (1.732 × 480). Exciting current % = average of the three line amps ÷ rated amps × 100.

2\. Add the three watts and correct them for CT and PT error, Appendix B. Skip this and no-load loss reads high too.

3\. Correct for wave shape: k = (rms volts ÷ average-responding volts)². Loss = corrected watts ÷ (0.5 + 0.5 × k).

4\. If the oil is below 10 °C or above 30 °C, ask Zach about a temperature correction.

##### 7.2 Load loss and impedance

Short the low side. Feed the high side at 60 Hz until rated current flows. Regulator REG-1.

**First, pick the tap.** Rated high-side amps = kVA × 1000 ÷ (1.732 × high-side volts). Volts needed = impedance % × high-side volts ÷ 100. Find the lowest tap in section 5 that has the volts and the amps. If none has both, run at reduced current, not below 50% of rated (QP-07 4.1). Volts drop in step with the amps, so a lower tap may do it.

| **Step** | **Do this**                                                                                                                                                                                                                        | **You should see**                                                                |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| 1        | Set locked out per 3.5 if the links change, otherwise grounded per 3.4. Bars on the low side, sized for the low-side amps you will run, one ground on the short. Bus to unit high side, Figure 3B. Link board and CT plug to suit. | Bars tight and bare metal to bare metal. Loose bars add watts                     |
| 2        | Write down oil temperature and how long the unit has sat. Use oil temperature for winding temperature only if it has been idle 8 hours or more. On a dry type use the winding temperature.                                         | Two numbers on the log page                                                       |
| 3        | Grounds off, bay clear, rear gate padlocked, front gate closed. Press PB-SR. Key RUN.                                                                                                                                              | E00 and E01 gone. Green on                                                        |
| 4        | Press LOAD-LOSS. Tap, CT ratio, VSET = volts needed plus about 5%.                                                                                                                                                                 | Tap and CT agree with what is in the bay                                          |
| 5        | Second person says clear. Press START.                                                                                                                                                                                             | Horn 10 s, green off, red on                                                      |
| 6        | Raise to about one quarter of the amps and stop.                                                                                                                                                                                   | Three volts, three amps, all close to equal. Source amps as expected              |
| 7        | Raise until the **average of the three line amps** is the target.                                                                                                                                                                  | **No E07 here.** If it comes on in this test something is wrong: STOP and find it |
| 8        | Read volts, amps and watts on all three phases **quickly**, before the windings warm up.                                                                                                                                           | Done inside two minutes or so                                                     |
| 9        | Press STOP.                                                                                                                                                                                                                        | Runs down. Red off, then green on about 5 s later                                 |

**Working it up.** Follow Appendix D line by line. There is a blank column for your job. You must do the CT and PT correction: load loss runs at a power factor near 0.15, where this metering reads about 3 to 5% high. QP-07 allows 3%. If you ran at reduced current, say so on the report. Lines 18 and 27 bring the loss and impedance up to rated.

Reference temperature is the rated average winding rise plus 20 °C: **75** for a 55 °C unit, **85** for 65 °C, **170** for a 150 °C dry type.

##### 7.3 Applied potential

Hipot HP-1 and VR-2. One winding at a time, shorted on itself, with everything else shorted and grounded. 60 seconds. **The green light stays on through this whole test. It is telling you about the bus. The hipot is live.**

**Can it be done?** No, if the high-side and low-side neutrals are joined inside (one H0X0 bushing): each winding is tied to the other and to the tank. No, if the level is over 50 kV or the current would be over 150 mA. Then the report says “not performed” and why (QP-07 5.3). Do not run at a lower level and call it the test.

###### Level

Take the repair category from the traveler. **R, rewound: 100%. S, serviced: 75%.** The 75% is on volts only. The hold is always the full 60 s.

[TABLE]

[TABLE]

**Dry types have their own levels. Do not look up a dry type in the liquid table.** For any other dry-type class get the level from Quality.

###### mA limit

The limit is there to catch a breakdown, so it has to sit just above the current the unit really draws. “Something big” defeats it. The default of 25 trips most good units.

1\. Capacitance from the traveler. High side under test: **CH + CHL**. Low side under test: **CL + CHL**. In pF.

2\. Expected mA = pF × kV × 0.000377.

3\. Limit = expected × 1.25, rounded **up** to the next 5. Never over 150.

Example, 2900 + 6200 pF at 34 kV: 9100 × 34 × 0.000377 = 117 mA. × 1.25 = 146. Enter 150. No capacitance on the traveler? Set the limit to 40, go to one quarter of the level, read the mA, multiply by 4, then STOP and set the limit properly. The limit resets to 25 with the mode, and it is different for each winding.

###### Steps

| **Step** | **Do this**                                                                                                                                                     | **You should see**                                                           |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| 1        | Ground per 3.4. **Take the bus leads off the unit.** GS-1 is closed and would ground the winding. Take the X0-to-tank strap off.                                | No wire from bus H1, H2, H3 to the unit                                      |
| 2        | Connect HP-1 to the winding under test, Figure 3C or 3D. Check tank, core and the other winding are grounded.                                                   | Nothing floating                                                             |
| 3        | Take GST-1 off the terminal and hang it outside. Bay clear, rear gate padlocked, front gate closed. Press PB-SR.                                                | E00 and E01 gone                                                             |
| 4        | Key RUN. Press APPLIED. Switch to **MANUAL**. Current limit from above. Hold 60.                                                                                | Test level 0, MANUAL, your limit, 60                                         |
| 5        | Second person says clear. Press START.                                                                                                                          | Horn 10 s, **red on, green still on**. HV is live                            |
| 6        | Hold RAISE to about one quarter of the level, **reading KVM-2**, and stop.                                                                                      | mA about one quarter of expected. If it is far off, STOP and find out why    |
| 7        | Raise on. VR-2 moves about 1¼ kV every second. Do the last 2 kV in short taps. **Nothing stops RAISE at the test level in MANUAL.** LOWER works if you go over. | **KVM-2 at the level**, up to about 2% over. HMI kV will read less. Leave it |
| 8        | Press **TIMER**.                                                                                                                                                | HOLD, counting 60 s. Do not touch LOWER                                      |
| 9        | During the hold read KVM-2 and mA. Watch and listen.                                                                                                            | Steady. A jump in mA, a drop in kV or a noise in the tank is a failure       |
| 10       | Let it finish.                                                                                                                                                  | Runs down by itself. Red off. Log line HOLD_END 60.0 s                       |
| 11       | **Go in per 3.4. Stick on the HP-1 terminal, then the winding.**                                                                                                | Green light means nothing here                                               |
| 12       | Swap to the other winding. New limit, new level. Repeat. Put the X0 strap back when the testing is finished.                                                    |                                                                              |

**Why not AUTO?** AUTO stops on the HMI kV, which is worked out from VR-2 and not measured at the hipot. With a transformer on it the real voltage is higher, by about 0.016 kV for every mA. A low side drawing 60 mA at “10.0” is really at about 11. So AUTO over-tests, and you cannot see it on the HMI.

**If it trips on E05:** do not just raise the limit. If mA was climbing evenly with kV and hit a limit set too low, set it right and start over. If it jumped, or it was above what you worked out, the unit may have failed. Stop and call Zach. A test that finished is not run again unless Quality asks (QP-07 5.2).

##### 7.4 Induced potential

Last test. Feed the low side at twice rated volts and high frequency. High side open. Converter FC-1.

**Voltage.** Rewound (R): 2 × rated low-side volts, **960 V** for a 480 V winding. Serviced (S): 75% of that, **720 V**. Both are on Tap B.

**Time.** The standard wants 7200 cycles at full voltage, so a lower frequency takes longer. Serviced units get the full time.

| **Frequency, Hz**         | **240** | **200** | **180** | **150** | **120** |
|---------------------------|---------|---------|---------|---------|---------|
| **Hold time to enter, s** | **30**  | **36**  | **40**  | **48**  | **60**  |

**180 Hz is fine and quieter. Enter 40 s with it.** It is not fine at the 18 s the box comes up with. 18 s was right for the old 400 Hz MG set. Here it gives 4320 cycles at 240 Hz and 3240 at 180, and the test does not count (QP-07 5.1).

| **Step** | **Do this**                                                                                                | **You should see**                                                                          |
|----------|------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| 1        | Set locked out per 3.5. Link board to **Tap B**. CT plug 150:5 or 50:5. Connect as Figure 3A. X0 grounded. | High side clear all round. It will be at up to **twice** rated volts                        |

… (the rest is in the original file)
